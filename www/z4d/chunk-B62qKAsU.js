import{n as r,t as o}from"./chunk-BCm2WUo_.js";import{$r as tp,$t as Fv,A as Mf,An as Qu,Ar as jz,B as Zo$1,Bt as Br$1,C as Hu,Cn as P0,Cr as gn$1,Dt as $J,E as K0,En as QD,Er as iI,Et as $,F as WS,Fn as TD,Fr as mn$1,Ft as At,G as dh,Gn as Wk,H as bo$1,Hn as Vt,Ht as C1,I as Wp,In as Ti$1,J as hR,Jn as XD,Jr as sL,K as gf,Kr as re,Kt as DD,Ln as U0,Lr as nn$1,Mr as lz,Mt as AD,Nn as SD,O as Lg,Or as iz,Ot as $k,Pn as T1,Pt as Ai$1,Qn as Y_,Qt as Ez,Rn as UD,Rr as no$1,S as Hr$1,Sn as Ov,Sr as ge,T as If,Ur as rI,Vr as oz,Vt as Bz,Wr as rL,Wt as Cd,Xn as Xz,Xr as sx,Y as hf,Yn as X_,Yt as Dr$1,Zn as YE,Zr as tI,_n as Mv,_r as de,_t as p$1,a,ai as xC,an as HR,at as wf,b as Ef,bn as OD,cn as Hz,dn as Kz,dr as aL,ei as v1,er as Yr$1,et as oy,fr as az,gt as o$1,hn as MO,i as t,ii as wh,in as HD,ir as ZJ,it as sy,j as Nf,jn as RO,jr as lL,jt as A1,k as Lu,kt as $u,l as m,ln as ID,lr as _v,mi as x,mn as Lv,mt as R,n as a$1,ni as wD,nn as Gn,nr as Yu,nt as rD,on as He$1,or as Zz,ot as yp,pi as w,pn as Ls,q as gl$1,qn as X,rn as Gz,rt as ry,s as d,si as xv,t as p,ti as w1,tr as Yt,tt as qp,u,un as JD,ur as aI,vn as ND,vr as eI,vt as s,wn as Pu,wr as hi,xr as fy,yn as Nv,yr as ete,zn as Uz}from"./main-2PE5BKLL.js";import{t as i}from"./chunk-DQbvI_vU.js";var Ie=255;var Ze=240;var He=(()=>{class i{apiService;seconds$=new Yt(null);ticker=null;constructor(t){this.apiService=t}refresh(){return this.apiService.getPermitToJoin().pipe($(t=>t?.PermitToJoin??0),nn$1(t=>this.set(t)))}set(t){this.seconds$.next(t),this.counting(t)&&!this.ticker&&(this.ticker=P0(1e3).subscribe(()=>{let o=this.seconds$.value;this.counting(o)?this.seconds$.next(o-1):(this.ticker?.unsubscribe(),this.ticker=null)}))}counting(t){return t!==null&&t>0&&t!==Ie}static ɵfac=function(o){return new(o||i)(de(ete))};static ɵprov=re({token:i,factory:i.ɵfac,providedIn:`root`})}return i})();function he(i){let d=Math.max(0,i??0);return Math.floor(d/60)+`:`+String(d%60).padStart(2,`0`)}var Ii=[`tabBar`];var ki=()=>({action:`pairing`});var Mi=i=>({commit:i});var Oi=i=>({time:i});var Ni=()=>({action:`group`});var Bi=()=>({action:`plugin`});var Fi=i=>({action:i});var Vi=i=>[`/admin`,i];var Ai=(i,d)=>d.action;var Di=(i,d)=>d.path;function Ri(i,d){if(i&1&&(XD(0,`
      `),Pu(1,`div`,12),XD(2),Mv(),XD(3,`
      `),Pu(4,`div`,5),XD(5),Mv(),XD(6,`
    `)),i&2){let t=ND();xC(2),Lv(t.identity?.version||`—`),xC(3),Lv(t.identity?.branch)}}function Li(i,d){if(i&1&&(XD(0,`
      `),Pu(1,`div`,4),XD(2),rL(3,`translate`),Mv(),XD(4,`
      `),Pu(5,`div`,8),XD(6),rL(7,`translate`),Mv(),XD(8,`
    `)),i&2){let t=ND();xC(),xv(`title`,t.identity.gitBranch),xC(),Fv(`
        `,t.identity.gitBranch||aL(3,3,`dashboard.kpi.plugin.detached`),`
      `),xC(4),Lv(sL(7,5,`dashboard.kpi.plugin.commit`,Kz(8,Mi,t.identity.commit)))}}function ji(i,d){i&1&&(XD(0,`
      `),Pu(1,`div`,7),XD(2,`—`),Mv(),XD(3,`
    `))}function Wi(i,d){i&1&&(XD(0,`
      `),Qu(1,`div`,13),XD(2,`
      `),Qu(3,`div`,14),XD(4,`
    `))}function zi(i,d){if(i&1&&(XD(0,`
      `),Qu(1,`div`,13),XD(2,`
      `),Pu(3,`div`,8),XD(4),rL(5,`translate`),Mv(),XD(6,`
    `)),i&2){let t=ND();xC(4),Lv(sL(5,1,`admin.status.pairing.left`,Kz(4,Oi,t.pairingLeft)))}}function Gi(i,d){i&1&&(XD(0,`
      `),Qu(1,`div`,15),XD(2,`
      `),Pu(3,`div`,8),XD(4),rL(5,`translate`),Mv(),XD(6,`
    `)),i&2&&(xC(4),Fv(``,aL(5,1,`admin.pairing`),` →`))}function $i(i,d){if(i&1&&(XD(0,`
    `),Pu(1,`a`,16),XD(2,`
      `),Pu(3,`div`,3),Qu(4,`span`,17),XD(5),rL(6,`translate`),Mv(),XD(7,`
      `),Pu(8,`div`,12),XD(9),Mv(),XD(10,`
      `),Pu(11,`div`,5),XD(12),Mv(),XD(13,`
    `),Mv(),XD(14,`
  `)),i&2){let t=ND();xC(5),Lv(aL(6,3,`admin.status.ota`)),xC(4),Lv(t.otaProgress||`…`),xC(3),Lv(t.otaDevice)}}function qi(i,d){i&1&&(XD(0,`
    `),Pu(1,`a`,9),XD(2,`
      `),Pu(3,`div`,3),Qu(4,`span`,17),XD(5),rL(6,`translate`),Mv(),XD(7,`
      `),Qu(8,`div`,18),XD(9,`
      `),Qu(10,`div`,19),XD(11,`
    `),Mv(),XD(12,`
  `)),i&2&&(xC(),xv(`queryParams`,Zz(4,Ni)),xC(4),Lv(aL(6,2,`admin.group`)))}function Zi(i,d){i&1&&(XD(0,`
    `),Pu(1,`a`,20),XD(2,`
      `),Pu(3,`div`,3),Qu(4,`span`,21),XD(5),rL(6,`translate`),Mv(),XD(7,`
      `),Qu(8,`div`,22),XD(9,`
      `),Pu(10,`div`,8),XD(11),rL(12,`translate`),Mv(),XD(13,`
    `),Mv(),XD(14,`
  `)),i&2&&(xC(),xv(`queryParams`,Zz(7,Bi)),xC(4),Lv(aL(6,3,`admin.status.restart`)),xC(6),Fv(``,aL(12,5,`admin.plugin`),` →`))}function Hi(i,d){if(i&1&&(XD(0,`
    `),Pu(1,`a`,23),XD(2),rL(3,`translate`),Mv(),XD(4,`
  `)),i&2){let t=d.$implicit,o=ND();xC(),UD(`active`,o.active===t.action),xv(`queryParams`,Kz(7,Fi,t.action)),Yu(`aria-current`,o.active===t.action?`page`:null),xC(),Lv(aL(3,5,t.label))}}function Ui(i,d){if(i&1&&(XD(0,`
    `),Pu(1,`a`,24),XD(2),rL(3,`translate`),Mv(),XD(4,`
  `)),i&2){let t=d.$implicit,o=ND();xC(),UD(`active`,o.active===t.path),xv(`routerLink`,Kz(7,Vi,t.path)),Yu(`aria-current`,o.active===t.path?`page`:null),xC(),Lv(aL(3,5,t.label))}}var me=(()=>{class i extends p{apiService;pairingState;active;tabBar;plugin;identity;pluginTone=`secondary`;coordinatorTone=`secondary`;coordinator;channel=null;permitToJoin=null;otaDevice=null;otaProgress=null;groupScan=!1;restartNeeded=0;tabs=[{action:`plugin`,label:`admin.plugin`},{action:`pairing`,label:`admin.pairing`},{action:`group`,label:`admin.group`},{action:`coordinator`,label:`admin.coordinator`}];pages=[{path:`firmware`,label:`admin.firmware`},{path:`command`,label:`tools.command`},{path:`binding`,label:`tools.tabs.bindrep`}];constructor(t,o){super(),this.apiService=t,this.pairingState=o}ngOnInit(){this.apiService.getPlugin().subscribe(t=>{this.plugin=t,this.identity=a(t),this.pluginTone=a$1(t)}),this.apiService.getCoordinator().subscribe(t=>{this.coordinator=t,this.channel=d(t)}),this.subs.sink=this.pairingState.seconds$.subscribe(t=>this.permitToJoin=t),this.pairingState.refresh().subscribe(),this.apiService.getPluginhealth().subscribe(t$1=>{this.coordinatorTone=t(t$1);let o=s(t$1);this.otaDevice=o.map(n=>n.nwkid).join(`, `)||null,this.otaProgress=o.map(n=>n.progress).join(`, `),this.groupScan=t$1?.GroupStatus===`scan`}),this.apiService.getRestartNeeded().subscribe(t=>this.restartNeeded=t?.RestartNeeded??0)}ngOnChanges(){this.showActiveTab()}ngAfterViewInit(){this.showActiveTab()}showActiveTab(){setTimeout(()=>{let t=this.tabBar?.nativeElement,o=t?.querySelector(`.active`);if(t&&o){let n=o.getBoundingClientRect().left-t.getBoundingClientRect().left;t.scrollLeft+=n-(t.clientWidth-o.clientWidth)/2}})}get radio(){return this.plugin?this.plugin.Zigpy?Ji[this.plugin.Mode1]||this.plugin.Mode1||`zigpy`:`ZiGate`:``}get coordinatorBoard(){return u(this.coordinator,this.plugin)||`—`}get coordinatorName(){return m(this.coordinator,this.plugin)||`—`}get firmware(){return this.plugin?.CoordinatorFirmwareVersion||this.plugin?.FirmwareVersion||`—`}get megahertz(){return this.channel===null?null:2405+5*(this.channel-11)}get pairingOpen(){return(this.permitToJoin??0)>0}get pairingPermanent(){return this.permitToJoin===Ie}get pairingLeft(){return he(this.permitToJoin)}static ɵfac=function(o){return new(o||i)(He$1(ete),He$1(He))};static ɵcmp=$u({type:i,selectors:[[`app-admin-tabs`]],viewQuery:function(o,n){if(o&1&&OD(Ii,5),o&2){let s;Ov(s=_v())&&(n.tabBar=s.first)}},inputs:{active:`active`},standalone:!1,features:[wD,Yr$1],decls:79,vars:48,consts:[[`tabBar`,``],[`role`,`status`,1,`figures`],[1,`figure`],[1,`figure-label`],[1,`figure-value`,`text-truncate`,3,`title`],[1,`figure-detail`,`text-truncate`],[`translate`,`admin.status.firmware.detail`,1,`figure-detail`],[1,`figure-value`],[1,`figure-detail`],[`routerLink`,`/admin`,1,`figure`,3,`queryParams`],[1,`dot`],[1,`page-tabs`],[1,`figure-value`,`text-truncate`],[`translate`,`admin.status.pairing.open`,1,`figure-value`],[`translate`,`admin.status.pairing.permanent`,1,`figure-detail`],[`translate`,`admin.status.pairing.closed`,1,`figure-value`],[`routerLink`,`/admin/firmware`,1,`figure`],[1,`dot`,`dot-info`],[`translate`,`admin.status.scanning`,1,`figure-value`,`text-truncate`],[`translate`,`admin.status.groupscan`,1,`figure-detail`],[`routerLink`,`/admin`,1,`figure`,`figure-warning`,3,`queryParams`],[1,`dot`,`dot-warning`],[`translate`,`admin.status.restart.value`,1,`figure-value`],[`routerLink`,`/admin`,1,`page-tab`,3,`queryParams`],[1,`page-tab`,3,`routerLink`]],template:function(o,n){o&1&&(Pu(0,`div`,1),XD(1,`
  `),Pu(2,`div`,2),XD(3,`
    `),Pu(4,`div`,3),Qu(5,`span`),XD(6),rL(7,`translate`),Mv(),XD(8,`
    `),DD(9,Ri,7,2)(10,Li,9,10)(11,ji,4,0),Mv(),XD(12,`
  `),Pu(13,`div`,2),XD(14,`
    `),Pu(15,`div`,3),Qu(16,`span`),XD(17),rL(18,`translate`),Mv(),XD(19,`
    `),Pu(20,`div`,4),XD(21),Mv(),XD(22,`
    `),Pu(23,`div`,5),XD(24),Mv(),XD(25,`
  `),Mv(),XD(26,`
  `),Pu(27,`div`,2),XD(28,`
    `),Pu(29,`div`,3),Qu(30,`span`),XD(31),rL(32,`translate`),Mv(),XD(33,`
    `),Pu(34,`div`,4),XD(35),Mv(),XD(36,`
    `),Qu(37,`div`,6),XD(38,`
  `),Mv(),XD(39,`
  `),Pu(40,`div`,2),XD(41,`
    `),Pu(42,`div`,3),Qu(43,`span`),XD(44),rL(45,`translate`),Mv(),XD(46,`
    `),Pu(47,`div`,7),XD(48),Mv(),XD(49,`
    `),Pu(50,`div`,8),XD(51),Mv(),XD(52,`
  `),Mv(),XD(53,`
  `),Pu(54,`a`,9),XD(55,`
    `),Pu(56,`div`,3),XD(57,`
      `),Qu(58,`span`,10),XD(59),rL(60,`translate`),Mv(),XD(61,`
    `),DD(62,Wi,5,0)(63,zi,7,6)(64,Gi,7,3),Mv(),XD(65,`
  `),DD(66,$i,15,5),DD(67,qi,13,5),DD(68,Zi,15,8),Mv(),XD(69,`

`),Pu(70,`nav`,11,0),rL(72,`translate`),XD(73,`
  `),TD(74,Hi,5,9,null,null,Ai),TD(76,Ui,5,9,null,null,Di),Mv(),XD(78,`
`)),o&2&&(xC(5),Ez(Gz(`dot dot-`,n.pluginTone)),xC(),Lv(aL(7,35,`dashboard.kpi.plugin`)),xC(3),ID(n.identity?.release?9:n.identity?10:11),xC(7),Ez(Gz(`dot dot-`,n.coordinatorTone)),xC(),Lv(aL(18,37,`admin.status.radio`)),xC(3),xv(`title`,n.coordinatorName),xC(),Lv(n.coordinatorBoard),xC(3),Lv(n.radio),xC(6),Ez(Gz(`dot dot-`,n.coordinatorTone)),xC(),Lv(aL(32,39,`admin.status.firmware`)),xC(3),xv(`title`,n.firmware),xC(),Lv(n.firmware),xC(8),Ez(Gz(`dot dot-`,n.coordinatorTone)),xC(),Lv(aL(45,41,`admin.status.channel`)),xC(4),Lv(n.channel??`—`),xC(3),Lv(n.channel!==null?n.megahertz+` MHz`:``),xC(3),xv(`queryParams`,Zz(47,ki)),xC(4),UD(`dot-success`,n.pairingOpen)(`dot-secondary`,!n.pairingOpen),xC(),Fv(`
      `,aL(60,43,`admin.status.pairing`),`
    `),xC(3),ID(n.pairingPermanent?62:n.pairingOpen?63:64),xC(4),ID(n.otaDevice?66:-1),xC(),ID(n.groupScan?67:-1),xC(),ID(n.restartNeeded>0?68:-1),xC(2),Yu(`aria-label`,aL(72,45,`admin.tabs.label`)),xC(4),AD(n.tabs),xC(2),AD(n.pages))},dependencies:[wh,$J,ZJ],styles:[`.figures[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem;margin:1rem 0}.figure[_ngcontent-%COMP%]{flex:1 1 9.5rem;min-width:0;padding:.75rem 1rem;color:var(--%NS%bs-body-color);text-decoration:none;background-color:var(--%NS%bs-body-bg);border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}button.figure[_ngcontent-%COMP%]{display:flex;flex-direction:column;text-align:start}a.figure[_ngcontent-%COMP%]:hover, button.figure[_ngcontent-%COMP%]:hover, .figure-active[_ngcontent-%COMP%]{border-color:var(--%NS%bs-primary)}.figure-active[_ngcontent-%COMP%]{box-shadow:inset 0 0 0 1px var(--%NS%bs-primary)}.figure-warning[_ngcontent-%COMP%]{background-color:var(--%NS%bs-warning-bg-subtle);border-color:var(--%NS%bs-warning-border-subtle)}.figure-label[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:center;font-size:.75rem;font-weight:600;color:var(--%NS%bs-secondary-color);text-transform:uppercase;letter-spacing:.04em}.figure-value[_ngcontent-%COMP%]{margin-top:.25rem;font-size:1.375rem;font-weight:600;line-height:1.2;font-variant-numeric:tabular-nums}.figure-detail[_ngcontent-%COMP%]{min-height:1.2rem;font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.page-tabs[_ngcontent-%COMP%]{display:flex;gap:.25rem;overflow-x:auto;margin-bottom:1.25rem;border-bottom:1px solid var(--%NS%bs-border-color)}.page-tab[_ngcontent-%COMP%]{margin-bottom:-1px;padding:.625rem .875rem;color:var(--%NS%bs-secondary-color);white-space:nowrap;border-bottom:2px solid transparent}.page-tab[_ngcontent-%COMP%]:hover{color:var(--%NS%bs-body-color)}.page-tab.active[_ngcontent-%COMP%]{font-weight:600;color:var(--%NS%bs-body-color);border-bottom-color:var(--%NS%bs-primary)}button.page-tab[_ngcontent-%COMP%]{background:none;border-width:0 0 2px}`],changeDetection:1})}return i})();var Ji={ZigpyZNP:`Texas Instruments · zigpy-znp`,ZigpyEZSP:`Silicon Labs · bellows`,ZigpydeCONZ:`deCONZ · zigpy-deconz`,ZigpyBLZ:`Bouffalo Lab · zigpy-blz`};function Qi(i,d){if(i&1&&(XD(0,`
          `),Qu(1,`dt`,19),XD(2,`
          `),Pu(3,`dd`),XD(4),Mv(),XD(5,`
        `)),i&2){let t=ND();xC(4),Lv(t.identity.version||`—`)}}function Yi(i,d){i&1&&(XD(0),rL(1,`translate`)),i&2&&Fv(`
            `,aL(1,1,`dashboard.kpi.plugin.detached`),`
          `)}function Ki(i,d){if(i&1&&XD(0),i&2){let t=ND();Fv(`
            `,t.identity?.branch||`—`,`
          `)}}function Xi(i,d){if(i&1&&(XD(0,`
          `),Qu(1,`dt`,20),XD(2,`
          `),Pu(3,`dd`,21),XD(4),Mv(),XD(5,`
        `)),i&2){let t=ND();xC(4),Lv(t.identity.commit)}}function en(i,d){i&1&&(XD(0,`
                `),Qu(1,`span`,22),XD(2,`
              `))}function tn(i,d){i&1&&(XD(0,`
                `),Qu(1,`span`,23),XD(2,`
              `))}function nn(i,d){i&1&&(XD(0,`
                `),Qu(1,`span`,24),XD(2,`
              `))}function on(i,d){i&1&&(XD(0,`
                `),Qu(1,`span`,25),XD(2,`
              `))}function an(i,d){if(i&1&&(XD(0,`
        `),Pu(1,`pre`,26),XD(2),Mv(),XD(3,`
      `)),i&2){let t=ND();xC(2),Lv(t.output)}}function rn(i,d){if(i&1){let t=iz();XD(0,`
          `),Pu(1,`button`,27),tp(`click`,function(){Wk(t);let n=ND();return $k(n.upgrade())}),XD(2),rL(3,`translate`),Mv(),XD(4,`
          `),Pu(5,`button`,28),tp(`click`,function(){Wk(t);let n=ND(),s=lz(87);return $k(n.confirmRestart(s))}),XD(6),rL(7,`translate`),Mv(),XD(8,`
        `)}i&2&&(xC(2),Fv(`
            `,aL(3,2,`admin.plugin.upgrade.again`),`
          `),xC(4),Fv(`
            `,aL(7,4,`admin.plugin.restart.now`),`
          `))}function ln(i,d){i&1&&(XD(0,`
              `),Qu(1,`span`,30),XD(2,`
            `))}function dn(i,d){if(i&1){let t=iz();XD(0,`
          `),Pu(1,`button`,29),tp(`click`,function(){Wk(t);let n=ND();return $k(n.upgrade())}),XD(2,`
            `),DD(3,ln,3,0),XD(4),rL(5,`translate`),Mv(),XD(6,`
        `)}if(i&2){let t=ND();xC(),xv(`disabled`,t.state===`running`),xC(2),ID(t.state===`running`?3:-1),xC(),Fv(`
            `,aL(5,3,`admin.plugin.upgrade.button`),`
          `)}}function sn(i,d){if(i&1){let t=iz();XD(0,`
  `),Pu(1,`div`,31),XD(2,`
    `),Qu(3,`h4`,32),XD(4,`
    `),Pu(5,`button`,33),tp(`click`,function(){let n=Wk(t).$implicit;return $k(n.dismiss(`cross`))}),Mv(),XD(6,`
  `),Mv(),XD(7,`
  `),Qu(8,`div`,34),XD(9,`
  `),Pu(10,`div`,35),XD(11,`
    `),Pu(12,`button`,36),tp(`click`,function(){let n=Wk(t).$implicit;return $k(n.dismiss(`cancel`))}),Mv(),XD(13,`
    `),Pu(14,`button`,37),tp(`click`,function(){let n=Wk(t).$implicit;return $k(n.close(`restart`))}),Mv(),XD(15,`
  `),Mv(),XD(16,`
`)}}var Xt=(()=>{class i{apiService;headerService;modalService;toastr;translate;plugin;identity;state=`idle`;output=``;constructor(t,o,n,s,x){this.apiService=t,this.headerService=o,this.modalService=n,this.toastr=s,this.translate=x}ngOnInit(){this.apiService.getPlugin().subscribe(t=>{this.plugin=t,this.identity=a(t)})}upgrade(){this.state=`running`,this.output=``,this.apiService.getUpgradePlugin().pipe(Br$1(()=>{this.state===`running`&&(this.state=`failed`)})).subscribe(t=>{this.output=t?.result??``,t?.ReturnCode===0?(this.state=`done`,this.toastr.success(this.translate.instant(`admin.plugin.update.success`)),this.headerService.setRestart(!0)):(this.state=`failed`,this.toastr.error(this.translate.instant(`admin.plugin.update.error`)))})}confirmRestart(t){this.modalService.open(t,{ariaLabelledBy:`restart-title`}).result.then(()=>this.restart(),()=>{})}restart(){this.apiService.getReloadPlugin().subscribe(()=>{this.toastr.success(this.translate.instant(`admin.plugin.reload.notify`)),this.headerService.setRestart(!1)})}static ɵfac=function(o){return new(o||i)(He$1(ete),He$1(R),He$1(K0),He$1(sx),He$1(no$1))};static ɵcmp=$u({type:i,selectors:[[`app-admin-plugin`]],standalone:!1,decls:89,vars:18,consts:[[`restartModal`,``],[1,`plugin-grid`],[1,`card`],[1,`card-body`],[`translate`,`admin.plugin.upgrade.title`,1,`card-title`],[`translate`,`admin.plugin.upgrade.subtitle`,1,`hint`],[1,`facts`],[`translate`,`admin.plugin.branch`],[`translate`,`admin.plugin.certified`],[1,`steps`],[1,`step-number`],[`translate`,`admin.plugin.step.upgrade`],[`translate`,`admin.plugin.step.restart`],[`translate`,`admin.plugin.step.restart.hint`,1,`hint`],[1,`actions`],[`translate`,`admin.plugin.restart.title`,1,`card-title`],[1,`action-row`],[`translate`,`admin.plugin.restart.hint`,1,`hint`],[`type`,`button`,1,`btn`,`btn-outline-danger`,3,`click`],[`translate`,`admin.plugin.installed`],[`translate`,`admin.plugin.commit`],[1,`font-monospace`],[`translate`,`admin.plugin.step.upgrade.running`,1,`hint`],[`translate`,`admin.plugin.step.upgrade.done`,1,`hint`],[`translate`,`admin.plugin.step.upgrade.failed`,1,`hint`,`text-danger-emphasis`],[`translate`,`admin.plugin.step.upgrade.hint`,1,`hint`],[1,`console`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`,`disabled`],[`aria-hidden`,`true`,1,`spinner-border`,`spinner-border-sm`,`me-1`],[1,`modal-header`],[`id`,`restart-title`,`translate`,`admin.plugin.reload.alert.title`,1,`modal-title`],[`type`,`button`,`aria-label`,`Close`,1,`btn-close`,3,`click`],[`translate`,`admin.plugin.restart.hint`,1,`modal-body`],[1,`modal-footer`],[`type`,`button`,`translate`,`admin.plugin.reload.alert.cancel`,1,`btn`,`btn-outline-secondary`,3,`click`],[`type`,`button`,`translate`,`admin.plugin.reload.alert.erase`,1,`btn`,`btn-danger`,3,`click`]],template:function(o,n){if(o&1){let s=iz();Pu(0,`div`,1),XD(1,`
  `),Pu(2,`section`,2),XD(3,`
    `),Pu(4,`div`,3),XD(5,`
      `),Qu(6,`h2`,4),XD(7,`
      `),Qu(8,`p`,5),XD(9,`

      `),Pu(10,`dl`,6),XD(11,`
        `),XD(12,`
        `),DD(13,Qi,6,1),Qu(14,`dt`,7),XD(15,`
        `),Pu(16,`dd`),XD(17,`
          `),DD(18,Yi,2,3)(19,Ki,1,1),Mv(),XD(20,`
        `),DD(21,Xi,6,1),Qu(22,`dt`,8),XD(23,`
        `),Pu(24,`dd`),XD(25),Mv(),XD(26,`
      `),Mv(),XD(27,`

      `),Pu(28,`ol`,9),XD(29,`
        `),Pu(30,`li`),XD(31,`
          `),Pu(32,`span`,10),XD(33,`1`),Mv(),XD(34,`
          `),Pu(35,`div`),XD(36,`
            `),Qu(37,`b`,11),XD(38,`
            `),DD(39,en,3,0)(40,tn,3,0)(41,nn,3,0)(42,on,3,0),XD(43,`
          `),Mv(),XD(44,`
        `),Mv(),XD(45,`
        `),Pu(46,`li`),XD(47,`
          `),Pu(48,`span`,10),XD(49,`2`),Mv(),XD(50,`
          `),Pu(51,`div`),XD(52,`
            `),Qu(53,`b`,12),XD(54,`
            `),Qu(55,`span`,13),XD(56,`
          `),Mv(),XD(57,`
        `),Mv(),XD(58,`
      `),Mv(),XD(59,`

      `),DD(60,an,4,1),Pu(61,`div`,14),XD(62,`
        `),DD(63,rn,9,6)(64,dn,7,5),Mv(),XD(65,`
    `),Mv(),XD(66,`
  `),Mv(),XD(67,`

  `),Pu(68,`section`,2),XD(69,`
    `),Pu(70,`div`,3),XD(71,`
      `),Qu(72,`h2`,15),XD(73,`
      `),Pu(74,`div`,16),XD(75,`
        `),Qu(76,`span`,17),XD(77,`
        `),Pu(78,`button`,18),tp(`click`,function(){Wk(s);let y=lz(87);return $k(n.confirmRestart(y))}),XD(79),rL(80,`translate`),Mv(),XD(81,`
      `),Mv(),XD(82,`
    `),Mv(),XD(83,`
  `),Mv(),XD(84,`
`),Mv(),XD(85,`

`),SD(86,sn,17,0,`ng-template`,null,0,lL),XD(88,`
`)}if(o&2){let s;xC(13),ID(n.identity?.release?13:-1),xC(5),ID(n.identity&&!n.identity.release&&!n.identity.gitBranch?18:19),xC(3),ID(n.identity?.commit?21:-1),xC(4),Lv(n.plugin?.CertifiedDbVersion||`—`),xC(7),UD(`step-now`,n.state===`idle`||n.state===`running`)(`step-done`,n.state===`done`)(`step-failed`,n.state===`failed`),xC(7),ID((s=n.state)===`running`?39:s===`done`?40:s===`failed`?41:42),xC(9),UD(`step-now`,n.state===`done`),xC(12),ID(n.output?60:-1),xC(3),ID(n.state===`done`?63:64),xC(16),Fv(`
          `,aL(80,16,`admin.plugin.restart.button`),`
        `)}},dependencies:[$J,ZJ],styles:[`.plugin-grid[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1.25rem;align-items:flex-start}.plugin-grid[_ngcontent-%COMP%] > .card[_ngcontent-%COMP%]{flex:1 1 22rem;min-width:0}.card-title[_ngcontent-%COMP%]{margin-bottom:.25rem;font-size:1rem;font-weight:600}.hint[_ngcontent-%COMP%]{display:block;font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]{display:grid;grid-template-columns:max-content auto;gap:.375rem 1.25rem;margin:1rem 0}.facts[_ngcontent-%COMP%]   dt[_ngcontent-%COMP%]{font-weight:400;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]   dd[_ngcontent-%COMP%]{margin:0;overflow-wrap:anywhere}.steps[_ngcontent-%COMP%]{margin:0 0 1rem;padding:0;list-style:none}.steps[_ngcontent-%COMP%]   li[_ngcontent-%COMP%]{display:flex;gap:.75rem;align-items:flex-start;padding:.625rem 0;border-top:1px solid var(--%NS%bs-border-color-translucent)}.steps[_ngcontent-%COMP%]   li[_ngcontent-%COMP%]:first-child{border-top:0}.step-number[_ngcontent-%COMP%]{display:inline-flex;flex:none;align-items:center;justify-content:center;width:1.625rem;height:1.625rem;font-size:.8125rem;font-weight:600;color:var(--%NS%bs-secondary-color);background-color:var(--%NS%bs-secondary-bg);border-radius:50%}.step-now[_ngcontent-%COMP%]{color:#fff;background-color:var(--%NS%bs-primary)}.step-done[_ngcontent-%COMP%]{color:#fff;background-color:var(--%NS%bs-success)}.step-failed[_ngcontent-%COMP%]{color:#fff;background-color:var(--%NS%bs-danger)}.console[_ngcontent-%COMP%]{max-height:18rem;margin:0 0 1rem;padding:.75rem .875rem;overflow:auto;font-size:.78rem;color:#d7dae0;white-space:pre-wrap;background-color:#16181d;border-radius:var(--%NS%bs-border-radius)}.actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;justify-content:flex-end}.action-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem;align-items:center;justify-content:space-between;margin-top:.5rem}.action-row[_ngcontent-%COMP%]   .hint[_ngcontent-%COMP%]{flex:1 1 14rem}`],changeDetection:1})}return i})();var mn=i=>({ep:i});var pn=(i,d)=>d.nwkId;var _n=(i,d)=>d.Ep;var xn=(i,d)=>d.ClusterId;function un(i,d){if(i&1&&(XD(0),Pu(1,`span`,28),XD(2),Mv(),XD(3,`
            `)),i&2){let t=d.item;Fv(`
              `,t.ZDeviceName,` `),xC(2),Fv(`· `,t._NwkId)}}function gn(i,d){if(i&1){let t=iz();XD(0,`
          `),Pu(1,`ng-select`,27),rL(2,`translate`),rL(3,`translate`),MO(),rI(`ngModelChange`,function(n){Wk(t);let s=ND();return jz(s.router,n)||(s.router=n),$k(n)}),XD(4,`
            `),SD(5,un,4,2,`ng-template`,21),XD(6,`
          `),Mv(),XD(7,`
        `)}if(i&2){let t=ND();xC(),xv(`items`,t.routers),iI(`ngModel`,t.router),xv(`searchable`,!0)(`clearable`,!1)(`placeholder`,aL(2,6,`admin.provisioning.router.placeholder`)),Yu(`aria-label`,aL(3,8,`admin.provisioning.router.placeholder`)),RO()}}function fn(i,d){if(i&1&&(XD(0,`
            `),Pu(1,`div`,32),XD(2),Mv(),XD(3,`
            `),Pu(4,`div`,33),XD(5,`
              `),Qu(6,`div`,34),XD(7,`
            `),Mv(),XD(8,`
          `)),i&2){let t=ND(2);xC(2),Lv(t.left),xC(2),Yu(`aria-valuenow`,t.progress),xC(2),HD(`width`,t.progress,`%`)}}function Cn(i,d){if(i&1){let t=iz();XD(0,`
              `),Pu(1,`button`,35),tp(`click`,function(){Wk(t);let n=ND(2);return $k(n.extend())}),XD(2),rL(3,`translate`),Mv(),XD(4,`
            `)}if(i&2){let t=ND(2);xC(),xv(`disabled`,!t.canOpen),xC(),Fv(`
                `,aL(3,2,`admin.provisioning.extend.button`),`
              `)}}function vn(i,d){if(i&1){let t=iz();XD(0,`
          `),Pu(1,`span`,29),XD(2),rL(3,`translate`),Mv(),XD(4,`
          `),DD(5,fn,9,4),Pu(6,`div`,30),XD(7,`
            `),Pu(8,`button`,31),tp(`click`,function(){Wk(t);let n=ND();return $k(n.stop())}),XD(9),rL(10,`translate`),Mv(),XD(11,`
            `),DD(12,Cn,5,4),Mv(),XD(13,`
        `)}if(i&2){let t=ND();xC(2),Fv(`
            `,aL(3,4,t.permanent?`admin.provisioning.state.permanent`:`admin.provisioning.state.open`),`
          `),xC(3),ID(t.permanent?-1:5),xC(4),Fv(`
              `,aL(10,6,`admin.provisioning.stop.button`),`
            `),xC(3),ID(t.permanent?-1:12)}}function hn(i,d){if(i&1){let t=iz();XD(0,`
          `),Qu(1,`span`,36),XD(2,`
          `),Pu(3,`div`,30),XD(4,`
            `),Pu(5,`button`,35),tp(`click`,function(){Wk(t);let n=ND();return $k(n.openPairing())}),XD(6),rL(7,`translate`),Mv(),XD(8,`
          `),Mv(),XD(9,`
        `)}if(i&2){let t=ND();xC(5),xv(`disabled`,!t.canOpen),xC(),Fv(`
              `,aL(7,2,`admin.provisioning.open.button`),`
            `)}}function bn(i,d){i&1&&(XD(0,`
        `),Pu(1,`div`,37),XD(2,`
          `),Qu(3,`span`,38),XD(4,`
          `),Qu(5,`span`,39),XD(6,`
        `),Mv(),XD(7,`
      `))}function wn(i,d){i&1&&(XD(0,`
        `),Qu(1,`p`,40),XD(2,`
      `))}function Sn(i,d){if(i&1&&(XD(0,`
                `),Pu(1,`b`),XD(2),Mv(),XD(3,`
                `),Pu(4,`span`,44),XD(5),Mv(),XD(6,`
              `)),i&2){let t=ND().$implicit;xC(2),Lv(d),xC(3),Fv(` · `,t.nwkId)}}function yn(i,d){if(i&1&&(XD(0,`
                `),Pu(1,`b`,45),XD(2),Mv(),XD(3,`
              `)),i&2){let t=ND().$implicit;xC(2),Lv(t.nwkId)}}function En(i,d){i&1&&(XD(0,`
                `),Qu(1,`span`,46),XD(2,`
              `))}function Tn(i,d){if(i&1&&(XD(0,`
            `),Pu(1,`p`,47),XD(2),rL(3,`translate`),Mv(),XD(4,`
          `)),i&2){let t=ND().$implicit,o=ND();xC(2),Lv(aL(3,1,o.hintOf(t)))}}function Pn(i,d){if(i&1&&(XD(0,`
                `),Qu(1,`dt`,50),XD(2,`
                `),Pu(3,`dd`),XD(4),Mv(),XD(5,`
              `)),i&2){let t=ND();xC(4),Lv(t.Model)}}function In(i,d){if(i&1&&XD(0),i&2){let t=ND(2);QD(`
                    \xB7 `,t.ZDeviceID,` `,t.ZDeviceIDDesc,`
                  `)}}function kn(i,d){if(i&1&&(XD(0,`
                `),Qu(1,`dt`,51),XD(2,`
                `),Pu(3,`dd`),XD(4),DD(5,In,1,2),Mv(),XD(6,`
              `)),i&2){let t=ND();xC(4),QD(`
                  `,t.ProfileId,` `,t.ProfileIdDesc,`
                  `),xC(),ID(t.ZDeviceID?5:-1)}}function Mn(i,d){if(i&1&&(XD(0,`
                    `),Pu(1,`span`,52),XD(2),Mv(),XD(3,`
                  `)),i&2){let t=d.$implicit;xC(2),QD(``,t.ClusterId,` `,t.ClusterDesc)}}function On(i,d){if(i&1&&(XD(0,`
                `),Pu(1,`dt`),XD(2),rL(3,`translate`),Mv(),XD(4,`
                `),Pu(5,`dd`),XD(6,`
                  `),TD(7,Mn,4,2,null,null,xn),Mv(),XD(9,`
              `)),i&2){let t=d.$implicit;xC(2),Lv(sL(3,1,`admin.provisioning.field.endpoint`,Kz(4,mn,t.Ep))),xC(5),AD(t.Clusters)}}function Nn(i,d){if(i&1&&(XD(0,`
                `),Qu(1,`dt`,53),XD(2,`
                `),Pu(3,`dd`),XD(4),Mv(),XD(5,`
              `)),i&2){let t=ND(2).$implicit,o=ND();xC(4),Lv(o.widgetsOf(t).join(`, `))}}function Bn(i,d){if(i&1&&(XD(0,`
            `),Pu(1,`dl`,48),XD(2,`
              `),DD(3,Pn,6,1),Pu(4,`dt`),XD(5,`IEEE`),Mv(),XD(6,`
              `),Pu(7,`dd`,45),XD(8),Mv(),XD(9,`
              `),Qu(10,`dt`,49),XD(11,`
              `),Pu(12,`dd`),XD(13),rL(14,`translate`),Mv(),XD(15,`
              `),DD(16,kn,7,3),TD(17,On,10,6,null,null,_n),DD(19,Nn,6,1),Mv(),XD(20,`
          `)),i&2){let t=d,o=ND().$implicit,n=ND();xC(3),ID(t.Model?3:-1),xC(5),Lv(t.IEEE),xC(5),Lv(aL(14,5,`admin.provisioning.certified.`+n.certified(t.PluginCertified))),xC(3),ID(t.ProfileId?16:-1),xC(),AD(t.Ep),xC(2),ID(n.widgetsOf(o).length?19:-1)}}function Fn(i,d){if(i&1&&(XD(0,`
        `),Pu(1,`div`,41),XD(2,`
          `),Pu(3,`div`,42),XD(4,`
            `),Pu(5,`div`),XD(6,`
              `),DD(7,Sn,7,2)(8,yn,4,1),DD(9,En,3,0),Mv(),XD(10,`
            `),Pu(11,`span`,43),XD(12),rL(13,`translate`),Mv(),XD(14,`
          `),Mv(),XD(15,`
          `),DD(16,Tn,5,3),DD(17,Bn,21,7),Mv(),XD(18,`
      `)),i&2){let t,o,n=d.$implicit,s=ND();xC(7),ID((t=s.titleOf(n))?7:8,t),xC(2),ID(n.greenPower?9:-1),xC(2),UD(`text-bg-primary`,n.status===`joining`)(`text-bg-success`,n.status===`inDB`)(`text-bg-danger`,n.status===`Failed`)(`text-bg-warning`,n.status===`Unexpected`),xC(),Fv(`
              `,aL(13,13,`admin.provisioning.status.`+n.status),`
            `),xC(4),ID(n.status!==`inDB`?16:-1),xC(),ID((o=n.hardware)?17:-1,o)}}function Vn(i,d){if(i&1&&(XD(0,`
            `),Pu(1,`span`,28),XD(2),Mv(),XD(3,`
          `)),i&2){let t=ND(2).item;xC(2),Fv(`· `,t._NwkId)}}function An(i,d){if(i&1&&(XD(0,`
          `),DD(1,Vn,4,1),Qu(2,`span`,54),XD(3,`
        `)),i&2){let t=ND().item;xC(),ID(t.ZDeviceName!==t._NwkId?1:-1)}}function Dn(i,d){if(i&1&&(XD(0,`
          `),Pu(1,`span`,28),XD(2),Mv(),XD(3,`
        `)),i&2){let t=ND().item;xC(2),QD(`· `,t._NwkId,``,t.Model?` · `+t.Model:``)}}function Rn(i,d){if(i&1&&(XD(0),DD(1,An,4,1)(2,Dn,4,2)),i&2){let t=d.item;Fv(`
        `,t.ZDeviceName,`
        `),xC(),ID(t.GreenPower?1:2)}}function Ln(i,d){if(i&1&&(XD(0,`
          `),Pu(1,`span`,28),XD(2),Mv(),XD(3,`
        `)),i&2){let t=ND().item;xC(2),Fv(`· `,t._NwkId)}}function jn(i,d){if(i&1&&(XD(0),DD(1,Ln,4,1)),i&2){let t=d.item;Fv(`
        `,t.ZDeviceName,`
        `),xC(),ID(t.GreenPower&&t.ZDeviceName!==t._NwkId?1:-1)}}function Wn(i,d){if(i&1){let t=iz();XD(0,`
      `),Pu(1,`div`,23),XD(2,`
        `),Pu(3,`div`),XD(4,`
          `),Qu(5,`b`,55),XD(6,`
          `),Qu(7,`span`,56),XD(8,`
        `),Mv(),XD(9,`
        `),Pu(10,`button`,26),tp(`click`,function(){Wk(t);let n=ND();return $k(n.fullReset())}),XD(11),rL(12,`translate`),Mv(),XD(13,`
      `),Mv(),XD(14,`
    `)}if(i&2){let t=ND();xC(10),xv(`disabled`,!t.device),xC(),Fv(`
          `,aL(12,2,`admin.fullreset.button`),`
        `)}}var zn=5e3;var ei=(()=>{class i$1 extends p{apiService;pairingState;toastr;translate;mode=`all`;routers=[];router=null;seconds=null;joined=[];devices=[];greenPower=[];paired=[];device=null;polling=null;constructor(t,o,n,s){super(),this.apiService=t,this.pairingState=o,this.toastr=n,this.translate=s}ngOnInit(){this.subs.sink=this.pairingState.seconds$.subscribe(t=>this.seconds=t),this.pairingState.refresh().subscribe(t=>{t>0&&this.startPolling()}),this.apiService.getZDevices(!0).subscribe(t=>{this.routers=t.filter(o=>o.LogicalType===`Router`||o.LogicalType===`Coordinator`)}),this.loadDevices()}ngOnDestroy(){this.polling?.unsubscribe(),super.ngOnDestroy()}get open(){return(this.seconds??0)>0}get permanent(){return this.seconds===Ie}get left(){return he(this.seconds)}get progress(){return Math.min(100,Math.round((this.seconds??0)*100/Ze))}get canOpen(){return this.mode===`all`||!!this.router}get greenPowerDevice(){return this.greenPower.find(t=>t._NwkId===this.device)}openPairing(){this.mode===`all`?this.apiService.getNewHardware(!0).subscribe(()=>{this.joined=[],this.opened()}):this.extend()}extend(){this.apiService.putPermitToJoin(this.permitToJoin(Ze)).subscribe(()=>this.opened())}stop(){this.apiService.putPermitToJoin(this.permitToJoin(0)).subscribe(()=>{this.toastr.success(this.translate.instant(`admin.permittojoin.stop.notify`)),this.pairingState.refresh().subscribe()})}fullReset(){this.device&&this.apiService.putPairingFullReset(this.device).subscribe(()=>this.toastr.success(this.translate.instant(`admin.fullreset.notify`)))}recreateWidgets(){let t=this.greenPowerDevice,o=this.device,n=t?this.apiService.putRecreateGreenPowerWidgets(t.IEEE):o?this.apiService.putRecreateWidgets(o):null;n&&n.subscribe(()=>this.toastr.success(this.translate.instant(`admin.recreate.notify`)))}searchDevice(t,o){let n=t.toLowerCase();return[o.ZDeviceName,o._NwkId,o.Model].some(s=>s?.toLowerCase().includes(n))}deviceOf(t){return this.devices.find(o=>o._NwkId===t)}titleOf(t){return(t.greenPower?void 0:this.deviceOf(t.nwkId)?.ZDeviceName)||t.hardware?.Model}widgetsOf(t){return(t.greenPower?t.hardware?.WidgetList:this.deviceOf(t.nwkId)?.WidgetList)??[]}hintOf(t){return`admin.provisioning.hint.`+(t.greenPower?`gp.`:``)+t.status}certified(t){return t===`yes`?`yes`:t===`no`?`no`:`unknown`}permitToJoin(t){let o={PermitToJoin:t};return this.mode===`router`&&this.router&&(o.Router=this.router),o}opened(){this.toastr.success(this.translate.instant(`admin.permittojoin.4min.notify`)),this.pairingState.set(Ze),this.startPolling()}startPolling(){this.polling||(this.polling=mn$1(0,zn).pipe(Ai$1(()=>this.apiService.getReceiveNewHardware())).subscribe(t=>{this.receive(t),this.pairingState.refresh().subscribe(()=>{!this.open&&!this.joined.some(o=>o.status===`joining`)&&(this.polling?.unsubscribe(),this.polling=null)})}))}receive(t){let o=!1;for(let n of t?.NewDevices??[]){let s=n.ProvisionStatus||`joining`,x=this.joined.find(y=>y.nwkId===n.NwkId);x?(x.status=s,x.hardware=n.ProvisionStatus?n:x.hardware,x.greenPower=x.greenPower||!!n.GreenPower):this.joined.unshift({nwkId:n.NwkId,status:s,hardware:n.ProvisionStatus?n:void 0,greenPower:!!n.GreenPower}),o=o||!!n.ProvisionStatus}o&&this.loadDevices()}loadDevices(){this.apiService.getZDeviceName().subscribe(t=>{this.devices=t??[],this.listPaired()}),this.apiService.getRawZgpDevices().pipe(X(()=>ge([]))).subscribe(t=>{this.greenPower=(Array.isArray(t)?t:[]).map(i),this.listPaired()})}listPaired(){this.paired=[...this.devices,...this.greenPower.map(t=>x(w({},t),{ZDeviceName:t.Model||t._NwkId}))]}static ɵfac=function(o){return new(o||i$1)(He$1(ete),He$1(He),He$1(sx),He$1(no$1))};static ɵcmp=$u({type:i$1,selectors:[[`app-admin-provisioning`]],standalone:!1,features:[wD],decls:95,vars:27,consts:[[1,`provisioning-row`],[1,`card`,`pair-card`],[1,`card-body`],[`translate`,`admin.provisioning.pair.title`,1,`card-title`],[`translate`,`admin.provisioning.pair.subtitle`,1,`hint`],[`role`,`radiogroup`,1,`modes`],[1,`mode`],[`type`,`radio`,`name`,`pairing-mode`,`value`,`all`,1,`form-check-input`,3,`ngModelChange`,`ngModel`],[`translate`,`admin.provisioning.mode.all`],[`translate`,`admin.provisioning.mode.all.hint`,1,`hint`],[`type`,`radio`,`name`,`pairing-mode`,`value`,`router`,1,`form-check-input`,3,`ngModelChange`,`ngModel`],[`translate`,`admin.provisioning.mode.router`],[`translate`,`admin.provisioning.mode.router.hint`,1,`hint`],[1,`pair-state`],[1,`card`,`feed-card`],[`translate`,`admin.provisioning.joined.title`,1,`card-title`],[`translate`,`admin.provisioning.joined.subtitle`,1,`hint`],[1,`card`],[`translate`,`admin.provisioning.paired.title`,1,`card-title`],[`translate`,`admin.provisioning.paired.subtitle`,1,`hint`],[`bindLabel`,`ZDeviceName`,`bindValue`,`_NwkId`,1,`device-select`,3,`ngModelChange`,`items`,`ngModel`,`searchable`,`searchFn`,`placeholder`],[`ng-option-tmp`,``],[`ng-label-tmp`,``],[1,`action-row`],[`translate`,`admin.provisioning.recreate.title`],[`translate`,`admin.provisioning.recreate.hint`,1,`hint`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`,`disabled`],[`bindLabel`,`ZDeviceName`,`bindValue`,`_NwkId`,3,`ngModelChange`,`items`,`ngModel`,`searchable`,`clearable`,`placeholder`],[1,`text-body-secondary`],[1,`badge`,`rounded-pill`,`text-bg-success`],[1,`actions`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`],[`aria-live`,`polite`,1,`timer`],[`role`,`progressbar`,`aria-valuemin`,`0`,`aria-valuemax`,`100`,1,`progress`],[1,`progress-bar`,`bg-success`],[`type`,`button`,1,`btn`,`btn-success`,3,`click`,`disabled`],[`translate`,`admin.provisioning.state.closed`,1,`badge`,`rounded-pill`,`text-bg-light`,`border`],[1,`joined`,`waiting`],[`aria-hidden`,`true`,1,`spinner-grow`,`spinner-grow-sm`,`text-primary`],[`translate`,`admin.provisioning.joined.waiting`],[`translate`,`admin.provisioning.joined.empty`,1,`empty`],[1,`joined`],[1,`joined-head`],[1,`badge`,`rounded-pill`],[1,`font-monospace`,`text-body-secondary`],[1,`font-monospace`],[`translate`,`admin.provisioning.greenpower`,1,`badge`,`rounded-pill`,`text-bg-info`,`ms-2`],[1,`hint`,`mb-1`],[1,`facts`],[`translate`,`admin.provisioning.field.certified`],[`translate`,`admin.provisioning.field.model`],[`translate`,`admin.provisioning.field.type`],[1,`cluster`],[`translate`,`admin.provisioning.field.widgets`],[`translate`,`device.byname.greenpower`,1,`badge`,`rounded-pill`,`text-bg-info`,`ms-2`],[`translate`,`admin.provisioning.reset.title`],[`translate`,`admin.provisioning.reset.hint`,1,`hint`]],template:function(o,n){o&1&&(Pu(0,`div`,0),XD(1,`
  `),Pu(2,`section`,1),XD(3,`
    `),Pu(4,`div`,2),XD(5,`
      `),Qu(6,`h2`,3),XD(7,`
      `),Qu(8,`p`,4),XD(9,`

      `),Pu(10,`div`,5),rL(11,`translate`),XD(12,`
        `),Pu(13,`label`,6),XD(14,`
          `),Pu(15,`input`,7),MO(),rI(`ngModelChange`,function(x){return jz(n.mode,x)||(n.mode=x),x}),Mv(),XD(16,`
          `),Pu(17,`span`),XD(18,`
            `),Qu(19,`b`,8),XD(20,`
            `),Qu(21,`span`,9),XD(22,`
          `),Mv(),XD(23,`
        `),Mv(),XD(24,`
        `),Pu(25,`label`,6),XD(26,`
          `),Pu(27,`input`,10),MO(),rI(`ngModelChange`,function(x){return jz(n.mode,x)||(n.mode=x),x}),Mv(),XD(28,`
          `),Pu(29,`span`),XD(30,`
            `),Qu(31,`b`,11),XD(32,`
            `),Qu(33,`span`,12),XD(34,`
          `),Mv(),XD(35,`
        `),Mv(),XD(36,`
        `),DD(37,gn,8,10),Mv(),XD(38,`

      `),Pu(39,`div`,13),XD(40,`
        `),DD(41,vn,14,8)(42,hn,10,4),Mv(),XD(43,`
    `),Mv(),XD(44,`
  `),Mv(),XD(45,`

  `),Pu(46,`section`,14),XD(47,`
    `),Pu(48,`div`,2),XD(49,`
      `),Qu(50,`h2`,15),XD(51,`
      `),Qu(52,`p`,16),XD(53,`

      `),DD(54,bn,8,0)(55,wn,3,0),TD(56,Fn,19,15,null,null,pn),Mv(),XD(58,`
  `),Mv(),XD(59,`
`),Mv(),XD(60,`

`),Pu(61,`section`,17),XD(62,`
  `),Pu(63,`div`,2),XD(64,`
    `),Qu(65,`h2`,18),XD(66,`
    `),Qu(67,`p`,19),XD(68,`
    `),Pu(69,`ng-select`,20),rL(70,`translate`),rL(71,`translate`),MO(),rI(`ngModelChange`,function(x){return jz(n.device,x)||(n.device=x),x}),XD(72,`
      `),SD(73,Rn,3,2,`ng-template`,21),XD(74,`
      `),SD(75,jn,2,2,`ng-template`,22),XD(76,`
    `),Mv(),XD(77,`

    `),DD(78,Wn,15,4),Pu(79,`div`,23),XD(80,`
      `),Pu(81,`div`),XD(82,`
        `),Qu(83,`b`,24),XD(84,`
        `),Qu(85,`span`,25),XD(86,`
      `),Mv(),XD(87,`
      `),Pu(88,`button`,26),tp(`click`,function(){return n.recreateWidgets()}),XD(89),rL(90,`translate`),Mv(),XD(91,`
    `),Mv(),XD(92,`
  `),Mv(),XD(93,`
`),Mv(),XD(94,`
`)),o&2&&(xC(10),Yu(`aria-label`,aL(11,19,`admin.provisioning.pair.title`)),xC(3),UD(`selected`,n.mode===`all`),xC(2),iI(`ngModel`,n.mode),RO(),xC(10),UD(`selected`,n.mode===`router`),xC(2),iI(`ngModel`,n.mode),RO(),xC(10),ID(n.mode===`router`?37:-1),xC(4),ID(n.open?41:42),xC(13),ID(n.open?54:n.joined.length===0?55:-1),xC(2),AD(n.joined),xC(13),xv(`items`,n.paired),iI(`ngModel`,n.device),xv(`searchable`,!0)(`searchFn`,n.searchDevice)(`placeholder`,aL(70,21,`admin.provisioning.paired.placeholder`)),Yu(`aria-label`,aL(71,23,`admin.provisioning.paired.placeholder`)),RO(),xC(9),ID(n.greenPowerDevice?-1:78),xC(10),xv(`disabled`,!n.device),xC(),Fv(`
        `,aL(90,25,`admin.recreate.button`),`
      `))},dependencies:[yp,Ef,Zo$1,bo$1,WS,Lu,Hu,$J,ZJ],styles:[`.provisioning-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1.25rem;align-items:flex-start;margin-bottom:1.25rem}.pair-card[_ngcontent-%COMP%]{flex:1 1 20rem;max-width:28rem}.feed-card[_ngcontent-%COMP%]{flex:999 1 28rem;min-width:0}.card-title[_ngcontent-%COMP%]{margin-bottom:.25rem;font-size:1rem;font-weight:600}.hint[_ngcontent-%COMP%]{display:block;font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.modes[_ngcontent-%COMP%]{display:flex;flex-direction:column;gap:.625rem;margin-top:1rem}.mode[_ngcontent-%COMP%]{display:flex;gap:.625rem;align-items:flex-start;padding:.75rem;cursor:pointer;border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}.mode[_ngcontent-%COMP%]   input[_ngcontent-%COMP%]{flex:none;margin-top:.2rem}.mode.selected[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle);border-color:var(--%NS%bs-primary)}.pair-state[_ngcontent-%COMP%]{margin-top:1rem;padding-top:.875rem;border-top:1px solid var(--%NS%bs-border-color-translucent)}.timer[_ngcontent-%COMP%]{margin:.375rem 0 .5rem;font-size:2.5rem;font-weight:600;font-variant-numeric:tabular-nums;line-height:1}.progress[_ngcontent-%COMP%]{height:.375rem}.actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.875rem}.empty[_ngcontent-%COMP%]{margin:1rem 0 0;color:var(--%NS%bs-secondary-color)}.joined[_ngcontent-%COMP%]{margin-top:.75rem;padding:.75rem .875rem;border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}.joined.waiting[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:center;font-weight:600}.joined-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem .75rem;align-items:center;justify-content:space-between;margin-bottom:.375rem}.facts[_ngcontent-%COMP%]{display:grid;grid-template-columns:max-content auto;gap:.125rem .875rem;margin:0;font-size:.8125rem}.facts[_ngcontent-%COMP%]   dt[_ngcontent-%COMP%]{font-weight:400;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]   dd[_ngcontent-%COMP%]{margin:0;overflow-wrap:anywhere}.cluster[_ngcontent-%COMP%]{display:inline-block;margin:.125rem .25rem .125rem 0;padding:0 .375rem;font-size:.75rem;background-color:var(--%NS%bs-tertiary-bg);border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-sm)}.device-select[_ngcontent-%COMP%]{max-width:30rem;margin:.75rem 0 .25rem}.action-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem;align-items:center;justify-content:space-between;padding:.75rem 0;border-top:1px solid var(--%NS%bs-border-color-translucent)}.action-row[_ngcontent-%COMP%] > div[_ngcontent-%COMP%]{flex:1 1 18rem}.action-row[_ngcontent-%COMP%]:last-child{padding-bottom:0}`],changeDetection:1})}return i$1})();var $n=[`terminal`];var qn=i=>({type:i});var Zn=i=>({channel:i});var Hn=(i,d)=>({command:i,model:d});var Un=i=>({nwk:i});var Jn=(i,d)=>d.ieee;var Qn=(i,d)=>d.Seq;var Yn=(i,d)=>d.Name;function Kn(i,d){i&1&&(XD(0,`
        `),Pu(1,`div`,19),XD(2),rL(3,`translate`),Pu(4,`a`,20),XD(5),rL(6,`translate`),Mv(),XD(7,`
        `),Mv(),XD(8,`
      `)),i&2&&(xC(2),Fv(`
          `,aL(3,2,`admin.gp.proxy.note`),`
          `),xC(3),Lv(aL(6,4,`admin.gp.proxy.link`)))}function Xn(i,d){if(i&1){let t=iz();XD(0,`
              `),Pu(1,`label`,7),XD(2,`
                `),Pu(3,`input`,8),MO(),rI(`ngModelChange`,function(n){Wk(t);let s=ND(2);return jz(s.model,n)||(s.model=n),$k(n)}),Mv(),XD(4,`
                `),Pu(5,`span`),XD(6,`
                  `),Pu(7,`b`),XD(8),Mv(),XD(9,`
                  `),Pu(10,`span`,22),XD(11),Mv(),XD(12,`
                `),Mv(),XD(13,`
              `),Mv(),XD(14,`
            `)}if(i&2){let t=d.$implicit,o=ND(2);xC(),UD(`selected`,o.model===t.Name),xC(2),xv(`value`,t.Name),iI(`ngModel`,o.model),xv(`disabled`,o.open),RO(),xC(5),Lv(o.typeLabel(t)),xC(3),Lv(o.typeHint(t))}}function eo(i,d){if(i&1&&(XD(0,`
          `),Pu(1,`div`,21),XD(2,`
            `),TD(3,Xn,15,7,null,null,Yn),Mv(),XD(5,`
        `)),i&2){let t=ND();xC(3),AD(t.models)}}function to(i,d){if(i&1){let t=iz();XD(0,`
          `),Qu(1,`span`,23),XD(2,`
          `),Pu(3,`div`,24),XD(4),Mv(),XD(5,`
          `),Pu(6,`div`,25),XD(7,`
            `),Qu(8,`div`,26),XD(9,`
          `),Mv(),XD(10,`
          `),Pu(11,`p`,27),XD(12),rL(13,`translate`),Mv(),XD(14,`
          `),Pu(15,`div`,28),XD(16,`
            `),Pu(17,`button`,29),tp(`click`,function(){Wk(t);let n=ND();return $k(n.stop())}),XD(18),rL(19,`translate`),Mv(),XD(20,`
          `),Mv(),XD(21,`
        `)}if(i&2){let t=ND();xC(4),Lv(t.left),xC(2),Yu(`aria-valuenow`,t.progress),xC(2),HD(`width`,t.progress,`%`),xC(4),Lv(sL(13,6,`admin.gp.state.type`,Kz(11,qn,t.pairingAs))),xC(6),Fv(`
              `,aL(19,9,`admin.provisioning.stop.button`),`
            `)}}function io(i,d){i&1&&(XD(0,`
            `),Qu(1,`p`,32),XD(2,`
          `))}function no(i,d){if(i&1){let t=iz();XD(0,`
          `),Qu(1,`span`,30),XD(2,`
          `),Pu(3,`div`,28),XD(4,`
            `),Pu(5,`button`,31),tp(`click`,function(){Wk(t);let n=ND();return $k(n.openPairing())}),XD(6),rL(7,`translate`),Mv(),XD(8,`
          `),Mv(),XD(9,`
          `),DD(10,io,3,0)}if(i&2){let t=ND();xC(5),xv(`disabled`,!t.feed||!t.typePicked),xC(),Fv(`
              `,aL(7,3,`admin.provisioning.open.button`),`
            `),xC(4),ID(t.typePicked?-1:10)}}function oo(i,d){if(i&1&&(XD(0,`
          `),Pu(1,`p`,27),XD(2),rL(3,`translate`),Mv(),XD(4,`
        `)),i&2){let t=ND();xC(2),Lv(sL(3,1,`admin.provisioning.gp.channel`,Kz(4,Zn,t.feed.Channel)))}}function ao(i,d){i&1&&(XD(0,`
        `),Pu(1,`div`,33),XD(2,`
          `),Qu(3,`span`,34),XD(4,`
          `),Qu(5,`span`,35),XD(6,`
        `),Mv(),XD(7,`
      `))}function ro(i,d){i&1&&(XD(0,`
        `),Qu(1,`p`,36),XD(2,`
      `))}function lo(i,d){i&1&&(XD(0,`
            `),Pu(1,`p`,41),XD(2),rL(3,`translate`),Mv(),XD(4,`
          `)),i&2&&(xC(2),Lv(aL(3,1,d)))}function so(i,d){if(i&1&&(XD(0,`
                `),Qu(1,`dt`,45),XD(2,`
                `),Pu(3,`dd`),XD(4),Mv(),XD(5,`
              `)),i&2){let t=ND();xC(4),Lv(t.WidgetList.join(`, `))}}function co(i,d){if(i&1&&(XD(0,`
            `),Pu(1,`dl`,42),XD(2,`
              `),Pu(3,`dt`),XD(4,`IEEE`),Mv(),XD(5,`
              `),Pu(6,`dd`,43),XD(7),Mv(),XD(8,`
              `),Qu(9,`dt`,44),XD(10,`
              `),Pu(11,`dd`),XD(12),Mv(),XD(13,`
              `),DD(14,so,6,1),Mv(),XD(15,`
          `)),i&2){let t=d,o=ND(2);xC(7),Lv(t.IEEE),xC(5),Fv(`Green Power · `,o.deviceType(t)),xC(2),ID(t.WidgetList?.length?14:-1)}}function mo(i,d){if(i&1&&(XD(0,`
        `),Pu(1,`div`,37),XD(2,`
          `),Pu(3,`div`,38),XD(4,`
            `),Pu(5,`div`),XD(6,`
              `),Pu(7,`b`),XD(8),Mv(),XD(9,`
              `),Pu(10,`span`,39),XD(11),Mv(),XD(12,`
            `),Mv(),XD(13,`
            `),Pu(14,`span`,40),XD(15),rL(16,`translate`),Mv(),XD(17,`
          `),Mv(),XD(18,`
          `),DD(19,lo,5,3),DD(20,co,16,3),Mv(),XD(21,`
      `)),i&2){let t,o,n=d.$implicit,s=ND();xC(8),Lv(n.record?.Model||n.srcId),xC(3),Fv(` · `,n.srcId),xC(3),UD(`text-bg-primary`,n.status===`joining`)(`text-bg-success`,n.status===`inDB`)(`text-bg-warning`,n.status===`Unexpected`)(`text-bg-secondary`,n.status===`removed`),xC(),Fv(`
              `,aL(16,13,n.status===`removed`?`admin.gp.status.removed`:`admin.provisioning.status.`+n.status),`
            `),xC(4),ID((t=s.statusHint(n))?19:-1,t),xC(),ID((o=n.record)?20:-1,o)}}function po(i,d){i&1&&(XD(0,`
        `),Pu(1,`div`,46),XD(2),rL(3,`translate`),Mv(),XD(4,`
      `)),i&2&&(xC(2),Lv(aL(3,1,`admin.provisioning.gp.empty`)))}function _o(i,d){if(i&1&&(XD(0,`
            `),Pu(1,`span`,50),XD(2),Mv(),XD(3,`
          `)),i&2){let t=ND().$implicit;xC(2),Lv(t.SrcId)}}function xo(i,d){if(i&1&&(XD(0,`
            `),Pu(1,`span`,51),XD(2),Mv(),XD(3,`
          `)),i&2){let t=ND().$implicit;xC(2),Fv(``,t.Rssi,` dBm`)}}function uo(i,d){if(i&1&&(XD(0,`
            `),Pu(1,`span`,51),XD(2),rL(3,`translate`),Mv(),XD(4,`
          `)),i&2){let t=ND().$implicit;xC(2),Lv(sL(3,1,`admin.provisioning.gp.via`,Kz(4,Un,t.Proxy)))}}function go(i,d){if(i&1&&(XD(0,`
            `),Pu(1,`div`,52),XD(2),rL(3,`translate`),Mv(),XD(4,`
          `)),i&2){let t=ND().$implicit;xC(2),Fv(`→ `,aL(3,1,`admin.provisioning.gp.hint.`+t.Hint))}}function fo(i,d){if(i&1&&(XD(0,`
        `),Pu(1,`div`,47),XD(2,`
          `),Pu(3,`span`,48),XD(4),rL(5,`date`),Mv(),XD(6,`
          `),DD(7,_o,4,1),Pu(8,`span`,49),XD(9),rL(10,`translate`),Mv(),XD(11,`
          `),DD(12,xo,4,1),DD(13,uo,5,6),DD(14,go,5,3),Mv(),XD(15,`
      `)),i&2){let t=d.$implicit,o=ND();xC(),UD(`line-window`,t.Event===`window`)(`line-step`,t.Event!==`heard`&&t.Event!==`window`),xC(3),Lv(sL(5,10,t.Time*1e3,`HH:mm:ss`)),xC(3),ID(t.SrcId?7:-1),xC(2),Lv(sL(10,13,o.eventText(t),Xz(16,Hn,t.CommandName,t.Model))),xC(3),ID(t.Rssi!==null&&t.Rssi!==void 0?12:-1),xC(),ID(t.Proxy?13:-1),xC(),ID(t.Hint?14:-1)}}var Co=2e3;var vo=5;var ho=200;var ti=240;var bo={commissioned:`joining`,widgets:`inDB`,"no-widget":`Unexpected`,removed:`removed`};var ii=(()=>{class i extends p{apiService;toastr;translate;needsProxy=!1;terminal;models=[];model=void 0;feed=null;log=[];joined=[];since=0;ticks=0;firstSeq=null;constructor(t,o,n){super(),this.apiService=t,this.toastr=o,this.translate=n}ngOnInit(){this.apiService.getZgpModels().subscribe(t=>{this.models=t??[]}),this.subs.sink=mn$1(0,Co).pipe(Vt(()=>this.open||this.ticks++%vo===0),Ai$1(()=>this.apiService.getZgpPairing(this.since))).subscribe(t=>{t&&this.receive(t)})}get open(){return this.feed?.Window?.State===`opened`}get left(){return he(this.feed?.Window?.Remaining??0)}get progress(){return Math.min(100,Math.round((this.feed?.Window?.Remaining??0)*100/ti))}get pairingAs(){let t=this.feed?.Model,o=this.models.find(n=>n.Name===t);return o?this.typeLabel(o):this.translate.instant(`admin.gp.type.auto`)}get typePicked(){return this.model!==void 0}openPairing(){this.typePicked&&this.apiService.putZgpPairing(ti,this.model??null).subscribe(()=>{this.toastr.success(this.translate.instant(`admin.gp.opened.notify`)),this.refresh()})}stop(){this.apiService.putZgpPairing(0,null).subscribe(()=>{this.toastr.success(this.translate.instant(`admin.gp.closed.notify`)),this.refresh()})}typeLabel(t){let o=`admin.gp.type.`+t.Name,n=this.translate.instant(o);return n===o?t.Description:n}typeHint(t){let o=`admin.gp.type.`+t.Name+`.hint`,n=this.translate.instant(o);return n===o?t.Widgets.join(`, `):n}eventText(t){switch(t.Event){case`heard`:return t.Encrypted?`admin.provisioning.gp.event.heard.encrypted`:`admin.provisioning.gp.event.heard`;case`window`:return`admin.provisioning.gp.event.window.`+t.State;case`commissioned`:return`admin.provisioning.gp.event.commissioned`+(t.Again?`.again`:``);default:return`admin.provisioning.gp.event.`+t.Event}}deviceType(t){let o=t?.device_id;return typeof o==`number`?`0x`+o.toString(16).padStart(2,`0`):`—`}statusHint(t){return t.status===`removed`||t.status===`inDB`?null:`admin.provisioning.hint.gp.`+t.status}refresh(){this.apiService.getZgpPairing(this.since).subscribe(t=>t&&this.receive(t))}receive(t){if(t.Seq<this.since){this.since=0,this.firstSeq=0;return}this.firstSeq===null&&(this.firstSeq=t.Seq),this.feed=t,t.Events.length&&(this.log=[...this.log,...t.Events].slice(-ho),this.since=t.Seq,t.Events.filter(o=>o.Seq>(this.firstSeq??0)).forEach(o=>this.track(o)),setTimeout(()=>{let o=this.terminal?.nativeElement;o&&(o.scrollTop=o.scrollHeight)}))}track(t){let o=bo[t.Event],n=t.IEEE;if(!o||!n)return;let s=this.joined.find(y=>y.ieee===n);s||(s={ieee:n,srcId:t.SrcId,status:o},this.joined.unshift(s));let x=s;x.status=o,(o===`inDB`||o===`Unexpected`)&&this.apiService.getRawZgpDevice(n).subscribe(y=>x.record=y?.IEEE?y:void 0)}static ɵfac=function(o){return new(o||i)(He$1(ete),He$1(sx),He$1(no$1))};static ɵcmp=$u({type:i,selectors:[[`app-admin-green-power`]],viewQuery:function(o,n){if(o&1&&OD($n,5),o&2){let s;Ov(s=_v())&&(n.terminal=s.first)}},inputs:{needsProxy:`needsProxy`},standalone:!1,features:[wD],decls:68,vars:14,consts:[[`terminal`,``],[1,`provisioning-row`],[1,`card`,`pair-card`],[1,`card-body`],[`translate`,`admin.gp.pair.title`,1,`card-title`],[`translate`,`admin.gp.pair.subtitle`,1,`hint`],[`role`,`radiogroup`,1,`modes`],[1,`mode`],[`type`,`radio`,`name`,`gp-type`,1,`form-check-input`,3,`ngModelChange`,`value`,`ngModel`,`disabled`],[`translate`,`admin.gp.type.auto`],[`translate`,`admin.gp.type.auto.hint`,1,`hint`],[1,`pair-state`],[1,`card`,`feed-card`],[`translate`,`admin.provisioning.joined.title`,1,`card-title`],[`translate`,`admin.gp.joined.subtitle`,1,`hint`],[1,`card`],[`translate`,`admin.gp.log.title`,1,`card-title`],[`translate`,`admin.provisioning.gp.subtitle`,1,`hint`],[`role`,`log`,`aria-live`,`polite`,1,`terminal`,`font-monospace`],[`role`,`note`,1,`alert`,`alert-info`,`small`],[`href`,`https://zigbeefordomoticz.github.io/wiki/en-eng/HowTo_Pair-Green-Power-device#with-a-texas-instruments-z-stack-coordinator`,`target`,`_blank`,`rel`,`noopener`],[1,`type-list`],[1,`hint`],[`translate`,`admin.provisioning.gp.window.opened`,1,`badge`,`rounded-pill`,`text-bg-success`],[`aria-live`,`polite`,1,`timer`],[`role`,`progressbar`,`aria-valuemin`,`0`,`aria-valuemax`,`100`,1,`progress`],[1,`progress-bar`,`bg-success`],[1,`hint`,`mt-2`],[1,`actions`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`],[`translate`,`admin.provisioning.gp.window.closed`,1,`badge`,`rounded-pill`,`text-bg-light`,`border`],[`type`,`button`,1,`btn`,`btn-success`,3,`click`,`disabled`],[`translate`,`admin.gp.type.choose`,1,`hint`,`mt-2`],[1,`joined`,`waiting`],[`aria-hidden`,`true`,1,`spinner-grow`,`spinner-grow-sm`,`text-primary`],[`translate`,`admin.provisioning.joined.waiting`],[`translate`,`admin.provisioning.joined.empty`,1,`empty`],[1,`joined`],[1,`joined-head`],[1,`font-monospace`,`text-body-secondary`],[1,`badge`,`rounded-pill`],[1,`hint`,`mb-1`],[1,`facts`],[1,`font-monospace`],[`translate`,`admin.provisioning.field.type`],[`translate`,`admin.provisioning.field.widgets`],[1,`line`,`muted`],[1,`line`],[1,`time`],[1,`text`],[1,`src`],[1,`muted`],[1,`hint-line`]],template:function(o,n){if(o&1){let s=iz();Pu(0,`div`,1),XD(1,`
  `),Pu(2,`section`,2),XD(3,`
    `),Pu(4,`div`,3),XD(5,`
      `),Qu(6,`h2`,4),XD(7,`
      `),Qu(8,`p`,5),XD(9,`
      `),DD(10,Kn,9,6),Pu(11,`div`,6),rL(12,`translate`),XD(13,`
        `),Pu(14,`label`,7),XD(15,`
          `),Pu(16,`input`,8),MO(),rI(`ngModelChange`,function(y){return Wk(s),jz(n.model,y)||(n.model=y),$k(y)}),Mv(),XD(17,`
          `),Pu(18,`span`),XD(19,`
            `),Qu(20,`b`,9),XD(21,`
            `),Qu(22,`span`,10),XD(23,`
          `),Mv(),XD(24,`
        `),Mv(),XD(25,`
        `),DD(26,eo,6,0),Mv(),XD(27,`

      `),Pu(28,`div`,11),XD(29,`
        `),DD(30,to,22,13)(31,no,11,5),DD(32,oo,5,6),Mv(),XD(33,`
    `),Mv(),XD(34,`
  `),Mv(),XD(35,`

  `),Pu(36,`section`,12),XD(37,`
    `),Pu(38,`div`,3),XD(39,`
      `),Qu(40,`h2`,13),XD(41,`
      `),Qu(42,`p`,14),XD(43,`

      `),DD(44,ao,8,0)(45,ro,3,0),TD(46,mo,22,15,null,null,Jn),Mv(),XD(48,`
  `),Mv(),XD(49,`
`),Mv(),XD(50,`

`),Pu(51,`section`,15),XD(52,`
  `),Pu(53,`div`,3),XD(54,`
    `),Qu(55,`h2`,16),XD(56,`
    `),Qu(57,`p`,17),XD(58,`
    `),Pu(59,`div`,18,0),XD(61,`
      `),DD(62,po,5,3),TD(63,fo,16,19,null,null,Qn),Mv(),XD(65,`
  `),Mv(),XD(66,`
`),Mv(),XD(67,`
`)}o&2&&(xC(10),ID(n.needsProxy?10:-1),xC(),Yu(`aria-label`,aL(12,12,`admin.gp.type.title`)),xC(3),UD(`selected`,n.model===null),xC(2),xv(`value`,null),iI(`ngModel`,n.model),xv(`disabled`,n.open),RO(),xC(10),ID(n.models.length?26:-1),xC(4),ID(n.open?30:31),xC(2),ID(n.feed?.Channel?32:-1),xC(12),ID(n.open?44:n.joined.length===0?45:-1),xC(2),AD(n.joined),xC(16),ID(n.log.length===0?62:-1),xC(),AD(n.log))},dependencies:[yp,Ef,Zo$1,bo$1,$J,T1,ZJ],styles:[`.provisioning-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1.25rem;align-items:flex-start;margin-bottom:1.25rem}.pair-card[_ngcontent-%COMP%]{flex:1 1 20rem;max-width:28rem}.feed-card[_ngcontent-%COMP%]{flex:999 1 28rem;min-width:0}.card-title[_ngcontent-%COMP%]{margin-bottom:.25rem;font-size:1rem;font-weight:600}.hint[_ngcontent-%COMP%]{display:block;font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.modes[_ngcontent-%COMP%]{display:flex;flex-direction:column;gap:.625rem;margin-top:1rem}.mode[_ngcontent-%COMP%]{display:flex;gap:.625rem;align-items:flex-start;padding:.75rem;cursor:pointer;border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}.mode[_ngcontent-%COMP%]   input[_ngcontent-%COMP%]{flex:none;margin-top:.2rem}.mode.selected[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle);border-color:var(--%NS%bs-primary)}.pair-state[_ngcontent-%COMP%]{margin-top:1rem;padding-top:.875rem;border-top:1px solid var(--%NS%bs-border-color-translucent)}.timer[_ngcontent-%COMP%]{margin:.375rem 0 .5rem;font-size:2.5rem;font-weight:600;font-variant-numeric:tabular-nums;line-height:1}.progress[_ngcontent-%COMP%]{height:.375rem}.actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.875rem}.empty[_ngcontent-%COMP%]{margin:1rem 0 0;color:var(--%NS%bs-secondary-color)}.joined[_ngcontent-%COMP%]{margin-top:.75rem;padding:.75rem .875rem;border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}.joined.waiting[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:center;font-weight:600}.joined-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem .75rem;align-items:center;justify-content:space-between;margin-bottom:.375rem}.facts[_ngcontent-%COMP%]{display:grid;grid-template-columns:max-content auto;gap:.125rem .875rem;margin:0;font-size:.8125rem}.facts[_ngcontent-%COMP%]   dt[_ngcontent-%COMP%]{font-weight:400;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]   dd[_ngcontent-%COMP%]{margin:0;overflow-wrap:anywhere}.cluster[_ngcontent-%COMP%]{display:inline-block;margin:.125rem .25rem .125rem 0;padding:0 .375rem;font-size:.75rem;background-color:var(--%NS%bs-tertiary-bg);border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-sm)}.device-select[_ngcontent-%COMP%]{max-width:30rem;margin:.75rem 0 .25rem}.action-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem;align-items:center;justify-content:space-between;padding:.75rem 0;border-top:1px solid var(--%NS%bs-border-color-translucent)}.action-row[_ngcontent-%COMP%] > div[_ngcontent-%COMP%]{flex:1 1 18rem}.action-row[_ngcontent-%COMP%]:last-child{padding-bottom:0}`,`.terminal[_ngcontent-%COMP%]{height:22rem;margin-top:.75rem;padding:.75rem 1rem;overflow-y:auto;font-size:.8125rem;line-height:1.5;color:#d4d4d4;background-color:#0b0b0b;border-radius:var(--%NS%bs-border-radius-lg)}.line[_ngcontent-%COMP%]{overflow-wrap:anywhere}.line[_ngcontent-%COMP%] > span[_ngcontent-%COMP%] + span[_ngcontent-%COMP%]{margin-left:.75rem}.time[_ngcontent-%COMP%]{color:#7a7a7a}.src[_ngcontent-%COMP%]{color:#4fc1ff}.text[_ngcontent-%COMP%]{color:#e6e6e6}.line-window[_ngcontent-%COMP%]   .text[_ngcontent-%COMP%]{color:#c586c0}.line-step[_ngcontent-%COMP%]   .text[_ngcontent-%COMP%]{font-weight:600;color:#6adc6a}.muted[_ngcontent-%COMP%]{color:#8a8a8a}.hint-line[_ngcontent-%COMP%]{padding-left:5.25rem;color:#e5c07b}.type-list[_ngcontent-%COMP%]{display:flex;flex-direction:column;gap:.625rem;max-height:19rem;padding-right:.25rem;overflow-y:auto;overscroll-behavior:contain}`],changeDetection:1})}return i})();var So=i=>({count:i});var yo=()=>[`all`,`nogroup`,`selected`];var Eo=(i,d)=>d.nwkId;var To=(i,d)=>d._ID+d.Ep;function Po(i,d){i&1&&(XD(0,`
  `),Pu(1,`div`,0),XD(2,`
    `),Qu(3,`b`,1),XD(4,`
    `),Qu(5,`div`,2),XD(6,`
  `),Mv(),XD(7,`
`))}function Io(i,d){i&1&&(XD(0,`
  `),Pu(1,`div`,3),XD(2,`
    `),Pu(3,`div`),XD(4,`
      `),Qu(5,`b`,4),XD(6,`
      `),Qu(7,`div`,5),XD(8,`
    `),Mv(),XD(9,`
    `),Pu(10,`a`,6),XD(11),rL(12,`translate`),Mv(),XD(13,`
  `),Mv(),XD(14,`
`)),i&2&&(xC(11),Lv(aL(12,1,`admin.groups.off.link`)))}function ko(i,d){if(i&1){let t=iz();XD(0,`
          `),Pu(1,`button`,29),tp(`click`,function(){let n=Wk(t).$implicit,s=ND(2);return $k(s.filter=n)}),XD(2),rL(3,`translate`),Mv(),XD(4,`
        `)}if(i&2){let t=d.$implicit,o=ND(2);xC(),UD(`active`,o.filter===t),Yu(`aria-pressed`,o.filter===t),xC(),Fv(`
            `,aL(3,4,`admin.groups.filter.`+t),`
          `)}}function Mo(i,d){i&1&&(XD(0,`
        `),Pu(1,`span`,30),XD(2,`
          `),Qu(3,`span`,31),XD(4),rL(5,`translate`),Mv(),XD(6,`
      `)),i&2&&(xC(4),Fv(`
          `,aL(5,1,`admin.groups.scanning`),`
        `))}function Oo(i,d){if(i&1&&(XD(0,`
                  `),Pu(1,`span`,36),XD(2),Mv(),XD(3,`
                `)),i&2){let t=ND().$implicit;xC(2),Lv(t.model)}}function No(i,d){if(i&1&&(XD(0,`
                  `),Pu(1,`span`,36),XD(2),Mv(),XD(3,`
                `)),i&2){let t=d.$implicit;xC(2),QD(``,t.Name,` · ep `,t.Ep)}}function Bo(i,d){if(i&1&&(XD(0,`
                  `),Pu(1,`span`,37),XD(2),Mv(),XD(3,`
                `)),i&2){let t=d.$implicit;xC(2),Lv(t)}}function Fo(i,d){i&1&&(XD(0,`
                  `),Qu(1,`span`,38),XD(2,`
                `))}function Vo(i,d){if(i&1){let t=iz();XD(0,`
            `),Pu(1,`tr`,32),tp(`click`,function(){let n=Wk(t).$implicit,s=ND(2);return $k(s.toggle(n.nwkId))}),XD(2,`
              `),Pu(3,`td`,21),XD(4,`
                `),Pu(5,`input`,33),tp(`click`,function(n){return n.stopPropagation()})(`change`,function(){let n=Wk(t).$implicit,s=ND(2);return $k(s.toggle(n.nwkId))}),Mv(),XD(6,`
              `),Mv(),XD(7,`
              `),Pu(8,`td`),XD(9,`
                `),Pu(10,`b`),XD(11),Mv(),XD(12,`
                `),DD(13,Oo,4,1),Mv(),XD(14,`
              `),Pu(15,`td`,34),XD(16),Mv(),XD(17,`
              `),Pu(18,`td`,35),XD(19,`
                `),TD(20,No,4,2,null,null,To),Mv(),XD(22,`
              `),Pu(23,`td`),XD(24,`
                `),TD(25,Bo,4,1,null,null,Y_,!1,Fo,3,0),Mv(),XD(28,`
              `),Pu(29,`td`,35),XD(30,`
                `),Pu(31,`span`,36),XD(32),rL(33,`date`),Mv(),XD(34,`
              `),Mv(),XD(35,`
            `),Mv(),XD(36,`
          `)}if(i&2){let t=d.$implicit,o=ND(2);xC(),UD(`selected`,o.selected.has(t.nwkId)),xC(4),xv(`checked`,o.selected.has(t.nwkId)),Yu(`aria-label`,t.name),xC(6),Lv(t.name),xC(2),ID(t.model?13:-1),xC(3),Lv(t.nwkId),xC(4),AD(t.widgets),xC(5),AD(t.groups),xC(7),Lv(t.asked?sL(33,9,t.asked,`HH:mm`):`—`)}}function Ao(i,d){i&1&&(XD(0,`
              `),Pu(1,`tr`),XD(2,`
                `),Qu(3,`td`,39),XD(4,`
              `),Mv(),XD(5,`
            `))}function Do(i,d){if(i&1&&(XD(0,`
            `),DD(1,Ao,6,0)),i&2){let t=ND(2);xC(),ID(t.loaded?1:-1)}}function Ro(i,d){if(i&1){let t=iz();XD(0,`
  `),Pu(1,`section`,7),XD(2,`
    `),Pu(3,`div`,8),XD(4,`
      `),Pu(5,`div`),XD(6,`
        `),Qu(7,`h2`,9),XD(8,`
        `),Pu(9,`p`,10),XD(10),rL(11,`translate`),Pu(12,`a`,11),XD(13),rL(14,`translate`),Mv(),XD(15,`
        `),Mv(),XD(16,`
      `),Mv(),XD(17,`
      `),Pu(18,`div`,12),XD(19,`
        `),Pu(20,`button`,13),tp(`click`,function(){Wk(t);let n=ND();return $k(n.scanAll())}),XD(21),rL(22,`translate`),Mv(),XD(23,`
        `),Pu(24,`button`,14),tp(`click`,function(){Wk(t);let n=ND();return $k(n.scanSelected())}),XD(25),rL(26,`translate`),Mv(),XD(27,`
      `),Mv(),XD(28,`
    `),Mv(),XD(29,`

    `),Pu(30,`div`,15),XD(31,`
      `),Pu(32,`input`,16),rL(33,`translate`),rL(34,`translate`),MO(),rI(`ngModelChange`,function(n){Wk(t);let s=ND();return jz(s.search,n)||(s.search=n),$k(n)}),Mv(),XD(35,`
      `),Pu(36,`div`,17),XD(37,`
        `),TD(38,ko,5,6,null,null,Y_),Mv(),XD(40,`
      `),DD(41,Mo,7,3),Pu(42,`button`,18),tp(`click`,function(){Wk(t);let n=ND();return $k(n.refresh())}),XD(43),rL(44,`translate`),Mv(),XD(45,`
    `),Mv(),XD(46,`

    `),Pu(47,`div`,19),XD(48,`
      `),Pu(49,`table`,20),XD(50,`
        `),Pu(51,`thead`),XD(52,`
          `),Pu(53,`tr`),XD(54,`
            `),Pu(55,`th`,21),XD(56,`
              `),Pu(57,`input`,22),rL(58,`translate`),tp(`change`,function(){Wk(t);let n=ND();return $k(n.toggleShown())}),Mv(),XD(59,`
            `),Mv(),XD(60,`
            `),Qu(61,`th`,23),XD(62,`
            `),Qu(63,`th`,24),XD(64,`
            `),Qu(65,`th`,25),XD(66,`
            `),Qu(67,`th`,26),XD(68,`
            `),Qu(69,`th`,27),XD(70,`
          `),Mv(),XD(71,`
        `),Mv(),XD(72,`
        `),Pu(73,`tbody`),XD(74,`
          `),TD(75,Vo,37,12,null,null,Eo,!1,Do,2,1),Mv(),XD(78,`
      `),Mv(),XD(79,`
    `),Mv(),XD(80,`
    `),Qu(81,`p`,28),XD(82,`
  `),Mv(),XD(83,`
`)}if(i&2){let t=ND();xC(10),Fv(`
          `,aL(11,14,`admin.groups.subtitle`),`
          `),xC(3),Lv(aL(14,16,`admin.groups.subtitle.link`)),xC(7),xv(`disabled`,!t.rows.length),xC(),Fv(`
          `,aL(22,18,`admin.groups.scan.all`),`
        `),xC(3),xv(`disabled`,!t.selected.size),xC(),Fv(`
          `,sL(26,20,`admin.groups.scan.selected`,Kz(31,So,t.selected.size)),`
        `),xC(7),iI(`ngModel`,t.search),xv(`placeholder`,aL(33,23,`admin.groups.search`)),Yu(`aria-label`,aL(34,25,`admin.groups.search`)),RO(),xC(6),AD(Zz(33,yo)),xC(3),ID(t.scanning?41:-1),xC(2),Fv(`
        `,aL(44,27,`admin.groups.refresh`),`
      `),xC(14),xv(`checked`,t.allShownSelected),Yu(`aria-label`,aL(58,29,`admin.groups.select.all`)),xC(18),AD(t.shown)}}var ni=5e3;var Lo=`0000`;var oi=(()=>{class i extends p{apiService;headerService;toastr;translate;rows=[];loaded=!1;enabled=!0;starting=!1;scanning=!1;selected=/* @__PURE__ */ new Set;search=``;filter=`all`;polling=null;constructor(t,o,n,s){super(),this.apiService=t,this.headerService=o,this.toastr=n,this.translate=s}ngOnInit(){this.apiService.getPluginhealth().subscribe(t=>{this.starting=t?.GroupStatus===`Starting`,this.enabled=t?.GroupStatus!==void 0&&!this.starting,this.scanning=t?.GroupStatus===`scan`,this.enabled?(this.load(),this.scanning&&this.follow()):this.loaded=!0})}ngOnDestroy(){this.polling?.unsubscribe(),super.ngOnDestroy()}get shown(){let t=this.search.trim().toLowerCase();return this.rows.filter(o=>this.filter===`nogroup`&&o.groups.length>0||this.filter===`selected`&&!this.selected.has(o.nwkId)?!1:!t||[o.name,o.model,o.nwkId].some(n=>n?.toLowerCase().includes(t)))}get allShownSelected(){let t=this.shown;return t.length>0&&t.every(o=>this.selected.has(o.nwkId))}toggle(t){this.selected.has(t)?this.selected.delete(t):this.selected.add(t)}toggleShown(){let t=!this.allShownSelected;this.shown.forEach(o=>t?this.selected.add(o.nwkId):this.selected.delete(o.nwkId))}scanAll(){this.apiService.getRescanGroup().subscribe(()=>{this.started(this.rows.map(t=>t.nwkId)),this.apiService.getRestartNeeded().subscribe(t=>{t?.RestartNeeded===1&&this.headerService.setRestart(!0)})})}scanSelected(){let t=[...this.selected];this.apiService.putScanDeviceForGrp(t).subscribe(()=>this.started(t))}refresh(){this.apiService.getZGroups().subscribe(t=>this.applyGroups(t))}started(t){this.toastr.success(this.translate.instant(`api.global.succes.scanlaunched.notify`));let o=/* @__PURE__ */ new Date;this.rows.filter(n=>t.includes(n.nwkId)).forEach(n=>n.asked=o),this.scanning=!0,this.follow()}follow(){this.polling||(this.polling=mn$1(ni,ni).pipe(Ai$1(()=>this.apiService.getPluginhealth())).subscribe(t=>{this.scanning=t?.GroupStatus===`scan`,this.scanning||(this.polling?.unsubscribe(),this.polling=null,this.refresh())}))}load(){Ls([this.apiService.getZGroupDevicesAvalaible(),this.apiService.getZDeviceName(),this.apiService.getZGroups()]).subscribe(([t,o,n])=>{this.rows=(t??[]).filter(s=>s._NwkId!==Lo).map(s=>{let x=(o??[]).find(y=>y._NwkId===s._NwkId);return{nwkId:s._NwkId,name:x?.ZDeviceName||s.WidgetList?.[0]?.ZDeviceName||s._NwkId,model:x?.Model||``,widgets:s.WidgetList??[],groups:[]}}).sort((s,x)=>s.name.localeCompare(x.name)),this.applyGroups(n),this.loaded=!0})}applyGroups(t){let o=Array.isArray(t)?t:[];this.rows.forEach(n=>{n.groups=o.filter(s=>(s.Devices??[]).some(x=>x._NwkId===n.nwkId)).map(s=>s.GroupName||s._GroupId)})}static ɵfac=function(o){return new(o||i)(He$1(ete),He$1(R),He$1(sx),He$1(no$1))};static ɵcmp=$u({type:i,selectors:[[`app-admin-groups`]],standalone:!1,features:[wD],decls:3,vars:1,consts:[[`role`,`status`,1,`alert`,`alert-info`],[`translate`,`admin.groups.starting.title`],[`translate`,`admin.groups.starting.text`],[`role`,`status`,1,`alert`,`alert-warning`,`d-flex`,`flex-wrap`,`gap-2`,`align-items-center`,`justify-content-between`],[`translate`,`admin.groups.off.title`],[`translate`,`admin.groups.off.text`],[`routerLink`,`/settings`,1,`btn`,`btn-outline-dark`],[1,`card`],[1,`card-header-row`],[`translate`,`admin.groups.title`,1,`card-title`],[1,`hint`],[`routerLink`,`/group`],[1,`actions`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`,`disabled`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`,`disabled`],[1,`toolbar`],[`type`,`search`,1,`form-control`,`search`,3,`ngModelChange`,`ngModel`,`placeholder`],[`role`,`group`,1,`chips`],[`type`,`button`,1,`btn`,`btn-sm`,`btn-link`,`ms-auto`,3,`click`],[1,`table-responsive`],[1,`table`,`table-hover`,`align-middle`,`mb-0`],[1,`check`],[`type`,`checkbox`,1,`form-check-input`,3,`change`,`checked`],[`translate`,`admin.groups.col.device`],[`translate`,`admin.groups.col.nwkid`],[`translate`,`admin.groups.col.widgets`,1,`d-none`,`d-md-table-cell`],[`translate`,`admin.groups.col.member`],[`translate`,`admin.groups.col.asked`,1,`d-none`,`d-md-table-cell`],[`translate`,`admin.groups.hint`,1,`hint`,`foot`],[`type`,`button`,1,`chip`,3,`click`],[`role`,`status`,1,`scan-state`],[`aria-hidden`,`true`,1,`spinner-border`,`spinner-border-sm`,`text-primary`],[3,`click`],[`type`,`checkbox`,1,`form-check-input`,3,`click`,`change`,`checked`],[1,`font-monospace`],[1,`d-none`,`d-md-table-cell`],[1,`sub`],[1,`group`],[`translate`,`admin.groups.nogroup`,1,`sub`],[`colspan`,`6`,`translate`,`admin.groups.empty`,1,`py-3`,`text-body-secondary`]],template:function(o,n){o&1&&DD(0,Po,8,0)(1,Io,15,3)(2,Ro,84,34),o&2&&ID(n.starting?0:n.enabled?2:1)},dependencies:[wh,yp,Zo$1,bo$1,$J,T1,ZJ],styles:[`.card-header-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem 1rem;align-items:center;justify-content:space-between;padding:1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.card-title[_ngcontent-%COMP%]{margin-bottom:.25rem;font-size:1rem;font-weight:600}.hint[_ngcontent-%COMP%]{margin:0;font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem}.toolbar[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.625rem 1rem;align-items:center;padding:.75rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.search[_ngcontent-%COMP%]{flex:1 1 16rem;max-width:24rem}.chips[_ngcontent-%COMP%]{display:inline-flex;flex-wrap:wrap;gap:.375rem}.chip[_ngcontent-%COMP%]{min-height:2rem;padding:.25rem .75rem;font-size:.8125rem;color:var(--%NS%bs-body-color);background-color:var(--%NS%bs-body-bg);border:1px solid var(--%NS%bs-border-color);border-radius:999px}.chip.active[_ngcontent-%COMP%]{color:var(--%NS%bs-body-bg);background-color:var(--%NS%bs-emphasis-color);border-color:var(--%NS%bs-emphasis-color)}.scan-state[_ngcontent-%COMP%]{display:inline-flex;gap:.375rem;align-items:center;font-size:.8125rem}th[_ngcontent-%COMP%]{font-size:.75rem;font-weight:600;color:var(--%NS%bs-secondary-color);text-transform:uppercase;letter-spacing:.04em;white-space:nowrap}td[_ngcontent-%COMP%], th[_ngcontent-%COMP%]{padding:.5rem .75rem}tbody[_ngcontent-%COMP%]   tr[_ngcontent-%COMP%]{cursor:pointer}tr.selected[_ngcontent-%COMP%]   td[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle)}.check[_ngcontent-%COMP%]{width:2.5rem}.sub[_ngcontent-%COMP%]{display:block;font-size:.75rem;color:var(--%NS%bs-secondary-color)}.group[_ngcontent-%COMP%]{display:inline-block;margin:.0625rem .25rem .0625rem 0;padding:0 .375rem;font-size:.75rem;background-color:var(--%NS%bs-tertiary-bg);border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-sm)}.foot[_ngcontent-%COMP%]{padding:.75rem 1rem}`],changeDetection:1})}return i})();var we=i=>({channel:i});var Wo=(i,d)=>({date:i,count:d});var zo=()=>({view:`interference`});var ai=(i,d)=>d.channel;var Go=(i,d)=>d.start;function $o(i,d){if(i&1){let t=iz();XD(0,`
      `),Pu(1,`section`,4),XD(2,`
        `),Pu(3,`div`,5),XD(4,`
          `),Qu(5,`h2`,26),XD(6,`
          `),Pu(7,`div`,27),XD(8,`
            `),Qu(9,`span`,28),XD(10,`
            `),Pu(11,`button`,29),tp(`click`,function(){Wk(t);let n=ND();return $k(n.softReset())}),XD(12),rL(13,`translate`),Mv(),XD(14,`
          `),Mv(),XD(15,`
        `),Mv(),XD(16,`
      `),Mv(),XD(17,`
    `)}i&2&&(xC(12),Fv(`
              `,aL(13,1,`admin.coord.reset.button`),`
            `))}function qo(i,d){if(i&1&&(XD(0,`
            `),Pu(1,`div`,33),XD(2,`
              `),Pu(3,`span`,34),XD(4),Mv(),XD(5,`
              `),Qu(6,`div`,35),XD(7,`
            `),Mv(),XD(8,`
          `)),i&2){let t=d.$implicit,o=ND(2);xC(4),Lv(t.level??``),xC(2),HD(`height`,t.height,`%`),UD(`current`,t.channel===o.channel)(`selected`,t.channel===o.selected)}}function Zo(i,d){if(i&1&&(XD(0,`
        `),Pu(1,`p`,30),XD(2),rL(3,`date`),rL(4,`translate`),Mv(),XD(5,`
        `),Nv(6,31),XD(7,`
        `),Pu(8,`div`,32),XD(9,`
          `),TD(10,qo,9,7,null,null,ai),Mv(),XD(12,`
      `)),i&2){let t=ND(),o=lz(96);xC(2),Fv(`
          `,sL(4,5,`admin.coord.channel.energy`,Xz(8,Wo,t.scanTime===null?null:sL(3,2,t.scanTime*1e3,`dd/MM/yyyy HH:mm`),t.scanRouters)),`
        `),xC(4),xv(`ngTemplateOutlet`,o),xC(4),AD(t.bars)}}function Ho(i,d){if(i&1&&(XD(0,`
        `),Pu(1,`p`,30),XD(2),rL(3,`translate`),Pu(4,`a`,36),XD(5),rL(6,`translate`),rL(7,`translate`),Mv(),XD(8,`
        `),Mv(),XD(9,`
        `),Nv(10,31),XD(11,`
      `)),i&2){ND();let t=lz(96);xC(2),Fv(`
          `,aL(3,5,`admin.coord.channel.noscan`),`
          `),xC(2),xv(`queryParams`,Zz(11,zo)),xC(),QD(``,aL(6,7,`network`),` › `,aL(7,9,`network.energy`)),xC(5),xv(`ngTemplateOutlet`,t)}}function Uo(i,d){if(i&1){let t=iz();XD(0,`
          `),Pu(1,`button`,37),tp(`click`,function(){let n=Wk(t).$implicit,s=ND();return $k(s.select(n.channel))}),XD(2),Mv(),XD(3,`
        `)}if(i&2){let t=d.$implicit,o=ND();xC(),UD(`current`,t.channel===o.channel)(`selected`,t.channel===o.selected)(`clear`,o.wifi.isClear(t.channel)),xv(`title`,o.levelLabel(t))(`disabled`,t.channel===o.channel),Yu(`aria-pressed`,t.channel===o.selected)(`aria-label`,o.levelLabel(t)),xC(),Fv(`
            `,t.channel,`
          `)}}function Jo(i,d){if(i&1&&(XD(0,`
          `),Pu(1,`span`),Qu(2,`i`,38),XD(3),rL(4,`translate`),Mv(),XD(5,`
        `)),i&2){let t=ND();xC(3),Lv(sL(4,1,`admin.coord.channel.selected`,Kz(4,we,t.selected)))}}function Qo(i,d){if(i&1){let t=iz();XD(0,`
          `),Pu(1,`button`,29),tp(`click`,function(){Wk(t);let n=ND();return $k(n.selected=null)}),XD(2),rL(3,`translate`),Mv(),XD(4,`
        `)}i&2&&(xC(2),Fv(`
            `,aL(3,1,`admin.coord.channel.cancel`),`
          `))}function Yo(i,d){if(i&1&&(XD(0),rL(1,`translate`)),i&2){let t=ND().$implicit;Fv(`
            `,sL(1,1,t.mine?`wifi.overlap.band.mine`:`wifi.overlap.wifi`,Kz(4,we,t.channel)),`
          `)}}function Ko(i,d){if(i&1&&(XD(0,`
        `),Pu(1,`span`),XD(2,`
          `),DD(3,Yo,2,6),Mv(),XD(4,`
      `)),i&2){let t=d.$implicit;xC(),HD(`flex`,t.span+` `+t.span+` `+(t.span-1)*.375+`rem`),UD(`wifi-band`,t.channel!==null)(`mine`,t.mine),xC(2),ID(t.channel!==null?3:-1)}}function Xo(i,d){if(i&1&&(XD(0,`
    `),Pu(1,`div`,39),XD(2,`
      `),TD(3,Ko,5,7,null,null,Go),Mv(),XD(5,`
  `)),i&2){let t=d.$implicit;xC(3),AD(t)}}function ea(i,d){if(i&1&&(XD(0,`
  `),TD(1,Xo,6,0,null,null,X_)),i&2){let t=ND();xC(),AD(t.wifi.rows)}}function ta(i,d){if(i&1){let t=iz();XD(0,`
  `),Pu(1,`div`,40),XD(2,`
    `),Pu(3,`h4`,41),XD(4),rL(5,`translate`),Mv(),XD(6,`
    `),Pu(7,`button`,42),tp(`click`,function(){let n=Wk(t).$implicit;return $k(n.dismiss(`cross`))}),Mv(),XD(8,`
  `),Mv(),XD(9,`
  `),Qu(10,`div`,43),XD(11,`
  `),Pu(12,`div`,44),XD(13,`
    `),Pu(14,`button`,45),tp(`click`,function(){let n=Wk(t).$implicit;return $k(n.dismiss(`cancel`))}),Mv(),XD(15,`
    `),Pu(16,`button`,46),tp(`click`,function(){let n=Wk(t).$implicit;return $k(n.close(`change`))}),XD(17),rL(18,`translate`),Mv(),XD(19,`
  `),Mv(),XD(20,`
`)}if(i&2){let t=ND();xC(4),Fv(`
      `,sL(5,2,`admin.coord.channel.confirm.title`,Kz(8,we,t.selected)),`
    `),xC(13),Fv(`
      `,sL(18,5,`admin.coord.channel.button`,Kz(10,we,t.selected)),`
    `)}}var it=Array.from({length:16},(i,d)=>11+d);var ri=(()=>{class i{apiService;modalService;toastr;translate;wifi;plugin;coordinator;channel=null;selected=null;bars=it.map(t=>({channel:t,level:null,height:0}));scanTime=null;scanRouters=0;constructor(t,o,n,s,x){this.apiService=t,this.modalService=o,this.toastr=n,this.translate=s,this.wifi=x}get coordinatorName(){return m(this.coordinator,this.plugin)||`—`}ngOnInit(){this.apiService.getPlugin().subscribe(t=>this.plugin=t),this.apiService.getCoordinator().subscribe(t=>{this.coordinator=t,this.channel=d(t)}),this.apiService.getNwkStats().pipe(At(t=>{let o=(t??[]).map(Number).filter(n=>!isNaN(n)).sort((n,s)=>s-n)[0];return o===void 0?ge(null):(this.scanTime=o,this.apiService.getNwkStatsByTimeStamp(String(o)))}),X(()=>ge(null))).subscribe(t=>this.applyEnergy(t))}get hasEnergy(){return this.bars.some(t=>t.level!==null)}get canSoftReset(){return this.plugin!==void 0&&!this.plugin.Zigpy}select(t){this.selected=t===this.channel?null:t}confirmChannel(t){this.modalService.open(t,{ariaLabelledBy:`channel-title`}).result.then(()=>this.changeChannel(),()=>{})}softReset(){this.apiService.getSwReset().subscribe(()=>this.toastr.success(this.translate.instant(`admin.coordinator.swreset.notify`)))}levelLabel(t){return t.level===null?String(t.channel):this.translate.instant(`admin.coord.channel.level`,{channel:t.channel,level:t.level})}changeChannel(){let t=this.selected;t!==null&&this.apiService.putChangeChannel(t).subscribe(()=>{this.toastr.success(this.translate.instant(`admin.coordinator.switchchannel.notify`)),this.selected=null})}applyEnergy(t){let o=Array.isArray(t)?t.filter(x=>Array.isArray(x?.Channels)):[];if(this.scanRouters=o.length,!o.length)return;let n=it.map(x=>{let y=o.map(R=>R.Channels.find(G=>Number(G.Channel)===x)?.Level).filter(R=>R!=null).map(Number);return y.length?Math.round(y.reduce((R,G)=>R+G,0)/y.length):null}),s=Math.max(1,...n.filter(x=>x!==null));this.bars=it.map((x,y)=>({channel:x,level:n[y],height:n[y]===null?0:Math.max(4,Math.round(n[y]*100/s))}))}static ɵfac=function(o){return new(o||i)(He$1(ete),He$1(K0),He$1(sx),He$1(no$1),He$1(dh))};static ɵcmp=$u({type:i,selectors:[[`app-admin-coordinator`]],standalone:!1,decls:101,vars:32,consts:[[`wifiBands`,``],[`channelModal`,``],[1,`coordinator-row`],[1,`side`],[1,`card`],[1,`card-body`],[`translate`,`admin.coord.info.title`,1,`card-title`],[1,`facts`],[`translate`,`admin.coord.radio`],[`translate`,`admin.coord.firmware`],[`translate`,`admin.coord.ieee`],[1,`font-monospace`],[`translate`,`admin.coord.nwkid`],[`translate`,`admin.coord.channel`],[`translate`,`admin.coord.panid`],[`translate`,`admin.coord.extpanid`],[1,`card`,`channel-card`],[`translate`,`admin.coord.channel.title`,1,`card-title`],[`role`,`group`,1,`channels`],[1,`legend`],[1,`swatch`,`current`],[3,`current`,`selected`],[`role`,`note`,1,`alert`,`alert-warning`,`small`,`mt-3`,`mb-3`],[`translate`,`admin.coord.channel.warning.title`],[1,`actions`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`,`disabled`],[`translate`,`admin.coord.reset.title`,1,`card-title`],[1,`action-row`],[`translate`,`admin.coord.reset.hint`,1,`hint`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`],[1,`hint`],[3,`ngTemplateOutlet`],[`aria-hidden`,`true`,1,`chart`],[1,`column`],[1,`value`],[1,`bar`],[`routerLink`,`/network`,3,`queryParams`],[`type`,`button`,1,`channel`,3,`click`,`title`,`disabled`],[1,`swatch`,`selected`],[1,`wifi-bands`],[1,`modal-header`],[`id`,`channel-title`,1,`modal-title`],[`type`,`button`,`aria-label`,`Close`,1,`btn-close`,3,`click`],[`translate`,`admin.coord.channel.warning`,1,`modal-body`],[1,`modal-footer`],[`type`,`button`,`translate`,`admin.coord.channel.cancel`,1,`btn`,`btn-outline-secondary`,3,`click`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`]],template:function(o,n){if(o&1){let s=iz();Pu(0,`div`,2),XD(1,`
  `),Pu(2,`div`,3),XD(3,`
    `),Pu(4,`section`,4),XD(5,`
      `),Pu(6,`div`,5),XD(7,`
        `),Qu(8,`h2`,6),XD(9,`
        `),Pu(10,`dl`,7),XD(11,`
          `),Qu(12,`dt`,8),XD(13,`
          `),Pu(14,`dd`),XD(15),Mv(),XD(16,`
          `),Qu(17,`dt`,9),XD(18,`
          `),Pu(19,`dd`),XD(20),Mv(),XD(21,`
          `),Qu(22,`dt`,10),XD(23,`
          `),Pu(24,`dd`,11),XD(25),Mv(),XD(26,`
          `),Qu(27,`dt`,12),XD(28,`
          `),Pu(29,`dd`,11),XD(30),Mv(),XD(31,`
          `),Qu(32,`dt`,13),XD(33,`
          `),Pu(34,`dd`),XD(35),Mv(),XD(36,`
          `),Qu(37,`dt`,14),XD(38,`
          `),Pu(39,`dd`,11),XD(40),Mv(),XD(41,`
          `),Qu(42,`dt`,15),XD(43,`
          `),Pu(44,`dd`,11),XD(45),Mv(),XD(46,`
        `),Mv(),XD(47,`
      `),Mv(),XD(48,`
    `),Mv(),XD(49,`

    `),DD(50,$o,18,3),Mv(),XD(51,`

  `),Pu(52,`section`,16),XD(53,`
    `),Pu(54,`div`,5),XD(55,`
      `),Qu(56,`h2`,17),XD(57,`
      `),DD(58,Zo,13,11)(59,Ho,12,12),Pu(60,`div`,18),rL(61,`translate`),XD(62,`
        `),TD(63,Uo,4,11,null,null,ai),Mv(),XD(65,`

      `),Pu(66,`div`,19),XD(67,`
        `),Pu(68,`span`),Qu(69,`i`,20),XD(70),rL(71,`translate`),Mv(),XD(72,`
        `),DD(73,Jo,6,6),Mv(),XD(74,`

      `),Qu(75,`app-wifi-overlap`,21),XD(76,`

      `),Pu(77,`div`,22),XD(78,`
        `),Qu(79,`b`,23),XD(80),rL(81,`translate`),Mv(),XD(82,`

      `),Pu(83,`div`,24),XD(84,`
        `),DD(85,Qo,5,3),Pu(86,`button`,25),tp(`click`,function(){Wk(s);let y=lz(99);return $k(n.confirmChannel(y))}),XD(87),rL(88,`translate`),Mv(),XD(89,`
      `),Mv(),XD(90,`
    `),Mv(),XD(91,`
  `),Mv(),XD(92,`
`),Mv(),XD(93,`

`),XD(94,`
`),SD(95,ea,3,0,`ng-template`,null,0,lL),XD(97,`

`),SD(98,ta,21,12,`ng-template`,null,1,lL),XD(100,`
`)}o&2&&(xC(15),Lv(n.coordinatorName),xC(5),Lv(n.plugin?.CoordinatorFirmwareVersion||n.coordinator?.[`Display Firmware Version`]||`—`),xC(5),Lv(n.coordinator?.IEEE||`—`),xC(5),Lv(n.coordinator?.[`Short Address`]||`—`),xC(5),Lv(n.channel??`—`),xC(5),Lv(n.coordinator?.PANID||`—`),xC(5),Lv(n.coordinator?.[`Extended PANID`]||`—`),xC(5),ID(n.canSoftReset?50:-1),xC(8),ID(n.hasEnergy?58:59),xC(2),Yu(`aria-label`,aL(61,18,`admin.coord.channel.title`)),xC(3),AD(n.bars),xC(7),Lv(sL(71,20,`admin.coord.channel.current`,Kz(28,we,n.channel??`—`))),xC(3),ID(n.selected?73:-1),xC(2),xv(`current`,n.channel)(`selected`,n.selected),xC(5),Fv(`
        `,aL(81,23,`admin.coord.channel.warning`),`
      `),xC(5),ID(n.selected?85:-1),xC(),xv(`disabled`,!n.selected),xC(),Fv(`
          `,sL(88,25,`admin.coord.channel.button`,Kz(30,we,n.selected??`…`)),`
        `))},dependencies:[wh,w1,$J,rD,T1,ZJ],styles:[`.coordinator-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1.25rem;align-items:flex-start}.side[_ngcontent-%COMP%]{display:flex;flex:1 1 23rem;flex-direction:column;gap:1.25rem;max-width:26rem}.channel-card[_ngcontent-%COMP%]{flex:999 1 30rem;min-width:0}.card-title[_ngcontent-%COMP%]{margin-bottom:.25rem;font-size:1rem;font-weight:600}.hint[_ngcontent-%COMP%]{display:block;font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]{display:grid;grid-template-columns:max-content auto;gap:.375rem 1.25rem;margin:.75rem 0 0}.facts[_ngcontent-%COMP%]   dt[_ngcontent-%COMP%]{font-weight:400;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]   dd[_ngcontent-%COMP%]{margin:0;overflow-wrap:anywhere}.action-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem;align-items:center;justify-content:space-between;margin-top:.5rem}.action-row[_ngcontent-%COMP%]   .hint[_ngcontent-%COMP%]{flex:1 1 12rem}.chart[_ngcontent-%COMP%], .channels[_ngcontent-%COMP%]{display:flex;gap:.375rem}.column[_ngcontent-%COMP%], .channel[_ngcontent-%COMP%]{flex:1 1 0;min-width:0}.wifi-bands[_ngcontent-%COMP%]{display:flex;gap:.375rem;margin-top:1rem;padding:0 .125rem}.wifi-bands[_ngcontent-%COMP%] > span[_ngcontent-%COMP%]{min-width:0}.wifi-bands[_ngcontent-%COMP%] + .wifi-bands[_ngcontent-%COMP%]{margin-top:.25rem}.wifi-band[_ngcontent-%COMP%]{padding:.375rem .25rem;overflow:hidden;font-size:.8125rem;color:var(--%NS%bs-body-color);text-align:center;white-space:nowrap;text-overflow:ellipsis;background-color:var(--%NS%bs-secondary-bg);border-radius:var(--%NS%bs-border-radius-sm)}.wifi-band.mine[_ngcontent-%COMP%]{font-weight:600;color:var(--%NS%bs-warning-text-emphasis);background-color:var(--%NS%bs-warning-bg-subtle)}.chart[_ngcontent-%COMP%]{align-items:flex-end;height:9rem;margin-top:.5rem;padding:0 .125rem;border-bottom:1px solid var(--%NS%bs-border-color)}.column[_ngcontent-%COMP%]{display:flex;flex-direction:column;justify-content:flex-end;height:100%}.value[_ngcontent-%COMP%]{font-size:.625rem;color:var(--%NS%bs-secondary-color);text-align:center}.bar[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-border-subtle);border-radius:3px 3px 0 0}.bar.current[_ngcontent-%COMP%]{background-color:var(--%NS%bs-emphasis-color)}.bar.selected[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary)}.channels[_ngcontent-%COMP%]{margin-top:.375rem;padding:0 .125rem}.channel[_ngcontent-%COMP%]{min-height:2.25rem;padding:0;font-size:.8125rem;color:var(--%NS%bs-body-color);background:none;border:1px solid transparent;border-radius:var(--%NS%bs-border-radius-sm)}.channel[_ngcontent-%COMP%]:hover:not(:disabled){border-color:var(--%NS%bs-border-color)}.channel.clear[_ngcontent-%COMP%]{color:var(--%NS%bs-success-text-emphasis);background-color:var(--%NS%bs-success-bg-subtle)}.channel.current[_ngcontent-%COMP%]{font-weight:700;opacity:1}.channel.selected[_ngcontent-%COMP%]{font-weight:700;color:var(--%NS%bs-primary-text-emphasis);background-color:var(--%NS%bs-primary-bg-subtle);border:2px solid var(--%NS%bs-primary)}.legend[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 1rem;margin:.75rem 0 1rem;font-size:.75rem;color:var(--%NS%bs-secondary-color)}.swatch[_ngcontent-%COMP%]{display:inline-block;width:.75rem;height:.75rem;margin-right:.375rem;vertical-align:-.125rem;border-radius:3px}.swatch.current[_ngcontent-%COMP%]{background-color:var(--%NS%bs-emphasis-color)}.swatch.selected[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary)}.actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;justify-content:flex-end}`],changeDetection:1})}return i})();var na=()=>({action:`pairing`});var oa=()=>({action:`pairing`,pairing:`greenpower`});function aa(i,d){if(i&1&&(XD(0,`
      `),Pu(1,`ul`,1),rL(2,`translate`),XD(3,`
        `),Pu(4,`li`,2),XD(5,`
          `),Pu(6,`a`,3),XD(7),rL(8,`translate`),Mv(),XD(9,`
        `),Mv(),XD(10,`
        `),Pu(11,`li`,2),XD(12,`
          `),Pu(13,`a`,3),XD(14),rL(15,`translate`),Mv(),XD(16,`
        `),Mv(),XD(17,`
      `),Mv(),XD(18,`
    `)),i&2){let t=ND(2);xC(),Yu(`aria-label`,aL(2,11,`admin.provisioning.tabs.label`)),xC(5),UD(`active`,t.pairing!==`greenpower`),xv(`queryParams`,Zz(17,na)),Yu(`aria-current`,t.pairing!==`greenpower`?`page`:null),xC(),Lv(aL(8,13,`admin.provisioning.tab.zigbee`)),xC(6),UD(`active`,t.pairing===`greenpower`),xv(`queryParams`,Zz(18,oa)),Yu(`aria-current`,t.pairing===`greenpower`?`page`:null),xC(),Lv(aL(15,15,`admin.provisioning.tab.greenpower`))}}function ra(i,d){if(i&1&&(XD(0,`
      `),Qu(1,`app-admin-green-power`,4),XD(2,`
    `)),i&2){let t=ND(2);xC(),xv(`needsProxy`,t.greenPowerNeedsProxy)}}function la(i,d){i&1&&(XD(0,`
      `),Qu(1,`app-admin-provisioning`),XD(2,`
    `))}function da(i,d){if(i&1&&(XD(0,`
    `),XD(1,`
    `),DD(2,aa,19,19),DD(3,ra,3,1)(4,la,3,0)),i&2){let t=ND();xC(2),ID(t.greenPowerSupported?2:-1),xC(),ID(t.pairing===`greenpower`&&t.greenPowerSupported?3:t.pairing!==`greenpower`||t.greenPowerSupported===!1?4:-1)}}function sa(i,d){i&1&&(XD(0,`
    `),Qu(1,`app-admin-groups`),XD(2,`
  `))}function ca(i,d){i&1&&(XD(0,`
    `),Qu(1,`app-admin-coordinator`),XD(2,`
  `))}function ma(i,d){i&1&&(XD(0,`
    `),Qu(1,`app-admin-plugin`),XD(2,`
  `))}var li=(()=>{class i extends p{activatedRoute;apiService;action=`plugin`;pairing=`zigbee`;greenPowerSupported=null;greenPowerNeedsProxy=!1;constructor(t,o){super(),this.activatedRoute=t,this.apiService=o}ngOnInit(){this.subs.sink=this.activatedRoute.queryParamMap.subscribe(t=>{this.action=t.get(`action`)||`plugin`,this.pairing=t.get(`pairing`)||`zigbee`}),this.subs.sink=this.apiService.getPlugin().subscribe({next:t=>{this.greenPowerSupported=r(t),this.greenPowerNeedsProxy=o(t)},error:()=>this.greenPowerSupported=!1})}static ɵfac=function(o){return new(o||i)(He$1(Dr$1),He$1(ete))};static ɵcmp=$u({type:i,selectors:[[`app-admin`]],standalone:!1,features:[wD],decls:7,vars:2,consts:[[3,`active`],[1,`nav`,`nav-pills`,`pairing-tabs`],[1,`nav-item`],[`routerLink`,`/admin`,1,`nav-link`,3,`queryParams`],[3,`needsProxy`]],template:function(o,n){if(o&1&&(Qu(0,`app-admin-tabs`,0),XD(1,`

`),DD(2,da,5,2)(3,sa,3,0)(4,ca,3,0)(5,ma,3,0),XD(6,`
`)),o&2){let s;xv(`active`,n.action),xC(2),ID((s=n.action)===`pairing`?2:s===`group`?3:s===`coordinator`?4:5)}},dependencies:[wh,me,Xt,ei,ii,oi,ri,ZJ],styles:[`.pairing-tabs[_ngcontent-%COMP%]{margin-bottom:1.25rem}`],changeDetection:1})}return i})();var pa=[`panel`];var _a=(i,d)=>({date:i,status:d});var xa=i=>({date:i});var di=i=>({target:i});var pi=i=>({type:i});var ua=(i,d)=>({report:i,record:d,field:`MinInterval`});var ga=(i,d)=>({report:i,record:d,field:`MaxInterval`});var _i=i=>({status:i});var fa=(i,d)=>({report:i,record:d,field:`Change`});var xi=i=>({value:i});var Ca=i=>({count:i});var va=(i,d)=>d._NwkId;var ha=(i,d)=>d.ep+d.id;var ba=(i,d)=>d.attribute;var wa=(i,d)=>d.Attribute;var Sa=(i,d)=>d.NwkId+d.Ep;function ya(i,d){if(i&1&&XD(0),i&2){let t=ND().$implicit;Fv(`
              \xB7 `,t.Model,`
            `)}}function Ea(i,d){if(i&1){let t=iz();XD(0,`
        `),Pu(1,`button`,8),tp(`click`,function(){let n=Wk(t).$implicit,s=ND();return $k(s.select(n))}),XD(2,`
          `),Pu(3,`b`),XD(4),Mv(),XD(5,`
          `),Pu(6,`span`,9)(7,`span`,10),XD(8),Mv(),XD(9,`
            `),DD(10,ya,1,1),Mv(),XD(11,`
        `),Mv(),XD(12,`
      `)}if(i&2){let t=d.$implicit,o=ND();xC(),UD(`active`,o.device?._NwkId===t._NwkId),Yu(`aria-current`,o.device?._NwkId===t._NwkId?`true`:null),xC(3),Lv(t.ZDeviceName||t._NwkId),xC(4),Lv(t._NwkId),xC(2),ID(t.Model?10:-1)}}function Ta(i,d){i&1&&(XD(0,`
      `),Qu(1,`div`,11),XD(2,`
    `))}function Pa(i,d){if(i&1&&(XD(0),rL(1,`date`),rL(2,`translate`)),i&2){let t=ND(2);Fv(`
              `,sL(2,4,`tools.bind.table.read`,Xz(7,_a,sL(1,1,t.table.TimeStamp*1e3,`dd/MM/yyyy HH:mm`),t.table.Status)),`
            `)}}function Ia(i,d){i&1&&(XD(0),rL(1,`translate`)),i&2&&Fv(`
              `,aL(1,1,`tools.bind.table.none`),`
            `)}function ka(i,d){if(i&1&&(XD(0),rL(1,`date`),rL(2,`translate`)),i&2){let t=ND(3);Fv(`
                `,sL(2,4,`tools.bind.read.date`,Kz(7,xa,sL(1,1,t.read.TimeStamp*1e3,`dd/MM/yyyy HH:mm`))),`
              `)}}function Ma(i,d){i&1&&(XD(0),rL(1,`translate`)),i&2&&Fv(`
                `,aL(1,1,`tools.bind.read.none`),`
              `)}function Oa(i,d){if(i&1&&(XD(0,`
              \xB7
              `),DD(1,ka,3,9)(2,Ma,2,3)),i&2){let t=ND(2);xC(),ID(t.read?.TimeStamp?1:2)}}function Na(i,d){if(i&1){let t=iz();XD(0,`
            `),Pu(1,`button`,14),tp(`click`,function(){Wk(t);let n=ND(2);return $k(n.requestReporting())}),XD(2),rL(3,`translate`),Mv(),XD(4,`
            `),Pu(5,`button`,14),tp(`click`,function(){Wk(t);let n=ND(2);return $k(n.sendReporting())}),XD(6),rL(7,`translate`),Mv(),XD(8,`
          `)}i&2&&(xC(2),Fv(`
              `,aL(3,2,`tools.bind.read.request`),`
            `),xC(4),Fv(`
              `,aL(7,4,`tools.bind.report.send`),`
            `))}function Ba(i,d){i&1&&(XD(0,`
        `),Pu(1,`div`,15),Qu(2,`span`,16),Mv(),XD(3,`
      `))}function Fa(i,d){i&1&&(XD(0,`
        `),Qu(1,`p`,17),XD(2,`
      `))}function Va(i,d){i&1&&(XD(0,`
                  `),Qu(1,`th`,22),XD(2,`
                  `),Qu(3,`th`,23),XD(4,`
                  `),Qu(5,`th`,24),XD(6,`
                `))}function Aa(i,d){if(i&1&&XD(0),i&2){let t=ND().$implicit;Fv(`
                            \xB7 ep `,t.ep,`
                          `)}}function Da(i,d){if(i&1){let t=iz();XD(0,`
                            `),Pu(1,`button`,28),rL(2,`translate`),rL(3,`translate`),tp(`click`,function(){Wk(t);let n=ND().$implicit,s=ND().$implicit,x=ND(3);return $k(x.unbind(s,n))}),XD(4,`
                              \xD7
                            `),Mv(),XD(5,`
                          `)}if(i&2){let t=ND().$implicit;xC(),xv(`title`,sL(2,2,`tools.bind.unbind`,Kz(8,di,t.label))),Yu(`aria-label`,sL(3,5,`tools.bind.unbind`,Kz(10,di,t.label)))}}function Ra(i,d){if(i&1&&(XD(0,`
                        `),Pu(1,`span`,27),XD(2),DD(3,Aa,1,1),DD(4,Da,6,12),Mv(),XD(5,`
                      `)),i&2){let t=d.$implicit;xC(2),Fv(`
                          `,t.label,`
                          `),xC(),ID(t.ep?3:-1),xC(),ID(t.destIeee?4:-1)}}function La(i,d){if(i&1){let t=iz();XD(0,`
                        `),Pu(1,`button`,29),tp(`click`,function(){Wk(t);let n=ND().$implicit,s=ND(3);return $k(s.startBind(n))}),XD(2),rL(3,`translate`),Mv(),XD(4,`
                      `)}i&2&&(xC(2),Fv(`
                          + `,aL(3,1,`tools.bind.bind`),`
                        `))}function ja(i,d){if(i&1&&(XD(0,`
                            `),Pu(1,`option`,35),XD(2),Mv(),XD(3,`
                          `)),i&2){let t=d.$implicit;xC(),xv(`ngValue`,t),xC(),JD(`
                              `,t.ZDeviceName||t.NwkId,` · ep `,t.Ep,` · `,t.NwkId,`
                            `)}}function Wa(i,d){if(i&1){let t=iz();XD(0,`
                      `),Pu(1,`div`,30),XD(2,`
                        `),Pu(3,`label`,31),XD(4),rL(5,`translate`),Mv(),XD(6,`
                        `),Pu(7,`select`,32),MO(),rI(`ngModelChange`,function(n){Wk(t);let s=ND(4);return jz(s.target,n)||(s.target=n),$k(n)}),XD(8,`
                          `),Pu(9,`option`,33),XD(10),rL(11,`translate`),Mv(),XD(12,`
                          `),TD(13,ja,4,4,null,null,Sa),Mv(),XD(15,`
                        `),Pu(16,`button`,34),tp(`click`,function(){Wk(t);let n=ND(4);return $k(n.bind())}),XD(17),rL(18,`translate`),Mv(),XD(19,`
                        `),Pu(20,`button`,29),tp(`click`,function(){Wk(t);let n=ND(4);return $k(n.adding=null)}),XD(21),rL(22,`translate`),Mv(),XD(23,`
                      `),Mv(),XD(24,`
                    `)}if(i&2){let t=ND().$implicit,o=ND(3);xC(3),xv(`for`,`bind-target-`+t.ep+t.id),xC(),Lv(aL(5,9,`tools.bind.to`)),xC(3),xv(`id`,`bind-target-`+t.ep+t.id),iI(`ngModel`,o.target),RO(),xC(2),xv(`ngValue`,null),xC(),Lv(aL(11,11,`tools.bind.choose`)),xC(3),AD(o.targets),xC(3),xv(`disabled`,!o.target),xC(),Fv(`
                          `,aL(18,13,`tools.bind.bind`),`
                        `),xC(4),Fv(`
                          `,aL(22,15,`tools.bind.cancel`),`
                        `)}}function za(i,d){if(i&1&&(XD(0,`
                        `),Pu(1,`span`,9),XD(2),rL(3,`translate`),Mv(),XD(4,`
                      `)),i&2){ND();let t=Hz(1),o=ND(4);xC(2),Lv(sL(3,1,o.readProblem(t),Kz(4,_i,t.Status)))}}function Ga(i,d){i&1&&Nv(0)}function $a(i,d){i&1&&Nv(0)}function qa(i,d){i&1&&Nv(0)}function Za(i,d){if(i&1){let t=iz();XD(0,`
                        `),Pu(1,`input`,38),rL(2,`translate`),tp(`change`,function(n){Wk(t);let s=ND().$implicit,x=ND(4);return $k(x.setValue(s,`Change`,n.target.value))}),Mv(),XD(3,`
                        `),SD(4,qa,1,0,`ng-container`,39),XD(5,`
                      `)}if(i&2){let t=ND().$implicit,o=Hz(1),n=ND().$implicit,s=ND(3),x=lz(25);xC(),xv(`value`,s.value(t,`Change`)),Yu(`aria-label`,aL(2,4,`tools.bind.col.change`)+` `+n.id+`/`+t.attribute),xC(3),xv(`ngTemplateOutlet`,x)(`ngTemplateOutletContext`,Xz(6,fa,t,o))}}function Ha(i,d){i&1&&(XD(0,`
                        `),Pu(1,`span`,9),XD(2,`—`),Mv(),XD(3,`
                      `))}function Ua(i,d){if(i&1){let t=iz();XD(0,`
                  `),aI(1),XD(2,`
                  `),Pu(3,`tr`,36),XD(4,`
                    `),Pu(5,`td`,37),XD(6,`
                      `),Pu(7,`span`,10),XD(8),Mv(),XD(9,`
                    `),Mv(),XD(10,`
                    `),Pu(11,`td`),XD(12,`
                      `),Pu(13,`span`,9),XD(14),rL(15,`translate`),Mv(),XD(16,`
                      `),DD(17,za,5,6),Mv(),XD(18,`
                    `),Pu(19,`td`),XD(20,`
                      `),Pu(21,`input`,38),rL(22,`translate`),tp(`change`,function(n){let s=Wk(t).$implicit,x=ND(4);return $k(x.setValue(s,`MinInterval`,n.target.value))}),Mv(),XD(23,`
                      `),SD(24,Ga,1,0,`ng-container`,39),XD(25,`
                    `),Mv(),XD(26,`
                    `),Pu(27,`td`),XD(28,`
                      `),Pu(29,`input`,38),rL(30,`translate`),tp(`change`,function(n){let s=Wk(t).$implicit,x=ND(4);return $k(x.setValue(s,`MaxInterval`,n.target.value))}),Mv(),XD(31,`
                      `),SD(32,$a,1,0,`ng-container`,39),XD(33,`
                    `),Mv(),XD(34,`
                    `),Pu(35,`td`),XD(36,`
                      `),DD(37,Za,6,9)(38,Ha,4,0),Mv(),XD(39,`
                  `),Mv(),XD(40,`
                `)}if(i&2){let t=d.$implicit,o=ND().$implicit,n=ND(3),s=lz(25);xC();let x=Bz(n.deviceRecord(o,t.attribute));xC(2),UD(`changed`,n.changed(t)),xC(5),Lv(t.attribute),xC(6),Lv(sL(15,19,`tools.bind.type`,Kz(26,pi,t.info.DataType))),xC(3),ID(x&&!n.reads(x)?17:-1),xC(4),UD(`is-invalid`,!n.reportValid(t)),xv(`value`,n.value(t,`MinInterval`)),Yu(`aria-label`,aL(22,22,`tools.bind.col.min`)+` `+o.id+`/`+t.attribute),xC(3),xv(`ngTemplateOutlet`,s)(`ngTemplateOutletContext`,Xz(28,ua,t,x)),xC(5),UD(`is-invalid`,!n.reportValid(t)),xv(`value`,n.value(t,`MaxInterval`)),Yu(`aria-label`,aL(30,24,`tools.bind.col.max`)+` `+o.id+`/`+t.attribute),xC(3),xv(`ngTemplateOutlet`,s)(`ngTemplateOutletContext`,Xz(31,ga,t,x)),xC(5),ID(n.changeEditable(t)?37:38)}}function Ja(i,d){if(i&1&&(XD(0,`
                        `),Pu(1,`span`,9),XD(2),rL(3,`translate`),Mv(),XD(4,`
                      `)),i&2){let t=ND().$implicit;xC(2),Lv(sL(3,1,`tools.bind.type`,Kz(4,pi,t.DataType)))}}function Qa(i,d){if(i&1&&(XD(0,`
                        `),Pu(1,`span`,9),XD(2),rL(3,`translate`),Mv(),XD(4,`
                      `)),i&2){let t=ND().$implicit,o=ND(4);xC(2),Lv(sL(3,1,o.readProblem(t),Kz(4,_i,t.Status)))}}function Ya(i,d){if(i&1&&(XD(0,`
                        `),Pu(1,`td`),XD(2,`
                          `),Pu(3,`span`,9),XD(4),rL(5,`translate`),Mv(),XD(6,`
                        `),Mv(),XD(7,`
                      `)),i&2){let t=d.$implicit,o=ND(2).$implicit,n=ND(4);xC(4),Lv(sL(5,1,`tools.bind.read.value`,Kz(4,xi,n.deviceValue(o,t))))}}function Ka(i,d){if(i&1&&(XD(0,`
                      `),TD(1,Ya,8,6,null,null,Y_)),i&2){let t=ND(5);xC(),AD(t.readFields)}}function Xa(i,d){if(i&1&&(XD(0,`
                  `),Pu(1,`tr`,36),XD(2,`
                    `),Pu(3,`td`,37),XD(4,`
                      `),Pu(5,`span`,10),XD(6),Mv(),XD(7,`
                    `),Mv(),XD(8,`
                    `),Pu(9,`td`),XD(10,`
                      `),DD(11,Ja,5,6)(12,Qa,5,6),Mv(),XD(13,`
                    `),DD(14,Ka,3,0),Mv(),XD(15,`
                `)),i&2){let t=d.$implicit,o=ND(4);xC(6),Lv(t.Attribute),xC(3),Yu(`colspan`,o.reads(t)?1:4),xC(2),ID(o.reads(t)?11:12),xC(3),ID(o.reads(t)?14:-1)}}function er(i,d){if(i&1&&(XD(0,`
                `),Pu(1,`tr`,25),XD(2,`
                  `),Pu(3,`td`),XD(4,`
                    `),Pu(5,`b`,10),XD(6),Mv(),XD(7),Pu(8,`span`,9),XD(9),Mv(),XD(10,`
                  `),Mv(),XD(11,`
                  `),Pu(12,`td`),XD(13,`
                    `),Pu(14,`div`,26),XD(15,`
                      `),TD(16,Ra,6,3,null,null,X_),DD(18,La,5,3),Mv(),XD(19,`
                    `),DD(20,Wa,25,17),Mv(),XD(21,`
                `),Mv(),XD(22,`
                `),TD(23,Ua,41,34,null,null,ba),TD(25,Xa,16,4,null,null,wa)),i&2){let t=d.$implicit,o=ND(3);xC(6),Lv(t.id),xC(),Fv(` `,t.name,`
                    `),xC(2),Fv(`ep `,t.ep),xC(3),Yu(`colspan`,o.zigpy?4:1),xC(4),AD(t.bindings),xC(2),ID(o.adding!==t?18:-1),xC(2),ID(o.adding===t?20:-1),xC(3),AD(t.reports),xC(2),AD(t.deviceOnly)}}function tr(i,d){if(i&1&&(XD(0,`
        `),Pu(1,`div`,18),XD(2,`
          `),Pu(3,`table`,19),XD(4,`
            `),Pu(5,`thead`),XD(6,`
              `),Pu(7,`tr`),XD(8,`
                `),Qu(9,`th`,20),XD(10,`
                `),Qu(11,`th`,21),XD(12,`
                `),DD(13,Va,7,0),Mv(),XD(14,`
            `),Mv(),XD(15,`
            `),Pu(16,`tbody`),XD(17,`
              `),TD(18,er,27,6,null,null,ha),Mv(),XD(20,`
          `),Mv(),XD(21,`
        `),Mv(),XD(22,`
      `)),i&2){let t=ND(2);xC(13),ID(t.zigpy?13:-1),xC(5),AD(t.rows)}}function ir(i,d){if(i&1){let t=iz();XD(0,`
            `),Pu(1,`button`,14),tp(`click`,function(){Wk(t);let n=ND(3);return $k(n.discard())}),XD(2),rL(3,`translate`),Mv(),XD(4,`
          `)}i&2&&(xC(2),Fv(`
              `,aL(3,1,`tools.bind.discard`),`
            `))}function nr(i,d){if(i&1){let t=iz();XD(0,`
        `),Pu(1,`div`,40),XD(2,`
          `),Pu(3,`button`,41),tp(`click`,function(){Wk(t);let n=ND(2);return $k(n.resetReporting())}),XD(4),rL(5,`translate`),Mv(),XD(6,`
          `),Qu(7,`span`,42),XD(8,`
          `),DD(9,ir,5,3),Pu(10,`button`,43),tp(`click`,function(){Wk(t);let n=ND(2);return $k(n.saveReporting())}),XD(11),rL(12,`translate`),Mv(),XD(13,`
        `),Mv(),XD(14,`
      `)}if(i&2){let t=ND(2);xC(4),Fv(`
            `,aL(5,4,`tools.bind.report.defaults`),`
          `),xC(5),ID(t.changes?9:-1),xC(),xv(`disabled`,!t.changes||!t.valid),xC(),Fv(`
            `,sL(12,6,`tools.bind.save`,Kz(9,Ca,t.changes)),`
          `)}}function or(i,d){i&1&&(XD(0,`
        `),Qu(1,`p`,44),XD(2,`
      `))}function ar(i,d){if(i&1){let t=iz();XD(0,`
      `),Pu(1,`div`,12),XD(2,`
        `),Pu(3,`div`),XD(4,`
          `),Pu(5,`h2`),XD(6),Mv(),XD(7,`
          `),Pu(8,`span`,9),XD(9,`
            `),Pu(10,`span`,10),XD(11),Mv(),XD(12,` \xB7
            `),DD(13,Pa,3,10)(14,Ia,2,3),DD(15,Oa,3,1),Mv(),XD(16,`
        `),Mv(),XD(17,`
        `),Pu(18,`div`,13),XD(19,`
          `),Pu(20,`button`,14),tp(`click`,function(){Wk(t);let n=ND();return $k(n.requestTable())}),XD(21),rL(22,`translate`),Mv(),XD(23,`
          `),DD(24,Na,9,6),Mv(),XD(25,`
      `),Mv(),XD(26,`

      `),DD(27,Ba,4,0)(28,Fa,3,0)(29,tr,23,1),DD(30,nr,15,11)(31,or,3,0)}if(i&2){let t=ND();xC(6),Lv(t.device.ZDeviceName||t.device._NwkId),xC(5),Lv(t.device._NwkId),xC(2),ID(t.table?13:14),xC(2),ID(t.zigpy?15:-1),xC(6),Fv(`
            `,aL(22,8,`tools.bind.table.request`),`
          `),xC(3),ID(t.zigpy?24:-1),xC(3),ID(t.loading?27:t.rows.length?29:28),xC(3),ID(t.zigpy&&t.reporting?.length?30:t.zigpy?-1:31)}}function rr(i,d){if(i&1&&(XD(0,`
    `),Pu(1,`span`,45),rL(2,`translate`),XD(3),rL(4,`translate`),Mv(),XD(5,`
  `)),i&2){let t=ND(),o=t.report,n=t.record,s=t.field,x=ND();xC(),UD(`differs`,x.differs(o,n,s)),xv(`title`,x.differs(o,n,s)?aL(2,4,`tools.bind.read.differs`):``),xC(2),Fv(`
      `,sL(4,6,`tools.bind.read.value`,Kz(9,xi,x.deviceValue(n,s))),`
    `)}}function lr(i,d){if(i&1&&(XD(0,`
  `),DD(1,rr,6,11)),i&2){let t=d.record,o=ND();xC(),ID(o.reads(t)?1:-1)}}var nt={10:1,20:2,21:4,22:6,23:8,24:10,25:12,26:14,27:16,28:2,29:4,"2a":6,"2b":8,"2c":10,"2d":12,"2e":14,"2f":16,38:4,39:8,"3a":16,e0:8,e1:8,e2:8};var si=65535;var ci=`00`;var mi=`8b`;var ui=(()=>{class i{apiService;toastr;translate;panelRef;readFields=[`MinInterval`,`MaxInterval`,`Change`];plugin;devices=[];search=``;device=null;rows=[];table=null;reporting=null;read=null;bindable=/* @__PURE__ */ new Set;coordinatorIeee=null;loading=!1;adding=null;targets=[];target=null;constructor(t,o,n){this.apiService=t,this.toastr=o,this.translate=n}ngOnInit(){this.apiService.getPlugin().subscribe(t=>this.plugin=t),this.apiService.getCoordinator().subscribe(t=>this.coordinatorIeee=t?.IEEE??null),this.apiService.getBindLSTcluster().subscribe(t=>this.bindable=new Set((t??[]).map(o=>o.ClusterId))),this.apiService.getZDevices().subscribe(t=>{this.devices=(t??[]).filter(o=>o._NwkId!==`0000`&&o.LogicalType!==`Coordinator`).sort((o,n)=>(o.ZDeviceName||o._NwkId).localeCompare(n.ZDeviceName||n._NwkId))})}get shown(){let t=this.search.trim().toLowerCase();return t?this.devices.filter(o=>[o.ZDeviceName,o._NwkId,o.Model].some(n=>n?.toLowerCase().includes(t))):this.devices}get zigpy(){return!!this.plugin?.Zigpy}get changes(){return this.rows.reduce((t,o)=>t+o.reports.filter(n=>this.changed(n)).length,0)}get valid(){return this.rows.every(t=>t.reports.every(o=>this.reportValid(o)))}select(t){this.device=t,this.adding=null,this.table=null,this.reporting=null,this.read=null,this.rows=[],this.loading=!0,this.readTable(),this.zigpy&&(this.apiService.getConfigureReporting(t._NwkId).subscribe(o=>{this.reporting=Array.isArray(o)?o:[],this.build()}),this.readReporting()),this.build(),setTimeout(()=>{let o=this.panelRef?.nativeElement;o&&o.getBoundingClientRect().top>window.innerHeight&&o.scrollIntoView({behavior:`smooth`,block:`start`})})}requestTable(){let t=this.device?._NwkId;t&&this.apiService.getBindingTableRequest(t).subscribe(()=>{this.toastr.success(this.translate.instant(`tools.bind.table.asked`)),mn$1(3e3,5e3).pipe(gn$1(3)).subscribe({next:()=>{this.device?._NwkId===t&&this.readTable()}})})}requestReporting(){let t=this.device?._NwkId;t&&this.apiService.putReportingRead(t).subscribe(()=>{this.toastr.success(this.translate.instant(`tools.bind.read.asked`)),mn$1(3e3,5e3).pipe(gn$1(3)).subscribe({next:()=>{this.device?._NwkId===t&&this.readReporting()}})})}startBind(t){this.adding=t,this.target=null,this.targets=[],this.apiService.getBindLSTdevice(t.id).subscribe(o=>{this.targets=(o??[]).filter(n=>n.NwkId!==this.device?._NwkId)})}bind(){let t=this.adding;!t||!this.device||!this.target||this.apiService.putBinding({sourceIeee:this.device.IEEE,sourceEp:t.ep,destIeee:this.target.IEEE,destEp:this.target.Ep,cluster:t.id}).subscribe(()=>{this.toastr.success(this.translate.instant(`tools.bind.bound`)),this.adding=null})}unbind(t,o){!this.device||!o.destIeee||this.apiService.putUnBinding({sourceIeee:this.device.IEEE,sourceEp:t.ep,destIeee:o.destIeee,destEp:o.ep,cluster:t.id}).subscribe(()=>{this.toastr.success(this.translate.instant(`tools.bind.unbound`)),t.bindings=t.bindings.filter(n=>n!==o)})}value(t,o){let n=t.info[o],s=parseInt(n,16);return isNaN(s)?``:String(s)}setValue(t,o,n){let s=Number(n);if(n===``||!Number.isInteger(s)||s<0){t.info[o]=`invalid`;return}if(o===`Change`){let x=nt[t.info.DataType.toLowerCase()]??0;t.info.Change=x?s.toString(16).toUpperCase().padStart(x,`0`):s.toString(16)}else t.info[o]=s.toString(16).toUpperCase()}changeEditable(t){return(nt[t.info.DataType?.toLowerCase()]??0)>1}changed(t){return[`MinInterval`,`MaxInterval`,`Change`].some(o=>!Object.is(parseInt(t.info[o],16),parseInt(t.original[o],16))||t.info[o]===`invalid`)}reportValid(t){let o=parseInt(t.info.MinInterval,16),n=parseInt(t.info.MaxInterval,16),s=parseInt(t.info.Change,16),x=nt[t.info.DataType?.toLowerCase()]??0,y=x?16**x-1:1/0;return!isNaN(o)&&!isNaN(n)&&o<=si&&n<=si&&(isNaN(s)?!this.changeEditable(t):s<=(x===1?1:y))}saveReporting(){let t=this.device?._NwkId;t&&this.apiService.putConfigureReporting(t,this.reporting??[]).subscribe(()=>{this.toastr.success(this.translate.instant(`api.global.succes.saved.notify`)),this.rows.forEach(o=>o.reports.forEach(n=>n.original=w({},n.info))),this.sendReporting(t)})}discard(){this.rows.forEach(t=>t.reports.forEach(o=>Object.assign(o.info,o.original)))}sendReporting(t=this.device?._NwkId){t&&this.apiService.getTriggerConfigureReporting(t).subscribe(()=>this.toastr.success(this.translate.instant(`tools.bind.report.sent`)))}resetReporting(){let t=this.device;t&&this.apiService.deleteConfigureReporting(t._NwkId).subscribe(()=>{this.toastr.success(this.translate.instant(`tools.bind.report.reset`)),this.select(t)})}deviceRecord(t,o){return this.read?.Records.find(n=>n.Ep===t.ep&&n.ClusterId===t.id&&n.Attribute===o)}reads(t){return t?.Status===ci}readProblem(t){return t.Status===mi?`tools.bind.read.notconfigured`:`tools.bind.read.status`}deviceValue(t,o){let n=parseInt(t[o]??``,16);return isNaN(n)?`—`:String(n)}differs(t,o,n){return parseInt(t.original[n]??``,16)!==parseInt(o[n]??``,16)}readReporting(){let t=this.device?._NwkId;t&&this.apiService.getReportingRead(t).subscribe(o=>{this.device?._NwkId===t&&(this.read=Array.isArray(o?.Records)?o:null,this.build())})}readTable(){let t=this.device?._NwkId;t&&this.apiService.getBindingTable(t).subscribe(o=>{this.device?._NwkId===t&&(this.table=o&&typeof o==`object`&&Array.isArray(o.Devices)?o:null,this.loading=!1,this.build())})}build(){if(!this.device)return;let t=new Map(this.rows.flatMap(x=>x.reports).map(x=>[x.info,x.original])),o=[],n=(x,y,R=``)=>{let G=o.find(re=>re.ep===x&&re.id===y);return G||(G={ep:x,id:y,name:R,bindings:[],reports:[],deviceOnly:[]},o.push(G)),R&&!G.name&&(G.name=R),G};(this.device.Ep??[]).forEach(x=>(x.ClusterList??[]).forEach(y=>{let[R,G]=Object.entries(y)[0]??[];R&&this.bindable.has(R)&&n(x.Ep,R,G)}));let s=/* @__PURE__ */ new Set;(this.table?.Devices??[]).forEach(x=>{let y=Object.values(x)[0];if(!y?.Cluster)return;let R=JSON.stringify(y);s.has(R)||(s.add(R),n(y.sourceEp,y.Cluster).bindings.push(this.describe(y)))}),(this.reporting??[]).forEach(x=>{let R=o.find(G=>G.id===x.ClusterId)??n(this.device?.Ep?.[0]?.Ep??`01`,x.ClusterId);(x.Attributes??[]).forEach(G=>{let re=G.Infos?.[0];re&&R.reports.push({attribute:G.Attribute,info:re,original:t.get(re)??w({},re)})})}),(this.read?.Records??[]).forEach(x=>{if(x.Status!==ci&&x.Status!==mi)return;let y=n(x.Ep,x.ClusterId);y.reports.some(R=>R.attribute===x.Attribute)||y.deviceOnly.push(x)}),this.rows=o.filter(x=>this.bindable.has(x.id)||x.bindings.length||x.reports.length||x.deviceOnly.length).sort((x,y)=>x.ep.localeCompare(y.ep)||x.id.localeCompare(y.id))}describe(t){if(t.targetGroupId)return{label:this.translate.instant(`tools.bind.group`,{id:t.targetGroupId}),ep:``,destIeee:null};let o=this.devices.find(x=>x._NwkId===t.targetNwkId||x.IEEE===t.targetIEEE);return{label:t.targetNwkId===`0000`||!!t.targetIEEE&&t.targetIEEE===this.coordinatorIeee?.toLowerCase()?this.translate.instant(`tools.bind.coordinator`):t.targetNickName||o?.ZDeviceName||t.targetNwkId||t.targetIEEE,ep:t.targetEp??``,destIeee:t.targetIEEE??o?.IEEE??null}}static ɵfac=function(o){return new(o||i)(He$1(ete),He$1(sx),He$1(no$1))};static ɵcmp=$u({type:i,selectors:[[`app-binding`]],viewQuery:function(o,n){if(o&1&&OD(pa,5),o&2){let s;Ov(s=_v())&&(n.panelRef=s.first)}},standalone:!1,decls:27,vars:11,consts:[[`panel`,``],[`onDevice`,``],[`active`,`binding`],[1,`bind-layout`],[1,`card`,`device-list`],[`type`,`search`,1,`form-control`,`mb-2`,3,`ngModelChange`,`ngModel`,`placeholder`],[1,`devices`],[1,`card`,`main`],[`type`,`button`,1,`device`,3,`click`],[1,`sub`],[1,`font-monospace`],[`translate`,`tools.bind.pick`,1,`card-body`,`hint`],[1,`device-head`],[1,`head-actions`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`],[1,`p-3`],[`role`,`status`,1,`spinner-border`,`spinner-border-sm`,`text-primary`],[`translate`,`tools.bind.empty`,1,`hint`,`p-3`,`m-0`],[1,`table-responsive`],[1,`table`,`align-middle`,`mb-0`],[`translate`,`tools.bind.col.cluster`],[`translate`,`tools.bind.col.bound`],[`translate`,`tools.bind.col.min`],[`translate`,`tools.bind.col.max`],[`translate`,`tools.bind.col.change`],[1,`cluster`],[1,`bindings`],[1,`binding`],[`type`,`button`,1,`unbind`,3,`click`,`title`],[`type`,`button`,1,`btn`,`btn-sm`,`btn-outline-secondary`,3,`click`],[1,`add`],[1,`small`,3,`for`],[1,`form-select`,`form-select-sm`,3,`ngModelChange`,`id`,`ngModel`],[`disabled`,``,3,`ngValue`],[`type`,`button`,1,`btn`,`btn-sm`,`btn-primary`,3,`click`,`disabled`],[3,`ngValue`],[1,`report`],[1,`attr`],[1,`form-control`,`form-control-sm`,`cell`,3,`change`,`value`],[4,`ngTemplateOutlet`,`ngTemplateOutletContext`],[1,`foot`],[`type`,`button`,1,`btn`,`btn-outline-danger`,3,`click`],[`translate`,`tools.bind.report.hint`,1,`hint`,`flex-grow-1`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`,`disabled`],[`translate`,`tools.bind.report.zigpyonly`,1,`hint`,`p-3`,`m-0`],[1,`sub`,3,`title`]],template:function(o,n){if(o&1){let s=iz();Qu(0,`app-admin-tabs`,2),XD(1,`

`),Pu(2,`div`,3),XD(3,`
  `),Pu(4,`nav`,4),rL(5,`translate`),XD(6,`
    `),Pu(7,`input`,5),rL(8,`translate`),rL(9,`translate`),MO(),rI(`ngModelChange`,function(y){return Wk(s),jz(n.search,y)||(n.search=y),$k(y)}),Mv(),XD(10,`
    `),Pu(11,`div`,6),XD(12,`
      `),TD(13,Ea,13,6,null,null,va),Mv(),XD(15,`
  `),Mv(),XD(16,`

  `),Pu(17,`section`,7,0),XD(19,`
    `),DD(20,Ta,3,0)(21,ar,32,10),Mv(),XD(22,`
`),Mv(),XD(23,`

`),SD(24,lr,2,1,`ng-template`,null,1,lL),XD(26,`
`)}o&2&&(xC(4),Yu(`aria-label`,aL(5,5,`tools.cmd.devices`)),xC(3),iI(`ngModel`,n.search),xv(`placeholder`,aL(8,7,`tools.cmd.search`)),Yu(`aria-label`,aL(9,9,`tools.cmd.search`)),RO(),xC(6),AD(n.shown),xC(7),ID(n.device?21:20))},dependencies:[w1,Wp,qp,yp,Hr$1,Zo$1,bo$1,$J,me,T1,ZJ],styles:[`.bind-layout[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1.25rem;align-items:flex-start}.device-list[_ngcontent-%COMP%]{flex:1 1 16rem;padding:.625rem}@media(width>=768px){.device-list[_ngcontent-%COMP%]{max-width:19rem}}.devices[_ngcontent-%COMP%]{max-height:70vh;overflow-y:auto}.device[_ngcontent-%COMP%]{display:block;width:100%;min-height:2.75rem;padding:.5rem .625rem;color:var(--%NS%bs-body-color);text-align:left;background:none;border:0;border-radius:var(--%NS%bs-border-radius)}.device[_ngcontent-%COMP%]   b[_ngcontent-%COMP%]{display:block;font-size:.8125rem;font-weight:600}.device[_ngcontent-%COMP%]:hover{background-color:var(--%NS%bs-tertiary-bg)}.device.active[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle)}.device.active[_ngcontent-%COMP%]   b[_ngcontent-%COMP%]{color:var(--%NS%bs-primary-text-emphasis)}.sub[_ngcontent-%COMP%]{display:block;font-size:.75rem;color:var(--%NS%bs-secondary-color)}.hint[_ngcontent-%COMP%]{font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.main[_ngcontent-%COMP%]{flex:999 1 34rem;min-width:0}.device-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem 1.25rem;align-items:center;justify-content:space-between;padding:.875rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.device-head[_ngcontent-%COMP%]   h2[_ngcontent-%COMP%]{margin:0;font-size:1.125rem;font-weight:600}.head-actions[_ngcontent-%COMP%], .bindings[_ngcontent-%COMP%], .add[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.375rem;align-items:center}th[_ngcontent-%COMP%]{font-size:.75rem;font-weight:600;color:var(--%NS%bs-secondary-color);text-transform:uppercase;letter-spacing:.04em;white-space:nowrap}td[_ngcontent-%COMP%], th[_ngcontent-%COMP%]{padding:.4375rem .75rem;font-size:.8125rem}tr.cluster[_ngcontent-%COMP%]   td[_ngcontent-%COMP%]{background-color:var(--%NS%bs-tertiary-bg);border-top:1px solid var(--%NS%bs-border-color)}tr.report.changed[_ngcontent-%COMP%]   td[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle)}.attr[_ngcontent-%COMP%]{padding-left:1.75rem}.binding[_ngcontent-%COMP%]{display:inline-flex;gap:.25rem;align-items:center;padding:.0625rem .25rem .0625rem .5rem;font-size:.75rem;color:var(--%NS%bs-success-text-emphasis);background-color:var(--%NS%bs-success-bg-subtle);border-radius:var(--%NS%bs-border-radius-sm)}.unbind[_ngcontent-%COMP%]{min-width:1.5rem;min-height:1.5rem;padding:0;color:inherit;background:none;border:0}.add[_ngcontent-%COMP%]{margin-top:.375rem}.add[_ngcontent-%COMP%]   .form-select[_ngcontent-%COMP%]{width:auto;max-width:22rem}.cell[_ngcontent-%COMP%]{width:5.5rem;font-family:var(--%NS%bs-font-monospace)}.sub.differs[_ngcontent-%COMP%]{font-weight:600;color:var(--%NS%bs-warning-text-emphasis)}.foot[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem .75rem;align-items:center;padding:.75rem 1rem;border-top:1px solid var(--%NS%bs-border-color-translucent)}`],changeDetection:1})}return i})();function dr(i,d){i&1&&(XD(0,`
                `),Qu(1,`div`,13),XD(2,`
              `))}function sr(i,d){i&1&&(XD(0,`
                `),Qu(1,`div`,13),XD(2,`
              `))}var gi=(()=>{class i{toastr;apiService;formBuilder;translate;form;constructor(t,o,n,s){this.toastr=t,this.apiService=o,this.formBuilder=n,this.translate=s}ngOnInit(){this.form=this.formBuilder.group({Command:[null,gl$1.required],payload:[null]})}putCommand(){this.apiService.putCommandRaw(this.form.value).subscribe(()=>{this.toastr.success(this.translate.instant(`api.global.succes.commandsent.notify`))})}static ɵfac=function(o){return new(o||i)(He$1(sx),He$1(ete),He$1(sy),He$1(no$1))};static ɵcmp=$u({type:i,selectors:[[`app-raw-command`]],standalone:!1,decls:48,vars:15,consts:[[3,`formGroup`],[1,`card`,`h-100`],[`translate`,`tools.rawcommand-zigate.title`,1,`card-header`,`fw-bold`],[1,`card-body`],[1,`card-text`,3,`innerHTML`],[1,`card-text`],[1,`row`],[1,`col-sm-6`],[`type`,`text`,`formControlName`,`Command`,1,`w-100`,`form-control`,3,`placeholder`],[1,`row`,`mt-2`],[`type`,`text`,`formControlName`,`payload`,1,`w-100`,`form-control`,3,`placeholder`],[1,`card-footer`,`d-flex`,`justify-content-end`],[`translate`,`tools.rawcommand-zigate.button.send`,1,`btn`,`btn-primary`,3,`click`,`disabled`],[`translate`,`tools.rawcommand-zigate.error`]],template:function(o,n){o&1&&(Pu(0,`form`,0),XD(1,`
  `),Pu(2,`div`,1),XD(3,`
    `),Qu(4,`div`,2),XD(5,`
    `),Pu(6,`div`,3),XD(7,`
      `),Qu(8,`p`,4),rL(9,`translate`),XD(10,`
      `),Pu(11,`div`,5),XD(12,`
        `),Pu(13,`div`,6),XD(14,`
          `),Pu(15,`div`,7),XD(16,`
            `),Pu(17,`div`),XD(18,`
              `),Pu(19,`input`,8),rL(20,`translate`),MO(),Mv(),XD(21,`
              `),DD(22,dr,3,0),Mv(),XD(23,`
          `),Mv(),XD(24,`
        `),Mv(),XD(25,`
        `),Pu(26,`div`,9),XD(27,`
          `),Pu(28,`div`,7),XD(29,`
            `),Pu(30,`div`),XD(31,`
              `),Pu(32,`input`,10),rL(33,`translate`),MO(),Mv(),XD(34,`
              `),DD(35,sr,3,0),Mv(),XD(36,`
          `),Mv(),XD(37,`
        `),Mv(),XD(38,`
      `),Mv(),XD(39,`
    `),Mv(),XD(40,`
    `),Pu(41,`div`,11),XD(42,`
      `),Pu(43,`button`,12),tp(`click`,function(){return n.putCommand()}),Mv(),XD(44,`
    `),Mv(),XD(45,`
  `),Mv(),XD(46,`
`),Mv(),XD(47,`
`)),o&2&&(xv(`formGroup`,n.form),xC(8),xv(`innerHTML`,aL(9,9,`tools.rawcommand-zigate.subtitle`),HR),xC(11),xv(`placeholder`,Uz(aL(20,11,`tools.rawcommand-zigate.command`))),RO(),xC(3),ID(n.form.controls.Command.dirty&&!n.form.controls.Command.valid?22:-1),xC(10),xv(`placeholder`,Uz(aL(33,13,`tools.rawcommand-zigate.payload`))),RO(),xC(3),ID(n.form.controls.payload.dirty&&!n.form.controls.payload.valid?35:-1),xC(8),xv(`disabled`,!n.form.valid))},dependencies:[ry,yp,Zo$1,oy,wf,Nf,$J,ZJ],encapsulation:2,changeDetection:1})}return i})();var mr=[`panel`];var pr=(i,d)=>d._NwkId;var _r=(i,d)=>d.time;var fi=(i,d)=>d.value;function xr(i,d){if(i&1&&XD(0),i&2){let t=ND().$implicit;Fv(`
              \xB7 `,t.Model,`
            `)}}function ur(i,d){i&1&&(XD(0),rL(1,`translate`)),i&2&&Fv(`
              \xB7 `,aL(1,1,`tools.cmd.enddevice`),`
            `)}function gr(i,d){if(i&1){let t=iz();XD(0,`
        `),Pu(1,`button`,10),tp(`click`,function(){let n=Wk(t).$implicit,s=ND();return $k(s.select(n))}),XD(2,`
          `),Pu(3,`b`),XD(4),Mv(),XD(5,`
          `),Pu(6,`span`,11),XD(7,`
            `),Pu(8,`span`,12),XD(9),Mv(),XD(10,`
            `),DD(11,xr,1,1),DD(12,ur,2,3),Mv(),XD(13,`
        `),Mv(),XD(14,`
      `)}if(i&2){let t=d.$implicit,o=ND();xC(),UD(`active`,o.device?._NwkId===t._NwkId),Yu(`aria-current`,o.device?._NwkId===t._NwkId?`true`:null),xC(3),Lv(t.ZDeviceName||t._NwkId),xC(5),Lv(t._NwkId),xC(2),ID(t.Model?11:-1),xC(),ID(t.LogicalType!==`Router`?12:-1)}}function fr(i,d){i&1&&(XD(0,`
      `),Pu(1,`section`,7),XD(2,`
        `),Qu(3,`div`,13),XD(4,`
      `),Mv(),XD(5,`
    `))}function Cr(i,d){if(i&1&&XD(0),i&2){let t=ND(2);Fv(`
                \xB7 `,t.device.Model,`
              `)}}function vr(i,d){i&1&&(XD(0,`
          `),Pu(1,`div`,15),Qu(2,`span`,16),Mv(),XD(3,`
        `))}function hr(i,d){i&1&&(XD(0,`
          `),Qu(1,`div`,17),XD(2,`
        `))}function br(i,d){if(i&1){let t=iz();XD(0,`
                `),Pu(1,`div`,15),XD(2,`
                  `),Pu(3,`div`,19),XD(4),rL(5,`translate`),Pu(6,`span`,11),XD(7),Mv(),XD(8,`
                  `),Mv(),XD(9,`
                  `),Pu(10,`div`,20),XD(11,`
                    `),Pu(12,`button`,21),tp(`click`,function(){let n=Wk(t).$implicit,s=ND(4);return $k(s.send(`On`,n))}),XD(13),rL(14,`translate`),Mv(),XD(15,`
                    `),Pu(16,`button`,21),tp(`click`,function(){let n=Wk(t).$implicit,s=ND(4);return $k(s.send(`Off`,n))}),XD(17),rL(18,`translate`),Mv(),XD(19,`
                    `),Pu(20,`button`,21),tp(`click`,function(){let n=Wk(t).$implicit,s=ND(4);return $k(s.send(`Toggle`,n))}),XD(21),rL(22,`translate`),Mv(),XD(23,`
                  `),Mv(),XD(24,`
                `),Mv(),XD(25,`
              `)}if(i&2){let t=d.$implicit;xC(4),Fv(`
                    `,aL(5,5,`tools.cmd.power`)),xC(3),Lv(t),xC(6),Fv(`
                      `,aL(14,7,`tools.cmd.on`),`
                    `),xC(4),Fv(`
                      `,aL(18,9,`tools.cmd.off`),`
                    `),xC(4),Fv(`
                      `,aL(22,11,`tools.cmd.toggle`),`
                    `)}}function wr(i,d){if(i&1){let t=iz();XD(0,`
                `),Pu(1,`div`,15),XD(2,`
                  `),Pu(3,`label`,22),XD(4),rL(5,`translate`),Pu(6,`span`,11),XD(7,`SetLevel · %`),Mv()(),XD(8,`
                  `),Pu(9,`div`,20),XD(10,`
                    `),Pu(11,`input`,23),MO(),rI(`ngModelChange`,function(n){Wk(t);let s=ND(4);return jz(s.level,n)||(s.level=n),$k(n)}),Mv(),XD(12,`
                    `),Pu(13,`span`,24),XD(14),Mv(),XD(15,`
                    `),Pu(16,`button`,25),tp(`click`,function(){Wk(t);let n=ND(4);return $k(n.send(`SetLevel`,`LvlControl`,+n.level))}),XD(17),rL(18,`translate`),Mv(),XD(19,`
                  `),Mv(),XD(20,`
                `),Mv(),XD(21,`
              `)}if(i&2){let t=ND(4);xC(4),Lv(aL(5,4,`tools.cmd.level`)),xC(7),iI(`ngModel`,t.level),RO(),xC(3),Fv(``,t.level,` %`),xC(3),Fv(`
                      `,aL(18,6,`tools.cmd.send`),`
                    `)}}function Sr(i,d){if(i&1){let t=iz();XD(0,`
                `),Pu(1,`div`,15),XD(2,`
                  `),Pu(3,`div`,19),XD(4),rL(5,`translate`),Pu(6,`span`,11),XD(7,`WindowCovering`),Mv(),XD(8,`
                  `),Mv(),XD(9,`
                  `),Pu(10,`div`,20),XD(11,`
                    `),Pu(12,`button`,21),tp(`click`,function(){Wk(t);let n=ND(4);return $k(n.send(`On`,`WindowCovering`))}),XD(13),rL(14,`translate`),Mv(),XD(15,`
                    `),Pu(16,`button`,21),tp(`click`,function(){Wk(t);let n=ND(4);return $k(n.send(`Off`,`WindowCovering`))}),XD(17),rL(18,`translate`),Mv(),XD(19,`
                    `),Pu(20,`button`,21),tp(`click`,function(){Wk(t);let n=ND(4);return $k(n.send(`Stop`,`WindowCovering`))}),XD(21),rL(22,`translate`),Mv(),XD(23,`
                  `),Mv(),XD(24,`
                `),Mv(),XD(25,`
                `),Pu(26,`div`,15),XD(27,`
                  `),Pu(28,`label`,26),XD(29),rL(30,`translate`),Pu(31,`span`,11),XD(32,`SetLevel · %`),Mv()(),XD(33,`
                  `),Pu(34,`div`,20),XD(35,`
                    `),Pu(36,`input`,27),MO(),rI(`ngModelChange`,function(n){Wk(t);let s=ND(4);return jz(s.cover,n)||(s.cover=n),$k(n)}),Mv(),XD(37,`
                    `),Pu(38,`span`,24),XD(39),Mv(),XD(40,`
                    `),Pu(41,`button`,25),tp(`click`,function(){Wk(t);let n=ND(4);return $k(n.send(`SetLevel`,`WindowCovering`,+n.cover))}),XD(42),rL(43,`translate`),Mv(),XD(44,`
                  `),Mv(),XD(45,`
                `),Mv(),XD(46,`
              `)}if(i&2){let t=ND(4);xC(4),Fv(`
                    `,aL(5,8,`tools.cmd.cover`)),xC(9),Fv(`
                      `,aL(14,10,`tools.cmd.open`),`
                    `),xC(4),Fv(`
                      `,aL(18,12,`tools.cmd.close`),`
                    `),xC(4),Fv(`
                      `,aL(22,14,`tools.cmd.stop`),`
                    `),xC(8),Lv(aL(30,16,`tools.cmd.coverlevel`)),xC(7),iI(`ngModel`,t.cover),RO(),xC(3),Fv(``,t.cover,` %`),xC(3),Fv(`
                      `,aL(43,18,`tools.cmd.send`),`
                    `)}}function yr(i,d){if(i&1){let t=iz();XD(0,`
                `),Pu(1,`div`,15),XD(2,`
                  `),Pu(3,`label`,28),XD(4),rL(5,`translate`),Pu(6,`span`,11),XD(7,`SetPoint · °C`),Mv()(),XD(8,`
                  `),Pu(9,`div`,20),XD(10,`
                    `),Pu(11,`input`,29),MO(),rI(`ngModelChange`,function(n){Wk(t);let s=ND(4);return jz(s.setpoint,n)||(s.setpoint=n),$k(n)}),Mv(),XD(12,`
                    `),Pu(13,`span`,24),XD(14,`°C`),Mv(),XD(15,`
                    `),Pu(16,`button`,25),tp(`click`,function(){Wk(t);let n=ND(4);return $k(n.send(`SetPoint`,`ThermoSetpoint`,+n.setpoint))}),XD(17),rL(18,`translate`),Mv(),XD(19,`
                  `),Mv(),XD(20,`
                `),Mv(),XD(21,`
              `)}if(i&2){let t=ND(4);xC(4),Lv(aL(5,3,`tools.cmd.setpoint`)),xC(7),iI(`ngModel`,t.setpoint),RO(),xC(6),Fv(`
                      `,aL(18,5,`tools.cmd.send`),`
                    `)}}function Er(i,d){if(i&1){let t=iz();XD(0,`
                `),Pu(1,`div`,15),XD(2,`
                  `),Pu(3,`label`,30),XD(4),rL(5,`translate`),Pu(6,`span`,11),XD(7),Mv()(),XD(8,`
                  `),Pu(9,`div`,20),XD(10,`
                    `),Pu(11,`input`,31),MO(),rI(`ngModelChange`,function(n){Wk(t);let s=ND(4);return jz(s.color,n)||(s.color=n),$k(n)}),Mv(),XD(12,`
                    `),Pu(13,`input`,32),rL(14,`translate`),MO(),rI(`ngModelChange`,function(n){Wk(t);let s=ND(4);return jz(s.brightness,n)||(s.brightness=n),$k(n)}),Mv(),XD(15,`
                    `),Pu(16,`span`,24),XD(17),Mv(),XD(18,`
                    `),Pu(19,`button`,25),tp(`click`,function(){let n=Wk(t).$implicit,s=ND(4);return $k(s.sendColor(n))}),XD(20),rL(21,`translate`),Mv(),XD(22,`
                  `),Mv(),XD(23,`
                `),Mv(),XD(24,`
              `)}if(i&2){let t=d.$implicit,o=ND(4);xC(3),xv(`for`,`cmd-color-`+t),xC(),Lv(aL(5,9,`tools.cmd.colour`)),xC(3),Lv(t),xC(4),xv(`id`,`cmd-color-`+t),iI(`ngModel`,o.color),RO(),xC(2),iI(`ngModel`,o.brightness),Yu(`aria-label`,aL(14,11,`tools.cmd.brightness`)),RO(),xC(4),Fv(``,o.brightness,` %`),xC(3),Fv(`
                      `,aL(21,13,`tools.cmd.send`),`
                    `)}}function Tr(i,d){if(i&1&&(XD(0,`
                        `),Pu(1,`option`,35),XD(2),rL(3,`translate`),Mv(),XD(4,`
                      `)),i&2){let t=d.$implicit;xC(),xv(`ngValue`,t.value),xC(),Lv(aL(3,2,t.label))}}function Pr(i,d){if(i&1){let t=iz();XD(0,`
                `),Pu(1,`div`,15),XD(2,`
                  `),Pu(3,`label`,33),XD(4),rL(5,`translate`),Pu(6,`span`,11),XD(7,`PowerStateAfterOffOn`),Mv()(),XD(8,`
                  `),Pu(9,`div`,20),XD(10,`
                    `),Pu(11,`select`,34),MO(),rI(`ngModelChange`,function(n){Wk(t);let s=ND(4);return jz(s.powerOn,n)||(s.powerOn=n),$k(n)}),XD(12,`
                      `),TD(13,Tr,5,4,null,null,fi),Mv(),XD(15,`
                    `),Pu(16,`button`,25),tp(`click`,function(){Wk(t);let n=ND(4);return $k(n.send(`PowerStateAfterOffOn`,null,n.powerOn))}),XD(17),rL(18,`translate`),Mv(),XD(19,`
                  `),Mv(),XD(20,`
                `),Mv(),XD(21,`
              `)}if(i&2){let t=ND(4);xC(4),Lv(aL(5,3,`tools.cmd.poweron`)),xC(7),iI(`ngModel`,t.powerOn),RO(),xC(2),AD(t.powerOnModes),xC(4),Fv(`
                      `,aL(18,5,`tools.cmd.send`),`
                    `)}}function Ir(i,d){if(i&1){let t=iz();XD(0,`
            `),Pu(1,`details`,18),tp(`toggle`,function(n){Wk(t);let s=ND(3);return $k(s.toggled(`commands`,n))}),XD(2,`
              `),Pu(3,`summary`),XD(4),rL(5,`translate`),Mv(),XD(6,`
              `),TD(7,br,26,13,null,null,Y_),DD(9,wr,22,8),DD(10,Sr,47,20),DD(11,yr,22,7),TD(12,Er,25,15,null,null,Y_),DD(14,Pr,22,7),Mv(),XD(15,`
          `)}if(i&2){let t=ND(3);xC(),xv(`open`,!t.collapsed.commands),xC(3),Lv(aL(5,6,`tools.cmd.section.commands`)),xC(3),AD(t.switchTypes),xC(2),ID(t.hasType(`LvlControl`)?9:-1),xC(),ID(t.hasType(`WindowCovering`)?10:-1),xC(),ID(t.hasType(`ThermoSetpoint`)?11:-1),xC(),AD(t.colorTypes),xC(2),ID(t.has(`PowerStateAfterOffOn`)?14:-1)}}function kr(i,d){if(i&1){let t=iz();XD(0,`
                    `),Pu(1,`button`,21),tp(`click`,function(){Wk(t);let n=ND(4);return $k(n.send(`Identify`,null))}),XD(2),rL(3,`translate`),Mv(),XD(4,`
                  `)}i&2&&(xC(2),Fv(`
                      `,aL(3,1,`tools.cmd.identify.button`),`
                    `))}function Mr(i,d){if(i&1&&(XD(0,`
                        `),Pu(1,`option`,35),XD(2),rL(3,`translate`),Mv(),XD(4,`
                      `)),i&2){let t=d.$implicit;xC(),xv(`ngValue`,t.value),xC(),Lv(aL(3,2,t.label))}}function Or(i,d){if(i&1){let t=iz();XD(0,`
                    `),Pu(1,`select`,37),MO(),rI(`ngModelChange`,function(n){Wk(t);let s=ND(4);return jz(s.effect,n)||(s.effect=n),$k(n)}),XD(2,`
                      `),TD(3,Mr,5,4,null,null,fi),Mv(),XD(5,`
                    `),Pu(6,`button`,25),tp(`click`,function(){Wk(t);let n=ND(4);return $k(n.send(`IdentifyEffect`,null,n.effect))}),XD(7),rL(8,`translate`),Mv(),XD(9,`
                  `)}if(i&2){let t=ND(4);xC(),iI(`ngModel`,t.effect),RO(),xC(2),AD(t.effects),xC(4),Fv(`
                      `,aL(8,2,`tools.cmd.send`),`
                    `)}}function Nr(i,d){if(i&1){let t=iz();XD(0,`
            `),Pu(1,`details`,18),tp(`toggle`,function(n){Wk(t);let s=ND(3);return $k(s.toggled(`identify`,n))}),XD(2,`
              `),Pu(3,`summary`),XD(4),rL(5,`translate`),Mv(),XD(6,`
              `),Pu(7,`div`,15),XD(8,`
                `),Pu(9,`label`,36),XD(10),rL(11,`translate`),Mv(),XD(12,`
                `),Pu(13,`div`,20),XD(14,`
                  `),DD(15,kr,5,3),DD(16,Or,10,4),Mv(),XD(17,`
              `),Mv(),XD(18,`
            `),Mv(),XD(19,`
          `)}if(i&2){let t=ND(3);xC(),xv(`open`,!t.collapsed.identify),xC(3),Lv(aL(5,5,`tools.cmd.identify`)),xC(6),Lv(aL(11,7,`tools.cmd.identify`)),xC(5),ID(t.has(`Identify`)?15:-1),xC(),ID(t.has(`IdentifyEffect`)?16:-1)}}function Br(i,d){if(i&1&&(XD(0,`
          `),DD(1,Ir,16,8),DD(2,Nr,20,9)),i&2){let t=ND(2);xC(),ID(t.hasDeviceCommands?1:-1),xC(),ID(t.has(`Identify`)||t.has(`IdentifyEffect`)?2:-1)}}function Fr(i,d){if(i&1){let t=iz();XD(0,`
                `),Pu(1,`input`,61),rL(2,`translate`),rL(3,`translate`),MO(),rI(`ngModelChange`,function(n){Wk(t);let s=ND(3);return jz(s.raw.group,n)||(s.raw.group=n),$k(n)}),Mv(),XD(4,`
              `)}if(i&2){let t=ND(3);xC(),iI(`ngModel`,t.raw.group),xv(`placeholder`,aL(2,3,`tools.cmd.raw.groupid`)),Yu(`aria-label`,aL(3,5,`tools.cmd.raw.groupid`)),RO()}}function Vr(i,d){if(i&1){let t=iz();XD(0,`
          `),Pu(1,`div`,38),XD(2,`
            `),Pu(3,`h3`,39),XD(4),rL(5,`translate`),Mv(),XD(6,`
            `),Qu(7,`p`,40),XD(8,`
            `),Pu(9,`div`,41),XD(10,`
              `),Pu(11,`div`),XD(12,`
                `),Qu(13,`label`,42),XD(14,`
                `),Pu(15,`input`,43),MO(),rI(`ngModelChange`,function(n){Wk(t);let s=ND(2);return jz(s.raw.ProfileId,n)||(s.raw.ProfileId=n),$k(n)}),Mv(),XD(16,`
              `),Mv(),XD(17,`
              `),Pu(18,`div`),XD(19,`
                `),Qu(20,`label`,44),XD(21,`
                `),Pu(22,`input`,45),MO(),rI(`ngModelChange`,function(n){Wk(t);let s=ND(2);return jz(s.raw.ClusterId,n)||(s.raw.ClusterId=n),$k(n)}),Mv(),XD(23,`
              `),Mv(),XD(24,`
              `),Pu(25,`div`),XD(26,`
                `),Qu(27,`label`,46),XD(28,`
                `),Pu(29,`input`,47),MO(),rI(`ngModelChange`,function(n){Wk(t);let s=ND(2);return jz(s.raw.SourceEp,n)||(s.raw.SourceEp=n),$k(n)}),Mv(),XD(30,`
              `),Mv(),XD(31,`
              `),Pu(32,`div`),XD(33,`
                `),Qu(34,`label`,48),XD(35,`
                `),Pu(36,`input`,49),MO(),rI(`ngModelChange`,function(n){Wk(t);let s=ND(2);return jz(s.raw.TargetEp,n)||(s.raw.TargetEp=n),$k(n)}),Mv(),XD(37,`
              `),Mv(),XD(38,`
              `),Pu(39,`div`),XD(40,`
                `),Qu(41,`label`,50),XD(42,`
                `),Pu(43,`input`,51),MO(),rI(`ngModelChange`,function(n){Wk(t);let s=ND(2);return jz(s.raw.Sqn,n)||(s.raw.Sqn=n),$k(n)}),Mv(),XD(44,`
              `),Mv(),XD(45,`
            `),Mv(),XD(46,`
            `),Pu(47,`div`,52),XD(48,`
              `),Pu(49,`div`,53),XD(50,`
                `),Pu(51,`input`,54),MO(),rI(`ngModelChange`,function(n){Wk(t);let s=ND(2);return jz(s.raw.GroupAddressFlag,n)||(s.raw.GroupAddressFlag=n),$k(n)}),Mv(),XD(52,`
                `),Qu(53,`label`,55),XD(54,`
              `),Mv(),XD(55,`
              `),DD(56,Fr,5,7),Pu(57,`div`,53),XD(58,`
                `),Pu(59,`input`,56),MO(),rI(`ngModelChange`,function(n){Wk(t);let s=ND(2);return jz(s.raw.AckMode,n)||(s.raw.AckMode=n),$k(n)}),Mv(),XD(60,`
                `),Qu(61,`label`,57),XD(62,`
              `),Mv(),XD(63,`
            `),Mv(),XD(64,`
            `),Pu(65,`div`,58),XD(66,`
              `),Pu(67,`input`,59),rL(68,`translate`),rL(69,`translate`),MO(),rI(`ngModelChange`,function(n){Wk(t);let s=ND(2);return jz(s.raw.Payload,n)||(s.raw.Payload=n),$k(n)}),Mv(),XD(70,`
              `),Pu(71,`button`,60),tp(`click`,function(){Wk(t);let n=ND(2);return $k(n.sendRaw())}),XD(72),rL(73,`translate`),Mv(),XD(74,`
            `),Mv(),XD(75,`
          `),Mv(),XD(76,`
        `)}if(i&2){let t=ND(2);xC(4),Lv(aL(5,14,`tools.cmd.raw.title`)),xC(11),iI(`ngModel`,t.raw.ProfileId),RO(),xC(7),iI(`ngModel`,t.raw.ClusterId),RO(),xC(7),iI(`ngModel`,t.raw.SourceEp),RO(),xC(7),iI(`ngModel`,t.raw.TargetEp),RO(),xC(7),iI(`ngModel`,t.raw.Sqn),RO(),xC(8),iI(`ngModel`,t.raw.GroupAddressFlag),RO(),xC(5),ID(t.raw.GroupAddressFlag?56:-1),xC(3),iI(`ngModel`,t.raw.AckMode),RO(),xC(8),iI(`ngModel`,t.raw.Payload),xv(`placeholder`,aL(68,16,`tools.cmd.raw.payload`)),Yu(`aria-label`,aL(69,18,`tools.cmd.raw.payload`)),RO(),xC(4),xv(`disabled`,!t.rawValid),xC(),Fv(`
                `,aL(73,20,`tools.cmd.raw.send`),`
              `)}}function Ar(i,d){if(i&1&&(XD(0,`
      `),Pu(1,`section`,7,0),XD(3,`
        `),Pu(4,`div`,14),XD(5,`
          `),Pu(6,`div`),XD(7,`
            `),Pu(8,`h2`),XD(9),Mv(),XD(10,`
            `),Pu(11,`span`,11)(12,`span`,12),XD(13),Mv(),XD(14,`
              `),DD(15,Cr,1,1),Mv(),XD(16,`
          `),Mv(),XD(17,`
        `),Mv(),XD(18,`

        `),DD(19,vr,4,0)(20,hr,3,0)(21,Br,3,2),DD(22,Vr,77,22),Mv(),XD(23,`
    `)),i&2){let t=ND();xC(9),Lv(t.device.ZDeviceName||t.device._NwkId),xC(4),Lv(t.device._NwkId),xC(2),ID(t.device.Model?15:-1),xC(4),ID(t.capabilities?t.noCommand?20:21:19),xC(3),ID(t.plugin?.Zigpy?22:-1)}}function Dr(i,d){if(i&1&&(XD(0,`
        `),Pu(1,`div`,62),XD(2,`
          `),Pu(3,`span`,12),XD(4),rL(5,`date`),Mv(),XD(6,`
          `),Pu(7,`span`),XD(8),Mv(),XD(9,`
          `),Pu(10,`span`,12),XD(11),Mv(),XD(12,`
          `),Pu(13,`span`,63),XD(14),rL(15,`translate`),Mv(),XD(16,`
        `),Mv(),XD(17,`
      `)),i&2){let t=d.$implicit;xC(4),Lv(sL(5,8,t.time,`HH:mm:ss`)),xC(4),Lv(t.device),xC(3),Lv(t.text),xC(2),UD(`text-bg-success`,t.ok)(`text-bg-danger`,!t.ok),xC(),Fv(`
            `,aL(15,11,t.ok?`tools.cmd.log.sent`:`tools.cmd.log.failed`),`
          `)}}function Rr(i,d){i&1&&(XD(0,`
        `),Qu(1,`p`,64),XD(2,`
      `))}function Lr(i,d){i&1&&(XD(0,`
      `),Qu(1,`app-raw-command`),XD(2,`
    `))}var jr=[`Switch`,`LivoloSWL`,`LivoloSWR`];var Wr=[`ColorControlRGBWW`,`ColorControlWW`,`ColorControlRGB`];var Ci=(()=>{class i{apiService;toastr;translate;panelRef;plugin;devices=[];search=``;device=null;capabilities=null;sent=[];level=50;cover=50;setpoint=20;color=`#ffd9a0`;brightness=80;effect=`00`;powerOn=`01`;collapsed=zr();raw={ProfileId:`0104`,ClusterId:`0006`,SourceEp:`01`,TargetEp:`01`,Sqn:`55`,Payload:``,GroupAddressFlag:!1,AckMode:!1,group:``};effects=[{value:`00`,label:`tools.cmd.effect.blink`},{value:`01`,label:`tools.cmd.effect.breathe`},{value:`02`,label:`tools.cmd.effect.okay`},{value:`0b`,label:`tools.cmd.effect.channel`},{value:`fe`,label:`tools.cmd.effect.finish`},{value:`ff`,label:`tools.cmd.effect.stop`}];powerOnModes=[{value:`00`,label:`tools.cmd.poweron.off`},{value:`01`,label:`tools.cmd.poweron.on`},{value:`02`,label:`tools.cmd.poweron.toggle`},{value:`ff`,label:`tools.cmd.poweron.previous`}];constructor(t,o,n){this.apiService=t,this.toastr=o,this.translate=n}ngOnInit(){this.apiService.getPlugin().subscribe(t=>this.plugin=t),this.apiService.getZDevices().subscribe(t=>{this.devices=(t??[]).filter(o=>o._NwkId!==`0000`&&o.LogicalType!==`Coordinator`).sort((o,n)=>+(n.LogicalType===`Router`)-+(o.LogicalType===`Router`)||(o.ZDeviceName||o._NwkId).localeCompare(n.ZDeviceName||n._NwkId))})}get shown(){let t=this.search.trim().toLowerCase();return t?this.devices.filter(o=>[o.ZDeviceName,o._NwkId,o.Model].some(n=>n?.toLowerCase().includes(t))):this.devices}get switchTypes(){return this.types.filter(t=>jr.includes(t))}get colorTypes(){return this.types.filter(t=>Wr.includes(t))}hasType(t){return this.types.includes(t)}get hasDeviceCommands(){return this.switchTypes.length>0||this.colorTypes.length>0||[`LvlControl`,`WindowCovering`,`ThermoSetpoint`].some(t=>this.hasType(t))||this.has(`PowerStateAfterOffOn`)}toggled(t,o){let n=!o.target.open;if(this.collapsed[t]!==n){this.collapsed=x(w({},this.collapsed),{[t]:n});try{localStorage.setItem(vi,JSON.stringify(this.collapsed))}catch(s){}}}get noCommand(){return!!this.capabilities&&!this.capabilities.Capabilities?.length}has(t){return(this.capabilities?.Capabilities??[]).some(o=>o.actuator===t)}select(t){this.device=t,this.capabilities=null,this.raw.TargetEp=t.Ep?.[0]?.Ep??`01`,setTimeout(()=>{let o=this.panelRef?.nativeElement;o&&o.getBoundingClientRect().top>window.innerHeight&&o.scrollIntoView({behavior:`smooth`,block:`start`})}),this.apiService.getDevCap(t._NwkId).subscribe(o=>this.capabilities=o)}send(t,o,n=null,s=null){if(!this.device)return;let x={NwkId:this.device._NwkId,Command:t,Value:typeof n==`number`?Math.round(n).toString(16):n,Color:s};x.Type=o;let y=[t,o,n!==null?String(n):null,s].filter(R=>R).join(` · `);this.track(this.apiService.putDevCommand(x),y)}sendColor(t){let o=this.color.replace(`#`,``),[n,s,x]=[0,2,4].map(y=>parseInt(o.slice(y,y+2),16));this.send(`SetColor`,t,this.brightness,`rgb(${n},${s},${x})`)}sendRaw(){if(!this.device)return;let t={TargetAddr:this.raw.GroupAddressFlag?this.raw.group:this.device._NwkId,GroupAddressFlag:this.raw.GroupAddressFlag,AckMode:this.raw.AckMode,ProfileId:this.raw.ProfileId,ClusterId:this.raw.ClusterId,SourceEp:this.raw.SourceEp,TargetEp:this.raw.TargetEp,Sqn:this.raw.Sqn,Payload:this.raw.Payload},o=`raw ${t.ProfileId} / ${t.ClusterId} \xB7 ${t.TargetAddr} ep ${t.TargetEp} \xB7 ${t.Payload}`;this.track(this.apiService.putCommandRawZigpy(t),o)}get rawValid(){let t=o=>/^[0-9A-Fa-f]+$/.test(o??``);return[`ProfileId`,`ClusterId`,`SourceEp`,`TargetEp`,`Sqn`,`Payload`].every(o=>t(this.raw[o]))&&(!this.raw.GroupAddressFlag||t(this.raw.group))}get types(){return this.capabilities?.Types??[]}track(t,o){let n={time:/* @__PURE__ */ new Date,device:this.device?this.device.ZDeviceName||this.device._NwkId:``,text:o,ok:!0};t.subscribe({next:()=>{this.sent.unshift(n),this.toastr.success(this.translate.instant(`api.global.succes.commandsent.notify`))},error:()=>this.sent.unshift(x(w({},n),{ok:!1}))})}static ɵfac=function(o){return new(o||i)(He$1(ete),He$1(sx),He$1(no$1))};static ɵcmp=$u({type:i,selectors:[[`app-command`]],viewQuery:function(o,n){if(o&1&&OD(mr,5),o&2){let s;Ov(s=_v())&&(n.panelRef=s.first)}},standalone:!1,decls:35,vars:13,consts:[[`panel`,``],[`active`,`command`],[1,`command-layout`],[1,`card`,`device-list`],[`type`,`search`,1,`form-control`,`mb-2`,3,`ngModelChange`,`ngModel`,`placeholder`],[1,`devices`],[1,`main`],[1,`card`],[1,`card-body`,`pb-2`],[`translate`,`tools.cmd.log.title`,1,`card-title`],[`type`,`button`,1,`device`,3,`click`],[1,`sub`],[1,`font-monospace`],[`translate`,`tools.cmd.pick`,1,`card-body`,`hint`],[1,`device-head`],[1,`row-cap`],[`role`,`status`,1,`spinner-border`,`spinner-border-sm`,`text-primary`],[`translate`,`tools.cmd.none`,1,`row-cap`,`hint`],[1,`section`,3,`toggle`,`open`],[1,`cap-label`],[1,`cap-controls`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`],[`for`,`cmd-level`,1,`cap-label`],[`id`,`cmd-level`,`type`,`range`,`min`,`0`,`max`,`100`,1,`form-range`,3,`ngModelChange`,`ngModel`],[1,`value`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`],[`for`,`cmd-cover`,1,`cap-label`],[`id`,`cmd-cover`,`type`,`range`,`min`,`0`,`max`,`100`,1,`form-range`,3,`ngModelChange`,`ngModel`],[`for`,`cmd-setpoint`,1,`cap-label`],[`id`,`cmd-setpoint`,`type`,`number`,`min`,`5`,`max`,`35`,1,`form-control`,`narrow`,3,`ngModelChange`,`ngModel`],[1,`cap-label`,3,`for`],[`type`,`color`,1,`form-control`,`form-control-color`,3,`ngModelChange`,`id`,`ngModel`],[`type`,`range`,`min`,`0`,`max`,`100`,1,`form-range`,3,`ngModelChange`,`ngModel`],[`for`,`cmd-poweron`,1,`cap-label`],[`id`,`cmd-poweron`,1,`form-select`,`narrow-select`,3,`ngModelChange`,`ngModel`],[3,`ngValue`],[`for`,`cmd-effect`,1,`cap-label`],[`id`,`cmd-effect`,1,`form-select`,`narrow-select`,3,`ngModelChange`,`ngModel`],[1,`raw`],[1,`section-title`],[`translate`,`tools.cmd.raw.hint`,1,`hint`,`px-3`],[1,`raw-grid`],[`for`,`raw-profile`,`translate`,`tools.cmd.raw.profile`,1,`form-label`],[`id`,`raw-profile`,1,`form-control`,`font-monospace`,3,`ngModelChange`,`ngModel`],[`for`,`raw-cluster`,`translate`,`tools.cmd.raw.cluster`,1,`form-label`],[`id`,`raw-cluster`,1,`form-control`,`font-monospace`,3,`ngModelChange`,`ngModel`],[`for`,`raw-src`,`translate`,`tools.cmd.raw.sourceep`,1,`form-label`],[`id`,`raw-src`,1,`form-control`,`font-monospace`,3,`ngModelChange`,`ngModel`],[`for`,`raw-tgt`,`translate`,`tools.cmd.raw.targetep`,1,`form-label`],[`id`,`raw-tgt`,1,`form-control`,`font-monospace`,3,`ngModelChange`,`ngModel`],[`for`,`raw-sqn`,`translate`,`tools.cmd.raw.sqn`,1,`form-label`],[`id`,`raw-sqn`,1,`form-control`,`font-monospace`,3,`ngModelChange`,`ngModel`],[1,`raw-options`],[1,`form-check`,`form-switch`],[`type`,`checkbox`,`id`,`raw-group`,1,`form-check-input`,3,`ngModelChange`,`ngModel`],[`for`,`raw-group`,`translate`,`tools.cmd.raw.togroup`,1,`form-check-label`],[`type`,`checkbox`,`id`,`raw-ack`,1,`form-check-input`,3,`ngModelChange`,`ngModel`],[`for`,`raw-ack`,`translate`,`tools.cmd.raw.ack`,1,`form-check-label`],[1,`raw-send`],[1,`form-control`,`font-monospace`,3,`ngModelChange`,`ngModel`,`placeholder`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`,`disabled`],[1,`form-control`,`font-monospace`,`narrow`,3,`ngModelChange`,`ngModel`,`placeholder`],[1,`log-row`],[1,`badge`,`rounded-pill`],[`translate`,`tools.cmd.log.empty`,1,`hint`,`px-3`,`pb-3`]],template:function(o,n){o&1&&(Qu(0,`app-admin-tabs`,1),XD(1,`

`),Pu(2,`div`,2),XD(3,`
  `),Pu(4,`nav`,3),rL(5,`translate`),XD(6,`
    `),Pu(7,`input`,4),rL(8,`translate`),rL(9,`translate`),MO(),rI(`ngModelChange`,function(x){return jz(n.search,x)||(n.search=x),x}),Mv(),XD(10,`
    `),Pu(11,`div`,5),XD(12,`
      `),TD(13,gr,15,7,null,null,pr),Mv(),XD(15,`
  `),Mv(),XD(16,`

  `),Pu(17,`div`,6),XD(18,`
    `),DD(19,fr,6,0)(20,Ar,24,5),Pu(21,`section`,7),XD(22,`
      `),Pu(23,`div`,8),XD(24,`
        `),Qu(25,`h2`,9),XD(26,`
      `),Mv(),XD(27,`
      `),TD(28,Dr,18,13,null,null,_r,!1,Rr,3,0),Mv(),XD(31,`

    `),DD(32,Lr,3,0),Mv(),XD(33,`
`),Mv(),XD(34,`
`)),o&2&&(xC(4),Yu(`aria-label`,aL(5,7,`tools.cmd.devices`)),xC(3),iI(`ngModel`,n.search),xv(`placeholder`,aL(8,9,`tools.cmd.search`)),Yu(`aria-label`,aL(9,11,`tools.cmd.search`)),RO(),xC(6),AD(n.shown),xC(6),ID(n.device?20:19),xC(9),AD(n.sent),xC(4),ID(n.plugin&&!n.plugin.Zigpy?32:-1))},dependencies:[Wp,qp,yp,If,Mf,Lg,Hr$1,Zo$1,gf,hf,bo$1,$J,me,gi,T1,ZJ],styles:[`.command-layout[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1.25rem;align-items:flex-start}.device-list[_ngcontent-%COMP%]{flex:1 1 16rem;padding:.625rem}@media(width>=768px){.device-list[_ngcontent-%COMP%]{max-width:19rem}}.devices[_ngcontent-%COMP%]{max-height:70vh;overflow-y:auto}.device[_ngcontent-%COMP%]{display:block;width:100%;min-height:2.75rem;padding:.5rem .625rem;color:var(--%NS%bs-body-color);text-align:left;background:none;border:0;border-radius:var(--%NS%bs-border-radius)}.device[_ngcontent-%COMP%]   b[_ngcontent-%COMP%]{display:block;font-size:.8125rem;font-weight:600}.device[_ngcontent-%COMP%]:hover{background-color:var(--%NS%bs-tertiary-bg)}.device.active[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle)}.device.active[_ngcontent-%COMP%]   b[_ngcontent-%COMP%]{color:var(--%NS%bs-primary-text-emphasis)}.sub[_ngcontent-%COMP%]{display:block;font-size:.75rem;color:var(--%NS%bs-secondary-color)}.hint[_ngcontent-%COMP%]{font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.main[_ngcontent-%COMP%]{display:flex;flex:999 1 32rem;flex-direction:column;gap:1.25rem;min-width:0}.card-title[_ngcontent-%COMP%]{margin:0;font-size:1rem;font-weight:600}.device-head[_ngcontent-%COMP%]{padding:.875rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.device-head[_ngcontent-%COMP%]   h2[_ngcontent-%COMP%]{margin:0;font-size:1.125rem;font-weight:600}.row-cap[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 1.25rem;align-items:center;padding:.75rem 1rem;border-top:1px solid var(--%NS%bs-border-color-translucent)}.row-cap[_ngcontent-%COMP%]:first-of-type{border-top:0}.cap-label[_ngcontent-%COMP%]{flex:0 0 10rem;margin:0;font-size:.875rem;font-weight:600}.cap-label[_ngcontent-%COMP%]   .sub[_ngcontent-%COMP%]{font-weight:400}.cap-controls[_ngcontent-%COMP%]{display:flex;flex:1 1 18rem;flex-wrap:wrap;gap:.5rem .75rem;align-items:center;min-width:0}.cap-controls[_ngcontent-%COMP%]   .form-range[_ngcontent-%COMP%]{flex:1 1 10rem}.value[_ngcontent-%COMP%]{min-width:3rem;font-size:.875rem;font-variant-numeric:tabular-nums}.narrow[_ngcontent-%COMP%]{width:7rem}.narrow-select[_ngcontent-%COMP%]{width:auto;min-width:10rem}.section[_ngcontent-%COMP%]{border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.section[_ngcontent-%COMP%]   summary[_ngcontent-%COMP%]{padding:.75rem 1rem;font-size:.875rem;font-weight:600;cursor:pointer}.section[open][_ngcontent-%COMP%]   summary[_ngcontent-%COMP%]{padding-bottom:.25rem}.section-title[_ngcontent-%COMP%]{margin:0;padding:.75rem 1rem .25rem;font-size:.875rem;font-weight:600}.raw-grid[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem;padding:0 1rem .75rem}.raw-grid[_ngcontent-%COMP%] > div[_ngcontent-%COMP%]{flex:1 1 7rem}.raw-grid[_ngcontent-%COMP%]   .form-label[_ngcontent-%COMP%]{margin-bottom:.25rem;font-size:.75rem;font-weight:600}.raw-options[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 1.5rem;align-items:center;padding:0 1rem .75rem;font-size:.875rem}.raw-options[_ngcontent-%COMP%]   .form-check[_ngcontent-%COMP%]{margin:0}.raw-send[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;padding:0 1rem 1rem}.raw-send[_ngcontent-%COMP%]   .form-control[_ngcontent-%COMP%]{flex:1 1 16rem}.log-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.25rem .875rem;align-items:center;padding:.5rem 1rem;font-size:.8125rem;border-top:1px solid var(--%NS%bs-border-color-translucent)}`],changeDetection:1})}return i})();var vi=`z4d.tools.command.collapsed`;function zr(){try{let i=JSON.parse(localStorage.getItem(vi)??`{}`);return{commands:i?.commands===!0,identify:i?.identify===!0}}catch(i){return{commands:!1,identify:!1}}}var Gr=[`*`];var Je=(()=>{class i{static ɵfac=function(o){return new(o||i)};static ɵcmp=$u({type:i,selectors:[[`app-firmware-warning`]],standalone:!1,ngContentSelectors:Gr,decls:14,vars:0,consts:[[`role`,`alert`,1,`alert`,`alert-danger`,`firmware-warning`,`d-flex`,`gap-3`],[`aria-hidden`,`true`,1,`fas`,`fa-exclamation-triangle`,`fa-2x`,`flex-shrink-0`],[1,`flex-grow-1`],[`translate`,`admin.firmware.warning.title`,1,`h5`,`alert-heading`,`fw-bold`,`mb-2`],[`translate`,`admin.firmware.warning.text`,1,`mb-2`]],template:function(o,n){o&1&&(oz(),Pu(0,`div`,0),XD(1,`
  `),Qu(2,`i`,1),XD(3,`
  `),Pu(4,`div`,2),XD(5,`
    `),Qu(6,`h2`,3),XD(7,`
    `),Qu(8,`p`,4),XD(9,`
    `),az(10),XD(11,`
  `),Mv(),XD(12,`
`),Mv(),XD(13,`
`))},dependencies:[$J],styles:[`.firmware-warning[_ngcontent-%COMP%]{border-width:2px;border-color:var(--%NS%bs-danger)}`],changeDetection:1})}return i})();var $r=i=>({file:i});var ot=i=>({count:i});var qr=(i,d)=>({active:i,queued:d});var wi=i=>({time:i});var Zr=(i,d)=>d.IEEE;var Hr=(i,d)=>d.FileName;var Qe=(i,d)=>d.Nwkid;var Ur=(i,d)=>d.IEEE+d.EndTime;function Jr(i,d){if(i&1){let t=iz();XD(0,`
            `),Pu(1,`button`,18),tp(`click`,function(){let n=Wk(t).$implicit,s=ND();return $k(s.selectBrand(n))}),XD(2),Pu(3,`span`,19),XD(4),Mv(),XD(5,`
            `),Mv(),XD(6,`
          `)}if(i&2){let t=d.$implicit,o=ND();xC(),UD(`active`,t===o.selectedBrand),xC(),Fv(`
              `,t,`
              `),xC(2),Lv(o.firmwaresByBrand[t].length)}}function Qr(i,d){i&1&&(XD(0,`
            `),Qu(1,`div`,20),XD(2,`
          `))}function Yr(i,d){if(i&1&&(XD(0,`
          `),Pu(1,`span`,21),XD(2),Mv(),XD(3,`
        `)),i&2){let t=ND();xC(2),Fv(` (`,t.selectedBrand,`)`)}}function Kr(i,d){if(i&1){let t=iz();XD(0,`
              `),Pu(1,`button`,22),tp(`click`,function(){let n=Wk(t).$implicit,s=ND(2);return $k(s.selectFirmware(n))}),XD(2,`
                `),Pu(3,`div`,23),XD(4),Mv(),XD(5,`
                `),Pu(6,`div`,24),XD(7),rL(8,`translate`),rL(9,`uppercase`),rL(10,`translate`),rL(11,`uppercase`),Mv(),XD(12,`
                `),Pu(13,`div`,25),XD(14),Mv(),XD(15,`
              `),Mv(),XD(16,`
            `)}if(i&2){let t=d.$implicit,o=ND(2);xC(),UD(`active`,t===o.selectedFirmware),xC(3),Lv(t.FileName),xC(3),eI(`
                  `,aL(8,11,`admin.firmware.imagetype`),` 0x`,aL(9,13,t.ImageType),` \xB7
                  `,aL(10,15,`admin.firmware.version`),` 0x`,aL(11,17,t.Version),`
                `),xC(7),eI(`
                  App `,t.ApplicationRelease,`.`,t.ApplicationBuild,` \xB7 Stack
                  `,t.StackRelease,`.`,t.StackBuild,`
                `)}}function Xr(i,d){if(i&1&&(XD(0,`
          `),Pu(1,`div`,10),XD(2,`
            `),TD(3,Kr,17,19,null,null,Hr),Mv(),XD(5,`
        `)),i&2){let t=ND();xC(3),AD(t.firmwaresByBrand[t.selectedBrand])}}function el(i,d){i&1&&(XD(0,`
          `),Qu(1,`p`,26),XD(2,`
        `))}function tl(i,d){if(i&1&&(XD(0,`
          `),Pu(1,`span`,21),XD(2),rL(3,`uppercase`),rL(4,`uppercase`),Mv(),XD(5,`
        `)),i&2){let t=ND();xC(2),QD(`
            (0x`,aL(3,2,t.selectedFirmware.ManufCode),` / 0x`,aL(4,4,t.selectedFirmware.ImageType),`)`)}}function il(i,d){i&1&&(XD(0,`
          `),Qu(1,`p`,27),XD(2,`
        `))}function nl(i,d){i&1&&(XD(0,`
          `),Pu(1,`p`,28),Qu(2,`i`,29),Mv(),XD(3,`
        `))}function ol(i,d){if(i&1&&(XD(0,`
                      `),Pu(1,`span`,35),XD(2),Mv(),XD(3,`
                    `)),i&2){let t=ND().$implicit;xC(2),Fv(`0x`,t.currentVersion)}}function al(i,d){i&1&&(XD(0,`
                        `),Qu(1,`span`,36),XD(2,`
                      `))}function rl(i,d){i&1&&(XD(0,`
                        `),Qu(1,`span`,37),XD(2,`
                      `))}function ll(i,d){i&1&&(XD(0,`
                        `),Qu(1,`span`,38),XD(2,`
                      `))}function dl(i,d){if(i&1&&(XD(0,`
                          `),Pu(1,`span`,40),XD(2),rL(3,`translate`),Mv(),XD(4,`
                        `)),i&2){let t=ND(2).$implicit;xC(2),Lv(sL(3,1,`admin.firmware.device.otherfile`,Kz(4,$r,t.request?.FileName)))}}function sl(i,d){if(i&1&&(XD(0,`
                        `),Pu(1,`span`,39),XD(2),rL(3,`translate`),Mv(),XD(4,`
                        `),DD(5,dl,5,6)),i&2){let t=ND().$implicit,o=ND(2);xC(2),Lv(aL(3,2,`admin.firmware.state.`+t.request?.State)),xC(3),ID(t.request?.FileName!==o.selectedFirmware.FileName?5:-1)}}function cl(i,d){i&1&&(XD(0,`
                        `),Qu(1,`span`,41),XD(2,`
                      `))}function ml(i,d){if(i&1){let t=iz();XD(0,`
              `),Pu(1,`label`,30),XD(2,`
                `),Pu(3,`input`,31),tp(`change`,function(){let n=Wk(t).$implicit,s=ND(2);return $k(s.toggle(n))}),Mv(),XD(4,`
                `),Pu(5,`span`,32),XD(6,`
                  `),Pu(7,`span`,33),XD(8),Pu(9,`span`,25),XD(10),Mv(),XD(11,`
                  `),Mv(),XD(12,`
                  `),Pu(13,`span`,34),XD(14,`
                    `),DD(15,ol,4,1),DD(16,al,3,0)(17,rl,3,0)(18,ll,3,0)(19,sl,6,4)(20,cl,3,0),XD(21,`
                  `),Mv(),XD(22,`
                `),Mv(),XD(23,`
              `),Mv(),XD(24,`
            `)}if(i&2){let t,o=d.$implicit,n=ND(2);xC(),UD(`list-group-item-action`,n.selectable(o))(`text-muted`,!n.selectable(o)&&!n.selected.has(o.Nwkid)),xC(2),xv(`checked`,n.selected.has(o.Nwkid))(`disabled`,!n.selectable(o)&&!n.selected.has(o.Nwkid)),xC(5),Fv(`
                    `,o.DeviceName||o.Nwkid,`
                    `),xC(2),QD(``,o.Nwkid,`/`,o.Ep),xC(5),ID(o.currentVersion?15:-1),xC(),ID((t=o.status)===`update`?16:t===`uptodate`?17:t===`newer`?18:t===`busy`?19:20)}}function pl(i,d){i&1&&(XD(0,`
              `),Qu(1,`p`,42),XD(2,`
            `))}function _l(i,d){if(i&1&&(XD(0,`
                  `),Pu(1,`div`,45),XD(2),rL(3,`translate`),Mv(),XD(4,`
                `)),i&2){let t=d.$implicit;xC(2),tI(`
                    `,t.DeviceName||t.Nwkid,` `,t.Nwkid,`/`,t.Ep,` \xB7
                    `,aL(3,5,`admin.firmware.imagetype`),` `,t.imageTypes,`
                  `)}}function xl(i,d){if(i&1&&(XD(0,`
                `),TD(1,_l,5,7,null,null,Qe)),i&2){let t=ND(3);xC(),AD(t.otherDevices)}}function ul(i,d){if(i&1){let t=iz();XD(0,`
              `),Pu(1,`button`,43),tp(`click`,function(){Wk(t);let n=ND(2);return $k(n.showOtherDevices=!n.showOtherDevices)}),XD(2,`
                `),Qu(3,`i`,44),XD(4),rL(5,`translate`),Mv(),XD(6,`
              `),DD(7,xl,3,0)}if(i&2){let t=ND(2);xC(3),xv(`ngClass`,t.showOtherDevices?`fa-caret-down`:`fa-caret-right`),xC(),Fv(`
                `,sL(5,3,`admin.firmware.device.other`,Kz(6,ot,t.otherDevices.length)),`
              `),xC(3),ID(t.showOtherDevices?7:-1)}}function gl(i,d){if(i&1&&(XD(0,`
                  `),Pu(1,`div`,45),XD(2),Mv(),XD(3,`
                `)),i&2){let t=d.$implicit;xC(2),JD(`
                    `,t.DeviceName||t.Nwkid,` `,t.Nwkid,`/`,t.Ep,`
                  `)}}function fl(i,d){if(i&1&&(XD(0,`
                `),TD(1,gl,4,3,null,null,Qe)),i&2){let t=ND(3);xC(),AD(t.excludedDevices)}}function Cl(i,d){if(i&1){let t=iz();XD(0,`
              `),Pu(1,`button`,43),tp(`click`,function(){Wk(t);let n=ND(2);return $k(n.showExcludedDevices=!n.showExcludedDevices)}),XD(2,`
                `),Qu(3,`i`,44),XD(4),rL(5,`translate`),Mv(),XD(6,`
              `),DD(7,fl,3,0)}if(i&2){let t=ND(2);xC(3),xv(`ngClass`,t.showExcludedDevices?`fa-caret-down`:`fa-caret-right`),xC(),Fv(`
                `,sL(5,3,`admin.firmware.device.excluded`,Kz(6,ot,t.excludedDevices.length)),`
              `),xC(3),ID(t.showExcludedDevices?7:-1)}}function vl(i,d){if(i&1&&(XD(0,`
          `),Pu(1,`div`,10),XD(2,`
            `),TD(3,ml,25,11,null,null,Qe,!1,pl,3,0),DD(6,ul,8,8),DD(7,Cl,8,8),Mv(),XD(8,`
        `)),i&2){let t=ND();xC(3),AD(t.devices),xC(3),ID(t.otherDevices.length?6:-1),xC(),ID(t.excludedDevices.length?7:-1)}}function hl(i,d){if(i&1){let t=iz();XD(0,`
        `),Pu(1,`div`,46),XD(2,`
          `),Pu(3,`div`,47),XD(4,`
            `),Pu(5,`input`,48),tp(`change`,function(n){Wk(t);let s=ND();return $k(s.setForce(n.target.checked))}),Mv(),XD(6,`
            `),Qu(7,`label`,49),XD(8,`
          `),Mv(),XD(9,`
          `),Pu(10,`button`,50),tp(`click`,function(){Wk(t);let n=ND(),s=lz(93);return $k(n.open(s))}),XD(11),rL(12,`translate`),Mv(),XD(13,`
        `),Mv(),XD(14,`
      `)}if(i&2){let t=ND();xC(5),xv(`checked`,t.force),xC(5),xv(`disabled`,t.selected.size===0),xC(),Fv(`
            `,sL(12,3,`admin.firmware.button.update.selected`,Kz(6,ot,t.selected.size)),`
          `)}}function bl(i,d){if(i&1&&(XD(0,`
          `),Pu(1,`span`,51),XD(2),rL(3,`translate`),Mv(),XD(4,`
        `)),i&2){let t=ND();xC(2),Lv(sL(3,1,`admin.firmware.transfers.summary`,Xz(4,qr,t.activeCount,t.queuedCount)))}}function wl(i,d){if(i&1&&(XD(0,`
                  `),Pu(1,`span`,61),XD(2),rL(3,`date`),rL(4,`translate`),Mv(),XD(5,`
                `)),i&2){let t=ND().$implicit;xC(2),Lv(sL(4,4,`admin.firmware.transfers.since`,Kz(7,wi,sL(3,1,t.QueuedTime*1e3,`HH:mm`))))}}function Sl(i,d){if(i&1&&(XD(0),rL(1,`number`),rL(2,`translate`)),i&2){let t=ND(3).$implicit,o=ND();QD(`
                      \xB7 `,sL(1,2,d,`1.0-0`),` B/s \xB7
                      `,sL(2,5,`admin.firmware.transfers.left`,Kz(8,wi,o.duration(o.timeLeft(t)))),`
                    `)}}function yl(i,d){if(i&1&&(XD(0,`
                  `),Pu(1,`div`,59),XD(2),DD(3,Sl,3,10),Mv(),XD(4,`
                `)),i&2){let t,o=ND(2).$implicit,n=ND();xC(2),JD(`
                    `,n.percent(o),` % · `,n.kilobytes(o.Offset),` / `,n.kilobytes(o.Size),` KB
                    `),xC(),ID((t=o.State===`Transfer`&&n.speed(o))?3:-1,t)}}function El(i,d){if(i&1&&(XD(0,`
                  `),Pu(1,`div`,59),XD(2),Mv(),XD(3,`
                `)),i&2){let t=ND(2).$implicit,o=ND();xC(2),Fv(``,o.percent(t),` %`)}}function Tl(i,d){if(i&1&&(XD(0,`
                `),Pu(1,`div`,62),XD(2,`
                  `),Qu(3,`div`,63),XD(4,`
                `),Mv(),XD(5,`
                `),DD(6,yl,5,4)(7,El,4,1)),i&2){let t=ND().$implicit,o=ND();xC(),Yu(`aria-valuenow`,o.percent(t)),xC(2),HD(`width`,o.percent(t),`%`),UD(`bg-danger`,t.State===`Stalled`),xC(3),ID(t.Size?6:7)}}function Pl(i,d){if(i&1){let t=iz();XD(0,`
            `),Pu(1,`div`,52),tp(`click`,function(){let n=Wk(t).$implicit,s=ND();return $k(s.showRequest(n))})(`keydown.enter`,function(){let n=Wk(t).$implicit,s=ND();return $k(s.showRequest(n))}),XD(2,`
              `),Pu(3,`div`,53),XD(4,`
                `),Pu(5,`span`,54),XD(6),Mv(),XD(7,`
                `),Pu(8,`span`,55),XD(9,`
                  `),Pu(10,`span`,25),XD(11),Mv(),XD(12,`
                  `),Pu(13,`button`,56),rL(14,`translate`),rL(15,`translate`),tp(`click`,function(n){let s=Wk(t).$implicit,x=ND(),y=lz(96);return n.stopPropagation(),$k(x.cancel(s,y))}),XD(16,`
                    `),Qu(17,`i`,57),XD(18,`
                  `),Mv(),XD(19,`
                `),Mv(),XD(20,`
              `),Mv(),XD(21,`
              `),Pu(22,`div`,58),XD(23),Mv(),XD(24,`
              `),Pu(25,`div`,59),XD(26,`
                `),Pu(27,`span`,60),XD(28),rL(29,`translate`),Mv(),XD(30,`
                `),DD(31,wl,6,9),Mv(),XD(32,`
              `),DD(33,Tl,8,6),Mv(),XD(34,`
          `)}if(i&2){let t=d.$implicit,o=ND();xC(),UD(`list-group-item-primary`,o.isSelectedFirmware(t)),xC(5),Lv(t.Name),xC(5),Lv(t.NwkId),xC(2),xv(`title`,aL(14,11,`admin.firmware.cancel.button`)),Yu(`aria-label`,aL(15,13,`admin.firmware.cancel.button`)),xC(10),Lv(t.FileName),xC(4),xv(`ngClass`,o.stateClass(t)),xC(),Lv(aL(29,15,`admin.firmware.state.`+t.State)),xC(3),ID(t.State===`Queued`||t.State===`Waiting`||t.State===`Stalled`?31:-1),xC(2),ID(t.State===`Transfer`||t.State===`Stalled`?33:-1)}}function Il(i,d){if(i&1&&(XD(0,`
            `),Pu(1,`div`,64),XD(2),Mv(),XD(3,`
          `)),i&2){let t=ND();xC(2),QD(``,t.legacyDevice,` `,t.legacyProgress)}}function kl(i,d){i&1&&(XD(0,`
            `),Qu(1,`p`,65),XD(2,`
          `))}function Ml(i,d){if(i&1&&(XD(0,`
              `),Pu(1,`div`,64),XD(2,`
                `),Pu(3,`div`,67),XD(4,`
                  `),Pu(5,`span`,54),XD(6),Mv(),XD(7,`
                  `),Pu(8,`span`,68),XD(9),Mv(),XD(10,`
                `),Mv(),XD(11,`
                `),Pu(12,`div`,69),XD(13),rL(14,`date`),Mv(),XD(15,`
              `),Mv(),XD(16,`
            `)),i&2){let t=d.$implicit,o=ND(2);xC(),UD(`list-group-item-primary`,o.isSelectedFirmware(t)),xC(5),Lv(t.Name),xC(2),xv(`ngClass`,o.outcomeClass(t)),xC(),Lv(o.outcome(t)),xC(4),QD(`
                  `,t.EndTime===void 0?null:sL(14,7,t.EndTime*1e3,`dd/MM HH:mm`),` \xB7
                  `,t.FileName,`
                `)}}function Ol(i,d){if(i&1&&(XD(0,`
          `),Qu(1,`div`,66),XD(2,`
          `),Pu(3,`div`,10),XD(4,`
            `),TD(5,Ml,17,10,null,null,Ur),Mv(),XD(7,`
        `)),i&2){let t=ND();xC(5),AD(t.finished)}}function Nl(i,d){i&1&&(XD(0,`
        `),Qu(1,`div`,79),XD(2,`
      `))}function Bl(i,d){if(i&1&&(XD(0,`
          `),Pu(1,`li`),XD(2),Mv(),XD(3,`
        `)),i&2){let t=d.$implicit;xC(2),QD(``,t.DeviceName||t.Nwkid,` - Nwkid : `,t.Nwkid)}}function Fl(i,d){if(i&1){let t=iz();XD(0,`
    `),Pu(1,`div`,70),XD(2,`
      `),Qu(3,`h4`,71),XD(4,`
      `),Pu(5,`button`,72),tp(`click`,function(){let n=Wk(t).$implicit;return $k(n.dismiss(`Cross click`))}),Mv(),XD(6,`
    `),Mv(),XD(7,`
    `),Pu(8,`div`,73),XD(9,`
      `),Pu(10,`div`),XD(11),rL(12,`translate`),Mv(),XD(13,`
      `),Pu(14,`div`,74),XD(15),rL(16,`translate`),Mv(),XD(17,`
      `),DD(18,Nl,3,0),Pu(19,`div`,74),XD(20),rL(21,`translate`),Mv(),XD(22,`
      `),Pu(23,`ul`,75),XD(24,`
        `),TD(25,Bl,4,2,null,null,Qe),Mv(),XD(27,`
    `),Mv(),XD(28,`
    `),Pu(29,`div`,76),XD(30,`
      `),Pu(31,`button`,77),tp(`click`,function(){let n=Wk(t).$implicit;return $k(n.close(`ok`))}),Mv(),XD(32,`
      `),Pu(33,`button`,78),tp(`click`,function(){let n=Wk(t).$implicit;return $k(n.dismiss(`cancel`))}),Mv(),XD(34,`
    `),Mv(),XD(35,`
  `)}if(i&2){let t=ND();xC(11),QD(``,aL(12,6,`admin.firmware.alert.brand`),` `,t.selectedBrand),xC(4),QD(``,aL(16,8,`admin.firmware.alert.filename`),` `,t.selectedFirmware?.FileName),xC(3),ID(t.force?18:-1),xC(2),Lv(aL(21,10,`admin.firmware.alert.list.devices`)),xC(5),AD(t.devicesModal)}}function Vl(i,d){i&1&&(XD(0,`
        `),Qu(1,`div`,84),XD(2,`
      `))}function Al(i,d){if(i&1){let t=iz();XD(0,`
    `),Pu(1,`div`,70),XD(2,`
      `),Qu(3,`h4`,80),XD(4,`
      `),Pu(5,`button`,72),tp(`click`,function(){let n=Wk(t).$implicit;return $k(n.dismiss(`Cross click`))}),Mv(),XD(6,`
    `),Mv(),XD(7,`
    `),Pu(8,`div`,73),XD(9,`
      `),Pu(10,`div`),XD(11),Mv(),XD(12,`
      `),Pu(13,`div`,74),XD(14),rL(15,`translate`),Mv(),XD(16,`
      `),DD(17,Vl,3,0),Qu(18,`div`,81),XD(19,`
    `),Mv(),XD(20,`
    `),Pu(21,`div`,76),XD(22,`
      `),Pu(23,`button`,82),tp(`click`,function(){let n=Wk(t).$implicit;return $k(n.close(`ok`))}),Mv(),XD(24,`
      `),Pu(25,`button`,83),tp(`click`,function(){let n=Wk(t).$implicit;return $k(n.dismiss(`cancel`))}),Mv(),XD(26,`
    `),Mv(),XD(27,`
  `)}if(i&2){let t=ND();xC(11),QD(``,t.requestToCancel?.Name,` - Nwkid : `,t.requestToCancel?.NwkId),xC(3),QD(``,aL(15,5,`admin.firmware.alert.filename`),` `,t.requestToCancel?.FileName),xC(3),ID(t.requestToCancel?.State===`Transfer`?17:-1)}}var Dl=5e3;var bi=3e4;var Rl=[`Success`,`Failed`,`Aborted`,`More`,`Timeout`,`Dropped`,`Not needed`,`Cancelled`];var Si=(()=>{class i extends p{apiService;translate;toastr;modalService;firmwaresByBrand={};brands=[];selectedBrand=``;selectedFirmware=null;devices=null;otherDevices=[];showOtherDevices=!1;excludedDevices=[];showExcludedDevices=!1;selected=/* @__PURE__ */ new Set;force=!1;requests=[];finished=[];legacyDevice=``;legacyProgress=``;clockOffset=0;devicesModal=[];requestToCancel=null;constructor(t,o,n,s){super(),this.apiService=t,this.translate=o,this.toastr=n,this.modalService=s}ngOnInit(){this.subs.sink=this.apiService.getOtaFirmware().subscribe(t=>{this.firmwaresByBrand=t[0]??{},this.brands=Object.keys(this.firmwaresByBrand).sort((o,n)=>o.localeCompare(n))}),this.subs.sink=Ti$1(()=>this.apiService.getPluginhealth()).pipe(nn$1(t=>this.setTransfers(t)),U0({delay:()=>mn$1(this.busy?Dl:bi)}),Cd({delay:bi})).subscribe()}get busy(){return this.requests.length>0||!!this.legacyDevice}get activeCount(){return this.requests.filter(t=>t.Status===`Active`).length}get queuedCount(){return this.requests.length-this.activeCount}get selectedDevices(){return(this.devices??[]).filter(t=>this.selected.has(t.Nwkid))}selectBrand(t){t!==this.selectedBrand&&(this.selectedBrand=t,this.selectedFirmware=null,this.clearDevices())}selectFirmware(t){t!==this.selectedFirmware&&(this.selectedFirmware=t,this.clearDevices(),this.subs.sink=this.apiService.getDeviceByOtaFirmware(t.ManufCode).subscribe(o=>{if(t!==this.selectedFirmware)return;let n=x=>x.ExcludedFiles?.includes(t.FileName);this.excludedDevices=(o??[]).filter(n);let s=(o??[]).filter(x=>!n(x)).map(x=>this.withStatus(x,t));this.devices=s.filter(x=>x.status!==`other`),this.otherDevices=s.filter(x=>x.status===`other`)}))}showRequest(t){for(let o of this.brands){let n=this.firmwaresByBrand[o].find(s=>s.FileName===t.FileName);if(n){this.selectBrand(o),this.selectFirmware(n);return}}}selectable(t){switch(t.status){case`update`:case`unknown`:return!0;case`uptodate`:case`newer`:return this.force;default:return!1}}toggle(t){this.selected.has(t.Nwkid)?this.selected.delete(t.Nwkid):this.selectable(t)&&this.selected.add(t.Nwkid)}setForce(t){this.force=t,this.selectedDevices.filter(o=>!this.selectable(o)).forEach(o=>this.selected.delete(o.Nwkid))}open(t){this.devicesModal=this.selectedDevices,this.modalService.open(t,{ariaLabelledBy:`modal-basic-title`}).result.then(()=>this.updateFirmware(),()=>{})}updateFirmware(){let t=this.selectedFirmware;if(!t)return;let o=this.devicesModal.map(n=>({Brand:this.selectedBrand,Ep:n.Ep,FileName:t.FileName,NwkId:n.Nwkid,ForceUpdate:this.force}));this.apiService.putOtaFirmware(o).subscribe(n=>{this.reportResults(n),this.selected.clear(),this.subs.sink=this.apiService.getPluginhealth().subscribe(s=>this.setTransfers(s))})}cancel(t,o){this.requestToCancel=t,this.modalService.open(o,{ariaLabelledBy:`modal-cancel-title`}).result.then(()=>this.cancelFirmware(t),()=>{})}isSelectedFirmware(t){return!!this.selectedFirmware&&t.FileName===this.selectedFirmware.FileName}percent(t){if(t.Size!==void 0&&t.Size>0&&t.Offset!==void 0)return Math.min(100,Math.round(t.Offset/t.Size*100));let o=parseInt(t.Progress,10);return isNaN(o)?0:o}speed(t){if(!t.StartTime||t.Offset===void 0)return null;let o=this.pluginNow()-t.StartTime,n=t.Offset-(t.StartOffset??0);return o>0&&n>0?n/o:null}timeLeft(t){let o=this.speed(t);return o&&t.Size!==void 0&&t.Offset!==void 0?(t.Size-t.Offset)/o:null}kilobytes(t){return((t??0)/1024).toFixed(1)}duration(t){if(t===null)return``;let o=Math.max(1,Math.round(t/60));return o<60?`${o} min`:`${Math.floor(o/60)} h ${o%60} min`}outcome(t){return Rl.includes(t.Progress)?this.translate.instant(`admin.firmware.outcome.`+t.Progress):t.Progress}outcomeClass(t){switch(t.Progress){case`Success`:return`text-bg-success`;case`Not needed`:case`Cancelled`:return`text-bg-secondary`;default:return`text-bg-danger`}}stateClass(t){switch(t.State){case`Transfer`:return`text-bg-primary`;case`Notifying`:return`text-bg-info`;case`Waiting`:return`text-bg-warning`;case`Stalled`:return`text-bg-danger`;default:return`text-bg-secondary`}}pluginNow(){return Date.now()/1e3+this.clockOffset}clearDevices(){this.devices=null,this.otherDevices=[],this.showOtherDevices=!1,this.excludedDevices=[],this.showExcludedDevices=!1,this.selected.clear()}setTransfers(t){this.requests=t?.OTAupdateRequests??[],this.finished=t?.OTAupdateFinished??[];let o=t&&!(`OTAupdateRequests`in t);this.legacyDevice=o?t.OTAupdateDevice:null,this.legacyProgress=o?t.OTAupdateProgress:null,t?.OTAupdateTime&&(this.clockOffset=t.OTAupdateTime-Date.now()/1e3);let n=this.selectedFirmware;this.devices&&n&&(this.devices=this.devices.map(s=>this.withStatus(s,n)),this.devices.filter(s=>!this.selectable(s)).forEach(s=>this.selected.delete(s.Nwkid)))}withStatus(t,o){let n=this.queriedImages(t),s=n.map(Se=>`0x`+Se.ImageType).join(`, `),x$1=n.find(Se=>this.isImageOf(Se,o));if(n.length&&!x$1)return x(w({},t),{status:`other`,imageTypes:s});let y=x$1?.CurrentFileVersion,R=this.requests.find(Se=>Se.NwkId===t.Nwkid);if(R)return x(w({},t),{status:`busy`,request:R,currentVersion:y,imageTypes:s});if(!y)return x(w({},t),{status:`unknown`,imageTypes:s});let G=parseInt(y,16),re=parseInt(o.Version,16),Pi=G<re?`update`:G===re?`uptodate`:`newer`;return x(w({},t),{status:Pi,currentVersion:y,imageTypes:s})}queriedImages(t){return t.Images?.length?t.Images:t.ImageType?[{ImageType:t.ImageType,ManufCode:``,CurrentFileVersion:t.CurrentFileVersion}]:[]}isImageOf(t,o){return parseInt(t.ImageType,16)!==parseInt(o.ImageType,16)?!1:!t.ManufCode||parseInt(t.ManufCode,16)===parseInt(o.ManufCode,16)}cancelFirmware(t){this.apiService.deleteOtaFirmware(t.NwkId).subscribe(o=>{(o?.Results??[]).forEach(n=>{let s=t.Name||n.NwkId;n.Status===`Cancelled`?this.toastr.success(this.translate.instant(`admin.firmware.result.cancelled`,{name:s})):this.toastr.warning(n.Reason,this.translate.instant(`admin.firmware.result.notcancelled`,{name:s}))}),this.subs.sink=this.apiService.getPluginhealth().subscribe(n=>this.setTransfers(n))})}reportResults(t){if(!t?.Results){this.toastr.success(this.translate.instant(`admin.firmware.notify`));return}t.Results.forEach(o=>{let s=this.devicesModal.find(x=>x.Nwkid===o.NwkId)?.DeviceName||o.NwkId;o.Status===`Queued`?this.toastr.success(this.translate.instant(`admin.firmware.result.queued`,{name:s})):this.toastr.warning(o.Reason,this.translate.instant(`admin.firmware.result.rejected`,{name:s}))})}static ɵfac=function(o){return new(o||i)(He$1(ete),He$1(no$1),He$1(sx),He$1(K0))};static ɵcmp=$u({type:i,selectors:[[`app-firmware`]],standalone:!1,features:[wD],decls:99,vars:17,consts:[[`content`,``],[`cancelContent`,``],[`active`,`firmware`],[`routerLink`,`/admin/firmware/updates`,`translate`,`admin.firmware.updates.link`],[1,`row`,`g-3`],[1,`col-12`,`col-md-6`,`col-xl-2`],[1,`card`,`h-100`,`firmware-column`],[`translate`,`admin.firmware.column.brands`,1,`card-header`,`fw-bold`],[1,`card-body`,`p-0`],[1,`card-text`,`small`,`px-3`,`pt-2`,3,`innerHTML`],[1,`list-group`,`list-group-flush`],[1,`col-12`,`col-md-6`,`col-xl-3`],[1,`card-header`,`fw-bold`],[`translate`,`admin.firmware.column.firmware`],[1,`col-12`,`col-md-6`,`col-xl-4`],[`translate`,`admin.firmware.column.devices`],[1,`card-header`,`fw-bold`,`d-flex`,`justify-content-between`,`align-items-center`],[`translate`,`admin.firmware.column.transfers`],[`type`,`button`,1,`list-group-item`,`list-group-item-action`,`d-flex`,`justify-content-between`,`align-items-center`,3,`click`],[1,`badge`,`rounded-pill`,`text-bg-light`],[`translate`,`admin.firmware.nofirmware`,1,`list-group-item`,`text-muted`],[1,`fw-normal`],[`type`,`button`,1,`list-group-item`,`list-group-item-action`,3,`click`],[1,`text-break`,`small`,`fw-semibold`],[1,`small`],[1,`small`,`opacity-75`],[`translate`,`admin.firmware.select.brand`,1,`text-muted`,`p-3`,`mb-0`],[`translate`,`admin.firmware.select.firmware`,1,`text-muted`,`p-3`,`mb-0`],[1,`text-muted`,`p-3`,`mb-0`],[1,`fa`,`fa-spinner`,`fa-spin`],[1,`list-group-item`,`d-flex`,`gap-2`,`align-items-start`],[`type`,`checkbox`,1,`form-check-input`,`flex-shrink-0`,`mt-1`,3,`change`,`checked`,`disabled`],[1,`flex-grow-1`],[1,`d-block`],[1,`d-block`,`small`],[1,`me-1`],[`translate`,`admin.firmware.device.update`,1,`badge`,`text-bg-success`],[`translate`,`admin.firmware.device.uptodate`,1,`badge`,`text-bg-secondary`],[`translate`,`admin.firmware.device.newer`,1,`badge`,`text-bg-warning`],[1,`badge`,`text-bg-primary`],[1,`ms-1`,`text-break`],[`translate`,`admin.firmware.device.unknown`,1,`badge`,`text-bg-light`,`border`],[`translate`,`admin.firmware.nodevice`,1,`text-muted`,`p-3`,`mb-0`],[`type`,`button`,1,`list-group-item`,`list-group-item-action`,`small`,`text-muted`,3,`click`],[1,`fa`,`me-1`,3,`ngClass`],[1,`list-group-item`,`small`,`text-muted`],[1,`card-footer`,`d-flex`,`justify-content-between`,`align-items-center`,`text-body`],[1,`form-check`,`mb-0`],[`type`,`checkbox`,`id`,`force`,1,`form-check-input`,3,`change`,`checked`],[`for`,`force`,`translate`,`admin.firmware.force`,1,`form-check-label`],[1,`btn`,`btn-primary`,3,`click`,`disabled`],[1,`fw-normal`,`small`],[`role`,`button`,`tabindex`,`0`,1,`list-group-item`,`list-group-item-action`,3,`click`,`keydown.enter`],[1,`d-flex`,`justify-content-between`,`align-items-start`],[1,`text-truncate`],[1,`d-flex`,`align-items-center`,`ms-2`],[`type`,`button`,1,`btn`,`btn-sm`,`btn-link`,`text-danger`,`p-0`,`ms-2`,3,`click`,`title`],[1,`fa`,`fa-xmark`],[1,`small`,`text-truncate`,`opacity-75`],[1,`small`,`mt-1`],[1,`badge`,3,`ngClass`],[1,`ms-1`],[`role`,`progressbar`,`aria-valuemin`,`0`,`aria-valuemax`,`100`,1,`progress`,`mt-1`],[1,`progress-bar`],[1,`list-group-item`,`small`],[`translate`,`admin.firmware.transfers.empty`,1,`text-muted`,`p-3`,`mb-0`],[`translate`,`admin.firmware.transfers.finished`,1,`small`,`fw-bold`,`px-3`,`pt-3`,`pb-1`],[1,`d-flex`,`justify-content-between`],[1,`badge`,`ms-2`,3,`ngClass`],[1,`text-truncate`,`opacity-75`],[1,`modal-header`],[`id`,`modal-basic-title`,`translate`,`admin.firmware.confirm.title`,1,`modal-title`],[`type`,`button`,`aria-label`,`Close`,1,`btn-close`,3,`click`],[1,`modal-body`],[1,`mt-2`],[1,`mb-0`],[1,`modal-footer`],[`type`,`button`,`translate`,`admin.firmware.alert.ok`,1,`btn`,`btn-primary`,3,`click`],[`type`,`button`,`translate`,`admin.firmware.alert.cancel`,1,`btn`,`btn-outline-dark`,3,`click`],[`translate`,`admin.firmware.force`,1,`mt-2`,`text-warning`],[`id`,`modal-cancel-title`,`translate`,`admin.firmware.cancel.title`,1,`modal-title`],[`translate`,`admin.firmware.cancel.again`,1,`mt-2`,`small`,`text-muted`],[`type`,`button`,`translate`,`admin.firmware.cancel.ok`,1,`btn`,`btn-danger`,3,`click`],[`type`,`button`,`translate`,`admin.firmware.cancel.keep`,1,`btn`,`btn-outline-dark`,3,`click`],[`translate`,`admin.firmware.cancel.transfer`,1,`mt-2`]],template:function(o,n){o&1&&(Qu(0,`app-admin-tabs`,2),XD(1,`

`),Pu(2,`app-firmware-warning`),XD(3,`
  `),Qu(4,`a`,3),XD(5,`
`),Mv(),XD(6,`

`),Pu(7,`div`,4),XD(8,`
  `),XD(9,`
  `),Pu(10,`div`,5),XD(11,`
    `),Pu(12,`div`,6),XD(13,`
      `),Qu(14,`div`,7),XD(15,`
      `),Pu(16,`div`,8),XD(17,`
        `),Qu(18,`p`,9),rL(19,`translate`),XD(20,`
        `),Pu(21,`div`,10),XD(22,`
          `),TD(23,Jr,7,4,null,null,Y_,!1,Qr,3,0),Mv(),XD(26,`
      `),Mv(),XD(27,`
    `),Mv(),XD(28,`
  `),Mv(),XD(29,`

  `),XD(30,`
  `),Pu(31,`div`,11),XD(32,`
    `),Pu(33,`div`,6),XD(34,`
      `),Pu(35,`div`,12),XD(36,`
        `),Qu(37,`span`,13),XD(38,`
        `),DD(39,Yr,4,1),Mv(),XD(40,`
      `),Pu(41,`div`,8),XD(42,`
        `),DD(43,Xr,6,0)(44,el,3,0),Mv(),XD(45,`
    `),Mv(),XD(46,`
  `),Mv(),XD(47,`

  `),XD(48,`
  `),Pu(49,`div`,14),XD(50,`
    `),Pu(51,`div`,6),XD(52,`
      `),Pu(53,`div`,12),XD(54,`
        `),Qu(55,`span`,15),XD(56,`
        `),DD(57,tl,6,6),Mv(),XD(58,`
      `),Pu(59,`div`,8),XD(60,`
        `),DD(61,il,3,0)(62,nl,4,0)(63,vl,9,3),Mv(),XD(64,`
      `),DD(65,hl,15,8),Mv(),XD(66,`
  `),Mv(),XD(67,`

  `),XD(68,`
  `),Pu(69,`div`,11),XD(70,`
    `),Pu(71,`div`,6),XD(72,`
      `),Pu(73,`div`,16),XD(74,`
        `),Qu(75,`span`,17),XD(76,`
        `),DD(77,bl,5,7),Mv(),XD(78,`
      `),Pu(79,`div`,8),XD(80,`
        `),Pu(81,`div`,10),XD(82,`
          `),TD(83,Pl,35,17,null,null,Zr),DD(85,Il,4,2),DD(86,kl,3,0),Mv(),XD(87,`
        `),DD(88,Ol,8,0),Mv(),XD(89,`
    `),Mv(),XD(90,`
  `),Mv(),XD(91,`

  `),SD(92,Fl,36,12,`ng-template`,null,0,lL),XD(94,`

  `),SD(95,Al,28,7,`ng-template`,null,1,lL),XD(97,`
`),Mv(),XD(98,`
`)),o&2&&(xC(18),xv(`innerHTML`,aL(19,15,`admin.firmware.subtitle`),HR),xC(5),AD(n.brands),xC(16),ID(n.selectedBrand?39:-1),xC(4),ID(n.selectedBrand?43:44),xC(14),ID(n.selectedFirmware?57:-1),xC(4),ID(n.selectedFirmware?n.devices?63:62:61),xC(4),ID(n.selectedFirmware?65:-1),xC(4),UD(`order-first`,n.busy)(`order-md-0`,n.busy),xC(8),ID(n.requests.length?77:-1),xC(6),AD(n.requests),xC(2),ID(n.legacyDevice?85:-1),xC(),ID(!n.requests.length&&!n.legacyDevice?86:-1),xC(2),ID(n.finished.length?88:-1))},dependencies:[wh,v1,$J,me,Je,C1,A1,T1,ZJ],styles:[`@media(width>=768px){.firmware-column[_ngcontent-%COMP%]{max-height:calc(100vh - 10rem)}.firmware-column[_ngcontent-%COMP%]   .card-body[_ngcontent-%COMP%]{min-height:0;overflow-y:auto}}`],changeDetection:1})}return i})();var Ll=(i,d)=>d.nwkid+d.type;function jl(i,d){i&1&&(XD(0,`
      `),Pu(1,`p`,11),Qu(2,`i`,12),Mv(),XD(3,`
    `))}function Wl(i,d){i&1&&(XD(0,`
      `),Qu(1,`p`,13),XD(2,`
    `))}function zl(i,d){if(i&1&&(XD(0,`
                      `),Pu(1,`a`,30),Qu(2,`i`,31),XD(3),rL(4,`translate`),Mv(),XD(5,`
                    `)),i&2){let t=ND(2).$implicit;xC(),xv(`href`,t.url,YE)(`title`,t.url),xC(2),Lv(aL(4,3,`admin.firmware.updates.download`))}}function Gl(i,d){i&1&&(XD(0,`
                      `),Pu(1,`button`,32),rL(2,`translate`),XD(3,`
                        `),Qu(4,`i`,31),XD(5),rL(6,`translate`),Mv(),XD(7,`
                    `)),i&2&&(xC(),xv(`title`,aL(2,2,`admin.firmware.updates.accept.first`)),xC(4),Fv(``,aL(6,4,`admin.firmware.updates.download`),`
                      `))}function $l(i,d){if(i&1&&(XD(0,`
                    `),DD(1,zl,6,5)(2,Gl,8,6),Pu(3,`div`,29),XD(4),Mv(),XD(5,`
                  `)),i&2){let t=ND().$implicit,o=ND(2);xC(),ID(o.accepted?1:2),xC(3),Lv(t.file)}}function ql(i,d){i&1&&(XD(0,`
                    `),Qu(1,`span`,33),XD(2,`
                  `))}function Zl(i,d){if(i&1&&(XD(0,`
              `),Pu(1,`tr`),XD(2,`
                `),Pu(3,`td`),XD(4,`
                  `),Pu(5,`div`,22),XD(6),Mv(),XD(7,`
                  `),Pu(8,`div`,23),XD(9,`
                    `),Pu(10,`span`,24),XD(11),Mv(),XD(12),Mv(),XD(13,`
                `),Mv(),XD(14,`
                `),Pu(15,`td`,25),XD(16),Mv(),XD(17,`
                `),Pu(18,`td`,26),XD(19),Mv(),XD(20,`
                `),Pu(21,`td`,27),XD(22),Mv(),XD(23,`
                `),Pu(24,`td`,28),XD(25),Mv(),XD(26,`
                `),Pu(27,`td`),XD(28,`
                  `),DD(29,$l,6,2)(30,ql,3,0),Mv(),XD(31,`
              `),Mv(),XD(32,`
            `)),i&2){let t=d.$implicit;xC(6),Lv(t.name),xC(5),Fv(``,t.manufacturer,` · `),xC(),QD(``,t.model,` · `,t.nwkid,`
                  `),xC(4),Lv(t.manufacturer),xC(3),Lv(t.type),xC(3),Lv(t.installed),xC(3),Lv(t.newest),xC(4),ID(t.url?29:30)}}function Hl(i,d){if(i&1&&(XD(0,`
      `),Pu(1,`div`,14),XD(2,`
        `),Pu(3,`table`,15),XD(4,`
          `),Pu(5,`thead`),XD(6,`
            `),Pu(7,`tr`),XD(8,`
              `),Qu(9,`th`,16),XD(10,`
              `),Qu(11,`th`,17),XD(12,`
              `),Qu(13,`th`,18),XD(14,`
              `),Qu(15,`th`,19),XD(16,`
              `),Qu(17,`th`,20),XD(18,`
              `),Qu(19,`th`,21),XD(20,`
            `),Mv(),XD(21,`
          `),Mv(),XD(22,`
          `),Pu(23,`tbody`),XD(24,`
            `),TD(25,Zl,33,9,null,null,Ll),Mv(),XD(27,`
        `),Mv(),XD(28,`
      `),Mv(),XD(29,`
    `)),i&2){let t=ND();xC(25),AD(t.rows)}}function yi(i){return/^\d+$/.test(i??``)?`0x`+Number(i).toString(16).toUpperCase().padStart(8,`0`):i||`—`}function Ul(i){let d=typeof i==`number`?i:/^\d+$/.test(String(i))?Number(i):NaN;return Number.isNaN(d)?String(i):`0x`+d.toString(16).toUpperCase().padStart(4,`0`)}var Ei=(()=>{class i extends p{apiService;rows=[];loading=!0;accepted=!1;constructor(t){super(),this.apiService=t}ngOnInit(){this.subs.sink=this.apiService.getOtaFirmwareAvailable().subscribe({next:t=>{this.rows=o$1(t).map(o=>this.row(o)).sort((o,n)=>o.manufacturer.localeCompare(n.manufacturer)||o.name.localeCompare(n.name)),this.loading=!1},error:()=>this.loading=!1})}row(t){let o=p$1(t.url)?t.url:void 0;return{name:t.zdevicename||t.nwkid,nwkid:t.nwkid,model:t.model&&t.model!==`Unknown`?t.model:`—`,manufacturer:t.manufacturername&&t.manufacturername!==`Unknown`?t.manufacturername:`—`,type:Ul(t.fwtype),installed:yi(t.currentversion),newest:yi(t.newestversion),url:o,file:o?decodeURIComponent(o.split(`?`)[0].split(`/`).pop()||``):void 0}}static ɵfac=function(o){return new(o||i)(He$1(ete))};static ɵcmp=$u({type:i,selectors:[[`app-firmware-updates`]],standalone:!1,features:[wD],decls:33,vars:5,consts:[[`active`,`firmware`],[`translate`,`admin.firmware.updates`,1,`h4`,`mb-1`],[`translate`,`admin.firmware.updates.subtitle`,1,`text-muted`,`mb-3`],[1,`form-check`],[`type`,`checkbox`,`id`,`firmware-accept`,1,`form-check-input`,3,`ngModelChange`,`ngModel`],[`for`,`firmware-accept`,`translate`,`admin.firmware.warning.accept`,1,`form-check-label`,`fw-bold`],[1,`card`,`mb-3`],[`translate`,`admin.firmware.updates.howto.title`,1,`card-header`,`fw-bold`],[1,`card-body`,`small`,3,`innerHTML`],[1,`card`],[1,`card-body`,`p-0`],[1,`text-muted`,`p-3`,`mb-0`],[`aria-hidden`,`true`,1,`fas`,`fa-spinner`,`fa-spin`,`me-2`],[`translate`,`admin.firmware.updates.none`,1,`text-muted`,`p-3`,`mb-0`],[1,`table-responsive`],[1,`table`,`table-sm`,`table-hover`,`align-middle`,`mb-0`],[`scope`,`col`,`translate`,`admin.firmware.updates.col.device`],[`scope`,`col`,`translate`,`admin.firmware.updates.col.manufacturer`,1,`d-none`,`d-lg-table-cell`],[`scope`,`col`,`translate`,`admin.firmware.updates.col.type`,1,`d-none`,`d-md-table-cell`],[`scope`,`col`,`translate`,`admin.firmware.updates.col.installed`,1,`d-none`,`d-sm-table-cell`],[`scope`,`col`,`translate`,`admin.firmware.updates.col.newest`],[`scope`,`col`,`translate`,`admin.firmware.updates.col.download`],[1,`fw-semibold`],[1,`small`,`text-muted`],[1,`d-lg-none`],[1,`d-none`,`d-lg-table-cell`],[1,`font-monospace`,`d-none`,`d-md-table-cell`],[1,`font-monospace`,`d-none`,`d-sm-table-cell`],[1,`font-monospace`,`fw-semibold`],[1,`small`,`text-muted`,`text-break`,`file-name`],[`target`,`_blank`,`rel`,`noopener noreferrer`,1,`btn`,`btn-sm`,`btn-outline-primary`,3,`href`,`title`],[`aria-hidden`,`true`,1,`fas`,`fa-download`,`me-1`],[`type`,`button`,`disabled`,``,1,`btn`,`btn-sm`,`btn-outline-secondary`,3,`title`],[`translate`,`admin.firmware.updates.nourl`,1,`text-muted`,`small`]],template:function(o,n){o&1&&(Qu(0,`app-admin-tabs`,0),XD(1,`

`),Qu(2,`h1`,1),XD(3,`
`),Qu(4,`p`,2),XD(5,`

`),Pu(6,`app-firmware-warning`),XD(7,`
  `),Pu(8,`div`,3),XD(9,`
    `),Pu(10,`input`,4),MO(),rI(`ngModelChange`,function(x){return jz(n.accepted,x)||(n.accepted=x),x}),Mv(),XD(11,`
    `),Qu(12,`label`,5),XD(13,`
  `),Mv(),XD(14,`
`),Mv(),XD(15,`

`),Pu(16,`div`,6),XD(17,`
  `),Qu(18,`div`,7),XD(19,`
  `),Qu(20,`div`,8),rL(21,`translate`),XD(22,`
`),Mv(),XD(23,`

`),Pu(24,`div`,9),XD(25,`
  `),Pu(26,`div`,10),XD(27,`
    `),DD(28,jl,4,0)(29,Wl,3,0)(30,Hl,30,0),Mv(),XD(31,`
`),Mv(),XD(32,`
`)),o&2&&(xC(10),iI(`ngModel`,n.accepted),RO(),xC(10),xv(`innerHTML`,aL(21,3,`admin.firmware.updates.howto`),HR),xC(8),ID(n.loading?28:n.rows.length?30:29))},dependencies:[Lg,Zo$1,bo$1,$J,me,Je,ZJ],styles:[`.file-name[_ngcontent-%COMP%]{max-width:22rem}`],changeDetection:1})}return i})();var Jl=[{path:``,component:li,data:{title:`admin`}},{path:`firmware`,component:Si,data:{title:`admin.firmware`}},{path:`command`,component:Ci,data:{title:`tools.command`}},{path:`binding`,component:ui,data:{title:`tools.tabs.bindrep`}},{path:`firmware/updates`,component:Ei,data:{title:`admin.firmware.updates`}}];var Ti=(()=>{class i{static ɵfac=function(o){return new(o||i)};static ɵmod=hi({type:i});static ɵinj=Gn({imports:[fy.forChild(Jl),fy]})}return i})();var xs=(()=>{class i{static ɵfac=function(o){return new(o||i)};static ɵmod=hi({type:i});static ɵinj=Gn({imports:[Ti,hR]})}return i})();export{xs as AdminModule};