import{t as i}from"./chunk-DQbvI_vU.js";import{$r as vr,A as Nn,An as RD,Bn as Uz,Br as qJ,C as K0,Cn as Ov,Dr as kD,Dt as $z,Et as $u,F as Yt$1,Fn as TD,G as m2,Gn as Wk,Hn as VJ,Ir as nz,J as pD,Kr as rz,Kt as Fv,L as bD,Lt as CD,M as W8,Mt as BR,Nn as Sz,Nr as nI,O as Nc,P as X2,Pr as nn$1,Q as sy,Qn as YD,Qt as Gn,Rr as oL,Sr as iL,T as Lg,Tn as Pu,Tt as $k,Vt as DD,W as is,Wn as Wi,Y as qo,Yr as sz,Z as ry,Zn as Y,Zr as tp,_ as sn,_r as ge,an as ID,cn as KD,cr as aL,d as o,di as w,dn as Kr,en as HD,et as wR,f as r,fi as x,g as nn,gr as fy,h as Hi,hn as Lv,ii as xv,in as I1,ir as Zz,it as yp,jt as BD,kn as Qu,l as i$1,lr as ax,m as u,mr as eo,ni as xC,nt as yD$1,oi as yD,q as oy,qr as sL,qt as Fz,r as c,ri as xO,rn as Hz,rr as Yu,rt as yo,sr as _v,t as p,tn as He,tr as Yee,tt as wf,u as l,vn as Mv,vr as hi$1,w as K8,wn as PO,wr as jm,wt as $,xr as iI,yn as ND,zr as oz}from"./main-V3YG76CN.js";var St={True:`true`,False:`false`,None:`null`};var Et={n:`
`,t:`	`,r:`\r`};function kt(i){let c=``,e=0;for(;e<i.length;){let n=i[e];if(n===`'`||n===`"`){let a=``,s=e+1;for(;s<i.length&&i[s]!==n;)i[s]===`\\`&&s+1<i.length?(a+=Et[i[s+1]]??i[s+1],s+=2):a+=i[s++];c+=JSON.stringify(a),e=s+1}else if(/[A-Za-z_]/.test(n)){let a=e;for(;a<i.length&&/\w/.test(i[a]);)a++;let s=i.slice(e,a);c+=St[s]??s,e=a}else n===`,`&&/^\s*[}\]]/.test(i.slice(e+1))||(c+=n),e++}return c}function J(i){let c=String(i??``).trim();if(c===``)return{values:{}};for(let e of[c,kt(c)])try{let n=JSON.parse(e);if(n&&typeof n==`object`&&!Array.isArray(n))return{values:n}}catch(n){}return{error:c}}function ve(i){let c=i.trim();return c!==``&&!isNaN(Number(c))?Number(c):c===`true`||c===`false`?c===`true`:c.startsWith(`{`)||c.startsWith(`[`)?JSON.parse(c):i}function _t(i){return i!==null&&typeof i==`object`?JSON.stringify(i):String(i??``)}var vt=i=>({key:i});var Pt=i=>({count:i});var Nt=(i,c)=>c.key;function Bt(i,c){i&1&&(KD(0,`
    `),Pu(1,`div`,22),KD(2,`
      `),Qu(3,`span`,23),KD(4),iL(5,`translate`),Mv(),KD(6,`
  `)),i&2&&(xC(4),Fv(`
      `,oL(5,1,`device.param.pending`),`
    `))}function Tt(i,c){i&1&&(KD(0,`
            `),Pu(1,`div`,34),KD(2),iL(3,`translate`),Mv(),KD(4,`
          `)),i&2&&(xC(2),Lv(oL(3,1,`device.param.field.invalid`)))}function It(i,c){if(i&1){let e=nz();KD(0,`
        `),Pu(1,`div`),KD(2,`
          `),Pu(3,`div`,29),KD(4,`
            `),Pu(5,`label`,30),KD(6),Mv(),KD(7,`
            `),Pu(8,`button`,31),iL(9,`translate`),iL(10,`translate`),tp(`click`,function(){let a=Wk(e).$implicit,s=RD(2);return $k(s.remove(a))}),KD(11,`
              `),Qu(12,`i`,32),KD(13,`
            `),Mv(),KD(14,`
          `),Mv(),KD(15,`
          `),Pu(16,`input`,33),xO(),iI(`ngModelChange`,function(a){let s=Wk(e).$implicit;return Fz(s.text,a)||(s.text=a),$k(a)}),tp(`ngModelChange`,function(){let a=Wk(e).$implicit,s=RD(2);return $k(s.checkField(a))}),Mv(),KD(17,`
          `),CD(18,Tt,5,3),Mv(),KD(19,`
      `)}if(i&2){let e=c.$implicit;xC(5),xv(`for`,`device-param-`+e.key),xC(),Lv(e.key),xC(2),xv(`title`,aL(9,9,`device.param.remove`,Zz(15,vt,e.key))),Yu(`aria-label`,aL(10,12,`device.param.remove`,Zz(17,vt,e.key))),xC(8),HD(`is-invalid`,e.error),xv(`id`,`device-param-`+e.key),nI(`ngModel`,e.text),PO(),xC(2),DD(e.error?18:-1)}}function Mt(i,c){i&1&&(KD(0,`
        `),Pu(1,`span`,35),KD(2),iL(3,`translate`),Mv(),KD(4,`
      `)),i&2&&(xC(2),Lv(oL(3,1,`device.param.none`)))}function jt(i,c){if(i&1&&(KD(0,`
          `),Pu(1,`div`,36),KD(2),Mv(),KD(3,`
        `)),i&2){let e=RD(2);xC(2),Lv(e.addError)}}function Ot(i,c){if(i&1){let e=nz();KD(0,`
    `),Pu(1,`div`,24),KD(2,`
      `),ID(3,It,20,19,null,null,Nt,!1,Mt,5,3),Pu(6,`div`),KD(7,`
        `),Pu(8,`label`,25),KD(9),iL(10,`translate`),Mv(),KD(11,`
        `),Pu(12,`div`,26),KD(13,`
          `),Pu(14,`input`,27),iL(15,`translate`),xO(),iI(`ngModelChange`,function(a){Wk(e);let s=RD();return Fz(s.newKey,a)||(s.newKey=a),$k(a)}),tp(`ngModelChange`,function(){Wk(e);let a=RD();return $k(a.addError=``)})(`keydown.enter`,function(){Wk(e);let a=RD();return $k(a.add())}),Mv(),KD(16,`
          `),Pu(17,`button`,28),tp(`click`,function(){Wk(e);let a=RD();return $k(a.add())}),KD(18),iL(19,`translate`),Mv(),KD(20,`
        `),Mv(),KD(21,`
        `),CD(22,jt,4,1),Mv(),KD(23,`
    `),Mv(),KD(24,`
  `)}if(i&2){let e=RD();xC(3),TD(e.fields),xC(6),Lv(oL(10,9,`device.param.add.label`)),xC(5),HD(`is-invalid`,e.addError),xv(`placeholder`,oL(15,11,`device.param.add.placeholder`)),nI(`ngModel`,e.newKey),PO(),xC(3),xv(`disabled`,!e.newKey.trim()),xC(),Fv(`
            `,oL(19,13,`device.param.add.button`),`
          `),xC(4),DD(e.addError?22:-1)}}function Vt(i,c){i&1&&(KD(0,`
        `),Pu(1,`div`,40),KD(2),iL(3,`translate`),Mv(),KD(4,`
      `)),i&2&&(xC(2),Lv(oL(3,1,`device.param.json.unreadable`)))}function Ft(i,c){if(i&1){let e=nz();KD(0,`
    `),Pu(1,`div`,37),KD(2,`
      `),CD(3,Vt,5,3),Pu(4,`textarea`,38),iL(5,`translate`),xO(),iI(`ngModelChange`,function(a){Wk(e);let s=RD();return Fz(s.jsonText,a)||(s.jsonText=a),$k(a)}),tp(`ngModelChange`,function(){Wk(e);let a=RD();return $k(a.checkJson())}),Mv(),KD(6,`
      `),Pu(7,`span`,39),KD(8),iL(9,`translate`),Mv(),KD(10,`
    `),Mv(),KD(11,`
  `)}if(i&2){let e=RD();xC(3),DD(e.unreadable?3:-1),xC(),HD(`is-invalid`,e.jsonError),nI(`ngModel`,e.jsonText),Yu(`aria-label`,oL(5,10,`device.param.json.label`)),PO(),xC(3),HD(`text-danger`,e.jsonError)(`text-success`,!e.jsonError),xC(),Fv(`
        `,e.jsonError||aL(9,12,`device.param.json.valid`,Zz(15,Pt,e.jsonCount)),`
      `)}}function Lt(i,c){i&1&&(KD(0,`
        `),Qu(1,`span`,41),KD(2,`
      `))}var q=`Disabled`;var ft=(()=>{class i{offcanvas;translate;device;save;enabled=!0;fields=[];tab=`fields`;jsonText=``;jsonError=``;jsonCount=0;newKey=``;addError=``;saving=!1;unreadable=!1;constructor(e,n){this.offcanvas=e,this.translate=n}ngOnInit(){let e=J(this.device.Param);e.values?(this.enabled=!e.values[q],this.fields=this.toFields(e.values)):(this.unreadable=!0,this.tab=`json`,this.jsonText=e.error??``,this.checkJson())}get title(){return this.device.ZDeviceName||this.device.Model||this.device._NwkId}get canSave(){return!this.saving&&(this.tab===`json`?!this.jsonError:!this.fields.some(e=>e.error))}showFields(){if(this.tab===`fields`)return;let e=this.readJson();e&&(this.fields=this.toFields(e),this.tab=`fields`)}showJson(){if(this.tab===`json`)return;let e=this.readFields();e&&(this.jsonText=JSON.stringify(e,null,2),this.jsonError=``,this.jsonCount=Object.keys(e).length,this.tab=`json`)}checkField(e){try{ve(e.text),e.error=!1}catch(n){e.error=!0}}remove(e){this.fields=this.fields.filter(n=>n!==e)}add(){let e=this.newKey.trim();e&&(e===q?this.addError=this.translate.instant(`device.byname.error.notify`):this.fields.some(n=>n.key===e)?this.addError=this.translate.instant(`device.param.add.exists`,{key:e}):(this.fields=[...this.fields,{key:e,text:``,error:!1}],this.newKey=``,this.addError=``))}checkJson(){this.jsonCount=Object.keys(this.readJson()??{}).length}submit(){let e=this.tab===`json`?this.readJson():this.readFields();if(!e||!this.canSave)return;this.saving=!0;let n=JSON.stringify(w({[q]:this.enabled?0:1},e));this.save(n).subscribe({next:()=>this.offcanvas.close(n),error:()=>this.saving=!1})}toFields(e){return Object.keys(e).filter(n=>n!==q).map(n=>({key:n,text:_t(e[n]),error:!1}))}readFields(){if(this.fields.forEach(n=>this.checkField(n)),this.fields.some(n=>n.error))return null;let e={};return this.fields.forEach(n=>e[n.key]=ve(n.text)),e}readJson(){let e;try{e=JSON.parse(this.jsonText)}catch(n){return this.jsonError=this.translate.instant(`device.param.json.invalid`,{error:n.message}),null}return!e||typeof e!=`object`||Array.isArray(e)?(this.jsonError=this.translate.instant(`device.param.json.object`),null):q in e?(this.jsonError=this.translate.instant(`device.byname.error.notify`),null):(this.jsonError=``,e)}static ɵfac=function(n){return new(n||i)(He(is),He(eo))};static ɵcmp=$u({type:i,selectors:[[`app-device-param-editor`]],inputs:{device:`device`,save:`save`},standalone:!1,decls:92,vars:47,consts:[[1,`offcanvas-header`,`border-bottom`,`align-items-start`],[1,`title`],[`id`,`device-param-editor-title`,1,`offcanvas-title`,`h5`,`mb-1`],[1,`text-body-secondary`,`small`,`text-truncate`],[1,`font-monospace`],[`type`,`button`,1,`btn-close`,3,`click`],[1,`offcanvas-body`,`d-flex`,`flex-column`,`gap-3`],[1,`d-flex`,`align-items-center`,`justify-content-between`,`gap-3`,`border`,`rounded`,`p-3`],[`for`,`device-param-enabled`,1,`fw-semibold`,`d-block`],[1,`small`,`text-body-secondary`],[1,`form-check`,`form-switch`,`m-0`],[`type`,`checkbox`,`role`,`switch`,`id`,`device-param-enabled`,1,`form-check-input`,`enabled-switch`,3,`ngModelChange`,`ngModel`],[1,`d-flex`,`align-items-center`,`justify-content-between`,`gap-2`],[1,`fw-semibold`],[`href`,`https://zigbeefordomoticz.github.io/wiki/en-eng/HowTo_Device-parameters`,`target`,`_blank`,1,`small`],[`role`,`tablist`,1,`nav`,`nav-pills`,`nav-fill`,`bg-body-tertiary`,`rounded`,`p-1`,`gap-1`],[`role`,`presentation`,1,`nav-item`],[`type`,`button`,`role`,`tab`,1,`nav-link`,`py-1`,3,`click`],[1,`d-flex`,`flex-wrap`,`align-items-center`,`justify-content-between`,`gap-2`,`border-top`,`bg-body-tertiary`,`px-3`,`py-2`],[1,`d-flex`,`gap-2`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`,`disabled`],[`role`,`status`,1,`alert`,`alert-warning`,`d-flex`,`gap-2`,`align-items-start`,`py-2`,`mb-0`,`small`],[`aria-hidden`,`true`,1,`pending-dot`,`mt-1`],[1,`d-flex`,`flex-column`,`gap-3`],[`for`,`device-param-new`,1,`small`,`text-body-secondary`,`mb-1`],[1,`input-group`,`input-group-sm`],[`type`,`text`,`id`,`device-param-new`,1,`form-control`,`font-monospace`,3,`ngModelChange`,`keydown.enter`,`placeholder`,`ngModel`],[`type`,`button`,1,`btn`,`btn-outline-primary`,3,`click`,`disabled`],[1,`d-flex`,`align-items-center`,`gap-2`,`mb-1`],[1,`font-monospace`,`small`,`fw-semibold`,`flex-grow-1`,3,`for`],[`type`,`button`,1,`btn`,`btn-sm`,`btn-link`,`text-body-secondary`,`p-0`,3,`click`,`title`],[`aria-hidden`,`true`,1,`fas`,`fa-xmark`],[`type`,`text`,1,`form-control`,`form-control-sm`,`font-monospace`,3,`ngModelChange`,`id`,`ngModel`],[1,`invalid-feedback`],[1,`text-body-secondary`],[1,`small`,`text-danger`,`mt-1`],[1,`d-flex`,`flex-column`,`gap-2`],[`rows`,`10`,`spellcheck`,`false`,1,`form-control`,`font-monospace`,`json`,3,`ngModelChange`,`ngModel`],[`role`,`status`,1,`small`],[1,`small`,`text-warning-emphasis`],[`aria-hidden`,`true`,1,`spinner-border`,`spinner-border-sm`,`me-1`]],template:function(n,a){n&1&&(Pu(0,`div`,0),KD(1,`
  `),Pu(2,`div`,1),KD(3,`
    `),Pu(4,`h2`,2),KD(5),iL(6,`translate`),Mv(),KD(7,`
    `),Pu(8,`div`,3),KD(9),Pu(10,`span`,4),KD(11),Mv(),KD(12,`
    `),Mv(),KD(13,`
  `),Mv(),KD(14,`
  `),Pu(15,`button`,5),iL(16,`translate`),tp(`click`,function(){return a.offcanvas.dismiss(`cross`)}),Mv(),KD(17,`
`),Mv(),KD(18,`

`),Pu(19,`div`,6),KD(20,`
  `),CD(21,Bt,7,3),Pu(22,`div`,7),KD(23,`
    `),Pu(24,`div`),KD(25,`
      `),Pu(26,`label`,8),KD(27),iL(28,`translate`),Mv(),KD(29,`
      `),Pu(30,`span`,9),KD(31),iL(32,`translate`),Mv(),KD(33,`
    `),Mv(),KD(34,`
    `),Pu(35,`div`,10),KD(36,`
      `),Pu(37,`input`,11),xO(),iI(`ngModelChange`,function(f){return Fz(a.enabled,f)||(a.enabled=f),f}),Mv(),KD(38,`
    `),Mv(),KD(39,`
  `),Mv(),KD(40,`

  `),Pu(41,`div`,12),KD(42,`
    `),Pu(43,`span`,13),KD(44),iL(45,`translate`),Mv(),KD(46,`
    `),Pu(47,`a`,14),KD(48),iL(49,`translate`),Mv(),KD(50,`
  `),Mv(),KD(51,`

  `),Pu(52,`ul`,15),KD(53,`
    `),Pu(54,`li`,16),KD(55,`
      `),Pu(56,`button`,17),tp(`click`,function(){return a.showFields()}),KD(57),iL(58,`translate`),Mv(),KD(59,`
    `),Mv(),KD(60,`
    `),Pu(61,`li`,16),KD(62,`
      `),Pu(63,`button`,17),tp(`click`,function(){return a.showJson()}),KD(64),iL(65,`translate`),Mv(),KD(66,`
    `),Mv(),KD(67,`
  `),Mv(),KD(68,`

  `),CD(69,Ot,25,15)(70,Ft,12,17),Mv(),KD(71,`

`),Pu(72,`div`,18),KD(73,`
  `),Pu(74,`span`,9),KD(75),iL(76,`translate`),Mv(),KD(77,`
  `),Pu(78,`div`,19),KD(79,`
    `),Pu(80,`button`,20),tp(`click`,function(){return a.offcanvas.dismiss(`cancel`)}),KD(81),iL(82,`translate`),Mv(),KD(83,`
    `),Pu(84,`button`,21),tp(`click`,function(){return a.submit()}),KD(85,`
      `),CD(86,Lt,3,0),KD(87),iL(88,`translate`),Mv(),KD(89,`
  `),Mv(),KD(90,`
`),Mv(),KD(91,`
`)),n&2&&(xC(5),Fv(`
      `,oL(6,25,`device.byname.parameter.alert.title`),`
    `),xC(4),YD(`
      `,a.title,` · `,a.device.Model||`—`,` · `),xC(2),Lv(a.device._NwkId),xC(4),Yu(`aria-label`,oL(16,27,`device.param.close`)),xC(6),DD(a.device.CheckParam?21:-1),xC(6),Lv(oL(28,29,`device.byname.devicename.enabled`)),xC(4),Lv(oL(32,31,a.enabled?`device.param.enabled.on`:`device.param.enabled.off`)),xC(6),nI(`ngModel`,a.enabled),PO(),xC(7),Lv(oL(45,33,`device.param.params`)),xC(4),Lv(oL(49,35,`device.param.help`)),xC(8),HD(`active`,a.tab===`fields`),Yu(`aria-selected`,a.tab===`fields`),xC(),Fv(`
        `,oL(58,37,`device.param.tab.fields`),`
      `),xC(6),HD(`active`,a.tab===`json`),Yu(`aria-selected`,a.tab===`json`),xC(),Fv(`
        `,oL(65,39,`device.param.tab.json`),`
      `),xC(5),DD(a.tab===`fields`?69:70),xC(6),Lv(oL(76,41,`device.param.footer`)),xC(6),Fv(`
      `,oL(82,43,`device.byname.parameter.alert.cancel`),`
    `),xC(3),xv(`disabled`,!a.canSave),xC(2),DD(a.saving?86:-1),xC(),Fv(`
      `,oL(88,45,`device.param.save`),`
    `))},dependencies:[yp,Lg,qo,yo,qJ],styles:[`[_nghost-%COMP%]{display:flex;flex-direction:column;height:100%}.offcanvas-body[_ngcontent-%COMP%]{flex:1}.title[_ngcontent-%COMP%]{min-width:0}.enabled-switch[_ngcontent-%COMP%]{width:2.75rem;height:1.5rem;cursor:pointer}.json[_ngcontent-%COMP%]{min-height:14rem;resize:vertical}.pending-dot[_ngcontent-%COMP%]{display:inline-block;flex:0 0 auto;width:.5rem;height:.5rem;border-radius:50%;background:var(--%NS%bs-orange)}`],changeDetection:1})}return i})();function xe(i){return(i.WidgetList??[]).length===0}var Rt=[`content`];var At=[`nameInput`];var Wt=[`*`];var $t=()=>[`name`,`device._NwkId`,`device.IEEE`,`device.Model`,`device.WidgetList`];var zt=()=>[10,25,50];var Ht=i=>({name:i});var ht=i=>({count:i});var Jt=i=>({time:i});var qt=i=>({status:i});var Gt=(i,c)=>c.filter;var Kt=(i,c)=>c.id;function Qt(i,c){if(i&1){let e=nz();KD(0,`
      `),Pu(1,`button`,14),tp(`click`,function(){let a=Wk(e).$implicit,s=RD(2);return $k(s.toggleFilter(a.filter))}),KD(2,`
        `),Pu(3,`span`,15),Qu(4,`span`),KD(5),Mv(),KD(6,`
        `),Pu(7,`span`,16),KD(8),Mv(),KD(9,`
        `),Pu(10,`span`,17),KD(11),Mv(),KD(12,`
      `),Mv(),KD(13,`
    `)}if(i&2){let e=c.$implicit,n=RD(2);xC(),HD(`figure-active`,n.filter===e.filter&&e.filter!==`all`),xv(`disabled`,!n.loaded),Yu(`aria-pressed`,n.filter===e.filter),xC(3),Sz(Uz(`dot dot-`,e.tone)),xC(),Lv(e.label),xC(3),Lv(e.value),xC(3),Lv(e.detail)}}function Zt(i,c){if(i&1&&(KD(0,`
  `),Pu(1,`div`,13),iL(2,`translate`),KD(3,`
    `),ID(4,Qt,14,10,null,null,Gt),Mv(),KD(6,`
`)),i&2){let e=RD();xC(),Yu(`aria-label`,oL(2,1,`device.byname.filter.label`)),xC(3),TD(e.figures)}}function Yt(i,c){if(i&1){let e=nz();KD(0,`
                `),Pu(1,`button`,24),tp(`click`,function(){let a=Wk(e).$implicit,s=RD(2);return $k(s.setFilter(a.id))}),KD(2),iL(3,`translate`),Pu(4,`span`,25),KD(5),Mv(),KD(6,`
                `),Mv(),KD(7,`
              `)}if(i&2){let e=c.$implicit,n=RD(2);xC(),HD(`btn-primary`,n.filter===e.id)(`btn-outline-secondary`,n.filter!==e.id),Yu(`aria-pressed`,n.filter===e.id),xC(),Fv(`
                  `,oL(3,7,`device.byname.filter.`+e.id),`
                  `),xC(3),Lv(e.count)}}function Ut(i,c){if(i&1){let e=nz();KD(0,`
          `),Pu(1,`div`,18),KD(2,`
            `),Pu(3,`div`,19),iL(4,`translate`),KD(5,`
              `),ID(6,Yt,8,9,null,null,Kt),Mv(),KD(8,`
            `),Pu(9,`div`,20),KD(10,`
              `),Pu(11,`span`,21),Qu(12,`i`,22),Mv(),KD(13,`
              `),Pu(14,`input`,23),iL(15,`translate`),iL(16,`translate`),tp(`input`,function(a){Wk(e),RD();let s=sz(17);return $k(s.filterGlobal(a.target.value,`contains`))}),Mv(),KD(17,`
            `),Mv(),KD(18,`
          `),Mv(),KD(19,`
        `)}if(i&2){let e=RD(),n=sz(17);xC(3),Yu(`aria-label`,oL(4,5,`device.byname.filter.label`)),xC(3),TD(e.filters),xC(8),xv(`placeholder`,Hz(oL(15,7,`device.byname.search`)))(`value`,n.filters.global==null?null:n.filters.global.value),Yu(`aria-label`,oL(16,9,`device.byname.search`))}}function Xt(i,c){i&1&&(KD(0,`
          `),Pu(1,`tr`),KD(2,`
            `),Pu(3,`th`,26),KD(4),iL(5,`translate`),Qu(6,`p-sortIcon`,27),KD(7,`
            `),Mv(),KD(8,`
            `),Pu(9,`th`,28),KD(10),iL(11,`translate`),Qu(12,`p-sortIcon`,29),KD(13,`
            `),Mv(),KD(14,`
            `),Pu(15,`th`,30),KD(16),iL(17,`translate`),Qu(18,`p-sortIcon`,31),KD(19,`
            `),Mv(),KD(20,`
            `),Pu(21,`th`,32),KD(22),iL(23,`translate`),Qu(24,`p-sortIcon`,33),KD(25,`
            `),Mv(),KD(26,`
            `),Pu(27,`th`,34),KD(28),iL(29,`translate`),Qu(30,`p-sortIcon`,35),KD(31,`
            `),Mv(),KD(32,`
            `),Pu(33,`th`,36),KD(34),iL(35,`translate`),Qu(36,`p-sortIcon`,37),KD(37,`
            `),Mv(),KD(38,`
            `),Pu(39,`th`,38),KD(40),iL(41,`translate`),Qu(42,`p-sortIcon`,39),KD(43,`
            `),Mv(),KD(44,`
          `),Mv(),KD(45,`
        `)),i&2&&(xC(4),Fv(`
              `,oL(5,7,`device.byname.devicename.column`)),xC(6),Fv(`
              `,oL(11,9,`device.byname.model.column`)),xC(6),Fv(`
              `,oL(17,11,`device.byname.address.column`)),xC(6),Fv(`
              `,oL(23,13,`device.byname.power.column`)),xC(6),Fv(`
              `,oL(29,15,`device.byname.lqi.column`)),xC(6),Fv(`
              `,oL(35,17,`device.byname.health.column`)),xC(6),Fv(`
              `,oL(41,19,`device.byname.devicename.param`)))}function ei(i,c){if(i&1&&(KD(0,`
                `),Pu(1,`span`,50),KD(2),Mv(),KD(3,`
                `),Qu(4,`span`,51),KD(5,`
              `)),i&2){let e=RD().$implicit;xC(2),Lv(e.name)}}function ti(i,c){if(i&1){let e=nz();KD(0,`
                `),Pu(1,`div`,52),KD(2,`
                  `),Pu(3,`input`,53,2),iL(5,`translate`),xO(),iI(`ngModelChange`,function(a){Wk(e);let s=RD(2);return Fz(s.nameDraft,a)||(s.nameDraft=a),$k(a)}),tp(`keydown.enter`,function(){Wk(e);let a=RD().$implicit,s=RD();return $k(s.saveName(a))})(`keydown.escape`,function(){Wk(e);let a=RD(2);return $k(a.cancelEdit())})(`blur`,function(){Wk(e);let a=RD(2);return $k(a.cancelEdit())}),Mv(),KD(6,`
                  `),KD(7,`
                  `),Pu(8,`button`,54),iL(9,`translate`),iL(10,`translate`),tp(`mousedown`,function(a){return a.preventDefault()})(`click`,function(){Wk(e);let a=RD().$implicit,s=RD();return $k(s.saveName(a))}),KD(11,`
                    `),Qu(12,`i`,55),KD(13,`
                  `),Mv(),KD(14,`
                  `),Pu(15,`button`,56),iL(16,`translate`),iL(17,`translate`),tp(`mousedown`,function(a){return a.preventDefault()})(`click`,function(){Wk(e);let a=RD(2);return $k(a.cancelEdit())}),KD(18,`
                    `),Qu(19,`i`,57),KD(20,`
                  `),Mv(),KD(21,`
                `),Mv(),KD(22,`
              `)}if(i&2){let e=RD().$implicit,n=RD();xC(3),nI(`ngModel`,n.nameDraft),xv(`disabled`,n.saving)(`placeholder`,e.device.Model||e.device._NwkId),Yu(`aria-label`,oL(5,10,`device.byname.devicename.column`)+` `+e.device._NwkId),PO(),xC(5),xv(`disabled`,n.saving)(`title`,oL(9,12,`device.byname.name.save`)),Yu(`aria-label`,oL(10,14,`device.byname.name.save`)),xC(7),xv(`disabled`,n.saving)(`title`,oL(16,16,`device.byname.name.cancel`)),Yu(`aria-label`,oL(17,18,`device.byname.name.cancel`))}}function ii(i,c){if(i&1&&(KD(0,`
                    `),Pu(1,`span`,50),KD(2),Mv(),KD(3,`
                  `)),i&2){let e=RD(2).$implicit;xC(2),Lv(e.device.ZDeviceName)}}function ni(i,c){if(i&1&&(KD(0,`
                    `),Pu(1,`span`,60),KD(2),Mv(),KD(3,`
                  `)),i&2){let e=RD(2).$implicit;xC(2),Lv(e.name)}}function ai(i,c){if(i&1){let e=nz();KD(0,`
                `),Pu(1,`button`,58),iL(2,`translate`),iL(3,`translate`),tp(`click`,function(){Wk(e);let a=RD().$implicit,s=RD();return $k(s.startEdit(a))}),KD(4,`
                  `),CD(5,ii,4,1)(6,ni,4,1),Qu(7,`i`,59),KD(8,`
                `),Mv(),KD(9,`
              `)}if(i&2){let e=RD().$implicit;xC(),xv(`title`,oL(2,3,`device.byname.name.edit`)),Yu(`aria-label`,oL(3,5,`device.byname.name.edit`)+` `+e.name),xC(4),DD(e.device.ZDeviceName?5:6)}}function ri(i,c){i&1&&(KD(0),iL(1,`translate`)),i&2&&Fv(`
                  `,oL(1,1,`device.byname.widgets.none`),`
                `)}function oi(i,c){if(i&1&&KD(0),i&2){let e=RD().$implicit;Fv(`
                  `,e.device.WidgetList[0],`
                `)}}function li(i,c){if(i&1&&(KD(0),iL(1,`translate`)),i&2){let e=RD().$implicit;YD(`
                  `,aL(1,2,`device.byname.widgets.count`,Zz(5,ht,e.widgetCount)),` \xB7
                  `,e.device.WidgetList[0],`, \u2026
                `)}}function si(i,c){i&1&&(KD(0,`
                  `),Qu(1,`i`,61),KD(2),iL(3,`translate`)),i&2&&(xC(2),Fv(``,oL(3,1,`device.byname.greenpower.nowidget`),`
                `))}function ci(i,c){i&1&&(KD(0),iL(1,`translate`)),i&2&&Fv(`
                  `,oL(1,1,`device.byname.greenpower.readonly`),`
                `)}function di(i,c){i&1&&(KD(0,`
                  `),Qu(1,`i`,62),KD(2),iL(3,`translate`)),i&2&&(xC(2),Fv(``,oL(3,1,`device.byname.optimized`),`
                `))}function mi(i,c){i&1&&(KD(0,`
                  `),Qu(1,`i`,61),KD(2),iL(3,`translate`)),i&2&&(xC(2),Fv(``,oL(3,1,`device.byname.notoptimized`),`
                `))}function pi(i,c){i&1&&KD(0,`
                  \u2014
                `)}function ui(i,c){i&1&&(KD(0,`
                  `),Qu(1,`i`,63),KD(2),iL(3,`translate`)),i&2&&(xC(2),Fv(``,oL(3,1,`device.byname.power.mains`),`
                `))}function _i(i,c){if(i&1&&(KD(0,`
                  `),Qu(1,`i`,64),KD(2)),i&2){let e=RD().$implicit;xC(2),Fv(``,e.battery===null?`—`:e.battery+` %`,`
                `)}}function vi(i,c){if(i&1&&(KD(0,`
                `),Pu(1,`div`,46),KD(2),iL(3,`translate`),Mv(),KD(4,`
              `)),i&2){let e=RD().$implicit;xC(2),YD(`
                  `,oL(3,2,`device.byname.rssi.column`),` `,e.device.RSSI,`
                `)}}function xi(i,c){if(i&1&&(KD(0,`
                  `),Pu(1,`div`,66),KD(2),iL(3,`date`),iL(4,`translate`),Mv(),KD(5,`
                `)),i&2){let e=RD(2).$implicit;xC(2),Fv(`
                    `,aL(4,4,`device.byname.greenpower.lastheard`,Zz(7,Jt,aL(3,1,e.device.LastSeen*1e3,`short`))),`
                  `)}}function fi(i,c){if(i&1&&(KD(0,`
                `),Qu(1,`span`,65),KD(2,`
                `),CD(3,xi,6,9)),i&2){let e=RD().$implicit;xC(),Sz(Uz(`badge rounded-pill health-`,e.healthTone)),xC(2),DD(e.device.LastSeen?3:-1)}}function bi(i,c){if(i&1&&(KD(0,`
                `),Pu(1,`span`),KD(2),iL(3,`healthLabel`),iL(4,`translate`),Mv(),KD(5,`
              `)),i&2){let e=RD().$implicit;xC(),Sz(Uz(`badge rounded-pill health-`,e.healthTone)),xC(),Lv(oL(4,6,oL(3,4,e.device.Health)))}}function gi(i,c){if(i&1&&(KD(0,`
                `),Pu(1,`div`,67),KD(2),iL(3,`translate`),Mv(),KD(4,`
              `)),i&2){let e=RD().$implicit;xC(2),Fv(`
                  `,aL(3,1,e.statusWarning,Zz(4,qt,e.device.Status)),`
                `)}}function hi(i,c){i&1&&(KD(0,`
                `),Pu(1,`span`,68),KD(2,`—`),Mv(),KD(3,`
              `))}function yi(i,c){i&1&&(KD(0,`
                    `),Qu(1,`span`,71),iL(2,`translate`),KD(3,`
                  `)),i&2&&(xC(),xv(`title`,oL(2,1,`device.byname.param.pending`)))}function Ci(i,c){if(i&1){let e=nz();KD(0,`
                `),Pu(1,`button`,69),iL(2,`translate`),iL(3,`translate`),tp(`click`,function(){Wk(e);let a=RD().$implicit,s=RD();return $k(s.editParameters(a))}),KD(4,`
                  `),Qu(5,`i`,70),KD(6),iL(7,`translate`),iL(8,`translate`),CD(9,yi,4,3),Mv(),KD(10,`
              `)}if(i&2){let e=RD().$implicit;xC(),xv(`ngbPopover`,oL(2,4,`device.byname.parameter.popover.text`))(`popoverTitle`,oL(3,6,`device.byname.parameter.popover.title`)),xC(5),Fv(`
                  `,e.paramCount===0?oL(7,8,`device.byname.param.none`):aL(8,10,`device.byname.param.count`,Zz(13,ht,e.paramCount)),`
                  `),xC(3),DD(e.device.CheckParam?9:-1)}}function wi(i,c){if(i&1){let e=nz();KD(0,`
          `),KD(1,`
          `),KD(2,`
          `),Pu(3,`tr`,40),iL(4,`translate`),tp(`click`,function(a){let s=Wk(e).$implicit,f=RD();return $k(f.openDetails(a,s))})(`keydown.enter`,function(a){let s=Wk(e).$implicit,f=RD();return $k(f.openDetails(a,s))}),KD(5,`
            `),Pu(6,`td`),KD(7,`
              `),CD(8,ei,6,1)(9,ti,23,20)(10,ai,10,7),Pu(11,`div`,41),KD(12,`
                `),CD(13,ri,2,3)(14,oi,1,1)(15,li,2,7),Mv(),KD(16,`
            `),Mv(),KD(17,`
            `),Pu(18,`td`),KD(19,`
              `),Pu(20,`div`,42),KD(21),Mv(),KD(22,`
              `),Pu(23,`div`,43),KD(24,`
                `),CD(25,si,4,3)(26,ci,2,3)(27,di,4,3)(28,mi,4,3),Mv(),KD(29,`
            `),Mv(),KD(30,`
            `),Pu(31,`td`),KD(32,`
              `),Pu(33,`div`,44),KD(34),Mv(),KD(35,`
              `),Pu(36,`div`,45),KD(37),Mv(),KD(38,`
            `),Mv(),KD(39,`
            `),Pu(40,`td`),KD(41,`
              `),Pu(42,`div`),KD(43,`
                `),CD(44,pi,1,0)(45,ui,4,3)(46,_i,3,1),Mv(),KD(47,`
              `),Pu(48,`div`,46),KD(49),iL(50,`translate`),Mv(),KD(51,`
            `),Mv(),KD(52,`
            `),Pu(53,`td`),KD(54,`
              `),Pu(55,`div`,47),KD(56,`
                `),Pu(57,`span`,48),KD(58,`
                  `),Qu(59,`span`),KD(60,`
                `),Mv(),KD(61,`
                `),Pu(62,`span`,49),KD(63),Mv(),KD(64,`
              `),Mv(),KD(65,`
              `),CD(66,vi,5,4),Mv(),KD(67,`
            `),Pu(68,`td`),KD(69,`
              `),CD(70,fi,4,4)(71,bi,6,8),CD(72,gi,5,6),Mv(),KD(73,`
            `),Pu(74,`td`),KD(75,`
              `),CD(76,hi,4,0)(77,Ci,11,15),Mv(),KD(78,`
          `),Mv(),KD(79,`
        `)}if(i&2){let e=c.$implicit,n=RD();xC(3),Yu(`aria-label`,aL(4,30,`device.details.row.open`,Zz(35,Ht,e.name))),xC(5),DD(e.greenPower?8:n.editingNwkId===e.device._NwkId?9:10),xC(5),DD(e.widgetCount===0?13:e.widgetCount===1?14:15),xC(8),Lv(e.device.Model||`—`),xC(2),HD(`text-success`,e.device.CertifiedDevice&&!e.greenPower)(`text-body-secondary`,e.greenPower&&e.widgetCount>0)(`text-warning-emphasis`,!e.device.CertifiedDevice||e.greenPower&&e.widgetCount===0),xC(2),DD(e.greenPower&&e.widgetCount===0?25:e.greenPower?26:e.device.CertifiedDevice?27:28),xC(9),Lv(e.device._NwkId),xC(3),Lv(e.device.IEEE),xC(5),HD(`text-danger`,e.lowBattery),xC(2),DD(e.greenPower?44:e.mains?45:46),xC(5),Fv(`
                `,oL(50,33,e.greenPower?`device.byname.greenpower`:e.router?`device.byname.role.router`:`device.byname.role.enddevice`),`
              `),xC(10),BD(`width`,e.lqi*100/255,`%`),HD(`bg-success`,e.lqi>=100)(`bg-warning`,e.lqi>=40&&e.lqi<100)(`bg-danger`,e.lqi<40),xC(4),Lv(e.device.LQI===``||e.device.LQI===null||e.device.LQI===void 0?`—`:e.lqi),xC(3),DD(n.showRSSI&&e.device.RSSI?66:-1),xC(4),DD(e.greenPower?70:71),xC(2),DD(e.statusWarning?72:-1),xC(4),DD(e.greenPower?76:77)}}function Si(i,c){i&1&&(KD(0,`
          `),Pu(1,`tr`),KD(2,`
            `),Pu(3,`td`,72),KD(4),iL(5,`translate`),Mv(),KD(6,`
          `),Mv(),KD(7,`
        `)),i&2&&(xC(4),Fv(`
              `,oL(5,1,`device.byname.filter.empty`),`
            `))}function Ei(i,c){if(i&1){let e=nz();KD(0,`
  `),Pu(1,`div`,73),KD(2,`
    `),Qu(3,`h4`,74),KD(4,`
    `),Pu(5,`button`,75),tp(`click`,function(){let a=Wk(e).$implicit;return $k(a.dismiss(`Cross click`))}),Mv(),KD(6,`
  `),Mv(),KD(7,`
  `),Qu(8,`div`,76),KD(9,`
  `),Pu(10,`div`,77),KD(11,`
    `),Pu(12,`button`,78),tp(`click`,function(){let a=Wk(e).$implicit;return $k(a.close(`erase`))}),Mv(),KD(13,`
    `),Pu(14,`button`,79),tp(`click`,function(){let a=Wk(e).$implicit;return $k(a.dismiss(`cancel`))}),Mv(),KD(15,`
  `),Mv(),KD(16,`
`)}}var ki=new Wi(`DeviceByNameComponent`);var fe={"Not Reachable":0,TimedOut:1,"Not seen last 24hours":1,unknown:2,"":2,Disabled:3,Live:4};var gt=40;var Di=1e3;var Pi=[`lowbattery`,`weaklink`,`greenpower`];var yt=(()=>{class i extends p{apiService;translate;modalService;offcanvas;toastr;cdr;devices;greenPower=[];rows=[];visibleRows=[];figures=[];filters=[];filter=`all`;editingNwkId=null;nameDraft=``;saving=!1;rowToDelete=null;showRSSI=!1;filterTests={all:()=>!0,attention:e=>e.attention,lowbattery:e=>!e.disabled&&e.lowBattery,weaklink:e=>e.weakLink,notoptimized:e=>!e.greenPower&&!e.disabled&&!e.device.CertifiedDevice,disabled:e=>e.disabled,routers:e=>!e.disabled&&e.router,enddevices:e=>!e.disabled&&!e.router&&!e.greenPower,greenpower:e=>e.greenPower};removeConfirm;set nameInput(e){e?.nativeElement.focus(),setTimeout(()=>e?.nativeElement.select())}constructor(e,n,a,s,f,B){super(),this.apiService=e,this.translate=n,this.modalService=a,this.offcanvas=s,this.toastr=f,this.cdr=B}ngOnInit(){this.subs.sink=this.translate.onLangChange.subscribe(()=>{this.figures=this.buildFigures(),this.cdr.markForCheck()})}ngOnChanges(e){if(e.devices||e.greenPower){let n=Array.isArray(this.devices)?this.devices:[],a=Array.isArray(this.greenPower)?this.greenPower:[];this.showRSSI=n.filter(s=>s.RSSI).length>0,this.rows=[...n,...a].map(s=>this.toRow(s)),this.applyFilter()}}setFilter(e){this.filter=e,this.applyFilter()}toggleFilter(e){this.setFilter(this.filter===e?`all`:e)}open(e){this.modalService.open(e,{ariaLabelledBy:`modal-basic-title`}).result.then(()=>this.delete(),()=>{})}openDetails(e,n){let a=e.target;if(e.type===`keydown`?a!==e.currentTarget:a.closest(`button, a, input, .input-group`))return;if(n.greenPower){this.openGreenPowerDetails(n);return}let s=this.modalService.open(Hi,{size:`lg`,scrollable:!0,ariaLabelledBy:`device-details-title`});s.componentInstance.device=n.device,s.componentInstance.canRemove=n.removable,s.componentInstance.healthTone=n.healthTone,Promise.all([s.result,jm(s.hidden)]).then(([f])=>{f===`parameters`?this.editParameters(n):f===`remove`&&(this.rowToDelete=n.device,this.open(this.removeConfirm))},()=>{})}openGreenPowerDetails(e){let n=this.modalService.open(nn,{size:`lg`,scrollable:!0,ariaLabelledBy:`device-details-title`});n.componentInstance.device=e.device,n.result.then(a=>{a===`remove`&&(this.rowToDelete=e.device,this.open(this.removeConfirm))},()=>{})}editParameters(e){if(e.greenPower)return;let n=e.device,a=this.offcanvas.open(ft,{position:`end`,panelClass:`device-param-panel`,ariaLabelledBy:`device-param-editor-title`});a.componentInstance.device=n,a.componentInstance.save=s=>{let B=!!J(s).values?.Disabled?`Disabled`:n.Health===`Disabled`?`unknown`:n.Health;return this.saveDevice(n,{Param:s,CheckParam:!0,Health:B}).pipe(nn$1(()=>this.toastr.success(this.translate.instant(`device.param.saved`,{name:e.name}))))},a.result.then(()=>{},()=>{})}delete(){let e=this.rowToDelete;if(!e)return;(e.GreenPower?this.apiService.deleteZgpDevice(e.IEEE):this.apiService.deleteZDeviceName(e._NwkId)).subscribe(()=>{this.rows=this.rows.filter(a=>a.device!==e),this.toastr.success(this.translate.instant(`device.details.removed`)),this.rowToDelete=null,this.applyFilter(),this.cdr.markForCheck()})}startEdit(e){e.greenPower||(this.editingNwkId=e.device._NwkId,this.nameDraft=e.device.ZDeviceName??``)}cancelEdit(){this.saving||(this.editingNwkId=null)}saveName(e){let n=this.nameDraft.trim();if(!this.saving){if(n===(e.device.ZDeviceName??``)){this.editingNwkId=null;return}this.saving=!0,this.saveDevice(e.device,{ZDeviceName:n}).subscribe({next:()=>{this.saving=!1,this.editingNwkId=null,this.toastr.success(this.translate.instant(`device.byname.name.saved`,{name:n||e.device._NwkId})),this.cdr.markForCheck()},error:()=>{this.saving=!1,this.cdr.markForCheck()}})}}saveDevice(e,n){return this.apiService.putZDeviceName([w(w({},e),n)]).pipe($(a=>{ki.debug(a),Object.assign(e,n),this.refreshRow(e)}))}refreshRow(e){let n=this.rows.findIndex(a=>a.device===e);n>-1&&(this.rows[n]=this.toRow(e),this.applyFilter(),this.cdr.markForCheck())}applyFilter(){this.filters=Object.keys(this.filterTests).map(e=>({id:e,count:this.rows.filter(this.filterTests[e]).length})).filter(e=>e.count>0||e.id===this.filter||!Pi.includes(e.id)),this.visibleRows=this.rows.filter(this.filterTests[this.filter]),this.figures=this.buildFigures()}get loaded(){return Array.isArray(this.devices)}buildFigures(){let e=(h,le)=>this.translate.instant(h,le),n=h=>this.rows.filter(this.filterTests[h]).length,a=this.rows.filter(h=>!h.greenPower),s=a.filter(h=>!h.disabled),f=l(a.map(h=>h.device)),B=f.enabled-f.live,T=this.rows.length-a.length,F=h=>s.filter(le=>r(le.device)===h).length,G=F(`notreachable`),re=[{label:`device.health.notreachable`,count:G},{label:`device.health.notseen`,count:F(`notseen`)},{label:`device.health.timedout`,count:F(`timedout`)},{label:`device.byname.filter.lowbattery`,count:n(`lowbattery`)},{label:`dashboard.attention.pairing`,count:s.filter(h=>h.statusWarning).length}].filter(h=>h.count>0),be=n(`attention`),ge=n(`lowbattery`),he=n(`weaklink`),oe=n(`notoptimized`),ye=[{filter:`all`,label:e(`dashboard.kpi.devices`),value:f.live+T+` / `+(f.enabled+T),detail:(B===0?e(`dashboard.kpi.devices.all`):e(`dashboard.kpi.devices.notlive`,{count:B}))+(f.disabled?` · `+e(`dashboard.kpi.devices.disabled`,{count:f.disabled}):``)+(T?` · `+e(`dashboard.kpi.devices.greenpower`,{count:T}):``),tone:c(f)},{filter:`attention`,label:e(`device.byname.filter.attention`),value:String(be),detail:re.map(h=>e(h.label)+`: `+h.count).join(` · `),tone:G?`danger`:be?`warning`:`success`},{filter:`lowbattery`,label:e(`device.byname.filter.lowbattery`),value:String(ge),detail:e(`device.byname.fig.lowbattery`,{count:s.filter(h=>h.battery!==null).length,limit:15}),tone:ge?`warning`:`success`},{filter:`weaklink`,label:e(`device.byname.filter.weaklink`),value:String(he),detail:e(`device.byname.fig.weaklink`,{limit:gt}),tone:he?`warning`:`success`},{filter:`notoptimized`,label:e(`dashboard.optimized.title`),value:s.length-oe+` / `+s.length,detail:e(`device.byname.fig.optimized`,{count:oe}),tone:oe?`warning`:`success`}];return this.loaded?ye:ye.map(h=>x(w({},h),{value:`—`,detail:``,tone:`secondary`}))}toRow(e){if(e.GreenPower)return this.toGreenPowerRow(e);let n=Array.isArray(e.MacCapa)?e.MacCapa:[],a=n.includes(`MainPower`),s=e.Battery===``||e.Battery===null||typeof e.Battery==`object`?NaN:Number(e.Battery),f=a||isNaN(s)?null:s,B=f!==null&&f<=15,T=u(e),F=i$1(e),G=fe[e.Health??``]??fe.unknown;return{greenPower:!1,device:e,name:e.ZDeviceName||e.Model||e._NwkId,widgetCount:(e.WidgetList??[]).length,router:n.includes(`FFD`),mains:a,battery:f,lowBattery:B,powerSort:a?Di:f??-1,lqi:Number(e.LQI)||0,healthRank:G,healthTone:bD(e.Health),statusWarning:T,paramCount:this.paramKeys(e.Param).filter(re=>re!==`Disabled`).length,disabled:F,weakLink:r(e)===`live`&&Number(e.LQI)>0&&Number(e.LQI)<gt,attention:!F&&(o(r(e))||B||T!==``),removable:xe(e)}}toGreenPowerRow(e){return{device:e,name:e.Model||e._NwkId,widgetCount:(e.WidgetList??[]).length,router:!1,mains:!1,battery:null,lowBattery:!1,powerSort:-1,lqi:Number(e.LQI)||0,healthRank:fe.unknown,healthTone:bD(``),statusWarning:``,paramCount:0,disabled:!1,weakLink:!1,attention:!1,removable:xe(e),greenPower:!0}}paramKeys(e){let n=J(e);return n.values?Object.keys(n.values):[...String(e??``).matchAll(/['"]([^'"]+)['"]\s*:/g)].map(a=>a[1])}static ɵfac=function(n){return new(n||i)(He(Yee),He(eo),He(K0),He(X2),He(ax),He(vr))};static ɵcmp=$u({type:i,selectors:[[`app-device-by-name`]],viewQuery:function(n,a){if(n&1&&ND(Rt,5)(At,5),n&2){let s;Ov(s=_v())&&(a.removeConfirm=s.first),Ov(s=_v())&&(a.nameInput=s.first)}},inputs:{devices:`devices`,greenPower:`greenPower`},standalone:!1,features:[yD,Kr],ngContentSelectors:Wt,decls:35,vars:21,consts:[[`dt1`,``],[`content`,``],[`nameInput`,``],[1,`card`],[1,`card-header`,`fw-bold`],[1,`card-body`],[1,`card-text`,3,`innerHTML`],[1,`card-text`],[`styleClass`,`p-datatable-sm`,`dataKey`,`device._NwkId`,`responsiveLayout`,`scroll`,`stateStorage`,`local`,`stateKey`,`device-table`,3,`globalFilterFields`,`rowHover`,`showCurrentPageReport`,`currentPageReportTemplate`,`rowsPerPageOptions`,`value`,`rows`,`paginator`,`scrollable`],[`pTemplate`,`caption`],[`pTemplate`,`header`],[`pTemplate`,`body`],[`pTemplate`,`emptymessage`],[`role`,`group`,1,`figures`],[`type`,`button`,1,`figure`,3,`click`,`disabled`],[1,`figure-label`],[1,`figure-value`],[1,`figure-detail`],[1,`d-flex`,`flex-wrap`,`align-items-center`,`gap-2`],[`role`,`group`,1,`d-flex`,`flex-wrap`,`gap-2`],[1,`input-group`,`input-group-sm`,`ms-auto`,`search`],[1,`input-group-text`],[`aria-hidden`,`true`,1,`fas`,`fa-magnifying-glass`],[`type`,`search`,1,`form-control`,3,`input`,`value`,`placeholder`],[`type`,`button`,1,`btn`,`btn-sm`,`rounded-pill`,3,`click`],[1,`ms-1`,`opacity-75`],[`pSortableColumn`,`name`,2,`min-width`,`15rem`],[`field`,`name`],[`pSortableColumn`,`device.Model`,2,`min-width`,`11rem`],[`field`,`device.Model`],[`pSortableColumn`,`device._NwkId`,2,`min-width`,`9rem`],[`field`,`device._NwkId`],[`pSortableColumn`,`powerSort`,2,`min-width`,`7rem`],[`field`,`powerSort`],[`pSortableColumn`,`lqi`,2,`min-width`,`8rem`],[`field`,`lqi`],[`pSortableColumn`,`healthRank`,2,`min-width`,`8rem`],[`field`,`healthRank`],[`pSortableColumn`,`paramCount`,2,`min-width`,`7rem`],[`field`,`paramCount`],[`tabindex`,`0`,1,`device-row`,3,`click`,`keydown.enter`],[1,`small`,`text-body-secondary`,`text-truncate`,`mt-1`],[1,`text-truncate`],[1,`small`],[1,`font-monospace`,`fw-semibold`],[1,`font-monospace`,`small`,`text-body-secondary`],[1,`small`,`text-body-secondary`],[1,`d-flex`,`align-items-center`,`gap-2`],[`aria-hidden`,`true`,1,`lqi-bar`],[1,`tabular`],[1,`fw-semibold`],[`translate`,`device.byname.greenpower`,1,`badge`,`rounded-pill`,`text-bg-info`,`ms-2`],[1,`input-group`,`input-group-sm`],[`type`,`text`,1,`form-control`,3,`ngModelChange`,`keydown.enter`,`keydown.escape`,`blur`,`ngModel`,`disabled`,`placeholder`],[`type`,`button`,1,`btn`,`btn-primary`,3,`mousedown`,`click`,`disabled`,`title`],[`aria-hidden`,`true`,1,`fas`,`fa-check`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`mousedown`,`click`,`disabled`,`title`],[`aria-hidden`,`true`,1,`fas`,`fa-xmark`],[`type`,`button`,1,`btn`,`btn-link`,`p-0`,`name-button`,3,`click`,`title`],[`aria-hidden`,`true`,1,`fas`,`fa-pen`,`ms-2`,`name-pen`],[1,`text-body-secondary`,`fst-italic`],[`aria-hidden`,`true`,1,`fas`,`fa-triangle-exclamation`,`me-1`],[`aria-hidden`,`true`,1,`fas`,`fa-check`,`me-1`],[`aria-hidden`,`true`,1,`fas`,`fa-plug`,`me-1`],[`aria-hidden`,`true`,1,`fas`,`fa-battery-half`,`me-1`],[`translate`,`device.byname.greenpower.notpolled`],[1,`small`,`text-body-secondary`,`mt-1`],[1,`small`,`text-warning-emphasis`,`mt-1`],[1,`text-body-secondary`],[`type`,`button`,`triggers`,`mouseenter:mouseleave`,1,`btn`,`btn-sm`,`btn-outline-secondary`,`text-nowrap`,3,`click`,`ngbPopover`,`popoverTitle`],[`aria-hidden`,`true`,1,`fas`,`fa-sliders`,`me-1`],[1,`pending-dot`,`ms-1`,3,`title`],[`colspan`,`7`,1,`text-center`,`text-body-secondary`,`py-4`],[1,`modal-header`],[`id`,`modal-basic-title`,`translate`,`device.byname.alert.title`,1,`modal-title`],[`type`,`button`,`aria-label`,`Close`,1,`btn-close`,3,`click`],[`translate`,`device.byname.alert.subject`,1,`modal-body`],[1,`modal-footer`],[`type`,`button`,`translate`,`device.byname.alert.delete`,1,`btn`,`btn-primary`,3,`click`],[`type`,`button`,`translate`,`device.byname.alert.cancel`,1,`btn`,`btn-outline-dark`,3,`click`]],template:function(n,a){n&1&&(rz(),CD(0,Zt,7,3),oz(1),KD(2,`

`),Pu(3,`div`,3),KD(4,`
  `),Pu(5,`div`,4),KD(6),iL(7,`translate`),Mv(),KD(8,`
  `),Pu(9,`div`,5),KD(10,`
    `),Qu(11,`p`,6),iL(12,`translate`),KD(13,`
    `),Pu(14,`div`,7),KD(15,`
      `),Pu(16,`p-table`,8,0),iL(18,`translate`),KD(19,`
        `),kD(20,Ut,20,11,`ng-template`,9),KD(21,`
        `),kD(22,Xt,46,21,`ng-template`,10),KD(23,`
        `),kD(24,wi,80,37,`ng-template`,11),KD(25,`
        `),kD(26,Si,8,3,`ng-template`,12),KD(27,`
      `),Mv(),KD(28,`
    `),Mv(),KD(29,`
  `),Mv(),KD(30,`
`),Mv(),KD(31,`

`),kD(32,Ei,17,0,`ng-template`,null,1,sL),KD(34,`
`)),n&2&&(DD(!a.loaded||a.rows.length>0?0:-1),xC(6),Fv(`
    `,oL(7,13,`device.byname.header`),`
  `),xC(5),xv(`innerHTML`,oL(12,15,`device.byname.subtitle`),BR),xC(5),xv(`currentPageReportTemplate`,Hz(oL(18,17,`TOTAL`)))(`globalFilterFields`,$z(19,$t))(`rowHover`,!0)(`showCurrentPageReport`,!0)(`rowsPerPageOptions`,$z(20,zt))(`value`,a.visibleRows)(`rows`,25)(`paginator`,!0)(`scrollable`,!0))},dependencies:[yp,qo,yo,m2,VJ,Nc,Yt$1,W8,K8,I1,qJ,yD$1],styles:[`.figures[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem;margin:1rem 0}.figure[_ngcontent-%COMP%]{flex:1 1 9.5rem;min-width:0;padding:.75rem 1rem;color:var(--%NS%bs-body-color);text-decoration:none;background-color:var(--%NS%bs-body-bg);border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}button.figure[_ngcontent-%COMP%]{display:flex;flex-direction:column;text-align:start}a.figure[_ngcontent-%COMP%]:hover, button.figure[_ngcontent-%COMP%]:hover, .figure-active[_ngcontent-%COMP%]{border-color:var(--%NS%bs-primary)}.figure-active[_ngcontent-%COMP%]{box-shadow:inset 0 0 0 1px var(--%NS%bs-primary)}.figure-warning[_ngcontent-%COMP%]{background-color:var(--%NS%bs-warning-bg-subtle);border-color:var(--%NS%bs-warning-border-subtle)}.figure-label[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:center;font-size:.75rem;font-weight:600;color:var(--%NS%bs-secondary-color);text-transform:uppercase;letter-spacing:.04em}.figure-value[_ngcontent-%COMP%]{margin-top:.25rem;font-size:1.375rem;font-weight:600;line-height:1.2;font-variant-numeric:tabular-nums}.figure-detail[_ngcontent-%COMP%]{min-height:1.2rem;font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.page-tabs[_ngcontent-%COMP%]{display:flex;gap:.25rem;overflow-x:auto;margin-bottom:1.25rem;border-bottom:1px solid var(--%NS%bs-border-color)}.page-tab[_ngcontent-%COMP%]{margin-bottom:-1px;padding:.625rem .875rem;color:var(--%NS%bs-secondary-color);white-space:nowrap;border-bottom:2px solid transparent}.page-tab[_ngcontent-%COMP%]:hover{color:var(--%NS%bs-body-color)}.page-tab.active[_ngcontent-%COMP%]{font-weight:600;color:var(--%NS%bs-body-color);border-bottom-color:var(--%NS%bs-primary)}button.page-tab[_ngcontent-%COMP%]{background:none;border-width:0 0 2px}`,`.search[_ngcontent-%COMP%]{width:20rem;max-width:100%}.tabular[_ngcontent-%COMP%]{font-variant-numeric:tabular-nums}.lqi-bar[_ngcontent-%COMP%]{display:inline-block;width:3.5rem;height:.375rem;overflow:hidden;border-radius:.1875rem;background:var(--%NS%bs-secondary-bg)}.lqi-bar[_ngcontent-%COMP%] > span[_ngcontent-%COMP%]{display:block;height:100%}.pending-dot[_ngcontent-%COMP%]{display:inline-block;width:.5rem;height:.5rem;border-radius:50%;background:var(--%NS%bs-orange);vertical-align:middle}.name-button[_ngcontent-%COMP%]{max-width:100%;overflow:hidden;color:var(--%NS%bs-body-color);text-align:left;text-decoration:none;text-overflow:ellipsis;white-space:nowrap}.name-button[_ngcontent-%COMP%]   .name-pen[_ngcontent-%COMP%]{font-size:.75rem;color:var(--%NS%bs-secondary-color);opacity:0}.name-button[_ngcontent-%COMP%]:hover   .name-pen[_ngcontent-%COMP%], .name-button[_ngcontent-%COMP%]:focus-visible   .name-pen[_ngcontent-%COMP%]{opacity:1}.device-row[_ngcontent-%COMP%]{cursor:pointer}.device-row[_ngcontent-%COMP%]:focus-visible{outline:2px solid var(--%NS%bs-primary);outline-offset:-2px}`]})}return i})();var Bi=[{path:``,component:(()=>{class i$2{apiService;formBuilder;translate;form;devices;greenPower=[];constructor(e,n,a){this.apiService=e,this.formBuilder=n,this.translate=a}ngOnInit(){this.form=this.formBuilder.group({devices:this.formBuilder.group({}),permit:this.formBuilder.group({})}),this.apiService.getZDeviceName().subscribe(e=>{this.devices=e}),this.apiService.getRawZgpDevices().pipe(Y(()=>ge([]))).subscribe(e=>this.greenPower=(Array.isArray(e)?e:[]).map(i))}static ɵfac=function(n){return new(n||i$2)(He(Yee),He(sy),He(eo))};static ɵcmp=$u({type:i$2,selectors:[[`app-device`]],standalone:!1,decls:9,vars:3,consts:[[3,`formGroup`],[3,`devices`,`greenPower`],[`active`,`device`]],template:function(n,a){n&1&&(Pu(0,`form`,0),KD(1,`
  `),KD(2,`
  `),Pu(3,`app-device-by-name`,1),KD(4,`
    `),Qu(5,`app-management-tabs`,2),KD(6,`
  `),Mv(),KD(7,`
`),Mv(),KD(8,`
`)),n&2&&(xv(`formGroup`,a.form),xC(3),xv(`devices`,a.devices)(`greenPower`,a.greenPower))},dependencies:[ry,oy,wf,pD,yt],encapsulation:2,changeDetection:1})}return i$2})(),data:{title:`device`}}];var wt=(()=>{class i{static ɵfac=function(n){return new(n||i)};static ɵmod=hi$1({type:i});static ɵinj=Gn({imports:[fy.forChild(Bi),fy]})}return i})();var On=(()=>{class i{static ɵfac=function(n){return new(n||i)};static ɵmod=hi$1({type:i});static ɵinj=Gn({imports:[wt,wR,Nn,sn]})}return i})();export{On as DeviceModule};