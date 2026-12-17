import{$r as tp,A as Nc,B as bf,Br as oL,Cr as iI,D as Lg,Dn as Pu,Dt as $k,E as K8,En as PO,Fr as nI,Hr as qJ,Jt as Fv,Kr as rn,L as Yt,Ln as TD,Mn as RD,O as Lu,Ot as $u,P as W8,Pt as BR,Rr as nz,Ut as DD,Yt as Fz,Z as qo,Zr as sz,_n as Lv,ai as xO,an as Hz,ar as Yu,at as yo,bn as Mv,br as hi,dr as ax,en as Gn,gr as eo,ii as xC,jn as Qu,kr as kD,kt as $z,mi as x,mn as Kz,nn as HD,nt as wR,oi as xv,or as Zz,ot as yp,pi as w,pn as Kr,qn as Wk,rn as He$1,rr as Yee,sn as ID,tt as tD,un as KD,ur as aL,vr as fy,wr as iL,zt as CD}from"./main-QLFB6GZY.js";var Q=[`meter`,`contract`,`energy`,`power`,`status`,`other`];var Be=[[`meter`,/^(ADCO|ADSC|ADC0|PRM|VTIC|Identifiant|Version Firmware|Code date|DateCode|SWBuildID|ModeTIC|LINKY_MODE|ModeElec|UpTime|NowRefresh|PROTOCOL)/i],[`energy`,/^(EA[SI]|ERQ|BBR|EJPH|HCH|BASE|Total$)/],[`power`,/^(SINST|SINTS|SMAX|PAPP|IINST|IRMS|IRM$|RMSCurrent|URMS|UMOY|IMAX|CCA|ADPS|ADIR|PMAX)/],[`status`,/^(MOTDETAT|STGE|RELAIS|ORGANE_COUPURE|ContactSec|MSG|DATE|date_time|PPOT)/i],[`contract`,/^(NGTF|OPTARIF|LTARF|PTEC|NTARF|ISOUSC|PREF|PCOUP|DEMAIN|Demain|Aujourdhui|NJOURF|PJOURF|PPOINTE|DPM|FPM|HHPHC|PEJP)/]];function Ve(e){let l=Be.find(([,i])=>i.test(e));return l?l[0]:`other`}function ye(e){if(e==null)return!0;if(typeof e==`number`)return e===0;if(typeof e==`string`){let l=e.trim();return l===``||l===`Unknown`||/^0+(\.0+)?$/.test(l)}return Array.isArray(e)?e.every(ye):typeof e==`object`?Object.keys(e).length===0:!1}function F(e,l,i){return e==null||e===``||e===`Unknown`?`—`:typeof e==`number`?l===`meter`?String(e):new Intl.NumberFormat(i,{maximumFractionDigits:3}).format(e):Array.isArray(e)?e.map(n=>F(n,l,i)).join(`, `):typeof e==`object`?Object.entries(e).map(([n,o])=>`${n}: ${F(o,l,i)}`).join(`, `):String(e)}function Se(e){return e&&typeof e==`object`&&!Array.isArray(e)?Object.entries(e):null}function we(e,l,i){return e.filter(n=>n.key!==``).map((n,o)=>{let m=Ve(n.key),ne=(l(n.key)??n.key).replace(/\s*:\s*$/,``);return{row:{key:n.key,label:ne,value:n.value,group:m,search:`${ne} ${n.key} ${F(n.value,m,i)}`.toLowerCase()},index:o}}).sort((n,o)=>Q.indexOf(n.row.group)-Q.indexOf(o.row.group)||n.index-o.index).map(({row:n})=>n)}function Te(e,l,i){let n=l.toLowerCase().split(/\s+/).filter(Boolean);return e.filter(o=>(!i||!ye(o.value))&&n.every(m=>o.search.includes(m)))}function Ie(e){return Q.map(l=>({group:l,rows:e.filter(i=>i.group===l)})).filter(l=>l.rows.length>0)}function Y(e){return(e??[]).flatMap(l=>Object.entries(l??{}).map(([i,n])=>({key:i,value:n})))}function Ee(e){return{nwkid:e.Nwkid,name:e.ZDeviceName,summary:[{label:`manufacturer.chameleon.numero_contrat`,value:e.Identifiant},{label:`manufacturer.tic.prm`,value:e[`Point de livraison (PDL, PRM)`]},{label:`manufacturer.chameleon.type_contrat`,value:e[`Type de contrat`]},{label:`manufacturer.chameleon.periode_tarifaire`,value:e[`Période tarifaire en cours`]},{label:`manufacturer.tic.tomorrow_period`,value:e[`Période tarifaire demain`]},{label:`manufacturer.chameleon.puissance_max_contrat`,value:e[`Puissance Max contrat`]},{label:`manufacturer.tic.tic_mode`,value:e.TICMode}],parameters:Y(e.Parameters)}}function Me(e){return{nwkid:e.Nwkid,name:e.ZDeviceName,summary:[{label:`manufacturer.gamma.numero_contrat`,value:e.Identifiant},{label:`manufacturer.gamma.type_contrat`,value:e[`Type de contrat`]},{label:`manufacturer.gamma.periode_tarifaire`,value:e[`Période tarifaire en cours`]},{label:`manufacturer.gamma.puissance_max_contrat`,value:e[`Puissance Max contrat`]},{label:`manufacturer.gamma.tic_mode`,value:e.TICMode},{label:`manufacturer.tic.electric_mode`,value:e[`Mode Electrique`]},{label:`manufacturer.gamma.uptime`,value:e.UpTime}],parameters:Y(e.Parameters)}}function Le(e,...l){for(let i of l){let n=e.find(o=>o.key===i);if(n)return n.value}}function Pe(e){let l=Y(e.Parameters),i=(...m)=>Le(l,...m),n=i(`ISOUSC`),o=i(`PREF`)===void 0&&n!==void 0?{label:`manufacturer.tic.subscribed_current`,value:n}:{label:`manufacturer.tic.subscribed_power`,value:i(`PREF`)};return{nwkid:e.Nwkid,name:e.ZDeviceName,summary:[{label:`manufacturer.tic.meter_address`,value:i(`ADSC`,`ADC0`)},{label:`manufacturer.tic.prm`,value:i(`PRM`)},{label:`manufacturer.tic.contract_type`,value:i(`NGTF`,`OPTARIF`)},{label:`manufacturer.tic.current_period`,value:i(`LTARF`,`PTEC`)},{label:`manufacturer.tic.tomorrow_period`,value:i(`STGE: couleur_demain`,`DEMAIN`)},o,{label:`manufacturer.tic.tic_mode`,value:`manufacturer.zlinky.PROTOCOL_LINKY_`+e[`PROTOCOL Linky`],translateValue:!0}],parameters:l}}var Ue=(e,l)=>({shown:e,total:l});var Ge=(e,l)=>l.label;var He=(e,l)=>l.group;var Ze=(e,l)=>l.key;var ze=(e,l)=>l[0];function We(e,l){if(e&1&&(KD(0),Pu(1,`span`,9),KD(2),Mv(),KD(3,`
        `)),e&2){let i=l.item;Fv(`
          `,i.name,` `),xC(2),Fv(`· `,i.nwkid)}}function Ye(e,l){if(e&1){let i=nz();KD(0,`
      `),Pu(1,`ng-select`,7),iL(2,`translate`),xO(),tp(`ngModelChange`,function(o){Wk(i);let m=RD();return $k(m.select(o))}),KD(3,`
        `),kD(4,We,4,2,`ng-template`,8),KD(5,`
      `),Mv(),KD(6,`
    `)}if(e&2){let i=RD();xC(),xv(`placeholder`,Hz(oL(2,7,i.prefix+`.placeholder`)))(`items`,i.devices)(`ngModel`,i.selected)(`clearable`,!1)(`searchable`,!0)(`searchFn`,i.searchDevice),PO()}}function Je(e,l){e&1&&(KD(0,`
      `),Pu(1,`p`,9),KD(2),iL(3,`translate`),Mv(),KD(4,`
    `)),e&2&&(xC(2),Lv(oL(3,1,`manufacturer.tic.no_device`)))}function Ke(e,l){if(e&1&&(KD(0,`
          `),Pu(1,`div`,11),KD(2,`
            `),Pu(3,`div`,12),KD(4),Mv(),KD(5,`
            `),Pu(6,`div`,13),KD(7),iL(8,`translate`),Mv(),KD(9,`
          `),Mv(),KD(10,`
        `)),e&2){let i=l.$implicit,n=RD(2);xC(4),Lv(n.label(i.label)),xC(2),HD(`text-body-secondary`,n.format(i.value)===`—`),xC(),Fv(`
              `,i.translateValue?oL(8,4,i.value+``):n.format(i.value),`
            `)}}function Xe(e,l){e&1&&(KD(0,`
        `),Pu(1,`p`,24),KD(2),iL(3,`translate`),Mv(),KD(4,`
      `)),e&2&&(xC(2),Lv(oL(3,1,`manufacturer.tic.no_match`)))}function qe(e,l){if(e&1&&(KD(0,`
                            `),Pu(1,`li`),KD(2,`
                              `),Pu(3,`span`,9),KD(4),Mv(),KD(5),Mv(),KD(6,`
                          `)),e&2){let i=l.$implicit,n=RD(2).$implicit,o=RD(4);xC(4),Lv(i[0]),xC(),Fv(` `,o.format(i[1],n.group),`
                            `)}}function Qe(e,l){e&1&&(KD(0,`
                        `),Pu(1,`ul`,34),KD(2,`
                          `),ID(3,qe,7,2,null,null,ze),Mv(),KD(5,`
                      `)),e&2&&(xC(3),TD(l))}function et(e,l){if(e&1&&KD(0),e&2){let i=RD().$implicit,n=RD(4);Fv(`
                        `,n.format(i.value,i.group),`
                      `)}}function tt(e,l){if(e&1&&(KD(0,`
                  `),Pu(1,`tr`),KD(2,`
                    `),Pu(3,`td`),KD(4),Mv(),KD(5,`
                    `),Pu(6,`td`,32)(7,`code`),KD(8),Mv()(),KD(9,`
                    `),Pu(10,`td`,33),KD(11,`
                      `),CD(12,Qe,6,0)(13,et,1,1),Mv(),KD(14,`
                  `),Mv(),KD(15,`
                `)),e&2){let i,n=l.$implicit,o=RD(4);xC(4),Lv(n.label),xC(4),Lv(n.key),xC(2),HD(`text-body-secondary`,o.format(n.value,n.group)===`—`),xC(2),DD((i=o.entries(n.value))?12:13,i)}}function it(e,l){if(e&1&&(KD(0,`
              `),Pu(1,`tbody`),KD(2,`
                `),Pu(3,`tr`,30),KD(4,`
                  `),Pu(5,`th`,31),KD(6),iL(7,`translate`),Mv(),KD(8,`
                `),Mv(),KD(9,`
                `),ID(10,tt,16,5,null,null,Ze),Mv(),KD(12,`
            `)),e&2){let i=l.$implicit;xC(6),Lv(oL(7,1,`manufacturer.tic.group.`+i.group)),xC(4),TD(i.rows)}}function nt(e,l){if(e&1&&(KD(0,`
        `),Pu(1,`div`,25),KD(2,`
          `),Pu(3,`table`,26),KD(4,`
            `),Pu(5,`thead`),KD(6,`
              `),Pu(7,`tr`),KD(8,`
                `),Pu(9,`th`,27),KD(10),iL(11,`translate`),Mv(),KD(12,`
                `),Pu(13,`th`,28),KD(14),iL(15,`translate`),Mv(),KD(16,`
                `),Pu(17,`th`,29),KD(18),iL(19,`translate`),Mv(),KD(20,`
              `),Mv(),KD(21,`
            `),Mv(),KD(22,`
            `),ID(23,it,13,3,null,null,He),Mv(),KD(25,`
        `),Mv(),KD(26,`
      `)),e&2){let i=RD(2);xC(10),Lv(oL(11,3,i.prefix+`.key`)),xC(4),Lv(oL(15,5,`manufacturer.tic.code`)),xC(4),Lv(oL(19,7,i.prefix+`.value`)),xC(5),TD(i.sections)}}function at(e,l){if(e&1){let i=nz();KD(0,`
      `),Pu(1,`div`,10),KD(2,`
        `),Pu(3,`div`,11),KD(4,`
          `),Pu(5,`div`,12),KD(6),Mv(),KD(7,`
          `),Pu(8,`div`,13),KD(9),Pu(10,`span`,14),KD(11),Mv(),KD(12,`
          `),Mv(),KD(13,`
        `),Mv(),KD(14,`
        `),ID(15,Ke,11,6,null,null,Ge),Mv(),KD(17,`

      `),Pu(18,`div`,15),KD(19,`
        `),Pu(20,`div`,16),KD(21,`
          `),Pu(22,`span`,17),Qu(23,`i`,18),Mv(),KD(24,`
          `),Pu(25,`input`,19),iL(26,`translate`),iL(27,`translate`),xO(),iI(`ngModelChange`,function(o){Wk(i);let m=RD();return Fz(m.search,o)||(m.search=o),$k(o)}),tp(`ngModelChange`,function(){Wk(i);let o=RD();return $k(o.applyFilter())}),Mv(),KD(28,`
        `),Mv(),KD(29,`
        `),Pu(30,`div`,20),KD(31,`
          `),Pu(32,`input`,21),xO(),tp(`ngModelChange`,function(o){Wk(i);let m=RD();return $k(m.setHideEmpty(o))}),Mv(),KD(33,`
          `),Pu(34,`label`,22),KD(35),iL(36,`translate`),Mv(),KD(37,`
        `),Mv(),KD(38,`
        `),Pu(39,`span`,23),KD(40),iL(41,`translate`),Mv(),KD(42,`
      `),Mv(),KD(43,`

      `),CD(44,Xe,5,3)(45,nt,27,9)}if(e&2){let i=RD();xC(6),Lv(i.label(`manufacturer.tic.device`)),xC(3),Fv(`
            `,i.selected.name,` `),xC(2),Fv(`· `,i.selected.nwkid),xC(4),TD(i.selected.summary),xC(10),xv(`placeholder`,Hz(oL(26,11,`manufacturer.tic.search`))),nI(`ngModel`,i.search),Yu(`aria-label`,oL(27,13,`manufacturer.tic.search`)),PO(),xC(7),xv(`ngModel`,i.hideEmpty),PO(),xC(3),Lv(oL(36,15,`manufacturer.tic.hide_empty`)),xC(5),Fv(`
          `,aL(41,17,`manufacturer.tic.count`,Kz(20,Ue,i.shown,i.total)),`
        `),xC(4),DD(i.sections.length===0?44:45)}}var Re=`z4d.tic.hideEmpty`;var k=(()=>{class e{translate;devices=null;prefix=``;loading=!1;refresh=new rn;selected=null;search=``;hideEmpty=localStorage.getItem(Re)!==`0`;sections=[];shown=0;total=0;rows=[];langChange;constructor(i){this.translate=i}ngOnInit(){this.langChange=this.translate.onLangChange.subscribe(()=>this.buildRows())}ngOnChanges(i){if(i.devices){let n=this.devices??[];this.selected=n.find(o=>o.nwkid===this.selected?.nwkid)??(n.length===1?n[0]:null),this.buildRows()}}ngOnDestroy(){this.langChange?.unsubscribe()}searchDevice=(i,n)=>`${n.name} ${n.nwkid}`.toLowerCase().includes(i.toLowerCase());select(i){this.selected=i,this.buildRows()}setHideEmpty(i){this.hideEmpty=i,localStorage.setItem(Re,i?`1`:`0`),this.applyFilter()}applyFilter(){let i=Te(this.rows,this.search,this.hideEmpty);this.sections=Ie(i),this.shown=i.length,this.total=this.rows.length}label(i){return this.translate.instant(i).replace(/\s*:\s*$/,``)}format(i,n=`other`){return F(i,n,this.locale)}entries(i){return Se(i)}get locale(){return this.translate.getCurrentLang()||`en-US`}buildRows(){let i=`${this.prefix}.`;this.rows=we(this.selected?.parameters??[],n=>{let o=this.translate.instant(i+n);return o===i+n?null:o},this.locale),this.applyFilter()}static ɵfac=function(n){return new(n||e)(He$1(eo))};static ɵcmp=$u({type:e,selectors:[[`app-tic-meter`]],inputs:{devices:`devices`,prefix:`prefix`,loading:`loading`},outputs:{refresh:`refresh`},standalone:!1,features:[Kr],decls:25,vars:15,consts:[[1,`card`],[1,`card-header`,`d-flex`,`align-items-center`,`gap-2`],[1,`flex-grow-1`],[`type`,`button`,1,`btn`,`btn-sm`,`btn-outline-primary`,3,`click`,`disabled`],[1,`fas`,`fa-sync-alt`],[1,`card-body`],[1,`text-body-secondary`,`mb-3`,3,`innerHTML`],[`bindLabel`,`name`,1,`tic-picker`,`mb-3`,3,`ngModelChange`,`items`,`ngModel`,`clearable`,`searchable`,`searchFn`,`placeholder`],[`ng-option-tmp`,``],[1,`text-body-secondary`],[1,`row`,`row-cols-1`,`row-cols-sm-2`,`row-cols-lg-3`,`row-cols-xxl-4`,`g-3`,`mb-4`],[1,`col`],[1,`tic-summary-label`],[1,`tic-summary-value`],[1,`text-body-secondary`,`fw-normal`],[1,`d-flex`,`flex-wrap`,`align-items-center`,`gap-3`,`mb-2`],[1,`input-group`,`input-group-sm`,`tic-search`],[1,`input-group-text`],[1,`fas`,`fa-search`],[`type`,`search`,1,`form-control`,3,`ngModelChange`,`ngModel`,`placeholder`],[1,`form-check`,`form-switch`,`mb-0`],[`id`,`tic-hide-empty`,`type`,`checkbox`,`role`,`switch`,1,`form-check-input`,3,`ngModelChange`,`ngModel`],[`for`,`tic-hide-empty`,1,`form-check-label`],[1,`ms-auto`,`small`,`text-body-secondary`],[1,`text-body-secondary`,`mt-3`],[1,`table-responsive`],[1,`table`,`table-sm`,`table-hover`,`align-middle`,`tic-table`],[`scope`,`col`],[`scope`,`col`,1,`d-none`,`d-md-table-cell`],[`scope`,`col`,1,`text-end`],[1,`tic-section`],[`scope`,`rowgroup`,`colspan`,`3`],[1,`d-none`,`d-md-table-cell`],[1,`text-end`,`tic-value`],[1,`list-unstyled`,`mb-0`,`small`]],template:function(n,o){n&1&&(Pu(0,`div`,0),KD(1,`
  `),Pu(2,`div`,1),KD(3,`
    `),Pu(4,`span`,2),KD(5),iL(6,`translate`),Mv(),KD(7,`
    `),Pu(8,`button`,3),tp(`click`,function(){return o.refresh.emit()}),KD(9,`
      `),Qu(10,`i`,4),KD(11),iL(12,`translate`),Mv(),KD(13,`
  `),Mv(),KD(14,`
  `),Pu(15,`div`,5),KD(16,`
    `),Qu(17,`p`,6),iL(18,`translate`),KD(19,`

    `),CD(20,Ye,7,9),CD(21,Je,5,3),CD(22,at,46,23),Mv(),KD(23,`
`),Mv(),KD(24,`
`)),n&2&&(xC(5),Lv(oL(6,9,o.prefix+`.header`)),xC(3),xv(`disabled`,o.loading),xC(2),HD(`fa-spin`,o.loading),xC(),Fv(`
      `,oL(12,11,`manufacturer.tic.refresh`),`
    `),xC(6),xv(`innerHTML`,oL(18,13,o.prefix+`.subtitle`),BR),xC(3),DD(o.devices&&o.devices.length>1?20:-1),xC(),DD(o.devices&&o.devices.length===0?21:-1),xC(),DD(o.selected?22:-1))},dependencies:[yp,Lg,qo,yo,tD,Lu,qJ],styles:[`.tic-picker[_ngcontent-%COMP%]{max-width:28rem}.tic-search[_ngcontent-%COMP%]{max-width:22rem}.tic-summary-label[_ngcontent-%COMP%]{font-size:.75rem;text-transform:uppercase;letter-spacing:.04em;color:var(--%NS%bs-secondary-color)}.tic-summary-value[_ngcontent-%COMP%]{font-weight:600;overflow-wrap:anywhere}.tic-table[_ngcontent-%COMP%]   .tic-section[_ngcontent-%COMP%]   th[_ngcontent-%COMP%]{padding-top:1rem;font-size:.8rem;text-transform:uppercase;letter-spacing:.04em;color:var(--%NS%bs-secondary-color);background:transparent}.tic-table[_ngcontent-%COMP%]   .tic-value[_ngcontent-%COMP%]{font-variant-numeric:tabular-nums;white-space:nowrap}.tic-table[_ngcontent-%COMP%]   code[_ngcontent-%COMP%]{color:var(--%NS%bs-secondary-color)}`],changeDetection:1})}return e})();var ke=(()=>{class e{apiService;devices=null;loading=!1;constructor(i){this.apiService=i}ngOnInit(){this.load()}load(){this.loading=!0,this.apiService.getZlinky().subscribe({next:i=>{this.devices=(i??[]).map(Pe),this.loading=!1},error:()=>this.loading=!1})}static ɵfac=function(n){return new(n||e)(He$1(Yee))};static ɵcmp=$u({type:e,selectors:[[`app-manufacturer-zlinky`]],standalone:!1,decls:2,vars:2,consts:[[`prefix`,`manufacturer.zlinky`,3,`refresh`,`devices`,`loading`]],template:function(n,o){n&1&&(Pu(0,`app-tic-meter`,0),tp(`refresh`,function(){return o.load()}),Mv(),KD(1,`
`)),n&2&&xv(`devices`,o.devices)(`loading`,o.loading)},dependencies:[k],encapsulation:2,changeDetection:1})}return e})();var J=class{IRCode;NwkId;constructor(l,i){this.IRCode=l,this.NwkId=i}};var rt=/^\d{1,4}$/;function De(e){return(e??[]).map(l=>{let i=l.IRCode===null||l.IRCode===void 0?``:String(l.IRCode);return x(w({},l),{IRCode:i,savedIRCode:i})})}function K(e){return e.IRCode.trim()!==e.savedIRCode}function te(e){return rt.test(e.trim())}function ie(e){let l=e.filter(K);return l.length===0||l.some(i=>!te(i.IRCode))?null:l.map(i=>new J(i.IRCode.trim(),i.NwkId))}var ot=()=>[`NwkId`,`Name`,`IEEE`,`Model`,`IRCode`];var lt=()=>[10,25,50];var ct=e=>({count:e});function st(e,l){if(e&1){let i=nz();KD(0,`
      `),Pu(1,`span`,11),KD(2),iL(3,`translate`),Mv(),KD(4,`
      `),Pu(5,`button`,12),tp(`click`,function(){Wk(i);let o=RD();return $k(o.discard())}),KD(6),iL(7,`translate`),Mv(),KD(8,`
    `)}if(e&2){let i=RD();xC(2),Fv(`
        `,aL(3,3,`manufacturer.casaia.modified`,Zz(8,ct,i.modifiedCount)),`
      `),xC(3),xv(`disabled`,i.saving),xC(),Fv(`
        `,oL(7,6,`manufacturer.casaia.discard`),`
      `)}}function dt(e,l){if(e&1){let i=nz();KD(0,`
      `),Pu(1,`div`,13),KD(2,`
        `),Pu(3,`span`,14),Qu(4,`i`,15),Mv(),KD(5,`
        `),Pu(6,`input`,16),iL(7,`translate`),tp(`input`,function(o){Wk(i),RD();let m=sz(26);return $k(m.filterGlobal(o.target.value,`contains`))}),Mv(),KD(8,`
      `),Mv(),KD(9,`
    `)}e&2&&(xC(6),xv(`placeholder`,Hz(oL(7,2,`manufacturer.casaia.placeholder`))))}function pt(e,l){e&1&&(KD(0,`
        `),Pu(1,`tr`),KD(2,`
          `),Pu(3,`th`,17),KD(4),iL(5,`translate`),Qu(6,`p-sortIcon`,18),KD(7,`
          `),Mv(),KD(8,`
          `),Pu(9,`th`,19),KD(10),iL(11,`translate`),Qu(12,`p-sortIcon`,20),KD(13,`
          `),Mv(),KD(14,`
          `),Pu(15,`th`,21),KD(16),iL(17,`translate`),Qu(18,`p-sortIcon`,22),KD(19,`
          `),Mv(),KD(20,`
          `),Pu(21,`th`,23),KD(22),iL(23,`translate`),Qu(24,`p-sortIcon`,24),KD(25,`
          `),Mv(),KD(26,`
          `),Pu(27,`th`,25),KD(28),iL(29,`translate`),Mv(),KD(30,`
        `),Mv(),KD(31,`
      `)),e&2&&(xC(4),Fv(`
            `,oL(5,5,`manufacturer.casaia.name`)),xC(6),Fv(`
            `,oL(11,7,`manufacturer.casaia.model`)),xC(6),Fv(`
            `,oL(17,9,`manufacturer.casaia.nwkid`)),xC(6),Fv(`
            `,oL(23,11,`manufacturer.casaia.ieee`)),xC(6),Lv(oL(29,13,`manufacturer.casaia.ircode`)))}function mt(e,l){if(e&1){let i=nz();KD(0,`
        `),Pu(1,`tr`),KD(2,`
          `),Pu(3,`td`),KD(4),Mv(),KD(5,`
          `),Pu(6,`td`),KD(7),Mv(),KD(8,`
          `),Pu(9,`td`,26)(10,`code`),KD(11),Mv()(),KD(12,`
          `),Pu(13,`td`,27)(14,`code`),KD(15),Mv()(),KD(16,`
          `),Pu(17,`td`,25),KD(18,`
            `),Pu(19,`input`,28),iL(20,`translate`),xO(),iI(`ngModelChange`,function(o){let m=Wk(i).$implicit;return Fz(m.IRCode,o)||(m.IRCode=o),$k(o)}),tp(`keydown.enter`,function(){Wk(i);let o=RD();return $k(o.updateCasaiaDevices())}),Mv(),KD(21,`
            `),Pu(22,`div`,29),KD(23),iL(24,`translate`),Mv(),KD(25,`
          `),Mv(),KD(26,`
        `),Mv(),KD(27,`
      `)}if(e&2){let i=l.$implicit,n=RD();xC(4),Lv(i.Name),xC(3),Lv(i.Model),xC(4),Lv(i.NwkId),xC(4),Lv(i.IEEE),xC(4),HD(`casaia-modified`,n.isModified(i))(`is-invalid`,n.isModified(i)&&!n.isValidIRCode(i.IRCode)),nI(`ngModel`,i.IRCode),Yu(`aria-label`,oL(20,11,`manufacturer.casaia.ircode`)+` `+i.Name),PO(),xC(4),Lv(oL(24,13,`manufacturer.casaia.ircode_invalid`))}}var Oe=(()=>{class e{apiService;toastr;translate;rows=[];saving=!1;isModified=K;isValidIRCode=te;constructor(i,n,o){this.apiService=i,this.toastr=n,this.translate=o}ngOnInit(){this.getCasaiaDevices()}get modifiedCount(){return this.rows.filter(K).length}get canSave(){return!this.saving&&ie(this.rows)!==null}discard(){this.rows.forEach(i=>i.IRCode=i.savedIRCode)}updateCasaiaDevices(){let i=ie(this.rows);i&&(this.saving=!0,this.apiService.putCasiaIrcode(i).subscribe({next:()=>{this.saving=!1,this.getCasaiaDevices(),this.toastr.success(this.translate.instant(`api.global.succes.saved.notify`))},error:()=>this.saving=!1}))}getCasaiaDevices(){this.apiService.getCasiaDevices().subscribe(i=>this.rows=De(i))}static ɵfac=function(n){return new(n||e)(He$1(Yee),He$1(ax),He$1(eo))};static ɵcmp=$u({type:e,selectors:[[`app-manufacturer-casaia`]],standalone:!1,decls:36,vars:29,consts:[[`dt1`,``],[1,`card`],[1,`card-header`,`d-flex`,`flex-wrap`,`align-items-center`,`gap-2`],[1,`flex-grow-1`],[`type`,`button`,1,`btn`,`btn-sm`,`btn-primary`,3,`click`,`disabled`],[1,`card-body`],[1,`mb-1`],[1,`small`,`text-body-secondary`,`mb-3`],[`styleClass`,`p-datatable-sm`,`dataKey`,`NwkId`,3,`globalFilterFields`,`rowHover`,`value`,`rows`,`paginator`,`showCurrentPageReport`,`currentPageReportTemplate`,`rowsPerPageOptions`,`scrollable`],[`pTemplate`,`header`],[`pTemplate`,`body`],[1,`small`,`text-body-secondary`],[`type`,`button`,1,`btn`,`btn-sm`,`btn-outline-secondary`,3,`click`,`disabled`],[1,`input-group`,`input-group-sm`,`casaia-search`,`mb-2`],[1,`input-group-text`],[1,`fas`,`fa-search`],[`type`,`search`,1,`form-control`,3,`input`,`placeholder`],[`pSortableColumn`,`Name`],[`field`,`Name`],[`pSortableColumn`,`Model`],[`field`,`Model`],[`pSortableColumn`,`NwkId`,1,`d-none`,`d-md-table-cell`],[`field`,`NwkId`],[`pSortableColumn`,`IEEE`,1,`d-none`,`d-lg-table-cell`],[`field`,`IEEE`],[1,`casaia-ircode`],[1,`d-none`,`d-md-table-cell`],[1,`d-none`,`d-lg-table-cell`],[`type`,`text`,`inputmode`,`numeric`,`maxlength`,`4`,1,`form-control`,`form-control-sm`,3,`ngModelChange`,`keydown.enter`,`ngModel`],[1,`invalid-feedback`]],template:function(n,o){n&1&&(Pu(0,`div`,1),KD(1,`
  `),Pu(2,`div`,2),KD(3,`
    `),Pu(4,`span`,3),KD(5),iL(6,`translate`),Mv(),KD(7,`
    `),CD(8,st,9,10),Pu(9,`button`,4),tp(`click`,function(){return o.updateCasaiaDevices()}),KD(10),iL(11,`translate`),Mv(),KD(12,`
  `),Mv(),KD(13,`
  `),Pu(14,`div`,5),KD(15,`
    `),Pu(16,`p`,6),KD(17),iL(18,`translate`),Mv(),KD(19,`
    `),Pu(20,`p`,7),KD(21),iL(22,`translate`),Mv(),KD(23,`

    `),CD(24,dt,10,4),Pu(25,`p-table`,8,0),iL(27,`translate`),KD(28,`
      `),kD(29,pt,32,15,`ng-template`,9),KD(30,`
      `),kD(31,mt,28,15,`ng-template`,10),KD(32,`
    `),Mv(),KD(33,`
  `),Mv(),KD(34,`
`),Mv(),KD(35,`
`)),n&2&&(xC(5),Lv(oL(6,17,`manufacturer.casaia.header`)),xC(3),DD(o.modifiedCount>0?8:-1),xC(),xv(`disabled`,!o.canSave),xC(),Fv(`
      `,oL(11,19,`manufacturer.casaia.validate.button`),`
    `),xC(7),Lv(oL(18,21,`manufacturer.casaia.subtitle`)),xC(4),Lv(oL(22,23,`manufacturer.casaia.ircode_hint`)),xC(3),DD(o.rows.length>10?24:-1),xC(),xv(`currentPageReportTemplate`,Hz(oL(27,25,`TOTAL`)))(`globalFilterFields`,$z(27,ot))(`rowHover`,!0)(`value`,o.rows)(`rows`,10)(`paginator`,o.rows.length>10)(`showCurrentPageReport`,!0)(`rowsPerPageOptions`,$z(28,lt))(`scrollable`,!0))},dependencies:[yp,qo,bf,yo,Nc,Yt,W8,K8,qJ],styles:[`.casaia-search[_ngcontent-%COMP%]{max-width:22rem}.casaia-ircode[_ngcontent-%COMP%]{width:9rem}.casaia-modified[_ngcontent-%COMP%]:not(.is-invalid){border-color:var(--%NS%bs-primary);box-shadow:inset .25rem 0 0 var(--%NS%bs-primary)}code[_ngcontent-%COMP%]{color:var(--%NS%bs-secondary-color)}`],changeDetection:1})}return e})();var Ne=(()=>{class e{apiService;devices=null;loading=!1;constructor(i){this.apiService=i}ngOnInit(){this.load()}load(){this.loading=!0,this.apiService.getGammaTroniqueTicmeter().subscribe({next:i=>{this.devices=(i??[]).map(Me),this.loading=!1},error:()=>this.loading=!1})}static ɵfac=function(n){return new(n||e)(He$1(Yee))};static ɵcmp=$u({type:e,selectors:[[`app-manufacturer-gamma`]],standalone:!1,decls:2,vars:2,consts:[[`prefix`,`manufacturer.gamma`,3,`refresh`,`devices`,`loading`]],template:function(n,o){n&1&&(Pu(0,`app-tic-meter`,0),tp(`refresh`,function(){return o.load()}),Mv(),KD(1,`
`)),n&2&&xv(`devices`,o.devices)(`loading`,o.loading)},dependencies:[k],encapsulation:2,changeDetection:1})}return e})();var Fe=(()=>{class e{apiService;devices=null;loading=!1;constructor(i){this.apiService=i}ngOnInit(){this.load()}load(){this.loading=!0,this.apiService.getChameleonTicmeter().subscribe({next:i=>{this.devices=(i??[]).map(Ee),this.loading=!1},error:()=>this.loading=!1})}static ɵfac=function(n){return new(n||e)(He$1(Yee))};static ɵcmp=$u({type:e,selectors:[[`app-manufacturer-chameleon`]],standalone:!1,decls:2,vars:2,consts:[[`prefix`,`manufacturer.chameleon`,3,`refresh`,`devices`,`loading`]],template:function(n,o){n&1&&(Pu(0,`app-tic-meter`,0),tp(`refresh`,function(){return o.load()}),Mv(),KD(1,`
`)),n&2&&xv(`devices`,o.devices)(`loading`,o.loading)},dependencies:[k],encapsulation:2,changeDetection:1})}return e})();var ut=[{path:`casaia`,component:Oe,data:{title:`manufacturer.casaia`}},{path:`zlinky`,component:ke,data:{title:`manufacturer.zlinky`}},{path:`gamma`,component:Ne,data:{title:`manufacturer.gamma`}},{path:`chameleon`,component:Fe,data:{title:`manufacturer.chameleon`}}];var Ae=(()=>{class e{static ɵfac=function(n){return new(n||e)};static ɵmod=hi({type:e});static ɵinj=Gn({imports:[fy.forChild(ut),fy]})}return e})();var pi=(()=>{class e{static ɵfac=function(n){return new(n||e)};static ɵmod=hi({type:e});static ɵinj=Gn({imports:[Ae,wR]})}return e})();export{pi as ManufacturerModule};