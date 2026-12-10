import{An as RD,Br as qJ,C as K0,Cn as Ov,Dr as kD,Dt as $z,Et as $u,Fn as TD,Gn as Wk,Hn as VJ,Ir as nz,Kt as Fv,Lt as CD,Mt as BR,N as Wp,Nr as nI,Qn as YD,Qt as Gn,Rr as oL,S as If,Sr as iL,T as Lg,Tn as Pu,Tt as $k,Vt as DD,X as qp,Y as qo,Zr as tp,an as ID,cn as KD,cr as aL,di as w,en as HD,et as wR,fn as Kz,ft as R,gr as fy,hn as Lv,ii as xv,ir as Zz,it as yp,kn as Qu,lr as ax,mr as eo,ni as xC,qr as sL,qt as Fz,ri as xO,rr as Yu,rt as yo,sr as _v,ti as wh,tn as He,tr as Yee,vn as Mv,vr as hi,wn as PO,xr as iI,y as Hr,yn as ND}from"./main-V3YG76CN.js";var Pt=[`contentRestart`];var Ot=[`contentReset`];var Nt=[`contentErase`];var Et=[`contentDanger`];var Vt=()=>({action:`plugin`});var z=o=>({count:o});var It=(o,s)=>({count:o,term:s});var Bt=o=>({value:o});var Dt=(o,s)=>s._Theme;var Rt=(o,s)=>s.theme;var Mt=(o,s)=>s.id;var $t=(o,s)=>s.setting.Name;var zt=(o,s)=>s.label;var kt=(o,s)=>s.row.setting.Name;function Lt(o,s){if(o&1&&(KD(0),iL(1,`translate`)),o&2){let t=RD();Fv(`
          `,aL(1,1,`settings.fig.sections`,Zz(4,z,t.visibleThemes.length)),`
        `)}}function Wt(o,s){o&1&&KD(0,`
          \u2014
        `)}function jt(o,s){if(o&1&&(KD(0),iL(1,`translate`)),o&2){let t=RD();Fv(`
          `,oL(1,1,t.restartNeeded>0?`settings.fig.pending.needed`:`settings.fig.pending.none`),`
        `)}}function Gt(o,s){o&1&&(KD(0,`
          `),Pu(1,`span`,28),KD(2),Mv(),KD(3,`
        `)),o&2&&(xC(2),Lv(s))}function At(o,s){if(o&1){let t=nz();KD(0,`
      `),Pu(1,`button`,26),tp(`click`,function(){let i=Wk(t).$implicit,d=RD();return $k(d.selectTheme(i._Theme))}),KD(2,`
        `),Qu(3,`span`,27),iL(4,`translate`),KD(5,`
        `),CD(6,Gt,4,1),Mv(),KD(7,`
    `)}if(o&2){let t,n=s.$implicit,i=RD();xC(),HD(`active`,!i.filtering&&i.theme===n._Theme),Yu(`aria-current`,!i.filtering&&i.theme===n._Theme?`true`:null),xC(2),xv(`innerHTML`,oL(4,5,`setting.header.`+n._Theme),BR),xC(3),DD((t=i.changedIn(n._Theme))?6:-1,t)}}function Ht(o,s){if(o&1&&(KD(0),iL(1,`translate`)),o&2){let t=RD(2);Fv(`
          `,aL(1,1,t.matchCount?`settings.page.results`:`settings.page.noresult`,Kz(4,It,t.matchCount,t.search.trim())),`
        `)}}function Qt(o,s){if(o&1&&(KD(0),iL(1,`translate`)),o&2){let t=RD(2);Fv(`
          `,aL(1,1,t.matchCount?`settings.page.filter.results`:`settings.page.filter.none`,Zz(4,z,t.matchCount)),`
        `)}}function qt(o,s){if(o&1){let t=nz();KD(0,`
    `),Pu(1,`div`,29),KD(2,`
      `),Pu(3,`h2`),KD(4,`
        `),CD(5,Ht,2,7)(6,Qt,2,6),Mv(),KD(7,`
      `),Pu(8,`button`,30),tp(`click`,function(){Wk(t);let i=RD();return $k(i.clearFilters())}),KD(9),iL(10,`translate`),Mv(),KD(11,`
    `),Mv(),KD(12,`
  `)}if(o&2){let t=RD();xC(5),DD(t.search.trim()?5:6),xC(4),Fv(`
        `,oL(10,2,`settings.page.filter.clear`),`
      `)}}function Ut(o,s){if(o&1&&(KD(0,`
          `),Qu(1,`p`,35),iL(2,`translate`),KD(3,`
        `)),o&2){let t=RD().$implicit;xC(),xv(`innerHTML`,oL(2,1,`setting.subtitle.`+t.theme),BR)}}function Kt(o,s){if(o&1){let t=nz();KD(0,`
              `),Pu(1,`button`,38),tp(`click`,function(){let i=Wk(t).$implicit,d=RD(3);return $k(d.goTo(i))}),KD(2),Mv(),KD(3,`
            `)}if(o&2){let t=s.$implicit,n=RD(3);xC(),HD(`index-danger`,t.danger),xC(),Fv(`
                `,n.groupLabel(t),`
              `)}}function Xt(o,s){if(o&1&&(KD(0,`
          `),Pu(1,`nav`,36),iL(2,`translate`),KD(3,`
            `),Pu(4,`span`,37),KD(5),iL(6,`translate`),Mv(),KD(7,`
            `),ID(8,Kt,4,3,null,null,Mt),Mv(),KD(10,`
        `)),o&2){let t=RD().$implicit;xC(),Yu(`aria-label`,oL(2,2,`settings.page.index`)),xC(4),Lv(oL(6,4,`settings.page.index`)),xC(3),TD(t.cards)}}function Yt(o,s){o&1&&(KD(0,`
                  `),Qu(1,`p`,41),KD(2,`
                `))}function Jt(o,s){if(o&1&&(KD(0,`
              `),Pu(1,`div`,40),KD(2,`
                `),Pu(3,`h3`),KD(4),Mv(),KD(5,`
                `),CD(6,Yt,3,0),Mv(),KD(7,`
            `)),o&2){let t=RD().$implicit,n=RD(2);xC(4),Lv(n.groupLabel(t)),xC(2),DD(t.danger?6:-1)}}function Zt(o,s){if(o&1){let t=nz();KD(0,`
              `),Pu(1,`div`,42),KD(2,`
                `),Pu(3,`span`),KD(4),iL(5,`translate`),Mv(),KD(6,`
                `),Pu(7,`button`,43),tp(`click`,function(){Wk(t);let i=RD().$implicit,d=RD(2);return $k(d.toggle(i))}),KD(8),iL(9,`translate`),Mv(),KD(10,`
              `),Mv(),KD(11,`
            `)}if(o&2){let t=RD().$implicit;xC(4),Lv(aL(5,2,`settings.page.danger.count`,Zz(7,z,t.rows.length))),xC(4),Fv(`
                  `,oL(9,5,`settings.page.card.show`),`
                `)}}function te(o,s){o&1&&(KD(0,`
                  `),Pu(1,`div`,49),KD(2),Mv(),KD(3,`
                `)),o&2&&(xC(2),Lv(s))}function ee(o,s){if(o&1&&(KD(0,`
                        `),Pu(1,`span`,50),KD(2),Mv(),KD(3,`
                      `)),o&2){let t=RD().$implicit;xC(2),Lv(t.setting.Name)}}function ne(o,s){o&1&&(KD(0,`
                        `),Qu(1,`span`,51),KD(2,`
                      `))}function ie(o,s){o&1&&(KD(0,`
                        `),Qu(1,`span`,52),KD(2,`
                      `))}function oe(o,s){o&1&&(KD(0,`
                        `),Pu(1,`span`,53),KD(2),iL(3,`translate`),Mv(),KD(4,`
                      `)),o&2&&(xC(2),Lv(oL(3,1,`settings.page.badge.restart.`+s)))}function re(o,s){o&1&&(KD(0,`
                        `),Pu(1,`span`,54),KD(2),Mv(),KD(3,`
                      `)),o&2&&(xC(2),Lv(s))}function ae(o,s){if(o&1){let t=nz();KD(0,`
                        `),Pu(1,`div`,55),KD(2,`
                          `),Pu(3,`input`,56),xO(),iI(`ngModelChange`,function(i){Wk(t);let d=RD().$implicit,m=RD(4);return Fz(m.values[d.setting.Name],i)||(m.values[d.setting.Name]=i),$k(i)}),Mv(),KD(4,`
                        `),Mv(),KD(5,`
                      `)}if(o&2){let t=RD().$implicit,n=RD(4);xC(3),xv(`id`,`setting-`+t.setting.Name),nI(`ngModel`,n.values[t.setting.Name]),PO()}}function le(o,s){if(o&1&&(KD(0,`
                            `),Pu(1,`option`,58),KD(2),Mv(),KD(3,`
                          `)),o&2){let t=s.$implicit;xC(),xv(`ngValue`,t.value),xC(),Lv(t.label)}}function se(o,s){if(o&1){let t=nz();KD(0,`
                        `),Pu(1,`select`,57),xO(),iI(`ngModelChange`,function(i){Wk(t);let d=RD().$implicit,m=RD(4);return Fz(m.values[d.setting.Name],i)||(m.values[d.setting.Name]=i),$k(i)}),KD(2,`
                          `),ID(3,le,4,2,null,null,zt),Mv(),KD(5,`
                      `)}if(o&2){let t=RD().$implicit,n=RD(4);xC(),xv(`id`,`setting-`+t.setting.Name),nI(`ngModel`,n.values[t.setting.Name]),PO(),xC(2),TD(t.options)}}function ce(o,s){if(o&1){let t=nz();KD(0,`
                        `),Pu(1,`input`,59),xO(),iI(`ngModelChange`,function(i){Wk(t);let d=RD().$implicit,m=RD(4);return Fz(m.values[d.setting.Name],i)||(m.values[d.setting.Name]=i),$k(i)}),Mv(),KD(2,`
                      `)}if(o&2){let t=RD().$implicit,n=RD(4);xC(),HD(`is-invalid`,!n.isValid(t)),xv(`id`,`setting-`+t.setting.Name),nI(`ngModel`,n.values[t.setting.Name]),PO()}}function de(o,s){if(o&1){let t=nz();KD(0,`
                        `),Pu(1,`input`,60),xO(),iI(`ngModelChange`,function(i){Wk(t);let d=RD().$implicit,m=RD(4);return Fz(m.values[d.setting.Name],i)||(m.values[d.setting.Name]=i),$k(i)}),Mv(),KD(2,`
                      `)}if(o&2){let t=RD().$implicit,n=RD(4);xC(),xv(`id`,`setting-`+t.setting.Name)(`title`,n.values[t.setting.Name]||``),nI(`ngModel`,n.values[t.setting.Name]),PO()}}function me(o,s){if(o&1){let t=nz();KD(0,`
                        `),Pu(1,`input`,61),xO(),iI(`ngModelChange`,function(i){Wk(t);let d=RD().$implicit,m=RD(4);return Fz(m.values[d.setting.Name],i)||(m.values[d.setting.Name]=i),$k(i)}),Mv(),KD(2,`
                      `)}if(o&2){let t=RD().$implicit,n=RD(4);xC(),HD(`is-invalid`,!n.isValid(t)),xv(`id`,`setting-`+t.setting.Name)(`title`,n.values[t.setting.Name]||``),nI(`ngModel`,n.values[t.setting.Name]),PO()}}function pe(o,s){o&1&&(KD(0,`
                              `),Pu(1,`span`,64),KD(2),Mv(),KD(3,`
                            `)),o&2&&(xC(2),Lv(s))}function _e(o,s){if(o&1){let t=nz();KD(0,`
                          `),Pu(1,`div`,62),KD(2,`
                            `),Pu(3,`input`,63),xO(),iI(`ngModelChange`,function(i){Wk(t);let d=RD(2).$implicit,m=RD(4);return Fz(m.values[d.setting.Name],i)||(m.values[d.setting.Name]=i),$k(i)}),Mv(),KD(4,`
                            `),CD(5,pe,4,1),Mv(),KD(6,`
                        `)}if(o&2){let t,n=RD(2).$implicit,i=RD(4);xC(3),HD(`is-invalid`,!i.isValid(n)),xv(`id`,`setting-`+n.setting.Name),nI(`ngModel`,i.values[n.setting.Name]),Yu(`min`,n.setting.Min??null)(`max`,n.setting.Max??null)(`step`,i.step(n.setting)),PO(),xC(2),DD((t=i.unit(n.setting))?5:-1,t)}}function ge(o,s){if(o&1){let t=nz();KD(0,`
                          `),Pu(1,`input`,65),xO(),iI(`ngModelChange`,function(i){Wk(t);let d=RD(2).$implicit,m=RD(4);return Fz(m.values[d.setting.Name],i)||(m.values[d.setting.Name]=i),$k(i)}),Mv(),KD(2,`
                        `)}if(o&2){let t=RD(2).$implicit,n=RD(4);xC(),xv(`id`,`setting-`+t.setting.Name),nI(`ngModel`,n.values[t.setting.Name]),PO()}}function ue(o,s){if(o&1&&(KD(0,`
                        `),CD(1,_e,7,8)(2,ge,3,2)),o&2){let t=RD().$implicit,n=RD(4);xC(),DD(n.numeric(t.setting)?1:2)}}function xe(o,s){o&1&&(KD(0,`
                      `),Qu(1,`small`,66),KD(2,`
                    `))}function fe(o,s){if(o&1){let t=nz();KD(0,`
                      `),Pu(1,`small`,67),KD(2),iL(3,`translate`),Pu(4,`button`,68),tp(`click`,function(){Wk(t);let i=RD().$implicit,d=RD(4);return $k(d.resetToDefault(i))}),KD(5),iL(6,`translate`),Mv(),KD(7,`
                      `),Mv(),KD(8,`
                    `)}if(o&2){let t=RD().$implicit,n=RD(4);xC(2),Fv(`
                        `,aL(3,2,`settings.page.default`,Zz(7,Bt,n.display(t,t.setting.default_value))),` \xB7
                        `),xC(3),Fv(`
                          `,oL(6,5,`settings.page.reset`),`
                        `)}}function Ce(o,s){if(o&1&&(KD(0,`
                `),CD(1,te,4,1),Pu(2,`div`,44),KD(3,`
                  `),Pu(4,`div`,45),KD(5,`
                    `),Pu(6,`label`,46),KD(7),Mv(),KD(8,`
                    `),Pu(9,`div`,47),KD(10,`
                      `),CD(11,ee,4,1),CD(12,ne,3,0),CD(13,ie,3,0),CD(14,oe,5,3),CD(15,re,4,1),Mv(),KD(16,`
                  `),Mv(),KD(17,`
                  `),Pu(18,`div`,48),KD(19,`
                    `),CD(20,ae,6,2)(21,se,6,2)(22,ce,3,4)(23,de,3,3)(24,me,3,5)(25,ue,3,1),KD(26,`
                    `),CD(27,xe,3,0)(28,fe,9,9),Mv(),KD(29,`
                `),Mv(),KD(30,`
              `)),o&2){let t,n,i,d,m=s.$implicit,T=s.$index,Q=RD(2).$implicit,P=RD(2);xC(),DD((t=P.subGroup(Q,T))?1:-1,t),xC(),HD(`changed`,P.changed(m))(`item-wide`,m.setting.DataType===`path`||m.setting.DataType===`url`),xC(4),xv(`for`,`setting-`+m.setting.Name)(`title`,m.setting.Name),xC(),Lv(P.label(m)),xC(4),DD(P.search.trim()?11:-1),xC(),DD(P.mode===`all`&&m.setting.Advanced?12:-1),xC(),DD(m.setting.OneShot?13:-1),xC(),DD((n=P.level(m.setting))?14:-1,n),xC(),DD((i=P.range(m.setting))?15:-1,i),xC(5),DD((d=m.setting.DataType)===`bool`?20:d===`list`?21:d===`hex`?22:d===`path`?23:d===`url`?24:25),xC(7),DD(P.isValid(m)?P.differsFromDefault(m)?28:-1:27)}}function he(o,s){if(o&1&&(KD(0,`
                    `),Pu(1,`span`,71),KD(2),iL(3,`translate`),Mv(),KD(4,`
                  `)),o&2){let t=RD(3).$implicit;xC(2),Lv(aL(3,1,`settings.page.card.folded`,Zz(4,z,t.folded.length)))}}function be(o,s){if(o&1){let t=nz();KD(0,`
                `),Pu(1,`div`,69),KD(2,`
                  `),CD(3,he,5,6),Pu(4,`button`,70),tp(`click`,function(){Wk(t);let i=RD(2).$implicit,d=RD(2);return $k(d.toggle(i))}),KD(5),iL(6,`translate`),Mv(),KD(7,`
                `),Mv(),KD(8,`
              `)}if(o&2){let t=RD(2).$implicit;xC(),HD(`card-foot-only`,!t.rows.length),xC(2),DD(t.rows.length?-1:3),xC(2),Fv(`
                    `,aL(6,4,t.rows.length?`settings.page.card.more`:`settings.page.card.show`,Zz(7,z,t.folded.length)),`
                  `)}}function ve(o,s){if(o&1){let t=nz();KD(0,`
                `),Pu(1,`div`,69),KD(2,`
                  `),Pu(3,`button`,70),tp(`click`,function(){Wk(t);let i=RD(2).$implicit,d=RD(2);return $k(d.toggle(i))}),KD(4),iL(5,`translate`),Mv(),KD(6,`
                `),Mv(),KD(7,`
              `)}if(o&2){let t=RD(2).$implicit;xC(4),Fv(`
                    `,oL(5,1,t.danger?`settings.page.card.hide`:`settings.page.card.less`),`
                  `)}}function Se(o,s){if(o&1&&(KD(0,`
              `),ID(1,Ce,31,15,null,null,$t),CD(3,be,9,9)(4,ve,8,3)),o&2){let t=RD().$implicit,n=RD(2);xC(),TD(t.rows),xC(2),DD(t.folded.length?3:n.isOpen(t)&&!n.filtering&&(t.danger||n.mode===`essentials`)?4:-1)}}function we(o,s){if(o&1&&(KD(0,`
          `),Pu(1,`div`,39),KD(2,`
            `),CD(3,Jt,8,2),CD(4,Zt,12,9)(5,Se,5,1),Mv(),KD(6,`
        `)),o&2){let t=s.$implicit,n=RD(2);xC(),HD(`danger`,t.danger),xv(`id`,t.id),xC(2),DD(t.group||t.danger?3:-1),xC(),DD(n.isFolded(t)?4:5)}}function ye(o,s){if(o&1&&(KD(0,`
    `),Pu(1,`section`,31),KD(2,`
      `),Pu(3,`header`,32),KD(4,`
        `),Qu(5,`h2`,33),iL(6,`translate`),KD(7,`
        `),CD(8,Ut,4,3),CD(9,Xt,11,6),Mv(),KD(10,`

      `),Pu(11,`div`,34),KD(12,`
        `),ID(13,we,7,5,null,null,Mt),Mv(),KD(15,`
    `),Mv(),KD(16,`
  `)),o&2){let t=s.$implicit,n=RD();xC(),Yu(`aria-labelledby`,`block-`+t.theme),xC(4),xv(`id`,`block-`+t.theme)(`innerHTML`,oL(6,5,`setting.header.`+t.theme),BR),xC(3),DD(n.filtering?-1:8),xC(),DD(n.showIndex(t)?9:-1),xC(4),TD(t.cards)}}function Me(o,s){if(o&1&&(KD(0,`
          `),Pu(1,`div`,80),KD(2,`
            `),Pu(3,`span`),KD(4),Mv(),KD(5,`
            `),Pu(6,`span`,81),KD(7,`
              `),Pu(8,`span`,82),KD(9),Mv(),KD(10,`
              \u2192
              `),Pu(11,`b`),KD(12),Mv(),KD(13,`
            `),Mv(),KD(14,`
          `),Mv(),KD(15,`
        `)),o&2){let t=s.$implicit,n=RD(3);xC(4),Lv(n.label(t.row)),xC(5),Lv(n.display(t.row,t.from)),xC(3),Lv(n.display(t.row,t.to))}}function ke(o,s){if(o&1&&(KD(0,`
      `),Pu(1,`div`,79),KD(2,`
        `),ID(3,Me,16,3,null,null,kt),Mv(),KD(5,`
    `)),o&2){let t=RD(2);xC(3),TD(t.changes)}}function Fe(o,s){if(o&1&&(KD(0,`
          `),Pu(1,`span`,83),KD(2),iL(3,`translate`),Mv(),KD(4,`
        `)),o&2){let t=RD(2);xC(2),Lv(oL(3,1,`settings.page.review.impact.`+t.impact))}}function Te(o,s){if(o&1&&(KD(0,`
          `),Pu(1,`span`,84),KD(2),iL(3,`translate`),Mv(),KD(4,`
        `)),o&2){let t=RD(2);xC(2),Lv(aL(3,1,`settings.page.bar.restart`,Zz(4,z,t.restartChanges)))}}function Pe(o,s){if(o&1){let t=nz();KD(0,`
  `),Pu(1,`div`,72),iL(2,`translate`),KD(3,`
    `),CD(4,ke,6,0),Pu(5,`div`,73),KD(6,`
      `),Pu(7,`div`,74),KD(8,`
        `),Pu(9,`b`),KD(10),iL(11,`translate`),Mv(),KD(12,`
        `),CD(13,Fe,5,3)(14,Te,5,6),Mv(),KD(15,`
      `),Pu(16,`div`,75),KD(17,`
        `),Pu(18,`button`,76),tp(`click`,function(){Wk(t);let i=RD();return $k(i.reviewOpen=!i.reviewOpen)}),KD(19),iL(20,`translate`),Mv(),KD(21,`
        `),Pu(22,`button`,77),tp(`click`,function(){Wk(t);let i=RD();return $k(i.discard())}),KD(23),iL(24,`translate`),Mv(),KD(25,`
        `),Pu(26,`button`,78),tp(`click`,function(){Wk(t);let i=RD();return $k(i.save())}),KD(27),iL(28,`translate`),Mv(),KD(29,`
      `),Mv(),KD(30,`
    `),Mv(),KD(31,`
  `),Mv(),KD(32,`
`)}if(o&2){let t=RD();xC(),Yu(`aria-label`,oL(2,9,`settings.page.review.label`)),xC(3),DD(t.reviewOpen?4:-1),xC(6),Lv(aL(11,11,`settings.page.bar.changes`,Zz(21,z,t.changes.length))),xC(3),DD(t.impact>1?13:t.restartChanges?14:-1),xC(5),Yu(`aria-expanded`,t.reviewOpen),xC(),Fv(`
          `,oL(20,14,t.reviewOpen?`settings.page.bar.hide`:`settings.page.bar.review`),`
        `),xC(4),Fv(`
          `,oL(24,16,`settings.page.discard`),`
        `),xC(3),xv(`disabled`,!t.valid||t.saving),xC(),Fv(`
          `,aL(28,18,`settings.page.save`,Zz(23,z,t.changes.length)),`
        `)}}function Oe(o,s){if(o&1&&(KD(0,`
        `),Pu(1,`li`),KD(2),Pu(3,`span`,82),KD(4),Mv(),KD(5,` \u2192
          `),Pu(6,`b`),KD(7),Mv(),KD(8,`
        `),Mv(),KD(9,`
      `)),o&2){let t=s.$implicit,n=RD(2);xC(2),Fv(`
          `,n.label(t.row),`: `),xC(2),Lv(n.display(t.row,t.from)),xC(3),Lv(n.display(t.row,t.to))}}function Ne(o,s){if(o&1){let t=nz();KD(0,`
  `),Pu(1,`div`,85),KD(2,`
    `),Qu(3,`h4`,86),KD(4,`
    `),Pu(5,`button`,87),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`Cross click`))}),Mv(),KD(6,`
  `),Mv(),KD(7,`
  `),Pu(8,`div`,88),KD(9,`
    `),Qu(10,`p`,89),KD(11,`
    `),Pu(12,`ul`,90),KD(13,`
      `),ID(14,Oe,10,3,null,null,kt),Mv(),KD(16,`
  `),Mv(),KD(17,`
  `),Pu(18,`div`,91),KD(19,`
    `),Pu(20,`button`,92),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`cancel`))}),Mv(),KD(21,`
    `),Pu(22,`button`,93),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.close(!0))}),Mv(),KD(23,`
  `),Mv(),KD(24,`
`)}if(o&2){let t=RD();xC(14),TD(t.dangerChanges)}}function Ee(o,s){if(o&1){let t=nz();KD(0,`
  `),Pu(1,`div`,85),KD(2,`
    `),Qu(3,`h4`,94),KD(4,`
    `),Pu(5,`button`,87),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`Cross click`))}),Mv(),KD(6,`
  `),Mv(),KD(7,`
  `),Qu(8,`div`,95),KD(9,`
  `),Pu(10,`div`,91),KD(11,`
    `),Pu(12,`button`,96),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`cancel`))}),Mv(),KD(13,`
  `),Mv(),KD(14,`
`)}}function Ve(o,s){if(o&1){let t=nz();KD(0,`
  `),Pu(1,`div`,85),KD(2,`
    `),Qu(3,`h4`,97),KD(4,`
    `),Pu(5,`button`,87),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`Cross click`))}),Mv(),KD(6,`
  `),Mv(),KD(7,`
  `),Qu(8,`div`,98),KD(9,`
  `),Pu(10,`div`,91),KD(11,`
    `),Pu(12,`button`,99),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`cancel`))}),Mv(),KD(13,`
  `),Mv(),KD(14,`
`)}}function Ie(o,s){if(o&1){let t=nz();KD(0,`
  `),Pu(1,`div`,85),KD(2,`
    `),Qu(3,`h4`,100),KD(4,`
    `),Pu(5,`button`,87),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`Cross click`))}),Mv(),KD(6,`
  `),Mv(),KD(7,`
  `),Qu(8,`div`,101),KD(9,`
  `),Pu(10,`div`,91),KD(11,`
    `),Pu(12,`button`,102),tp(`click`,function(){let i=Wk(t).$implicit;return $k(i.dismiss(`cancel`))}),Mv(),KD(13,`
  `),Mv(),KD(14,`
`)}}var St=[`Internet`,`Domoticz`,`Features`,`DevicePing`,`GroupState`,`Membership`,`Remotes`,`Backup`,`Topology`,`Radio`,`GreenPower`,`ManufacturerQuirks`,`Diagnostics`,`FirmwareUpdates`,`Repositories`,`PairingPace`,`ManufacturerModes`,`WebInterface`,`MotionSelectors`,`WidgetsLogging`,`Health`,`ReportingBinding`,`OneTimeResets`,`Coordinator`,`GroupTransitions`,`Storage`,`Folders`,`HTTPS`,`Experimental`];var Be=4;var wt=`z4d.settings.mode`;var De=[{path:``,component:(()=>{class o{apiService;headerService;modalService;toastr;translate;contentRestart;contentReset;contentErase;contentDanger;themes=[];rows=[];theme=null;search=``;mode=`essentials`;onlyChanged=!1;onlyRestart=!1;values={};saving=!1;reviewOpen=!1;loaded=!1;restartNeeded=null;opened=/* @__PURE__ */ new Set;initial={};constructor(t,n,i,d,m){this.apiService=t,this.headerService=n,this.modalService=i,this.toastr=d,this.translate=m}ngOnInit(){try{let t=localStorage.getItem(wt);(t===`all`||t===`essentials`)&&(this.mode=t)}catch(t){}this.load(),this.readRestartNeeded()}get filtering(){return!!this.search.trim()||this.onlyChanged||this.onlyRestart}get visibleThemes(){return this.themes.filter(t=>this.rows.some(n=>n.theme===t._Theme&&this.isShown(n)))}get blocks(){if(!this.filtering)return this.theme?[{theme:this.theme,cards:this.cards(this.theme,this.rowsOf(this.theme),!1)}]:[];let t=this.search.trim().toLowerCase(),n=this.rows.filter(i=>this.isShown(i)&&(!this.onlyChanged||this.differsFromDefault(i)||this.changed(i))&&(!this.onlyRestart||this.level(i.setting)>0)&&(!t||i.setting.Name.toLowerCase().includes(t)||this.label(i).toLowerCase().includes(t)));return this.themes.map(i=>({theme:i._Theme,rows:n.filter(d=>d.theme===i._Theme)})).filter(i=>i.rows.length).map(i=>({theme:i.theme,cards:this.cards(i.theme,i.rows,!0)}))}get matchCount(){return this.blocks.reduce((t,n)=>t+n.cards.reduce((i,d)=>i+d.rows.length,0),0)}get changedFromDefault(){return this.rows.filter(t=>this.isShown(t)&&this.differsFromDefault(t)).length}get shownCount(){return this.rows.filter(t=>this.isShown(t)).length}get restartCount(){return this.rows.filter(t=>this.isShown(t)&&this.level(t.setting)>0).length}get changes(){return this.rows.filter(t=>this.changed(t)).map(t=>({row:t,from:this.initial[t.setting.Name],to:this.values[t.setting.Name]}))}get restartChanges(){return this.changes.filter(t=>this.level(t.row.setting)>0).length}get impact(){return Math.max(0,...this.changes.map(t=>this.level(t.row.setting)))}get dangerChanges(){return this.changes.filter(t=>t.row.setting.Danger)}get valid(){return this.changes.every(t=>this.isValid(t.row))}setMode(t){this.mode=t;try{localStorage.setItem(wt,t)}catch(n){}}selectTheme(t){this.theme=t,this.search=``,this.onlyChanged=!1,this.onlyRestart=!1}clearFilters(){this.search=``,this.onlyChanged=!1,this.onlyRestart=!1}changedIn(t){return this.rows.filter(n=>n.theme===t&&this.changed(n)).length}showIndex(t){return!this.filtering&&t.cards.length>=Be}goTo(t){document.getElementById(t.id)?.scrollIntoView({behavior:`smooth`,block:`start`})}toggle(t){this.opened.has(t.id)?this.opened.delete(t.id):this.opened.add(t.id)}isOpen(t){return this.opened.has(t.id)}isFolded(t){return t.danger&&!this.filtering&&!this.isOpen(t)&&!t.rows.some(n=>this.changed(n))}groupLabel(t){if(t.danger)return this.translate.instant(`settings.page.danger.title`);let n=`settings.group.`+t.group,i=this.translate.instant(n);return i===n?t.group??``:i}subGroup(t,n){if(!t.danger)return null;let i=new Set(t.rows.map(Q=>Q.setting.Group??``)),d=t.rows[n].setting.Group;if(i.size<2||!d||n>0&&t.rows[n-1].setting.Group===d)return null;let m=`settings.group.`+d,T=this.translate.instant(m);return T===m?d:T}unit(t){if(!t.Unit)return``;let n=`settings.unit.`+t.Unit,i=this.translate.instant(n);return i===n?t.Unit:i}numeric(t){return t.DataType===`int`||t.DataType===`float`}step(t){return t.Step??(t.DataType===`float`?`any`:1)}range(t){let n=this.unit(t);return t.Min!==void 0&&t.Max!==void 0?this.translate.instant(`settings.page.range`,{min:t.Min,max:t.Max,unit:n}):``}changed(t){return String(this.values[t.setting.Name])!==String(this.initial[t.setting.Name])}differsFromDefault(t){return t.setting.DataType!==`path`&&String(this.values[t.setting.Name])!==String(this.normalize(t.setting,t.setting.default_value))}resetToDefault(t){this.values[t.setting.Name]=this.normalize(t.setting,t.setting.default_value)}allToDefaults(){this.rows.filter(t=>t.setting.DataType!==`path`).forEach(t=>this.resetToDefault(t))}discard(){this.values=w({},this.initial),this.reviewOpen=!1}isValid(t){let n=this.values[t.setting.Name],i=t.setting;switch(i.DataType){case`int`:case`float`:{if(n==null||n===``||isNaN(Number(n)))return!1;let d=Number(n);return(i.DataType===`float`||Number.isInteger(d))&&(i.Min===void 0||d>=i.Min)&&(i.Max===void 0||d<=i.Max)}case`hex`:return/^[0-9A-Fa-f]+$/.test(String(n??``));case`url`:return/^https?:\/\/\S+$/.test(String(n??``));case`list`:return n!=null;default:return!0}}level(t){let n=t.restart_need;return n===!0?1:Number(n)||0}label(t){return this.translate.instant(t.setting.Name)}display(t,n){if(t.setting.DataType===`bool`)return this.translate.instant(n?`settings.page.on`:`settings.page.off`);if(t.setting.DataType===`list`)return t.options.find(d=>String(d.value)===String(n))?.label??String(n);if(n===``||n===null||n===void 0)return`—`;let i=this.unit(t.setting);return i?`${n} ${i}`:String(n)}save(){if(this.dangerChanges.length){this.modalService.open(this.contentDanger,{ariaLabelledBy:`modal-danger-title`}).result.then(t=>{t&&this.send()},()=>{});return}this.send()}send(){let t={};this.changes.forEach(n=>{let i=n.to;t[n.row.setting.Name]={current:typeof i==`boolean`?i?1:0:i}}),this.saving=!0,this.apiService.putSettings(t).subscribe({next:()=>{this.saving=!1,this.reviewOpen=!1,this.toastr.success(this.translate.instant(`api.global.succes.saved.notify`)),this.load(),this.readRestartNeeded(n=>this.askRestart(n))},error:()=>this.saving=!1})}readRestartNeeded(t){this.apiService.getRestartNeeded().subscribe(n=>{let i=n?.RestartNeeded??0;this.restartNeeded=i,t?.(i)})}askRestart(t){t===1?(this.headerService.setRestart(!0),this.modalService.open(this.contentRestart,{ariaLabelledBy:`modal-basic-title`})):t===2?this.modalService.open(this.contentReset,{ariaLabelledBy:`modal-basic-title`}):t===3&&this.modalService.open(this.contentErase,{ariaLabelledBy:`modal-basic-title`})}load(){this.apiService.getSettings().subscribe(t=>{this.themes=[...t??[]].sort((n,i)=>n._Order-i._Order),this.rows=[],this.initial={},this.themes.forEach(n=>n.ListOfSettings.forEach(i=>{this.rows.push({setting:i,theme:n._Theme,options:this.options(i)});let d=i.current_value!==``?i.current_value:i.default_value;this.initial[i.Name]=this.normalize(i,d)})),this.values=w({},this.initial),this.loaded=!0,(!this.theme||!this.visibleThemes.some(n=>n._Theme===this.theme))&&(this.theme=this.visibleThemes[0]?._Theme??null)})}rowsOf(t){return this.rows.filter(n=>n.theme===t&&this.isShown(n))}isShown(t){let n=t.setting.DependsOn;return!n||this.changed(t)||!(n in this.values)?!0:!!this.values[n]}cards(t,n,i){let d=/* @__PURE__ */ new Map,m=[];n.forEach(y=>{if(y.setting.Danger){m.push(y);return}let k=y.setting.Group??``;d.set(k,[...d.get(k)??[],y])});let T=y=>{let k=St.indexOf(y);return k<0?St.length:k},P=[...d.keys()].sort((y,k)=>T(y)-T(k)||y.localeCompare(k)).map(y=>{let k=`card-${t}-${y||`all`}`,L=this.sort(d.get(y)??[]),Z=i||this.mode===`all`||this.opened.has(k)?L:L.filter(q=>!q.setting.Advanced||this.changed(q));return{id:k,group:y||null,danger:!1,rows:Z,folded:L.filter(q=>!Z.includes(q))}});if(m.length){let y=[...m].sort((k,L)=>T(k.setting.Group??``)-T(L.setting.Group??``)||k.setting.Name.localeCompare(L.setting.Name));P.push({id:`card-${t}-danger`,group:null,danger:!0,rows:y,folded:[]})}return P}sort(t){return[...t].sort((n,i)=>Number(n.setting.Advanced)-Number(i.setting.Advanced))}options(t){return t.DataType===`list`?(t.list??[]).map(n=>({label:Object.keys(n)[0],value:Object.values(n)[0]})):[]}normalize(t,n){switch(t.DataType){case`bool`:return n===!0||n===1||n===`1`||n===`true`;case`int`:case`float`:return n===``||n===null||n===void 0?n:Number(n);case`list`:{let i=this.options(t).find(d=>String(d.value)===String(n));return i?i.value:n}default:return n==null?``:String(n)}}static ɵfac=function(n){return new(n||o)(He(Yee),He(R),He(K0),He(ax),He(eo))};static ɵcmp=$u({type:o,selectors:[[`app-settings`]],viewQuery:function(n,i){if(n&1&&ND(Pt,5)(Ot,5)(Nt,5)(Et,5),n&2){let d;Ov(d=_v())&&(i.contentRestart=d.first),Ov(d=_v())&&(i.contentReset=d.first),Ov(d=_v())&&(i.contentErase=d.first),Ov(d=_v())&&(i.contentDanger=d.first)}},standalone:!1,decls:122,vars:73,consts:[[`contentDanger`,``],[`contentRestart`,``],[`contentReset`,``],[`contentErase`,``],[1,`settings-page`],[`role`,`group`,1,`figures`],[`type`,`button`,1,`figure`,3,`click`],[1,`figure-label`],[1,`dot`,`dot-secondary`],[1,`figure-value`],[1,`figure-detail`],[1,`dot`],[`translate`,`settings.fig.changed`,1,`figure-detail`],[`translate`,`settings.fig.restart`,1,`figure-detail`],[`routerLink`,`/admin`,1,`figure`,3,`queryParams`],[1,`page-tabs`],[1,`settings-head`],[`type`,`search`,1,`form-control`,`search`,3,`ngModelChange`,`ngModel`,`placeholder`],[`role`,`group`,1,`btn-group`,`mode`],[`type`,`radio`,`name`,`settings-mode`,`id`,`settings-mode-essentials`,1,`btn-check`,3,`change`,`checked`],[`for`,`settings-mode-essentials`,`translate`,`settings.page.mode.essentials`,1,`btn`,`btn-outline-primary`],[`type`,`radio`,`name`,`settings-mode`,`id`,`settings-mode-all`,1,`btn-check`,3,`change`,`checked`],[`for`,`settings-mode-all`,`translate`,`settings.page.mode.all`,1,`btn`,`btn-outline-primary`],[1,`head-links`],[`target`,`_blank`,`rel`,`noopener`,`href`,`https://zigbeefordomoticz.github.io/wiki/en-eng/WebUI_Settings`],[`type`,`button`,1,`btn`,`btn-link`,`p-0`,`align-baseline`,3,`click`,`title`],[`type`,`button`,1,`page-tab`,3,`click`],[3,`innerHTML`],[1,`count`],[1,`results-head`],[`type`,`button`,1,`btn`,`btn-link`,`btn-sm`,`p-0`,3,`click`],[1,`block`],[1,`block-head`],[3,`id`,`innerHTML`],[1,`cards`],[1,`hint`,3,`innerHTML`],[1,`index`],[1,`index-label`],[`type`,`button`,1,`index-link`,3,`click`],[1,`setting-card`,3,`id`],[1,`card-head`],[`translate`,`settings.page.danger.hint`,1,`hint`],[1,`card-folded`],[`type`,`button`,1,`btn`,`btn-outline-danger`,`btn-sm`,3,`click`],[1,`item`],[1,`item-text`],[1,`item-label`,3,`for`,`title`],[1,`item-meta`],[1,`item-control`],[1,`sub-group`],[1,`name`],[`translate`,`settings.page.badge.advanced`,1,`tag`],[`translate`,`settings.page.badge.oneshot`,1,`tag`,`tag-once`],[1,`tag`,`tag-restart`],[1,`range`],[1,`form-check`,`form-switch`,`m-0`],[`type`,`checkbox`,`role`,`switch`,1,`form-check-input`,3,`ngModelChange`,`id`,`ngModel`],[1,`form-select`,3,`ngModelChange`,`id`,`ngModel`],[3,`ngValue`],[`type`,`text`,`spellcheck`,`false`,1,`form-control`,`narrow`,`font-monospace`,3,`ngModelChange`,`id`,`ngModel`],[`type`,`text`,`spellcheck`,`false`,1,`form-control`,`wide`,`font-monospace`,3,`ngModelChange`,`id`,`title`,`ngModel`],[`type`,`url`,`spellcheck`,`false`,1,`form-control`,`wide`,`font-monospace`,3,`ngModelChange`,`id`,`title`,`ngModel`],[1,`input-group`,`number`],[`type`,`number`,`inputmode`,`decimal`,1,`form-control`,3,`ngModelChange`,`id`,`ngModel`],[1,`input-group-text`],[`type`,`text`,1,`form-control`,`wide`,3,`ngModelChange`,`id`,`ngModel`],[`translate`,`settings.page.invalid`,1,`text-danger`],[1,`default`],[`type`,`button`,1,`btn`,`btn-link`,`btn-sm`,`p-0`,`align-baseline`,3,`click`],[1,`card-foot`],[`type`,`button`,1,`btn`,`btn-link`,`p-0`,3,`click`],[1,`hint`,`m-0`],[`role`,`region`,1,`save-bar`],[1,`save-bar-main`],[1,`summary`],[1,`bar-actions`],[`type`,`button`,1,`btn`,`btn-link`,3,`click`],[`type`,`button`,1,`btn`,`btn-outline-secondary`,3,`click`],[`type`,`button`,1,`btn`,`btn-primary`,3,`click`,`disabled`],[1,`review-list`],[1,`review-item`],[1,`review-values`],[1,`old`],[1,`impact`,`impact-high`],[1,`impact`],[1,`modal-header`],[`id`,`modal-danger-title`,`translate`,`settings.page.danger.confirm.title`,1,`modal-title`],[`type`,`button`,`aria-label`,`Close`,1,`btn-close`,3,`click`],[1,`modal-body`],[`translate`,`settings.page.danger.confirm.subject`],[1,`mb-0`],[1,`modal-footer`],[`type`,`button`,`translate`,`settings.page.danger.confirm.cancel`,1,`btn`,`btn-outline-dark`,3,`click`],[`type`,`button`,`translate`,`settings.page.danger.confirm.save`,1,`btn`,`btn-danger`,3,`click`],[`id`,`modal-basic-title`,`translate`,`setting.reloadplugin.alert.title`,1,`modal-title`],[`translate`,`setting.reloadplugin.alert.subject`,1,`modal-body`],[`type`,`button`,`translate`,`setting.reloadplugin.alert.cancel`,1,`btn`,`btn-outline-dark`,3,`click`],[`id`,`modal-basic-title`,`translate`,`setting.resetplugin.alert.title`,1,`modal-title`],[`translate`,`setting.resetplugin.alert.subject`,1,`modal-body`],[`type`,`button`,`translate`,`setting.resetplugin.alert.cancel`,1,`btn`,`btn-outline-dark`,3,`click`],[`id`,`modal-basic-title`,`translate`,`setting.eraseplugin.alert.title`,1,`modal-title`],[`translate`,`setting.eraseplugin.alert.subject`,1,`modal-body`],[`type`,`button`,`translate`,`setting.eraseplugin.alert.cancel`,1,`btn`,`btn-outline-dark`,3,`click`]],template:function(n,i){if(n&1){let d=nz();Pu(0,`div`,4),KD(1,`
  `),Pu(2,`div`,5),iL(3,`translate`),KD(4,`
    `),Pu(5,`button`,6),tp(`click`,function(){return i.clearFilters()}),KD(6,`
      `),Pu(7,`span`,7),Qu(8,`span`,8),KD(9),iL(10,`translate`),Mv(),KD(11,`
      `),Pu(12,`span`,9),KD(13),Mv(),KD(14,`
      `),Pu(15,`span`,10),KD(16,`
        `),CD(17,Lt,2,6),Mv(),KD(18,`
    `),Mv(),KD(19,`
    `),Pu(20,`button`,6),tp(`click`,function(){return i.onlyChanged=!i.onlyChanged}),KD(21,`
      `),Pu(22,`span`,7),KD(23,`
        `),Qu(24,`span`,11),KD(25),iL(26,`translate`),Mv(),KD(27,`
      `),Pu(28,`span`,9),KD(29),Mv(),KD(30,`
      `),Qu(31,`span`,12),KD(32,`
    `),Mv(),KD(33,`
    `),Pu(34,`button`,6),tp(`click`,function(){return i.onlyRestart=!i.onlyRestart}),KD(35,`
      `),Pu(36,`span`,7),KD(37,`
        `),Qu(38,`span`,8),KD(39),iL(40,`translate`),Mv(),KD(41,`
      `),Pu(42,`span`,9),KD(43),Mv(),KD(44,`
      `),Qu(45,`span`,13),KD(46,`
    `),Mv(),KD(47,`
    `),Pu(48,`a`,14),KD(49,`
      `),Pu(50,`div`,7),KD(51,`
        `),Qu(52,`span`,11),KD(53),iL(54,`translate`),Mv(),KD(55,`
      `),Pu(56,`div`,9),KD(57,`
        `),CD(58,Wt,1,0)(59,jt,2,3),Mv(),KD(60,`
      `),Pu(61,`div`,10),KD(62),iL(63,`translate`),iL(64,`translate`),Mv(),KD(65,`
    `),Mv(),KD(66,`
  `),Mv(),KD(67,`

  `),Pu(68,`nav`,15),iL(69,`translate`),KD(70,`
    `),ID(71,At,8,7,null,null,Dt),Mv(),KD(73,`

  `),Pu(74,`div`,16),KD(75,`
    `),Pu(76,`input`,17),iL(77,`translate`),iL(78,`translate`),xO(),iI(`ngModelChange`,function(T){return Wk(d),Fz(i.search,T)||(i.search=T),$k(T)}),Mv(),KD(79,`

    `),Pu(80,`div`,18),iL(81,`translate`),KD(82,`
      `),Pu(83,`input`,19),tp(`change`,function(){return i.setMode(`essentials`)}),Mv(),KD(84,`
      `),Qu(85,`label`,20),KD(86,`
      `),Pu(87,`input`,21),tp(`change`,function(){return i.setMode(`all`)}),Mv(),KD(88,`
      `),Qu(89,`label`,22),KD(90,`
    `),Mv(),KD(91,`

    `),Pu(92,`div`,23),KD(93,`
      `),Pu(94,`a`,24),KD(95),iL(96,`translate`),Mv(),KD(97,`
      `),Pu(98,`button`,25),iL(99,`translate`),tp(`click`,function(){return i.allToDefaults()}),KD(100),iL(101,`translate`),Mv(),KD(102,`
    `),Mv(),KD(103,`
  `),Mv(),KD(104,`

  `),CD(105,qt,13,4),ID(106,ye,17,7,null,null,Rt),Mv(),KD(108,`

`),CD(109,Pe,33,25),kD(110,Ne,25,0,`ng-template`,null,0,sL),KD(112,`

`),kD(113,Ee,15,0,`ng-template`,null,1,sL),KD(115,`

`),kD(116,Ve,15,0,`ng-template`,null,2,sL),KD(118,`

`),kD(119,Ie,15,0,`ng-template`,null,3,sL),KD(121,`
`)}n&2&&(HD(`with-bar`,i.changes.length),xC(2),Yu(`aria-label`,oL(3,44,`settings.page.filter.label`)),xC(3),Yu(`aria-pressed`,!i.filtering),xC(4),Lv(oL(10,46,`settings`)),xC(4),Lv(i.loaded?i.shownCount:`—`),xC(4),DD(i.loaded?17:-1),xC(3),HD(`figure-active`,i.onlyChanged),Yu(`aria-pressed`,i.onlyChanged),xC(4),HD(`dot-info`,i.changedFromDefault)(`dot-secondary`,!i.changedFromDefault),xC(),Fv(`
        `,oL(26,48,`settings.page.filter.changed`),`
      `),xC(4),Lv(i.loaded?i.changedFromDefault:`—`),xC(5),HD(`figure-active`,i.onlyRestart),Yu(`aria-pressed`,i.onlyRestart),xC(5),Fv(``,oL(40,50,`settings.page.filter.restart`),`
      `),xC(4),Lv(i.loaded?i.restartCount:`—`),xC(5),HD(`figure-warning`,(i.restartNeeded??0)>0),xv(`queryParams`,$z(72,Vt)),xC(4),HD(`dot-warning`,(i.restartNeeded??0)>0)(`dot-secondary`,!((i.restartNeeded??0)>0)),xC(),Fv(`
        `,oL(54,52,`settings.fig.pending`),`
      `),xC(5),DD(i.restartNeeded===null?58:59),xC(4),YD(``,oL(63,54,`admin`),` › `,oL(64,56,`admin.plugin`),` →`),xC(6),Yu(`aria-label`,oL(69,58,`settings.page.themes`)),xC(3),TD(i.visibleThemes),xC(5),nI(`ngModel`,i.search),xv(`placeholder`,oL(77,60,`settings.page.search`)),Yu(`aria-label`,oL(78,62,`settings.page.search`)),PO(),xC(4),Yu(`aria-label`,oL(81,64,`settings.page.mode.label`)),xC(3),xv(`checked`,i.mode===`essentials`),xC(4),xv(`checked`,i.mode===`all`),xC(8),Lv(oL(96,66,`settings.page.wiki`)),xC(3),xv(`title`,oL(99,68,`settings.page.defaults.hint`)),xC(2),Fv(`
        `,oL(101,70,`settings.page.defaults`),`
      `),xC(5),DD(i.filtering?105:-1),xC(),TD(i.blocks),xC(3),DD(i.changes.length?109:-1))},dependencies:[wh,Wp,qp,yp,If,Lg,Hr,qo,yo,VJ,qJ],styles:[`.figures[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem;margin:1rem 0}.figure[_ngcontent-%COMP%]{flex:1 1 9.5rem;min-width:0;padding:.75rem 1rem;color:var(--%NS%bs-body-color);text-decoration:none;background-color:var(--%NS%bs-body-bg);border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}button.figure[_ngcontent-%COMP%]{display:flex;flex-direction:column;text-align:start}a.figure[_ngcontent-%COMP%]:hover, button.figure[_ngcontent-%COMP%]:hover, .figure-active[_ngcontent-%COMP%]{border-color:var(--%NS%bs-primary)}.figure-active[_ngcontent-%COMP%]{box-shadow:inset 0 0 0 1px var(--%NS%bs-primary)}.figure-warning[_ngcontent-%COMP%]{background-color:var(--%NS%bs-warning-bg-subtle);border-color:var(--%NS%bs-warning-border-subtle)}.figure-label[_ngcontent-%COMP%]{display:flex;gap:.5rem;align-items:center;font-size:.75rem;font-weight:600;color:var(--%NS%bs-secondary-color);text-transform:uppercase;letter-spacing:.04em}.figure-value[_ngcontent-%COMP%]{margin-top:.25rem;font-size:1.375rem;font-weight:600;line-height:1.2;font-variant-numeric:tabular-nums}.figure-detail[_ngcontent-%COMP%]{min-height:1.2rem;font-size:.8125rem;color:var(--%NS%bs-secondary-color)}.page-tabs[_ngcontent-%COMP%]{display:flex;gap:.25rem;overflow-x:auto;margin-bottom:1.25rem;border-bottom:1px solid var(--%NS%bs-border-color)}.page-tab[_ngcontent-%COMP%]{margin-bottom:-1px;padding:.625rem .875rem;color:var(--%NS%bs-secondary-color);white-space:nowrap;border-bottom:2px solid transparent}.page-tab[_ngcontent-%COMP%]:hover{color:var(--%NS%bs-body-color)}.page-tab.active[_ngcontent-%COMP%]{font-weight:600;color:var(--%NS%bs-body-color);border-bottom-color:var(--%NS%bs-primary)}button.page-tab[_ngcontent-%COMP%]{background:none;border-width:0 0 2px}`,`[_nghost-%COMP%]{display:block}.settings-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.75rem 1rem;align-items:center;margin:0 0 .75rem;font-size:.875rem}.search[_ngcontent-%COMP%]{flex:1 1 16rem;max-width:26rem}.mode[_ngcontent-%COMP%]   .btn[_ngcontent-%COMP%]{font-size:.875rem}.count[_ngcontent-%COMP%]{flex:none;padding:0 .4375rem;font-size:.6875rem;font-weight:600;color:#fff;background-color:var(--%NS%bs-primary);border-radius:999px}.head-links[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.25rem 1rem;align-items:baseline;margin-left:auto}.head-links[_ngcontent-%COMP%]   .btn-link[_ngcontent-%COMP%]{font-size:.875rem}@media(width>=992px){.page-tabs[_ngcontent-%COMP%]{flex-wrap:wrap}}.page-tab[_ngcontent-%COMP%]   .count[_ngcontent-%COMP%]{margin-left:.375rem}.results-head[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 1rem;align-items:baseline;margin-bottom:.75rem}.results-head[_ngcontent-%COMP%]   h2[_ngcontent-%COMP%]{margin:0;font-size:1.125rem;font-weight:600}.block[_ngcontent-%COMP%]{margin-bottom:1.5rem}@media(width>=1200px){.cards[_ngcontent-%COMP%]{column-gap:1rem;column-count:2}.cards[_ngcontent-%COMP%]   .setting-card[_ngcontent-%COMP%]{display:inline-block;width:100%;break-inside:avoid}}.block-head[_ngcontent-%COMP%]{margin-bottom:.75rem}.block-head[_ngcontent-%COMP%]   h2[_ngcontent-%COMP%]{margin:0;font-size:1.25rem;font-weight:600}.hint[_ngcontent-%COMP%]{margin:.25rem 0 0;font-size:.875rem;color:var(--%NS%bs-secondary-color)}.index[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.25rem .75rem;align-items:baseline;margin-top:.625rem;font-size:.8125rem}.index-label[_ngcontent-%COMP%]{color:var(--%NS%bs-secondary-color)}.index-link[_ngcontent-%COMP%]{padding:0;color:var(--%NS%bs-link-color);background:none;border:0}.index-link[_ngcontent-%COMP%]:hover{text-decoration:underline}.index-link.index-danger[_ngcontent-%COMP%]{color:var(--%NS%bs-danger-text-emphasis)}.setting-card[_ngcontent-%COMP%]{margin-bottom:.875rem;scroll-margin-top:4.5rem;background-color:var(--%NS%bs-body-bg);border:1px solid var(--%NS%bs-border-color);border-radius:var(--%NS%bs-border-radius-lg)}.setting-card.danger[_ngcontent-%COMP%]{border-color:var(--%NS%bs-danger-border-subtle);border-left:4px solid var(--%NS%bs-danger)}.card-head[_ngcontent-%COMP%]{padding:.875rem 1rem .375rem}.card-head[_ngcontent-%COMP%]   h3[_ngcontent-%COMP%]{margin:0;font-size:1rem;font-weight:600}.card-folded[_ngcontent-%COMP%], .card-foot[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 1rem;align-items:center;justify-content:space-between;padding:.625rem 1rem .75rem;font-size:.875rem}.card-foot[_ngcontent-%COMP%]{border-top:1px solid var(--%NS%bs-border-color-translucent)}.card-foot.card-foot-only[_ngcontent-%COMP%]{border-top:0}.card-foot[_ngcontent-%COMP%]   .btn-link[_ngcontent-%COMP%]{font-size:.875rem}.card-folded[_ngcontent-%COMP%]{color:var(--%NS%bs-danger-text-emphasis)}.sub-group[_ngcontent-%COMP%]{padding:.75rem 1rem .25rem;font-size:.75rem;font-weight:600;color:var(--%NS%bs-secondary-color);text-transform:uppercase;letter-spacing:.03em;border-top:1px solid var(--%NS%bs-border-color-translucent)}.item[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem 1.25rem;align-items:center;justify-content:space-between;padding:.75rem 1rem;border-top:1px solid var(--%NS%bs-border-color-translucent)}.item.changed[_ngcontent-%COMP%]{background-color:var(--%NS%bs-primary-bg-subtle)}.card-head[_ngcontent-%COMP%] + .item[_ngcontent-%COMP%], .sub-group[_ngcontent-%COMP%] + .item[_ngcontent-%COMP%]{border-top:0}.item-text[_ngcontent-%COMP%]{flex:1 1 12rem;min-width:0}.item-label[_ngcontent-%COMP%]{font-size:.9375rem;line-height:1.4}.item-meta[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.25rem .5rem;align-items:center;margin-top:.25rem}.item-meta[_ngcontent-%COMP%]:empty{display:none}.name[_ngcontent-%COMP%]{font-family:var(--%NS%bs-font-monospace);font-size:.75rem;color:var(--%NS%bs-secondary-color)}.range[_ngcontent-%COMP%]{font-size:.75rem;color:var(--%NS%bs-secondary-color)}.tag[_ngcontent-%COMP%]{padding:0 .5rem;font-size:.6875rem;font-weight:600;color:var(--%NS%bs-secondary-color);background-color:var(--%NS%bs-secondary-bg);border-radius:999px}.tag-restart[_ngcontent-%COMP%]{color:var(--%NS%bs-warning-text-emphasis);background-color:var(--%NS%bs-warning-bg-subtle)}.tag-once[_ngcontent-%COMP%]{color:var(--%NS%bs-info-text-emphasis);background-color:var(--%NS%bs-info-bg-subtle)}.item-control[_ngcontent-%COMP%]{display:flex;flex:0 1 auto;flex-direction:column;gap:.25rem;align-items:flex-end;min-width:0;max-width:100%;margin-left:auto}.item-control[_ngcontent-%COMP%]   .form-switch[_ngcontent-%COMP%]{min-height:1.75rem;padding-left:0}.item-control[_ngcontent-%COMP%]   .form-switch[_ngcontent-%COMP%]   .form-check-input[_ngcontent-%COMP%]{width:2.75rem;height:1.5rem;margin:0;cursor:pointer}.item-control[_ngcontent-%COMP%]   .form-select[_ngcontent-%COMP%]{width:16rem;max-width:100%}.item-control[_ngcontent-%COMP%]   .wide[_ngcontent-%COMP%]{width:100%}.number[_ngcontent-%COMP%]{flex-wrap:nowrap;width:auto}.number[_ngcontent-%COMP%]   .form-control[_ngcontent-%COMP%]{width:7.5rem;flex:none;text-align:right}.narrow[_ngcontent-%COMP%]{width:8rem}.default[_ngcontent-%COMP%]{font-size:.75rem;color:var(--%NS%bs-secondary-color);text-align:right}.item-wide[_ngcontent-%COMP%]   .item-text[_ngcontent-%COMP%], .item-wide[_ngcontent-%COMP%]   .item-control[_ngcontent-%COMP%]{flex-basis:100%}.item-wide[_ngcontent-%COMP%]   .item-control[_ngcontent-%COMP%]{align-items:stretch}.item-wide[_ngcontent-%COMP%]   .wide[_ngcontent-%COMP%]{font-size:.875rem}.item-wide[_ngcontent-%COMP%]   .default[_ngcontent-%COMP%]{overflow-wrap:anywhere}.settings-page.with-bar[_ngcontent-%COMP%]{padding-bottom:1rem}.save-bar[_ngcontent-%COMP%]{position:sticky;bottom:var(--%NS%z4d-status-bar-height, 0);z-index:10;margin:0 -1rem;background-color:var(--%NS%bs-body-bg);border-top:1px solid var(--%NS%bs-border-color);box-shadow:0 -.25rem .75rem #00000014}.save-bar-main[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem .75rem;align-items:center;padding:.75rem 1rem}.summary[_ngcontent-%COMP%]{display:flex;flex:1 1 14rem;max-width:100%;flex-direction:column;min-width:0;font-size:.875rem}.bar-actions[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.5rem;justify-content:flex-end;margin-left:auto}.impact[_ngcontent-%COMP%]{font-size:.8125rem;color:var(--%NS%bs-warning-text-emphasis)}.impact.impact-high[_ngcontent-%COMP%]{color:var(--%NS%bs-danger-text-emphasis)}.review-list[_ngcontent-%COMP%]{max-height:40vh;overflow-y:auto;border-bottom:1px solid var(--%NS%bs-border-color-translucent)}.review-item[_ngcontent-%COMP%]{display:flex;flex-wrap:wrap;gap:.25rem 1rem;justify-content:space-between;padding:.5rem 1rem;font-size:.8125rem;overflow-wrap:anywhere}.review-item[_ngcontent-%COMP%] + .review-item[_ngcontent-%COMP%]{border-top:1px solid var(--%NS%bs-border-color-translucent)}.old[_ngcontent-%COMP%]{color:var(--%NS%bs-secondary-color);text-decoration:line-through}`],changeDetection:1})}return o})(),data:{title:`settings`}}];var Tt=(()=>{class o{static ɵfac=function(n){return new(n||o)};static ɵmod=hi({type:o});static ɵinj=Gn({imports:[fy.forChild(De),fy]})}return o})();var on=(()=>{class o{static ɵfac=function(n){return new(n||o)};static ɵmod=hi({type:o});static ɵinj=Gn({imports:[Tt,wR]})}return o})();export{on as SettingsModule};