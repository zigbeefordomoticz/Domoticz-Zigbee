import{$r as tp,$t as Fv,An as Qu,Ar as jz,B as Zo,Dt as $J,E as K0,En as QD,Er as iI,Fn as TD,Gn as Wk,H as bo,I as Wp,J as hR,Jn as XD,Jr as sL,Kt as DD,Mt as AD,Nn as SD,O as Lg,Or as iz,Ot as $k,Rn as UD,Rr as no,S as Hr,Sn as Ov,T as If,Ur as rI,Wr as rL,Xn as Xz,Xr as sx,_n as Mv,ai as xC,an as HR,bn as OD,dn as Kz,dr as aL,hn as MO,ii as wh,ir as ZJ,jn as RO,jr as lL,kt as $u,ln as ID,lr as _v,mn as Lv,mt as R,nn as Gn,nr as Yu,on as He,or as Zz,ot as yp,pi as w,si as xv,tt as qp,vn as ND,wn as Pu,wr as hi,xr as fy,yr as ete}from"./main-2PE5BKLL.js";var Pt=[`contentRestart`];var Ot=[`contentReset`];var Nt=[`contentErase`];var Et=[`contentDanger`];var Vt=()=>({action:`plugin`});var z=o=>({count:o});var It=(o,s)=>({count:o,term:s});var Bt=o=>({value:o});var Dt=(o,s)=>s._Theme;var Rt=(o,s)=>s.theme;var Mt=(o,s)=>s.id;var $t=(o,s)=>s.setting.Name;var zt=(o,s)=>s.label;var kt=(o,s)=>s.row.setting.Name;function Lt(o,s){if(o&1&&(XD(0),rL(1,`translate`)),o&2){let t=ND();Fv(`
          `,sL(1,1,`settings.fig.sections`,Kz(4,z,t.visibleThemes.length)),`
        `)}}function Wt(o,s){o&1&&XD(0,`
          \u2014
        `)}function jt(o,s){if(o&1&&(XD(0),rL(1,`translate`)),o&2){let t=ND();Fv(`
          `,aL(1,1,t.restartNeeded>0?`settings.fig.pending.needed`:`settings.fig.pending.none`),`
        `)}}function Gt(o,s){o&1&&(XD(0,`
          `),Pu(1,`span`,28),XD(2),Mv(),XD(3,`
        `)),o&2&&(xC(2),Lv(s))}function At(o,s){if(o&1){let t=iz();XD(0,`
      `),Pu(1,`button`,26),tp(`click`,function(){let i=Wk(t).$implicit,d=ND();return $k(d.selectTheme(i._Theme))}),XD(2,`
        `),Qu(3,`span`,27),rL(4,`translate`),XD(5,`
        `),DD(6,Gt,4,1),Mv(),XD(7,`
    `)}if(o&2){let t,n=s.$implicit,i=ND();xC(),UD(`active`,!i.filtering&&i.theme===n._Theme),Yu(`aria-current`,!i.filtering&&i.theme===n._Theme?`true`:null),xC(2),xv(`innerHTML`,aL(4,5,`setting.header.`+n._Theme),HR),xC(3),ID((t=i.changedIn(n._Theme))?6:-1,t)}}function Ht(o,s){if(o&1&&(XD(0),rL(1,`translate`)),o&2){let t=ND(2);Fv(`
          `,sL(1,1,t.matchCount?`settings.page.results`:`settings.page.noresult`,Xz(4,It,t.matchCount,t.search.trim())),`
        `)}}function Qt(o,s){if(o&1&&(XD(0),rL(1,`translate`)),o&2){let t=ND(2);Fv(`
          `,sL(1,1,t.matchCount?`settings.page.filter.results`:`settings.page.filter.none`,Kz(4,z,t.matchCount)),`
        `)}}function qt(o,s){if(o&1){let t=iz();XD(0,`
    `),Pu(1,`div`,29),XD(2,`
      `),Pu(3,`h2`),XD(4,`
        `),DD(5,Ht,2,7)(6,Qt,2,6),Mv(),XD(7,`
      `),Pu(8,`button`,30),tp(`click`,function(){Wk(t);let i=ND();return $k(i.clearFilters())}),XD(9),rL(10,`translate`),Mv(),XD(11,`
    `),Mv(),XD(12,`
  `)}if(o&2){let t=ND();xC(5),ID(t.search.trim()?5:6),xC(4),Fv(`
        `,aL(10,2,`settings.page.filter.clear`),`
      `)}}function Ut(o,s){if(o&1&&(XD(0,`
          `),Qu(1,`p`,35),rL(2,`translate`),XD(3,`
        `)),o&2){let t=ND().$implicit;xC(),xv(`innerHTML`,aL(2,1,`setting.subtitle.`+t.theme),HR)}}function Kt(o,s){if(o&1){let t=iz();XD(0,`
              `),Pu(1,`button`,38),tp(`click`,function(){let i=Wk(t).$implicit,d=ND(3);return $k(d.goTo(i))}),XD(2),Mv(),XD(3,`
            `)}if(o&2){let t=s.$implicit,n=ND(3);xC(),UD(`index-danger`,t.danger),xC(),Fv(`
                `,n.groupLabel(t),`
              `)}}function Xt(o,s){if(o&1&&(XD(0,`
          `),Pu(1,`nav`,36),rL(2,`translate`),XD(3,`
            `),Pu(4,`span`,37),XD(5),rL(6,`translate`),Mv(),XD(7,`
            `),TD(8,Kt,4,3,null,null,Mt),Mv(),XD(10,`
        `)),o&2){let t=ND().$implicit;xC(),Yu(`aria-label`,aL(2,2,`settings.page.index`)),xC(4),Lv(aL(6,4,`settings.page.index`)),xC(3),AD(t.cards)}}function Yt(o,s){o&1&&(XD(0,`
                  `),Qu(1,`p`,41),XD(2,`
                `))}function Jt(o,s){if(o&1&&(XD(0,`
              `),Pu(1,`div`,40),XD(2,`
                `),Pu(3,`h3`),XD(4),Mv(),XD(5,`
                `),DD(6,Yt,3,0),Mv(),XD(7,`
            `)),o&2){let t=ND().$implicit,n=ND(2);xC(4),Lv(n.groupLabel(t)),xC(2),ID(t.danger?6:-1)}}function Zt(o,s){if(o&1){let t=iz();XD(0,`
              `),Pu(1,`div`,42),XD(2,`
                `),Pu(3,`span`),XD(4),rL(5,`translate`),Mv(),XD(6,`
                `),Pu(7,`button`,43),tp(`click`,function(){Wk(t);let i=ND().$implicit,d=ND(2);return $k(d.toggle(i))}),XD(8),rL(9,`translate`),Mv(),XD(10,`
              `),Mv(),XD(11,`
            `)}if(o&2){let t=ND().$implicit;xC(4),Lv(sL(5,2,`settings.page.danger.count`,Kz(7,z,t.rows.length))),xC(4),Fv(`
                  `,aL(9,5,`settings.page.card.show`),`
                `)}}function te(o,s){o&1&&(XD(0,`
                  `),Pu(1,`div`,49),XD(2),Mv(),XD(3,`
                `)),o&2&&(xC(2),Lv(s))}function ee(o,s){if(o&1&&(XD(0,`
                        `),Pu(1,`span`,50),XD(2),Mv(),XD(3,`
                      `)),o&2){let t=ND().$implicit;xC(2),Lv(t.setting.Name)}}function ne(o,s){o&1&&(XD(0,`
                        `),Qu(1,`span`,51),XD(2,`
                      `))}function ie(o,s){o&1&&(XD(0,`
                        `),Qu(1,`span`,52),XD(2,`
                      `))}function oe(o,s){o&1&&(XD(0,`
                        `),Pu(1,`span`,53),XD(2),rL(3,`translate`),Mv(),XD(4,`
                      `)),o&2&&(xC(2),Lv(aL(3,1,`settings.page.badge.restart.`+s)))}function re(o,s){o&1&&(XD(0,`
                        `),Pu(1,`span`,54),XD(2),Mv(),XD(3,`
                      `)),o&2&&(xC(2),Lv(s))}function ae(o,s){if(o&1){let t=iz();XD(0,`
                        `),Pu(1,`div`,55),XD(2,`
                          `),Pu(3,`input`,56),MO(),rI(`ngModelChange`,function(i){Wk(t);let d=ND().$implicit,m=ND(4);return jz(m.values[d.setting.Name],i)||(m.values[d.setting.Name]=i),$k(i)}),Mv(),XD(4,`
                        `),Mv(),XD(5,`
                      `)}if(o&2){let t=ND().$implicit,n=ND(4);xC(3),xv(`id`,`setting-`+t.setting.Name),iI(`ngModel`,n.values[t.setting.Name]),RO()}}function le(o,s){if(o&1&&(XD(0,`
                            `),Pu(1,`option`,58),XD(2),Mv(),XD(3,`
                          `)),o&2){let t=s.$implicit;xC(),xv(`ngValue`,t.value),xC(),Lv(t.label)}}function se(o,s){if(o&1){let t=iz();XD(0,`
                        `),Pu(1,`select`,57),MO(),rI(`ngModelChange`,function(i){Wk(t);let d=ND().$implicit,m=ND(4);return jz(m.values[d.setting.Name],i)||(m.values[d.setting.Name]=i),$k(i)}),XD(2,`
                          `),TD(3,le,4,2,null,null,zt),Mv(),XD(5,`
                      `)}if(o&2){let t=ND().$implicit,n=ND(4);xC(),xv(`id`,`setting-`+t.setting.Name),iI(`ngModel`,n.values[t.setting.Name]),RO(),xC(2),AD(t.options)}}function ce(o,s){if(o&1){let t=iz();XD(0,`
                        `),Pu(1,`input`,59),MO(),rI(`ngModelChange`,function(i){Wk(t);let d=ND().$implicit,m=ND(4);return jz(m.values[d.setting.Name],i)||(m.values[d.setting.Name]=i),$k(i)}),Mv(),XD(2,`
                      `)}if(o&2){let t=ND().$implicit,n=ND(4);xC(),UD(`is-invalid`,!n.isValid(t)),xv(`id`,`setting-`+t.setting.Name),iI(`ngModel`,n.values[t.setting.Name]),RO()}}function de(o,s){if(o&1){let t=iz();XD(0,`
                        `),Pu(1,`input`,60),MO(),rI(`ngModelChange`,function(i){Wk(t);let d=ND().$implicit,m=ND(4);return jz(m.values[d.setting.Name],i)||(m.values[d.setting.Name]=i),$k(i)}),Mv(),XD(2,`
                      `)}if(o&2){let t=ND().$implicit,n=ND(4);xC(),xv(`id`,`setting-`+t.setting.Name)(`title`,n.values[t.setting.Name]||``),iI(`ngModel`,n.values[t.setting.Name]),RO()}}function me(o,s){if(o&1){let t=iz();XD(0,`
                        `),Pu(1,`input`,61),MO(),rI(`ngModelChange`,function(i){Wk(t);let d=ND().$implicit,m=ND(4);return jz(m.values[d.setting.Name],i)||(m.values[d.setting.Name]=i),$k(i)}),Mv(),XD(2,`
                      `)}if(o&2){let t=ND().$implicit,n=ND(4);xC(),UD(`is-invalid`,!n.isValid(t)),xv(`id`,`setting-`+t.setting.Name)(`title`,n.values[t.setting.Name]||``),iI(`ngModel`,n.values[t.setting.Name]),RO()}}function pe(o,s){o&1&&(XD(0,`
                              `),Pu(1,`span`,64),XD(2),Mv(),XD(3,`
                            `)),o&2&&(xC(2),Lv(s))}function _e(o,s){if(o&1){let t=iz();XD(0,`
                          `),Pu(1,`div`,62),XD(2,`
                            `),Pu(3,`input`,63),MO(),rI(`ngModelChange`,function(i){Wk(t);let d=ND(2).$implicit,m=ND(4);return jz(m.values[d.setting.Name],i)||(m.values[d.setting.Name]=i),$k(i)}),Mv(),XD(4,`
                            `),DD(5,pe,4,1),Mv(),XD(6,`
                        `)}if(o&2){let t,n=ND(2).$implicit,i=ND(4);xC(3),UD(`is-invalid`,!i.isValid(n)),xv(`id`,`setting-`+n.setting.Name),iI(`ngModel`,i.values[n.setting.Name]),Yu(`min`,n.setting.Min??null)(`max`,n.setting.Max??null)(`step`,i.step(n.setting)),RO(),xC(2),ID((t=i.unit(n.setting))?5:-1,t)}}function ge(o,s){if(o&1){let t=iz();XD(0,`
                          `),Pu(1,`input`,65),MO(),rI(`ngModelChange`,function(i){Wk(t);let d=ND(2).$implicit,m=ND(4);return jz(m.values[d.setting.Name],i)||(m.values[d.setting.Name]=i),$k(i)}),Mv(),XD(2,`
                        `)}if(o&2){let t=ND(2).$implicit,n=ND(4);xC(),xv(`id`,`setting-`+t.setting.Name),iI(`ngModel`,n.values[t.setting.Name]),RO()}}function ue(o,s){if(o&1&&(XD(0,`
                        `),DD(1,_e,7,8)(2,ge,3,2)),o&2){let t=ND().$implicit,n=ND(4);xC(),ID(n.numeric(t.setting)?1:2)}}function xe(o,s){o&1&&(XD(0,`
                      `),Qu(1,`small`,66),XD(2,`
                    `))}function fe(o,s){if(o&1){let t=iz();XD(0,`
                      `),Pu(1,`small`,67),XD(2),rL(3,`translate`),Pu(4,`button`,68),tp(`click`,function(){Wk(t);let i=ND().$implicit,d=ND(4);return $k(d.resetToDefault(i))}),XD(5),rL(6,`translate`),Mv(),XD(7,`
                      `),Mv(),XD(8,`
                    `)}if(o&2){let t=ND().$implicit,n=ND(4);xC(2),Fv(`
                        `,sL(3,2,`settings.page.default`,Kz(7,Bt,n.display(t,t.setting.default_value))),` \xB7
                        `),xC(3),Fv(`
                          `,aL(6,5,`settings.page.reset`),`
                        `)}}function Ce(o,s){if(o&1&&(XD(0,`
                `),DD(1,te,4,1),Pu(2,`div`,44),XD(3,`
                  `),Pu(4,`div`,45),XD(5,`
                    `),Pu(6,`label`,46),XD(7),Mv(),XD(8,`
                    `),Pu(9,`div`,47),XD(10,`
                      `),DD(11,ee,4,1),DD(12,ne,3,0),DD(13,ie,3,0),DD(14,oe,5,3),DD(15,re,4,1),Mv(),XD(16,`
                  `),Mv(),XD(17,`
                  `),Pu(18,`div`,48),XD(19,`
                    `),DD(20,ae,6,2)(21,se,6,2)(22,ce,3,4)(23,de,3,3)(24,me,3,5)(25,ue,3,1),XD(26,`
                    `),DD(27,xe,3,0)(28,fe,9,9),Mv(),XD(29,`
                `),Mv(),XD(30,`
              `)),o&2){let t,n,i,d,m=s.$implicit,T=s.$index,Q=ND(2).$implicit,P=ND(2);xC(),ID((t=P.subGroup(Q,T))?1:-1,t),xC(),UD(`changed`,P.changed(m))(`item-wide`,m.setting.DataType===`path`||m.setting.DataType===`url`),xC(4),xv(`for`,`setting-`+m.setting.Name)(`title`,m.setting.Name),xC(),Lv(P.label(m)),xC(4),ID(P.search.trim()?11:-1),xC(),ID(P.mode===`all`&&m.setting.Advanced?12:-1),xC(),ID(m.setting.OneShot?13:-1),xC(),ID((n=P.level(m.setting))?14:-1,n),xC(),ID((i=P.range(m.setting))?15:-1,i),xC(5),ID((d=m.setting.DataType)===`bool`?20:d===`list`?21:d===`hex`?22:d===`path`?23:d===`url`?24:25),xC(7),ID(P.isValid(m)?P.differsFromDefault(m)?28:-1:27)}}function he(o,s){if(o&1&&(XD(0,`
                    `),Pu(1,`span`,71),XD(2),rL(3,`translate`),Mv(),XD(4,`
                  `)),o&2){let t=ND(3).$implicit;xC(2),Lv(sL(3,1,`settings.page.card.folded`,Kz(4,z,t.folded.length)))}}function be(o,s){if(o&1){let t=iz();XD(0,`
                `),Pu(1,`div`,69),XD(2,`
                  `),DD(3,he,5,6),Pu(4,`button`,70),tp(`click`,function(){Wk(t);let i=ND(2).$implicit,d=ND(2);return $k(d.toggle(i))}),XD(5),rL(6,`translate`),Mv(),XD(7,`
                `),Mv(),XD(8,`
              `)}if(o&2){let t=ND(2).$implicit;xC(),UD(`card-foot-only`,!t.rows.length),xC(2),ID(t.rows.length?-1:3),xC(2),Fv(`
                    `,sL(6,4,t.rows.length?`settings.page.card.more`:`settings.page.card.show`,Kz(7,z,t.folded.length)),`
                  `)}}function ve(o,s){if(o&1){let t=iz();XD(0,`
                `),Pu(1,`div`,69),XD(2,`
                  `),Pu(3,`button`,70),tp(`click`,function(){Wk(t);let i=ND(2).$implicit,d=ND(2);return $k(d.toggle(i))}),XD(4),rL(5,`translate`),Mv(),XD(6,`
                `),Mv(),XD(7,`
              `)}if(o&2){let t=ND(2).$implicit;xC(4),Fv(`
                    `,aL(5,1,t.danger?`settings.page.card.hide`:`settings.page.card.less`),`
                  `)}}function Se(o,s){if(o&1&&(XD(0,`
              `),TD(1,Ce,31,15,null,null,$t),DD(3,be,9,9)(4,ve,8,3)),o&2){let t=ND().$implicit,n=ND(2);xC(),AD(t.rows),xC(2),ID(t.folded.length?3:n.isOpen(t)&&!n.filtering&&(t.danger||n.mode===`essentials`)?4:-1)}}function we(o,s){if(o&1&&(XD(0,`
          `),Pu(1,`div`,39),XD(2,`
            `),DD(3,Jt,8,2),DD(4,Zt,12,9)(5,Se,5,1),Mv(),XD(6,`
        `)),o&2){let t=s.$implicit,n=ND(2);xC(),UD(`danger`,t.danger),xv(`id`,t.id),xC(2),ID(t.group||t.danger?3:-1),xC(),ID(n.isFolded(t)?4:5)}}function ye(o,s){if(o&1&&(XD(0,`
    `),Pu(1,`section`,31),XD(2,`
      `),Pu(3,`header`,32),XD(4,`
        `),Qu(5,`h2`,33),rL(6,`translate`),XD(7,`
        `),DD(8,Ut,4,3),DD(9,Xt,11,6),Mv(),XD(10,`

      `),Pu(11,`div`,34),XD(12,`
        `),TD(13,we,7,5,null,null,Mt),Mv(),XD(15,`
    `),Mv(),XD(16,`
  `)),o&2){let t=s.$implicit,n=ND();xC(),Yu(`aria-labelledby`,`block-`+t.theme),xC(4),xv(`id`,`block-`+t.theme)(`innerHTML`,aL(6,5,`setting.header.`+t.theme),HR),xC(3),ID(n.filtering?-1:8),xC(),ID(n.showIndex(t)?9:-1),xC(4),AD(t.cards)}}function Me(o,s){if(o&1&&(XD(0,`
          `),Pu(1,`div`,80),XD(2,`
            `),Pu(3,`span`),XD(4),Mv(),XD(5,`
            `),Pu(6,`span`,81),XD(7,`
              `),Pu(8,`span`,82),XD(9),Mv(),XD(10,`
              \u2192
              `),Pu(11,`b`),XD(12),Mv(),XD(13,`
            `),Mv(),XD(14,`
          `),Mv(),XD(15,`
        `)),o&2){let t=s.$implicit,n=ND(3);xC(4),Lv(n.label(t.row)),xC(5),Lv(n.display(t.row,t.from)),xC(3),Lv(n.display(t.row,t.to))}}function ke(o,s){if(o&1&&(XD(0,`
      `),Pu(1,`div`,79),XD(2,`
        `),TD(3,Me,16,3,null,null,kt),Mv(),XD(5,`
    `)),o&2){let t=ND(2);xC(3),AD(t.changes)}}function Fe(o,s){if(o&1&&(XD(0,`
          `),Pu(1,`span`,83),XD(2),rL(3,`translate`),Mv(),XD(4,`
        `)),o&2){let t=ND(2);xC(2),Lv(aL(3,1,`settings.page.review.impact.`+t.impact))}}function Te(o,s){if(o&1&&(XD(0,`
          `),Pu(1,`span`,84),XD(2),rL(3,`translate`),Mv(),XD(4,`
        `)),o&2){let t=ND(2);xC(2),Lv(sL(3,1,`settings.page.bar.restart`,Kz(4,z,t.restartChanges)))}}function Pe(o,s){if(o&1){let t=iz();XD(0,`
  `),Pu(1,`div`,72),rL(2,`translate`),XD(3,`
    `),DD(4,ke,6,0),Pu(5,`div`,73),XD(6,`
      `),Pu(7,`div`,74),XD(8,`
        `),Pu(9,`b`),XD(10),rL(11,`translate`),Mv(),XD(12,`
        `),DD(13,Fe,5,3)(14,Te,5,6),Mv(),XD(15,`
      `),Pu(16,`div`,75),XD(17,`
        `),Pu(18,`button`,76),tp(`click`,function(){Wk(t);let i=ND();return $k(i.reviewOpen=!i.reviewOpen)}),XD(19),rL(20,`translate`),Mv(),XD(21,`
        `),Pu(22,`button`,77),tp(`click`,function(){Wk(t);let i=ND();return $k(i.discard())}),XD(23),rL(24,`translate`),Mv(),XD(25,`
        `),Pu(26,`button`,78),tp(`click`,function(){Wk(t);let i=ND();return $k(i.save())}),XD(27),rL(28,`translate`),Mv(),XD(29,`
      `),Mv(),XD(30,`
    `),Mv(),XD(31,`
  `),Mv(),XD(32,`
`)}if(o&2){let t=ND();xC(),Yu(`aria-label`,aL(2,9,`settings.page.review.label`)),xC(3),ID(t.reviewOpen?4:-1),xC(6),Lv(sL(11,11,`settings.page.bar.changes`,Kz(21,z,t.changes.length))),xC(3),ID(t.impact>1?13:t.restartChanges?14:-1),xC(5),Yu(`aria-expanded`,t.reviewOpen),xC(),Fv(`
          `,aL(20,14,t.reviewOpen?`settings.page.bar.hide`:`settings.page.bar.review`),`
        `),xC(4),Fv(`
          `,aL(24,16,`settings.page.discard`),`
        `),xC(3),xv(`disabled`,!t.valid||t.saving),xC(),Fv(`
          `,sL(28,18,`settings.page.save`,Kz(23,z,t.changes.length)),`
        `)}}function Oe(o,s){if(o&1&&(XD(0,`
        `),Pu(1,`li`),XD(2),Pu(3,`span`,82),XD(4),Mv(),XD(5,` \u2192
          `),Pu(6,`b`),XD(7),Mv(),XD(8,`
        `),Mv(),XD(9,`
      `)),o&2){let t=s.$implicit,n=ND(2);xC(2),Fv(`
          `,n.label(t.row),`: `),xC(2),Lv(n.display(t.row,t.from)),xC(3),Lv(n.display(t.row,t.to))}}function Ne(o,s){if(o&1){let t=iz();XD(0,`
  `),Pu(1,`div`,85),XD(2,`
    `),Qu(3,`h4`,86),XD(4,`
    `),Pu(5,`button`,87),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`Cross click`))}),Mv(),XD(6,`
  `),Mv(),XD(7,`
  `),Pu(8,`div`,88),XD(9,`
    `),Qu(10,`p`,89),XD(11,`
    `),Pu(12,`ul`,90),XD(13,`
      `),TD(14,Oe,10,3,null,null,kt),Mv(),XD(16,`
  `),Mv(),XD(17,`
  `),Pu(18,`div`,91),XD(19,`
    `),Pu(20,`button`,92),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`cancel`))}),Mv(),XD(21,`
    `),Pu(22,`button`,93),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.close(!0))}),Mv(),XD(23,`
  `),Mv(),XD(24,`
`)}if(o&2){let t=ND();xC(14),AD(t.dangerChanges)}}function Ee(o,s){if(o&1){let t=iz();XD(0,`
  `),Pu(1,`div`,85),XD(2,`
    `),Qu(3,`h4`,94),XD(4,`
    `),Pu(5,`button`,87),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`Cross click`))}),Mv(),XD(6,`
  `),Mv(),XD(7,`
  `),Qu(8,`div`,95),XD(9,`
  `),Pu(10,`div`,91),XD(11,`
    `),Pu(12,`button`,96),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`cancel`))}),Mv(),XD(13,`
  `),Mv(),XD(14,`
`)}}function Ve(o,s){if(o&1){let t=iz();XD(0,`
  `),Pu(1,`div`,85),XD(2,`
    `),Qu(3,`h4`,97),XD(4,`
    `),Pu(5,`button`,87),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`Cross click`))}),Mv(),XD(6,`
  `),Mv(),XD(7,`
  `),Qu(8,`div`,98),XD(9,`
  `),Pu(10,`div`,91),XD(11,`
    `),Pu(12,`button`,99),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`cancel`))}),Mv(),XD(13,`
  `),Mv(),XD(14,`
`)}}function Ie(o,s){if(o&1){let t=iz();XD(0,`
  `),Pu(1,`div`,85),XD(2,`
    `),Qu(3,`h4`,100),XD(4,`
    `),Pu(5,`button`,87),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`Cross click`))}),Mv(),XD(6,`
  `),Mv(),XD(7,`
  `),Qu(8,`div`,101),XD(9,`
  `),Pu(10,`div`,91),XD(11,`
    `),Pu(12,`button`,102),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`cancel`))}),Mv(),XD(13,`
  `),Mv(),XD(14,`
`)}}var St=[`Internet`,`Domoticz`,`Features`,`DevicePing`,`GroupState`,`Membership`,`Remotes`,`Backup`,`Topology`,`Radio`,`GreenPower`,`ManufacturerQuirks`,`Diagnostics`,`FirmwareUpdates`,`Repositories`,`PairingPace`,`ManufacturerModes`,`WebInterface`,`MotionSelectors`,`WidgetsLogging`,`Health`,`ReportingBinding`,`OneTimeResets`,`Coordinator`,`GroupTransitions`,`Storage`,`Folders`,`HTTPS`,`Experimental`];var Be=4;var wt=`z4d.settings.mode`;var De=[{path:``,component:(()=>{class o{apiService;headerService;modalService;toastr;translate;contentRestart;contentReset;contentErase;contentDanger;themes=[];rows=[];theme=null;search=``;mode=`essentials`;onlyChanged=!1;onlyRestart=!1;values={};saving=!1;reviewOpen=!1;loaded=!1;restartNeeded=null;opened=/* @__PURE__ */ new Set;initial={};constructor(t,n,i,d,m){this.apiService=t,this.headerService=n,this.modalService=i,this.toastr=d,this.translate=m}ngOnInit(){try{let t=localStorage.getItem(wt);(t===`all`||t===`essentials`)&&(this.mode=t)}catch(t){}this.load(),this.readRestartNeeded()}get filtering(){return!!this.search.trim()||this.onlyChanged||this.onlyRestart}get visibleThemes(){return this.themes.filter(t=>this.rows.some(n=>n.theme===t._Theme&&this.isShown(n)))}get blocks(){if(!this.filtering)return this.theme?[{theme:this.theme,cards:this.cards(this.theme,this.rowsOf(this.theme),!1)}]:[];let t=this.search.trim().toLowerCase(),n=this.rows.filter(i=>this.isShown(i)&&(!this.onlyChanged||this.differsFromDefault(i)||this.changed(i))&&(!this.onlyRestart||this.level(i.setting)>0)&&(!t||i.setting.Name.toLowerCase().includes(t)||this.label(i).toLowerCase().includes(t)));return this.themes.map(i=>({theme:i._Theme,rows:n.filter(d=>d.theme===i._Theme)})).filter(i=>i.rows.length).map(i=>({theme:i.theme,cards:this.cards(i.theme,i.rows,!0)}))}get matchCount(){return this.blocks.reduce((t,n)=>t+n.cards.reduce((i,d)=>i+d.rows.length,0),0)}get changedFromDefault(){return this.rows.filter(t=>this.isShown(t)&&this.differsFromDefault(t)).length}get shownCount(){return this.rows.filter(t=>this.isShown(t)).length}get restartCount(){return this.rows.filter(t=>this.isShown(t)&&this.level(t.setting)>0).length}get changes(){return this.rows.filter(t=>this.changed(t)).map(t=>({row:t,from:this.initial[t.setting.Name],to:this.values[t.setting.Name]}))}get restartChanges(){return this.changes.filter(t=>this.level(t.row.setting)>0).length}get impact(){return Math.max(0,...this.changes.map(t=>this.level(t.row.setting)))}get dangerChanges(){return this.changes.filter(t=>t.row.setting.Danger)}get valid(){return this.changes.every(t=>this.isValid(t.row))}setMode(t){this.mode=t;try{localStorage.setItem(wt,t)}catch(n){}}selectTheme(t){this.theme=t,this.search=``,this.onlyChanged=!1,this.onlyRestart=!1}clearFilters(){this.search=``,this.onlyChanged=!1,this.onlyRestart=!1}changedIn(t){return this.rows.filter(n=>n.theme===t&&this.changed(n)).length}showIndex(t){return!this.filtering&&t.cards.length>=Be}goTo(t){document.getElementById(t.id)?.scrollIntoView({behavior:`smooth`,block:`start`})}toggle(t){this.opened.has(t.id)?this.opened.delete(t.id):this.opened.add(t.id)}isOpen(t){return this.opened.has(t.id)}isFolded(t){return t.danger&&!this.filtering&&!this.isOpen(t)&&!t.rows.some(n=>this.changed(n))}groupLabel(t){if(t.danger)return this.translate.instant(`settings.page.danger.title`);let n=`settings.group.`+t.group,i=this.translate.instant(n);return i===n?t.group??``:i}subGroup(t,n){if(!t.danger)return null;let i=new Set(t.rows.map(Q=>Q.setting.Group??``)),d=t.rows[n].setting.Group;if(i.size<2||!d||n>0&&t.rows[n-1].setting.Group===d)return null;let m=`settings.group.`+d,T=this.translate.instant(m);return T===m?d:T}unit(t){if(!t.Unit)return``;let n=`settings.unit.`+t.Unit,i=this.translate.instant(n);return i===n?t.Unit:i}numeric(t){return t.DataType===`int`||t.DataType===`float`}step(t){return t.Step??(t.DataType===`float`?`any`:1)}range(t){let n=this.unit(t);return t.Min!==void 0&&t.Max!==void 0?this.translate.instant(`settings.page.range`,{min:t.Min,max:t.Max,unit:n}):``}changed(t){return String(this.values[t.setting.Name])!==String(this.initial[t.setting.Name])}differsFromDefault(t){return t.setting.DataType!==`path`&&String(this.values[t.setting.Name])!==String(this.normalize(t.setting,t.setting.default_value))}resetToDefault(t){this.values[t.setting.Name]=this.normalize(t.setting,t.setting.default_value)}allToDefaults(){this.rows.filter(t=>t.setting.DataType!==`path`).forEach(t=>this.resetToDefault(t))}discard(){this.values=w({},this.initial),this.reviewOpen=!1}isValid(t){let n=this.values[t.setting.Name],i=t.setting;switch(i.DataType){case`int`:case`float`:{if(n==null||n===``||isNaN(Number(n)))return!1;let d=Number(n);return(i.DataType===`float`||Number.isInteger(d))&&(i.Min===void 0||d>=i.Min)&&(i.Max===void 0||d<=i.Max)}case`hex`:return/^[0-9A-Fa-f]+$/.test(String(n??``));case`url`:return/^https?:\/\/\S+$/.test(String(n??``));case`list`:return n!=null;default:return!0}}level(t){let n=t.restart_need;return n===!0?1:Number(n)||0}label(t){return this.translate.instant(t.setting.Name)}display(t,n){if(t.setting.DataType===`bool`)return this.translate.instant(n?`settings.page.on`:`settings.page.off`);if(t.setting.DataType===`list`)return t.options.find(d=>String(d.value)===String(n))?.label??String(n);if(n===``||n===null||n===void 0)return`—`;let i=this.unit(t.setting);return i?`${n} ${i}`:String(n)}save(){if(this.dangerChanges.length){this.modalService.open(this.contentDanger,{ariaLabelledBy:`modal-danger-title`}).result.then(t=>{t&&this.send()},()=>{});return}this.send()}send(){let t={};this.changes.forEach(n=>{let i=n.to;t[n.row.setting.Name]={current:typeof i==`boolean`?i?1:0:i}}),this.saving=!0,this.apiService.putSettings(t).subscribe({next:()=>{this.saving=!1,this.reviewOpen=!1,this.toastr.success(this.translate.instant(`api.global.succes.saved.notify`)),this.load(),this.readRestartNeeded(n=>this.askRestart(n))},error:()=>this.saving=!1})}readRestartNeeded(t){this.apiService.getRestartNeeded().subscribe(n=>{let i=n?.RestartNeeded??0;this.restartNeeded=i,t?.(i)})}askRestart(t){t===1?(this.headerService.setRestart(!0),this.modalService.open(this.contentRestart,{ariaLabelledBy:`modal-basic-title`})):t===2?this.modalService.open(this.contentReset,{ariaLabelledBy:`modal-basic-title`}):t===3&&this.modalService.open(this.contentErase,{ariaLabelledBy:`modal-basic-title`})}load(){this.apiService.getSettings().subscribe(t=>{this.themes=[...t??[]].sort((n,i)=>n._Order-i._Order),this.rows=[],this.initial={},this.themes.forEach(n=>n.ListOfSettings.forEach(i=>{this.rows.push({setting:i,theme:n._Theme,options:this.options(i)});let d=i.current_value!==``?i.current_value:i.default_value;this.initial[i.Name]=this.normalize(i,d)})),this.values=w({},this.initial),this.loaded=!0,(!this.theme||!this.visibleThemes.some(n=>n._Theme===this.theme))&&(this.theme=this.visibleThemes[0]?._Theme??null)})}rowsOf(t){return this.rows.filter(n=>n.theme===t&&this.isShown(n))}isShown(t){let n=t.setting.DependsOn;return!n||this.changed(t)||!(n in this.values)?!0:!!this.values[n]}cards(t,n,i){let d=/* @__PURE__ */ new Map,m=[];n.forEach(y=>{if(y.setting.Danger){m.push(y);return}let k=y.setting.Group??``;d.set(k,[...d.get(k)??[],y])});let T=y=>{let k=St.indexOf(y);return k<0?St.length:k},P=[...d.keys()].sort((y,k)=>T(y)-T(k)||y.localeCompare(k)).map(y=>{let k=`card-${t}-${y||`all`}`,L=this.sort(d.get(y)??[]),Z=i||this.mode===`all`||this.opened.has(k)?L:L.filter(q=>!q.setting.Advanced||this.changed(q));return{id:k,group:y||null,danger:!1,rows:Z,folded:L.filter(q=>!Z.includes(q))}});if(m.length){let y=[...m].sort((k,L)=>T(k.setting.Group??``)-T(L.setting.Group??``)||k.setting.Name.localeCompare(L.setting.Name));P.push({id:`card-${t}-danger`,group:null,danger:!0,rows:y,folded:[]})}return P}sort(t){return[...t].sort((n,i)=>Number(n.setting.Advanced)-Number(i.setting.Advanced))}options(t){return t.DataType===`list`?(t.list??[]).map(n=>({label:Object.keys(n)[0],value:Object.values(n)[0]})):[]}normalize(t,n){switch(t.DataType){case`bool`:return n===!0||n===1||n===`1`||n===`true`;case`int`:case`float`:return n===``||n===null||n===void 0?n:Number(n);case`list`:{let i=this.options(t).find(d=>String(d.value)===String(n));return i?i.value:n}default:return n==null?``:String(n)}}static ɵfac=function(n){return new(n||o)(He(ete),He(R),He(K0),He(sx),He(no))};static ɵcmp=$u({type:o,selectors:[[`app-settings`]],viewQuery:function(n,i){if(n&1&&OD(Pt,5)(Ot,5)(Nt,5)(Et,5),n&2){let d;Ov(d=_v())&&(i.contentRestart=d.first),Ov(d=_v())&&(i.contentReset=d.first),Ov(d=_v())&&(i.contentErase=d.first),Ov(d=_v())&&(i.contentDanger=d.first)}},standalone:!1,decls:122,vars:73,consts:[[`contentDanger`,``],[`contentRestart`,``],[`contentReset`,``],[`contentErase`,``],[1,`settings-page`],[`role`,`group`,1,`figures`],[`type`,`button`,1,`figure`,3,`click`],[1,`figure-label`],[1,`dot`,`dot-secondary`],[1,`figure-value`],[1,`figure-detail`],[1,`dot`],[`translate`,`settings.fig.changed`,1,`figure-detail`],[`translate`,`settings.fig.restart`,1,`figure-detail`],[`routerLink`,`/admin`,1,`figure`,3,`queryParams`],[1,`page-tabs`],[1,`settings-head`],[`type`,`search`,1,`form-control`,`search`,3,`ngModelChange`,`ngModel`,`placeholder`],[`role`,`group`,1,`btn-group`,`mode`],[`type`,`radio`,`name`,`settings-mode`,`id`,`settings-mode-essentials`,1,`btn-check`,3,`change`,`checked`],[`for`,`settings-mode-essentials`,`translate`,`settings.page.mode.essentials`,1,`btn`,`btn-outline-primary`],[`type`,`radio`,`name`,`settings-mode`,`id`,`settings-mode-all`,1,`btn-check`,3,`change`,`checked`],[`for`,`settings-mode-all`,`translate`,`settings.page.mode.all`,1,`btn`,`btn-outline-primary`],[1,`head-links`],[`target`,`_blank`,`rel`,`noopener`,`href`,`https://zigbeefordomoticz.github.io/wiki/en-eng/WebUI_Settings`],[`type`,`button`,1,`btn`,`btn-link`,`p-0`,`align-baseline`,3,`click`,`title`],[`type`,`button`,1,`page-tab`,3,`click`],[3,`innerHTML`],[1,`count`],[1,`results-head`],[`type`,`button`,1,`btn`,`btn-link`,`btn-sm`,`p-0`,3,`click`],[1,`block`],[1,`block-head`],[3,`id`,`innerHTML`],[1,`cards`],[1,`hint`,3,`innerHTML`],[1,`index`],[1,`index-label`],[`type`,`button`,1,`index-link`,3,`click`],[1,`setting-card`,3,`id`],[1,`card-head`],[`translate`,`settings.page.danger.hint`,1,`hint`],[1,`card-folded`],[`type`,`button`,1,`btn`,`btn-outline-danger`,`btn-sm`,3,`click`],[1,`item`],[1,`item-text`],[1,`item-label`,3,`for`,`title`],[1,`item-meta`],[1,`item-control`],[1,`sub-group`],[1,`name`],[`translate`,`settings.page.badge.advanced`,1,`tag`],[`translate`,`settings.page.badge.oneshot`,1,`tag`,`tag-once`],[1,`tag`,`tag-restart`],[1,`range`],[1,`form-check`,`form-switch`,`m-0`],[`type`,`checkbox`,`role`,`switch`,1,`form-check-input`,3,`ngModelChange`,`id`,`ngModel`],[1,`form-select`,3,`ngModelChange`,`id`,`ngModel`],[3,`ngValue`],[`type`,`text`,`spellcheck`,`false`,1,`form-control`,`narrow`,`font-monospace`,3,`ngModelChange`,`id`,`ngModel`],[`type`,`text`,`spellcheck`,`false`,1,`form-control`,`wide`,`font-monospace`,3,`ngModelChange`,`id`,`title`,`ngModel`],[`type`,`url`,`spellcheck`,`false`,1,`form-control`,`wide`,`font-monospace`,3,`ngModelChange`,`id`,`title`,`ngModel`],[1,`input-group`,`number`],[`type`,`number`,`inputmode`,`decimal`,1,`form-control`,3,`ngModelChange`,`id`,`ngModel`],[1,`input-group-text`],[`type`,`text`,1,`form-control`,`wide`,3,`ngModelChange`,`id`,`ngModel`],[`translate`,`settings.page.invalid`,1,`text-danger`],[1,`default`],[`type`,`button`,1,`btn`,`btn-link`,`btn-sm`,`p-0`,`align-baseline`,3,`click`],[1,`card-foot`],[`type`,`button`,1,`btn`,`btn-link`,`p-0`,3,`click`],[1,`hint`,`m-0`],[`role`,`region`,1,`save-bar`],[1,`save-bar-main`],[1,`summary`],[1,`bar-actions`],[`type`,`button`,1,`btn`,`btn-link`,3,`click`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`,`disabled`],[1,`review-list`],[1,`review-item`],[1,`review-values`],[1,`old`],[1,`impact`,`impact-high`],[1,`impact`],[1,`modal-header`],[`id`,`modal-danger-title`,`translate`,`settings.page.danger.confirm.title`,1,`modal-title`],[`type`,`button`,`aria-label`,`Close`,1,`btn-close`,3,`click`],[1,`modal-body`],[`translate`,`settings.page.danger.confirm.subject`],[1,`mb-0`],[1,`modal-footer`],[`type`,`button`,`translate`,`settings.page.danger.confirm.cancel`,1,`btn`,`btn-outline-dark`,3,`click`],[`type`,`button`,`translate`,`settings.page.danger.confirm.save`,1,`btn`,`btn-danger`,3,`click`],[`id`,`modal-basic-title`,`translate`,`setting.reloadplugin.alert.title`,1,`modal-title`],[`translate`,`setting.reloadplugin.alert.subject`,1,`modal-body`],[`type`,`button`,`translate`,`setting.reloadplugin.alert.cancel`,1,`btn`,`btn-outline-dark`,3,`click`],[`id`,`modal-basic-title`,`translate`,`setting.resetplugin.alert.title`,1,`modal-title`],[`translate`,`setting.resetplugin.alert.subject`,1,`modal-body`],[`type`,`button`,`translate`,`setting.resetplugin.alert.cancel`,1,`btn`,`btn-outline-dark`,3,`click`],[`id`,`modal-basic-title`,`translate`,`setting.eraseplugin.alert.title`,1,`modal-title`],[`translate`,`setting.eraseplugin.alert.subject`,1,`modal-body`],[`type`,`button`,`translate`,`setting.eraseplugin.alert.cancel`,1,`btn`,`btn-outline-dark`,3,`click`]],template:function(n,i){if(n&1){let d=iz();Pu(0,`div`,4),XD(1,`
  `),Pu(2,`div`,5),rL(3,`translate`),XD(4,`
    `),Pu(5,`button`,6),tp(`click`,function(){return i.clearFilters()}),XD(6,`
      `),Pu(7,`span`,7),Qu(8,`span`,8),XD(9),rL(10,`translate`),Mv(),XD(11,`
      `),Pu(12,`span`,9),XD(13),Mv(),XD(14,`
      `),Pu(15,`span`,10),XD(16,`
        `),DD(17,Lt,2,6),Mv(),XD(18,`
    `),Mv(),XD(19,`
    `),Pu(20,`button`,6),tp(`click`,function(){return i.onlyChanged=!i.onlyChanged}),XD(21,`
      `),Pu(22,`span`,7),XD(23,`
        `),Qu(24,`span`,11),XD(25),rL(26,`translate`),Mv(),XD(27,`
      `),Pu(28,`span`,9),XD(29),Mv(),XD(30,`
      `),Qu(31,`span`,12),XD(32,`
    `),Mv(),XD(33,`
    `),Pu(34,`button`,6),tp(`click`,function(){return i.onlyRestart=!i.onlyRestart}),XD(35,`
      `),Pu(36,`span`,7),XD(37,`
        `),Qu(38,`span`,8),XD(39),rL(40,`translate`),Mv(),XD(41,`
      `),Pu(42,`span`,9),XD(43),Mv(),XD(44,`
      `),Qu(45,`span`,13),XD(46,`
    `),Mv(),XD(47,`
    `),Pu(48,`a`,14),XD(49,`
      `),Pu(50,`div`,7),XD(51,`
        `),Qu(52,`span`,11),XD(53),rL(54,`translate`),Mv(),XD(55,`
      `),Pu(56,`div`,9),XD(57,`
        `),DD(58,Wt,1,0)(59,jt,2,3),Mv(),XD(60,`
      `),Pu(61,`div`,10),XD(62),rL(63,`translate`),rL(64,`translate`),Mv(),XD(65,`
    `),Mv(),XD(66,`
  `),Mv(),XD(67,`

  `),Pu(68,`nav`,15),rL(69,`translate`),XD(70,`
    `),TD(71,At,8,7,null,null,Dt),Mv(),XD(73,`

  `),Pu(74,`div`,16),XD(75,`
    `),Pu(76,`input`,17),rL(77,`translate`),rL(78,`translate`),MO(),rI(`ngModelChange`,function(T){return Wk(d),jz(i.search,T)||(i.search=T),$k(T)}),Mv(),XD(79,`

    `),Pu(80,`div`,18),rL(81,`translate`),XD(82,`
      `),Pu(83,`input`,19),tp(`change`,function(){return i.setMode(`essentials`)}),Mv(),XD(84,`
      `),Qu(85,`label`,20),XD(86,`
      `),Pu(87,`input`,21),tp(`change`,function(){return i.setMode(`all`)}),Mv(),XD(88,`
      `),Qu(89,`label`,22),XD(90,`
    `),Mv(),XD(91,`

    `),Pu(92,`div`,23),XD(93,`
      `),Pu(94,`a`,24),XD(95),rL(96,`translate`),Mv(),XD(97,`
      `),Pu(98,`button`,25),rL(99,`translate`),tp(`click`,function(){return i.allToDefaults()}),XD(100),rL(101,`translate`),Mv(),XD(102,`
    `),Mv(),XD(103,`
  `),Mv(),XD(104,`

  `),DD(105,qt,13,4),TD(106,ye,17,7,null,null,Rt),Mv(),XD(108,`

`),DD(109,Pe,33,25),SD(110,Ne,25,0,`ng-template`,null,0,lL),XD(112,`

`),SD(113,Ee,15,0,`ng-template`,null,1,lL),XD(115,`

`),SD(116,Ve,15,0,`ng-template`,null,2,lL),XD(118,`

`),SD(119,Ie,15,0,`ng-template`,null,3,lL),XD(121,`
`)}n&2&&(UD(`with-bar`,i.changes.length),xC(2),Yu(`aria-label`,aL(3,44,`settings.page.filter.label`)),xC(3),Yu(`aria-pressed`,!i.filtering),xC(4),Lv(aL(10,46,`settings`)),xC(4),Lv(i.loaded?i.shownCount:`—`),xC(4),ID(i.loaded?17:-1),xC(3),UD(`figure-active`,i.onlyChanged),Yu(`aria-pressed`,i.onlyChanged),xC(4),UD(`dot-info`,i.changedFromDefault)(`dot-secondary`,!i.changedFromDefault),xC(),Fv(`
        `,aL(26,48,`settings.page.filter.changed`),`
      `),xC(4),Lv(i.loaded?i.changedFromDefault:`—`),xC(5),UD(`figure-active`,i.onlyRestart),Yu(`aria-pressed`,i.onlyRestart),xC(5),Fv(``,aL(40,50,`settings.page.filter.restart`),`
      `),xC(4),Lv(i.loaded?i.restartCount:`—`),xC(5),UD(`figure-warning`,(i.restartNeeded??0)>0),xv(`queryParams`,Zz(72,Vt)),xC(4),UD(`dot-warning`,(i.restartNeeded??0)>0)(`dot-secondary`,!((i.restartNeeded??0)>0)),xC(),Fv(`
        `,aL(54,52,`settings.fig.pending`),`
      `),xC(5),ID(i.restartNeeded===null?58:59),xC(4),QD(``,aL(63,54,`admin`),` › `,aL(64,56,`admin.plugin`),` →`),xC(6),Yu(`aria-label`,aL(69,58,`settings.page.themes`)),xC(3),AD(i.visibleThemes),xC(5),iI(`ngModel`,i.search),xv(`placeholder`,aL(77,60,`settings.page.search`)),Yu(`aria-label`,aL(78,62,`settings.page.search`)),RO(),xC(4),Yu(`aria-label`,aL(81,64,`settings.page.mode.label`)),xC(3),xv(`checked`,i.mode===`essentials`),xC(4),xv(`checked`,i.mode===`all`),xC(8),Lv(aL(96,66,`settings.page.wiki`)),xC(3),xv(`title`,aL(99,68,`settings.page.defaults.hint`)),xC(2),Fv(`
        `,aL(101,70,`settings.page.defaults`),`
      `),xC(5),ID(i.filtering?105:-1),xC(),AD(i.blocks),xC(3),ID(i.changes.length?109:-1))},dependencies:[wh,Wp,qp,yp,If,Lg,Hr,Zo,bo,$J,ZJ],styles:[`.figures[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem;margin:1rem 0}.figure[_ngcontent-%COMP%]{flex:1 1 9.5rem;min-width:0;padding:.75rem 1rem;color:var(--%NS%bs-body-color);text-decoration:none;background-color:var(--%NS%bs-body-bg);border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}button.figure[_ngcontent-%COMP%]{display:flex;flex-direction:column;text-align:start}a.figure[_ngcontent-%COMP%]:hover, button.figure[_ngcontent-%COMP%]:hover, .figure-active[_ngcontent-%COMP%]{border-color:var(--%NS%bs-primary)}.figure-active[_ngcontent-%COMP%]{box-shadow:inset 0 0 0 1px var(--%NS%bs-primary)}.figure-warning[_ngcontent-%COMP%]{background-color:var(--%NS%bs-warning-bg-subtle);border-color:var(--%NS%bs-warning-border-subtle)}.figure-label[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:center;font-size:.75rem;font-weight:600;color:var(--%NS%bs-secondary-color);text-transform:uppercase;letter-spacing:.04em}.figure-value[_ngcontent-%COMP%]{margin-top:.25rem;font-size:1.375rem;font-weight:600;line-height:1.2;font-variant-numeric:tabular-nums}.figure-detail[_ngcontent-%COMP%]{min-height:1.2rem;font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.page-tabs[_ngcontent-%COMP%]{display:flex;gap:.25rem;overflow-x:auto;margin-bottom:1.25rem;border-bottom:1px solid var(--%NS%bs-border-color)}.page-tab[_ngcontent-%COMP%]{margin-bottom:-1px;padding:.625rem .875rem;color:var(--%NS%bs-secondary-color);white-space:nowrap;border-bottom:2px solid transparent}.page-tab[_ngcontent-%COMP%]:hover{color:var(--%NS%bs-body-color)}.page-tab.active[_ngcontent-%COMP%]{font-weight:600;color:var(--%NS%bs-body-color);border-bottom-color:var(--%NS%bs-primary)}button.page-tab[_ngcontent-%COMP%]{background:none;border-width:0 0 2px}`,`[_nghost-%COMP%]{display:block}.settings-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem 1rem;align-items:center;margin:0 0 .75rem;font-size:.875rem}.search[_ngcontent-%COMP%]{flex:1 1 16rem;max-width:26rem}.mode[_ngcontent-%COMP%]   .btn[_ngcontent-%COMP%]{font-size:.875rem}.count[_ngcontent-%COMP%]{flex:none;padding:0 .4375rem;font-size:.6875rem;font-weight:600;color:#fff;background-color:var(--%NS%bs-primary);border-radius:999px}.head-links[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.25rem 1rem;align-items:baseline;margin-left:auto}.head-links[_ngcontent-%COMP%]   .btn-link[_ngcontent-%COMP%]{font-size:.875rem}@media(width>=992px){.page-tabs[_ngcontent-%COMP%]{flex-wrap:wrap}}.page-tab[_ngcontent-%COMP%]   .count[_ngcontent-%COMP%]{margin-left:.375rem}.results-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 1rem;align-items:baseline;margin-bottom:.75rem}.results-head[_ngcontent-%COMP%]   h2[_ngcontent-%COMP%]{margin:0;font-size:1.125rem;font-weight:600}.block[_ngcontent-%COMP%]{margin-bottom:1.5rem}@media(width>=1200px){.cards[_ngcontent-%COMP%]{column-gap:1rem;column-count:2}.cards[_ngcontent-%COMP%]   .setting-card[_ngcontent-%COMP%]{display:inline-block;width:100%;break-inside:avoid}}.block-head[_ngcontent-%COMP%]{margin-bottom:.75rem}.block-head[_ngcontent-%COMP%]   h2[_ngcontent-%COMP%]{margin:0;font-size:1.25rem;font-weight:600}.hint[_ngcontent-%COMP%]{margin:.25rem 0 0;font-size:.875rem;color:var(--%NS%bs-secondary-color)}.index[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.25rem .75rem;align-items:baseline;margin-top:.625rem;font-size:.8125rem}.index-label[_ngcontent-%COMP%]{color:var(--%NS%bs-secondary-color)}.index-link[_ngcontent-%COMP%]{padding:0;color:var(--%NS%bs-link-color);background:none;border:0}.index-link[_ngcontent-%COMP%]:hover{text-decoration:underline}.index-link.index-danger[_ngcontent-%COMP%]{color:var(--%NS%bs-danger-text-emphasis)}.setting-card[_ngcontent-%COMP%]{margin-bottom:.875rem;scroll-margin-top:4.5rem;background-color:var(--%NS%bs-body-bg);border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}.setting-card.danger[_ngcontent-%COMP%]{border-color:var(--%NS%bs-danger-border-subtle);border-left:4px solid var(--%NS%bs-danger)}.card-head[_ngcontent-%COMP%]{padding:.875rem 1rem .375rem}.card-head[_ngcontent-%COMP%]   h3[_ngcontent-%COMP%]{margin:0;font-size:1rem;font-weight:600}.card-folded[_ngcontent-%COMP%], .card-foot[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 1rem;align-items:center;justify-content:space-between;padding:.625rem 1rem .75rem;font-size:.875rem}.card-foot[_ngcontent-%COMP%]{border-top:1px solid var(--%NS%bs-border-color-translucent)}.card-foot.card-foot-only[_ngcontent-%COMP%]{border-top:0}.card-foot[_ngcontent-%COMP%]   .btn-link[_ngcontent-%COMP%]{font-size:.875rem}.card-folded[_ngcontent-%COMP%]{color:var(--%NS%bs-danger-text-emphasis)}.sub-group[_ngcontent-%COMP%]{padding:.75rem 1rem .25rem;font-size:.75rem;font-weight:600;color:var(--%NS%bs-secondary-color);text-transform:uppercase;letter-spacing:.03em;border-top:1px solid var(--%NS%bs-border-color-translucent)}.item[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 1.25rem;align-items:center;justify-content:space-between;padding:.75rem 1rem;border-top:1px solid var(--%NS%bs-border-color-translucent)}.item.changed[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle)}.card-head[_ngcontent-%COMP%] + .item[_ngcontent-%COMP%], .sub-group[_ngcontent-%COMP%] + .item[_ngcontent-%COMP%]{border-top:0}.item-text[_ngcontent-%COMP%]{flex:1 1 12rem;min-width:0}.item-label[_ngcontent-%COMP%]{font-size:.9375rem;line-height:1.4}.item-meta[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.25rem .5rem;align-items:center;margin-top:.25rem}.item-meta[_ngcontent-%COMP%]:empty{display:none}.name[_ngcontent-%COMP%]{font-family:var(--%NS%bs-font-monospace);font-size:.75rem;color:var(--%NS%bs-secondary-color)}.range[_ngcontent-%COMP%]{font-size:.75rem;color:var(--%NS%bs-secondary-color)}.tag[_ngcontent-%COMP%]{padding:0 .5rem;font-size:.6875rem;font-weight:600;color:var(--%NS%bs-secondary-color);background-color:var(--%NS%bs-secondary-bg);border-radius:999px}.tag-restart[_ngcontent-%COMP%]{color:var(--%NS%bs-warning-text-emphasis);background-color:var(--%NS%bs-warning-bg-subtle)}.tag-once[_ngcontent-%COMP%]{color:var(--%NS%bs-info-text-emphasis);background-color:var(--%NS%bs-info-bg-subtle)}.item-control[_ngcontent-%COMP%]{display:flex;flex:0 1 auto;flex-direction:column;gap:.25rem;align-items:flex-end;min-width:0;max-width:100%;margin-left:auto}.item-control[_ngcontent-%COMP%]   .form-switch[_ngcontent-%COMP%]{min-height:1.75rem;padding-left:0}.item-control[_ngcontent-%COMP%]   .form-switch[_ngcontent-%COMP%]   .form-check-input[_ngcontent-%COMP%]{width:2.75rem;height:1.5rem;margin:0;cursor:pointer}.item-control[_ngcontent-%COMP%]   .form-select[_ngcontent-%COMP%]{width:16rem;max-width:100%}.item-control[_ngcontent-%COMP%]   .wide[_ngcontent-%COMP%]{width:100%}.number[_ngcontent-%COMP%]{flex-wrap:nowrap;width:auto}.number[_ngcontent-%COMP%]   .form-control[_ngcontent-%COMP%]{width:7.5rem;flex:none;text-align:right}.narrow[_ngcontent-%COMP%]{width:8rem}.default[_ngcontent-%COMP%]{font-size:.75rem;color:var(--%NS%bs-secondary-color);text-align:right}.item-wide[_ngcontent-%COMP%]   .item-text[_ngcontent-%COMP%], .item-wide[_ngcontent-%COMP%]   .item-control[_ngcontent-%COMP%]{flex-basis:100%}.item-wide[_ngcontent-%COMP%]   .item-control[_ngcontent-%COMP%]{align-items:stretch}.item-wide[_ngcontent-%COMP%]   .wide[_ngcontent-%COMP%]{font-size:.875rem}.item-wide[_ngcontent-%COMP%]   .default[_ngcontent-%COMP%]{overflow-wrap:anywhere}.settings-page.with-bar[_ngcontent-%COMP%]{padding-bottom:1rem}.save-bar[_ngcontent-%COMP%]{position:sticky;bottom:var(--%NS%z4d-status-bar-height, 0);z-index:10;margin:0 -1rem;background-color:var(--%NS%bs-body-bg);border-top:1px solid var(--%NS%bs-border-color);box-shadow:0 -.25rem .75rem #00000014}.save-bar-main[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem .75rem;align-items:center;padding:.75rem 1rem}.summary[_ngcontent-%COMP%]{display:flex;flex:1 1 14rem;max-width:100%;flex-direction:column;min-width:0;font-size:.875rem}.bar-actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;justify-content:flex-end;margin-left:auto}.impact[_ngcontent-%COMP%]{font-size:.8125rem;color:var(--%NS%bs-warning-text-emphasis)}.impact.impact-high[_ngcontent-%COMP%]{color:var(--%NS%bs-danger-text-emphasis)}.review-list[_ngcontent-%COMP%]{max-height:40vh;overflow-y:auto;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.review-item[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.25rem 1rem;justify-content:space-between;padding:.5rem 1rem;font-size:.8125rem;overflow-wrap:anywhere}.review-item[_ngcontent-%COMP%] + .review-item[_ngcontent-%COMP%]{border-top:1px solid var(--%NS%bs-border-color-translucent)}.old[_ngcontent-%COMP%]{color:var(--%NS%bs-secondary-color);text-decoration:line-through}`],changeDetection:1})}return o})(),data:{title:`settings`}}];var Tt=(()=>{class o{static ɵfac=function(n){return new(n||o)};static ɵmod=hi({type:o});static ɵinj=Gn({imports:[fy.forChild(De),fy]})}return o})();var on=(()=>{class o{static ɵfac=function(n){return new(n||o)};static ɵmod=hi({type:o});static ɵinj=Gn({imports:[Tt,hR]})}return o})();export{on as SettingsModule};