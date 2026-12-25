import{$r as tp,$t as Fv,An as Qu,Ar as jz,B as Zo,Dt as $J,En as QD,Er as iI,Et as $,Fn as TD,Fr as mn$1,Ft as At$1,Gn as Wk,H as bo,J as hR,Jn as XD,Jr as sL,K as gf,Kt as DD,Lt as Be,Mt as AD,N as On$1,O as Lg,Or as iz,Ot as $k,Pn as T1,Pt as Ai,Qt as Ez,Rn as UD,Rr as no,Sr as ge$1,T as If,U as cD,Ur as rI,V as bf,W as dD,Wr as rL,X as iD,Xn as Xz,Xr as sx,Y as hf,_n as Mv,ai as xC,dn as Kz,dr as aL,er as Yr,h as s,hn as MO,ii as wh,ir as ZJ,jn as RO,kt as $u,ln as ID,mi as x,mn as Lv,mt as R$1,ni as wD,nn as Gn$1,nr as Yu,on as He,or as Zz,ot as yp,p as o,pi as w,pn as Ls,qn as X,qr as rn$1,rn as Gz,rr as Yz,si as xv,t as p,vn as ND,wn as Pu,wr as hi$1,xr as fy,yr as ete}from"./main-2PE5BKLL.js";var Ee=`z4d.group.folded.`;var xt=[`NAME_REQUIRED`,`NAME_INVALID`,`NAME_DUPLICATE`,`TRANSITION_INVALID`,`COMMENT_INVALID`,`MEMBERS_INVALID`,`GROUP_NOT_FOUND`,`SCENE_NOT_FOUND`,`GROUP_NOT_ALLOWED`,`NO_CAPABLE_MEMBER`,`SCENE_ID_EXHAUSTED`,`SCENE_ID_INVALID`,`SCENE_ID_IN_USE`,`SCENE_ID_CHECK_RUNNING`,`COORDINATOR_BUSY`];function xe(n){try{return localStorage.getItem(Ee+n)===`1`}catch(d){return!1}}function ge(n,d){try{d?localStorage.setItem(Ee+n,`1`):localStorage.removeItem(Ee+n)}catch(t){}}function re(n){return n.synced<n.native}function Ce(n){return n.members.some(d=>d.status===`pending`)}function fe(n){return Ce(n)?`secondary`:re(n)?`warning`:`success`}function he(n){return!!n.scan?.running||n.scenes.some(Ce)}function le(n,d){let t=n?.error?.error;return xt.includes(t)?d.instant(`group.scenes.error.`+t):n?.status+` `+n?.statusText}function R(n,d){return`${n}-${d}`}function be(n,d){let t=d.get(R(n.ieee,n.endpoint));return t?.widgets.join(` · `)||n.name||t?.deviceName||n.ieee}function gt(n,d){return this.key(d)}function Ct(n,d){if(n&1){let t=iz();XD(0,`
        `),Pu(1,`label`,3),XD(2,`
          `),Pu(3,`input`,4),tp(`change`,function(){let l=Wk(t).$implicit,m=ND(2);return $k(m.toggle(l))}),Mv(),XD(4,`
          `),Pu(5,`span`,5),XD(6),Pu(7,`span`,6),XD(8),Mv(),XD(9,`
          `),Mv(),XD(10,`
        `),Mv(),XD(11,`
      `)}if(n&2){let t=d.$implicit,o=ND(2);xC(3),xv(`checked`,!o.leftOut.has(o.key(t))),xC(3),Fv(`
            `,o.label(t),`
            `),xC(2),Lv(t.endpoint)}}function ft(n,d){if(n&1&&(XD(0,`
      `),Pu(1,`span`,7),XD(2),Mv(),XD(3,`
    `)),n&2){let t=ND(2);xC(2),Lv(t.hint)}}function ht(n,d){if(n&1&&(XD(0,`
  `),Pu(1,`fieldset`,0),XD(2,`
    `),Pu(3,`legend`,1),XD(4),rL(5,`translate`),Mv(),XD(6,`
    `),Pu(7,`div`,2),XD(8,`
      `),TD(9,Ct,12,3,null,null,gt,!0),Mv(),XD(11,`
    `),DD(12,ft,4,1),Mv(),XD(13,`
`)),n&2){let t=ND();xC(4),Lv(aL(5,2,`group.scenes.devices`)),xC(5),AD(t.devices),xC(3),ID(t.hint?12:-1)}}var Qe=(()=>{class n{devices=[];leftOut=/* @__PURE__ */ new Set;endpoints=/* @__PURE__ */ new Map;hint=``;key(t){return R(t.ieee,t.endpoint)}label(t){return be(t,this.endpoints)}toggle(t){let o=this.key(t);this.leftOut.delete(o)||this.leftOut.add(o)}static ɵfac=function(o){return new(o||n)};static ɵcmp=$u({type:n,selectors:[[`app-scene-device-picker`]],inputs:{devices:`devices`,leftOut:`leftOut`,endpoints:`endpoints`,hint:`hint`},standalone:!1,decls:1,vars:1,consts:[[1,`scene-devices`],[1,`form-label`,`small`,`mb-1`],[1,`scene-device-list`],[1,`form-check`,`mb-0`],[`type`,`checkbox`,1,`form-check-input`,3,`change`,`checked`],[1,`form-check-label`],[1,`hint`,`font-monospace`],[1,`hint`]],template:function(o,l){o&1&&DD(0,ht,14,4),o&2&&ID(l.devices.length>1?0:-1)},dependencies:[ZJ],styles:[`.hint[_ngcontent-%COMP%]{display:block;font-size:.8125rem;font-weight:400;color:var(--%NS%bs-secondary-color)}.card-title[_ngcontent-%COMP%]{font-size:1rem;font-weight:600}.group-layout[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1rem;align-items:flex-start}.group-list[_ngcontent-%COMP%]{flex:1 1 18rem;max-width:100%;overflow:hidden}.group-editor[_ngcontent-%COMP%]{flex:999 1 34rem;min-width:0}.list-head[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:center;justify-content:space-between;padding:.75rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.list-search[_ngcontent-%COMP%]{padding:.625rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.group-item[_ngcontent-%COMP%]{display:flex;gap:.75rem;align-items:center;justify-content:space-between;width:100%;padding:.625rem 1rem;font:inherit;color:var(--%NS%bs-body-color);text-align:left;background:none;border:0;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.group-item[_ngcontent-%COMP%]:hover{background-color:var(--%NS%bs-tertiary-bg)}.group-item.active[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle);box-shadow:inset 3px 0 0 var(--%NS%bs-primary)}.min-w-0[_ngcontent-%COMP%]{min-width:0}.editor-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem 1rem;align-items:flex-end;padding:1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.editor-head[_ngcontent-%COMP%]   .name-input[_ngcontent-%COMP%]{max-width:24rem}.facts[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 2.5rem;margin:0;padding:.75rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.facts[_ngcontent-%COMP%]   dt[_ngcontent-%COMP%]{font-size:.75rem;font-weight:400;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]   dd[_ngcontent-%COMP%]{margin:0;font-weight:600}.editor-section[_ngcontent-%COMP%]{padding:1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.section-title[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:baseline;justify-content:space-between;margin-bottom:.5rem}.section-title.folded[_ngcontent-%COMP%]{margin-bottom:0}.section-toggle[_ngcontent-%COMP%]{display:inline-flex;gap:.5rem;align-items:baseline;padding:0;font:inherit;color:inherit;cursor:pointer;background:none;border:0}.section-toggle[_ngcontent-%COMP%]   i[_ngcontent-%COMP%]{width:.75rem;font-size:.75rem;color:var(--%NS%bs-secondary-color)}.scene-devices[_ngcontent-%COMP%]{flex:1 1 100%;min-width:0;margin:0}.scene-device-list[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.25rem 1.25rem}.scene-device-list[_ngcontent-%COMP%]   .hint[_ngcontent-%COMP%]{display:inline}`],changeDetection:1})}return n})();var Ie=n=>({date:n});var et=(n,d)=>d.ieee+d.endpoint;function St(n,d){if(n&1&&(XD(0),rL(1,`date`),rL(2,`translate`)),n&2){let t=ND();Fv(`
    `,sL(2,4,`group.scenes.info.recalled`,Kz(7,Ie,sL(1,1,t.scene.lastRecalled*1e3,`dd/MM/yyyy HH:mm`))),`
  `)}}function wt(n,d){n&1&&(XD(0),rL(1,`translate`)),n&2&&Fv(`
    `,aL(1,1,`group.scenes.info.neverrecalled`),`
  `)}function yt(n,d){n&1&&(XD(0,`
              `),Pu(1,`span`,9),XD(2),rL(3,`translate`),Mv(),XD(4,`
            `)),n&2&&(xC(2),Lv(aL(3,1,`group.scenes.status.direct`)))}function Et(n,d){if(n&1&&(XD(0,`
              `),Pu(1,`span`,10),XD(2),Mv(),XD(3,`
            `)),n&2){let t=ND().$implicit,o=ND();xC(2),Lv(o.problem(t))}}function It(n,d){if(n&1&&(XD(0,`
              `),Pu(1,`span`),XD(2),rL(3,`translate`),Mv(),XD(4,`
            `)),n&2){let t=ND().$implicit;xC(),Ez(Gz(`badge rounded-pill health-`,t.status===`synced`?`success`:`secondary`)),xC(),Fv(`
                `,aL(3,4,`group.scenes.status.`+t.status),`
              `)}}function Mt(n,d){if(n&1&&(XD(0),rL(1,`date`)),n&2){let t=ND().$implicit;Fv(`
              `,sL(1,1,t.lastCheck*1e3,`dd/MM HH:mm`),`
            `)}}function kt(n,d){if(n&1&&XD(0),n&2){let t=d;QD(`
              `,t.used,` / `,t.total??`?`,`
            `)}}function Ot(n,d){if(n&1&&(XD(0,`
              `),Pu(1,`span`),XD(2),rL(3,`healthLabel`),rL(4,`translate`),Mv(),XD(5,`
            `)),n&2){let t=d,o=ND(2);xC(),Ez(Gz(`badge rounded-pill health-`,o.healthTone(t))),xC(),Lv(aL(4,6,aL(3,4,t)))}}function Tt(n,d){if(n&1&&(XD(0,`
        `),Pu(1,`tr`),XD(2,`
          `),Pu(3,`td`),XD(4),Mv(),XD(5,`
          `),Pu(6,`td`),XD(7),Pu(8,`span`,4),XD(9),Mv(),XD(10,`
          `),Mv(),XD(11,`
          `),Pu(12,`td`,5),XD(13),Mv(),XD(14,`
          `),Pu(15,`td`,6),XD(16),Mv(),XD(17,`
          `),Pu(18,`td`),XD(19,`
            `),DD(20,yt,5,3)(21,Et,4,1)(22,It,5,6),Mv(),XD(23,`
          `),Pu(24,`td`,7),XD(25,`
            `),DD(26,Mt,2,4),Mv(),XD(27,`
          `),Pu(28,`td`,8),rL(29,`translate`),XD(30,`
            `),DD(31,kt,1,2),Mv(),XD(32,`
          `),Pu(33,`td`),XD(34,`
            `),DD(35,Ot,6,8),Mv(),XD(36,`
        `),Mv(),XD(37,`
      `)),n&2){let t,o,l=d.$implicit,m=ND();xC(4),Lv(m.label(l)),xC(3),Fv(`
            `,m.endpoint(l)?.model||l.name,`
            `),xC(2),Lv(l.nwkId),xC(4),Lv(l.endpoint),xC(3),Lv(m.state(l)),xC(4),ID(l.capability===`fallback`?20:l.status===`failed`?21:22),xC(6),ID(l.lastCheck?26:-1),xC(2),xv(`title`,aL(29,10,`group.scenes.slots.hint`)),xC(3),ID((t=l.sceneSlots)?31:-1,t),xC(4),ID((o=m.endpoint(l)?.health)?35:-1,o)}}function Nt(n,d){if(n&1&&(XD(0,`
              `),Pu(1,`span`),XD(2),rL(3,`healthLabel`),rL(4,`translate`),Mv(),XD(5,`
            `)),n&2){let t=d,o=ND(2);xC(),Ez(Gz(`badge rounded-pill health-`,o.healthTone(t))),xC(),Lv(aL(4,6,aL(3,4,t)))}}function Pt(n,d){if(n&1&&(XD(0,`
        `),Pu(1,`tr`),XD(2,`
          `),Pu(3,`td`),XD(4),Mv(),XD(5,`
          `),Pu(6,`td`),XD(7),Mv(),XD(8,`
          `),Pu(9,`td`,5),XD(10),Mv(),XD(11,`
          `),Pu(12,`td`,11),XD(13,`
            `),Pu(14,`span`,9),XD(15),rL(16,`translate`),Mv(),XD(17,`
          `),Mv(),XD(18,`
          `),Pu(19,`td`),XD(20,`
            `),DD(21,Nt,6,8),Mv(),XD(22,`
        `),Mv(),XD(23,`
      `)),n&2){let t,o=d.$implicit,l=ND();xC(4),Lv(l.label(o)),xC(3),Lv(l.endpoint(o)?.model||o.name),xC(3),Lv(o.endpoint),xC(5),Lv(aL(16,5,`group.scenes.missing`)),xC(6),ID((t=l.endpoint(o)?.health)?21:-1,t)}}function Gt(n,d){n&1&&(XD(0,`
  `),Pu(1,`p`,12),XD(2),rL(3,`translate`),Mv(),XD(4,`
`)),n&2&&(xC(2),Lv(aL(3,1,`group.scenes.state.hint`)))}var Bt=[`timeout`,`interrupted`,`absent`,`89`];var Se=(()=>{class n{translate;scene;endpoints=/* @__PURE__ */ new Map;showHint=!0;healthTone=dD;constructor(t){this.translate=t}endpoint(t){return this.endpoints.get(R(t.ieee,t.endpoint))}label(t){return be(t,this.endpoints)}problem(t){return t.status!==`failed`?null:Bt.includes(t.error??``)?this.translate.instant(`group.scenes.failed.`+t.error):this.translate.instant(`group.scenes.failed.code`,{code:t.error})}state(t){let o=t.snapshot;return o&&(o.lift!==void 0||o.tilt!==void 0)?this.position(o):!o||o.onOff===null&&o.level===null?this.translate.instant(t.capability===`fallback`?`group.scenes.direct.unknown`:`group.scenes.state.unknown`):o.onOff===0?this.translate.instant(`group.scenes.direct.off`):o.level===null?this.translate.instant(`group.scenes.direct.on`):this.translate.instant(`group.scenes.direct.level`,{percent:Math.round(o.level*100/254)})}position(t){return[t.lift!==void 0?[`group.scenes.direct.lift`,t.lift]:null,t.tilt!==void 0?[`group.scenes.direct.tilt`,t.tilt]:null].filter(m=>m!==null).map(([m,S])=>this.translate.instant(m,{percent:S})).join(` · `)}static ɵfac=function(o){return new(o||n)(He(no))};static ɵcmp=$u({type:n,selectors:[[`app-scene-members`]],inputs:{scene:`scene`,endpoints:`endpoints`,showHint:`showHint`},standalone:!1,decls:62,vars:47,consts:[[1,`hint`,`mb-1`],[1,`table-responsive`],[1,`table`,`table-sm`,`align-middle`,`mb-1`],[3,`title`],[1,`hint`,`font-monospace`],[1,`font-monospace`],[1,`state`],[1,`text-nowrap`],[1,`text-nowrap`,3,`title`],[1,`hint`],[1,`badge`,`rounded-pill`,`health-warning`],[`colspan`,`4`],[1,`hint`,`mb-0`]],template:function(o,l){o&1&&(Pu(0,`p`,0),XD(1),rL(2,`date`),rL(3,`translate`),rL(4,`date`),rL(5,`translate`),DD(6,St,3,9)(7,wt,2,3),Mv(),XD(8,`

`),Pu(9,`div`,1),XD(10,`
  `),Pu(11,`table`,2),XD(12,`
    `),Pu(13,`thead`),XD(14,`
      `),Pu(15,`tr`),XD(16,`
        `),Pu(17,`th`),XD(18),rL(19,`translate`),Mv(),XD(20,`
        `),Pu(21,`th`),XD(22),rL(23,`translate`),Mv(),XD(24,`
        `),Pu(25,`th`),XD(26),rL(27,`translate`),Mv(),XD(28,`
        `),Pu(29,`th`),XD(30),rL(31,`translate`),Mv(),XD(32,`
        `),Pu(33,`th`),XD(34),rL(35,`translate`),Mv(),XD(36,`
        `),Pu(37,`th`),XD(38),rL(39,`translate`),Mv(),XD(40,`
        `),Pu(41,`th`,3),rL(42,`translate`),XD(43),rL(44,`translate`),Mv(),XD(45,`
        `),Pu(46,`th`),XD(47),rL(48,`translate`),Mv(),XD(49,`
      `),Mv(),XD(50,`
    `),Mv(),XD(51,`
    `),Pu(52,`tbody`),XD(53,`
      `),TD(54,Tt,38,12,null,null,et),TD(56,Pt,24,7,null,null,et),Mv(),XD(58,`
  `),Mv(),XD(59,`
`),Mv(),XD(60,`
`),DD(61,Gt,5,3)),o&2&&(xC(),QD(`
  `,sL(3,16,l.scene.discovered?`group.scenes.info.found`:`group.scenes.info.created`,Kz(43,Ie,sL(2,13,l.scene.createdAt*1e3,`dd/MM/yyyy HH:mm`))),`
  \xB7
  `,sL(5,22,`group.scenes.info.changed`,Kz(45,Ie,sL(4,19,l.scene.updatedAt*1e3,`dd/MM/yyyy HH:mm`))),`
  \xB7
  `),xC(5),ID(l.scene.lastRecalled?6:7),xC(12),Lv(aL(19,25,`group.page.col.widget`)),xC(4),Lv(aL(23,27,`group.page.col.device`)),xC(4),Lv(aL(27,29,`group.page.col.ep`)),xC(4),Lv(aL(31,31,`group.scenes.col.state`)),xC(4),Lv(aL(35,33,`group.scenes.col.status`)),xC(4),Lv(aL(39,35,`group.scenes.col.check`)),xC(3),xv(`title`,aL(42,37,`group.scenes.slots.hint`)),xC(2),Lv(aL(44,39,`group.scenes.col.slots`)),xC(4),Lv(aL(48,41,`group.page.col.health`)),xC(7),AD(l.scene.members),xC(2),AD(l.scene.missing),xC(5),ID(l.showHint?61:-1))},dependencies:[T1,ZJ,cD],styles:[`.hint[_ngcontent-%COMP%]{display:block;font-size:.8125rem;font-weight:400;color:var(--%NS%bs-secondary-color)}.state[_ngcontent-%COMP%]:first-letter{text-transform:uppercase}table[_ngcontent-%COMP%], td[_ngcontent-%COMP%], th[_ngcontent-%COMP%]{background-color:transparent}`],changeDetection:1})}return n})();var Oe=n=>({count:n});var Te=n=>({name:n});var Vt=(n,d)=>({found:n,members:d});var at=n=>({names:n});var Ft=(n,d)=>({id:n,name:d});var Dt=(n,d,t)=>({id:n,name:d,reason:t});var At=n=>({id:n});var Lt=(n,d)=>d.sceneId;function Rt(n,d){n&1&&(XD(0,`
                `),Qu(1,`i`,9),XD(2,`
              `))}function Wt(n,d){if(n&1){let t=iz();XD(0,`
            `),Pu(1,`button`,8),rL(2,`translate`),tp(`click`,function(){Wk(t);let l=ND(3);return $k(l.scan())}),XD(3,`
              `),DD(4,Rt,3,0),XD(5),rL(6,`translate`),Mv(),XD(7,`
          `)}if(n&2){let t=ND(3);xC(),xv(`title`,aL(2,4,`group.scenes.scan.hint`))(`disabled`,t.busy||t.scanning),xC(3),ID(t.scanning?4:-1),xC(),Fv(`
              `,aL(6,6,t.scanning?`group.scenes.scan.running`:`group.scenes.scan`),`
            `)}}function jt(n,d){if(n&1&&(XD(0,`
        `),Pu(1,`span`,6),XD(2,`
          `),Pu(3,`span`,7),XD(4),rL(5,`translate`),Mv(),XD(6,`
          `),DD(7,Wt,8,8),Mv(),XD(8,`
      `)),n&2){let t=ND(2);xC(4),Lv(sL(5,2,`group.scenes.count`,Kz(5,Oe,t.view.scenes.length))),xC(3),ID(t.view.capable?7:-1)}}function Ht(n,d){n&1&&(XD(0,`
        `),Pu(1,`p`,10),XD(2),rL(3,`translate`),Mv(),XD(4,`
      `)),n&2&&(xC(2),Lv(aL(3,1,`group.scenes.restart`)))}function zt(n,d){n&1&&(XD(0,`
        `),Pu(1,`p`,10),Qu(2,`i`,11),XD(3),rL(4,`translate`),Mv(),XD(5,`
      `)),n&2&&(xC(3),Lv(aL(4,1,`group.page.loading`)))}function $t(n,d){if(n&1&&(XD(0,`
        `),Pu(1,`p`,10),XD(2),rL(3,`translate`),Mv(),XD(4,`
      `)),n&2){let t=ND(2);xC(2),Lv(sL(3,1,`group.scenes.notcapable`,Kz(4,Te,t.view.groupName)))}}function Ut(n,d){if(n&1&&(XD(0),rL(1,`translate`)),n&2){let t=ND(4);Fv(`
              `,sL(1,1,`group.scenes.scan.noanswer`,Kz(4,at,t.view.scan.noAnswer.join(`, `))),`
            `)}}function qt(n,d){if(n&1&&(XD(0,`
          `),Pu(1,`p`,12),XD(2),rL(3,`translate`),DD(4,Ut,2,6),Mv(),XD(5,`
        `)),n&2){let t=ND(3);xC(2),Fv(`
            `,sL(3,2,`group.scenes.scan.result`,Xz(5,Vt,t.view.scan.found,t.view.scan.members)),`
            `),xC(2),ID(t.view.scan.noAnswer.length?4:-1)}}function Kt(n,d){if(n&1&&(XD(0,`
          `),Pu(1,`p`,12),XD(2,`
            `),Qu(3,`i`,9),XD(4),rL(5,`translate`),Mv(),XD(6,`
        `)),n&2){let t=ND(3);xC(4),Fv(`
            `,sL(5,1,`group.scenes.check.running`,Xz(4,Ft,t.view.scan?.capture?.sceneId,t.view.scan?.capture?.name)),`
          `)}}function Zt(n,d){if(n&1&&(XD(0,`
          `),Pu(1,`div`,13),XD(2),rL(3,`translate`),Mv(),XD(4,`
        `)),n&2){let t=ND(3);xC(2),Fv(`
            `,sL(3,1,`group.scenes.check.refused`,Yz(4,Dt,t.view.scan?.capture?.sceneId,t.view.scan?.capture?.name,t.refusal)),`
          `)}}function Xt(n,d){n&1&&(XD(0,`
                        `),Pu(1,`span`,7),XD(2),rL(3,`translate`),Mv(),XD(4,`
                      `)),n&2&&(xC(2),Lv(aL(3,1,`group.scenes.discovered`)))}function Jt(n,d){if(n&1&&(XD(0,`
                        `),Pu(1,`span`,25),XD(2),Mv(),XD(3,`
                      `)),n&2){let t=ND().$implicit;xC(2),Lv(t.comment)}}function Yt(n,d){n&1&&(XD(0),rL(1,`translate`)),n&2&&Fv(`
                        `,aL(1,1,`group.scenes.transition.unknown`),`
                      `)}function Qt(n,d){if(n&1&&(XD(0),rL(1,`translate`)),n&2){let t=ND().$implicit;Fv(`
                        `,sL(1,1,`group.scenes.seconds`,Kz(4,Oe,t.transitionTime)),`
                      `)}}function en(n,d){if(n&1&&(XD(0,`
                        `),Pu(1,`span`,7),XD(2),rL(3,`translate`),Mv(),XD(4,`
                      `)),n&2){let t=ND().$implicit;xC(2),Lv(sL(3,1,`group.scenes.missing.short`,Kz(4,Oe,t.missing.length)))}}function tn(n,d){if(n&1){let t=iz();XD(0,`
                          `),Pu(1,`button`,23),tp(`click`,function(){Wk(t);let l=ND().$implicit,m=ND(4);return $k(m.retry(l))}),XD(2),rL(3,`translate`),Mv(),XD(4,`
                        `)}if(n&2){let t=ND(5);xC(),xv(`disabled`,t.busy),xC(),Fv(`
                            `,aL(3,2,`group.scenes.retry`),`
                          `)}}function nn(n,d){if(n&1){let t=iz();XD(0,`
                    `),Pu(1,`tr`),XD(2,`
                      `),Pu(3,`td`,26),XD(4,`
                        `),Pu(5,`div`,27),XD(6,`
                          `),Pu(7,`input`,28),rL(8,`translate`),MO(),rI(`ngModelChange`,function(l){Wk(t);let m=ND(5);return jz(m.editing.name,l)||(m.editing.name=l),$k(l)}),Mv(),XD(9,`
                          `),Pu(10,`input`,29),rL(11,`translate`),rL(12,`translate`),MO(),rI(`ngModelChange`,function(l){Wk(t);let m=ND(5);return jz(m.editing.comment,l)||(m.editing.comment=l),$k(l)}),Mv(),XD(13,`
                          `),Qu(14,`app-scene-device-picker`,30),rL(15,`translate`),XD(16,`
                          `),Pu(17,`span`,31),XD(18,`
                            `),Pu(19,`button`,32),tp(`click`,function(){Wk(t);let l=ND(5);return $k(l.closeForms())}),XD(20),rL(21,`translate`),Mv(),XD(22,`
                            `),Pu(23,`button`,33),tp(`click`,function(){Wk(t);let l=ND(5);return $k(l.edit())}),XD(24),rL(25,`translate`),Mv(),XD(26,`
                          `),Mv(),XD(27,`
                        `),Mv(),XD(28,`
                      `),Mv(),XD(29,`
                    `),Mv(),XD(30,`
                  `)}if(n&2){let t=ND(5);xC(7),iI(`ngModel`,t.editing.name),xv(`maxlength`,t.maxNameLength),Yu(`aria-label`,aL(8,14,`group.scenes.new.name`)),RO(),xC(3),iI(`ngModel`,t.editing.comment),xv(`maxlength`,t.maxCommentLength)(`placeholder`,aL(11,16,`group.scenes.comment`)),Yu(`aria-label`,aL(12,18,`group.scenes.comment`)),RO(),xC(4),xv(`devices`,t.editing.scene.members)(`leftOut`,t.editing.leftOut)(`endpoints`,t.endpoints)(`hint`,aL(15,20,`group.scenes.devices.out`)),xC(6),Fv(`
                              `,aL(21,22,`group.page.cancel`),`
                            `),xC(3),xv(`disabled`,t.busy||!t.editing.name.trim()||!t.hasNative(t.editing.scene.members,t.editing.leftOut)),xC(),Fv(`
                              `,aL(25,24,`group.scenes.save`),`
                            `)}}function on(n,d){if(n&1){let t=iz();XD(0,`
                    `),Pu(1,`tr`),XD(2,`
                      `),Pu(3,`td`,26),XD(4,`
                        `),Pu(5,`div`,34),XD(6,`
                          `),Pu(7,`span`),XD(8),rL(9,`translate`),Mv(),XD(10,`
                          `),Pu(11,`label`,35),XD(12),rL(13,`translate`),Pu(14,`input`,36),MO(),rI(`ngModelChange`,function(l){Wk(t);let m=ND(5);return jz(m.recapturing.transition,l)||(m.recapturing.transition=l),$k(l)}),Mv(),XD(15,`
                          `),Mv(),XD(16,`
                          `),Qu(17,`app-scene-device-picker`,30),rL(18,`translate`),XD(19,`
                          `),Pu(20,`span`,31),XD(21,`
                            `),Pu(22,`button`,32),tp(`click`,function(){Wk(t);let l=ND(5);return $k(l.closeForms())}),XD(23),rL(24,`translate`),Mv(),XD(25,`
                            `),Pu(26,`button`,33),tp(`click`,function(){Wk(t);let l=ND(5);return $k(l.recapture())}),XD(27),rL(28,`translate`),Mv(),XD(29,`
                          `),Mv(),XD(30,`
                        `),Mv(),XD(31,`
                      `),Mv(),XD(32,`
                    `),Mv(),XD(33,`
                  `)}if(n&2){let t=ND().$implicit,o=ND(4);xC(8),Lv(sL(9,11,`group.scenes.recapture.confirm`,Kz(22,Te,t.name))),xC(4),Fv(`
                            `,aL(13,14,`group.scenes.new.transition`),`
                            `),xC(2),xv(`max`,o.maxTransition),iI(`ngModel`,o.recapturing.transition),RO(),xC(3),xv(`devices`,o.view.members)(`leftOut`,o.recapturing.leftOut)(`endpoints`,o.endpoints)(`hint`,aL(18,16,`group.scenes.devices.out`)),xC(6),Fv(`
                              `,aL(24,18,`group.page.cancel`),`
                            `),xC(3),xv(`disabled`,o.busy||!o.validTransition(o.recapturing.transition)||!o.hasNative(o.view.members,o.recapturing.leftOut)),xC(),Fv(`
                              `,aL(28,20,`group.scenes.recapture.yes`),`
                            `)}}function an(n,d){if(n&1){let t=iz();XD(0,`
                    `),Pu(1,`tr`),XD(2,`
                      `),Pu(3,`td`,26),XD(4,`
                        `),Pu(5,`div`,37),XD(6,`
                          `),Pu(7,`span`),XD(8),rL(9,`translate`),Mv(),XD(10,`
                          `),Pu(11,`span`,31),XD(12,`
                            `),Pu(13,`button`,32),tp(`click`,function(){Wk(t);let l=ND(5);return $k(l.closeForms())}),XD(14),rL(15,`translate`),Mv(),XD(16,`
                            `),Pu(17,`button`,38),tp(`click`,function(){Wk(t);let l=ND(5);return $k(l.delete())}),XD(18),rL(19,`translate`),Mv(),XD(20,`
                          `),Mv(),XD(21,`
                        `),Mv(),XD(22,`
                      `),Mv(),XD(23,`
                    `),Mv(),XD(24,`
                  `)}if(n&2){let t=ND().$implicit,o=ND(4);xC(8),Lv(sL(9,4,`group.scenes.delete.confirm`,Kz(11,Te,t.name))),xC(6),Fv(`
                              `,aL(15,7,`group.page.cancel`),`
                            `),xC(3),xv(`disabled`,o.busy),xC(),Fv(`
                              `,aL(19,9,`group.scenes.delete.yes`),`
                            `)}}function rn(n,d){if(n&1&&(XD(0,`
                    `),Pu(1,`tr`,39),XD(2,`
                      `),Pu(3,`td`,26),XD(4,`
                        `),Qu(5,`app-scene-members`,40),XD(6,`
                      `),Mv(),XD(7,`
                    `),Mv(),XD(8,`
                  `)),n&2){let t=ND().$implicit,o=ND(4);xC(5),xv(`scene`,t)(`endpoints`,o.endpoints)}}function ln(n,d){if(n&1){let t=iz();XD(0,`
                  `),Pu(1,`tr`,17),XD(2,`
                    `),Pu(3,`td`),XD(4,`
                      `),Pu(5,`button`,18),tp(`click`,function(){let l=Wk(t).$implicit,m=ND(4);return $k(m.toggle(l))}),XD(6,`
                        `),Qu(7,`i`,19),XD(8,`
                        `),Pu(9,`b`),XD(10),Mv(),XD(11,`
                      `),Mv(),XD(12,`
                      `),Pu(13,`span`,20),XD(14),rL(15,`translate`),Mv(),XD(16,`
                      `),DD(17,Xt,5,3),DD(18,Jt,4,1),Mv(),XD(19,`
                    `),Pu(20,`td`),XD(21,`
                      `),DD(22,Yt,2,3)(23,Qt,2,6),Mv(),XD(24,`
                    `),Pu(25,`td`),XD(26,`
                      `),Pu(27,`span`),XD(28),Mv(),XD(29,`
                      `),DD(30,en,5,6),Mv(),XD(31,`
                    `),Pu(32,`td`),XD(33,`
                      `),Pu(34,`div`,21),XD(35,`
                        `),Pu(36,`button`,22),tp(`click`,function(){let l=Wk(t).$implicit,m=ND(4);return $k(m.recall(l))}),XD(37),rL(38,`translate`),Mv(),XD(39,`
                        `),Pu(40,`button`,23),tp(`click`,function(){let l=Wk(t).$implicit,m=ND(4);return $k(m.startRecapture(l))}),XD(41),rL(42,`translate`),Mv(),XD(43,`
                        `),DD(44,tn,5,4),Pu(45,`button`,23),tp(`click`,function(){let l=Wk(t).$implicit,m=ND(4);return $k(m.startEdit(l))}),XD(46),rL(47,`translate`),Mv(),XD(48,`
                        `),Pu(49,`button`,24),tp(`click`,function(){let l=Wk(t).$implicit,m=ND(4);return $k(m.startDelete(l))}),XD(50),rL(51,`translate`),Mv(),XD(52,`
                      `),Mv(),XD(53,`
                    `),Mv(),XD(54,`
                  `),Mv(),XD(55,`

                  `),DD(56,nn,31,26),DD(57,on,34,24),DD(58,an,25,13),DD(59,rn,9,2)}if(n&2){let t=d.$implicit,o=ND(4);xC(),xv(`id`,`scene-`+t.sceneId),xC(4),Yu(`aria-expanded`,o.expanded.has(t.sceneId)),xC(2),UD(`fa-chevron-right`,!o.expanded.has(t.sceneId))(`fa-chevron-down`,o.expanded.has(t.sceneId)),xC(3),Lv(t.name),xC(4),Lv(sL(15,30,`group.scenes.id`,Kz(41,At,t.sceneId))),xC(3),ID(t.discovered?17:-1),xC(),ID(t.comment?18:-1),xC(4),ID(t.transitionTime===null?22:23),xC(5),Ez(Gz(`badge rounded-pill health-`,o.tone(t))),xC(),QD(`
                        `,t.synced,` / `,t.native,`
                      `),xC(2),ID(t.missing.length?30:-1),xC(6),xv(`disabled`,o.busy),xC(),Fv(`
                          `,aL(38,33,`group.scenes.test`),`
                        `),xC(3),xv(`disabled`,o.busy),xC(),Fv(`
                          `,aL(42,35,`group.scenes.recapture`),`
                        `),xC(3),ID(o.hasFailed(t)?44:-1),xC(),xv(`disabled`,o.busy),xC(),Fv(`
                          `,aL(47,37,`group.scenes.edit`),`
                        `),xC(3),xv(`disabled`,o.busy),xC(),Fv(`
                          `,aL(51,39,`group.scenes.delete`),`
                        `),xC(6),ID(o.editing?.scene.sceneId===t.sceneId?56:-1),xC(),ID(o.recapturing?.sceneId===t.sceneId?57:-1),xC(),ID(o.deleting===t.sceneId?58:-1),xC(),ID(o.expanded.has(t.sceneId)?59:-1)}}function sn(n,d){if(n&1&&(XD(0,`
          `),Pu(1,`div`,14),XD(2,`
            `),Pu(3,`table`,15),XD(4,`
              `),Pu(5,`thead`),XD(6,`
                `),Pu(7,`tr`),XD(8,`
                  `),Pu(9,`th`),XD(10),rL(11,`translate`),Mv(),XD(12,`
                  `),Pu(13,`th`),XD(14),rL(15,`translate`),Mv(),XD(16,`
                  `),Pu(17,`th`),XD(18),rL(19,`translate`),Mv(),XD(20,`
                  `),Pu(21,`th`),XD(22,`
                    `),Pu(23,`span`,16),XD(24),rL(25,`translate`),Mv(),XD(26,`
                  `),Mv(),XD(27,`
                `),Mv(),XD(28,`
              `),Mv(),XD(29,`
              `),Pu(30,`tbody`),XD(31,`
                `),TD(32,ln,60,43,null,null,Lt),Mv(),XD(34,`
            `),Mv(),XD(35,`
          `),Mv(),XD(36,`
        `)),n&2){let t=ND(3);xC(10),Lv(aL(11,4,`group.scenes.col.scene`)),xC(4),Lv(aL(15,6,`group.scenes.col.transition`)),xC(4),Lv(aL(19,8,`group.scenes.col.lights`)),xC(6),Lv(aL(25,10,`group.scenes.col.actions`)),xC(8),AD(t.view.scenes)}}function dn(n,d){n&1&&(XD(0,`
          `),Pu(1,`p`,10),XD(2),rL(3,`translate`),Mv(),XD(4,`
        `)),n&2&&(xC(2),Lv(aL(3,1,`group.scenes.none`)))}function cn(n,d){if(n&1&&(XD(0,`
          `),Pu(1,`p`,41),XD(2),rL(3,`translate`),Mv(),XD(4,`
        `)),n&2){let t=ND(3);xC(2),Fv(`
            `,sL(3,1,`group.scenes.directmembers`,Kz(4,at,t.directMembers.join(`, `))),`
          `)}}function pn(n,d){if(n&1){let t=iz();XD(0,`
          `),Pu(1,`div`,42),XD(2,`
            `),Pu(3,`h3`,2),XD(4),rL(5,`translate`),Mv(),XD(6,`
            `),Pu(7,`span`,7),XD(8),rL(9,`translate`),Mv(),XD(10,`
            `),Qu(11,`app-scene-device-picker`,43),XD(12,`
            `),Pu(13,`div`,44),XD(14,`
              `),Pu(15,`div`,45),XD(16,`
                `),Pu(17,`label`,46),XD(18),rL(19,`translate`),Mv(),XD(20,`
                `),Pu(21,`input`,47),MO(),rI(`ngModelChange`,function(l){Wk(t);let m=ND(3);return jz(m.newName,l)||(m.newName=l),$k(l)}),Mv(),XD(22,`
              `),Mv(),XD(23,`
              `),Pu(24,`div`,48),XD(25,`
                `),Pu(26,`label`,49),XD(27),rL(28,`translate`),Mv(),XD(29,`
                `),Pu(30,`input`,50),MO(),rI(`ngModelChange`,function(l){Wk(t);let m=ND(3);return jz(m.newSceneId,l)||(m.newSceneId=l),$k(l)}),Mv(),XD(31,`
              `),Mv(),XD(32,`
              `),Pu(33,`div`,51),XD(34,`
                `),Pu(35,`label`,52),XD(36),rL(37,`translate`),Mv(),XD(38,`
                `),Pu(39,`input`,53),MO(),rI(`ngModelChange`,function(l){Wk(t);let m=ND(3);return jz(m.newTransition,l)||(m.newTransition=l),$k(l)}),Mv(),XD(40,`
              `),Mv(),XD(41,`
              `),Pu(42,`div`,54),XD(43,`
                `),Pu(44,`label`,55),XD(45),rL(46,`translate`),Mv(),XD(47,`
                `),Pu(48,`input`,56),MO(),rI(`ngModelChange`,function(l){Wk(t);let m=ND(3);return jz(m.newComment,l)||(m.newComment=l),$k(l)}),Mv(),XD(49,`
              `),Mv(),XD(50,`
              `),Pu(51,`button`,33),tp(`click`,function(){Wk(t);let l=ND(3);return $k(l.create())}),XD(52),rL(53,`translate`),Mv(),XD(54,`
            `),Mv(),XD(55,`
            `),Pu(56,`span`,57),XD(57),rL(58,`translate`),rL(59,`translate`),Mv(),XD(60,`
          `),Mv(),XD(61,`
        `)}if(n&2){let t=ND(3);xC(4),Lv(aL(5,22,`group.scenes.new`)),xC(4),Lv(aL(9,24,`group.scenes.new.hint`)),xC(3),xv(`devices`,t.view.members)(`leftOut`,t.newLeftOut)(`endpoints`,t.endpoints),xC(7),Lv(aL(19,26,`group.scenes.new.name`)),xC(3),iI(`ngModel`,t.newName),xv(`maxlength`,t.maxNameLength),RO(),xC(6),Lv(aL(28,28,`group.scenes.new.id`)),xC(3),UD(`is-invalid`,!t.validSceneId),iI(`ngModel`,t.newSceneId),RO(),xC(6),Lv(aL(37,30,`group.scenes.new.transition`)),xC(3),xv(`max`,t.maxTransition),iI(`ngModel`,t.newTransition),RO(),xC(6),Lv(aL(46,32,`group.scenes.comment`)),xC(3),iI(`ngModel`,t.newComment),xv(`maxlength`,t.maxCommentLength),RO(),xC(3),xv(`disabled`,t.busy||t.checking||!t.canCreate),xC(),Fv(`
                `,aL(53,34,`group.scenes.new.capture`),`
              `),xC(5),QD(`
              `,aL(58,36,`group.scenes.new.id`),`: `,aL(59,38,`group.scenes.new.id.hint`),`
            `)}}function mn(n,d){if(n&1&&(XD(0,`
        `),DD(1,qt,6,8),DD(2,Kt,7,7)(3,Zt,5,8),DD(4,sn,37,12)(5,dn,5,3),DD(6,cn,5,6),DD(7,pn,62,40)),n&2){let t=ND(2);xC(),ID(t.view.scan&&!t.view.scan.running?1:-1),xC(),ID(t.checking?2:t.refusal?3:-1),xC(2),ID(t.view.scenes.length?4:5),xC(2),ID(t.directMembers.length?6:-1),xC(),ID(t.view.capable?7:-1)}}function _n(n,d){if(n&1){let t=iz();XD(0,`
  `),Pu(1,`div`,0),XD(2,`
    `),Pu(3,`div`,1),XD(4,`
      `),Pu(5,`h2`,2),XD(6,`
        `),Pu(7,`button`,3),tp(`click`,function(){Wk(t);let l=ND();return $k(l.toggleCollapsed())}),XD(8,`
          `),Qu(9,`i`,4),XD(10),rL(11,`translate`),Mv(),XD(12,`
      `),Mv(),XD(13,`
      `),DD(14,jt,9,7),Mv(),XD(15,`

    `),Pu(16,`div`,5),XD(17,`
      `),DD(18,Ht,5,3)(19,zt,6,3)(20,$t,5,6)(21,mn,8,5),Mv(),XD(22,`
  `),Mv(),XD(23,`
`)}if(n&2){let t=ND();xC(3),UD(`folded`,t.collapsed),xC(4),Yu(`aria-expanded`,!t.collapsed),xC(2),UD(`fa-chevron-right`,t.collapsed)(`fa-chevron-down`,!t.collapsed),xC(),Fv(`
          `,aL(11,11,`group.scenes.title`),`
        `),xC(4),ID(t.view?14:-1),xC(2),xv(`hidden`,t.collapsed),xC(2),ID(t.restartNeeded?18:t.view?!t.view.capable&&!t.view.scenes.length?20:21:19)}}var Me=1;var nt=65534;var un=200;var xn=32;var gn=/^[0-9a-f]{1,2}$/i;var it=`scenes`;var rt=(()=>{class n extends p{apiService;toastr;translate;groupId;revision;enabled=!1;endpoints=/* @__PURE__ */ new Map;focusScene=null;changed=new rn$1;maxNameLength=xn;maxCommentLength=un;maxTransition=nt;tone=fe;collapsed=xe(it);restartNeeded=!1;view=null;busy=!1;newName=``;newTransition=Me;newSceneId=``;newComment=``;newLeftOut=/* @__PURE__ */ new Set;expanded=/* @__PURE__ */ new Set;editing=null;recapturing=null;deleting=null;reads=new Be;poll=null;scrollTo=null;constructor(t,o,l){super(),this.apiService=t,this.toastr=o,this.translate=l}ngOnInit(){this.subs.sink=this.reads.pipe(At$1(t=>this.apiService.getGroupScenes(t).pipe($(o=>({id:t,view:o})),X(o=>ge$1({id:t,error:o}))))).subscribe(t=>this.onRead(t)),this.read()}ngOnChanges(t){t.groupId&&(this.view=null,this.closeForms(),this.expanded.clear(),this.newLeftOut=/* @__PURE__ */ new Set),(t.groupId||t.focusScene)&&this.focusScene?.groupId===this.groupId&&(this.collapsed=!1,this.expanded.add(this.focusScene.sceneId),this.scrollTo=this.focusScene.sceneId),this.read()}ngOnDestroy(){this.poll?.unsubscribe(),super.ngOnDestroy()}toggleCollapsed(){this.collapsed=!this.collapsed,ge(it,this.collapsed)}get scanning(){return!!this.view?.scan?.running}get checking(){return this.view?.scan?.capture?.state===`waiting`}get refusal(){let t=this.view?.scan?.capture;return t?.state===`refused`?le({error:{error:t.error}},this.translate):null}get directMembers(){return(this.view?.members||[]).filter(t=>t.capability===`fallback`).map(t=>t.name)}hasFailed(t){return t.members.some(o=>o.status===`failed`)}toggle(t){this.expanded.delete(t.sceneId)||this.expanded.add(t.sceneId)}get canCreate(){return!!this.view&&!!this.newName.trim()&&this.validTransition(this.newTransition)&&this.validSceneId&&this.hasNative(this.view.members,this.newLeftOut)}get validSceneId(){return!this.newSceneId.trim()||gn.test(this.newSceneId.trim())}hasNative(t,o){return t.some(l=>l.capability===`native`&&!o.has(R(l.ieee,l.endpoint)))}validTransition(t){return Number.isInteger(t)&&t>=0&&t<=nt}scan(){this.act(this.apiService.scanGroupScenes(this.groupId))}create(){let t=this.view;if(!t||!this.canCreate)return;let o=this.newSceneId.trim().toLowerCase().padStart(2,`0`),l=w({name:this.newName.trim(),transitionTime:this.newTransition,comment:this.newComment.trim(),members:this.kept(t.members,this.newLeftOut)},this.newSceneId.trim()?{sceneId:o}:{});this.act(this.apiService.createScene(this.groupId,l),()=>{this.newName=``,this.newTransition=Me,this.newSceneId=``,this.newComment=``,this.newLeftOut=/* @__PURE__ */ new Set})}recall(t){this.act(this.apiService.recallScene(this.groupId,t.sceneId),()=>this.toastr.success(this.translate.instant(`group.scenes.recalled`,{name:t.name})))}retry(t){this.act(this.apiService.retryScene(this.groupId,t.sceneId))}startRecapture(t){this.closeForms(),this.recapturing={sceneId:t.sceneId,transition:t.transitionTime??Me,leftOut:new Set(t.missing.map(o=>R(o.ieee,o.endpoint)))}}recapture(){if(!this.recapturing||!this.view)return;let{sceneId:t,transition:o,leftOut:l}=this.recapturing,m=this.kept(this.view.members,l);this.act(this.apiService.captureScene(this.groupId,t,{transitionTime:o,members:m}),()=>{this.recapturing=null})}startEdit(t){this.closeForms(),this.editing={scene:t,name:t.name,comment:t.comment,leftOut:/* @__PURE__ */ new Set}}edit(){if(!this.editing)return;let{scene:t,name:o,comment:l,leftOut:m}=this.editing,S={name:o.trim(),comment:l.trim(),members:this.kept(t.members,m)};this.act(this.apiService.editScene(this.groupId,t.sceneId,S),()=>{this.editing=null})}startDelete(t){this.closeForms(),this.deleting=t.sceneId}delete(){let t=this.deleting;t!==null&&this.act(this.apiService.deleteScene(this.groupId,t),()=>{this.deleting=null})}closeForms(){this.editing=null,this.recapturing=null,this.deleting=null}kept(t,o){return t.map(l=>R(l.ieee,l.endpoint)).filter(l=>!o.has(l))}act(t,o){this.busy=!0,this.subs.sink=t.subscribe({next:()=>{this.busy=!1,o?.(),this.read(),this.changed.emit()},error:l=>{this.busy=!1,this.showError(l)}})}read(){this.enabled&&this.groupId&&(this.poll?.unsubscribe(),this.poll=null,this.reads.next(this.groupId))}onRead({id:t,view:o,error:l}){if(t===this.groupId){if(l){this.view=null,l.error?.error===`SCENES_DISABLED`?this.restartNeeded=!0:this.showError(l);return}if(this.restartNeeded=!1,this.view=o??null,this.scrollTo){let m=this.scrollTo;this.scrollTo=null,setTimeout(()=>document.getElementById(`scene-`+m)?.scrollIntoView({block:`center`}))}o&&he(o)&&(this.poll=mn$1(2e3).subscribe(()=>this.read()))}}showError(t){this.toastr.error(le(t,this.translate),this.translate.instant(`api.global.error.notify`))}static ɵfac=function(o){return new(o||n)(He(ete),He(sx),He(no))};static ɵcmp=$u({type:n,selectors:[[`app-group-scenes`]],inputs:{groupId:`groupId`,revision:`revision`,enabled:`enabled`,endpoints:`endpoints`,focusScene:`focusScene`},outputs:{changed:`changed`},standalone:!1,features:[wD,Yr],decls:1,vars:1,consts:[[1,`editor-section`],[1,`section-title`],[1,`card-title`,`mb-0`],[`type`,`button`,`aria-controls`,`group-scenes`,1,`section-toggle`,3,`click`],[`aria-hidden`,`true`,1,`fa`],[`id`,`group-scenes`,3,`hidden`],[1,`title-side`],[1,`hint`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,`btn-sm`,3,`click`,`title`,`disabled`],[`aria-hidden`,`true`,1,`fa`,`fa-sync`,`fa-spin`,`me-1`],[1,`hint`,`mb-0`],[1,`fa`,`fa-sync`,`fa-spin`,`me-2`],[`role`,`status`,1,`hint`],[`role`,`alert`,1,`alert`,`alert-warning`,`py-2`],[1,`table-responsive`],[1,`table`,`table-sm`,`align-middle`,`mb-0`],[1,`visually-hidden`],[3,`id`],[`type`,`button`,1,`btn`,`btn-link`,`btn-sm`,`p-0`,`text-start`,`text-reset`,`text-decoration-none`,3,`click`],[`aria-hidden`,`true`,1,`fa`,`me-1`],[1,`hint`,`font-monospace`],[1,`scene-actions`],[`type`,`button`,1,`btn`,`btn-outline-primary`,`btn-sm`,3,`click`,`disabled`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,`btn-sm`,3,`click`,`disabled`],[`type`,`button`,1,`btn`,`btn-outline-danger`,`btn-sm`,3,`click`,`disabled`],[1,`hint`,`scene-comment`],[`colspan`,`4`],[1,`confirm-row`],[`type`,`text`,1,`form-control`,`form-control-sm`,`w-auto`,`flex-grow-1`,3,`ngModelChange`,`ngModel`,`maxlength`],[`type`,`text`,1,`form-control`,`form-control-sm`,`w-auto`,`flex-grow-1`,3,`ngModelChange`,`ngModel`,`maxlength`,`placeholder`],[3,`devices`,`leftOut`,`endpoints`,`hint`],[1,`d-flex`,`gap-2`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,`btn-sm`,3,`click`],[`type`,`button`,1,`btn`,`btn-primary`,`btn-sm`,3,`click`,`disabled`],[`role`,`alertdialog`,1,`confirm-row`],[1,`d-flex`,`gap-2`,`align-items-center`,`mb-0`],[`type`,`number`,`min`,`0`,`step`,`1`,1,`form-control`,`form-control-sm`,`transition-field`,3,`ngModelChange`,`max`,`ngModel`],[`role`,`alertdialog`,1,`confirm-row`,`danger`],[`type`,`button`,1,`btn`,`btn-danger`,`btn-sm`,3,`click`,`disabled`],[1,`scene-detail`],[3,`scene`,`endpoints`],[1,`hint`,`mt-2`,`mb-0`],[1,`new-scene`],[1,`new-scene-devices`,3,`devices`,`leftOut`,`endpoints`],[1,`new-scene-fields`],[1,`name`],[`for`,`sceneName`,1,`form-label`,`small`,`mb-1`],[`id`,`sceneName`,`type`,`text`,1,`form-control`,`form-control-sm`,3,`ngModelChange`,`ngModel`,`maxlength`],[1,`scene-id`],[`for`,`sceneId`,1,`form-label`,`small`,`mb-1`],[`id`,`sceneId`,`type`,`text`,`autocomplete`,`off`,`maxlength`,`2`,1,`form-control`,`form-control-sm`,`font-monospace`,3,`ngModelChange`,`ngModel`],[1,`transition`],[`for`,`sceneTransition`,1,`form-label`,`small`,`mb-1`],[`id`,`sceneTransition`,`type`,`number`,`min`,`0`,`step`,`1`,1,`form-control`,`form-control-sm`,3,`ngModelChange`,`max`,`ngModel`],[1,`comment`],[`for`,`sceneComment`,1,`form-label`,`small`,`mb-1`],[`id`,`sceneComment`,`type`,`text`,1,`form-control`,`form-control-sm`,3,`ngModelChange`,`ngModel`,`maxlength`],[1,`hint`,`mt-1`]],template:function(o,l){o&1&&DD(0,_n,24,13),o&2&&ID(l.enabled?0:-1)},dependencies:[yp,If,Zo,bf,gf,hf,bo,Qe,Se,ZJ],styles:[`.hint[_ngcontent-%COMP%]{display:block;font-size:.8125rem;font-weight:400;color:var(--%NS%bs-secondary-color)}.card-title[_ngcontent-%COMP%]{font-size:1rem;font-weight:600}.group-layout[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1rem;align-items:flex-start}.group-list[_ngcontent-%COMP%]{flex:1 1 18rem;max-width:100%;overflow:hidden}.group-editor[_ngcontent-%COMP%]{flex:999 1 34rem;min-width:0}.list-head[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:center;justify-content:space-between;padding:.75rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.list-search[_ngcontent-%COMP%]{padding:.625rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.group-item[_ngcontent-%COMP%]{display:flex;gap:.75rem;align-items:center;justify-content:space-between;width:100%;padding:.625rem 1rem;font:inherit;color:var(--%NS%bs-body-color);text-align:left;background:none;border:0;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.group-item[_ngcontent-%COMP%]:hover{background-color:var(--%NS%bs-tertiary-bg)}.group-item.active[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle);box-shadow:inset 3px 0 0 var(--%NS%bs-primary)}.min-w-0[_ngcontent-%COMP%]{min-width:0}.editor-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem 1rem;align-items:flex-end;padding:1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.editor-head[_ngcontent-%COMP%]   .name-input[_ngcontent-%COMP%]{max-width:24rem}.facts[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 2.5rem;margin:0;padding:.75rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.facts[_ngcontent-%COMP%]   dt[_ngcontent-%COMP%]{font-size:.75rem;font-weight:400;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]   dd[_ngcontent-%COMP%]{margin:0;font-weight:600}.editor-section[_ngcontent-%COMP%]{padding:1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.section-title[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:baseline;justify-content:space-between;margin-bottom:.5rem}.section-title.folded[_ngcontent-%COMP%]{margin-bottom:0}.section-toggle[_ngcontent-%COMP%]{display:inline-flex;gap:.5rem;align-items:baseline;padding:0;font:inherit;color:inherit;cursor:pointer;background:none;border:0}.section-toggle[_ngcontent-%COMP%]   i[_ngcontent-%COMP%]{width:.75rem;font-size:.75rem;color:var(--%NS%bs-secondary-color)}.title-side[_ngcontent-%COMP%]{display:flex;gap:.75rem;align-items:center}.scene-actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.25rem;justify-content:flex-end}.scene-detail[_ngcontent-%COMP%]   td[_ngcontent-%COMP%]{background-color:var(--%NS%bs-tertiary-bg)}.confirm-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 1rem;align-items:center;justify-content:space-between;margin-top:.5rem;padding:.625rem .875rem;font-size:.875rem;background-color:var(--%NS%bs-warning-bg-subtle);border:1px solid var(--%NS%bs-warning-border-subtle);border-radius:var(--%NS%bs-border-radius)}.confirm-row.danger[_ngcontent-%COMP%]{background-color:var(--%NS%bs-danger-bg-subtle);border-color:var(--%NS%bs-danger-border-subtle)}.transition-field[_ngcontent-%COMP%]{width:5.5rem}.new-scene[_ngcontent-%COMP%]{margin-top:.75rem;padding-top:.75rem;border-top:1px solid var(--%NS%bs-border-color-translucent)}app-scene-device-picker[_ngcontent-%COMP%]{flex:1 1 100%;min-width:0}app-scene-device-picker.new-scene-devices[_ngcontent-%COMP%]{display:block;margin-top:.5rem}.new-scene-fields[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem .75rem;align-items:flex-end;margin-top:.5rem}.new-scene-fields[_ngcontent-%COMP%]   .name[_ngcontent-%COMP%], .new-scene-fields[_ngcontent-%COMP%]   .comment[_ngcontent-%COMP%]{flex:1 1 12rem}.new-scene-fields[_ngcontent-%COMP%]   .scene-id[_ngcontent-%COMP%]{flex:0 0 9rem}.new-scene-fields[_ngcontent-%COMP%]   .transition[_ngcontent-%COMP%]{flex:0 0 7rem}`],changeDetection:1})}return n})();var Ne=n=>({count:n});var fn=n=>({id:n});var hn=(n,d)=>d.key;var bn=(n,d)=>d.group.groupId;function vn(n,d){n&1&&(XD(0,`
      `),Pu(1,`p`,7),XD(2),rL(3,`translate`),Mv(),XD(4,`
    `)),n&2&&(xC(2),Lv(aL(3,1,`group.scenes.overview.none`)))}function Sn(n,d){n&1&&(XD(0,`
      `),Pu(1,`p`,7),XD(2),rL(3,`translate`),Mv(),XD(4,`
    `)),n&2&&(xC(2),Lv(aL(3,1,`group.scenes.overview.nomatch`)))}function wn(n,d){if(n&1){let t=iz();XD(0,`
        `),Pu(1,`li`),XD(2,`
          `),Pu(3,`button`,8),tp(`click`,function(){let l=Wk(t).$implicit,m=ND();return $k(m.selectedKey=l.key)}),XD(4,`
            `),Pu(5,`span`,9),XD(6,`
              `),Pu(7,`b`,10),XD(8),Mv(),XD(9,`
              `),Pu(10,`span`,11),XD(11),rL(12,`translate`),Mv(),XD(13,`
            `),Mv(),XD(14,`
            `),Pu(15,`span`),XD(16),Mv(),XD(17,`
          `),Mv(),XD(18,`
        `),Mv(),XD(19,`
      `)}if(n&2){let t=d.$implicit,o=ND();xC(3),UD(`active`,o.selected?.key===t.key),Yu(`aria-current`,o.selected?.key===t.key?`true`:null),xC(5),Lv(t.name),xC(3),QD(`
                `,o.groupNames(t),` \xB7
                `,sL(12,11,`group.scenes.overview.devices`,Kz(14,Ne,t.devices)),`
              `),xC(4),Ez(Gz(`badge rounded-pill health-`,t.tone)),xC(),QD(``,t.synced,` / `,t.native)}}function yn(n,d){if(n&1){let t=iz();XD(0,`
          `),Pu(1,`button`,16),tp(`click`,function(){Wk(t);let l=ND(),m=ND();return $k(m.recallEverywhere(l))}),XD(2),rL(3,`translate`),Mv(),XD(4,`
        `)}if(n&2){let t=ND(),o=ND();xC(),xv(`disabled`,o.busy),xC(),Fv(`
            `,sL(3,2,`group.scenes.overview.testall`,Kz(5,Ne,t.scenes.length)),`
          `)}}function En(n,d){n&1&&(XD(0),rL(1,`translate`)),n&2&&Fv(`
                  `,aL(1,1,`group.scenes.transition.unknown`),`
                `)}function In(n,d){if(n&1&&(XD(0),rL(1,`translate`)),n&2){let t=ND().$implicit;Fv(`
                  `,sL(1,1,`group.scenes.seconds`,Kz(4,Ne,t.scene.transitionTime)),`
                `)}}function Mn(n,d){n&1&&(XD(0),rL(1,`translate`)),n&2&&Fv(`
                  \xB7 `,aL(1,1,`group.scenes.discovered`),`
                `)}function kn(n,d){if(n&1&&XD(0),n&2){let t=ND().$implicit;Fv(`
                  \xB7 `,t.scene.comment,`
                `)}}function On(n,d){if(n&1){let t=iz();XD(0,`
        `),Pu(1,`div`,17),XD(2,`
          `),Pu(3,`div`,18),XD(4,`
            `),Pu(5,`span`,9),XD(6,`
              `),Pu(7,`b`,10),XD(8),Mv(),XD(9,`
              `),Pu(10,`span`,11),XD(11,`
                `),Pu(12,`span`,19),XD(13),Mv(),XD(14,` \xB7
                `),Pu(15,`span`,19),XD(16),rL(17,`translate`),Mv(),XD(18),rL(19,`translate`),DD(20,En,2,3)(21,In,2,6),DD(22,Mn,2,3),DD(23,kn,1,1),Mv(),XD(24,`
            `),Mv(),XD(25,`
            `),Pu(26,`span`,20),XD(27,`
              `),Pu(28,`span`),XD(29),Mv(),XD(30,`
              `),Pu(31,`button`,21),tp(`click`,function(){let l=Wk(t).$implicit,m=ND(2);return $k(m.recall(l.scene))}),XD(32),rL(33,`translate`),Mv(),XD(34,`
              `),Pu(35,`button`,22),tp(`click`,function(){let l=Wk(t).$implicit,m=ND(2);return $k(m.openScene.emit({groupId:l.group.groupId,sceneId:l.scene.sceneId}))}),XD(36),rL(37,`translate`),Mv(),XD(38,`
            `),Mv(),XD(39,`
          `),Mv(),XD(40,`
          `),Qu(41,`app-scene-members`,23),XD(42,`
        `),Mv(),XD(43,`
      `)}if(n&2){let t=d.$implicit,o=ND(2);xC(8),Lv(t.group.groupName),xC(5),Lv(t.group.groupId),xC(3),Lv(sL(17,18,`group.scenes.id`,Kz(27,fn,t.scene.sceneId))),xC(2),Fv(`
                \xB7
                `,aL(19,21,`group.scenes.col.transition`),`
                `),xC(2),ID(t.scene.transitionTime===null?20:21),xC(2),ID(t.scene.discovered?22:-1),xC(),ID(t.scene.comment?23:-1),xC(5),Ez(Gz(`badge rounded-pill health-`,o.tone(t.scene))),xC(),QD(`
                `,t.scene.synced,` / `,t.scene.native,`
              `),xC(2),xv(`disabled`,o.busy),xC(),Fv(`
                `,aL(33,23,`group.scenes.test`),`
              `),xC(4),Fv(`
                `,aL(37,25,`group.scenes.overview.open`),`
              `),xC(5),xv(`scene`,t.scene)(`endpoints`,o.endpoints)(`showHint`,!1)}}function Tn(n,d){if(n&1&&(XD(0,`
    `),Pu(1,`section`,12),XD(2,`
      `),Pu(3,`div`,13),XD(4,`
        `),Pu(5,`h2`,14),XD(6),Mv(),XD(7,`
        `),DD(8,yn,5,7),Mv(),XD(9,`

      `),TD(10,On,44,29,null,null,bn),Pu(12,`p`,15),XD(13),rL(14,`translate`),Mv(),XD(15,`
    `),Mv(),XD(16,`
  `)),n&2){let t=d;xC(6),Lv(t.name),xC(2),ID(t.scenes.length>1?8:-1),xC(2),AD(t.scenes),xC(3),Lv(aL(14,3,`group.scenes.state.hint`))}}var lt=(()=>{class n extends p{apiService;toastr;translate;groups=[];endpoints=/* @__PURE__ */ new Map;changed=new rn$1;openScene=new rn$1;entries=[];search=``;selectedKey=null;busy=!1;tone=fe;constructor(t,o,l){super(),this.apiService=t,this.toastr=o,this.translate=l}ngOnChanges(){this.entries=this.toEntries()}get filteredEntries(){let t=this.search.trim().toLowerCase();return t?this.entries.filter(o=>this.matches(o,t)):this.entries}get selected(){let t=this.filteredEntries;return t.find(o=>o.key===this.selectedKey)??t[0]??null}groupNames(t){return t.scenes.map(({group:o})=>o.groupName).join(`, `)}recall(t){this.recallAll([t],t.name)}recallEverywhere(t){this.recallAll(t.scenes.map(({scene:o})=>o),t.name)}recallAll(t,o){this.busy=!0,this.subs.sink=Ls(t.map(l=>this.apiService.recallScene(l.groupId,l.sceneId))).subscribe({next:()=>{this.busy=!1,this.toastr.success(this.translate.instant(`group.scenes.recalled`,{name:o})),this.changed.emit()},error:l=>{this.busy=!1,this.toastr.error(le(l,this.translate),this.translate.instant(`api.global.error.notify`)),this.changed.emit()}})}toEntries(){let t=/* @__PURE__ */ new Map;return(this.groups||[]).forEach(o=>o.scenes.forEach(l=>{let m=l.name.toLowerCase(),S=t.get(m)??{key:m,name:l.name,scenes:[],devices:0,synced:0,native:0,tone:`success`};S.scenes.push({group:o,scene:l}),S.devices+=l.members.length,S.synced+=l.synced,S.native+=l.native,t.set(m,S)})),[...t.values()].map(o=>x(w({},o),{tone:this.entryTone(o)})).sort((o,l)=>o.name.localeCompare(l.name))}entryTone(t){let o=t.scenes.map(({scene:l})=>l);return o.some(Ce)?`secondary`:o.some(re)?`warning`:`success`}matches(t,o){return t.scenes.some(({group:l,scene:m})=>{let S=m.members.flatMap(k=>this.endpoints.get(R(k.ieee,k.endpoint))?.widgets??[]);return[m.name,l.groupName,l.groupId,...m.members.map(k=>k.name),...S].some(k=>(k||``).toLowerCase().includes(o))})}static ɵfac=function(o){return new(o||n)(He(ete),He(sx),He(no))};static ɵcmp=$u({type:n,selectors:[[`app-scenes-overview`]],inputs:{groups:`groups`,endpoints:`endpoints`},outputs:{changed:`changed`,openScene:`openScene`},standalone:!1,features:[wD,Yr],decls:29,vars:15,consts:[[1,`group-layout`],[1,`card`,`group-list`],[1,`list-head`],[1,`card-title`,`mb-0`],[1,`list-search`],[`type`,`search`,1,`form-control`,`form-control-sm`,3,`ngModelChange`,`ngModel`,`placeholder`],[1,`list-unstyled`,`mb-0`],[1,`hint`,`p-3`,`mb-0`],[`type`,`button`,1,`group-item`,3,`click`],[1,`min-w-0`],[1,`d-block`,`text-break`],[1,`hint`],[1,`card`,`group-editor`],[1,`editor-head`],[1,`card-title`,`mb-0`,`flex-grow-1`,`text-break`],[1,`hint`,`state-hint`],[`type`,`button`,1,`btn`,`btn-primary`,`btn-sm`,3,`click`,`disabled`],[1,`editor-section`],[1,`section-title`],[1,`font-monospace`],[1,`title-side`],[`type`,`button`,1,`btn`,`btn-outline-primary`,`btn-sm`,3,`click`,`disabled`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,`btn-sm`,3,`click`],[3,`scene`,`endpoints`,`showHint`]],template:function(o,l){if(o&1&&(Pu(0,`div`,0),XD(1,`
  `),Pu(2,`aside`,1),rL(3,`translate`),XD(4,`
    `),Pu(5,`div`,2),XD(6,`
      `),Pu(7,`h2`,3),XD(8),rL(9,`translate`),Mv(),XD(10,`
    `),Mv(),XD(11,`
    `),Pu(12,`div`,4),XD(13,`
      `),Pu(14,`input`,5),rL(15,`translate`),rL(16,`translate`),MO(),rI(`ngModelChange`,function(S){return jz(l.search,S)||(l.search=S),S}),Mv(),XD(17,`
    `),Mv(),XD(18,`
    `),DD(19,vn,5,3)(20,Sn,5,3),Pu(21,`ul`,6),XD(22,`
      `),TD(23,wn,20,16,null,null,hn),Mv(),XD(25,`
  `),Mv(),XD(26,`

  `),DD(27,Tn,17,5),Mv(),XD(28,`
`)),o&2){let m;xC(2),Yu(`aria-label`,aL(3,7,`group.scenes.title`)),xC(6),Lv(aL(9,9,`group.scenes.title`)),xC(6),iI(`ngModel`,l.search),xv(`placeholder`,aL(15,11,`group.scenes.overview.search`)),Yu(`aria-label`,aL(16,13,`group.scenes.overview.search`)),RO(),xC(5),ID(l.entries.length?l.filteredEntries.length?-1:20:19),xC(4),AD(l.filteredEntries),xC(4),ID((m=l.selected)?27:-1,m)}},dependencies:[yp,Zo,bo,Se,ZJ],styles:[`.hint[_ngcontent-%COMP%]{display:block;font-size:.8125rem;font-weight:400;color:var(--%NS%bs-secondary-color)}.card-title[_ngcontent-%COMP%]{font-size:1rem;font-weight:600}.group-layout[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1rem;align-items:flex-start}.group-list[_ngcontent-%COMP%]{flex:1 1 18rem;max-width:100%;overflow:hidden}.group-editor[_ngcontent-%COMP%]{flex:999 1 34rem;min-width:0}.list-head[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:center;justify-content:space-between;padding:.75rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.list-search[_ngcontent-%COMP%]{padding:.625rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.group-item[_ngcontent-%COMP%]{display:flex;gap:.75rem;align-items:center;justify-content:space-between;width:100%;padding:.625rem 1rem;font:inherit;color:var(--%NS%bs-body-color);text-align:left;background:none;border:0;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.group-item[_ngcontent-%COMP%]:hover{background-color:var(--%NS%bs-tertiary-bg)}.group-item.active[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle);box-shadow:inset 3px 0 0 var(--%NS%bs-primary)}.min-w-0[_ngcontent-%COMP%]{min-width:0}.editor-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem 1rem;align-items:flex-end;padding:1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.editor-head[_ngcontent-%COMP%]   .name-input[_ngcontent-%COMP%]{max-width:24rem}.facts[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 2.5rem;margin:0;padding:.75rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.facts[_ngcontent-%COMP%]   dt[_ngcontent-%COMP%]{font-size:.75rem;font-weight:400;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]   dd[_ngcontent-%COMP%]{margin:0;font-weight:600}.editor-section[_ngcontent-%COMP%]{padding:1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.section-title[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:baseline;justify-content:space-between;margin-bottom:.5rem}.section-title.folded[_ngcontent-%COMP%]{margin-bottom:0}.section-toggle[_ngcontent-%COMP%]{display:inline-flex;gap:.5rem;align-items:baseline;padding:0;font:inherit;color:inherit;cursor:pointer;background:none;border:0}.section-toggle[_ngcontent-%COMP%]   i[_ngcontent-%COMP%]{width:.75rem;font-size:.75rem;color:var(--%NS%bs-secondary-color)}.title-side[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;align-items:center;justify-content:flex-end}.state-hint[_ngcontent-%COMP%]{margin:0;padding:.75rem 1rem}`],changeDetection:1})}return n})();var Pn=()=>({action:`group`});var U=n=>({count:n});var Gn=n=>({free:n});var ct=n=>({name:n});var Bn=(n,d)=>d.group._GroupId;var pt=(n,d)=>d.key;function Vn(n,d){if(n&1&&(XD(0),rL(1,`translate`)),n&2){let t=ND(2);Fv(`
          `,sL(1,1,`group.page.fig.groups.coordinator`,Kz(4,U,t.groupsWithCoordinator)),`
        `)}}function Fn(n,d){if(n&1&&(XD(0),rL(1,`translate`)),n&2){let t=ND(3);Fv(`
            \xB7 `,sL(1,1,`group.page.fig.scenes.attention`,Kz(4,U,t.scenesToCheck)),`
          `)}}function Dn(n,d){if(n&1&&(XD(0,`
      `),Pu(1,`div`,5),XD(2,`
        `),Pu(3,`div`,6),XD(4,`
          `),Qu(5,`span`),XD(6),rL(7,`translate`),Mv(),XD(8,`
        `),Pu(9,`div`,8),XD(10),Mv(),XD(11,`
        `),Pu(12,`div`,9),XD(13),rL(14,`translate`),DD(15,Fn,2,6),Mv(),XD(16,`
      `),Mv(),XD(17,`
    `)),n&2){let t=ND(2);xC(5),Ez(Gz(`dot dot-`,t.scenesToCheck?`warning`:`secondary`)),xC(),Fv(``,aL(7,7,`group.page.fig.scenes`),`
        `),xC(4),Lv(t.sceneCount),xC(3),Fv(`
          `,sL(14,9,`group.page.fig.scenes.detail`,Kz(12,U,t.groupsWithScenes)),`
          `),xC(2),ID(t.scenesToCheck?15:-1)}}function An(n,d){if(n&1&&(XD(0),rL(1,`translate`)),n&2){let t=ND(2);Fv(`
          `,sL(1,1,`group.page.fig.devices.detail`,Kz(4,Gn,t.groupableNotInAGroup)),`
        `)}}function Ln(n,d){if(n&1&&(XD(0),rL(1,`translate`)),n&2){let t=ND(2);Fv(`
          `,aL(1,1,t.groupsNeedingAttention?`group.page.fig.attention.some`:`group.page.fig.attention.none`),`
        `)}}function Rn(n,d){if(n&1){let t=iz();XD(0,`
  `),Pu(1,`div`,4),XD(2,`
    `),Pu(3,`div`,5),XD(4,`
      `),Pu(5,`div`,6),Qu(6,`span`,7),XD(7),rL(8,`translate`),Mv(),XD(9,`
      `),Pu(10,`div`,8),XD(11),Mv(),XD(12,`
      `),Pu(13,`div`,9),XD(14,`
        `),DD(15,Vn,2,6),Mv(),XD(16,`
    `),Mv(),XD(17,`
    `),DD(18,Dn,18,14),Pu(19,`div`,5),XD(20,`
      `),Pu(21,`div`,6),Qu(22,`span`,7),XD(23),rL(24,`translate`),Mv(),XD(25,`
      `),Pu(26,`div`,8),XD(27),Mv(),XD(28,`
      `),Pu(29,`div`,9),XD(30,`
        `),DD(31,An,2,6),Mv(),XD(32,`
    `),Mv(),XD(33,`
    `),Pu(34,`div`,5),XD(35,`
      `),Pu(36,`div`,6),XD(37,`
        `),Qu(38,`span`),XD(39),rL(40,`translate`),Mv(),XD(41,`
      `),Pu(42,`div`,8),XD(43),Mv(),XD(44,`
      `),Pu(45,`div`,9),XD(46,`
        `),DD(47,Ln,2,3),Mv(),XD(48,`
    `),Mv(),XD(49,`
    `),Pu(50,`div`,5),XD(51,`
      `),Pu(52,`div`,6),XD(53,`
        `),Qu(54,`span`),XD(55),rL(56,`translate`),Mv(),XD(57,`
      `),Pu(58,`div`,8),XD(59),rL(60,`translate`),Mv(),XD(61,`
      `),Pu(62,`div`,10),XD(63,`
        `),Pu(64,`button`,11),tp(`click`,function(){Wk(t);let l=ND();return $k(l.scanGroups())}),XD(65),rL(66,`translate`),Mv(),XD(67,`
        `),Pu(68,`a`,12),XD(69),rL(70,`translate`),Mv(),XD(71,`
      `),Mv(),XD(72,`
    `),Mv(),XD(73,`
  `),Mv(),XD(74,`
`)}if(n&2){let t=ND();xC(7),Lv(aL(8,24,`group.page.fig.groups`)),xC(4),Lv(t.loaded?t.rows.length:`—`),xC(4),ID(t.loaded?15:-1),xC(3),ID(t.sceneGroups?18:-1),xC(5),Lv(aL(24,26,`group.page.fig.devices`)),xC(4),Lv(t.loaded?t.devicesInAGroup:`—`),xC(4),ID(t.loaded?31:-1),xC(3),UD(`figure-warning`,t.groupsNeedingAttention>0),xC(4),Ez(Gz(`dot dot-`,t.loaded?t.groupsNeedingAttention?`warning`:`success`:`secondary`)),xC(),Fv(``,aL(40,28,`group.page.fig.attention`),`
      `),xC(4),Lv(t.loaded?t.groupsNeedingAttention:`—`),xC(4),ID(t.loaded?47:-1),xC(7),Ez(Gz(`dot dot-`,t.scanStatus===`scan`?`info`:`secondary`)),xC(),Fv(``,aL(56,30,`group.page.fig.scan`),`
      `),xC(4),Fv(`
        `,aL(60,32,t.scanStatus===`scan`?`group.page.fig.scan.running`:`group.page.fig.scan.ready`),`
      `),xC(5),xv(`disabled`,t.scanStatus===`scan`),xC(),Fv(`
          `,aL(66,34,`admin.groups.scan.all`),`
        `),xC(3),xv(`queryParams`,Zz(38,Pn)),xC(),Fv(``,aL(70,36,`group.page.fig.scan.link`),` →`)}}function Wn(n,d){n&1&&(XD(0,`
  `),Pu(1,`div`,13),XD(2,`
    `),Qu(3,`b`,14),XD(4,`
    `),Qu(5,`div`,15),XD(6,`
  `),Mv(),XD(7,`
`))}function jn(n,d){n&1&&(XD(0,`
  `),Pu(1,`div`,16),XD(2,`
    `),Pu(3,`div`),XD(4,`
      `),Qu(5,`b`,17),XD(6,`
      `),Qu(7,`div`,18),XD(8,`
    `),Mv(),XD(9,`
    `),Pu(10,`a`,19),XD(11),rL(12,`translate`),Mv(),XD(13,`
  `),Mv(),XD(14,`
`)),n&2&&(xC(11),Lv(aL(12,1,`admin.groups.off.link`)))}function Hn(n,d){n&1&&(XD(0,`
          `),Pu(1,`div`,23),XD(2),rL(3,`translate`),Mv(),XD(4,`
        `)),n&2&&(xC(2),Lv(aL(3,1,`group.reloadplugin.alert.subject`)))}function zn(n,d){if(n&1){let t=iz();XD(0,`
    `),Pu(1,`div`,20),XD(2,`
      `),Qu(3,`i`,21),XD(4,`
      `),Pu(5,`div`),XD(6),rL(7,`translate`),DD(8,Hn,5,3),Mv(),XD(9,`
      `),Pu(10,`button`,22),rL(11,`translate`),tp(`click`,function(){Wk(t);let l=ND(2);return $k(l.sent=!1)}),Mv(),XD(12,`
    `),Mv(),XD(13,`
  `)}if(n&2){let t=ND(2);xC(6),Fv(`
        `,aL(7,3,`group.page.sent`),`
        `),xC(2),ID(t.restartNeeded?8:-1),xC(2),Yu(`aria-label`,aL(11,5,`group.reloadplugin.alert.cancel`))}}function $n(n,d){if(n&1){let t=iz();XD(0,`
    `),Pu(1,`div`,24),rL(2,`translate`),XD(3,`
      `),Pu(4,`button`,25),tp(`click`,function(){Wk(t);let l=ND(2);return $k(l.showGroups())}),XD(5),rL(6,`translate`),Mv(),XD(7,`
      `),Pu(8,`button`,25),tp(`click`,function(){Wk(t);let l=ND(2);return $k(l.showScenes())}),XD(9),rL(10,`translate`),Mv(),XD(11,`
    `),Mv(),XD(12,`
  `)}if(n&2){let t=ND(2);xC(),Yu(`aria-label`,aL(2,13,`group.page.view`)),xC(3),UD(`btn-primary`,!t.byScene)(`btn-outline-primary`,t.byScene),Yu(`aria-pressed`,!t.byScene),xC(),Fv(`
        `,aL(6,15,`group.page.view.groups`),`
      `),xC(3),UD(`btn-primary`,t.byScene)(`btn-outline-primary`,!t.byScene),Yu(`aria-pressed`,t.byScene),xC(),Fv(`
        `,aL(10,17,`group.page.view.scenes`),`
      `)}}function Un(n,d){if(n&1){let t=iz();XD(0,`
    `),Pu(1,`app-scenes-overview`,26),tp(`changed`,function(){Wk(t);let l=ND(2);return $k(l.readScenes())})(`openScene`,function(l){Wk(t);let m=ND(2);return $k(m.openScene(l))}),Mv(),XD(2,`
  `)}if(n&2){let t=ND(2);xC(),xv(`groups`,t.sceneGroups)(`endpoints`,t.endpoints)}}function qn(n,d){n&1&&(XD(0,`
          `),Pu(1,`p`,37),Qu(2,`i`,38),XD(3),rL(4,`translate`),Mv(),XD(5,`
        `)),n&2&&(xC(3),Lv(aL(4,1,`group.page.loading`)))}function Kn(n,d){n&1&&(XD(0,`
          `),Pu(1,`p`,37),XD(2),rL(3,`translate`),Mv(),XD(4,`
        `)),n&2&&(xC(2),Lv(aL(3,1,`group.page.none`)))}function Zn(n,d){if(n&1&&(XD(0,`
            `),Pu(1,`li`),XD(2,`
              `),Pu(3,`button`,39),XD(4,`
                `),Pu(5,`span`),XD(6,`
                  `),Pu(7,`b`),XD(8),rL(9,`translate`),Mv(),XD(10,`
                  `),Pu(11,`span`,40),XD(12),rL(13,`translate`),Mv(),XD(14,`
                `),Mv(),XD(15,`
              `),Mv(),XD(16,`
            `),Mv(),XD(17,`
          `)),n&2){let t=ND(3);xC(8),Lv(t.draft.name.trim()||aL(9,2,`group.page.newname`)),xC(4),Lv(aL(13,4,`group.page.facts.new`))}}function Xn(n,d){n&1&&(XD(0),rL(1,`translate`)),n&2&&Fv(`
                      \xB7 `,sL(1,1,`group.page.scenes.count`,Kz(4,U,d)),`
                    `)}function Jn(n,d){n&1&&(XD(0),rL(1,`translate`)),n&2&&Fv(`
                      \xB7 `,aL(1,1,`group.page.coordinator.short`),`
                    `)}function Yn(n,d){if(n&1&&(XD(0,`
                  `),Pu(1,`span`,45),XD(2),rL(3,`translate`),Mv(),XD(4,`
                `)),n&2){let t=ND().$implicit;xC(2),Lv(sL(3,1,`group.page.pill.down`,Kz(4,U,t.down)))}}function Qn(n,d){n&1&&(XD(0,`
                  `),Pu(1,`span`,46),XD(2),rL(3,`translate`),Mv(),XD(4,`
                `)),n&2&&(xC(2),Lv(aL(3,1,`group.page.pill.ok`)))}function ei(n,d){n&1&&(XD(0,`
                  `),Pu(1,`span`,47),XD(2),rL(3,`translate`),Mv(),XD(4,`
                `)),n&2&&(xC(2),Lv(aL(3,1,`group.page.pill.empty`)))}function ti(n,d){if(n&1){let t=iz();XD(0,`
            `),Pu(1,`li`),XD(2,`
              `),Pu(3,`button`,41),tp(`click`,function(){let l=Wk(t).$implicit,m=ND(3);return $k(m.select(l.group._GroupId))}),XD(4,`
                `),Pu(5,`span`,42),XD(6,`
                  `),Pu(7,`b`,43),XD(8),Mv(),XD(9,`
                  `),Pu(10,`span`,40),XD(11,`
                    `),Pu(12,`span`,44),XD(13),Mv(),XD(14),rL(15,`translate`),DD(16,Xn,2,6),DD(17,Jn,2,3),Mv(),XD(18,`
                `),Mv(),XD(19,`
                `),DD(20,Yn,5,6)(21,Qn,5,3)(22,ei,5,3),Mv(),XD(23,`
            `),Mv(),XD(24,`
          `)}if(n&2){let t,o=d.$implicit,l=ND(3);xC(3),UD(`active`,l.draft?.id===o.group._GroupId),Yu(`aria-current`,l.draft?.id===o.group._GroupId?`true`:null),xC(5),Lv(o.group.GroupName),xC(5),Lv(o.group._GroupId),xC(),Fv(` \xB7
                    `,sL(15,9,`group.page.members.count`,Kz(12,U,o.members.length)),`
                    `),xC(2),ID((t=l.sceneCountOf(o.group._GroupId))?16:-1,t),xC(),ID(o.coordinator?17:-1),xC(3),ID(o.down?20:o.members.length?21:22)}}function ni(n,d){if(n&1){let t=iz();XD(0,`
          `),Pu(1,`div`,48),XD(2,`
            `),Pu(3,`span`),XD(4),rL(5,`translate`),rL(6,`translate`),Mv(),XD(7,`
            `),Pu(8,`span`,49),XD(9,`
              `),Pu(10,`button`,50),tp(`click`,function(){Wk(t);let l=ND(3);return $k(l.pendingSelect=null)}),XD(11),rL(12,`translate`),Mv(),XD(13,`
              `),Pu(14,`button`,51),tp(`click`,function(){Wk(t);let l=ND(3);return $k(l.confirmSwitch())}),XD(15),rL(16,`translate`),Mv(),XD(17,`
            `),Mv(),XD(18,`
          `),Mv(),XD(19,`
        `)}if(n&2){let t=ND(3);xC(4),Lv(sL(6,5,`group.page.switch.confirm`,Kz(12,ct,t.draft?.name||aL(5,3,`group.page.newname`)))),xC(7),Fv(`
                `,aL(12,8,`group.page.switch.keep`),`
              `),xC(4),Fv(`
                `,aL(16,10,`group.page.discard`),`
              `)}}function ii(n,d){n&1&&(XD(0,`
          `),Pu(1,`p`,52),XD(2),rL(3,`translate`),Mv(),XD(4,`
        `)),n&2&&(xC(2),Lv(aL(3,1,`group.page.select`)))}function oi(n,d){if(n&1&&(XD(0,`
              `),Pu(1,`span`,70),XD(2),rL(3,`translate`),Mv(),XD(4,`
            `)),n&2){let t=ND(4);xC(2),Lv(sL(3,1,`group.page.unsaved`,Kz(4,U,t.changes)))}}function ai(n,d){if(n&1&&XD(0),n&2){let t=ND(4);Fv(`
                  `,t.draft.id,`
                `)}}function ri(n,d){if(n&1){let t=iz();XD(0,`
                  `),Pu(1,`input`,71),rL(2,`translate`),MO(),rI(`ngModelChange`,function(l){Wk(t);let m=ND(4);return jz(m.draft.requestedId,l)||(m.draft.requestedId=l),$k(l)}),Mv(),XD(3,`
                `)}if(n&2){let t=ND(4);xC(),UD(`is-invalid`,t.requestedIdProblem),xv(`placeholder`,aL(2,4,`group.page.facts.new`)),iI(`ngModel`,t.draft.requestedId),RO()}}function li(n,d){if(n&1&&(XD(0,`
              `),Pu(1,`div`),XD(2,`
                `),Pu(3,`dt`),XD(4),rL(5,`translate`),Mv(),XD(6,`
                `),Pu(7,`dd`),XD(8),Mv(),XD(9,`
              `),Mv(),XD(10,`
            `)),n&2){let t=ND(4);xC(4),Lv(aL(5,2,`group.page.facts.widget`)),xC(4),Lv(t.selectedRow.group.WidgetStyle||t.selectedRow.group.Cluster)}}function si(n,d){if(n&1&&(XD(0,`
            `),Pu(1,`p`,72),XD(2),rL(3,`translate`),Mv(),XD(4,`
          `)),n&2){let t=ND(4);xC(),UD(`text-danger`,t.requestedIdProblem),xC(),Fv(`
              `,aL(3,3,t.requestedIdProblem||`group.page.id.hint`),`
            `)}}function di(n,d){if(n&1){let t=iz();XD(0,`
                  `),Pu(1,`button`,73),tp(`click`,function(){Wk(t);let l=ND(4);return $k(l.toggleMembers())}),XD(2,`
                    `),Qu(3,`i`,74),XD(4),rL(5,`translate`),Mv(),XD(6,`
                `)}if(n&2){let t=ND(4);xC(),Yu(`aria-expanded`,!t.membersHidden),xC(2),UD(`fa-chevron-right`,t.membersHidden)(`fa-chevron-down`,!t.membersHidden),xC(),Fv(`
                    `,aL(5,6,`group.page.members`),`
                  `)}}function ci(n,d){n&1&&(XD(0),rL(1,`translate`)),n&2&&Fv(`
                  `,aL(1,1,`group.page.members`),`
                `)}function pi(n,d){if(n&1&&(XD(0,`
                              `),Pu(1,`span`,40),XD(2),rL(3,`translate`),Mv(),XD(4,`
                            `)),n&2){let t=ND().$implicit;xC(2),Lv(aL(3,1,`group.page.`+t.status))}}function mi(n,d){n&1&&(XD(0,`
                              `),Pu(1,`span`,40),XD(2),rL(3,`translate`),Mv(),XD(4,`
                            `)),n&2&&(xC(2),Lv(aL(3,1,`group.page.notgroupable`)))}function _i(n,d){if(n&1&&(XD(0,`
                              `),Pu(1,`span`),XD(2),rL(3,`healthLabel`),rL(4,`translate`),Mv(),XD(5,`
                            `)),n&2){let t=ND().$implicit,o=ND(5);xC(),Ez(Gz(`badge rounded-pill health-`,o.healthTone(t.health))),xC(),Lv(aL(4,6,aL(3,4,t.health)))}}function ui(n,d){if(n&1){let t=iz();XD(0,`
                        `),Pu(1,`tr`),XD(2,`
                          `),Pu(3,`td`),XD(4,`
                            `),Pu(5,`span`),XD(6),Mv(),XD(7,`
                            `),DD(8,pi,5,3)(9,mi,5,3),Mv(),XD(10,`
                          `),Pu(11,`td`),XD(12),Pu(13,`span`,78),XD(14),Mv(),XD(15,`
                          `),Mv(),XD(16,`
                          `),Pu(17,`td`,44),XD(18),Mv(),XD(19,`
                          `),Pu(20,`td`),XD(21,`
                            `),DD(22,_i,6,8),Mv(),XD(23,`
                          `),Pu(24,`td`,79),XD(25,`
                            `),Pu(26,`button`,50),tp(`click`,function(){let l=Wk(t).$implicit,m=ND(5);return $k(m.toggleRemove(l))}),XD(27),rL(28,`translate`),Mv(),XD(29,`
                          `),Mv(),XD(30,`
                        `),Mv(),XD(31,`
                      `)}if(n&2){let t=d.$implicit;xC(),UD(`added`,t.status===`added`)(`removed`,t.status===`removed`),xC(4),UD(`text-decoration-line-through`,t.status===`removed`),xC(),Lv(t.widgets.length?t.widgets.join(` · `):t.deviceName),xC(2),ID(t.status!==`kept`?8:t.groupable?-1:9),xC(4),Fv(`
                            `,t.model||t.deviceName,`
                            `),xC(2),Lv(t.nwkId),xC(4),Lv(t.ep),xC(4),ID(t.health?22:-1),xC(5),Fv(`
                              `,aL(28,13,t.status===`kept`?`group.page.remove`:`group.page.undo`),`
                            `)}}function xi(n,d){if(n&1&&(XD(0,`
                `),Pu(1,`div`,75),XD(2,`
                  `),Pu(3,`table`,76),XD(4,`
                    `),Pu(5,`thead`),XD(6,`
                      `),Pu(7,`tr`),XD(8,`
                        `),Pu(9,`th`),XD(10),rL(11,`translate`),Mv(),XD(12,`
                        `),Pu(13,`th`),XD(14),rL(15,`translate`),Mv(),XD(16,`
                        `),Pu(17,`th`),XD(18),rL(19,`translate`),Mv(),XD(20,`
                        `),Pu(21,`th`),XD(22),rL(23,`translate`),Mv(),XD(24,`
                        `),Pu(25,`th`),XD(26,`
                          `),Pu(27,`span`,77),XD(28),rL(29,`translate`),Mv(),XD(30,`
                        `),Mv(),XD(31,`
                      `),Mv(),XD(32,`
                    `),Mv(),XD(33,`
                    `),Pu(34,`tbody`),XD(35,`
                      `),TD(36,ui,32,15,null,null,pt),Mv(),XD(38,`
                  `),Mv(),XD(39,`
                `),Mv(),XD(40,`
              `)),n&2){let t=ND(4);xC(10),Lv(aL(11,5,`group.page.col.widget`)),xC(4),Lv(aL(15,7,`group.page.col.device`)),xC(4),Lv(aL(19,9,`group.page.col.ep`)),xC(4),Lv(aL(23,11,`group.page.col.health`)),xC(6),Lv(aL(29,13,`group.page.remove`)),xC(8),AD(t.draft.members)}}function gi(n,d){n&1&&(XD(0,`
                `),Pu(1,`p`,80),XD(2),rL(3,`translate`),Mv(),XD(4,`
              `)),n&2&&(xC(2),Lv(aL(3,1,`group.page.members.none`)))}function Ci(n,d){if(n&1){let t=iz();XD(0,`
                      `),XD(1,`
                      `),Pu(2,`li`,82),tp(`mousedown`,function(l){return l.preventDefault()})(`mouseenter`,function(){let l=Wk(t).$index,m=ND(5);return $k(m.addActive=l)})(`click`,function(){let l=Wk(t).$implicit,m=ND(5);return $k(m.add(l))}),XD(3,`
                        `),Qu(4,`i`,83),XD(5,`
                        `),Pu(6,`span`),XD(7,`
                          `),Pu(8,`b`),XD(9),Mv(),XD(10,`
                          `),Pu(11,`span`,40),XD(12),Pu(13,`span`,44),XD(14),Mv(),XD(15,`
                          `),Mv(),XD(16,`
                        `),Mv(),XD(17,`
                      `),Mv(),XD(18,`
                    `)}if(n&2){let t=d.$implicit,o=d.$index,l=ND(5);xC(2),UD(`active`,o===l.addActive),xv(`id`,`group-add-`+o),Yu(`aria-selected`,o===l.addActive),xC(7),Lv(l.addLabel(t)),xC(3),Fv(`
                            `,t.model||t.deviceName,` \xB7
                            `),xC(2),QD(``,t.nwkId,` / `,t.ep)}}function fi(n,d){if(n&1&&(XD(0,`
                      `),Pu(1,`li`,84),XD(2),rL(3,`translate`),Mv(),XD(4,`
                    `)),n&2){let t=ND(5);xC(2),Fv(`
                        `,aL(3,1,t.addSearch.trim()?`group.page.add.none`:`group.page.add.empty`),`
                      `)}}function hi(n,d){if(n&1&&(XD(0,`
                  `),Pu(1,`ul`,81),XD(2,`
                    `),TD(3,Ci,19,8,null,null,pt,!1,fi,5,3),Mv(),XD(6,`
                `)),n&2){let t=ND(4);xC(3),AD(t.candidates)}}function bi(n,d){if(n&1){let t=iz();XD(0,`
            `),Pu(1,`app-group-scenes`,85),tp(`changed`,function(){Wk(t);let l=ND(4);return $k(l.readScenes())}),Mv(),XD(2,`
          `)}if(n&2){let t=ND(4);xC(),xv(`groupId`,t.draft.id)(`revision`,t.rows)(`enabled`,t.scenesEnabled)(`endpoints`,t.endpoints)(`focusScene`,t.focusScene)}}function vi(n,d){if(n&1){let t=iz();XD(0,`
            `),Pu(1,`div`,86),XD(2,`
              `),Pu(3,`span`),XD(4),rL(5,`translate`),Mv(),XD(6,`
              `),Pu(7,`span`,49),XD(8,`
                `),Pu(9,`button`,50),tp(`click`,function(){Wk(t);let l=ND(4);return $k(l.confirmDelete=!1)}),XD(10),rL(11,`translate`),Mv(),XD(12,`
                `),Pu(13,`button`,87),tp(`click`,function(){Wk(t);let l=ND(4);return $k(l.delete())}),XD(14),rL(15,`translate`),Mv(),XD(16,`
              `),Mv(),XD(17,`
            `),Mv(),XD(18,`
          `)}if(n&2){let t=ND(4);xC(4),Lv(sL(5,4,`group.page.delete.confirm`,Kz(11,ct,t.selectedRow==null?null:t.selectedRow.group.GroupName))),xC(6),Fv(`
                  `,aL(11,7,`group.page.cancel`),`
                `),xC(3),xv(`disabled`,t.saving),xC(),Fv(`
                  `,aL(15,9,`group.page.delete.yes`),`
                `)}}function Si(n,d){if(n&1){let t=iz();XD(0,`
              `),Pu(1,`button`,88),tp(`click`,function(){Wk(t);let l=ND(4);return $k(l.confirmDelete=!0)}),XD(2),rL(3,`translate`),Mv(),XD(4,`
            `)}n&2&&(xC(2),Fv(`
                `,aL(3,1,`group.page.delete`),`
              `))}function wi(n,d){n&1&&(XD(0,`
              `),Pu(1,`span`,89),XD(2),rL(3,`translate`),Mv(),XD(4,`
            `)),n&2&&(xC(2),Lv(aL(3,1,`group.page.invalid`)))}function yi(n,d){n&1&&(XD(0,`
                `),Qu(1,`span`,90),XD(2,`
              `))}function Ei(n,d){if(n&1){let t=iz();XD(0,`
          `),Pu(1,`div`,53),XD(2,`
            `),Pu(3,`div`,54),XD(4,`
              `),Pu(5,`label`,55),XD(6),rL(7,`translate`),Mv(),XD(8,`
              `),Pu(9,`input`,56),MO(),rI(`ngModelChange`,function(l){Wk(t);let m=ND(3);return jz(m.draft.name,l)||(m.draft.name=l),$k(l)}),Mv(),XD(10,`
            `),Mv(),XD(11,`
            `),DD(12,oi,5,6),Mv(),XD(13,`

          `),Pu(14,`dl`,57),XD(15,`
            `),Pu(16,`div`),XD(17,`
              `),Pu(18,`dt`),XD(19,`
                `),Pu(20,`label`,58),XD(21),rL(22,`translate`),Mv(),XD(23,`
              `),Mv(),XD(24,`
              `),Pu(25,`dd`,44),XD(26,`
                `),DD(27,ai,1,1)(28,ri,4,6),Mv(),XD(29,`
            `),Mv(),XD(30,`
            `),DD(31,li,11,4),Mv(),XD(32,`

          `),DD(33,si,5,5),Pu(34,`div`,59),XD(35,`
            `),Pu(36,`div`,60),XD(37,`
              `),Pu(38,`input`,61),MO(),rI(`ngModelChange`,function(l){Wk(t);let m=ND(3);return jz(m.draft.coordinator,l)||(m.draft.coordinator=l),$k(l)}),Mv(),XD(39,`
              `),Pu(40,`label`,62),XD(41),rL(42,`translate`),Mv(),XD(43,`
            `),Mv(),XD(44,`
            `),Pu(45,`span`,40),XD(46),rL(47,`translate`),Mv(),XD(48,`
          `),Mv(),XD(49,`

          `),Pu(50,`div`,59),XD(51,`
            `),Pu(52,`div`,63),XD(53,`
              `),Pu(54,`h2`,30),XD(55,`
                `),DD(56,di,7,8)(57,ci,2,3),Mv(),XD(58,`
              `),Pu(59,`span`,40),XD(60),rL(61,`translate`),Mv(),XD(62,`
            `),Mv(),XD(63,`
            `),Pu(64,`div`,64),XD(65,`
              `),DD(66,xi,41,15)(67,gi,5,3),Pu(68,`div`,65),XD(69,`
                `),Pu(70,`input`,66),rL(71,`translate`),rL(72,`translate`),MO(),rI(`ngModelChange`,function(l){Wk(t);let m=ND(3);return jz(m.addSearch,l)||(m.addSearch=l),$k(l)}),tp(`ngModelChange`,function(){Wk(t);let l=ND(3);return $k(l.onAddSearch())})(`focus`,function(){Wk(t);let l=ND(3);return $k(l.openAdd())})(`click`,function(){Wk(t);let l=ND(3);return $k(l.addOpen=!0)})(`blur`,function(){Wk(t);let l=ND(3);return $k(l.addOpen=!1)})(`keydown`,function(l){Wk(t);let m=ND(3);return $k(m.onAddKey(l))}),Mv(),XD(73,`
                `),DD(74,hi,7,1),Pu(75,`span`,40),XD(76),rL(77,`translate`),Mv(),XD(78,`
              `),Mv(),XD(79,`
            `),Mv(),XD(80,`
          `),Mv(),XD(81,`

          `),DD(82,bi,3,5),DD(83,vi,19,13),Pu(84,`div`,67),XD(85,`
            `),DD(86,Si,5,3),DD(87,wi,5,3),Pu(88,`button`,68),tp(`click`,function(){Wk(t);let l=ND(3);return $k(l.discard())}),XD(89),rL(90,`translate`),Mv(),XD(91,`
            `),Pu(92,`button`,69),tp(`click`,function(){Wk(t);let l=ND(3);return $k(l.save())}),XD(93,`
              `),DD(94,yi,3,0),XD(95),rL(96,`translate`),Mv(),XD(97,`
          `),Mv(),XD(98,`
        `)}if(n&2){let t=ND(3);xC(6),Lv(aL(7,32,`group.page.name`)),xC(3),iI(`ngModel`,t.draft.name),RO(),xC(3),ID(t.changes?12:-1),xC(9),Lv(aL(22,34,`group.page.facts.id`)),xC(6),ID(t.draft.id?27:28),xC(4),ID(t.selectedRow?.group.WidgetStyle||t.selectedRow?.group.Cluster?31:-1),xC(2),ID(t.draft.id?-1:33),xC(5),iI(`ngModel`,t.draft.coordinator),RO(),xC(3),Lv(aL(42,36,`group.page.coord.title`)),xC(5),Lv(aL(47,38,`group.page.coord.text`)),xC(6),UD(`folded`,t.membersHidden),xC(4),ID(t.draft.id?56:57),xC(4),Lv(sL(61,40,`group.page.members.after`,Kz(53,U,t.membersAfterSave))),xC(4),xv(`hidden`,t.membersHidden),xC(2),ID(t.draft.members.length?66:67),xC(4),iI(`ngModel`,t.addSearch),xv(`placeholder`,aL(71,43,`group.page.add`)),Yu(`aria-expanded`,t.addOpen)(`aria-activedescendant`,t.addOpen&&t.candidates.length?`group-add-`+t.addActive:null)(`aria-label`,aL(72,45,`group.page.add`)),RO(),xC(4),ID(t.addOpen?74:-1),xC(2),Lv(aL(77,47,`group.page.add.hint`)),xC(6),ID(t.draft.id?82:-1),xC(),ID(t.confirmDelete?83:-1),xC(3),ID(t.draft.id?86:-1),xC(),ID(!t.valid&&t.changes?87:-1),xC(),xv(`disabled`,!t.changes||t.saving),xC(),Fv(`
              `,aL(90,49,`group.page.discard`),`
            `),xC(3),xv(`disabled`,!t.changes||!t.valid||t.saving),xC(2),ID(t.saving?94:-1),xC(),Fv(`
              `,aL(96,51,`group.page.save`),`
            `)}}function Ii(n,d){if(n&1){let t=iz();XD(0,`
    `),Pu(1,`div`,27),XD(2,`
      `),Pu(3,`aside`,28),rL(4,`translate`),XD(5,`
        `),Pu(6,`div`,29),XD(7,`
          `),Pu(8,`h2`,30),XD(9),rL(10,`translate`),Mv(),XD(11,`
          `),Pu(12,`button`,31),tp(`click`,function(){Wk(t);let l=ND(2);return $k(l.select(`new`))}),XD(13,`
            `),Qu(14,`i`,32),XD(15),rL(16,`translate`),Mv(),XD(17,`
        `),Mv(),XD(18,`
        `),Pu(19,`div`,33),XD(20,`
          `),Pu(21,`input`,34),rL(22,`translate`),rL(23,`translate`),MO(),rI(`ngModelChange`,function(l){Wk(t);let m=ND(2);return jz(m.search,l)||(m.search=l),$k(l)}),Mv(),XD(24,`
        `),Mv(),XD(25,`
        `),DD(26,qn,6,3)(27,Kn,5,3),Pu(28,`ul`,35),XD(29,`
          `),DD(30,Zn,18,6),TD(31,ti,25,14,null,null,Bn),Mv(),XD(33,`
      `),Mv(),XD(34,`

      `),Pu(35,`section`,36),XD(36,`
        `),DD(37,ni,20,14),DD(38,ii,5,3)(39,Ei,99,55),Mv(),XD(40,`
    `),Mv(),XD(41,`
  `)}if(n&2){let t=ND(2);xC(3),Yu(`aria-label`,aL(4,10,`group.page.list`)),xC(6),Lv(aL(10,12,`group.page.list`)),xC(6),Fv(``,aL(16,14,`group.page.new`),`
          `),xC(6),iI(`ngModel`,t.search),xv(`placeholder`,aL(22,16,`group.page.search`)),Yu(`aria-label`,aL(23,18,`group.page.search`)),RO(),xC(5),ID(t.loaded?t.rows.length?-1:27:26),xC(4),ID(t.draft&&!t.draft.id?30:-1),xC(),AD(t.filteredRows),xC(6),ID(t.pendingSelect?37:-1),xC(),ID(t.draft?39:38)}}function Mi(n,d){if(n&1&&(XD(0,`
  `),DD(1,zn,14,7),DD(2,$n,13,19),DD(3,Un,3,2)(4,Ii,42,20)),n&2){let t=ND();xC(),ID(t.sent?1:-1),xC(),ID(t.sceneGroups?2:-1),xC(),ID(t.byScene&&t.sceneGroups?3:4)}}var ki=`enableNativeScenes`;var st=`members`;var Oi=/^[0-9a-f]{1,4}$/i;var Ti=65527;var Ni={GROUP_ID_INVALID:`group.page.id.invalid`,GROUP_ID_RESERVED:`group.page.id.reserved`,GROUP_ID_IN_USE:`group.page.id.inuse`};var Pi=[0,3e3,8e3];var dt=5e3;var mt=(()=>{class n extends p{apiService;headerService;toastr;translate;enabled=!0;starting=!1;loaded=!1;scanStatus=null;scenesEnabled=!1;sceneGroups=null;byScene=!1;focusScene=null;endpoints=/* @__PURE__ */ new Map;membersCollapsed=xe(st);healthTone=dD;rows=[];groupable=/* @__PURE__ */ new Map;coordinatorNwkId=`0000`;coordinatorIeee=``;search=``;addSearch=``;addOpen=!1;addActive=0;selectedId=null;draft=null;pendingSelect=null;confirmDelete=!1;saving=!1;sent=!1;restartNeeded=!1;devices=/* @__PURE__ */ new Map;scanPoll=null;sceneRead=null;scenePoll=null;constructor(t,o,l,m){super(),this.apiService=t,this.headerService=o,this.toastr=l,this.translate=m}ngOnInit(){this.apiService.getPluginhealth().subscribe(t=>{this.starting=t?.GroupStatus===`Starting`,this.enabled=t?.GroupStatus!==void 0&&!this.starting,this.scanStatus=t?.GroupStatus??null,this.enabled?(this.load(),this.scanStatus===`scan`&&this.followScan(),this.readScenesSetting()):this.loaded=!0})}scanGroups(){this.apiService.getRescanGroup().subscribe(()=>{this.toastr.success(this.translate.instant(`api.global.succes.scanlaunched.notify`)),this.scanStatus=`scan`,this.followScan(),this.apiService.getRestartNeeded().subscribe(t=>{t?.RestartNeeded===1&&this.headerService.setRestart(!0)})})}followScan(){this.scanPoll?.unsubscribe(),this.scanPoll=mn$1(dt,dt).pipe(Ai(()=>this.apiService.getPluginhealth())).subscribe(t=>{this.scanStatus=t?.GroupStatus??null,this.scanStatus!==`scan`&&(this.scanPoll?.unsubscribe(),this.scanPoll=null,this.load())}),this.subs.sink=this.scanPoll}readScenesSetting(){this.subs.sink=this.apiService.getSettings().subscribe(t=>{let o=(t||[]).flatMap(l=>l.ListOfSettings||[]).find(l=>l.Name===ki);this.scenesEnabled=!!o&&![`0`,`false`].includes(String(o.current_value))&&!!o.current_value,this.readScenes()})}readScenes(){this.scenesEnabled&&(this.scenePoll?.unsubscribe(),this.sceneRead?.unsubscribe(),this.sceneRead=this.apiService.getAllScenes().subscribe({next:t=>{this.sceneGroups=t||[],this.sceneGroups.some(he)&&(this.scenePoll=mn$1(2e3).subscribe(()=>this.readScenes()),this.subs.sink=this.scenePoll)},error:t=>{t?.error?.error===`SCENES_DISABLED`&&(this.sceneGroups=null,this.byScene=!1)}}),this.subs.sink=this.sceneRead)}showGroups(){this.byScene=!1,this.focusScene=null}showScenes(){this.byScene=!0,this.readScenes()}openScene(t){this.focusScene=t,this.byScene=!1,this.select(t.groupId)}sceneCountOf(t){return this.sceneGroups?.find(o=>o.groupId===t)?.scenes.length??0}get sceneCount(){return(this.sceneGroups||[]).reduce((t,o)=>t+o.scenes.length,0)}get groupsWithScenes(){return(this.sceneGroups||[]).filter(t=>t.scenes.length).length}get scenesToCheck(){return(this.sceneGroups||[]).flatMap(t=>t.scenes).filter(re).length}get devicesInAGroup(){return new Set(this.rows.flatMap(t=>t.members.map(o=>o.nwkId))).size}get groupableNotInAGroup(){let t=new Set(this.rows.flatMap(o=>o.members.map(l=>l.nwkId)));return new Set([...this.groupable.values()].map(o=>o.nwkId).filter(o=>!t.has(o))).size}get groupsWithCoordinator(){return this.rows.filter(t=>t.coordinator).length}get groupsNeedingAttention(){return this.rows.filter(t=>t.down>0).length}get filteredRows(){let t=this.search.trim().toLowerCase();return t?this.rows.filter(o=>o.group.GroupName.toLowerCase().includes(t)||o.group._GroupId.toLowerCase().includes(t)||o.members.some(l=>this.matches(l,t))):this.rows}select(t){if(this.draft&&this.changes>0&&t!==(this.draft.id??`new`)){this.pendingSelect=t;return}this.open(t)}confirmSwitch(){let t=this.pendingSelect;this.pendingSelect=null,this.open(t)}get selectedRow(){return this.rows.find(t=>t.group._GroupId===this.draft?.id)}get changes(){return this.draft?this.draft.members.filter(t=>t.status!==`kept`).length+(this.draft.name.trim()!==this.draft.baseName?1:0)+(this.draft.coordinator!==this.draft.baseCoordinator?1:0):0}get membersHidden(){return this.membersCollapsed&&!!this.draft?.id}toggleMembers(){this.membersCollapsed=!this.membersCollapsed,ge(st,this.membersCollapsed)}get membersAfterSave(){return this.draft?this.draft.members.filter(t=>t.status!==`removed`).length:0}get valid(){return!!this.draft&&!!this.draft.name.trim()&&!this.requestedIdProblem&&(this.membersAfterSave>0||this.draft.coordinator)}get requestedId(){let t=this.draft?.requestedId.trim().toLowerCase();return t?t.padStart(4,`0`):null}get requestedIdProblem(){let t=this.requestedId;return t?Oi.test(t)?parseInt(t,16)===0||parseInt(t,16)>Ti?`group.page.id.reserved`:this.rows.some(o=>o.group._GroupId===t)?`group.page.id.inuse`:null:`group.page.id.invalid`:null}get candidates(){if(!this.draft)return[];let t=this.addSearch.trim().toLowerCase(),o=new Set(this.draft.members.map(l=>l.key));return[...this.groupable.values()].filter(l=>!o.has(l.key)&&(!t||this.matches(l,t))).sort((l,m)=>this.addLabel(l).localeCompare(this.addLabel(m))||l.key.localeCompare(m.key))}addLabel(t){return t.widgets.join(` · `)||t.deviceName||t.nwkId}openAdd(){this.addOpen=!0,this.addActive=0}onAddSearch(){this.addOpen=!0,this.addActive=0}onAddKey(t){let o=this.addOpen?this.candidates.length:0;switch(t.key){case`ArrowDown`:case`ArrowUp`:if(t.preventDefault(),!this.addOpen){this.openAdd();return}o&&(this.addActive=(this.addActive+(t.key===`ArrowDown`?1:o-1))%o,this.showActive());break;case`Enter`:o&&(t.preventDefault(),this.add(this.candidates[Math.min(this.addActive,o-1)]));break;case`Escape`:this.addOpen&&(t.preventDefault(),this.addOpen=!1)}}toggleRemove(t){let o=this.draft;o&&(t.status===`added`?o.members=o.members.filter(l=>l!==t):t.status=t.status===`removed`?`kept`:`removed`)}add(t){this.draft&&(this.draft.members.push(x(w({},t),{status:`added`})),this.addSearch=``,this.addActive=Math.min(this.addActive,Math.max(this.candidates.length-1,0)))}showActive(){setTimeout(()=>document.getElementById(`group-add-`+this.addActive)?.scrollIntoView({block:`nearest`}))}discard(){this.open(this.draft?.id??null)}save(){let t=this.draft;if(!t||!this.valid||this.saving)return;let o=t.id?this.rows.map(l=>l.group._GroupId===t.id?this.payloadOfDraft(t):this.payloadOf(l)):[this.payloadOfDraft(t)];this.send(o,t.id??this.requestedId,t.name.trim())}delete(){let t=this.draft?.id;!t||this.saving||(this.confirmDelete=!1,this.send(this.rows.filter(o=>o.group._GroupId!==t).map(o=>this.payloadOf(o)),t,null))}load(t=this.draft?.id??null,o=null){this.subs.sink=Ls({available:this.apiService.getZGroupDevicesAvalaible().pipe(X(()=>ge$1([]))),groups:this.apiService.getZGroups().pipe(X(()=>ge$1([]))),devices:this.apiService.getZDevices().pipe(X(()=>ge$1([])))}).subscribe(({available:l,groups:m,devices:S})=>{this.devices=new Map((S||[]).map(O=>[O._NwkId,O])),this.readGroupable(l||[]),this.rows=(Array.isArray(m)?m:[]).map(O=>this.toRow(O)).sort((O,ut)=>O.group._GroupId.localeCompare(ut.group._GroupId)),this.endpoints=new Map([...this.rows.flatMap(O=>O.members),...this.groupable.values()].map(O=>[R(O.ieee,O.ep),O])),this.loaded=!0,this.readScenes();let Ge=(o?[...this.rows].reverse().find(O=>O.group.GroupName===o)?.group._GroupId:null)??t;(!this.draft||this.changes===0)&&this.open(this.rows.some(O=>O.group._GroupId===Ge)?Ge:this.rows[0]?.group._GroupId??null)})}send(t,o,l){this.saving=!0;let m=!!this.requestedId;(m?this.apiService.createZGroupWithId(t):this.apiService.putZGroups(t)).subscribe({next:()=>{this.saving=!1,this.sent=!0,this.toastr.success(this.translate.instant(`api.global.succes.saved.notify`)),this.apiService.getRestartNeeded().subscribe(S=>{this.restartNeeded=S?.RestartNeeded>0,this.restartNeeded&&this.headerService.setRestart(!0)}),this.draft=null,Pi.forEach(S=>{this.subs.sink=mn$1(S).subscribe(()=>this.load(o,l&&!o?l:null))})},error:S=>{if(this.saving=!1,m){let k=Ni[S?.error?.error];this.toastr.error(k?this.translate.instant(k):S?.status+` `+S?.statusText,this.translate.instant(`api.global.error.notify`))}}})}open(t){if(this.focusScene?.groupId!==t&&(this.focusScene=null),this.confirmDelete=!1,this.addSearch=``,t===`new`){this.draft={id:null,requestedId:``,name:``,coordinator:!1,members:[],baseName:``,baseCoordinator:!1};return}let o=this.rows.find(l=>l.group._GroupId===t);this.draft=o?{id:o.group._GroupId,requestedId:``,name:o.group.GroupName,coordinator:o.coordinator,members:o.members.map(l=>x(w({},l),{status:`kept`})),baseName:o.group.GroupName,baseCoordinator:o.coordinator}:null}readGroupable(t){this.groupable=/* @__PURE__ */ new Map,t.forEach((o,l)=>{if(l===0||o._NwkId===`0000`){this.coordinatorNwkId=o._NwkId||`0000`,this.coordinatorIeee=o.WidgetList?.[0]?.IEEE??``;return}(o.WidgetList||[]).forEach(m=>{let S=Pe(o._NwkId,m.Ep),k=this.groupable.get(S)??this.endpoint(o._NwkId,m.Ep,m.IEEE,!0);m.Name&&!k.widgets.includes(m.Name)&&k.widgets.push(m.Name),this.groupable.set(S,k)})})}toRow(t){let o$1=[],l=!1;return(t.Devices||[]).forEach(m=>{if(m._NwkId===this.coordinatorNwkId||m._NwkId===`0000`){l=!0;return}let S=Pe(m._NwkId,m.Ep);o$1.some(k=>k.key===S)||o$1.push(this.groupable.get(S)??this.endpoint(m._NwkId,m.Ep,m.IEEE,!1))}),{group:t,members:o$1,coordinator:l,down:o$1.filter(m=>o(s(m.health))).length}}endpoint(t,o,l,m){let S=this.devices.get(t);return{key:Pe(t,o),nwkId:t,ep:o,ieee:l||S?.IEEE||``,widgets:[],deviceName:S?.ZDeviceName||t,model:S?.Model||``,health:S?.Health??``,groupable:m}}payloadOf(t){return{_GroupId:t.group._GroupId,GroupName:t.group.GroupName,coordinatorInside:t.coordinator,devicesSelected:(t.group.Devices||[]).map(o=>({_NwkId:o._NwkId,Ep:o.Ep,IEEE:o.IEEE}))}}payloadOfDraft(t){let o=t.members.filter(l=>l.status!==`removed`).map(l=>({_NwkId:l.nwkId,Ep:l.ep,IEEE:l.ieee}));if(t.coordinator){let l=(this.selectedRow?.group.Devices||[]).find(m=>m._NwkId===this.coordinatorNwkId||m._NwkId===`0000`);o.push({_NwkId:l?._NwkId??this.coordinatorNwkId,Ep:l?.Ep??`01`,IEEE:l?.IEEE||this.coordinatorIeee})}return x(w(w({},t.id?{_GroupId:t.id}:{}),this.requestedId?{requestedGroupId:this.requestedId}:{}),{GroupName:t.name.trim(),coordinatorInside:t.coordinator,devicesSelected:o})}matches(t,o){return[t.deviceName,t.model,t.nwkId,...t.widgets].some(l=>(l||``).toLowerCase().includes(o))}static ɵfac=function(o){return new(o||n)(He(ete),He(R$1),He(sx),He(no))};static ɵcmp=$u({type:n,selectors:[[`app-group`]],standalone:!1,features:[wD],decls:17,vars:8,consts:[[`active`,`group`],[1,`page-head`],[1,`lead-text`],[`href`,`https://zigbeefordomoticz.github.io/wiki/en-eng/WebUI_Management#group-management`,`target`,`_blank`],[`role`,`status`,1,`figures`],[1,`figure`],[1,`figure-label`],[1,`dot`,`dot-secondary`],[1,`figure-value`],[1,`figure-detail`],[1,`figure-detail`,`figure-actions`],[`type`,`button`,1,`btn`,`btn-outline-primary`,`btn-sm`,3,`click`,`disabled`],[`routerLink`,`/admin`,3,`queryParams`],[`role`,`status`,1,`alert`,`alert-info`],[`translate`,`admin.groups.starting.title`],[`translate`,`admin.groups.starting.text`],[`role`,`status`,1,`alert`,`alert-warning`,`d-flex`,`flex-wrap`,`gap-2`,`align-items-center`,`justify-content-between`],[`translate`,`admin.groups.off.title`],[`translate`,`admin.groups.off.text`],[`routerLink`,`/settings`,1,`btn`,`btn-outline-dark`],[`role`,`status`,1,`alert`,`alert-info`,`d-flex`,`gap-2`,`align-items-start`],[`aria-hidden`,`true`,1,`fa`,`fa-circle-info`,`mt-1`],[`type`,`button`,1,`btn-close`,`ms-auto`,3,`click`],[1,`fw-semibold`,`mt-1`],[`role`,`group`,1,`btn-group`,`btn-group-sm`,`view-switch`],[`type`,`button`,1,`btn`,3,`click`],[3,`changed`,`openScene`,`groups`,`endpoints`],[1,`group-layout`],[1,`card`,`group-list`],[1,`list-head`],[1,`card-title`,`mb-0`],[`type`,`button`,1,`btn`,`btn-primary`,`btn-sm`,3,`click`],[`aria-hidden`,`true`,1,`fa`,`fa-plus`,`me-1`],[1,`list-search`],[`type`,`search`,1,`form-control`,`form-control-sm`,3,`ngModelChange`,`ngModel`,`placeholder`],[1,`list-unstyled`,`mb-0`],[1,`card`,`group-editor`],[1,`hint`,`p-3`,`mb-0`],[1,`fa`,`fa-sync`,`fa-spin`,`me-2`],[`type`,`button`,`aria-current`,`true`,1,`group-item`,`active`],[1,`hint`],[`type`,`button`,1,`group-item`,3,`click`],[1,`min-w-0`],[1,`d-block`,`text-break`],[1,`font-monospace`],[1,`badge`,`rounded-pill`,`health-warning`],[1,`badge`,`rounded-pill`,`health-success`],[1,`badge`,`rounded-pill`,`health-secondary`],[`role`,`alertdialog`,`aria-live`,`polite`,1,`confirm-row`],[1,`d-flex`,`gap-2`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,`btn-sm`,3,`click`],[`type`,`button`,1,`btn`,`btn-danger`,`btn-sm`,3,`click`],[1,`hint`,`p-4`,`mb-0`],[1,`editor-head`],[1,`flex-grow-1`],[`for`,`groupName`,1,`form-label`,`fw-semibold`,`small`,`mb-1`],[`id`,`groupName`,`type`,`text`,`maxlength`,`64`,1,`form-control`,`name-input`,3,`ngModelChange`,`ngModel`],[1,`facts`],[`for`,`groupId`],[1,`editor-section`],[1,`form-check`,`form-switch`],[`id`,`coordinatorMember`,`type`,`checkbox`,`role`,`switch`,1,`form-check-input`,3,`ngModelChange`,`ngModel`],[`for`,`coordinatorMember`,1,`form-check-label`,`fw-semibold`],[1,`section-title`],[`id`,`group-members`,3,`hidden`],[1,`add-member`],[`type`,`search`,`role`,`combobox`,`autocomplete`,`off`,`aria-autocomplete`,`list`,`aria-controls`,`group-add-list`,1,`form-control`,`form-control-sm`,3,`ngModelChange`,`focus`,`click`,`blur`,`keydown`,`ngModel`,`placeholder`],[1,`editor-actions`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`,`disabled`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`,`disabled`],[1,`badge`,`rounded-pill`,`text-bg-primary`],[`id`,`groupId`,`type`,`text`,`autocomplete`,`off`,`maxlength`,`4`,1,`form-control`,`form-control-sm`,`font-monospace`,`group-id`,3,`ngModelChange`,`placeholder`,`ngModel`],[1,`hint`,`group-id-hint`],[`type`,`button`,`aria-controls`,`group-members`,1,`section-toggle`,3,`click`],[`aria-hidden`,`true`,1,`fa`],[1,`table-responsive`],[1,`table`,`table-sm`,`align-middle`,`mb-0`],[1,`visually-hidden`],[1,`hint`,`font-monospace`],[1,`text-end`],[1,`hint`,`mb-0`],[`id`,`group-add-list`,`role`,`listbox`,1,`candidates`,`list-unstyled`,`mb-0`],[`role`,`option`,1,`candidate`,3,`mousedown`,`mouseenter`,`click`,`id`],[`aria-hidden`,`true`,1,`fa`,`fa-plus`],[1,`hint`,`px-2`,`py-1`],[3,`changed`,`groupId`,`revision`,`enabled`,`endpoints`,`focusScene`],[`role`,`alertdialog`,1,`confirm-row`,`danger`],[`type`,`button`,1,`btn`,`btn-danger`,`btn-sm`,3,`click`,`disabled`],[`type`,`button`,1,`btn`,`btn-outline-danger`,`me-auto`,3,`click`],[1,`hint`,`me-auto`],[`aria-hidden`,`true`,1,`spinner-border`,`spinner-border-sm`,`me-1`]],template:function(o,l){o&1&&(DD(0,Rn,75,39),Qu(1,`app-management-tabs`,0),XD(2,`

`),Pu(3,`div`,1),XD(4,`
  `),Pu(5,`p`,2),XD(6),rL(7,`translate`),Mv(),XD(8,`
  `),Pu(9,`a`,3),XD(10),rL(11,`translate`),Mv(),XD(12,`
`),Mv(),XD(13,`

`),DD(14,Wn,8,0)(15,jn,15,3)(16,Mi,5,3)),o&2&&(ID(!l.starting&&l.enabled?0:-1),xC(6),Lv(aL(7,4,`group.page.lead`)),xC(4),Lv(aL(11,6,`group.page.help`)),xC(4),ID(l.starting?14:l.enabled?16:15))},dependencies:[wh,yp,Lg,Zo,bf,bo,$J,iD,rt,lt,ZJ,cD],styles:[`.hint[_ngcontent-%COMP%]{display:block;font-size:.8125rem;font-weight:400;color:var(--%NS%bs-secondary-color)}.card-title[_ngcontent-%COMP%]{font-size:1rem;font-weight:600}.group-layout[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1rem;align-items:flex-start}.group-list[_ngcontent-%COMP%]{flex:1 1 18rem;max-width:100%;overflow:hidden}.group-editor[_ngcontent-%COMP%]{flex:999 1 34rem;min-width:0}.list-head[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:center;justify-content:space-between;padding:.75rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.list-search[_ngcontent-%COMP%]{padding:.625rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.group-item[_ngcontent-%COMP%]{display:flex;gap:.75rem;align-items:center;justify-content:space-between;width:100%;padding:.625rem 1rem;font:inherit;color:var(--%NS%bs-body-color);text-align:left;background:none;border:0;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.group-item[_ngcontent-%COMP%]:hover{background-color:var(--%NS%bs-tertiary-bg)}.group-item.active[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle);box-shadow:inset 3px 0 0 var(--%NS%bs-primary)}.min-w-0[_ngcontent-%COMP%]{min-width:0}.editor-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem 1rem;align-items:flex-end;padding:1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.editor-head[_ngcontent-%COMP%]   .name-input[_ngcontent-%COMP%]{max-width:24rem}.facts[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 2.5rem;margin:0;padding:.75rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.facts[_ngcontent-%COMP%]   dt[_ngcontent-%COMP%]{font-size:.75rem;font-weight:400;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]   dd[_ngcontent-%COMP%]{margin:0;font-weight:600}.editor-section[_ngcontent-%COMP%]{padding:1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.section-title[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:baseline;justify-content:space-between;margin-bottom:.5rem}.section-title.folded[_ngcontent-%COMP%]{margin-bottom:0}.section-toggle[_ngcontent-%COMP%]{display:inline-flex;gap:.5rem;align-items:baseline;padding:0;font:inherit;color:inherit;cursor:pointer;background:none;border:0}.section-toggle[_ngcontent-%COMP%]   i[_ngcontent-%COMP%]{width:.75rem;font-size:.75rem;color:var(--%NS%bs-secondary-color)}.page-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 1.5rem;align-items:flex-end;justify-content:space-between;margin:0 0 1rem}.page-head[_ngcontent-%COMP%]   .lead-text[_ngcontent-%COMP%]{max-width:48rem;margin:0;color:var(--%NS%bs-secondary-color)}.group-id[_ngcontent-%COMP%]{width:13rem}.group-id-hint[_ngcontent-%COMP%]{margin:0;padding:.5rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.view-switch[_ngcontent-%COMP%]{margin-bottom:.75rem}.figures[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem;margin:1rem 0}.figure[_ngcontent-%COMP%]{flex:1 1 9.5rem;min-width:0;padding:.75rem 1rem;color:var(--%NS%bs-body-color);text-decoration:none;background-color:var(--%NS%bs-body-bg);border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}a.figure[_ngcontent-%COMP%]:hover{border-color:var(--%NS%bs-primary)}.figure-actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;align-items:center;margin-top:.25rem}.figure-warning[_ngcontent-%COMP%]{background-color:var(--%NS%bs-warning-bg-subtle);border-color:var(--%NS%bs-warning-border-subtle)}.figure-label[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:center;font-size:.75rem;font-weight:600;color:var(--%NS%bs-secondary-color);text-transform:uppercase;letter-spacing:.04em}.figure-value[_ngcontent-%COMP%]{margin-top:.25rem;font-size:1.375rem;font-weight:600;line-height:1.2;font-variant-numeric:tabular-nums}.figure-detail[_ngcontent-%COMP%]{min-height:1.2rem;font-size:.8125rem;color:var(--%NS%bs-secondary-color)}tr.added[_ngcontent-%COMP%]   td[_ngcontent-%COMP%]{background-color:var(--%NS%bs-success-bg-subtle)}tr.removed[_ngcontent-%COMP%]   td[_ngcontent-%COMP%]{color:var(--%NS%bs-secondary-color);background-color:var(--%NS%bs-danger-bg-subtle)}.add-member[_ngcontent-%COMP%]{display:flex;flex-direction:column;gap:.375rem;max-width:32rem;margin-top:.875rem}.candidates[_ngcontent-%COMP%]{max-height:15.5rem;overflow-y:auto;border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius)}.candidate[_ngcontent-%COMP%]{display:flex;gap:.625rem;align-items:center;width:100%;padding:.375rem .625rem;font:inherit;color:var(--%NS%bs-body-color);text-align:left;background:none;border:0;cursor:pointer;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.candidate.active[_ngcontent-%COMP%]{background-color:var(--%NS%bs-tertiary-bg)}.candidate[_ngcontent-%COMP%]:last-child{border-bottom:0}.candidate[_ngcontent-%COMP%]   i[_ngcontent-%COMP%]{color:var(--%NS%bs-success)}.confirm-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 1rem;align-items:center;justify-content:space-between;margin:1rem 1rem 0;padding:.625rem .875rem;font-size:.875rem;background-color:var(--%NS%bs-warning-bg-subtle);border:1px solid var(--%NS%bs-warning-border-subtle);border-radius:var(--%NS%bs-border-radius)}.confirm-row.danger[_ngcontent-%COMP%]{background-color:var(--%NS%bs-danger-bg-subtle);border-color:var(--%NS%bs-danger-border-subtle)}.editor-actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;align-items:center;justify-content:flex-end;padding:.75rem 1rem;background-color:var(--%NS%bs-tertiary-bg);border-radius:0 0 var(--%NS%bs-border-radius-lg) var(--%NS%bs-border-radius-lg)}`],changeDetection:1})}return n})();function Pe(n,d){return`${n}/${d}`}var Gi=[{path:``,component:mt,data:{title:`group`}}];var _t=(()=>{class n{static ɵfac=function(o){return new(o||n)};static ɵmod=hi$1({type:n});static ɵinj=Gn$1({imports:[fy.forChild(Gi),fy]})}return n})();var zo=(()=>{class n{static ɵfac=function(o){return new(o||n)};static ɵmod=hi$1({type:n});static ɵinj=Gn$1({imports:[_t,hR,On$1]})}return n})();export{zo as GroupModule};