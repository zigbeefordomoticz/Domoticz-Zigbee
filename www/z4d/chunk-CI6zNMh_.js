import{n as r}from"./chunk-BCm2WUo_.js";import{$n as Y,$r as tp,Bn as Tt$1,Br as oL,Cr as iI,D as Lg,Dn as Pu,Dr as jr,Dt as $k,En as PO,Et as $,F as Wp,Fn as Sz,Fr as nI,Hn as Uz,Hr as qJ,Jn as Wl,Jt as Fv,Ln as TD,Mn as RD,Nt as BD,O as Lu,Ot as $u,Q as qp,Rr as nz,T as K0,Tn as Ov,U as gf,Ut as DD,Wn as VJ,Xn as X_,Yr as sL,Yt as Fz,Z as qo,_n as Lv,_r as f1,a,ai as xO,ar as Yu,at as yo,bn as Mv,br as hi,ci as yD,dr as ax,ei as v1,en as Gn,er as YD,fn as K_,gn as Ls,gr as eo,hr as eT,ht as I,ii as xC,jn as Qu,kr as kD,ln as JD,lr as _v,mn as Kz,mt as R$1,n as a$1,nn as HD,nt as wR,oi as xv,on as I1,or as Zz,ot as yp,pi as w,pn as Kr,qn as Wk,ri as wh,rn as He,rr as Yee,sn as ID,st as v,t as p,tt as tD,un as KD,ur as aL,vr as fy,w as If,wr as iL,x as Hr,xn as ND,yr as ge$1,zt as CD}from"./main-TH7SUHVK.js";var at=(()=>{class i{constructor(){this.expanded=!0,this.depth=-1,this._currentDepth=0,this.segments=[]}ngOnChanges(){this.segments=[],this.json=this.decycle(this.json),typeof this.json==`object`?Object.keys(this.json).forEach(e=>{this.segments.push(this.parseKeyValue(e,this.json[e]))}):this.segments.push(this.parseKeyValue(`(${typeof this.json})`,this.json))}isExpandable(e){return e.type===`object`||e.type===`array`}toggle(e){this.isExpandable(e)&&(e.expanded=!e.expanded)}parseKeyValue(e,n){let o={key:e,value:n,type:void 0,description:``+n,expanded:this.isExpanded()};switch(typeof o.value){case`number`:o.type=`number`;break;case`boolean`:o.type=`boolean`;break;case`function`:o.type=`function`;break;case`string`:o.type=`string`,o.description=`"`+o.value+`"`;break;case`undefined`:o.type=`undefined`,o.description=`undefined`;break;case`object`:o.value===null?(o.type=`null`,o.description=`null`):Array.isArray(o.value)?(o.type=`array`,o.description=`Array[`+o.value.length+`] `+JSON.stringify(o.value)):o.value instanceof Date?o.type=`date`:(o.type=`object`,o.description=`Object `+JSON.stringify(o.value))}return o}isExpanded(){return this.expanded&&!(this.depth>-1&&this._currentDepth>=this.depth)}decycle(e){let n=/* @__PURE__ */ new WeakMap;return(function o(l,m){let x,C;return typeof l==`object`&&l!==null&&!(l instanceof Boolean)&&!(l instanceof Date)&&!(l instanceof Number)&&!(l instanceof RegExp)&&!(l instanceof String)?(x=n.get(l),x!==void 0?{$ref:x}:(n.set(l,m),Array.isArray(l)?(C=[],l.forEach(function(M,j){C[j]=o(M,m+`[`+j+`]`)})):(C={},Object.keys(l).forEach(function(M){C[M]=o(l[M],m+`[`+JSON.stringify(M)+`]`)})),C)):l})(e,`$`)}}return i.ɵfac=function(e){return new(e||i)},i.ɵcmp=(function(){let c=x=>[`segment`,x],e=(x,C)=>({"segment-main":!0,expandable:x,expanded:C});function n(x,C){x&1&&Qu(0,`div`,9)}function o(x,C){if(x&1&&(Pu(0,`span`,10),KD(1),Mv()),x&2){let M=RD().$implicit;xC(),Lv(M.description)}}function l(x,C){if(x&1&&(Pu(0,`section`,11),Qu(1,`ngx-json-viewer`,12),Mv()),x&2){let M=RD().$implicit,j=RD();xC(),xv(`json`,M.value)(`expanded`,j.expanded)(`depth`,j.depth)(`_currentDepth`,j._currentDepth+1)}}function m(x,C){if(x&1){let M=nz();Pu(0,`section`,2)(1,`section`,3),tp(`click`,function(){let vt=Wk(M).$implicit,bt=RD();return $k(bt.toggle(vt))}),kD(2,n,1,0,`div`,4),Pu(3,`span`,5),KD(4),Mv(),Pu(5,`span`,6),KD(6,`: `),Mv(),kD(7,o,2,1,`span`,7),Mv(),kD(8,l,2,4,`section`,8),Mv()}if(x&2){let M=C.$implicit,j=RD();xv(`ngClass`,Zz(6,c,`segment-type-`+M.type)),xC(),xv(`ngClass`,Kz(8,e,j.isExpandable(M),M.expanded)),xC(),xv(`ngIf`,j.isExpandable(M)),xC(2),Lv(M.key),xC(3),xv(`ngIf`,!M.expanded||!j.isExpandable(M)),xC(),xv(`ngIf`,M.expanded&&j.isExpandable(M))}}return $u({type:i,selectors:[[`ngx-json-viewer`]],inputs:{json:`json`,expanded:`expanded`,depth:`depth`,_currentDepth:`_currentDepth`},standalone:!1,features:[Kr],decls:2,vars:1,consts:[[1,`ngx-json-viewer`],[3,`ngClass`,4,`ngFor`,`ngForOf`],[3,`ngClass`],[3,`click`,`ngClass`],[`class`,`toggler`,4,`ngIf`],[1,`segment-key`],[1,`segment-separator`],[`class`,`segment-value`,4,`ngIf`],[`class`,`children`,4,`ngIf`],[1,`toggler`],[1,`segment-value`],[1,`children`],[3,`json`,`expanded`,`depth`,`_currentDepth`]],template:function(C,M){C&1&&(Pu(0,`section`,0),kD(1,m,9,11,`section`,1),Mv()),C&2&&(xC(),xv(`ngForOf`,M.segments))},dependencies:[f1,eT,v1,i],styles:[`@charset "UTF-8";.ngx-json-viewer[_ngcontent-%COMP%]{font-family:var(--%NS%ngx-json-font-family, monospace);font-size:var(--%NS%ngx-json-font-size, 1em);width:100%;height:100%;overflow:hidden;position:relative}.ngx-json-viewer[_ngcontent-%COMP%]   .segment[_ngcontent-%COMP%]{padding:2px;margin:1px 1px 1px 12px}.ngx-json-viewer[_ngcontent-%COMP%]   .segment[_ngcontent-%COMP%]   .segment-main[_ngcontent-%COMP%]{word-wrap:break-word}.ngx-json-viewer[_ngcontent-%COMP%]   .segment[_ngcontent-%COMP%]   .segment-main[_ngcontent-%COMP%]   .toggler[_ngcontent-%COMP%]{position:absolute;margin-left:-14px;margin-top:3px;font-size:.8em;line-height:1.2em;vertical-align:middle;color:var(--%NS%ngx-json-toggler, #787878)}.ngx-json-viewer[_ngcontent-%COMP%]   .segment[_ngcontent-%COMP%]   .segment-main[_ngcontent-%COMP%]   .toggler[_ngcontent-%COMP%]:after{display:inline-block;content:"\\25ba";transition:transform .1s ease-in}.ngx-json-viewer[_ngcontent-%COMP%]   .segment[_ngcontent-%COMP%]   .segment-main[_ngcontent-%COMP%]   .segment-key[_ngcontent-%COMP%]{color:var(--%NS%ngx-json-key, #4E187C)}.ngx-json-viewer[_ngcontent-%COMP%]   .segment[_ngcontent-%COMP%]   .segment-main[_ngcontent-%COMP%]   .segment-separator[_ngcontent-%COMP%]{color:var(--%NS%ngx-json-separator, #999)}.ngx-json-viewer[_ngcontent-%COMP%]   .segment[_ngcontent-%COMP%]   .segment-main[_ngcontent-%COMP%]   .segment-value[_ngcontent-%COMP%]{color:var(--%NS%ngx-json-value, #000)}.ngx-json-viewer[_ngcontent-%COMP%]   .segment[_ngcontent-%COMP%]   .children[_ngcontent-%COMP%]{margin-left:12px}.ngx-json-viewer[_ngcontent-%COMP%]   .segment-type-string[_ngcontent-%COMP%] > .segment-main[_ngcontent-%COMP%] > .segment-value[_ngcontent-%COMP%]{color:var(--%NS%ngx-json-string, #FF6B6B)}.ngx-json-viewer[_ngcontent-%COMP%]   .segment-type-number[_ngcontent-%COMP%] > .segment-main[_ngcontent-%COMP%] > .segment-value[_ngcontent-%COMP%]{color:var(--%NS%ngx-json-number, #009688)}.ngx-json-viewer[_ngcontent-%COMP%]   .segment-type-boolean[_ngcontent-%COMP%] > .segment-main[_ngcontent-%COMP%] > .segment-value[_ngcontent-%COMP%]{color:var(--%NS%ngx-json-boolean, #B938A4)}.ngx-json-viewer[_ngcontent-%COMP%]   .segment-type-date[_ngcontent-%COMP%] > .segment-main[_ngcontent-%COMP%] > .segment-value[_ngcontent-%COMP%]{color:var(--%NS%ngx-json-date, #05668D)}.ngx-json-viewer[_ngcontent-%COMP%]   .segment-type-array[_ngcontent-%COMP%] > .segment-main[_ngcontent-%COMP%] > .segment-value[_ngcontent-%COMP%]{color:var(--%NS%ngx-json-array, #999)}.ngx-json-viewer[_ngcontent-%COMP%]   .segment-type-object[_ngcontent-%COMP%] > .segment-main[_ngcontent-%COMP%] > .segment-value[_ngcontent-%COMP%]{color:var(--%NS%ngx-json-object, #999)}.ngx-json-viewer[_ngcontent-%COMP%]   .segment-type-function[_ngcontent-%COMP%] > .segment-main[_ngcontent-%COMP%] > .segment-value[_ngcontent-%COMP%]{color:var(--%NS%ngx-json-function, #999)}.ngx-json-viewer[_ngcontent-%COMP%]   .segment-type-null[_ngcontent-%COMP%] > .segment-main[_ngcontent-%COMP%] > .segment-value[_ngcontent-%COMP%]{color:var(--%NS%ngx-json-null, #fff)}.ngx-json-viewer[_ngcontent-%COMP%]   .segment-type-undefined[_ngcontent-%COMP%] > .segment-main[_ngcontent-%COMP%] > .segment-value[_ngcontent-%COMP%]{color:var(--%NS%ngx-json-undefined, #fff)}.ngx-json-viewer[_ngcontent-%COMP%]   .segment-type-null[_ngcontent-%COMP%] > .segment-main[_ngcontent-%COMP%] > .segment-value[_ngcontent-%COMP%]{background-color:var(--%NS%ngx-json-null-bg, red)}.ngx-json-viewer[_ngcontent-%COMP%]   .segment-type-undefined[_ngcontent-%COMP%] > .segment-main[_ngcontent-%COMP%] > .segment-key[_ngcontent-%COMP%]{color:var(--%NS%ngx-json-undefined-key, #999)}.ngx-json-viewer[_ngcontent-%COMP%]   .segment-type-undefined[_ngcontent-%COMP%] > .segment-main[_ngcontent-%COMP%] > .segment-value[_ngcontent-%COMP%]{background-color:var(--%NS%ngx-json-undefined-key, #999)}.ngx-json-viewer[_ngcontent-%COMP%]   .segment-type-object[_ngcontent-%COMP%] > .segment-main[_ngcontent-%COMP%], .ngx-json-viewer[_ngcontent-%COMP%]   .segment-type-array[_ngcontent-%COMP%] > .segment-main[_ngcontent-%COMP%]{white-space:nowrap}.ngx-json-viewer[_ngcontent-%COMP%]   .expanded[_ngcontent-%COMP%] > .toggler[_ngcontent-%COMP%]:after{transform:rotate(90deg)}.ngx-json-viewer[_ngcontent-%COMP%]   .expandable[_ngcontent-%COMP%], .ngx-json-viewer[_ngcontent-%COMP%]   .expandable[_ngcontent-%COMP%] > .toggler[_ngcontent-%COMP%]{cursor:pointer}`],changeDetection:1})})(),i})();var st=(()=>{class i{}return i.ɵfac=function(e){return new(e||i)},i.ɵmod=hi({type:i}),i.ɵinj=Gn({imports:[Wl]}),i})();var me=`ffff`;var ge=`MatchingNwkIdStrict`;function we(i){return(i??[]).flatMap(c=>c.ListOfSettings??[])}function ye(i){return i.filter(c=>c.DataType===`bool`&&c.Name!==ge)}function ie(i){return ue(i,i.current_value!==``?i.current_value:i.default_value)}function ue(i,c){return i.DataType===`bool`?c===!0||c===1||c===`1`:c}function oe(i){return String(i??me).toLowerCase().split(`,`).map(c=>c.trim()).filter(c=>c&&c!==me)}function lt(i){let c=we(i),e=c.filter(l=>l.DataType===`bool`),n=c.find(l=>l.Name===`MatchingNwkId`),o=n?oe(ie(n)).length:0;return{on:ye(c).filter(l=>ie(l)).length,atDefaults:o===0&&e.every(l=>ie(l)===ue(l,l.default_value)),devices:o}}var Ct=i=>({commit:i});var wt=i=>({count:i});var yt=i=>[`/tools`,i];var St=(i,c)=>c.path;function Mt(i,c){if(i&1&&(KD(0,`
      `),Pu(1,`div`,12),KD(2),iL(3,`translate`),Mv(),KD(4,`
      `),Pu(5,`div`,9),KD(6),iL(7,`translate`),Mv(),KD(8,`
    `)),i&2){let e=RD();xC(),xv(`title`,e.identity.gitBranch),xC(),Fv(`
        `,e.identity.gitBranch||oL(3,3,`dashboard.kpi.plugin.detached`),`
      `),xC(4),Lv(aL(7,5,`dashboard.kpi.plugin.commit`,Zz(8,Ct,e.identity.commit)))}}function Pt(i,c){if(i&1&&(KD(0,`
      `),Pu(1,`div`,4),KD(2),Mv(),KD(3,`
      `),Pu(4,`div`,13),KD(5),Mv(),KD(6,`
    `)),i&2){let e=RD();xC(2),Lv(e.identity?.version||`—`),xC(3),Lv(e.identity?.branch)}}function Et(i,c){i&1&&(KD(0),iL(1,`translate`)),i&2&&Fv(`
        `,oL(1,1,`tools.fig.debug.defaults`),`
      `)}function Tt(i,c){if(i&1&&(KD(0),iL(1,`translate`)),i&2){let e=RD();Fv(`
        `,aL(1,1,`tools.fig.debug.devices`,Zz(4,wt,e.debug.devices)),`
      `)}}function Ot(i,c){i&1&&(KD(0),iL(1,`translate`)),i&2&&Fv(`
        `,oL(1,1,`tools.debug.devices.all`),`
      `)}function kt(i,c){i&1&&(KD(0,`
        `),Qu(1,`span`,15),iL(2,`translate`),KD(3,`
      `)),i&2&&(xC(),Yu(`aria-label`,oL(2,1,`tools.tabs.newerrors`)))}function Nt(i,c){if(i&1&&(KD(0,`
    `),Pu(1,`a`,14),KD(2),iL(3,`translate`),CD(4,kt,4,3),Mv(),KD(5,`
  `)),i&2){let e=c.$implicit,n=RD();xC(),HD(`active`,n.active===e.path),xv(`routerLink`,Zz(8,yt,e.path)),Yu(`aria-current`,n.active===e.path?`page`:null),xC(),Fv(``,oL(3,6,e.label),`
      `),xC(2),DD(e.path===`error`&&n.newErrors?4:-1)}}var U=(()=>{class i extends p{apiService;headerService;active;plugin;identity;pluginTone=`secondary`;debug=null;newErrors=!1;tabs=[{path:`link`,label:`tools.tabs.data`},{path:`debug`,label:`tools.debug`},{path:`error`,label:`tools.tabs.errors`}];constructor(e,n){super(),this.apiService=e,this.headerService=n}ngOnInit(){this.subs.sink=this.headerService.logError.subscribe(e=>this.newErrors=!!e),this.apiService.getPlugin().subscribe(e=>{this.plugin=e,this.identity=a(e),this.pluginTone=a$1(e)}),this.refreshDebug()}refreshDebug(){this.apiService.getSettingsDebug().subscribe(e=>this.debug=lt(e))}static ɵfac=function(n){return new(n||i)(He(Yee),He(R$1))};static ɵcmp=$u({type:i,selectors:[[`app-tools-tabs`]],inputs:{active:`active`},standalone:!1,features:[yD],decls:69,vars:38,consts:[[`role`,`status`,1,`figures`],[1,`figure`],[1,`figure-label`],[1,`dot`,`dot-secondary`],[1,`figure-value`,`text-truncate`],[`translate`,`tools.fig.certified.detail`,1,`figure-detail`],[`routerLink`,`/tools/debug`,1,`figure`],[1,`dot`],[1,`figure-value`],[1,`figure-detail`],[`routerLink`,`/tools/error`,1,`figure`],[1,`page-tabs`],[1,`figure-value`,`text-truncate`,3,`title`],[1,`figure-detail`,`text-truncate`],[1,`page-tab`,3,`routerLink`],[1,`new-errors`]],template:function(n,o){n&1&&(Pu(0,`div`,0),KD(1,`
  `),Pu(2,`div`,1),KD(3,`
    `),Pu(4,`div`,2),KD(5,`
      `),Qu(6,`span`),KD(7),iL(8,`translate`),Mv(),KD(9,`
    `),CD(10,Mt,9,10)(11,Pt,7,2),Mv(),KD(12,`
  `),Pu(13,`div`,1),KD(14,`
    `),Pu(15,`div`,2),Qu(16,`span`,3),KD(17),iL(18,`translate`),Mv(),KD(19,`
    `),Pu(20,`div`,4),KD(21),Mv(),KD(22,`
    `),Qu(23,`div`,5),KD(24,`
  `),Mv(),KD(25,`
  `),Pu(26,`a`,6),KD(27,`
    `),Pu(28,`div`,2),KD(29,`
      `),Pu(30,`span`,7),KD(31,`
      `),Mv(),KD(32),iL(33,`translate`),Mv(),KD(34,`
    `),Pu(35,`div`,8),KD(36),Mv(),KD(37,`
    `),Pu(38,`div`,9),KD(39,`
      `),CD(40,Et,2,3)(41,Tt,2,6)(42,Ot,2,3),Mv(),KD(43,`
  `),Mv(),KD(44,`
  `),Pu(45,`a`,10),KD(46,`
    `),Pu(47,`div`,2),KD(48,`
      `),Qu(49,`span`,7),KD(50),iL(51,`translate`),Mv(),KD(52,`
    `),Pu(53,`div`,8),KD(54),iL(55,`translate`),Mv(),KD(56,`
    `),Pu(57,`div`,9),KD(58),iL(59,`translate`),Mv(),KD(60,`
  `),Mv(),KD(61,`
`),Mv(),KD(62,`

`),Pu(63,`nav`,11),iL(64,`translate`),KD(65,`
  `),ID(66,Nt,6,10,null,null,St),Mv(),KD(68,`
`)),n&2&&(xC(6),Sz(Uz(`dot dot-`,o.pluginTone)),xC(),Fv(``,oL(8,24,`dashboard.kpi.plugin`),`
    `),xC(3),DD(o.identity&&!o.identity.release?10:11),xC(7),Lv(oL(18,26,`tools.fig.certified`)),xC(4),Lv(o.plugin?.CertifiedDbVersion||`—`),xC(9),HD(`dot-info`,o.debug&&!o.debug.atDefaults)(`dot-secondary`,!o.debug||o.debug.atDefaults),xC(2),Fv(`
      `,oL(33,28,`tools.fig.debug`),`
    `),xC(4),Lv(o.debug?o.debug.on:`—`),xC(4),DD(o.debug?.atDefaults?40:o.debug?.devices?41:o.debug?42:-1),xC(5),HD(`figure-warning`,o.newErrors),xC(4),HD(`dot-danger`,o.newErrors)(`dot-success`,!o.newErrors),xC(),Fv(`
      `,oL(51,30,`tools.tabs.errors`),`
    `),xC(4),Lv(oL(55,32,o.newErrors?`tools.tabs.newerrors`:`tools.fig.errors.none`)),xC(4),Fv(``,oL(59,34,`tools.fig.errors.detail`),` →`),xC(5),Yu(`aria-label`,oL(64,36,`tools.tabs.label`)),xC(3),TD(o.tabs))},dependencies:[VJ,wh,qJ],styles:[`.figures[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem;margin:1rem 0}.figure[_ngcontent-%COMP%]{flex:1 1 9.5rem;min-width:0;padding:.75rem 1rem;color:var(--%NS%bs-body-color);text-decoration:none;background-color:var(--%NS%bs-body-bg);border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}button.figure[_ngcontent-%COMP%]{display:flex;flex-direction:column;text-align:start}a.figure[_ngcontent-%COMP%]:hover, button.figure[_ngcontent-%COMP%]:hover, .figure-active[_ngcontent-%COMP%]{border-color:var(--%NS%bs-primary)}.figure-active[_ngcontent-%COMP%]{box-shadow:inset 0 0 0 1px var(--%NS%bs-primary)}.figure-warning[_ngcontent-%COMP%]{background-color:var(--%NS%bs-warning-bg-subtle);border-color:var(--%NS%bs-warning-border-subtle)}.figure-label[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:center;font-size:.75rem;font-weight:600;color:var(--%NS%bs-secondary-color);text-transform:uppercase;letter-spacing:.04em}.figure-value[_ngcontent-%COMP%]{margin-top:.25rem;font-size:1.375rem;font-weight:600;line-height:1.2;font-variant-numeric:tabular-nums}.figure-detail[_ngcontent-%COMP%]{min-height:1.2rem;font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.page-tabs[_ngcontent-%COMP%]{display:flex;gap:.25rem;overflow-x:auto;margin-bottom:1.25rem;border-bottom:1px solid var(--%NS%bs-border-color)}.page-tab[_ngcontent-%COMP%]{margin-bottom:-1px;padding:.625rem .875rem;color:var(--%NS%bs-secondary-color);white-space:nowrap;border-bottom:2px solid transparent}.page-tab[_ngcontent-%COMP%]:hover{color:var(--%NS%bs-body-color)}.page-tab.active[_ngcontent-%COMP%]{font-weight:600;color:var(--%NS%bs-body-color);border-bottom-color:var(--%NS%bs-primary)}button.page-tab[_ngcontent-%COMP%]{background:none;border-width:0 0 2px}`,`.page-tab[_ngcontent-%COMP%]{display:inline-flex;gap:.375rem;align-items:center}.new-errors[_ngcontent-%COMP%]{width:.5rem;height:.5rem;background-color:var(--%NS%bs-danger);border-radius:50%}`],changeDetection:1})}return i})();var Pe=i=>({count:i});var It=(i,c)=>({on:i,total:c});var ct=(i,c)=>c.key;var dt=(i,c)=>c.Name;function Dt(i,c){if(i&1){let e=nz();KD(0,`
          `),Pu(1,`button`,20),tp(`click`,function(){let o=Wk(e).$implicit,l=RD();return $k(l.applyPreset(o.modules))}),KD(2,`
            `),Pu(3,`b`),KD(4),iL(5,`translate`),Mv(),KD(6,`
            `),Pu(7,`span`,12),KD(8),Mv(),KD(9,`
          `),Mv(),KD(10,`
        `)}if(i&2){let e=c.$implicit,n=RD();xC(4),Lv(oL(5,2,`tools.debug.preset.`+e.key)),xC(4),Lv(n.presetModules(e.modules))}}function Bt(i,c){if(i&1&&(KD(0),Pu(1,`span`,26),KD(2),Mv(),KD(3,`
              `)),i&2){let e=c.item;Fv(`
                `,e.ZDeviceName||e._NwkId,` `),xC(2),Fv(`· `,e._NwkId)}}function Vt(i,c){if(i&1){let e=nz();KD(0,`
            `),Pu(1,`div`,27),KD(2,`
              `),Pu(3,`input`,28),xO(),iI(`ngModelChange`,function(o){Wk(e);let l=RD(3);return Fz(l.values[l.strictMatching],o)||(l.values[l.strictMatching]=o),$k(o)}),Mv(),KD(4,`
              `),Qu(5,`label`,29),KD(6,`
              `),Pu(7,`small`,30),KD(8),iL(9,`translate`),Pu(10,`span`,25),KD(11),Mv()(),KD(12,`
            `),Mv(),KD(13,`
          `)}if(i&2){let e=RD(3);xC(3),xv(`disabled`,!e.matching.length),nI(`ngModel`,e.values[e.strictMatching]),PO(),xC(5),Fv(``,oL(9,4,`tools.debug.strict.hint`),`
                `),xC(3),Lv(e.strictMatching)}}function zt(i,c){if(i&1){let e=nz();KD(0,`
          `),Pu(1,`div`,21),KD(2,`
            `),Qu(3,`label`,22),KD(4,`
            `),Pu(5,`ng-select`,23),iL(6,`translate`),xO(),tp(`ngModelChange`,function(o){Wk(e);let l=RD(2);return $k(l.setMatching(o))}),KD(7,`
              `),kD(8,Bt,4,2,`ng-template`,24),KD(9,`
            `),Mv(),KD(10,`
            `),Pu(11,`small`,12),KD(12),iL(13,`translate`),Pu(14,`span`,25),KD(15,`MatchingNwkId`),Mv()(),KD(16,`
          `),Mv(),KD(17,`
          `),CD(18,Vt,14,6)}if(i&2){let e=RD(2);xC(5),xv(`items`,e.devices)(`multiple`,!0)(`ngModel`,e.matching)(`placeholder`,oL(6,6,`tools.debug.devices.all`)),PO(),xC(7),Fv(``,oL(13,8,`tools.debug.devices.hint`),` `),xC(6),DD(e.strictMatching in e.values?18:-1)}}function Ft(i,c){i&1&&(KD(0,`
                `),Qu(1,`span`,35),KD(2,`
              `))}function Rt(i,c){if(i&1){let e=nz();KD(0,`
          `),Pu(1,`div`,31),KD(2,`
            `),Pu(3,`label`,32),KD(4),iL(5,`translate`),CD(6,Ft,3,0),Pu(7,`small`,33),KD(8),Mv(),KD(9,`
            `),Mv(),KD(10,`
            `),Pu(11,`input`,34),xO(),iI(`ngModelChange`,function(o){Wk(e);let l=RD().$implicit,m=RD();return Fz(m.values[l.Name],o)||(m.values[l.Name]=o),$k(o)}),Mv(),KD(12,`
          `),Mv(),KD(13,`
        `)}if(i&2){let e=RD().$implicit,n=RD();xC(3),xv(`for`,`debug-`+e.Name),xC(),Fv(`
              `,oL(5,6,`tools.debug.limit.`+e.Name),`
              `),xC(2),DD(n.restartNeeded(e)?6:-1),xC(2),Lv(e.Name),xC(3),xv(`id`,`debug-`+e.Name),nI(`ngModel`,n.values[e.Name]),PO()}}function At(i,c){if(i&1&&(KD(0,`
        `),CD(1,zt,19,10)(2,Rt,14,8)),i&2){let e=c.$implicit;xC(),DD(e.Name===`MatchingNwkId`?1:2)}}function Wt(i,c){if(i&1&&(KD(0,`
                  `),Pu(1,`small`,33),KD(2),Mv(),KD(3,`
                `)),i&2){let e=RD().$implicit;xC(2),Lv(e.Name)}}function $t(i,c){if(i&1){let e=nz();KD(0,`
            `),Pu(1,`div`,37),KD(2,`
              `),Pu(3,`input`,38),xO(),iI(`ngModelChange`,function(o){let l=Wk(e).$implicit,m=RD(3);return Fz(m.values[l.Name],o)||(m.values[l.Name]=o),$k(o)}),Mv(),KD(4,`
              `),Pu(5,`label`,39),KD(6),CD(7,Wt,4,1),Mv(),KD(8,`
            `),Mv(),KD(9,`
          `)}if(i&2){let e=c.$implicit,n=RD(3);xC(),HD(`on`,n.values[e.Name]),xC(2),xv(`id`,`debug-`+e.Name),nI(`ngModel`,n.values[e.Name]),PO(),xC(2),xv(`for`,`debug-`+e.Name),xC(),Fv(`
                `,n.label(e),`
                `),xC(),DD(n.label(e)!==e.Name?7:-1)}}function Lt(i,c){if(i&1&&(KD(0,`
        `),Pu(1,`div`,36),KD(2,`
          `),Pu(3,`h3`),KD(4),iL(5,`translate`),Pu(6,`span`,12),KD(7),iL(8,`translate`),Mv(),KD(9,`
          `),Mv(),KD(10,`
          `),ID(11,$t,10,7,null,null,dt),Mv(),KD(13,`
      `)),i&2){let e=RD().$implicit,n=RD();xC(4),Fv(`
            `,oL(5,2,`tools.debug.cat.`+e.key),`
            `),xC(3),Lv(aL(8,4,`tools.debug.cat.count`,Kz(7,It,n.onIn(e),e.settings.length))),xC(4),TD(n.shown(e))}}function Zt(i,c){if(i&1&&(KD(0,`
      `),CD(1,Lt,14,10)),i&2){let e=c.$implicit,n=RD();xC(),DD(n.shown(e).length?1:-1)}}function Ht(i,c){if(i&1){let e=nz();KD(0,`
      `),Pu(1,`button`,40),tp(`click`,function(){Wk(e);let o=RD();return $k(o.discard())}),KD(2),iL(3,`translate`),Mv(),KD(4,`
    `)}i&2&&(xC(2),Fv(`
        `,oL(3,1,`tools.bind.discard`),`
      `))}var Jt=[{key:`options`,modules:[`enablePluginLogging`,`logDeviceUpdate`,`logThreadName`,`ZigpyDefaultLoggingInfo`,`trackTransportError`,`trackZclClustersIn`,`trackZclClustersOut`,`trackZdpClustersIn`,`trackZdpClustersOut`,`showTimeOutMsg`,`enableStructuredDeviceTrace`]},{key:`devices`,modules:[`Pairing`,`DeviceAnnoucement`,`WidgetCreation`,`Widget`,`WidgetUpdate`,`WidgetLevel3`,`WidgetReset`,`DeviceParameter`,`Database`,`Heartbeat`,`ReadAttributes`,`ReadAttributeMaxAttributes`,`WriteAttributes`,`ConfigureReporting`,`Binding`,`BatteryManagement`,`CustomDevicePolling`,`PollControl`,`Groups`,`GreenPower`,`Scene`,`OTA`,`z4dCertifiedDevices`]},{key:`messages`,modules:[`Cluster`,`ZclClusters`,`zclCommand`,`zclDecoder`,`zclDefaultResponse`,`zdpCommand`,`zdpDecoder`,`inRawAPS`,`outRawAPS`,`Command`,`BasicOutput`,`Input`,`IAS`,`IAS_ACE`,`Temperature`,`Humidity`,`Barometer`,`Illuminance`,`Occupancy`,`Electric`,`Flow`,`Thermostats`,`thermoSettings`,`thermoUISettings`,`iasSettings`,`occupancySettings`,`onoffSettings`,`tuyaSettings`]},{key:`radio`,modules:[`Transport`,`Transport8000`,`Transport8002`,`Transport8011`,`Transport8012`,`TransportError`,`TransportFrwder`,`TransportPluginEncoder`,`TransportProto`,`TransportRder`,`TransportSerial`,`TransportTcpip`,`TransportWrter`,`TransportZigpy`,`TransportZigpyStack`,`Zigpy`,`ZigpyZNP`,`ZigpyEZSP`,`ZigpydeCONZ`,`ZigpyBLZ`,`ZigpyZigate`,`ZigpyTopology`,`ZigpyReactTime`,`ZiGateReactTime`,`ThreadCommunication`,`ThreadDomoticz`,`ThreadForwarder`,`ThreadWriter`,`coordinatorCmd`,`zigateCommand`,`PDM`,`PiZigate`,`NXPExtendedErrorCode`,`NetworkEnergy`,`NetworkMap`]},{key:`manufacturers`,modules:[`CasaIA`,`Chameleon`,`Danfoss`,`Enki`,`GammaTroniques`,`Gledopto`,`Heiman`,`Ikea`,`Legrand`,`Livolo`,`Lumi`,`Namron`,`Orvibo`,`Philips`,`Pluzzy`,`Profalux`,`Schneider`,`Sonoff`,`Sunricher`,`Tuya`,`Tuya0601`,`TuyaTS011F`,`ZLinky`,`ZosungIR`]},{key:`plugin`,modules:[`Plugin`,`PluginTools`,`AbstractDz`,`DZapi`,`DNS`,`ListImportedModules`,`Matomo`,`MemoryLeak`,`StopProcess`,`TimeServer`,`WebServer`,`WebUIReactTime`]}];var Qt=[{key:`pairing`,modules:[`Pairing`,`DeviceAnnoucement`,`WidgetCreation`,`Binding`,`ConfigureReporting`]},{key:`update`,modules:[`Heartbeat`,`Input`,`zclDecoder`,`ReadAttributes`,`WidgetUpdate`]},{key:`radio`,modules:[`TransportZigpy`,`Zigpy`,`ZigpyZNP`,`ZigpyEZSP`,`ZigpydeCONZ`,`ZigpyBLZ`]},{key:`ota`,modules:[`OTA`]}];var Gt=[`MatchingNwkId`,`LQIthreshold`,`loggingBackupCount`,`loggingMaxMegaBytes`];var Ut=new Intl.Collator(`en`,{sensitivity:`base`,numeric:!0});var pt=(()=>{class i{apiService;headerService;toastr;translate;tabs;settings=[];categories=[];values={};devices=[];matching=[];search=``;saving=!1;presets=Qt;strictMatching=ge;initial={};defaults={};constructor(e,n,o,l){this.apiService=e,this.headerService=n,this.toastr=o,this.translate=l}ngOnInit(){this.load(),this.apiService.getZDeviceName().subscribe(e=>{this.devices=(e??[]).sort((n,o)=>(n.ZDeviceName||n._NwkId).localeCompare(o.ZDeviceName||o._NwkId))})}get enabled(){return this.categories.flatMap(e=>e.settings.filter(n=>this.values[n.Name]).map(n=>n.Name))}get changes(){return this.settings.map(e=>e.Name).filter(e=>String(this.values[e])!==String(this.initial[e]))}get limits(){return Gt.map(e=>this.settings.find(n=>n.Name===e)).filter(e=>!!e)}shown(e){let n=this.search.trim().toLowerCase();return n?e.settings.filter(o=>o.Name.toLowerCase().includes(n)||this.label(o).toLowerCase().includes(n)):e.settings}onIn(e){return e.settings.filter(n=>this.values[n.Name]).length}label(e){return this.translate.instant(e.Name)}applyPreset(e){e.filter(n=>n in this.values).forEach(n=>this.values[n]=!0)}presetModules(e){return e.filter(n=>n in this.values).join(`, `)}get resettable(){return this.categories.flatMap(e=>e.settings.map(n=>n.Name)).concat(`MatchingNwkId`,ge).filter(e=>e in this.defaults)}get atDefaults(){return this.resettable.every(e=>String(this.values[e])===String(this.defaults[e]))}restoreDefaults(){this.resettable.forEach(e=>this.values[e]=this.defaults[e]),this.matching=oe(this.values.MatchingNwkId)}setMatching(e){this.matching=e??[],this.values.MatchingNwkId=this.matching.length?this.matching.join(`,`):me}restartNeeded(e){return!!e.restart_need}discard(){this.values=w({},this.initial),this.matching=oe(this.values.MatchingNwkId)}save(){let e={};this.changes.forEach(n=>{let o=this.values[n];e[n]={current:typeof o==`boolean`?o?1:0:o}}),this.saving=!0,this.apiService.putSettingsDebug(e).subscribe({next:()=>{this.saving=!1,this.toastr.success(this.translate.instant(`api.global.succes.saved.notify`)),this.load(),this.tabs?.refreshDebug(),this.apiService.getRestartNeeded().subscribe(n=>{n?.RestartNeeded>0&&(this.headerService.setRestart(!0),this.toastr.warning(this.translate.instant(`tools.debug.restart`)))})},error:()=>this.saving=!1})}load(){this.apiService.getSettingsDebug().subscribe(e=>{this.settings=we(e),this.initial={},this.defaults={},this.settings.forEach(m=>{this.initial[m.Name]=ie(m),this.defaults[m.Name]=ue(m,m.default_value)}),this.values=w({},this.initial),this.matching=oe(this.values.MatchingNwkId);let n=ye(this.settings),o=/* @__PURE__ */ new Set;this.categories=Jt.map(m=>{let x=m.modules.map(C=>n.find(M=>M.Name===C)).filter(C=>!!C);return x.forEach(C=>o.add(C.Name)),{key:m.key,settings:x}});let l=n.filter(m=>!o.has(m.Name));this.categories.push({key:`libraries`,settings:l.filter(m=>m.Name.startsWith(`Python/`))}),this.categories.push({key:`other`,settings:l.filter(m=>!m.Name.startsWith(`Python/`))}),this.categories=this.categories.filter(m=>m.settings.length),this.categories.forEach(m=>m.settings.sort((x,C)=>Ut.compare(x.Name,C.Name)))})}static ɵfac=function(n){return new(n||i)(He(Yee),He(R$1),He(ax),He(eo))};static ɵcmp=$u({type:i,selectors:[[`app-debug-settings`]],viewQuery:function(n,o){if(n&1&&ND(U,5),n&2){let l;Ov(l=_v())&&(o.tabs=l.first)}},standalone:!1,decls:75,vars:31,consts:[[`active`,`debug`],[1,`top`],[1,`card`],[1,`card-body`],[`translate`,`tools.debug.presets.title`,1,`card-title`],[`translate`,`tools.debug.presets.hint`,1,`hint`],[1,`presets`],[`translate`,`tools.debug.limits.title`,1,`card-title`],[`translate`,`tools.debug.limits.hint`,1,`hint`],[1,`card`,`modules`],[1,`modules-head`],[`translate`,`tools.debug.modules.title`,1,`card-title`],[1,`hint`],[1,`head-tools`],[`type`,`search`,1,`form-control`,3,`ngModelChange`,`ngModel`,`placeholder`],[`type`,`button`,1,`btn`,`btn-link`,3,`click`,`disabled`],[1,`categories`],[1,`save-bar`],[1,`hint`,`flex-grow-1`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`,`disabled`],[`type`,`button`,1,`preset`,3,`click`],[1,`field`],[`for`,`debug-devices`,`translate`,`tools.debug.devices`],[`labelForId`,`debug-devices`,`bindLabel`,`ZDeviceName`,`bindValue`,`_NwkId`,3,`ngModelChange`,`items`,`multiple`,`ngModel`,`placeholder`],[`ng-option-tmp`,``],[1,`font-monospace`],[1,`text-body-secondary`],[1,`form-check`,`form-switch`,`strict`],[`type`,`checkbox`,`role`,`switch`,`id`,`debug-strict`,`aria-describedby`,`debug-strict-hint`,1,`form-check-input`,3,`ngModelChange`,`disabled`,`ngModel`],[`for`,`debug-strict`,`translate`,`tools.debug.strict`,1,`form-check-label`],[`id`,`debug-strict-hint`,1,`hint`,`d-block`],[1,`field`,`field-inline`],[3,`for`],[1,`hint`,`d-block`,`font-monospace`],[`type`,`number`,`min`,`0`,1,`form-control`,`narrow`,3,`ngModelChange`,`id`,`ngModel`],[`translate`,`tools.debug.restarttag`,1,`tag`],[1,`category`],[1,`form-check`,`form-switch`,`toggle`],[`type`,`checkbox`,`role`,`switch`,1,`form-check-input`,3,`ngModelChange`,`id`,`ngModel`],[1,`form-check-label`,3,`for`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`]],template:function(n,o){n&1&&(Qu(0,`app-tools-tabs`,0),KD(1,`

`),Pu(2,`div`,1),KD(3,`
  `),Pu(4,`section`,2),KD(5,`
    `),Pu(6,`div`,3),KD(7,`
      `),Qu(8,`h2`,4),KD(9,`
      `),Qu(10,`p`,5),KD(11,`
      `),Pu(12,`div`,6),KD(13,`
        `),ID(14,Dt,11,4,null,null,ct),Mv(),KD(16,`
    `),Mv(),KD(17,`
  `),Mv(),KD(18,`

  `),Pu(19,`section`,2),KD(20,`
    `),Pu(21,`div`,3),KD(22,`
      `),Qu(23,`h2`,7),KD(24,`
      `),Qu(25,`p`,8),KD(26,`
      `),ID(27,At,3,1,null,null,dt),Mv(),KD(29,`
  `),Mv(),KD(30,`
`),Mv(),KD(31,`

`),Pu(32,`section`,9),KD(33,`
  `),Pu(34,`div`,10),KD(35,`
    `),Pu(36,`div`),KD(37,`
      `),Qu(38,`h2`,11),KD(39,`
      `),Pu(40,`span`,12),KD(41),iL(42,`translate`),Mv(),KD(43,`
    `),Mv(),KD(44,`
    `),Pu(45,`div`,13),KD(46,`
      `),Pu(47,`input`,14),iL(48,`translate`),iL(49,`translate`),xO(),iI(`ngModelChange`,function(m){return Fz(o.search,m)||(o.search=m),m}),Mv(),KD(50,`
      `),Pu(51,`button`,15),tp(`click`,function(){return o.restoreDefaults()}),KD(52),iL(53,`translate`),Mv(),KD(54,`
    `),Mv(),KD(55,`
  `),Mv(),KD(56,`

  `),Pu(57,`div`,16),KD(58,`
    `),ID(59,Zt,2,1,null,null,ct),Mv(),KD(61,`

  `),Pu(62,`div`,17),KD(63,`
    `),Pu(64,`span`,18),KD(65),iL(66,`translate`),Mv(),KD(67,`
    `),CD(68,Ht,5,3),Pu(69,`button`,19),tp(`click`,function(){return o.save()}),KD(70),iL(71,`translate`),Mv(),KD(72,`
  `),Mv(),KD(73,`
`),Mv(),KD(74,`
`)),n&2&&(xC(14),TD(o.presets),xC(13),TD(o.limits),xC(14),Lv(aL(42,10,`tools.debug.modules.on`,Zz(25,Pe,o.enabled.length))),xC(6),nI(`ngModel`,o.search),xv(`placeholder`,oL(48,13,`tools.debug.search`)),Yu(`aria-label`,oL(49,15,`tools.debug.search`)),PO(),xC(4),xv(`disabled`,o.atDefaults),xC(),Fv(`
        `,oL(53,17,`tools.debug.defaults`),`
      `),xC(7),TD(o.categories),xC(6),Lv(aL(66,19,`tools.debug.changes`,Zz(27,Pe,o.changes.length))),xC(3),DD(o.changes.length?68:-1),xC(),xv(`disabled`,!o.changes.length||o.saving),xC(),Fv(`
      `,aL(71,22,`tools.bind.save`,Zz(29,Pe,o.changes.length)),`
    `))},dependencies:[yp,If,Lg,qo,gf,yo,tD,Lu,VJ,U,qJ],styles:[`.top[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1.25rem;margin-bottom:1.25rem}.top[_ngcontent-%COMP%] > .card[_ngcontent-%COMP%]{flex:1 1 22rem;min-width:0}.card-title[_ngcontent-%COMP%]{margin-bottom:.25rem;font-size:1rem;font-weight:600}.hint[_ngcontent-%COMP%]{font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.presets[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.75rem}.preset[_ngcontent-%COMP%]{display:flex;flex:1 1 13rem;flex-direction:column;gap:.125rem;align-items:flex-start;min-height:2.75rem;padding:.625rem .75rem;color:var(--%NS%bs-body-color);text-align:left;background:var(--%NS%bs-body-bg);border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}.preset[_ngcontent-%COMP%]:hover{border-color:var(--%NS%bs-primary)}.preset[_ngcontent-%COMP%]   b[_ngcontent-%COMP%]{font-size:.875rem}.preset[_ngcontent-%COMP%]   .hint[_ngcontent-%COMP%]{font-size:.75rem}.field[_ngcontent-%COMP%]{display:flex;flex-direction:column;gap:.25rem;margin-top:.75rem}.field[_ngcontent-%COMP%]   label[_ngcontent-%COMP%]{font-size:.875rem;font-weight:600}.field-inline[_ngcontent-%COMP%]{flex-flow:row wrap;gap:.5rem 1rem;align-items:center;justify-content:space-between}.field-inline[_ngcontent-%COMP%]   label[_ngcontent-%COMP%]{flex:1 1 12rem}.strict[_ngcontent-%COMP%]{margin-top:.75rem;font-size:.875rem}.narrow[_ngcontent-%COMP%]{width:7rem}.tag[_ngcontent-%COMP%]{padding:0 .5rem;font-size:.6875rem;font-weight:600;color:var(--%NS%bs-warning-text-emphasis);background-color:var(--%NS%bs-warning-bg-subtle);border-radius:999px}.modules-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem 1rem;align-items:center;justify-content:space-between;padding:1rem 1rem .75rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.head-tools[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;align-items:center}.head-tools[_ngcontent-%COMP%]   .form-control[_ngcontent-%COMP%]{width:16rem}.categories[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1rem 1.5rem;padding:1rem}.category[_ngcontent-%COMP%]{flex:1 1 15rem;min-width:0}.category[_ngcontent-%COMP%]   h3[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:baseline;justify-content:space-between;margin-bottom:.375rem;font-size:.875rem;font-weight:600}.category[_ngcontent-%COMP%]   h3[_ngcontent-%COMP%]   .hint[_ngcontent-%COMP%]{font-size:.75rem;font-weight:400}.toggle[_ngcontent-%COMP%]{min-height:1.875rem;margin:0;padding:.25rem .5rem .25rem 2.75rem;font-size:.8125rem;border-radius:var(--%NS%bs-border-radius)}.toggle.on[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle)}.toggle.on[_ngcontent-%COMP%]   .form-check-label[_ngcontent-%COMP%]{font-weight:600}.save-bar[_ngcontent-%COMP%]{position:sticky;bottom:var(--%NS%z4d-status-bar-height, 0);z-index:1;display:flex;flex-wrap:wrap;gap:.5rem .75rem;align-items:center;padding:.75rem 1rem;background-color:var(--%NS%bs-body-bg);border-top:1px solid var(--%NS%bs-border-color-translucent);border-radius:0 0 var(--%NS%bs-border-radius) var(--%NS%bs-border-radius)}`],changeDetection:1})}return i})();var qt=/* @__PURE__ */ new Set([`password`,`username`,`mode5`,`webusername`,`webpassword`,`network key`,`security_key`]);var mt=`[removed]`;function R(i){if(Array.isArray(i))return i.map(c=>R(c));if(i&&typeof i==`object`){let c={};return Object.keys(i).forEach(e=>{c[e]=qt.has(e.toLowerCase())?mt:R(i[e])}),c}return typeof i==`string`?i.replace(/(\w+:\/\/)[^/@\s]+@/g,`$1${mt}@`):i}function gt(i,c){let e=Number(i?.Duration??0),n=Number(i?.Starttime??0);return e===255?!0:e>0&&c<n+e}var Kt=[`detail`];var Yt=[`clearModal`];var Xt=i=>({date:i});function en(i,c){if(i&1&&(KD(0,`
      `),Pu(1,`option`,11),KD(2),Mv(),KD(3,`
    `)),i&2){let e=c.$implicit;xC(),xv(`value`,e),xC(),Lv(e)}}function tn(i,c){i&1&&(KD(0,`
  `),Pu(1,`section`,12),KD(2,`
    `),Qu(3,`div`,13),KD(4,`
  `),Mv(),KD(5,`
`))}function nn(i,c){if(i&1&&(KD(0),iL(1,`date`),iL(2,`translate`)),i&2){let e=RD(2).$implicit;Fv(`
                `,aL(2,4,`tools.errors.started`,Zz(7,Xt,aL(1,1,e.start*1e3,`dd/MM HH:mm`))),`
              `)}}function on(i,c){i&1&&(KD(0),iL(1,`translate`)),i&2&&Fv(`
                `,oL(1,1,`tools.errors.earlier`),`
              `)}function rn(i,c){if(i&1&&(KD(0,`
                  `),Pu(1,`span`,20),KD(2),Mv(),KD(3,`
                `)),i&2){let e=RD().$implicit;xC(2),Lv(e.code)}}function an(i,c){if(i&1&&(KD(0,`
                `),Pu(1,`span`,19),KD(2),Mv(),KD(3,`
              `)),i&2){let e=RD().$implicit;xC(2),YD(``,e.device?.name||e.nwkid,` · `,e.nwkid)}}function sn(i,c){if(i&1){let e=nz();KD(0,`
            `),Pu(1,`button`,18),tp(`click`,function(){let o=Wk(e).$implicit,l=RD(2).$implicit,m=RD(2);return $k(m.select(l,o))}),KD(2,`
              `),Pu(3,`span`,19),KD(4,`
                `),Pu(5,`span`),KD(6),iL(7,`date`),Mv(),KD(8,`
                `),CD(9,rn,4,1),Mv(),KD(10,`
              `),Pu(11,`b`),KD(12),Mv(),KD(13,`
              `),CD(14,an,4,2),Mv(),KD(15,`
          `)}if(i&2){let e=c.$implicit,n=RD(4);xC(),HD(`active`,n.selected===e),Yu(`aria-current`,n.selected===e?`true`:null),xC(5),YD(``,aL(7,8,e.time*1e3,`dd/MM HH:mm:ss`),` · `,e.module),xC(3),DD(e.code?9:-1),xC(3),Lv(e.message),xC(2),DD(e.nwkid?14:-1)}}function ln(i,c){if(i&1&&(KD(0,`
          `),Pu(1,`div`,17),KD(2,`
            `),Pu(3,`b`),KD(4,`
              `),CD(5,nn,3,9)(6,on,2,3),Mv(),KD(7,`
            `),Pu(8,`span`),KD(9),Mv(),KD(10,`
          `),Mv(),KD(11,`
          `),ID(12,sn,16,11,null,null,K_)),i&2){let e=RD().$implicit,n=RD(2);xC(5),DD(e.start?5:6),xC(4),YD(``,e.plugin,` · `,n.shown(e).length),xC(3),TD(n.shown(e))}}function cn(i,c){if(i&1&&(KD(0,`
        `),CD(1,ln,14,3)),i&2){let e=c.$implicit,n=RD(2);xC(),DD(n.shown(e).length?1:-1)}}function dn(i,c){if(i&1&&(KD(0,`
            `),Pu(1,`span`,20),KD(2),Mv(),KD(3,`
          `)),i&2){let e=RD();xC(2),Lv(e.code)}}function pn(i,c){if(i&1&&(KD(0,`
                `),Qu(1,`dt`,34),KD(2,`
                `),Pu(3,`dd`),KD(4),Mv(),KD(5,`
              `)),i&2){let e=RD(2);xC(4),Lv(e.device.name)}}function mn(i,c){if(i&1&&(KD(0,`
                `),Qu(1,`dt`,35),KD(2,`
                `),Pu(3,`dd`),KD(4),Mv(),KD(5,`
              `)),i&2){let e=RD(2);xC(4),Lv(e.device.model)}}function gn(i,c){if(i&1&&(KD(0,`
          `),Pu(1,`div`,24),KD(2,`
            `),Qu(3,`h3`,33),KD(4,`
            `),Pu(5,`dl`,26),KD(6,`
              `),CD(7,pn,6,1),Pu(8,`dt`),KD(9,`NwkId`),Mv(),KD(10,`
              `),Pu(11,`dd`,23),KD(12),Mv(),KD(13,`
              `),CD(14,mn,6,1),Mv(),KD(15,`
          `),Mv(),KD(16,`
        `)),i&2){let e=RD();xC(7),DD(e.device?.name?7:-1),xC(5),Lv(e.nwkid),xC(2),DD(e.device?.model?14:-1)}}function un(i,c){if(i&1&&(KD(0,`
          `),Pu(1,`div`,24),KD(2,`
            `),Qu(3,`h3`,36),KD(4,`
            `),Pu(5,`pre`,37),KD(6),Mv(),KD(7,`
          `),Mv(),KD(8,`
        `)),i&2){let e=RD(),n=RD(2);xC(6),Lv(n.contextText(e))}}function xn(i,c){if(i&1){let e=nz();KD(0,`
        `),Pu(1,`div`,21),KD(2,`
          `),CD(3,dn,4,1),Pu(4,`h2`),KD(5),Mv(),KD(6,`
          `),Pu(7,`p`,22),KD(8),iL(9,`date`),iL(10,`translate`),iL(11,`translate`),Pu(12,`span`,23),KD(13),Mv(),KD(14,`
          `),Mv(),KD(15,`
        `),Mv(),KD(16,`
        `),CD(17,gn,17,3),Pu(18,`div`,24),KD(19,`
          `),Qu(20,`h3`,25),KD(21,`
          `),Pu(22,`dl`,26),KD(23,`
            `),Qu(24,`dt`,27),KD(25,`
            `),Pu(26,`dd`),KD(27),Mv(),KD(28,`
            `),Qu(29,`dt`,28),KD(30,`
            `),Pu(31,`dd`),KD(32),iL(33,`translate`),Mv(),KD(34,`
            `),Qu(35,`dt`,29),KD(36,`
            `),Pu(37,`dd`),KD(38),Mv(),KD(39,`
            `),Qu(40,`dt`,30),KD(41,`
            `),Pu(42,`dd`),KD(43),Mv(),KD(44,`
          `),Mv(),KD(45,`
        `),Mv(),KD(46,`
        `),CD(47,un,9,1),Pu(48,`div`,31),KD(49,`
          `),Pu(50,`button`,32),tp(`click`,function(){Wk(e);let o=RD(2);return $k(o.copyIssue())}),KD(51),iL(52,`translate`),Mv(),KD(53,`
        `),Mv(),KD(54,`
      `)}if(i&2){let e=c,n=RD(2);xC(3),DD(e.code?3:-1),xC(2),Lv(e.message),xC(3),JD(`
            `,aL(9,14,e.time*1e3,`dd/MM/yyyy HH:mm:ss`),` · `,oL(10,17,`tools.errors.modulelabel`),`
            `,e.module,` · `,oL(11,19,`tools.errors.thread`),`
            `),xC(5),Lv(e.thread),xC(4),DD(e.nwkid?17:-1),xC(10),Lv(e.health||`—`),xC(5),Lv(oL(33,21,e.pairingOpen?`tools.errors.yes`:`tools.errors.no`)),xC(6),Lv(n.selectedSession?.plugin||`—`),xC(5),Lv(n.selectedSession?.firmware||`—`),xC(4),DD(e.context?47:-1),xC(4),Fv(`
            `,oL(52,23,`tools.errors.copy`),`
          `)}}function _n(i,c){i&1&&(KD(0,`
        `),Qu(1,`div`,38),KD(2,`
      `))}function fn(i,c){if(i&1&&(KD(0,`
  `),Pu(1,`div`,14),KD(2,`
    `),Pu(3,`nav`,15),iL(4,`translate`),KD(5,`
      `),ID(6,cn,2,1,null,null,K_),Mv(),KD(8,`

    `),Pu(9,`section`,16,1),KD(11,`
      `),CD(12,xn,55,25)(13,_n,3,0),Mv(),KD(14,`
  `),Mv(),KD(15,`
`)),i&2){let e,n=RD();xC(3),Yu(`aria-label`,oL(4,2,`tools.tabs.errors`)),xC(3),TD(n.sessions),xC(6),DD((e=n.selected)?12:13,e)}}function vn(i,c){if(i&1){let e=nz();KD(0,`
  `),Pu(1,`div`,39),KD(2,`
    `),Qu(3,`h4`,40),KD(4,`
    `),Pu(5,`button`,41),tp(`click`,function(){let o=Wk(e).$implicit;return $k(o.dismiss(`cross`))}),Mv(),KD(6,`
  `),Mv(),KD(7,`
  `),Qu(8,`div`,42),KD(9,`
  `),Pu(10,`div`,43),KD(11,`
    `),Pu(12,`button`,8),tp(`click`,function(){let o=Wk(e).$implicit;return $k(o.dismiss(`cancel`))}),KD(13),iL(14,`translate`),Mv(),KD(15,`
    `),Pu(16,`button`,44),tp(`click`,function(){let o=Wk(e).$implicit;return $k(o.close(`clear`))}),KD(17),iL(18,`translate`),Mv(),KD(19,`
  `),Mv(),KD(20,`
`)}i&2&&(xC(13),Fv(`
      `,oL(14,2,`tools.bind.cancel`),`
    `),xC(4),Fv(`
      `,oL(18,4,`tools.errors.clear.confirm`),`
    `))}var ut=(()=>{class i{apiService;clipboard;headerService;modalService;fileSaverService;toastr;translate;detailRef;clearModal;sessions=[];raw=null;loaded=!1;search=``;module=``;selected=null;selectedSession=null;constructor(e,n,o,l,m,x,C){this.apiService=e,this.clipboard=n,this.headerService=o,this.modalService=l,this.fileSaverService=m,this.toastr=x,this.translate=C}ngOnInit(){this.load()}get modules(){return[...new Set(this.sessions.flatMap(e=>e.errors.map(n=>n.module)))].filter(e=>e).sort()}get count(){return this.sessions.reduce((e,n)=>e+n.errors.length,0)}shown(e){let n=this.search.trim().toLowerCase();return e.errors.filter(o=>(!this.module||o.module===this.module)&&(!n||[o.message,o.module,o.nwkid,o.code,o.device?.name,o.device?.model].some(l=>l?.toLowerCase().includes(n))))}select(e,n){this.selected=n,this.selectedSession=e,setTimeout(()=>{let o=this.detailRef?.nativeElement;o&&o.getBoundingClientRect().top>window.innerHeight&&o.scrollIntoView({behavior:`smooth`,block:`start`})})}load(){this.apiService.getLogErrorHistory().subscribe(e=>{this.raw=e,this.sessions=this.parse(e),this.loaded=!0,this.headerService.setError(!1);let n=this.sessions.find(o=>o.errors.length);n&&!this.selected&&this.select(n,n.errors[0])})}download(){let e=new Blob([JSON.stringify(R(this.raw??{}),null,2)],{type:this.fileSaverService.genType(`z4d-errors.json`)});this.fileSaverService.save(e,`z4d-errors.json`)}copyIssue(){let e=this.selected;if(!e)return;let n=this.selectedSession,o=[`**Error**: ${e.message}`,``,`- Time: ${(/* @__PURE__ */ new Date(e.time*1e3)).toISOString()}`,`- Module: ${e.module} (thread ${e.thread})`,e.code?`- Error code: ${e.code}`:null,e.nwkid?`- Device: ${e.nwkid}${e.device?` \xB7 ${e.device.model} \xB7 ${e.device.manufacturer}`:``}`:null,`- Plugin: ${n?.plugin||`?`} \xB7 coordinator firmware ${n?.firmware||`?`}`,`- Plugin health: ${e.health} \xB7 pairing open: ${e.pairingOpen?`yes`:`no`}`,e.context?[``,"```json",JSON.stringify(R(e.context),null,2),"```"].join(`
`):null].filter(l=>l!==null);this.clipboard.copy(o.join(`
`))?this.toastr.success(this.translate.instant(`tools.errors.copied`)):this.toastr.error(this.translate.instant(`tools.copy.failed`))}confirmClear(){this.modalService.open(this.clearModal,{ariaLabelledBy:`clear-title`}).result.then(()=>this.apiService.clearLogErrorHistory().subscribe(()=>{this.toastr.success(this.translate.instant(`tools.errors.cleared`)),this.selected=null,this.load()}),()=>{})}contextText(e){return typeof e.context==`string`?e.context:JSON.stringify(e.context,null,2)}parse(e){if(!e||typeof e!=`object`)return[];let n=o=>Object.keys(o).filter(l=>/^\d+$/.test(l)).map(l=>o[l]).filter(l=>l&&typeof l==`object`);return n(e).map(o=>({start:o.StartTime??null,plugin:o.PluginVersion??``,firmware:[o.FirmwareMajorVersion,o.FirmwareVersion].filter(l=>l).join(` `),errors:n(o).filter(l=>`message`in l).map(l=>this.entry(l)).sort((l,m)=>m.time-l.time)})).filter(o=>o.errors.length).sort((o,l)=>(l.start??l.errors[0].time)-(o.start??o.errors[0].time))}entry(e){let n=e.context??null,o=n&&typeof n==`object`?n[`Error code`]??null:null,l=e.DeviceInfos,m=e.Time??0;return{time:m,module:e.Module??``,thread:e.Thread??``,nwkid:e.nwkid??``,message:String(e.message??``),health:e.PluginHealth??``,pairingOpen:gt(e.PermitToJoin,m),code:o,context:n,device:l?{name:l.ZDeviceName??``,model:l.Model??``,manufacturer:l.Manufacturer??l.MacCapa??``}:null}}static ɵfac=function(n){return new(n||i)(He(Yee),He(v),He(R$1),He(K0),He(I),He(ax),He(eo))};static ɵcmp=$u({type:i,selectors:[[`app-error`]],viewQuery:function(n,o){if(n&1&&ND(Kt,5)(Yt,5),n&2){let l;Ov(l=_v())&&(o.detailRef=l.first),Ov(l=_v())&&(o.clearModal=l.first)}},standalone:!1,decls:39,vars:26,consts:[[`clearModal`,``],[`detail`,``],[`active`,`error`],[1,`toolbar`],[`type`,`search`,1,`form-control`,`search`,3,`ngModelChange`,`ngModel`,`placeholder`],[1,`form-select`,`module`,3,`ngModelChange`,`ngModel`],[`value`,``],[1,`actions`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`,`disabled`],[`type`,`button`,1,`btn`,`btn-outline-danger`,3,`click`,`disabled`],[3,`value`],[1,`card`],[`translate`,`tools.errors.none`,1,`card-body`,`hint`],[1,`errors-layout`],[1,`card`,`list`],[1,`card`,`detail`],[1,`session`],[`type`,`button`,1,`entry`,3,`click`],[1,`meta`],[1,`code`],[1,`detail-head`],[1,`hint`,`m-0`],[1,`font-monospace`],[1,`detail-section`],[`translate`,`tools.errors.plugin`],[1,`facts`],[`translate`,`tools.errors.health`],[`translate`,`tools.errors.pairing`],[`translate`,`tools.errors.version`],[`translate`,`tools.errors.firmware`],[1,`detail-actions`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`],[`translate`,`tools.errors.device`],[`translate`,`tools.errors.name`],[`translate`,`admin.provisioning.field.model`],[`translate`,`tools.errors.context`],[1,`context`],[`translate`,`tools.errors.pick`,1,`card-body`,`hint`],[1,`modal-header`],[`id`,`clear-title`,`translate`,`tools.errors.clear.title`,1,`modal-title`],[`type`,`button`,`aria-label`,`Close`,1,`btn-close`,3,`click`],[`translate`,`tools.errors.clear.text`,1,`modal-body`],[1,`modal-footer`],[`type`,`button`,1,`btn`,`btn-danger`,3,`click`]],template:function(n,o){if(n&1){let l=nz();Qu(0,`app-tools-tabs`,2),KD(1,`

`),Pu(2,`div`,3),KD(3,`
  `),Pu(4,`input`,4),iL(5,`translate`),iL(6,`translate`),xO(),iI(`ngModelChange`,function(x){return Wk(l),Fz(o.search,x)||(o.search=x),$k(x)}),Mv(),KD(7,`
  `),Pu(8,`select`,5),iL(9,`translate`),xO(),iI(`ngModelChange`,function(x){return Wk(l),Fz(o.module,x)||(o.module=x),$k(x)}),KD(10,`
    `),Pu(11,`option`,6),KD(12),iL(13,`translate`),Mv(),KD(14,`
    `),ID(15,en,4,2,null,null,X_),Mv(),KD(17,`
  `),Pu(18,`div`,7),KD(19,`
    `),Pu(20,`button`,8),tp(`click`,function(){return o.load()}),KD(21),iL(22,`translate`),Mv(),KD(23,`
    `),Pu(24,`button`,9),tp(`click`,function(){return o.download()}),KD(25),iL(26,`translate`),Mv(),KD(27,`
    `),Pu(28,`button`,10),tp(`click`,function(){return o.confirmClear()}),KD(29),iL(30,`translate`),Mv(),KD(31,`
  `),Mv(),KD(32,`
`),Mv(),KD(33,`

`),CD(34,tn,6,0)(35,fn,16,4),kD(36,vn,21,6,`ng-template`,null,0,sL),KD(38,`
`)}n&2&&(xC(4),nI(`ngModel`,o.search),xv(`placeholder`,oL(5,12,`tools.errors.search`)),Yu(`aria-label`,oL(6,14,`tools.errors.search`)),PO(),xC(4),nI(`ngModel`,o.module),Yu(`aria-label`,oL(9,16,`tools.errors.module`)),PO(),xC(4),Lv(oL(13,18,`tools.errors.allmodules`)),xC(3),TD(o.modules),xC(6),Fv(`
      `,oL(22,20,`tools.data.refresh`),`
    `),xC(3),xv(`disabled`,!o.count),xC(),Fv(`
      `,oL(26,22,`tools.errors.download`),`
    `),xC(3),xv(`disabled`,!o.count),xC(),Fv(`
      `,oL(30,24,`tools.errors.clear`),`
    `),xC(5),DD(o.loaded&&!o.count?34:35))},dependencies:[Wp,qp,yp,Hr,qo,yo,VJ,U,I1,qJ],styles:[`.toolbar[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.625rem;align-items:center;margin-bottom:1rem}.search[_ngcontent-%COMP%]{flex:1 1 16rem;max-width:26rem}.module[_ngcontent-%COMP%]{width:auto;min-width:11rem}.actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;margin-left:auto}.hint[_ngcontent-%COMP%]{font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.errors-layout[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1.25rem;align-items:flex-start}.list[_ngcontent-%COMP%]{flex:1 1 22rem;max-height:75vh;overflow-y:auto}@media(width>=992px){.list[_ngcontent-%COMP%]{max-width:30rem}}.session[_ngcontent-%COMP%]{position:sticky;top:0;display:flex;gap:.5rem;justify-content:space-between;padding:.5rem .875rem;font-size:.75rem;color:var(--%NS%bs-secondary-color);background-color:var(--%NS%bs-tertiary-bg);border-bottom:1px solid var(--%NS%bs-border-color)}.session[_ngcontent-%COMP%]   b[_ngcontent-%COMP%]{color:var(--%NS%bs-body-color)}.entry[_ngcontent-%COMP%]{display:block;width:100%;padding:.625rem .875rem;color:var(--%NS%bs-body-color);text-align:left;background:var(--%NS%bs-body-bg);border:0;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.entry[_ngcontent-%COMP%]   b[_ngcontent-%COMP%]{display:block;margin:.125rem 0;font-size:.8125rem;font-weight:600}.entry[_ngcontent-%COMP%]:hover{background-color:var(--%NS%bs-tertiary-bg)}.entry.active[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle)}.entry.active[_ngcontent-%COMP%]   b[_ngcontent-%COMP%]{color:var(--%NS%bs-primary-text-emphasis)}.meta[_ngcontent-%COMP%]{display:flex;gap:.5rem;justify-content:space-between;font-size:.75rem;color:var(--%NS%bs-secondary-color)}.code[_ngcontent-%COMP%]{display:inline-block;padding:0 .375rem;font-family:var(--%NS%bs-font-monospace);font-size:.75rem;color:var(--%NS%bs-danger-text-emphasis);background-color:var(--%NS%bs-danger-bg-subtle);border-radius:var(--%NS%bs-border-radius-sm)}.detail[_ngcontent-%COMP%]{flex:999 1 28rem;min-width:0}.detail-head[_ngcontent-%COMP%]{padding:1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.detail-head[_ngcontent-%COMP%]   h2[_ngcontent-%COMP%]{margin:.375rem 0 .25rem;font-size:1.125rem;font-weight:600;overflow-wrap:anywhere}.detail-section[_ngcontent-%COMP%]{padding:.875rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.detail-section[_ngcontent-%COMP%]   h3[_ngcontent-%COMP%]{margin-bottom:.5rem;font-size:.75rem;font-weight:600;color:var(--%NS%bs-secondary-color);text-transform:uppercase;letter-spacing:.04em}.facts[_ngcontent-%COMP%]{display:grid;grid-template-columns:max-content auto;gap:.25rem 1.25rem;margin:0;font-size:.875rem}.facts[_ngcontent-%COMP%]   dt[_ngcontent-%COMP%]{font-weight:400;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]   dd[_ngcontent-%COMP%]{margin:0;overflow-wrap:anywhere}.context[_ngcontent-%COMP%]{max-height:16rem;margin:0;padding:.625rem .75rem;overflow:auto;font-size:.78rem;white-space:pre-wrap;background-color:var(--%NS%bs-tertiary-bg);border:1px solid var(--%NS%bs-border-color-translucent);border-radius:var(--%NS%bs-border-radius)}.detail-actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;padding:.875rem 1rem}`],changeDetection:1})}return i})();var bn=[`TimeStamps`,`TimeStamp`,`Stamp`,`Time`,`StartTime`,`LastSeen`,`BatteryUpdateTime`,`TargetTime`,`BatteryPercentage_TimeStamp`,`BatteryVoltage_TimeStamp`,`PairingTime`];function xt(i,c){return bn.includes(i)&&c>0?new I1(`en-US`).transform(Number((c*1e3).toFixed(0)),`dd/MM/yyyy HH:mm:ss`):c}var hn=[`viewer`];var Cn=[`layout`];var Te=(i,c)=>c.key;function wn(i,c){if(i&1){let e=nz();KD(0,`
            `),Pu(1,`label`,15),KD(2,`
              `),Pu(3,`input`,16),tp(`change`,function(){let o=Wk(e).$implicit,l=RD();return $k(l.toggleBundle(o.key))}),Mv(),KD(4,`
              `),Pu(5,`span`,17),KD(6),iL(7,`translate`),Mv(),KD(8,`
            `),Mv(),KD(9,`
          `)}if(i&2){let e=c.$implicit,n=RD();xC(3),xv(`checked`,n.bundleSelected.has(e.key)),xC(3),Lv(oL(7,2,`tools.data.`+e.key))}}function yn(i,c){i&1&&(KD(0,`
              `),Qu(1,`span`,18),KD(2,`
            `))}function Sn(i,c){if(i&1){let e=nz();KD(0,`
                  `),Pu(1,`div`,22),KD(2,`
                    `),Pu(3,`div`,23),KD(4,`
                      `),Pu(5,`b`),KD(6),iL(7,`translate`),Mv(),KD(8,`
                      `),Pu(9,`span`,24),KD(10),iL(11,`translate`),Mv(),KD(12,`
                    `),Mv(),KD(13,`
                    `),Pu(14,`div`,25),KD(15,`
                      `),Pu(16,`button`,26),tp(`click`,function(){let o=Wk(e).$implicit,l=RD(2);return $k(l.view(o))}),KD(17),iL(18,`translate`),Mv(),KD(19,`
                      `),Pu(20,`button`,26),tp(`click`,function(){let o=Wk(e).$implicit,l=RD(2);return $k(l.download(o))}),KD(21),iL(22,`translate`),Mv(),KD(23,`
                    `),Mv(),KD(24,`
                  `),Mv(),KD(25,`
                `)}if(i&2){let e=c.$implicit,n=RD(2);xC(),HD(`active`,n.viewed?.key===e.key),xC(5),Lv(oL(7,6,`tools.data.`+e.key)),xC(4),Lv(oL(11,8,`tools.data.`+e.key+`.hint`)),xC(7),Fv(`
                        `,oL(18,10,`tools.data.view`),`
                      `),xC(4),Fv(`
                        `,oL(22,12,`tools.data.download`),`
                      `)}}function Mn(i,c){if(i&1){let e=nz();KD(0,`
                  `),Pu(1,`div`,22),KD(2,`
                    `),Pu(3,`div`,23),KD(4,`
                      `),Qu(5,`b`,27),KD(6,`
                      `),Pu(7,`span`,24),KD(8),Mv(),KD(9,`
                    `),Mv(),KD(10,`
                    `),Pu(11,`div`,25),KD(12,`
                      `),Pu(13,`button`,26),tp(`click`,function(){Wk(e);let o=RD(2);return $k(o.downloadLog())}),KD(14),iL(15,`translate`),Mv(),KD(16,`
                    `),Mv(),KD(17,`
                  `),Mv(),KD(18,`
                `)}if(i&2){let e=RD(2);xC(8),Lv(e.logFile.Filename),xC(6),Fv(`
                        `,oL(15,2,`tools.data.download`),`
                      `)}}function Pn(i,c){if(i&1&&(KD(0,`
            `),Pu(1,`div`,19),KD(2,`
              `),Pu(3,`p`,20),KD(4),iL(5,`translate`),Mv(),KD(6,`
              `),Pu(7,`div`,21),KD(8,`
                `),ID(9,Sn,26,14,null,null,Te),CD(11,Mn,19,4),Mv(),KD(12,`
            `),Mv(),KD(13,`
          `)),i&2){let e=c.$implicit,n=RD();xC(),BD(`flex-basis`,n.groupBasis(e),`rem`),xC(3),Lv(oL(5,4,`tools.data.group.`+e.key)),xC(5),TD(e.sources),xC(2),DD(e.key===`plugin`&&n.logFile?11:-1)}}function En(i,c){if(i&1&&(KD(0),iL(1,`date`)),i&2){let e=RD(2);Fv(`
              \xB7 `,aL(1,1,e.readAt,`HH:mm:ss`),`
            `)}}function Tn(i,c){i&1&&(KD(0,`
          `),Qu(1,`span`,37),KD(2,`
        `))}function On(i,c){if(i&1&&(KD(0,`
          `),Qu(1,`ngx-json-viewer`,38),KD(2,`
        `)),i&2){let e=RD(2);xC(),xv(`json`,e.json)(`expanded`,!1)}}function kn(i,c){if(i&1){let e=nz();KD(0,`
    `),Pu(1,`div`,28),iL(2,`translate`),iL(3,`translate`),tp(`pointerdown`,function(o){Wk(e);let l=RD();return $k(l.startResize(o))})(`pointermove`,function(o){Wk(e);let l=RD();return $k(l.resize(o))})(`pointerup`,function(o){Wk(e);let l=RD();return $k(l.endResize(o))})(`pointercancel`,function(o){Wk(e);let l=RD();return $k(l.endResize(o))})(`dblclick`,function(){Wk(e);let o=RD();return $k(o.resetWidth())})(`keydown`,function(o){Wk(e);let l=RD();return $k(l.resizeByKey(o))}),Mv(),KD(4,`
    `),Pu(5,`aside`,29,1),iL(7,`translate`),KD(8,`
      `),Pu(9,`div`,30),KD(10,`
        `),Pu(11,`div`),KD(12,`
          `),Pu(13,`h2`,31),KD(14),iL(15,`translate`),Mv(),KD(16,`
          `),Pu(17,`span`,32),KD(18),CD(19,En,2,4),Mv(),KD(20,`
        `),Mv(),KD(21,`
        `),Pu(22,`button`,33),iL(23,`translate`),tp(`click`,function(){Wk(e);let o=RD();return $k(o.close())}),Mv(),KD(24,`
      `),Mv(),KD(25,`
      `),Pu(26,`div`,34),KD(27,`
        `),Pu(28,`button`,35),tp(`click`,function(){Wk(e);let o=RD();return $k(o.copy())}),KD(29),iL(30,`translate`),Mv(),KD(31,`
        `),Pu(32,`button`,26),tp(`click`,function(){Wk(e);let o=RD();return $k(o.download(o.viewed))}),KD(33),iL(34,`translate`),Mv(),KD(35,`
        `),Pu(36,`button`,35),tp(`click`,function(){Wk(e);let o=RD();return $k(o.refresh())}),KD(37),iL(38,`translate`),Mv(),KD(39,`
      `),Mv(),KD(40,`
      `),Pu(41,`div`,36),KD(42,`
        `),CD(43,Tn,3,0)(44,On,3,2),Mv(),KD(45,`
    `),Mv(),KD(46,`
  `)}if(i&2){let e=RD();xC(),xv(`title`,oL(2,16,`tools.data.resize`)),Yu(`aria-label`,oL(3,18,`tools.data.resize`))(`aria-valuenow`,e.viewerWidth),xC(4),BD(`--%NS%viewer-width`,e.viewerWidth?e.viewerWidth+`px`:null),Yu(`aria-label`,oL(7,20,`tools.data.`+e.viewed.key)),xC(9),Lv(oL(15,22,`tools.data.`+e.viewed.key)),xC(4),Fv(`
            GET `,e.viewed.route,`
            `),xC(),DD(e.readAt&&!e.loading?19:-1),xC(3),Yu(`aria-label`,oL(23,24,`tools.data.close`)),xC(6),xv(`disabled`,e.loading),xC(),Fv(`
          `,oL(30,26,`tools.data.copy`),`
        `),xC(4),Fv(`
          `,oL(34,28,`tools.data.download`),`
        `),xC(3),xv(`disabled`,e.loading),xC(),Fv(`
          `,oL(38,30,`tools.data.refresh`),`
        `),xC(6),DD(e.loading?43:44)}}var _t=(()=>{class i{apiService;clipboard;headerService;fileSaverService;toastr;translate;viewerRef;layoutRef;logFile=null;groups=[];bundle=[];bundleSelected=/* @__PURE__ */ new Set([`infos`,`plugin-health`,`plugin-stat`,`coordinator`,`settings`,`errors`]);bundling=!1;viewed=null;json=null;readAt=null;loading=!1;viewerWidth=In();dragFrom=null;sources;constructor(e,n,o,l,m,x){this.apiService=e,this.clipboard=n,this.headerService=o,this.fileSaverService=l,this.toastr=m,this.translate=x}ngOnInit(){let e=this.apiService,n=(m,x,C)=>({key:m,route:x,load:C}),o=[n(`infos`,`/plugin`,()=>e.getPlugin()),n(`plugin-health`,`/plugin-health`,()=>e.getPluginhealth()),n(`plugin-stat`,`/plugin-stat`,()=>e.getPluginStats()),n(`settings`,`/setting`,()=>e.getSettings()),n(`domoticz-env`,`/domoticz-env`,()=>e.getDomoticzEnv()),n(`zdevice-raw`,`/zdevice-raw`,()=>e.getRawZDevices()),n(`zdevice-name`,`/zdevice-name`,()=>e.getZDeviceName()),n(`ieee2nwk-raw`,`/ieee2nwk-raw`,()=>e.getIeee2nwkRaw()),n(`zgp-device-raw`,`/zgp-device-raw`,()=>e.getRawZgpDevices()),n(`battery-state`,`/battery-state`,()=>e.getBatteryState()),n(`non-optimized`,`/non-optmize-device-configuration`,()=>this.nonOptimized()),n(`zgroups`,`/zgroup`,()=>e.getZGroups()),n(`zgroup-list-available-device`,`/zgroup-list-available-device`,()=>e.getZGroupDevicesAvalaible()),n(`coordinator`,`/coordinator`,()=>e.getCoordinator()),n(`ota-firmware-available`,`/ota-firmware-available`,()=>e.getOtaFirmwareAvailable()),n(`zlinky`,`/zlinky`,()=>e.getZlinky()),n(`gamma-troniques-ticmeter`,`/gamma-troniques-ticmeter`,()=>e.getGammaTroniqueTicmeter()),n(`chameleon-ticmeter`,`/chameleon-ticmeter`,()=>e.getChameleonTicmeter()),n(`help`,`/help`,()=>e.getHelp()),n(`errors`,`/log-error-history`,()=>e.getLogErrorHistory())];this.sources=Object.fromEntries(o.map(m=>[m.key,m]));let l=(...m)=>m.map(x=>this.sources[x]);this.groups=[{key:`plugin`,sources:l(`infos`,`plugin-health`,`plugin-stat`,`settings`,`domoticz-env`)},{key:`devices`,sources:l(`zdevice-raw`,`zdevice-name`,`zgp-device-raw`,`ieee2nwk-raw`,`battery-state`,`non-optimized`)},{key:`groups`,sources:l(`zgroups`,`zgroup-list-available-device`)},{key:`coordinator`,sources:l(`coordinator`,`ota-firmware-available`)},{key:`manufacturer`,sources:l(`zlinky`,`gamma-troniques-ticmeter`,`chameleon-ticmeter`)},{key:`reference`,sources:l(`help`)}],this.bundle=l(`infos`,`plugin-health`,`plugin-stat`,`coordinator`,`settings`,`errors`,`zdevice-raw`,`zdevice-name`,`zgp-device-raw`,`zgroups`,`battery-state`),this.apiService.getLog().subscribe(m=>this.logFile=m?.URL?m:null),this.apiService.getPlugin().subscribe(m=>{r(m)||this.groups.forEach(x=>x.sources=x.sources.filter(C=>C.key!==`zgp-device-raw`))})}view(e){this.viewed=e,this.json=null,this.loading=!0,setTimeout(()=>{let n=this.viewerRef?.nativeElement;n&&n.getBoundingClientRect().top>window.innerHeight&&n.scrollIntoView({behavior:`smooth`,block:`start`})}),e.load().pipe(jr(()=>this.loading=!1)).subscribe(n=>{this.json=JSON.parse(JSON.stringify(n??null),xt),this.readAt=/* @__PURE__ */ new Date})}refresh(){this.viewed&&this.view(this.viewed)}close(){this.viewed=null,this.json=null}download(e){e.load().subscribe(n=>this.save(`z4d-${e.key}.json`,R(n)))}copy(){this.clipboard.copy(JSON.stringify(R(this.json),null,2))?this.toastr.success(this.translate.instant(`tools.data.copied`)):this.toastr.error(this.translate.instant(`tools.copy.failed`))}toggleBundle(e){this.bundleSelected.has(e)?this.bundleSelected.delete(e):this.bundleSelected.add(e)}downloadBundle(){let e=this.bundle.filter(n=>this.bundleSelected.has(n.key));e.length&&(this.bundling=!0,Ls(e.map(n=>n.load().pipe(Y(()=>ge$1({error:`not available`}))))).pipe(jr(()=>this.bundling=!1)).subscribe(n=>{let o={exported:(/* @__PURE__ */ new Date()).toISOString(),sources:{}};e.forEach((l,m)=>o.sources[l.route]=R(n[m])),this.bundleSelected.has(`errors`)&&this.headerService.setError(!1),this.save(`z4d-support-${this.stamp()}.json`,o)}))}groupBasis(e){return Math.min(e.sources.length,3)*15}startResize(e){let n=this.viewerRef?.nativeElement;!n||e.button!==0||(e.target.setPointerCapture(e.pointerId),this.dragFrom={x:e.clientX,width:n.getBoundingClientRect().width},e.preventDefault())}resize(e){this.dragFrom&&this.setWidth(this.dragFrom.width-(e.clientX-this.dragFrom.x))}endResize(e){this.dragFrom&&(e.target.releasePointerCapture?.(e.pointerId),this.dragFrom=null,Ee(this.viewerWidth))}resizeByKey(e){let n=e.key===`ArrowLeft`?32:e.key===`ArrowRight`?-32:0,o=this.viewerRef?.nativeElement;n&&o&&(e.preventDefault(),this.setWidth(o.getBoundingClientRect().width+n),Ee(this.viewerWidth))}resetWidth(){this.viewerWidth=null,Ee(null)}setWidth(e){let n=this.layoutRef?.nativeElement.getBoundingClientRect().width??window.innerWidth;this.viewerWidth=Math.round(Math.max(Nn,Math.min(e,n-jn)))}downloadLog(){let e=this.logFile;e&&this.apiService.downloadLog(e.URL).subscribe(n=>this.fileSaverService.save(n.body,e.Filename))}nonOptimized(){return this.apiService.getZDeviceName().pipe($(e=>(e??[]).filter(n=>!n.CertifiedDevice)),Tt$1(e=>e.length?Ls(e.map(n=>this.apiService.getNonOptimizedDevice(n._NwkId))):ge$1([])))}save(e,n){let o=new Blob([JSON.stringify(n,null,2)],{type:this.fileSaverService.genType(e)});this.fileSaverService.save(o,e)}stamp(){let e=/* @__PURE__ */ new Date,n=o=>String(o).padStart(2,`0`);return`${e.getFullYear()}${n(e.getMonth()+1)}${n(e.getDate())}-${n(e.getHours())}${n(e.getMinutes())}`}static ɵfac=function(n){return new(n||i)(He(Yee),He(v),He(R$1),He(I),He(ax),He(eo))};static ɵcmp=$u({type:i,selectors:[[`app-tools`]],viewQuery:function(n,o){if(n&1&&ND(hn,5)(Cn,5),n&2){let l;Ov(l=_v())&&(o.viewerRef=l.first),Ov(l=_v())&&(o.layoutRef=l.first)}},standalone:!1,decls:49,vars:6,consts:[[`layout`,``],[`viewer`,``],[`active`,`link`],[1,`data-layout`],[1,`data-main`],[1,`card`],[1,`card-body`],[`translate`,`tools.data.bundle.title`,1,`card-title`],[`translate`,`tools.data.bundle.subtitle`,1,`hint`],[1,`bundle`],[1,`bundle-foot`],[`translate`,`tools.data.bundle.redacted`,1,`hint`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`,`disabled`],[`translate`,`tools.data.views.title`,1,`card-title`],[1,`groups`],[1,`form-check`],[`type`,`checkbox`,1,`form-check-input`,3,`change`,`checked`],[1,`form-check-label`],[`aria-hidden`,`true`,1,`spinner-border`,`spinner-border-sm`,`me-1`],[1,`group`],[1,`section-title`],[1,`sources`],[1,`source`],[1,`source-text`],[1,`hint`],[1,`source-actions`],[`type`,`button`,1,`btn`,`btn-sm`,`btn-outline-secondary`,3,`click`],[`translate`,`tools.data.log`],[`role`,`separator`,`tabindex`,`0`,`aria-orientation`,`vertical`,1,`splitter`,3,`pointerdown`,`pointermove`,`pointerup`,`pointercancel`,`dblclick`,`keydown`,`title`],[1,`card`,`viewer`],[1,`viewer-head`],[1,`card-title`],[1,`hint`,`font-monospace`],[`type`,`button`,1,`btn-close`,3,`click`],[1,`viewer-actions`],[`type`,`button`,1,`btn`,`btn-sm`,`btn-outline-secondary`,3,`click`,`disabled`],[1,`viewer-body`],[`role`,`status`,1,`spinner-border`,`spinner-border-sm`,`text-primary`],[3,`json`,`expanded`]],template:function(n,o){n&1&&(Qu(0,`app-tools-tabs`,2),KD(1,`

`),Pu(2,`div`,3,0),KD(4,`
  `),Pu(5,`div`,4),KD(6,`
    `),Pu(7,`section`,5),KD(8,`
      `),Pu(9,`div`,6),KD(10,`
        `),Qu(11,`h2`,7),KD(12,`
        `),Qu(13,`p`,8),KD(14,`
        `),Pu(15,`div`,9),KD(16,`
          `),ID(17,wn,10,4,null,null,Te),Mv(),KD(19,`
        `),Pu(20,`div`,10),KD(21,`
          `),Qu(22,`span`,11),KD(23,`
          `),Pu(24,`button`,12),tp(`click`,function(){return o.downloadBundle()}),KD(25,`
            `),CD(26,yn,3,0),KD(27),iL(28,`translate`),Mv(),KD(29,`
        `),Mv(),KD(30,`
      `),Mv(),KD(31,`
    `),Mv(),KD(32,`

    `),Pu(33,`section`,5),KD(34,`
      `),Pu(35,`div`,6),KD(36,`
        `),Qu(37,`h2`,13),KD(38,`
        `),Pu(39,`div`,14),KD(40,`
          `),ID(41,Pn,14,6,null,null,Te),Mv(),KD(43,`
      `),Mv(),KD(44,`
    `),Mv(),KD(45,`
  `),Mv(),KD(46,`

  `),CD(47,kn,47,32),Mv(),KD(48,`
`)),n&2&&(xC(17),TD(o.bundle),xC(7),xv(`disabled`,!o.bundleSelected.size||o.bundling),xC(2),DD(o.bundling?26:-1),xC(),Fv(`
            `,oL(28,4,`tools.data.bundle.download`),`
          `),xC(14),TD(o.groups),xC(6),DD(o.viewed?47:-1))},dependencies:[VJ,at,U,I1,qJ],styles:[`.data-layout[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1.25rem;align-items:flex-start}.data-main[_ngcontent-%COMP%]{display:flex;flex:999 1 32rem;flex-direction:column;gap:1.25rem;min-width:0}.card-title[_ngcontent-%COMP%]{margin-bottom:.25rem;font-size:1rem;font-weight:600}.hint[_ngcontent-%COMP%]{display:block;font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.bundle[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.25rem 1rem;margin:.75rem 0;font-size:.875rem}.bundle[_ngcontent-%COMP%]   .form-check[_ngcontent-%COMP%]{flex:0 1 13rem}.bundle-foot[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem;align-items:center;justify-content:space-between}.bundle-foot[_ngcontent-%COMP%]   .hint[_ngcontent-%COMP%]{flex:1 1 16rem}.groups[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:0 1.25rem}.group[_ngcontent-%COMP%]{flex-grow:1;flex-shrink:1;min-width:0}.section-title[_ngcontent-%COMP%]{margin:1rem 0 .5rem;font-size:.75rem;font-weight:600;color:var(--%NS%bs-secondary-color);text-transform:uppercase;letter-spacing:.04em}.sources[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.625rem}.source[_ngcontent-%COMP%]{display:flex;flex:1 1 18rem;gap:.75rem;align-items:center;min-width:0;padding:.625rem .75rem;font-size:.875rem;border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}.source.active[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle);border-color:var(--%NS%bs-primary)}.source[_ngcontent-%COMP%]   .hint[_ngcontent-%COMP%]{font-size:.75rem}.source-text[_ngcontent-%COMP%]{flex:1 1 auto;min-width:0}.source-actions[_ngcontent-%COMP%]{flex:none}.source-actions[_ngcontent-%COMP%], .viewer-actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.375rem}.viewer[_ngcontent-%COMP%]{flex:1 1 22rem;min-width:0}.splitter[_ngcontent-%COMP%]{display:none}@media(width>=992px){.data-layout[_ngcontent-%COMP%]{flex-wrap:nowrap;gap:0}.data-main[_ngcontent-%COMP%]{flex:1 1 0}.splitter[_ngcontent-%COMP%]{display:block;flex:none;align-self:stretch;width:1.25rem;cursor:col-resize;touch-action:none;background:linear-gradient(var(--%NS%bs-border-color),var(--%NS%bs-border-color)) center/2px 100% no-repeat;border-radius:var(--%NS%bs-border-radius);opacity:.6}.splitter[_ngcontent-%COMP%]:hover, .splitter[_ngcontent-%COMP%]:focus-visible{background-image:linear-gradient(var(--%NS%bs-primary),var(--%NS%bs-primary));outline:none;opacity:1}.viewer[_ngcontent-%COMP%]{position:sticky;top:1rem;flex:0 0 var(--%NS%viewer-width, 40%)}}.viewer-head[_ngcontent-%COMP%]{display:flex;gap:.75rem;align-items:flex-start;justify-content:space-between;padding:1rem 1rem .5rem}.viewer-actions[_ngcontent-%COMP%]{padding:0 1rem .75rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.viewer-body[_ngcontent-%COMP%]{max-height:70vh;padding:.75rem 1rem;overflow:auto;font-size:.8125rem}ngx-json-viewer[_ngcontent-%COMP%]{--%NS%ngx-json-key: var(--%NS%z4d-code-key);--%NS%ngx-json-string: var(--%NS%z4d-code-string);--%NS%ngx-json-date: var(--%NS%z4d-code-string);--%NS%ngx-json-number: var(--%NS%z4d-code-number);--%NS%ngx-json-boolean: var(--%NS%z4d-code-boolean);--%NS%ngx-json-null: var(--%NS%z4d-code-muted);--%NS%ngx-json-null-bg: transparent;--%NS%ngx-json-undefined: var(--%NS%z4d-code-muted);--%NS%ngx-json-undefined-key: var(--%NS%z4d-code-muted);--%NS%ngx-json-value: var(--%NS%bs-body-color);--%NS%ngx-json-object: var(--%NS%z4d-code-muted);--%NS%ngx-json-array: var(--%NS%z4d-code-muted);--%NS%ngx-json-function: var(--%NS%z4d-code-muted);--%NS%ngx-json-separator: var(--%NS%z4d-code-muted);--%NS%ngx-json-toggler: var(--%NS%z4d-code-muted)}`],changeDetection:1})}return i})();var Nn=280;var jn=320;var Oe=`z4d.tools.viewerWidth`;function In(){try{let i=parseInt(localStorage.getItem(Oe)??``,10);return i>0?i:null}catch(i){return null}}function Ee(i){try{i?localStorage.setItem(Oe,String(i)):localStorage.removeItem(Oe)}catch(c){}}var Dn=[{path:`debug`,component:pt,data:{title:`debug`}},{path:`link`,component:_t,data:{title:`tools`}},{path:`error`,component:ut,data:{title:`error`}},{path:``,redirectTo:`link`,pathMatch:`full`},{path:`command`,redirectTo:`/admin/command`,pathMatch:`full`},{path:`binding`,redirectTo:`/admin/binding`,pathMatch:`full`},{path:`configure`,redirectTo:`/admin/binding`,pathMatch:`full`}];var ft=(()=>{class i{static ɵfac=function(n){return new(n||i)};static ɵmod=hi({type:i});static ɵinj=Gn({imports:[fy.forChild(Dn),fy]})}return i})();var Zi=(()=>{class i{static ɵfac=function(n){return new(n||i)};static ɵmod=hi({type:i});static ɵinj=Gn({imports:[wR,ft,st]})}return i})();export{Zi as ToolsModule};