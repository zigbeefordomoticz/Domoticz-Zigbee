#!/bin/bash

# export GIT_TRACE=1


exec 2>&1

echo "Starting Zigbee for Domoticz plugin Upgrade process."
echo "----------------------------------------------------"

# Function to set HOME environment variable if not set
set_home() {
    if [ -z ${HOME} ]; then
        export HOME=$(pwd)
    fi
}

# Function to print environment details
print_env_details() {
    env
    echo " "
    /usr/bin/id
    echo " "
    /usr/bin/whoami
    echo " "
}

# Function to set PIP options based on the distribution
set_pip_options() {
    PIP_OPTIONS="--no-input install -r requirements.txt --ignore-requires-python --upgrade"
    echo "PIP Options: $PIP_OPTIONS"
}

# Function to check if pip is installed in the virtual environment
check_pip_in_venv() {
    if [ ! -f "$VENV_PATH/bin/$PYTHON_VERSION" ]; then
        echo "pip is not installed in the virtual environment. Installing pip..."
        install_pip
        $PYTHON_VERSION -m venv $VENV_PATH
    fi
}

# Function to check and install python3-venv if missing
ensure_python3_venv() {
    echo "Checking python3 env presence..."
    if [ "$(whoami)" = "root" ]; then
        apt-get update
        apt-get install -y python3-venv python3-pip
    else
        sudo apt-get update
        sudo apt-get install -y python3-venv python3-pip
    fi
}

# Function to install pip
install_pip() {
    $PYTHON_VERSION -m ensurepip
    $PYTHON_VERSION -m pip install --upgrade pip virtualenv -t $VENV_PATH
}

# Function to activate virtual environment
activate_venv() {
    if [ -d "$VENV_PATH" ] && [ -f "$VENV_PATH/bin/activate" ]; then
        echo "Using virtual environment at: $VENV_PATH"
        source "$VENV_PATH/bin/activate"
    else
        echo "Virtual environment not found at $VENV_PATH"
    fi
}
# Function to check and activate virtual environment
check_and_activate_venv() {
    if [ -n "$PYTHONPATH" ]; then
        echo "PYTHONPATH is set to: $PYTHONPATH"
        VENV_PATH=$(echo $PYTHONPATH | cut -d':' -f1)
        if [ -d "$VENV_PATH/bin" ]; then
            check_pip_in_venv
        else
            echo "Virtual environment path $VENV_PATH does not exist"
            echo "pip is not installed in the virtual environment. Installing pip..."
            install_pip
            $PYTHON_VERSION -m venv $VENV_PATH
        fi
        VENV_ACTIVATED=true
        activate_venv
    else
        echo "PYTHONPATH is not set"
        VENV_ACTIVATED=false
    fi
}

# Function to update git configuration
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

    echo "(1) git config --global --add safe.directory"
    # Define the directory you want to add
    directory_to_add=$(pwd)

    # Get the list of currently configured safe directories
    configured_directories=$(git config --get-all --global safe.directory)

    # Check if the directory is already configured
    if [[ "$configured_directories" != *"$directory_to_add"* ]]; then
      # Add the directory if it is not already configured
      git config --global --add safe.directory "$directory_to_add"
      echo "Directory added: $directory_to_add"
    else
      echo "Directory already configured: $directory_to_add"
    fi

    echo " "
    echo "(2) updating Zigbee for Domoticz plugin"
    echo ""
    # Configure the pull strategy to avoid the hint message
    if is_docker; then
        git config --global pull.rebase false  # You can choose true or false based on your preference
    fi

    # --prune: a branch deleted on GitHub ("fix") makes the pull fail when a new one has it as
    # a folder ("fix/something"), and keeps its files in .git
    if GIT_PULL_OUTPUT=$(git pull --prune 2>&1); then
        echo "$GIT_PULL_OUTPUT"
    else
        GIT_PULL_FAILED=true
        echo "$GIT_PULL_OUTPUT"
        echo "ERROR while running command 'git pull', we continue."
        echo "Git Status: $(git status)"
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

uninstall_modules_from_constraints() {
    echo " "
    echo "(2b) uninstalling modules listed in constraints.txt"
    echo ""

    if [ ! -f constraints.txt ]; then
        echo "No constraints.txt file found. Skipping uninstallation."
        return
    fi

    MODULES_TO_REMOVE=$(grep -oE '^[a-zA-Z0-9_.-]+' constraints.txt | tr '\n' ' ')
    if [ -z "$MODULES_TO_REMOVE" ]; then
        echo "No modules found to uninstall in constraints.txt."
        return
    fi

    if [ "$VENV_ACTIVATED" = true ]; then
        $VENV_PATH/bin/python3 -m pip uninstall -y $MODULES_TO_REMOVE
    else
        if [ "$(whoami)" == "root" ]; then
            $PYTHON_VERSION -m pip uninstall -y $MODULES_TO_REMOVE
        else
            sudo $PYTHON_VERSION -m pip uninstall -y $MODULES_TO_REMOVE
        fi
    fi
}

# Function to update python modules
update_python_modules() {
    echo " "
    echo "(3) update $PYTHON_VERSION modules if needed"
    echo ""
    if [ "$VENV_ACTIVATED" = true ]; then
        $VENV_PATH/bin/python3 -m pip $PIP_OPTIONS -t $VENV_PATH
    else
        if [ "$(whoami)" == "root" ]; then
            $PYTHON_VERSION -m pip $PIP_OPTIONS
        else
            sudo $PYTHON_VERSION -m pip $PIP_OPTIONS
        fi
    fi
    ret="$?"
    if [ "$ret" != "0" ] ; then
        echo "ERROR while running command '$PYTHON_VERSION -m pip $PIP_OPTIONS'."
        echo "Is sudo available for this user without password ?"
        exit -2
    fi
}

# Function to check if pip needs upgrade and perform upgrade if necessary
check_and_upgrade_pip() {
    echo " "
    echo "(2a) check if pip needs upgrade"
    echo ""

    # Choose pip invoker depending on venv or system
    if [ "$VENV_ACTIVATED" = true ]; then
        PIP_INVOKER="$VENV_PATH/bin/python3 -m pip"
    else
        if [ "$(whoami)" == "root" ]; then
            PIP_INVOKER="$PYTHON_VERSION -m pip"
        else
            PIP_INVOKER="sudo $PYTHON_VERSION -m pip"
        fi
    fi

    # Ensure pip is available (try ensurepip if missing)
    if ! $PIP_INVOKER --version >/dev/null 2>&1; then
        echo "pip not found for invoker: $PIP_INVOKER. Attempting to install pip..."
        if [ "$VENV_ACTIVATED" = true ]; then
            $VENV_PATH/bin/python3 -m ensurepip --upgrade >/dev/null 2>&1 || true
            $VENV_PATH/bin/python3 -m pip install --upgrade pip >/dev/null 2>&1 || true
        else
            $PYTHON_VERSION -m ensurepip --upgrade >/dev/null 2>&1 || true
            if [ "$(whoami)" == "root" ]; then
                $PYTHON_VERSION -m pip install --upgrade pip >/dev/null 2>&1 || true
            else
                sudo $PYTHON_VERSION -m pip install --upgrade pip >/dev/null 2>&1 || true
            fi
        fi
    fi

    # Check if pip is listed as outdated by pip itself
    OUTDATED_LIST=$($PIP_INVOKER list --outdated --format=columns 2>/dev/null || true)
    if echo "$OUTDATED_LIST" | awk 'NR>2 {print $1}' | grep -xq "pip"; then
        echo "pip is outdated. Upgrading pip now..."
        if [ "$VENV_ACTIVATED" = true ]; then
            $VENV_PATH/bin/python3 -m pip install --upgrade pip
        else
            if [ "$(whoami)" == "root" ]; then
                $PYTHON_VERSION -m pip install --upgrade pip
            else
                sudo $PYTHON_VERSION -m pip install --upgrade pip
            fi
        fi
        rc="$?"
        if [ "$rc" != "0" ]; then
            echo "Warning: pip upgrade returned non-zero exit code $rc"
        else
            echo "pip upgraded successfully."
        fi
    else
        echo "pip is up-to-date."
    fi
}

# Function to print current version and latest git commit
print_version_info() {
    if [ -f .hidden/VERSION ]; then
    echo "Current version  : $(cat .hidden/VERSION)"
    else
        echo "Current version  : Unknown (no .hidden/VERSION found)"
    fi
    echo "latest git commit: $(git log --pretty=oneline -1)"
    echo ""
}

is_docker() {
    if [ -f /.dockerenv ] || [ -f /.dockerinit ]; then
        echo "Running inside Docker"
        return 0  # Running inside Docker
    else
    echo "Not running inside Docker"
        return 1  # Not running inside Docker
    fi
}


# Main script execution
PYTHON_VERSION="python${1:-3}"
PIP_VERSION="python${1:-3}"
GIT_PULL_FAILED=false
GIT_PULL_OUTPUT=""

set_home
print_env_details
set_pip_options
ensure_python3_venv
check_and_activate_venv
print_version_info
update_git_config
# Before the uninstallation: nothing must be removed when nothing can be installed
if is_externally_managed; then
    report_externally_managed
fi
uninstall_modules_from_constraints
check_and_upgrade_pip
update_python_modules
report_pull_failure

echo " "
echo "Plugin Upgrade process completed without errors."
exit 0

