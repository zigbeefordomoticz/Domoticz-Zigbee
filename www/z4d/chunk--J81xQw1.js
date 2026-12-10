import{A as Nn,An as RD,Bn as Uz,Br as qJ,Dt as $z,Et as $u,Fn as TD,Gn as Wk,Hn as VJ,Ir as nz,J as pD,Kt as Fv,L as bD,Lt as CD,Nn as Sz,Nr as nI,Nt as Be,Qn as YD,Qt as Gn$1,R as bf,Rn as Tt$1,Rr as oL,S as If,Sr as iL,T as Lg,Tn as Pu,Tt as $k,U as hf,V as gf,Vt as DD,Wr as rn$1,Xn as Xz,Y as qo,Zn as Y,Zr as tp,_r as ge$1,an as ID,cn as KD,cr as aL,d as o,di as w,dn as Kr,en as HD,et as wR,fi as x,fn as Kz,ft as R$1,gr as fy,hn as Lv,ii as xv,in as I1,ir as Zz,it as yp,kn as Qu,kt as Ai,lr as ax,mn as Ls,mr as eo,ni as xC,nt as yD,oi as yD$1,p as s,qt as Fz,ri as xO,rr as Yu,rt as yo,t as p,ti as wh,tn as He,tr as Yee,vn as Mv,vr as hi$1,wn as PO,wt as $,xr as iI,yr as hn$1}from"./main-V3YG76CN.js";var Ee=`z4d.group.folded.`;var xt=[`NAME_REQUIRED`,`NAME_INVALID`,`NAME_DUPLICATE`,`TRANSITION_INVALID`,`COMMENT_INVALID`,`MEMBERS_INVALID`,`GROUP_NOT_FOUND`,`SCENE_NOT_FOUND`,`GROUP_NOT_ALLOWED`,`NO_CAPABLE_MEMBER`,`SCENE_ID_EXHAUSTED`,`SCENE_ID_INVALID`,`SCENE_ID_IN_USE`,`SCENE_ID_CHECK_RUNNING`,`COORDINATOR_BUSY`];function xe(n){try{return localStorage.getItem(Ee+n)===`1`}catch(d){return!1}}function ge(n,d){try{d?localStorage.setItem(Ee+n,`1`):localStorage.removeItem(Ee+n)}catch(t){}}function re(n){return n.synced<n.native}function Ce(n){return n.members.some(d=>d.status===`pending`)}function fe(n){return Ce(n)?`secondary`:re(n)?`warning`:`success`}function he(n){return!!n.scan?.running||n.scenes.some(Ce)}function le(n,d){let t=n?.error?.error;return xt.includes(t)?d.instant(`group.scenes.error.`+t):n?.status+` `+n?.statusText}function R(n,d){return`${n}-${d}`}function be(n,d){let t=d.get(R(n.ieee,n.endpoint));return t?.widgets.join(` · `)||n.name||t?.deviceName||n.ieee}function gt(n,d){return this.key(d)}function Ct(n,d){if(n&1){let t=nz();KD(0,`
        `),Pu(1,`label`,3),KD(2,`
          `),Pu(3,`input`,4),tp(`change`,function(){let l=Wk(t).$implicit,m=RD(2);return $k(m.toggle(l))}),Mv(),KD(4,`
          `),Pu(5,`span`,5),KD(6),Pu(7,`span`,6),KD(8),Mv(),KD(9,`
          `),Mv(),KD(10,`
        `),Mv(),KD(11,`
      `)}if(n&2){let t=d.$implicit,o=RD(2);xC(3),xv(`checked`,!o.leftOut.has(o.key(t))),xC(3),Fv(`
            `,o.label(t),`
            `),xC(2),Lv(t.endpoint)}}function ft(n,d){if(n&1&&(KD(0,`
      `),Pu(1,`span`,7),KD(2),Mv(),KD(3,`
    `)),n&2){let t=RD(2);xC(2),Lv(t.hint)}}function ht(n,d){if(n&1&&(KD(0,`
  `),Pu(1,`fieldset`,0),KD(2,`
    `),Pu(3,`legend`,1),KD(4),iL(5,`translate`),Mv(),KD(6,`
    `),Pu(7,`div`,2),KD(8,`
      `),ID(9,Ct,12,3,null,null,gt,!0),Mv(),KD(11,`
    `),CD(12,ft,4,1),Mv(),KD(13,`
`)),n&2){let t=RD();xC(4),Lv(oL(5,2,`group.scenes.devices`)),xC(5),TD(t.devices),xC(3),DD(t.hint?12:-1)}}var Qe=(()=>{class n{devices=[];leftOut=/* @__PURE__ */ new Set;endpoints=/* @__PURE__ */ new Map;hint=``;key(t){return R(t.ieee,t.endpoint)}label(t){return be(t,this.endpoints)}toggle(t){let o=this.key(t);this.leftOut.delete(o)||this.leftOut.add(o)}static ɵfac=function(o){return new(o||n)};static ɵcmp=$u({type:n,selectors:[[`app-scene-device-picker`]],inputs:{devices:`devices`,leftOut:`leftOut`,endpoints:`endpoints`,hint:`hint`},standalone:!1,decls:1,vars:1,consts:[[1,`scene-devices`],[1,`form-label`,`small`,`mb-1`],[1,`scene-device-list`],[1,`form-check`,`mb-0`],[`type`,`checkbox`,1,`form-check-input`,3,`change`,`checked`],[1,`form-check-label`],[1,`hint`,`font-monospace`],[1,`hint`]],template:function(o,l){o&1&&CD(0,ht,14,4),o&2&&DD(l.devices.length>1?0:-1)},dependencies:[qJ],styles:[`.hint[_ngcontent-%COMP%]{display:block;font-size:.8125rem;font-weight:400;color:var(--%NS%bs-secondary-color)}.card-title[_ngcontent-%COMP%]{font-size:1rem;font-weight:600}.group-layout[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1rem;align-items:flex-start}.group-list[_ngcontent-%COMP%]{flex:1 1 18rem;max-width:100%;overflow:hidden}.group-editor[_ngcontent-%COMP%]{flex:999 1 34rem;min-width:0}.list-head[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:center;justify-content:space-between;padding:.75rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.list-search[_ngcontent-%COMP%]{padding:.625rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.group-item[_ngcontent-%COMP%]{display:flex;gap:.75rem;align-items:center;justify-content:space-between;width:100%;padding:.625rem 1rem;font:inherit;color:var(--%NS%bs-body-color);text-align:left;background:none;border:0;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.group-item[_ngcontent-%COMP%]:hover{background-color:var(--%NS%bs-tertiary-bg)}.group-item.active[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle);box-shadow:inset 3px 0 0 var(--%NS%bs-primary)}.min-w-0[_ngcontent-%COMP%]{min-width:0}.editor-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem 1rem;align-items:flex-end;padding:1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.editor-head[_ngcontent-%COMP%]   .name-input[_ngcontent-%COMP%]{max-width:24rem}.facts[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 2.5rem;margin:0;padding:.75rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.facts[_ngcontent-%COMP%]   dt[_ngcontent-%COMP%]{font-size:.75rem;font-weight:400;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]   dd[_ngcontent-%COMP%]{margin:0;font-weight:600}.editor-section[_ngcontent-%COMP%]{padding:1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.section-title[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:baseline;justify-content:space-between;margin-bottom:.5rem}.section-title.folded[_ngcontent-%COMP%]{margin-bottom:0}.section-toggle[_ngcontent-%COMP%]{display:inline-flex;gap:.5rem;align-items:baseline;padding:0;font:inherit;color:inherit;cursor:pointer;background:none;border:0}.section-toggle[_ngcontent-%COMP%]   i[_ngcontent-%COMP%]{width:.75rem;font-size:.75rem;color:var(--%NS%bs-secondary-color)}.scene-devices[_ngcontent-%COMP%]{flex:1 1 100%;min-width:0;margin:0}.scene-device-list[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.25rem 1.25rem}.scene-device-list[_ngcontent-%COMP%]   .hint[_ngcontent-%COMP%]{display:inline}`],changeDetection:1})}return n})();var Ie=n=>({date:n});var et=(n,d)=>d.ieee+d.endpoint;function St(n,d){if(n&1&&(KD(0),iL(1,`date`),iL(2,`translate`)),n&2){let t=RD();Fv(`
    `,aL(2,4,`group.scenes.info.recalled`,Zz(7,Ie,aL(1,1,t.scene.lastRecalled*1e3,`dd/MM/yyyy HH:mm`))),`
  `)}}function wt(n,d){n&1&&(KD(0),iL(1,`translate`)),n&2&&Fv(`
    `,oL(1,1,`group.scenes.info.neverrecalled`),`
  `)}function yt(n,d){n&1&&(KD(0,`
              `),Pu(1,`span`,9),KD(2),iL(3,`translate`),Mv(),KD(4,`
            `)),n&2&&(xC(2),Lv(oL(3,1,`group.scenes.status.direct`)))}function Et(n,d){if(n&1&&(KD(0,`
              `),Pu(1,`span`,10),KD(2),Mv(),KD(3,`
            `)),n&2){let t=RD().$implicit,o=RD();xC(2),Lv(o.problem(t))}}function It(n,d){if(n&1&&(KD(0,`
              `),Pu(1,`span`),KD(2),iL(3,`translate`),Mv(),KD(4,`
            `)),n&2){let t=RD().$implicit;xC(),Sz(Uz(`badge rounded-pill health-`,t.status===`synced`?`success`:`secondary`)),xC(),Fv(`
                `,oL(3,4,`group.scenes.status.`+t.status),`
              `)}}function Mt(n,d){if(n&1&&(KD(0),iL(1,`date`)),n&2){let t=RD().$implicit;Fv(`
              `,aL(1,1,t.lastCheck*1e3,`dd/MM HH:mm`),`
            `)}}function kt(n,d){if(n&1&&KD(0),n&2){let t=d;YD(`
              `,t.used,` / `,t.total??`?`,`
            `)}}function Ot(n,d){if(n&1&&(KD(0,`
              `),Pu(1,`span`),KD(2),iL(3,`healthLabel`),iL(4,`translate`),Mv(),KD(5,`
            `)),n&2){let t=d,o=RD(2);xC(),Sz(Uz(`badge rounded-pill health-`,o.healthTone(t))),xC(),Lv(oL(4,6,oL(3,4,t)))}}function Tt(n,d){if(n&1&&(KD(0,`
        `),Pu(1,`tr`),KD(2,`
          `),Pu(3,`td`),KD(4),Mv(),KD(5,`
          `),Pu(6,`td`),KD(7),Pu(8,`span`,4),KD(9),Mv(),KD(10,`
          `),Mv(),KD(11,`
          `),Pu(12,`td`,5),KD(13),Mv(),KD(14,`
          `),Pu(15,`td`,6),KD(16),Mv(),KD(17,`
          `),Pu(18,`td`),KD(19,`
            `),CD(20,yt,5,3)(21,Et,4,1)(22,It,5,6),Mv(),KD(23,`
          `),Pu(24,`td`,7),KD(25,`
            `),CD(26,Mt,2,4),Mv(),KD(27,`
          `),Pu(28,`td`,8),iL(29,`translate`),KD(30,`
            `),CD(31,kt,1,2),Mv(),KD(32,`
          `),Pu(33,`td`),KD(34,`
            `),CD(35,Ot,6,8),Mv(),KD(36,`
        `),Mv(),KD(37,`
      `)),n&2){let t,o,l=d.$implicit,m=RD();xC(4),Lv(m.label(l)),xC(3),Fv(`
            `,m.endpoint(l)?.model||l.name,`
            `),xC(2),Lv(l.nwkId),xC(4),Lv(l.endpoint),xC(3),Lv(m.state(l)),xC(4),DD(l.capability===`fallback`?20:l.status===`failed`?21:22),xC(6),DD(l.lastCheck?26:-1),xC(2),xv(`title`,oL(29,10,`group.scenes.slots.hint`)),xC(3),DD((t=l.sceneSlots)?31:-1,t),xC(4),DD((o=m.endpoint(l)?.health)?35:-1,o)}}function Nt(n,d){if(n&1&&(KD(0,`
              `),Pu(1,`span`),KD(2),iL(3,`healthLabel`),iL(4,`translate`),Mv(),KD(5,`
            `)),n&2){let t=d,o=RD(2);xC(),Sz(Uz(`badge rounded-pill health-`,o.healthTone(t))),xC(),Lv(oL(4,6,oL(3,4,t)))}}function Pt(n,d){if(n&1&&(KD(0,`
        `),Pu(1,`tr`),KD(2,`
          `),Pu(3,`td`),KD(4),Mv(),KD(5,`
          `),Pu(6,`td`),KD(7),Mv(),KD(8,`
          `),Pu(9,`td`,5),KD(10),Mv(),KD(11,`
          `),Pu(12,`td`,11),KD(13,`
            `),Pu(14,`span`,9),KD(15),iL(16,`translate`),Mv(),KD(17,`
          `),Mv(),KD(18,`
          `),Pu(19,`td`),KD(20,`
            `),CD(21,Nt,6,8),Mv(),KD(22,`
        `),Mv(),KD(23,`
      `)),n&2){let t,o=d.$implicit,l=RD();xC(4),Lv(l.label(o)),xC(3),Lv(l.endpoint(o)?.model||o.name),xC(3),Lv(o.endpoint),xC(5),Lv(oL(16,5,`group.scenes.missing`)),xC(6),DD((t=l.endpoint(o)?.health)?21:-1,t)}}function Gt(n,d){n&1&&(KD(0,`
  `),Pu(1,`p`,12),KD(2),iL(3,`translate`),Mv(),KD(4,`
`)),n&2&&(xC(2),Lv(oL(3,1,`group.scenes.state.hint`)))}var Bt=[`timeout`,`interrupted`,`absent`,`89`];var Se=(()=>{class n{translate;scene;endpoints=/* @__PURE__ */ new Map;showHint=!0;healthTone=bD;constructor(t){this.translate=t}endpoint(t){return this.endpoints.get(R(t.ieee,t.endpoint))}label(t){return be(t,this.endpoints)}problem(t){return t.status!==`failed`?null:Bt.includes(t.error??``)?this.translate.instant(`group.scenes.failed.`+t.error):this.translate.instant(`group.scenes.failed.code`,{code:t.error})}state(t){let o=t.snapshot;return o&&(o.lift!==void 0||o.tilt!==void 0)?this.position(o):!o||o.onOff===null&&o.level===null?this.translate.instant(t.capability===`fallback`?`group.scenes.direct.unknown`:`group.scenes.state.unknown`):o.onOff===0?this.translate.instant(`group.scenes.direct.off`):o.level===null?this.translate.instant(`group.scenes.direct.on`):this.translate.instant(`group.scenes.direct.level`,{percent:Math.round(o.level*100/254)})}position(t){return[t.lift!==void 0?[`group.scenes.direct.lift`,t.lift]:null,t.tilt!==void 0?[`group.scenes.direct.tilt`,t.tilt]:null].filter(m=>m!==null).map(([m,S])=>this.translate.instant(m,{percent:S})).join(` · `)}static ɵfac=function(o){return new(o||n)(He(eo))};static ɵcmp=$u({type:n,selectors:[[`app-scene-members`]],inputs:{scene:`scene`,endpoints:`endpoints`,showHint:`showHint`},standalone:!1,decls:62,vars:47,consts:[[1,`hint`,`mb-1`],[1,`table-responsive`],[1,`table`,`table-sm`,`align-middle`,`mb-1`],[3,`title`],[1,`hint`,`font-monospace`],[1,`font-monospace`],[1,`state`],[1,`text-nowrap`],[1,`text-nowrap`,3,`title`],[1,`hint`],[1,`badge`,`rounded-pill`,`health-warning`],[`colspan`,`4`],[1,`hint`,`mb-0`]],template:function(o,l){o&1&&(Pu(0,`p`,0),KD(1),iL(2,`date`),iL(3,`translate`),iL(4,`date`),iL(5,`translate`),CD(6,St,3,9)(7,wt,2,3),Mv(),KD(8,`

`),Pu(9,`div`,1),KD(10,`
  `),Pu(11,`table`,2),KD(12,`
    `),Pu(13,`thead`),KD(14,`
      `),Pu(15,`tr`),KD(16,`
        `),Pu(17,`th`),KD(18),iL(19,`translate`),Mv(),KD(20,`
        `),Pu(21,`th`),KD(22),iL(23,`translate`),Mv(),KD(24,`
        `),Pu(25,`th`),KD(26),iL(27,`translate`),Mv(),KD(28,`
        `),Pu(29,`th`),KD(30),iL(31,`translate`),Mv(),KD(32,`
        `),Pu(33,`th`),KD(34),iL(35,`translate`),Mv(),KD(36,`
        `),Pu(37,`th`),KD(38),iL(39,`translate`),Mv(),KD(40,`
        `),Pu(41,`th`,3),iL(42,`translate`),KD(43),iL(44,`translate`),Mv(),KD(45,`
        `),Pu(46,`th`),KD(47),iL(48,`translate`),Mv(),KD(49,`
      `),Mv(),KD(50,`
    `),Mv(),KD(51,`
    `),Pu(52,`tbody`),KD(53,`
      `),ID(54,Tt,38,12,null,null,et),ID(56,Pt,24,7,null,null,et),Mv(),KD(58,`
  `),Mv(),KD(59,`
`),Mv(),KD(60,`
`),CD(61,Gt,5,3)),o&2&&(xC(),YD(`
  `,aL(3,16,l.scene.discovered?`group.scenes.info.found`:`group.scenes.info.created`,Zz(43,Ie,aL(2,13,l.scene.createdAt*1e3,`dd/MM/yyyy HH:mm`))),`
  \xB7
  `,aL(5,22,`group.scenes.info.changed`,Zz(45,Ie,aL(4,19,l.scene.updatedAt*1e3,`dd/MM/yyyy HH:mm`))),`
  \xB7
  `),xC(5),DD(l.scene.lastRecalled?6:7),xC(12),Lv(oL(19,25,`group.page.col.widget`)),xC(4),Lv(oL(23,27,`group.page.col.device`)),xC(4),Lv(oL(27,29,`group.page.col.ep`)),xC(4),Lv(oL(31,31,`group.scenes.col.state`)),xC(4),Lv(oL(35,33,`group.scenes.col.status`)),xC(4),Lv(oL(39,35,`group.scenes.col.check`)),xC(3),xv(`title`,oL(42,37,`group.scenes.slots.hint`)),xC(2),Lv(oL(44,39,`group.scenes.col.slots`)),xC(4),Lv(oL(48,41,`group.page.col.health`)),xC(7),TD(l.scene.members),xC(2),TD(l.scene.missing),xC(5),DD(l.showHint?61:-1))},dependencies:[I1,qJ,yD],styles:[`.hint[_ngcontent-%COMP%]{display:block;font-size:.8125rem;font-weight:400;color:var(--%NS%bs-secondary-color)}.state[_ngcontent-%COMP%]:first-letter{text-transform:uppercase}table[_ngcontent-%COMP%], td[_ngcontent-%COMP%], th[_ngcontent-%COMP%]{background-color:transparent}`],changeDetection:1})}return n})();var Oe=n=>({count:n});var Te=n=>({name:n});var Vt=(n,d)=>({found:n,members:d});var at=n=>({names:n});var Ft=(n,d)=>({id:n,name:d});var Dt=(n,d,t)=>({id:n,name:d,reason:t});var At=n=>({id:n});var Lt=(n,d)=>d.sceneId;function Rt(n,d){n&1&&(KD(0,`
                `),Qu(1,`i`,9),KD(2,`
              `))}function Wt(n,d){if(n&1){let t=nz();KD(0,`
            `),Pu(1,`button`,8),iL(2,`translate`),tp(`click`,function(){Wk(t);let l=RD(3);return $k(l.scan())}),KD(3,`
              `),CD(4,Rt,3,0),KD(5),iL(6,`translate`),Mv(),KD(7,`
          `)}if(n&2){let t=RD(3);xC(),xv(`title`,oL(2,4,`group.scenes.scan.hint`))(`disabled`,t.busy||t.scanning),xC(3),DD(t.scanning?4:-1),xC(),Fv(`
              `,oL(6,6,t.scanning?`group.scenes.scan.running`:`group.scenes.scan`),`
            `)}}function jt(n,d){if(n&1&&(KD(0,`
        `),Pu(1,`span`,6),KD(2,`
          `),Pu(3,`span`,7),KD(4),iL(5,`translate`),Mv(),KD(6,`
          `),CD(7,Wt,8,8),Mv(),KD(8,`
      `)),n&2){let t=RD(2);xC(4),Lv(aL(5,2,`group.scenes.count`,Zz(5,Oe,t.view.scenes.length))),xC(3),DD(t.view.capable?7:-1)}}function Ht(n,d){n&1&&(KD(0,`
        `),Pu(1,`p`,10),KD(2),iL(3,`translate`),Mv(),KD(4,`
      `)),n&2&&(xC(2),Lv(oL(3,1,`group.scenes.restart`)))}function zt(n,d){n&1&&(KD(0,`
        `),Pu(1,`p`,10),Qu(2,`i`,11),KD(3),iL(4,`translate`),Mv(),KD(5,`
      `)),n&2&&(xC(3),Lv(oL(4,1,`group.page.loading`)))}function $t(n,d){if(n&1&&(KD(0,`
        `),Pu(1,`p`,10),KD(2),iL(3,`translate`),Mv(),KD(4,`
      `)),n&2){let t=RD(2);xC(2),Lv(aL(3,1,`group.scenes.notcapable`,Zz(4,Te,t.view.groupName)))}}function Ut(n,d){if(n&1&&(KD(0),iL(1,`translate`)),n&2){let t=RD(4);Fv(`
              `,aL(1,1,`group.scenes.scan.noanswer`,Zz(4,at,t.view.scan.noAnswer.join(`, `))),`
            `)}}function qt(n,d){if(n&1&&(KD(0,`
          `),Pu(1,`p`,12),KD(2),iL(3,`translate`),CD(4,Ut,2,6),Mv(),KD(5,`
        `)),n&2){let t=RD(3);xC(2),Fv(`
            `,aL(3,2,`group.scenes.scan.result`,Kz(5,Vt,t.view.scan.found,t.view.scan.members)),`
            `),xC(2),DD(t.view.scan.noAnswer.length?4:-1)}}function Kt(n,d){if(n&1&&(KD(0,`
          `),Pu(1,`p`,12),KD(2,`
            `),Qu(3,`i`,9),KD(4),iL(5,`translate`),Mv(),KD(6,`
        `)),n&2){let t=RD(3);xC(4),Fv(`
            `,aL(5,1,`group.scenes.check.running`,Kz(4,Ft,t.view.scan?.capture?.sceneId,t.view.scan?.capture?.name)),`
          `)}}function Zt(n,d){if(n&1&&(KD(0,`
          `),Pu(1,`div`,13),KD(2),iL(3,`translate`),Mv(),KD(4,`
        `)),n&2){let t=RD(3);xC(2),Fv(`
            `,aL(3,1,`group.scenes.check.refused`,Xz(4,Dt,t.view.scan?.capture?.sceneId,t.view.scan?.capture?.name,t.refusal)),`
          `)}}function Xt(n,d){n&1&&(KD(0,`
                        `),Pu(1,`span`,7),KD(2),iL(3,`translate`),Mv(),KD(4,`
                      `)),n&2&&(xC(2),Lv(oL(3,1,`group.scenes.discovered`)))}function Jt(n,d){if(n&1&&(KD(0,`
                        `),Pu(1,`span`,25),KD(2),Mv(),KD(3,`
                      `)),n&2){let t=RD().$implicit;xC(2),Lv(t.comment)}}function Yt(n,d){n&1&&(KD(0),iL(1,`translate`)),n&2&&Fv(`
                        `,oL(1,1,`group.scenes.transition.unknown`),`
                      `)}function Qt(n,d){if(n&1&&(KD(0),iL(1,`translate`)),n&2){let t=RD().$implicit;Fv(`
                        `,aL(1,1,`group.scenes.seconds`,Zz(4,Oe,t.transitionTime)),`
                      `)}}function en(n,d){if(n&1&&(KD(0,`
                        `),Pu(1,`span`,7),KD(2),iL(3,`translate`),Mv(),KD(4,`
                      `)),n&2){let t=RD().$implicit;xC(2),Lv(aL(3,1,`group.scenes.missing.short`,Zz(4,Oe,t.missing.length)))}}function tn(n,d){if(n&1){let t=nz();KD(0,`
                          `),Pu(1,`button`,23),tp(`click`,function(){Wk(t);let l=RD().$implicit,m=RD(4);return $k(m.retry(l))}),KD(2),iL(3,`translate`),Mv(),KD(4,`
                        `)}if(n&2){let t=RD(5);xC(),xv(`disabled`,t.busy),xC(),Fv(`
                            `,oL(3,2,`group.scenes.retry`),`
                          `)}}function nn(n,d){if(n&1){let t=nz();KD(0,`
                    `),Pu(1,`tr`),KD(2,`
                      `),Pu(3,`td`,26),KD(4,`
                        `),Pu(5,`div`,27),KD(6,`
                          `),Pu(7,`input`,28),iL(8,`translate`),xO(),iI(`ngModelChange`,function(l){Wk(t);let m=RD(5);return Fz(m.editing.name,l)||(m.editing.name=l),$k(l)}),Mv(),KD(9,`
                          `),Pu(10,`input`,29),iL(11,`translate`),iL(12,`translate`),xO(),iI(`ngModelChange`,function(l){Wk(t);let m=RD(5);return Fz(m.editing.comment,l)||(m.editing.comment=l),$k(l)}),Mv(),KD(13,`
                          `),Qu(14,`app-scene-device-picker`,30),iL(15,`translate`),KD(16,`
                          `),Pu(17,`span`,31),KD(18,`
                            `),Pu(19,`button`,32),tp(`click`,function(){Wk(t);let l=RD(5);return $k(l.closeForms())}),KD(20),iL(21,`translate`),Mv(),KD(22,`
                            `),Pu(23,`button`,33),tp(`click`,function(){Wk(t);let l=RD(5);return $k(l.edit())}),KD(24),iL(25,`translate`),Mv(),KD(26,`
                          `),Mv(),KD(27,`
                        `),Mv(),KD(28,`
                      `),Mv(),KD(29,`
                    `),Mv(),KD(30,`
                  `)}if(n&2){let t=RD(5);xC(7),nI(`ngModel`,t.editing.name),xv(`maxlength`,t.maxNameLength),Yu(`aria-label`,oL(8,14,`group.scenes.new.name`)),PO(),xC(3),nI(`ngModel`,t.editing.comment),xv(`maxlength`,t.maxCommentLength)(`placeholder`,oL(11,16,`group.scenes.comment`)),Yu(`aria-label`,oL(12,18,`group.scenes.comment`)),PO(),xC(4),xv(`devices`,t.editing.scene.members)(`leftOut`,t.editing.leftOut)(`endpoints`,t.endpoints)(`hint`,oL(15,20,`group.scenes.devices.out`)),xC(6),Fv(`
                              `,oL(21,22,`group.page.cancel`),`
                            `),xC(3),xv(`disabled`,t.busy||!t.editing.name.trim()||!t.hasNative(t.editing.scene.members,t.editing.leftOut)),xC(),Fv(`
                              `,oL(25,24,`group.scenes.save`),`
                            `)}}function on(n,d){if(n&1){let t=nz();KD(0,`
                    `),Pu(1,`tr`),KD(2,`
                      `),Pu(3,`td`,26),KD(4,`
                        `),Pu(5,`div`,34),KD(6,`
                          `),Pu(7,`span`),KD(8),iL(9,`translate`),Mv(),KD(10,`
                          `),Pu(11,`label`,35),KD(12),iL(13,`translate`),Pu(14,`input`,36),xO(),iI(`ngModelChange`,function(l){Wk(t);let m=RD(5);return Fz(m.recapturing.transition,l)||(m.recapturing.transition=l),$k(l)}),Mv(),KD(15,`
                          `),Mv(),KD(16,`
                          `),Qu(17,`app-scene-device-picker`,30),iL(18,`translate`),KD(19,`
                          `),Pu(20,`span`,31),KD(21,`
                            `),Pu(22,`button`,32),tp(`click`,function(){Wk(t);let l=RD(5);return $k(l.closeForms())}),KD(23),iL(24,`translate`),Mv(),KD(25,`
                            `),Pu(26,`button`,33),tp(`click`,function(){Wk(t);let l=RD(5);return $k(l.recapture())}),KD(27),iL(28,`translate`),Mv(),KD(29,`
                          `),Mv(),KD(30,`
                        `),Mv(),KD(31,`
                      `),Mv(),KD(32,`
                    `),Mv(),KD(33,`
                  `)}if(n&2){let t=RD().$implicit,o=RD(4);xC(8),Lv(aL(9,11,`group.scenes.recapture.confirm`,Zz(22,Te,t.name))),xC(4),Fv(`
                            `,oL(13,14,`group.scenes.new.transition`),`
                            `),xC(2),xv(`max`,o.maxTransition),nI(`ngModel`,o.recapturing.transition),PO(),xC(3),xv(`devices`,o.view.members)(`leftOut`,o.recapturing.leftOut)(`endpoints`,o.endpoints)(`hint`,oL(18,16,`group.scenes.devices.out`)),xC(6),Fv(`
                              `,oL(24,18,`group.page.cancel`),`
                            `),xC(3),xv(`disabled`,o.busy||!o.validTransition(o.recapturing.transition)||!o.hasNative(o.view.members,o.recapturing.leftOut)),xC(),Fv(`
                              `,oL(28,20,`group.scenes.recapture.yes`),`
                            `)}}function an(n,d){if(n&1){let t=nz();KD(0,`
                    `),Pu(1,`tr`),KD(2,`
                      `),Pu(3,`td`,26),KD(4,`
                        `),Pu(5,`div`,37),KD(6,`
                          `),Pu(7,`span`),KD(8),iL(9,`translate`),Mv(),KD(10,`
                          `),Pu(11,`span`,31),KD(12,`
                            `),Pu(13,`button`,32),tp(`click`,function(){Wk(t);let l=RD(5);return $k(l.closeForms())}),KD(14),iL(15,`translate`),Mv(),KD(16,`
                            `),Pu(17,`button`,38),tp(`click`,function(){Wk(t);let l=RD(5);return $k(l.delete())}),KD(18),iL(19,`translate`),Mv(),KD(20,`
                          `),Mv(),KD(21,`
                        `),Mv(),KD(22,`
                      `),Mv(),KD(23,`
                    `),Mv(),KD(24,`
                  `)}if(n&2){let t=RD().$implicit,o=RD(4);xC(8),Lv(aL(9,4,`group.scenes.delete.confirm`,Zz(11,Te,t.name))),xC(6),Fv(`
                              `,oL(15,7,`group.page.cancel`),`
                            `),xC(3),xv(`disabled`,o.busy),xC(),Fv(`
                              `,oL(19,9,`group.scenes.delete.yes`),`
                            `)}}function rn(n,d){if(n&1&&(KD(0,`
                    `),Pu(1,`tr`,39),KD(2,`
                      `),Pu(3,`td`,26),KD(4,`
                        `),Qu(5,`app-scene-members`,40),KD(6,`
                      `),Mv(),KD(7,`
                    `),Mv(),KD(8,`
                  `)),n&2){let t=RD().$implicit,o=RD(4);xC(5),xv(`scene`,t)(`endpoints`,o.endpoints)}}function ln(n,d){if(n&1){let t=nz();KD(0,`
                  `),Pu(1,`tr`,17),KD(2,`
                    `),Pu(3,`td`),KD(4,`
                      `),Pu(5,`button`,18),tp(`click`,function(){let l=Wk(t).$implicit,m=RD(4);return $k(m.toggle(l))}),KD(6,`
                        `),Qu(7,`i`,19),KD(8,`
                        `),Pu(9,`b`),KD(10),Mv(),KD(11,`
                      `),Mv(),KD(12,`
                      `),Pu(13,`span`,20),KD(14),iL(15,`translate`),Mv(),KD(16,`
                      `),CD(17,Xt,5,3),CD(18,Jt,4,1),Mv(),KD(19,`
                    `),Pu(20,`td`),KD(21,`
                      `),CD(22,Yt,2,3)(23,Qt,2,6),Mv(),KD(24,`
                    `),Pu(25,`td`),KD(26,`
                      `),Pu(27,`span`),KD(28),Mv(),KD(29,`
                      `),CD(30,en,5,6),Mv(),KD(31,`
                    `),Pu(32,`td`),KD(33,`
                      `),Pu(34,`div`,21),KD(35,`
                        `),Pu(36,`button`,22),tp(`click`,function(){let l=Wk(t).$implicit,m=RD(4);return $k(m.recall(l))}),KD(37),iL(38,`translate`),Mv(),KD(39,`
                        `),Pu(40,`button`,23),tp(`click`,function(){let l=Wk(t).$implicit,m=RD(4);return $k(m.startRecapture(l))}),KD(41),iL(42,`translate`),Mv(),KD(43,`
                        `),CD(44,tn,5,4),Pu(45,`button`,23),tp(`click`,function(){let l=Wk(t).$implicit,m=RD(4);return $k(m.startEdit(l))}),KD(46),iL(47,`translate`),Mv(),KD(48,`
                        `),Pu(49,`button`,24),tp(`click`,function(){let l=Wk(t).$implicit,m=RD(4);return $k(m.startDelete(l))}),KD(50),iL(51,`translate`),Mv(),KD(52,`
                      `),Mv(),KD(53,`
                    `),Mv(),KD(54,`
                  `),Mv(),KD(55,`

                  `),CD(56,nn,31,26),CD(57,on,34,24),CD(58,an,25,13),CD(59,rn,9,2)}if(n&2){let t=d.$implicit,o=RD(4);xC(),xv(`id`,`scene-`+t.sceneId),xC(4),Yu(`aria-expanded`,o.expanded.has(t.sceneId)),xC(2),HD(`fa-chevron-right`,!o.expanded.has(t.sceneId))(`fa-chevron-down`,o.expanded.has(t.sceneId)),xC(3),Lv(t.name),xC(4),Lv(aL(15,30,`group.scenes.id`,Zz(41,At,t.sceneId))),xC(3),DD(t.discovered?17:-1),xC(),DD(t.comment?18:-1),xC(4),DD(t.transitionTime===null?22:23),xC(5),Sz(Uz(`badge rounded-pill health-`,o.tone(t))),xC(),YD(`
                        `,t.synced,` / `,t.native,`
                      `),xC(2),DD(t.missing.length?30:-1),xC(6),xv(`disabled`,o.busy),xC(),Fv(`
                          `,oL(38,33,`group.scenes.test`),`
                        `),xC(3),xv(`disabled`,o.busy),xC(),Fv(`
                          `,oL(42,35,`group.scenes.recapture`),`
                        `),xC(3),DD(o.hasFailed(t)?44:-1),xC(),xv(`disabled`,o.busy),xC(),Fv(`
                          `,oL(47,37,`group.scenes.edit`),`
                        `),xC(3),xv(`disabled`,o.busy),xC(),Fv(`
                          `,oL(51,39,`group.scenes.delete`),`
                        `),xC(6),DD(o.editing?.scene.sceneId===t.sceneId?56:-1),xC(),DD(o.recapturing?.sceneId===t.sceneId?57:-1),xC(),DD(o.deleting===t.sceneId?58:-1),xC(),DD(o.expanded.has(t.sceneId)?59:-1)}}function sn(n,d){if(n&1&&(KD(0,`
          `),Pu(1,`div`,14),KD(2,`
            `),Pu(3,`table`,15),KD(4,`
              `),Pu(5,`thead`),KD(6,`
                `),Pu(7,`tr`),KD(8,`
                  `),Pu(9,`th`),KD(10),iL(11,`translate`),Mv(),KD(12,`
                  `),Pu(13,`th`),KD(14),iL(15,`translate`),Mv(),KD(16,`
                  `),Pu(17,`th`),KD(18),iL(19,`translate`),Mv(),KD(20,`
                  `),Pu(21,`th`),KD(22,`
                    `),Pu(23,`span`,16),KD(24),iL(25,`translate`),Mv(),KD(26,`
                  `),Mv(),KD(27,`
                `),Mv(),KD(28,`
              `),Mv(),KD(29,`
              `),Pu(30,`tbody`),KD(31,`
                `),ID(32,ln,60,43,null,null,Lt),Mv(),KD(34,`
            `),Mv(),KD(35,`
          `),Mv(),KD(36,`
        `)),n&2){let t=RD(3);xC(10),Lv(oL(11,4,`group.scenes.col.scene`)),xC(4),Lv(oL(15,6,`group.scenes.col.transition`)),xC(4),Lv(oL(19,8,`group.scenes.col.lights`)),xC(6),Lv(oL(25,10,`group.scenes.col.actions`)),xC(8),TD(t.view.scenes)}}function dn(n,d){n&1&&(KD(0,`
          `),Pu(1,`p`,10),KD(2),iL(3,`translate`),Mv(),KD(4,`
        `)),n&2&&(xC(2),Lv(oL(3,1,`group.scenes.none`)))}function cn(n,d){if(n&1&&(KD(0,`
          `),Pu(1,`p`,41),KD(2),iL(3,`translate`),Mv(),KD(4,`
        `)),n&2){let t=RD(3);xC(2),Fv(`
            `,aL(3,1,`group.scenes.directmembers`,Zz(4,at,t.directMembers.join(`, `))),`
          `)}}function pn(n,d){if(n&1){let t=nz();KD(0,`
          `),Pu(1,`div`,42),KD(2,`
            `),Pu(3,`h3`,2),KD(4),iL(5,`translate`),Mv(),KD(6,`
            `),Pu(7,`span`,7),KD(8),iL(9,`translate`),Mv(),KD(10,`
            `),Qu(11,`app-scene-device-picker`,43),KD(12,`
            `),Pu(13,`div`,44),KD(14,`
              `),Pu(15,`div`,45),KD(16,`
                `),Pu(17,`label`,46),KD(18),iL(19,`translate`),Mv(),KD(20,`
                `),Pu(21,`input`,47),xO(),iI(`ngModelChange`,function(l){Wk(t);let m=RD(3);return Fz(m.newName,l)||(m.newName=l),$k(l)}),Mv(),KD(22,`
              `),Mv(),KD(23,`
              `),Pu(24,`div`,48),KD(25,`
                `),Pu(26,`label`,49),KD(27),iL(28,`translate`),Mv(),KD(29,`
                `),Pu(30,`input`,50),xO(),iI(`ngModelChange`,function(l){Wk(t);let m=RD(3);return Fz(m.newSceneId,l)||(m.newSceneId=l),$k(l)}),Mv(),KD(31,`
              `),Mv(),KD(32,`
              `),Pu(33,`div`,51),KD(34,`
                `),Pu(35,`label`,52),KD(36),iL(37,`translate`),Mv(),KD(38,`
                `),Pu(39,`input`,53),xO(),iI(`ngModelChange`,function(l){Wk(t);let m=RD(3);return Fz(m.newTransition,l)||(m.newTransition=l),$k(l)}),Mv(),KD(40,`
              `),Mv(),KD(41,`
              `),Pu(42,`div`,54),KD(43,`
                `),Pu(44,`label`,55),KD(45),iL(46,`translate`),Mv(),KD(47,`
                `),Pu(48,`input`,56),xO(),iI(`ngModelChange`,function(l){Wk(t);let m=RD(3);return Fz(m.newComment,l)||(m.newComment=l),$k(l)}),Mv(),KD(49,`
              `),Mv(),KD(50,`
              `),Pu(51,`button`,33),tp(`click`,function(){Wk(t);let l=RD(3);return $k(l.create())}),KD(52),iL(53,`translate`),Mv(),KD(54,`
            `),Mv(),KD(55,`
            `),Pu(56,`span`,57),KD(57),iL(58,`translate`),iL(59,`translate`),Mv(),KD(60,`
          `),Mv(),KD(61,`
        `)}if(n&2){let t=RD(3);xC(4),Lv(oL(5,22,`group.scenes.new`)),xC(4),Lv(oL(9,24,`group.scenes.new.hint`)),xC(3),xv(`devices`,t.view.members)(`leftOut`,t.newLeftOut)(`endpoints`,t.endpoints),xC(7),Lv(oL(19,26,`group.scenes.new.name`)),xC(3),nI(`ngModel`,t.newName),xv(`maxlength`,t.maxNameLength),PO(),xC(6),Lv(oL(28,28,`group.scenes.new.id`)),xC(3),HD(`is-invalid`,!t.validSceneId),nI(`ngModel`,t.newSceneId),PO(),xC(6),Lv(oL(37,30,`group.scenes.new.transition`)),xC(3),xv(`max`,t.maxTransition),nI(`ngModel`,t.newTransition),PO(),xC(6),Lv(oL(46,32,`group.scenes.comment`)),xC(3),nI(`ngModel`,t.newComment),xv(`maxlength`,t.maxCommentLength),PO(),xC(3),xv(`disabled`,t.busy||t.checking||!t.canCreate),xC(),Fv(`
                `,oL(53,34,`group.scenes.new.capture`),`
              `),xC(5),YD(`
              `,oL(58,36,`group.scenes.new.id`),`: `,oL(59,38,`group.scenes.new.id.hint`),`
            `)}}function mn(n,d){if(n&1&&(KD(0,`
        `),CD(1,qt,6,8),CD(2,Kt,7,7)(3,Zt,5,8),CD(4,sn,37,12)(5,dn,5,3),CD(6,cn,5,6),CD(7,pn,62,40)),n&2){let t=RD(2);xC(),DD(t.view.scan&&!t.view.scan.running?1:-1),xC(),DD(t.checking?2:t.refusal?3:-1),xC(2),DD(t.view.scenes.length?4:5),xC(2),DD(t.directMembers.length?6:-1),xC(),DD(t.view.capable?7:-1)}}function _n(n,d){if(n&1){let t=nz();KD(0,`
  `),Pu(1,`div`,0),KD(2,`
    `),Pu(3,`div`,1),KD(4,`
      `),Pu(5,`h2`,2),KD(6,`
        `),Pu(7,`button`,3),tp(`click`,function(){Wk(t);let l=RD();return $k(l.toggleCollapsed())}),KD(8,`
          `),Qu(9,`i`,4),KD(10),iL(11,`translate`),Mv(),KD(12,`
      `),Mv(),KD(13,`
      `),CD(14,jt,9,7),Mv(),KD(15,`

    `),Pu(16,`div`,5),KD(17,`
      `),CD(18,Ht,5,3)(19,zt,6,3)(20,$t,5,6)(21,mn,8,5),Mv(),KD(22,`
  `),Mv(),KD(23,`
`)}if(n&2){let t=RD();xC(3),HD(`folded`,t.collapsed),xC(4),Yu(`aria-expanded`,!t.collapsed),xC(2),HD(`fa-chevron-right`,t.collapsed)(`fa-chevron-down`,!t.collapsed),xC(),Fv(`
          `,oL(11,11,`group.scenes.title`),`
        `),xC(4),DD(t.view?14:-1),xC(2),xv(`hidden`,t.collapsed),xC(2),DD(t.restartNeeded?18:t.view?!t.view.capable&&!t.view.scenes.length?20:21:19)}}var Me=1;var nt=65534;var un=200;var xn=32;var gn=/^[0-9a-f]{1,2}$/i;var it=`scenes`;var rt=(()=>{class n extends p{apiService;toastr;translate;groupId;revision;enabled=!1;endpoints=/* @__PURE__ */ new Map;focusScene=null;changed=new rn$1;maxNameLength=xn;maxCommentLength=un;maxTransition=nt;tone=fe;collapsed=xe(it);restartNeeded=!1;view=null;busy=!1;newName=``;newTransition=Me;newSceneId=``;newComment=``;newLeftOut=/* @__PURE__ */ new Set;expanded=/* @__PURE__ */ new Set;editing=null;recapturing=null;deleting=null;reads=new Be;poll=null;scrollTo=null;constructor(t,o,l){super(),this.apiService=t,this.toastr=o,this.translate=l}ngOnInit(){this.subs.sink=this.reads.pipe(Tt$1(t=>this.apiService.getGroupScenes(t).pipe($(o=>({id:t,view:o})),Y(o=>ge$1({id:t,error:o}))))).subscribe(t=>this.onRead(t)),this.read()}ngOnChanges(t){t.groupId&&(this.view=null,this.closeForms(),this.expanded.clear(),this.newLeftOut=/* @__PURE__ */ new Set),(t.groupId||t.focusScene)&&this.focusScene?.groupId===this.groupId&&(this.collapsed=!1,this.expanded.add(this.focusScene.sceneId),this.scrollTo=this.focusScene.sceneId),this.read()}ngOnDestroy(){this.poll?.unsubscribe(),super.ngOnDestroy()}toggleCollapsed(){this.collapsed=!this.collapsed,ge(it,this.collapsed)}get scanning(){return!!this.view?.scan?.running}get checking(){return this.view?.scan?.capture?.state===`waiting`}get refusal(){let t=this.view?.scan?.capture;return t?.state===`refused`?le({error:{error:t.error}},this.translate):null}get directMembers(){return(this.view?.members||[]).filter(t=>t.capability===`fallback`).map(t=>t.name)}hasFailed(t){return t.members.some(o=>o.status===`failed`)}toggle(t){this.expanded.delete(t.sceneId)||this.expanded.add(t.sceneId)}get canCreate(){return!!this.view&&!!this.newName.trim()&&this.validTransition(this.newTransition)&&this.validSceneId&&this.hasNative(this.view.members,this.newLeftOut)}get validSceneId(){return!this.newSceneId.trim()||gn.test(this.newSceneId.trim())}hasNative(t,o){return t.some(l=>l.capability===`native`&&!o.has(R(l.ieee,l.endpoint)))}validTransition(t){return Number.isInteger(t)&&t>=0&&t<=nt}scan(){this.act(this.apiService.scanGroupScenes(this.groupId))}create(){let t=this.view;if(!t||!this.canCreate)return;let o=this.newSceneId.trim().toLowerCase().padStart(2,`0`),l=w({name:this.newName.trim(),transitionTime:this.newTransition,comment:this.newComment.trim(),members:this.kept(t.members,this.newLeftOut)},this.newSceneId.trim()?{sceneId:o}:{});this.act(this.apiService.createScene(this.groupId,l),()=>{this.newName=``,this.newTransition=Me,this.newSceneId=``,this.newComment=``,this.newLeftOut=/* @__PURE__ */ new Set})}recall(t){this.act(this.apiService.recallScene(this.groupId,t.sceneId),()=>this.toastr.success(this.translate.instant(`group.scenes.recalled`,{name:t.name})))}retry(t){this.act(this.apiService.retryScene(this.groupId,t.sceneId))}startRecapture(t){this.closeForms(),this.recapturing={sceneId:t.sceneId,transition:t.transitionTime??Me,leftOut:new Set(t.missing.map(o=>R(o.ieee,o.endpoint)))}}recapture(){if(!this.recapturing||!this.view)return;let{sceneId:t,transition:o,leftOut:l}=this.recapturing,m=this.kept(this.view.members,l);this.act(this.apiService.captureScene(this.groupId,t,{transitionTime:o,members:m}),()=>{this.recapturing=null})}startEdit(t){this.closeForms(),this.editing={scene:t,name:t.name,comment:t.comment,leftOut:/* @__PURE__ */ new Set}}edit(){if(!this.editing)return;let{scene:t,name:o,comment:l,leftOut:m}=this.editing,S={name:o.trim(),comment:l.trim(),members:this.kept(t.members,m)};this.act(this.apiService.editScene(this.groupId,t.sceneId,S),()=>{this.editing=null})}startDelete(t){this.closeForms(),this.deleting=t.sceneId}delete(){let t=this.deleting;t!==null&&this.act(this.apiService.deleteScene(this.groupId,t),()=>{this.deleting=null})}closeForms(){this.editing=null,this.recapturing=null,this.deleting=null}kept(t,o){return t.map(l=>R(l.ieee,l.endpoint)).filter(l=>!o.has(l))}act(t,o){this.busy=!0,this.subs.sink=t.subscribe({next:()=>{this.busy=!1,o?.(),this.read(),this.changed.emit()},error:l=>{this.busy=!1,this.showError(l)}})}read(){this.enabled&&this.groupId&&(this.poll?.unsubscribe(),this.poll=null,this.reads.next(this.groupId))}onRead({id:t,view:o,error:l}){if(t===this.groupId){if(l){this.view=null,l.error?.error===`SCENES_DISABLED`?this.restartNeeded=!0:this.showError(l);return}if(this.restartNeeded=!1,this.view=o??null,this.scrollTo){let m=this.scrollTo;this.scrollTo=null,setTimeout(()=>document.getElementById(`scene-`+m)?.scrollIntoView({block:`center`}))}o&&he(o)&&(this.poll=hn$1(2e3).subscribe(()=>this.read()))}}showError(t){this.toastr.error(le(t,this.translate),this.translate.instant(`api.global.error.notify`))}static ɵfac=function(o){return new(o||n)(He(Yee),He(ax),He(eo))};static ɵcmp=$u({type:n,selectors:[[`app-group-scenes`]],inputs:{groupId:`groupId`,revision:`revision`,enabled:`enabled`,endpoints:`endpoints`,focusScene:`focusScene`},outputs:{changed:`changed`},standalone:!1,features:[yD$1,Kr],decls:1,vars:1,consts:[[1,`editor-section`],[1,`section-title`],[1,`card-title`,`mb-0`],[`type`,`button`,`aria-controls`,`group-scenes`,1,`section-toggle`,3,`click`],[`aria-hidden`,`true`,1,`fa`],[`id`,`group-scenes`,3,`hidden`],[1,`title-side`],[1,`hint`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,`btn-sm`,3,`click`,`title`,`disabled`],[`aria-hidden`,`true`,1,`fa`,`fa-sync`,`fa-spin`,`me-1`],[1,`hint`,`mb-0`],[1,`fa`,`fa-sync`,`fa-spin`,`me-2`],[`role`,`status`,1,`hint`],[`role`,`alert`,1,`alert`,`alert-warning`,`py-2`],[1,`table-responsive`],[1,`table`,`table-sm`,`align-middle`,`mb-0`],[1,`visually-hidden`],[3,`id`],[`type`,`button`,1,`btn`,`btn-link`,`btn-sm`,`p-0`,`text-start`,`text-reset`,`text-decoration-none`,3,`click`],[`aria-hidden`,`true`,1,`fa`,`me-1`],[1,`hint`,`font-monospace`],[1,`scene-actions`],[`type`,`button`,1,`btn`,`btn-outline-primary`,`btn-sm`,3,`click`,`disabled`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,`btn-sm`,3,`click`,`disabled`],[`type`,`button`,1,`btn`,`btn-outline-danger`,`btn-sm`,3,`click`,`disabled`],[1,`hint`,`scene-comment`],[`colspan`,`4`],[1,`confirm-row`],[`type`,`text`,1,`form-control`,`form-control-sm`,`w-auto`,`flex-grow-1`,3,`ngModelChange`,`ngModel`,`maxlength`],[`type`,`text`,1,`form-control`,`form-control-sm`,`w-auto`,`flex-grow-1`,3,`ngModelChange`,`ngModel`,`maxlength`,`placeholder`],[3,`devices`,`leftOut`,`endpoints`,`hint`],[1,`d-flex`,`gap-2`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,`btn-sm`,3,`click`],[`type`,`button`,1,`btn`,`btn-primary`,`btn-sm`,3,`click`,`disabled`],[`role`,`alertdialog`,1,`confirm-row`],[1,`d-flex`,`gap-2`,`align-items-center`,`mb-0`],[`type`,`number`,`min`,`0`,`step`,`1`,1,`form-control`,`form-control-sm`,`transition-field`,3,`ngModelChange`,`max`,`ngModel`],[`role`,`alertdialog`,1,`confirm-row`,`danger`],[`type`,`button`,1,`btn`,`btn-danger`,`btn-sm`,3,`click`,`disabled`],[1,`scene-detail`],[3,`scene`,`endpoints`],[1,`hint`,`mt-2`,`mb-0`],[1,`new-scene`],[1,`new-scene-devices`,3,`devices`,`leftOut`,`endpoints`],[1,`new-scene-fields`],[1,`name`],[`for`,`sceneName`,1,`form-label`,`small`,`mb-1`],[`id`,`sceneName`,`type`,`text`,1,`form-control`,`form-control-sm`,3,`ngModelChange`,`ngModel`,`maxlength`],[1,`scene-id`],[`for`,`sceneId`,1,`form-label`,`small`,`mb-1`],[`id`,`sceneId`,`type`,`text`,`autocomplete`,`off`,`maxlength`,`2`,1,`form-control`,`form-control-sm`,`font-monospace`,3,`ngModelChange`,`ngModel`],[1,`transition`],[`for`,`sceneTransition`,1,`form-label`,`small`,`mb-1`],[`id`,`sceneTransition`,`type`,`number`,`min`,`0`,`step`,`1`,1,`form-control`,`form-control-sm`,3,`ngModelChange`,`max`,`ngModel`],[1,`comment`],[`for`,`sceneComment`,1,`form-label`,`small`,`mb-1`],[`id`,`sceneComment`,`type`,`text`,1,`form-control`,`form-control-sm`,3,`ngModelChange`,`ngModel`,`maxlength`],[1,`hint`,`mt-1`]],template:function(o,l){o&1&&CD(0,_n,24,13),o&2&&DD(l.enabled?0:-1)},dependencies:[yp,If,qo,bf,gf,hf,yo,Qe,Se,qJ],styles:[`.hint[_ngcontent-%COMP%]{display:block;font-size:.8125rem;font-weight:400;color:var(--%NS%bs-secondary-color)}.card-title[_ngcontent-%COMP%]{font-size:1rem;font-weight:600}.group-layout[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1rem;align-items:flex-start}.group-list[_ngcontent-%COMP%]{flex:1 1 18rem;max-width:100%;overflow:hidden}.group-editor[_ngcontent-%COMP%]{flex:999 1 34rem;min-width:0}.list-head[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:center;justify-content:space-between;padding:.75rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.list-search[_ngcontent-%COMP%]{padding:.625rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.group-item[_ngcontent-%COMP%]{display:flex;gap:.75rem;align-items:center;justify-content:space-between;width:100%;padding:.625rem 1rem;font:inherit;color:var(--%NS%bs-body-color);text-align:left;background:none;border:0;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.group-item[_ngcontent-%COMP%]:hover{background-color:var(--%NS%bs-tertiary-bg)}.group-item.active[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle);box-shadow:inset 3px 0 0 var(--%NS%bs-primary)}.min-w-0[_ngcontent-%COMP%]{min-width:0}.editor-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem 1rem;align-items:flex-end;padding:1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.editor-head[_ngcontent-%COMP%]   .name-input[_ngcontent-%COMP%]{max-width:24rem}.facts[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 2.5rem;margin:0;padding:.75rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.facts[_ngcontent-%COMP%]   dt[_ngcontent-%COMP%]{font-size:.75rem;font-weight:400;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]   dd[_ngcontent-%COMP%]{margin:0;font-weight:600}.editor-section[_ngcontent-%COMP%]{padding:1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.section-title[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:baseline;justify-content:space-between;margin-bottom:.5rem}.section-title.folded[_ngcontent-%COMP%]{margin-bottom:0}.section-toggle[_ngcontent-%COMP%]{display:inline-flex;gap:.5rem;align-items:baseline;padding:0;font:inherit;color:inherit;cursor:pointer;background:none;border:0}.section-toggle[_ngcontent-%COMP%]   i[_ngcontent-%COMP%]{width:.75rem;font-size:.75rem;color:var(--%NS%bs-secondary-color)}.title-side[_ngcontent-%COMP%]{display:flex;gap:.75rem;align-items:center}.scene-actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.25rem;justify-content:flex-end}.scene-detail[_ngcontent-%COMP%]   td[_ngcontent-%COMP%]{background-color:var(--%NS%bs-tertiary-bg)}.confirm-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 1rem;align-items:center;justify-content:space-between;margin-top:.5rem;padding:.625rem .875rem;font-size:.875rem;background-color:var(--%NS%bs-warning-bg-subtle);border:1px solid var(--%NS%bs-warning-border-subtle);border-radius:var(--%NS%bs-border-radius)}.confirm-row.danger[_ngcontent-%COMP%]{background-color:var(--%NS%bs-danger-bg-subtle);border-color:var(--%NS%bs-danger-border-subtle)}.transition-field[_ngcontent-%COMP%]{width:5.5rem}.new-scene[_ngcontent-%COMP%]{margin-top:.75rem;padding-top:.75rem;border-top:1px solid var(--%NS%bs-border-color-translucent)}app-scene-device-picker[_ngcontent-%COMP%]{flex:1 1 100%;min-width:0}app-scene-device-picker.new-scene-devices[_ngcontent-%COMP%]{display:block;margin-top:.5rem}.new-scene-fields[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem .75rem;align-items:flex-end;margin-top:.5rem}.new-scene-fields[_ngcontent-%COMP%]   .name[_ngcontent-%COMP%], .new-scene-fields[_ngcontent-%COMP%]   .comment[_ngcontent-%COMP%]{flex:1 1 12rem}.new-scene-fields[_ngcontent-%COMP%]   .scene-id[_ngcontent-%COMP%]{flex:0 0 9rem}.new-scene-fields[_ngcontent-%COMP%]   .transition[_ngcontent-%COMP%]{flex:0 0 7rem}`],changeDetection:1})}return n})();var Ne=n=>({count:n});var fn=n=>({id:n});var hn=(n,d)=>d.key;var bn=(n,d)=>d.group.groupId;function vn(n,d){n&1&&(KD(0,`
      `),Pu(1,`p`,7),KD(2),iL(3,`translate`),Mv(),KD(4,`
    `)),n&2&&(xC(2),Lv(oL(3,1,`group.scenes.overview.none`)))}function Sn(n,d){n&1&&(KD(0,`
      `),Pu(1,`p`,7),KD(2),iL(3,`translate`),Mv(),KD(4,`
    `)),n&2&&(xC(2),Lv(oL(3,1,`group.scenes.overview.nomatch`)))}function wn(n,d){if(n&1){let t=nz();KD(0,`
        `),Pu(1,`li`),KD(2,`
          `),Pu(3,`button`,8),tp(`click`,function(){let l=Wk(t).$implicit,m=RD();return $k(m.selectedKey=l.key)}),KD(4,`
            `),Pu(5,`span`,9),KD(6,`
              `),Pu(7,`b`,10),KD(8),Mv(),KD(9,`
              `),Pu(10,`span`,11),KD(11),iL(12,`translate`),Mv(),KD(13,`
            `),Mv(),KD(14,`
            `),Pu(15,`span`),KD(16),Mv(),KD(17,`
          `),Mv(),KD(18,`
        `),Mv(),KD(19,`
      `)}if(n&2){let t=d.$implicit,o=RD();xC(3),HD(`active`,o.selected?.key===t.key),Yu(`aria-current`,o.selected?.key===t.key?`true`:null),xC(5),Lv(t.name),xC(3),YD(`
                `,o.groupNames(t),` \xB7
                `,aL(12,11,`group.scenes.overview.devices`,Zz(14,Ne,t.devices)),`
              `),xC(4),Sz(Uz(`badge rounded-pill health-`,t.tone)),xC(),YD(``,t.synced,` / `,t.native)}}function yn(n,d){if(n&1){let t=nz();KD(0,`
          `),Pu(1,`button`,16),tp(`click`,function(){Wk(t);let l=RD(),m=RD();return $k(m.recallEverywhere(l))}),KD(2),iL(3,`translate`),Mv(),KD(4,`
        `)}if(n&2){let t=RD(),o=RD();xC(),xv(`disabled`,o.busy),xC(),Fv(`
            `,aL(3,2,`group.scenes.overview.testall`,Zz(5,Ne,t.scenes.length)),`
          `)}}function En(n,d){n&1&&(KD(0),iL(1,`translate`)),n&2&&Fv(`
                  `,oL(1,1,`group.scenes.transition.unknown`),`
                `)}function In(n,d){if(n&1&&(KD(0),iL(1,`translate`)),n&2){let t=RD().$implicit;Fv(`
                  `,aL(1,1,`group.scenes.seconds`,Zz(4,Ne,t.scene.transitionTime)),`
                `)}}function Mn(n,d){n&1&&(KD(0),iL(1,`translate`)),n&2&&Fv(`
                  \xB7 `,oL(1,1,`group.scenes.discovered`),`
                `)}function kn(n,d){if(n&1&&KD(0),n&2){let t=RD().$implicit;Fv(`
                  \xB7 `,t.scene.comment,`
                `)}}function On(n,d){if(n&1){let t=nz();KD(0,`
        `),Pu(1,`div`,17),KD(2,`
          `),Pu(3,`div`,18),KD(4,`
            `),Pu(5,`span`,9),KD(6,`
              `),Pu(7,`b`,10),KD(8),Mv(),KD(9,`
              `),Pu(10,`span`,11),KD(11,`
                `),Pu(12,`span`,19),KD(13),Mv(),KD(14,` \xB7
                `),Pu(15,`span`,19),KD(16),iL(17,`translate`),Mv(),KD(18),iL(19,`translate`),CD(20,En,2,3)(21,In,2,6),CD(22,Mn,2,3),CD(23,kn,1,1),Mv(),KD(24,`
            `),Mv(),KD(25,`
            `),Pu(26,`span`,20),KD(27,`
              `),Pu(28,`span`),KD(29),Mv(),KD(30,`
              `),Pu(31,`button`,21),tp(`click`,function(){let l=Wk(t).$implicit,m=RD(2);return $k(m.recall(l.scene))}),KD(32),iL(33,`translate`),Mv(),KD(34,`
              `),Pu(35,`button`,22),tp(`click`,function(){let l=Wk(t).$implicit,m=RD(2);return $k(m.openScene.emit({groupId:l.group.groupId,sceneId:l.scene.sceneId}))}),KD(36),iL(37,`translate`),Mv(),KD(38,`
            `),Mv(),KD(39,`
          `),Mv(),KD(40,`
          `),Qu(41,`app-scene-members`,23),KD(42,`
        `),Mv(),KD(43,`
      `)}if(n&2){let t=d.$implicit,o=RD(2);xC(8),Lv(t.group.groupName),xC(5),Lv(t.group.groupId),xC(3),Lv(aL(17,18,`group.scenes.id`,Zz(27,fn,t.scene.sceneId))),xC(2),Fv(`
                \xB7
                `,oL(19,21,`group.scenes.col.transition`),`
                `),xC(2),DD(t.scene.transitionTime===null?20:21),xC(2),DD(t.scene.discovered?22:-1),xC(),DD(t.scene.comment?23:-1),xC(5),Sz(Uz(`badge rounded-pill health-`,o.tone(t.scene))),xC(),YD(`
                `,t.scene.synced,` / `,t.scene.native,`
              `),xC(2),xv(`disabled`,o.busy),xC(),Fv(`
                `,oL(33,23,`group.scenes.test`),`
              `),xC(4),Fv(`
                `,oL(37,25,`group.scenes.overview.open`),`
              `),xC(5),xv(`scene`,t.scene)(`endpoints`,o.endpoints)(`showHint`,!1)}}function Tn(n,d){if(n&1&&(KD(0,`
    `),Pu(1,`section`,12),KD(2,`
      `),Pu(3,`div`,13),KD(4,`
        `),Pu(5,`h2`,14),KD(6),Mv(),KD(7,`
        `),CD(8,yn,5,7),Mv(),KD(9,`

      `),ID(10,On,44,29,null,null,bn),Pu(12,`p`,15),KD(13),iL(14,`translate`),Mv(),KD(15,`
    `),Mv(),KD(16,`
  `)),n&2){let t=d;xC(6),Lv(t.name),xC(2),DD(t.scenes.length>1?8:-1),xC(2),TD(t.scenes),xC(3),Lv(oL(14,3,`group.scenes.state.hint`))}}var lt=(()=>{class n extends p{apiService;toastr;translate;groups=[];endpoints=/* @__PURE__ */ new Map;changed=new rn$1;openScene=new rn$1;entries=[];search=``;selectedKey=null;busy=!1;tone=fe;constructor(t,o,l){super(),this.apiService=t,this.toastr=o,this.translate=l}ngOnChanges(){this.entries=this.toEntries()}get filteredEntries(){let t=this.search.trim().toLowerCase();return t?this.entries.filter(o=>this.matches(o,t)):this.entries}get selected(){let t=this.filteredEntries;return t.find(o=>o.key===this.selectedKey)??t[0]??null}groupNames(t){return t.scenes.map(({group:o})=>o.groupName).join(`, `)}recall(t){this.recallAll([t],t.name)}recallEverywhere(t){this.recallAll(t.scenes.map(({scene:o})=>o),t.name)}recallAll(t,o){this.busy=!0,this.subs.sink=Ls(t.map(l=>this.apiService.recallScene(l.groupId,l.sceneId))).subscribe({next:()=>{this.busy=!1,this.toastr.success(this.translate.instant(`group.scenes.recalled`,{name:o})),this.changed.emit()},error:l=>{this.busy=!1,this.toastr.error(le(l,this.translate),this.translate.instant(`api.global.error.notify`)),this.changed.emit()}})}toEntries(){let t=/* @__PURE__ */ new Map;return(this.groups||[]).forEach(o=>o.scenes.forEach(l=>{let m=l.name.toLowerCase(),S=t.get(m)??{key:m,name:l.name,scenes:[],devices:0,synced:0,native:0,tone:`success`};S.scenes.push({group:o,scene:l}),S.devices+=l.members.length,S.synced+=l.synced,S.native+=l.native,t.set(m,S)})),[...t.values()].map(o=>x(w({},o),{tone:this.entryTone(o)})).sort((o,l)=>o.name.localeCompare(l.name))}entryTone(t){let o=t.scenes.map(({scene:l})=>l);return o.some(Ce)?`secondary`:o.some(re)?`warning`:`success`}matches(t,o){return t.scenes.some(({group:l,scene:m})=>{let S=m.members.flatMap(k=>this.endpoints.get(R(k.ieee,k.endpoint))?.widgets??[]);return[m.name,l.groupName,l.groupId,...m.members.map(k=>k.name),...S].some(k=>(k||``).toLowerCase().includes(o))})}static ɵfac=function(o){return new(o||n)(He(Yee),He(ax),He(eo))};static ɵcmp=$u({type:n,selectors:[[`app-scenes-overview`]],inputs:{groups:`groups`,endpoints:`endpoints`},outputs:{changed:`changed`,openScene:`openScene`},standalone:!1,features:[yD$1,Kr],decls:29,vars:15,consts:[[1,`group-layout`],[1,`card`,`group-list`],[1,`list-head`],[1,`card-title`,`mb-0`],[1,`list-search`],[`type`,`search`,1,`form-control`,`form-control-sm`,3,`ngModelChange`,`ngModel`,`placeholder`],[1,`list-unstyled`,`mb-0`],[1,`hint`,`p-3`,`mb-0`],[`type`,`button`,1,`group-item`,3,`click`],[1,`min-w-0`],[1,`d-block`,`text-break`],[1,`hint`],[1,`card`,`group-editor`],[1,`editor-head`],[1,`card-title`,`mb-0`,`flex-grow-1`,`text-break`],[1,`hint`,`state-hint`],[`type`,`button`,1,`btn`,`btn-primary`,`btn-sm`,3,`click`,`disabled`],[1,`editor-section`],[1,`section-title`],[1,`font-monospace`],[1,`title-side`],[`type`,`button`,1,`btn`,`btn-outline-primary`,`btn-sm`,3,`click`,`disabled`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,`btn-sm`,3,`click`],[3,`scene`,`endpoints`,`showHint`]],template:function(o,l){if(o&1&&(Pu(0,`div`,0),KD(1,`
  `),Pu(2,`aside`,1),iL(3,`translate`),KD(4,`
    `),Pu(5,`div`,2),KD(6,`
      `),Pu(7,`h2`,3),KD(8),iL(9,`translate`),Mv(),KD(10,`
    `),Mv(),KD(11,`
    `),Pu(12,`div`,4),KD(13,`
      `),Pu(14,`input`,5),iL(15,`translate`),iL(16,`translate`),xO(),iI(`ngModelChange`,function(S){return Fz(l.search,S)||(l.search=S),S}),Mv(),KD(17,`
    `),Mv(),KD(18,`
    `),CD(19,vn,5,3)(20,Sn,5,3),Pu(21,`ul`,6),KD(22,`
      `),ID(23,wn,20,16,null,null,hn),Mv(),KD(25,`
  `),Mv(),KD(26,`

  `),CD(27,Tn,17,5),Mv(),KD(28,`
`)),o&2){let m;xC(2),Yu(`aria-label`,oL(3,7,`group.scenes.title`)),xC(6),Lv(oL(9,9,`group.scenes.title`)),xC(6),nI(`ngModel`,l.search),xv(`placeholder`,oL(15,11,`group.scenes.overview.search`)),Yu(`aria-label`,oL(16,13,`group.scenes.overview.search`)),PO(),xC(5),DD(l.entries.length?l.filteredEntries.length?-1:20:19),xC(4),TD(l.filteredEntries),xC(4),DD((m=l.selected)?27:-1,m)}},dependencies:[yp,qo,yo,Se,qJ],styles:[`.hint[_ngcontent-%COMP%]{display:block;font-size:.8125rem;font-weight:400;color:var(--%NS%bs-secondary-color)}.card-title[_ngcontent-%COMP%]{font-size:1rem;font-weight:600}.group-layout[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1rem;align-items:flex-start}.group-list[_ngcontent-%COMP%]{flex:1 1 18rem;max-width:100%;overflow:hidden}.group-editor[_ngcontent-%COMP%]{flex:999 1 34rem;min-width:0}.list-head[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:center;justify-content:space-between;padding:.75rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.list-search[_ngcontent-%COMP%]{padding:.625rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.group-item[_ngcontent-%COMP%]{display:flex;gap:.75rem;align-items:center;justify-content:space-between;width:100%;padding:.625rem 1rem;font:inherit;color:var(--%NS%bs-body-color);text-align:left;background:none;border:0;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.group-item[_ngcontent-%COMP%]:hover{background-color:var(--%NS%bs-tertiary-bg)}.group-item.active[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle);box-shadow:inset 3px 0 0 var(--%NS%bs-primary)}.min-w-0[_ngcontent-%COMP%]{min-width:0}.editor-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem 1rem;align-items:flex-end;padding:1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.editor-head[_ngcontent-%COMP%]   .name-input[_ngcontent-%COMP%]{max-width:24rem}.facts[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 2.5rem;margin:0;padding:.75rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.facts[_ngcontent-%COMP%]   dt[_ngcontent-%COMP%]{font-size:.75rem;font-weight:400;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]   dd[_ngcontent-%COMP%]{margin:0;font-weight:600}.editor-section[_ngcontent-%COMP%]{padding:1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.section-title[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:baseline;justify-content:space-between;margin-bottom:.5rem}.section-title.folded[_ngcontent-%COMP%]{margin-bottom:0}.section-toggle[_ngcontent-%COMP%]{display:inline-flex;gap:.5rem;align-items:baseline;padding:0;font:inherit;color:inherit;cursor:pointer;background:none;border:0}.section-toggle[_ngcontent-%COMP%]   i[_ngcontent-%COMP%]{width:.75rem;font-size:.75rem;color:var(--%NS%bs-secondary-color)}.title-side[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;align-items:center;justify-content:flex-end}.state-hint[_ngcontent-%COMP%]{margin:0;padding:.75rem 1rem}`],changeDetection:1})}return n})();var Pn=()=>({action:`group`});var U=n=>({count:n});var Gn=n=>({free:n});var ct=n=>({name:n});var Bn=(n,d)=>d.group._GroupId;var pt=(n,d)=>d.key;function Vn(n,d){if(n&1&&(KD(0),iL(1,`translate`)),n&2){let t=RD(2);Fv(`
          `,aL(1,1,`group.page.fig.groups.coordinator`,Zz(4,U,t.groupsWithCoordinator)),`
        `)}}function Fn(n,d){if(n&1&&(KD(0),iL(1,`translate`)),n&2){let t=RD(3);Fv(`
            \xB7 `,aL(1,1,`group.page.fig.scenes.attention`,Zz(4,U,t.scenesToCheck)),`
          `)}}function Dn(n,d){if(n&1&&(KD(0,`
      `),Pu(1,`div`,5),KD(2,`
        `),Pu(3,`div`,6),KD(4,`
          `),Qu(5,`span`),KD(6),iL(7,`translate`),Mv(),KD(8,`
        `),Pu(9,`div`,8),KD(10),Mv(),KD(11,`
        `),Pu(12,`div`,9),KD(13),iL(14,`translate`),CD(15,Fn,2,6),Mv(),KD(16,`
      `),Mv(),KD(17,`
    `)),n&2){let t=RD(2);xC(5),Sz(Uz(`dot dot-`,t.scenesToCheck?`warning`:`secondary`)),xC(),Fv(``,oL(7,7,`group.page.fig.scenes`),`
        `),xC(4),Lv(t.sceneCount),xC(3),Fv(`
          `,aL(14,9,`group.page.fig.scenes.detail`,Zz(12,U,t.groupsWithScenes)),`
          `),xC(2),DD(t.scenesToCheck?15:-1)}}function An(n,d){if(n&1&&(KD(0),iL(1,`translate`)),n&2){let t=RD(2);Fv(`
          `,aL(1,1,`group.page.fig.devices.detail`,Zz(4,Gn,t.groupableNotInAGroup)),`
        `)}}function Ln(n,d){if(n&1&&(KD(0),iL(1,`translate`)),n&2){let t=RD(2);Fv(`
          `,oL(1,1,t.groupsNeedingAttention?`group.page.fig.attention.some`:`group.page.fig.attention.none`),`
        `)}}function Rn(n,d){if(n&1){let t=nz();KD(0,`
  `),Pu(1,`div`,4),KD(2,`
    `),Pu(3,`div`,5),KD(4,`
      `),Pu(5,`div`,6),Qu(6,`span`,7),KD(7),iL(8,`translate`),Mv(),KD(9,`
      `),Pu(10,`div`,8),KD(11),Mv(),KD(12,`
      `),Pu(13,`div`,9),KD(14,`
        `),CD(15,Vn,2,6),Mv(),KD(16,`
    `),Mv(),KD(17,`
    `),CD(18,Dn,18,14),Pu(19,`div`,5),KD(20,`
      `),Pu(21,`div`,6),Qu(22,`span`,7),KD(23),iL(24,`translate`),Mv(),KD(25,`
      `),Pu(26,`div`,8),KD(27),Mv(),KD(28,`
      `),Pu(29,`div`,9),KD(30,`
        `),CD(31,An,2,6),Mv(),KD(32,`
    `),Mv(),KD(33,`
    `),Pu(34,`div`,5),KD(35,`
      `),Pu(36,`div`,6),KD(37,`
        `),Qu(38,`span`),KD(39),iL(40,`translate`),Mv(),KD(41,`
      `),Pu(42,`div`,8),KD(43),Mv(),KD(44,`
      `),Pu(45,`div`,9),KD(46,`
        `),CD(47,Ln,2,3),Mv(),KD(48,`
    `),Mv(),KD(49,`
    `),Pu(50,`div`,5),KD(51,`
      `),Pu(52,`div`,6),KD(53,`
        `),Qu(54,`span`),KD(55),iL(56,`translate`),Mv(),KD(57,`
      `),Pu(58,`div`,8),KD(59),iL(60,`translate`),Mv(),KD(61,`
      `),Pu(62,`div`,10),KD(63,`
        `),Pu(64,`button`,11),tp(`click`,function(){Wk(t);let l=RD();return $k(l.scanGroups())}),KD(65),iL(66,`translate`),Mv(),KD(67,`
        `),Pu(68,`a`,12),KD(69),iL(70,`translate`),Mv(),KD(71,`
      `),Mv(),KD(72,`
    `),Mv(),KD(73,`
  `),Mv(),KD(74,`
`)}if(n&2){let t=RD();xC(7),Lv(oL(8,24,`group.page.fig.groups`)),xC(4),Lv(t.loaded?t.rows.length:`—`),xC(4),DD(t.loaded?15:-1),xC(3),DD(t.sceneGroups?18:-1),xC(5),Lv(oL(24,26,`group.page.fig.devices`)),xC(4),Lv(t.loaded?t.devicesInAGroup:`—`),xC(4),DD(t.loaded?31:-1),xC(3),HD(`figure-warning`,t.groupsNeedingAttention>0),xC(4),Sz(Uz(`dot dot-`,t.loaded?t.groupsNeedingAttention?`warning`:`success`:`secondary`)),xC(),Fv(``,oL(40,28,`group.page.fig.attention`),`
      `),xC(4),Lv(t.loaded?t.groupsNeedingAttention:`—`),xC(4),DD(t.loaded?47:-1),xC(7),Sz(Uz(`dot dot-`,t.scanStatus===`scan`?`info`:`secondary`)),xC(),Fv(``,oL(56,30,`group.page.fig.scan`),`
      `),xC(4),Fv(`
        `,oL(60,32,t.scanStatus===`scan`?`group.page.fig.scan.running`:`group.page.fig.scan.ready`),`
      `),xC(5),xv(`disabled`,t.scanStatus===`scan`),xC(),Fv(`
          `,oL(66,34,`admin.groups.scan.all`),`
        `),xC(3),xv(`queryParams`,$z(38,Pn)),xC(),Fv(``,oL(70,36,`group.page.fig.scan.link`),` →`)}}function Wn(n,d){n&1&&(KD(0,`
  `),Pu(1,`div`,13),KD(2,`
    `),Qu(3,`b`,14),KD(4,`
    `),Qu(5,`div`,15),KD(6,`
  `),Mv(),KD(7,`
`))}function jn(n,d){n&1&&(KD(0,`
  `),Pu(1,`div`,16),KD(2,`
    `),Pu(3,`div`),KD(4,`
      `),Qu(5,`b`,17),KD(6,`
      `),Qu(7,`div`,18),KD(8,`
    `),Mv(),KD(9,`
    `),Pu(10,`a`,19),KD(11),iL(12,`translate`),Mv(),KD(13,`
  `),Mv(),KD(14,`
`)),n&2&&(xC(11),Lv(oL(12,1,`admin.groups.off.link`)))}function Hn(n,d){n&1&&(KD(0,`
          `),Pu(1,`div`,23),KD(2),iL(3,`translate`),Mv(),KD(4,`
        `)),n&2&&(xC(2),Lv(oL(3,1,`group.reloadplugin.alert.subject`)))}function zn(n,d){if(n&1){let t=nz();KD(0,`
    `),Pu(1,`div`,20),KD(2,`
      `),Qu(3,`i`,21),KD(4,`
      `),Pu(5,`div`),KD(6),iL(7,`translate`),CD(8,Hn,5,3),Mv(),KD(9,`
      `),Pu(10,`button`,22),iL(11,`translate`),tp(`click`,function(){Wk(t);let l=RD(2);return $k(l.sent=!1)}),Mv(),KD(12,`
    `),Mv(),KD(13,`
  `)}if(n&2){let t=RD(2);xC(6),Fv(`
        `,oL(7,3,`group.page.sent`),`
        `),xC(2),DD(t.restartNeeded?8:-1),xC(2),Yu(`aria-label`,oL(11,5,`group.reloadplugin.alert.cancel`))}}function $n(n,d){if(n&1){let t=nz();KD(0,`
    `),Pu(1,`div`,24),iL(2,`translate`),KD(3,`
      `),Pu(4,`button`,25),tp(`click`,function(){Wk(t);let l=RD(2);return $k(l.showGroups())}),KD(5),iL(6,`translate`),Mv(),KD(7,`
      `),Pu(8,`button`,25),tp(`click`,function(){Wk(t);let l=RD(2);return $k(l.showScenes())}),KD(9),iL(10,`translate`),Mv(),KD(11,`
    `),Mv(),KD(12,`
  `)}if(n&2){let t=RD(2);xC(),Yu(`aria-label`,oL(2,13,`group.page.view`)),xC(3),HD(`btn-primary`,!t.byScene)(`btn-outline-primary`,t.byScene),Yu(`aria-pressed`,!t.byScene),xC(),Fv(`
        `,oL(6,15,`group.page.view.groups`),`
      `),xC(3),HD(`btn-primary`,t.byScene)(`btn-outline-primary`,!t.byScene),Yu(`aria-pressed`,t.byScene),xC(),Fv(`
        `,oL(10,17,`group.page.view.scenes`),`
      `)}}function Un(n,d){if(n&1){let t=nz();KD(0,`
    `),Pu(1,`app-scenes-overview`,26),tp(`changed`,function(){Wk(t);let l=RD(2);return $k(l.readScenes())})(`openScene`,function(l){Wk(t);let m=RD(2);return $k(m.openScene(l))}),Mv(),KD(2,`
  `)}if(n&2){let t=RD(2);xC(),xv(`groups`,t.sceneGroups)(`endpoints`,t.endpoints)}}function qn(n,d){n&1&&(KD(0,`
          `),Pu(1,`p`,37),Qu(2,`i`,38),KD(3),iL(4,`translate`),Mv(),KD(5,`
        `)),n&2&&(xC(3),Lv(oL(4,1,`group.page.loading`)))}function Kn(n,d){n&1&&(KD(0,`
          `),Pu(1,`p`,37),KD(2),iL(3,`translate`),Mv(),KD(4,`
        `)),n&2&&(xC(2),Lv(oL(3,1,`group.page.none`)))}function Zn(n,d){if(n&1&&(KD(0,`
            `),Pu(1,`li`),KD(2,`
              `),Pu(3,`button`,39),KD(4,`
                `),Pu(5,`span`),KD(6,`
                  `),Pu(7,`b`),KD(8),iL(9,`translate`),Mv(),KD(10,`
                  `),Pu(11,`span`,40),KD(12),iL(13,`translate`),Mv(),KD(14,`
                `),Mv(),KD(15,`
              `),Mv(),KD(16,`
            `),Mv(),KD(17,`
          `)),n&2){let t=RD(3);xC(8),Lv(t.draft.name.trim()||oL(9,2,`group.page.newname`)),xC(4),Lv(oL(13,4,`group.page.facts.new`))}}function Xn(n,d){n&1&&(KD(0),iL(1,`translate`)),n&2&&Fv(`
                      \xB7 `,aL(1,1,`group.page.scenes.count`,Zz(4,U,d)),`
                    `)}function Jn(n,d){n&1&&(KD(0),iL(1,`translate`)),n&2&&Fv(`
                      \xB7 `,oL(1,1,`group.page.coordinator.short`),`
                    `)}function Yn(n,d){if(n&1&&(KD(0,`
                  `),Pu(1,`span`,45),KD(2),iL(3,`translate`),Mv(),KD(4,`
                `)),n&2){let t=RD().$implicit;xC(2),Lv(aL(3,1,`group.page.pill.down`,Zz(4,U,t.down)))}}function Qn(n,d){n&1&&(KD(0,`
                  `),Pu(1,`span`,46),KD(2),iL(3,`translate`),Mv(),KD(4,`
                `)),n&2&&(xC(2),Lv(oL(3,1,`group.page.pill.ok`)))}function ei(n,d){n&1&&(KD(0,`
                  `),Pu(1,`span`,47),KD(2),iL(3,`translate`),Mv(),KD(4,`
                `)),n&2&&(xC(2),Lv(oL(3,1,`group.page.pill.empty`)))}function ti(n,d){if(n&1){let t=nz();KD(0,`
            `),Pu(1,`li`),KD(2,`
              `),Pu(3,`button`,41),tp(`click`,function(){let l=Wk(t).$implicit,m=RD(3);return $k(m.select(l.group._GroupId))}),KD(4,`
                `),Pu(5,`span`,42),KD(6,`
                  `),Pu(7,`b`,43),KD(8),Mv(),KD(9,`
                  `),Pu(10,`span`,40),KD(11,`
                    `),Pu(12,`span`,44),KD(13),Mv(),KD(14),iL(15,`translate`),CD(16,Xn,2,6),CD(17,Jn,2,3),Mv(),KD(18,`
                `),Mv(),KD(19,`
                `),CD(20,Yn,5,6)(21,Qn,5,3)(22,ei,5,3),Mv(),KD(23,`
            `),Mv(),KD(24,`
          `)}if(n&2){let t,o=d.$implicit,l=RD(3);xC(3),HD(`active`,l.draft?.id===o.group._GroupId),Yu(`aria-current`,l.draft?.id===o.group._GroupId?`true`:null),xC(5),Lv(o.group.GroupName),xC(5),Lv(o.group._GroupId),xC(),Fv(` \xB7
                    `,aL(15,9,`group.page.members.count`,Zz(12,U,o.members.length)),`
                    `),xC(2),DD((t=l.sceneCountOf(o.group._GroupId))?16:-1,t),xC(),DD(o.coordinator?17:-1),xC(3),DD(o.down?20:o.members.length?21:22)}}function ni(n,d){if(n&1){let t=nz();KD(0,`
          `),Pu(1,`div`,48),KD(2,`
            `),Pu(3,`span`),KD(4),iL(5,`translate`),iL(6,`translate`),Mv(),KD(7,`
            `),Pu(8,`span`,49),KD(9,`
              `),Pu(10,`button`,50),tp(`click`,function(){Wk(t);let l=RD(3);return $k(l.pendingSelect=null)}),KD(11),iL(12,`translate`),Mv(),KD(13,`
              `),Pu(14,`button`,51),tp(`click`,function(){Wk(t);let l=RD(3);return $k(l.confirmSwitch())}),KD(15),iL(16,`translate`),Mv(),KD(17,`
            `),Mv(),KD(18,`
          `),Mv(),KD(19,`
        `)}if(n&2){let t=RD(3);xC(4),Lv(aL(6,5,`group.page.switch.confirm`,Zz(12,ct,t.draft?.name||oL(5,3,`group.page.newname`)))),xC(7),Fv(`
                `,oL(12,8,`group.page.switch.keep`),`
              `),xC(4),Fv(`
                `,oL(16,10,`group.page.discard`),`
              `)}}function ii(n,d){n&1&&(KD(0,`
          `),Pu(1,`p`,52),KD(2),iL(3,`translate`),Mv(),KD(4,`
        `)),n&2&&(xC(2),Lv(oL(3,1,`group.page.select`)))}function oi(n,d){if(n&1&&(KD(0,`
              `),Pu(1,`span`,70),KD(2),iL(3,`translate`),Mv(),KD(4,`
            `)),n&2){let t=RD(4);xC(2),Lv(aL(3,1,`group.page.unsaved`,Zz(4,U,t.changes)))}}function ai(n,d){if(n&1&&KD(0),n&2){let t=RD(4);Fv(`
                  `,t.draft.id,`
                `)}}function ri(n,d){if(n&1){let t=nz();KD(0,`
                  `),Pu(1,`input`,71),iL(2,`translate`),xO(),iI(`ngModelChange`,function(l){Wk(t);let m=RD(4);return Fz(m.draft.requestedId,l)||(m.draft.requestedId=l),$k(l)}),Mv(),KD(3,`
                `)}if(n&2){let t=RD(4);xC(),HD(`is-invalid`,t.requestedIdProblem),xv(`placeholder`,oL(2,4,`group.page.facts.new`)),nI(`ngModel`,t.draft.requestedId),PO()}}function li(n,d){if(n&1&&(KD(0,`
              `),Pu(1,`div`),KD(2,`
                `),Pu(3,`dt`),KD(4),iL(5,`translate`),Mv(),KD(6,`
                `),Pu(7,`dd`),KD(8),Mv(),KD(9,`
              `),Mv(),KD(10,`
            `)),n&2){let t=RD(4);xC(4),Lv(oL(5,2,`group.page.facts.widget`)),xC(4),Lv(t.selectedRow.group.WidgetStyle||t.selectedRow.group.Cluster)}}function si(n,d){if(n&1&&(KD(0,`
            `),Pu(1,`p`,72),KD(2),iL(3,`translate`),Mv(),KD(4,`
          `)),n&2){let t=RD(4);xC(),HD(`text-danger`,t.requestedIdProblem),xC(),Fv(`
              `,oL(3,3,t.requestedIdProblem||`group.page.id.hint`),`
            `)}}function di(n,d){if(n&1){let t=nz();KD(0,`
                  `),Pu(1,`button`,73),tp(`click`,function(){Wk(t);let l=RD(4);return $k(l.toggleMembers())}),KD(2,`
                    `),Qu(3,`i`,74),KD(4),iL(5,`translate`),Mv(),KD(6,`
                `)}if(n&2){let t=RD(4);xC(),Yu(`aria-expanded`,!t.membersHidden),xC(2),HD(`fa-chevron-right`,t.membersHidden)(`fa-chevron-down`,!t.membersHidden),xC(),Fv(`
                    `,oL(5,6,`group.page.members`),`
                  `)}}function ci(n,d){n&1&&(KD(0),iL(1,`translate`)),n&2&&Fv(`
                  `,oL(1,1,`group.page.members`),`
                `)}function pi(n,d){if(n&1&&(KD(0,`
                              `),Pu(1,`span`,40),KD(2),iL(3,`translate`),Mv(),KD(4,`
                            `)),n&2){let t=RD().$implicit;xC(2),Lv(oL(3,1,`group.page.`+t.status))}}function mi(n,d){n&1&&(KD(0,`
                              `),Pu(1,`span`,40),KD(2),iL(3,`translate`),Mv(),KD(4,`
                            `)),n&2&&(xC(2),Lv(oL(3,1,`group.page.notgroupable`)))}function _i(n,d){if(n&1&&(KD(0,`
                              `),Pu(1,`span`),KD(2),iL(3,`healthLabel`),iL(4,`translate`),Mv(),KD(5,`
                            `)),n&2){let t=RD().$implicit,o=RD(5);xC(),Sz(Uz(`badge rounded-pill health-`,o.healthTone(t.health))),xC(),Lv(oL(4,6,oL(3,4,t.health)))}}function ui(n,d){if(n&1){let t=nz();KD(0,`
                        `),Pu(1,`tr`),KD(2,`
                          `),Pu(3,`td`),KD(4,`
                            `),Pu(5,`span`),KD(6),Mv(),KD(7,`
                            `),CD(8,pi,5,3)(9,mi,5,3),Mv(),KD(10,`
                          `),Pu(11,`td`),KD(12),Pu(13,`span`,78),KD(14),Mv(),KD(15,`
                          `),Mv(),KD(16,`
                          `),Pu(17,`td`,44),KD(18),Mv(),KD(19,`
                          `),Pu(20,`td`),KD(21,`
                            `),CD(22,_i,6,8),Mv(),KD(23,`
                          `),Pu(24,`td`,79),KD(25,`
                            `),Pu(26,`button`,50),tp(`click`,function(){let l=Wk(t).$implicit,m=RD(5);return $k(m.toggleRemove(l))}),KD(27),iL(28,`translate`),Mv(),KD(29,`
                          `),Mv(),KD(30,`
                        `),Mv(),KD(31,`
                      `)}if(n&2){let t=d.$implicit;xC(),HD(`added`,t.status===`added`)(`removed`,t.status===`removed`),xC(4),HD(`text-decoration-line-through`,t.status===`removed`),xC(),Lv(t.widgets.length?t.widgets.join(` · `):t.deviceName),xC(2),DD(t.status!==`kept`?8:t.groupable?-1:9),xC(4),Fv(`
                            `,t.model||t.deviceName,`
                            `),xC(2),Lv(t.nwkId),xC(4),Lv(t.ep),xC(4),DD(t.health?22:-1),xC(5),Fv(`
                              `,oL(28,13,t.status===`kept`?`group.page.remove`:`group.page.undo`),`
                            `)}}function xi(n,d){if(n&1&&(KD(0,`
                `),Pu(1,`div`,75),KD(2,`
                  `),Pu(3,`table`,76),KD(4,`
                    `),Pu(5,`thead`),KD(6,`
                      `),Pu(7,`tr`),KD(8,`
                        `),Pu(9,`th`),KD(10),iL(11,`translate`),Mv(),KD(12,`
                        `),Pu(13,`th`),KD(14),iL(15,`translate`),Mv(),KD(16,`
                        `),Pu(17,`th`),KD(18),iL(19,`translate`),Mv(),KD(20,`
                        `),Pu(21,`th`),KD(22),iL(23,`translate`),Mv(),KD(24,`
                        `),Pu(25,`th`),KD(26,`
                          `),Pu(27,`span`,77),KD(28),iL(29,`translate`),Mv(),KD(30,`
                        `),Mv(),KD(31,`
                      `),Mv(),KD(32,`
                    `),Mv(),KD(33,`
                    `),Pu(34,`tbody`),KD(35,`
                      `),ID(36,ui,32,15,null,null,pt),Mv(),KD(38,`
                  `),Mv(),KD(39,`
                `),Mv(),KD(40,`
              `)),n&2){let t=RD(4);xC(10),Lv(oL(11,5,`group.page.col.widget`)),xC(4),Lv(oL(15,7,`group.page.col.device`)),xC(4),Lv(oL(19,9,`group.page.col.ep`)),xC(4),Lv(oL(23,11,`group.page.col.health`)),xC(6),Lv(oL(29,13,`group.page.remove`)),xC(8),TD(t.draft.members)}}function gi(n,d){n&1&&(KD(0,`
                `),Pu(1,`p`,80),KD(2),iL(3,`translate`),Mv(),KD(4,`
              `)),n&2&&(xC(2),Lv(oL(3,1,`group.page.members.none`)))}function Ci(n,d){if(n&1){let t=nz();KD(0,`
                      `),KD(1,`
                      `),Pu(2,`li`,82),tp(`mousedown`,function(l){return l.preventDefault()})(`mouseenter`,function(){let l=Wk(t).$index,m=RD(5);return $k(m.addActive=l)})(`click`,function(){let l=Wk(t).$implicit,m=RD(5);return $k(m.add(l))}),KD(3,`
                        `),Qu(4,`i`,83),KD(5,`
                        `),Pu(6,`span`),KD(7,`
                          `),Pu(8,`b`),KD(9),Mv(),KD(10,`
                          `),Pu(11,`span`,40),KD(12),Pu(13,`span`,44),KD(14),Mv(),KD(15,`
                          `),Mv(),KD(16,`
                        `),Mv(),KD(17,`
                      `),Mv(),KD(18,`
                    `)}if(n&2){let t=d.$implicit,o=d.$index,l=RD(5);xC(2),HD(`active`,o===l.addActive),xv(`id`,`group-add-`+o),Yu(`aria-selected`,o===l.addActive),xC(7),Lv(l.addLabel(t)),xC(3),Fv(`
                            `,t.model||t.deviceName,` \xB7
                            `),xC(2),YD(``,t.nwkId,` / `,t.ep)}}function fi(n,d){if(n&1&&(KD(0,`
                      `),Pu(1,`li`,84),KD(2),iL(3,`translate`),Mv(),KD(4,`
                    `)),n&2){let t=RD(5);xC(2),Fv(`
                        `,oL(3,1,t.addSearch.trim()?`group.page.add.none`:`group.page.add.empty`),`
                      `)}}function hi(n,d){if(n&1&&(KD(0,`
                  `),Pu(1,`ul`,81),KD(2,`
                    `),ID(3,Ci,19,8,null,null,pt,!1,fi,5,3),Mv(),KD(6,`
                `)),n&2){let t=RD(4);xC(3),TD(t.candidates)}}function bi(n,d){if(n&1){let t=nz();KD(0,`
            `),Pu(1,`app-group-scenes`,85),tp(`changed`,function(){Wk(t);let l=RD(4);return $k(l.readScenes())}),Mv(),KD(2,`
          `)}if(n&2){let t=RD(4);xC(),xv(`groupId`,t.draft.id)(`revision`,t.rows)(`enabled`,t.scenesEnabled)(`endpoints`,t.endpoints)(`focusScene`,t.focusScene)}}function vi(n,d){if(n&1){let t=nz();KD(0,`
            `),Pu(1,`div`,86),KD(2,`
              `),Pu(3,`span`),KD(4),iL(5,`translate`),Mv(),KD(6,`
              `),Pu(7,`span`,49),KD(8,`
                `),Pu(9,`button`,50),tp(`click`,function(){Wk(t);let l=RD(4);return $k(l.confirmDelete=!1)}),KD(10),iL(11,`translate`),Mv(),KD(12,`
                `),Pu(13,`button`,87),tp(`click`,function(){Wk(t);let l=RD(4);return $k(l.delete())}),KD(14),iL(15,`translate`),Mv(),KD(16,`
              `),Mv(),KD(17,`
            `),Mv(),KD(18,`
          `)}if(n&2){let t=RD(4);xC(4),Lv(aL(5,4,`group.page.delete.confirm`,Zz(11,ct,t.selectedRow==null?null:t.selectedRow.group.GroupName))),xC(6),Fv(`
                  `,oL(11,7,`group.page.cancel`),`
                `),xC(3),xv(`disabled`,t.saving),xC(),Fv(`
                  `,oL(15,9,`group.page.delete.yes`),`
                `)}}function Si(n,d){if(n&1){let t=nz();KD(0,`
              `),Pu(1,`button`,88),tp(`click`,function(){Wk(t);let l=RD(4);return $k(l.confirmDelete=!0)}),KD(2),iL(3,`translate`),Mv(),KD(4,`
            `)}n&2&&(xC(2),Fv(`
                `,oL(3,1,`group.page.delete`),`
              `))}function wi(n,d){n&1&&(KD(0,`
              `),Pu(1,`span`,89),KD(2),iL(3,`translate`),Mv(),KD(4,`
            `)),n&2&&(xC(2),Lv(oL(3,1,`group.page.invalid`)))}function yi(n,d){n&1&&(KD(0,`
                `),Qu(1,`span`,90),KD(2,`
              `))}function Ei(n,d){if(n&1){let t=nz();KD(0,`
          `),Pu(1,`div`,53),KD(2,`
            `),Pu(3,`div`,54),KD(4,`
              `),Pu(5,`label`,55),KD(6),iL(7,`translate`),Mv(),KD(8,`
              `),Pu(9,`input`,56),xO(),iI(`ngModelChange`,function(l){Wk(t);let m=RD(3);return Fz(m.draft.name,l)||(m.draft.name=l),$k(l)}),Mv(),KD(10,`
            `),Mv(),KD(11,`
            `),CD(12,oi,5,6),Mv(),KD(13,`

          `),Pu(14,`dl`,57),KD(15,`
            `),Pu(16,`div`),KD(17,`
              `),Pu(18,`dt`),KD(19,`
                `),Pu(20,`label`,58),KD(21),iL(22,`translate`),Mv(),KD(23,`
              `),Mv(),KD(24,`
              `),Pu(25,`dd`,44),KD(26,`
                `),CD(27,ai,1,1)(28,ri,4,6),Mv(),KD(29,`
            `),Mv(),KD(30,`
            `),CD(31,li,11,4),Mv(),KD(32,`

          `),CD(33,si,5,5),Pu(34,`div`,59),KD(35,`
            `),Pu(36,`div`,60),KD(37,`
              `),Pu(38,`input`,61),xO(),iI(`ngModelChange`,function(l){Wk(t);let m=RD(3);return Fz(m.draft.coordinator,l)||(m.draft.coordinator=l),$k(l)}),Mv(),KD(39,`
              `),Pu(40,`label`,62),KD(41),iL(42,`translate`),Mv(),KD(43,`
            `),Mv(),KD(44,`
            `),Pu(45,`span`,40),KD(46),iL(47,`translate`),Mv(),KD(48,`
          `),Mv(),KD(49,`

          `),Pu(50,`div`,59),KD(51,`
            `),Pu(52,`div`,63),KD(53,`
              `),Pu(54,`h2`,30),KD(55,`
                `),CD(56,di,7,8)(57,ci,2,3),Mv(),KD(58,`
              `),Pu(59,`span`,40),KD(60),iL(61,`translate`),Mv(),KD(62,`
            `),Mv(),KD(63,`
            `),Pu(64,`div`,64),KD(65,`
              `),CD(66,xi,41,15)(67,gi,5,3),Pu(68,`div`,65),KD(69,`
                `),Pu(70,`input`,66),iL(71,`translate`),iL(72,`translate`),xO(),iI(`ngModelChange`,function(l){Wk(t);let m=RD(3);return Fz(m.addSearch,l)||(m.addSearch=l),$k(l)}),tp(`ngModelChange`,function(){Wk(t);let l=RD(3);return $k(l.onAddSearch())})(`focus`,function(){Wk(t);let l=RD(3);return $k(l.openAdd())})(`click`,function(){Wk(t);let l=RD(3);return $k(l.addOpen=!0)})(`blur`,function(){Wk(t);let l=RD(3);return $k(l.addOpen=!1)})(`keydown`,function(l){Wk(t);let m=RD(3);return $k(m.onAddKey(l))}),Mv(),KD(73,`
                `),CD(74,hi,7,1),Pu(75,`span`,40),KD(76),iL(77,`translate`),Mv(),KD(78,`
              `),Mv(),KD(79,`
            `),Mv(),KD(80,`
          `),Mv(),KD(81,`

          `),CD(82,bi,3,5),CD(83,vi,19,13),Pu(84,`div`,67),KD(85,`
            `),CD(86,Si,5,3),CD(87,wi,5,3),Pu(88,`button`,68),tp(`click`,function(){Wk(t);let l=RD(3);return $k(l.discard())}),KD(89),iL(90,`translate`),Mv(),KD(91,`
            `),Pu(92,`button`,69),tp(`click`,function(){Wk(t);let l=RD(3);return $k(l.save())}),KD(93,`
              `),CD(94,yi,3,0),KD(95),iL(96,`translate`),Mv(),KD(97,`
          `),Mv(),KD(98,`
        `)}if(n&2){let t=RD(3);xC(6),Lv(oL(7,32,`group.page.name`)),xC(3),nI(`ngModel`,t.draft.name),PO(),xC(3),DD(t.changes?12:-1),xC(9),Lv(oL(22,34,`group.page.facts.id`)),xC(6),DD(t.draft.id?27:28),xC(4),DD(t.selectedRow?.group.WidgetStyle||t.selectedRow?.group.Cluster?31:-1),xC(2),DD(t.draft.id?-1:33),xC(5),nI(`ngModel`,t.draft.coordinator),PO(),xC(3),Lv(oL(42,36,`group.page.coord.title`)),xC(5),Lv(oL(47,38,`group.page.coord.text`)),xC(6),HD(`folded`,t.membersHidden),xC(4),DD(t.draft.id?56:57),xC(4),Lv(aL(61,40,`group.page.members.after`,Zz(53,U,t.membersAfterSave))),xC(4),xv(`hidden`,t.membersHidden),xC(2),DD(t.draft.members.length?66:67),xC(4),nI(`ngModel`,t.addSearch),xv(`placeholder`,oL(71,43,`group.page.add`)),Yu(`aria-expanded`,t.addOpen)(`aria-activedescendant`,t.addOpen&&t.candidates.length?`group-add-`+t.addActive:null)(`aria-label`,oL(72,45,`group.page.add`)),PO(),xC(4),DD(t.addOpen?74:-1),xC(2),Lv(oL(77,47,`group.page.add.hint`)),xC(6),DD(t.draft.id?82:-1),xC(),DD(t.confirmDelete?83:-1),xC(3),DD(t.draft.id?86:-1),xC(),DD(!t.valid&&t.changes?87:-1),xC(),xv(`disabled`,!t.changes||t.saving),xC(),Fv(`
              `,oL(90,49,`group.page.discard`),`
            `),xC(3),xv(`disabled`,!t.changes||!t.valid||t.saving),xC(2),DD(t.saving?94:-1),xC(),Fv(`
              `,oL(96,51,`group.page.save`),`
            `)}}function Ii(n,d){if(n&1){let t=nz();KD(0,`
    `),Pu(1,`div`,27),KD(2,`
      `),Pu(3,`aside`,28),iL(4,`translate`),KD(5,`
        `),Pu(6,`div`,29),KD(7,`
          `),Pu(8,`h2`,30),KD(9),iL(10,`translate`),Mv(),KD(11,`
          `),Pu(12,`button`,31),tp(`click`,function(){Wk(t);let l=RD(2);return $k(l.select(`new`))}),KD(13,`
            `),Qu(14,`i`,32),KD(15),iL(16,`translate`),Mv(),KD(17,`
        `),Mv(),KD(18,`
        `),Pu(19,`div`,33),KD(20,`
          `),Pu(21,`input`,34),iL(22,`translate`),iL(23,`translate`),xO(),iI(`ngModelChange`,function(l){Wk(t);let m=RD(2);return Fz(m.search,l)||(m.search=l),$k(l)}),Mv(),KD(24,`
        `),Mv(),KD(25,`
        `),CD(26,qn,6,3)(27,Kn,5,3),Pu(28,`ul`,35),KD(29,`
          `),CD(30,Zn,18,6),ID(31,ti,25,14,null,null,Bn),Mv(),KD(33,`
      `),Mv(),KD(34,`

      `),Pu(35,`section`,36),KD(36,`
        `),CD(37,ni,20,14),CD(38,ii,5,3)(39,Ei,99,55),Mv(),KD(40,`
    `),Mv(),KD(41,`
  `)}if(n&2){let t=RD(2);xC(3),Yu(`aria-label`,oL(4,10,`group.page.list`)),xC(6),Lv(oL(10,12,`group.page.list`)),xC(6),Fv(``,oL(16,14,`group.page.new`),`
          `),xC(6),nI(`ngModel`,t.search),xv(`placeholder`,oL(22,16,`group.page.search`)),Yu(`aria-label`,oL(23,18,`group.page.search`)),PO(),xC(5),DD(t.loaded?t.rows.length?-1:27:26),xC(4),DD(t.draft&&!t.draft.id?30:-1),xC(),TD(t.filteredRows),xC(6),DD(t.pendingSelect?37:-1),xC(),DD(t.draft?39:38)}}function Mi(n,d){if(n&1&&(KD(0,`
  `),CD(1,zn,14,7),CD(2,$n,13,19),CD(3,Un,3,2)(4,Ii,42,20)),n&2){let t=RD();xC(),DD(t.sent?1:-1),xC(),DD(t.sceneGroups?2:-1),xC(),DD(t.byScene&&t.sceneGroups?3:4)}}var ki=`enableNativeScenes`;var st=`members`;var Oi=/^[0-9a-f]{1,4}$/i;var Ti=65527;var Ni={GROUP_ID_INVALID:`group.page.id.invalid`,GROUP_ID_RESERVED:`group.page.id.reserved`,GROUP_ID_IN_USE:`group.page.id.inuse`};var Pi=[0,3e3,8e3];var dt=5e3;var mt=(()=>{class n extends p{apiService;headerService;toastr;translate;enabled=!0;starting=!1;loaded=!1;scanStatus=null;scenesEnabled=!1;sceneGroups=null;byScene=!1;focusScene=null;endpoints=/* @__PURE__ */ new Map;membersCollapsed=xe(st);healthTone=bD;rows=[];groupable=/* @__PURE__ */ new Map;coordinatorNwkId=`0000`;coordinatorIeee=``;search=``;addSearch=``;addOpen=!1;addActive=0;selectedId=null;draft=null;pendingSelect=null;confirmDelete=!1;saving=!1;sent=!1;restartNeeded=!1;devices=/* @__PURE__ */ new Map;scanPoll=null;sceneRead=null;scenePoll=null;constructor(t,o,l,m){super(),this.apiService=t,this.headerService=o,this.toastr=l,this.translate=m}ngOnInit(){this.apiService.getPluginhealth().subscribe(t=>{this.starting=t?.GroupStatus===`Starting`,this.enabled=t?.GroupStatus!==void 0&&!this.starting,this.scanStatus=t?.GroupStatus??null,this.enabled?(this.load(),this.scanStatus===`scan`&&this.followScan(),this.readScenesSetting()):this.loaded=!0})}scanGroups(){this.apiService.getRescanGroup().subscribe(()=>{this.toastr.success(this.translate.instant(`api.global.succes.scanlaunched.notify`)),this.scanStatus=`scan`,this.followScan(),this.apiService.getRestartNeeded().subscribe(t=>{t?.RestartNeeded===1&&this.headerService.setRestart(!0)})})}followScan(){this.scanPoll?.unsubscribe(),this.scanPoll=hn$1(dt,dt).pipe(Ai(()=>this.apiService.getPluginhealth())).subscribe(t=>{this.scanStatus=t?.GroupStatus??null,this.scanStatus!==`scan`&&(this.scanPoll?.unsubscribe(),this.scanPoll=null,this.load())}),this.subs.sink=this.scanPoll}readScenesSetting(){this.subs.sink=this.apiService.getSettings().subscribe(t=>{let o=(t||[]).flatMap(l=>l.ListOfSettings||[]).find(l=>l.Name===ki);this.scenesEnabled=!!o&&![`0`,`false`].includes(String(o.current_value))&&!!o.current_value,this.readScenes()})}readScenes(){this.scenesEnabled&&(this.scenePoll?.unsubscribe(),this.sceneRead?.unsubscribe(),this.sceneRead=this.apiService.getAllScenes().subscribe({next:t=>{this.sceneGroups=t||[],this.sceneGroups.some(he)&&(this.scenePoll=hn$1(2e3).subscribe(()=>this.readScenes()),this.subs.sink=this.scenePoll)},error:t=>{t?.error?.error===`SCENES_DISABLED`&&(this.sceneGroups=null,this.byScene=!1)}}),this.subs.sink=this.sceneRead)}showGroups(){this.byScene=!1,this.focusScene=null}showScenes(){this.byScene=!0,this.readScenes()}openScene(t){this.focusScene=t,this.byScene=!1,this.select(t.groupId)}sceneCountOf(t){return this.sceneGroups?.find(o=>o.groupId===t)?.scenes.length??0}get sceneCount(){return(this.sceneGroups||[]).reduce((t,o)=>t+o.scenes.length,0)}get groupsWithScenes(){return(this.sceneGroups||[]).filter(t=>t.scenes.length).length}get scenesToCheck(){return(this.sceneGroups||[]).flatMap(t=>t.scenes).filter(re).length}get devicesInAGroup(){return new Set(this.rows.flatMap(t=>t.members.map(o=>o.nwkId))).size}get groupableNotInAGroup(){let t=new Set(this.rows.flatMap(o=>o.members.map(l=>l.nwkId)));return new Set([...this.groupable.values()].map(o=>o.nwkId).filter(o=>!t.has(o))).size}get groupsWithCoordinator(){return this.rows.filter(t=>t.coordinator).length}get groupsNeedingAttention(){return this.rows.filter(t=>t.down>0).length}get filteredRows(){let t=this.search.trim().toLowerCase();return t?this.rows.filter(o=>o.group.GroupName.toLowerCase().includes(t)||o.group._GroupId.toLowerCase().includes(t)||o.members.some(l=>this.matches(l,t))):this.rows}select(t){if(this.draft&&this.changes>0&&t!==(this.draft.id??`new`)){this.pendingSelect=t;return}this.open(t)}confirmSwitch(){let t=this.pendingSelect;this.pendingSelect=null,this.open(t)}get selectedRow(){return this.rows.find(t=>t.group._GroupId===this.draft?.id)}get changes(){return this.draft?this.draft.members.filter(t=>t.status!==`kept`).length+(this.draft.name.trim()!==this.draft.baseName?1:0)+(this.draft.coordinator!==this.draft.baseCoordinator?1:0):0}get membersHidden(){return this.membersCollapsed&&!!this.draft?.id}toggleMembers(){this.membersCollapsed=!this.membersCollapsed,ge(st,this.membersCollapsed)}get membersAfterSave(){return this.draft?this.draft.members.filter(t=>t.status!==`removed`).length:0}get valid(){return!!this.draft&&!!this.draft.name.trim()&&!this.requestedIdProblem&&(this.membersAfterSave>0||this.draft.coordinator)}get requestedId(){let t=this.draft?.requestedId.trim().toLowerCase();return t?t.padStart(4,`0`):null}get requestedIdProblem(){let t=this.requestedId;return t?Oi.test(t)?parseInt(t,16)===0||parseInt(t,16)>Ti?`group.page.id.reserved`:this.rows.some(o=>o.group._GroupId===t)?`group.page.id.inuse`:null:`group.page.id.invalid`:null}get candidates(){if(!this.draft)return[];let t=this.addSearch.trim().toLowerCase(),o=new Set(this.draft.members.map(l=>l.key));return[...this.groupable.values()].filter(l=>!o.has(l.key)&&(!t||this.matches(l,t))).sort((l,m)=>this.addLabel(l).localeCompare(this.addLabel(m))||l.key.localeCompare(m.key))}addLabel(t){return t.widgets.join(` · `)||t.deviceName||t.nwkId}openAdd(){this.addOpen=!0,this.addActive=0}onAddSearch(){this.addOpen=!0,this.addActive=0}onAddKey(t){let o=this.addOpen?this.candidates.length:0;switch(t.key){case`ArrowDown`:case`ArrowUp`:if(t.preventDefault(),!this.addOpen){this.openAdd();return}o&&(this.addActive=(this.addActive+(t.key===`ArrowDown`?1:o-1))%o,this.showActive());break;case`Enter`:o&&(t.preventDefault(),this.add(this.candidates[Math.min(this.addActive,o-1)]));break;case`Escape`:this.addOpen&&(t.preventDefault(),this.addOpen=!1)}}toggleRemove(t){let o=this.draft;o&&(t.status===`added`?o.members=o.members.filter(l=>l!==t):t.status=t.status===`removed`?`kept`:`removed`)}add(t){this.draft&&(this.draft.members.push(x(w({},t),{status:`added`})),this.addSearch=``,this.addActive=Math.min(this.addActive,Math.max(this.candidates.length-1,0)))}showActive(){setTimeout(()=>document.getElementById(`group-add-`+this.addActive)?.scrollIntoView({block:`nearest`}))}discard(){this.open(this.draft?.id??null)}save(){let t=this.draft;if(!t||!this.valid||this.saving)return;let o=t.id?this.rows.map(l=>l.group._GroupId===t.id?this.payloadOfDraft(t):this.payloadOf(l)):[this.payloadOfDraft(t)];this.send(o,t.id??this.requestedId,t.name.trim())}delete(){let t=this.draft?.id;!t||this.saving||(this.confirmDelete=!1,this.send(this.rows.filter(o=>o.group._GroupId!==t).map(o=>this.payloadOf(o)),t,null))}load(t=this.draft?.id??null,o=null){this.subs.sink=Ls({available:this.apiService.getZGroupDevicesAvalaible().pipe(Y(()=>ge$1([]))),groups:this.apiService.getZGroups().pipe(Y(()=>ge$1([]))),devices:this.apiService.getZDevices().pipe(Y(()=>ge$1([])))}).subscribe(({available:l,groups:m,devices:S})=>{this.devices=new Map((S||[]).map(O=>[O._NwkId,O])),this.readGroupable(l||[]),this.rows=(Array.isArray(m)?m:[]).map(O=>this.toRow(O)).sort((O,ut)=>O.group._GroupId.localeCompare(ut.group._GroupId)),this.endpoints=new Map([...this.rows.flatMap(O=>O.members),...this.groupable.values()].map(O=>[R(O.ieee,O.ep),O])),this.loaded=!0,this.readScenes();let Ge=(o?[...this.rows].reverse().find(O=>O.group.GroupName===o)?.group._GroupId:null)??t;(!this.draft||this.changes===0)&&this.open(this.rows.some(O=>O.group._GroupId===Ge)?Ge:this.rows[0]?.group._GroupId??null)})}send(t,o,l){this.saving=!0;let m=!!this.requestedId;(m?this.apiService.createZGroupWithId(t):this.apiService.putZGroups(t)).subscribe({next:()=>{this.saving=!1,this.sent=!0,this.toastr.success(this.translate.instant(`api.global.succes.saved.notify`)),this.apiService.getRestartNeeded().subscribe(S=>{this.restartNeeded=S?.RestartNeeded>0,this.restartNeeded&&this.headerService.setRestart(!0)}),this.draft=null,Pi.forEach(S=>{this.subs.sink=hn$1(S).subscribe(()=>this.load(o,l&&!o?l:null))})},error:S=>{if(this.saving=!1,m){let k=Ni[S?.error?.error];this.toastr.error(k?this.translate.instant(k):S?.status+` `+S?.statusText,this.translate.instant(`api.global.error.notify`))}}})}open(t){if(this.focusScene?.groupId!==t&&(this.focusScene=null),this.confirmDelete=!1,this.addSearch=``,t===`new`){this.draft={id:null,requestedId:``,name:``,coordinator:!1,members:[],baseName:``,baseCoordinator:!1};return}let o=this.rows.find(l=>l.group._GroupId===t);this.draft=o?{id:o.group._GroupId,requestedId:``,name:o.group.GroupName,coordinator:o.coordinator,members:o.members.map(l=>x(w({},l),{status:`kept`})),baseName:o.group.GroupName,baseCoordinator:o.coordinator}:null}readGroupable(t){this.groupable=/* @__PURE__ */ new Map,t.forEach((o,l)=>{if(l===0||o._NwkId===`0000`){this.coordinatorNwkId=o._NwkId||`0000`,this.coordinatorIeee=o.WidgetList?.[0]?.IEEE??``;return}(o.WidgetList||[]).forEach(m=>{let S=Pe(o._NwkId,m.Ep),k=this.groupable.get(S)??this.endpoint(o._NwkId,m.Ep,m.IEEE,!0);m.Name&&!k.widgets.includes(m.Name)&&k.widgets.push(m.Name),this.groupable.set(S,k)})})}toRow(t){let o$1=[],l=!1;return(t.Devices||[]).forEach(m=>{if(m._NwkId===this.coordinatorNwkId||m._NwkId===`0000`){l=!0;return}let S=Pe(m._NwkId,m.Ep);o$1.some(k=>k.key===S)||o$1.push(this.groupable.get(S)??this.endpoint(m._NwkId,m.Ep,m.IEEE,!1))}),{group:t,members:o$1,coordinator:l,down:o$1.filter(m=>o(s(m.health))).length}}endpoint(t,o,l,m){let S=this.devices.get(t);return{key:Pe(t,o),nwkId:t,ep:o,ieee:l||S?.IEEE||``,widgets:[],deviceName:S?.ZDeviceName||t,model:S?.Model||``,health:S?.Health??``,groupable:m}}payloadOf(t){return{_GroupId:t.group._GroupId,GroupName:t.group.GroupName,coordinatorInside:t.coordinator,devicesSelected:(t.group.Devices||[]).map(o=>({_NwkId:o._NwkId,Ep:o.Ep,IEEE:o.IEEE}))}}payloadOfDraft(t){let o=t.members.filter(l=>l.status!==`removed`).map(l=>({_NwkId:l.nwkId,Ep:l.ep,IEEE:l.ieee}));if(t.coordinator){let l=(this.selectedRow?.group.Devices||[]).find(m=>m._NwkId===this.coordinatorNwkId||m._NwkId===`0000`);o.push({_NwkId:l?._NwkId??this.coordinatorNwkId,Ep:l?.Ep??`01`,IEEE:l?.IEEE||this.coordinatorIeee})}return x(w(w({},t.id?{_GroupId:t.id}:{}),this.requestedId?{requestedGroupId:this.requestedId}:{}),{GroupName:t.name.trim(),coordinatorInside:t.coordinator,devicesSelected:o})}matches(t,o){return[t.deviceName,t.model,t.nwkId,...t.widgets].some(l=>(l||``).toLowerCase().includes(o))}static ɵfac=function(o){return new(o||n)(He(Yee),He(R$1),He(ax),He(eo))};static ɵcmp=$u({type:n,selectors:[[`app-group`]],standalone:!1,features:[yD$1],decls:17,vars:8,consts:[[`active`,`group`],[1,`page-head`],[1,`lead-text`],[`href`,`https://zigbeefordomoticz.github.io/wiki/en-eng/WebUI_Management#group-management`,`target`,`_blank`],[`role`,`status`,1,`figures`],[1,`figure`],[1,`figure-label`],[1,`dot`,`dot-secondary`],[1,`figure-value`],[1,`figure-detail`],[1,`figure-detail`,`figure-actions`],[`type`,`button`,1,`btn`,`btn-outline-primary`,`btn-sm`,3,`click`,`disabled`],[`routerLink`,`/admin`,3,`queryParams`],[`role`,`status`,1,`alert`,`alert-info`],[`translate`,`admin.groups.starting.title`],[`translate`,`admin.groups.starting.text`],[`role`,`status`,1,`alert`,`alert-warning`,`d-flex`,`flex-wrap`,`gap-2`,`align-items-center`,`justify-content-between`],[`translate`,`admin.groups.off.title`],[`translate`,`admin.groups.off.text`],[`routerLink`,`/settings`,1,`btn`,`btn-outline-dark`],[`role`,`status`,1,`alert`,`alert-info`,`d-flex`,`gap-2`,`align-items-start`],[`aria-hidden`,`true`,1,`fa`,`fa-circle-info`,`mt-1`],[`type`,`button`,1,`btn-close`,`ms-auto`,3,`click`],[1,`fw-semibold`,`mt-1`],[`role`,`group`,1,`btn-group`,`btn-group-sm`,`view-switch`],[`type`,`button`,1,`btn`,3,`click`],[3,`changed`,`openScene`,`groups`,`endpoints`],[1,`group-layout`],[1,`card`,`group-list`],[1,`list-head`],[1,`card-title`,`mb-0`],[`type`,`button`,1,`btn`,`btn-primary`,`btn-sm`,3,`click`],[`aria-hidden`,`true`,1,`fa`,`fa-plus`,`me-1`],[1,`list-search`],[`type`,`search`,1,`form-control`,`form-control-sm`,3,`ngModelChange`,`ngModel`,`placeholder`],[1,`list-unstyled`,`mb-0`],[1,`card`,`group-editor`],[1,`hint`,`p-3`,`mb-0`],[1,`fa`,`fa-sync`,`fa-spin`,`me-2`],[`type`,`button`,`aria-current`,`true`,1,`group-item`,`active`],[1,`hint`],[`type`,`button`,1,`group-item`,3,`click`],[1,`min-w-0`],[1,`d-block`,`text-break`],[1,`font-monospace`],[1,`badge`,`rounded-pill`,`health-warning`],[1,`badge`,`rounded-pill`,`health-success`],[1,`badge`,`rounded-pill`,`health-secondary`],[`role`,`alertdialog`,`aria-live`,`polite`,1,`confirm-row`],[1,`d-flex`,`gap-2`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,`btn-sm`,3,`click`],[`type`,`button`,1,`btn`,`btn-danger`,`btn-sm`,3,`click`],[1,`hint`,`p-4`,`mb-0`],[1,`editor-head`],[1,`flex-grow-1`],[`for`,`groupName`,1,`form-label`,`fw-semibold`,`small`,`mb-1`],[`id`,`groupName`,`type`,`text`,`maxlength`,`64`,1,`form-control`,`name-input`,3,`ngModelChange`,`ngModel`],[1,`facts`],[`for`,`groupId`],[1,`editor-section`],[1,`form-check`,`form-switch`],[`id`,`coordinatorMember`,`type`,`checkbox`,`role`,`switch`,1,`form-check-input`,3,`ngModelChange`,`ngModel`],[`for`,`coordinatorMember`,1,`form-check-label`,`fw-semibold`],[1,`section-title`],[`id`,`group-members`,3,`hidden`],[1,`add-member`],[`type`,`search`,`role`,`combobox`,`autocomplete`,`off`,`aria-autocomplete`,`list`,`aria-controls`,`group-add-list`,1,`form-control`,`form-control-sm`,3,`ngModelChange`,`focus`,`click`,`blur`,`keydown`,`ngModel`,`placeholder`],[1,`editor-actions`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`,`disabled`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`,`disabled`],[1,`badge`,`rounded-pill`,`text-bg-primary`],[`id`,`groupId`,`type`,`text`,`autocomplete`,`off`,`maxlength`,`4`,1,`form-control`,`form-control-sm`,`font-monospace`,`group-id`,3,`ngModelChange`,`placeholder`,`ngModel`],[1,`hint`,`group-id-hint`],[`type`,`button`,`aria-controls`,`group-members`,1,`section-toggle`,3,`click`],[`aria-hidden`,`true`,1,`fa`],[1,`table-responsive`],[1,`table`,`table-sm`,`align-middle`,`mb-0`],[1,`visually-hidden`],[1,`hint`,`font-monospace`],[1,`text-end`],[1,`hint`,`mb-0`],[`id`,`group-add-list`,`role`,`listbox`,1,`candidates`,`list-unstyled`,`mb-0`],[`role`,`option`,1,`candidate`,3,`mousedown`,`mouseenter`,`click`,`id`],[`aria-hidden`,`true`,1,`fa`,`fa-plus`],[1,`hint`,`px-2`,`py-1`],[3,`changed`,`groupId`,`revision`,`enabled`,`endpoints`,`focusScene`],[`role`,`alertdialog`,1,`confirm-row`,`danger`],[`type`,`button`,1,`btn`,`btn-danger`,`btn-sm`,3,`click`,`disabled`],[`type`,`button`,1,`btn`,`btn-outline-danger`,`me-auto`,3,`click`],[1,`hint`,`me-auto`],[`aria-hidden`,`true`,1,`spinner-border`,`spinner-border-sm`,`me-1`]],template:function(o,l){o&1&&(CD(0,Rn,75,39),Qu(1,`app-management-tabs`,0),KD(2,`

`),Pu(3,`div`,1),KD(4,`
  `),Pu(5,`p`,2),KD(6),iL(7,`translate`),Mv(),KD(8,`
  `),Pu(9,`a`,3),KD(10),iL(11,`translate`),Mv(),KD(12,`
`),Mv(),KD(13,`

`),CD(14,Wn,8,0)(15,jn,15,3)(16,Mi,5,3)),o&2&&(DD(!l.starting&&l.enabled?0:-1),xC(6),Lv(oL(7,4,`group.page.lead`)),xC(4),Lv(oL(11,6,`group.page.help`)),xC(4),DD(l.starting?14:l.enabled?16:15))},dependencies:[wh,yp,Lg,qo,bf,yo,VJ,pD,rt,lt,qJ,yD],styles:[`.hint[_ngcontent-%COMP%]{display:block;font-size:.8125rem;font-weight:400;color:var(--%NS%bs-secondary-color)}.card-title[_ngcontent-%COMP%]{font-size:1rem;font-weight:600}.group-layout[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:1rem;align-items:flex-start}.group-list[_ngcontent-%COMP%]{flex:1 1 18rem;max-width:100%;overflow:hidden}.group-editor[_ngcontent-%COMP%]{flex:999 1 34rem;min-width:0}.list-head[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:center;justify-content:space-between;padding:.75rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.list-search[_ngcontent-%COMP%]{padding:.625rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.group-item[_ngcontent-%COMP%]{display:flex;gap:.75rem;align-items:center;justify-content:space-between;width:100%;padding:.625rem 1rem;font:inherit;color:var(--%NS%bs-body-color);text-align:left;background:none;border:0;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.group-item[_ngcontent-%COMP%]:hover{background-color:var(--%NS%bs-tertiary-bg)}.group-item.active[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle);box-shadow:inset 3px 0 0 var(--%NS%bs-primary)}.min-w-0[_ngcontent-%COMP%]{min-width:0}.editor-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem 1rem;align-items:flex-end;padding:1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.editor-head[_ngcontent-%COMP%]   .name-input[_ngcontent-%COMP%]{max-width:24rem}.facts[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 2.5rem;margin:0;padding:.75rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.facts[_ngcontent-%COMP%]   dt[_ngcontent-%COMP%]{font-size:.75rem;font-weight:400;color:var(--%NS%bs-secondary-color)}.facts[_ngcontent-%COMP%]   dd[_ngcontent-%COMP%]{margin:0;font-weight:600}.editor-section[_ngcontent-%COMP%]{padding:1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.section-title[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:baseline;justify-content:space-between;margin-bottom:.5rem}.section-title.folded[_ngcontent-%COMP%]{margin-bottom:0}.section-toggle[_ngcontent-%COMP%]{display:inline-flex;gap:.5rem;align-items:baseline;padding:0;font:inherit;color:inherit;cursor:pointer;background:none;border:0}.section-toggle[_ngcontent-%COMP%]   i[_ngcontent-%COMP%]{width:.75rem;font-size:.75rem;color:var(--%NS%bs-secondary-color)}.page-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 1.5rem;align-items:flex-end;justify-content:space-between;margin:0 0 1rem}.page-head[_ngcontent-%COMP%]   .lead-text[_ngcontent-%COMP%]{max-width:48rem;margin:0;color:var(--%NS%bs-secondary-color)}.group-id[_ngcontent-%COMP%]{width:13rem}.group-id-hint[_ngcontent-%COMP%]{margin:0;padding:.5rem 1rem;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.view-switch[_ngcontent-%COMP%]{margin-bottom:.75rem}.figures[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem;margin:1rem 0}.figure[_ngcontent-%COMP%]{flex:1 1 9.5rem;min-width:0;padding:.75rem 1rem;color:var(--%NS%bs-body-color);text-decoration:none;background-color:var(--%NS%bs-body-bg);border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}a.figure[_ngcontent-%COMP%]:hover{border-color:var(--%NS%bs-primary)}.figure-actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;align-items:center;margin-top:.25rem}.figure-warning[_ngcontent-%COMP%]{background-color:var(--%NS%bs-warning-bg-subtle);border-color:var(--%NS%bs-warning-border-subtle)}.figure-label[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:center;font-size:.75rem;font-weight:600;color:var(--%NS%bs-secondary-color);text-transform:uppercase;letter-spacing:.04em}.figure-value[_ngcontent-%COMP%]{margin-top:.25rem;font-size:1.375rem;font-weight:600;line-height:1.2;font-variant-numeric:tabular-nums}.figure-detail[_ngcontent-%COMP%]{min-height:1.2rem;font-size:.8125rem;color:var(--%NS%bs-secondary-color)}tr.added[_ngcontent-%COMP%]   td[_ngcontent-%COMP%]{background-color:var(--%NS%bs-success-bg-subtle)}tr.removed[_ngcontent-%COMP%]   td[_ngcontent-%COMP%]{color:var(--%NS%bs-secondary-color);background-color:var(--%NS%bs-danger-bg-subtle)}.add-member[_ngcontent-%COMP%]{display:flex;flex-direction:column;gap:.375rem;max-width:32rem;margin-top:.875rem}.candidates[_ngcontent-%COMP%]{max-height:15.5rem;overflow-y:auto;border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius)}.candidate[_ngcontent-%COMP%]{display:flex;gap:.625rem;align-items:center;width:100%;padding:.375rem .625rem;font:inherit;color:var(--%NS%bs-body-color);text-align:left;background:none;border:0;cursor:pointer;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.candidate.active[_ngcontent-%COMP%]{background-color:var(--%NS%bs-tertiary-bg)}.candidate[_ngcontent-%COMP%]:last-child{border-bottom:0}.candidate[_ngcontent-%COMP%]   i[_ngcontent-%COMP%]{color:var(--%NS%bs-success)}.confirm-row[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 1rem;align-items:center;justify-content:space-between;margin:1rem 1rem 0;padding:.625rem .875rem;font-size:.875rem;background-color:var(--%NS%bs-warning-bg-subtle);border:1px solid var(--%NS%bs-warning-border-subtle);border-radius:var(--%NS%bs-border-radius)}.confirm-row.danger[_ngcontent-%COMP%]{background-color:var(--%NS%bs-danger-bg-subtle);border-color:var(--%NS%bs-danger-border-subtle)}.editor-actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;align-items:center;justify-content:flex-end;padding:.75rem 1rem;background-color:var(--%NS%bs-tertiary-bg);border-radius:0 0 var(--%NS%bs-border-radius-lg) var(--%NS%bs-border-radius-lg)}`],changeDetection:1})}return n})();function Pe(n,d){return`${n}/${d}`}var Gi=[{path:``,component:mt,data:{title:`group`}}];var _t=(()=>{class n{static ɵfac=function(o){return new(o||n)};static ɵmod=hi$1({type:n});static ɵinj=Gn$1({imports:[fy.forChild(Gi),fy]})}return n})();var zo=(()=>{class n{static ɵfac=function(o){return new(o||n)};static ɵmod=hi$1({type:n});static ɵinj=Gn$1({imports:[_t,wR,Nn]})}return n})();export{zo as GroupModule};