import{$r as tp,$t as Fv,An as Qu,Ar as jz,B as Zo,D as L8,Dt as $J,En as QD,Er as iI,F as WS,Fn as TD,Fr as mn,Gn as Wk,H as bo,Hn as Vt$1,I as Wp,J as hR,Jn as XD,Jr as sL,Kt as DD,M as Oc,Mr as lz,Mt as AD,Nn as SD,O as Lg,Or as iz,Ot as $k,Pn as T1,Pt as Ai,Qn as Y_,R as Yt$1,Rn as UD,Rr as no,S as Hr,Sn as Ov,Ur as rI,V as bf,Wr as rL,Xn as Xz,Xr as sx,Yn as X_,_n as Mv,ai as xC,an as HR,bn as OD,dn as Kz,dr as aL,er as Yr,hn as MO,ir as ZJ,jn as RO,k as Lu,kt as $u,ln as ID,lr as _v,mi as x,mn as Lv,ni as wD,nn as Gn,nr as Yu,on as He,or as Zz,ot as yp,pi as w,qr as rn,si as xv,t as p,tt as qp,vn as ND,wn as Pu,wr as hi,x as F8,xr as fy,yr as ete,zn as Uz}from"./main-2PE5BKLL.js";var le=[`meter`,`contract`,`energy`,`power`,`status`,`other`];var mt=[[`meter`,/^(ADCO|ADSC|ADC0|PRM|VTIC|Identifiant|Version Firmware|Code date|DateCode|SWBuildID|ModeTIC|LINKY_MODE|ModeElec|UpTime|NowRefresh|PROTOCOL)/i],[`energy`,/^(EA[SI]|ERQ|BBR|EJPH|HCH|BASE|Total$)/],[`power`,/^(SINST|SINTS|SMAX|PAPP|IINST|IRMS|IRM$|RMSCurrent|URMS|UMOY|IMAX|CCA|ADPS|ADIR|PMAX)/],[`status`,/^(MOTDETAT|STGE|RELAIS|ORGANE_COUPURE|ContactSec|MSG|DATE|date_time|PPOT)/i],[`contract`,/^(NGTF|OPTARIF|LTARF|PTEC|NTARF|ISOUSC|PREF|PCOUP|DEMAIN|Demain|Aujourdhui|NJOURF|PJOURF|PPOINTE|DPM|FPM|HHPHC|PEJP)/]];function pt(t){let a=mt.find(([,e])=>e.test(t));return a?a[0]:`other`}function We(t){if(t==null)return!0;if(typeof t==`number`)return t===0;if(typeof t==`string`){let a=t.trim();return a===``||a===`Unknown`||/^0+(\.0+)?$/.test(a)}return Array.isArray(t)?t.every(We):typeof t==`object`?Object.keys(t).length===0:!1}function z(t,a,e){return t==null||t===``||t===`Unknown`?`—`:typeof t==`number`?a===`meter`?String(t):new Intl.NumberFormat(e,{maximumFractionDigits:3}).format(t):Array.isArray(t)?t.map(n=>z(n,a,e)).join(`, `):typeof t==`object`?Object.entries(t).map(([n,r])=>`${n}: ${z(r,a,e)}`).join(`, `):String(t)}function ze(t){return t&&typeof t==`object`&&!Array.isArray(t)?Object.entries(t):null}function qe(t,a,e){return t.filter(n=>n.key!==``).map((n,r)=>{let s=pt(n.key),V=(a(n.key)??n.key).replace(/\s*:\s*$/,``);return{row:{key:n.key,label:V,value:n.value,group:s,search:`${V} ${n.key} ${z(n.value,s,e)}`.toLowerCase()},index:r}}).sort((n,r)=>le.indexOf(n.row.group)-le.indexOf(r.row.group)||n.index-r.index).map(({row:n})=>n)}function Ye(t,a,e){let n=a.toLowerCase().split(/\s+/).filter(Boolean);return t.filter(r=>(!e||!We(r.value))&&n.every(s=>r.search.includes(s)))}function Ke(t){return le.map(a=>({group:a,rows:t.filter(e=>e.group===a)})).filter(a=>a.rows.length>0)}function J(t){return(t??[]).flatMap(a=>Object.entries(a??{}).map(([e,n])=>({key:e,value:n})))}function Ze(t){return{nwkid:t.Nwkid,name:t.ZDeviceName,summary:[{label:`manufacturer.chameleon.numero_contrat`,value:t.Identifiant},{label:`manufacturer.tic.prm`,value:t[`Point de livraison (PDL, PRM)`]},{label:`manufacturer.chameleon.type_contrat`,value:t[`Type de contrat`]},{label:`manufacturer.chameleon.periode_tarifaire`,value:t[`Période tarifaire en cours`]},{label:`manufacturer.tic.tomorrow_period`,value:t[`Période tarifaire demain`]},{label:`manufacturer.chameleon.puissance_max_contrat`,value:t[`Puissance Max contrat`]},{label:`manufacturer.tic.tic_mode`,value:t.TICMode}],parameters:J(t.Parameters)}}function Qe(t){return{nwkid:t.Nwkid,name:t.ZDeviceName,summary:[{label:`manufacturer.gamma.numero_contrat`,value:t.Identifiant},{label:`manufacturer.gamma.type_contrat`,value:t[`Type de contrat`]},{label:`manufacturer.gamma.periode_tarifaire`,value:t[`Période tarifaire en cours`]},{label:`manufacturer.gamma.puissance_max_contrat`,value:t[`Puissance Max contrat`]},{label:`manufacturer.gamma.tic_mode`,value:t.TICMode},{label:`manufacturer.tic.electric_mode`,value:t[`Mode Electrique`]},{label:`manufacturer.gamma.uptime`,value:t.UpTime}],parameters:J(t.Parameters)}}function ut(t,...a){for(let e of a){let n=t.find(r=>r.key===e);if(n)return n.value}}function Je(t){let a=J(t.Parameters),e=(...s)=>ut(a,...s),n=e(`ISOUSC`),r=e(`PREF`)===void 0&&n!==void 0?{label:`manufacturer.tic.subscribed_current`,value:n}:{label:`manufacturer.tic.subscribed_power`,value:e(`PREF`)};return{nwkid:t.Nwkid,name:t.ZDeviceName,summary:[{label:`manufacturer.tic.meter_address`,value:e(`ADSC`,`ADC0`)},{label:`manufacturer.tic.prm`,value:e(`PRM`)},{label:`manufacturer.tic.contract_type`,value:e(`NGTF`,`OPTARIF`)},{label:`manufacturer.tic.current_period`,value:e(`LTARF`,`PTEC`)},{label:`manufacturer.tic.tomorrow_period`,value:e(`STGE: couleur_demain`,`DEMAIN`)},r,{label:`manufacturer.tic.tic_mode`,value:`manufacturer.zlinky.PROTOCOL_LINKY_`+t[`PROTOCOL Linky`],translateValue:!0}],parameters:a}}var ft=(t,a)=>({shown:t,total:a});var _t=(t,a)=>a.label;var xt=(t,a)=>a.group;var Ct=(t,a)=>a.key;var gt=(t,a)=>a[0];function ht(t,a){if(t&1&&(XD(0),Pu(1,`span`,9),XD(2),Mv(),XD(3,`
        `)),t&2){let e=a.item;Fv(`
          `,e.name,` `),xC(2),Fv(`· `,e.nwkid)}}function vt(t,a){if(t&1){let e=iz();XD(0,`
      `),Pu(1,`ng-select`,7),rL(2,`translate`),MO(),tp(`ngModelChange`,function(r){Wk(e);let s=ND();return $k(s.select(r))}),XD(3,`
        `),SD(4,ht,4,2,`ng-template`,8),XD(5,`
      `),Mv(),XD(6,`
    `)}if(t&2){let e=ND();xC(),xv(`placeholder`,Uz(aL(2,7,e.prefix+`.placeholder`)))(`items`,e.devices)(`ngModel`,e.selected)(`clearable`,!1)(`searchable`,!0)(`searchFn`,e.searchDevice),RO()}}function bt(t,a){t&1&&(XD(0,`
      `),Pu(1,`p`,9),XD(2),rL(3,`translate`),Mv(),XD(4,`
    `)),t&2&&(xC(2),Lv(aL(3,1,`manufacturer.tic.no_device`)))}function yt(t,a){if(t&1&&(XD(0,`
          `),Pu(1,`div`,11),XD(2,`
            `),Pu(3,`div`,12),XD(4),Mv(),XD(5,`
            `),Pu(6,`div`,13),XD(7),rL(8,`translate`),Mv(),XD(9,`
          `),Mv(),XD(10,`
        `)),t&2){let e=a.$implicit,n=ND(2);xC(4),Lv(n.label(e.label)),xC(2),UD(`text-body-secondary`,n.format(e.value)===`—`),xC(),Fv(`
              `,e.translateValue?aL(8,4,e.value+``):n.format(e.value),`
            `)}}function wt(t,a){t&1&&(XD(0,`
        `),Pu(1,`p`,24),XD(2),rL(3,`translate`),Mv(),XD(4,`
      `)),t&2&&(xC(2),Lv(aL(3,1,`manufacturer.tic.no_match`)))}function St(t,a){if(t&1&&(XD(0,`
                            `),Pu(1,`li`),XD(2,`
                              `),Pu(3,`span`,9),XD(4),Mv(),XD(5),Mv(),XD(6,`
                          `)),t&2){let e=a.$implicit,n=ND(2).$implicit,r=ND(4);xC(4),Lv(e[0]),xC(),Fv(` `,r.format(e[1],n.group),`
                            `)}}function Et(t,a){t&1&&(XD(0,`
                        `),Pu(1,`ul`,34),XD(2,`
                          `),TD(3,St,7,2,null,null,gt),Mv(),XD(5,`
                      `)),t&2&&(xC(3),AD(a))}function It(t,a){if(t&1&&XD(0),t&2){let e=ND().$implicit,n=ND(4);Fv(`
                        `,n.format(e.value,e.group),`
                      `)}}function Mt(t,a){if(t&1&&(XD(0,`
                  `),Pu(1,`tr`),XD(2,`
                    `),Pu(3,`td`),XD(4),Mv(),XD(5,`
                    `),Pu(6,`td`,32)(7,`code`),XD(8),Mv()(),XD(9,`
                    `),Pu(10,`td`,33),XD(11,`
                      `),DD(12,Et,6,0)(13,It,1,1),Mv(),XD(14,`
                  `),Mv(),XD(15,`
                `)),t&2){let e,n=a.$implicit,r=ND(4);xC(4),Lv(n.label),xC(4),Lv(n.key),xC(2),UD(`text-body-secondary`,r.format(n.value,n.group)===`—`),xC(2),ID((e=r.entries(n.value))?12:13,e)}}function Tt(t,a){if(t&1&&(XD(0,`
              `),Pu(1,`tbody`),XD(2,`
                `),Pu(3,`tr`,30),XD(4,`
                  `),Pu(5,`th`,31),XD(6),rL(7,`translate`),Mv(),XD(8,`
                `),Mv(),XD(9,`
                `),TD(10,Mt,16,5,null,null,Ct),Mv(),XD(12,`
            `)),t&2){let e=a.$implicit;xC(6),Lv(aL(7,1,`manufacturer.tic.group.`+e.group)),xC(4),AD(e.rows)}}function Pt(t,a){if(t&1&&(XD(0,`
        `),Pu(1,`div`,25),XD(2,`
          `),Pu(3,`table`,26),XD(4,`
            `),Pu(5,`thead`),XD(6,`
              `),Pu(7,`tr`),XD(8,`
                `),Pu(9,`th`,27),XD(10),rL(11,`translate`),Mv(),XD(12,`
                `),Pu(13,`th`,28),XD(14),rL(15,`translate`),Mv(),XD(16,`
                `),Pu(17,`th`,29),XD(18),rL(19,`translate`),Mv(),XD(20,`
              `),Mv(),XD(21,`
            `),Mv(),XD(22,`
            `),TD(23,Tt,13,3,null,null,xt),Mv(),XD(25,`
        `),Mv(),XD(26,`
      `)),t&2){let e=ND(2);xC(10),Lv(aL(11,3,e.prefix+`.key`)),xC(4),Lv(aL(15,5,`manufacturer.tic.code`)),xC(4),Lv(aL(19,7,e.prefix+`.value`)),xC(5),AD(e.sections)}}function Ot(t,a){if(t&1){let e=iz();XD(0,`
      `),Pu(1,`div`,10),XD(2,`
        `),Pu(3,`div`,11),XD(4,`
          `),Pu(5,`div`,12),XD(6),Mv(),XD(7,`
          `),Pu(8,`div`,13),XD(9),Pu(10,`span`,14),XD(11),Mv(),XD(12,`
          `),Mv(),XD(13,`
        `),Mv(),XD(14,`
        `),TD(15,yt,11,6,null,null,_t),Mv(),XD(17,`

      `),Pu(18,`div`,15),XD(19,`
        `),Pu(20,`div`,16),XD(21,`
          `),Pu(22,`span`,17),Qu(23,`i`,18),Mv(),XD(24,`
          `),Pu(25,`input`,19),rL(26,`translate`),rL(27,`translate`),MO(),rI(`ngModelChange`,function(r){Wk(e);let s=ND();return jz(s.search,r)||(s.search=r),$k(r)}),tp(`ngModelChange`,function(){Wk(e);let r=ND();return $k(r.applyFilter())}),Mv(),XD(28,`
        `),Mv(),XD(29,`
        `),Pu(30,`div`,20),XD(31,`
          `),Pu(32,`input`,21),MO(),tp(`ngModelChange`,function(r){Wk(e);let s=ND();return $k(s.setHideEmpty(r))}),Mv(),XD(33,`
          `),Pu(34,`label`,22),XD(35),rL(36,`translate`),Mv(),XD(37,`
        `),Mv(),XD(38,`
        `),Pu(39,`span`,23),XD(40),rL(41,`translate`),Mv(),XD(42,`
      `),Mv(),XD(43,`

      `),DD(44,wt,5,3)(45,Pt,27,9)}if(t&2){let e=ND();xC(6),Lv(e.label(`manufacturer.tic.device`)),xC(3),Fv(`
            `,e.selected.name,` `),xC(2),Fv(`· `,e.selected.nwkid),xC(4),AD(e.selected.summary),xC(10),xv(`placeholder`,Uz(aL(26,11,`manufacturer.tic.search`))),iI(`ngModel`,e.search),Yu(`aria-label`,aL(27,13,`manufacturer.tic.search`)),RO(),xC(7),xv(`ngModel`,e.hideEmpty),RO(),xC(3),Lv(aL(36,15,`manufacturer.tic.hide_empty`)),xC(5),Fv(`
          `,sL(41,17,`manufacturer.tic.count`,Xz(20,ft,e.shown,e.total)),`
        `),xC(4),ID(e.sections.length===0?44:45)}}var Xe=`z4d.tic.hideEmpty`;var G=(()=>{class t{translate;devices=null;prefix=``;loading=!1;refresh=new rn;selected=null;search=``;hideEmpty=localStorage.getItem(Xe)!==`0`;sections=[];shown=0;total=0;rows=[];langChange;constructor(e){this.translate=e}ngOnInit(){this.langChange=this.translate.onLangChange.subscribe(()=>this.buildRows())}ngOnChanges(e){if(e.devices){let n=this.devices??[];this.selected=n.find(r=>r.nwkid===this.selected?.nwkid)??(n.length===1?n[0]:null),this.buildRows()}}ngOnDestroy(){this.langChange?.unsubscribe()}searchDevice=(e,n)=>`${n.name} ${n.nwkid}`.toLowerCase().includes(e.toLowerCase());select(e){this.selected=e,this.buildRows()}setHideEmpty(e){this.hideEmpty=e,localStorage.setItem(Xe,e?`1`:`0`),this.applyFilter()}applyFilter(){let e=Ye(this.rows,this.search,this.hideEmpty);this.sections=Ke(e),this.shown=e.length,this.total=this.rows.length}label(e){return this.translate.instant(e).replace(/\s*:\s*$/,``)}format(e,n=`other`){return z(e,n,this.locale)}entries(e){return ze(e)}get locale(){return this.translate.getCurrentLang()||`en-US`}buildRows(){let e=`${this.prefix}.`;this.rows=qe(this.selected?.parameters??[],n=>{let r=this.translate.instant(e+n);return r===e+n?null:r},this.locale),this.applyFilter()}static ɵfac=function(n){return new(n||t)(He(no))};static ɵcmp=$u({type:t,selectors:[[`app-tic-meter`]],inputs:{devices:`devices`,prefix:`prefix`,loading:`loading`},outputs:{refresh:`refresh`},standalone:!1,features:[Yr],decls:25,vars:15,consts:[[1,`card`],[1,`card-header`,`d-flex`,`align-items-center`,`gap-2`],[1,`flex-grow-1`],[`type`,`button`,1,`btn`,`btn-sm`,`btn-outline-primary`,3,`click`,`disabled`],[1,`fas`,`fa-sync-alt`],[1,`card-body`],[1,`text-body-secondary`,`mb-3`,3,`innerHTML`],[`bindLabel`,`name`,1,`tic-picker`,`mb-3`,3,`ngModelChange`,`items`,`ngModel`,`clearable`,`searchable`,`searchFn`,`placeholder`],[`ng-option-tmp`,``],[1,`text-body-secondary`],[1,`row`,`row-cols-1`,`row-cols-sm-2`,`row-cols-lg-3`,`row-cols-xxl-4`,`g-3`,`mb-4`],[1,`col`],[1,`tic-summary-label`],[1,`tic-summary-value`],[1,`text-body-secondary`,`fw-normal`],[1,`d-flex`,`flex-wrap`,`align-items-center`,`gap-3`,`mb-2`],[1,`input-group`,`input-group-sm`,`tic-search`],[1,`input-group-text`],[1,`fas`,`fa-search`],[`type`,`search`,1,`form-control`,3,`ngModelChange`,`ngModel`,`placeholder`],[1,`form-check`,`form-switch`,`mb-0`],[`id`,`tic-hide-empty`,`type`,`checkbox`,`role`,`switch`,1,`form-check-input`,3,`ngModelChange`,`ngModel`],[`for`,`tic-hide-empty`,1,`form-check-label`],[1,`ms-auto`,`small`,`text-body-secondary`],[1,`text-body-secondary`,`mt-3`],[1,`table-responsive`],[1,`table`,`table-sm`,`table-hover`,`align-middle`,`tic-table`],[`scope`,`col`],[`scope`,`col`,1,`d-none`,`d-md-table-cell`],[`scope`,`col`,1,`text-end`],[1,`tic-section`],[`scope`,`rowgroup`,`colspan`,`3`],[1,`d-none`,`d-md-table-cell`],[1,`text-end`,`tic-value`],[1,`list-unstyled`,`mb-0`,`small`]],template:function(n,r){n&1&&(Pu(0,`div`,0),XD(1,`
  `),Pu(2,`div`,1),XD(3,`
    `),Pu(4,`span`,2),XD(5),rL(6,`translate`),Mv(),XD(7,`
    `),Pu(8,`button`,3),tp(`click`,function(){return r.refresh.emit()}),XD(9,`
      `),Qu(10,`i`,4),XD(11),rL(12,`translate`),Mv(),XD(13,`
  `),Mv(),XD(14,`
  `),Pu(15,`div`,5),XD(16,`
    `),Qu(17,`p`,6),rL(18,`translate`),XD(19,`

    `),DD(20,vt,7,9),DD(21,bt,5,3),DD(22,Ot,46,23),Mv(),XD(23,`
`),Mv(),XD(24,`
`)),n&2&&(xC(5),Lv(aL(6,9,r.prefix+`.header`)),xC(3),xv(`disabled`,r.loading),xC(2),UD(`fa-spin`,r.loading),xC(),Fv(`
      `,aL(12,11,`manufacturer.tic.refresh`),`
    `),xC(6),xv(`innerHTML`,aL(18,13,r.prefix+`.subtitle`),HR),xC(3),ID(r.devices&&r.devices.length>1?20:-1),xC(),ID(r.devices&&r.devices.length===0?21:-1),xC(),ID(r.selected?22:-1))},dependencies:[yp,Lg,Zo,bo,WS,Lu,ZJ],styles:[`.tic-picker[_ngcontent-%COMP%]{max-width:28rem}.tic-search[_ngcontent-%COMP%]{max-width:22rem}.tic-summary-label[_ngcontent-%COMP%]{font-size:.75rem;text-transform:uppercase;letter-spacing:.04em;color:var(--%NS%bs-secondary-color)}.tic-summary-value[_ngcontent-%COMP%]{font-weight:600;overflow-wrap:anywhere}.tic-table[_ngcontent-%COMP%]   .tic-section[_ngcontent-%COMP%]   th[_ngcontent-%COMP%]{padding-top:1rem;font-size:.8rem;text-transform:uppercase;letter-spacing:.04em;color:var(--%NS%bs-secondary-color);background:transparent}.tic-table[_ngcontent-%COMP%]   .tic-value[_ngcontent-%COMP%]{font-variant-numeric:tabular-nums;white-space:nowrap}.tic-table[_ngcontent-%COMP%]   code[_ngcontent-%COMP%]{color:var(--%NS%bs-secondary-color)}`],changeDetection:1})}return t})();var it=(()=>{class t{apiService;devices=null;loading=!1;constructor(e){this.apiService=e}ngOnInit(){this.load()}load(){this.loading=!0,this.apiService.getZlinky().subscribe({next:e=>{this.devices=(e??[]).map(Je),this.loading=!1},error:()=>this.loading=!1})}static ɵfac=function(n){return new(n||t)(He(ete))};static ɵcmp=$u({type:t,selectors:[[`app-manufacturer-zlinky`]],standalone:!1,decls:2,vars:2,consts:[[`prefix`,`manufacturer.zlinky`,3,`refresh`,`devices`,`loading`]],template:function(n,r){n&1&&(Pu(0,`app-tic-meter`,0),tp(`refresh`,function(){return r.load()}),Mv(),XD(1,`
`)),n&2&&xv(`devices`,r.devices)(`loading`,r.loading)},dependencies:[G],encapsulation:2,changeDetection:1})}return t})();var X=class{IRCode;NwkId;constructor(a,e){this.IRCode=a,this.NwkId=e}};var kt=/^\d{1,4}$/;function nt(t){return(t??[]).map(a=>{let e=a.IRCode===null||a.IRCode===void 0?``:String(a.IRCode);return x(w({},a),{IRCode:e,savedIRCode:e})})}function ee(t){return t.IRCode.trim()!==t.savedIRCode}function se(t){return kt.test(t.trim())}function de(t){let a=t.filter(ee);return a.length===0||a.some(e=>!se(e.IRCode))?null:a.map(e=>new X(e.IRCode.trim(),e.NwkId))}function te(t,a){return a-(t.TimeStamp??a)}function me(t,a){if(!t||t.Request!==`start`)return`idle`;switch(t.Status){case`refused`:return`refused`;case`completed`:return t.Codes?.length?`found`:`nothing`;case`accepted`:return te(t,a)>30?`noanswer`:`listening`;default:return te(t,a)>10?`noanswer`:`waiting`}}function pe(t,a){if(!t?.Action)return`idle`;if(t.Status===`saved`)return`saved`;if(t.Status===`requested`&&te(t,a)>10)return`noanswer`;if(t.Action===`save`&&t.Status===`accepted`&&te(t,a)<=10)return`waiting`;switch(t.Search){case`running`:case`paused`:case`ended`:return t.Search;case`exited`:return`idle`;default:return t.Status===`refused`?`refused`:`waiting`}}function ue(t){return t===`waiting`||t===`listening`}var Nt={idle:[`start`],saved:[`start`],refused:[`start`,`cancel`],running:[`stop`,`cancel`],paused:[`resume`,`previous`,`next`,`save`,`cancel`],ended:[`start`,`previous`,`next`,`save`,`cancel`],waiting:[`stop`,`cancel`],noanswer:[`start`,`stop`,`resume`,`previous`,`next`,`save`,`cancel`]};function at(t,a){return Nt[t].includes(a)}function fe(t){let a=t.trim();if(a)return/^\d{1,4}$/.test(a)?Number(a):null}function _e(t,a){let e=t.split(/[\s,;]+/).filter(n=>n);if(e.length)return e.length<=a&&e.every(n=>/^\d{1,4}$/.test(n))?e.map(Number):null}function rt(t){let a=`manufacturer.casaia.ir.${t.Tool}.title`;return t.Event===`request`?[a,`manufacturer.casaia.ir.action.${t.Action}`]:t.Event===`result`?[a,`manufacturer.casaia.ir.state.${t.Codes?.length?`found`:`nothing`}`]:[a,`manufacturer.casaia.ir.state.${t.Event}`]}var Rt=[`terminal`];var xe=t=>({code:t});var Dt=t=>({most:t});var Ft=(t,a)=>a.IEEE;var At=(t,a)=>a.Seq;function Vt(t,a){if(t&1&&(XD(0,`
            `),Pu(1,`option`,16),XD(2),Mv(),XD(3,`
          `)),t&2){let e=a.$implicit;xC(),xv(`value`,e.IEEE),xC(),QD(``,e.Name||e.NwkId,` · `,e.Model)}}function Bt(t,a){if(t&1&&(XD(0,`
              `),Pu(1,`span`,17),XD(2),rL(3,`translate`),Mv(),XD(4,`
            `)),t&2){let e=ND(2);xC(),UD(`text-bg-primary`,e.listening)(`text-bg-success`,e.pairing===`found`)(`text-bg-danger`,e.pairing===`refused`)(`text-bg-warning`,e.pairing===`nothing`||e.pairing===`noanswer`)(`text-bg-secondary`,e.pairing===`idle`),xC(),Fv(`
                `,aL(3,11,`manufacturer.casaia.ir.state.`+e.pairing),`
              `)}}function Lt(t,a){if(t&1){let e=iz();XD(0,`
                  `),Pu(1,`button`,23),tp(`click`,function(){let r=Wk(e).$implicit,s=ND(4);return $k(s.use(r))}),XD(2),rL(3,`translate`),Mv(),XD(4,`
                `)}if(t&2){let e=a.$implicit;xC(2),Fv(`
                    `,sL(3,1,`manufacturer.casaia.ir.use`,Kz(4,xe,e)),`
                  `)}}function $t(t,a){if(t&1&&(XD(0,`
              `),Pu(1,`div`,19),XD(2,`
                `),TD(3,Lt,5,6,null,null,X_),Mv(),XD(5,`
              `),Qu(6,`p`,22),XD(7,`
            `)),t&2){let e=ND();xC(3),AD(e.Codes)}}function jt(t,a){if(t&1){let e=iz();XD(0,`
            `),Qu(1,`p`,18),XD(2,`
            `),Pu(3,`div`,19),XD(4,`
              `),Pu(5,`button`,20),tp(`click`,function(){Wk(e);let r=ND(2);return $k(r.pair(`start`))}),XD(6),rL(7,`translate`),Mv(),XD(8,`
              `),Pu(9,`button`,21),tp(`click`,function(){Wk(e);let r=ND(2);return $k(r.pair(`stop`))}),XD(10),rL(11,`translate`),Mv(),XD(12,`
            `),Mv(),XD(13,`
            `),DD(14,$t,8,0)}if(t&2){let e=ND(2);xC(5),xv(`disabled`,e.sending||e.listening||e.searching),xC(),Fv(`
                `,aL(7,5,`manufacturer.casaia.ir.action.start`),`
              `),xC(3),xv(`disabled`,e.sending||!(e.listening||e.pairing===`noanswer`)),xC(),Fv(`
                `,aL(11,7,`manufacturer.casaia.ir.action.stop`),`
              `),xC(4),ID(a.Codes?.length?14:-1)}}function Ut(t,a){t&1&&(XD(0,`
            `),Qu(1,`p`,24),XD(2,`
          `))}function Gt(t,a){if(t&1&&(XD(0,`
              `),Pu(1,`span`,17),XD(2),rL(3,`translate`),Mv(),XD(4,`
            `)),t&2){let e=ND(2);xC(),UD(`text-bg-primary`,e.search===`waiting`||e.search===`running`)(`text-bg-success`,e.search===`saved`)(`text-bg-danger`,e.search===`refused`)(`text-bg-warning`,e.search===`paused`||e.search===`ended`||e.search===`noanswer`)(`text-bg-secondary`,e.search===`idle`),xC(),Fv(`
                `,sL(3,11,`manufacturer.casaia.ir.state.`+e.search,Kz(14,xe,a.Code)),`
              `)}}function Ht(t,a){t&1&&(XD(0,`
                `),Qu(1,`p`,29),XD(2,`
              `))}function Wt(t,a){if(t&1){let e=iz();XD(0,`
              `),Pu(1,`div`,26),XD(2,`
                `),Qu(3,`label`,27),XD(4,`
                `),Pu(5,`input`,28),rL(6,`translate`),MO(),rI(`ngModelChange`,function(r){Wk(e);let s=ND(3);return jz(s.from,r)||(s.from=r),$k(r)}),Mv(),XD(7,`
              `),Mv(),XD(8,`
              `),DD(9,Ht,3,0)}if(t&2){let e=ND(3);xC(5),UD(`is-invalid`,!e.validFrom),xv(`placeholder`,aL(6,5,`manufacturer.casaia.ir.from.placeholder`+(e.device?.CodeList?`.last`:``))),iI(`ngModel`,e.from),RO(),xC(4),ID(e.device?.CodeList?9:-1)}}function zt(t,a){if(t&1){let e=iz();XD(0,`
              `),Pu(1,`div`,26),XD(2,`
                `),Qu(3,`label`,30),XD(4,`
                `),Pu(5,`input`,31),rL(6,`translate`),MO(),rI(`ngModelChange`,function(r){Wk(e);let s=ND(3);return jz(s.only,r)||(s.only=r),$k(r)}),Mv(),XD(7,`
              `),Mv(),XD(8,`
              `),Pu(9,`p`,32),XD(10),rL(11,`translate`),Mv(),XD(12,`
            `)}if(t&2){let e=ND(3);xC(5),UD(`is-invalid`,!e.validOnly),xv(`placeholder`,aL(6,5,`manufacturer.casaia.ir.only.placeholder`)),iI(`ngModel`,e.only),RO(),xC(5),Lv(sL(11,7,`manufacturer.casaia.ir.only.hint`,Kz(10,Dt,e.device?.CodeList)))}}function qt(t,a){t&1&&(XD(0,`
              `),Qu(1,`p`,33),XD(2,`
            `))}function Yt(t,a){if(t&1){let e=iz();XD(0,`
                `),Pu(1,`button`,34),tp(`click`,function(){let r=Wk(e).$implicit,s=ND(3);return $k(s.runSearch(r))}),XD(2),rL(3,`translate`),Mv(),XD(4,`
              `)}if(t&2){let e=a.$implicit,n=ND(3);xC(),UD(`btn-success`,e===`start`)(`btn-primary`,e===`save`)(`btn-outline-secondary`,e!==`start`&&e!==`save`),xv(`disabled`,!n.enabled(e)),xC(),Fv(`
                  `,aL(3,8,`manufacturer.casaia.ir.action.`+e),`
                `)}}function Kt(t,a){t&1&&(XD(0,`
              `),Qu(1,`p`,35),XD(2,`
            `))}function Zt(t,a){if(t&1&&(XD(0,`
            `),Qu(1,`p`,25),XD(2,`
            `),DD(3,Wt,10,7),DD(4,zt,13,12),DD(5,qt,3,0),Pu(6,`div`,19),XD(7,`
              `),TD(8,Yt,5,10,null,null,Y_),Mv(),XD(10,`
            `),DD(11,Kt,3,0)),t&2){let e=ND(2);xC(3),ID(e.device?.StartCode?3:-1),xC(),ID(e.device?.CodeList?4:-1),xC(),ID(e.showsCode?5:-1),xC(3),AD(e.searchActions),xC(3),ID(e.search===`noanswer`?11:-1)}}function Qt(t,a){t&1&&(XD(0,`
            `),Qu(1,`p`,24),XD(2,`
          `))}function Jt(t,a){t&1&&(XD(0,`
          `),Pu(1,`div`,36),XD(2),rL(3,`translate`),Mv(),XD(4,`
        `)),t&2&&(xC(2),Lv(aL(3,1,`manufacturer.casaia.ir.log.empty`)))}function Xt(t,a){if(t&1&&(XD(0),rL(1,`translate`)),t&2){let e=a.$implicit,n=a.$index,r=a.$count,s=ND().$implicit;QD(`
                `,sL(1,2,e,Kz(5,xe,s.Code)),``,n===r-1?``:` · `,`
              `)}}function ei(t,a){if(t&1&&XD(0),t&2){let e=ND().$implicit;Fv(`
                (`,e.Code,`)
              `)}}function ti(t,a){if(t&1&&XD(0),t&2){let e=ND().$implicit;Fv(`
                (`,e.Codes.join(`, `),`)
              `)}}function ii(t,a){if(t&1&&(XD(0,`
              `),Pu(1,`span`,41),XD(2),Mv(),XD(3,`
            `)),t&2){let e=ND().$implicit;xC(2),Lv(e.Payload)}}function ni(t,a){if(t&1&&(XD(0,`
          `),Pu(1,`div`,37),XD(2,`
            `),Pu(3,`span`,38),XD(4),rL(5,`date`),Mv(),XD(6,`
            `),Pu(7,`span`,39),XD(8),Mv(),XD(9,`
            `),Pu(10,`span`,40),XD(11),TD(12,Xt,2,7,null,null,Y_),DD(14,ei,1,1),DD(15,ti,1,1),Mv(),XD(16,`
            `),DD(17,ii,4,1),Mv(),XD(18,`
        `)),t&2){let e=a.$implicit,n=ND(2);xC(),UD(`line-window`,e.Event===`request`)(`line-step`,e.Event===`saved`||e.Event===`result`&&e.Codes?.length)(`line-refused`,e.Event===`refused`||e.Event===`not-saved`),xC(3),Lv(sL(5,12,e.Time*1e3,`HH:mm:ss`)),xC(4),Lv(e.NwkId),xC(3),Fv(``,e.Event===`request`?`→`:`←`,`
              `),xC(),AD(n.eventKeys(e)),xC(2),ID(e.Event===`request`&&e.Code?14:-1),xC(),ID(e.Codes?.length?15:-1),xC(2),ID(e.Payload?17:-1)}}function ai(t,a){if(t&1){let e=iz();XD(0,`
  `),Pu(1,`section`,1),XD(2,`
    `),Pu(3,`div`,2),XD(4,`
      `),Qu(5,`h2`,3),XD(6,`
      `),Qu(7,`p`,4),XD(8,`
      `),Pu(9,`div`,5),XD(10,`
        `),Qu(11,`label`,6),XD(12,`
        `),Pu(13,`select`,7),MO(),tp(`ngModelChange`,function(r){Wk(e);let s=ND();return $k(s.picked=r)}),XD(14,`
          `),TD(15,Vt,4,3,null,null,Ft),Mv(),XD(17,`
      `),Mv(),XD(18,`

      `),Pu(19,`div`,8),XD(20,`
        `),Pu(21,`div`,9),XD(22,`
          `),Pu(23,`div`,10),XD(24,`
            `),Qu(25,`h3`,11),XD(26,`
            `),DD(27,Bt,5,13),Mv(),XD(28,`
          `),DD(29,jt,15,9)(30,Ut,3,0),Mv(),XD(31,`

        `),Pu(32,`div`,9),XD(33,`
          `),Pu(34,`div`,10),XD(35,`
            `),Qu(36,`h3`,12),XD(37,`
            `),DD(38,Gt,5,16),Mv(),XD(39,`
          `),DD(40,Zt,12,4)(41,Qt,3,0),Mv(),XD(42,`
      `),Mv(),XD(43,`
    `),Mv(),XD(44,`
  `),Mv(),XD(45,`

  `),Pu(46,`section`,1),XD(47,`
    `),Pu(48,`div`,2),XD(49,`
      `),Qu(50,`h2`,13),XD(51,`
      `),Qu(52,`p`,14),XD(53,`
      `),Pu(54,`div`,15,0),XD(56,`
        `),DD(57,Jt,5,3),TD(58,ni,19,15,null,null,At),Mv(),XD(60,`
    `),Mv(),XD(61,`
  `),Mv(),XD(62,`
`)}if(t&2){let e,n,r=ND();xC(13),xv(`ngModel`,a.IEEE),RO(),xC(2),AD(r.controllers),xC(12),ID(r.device?.Pairing?27:-1),xC(2),ID((e=r.device?.Pairing)?29:30,e),xC(9),ID((n=r.device?.Search)?38:-1,n),xC(2),ID(r.device?.Search?40:41),xC(17),ID(r.log.length===0?57:-1),xC(),AD(r.log)}}var ri=2e3;var oi=5;var li=200;var ot=(()=>{class t extends p{apiService;rows=[];useCode=new rn;saved=new rn;terminal;searchActions=[`start`,`stop`,`resume`,`previous`,`next`,`save`,`cancel`];eventKeys=rt;feed=null;log=[];picked=null;from=``;only=``;sending=!1;since=0;ticks=0;constructor(e){super(),this.apiService=e}ngOnInit(){let e=mn(0,ri).pipe(Vt$1(()=>this.busy||this.ticks++%oi===0),Ai(()=>this.apiService.getCasaiaIrFeed(this.since))).subscribe(n=>{n?this.receive(n):this.feed||e.unsubscribe()});this.subs.sink=e}get controllers(){return this.rows.filter(e=>this.feed?.Devices[e.IEEE])}get controller(){return this.controllers.find(e=>e.IEEE===this.picked)??this.controllers[0]}get device(){return this.controller&&this.feed?.Devices[this.controller.IEEE]}get pairing(){return me(this.device?.Pairing,this.feed?.Now??0)}get search(){return pe(this.device?.Search,this.feed?.Now??0)}get listening(){return ue(this.pairing)}get searching(){return[`waiting`,`running`,`paused`].includes(this.search)}get validFrom(){return!this.device?.StartCode||fe(this.from)!==null}get showsCode(){return this.controller?.Model===`AC201A`}get validOnly(){return!this.device?.CodeList||_e(this.only,this.device.CodeList)!==null}enabled(e){return!this.sending&&!this.listening&&at(this.search,e)&&(e!==`start`||this.validFrom&&this.validOnly)}pair(e){this.controller&&this.send(this.apiService.putCasaiaPairing(this.controller.NwkId,e))}runSearch(e){if(!this.controller||!this.enabled(e))return;let n=e===`start`&&this.device?.StartCode?fe(this.from):void 0,r=e===`start`?_e(this.only,this.device?.CodeList??0):void 0;this.send(this.apiService.putCasaiaSearch(this.controller.NwkId,e,{code:r?void 0:n??void 0,codes:r??void 0}))}use(e){this.controller&&this.useCode.emit({ieee:this.controller.IEEE,code:e})}get busy(){return Object.values(this.feed?.Devices??{}).some(e=>ue(me(e.Pairing,this.feed?.Now??0))||[`waiting`,`running`,`paused`].includes(pe(e.Search,this.feed?.Now??0)))}send(e){this.sending=!0,this.subs.sink=e.pipe(Ai(()=>this.apiService.getCasaiaIrFeed(this.since))).subscribe({next:n=>{this.sending=!1,n&&this.receive(n)},error:()=>this.sending=!1})}receive(e){let n=this.feed===null;e.Seq<this.since&&(this.since=0,this.log=[]),this.feed=e;let r=e.Events.filter(s=>s.Seq>this.since);r.length&&(this.since=r[r.length-1].Seq,this.log=[...this.log,...r].slice(-li),n||r.filter(s=>s.Event===`saved`&&s.Code).forEach(s=>this.saved.emit({ieee:s.IEEE,code:s.Code??``})),setTimeout(()=>{let s=this.terminal?.nativeElement;s&&(s.scrollTop=s.scrollHeight)}))}static ɵfac=function(n){return new(n||t)(He(ete))};static ɵcmp=$u({type:t,selectors:[[`app-casaia-ir`]],viewQuery:function(n,r){if(n&1&&OD(Rt,5),n&2){let s;Ov(s=_v())&&(r.terminal=s.first)}},inputs:{rows:`rows`},outputs:{useCode:`useCode`,saved:`saved`},standalone:!1,features:[wD],decls:1,vars:1,consts:[[`terminal`,``],[1,`card`,`mt-3`],[1,`card-body`],[`translate`,`manufacturer.casaia.ir.title`,1,`card-title`],[`translate`,`manufacturer.casaia.ir.subtitle`,1,`hint`],[1,`controller`],[`for`,`casaia-controller`,`translate`,`manufacturer.casaia.ir.controller`],[`id`,`casaia-controller`,1,`form-select`,`form-select-sm`,3,`ngModelChange`,`ngModel`],[1,`tools`],[1,`tool`],[1,`tool-head`],[`translate`,`manufacturer.casaia.ir.pairing.title`],[`translate`,`manufacturer.casaia.ir.search.title`],[`translate`,`manufacturer.casaia.ir.log.title`,1,`card-title`],[`translate`,`manufacturer.casaia.ir.log.subtitle`,1,`hint`],[`role`,`log`,`aria-live`,`polite`,1,`terminal`,`font-monospace`],[3,`value`],[`aria-live`,`polite`,1,`badge`,`rounded-pill`],[`translate`,`manufacturer.casaia.ir.pairing.hint`,1,`hint`],[1,`actions`],[`type`,`button`,1,`btn`,`btn-sm`,`btn-success`,3,`click`,`disabled`],[`type`,`button`,1,`btn`,`btn-sm`,`btn-outline-secondary`,3,`click`,`disabled`],[`translate`,`manufacturer.casaia.ir.use.hint`,1,`hint`,`mt-2`],[`type`,`button`,1,`btn`,`btn-sm`,`btn-outline-primary`,3,`click`],[`translate`,`manufacturer.casaia.ir.unsupported`,1,`hint`],[`translate`,`manufacturer.casaia.ir.search.hint`,1,`hint`],[1,`from`],[`for`,`casaia-from`,`translate`,`manufacturer.casaia.ir.from`],[`id`,`casaia-from`,`type`,`text`,`inputmode`,`numeric`,`maxlength`,`4`,1,`form-control`,`form-control-sm`,3,`ngModelChange`,`placeholder`,`ngModel`],[`translate`,`manufacturer.casaia.ir.from.last`,1,`hint`,`mt-1`],[`for`,`casaia-only`,`translate`,`manufacturer.casaia.ir.only`],[`id`,`casaia-only`,`type`,`text`,1,`form-control`,`form-control-sm`,`only`,3,`ngModelChange`,`placeholder`,`ngModel`],[1,`hint`,`mt-1`],[`translate`,`manufacturer.casaia.ir.display`,1,`hint`,`display`,`mt-2`],[`type`,`button`,1,`btn`,`btn-sm`,3,`click`,`disabled`],[`translate`,`manufacturer.casaia.ir.noanswer.hint`,1,`hint`,`mt-2`],[1,`line`,`muted`],[1,`line`],[1,`time`],[1,`src`],[1,`text`],[1,`muted`]],template:function(n,r){if(n&1&&DD(0,ai,63,6),n&2){let s;ID((s=r.controller)?0:-1,s)}},dependencies:[Wp,qp,yp,Hr,Zo,bf,bo,$J,T1,ZJ],styles:[`.provisioning-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1.25rem;align-items:flex-start;margin-bottom:1.25rem}.pair-card[_ngcontent-%COMP%]{flex:1 1 20rem;max-width:28rem}.feed-card[_ngcontent-%COMP%]{flex:999 1 28rem;min-width:0}.card-title[_ngcontent-%COMP%]{margin-bottom:.25rem;font-size:1rem;font-weight:600}.hint[_ngcontent-%COMP%]{display:block;font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.modes[_ngcontent-%COMP%]{display:flex;flex-direction:column;gap:.625rem;margin-top:1rem}.mode[_ngcontent-%COMP%]{display:flex;gap:.625rem;align-items:flex-start;padding:.75rem;cursor:pointer;border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}.mode[_ngcontent-%COMP%]   input[_ngcontent-%COMP%]{flex:none;margin-top:.2rem}.mode.selected[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle);border-color:var(--%NS%bs-primary)}.pair-state[_ngcontent-%COMP%]{margin-top:1rem;padding-top:.875rem;border-top:1px solid var(--%NS%bs-border-color-translucent)}.timer[_ngcontent-%COMP%]{margin:.375rem 0 .5rem;font-size:2.5rem;font-weight:600;font-variant-numeric:tabular-nums;line-height:1}.progress[_ngcontent-%COMP%]{height:.375rem}.actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.875rem}.empty[_ngcontent-%COMP%]{margin:1rem 0 0;color:var(--%NS%bs-secondary-color)}.joined[_ngcontent-%COMP%]{margin-top:.75rem;padding:.75rem .875rem;border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}.joined.waiting[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:center;font-weight:600}.joined-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem .75rem;align-items:center;justify-content:space-between;margin-bottom:.375rem}.facts[_ngcontent-%COMP%]{display:grid;grid-template-columns:max-content auto;gap:.125rem .875rem;margin:0;font-size:.8125rem}.facts[_ngcontent-%COMP%]   dt[_ngcontent-%COMP%]{font-weight:400;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]   dd[_ngcontent-%COMP%]{margin:0;overflow-wrap:anywhere}.cluster[_ngcontent-%COMP%]{display:inline-block;margin:.125rem .25rem .125rem 0;padding:0 .375rem;font-size:.75rem;background-color:var(--%NS%bs-tertiary-bg);border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-sm)}.device-select[_ngcontent-%COMP%]{max-width:30rem;margin:.75rem 0 .25rem}.action-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem;align-items:center;justify-content:space-between;padding:.75rem 0;border-top:1px solid var(--%NS%bs-border-color-translucent)}.action-row[_ngcontent-%COMP%] > div[_ngcontent-%COMP%]{flex:1 1 18rem}.action-row[_ngcontent-%COMP%]:last-child{padding-bottom:0}`,`.terminal[_ngcontent-%COMP%]{height:22rem;margin-top:.75rem;padding:.75rem 1rem;overflow-y:auto;font-size:.8125rem;line-height:1.5;color:#d4d4d4;background-color:#0b0b0b;border-radius:var(--%NS%bs-border-radius-lg)}.line[_ngcontent-%COMP%]{overflow-wrap:anywhere}.line[_ngcontent-%COMP%] > span[_ngcontent-%COMP%] + span[_ngcontent-%COMP%]{margin-left:.75rem}.time[_ngcontent-%COMP%]{color:#7a7a7a}.src[_ngcontent-%COMP%]{color:#4fc1ff}.text[_ngcontent-%COMP%]{color:#e6e6e6}.line-window[_ngcontent-%COMP%]   .text[_ngcontent-%COMP%]{color:#c586c0}.line-step[_ngcontent-%COMP%]   .text[_ngcontent-%COMP%]{font-weight:600;color:#6adc6a}.muted[_ngcontent-%COMP%]{color:#8a8a8a}.hint-line[_ngcontent-%COMP%]{padding-left:5.25rem;color:#e5c07b}.type-list[_ngcontent-%COMP%]{display:flex;flex-direction:column;gap:.625rem;max-height:19rem;padding-right:.25rem;overflow-y:auto;overscroll-behavior:contain}`,`.controller[_ngcontent-%COMP%], .from[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;align-items:center;margin-top:.875rem;font-size:.875rem}.controller[_ngcontent-%COMP%]   select[_ngcontent-%COMP%]{width:auto;max-width:100%}.from[_ngcontent-%COMP%]   input[_ngcontent-%COMP%]{width:7rem}.from[_ngcontent-%COMP%]   .only[_ngcontent-%COMP%]{flex:1 1 10rem;width:auto;max-width:22rem}.tools[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1rem;margin-top:1rem}.tool[_ngcontent-%COMP%]{flex:1 1 20rem;min-width:0;padding:.75rem .875rem;border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}.tool-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;align-items:center;justify-content:space-between;margin-bottom:.375rem}.tool-head[_ngcontent-%COMP%]   h3[_ngcontent-%COMP%]{margin:0;font-size:.9375rem;font-weight:600}.terminal[_ngcontent-%COMP%]{height:16rem}.line-refused[_ngcontent-%COMP%]   .text[_ngcontent-%COMP%]{color:#f48771}`],changeDetection:1})}return t})();var si=()=>[`NwkId`,`Name`,`IEEE`,`Model`,`IRCode`];var di=()=>[10,25,50];var mi=t=>({count:t});function pi(t,a){if(t&1){let e=iz();XD(0,`
      `),Pu(1,`span`,12),XD(2),rL(3,`translate`),Mv(),XD(4,`
      `),Pu(5,`button`,13),tp(`click`,function(){Wk(e);let r=ND();return $k(r.discard())}),XD(6),rL(7,`translate`),Mv(),XD(8,`
    `)}if(t&2){let e=ND();xC(2),Fv(`
        `,sL(3,3,`manufacturer.casaia.modified`,Kz(8,mi,e.modifiedCount)),`
      `),xC(3),xv(`disabled`,e.saving),xC(),Fv(`
        `,aL(7,6,`manufacturer.casaia.discard`),`
      `)}}function ui(t,a){if(t&1){let e=iz();XD(0,`
      `),Pu(1,`div`,14),XD(2,`
        `),Pu(3,`span`,15),Qu(4,`i`,16),Mv(),XD(5,`
        `),Pu(6,`input`,17),rL(7,`translate`),tp(`input`,function(r){Wk(e),ND();let s=lz(26);return $k(s.filterGlobal(r.target.value,`contains`))}),Mv(),XD(8,`
      `),Mv(),XD(9,`
    `)}t&2&&(xC(6),xv(`placeholder`,Uz(aL(7,2,`manufacturer.casaia.placeholder`))))}function fi(t,a){t&1&&(XD(0,`
        `),Pu(1,`tr`),XD(2,`
          `),Pu(3,`th`,18),XD(4),rL(5,`translate`),Qu(6,`p-sortIcon`,19),XD(7,`
          `),Mv(),XD(8,`
          `),Pu(9,`th`,20),XD(10),rL(11,`translate`),Qu(12,`p-sortIcon`,21),XD(13,`
          `),Mv(),XD(14,`
          `),Pu(15,`th`,22),XD(16),rL(17,`translate`),Qu(18,`p-sortIcon`,23),XD(19,`
          `),Mv(),XD(20,`
          `),Pu(21,`th`,24),XD(22),rL(23,`translate`),Qu(24,`p-sortIcon`,25),XD(25,`
          `),Mv(),XD(26,`
          `),Pu(27,`th`,26),XD(28),rL(29,`translate`),Mv(),XD(30,`
        `),Mv(),XD(31,`
      `)),t&2&&(xC(4),Fv(`
            `,aL(5,5,`manufacturer.casaia.name`)),xC(6),Fv(`
            `,aL(11,7,`manufacturer.casaia.model`)),xC(6),Fv(`
            `,aL(17,9,`manufacturer.casaia.nwkid`)),xC(6),Fv(`
            `,aL(23,11,`manufacturer.casaia.ieee`)),xC(6),Lv(aL(29,13,`manufacturer.casaia.ircode`)))}function _i(t,a){if(t&1){let e=iz();XD(0,`
        `),Pu(1,`tr`),XD(2,`
          `),Pu(3,`td`),XD(4),Mv(),XD(5,`
          `),Pu(6,`td`),XD(7),Mv(),XD(8,`
          `),Pu(9,`td`,27),XD(10,`
            `),Pu(11,`code`),XD(12),Mv(),XD(13,`
          `),Mv(),XD(14,`
          `),Pu(15,`td`,28),XD(16,`
            `),Pu(17,`code`),XD(18),Mv(),XD(19,`
          `),Mv(),XD(20,`
          `),Pu(21,`td`,26),XD(22,`
            `),Pu(23,`input`,29),rL(24,`translate`),MO(),rI(`ngModelChange`,function(r){let s=Wk(e).$implicit;return jz(s.IRCode,r)||(s.IRCode=r),$k(r)}),tp(`keydown.enter`,function(){Wk(e);let r=ND();return $k(r.updateCasaiaDevices())}),Mv(),XD(25,`
            `),Pu(26,`div`,30),XD(27),rL(28,`translate`),Mv(),XD(29,`
          `),Mv(),XD(30,`
        `),Mv(),XD(31,`
      `)}if(t&2){let e=a.$implicit,n=ND();xC(4),Lv(e.Name),xC(3),Lv(e.Model),xC(5),Lv(e.NwkId),xC(6),Lv(e.IEEE),xC(5),UD(`casaia-modified`,n.isModified(e))(`is-invalid`,n.isModified(e)&&!n.isValidIRCode(e.IRCode)),iI(`ngModel`,e.IRCode),Yu(`aria-label`,aL(24,11,`manufacturer.casaia.ircode`)+` `+e.Name),RO(),xC(4),Lv(aL(28,13,`manufacturer.casaia.ircode_invalid`))}}var lt=(()=>{class t{apiService;toastr;translate;rows=[];saving=!1;isModified=ee;isValidIRCode=se;constructor(e,n,r){this.apiService=e,this.toastr=n,this.translate=r}ngOnInit(){this.getCasaiaDevices()}get modifiedCount(){return this.rows.filter(ee).length}get canSave(){return!this.saving&&de(this.rows)!==null}discard(){this.rows.forEach(e=>e.IRCode=e.savedIRCode)}updateCasaiaDevices(){let e=de(this.rows);e&&(this.saving=!0,this.apiService.putCasiaIrcode(e).subscribe({next:()=>{this.saving=!1,this.getCasaiaDevices(),this.toastr.success(this.translate.instant(`api.global.succes.saved.notify`))},error:()=>this.saving=!1}))}useCode(e){let n=this.rows.find(r=>r.IEEE===e.ieee);n&&(n.IRCode=e.code)}codeSaved(e){let n=this.rows.find(r=>r.IEEE===e.ieee);n&&(n.IRCode=n.savedIRCode=e.code)}getCasaiaDevices(){this.apiService.getCasiaDevices().subscribe(e=>this.rows=nt(e))}static ɵfac=function(n){return new(n||t)(He(ete),He(sx),He(no))};static ɵcmp=$u({type:t,selectors:[[`app-manufacturer-casaia`]],standalone:!1,decls:38,vars:30,consts:[[`dt1`,``],[1,`card`],[1,`card-header`,`d-flex`,`flex-wrap`,`align-items-center`,`gap-2`],[1,`flex-grow-1`],[`type`,`button`,1,`btn`,`btn-sm`,`btn-primary`,3,`click`,`disabled`],[1,`card-body`],[1,`mb-1`],[1,`small`,`text-body-secondary`,`mb-3`],[`styleClass`,`p-datatable-sm`,`dataKey`,`NwkId`,3,`globalFilterFields`,`rowHover`,`value`,`rows`,`paginator`,`showCurrentPageReport`,`currentPageReportTemplate`,`rowsPerPageOptions`,`scrollable`],[`pTemplate`,`header`],[`pTemplate`,`body`],[3,`useCode`,`saved`,`rows`],[1,`small`,`text-body-secondary`],[`type`,`button`,1,`btn`,`btn-sm`,`btn-outline-secondary`,3,`click`,`disabled`],[1,`input-group`,`input-group-sm`,`casaia-search`,`mb-2`],[1,`input-group-text`],[1,`fas`,`fa-search`],[`type`,`search`,1,`form-control`,3,`input`,`placeholder`],[`pSortableColumn`,`Name`],[`field`,`Name`],[`pSortableColumn`,`Model`],[`field`,`Model`],[`pSortableColumn`,`NwkId`,1,`d-none`,`d-md-table-cell`],[`field`,`NwkId`],[`pSortableColumn`,`IEEE`,1,`d-none`,`d-lg-table-cell`],[`field`,`IEEE`],[1,`casaia-ircode`],[1,`d-none`,`d-md-table-cell`],[1,`d-none`,`d-lg-table-cell`],[`type`,`text`,`inputmode`,`numeric`,`maxlength`,`4`,1,`form-control`,`form-control-sm`,3,`ngModelChange`,`keydown.enter`,`ngModel`],[1,`invalid-feedback`]],template:function(n,r){n&1&&(Pu(0,`div`,1),XD(1,`
  `),Pu(2,`div`,2),XD(3,`
    `),Pu(4,`span`,3),XD(5),rL(6,`translate`),Mv(),XD(7,`
    `),DD(8,pi,9,10),Pu(9,`button`,4),tp(`click`,function(){return r.updateCasaiaDevices()}),XD(10),rL(11,`translate`),Mv(),XD(12,`
  `),Mv(),XD(13,`
  `),Pu(14,`div`,5),XD(15,`
    `),Pu(16,`p`,6),XD(17),rL(18,`translate`),Mv(),XD(19,`
    `),Pu(20,`p`,7),XD(21),rL(22,`translate`),Mv(),XD(23,`

    `),DD(24,ui,10,4),Pu(25,`p-table`,8,0),rL(27,`translate`),XD(28,`
      `),SD(29,fi,32,15,`ng-template`,9),XD(30,`
      `),SD(31,_i,32,15,`ng-template`,10),XD(32,`
    `),Mv(),XD(33,`
  `),Mv(),XD(34,`
`),Mv(),XD(35,`

`),Pu(36,`app-casaia-ir`,11),tp(`useCode`,function(V){return r.useCode(V)})(`saved`,function(V){return r.codeSaved(V)}),Mv(),XD(37,`
`)),n&2&&(xC(5),Lv(aL(6,18,`manufacturer.casaia.header`)),xC(3),ID(r.modifiedCount>0?8:-1),xC(),xv(`disabled`,!r.canSave),xC(),Fv(`
      `,aL(11,20,`manufacturer.casaia.validate.button`),`
    `),xC(7),Lv(aL(18,22,`manufacturer.casaia.subtitle`)),xC(4),Lv(aL(22,24,`manufacturer.casaia.ircode_hint`)),xC(3),ID(r.rows.length>10?24:-1),xC(),xv(`currentPageReportTemplate`,Uz(aL(27,26,`TOTAL`)))(`globalFilterFields`,Zz(28,si))(`rowHover`,!0)(`value`,r.rows)(`rows`,10)(`paginator`,r.rows.length>10)(`showCurrentPageReport`,!0)(`rowsPerPageOptions`,Zz(29,di))(`scrollable`,!0),xC(11),xv(`rows`,r.rows))},dependencies:[yp,Zo,bf,bo,Oc,Yt$1,F8,L8,ot,ZJ],styles:[`.casaia-search[_ngcontent-%COMP%]{max-width:22rem}.casaia-ircode[_ngcontent-%COMP%]{width:9rem}.casaia-modified[_ngcontent-%COMP%]:not(.is-invalid){border-color:var(--%NS%bs-primary);box-shadow:inset .25rem 0 0 var(--%NS%bs-primary)}code[_ngcontent-%COMP%]{color:var(--%NS%bs-secondary-color)}`],changeDetection:1})}return t})();var ct=(()=>{class t{apiService;devices=null;loading=!1;constructor(e){this.apiService=e}ngOnInit(){this.load()}load(){this.loading=!0,this.apiService.getGammaTroniqueTicmeter().subscribe({next:e=>{this.devices=(e??[]).map(Qe),this.loading=!1},error:()=>this.loading=!1})}static ɵfac=function(n){return new(n||t)(He(ete))};static ɵcmp=$u({type:t,selectors:[[`app-manufacturer-gamma`]],standalone:!1,decls:2,vars:2,consts:[[`prefix`,`manufacturer.gamma`,3,`refresh`,`devices`,`loading`]],template:function(n,r){n&1&&(Pu(0,`app-tic-meter`,0),tp(`refresh`,function(){return r.load()}),Mv(),XD(1,`
`)),n&2&&xv(`devices`,r.devices)(`loading`,r.loading)},dependencies:[G],encapsulation:2,changeDetection:1})}return t})();var st=(()=>{class t{apiService;devices=null;loading=!1;constructor(e){this.apiService=e}ngOnInit(){this.load()}load(){this.loading=!0,this.apiService.getChameleonTicmeter().subscribe({next:e=>{this.devices=(e??[]).map(Ze),this.loading=!1},error:()=>this.loading=!1})}static ɵfac=function(n){return new(n||t)(He(ete))};static ɵcmp=$u({type:t,selectors:[[`app-manufacturer-chameleon`]],standalone:!1,decls:2,vars:2,consts:[[`prefix`,`manufacturer.chameleon`,3,`refresh`,`devices`,`loading`]],template:function(n,r){n&1&&(Pu(0,`app-tic-meter`,0),tp(`refresh`,function(){return r.load()}),Mv(),XD(1,`
`)),n&2&&xv(`devices`,r.devices)(`loading`,r.loading)},dependencies:[G],encapsulation:2,changeDetection:1})}return t})();var xi=[{path:`casaia`,component:lt,data:{title:`manufacturer.casaia`}},{path:`zlinky`,component:it,data:{title:`manufacturer.zlinky`}},{path:`gamma`,component:ct,data:{title:`manufacturer.gamma`}},{path:`chameleon`,component:st,data:{title:`manufacturer.chameleon`}}];var dt=(()=>{class t{static ɵfac=function(n){return new(n||t)};static ɵmod=hi({type:t});static ɵinj=Gn({imports:[fy.forChild(xi),fy]})}return t})();var On=(()=>{class t{static ɵfac=function(n){return new(n||t)};static ɵmod=hi({type:t});static ɵinj=Gn({imports:[dt,hR]})}return t})();export{On as ManufacturerModule};