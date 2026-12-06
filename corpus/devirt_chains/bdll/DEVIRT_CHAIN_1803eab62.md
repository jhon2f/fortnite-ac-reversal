# Devirtualized pseudocode — chain bdll_1803eab62

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803eab62` |
| seed | `0x3b477028563961ec` |
| insns_emulated | `4000` |
| expected_insns | `682` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x181272829` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3290 |
| raw mem_writes | 4393 |
| stmts after lifting | 7683 |
| constant-only writes before fold | 5719 |
| constant-only writes after fold  | 5719 |
| byte-stores coalesced | 462 |
| stmts killed by DCE | 3960 |
| CSE duplicate RHS avoided | 169 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x35949548ed6712c5
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fe938
   rip = 0x18127282c
```

## CSE common sub-expressions

```
    t1 = (v2917 ^ v2915)
    t2 = (v2919 * v2915)
    t3 = (v2930 >> 0x3c)
    t4 = (v2939 >> 0x20)
    t5 = (v2941 >> (zext<64>(extract<7:0>(v2932)) & 0x3f))
    t6 = (v2948 ^ v2926)
    t7 = (v2964 ^ v2962)
    t8 = (v2966 * v2962)
    t9 = (v2977 >> 0x3c)
   t10 = (v2986 >> 0x20)
   t11 = (v2988 >> (zext<64>(extract<7:0>(v2979)) & 0x3f))
   t12 = (v2955 * v2915)
   t13 = (v2995 ^ v2973)
   t14 = (v3006 * v2962)
   t15 = (v3013 ^ v3002)
   t16 = (v3026 ^ v3024)
   t17 = (v3028 * v3024)
   t18 = (v3039 >> 0x3c)
   t19 = (v3048 >> 0x20)
   t20 = (v3050 >> (zext<64>(extract<7:0>(v3041)) & 0x3f))
   t21 = (v3064 + v3017)
   t22 = (v3057 ^ v3035)
   t23 = (v3074 * v3024)
   t24 = (v3081 ^ v3002)
   t25 = (v3092 ^ v3085)
   t26 = (v3103 ^ v3101)
   t27 = (v3105 * v3101)
   t28 = (v3116 >> 0x3c)
   t29 = (v3125 >> 0x20)
   t30 = (v3127 >> (zext<64>(extract<7:0>(v3118)) & 0x3f))
   t31 = (v3134 ^ v3112)
   t32 = (v3141 * v3101)
   t33 = (v3148 ^ v3002)
   t34 = (v3159 ^ v3152)
   t35 = (v3161 | v3094)
   t36 = concat(0x0, ((v3180 == 1) ? 0x1 : 0x0))
   t37 = (v2794 ^ v3184)
   t38 = (v3186 * v3184)
   t39 = (v3197 >> 0x3c)
   t40 = (v3206 >> 0x20)
   t41 = (v3208 >> (zext<64>(extract<7:0>(v3199)) & 0x3f))
   t42 = (v3217 ^ v3193)
   t43 = (v3224 * v3184)
   t44 = (v3231 ^ v3002)
   t45 = concat(0x0, ((v3250 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3256)
   t47 = (v3257 * v3066)
   t48 = (v3279 + v3264)
   t49 = concat(extract<63:8>(v3152), 0x0)
   t50 = (v3664 ^ v2057)
   t51 = zext<?>(v3765)
   t52 = -(v4060)
   t53 = (v4081 - v4058)
   t54 = (v4083 + 0x424a1)
   t55 = (v4264 - v4058)
   t56 = (v4290 - v4099)
   t57 = (v4300 + v4292)
   t58 = (v4590 - v4393)
   t59 = (v4600 + v4592)
   t60 = (v4871 + v4592)
   t61 = (v4894 + v4886)
   t62 = (v4920 + v4912)
   t63 = (v5008 - v3264)
   t64 = (v5023 - v4393)
   t65 = (v5087 + v5079)
   t66 = (v4393 + v3281)
   t67 = (v5121 + v5113)
   t68 = (v4678 - v5154)
   t69 = (v5156 - v5145)
   t70 = (v5172 + v5164)
   t71 = (v5297 - v5154)
   t72 = (v5299 - v5288)
   t73 = (v5315 + v5307)
   t74 = (v5357 - v5355)
   t75 = (v5380 - v5355)
   t76 = (v5403 + v5395)
   t77 = (v5484 ^ v3766)
   t78 = -(v5492)
   t79 = concat(extract<63:8>(v5465), 0x1)
   t80 = (v5611 + v5492)
   t81 = (v5749 + v4271)
   t82 = (v5775 + v5767)
   t83 = (v5805 + v5797)
   t84 = (v5831 + v5823)
   t85 = (v6030 + v5135)
   t86 = (v6176 * v6174)
   t87 = (v6182 >> 0x20)
   t88 = (v6191 >> 0x3c)
   t89 = (v6184 >> (zext<64>(extract<7:0>(v6193)) & 0x3f))
   t90 = (v6178 ^ v6200)
   t91 = (v6230 * v6174)
   t92 = (v6237 ^ v6090)
   t93 = (v6248 * v6241)
   t94 = (v6254 ^ v6250)
   t95 = (v7083 - v7068)
   t96 = (v7087 - v7074)
   t97 = (v7125 + v7117)
   t98 = concat(extract<63:8>(v6510), 0x0)
   t99 = (v7074 + v7068)
  t100 = (v7249 + v7243)
  t101 = (v14222 >> 0x2)
  t102 = zext<?>(v14231)
  t103 = (v14232 * v14214)
  t104 = zext<?>(v14255)
  t105 = zext<?>(v14363)
  t106 = zext<?>(v14366)
  t107 = zext<?>(v14381)
  t108 = zext<?>(v14393)
  t109 = zext<?>(v14405)
  t110 = zext<?>(v14413)
  t111 = zext<?>(v14422)
  t112 = zext<?>(v14442)
  t113 = zext<?>(v14450)
  t114 = zext<?>(v14459)
  t115 = zext<?>(v14468)
  t116 = zext<?>(v14477)
  t117 = zext<?>(v14516)
  t118 = zext<?>(v14519)
  t119 = zext<?>(v14531)
  t120 = zext<?>(v14562)
  t121 = zext<?>(v14565)
  t122 = concat(0x0, (((~(v14596) & ~(v14600)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v14641)
  t124 = zext<?>(v14652)
  t125 = zext<?>(v14678)
  t126 = concat(extract<63:16>(v14701), (extract<15:0>(v14641) + zext<?>(v14695)))
  t127 = zext<?>(v14711)
  t128 = zext<?>(v14720)
  t129 = concat(0x0, (((~(v14737) & ~(v14741)) == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v14752)
  t131 = zext<?>(v14763)
  t132 = zext<?>(v14772)
  t133 = zext<?>(v14783)
  t134 = zext<?>(v14791)
  t135 = zext<?>(v14808)
  t136 = zext<?>(v14816)
  t137 = (v14891 >> 0x14)
  t138 = zext<?>(v14900)
  t139 = zext<?>(v14916)
  t140 = zext<?>(v14947)
  t141 = zext<?>(v14950)
  t142 = concat(0x0, (((~(v14988) & ~(v14992)) == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v14996)
  t144 = zext<?>(v15019)
  t145 = concat(0x0, ((v15034 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v15038)
  t147 = zext<?>(v15041)
  t148 = zext<?>(v15049)
  t149 = zext<?>(v15057)
  t150 = zext<?>(v15060)
  t151 = zext<?>(v15073)
  t152 = zext<?>(v15184)
  t153 = concat(extract<63:16>(v15207), (extract<15:0>(v15060) + zext<?>(v15201)))
  t154 = zext<?>(v15217)
  t155 = zext<?>(v15226)
  t156 = concat(0x0, (((~(v15243) & ~(v15247)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v15251)
  t158 = zext<?>(v15268)
  t159 = concat(extract<63:16>(v15271), (extract<15:0>(v14743) | extract<15:0>(v14720)))
  t160 = concat(0x0, ((v15278 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v15282)
  t162 = zext<?>(v15285)
  t163 = zext<?>(v15293)
  t164 = zext<?>(v15301)
  t165 = zext<?>(v15312)
  t166 = zext<?>(v15321)
  t167 = zext<?>(v15337)
  t168 = zext<?>(v15349)
  t169 = zext<?>(v15357)
  t170 = zext<?>(v15396)
  t171 = zext<?>(v15399)
  t172 = zext<?>(v15434)
  t173 = zext<?>(v15437)
  t174 = concat(extract<63:8>(v15463), extract<7:0>(v15399))
  t175 = zext<?>(v15475)
  t176 = zext<?>(v15485)
  t177 = concat(0x3, (((~(v15497) & ~(v15501)) == 1) ? 0x1 : 0x0))
  t178 = concat(0x0, (((v15034 == 1) ? 0x1 : 0x0) & v15016))
  t179 = zext<?>(v15512)
  t180 = concat(extract<63:8>(v15513), ((((~(v14988) & ~(v14992)) == 1) ? 0x1 : 0x0) | (((v15034 == 1) ? 0x1 : 0x0) & v15016)))
  t181 = zext<?>(v15522)
  t182 = concat(extract<63:8>(v15394), ((v15536 == 1) ? 0x1 : 0x0))
  t183 = concat(extract<63:8>(v15394), (((v15536 == 1) ? 0x1 : 0x0) & ((((~(v14988) & ~(v14992)) == 1) ? 0x1 : 0x0) | (((v15034 == 1) ? 0x1 : 0x0) & v15016))))
  t184 = concat(extract<63:8>(v15394), ((((v15536 == 1) ? 0x1 : 0x0) & ((((~(v14988) & ~(v14992)) == 1) ? 0x1 : 0x0) | (((v15034 == 1) ? 0x1 : 0x0) & v15016))) | (((~(v15497) & ~(v15501)) == 1) ? 0x1 : 0x0)))
  t185 = concat(extract<63:8>(v15394), (((((v15536 == 1) ? 0x1 : 0x0) & ((((~(v14988) & ~(v14992)) == 1) ? 0x1 : 0x0) | (((v15034 == 1) ? 0x1 : 0x0) & v15016))) | (((~(v15497) & ~(v15501)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v15399)))
  t186 = concat(extract<63:8>(v15463), 0x1)
  t187 = concat(extract<63:8>(v15463), 0x0)
  t188 = concat(0x3, (((~(v15639) & ~(v15643)) == 1) ? 0x1 : 0x0))
  t189 = concat(0x0, (((v15278 == 1) ? 0x1 : 0x0) & v14749))
  t190 = zext<?>(v15654)
  t191 = concat(extract<63:8>(v15655), ((((~(v15243) & ~(v15247)) == 1) ? 0x1 : 0x0) | (((v15278 == 1) ? 0x1 : 0x0) & v14749)))
  t192 = concat(extract<63:16>(v15294), (extract<15:0>(v15293) | extract<15:0>(v15226)))
  t193 = concat(extract<63:8>(v15463), ((v15669 == 1) ? 0x1 : 0x0))
  t194 = concat(extract<63:8>(v15463), (((v15669 == 1) ? 0x1 : 0x0) & ((((~(v15243) & ~(v15247)) == 1) ? 0x1 : 0x0) | (((v15278 == 1) ? 0x1 : 0x0) & v14749))))
  t195 = concat(extract<63:8>(v15463), ((((v15669 == 1) ? 0x1 : 0x0) & ((((~(v15243) & ~(v15247)) == 1) ? 0x1 : 0x0) | (((v15278 == 1) ? 0x1 : 0x0) & v14749))) | (((~(v15639) & ~(v15643)) == 1) ? 0x1 : 0x0)))
  t196 = zext<?>(v15695)
  t197 = concat(extract<63:8>(v15696), ((extract<7:0>((v15629 + v15629)) + (((((v15536 == 1) ? 0x1 : 0x0) & ((((~(v14988) & ~(v14992)) == 1) ? 0x1 : 0x0) | (((v15034 == 1) ? 0x1 : 0x0) & v15016))) | (((~(v15497) & ~(v15501)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v15399))) + zext<?>(v15689)))
  t198 = concat(extract<63:8>(v15463), ~(((((v15669 == 1) ? 0x1 : 0x0) & ((((~(v15243) & ~(v15247)) == 1) ? 0x1 : 0x0) | (((v15278 == 1) ? 0x1 : 0x0) & v14749))) | (((~(v15639) & ~(v15643)) == 1) ? 0x1 : 0x0))))
  t199 = concat(extract<63:8>(v15463), (~(((((v15669 == 1) ? 0x1 : 0x0) & ((((~(v15243) & ~(v15247)) == 1) ? 0x1 : 0x0) | (((v15278 == 1) ? 0x1 : 0x0) & v14749))) | (((~(v15639) & ~(v15643)) == 1) ? 0x1 : 0x0))) + ((extract<7:0>((v15629 + v15629)) + (((((v15536 == 1) ? 0x1 : 0x0) & ((((~(v14988) & ~(v14992)) == 1) ? 0x1 : 0x0) | (((v15034 == 1) ? 0x1 : 0x0) & v15016))) | (((~(v15497) & ~(v15501)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v15399))) + zext<?>(v15689))))
  t200 = zext<?>(v15717)
  t201 = zext<?>(v15720)
  t202 = zext<?>(v15732)
  t203 = zext<?>(v15740)
  t204 = (v15942 - v15955)
  t205 = (v15957 + v15978)
  t206 = (v15978 + v7087)
  t207 = (v15935 + v15955)
  t208 = (v16022 + v16030)
  t209 = zext<?>(v16274)
  t210 = zext<?>(v16516)
  t211 = zext<?>(v16526)
  t212 = zext<?>(v16535)
  t213 = zext<?>(v16546)
  t214 = zext<?>(v16859)
  t215 = zext<?>(v16906)
  t216 = zext<?>(v16921)
  t217 = zext<?>(v16936)
  t218 = concat(0x0, (((~(v17844) & ~(v17848)) == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v18242)
  t220 = zext<?>(v18284)
  t221 = zext<?>(v18557)
  t222 = concat(extract<63:16>(v18582), (extract<15:0>(v18242) + zext<?>(v18576)))
  t223 = concat(0x0, (((~(v18603) & ~(v18607)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v18618)
  t225 = zext<?>(v18627)
  t226 = zext<?>(v18646)
  t227 = zext<?>(v18657)
  t228 = zext<?>(v18666)
  t229 = zext<?>(v18677)
  t230 = zext<?>(v18685)
  t231 = zext<?>(v18774)
  t232 = zext<?>(v18789)
  t233 = concat(0x0, (((~(v20356) & ~(v20360)) == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v20364)
  t235 = zext<?>(v20374)
  t236 = concat(0x0, ((v20397 == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v20408)
  t238 = zext<?>(v20411)
  t239 = zext<?>(v20419)
  t240 = zext<?>(v20607)
  t241 = zext<?>(v20815)
  t242 = zext<?>(v20844)
  t243 = zext<?>(v21160)
  t244 = concat(extract<63:16>(v21185), (extract<15:0>(v20815) + zext<?>(v21179)))
  t245 = zext<?>(v21195)
  t246 = zext<?>(v21200)
  t247 = zext<?>(v21208)
  t248 = concat(0x0, ((v21229 == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v21240)
  t250 = zext<?>(v21243)
  t251 = concat(0x0, (((~(v21260) & ~(v21264)) == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v21279)
  t253 = zext<?>(v21287)
  t254 = zext<?>(v21302)
  t255 = zext<?>(v21311)
  t256 = zext<?>(v21319)
  t257 = zext<?>(v21332)
  t258 = zext<?>(v21347)
  t259 = zext<?>(v21356)
  t260 = zext<?>(v21365)
  t261 = zext<?>(v21380)
  t262 = zext<?>(v21388)
  t263 = concat(extract<63:8>(v21381), 0x0)
  t264 = concat(extract<63:8>(v22651), (((~(v22655) & ~(v22659)) == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v22663)
  t266 = concat(extract<63:8>(v22664), (((v20397 == 1) ? 0x1 : 0x0) & v17856))
  t267 = zext<?>(v22673)
  t268 = concat(extract<63:8>(v22674), ((((~(v20356) & ~(v20360)) == 1) ? 0x1 : 0x0) | (((v20397 == 1) ? 0x1 : 0x0) & v17856)))
  t269 = concat(extract<63:8>(v22683), ((v22696 == 1) ? 0x1 : 0x0))
  t270 = concat(extract<63:8>(v22683), (((v22696 == 1) ? 0x1 : 0x0) & ((((~(v20356) & ~(v20360)) == 1) ? 0x1 : 0x0) | (((v20397 == 1) ? 0x1 : 0x0) & v17856))))
  t271 = concat(extract<63:8>(v22683), ((((v22696 == 1) ? 0x1 : 0x0) & ((((~(v20356) & ~(v20360)) == 1) ? 0x1 : 0x0) | (((v20397 == 1) ? 0x1 : 0x0) & v17856))) | (((~(v22655) & ~(v22659)) == 1) ? 0x1 : 0x0)))
  t272 = concat(extract<63:8>(v22674), 0x0)
  t273 = concat(extract<63:8>(v22922), extract<7:0>(v15399))
  t274 = concat(extract<63:8>(v22922), (extract<7:0>(v15399) + ((((v22696 == 1) ? 0x1 : 0x0) & ((((~(v20356) & ~(v20360)) == 1) ? 0x1 : 0x0) | (((v20397 == 1) ? 0x1 : 0x0) & v17856))) | (((~(v22655) & ~(v22659)) == 1) ? 0x1 : 0x0))))
  t275 = zext<?>(v23324)
  t276 = concat(extract<63:8>(v23325), (((v21229 == 1) ? 0x1 : 0x0) & v18615))
  t277 = zext<?>(v23334)
  t278 = concat(extract<63:8>(v23335), ((((~(v21260) & ~(v21264)) == 1) ? 0x1 : 0x0) | (((v21229 == 1) ? 0x1 : 0x0) & v18615)))
  t279 = zext<?>(v23344)
  t280 = zext<?>(v23360)
  t281 = concat(extract<63:8>(v23325), ((v23374 == 1) ? 0x1 : 0x0))
  t282 = concat(extract<63:8>(v23325), (((v23374 == 1) ? 0x1 : 0x0) & ((((~(v21260) & ~(v21264)) == 1) ? 0x1 : 0x0) | (((v21229 == 1) ? 0x1 : 0x0) & v18615))))
  t283 = concat(extract<63:8>(v23335), (((~(v23389) & ~(v23393)) == 1) ? 0x1 : 0x0))
  t284 = concat(extract<63:8>(v23335), ((((~(v23389) & ~(v23393)) == 1) ? 0x1 : 0x0) | (((v23374 == 1) ? 0x1 : 0x0) & ((((~(v21260) & ~(v21264)) == 1) ? 0x1 : 0x0) | (((v21229 == 1) ? 0x1 : 0x0) & v18615)))))
  t285 = zext<?>(v23428)
  t286 = concat(extract<63:8>(v22922), ((extract<7:0>(v15399) + ((((v22696 == 1) ? 0x1 : 0x0) & ((((~(v20356) & ~(v20360)) == 1) ? 0x1 : 0x0) | (((v20397 == 1) ? 0x1 : 0x0) & v17856))) | (((~(v22655) & ~(v22659)) == 1) ? 0x1 : 0x0))) + zext<?>(v23422)))
  t287 = concat(extract<63:8>(v22922), (((extract<7:0>(v15399) + ((((v22696 == 1) ? 0x1 : 0x0) & ((((~(v20356) & ~(v20360)) == 1) ? 0x1 : 0x0) | (((v20397 == 1) ? 0x1 : 0x0) & v17856))) | (((~(v22655) & ~(v22659)) == 1) ? 0x1 : 0x0))) + zext<?>(v23422)) - ((((~(v23389) & ~(v23393)) == 1) ? 0x1 : 0x0) | (((v23374 == 1) ? 0x1 : 0x0) & ((((~(v21260) & ~(v21264)) == 1) ? 0x1 : 0x0) | (((v21229 == 1) ? 0x1 : 0x0) & v18615))))))
  t288 = concat(extract<63:8>(v22922), ((((extract<7:0>(v15399) + ((((v22696 == 1) ? 0x1 : 0x0) & ((((~(v20356) & ~(v20360)) == 1) ? 0x1 : 0x0) | (((v20397 == 1) ? 0x1 : 0x0) & v17856))) | (((~(v22655) & ~(v22659)) == 1) ? 0x1 : 0x0))) + zext<?>(v23422)) - ((((~(v23389) & ~(v23393)) == 1) ? 0x1 : 0x0) | (((v23374 == 1) ? 0x1 : 0x0) & ((((~(v21260) & ~(v21264)) == 1) ? 0x1 : 0x0) | (((v21229 == 1) ? 0x1 : 0x0) & v18615))))) + extract<7:0>((v23405 + v23405))))
  t289 = zext<?>(v23459)
  t290 = concat(extract<63:8>(v22922), (((((extract<7:0>(v15399) + ((((v22696 == 1) ? 0x1 : 0x0) & ((((~(v20356) & ~(v20360)) == 1) ? 0x1 : 0x0) | (((v20397 == 1) ? 0x1 : 0x0) & v17856))) | (((~(v22655) & ~(v22659)) == 1) ? 0x1 : 0x0))) + zext<?>(v23422)) - ((((~(v23389) & ~(v23393)) == 1) ? 0x1 : 0x0) | (((v23374 == 1) ? 0x1 : 0x0) & ((((~(v21260) & ~(v21264)) == 1) ? 0x1 : 0x0) | (((v21229 == 1) ? 0x1 : 0x0) & v18615))))) + extract<7:0>((v23405 + v23405))) + 0x1))
  t291 = zext<?>(v23475)
  t292 = zext<?>(v23478)
  t293 = zext<?>(v23486)
  t294 = (v23522 + v23514)
  t295 = (v23514 + v7087)
  t296 = (v23505 + v7068)
  t297 = (v23572 + v23552)
  t298 = extract<63:56>(v2059)
  t299 = extract<55:48>(v2059)
  t300 = extract<47:40>(v2059)
  t301 = extract<39:32>(v2059)
  t302 = extract<31:24>(v2059)
  t303 = extract<23:16>(v2059)
  t304 = extract<15:8>(v2059)
  t305 = extract<63:56>(v2050)
  t306 = extract<55:48>(v2050)
  t307 = extract<47:40>(v2050)
  t308 = extract<39:32>(v2050)
  t309 = extract<31:24>(v2050)
  t310 = extract<23:16>(v2050)
  t311 = extract<15:8>(v2050)
  t312 = extract<63:56>(v2056)
  t313 = extract<55:48>(v2056)
  t314 = extract<47:40>(v2056)
  t315 = extract<39:32>(v2056)
  t316 = extract<31:24>(v2056)
  t317 = extract<23:16>(v2056)
  t318 = extract<15:8>(v2056)
  t319 = extract<63:56>(v2048)
  t320 = extract<55:48>(v2048)
  t321 = extract<47:40>(v2048)
  t322 = extract<39:32>(v2048)
  t323 = extract<31:24>(v2048)
  t324 = extract<23:16>(v2048)
  t325 = extract<15:8>(v2048)
  t326 = extract<63:56>(v2049)
  t327 = extract<55:48>(v2049)
  t328 = extract<47:40>(v2049)
  t329 = extract<39:32>(v2049)
  t330 = extract<31:24>(v2049)
  t331 = extract<23:16>(v2049)
  t332 = extract<15:8>(v2049)
  t333 = extract<63:56>(v2055)
  t334 = extract<55:48>(v2055)
  t335 = extract<47:40>(v2055)
  t336 = extract<39:32>(v2055)
  t337 = extract<31:24>(v2055)
  t338 = extract<23:16>(v2055)
  t339 = extract<15:8>(v2055)
  t340 = extract<63:56>(v2054)
  t341 = extract<55:48>(v2054)
  t342 = extract<47:40>(v2054)
  t343 = extract<39:32>(v2054)
  t344 = extract<31:24>(v2054)
  t345 = extract<23:16>(v2054)
  t346 = extract<15:8>(v2054)
  t347 = extract<63:56>(v2051)
  t348 = extract<55:48>(v2051)
  t349 = extract<47:40>(v2051)
  t350 = extract<39:32>(v2051)
  t351 = extract<31:24>(v2051)
  t352 = extract<23:16>(v2051)
  t353 = extract<15:8>(v2051)
  t354 = extract<63:56>(v2247)
  t355 = extract<55:48>(v2247)
  t356 = extract<47:40>(v2247)
  t357 = extract<39:32>(v2247)
  t358 = extract<31:24>(v2247)
  t359 = extract<23:16>(v2247)
  t360 = extract<15:8>(v2247)
  t361 = extract<63:56>(v2058)
  t362 = extract<55:48>(v2058)
  t363 = extract<47:40>(v2058)
  t364 = extract<39:32>(v2058)
  t365 = extract<31:24>(v2058)
  t366 = extract<23:16>(v2058)
  t367 = extract<15:8>(v2058)
  t368 = extract<63:56>(v2053)
  t369 = extract<55:48>(v2053)
  t370 = extract<47:40>(v2053)
  t371 = extract<39:32>(v2053)
  t372 = extract<31:24>(v2053)
  t373 = extract<23:16>(v2053)
  t374 = extract<15:8>(v2053)
  t375 = extract<63:56>(v2057)
  t376 = extract<55:48>(v2057)
  t377 = extract<47:40>(v2057)
  t378 = extract<39:32>(v2057)
  t379 = extract<31:24>(v2057)
  t380 = extract<23:16>(v2057)
  t381 = extract<15:8>(v2057)
  t382 = (v3235 - v3242)
  t383 = (extract<31:0>(v3254) & extract<31:0>(v3182))
  t384 = extract<63:56>(v3264)
  t385 = extract<55:48>(v3264)
  t386 = extract<47:40>(v3264)
  t387 = extract<39:32>(v3264)
  t388 = extract<31:24>(v3264)
  t389 = extract<23:16>(v3264)
  t390 = extract<15:8>(v3264)
  t391 = extract<63:56>(v3281)
  t392 = extract<55:48>(v3281)
  t393 = extract<47:40>(v3281)
  t394 = extract<39:32>(v3281)
  t395 = extract<31:24>(v3281)
  t396 = extract<23:16>(v3281)
  t397 = extract<15:8>(v3281)
  t398 = extract<63:56>(v3672)
  t399 = extract<55:48>(v3672)
  t400 = extract<47:40>(v3672)
  t401 = extract<39:32>(v3672)
  t402 = extract<31:24>(v3672)
  t403 = extract<23:16>(v3672)
  t404 = extract<15:8>(v3672)
  t405 = (0xe4d3390b * extract<31:0>(v2247))
  t406 = extract<63:56>(v3766)
  t407 = extract<55:48>(v3766)
  t408 = extract<47:40>(v3766)
  t409 = extract<39:32>(v3766)
  t410 = extract<31:24>(v3765)
  t411 = extract<23:16>(v3765)
  t412 = extract<15:8>(v3765)
  t413 = extract<63:56>(v4062)
  t414 = extract<55:48>(v4062)
  t415 = extract<47:40>(v4062)
  t416 = extract<39:32>(v4062)
  t417 = extract<31:24>(v4062)
  t418 = extract<23:16>(v4062)
  t419 = extract<15:8>(v4062)
  t420 = extract<63:56>(v4271)
  t421 = extract<55:48>(v4271)
  t422 = extract<47:40>(v4271)
  t423 = extract<39:32>(v4271)
  t424 = extract<31:24>(v4271)
  t425 = extract<23:16>(v4271)
  t426 = extract<15:8>(v4271)
  t427 = extract<63:56>(v4693)
  t428 = extract<55:48>(v4693)
  t429 = extract<47:40>(v4693)
  t430 = extract<39:32>(v4693)
  t431 = extract<31:24>(v4693)
  t432 = extract<23:16>(v4693)
  t433 = extract<15:8>(v4693)
  t434 = extract<63:56>(v4706)
  t435 = extract<55:48>(v4706)
  t436 = extract<47:40>(v4706)
  t437 = extract<39:32>(v4706)
  t438 = extract<31:24>(v4706)
  t439 = extract<23:16>(v4706)
  t440 = extract<15:8>(v4706)
  t441 = extract<63:56>(v5135)
  t442 = extract<55:48>(v5135)
  t443 = extract<47:40>(v5135)
  t444 = extract<39:32>(v5135)
  t445 = extract<31:24>(v5135)
  t446 = extract<23:16>(v5135)
  t447 = extract<15:8>(v5135)
  t448 = extract<63:56>(v5465)
  t449 = extract<55:48>(v5465)
  t450 = extract<47:40>(v5465)
  t451 = extract<39:32>(v5465)
  t452 = extract<31:24>(v5465)
  t453 = extract<23:16>(v5465)
  t454 = extract<15:8>(v5465)
  t455 = extract<63:56>(v5615)
  t456 = extract<55:48>(v5615)
  t457 = extract<47:40>(v5615)
  t458 = extract<39:32>(v5615)
  t459 = extract<31:24>(v5615)
  t460 = extract<23:16>(v5615)
  t461 = extract<15:8>(v5615)
  t462 = extract<63:56>(v5845)
  t463 = extract<55:48>(v5845)
  t464 = extract<47:40>(v5845)
  t465 = extract<39:32>(v5845)
  t466 = extract<31:24>(v5845)
  t467 = extract<23:16>(v5845)
  t468 = extract<15:8>(v5845)
  t469 = extract<63:56>(v6116)
  t470 = extract<55:48>(v6116)
  t471 = extract<47:40>(v6116)
  t472 = extract<39:32>(v6116)
  t473 = extract<31:24>(v6116)
  t474 = extract<23:16>(v6116)
  t475 = extract<15:8>(v6116)
  t476 = extract<63:56>(v6256)
  t477 = extract<55:48>(v6256)
  t478 = extract<47:40>(v6256)
  t479 = extract<39:32>(v6256)
  t480 = extract<31:24>(v6256)
  t481 = extract<23:16>(v6256)
  t482 = extract<15:8>(v6256)
  t483 = extract<63:56>(v6074)
  t484 = extract<55:48>(v6074)
  t485 = extract<47:40>(v6074)
  t486 = extract<39:32>(v6074)
  t487 = extract<31:24>(v6074)
  t488 = extract<23:16>(v6074)
  t489 = extract<15:8>(v6074)
  t490 = extract<63:56>(v6108)
  t491 = extract<55:48>(v6108)
  t492 = extract<47:40>(v6108)
  t493 = extract<39:32>(v6108)
  t494 = extract<31:24>(v6108)
  t495 = extract<23:16>(v6108)
  t496 = extract<15:8>(v6108)
  t497 = extract<63:56>(v6200)
  t498 = extract<55:48>(v6200)
  t499 = extract<47:40>(v6200)
  t500 = extract<39:32>(v6200)
  t501 = extract<31:24>(v6200)
  t502 = extract<23:16>(v6200)
  t503 = extract<15:8>(v6200)
  t504 = extract<63:56>(v6096)
  t505 = extract<55:48>(v6096)
  t506 = extract<47:40>(v6096)
  t507 = extract<39:32>(v6096)
  t508 = extract<31:24>(v6096)
  t509 = extract<23:16>(v6096)
  t510 = extract<15:8>(v6096)
  t511 = extract<63:56>(v6100)
  t512 = extract<55:48>(v6100)
  t513 = extract<47:40>(v6100)
  t514 = extract<39:32>(v6100)
  t515 = extract<31:24>(v6100)
  t516 = extract<23:16>(v6100)
  t517 = extract<15:8>(v6100)
  t518 = extract<63:56>(v6510)
  t519 = extract<55:48>(v6510)
  t520 = extract<47:40>(v6510)
  t521 = extract<39:32>(v6510)
  t522 = extract<31:24>(v6510)
  t523 = extract<23:16>(v6510)
  t524 = extract<15:8>(v6510)
  t525 = extract<63:56>(v6120)
  t526 = extract<55:48>(v6120)
  t527 = extract<47:40>(v6120)
  t528 = extract<39:32>(v6120)
  t529 = extract<31:24>(v6120)
  t530 = extract<23:16>(v6120)
  t531 = extract<15:8>(v6120)
  t532 = extract<63:56>(v6130)
  t533 = extract<55:48>(v6130)
  t534 = extract<47:40>(v6130)
  t535 = extract<39:32>(v6130)
  t536 = extract<31:24>(v6130)
  t537 = extract<23:16>(v6130)
  t538 = extract<15:8>(v6130)
  t539 = extract<63:56>(v7068)
  t540 = extract<55:48>(v7068)
  t541 = extract<47:40>(v7068)
  t542 = extract<39:32>(v7068)
  t543 = extract<31:24>(v7068)
  t544 = extract<23:16>(v7068)
  t545 = extract<15:8>(v7068)
  t546 = extract<63:56>(v7087)
  t547 = extract<55:48>(v7087)
  t548 = extract<47:40>(v7087)
  t549 = extract<39:32>(v7087)
  t550 = extract<31:24>(v7087)
  t551 = extract<23:16>(v7087)
  t552 = extract<15:8>(v7087)
  t553 = extract<63:56>(v7276)
  t554 = extract<55:48>(v7276)
  t555 = extract<47:40>(v7276)
  t556 = extract<39:32>(v7276)
  t557 = extract<31:24>(v7276)
  t558 = extract<23:16>(v7276)
  t559 = extract<15:8>(v7276)
  t560 = extract<63:56>(v7341)
  t561 = extract<55:48>(v7341)
  t562 = extract<47:40>(v7341)
  t563 = extract<39:32>(v7341)
  t564 = extract<31:24>(v7341)
  t565 = extract<23:16>(v7341)
  t566 = extract<15:8>(v7341)
  t567 = extract<31:0>(v14224)
  t568 = extract<31:0>(v14234)
  t569 = extract<31:24>(v14234)
  t570 = extract<23:16>(v14234)
  t571 = extract<15:8>(v14234)
  t572 = extract<7:0>(v14234)
  t573 = extract<31:0>(v14258)
  t574 = (v14363 & 0x3ff)
  t575 = extract<31:24>(v14366)
  t576 = extract<23:16>(v14366)
  t577 = extract<15:8>(v14366)
  t578 = (v14255 & 0x3ff)
  t579 = (v14255 & 0x4)
  t580 = (v14405 + v14405)
  t581 = (v14255 + 0x4)
  t582 = extract<63:56>(v14389)
  t583 = extract<55:48>(v14389)
  t584 = extract<47:40>(v14389)
  t585 = extract<39:32>(v14389)
  t586 = (v14422 & 0x3ff)
  t587 = -(v14413)
  t588 = (v14255 + v14450)
  t589 = (v14459 + 0x4)
  t590 = (v14468 & 0x3ff)
  t591 = (v14516 >> 0xa)
  t592 = (v14519 & 0x3ff)
  t593 = extract<31:24>(v14531)
  t594 = extract<23:16>(v14531)
  t595 = extract<15:8>(v14531)
  t596 = extract<7:0>(v14531)
  t597 = (v14562 >> 0x9)
  t598 = extract<31:24>(v14565)
  t599 = extract<23:16>(v14565)
  t600 = extract<15:8>(v14565)
  t601 = extract<7:0>(v14565)
  t602 = -(extract<15:0>(v14381))
  t603 = extract<63:56>(v14529)
  t604 = extract<55:48>(v14529)
  t605 = extract<47:40>(v14529)
  t606 = extract<39:32>(v14529)
  t607 = extract<31:24>(v14519)
  t608 = extract<23:16>(v14519)
  t609 = extract<15:8>(v14519)
  t610 = (v14519 + extract<31:0>(v14602))
  t611 = (v14641 & 0x3ff)
  t612 = extract<31:24>(v14678)
  t613 = extract<23:16>(v14678)
  t614 = extract<15:8>(v14678)
  t615 = (extract<15:0>(v14442) - extract<15:0>(v14393))
  t616 = (v14641 + v14641)
  t617 = (v14711 & 0x52)
  t618 = (extract<15:0>(v14477) - extract<15:0>(v14442))
  t619 = extract<31:0>(v14743)
  t620 = (extract<31:0>(v14703) + 0x29)
  t621 = (v14752 - extract<31:0>(v14743))
  t622 = (v14763 - v14720)
  t623 = (v14772 << 0xa)
  t624 = (v14783 | v14477)
  t625 = extract<31:24>(v14791)
  t626 = extract<23:16>(v14791)
  t627 = extract<15:8>(v14791)
  t628 = extract<7:0>(v14791)
  t629 = (v14752 & 0x3ff)
  t630 = (v14772 & 0x3ff)
  t631 = extract<31:24>(v14816)
  t632 = extract<23:16>(v14816)
  t633 = extract<15:8>(v14816)
  t634 = extract<63:56>(v14258)
  t635 = extract<55:48>(v14258)
  t636 = extract<47:40>(v14258)
  t637 = extract<39:32>(v14258)
  t638 = extract<31:24>(v14258)
  t639 = extract<23:16>(v14258)
  t640 = extract<15:8>(v14258)
  t641 = extract<31:0>(v14893)
  t642 = extract<63:56>(v14893)
  t643 = extract<55:48>(v14893)
  t644 = extract<47:40>(v14893)
  t645 = extract<39:32>(v14893)
  t646 = extract<31:24>(v14893)
  t647 = extract<23:16>(v14893)
  t648 = extract<15:8>(v14893)
  t649 = (v14900 & 0x3ff)
  t650 = extract<31:24>(v14916)
  t651 = extract<23:16>(v14916)
  t652 = extract<15:8>(v14916)
  t653 = extract<7:0>(v14916)
  t654 = (v14947 >> 0x13)
  t655 = extract<31:24>(v14950)
  t656 = extract<23:16>(v14950)
  t657 = extract<15:8>(v14950)
  t658 = extract<7:0>(v14950)
  t659 = -(extract<15:0>(v14652))
  t660 = extract<31:0>(v14994)
  t661 = extract<31:0>((v14529 + v14602))
  t662 = (v15019 & 0x3ff)
  t663 = extract<31:0>(v15036)
  t664 = (v15038 & extract<31:0>(v15006))
  t665 = (v15041 | v14996)
  t666 = extract<31:0>(v14903)
  t667 = (v15057 + v15049)
  t668 = (v15060 & 0x3ff)
  t669 = extract<31:24>(v15073)
  t670 = extract<23:16>(v15073)
  t671 = extract<15:8>(v15073)
  t672 = extract<31:24>(v15184)
  t673 = extract<23:16>(v15184)
  t674 = extract<15:8>(v15184)
  t675 = (extract<15:0>(v14808) - extract<15:0>(v14678))
  t676 = (v15060 + v15060)
  t677 = (v15217 & 0x48)
  t678 = (extract<15:0>(v14816) - extract<15:0>(v14808))
  t679 = extract<31:0>(v15249)
  t680 = extract<31:0>(v15280)
  t681 = (v15282 & v15268)
  t682 = (v15285 | v15251)
  t683 = (extract<31:0>(v15209) + 0x24)
  t684 = (v15301 - v15226)
  t685 = (v15312 - v15293)
  t686 = extract<31:24>(v15321)
  t687 = extract<23:16>(v15321)
  t688 = extract<15:8>(v15321)
  t689 = (v15321 << 0x14)
  t690 = (v14791 & 0xfffff)
  t691 = (v15349 | v15337)
  t692 = extract<31:24>(v15357)
  t693 = extract<23:16>(v15357)
  t694 = extract<15:8>(v15357)
  t695 = extract<7:0>(v15357)
  t696 = extract<31:0>(v15394)
  t697 = (v15396 >> 0x1e)
  t698 = extract<63:56>(v15400)
  t699 = extract<55:48>(v15400)
  t700 = extract<47:40>(v15400)
  t701 = extract<39:32>(v15400)
  t702 = extract<31:24>(v15399)
  t703 = extract<23:16>(v15399)
  t704 = extract<15:8>(v15399)
  t705 = (v15434 >> 0x1d)
  t706 = extract<31:24>(v15437)
  t707 = extract<23:16>(v15437)
  t708 = extract<15:8>(v15437)
  t709 = extract<7:0>(v15437)
  t710 = (v15301 & 0x3ff)
  t711 = (v15321 & 0x3ff)
  t712 = -(extract<15:0>(v15073))
  t713 = (v15049 + extract<31:0>(v14893))
  t714 = (v15522 & 0x3ff)
  t715 = (extract<15:0>(v15485) - extract<15:0>(v15475))
  t716 = (extract<15:0>(v15475) - extract<15:0>(v15184))
  t717 = extract<31:0>((v15629 + v15629))
  t718 = (~(((((v15669 == 1) ? 0x1 : 0x0) & ((((~(v15243) & ~(v15247)) == 1) ? 0x1 : 0x0) | (((v15278 == 1) ? 0x1 : 0x0) & v14749))) | (((~(v15639) & ~(v15643)) == 1) ? 0x1 : 0x0))) + ((extract<7:0>((v15629 + v15629)) + (((((v15536 == 1) ? 0x1 : 0x0) & ((((~(v14988) & ~(v14992)) == 1) ? 0x1 : 0x0) | (((v15034 == 1) ? 0x1 : 0x0) & v15016))) | (((~(v15497) & ~(v15501)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v15399))) + zext<?>(v15689)))
  t719 = zext<?>(v15716)
  t720 = (v15717 << 0x1e)
  t721 = (v15357 & 0x3fffffff)
  t722 = (v15732 | v15720)
  t723 = extract<31:24>(v15740)
  t724 = extract<23:16>(v15740)
  t725 = extract<15:8>(v15740)
  t726 = extract<7:0>(v15740)
  t727 = extract<63:56>(v15957)
  t728 = extract<55:48>(v15957)
  t729 = extract<47:40>(v15957)
  t730 = extract<39:32>(v15957)
  t731 = extract<31:24>(v15957)
  t732 = extract<23:16>(v15957)
  t733 = extract<15:8>(v15957)
  t734 = extract<63:56>(v16034)
  t735 = extract<55:48>(v16034)
  t736 = extract<47:40>(v16034)
  t737 = extract<39:32>(v16034)
  t738 = extract<31:24>(v16034)
  t739 = extract<23:16>(v16034)
  t740 = extract<15:8>(v16034)
  t741 = extract<31:0>(v16272)
  t742 = (v16274 & 0xc7)
  t743 = (v16274 + 0xc7)
  t744 = (v16516 + v16516)
  t745 = (v16526 - v16535)
  t746 = (v16274 & 0x3ff)
  t747 = extract<31:24>(v16859)
  t748 = extract<23:16>(v16859)
  t749 = extract<15:8>(v16859)
  t750 = extract<7:0>(v16859)
  t751 = extract<31:24>(v16906)
  t752 = extract<23:16>(v16906)
  t753 = extract<15:8>(v16906)
  t754 = (v16526 & 0x3ff)
  t755 = extract<31:24>(v16921)
  t756 = extract<23:16>(v16921)
  t757 = extract<15:8>(v16921)
  t758 = extract<7:0>(v16921)
  t759 = (v16546 & 0x3ff)
  t760 = extract<31:24>(v16936)
  t761 = extract<23:16>(v16936)
  t762 = extract<15:8>(v16936)
  t763 = extract<7:0>(v16936)
  t764 = (extract<15:0>(v14366) - extract<15:0>(v16859))
  t765 = extract<31:0>(v17850)
  t766 = (v14519 + extract<31:0>(v17850))
  t767 = extract<63:56>(v18261)
  t768 = extract<55:48>(v18261)
  t769 = extract<47:40>(v18261)
  t770 = extract<39:32>(v18261)
  t771 = extract<31:24>(v18242)
  t772 = extract<23:16>(v18242)
  t773 = extract<15:8>(v18242)
  t774 = (v18242 & 0x3ff)
  t775 = extract<31:24>(v18284)
  t776 = extract<23:16>(v18284)
  t777 = extract<15:8>(v18284)
  t778 = extract<7:0>(v18284)
  t779 = extract<31:24>(v18557)
  t780 = extract<23:16>(v18557)
  t781 = extract<15:8>(v18557)
  t782 = (extract<15:0>(v16921) - extract<15:0>(v16906))
  t783 = (extract<15:0>(v16936) - extract<15:0>(v16921))
  t784 = (((~(v18603) & ~(v18607)) == 1) ? 0x1 : 0x0)
  t785 = extract<31:0>(v18609)
  t786 = (v18242 + v18242)
  t787 = (v18618 & 0x2c8)
  t788 = extract<63:56>(v18628)
  t789 = extract<55:48>(v18628)
  t790 = extract<47:40>(v18628)
  t791 = extract<39:32>(v18628)
  t792 = extract<31:24>(v18627)
  t793 = extract<23:16>(v18627)
  t794 = extract<15:8>(v18627)
  t795 = (extract<31:0>(v18584) + 0x164)
  t796 = (v18646 - extract<31:0>(v18609))
  t797 = (v18657 - v18627)
  t798 = (v18666 << 0xa)
  t799 = (v18677 | v16936)
  t800 = extract<31:24>(v18685)
  t801 = extract<23:16>(v18685)
  t802 = extract<15:8>(v18685)
  t803 = (v18646 & 0x3ff)
  t804 = extract<31:24>(v18774)
  t805 = extract<23:16>(v18774)
  t806 = extract<15:8>(v18774)
  t807 = extract<7:0>(v18774)
  t808 = (v18666 & 0x3ff)
  t809 = extract<31:24>(v18789)
  t810 = extract<23:16>(v18789)
  t811 = extract<15:8>(v18789)
  t812 = extract<7:0>(v18789)
  t813 = (extract<15:0>(v14531) - extract<15:0>(v18284))
  t814 = extract<31:0>(v20362)
  t815 = (((~(v20356) & ~(v20360)) == 1) ? 0x1 : 0x0)
  t816 = (v20374 & 0x3ff)
  t817 = ((v20397 == 1) ? 0x1 : 0x0)
  t818 = extract<31:0>(v20399)
  t819 = (v20408 & v20374)
  t820 = (v20411 | v20364)
  t821 = extract<31:24>(v20419)
  t822 = extract<23:16>(v20419)
  t823 = extract<15:8>(v20419)
  t824 = extract<7:0>(v20419)
  t825 = extract<31:0>(v20605)
  t826 = (v20607 + v20419)
  t827 = (v20815 & 0x3ff)
  t828 = extract<31:24>(v20844)
  t829 = extract<23:16>(v20844)
  t830 = extract<15:8>(v20844)
  t831 = extract<7:0>(v20844)
  t832 = extract<31:24>(v21160)
  t833 = extract<23:16>(v21160)
  t834 = extract<15:8>(v21160)
  t835 = (extract<15:0>(v18774) - extract<15:0>(v18557))
  t836 = (v18627 | v21195)
  t837 = -(v21200)
  t838 = (v21208 & 0x3ff)
  t839 = extract<31:0>(v21231)
  t840 = (v21240 & v21195)
  t841 = (extract<15:0>(v18789) - extract<15:0>(v18774))
  t842 = extract<31:0>(v21266)
  t843 = (v18685 & 0xfffff)
  t844 = (v21243 | extract<31:0>(v21266))
  t845 = extract<31:24>(v21287)
  t846 = extract<23:16>(v21287)
  t847 = extract<15:8>(v21287)
  t848 = (v20815 + v20815)
  t849 = (v21302 & 0x2e8)
  t850 = (extract<31:0>(v21187) + 0x174)
  t851 = (v21319 & 0x3ff)
  t852 = extract<31:24>(v21332)
  t853 = extract<23:16>(v21332)
  t854 = extract<15:8>(v21332)
  t855 = (v21319 - v21287)
  t856 = (v21347 - v21311)
  t857 = (0x3ff & v21356)
  t858 = extract<31:24>(v21365)
  t859 = extract<23:16>(v21365)
  t860 = extract<15:8>(v21365)
  t861 = extract<7:0>(v21365)
  t862 = (v21356 << 0x14)
  t863 = (v21279 | v21380)
  t864 = extract<31:24>(v21388)
  t865 = extract<23:16>(v21388)
  t866 = extract<15:8>(v21388)
  t867 = (extract<15:0>(v14916) - extract<15:0>(v20844))
  t868 = (v20419 & 0x3ff)
  t869 = (v21311 + v21287)
  t870 = -(v23344)
  t871 = (v23360 & 0x3ff)
  t872 = (extract<15:0>(v21365) - extract<15:0>(v21332))
  t873 = (extract<15:0>(v21332) - extract<15:0>(v21160))
  t874 = extract<31:0>((v23405 + v23405))
  t875 = (v21388 & 0x3fffffff)
  t876 = (((((extract<7:0>(v15399) + ((((v22696 == 1) ? 0x1 : 0x0) & ((((~(v20356) & ~(v20360)) == 1) ? 0x1 : 0x0) | (((v20397 == 1) ? 0x1 : 0x0) & v17856))) | (((~(v22655) & ~(v22659)) == 1) ? 0x1 : 0x0))) + zext<?>(v23422)) - ((((~(v23389) & ~(v23393)) == 1) ? 0x1 : 0x0) | (((v23374 == 1) ? 0x1 : 0x0) & ((((~(v21260) & ~(v21264)) == 1) ? 0x1 : 0x0) | (((v21229 == 1) ? 0x1 : 0x0) & v18615))))) + extract<7:0>((v23405 + v23405))) + 0x1)
  t877 = zext<?>(v23474)
  t878 = (v23475 << 0x1e)
  t879 = (v23459 | v23478)
  t880 = extract<31:24>(v23486)
  t881 = extract<23:16>(v23486)
  t882 = extract<15:8>(v23486)
  t883 = extract<63:56>(v23639)
  t884 = extract<55:48>(v23639)
  t885 = extract<47:40>(v23639)
  t886 = extract<39:32>(v23639)
  t887 = extract<31:24>(v23639)
  t888 = extract<23:16>(v23639)
  t889 = extract<15:8>(v23639)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ba2f9b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b01b86: mov rbp, rsp
    rbp = v2770;

    // 0x180b01b90: mov r15, r12
    r15 = v2673;

    // 0x180b01b93: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180b01b9b: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180b01bf3: imul rdi, r12
    rdi = v2860;

    // 0x180b01c1a: mov r8, rax
    r8 = v2794;

    // 0x180b01c1d: xor r8, rdi
    r8 = t1;

    // 0x180b01c20: imul r8, rdi
    r8 = t2;

    // 0x180b01c24: mov rcx, r8
    rcx = v2926;

    // 0x180b01c27: shr rcx, 0x3c
    rcx = t3;

    // 0x180b01c2b: mov rdx, r8
    rdx = v2926;

    // 0x180b01c2e: shr rdx, 0x20
    rdx = t4;

    // 0x180b01c32: shr rdx, cl
    rdx = t5;

    // 0x180b01c35: xor rdx, r8
    rdx = t6;

    // 0x180b01c42: mov r10, rax
    r10 = v2794;

    // 0x180b01c45: xor r10, r9
    r10 = t7;

    // 0x180b01c48: imul r10, r9
    r10 = t8;

    // 0x180b01c4c: mov rcx, r10
    rcx = v2973;

    // 0x180b01c4f: shr rcx, 0x3c
    rcx = t9;

    // 0x180b01c53: mov r8, r10
    r8 = v2973;

    // 0x180b01c56: shr r8, 0x20
    r8 = t10;

    // 0x180b01c5a: shr r8, cl
    r8 = t11;

    // 0x180b01c5d: imul rdx, rdi
    rdx = t12;

    // 0x180b01c61: xor r8, r10
    r8 = t13;

    // 0x180b01c64: imul r8, r9
    r8 = t14;

    // 0x180b01c68: xor r8, rdx
    r8 = t15;

    // 0x180b01c75: mov r10, rax
    r10 = v2794;

    // 0x180b01c78: xor r10, r9
    r10 = t16;

    // 0x180b01c7b: imul r10, r9
    r10 = t17;

    // 0x180b01c7f: mov rcx, r10
    rcx = v3035;

    // 0x180b01c82: shr rcx, 0x3c
    rcx = t18;

    // 0x180b01c86: mov r11, r10
    r11 = v3035;

    // 0x180b01c89: shr r11, 0x20
    r11 = t19;

    // 0x180b01c8d: shr r11, cl
    r11 = t20;

    // 0x180b01c9a: add rdi, r8
    rdi = t21;

    // 0x180b01c9d: xor r11, r10
    r11 = t22;

    // 0x180b01ca0: imul r11, r9
    r11 = t23;

    // 0x180b01ca4: xor r11, rdx
    r11 = t24;

    // 0x180b01cb1: xor r8, r11
    r8 = t25;

    // 0x180b01cbe: mov r10, rax
    r10 = v2794;

    // 0x180b01cc1: xor r10, r9
    r10 = t26;

    // 0x180b01cc4: imul r10, r9
    r10 = t27;

    // 0x180b01cc8: mov rcx, r10
    rcx = v3112;

    // 0x180b01ccb: shr rcx, 0x3c
    rcx = t28;

    // 0x180b01ccf: mov r11, r10
    r11 = v3112;

    // 0x180b01cd2: shr r11, 0x20
    r11 = t29;

    // 0x180b01cd6: shr r11, cl
    r11 = t30;

    // 0x180b01cd9: xor r11, r10
    r11 = t31;

    // 0x180b01cdc: imul r11, r9
    r11 = t32;

    // 0x180b01ce0: xor r11, rdx
    r11 = t33;

    // 0x180b01ced: xor rcx, r11
    rcx = t34;

    // 0x180b01cf2: or rcx, r8
    rcx = t35;

    // 0x180b01cf5: sete bl
    rbx = t36;

    // 0x180b01d02: xor rax, r8
    rax = t37;

    // 0x180b01d05: imul rax, r8
    rax = t38;

    // 0x180b01d09: mov rcx, rax
    rcx = v3193;

    // 0x180b01d0c: shr rcx, 0x3c
    rcx = t39;

    // 0x180b01d10: mov r9, rax
    r9 = v3193;

    // 0x180b01d13: shr r9, 0x20
    r9 = t40;

    // 0x180b01d17: mov r13, qword ptr [r15 + 0x170]
    r13 = v2411;

    // 0x180b01d1e: shr r9, cl
    r9 = t41;

    // 0x180b01d21: xor r9, rax
    r9 = t42;

    // 0x180b01d24: imul r9, r8
    r9 = t43;

    // 0x180b01d28: xor r9, rdx
    r9 = t44;

    // 0x180b01d3d: sete cl
    rcx = t45;

    // 0x180b01d40: and ecx, ebx
    rcx = t46;

    // 0x180b01d42: imul rcx, rdi
    rcx = t47;

    // 0x180b01d4a: mov rax, qword ptr [r15]
    rax = v2710;

    // 0x180b01d4d: add rax, rcx
    rax = t48;

    // 0x180b01d6c: seta r11b
    r11 = t49;

    // 0x180b01d8e: mov rdi, r13
    rdi = v3215;

    // 0x180b01d91: xor rdi, rdx
    rdi = v3341;

    // 0x180b01d98: mov rcx, rdi
    rcx = v3352;

    // 0x180b01d9f: mov r8, rdi
    r8 = v3352;

    // 0x180b01dac: mov r10, r8
    r10 = v3381;

    // 0x180b01db9: mov r8, r13
    r8 = v3215;

    // 0x180b01dbc: xor r8, rdi
    r8 = v3390;

    // 0x180b01dc3: mov rcx, r8
    rcx = v3401;

    // 0x180b01dca: mov r9, r8
    r9 = v3401;

    // 0x180b01e04: mov rdi, r13
    rdi = v3215;

    // 0x180b01e07: xor rdi, rdx
    rdi = v3480;

    // 0x180b01e0e: mov rcx, rdi
    rcx = v3491;

    // 0x180b01e15: mov r8, rdi
    r8 = v3491;

    // 0x180b01e4d: mov rdi, r13
    rdi = v3215;

    // 0x180b01e50: xor rdi, rdx
    rdi = v3565;

    // 0x180b01e57: mov rcx, rdi
    rcx = v3576;

    // 0x180b01e5e: mov r8, rdi
    r8 = v3576;

    // 0x180b01ea5: xor rdi, qword ptr [r15 + 0x178]
    rdi = t50;

    // 0x180b01ec7: or rcx, rax
    rcx = v3699;

    // 0x180b01ed4: imul rax, rcx
    rax = v3736;

    // 0x180b01ee2: imul rdx, rcx
    rdx = v3742;

    // 0x180b01ef5: imul ecx, dword ptr [r15 + 0xf0]
    rcx = t51;

    // 0x180b01f15: mov r10, rcx
    r10 = v3794;

    // 0x180b01f3d: mov rdi, r13
    rdi = v3215;

    // 0x180b01f40: xor rdi, rdx
    rdi = v3836;

    // 0x180b01f47: mov rcx, rdi
    rcx = v3847;

    // 0x180b01f4e: mov rax, rdi
    rax = v3847;

    // 0x180b01f65: mov r9, r13
    r9 = v3215;

    // 0x180b01f68: xor r9, r8
    r9 = v3883;

    // 0x180b01f6f: mov rcx, r9
    rcx = v3894;

    // 0x180b01f76: mov rdi, r9
    rdi = v3894;

    // 0x180b01f98: mov r8, r13
    r8 = v3215;

    // 0x180b01f9b: xor r8, rdx
    r8 = v3945;

    // 0x180b01fa2: mov rcx, r8
    rcx = v3956;

    // 0x180b01fa9: mov r9, r8
    r9 = v3956;

    // 0x180b01ff6: mov r15, qword ptr [rbp - 0x10]
    r15 = v3264;

    // 0x180b01ffa: mov rsi, r15
    rsi = v4058;

    // 0x180b01ffd: neg rsi
    rsi = t52;

    // 0x180b0200e: sub rdi, r15
    rdi = t53;

    // 0x180b02011: add rdi, 0x424a1
    rdi = t54;

    // 0x180b02018: imul rdi, r8
    rdi = v4091;

    // 0x180b0202c: mov r9, r13
    r9 = v3215;

    // 0x180b0202f: xor r9, r8
    r9 = v4112;

    // 0x180b02036: mov rcx, r9
    rcx = v4123;

    // 0x180b0203d: mov r10, r9
    r10 = v4123;

    // 0x180b02044: shr r10, cl
    r10 = v4138;

    // 0x180b0206f: mov r9, rdx
    r9 = v4193;

    // 0x180b02080: mov rsi, r13
    rsi = v3215;

    // 0x180b02083: xor rsi, rdx
    rsi = v4213;

    // 0x180b0208a: mov rcx, rsi
    rcx = v4224;

    // 0x180b02091: mov r8, rsi
    r8 = v4224;

    // 0x180b020a5: sub r8, r15
    r8 = t55;

    // 0x180b020af: mov rax, r8
    rax = v4271;

    // 0x180b020b2: sub rax, rdi
    rax = t56;

    // 0x180b020bf: add r8, rax
    r8 = t57;

    // 0x180b020d0: mov r11, r14
    r11 = v2796;

    // 0x180b020f8: mov r9, r13
    r9 = v3215;

    // 0x180b020fb: xor r9, rsi
    r9 = v4353;

    // 0x180b02102: mov rcx, r9
    rcx = v4364;

    // 0x180b02109: mov rax, r9
    rax = v4364;

    // 0x180b02113: add r8, rdi
    r8 = v4099;

    // 0x180b02127: mov rdi, r13
    rdi = v3215;

    // 0x180b0212a: xor rdi, rsi
    rdi = v4412;

    // 0x180b02131: mov rcx, rdi
    rcx = v4423;

    // 0x180b02138: mov r9, rdi
    r9 = v4423;

    // 0x180b02159: mov rdx, rcx
    rdx = v4472;

    // 0x180b0216d: mov rdi, r13
    rdi = v3215;

    // 0x180b02174: xor rdi, rsi
    rdi = v4492;

    // 0x180b0217b: mov rcx, rdi
    rcx = v4514;

    // 0x180b02182: mov r9, rdi
    r9 = v4514;

    // 0x180b021ac: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4062;

    // 0x180b021b0: sub rsi, r8
    rsi = t58;

    // 0x180b021bd: add rdi, rsi
    rdi = t59;

    // 0x180b021cb: mov rcx, rdx
    rcx = v4479;

    // 0x180b021df: xor r13, rdx
    r13 = v4638;

    // 0x180b021e6: mov rcx, r13
    rcx = v4647;

    // 0x180b021ed: mov r12, r13
    r12 = v4647;

    // 0x180b021f7: mov r9, qword ptr [rbp - 0x48]
    r9 = v2792;

    // 0x180b021fb: mov r10, qword ptr [r9 + 0x38]
    r10 = v2050;

    // 0x180b021ff: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2234;

    // 0x180b02207: mov rcx, qword ptr [r9 + 0x78]
    rcx = v2048;

    // 0x180b0220f: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x180b02240: mov r15, qword ptr [rbp - 0x20]
    r15 = v2872;

    // 0x180b02278: mov r14, rdx
    r14 = v4809;

    // 0x180b02285: mov r12, qword ptr [rbp - 0x30]
    r12 = v3215;

    // 0x180b02289: mov r11, r12
    r11 = v4820;

    // 0x180b0228c: xor r11, rdx
    r11 = v4818;

    // 0x180b02293: mov rcx, r11
    rcx = v4831;

    // 0x180b0229a: mov r15, r11
    r15 = v4831;

    // 0x180b022ae: add r15, rsi
    r15 = t60;

    // 0x180b022b1: sub r15, rdi
    r15 = v4878;

    // 0x180b022be: add rax, r15
    rax = t61;

    // 0x180b022c5: mov rbx, r14
    rbx = v4816;

    // 0x180b022cc: sub rsi, r11
    rsi = v4592;

    // 0x180b022d9: add rdx, rsi
    rdx = t62;

    // 0x180b022ec: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3640;

    // 0x180b02300: xor r12, rsi
    r12 = v4959;

    // 0x180b02307: mov rcx, r12
    rcx = v4968;

    // 0x180b0230e: mov r15, r12
    r15 = v4968;

    // 0x180b02326: sub r15, qword ptr [rbp - 0x10]
    r15 = t63;

    // 0x180b0232a: mov rcx, r15
    rcx = v5015;

    // 0x180b0232d: sub rcx, r8
    rcx = t64;

    // 0x180b02330: sub rcx, rdi
    rcx = v5025;

    // 0x180b02333: sub rcx, rax
    rcx = v5033;

    // 0x180b02336: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2796;

    // 0x180b02346: mov r9, rax
    r9 = v5060;

    // 0x180b0234d: sub rcx, rdx
    rcx = v5041;

    // 0x180b0235a: add rax, rcx
    rax = t65;

    // 0x180b0235d: add r8, qword ptr [rbp - 0x60]
    r8 = t66;

    // 0x180b02361: add r8, r11
    r8 = v5097;

    // 0x180b02364: add r8, rdx
    r8 = v5105;

    // 0x180b02371: add r12, r8
    r12 = t67;

    // 0x180b02378: add r12, rax
    r12 = v5123;

    // 0x180b02388: mov r14, rdi
    r14 = v5049;

    // 0x180b0238b: mov r11, qword ptr [rbp - 0x40]
    r11 = v4680;

    // 0x180b0238f: sub r10, r11
    r10 = t68;

    // 0x180b02392: sub r10, rsi
    r10 = t69;

    // 0x180b0239f: add r8, r10
    r8 = t70;

    // 0x180b023ae: mov rax, rdx
    rax = v5193;

    // 0x180b023b1: or rax, r9
    rax = v5066;

    // 0x180b023b4: mov r9, qword ptr [rbp - 0x38]
    r9 = v4610;

    // 0x180b023b8: or rax, r9
    rax = v5209;

    // 0x180b023bb: or rax, r13
    rax = v4952;

    // 0x180b023be: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4193;

    // 0x180b023c2: mov r10, rcx
    r10 = v5225;

    // 0x180b023c5: mov rdi, rbx
    rdi = v4908;

    // 0x180b023cc: or r10, rbx
    r10 = v4908;

    // 0x180b023cf: or r10, rax
    r10 = v5218;

    // 0x180b023e6: add rbx, r8
    rbx = v5266;

    // 0x180b023f6: mov rsi, r11
    rsi = v5154;

    // 0x180b023f9: mov rax, qword ptr [rbp - 0x70]
    rax = v4693;

    // 0x180b023fd: sub rax, r11
    rax = t71;

    // 0x180b02400: sub rax, r8
    rax = t72;

    // 0x180b0240d: add r11, rax
    r11 = t73;

    // 0x180b02424: add rsi, r11
    rsi = v5339;

    // 0x180b02427: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3672;

    // 0x180b0242e: mov rax, qword ptr [rbp - 0x78]
    rax = v4706;

    // 0x180b02432: sub rax, r11
    rax = t74;

    // 0x180b02435: or rdx, rcx
    rdx = v5225;

    // 0x180b02449: sub r8, r11
    r8 = t75;

    // 0x180b0244c: sub r8, rdx
    r8 = v5387;

    // 0x180b02459: add r10, r8
    r10 = t76;

    // 0x180b0245c: or rdi, r9
    rdi = v5209;

    // 0x180b02463: lea r8, [rdx + r11]
    r8 = v5355;

    // 0x180b02467: sub rax, rdx
    rax = v5359;

    // 0x180b0246a: add r8, r10
    r8 = v5424;

    // 0x180b0246d: sub rax, r10
    rax = v5426;

    // 0x180b02470: mov rdx, r13
    rdx = v4952;

    // 0x180b02473: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5060;

    // 0x180b02477: or rdx, rcx
    rdx = v5452;

    // 0x180b0247e: add rax, r8
    rax = v5434;

    // 0x180b0249b: xor r8, qword ptr [rbp - 0xd8]
    r8 = t77;

    // 0x180b024a2: mov r9, qword ptr [rbp - 0x20]
    r9 = v4785;

    // 0x180b024aa: mov r11, qword ptr [rbp - 0x30]
    r11 = v3215;

    // 0x180b024ae: sub r11, r8
    r11 = t78;

    // 0x180b024c3: mov r9, qword ptr [rbp - 0x48]
    r9 = v2792;

    // 0x180b024d9: mov rbx, r9
    rbx = v5536;

    // 0x180b024dc: setne al
    rax = t79;

    // 0x180b024df: or al, dil
    rax = t79;

    // 0x180b024e2: and al, r10b
    rax = t79;

    // 0x180b024e8: or rsi, rdx
    rsi = v5600;

    // 0x180b024eb: mov rax, r11
    rax = v5510;

    // 0x180b024ee: imul rax, rsi
    rax = v5609;

    // 0x180b024f2: add rax, r8
    rax = t80;

    // 0x180b024fc: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3817;

    // 0x180b02503: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4719;

    // 0x180b0250e: mov rax, qword ptr [rbp - 0xb8]
    rax = v3794;

    // 0x180b02518: add rdx, r8
    rdx = v5638;

    // 0x180b0251b: add rdx, qword ptr [rbp - 0xc0]
    rdx = v4023;

    // 0x180b0253d: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4732;

    // 0x180b02554: imul rdx, rsi
    rdx = v5708;

    // 0x180b02579: add rax, qword ptr [rbp - 0xa8]
    rax = t81;

    // 0x180b02580: mov r8, qword ptr [rbp - 0x50]
    r8 = v4193;

    // 0x180b02588: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4062;

    // 0x180b0258c: sub rsi, rax
    rsi = v5765;

    // 0x180b02599: add rdx, rsi
    rdx = t82;

    // 0x180b025a0: sub r15, rax
    r15 = v5015;

    // 0x180b025a3: sub r15, rdx
    r15 = v5789;

    // 0x180b025b0: add rsi, r15
    rsi = t83;

    // 0x180b025b3: add rax, qword ptr [rbp - 0x60]
    rax = v3281;

    // 0x180b025b7: add rax, rdx
    rax = v5815;

    // 0x180b025c4: add rdx, rax
    rdx = t84;

    // 0x180b025cb: add rdx, rsi
    rdx = v5833;

    // 0x180b025df: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4040;

    // 0x180b025e6: imul rax, r10
    rax = v5864;

    // 0x180b025f4: imul r10, rdx
    r10 = v5872;

    // 0x180b02609: sub r10, rdx
    r10 = v5874;

    // 0x180b0261e: sub r10, rsi
    r10 = v5892;

    // 0x180b02633: sub r10, r8
    r10 = v5914;

    // 0x180b02647: sub r10, r9
    r10 = v5936;

    // 0x180b0265f: add rax, rdx
    rax = v5980;

    // 0x180b02662: add rax, rsi
    rax = v5988;

    // 0x180b02665: add rax, r8
    rax = v5996;

    // 0x180b02668: add rax, r9
    rax = v6004;

    // 0x180b0266b: add rax, rdi
    rax = v6012;

    // 0x180b0267b: add rdx, r12
    rdx = t85;

    // 0x180b0267e: mov r12, rbx
    r12 = v5582;

    // 0x180b02688: pop rbp
    rbp = v2057;

    // 0x1803f9562: mov rsp, r12
    rsp = v6046;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5278;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5347;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5465;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v5615;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v5730;

    // 0x180015e21: mov r9, rcx
    r9 = v6088;

    // 0x180015e2e: mov rax, rdx
    rax = v6090;

    // 0x180015e31: imul rax, r10
    rax = t86;

    // 0x180015e35: mov r11, rax
    r11 = v6178;

    // 0x180015e38: shr r11, 0x20
    r11 = t87;

    // 0x180015e3c: mov rcx, rax
    rcx = v6178;

    // 0x180015e3f: shr rcx, 0x3c
    rcx = t88;

    // 0x180015e43: shr r11, cl
    r11 = t89;

    // 0x180015e4f: mov rsi, r8
    rsi = v6080;

    // 0x180015e5a: xor rax, r11
    rax = t90;

    // 0x180015e5d: imul rax, r10
    rax = t91;

    // 0x180015e61: xor rax, rdx
    rax = t92;

    // 0x180015e6e: imul rcx, rax
    rcx = t93;

    // 0x180015e7c: xor rdx, rcx
    rdx = t94;

    // 0x180015e81: lock cmpxchg qword ptr [rsi], rdx
    rax = v6263;

    // 0x180015e88: mov rcx, rsi
    rcx = v6218;

    // 0x180390143: pop rax
    rax = v6285;

    // 0x18039025e: pop rbx
    rbx = v6108;

    // 0x18039025f: pop rax
    rax = v6386;

    // 0x1803901b4: pop rax
    rax = v6513;

    // 0x1809ed7d1: mov rax, qword ptr [r12]
    rax = v6940;

    // 0x18126f5cb: mov rbp, rsp
    rbp = v7033;

    // 0x18126f5ce: sub rsp, 0x4b8
    rsp = 0x7fff001fe938;

    // 0x18126f5d5: mov rax, qword ptr [r12]
    rax = v6973;

    // 0x18126f5e0: mov r8, qword ptr [r12 + 0xb8]
    r8 = v6100;

    // 0x18126f5e8: mov rsi, qword ptr [r12 + 0x198]
    rsi = v6994;

    // 0x18126f604: mov rdx, rcx
    rdx = v7081;

    // 0x18126f607: mov r13, rcx
    r13 = v7081;

    // 0x18126f60a: sub rdx, r8
    rdx = t95;

    // 0x18126f61b: sub rdx, rax
    rdx = t96;

    // 0x18126f628: add rcx, rdx
    rcx = t97;

    // 0x18126f652: seta bl
    rbx = t98;

    // 0x18126f67e: mov rdi, rsi
    rdi = v7070;

    // 0x18126f695: imul rcx, rdx
    rcx = v7127;

    // 0x18126f699: mov r15, rdx
    r15 = v7241;

    // 0x18126f69c: add rax, r8
    rax = t99;

    // 0x18126f69f: add rax, rcx
    rax = t100;

    // 0x18126f6a9: mov rcx, qword ptr [r12 + 8]
    rcx = v6074;

    // 0x18126f6b5: mov rcx, qword ptr [r12 + 0x38]
    rcx = v6303;

    // 0x18126f6c1: mov rcx, qword ptr [r12 + 0x50]
    rcx = v6497;

    // 0x18126f6cd: mov rcx, qword ptr [r12 + 0x78]
    rcx = v6294;

    // 0x18126f6d9: mov rcx, qword ptr [r12 + 0x80]
    rcx = v6296;

    // 0x18126f6e8: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v6096;

    // 0x18126f6f7: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v6172;

    // 0x18126f706: mov rcx, qword ptr [r12 + 0x120]
    rcx = v6218;

    // 0x18126f715: mov r11, qword ptr [r12 + 0x170]
    r11 = v6674;

    // 0x18126f71d: mov rcx, qword ptr [r12 + 0x190]
    rcx = v6174;

    // 0x18126f744: mov rsi, r11
    rsi = v7380;

    // 0x18126f747: xor rsi, rax
    rsi = v7408;

    // 0x18126f74e: mov rdx, rsi
    rdx = v7419;

    // 0x18126f755: mov r12, rdi
    r12 = v7217;

    // 0x18126f763: mov rdi, rsi
    rdi = v7419;

    // 0x18126f76e: shr rdi, cl
    rdi = v7455;

    // 0x18126f778: mov r8, rdi
    r8 = v7478;

    // 0x18126f785: mov rsi, r11
    rsi = v7380;

    // 0x18126f788: xor rsi, rax
    rsi = v7484;

    // 0x18126f78f: mov rdx, rsi
    rdx = v7495;

    // 0x18126f796: mov rdi, rsi
    rdi = v7495;

    // 0x18126f7ae: mov r9, r8
    r9 = v7482;

    // 0x18126f7be: mov r8, rax
    r8 = v7550;

    // 0x18126f7d2: mov rsi, r11
    rsi = v7380;

    // 0x18126f7d5: xor rsi, rax
    rsi = v7570;

    // 0x18126f7dc: mov rdx, rsi
    rdx = v7581;

    // 0x18126f7e3: mov rdi, rsi
    rdi = v7581;

    // 0x18126f7ff: mov rbx, r9
    rbx = v7546;

    // 0x18126f84a: mov r9, r11
    r9 = v7380;

    // 0x18126f84d: xor r9, r8
    r9 = v7704;

    // 0x18126f854: mov rdx, r9
    rdx = v7715;

    // 0x18126f85b: mov r10, r9
    r10 = v7715;

    // 0x18126f8a6: sub rax, rcx
    rax = v7805;

    // 0x18126f8a9: add rcx, rsi
    rcx = v7671;

    // 0x18126f8ac: imul rax, r15
    rax = v7813;

    // 0x18126f8ec: sub rcx, rdx
    rcx = v7881;

    // 0x18126f8ef: add rdx, rax
    rdx = v7858;

    // 0x18126f8f2: imul rcx, r15
    rcx = v7889;

    // 0x18126f932: sub rcx, rdx
    rcx = v7957;

    // 0x18126f935: add rdx, rax
    rdx = v7934;

    // 0x18126f938: imul rcx, r15
    rcx = v7965;

    // 0x18126f96b: sub rcx, rdx
    rcx = v8029;

    // 0x18126f96e: add rdx, rax
    rdx = v8006;

    // 0x18126f971: imul rcx, r15
    rcx = v8037;

    // 0x18126f9a4: sub rcx, rdx
    rcx = v8101;

    // 0x18126f9a7: add rdx, rax
    rdx = v8078;

    // 0x18126f9aa: imul rcx, r15
    rcx = v8109;

    // 0x18126f9e1: sub rcx, rdx
    rcx = v8184;

    // 0x18126f9e4: add rdx, rax
    rdx = v8150;

    // 0x18126f9e7: imul rcx, r15
    rcx = v8192;

    // 0x18126fa13: mov rax, r9
    rax = v7797;

    // 0x18126fa16: mov rdx, r11
    rdx = v7380;

    // 0x18126fa19: sub rax, r11
    rax = v8261;

    // 0x18126fa20: mov rcx, r13
    rcx = v7085;

    // 0x18126fa23: sub rcx, r11
    rcx = v8277;

    // 0x18126fa26: sub rcx, rax
    rcx = v8279;

    // 0x18126fa29: add rax, r11
    rax = v7380;

    // 0x18126fa33: imul rcx, r15
    rcx = v8287;

    // 0x18126fa50: mov r12, r11
    r12 = v7380;

    // 0x18126fa79: or r8, rax
    r8 = v8342;

    // 0x18126fa83: mov r9, r11
    r9 = v7380;

    // 0x18126fab7: or r8, rax
    r8 = v8495;

    // 0x18126fac3: mov r14, rdx
    r14 = v8263;

    // 0x18126fae5: btr r8, 0x3f
    r8 = v8502;

    // 0x18126faea: or r8, rax
    r8 = v8581;

    // 0x18126fb1a: sub rcx, rax
    rcx = v8639;

    // 0x18126fb24: imul rcx, r15
    rcx = v8647;

    // 0x18126fb2f: mov rax, qword ptr [rbp - 0x1b8]
    rax = v7432;

    // 0x18126fb5c: or r8, rax
    r8 = v8707;

    // 0x18126fb72: or r8, rax
    r8 = v8782;

    // 0x18126fb87: btr r8, 0x3f
    r8 = v8789;

    // 0x18126fb8c: or r8, rax
    r8 = v8830;

    // 0x18126fb8f: mov rdi, r8
    rdi = v8832;

    // 0x18126fb92: mov r8, qword ptr [rbp - 0x260]
    r8 = v7919;

    // 0x18126fb9c: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v7843;

    // 0x18126fbe6: sub rcx, rax
    rcx = v8932;

    // 0x18126fbe9: imul rcx, r15
    rcx = v8940;

    // 0x18126fbfb: mov r11, rsi
    r11 = v8845;

    // 0x18126fc3b: mov r10, rax
    r10 = v9058;

    // 0x18126fc48: mov r15, r9
    r15 = v9069;

    // 0x18126fc90: mov r12, r10
    r12 = v9065;

    // 0x18126fd18: mov r10, rcx
    r10 = v9406;

    // 0x18126fd22: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v7843;

    // 0x18126fd30: mov r11, rcx
    r11 = v9430;

    // 0x18126fe84: mov r9, qword ptr [rbp - 0x260]
    r9 = v7919;

    // 0x18126fe98: mov r8, qword ptr [rbp - 0x1e0]
    r8 = v7843;

    // 0x18126ff33: mov rax, qword ptr [rbp - 0x38]
    rax = v9992;

    // 0x18126ff37: mov rsi, qword ptr [rbp - 0x388]
    rsi = v9970;

    // 0x18126ff6f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v7985;

    // 0x18126ffbe: mov r9, qword ptr [rbp - 0x130]
    r9 = v8263;

    // 0x18126ffd6: mov rax, qword ptr [rbp - 0xb0]
    rax = v8351;

    // 0x18126ffe6: or rsi, rax
    rsi = v10408;

    // 0x18126fff3: mov rax, qword ptr [rbp - 0x48]
    rax = v8430;

    // 0x18127000d: or rsi, rax
    rsi = v10487;

    // 0x181270025: btr rsi, 0x3f
    rsi = v10494;

    // 0x18127002a: or rsi, rax
    rsi = v10535;

    // 0x18127002d: mov rcx, r9
    rcx = v10402;

    // 0x1812700a6: sub rax, rcx
    rax = v10696;

    // 0x1812700a9: imul rax, qword ptr [rbp - 0x128]
    rax = v10704;

    // 0x1812700e7: mov rcx, r8
    rcx = v10278;

    // 0x18127020f: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v10799;

    // 0x18127021d: mov r10, rax
    r10 = v11278;

    // 0x181270238: mov rax, qword ptr [rbp - 0x130]
    rax = v8263;

    // 0x181270297: mov r15, r9
    r15 = v11449;

    // 0x1812702c0: mov rax, qword ptr [rbp - 0x20]
    rax = v10899;

    // 0x1812702c4: mov r8, qword ptr [rbp - 0x50]
    r8 = v11014;

    // 0x181270309: mov rdx, r15
    rdx = v11459;

    // 0x181270417: mov rax, qword ptr [rbp - 0xd0]
    rax = v10799;

    // 0x18127042a: mov rdi, rdx
    rdi = v11607;

    // 0x1812704bd: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v12021;

    // 0x1812704c4: mov rdi, qword ptr [rbp - 0x170]
    rdi = v11988;

    // 0x181270526: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8057;

    // 0x18127053b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8129;

    // 0x18127056c: mov rax, qword ptr [rbp - 0x130]
    rax = v8263;

    // 0x181270585: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8351;

    // 0x18127058e: mov rdx, rcx
    rdx = v12460;

    // 0x181270595: or rdi, rdx
    rdi = v12434;

    // 0x1812705bb: or rdi, rdx
    rdi = v12531;

    // 0x1812705d3: btr rdi, 0x3f
    rdi = v12538;

    // 0x1812705d8: or rdi, rax
    rdi = v12578;

    // 0x1812705e7: mov r13, r9
    r13 = v12346;

    // 0x1812705ea: mov r15, r8
    r15 = v12352;

    // 0x181270623: sub rcx, rax
    rcx = v12667;

    // 0x181270626: imul rcx, qword ptr [rbp - 0x128]
    rcx = v12675;

    // 0x18127068d: mov r10, rdi
    r10 = v12817;

    // 0x1812706a2: mov r11, rdi
    r11 = v12855;

    // 0x18127074d: mov r10, r15
    r10 = v12608;

    // 0x181270761: mov r15, r8
    r15 = v13163;

    // 0x1812707be: mov rdx, r9
    rdx = v12934;

    // 0x1812708a4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12606;

    // 0x1812708b3: mov rax, qword ptr [rbp - 0x1d0]
    rax = v12608;

    // 0x181270995: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8212;

    // 0x1812709bc: mov rax, qword ptr [rbp - 0x130]
    rax = v8263;

    // 0x1812709d3: mov rax, qword ptr [rbp - 0xb0]
    rax = v8351;

    // 0x1812709e3: or rsi, rax
    rsi = v14067;

    // 0x1812709f0: mov rax, qword ptr [rbp - 0x48]
    rax = v8430;

    // 0x181270a0a: or rsi, rax
    rsi = v14146;

    // 0x181270a22: btr rsi, 0x3f
    rsi = v14153;

    // 0x181270a27: or rsi, rax
    rsi = v14194;

    // 0x181270a48: mov rax, qword ptr [rbp - 0x2a8]
    rax = v7341;

    // 0x181270a4f: shr rax, 2
    rax = t101;

    // 0x181270a53: mov edx, eax
    rdx = t102;

    // 0x181270a55: imul rdx, rcx
    rdx = t103;

    // 0x181270a5f: lea ecx, [rdi + rdx]
    rcx = t104;

    // 0x181270a62: mov r10, rdx
    r10 = v14234;

    // 0x181270a65: mov r9, rdi
    r9 = v14005;

    // 0x181270a68: mov edi, ecx
    rdi = t104;

    // 0x181270a6a: mov edx, ecx
    rdx = t104;

    // 0x181270a72: sub edi, eax
    rdi = t104;

    // 0x181270a9e: sub rcx, rax
    rcx = v14319;

    // 0x181270aa1: imul rcx, qword ptr [rbp - 0x128]
    rcx = v14327;

    // 0x181270ab3: mov r12, r9
    r12 = v14260;

    // 0x181270abe: mov ecx, r10d
    rcx = t105;

    // 0x181270ac1: and ecx, eax
    rcx = t106;

    // 0x181270ac9: and edx, eax
    rdx = t107;

    // 0x181270acb: mov rcx, rdi
    rcx = v14273;

    // 0x181270ace: mov ebx, ecx
    rbx = t104;

    // 0x181270ad0: and ebx, eax
    rbx = t108;

    // 0x181270ad8: mov eax, ecx
    rax = t104;

    // 0x181270ada: and eax, 4
    rax = t109;

    // 0x181270add: add eax, eax
    rax = t110;

    // 0x181270adf: add edi, 4
    rdi = t111;

    // 0x181270ae9: and edi, r15d
    rdi = t112;

    // 0x181270aec: neg eax
    rax = t113;

    // 0x181270aee: add ecx, eax
    rcx = t114;

    // 0x181270af0: add ecx, 4
    rcx = t115;

    // 0x181270af3: and ecx, r15d
    rcx = t116;

    // 0x181270afe: mov r11, rsi
    r11 = v14487;

    // 0x181270b0b: mov r9d, r10d
    r9 = t117;

    // 0x181270b0e: shr r9d, 0xa
    r9 = t118;

    // 0x181270b12: mov esi, r9d
    rsi = t118;

    // 0x181270b15: mov r14, r9
    r14 = v14520;

    // 0x181270b18: and esi, r15d
    rsi = t119;

    // 0x181270b2d: mov r9d, r10d
    r9 = t120;

    // 0x181270b30: shr r9d, 9
    r9 = t121;

    // 0x181270b45: seta r13b
    r13 = t122;

    // 0x181270b57: lea r9d, [r11 + r14]
    r9 = t118;

    // 0x181270b5f: add r9d, r13d
    r9 = t123;

    // 0x181270b62: mov edx, r9d
    rdx = t123;

    // 0x181270b65: and edx, r15d
    rdx = t124;

    // 0x181270b68: sub r9d, esi
    r9 = t123;

    // 0x181270b6b: sub r9d, r8d
    r9 = t123;

    // 0x181270b6e: mov r8d, r9d
    r8 = t123;

    // 0x181270b71: and r8d, r15d
    r8 = t125;

    // 0x181270b7e: mov ebx, r9d
    rbx = t123;

    // 0x181270b81: adc bx, 0
    rbx = t126;

    // 0x181270b85: add r9d, r9d
    r9 = t127;

    // 0x181270b88: and r9d, 0x52
    r9 = t128;

    // 0x181270b92: seta r8b
    r8 = t129;

    // 0x181270b9a: add ebx, 0x29
    rbx = t130;

    // 0x181270b9d: mov edi, ebx
    rdi = t130;

    // 0x181270b9f: sub ebx, r8d
    rbx = t131;

    // 0x181270ba2: sub ebx, r9d
    rbx = t132;

    // 0x181270ba5: mov r8d, ebx
    r8 = t132;

    // 0x181270ba8: shl ebx, 0xa
    rbx = t133;

    // 0x181270bab: or ebx, ecx
    rbx = t134;

    // 0x181270bb5: and edi, ebx
    rdi = t135;

    // 0x181270bb7: and r8d, ebx
    r8 = t136;

    // 0x181270bd1: mov r8, rcx
    r8 = v14844;

    // 0x181270bec: mov rcx, r10
    rcx = v14258;

    // 0x181270bef: shr rcx, 0x14
    rcx = t137;

    // 0x181270bf3: mov ebx, ecx
    rbx = t138;

    // 0x181270bf5: mov r11, rcx
    r11 = v14893;

    // 0x181270bff: and ebx, r15d
    rbx = t139;

    // 0x181270c14: mov ecx, r10d
    rcx = t140;

    // 0x181270c17: shr ecx, 0x13
    rcx = t141;

    // 0x181270c2d: seta cl
    rcx = t142;

    // 0x181270c30: mov r15d, ecx
    r15 = t143;

    // 0x181270c39: mov rcx, r13
    rcx = v14602;

    // 0x181270c43: lea eax, [r14 + r13]
    rax = t144;

    // 0x181270c4f: sete r13b
    r13 = t145;

    // 0x181270c53: mov r10d, r13d
    r10 = t146;

    // 0x181270c56: and r10d, ecx
    r10 = t147;

    // 0x181270c59: or r10d, r15d
    r10 = t148;

    // 0x181270c5c: lea r15d, [r8 + r11]
    r15 = t149;

    // 0x181270c60: add r15d, r10d
    r15 = t150;

    // 0x181270c63: mov eax, r15d
    rax = t150;

    // 0x181270c6c: and eax, r11d
    rax = t151;

    // 0x181270c75: sub r15d, ebx
    r15 = t150;

    // 0x181270c7a: mov r8d, dword ptr [rbp - 0x168]
    r8 = t125;

    // 0x181270cab: sub r15d, ebx
    r15 = t150;

    // 0x181270cae: mov eax, r15d
    rax = t150;

    // 0x181270cb1: and eax, r11d
    rax = t152;

    // 0x181270cbe: mov eax, r15d
    rax = t150;

    // 0x181270cc1: adc ax, 0
    rax = t153;

    // 0x181270cc5: add r15d, r15d
    r15 = t154;

    // 0x181270cc8: and r15d, 0x48
    r15 = t155;

    // 0x181270cd5: seta cl
    rcx = t156;

    // 0x181270cd8: mov edx, ecx
    rdx = t157;

    // 0x181270ce3: mov ecx, dword ptr [rbp - 0x28]
    rcx = t158;

    // 0x181270ce6: mov esi, ecx
    rsi = t158;

    // 0x181270ce8: or si, r9w
    rsi = t159;

    // 0x181270cec: sete r14b
    r14 = t160;

    // 0x181270cf0: mov r11d, r14d
    r11 = t161;

    // 0x181270cf3: and r11d, ecx
    r11 = t162;

    // 0x181270cf6: or r11d, edx
    r11 = t163;

    // 0x181270cf9: add eax, 0x24
    rax = t164;

    // 0x181270cfc: mov r9d, eax
    r9 = t164;

    // 0x181270cff: sub eax, r15d
    rax = t165;

    // 0x181270d02: sub eax, r11d
    rax = t166;

    // 0x181270d0b: shl eax, 0x14
    rax = t167;

    // 0x181270d13: mov ecx, dword ptr [rbp - 4]
    rcx = t134;

    // 0x181270d16: and ecx, edx
    rcx = t168;

    // 0x181270d18: or ecx, eax
    rcx = t169;

    // 0x181270d1d: mov rax, qword ptr [rbp - 0x180]
    rax = v14352;

    // 0x181270d32: mov rcx, qword ptr [rbp - 0x178]
    rcx = v14258;

    // 0x181270d39: mov edi, ecx
    rdi = t170;

    // 0x181270d3b: shr edi, 0x1e
    rdi = t171;

    // 0x181270d50: mov eax, ecx
    rax = t172;

    // 0x181270d52: shr eax, 0x1d
    rax = t173;

    // 0x181270d55: mov edx, eax
    rdx = t173;

    // 0x181270d61: lea edx, [r8 + rdi]
    rdx = t171;

    // 0x181270d65: sub dl, al
    rdx = t174;

    // 0x181270d6c: and r9d, eax
    r9 = t175;

    // 0x181270d6f: mov r8d, dword ptr [rbp - 0x2d8]
    r8 = t166;

    // 0x181270d76: and r8d, eax
    r8 = t176;

    // 0x181270d79: mov edi, dword ptr [rbp - 0x118]
    rdi = t151;

    // 0x181270d86: seta al
    rax = t177;

    // 0x181270d89: and r13b, byte ptr [rbp - 0x1a0]
    r13 = t178;

    // 0x181270d90: mov esi, dword ptr [rbp - 0x158]
    rsi = t179;

    // 0x181270d96: or sil, r13b
    rsi = t180;

    // 0x181270d99: add r10d, dword ptr [rbp - 0xe0]
    r10 = t181;

    // 0x181270da7: sete cl
    rcx = t182;

    // 0x181270daa: and cl, sil
    rcx = t183;

    // 0x181270dad: or cl, al
    rcx = t184;

    // 0x181270daf: add cl, dl
    rcx = t185;

    // 0x181270db1: mov esi, dword ptr [rbp - 0x2e0]
    rsi = t152;

    // 0x181270dd8: sete dl
    rdx = t186;

    // 0x181270ddb: and dl, dil
    rdx = t187;

    // 0x181270dde: or dl, al
    rdx = t187;

    // 0x181270de0: sub cl, dl
    rcx = t185;

    // 0x181270de6: seta al
    rax = t188;

    // 0x181270de9: and r14b, byte ptr [rbp - 0x28]
    r14 = t189;

    // 0x181270ded: mov edi, dword ptr [rbp - 0xd8]
    rdi = t190;

    // 0x181270df3: or dil, r14b
    rdi = t191;

    // 0x181270df6: or r11w, r15w
    r11 = t192;

    // 0x181270dfa: sete dl
    rdx = t193;

    // 0x181270dfd: and dl, dil
    rdx = t194;

    // 0x181270e00: or dl, al
    rdx = t195;

    // 0x181270e06: lea eax, [rcx + rcx]
    rax = t196;

    // 0x181270e09: adc al, cl
    rax = t197;

    // 0x181270e0b: not dl
    rdx = t198;

    // 0x181270e0d: add dl, al
    rdx = t199;

    // 0x181270e0f: movzx eax, dl
    rax = t200;

    // 0x181270e12: shl eax, 0x1e
    rax = t201;

    // 0x181270e15: mov ecx, dword ptr [rbp - 4]
    rcx = t169;

    // 0x181270e1d: and ecx, edx
    rcx = t202;

    // 0x181270e1f: or ecx, eax
    rcx = t203;

    // 0x181270e24: mov rax, qword ptr [rbp - 0x130]
    rax = v8263;

    // 0x181270e3b: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8351;

    // 0x181270e4b: or rdx, rcx
    rdx = v15761;

    // 0x181270e58: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8430;

    // 0x181270e65: mov rsi, rcx
    rsi = v15831;

    // 0x181270e75: or rdx, rsi
    rdx = v15842;

    // 0x181270e8d: btr rdx, 0x3f
    rdx = v15849;

    // 0x181270e92: or rdx, rax
    rdx = v15890;

    // 0x181270e95: mov r15, rdx
    r15 = v15892;

    // 0x181270ea2: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v7432;

    // 0x181270edb: mov rdx, qword ptr [rbp - 0x250]
    rdx = v7068;

    // 0x181270ee2: sub rcx, rdx
    rcx = t204;

    // 0x181270ef9: add rcx, rax
    rcx = t205;

    // 0x181270f04: add rax, qword ptr [rbp - 0x390]
    rax = t206;

    // 0x181270f0b: sub rax, rcx
    rax = v15998;

    // 0x181270f0e: add rdi, rdx
    rdi = t207;

    // 0x181270f11: add rdi, rcx
    rdi = v16014;

    // 0x181270f14: imul rax, qword ptr [rbp - 0x128]
    rax = v16006;

    // 0x181270f1c: add rdi, rax
    rdi = t208;

    // 0x181270f26: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v10799;

    // 0x181270f2f: mov rax, qword ptr [rbp - 0x260]
    rax = v7919;

    // 0x181270f47: mov rax, qword ptr [rbp - 0x30]
    rax = v12606;

    // 0x181270f50: mov r10, qword ptr [rbp - 0x1e0]
    r10 = v7843;

    // 0x181270f57: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v12608;

    // 0x181270f62: mov r8, qword ptr [rbp - 0x180]
    r8 = v14352;

    // 0x181270fa4: mov r13, r8
    r13 = v16116;

    // 0x181270fb1: mov rcx, qword ptr [rbp - 0x150]
    rcx = v10639;

    // 0x181270fbe: mov rdx, qword ptr [rbp - 0x178]
    rdx = v14258;

    // 0x181270fc5: mov r8d, edx
    r8 = t209;

    // 0x181270fc8: sub r8d, r14d
    r8 = t209;

    // 0x181270fcb: add r8d, edi
    r8 = t209;

    // 0x181270fed: sub r8d, r12d
    r8 = t209;

    // 0x181271015: sub r8d, r14d
    r8 = t209;

    // 0x18127101d: sub r8d, esi
    r8 = t209;

    // 0x181271035: mov r11d, r8d
    r11 = t209;

    // 0x181271038: sub r8d, eax
    r8 = t209;

    // 0x181271040: mov ecx, r8d
    rcx = t209;

    // 0x181271043: and ecx, eax
    rcx = t210;

    // 0x181271045: mov r14d, r8d
    r14 = t209;

    // 0x181271048: add r8d, eax
    r8 = t211;

    // 0x18127104b: add ecx, ecx
    rcx = t212;

    // 0x18127104d: mov r10d, r8d
    r10 = t211;

    // 0x181271050: sub r8d, ecx
    r8 = t213;

    // 0x18127105c: mov r13, qword ptr [rbp - 0x248]
    r13 = v9065;

    // 0x181271063: mov rax, qword ptr [rbp - 0x50]
    rax = v12817;

    // 0x18127106e: mov r9, qword ptr [rbp - 0x20]
    r9 = v10899;

    // 0x181271072: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v12864;

    // 0x18127108c: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9069;

    // 0x1812710a9: mov rdx, qword ptr [rbp - 0x188]
    rdx = v15942;

    // 0x1812710cc: sub rax, rdx
    rax = v16697;

    // 0x1812710cf: imul rax, qword ptr [rbp - 0x128]
    rax = v16705;

    // 0x1812710e7: mov rsi, qword ptr [rbp - 0x48]
    rsi = v16086;

    // 0x1812710f2: mov r15, qword ptr [rbp - 0xa8]
    r15 = v16193;

    // 0x181271103: mov rcx, qword ptr [rbp - 0x160]
    rcx = v16293;

    // 0x181271119: mov rcx, qword ptr [rbp - 0x158]
    rcx = v16354;

    // 0x18127112f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v16392;

    // 0x181271139: and r11d, ebx
    r11 = t214;

    // 0x181271149: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v16474;

    // 0x181271159: and r14d, ebx
    r14 = t215;

    // 0x181271163: and r10d, ebx
    r10 = t216;

    // 0x18127116d: and r8d, ebx
    r8 = t217;

    // 0x181271189: mov r8, rcx
    r8 = v16968;

    // 0x1812711c5: mov rax, rsi
    rax = v17056;

    // 0x1812711d2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10899;

    // 0x18127121b: mov rax, qword ptr [rbp - 0x160]
    rax = v16777;

    // 0x181271240: mov r10, qword ptr [rbp - 0x50]
    r10 = v16568;

    // 0x18127124e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v17000;

    // 0x1812712b8: mov r9, qword ptr [rbp - 0x158]
    r9 = v16809;

    // 0x1812712d1: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v16968;

    // 0x1812712d8: mov r14, qword ptr [rbp - 0xa0]
    r14 = v16599;

    // 0x1812712e5: mov r10, rcx
    r10 = v17261;

    // 0x1812712fc: mov rbx, qword ptr [rbp - 0x48]
    rbx = v17223;

    // 0x181271337: mov r15, qword ptr [rbp - 0x40]
    r15 = v16841;

    // 0x181271356: mov rcx, r15
    rcx = v17587;

    // 0x18127136d: mov rdi, r9
    rdi = v17406;

    // 0x181271384: mov r8, qword ptr [rbp - 0x150]
    r8 = v17116;

    // 0x18127139e: mov rbx, qword ptr [rbp - 0x90]
    rbx = v17416;

    // 0x1812713a5: mov r13, qword ptr [rbp - 0x20]
    r13 = v17515;

    // 0x1812713ec: mov esi, dword ptr [rbp - 0xbc]
    rsi = t214;

    // 0x1812713f9: seta al
    rax = t218;

    // 0x181271421: mov r15, qword ptr [rbp - 0xf0]
    r15 = v16640;

    // 0x18127143d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v17167;

    // 0x18127144c: mov r8, qword ptr [rbp - 0x118]
    r8 = v17313;

    // 0x181271468: mov r13, qword ptr [rbp - 0x1b0]
    r13 = v17627;

    // 0x181271480: mov r9, qword ptr [rbp - 0x88]
    r9 = v10942;

    // 0x181271487: mov rbx, qword ptr [rbp - 0x68]
    rbx = v14529;

    // 0x18127148b: add ebx, r9d
    rbx = t118;

    // 0x18127148e: add ebx, r11d
    rbx = t118;

    // 0x181271491: add ebx, r15d
    rbx = t118;

    // 0x1812714b4: mov r11, qword ptr [rbp - 0x78]
    r11 = v17000;

    // 0x1812714b8: add ebx, r11d
    rbx = t118;

    // 0x1812714be: sub ebx, edi
    rbx = t118;

    // 0x1812714c0: add ebx, esi
    rbx = t118;

    // 0x1812714c2: sub ebx, edx
    rbx = t118;

    // 0x1812714c4: mov r14, rdx
    r14 = v17944;

    // 0x1812714c7: sub ebx, dword ptr [rbp - 0x150]
    rbx = t118;

    // 0x1812714d1: add ebx, r15d
    rbx = t118;

    // 0x1812714d4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v17223;

    // 0x1812714d8: sub ebx, ecx
    rbx = t118;

    // 0x1812714da: sub ebx, r8d
    rbx = t118;

    // 0x1812714dd: add ebx, r10d
    rbx = t118;

    // 0x1812714e3: mov r10, qword ptr [rbp - 0x90]
    r10 = v17416;

    // 0x1812714ea: sub ebx, r10d
    rbx = t118;

    // 0x1812714ed: sub ebx, dword ptr [rbp - 0x20]
    rbx = t118;

    // 0x1812714f6: add ebx, edx
    rbx = t118;

    // 0x1812714f8: sub ebx, r13d
    rbx = t118;

    // 0x1812714fb: sub ebx, dword ptr [rbp - 0x140]
    rbx = t118;

    // 0x181271501: add ebx, dword ptr [rbp - 0x158]
    rbx = t219;

    // 0x18127150d: sub ebx, esi
    rbx = t219;

    // 0x18127150f: sub ebx, r12d
    rbx = t219;

    // 0x181271516: mov eax, ebx
    rax = t219;

    // 0x18127151d: and eax, ebx
    rax = t220;

    // 0x181271527: mov ebx, dword ptr [rbp - 0xbc]
    rbx = t214;

    // 0x18127157d: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v16888;

    // 0x18127159f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v18261;

    // 0x1812715a3: sub esi, ebx
    rsi = t219;

    // 0x1812715c9: sub esi, edi
    rsi = t219;

    // 0x1812715cb: mov edx, esi
    rdx = t219;

    // 0x1812715cd: and edx, ecx
    rdx = t221;

    // 0x1812715d5: mov edi, dword ptr [rbp - 0x204]
    rdi = t216;

    // 0x1812715e2: mov ecx, esi
    rcx = t219;

    // 0x1812715e4: adc cx, 0
    rcx = t222;

    // 0x1812715ea: mov r8d, dword ptr [rbp - 0x200]
    r8 = t217;

    // 0x1812715f5: seta dl
    rdx = t223;

    // 0x1812715fe: add esi, esi
    rsi = t224;

    // 0x181271600: and esi, 0x2c8
    rsi = t225;

    // 0x18127160a: add ecx, 0x164
    rcx = t226;

    // 0x181271610: mov ebx, ecx
    rbx = t226;

    // 0x181271612: sub ecx, edx
    rcx = t227;

    // 0x181271614: sub ecx, esi
    rcx = t228;

    // 0x181271616: mov esi, ecx
    rsi = t228;

    // 0x181271618: shl ecx, 0xa
    rcx = t229;

    // 0x18127161b: or ecx, r8d
    rcx = t230;

    // 0x181271630: mov rdi, qword ptr [rbp - 0x380]
    rdi = v11278;

    // 0x181271637: mov rcx, qword ptr [rbp - 0x98]
    rcx = v13212;

    // 0x181271640: mov r8, qword ptr [rbp - 0x10]
    r8 = v13163;

    // 0x18127164d: mov rdx, qword ptr [rbp - 0x258]
    rdx = v9406;

    // 0x181271654: mov rcx, qword ptr [rbp - 0x100]
    rcx = v14844;

    // 0x181271669: and ebx, ecx
    rbx = t231;

    // 0x181271671: and esi, ecx
    rsi = t232;

    // 0x181271679: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v16968;

    // 0x181271680: mov r11, qword ptr [rbp - 0x2d0]
    r11 = v17084;

    // 0x1812716a2: mov rcx, qword ptr [rbp - 0x248]
    rcx = v9065;

    // 0x1812716c9: mov r8, r12
    r8 = v18886;

    // 0x1812716e1: mov rsi, qword ptr [rbp - 0x40]
    rsi = v17892;

    // 0x18127170c: mov r12, qword ptr [rbp - 0x2c8]
    r12 = v17134;

    // 0x181271764: mov r11, qword ptr [rbp - 0x50]
    r11 = v17292;

    // 0x18127178c: mov r11, qword ptr [rbp - 0x2c0]
    r11 = v17353;

    // 0x1812717b9: mov r15, r12
    r15 = v18982;

    // 0x181271816: mov r9, qword ptr [rbp - 0x2b8]
    r9 = v17562;

    // 0x181271830: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v14487;

    // 0x181271860: mov rdx, qword ptr [rbp - 0x98]
    rdx = v13212;

    // 0x18127187e: mov rdi, rdx
    rdi = v19448;

    // 0x181271900: mov r15, rsi
    r15 = v19632;

    // 0x18127192a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v17743;

    // 0x181271956: mov rsi, qword ptr [rbp - 0x2b0]
    rsi = v17815;

    // 0x18127198b: mov rdi, r9
    rdi = v19335;

    // 0x1812719b2: mov r9, qword ptr [rbp - 0x240]
    r9 = v19280;

    // 0x1812719bc: mov r11, qword ptr [rbp - 0x238]
    r11 = v19255;

    // 0x1812719c8: mov r10, qword ptr [rbp - 0x20]
    r10 = v19490;

    // 0x181271a15: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10942;

    // 0x181271a3e: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v18096;

    // 0x181271a8b: mov rcx, qword ptr [rbp - 0x2a0]
    rcx = v9430;

    // 0x181271a92: mov rdx, qword ptr [rbp - 0x10]
    rdx = v18753;

    // 0x181271a9f: mov r10, qword ptr [rbp - 0x248]
    r10 = v18893;

    // 0x181271ac2: mov r13, qword ptr [rbp - 0x20]
    r13 = v19490;

    // 0x181271ac9: mov r12, qword ptr [rbp - 0x228]
    r12 = v19632;

    // 0x181271ad6: mov rcx, qword ptr [rbp - 0x148]
    rcx = v19890;

    // 0x181271b2a: mov edx, dword ptr [rbp - 0xe4]
    rdx = t220;

    // 0x181271b37: seta cl
    rcx = t233;

    // 0x181271b3a: mov esi, ecx
    rsi = t234;

    // 0x181271b42: mov ecx, dword ptr [rbp - 0x158]
    rcx = t235;

    // 0x181271b48: add eax, ecx
    rax = t235;

    // 0x181271b51: sete dl
    rdx = t236;

    // 0x181271b5a: mov eax, edx
    rax = t237;

    // 0x181271b5c: and eax, ecx
    rax = t238;

    // 0x181271b5e: or eax, esi
    rax = t239;

    // 0x181271b93: mov r8, r10
    r8 = v20140;

    // 0x181271b96: mov r9, qword ptr [rbp - 0x88]
    r9 = v20121;

    // 0x181271bb2: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v18096;

    // 0x181271be6: mov r10, qword ptr [rbp - 0x290]
    r10 = v20280;

    // 0x181271bed: mov rax, qword ptr [rbp - 0x230]
    rax = v20253;

    // 0x181271c07: mov rax, qword ptr [rbp - 0x80]
    rax = v11607;

    // 0x181271c0b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v14893;

    // 0x181271c12: lea r14d, [rcx + rax]
    r14 = t240;

    // 0x181271c16: add r14d, r9d
    r14 = t240;

    // 0x181271c19: add r14d, r8d
    r14 = t240;

    // 0x181271c1c: add r14d, dword ptr [rbp - 0x54]
    r14 = t240;

    // 0x181271c5b: sub r14d, dword ptr [rbp - 0x150]
    r14 = t240;

    // 0x181271c62: add r14d, ebx
    r14 = t240;

    // 0x181271c65: mov rdi, qword ptr [rbp - 0x240]
    rdi = v19280;

    // 0x181271c6c: sub r14d, edi
    r14 = t240;

    // 0x181271c6f: mov rdx, qword ptr [rbp - 0x238]
    rdx = v19255;

    // 0x181271c76: sub r14d, edx
    r14 = t240;

    // 0x181271c7f: add r14d, eax
    r14 = t240;

    // 0x181271c82: sub r14d, dword ptr [rbp - 0x20]
    r14 = t240;

    // 0x181271c86: sub r14d, r12d
    r14 = t240;

    // 0x181271c89: add r14d, r13d
    r14 = t240;

    // 0x181271c8c: sub r14d, dword ptr [rbp - 0x120]
    r14 = t240;

    // 0x181271c93: mov r13, qword ptr [rbp - 0x148]
    r13 = v19890;

    // 0x181271c9a: sub r14d, r13d
    r14 = t240;

    // 0x181271ca3: add r14d, ecx
    r14 = t240;

    // 0x181271ca6: sub r14d, r10d
    r14 = t240;

    // 0x181271ca9: mov r8, qword ptr [rbp - 0x230]
    r8 = v20253;

    // 0x181271cb0: sub r14d, r8d
    r14 = t240;

    // 0x181271cb3: add r14d, dword ptr [rbp - 0xb8]
    r14 = t241;

    // 0x181271cba: sub r14d, r9d
    r14 = t241;

    // 0x181271cbd: sub r14d, esi
    r14 = t241;

    // 0x181271cc3: mov esi, r14d
    rsi = t241;

    // 0x181271cc6: and esi, r11d
    rsi = t242;

    // 0x181271ccf: mov esi, dword ptr [rbp - 0x140]
    rsi = t221;

    // 0x181271d4e: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v18529;

    // 0x181271d96: sub r14d, edi
    r14 = t241;

    // 0x181271d99: mov ecx, r14d
    rcx = t241;

    // 0x181271d9c: and ecx, edx
    rcx = t243;

    // 0x181271da4: mov edi, dword ptr [rbp - 0x318]
    rdi = t231;

    // 0x181271db1: mov edx, r14d
    rdx = t241;

    // 0x181271db4: adc dx, 0
    rdx = t244;

    // 0x181271db8: mov esi, dword ptr [rbp - 0xbc]
    rsi = t245;

    // 0x181271dbe: mov r8, qword ptr [rbp - 0x68]
    r8 = v18628;

    // 0x181271dc2: or r8d, esi
    r8 = t246;

    // 0x181271dc5: neg r8d
    r8 = t247;

    // 0x181271dd1: sete cl
    rcx = t248;

    // 0x181271dda: mov ebx, ecx
    rbx = t249;

    // 0x181271ddc: and ebx, esi
    rbx = t250;

    // 0x181271de7: seta cl
    rcx = t251;

    // 0x181271df5: mov edi, dword ptr [rbp - 0xb0]
    rdi = t230;

    // 0x181271dfb: and edi, esi
    rdi = t252;

    // 0x181271dfd: or ebx, ecx
    rbx = t253;

    // 0x181271e05: add r14d, r14d
    r14 = t254;

    // 0x181271e08: and r14d, 0x2e8
    r14 = t255;

    // 0x181271e0f: add edx, 0x174
    rdx = t256;

    // 0x181271e15: mov esi, edx
    rsi = t256;

    // 0x181271e1c: and esi, ecx
    rsi = t257;

    // 0x181271e24: sub edx, ebx
    rdx = t258;

    // 0x181271e26: sub edx, r14d
    rdx = t259;

    // 0x181271e29: and ecx, edx
    rcx = t260;

    // 0x181271e31: shl edx, 0x14
    rdx = t261;

    // 0x181271e34: or edi, edx
    rdi = t262;

    // 0x181271e4a: mov rsi, qword ptr [rbp - 0x388]
    rsi = v9970;

    // 0x181271e60: mov r10, qword ptr [rbp - 0x170]
    r10 = v11988;

    // 0x181271e67: mov rcx, qword ptr [rbp - 0x168]
    rcx = v15376;

    // 0x181271e7a: mov rax, qword ptr [rbp - 0x38]
    rax = v9992;

    // 0x181271e9b: seta dl
    rdx = t263;

    // 0x181271eb3: mov r8, qword ptr [rbp - 0x248]
    r8 = v18893;

    // 0x181271ed0: mov r11, rax
    r11 = v21554;

    // 0x181271ee7: seta dl
    rdx = t263;

    // 0x181271f24: seta dl
    rdx = t263;

    // 0x181271fd1: mov r8, qword ptr [rbp - 0x98]
    r8 = v19462;

    // 0x181272069: mov rbx, qword ptr [rbp - 0x78]
    rbx = v21630;

    // 0x1812720c6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v20232;

    // 0x181272113: mov r10, qword ptr [rbp - 0x170]
    r10 = v11988;

    // 0x181272131: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v21554;

    // 0x1812721f9: mov r10, qword ptr [rbp - 0x168]
    r10 = v21443;

    // 0x18127220f: mov rsi, r9
    rsi = v22267;

    // 0x18127225b: mov edx, dword ptr [rbp - 0x54]
    rdx = t242;

    // 0x181272265: seta dl
    rdx = t264;

    // 0x181272268: mov r9d, dword ptr [rbp - 0x1ec]
    r9 = t265;

    // 0x18127226f: and r9b, byte ptr [rbp - 0x158]
    r9 = t266;

    // 0x181272276: mov ebx, dword ptr [rbp - 0x218]
    rbx = t267;

    // 0x18127227c: or bl, r9b
    rbx = t268;

    // 0x18127227f: add r15d, dword ptr [rbp - 0xb8]
    r15 = t239;

    // 0x18127228d: sete r15b
    r15 = t269;

    // 0x181272291: and r15b, bl
    r15 = t270;

    // 0x181272294: or r15b, dl
    r15 = t271;

    // 0x1812722d4: mov r13, qword ptr [rbp - 0x38]
    r13 = v21479;

    // 0x1812722dc: mov r9, qword ptr [rbp - 0x78]
    r9 = v21630;

    // 0x1812722fb: mov bl, byte ptr [rbp - 0x48]
    rbx = t272;

    // 0x181272346: mov rdx, qword ptr [rbp - 0x3b0]
    rdx = v15400;

    // 0x18127234d: add dl, byte ptr [rbp - 0x1d8]
    rdx = t273;

    // 0x181272353: add dl, r13b
    rdx = t273;

    // 0x181272356: add dl, byte ptr [rbp - 0x1a8]
    rdx = t273;

    // 0x181272364: add dl, r9b
    rdx = t273;

    // 0x181272367: sub dl, r8b
    rdx = t273;

    // 0x18127236a: sub dl, cl
    rdx = t273;

    // 0x18127236c: sub dl, byte ptr [rbp - 0x30]
    rdx = t273;

    // 0x181272376: add dl, r8b
    rdx = t273;

    // 0x181272379: add dl, bl
    rdx = t273;

    // 0x18127237b: sub dl, dil
    rdx = t273;

    // 0x181272381: sub dl, bl
    rdx = t273;

    // 0x181272383: add dl, sil
    rdx = t273;

    // 0x18127238d: sub dl, r10b
    rdx = t273;

    // 0x181272393: sub dl, sil
    rdx = t273;

    // 0x18127239a: add dl, dil
    rdx = t273;

    // 0x1812723a4: sub dl, r12b
    rdx = t273;

    // 0x1812723a7: sub dl, r11b
    rdx = t273;

    // 0x1812723aa: add dl, r15b
    rdx = t274;

    // 0x1812723ad: sub dl, r13b
    rdx = t274;

    // 0x1812723ba: sub dl, r13b
    rdx = t274;

    // 0x1812723bd: mov r15d, dword ptr [rbp - 0x230]
    r15 = t243;

    // 0x181272442: mov eax, dword ptr [rbp - 0x120]
    rax = t275;

    // 0x181272448: and al, byte ptr [rbp - 0xbc]
    rax = t276;

    // 0x18127244e: mov ecx, dword ptr [rbp - 0x140]
    rcx = t277;

    // 0x181272454: or cl, al
    rcx = t278;

    // 0x181272456: add r14d, dword ptr [rbp - 0x240]
    r14 = t279;

    // 0x181272461: neg r14d
    r14 = t280;

    // 0x18127246b: sete al
    rax = t281;

    // 0x18127246e: and al, cl
    rax = t282;

    // 0x181272470: mov edi, dword ptr [rbp - 0xd8]
    rdi = t257;

    // 0x18127247d: seta cl
    rcx = t283;

    // 0x181272480: sub dl, r9b
    rdx = t274;

    // 0x181272483: sub dl, sil
    rdx = t274;

    // 0x181272486: or cl, al
    rcx = t284;

    // 0x18127248c: lea eax, [rdx + rdx]
    rax = t285;

    // 0x18127248f: adc dl, 0
    rdx = t286;

    // 0x181272492: sub dl, cl
    rdx = t287;

    // 0x181272494: add dl, al
    rdx = t288;

    // 0x18127249b: mov ecx, dword ptr [rbp - 0xb0]
    rcx = t262;

    // 0x1812724a1: and ecx, eax
    rcx = t289;

    // 0x1812724a3: inc dl
    rdx = t290;

    // 0x1812724a5: movzx eax, dl
    rax = t291;

    // 0x1812724a8: shl eax, 0x1e
    rax = t292;

    // 0x1812724ab: or ecx, eax
    rcx = t293;

    // 0x1812724bd: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v7432;

    // 0x1812724d4: mov rdx, qword ptr [rbp - 0x3b8]
    rdx = v15957;

    // 0x1812724db: add rdx, rax
    rdx = t294;

    // 0x1812724de: add rax, qword ptr [rbp - 0x390]
    rax = t295;

    // 0x1812724ed: sub rax, rdx
    rax = v23532;

    // 0x1812724f0: imul rax, qword ptr [rbp - 0x128]
    rax = v23544;

    // 0x1812724f8: add rsi, qword ptr [rbp - 0x250]
    rsi = t296;

    // 0x1812724ff: add rsi, rdx
    rsi = v23556;

    // 0x181272502: mov r10, rsi
    r10 = v23564;

    // 0x18127250f: mov rbx, qword ptr [rbp - 0x298]
    rbx = v7354;

    // 0x181272516: mov r9, rbx
    r9 = v23576;

    // 0x181272520: mov rsi, r9
    rsi = v23587;

    // 0x181272529: mov r15, rcx
    r15 = v23503;

    // 0x181272532: mov r8, r9
    r8 = v23587;

    // 0x18127253f: add r10, rax
    r10 = t297;

    // 0x181272553: mov r11, rbx
    r11 = v23576;

    // 0x18127255d: mov rsi, r11
    rsi = v23669;

    // 0x181272564: mov rax, r11
    rax = v23669;

    // 0x18127258c: mov r11, rbx
    r11 = v23576;

    // 0x181272596: mov rsi, r11
    rsi = v23742;

    // 0x18127259d: mov r9, r11
    r9 = v23742;

    // 0x1812725cb: mov r10, rbx
    r10 = v23576;

    // 0x1812725ce: mov r14, rbx
    r14 = v23576;

    // 0x1812725d8: mov rsi, r10
    rsi = v23816;

    // 0x1812725df: mov r11, r10
    r11 = v23816;

    // 0x181272613: mov r13, r15
    r13 = v23602;

    // 0x18127263a: mov r9, r14
    r9 = v23807;

    // 0x181272644: mov rsi, r9
    rsi = v23938;

    // 0x18127264b: mov r10, r9
    r10 = v23938;

    // 0x18127267d: movabs rax, 0x35949548ed6712c5
    rax = 0x35949548ed6712c5;

    // 0x181272687: mov r15, qword ptr [rbp - 0x1d0]
    r15 = v12608;

    // 0x18127268e: mov rsi, r15
    rsi = v24021;

    // 0x181272691: xor rsi, rax
    rsi = v24019;

    // 0x181272698: mov rdx, rsi
    rdx = v24032;

    // 0x18127269f: mov r8, rsi
    r8 = v24032;

    // 0x1812726a2: mov r11b, byte ptr [rbp - 0x11]
    r11 = 0x4f1af19f029a02c6;

    // 0x1812726be: mov r9, r15
    r9 = v24021;

    // 0x1812726c1: xor r9, rdi
    r9 = v24074;

    // 0x1812726c8: mov rdx, r9
    rdx = v24085;

    // 0x1812726cf: mov rsi, r9
    rsi = v24085;

    // 0x1812726e4: imul rsi, rdi
    rsi = 0x7d114d27dea068ee;

    // 0x1812726eb: mov r14d, dword ptr [rbp - 0x36c]
    r14 = 0x0;

    // 0x181272703: sub r13, r12
    r13 = v24155;

    // 0x181272706: mov rcx, qword ptr [rbp - 0x3a8]
    rcx = v7055;

    // 0x18127270d: add rcx, r12
    rcx = v24165;

    // 0x181272725: imul r13, rdx
    r13 = 0x0;

    // 0x18127274d: mov r9, r15
    r9 = v24021;

    // 0x181272750: xor r9, r8
    r9 = v24253;

    // 0x181272757: mov rdx, r9
    rdx = v24264;

    // 0x18127275e: mov r10, r9
    r10 = v24264;

    // 0x181272773: and edi, r14d
    rdi = 0x0;

    // 0x181272799: mov r9, r15
    r9 = v24021;

    // 0x18127279c: xor r9, r8
    r9 = v24351;

    // 0x1812727a3: mov rdx, r9
    rdx = v24362;

    // 0x1812727aa: mov r10, r9
    r10 = v24362;

    // 0x1812727e0: mov rbx, rcx
    rbx = v24437;

    // 0x1812727e3: movabs r8, 0x1222a7669cb34e6b
    r8 = 0x1222a7669cb34e6b;

    // 0x1812727ed: xor r15, r8
    r15 = v24446;

    // 0x1812727f0: imul r15, r8
    r15 = 0xf891c6d29a760b9;

    // 0x1812727f4: mov rdx, r15
    rdx = v24455;

    // 0x1812727f7: shr rdx, 0x3c
    rdx = 0x0;

    // 0x1812727fb: mov r9, r15
    r9 = v24455;

    // 0x181272804: mov ecx, edx
    rcx = 0x0;

    // 0x181272806: shr r9, cl
    r9 = v24472;

    // 0x181272809: and ebx, edi
    rbx = 0x0;

    // 0x181272816: xor r9, rsi
    r9 = 0xce3fc025e19db947;

    // 0x181272819: sub r12, r13
    r12 = v24186;

    // 0x181272826: add r10, r12
    r10 = v24532;

    // 0x181272829: add r10, r9
    r10 = 0x11b06cac34c0142b;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t298;
    *(uint8_t*)0x7fff001fee4e = t299;
    *(uint8_t*)0x7fff001fee4d = t300;
    *(uint8_t*)0x7fff001fee4c = t301;
    *(uint8_t*)0x7fff001fee4b = t302;
    *(uint8_t*)0x7fff001fee4a = t303;
    *(uint8_t*)0x7fff001fee49 = t304;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t305;
    *(uint8_t*)0x7fff001fee7e = t306;
    *(uint8_t*)0x7fff001fee7d = t307;
    *(uint8_t*)0x7fff001fee7c = t308;
    *(uint8_t*)0x7fff001fee7b = t309;
    *(uint8_t*)0x7fff001fee7a = t310;
    *(uint8_t*)0x7fff001fee79 = t311;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t312;
    *(uint8_t*)0x7fff001fee26 = t313;
    *(uint8_t*)0x7fff001fee25 = t314;
    *(uint8_t*)0x7fff001fee24 = t315;
    *(uint8_t*)0x7fff001fee23 = t316;
    *(uint8_t*)0x7fff001fee22 = t317;
    *(uint8_t*)0x7fff001fee21 = t318;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t319;
    *(uint8_t*)0x7fff001feebe = t320;
    *(uint8_t*)0x7fff001feebd = t321;
    *(uint8_t*)0x7fff001feebc = t322;
    *(uint8_t*)0x7fff001feebb = t323;
    *(uint8_t*)0x7fff001feeba = t324;
    *(uint8_t*)0x7fff001feeb9 = t325;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t326;
    *(uint8_t*)0x7fff001feec6 = t327;
    *(uint8_t*)0x7fff001feec5 = t328;
    *(uint8_t*)0x7fff001feec4 = t329;
    *(uint8_t*)0x7fff001feec3 = t330;
    *(uint8_t*)0x7fff001feec2 = t331;
    *(uint8_t*)0x7fff001feec1 = t332;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t333;
    *(uint8_t*)0x7fff001feee6 = t334;
    *(uint8_t*)0x7fff001feee5 = t335;
    *(uint8_t*)0x7fff001feee4 = t336;
    *(uint8_t*)0x7fff001feee3 = t337;
    *(uint8_t*)0x7fff001feee2 = t338;
    *(uint8_t*)0x7fff001feee1 = t339;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t340;
    *(uint8_t*)0x7fff001feefe = t341;
    *(uint8_t*)0x7fff001feefd = t342;
    *(uint8_t*)0x7fff001feefc = t343;
    *(uint8_t*)0x7fff001feefb = t344;
    *(uint8_t*)0x7fff001feefa = t345;
    *(uint8_t*)0x7fff001feef9 = t346;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t347;
    *(uint8_t*)0x7fff001fef0e = t348;
    *(uint8_t*)0x7fff001fef0d = t349;
    *(uint8_t*)0x7fff001fef0c = t350;
    *(uint8_t*)0x7fff001fef0b = t351;
    *(uint8_t*)0x7fff001fef0a = t352;
    *(uint8_t*)0x7fff001fef09 = t353;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t354;
    *(uint8_t*)0x7fff001fef36 = t355;
    *(uint8_t*)0x7fff001fef35 = t356;
    *(uint8_t*)0x7fff001fef34 = t357;
    *(uint8_t*)0x7fff001fef33 = t358;
    *(uint8_t*)0x7fff001fef32 = t359;
    *(uint8_t*)0x7fff001fef31 = t360;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t361;
    *(uint8_t*)0x7fff001fef66 = t362;
    *(uint8_t*)0x7fff001fef65 = t363;
    *(uint8_t*)0x7fff001fef64 = t364;
    *(uint8_t*)0x7fff001fef63 = t365;
    *(uint8_t*)0x7fff001fef62 = t366;
    *(uint8_t*)0x7fff001fef61 = t367;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t368;
    *(uint8_t*)0x7fff001fef7e = t369;
    *(uint8_t*)0x7fff001fef7d = t370;
    *(uint8_t*)0x7fff001fef7c = t371;
    *(uint8_t*)0x7fff001fef7b = t372;
    *(uint8_t*)0x7fff001fef7a = t373;
    *(uint8_t*)0x7fff001fef79 = t374;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t375;
    *(uint8_t*)0x7fff001fefbe = t376;
    *(uint8_t*)0x7fff001fefbd = t377;
    *(uint8_t*)0x7fff001fefbc = t378;
    *(uint8_t*)0x7fff001fefbb = t379;
    *(uint8_t*)0x7fff001fefba = t380;
    *(uint8_t*)0x7fff001fefb9 = t381;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803eab79: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ba2fac: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ba2fbd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b01b85: push rbp
    *(uint8_t*)0x7fff001fee37 = t375;
    *(uint8_t*)0x7fff001fee36 = t376;
    *(uint8_t*)0x7fff001fee35 = t377;
    *(uint8_t*)0x7fff001fee34 = t378;
    *(uint8_t*)0x7fff001fee33 = t379;
    *(uint8_t*)0x7fff001fee32 = t380;
    *(uint8_t*)0x7fff001fee31 = t381;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b01bba: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x15a3eaf8cadf3d93;

    // 0x180b01bce: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x15a3eaf8cadf3d94;

    // 0x180b01bfa: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2872;

    // 0x180b01c0d: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0xdcf90728;

    // 0x180b01d35: cmp r9, rax
    *(bytes<0>*)<sym> = t382;

    // 0x180b01d40: and ecx, ebx
    *(bytes<0>*)<sym> = t383;

    // 0x180b01d46: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t384;
    *(uint8_t*)0x7fff001fee26 = t385;
    *(uint8_t*)0x7fff001fee25 = t386;
    *(uint8_t*)0x7fff001fee24 = t387;
    *(uint8_t*)0x7fff001fee23 = t388;
    *(uint8_t*)0x7fff001fee22 = t389;
    *(uint8_t*)0x7fff001fee21 = t390;
    *(uint64_t*)0x7fff001fee20 = v3264;

    // 0x180b01d50: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t391;
    *(uint8_t*)0x7fff001fedd6 = t392;
    *(uint8_t*)0x7fff001fedd5 = t393;
    *(uint8_t*)0x7fff001fedd4 = t394;
    *(uint8_t*)0x7fff001fedd3 = t395;
    *(uint8_t*)0x7fff001fedd2 = t396;
    *(uint8_t*)0x7fff001fedd1 = t397;
    *(uint64_t*)0x7fff001fedd0 = v3281;

    // 0x180b01d69: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9b1a07e1ac2a0296;

    // 0x180b01d7e: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9b1a07e1ac2a0295;

    // 0x180b01dee: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7d8065f12b73f7d3;

    // 0x180b01df7: mov dword ptr [rbp - 0x24], edx
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x180b01e26: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v3430;

    // 0x180b01e3a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xca90a5006e8d64da;

    // 0x180b01e7e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xecabda62c2a663e4;

    // 0x180b01e84: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3640;

    // 0x180b01eac: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t398;
    *(uint8_t*)0x7fff001fed6e = t399;
    *(uint8_t*)0x7fff001fed6d = t400;
    *(uint8_t*)0x7fff001fed6c = t401;
    *(uint8_t*)0x7fff001fed6b = t402;
    *(uint8_t*)0x7fff001fed6a = t403;
    *(uint8_t*)0x7fff001fed69 = t404;
    *(uint64_t*)0x7fff001fed68 = v3672;

    // 0x180b01ef5: imul ecx, dword ptr [r15 + 0xf0]
    *(bytes<0>*)<sym> = t405;

    // 0x180b01efd: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x180b01f01: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t406;
    *(uint8_t*)0x7fff001fed5e = t407;
    *(uint8_t*)0x7fff001fed5d = t408;
    *(uint8_t*)0x7fff001fed5c = t409;
    *(uint8_t*)0x7fff001fed5b = t410;
    *(uint8_t*)0x7fff001fed5a = t411;
    *(uint8_t*)0x7fff001fed59 = t412;
    *(uint64_t*)0x7fff001fed58 = v3766;

    // 0x180b01f18: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3794;

    // 0x180b01f2c: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3817;

    // 0x180b01fe2: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v4023;

    // 0x180b01fef: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v4040;

    // 0x180b02000: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t413;
    *(uint8_t*)0x7fff001fedde = t414;
    *(uint8_t*)0x7fff001feddd = t415;
    *(uint8_t*)0x7fff001feddc = t416;
    *(uint8_t*)0x7fff001feddb = t417;
    *(uint8_t*)0x7fff001fedda = t418;
    *(uint8_t*)0x7fff001fedd9 = t419;
    *(uint64_t*)0x7fff001fedd8 = v4062;

    // 0x180b0205e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf7b27de57c676be;

    // 0x180b02072: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4193;

    // 0x180b020a8: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t420;
    *(uint8_t*)0x7fff001fed8e = t421;
    *(uint8_t*)0x7fff001fed8d = t422;
    *(uint8_t*)0x7fff001fed8c = t423;
    *(uint8_t*)0x7fff001fed8b = t424;
    *(uint8_t*)0x7fff001fed8a = t425;
    *(uint8_t*)0x7fff001fed89 = t426;
    *(uint64_t*)0x7fff001fed88 = v4271;

    // 0x180b020d3: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc6e871913e37ab3b;

    // 0x180b020e4: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc6e871913e37ab3c;

    // 0x180b020e7: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v2796;

    // 0x180b0215c: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4472;

    // 0x180b02170: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3215;

    // 0x180b021a3: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v4563;

    // 0x180b021c3: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4610;

    // 0x180b02203: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4680;

    // 0x180b0220b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t427;
    *(uint8_t*)0x7fff001fedc6 = t428;
    *(uint8_t*)0x7fff001fedc5 = t429;
    *(uint8_t*)0x7fff001fedc4 = t430;
    *(uint8_t*)0x7fff001fedc3 = t431;
    *(uint8_t*)0x7fff001fedc2 = t432;
    *(uint8_t*)0x7fff001fedc1 = t433;
    *(uint64_t*)0x7fff001fedc0 = v4693;

    // 0x180b02216: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t434;
    *(uint8_t*)0x7fff001fedbe = t435;
    *(uint8_t*)0x7fff001fedbd = t436;
    *(uint8_t*)0x7fff001fedbc = t437;
    *(uint8_t*)0x7fff001fedbb = t438;
    *(uint8_t*)0x7fff001fedba = t439;
    *(uint8_t*)0x7fff001fedb9 = t440;
    *(uint64_t*)0x7fff001fedb8 = v4706;

    // 0x180b02221: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4719;

    // 0x180b0222f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4732;

    // 0x180b02248: mov dword ptr [rcx + r15], r14d
    *(uint32_t*)0x7fff001fed4c = 0xdcf90728;

    // 0x180b02266: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4785;

    // 0x180b02349: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5060;

    // 0x180b023c8: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4908;

    // 0x180b024c7: mov qword ptr [r9], r12
    *(uint8_t*)0x7fff001fee47 = t441;
    *(uint8_t*)0x7fff001fee46 = t442;
    *(uint8_t*)0x7fff001fee45 = t443;
    *(uint8_t*)0x7fff001fee44 = t444;
    *(uint8_t*)0x7fff001fee43 = t445;
    *(uint8_t*)0x7fff001fee42 = t446;
    *(uint8_t*)0x7fff001fee41 = t447;
    *(uint64_t*)0x7fff001fee40 = v5135;

    // 0x180b024ca: mov qword ptr [r9 + 0x38], rbx
    *(uint64_t*)0x7fff001fee78 = v5278;

    // 0x180b024ce: mov qword ptr [r9 + 0x78], rsi
    *(uint64_t*)0x7fff001feeb8 = v5347;

    // 0x180b024d2: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t448;
    *(uint8_t*)0x7fff001feec6 = t449;
    *(uint8_t*)0x7fff001feec5 = t450;
    *(uint8_t*)0x7fff001feec4 = t451;
    *(uint8_t*)0x7fff001feec3 = t452;
    *(uint8_t*)0x7fff001feec2 = t453;
    *(uint8_t*)0x7fff001feec1 = t454;
    *(uint64_t*)0x7fff001feec0 = v5465;

    // 0x180b024f5: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t455;
    *(uint8_t*)0x7fff001fefb6 = t456;
    *(uint8_t*)0x7fff001fefb5 = t457;
    *(uint8_t*)0x7fff001fefb4 = t458;
    *(uint8_t*)0x7fff001fefb3 = t459;
    *(uint8_t*)0x7fff001fefb2 = t460;
    *(uint8_t*)0x7fff001fefb1 = t461;
    *(uint64_t*)0x7fff001fefb0 = v5615;

    // 0x180b02522: mov qword ptr [r9 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v5644;

    // 0x180b02529: mov qword ptr [r9 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v5657;

    // 0x180b02568: mov qword ptr [r9 + 0x190], rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v5730;

    // 0x180b025ce: mov qword ptr [r9 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t462;
    *(uint8_t*)0x7fff001fefde = t463;
    *(uint8_t*)0x7fff001fefdd = t464;
    *(uint8_t*)0x7fff001fefdc = t465;
    *(uint8_t*)0x7fff001fefdb = t466;
    *(uint8_t*)0x7fff001fefda = t467;
    *(uint8_t*)0x7fff001fefd9 = t468;
    *(uint64_t*)0x7fff001fefd8 = v5845;

    // 0x1803f9565: call 0x180390039
    *(uint64_t*)0x7fff001fee38 = 0x1803f956a;

    // 0x1803f9572: call 0x180015e1c
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x95;
    *(uint64_t*)0x7fff001feff8 = 0x1803f9577;

    // 0x180015e1c: push rsi
    *(uint8_t*)0x7fff001feff7 = t469;
    *(uint8_t*)0x7fff001feff6 = t470;
    *(uint8_t*)0x7fff001feff5 = t471;
    *(uint8_t*)0x7fff001feff4 = t472;
    *(uint8_t*)0x7fff001feff3 = t473;
    *(uint8_t*)0x7fff001feff2 = t474;
    *(uint8_t*)0x7fff001feff1 = t475;
    *(uint64_t*)0x7fff001feff0 = v6116;

    // 0x180015e49: cmp rcx, 2
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x180015e55: test rcx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180015e81: lock cmpxchg qword ptr [rsi], rdx
    *(bytes<0>*)<sym> = v6263;
    *(bytes<0>*)<sym> = v6256;
    *(bytes<0>*)<sym> = v6263;
    *(bytes<0>*)<sym> = v6263;
    *(bytes<0>*)<sym> = v6263;
    *(uint8_t*)0x18031d91f = t476;
    *(uint8_t*)0x18031d91e = t477;
    *(uint8_t*)0x18031d91d = t478;
    *(uint8_t*)0x18031d91c = t479;
    *(uint8_t*)0x18031d91b = t480;
    *(uint8_t*)0x18031d91a = t481;
    *(uint8_t*)0x18031d919 = t482;
    *(uint64_t*)0x18031d918 = v6256;

    // 0x180015e90: call r9
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x1;
    *(uint8_t*)0x7fff001fefcb = 0x80;
    *(uint8_t*)0x7fff001fefca = 0x1;
    *(uint8_t*)0x7fff001fefc9 = 0x5e;
    *(uint64_t*)0x7fff001fefc8 = 0x180015e93;

    // 0x1803b6dd2: call 0x180390136
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x80;
    *(uint8_t*)0x7fff001fee02 = 0x3b;
    *(uint8_t*)0x7fff001fee01 = 0x6d;
    *(uint64_t*)0x7fff001fee00 = 0x1803b6dd7;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee17 = t483;
    *(uint8_t*)0x7fff001fee16 = t484;
    *(uint8_t*)0x7fff001fee15 = t485;
    *(uint8_t*)0x7fff001fee14 = t486;
    *(uint8_t*)0x7fff001fee13 = t487;
    *(uint8_t*)0x7fff001fee12 = t488;
    *(uint8_t*)0x7fff001fee11 = t489;
    *(uint64_t*)0x7fff001fee10 = v6074;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fedf8 = v6285;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6372;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v6303;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fedf0 = v6386;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fedef = t490;
    *(uint8_t*)0x7fff001fedee = t491;
    *(uint8_t*)0x7fff001feded = t492;
    *(uint8_t*)0x7fff001fedec = t493;
    *(uint8_t*)0x7fff001fedeb = t494;
    *(uint8_t*)0x7fff001fedea = t495;
    *(uint8_t*)0x7fff001fede9 = t496;
    *(uint64_t*)0x7fff001fede8 = v6108;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x1;
    *(uint8_t*)0x7fff001fee5b = 0x7f;
    *(uint8_t*)0x7fff001fee5a = 0xff;
    *(uint8_t*)0x7fff001fee59 = 0xb6;
    *(uint64_t*)0x7fff001fee58 = v6497;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x80;
    *(uint8_t*)0x7fff001fee82 = 0x31;
    *(uint8_t*)0x7fff001fee81 = 0xd9;
    *(uint64_t*)0x7fff001fee80 = v6294;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v6296;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001fee97 = t497;
    *(uint8_t*)0x7fff001fee96 = t498;
    *(uint8_t*)0x7fff001fee95 = t499;
    *(uint8_t*)0x7fff001fee94 = t500;
    *(uint8_t*)0x7fff001fee93 = t501;
    *(uint8_t*)0x7fff001fee92 = t502;
    *(uint8_t*)0x7fff001fee91 = t503;
    *(uint64_t*)0x7fff001fee90 = v6200;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feeaf = t504;
    *(uint8_t*)0x7fff001feeae = t505;
    *(uint8_t*)0x7fff001feead = t506;
    *(uint8_t*)0x7fff001feeac = t507;
    *(uint8_t*)0x7fff001feeab = t508;
    *(uint8_t*)0x7fff001feeaa = t509;
    *(uint8_t*)0x7fff001feea9 = t510;
    *(uint64_t*)0x7fff001feea8 = v6096;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feec7 = t511;
    *(uint8_t*)0x7fff001feec6 = t512;
    *(uint8_t*)0x7fff001feec5 = t513;
    *(uint8_t*)0x7fff001feec4 = t514;
    *(uint8_t*)0x7fff001feec3 = t515;
    *(uint8_t*)0x7fff001feec2 = t516;
    *(uint8_t*)0x7fff001feec1 = t517;
    *(uint64_t*)0x7fff001feec0 = v6100;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6513;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x7f;
    *(uint8_t*)0x7fff001feecc = 0xff;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x1f;
    *(uint8_t*)0x7fff001feec9 = 0xef;
    *(uint64_t*)0x7fff001feec8 = v6661;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x1;
    *(uint8_t*)0x7fff001feed3 = 0x80;
    *(uint8_t*)0x7fff001feed2 = 0x7;
    *(uint8_t*)0x7fff001feed1 = 0xad;
    *(uint64_t*)0x7fff001feed0 = v6172;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001feeff = t518;
    *(uint8_t*)0x7fff001feefe = t519;
    *(uint8_t*)0x7fff001feefd = t520;
    *(uint8_t*)0x7fff001feefc = t521;
    *(uint8_t*)0x7fff001feefb = t522;
    *(uint8_t*)0x7fff001feefa = t523;
    *(uint8_t*)0x7fff001feef9 = t524;
    *(uint64_t*)0x7fff001feef8 = v6510;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x60;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x4;
    *(uint64_t*)0x7fff001fef00 = v6110;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x1;
    *(uint8_t*)0x7fff001fef2b = 0x80;
    *(uint8_t*)0x7fff001fef2a = 0x31;
    *(uint8_t*)0x7fff001fef29 = 0xd9;
    *(uint64_t*)0x7fff001fef28 = v6218;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef47 = t525;
    *(uint8_t*)0x7fff001fef46 = t526;
    *(uint8_t*)0x7fff001fef45 = t527;
    *(uint8_t*)0x7fff001fef44 = t528;
    *(uint8_t*)0x7fff001fef43 = t529;
    *(uint8_t*)0x7fff001fef42 = t530;
    *(uint8_t*)0x7fff001fef41 = t531;
    *(uint64_t*)0x7fff001fef40 = v6120;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v6674;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fef87 = t532;
    *(uint8_t*)0x7fff001fef86 = t533;
    *(uint8_t*)0x7fff001fef85 = t534;
    *(uint8_t*)0x7fff001fef84 = t535;
    *(uint8_t*)0x7fff001fef83 = t536;
    *(uint8_t*)0x7fff001fef82 = t537;
    *(uint8_t*)0x7fff001fef81 = t538;
    *(uint64_t*)0x7fff001fef80 = v6130;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fef9f = 0x94;
    *(uint8_t*)0x7fff001fef9e = 0xd0;
    *(uint8_t*)0x7fff001fef9d = 0x49;
    *(uint8_t*)0x7fff001fef9c = 0xbb;
    *(uint8_t*)0x7fff001fef9b = 0x13;
    *(uint8_t*)0x7fff001fef9a = 0x31;
    *(uint8_t*)0x7fff001fef99 = 0x11;
    *(uint64_t*)0x7fff001fef98 = v6174;

    // 0x1803b6de1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee08 = v6940;

    // 0x1809ed7e2: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee0f = 0x82;
    *(uint8_t*)0x7fff001fee0e = 0x6c;
    *(uint8_t*)0x7fff001fee0d = 0xa7;
    *(uint8_t*)0x7fff001fee0c = 0x11;
    *(uint8_t*)0x7fff001fee0b = 0xd9;
    *(uint8_t*)0x7fff001fee0a = 0x69;
    *(uint8_t*)0x7fff001fee09 = 0xcb;
    *(uint64_t*)0x7fff001fee08 = v6973;

    // 0x1809ed7f3: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x54;
    *(uint8_t*)0x7fff001fefa6 = 0x8e;
    *(uint8_t*)0x7fff001fefa5 = 0x76;
    *(uint8_t*)0x7fff001fefa4 = 0x7f;
    *(uint8_t*)0x7fff001fefa3 = 0xf0;
    *(uint8_t*)0x7fff001fefa2 = 0x4d;
    *(uint8_t*)0x7fff001fefa1 = 0xd7;
    *(uint64_t*)0x7fff001fefa0 = v6994;

    // 0x18126f5ca: push rbp
    *(uint8_t*)0x7fff001fedf7 = t532;
    *(uint8_t*)0x7fff001fedf6 = t533;
    *(uint8_t*)0x7fff001fedf5 = t534;
    *(uint8_t*)0x7fff001fedf4 = t535;
    *(uint8_t*)0x7fff001fedf3 = t536;
    *(uint8_t*)0x7fff001fedf2 = t537;
    *(uint8_t*)0x7fff001fedf1 = t538;
    *(uint64_t*)0x7fff001fedf0 = v6130;

    // 0x18126f5d9: mov qword ptr [rbp - 0x3a8], rax
    *(uint8_t*)0x7fff001fea4f = 0x82;
    *(uint8_t*)0x7fff001fea4e = 0x6c;
    *(uint8_t*)0x7fff001fea4d = 0xa7;
    *(uint8_t*)0x7fff001fea4c = 0x11;
    *(uint8_t*)0x7fff001fea4b = 0xd9;
    *(uint8_t*)0x7fff001fea4a = 0x69;
    *(uint8_t*)0x7fff001fea49 = 0xcb;
    *(uint64_t*)0x7fff001fea48 = v7055;

    // 0x18126f60d: mov qword ptr [rbp - 0x250], r8
    *(uint8_t*)0x7fff001feba7 = t539;
    *(uint8_t*)0x7fff001feba6 = t540;
    *(uint8_t*)0x7fff001feba5 = t541;
    *(uint8_t*)0x7fff001feba4 = t542;
    *(uint8_t*)0x7fff001feba3 = t543;
    *(uint8_t*)0x7fff001feba2 = t544;
    *(uint8_t*)0x7fff001feba1 = t545;
    *(uint64_t*)0x7fff001feba0 = v7068;

    // 0x18126f614: mov qword ptr [rbp - 0x390], rdx
    *(uint8_t*)0x7fff001fea67 = t546;
    *(uint8_t*)0x7fff001fea66 = t547;
    *(uint8_t*)0x7fff001fea65 = t548;
    *(uint8_t*)0x7fff001fea64 = t549;
    *(uint8_t*)0x7fff001fea63 = t550;
    *(uint8_t*)0x7fff001fea62 = t551;
    *(uint8_t*)0x7fff001fea61 = t552;
    *(uint64_t*)0x7fff001fea60 = v7087;

    // 0x18126f637: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x94fdccdd7be01dc5;

    // 0x18126f63e: mov qword ptr [rbp - 0x4b0], rdi
    *(uint8_t*)0x7fff001fe947 = 0x0;
    *(uint8_t*)0x7fff001fe946 = 0x0;
    *(uint8_t*)0x7fff001fe945 = 0x0;
    *(uint8_t*)0x7fff001fe944 = 0x0;
    *(uint8_t*)0x7fff001fe943 = 0x0;
    *(uint8_t*)0x7fff001fe942 = 0x0;
    *(uint8_t*)0x7fff001fe941 = 0x0;
    *(uint64_t*)0x7fff001fe940 = v7152;

    // 0x18126f64f: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x94fdccdd7be01dc6;

    // 0x18126f655: mov byte ptr [rbp - 0x12], bl
    *(uint8_t*)0x7fff001fedde = 0x0;

    // 0x18126f664: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xc736dd1b0629018a;

    // 0x18126f66b: mov dword ptr [rbp - 0x36c], edi
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint32_t*)0x7fff001fea84 = 0x0;

    // 0x18126f67b: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xc736dd1b06290189;

    // 0x18126f689: mov qword ptr [rbp - 0x398], rdx
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v7221;

    // 0x18126f6a2: mov qword ptr [rbp - 0x4a0], r12
    *(uint8_t*)0x7fff001fe957 = 0x0;
    *(uint8_t*)0x7fff001fe956 = 0x0;
    *(uint8_t*)0x7fff001fe955 = 0x7f;
    *(uint8_t*)0x7fff001fe954 = 0xff;
    *(uint8_t*)0x7fff001fe953 = 0x0;
    *(uint8_t*)0x7fff001fe952 = 0x1f;
    *(uint8_t*)0x7fff001fe951 = 0xee;
    *(uint64_t*)0x7fff001fe950 = v6936;

    // 0x18126f6ae: mov qword ptr [rbp - 0x498], rcx
    *(uint8_t*)0x7fff001fe95f = t553;
    *(uint8_t*)0x7fff001fe95e = t554;
    *(uint8_t*)0x7fff001fe95d = t555;
    *(uint8_t*)0x7fff001fe95c = t556;
    *(uint8_t*)0x7fff001fe95b = t557;
    *(uint8_t*)0x7fff001fe95a = t558;
    *(uint8_t*)0x7fff001fe959 = t559;
    *(uint64_t*)0x7fff001fe958 = v7276;

    // 0x18126f6ba: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v7289;

    // 0x18126f6c6: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x1;
    *(uint8_t*)0x7fff001fea53 = 0x7f;
    *(uint8_t*)0x7fff001fea52 = 0xff;
    *(uint8_t*)0x7fff001fea51 = 0xb6;
    *(uint64_t*)0x7fff001fea50 = v7302;

    // 0x18126f6d2: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x1;
    *(uint8_t*)0x7fff001feb7b = 0x80;
    *(uint8_t*)0x7fff001feb7a = 0x31;
    *(uint8_t*)0x7fff001feb79 = 0xd9;
    *(uint64_t*)0x7fff001feb78 = v7315;

    // 0x18126f6e1: mov qword ptr [rbp - 0x490], rcx
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x0;
    *(uint8_t*)0x7fff001fe964 = 0x0;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x0;
    *(uint8_t*)0x7fff001fe961 = 0x0;
    *(uint64_t*)0x7fff001fe960 = v7328;

    // 0x18126f6f0: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb4f = t560;
    *(uint8_t*)0x7fff001feb4e = t561;
    *(uint8_t*)0x7fff001feb4d = t562;
    *(uint8_t*)0x7fff001feb4c = t563;
    *(uint8_t*)0x7fff001feb4b = t564;
    *(uint8_t*)0x7fff001feb4a = t565;
    *(uint8_t*)0x7fff001feb49 = t566;
    *(uint64_t*)0x7fff001feb48 = v7341;

    // 0x18126f6ff: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x1;
    *(uint8_t*)0x7fff001feb5b = 0x80;
    *(uint8_t*)0x7fff001feb5a = 0x7;
    *(uint8_t*)0x7fff001feb59 = 0xad;
    *(uint64_t*)0x7fff001feb58 = v7354;

    // 0x18126f70e: mov qword ptr [rbp - 0x4a8], rcx
    *(uint8_t*)0x7fff001fe94f = 0x0;
    *(uint8_t*)0x7fff001fe94e = 0x0;
    *(uint8_t*)0x7fff001fe94d = 0x0;
    *(uint8_t*)0x7fff001fe94c = 0x1;
    *(uint8_t*)0x7fff001fe94b = 0x80;
    *(uint8_t*)0x7fff001fe94a = 0x31;
    *(uint8_t*)0x7fff001fe949 = 0xd9;
    *(uint64_t*)0x7fff001fe948 = v7367;

    // 0x18126f725: mov qword ptr [rbp - 0x4b8], rcx
    *(uint8_t*)0x7fff001fe93f = 0x94;
    *(uint8_t*)0x7fff001fe93e = 0xd0;
    *(uint8_t*)0x7fff001fe93d = 0x49;
    *(uint8_t*)0x7fff001fe93c = 0xbb;
    *(uint8_t*)0x7fff001fe93b = 0x13;
    *(uint8_t*)0x7fff001fe93a = 0x31;
    *(uint8_t*)0x7fff001fe939 = 0x11;
    *(uint64_t*)0x7fff001fe938 = v7382;

    // 0x18126f736: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v7380;

    // 0x18126f7c1: mov qword ptr [rbp - 0x478], rax
    *(uint8_t*)0x7fff001fe97f = 0x38;
    *(uint8_t*)0x7fff001fe97e = 0x9d;
    *(uint8_t*)0x7fff001fe97d = 0x48;
    *(uint8_t*)0x7fff001fe97c = 0x17;
    *(uint8_t*)0x7fff001fe97b = 0xc7;
    *(uint8_t*)0x7fff001fe97a = 0xcf;
    *(uint8_t*)0x7fff001fe979 = 0x43;
    *(uint64_t*)0x7fff001fe978 = v7550;

    // 0x18126f7e9: mov byte ptr [rbp - 0x11], r14b
    *(uint8_t*)0x7fff001feddf = 0xc6;

    // 0x18126f802: mov qword ptr [rbp - 0x408], r9
    *(uint8_t*)0x7fff001fe9ef = 0xe3;
    *(uint8_t*)0x7fff001fe9ee = 0xe7;
    *(uint8_t*)0x7fff001fe9ed = 0xd3;
    *(uint8_t*)0x7fff001fe9ec = 0x97;
    *(uint8_t*)0x7fff001fe9eb = 0xa4;
    *(uint8_t*)0x7fff001fe9ea = 0xbc;
    *(uint8_t*)0x7fff001fe9e9 = 0x7b;
    *(uint64_t*)0x7fff001fe9e8 = v7546;

    // 0x18126f816: mov qword ptr [rbp - 0x480], rcx
    *(uint8_t*)0x7fff001fe977 = 0x87;
    *(uint8_t*)0x7fff001fe976 = 0x4a;
    *(uint8_t*)0x7fff001fe975 = 0x15;
    *(uint8_t*)0x7fff001fe974 = 0x64;
    *(uint8_t*)0x7fff001fe973 = 0xb8;
    *(uint8_t*)0x7fff001fe972 = 0xa6;
    *(uint8_t*)0x7fff001fe971 = 0xb;
    *(uint64_t*)0x7fff001fe970 = v7651;

    // 0x18126f880: mov qword ptr [rbp - 0x470], rcx
    *(uint8_t*)0x7fff001fe987 = 0x25;
    *(uint8_t*)0x7fff001fe986 = 0xb6;
    *(uint8_t*)0x7fff001fe985 = 0xb1;
    *(uint8_t*)0x7fff001fe984 = 0x51;
    *(uint8_t*)0x7fff001fe983 = 0x20;
    *(uint8_t*)0x7fff001fe982 = 0xa4;
    *(uint8_t*)0x7fff001fe981 = 0x8f;
    *(uint64_t*)0x7fff001fe980 = v7768;

    // 0x18126f8c0: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v7843;

    // 0x18126f906: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v7919;

    // 0x18126f93f: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fecef = 0xaf;
    *(uint8_t*)0x7fff001fecee = 0xa1;
    *(uint8_t*)0x7fff001feced = 0x9f;
    *(uint8_t*)0x7fff001fecec = 0x73;
    *(uint64_t*)0x7fff001fece8 = v7985;

    // 0x18126f978: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed50 = v8057;

    // 0x18126f9b1: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fed88 = v8129;

    // 0x18126f9c2: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec3f = 0x54;
    *(uint8_t*)0x7fff001fec3e = 0x8e;
    *(uint8_t*)0x7fff001fec3d = 0x76;
    *(uint8_t*)0x7fff001fec3c = 0x7f;
    *(uint8_t*)0x7fff001fec3b = 0xf0;
    *(uint8_t*)0x7fff001fec3a = 0x4d;
    *(uint8_t*)0x7fff001fec39 = 0xd7;
    *(uint64_t*)0x7fff001fec38 = v7432;

    // 0x18126f9ee: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fed80 = v8212;

    // 0x18126fa0c: mov qword ptr [rbp - 0x450], rcx
    *(uint8_t*)0x7fff001fe9a7 = 0x85;
    *(uint8_t*)0x7fff001fe9a6 = 0x99;
    *(uint8_t*)0x7fff001fe9a5 = 0xd5;
    *(uint8_t*)0x7fff001fe9a4 = 0x65;
    *(uint8_t*)0x7fff001fe9a3 = 0xdc;
    *(uint8_t*)0x7fff001fe9a2 = 0x85;
    *(uint8_t*)0x7fff001fe9a1 = 0x9e;
    *(uint64_t*)0x7fff001fe9a0 = v8242;

    // 0x18126fa2c: mov qword ptr [rbp - 0x448], rax
    *(uint8_t*)0x7fff001fe9af = 0x0;
    *(uint8_t*)0x7fff001fe9ae = 0x0;
    *(uint8_t*)0x7fff001fe9ad = 0x0;
    *(uint8_t*)0x7fff001fe9ac = 0x0;
    *(uint8_t*)0x7fff001fe9ab = 0x0;
    *(uint8_t*)0x7fff001fe9aa = 0x0;
    *(uint8_t*)0x7fff001fe9a9 = 0x0;
    *(uint64_t*)0x7fff001fe9a8 = v8295;

    // 0x18126fa37: mov qword ptr [rbp - 0x440], rcx
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x7f;
    *(uint8_t*)0x7fff001fe9b4 = 0xff;
    *(uint8_t*)0x7fff001fe9b3 = 0x0;
    *(uint8_t*)0x7fff001fe9b2 = 0x1f;
    *(uint8_t*)0x7fff001fe9b1 = 0xeb;
    *(uint64_t*)0x7fff001fe9b0 = v8314;

    // 0x18126fa5c: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x8;

    // 0x18126fa69: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed40 = v8351;

    // 0x18126fa95: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126fa9d: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001feda8 = v8430;

    // 0x18126fabc: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v8263;

    // 0x18126faca: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126fada: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedb0 = v8529;

    // 0x18126faed: mov qword ptr [rbp - 0x438], r8
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint64_t*)0x7fff001fe9b8 = v8583;

    // 0x18126fafe: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v7790;

    // 0x18126fb09: mov qword ptr [rbp - 0x428], rax
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v8622;

    // 0x18126fb1d: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v7247;

    // 0x18126fb28: mov qword ptr [rbp - 0x430], rcx
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x7f;
    *(uint8_t*)0x7fff001fe9c4 = 0xff;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x1f;
    *(uint8_t*)0x7fff001fe9c1 = 0xeb;
    *(uint64_t*)0x7fff001fe9c0 = v8666;

    // 0x18126fb40: mov dword ptr [rbp - 0x370], eax
    *(uint8_t*)0x7fff001fea83 = 0x93;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x5;
    *(uint8_t*)0x7fff001fea80 = 0xd2;
    *(uint32_t*)0x7fff001fea80 = 0x930005d2;

    // 0x18126fb4d: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0xc;

    // 0x18126fb61: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126fb77: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126fbb0: mov dword ptr [rbp - 0x374], ecx
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint32_t*)0x7fff001fea7c = 0x0;

    // 0x18126fbb9: mov qword ptr [rbp - 0x488], r9
    *(uint8_t*)0x7fff001fe96f = 0x0;
    *(uint8_t*)0x7fff001fe96e = 0x0;
    *(uint8_t*)0x7fff001fe96d = 0x0;
    *(uint8_t*)0x7fff001fe96c = 0x0;
    *(uint8_t*)0x7fff001fe96b = 0x0;
    *(uint8_t*)0x7fff001fe96a = 0x0;
    *(uint8_t*)0x7fff001fe969 = 0x0;
    *(uint64_t*)0x7fff001fe968 = v8875;

    // 0x18126fbc7: mov qword ptr [rbp - 0x418], rdi
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v8839;

    // 0x18126fbd5: mov qword ptr [rbp - 0x410], rax
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v8915;

    // 0x18126fbed: mov qword ptr [rbp - 0x420], rcx
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x7f;
    *(uint8_t*)0x7fff001fe9d4 = 0xff;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x1f;
    *(uint8_t*)0x7fff001fe9d1 = 0xeb;
    *(uint64_t*)0x7fff001fe9d0 = v8948;

    // 0x18126fc4b: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed00 = v9069;

    // 0x18126fc6b: mov dword ptr [rbp - 0x1a8], eax
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x18126fc77: cmp r12w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126fc82: cmp bx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126fc93: mov qword ptr [rbp - 0x248], r10
    *(uint64_t*)0x7fff001feba8 = v9065;

    // 0x18126fcb6: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126fcbc: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fed70 = v9263;

    // 0x18126fcc4: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed20 = v9276;

    // 0x18126fcd8: cmp cx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126fd09: mov dword ptr [rbp - 0x38], r10d
    *(uint32_t*)0x7fff001fedb8 = 0x102;

    // 0x18126fd1b: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v9406;

    // 0x18126fd33: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v9430;

    // 0x18126fd3c: mov dword ptr [rbp - 0x280], ebx
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint8_t*)0x7fff001feb70 = 0x0;
    *(uint32_t*)0x7fff001feb70 = 0x0;

    // 0x18126fd60: cmp word ptr [rbp - 0x148], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126fd73: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fedc0 = v9157;

    // 0x18126fd7e: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126fdb7: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126fdc2: test dword ptr [rbp - 0xd0], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126fdd0: mov dword ptr [rbp - 0xd0], edi
    *(uint32_t*)0x7fff001fed20 = 0x1;

    // 0x18126fdde: cmp dx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126fdef: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126fe25: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126fe39: cmp word ptr [rbp - 0x38], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126fe91: mov qword ptr [rbp - 0x388], rax
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v9970;

    // 0x18126fea5: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedb8 = v9992;

    // 0x18126feaf: mov dword ptr [rbp - 0x360], eax
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint8_t*)0x7fff001fea90 = 0x0;
    *(uint32_t*)0x7fff001fea90 = 0x0;

    // 0x18126febc: mov dword ptr [rbp - 0x35c], r8d
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint32_t*)0x7fff001fea94 = 0x0;

    // 0x18126fecc: cmp word ptr [rbp - 0x280], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126fef0: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126feff: cmp word ptr [rbp - 0x20], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126ff12: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126ff44: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126ff5a: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126ff61: cmp word ptr [rbp - 0x60], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126ff8a: test r13d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126ffb8: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fecfb = 0xd2;
    *(uint8_t*)0x7fff001fecfa = 0x24;
    *(uint8_t*)0x7fff001fecf9 = 0x9;
    *(uint8_t*)0x7fff001fecf8 = 0x82;
    *(uint32_t*)0x7fff001fecf8 = 0xd2240982;

    // 0x18126ffd0: cmp esi, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x10;

    // 0x18126fff0: cmp ecx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270012: cmp dword ptr [rbp - 0xa8], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127006c: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x181270075: mov qword ptr [rbp - 0x150], rdi
    *(uint64_t*)0x7fff001feca0 = v10639;

    // 0x181270083: mov qword ptr [rbp - 0x460], rsi
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x0;
    *(uint8_t*)0x7fff001fe993 = 0x0;
    *(uint8_t*)0x7fff001fe992 = 0x0;
    *(uint8_t*)0x7fff001fe991 = 0x0;
    *(uint64_t*)0x7fff001fe990 = v10537;

    // 0x181270095: mov qword ptr [rbp - 0x458], rcx
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x0;
    *(uint8_t*)0x7fff001fe99b = 0x0;
    *(uint8_t*)0x7fff001fe99a = 0x0;
    *(uint8_t*)0x7fff001fe999 = 0x0;
    *(uint64_t*)0x7fff001fe998 = v10679;

    // 0x1812700b1: mov qword ptr [rbp - 0x468], rax
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x7f;
    *(uint8_t*)0x7fff001fe98c = 0xff;
    *(uint8_t*)0x7fff001fe98b = 0x0;
    *(uint8_t*)0x7fff001fe98a = 0x1f;
    *(uint8_t*)0x7fff001fe989 = 0xeb;
    *(uint64_t*)0x7fff001fe988 = v10712;

    // 0x1812700ec: mov dword ptr [rbp - 0x368], eax
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint8_t*)0x7fff001fea88 = 0x0;
    *(uint32_t*)0x7fff001fea88 = 0x0;

    // 0x181270123: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10799;

    // 0x181270132: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fedd0 = v10899;

    // 0x181270140: mov dword ptr [rbp - 0x284], esi
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint32_t*)0x7fff001feb6c = 0x0;

    // 0x18127014d: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001fed68 = v10942;

    // 0x18127016f: cmp r9w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270176: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001feda0 = v11014;

    // 0x181270189: mov dword ptr [rbp - 0x170], eax
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x181270194: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127019a: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x18127019f: cmp r10w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812701bd: mov qword ptr [rbp - 0x1d8], rcx
    *(uint64_t*)0x7fff001fec18 = v11139;

    // 0x1812701cd: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270220: mov qword ptr [rbp - 0x380], rax
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v11278;

    // 0x181270229: mov dword ptr [rbp - 0x354], edi
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint32_t*)0x7fff001fea9c = 0x0;

    // 0x181270261: cmp dword ptr [rbp - 0x80], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127028f: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812702ae: cmp word ptr [rbp - 0x88], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812702cd: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127032a: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127032f: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x181270337: test dword ptr [rbp - 0x1d8], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270355: cmp r13w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270369: test r14d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127039c: mov dword ptr [rbp - 0x1d0], eax
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x1812703ae: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812703c1: cmp word ptr [rbp - 0xe0], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270410: mov dword ptr [rbp - 0xe0], r14d
    *(uint32_t*)0x7fff001fed10 = 0x205;

    // 0x181270423: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v11988;

    // 0x18127042d: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v11607;

    // 0x181270436: mov qword ptr [rbp - 0x1d8], rbx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v12021;

    // 0x18127044b: mov dword ptr [rbp - 0x358], ebx
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint8_t*)0x7fff001fea98 = 0x0;
    *(uint32_t*)0x7fff001fea98 = 0x0;

    // 0x18127045c: cmp word ptr [rbp - 0x28], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270476: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270485: cmp r13w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127049c: test esi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812704d1: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812704e9: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270515: cmp word ptr [rbp - 0xe0], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270566: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001feceb = 0x60;
    *(uint8_t*)0x7fff001fecea = 0x5c;
    *(uint8_t*)0x7fff001fece9 = 0xc3;
    *(uint32_t*)0x7fff001fece8 = 0x605cc397;

    // 0x18127057f: cmp edi, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127059a: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812705be: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270600: mov qword ptr [rbp - 0x3f8], rdi
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v12580;

    // 0x181270612: mov qword ptr [rbp - 0x3f0], rax
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v12650;

    // 0x18127062e: mov qword ptr [rbp - 0x400], rcx
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x7f;
    *(uint8_t*)0x7fff001fe9f4 = 0xff;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x1f;
    *(uint8_t*)0x7fff001fe9f1 = 0xeb;
    *(uint64_t*)0x7fff001fe9f0 = v12683;

    // 0x181270690: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001feda0 = v12817;

    // 0x1812706cb: cmp r8w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812706d5: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812706e6: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed50 = v12864;

    // 0x181270700: cmp ax, dx
    *(bytes<0>*)<sym> = 0xf7;

    // 0x181270714: cmp bx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127071b: mov dword ptr [rbp - 0x68], r8d
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x181270750: mov qword ptr [rbp - 0x1d0], r15
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v12608;

    // 0x181270764: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fede0 = v13163;

    // 0x18127076a: mov dword ptr [rbp - 0x350], edx
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint8_t*)0x7fff001feaa0 = 0x0;
    *(uint32_t*)0x7fff001feaa0 = 0x0;

    // 0x181270770: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12606;

    // 0x18127077e: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed58 = v13212;

    // 0x181270787: mov dword ptr [rbp - 0x27c], edx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint32_t*)0x7fff001feb74 = 0x0;

    // 0x1812707ae: cmp word ptr [rbp - 0x54], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812707c1: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed10 = v12934;

    // 0x1812707ce: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812707e6: mov qword ptr [rbp - 0x290], rdx
    *(uint64_t*)0x7fff001feb60 = v13373;

    // 0x1812707fd: mov dword ptr [rbp - 0x100], edx
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x181270809: cmp r14w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127081b: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127083d: cmp ax, r14w
    *(bytes<0>*)<sym> = 0x3a8;

    // 0x181270856: mov dword ptr [rbp - 0x180], ecx
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x18127085f: cmp word ptr [rbp - 0x178], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270873: test esi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812708ad: mov dword ptr [rbp - 0x348], edi
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint8_t*)0x7fff001feaa8 = 0x0;
    *(uint32_t*)0x7fff001feaa8 = 0x0;

    // 0x1812708d0: mov dword ptr [rbp - 0x34c], edi
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint32_t*)0x7fff001feaa4 = 0x0;

    // 0x1812708db: mov dword ptr [rbp - 0x344], eax
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint32_t*)0x7fff001feaac = 0x0;

    // 0x1812708f1: mov dword ptr [rbp - 0x178], edx
    *(uint32_t*)0x7fff001fec78 = 0x18f;

    // 0x181270900: cmp word ptr [rbp - 0x27c], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127091f: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270939: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127094d: test r13d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270965: cmp r15w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127097a: test esi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270988: cmp dx, di
    *(bytes<0>*)<sym> = 0x18f;

    // 0x1812709b9: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fedeb = 0xd8;
    *(uint8_t*)0x7fff001fedea = 0xfe;
    *(uint8_t*)0x7fff001fede9 = 0xa0;
    *(uint32_t*)0x7fff001fede8 = 0xd8fea0f7;

    // 0x1812709cd: cmp esi, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x18;

    // 0x1812709ed: cmp ecx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270a0f: cmp dword ptr [rbp - 0xa8], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270a53: mov edx, eax
    *(bytes<0>*)<sym> = t567;

    // 0x181270a5f: lea ecx, [rdi + rdx]
    *(bytes<0>*)<sym> = t568;

    // 0x181270a6c: mov dword ptr [rbp - 0x364], ecx
    *(uint8_t*)0x7fff001fea8f = t569;
    *(uint8_t*)0x7fff001fea8e = t570;
    *(uint8_t*)0x7fff001fea8d = t571;
    *(uint8_t*)0x7fff001fea8c = t572;
    *(uint32_t*)0x7fff001fea8c = v14255;

    // 0x181270a7b: mov qword ptr [rbp - 0x3e8], rsi
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint64_t*)0x7fff001fea08 = v14196;

    // 0x181270a8d: mov qword ptr [rbp - 0x3d8], rax
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v14302;

    // 0x181270aa9: mov qword ptr [rbp - 0x3e0], rcx
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x7f;
    *(uint8_t*)0x7fff001fea14 = 0xff;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x1f;
    *(uint8_t*)0x7fff001fea11 = 0xeb;
    *(uint64_t*)0x7fff001fea10 = v14335;

    // 0x181270abe: mov ecx, r10d
    *(bytes<0>*)<sym> = t573;

    // 0x181270ac1: and ecx, eax
    *(bytes<0>*)<sym> = t574;

    // 0x181270ac3: mov dword ptr [rbp - 0x1c0], ecx
    *(uint8_t*)0x7fff001fec33 = t575;
    *(uint8_t*)0x7fff001fec32 = t576;
    *(uint8_t*)0x7fff001fec31 = t577;
    *(uint32_t*)0x7fff001fec30 = v14366;

    // 0x181270ac9: and edx, eax
    *(bytes<0>*)<sym> = t578;

    // 0x181270ad0: and ebx, eax
    *(bytes<0>*)<sym> = t578;

    // 0x181270ada: and eax, 4
    *(bytes<0>*)<sym> = t579;

    // 0x181270add: add eax, eax
    *(bytes<0>*)<sym> = t580;

    // 0x181270adf: add edi, 4
    *(bytes<0>*)<sym> = t581;

    // 0x181270ae2: mov qword ptr [rbp - 0x3d0], rcx
    *(uint8_t*)0x7fff001fea27 = t582;
    *(uint8_t*)0x7fff001fea26 = t583;
    *(uint8_t*)0x7fff001fea25 = t584;
    *(uint8_t*)0x7fff001fea24 = t585;
    *(uint8_t*)0x7fff001fea23 = t569;
    *(uint8_t*)0x7fff001fea22 = t570;
    *(uint8_t*)0x7fff001fea21 = t571;
    *(uint64_t*)0x7fff001fea20 = v14389;

    // 0x181270ae9: and edi, r15d
    *(bytes<0>*)<sym> = t586;

    // 0x181270aec: neg eax
    *(bytes<0>*)<sym> = t587;

    // 0x181270aee: add ecx, eax
    *(bytes<0>*)<sym> = t588;

    // 0x181270af0: add ecx, 4
    *(bytes<0>*)<sym> = t589;

    // 0x181270af3: and ecx, r15d
    *(bytes<0>*)<sym> = t590;

    // 0x181270b01: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint64_t*)0x7fff001fec28 = v14487;

    // 0x181270b0b: mov r9d, r10d
    *(bytes<0>*)<sym> = t573;

    // 0x181270b0e: shr r9d, 0xa
    *(bytes<0>*)<sym> = t591;

    // 0x181270b18: and esi, r15d
    *(bytes<0>*)<sym> = t592;

    // 0x181270b1b: mov dword ptr [rbp - 0x218], esi
    *(uint8_t*)0x7fff001febdb = t593;
    *(uint8_t*)0x7fff001febda = t594;
    *(uint8_t*)0x7fff001febd9 = t595;
    *(uint8_t*)0x7fff001febd8 = t596;
    *(uint32_t*)0x7fff001febd8 = v14531;

    // 0x181270b2d: mov r9d, r10d
    *(bytes<0>*)<sym> = t573;

    // 0x181270b30: shr r9d, 9
    *(bytes<0>*)<sym> = t597;

    // 0x181270b34: mov dword ptr [rbp - 0x210], r9d
    *(uint8_t*)0x7fff001febe3 = t598;
    *(uint8_t*)0x7fff001febe2 = t599;
    *(uint8_t*)0x7fff001febe1 = t600;
    *(uint8_t*)0x7fff001febe0 = t601;
    *(uint32_t*)0x7fff001febe0 = v14565;

    // 0x181270b41: cmp r8w, dx
    *(bytes<0>*)<sym> = t602;

    // 0x181270b4c: cmp bx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270b53: mov dword ptr [rbp - 0x70], r8d
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x181270b5b: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fed8f = t603;
    *(uint8_t*)0x7fff001fed8e = t604;
    *(uint8_t*)0x7fff001fed8d = t605;
    *(uint8_t*)0x7fff001fed8c = t606;
    *(uint8_t*)0x7fff001fed8b = t607;
    *(uint8_t*)0x7fff001fed8a = t608;
    *(uint8_t*)0x7fff001fed89 = t609;
    *(uint64_t*)0x7fff001fed88 = v14529;

    // 0x181270b5f: add r9d, r13d
    *(bytes<0>*)<sym> = t610;

    // 0x181270b65: and edx, r15d
    *(bytes<0>*)<sym> = t611;

    // 0x181270b71: and r8d, r15d
    *(bytes<0>*)<sym> = t611;

    // 0x181270b74: mov dword ptr [rbp - 0x168], r8d
    *(uint8_t*)0x7fff001fec8b = t612;
    *(uint8_t*)0x7fff001fec8a = t613;
    *(uint8_t*)0x7fff001fec89 = t614;
    *(uint32_t*)0x7fff001fec88 = v14678;

    // 0x181270b7b: cmp di, bx
    *(bytes<0>*)<sym> = t615;

    // 0x181270b85: add r9d, r9d
    *(bytes<0>*)<sym> = t616;

    // 0x181270b88: and r9d, 0x52
    *(bytes<0>*)<sym> = t617;

    // 0x181270b8f: cmp cx, di
    *(bytes<0>*)<sym> = t618;

    // 0x181270b96: mov dword ptr [rbp - 0x28], r8d
    *(uint32_t*)0x7fff001fedc8 = t619;

    // 0x181270b9a: add ebx, 0x29
    *(bytes<0>*)<sym> = t620;

    // 0x181270b9f: sub ebx, r8d
    *(bytes<0>*)<sym> = t621;

    // 0x181270ba2: sub ebx, r9d
    *(bytes<0>*)<sym> = t622;

    // 0x181270ba8: shl ebx, 0xa
    *(bytes<0>*)<sym> = t623;

    // 0x181270bab: or ebx, ecx
    *(bytes<0>*)<sym> = t624;

    // 0x181270bad: mov dword ptr [rbp - 4], ebx
    *(uint8_t*)0x7fff001fedef = t625;
    *(uint8_t*)0x7fff001fedee = t626;
    *(uint8_t*)0x7fff001feded = t627;
    *(uint8_t*)0x7fff001fedec = t628;
    *(uint32_t*)0x7fff001fedec = v14791;

    // 0x181270bb5: and edi, ebx
    *(bytes<0>*)<sym> = t629;

    // 0x181270bb7: and r8d, ebx
    *(bytes<0>*)<sym> = t630;

    // 0x181270bba: mov dword ptr [rbp - 0xd8], r8d
    *(uint8_t*)0x7fff001fed1b = t631;
    *(uint8_t*)0x7fff001fed1a = t632;
    *(uint8_t*)0x7fff001fed19 = t633;
    *(uint32_t*)0x7fff001fed18 = v14816;

    // 0x181270bc1: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v14352;

    // 0x181270bd4: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v14844;

    // 0x181270bde: mov dword ptr [rbp - 0x188], r11d
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x181270be5: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fec7f = t634;
    *(uint8_t*)0x7fff001fec7e = t635;
    *(uint8_t*)0x7fff001fec7d = t636;
    *(uint8_t*)0x7fff001fec7c = t637;
    *(uint8_t*)0x7fff001fec7b = t638;
    *(uint8_t*)0x7fff001fec7a = t639;
    *(uint8_t*)0x7fff001fec79 = t640;
    *(uint64_t*)0x7fff001fec78 = v14258;

    // 0x181270bf3: mov ebx, ecx
    *(bytes<0>*)<sym> = t641;

    // 0x181270bf8: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed17 = t642;
    *(uint8_t*)0x7fff001fed16 = t643;
    *(uint8_t*)0x7fff001fed15 = t644;
    *(uint8_t*)0x7fff001fed14 = t645;
    *(uint8_t*)0x7fff001fed13 = t646;
    *(uint8_t*)0x7fff001fed12 = t647;
    *(uint8_t*)0x7fff001fed11 = t648;
    *(uint64_t*)0x7fff001fed10 = v14893;

    // 0x181270bff: and ebx, r15d
    *(bytes<0>*)<sym> = t649;

    // 0x181270c02: mov dword ptr [rbp - 0x33c], ebx
    *(uint8_t*)0x7fff001feab7 = t650;
    *(uint8_t*)0x7fff001feab6 = t651;
    *(uint8_t*)0x7fff001feab5 = t652;
    *(uint8_t*)0x7fff001feab4 = t653;
    *(uint32_t*)0x7fff001feab4 = v14916;

    // 0x181270c14: mov ecx, r10d
    *(bytes<0>*)<sym> = t573;

    // 0x181270c17: shr ecx, 0x13
    *(bytes<0>*)<sym> = t654;

    // 0x181270c1a: mov dword ptr [rbp - 0x334], ecx
    *(uint8_t*)0x7fff001feabf = t655;
    *(uint8_t*)0x7fff001feabe = t656;
    *(uint8_t*)0x7fff001feabd = t657;
    *(uint8_t*)0x7fff001feabc = t658;
    *(uint32_t*)0x7fff001feabc = v14950;

    // 0x181270c2a: cmp ax, dx
    *(bytes<0>*)<sym> = t659;

    // 0x181270c30: mov r15d, ecx
    *(bytes<0>*)<sym> = t660;

    // 0x181270c33: mov dword ptr [rbp - 0x158], ecx
    *(uint32_t*)0x7fff001fec98 = t660;

    // 0x181270c3c: mov qword ptr [rbp - 0x1a0], r13
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v14602;

    // 0x181270c43: lea eax, [r14 + r13]
    *(bytes<0>*)<sym> = t661;

    // 0x181270c4a: test eax, 0x3ff
    *(bytes<0>*)<sym> = t662;

    // 0x181270c53: mov r10d, r13d
    *(bytes<0>*)<sym> = t663;

    // 0x181270c56: and r10d, ecx
    *(bytes<0>*)<sym> = t664;

    // 0x181270c59: or r10d, r15d
    *(bytes<0>*)<sym> = t665;

    // 0x181270c5c: lea r15d, [r8 + r11]
    *(bytes<0>*)<sym> = t666;

    // 0x181270c60: add r15d, r10d
    *(bytes<0>*)<sym> = t667;

    // 0x181270c6c: and eax, r11d
    *(bytes<0>*)<sym> = t668;

    // 0x181270c6f: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fecdb = t669;
    *(uint8_t*)0x7fff001fecda = t670;
    *(uint8_t*)0x7fff001fecd9 = t671;
    *(uint32_t*)0x7fff001fecd8 = v15073;

    // 0x181270c81: cmp r8w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270c9a: test esi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270cb1: and eax, r11d
    *(bytes<0>*)<sym> = t668;

    // 0x181270cb4: mov dword ptr [rbp - 0x2e0], eax
    *(uint8_t*)0x7fff001feb13 = t672;
    *(uint8_t*)0x7fff001feb12 = t673;
    *(uint8_t*)0x7fff001feb11 = t674;
    *(uint32_t*)0x7fff001feb10 = v15184;

    // 0x181270cba: cmp di, r8w
    *(bytes<0>*)<sym> = t675;

    // 0x181270cc5: add r15d, r15d
    *(bytes<0>*)<sym> = t676;

    // 0x181270cc8: and r15d, 0x48
    *(bytes<0>*)<sym> = t677;

    // 0x181270cce: cmp word ptr [rbp - 0xd8], di
    *(bytes<0>*)<sym> = t678;

    // 0x181270cd8: mov edx, ecx
    *(bytes<0>*)<sym> = t679;

    // 0x181270cda: mov dword ptr [rbp - 0xd8], ecx
    *(uint32_t*)0x7fff001fed18 = t679;

    // 0x181270ce3: mov ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t619;

    // 0x181270cf0: mov r11d, r14d
    *(bytes<0>*)<sym> = t680;

    // 0x181270cf3: and r11d, ecx
    *(bytes<0>*)<sym> = t681;

    // 0x181270cf6: or r11d, edx
    *(bytes<0>*)<sym> = t682;

    // 0x181270cf9: add eax, 0x24
    *(bytes<0>*)<sym> = t683;

    // 0x181270cff: sub eax, r15d
    *(bytes<0>*)<sym> = t684;

    // 0x181270d02: sub eax, r11d
    *(bytes<0>*)<sym> = t685;

    // 0x181270d05: mov dword ptr [rbp - 0x2d8], eax
    *(uint8_t*)0x7fff001feb1b = t686;
    *(uint8_t*)0x7fff001feb1a = t687;
    *(uint8_t*)0x7fff001feb19 = t688;
    *(uint32_t*)0x7fff001feb18 = v15321;

    // 0x181270d0b: shl eax, 0x14
    *(bytes<0>*)<sym> = t689;

    // 0x181270d16: and ecx, edx
    *(bytes<0>*)<sym> = t690;

    // 0x181270d18: or ecx, eax
    *(bytes<0>*)<sym> = t691;

    // 0x181270d1a: mov dword ptr [rbp - 4], ecx
    *(uint8_t*)0x7fff001fedef = t692;
    *(uint8_t*)0x7fff001fedee = t693;
    *(uint8_t*)0x7fff001feded = t694;
    *(uint8_t*)0x7fff001fedec = t695;
    *(uint32_t*)0x7fff001fedec = v15357;

    // 0x181270d2b: mov qword ptr [rbp - 0x168], r8
    *(uint64_t*)0x7fff001fec88 = v15376;

    // 0x181270d39: mov edi, ecx
    *(bytes<0>*)<sym> = t696;

    // 0x181270d3b: shr edi, 0x1e
    *(bytes<0>*)<sym> = t697;

    // 0x181270d3e: mov qword ptr [rbp - 0x3b0], rdi
    *(uint8_t*)0x7fff001fea47 = t698;
    *(uint8_t*)0x7fff001fea46 = t699;
    *(uint8_t*)0x7fff001fea45 = t700;
    *(uint8_t*)0x7fff001fea44 = t701;
    *(uint8_t*)0x7fff001fea43 = t702;
    *(uint8_t*)0x7fff001fea42 = t703;
    *(uint8_t*)0x7fff001fea41 = t704;
    *(uint64_t*)0x7fff001fea40 = v15400;

    // 0x181270d4a: mov dword ptr [rbp - 0x338], esi
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint8_t*)0x7fff001feab8 = 0x0;
    *(uint32_t*)0x7fff001feab8 = 0x0;

    // 0x181270d50: mov eax, ecx
    *(bytes<0>*)<sym> = t696;

    // 0x181270d52: shr eax, 0x1d
    *(bytes<0>*)<sym> = t705;

    // 0x181270d57: mov dword ptr [rbp - 0x340], eax
    *(uint8_t*)0x7fff001feab3 = t706;
    *(uint8_t*)0x7fff001feab2 = t707;
    *(uint8_t*)0x7fff001feab1 = t708;
    *(uint8_t*)0x7fff001feab0 = t709;
    *(uint32_t*)0x7fff001feab0 = v15437;

    // 0x181270d6c: and r9d, eax
    *(bytes<0>*)<sym> = t710;

    // 0x181270d76: and r8d, eax
    *(bytes<0>*)<sym> = t711;

    // 0x181270d7f: cmp word ptr [rbp - 0x188], di
    *(bytes<0>*)<sym> = t712;

    // 0x181270d90: mov esi, dword ptr [rbp - 0x158]
    *(bytes<0>*)<sym> = t660;

    // 0x181270d99: add r10d, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t713;

    // 0x181270da0: test r10d, 0x3ff
    *(bytes<0>*)<sym> = t714;

    // 0x181270db7: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270dd2: test ebx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270de2: cmp r8w, r9w
    *(bytes<0>*)<sym> = t715;

    // 0x181270ded: mov edi, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t679;

    // 0x181270e02: cmp r9w, si
    *(bytes<0>*)<sym> = t716;

    // 0x181270e06: lea eax, [rcx + rcx]
    *(bytes<0>*)<sym> = t717;

    // 0x181270e0f: movzx eax, dl
    *(bytes<0>*)<sym> = t718;
    *(bytes<0>*)<sym> = t719;

    // 0x181270e12: shl eax, 0x1e
    *(bytes<0>*)<sym> = t720;

    // 0x181270e1d: and ecx, edx
    *(bytes<0>*)<sym> = t721;

    // 0x181270e1f: or ecx, eax
    *(bytes<0>*)<sym> = t722;

    // 0x181270e21: mov dword ptr [rbp - 4], ecx
    *(uint8_t*)0x7fff001fedef = t723;
    *(uint8_t*)0x7fff001fedee = t724;
    *(uint8_t*)0x7fff001feded = t725;
    *(uint8_t*)0x7fff001fedec = t726;
    *(uint32_t*)0x7fff001fedec = v15740;

    // 0x181270e35: cmp edx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x181270e55: cmp eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270e7a: cmp dword ptr [rbp - 0xa8], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181270eb9: mov qword ptr [rbp - 0x2d8], rdx
    *(uint8_t*)0x7fff001feb1f = 0x37;
    *(uint8_t*)0x7fff001feb1e = 0xbb;
    *(uint8_t*)0x7fff001feb1d = 0x14;
    *(uint8_t*)0x7fff001feb1c = 0x3e;
    *(uint8_t*)0x7fff001feb1b = 0xf9;
    *(uint8_t*)0x7fff001feb1a = 0xa9;
    *(uint8_t*)0x7fff001feb19 = 0x59;
    *(uint64_t*)0x7fff001feb18 = v15914;

    // 0x181270ed4: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001fec68 = v15942;

    // 0x181270ee5: mov qword ptr [rbp - 0x3b8], rcx
    *(uint8_t*)0x7fff001fea3f = t727;
    *(uint8_t*)0x7fff001fea3e = t728;
    *(uint8_t*)0x7fff001fea3d = t729;
    *(uint8_t*)0x7fff001fea3c = t730;
    *(uint8_t*)0x7fff001fea3b = t731;
    *(uint8_t*)0x7fff001fea3a = t732;
    *(uint8_t*)0x7fff001fea39 = t733;
    *(uint64_t*)0x7fff001fea38 = v15957;

    // 0x181270f1f: mov qword ptr [rbp - 0x2e0], rdi
    *(uint8_t*)0x7fff001feb17 = t734;
    *(uint8_t*)0x7fff001feb16 = t735;
    *(uint8_t*)0x7fff001feb15 = t736;
    *(uint8_t*)0x7fff001feb14 = t737;
    *(uint8_t*)0x7fff001feb13 = t738;
    *(uint8_t*)0x7fff001feb12 = t739;
    *(uint8_t*)0x7fff001feb11 = t740;
    *(uint64_t*)0x7fff001feb10 = v16034;

    // 0x181270f43: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001feda8 = v16086;

    // 0x181270f82: mov dword ptr [rbp - 0x78], edi
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x181270f8c: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v16193;

    // 0x181270fc5: mov r8d, edx
    *(bytes<0>*)<sym> = t741;

    // 0x181270fd1: mov qword ptr [rbp - 0x160], rdi
    *(uint64_t*)0x7fff001fec90 = v16293;

    // 0x181270ff3: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fec98 = v16354;

    // 0x181271007: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedb0 = v16392;

    // 0x18127102a: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed40 = v16474;

    // 0x181271043: and ecx, eax
    *(bytes<0>*)<sym> = t742;

    // 0x181271048: add r8d, eax
    *(bytes<0>*)<sym> = t743;

    // 0x18127104b: add ecx, ecx
    *(bytes<0>*)<sym> = t744;

    // 0x181271050: sub r8d, ecx
    *(bytes<0>*)<sym> = t745;

    // 0x18127106a: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001feda0 = v16568;

    // 0x18127107e: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed50 = v16599;

    // 0x18127109b: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed00 = v16640;

    // 0x1812710a2: mov qword ptr [rbp - 0x3c0], r15
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v15899;

    // 0x1812710bb: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v16680;

    // 0x1812710d7: mov qword ptr [rbp - 0x3c8], rax
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x7f;
    *(uint8_t*)0x7fff001fea2c = 0xff;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x1f;
    *(uint8_t*)0x7fff001fea29 = 0xeb;
    *(uint64_t*)0x7fff001fea28 = v16713;

    // 0x18127110c: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v16777;

    // 0x181271122: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint64_t*)0x7fff001fec98 = v16809;

    // 0x181271129: and dword ptr [rbp - 0x1b0], ebx
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x181271135: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedb0 = v16841;

    // 0x181271139: and r11d, ebx
    *(bytes<0>*)<sym> = t746;

    // 0x18127113c: mov dword ptr [rbp - 0xbc], r11d
    *(uint8_t*)0x7fff001fed37 = t747;
    *(uint8_t*)0x7fff001fed36 = t748;
    *(uint8_t*)0x7fff001fed35 = t749;
    *(uint8_t*)0x7fff001fed34 = t750;
    *(uint32_t*)0x7fff001fed34 = v16859;

    // 0x181271152: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v16888;

    // 0x181271159: and r14d, ebx
    *(bytes<0>*)<sym> = t746;

    // 0x18127115c: mov dword ptr [rbp - 0x1a0], r14d
    *(uint8_t*)0x7fff001fec53 = t751;
    *(uint8_t*)0x7fff001fec52 = t752;
    *(uint8_t*)0x7fff001fec51 = t753;
    *(uint32_t*)0x7fff001fec50 = v16906;

    // 0x181271163: and r10d, ebx
    *(bytes<0>*)<sym> = t754;

    // 0x181271166: mov dword ptr [rbp - 0x204], r10d
    *(uint8_t*)0x7fff001febef = t755;
    *(uint8_t*)0x7fff001febee = t756;
    *(uint8_t*)0x7fff001febed = t757;
    *(uint8_t*)0x7fff001febec = t758;
    *(uint32_t*)0x7fff001febec = v16921;

    // 0x18127116d: and r8d, ebx
    *(bytes<0>*)<sym> = t759;

    // 0x181271170: mov dword ptr [rbp - 0x200], r8d
    *(uint8_t*)0x7fff001febf3 = t760;
    *(uint8_t*)0x7fff001febf2 = t761;
    *(uint8_t*)0x7fff001febf1 = t762;
    *(uint8_t*)0x7fff001febf0 = t763;
    *(uint32_t*)0x7fff001febf0 = v16936;

    // 0x18127117f: cmp word ptr [rbp - 0x10c], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127118c: mov qword ptr [rbp - 0x1a8], rcx
    *(uint64_t*)0x7fff001fec48 = v16968;

    // 0x181271195: cmp word ptr [rbp - 0xb4], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812711a1: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fed78 = v17000;

    // 0x1812711a7: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812711b1: cmp word ptr [rbp - 0xb8], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812711bc: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1812711da: mov qword ptr [rbp - 0x2d0], rdi
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v17084;

    // 0x1812711f9: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v17116;

    // 0x181271203: mov qword ptr [rbp - 0x2c8], r9
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint64_t*)0x7fff001feb28 = v17134;

    // 0x18127120d: cmp r15w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271215: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fed80 = v17167;

    // 0x181271229: cmp ax, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271230: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x181271235: cmp ax, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127123c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v17223;

    // 0x18127125b: mov dword ptr [rbp - 0x30], ebx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x181271268: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001feda0 = v17292;

    // 0x181271297: mov qword ptr [rbp - 0x2c0], rdx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v17353;

    // 0x1812712a6: cmp word ptr [rbp - 0x110], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812712b0: mov dword ptr [rbp - 0x110], edx
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint8_t*)0x7fff001fece0 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1812712bf: cmp r9w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812712c6: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v17416;

    // 0x181271304: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v17313;

    // 0x181271316: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fedd0 = v17515;

    // 0x18127132e: mov qword ptr [rbp - 0x2b8], rsi
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint64_t*)0x7fff001feb38 = v17562;

    // 0x181271341: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127134a: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x181271352: cmp r15w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127135c: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v17627;

    // 0x1812713b0: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed50 = v17743;

    // 0x1812713c2: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v17764;

    // 0x1812713e3: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v17815;

    // 0x1812713f2: cmp word ptr [rbp - 0x1c0], si
    *(bytes<0>*)<sym> = t764;

    // 0x1812713fc: mov dword ptr [rbp - 0x158], eax
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint32_t*)0x7fff001fec98 = t765;

    // 0x181271404: cmp word ptr [rbp - 0xb0], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127140e: mov dword ptr [rbp - 0x160], eax
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x18127141d: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedb0 = v17892;

    // 0x18127142c: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed18 = v17913;

    // 0x1812714ad: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v18096;

    // 0x181271501: add ebx, dword ptr [rbp - 0x158]
    *(bytes<0>*)<sym> = t766;

    // 0x181271512: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fed8f = t767;
    *(uint8_t*)0x7fff001fed8e = t768;
    *(uint8_t*)0x7fff001fed8d = t769;
    *(uint8_t*)0x7fff001fed8c = t770;
    *(uint8_t*)0x7fff001fed8b = t771;
    *(uint8_t*)0x7fff001fed8a = t772;
    *(uint8_t*)0x7fff001fed89 = t773;
    *(uint64_t*)0x7fff001fed88 = v18261;

    // 0x18127151d: and eax, ebx
    *(bytes<0>*)<sym> = t774;

    // 0x18127151f: mov dword ptr [rbp - 0xe4], eax
    *(uint8_t*)0x7fff001fed0f = t775;
    *(uint8_t*)0x7fff001fed0e = t776;
    *(uint8_t*)0x7fff001fed0d = t777;
    *(uint8_t*)0x7fff001fed0c = t778;
    *(uint32_t*)0x7fff001fed0c = v18284;

    // 0x18127152d: cmp word ptr [rbp - 0x1a0], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271539: mov dword ptr [rbp - 0x194], eax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x1812715c2: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint64_t*)0x7fff001fed18 = v18529;

    // 0x1812715cd: and edx, ecx
    *(bytes<0>*)<sym> = t774;

    // 0x1812715cf: mov dword ptr [rbp - 0x140], edx
    *(uint8_t*)0x7fff001fecb3 = t779;
    *(uint8_t*)0x7fff001fecb2 = t780;
    *(uint8_t*)0x7fff001fecb1 = t781;
    *(uint32_t*)0x7fff001fecb0 = v18557;

    // 0x1812715db: cmp di, word ptr [rbp - 0x1a0]
    *(bytes<0>*)<sym> = t782;

    // 0x1812715f1: cmp r8w, di
    *(bytes<0>*)<sym> = t783;

    // 0x1812715f8: mov dword ptr [rbp - 0xbc], edx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = t784;
    *(uint32_t*)0x7fff001fed34 = t785;

    // 0x1812715fe: add esi, esi
    *(bytes<0>*)<sym> = t786;

    // 0x181271600: and esi, 0x2c8
    *(bytes<0>*)<sym> = t787;

    // 0x181271606: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fed8f = t788;
    *(uint8_t*)0x7fff001fed8e = t789;
    *(uint8_t*)0x7fff001fed8d = t790;
    *(uint8_t*)0x7fff001fed8c = t791;
    *(uint8_t*)0x7fff001fed8b = t792;
    *(uint8_t*)0x7fff001fed8a = t793;
    *(uint8_t*)0x7fff001fed89 = t794;
    *(uint64_t*)0x7fff001fed88 = v18628;

    // 0x18127160a: add ecx, 0x164
    *(bytes<0>*)<sym> = t795;

    // 0x181271612: sub ecx, edx
    *(bytes<0>*)<sym> = t796;

    // 0x181271614: sub ecx, esi
    *(bytes<0>*)<sym> = t797;

    // 0x181271618: shl ecx, 0xa
    *(bytes<0>*)<sym> = t798;

    // 0x18127161b: or ecx, r8d
    *(bytes<0>*)<sym> = t799;

    // 0x18127161e: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed43 = t800;
    *(uint8_t*)0x7fff001fed42 = t801;
    *(uint8_t*)0x7fff001fed41 = t802;
    *(uint32_t*)0x7fff001fed40 = v18685;

    // 0x181271660: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fede0 = v18753;

    // 0x181271669: and ebx, ecx
    *(bytes<0>*)<sym> = t803;

    // 0x18127166b: mov dword ptr [rbp - 0x318], ebx
    *(uint8_t*)0x7fff001feadb = t804;
    *(uint8_t*)0x7fff001feada = t805;
    *(uint8_t*)0x7fff001fead9 = t806;
    *(uint8_t*)0x7fff001fead8 = t807;
    *(uint32_t*)0x7fff001fead8 = v18774;

    // 0x181271671: and esi, ecx
    *(bytes<0>*)<sym> = t808;

    // 0x181271673: mov dword ptr [rbp - 0x328], esi
    *(uint8_t*)0x7fff001feacb = t809;
    *(uint8_t*)0x7fff001feaca = t810;
    *(uint8_t*)0x7fff001feac9 = t811;
    *(uint8_t*)0x7fff001feac8 = t812;
    *(uint32_t*)0x7fff001feac8 = v18789;

    // 0x18127168f: cmp word ptr [rbp - 0x18c], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127169c: mov dword ptr [rbp - 0x200], ecx
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x1812716ac: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812716ba: mov dword ptr [rbp - 0x330], ecx
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint8_t*)0x7fff001feac0 = 0x1;
    *(uint32_t*)0x7fff001feac0 = 0x1;

    // 0x1812716d4: cmp word ptr [rbp - 0x54], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812716db: mov dword ptr [rbp - 0x2d0], ecx
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint32_t*)0x7fff001feb20 = 0x0;

    // 0x1812716ee: test esi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812716f8: mov dword ptr [rbp - 0x208], r12d
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x1;
    *(uint32_t*)0x7fff001febe8 = 0x1;

    // 0x181271713: cmp r12w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127171d: mov dword ptr [rbp - 0x204], ecx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint32_t*)0x7fff001febec = 0x0;

    // 0x181271730: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127173a: mov dword ptr [rbp - 0x32c], r15d
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x1;
    *(uint32_t*)0x7fff001feac4 = 0x1;

    // 0x181271754: cmp word ptr [rbp - 0x240], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127175e: mov dword ptr [rbp - 0x210], ecx
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint8_t*)0x7fff001febe0 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x18127176e: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271779: mov dword ptr [rbp - 0x20c], r14d
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x1;
    *(uint32_t*)0x7fff001febe4 = 0x1;

    // 0x181271786: mov dword ptr [rbp - 0x60], r14d
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x181271793: cmp r11w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127179c: mov dword ptr [rbp - 0x1f8], ecx
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x0;
    *(uint32_t*)0x7fff001febf8 = 0x0;

    // 0x1812717a4: test dword ptr [rbp - 0x1f4], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812717b3: mov dword ptr [rbp - 0x1f4], ecx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x1;
    *(uint32_t*)0x7fff001febfc = 0x1;

    // 0x1812717c3: mov qword ptr [rbp - 0x248], r8
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v18893;

    // 0x1812717d3: mov dword ptr [rbp - 0x30c], edx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint32_t*)0x7fff001feae4 = 0x0;

    // 0x1812717d9: mov dword ptr [rbp - 0x150], r13d
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1812717ee: mov qword ptr [rbp - 0x238], r14
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint64_t*)0x7fff001febb8 = v19255;

    // 0x1812717fa: mov qword ptr [rbp - 0x240], rbx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v19280;

    // 0x181271808: mov dword ptr [rbp - 0x300], edi
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x0;
    *(uint32_t*)0x7fff001feaf0 = 0x0;

    // 0x18127181d: cmp r9w, word ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271829: mov dword ptr [rbp - 0x324], r12d
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint32_t*)0x7fff001feacc = 0x0;

    // 0x18127183f: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271849: mov dword ptr [rbp - 0x320], r15d
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint8_t*)0x7fff001fead0 = 0x1;
    *(uint32_t*)0x7fff001fead0 = 0x1;

    // 0x18127185a: mov dword ptr [rbp - 0x190], edi
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x181271871: mov dword ptr [rbp - 0x220], r10d
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x181271888: mov dword ptr [rbp - 0x2ec], r10d
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint32_t*)0x7fff001feb04 = 0x0;

    // 0x18127188f: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed58 = v19462;

    // 0x1812718a0: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v19490;

    // 0x1812718aa: mov dword ptr [rbp - 0x1a0], r15d
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x1812718b9: mov dword ptr [rbp - 0x2f8], r8d
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint8_t*)0x7fff001feaf8 = 0x0;
    *(uint32_t*)0x7fff001feaf8 = 0x0;

    // 0x1812718c5: mov dword ptr [rbp - 0x304], edx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint32_t*)0x7fff001feaec = 0x0;

    // 0x1812718d4: cmp r9w, word ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812718df: mov dword ptr [rbp - 0x2c0], edx
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint32_t*)0x7fff001feb30 = 0x0;

    // 0x1812718e7: test dword ptr [rbp - 0x1fc], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812718f5: mov dword ptr [rbp - 0x31c], esi
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x1;
    *(uint32_t*)0x7fff001fead4 = 0x1;

    // 0x181271903: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint64_t*)0x7fff001febc8 = v19632;

    // 0x181271912: cmp word ptr [rbp - 0x148], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127191e: mov dword ptr [rbp - 0x1fc], edx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint32_t*)0x7fff001febf4 = 0x0;

    // 0x181271936: test esi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271940: mov dword ptr [rbp - 0x2c8], r8d
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint32_t*)0x7fff001feb28 = 0x1;

    // 0x18127194d: mov dword ptr [rbp - 0x1c8], r8d
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x18127195d: cmp si, word ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271967: mov dword ptr [rbp - 0x314], edx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint32_t*)0x7fff001feadc = 0x0;

    // 0x181271970: test dword ptr [rbp - 0x1f0], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127197e: mov dword ptr [rbp - 0x310], r8d
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint8_t*)0x7fff001feae0 = 0x1;
    *(uint32_t*)0x7fff001feae0 = 0x1;

    // 0x1812719db: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint64_t*)0x7fff001feca8 = v19890;

    // 0x1812719ef: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v19917;

    // 0x1812719fd: mov dword ptr [rbp - 0x2f4], ebx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint32_t*)0x7fff001feafc = 0x0;

    // 0x181271a06: mov dword ptr [rbp - 0x2fc], r10d
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint32_t*)0x7fff001feaf4 = 0x0;

    // 0x181271a24: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271a32: mov dword ptr [rbp - 0x214], ecx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x1;
    *(uint32_t*)0x7fff001febdc = 0x1;

    // 0x181271a45: cmp dx, word ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271a4f: mov dword ptr [rbp - 0x1f0], ecx
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x181271a57: mov dword ptr [rbp - 0x18c], edi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x181271a5f: cmp dx, word ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271a6b: mov dword ptr [rbp - 0x2b8], ecx
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint32_t*)0x7fff001feb38 = 0x0;

    // 0x181271a73: test dword ptr [rbp - 0x1ec], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271a82: mov dword ptr [rbp - 0x308], ecx
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint8_t*)0x7fff001feae8 = 0x1;
    *(uint32_t*)0x7fff001feae8 = 0x1;

    // 0x181271a98: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v20121;

    // 0x181271ae2: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v20232;

    // 0x181271aef: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v20253;

    // 0x181271b00: mov qword ptr [rbp - 0x290], rsi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v20280;

    // 0x181271b0f: mov dword ptr [rbp - 0x2f0], r8d
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint8_t*)0x7fff001feb00 = 0x0;
    *(uint32_t*)0x7fff001feb00 = 0x0;

    // 0x181271b18: mov dword ptr [rbp - 0x2b0], ecx
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint32_t*)0x7fff001feb40 = 0x0;

    // 0x181271b30: cmp word ptr [rbp - 0x218], dx
    *(bytes<0>*)<sym> = t813;

    // 0x181271b3a: mov esi, ecx
    *(bytes<0>*)<sym> = t814;

    // 0x181271b3c: mov dword ptr [rbp - 0x218], ecx
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint8_t*)0x7fff001febd8 = t815;
    *(uint32_t*)0x7fff001febd8 = t814;

    // 0x181271b42: mov ecx, dword ptr [rbp - 0x158]
    *(bytes<0>*)<sym> = t765;

    // 0x181271b4c: test eax, 0x3ff
    *(bytes<0>*)<sym> = t816;

    // 0x181271b54: mov dword ptr [rbp - 0x1ec], edx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = t817;
    *(uint32_t*)0x7fff001fec04 = t818;

    // 0x181271b5a: mov eax, edx
    *(bytes<0>*)<sym> = t818;

    // 0x181271b5c: and eax, ecx
    *(bytes<0>*)<sym> = t819;

    // 0x181271b5e: or eax, esi
    *(bytes<0>*)<sym> = t820;

    // 0x181271b60: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed3b = t821;
    *(uint8_t*)0x7fff001fed3a = t822;
    *(uint8_t*)0x7fff001fed39 = t823;
    *(uint8_t*)0x7fff001fed38 = t824;
    *(uint32_t*)0x7fff001fed38 = v20419;

    // 0x181271b6e: cmp word ptr [rbp - 0xd8], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271b78: mov dword ptr [rbp - 0xb4], eax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x181271b80: test dword ptr [rbp - 0x1e4], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271b8d: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x1;

    // 0x181271c12: lea r14d, [rcx + rax]
    *(bytes<0>*)<sym> = t825;

    // 0x181271c3c: mov dword ptr [rbp - 0x1c0], edi
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x181271c44: mov dword ptr [rbp - 0x1e4], edx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint32_t*)0x7fff001fec0c = 0x0;

    // 0x181271cb3: add r14d, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t826;

    // 0x181271cc6: and esi, r11d
    *(bytes<0>*)<sym> = t827;

    // 0x181271cc9: mov dword ptr [rbp - 0x54], esi
    *(uint8_t*)0x7fff001fed9f = t828;
    *(uint8_t*)0x7fff001fed9e = t829;
    *(uint8_t*)0x7fff001fed9d = t830;
    *(uint8_t*)0x7fff001fed9c = t831;
    *(uint32_t*)0x7fff001fed9c = v20844;

    // 0x181271cd5: cmp si, word ptr [rbp - 0xe4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271ce3: mov dword ptr [rbp - 0x21c], r11d
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint32_t*)0x7fff001febd4 = 0x0;

    // 0x181271d01: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271d0b: mov dword ptr [rbp - 0x1e8], ebx
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x1;
    *(uint32_t*)0x7fff001fec08 = 0x1;

    // 0x181271d71: mov dword ptr [rbp - 0x238], edi
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x181271d7e: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x181271d87: mov dword ptr [rbp - 0x228], r12d
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x181271d93: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x181271d9c: and ecx, edx
    *(bytes<0>*)<sym> = t827;

    // 0x181271d9e: mov dword ptr [rbp - 0x230], ecx
    *(uint8_t*)0x7fff001febc3 = t832;
    *(uint8_t*)0x7fff001febc2 = t833;
    *(uint8_t*)0x7fff001febc1 = t834;
    *(uint32_t*)0x7fff001febc0 = v21160;

    // 0x181271daa: cmp di, word ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = t835;

    // 0x181271db8: mov esi, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t785;

    // 0x181271dc2: or r8d, esi
    *(bytes<0>*)<sym> = t836;

    // 0x181271dc5: neg r8d
    *(bytes<0>*)<sym> = t837;

    // 0x181271dca: test r8d, 0x3ff
    *(bytes<0>*)<sym> = t838;

    // 0x181271dd4: mov dword ptr [rbp - 0x120], ecx
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = t839;

    // 0x181271dda: mov ebx, ecx
    *(bytes<0>*)<sym> = t839;

    // 0x181271ddc: and ebx, esi
    *(bytes<0>*)<sym> = t840;

    // 0x181271de0: cmp word ptr [rbp - 0x328], di
    *(bytes<0>*)<sym> = t841;

    // 0x181271dea: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = t842;

    // 0x181271dfb: and edi, esi
    *(bytes<0>*)<sym> = t843;

    // 0x181271dfd: or ebx, ecx
    *(bytes<0>*)<sym> = t844;

    // 0x181271dff: mov dword ptr [rbp - 0x240], ebx
    *(uint8_t*)0x7fff001febb3 = t845;
    *(uint8_t*)0x7fff001febb2 = t846;
    *(uint8_t*)0x7fff001febb1 = t847;
    *(uint32_t*)0x7fff001febb0 = v21287;

    // 0x181271e05: add r14d, r14d
    *(bytes<0>*)<sym> = t848;

    // 0x181271e08: and r14d, 0x2e8
    *(bytes<0>*)<sym> = t849;

    // 0x181271e0f: add edx, 0x174
    *(bytes<0>*)<sym> = t850;

    // 0x181271e1c: and esi, ecx
    *(bytes<0>*)<sym> = t851;

    // 0x181271e1e: mov dword ptr [rbp - 0xd8], esi
    *(uint8_t*)0x7fff001fed1b = t852;
    *(uint8_t*)0x7fff001fed1a = t853;
    *(uint8_t*)0x7fff001fed19 = t854;
    *(uint32_t*)0x7fff001fed18 = v21332;

    // 0x181271e24: sub edx, ebx
    *(bytes<0>*)<sym> = t855;

    // 0x181271e26: sub edx, r14d
    *(bytes<0>*)<sym> = t856;

    // 0x181271e29: and ecx, edx
    *(bytes<0>*)<sym> = t857;

    // 0x181271e2b: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed0f = t858;
    *(uint8_t*)0x7fff001fed0e = t859;
    *(uint8_t*)0x7fff001fed0d = t860;
    *(uint8_t*)0x7fff001fed0c = t861;
    *(uint32_t*)0x7fff001fed0c = v21365;

    // 0x181271e31: shl edx, 0x14
    *(bytes<0>*)<sym> = t862;

    // 0x181271e34: or edi, edx
    *(bytes<0>*)<sym> = t863;

    // 0x181271e36: mov dword ptr [rbp - 0xb0], edi
    *(uint8_t*)0x7fff001fed43 = t864;
    *(uint8_t*)0x7fff001fed42 = t865;
    *(uint8_t*)0x7fff001fed41 = t866;
    *(uint32_t*)0x7fff001fed40 = v21388;

    // 0x181271e5a: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x181271e73: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v21443;

    // 0x181271e81: mov dword ptr [rbp - 0xc4], r9d
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x181271e8a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v21479;

    // 0x181271e94: cmp word ptr [rbp - 0x354], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271ec1: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271ed3: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v21554;

    // 0x181271ee0: cmp word ptr [rbp - 0x27c], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271f08: test ebx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271f18: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fed78 = v21630;

    // 0x181271f20: cmp r13w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271f4c: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271f8c: test dword ptr [rbp - 0x304], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271f9f: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271fb0: cmp word ptr [rbp - 0x350], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181271fdc: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181272010: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181272029: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181272049: test dword ptr [rbp - 0x2fc], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181272058: cmp r9w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127207a: mov dword ptr [rbp - 0x50], r13d
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x181272098: mov dword ptr [rbp - 0x40], edi
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1812720a6: cmp word ptr [rbp - 0x280], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812720d0: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812720e1: cmp word ptr [rbp - 0xa0], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181272103: test dword ptr [rbp - 0x2b0], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181272171: mov dword ptr [rbp - 0xf0], esi
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x1812721a4: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812721b6: cmp si, word ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812721c5: cmp si, word ptr [rbp - 0x1c0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812721e5: test dword ptr [rbp - 0x1e4], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181272248: mov dword ptr [rbp - 0xa0], ebx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x18127225e: cmp word ptr [rbp - 0x33c], dx
    *(bytes<0>*)<sym> = t867;

    // 0x181272268: mov r9d, dword ptr [rbp - 0x1ec]
    *(bytes<0>*)<sym> = t818;

    // 0x181272276: mov ebx, dword ptr [rbp - 0x218]
    *(bytes<0>*)<sym> = t814;

    // 0x181272286: test r15d, 0x3ff
    *(bytes<0>*)<sym> = t868;

    // 0x18127229d: cmp word ptr [rbp - 0x20], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812722b9: test dword ptr [rbp - 0x228], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181272340: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1812723c4: cmp r15w, word ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812723e4: test dword ptr [rbp - 0x238], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181272442: mov eax, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t839;

    // 0x18127244e: mov ecx, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = t842;

    // 0x181272456: add r14d, dword ptr [rbp - 0x240]
    *(bytes<0>*)<sym> = t869;

    // 0x181272461: neg r14d
    *(bytes<0>*)<sym> = t870;

    // 0x181272464: test r14d, 0x3ff
    *(bytes<0>*)<sym> = t871;

    // 0x181272476: cmp word ptr [rbp - 0xe4], di
    *(bytes<0>*)<sym> = t872;

    // 0x181272488: cmp di, r15w
    *(bytes<0>*)<sym> = t873;

    // 0x18127248c: lea eax, [rdx + rdx]
    *(bytes<0>*)<sym> = t874;

    // 0x1812724a1: and ecx, eax
    *(bytes<0>*)<sym> = t875;

    // 0x1812724a5: movzx eax, dl
    *(bytes<0>*)<sym> = t876;
    *(bytes<0>*)<sym> = t877;

    // 0x1812724a8: shl eax, 0x1e
    *(bytes<0>*)<sym> = t878;

    // 0x1812724ab: or ecx, eax
    *(bytes<0>*)<sym> = t879;

    // 0x1812724ad: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed43 = t880;
    *(uint8_t*)0x7fff001fed42 = t881;
    *(uint8_t*)0x7fff001fed41 = t882;
    *(uint32_t*)0x7fff001fed40 = v23486;

    // 0x181272542: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed5f = t883;
    *(uint8_t*)0x7fff001fed5e = t884;
    *(uint8_t*)0x7fff001fed5d = t885;
    *(uint8_t*)0x7fff001fed5c = t886;
    *(uint8_t*)0x7fff001fed5b = t887;
    *(uint8_t*)0x7fff001fed5a = t888;
    *(uint8_t*)0x7fff001fed59 = t889;
    *(uint64_t*)0x7fff001fed58 = v23639;

    // 0x181272622: mov dword ptr [rbp - 0x90], ebx
    *(uint8_t*)0x7fff001fed63 = 0xaa;
    *(uint8_t*)0x7fff001fed62 = 0x4e;
    *(uint8_t*)0x7fff001fed61 = 0xc5;
    *(uint32_t*)0x7fff001fed60 = 0xaa4ec582;

    // 0x18127266f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc7a1bc2c269497fa;

    // 0x1812726f5: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v24137;

    // 0x181272710: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x82;
    *(uint8_t*)0x7fff001fed56 = 0x6c;
    *(uint8_t*)0x7fff001fed55 = 0xa7;
    *(uint8_t*)0x7fff001fed54 = 0x11;
    *(uint8_t*)0x7fff001fed53 = 0xd9;
    *(uint8_t*)0x7fff001fed52 = 0x69;
    *(uint8_t*)0x7fff001fed51 = 0xcb;
    *(uint64_t*)0x7fff001fed50 = v24167;

    // 0x18127271a: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v24186;

    // 0x18127273b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fed87 = 0x38;
    *(uint8_t*)0x7fff001fed86 = 0x2c;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x49;
    *(uint8_t*)0x7fff001fed83 = 0x7d;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xd6;
    *(uint64_t*)0x7fff001fed80 = v24233;

    // 0x181272788: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fedcf = 0x34;
    *(uint8_t*)0x7fff001fedce = 0xfb;
    *(uint8_t*)0x7fff001fedcd = 0x24;
    *(uint8_t*)0x7fff001fedcc = 0x67;
    *(uint8_t*)0x7fff001fedcb = 0x2a;
    *(uint8_t*)0x7fff001fedca = 0xe8;
    *(uint8_t*)0x7fff001fedc9 = 0xb7;
    *(uint64_t*)0x7fff001fedc8 = v24331;

    // 0x1812727cf: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed07 = 0x2d;
    *(uint8_t*)0x7fff001fed06 = 0xe9;
    *(uint8_t*)0x7fff001fed05 = 0x8f;
    *(uint8_t*)0x7fff001fed04 = 0xdf;
    *(uint8_t*)0x7fff001fed03 = 0x64;
    *(uint8_t*)0x7fff001fed02 = 0x3b;
    *(uint8_t*)0x7fff001fed01 = 0x81;
    *(uint64_t*)0x7fff001fed00 = v24415;

    // 0x18127280b: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v24488;
```
