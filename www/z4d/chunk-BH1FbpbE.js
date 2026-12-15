import{n as r,t as o}from"./chunk-BCm2WUo_.js";import{$ as tD,$n as YE,$t as H0,An as RD,B as gD,Bn as Uz,Br as qJ,Bt as Cr$1,C as K0,Cn as Ov,D as Mf,Dn as QD,Dr as kD,Dt as $z,E as Lu,Er as jz,Et as $u,Fn as TD,Gn as Wk,H as gl$1,Hn as VJ,Ir as nz,It as Bz,Jn as X_,Kr as rz,Kt as Fv,Ln as Ti$1,Lr as oI,Lt as CD,Mr as mn$1,Mt as BR,N as Wp,Nn as Sz,Nr as nI,Pn as T1,Pr as nn$1,Q as sy,Qn as YD,Qt as Gn$1,Rn as Tt,Rr as oL,S as If,Sr as iL,T as Lg,Tn as Pu,Tr as jr$1,Tt as $k,U as hf,Un as Vt,Ur as re,V as gf,Vt as DD,Wt as E1,X as qp,Y as qo$1,Yr as sz,Z as ry,Zn as Y,Zr as tp,_r as ge,a as i,ai as y1,an as ID,b as Hu,bn as Nv,c as r$1,cn as KD,cr as aL,di as w,dn as Kr$1,dr as de,en as HD,et as wR,fi as x,fn as Kz,fr as eI,ft as R,gn as M0,gr as fy,gt as s,hn as Lv,hr as f1,ht as p$1,i as t,ii as xv,in as I1,ir as Zz,it as yp,jt as BD,k as Nf,kn as Qu,kt as Ai$1,lr as ax,mn as Ls,mr as eo$1,mt as o$1,n as a,ni as xC,nr as Yt$1,oi as yD,q as oy,qr as sL,qt as Fz,ri as xO,rn as Hz,rr as Yu,rt as yo$1,sn as JD,sr as _v,t as p,ti as wh,tn as He,tr as Yee,tt as wf,un as K_,v as Ef,vn as Mv,vr as hi$1,wn as PO,wt as $,xr as iI,y as Hr$1,yn as ND,yr as hn$1,z as dh,zr as oz,zt as Cd}from"./main-HMMNXDRM.js";import{t as i$1}from"./chunk-DQbvI_vU.js";var Ie=255;var qe=240;var Ze=(()=>{class n{apiService;seconds$=new Yt$1(null);ticker=null;constructor(t){this.apiService=t}refresh(){return this.apiService.getPermitToJoin().pipe($(t=>t?.PermitToJoin??0),nn$1(t=>this.set(t)))}set(t){this.seconds$.next(t),this.counting(t)&&!this.ticker&&(this.ticker=M0(1e3).subscribe(()=>{let o=this.seconds$.value;this.counting(o)?this.seconds$.next(o-1):(this.ticker?.unsubscribe(),this.ticker=null)}))}counting(t){return t!==null&&t>0&&t!==Ie}static ɵfac=function(o){return new(o||n)(de(Yee))};static ɵprov=re({token:n,factory:n.ɵfac,providedIn:`root`})}return n})();function be(n){let d=Math.max(0,n??0);return Math.floor(d/60)+`:`+String(d%60).padStart(2,`0`)}var Pn=[`tabBar`];var In=()=>({action:`pairing`});var kn=n=>({commit:n});var Mn=n=>({time:n});var On=()=>({action:`group`});var Nn=()=>({action:`plugin`});var Bn=n=>({action:n});var Fn=n=>[`/admin`,n];var Vn=(n,d)=>d.action;var An=(n,d)=>d.path;function Dn(n,d){if(n&1&&(KD(0,`
      `),Pu(1,`div`,4),KD(2),Mv(),KD(3,`
      `),Pu(4,`div`,5),KD(5),Mv(),KD(6,`
    `)),n&2){let t=RD();xC(2),Lv(t.identity?.version||`—`),xC(3),Lv(t.identity?.branch)}}function Rn(n,d){if(n&1&&(KD(0,`
      `),Pu(1,`div`,6),KD(2),iL(3,`translate`),Mv(),KD(4,`
      `),Pu(5,`div`,9),KD(6),iL(7,`translate`),Mv(),KD(8,`
    `)),n&2){let t=RD();xC(),xv(`title`,t.identity.gitBranch),xC(),Fv(`
        `,t.identity.gitBranch||oL(3,3,`dashboard.kpi.plugin.detached`),`
      `),xC(4),Lv(aL(7,5,`dashboard.kpi.plugin.commit`,Zz(8,kn,t.identity.commit)))}}function Ln(n,d){n&1&&(KD(0,`
      `),Pu(1,`div`,8),KD(2,`—`),Mv(),KD(3,`
    `))}function jn(n,d){n&1&&(KD(0,`
      `),Qu(1,`div`,13),KD(2,`
      `),Qu(3,`div`,14),KD(4,`
    `))}function Wn(n,d){if(n&1&&(KD(0,`
      `),Qu(1,`div`,13),KD(2,`
      `),Pu(3,`div`,9),KD(4),iL(5,`translate`),Mv(),KD(6,`
    `)),n&2){let t=RD();xC(4),Lv(aL(5,1,`admin.status.pairing.left`,Zz(4,Mn,t.pairingLeft)))}}function zn(n,d){n&1&&(KD(0,`
      `),Qu(1,`div`,15),KD(2,`
      `),Pu(3,`div`,9),KD(4),iL(5,`translate`),Mv(),KD(6,`
    `)),n&2&&(xC(4),Fv(``,oL(5,1,`admin.pairing`),` →`))}function Gn(n,d){if(n&1&&(KD(0,`
    `),Pu(1,`a`,16),KD(2,`
      `),Pu(3,`div`,3),Qu(4,`span`,17),KD(5),iL(6,`translate`),Mv(),KD(7,`
      `),Pu(8,`div`,4),KD(9),Mv(),KD(10,`
      `),Pu(11,`div`,5),KD(12),Mv(),KD(13,`
    `),Mv(),KD(14,`
  `)),n&2){let t=RD();xC(5),Lv(oL(6,3,`admin.status.ota`)),xC(4),Lv(t.otaProgress||`…`),xC(3),Lv(t.otaDevice)}}function $n(n,d){n&1&&(KD(0,`
    `),Pu(1,`a`,10),KD(2,`
      `),Pu(3,`div`,3),Qu(4,`span`,17),KD(5),iL(6,`translate`),Mv(),KD(7,`
      `),Qu(8,`div`,18),KD(9,`
      `),Qu(10,`div`,19),KD(11,`
    `),Mv(),KD(12,`
  `)),n&2&&(xC(),xv(`queryParams`,$z(4,On)),xC(4),Lv(oL(6,2,`admin.group`)))}function qn(n,d){n&1&&(KD(0,`
    `),Pu(1,`a`,20),KD(2,`
      `),Pu(3,`div`,3),Qu(4,`span`,21),KD(5),iL(6,`translate`),Mv(),KD(7,`
      `),Qu(8,`div`,22),KD(9,`
      `),Pu(10,`div`,9),KD(11),iL(12,`translate`),Mv(),KD(13,`
    `),Mv(),KD(14,`
  `)),n&2&&(xC(),xv(`queryParams`,$z(7,Nn)),xC(4),Lv(oL(6,3,`admin.status.restart`)),xC(6),Fv(``,oL(12,5,`admin.plugin`),` →`))}function Zn(n,d){if(n&1&&(KD(0,`
    `),Pu(1,`a`,23),KD(2),iL(3,`translate`),Mv(),KD(4,`
  `)),n&2){let t=d.$implicit,o=RD();xC(),HD(`active`,o.active===t.action),xv(`queryParams`,Zz(7,Bn,t.action)),Yu(`aria-current`,o.active===t.action?`page`:null),xC(),Lv(oL(3,5,t.label))}}function Hn(n,d){if(n&1&&(KD(0,`
    `),Pu(1,`a`,24),KD(2),iL(3,`translate`),Mv(),KD(4,`
  `)),n&2){let t=d.$implicit,o=RD();xC(),HD(`active`,o.active===t.path),xv(`routerLink`,Zz(7,Fn,t.path)),Yu(`aria-current`,o.active===t.path?`page`:null),xC(),Lv(oL(3,5,t.label))}}var me=(()=>{class n extends p{apiService;pairingState;active;tabBar;plugin;identity;pluginTone=`secondary`;coordinatorTone=`secondary`;channel=null;permitToJoin=null;otaDevice=null;otaProgress=null;groupScan=!1;restartNeeded=0;tabs=[{action:`plugin`,label:`admin.plugin`},{action:`pairing`,label:`admin.pairing`},{action:`group`,label:`admin.group`},{action:`coordinator`,label:`admin.coordinator`}];pages=[{path:`firmware`,label:`admin.firmware`},{path:`command`,label:`tools.command`},{path:`binding`,label:`tools.tabs.bindrep`}];constructor(t,o){super(),this.apiService=t,this.pairingState=o}ngOnInit(){this.apiService.getPlugin().subscribe(t=>{this.plugin=t,this.identity=r$1(t),this.pluginTone=a(t)}),this.apiService.getCoordinator().subscribe(t=>this.channel=i(t)),this.subs.sink=this.pairingState.seconds$.subscribe(t=>this.permitToJoin=t),this.pairingState.refresh().subscribe(),this.apiService.getPluginhealth().subscribe(t$1=>{this.coordinatorTone=t(t$1);let o=s(t$1);this.otaDevice=o.map(i=>i.nwkid).join(`, `)||null,this.otaProgress=o.map(i=>i.progress).join(`, `),this.groupScan=t$1?.GroupStatus===`scan`}),this.apiService.getRestartNeeded().subscribe(t=>this.restartNeeded=t?.RestartNeeded??0)}ngOnChanges(){this.showActiveTab()}ngAfterViewInit(){this.showActiveTab()}showActiveTab(){setTimeout(()=>{let t=this.tabBar?.nativeElement,o=t?.querySelector(`.active`);if(t&&o){let i=o.getBoundingClientRect().left-t.getBoundingClientRect().left;t.scrollLeft+=i-(t.clientWidth-o.clientWidth)/2}})}get radio(){return this.plugin?this.plugin.Zigpy?Un[this.plugin.Mode1]||this.plugin.Mode1||`zigpy`:`ZiGate`:``}get firmware(){return this.plugin?.CoordinatorFirmwareVersion||this.plugin?.FirmwareVersion||`—`}get megahertz(){return this.channel===null?null:2405+5*(this.channel-11)}get pairingOpen(){return(this.permitToJoin??0)>0}get pairingPermanent(){return this.permitToJoin===Ie}get pairingLeft(){return be(this.permitToJoin)}static ɵfac=function(o){return new(o||n)(He(Yee),He(Ze))};static ɵcmp=$u({type:n,selectors:[[`app-admin-tabs`]],viewQuery:function(o,i){if(o&1&&ND(Pn,5),o&2){let s;Ov(s=_v())&&(i.tabBar=s.first)}},inputs:{active:`active`},standalone:!1,features:[yD,Kr$1],decls:79,vars:47,consts:[[`tabBar`,``],[`role`,`status`,1,`figures`],[1,`figure`],[1,`figure-label`],[1,`figure-value`,`text-truncate`],[1,`figure-detail`,`text-truncate`],[1,`figure-value`,`text-truncate`,3,`title`],[`translate`,`admin.status.firmware.detail`,1,`figure-detail`],[1,`figure-value`],[1,`figure-detail`],[`routerLink`,`/admin`,1,`figure`,3,`queryParams`],[1,`dot`],[1,`page-tabs`],[`translate`,`admin.status.pairing.open`,1,`figure-value`],[`translate`,`admin.status.pairing.permanent`,1,`figure-detail`],[`translate`,`admin.status.pairing.closed`,1,`figure-value`],[`routerLink`,`/admin/firmware`,1,`figure`],[1,`dot`,`dot-info`],[`translate`,`admin.status.scanning`,1,`figure-value`,`text-truncate`],[`translate`,`admin.status.groupscan`,1,`figure-detail`],[`routerLink`,`/admin`,1,`figure`,`figure-warning`,3,`queryParams`],[1,`dot`,`dot-warning`],[`translate`,`admin.status.restart.value`,1,`figure-value`],[`routerLink`,`/admin`,1,`page-tab`,3,`queryParams`],[1,`page-tab`,3,`routerLink`]],template:function(o,i){o&1&&(Pu(0,`div`,1),KD(1,`
  `),Pu(2,`div`,2),KD(3,`
    `),Pu(4,`div`,3),Qu(5,`span`),KD(6),iL(7,`translate`),Mv(),KD(8,`
    `),CD(9,Dn,7,2)(10,Rn,9,10)(11,Ln,4,0),Mv(),KD(12,`
  `),Pu(13,`div`,2),KD(14,`
    `),Pu(15,`div`,3),Qu(16,`span`),KD(17),iL(18,`translate`),Mv(),KD(19,`
    `),Pu(20,`div`,4),KD(21),Mv(),KD(22,`
    `),Pu(23,`div`,5),KD(24),Mv(),KD(25,`
  `),Mv(),KD(26,`
  `),Pu(27,`div`,2),KD(28,`
    `),Pu(29,`div`,3),Qu(30,`span`),KD(31),iL(32,`translate`),Mv(),KD(33,`
    `),Pu(34,`div`,6),KD(35),Mv(),KD(36,`
    `),Qu(37,`div`,7),KD(38,`
  `),Mv(),KD(39,`
  `),Pu(40,`div`,2),KD(41,`
    `),Pu(42,`div`,3),Qu(43,`span`),KD(44),iL(45,`translate`),Mv(),KD(46,`
    `),Pu(47,`div`,8),KD(48),Mv(),KD(49,`
    `),Pu(50,`div`,9),KD(51),Mv(),KD(52,`
  `),Mv(),KD(53,`
  `),Pu(54,`a`,10),KD(55,`
    `),Pu(56,`div`,3),KD(57,`
      `),Qu(58,`span`,11),KD(59),iL(60,`translate`),Mv(),KD(61,`
    `),CD(62,jn,5,0)(63,Wn,7,6)(64,zn,7,3),Mv(),KD(65,`
  `),CD(66,Gn,15,5),CD(67,$n,13,5),CD(68,qn,15,8),Mv(),KD(69,`

`),Pu(70,`nav`,12,0),iL(72,`translate`),KD(73,`
  `),ID(74,Zn,5,9,null,null,Vn),ID(76,Hn,5,9,null,null,An),Mv(),KD(78,`
`)),o&2&&(xC(5),Sz(Uz(`dot dot-`,i.pluginTone)),xC(),Lv(oL(7,34,`dashboard.kpi.plugin`)),xC(3),DD(i.identity?.release?9:i.identity?10:11),xC(7),Sz(Uz(`dot dot-`,i.coordinatorTone)),xC(),Lv(oL(18,36,`admin.status.radio`)),xC(4),Lv(i.plugin?.CoordinatorModel||`—`),xC(3),Lv(i.radio),xC(6),Sz(Uz(`dot dot-`,i.coordinatorTone)),xC(),Lv(oL(32,38,`admin.status.firmware`)),xC(3),xv(`title`,i.firmware),xC(),Lv(i.firmware),xC(8),Sz(Uz(`dot dot-`,i.coordinatorTone)),xC(),Lv(oL(45,40,`admin.status.channel`)),xC(4),Lv(i.channel??`—`),xC(3),Lv(i.channel!==null?i.megahertz+` MHz`:``),xC(3),xv(`queryParams`,$z(46,In)),xC(4),HD(`dot-success`,i.pairingOpen)(`dot-secondary`,!i.pairingOpen),xC(),Fv(`
      `,oL(60,42,`admin.status.pairing`),`
    `),xC(3),DD(i.pairingPermanent?62:i.pairingOpen?63:64),xC(4),DD(i.otaDevice?66:-1),xC(),DD(i.groupScan?67:-1),xC(),DD(i.restartNeeded>0?68:-1),xC(2),Yu(`aria-label`,oL(72,44,`admin.tabs.label`)),xC(4),TD(i.tabs),xC(2),TD(i.pages))},dependencies:[wh,VJ,qJ],styles:[`.figures[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem;margin:1rem 0}.figure[_ngcontent-%COMP%]{flex:1 1 9.5rem;min-width:0;padding:.75rem 1rem;color:var(--%NS%bs-body-color);text-decoration:none;background-color:var(--%NS%bs-body-bg);border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}button.figure[_ngcontent-%COMP%]{display:flex;flex-direction:column;text-align:start}a.figure[_ngcontent-%COMP%]:hover, button.figure[_ngcontent-%COMP%]:hover, .figure-active[_ngcontent-%COMP%]{border-color:var(--%NS%bs-primary)}.figure-active[_ngcontent-%COMP%]{box-shadow:inset 0 0 0 1px var(--%NS%bs-primary)}.figure-warning[_ngcontent-%COMP%]{background-color:var(--%NS%bs-warning-bg-subtle);border-color:var(--%NS%bs-warning-border-subtle)}.figure-label[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:center;font-size:.75rem;font-weight:600;color:var(--%NS%bs-secondary-color);text-transform:uppercase;letter-spacing:.04em}.figure-value[_ngcontent-%COMP%]{margin-top:.25rem;font-size:1.375rem;font-weight:600;line-height:1.2;font-variant-numeric:tabular-nums}.figure-detail[_ngcontent-%COMP%]{min-height:1.2rem;font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.page-tabs[_ngcontent-%COMP%]{display:flex;gap:.25rem;overflow-x:auto;margin-bottom:1.25rem;border-bottom:1px solid var(--%NS%bs-border-color)}.page-tab[_ngcontent-%COMP%]{margin-bottom:-1px;padding:.625rem .875rem;color:var(--%NS%bs-secondary-color);white-space:nowrap;border-bottom:2px solid transparent}.page-tab[_ngcontent-%COMP%]:hover{color:var(--%NS%bs-body-color)}.page-tab.active[_ngcontent-%COMP%]{font-weight:600;color:var(--%NS%bs-body-color);border-bottom-color:var(--%NS%bs-primary)}button.page-tab[_ngcontent-%COMP%]{background:none;border-width:0 0 2px}`],changeDetection:1})}return n})();var Un={ZigpyZNP:`Texas Instruments · zigpy-znp`,ZigpyEZSP:`Silicon Labs · bellows`,ZigpydeCONZ:`deCONZ · zigpy-deconz`,ZigpyBLZ:`Bouffalo Lab · zigpy-blz`};function Jn(n,d){if(n&1&&(KD(0,`
          `),Qu(1,`dt`,19),KD(2,`
          `),Pu(3,`dd`),KD(4),Mv(),KD(5,`
        `)),n&2){let t=RD();xC(4),Lv(t.identity.version||`—`)}}function Qn(n,d){n&1&&(KD(0),iL(1,`translate`)),n&2&&Fv(`
            `,oL(1,1,`dashboard.kpi.plugin.detached`),`
          `)}function Yn(n,d){if(n&1&&KD(0),n&2){let t=RD();Fv(`
            `,t.identity?.branch||`—`,`
          `)}}function Kn(n,d){if(n&1&&(KD(0,`
          `),Qu(1,`dt`,20),KD(2,`
          `),Pu(3,`dd`,21),KD(4),Mv(),KD(5,`
        `)),n&2){let t=RD();xC(4),Lv(t.identity.commit)}}function Xn(n,d){n&1&&(KD(0,`
                `),Qu(1,`span`,22),KD(2,`
              `))}function ei(n,d){n&1&&(KD(0,`
                `),Qu(1,`span`,23),KD(2,`
              `))}function ti(n,d){n&1&&(KD(0,`
                `),Qu(1,`span`,24),KD(2,`
              `))}function ni(n,d){n&1&&(KD(0,`
                `),Qu(1,`span`,25),KD(2,`
              `))}function ii(n,d){if(n&1&&(KD(0,`
        `),Pu(1,`pre`,26),KD(2),Mv(),KD(3,`
      `)),n&2){let t=RD();xC(2),Lv(t.output)}}function oi(n,d){if(n&1){let t=nz();KD(0,`
          `),Pu(1,`button`,27),tp(`click`,function(){Wk(t);let i=RD();return $k(i.upgrade())}),KD(2),iL(3,`translate`),Mv(),KD(4,`
          `),Pu(5,`button`,28),tp(`click`,function(){Wk(t);let i=RD(),s=sz(87);return $k(i.confirmRestart(s))}),KD(6),iL(7,`translate`),Mv(),KD(8,`
        `)}n&2&&(xC(2),Fv(`
            `,oL(3,2,`admin.plugin.upgrade.again`),`
          `),xC(4),Fv(`
            `,oL(7,4,`admin.plugin.restart.now`),`
          `))}function ai(n,d){n&1&&(KD(0,`
              `),Qu(1,`span`,30),KD(2,`
            `))}function ri(n,d){if(n&1){let t=nz();KD(0,`
          `),Pu(1,`button`,29),tp(`click`,function(){Wk(t);let i=RD();return $k(i.upgrade())}),KD(2,`
            `),CD(3,ai,3,0),KD(4),iL(5,`translate`),Mv(),KD(6,`
        `)}if(n&2){let t=RD();xC(),xv(`disabled`,t.state===`running`),xC(2),DD(t.state===`running`?3:-1),xC(),Fv(`
            `,oL(5,3,`admin.plugin.upgrade.button`),`
          `)}}function li(n,d){if(n&1){let t=nz();KD(0,`
  `),Pu(1,`div`,31),KD(2,`
    `),Qu(3,`h4`,32),KD(4,`
    `),Pu(5,`button`,33),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`cross`))}),Mv(),KD(6,`
  `),Mv(),KD(7,`
  `),Qu(8,`div`,34),KD(9,`
  `),Pu(10,`div`,35),KD(11,`
    `),Pu(12,`button`,36),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`cancel`))}),Mv(),KD(13,`
    `),Pu(14,`button`,37),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.close(`restart`))}),Mv(),KD(15,`
  `),Mv(),KD(16,`
`)}}var Yt=(()=>{class n{apiService;headerService;modalService;toastr;translate;plugin;identity;state=`idle`;output=``;constructor(t,o,i,s,x){this.apiService=t,this.headerService=o,this.modalService=i,this.toastr=s,this.translate=x}ngOnInit(){this.apiService.getPlugin().subscribe(t=>{this.plugin=t,this.identity=r$1(t)})}upgrade(){this.state=`running`,this.output=``,this.apiService.getUpgradePlugin().pipe(jr$1(()=>{this.state===`running`&&(this.state=`failed`)})).subscribe(t=>{this.output=t?.result??``,t?.ReturnCode===0?(this.state=`done`,this.toastr.success(this.translate.instant(`admin.plugin.update.success`)),this.headerService.setRestart(!0)):(this.state=`failed`,this.toastr.error(this.translate.instant(`admin.plugin.update.error`)))})}confirmRestart(t){this.modalService.open(t,{ariaLabelledBy:`restart-title`}).result.then(()=>this.restart(),()=>{})}restart(){this.apiService.getReloadPlugin().subscribe(()=>{this.toastr.success(this.translate.instant(`admin.plugin.reload.notify`)),this.headerService.setRestart(!1)})}static ɵfac=function(o){return new(o||n)(He(Yee),He(R),He(K0),He(ax),He(eo$1))};static ɵcmp=$u({type:n,selectors:[[`app-admin-plugin`]],standalone:!1,decls:89,vars:18,consts:[[`restartModal`,``],[1,`plugin-grid`],[1,`card`],[1,`card-body`],[`translate`,`admin.plugin.upgrade.title`,1,`card-title`],[`translate`,`admin.plugin.upgrade.subtitle`,1,`hint`],[1,`facts`],[`translate`,`admin.plugin.branch`],[`translate`,`admin.plugin.certified`],[1,`steps`],[1,`step-number`],[`translate`,`admin.plugin.step.upgrade`],[`translate`,`admin.plugin.step.restart`],[`translate`,`admin.plugin.step.restart.hint`,1,`hint`],[1,`actions`],[`translate`,`admin.plugin.restart.title`,1,`card-title`],[1,`action-row`],[`translate`,`admin.plugin.restart.hint`,1,`hint`],[`type`,`button`,1,`btn`,`btn-outline-danger`,3,`click`],[`translate`,`admin.plugin.installed`],[`translate`,`admin.plugin.commit`],[1,`font-monospace`],[`translate`,`admin.plugin.step.upgrade.running`,1,`hint`],[`translate`,`admin.plugin.step.upgrade.done`,1,`hint`],[`translate`,`admin.plugin.step.upgrade.failed`,1,`hint`,`text-danger-emphasis`],[`translate`,`admin.plugin.step.upgrade.hint`,1,`hint`],[1,`console`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`,`disabled`],[`aria-hidden`,`true`,1,`spinner-border`,`spinner-border-sm`,`me-1`],[1,`modal-header`],[`id`,`restart-title`,`translate`,`admin.plugin.reload.alert.title`,1,`modal-title`],[`type`,`button`,`aria-label`,`Close`,1,`btn-close`,3,`click`],[`translate`,`admin.plugin.restart.hint`,1,`modal-body`],[1,`modal-footer`],[`type`,`button`,`translate`,`admin.plugin.reload.alert.cancel`,1,`btn`,`btn-outline-secondary`,3,`click`],[`type`,`button`,`translate`,`admin.plugin.reload.alert.erase`,1,`btn`,`btn-danger`,3,`click`]],template:function(o,i){if(o&1){let s=nz();Pu(0,`div`,1),KD(1,`
  `),Pu(2,`section`,2),KD(3,`
    `),Pu(4,`div`,3),KD(5,`
      `),Qu(6,`h2`,4),KD(7,`
      `),Qu(8,`p`,5),KD(9,`

      `),Pu(10,`dl`,6),KD(11,`
        `),KD(12,`
        `),CD(13,Jn,6,1),Qu(14,`dt`,7),KD(15,`
        `),Pu(16,`dd`),KD(17,`
          `),CD(18,Qn,2,3)(19,Yn,1,1),Mv(),KD(20,`
        `),CD(21,Kn,6,1),Qu(22,`dt`,8),KD(23,`
        `),Pu(24,`dd`),KD(25),Mv(),KD(26,`
      `),Mv(),KD(27,`

      `),Pu(28,`ol`,9),KD(29,`
        `),Pu(30,`li`),KD(31,`
          `),Pu(32,`span`,10),KD(33,`1`),Mv(),KD(34,`
          `),Pu(35,`div`),KD(36,`
            `),Qu(37,`b`,11),KD(38,`
            `),CD(39,Xn,3,0)(40,ei,3,0)(41,ti,3,0)(42,ni,3,0),KD(43,`
          `),Mv(),KD(44,`
        `),Mv(),KD(45,`
        `),Pu(46,`li`),KD(47,`
          `),Pu(48,`span`,10),KD(49,`2`),Mv(),KD(50,`
          `),Pu(51,`div`),KD(52,`
            `),Qu(53,`b`,12),KD(54,`
            `),Qu(55,`span`,13),KD(56,`
          `),Mv(),KD(57,`
        `),Mv(),KD(58,`
      `),Mv(),KD(59,`

      `),CD(60,ii,4,1),Pu(61,`div`,14),KD(62,`
        `),CD(63,oi,9,6)(64,ri,7,5),Mv(),KD(65,`
    `),Mv(),KD(66,`
  `),Mv(),KD(67,`

  `),Pu(68,`section`,2),KD(69,`
    `),Pu(70,`div`,3),KD(71,`
      `),Qu(72,`h2`,15),KD(73,`
      `),Pu(74,`div`,16),KD(75,`
        `),Qu(76,`span`,17),KD(77,`
        `),Pu(78,`button`,18),tp(`click`,function(){Wk(s);let y=sz(87);return $k(i.confirmRestart(y))}),KD(79),iL(80,`translate`),Mv(),KD(81,`
      `),Mv(),KD(82,`
    `),Mv(),KD(83,`
  `),Mv(),KD(84,`
`),Mv(),KD(85,`

`),kD(86,li,17,0,`ng-template`,null,0,sL),KD(88,`
`)}if(o&2){let s;xC(13),DD(i.identity?.release?13:-1),xC(5),DD(i.identity&&!i.identity.release&&!i.identity.gitBranch?18:19),xC(3),DD(i.identity?.commit?21:-1),xC(4),Lv(i.plugin?.CertifiedDbVersion||`—`),xC(7),HD(`step-now`,i.state===`idle`||i.state===`running`)(`step-done`,i.state===`done`)(`step-failed`,i.state===`failed`),xC(7),DD((s=i.state)===`running`?39:s===`done`?40:s===`failed`?41:42),xC(9),HD(`step-now`,i.state===`done`),xC(12),DD(i.output?60:-1),xC(3),DD(i.state===`done`?63:64),xC(16),Fv(`
          `,oL(80,16,`admin.plugin.restart.button`),`
        `)}},dependencies:[VJ,qJ],styles:[`.plugin-grid[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1.25rem;align-items:flex-start}.plugin-grid[_ngcontent-%COMP%] > .card[_ngcontent-%COMP%]{flex:1 1 22rem;min-width:0}.card-title[_ngcontent-%COMP%]{margin-bottom:.25rem;font-size:1rem;font-weight:600}.hint[_ngcontent-%COMP%]{display:block;font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]{display:grid;grid-template-columns:max-content auto;gap:.375rem 1.25rem;margin:1rem 0}.facts[_ngcontent-%COMP%]   dt[_ngcontent-%COMP%]{font-weight:400;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]   dd[_ngcontent-%COMP%]{margin:0;overflow-wrap:anywhere}.steps[_ngcontent-%COMP%]{margin:0 0 1rem;padding:0;list-style:none}.steps[_ngcontent-%COMP%]   li[_ngcontent-%COMP%]{display:flex;gap:.75rem;align-items:flex-start;padding:.625rem 0;border-top:1px solid var(--%NS%bs-border-color-translucent)}.steps[_ngcontent-%COMP%]   li[_ngcontent-%COMP%]:first-child{border-top:0}.step-number[_ngcontent-%COMP%]{display:inline-flex;flex:none;align-items:center;justify-content:center;width:1.625rem;height:1.625rem;font-size:.8125rem;font-weight:600;color:var(--%NS%bs-secondary-color);background-color:var(--%NS%bs-secondary-bg);border-radius:50%}.step-now[_ngcontent-%COMP%]{color:#fff;background-color:var(--%NS%bs-primary)}.step-done[_ngcontent-%COMP%]{color:#fff;background-color:var(--%NS%bs-success)}.step-failed[_ngcontent-%COMP%]{color:#fff;background-color:var(--%NS%bs-danger)}.console[_ngcontent-%COMP%]{max-height:18rem;margin:0 0 1rem;padding:.75rem .875rem;overflow:auto;font-size:.78rem;color:#d7dae0;white-space:pre-wrap;background-color:#16181d;border-radius:var(--%NS%bs-border-radius)}.actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;justify-content:flex-end}.action-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem;align-items:center;justify-content:space-between;margin-top:.5rem}.action-row[_ngcontent-%COMP%]   .hint[_ngcontent-%COMP%]{flex:1 1 14rem}`],changeDetection:1})}return n})();var si=n=>({ep:n});var ci=(n,d)=>d.nwkId;var mi=(n,d)=>d.Ep;var pi=(n,d)=>d.ClusterId;function _i(n,d){if(n&1&&(KD(0),Pu(1,`span`,28),KD(2),Mv(),KD(3,`
            `)),n&2){let t=d.item;Fv(`
              `,t.ZDeviceName,` `),xC(2),Fv(`· `,t._NwkId)}}function xi(n,d){if(n&1){let t=nz();KD(0,`
          `),Pu(1,`ng-select`,27),iL(2,`translate`),iL(3,`translate`),xO(),iI(`ngModelChange`,function(i){Wk(t);let s=RD();return Fz(s.router,i)||(s.router=i),$k(i)}),KD(4,`
            `),kD(5,_i,4,2,`ng-template`,21),KD(6,`
          `),Mv(),KD(7,`
        `)}if(n&2){let t=RD();xC(),xv(`items`,t.routers),nI(`ngModel`,t.router),xv(`searchable`,!0)(`clearable`,!1)(`placeholder`,oL(2,6,`admin.provisioning.router.placeholder`)),Yu(`aria-label`,oL(3,8,`admin.provisioning.router.placeholder`)),PO()}}function ui(n,d){if(n&1&&(KD(0,`
            `),Pu(1,`div`,32),KD(2),Mv(),KD(3,`
            `),Pu(4,`div`,33),KD(5,`
              `),Qu(6,`div`,34),KD(7,`
            `),Mv(),KD(8,`
          `)),n&2){let t=RD(2);xC(2),Lv(t.left),xC(2),Yu(`aria-valuenow`,t.progress),xC(2),BD(`width`,t.progress,`%`)}}function gi(n,d){if(n&1){let t=nz();KD(0,`
              `),Pu(1,`button`,35),tp(`click`,function(){Wk(t);let i=RD(2);return $k(i.extend())}),KD(2),iL(3,`translate`),Mv(),KD(4,`
            `)}if(n&2){let t=RD(2);xC(),xv(`disabled`,!t.canOpen),xC(),Fv(`
                `,oL(3,2,`admin.provisioning.extend.button`),`
              `)}}function fi(n,d){if(n&1){let t=nz();KD(0,`
          `),Pu(1,`span`,29),KD(2),iL(3,`translate`),Mv(),KD(4,`
          `),CD(5,ui,9,4),Pu(6,`div`,30),KD(7,`
            `),Pu(8,`button`,31),tp(`click`,function(){Wk(t);let i=RD();return $k(i.stop())}),KD(9),iL(10,`translate`),Mv(),KD(11,`
            `),CD(12,gi,5,4),Mv(),KD(13,`
        `)}if(n&2){let t=RD();xC(2),Fv(`
            `,oL(3,4,t.permanent?`admin.provisioning.state.permanent`:`admin.provisioning.state.open`),`
          `),xC(3),DD(t.permanent?-1:5),xC(4),Fv(`
              `,oL(10,6,`admin.provisioning.stop.button`),`
            `),xC(3),DD(t.permanent?-1:12)}}function Ci(n,d){if(n&1){let t=nz();KD(0,`
          `),Qu(1,`span`,36),KD(2,`
          `),Pu(3,`div`,30),KD(4,`
            `),Pu(5,`button`,35),tp(`click`,function(){Wk(t);let i=RD();return $k(i.openPairing())}),KD(6),iL(7,`translate`),Mv(),KD(8,`
          `),Mv(),KD(9,`
        `)}if(n&2){let t=RD();xC(5),xv(`disabled`,!t.canOpen),xC(),Fv(`
              `,oL(7,2,`admin.provisioning.open.button`),`
            `)}}function vi(n,d){n&1&&(KD(0,`
        `),Pu(1,`div`,37),KD(2,`
          `),Qu(3,`span`,38),KD(4,`
          `),Qu(5,`span`,39),KD(6,`
        `),Mv(),KD(7,`
      `))}function bi(n,d){n&1&&(KD(0,`
        `),Qu(1,`p`,40),KD(2,`
      `))}function hi(n,d){if(n&1&&(KD(0,`
                `),Pu(1,`b`),KD(2),Mv(),KD(3,`
                `),Pu(4,`span`,44),KD(5),Mv(),KD(6,`
              `)),n&2){let t=RD().$implicit;xC(2),Lv(d),xC(3),Fv(` · `,t.nwkId)}}function wi(n,d){if(n&1&&(KD(0,`
                `),Pu(1,`b`,45),KD(2),Mv(),KD(3,`
              `)),n&2){let t=RD().$implicit;xC(2),Lv(t.nwkId)}}function Si(n,d){n&1&&(KD(0,`
                `),Qu(1,`span`,46),KD(2,`
              `))}function yi(n,d){if(n&1&&(KD(0,`
            `),Pu(1,`p`,47),KD(2),iL(3,`translate`),Mv(),KD(4,`
          `)),n&2){let t=RD().$implicit,o=RD();xC(2),Lv(oL(3,1,o.hintOf(t)))}}function Ei(n,d){if(n&1&&(KD(0,`
                `),Qu(1,`dt`,50),KD(2,`
                `),Pu(3,`dd`),KD(4),Mv(),KD(5,`
              `)),n&2){let t=RD();xC(4),Lv(t.Model)}}function Ti(n,d){if(n&1&&KD(0),n&2){let t=RD(2);YD(`
                    \xB7 `,t.ZDeviceID,` `,t.ZDeviceIDDesc,`
                  `)}}function Pi(n,d){if(n&1&&(KD(0,`
                `),Qu(1,`dt`,51),KD(2,`
                `),Pu(3,`dd`),KD(4),CD(5,Ti,1,2),Mv(),KD(6,`
              `)),n&2){let t=RD();xC(4),YD(`
                  `,t.ProfileId,` `,t.ProfileIdDesc,`
                  `),xC(),DD(t.ZDeviceID?5:-1)}}function Ii(n,d){if(n&1&&(KD(0,`
                    `),Pu(1,`span`,52),KD(2),Mv(),KD(3,`
                  `)),n&2){let t=d.$implicit;xC(2),YD(``,t.ClusterId,` `,t.ClusterDesc)}}function ki(n,d){if(n&1&&(KD(0,`
                `),Pu(1,`dt`),KD(2),iL(3,`translate`),Mv(),KD(4,`
                `),Pu(5,`dd`),KD(6,`
                  `),ID(7,Ii,4,2,null,null,pi),Mv(),KD(9,`
              `)),n&2){let t=d.$implicit;xC(2),Lv(aL(3,1,`admin.provisioning.field.endpoint`,Zz(4,si,t.Ep))),xC(5),TD(t.Clusters)}}function Mi(n,d){if(n&1&&(KD(0,`
                `),Qu(1,`dt`,53),KD(2,`
                `),Pu(3,`dd`),KD(4),Mv(),KD(5,`
              `)),n&2){let t=RD(2).$implicit,o=RD();xC(4),Lv(o.widgetsOf(t).join(`, `))}}function Oi(n,d){if(n&1&&(KD(0,`
            `),Pu(1,`dl`,48),KD(2,`
              `),CD(3,Ei,6,1),Pu(4,`dt`),KD(5,`IEEE`),Mv(),KD(6,`
              `),Pu(7,`dd`,45),KD(8),Mv(),KD(9,`
              `),Qu(10,`dt`,49),KD(11,`
              `),Pu(12,`dd`),KD(13),iL(14,`translate`),Mv(),KD(15,`
              `),CD(16,Pi,7,3),ID(17,ki,10,6,null,null,mi),CD(19,Mi,6,1),Mv(),KD(20,`
          `)),n&2){let t=d,o=RD().$implicit,i=RD();xC(3),DD(t.Model?3:-1),xC(5),Lv(t.IEEE),xC(5),Lv(oL(14,5,`admin.provisioning.certified.`+i.certified(t.PluginCertified))),xC(3),DD(t.ProfileId?16:-1),xC(),TD(t.Ep),xC(2),DD(i.widgetsOf(o).length?19:-1)}}function Ni(n,d){if(n&1&&(KD(0,`
        `),Pu(1,`div`,41),KD(2,`
          `),Pu(3,`div`,42),KD(4,`
            `),Pu(5,`div`),KD(6,`
              `),CD(7,hi,7,2)(8,wi,4,1),CD(9,Si,3,0),Mv(),KD(10,`
            `),Pu(11,`span`,43),KD(12),iL(13,`translate`),Mv(),KD(14,`
          `),Mv(),KD(15,`
          `),CD(16,yi,5,3),CD(17,Oi,21,7),Mv(),KD(18,`
      `)),n&2){let t,o,i=d.$implicit,s=RD();xC(7),DD((t=s.titleOf(i))?7:8,t),xC(2),DD(i.greenPower?9:-1),xC(2),HD(`text-bg-primary`,i.status===`joining`)(`text-bg-success`,i.status===`inDB`)(`text-bg-danger`,i.status===`Failed`)(`text-bg-warning`,i.status===`Unexpected`),xC(),Fv(`
              `,oL(13,13,`admin.provisioning.status.`+i.status),`
            `),xC(4),DD(i.status!==`inDB`?16:-1),xC(),DD((o=i.hardware)?17:-1,o)}}function Bi(n,d){if(n&1&&(KD(0,`
            `),Pu(1,`span`,28),KD(2),Mv(),KD(3,`
          `)),n&2){let t=RD(2).item;xC(2),Fv(`· `,t._NwkId)}}function Fi(n,d){if(n&1&&(KD(0,`
          `),CD(1,Bi,4,1),Qu(2,`span`,54),KD(3,`
        `)),n&2){let t=RD().item;xC(),DD(t.ZDeviceName!==t._NwkId?1:-1)}}function Vi(n,d){if(n&1&&(KD(0,`
          `),Pu(1,`span`,28),KD(2),Mv(),KD(3,`
        `)),n&2){let t=RD().item;xC(2),YD(`· `,t._NwkId,``,t.Model?` · `+t.Model:``)}}function Ai(n,d){if(n&1&&(KD(0),CD(1,Fi,4,1)(2,Vi,4,2)),n&2){let t=d.item;Fv(`
        `,t.ZDeviceName,`
        `),xC(),DD(t.GreenPower?1:2)}}function Di(n,d){if(n&1&&(KD(0,`
          `),Pu(1,`span`,28),KD(2),Mv(),KD(3,`
        `)),n&2){let t=RD().item;xC(2),Fv(`· `,t._NwkId)}}function Ri(n,d){if(n&1&&(KD(0),CD(1,Di,4,1)),n&2){let t=d.item;Fv(`
        `,t.ZDeviceName,`
        `),xC(),DD(t.GreenPower&&t.ZDeviceName!==t._NwkId?1:-1)}}function Li(n,d){if(n&1){let t=nz();KD(0,`
      `),Pu(1,`div`,23),KD(2,`
        `),Pu(3,`div`),KD(4,`
          `),Qu(5,`b`,55),KD(6,`
          `),Qu(7,`span`,56),KD(8,`
        `),Mv(),KD(9,`
        `),Pu(10,`button`,26),tp(`click`,function(){Wk(t);let i=RD();return $k(i.fullReset())}),KD(11),iL(12,`translate`),Mv(),KD(13,`
      `),Mv(),KD(14,`
    `)}if(n&2){let t=RD();xC(10),xv(`disabled`,!t.device),xC(),Fv(`
          `,oL(12,2,`admin.fullreset.button`),`
        `)}}var ji=5e3;var Kt=(()=>{class n extends p{apiService;pairingState;toastr;translate;mode=`all`;routers=[];router=null;seconds=null;joined=[];devices=[];greenPower=[];paired=[];device=null;polling=null;constructor(t,o,i,s){super(),this.apiService=t,this.pairingState=o,this.toastr=i,this.translate=s}ngOnInit(){this.subs.sink=this.pairingState.seconds$.subscribe(t=>this.seconds=t),this.pairingState.refresh().subscribe(t=>{t>0&&this.startPolling()}),this.apiService.getZDevices(!0).subscribe(t=>{this.routers=t.filter(o=>o.LogicalType===`Router`||o.LogicalType===`Coordinator`)}),this.loadDevices()}ngOnDestroy(){this.polling?.unsubscribe(),super.ngOnDestroy()}get open(){return(this.seconds??0)>0}get permanent(){return this.seconds===Ie}get left(){return be(this.seconds)}get progress(){return Math.min(100,Math.round((this.seconds??0)*100/qe))}get canOpen(){return this.mode===`all`||!!this.router}get greenPowerDevice(){return this.greenPower.find(t=>t._NwkId===this.device)}openPairing(){this.mode===`all`?this.apiService.getNewHardware(!0).subscribe(()=>{this.joined=[],this.opened()}):this.extend()}extend(){this.apiService.putPermitToJoin(this.permitToJoin(qe)).subscribe(()=>this.opened())}stop(){this.apiService.putPermitToJoin(this.permitToJoin(0)).subscribe(()=>{this.toastr.success(this.translate.instant(`admin.permittojoin.stop.notify`)),this.pairingState.refresh().subscribe()})}fullReset(){this.device&&this.apiService.putPairingFullReset(this.device).subscribe(()=>this.toastr.success(this.translate.instant(`admin.fullreset.notify`)))}recreateWidgets(){let t=this.greenPowerDevice,o=this.device,i=t?this.apiService.putRecreateGreenPowerWidgets(t.IEEE):o?this.apiService.putRecreateWidgets(o):null;i&&i.subscribe(()=>this.toastr.success(this.translate.instant(`admin.recreate.notify`)))}searchDevice(t,o){let i=t.toLowerCase();return[o.ZDeviceName,o._NwkId,o.Model].some(s=>s?.toLowerCase().includes(i))}deviceOf(t){return this.devices.find(o=>o._NwkId===t)}titleOf(t){return(t.greenPower?void 0:this.deviceOf(t.nwkId)?.ZDeviceName)||t.hardware?.Model}widgetsOf(t){return(t.greenPower?t.hardware?.WidgetList:this.deviceOf(t.nwkId)?.WidgetList)??[]}hintOf(t){return`admin.provisioning.hint.`+(t.greenPower?`gp.`:``)+t.status}certified(t){return t===`yes`?`yes`:t===`no`?`no`:`unknown`}permitToJoin(t){let o={PermitToJoin:t};return this.mode===`router`&&this.router&&(o.Router=this.router),o}opened(){this.toastr.success(this.translate.instant(`admin.permittojoin.4min.notify`)),this.pairingState.set(qe),this.startPolling()}startPolling(){this.polling||(this.polling=hn$1(0,ji).pipe(Ai$1(()=>this.apiService.getReceiveNewHardware())).subscribe(t=>{this.receive(t),this.pairingState.refresh().subscribe(()=>{!this.open&&!this.joined.some(o=>o.status===`joining`)&&(this.polling?.unsubscribe(),this.polling=null)})}))}receive(t){let o=!1;for(let i of t?.NewDevices??[]){let s=i.ProvisionStatus||`joining`,x=this.joined.find(y=>y.nwkId===i.NwkId);x?(x.status=s,x.hardware=i.ProvisionStatus?i:x.hardware,x.greenPower=x.greenPower||!!i.GreenPower):this.joined.unshift({nwkId:i.NwkId,status:s,hardware:i.ProvisionStatus?i:void 0,greenPower:!!i.GreenPower}),o=o||!!i.ProvisionStatus}o&&this.loadDevices()}loadDevices(){this.apiService.getZDeviceName().subscribe(t=>{this.devices=t??[],this.listPaired()}),this.apiService.getRawZgpDevices().pipe(Y(()=>ge([]))).subscribe(t=>{this.greenPower=(Array.isArray(t)?t:[]).map(i$1),this.listPaired()})}listPaired(){this.paired=[...this.devices,...this.greenPower.map(t=>x(w({},t),{ZDeviceName:t.Model||t._NwkId}))]}static ɵfac=function(o){return new(o||n)(He(Yee),He(Ze),He(ax),He(eo$1))};static ɵcmp=$u({type:n,selectors:[[`app-admin-provisioning`]],standalone:!1,features:[yD],decls:95,vars:27,consts:[[1,`provisioning-row`],[1,`card`,`pair-card`],[1,`card-body`],[`translate`,`admin.provisioning.pair.title`,1,`card-title`],[`translate`,`admin.provisioning.pair.subtitle`,1,`hint`],[`role`,`radiogroup`,1,`modes`],[1,`mode`],[`type`,`radio`,`name`,`pairing-mode`,`value`,`all`,1,`form-check-input`,3,`ngModelChange`,`ngModel`],[`translate`,`admin.provisioning.mode.all`],[`translate`,`admin.provisioning.mode.all.hint`,1,`hint`],[`type`,`radio`,`name`,`pairing-mode`,`value`,`router`,1,`form-check-input`,3,`ngModelChange`,`ngModel`],[`translate`,`admin.provisioning.mode.router`],[`translate`,`admin.provisioning.mode.router.hint`,1,`hint`],[1,`pair-state`],[1,`card`,`feed-card`],[`translate`,`admin.provisioning.joined.title`,1,`card-title`],[`translate`,`admin.provisioning.joined.subtitle`,1,`hint`],[1,`card`],[`translate`,`admin.provisioning.paired.title`,1,`card-title`],[`translate`,`admin.provisioning.paired.subtitle`,1,`hint`],[`bindLabel`,`ZDeviceName`,`bindValue`,`_NwkId`,1,`device-select`,3,`ngModelChange`,`items`,`ngModel`,`searchable`,`searchFn`,`placeholder`],[`ng-option-tmp`,``],[`ng-label-tmp`,``],[1,`action-row`],[`translate`,`admin.provisioning.recreate.title`],[`translate`,`admin.provisioning.recreate.hint`,1,`hint`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`,`disabled`],[`bindLabel`,`ZDeviceName`,`bindValue`,`_NwkId`,3,`ngModelChange`,`items`,`ngModel`,`searchable`,`clearable`,`placeholder`],[1,`text-body-secondary`],[1,`badge`,`rounded-pill`,`text-bg-success`],[1,`actions`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`],[`aria-live`,`polite`,1,`timer`],[`role`,`progressbar`,`aria-valuemin`,`0`,`aria-valuemax`,`100`,1,`progress`],[1,`progress-bar`,`bg-success`],[`type`,`button`,1,`btn`,`btn-success`,3,`click`,`disabled`],[`translate`,`admin.provisioning.state.closed`,1,`badge`,`rounded-pill`,`text-bg-light`,`border`],[1,`joined`,`waiting`],[`aria-hidden`,`true`,1,`spinner-grow`,`spinner-grow-sm`,`text-primary`],[`translate`,`admin.provisioning.joined.waiting`],[`translate`,`admin.provisioning.joined.empty`,1,`empty`],[1,`joined`],[1,`joined-head`],[1,`badge`,`rounded-pill`],[1,`font-monospace`,`text-body-secondary`],[1,`font-monospace`],[`translate`,`admin.provisioning.greenpower`,1,`badge`,`rounded-pill`,`text-bg-info`,`ms-2`],[1,`hint`,`mb-1`],[1,`facts`],[`translate`,`admin.provisioning.field.certified`],[`translate`,`admin.provisioning.field.model`],[`translate`,`admin.provisioning.field.type`],[1,`cluster`],[`translate`,`admin.provisioning.field.widgets`],[`translate`,`device.byname.greenpower`,1,`badge`,`rounded-pill`,`text-bg-info`,`ms-2`],[`translate`,`admin.provisioning.reset.title`],[`translate`,`admin.provisioning.reset.hint`,1,`hint`]],template:function(o,i){o&1&&(Pu(0,`div`,0),KD(1,`
  `),Pu(2,`section`,1),KD(3,`
    `),Pu(4,`div`,2),KD(5,`
      `),Qu(6,`h2`,3),KD(7,`
      `),Qu(8,`p`,4),KD(9,`

      `),Pu(10,`div`,5),iL(11,`translate`),KD(12,`
        `),Pu(13,`label`,6),KD(14,`
          `),Pu(15,`input`,7),xO(),iI(`ngModelChange`,function(x){return Fz(i.mode,x)||(i.mode=x),x}),Mv(),KD(16,`
          `),Pu(17,`span`),KD(18,`
            `),Qu(19,`b`,8),KD(20,`
            `),Qu(21,`span`,9),KD(22,`
          `),Mv(),KD(23,`
        `),Mv(),KD(24,`
        `),Pu(25,`label`,6),KD(26,`
          `),Pu(27,`input`,10),xO(),iI(`ngModelChange`,function(x){return Fz(i.mode,x)||(i.mode=x),x}),Mv(),KD(28,`
          `),Pu(29,`span`),KD(30,`
            `),Qu(31,`b`,11),KD(32,`
            `),Qu(33,`span`,12),KD(34,`
          `),Mv(),KD(35,`
        `),Mv(),KD(36,`
        `),CD(37,xi,8,10),Mv(),KD(38,`

      `),Pu(39,`div`,13),KD(40,`
        `),CD(41,fi,14,8)(42,Ci,10,4),Mv(),KD(43,`
    `),Mv(),KD(44,`
  `),Mv(),KD(45,`

  `),Pu(46,`section`,14),KD(47,`
    `),Pu(48,`div`,2),KD(49,`
      `),Qu(50,`h2`,15),KD(51,`
      `),Qu(52,`p`,16),KD(53,`

      `),CD(54,vi,8,0)(55,bi,3,0),ID(56,Ni,19,15,null,null,ci),Mv(),KD(58,`
  `),Mv(),KD(59,`
`),Mv(),KD(60,`

`),Pu(61,`section`,17),KD(62,`
  `),Pu(63,`div`,2),KD(64,`
    `),Qu(65,`h2`,18),KD(66,`
    `),Qu(67,`p`,19),KD(68,`
    `),Pu(69,`ng-select`,20),iL(70,`translate`),iL(71,`translate`),xO(),iI(`ngModelChange`,function(x){return Fz(i.device,x)||(i.device=x),x}),KD(72,`
      `),kD(73,Ai,3,2,`ng-template`,21),KD(74,`
      `),kD(75,Ri,2,2,`ng-template`,22),KD(76,`
    `),Mv(),KD(77,`

    `),CD(78,Li,15,4),Pu(79,`div`,23),KD(80,`
      `),Pu(81,`div`),KD(82,`
        `),Qu(83,`b`,24),KD(84,`
        `),Qu(85,`span`,25),KD(86,`
      `),Mv(),KD(87,`
      `),Pu(88,`button`,26),tp(`click`,function(){return i.recreateWidgets()}),KD(89),iL(90,`translate`),Mv(),KD(91,`
    `),Mv(),KD(92,`
  `),Mv(),KD(93,`
`),Mv(),KD(94,`
`)),o&2&&(xC(10),Yu(`aria-label`,oL(11,19,`admin.provisioning.pair.title`)),xC(3),HD(`selected`,i.mode===`all`),xC(2),nI(`ngModel`,i.mode),PO(),xC(10),HD(`selected`,i.mode===`router`),xC(2),nI(`ngModel`,i.mode),PO(),xC(10),DD(i.mode===`router`?37:-1),xC(4),DD(i.open?41:42),xC(13),DD(i.open?54:i.joined.length===0?55:-1),xC(2),TD(i.joined),xC(13),xv(`items`,i.paired),nI(`ngModel`,i.device),xv(`searchable`,!0)(`searchFn`,i.searchDevice)(`placeholder`,oL(70,21,`admin.provisioning.paired.placeholder`)),Yu(`aria-label`,oL(71,23,`admin.provisioning.paired.placeholder`)),PO(),xC(9),DD(i.greenPowerDevice?-1:78),xC(10),xv(`disabled`,!i.device),xC(),Fv(`
        `,oL(90,25,`admin.recreate.button`),`
      `))},dependencies:[yp,Ef,qo$1,yo$1,tD,Lu,Hu,VJ,qJ],styles:[`.provisioning-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1.25rem;align-items:flex-start;margin-bottom:1.25rem}.pair-card[_ngcontent-%COMP%]{flex:1 1 20rem;max-width:28rem}.feed-card[_ngcontent-%COMP%]{flex:999 1 28rem;min-width:0}.card-title[_ngcontent-%COMP%]{margin-bottom:.25rem;font-size:1rem;font-weight:600}.hint[_ngcontent-%COMP%]{display:block;font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.modes[_ngcontent-%COMP%]{display:flex;flex-direction:column;gap:.625rem;margin-top:1rem}.mode[_ngcontent-%COMP%]{display:flex;gap:.625rem;align-items:flex-start;padding:.75rem;cursor:pointer;border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}.mode[_ngcontent-%COMP%]   input[_ngcontent-%COMP%]{flex:none;margin-top:.2rem}.mode.selected[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle);border-color:var(--%NS%bs-primary)}.pair-state[_ngcontent-%COMP%]{margin-top:1rem;padding-top:.875rem;border-top:1px solid var(--%NS%bs-border-color-translucent)}.timer[_ngcontent-%COMP%]{margin:.375rem 0 .5rem;font-size:2.5rem;font-weight:600;font-variant-numeric:tabular-nums;line-height:1}.progress[_ngcontent-%COMP%]{height:.375rem}.actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.875rem}.empty[_ngcontent-%COMP%]{margin:1rem 0 0;color:var(--%NS%bs-secondary-color)}.joined[_ngcontent-%COMP%]{margin-top:.75rem;padding:.75rem .875rem;border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}.joined.waiting[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:center;font-weight:600}.joined-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem .75rem;align-items:center;justify-content:space-between;margin-bottom:.375rem}.facts[_ngcontent-%COMP%]{display:grid;grid-template-columns:max-content auto;gap:.125rem .875rem;margin:0;font-size:.8125rem}.facts[_ngcontent-%COMP%]   dt[_ngcontent-%COMP%]{font-weight:400;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]   dd[_ngcontent-%COMP%]{margin:0;overflow-wrap:anywhere}.cluster[_ngcontent-%COMP%]{display:inline-block;margin:.125rem .25rem .125rem 0;padding:0 .375rem;font-size:.75rem;background-color:var(--%NS%bs-tertiary-bg);border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-sm)}.device-select[_ngcontent-%COMP%]{max-width:30rem;margin:.75rem 0 .25rem}.action-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem;align-items:center;justify-content:space-between;padding:.75rem 0;border-top:1px solid var(--%NS%bs-border-color-translucent)}.action-row[_ngcontent-%COMP%] > div[_ngcontent-%COMP%]{flex:1 1 18rem}.action-row[_ngcontent-%COMP%]:last-child{padding-bottom:0}`],changeDetection:1})}return n})();var zi=[`terminal`];var Gi=n=>({type:n});var $i=n=>({channel:n});var qi=(n,d)=>({command:n,model:d});var Zi=n=>({nwk:n});var Hi=(n,d)=>d.ieee;var Ui=(n,d)=>d.Seq;var Ji=(n,d)=>d.Name;function Qi(n,d){n&1&&(KD(0,`
        `),Pu(1,`div`,19),KD(2),iL(3,`translate`),Pu(4,`a`,20),KD(5),iL(6,`translate`),Mv(),KD(7,`
        `),Mv(),KD(8,`
      `)),n&2&&(xC(2),Fv(`
          `,oL(3,2,`admin.gp.proxy.note`),`
          `),xC(3),Lv(oL(6,4,`admin.gp.proxy.link`)))}function Yi(n,d){if(n&1){let t=nz();KD(0,`
              `),Pu(1,`label`,7),KD(2,`
                `),Pu(3,`input`,8),xO(),iI(`ngModelChange`,function(i){Wk(t);let s=RD(2);return Fz(s.model,i)||(s.model=i),$k(i)}),Mv(),KD(4,`
                `),Pu(5,`span`),KD(6,`
                  `),Pu(7,`b`),KD(8),Mv(),KD(9,`
                  `),Pu(10,`span`,22),KD(11),Mv(),KD(12,`
                `),Mv(),KD(13,`
              `),Mv(),KD(14,`
            `)}if(n&2){let t=d.$implicit,o=RD(2);xC(),HD(`selected`,o.model===t.Name),xC(2),xv(`value`,t.Name),nI(`ngModel`,o.model),xv(`disabled`,o.open),PO(),xC(5),Lv(o.typeLabel(t)),xC(3),Lv(o.typeHint(t))}}function Ki(n,d){if(n&1&&(KD(0,`
          `),Pu(1,`div`,21),KD(2,`
            `),ID(3,Yi,15,7,null,null,Ji),Mv(),KD(5,`
        `)),n&2){let t=RD();xC(3),TD(t.models)}}function Xi(n,d){if(n&1){let t=nz();KD(0,`
          `),Qu(1,`span`,23),KD(2,`
          `),Pu(3,`div`,24),KD(4),Mv(),KD(5,`
          `),Pu(6,`div`,25),KD(7,`
            `),Qu(8,`div`,26),KD(9,`
          `),Mv(),KD(10,`
          `),Pu(11,`p`,27),KD(12),iL(13,`translate`),Mv(),KD(14,`
          `),Pu(15,`div`,28),KD(16,`
            `),Pu(17,`button`,29),tp(`click`,function(){Wk(t);let i=RD();return $k(i.stop())}),KD(18),iL(19,`translate`),Mv(),KD(20,`
          `),Mv(),KD(21,`
        `)}if(n&2){let t=RD();xC(4),Lv(t.left),xC(2),Yu(`aria-valuenow`,t.progress),xC(2),BD(`width`,t.progress,`%`),xC(4),Lv(aL(13,6,`admin.gp.state.type`,Zz(11,Gi,t.pairingAs))),xC(6),Fv(`
              `,oL(19,9,`admin.provisioning.stop.button`),`
            `)}}function eo(n,d){n&1&&(KD(0,`
            `),Qu(1,`p`,32),KD(2,`
          `))}function to(n,d){if(n&1){let t=nz();KD(0,`
          `),Qu(1,`span`,30),KD(2,`
          `),Pu(3,`div`,28),KD(4,`
            `),Pu(5,`button`,31),tp(`click`,function(){Wk(t);let i=RD();return $k(i.openPairing())}),KD(6),iL(7,`translate`),Mv(),KD(8,`
          `),Mv(),KD(9,`
          `),CD(10,eo,3,0)}if(n&2){let t=RD();xC(5),xv(`disabled`,!t.feed||!t.typePicked),xC(),Fv(`
              `,oL(7,3,`admin.provisioning.open.button`),`
            `),xC(4),DD(t.typePicked?-1:10)}}function no(n,d){if(n&1&&(KD(0,`
          `),Pu(1,`p`,27),KD(2),iL(3,`translate`),Mv(),KD(4,`
        `)),n&2){let t=RD();xC(2),Lv(aL(3,1,`admin.provisioning.gp.channel`,Zz(4,$i,t.feed.Channel)))}}function io(n,d){n&1&&(KD(0,`
        `),Pu(1,`div`,33),KD(2,`
          `),Qu(3,`span`,34),KD(4,`
          `),Qu(5,`span`,35),KD(6,`
        `),Mv(),KD(7,`
      `))}function oo(n,d){n&1&&(KD(0,`
        `),Qu(1,`p`,36),KD(2,`
      `))}function ao(n,d){n&1&&(KD(0,`
            `),Pu(1,`p`,41),KD(2),iL(3,`translate`),Mv(),KD(4,`
          `)),n&2&&(xC(2),Lv(oL(3,1,d)))}function ro(n,d){if(n&1&&(KD(0,`
                `),Qu(1,`dt`,45),KD(2,`
                `),Pu(3,`dd`),KD(4),Mv(),KD(5,`
              `)),n&2){let t=RD();xC(4),Lv(t.WidgetList.join(`, `))}}function lo(n,d){if(n&1&&(KD(0,`
            `),Pu(1,`dl`,42),KD(2,`
              `),Pu(3,`dt`),KD(4,`IEEE`),Mv(),KD(5,`
              `),Pu(6,`dd`,43),KD(7),Mv(),KD(8,`
              `),Qu(9,`dt`,44),KD(10,`
              `),Pu(11,`dd`),KD(12),Mv(),KD(13,`
              `),CD(14,ro,6,1),Mv(),KD(15,`
          `)),n&2){let t=d,o=RD(2);xC(7),Lv(t.IEEE),xC(5),Fv(`Green Power · `,o.deviceType(t)),xC(2),DD(t.WidgetList?.length?14:-1)}}function so(n,d){if(n&1&&(KD(0,`
        `),Pu(1,`div`,37),KD(2,`
          `),Pu(3,`div`,38),KD(4,`
            `),Pu(5,`div`),KD(6,`
              `),Pu(7,`b`),KD(8),Mv(),KD(9,`
              `),Pu(10,`span`,39),KD(11),Mv(),KD(12,`
            `),Mv(),KD(13,`
            `),Pu(14,`span`,40),KD(15),iL(16,`translate`),Mv(),KD(17,`
          `),Mv(),KD(18,`
          `),CD(19,ao,5,3),CD(20,lo,16,3),Mv(),KD(21,`
      `)),n&2){let t,o,i=d.$implicit,s=RD();xC(8),Lv(i.record?.Model||i.srcId),xC(3),Fv(` · `,i.srcId),xC(3),HD(`text-bg-primary`,i.status===`joining`)(`text-bg-success`,i.status===`inDB`)(`text-bg-warning`,i.status===`Unexpected`)(`text-bg-secondary`,i.status===`removed`),xC(),Fv(`
              `,oL(16,13,i.status===`removed`?`admin.gp.status.removed`:`admin.provisioning.status.`+i.status),`
            `),xC(4),DD((t=s.statusHint(i))?19:-1,t),xC(),DD((o=i.record)?20:-1,o)}}function co(n,d){n&1&&(KD(0,`
        `),Pu(1,`div`,46),KD(2),iL(3,`translate`),Mv(),KD(4,`
      `)),n&2&&(xC(2),Lv(oL(3,1,`admin.provisioning.gp.empty`)))}function mo(n,d){if(n&1&&(KD(0,`
            `),Pu(1,`span`,50),KD(2),Mv(),KD(3,`
          `)),n&2){let t=RD().$implicit;xC(2),Lv(t.SrcId)}}function po(n,d){if(n&1&&(KD(0,`
            `),Pu(1,`span`,51),KD(2),Mv(),KD(3,`
          `)),n&2){let t=RD().$implicit;xC(2),Fv(``,t.Rssi,` dBm`)}}function _o(n,d){if(n&1&&(KD(0,`
            `),Pu(1,`span`,51),KD(2),iL(3,`translate`),Mv(),KD(4,`
          `)),n&2){let t=RD().$implicit;xC(2),Lv(aL(3,1,`admin.provisioning.gp.via`,Zz(4,Zi,t.Proxy)))}}function xo(n,d){if(n&1&&(KD(0,`
            `),Pu(1,`div`,52),KD(2),iL(3,`translate`),Mv(),KD(4,`
          `)),n&2){let t=RD().$implicit;xC(2),Fv(`→ `,oL(3,1,`admin.provisioning.gp.hint.`+t.Hint))}}function uo(n,d){if(n&1&&(KD(0,`
        `),Pu(1,`div`,47),KD(2,`
          `),Pu(3,`span`,48),KD(4),iL(5,`date`),Mv(),KD(6,`
          `),CD(7,mo,4,1),Pu(8,`span`,49),KD(9),iL(10,`translate`),Mv(),KD(11,`
          `),CD(12,po,4,1),CD(13,_o,5,6),CD(14,xo,5,3),Mv(),KD(15,`
      `)),n&2){let t=d.$implicit,o=RD();xC(),HD(`line-window`,t.Event===`window`)(`line-step`,t.Event!==`heard`&&t.Event!==`window`),xC(3),Lv(aL(5,10,t.Time*1e3,`HH:mm:ss`)),xC(3),DD(t.SrcId?7:-1),xC(2),Lv(aL(10,13,o.eventText(t),Kz(16,qi,t.CommandName,t.Model))),xC(3),DD(t.Rssi!==null&&t.Rssi!==void 0?12:-1),xC(),DD(t.Proxy?13:-1),xC(),DD(t.Hint?14:-1)}}var go=2e3;var fo=5;var Co=200;var Xt=240;var vo={commissioned:`joining`,widgets:`inDB`,"no-widget":`Unexpected`,removed:`removed`};var en=(()=>{class n extends p{apiService;toastr;translate;needsProxy=!1;terminal;models=[];model=void 0;feed=null;log=[];joined=[];since=0;ticks=0;firstSeq=null;constructor(t,o,i){super(),this.apiService=t,this.toastr=o,this.translate=i}ngOnInit(){this.apiService.getZgpModels().subscribe(t=>{this.models=t??[]}),this.subs.sink=hn$1(0,go).pipe(Vt(()=>this.open||this.ticks++%fo===0),Ai$1(()=>this.apiService.getZgpPairing(this.since))).subscribe(t=>{t&&this.receive(t)})}get open(){return this.feed?.Window?.State===`opened`}get left(){return be(this.feed?.Window?.Remaining??0)}get progress(){return Math.min(100,Math.round((this.feed?.Window?.Remaining??0)*100/Xt))}get pairingAs(){let t=this.feed?.Model,o=this.models.find(i=>i.Name===t);return o?this.typeLabel(o):this.translate.instant(`admin.gp.type.auto`)}get typePicked(){return this.model!==void 0}openPairing(){this.typePicked&&this.apiService.putZgpPairing(Xt,this.model??null).subscribe(()=>{this.toastr.success(this.translate.instant(`admin.gp.opened.notify`)),this.refresh()})}stop(){this.apiService.putZgpPairing(0,null).subscribe(()=>{this.toastr.success(this.translate.instant(`admin.gp.closed.notify`)),this.refresh()})}typeLabel(t){let o=`admin.gp.type.`+t.Name,i=this.translate.instant(o);return i===o?t.Description:i}typeHint(t){let o=`admin.gp.type.`+t.Name+`.hint`,i=this.translate.instant(o);return i===o?t.Widgets.join(`, `):i}eventText(t){switch(t.Event){case`heard`:return t.Encrypted?`admin.provisioning.gp.event.heard.encrypted`:`admin.provisioning.gp.event.heard`;case`window`:return`admin.provisioning.gp.event.window.`+t.State;case`commissioned`:return`admin.provisioning.gp.event.commissioned`+(t.Again?`.again`:``);default:return`admin.provisioning.gp.event.`+t.Event}}deviceType(t){let o=t?.device_id;return typeof o==`number`?`0x`+o.toString(16).padStart(2,`0`):`—`}statusHint(t){return t.status===`removed`||t.status===`inDB`?null:`admin.provisioning.hint.gp.`+t.status}refresh(){this.apiService.getZgpPairing(this.since).subscribe(t=>t&&this.receive(t))}receive(t){if(t.Seq<this.since){this.since=0,this.firstSeq=0;return}this.firstSeq===null&&(this.firstSeq=t.Seq),this.feed=t,t.Events.length&&(this.log=[...this.log,...t.Events].slice(-Co),this.since=t.Seq,t.Events.filter(o=>o.Seq>(this.firstSeq??0)).forEach(o=>this.track(o)),setTimeout(()=>{let o=this.terminal?.nativeElement;o&&(o.scrollTop=o.scrollHeight)}))}track(t){let o=vo[t.Event],i=t.IEEE;if(!o||!i)return;let s=this.joined.find(y=>y.ieee===i);s||(s={ieee:i,srcId:t.SrcId,status:o},this.joined.unshift(s));let x=s;x.status=o,(o===`inDB`||o===`Unexpected`)&&this.apiService.getRawZgpDevice(i).subscribe(y=>x.record=y?.IEEE?y:void 0)}static ɵfac=function(o){return new(o||n)(He(Yee),He(ax),He(eo$1))};static ɵcmp=$u({type:n,selectors:[[`app-admin-green-power`]],viewQuery:function(o,i){if(o&1&&ND(zi,5),o&2){let s;Ov(s=_v())&&(i.terminal=s.first)}},inputs:{needsProxy:`needsProxy`},standalone:!1,features:[yD],decls:68,vars:14,consts:[[`terminal`,``],[1,`provisioning-row`],[1,`card`,`pair-card`],[1,`card-body`],[`translate`,`admin.gp.pair.title`,1,`card-title`],[`translate`,`admin.gp.pair.subtitle`,1,`hint`],[`role`,`radiogroup`,1,`modes`],[1,`mode`],[`type`,`radio`,`name`,`gp-type`,1,`form-check-input`,3,`ngModelChange`,`value`,`ngModel`,`disabled`],[`translate`,`admin.gp.type.auto`],[`translate`,`admin.gp.type.auto.hint`,1,`hint`],[1,`pair-state`],[1,`card`,`feed-card`],[`translate`,`admin.provisioning.joined.title`,1,`card-title`],[`translate`,`admin.gp.joined.subtitle`,1,`hint`],[1,`card`],[`translate`,`admin.gp.log.title`,1,`card-title`],[`translate`,`admin.provisioning.gp.subtitle`,1,`hint`],[`role`,`log`,`aria-live`,`polite`,1,`terminal`,`font-monospace`],[`role`,`note`,1,`alert`,`alert-info`,`small`],[`href`,`https://zigbeefordomoticz.github.io/wiki/en-eng/HowTo_Pair-Green-Power-device#with-a-texas-instruments-z-stack-coordinator`,`target`,`_blank`,`rel`,`noopener`],[1,`type-list`],[1,`hint`],[`translate`,`admin.provisioning.gp.window.opened`,1,`badge`,`rounded-pill`,`text-bg-success`],[`aria-live`,`polite`,1,`timer`],[`role`,`progressbar`,`aria-valuemin`,`0`,`aria-valuemax`,`100`,1,`progress`],[1,`progress-bar`,`bg-success`],[1,`hint`,`mt-2`],[1,`actions`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`],[`translate`,`admin.provisioning.gp.window.closed`,1,`badge`,`rounded-pill`,`text-bg-light`,`border`],[`type`,`button`,1,`btn`,`btn-success`,3,`click`,`disabled`],[`translate`,`admin.gp.type.choose`,1,`hint`,`mt-2`],[1,`joined`,`waiting`],[`aria-hidden`,`true`,1,`spinner-grow`,`spinner-grow-sm`,`text-primary`],[`translate`,`admin.provisioning.joined.waiting`],[`translate`,`admin.provisioning.joined.empty`,1,`empty`],[1,`joined`],[1,`joined-head`],[1,`font-monospace`,`text-body-secondary`],[1,`badge`,`rounded-pill`],[1,`hint`,`mb-1`],[1,`facts`],[1,`font-monospace`],[`translate`,`admin.provisioning.field.type`],[`translate`,`admin.provisioning.field.widgets`],[1,`line`,`muted`],[1,`line`],[1,`time`],[1,`text`],[1,`src`],[1,`muted`],[1,`hint-line`]],template:function(o,i){if(o&1){let s=nz();Pu(0,`div`,1),KD(1,`
  `),Pu(2,`section`,2),KD(3,`
    `),Pu(4,`div`,3),KD(5,`
      `),Qu(6,`h2`,4),KD(7,`
      `),Qu(8,`p`,5),KD(9,`
      `),CD(10,Qi,9,6),Pu(11,`div`,6),iL(12,`translate`),KD(13,`
        `),Pu(14,`label`,7),KD(15,`
          `),Pu(16,`input`,8),xO(),iI(`ngModelChange`,function(y){return Wk(s),Fz(i.model,y)||(i.model=y),$k(y)}),Mv(),KD(17,`
          `),Pu(18,`span`),KD(19,`
            `),Qu(20,`b`,9),KD(21,`
            `),Qu(22,`span`,10),KD(23,`
          `),Mv(),KD(24,`
        `),Mv(),KD(25,`
        `),CD(26,Ki,6,0),Mv(),KD(27,`

      `),Pu(28,`div`,11),KD(29,`
        `),CD(30,Xi,22,13)(31,to,11,5),CD(32,no,5,6),Mv(),KD(33,`
    `),Mv(),KD(34,`
  `),Mv(),KD(35,`

  `),Pu(36,`section`,12),KD(37,`
    `),Pu(38,`div`,3),KD(39,`
      `),Qu(40,`h2`,13),KD(41,`
      `),Qu(42,`p`,14),KD(43,`

      `),CD(44,io,8,0)(45,oo,3,0),ID(46,so,22,15,null,null,Hi),Mv(),KD(48,`
  `),Mv(),KD(49,`
`),Mv(),KD(50,`

`),Pu(51,`section`,15),KD(52,`
  `),Pu(53,`div`,3),KD(54,`
    `),Qu(55,`h2`,16),KD(56,`
    `),Qu(57,`p`,17),KD(58,`
    `),Pu(59,`div`,18,0),KD(61,`
      `),CD(62,co,5,3),ID(63,uo,16,19,null,null,Ui),Mv(),KD(65,`
  `),Mv(),KD(66,`
`),Mv(),KD(67,`
`)}o&2&&(xC(10),DD(i.needsProxy?10:-1),xC(),Yu(`aria-label`,oL(12,12,`admin.gp.type.title`)),xC(3),HD(`selected`,i.model===null),xC(2),xv(`value`,null),nI(`ngModel`,i.model),xv(`disabled`,i.open),PO(),xC(10),DD(i.models.length?26:-1),xC(4),DD(i.open?30:31),xC(2),DD(i.feed?.Channel?32:-1),xC(12),DD(i.open?44:i.joined.length===0?45:-1),xC(2),TD(i.joined),xC(16),DD(i.log.length===0?62:-1),xC(),TD(i.log))},dependencies:[yp,Ef,qo$1,yo$1,VJ,I1,qJ],styles:[`.provisioning-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1.25rem;align-items:flex-start;margin-bottom:1.25rem}.pair-card[_ngcontent-%COMP%]{flex:1 1 20rem;max-width:28rem}.feed-card[_ngcontent-%COMP%]{flex:999 1 28rem;min-width:0}.card-title[_ngcontent-%COMP%]{margin-bottom:.25rem;font-size:1rem;font-weight:600}.hint[_ngcontent-%COMP%]{display:block;font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.modes[_ngcontent-%COMP%]{display:flex;flex-direction:column;gap:.625rem;margin-top:1rem}.mode[_ngcontent-%COMP%]{display:flex;gap:.625rem;align-items:flex-start;padding:.75rem;cursor:pointer;border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}.mode[_ngcontent-%COMP%]   input[_ngcontent-%COMP%]{flex:none;margin-top:.2rem}.mode.selected[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle);border-color:var(--%NS%bs-primary)}.pair-state[_ngcontent-%COMP%]{margin-top:1rem;padding-top:.875rem;border-top:1px solid var(--%NS%bs-border-color-translucent)}.timer[_ngcontent-%COMP%]{margin:.375rem 0 .5rem;font-size:2.5rem;font-weight:600;font-variant-numeric:tabular-nums;line-height:1}.progress[_ngcontent-%COMP%]{height:.375rem}.actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.875rem}.empty[_ngcontent-%COMP%]{margin:1rem 0 0;color:var(--%NS%bs-secondary-color)}.joined[_ngcontent-%COMP%]{margin-top:.75rem;padding:.75rem .875rem;border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}.joined.waiting[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:center;font-weight:600}.joined-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem .75rem;align-items:center;justify-content:space-between;margin-bottom:.375rem}.facts[_ngcontent-%COMP%]{display:grid;grid-template-columns:max-content auto;gap:.125rem .875rem;margin:0;font-size:.8125rem}.facts[_ngcontent-%COMP%]   dt[_ngcontent-%COMP%]{font-weight:400;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]   dd[_ngcontent-%COMP%]{margin:0;overflow-wrap:anywhere}.cluster[_ngcontent-%COMP%]{display:inline-block;margin:.125rem .25rem .125rem 0;padding:0 .375rem;font-size:.75rem;background-color:var(--%NS%bs-tertiary-bg);border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-sm)}.device-select[_ngcontent-%COMP%]{max-width:30rem;margin:.75rem 0 .25rem}.action-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem;align-items:center;justify-content:space-between;padding:.75rem 0;border-top:1px solid var(--%NS%bs-border-color-translucent)}.action-row[_ngcontent-%COMP%] > div[_ngcontent-%COMP%]{flex:1 1 18rem}.action-row[_ngcontent-%COMP%]:last-child{padding-bottom:0}`,`.terminal[_ngcontent-%COMP%]{height:22rem;margin-top:.75rem;padding:.75rem 1rem;overflow-y:auto;font-size:.8125rem;line-height:1.5;color:#d4d4d4;background-color:#0b0b0b;border-radius:var(--%NS%bs-border-radius-lg)}.line[_ngcontent-%COMP%]{overflow-wrap:anywhere}.line[_ngcontent-%COMP%] > span[_ngcontent-%COMP%] + span[_ngcontent-%COMP%]{margin-left:.75rem}.time[_ngcontent-%COMP%]{color:#7a7a7a}.src[_ngcontent-%COMP%]{color:#4fc1ff}.text[_ngcontent-%COMP%]{color:#e6e6e6}.line-window[_ngcontent-%COMP%]   .text[_ngcontent-%COMP%]{color:#c586c0}.line-step[_ngcontent-%COMP%]   .text[_ngcontent-%COMP%]{font-weight:600;color:#6adc6a}.muted[_ngcontent-%COMP%]{color:#8a8a8a}.hint-line[_ngcontent-%COMP%]{padding-left:5.25rem;color:#e5c07b}.type-list[_ngcontent-%COMP%]{display:flex;flex-direction:column;gap:.625rem;max-height:19rem;padding-right:.25rem;overflow-y:auto;overscroll-behavior:contain}`],changeDetection:1})}return n})();var ho=n=>({count:n});var wo=()=>[`all`,`nogroup`,`selected`];var So=(n,d)=>d.nwkId;var yo=(n,d)=>d._ID+d.Ep;function Eo(n,d){n&1&&(KD(0,`
  `),Pu(1,`div`,0),KD(2,`
    `),Qu(3,`b`,1),KD(4,`
    `),Qu(5,`div`,2),KD(6,`
  `),Mv(),KD(7,`
`))}function To(n,d){n&1&&(KD(0,`
  `),Pu(1,`div`,3),KD(2,`
    `),Pu(3,`div`),KD(4,`
      `),Qu(5,`b`,4),KD(6,`
      `),Qu(7,`div`,5),KD(8,`
    `),Mv(),KD(9,`
    `),Pu(10,`a`,6),KD(11),iL(12,`translate`),Mv(),KD(13,`
  `),Mv(),KD(14,`
`)),n&2&&(xC(11),Lv(oL(12,1,`admin.groups.off.link`)))}function Po(n,d){if(n&1){let t=nz();KD(0,`
          `),Pu(1,`button`,29),tp(`click`,function(){let i=Wk(t).$implicit,s=RD(2);return $k(s.filter=i)}),KD(2),iL(3,`translate`),Mv(),KD(4,`
        `)}if(n&2){let t=d.$implicit,o=RD(2);xC(),HD(`active`,o.filter===t),Yu(`aria-pressed`,o.filter===t),xC(),Fv(`
            `,oL(3,4,`admin.groups.filter.`+t),`
          `)}}function Io(n,d){n&1&&(KD(0,`
        `),Pu(1,`span`,30),KD(2,`
          `),Qu(3,`span`,31),KD(4),iL(5,`translate`),Mv(),KD(6,`
      `)),n&2&&(xC(4),Fv(`
          `,oL(5,1,`admin.groups.scanning`),`
        `))}function ko(n,d){if(n&1&&(KD(0,`
                  `),Pu(1,`span`,36),KD(2),Mv(),KD(3,`
                `)),n&2){let t=RD().$implicit;xC(2),Lv(t.model)}}function Mo(n,d){if(n&1&&(KD(0,`
                  `),Pu(1,`span`,36),KD(2),Mv(),KD(3,`
                `)),n&2){let t=d.$implicit;xC(2),YD(``,t.Name,` · ep `,t.Ep)}}function Oo(n,d){if(n&1&&(KD(0,`
                  `),Pu(1,`span`,37),KD(2),Mv(),KD(3,`
                `)),n&2){let t=d.$implicit;xC(2),Lv(t)}}function No(n,d){n&1&&(KD(0,`
                  `),Qu(1,`span`,38),KD(2,`
                `))}function Bo(n,d){if(n&1){let t=nz();KD(0,`
            `),Pu(1,`tr`,32),tp(`click`,function(){let i=Wk(t).$implicit,s=RD(2);return $k(s.toggle(i.nwkId))}),KD(2,`
              `),Pu(3,`td`,21),KD(4,`
                `),Pu(5,`input`,33),tp(`click`,function(i){return i.stopPropagation()})(`change`,function(){let i=Wk(t).$implicit,s=RD(2);return $k(s.toggle(i.nwkId))}),Mv(),KD(6,`
              `),Mv(),KD(7,`
              `),Pu(8,`td`),KD(9,`
                `),Pu(10,`b`),KD(11),Mv(),KD(12,`
                `),CD(13,ko,4,1),Mv(),KD(14,`
              `),Pu(15,`td`,34),KD(16),Mv(),KD(17,`
              `),Pu(18,`td`,35),KD(19,`
                `),ID(20,Mo,4,2,null,null,yo),Mv(),KD(22,`
              `),Pu(23,`td`),KD(24,`
                `),ID(25,Oo,4,1,null,null,X_,!1,No,3,0),Mv(),KD(28,`
              `),Pu(29,`td`,35),KD(30,`
                `),Pu(31,`span`,36),KD(32),iL(33,`date`),Mv(),KD(34,`
              `),Mv(),KD(35,`
            `),Mv(),KD(36,`
          `)}if(n&2){let t=d.$implicit,o=RD(2);xC(),HD(`selected`,o.selected.has(t.nwkId)),xC(4),xv(`checked`,o.selected.has(t.nwkId)),Yu(`aria-label`,t.name),xC(6),Lv(t.name),xC(2),DD(t.model?13:-1),xC(3),Lv(t.nwkId),xC(4),TD(t.widgets),xC(5),TD(t.groups),xC(7),Lv(t.asked?aL(33,9,t.asked,`HH:mm`):`—`)}}function Fo(n,d){n&1&&(KD(0,`
              `),Pu(1,`tr`),KD(2,`
                `),Qu(3,`td`,39),KD(4,`
              `),Mv(),KD(5,`
            `))}function Vo(n,d){if(n&1&&(KD(0,`
            `),CD(1,Fo,6,0)),n&2){let t=RD(2);xC(),DD(t.loaded?1:-1)}}function Ao(n,d){if(n&1){let t=nz();KD(0,`
  `),Pu(1,`section`,7),KD(2,`
    `),Pu(3,`div`,8),KD(4,`
      `),Pu(5,`div`),KD(6,`
        `),Qu(7,`h2`,9),KD(8,`
        `),Pu(9,`p`,10),KD(10),iL(11,`translate`),Pu(12,`a`,11),KD(13),iL(14,`translate`),Mv(),KD(15,`
        `),Mv(),KD(16,`
      `),Mv(),KD(17,`
      `),Pu(18,`div`,12),KD(19,`
        `),Pu(20,`button`,13),tp(`click`,function(){Wk(t);let i=RD();return $k(i.scanAll())}),KD(21),iL(22,`translate`),Mv(),KD(23,`
        `),Pu(24,`button`,14),tp(`click`,function(){Wk(t);let i=RD();return $k(i.scanSelected())}),KD(25),iL(26,`translate`),Mv(),KD(27,`
      `),Mv(),KD(28,`
    `),Mv(),KD(29,`

    `),Pu(30,`div`,15),KD(31,`
      `),Pu(32,`input`,16),iL(33,`translate`),iL(34,`translate`),xO(),iI(`ngModelChange`,function(i){Wk(t);let s=RD();return Fz(s.search,i)||(s.search=i),$k(i)}),Mv(),KD(35,`
      `),Pu(36,`div`,17),KD(37,`
        `),ID(38,Po,5,6,null,null,X_),Mv(),KD(40,`
      `),CD(41,Io,7,3),Pu(42,`button`,18),tp(`click`,function(){Wk(t);let i=RD();return $k(i.refresh())}),KD(43),iL(44,`translate`),Mv(),KD(45,`
    `),Mv(),KD(46,`

    `),Pu(47,`div`,19),KD(48,`
      `),Pu(49,`table`,20),KD(50,`
        `),Pu(51,`thead`),KD(52,`
          `),Pu(53,`tr`),KD(54,`
            `),Pu(55,`th`,21),KD(56,`
              `),Pu(57,`input`,22),iL(58,`translate`),tp(`change`,function(){Wk(t);let i=RD();return $k(i.toggleShown())}),Mv(),KD(59,`
            `),Mv(),KD(60,`
            `),Qu(61,`th`,23),KD(62,`
            `),Qu(63,`th`,24),KD(64,`
            `),Qu(65,`th`,25),KD(66,`
            `),Qu(67,`th`,26),KD(68,`
            `),Qu(69,`th`,27),KD(70,`
          `),Mv(),KD(71,`
        `),Mv(),KD(72,`
        `),Pu(73,`tbody`),KD(74,`
          `),ID(75,Bo,37,12,null,null,So,!1,Vo,2,1),Mv(),KD(78,`
      `),Mv(),KD(79,`
    `),Mv(),KD(80,`
    `),Qu(81,`p`,28),KD(82,`
  `),Mv(),KD(83,`
`)}if(n&2){let t=RD();xC(10),Fv(`
          `,oL(11,14,`admin.groups.subtitle`),`
          `),xC(3),Lv(oL(14,16,`admin.groups.subtitle.link`)),xC(7),xv(`disabled`,!t.rows.length),xC(),Fv(`
          `,oL(22,18,`admin.groups.scan.all`),`
        `),xC(3),xv(`disabled`,!t.selected.size),xC(),Fv(`
          `,aL(26,20,`admin.groups.scan.selected`,Zz(31,ho,t.selected.size)),`
        `),xC(7),nI(`ngModel`,t.search),xv(`placeholder`,oL(33,23,`admin.groups.search`)),Yu(`aria-label`,oL(34,25,`admin.groups.search`)),PO(),xC(6),TD($z(33,wo)),xC(3),DD(t.scanning?41:-1),xC(2),Fv(`
        `,oL(44,27,`admin.groups.refresh`),`
      `),xC(14),xv(`checked`,t.allShownSelected),Yu(`aria-label`,oL(58,29,`admin.groups.select.all`)),xC(18),TD(t.shown)}}var tn=5e3;var Do=`0000`;var nn=(()=>{class n extends p{apiService;headerService;toastr;translate;rows=[];loaded=!1;enabled=!0;starting=!1;scanning=!1;selected=/* @__PURE__ */ new Set;search=``;filter=`all`;polling=null;constructor(t,o,i,s){super(),this.apiService=t,this.headerService=o,this.toastr=i,this.translate=s}ngOnInit(){this.apiService.getPluginhealth().subscribe(t=>{this.starting=t?.GroupStatus===`Starting`,this.enabled=t?.GroupStatus!==void 0&&!this.starting,this.scanning=t?.GroupStatus===`scan`,this.enabled?(this.load(),this.scanning&&this.follow()):this.loaded=!0})}ngOnDestroy(){this.polling?.unsubscribe(),super.ngOnDestroy()}get shown(){let t=this.search.trim().toLowerCase();return this.rows.filter(o=>this.filter===`nogroup`&&o.groups.length>0||this.filter===`selected`&&!this.selected.has(o.nwkId)?!1:!t||[o.name,o.model,o.nwkId].some(i=>i?.toLowerCase().includes(t)))}get allShownSelected(){let t=this.shown;return t.length>0&&t.every(o=>this.selected.has(o.nwkId))}toggle(t){this.selected.has(t)?this.selected.delete(t):this.selected.add(t)}toggleShown(){let t=!this.allShownSelected;this.shown.forEach(o=>t?this.selected.add(o.nwkId):this.selected.delete(o.nwkId))}scanAll(){this.apiService.getRescanGroup().subscribe(()=>{this.started(this.rows.map(t=>t.nwkId)),this.apiService.getRestartNeeded().subscribe(t=>{t?.RestartNeeded===1&&this.headerService.setRestart(!0)})})}scanSelected(){let t=[...this.selected];this.apiService.putScanDeviceForGrp(t).subscribe(()=>this.started(t))}refresh(){this.apiService.getZGroups().subscribe(t=>this.applyGroups(t))}started(t){this.toastr.success(this.translate.instant(`api.global.succes.scanlaunched.notify`));let o=/* @__PURE__ */ new Date;this.rows.filter(i=>t.includes(i.nwkId)).forEach(i=>i.asked=o),this.scanning=!0,this.follow()}follow(){this.polling||(this.polling=hn$1(tn,tn).pipe(Ai$1(()=>this.apiService.getPluginhealth())).subscribe(t=>{this.scanning=t?.GroupStatus===`scan`,this.scanning||(this.polling?.unsubscribe(),this.polling=null,this.refresh())}))}load(){Ls([this.apiService.getZGroupDevicesAvalaible(),this.apiService.getZDeviceName(),this.apiService.getZGroups()]).subscribe(([t,o,i])=>{this.rows=(t??[]).filter(s=>s._NwkId!==Do).map(s=>{let x=(o??[]).find(y=>y._NwkId===s._NwkId);return{nwkId:s._NwkId,name:x?.ZDeviceName||s.WidgetList?.[0]?.ZDeviceName||s._NwkId,model:x?.Model||``,widgets:s.WidgetList??[],groups:[]}}).sort((s,x)=>s.name.localeCompare(x.name)),this.applyGroups(i),this.loaded=!0})}applyGroups(t){let o=Array.isArray(t)?t:[];this.rows.forEach(i=>{i.groups=o.filter(s=>(s.Devices??[]).some(x=>x._NwkId===i.nwkId)).map(s=>s.GroupName||s._GroupId)})}static ɵfac=function(o){return new(o||n)(He(Yee),He(R),He(ax),He(eo$1))};static ɵcmp=$u({type:n,selectors:[[`app-admin-groups`]],standalone:!1,features:[yD],decls:3,vars:1,consts:[[`role`,`status`,1,`alert`,`alert-info`],[`translate`,`admin.groups.starting.title`],[`translate`,`admin.groups.starting.text`],[`role`,`status`,1,`alert`,`alert-warning`,`d-flex`,`flex-wrap`,`gap-2`,`align-items-center`,`justify-content-between`],[`translate`,`admin.groups.off.title`],[`translate`,`admin.groups.off.text`],[`routerLink`,`/settings`,1,`btn`,`btn-outline-dark`],[1,`card`],[1,`card-header-row`],[`translate`,`admin.groups.title`,1,`card-title`],[1,`hint`],[`routerLink`,`/group`],[1,`actions`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`,`disabled`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`,`disabled`],[1,`toolbar`],[`type`,`search`,1,`form-control`,`search`,3,`ngModelChange`,`ngModel`,`placeholder`],[`role`,`group`,1,`chips`],[`type`,`button`,1,`btn`,`btn-sm`,`btn-link`,`ms-auto`,3,`click`],[1,`table-responsive`],[1,`table`,`table-hover`,`align-middle`,`mb-0`],[1,`check`],[`type`,`checkbox`,1,`form-check-input`,3,`change`,`checked`],[`translate`,`admin.groups.col.device`],[`translate`,`admin.groups.col.nwkid`],[`translate`,`admin.groups.col.widgets`,1,`d-none`,`d-md-table-cell`],[`translate`,`admin.groups.col.member`],[`translate`,`admin.groups.col.asked`,1,`d-none`,`d-md-table-cell`],[`translate`,`admin.groups.hint`,1,`hint`,`foot`],[`type`,`button`,1,`chip`,3,`click`],[`role`,`status`,1,`scan-state`],[`aria-hidden`,`true`,1,`spinner-border`,`spinner-border-sm`,`text-primary`],[3,`click`],[`type`,`checkbox`,1,`form-check-input`,3,`click`,`change`,`checked`],[1,`font-monospace`],[1,`d-none`,`d-md-table-cell`],[1,`sub`],[1,`group`],[`translate`,`admin.groups.nogroup`,1,`sub`],[`colspan`,`6`,`translate`,`admin.groups.empty`,1,`py-3`,`text-body-secondary`]],template:function(o,i){o&1&&CD(0,Eo,8,0)(1,To,15,3)(2,Ao,84,34),o&2&&DD(i.starting?0:i.enabled?2:1)},dependencies:[wh,yp,qo$1,yo$1,VJ,I1,qJ],styles:[`.card-header-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem 1rem;align-items:center;justify-content:space-between;padding:1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.card-title[_ngcontent-%COMP%]{margin-bottom:.25rem;font-size:1rem;font-weight:600}.hint[_ngcontent-%COMP%]{margin:0;font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem}.toolbar[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.625rem 1rem;align-items:center;padding:.75rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.search[_ngcontent-%COMP%]{flex:1 1 16rem;max-width:24rem}.chips[_ngcontent-%COMP%]{display:inline-flex;flex-wrap:wrap;gap:.375rem}.chip[_ngcontent-%COMP%]{min-height:2rem;padding:.25rem .75rem;font-size:.8125rem;color:var(--%NS%bs-body-color);background-color:var(--%NS%bs-body-bg);border:1px solid var(--%NS%bs-border-color);border-radius:999px}.chip.active[_ngcontent-%COMP%]{color:var(--%NS%bs-body-bg);background-color:var(--%NS%bs-emphasis-color);border-color:var(--%NS%bs-emphasis-color)}.scan-state[_ngcontent-%COMP%]{display:inline-flex;gap:.375rem;align-items:center;font-size:.8125rem}th[_ngcontent-%COMP%]{font-size:.75rem;font-weight:600;color:var(--%NS%bs-secondary-color);text-transform:uppercase;letter-spacing:.04em;white-space:nowrap}td[_ngcontent-%COMP%], th[_ngcontent-%COMP%]{padding:.5rem .75rem}tbody[_ngcontent-%COMP%]   tr[_ngcontent-%COMP%]{cursor:pointer}tr.selected[_ngcontent-%COMP%]   td[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle)}.check[_ngcontent-%COMP%]{width:2.5rem}.sub[_ngcontent-%COMP%]{display:block;font-size:.75rem;color:var(--%NS%bs-secondary-color)}.group[_ngcontent-%COMP%]{display:inline-block;margin:.0625rem .25rem .0625rem 0;padding:0 .375rem;font-size:.75rem;background-color:var(--%NS%bs-tertiary-bg);border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-sm)}.foot[_ngcontent-%COMP%]{padding:.75rem 1rem}`],changeDetection:1})}return n})();var we=n=>({channel:n});var Lo=(n,d)=>({date:n,count:d});var jo=()=>({view:`interference`});var on=(n,d)=>d.channel;var Wo=(n,d)=>d.start;function zo(n,d){if(n&1){let t=nz();KD(0,`
      `),Pu(1,`section`,4),KD(2,`
        `),Pu(3,`div`,5),KD(4,`
          `),Qu(5,`h2`,26),KD(6,`
          `),Pu(7,`div`,27),KD(8,`
            `),Qu(9,`span`,28),KD(10,`
            `),Pu(11,`button`,29),tp(`click`,function(){Wk(t);let i=RD();return $k(i.softReset())}),KD(12),iL(13,`translate`),Mv(),KD(14,`
          `),Mv(),KD(15,`
        `),Mv(),KD(16,`
      `),Mv(),KD(17,`
    `)}n&2&&(xC(12),Fv(`
              `,oL(13,1,`admin.coord.reset.button`),`
            `))}function Go(n,d){if(n&1&&(KD(0,`
            `),Pu(1,`div`,33),KD(2,`
              `),Pu(3,`span`,34),KD(4),Mv(),KD(5,`
              `),Qu(6,`div`,35),KD(7,`
            `),Mv(),KD(8,`
          `)),n&2){let t=d.$implicit,o=RD(2);xC(4),Lv(t.level??``),xC(2),BD(`height`,t.height,`%`),HD(`current`,t.channel===o.channel)(`selected`,t.channel===o.selected)}}function $o(n,d){if(n&1&&(KD(0,`
        `),Pu(1,`p`,30),KD(2),iL(3,`date`),iL(4,`translate`),Mv(),KD(5,`
        `),Nv(6,31),KD(7,`
        `),Pu(8,`div`,32),KD(9,`
          `),ID(10,Go,9,7,null,null,on),Mv(),KD(12,`
      `)),n&2){let t=RD(),o=sz(96);xC(2),Fv(`
          `,aL(4,5,`admin.coord.channel.energy`,Kz(8,Lo,t.scanTime===null?null:aL(3,2,t.scanTime*1e3,`dd/MM/yyyy HH:mm`),t.scanRouters)),`
        `),xC(4),xv(`ngTemplateOutlet`,o),xC(4),TD(t.bars)}}function qo(n,d){if(n&1&&(KD(0,`
        `),Pu(1,`p`,30),KD(2),iL(3,`translate`),Pu(4,`a`,36),KD(5),iL(6,`translate`),iL(7,`translate`),Mv(),KD(8,`
        `),Mv(),KD(9,`
        `),Nv(10,31),KD(11,`
      `)),n&2){RD();let t=sz(96);xC(2),Fv(`
          `,oL(3,5,`admin.coord.channel.noscan`),`
          `),xC(2),xv(`queryParams`,$z(11,jo)),xC(),YD(``,oL(6,7,`network`),` › `,oL(7,9,`network.energy`)),xC(5),xv(`ngTemplateOutlet`,t)}}function Zo(n,d){if(n&1){let t=nz();KD(0,`
          `),Pu(1,`button`,37),tp(`click`,function(){let i=Wk(t).$implicit,s=RD();return $k(s.select(i.channel))}),KD(2),Mv(),KD(3,`
        `)}if(n&2){let t=d.$implicit,o=RD();xC(),HD(`current`,t.channel===o.channel)(`selected`,t.channel===o.selected)(`clear`,o.wifi.isClear(t.channel)),xv(`title`,o.levelLabel(t))(`disabled`,t.channel===o.channel),Yu(`aria-pressed`,t.channel===o.selected)(`aria-label`,o.levelLabel(t)),xC(),Fv(`
            `,t.channel,`
          `)}}function Ho(n,d){if(n&1&&(KD(0,`
          `),Pu(1,`span`),Qu(2,`i`,38),KD(3),iL(4,`translate`),Mv(),KD(5,`
        `)),n&2){let t=RD();xC(3),Lv(aL(4,1,`admin.coord.channel.selected`,Zz(4,we,t.selected)))}}function Uo(n,d){if(n&1){let t=nz();KD(0,`
          `),Pu(1,`button`,29),tp(`click`,function(){Wk(t);let i=RD();return $k(i.selected=null)}),KD(2),iL(3,`translate`),Mv(),KD(4,`
        `)}n&2&&(xC(2),Fv(`
            `,oL(3,1,`admin.coord.channel.cancel`),`
          `))}function Jo(n,d){if(n&1&&(KD(0),iL(1,`translate`)),n&2){let t=RD().$implicit;Fv(`
            `,aL(1,1,t.mine?`wifi.overlap.band.mine`:`wifi.overlap.wifi`,Zz(4,we,t.channel)),`
          `)}}function Qo(n,d){if(n&1&&(KD(0,`
        `),Pu(1,`span`),KD(2,`
          `),CD(3,Jo,2,6),Mv(),KD(4,`
      `)),n&2){let t=d.$implicit;xC(),BD(`flex`,t.span+` `+t.span+` `+(t.span-1)*.375+`rem`),HD(`wifi-band`,t.channel!==null)(`mine`,t.mine),xC(2),DD(t.channel!==null?3:-1)}}function Yo(n,d){if(n&1&&(KD(0,`
    `),Pu(1,`div`,39),KD(2,`
      `),ID(3,Qo,5,7,null,null,Wo),Mv(),KD(5,`
  `)),n&2){let t=d.$implicit;xC(3),TD(t)}}function Ko(n,d){if(n&1&&(KD(0,`
  `),ID(1,Yo,6,0,null,null,K_)),n&2){let t=RD();xC(),TD(t.wifi.rows)}}function Xo(n,d){if(n&1){let t=nz();KD(0,`
  `),Pu(1,`div`,40),KD(2,`
    `),Pu(3,`h4`,41),KD(4),iL(5,`translate`),Mv(),KD(6,`
    `),Pu(7,`button`,42),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`cross`))}),Mv(),KD(8,`
  `),Mv(),KD(9,`
  `),Qu(10,`div`,43),KD(11,`
  `),Pu(12,`div`,44),KD(13,`
    `),Pu(14,`button`,45),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`cancel`))}),Mv(),KD(15,`
    `),Pu(16,`button`,46),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.close(`change`))}),KD(17),iL(18,`translate`),Mv(),KD(19,`
  `),Mv(),KD(20,`
`)}if(n&2){let t=RD();xC(4),Fv(`
      `,aL(5,2,`admin.coord.channel.confirm.title`,Zz(8,we,t.selected)),`
    `),xC(13),Fv(`
      `,aL(18,5,`admin.coord.channel.button`,Zz(10,we,t.selected)),`
    `)}}var tt=Array.from({length:16},(n,d)=>11+d);var an=(()=>{class n{apiService;modalService;toastr;translate;wifi;plugin;coordinator;channel=null;selected=null;bars=tt.map(t=>({channel:t,level:null,height:0}));scanTime=null;scanRouters=0;constructor(t,o,i,s,x){this.apiService=t,this.modalService=o,this.toastr=i,this.translate=s,this.wifi=x}ngOnInit(){this.apiService.getPlugin().subscribe(t=>this.plugin=t),this.apiService.getCoordinator().subscribe(t=>{this.coordinator=t,this.channel=i(t)}),this.apiService.getNwkStats().pipe(Tt(t=>{let o=(t??[]).map(Number).filter(i=>!isNaN(i)).sort((i,s)=>s-i)[0];return o===void 0?ge(null):(this.scanTime=o,this.apiService.getNwkStatsByTimeStamp(String(o)))}),Y(()=>ge(null))).subscribe(t=>this.applyEnergy(t))}get hasEnergy(){return this.bars.some(t=>t.level!==null)}get canSoftReset(){return this.plugin!==void 0&&!this.plugin.Zigpy}select(t){this.selected=t===this.channel?null:t}confirmChannel(t){this.modalService.open(t,{ariaLabelledBy:`channel-title`}).result.then(()=>this.changeChannel(),()=>{})}softReset(){this.apiService.getSwReset().subscribe(()=>this.toastr.success(this.translate.instant(`admin.coordinator.swreset.notify`)))}levelLabel(t){return t.level===null?String(t.channel):this.translate.instant(`admin.coord.channel.level`,{channel:t.channel,level:t.level})}changeChannel(){let t=this.selected;t!==null&&this.apiService.putChangeChannel(t).subscribe(()=>{this.toastr.success(this.translate.instant(`admin.coordinator.switchchannel.notify`)),this.selected=null})}applyEnergy(t){let o=Array.isArray(t)?t.filter(x=>Array.isArray(x?.Channels)):[];if(this.scanRouters=o.length,!o.length)return;let i=tt.map(x=>{let y=o.map(R=>R.Channels.find(G=>Number(G.Channel)===x)?.Level).filter(R=>R!=null).map(Number);return y.length?Math.round(y.reduce((R,G)=>R+G,0)/y.length):null}),s=Math.max(1,...i.filter(x=>x!==null));this.bars=tt.map((x,y)=>({channel:x,level:i[y],height:i[y]===null?0:Math.max(4,Math.round(i[y]*100/s))}))}static ɵfac=function(o){return new(o||n)(He(Yee),He(K0),He(ax),He(eo$1),He(dh))};static ɵcmp=$u({type:n,selectors:[[`app-admin-coordinator`]],standalone:!1,decls:101,vars:32,consts:[[`wifiBands`,``],[`channelModal`,``],[1,`coordinator-row`],[1,`side`],[1,`card`],[1,`card-body`],[`translate`,`admin.coord.info.title`,1,`card-title`],[1,`facts`],[`translate`,`admin.coord.radio`],[`translate`,`admin.coord.firmware`],[`translate`,`admin.coord.ieee`],[1,`font-monospace`],[`translate`,`admin.coord.nwkid`],[`translate`,`admin.coord.channel`],[`translate`,`admin.coord.panid`],[`translate`,`admin.coord.extpanid`],[1,`card`,`channel-card`],[`translate`,`admin.coord.channel.title`,1,`card-title`],[`role`,`group`,1,`channels`],[1,`legend`],[1,`swatch`,`current`],[3,`current`,`selected`],[`role`,`note`,1,`alert`,`alert-warning`,`small`,`mt-3`,`mb-3`],[`translate`,`admin.coord.channel.warning.title`],[1,`actions`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`,`disabled`],[`translate`,`admin.coord.reset.title`,1,`card-title`],[1,`action-row`],[`translate`,`admin.coord.reset.hint`,1,`hint`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`],[1,`hint`],[3,`ngTemplateOutlet`],[`aria-hidden`,`true`,1,`chart`],[1,`column`],[1,`value`],[1,`bar`],[`routerLink`,`/network`,3,`queryParams`],[`type`,`button`,1,`channel`,3,`click`,`title`,`disabled`],[1,`swatch`,`selected`],[1,`wifi-bands`],[1,`modal-header`],[`id`,`channel-title`,1,`modal-title`],[`type`,`button`,`aria-label`,`Close`,1,`btn-close`,3,`click`],[`translate`,`admin.coord.channel.warning`,1,`modal-body`],[1,`modal-footer`],[`type`,`button`,`translate`,`admin.coord.channel.cancel`,1,`btn`,`btn-outline-secondary`,3,`click`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`]],template:function(o,i){if(o&1){let s=nz();Pu(0,`div`,2),KD(1,`
  `),Pu(2,`div`,3),KD(3,`
    `),Pu(4,`section`,4),KD(5,`
      `),Pu(6,`div`,5),KD(7,`
        `),Qu(8,`h2`,6),KD(9,`
        `),Pu(10,`dl`,7),KD(11,`
          `),Qu(12,`dt`,8),KD(13,`
          `),Pu(14,`dd`),KD(15),Mv(),KD(16,`
          `),Qu(17,`dt`,9),KD(18,`
          `),Pu(19,`dd`),KD(20),Mv(),KD(21,`
          `),Qu(22,`dt`,10),KD(23,`
          `),Pu(24,`dd`,11),KD(25),Mv(),KD(26,`
          `),Qu(27,`dt`,12),KD(28,`
          `),Pu(29,`dd`,11),KD(30),Mv(),KD(31,`
          `),Qu(32,`dt`,13),KD(33,`
          `),Pu(34,`dd`),KD(35),Mv(),KD(36,`
          `),Qu(37,`dt`,14),KD(38,`
          `),Pu(39,`dd`,11),KD(40),Mv(),KD(41,`
          `),Qu(42,`dt`,15),KD(43,`
          `),Pu(44,`dd`,11),KD(45),Mv(),KD(46,`
        `),Mv(),KD(47,`
      `),Mv(),KD(48,`
    `),Mv(),KD(49,`

    `),CD(50,zo,18,3),Mv(),KD(51,`

  `),Pu(52,`section`,16),KD(53,`
    `),Pu(54,`div`,5),KD(55,`
      `),Qu(56,`h2`,17),KD(57,`
      `),CD(58,$o,13,11)(59,qo,12,12),Pu(60,`div`,18),iL(61,`translate`),KD(62,`
        `),ID(63,Zo,4,11,null,null,on),Mv(),KD(65,`

      `),Pu(66,`div`,19),KD(67,`
        `),Pu(68,`span`),Qu(69,`i`,20),KD(70),iL(71,`translate`),Mv(),KD(72,`
        `),CD(73,Ho,6,6),Mv(),KD(74,`

      `),Qu(75,`app-wifi-overlap`,21),KD(76,`

      `),Pu(77,`div`,22),KD(78,`
        `),Qu(79,`b`,23),KD(80),iL(81,`translate`),Mv(),KD(82,`

      `),Pu(83,`div`,24),KD(84,`
        `),CD(85,Uo,5,3),Pu(86,`button`,25),tp(`click`,function(){Wk(s);let y=sz(99);return $k(i.confirmChannel(y))}),KD(87),iL(88,`translate`),Mv(),KD(89,`
      `),Mv(),KD(90,`
    `),Mv(),KD(91,`
  `),Mv(),KD(92,`
`),Mv(),KD(93,`

`),KD(94,`
`),kD(95,Ko,3,0,`ng-template`,null,0,sL),KD(97,`

`),kD(98,Xo,21,12,`ng-template`,null,1,sL),KD(100,`
`)}o&2&&(xC(15),Lv(i.plugin?.CoordinatorModel||`—`),xC(5),Lv(i.plugin?.CoordinatorFirmwareVersion||i.coordinator?.[`Display Firmware Version`]||`—`),xC(5),Lv(i.coordinator?.IEEE||`—`),xC(5),Lv(i.coordinator?.[`Short Address`]||`—`),xC(5),Lv(i.channel??`—`),xC(5),Lv(i.coordinator?.PANID||`—`),xC(5),Lv(i.coordinator?.[`Extended PANID`]||`—`),xC(5),DD(i.canSoftReset?50:-1),xC(8),DD(i.hasEnergy?58:59),xC(2),Yu(`aria-label`,oL(61,18,`admin.coord.channel.title`)),xC(3),TD(i.bars),xC(7),Lv(aL(71,20,`admin.coord.channel.current`,Zz(28,we,i.channel??`—`))),xC(3),DD(i.selected?73:-1),xC(2),xv(`current`,i.channel)(`selected`,i.selected),xC(5),Fv(`
        `,oL(81,23,`admin.coord.channel.warning`),`
      `),xC(5),DD(i.selected?85:-1),xC(),xv(`disabled`,!i.selected),xC(),Fv(`
          `,aL(88,25,`admin.coord.channel.button`,Zz(30,we,i.selected??`…`)),`
        `))},dependencies:[wh,y1,VJ,gD,I1,qJ],styles:[`.coordinator-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1.25rem;align-items:flex-start}.side[_ngcontent-%COMP%]{display:flex;flex:1 1 23rem;flex-direction:column;gap:1.25rem;max-width:26rem}.channel-card[_ngcontent-%COMP%]{flex:999 1 30rem;min-width:0}.card-title[_ngcontent-%COMP%]{margin-bottom:.25rem;font-size:1rem;font-weight:600}.hint[_ngcontent-%COMP%]{display:block;font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]{display:grid;grid-template-columns:max-content auto;gap:.375rem 1.25rem;margin:.75rem 0 0}.facts[_ngcontent-%COMP%]   dt[_ngcontent-%COMP%]{font-weight:400;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]   dd[_ngcontent-%COMP%]{margin:0;overflow-wrap:anywhere}.action-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem;align-items:center;justify-content:space-between;margin-top:.5rem}.action-row[_ngcontent-%COMP%]   .hint[_ngcontent-%COMP%]{flex:1 1 12rem}.chart[_ngcontent-%COMP%], .channels[_ngcontent-%COMP%]{display:flex;gap:.375rem}.column[_ngcontent-%COMP%], .channel[_ngcontent-%COMP%]{flex:1 1 0;min-width:0}.wifi-bands[_ngcontent-%COMP%]{display:flex;gap:.375rem;margin-top:1rem;padding:0 .125rem}.wifi-bands[_ngcontent-%COMP%] > span[_ngcontent-%COMP%]{min-width:0}.wifi-bands[_ngcontent-%COMP%] + .wifi-bands[_ngcontent-%COMP%]{margin-top:.25rem}.wifi-band[_ngcontent-%COMP%]{padding:.375rem .25rem;overflow:hidden;font-size:.8125rem;color:var(--%NS%bs-body-color);text-align:center;white-space:nowrap;text-overflow:ellipsis;background-color:var(--%NS%bs-secondary-bg);border-radius:var(--%NS%bs-border-radius-sm)}.wifi-band.mine[_ngcontent-%COMP%]{font-weight:600;color:var(--%NS%bs-warning-text-emphasis);background-color:var(--%NS%bs-warning-bg-subtle)}.chart[_ngcontent-%COMP%]{align-items:flex-end;height:9rem;margin-top:.5rem;padding:0 .125rem;border-bottom:1px solid var(--%NS%bs-border-color)}.column[_ngcontent-%COMP%]{display:flex;flex-direction:column;justify-content:flex-end;height:100%}.value[_ngcontent-%COMP%]{font-size:.625rem;color:var(--%NS%bs-secondary-color);text-align:center}.bar[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-border-subtle);border-radius:3px 3px 0 0}.bar.current[_ngcontent-%COMP%]{background-color:var(--%NS%bs-emphasis-color)}.bar.selected[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary)}.channels[_ngcontent-%COMP%]{margin-top:.375rem;padding:0 .125rem}.channel[_ngcontent-%COMP%]{min-height:2.25rem;padding:0;font-size:.8125rem;color:var(--%NS%bs-body-color);background:none;border:1px solid transparent;border-radius:var(--%NS%bs-border-radius-sm)}.channel[_ngcontent-%COMP%]:hover:not(:disabled){border-color:var(--%NS%bs-border-color)}.channel.clear[_ngcontent-%COMP%]{color:var(--%NS%bs-success-text-emphasis);background-color:var(--%NS%bs-success-bg-subtle)}.channel.current[_ngcontent-%COMP%]{font-weight:700;opacity:1}.channel.selected[_ngcontent-%COMP%]{font-weight:700;color:var(--%NS%bs-primary-text-emphasis);background-color:var(--%NS%bs-primary-bg-subtle);border:2px solid var(--%NS%bs-primary)}.legend[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 1rem;margin:.75rem 0 1rem;font-size:.75rem;color:var(--%NS%bs-secondary-color)}.swatch[_ngcontent-%COMP%]{display:inline-block;width:.75rem;height:.75rem;margin-right:.375rem;vertical-align:-.125rem;border-radius:3px}.swatch.current[_ngcontent-%COMP%]{background-color:var(--%NS%bs-emphasis-color)}.swatch.selected[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary)}.actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;justify-content:flex-end}`],changeDetection:1})}return n})();var ta=()=>({action:`pairing`});var na=()=>({action:`pairing`,pairing:`greenpower`});function ia(n,d){if(n&1&&(KD(0,`
      `),Pu(1,`ul`,1),iL(2,`translate`),KD(3,`
        `),Pu(4,`li`,2),KD(5,`
          `),Pu(6,`a`,3),KD(7),iL(8,`translate`),Mv(),KD(9,`
        `),Mv(),KD(10,`
        `),Pu(11,`li`,2),KD(12,`
          `),Pu(13,`a`,3),KD(14),iL(15,`translate`),Mv(),KD(16,`
        `),Mv(),KD(17,`
      `),Mv(),KD(18,`
    `)),n&2){let t=RD(2);xC(),Yu(`aria-label`,oL(2,11,`admin.provisioning.tabs.label`)),xC(5),HD(`active`,t.pairing!==`greenpower`),xv(`queryParams`,$z(17,ta)),Yu(`aria-current`,t.pairing!==`greenpower`?`page`:null),xC(),Lv(oL(8,13,`admin.provisioning.tab.zigbee`)),xC(6),HD(`active`,t.pairing===`greenpower`),xv(`queryParams`,$z(18,na)),Yu(`aria-current`,t.pairing===`greenpower`?`page`:null),xC(),Lv(oL(15,15,`admin.provisioning.tab.greenpower`))}}function oa(n,d){if(n&1&&(KD(0,`
      `),Qu(1,`app-admin-green-power`,4),KD(2,`
    `)),n&2){let t=RD(2);xC(),xv(`needsProxy`,t.greenPowerNeedsProxy)}}function aa(n,d){n&1&&(KD(0,`
      `),Qu(1,`app-admin-provisioning`),KD(2,`
    `))}function ra(n,d){if(n&1&&(KD(0,`
    `),KD(1,`
    `),CD(2,ia,19,19),CD(3,oa,3,1)(4,aa,3,0)),n&2){let t=RD();xC(2),DD(t.greenPowerSupported?2:-1),xC(),DD(t.pairing===`greenpower`&&t.greenPowerSupported?3:t.pairing!==`greenpower`||t.greenPowerSupported===!1?4:-1)}}function la(n,d){n&1&&(KD(0,`
    `),Qu(1,`app-admin-groups`),KD(2,`
  `))}function da(n,d){n&1&&(KD(0,`
    `),Qu(1,`app-admin-coordinator`),KD(2,`
  `))}function sa(n,d){n&1&&(KD(0,`
    `),Qu(1,`app-admin-plugin`),KD(2,`
  `))}var rn=(()=>{class n extends p{activatedRoute;apiService;action=`plugin`;pairing=`zigbee`;greenPowerSupported=null;greenPowerNeedsProxy=!1;constructor(t,o){super(),this.activatedRoute=t,this.apiService=o}ngOnInit(){this.subs.sink=this.activatedRoute.queryParamMap.subscribe(t=>{this.action=t.get(`action`)||`plugin`,this.pairing=t.get(`pairing`)||`zigbee`}),this.subs.sink=this.apiService.getPlugin().subscribe({next:t=>{this.greenPowerSupported=r(t),this.greenPowerNeedsProxy=o(t)},error:()=>this.greenPowerSupported=!1})}static ɵfac=function(o){return new(o||n)(He(Cr$1),He(Yee))};static ɵcmp=$u({type:n,selectors:[[`app-admin`]],standalone:!1,features:[yD],decls:7,vars:2,consts:[[3,`active`],[1,`nav`,`nav-pills`,`pairing-tabs`],[1,`nav-item`],[`routerLink`,`/admin`,1,`nav-link`,3,`queryParams`],[3,`needsProxy`]],template:function(o,i){if(o&1&&(Qu(0,`app-admin-tabs`,0),KD(1,`

`),CD(2,ra,5,2)(3,la,3,0)(4,da,3,0)(5,sa,3,0),KD(6,`
`)),o&2){let s;xv(`active`,i.action),xC(2),DD((s=i.action)===`pairing`?2:s===`group`?3:s===`coordinator`?4:5)}},dependencies:[wh,me,Yt,Kt,en,nn,an,qJ],styles:[`.pairing-tabs[_ngcontent-%COMP%]{margin-bottom:1.25rem}`],changeDetection:1})}return n})();var ca=[`panel`];var ma=(n,d)=>({date:n,status:d});var pa=n=>({date:n});var ln=n=>({target:n});var mn=n=>({type:n});var _a=(n,d)=>({report:n,record:d,field:`MinInterval`});var xa=(n,d)=>({report:n,record:d,field:`MaxInterval`});var pn=n=>({status:n});var ua=(n,d)=>({report:n,record:d,field:`Change`});var _n=n=>({value:n});var ga=n=>({count:n});var fa=(n,d)=>d._NwkId;var Ca=(n,d)=>d.ep+d.id;var va=(n,d)=>d.attribute;var ba=(n,d)=>d.Attribute;var ha=(n,d)=>d.NwkId+d.Ep;function wa(n,d){if(n&1&&KD(0),n&2){let t=RD().$implicit;Fv(`
              \xB7 `,t.Model,`
            `)}}function Sa(n,d){if(n&1){let t=nz();KD(0,`
        `),Pu(1,`button`,8),tp(`click`,function(){let i=Wk(t).$implicit,s=RD();return $k(s.select(i))}),KD(2,`
          `),Pu(3,`b`),KD(4),Mv(),KD(5,`
          `),Pu(6,`span`,9)(7,`span`,10),KD(8),Mv(),KD(9,`
            `),CD(10,wa,1,1),Mv(),KD(11,`
        `),Mv(),KD(12,`
      `)}if(n&2){let t=d.$implicit,o=RD();xC(),HD(`active`,o.device?._NwkId===t._NwkId),Yu(`aria-current`,o.device?._NwkId===t._NwkId?`true`:null),xC(3),Lv(t.ZDeviceName||t._NwkId),xC(4),Lv(t._NwkId),xC(2),DD(t.Model?10:-1)}}function ya(n,d){n&1&&(KD(0,`
      `),Qu(1,`div`,11),KD(2,`
    `))}function Ea(n,d){if(n&1&&(KD(0),iL(1,`date`),iL(2,`translate`)),n&2){let t=RD(2);Fv(`
              `,aL(2,4,`tools.bind.table.read`,Kz(7,ma,aL(1,1,t.table.TimeStamp*1e3,`dd/MM/yyyy HH:mm`),t.table.Status)),`
            `)}}function Ta(n,d){n&1&&(KD(0),iL(1,`translate`)),n&2&&Fv(`
              `,oL(1,1,`tools.bind.table.none`),`
            `)}function Pa(n,d){if(n&1&&(KD(0),iL(1,`date`),iL(2,`translate`)),n&2){let t=RD(3);Fv(`
                `,aL(2,4,`tools.bind.read.date`,Zz(7,pa,aL(1,1,t.read.TimeStamp*1e3,`dd/MM/yyyy HH:mm`))),`
              `)}}function Ia(n,d){n&1&&(KD(0),iL(1,`translate`)),n&2&&Fv(`
                `,oL(1,1,`tools.bind.read.none`),`
              `)}function ka(n,d){if(n&1&&(KD(0,`
              \xB7
              `),CD(1,Pa,3,9)(2,Ia,2,3)),n&2){let t=RD(2);xC(),DD(t.read?.TimeStamp?1:2)}}function Ma(n,d){if(n&1){let t=nz();KD(0,`
            `),Pu(1,`button`,14),tp(`click`,function(){Wk(t);let i=RD(2);return $k(i.requestReporting())}),KD(2),iL(3,`translate`),Mv(),KD(4,`
            `),Pu(5,`button`,14),tp(`click`,function(){Wk(t);let i=RD(2);return $k(i.sendReporting())}),KD(6),iL(7,`translate`),Mv(),KD(8,`
          `)}n&2&&(xC(2),Fv(`
              `,oL(3,2,`tools.bind.read.request`),`
            `),xC(4),Fv(`
              `,oL(7,4,`tools.bind.report.send`),`
            `))}function Oa(n,d){n&1&&(KD(0,`
        `),Pu(1,`div`,15),Qu(2,`span`,16),Mv(),KD(3,`
      `))}function Na(n,d){n&1&&(KD(0,`
        `),Qu(1,`p`,17),KD(2,`
      `))}function Ba(n,d){n&1&&(KD(0,`
                  `),Qu(1,`th`,22),KD(2,`
                  `),Qu(3,`th`,23),KD(4,`
                  `),Qu(5,`th`,24),KD(6,`
                `))}function Fa(n,d){if(n&1&&KD(0),n&2){let t=RD().$implicit;Fv(`
                            \xB7 ep `,t.ep,`
                          `)}}function Va(n,d){if(n&1){let t=nz();KD(0,`
                            `),Pu(1,`button`,28),iL(2,`translate`),iL(3,`translate`),tp(`click`,function(){Wk(t);let i=RD().$implicit,s=RD().$implicit,x=RD(3);return $k(x.unbind(s,i))}),KD(4,`
                              \xD7
                            `),Mv(),KD(5,`
                          `)}if(n&2){let t=RD().$implicit;xC(),xv(`title`,aL(2,2,`tools.bind.unbind`,Zz(8,ln,t.label))),Yu(`aria-label`,aL(3,5,`tools.bind.unbind`,Zz(10,ln,t.label)))}}function Aa(n,d){if(n&1&&(KD(0,`
                        `),Pu(1,`span`,27),KD(2),CD(3,Fa,1,1),CD(4,Va,6,12),Mv(),KD(5,`
                      `)),n&2){let t=d.$implicit;xC(2),Fv(`
                          `,t.label,`
                          `),xC(),DD(t.ep?3:-1),xC(),DD(t.destIeee?4:-1)}}function Da(n,d){if(n&1){let t=nz();KD(0,`
                        `),Pu(1,`button`,29),tp(`click`,function(){Wk(t);let i=RD().$implicit,s=RD(3);return $k(s.startBind(i))}),KD(2),iL(3,`translate`),Mv(),KD(4,`
                      `)}n&2&&(xC(2),Fv(`
                          + `,oL(3,1,`tools.bind.bind`),`
                        `))}function Ra(n,d){if(n&1&&(KD(0,`
                            `),Pu(1,`option`,35),KD(2),Mv(),KD(3,`
                          `)),n&2){let t=d.$implicit;xC(),xv(`ngValue`,t),xC(),QD(`
                              `,t.ZDeviceName||t.NwkId,` · ep `,t.Ep,` · `,t.NwkId,`
                            `)}}function La(n,d){if(n&1){let t=nz();KD(0,`
                      `),Pu(1,`div`,30),KD(2,`
                        `),Pu(3,`label`,31),KD(4),iL(5,`translate`),Mv(),KD(6,`
                        `),Pu(7,`select`,32),xO(),iI(`ngModelChange`,function(i){Wk(t);let s=RD(4);return Fz(s.target,i)||(s.target=i),$k(i)}),KD(8,`
                          `),Pu(9,`option`,33),KD(10),iL(11,`translate`),Mv(),KD(12,`
                          `),ID(13,Ra,4,4,null,null,ha),Mv(),KD(15,`
                        `),Pu(16,`button`,34),tp(`click`,function(){Wk(t);let i=RD(4);return $k(i.bind())}),KD(17),iL(18,`translate`),Mv(),KD(19,`
                        `),Pu(20,`button`,29),tp(`click`,function(){Wk(t);let i=RD(4);return $k(i.adding=null)}),KD(21),iL(22,`translate`),Mv(),KD(23,`
                      `),Mv(),KD(24,`
                    `)}if(n&2){let t=RD().$implicit,o=RD(3);xC(3),xv(`for`,`bind-target-`+t.ep+t.id),xC(),Lv(oL(5,9,`tools.bind.to`)),xC(3),xv(`id`,`bind-target-`+t.ep+t.id),nI(`ngModel`,o.target),PO(),xC(2),xv(`ngValue`,null),xC(),Lv(oL(11,11,`tools.bind.choose`)),xC(3),TD(o.targets),xC(3),xv(`disabled`,!o.target),xC(),Fv(`
                          `,oL(18,13,`tools.bind.bind`),`
                        `),xC(4),Fv(`
                          `,oL(22,15,`tools.bind.cancel`),`
                        `)}}function ja(n,d){if(n&1&&(KD(0,`
                        `),Pu(1,`span`,9),KD(2),iL(3,`translate`),Mv(),KD(4,`
                      `)),n&2){RD();let t=Bz(1),o=RD(4);xC(2),Lv(aL(3,1,o.readProblem(t),Zz(4,pn,t.Status)))}}function Wa(n,d){n&1&&Nv(0)}function za(n,d){n&1&&Nv(0)}function Ga(n,d){n&1&&Nv(0)}function $a(n,d){if(n&1){let t=nz();KD(0,`
                        `),Pu(1,`input`,38),iL(2,`translate`),tp(`change`,function(i){Wk(t);let s=RD().$implicit,x=RD(4);return $k(x.setValue(s,`Change`,i.target.value))}),Mv(),KD(3,`
                        `),kD(4,Ga,1,0,`ng-container`,39),KD(5,`
                      `)}if(n&2){let t=RD().$implicit,o=Bz(1),i=RD().$implicit,s=RD(3),x=sz(25);xC(),xv(`value`,s.value(t,`Change`)),Yu(`aria-label`,oL(2,4,`tools.bind.col.change`)+` `+i.id+`/`+t.attribute),xC(3),xv(`ngTemplateOutlet`,x)(`ngTemplateOutletContext`,Kz(6,ua,t,o))}}function qa(n,d){n&1&&(KD(0,`
                        `),Pu(1,`span`,9),KD(2,`—`),Mv(),KD(3,`
                      `))}function Za(n,d){if(n&1){let t=nz();KD(0,`
                  `),oI(1),KD(2,`
                  `),Pu(3,`tr`,36),KD(4,`
                    `),Pu(5,`td`,37),KD(6,`
                      `),Pu(7,`span`,10),KD(8),Mv(),KD(9,`
                    `),Mv(),KD(10,`
                    `),Pu(11,`td`),KD(12,`
                      `),Pu(13,`span`,9),KD(14),iL(15,`translate`),Mv(),KD(16,`
                      `),CD(17,ja,5,6),Mv(),KD(18,`
                    `),Pu(19,`td`),KD(20,`
                      `),Pu(21,`input`,38),iL(22,`translate`),tp(`change`,function(i){let s=Wk(t).$implicit,x=RD(4);return $k(x.setValue(s,`MinInterval`,i.target.value))}),Mv(),KD(23,`
                      `),kD(24,Wa,1,0,`ng-container`,39),KD(25,`
                    `),Mv(),KD(26,`
                    `),Pu(27,`td`),KD(28,`
                      `),Pu(29,`input`,38),iL(30,`translate`),tp(`change`,function(i){let s=Wk(t).$implicit,x=RD(4);return $k(x.setValue(s,`MaxInterval`,i.target.value))}),Mv(),KD(31,`
                      `),kD(32,za,1,0,`ng-container`,39),KD(33,`
                    `),Mv(),KD(34,`
                    `),Pu(35,`td`),KD(36,`
                      `),CD(37,$a,6,9)(38,qa,4,0),Mv(),KD(39,`
                  `),Mv(),KD(40,`
                `)}if(n&2){let t=d.$implicit,o=RD().$implicit,i=RD(3),s=sz(25);xC();let x=jz(i.deviceRecord(o,t.attribute));xC(2),HD(`changed`,i.changed(t)),xC(5),Lv(t.attribute),xC(6),Lv(aL(15,19,`tools.bind.type`,Zz(26,mn,t.info.DataType))),xC(3),DD(x&&!i.reads(x)?17:-1),xC(4),HD(`is-invalid`,!i.reportValid(t)),xv(`value`,i.value(t,`MinInterval`)),Yu(`aria-label`,oL(22,22,`tools.bind.col.min`)+` `+o.id+`/`+t.attribute),xC(3),xv(`ngTemplateOutlet`,s)(`ngTemplateOutletContext`,Kz(28,_a,t,x)),xC(5),HD(`is-invalid`,!i.reportValid(t)),xv(`value`,i.value(t,`MaxInterval`)),Yu(`aria-label`,oL(30,24,`tools.bind.col.max`)+` `+o.id+`/`+t.attribute),xC(3),xv(`ngTemplateOutlet`,s)(`ngTemplateOutletContext`,Kz(31,xa,t,x)),xC(5),DD(i.changeEditable(t)?37:38)}}function Ha(n,d){if(n&1&&(KD(0,`
                        `),Pu(1,`span`,9),KD(2),iL(3,`translate`),Mv(),KD(4,`
                      `)),n&2){let t=RD().$implicit;xC(2),Lv(aL(3,1,`tools.bind.type`,Zz(4,mn,t.DataType)))}}function Ua(n,d){if(n&1&&(KD(0,`
                        `),Pu(1,`span`,9),KD(2),iL(3,`translate`),Mv(),KD(4,`
                      `)),n&2){let t=RD().$implicit,o=RD(4);xC(2),Lv(aL(3,1,o.readProblem(t),Zz(4,pn,t.Status)))}}function Ja(n,d){if(n&1&&(KD(0,`
                        `),Pu(1,`td`),KD(2,`
                          `),Pu(3,`span`,9),KD(4),iL(5,`translate`),Mv(),KD(6,`
                        `),Mv(),KD(7,`
                      `)),n&2){let t=d.$implicit,o=RD(2).$implicit,i=RD(4);xC(4),Lv(aL(5,1,`tools.bind.read.value`,Zz(4,_n,i.deviceValue(o,t))))}}function Qa(n,d){if(n&1&&(KD(0,`
                      `),ID(1,Ja,8,6,null,null,X_)),n&2){let t=RD(5);xC(),TD(t.readFields)}}function Ya(n,d){if(n&1&&(KD(0,`
                  `),Pu(1,`tr`,36),KD(2,`
                    `),Pu(3,`td`,37),KD(4,`
                      `),Pu(5,`span`,10),KD(6),Mv(),KD(7,`
                    `),Mv(),KD(8,`
                    `),Pu(9,`td`),KD(10,`
                      `),CD(11,Ha,5,6)(12,Ua,5,6),Mv(),KD(13,`
                    `),CD(14,Qa,3,0),Mv(),KD(15,`
                `)),n&2){let t=d.$implicit,o=RD(4);xC(6),Lv(t.Attribute),xC(3),Yu(`colspan`,o.reads(t)?1:4),xC(2),DD(o.reads(t)?11:12),xC(3),DD(o.reads(t)?14:-1)}}function Ka(n,d){if(n&1&&(KD(0,`
                `),Pu(1,`tr`,25),KD(2,`
                  `),Pu(3,`td`),KD(4,`
                    `),Pu(5,`b`,10),KD(6),Mv(),KD(7),Pu(8,`span`,9),KD(9),Mv(),KD(10,`
                  `),Mv(),KD(11,`
                  `),Pu(12,`td`),KD(13,`
                    `),Pu(14,`div`,26),KD(15,`
                      `),ID(16,Aa,6,3,null,null,K_),CD(18,Da,5,3),Mv(),KD(19,`
                    `),CD(20,La,25,17),Mv(),KD(21,`
                `),Mv(),KD(22,`
                `),ID(23,Za,41,34,null,null,va),ID(25,Ya,16,4,null,null,ba)),n&2){let t=d.$implicit,o=RD(3);xC(6),Lv(t.id),xC(),Fv(` `,t.name,`
                    `),xC(2),Fv(`ep `,t.ep),xC(3),Yu(`colspan`,o.zigpy?4:1),xC(4),TD(t.bindings),xC(2),DD(o.adding!==t?18:-1),xC(2),DD(o.adding===t?20:-1),xC(3),TD(t.reports),xC(2),TD(t.deviceOnly)}}function Xa(n,d){if(n&1&&(KD(0,`
        `),Pu(1,`div`,18),KD(2,`
          `),Pu(3,`table`,19),KD(4,`
            `),Pu(5,`thead`),KD(6,`
              `),Pu(7,`tr`),KD(8,`
                `),Qu(9,`th`,20),KD(10,`
                `),Qu(11,`th`,21),KD(12,`
                `),CD(13,Ba,7,0),Mv(),KD(14,`
            `),Mv(),KD(15,`
            `),Pu(16,`tbody`),KD(17,`
              `),ID(18,Ka,27,6,null,null,Ca),Mv(),KD(20,`
          `),Mv(),KD(21,`
        `),Mv(),KD(22,`
      `)),n&2){let t=RD(2);xC(13),DD(t.zigpy?13:-1),xC(5),TD(t.rows)}}function er(n,d){if(n&1){let t=nz();KD(0,`
            `),Pu(1,`button`,14),tp(`click`,function(){Wk(t);let i=RD(3);return $k(i.discard())}),KD(2),iL(3,`translate`),Mv(),KD(4,`
          `)}n&2&&(xC(2),Fv(`
              `,oL(3,1,`tools.bind.discard`),`
            `))}function tr(n,d){if(n&1){let t=nz();KD(0,`
        `),Pu(1,`div`,40),KD(2,`
          `),Pu(3,`button`,41),tp(`click`,function(){Wk(t);let i=RD(2);return $k(i.resetReporting())}),KD(4),iL(5,`translate`),Mv(),KD(6,`
          `),Qu(7,`span`,42),KD(8,`
          `),CD(9,er,5,3),Pu(10,`button`,43),tp(`click`,function(){Wk(t);let i=RD(2);return $k(i.saveReporting())}),KD(11),iL(12,`translate`),Mv(),KD(13,`
        `),Mv(),KD(14,`
      `)}if(n&2){let t=RD(2);xC(4),Fv(`
            `,oL(5,4,`tools.bind.report.defaults`),`
          `),xC(5),DD(t.changes?9:-1),xC(),xv(`disabled`,!t.changes||!t.valid),xC(),Fv(`
            `,aL(12,6,`tools.bind.save`,Zz(9,ga,t.changes)),`
          `)}}function nr(n,d){n&1&&(KD(0,`
        `),Qu(1,`p`,44),KD(2,`
      `))}function ir(n,d){if(n&1){let t=nz();KD(0,`
      `),Pu(1,`div`,12),KD(2,`
        `),Pu(3,`div`),KD(4,`
          `),Pu(5,`h2`),KD(6),Mv(),KD(7,`
          `),Pu(8,`span`,9),KD(9,`
            `),Pu(10,`span`,10),KD(11),Mv(),KD(12,` \xB7
            `),CD(13,Ea,3,10)(14,Ta,2,3),CD(15,ka,3,1),Mv(),KD(16,`
        `),Mv(),KD(17,`
        `),Pu(18,`div`,13),KD(19,`
          `),Pu(20,`button`,14),tp(`click`,function(){Wk(t);let i=RD();return $k(i.requestTable())}),KD(21),iL(22,`translate`),Mv(),KD(23,`
          `),CD(24,Ma,9,6),Mv(),KD(25,`
      `),Mv(),KD(26,`

      `),CD(27,Oa,4,0)(28,Na,3,0)(29,Xa,23,1),CD(30,tr,15,11)(31,nr,3,0)}if(n&2){let t=RD();xC(6),Lv(t.device.ZDeviceName||t.device._NwkId),xC(5),Lv(t.device._NwkId),xC(2),DD(t.table?13:14),xC(2),DD(t.zigpy?15:-1),xC(6),Fv(`
            `,oL(22,8,`tools.bind.table.request`),`
          `),xC(3),DD(t.zigpy?24:-1),xC(3),DD(t.loading?27:t.rows.length?29:28),xC(3),DD(t.zigpy&&t.reporting?.length?30:t.zigpy?-1:31)}}function or(n,d){if(n&1&&(KD(0,`
    `),Pu(1,`span`,45),iL(2,`translate`),KD(3),iL(4,`translate`),Mv(),KD(5,`
  `)),n&2){let t=RD(),o=t.report,i=t.record,s=t.field,x=RD();xC(),HD(`differs`,x.differs(o,i,s)),xv(`title`,x.differs(o,i,s)?oL(2,4,`tools.bind.read.differs`):``),xC(2),Fv(`
      `,aL(4,6,`tools.bind.read.value`,Zz(9,_n,x.deviceValue(i,s))),`
    `)}}function ar(n,d){if(n&1&&(KD(0,`
  `),CD(1,or,6,11)),n&2){let t=d.record,o=RD();xC(),DD(o.reads(t)?1:-1)}}var nt={10:1,20:2,21:4,22:6,23:8,24:10,25:12,26:14,27:16,28:2,29:4,"2a":6,"2b":8,"2c":10,"2d":12,"2e":14,"2f":16,38:4,39:8,"3a":16,e0:8,e1:8,e2:8};var dn=65535;var sn=`00`;var cn=`8b`;var xn=(()=>{class n{apiService;toastr;translate;panelRef;readFields=[`MinInterval`,`MaxInterval`,`Change`];plugin;devices=[];search=``;device=null;rows=[];table=null;reporting=null;read=null;bindable=/* @__PURE__ */ new Set;coordinatorIeee=null;loading=!1;adding=null;targets=[];target=null;constructor(t,o,i){this.apiService=t,this.toastr=o,this.translate=i}ngOnInit(){this.apiService.getPlugin().subscribe(t=>this.plugin=t),this.apiService.getCoordinator().subscribe(t=>this.coordinatorIeee=t?.IEEE??null),this.apiService.getBindLSTcluster().subscribe(t=>this.bindable=new Set((t??[]).map(o=>o.ClusterId))),this.apiService.getZDevices().subscribe(t=>{this.devices=(t??[]).filter(o=>o._NwkId!==`0000`&&o.LogicalType!==`Coordinator`).sort((o,i)=>(o.ZDeviceName||o._NwkId).localeCompare(i.ZDeviceName||i._NwkId))})}get shown(){let t=this.search.trim().toLowerCase();return t?this.devices.filter(o=>[o.ZDeviceName,o._NwkId,o.Model].some(i=>i?.toLowerCase().includes(t))):this.devices}get zigpy(){return!!this.plugin?.Zigpy}get changes(){return this.rows.reduce((t,o)=>t+o.reports.filter(i=>this.changed(i)).length,0)}get valid(){return this.rows.every(t=>t.reports.every(o=>this.reportValid(o)))}select(t){this.device=t,this.adding=null,this.table=null,this.reporting=null,this.read=null,this.rows=[],this.loading=!0,this.readTable(),this.zigpy&&(this.apiService.getConfigureReporting(t._NwkId).subscribe(o=>{this.reporting=Array.isArray(o)?o:[],this.build()}),this.readReporting()),this.build(),setTimeout(()=>{let o=this.panelRef?.nativeElement;o&&o.getBoundingClientRect().top>window.innerHeight&&o.scrollIntoView({behavior:`smooth`,block:`start`})})}requestTable(){let t=this.device?._NwkId;t&&this.apiService.getBindingTableRequest(t).subscribe(()=>{this.toastr.success(this.translate.instant(`tools.bind.table.asked`)),hn$1(3e3,5e3).pipe(mn$1(3)).subscribe({next:()=>{this.device?._NwkId===t&&this.readTable()}})})}requestReporting(){let t=this.device?._NwkId;t&&this.apiService.putReportingRead(t).subscribe(()=>{this.toastr.success(this.translate.instant(`tools.bind.read.asked`)),hn$1(3e3,5e3).pipe(mn$1(3)).subscribe({next:()=>{this.device?._NwkId===t&&this.readReporting()}})})}startBind(t){this.adding=t,this.target=null,this.targets=[],this.apiService.getBindLSTdevice(t.id).subscribe(o=>{this.targets=(o??[]).filter(i=>i.NwkId!==this.device?._NwkId)})}bind(){let t=this.adding;!t||!this.device||!this.target||this.apiService.putBinding({sourceIeee:this.device.IEEE,sourceEp:t.ep,destIeee:this.target.IEEE,destEp:this.target.Ep,cluster:t.id}).subscribe(()=>{this.toastr.success(this.translate.instant(`tools.bind.bound`)),this.adding=null})}unbind(t,o){!this.device||!o.destIeee||this.apiService.putUnBinding({sourceIeee:this.device.IEEE,sourceEp:t.ep,destIeee:o.destIeee,destEp:o.ep,cluster:t.id}).subscribe(()=>{this.toastr.success(this.translate.instant(`tools.bind.unbound`)),t.bindings=t.bindings.filter(i=>i!==o)})}value(t,o){let i=t.info[o],s=parseInt(i,16);return isNaN(s)?``:String(s)}setValue(t,o,i){let s=Number(i);if(i===``||!Number.isInteger(s)||s<0){t.info[o]=`invalid`;return}if(o===`Change`){let x=nt[t.info.DataType.toLowerCase()]??0;t.info.Change=x?s.toString(16).toUpperCase().padStart(x,`0`):s.toString(16)}else t.info[o]=s.toString(16).toUpperCase()}changeEditable(t){return(nt[t.info.DataType?.toLowerCase()]??0)>1}changed(t){return[`MinInterval`,`MaxInterval`,`Change`].some(o=>!Object.is(parseInt(t.info[o],16),parseInt(t.original[o],16))||t.info[o]===`invalid`)}reportValid(t){let o=parseInt(t.info.MinInterval,16),i=parseInt(t.info.MaxInterval,16),s=parseInt(t.info.Change,16),x=nt[t.info.DataType?.toLowerCase()]??0,y=x?16**x-1:1/0;return!isNaN(o)&&!isNaN(i)&&o<=dn&&i<=dn&&(isNaN(s)?!this.changeEditable(t):s<=(x===1?1:y))}saveReporting(){let t=this.device?._NwkId;t&&this.apiService.putConfigureReporting(t,this.reporting??[]).subscribe(()=>{this.toastr.success(this.translate.instant(`api.global.succes.saved.notify`)),this.rows.forEach(o=>o.reports.forEach(i=>i.original=w({},i.info))),this.sendReporting(t)})}discard(){this.rows.forEach(t=>t.reports.forEach(o=>Object.assign(o.info,o.original)))}sendReporting(t=this.device?._NwkId){t&&this.apiService.getTriggerConfigureReporting(t).subscribe(()=>this.toastr.success(this.translate.instant(`tools.bind.report.sent`)))}resetReporting(){let t=this.device;t&&this.apiService.deleteConfigureReporting(t._NwkId).subscribe(()=>{this.toastr.success(this.translate.instant(`tools.bind.report.reset`)),this.select(t)})}deviceRecord(t,o){return this.read?.Records.find(i=>i.Ep===t.ep&&i.ClusterId===t.id&&i.Attribute===o)}reads(t){return t?.Status===sn}readProblem(t){return t.Status===cn?`tools.bind.read.notconfigured`:`tools.bind.read.status`}deviceValue(t,o){let i=parseInt(t[o]??``,16);return isNaN(i)?`—`:String(i)}differs(t,o,i){return parseInt(t.original[i]??``,16)!==parseInt(o[i]??``,16)}readReporting(){let t=this.device?._NwkId;t&&this.apiService.getReportingRead(t).subscribe(o=>{this.device?._NwkId===t&&(this.read=Array.isArray(o?.Records)?o:null,this.build())})}readTable(){let t=this.device?._NwkId;t&&this.apiService.getBindingTable(t).subscribe(o=>{this.device?._NwkId===t&&(this.table=o&&typeof o==`object`&&Array.isArray(o.Devices)?o:null,this.loading=!1,this.build())})}build(){if(!this.device)return;let t=new Map(this.rows.flatMap(x=>x.reports).map(x=>[x.info,x.original])),o=[],i=(x,y,R=``)=>{let G=o.find(re=>re.ep===x&&re.id===y);return G||(G={ep:x,id:y,name:R,bindings:[],reports:[],deviceOnly:[]},o.push(G)),R&&!G.name&&(G.name=R),G};(this.device.Ep??[]).forEach(x=>(x.ClusterList??[]).forEach(y=>{let[R,G]=Object.entries(y)[0]??[];R&&this.bindable.has(R)&&i(x.Ep,R,G)}));let s=/* @__PURE__ */ new Set;(this.table?.Devices??[]).forEach(x=>{let y=Object.values(x)[0];if(!y?.Cluster)return;let R=JSON.stringify(y);s.has(R)||(s.add(R),i(y.sourceEp,y.Cluster).bindings.push(this.describe(y)))}),(this.reporting??[]).forEach(x=>{let R=o.find(G=>G.id===x.ClusterId)??i(this.device?.Ep?.[0]?.Ep??`01`,x.ClusterId);(x.Attributes??[]).forEach(G=>{let re=G.Infos?.[0];re&&R.reports.push({attribute:G.Attribute,info:re,original:t.get(re)??w({},re)})})}),(this.read?.Records??[]).forEach(x=>{if(x.Status!==sn&&x.Status!==cn)return;let y=i(x.Ep,x.ClusterId);y.reports.some(R=>R.attribute===x.Attribute)||y.deviceOnly.push(x)}),this.rows=o.filter(x=>this.bindable.has(x.id)||x.bindings.length||x.reports.length||x.deviceOnly.length).sort((x,y)=>x.ep.localeCompare(y.ep)||x.id.localeCompare(y.id))}describe(t){if(t.targetGroupId)return{label:this.translate.instant(`tools.bind.group`,{id:t.targetGroupId}),ep:``,destIeee:null};let o=this.devices.find(x=>x._NwkId===t.targetNwkId||x.IEEE===t.targetIEEE);return{label:t.targetNwkId===`0000`||!!t.targetIEEE&&t.targetIEEE===this.coordinatorIeee?.toLowerCase()?this.translate.instant(`tools.bind.coordinator`):t.targetNickName||o?.ZDeviceName||t.targetNwkId||t.targetIEEE,ep:t.targetEp??``,destIeee:t.targetIEEE??o?.IEEE??null}}static ɵfac=function(o){return new(o||n)(He(Yee),He(ax),He(eo$1))};static ɵcmp=$u({type:n,selectors:[[`app-binding`]],viewQuery:function(o,i){if(o&1&&ND(ca,5),o&2){let s;Ov(s=_v())&&(i.panelRef=s.first)}},standalone:!1,decls:27,vars:11,consts:[[`panel`,``],[`onDevice`,``],[`active`,`binding`],[1,`bind-layout`],[1,`card`,`device-list`],[`type`,`search`,1,`form-control`,`mb-2`,3,`ngModelChange`,`ngModel`,`placeholder`],[1,`devices`],[1,`card`,`main`],[`type`,`button`,1,`device`,3,`click`],[1,`sub`],[1,`font-monospace`],[`translate`,`tools.bind.pick`,1,`card-body`,`hint`],[1,`device-head`],[1,`head-actions`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`],[1,`p-3`],[`role`,`status`,1,`spinner-border`,`spinner-border-sm`,`text-primary`],[`translate`,`tools.bind.empty`,1,`hint`,`p-3`,`m-0`],[1,`table-responsive`],[1,`table`,`align-middle`,`mb-0`],[`translate`,`tools.bind.col.cluster`],[`translate`,`tools.bind.col.bound`],[`translate`,`tools.bind.col.min`],[`translate`,`tools.bind.col.max`],[`translate`,`tools.bind.col.change`],[1,`cluster`],[1,`bindings`],[1,`binding`],[`type`,`button`,1,`unbind`,3,`click`,`title`],[`type`,`button`,1,`btn`,`btn-sm`,`btn-outline-secondary`,3,`click`],[1,`add`],[1,`small`,3,`for`],[1,`form-select`,`form-select-sm`,3,`ngModelChange`,`id`,`ngModel`],[`disabled`,``,3,`ngValue`],[`type`,`button`,1,`btn`,`btn-sm`,`btn-primary`,3,`click`,`disabled`],[3,`ngValue`],[1,`report`],[1,`attr`],[1,`form-control`,`form-control-sm`,`cell`,3,`change`,`value`],[4,`ngTemplateOutlet`,`ngTemplateOutletContext`],[1,`foot`],[`type`,`button`,1,`btn`,`btn-outline-danger`,3,`click`],[`translate`,`tools.bind.report.hint`,1,`hint`,`flex-grow-1`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`,`disabled`],[`translate`,`tools.bind.report.zigpyonly`,1,`hint`,`p-3`,`m-0`],[1,`sub`,3,`title`]],template:function(o,i){if(o&1){let s=nz();Qu(0,`app-admin-tabs`,2),KD(1,`

`),Pu(2,`div`,3),KD(3,`
  `),Pu(4,`nav`,4),iL(5,`translate`),KD(6,`
    `),Pu(7,`input`,5),iL(8,`translate`),iL(9,`translate`),xO(),iI(`ngModelChange`,function(y){return Wk(s),Fz(i.search,y)||(i.search=y),$k(y)}),Mv(),KD(10,`
    `),Pu(11,`div`,6),KD(12,`
      `),ID(13,Sa,13,6,null,null,fa),Mv(),KD(15,`
  `),Mv(),KD(16,`

  `),Pu(17,`section`,7,0),KD(19,`
    `),CD(20,ya,3,0)(21,ir,32,10),Mv(),KD(22,`
`),Mv(),KD(23,`

`),kD(24,ar,2,1,`ng-template`,null,1,sL),KD(26,`
`)}o&2&&(xC(4),Yu(`aria-label`,oL(5,5,`tools.cmd.devices`)),xC(3),nI(`ngModel`,i.search),xv(`placeholder`,oL(8,7,`tools.cmd.search`)),Yu(`aria-label`,oL(9,9,`tools.cmd.search`)),PO(),xC(6),TD(i.shown),xC(7),DD(i.device?21:20))},dependencies:[y1,Wp,qp,yp,Hr$1,qo$1,yo$1,VJ,me,I1,qJ],styles:[`.bind-layout[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1.25rem;align-items:flex-start}.device-list[_ngcontent-%COMP%]{flex:1 1 16rem;padding:.625rem}@media(width>=768px){.device-list[_ngcontent-%COMP%]{max-width:19rem}}.devices[_ngcontent-%COMP%]{max-height:70vh;overflow-y:auto}.device[_ngcontent-%COMP%]{display:block;width:100%;min-height:2.75rem;padding:.5rem .625rem;color:var(--%NS%bs-body-color);text-align:left;background:none;border:0;border-radius:var(--%NS%bs-border-radius)}.device[_ngcontent-%COMP%]   b[_ngcontent-%COMP%]{display:block;font-size:.8125rem;font-weight:600}.device[_ngcontent-%COMP%]:hover{background-color:var(--%NS%bs-tertiary-bg)}.device.active[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle)}.device.active[_ngcontent-%COMP%]   b[_ngcontent-%COMP%]{color:var(--%NS%bs-primary-text-emphasis)}.sub[_ngcontent-%COMP%]{display:block;font-size:.75rem;color:var(--%NS%bs-secondary-color)}.hint[_ngcontent-%COMP%]{font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.main[_ngcontent-%COMP%]{flex:999 1 34rem;min-width:0}.device-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem 1.25rem;align-items:center;justify-content:space-between;padding:.875rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.device-head[_ngcontent-%COMP%]   h2[_ngcontent-%COMP%]{margin:0;font-size:1.125rem;font-weight:600}.head-actions[_ngcontent-%COMP%], .bindings[_ngcontent-%COMP%], .add[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.375rem;align-items:center}th[_ngcontent-%COMP%]{font-size:.75rem;font-weight:600;color:var(--%NS%bs-secondary-color);text-transform:uppercase;letter-spacing:.04em;white-space:nowrap}td[_ngcontent-%COMP%], th[_ngcontent-%COMP%]{padding:.4375rem .75rem;font-size:.8125rem}tr.cluster[_ngcontent-%COMP%]   td[_ngcontent-%COMP%]{background-color:var(--%NS%bs-tertiary-bg);border-top:1px solid var(--%NS%bs-border-color)}tr.report.changed[_ngcontent-%COMP%]   td[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle)}.attr[_ngcontent-%COMP%]{padding-left:1.75rem}.binding[_ngcontent-%COMP%]{display:inline-flex;gap:.25rem;align-items:center;padding:.0625rem .25rem .0625rem .5rem;font-size:.75rem;color:var(--%NS%bs-success-text-emphasis);background-color:var(--%NS%bs-success-bg-subtle);border-radius:var(--%NS%bs-border-radius-sm)}.unbind[_ngcontent-%COMP%]{min-width:1.5rem;min-height:1.5rem;padding:0;color:inherit;background:none;border:0}.add[_ngcontent-%COMP%]{margin-top:.375rem}.add[_ngcontent-%COMP%]   .form-select[_ngcontent-%COMP%]{width:auto;max-width:22rem}.cell[_ngcontent-%COMP%]{width:5.5rem;font-family:var(--%NS%bs-font-monospace)}.sub.differs[_ngcontent-%COMP%]{font-weight:600;color:var(--%NS%bs-warning-text-emphasis)}.foot[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem .75rem;align-items:center;padding:.75rem 1rem;border-top:1px solid var(--%NS%bs-border-color-translucent)}`],changeDetection:1})}return n})();function rr(n,d){n&1&&(KD(0,`
                `),Qu(1,`div`,13),KD(2,`
              `))}function lr(n,d){n&1&&(KD(0,`
                `),Qu(1,`div`,13),KD(2,`
              `))}var un=(()=>{class n{toastr;apiService;formBuilder;translate;form;constructor(t,o,i,s){this.toastr=t,this.apiService=o,this.formBuilder=i,this.translate=s}ngOnInit(){this.form=this.formBuilder.group({Command:[null,gl$1.required],payload:[null]})}putCommand(){this.apiService.putCommandRaw(this.form.value).subscribe(()=>{this.toastr.success(this.translate.instant(`api.global.succes.commandsent.notify`))})}static ɵfac=function(o){return new(o||n)(He(ax),He(Yee),He(sy),He(eo$1))};static ɵcmp=$u({type:n,selectors:[[`app-raw-command`]],standalone:!1,decls:48,vars:15,consts:[[3,`formGroup`],[1,`card`,`h-100`],[`translate`,`tools.rawcommand-zigate.title`,1,`card-header`,`fw-bold`],[1,`card-body`],[1,`card-text`,3,`innerHTML`],[1,`card-text`],[1,`row`],[1,`col-sm-6`],[`type`,`text`,`formControlName`,`Command`,1,`w-100`,`form-control`,3,`placeholder`],[1,`row`,`mt-2`],[`type`,`text`,`formControlName`,`payload`,1,`w-100`,`form-control`,3,`placeholder`],[1,`card-footer`,`d-flex`,`justify-content-end`],[`translate`,`tools.rawcommand-zigate.button.send`,1,`btn`,`btn-primary`,3,`click`,`disabled`],[`translate`,`tools.rawcommand-zigate.error`]],template:function(o,i){o&1&&(Pu(0,`form`,0),KD(1,`
  `),Pu(2,`div`,1),KD(3,`
    `),Qu(4,`div`,2),KD(5,`
    `),Pu(6,`div`,3),KD(7,`
      `),Qu(8,`p`,4),iL(9,`translate`),KD(10,`
      `),Pu(11,`div`,5),KD(12,`
        `),Pu(13,`div`,6),KD(14,`
          `),Pu(15,`div`,7),KD(16,`
            `),Pu(17,`div`),KD(18,`
              `),Pu(19,`input`,8),iL(20,`translate`),xO(),Mv(),KD(21,`
              `),CD(22,rr,3,0),Mv(),KD(23,`
          `),Mv(),KD(24,`
        `),Mv(),KD(25,`
        `),Pu(26,`div`,9),KD(27,`
          `),Pu(28,`div`,7),KD(29,`
            `),Pu(30,`div`),KD(31,`
              `),Pu(32,`input`,10),iL(33,`translate`),xO(),Mv(),KD(34,`
              `),CD(35,lr,3,0),Mv(),KD(36,`
          `),Mv(),KD(37,`
        `),Mv(),KD(38,`
      `),Mv(),KD(39,`
    `),Mv(),KD(40,`
    `),Pu(41,`div`,11),KD(42,`
      `),Pu(43,`button`,12),tp(`click`,function(){return i.putCommand()}),Mv(),KD(44,`
    `),Mv(),KD(45,`
  `),Mv(),KD(46,`
`),Mv(),KD(47,`
`)),o&2&&(xv(`formGroup`,i.form),xC(8),xv(`innerHTML`,oL(9,9,`tools.rawcommand-zigate.subtitle`),BR),xC(11),xv(`placeholder`,Hz(oL(20,11,`tools.rawcommand-zigate.command`))),PO(),xC(3),DD(i.form.controls.Command.dirty&&!i.form.controls.Command.valid?22:-1),xC(10),xv(`placeholder`,Hz(oL(33,13,`tools.rawcommand-zigate.payload`))),PO(),xC(3),DD(i.form.controls.payload.dirty&&!i.form.controls.payload.valid?35:-1),xC(8),xv(`disabled`,!i.form.valid))},dependencies:[ry,yp,qo$1,oy,wf,Nf,VJ,qJ],encapsulation:2,changeDetection:1})}return n})();var sr=[`panel`];var cr=(n,d)=>d._NwkId;var mr=(n,d)=>d.time;var gn=(n,d)=>d.value;function pr(n,d){if(n&1&&KD(0),n&2){let t=RD().$implicit;Fv(`
              \xB7 `,t.Model,`
            `)}}function _r(n,d){n&1&&(KD(0),iL(1,`translate`)),n&2&&Fv(`
              \xB7 `,oL(1,1,`tools.cmd.enddevice`),`
            `)}function xr(n,d){if(n&1){let t=nz();KD(0,`
        `),Pu(1,`button`,10),tp(`click`,function(){let i=Wk(t).$implicit,s=RD();return $k(s.select(i))}),KD(2,`
          `),Pu(3,`b`),KD(4),Mv(),KD(5,`
          `),Pu(6,`span`,11),KD(7,`
            `),Pu(8,`span`,12),KD(9),Mv(),KD(10,`
            `),CD(11,pr,1,1),CD(12,_r,2,3),Mv(),KD(13,`
        `),Mv(),KD(14,`
      `)}if(n&2){let t=d.$implicit,o=RD();xC(),HD(`active`,o.device?._NwkId===t._NwkId),Yu(`aria-current`,o.device?._NwkId===t._NwkId?`true`:null),xC(3),Lv(t.ZDeviceName||t._NwkId),xC(5),Lv(t._NwkId),xC(2),DD(t.Model?11:-1),xC(),DD(t.LogicalType!==`Router`?12:-1)}}function ur(n,d){n&1&&(KD(0,`
      `),Pu(1,`section`,7),KD(2,`
        `),Qu(3,`div`,13),KD(4,`
      `),Mv(),KD(5,`
    `))}function gr(n,d){if(n&1&&KD(0),n&2){let t=RD(2);Fv(`
                \xB7 `,t.device.Model,`
              `)}}function fr(n,d){n&1&&(KD(0,`
          `),Pu(1,`div`,15),Qu(2,`span`,16),Mv(),KD(3,`
        `))}function Cr(n,d){n&1&&(KD(0,`
          `),Qu(1,`div`,17),KD(2,`
        `))}function vr(n,d){if(n&1){let t=nz();KD(0,`
                `),Pu(1,`div`,15),KD(2,`
                  `),Pu(3,`div`,19),KD(4),iL(5,`translate`),Pu(6,`span`,11),KD(7),Mv(),KD(8,`
                  `),Mv(),KD(9,`
                  `),Pu(10,`div`,20),KD(11,`
                    `),Pu(12,`button`,21),tp(`click`,function(){let i=Wk(t).$implicit,s=RD(4);return $k(s.send(`On`,i))}),KD(13),iL(14,`translate`),Mv(),KD(15,`
                    `),Pu(16,`button`,21),tp(`click`,function(){let i=Wk(t).$implicit,s=RD(4);return $k(s.send(`Off`,i))}),KD(17),iL(18,`translate`),Mv(),KD(19,`
                    `),Pu(20,`button`,21),tp(`click`,function(){let i=Wk(t).$implicit,s=RD(4);return $k(s.send(`Toggle`,i))}),KD(21),iL(22,`translate`),Mv(),KD(23,`
                  `),Mv(),KD(24,`
                `),Mv(),KD(25,`
              `)}if(n&2){let t=d.$implicit;xC(4),Fv(`
                    `,oL(5,5,`tools.cmd.power`)),xC(3),Lv(t),xC(6),Fv(`
                      `,oL(14,7,`tools.cmd.on`),`
                    `),xC(4),Fv(`
                      `,oL(18,9,`tools.cmd.off`),`
                    `),xC(4),Fv(`
                      `,oL(22,11,`tools.cmd.toggle`),`
                    `)}}function br(n,d){if(n&1){let t=nz();KD(0,`
                `),Pu(1,`div`,15),KD(2,`
                  `),Pu(3,`label`,22),KD(4),iL(5,`translate`),Pu(6,`span`,11),KD(7,`SetLevel · %`),Mv()(),KD(8,`
                  `),Pu(9,`div`,20),KD(10,`
                    `),Pu(11,`input`,23),xO(),iI(`ngModelChange`,function(i){Wk(t);let s=RD(4);return Fz(s.level,i)||(s.level=i),$k(i)}),Mv(),KD(12,`
                    `),Pu(13,`span`,24),KD(14),Mv(),KD(15,`
                    `),Pu(16,`button`,25),tp(`click`,function(){Wk(t);let i=RD(4);return $k(i.send(`SetLevel`,`LvlControl`,+i.level))}),KD(17),iL(18,`translate`),Mv(),KD(19,`
                  `),Mv(),KD(20,`
                `),Mv(),KD(21,`
              `)}if(n&2){let t=RD(4);xC(4),Lv(oL(5,4,`tools.cmd.level`)),xC(7),nI(`ngModel`,t.level),PO(),xC(3),Fv(``,t.level,` %`),xC(3),Fv(`
                      `,oL(18,6,`tools.cmd.send`),`
                    `)}}function hr(n,d){if(n&1){let t=nz();KD(0,`
                `),Pu(1,`div`,15),KD(2,`
                  `),Pu(3,`div`,19),KD(4),iL(5,`translate`),Pu(6,`span`,11),KD(7,`WindowCovering`),Mv(),KD(8,`
                  `),Mv(),KD(9,`
                  `),Pu(10,`div`,20),KD(11,`
                    `),Pu(12,`button`,21),tp(`click`,function(){Wk(t);let i=RD(4);return $k(i.send(`On`,`WindowCovering`))}),KD(13),iL(14,`translate`),Mv(),KD(15,`
                    `),Pu(16,`button`,21),tp(`click`,function(){Wk(t);let i=RD(4);return $k(i.send(`Off`,`WindowCovering`))}),KD(17),iL(18,`translate`),Mv(),KD(19,`
                    `),Pu(20,`button`,21),tp(`click`,function(){Wk(t);let i=RD(4);return $k(i.send(`Stop`,`WindowCovering`))}),KD(21),iL(22,`translate`),Mv(),KD(23,`
                  `),Mv(),KD(24,`
                `),Mv(),KD(25,`
                `),Pu(26,`div`,15),KD(27,`
                  `),Pu(28,`label`,26),KD(29),iL(30,`translate`),Pu(31,`span`,11),KD(32,`SetLevel · %`),Mv()(),KD(33,`
                  `),Pu(34,`div`,20),KD(35,`
                    `),Pu(36,`input`,27),xO(),iI(`ngModelChange`,function(i){Wk(t);let s=RD(4);return Fz(s.cover,i)||(s.cover=i),$k(i)}),Mv(),KD(37,`
                    `),Pu(38,`span`,24),KD(39),Mv(),KD(40,`
                    `),Pu(41,`button`,25),tp(`click`,function(){Wk(t);let i=RD(4);return $k(i.send(`SetLevel`,`WindowCovering`,+i.cover))}),KD(42),iL(43,`translate`),Mv(),KD(44,`
                  `),Mv(),KD(45,`
                `),Mv(),KD(46,`
              `)}if(n&2){let t=RD(4);xC(4),Fv(`
                    `,oL(5,8,`tools.cmd.cover`)),xC(9),Fv(`
                      `,oL(14,10,`tools.cmd.open`),`
                    `),xC(4),Fv(`
                      `,oL(18,12,`tools.cmd.close`),`
                    `),xC(4),Fv(`
                      `,oL(22,14,`tools.cmd.stop`),`
                    `),xC(8),Lv(oL(30,16,`tools.cmd.coverlevel`)),xC(7),nI(`ngModel`,t.cover),PO(),xC(3),Fv(``,t.cover,` %`),xC(3),Fv(`
                      `,oL(43,18,`tools.cmd.send`),`
                    `)}}function wr(n,d){if(n&1){let t=nz();KD(0,`
                `),Pu(1,`div`,15),KD(2,`
                  `),Pu(3,`label`,28),KD(4),iL(5,`translate`),Pu(6,`span`,11),KD(7,`SetPoint · °C`),Mv()(),KD(8,`
                  `),Pu(9,`div`,20),KD(10,`
                    `),Pu(11,`input`,29),xO(),iI(`ngModelChange`,function(i){Wk(t);let s=RD(4);return Fz(s.setpoint,i)||(s.setpoint=i),$k(i)}),Mv(),KD(12,`
                    `),Pu(13,`span`,24),KD(14,`°C`),Mv(),KD(15,`
                    `),Pu(16,`button`,25),tp(`click`,function(){Wk(t);let i=RD(4);return $k(i.send(`SetPoint`,`ThermoSetpoint`,+i.setpoint))}),KD(17),iL(18,`translate`),Mv(),KD(19,`
                  `),Mv(),KD(20,`
                `),Mv(),KD(21,`
              `)}if(n&2){let t=RD(4);xC(4),Lv(oL(5,3,`tools.cmd.setpoint`)),xC(7),nI(`ngModel`,t.setpoint),PO(),xC(6),Fv(`
                      `,oL(18,5,`tools.cmd.send`),`
                    `)}}function Sr(n,d){if(n&1){let t=nz();KD(0,`
                `),Pu(1,`div`,15),KD(2,`
                  `),Pu(3,`label`,30),KD(4),iL(5,`translate`),Pu(6,`span`,11),KD(7),Mv()(),KD(8,`
                  `),Pu(9,`div`,20),KD(10,`
                    `),Pu(11,`input`,31),xO(),iI(`ngModelChange`,function(i){Wk(t);let s=RD(4);return Fz(s.color,i)||(s.color=i),$k(i)}),Mv(),KD(12,`
                    `),Pu(13,`input`,32),iL(14,`translate`),xO(),iI(`ngModelChange`,function(i){Wk(t);let s=RD(4);return Fz(s.brightness,i)||(s.brightness=i),$k(i)}),Mv(),KD(15,`
                    `),Pu(16,`span`,24),KD(17),Mv(),KD(18,`
                    `),Pu(19,`button`,25),tp(`click`,function(){let i=Wk(t).$implicit,s=RD(4);return $k(s.sendColor(i))}),KD(20),iL(21,`translate`),Mv(),KD(22,`
                  `),Mv(),KD(23,`
                `),Mv(),KD(24,`
              `)}if(n&2){let t=d.$implicit,o=RD(4);xC(3),xv(`for`,`cmd-color-`+t),xC(),Lv(oL(5,9,`tools.cmd.colour`)),xC(3),Lv(t),xC(4),xv(`id`,`cmd-color-`+t),nI(`ngModel`,o.color),PO(),xC(2),nI(`ngModel`,o.brightness),Yu(`aria-label`,oL(14,11,`tools.cmd.brightness`)),PO(),xC(4),Fv(``,o.brightness,` %`),xC(3),Fv(`
                      `,oL(21,13,`tools.cmd.send`),`
                    `)}}function yr(n,d){if(n&1&&(KD(0,`
                        `),Pu(1,`option`,35),KD(2),iL(3,`translate`),Mv(),KD(4,`
                      `)),n&2){let t=d.$implicit;xC(),xv(`ngValue`,t.value),xC(),Lv(oL(3,2,t.label))}}function Er(n,d){if(n&1){let t=nz();KD(0,`
                `),Pu(1,`div`,15),KD(2,`
                  `),Pu(3,`label`,33),KD(4),iL(5,`translate`),Pu(6,`span`,11),KD(7,`PowerStateAfterOffOn`),Mv()(),KD(8,`
                  `),Pu(9,`div`,20),KD(10,`
                    `),Pu(11,`select`,34),xO(),iI(`ngModelChange`,function(i){Wk(t);let s=RD(4);return Fz(s.powerOn,i)||(s.powerOn=i),$k(i)}),KD(12,`
                      `),ID(13,yr,5,4,null,null,gn),Mv(),KD(15,`
                    `),Pu(16,`button`,25),tp(`click`,function(){Wk(t);let i=RD(4);return $k(i.send(`PowerStateAfterOffOn`,null,i.powerOn))}),KD(17),iL(18,`translate`),Mv(),KD(19,`
                  `),Mv(),KD(20,`
                `),Mv(),KD(21,`
              `)}if(n&2){let t=RD(4);xC(4),Lv(oL(5,3,`tools.cmd.poweron`)),xC(7),nI(`ngModel`,t.powerOn),PO(),xC(2),TD(t.powerOnModes),xC(4),Fv(`
                      `,oL(18,5,`tools.cmd.send`),`
                    `)}}function Tr(n,d){if(n&1){let t=nz();KD(0,`
            `),Pu(1,`details`,18),tp(`toggle`,function(i){Wk(t);let s=RD(3);return $k(s.toggled(`commands`,i))}),KD(2,`
              `),Pu(3,`summary`),KD(4),iL(5,`translate`),Mv(),KD(6,`
              `),ID(7,vr,26,13,null,null,X_),CD(9,br,22,8),CD(10,hr,47,20),CD(11,wr,22,7),ID(12,Sr,25,15,null,null,X_),CD(14,Er,22,7),Mv(),KD(15,`
          `)}if(n&2){let t=RD(3);xC(),xv(`open`,!t.collapsed.commands),xC(3),Lv(oL(5,6,`tools.cmd.section.commands`)),xC(3),TD(t.switchTypes),xC(2),DD(t.hasType(`LvlControl`)?9:-1),xC(),DD(t.hasType(`WindowCovering`)?10:-1),xC(),DD(t.hasType(`ThermoSetpoint`)?11:-1),xC(),TD(t.colorTypes),xC(2),DD(t.has(`PowerStateAfterOffOn`)?14:-1)}}function Pr(n,d){if(n&1){let t=nz();KD(0,`
                    `),Pu(1,`button`,21),tp(`click`,function(){Wk(t);let i=RD(4);return $k(i.send(`Identify`,null))}),KD(2),iL(3,`translate`),Mv(),KD(4,`
                  `)}n&2&&(xC(2),Fv(`
                      `,oL(3,1,`tools.cmd.identify.button`),`
                    `))}function Ir(n,d){if(n&1&&(KD(0,`
                        `),Pu(1,`option`,35),KD(2),iL(3,`translate`),Mv(),KD(4,`
                      `)),n&2){let t=d.$implicit;xC(),xv(`ngValue`,t.value),xC(),Lv(oL(3,2,t.label))}}function kr(n,d){if(n&1){let t=nz();KD(0,`
                    `),Pu(1,`select`,37),xO(),iI(`ngModelChange`,function(i){Wk(t);let s=RD(4);return Fz(s.effect,i)||(s.effect=i),$k(i)}),KD(2,`
                      `),ID(3,Ir,5,4,null,null,gn),Mv(),KD(5,`
                    `),Pu(6,`button`,25),tp(`click`,function(){Wk(t);let i=RD(4);return $k(i.send(`IdentifyEffect`,null,i.effect))}),KD(7),iL(8,`translate`),Mv(),KD(9,`
                  `)}if(n&2){let t=RD(4);xC(),nI(`ngModel`,t.effect),PO(),xC(2),TD(t.effects),xC(4),Fv(`
                      `,oL(8,2,`tools.cmd.send`),`
                    `)}}function Mr(n,d){if(n&1){let t=nz();KD(0,`
            `),Pu(1,`details`,18),tp(`toggle`,function(i){Wk(t);let s=RD(3);return $k(s.toggled(`identify`,i))}),KD(2,`
              `),Pu(3,`summary`),KD(4),iL(5,`translate`),Mv(),KD(6,`
              `),Pu(7,`div`,15),KD(8,`
                `),Pu(9,`label`,36),KD(10),iL(11,`translate`),Mv(),KD(12,`
                `),Pu(13,`div`,20),KD(14,`
                  `),CD(15,Pr,5,3),CD(16,kr,10,4),Mv(),KD(17,`
              `),Mv(),KD(18,`
            `),Mv(),KD(19,`
          `)}if(n&2){let t=RD(3);xC(),xv(`open`,!t.collapsed.identify),xC(3),Lv(oL(5,5,`tools.cmd.identify`)),xC(6),Lv(oL(11,7,`tools.cmd.identify`)),xC(5),DD(t.has(`Identify`)?15:-1),xC(),DD(t.has(`IdentifyEffect`)?16:-1)}}function Or(n,d){if(n&1&&(KD(0,`
          `),CD(1,Tr,16,8),CD(2,Mr,20,9)),n&2){let t=RD(2);xC(),DD(t.hasDeviceCommands?1:-1),xC(),DD(t.has(`Identify`)||t.has(`IdentifyEffect`)?2:-1)}}function Nr(n,d){if(n&1){let t=nz();KD(0,`
                `),Pu(1,`input`,61),iL(2,`translate`),iL(3,`translate`),xO(),iI(`ngModelChange`,function(i){Wk(t);let s=RD(3);return Fz(s.raw.group,i)||(s.raw.group=i),$k(i)}),Mv(),KD(4,`
              `)}if(n&2){let t=RD(3);xC(),nI(`ngModel`,t.raw.group),xv(`placeholder`,oL(2,3,`tools.cmd.raw.groupid`)),Yu(`aria-label`,oL(3,5,`tools.cmd.raw.groupid`)),PO()}}function Br(n,d){if(n&1){let t=nz();KD(0,`
          `),Pu(1,`div`,38),KD(2,`
            `),Pu(3,`h3`,39),KD(4),iL(5,`translate`),Mv(),KD(6,`
            `),Qu(7,`p`,40),KD(8,`
            `),Pu(9,`div`,41),KD(10,`
              `),Pu(11,`div`),KD(12,`
                `),Qu(13,`label`,42),KD(14,`
                `),Pu(15,`input`,43),xO(),iI(`ngModelChange`,function(i){Wk(t);let s=RD(2);return Fz(s.raw.ProfileId,i)||(s.raw.ProfileId=i),$k(i)}),Mv(),KD(16,`
              `),Mv(),KD(17,`
              `),Pu(18,`div`),KD(19,`
                `),Qu(20,`label`,44),KD(21,`
                `),Pu(22,`input`,45),xO(),iI(`ngModelChange`,function(i){Wk(t);let s=RD(2);return Fz(s.raw.ClusterId,i)||(s.raw.ClusterId=i),$k(i)}),Mv(),KD(23,`
              `),Mv(),KD(24,`
              `),Pu(25,`div`),KD(26,`
                `),Qu(27,`label`,46),KD(28,`
                `),Pu(29,`input`,47),xO(),iI(`ngModelChange`,function(i){Wk(t);let s=RD(2);return Fz(s.raw.SourceEp,i)||(s.raw.SourceEp=i),$k(i)}),Mv(),KD(30,`
              `),Mv(),KD(31,`
              `),Pu(32,`div`),KD(33,`
                `),Qu(34,`label`,48),KD(35,`
                `),Pu(36,`input`,49),xO(),iI(`ngModelChange`,function(i){Wk(t);let s=RD(2);return Fz(s.raw.TargetEp,i)||(s.raw.TargetEp=i),$k(i)}),Mv(),KD(37,`
              `),Mv(),KD(38,`
              `),Pu(39,`div`),KD(40,`
                `),Qu(41,`label`,50),KD(42,`
                `),Pu(43,`input`,51),xO(),iI(`ngModelChange`,function(i){Wk(t);let s=RD(2);return Fz(s.raw.Sqn,i)||(s.raw.Sqn=i),$k(i)}),Mv(),KD(44,`
              `),Mv(),KD(45,`
            `),Mv(),KD(46,`
            `),Pu(47,`div`,52),KD(48,`
              `),Pu(49,`div`,53),KD(50,`
                `),Pu(51,`input`,54),xO(),iI(`ngModelChange`,function(i){Wk(t);let s=RD(2);return Fz(s.raw.GroupAddressFlag,i)||(s.raw.GroupAddressFlag=i),$k(i)}),Mv(),KD(52,`
                `),Qu(53,`label`,55),KD(54,`
              `),Mv(),KD(55,`
              `),CD(56,Nr,5,7),Pu(57,`div`,53),KD(58,`
                `),Pu(59,`input`,56),xO(),iI(`ngModelChange`,function(i){Wk(t);let s=RD(2);return Fz(s.raw.AckMode,i)||(s.raw.AckMode=i),$k(i)}),Mv(),KD(60,`
                `),Qu(61,`label`,57),KD(62,`
              `),Mv(),KD(63,`
            `),Mv(),KD(64,`
            `),Pu(65,`div`,58),KD(66,`
              `),Pu(67,`input`,59),iL(68,`translate`),iL(69,`translate`),xO(),iI(`ngModelChange`,function(i){Wk(t);let s=RD(2);return Fz(s.raw.Payload,i)||(s.raw.Payload=i),$k(i)}),Mv(),KD(70,`
              `),Pu(71,`button`,60),tp(`click`,function(){Wk(t);let i=RD(2);return $k(i.sendRaw())}),KD(72),iL(73,`translate`),Mv(),KD(74,`
            `),Mv(),KD(75,`
          `),Mv(),KD(76,`
        `)}if(n&2){let t=RD(2);xC(4),Lv(oL(5,14,`tools.cmd.raw.title`)),xC(11),nI(`ngModel`,t.raw.ProfileId),PO(),xC(7),nI(`ngModel`,t.raw.ClusterId),PO(),xC(7),nI(`ngModel`,t.raw.SourceEp),PO(),xC(7),nI(`ngModel`,t.raw.TargetEp),PO(),xC(7),nI(`ngModel`,t.raw.Sqn),PO(),xC(8),nI(`ngModel`,t.raw.GroupAddressFlag),PO(),xC(5),DD(t.raw.GroupAddressFlag?56:-1),xC(3),nI(`ngModel`,t.raw.AckMode),PO(),xC(8),nI(`ngModel`,t.raw.Payload),xv(`placeholder`,oL(68,16,`tools.cmd.raw.payload`)),Yu(`aria-label`,oL(69,18,`tools.cmd.raw.payload`)),PO(),xC(4),xv(`disabled`,!t.rawValid),xC(),Fv(`
                `,oL(73,20,`tools.cmd.raw.send`),`
              `)}}function Fr(n,d){if(n&1&&(KD(0,`
      `),Pu(1,`section`,7,0),KD(3,`
        `),Pu(4,`div`,14),KD(5,`
          `),Pu(6,`div`),KD(7,`
            `),Pu(8,`h2`),KD(9),Mv(),KD(10,`
            `),Pu(11,`span`,11)(12,`span`,12),KD(13),Mv(),KD(14,`
              `),CD(15,gr,1,1),Mv(),KD(16,`
          `),Mv(),KD(17,`
        `),Mv(),KD(18,`

        `),CD(19,fr,4,0)(20,Cr,3,0)(21,Or,3,2),CD(22,Br,77,22),Mv(),KD(23,`
    `)),n&2){let t=RD();xC(9),Lv(t.device.ZDeviceName||t.device._NwkId),xC(4),Lv(t.device._NwkId),xC(2),DD(t.device.Model?15:-1),xC(4),DD(t.capabilities?t.noCommand?20:21:19),xC(3),DD(t.plugin?.Zigpy?22:-1)}}function Vr(n,d){if(n&1&&(KD(0,`
        `),Pu(1,`div`,62),KD(2,`
          `),Pu(3,`span`,12),KD(4),iL(5,`date`),Mv(),KD(6,`
          `),Pu(7,`span`),KD(8),Mv(),KD(9,`
          `),Pu(10,`span`,12),KD(11),Mv(),KD(12,`
          `),Pu(13,`span`,63),KD(14),iL(15,`translate`),Mv(),KD(16,`
        `),Mv(),KD(17,`
      `)),n&2){let t=d.$implicit;xC(4),Lv(aL(5,8,t.time,`HH:mm:ss`)),xC(4),Lv(t.device),xC(3),Lv(t.text),xC(2),HD(`text-bg-success`,t.ok)(`text-bg-danger`,!t.ok),xC(),Fv(`
            `,oL(15,11,t.ok?`tools.cmd.log.sent`:`tools.cmd.log.failed`),`
          `)}}function Ar(n,d){n&1&&(KD(0,`
        `),Qu(1,`p`,64),KD(2,`
      `))}function Dr(n,d){n&1&&(KD(0,`
      `),Qu(1,`app-raw-command`),KD(2,`
    `))}var Rr=[`Switch`,`LivoloSWL`,`LivoloSWR`];var Lr=[`ColorControlRGBWW`,`ColorControlWW`,`ColorControlRGB`];var fn=(()=>{class n{apiService;toastr;translate;panelRef;plugin;devices=[];search=``;device=null;capabilities=null;sent=[];level=50;cover=50;setpoint=20;color=`#ffd9a0`;brightness=80;effect=`00`;powerOn=`01`;collapsed=jr();raw={ProfileId:`0104`,ClusterId:`0006`,SourceEp:`01`,TargetEp:`01`,Sqn:`55`,Payload:``,GroupAddressFlag:!1,AckMode:!1,group:``};effects=[{value:`00`,label:`tools.cmd.effect.blink`},{value:`01`,label:`tools.cmd.effect.breathe`},{value:`02`,label:`tools.cmd.effect.okay`},{value:`0b`,label:`tools.cmd.effect.channel`},{value:`fe`,label:`tools.cmd.effect.finish`},{value:`ff`,label:`tools.cmd.effect.stop`}];powerOnModes=[{value:`00`,label:`tools.cmd.poweron.off`},{value:`01`,label:`tools.cmd.poweron.on`},{value:`02`,label:`tools.cmd.poweron.toggle`},{value:`ff`,label:`tools.cmd.poweron.previous`}];constructor(t,o,i){this.apiService=t,this.toastr=o,this.translate=i}ngOnInit(){this.apiService.getPlugin().subscribe(t=>this.plugin=t),this.apiService.getZDevices().subscribe(t=>{this.devices=(t??[]).filter(o=>o._NwkId!==`0000`&&o.LogicalType!==`Coordinator`).sort((o,i)=>+(i.LogicalType===`Router`)-+(o.LogicalType===`Router`)||(o.ZDeviceName||o._NwkId).localeCompare(i.ZDeviceName||i._NwkId))})}get shown(){let t=this.search.trim().toLowerCase();return t?this.devices.filter(o=>[o.ZDeviceName,o._NwkId,o.Model].some(i=>i?.toLowerCase().includes(t))):this.devices}get switchTypes(){return this.types.filter(t=>Rr.includes(t))}get colorTypes(){return this.types.filter(t=>Lr.includes(t))}hasType(t){return this.types.includes(t)}get hasDeviceCommands(){return this.switchTypes.length>0||this.colorTypes.length>0||[`LvlControl`,`WindowCovering`,`ThermoSetpoint`].some(t=>this.hasType(t))||this.has(`PowerStateAfterOffOn`)}toggled(t,o){let i=!o.target.open;if(this.collapsed[t]!==i){this.collapsed=x(w({},this.collapsed),{[t]:i});try{localStorage.setItem(Cn,JSON.stringify(this.collapsed))}catch(s){}}}get noCommand(){return!!this.capabilities&&!this.capabilities.Capabilities?.length}has(t){return(this.capabilities?.Capabilities??[]).some(o=>o.actuator===t)}select(t){this.device=t,this.capabilities=null,this.raw.TargetEp=t.Ep?.[0]?.Ep??`01`,setTimeout(()=>{let o=this.panelRef?.nativeElement;o&&o.getBoundingClientRect().top>window.innerHeight&&o.scrollIntoView({behavior:`smooth`,block:`start`})}),this.apiService.getDevCap(t._NwkId).subscribe(o=>this.capabilities=o)}send(t,o,i=null,s=null){if(!this.device)return;let x={NwkId:this.device._NwkId,Command:t,Value:typeof i==`number`?Math.round(i).toString(16):i,Color:s};x.Type=o;let y=[t,o,i!==null?String(i):null,s].filter(R=>R).join(` · `);this.track(this.apiService.putDevCommand(x),y)}sendColor(t){let o=this.color.replace(`#`,``),[i,s,x]=[0,2,4].map(y=>parseInt(o.slice(y,y+2),16));this.send(`SetColor`,t,this.brightness,`rgb(${i},${s},${x})`)}sendRaw(){if(!this.device)return;let t={TargetAddr:this.raw.GroupAddressFlag?this.raw.group:this.device._NwkId,GroupAddressFlag:this.raw.GroupAddressFlag,AckMode:this.raw.AckMode,ProfileId:this.raw.ProfileId,ClusterId:this.raw.ClusterId,SourceEp:this.raw.SourceEp,TargetEp:this.raw.TargetEp,Sqn:this.raw.Sqn,Payload:this.raw.Payload},o=`raw ${t.ProfileId} / ${t.ClusterId} \xB7 ${t.TargetAddr} ep ${t.TargetEp} \xB7 ${t.Payload}`;this.track(this.apiService.putCommandRawZigpy(t),o)}get rawValid(){let t=o=>/^[0-9A-Fa-f]+$/.test(o??``);return[`ProfileId`,`ClusterId`,`SourceEp`,`TargetEp`,`Sqn`,`Payload`].every(o=>t(this.raw[o]))&&(!this.raw.GroupAddressFlag||t(this.raw.group))}get types(){return this.capabilities?.Types??[]}track(t,o){let i={time:/* @__PURE__ */ new Date,device:this.device?this.device.ZDeviceName||this.device._NwkId:``,text:o,ok:!0};t.subscribe({next:()=>{this.sent.unshift(i),this.toastr.success(this.translate.instant(`api.global.succes.commandsent.notify`))},error:()=>this.sent.unshift(x(w({},i),{ok:!1}))})}static ɵfac=function(o){return new(o||n)(He(Yee),He(ax),He(eo$1))};static ɵcmp=$u({type:n,selectors:[[`app-command`]],viewQuery:function(o,i){if(o&1&&ND(sr,5),o&2){let s;Ov(s=_v())&&(i.panelRef=s.first)}},standalone:!1,decls:35,vars:13,consts:[[`panel`,``],[`active`,`command`],[1,`command-layout`],[1,`card`,`device-list`],[`type`,`search`,1,`form-control`,`mb-2`,3,`ngModelChange`,`ngModel`,`placeholder`],[1,`devices`],[1,`main`],[1,`card`],[1,`card-body`,`pb-2`],[`translate`,`tools.cmd.log.title`,1,`card-title`],[`type`,`button`,1,`device`,3,`click`],[1,`sub`],[1,`font-monospace`],[`translate`,`tools.cmd.pick`,1,`card-body`,`hint`],[1,`device-head`],[1,`row-cap`],[`role`,`status`,1,`spinner-border`,`spinner-border-sm`,`text-primary`],[`translate`,`tools.cmd.none`,1,`row-cap`,`hint`],[1,`section`,3,`toggle`,`open`],[1,`cap-label`],[1,`cap-controls`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`],[`for`,`cmd-level`,1,`cap-label`],[`id`,`cmd-level`,`type`,`range`,`min`,`0`,`max`,`100`,1,`form-range`,3,`ngModelChange`,`ngModel`],[1,`value`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`],[`for`,`cmd-cover`,1,`cap-label`],[`id`,`cmd-cover`,`type`,`range`,`min`,`0`,`max`,`100`,1,`form-range`,3,`ngModelChange`,`ngModel`],[`for`,`cmd-setpoint`,1,`cap-label`],[`id`,`cmd-setpoint`,`type`,`number`,`min`,`5`,`max`,`35`,1,`form-control`,`narrow`,3,`ngModelChange`,`ngModel`],[1,`cap-label`,3,`for`],[`type`,`color`,1,`form-control`,`form-control-color`,3,`ngModelChange`,`id`,`ngModel`],[`type`,`range`,`min`,`0`,`max`,`100`,1,`form-range`,3,`ngModelChange`,`ngModel`],[`for`,`cmd-poweron`,1,`cap-label`],[`id`,`cmd-poweron`,1,`form-select`,`narrow-select`,3,`ngModelChange`,`ngModel`],[3,`ngValue`],[`for`,`cmd-effect`,1,`cap-label`],[`id`,`cmd-effect`,1,`form-select`,`narrow-select`,3,`ngModelChange`,`ngModel`],[1,`raw`],[1,`section-title`],[`translate`,`tools.cmd.raw.hint`,1,`hint`,`px-3`],[1,`raw-grid`],[`for`,`raw-profile`,`translate`,`tools.cmd.raw.profile`,1,`form-label`],[`id`,`raw-profile`,1,`form-control`,`font-monospace`,3,`ngModelChange`,`ngModel`],[`for`,`raw-cluster`,`translate`,`tools.cmd.raw.cluster`,1,`form-label`],[`id`,`raw-cluster`,1,`form-control`,`font-monospace`,3,`ngModelChange`,`ngModel`],[`for`,`raw-src`,`translate`,`tools.cmd.raw.sourceep`,1,`form-label`],[`id`,`raw-src`,1,`form-control`,`font-monospace`,3,`ngModelChange`,`ngModel`],[`for`,`raw-tgt`,`translate`,`tools.cmd.raw.targetep`,1,`form-label`],[`id`,`raw-tgt`,1,`form-control`,`font-monospace`,3,`ngModelChange`,`ngModel`],[`for`,`raw-sqn`,`translate`,`tools.cmd.raw.sqn`,1,`form-label`],[`id`,`raw-sqn`,1,`form-control`,`font-monospace`,3,`ngModelChange`,`ngModel`],[1,`raw-options`],[1,`form-check`,`form-switch`],[`type`,`checkbox`,`id`,`raw-group`,1,`form-check-input`,3,`ngModelChange`,`ngModel`],[`for`,`raw-group`,`translate`,`tools.cmd.raw.togroup`,1,`form-check-label`],[`type`,`checkbox`,`id`,`raw-ack`,1,`form-check-input`,3,`ngModelChange`,`ngModel`],[`for`,`raw-ack`,`translate`,`tools.cmd.raw.ack`,1,`form-check-label`],[1,`raw-send`],[1,`form-control`,`font-monospace`,3,`ngModelChange`,`ngModel`,`placeholder`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`,`disabled`],[1,`form-control`,`font-monospace`,`narrow`,3,`ngModelChange`,`ngModel`,`placeholder`],[1,`log-row`],[1,`badge`,`rounded-pill`],[`translate`,`tools.cmd.log.empty`,1,`hint`,`px-3`,`pb-3`]],template:function(o,i){o&1&&(Qu(0,`app-admin-tabs`,1),KD(1,`

`),Pu(2,`div`,2),KD(3,`
  `),Pu(4,`nav`,3),iL(5,`translate`),KD(6,`
    `),Pu(7,`input`,4),iL(8,`translate`),iL(9,`translate`),xO(),iI(`ngModelChange`,function(x){return Fz(i.search,x)||(i.search=x),x}),Mv(),KD(10,`
    `),Pu(11,`div`,5),KD(12,`
      `),ID(13,xr,15,7,null,null,cr),Mv(),KD(15,`
  `),Mv(),KD(16,`

  `),Pu(17,`div`,6),KD(18,`
    `),CD(19,ur,6,0)(20,Fr,24,5),Pu(21,`section`,7),KD(22,`
      `),Pu(23,`div`,8),KD(24,`
        `),Qu(25,`h2`,9),KD(26,`
      `),Mv(),KD(27,`
      `),ID(28,Vr,18,13,null,null,mr,!1,Ar,3,0),Mv(),KD(31,`

    `),CD(32,Dr,3,0),Mv(),KD(33,`
`),Mv(),KD(34,`
`)),o&2&&(xC(4),Yu(`aria-label`,oL(5,7,`tools.cmd.devices`)),xC(3),nI(`ngModel`,i.search),xv(`placeholder`,oL(8,9,`tools.cmd.search`)),Yu(`aria-label`,oL(9,11,`tools.cmd.search`)),PO(),xC(6),TD(i.shown),xC(6),DD(i.device?20:19),xC(9),TD(i.sent),xC(4),DD(i.plugin&&!i.plugin.Zigpy?32:-1))},dependencies:[Wp,qp,yp,If,Mf,Lg,Hr$1,qo$1,gf,hf,yo$1,VJ,me,un,I1,qJ],styles:[`.command-layout[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1.25rem;align-items:flex-start}.device-list[_ngcontent-%COMP%]{flex:1 1 16rem;padding:.625rem}@media(width>=768px){.device-list[_ngcontent-%COMP%]{max-width:19rem}}.devices[_ngcontent-%COMP%]{max-height:70vh;overflow-y:auto}.device[_ngcontent-%COMP%]{display:block;width:100%;min-height:2.75rem;padding:.5rem .625rem;color:var(--%NS%bs-body-color);text-align:left;background:none;border:0;border-radius:var(--%NS%bs-border-radius)}.device[_ngcontent-%COMP%]   b[_ngcontent-%COMP%]{display:block;font-size:.8125rem;font-weight:600}.device[_ngcontent-%COMP%]:hover{background-color:var(--%NS%bs-tertiary-bg)}.device.active[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle)}.device.active[_ngcontent-%COMP%]   b[_ngcontent-%COMP%]{color:var(--%NS%bs-primary-text-emphasis)}.sub[_ngcontent-%COMP%]{display:block;font-size:.75rem;color:var(--%NS%bs-secondary-color)}.hint[_ngcontent-%COMP%]{font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.main[_ngcontent-%COMP%]{display:flex;flex:999 1 32rem;flex-direction:column;gap:1.25rem;min-width:0}.card-title[_ngcontent-%COMP%]{margin:0;font-size:1rem;font-weight:600}.device-head[_ngcontent-%COMP%]{padding:.875rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.device-head[_ngcontent-%COMP%]   h2[_ngcontent-%COMP%]{margin:0;font-size:1.125rem;font-weight:600}.row-cap[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 1.25rem;align-items:center;padding:.75rem 1rem;border-top:1px solid var(--%NS%bs-border-color-translucent)}.row-cap[_ngcontent-%COMP%]:first-of-type{border-top:0}.cap-label[_ngcontent-%COMP%]{flex:0 0 10rem;margin:0;font-size:.875rem;font-weight:600}.cap-label[_ngcontent-%COMP%]   .sub[_ngcontent-%COMP%]{font-weight:400}.cap-controls[_ngcontent-%COMP%]{display:flex;flex:1 1 18rem;flex-wrap:wrap;gap:.5rem .75rem;align-items:center;min-width:0}.cap-controls[_ngcontent-%COMP%]   .form-range[_ngcontent-%COMP%]{flex:1 1 10rem}.value[_ngcontent-%COMP%]{min-width:3rem;font-size:.875rem;font-variant-numeric:tabular-nums}.narrow[_ngcontent-%COMP%]{width:7rem}.narrow-select[_ngcontent-%COMP%]{width:auto;min-width:10rem}.section[_ngcontent-%COMP%]{border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.section[_ngcontent-%COMP%]   summary[_ngcontent-%COMP%]{padding:.75rem 1rem;font-size:.875rem;font-weight:600;cursor:pointer}.section[open][_ngcontent-%COMP%]   summary[_ngcontent-%COMP%]{padding-bottom:.25rem}.section-title[_ngcontent-%COMP%]{margin:0;padding:.75rem 1rem .25rem;font-size:.875rem;font-weight:600}.raw-grid[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem;padding:0 1rem .75rem}.raw-grid[_ngcontent-%COMP%] > div[_ngcontent-%COMP%]{flex:1 1 7rem}.raw-grid[_ngcontent-%COMP%]   .form-label[_ngcontent-%COMP%]{margin-bottom:.25rem;font-size:.75rem;font-weight:600}.raw-options[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 1.5rem;align-items:center;padding:0 1rem .75rem;font-size:.875rem}.raw-options[_ngcontent-%COMP%]   .form-check[_ngcontent-%COMP%]{margin:0}.raw-send[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;padding:0 1rem 1rem}.raw-send[_ngcontent-%COMP%]   .form-control[_ngcontent-%COMP%]{flex:1 1 16rem}.log-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.25rem .875rem;align-items:center;padding:.5rem 1rem;font-size:.8125rem;border-top:1px solid var(--%NS%bs-border-color-translucent)}`],changeDetection:1})}return n})();var Cn=`z4d.tools.command.collapsed`;function jr(){try{let n=JSON.parse(localStorage.getItem(Cn)??`{}`);return{commands:n?.commands===!0,identify:n?.identify===!0}}catch(n){return{commands:!1,identify:!1}}}var Wr=[`*`];var Ue=(()=>{class n{static ɵfac=function(o){return new(o||n)};static ɵcmp=$u({type:n,selectors:[[`app-firmware-warning`]],standalone:!1,ngContentSelectors:Wr,decls:14,vars:0,consts:[[`role`,`alert`,1,`alert`,`alert-danger`,`firmware-warning`,`d-flex`,`gap-3`],[`aria-hidden`,`true`,1,`fas`,`fa-exclamation-triangle`,`fa-2x`,`flex-shrink-0`],[1,`flex-grow-1`],[`translate`,`admin.firmware.warning.title`,1,`h5`,`alert-heading`,`fw-bold`,`mb-2`],[`translate`,`admin.firmware.warning.text`,1,`mb-2`]],template:function(o,i){o&1&&(rz(),Pu(0,`div`,0),KD(1,`
  `),Qu(2,`i`,1),KD(3,`
  `),Pu(4,`div`,2),KD(5,`
    `),Qu(6,`h2`,3),KD(7,`
    `),Qu(8,`p`,4),KD(9,`
    `),oz(10),KD(11,`
  `),Mv(),KD(12,`
`),Mv(),KD(13,`
`))},dependencies:[VJ],styles:[`.firmware-warning[_ngcontent-%COMP%]{border-width:2px;border-color:var(--%NS%bs-danger)}`],changeDetection:1})}return n})();var zr=n=>({file:n});var it=n=>({count:n});var Gr=(n,d)=>({active:n,queued:d});var hn=n=>({time:n});var $r=(n,d)=>d.IEEE;var qr=(n,d)=>d.FileName;var Je=(n,d)=>d.Nwkid;var Zr=(n,d)=>d.IEEE+d.EndTime;function Hr(n,d){if(n&1){let t=nz();KD(0,`
            `),Pu(1,`button`,18),tp(`click`,function(){let i=Wk(t).$implicit,s=RD();return $k(s.selectBrand(i))}),KD(2),Pu(3,`span`,19),KD(4),Mv(),KD(5,`
            `),Mv(),KD(6,`
          `)}if(n&2){let t=d.$implicit,o=RD();xC(),HD(`active`,t===o.selectedBrand),xC(),Fv(`
              `,t,`
              `),xC(2),Lv(o.firmwaresByBrand[t].length)}}function Ur(n,d){n&1&&(KD(0,`
            `),Qu(1,`div`,20),KD(2,`
          `))}function Jr(n,d){if(n&1&&(KD(0,`
          `),Pu(1,`span`,21),KD(2),Mv(),KD(3,`
        `)),n&2){let t=RD();xC(2),Fv(` (`,t.selectedBrand,`)`)}}function Qr(n,d){if(n&1){let t=nz();KD(0,`
              `),Pu(1,`button`,22),tp(`click`,function(){let i=Wk(t).$implicit,s=RD(2);return $k(s.selectFirmware(i))}),KD(2,`
                `),Pu(3,`div`,23),KD(4),Mv(),KD(5,`
                `),Pu(6,`div`,24),KD(7),iL(8,`translate`),iL(9,`uppercase`),iL(10,`translate`),iL(11,`uppercase`),Mv(),KD(12,`
                `),Pu(13,`div`,25),KD(14),Mv(),KD(15,`
              `),Mv(),KD(16,`
            `)}if(n&2){let t=d.$implicit,o=RD(2);xC(),HD(`active`,t===o.selectedFirmware),xC(3),Lv(t.FileName),xC(3),JD(`
                  `,oL(8,11,`admin.firmware.imagetype`),` 0x`,oL(9,13,t.ImageType),` \xB7
                  `,oL(10,15,`admin.firmware.version`),` 0x`,oL(11,17,t.Version),`
                `),xC(7),JD(`
                  App `,t.ApplicationRelease,`.`,t.ApplicationBuild,` \xB7 Stack
                  `,t.StackRelease,`.`,t.StackBuild,`
                `)}}function Yr(n,d){if(n&1&&(KD(0,`
          `),Pu(1,`div`,10),KD(2,`
            `),ID(3,Qr,17,19,null,null,qr),Mv(),KD(5,`
        `)),n&2){let t=RD();xC(3),TD(t.firmwaresByBrand[t.selectedBrand])}}function Kr(n,d){n&1&&(KD(0,`
          `),Qu(1,`p`,26),KD(2,`
        `))}function Xr(n,d){if(n&1&&(KD(0,`
          `),Pu(1,`span`,21),KD(2),iL(3,`uppercase`),iL(4,`uppercase`),Mv(),KD(5,`
        `)),n&2){let t=RD();xC(2),YD(`
            (0x`,oL(3,2,t.selectedFirmware.ManufCode),` / 0x`,oL(4,4,t.selectedFirmware.ImageType),`)`)}}function el(n,d){n&1&&(KD(0,`
          `),Qu(1,`p`,27),KD(2,`
        `))}function tl(n,d){n&1&&(KD(0,`
          `),Pu(1,`p`,28),Qu(2,`i`,29),Mv(),KD(3,`
        `))}function nl(n,d){if(n&1&&(KD(0,`
                      `),Pu(1,`span`,35),KD(2),Mv(),KD(3,`
                    `)),n&2){let t=RD().$implicit;xC(2),Fv(`0x`,t.currentVersion)}}function il(n,d){n&1&&(KD(0,`
                        `),Qu(1,`span`,36),KD(2,`
                      `))}function ol(n,d){n&1&&(KD(0,`
                        `),Qu(1,`span`,37),KD(2,`
                      `))}function al(n,d){n&1&&(KD(0,`
                        `),Qu(1,`span`,38),KD(2,`
                      `))}function rl(n,d){if(n&1&&(KD(0,`
                          `),Pu(1,`span`,40),KD(2),iL(3,`translate`),Mv(),KD(4,`
                        `)),n&2){let t=RD(2).$implicit;xC(2),Lv(aL(3,1,`admin.firmware.device.otherfile`,Zz(4,zr,t.request?.FileName)))}}function ll(n,d){if(n&1&&(KD(0,`
                        `),Pu(1,`span`,39),KD(2),iL(3,`translate`),Mv(),KD(4,`
                        `),CD(5,rl,5,6)),n&2){let t=RD().$implicit,o=RD(2);xC(2),Lv(oL(3,2,`admin.firmware.state.`+t.request?.State)),xC(3),DD(t.request?.FileName!==o.selectedFirmware.FileName?5:-1)}}function dl(n,d){n&1&&(KD(0,`
                        `),Qu(1,`span`,41),KD(2,`
                      `))}function sl(n,d){if(n&1){let t=nz();KD(0,`
              `),Pu(1,`label`,30),KD(2,`
                `),Pu(3,`input`,31),tp(`change`,function(){let i=Wk(t).$implicit,s=RD(2);return $k(s.toggle(i))}),Mv(),KD(4,`
                `),Pu(5,`span`,32),KD(6,`
                  `),Pu(7,`span`,33),KD(8),Pu(9,`span`,25),KD(10),Mv(),KD(11,`
                  `),Mv(),KD(12,`
                  `),Pu(13,`span`,34),KD(14,`
                    `),CD(15,nl,4,1),CD(16,il,3,0)(17,ol,3,0)(18,al,3,0)(19,ll,6,4)(20,dl,3,0),KD(21,`
                  `),Mv(),KD(22,`
                `),Mv(),KD(23,`
              `),Mv(),KD(24,`
            `)}if(n&2){let t,o=d.$implicit,i=RD(2);xC(),HD(`list-group-item-action`,i.selectable(o))(`text-muted`,!i.selectable(o)&&!i.selected.has(o.Nwkid)),xC(2),xv(`checked`,i.selected.has(o.Nwkid))(`disabled`,!i.selectable(o)&&!i.selected.has(o.Nwkid)),xC(5),Fv(`
                    `,o.DeviceName||o.Nwkid,`
                    `),xC(2),YD(``,o.Nwkid,`/`,o.Ep),xC(5),DD(o.currentVersion?15:-1),xC(),DD((t=o.status)===`update`?16:t===`uptodate`?17:t===`newer`?18:t===`busy`?19:20)}}function cl(n,d){n&1&&(KD(0,`
              `),Qu(1,`p`,42),KD(2,`
            `))}function ml(n,d){if(n&1&&(KD(0,`
                  `),Pu(1,`div`,45),KD(2),iL(3,`translate`),Mv(),KD(4,`
                `)),n&2){let t=d.$implicit;xC(2),eI(`
                    `,t.DeviceName||t.Nwkid,` `,t.Nwkid,`/`,t.Ep,` \xB7
                    `,oL(3,5,`admin.firmware.imagetype`),` `,t.imageTypes,`
                  `)}}function pl(n,d){if(n&1&&(KD(0,`
                `),ID(1,ml,5,7,null,null,Je)),n&2){let t=RD(3);xC(),TD(t.otherDevices)}}function _l(n,d){if(n&1){let t=nz();KD(0,`
              `),Pu(1,`button`,43),tp(`click`,function(){Wk(t);let i=RD(2);return $k(i.showOtherDevices=!i.showOtherDevices)}),KD(2,`
                `),Qu(3,`i`,44),KD(4),iL(5,`translate`),Mv(),KD(6,`
              `),CD(7,pl,3,0)}if(n&2){let t=RD(2);xC(3),xv(`ngClass`,t.showOtherDevices?`fa-caret-down`:`fa-caret-right`),xC(),Fv(`
                `,aL(5,3,`admin.firmware.device.other`,Zz(6,it,t.otherDevices.length)),`
              `),xC(3),DD(t.showOtherDevices?7:-1)}}function xl(n,d){if(n&1&&(KD(0,`
                  `),Pu(1,`div`,45),KD(2),Mv(),KD(3,`
                `)),n&2){let t=d.$implicit;xC(2),QD(`
                    `,t.DeviceName||t.Nwkid,` `,t.Nwkid,`/`,t.Ep,`
                  `)}}function ul(n,d){if(n&1&&(KD(0,`
                `),ID(1,xl,4,3,null,null,Je)),n&2){let t=RD(3);xC(),TD(t.excludedDevices)}}function gl(n,d){if(n&1){let t=nz();KD(0,`
              `),Pu(1,`button`,43),tp(`click`,function(){Wk(t);let i=RD(2);return $k(i.showExcludedDevices=!i.showExcludedDevices)}),KD(2,`
                `),Qu(3,`i`,44),KD(4),iL(5,`translate`),Mv(),KD(6,`
              `),CD(7,ul,3,0)}if(n&2){let t=RD(2);xC(3),xv(`ngClass`,t.showExcludedDevices?`fa-caret-down`:`fa-caret-right`),xC(),Fv(`
                `,aL(5,3,`admin.firmware.device.excluded`,Zz(6,it,t.excludedDevices.length)),`
              `),xC(3),DD(t.showExcludedDevices?7:-1)}}function fl(n,d){if(n&1&&(KD(0,`
          `),Pu(1,`div`,10),KD(2,`
            `),ID(3,sl,25,11,null,null,Je,!1,cl,3,0),CD(6,_l,8,8),CD(7,gl,8,8),Mv(),KD(8,`
        `)),n&2){let t=RD();xC(3),TD(t.devices),xC(3),DD(t.otherDevices.length?6:-1),xC(),DD(t.excludedDevices.length?7:-1)}}function Cl(n,d){if(n&1){let t=nz();KD(0,`
        `),Pu(1,`div`,46),KD(2,`
          `),Pu(3,`div`,47),KD(4,`
            `),Pu(5,`input`,48),tp(`change`,function(i){Wk(t);let s=RD();return $k(s.setForce(i.target.checked))}),Mv(),KD(6,`
            `),Qu(7,`label`,49),KD(8,`
          `),Mv(),KD(9,`
          `),Pu(10,`button`,50),tp(`click`,function(){Wk(t);let i=RD(),s=sz(93);return $k(i.open(s))}),KD(11),iL(12,`translate`),Mv(),KD(13,`
        `),Mv(),KD(14,`
      `)}if(n&2){let t=RD();xC(5),xv(`checked`,t.force),xC(5),xv(`disabled`,t.selected.size===0),xC(),Fv(`
            `,aL(12,3,`admin.firmware.button.update.selected`,Zz(6,it,t.selected.size)),`
          `)}}function vl(n,d){if(n&1&&(KD(0,`
          `),Pu(1,`span`,51),KD(2),iL(3,`translate`),Mv(),KD(4,`
        `)),n&2){let t=RD();xC(2),Lv(aL(3,1,`admin.firmware.transfers.summary`,Kz(4,Gr,t.activeCount,t.queuedCount)))}}function bl(n,d){if(n&1&&(KD(0,`
                  `),Pu(1,`span`,61),KD(2),iL(3,`date`),iL(4,`translate`),Mv(),KD(5,`
                `)),n&2){let t=RD().$implicit;xC(2),Lv(aL(4,4,`admin.firmware.transfers.since`,Zz(7,hn,aL(3,1,t.QueuedTime*1e3,`HH:mm`))))}}function hl(n,d){if(n&1&&(KD(0),iL(1,`number`),iL(2,`translate`)),n&2){let t=RD(3).$implicit,o=RD();YD(`
                      \xB7 `,aL(1,2,d,`1.0-0`),` B/s \xB7
                      `,aL(2,5,`admin.firmware.transfers.left`,Zz(8,hn,o.duration(o.timeLeft(t)))),`
                    `)}}function wl(n,d){if(n&1&&(KD(0,`
                  `),Pu(1,`div`,59),KD(2),CD(3,hl,3,10),Mv(),KD(4,`
                `)),n&2){let t,o=RD(2).$implicit,i=RD();xC(2),QD(`
                    `,i.percent(o),` % · `,i.kilobytes(o.Offset),` / `,i.kilobytes(o.Size),` KB
                    `),xC(),DD((t=o.State===`Transfer`&&i.speed(o))?3:-1,t)}}function Sl(n,d){if(n&1&&(KD(0,`
                  `),Pu(1,`div`,59),KD(2),Mv(),KD(3,`
                `)),n&2){let t=RD(2).$implicit,o=RD();xC(2),Fv(``,o.percent(t),` %`)}}function yl(n,d){if(n&1&&(KD(0,`
                `),Pu(1,`div`,62),KD(2,`
                  `),Qu(3,`div`,63),KD(4,`
                `),Mv(),KD(5,`
                `),CD(6,wl,5,4)(7,Sl,4,1)),n&2){let t=RD().$implicit,o=RD();xC(),Yu(`aria-valuenow`,o.percent(t)),xC(2),BD(`width`,o.percent(t),`%`),HD(`bg-danger`,t.State===`Stalled`),xC(3),DD(t.Size?6:7)}}function El(n,d){if(n&1){let t=nz();KD(0,`
            `),Pu(1,`div`,52),tp(`click`,function(){let i=Wk(t).$implicit,s=RD();return $k(s.showRequest(i))})(`keydown.enter`,function(){let i=Wk(t).$implicit,s=RD();return $k(s.showRequest(i))}),KD(2,`
              `),Pu(3,`div`,53),KD(4,`
                `),Pu(5,`span`,54),KD(6),Mv(),KD(7,`
                `),Pu(8,`span`,55),KD(9,`
                  `),Pu(10,`span`,25),KD(11),Mv(),KD(12,`
                  `),Pu(13,`button`,56),iL(14,`translate`),iL(15,`translate`),tp(`click`,function(i){let s=Wk(t).$implicit,x=RD(),y=sz(96);return i.stopPropagation(),$k(x.cancel(s,y))}),KD(16,`
                    `),Qu(17,`i`,57),KD(18,`
                  `),Mv(),KD(19,`
                `),Mv(),KD(20,`
              `),Mv(),KD(21,`
              `),Pu(22,`div`,58),KD(23),Mv(),KD(24,`
              `),Pu(25,`div`,59),KD(26,`
                `),Pu(27,`span`,60),KD(28),iL(29,`translate`),Mv(),KD(30,`
                `),CD(31,bl,6,9),Mv(),KD(32,`
              `),CD(33,yl,8,6),Mv(),KD(34,`
          `)}if(n&2){let t=d.$implicit,o=RD();xC(),HD(`list-group-item-primary`,o.isSelectedFirmware(t)),xC(5),Lv(t.Name),xC(5),Lv(t.NwkId),xC(2),xv(`title`,oL(14,11,`admin.firmware.cancel.button`)),Yu(`aria-label`,oL(15,13,`admin.firmware.cancel.button`)),xC(10),Lv(t.FileName),xC(4),xv(`ngClass`,o.stateClass(t)),xC(),Lv(oL(29,15,`admin.firmware.state.`+t.State)),xC(3),DD(t.State===`Queued`||t.State===`Waiting`||t.State===`Stalled`?31:-1),xC(2),DD(t.State===`Transfer`||t.State===`Stalled`?33:-1)}}function Tl(n,d){if(n&1&&(KD(0,`
            `),Pu(1,`div`,64),KD(2),Mv(),KD(3,`
          `)),n&2){let t=RD();xC(2),YD(``,t.legacyDevice,` `,t.legacyProgress)}}function Pl(n,d){n&1&&(KD(0,`
            `),Qu(1,`p`,65),KD(2,`
          `))}function Il(n,d){if(n&1&&(KD(0,`
              `),Pu(1,`div`,64),KD(2,`
                `),Pu(3,`div`,67),KD(4,`
                  `),Pu(5,`span`,54),KD(6),Mv(),KD(7,`
                  `),Pu(8,`span`,68),KD(9),Mv(),KD(10,`
                `),Mv(),KD(11,`
                `),Pu(12,`div`,69),KD(13),iL(14,`date`),Mv(),KD(15,`
              `),Mv(),KD(16,`
            `)),n&2){let t=d.$implicit,o=RD(2);xC(),HD(`list-group-item-primary`,o.isSelectedFirmware(t)),xC(5),Lv(t.Name),xC(2),xv(`ngClass`,o.outcomeClass(t)),xC(),Lv(o.outcome(t)),xC(4),YD(`
                  `,t.EndTime===void 0?null:aL(14,7,t.EndTime*1e3,`dd/MM HH:mm`),` \xB7
                  `,t.FileName,`
                `)}}function kl(n,d){if(n&1&&(KD(0,`
          `),Qu(1,`div`,66),KD(2,`
          `),Pu(3,`div`,10),KD(4,`
            `),ID(5,Il,17,10,null,null,Zr),Mv(),KD(7,`
        `)),n&2){let t=RD();xC(5),TD(t.finished)}}function Ml(n,d){n&1&&(KD(0,`
        `),Qu(1,`div`,79),KD(2,`
      `))}function Ol(n,d){if(n&1&&(KD(0,`
          `),Pu(1,`li`),KD(2),Mv(),KD(3,`
        `)),n&2){let t=d.$implicit;xC(2),YD(``,t.DeviceName||t.Nwkid,` - Nwkid : `,t.Nwkid)}}function Nl(n,d){if(n&1){let t=nz();KD(0,`
    `),Pu(1,`div`,70),KD(2,`
      `),Qu(3,`h4`,71),KD(4,`
      `),Pu(5,`button`,72),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`Cross click`))}),Mv(),KD(6,`
    `),Mv(),KD(7,`
    `),Pu(8,`div`,73),KD(9,`
      `),Pu(10,`div`),KD(11),iL(12,`translate`),Mv(),KD(13,`
      `),Pu(14,`div`,74),KD(15),iL(16,`translate`),Mv(),KD(17,`
      `),CD(18,Ml,3,0),Pu(19,`div`,74),KD(20),iL(21,`translate`),Mv(),KD(22,`
      `),Pu(23,`ul`,75),KD(24,`
        `),ID(25,Ol,4,2,null,null,Je),Mv(),KD(27,`
    `),Mv(),KD(28,`
    `),Pu(29,`div`,76),KD(30,`
      `),Pu(31,`button`,77),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.close(`ok`))}),Mv(),KD(32,`
      `),Pu(33,`button`,78),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`cancel`))}),Mv(),KD(34,`
    `),Mv(),KD(35,`
  `)}if(n&2){let t=RD();xC(11),YD(``,oL(12,6,`admin.firmware.alert.brand`),` `,t.selectedBrand),xC(4),YD(``,oL(16,8,`admin.firmware.alert.filename`),` `,t.selectedFirmware?.FileName),xC(3),DD(t.force?18:-1),xC(2),Lv(oL(21,10,`admin.firmware.alert.list.devices`)),xC(5),TD(t.devicesModal)}}function Bl(n,d){n&1&&(KD(0,`
        `),Qu(1,`div`,84),KD(2,`
      `))}function Fl(n,d){if(n&1){let t=nz();KD(0,`
    `),Pu(1,`div`,70),KD(2,`
      `),Qu(3,`h4`,80),KD(4,`
      `),Pu(5,`button`,72),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`Cross click`))}),Mv(),KD(6,`
    `),Mv(),KD(7,`
    `),Pu(8,`div`,73),KD(9,`
      `),Pu(10,`div`),KD(11),Mv(),KD(12,`
      `),Pu(13,`div`,74),KD(14),iL(15,`translate`),Mv(),KD(16,`
      `),CD(17,Bl,3,0),Qu(18,`div`,81),KD(19,`
    `),Mv(),KD(20,`
    `),Pu(21,`div`,76),KD(22,`
      `),Pu(23,`button`,82),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.close(`ok`))}),Mv(),KD(24,`
      `),Pu(25,`button`,83),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`cancel`))}),Mv(),KD(26,`
    `),Mv(),KD(27,`
  `)}if(n&2){let t=RD();xC(11),YD(``,t.requestToCancel?.Name,` - Nwkid : `,t.requestToCancel?.NwkId),xC(3),YD(``,oL(15,5,`admin.firmware.alert.filename`),` `,t.requestToCancel?.FileName),xC(3),DD(t.requestToCancel?.State===`Transfer`?17:-1)}}var Vl=5e3;var bn=3e4;var Al=[`Success`,`Failed`,`Aborted`,`More`,`Timeout`,`Dropped`,`Not needed`,`Cancelled`];var wn=(()=>{class n extends p{apiService;translate;toastr;modalService;firmwaresByBrand={};brands=[];selectedBrand=``;selectedFirmware=null;devices=null;otherDevices=[];showOtherDevices=!1;excludedDevices=[];showExcludedDevices=!1;selected=/* @__PURE__ */ new Set;force=!1;requests=[];finished=[];legacyDevice=``;legacyProgress=``;clockOffset=0;devicesModal=[];requestToCancel=null;constructor(t,o,i,s){super(),this.apiService=t,this.translate=o,this.toastr=i,this.modalService=s}ngOnInit(){this.subs.sink=this.apiService.getOtaFirmware().subscribe(t=>{this.firmwaresByBrand=t[0]??{},this.brands=Object.keys(this.firmwaresByBrand).sort((o,i)=>o.localeCompare(i))}),this.subs.sink=Ti$1(()=>this.apiService.getPluginhealth()).pipe(nn$1(t=>this.setTransfers(t)),H0({delay:()=>hn$1(this.busy?Vl:bn)}),Cd({delay:bn})).subscribe()}get busy(){return this.requests.length>0||!!this.legacyDevice}get activeCount(){return this.requests.filter(t=>t.Status===`Active`).length}get queuedCount(){return this.requests.length-this.activeCount}get selectedDevices(){return(this.devices??[]).filter(t=>this.selected.has(t.Nwkid))}selectBrand(t){t!==this.selectedBrand&&(this.selectedBrand=t,this.selectedFirmware=null,this.clearDevices())}selectFirmware(t){t!==this.selectedFirmware&&(this.selectedFirmware=t,this.clearDevices(),this.subs.sink=this.apiService.getDeviceByOtaFirmware(t.ManufCode).subscribe(o=>{if(t!==this.selectedFirmware)return;let i=x=>x.ExcludedFiles?.includes(t.FileName);this.excludedDevices=(o??[]).filter(i);let s=(o??[]).filter(x=>!i(x)).map(x=>this.withStatus(x,t));this.devices=s.filter(x=>x.status!==`other`),this.otherDevices=s.filter(x=>x.status===`other`)}))}showRequest(t){for(let o of this.brands){let i=this.firmwaresByBrand[o].find(s=>s.FileName===t.FileName);if(i){this.selectBrand(o),this.selectFirmware(i);return}}}selectable(t){switch(t.status){case`update`:case`unknown`:return!0;case`uptodate`:case`newer`:return this.force;default:return!1}}toggle(t){this.selected.has(t.Nwkid)?this.selected.delete(t.Nwkid):this.selectable(t)&&this.selected.add(t.Nwkid)}setForce(t){this.force=t,this.selectedDevices.filter(o=>!this.selectable(o)).forEach(o=>this.selected.delete(o.Nwkid))}open(t){this.devicesModal=this.selectedDevices,this.modalService.open(t,{ariaLabelledBy:`modal-basic-title`}).result.then(()=>this.updateFirmware(),()=>{})}updateFirmware(){let t=this.selectedFirmware;if(!t)return;let o=this.devicesModal.map(i=>({Brand:this.selectedBrand,Ep:i.Ep,FileName:t.FileName,NwkId:i.Nwkid,ForceUpdate:this.force}));this.apiService.putOtaFirmware(o).subscribe(i=>{this.reportResults(i),this.selected.clear(),this.subs.sink=this.apiService.getPluginhealth().subscribe(s=>this.setTransfers(s))})}cancel(t,o){this.requestToCancel=t,this.modalService.open(o,{ariaLabelledBy:`modal-cancel-title`}).result.then(()=>this.cancelFirmware(t),()=>{})}isSelectedFirmware(t){return!!this.selectedFirmware&&t.FileName===this.selectedFirmware.FileName}percent(t){if(t.Size!==void 0&&t.Size>0&&t.Offset!==void 0)return Math.min(100,Math.round(t.Offset/t.Size*100));let o=parseInt(t.Progress,10);return isNaN(o)?0:o}speed(t){if(!t.StartTime||t.Offset===void 0)return null;let o=this.pluginNow()-t.StartTime,i=t.Offset-(t.StartOffset??0);return o>0&&i>0?i/o:null}timeLeft(t){let o=this.speed(t);return o&&t.Size!==void 0&&t.Offset!==void 0?(t.Size-t.Offset)/o:null}kilobytes(t){return((t??0)/1024).toFixed(1)}duration(t){if(t===null)return``;let o=Math.max(1,Math.round(t/60));return o<60?`${o} min`:`${Math.floor(o/60)} h ${o%60} min`}outcome(t){return Al.includes(t.Progress)?this.translate.instant(`admin.firmware.outcome.`+t.Progress):t.Progress}outcomeClass(t){switch(t.Progress){case`Success`:return`text-bg-success`;case`Not needed`:case`Cancelled`:return`text-bg-secondary`;default:return`text-bg-danger`}}stateClass(t){switch(t.State){case`Transfer`:return`text-bg-primary`;case`Notifying`:return`text-bg-info`;case`Waiting`:return`text-bg-warning`;case`Stalled`:return`text-bg-danger`;default:return`text-bg-secondary`}}pluginNow(){return Date.now()/1e3+this.clockOffset}clearDevices(){this.devices=null,this.otherDevices=[],this.showOtherDevices=!1,this.excludedDevices=[],this.showExcludedDevices=!1,this.selected.clear()}setTransfers(t){this.requests=t?.OTAupdateRequests??[],this.finished=t?.OTAupdateFinished??[];let o=t&&!(`OTAupdateRequests`in t);this.legacyDevice=o?t.OTAupdateDevice:null,this.legacyProgress=o?t.OTAupdateProgress:null,t?.OTAupdateTime&&(this.clockOffset=t.OTAupdateTime-Date.now()/1e3);let i=this.selectedFirmware;this.devices&&i&&(this.devices=this.devices.map(s=>this.withStatus(s,i)),this.devices.filter(s=>!this.selectable(s)).forEach(s=>this.selected.delete(s.Nwkid)))}withStatus(t,o){let i=this.queriedImages(t),s=i.map(Se=>`0x`+Se.ImageType).join(`, `),x$1=i.find(Se=>this.isImageOf(Se,o));if(i.length&&!x$1)return x(w({},t),{status:`other`,imageTypes:s});let y=x$1?.CurrentFileVersion,R=this.requests.find(Se=>Se.NwkId===t.Nwkid);if(R)return x(w({},t),{status:`busy`,request:R,currentVersion:y,imageTypes:s});if(!y)return x(w({},t),{status:`unknown`,imageTypes:s});let G=parseInt(y,16),re=parseInt(o.Version,16),Tn=G<re?`update`:G===re?`uptodate`:`newer`;return x(w({},t),{status:Tn,currentVersion:y,imageTypes:s})}queriedImages(t){return t.Images?.length?t.Images:t.ImageType?[{ImageType:t.ImageType,ManufCode:``,CurrentFileVersion:t.CurrentFileVersion}]:[]}isImageOf(t,o){return parseInt(t.ImageType,16)!==parseInt(o.ImageType,16)?!1:!t.ManufCode||parseInt(t.ManufCode,16)===parseInt(o.ManufCode,16)}cancelFirmware(t){this.apiService.deleteOtaFirmware(t.NwkId).subscribe(o=>{(o?.Results??[]).forEach(i=>{let s=t.Name||i.NwkId;i.Status===`Cancelled`?this.toastr.success(this.translate.instant(`admin.firmware.result.cancelled`,{name:s})):this.toastr.warning(i.Reason,this.translate.instant(`admin.firmware.result.notcancelled`,{name:s}))}),this.subs.sink=this.apiService.getPluginhealth().subscribe(i=>this.setTransfers(i))})}reportResults(t){if(!t?.Results){this.toastr.success(this.translate.instant(`admin.firmware.notify`));return}t.Results.forEach(o=>{let s=this.devicesModal.find(x=>x.Nwkid===o.NwkId)?.DeviceName||o.NwkId;o.Status===`Queued`?this.toastr.success(this.translate.instant(`admin.firmware.result.queued`,{name:s})):this.toastr.warning(o.Reason,this.translate.instant(`admin.firmware.result.rejected`,{name:s}))})}static ɵfac=function(o){return new(o||n)(He(Yee),He(eo$1),He(ax),He(K0))};static ɵcmp=$u({type:n,selectors:[[`app-firmware`]],standalone:!1,features:[yD],decls:99,vars:17,consts:[[`content`,``],[`cancelContent`,``],[`active`,`firmware`],[`routerLink`,`/admin/firmware/updates`,`translate`,`admin.firmware.updates.link`],[1,`row`,`g-3`],[1,`col-12`,`col-md-6`,`col-xl-2`],[1,`card`,`h-100`,`firmware-column`],[`translate`,`admin.firmware.column.brands`,1,`card-header`,`fw-bold`],[1,`card-body`,`p-0`],[1,`card-text`,`small`,`px-3`,`pt-2`,3,`innerHTML`],[1,`list-group`,`list-group-flush`],[1,`col-12`,`col-md-6`,`col-xl-3`],[1,`card-header`,`fw-bold`],[`translate`,`admin.firmware.column.firmware`],[1,`col-12`,`col-md-6`,`col-xl-4`],[`translate`,`admin.firmware.column.devices`],[1,`card-header`,`fw-bold`,`d-flex`,`justify-content-between`,`align-items-center`],[`translate`,`admin.firmware.column.transfers`],[`type`,`button`,1,`list-group-item`,`list-group-item-action`,`d-flex`,`justify-content-between`,`align-items-center`,3,`click`],[1,`badge`,`rounded-pill`,`text-bg-light`],[`translate`,`admin.firmware.nofirmware`,1,`list-group-item`,`text-muted`],[1,`fw-normal`],[`type`,`button`,1,`list-group-item`,`list-group-item-action`,3,`click`],[1,`text-break`,`small`,`fw-semibold`],[1,`small`],[1,`small`,`opacity-75`],[`translate`,`admin.firmware.select.brand`,1,`text-muted`,`p-3`,`mb-0`],[`translate`,`admin.firmware.select.firmware`,1,`text-muted`,`p-3`,`mb-0`],[1,`text-muted`,`p-3`,`mb-0`],[1,`fa`,`fa-spinner`,`fa-spin`],[1,`list-group-item`,`d-flex`,`gap-2`,`align-items-start`],[`type`,`checkbox`,1,`form-check-input`,`flex-shrink-0`,`mt-1`,3,`change`,`checked`,`disabled`],[1,`flex-grow-1`],[1,`d-block`],[1,`d-block`,`small`],[1,`me-1`],[`translate`,`admin.firmware.device.update`,1,`badge`,`text-bg-success`],[`translate`,`admin.firmware.device.uptodate`,1,`badge`,`text-bg-secondary`],[`translate`,`admin.firmware.device.newer`,1,`badge`,`text-bg-warning`],[1,`badge`,`text-bg-primary`],[1,`ms-1`,`text-break`],[`translate`,`admin.firmware.device.unknown`,1,`badge`,`text-bg-light`,`border`],[`translate`,`admin.firmware.nodevice`,1,`text-muted`,`p-3`,`mb-0`],[`type`,`button`,1,`list-group-item`,`list-group-item-action`,`small`,`text-muted`,3,`click`],[1,`fa`,`me-1`,3,`ngClass`],[1,`list-group-item`,`small`,`text-muted`],[1,`card-footer`,`d-flex`,`justify-content-between`,`align-items-center`,`text-body`],[1,`form-check`,`mb-0`],[`type`,`checkbox`,`id`,`force`,1,`form-check-input`,3,`change`,`checked`],[`for`,`force`,`translate`,`admin.firmware.force`,1,`form-check-label`],[1,`btn`,`btn-primary`,3,`click`,`disabled`],[1,`fw-normal`,`small`],[`role`,`button`,`tabindex`,`0`,1,`list-group-item`,`list-group-item-action`,3,`click`,`keydown.enter`],[1,`d-flex`,`justify-content-between`,`align-items-start`],[1,`text-truncate`],[1,`d-flex`,`align-items-center`,`ms-2`],[`type`,`button`,1,`btn`,`btn-sm`,`btn-link`,`text-danger`,`p-0`,`ms-2`,3,`click`,`title`],[1,`fa`,`fa-xmark`],[1,`small`,`text-truncate`,`opacity-75`],[1,`small`,`mt-1`],[1,`badge`,3,`ngClass`],[1,`ms-1`],[`role`,`progressbar`,`aria-valuemin`,`0`,`aria-valuemax`,`100`,1,`progress`,`mt-1`],[1,`progress-bar`],[1,`list-group-item`,`small`],[`translate`,`admin.firmware.transfers.empty`,1,`text-muted`,`p-3`,`mb-0`],[`translate`,`admin.firmware.transfers.finished`,1,`small`,`fw-bold`,`px-3`,`pt-3`,`pb-1`],[1,`d-flex`,`justify-content-between`],[1,`badge`,`ms-2`,3,`ngClass`],[1,`text-truncate`,`opacity-75`],[1,`modal-header`],[`id`,`modal-basic-title`,`translate`,`admin.firmware.confirm.title`,1,`modal-title`],[`type`,`button`,`aria-label`,`Close`,1,`btn-close`,3,`click`],[1,`modal-body`],[1,`mt-2`],[1,`mb-0`],[1,`modal-footer`],[`type`,`button`,`translate`,`admin.firmware.alert.ok`,1,`btn`,`btn-primary`,3,`click`],[`type`,`button`,`translate`,`admin.firmware.alert.cancel`,1,`btn`,`btn-outline-dark`,3,`click`],[`translate`,`admin.firmware.force`,1,`mt-2`,`text-warning`],[`id`,`modal-cancel-title`,`translate`,`admin.firmware.cancel.title`,1,`modal-title`],[`translate`,`admin.firmware.cancel.again`,1,`mt-2`,`small`,`text-muted`],[`type`,`button`,`translate`,`admin.firmware.cancel.ok`,1,`btn`,`btn-danger`,3,`click`],[`type`,`button`,`translate`,`admin.firmware.cancel.keep`,1,`btn`,`btn-outline-dark`,3,`click`],[`translate`,`admin.firmware.cancel.transfer`,1,`mt-2`]],template:function(o,i){o&1&&(Qu(0,`app-admin-tabs`,2),KD(1,`

`),Pu(2,`app-firmware-warning`),KD(3,`
  `),Qu(4,`a`,3),KD(5,`
`),Mv(),KD(6,`

`),Pu(7,`div`,4),KD(8,`
  `),KD(9,`
  `),Pu(10,`div`,5),KD(11,`
    `),Pu(12,`div`,6),KD(13,`
      `),Qu(14,`div`,7),KD(15,`
      `),Pu(16,`div`,8),KD(17,`
        `),Qu(18,`p`,9),iL(19,`translate`),KD(20,`
        `),Pu(21,`div`,10),KD(22,`
          `),ID(23,Hr,7,4,null,null,X_,!1,Ur,3,0),Mv(),KD(26,`
      `),Mv(),KD(27,`
    `),Mv(),KD(28,`
  `),Mv(),KD(29,`

  `),KD(30,`
  `),Pu(31,`div`,11),KD(32,`
    `),Pu(33,`div`,6),KD(34,`
      `),Pu(35,`div`,12),KD(36,`
        `),Qu(37,`span`,13),KD(38,`
        `),CD(39,Jr,4,1),Mv(),KD(40,`
      `),Pu(41,`div`,8),KD(42,`
        `),CD(43,Yr,6,0)(44,Kr,3,0),Mv(),KD(45,`
    `),Mv(),KD(46,`
  `),Mv(),KD(47,`

  `),KD(48,`
  `),Pu(49,`div`,14),KD(50,`
    `),Pu(51,`div`,6),KD(52,`
      `),Pu(53,`div`,12),KD(54,`
        `),Qu(55,`span`,15),KD(56,`
        `),CD(57,Xr,6,6),Mv(),KD(58,`
      `),Pu(59,`div`,8),KD(60,`
        `),CD(61,el,3,0)(62,tl,4,0)(63,fl,9,3),Mv(),KD(64,`
      `),CD(65,Cl,15,8),Mv(),KD(66,`
  `),Mv(),KD(67,`

  `),KD(68,`
  `),Pu(69,`div`,11),KD(70,`
    `),Pu(71,`div`,6),KD(72,`
      `),Pu(73,`div`,16),KD(74,`
        `),Qu(75,`span`,17),KD(76,`
        `),CD(77,vl,5,7),Mv(),KD(78,`
      `),Pu(79,`div`,8),KD(80,`
        `),Pu(81,`div`,10),KD(82,`
          `),ID(83,El,35,17,null,null,$r),CD(85,Tl,4,2),CD(86,Pl,3,0),Mv(),KD(87,`
        `),CD(88,kl,8,0),Mv(),KD(89,`
    `),Mv(),KD(90,`
  `),Mv(),KD(91,`

  `),kD(92,Nl,36,12,`ng-template`,null,0,sL),KD(94,`

  `),kD(95,Fl,28,7,`ng-template`,null,1,sL),KD(97,`
`),Mv(),KD(98,`
`)),o&2&&(xC(18),xv(`innerHTML`,oL(19,15,`admin.firmware.subtitle`),BR),xC(5),TD(i.brands),xC(16),DD(i.selectedBrand?39:-1),xC(4),DD(i.selectedBrand?43:44),xC(14),DD(i.selectedFirmware?57:-1),xC(4),DD(i.selectedFirmware?i.devices?63:62:61),xC(4),DD(i.selectedFirmware?65:-1),xC(4),HD(`order-first`,i.busy)(`order-md-0`,i.busy),xC(8),DD(i.requests.length?77:-1),xC(6),TD(i.requests),xC(2),DD(i.legacyDevice?85:-1),xC(),DD(!i.requests.length&&!i.legacyDevice?86:-1),xC(2),DD(i.finished.length?88:-1))},dependencies:[wh,f1,VJ,me,Ue,E1,T1,I1,qJ],styles:[`@media(width>=768px){.firmware-column[_ngcontent-%COMP%]{max-height:calc(100vh - 10rem)}.firmware-column[_ngcontent-%COMP%]   .card-body[_ngcontent-%COMP%]{min-height:0;overflow-y:auto}}`],changeDetection:1})}return n})();var Dl=(n,d)=>d.nwkid+d.type;function Rl(n,d){n&1&&(KD(0,`
      `),Pu(1,`p`,11),Qu(2,`i`,12),Mv(),KD(3,`
    `))}function Ll(n,d){n&1&&(KD(0,`
      `),Qu(1,`p`,13),KD(2,`
    `))}function jl(n,d){if(n&1&&(KD(0,`
                      `),Pu(1,`a`,30),Qu(2,`i`,31),KD(3),iL(4,`translate`),Mv(),KD(5,`
                    `)),n&2){let t=RD(2).$implicit;xC(),xv(`href`,t.url,YE)(`title`,t.url),xC(2),Lv(oL(4,3,`admin.firmware.updates.download`))}}function Wl(n,d){n&1&&(KD(0,`
                      `),Pu(1,`button`,32),iL(2,`translate`),KD(3,`
                        `),Qu(4,`i`,31),KD(5),iL(6,`translate`),Mv(),KD(7,`
                    `)),n&2&&(xC(),xv(`title`,oL(2,2,`admin.firmware.updates.accept.first`)),xC(4),Fv(``,oL(6,4,`admin.firmware.updates.download`),`
                      `))}function zl(n,d){if(n&1&&(KD(0,`
                    `),CD(1,jl,6,5)(2,Wl,8,6),Pu(3,`div`,29),KD(4),Mv(),KD(5,`
                  `)),n&2){let t=RD().$implicit,o=RD(2);xC(),DD(o.accepted?1:2),xC(3),Lv(t.file)}}function Gl(n,d){n&1&&(KD(0,`
                    `),Qu(1,`span`,33),KD(2,`
                  `))}function $l(n,d){if(n&1&&(KD(0,`
              `),Pu(1,`tr`),KD(2,`
                `),Pu(3,`td`),KD(4,`
                  `),Pu(5,`div`,22),KD(6),Mv(),KD(7,`
                  `),Pu(8,`div`,23),KD(9,`
                    `),Pu(10,`span`,24),KD(11),Mv(),KD(12),Mv(),KD(13,`
                `),Mv(),KD(14,`
                `),Pu(15,`td`,25),KD(16),Mv(),KD(17,`
                `),Pu(18,`td`,26),KD(19),Mv(),KD(20,`
                `),Pu(21,`td`,27),KD(22),Mv(),KD(23,`
                `),Pu(24,`td`,28),KD(25),Mv(),KD(26,`
                `),Pu(27,`td`),KD(28,`
                  `),CD(29,zl,6,2)(30,Gl,3,0),Mv(),KD(31,`
              `),Mv(),KD(32,`
            `)),n&2){let t=d.$implicit;xC(6),Lv(t.name),xC(5),Fv(``,t.manufacturer,` · `),xC(),YD(``,t.model,` · `,t.nwkid,`
                  `),xC(4),Lv(t.manufacturer),xC(3),Lv(t.type),xC(3),Lv(t.installed),xC(3),Lv(t.newest),xC(4),DD(t.url?29:30)}}function ql(n,d){if(n&1&&(KD(0,`
      `),Pu(1,`div`,14),KD(2,`
        `),Pu(3,`table`,15),KD(4,`
          `),Pu(5,`thead`),KD(6,`
            `),Pu(7,`tr`),KD(8,`
              `),Qu(9,`th`,16),KD(10,`
              `),Qu(11,`th`,17),KD(12,`
              `),Qu(13,`th`,18),KD(14,`
              `),Qu(15,`th`,19),KD(16,`
              `),Qu(17,`th`,20),KD(18,`
              `),Qu(19,`th`,21),KD(20,`
            `),Mv(),KD(21,`
          `),Mv(),KD(22,`
          `),Pu(23,`tbody`),KD(24,`
            `),ID(25,$l,33,9,null,null,Dl),Mv(),KD(27,`
        `),Mv(),KD(28,`
      `),Mv(),KD(29,`
    `)),n&2){let t=RD();xC(25),TD(t.rows)}}function Sn(n){return/^\d+$/.test(n??``)?`0x`+Number(n).toString(16).toUpperCase().padStart(8,`0`):n||`—`}function Zl(n){let d=typeof n==`number`?n:/^\d+$/.test(String(n))?Number(n):NaN;return Number.isNaN(d)?String(n):`0x`+d.toString(16).toUpperCase().padStart(4,`0`)}var yn=(()=>{class n extends p{apiService;rows=[];loading=!0;accepted=!1;constructor(t){super(),this.apiService=t}ngOnInit(){this.subs.sink=this.apiService.getOtaFirmwareAvailable().subscribe({next:t=>{this.rows=o$1(t).map(o=>this.row(o)).sort((o,i)=>o.manufacturer.localeCompare(i.manufacturer)||o.name.localeCompare(i.name)),this.loading=!1},error:()=>this.loading=!1})}row(t){let o=p$1(t.url)?t.url:void 0;return{name:t.zdevicename||t.nwkid,nwkid:t.nwkid,model:t.model&&t.model!==`Unknown`?t.model:`—`,manufacturer:t.manufacturername&&t.manufacturername!==`Unknown`?t.manufacturername:`—`,type:Zl(t.fwtype),installed:Sn(t.currentversion),newest:Sn(t.newestversion),url:o,file:o?decodeURIComponent(o.split(`?`)[0].split(`/`).pop()||``):void 0}}static ɵfac=function(o){return new(o||n)(He(Yee))};static ɵcmp=$u({type:n,selectors:[[`app-firmware-updates`]],standalone:!1,features:[yD],decls:33,vars:5,consts:[[`active`,`firmware`],[`translate`,`admin.firmware.updates`,1,`h4`,`mb-1`],[`translate`,`admin.firmware.updates.subtitle`,1,`text-muted`,`mb-3`],[1,`form-check`],[`type`,`checkbox`,`id`,`firmware-accept`,1,`form-check-input`,3,`ngModelChange`,`ngModel`],[`for`,`firmware-accept`,`translate`,`admin.firmware.warning.accept`,1,`form-check-label`,`fw-bold`],[1,`card`,`mb-3`],[`translate`,`admin.firmware.updates.howto.title`,1,`card-header`,`fw-bold`],[1,`card-body`,`small`,3,`innerHTML`],[1,`card`],[1,`card-body`,`p-0`],[1,`text-muted`,`p-3`,`mb-0`],[`aria-hidden`,`true`,1,`fas`,`fa-spinner`,`fa-spin`,`me-2`],[`translate`,`admin.firmware.updates.none`,1,`text-muted`,`p-3`,`mb-0`],[1,`table-responsive`],[1,`table`,`table-sm`,`table-hover`,`align-middle`,`mb-0`],[`scope`,`col`,`translate`,`admin.firmware.updates.col.device`],[`scope`,`col`,`translate`,`admin.firmware.updates.col.manufacturer`,1,`d-none`,`d-lg-table-cell`],[`scope`,`col`,`translate`,`admin.firmware.updates.col.type`,1,`d-none`,`d-md-table-cell`],[`scope`,`col`,`translate`,`admin.firmware.updates.col.installed`,1,`d-none`,`d-sm-table-cell`],[`scope`,`col`,`translate`,`admin.firmware.updates.col.newest`],[`scope`,`col`,`translate`,`admin.firmware.updates.col.download`],[1,`fw-semibold`],[1,`small`,`text-muted`],[1,`d-lg-none`],[1,`d-none`,`d-lg-table-cell`],[1,`font-monospace`,`d-none`,`d-md-table-cell`],[1,`font-monospace`,`d-none`,`d-sm-table-cell`],[1,`font-monospace`,`fw-semibold`],[1,`small`,`text-muted`,`text-break`,`file-name`],[`target`,`_blank`,`rel`,`noopener noreferrer`,1,`btn`,`btn-sm`,`btn-outline-primary`,3,`href`,`title`],[`aria-hidden`,`true`,1,`fas`,`fa-download`,`me-1`],[`type`,`button`,`disabled`,``,1,`btn`,`btn-sm`,`btn-outline-secondary`,3,`title`],[`translate`,`admin.firmware.updates.nourl`,1,`text-muted`,`small`]],template:function(o,i){o&1&&(Qu(0,`app-admin-tabs`,0),KD(1,`

`),Qu(2,`h1`,1),KD(3,`
`),Qu(4,`p`,2),KD(5,`

`),Pu(6,`app-firmware-warning`),KD(7,`
  `),Pu(8,`div`,3),KD(9,`
    `),Pu(10,`input`,4),xO(),iI(`ngModelChange`,function(x){return Fz(i.accepted,x)||(i.accepted=x),x}),Mv(),KD(11,`
    `),Qu(12,`label`,5),KD(13,`
  `),Mv(),KD(14,`
`),Mv(),KD(15,`

`),Pu(16,`div`,6),KD(17,`
  `),Qu(18,`div`,7),KD(19,`
  `),Qu(20,`div`,8),iL(21,`translate`),KD(22,`
`),Mv(),KD(23,`

`),Pu(24,`div`,9),KD(25,`
  `),Pu(26,`div`,10),KD(27,`
    `),CD(28,Rl,4,0)(29,Ll,3,0)(30,ql,30,0),Mv(),KD(31,`
`),Mv(),KD(32,`
`)),o&2&&(xC(10),nI(`ngModel`,i.accepted),PO(),xC(10),xv(`innerHTML`,oL(21,3,`admin.firmware.updates.howto`),BR),xC(8),DD(i.loading?28:i.rows.length?30:29))},dependencies:[Lg,qo$1,yo$1,VJ,me,Ue,qJ],styles:[`.file-name[_ngcontent-%COMP%]{max-width:22rem}`],changeDetection:1})}return n})();var Hl=[{path:``,component:rn,data:{title:`admin`}},{path:`firmware`,component:wn,data:{title:`admin.firmware`}},{path:`command`,component:fn,data:{title:`tools.command`}},{path:`binding`,component:xn,data:{title:`tools.tabs.bindrep`}},{path:`firmware/updates`,component:yn,data:{title:`admin.firmware.updates`}}];var En=(()=>{class n{static ɵfac=function(o){return new(o||n)};static ɵmod=hi$1({type:n});static ɵinj=Gn$1({imports:[fy.forChild(Hl),fy]})}return n})();var ps=(()=>{class n{static ɵfac=function(o){return new(o||n)};static ɵmod=hi$1({type:n});static ɵinj=Gn$1({imports:[En,wR]})}return n})();export{ps as AdminModule};