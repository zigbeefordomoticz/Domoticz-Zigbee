#!/bin/bash
# Plugin upgrade script for Zigbee for Domoticz
# Works on Debian/Ubuntu and Fedora/RedHat

set -euo pipefail
exec 2>&1

echo "Starting Zigbee for Domoticz plugin upgrade process."
echo "----------------------------------------------------"

# Initialize globals
VENV_PATH=""
VENV_ACTIVATED=false
PKG_MANAGER=""
GIT_PULL_FAILED=false
GIT_PULL_OUTPUT=""
PYTHON_VERSION="python${1:-3}"
PIP_OPTIONS="--no-input install -r requirements.txt --ignore-requires-python --upgrade"

# ------------------------
# Utility functions
# ------------------------

set_home() {
    if [ -z "${HOME:-}" ]; then
        export HOME="$(pwd)"
    fi
}

print_env_details() {
    echo "Environment details:"
    env
    echo "User ID: $(id)"
    echo "Current user: $(whoami)"
}

detect_package_manager() {
    if command -v apt-get >/dev/null 2>&1; then
        PKG_MANAGER="apt"
    elif command -v dnf >/dev/null 2>&1; then
        PKG_MANAGER="dnf"
    elif command -v yum >/dev/null 2>&1; then
        PKG_MANAGER="yum"
    else
        PKG_MANAGER=""
        echo "No supported package manager found (apt, dnf, yum)."
        return 0
    fi
    echo "Detected package manager: $PKG_MANAGER"
}

have_python_stack() {
    # The upgrade itself only needs an interpreter able to create and use a venv.
    # pip is handled further down by check_and_upgrade_pip()/install_pip().
    command -v "$PYTHON_VERSION" >/dev/null 2>&1 \
        && "$PYTHON_VERSION" -m venv --help >/dev/null 2>&1
}

install_packages() {
    # Install python3, venv and pip, but only on a system that is missing them.
    if have_python_stack; then
        echo "Python3 and venv already present ($("$PYTHON_VERSION" --version 2>&1)). Skipping OS package installation."
        return 0
    fi

    if [ -z "$PKG_MANAGER" ]; then
        echo "Python3/venv are missing and no supported package manager is available. Install Python manually."
        exit 1
    fi

    echo "Ensuring Python3, venv and pip are installed..."
    SUDO=""
    [ "$(whoami)" != "root" ] && SUDO="sudo"

    case "$PKG_MANAGER" in
        apt)
            # A single broken or unreachable third-party repository is enough to
            # make apt-get update exit non-zero. Refreshing the index is a best
            # effort here, so do not let it abort the plugin upgrade.
            $SUDO apt-get update \
                || echo "Warning: apt-get update failed (unrelated repository?), continuing..."
            $SUDO apt-get install -y python3 python3-venv python3-pip
            ;;
        dnf)
            $SUDO dnf install -y python3 python3-pip
            ;;
        yum)
            $SUDO yum install -y python3 python3-pip
            ;;
    esac
}

install_pip() {
    echo "Ensuring pip is installed..."
    "$PYTHON_VERSION" -m ensurepip --upgrade || true
    "$PYTHON_VERSION" -m pip install --upgrade pip virtualenv
}

activate_venv() {
    if [ -d "$VENV_PATH" ] && [ -f "$VENV_PATH/bin/activate" ]; then
        echo "Activating virtual environment at: $VENV_PATH"
        # shellcheck disable=SC1090
        source "$VENV_PATH/bin/activate"
        VENV_ACTIVATED=true
    else
        echo "Virtual environment not found at $VENV_PATH"
        VENV_ACTIVATED=false
    fi
}

check_and_activate_venv() {
    echo "Checking virtual environment..."

    # 1) Prefer VIRTUAL_ENV if set
    if [ -n "${VIRTUAL_ENV:-}" ]; then
        VENV_PATH="$VIRTUAL_ENV"

        if [ ! -f "$VENV_PATH/bin/activate" ]; then
            echo "VIRTUAL_ENV is set but no bin/activate found."
            echo "Creating virtual environment at $VENV_PATH..."
            "$PYTHON_VERSION" -m venv "$VENV_PATH"
        fi

        activate_venv
        return
    fi

    # 2) Fallback: check PYTHONPATH entries for venv
    if [ -n "${PYTHONPATH:-}" ]; then
        for path in $(echo "$PYTHONPATH" | tr ':' ' '); do
            if [ -f "$path/bin/activate" ]; then
                VENV_PATH="$path"
                activate_venv
                return
            fi
        done
    fi

    echo "No virtual environment found. Using system Python."
}

check_and_upgrade_pip() {
    echo "Checking pip version..."
    if [ "$VENV_ACTIVATED" = true ]; then
        PIP_INVOKER="$VENV_PATH/bin/python3 -m pip"
    else
        PIP_INVOKER="$PYTHON_VERSION -m pip"
        [ "$(whoami)" != "root" ] && PIP_INVOKER="sudo $PIP_INVOKER"
    fi

    if ! $PIP_INVOKER --version >/dev/null 2>&1; then
        echo "pip not found. Installing..."
        install_pip
    fi

    OUTDATED=$($PIP_INVOKER list --outdated --format=columns 2>/dev/null || true)
    if echo "$OUTDATED" | awk 'NR>2 {print $1}' | grep -xq "pip"; then
        echo "pip is outdated. Upgrading..."
        $PIP_INVOKER install --upgrade pip
    else
        echo "pip is up-to-date."
    fi
}

update_python_modules() {
    echo "Updating Python modules from requirements.txt..."
    if [ "$VENV_ACTIVATED" = true ]; then
        "$VENV_PATH/bin/python3" -m pip $PIP_OPTIONS
    else
        if [ "$(whoami)" = "root" ]; then
            "$PYTHON_VERSION" -m pip $PIP_OPTIONS
        else
            sudo "$PYTHON_VERSION" -m pip $PIP_OPTIONS
        fi
    fi
}

is_docker() {
    [ -f /.dockerenv ] || [ -f /.dockerinit ]
}

update_git_config() {
    # A plugin installed from a release archive (PyPluginStore release delivery, or a
    # downloaded zip) has no .git: there is nothing to pull, and its code is updated
    # by whoever installed it. The Python modules are still upgraded further down.
    if [ ! -e .git ]; then
        if [ -f .pypluginstore.json ]; then
            echo "Plugin installed by PyPluginStore from a release: skipping git pull, update the plugin code from PyPluginStore."
        else
            echo "Plugin folder is not a git checkout: skipping git pull."
        fi
        return 0
    fi

    echo "Updating git configuration..."
    dir=$(pwd)
    if ! git config --get-all --global safe.directory | grep -qx "$dir"; then
        git config --global --add safe.directory "$dir"
        echo "Added safe.directory: $dir"
    fi

    if is_docker; then
        git config --global pull.rebase false || echo "Warning: cannot set git pull.rebase, continuing..."
    fi
    # --prune: a branch deleted on GitHub ("fix") makes the pull fail when a new one has it as
    # a folder ("fix/something"), and keeps its files in .git
    if GIT_PULL_OUTPUT=$(git pull --prune 2>&1); then
        echo "$GIT_PULL_OUTPUT"
    else
        GIT_PULL_FAILED=true
        echo "$GIT_PULL_OUTPUT"
        echo "ERROR: git pull failed, the upgrade continues with the Python modules only."
    fi
}

# A failed git pull does not prevent the upgrade of the Python modules, but it must not look
# like a successful upgrade: the plugin code is still the previous one.
# The exit code stays 0 unless the caller asks for it (the WebUI does): customstart.sh, which
# users copy outside of the plugin, takes a non-zero code for "Python modules not installed"
# and runs the whole upgrade again.
report_pull_failure() {
    [ "$GIT_PULL_FAILED" = true ] || return 0

    echo ""
    echo "ERROR: the plugin code was NOT updated, 'git pull' failed:"
    echo "$GIT_PULL_OUTPUT" | tail -n 15
    echo "The Python modules are those of the version already installed."
    echo "See https://zigbeefordomoticz.github.io/wiki/en-eng/Plugin_Update.html#in-case-of-error"
    if [ "${Z4D_UPGRADE_FAIL_ON_GIT_PULL:-}" = "1" ]; then
        exit 10
    fi
    exit 0
}

# Debian 12 and newer refuse pip on the system Python (PEP 668). Ask pip itself, by installing
# an empty list of modules: it takes into account a break-system-packages set by the user in
# pip.conf or in the environment, in which case the upgrade goes on as before.
is_externally_managed() {
    [ "$VENV_ACTIVATED" = true ] && return 1

    local pip_command="$PYTHON_VERSION -m pip"
    [ "$(whoami)" != "root" ] && pip_command="sudo $pip_command"
    local output
    output=$($pip_command --no-input install -r /dev/null 2>&1 || true)
    [[ "$output" == *externally-managed-environment* ]]
}

# The first line is looked for by Classes/WebServer/rest_PluginUpgrade.py
report_externally_managed() {
    echo ""
    echo "ERROR: the Python modules were NOT updated, Domoticz runs without a Python virtual environment"
    echo "This system does not allow pip to install modules in the system Python (externally-managed-environment)."
    echo "Create a virtual environment and start Domoticz with it, this is needed only once:"
    echo "https://zigbeefordomoticz.github.io/wiki/en-eng/HowTo_PythonVirtualEnv.html"
    if [ "$GIT_PULL_FAILED" = true ]; then
        echo "The plugin code was NOT updated either, 'git pull' failed:"
        echo "$GIT_PULL_OUTPUT" | tail -n 15
    fi
    exit 11
}

print_version_info() {
    if [ -f .hidden/VERSION ]; then
        echo "Current version  : $(cat .hidden/VERSION)"
    else
        echo "Current version  : Unknown"
    fi
    echo "Latest git commit: $(git log --pretty=oneline -1 || echo 'N/A')"
}

# ------------------------
# Main script execution
# ------------------------
echo "[upgrade-v2] Using Python: $PYTHON_VERSION"
set_home
print_env_details
detect_package_manager
install_packages
check_and_activate_venv
if is_externally_managed; then
    # The plugin code can still be updated
    update_git_config
    report_externally_managed
fi
check_and_upgrade_pip
update_git_config
update_python_modules
print_version_info
report_pull_failure

echo ""
echo "Plugin upgrade process completed successfully."
exit 0
