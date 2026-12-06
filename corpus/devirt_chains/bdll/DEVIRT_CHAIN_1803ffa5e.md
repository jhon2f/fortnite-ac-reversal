# Devirtualized pseudocode — chain bdll_1803ffa5e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ffa5e` |
| seed | `0x6cc6711d1189011d` |
| insns_emulated | `4000` |
| expected_insns | `2843` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x53a4eff2cd5b165c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2507 |
| raw mem_writes | 4984 |
| stmts after lifting | 5469 |
| constant-only writes before fold | 3483 |
| constant-only writes after fold  | 3483 |
| byte-stores coalesced | 299 |
| stmts killed by DCE | 2376 |
| CSE duplicate RHS avoided | 143 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.58 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x53a4eff2cd5b165e
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2053), 0x0)
    t2 = (v2877 + v2805)
    t3 = (v2884 - v2792)
    t4 = (v2903 - v2822)
    t5 = (v2919 + v2911)
    t6 = (v2962 - v2929)
    t7 = (v2978 + v2970)
    t8 = (v2952 + v2929)
    t9 = (v3023 ^ v3021)
   t10 = (v3027 * v3021)
   t11 = (v3038 >> 0x3c)
   t12 = (v3047 >> 0x20)
   t13 = (v3049 >> (zext<64>(extract<7:0>(v3040)) & 0x3f))
   t14 = (v3056 ^ v3034)
   t15 = (v3072 ^ v3070)
   t16 = (v3074 * v3070)
   t17 = (v3085 >> 0x3c)
   t18 = (v3094 >> 0x20)
   t19 = (v3096 >> (zext<64>(extract<7:0>(v3087)) & 0x3f))
   t20 = (v3063 * v3021)
   t21 = (v3103 ^ v3081)
   t22 = (v3114 * v3070)
   t23 = (v3127 ^ v3125)
   t24 = (v3140 * v3125)
   t25 = (v3151 >> 0x3c)
   t26 = (v3160 >> 0x20)
   t27 = (v3162 >> (zext<64>(extract<7:0>(v3153)) & 0x3f))
   t28 = (v3169 ^ v3147)
   t29 = (v3025 ^ v3183)
   t30 = (v3185 * v3183)
   t31 = (v3196 >> 0x3c)
   t32 = (v3205 >> 0x20)
   t33 = (v3207 >> (zext<64>(extract<7:0>(v3198)) & 0x3f))
   t34 = (v3176 * v3125)
   t35 = (v3214 ^ v3192)
   t36 = (v3225 * v3183)
   t37 = (v3121 ^ v3110)
   t38 = (v3221 ^ v3110)
   t39 = (v3232 ^ v3110)
   t40 = concat(0x0, ((v3290 == 0) ? 0x1 : 0x0))
   t41 = concat(0x0, ((v3290 == 1) ? 0x1 : 0x0))
   t42 = (v3307 ^ v3254)
   t43 = concat(0x0, ((v3321 == 0) ? 0x1 : 0x0))
   t44 = (v3336 ^ v3247)
   t45 = concat(0x0, ((v3350 == 0) ? 0x1 : 0x0))
   t46 = (v3345 | v3316)
   t47 = concat(0x0, ((v3377 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3381)
   t49 = (v3400 * v3382)
   t50 = (v3402 + v2234)
   t51 = (v5030 + v3516)
   t52 = (v8450 + v2884)
   t53 = (v8452 >> 0x2)
   t54 = zext<?>(v8467)
   t55 = (v8468 * v8442)
   t56 = zext<?>(v8476)
   t57 = zext<?>(v8499)
   t58 = zext<?>(v8609)
   t59 = zext<?>(v8612)
   t60 = zext<?>(v8620)
   t61 = zext<?>(v8630)
   t62 = zext<?>(v8638)
   t63 = zext<?>(v8647)
   t64 = zext<?>(v8656)
   t65 = zext<?>(v8659)
   t66 = zext<?>(v8670)
   t67 = zext<?>(v8675)
   t68 = zext<?>(v8683)
   t69 = zext<?>(v8691)
   t70 = zext<?>(v8739)
   t71 = zext<?>(v8742)
   t72 = zext<?>(v8763)
   t73 = zext<?>(v8800)
   t74 = zext<?>(v8803)
   t75 = zext<?>(v8854)
   t76 = concat(0x0, ((v8888 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v8921)
   t78 = zext<?>(v8929)
   t79 = zext<?>(v8936)
   t80 = zext<?>(v8951)
   t81 = zext<?>(v8971)
   t82 = concat(0x0, (((~(v8988) & ~(v8992)) == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v8998)
   t84 = zext<?>(v9003)
   t85 = zext<?>(v9012)
   t86 = zext<?>(v9023)
   t87 = zext<?>(v9031)
   t88 = zext<?>(v9072)
   t89 = zext<?>(v9075)
   t90 = zext<?>(v9110)
   t91 = zext<?>(v9113)
   t92 = concat(extract<63:8>(v9114), 0x0)
   t93 = concat(extract<63:8>(v9135), extract<7:0>(v9075))
   t94 = zext<?>(v9147)
   t95 = zext<?>(v9155)
   t96 = concat(0x0, extract<7:0>(v9075))
   t97 = concat(0x9, ((v9216 == 1) ? 0x1 : 0x0))
   t98 = concat(extract<63:8>(v9135), ((v9229 == 1) ? 0x1 : 0x0))
   t99 = concat(0x0, (((v8888 == 1) ? 0x1 : 0x0) & ((v9229 == 1) ? 0x1 : 0x0)))
  t100 = concat(0x0, ((((v8888 == 1) ? 0x1 : 0x0) & ((v9229 == 1) ? 0x1 : 0x0)) | ((v9216 == 1) ? 0x1 : 0x0)))
  t101 = concat(extract<63:8>(v9135), 0x1)
  t102 = zext<?>(v9304)
  t103 = concat(extract<63:8>(v9305), (extract<7:0>((v9296 + v9296)) & 0x8))
  t104 = concat(0x7fff001fec, (((~(v9316) & ~(v9320)) == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v9330)
  t106 = zext<?>(v9339)
  t107 = concat(extract<63:8>(v9148), ((v9353 == 1) ? 0x1 : 0x0))
  t108 = concat(0x0, ((((~(v8988) & ~(v8992)) == 1) ? 0x1 : 0x0) & ((v9353 == 1) ? 0x1 : 0x0)))
  t109 = concat(0x0, (((((~(v8988) & ~(v8992)) == 1) ? 0x1 : 0x0) & ((v9353 == 1) ? 0x1 : 0x0)) | (((~(v9316) & ~(v9320)) == 1) ? 0x1 : 0x0)))
  t110 = concat(0x0, ((((((~(v8988) & ~(v8992)) == 1) ? 0x1 : 0x0) & ((v9353 == 1) ? 0x1 : 0x0)) | (((~(v9316) & ~(v9320)) == 1) ? 0x1 : 0x0)) | (extract<7:0>((v9296 + v9296)) & 0x8)))
  t111 = concat(0x0, (extract<7:0>(v9075) + ((((v8888 == 1) ? 0x1 : 0x0) & ((v9229 == 1) ? 0x1 : 0x0)) | ((v9216 == 1) ? 0x1 : 0x0))))
  t112 = concat(0x0, ((extract<7:0>(v9075) + ((((v8888 == 1) ? 0x1 : 0x0) & ((v9229 == 1) ? 0x1 : 0x0)) | ((v9216 == 1) ? 0x1 : 0x0))) - ((((((~(v8988) & ~(v8992)) == 1) ? 0x1 : 0x0) & ((v9353 == 1) ? 0x1 : 0x0)) | (((~(v9316) & ~(v9320)) == 1) ? 0x1 : 0x0)) | (extract<7:0>((v9296 + v9296)) & 0x8))))
  t113 = concat(0x0, (((extract<7:0>(v9075) + ((((v8888 == 1) ? 0x1 : 0x0) & ((v9229 == 1) ? 0x1 : 0x0)) | ((v9216 == 1) ? 0x1 : 0x0))) - ((((((~(v8988) & ~(v8992)) == 1) ? 0x1 : 0x0) & ((v9353 == 1) ? 0x1 : 0x0)) | (((~(v9316) & ~(v9320)) == 1) ? 0x1 : 0x0)) | (extract<7:0>((v9296 + v9296)) & 0x8))) + 0xc))
  t114 = zext<?>(v9403)
  t115 = zext<?>(v9406)
  t116 = zext<?>(v9416)
  t117 = zext<?>(v9424)
  t118 = (v9454 - v9456)
  t119 = (v9458 + v9445)
  t120 = (v9474 + v9466)
  t121 = (v9877 - v9452)
  t122 = (v9879 + v9900)
  t123 = (v9920 - v9452)
  t124 = (v9900 + v9922)
  t125 = (v9941 - v9916)
  t126 = (v9870 + v9452)
  t127 = (v9957 + v9916)
  t128 = zext<?>(v10206)
  t129 = zext<?>(v10353)
  t130 = zext<?>(v10361)
  t131 = zext<?>(v10372)
  t132 = zext<?>(v10383)
  t133 = zext<?>(v10515)
  t134 = zext<?>(v10562)
  t135 = zext<?>(v10577)
  t136 = zext<?>(v10592)
  t137 = concat(0x0, (((~(v11374) & ~(v11378)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v11735)
  t139 = zext<?>(v11766)
  t140 = concat(0x0, ((v11792 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v12051)
  t142 = concat(0x0, (((~(v12079) & ~(v12083)) == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v12096)
  t144 = zext<?>(v12110)
  t145 = zext<?>(v12119)
  t146 = zext<?>(v12129)
  t147 = zext<?>(v12140)
  t148 = zext<?>(v12155)
  t149 = zext<?>(v12164)
  t150 = zext<?>(v12173)
  t151 = zext<?>(v12188)
  t152 = zext<?>(v12196)
  t153 = zext<?>(v13133)
  t154 = zext<?>(v13136)
  t155 = concat(extract<63:8>(v13137), ((v13150 == 1) ? 0x1 : 0x0))
  t156 = concat(extract<63:8>(v13134), ((((~(v11374) & ~(v11378)) == 1) ? 0x1 : 0x0) & ((v13150 == 1) ? 0x1 : 0x0)))
  t157 = concat(extract<63:8>(v13137), (((~(v13165) & ~(v13169)) == 1) ? 0x1 : 0x0))
  t158 = concat(extract<63:8>(v13137), ((((~(v13165) & ~(v13169)) == 1) ? 0x1 : 0x0) | ((((~(v11374) & ~(v11378)) == 1) ? 0x1 : 0x0) & ((v13150 == 1) ? 0x1 : 0x0))))
  t159 = concat(extract<63:8>(v13134), 0x1)
  t160 = concat(extract<63:8>(v13409), extract<7:0>(v9075))
  t161 = concat(extract<63:8>(v13409), (extract<7:0>(v9075) + ((((~(v13165) & ~(v13169)) == 1) ? 0x1 : 0x0) | ((((~(v11374) & ~(v11378)) == 1) ? 0x1 : 0x0) & ((v13150 == 1) ? 0x1 : 0x0)))))
  t162 = concat(0x0, ((v13596 == 1) ? 0x1 : 0x0))
  t163 = concat(0x0, (((v11792 == 1) ? 0x1 : 0x0) & ((v13596 == 1) ? 0x1 : 0x0)))
  t164 = concat(0x0, ((v13615 == 1) ? 0x1 : 0x0))
  t165 = concat(0x0, (((v13615 == 1) ? 0x1 : 0x0) | (((v11792 == 1) ? 0x1 : 0x0) & ((v13596 == 1) ? 0x1 : 0x0))))
  t166 = zext<?>(v13807)
  t167 = zext<?>(v13810)
  t168 = zext<?>(v13818)
  t169 = concat(0x0, ((v13832 == 1) ? 0x1 : 0x0))
  t170 = concat(extract<63:8>(v13808), ((((~(v12079) & ~(v12083)) == 1) ? 0x1 : 0x0) & ((v13832 == 1) ? 0x1 : 0x0)))
  t171 = concat(0x0, (((~(v13845) & ~(v13849)) == 1) ? 0x1 : 0x0))
  t172 = concat(0x0, ((((~(v13845) & ~(v13849)) == 1) ? 0x1 : 0x0) | ((((~(v12079) & ~(v12083)) == 1) ? 0x1 : 0x0) & ((v13832 == 1) ? 0x1 : 0x0))))
  t173 = zext<?>(v13868)
  t174 = concat(extract<63:8>(v13869), (extract<7:0>((v13860 + v13860)) & 0xa))
  t175 = concat(extract<63:8>(v13869), ((extract<7:0>((v13860 + v13860)) & 0xa) | ((((~(v13845) & ~(v13849)) == 1) ? 0x1 : 0x0) | ((((~(v12079) & ~(v12083)) == 1) ? 0x1 : 0x0) & ((v13832 == 1) ? 0x1 : 0x0)))))
  t176 = concat(extract<63:8>(v13409), ((extract<7:0>(v9075) + ((((~(v13165) & ~(v13169)) == 1) ? 0x1 : 0x0) | ((((~(v11374) & ~(v11378)) == 1) ? 0x1 : 0x0) & ((v13150 == 1) ? 0x1 : 0x0)))) + (((v13615 == 1) ? 0x1 : 0x0) | (((v11792 == 1) ? 0x1 : 0x0) & ((v13596 == 1) ? 0x1 : 0x0)))))
  t177 = concat(extract<63:8>(v13409), (((extract<7:0>(v9075) + ((((~(v13165) & ~(v13169)) == 1) ? 0x1 : 0x0) | ((((~(v11374) & ~(v11378)) == 1) ? 0x1 : 0x0) & ((v13150 == 1) ? 0x1 : 0x0)))) + (((v13615 == 1) ? 0x1 : 0x0) | (((v11792 == 1) ? 0x1 : 0x0) & ((v13596 == 1) ? 0x1 : 0x0)))) - ((extract<7:0>((v13860 + v13860)) & 0xa) | ((((~(v13845) & ~(v13849)) == 1) ? 0x1 : 0x0) | ((((~(v12079) & ~(v12083)) == 1) ? 0x1 : 0x0) & ((v13832 == 1) ? 0x1 : 0x0))))))
  t178 = zext<?>(v13905)
  t179 = concat(extract<63:8>(v13409), ((((extract<7:0>(v9075) + ((((~(v13165) & ~(v13169)) == 1) ? 0x1 : 0x0) | ((((~(v11374) & ~(v11378)) == 1) ? 0x1 : 0x0) & ((v13150 == 1) ? 0x1 : 0x0)))) + (((v13615 == 1) ? 0x1 : 0x0) | (((v11792 == 1) ? 0x1 : 0x0) & ((v13596 == 1) ? 0x1 : 0x0)))) - ((extract<7:0>((v13860 + v13860)) & 0xa) | ((((~(v13845) & ~(v13849)) == 1) ? 0x1 : 0x0) | ((((~(v12079) & ~(v12083)) == 1) ? 0x1 : 0x0) & ((v13832 == 1) ? 0x1 : 0x0))))) + 0x5))
  t180 = zext<?>(v13922)
  t181 = zext<?>(v13925)
  t182 = zext<?>(v13933)
  t183 = (v13969 + v13961)
  t184 = (v13961 + v9922)
  t185 = (v13983 - v13979)
  t186 = (v13952 + v2805)
  t187 = (v14003 + v13979)
  t188 = (v14040 ^ v14038)
  t189 = (v14042 * v14038)
  t190 = (v14053 >> 0x3c)
  t191 = (v14062 >> 0x20)
  t192 = (v14064 >> (zext<64>(extract<7:0>(v14055)) & 0x3f))
  t193 = (v14071 ^ v14049)
  t194 = (v14078 * v14038)
  t195 = (v14085 ^ v3110)
  t196 = (v14414 + v14096)
  t197 = (v14416 * v3382)
  t198 = (v14435 - v14424)
  t199 = (v14458 + v14424)
  t200 = (v14548 - v14555)
  t201 = (v14571 + v14563)
  t202 = (v14589 ^ v14585)
  t203 = (v14591 * v14585)
  t204 = (v14602 >> 0x3c)
  t205 = (v14611 >> 0x20)
  t206 = (v14613 >> (zext<64>(extract<7:0>(v14604)) & 0x3f))
  t207 = (v14581 + v14555)
  t208 = (v14620 ^ v14598)
  t209 = (v14635 * v14585)
  t210 = (v14648 ^ v14646)
  t211 = (v14650 * v14646)
  t212 = (v14661 >> 0x3c)
  t213 = (v14670 >> 0x20)
  t214 = (v14672 >> (zext<64>(extract<7:0>(v14663)) & 0x3f))
  t215 = (v14679 ^ v14657)
  t216 = (v14686 * v14646)
  t217 = (v14642 ^ v14693)
  t218 = (v14704 ^ v14697)
  t219 = (v14715 ^ v14713)
  t220 = (v14717 * v14713)
  t221 = (v14728 >> 0x3c)
  t222 = (v14737 >> 0x20)
  t223 = (v14739 >> (zext<64>(extract<7:0>(v14730)) & 0x3f))
  t224 = (v14746 ^ v14724)
  t225 = (v14753 * v14713)
  t226 = (v14760 ^ v14693)
  t227 = (v14773 ^ v14771)
  t228 = (v14775 * v14771)
  t229 = (v14786 >> 0x3c)
  t230 = (v14795 >> 0x20)
  t231 = (v14797 >> (zext<64>(extract<7:0>(v14788)) & 0x3f))
  t232 = (v14811 ^ v14764)
  t233 = (v14813 | v14706)
  t234 = (v14804 ^ v14782)
  t235 = (v14827 * v14771)
  t236 = (v14834 ^ v14693)
  t237 = (v14845 ^ v14838)
  t238 = -(v14878)
  t239 = (v14888 - v14627)
  t240 = (v14847 | v14820)
  t241 = concat(0x0, ((v14920 == 1) ? 0x1 : 0x0))
  t242 = (v14948 ^ v14946)
  t243 = (v14950 * v14946)
  t244 = (v14961 >> 0x3c)
  t245 = (v14970 >> 0x20)
  t246 = (v14972 >> (zext<64>(extract<7:0>(v14963)) & 0x3f))
  t247 = (v14979 ^ v14957)
  t248 = (v14986 * v14946)
  t249 = (v14993 ^ v14693)
  t250 = (v15025 + v14997)
  t251 = (v15027 + v15017)
  t252 = (v15105 + v15055)
  t253 = (v15017 + v15447)
  t254 = (v15489 + v15481)
  t255 = (v14627 + v3425)
  t256 = (v15523 + v15515)
  t257 = (v15556 * v15558)
  t258 = (v15564 * v15560)
  t259 = (v15570 * v15560)
  t260 = (v15566 + v15558)
  t261 = (v15733 - v15558)
  t262 = (v15735 + v15675)
  t263 = (v15639 + v15768)
  t264 = (v15572 - v15768)
  t265 = (v15790 * v15788)
  t266 = (v15792 + v15780)
  t267 = (v15780 - v15558)
  t268 = (v15772 + v15838)
  t269 = (v15796 - v15838)
  t270 = (v15916 - v15838)
  t271 = (v15908 - v15838)
  t272 = (v16009 & v16011)
  t273 = (v16013 + v16013)
  t274 = (v16007 + v16011)
  t275 = (v16028 - v16020)
  t276 = (v16040 >> 0x23)
  t277 = (v16049 >> 0x23)
  t278 = zext<?>(v16058)
  t279 = (v16066 & v15682)
  t280 = (v16030 & v15682)
  t281 = (v16011 >> 0x24)
  t282 = (v16007 >> 0x24)
  t283 = zext<?>(v16104)
  t284 = (v16032 & v15682)
  t285 = zext<?>(v16128)
  t286 = (v16129 << 0x24)
  t287 = (v16154 | v16113)
  t288 = -(v16205)
  t289 = (v16248 + v16229)
  t290 = (v16645 - v16647)
  t291 = (v16657 + v16647)
  t292 = (v16637 ^ v16647)
  t293 = (v16676 * v16680)
  t294 = (v16669 * v16680)
  t295 = (v16678 - v16661)
  t296 = (v16682 - v16661)
  t297 = (v16686 - v16661)
  t298 = (v16688 - v16661)
  t299 = (v16822 | v16824)
  t300 = (v16826 | v3323)
  t301 = (v16833 | v3292)
  t302 = (v16874 | v14477)
  t303 = (v16899 * v16881)
  t304 = (v16905 + v16901)
  t305 = (v16939 - v16941)
  t306 = (v17053 * v17055)
  t307 = (v17061 * v17057)
  t308 = (v17067 * v17057)
  t309 = zext<?>(v17073)
  t310 = zext<?>(v17108)
  t311 = (v17109 + v17109)
  t312 = (v17124 + v17098)
  t313 = (v17126 - v17116)
  t314 = (v17063 + v17055)
  t315 = (v17134 & v17152)
  t316 = (v17161 >> 0x2)
  t317 = concat(0x0, ((v17179 == 1) ? 0x1 : 0x0))
  t318 = (v17136 & v17152)
  t319 = concat(0x0, (((~(v17203) & ~(v17207)) == 1) ? 0x1 : 0x0))
  t320 = zext<?>(v17219)
  t321 = zext<?>(v17249)
  t322 = (v17258 - v17055)
  t323 = (v17260 + v17187)
  t324 = (v17250 << 0x24)
  t325 = (v17268 + v17276)
  t326 = (v17144 + v17291)
  t327 = (v17069 - v17291)
  t328 = (v17319 * v17317)
  t329 = (v17321 + v17303)
  t330 = (v17333 * v17340)
  t331 = (v17340 + v17303)
  t332 = (v17342 + v17303)
  t333 = (v17346 - v17055)
  t334 = (v17354 - v17055)
  t335 = (v17295 + v17313)
  t336 = (v17325 - v17313)
  t337 = (v17362 - v17313)
  t338 = (v17370 - v17313)
  t339 = (v17474 * v16881)
  t340 = (v17480 + v17476)
  t341 = (v17482 * v3542)
  t342 = (v17959 - v17961)
  t343 = (v17985 - v17977)
  t344 = (v17995 + v17987)
  t345 = (v18019 - v18011)
  t346 = (v18029 + v18021)
  t347 = (v18011 + v3425)
  t348 = (v18047 + v18039)
  t349 = (v18080 * v3382)
  t350 = (v18086 + v18082)
  t351 = (v18082 - v18096)
  t352 = (v18108 + v18100)
  t353 = (v18122 + v18130)
  t354 = (v18146 + v18138)
  t355 = (v18160 + v18130)
  t356 = (v18096 + v3406)
  t357 = (v18212 + v17770)
  t358 = (v18228 + v18220)
  t359 = (v18414 * v18412)
  t360 = (v18420 >> 0x20)
  t361 = (v18429 >> 0x3c)
  t362 = (v18422 >> (zext<64>(extract<7:0>(v18431)) & 0x3f))
  t363 = (v18438 ^ v18416)
  t364 = (v18447 * v18412)
  t365 = (v18454 ^ v18410)
  t366 = (v18465 * v18458)
  t367 = -(v18467)
  t368 = (v18483 * v18458)
  t369 = -(v18485)
  t370 = (v18501 * v18458)
  t371 = -(v18503)
  t372 = (v18519 * v18458)
  t373 = (v18525 ^ v18410)
  t374 = (v18527 ^ v18521)
  t375 = (v18541 * v18458)
  t376 = (v18547 - v18543)
  t377 = extract<63:56>(v2059)
  t378 = extract<55:48>(v2059)
  t379 = extract<47:40>(v2059)
  t380 = extract<39:32>(v2059)
  t381 = extract<31:24>(v2059)
  t382 = extract<23:16>(v2059)
  t383 = extract<15:8>(v2059)
  t384 = extract<63:56>(v2050)
  t385 = extract<55:48>(v2050)
  t386 = extract<47:40>(v2050)
  t387 = extract<39:32>(v2050)
  t388 = extract<31:24>(v2050)
  t389 = extract<23:16>(v2050)
  t390 = extract<15:8>(v2050)
  t391 = extract<63:56>(v2056)
  t392 = extract<55:48>(v2056)
  t393 = extract<47:40>(v2056)
  t394 = extract<39:32>(v2056)
  t395 = extract<31:24>(v2056)
  t396 = extract<23:16>(v2056)
  t397 = extract<15:8>(v2056)
  t398 = extract<63:56>(v2048)
  t399 = extract<55:48>(v2048)
  t400 = extract<47:40>(v2048)
  t401 = extract<39:32>(v2048)
  t402 = extract<31:24>(v2048)
  t403 = extract<23:16>(v2048)
  t404 = extract<15:8>(v2048)
  t405 = extract<63:56>(v2049)
  t406 = extract<55:48>(v2049)
  t407 = extract<47:40>(v2049)
  t408 = extract<39:32>(v2049)
  t409 = extract<31:24>(v2049)
  t410 = extract<23:16>(v2049)
  t411 = extract<15:8>(v2049)
  t412 = extract<63:56>(v2055)
  t413 = extract<55:48>(v2055)
  t414 = extract<47:40>(v2055)
  t415 = extract<39:32>(v2055)
  t416 = extract<31:24>(v2055)
  t417 = extract<23:16>(v2055)
  t418 = extract<15:8>(v2055)
  t419 = extract<63:56>(v2054)
  t420 = extract<55:48>(v2054)
  t421 = extract<47:40>(v2054)
  t422 = extract<39:32>(v2054)
  t423 = extract<31:24>(v2054)
  t424 = extract<23:16>(v2054)
  t425 = extract<15:8>(v2054)
  t426 = extract<63:56>(v2051)
  t427 = extract<55:48>(v2051)
  t428 = extract<47:40>(v2051)
  t429 = extract<39:32>(v2051)
  t430 = extract<31:24>(v2051)
  t431 = extract<23:16>(v2051)
  t432 = extract<15:8>(v2051)
  t433 = extract<63:56>(v2247)
  t434 = extract<55:48>(v2247)
  t435 = extract<47:40>(v2247)
  t436 = extract<39:32>(v2247)
  t437 = extract<31:24>(v2247)
  t438 = extract<23:16>(v2247)
  t439 = extract<15:8>(v2247)
  t440 = extract<63:56>(v2058)
  t441 = extract<55:48>(v2058)
  t442 = extract<47:40>(v2058)
  t443 = extract<39:32>(v2058)
  t444 = extract<31:24>(v2058)
  t445 = extract<23:16>(v2058)
  t446 = extract<15:8>(v2058)
  t447 = extract<63:56>(v2053)
  t448 = extract<55:48>(v2053)
  t449 = extract<47:40>(v2053)
  t450 = extract<39:32>(v2053)
  t451 = extract<31:24>(v2053)
  t452 = extract<23:16>(v2053)
  t453 = extract<15:8>(v2053)
  t454 = extract<63:56>(v2057)
  t455 = extract<55:48>(v2057)
  t456 = extract<47:40>(v2057)
  t457 = extract<39:32>(v2057)
  t458 = extract<31:24>(v2057)
  t459 = extract<23:16>(v2057)
  t460 = extract<15:8>(v2057)
  t461 = extract<63:56>(v2805)
  t462 = extract<55:48>(v2805)
  t463 = extract<47:40>(v2805)
  t464 = extract<39:32>(v2805)
  t465 = extract<31:24>(v2805)
  t466 = extract<23:16>(v2805)
  t467 = extract<15:8>(v2805)
  t468 = extract<63:56>(v2884)
  t469 = extract<55:48>(v2884)
  t470 = extract<47:40>(v2884)
  t471 = extract<39:32>(v2884)
  t472 = extract<31:24>(v2884)
  t473 = extract<23:16>(v2884)
  t474 = extract<15:8>(v2884)
  t475 = extract<63:56>(v3025)
  t476 = extract<55:48>(v3025)
  t477 = extract<47:40>(v3025)
  t478 = extract<39:32>(v3025)
  t479 = extract<31:24>(v3025)
  t480 = extract<23:16>(v3025)
  t481 = extract<15:8>(v3025)
  t482 = extract<63:56>(v3110)
  t483 = extract<55:48>(v3110)
  t484 = extract<47:40>(v3110)
  t485 = extract<39:32>(v3110)
  t486 = extract<31:24>(v3110)
  t487 = extract<23:16>(v3110)
  t488 = extract<15:8>(v3110)
  t489 = (v3261 - v3268)
  t490 = (extract<31:0>(v3305) & extract<31:0>(v3379))
  t491 = extract<63:56>(v3382)
  t492 = extract<55:48>(v3382)
  t493 = extract<47:40>(v3382)
  t494 = extract<39:32>(v3382)
  t495 = extract<31:24>(v3381)
  t496 = extract<23:16>(v3381)
  t497 = extract<15:8>(v3381)
  t498 = extract<63:56>(v3406)
  t499 = extract<55:48>(v3406)
  t500 = extract<47:40>(v3406)
  t501 = extract<39:32>(v3406)
  t502 = extract<31:24>(v3406)
  t503 = extract<23:16>(v3406)
  t504 = extract<15:8>(v3406)
  t505 = extract<63:56>(v3438)
  t506 = extract<55:48>(v3438)
  t507 = extract<47:40>(v3438)
  t508 = extract<39:32>(v3438)
  t509 = extract<31:24>(v3438)
  t510 = extract<23:16>(v3438)
  t511 = extract<15:8>(v3438)
  t512 = extract<63:56>(v3451)
  t513 = extract<55:48>(v3451)
  t514 = extract<47:40>(v3451)
  t515 = extract<39:32>(v3451)
  t516 = extract<31:24>(v3451)
  t517 = extract<23:16>(v3451)
  t518 = extract<15:8>(v3451)
  t519 = extract<63:56>(v3464)
  t520 = extract<55:48>(v3464)
  t521 = extract<47:40>(v3464)
  t522 = extract<39:32>(v3464)
  t523 = extract<31:24>(v3464)
  t524 = extract<23:16>(v3464)
  t525 = extract<15:8>(v3464)
  t526 = extract<63:56>(v3477)
  t527 = extract<55:48>(v3477)
  t528 = extract<47:40>(v3477)
  t529 = extract<39:32>(v3477)
  t530 = extract<31:24>(v3477)
  t531 = extract<23:16>(v3477)
  t532 = extract<15:8>(v3477)
  t533 = extract<63:56>(v3503)
  t534 = extract<55:48>(v3503)
  t535 = extract<47:40>(v3503)
  t536 = extract<39:32>(v3503)
  t537 = extract<31:24>(v3503)
  t538 = extract<23:16>(v3503)
  t539 = extract<15:8>(v3503)
  t540 = extract<63:56>(v3516)
  t541 = extract<55:48>(v3516)
  t542 = extract<47:40>(v3516)
  t543 = extract<39:32>(v3516)
  t544 = extract<31:24>(v3516)
  t545 = extract<23:16>(v3516)
  t546 = extract<15:8>(v3516)
  t547 = extract<63:56>(v3529)
  t548 = extract<55:48>(v3529)
  t549 = extract<47:40>(v3529)
  t550 = extract<39:32>(v3529)
  t551 = extract<31:24>(v3529)
  t552 = extract<23:16>(v3529)
  t553 = extract<15:8>(v3529)
  t554 = extract<63:56>(v3542)
  t555 = extract<55:48>(v3542)
  t556 = extract<47:40>(v3542)
  t557 = extract<39:32>(v3542)
  t558 = extract<31:24>(v3542)
  t559 = extract<23:16>(v3542)
  t560 = extract<15:8>(v3542)
  t561 = extract<31:0>(v8460)
  t562 = extract<31:0>(v8474)
  t563 = (v8609 & 0x3fff)
  t564 = (v8499 & 0x3fff)
  t565 = (v8499 & 0x404)
  t566 = (v8630 + v8630)
  t567 = -(v8638)
  t568 = extract<31:0>((v8514 + v8648))
  t569 = (v8656 + 0x2404)
  t570 = extract<31:0>((v8514 + v8668))
  t571 = (v8670 & 0x3fff)
  t572 = (v8659 & 0x3fff)
  t573 = (v8739 >> 0xe)
  t574 = extract<63:56>(v8743)
  t575 = extract<55:48>(v8743)
  t576 = extract<47:40>(v8743)
  t577 = extract<39:32>(v8743)
  t578 = extract<31:24>(v8742)
  t579 = extract<23:16>(v8742)
  t580 = extract<15:8>(v8742)
  t581 = (v8742 & 0x3fff)
  t582 = extract<31:24>(v8763)
  t583 = extract<23:16>(v8763)
  t584 = extract<15:8>(v8763)
  t585 = (v8800 >> 0xd)
  t586 = extract<31:24>(v8803)
  t587 = extract<23:16>(v8803)
  t588 = extract<15:8>(v8803)
  t589 = extract<7:0>(v8803)
  t590 = extract<31:24>(v8854)
  t591 = extract<23:16>(v8854)
  t592 = extract<15:8>(v8854)
  t593 = (v8683 - 0x2404)
  t594 = (v8675 >> 0xd)
  t595 = extract<31:0>((v8922 + (v8913 * 0x2)))
  t596 = extract<31:24>(v8936)
  t597 = extract<23:16>(v8936)
  t598 = extract<15:8>(v8936)
  t599 = (v8742 + extract<31:0>(v8894))
  t600 = extract<63:56>(v8952)
  t601 = extract<55:48>(v8952)
  t602 = extract<47:40>(v8952)
  t603 = extract<39:32>(v8952)
  t604 = extract<31:24>(v8951)
  t605 = extract<23:16>(v8951)
  t606 = extract<15:8>(v8951)
  t607 = (v8929 & 0x1205)
  t608 = (extract<15:0>(v8691) - extract<15:0>(v8683))
  t609 = extract<31:0>((v8952 + v8996))
  t610 = (v8998 - extract<31:0>(v8994))
  t611 = (v9003 - v8971)
  t612 = (v9012 << 0xe)
  t613 = (v9023 | v8691)
  t614 = extract<63:56>(v8474)
  t615 = extract<55:48>(v8474)
  t616 = extract<47:40>(v8474)
  t617 = extract<39:32>(v8474)
  t618 = extract<31:24>(v8474)
  t619 = extract<23:16>(v8474)
  t620 = extract<15:8>(v8474)
  t621 = (v9072 >> 0x1c)
  t622 = extract<63:56>(v9076)
  t623 = extract<55:48>(v9076)
  t624 = extract<47:40>(v9076)
  t625 = extract<39:32>(v9076)
  t626 = extract<31:24>(v9075)
  t627 = extract<23:16>(v9075)
  t628 = extract<15:8>(v9075)
  t629 = (v9110 >> 0x1b)
  t630 = extract<31:24>(v9113)
  t631 = extract<23:16>(v9113)
  t632 = extract<15:8>(v9113)
  t633 = extract<7:0>(v9113)
  t634 = (v8998 & 0x3fff)
  t635 = (v9012 & 0x3fff)
  t636 = (v9147 - 0x902)
  t637 = (v8951 & 0x3fff)
  t638 = extract<31:0>((v9296 + v9296))
  t639 = (extract<15:0>(v9155) - extract<15:0>(v9147))
  t640 = (v8971 + extract<31:0>(v8994))
  t641 = -(v9330)
  t642 = (v9339 & 0x3fff)
  t643 = (((extract<7:0>(v9075) + ((((v8888 == 1) ? 0x1 : 0x0) & ((v9229 == 1) ? 0x1 : 0x0)) | ((v9216 == 1) ? 0x1 : 0x0))) - ((((((~(v8988) & ~(v8992)) == 1) ? 0x1 : 0x0) & ((v9353 == 1) ? 0x1 : 0x0)) | (((~(v9316) & ~(v9320)) == 1) ? 0x1 : 0x0)) | (extract<7:0>((v9296 + v9296)) & 0x8))) + 0xc)
  t644 = zext<?>(v9402)
  t645 = (v9403 << 0x1c)
  t646 = (v9031 & 0xfffffff)
  t647 = (v9416 | v9406)
  t648 = extract<31:24>(v9424)
  t649 = extract<23:16>(v9424)
  t650 = extract<15:8>(v9424)
  t651 = extract<63:56>(v9879)
  t652 = extract<55:48>(v9879)
  t653 = extract<47:40>(v9879)
  t654 = extract<39:32>(v9879)
  t655 = extract<31:24>(v9879)
  t656 = extract<23:16>(v9879)
  t657 = extract<15:8>(v9879)
  t658 = extract<63:56>(v9922)
  t659 = extract<55:48>(v9922)
  t660 = extract<47:40>(v9922)
  t661 = extract<39:32>(v9922)
  t662 = extract<31:24>(v9922)
  t663 = extract<23:16>(v9922)
  t664 = extract<15:8>(v9922)
  t665 = extract<63:56>(v9977)
  t666 = extract<55:48>(v9977)
  t667 = extract<47:40>(v9977)
  t668 = extract<39:32>(v9977)
  t669 = extract<31:24>(v9977)
  t670 = extract<23:16>(v9977)
  t671 = extract<15:8>(v9977)
  t672 = extract<31:0>(v10204)
  t673 = (v10206 & 0x10c7)
  t674 = (v10353 + v10353)
  t675 = (v10206 + 0x10c7)
  t676 = (v10372 - v10361)
  t677 = (v10206 & 0x3fff)
  t678 = extract<31:24>(v10515)
  t679 = extract<23:16>(v10515)
  t680 = extract<15:8>(v10515)
  t681 = extract<31:24>(v10562)
  t682 = extract<23:16>(v10562)
  t683 = extract<15:8>(v10562)
  t684 = extract<7:0>(v10562)
  t685 = (v10372 & 0x3fff)
  t686 = extract<31:24>(v10577)
  t687 = extract<23:16>(v10577)
  t688 = extract<15:8>(v10577)
  t689 = extract<7:0>(v10577)
  t690 = (v10383 & 0x3fff)
  t691 = extract<31:24>(v10592)
  t692 = extract<23:16>(v10592)
  t693 = extract<15:8>(v10592)
  t694 = extract<7:0>(v10592)
  t695 = -(extract<15:0>(v10515))
  t696 = (((~(v11374) & ~(v11378)) == 1) ? 0x1 : 0x0)
  t697 = extract<31:0>(v11380)
  t698 = (v8742 + extract<31:0>(v11380))
  t699 = (v11735 & 0x3fff)
  t700 = extract<31:24>(v11766)
  t701 = extract<23:16>(v11766)
  t702 = extract<15:8>(v11766)
  t703 = extract<7:0>(v11766)
  t704 = (v10577 - 0x10c7)
  t705 = extract<31:24>(v12051)
  t706 = extract<23:16>(v12051)
  t707 = extract<15:8>(v12051)
  t708 = extract<7:0>(v12051)
  t709 = (extract<15:0>(v10592) - extract<15:0>(v10577))
  t710 = extract<31:0>(v12085)
  t711 = extract<31:0>((v12041 + v12094))
  t712 = extract<63:56>(v12097)
  t713 = extract<55:48>(v12097)
  t714 = extract<47:40>(v12097)
  t715 = extract<39:32>(v12097)
  t716 = extract<31:24>((v12041 + v12094))
  t717 = extract<23:16>((v12041 + v12094))
  t718 = extract<15:8>((v12041 + v12094))
  t719 = (v11735 + v11735)
  t720 = (v12110 & 0x3a2c)
  t721 = (0x1d16 + v12096)
  t722 = (v12129 & 0x3fff)
  t723 = extract<31:24>(v12140)
  t724 = extract<23:16>(v12140)
  t725 = extract<15:8>(v12140)
  t726 = (v12129 - extract<31:0>(v12085))
  t727 = (v12155 - v12119)
  t728 = (0x3fff & v12164)
  t729 = extract<31:24>(v12173)
  t730 = extract<23:16>(v12173)
  t731 = extract<15:8>(v12173)
  t732 = extract<7:0>(v12173)
  t733 = (v12164 << 0xe)
  t734 = (v12188 | v10592)
  t735 = extract<31:24>(v12196)
  t736 = extract<23:16>(v12196)
  t737 = extract<15:8>(v12196)
  t738 = (v8742 + v13133)
  t739 = (v13136 & 0x3fff)
  t740 = -(extract<15:0>(v11766))
  t741 = (extract<31:0>((v12041 + v12094)) & 0x3fff)
  t742 = (v12140 - 0x1d16)
  t743 = (v12119 | v13807)
  t744 = -(v13810)
  t745 = (v13818 & 0x3fff)
  t746 = (extract<15:0>(v12173) - extract<15:0>(v12140))
  t747 = extract<31:0>((v13860 + v13860))
  t748 = (v12196 & 0xfffffff)
  t749 = ((((extract<7:0>(v9075) + ((((~(v13165) & ~(v13169)) == 1) ? 0x1 : 0x0) | ((((~(v11374) & ~(v11378)) == 1) ? 0x1 : 0x0) & ((v13150 == 1) ? 0x1 : 0x0)))) + (((v13615 == 1) ? 0x1 : 0x0) | (((v11792 == 1) ? 0x1 : 0x0) & ((v13596 == 1) ? 0x1 : 0x0)))) - ((extract<7:0>((v13860 + v13860)) & 0xa) | ((((~(v13845) & ~(v13849)) == 1) ? 0x1 : 0x0) | ((((~(v12079) & ~(v12083)) == 1) ? 0x1 : 0x0) & ((v13832 == 1) ? 0x1 : 0x0))))) + 0x5)
  t750 = zext<?>(v13921)
  t751 = (v13922 << 0x1c)
  t752 = (v13905 | v13925)
  t753 = extract<31:24>(v13933)
  t754 = extract<23:16>(v13933)
  t755 = extract<15:8>(v13933)
  t756 = extract<63:56>(v14019)
  t757 = extract<55:48>(v14019)
  t758 = extract<47:40>(v14019)
  t759 = extract<39:32>(v14019)
  t760 = extract<31:24>(v14019)
  t761 = extract<23:16>(v14019)
  t762 = extract<15:8>(v14019)
  t763 = extract<63:56>(v14089)
  t764 = extract<55:48>(v14089)
  t765 = extract<47:40>(v14089)
  t766 = extract<39:32>(v14089)
  t767 = extract<31:24>(v14089)
  t768 = extract<23:16>(v14089)
  t769 = extract<15:8>(v14089)
  t770 = extract<63:56>(v14997)
  t771 = extract<55:48>(v14997)
  t772 = extract<47:40>(v14997)
  t773 = extract<39:32>(v14997)
  t774 = extract<31:24>(v14997)
  t775 = extract<23:16>(v14997)
  t776 = extract<15:8>(v14997)
  t777 = extract<63:56>(v15537)
  t778 = extract<55:48>(v15537)
  t779 = extract<47:40>(v15537)
  t780 = extract<39:32>(v15537)
  t781 = extract<31:24>(v15537)
  t782 = extract<23:16>(v15537)
  t783 = extract<15:8>(v15537)
  t784 = extract<63:56>(v15988)
  t785 = extract<55:48>(v15988)
  t786 = extract<47:40>(v15988)
  t787 = extract<39:32>(v15988)
  t788 = extract<31:24>(v15988)
  t789 = extract<23:16>(v15988)
  t790 = extract<15:8>(v15988)
  t791 = (extract<31:0>(v16051) & extract<31:0>(v16042))
  t792 = (v16075 - v16068)
  t793 = ((extract<31:0>(v16089) + extract<31:0>(v16082)) + zext<?>(v16098))
  t794 = (v16075 - v16113)
  t795 = (v16104 - (v16058 + zext<?>(v16122)))
  t796 = extract<63:56>(v16161)
  t797 = extract<55:48>(v16161)
  t798 = extract<47:40>(v16161)
  t799 = extract<39:32>(v16161)
  t800 = extract<31:24>(v16161)
  t801 = extract<23:16>(v16161)
  t802 = extract<15:8>(v16161)
  t803 = extract<63:56>(v16229)
  t804 = extract<55:48>(v16229)
  t805 = extract<47:40>(v16229)
  t806 = extract<39:32>(v16229)
  t807 = extract<31:24>(v16229)
  t808 = extract<23:16>(v16229)
  t809 = extract<15:8>(v16229)
  t810 = extract<63:56>(v16607)
  t811 = extract<55:48>(v16607)
  t812 = extract<47:40>(v16607)
  t813 = extract<39:32>(v16607)
  t814 = extract<31:24>(v16607)
  t815 = extract<23:16>(v16607)
  t816 = extract<15:8>(v16607)
  t817 = extract<63:56>(v16881)
  t818 = extract<55:48>(v16881)
  t819 = extract<47:40>(v16881)
  t820 = extract<39:32>(v16881)
  t821 = extract<31:24>(v16881)
  t822 = extract<23:16>(v16881)
  t823 = extract<15:8>(v16881)
  t824 = (v17073 & 0xc240a404)
  t825 = (v17163 - 0x30902901)
  t826 = (v17187 - v17154)
  t827 = (extract<31:0>(v17185) + zext<?>(v17213))
  t828 = (v17078 - v17098)
  t829 = (v17219 - (extract<31:0>(v17209) + zext<?>(v17243)))
  t830 = extract<63:56>(v17770)
  t831 = extract<55:48>(v17770)
  t832 = extract<47:40>(v17770)
  t833 = extract<39:32>(v17770)
  t834 = extract<31:24>(v17770)
  t835 = extract<23:16>(v17770)
  t836 = extract<15:8>(v17770)
  t837 = extract<63:56>(v17783)
  t838 = extract<55:48>(v17783)
  t839 = extract<47:40>(v17783)
  t840 = extract<39:32>(v17783)
  t841 = extract<31:24>(v17783)
  t842 = extract<23:16>(v17783)
  t843 = extract<15:8>(v17783)
  t844 = extract<63:56>(v17796)
  t845 = extract<55:48>(v17796)
  t846 = extract<47:40>(v17796)
  t847 = extract<39:32>(v17796)
  t848 = extract<31:24>(v17796)
  t849 = extract<23:16>(v17796)
  t850 = extract<15:8>(v17796)
  t851 = extract<63:56>(v16814)
  t852 = extract<55:48>(v16814)
  t853 = extract<47:40>(v16814)
  t854 = extract<39:32>(v16814)
  t855 = extract<31:24>(v16814)
  t856 = extract<23:16>(v16814)
  t857 = extract<15:8>(v16814)
  t858 = extract<63:56>(v17045)
  t859 = extract<55:48>(v17045)
  t860 = extract<47:40>(v17045)
  t861 = extract<39:32>(v17045)
  t862 = extract<31:24>(v17045)
  t863 = extract<23:16>(v17045)
  t864 = extract<15:8>(v17045)
  t865 = extract<63:56>(v17466)
  t866 = extract<55:48>(v17466)
  t867 = extract<47:40>(v17466)
  t868 = extract<39:32>(v17466)
  t869 = extract<31:24>(v17466)
  t870 = extract<23:16>(v17466)
  t871 = extract<15:8>(v17466)
  t872 = extract<63:56>(v17490)
  t873 = extract<55:48>(v17490)
  t874 = extract<47:40>(v17490)
  t875 = extract<39:32>(v17490)
  t876 = extract<31:24>(v17490)
  t877 = extract<23:16>(v17490)
  t878 = extract<15:8>(v17490)
  t879 = extract<63:56>(v18061)
  t880 = extract<55:48>(v18061)
  t881 = extract<47:40>(v18061)
  t882 = extract<39:32>(v18061)
  t883 = extract<31:24>(v18061)
  t884 = extract<23:16>(v18061)
  t885 = extract<15:8>(v18061)
  t886 = extract<63:56>(v18286)
  t887 = extract<55:48>(v18286)
  t888 = extract<47:40>(v18286)
  t889 = extract<39:32>(v18286)
  t890 = extract<31:24>(v18286)
  t891 = extract<23:16>(v18286)
  t892 = extract<15:8>(v18286)
  t893 = extract<63:56>(v18290)
  t894 = extract<55:48>(v18290)
  t895 = extract<47:40>(v18290)
  t896 = extract<39:32>(v18290)
  t897 = extract<31:24>(v18290)
  t898 = extract<23:16>(v18290)
  t899 = extract<15:8>(v18290)
  t900 = extract<63:56>(v18306)
  t901 = extract<55:48>(v18306)
  t902 = extract<47:40>(v18306)
  t903 = extract<39:32>(v18306)
  t904 = extract<31:24>(v18306)
  t905 = extract<23:16>(v18306)
  t906 = extract<15:8>(v18306)
  t907 = extract<63:56>(v18264)
  t908 = extract<55:48>(v18264)
  t909 = extract<47:40>(v18264)
  t910 = extract<39:32>(v18264)
  t911 = extract<31:24>(v18264)
  t912 = extract<23:16>(v18264)
  t913 = extract<15:8>(v18264)
  t914 = extract<63:56>(v18298)
  t915 = extract<55:48>(v18298)
  t916 = extract<47:40>(v18298)
  t917 = extract<39:32>(v18298)
  t918 = extract<31:24>(v18298)
  t919 = extract<23:16>(v18298)
  t920 = extract<15:8>(v18298)
  t921 = extract<7:0>(v18543)
  t922 = (0x2 * extract<7:0>(v18543))
  t923 = (0x3 * extract<7:0>(v18543))
  t924 = (0x4 * extract<7:0>(v18543))
  t925 = (0x5 * extract<7:0>(v18543))
  t926 = (0x6 * extract<7:0>(v18543))
  t927 = (0x7 * extract<7:0>(v18543))
  t928 = (0x8 * extract<7:0>(v18543))
  t929 = (0x9 * extract<7:0>(v18543))
  t930 = (0xa * extract<7:0>(v18543))
  t931 = (0xb * extract<7:0>(v18543))
  t932 = (0xc * extract<7:0>(v18543))
  t933 = (0xd * extract<7:0>(v18543))
  t934 = (0xe * extract<7:0>(v18543))
  t935 = (0xf * extract<7:0>(v18543))
  t936 = (0x10 * extract<7:0>(v18543))
  t937 = (0x11 * extract<7:0>(v18543))
  t938 = (0x12 * extract<7:0>(v18543))
  t939 = (0x13 * extract<7:0>(v18543))
  t940 = (0x14 * extract<7:0>(v18543))
  t941 = (0x15 * extract<7:0>(v18543))
  t942 = (0x16 * extract<7:0>(v18543))
  t943 = (0x17 * extract<7:0>(v18543))
  t944 = (0x18 * extract<7:0>(v18543))
  t945 = (0x19 * extract<7:0>(v18543))
  t946 = (0x1a * extract<7:0>(v18543))
  t947 = (0x1b * extract<7:0>(v18543))
  t948 = (0x1c * extract<7:0>(v18543))
  t949 = (0x1d * extract<7:0>(v18543))
  t950 = (0x1e * extract<7:0>(v18543))
  t951 = (0x1f * extract<7:0>(v18543))
  t952 = (0x20 * extract<7:0>(v18543))
  t953 = (0x21 * extract<7:0>(v18543))
  t954 = (0x22 * extract<7:0>(v18543))
  t955 = (0x23 * extract<7:0>(v18543))
  t956 = (0x24 * extract<7:0>(v18543))
  t957 = (0x25 * extract<7:0>(v18543))
  t958 = (0x26 * extract<7:0>(v18543))
  t959 = (0x27 * extract<7:0>(v18543))
  t960 = (0x28 * extract<7:0>(v18543))
  t961 = (0x29 * extract<7:0>(v18543))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d342c6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815b818d: mov rbp, rsp
    rbp = v2770;

    // 0x1815b8197: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1815b81a3: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x1815b81b2: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1815b81d4: setb r13b
    r13 = t1;

    // 0x1815b8203: add rcx, rdi
    rcx = t2;

    // 0x1815b820d: sub rcx, r8
    rcx = t3;

    // 0x1815b8210: sub rcx, rax
    rcx = t4;

    // 0x1815b821d: add rdx, rcx
    rdx = t5;

    // 0x1815b8220: imul rdx, rsi
    rdx = v2921;

    // 0x1815b8243: sub rcx, rdx
    rcx = t6;

    // 0x1815b8250: add rsi, rcx
    rsi = t7;

    // 0x1815b8253: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1815b8266: add rax, rdx
    rax = t8;

    // 0x1815b8269: add rax, rsi
    rax = v3005;

    // 0x1815b8276: mov rdx, rcx
    rdx = v2988;

    // 0x1815b8279: mov r9, rcx
    r9 = v2988;

    // 0x1815b827c: xor rdx, rsi
    rdx = t9;

    // 0x1815b827f: imul rdx, rsi
    rdx = t10;

    // 0x1815b8283: mov rcx, rdx
    rcx = v3034;

    // 0x1815b8286: shr rcx, 0x3c
    rcx = t11;

    // 0x1815b828a: mov r14, rdx
    r14 = v3034;

    // 0x1815b828d: shr r14, 0x20
    r14 = t12;

    // 0x1815b8291: shr r14, cl
    r14 = t13;

    // 0x1815b8294: xor r14, rdx
    r14 = t14;

    // 0x1815b82a1: mov r8, r9
    r8 = v3025;

    // 0x1815b82a4: xor r8, rdi
    r8 = t15;

    // 0x1815b82a7: imul r8, rdi
    r8 = t16;

    // 0x1815b82ab: mov rcx, r8
    rcx = v3081;

    // 0x1815b82ae: shr rcx, 0x3c
    rcx = t17;

    // 0x1815b82b2: mov rdx, r8
    rdx = v3081;

    // 0x1815b82b5: shr rdx, 0x20
    rdx = t18;

    // 0x1815b82b9: shr rdx, cl
    rdx = t19;

    // 0x1815b82bc: imul r14, rsi
    r14 = t20;

    // 0x1815b82c0: xor rdx, r8
    rdx = t21;

    // 0x1815b82c3: imul rdx, rdi
    rdx = t22;

    // 0x1815b82d1: mov r8, r9
    r8 = v3025;

    // 0x1815b82db: xor r8, rdi
    r8 = t23;

    // 0x1815b82de: imul r8, rdi
    r8 = t24;

    // 0x1815b82e2: mov rcx, r8
    rcx = v3147;

    // 0x1815b82e5: shr rcx, 0x3c
    rcx = t25;

    // 0x1815b82e9: mov rsi, r8
    rsi = v3147;

    // 0x1815b82ec: shr rsi, 0x20
    rsi = t26;

    // 0x1815b82f0: shr rsi, cl
    rsi = t27;

    // 0x1815b82f3: xor rsi, r8
    rsi = t28;

    // 0x1815b8300: xor r9, r8
    r9 = t29;

    // 0x1815b8303: imul r9, r8
    r9 = t30;

    // 0x1815b8307: mov rcx, r9
    rcx = v3192;

    // 0x1815b830a: shr rcx, 0x3c
    rcx = t31;

    // 0x1815b830e: mov r10, r9
    r10 = v3192;

    // 0x1815b8311: shr r10, 0x20
    r10 = t32;

    // 0x1815b8315: shr r10, cl
    r10 = t33;

    // 0x1815b8318: imul rsi, rdi
    rsi = t34;

    // 0x1815b831c: xor r10, r9
    r10 = t35;

    // 0x1815b831f: imul r10, r8
    r10 = t36;

    // 0x1815b832a: xor rdx, r14
    rdx = t37;

    // 0x1815b832d: xor rsi, r14
    rsi = t38;

    // 0x1815b8330: xor r10, r14
    r10 = t39;

    // 0x1815b8345: setne r8b
    r8 = t40;

    // 0x1815b8350: sete dil
    rdi = t41;

    // 0x1815b8361: xor rcx, rsi
    rcx = t42;

    // 0x1815b8364: setne r8b
    r8 = t43;

    // 0x1815b837c: xor rsi, rdx
    rsi = t44;

    // 0x1815b837f: setne r8b
    r8 = t45;

    // 0x1815b838c: or rsi, rcx
    rsi = t46;

    // 0x1815b838f: sete dl
    rdx = t47;

    // 0x1815b8392: and edi, edx
    rdi = t48;

    // 0x1815b83a5: imul rcx, rdi
    rcx = t49;

    // 0x1815b83a9: add rcx, qword ptr [r12 + 0x50]
    rcx = t50;

    // 0x1815b83b5: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1815b83c0: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1815b83cc: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1815b83d8: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1815b83e4: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1815b8402: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1815b8411: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1815b8420: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1815b842f: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1815b843e: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x1815b846d: mov rsi, rax
    rsi = v3572;

    // 0x1815b8470: mov r8, rax
    r8 = v3572;

    // 0x1815b8473: xor rsi, rdx
    rsi = v3574;

    // 0x1815b847a: mov rcx, rsi
    rcx = v3587;

    // 0x1815b8481: mov rax, rsi
    rax = v3587;

    // 0x1815b8488: shr rax, cl
    rax = v3602;

    // 0x1815b8498: mov rdi, r8
    rdi = v3578;

    // 0x1815b849b: mov rsi, r8
    rsi = v3578;

    // 0x1815b849e: xor rdi, r9
    rdi = v3623;

    // 0x1815b84a5: mov rcx, rdi
    rcx = v3636;

    // 0x1815b84ac: mov r8, rdi
    r8 = v3636;

    // 0x1815b84de: mov r9, r8
    r9 = v3676;

    // 0x1815b8508: mov rdi, rsi
    rdi = v3627;

    // 0x1815b8512: xor rdi, rax
    rdi = v3739;

    // 0x1815b8519: mov rcx, rdi
    rcx = v3761;

    // 0x1815b8520: mov r8, rdi
    r8 = v3761;

    // 0x1815b8568: xor rsi, rax
    rsi = v3862;

    // 0x1815b856f: mov rcx, rsi
    rcx = v3871;

    // 0x1815b8576: mov r8, rsi
    r8 = v3871;

    // 0x1815b85bc: imul rsi, rcx
    rsi = v3960;

    // 0x1815b85c0: mov r8, rcx
    r8 = v3951;

    // 0x1815b85d3: or r13b, bl
    r13 = t1;

    // 0x1815b85de: mov rcx, rax
    rcx = v4001;

    // 0x1815b85e1: add rsi, rdx
    rsi = v3986;

    // 0x1815b8602: mov rax, rdi
    rax = v3958;

    // 0x1815b8608: imul rdi, r8
    rdi = v4049;

    // 0x1815b860f: mov r13, r9
    r13 = v3968;

    // 0x1815b861c: add rdi, rsi
    rdi = v4079;

    // 0x1815b8641: mov r10, rax
    r10 = v4047;

    // 0x1815b8644: mov rax, r8
    rax = v3966;

    // 0x1815b8647: imul rdx, r8
    rdx = v4129;

    // 0x1815b8658: add rdx, rdi
    rdx = v4155;

    // 0x1815b867d: imul rsi, rax
    rsi = v4205;

    // 0x1815b8681: mov r11, rax
    r11 = v4133;

    // 0x1815b8691: add rsi, r8
    rsi = v4229;

    // 0x1815b86ae: mov rax, r10
    rax = v4131;

    // 0x1815b86b5: imul rdi, r11
    rdi = v4270;

    // 0x1815b86d1: add rdi, r9
    rdi = v4303;

    // 0x1815b86f9: imul r8, r11
    r8 = v4364;

    // 0x1815b870a: add r8, r10
    r8 = v4386;

    // 0x1815b8726: mov rcx, r14
    rcx = v3555;

    // 0x1815b8729: mov r10, r14
    r10 = v3555;

    // 0x1815b872f: mov rdx, r13
    rdx = v4069;

    // 0x1815b874c: mov r13, r14
    r13 = v3555;

    // 0x1815b876f: mov r11, r12
    r11 = v4527;

    // 0x1815b8776: or r11, r9
    r11 = v4474;

    // 0x1815b8779: mov rax, rcx
    rax = v4436;

    // 0x1815b8783: mov rbx, rcx
    rbx = v4436;

    // 0x1815b87b2: add r11, r9
    r11 = v4614;

    // 0x1815b87b5: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4423;

    // 0x1815b87ea: or r9, r15
    r9 = v4640;

    // 0x1815b881a: add r9, r15
    r9 = v4739;

    // 0x1815b8821: mov rdx, qword ptr [rbp - 0x170]
    rdx = v4436;

    // 0x1815b8845: or r15, r12
    r15 = v4765;

    // 0x1815b885d: mov rax, qword ptr [rbp - 8]
    rax = v4009;

    // 0x1815b8876: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4091;

    // 0x1815b888e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4167;

    // 0x1815b88d3: mov rax, rdx
    rax = v4759;

    // 0x1815b88e5: mov rcx, rax
    rcx = v4919;

    // 0x1815b8903: mov r11, rdx
    r11 = v4921;

    // 0x1815b8906: add r15, rax
    r15 = v4973;

    // 0x1815b8909: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3627;

    // 0x1815b8910: mov r12, r8
    r12 = v4991;

    // 0x1815b8924: sub rdx, r8
    rdx = v5014;

    // 0x1815b8927: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4211;

    // 0x1815b892e: imul rdx, r13
    rdx = v5016;

    // 0x1815b893e: add r12, qword ptr [rbp - 0x1b8]
    r12 = t51;

    // 0x1815b8945: sub r12, rax
    r12 = v5044;

    // 0x1815b8948: add rdx, r8
    rdx = v5026;

    // 0x1815b894b: add rdx, rax
    rdx = v5060;

    // 0x1815b895f: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2818;

    // 0x1815b8969: mov rdi, rcx
    rdi = v4945;

    // 0x1815b8989: mov rax, qword ptr [rbp - 0xf8]
    rax = v4423;

    // 0x1815b8994: add rcx, rdx
    rcx = v5120;

    // 0x1815b89a4: mov r10, rsi
    r10 = v5089;

    // 0x1815b89c1: mov rcx, r8
    rcx = v4991;

    // 0x1815b89ce: mov rbx, rcx
    rbx = v5182;

    // 0x1815b89d8: mov r14, r8
    r14 = v5184;

    // 0x1815b89f2: or r8, rax
    r8 = v5193;

    // 0x1815b8a03: mov rax, r9
    rax = v5287;

    // 0x1815b8a09: mov rdi, r13
    rdi = v5024;

    // 0x1815b8a0c: imul rax, r13
    rax = v5291;

    // 0x1815b8a10: mov r13, rax
    r13 = v5301;

    // 0x1815b8a1a: mov rax, r11
    rax = v4981;

    // 0x1815b8a23: mov r8, qword ptr [rbp - 0x68]
    r8 = v4007;

    // 0x1815b8a50: or rbx, rax
    rbx = v5379;

    // 0x1815b8a5a: imul r9, rdi
    r9 = v5427;

    // 0x1815b8a79: mov r13, qword ptr [rbp - 0x208]
    r13 = v4844;

    // 0x1815b8a86: mov rcx, qword ptr [rbp - 0x200]
    rcx = v4827;

    // 0x1815b8a9c: mov r10, rcx
    r10 = v5494;

    // 0x1815b8aad: mov rcx, rsi
    rcx = v5496;

    // 0x1815b8af1: mov rcx, r10
    rcx = v5516;

    // 0x1815b8b2c: mov r14, qword ptr [rbp - 0x40]
    r14 = v5550;

    // 0x1815b8b4b: mov rax, r14
    rax = v5765;

    // 0x1815b8bc5: mov rax, qword ptr [rbp - 0x278]
    rax = v5509;

    // 0x1815b8bd7: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5724;

    // 0x1815b8bde: mov rax, qword ptr [rbp - 0x78]
    rax = v5672;

    // 0x1815b8bf3: mov rax, qword ptr [rbp - 0x98]
    rax = v5068;

    // 0x1815b8bfa: mov r8, qword ptr [rbp - 0x88]
    r8 = v5134;

    // 0x1815b8c49: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5691;

    // 0x1815b8cb2: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5269;

    // 0x1815b8cb9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5301;

    // 0x1815b8cdb: mov rax, qword ptr [rbp - 0xc0]
    rax = v3627;

    // 0x1815b8cf7: mov rdx, qword ptr [rbp - 8]
    rdx = v5202;

    // 0x1815b8cfe: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5338;

    // 0x1815b8d0c: or rdx, rax
    rdx = v6385;

    // 0x1815b8d0f: mov rdi, rdx
    rdi = v6428;

    // 0x1815b8d12: mov rax, qword ptr [rbp - 0x58]
    rax = v5184;

    // 0x1815b8d41: add rsi, rdx
    rsi = v6457;

    // 0x1815b8d46: mov rax, qword ptr [rbp - 0x110]
    rax = v4861;

    // 0x1815b8d59: mov r9, rax
    r9 = v6484;

    // 0x1815b8d73: imul r8, qword ptr [rbp - 0xa0]
    r8 = v6539;

    // 0x1815b8d98: mov r12, r9
    r12 = v6506;

    // 0x1815b8daa: mov r10, rsi
    r10 = v6474;

    // 0x1815b8dea: mov r11, r9
    r11 = v6710;

    // 0x1815b8e4c: mov rax, qword ptr [rbp - 0x38]
    rax = v5409;

    // 0x1815b8e50: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5435;

    // 0x1815b8ec9: mov rax, qword ptr [rbp - 0x110]
    rax = v4861;

    // 0x1815b8edb: mov rsi, qword ptr [rbp - 0x160]
    rsi = v6617;

    // 0x1815b8ee2: mov rcx, rsi
    rcx = v7081;

    // 0x1815b8ee9: mov rbx, rcx
    rbx = v7085;

    // 0x1815b8f33: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5466;

    // 0x1815b8f3a: mov rbx, qword ptr [rbp - 0x198]
    rbx = v6870;

    // 0x1815b8f45: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6710;

    // 0x1815b8fb7: mov rax, qword ptr [rbp - 0xa8]
    rax = v6435;

    // 0x1815b8fbe: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6547;

    // 0x1815b8fee: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3627;

    // 0x1815b900a: mov rdx, qword ptr [rbp - 8]
    rdx = v5202;

    // 0x1815b9011: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6580;

    // 0x1815b901d: or rdx, rcx
    rdx = v7451;

    // 0x1815b9020: mov rdi, rdx
    rdi = v7492;

    // 0x1815b9023: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4891;

    // 0x1815b9029: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4876;

    // 0x1815b904a: imul r8, qword ptr [rbp - 0xa0]
    r8 = v7547;

    // 0x1815b9071: mov r9, rcx
    r9 = v7505;

    // 0x1815b90ac: mov r10, rdx
    r10 = v7501;

    // 0x1815b90b5: mov rdx, rcx
    rdx = v7689;

    // 0x1815b916f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4891;

    // 0x1815b917c: mov r8, qword ptr [rbp - 0x18]
    r8 = v4876;

    // 0x1815b91d1: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7689;

    // 0x1815b924b: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v7499;

    // 0x1815b9252: mov rdi, qword ptr [rbp - 0x148]
    rdi = v7555;

    // 0x1815b927b: mov rax, qword ptr [rbp - 0xc0]
    rax = v3627;

    // 0x1815b9297: mov rcx, qword ptr [rbp - 8]
    rcx = v5202;

    // 0x1815b929e: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7588;

    // 0x1815b92a9: or rcx, rax
    rcx = v8381;

    // 0x1815b92ac: mov r8, rcx
    r8 = v8422;

    // 0x1815b92d7: add rax, qword ptr [rbp - 0xb0]
    rax = t52;

    // 0x1815b92de: shr rax, 2
    rax = t53;

    // 0x1815b92e2: mov eax, eax
    rax = t54;

    // 0x1815b92e4: imul rax, rcx
    rax = t55;

    // 0x1815b92e8: mov rcx, rax
    rcx = v8470;

    // 0x1815b92eb: mov edx, ecx
    rdx = t56;

    // 0x1815b92ed: mov rax, qword ptr [rbp - 0x1a8]
    rax = v4906;

    // 0x1815b92fd: lea edi, [rcx + rax]
    rdi = t57;

    // 0x1815b9300: mov r9, rax
    r9 = v8479;

    // 0x1815b9303: mov r13d, edi
    r13 = t57;

    // 0x1815b9306: sub edi, edx
    rdi = t57;

    // 0x1815b9308: sub edi, edx
    rdi = t57;

    // 0x1815b9318: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v8535;

    // 0x1815b9350: mov eax, ecx
    rax = t58;

    // 0x1815b9352: and eax, edx
    rax = t59;

    // 0x1815b9354: and r13d, edx
    r13 = t60;

    // 0x1815b9357: mov edx, edi
    rdx = t57;

    // 0x1815b9359: and edx, 0x404
    rdx = t61;

    // 0x1815b935f: add edx, edx
    rdx = t62;

    // 0x1815b9361: neg edx
    rdx = t63;

    // 0x1815b9363: lea r10d, [rdi + rdx]
    r10 = t64;

    // 0x1815b9367: add r10d, 0x2404
    r10 = t65;

    // 0x1815b9374: lea r12d, [rdi + r11]
    r12 = t66;

    // 0x1815b937d: and edi, edx
    rdi = t67;

    // 0x1815b937f: and r12d, edx
    r12 = t68;

    // 0x1815b9382: and r10d, edx
    r10 = t69;

    // 0x1815b938d: mov r8, rsi
    r8 = v8701;

    // 0x1815b93a1: mov edx, ecx
    rdx = t70;

    // 0x1815b93a3: shr edx, 0xe
    rdx = t71;

    // 0x1815b93a6: mov esi, edx
    rsi = t71;

    // 0x1815b93af: and esi, ebx
    rsi = t72;

    // 0x1815b93c7: mov r15d, ecx
    r15 = t73;

    // 0x1815b93ca: shr r15d, 0xd
    r15 = t74;

    // 0x1815b93e3: lea ebx, [rdx + r8]
    rbx = t71;

    // 0x1815b93e7: add ebx, r9d
    rbx = t71;

    // 0x1815b93ea: mov eax, ebx
    rax = t71;

    // 0x1815b93ec: and eax, r14d
    rax = t75;

    // 0x1815b93fb: sub ebx, r15d
    rbx = t71;

    // 0x1815b9404: setb r14b
    r14 = t76;

    // 0x1815b9412: sub ebx, esi
    rbx = t71;

    // 0x1815b9414: shr edi, 0xd
    rdi = t77;

    // 0x1815b9417: lea r11d, [rdi + rbx*2]
    r11 = t78;

    // 0x1815b941b: mov edx, ebx
    rdx = t71;

    // 0x1815b941d: mov eax, ebx
    rax = t71;

    // 0x1815b941f: and eax, r8d
    rax = t79;

    // 0x1815b9428: add edx, r14d
    rdx = t80;

    // 0x1815b9432: and r11d, 0x1205
    r11 = t81;

    // 0x1815b9440: seta r13b
    r13 = t82;

    // 0x1815b9449: lea r12d, [rdx + rax]
    r12 = t83;

    // 0x1815b944d: mov ebx, r12d
    rbx = t83;

    // 0x1815b9450: sub r12d, r13d
    r12 = t84;

    // 0x1815b9453: sub r12d, r11d
    r12 = t85;

    // 0x1815b9456: mov edi, r12d
    rdi = t85;

    // 0x1815b9459: shl r12d, 0xe
    r12 = t86;

    // 0x1815b945d: or r12d, r10d
    r12 = t87;

    // 0x1815b9460: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v4906;

    // 0x1815b947c: mov eax, ecx
    rax = t88;

    // 0x1815b947e: shr eax, 0x1c
    rax = t89;

    // 0x1815b9481: mov r10, rax
    r10 = v9076;

    // 0x1815b9494: mov eax, ecx
    rax = t90;

    // 0x1815b9496: shr eax, 0x1b
    rax = t91;

    // 0x1815b949f: and al, dl
    rax = t92;

    // 0x1815b94a1: lea ecx, [r10 + r8]
    rcx = t89;

    // 0x1815b94a5: sub cl, al
    rcx = t93;

    // 0x1815b94ac: and ebx, eax
    rbx = t94;

    // 0x1815b94ae: and edi, eax
    rdi = t95;

    // 0x1815b94b0: mov r8d, edi
    r8 = t95;

    // 0x1815b94b3: mov edi, dword ptr [rbp - 0x1e0]
    rdi = t75;

    // 0x1815b94c3: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8701;

    // 0x1815b94dc: add r9b, cl
    r9 = t96;

    // 0x1815b94e6: setb al
    rax = t97;

    // 0x1815b94f3: sete cl
    rcx = t98;

    // 0x1815b94f6: and r14b, cl
    r14 = t99;

    // 0x1815b94f9: or r14b, al
    r14 = t100;

    // 0x1815b9513: sete cl
    rcx = t101;

    // 0x1815b951c: sub r9b, sil
    r9 = t96;

    // 0x1815b951f: lea eax, [r9 + r9]
    rax = t102;

    // 0x1815b9523: and al, 8
    rax = t103;

    // 0x1815b9529: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8429;

    // 0x1815b952d: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8543;

    // 0x1815b9538: seta dl
    rdx = t104;

    // 0x1815b953b: add r11d, r13d
    r11 = t105;

    // 0x1815b953e: neg r11d
    r11 = t106;

    // 0x1815b9548: sete bl
    rbx = t107;

    // 0x1815b954b: and r13b, bl
    r13 = t108;

    // 0x1815b954e: or r13b, dl
    r13 = t109;

    // 0x1815b9551: or r13b, al
    r13 = t110;

    // 0x1815b9554: add r9b, r14b
    r9 = t111;

    // 0x1815b9557: sub r9b, r13b
    r9 = t112;

    // 0x1815b955a: add r9b, 0xc
    r9 = t113;

    // 0x1815b955e: movzx eax, r9b
    rax = t114;

    // 0x1815b9562: shl eax, 0x1c
    rax = t115;

    // 0x1815b956a: and r12d, edx
    r12 = t116;

    // 0x1815b956d: or r12d, eax
    r12 = t117;

    // 0x1815b9570: mov rax, qword ptr [rbp - 0xb0]
    rax = v8576;

    // 0x1815b9585: mov r12, qword ptr [rbp - 0x118]
    r12 = v2818;

    // 0x1815b958f: mov r11, qword ptr [rbp - 0x270]
    r11 = v2805;

    // 0x1815b9596: mov rcx, r11
    rcx = v9452;

    // 0x1815b95a0: sub rcx, r14
    rcx = t118;

    // 0x1815b95a3: add rcx, rax
    rcx = t119;

    // 0x1815b95b0: add rax, rcx
    rax = t120;

    // 0x1815b95b3: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4423;

    // 0x1815b95cc: mov rsi, rcx
    rsi = v9490;

    // 0x1815b95de: mov rax, rsi
    rax = v9529;

    // 0x1815b95e5: or rax, rdx
    rax = v9496;

    // 0x1815b960f: add rax, rdx
    rax = v9607;

    // 0x1815b9616: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3627;

    // 0x1815b9632: mov rdx, qword ptr [rbp - 8]
    rdx = v5202;

    // 0x1815b963d: or rdx, rcx
    rdx = v9639;

    // 0x1815b9647: mov r10, r15
    r10 = v9678;

    // 0x1815b964d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4211;

    // 0x1815b9654: imul r10, rsi
    r10 = v9682;

    // 0x1815b9668: mov r9, qword ptr [rbp - 0x30]
    r9 = v2792;

    // 0x1815b9672: mov rcx, r14
    rcx = v9456;

    // 0x1815b9678: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4007;

    // 0x1815b9680: add r10, rcx
    r10 = v9696;

    // 0x1815b968a: sub r9, rcx
    r9 = v9723;

    // 0x1815b96da: add rcx, rdx
    rcx = v9837;

    // 0x1815b96f1: mov rcx, r15
    rcx = v9678;

    // 0x1815b96f4: sub rcx, r11
    rcx = t121;

    // 0x1815b970b: add rcx, rax
    rcx = t122;

    // 0x1815b970e: imul rcx, rsi
    rcx = v9908;

    // 0x1815b9712: mov rdx, r14
    rdx = v9456;

    // 0x1815b9715: sub rdx, r11
    rdx = t123;

    // 0x1815b971f: add rax, rdx
    rax = t124;

    // 0x1815b9722: sub rax, rcx
    rax = t125;

    // 0x1815b9725: add r9, r11
    r9 = t126;

    // 0x1815b9728: add r9, rcx
    r9 = t127;

    // 0x1815b972f: add r9, rax
    r9 = v9965;

    // 0x1815b9739: mov rax, qword ptr [rbp - 0x208]
    rax = v4844;

    // 0x1815b9743: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v4906;

    // 0x1815b974a: mov r8, qword ptr [rbp - 0x20]
    r8 = v4891;

    // 0x1815b9752: mov rcx, qword ptr [rbp - 0x200]
    rcx = v4827;

    // 0x1815b9759: mov r14, qword ptr [rbp - 0x110]
    r14 = v4861;

    // 0x1815b976a: mov r9, qword ptr [rbp - 0x108]
    r9 = v5540;

    // 0x1815b978f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4876;

    // 0x1815b97bc: mov r13, qword ptr [rbp - 0x160]
    r13 = v6617;

    // 0x1815b97c9: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8474;

    // 0x1815b97d0: mov r9d, ecx
    r9 = t128;

    // 0x1815b97d3: sub r9d, ebx
    r9 = t128;

    // 0x1815b97d6: add r9d, esi
    r9 = t128;

    // 0x1815b97db: sub r9d, eax
    r9 = t128;

    // 0x1815b97e6: sub r9d, r12d
    r9 = t128;

    // 0x1815b97fa: mov ebx, r9d
    rbx = t128;

    // 0x1815b97fd: sub ebx, eax
    rbx = t128;

    // 0x1815b980b: mov esi, ebx
    rsi = t128;

    // 0x1815b980d: sub ebx, edi
    rbx = t128;

    // 0x1815b9814: mov eax, ebx
    rax = t128;

    // 0x1815b9816: and eax, ecx
    rax = t129;

    // 0x1815b9818: add eax, eax
    rax = t130;

    // 0x1815b981a: mov edi, ebx
    rdi = t128;

    // 0x1815b981c: add ebx, ecx
    rbx = t131;

    // 0x1815b981e: mov ecx, ebx
    rcx = t131;

    // 0x1815b9820: sub ebx, eax
    rbx = t132;

    // 0x1815b9822: mov rax, qword ptr [rbp - 0xb0]
    rax = v9776;

    // 0x1815b9844: mov r8, qword ptr [rbp - 0x58]
    r8 = v10070;

    // 0x1815b987b: and esi, eax
    rsi = t133;

    // 0x1815b9894: and edi, eax
    rdi = t134;

    // 0x1815b989c: and ecx, eax
    rcx = t135;

    // 0x1815b98a1: and ebx, eax
    rbx = t136;

    // 0x1815b98a9: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6710;

    // 0x1815b98ad: mov r12, qword ptr [rbp - 0xa8]
    r12 = v7689;

    // 0x1815b98b7: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5672;

    // 0x1815b98bd: mov r9, qword ptr [rbp - 0x50]
    r9 = v8701;

    // 0x1815b98db: mov rax, qword ptr [rbp - 0x268]
    rax = v5785;

    // 0x1815b98e2: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5847;

    // 0x1815b98e9: mov rsi, qword ptr [rbp - 0x198]
    rsi = v7711;

    // 0x1815b98ff: mov rdi, r8
    rdi = v10422;

    // 0x1815b990d: mov r8, qword ptr [rbp - 0x10]
    r8 = v8782;

    // 0x1815b991a: mov rsi, rdi
    rsi = v10720;

    // 0x1815b9920: mov r13, rax
    r13 = v10765;

    // 0x1815b9937: mov r11, qword ptr [rbp - 0x20]
    r11 = v10438;

    // 0x1815b9958: mov r14, qword ptr [rbp - 0x188]
    r14 = v5775;

    // 0x1815b9964: mov r9, r13
    r9 = v10767;

    // 0x1815b996b: mov rdx, r8
    rdx = v10741;

    // 0x1815b997d: mov r15, r8
    r15 = v10896;

    // 0x1815b99ad: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v10465;

    // 0x1815b99ca: mov r10, rax
    r10 = v10999;

    // 0x1815b99de: mov rbx, r9
    rbx = v10878;

    // 0x1815b99e9: mov rdi, qword ptr [rbp - 0x58]
    rdi = v10816;

    // 0x1815b9a0a: mov r11, r9
    r11 = v11095;

    // 0x1815b9a5e: mov rax, qword ptr [rbp - 0x80]
    rax = v10656;

    // 0x1815b9a6f: mov r9, qword ptr [rbp - 0x40]
    r9 = v10786;

    // 0x1815b9a81: mov r13, r11
    r13 = v11102;

    // 0x1815b9a84: mov r8, r10
    r8 = v11001;

    // 0x1815b9aba: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v10544;

    // 0x1815b9ac5: seta al
    rax = t137;

    // 0x1815b9adc: mov rax, qword ptr [rbp - 0x148]
    rax = v8743;

    // 0x1815b9ae3: mov rsi, qword ptr [rbp - 0x158]
    rsi = v6759;

    // 0x1815b9aea: lea r10d, [rsi + rax]
    r10 = t71;

    // 0x1815b9aee: sub r10d, r14d
    r10 = t71;

    // 0x1815b9af8: add r10d, r15d
    r10 = t71;

    // 0x1815b9b12: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10882;

    // 0x1815b9b19: mov rdx, r9
    rdx = v11256;

    // 0x1815b9b1c: mov rdi, qword ptr [rbp - 0x180]
    rdi = v10971;

    // 0x1815b9b29: mov r9, qword ptr [rbp - 0x108]
    r9 = v10497;

    // 0x1815b9b44: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v11194;

    // 0x1815b9b8c: add r10d, r12d
    r10 = t71;

    // 0x1815b9b8f: sub r10d, ebx
    r10 = t71;

    // 0x1815b9b92: sub r10d, ecx
    r10 = t71;

    // 0x1815b9b95: add r10d, edx
    r10 = t71;

    // 0x1815b9b98: mov r12, qword ptr [rbp - 0x58]
    r12 = v10816;

    // 0x1815b9b9c: sub r10d, r12d
    r10 = t71;

    // 0x1815b9b9f: sub r10d, dword ptr [rbp - 0x138]
    r10 = t71;

    // 0x1815b9ba6: add r10d, edi
    r10 = t71;

    // 0x1815b9ba9: mov rcx, qword ptr [rbp - 0x90]
    rcx = v11001;

    // 0x1815b9bb0: sub r10d, ecx
    r10 = t71;

    // 0x1815b9bb3: sub r10d, r13d
    r10 = t71;

    // 0x1815b9bb9: add r10d, eax
    r10 = t71;

    // 0x1815b9bbc: sub r10d, esi
    r10 = t71;

    // 0x1815b9bbf: mov rbx, rsi
    rbx = v11552;

    // 0x1815b9bc2: mov r13, r11
    r13 = v11311;

    // 0x1815b9bc5: sub r10d, r13d
    r10 = t71;

    // 0x1815b9bc8: add r10d, dword ptr [rbp - 0xc8]
    r10 = t138;

    // 0x1815b9bd6: sub r10d, r11d
    r10 = t138;

    // 0x1815b9bdd: sub r10d, r9d
    r10 = t138;

    // 0x1815b9be0: mov esi, r10d
    rsi = t138;

    // 0x1815b9be3: and esi, r8d
    rsi = t139;

    // 0x1815b9bf8: setb sil
    rsi = t140;

    // 0x1815b9c06: mov edx, dword ptr [rbp - 0x128]
    rdx = t134;

    // 0x1815b9c1b: mov rsi, qword ptr [rbp - 0x158]
    rsi = v6759;

    // 0x1815b9c4b: mov rax, qword ptr [rbp - 0xd8]
    rax = v10544;

    // 0x1815b9c8a: sub r10d, eax
    r10 = t138;

    // 0x1815b9c8d: mov eax, r10d
    rax = t138;

    // 0x1815b9c90: and eax, edi
    rax = t141;

    // 0x1815b9ca0: mov edx, dword ptr [rbp - 0x218]
    rdx = t136;

    // 0x1815b9caa: seta r13b
    r13 = t142;

    // 0x1815b9cb5: mov rax, qword ptr [rbp - 0x108]
    rax = v11798;

    // 0x1815b9cbc: lea esi, [r10 + rax]
    rsi = t143;

    // 0x1815b9cc7: add r10d, r10d
    r10 = t144;

    // 0x1815b9cca: and r10d, 0x3a2c
    r10 = t145;

    // 0x1815b9cd6: add eax, esi
    rax = t146;

    // 0x1815b9cd8: mov esi, eax
    rsi = t146;

    // 0x1815b9cda: and esi, ecx
    rsi = t147;

    // 0x1815b9ce2: sub eax, r13d
    rax = t148;

    // 0x1815b9ce5: sub eax, r10d
    rax = t149;

    // 0x1815b9ce8: and ecx, eax
    rcx = t150;

    // 0x1815b9ced: shl eax, 0xe
    rax = t151;

    // 0x1815b9cf0: or eax, edx
    rax = t152;

    // 0x1815b9cf5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7063;

    // 0x1815b9cfc: mov rdi, qword ptr [rbp - 0x140]
    rdi = v9043;

    // 0x1815b9d03: mov rax, qword ptr [rbp - 0x260]
    rax = v5961;

    // 0x1815b9d19: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8010;

    // 0x1815b9d39: mov rsi, qword ptr [rbp - 0x268]
    rsi = v5785;

    // 0x1815b9d5b: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7689;

    // 0x1815b9dae: mov rax, qword ptr [rbp - 8]
    rax = v11036;

    // 0x1815b9db7: mov rsi, rax
    rsi = v12419;

    // 0x1815b9dd0: mov r8, qword ptr [rbp - 0x40]
    r8 = v10786;

    // 0x1815b9dd4: mov rax, qword ptr [rbp - 0x78]
    rax = v11074;

    // 0x1815b9e1a: mov rcx, r8
    rcx = v12451;

    // 0x1815b9e3f: mov r8, qword ptr [rbp - 0x58]
    r8 = v10816;

    // 0x1815b9e49: mov rsi, qword ptr [rbp - 0x198]
    rsi = v7711;

    // 0x1815b9e50: mov rax, qword ptr [rbp - 0x180]
    rax = v10971;

    // 0x1815b9e64: mov rsi, rax
    rsi = v12639;

    // 0x1815b9e97: mov rbx, qword ptr [rbp - 0x260]
    rbx = v5961;

    // 0x1815b9eaa: mov r12, qword ptr [rbp - 0x60]
    r12 = v7988;

    // 0x1815b9ebd: mov rbx, qword ptr [rbp - 0x1f8]
    rbx = v6075;

    // 0x1815b9ef3: mov r15, r8
    r15 = v12611;

    // 0x1815b9f07: mov r8, qword ptr [rbp - 0x90]
    r8 = v11001;

    // 0x1815b9f63: mov r11, qword ptr [rbp - 0x38]
    r11 = v12235;

    // 0x1815b9f79: mov r13, qword ptr [rbp - 8]
    r13 = v12419;

    // 0x1815b9f83: mov r12, qword ptr [rbp - 0x40]
    r12 = v12563;

    // 0x1815b9f97: mov r9, qword ptr [rbp - 0x60]
    r9 = v12837;

    // 0x1815b9faf: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v11194;

    // 0x1815b9fc3: mov rcx, qword ptr [rbp - 0x148]
    rcx = v8743;

    // 0x1815b9fca: mov edx, dword ptr [rbp - 0xc8]
    rdx = t153;

    // 0x1815b9fd0: add ecx, edx
    rcx = t154;

    // 0x1815b9fd8: sete cl
    rcx = t155;

    // 0x1815b9fdb: and dl, cl
    rdx = t156;

    // 0x1815b9fea: seta cl
    rcx = t157;

    // 0x1815b9fed: or cl, dl
    rcx = t158;

    // 0x1815ba004: sete dl
    rdx = t159;

    // 0x1815ba010: mov r14, qword ptr [rbp - 0xe8]
    r14 = v12256;

    // 0x1815ba017: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v6075;

    // 0x1815ba037: mov r11, r12
    r11 = v13016;

    // 0x1815ba05d: mov r12, qword ptr [rbp - 0x38]
    r12 = v13086;

    // 0x1815ba07c: mov eax, dword ptr [rbp - 0xcc]
    rax = t139;

    // 0x1815ba0a7: mov rdx, qword ptr [rbp - 0x2a0]
    rdx = v9076;

    // 0x1815ba0ae: add dl, byte ptr [rbp - 0x1a0]
    rdx = t160;

    // 0x1815ba0b4: add dl, r14b
    rdx = t160;

    // 0x1815ba0b7: add dl, dil
    rdx = t160;

    // 0x1815ba0ba: sub dl, byte ptr [rbp - 0x88]
    rdx = t160;

    // 0x1815ba0c4: add dl, r9b
    rdx = t160;

    // 0x1815ba0cb: add dl, r14b
    rdx = t160;

    // 0x1815ba0ce: sub dl, byte ptr [rbp - 8]
    rdx = t160;

    // 0x1815ba0d1: sub dl, r13b
    rdx = t160;

    // 0x1815ba0d4: add dl, r11b
    rdx = t160;

    // 0x1815ba0d7: sub dl, r8b
    rdx = t160;

    // 0x1815ba0da: mov r8, qword ptr [rbp - 0x58]
    r8 = v12820;

    // 0x1815ba0de: sub dl, r8b
    rdx = t160;

    // 0x1815ba0e1: add dl, r15b
    rdx = t160;

    // 0x1815ba0e4: mov r15, qword ptr [rbp - 0x90]
    r15 = v12864;

    // 0x1815ba0eb: sub dl, r15b
    rdx = t160;

    // 0x1815ba0ee: mov r11, qword ptr [rbp - 0x60]
    r11 = v12837;

    // 0x1815ba0f2: sub dl, r11b
    rdx = t160;

    // 0x1815ba0f5: add dl, byte ptr [rbp - 0x20]
    rdx = t160;

    // 0x1815ba0f8: mov r13, qword ptr [rbp - 0xb8]
    r13 = v13113;

    // 0x1815ba0ff: sub dl, r13b
    rdx = t160;

    // 0x1815ba102: sub dl, r12b
    rdx = t160;

    // 0x1815ba105: add dl, byte ptr [rbp - 0x30]
    rdx = t161;

    // 0x1815ba108: sub dl, bl
    rdx = t161;

    // 0x1815ba10a: sub dl, cl
    rdx = t161;

    // 0x1815ba10c: sub dl, al
    rdx = t161;

    // 0x1815ba118: sete sil
    rsi = t162;

    // 0x1815ba11c: mov rax, qword ptr [rbp - 0x108]
    rax = v11798;

    // 0x1815ba123: and al, sil
    rax = t163;

    // 0x1815ba126: mov r12d, dword ptr [rbp - 0x138]
    r12 = t147;

    // 0x1815ba135: setb dil
    rdi = t164;

    // 0x1815ba139: or dil, al
    rdi = t165;

    // 0x1815ba13c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v12256;

    // 0x1815ba1a8: mov ecx, dword ptr [rbp - 0xd8]
    rcx = t166;

    // 0x1815ba1ae: or r10d, ecx
    r10 = t167;

    // 0x1815ba1b1: neg r10d
    r10 = t168;

    // 0x1815ba1bb: sete al
    rax = t169;

    // 0x1815ba1be: and cl, al
    rcx = t170;

    // 0x1815ba1c5: seta al
    rax = t171;

    // 0x1815ba1c8: or al, cl
    rax = t172;

    // 0x1815ba1ca: sub dl, sil
    rdx = t161;

    // 0x1815ba1cd: lea ecx, [rdx + rdx]
    rcx = t173;

    // 0x1815ba1d0: and cl, 0xa
    rcx = t174;

    // 0x1815ba1d3: or cl, al
    rcx = t175;

    // 0x1815ba1d5: add dl, dil
    rdx = t176;

    // 0x1815ba1d8: sub dl, cl
    rdx = t177;

    // 0x1815ba1df: mov ecx, dword ptr [rbp - 0x80]
    rcx = t152;

    // 0x1815ba1e2: and ecx, eax
    rcx = t178;

    // 0x1815ba1e4: add dl, 5
    rdx = t179;

    // 0x1815ba1e7: movzx eax, dl
    rax = t180;

    // 0x1815ba1ea: shl eax, 0x1c
    rax = t181;

    // 0x1815ba1ed: or ecx, eax
    rcx = t182;

    // 0x1815ba1fc: mov r12, qword ptr [rbp - 0x118]
    r12 = v2818;

    // 0x1815ba213: mov rcx, qword ptr [rbp - 0x2b0]
    rcx = v9879;

    // 0x1815ba21a: add rcx, rax
    rcx = t183;

    // 0x1815ba21d: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v13971;

    // 0x1815ba225: add rax, qword ptr [rbp - 0x2a8]
    rax = t184;

    // 0x1815ba22c: sub rax, rcx
    rax = t185;

    // 0x1815ba234: add rdx, qword ptr [rbp - 0x270]
    rdx = t186;

    // 0x1815ba23b: add rdx, rcx
    rdx = t187;

    // 0x1815ba23e: add rdx, rax
    rdx = v14011;

    // 0x1815ba24f: mov rdx, qword ptr [rbp - 0x2e0]
    rdx = v3025;

    // 0x1815ba256: xor rdx, rax
    rdx = t188;

    // 0x1815ba259: imul rdx, rax
    rdx = t189;

    // 0x1815ba25d: mov rcx, rdx
    rcx = v14049;

    // 0x1815ba260: shr rcx, 0x3c
    rcx = t190;

    // 0x1815ba264: mov rsi, rdx
    rsi = v14049;

    // 0x1815ba267: shr rsi, 0x20
    rsi = t191;

    // 0x1815ba26b: shr rsi, cl
    rsi = t192;

    // 0x1815ba26e: xor rsi, rdx
    rsi = t193;

    // 0x1815ba271: imul rsi, rax
    rsi = t194;

    // 0x1815ba275: xor rsi, qword ptr [rbp - 0x2d8]
    rsi = t195;

    // 0x1815ba27c: mov r9, rsi
    r9 = v14089;

    // 0x1815ba28d: mov r13, qword ptr [rbp - 0x110]
    r13 = v4861;

    // 0x1815ba294: mov rsi, r13
    rsi = v14111;

    // 0x1815ba297: xor rsi, rdx
    rsi = v14109;

    // 0x1815ba29e: mov rcx, rsi
    rcx = v14122;

    // 0x1815ba2a5: mov rax, rsi
    rax = v14122;

    // 0x1815ba2ac: shr rax, cl
    rax = v14137;

    // 0x1815ba2bc: mov r8, r13
    r8 = v14111;

    // 0x1815ba2bf: xor r8, rdi
    r8 = v14158;

    // 0x1815ba2c6: mov rcx, r8
    rcx = v14169;

    // 0x1815ba2cd: mov rsi, r8
    rsi = v14169;

    // 0x1815ba2ef: mov rdi, r13
    rdi = v14111;

    // 0x1815ba2f2: xor rdi, rdx
    rdi = v14220;

    // 0x1815ba2f9: mov rcx, rdi
    rcx = v14231;

    // 0x1815ba300: mov r8, rdi
    r8 = v14231;

    // 0x1815ba33b: mov rdi, r13
    rdi = v14111;

    // 0x1815ba33e: xor rdi, rdx
    rdi = v14303;

    // 0x1815ba345: mov rcx, rdi
    rcx = v14314;

    // 0x1815ba34c: mov r8, rdi
    r8 = v14314;

    // 0x1815ba36d: mov rax, qword ptr [rbp - 0x2f8]
    rax = v2862;

    // 0x1815ba382: mov rdi, rax
    rdi = v14381;

    // 0x1815ba3a2: add rax, r9
    rax = t196;

    // 0x1815ba3a5: imul rax, qword ptr [rbp - 0x1b0]
    rax = t197;

    // 0x1815ba3ba: sub rdx, rax
    rdx = t198;

    // 0x1815ba3c8: imul rdx, r8
    rdx = v14437;

    // 0x1815ba3e0: mov r9, rcx
    r9 = v14477;

    // 0x1815ba3f4: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3627;

    // 0x1815ba3fb: xor rdi, rsi
    rdi = v14497;

    // 0x1815ba402: mov rcx, rdi
    rcx = v14508;

    // 0x1815ba409: mov r8, rdi
    r8 = v14508;

    // 0x1815ba421: add rdx, rax
    rdx = t199;

    // 0x1815ba424: sub r8, rdx
    r8 = t200;

    // 0x1815ba431: add rax, r8
    rax = t201;

    // 0x1815ba434: imul rax, r9
    rax = v14573;

    // 0x1815ba442: mov r14, qword ptr [rbp - 0x2f0]
    r14 = v3438;

    // 0x1815ba449: mov r8, r14
    r8 = v14587;

    // 0x1815ba44c: xor r8, rsi
    r8 = t202;

    // 0x1815ba44f: imul r8, rsi
    r8 = t203;

    // 0x1815ba453: mov rcx, r8
    rcx = v14598;

    // 0x1815ba456: shr rcx, 0x3c
    rcx = t204;

    // 0x1815ba45a: mov rdi, r8
    rdi = v14598;

    // 0x1815ba45d: shr rdi, 0x20
    rdi = t205;

    // 0x1815ba461: shr rdi, cl
    rdi = t206;

    // 0x1815ba464: add rax, rdx
    rax = t207;

    // 0x1815ba467: xor rdi, r8
    rdi = t208;

    // 0x1815ba46a: imul rdi, rsi
    rdi = t209;

    // 0x1815ba478: mov r8, r14
    r8 = v14587;

    // 0x1815ba47b: xor r8, rdx
    r8 = t210;

    // 0x1815ba47e: imul r8, rdx
    r8 = t211;

    // 0x1815ba482: mov rcx, r8
    rcx = v14657;

    // 0x1815ba485: shr rcx, 0x3c
    rcx = t212;

    // 0x1815ba489: mov rsi, r8
    rsi = v14657;

    // 0x1815ba48c: shr rsi, 0x20
    rsi = t213;

    // 0x1815ba490: shr rsi, cl
    rsi = t214;

    // 0x1815ba493: xor rsi, r8
    rsi = t215;

    // 0x1815ba496: imul rsi, rdx
    rsi = t216;

    // 0x1815ba49a: xor rdi, rsi
    rdi = t217;

    // 0x1815ba4a7: xor rdx, rdi
    rdx = t218;

    // 0x1815ba4b4: mov r9, r14
    r9 = v14587;

    // 0x1815ba4b7: xor r9, r8
    r9 = t219;

    // 0x1815ba4ba: imul r9, r8
    r9 = t220;

    // 0x1815ba4be: mov rcx, r9
    rcx = v14724;

    // 0x1815ba4c1: shr rcx, 0x3c
    rcx = t221;

    // 0x1815ba4c5: mov rdi, r9
    rdi = v14724;

    // 0x1815ba4c8: shr rdi, 0x20
    rdi = t222;

    // 0x1815ba4cc: shr rdi, cl
    rdi = t223;

    // 0x1815ba4cf: xor rdi, r9
    rdi = t224;

    // 0x1815ba4d2: imul rdi, r8
    rdi = t225;

    // 0x1815ba4d6: xor rdi, rsi
    rdi = t226;

    // 0x1815ba4e3: mov r9, r14
    r9 = v14587;

    // 0x1815ba4e6: xor r9, r8
    r9 = t227;

    // 0x1815ba4e9: imul r9, r8
    r9 = t228;

    // 0x1815ba4ed: mov rcx, r9
    rcx = v14782;

    // 0x1815ba4f0: shr rcx, 0x3c
    rcx = t229;

    // 0x1815ba4f4: mov r10, r9
    r10 = v14782;

    // 0x1815ba4f7: shr r10, 0x20
    r10 = t230;

    // 0x1815ba4fb: shr r10, cl
    r10 = t231;

    // 0x1815ba508: xor rcx, rdi
    rcx = t232;

    // 0x1815ba50b: or rcx, rdx
    rcx = t233;

    // 0x1815ba50e: xor r10, r9
    r10 = t234;

    // 0x1815ba511: imul r10, r8
    r10 = t235;

    // 0x1815ba515: xor r10, rsi
    r10 = t236;

    // 0x1815ba522: xor rdi, r10
    rdi = t237;

    // 0x1815ba531: mov r8, qword ptr [rbp - 0x2e8]
    r8 = v2950;

    // 0x1815ba53b: mov r10, rax
    r10 = v14627;

    // 0x1815ba53e: neg r10
    r10 = t238;

    // 0x1815ba54b: sub rdx, rax
    rdx = t239;

    // 0x1815ba55a: or rdi, rcx
    rdi = t240;

    // 0x1815ba562: sete cl
    rcx = t241;

    // 0x1815ba568: mov r9, rcx
    r9 = v14926;

    // 0x1815ba579: mov r8, r14
    r8 = v14587;

    // 0x1815ba57c: xor r8, rdi
    r8 = t242;

    // 0x1815ba57f: imul r8, rdi
    r8 = t243;

    // 0x1815ba583: mov rcx, r8
    rcx = v14957;

    // 0x1815ba586: shr rcx, 0x3c
    rcx = t244;

    // 0x1815ba58a: mov r11, r8
    r11 = v14957;

    // 0x1815ba58d: shr r11, 0x20
    r11 = t245;

    // 0x1815ba591: shr r11, cl
    r11 = t246;

    // 0x1815ba594: xor r11, r8
    r11 = t247;

    // 0x1815ba597: imul r11, rdi
    r11 = t248;

    // 0x1815ba59b: xor r11, rsi
    r11 = t249;

    // 0x1815ba5a2: mov rsi, r10
    rsi = v14880;

    // 0x1815ba5a5: sub rsi, rdx
    rsi = v15015;

    // 0x1815ba5b2: add rdi, r11
    rdi = t250;

    // 0x1815ba5b5: add rdi, rsi
    rdi = t251;

    // 0x1815ba5bc: add rdx, rdi
    rdx = v15043;

    // 0x1815ba5bf: sub r10, rdx
    r10 = v14880;

    // 0x1815ba5cc: mov r15, qword ptr [rbp - 0x1d0]
    r15 = v9795;

    // 0x1815ba5d3: mov rbx, r15
    rbx = v15065;

    // 0x1815ba5dd: mov rcx, rbx
    rcx = v15076;

    // 0x1815ba5e4: mov r9, rbx
    r9 = v15076;

    // 0x1815ba5f8: add r8, r10
    r8 = t252;

    // 0x1815ba60c: mov r11, r15
    r11 = v15065;

    // 0x1815ba616: mov rcx, r11
    rcx = v15137;

    // 0x1815ba61d: mov rbx, r11
    rbx = v15137;

    // 0x1815ba648: mov rbx, r15
    rbx = v15065;

    // 0x1815ba652: mov rcx, rbx
    rcx = v15204;

    // 0x1815ba659: mov r14, rbx
    r14 = v15204;

    // 0x1815ba67a: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4423;

    // 0x1815ba6a5: mov r11, r15
    r11 = v15065;

    // 0x1815ba6af: mov rcx, r11
    rcx = v15315;

    // 0x1815ba6b6: mov r14, r11
    r14 = v15315;

    // 0x1815ba6e7: mov r14, r10
    r14 = v15378;

    // 0x1815ba6ff: mov rcx, r15
    rcx = v15407;

    // 0x1815ba706: mov rbx, r15
    rbx = v15407;

    // 0x1815ba721: add rsi, rbx
    rsi = t253;

    // 0x1815ba724: sub rsi, rdi
    rsi = v15465;

    // 0x1815ba727: sub rsi, r8
    rsi = v15473;

    // 0x1815ba734: add rcx, rsi
    rcx = t254;

    // 0x1815ba737: add rax, qword ptr [rbp - 0x290]
    rax = t255;

    // 0x1815ba73e: add rax, rdx
    rax = v15499;

    // 0x1815ba741: add rax, r8
    rax = v15507;

    // 0x1815ba74e: add rdx, rax
    rdx = t256;

    // 0x1815ba755: add rdx, rcx
    rdx = v15525;

    // 0x1815ba75f: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3382;

    // 0x1815ba766: mov r11, qword ptr [rbp - 0x308]
    r11 = v3451;

    // 0x1815ba76d: imul rcx, r11
    rcx = t257;

    // 0x1815ba77b: imul rax, rcx
    rax = t258;

    // 0x1815ba789: imul rdx, rcx
    rdx = t259;

    // 0x1815ba793: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4861;

    // 0x1815ba79a: add rdi, rcx
    rdi = v15576;

    // 0x1815ba79d: mov r8, qword ptr [rbp - 0x2c8]
    r8 = v6486;

    // 0x1815ba7a4: add r8, r8
    r8 = v15588;

    // 0x1815ba7a7: mov rsi, rdi
    rsi = v15580;

    // 0x1815ba7aa: mov r14, rdi
    r14 = v15580;

    // 0x1815ba7ad: sub rsi, r8
    rsi = v15598;

    // 0x1815ba7c4: mov rdi, r9
    rdi = v15627;

    // 0x1815ba7c7: sub rdi, r8
    rdi = v15629;

    // 0x1815ba7ca: add rax, r11
    rax = t260;

    // 0x1815ba7cd: mov r8, r9
    r8 = v15627;

    // 0x1815ba7ea: mov r9, rbx
    r9 = v15649;

    // 0x1815ba802: mov rcx, rdx
    rcx = v15572;

    // 0x1815ba805: sub rcx, r11
    rcx = t261;

    // 0x1815ba808: add rcx, rdi
    rcx = t262;

    // 0x1815ba80f: add rcx, r10
    rcx = v15743;

    // 0x1815ba812: mov r14, qword ptr [rbp - 0x98]
    r14 = v14445;

    // 0x1815ba819: imul rcx, r14
    rcx = v15758;

    // 0x1815ba81d: add rax, rcx
    rax = t263;

    // 0x1815ba820: sub rdx, rcx
    rdx = t264;

    // 0x1815ba82d: mov rsi, r11
    rsi = v15558;

    // 0x1815ba830: imul rsi, r10
    rsi = t265;

    // 0x1815ba834: add rsi, rdx
    rsi = t266;

    // 0x1815ba837: mov rdi, rdx
    rdi = v15780;

    // 0x1815ba83a: sub rdx, r11
    rdx = t267;

    // 0x1815ba83d: mov r13, qword ptr [rbp - 0xa0]
    r13 = v14477;

    // 0x1815ba844: mov rcx, r13
    rcx = v15814;

    // 0x1815ba847: mov rbx, qword ptr [rbp - 0x38]
    rbx = v14898;

    // 0x1815ba84b: or rcx, rbx
    rcx = v15816;

    // 0x1815ba855: imul rdi, rcx
    rdi = v15804;

    // 0x1815ba859: add rax, rdi
    rax = t268;

    // 0x1815ba85c: sub rsi, rdi
    rsi = t269;

    // 0x1815ba868: mov r15, qword ptr [rbp - 0x170]
    r15 = v4436;

    // 0x1815ba86f: mov r8, r15
    r8 = v15875;

    // 0x1815ba880: add r10, rdx
    r10 = v15806;

    // 0x1815ba883: lea rcx, [rdx + r8]
    rcx = v15806;

    // 0x1815ba887: sub rcx, rdi
    rcx = t270;

    // 0x1815ba88a: sub r10, rdi
    r10 = t271;

    // 0x1815ba88d: mov r12, qword ptr [rbp - 0x68]
    r12 = v14926;

    // 0x1815ba895: add rax, rsi
    rax = v15842;

    // 0x1815ba898: sub rcx, rsi
    rcx = v15918;

    // 0x1815ba89b: sub r10, rsi
    r10 = v15926;

    // 0x1815ba8a3: add rax, rcx
    rax = v15940;

    // 0x1815ba8a6: sub r10, rcx
    r10 = v15956;

    // 0x1815ba8ae: add r10, rax
    r10 = v15968;

    // 0x1815ba8b8: mov r10, qword ptr [rbp - 0x1b8]
    r10 = v3516;

    // 0x1815ba8bf: mov rcx, r10
    rcx = v16007;

    // 0x1815ba8c2: mov r8, qword ptr [rbp - 0x280]
    r8 = v3503;

    // 0x1815ba8c9: and rcx, r8
    rcx = t272;

    // 0x1815ba8cc: add rcx, rcx
    rcx = t273;

    // 0x1815ba8cf: lea rax, [r10 + r8]
    rax = t274;

    // 0x1815ba8d3: mov rdx, rax
    rdx = v16028;

    // 0x1815ba8d6: sub rax, rcx
    rax = t275;

    // 0x1815ba8d9: mov rcx, r10
    rcx = v16007;

    // 0x1815ba8dc: shr rcx, 0x23
    rcx = t276;

    // 0x1815ba8e0: mov rsi, r8
    rsi = v16011;

    // 0x1815ba8e3: shr rsi, 0x23
    rsi = t277;

    // 0x1815ba8e7: and esi, ecx
    rsi = t278;

    // 0x1815ba8e9: mov rdi, r8
    rdi = v16011;

    // 0x1815ba8ec: and rdi, r9
    rdi = t279;

    // 0x1815ba8ef: and rdx, r9
    rdx = t280;

    // 0x1815ba8f2: shr r8, 0x24
    r8 = t281;

    // 0x1815ba8f6: shr r10, 0x24
    r10 = t282;

    // 0x1815ba8fd: adc r10d, r8d
    r10 = t283;

    // 0x1815ba900: and rax, r9
    rax = t284;

    // 0x1815ba906: sbb r10d, esi
    r10 = t285;

    // 0x1815ba909: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v9747;

    // 0x1815ba910: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10394;

    // 0x1815ba917: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v9849;

    // 0x1815ba922: shl r10, 0x24
    r10 = t286;

    // 0x1815ba926: or r10, rax
    r10 = t287;

    // 0x1815ba930: sub r10, qword ptr [rbp - 0xc0]
    r10 = v16161;

    // 0x1815ba937: or r13, r14
    r13 = v15814;

    // 0x1815ba93e: imul r10, r13
    r10 = v16179;

    // 0x1815ba942: or r12, rbx
    r12 = v15818;

    // 0x1815ba94c: mov rax, qword ptr [rbp - 0x168]
    rax = v4995;

    // 0x1815ba953: sub rax, r10
    rax = t288;

    // 0x1815ba95d: mov r14, qword ptr [rbp - 0x310]
    r14 = v3464;

    // 0x1815ba964: add r14, rax
    r14 = t289;

    // 0x1815ba967: mov rax, r12
    rax = v16209;

    // 0x1815ba973: mov rcx, qword ptr [rbp - 0x300]
    rcx = v4483;

    // 0x1815ba9d0: or rdi, r9
    rdi = v16370;

    // 0x1815baa23: add rdi, r8
    rdi = v16520;

    // 0x1815baa26: mov rcx, qword ptr [rbp - 0x168]
    rcx = v16229;

    // 0x1815baa2d: sub rcx, rax
    rcx = v16535;

    // 0x1815baa30: add rcx, rdi
    rcx = v16537;

    // 0x1815baa33: sub r14, rax
    r14 = v16250;

    // 0x1815baa36: add r10, qword ptr [rbp - 0xc0]
    r10 = v16205;

    // 0x1815baa3d: add r10, rax
    r10 = v16561;

    // 0x1815baa40: mov rax, rcx
    rax = v16545;

    // 0x1815baa43: mov rcx, qword ptr [rbp - 8]
    rcx = v15271;

    // 0x1815baa4b: sub r14, rax
    r14 = v16553;

    // 0x1815baa4e: add r10, rax
    r10 = v16569;

    // 0x1815baa51: mov r13, qword ptr [rbp - 0x18]
    r13 = v15378;

    // 0x1815baa59: add r10, r14
    r10 = v16593;

    // 0x1815baa7e: mov rdx, qword ptr [rbp - 0x288]
    rdx = v3542;

    // 0x1815baa85: mov rsi, qword ptr [rbp - 0x280]
    rsi = v3503;

    // 0x1815baa8c: sub rdx, rsi
    rdx = t290;

    // 0x1815baa8f: imul rdx, qword ptr [rbp - 0x40]
    rdx = v16649;

    // 0x1815baa94: add rdx, rsi
    rdx = t291;

    // 0x1815baa97: xor rax, rsi
    rax = t292;

    // 0x1815baa9a: mov r8, qword ptr [rbp - 0x320]
    r8 = v3477;

    // 0x1815baaa1: mov rbx, r8
    rbx = v16676;

    // 0x1815baaae: imul r8, rdi
    r8 = t293;

    // 0x1815baab2: mov rsi, rax
    rsi = v16669;

    // 0x1815baab5: imul rax, rdi
    rax = t294;

    // 0x1815baab9: sub rbx, rdx
    rbx = t295;

    // 0x1815baac1: sub r8, rdx
    r8 = t296;

    // 0x1815baac4: sub r8, rbx
    r8 = v16704;

    // 0x1815baac7: sub rsi, rdx
    rsi = t297;

    // 0x1815baaca: sub rsi, rbx
    rsi = v16720;

    // 0x1815baacd: sub rax, rdx
    rax = t298;

    // 0x1815baad0: sub rax, rbx
    rax = v16736;

    // 0x1815baad3: add rbx, rdx
    rbx = v16661;

    // 0x1815baad6: mov rdx, r8
    rdx = v16712;

    // 0x1815baade: sub rsi, rdx
    rsi = v16728;

    // 0x1815baae1: sub rax, rdx
    rax = v16744;

    // 0x1815baae4: add rbx, rdx
    rbx = v16752;

    // 0x1815baaeb: sub rax, rsi
    rax = v16774;

    // 0x1815baaee: add rbx, rsi
    rbx = v16782;

    // 0x1815baaf5: add rbx, rax
    rbx = v16802;

    // 0x1815baaf8: mov rdx, qword ptr [rbp - 0x210]
    rdx = v3352;

    // 0x1815baaff: mov r11, qword ptr [rbp - 0x98]
    r11 = v14445;

    // 0x1815bab06: or rdx, r11
    rdx = t299;

    // 0x1815bab09: or rdx, qword ptr [rbp - 0x348]
    rdx = t300;

    // 0x1815bab10: or rdx, qword ptr [rbp - 0x350]
    rdx = t301;

    // 0x1815bab17: mov r15, qword ptr [rbp - 0xf8]
    r15 = v16209;

    // 0x1815bab1e: or r15, rcx
    r15 = v16579;

    // 0x1815bab21: or rdx, r15
    rdx = v16840;

    // 0x1815bab2b: or rdx, r13
    rdx = v16856;

    // 0x1815bab2e: or rdx, qword ptr [rbp - 0xa0]
    rdx = t302;

    // 0x1815bab46: imul rax, rdx
    rax = t303;

    // 0x1815bab54: add rcx, rax
    rcx = t304;

    // 0x1815bab66: mov rsi, qword ptr [rbp - 0x328]
    rsi = v3828;

    // 0x1815bab6d: or rsi, qword ptr [rbp - 0x338]
    rsi = v3717;

    // 0x1815bab74: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3516;

    // 0x1815bab7b: mov r9, qword ptr [rbp - 0xb0]
    r9 = v16161;

    // 0x1815bab82: sub rax, r9
    rax = t305;

    // 0x1815bab9b: or rsi, qword ptr [rbp - 0x318]
    rsi = v3920;

    // 0x1815babbd: or r15, r13
    r15 = v16601;

    // 0x1815babc0: or r15, rcx
    r15 = v17014;

    // 0x1815babc7: add r15, r9
    r15 = v16941;

    // 0x1815babca: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3382;

    // 0x1815babd1: mov r14, qword ptr [rbp - 0x358]
    r14 = v3529;

    // 0x1815babd8: imul rax, r14
    rax = t306;

    // 0x1815babe6: imul rdi, rax
    rdi = t307;

    // 0x1815babf4: imul r10, rax
    r10 = t308;

    // 0x1815babf8: mov r9d, dword ptr [rbp - 0xe0]
    r9 = t309;

    // 0x1815babff: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v4906;

    // 0x1815bac06: add r9, r13
    r9 = v17074;

    // 0x1815bac09: mov rax, qword ptr [rbp - 0x1f0]
    rax = v8481;

    // 0x1815bac10: add rax, rax
    rax = v17086;

    // 0x1815bac13: mov r8, r9
    r8 = v17078;

    // 0x1815bac16: sub r8, rax
    r8 = v17096;

    // 0x1815bac19: mov eax, r8d
    rax = t309;

    // 0x1815bac1c: and eax, 0xc240a404
    rax = t310;

    // 0x1815bac21: add rax, rax
    rax = t311;

    // 0x1815bac29: add rcx, r8
    rcx = t312;

    // 0x1815bac2c: mov rsi, rcx
    rsi = v17126;

    // 0x1815bac2f: sub rcx, rax
    rcx = t313;

    // 0x1815bac32: add rdi, r14
    rdi = t314;

    // 0x1815bac3f: and rsi, r12
    rsi = t315;

    // 0x1815bac42: mov rdx, rsi
    rdx = v17154;

    // 0x1815bac45: shr rdx, 2
    rdx = t316;

    // 0x1815bac52: setb al
    rax = t317;

    // 0x1815bac55: and rcx, r12
    rcx = t318;

    // 0x1815bac5d: seta dl
    rdx = t319;

    // 0x1815bac63: adc eax, 0
    rax = t320;

    // 0x1815bac70: mov r13, qword ptr [rbp - 0x1e8]
    r13 = v9977;

    // 0x1815bac77: mov r12d, dword ptr [rbp - 0x80]
    r12 = t182;

    // 0x1815bac82: sbb eax, edx
    rax = t321;

    // 0x1815bac84: mov rdx, r10
    rdx = v17069;

    // 0x1815bac87: sub rdx, r14
    rdx = t322;

    // 0x1815bac8a: add rdx, rcx
    rdx = t323;

    // 0x1815bac8d: shl rax, 0x24
    rax = t324;

    // 0x1815bac91: add rdx, rax
    rdx = t325;

    // 0x1815bac94: imul rdx, r11
    rdx = v17283;

    // 0x1815bac98: add rdi, rdx
    rdi = t326;

    // 0x1815bac9b: sub r10, rdx
    r10 = t327;

    // 0x1815bac9e: mov r8, qword ptr [rbp - 0xb8]
    r8 = v15820;

    // 0x1815baca5: imul r8, r10
    r8 = v17303;

    // 0x1815bacb3: mov rax, r14
    rax = v17055;

    // 0x1815bacb6: imul rax, rcx
    rax = t328;

    // 0x1815bacba: add rax, r10
    rax = t329;

    // 0x1815bacc0: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3516;

    // 0x1815bacc7: imul rcx, rdx
    rcx = t330;

    // 0x1815baccb: add rdx, r10
    rdx = t331;

    // 0x1815bacce: add rcx, r10
    rcx = t332;

    // 0x1815bacd1: sub rdx, r14
    rdx = t333;

    // 0x1815bacd4: sub rcx, r14
    rcx = t334;

    // 0x1815bacd7: add rdi, r8
    rdi = t335;

    // 0x1815bacda: sub rax, r8
    rax = t336;

    // 0x1815bacdd: sub rdx, r8
    rdx = t337;

    // 0x1815bace0: sub rcx, r8
    rcx = t338;

    // 0x1815bace8: add rdi, rax
    rdi = v17378;

    // 0x1815baceb: sub rdx, rax
    rdx = v17394;

    // 0x1815bacee: sub rcx, rax
    rcx = v17402;

    // 0x1815bacf1: mov r8, qword ptr [rbp - 8]
    r8 = v15271;

    // 0x1815bacf9: add rdi, rdx
    rdi = v17414;

    // 0x1815bacfc: sub rcx, rdx
    rcx = v17430;

    // 0x1815bacff: mov r11, qword ptr [rbp - 0x18]
    r11 = v15378;

    // 0x1815bad07: add rcx, rdi
    rcx = v17444;

    // 0x1815bad14: imul rdx, qword ptr [rbp - 0x210]
    rdx = t339;

    // 0x1815bad26: add rax, rdx
    rax = t340;

    // 0x1815bad29: imul rax, qword ptr [rbp - 0x288]
    rax = t341;

    // 0x1815bad31: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v16209;

    // 0x1815bad38: or rdi, qword ptr [rbp - 0x88]
    rdi = v17014;

    // 0x1815bad3f: mov r9, qword ptr [rbp - 0x170]
    r9 = v4436;

    // 0x1815bad46: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3627;

    // 0x1815bad4d: sub r9, rdx
    r9 = v17503;

    // 0x1815bad54: mov rsi, qword ptr [rbp - 0x10]
    rsi = v15879;

    // 0x1815bad58: sub rsi, rdx
    rsi = v17519;

    // 0x1815bad5b: add rdx, rdi
    rdx = v17515;

    // 0x1815bad5e: sub rsi, rdi
    rsi = v17521;

    // 0x1815bad61: sub r9, rdi
    r9 = v17507;

    // 0x1815bad68: add rdx, rsi
    rdx = v17553;

    // 0x1815bad6b: sub r9, rsi
    r9 = v17545;

    // 0x1815bad72: add r9, rdx
    r9 = v17557;

    // 0x1815bad7c: mov rdx, qword ptr [rbp - 0x208]
    rdx = v4844;

    // 0x1815bad83: mov r10, qword ptr [rbp - 0x200]
    r10 = v4827;

    // 0x1815bad8a: add rdx, r10
    rdx = v17598;

    // 0x1815bad8d: mov rsi, qword ptr [rbp - 0x278]
    rsi = v5509;

    // 0x1815bad94: add rsi, rsi
    rsi = v17608;

    // 0x1815bad97: mov rdi, rdx
    rdi = v17600;

    // 0x1815bad9a: mov r14, rdx
    r14 = v17600;

    // 0x1815bad9d: sub rdi, rsi
    rdi = v17618;

    // 0x1815bada8: add rdx, rdx
    rdx = v17632;

    // 0x1815badb1: lea r8, [rdi + r9]
    r8 = v17647;

    // 0x1815badbc: mov rsi, r8
    rsi = v17651;

    // 0x1815badbf: sub rsi, rdx
    rsi = v17659;

    // 0x1815badc9: mov r12, r9
    r12 = v17669;

    // 0x1815badcc: mov r9, r8
    r9 = v17651;

    // 0x1815badfb: mov r12, qword ptr [rbp - 0x60]
    r12 = v14019;

    // 0x1815bae13: mov r12, qword ptr [rbp - 0x330]
    r12 = v2673;

    // 0x1815bae1a: mov r9, qword ptr [rbp - 0xe8]
    r9 = v15537;

    // 0x1815bae25: mov rdi, qword ptr [rbp - 0x110]
    rdi = v15988;

    // 0x1815bae31: mov rdi, qword ptr [rbp - 0x30]
    rdi = v16607;

    // 0x1815bae42: mov rdi, qword ptr [rbp - 0x118]
    rdi = v16915;

    // 0x1815bae69: mov rax, qword ptr [rbp - 0x170]
    rax = v17577;

    // 0x1815bae7f: or rdx, rsi
    rdx = v17707;

    // 0x1815bae82: mov rax, qword ptr [rbp - 0x78]
    rax = v16966;

    // 0x1815bae86: or rax, qword ptr [rbp - 0x168]
    rax = v16849;

    // 0x1815bae8d: or rax, r11
    rax = v17460;

    // 0x1815bae90: or rax, qword ptr [rbp - 0xa0]
    rax = v14477;

    // 0x1815bae97: mov rcx, rax
    rcx = v17917;

    // 0x1815bae9a: mov rax, qword ptr [rbp - 0x360]
    rax = v3557;

    // 0x1815baea4: imul rax, rcx
    rax = v17928;

    // 0x1815baebd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v14089;

    // 0x1815baec1: sub rax, rcx
    rax = t342;

    // 0x1815baec4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v14898;

    // 0x1815baecc: add rax, rcx
    rax = v17961;

    // 0x1815baecf: mov rdx, qword ptr [rbp - 0x58]
    rdx = v14997;

    // 0x1815baed3: sub rdx, rax
    rdx = t343;

    // 0x1815baee0: add rcx, rdx
    rcx = t344;

    // 0x1815baee3: mov r8, qword ptr [rbp - 0x68]
    r8 = v14926;

    // 0x1815baeeb: add rcx, rax
    rcx = v17977;

    // 0x1815baeee: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v15447;

    // 0x1815baef5: sub rdx, rcx
    rdx = t345;

    // 0x1815baf02: add rax, rdx
    rax = t346;

    // 0x1815baf05: add rcx, qword ptr [rbp - 0x290]
    rcx = t347;

    // 0x1815baf16: add rdx, rcx
    rdx = t348;

    // 0x1815baf1d: add rdx, rax
    rdx = v18049;

    // 0x1815baf32: imul rcx, qword ptr [rbp - 0x1b0]
    rcx = t349;

    // 0x1815baf44: add rax, rcx
    rax = t350;

    // 0x1815baf47: imul rax, qword ptr [rbp - 0x40]
    rax = v18088;

    // 0x1815baf4c: sub rcx, rax
    rcx = t351;

    // 0x1815baf59: add rdx, rcx
    rdx = t352;

    // 0x1815baf60: sub rcx, rdx
    rcx = v18100;

    // 0x1815baf6d: lea rdi, [rcx + rsi]
    rdi = t353;

    // 0x1815baf75: sub rcx, rdi
    rcx = v18122;

    // 0x1815baf82: add r8, rcx
    r8 = t354;

    // 0x1815baf8a: sub rcx, r8
    rcx = v18138;

    // 0x1815baf8d: add rcx, rsi
    rcx = t355;

    // 0x1815baf94: add rax, qword ptr [rbp - 0x368]
    rax = t356;

    // 0x1815baf9b: add rax, rdx
    rax = v18180;

    // 0x1815baf9e: add rax, rdi
    rax = v18188;

    // 0x1815bafa1: add rax, r8
    rax = v18196;

    // 0x1815bafa4: add rax, rcx
    rax = v18204;

    // 0x1815bafa7: add rax, r9
    rax = t357;

    // 0x1815bafb4: add rcx, rax
    rcx = t358;

    // 0x1815bafbe: pop rbp
    rbp = v2057;

    // 0x1803bf6d3: mov rsp, r12
    rsp = v17768;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v17783;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v17796;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v16814;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v17820;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v17045;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v17466;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v17490;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    rax = v17866;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v17940;

    // 0x180198963: mov rdi, rcx
    rdi = v18278;

    // 0x180198970: mov r8, rcx
    r8 = v18278;

    // 0x180198973: imul r8, rax
    r8 = t359;

    // 0x180198977: mov r14, r8
    r14 = v18416;

    // 0x18019897a: shr r14, 0x20
    r14 = t360;

    // 0x18019897e: mov rcx, r8
    rcx = v18416;

    // 0x180198981: shr rcx, 0x3c
    rcx = t361;

    // 0x180198985: shr r14, cl
    r14 = t362;

    // 0x180198988: mov rsi, rdx
    rsi = v18280;

    // 0x18019898b: xor r14, r8
    r14 = t363;

    // 0x18019898e: imul r14, rax
    r14 = t364;

    // 0x180198992: xor r14, rdi
    r14 = t365;

    // 0x18019899f: imul rax, r14
    rax = t366;

    // 0x1801989aa: neg rax
    rax = t367;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t368;

    // 0x1801989c6: neg rax
    rax = t369;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t370;

    // 0x1801989e2: neg rax
    rax = t371;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t372;

    // 0x180198a01: xor r8, rdi
    r8 = t373;

    // 0x180198a04: xor r8, rax
    r8 = t374;

    // 0x180198a11: imul rax, r14
    rax = t375;

    // 0x180198a1c: sub r9, rax
    r9 = t376;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t377;
    *(uint8_t*)0x7fff001fee4e = t378;
    *(uint8_t*)0x7fff001fee4d = t379;
    *(uint8_t*)0x7fff001fee4c = t380;
    *(uint8_t*)0x7fff001fee4b = t381;
    *(uint8_t*)0x7fff001fee4a = t382;
    *(uint8_t*)0x7fff001fee49 = t383;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t384;
    *(uint8_t*)0x7fff001fee7e = t385;
    *(uint8_t*)0x7fff001fee7d = t386;
    *(uint8_t*)0x7fff001fee7c = t387;
    *(uint8_t*)0x7fff001fee7b = t388;
    *(uint8_t*)0x7fff001fee7a = t389;
    *(uint8_t*)0x7fff001fee79 = t390;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t391;
    *(uint8_t*)0x7fff001fee26 = t392;
    *(uint8_t*)0x7fff001fee25 = t393;
    *(uint8_t*)0x7fff001fee24 = t394;
    *(uint8_t*)0x7fff001fee23 = t395;
    *(uint8_t*)0x7fff001fee22 = t396;
    *(uint8_t*)0x7fff001fee21 = t397;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t398;
    *(uint8_t*)0x7fff001feebe = t399;
    *(uint8_t*)0x7fff001feebd = t400;
    *(uint8_t*)0x7fff001feebc = t401;
    *(uint8_t*)0x7fff001feebb = t402;
    *(uint8_t*)0x7fff001feeba = t403;
    *(uint8_t*)0x7fff001feeb9 = t404;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t405;
    *(uint8_t*)0x7fff001feec6 = t406;
    *(uint8_t*)0x7fff001feec5 = t407;
    *(uint8_t*)0x7fff001feec4 = t408;
    *(uint8_t*)0x7fff001feec3 = t409;
    *(uint8_t*)0x7fff001feec2 = t410;
    *(uint8_t*)0x7fff001feec1 = t411;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t412;
    *(uint8_t*)0x7fff001feee6 = t413;
    *(uint8_t*)0x7fff001feee5 = t414;
    *(uint8_t*)0x7fff001feee4 = t415;
    *(uint8_t*)0x7fff001feee3 = t416;
    *(uint8_t*)0x7fff001feee2 = t417;
    *(uint8_t*)0x7fff001feee1 = t418;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t419;
    *(uint8_t*)0x7fff001feefe = t420;
    *(uint8_t*)0x7fff001feefd = t421;
    *(uint8_t*)0x7fff001feefc = t422;
    *(uint8_t*)0x7fff001feefb = t423;
    *(uint8_t*)0x7fff001feefa = t424;
    *(uint8_t*)0x7fff001feef9 = t425;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t426;
    *(uint8_t*)0x7fff001fef0e = t427;
    *(uint8_t*)0x7fff001fef0d = t428;
    *(uint8_t*)0x7fff001fef0c = t429;
    *(uint8_t*)0x7fff001fef0b = t430;
    *(uint8_t*)0x7fff001fef0a = t431;
    *(uint8_t*)0x7fff001fef09 = t432;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t433;
    *(uint8_t*)0x7fff001fef36 = t434;
    *(uint8_t*)0x7fff001fef35 = t435;
    *(uint8_t*)0x7fff001fef34 = t436;
    *(uint8_t*)0x7fff001fef33 = t437;
    *(uint8_t*)0x7fff001fef32 = t438;
    *(uint8_t*)0x7fff001fef31 = t439;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t440;
    *(uint8_t*)0x7fff001fef66 = t441;
    *(uint8_t*)0x7fff001fef65 = t442;
    *(uint8_t*)0x7fff001fef64 = t443;
    *(uint8_t*)0x7fff001fef63 = t444;
    *(uint8_t*)0x7fff001fef62 = t445;
    *(uint8_t*)0x7fff001fef61 = t446;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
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

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t447;
    *(uint8_t*)0x7fff001fef7e = t448;
    *(uint8_t*)0x7fff001fef7d = t449;
    *(uint8_t*)0x7fff001fef7c = t450;
    *(uint8_t*)0x7fff001fef7b = t451;
    *(uint8_t*)0x7fff001fef7a = t452;
    *(uint8_t*)0x7fff001fef79 = t453;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t454;
    *(uint8_t*)0x7fff001fefbe = t455;
    *(uint8_t*)0x7fff001fefbd = t456;
    *(uint8_t*)0x7fff001fefbc = t457;
    *(uint8_t*)0x7fff001fefbb = t458;
    *(uint8_t*)0x7fff001fefba = t459;
    *(uint8_t*)0x7fff001fefb9 = t460;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ffa75: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d342d7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d342e8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1815b818c: push rbp
    *(uint8_t*)0x7fff001fee37 = t454;
    *(uint8_t*)0x7fff001fee36 = t455;
    *(uint8_t*)0x7fff001fee35 = t456;
    *(uint8_t*)0x7fff001fee34 = t457;
    *(uint8_t*)0x7fff001fee33 = t458;
    *(uint8_t*)0x7fff001fee32 = t459;
    *(uint8_t*)0x7fff001fee31 = t460;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815b819f: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1815b81ab: mov qword ptr [rbp - 0x270], rdi
    *(uint8_t*)0x7fff001febc7 = t461;
    *(uint8_t*)0x7fff001febc6 = t462;
    *(uint8_t*)0x7fff001febc5 = t463;
    *(uint8_t*)0x7fff001febc4 = t464;
    *(uint8_t*)0x7fff001febc3 = t465;
    *(uint8_t*)0x7fff001febc2 = t466;
    *(uint8_t*)0x7fff001febc1 = t467;
    *(uint64_t*)0x7fff001febc0 = v2805;

    // 0x1815b81d1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x49a1b1fd1486accd;

    // 0x1815b81d8: mov byte ptr [rbp - 0x21], r13b
    *(uint8_t*)0x7fff001fee0f = 0x0;

    // 0x1815b81e8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x49a1b1fd1486acce;

    // 0x1815b81ef: mov qword ptr [rbp - 0x2f8], rsi
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v2862;

    // 0x1815b8206: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t468;
    *(uint8_t*)0x7fff001fed86 = t469;
    *(uint8_t*)0x7fff001fed85 = t470;
    *(uint8_t*)0x7fff001fed84 = t471;
    *(uint8_t*)0x7fff001fed83 = t472;
    *(uint8_t*)0x7fff001fed82 = t473;
    *(uint8_t*)0x7fff001fed81 = t474;
    *(uint64_t*)0x7fff001fed80 = v2884;

    // 0x1815b8230: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfebe703760251dfa;

    // 0x1815b825f: mov qword ptr [rbp - 0x2e8], rbx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v2950;

    // 0x1815b82d4: mov qword ptr [rbp - 0x2e0], r9
    *(uint8_t*)0x7fff001feb57 = t475;
    *(uint8_t*)0x7fff001feb56 = t476;
    *(uint8_t*)0x7fff001feb55 = t477;
    *(uint8_t*)0x7fff001feb54 = t478;
    *(uint8_t*)0x7fff001feb53 = t479;
    *(uint8_t*)0x7fff001feb52 = t480;
    *(uint8_t*)0x7fff001feb51 = t481;
    *(uint64_t*)0x7fff001feb50 = v3025;

    // 0x1815b8323: mov qword ptr [rbp - 0x2d8], r14
    *(uint8_t*)0x7fff001feb5f = t482;
    *(uint8_t*)0x7fff001feb5e = t483;
    *(uint8_t*)0x7fff001feb5d = t484;
    *(uint8_t*)0x7fff001feb5c = t485;
    *(uint8_t*)0x7fff001feb5b = t486;
    *(uint8_t*)0x7fff001feb5a = t487;
    *(uint8_t*)0x7fff001feb59 = t488;
    *(uint64_t*)0x7fff001feb58 = v3110;

    // 0x1815b8342: cmp r10, rcx
    *(bytes<0>*)<sym> = t489;

    // 0x1815b8349: mov qword ptr [rbp - 0x350], r8
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v3292;

    // 0x1815b8368: mov qword ptr [rbp - 0x348], r8
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v3323;

    // 0x1815b8383: mov qword ptr [rbp - 0x210], r8
    *(uint64_t*)0x7fff001fec20 = v3352;

    // 0x1815b8392: and edi, edx
    *(bytes<0>*)<sym> = t490;

    // 0x1815b8394: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = t491;
    *(uint8_t*)0x7fff001fec86 = t492;
    *(uint8_t*)0x7fff001fec85 = t493;
    *(uint8_t*)0x7fff001fec84 = t494;
    *(uint8_t*)0x7fff001fec83 = t495;
    *(uint8_t*)0x7fff001fec82 = t496;
    *(uint8_t*)0x7fff001fec81 = t497;
    *(uint64_t*)0x7fff001fec80 = v3382;

    // 0x1815b83ae: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = t498;
    *(uint8_t*)0x7fff001feace = t499;
    *(uint8_t*)0x7fff001feacd = t500;
    *(uint8_t*)0x7fff001feacc = t501;
    *(uint8_t*)0x7fff001feacb = t502;
    *(uint8_t*)0x7fff001feaca = t503;
    *(uint8_t*)0x7fff001feac9 = t504;
    *(uint64_t*)0x7fff001feac8 = v3406;

    // 0x1815b83b9: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x48;
    *(uint8_t*)0x7fff001feba6 = 0x48;
    *(uint8_t*)0x7fff001feba5 = 0x2f;
    *(uint8_t*)0x7fff001feba4 = 0xdb;
    *(uint8_t*)0x7fff001feba3 = 0xef;
    *(uint8_t*)0x7fff001feba2 = 0x89;
    *(uint8_t*)0x7fff001feba1 = 0x7a;
    *(uint64_t*)0x7fff001feba0 = v3425;

    // 0x1815b83c5: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = t505;
    *(uint8_t*)0x7fff001feb46 = t506;
    *(uint8_t*)0x7fff001feb45 = t507;
    *(uint8_t*)0x7fff001feb44 = t508;
    *(uint8_t*)0x7fff001feb43 = t509;
    *(uint8_t*)0x7fff001feb42 = t510;
    *(uint8_t*)0x7fff001feb41 = t511;
    *(uint64_t*)0x7fff001feb40 = v3438;

    // 0x1815b83d1: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = t512;
    *(uint8_t*)0x7fff001feb2e = t513;
    *(uint8_t*)0x7fff001feb2d = t514;
    *(uint8_t*)0x7fff001feb2c = t515;
    *(uint8_t*)0x7fff001feb2b = t516;
    *(uint8_t*)0x7fff001feb2a = t517;
    *(uint8_t*)0x7fff001feb29 = t518;
    *(uint64_t*)0x7fff001feb28 = v3451;

    // 0x1815b83dd: mov qword ptr [rbp - 0x310], rcx
    *(uint8_t*)0x7fff001feb27 = t519;
    *(uint8_t*)0x7fff001feb26 = t520;
    *(uint8_t*)0x7fff001feb25 = t521;
    *(uint8_t*)0x7fff001feb24 = t522;
    *(uint8_t*)0x7fff001feb23 = t523;
    *(uint8_t*)0x7fff001feb22 = t524;
    *(uint8_t*)0x7fff001feb21 = t525;
    *(uint64_t*)0x7fff001feb20 = v3464;

    // 0x1815b83ec: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = t526;
    *(uint8_t*)0x7fff001feb16 = t527;
    *(uint8_t*)0x7fff001feb15 = t528;
    *(uint8_t*)0x7fff001feb14 = t529;
    *(uint8_t*)0x7fff001feb13 = t530;
    *(uint8_t*)0x7fff001feb12 = t531;
    *(uint8_t*)0x7fff001feb11 = t532;
    *(uint64_t*)0x7fff001feb10 = v3477;

    // 0x1815b83fb: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v3490;

    // 0x1815b840a: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = t533;
    *(uint8_t*)0x7fff001febb6 = t534;
    *(uint8_t*)0x7fff001febb5 = t535;
    *(uint8_t*)0x7fff001febb4 = t536;
    *(uint8_t*)0x7fff001febb3 = t537;
    *(uint8_t*)0x7fff001febb2 = t538;
    *(uint8_t*)0x7fff001febb1 = t539;
    *(uint64_t*)0x7fff001febb0 = v3503;

    // 0x1815b8419: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t540;
    *(uint8_t*)0x7fff001fec7e = t541;
    *(uint8_t*)0x7fff001fec7d = t542;
    *(uint8_t*)0x7fff001fec7c = t543;
    *(uint8_t*)0x7fff001fec7b = t544;
    *(uint8_t*)0x7fff001fec7a = t545;
    *(uint8_t*)0x7fff001fec79 = t546;
    *(uint64_t*)0x7fff001fec78 = v3516;

    // 0x1815b8428: mov qword ptr [rbp - 0x358], rcx
    *(uint8_t*)0x7fff001feadf = t547;
    *(uint8_t*)0x7fff001feade = t548;
    *(uint8_t*)0x7fff001feadd = t549;
    *(uint8_t*)0x7fff001feadc = t550;
    *(uint8_t*)0x7fff001feadb = t551;
    *(uint8_t*)0x7fff001feada = t552;
    *(uint8_t*)0x7fff001fead9 = t553;
    *(uint64_t*)0x7fff001fead8 = v3529;

    // 0x1815b8437: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = t554;
    *(uint8_t*)0x7fff001febae = t555;
    *(uint8_t*)0x7fff001febad = t556;
    *(uint8_t*)0x7fff001febac = t557;
    *(uint8_t*)0x7fff001febab = t558;
    *(uint8_t*)0x7fff001febaa = t559;
    *(uint8_t*)0x7fff001feba9 = t560;
    *(uint64_t*)0x7fff001feba8 = v3542;

    // 0x1815b844e: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v3557;

    // 0x1815b84f0: mov qword ptr [rbp - 0x338], rcx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v3717;

    // 0x1815b850b: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3627;

    // 0x1815b8534: mov qword ptr [rbp - 0x2d0], r9
    *(uint8_t*)0x7fff001feb67 = 0x9a;
    *(uint8_t*)0x7fff001feb66 = 0x73;
    *(uint8_t*)0x7fff001feb65 = 0x23;
    *(uint8_t*)0x7fff001feb64 = 0xcc;
    *(uint8_t*)0x7fff001feb63 = 0xb0;
    *(uint8_t*)0x7fff001feb62 = 0x66;
    *(uint8_t*)0x7fff001feb61 = 0x39;
    *(uint64_t*)0x7fff001feb60 = v3706;

    // 0x1815b854a: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v3828;

    // 0x1815b8557: mov dword ptr [rbp - 0x258], r10d
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint8_t*)0x7fff001febd8 = 0x1;
    *(uint32_t*)0x7fff001febd8 = 0x1;

    // 0x1815b8597: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v3920;

    // 0x1815b85a6: mov dword ptr [rbp - 0x254], eax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x1;
    *(uint32_t*)0x7fff001febdc = 0x1;

    // 0x1815b85e4: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4009;

    // 0x1815b861f: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4091;

    // 0x1815b865b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4167;

    // 0x1815b86b9: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v4211;

    // 0x1815b86cd: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4007;

    // 0x1815b86de: mov qword ptr [rbp - 0x118], r15
    *(uint64_t*)0x7fff001fed18 = v2818;

    // 0x1815b8719: cmp r15, r9
    *(bytes<0>*)<sym> = 0xf9d91c3c52a7d88e;

    // 0x1815b871f: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4423;

    // 0x1815b873f: mov dword ptr [rbp - 0x178], ebx
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x1815b875c: cmp r9d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8764: mov qword ptr [rbp - 0x330], r12
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x7f;
    *(uint8_t*)0x7fff001feb04 = 0xff;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x1f;
    *(uint8_t*)0x7fff001feb01 = 0xee;
    *(uint64_t*)0x7fff001feb00 = v2673;

    // 0x1815b877c: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v4436;

    // 0x1815b878d: test r12d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b87d2: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x10;

    // 0x1815b87d5: mov qword ptr [rbp - 0x300], r13
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v4483;

    // 0x1815b87f0: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8834: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x18;

    // 0x1815b8850: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8865: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v4827;

    // 0x1815b887d: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v4844;

    // 0x1815b8895: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v4861;

    // 0x1815b88a9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4876;

    // 0x1815b88ba: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4891;

    // 0x1815b88cc: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4906;

    // 0x1815b88dd: mov qword ptr [r10 + rdx], rax
    *(uint64_t*)0x7fff001fed30 = v4919;

    // 0x1815b88e1: mov qword ptr [r11 + rdx], rax
    *(uint64_t*)0x7fff001fed30 = v4919;

    // 0x1815b8916: mov qword ptr [rbp - 0x168], r12
    *(uint64_t*)0x7fff001fecc8 = v4995;

    // 0x1815b894e: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v5068;

    // 0x1815b8997: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5134;

    // 0x1815b89d5: cmp rax, r8
    *(bytes<0>*)<sym> = v5193;

    // 0x1815b89db: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v5184;

    // 0x1815b89e2: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v5202;

    // 0x1815b89ea: mov qword ptr [r9 + r11], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5098;

    // 0x1815b89f5: mov qword ptr [rbp - 0x160], r8
    *(uint64_t*)0x7fff001fecd0 = v5269;

    // 0x1815b8a13: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v5301;

    // 0x1815b8a2b: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5338;

    // 0x1815b8a46: cmp rax, r14
    *(bytes<0>*)<sym> = v5379;

    // 0x1815b8a53: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v5409;

    // 0x1815b8a5e: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v5435;

    // 0x1815b8a6c: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v5466;

    // 0x1815b8aa6: mov qword ptr [rbp - 0x278], r14
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v5509;

    // 0x1815b8ab7: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5550;

    // 0x1815b8ac8: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v5540;

    // 0x1815b8afb: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5672;

    // 0x1815b8b03: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v5691;

    // 0x1815b8b0d: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8b15: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v5724;

    // 0x1815b8b22: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5739;

    // 0x1815b8b30: cmp r14w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8b47: cmp di, r14w
    *(bytes<0>*)<sym> = 0x982;

    // 0x1815b8b51: mov qword ptr [rbp - 0x268], r8
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v5785;

    // 0x1815b8b64: mov word ptr [r15 + rbx], dx
    *(uint8_t*)0x7fff001fed31 = 0x6f;
    *(uint16_t*)0x7fff001fed30 = 0x6f4b;

    // 0x1815b8b6c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5847;

    // 0x1815b8b7d: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8ba9: mov dword ptr [rbp - 0x1a0], edi
    *(uint32_t*)0x7fff001fec90 = 0x890;

    // 0x1815b8bb3: mov qword ptr [rbp - 0x260], r13
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v5961;

    // 0x1815b8bbf: mov dword ptr [rbp - 0x24c], ebx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint32_t*)0x7fff001febe4 = 0x0;

    // 0x1815b8bd1: mov dword ptr [rbp - 0x250], edi
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint8_t*)0x7fff001febe0 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x1815b8be8: cmp word ptr [rbp - 0xf0], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8c01: mov qword ptr [r12 + rax], r8
    *(uint64_t*)0x7fff001fece0 = v6038;

    // 0x1815b8c08: test r10d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8c18: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v6075;

    // 0x1815b8c24: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v6095;

    // 0x1815b8c3c: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8c42: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5775;

    // 0x1815b8c55: test ecx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8c8b: cmp word ptr [rbp - 0x1a0], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8c9c: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8caf: cmp bx, di
    *(bytes<0>*)<sym> = 0x890;

    // 0x1815b8cf3: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8d4f: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v6486;

    // 0x1815b8d69: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v6435;

    // 0x1815b8d7b: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v6547;

    // 0x1815b8d91: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6580;

    // 0x1815b8da2: mov dword ptr [rbp - 0x180], ecx
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x1815b8ded: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v6710;

    // 0x1815b8df4: mov dword ptr [rbp - 0x248], esi
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x0;
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x1815b8dfa: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6617;

    // 0x1815b8e0b: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6759;

    // 0x1815b8e15: mov dword ptr [rbp - 0x174], esi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint32_t*)0x7fff001fecbc = 0x0;

    // 0x1815b8e3b: cmp bx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8e45: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8e57: mov qword ptr [rbp - 0x198], rax
    *(uint64_t*)0x7fff001fec98 = v6870;

    // 0x1815b8e6e: mov dword ptr [rbp - 0x148], eax
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x1815b8e7e: mov dword ptr [rbp - 0xe0], eax
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1815b8e87: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8e92: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v6966;

    // 0x1815b8ea4: cmp cx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8ed7: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v7063;

    // 0x1815b8eec: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v7085;

    // 0x1815b8ef8: mov dword ptr [rbp - 0x244], edi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint32_t*)0x7fff001febec = 0x0;

    // 0x1815b8f02: mov qword ptr [rbp - 0x2b8], rsi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v7121;

    // 0x1815b8f20: and dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x173;

    // 0x1815b8f29: cmp word ptr [rbp - 0x174], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8f4d: test ebx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8f64: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8f6d: test dword ptr [rbp - 0x140], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8f80: cmp word ptr [rbp - 0xe0], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8f90: test r13d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b8faa: cmp word ptr [rbp - 0x60], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9006: cmp rcx, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9040: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v7499;

    // 0x1815b9052: mov qword ptr [rbp - 0x148], r8
    *(uint64_t*)0x7fff001fece8 = v7555;

    // 0x1815b906b: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7588;

    // 0x1815b90b8: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7689;

    // 0x1815b90c7: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v7711;

    // 0x1815b90d1: mov dword ptr [rbp - 0x140], ebx
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x1815b90e8: mov dword ptr [rbp - 0x1c8], ebx
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x1815b90f4: cmp ax, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9118: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9122: cmp si, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b914a: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b915b: mov dword ptr [rbp - 0x1f0], ebx
    *(uint32_t*)0x7fff001fec40 = 0x23fa;

    // 0x1815b9178: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v7988;

    // 0x1815b9186: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v8010;

    // 0x1815b9192: mov dword ptr [rbp - 0x238], eax
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x0;
    *(uint32_t*)0x7fff001febf8 = 0x0;

    // 0x1815b919e: mov dword ptr [rbp - 0x240], edi
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x1815b91bd: and dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x23fa;

    // 0x1815b91c6: cmp word ptr [rbp - 0x140], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b91dc: test edi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b91ef: test r12d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9201: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b920a: cmp r13w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9217: test r10d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9244: cmp word ptr [rbp - 0x10], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9293: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b92e2: mov eax, eax
    *(bytes<0>*)<sym> = t561;

    // 0x1815b92eb: mov edx, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x1815b92f6: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v8481;

    // 0x1815b92fd: lea edi, [rcx + rax]
    *(bytes<0>*)<sym> = t562;

    // 0x1815b9311: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8429;

    // 0x1815b9320: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v8543;

    // 0x1815b9339: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v8576;

    // 0x1815b9350: mov eax, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x1815b9352: and eax, edx
    *(bytes<0>*)<sym> = t563;

    // 0x1815b9354: and r13d, edx
    *(bytes<0>*)<sym> = t564;

    // 0x1815b9359: and edx, 0x404
    *(bytes<0>*)<sym> = t565;

    // 0x1815b935f: add edx, edx
    *(bytes<0>*)<sym> = t566;

    // 0x1815b9361: neg edx
    *(bytes<0>*)<sym> = t567;

    // 0x1815b9363: lea r10d, [rdi + rdx]
    *(bytes<0>*)<sym> = t568;

    // 0x1815b9367: add r10d, 0x2404
    *(bytes<0>*)<sym> = t569;

    // 0x1815b9374: lea r12d, [rdi + r11]
    *(bytes<0>*)<sym> = t570;

    // 0x1815b937d: and edi, edx
    *(bytes<0>*)<sym> = t564;

    // 0x1815b937f: and r12d, edx
    *(bytes<0>*)<sym> = t571;

    // 0x1815b9382: and r10d, edx
    *(bytes<0>*)<sym> = t572;

    // 0x1815b9390: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8701;

    // 0x1815b9396: mov dword ptr [rbp - 0x234], ebx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x1815b93a1: mov edx, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x1815b93a3: shr edx, 0xe
    *(bytes<0>*)<sym> = t573;

    // 0x1815b93a8: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t574;
    *(uint8_t*)0x7fff001fecee = t575;
    *(uint8_t*)0x7fff001feced = t576;
    *(uint8_t*)0x7fff001fecec = t577;
    *(uint8_t*)0x7fff001feceb = t578;
    *(uint8_t*)0x7fff001fecea = t579;
    *(uint8_t*)0x7fff001fece9 = t580;
    *(uint64_t*)0x7fff001fece8 = v8743;

    // 0x1815b93af: and esi, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x1815b93b7: mov dword ptr [rbp - 0x1e8], esi
    *(uint8_t*)0x7fff001fec4b = t582;
    *(uint8_t*)0x7fff001fec4a = t583;
    *(uint8_t*)0x7fff001fec49 = t584;
    *(uint32_t*)0x7fff001fec48 = v8763;

    // 0x1815b93c3: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v8782;

    // 0x1815b93c7: mov r15d, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x1815b93ca: shr r15d, 0xd
    *(bytes<0>*)<sym> = t585;

    // 0x1815b93ce: mov dword ptr [rbp - 0x130], r15d
    *(uint8_t*)0x7fff001fed03 = t586;
    *(uint8_t*)0x7fff001fed02 = t587;
    *(uint8_t*)0x7fff001fed01 = t588;
    *(uint8_t*)0x7fff001fed00 = t589;
    *(uint32_t*)0x7fff001fed00 = v8803;

    // 0x1815b93db: cmp ax, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b93ec: and eax, r14d
    *(bytes<0>*)<sym> = t581;

    // 0x1815b93f5: mov dword ptr [rbp - 0x1e0], eax
    *(uint8_t*)0x7fff001fec53 = t590;
    *(uint8_t*)0x7fff001fec52 = t591;
    *(uint8_t*)0x7fff001fec51 = t592;
    *(uint32_t*)0x7fff001fec50 = v8854;

    // 0x1815b9401: cmp r12d, r11d
    *(bytes<0>*)<sym> = t593;

    // 0x1815b940a: cmp di, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9414: shr edi, 0xd
    *(bytes<0>*)<sym> = t594;

    // 0x1815b9417: lea r11d, [rdi + rbx*2]
    *(bytes<0>*)<sym> = t595;

    // 0x1815b941f: and eax, r8d
    *(bytes<0>*)<sym> = t581;

    // 0x1815b9422: mov dword ptr [rbp - 0x1d8], eax
    *(uint8_t*)0x7fff001fec5b = t596;
    *(uint8_t*)0x7fff001fec5a = t597;
    *(uint8_t*)0x7fff001fec59 = t598;
    *(uint32_t*)0x7fff001fec58 = v8936;

    // 0x1815b9428: add edx, r14d
    *(bytes<0>*)<sym> = t599;

    // 0x1815b942b: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t600;
    *(uint8_t*)0x7fff001fec66 = t601;
    *(uint8_t*)0x7fff001fec65 = t602;
    *(uint8_t*)0x7fff001fec64 = t603;
    *(uint8_t*)0x7fff001fec63 = t604;
    *(uint8_t*)0x7fff001fec62 = t605;
    *(uint8_t*)0x7fff001fec61 = t606;
    *(uint64_t*)0x7fff001fec60 = v8952;

    // 0x1815b9432: and r11d, 0x1205
    *(bytes<0>*)<sym> = t607;

    // 0x1815b943c: cmp r10w, r12w
    *(bytes<0>*)<sym> = t608;

    // 0x1815b9449: lea r12d, [rdx + rax]
    *(bytes<0>*)<sym> = t609;

    // 0x1815b9450: sub r12d, r13d
    *(bytes<0>*)<sym> = t610;

    // 0x1815b9453: sub r12d, r11d
    *(bytes<0>*)<sym> = t611;

    // 0x1815b9459: shl r12d, 0xe
    *(bytes<0>*)<sym> = t612;

    // 0x1815b945d: or r12d, r10d
    *(bytes<0>*)<sym> = t613;

    // 0x1815b946e: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9043;

    // 0x1815b9475: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t614;
    *(uint8_t*)0x7fff001fed56 = t615;
    *(uint8_t*)0x7fff001fed55 = t616;
    *(uint8_t*)0x7fff001fed54 = t617;
    *(uint8_t*)0x7fff001fed53 = t618;
    *(uint8_t*)0x7fff001fed52 = t619;
    *(uint8_t*)0x7fff001fed51 = t620;
    *(uint64_t*)0x7fff001fed50 = v8474;

    // 0x1815b947c: mov eax, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x1815b947e: shr eax, 0x1c
    *(bytes<0>*)<sym> = t621;

    // 0x1815b9484: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = t622;
    *(uint8_t*)0x7fff001feb96 = t623;
    *(uint8_t*)0x7fff001feb95 = t624;
    *(uint8_t*)0x7fff001feb94 = t625;
    *(uint8_t*)0x7fff001feb93 = t626;
    *(uint8_t*)0x7fff001feb92 = t627;
    *(uint8_t*)0x7fff001feb91 = t628;
    *(uint64_t*)0x7fff001feb90 = v9076;

    // 0x1815b948e: mov dword ptr [rbp - 0x230], edx
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x1815b9494: mov eax, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x1815b9496: shr eax, 0x1b
    *(bytes<0>*)<sym> = t629;

    // 0x1815b9499: mov dword ptr [rbp - 0x23c], eax
    *(uint8_t*)0x7fff001febf7 = t630;
    *(uint8_t*)0x7fff001febf6 = t631;
    *(uint8_t*)0x7fff001febf5 = t632;
    *(uint8_t*)0x7fff001febf4 = t633;
    *(uint32_t*)0x7fff001febf4 = v9113;

    // 0x1815b94ac: and ebx, eax
    *(bytes<0>*)<sym> = t634;

    // 0x1815b94ae: and edi, eax
    *(bytes<0>*)<sym> = t635;

    // 0x1815b94b9: cmp word ptr [rbp - 0x1e8], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b94cb: test r10d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b94e4: cmp ebx, eax
    *(bytes<0>*)<sym> = t636;

    // 0x1815b94e9: test dword ptr [rbp - 0x1d0], 0x3fff
    *(bytes<0>*)<sym> = t637;

    // 0x1815b94fc: cmp word ptr [rbp - 0x1d8], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b950c: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b951f: lea eax, [r9 + r9]
    *(bytes<0>*)<sym> = t638;

    // 0x1815b9525: cmp r8w, bx
    *(bytes<0>*)<sym> = t639;

    // 0x1815b953b: add r11d, r13d
    *(bytes<0>*)<sym> = t640;

    // 0x1815b953e: neg r11d
    *(bytes<0>*)<sym> = t641;

    // 0x1815b9541: test r11d, 0x3fff
    *(bytes<0>*)<sym> = t642;

    // 0x1815b955e: movzx eax, r9b
    *(bytes<0>*)<sym> = t643;
    *(bytes<0>*)<sym> = t644;

    // 0x1815b9562: shl eax, 0x1c
    *(bytes<0>*)<sym> = t645;

    // 0x1815b956a: and r12d, edx
    *(bytes<0>*)<sym> = t646;

    // 0x1815b956d: or r12d, eax
    *(bytes<0>*)<sym> = t647;

    // 0x1815b9577: mov dword ptr [rax + rcx], r12d
    *(uint8_t*)0x7fff001fece3 = t648;
    *(uint8_t*)0x7fff001fece2 = t649;
    *(uint8_t*)0x7fff001fece1 = t650;
    *(uint32_t*)0x7fff001fece0 = v9424;

    // 0x1815b95d5: cmp edx, 8
    *(bytes<0>*)<sym> = 0x6f4b;

    // 0x1815b95ee: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b962e: cmp rcx, qword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = v9639;

    // 0x1815b9683: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x7f;
    *(uint8_t*)0x7fff001fec54 = 0xff;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x1f;
    *(uint8_t*)0x7fff001fec51 = 0xec;
    *(uint64_t*)0x7fff001fec50 = v9747;

    // 0x1815b969a: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v9776;

    // 0x1815b96a5: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x6f;
    *(uint64_t*)0x7fff001fec60 = v9795;

    // 0x1815b96dd: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0xf6;
    *(uint8_t*)0x7fff001fec5e = 0xe5;
    *(uint8_t*)0x7fff001fec5d = 0xb8;
    *(uint8_t*)0x7fff001fec5c = 0x81;
    *(uint8_t*)0x7fff001fec5b = 0x4f;
    *(uint8_t*)0x7fff001fec5a = 0xf5;
    *(uint8_t*)0x7fff001fec59 = 0x9d;
    *(uint64_t*)0x7fff001fec58 = v9849;

    // 0x1815b96f7: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = t651;
    *(uint8_t*)0x7fff001feb86 = t652;
    *(uint8_t*)0x7fff001feb85 = t653;
    *(uint8_t*)0x7fff001feb84 = t654;
    *(uint8_t*)0x7fff001feb83 = t655;
    *(uint8_t*)0x7fff001feb82 = t656;
    *(uint8_t*)0x7fff001feb81 = t657;
    *(uint64_t*)0x7fff001feb80 = v9879;

    // 0x1815b9718: mov qword ptr [rbp - 0x2a8], rdx
    *(uint8_t*)0x7fff001feb8f = t658;
    *(uint8_t*)0x7fff001feb8e = t659;
    *(uint8_t*)0x7fff001feb8d = t660;
    *(uint8_t*)0x7fff001feb8c = t661;
    *(uint8_t*)0x7fff001feb8b = t662;
    *(uint8_t*)0x7fff001feb8a = t663;
    *(uint8_t*)0x7fff001feb89 = t664;
    *(uint64_t*)0x7fff001feb88 = v9922;

    // 0x1815b9732: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec4f = t665;
    *(uint8_t*)0x7fff001fec4e = t666;
    *(uint8_t*)0x7fff001fec4d = t667;
    *(uint8_t*)0x7fff001fec4c = t668;
    *(uint8_t*)0x7fff001fec4b = t669;
    *(uint8_t*)0x7fff001fec4a = t670;
    *(uint8_t*)0x7fff001fec49 = t671;
    *(uint64_t*)0x7fff001fec48 = v9977;

    // 0x1815b977d: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1815b9784: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v10070;

    // 0x1815b97d0: mov r9d, ecx
    *(bytes<0>*)<sym> = t672;

    // 0x1815b9816: and eax, ecx
    *(bytes<0>*)<sym> = t673;

    // 0x1815b9818: add eax, eax
    *(bytes<0>*)<sym> = t674;

    // 0x1815b981c: add ebx, ecx
    *(bytes<0>*)<sym> = t675;

    // 0x1815b9820: sub ebx, eax
    *(bytes<0>*)<sym> = t676;

    // 0x1815b9831: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v10394;

    // 0x1815b9854: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v10438;

    // 0x1815b9860: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v10465;

    // 0x1815b9874: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v10497;

    // 0x1815b987b: and esi, eax
    *(bytes<0>*)<sym> = t677;

    // 0x1815b987d: mov dword ptr [rbp - 0x70], esi
    *(uint8_t*)0x7fff001fedc3 = t678;
    *(uint8_t*)0x7fff001fedc2 = t679;
    *(uint8_t*)0x7fff001fedc1 = t680;
    *(uint32_t*)0x7fff001fedc0 = v10515;

    // 0x1815b988d: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10544;

    // 0x1815b9894: and edi, eax
    *(bytes<0>*)<sym> = t677;

    // 0x1815b9896: mov dword ptr [rbp - 0x128], edi
    *(uint8_t*)0x7fff001fed0b = t681;
    *(uint8_t*)0x7fff001fed0a = t682;
    *(uint8_t*)0x7fff001fed09 = t683;
    *(uint8_t*)0x7fff001fed08 = t684;
    *(uint32_t*)0x7fff001fed08 = v10562;

    // 0x1815b989c: and ecx, eax
    *(bytes<0>*)<sym> = t685;

    // 0x1815b989e: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = t686;
    *(uint8_t*)0x7fff001fedee = t687;
    *(uint8_t*)0x7fff001feded = t688;
    *(uint8_t*)0x7fff001fedec = t689;
    *(uint32_t*)0x7fff001fedec = v10577;

    // 0x1815b98a1: and ebx, eax
    *(bytes<0>*)<sym> = t690;

    // 0x1815b98a3: mov dword ptr [rbp - 0x218], ebx
    *(uint8_t*)0x7fff001fec1b = t691;
    *(uint8_t*)0x7fff001fec1a = t692;
    *(uint8_t*)0x7fff001fec19 = t693;
    *(uint8_t*)0x7fff001fec18 = t694;
    *(uint32_t*)0x7fff001fec18 = v10592;

    // 0x1815b98c6: cmp word ptr [rbp - 0x12c], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b98d7: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10656;

    // 0x1815b9902: cmp di, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b990a: mov dword ptr [rbp - 0x30], esi
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1815b9916: cmp di, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9925: cmp word ptr [rbp - 0x180], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9931: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v10786;

    // 0x1815b993b: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9942: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v10816;

    // 0x1815b998c: mov dword ptr [rbp - 0x220], r8d
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x1815b9995: mov dword ptr [rbp - 0x22c], ebx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint32_t*)0x7fff001fec04 = 0x0;

    // 0x1815b999e: mov dword ptr [rbp - 0x224], eax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint32_t*)0x7fff001fec0c = 0x0;

    // 0x1815b99b4: cmp si, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b99bb: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v10971;

    // 0x1815b99c4: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b99e1: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v10882;

    // 0x1815b99f1: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10903;

    // 0x1815b99fb: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v11074;

    // 0x1815b9a16: mov dword ptr [rbp - 0x21c], eax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x1815b9a21: mov dword ptr [rbp - 0x12c], eax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x1815b9a2c: mov dword ptr [rbp - 0x228], eax
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x0;
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x1815b9a3a: cmp word ptr [rbp - 0xc8], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9a49: cmp word ptr [rbp - 0x108], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9a54: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v11194;

    // 0x1815b9a87: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v11001;

    // 0x1815b9aa2: mov dword ptr [rbp - 0x11c], edx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x1815b9aaa: mov dword ptr [rbp - 0x1c0], edi
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x1815b9ab2: mov dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1815b9ac1: cmp dx, word ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t695;

    // 0x1815b9ac8: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = t696;
    *(uint32_t*)0x7fff001fed68 = t697;

    // 0x1815b9ad0: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9ad6: mov dword ptr [rbp - 0x190], eax
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1815b9b0b: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v11036;

    // 0x1815b9b37: mov qword ptr [rbp - 0x298], r13
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v11286;

    // 0x1815b9b6a: mov dword ptr [rbp - 0x214], eax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x1815b9b73: mov dword ptr [rbp - 0x120], r8d
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint8_t*)0x7fff001fed10 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1815b9b86: mov dword ptr [rbp - 0x188], eax
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x1815b9bc8: add r10d, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t698;

    // 0x1815b9be3: and esi, r8d
    *(bytes<0>*)<sym> = t699;

    // 0x1815b9be6: mov dword ptr [rbp - 0xcc], esi
    *(uint8_t*)0x7fff001fed67 = t700;
    *(uint8_t*)0x7fff001fed66 = t701;
    *(uint8_t*)0x7fff001fed65 = t702;
    *(uint8_t*)0x7fff001fed64 = t703;
    *(uint32_t*)0x7fff001fed64 = v11766;

    // 0x1815b9bf4: cmp dword ptr [rbp - 0x44], r8d
    *(bytes<0>*)<sym> = t704;

    // 0x1815b9bfc: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11798;

    // 0x1815b9c0c: cmp dx, word ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9c14: mov dword ptr [rbp - 0x128], r8d
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x1815b9c6d: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1815b9c73: mov dword ptr [rbp - 0x50], r9d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1815b9c7b: mov dword ptr [rbp - 0x158], ecx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x1815b9c84: mov dword ptr [rbp - 0x130], eax
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x1815b9c90: and eax, edi
    *(bytes<0>*)<sym> = t699;

    // 0x1815b9c92: mov dword ptr [rbp - 0x124], eax
    *(uint8_t*)0x7fff001fed0f = t705;
    *(uint8_t*)0x7fff001fed0e = t706;
    *(uint8_t*)0x7fff001fed0d = t707;
    *(uint8_t*)0x7fff001fed0c = t708;
    *(uint32_t*)0x7fff001fed0c = v12051;

    // 0x1815b9ca6: cmp dx, word ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t709;

    // 0x1815b9cae: mov dword ptr [rbp - 0xd8], r13d
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = t710;

    // 0x1815b9cbc: lea esi, [r10 + rax]
    *(bytes<0>*)<sym> = t711;

    // 0x1815b9cc0: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t712;
    *(uint8_t*)0x7fff001fec6e = t713;
    *(uint8_t*)0x7fff001fec6d = t714;
    *(uint8_t*)0x7fff001fec6c = t715;
    *(uint8_t*)0x7fff001fec6b = t716;
    *(uint8_t*)0x7fff001fec6a = t717;
    *(uint8_t*)0x7fff001fec69 = t718;
    *(uint64_t*)0x7fff001fec68 = v12097;

    // 0x1815b9cc7: add r10d, r10d
    *(bytes<0>*)<sym> = t719;

    // 0x1815b9cca: and r10d, 0x3a2c
    *(bytes<0>*)<sym> = t720;

    // 0x1815b9cd6: add eax, esi
    *(bytes<0>*)<sym> = t721;

    // 0x1815b9cda: and esi, ecx
    *(bytes<0>*)<sym> = t722;

    // 0x1815b9cdc: mov dword ptr [rbp - 0x138], esi
    *(uint8_t*)0x7fff001fecfb = t723;
    *(uint8_t*)0x7fff001fecfa = t724;
    *(uint8_t*)0x7fff001fecf9 = t725;
    *(uint32_t*)0x7fff001fecf8 = v12140;

    // 0x1815b9ce2: sub eax, r13d
    *(bytes<0>*)<sym> = t726;

    // 0x1815b9ce5: sub eax, r10d
    *(bytes<0>*)<sym> = t727;

    // 0x1815b9ce8: and ecx, eax
    *(bytes<0>*)<sym> = t728;

    // 0x1815b9cea: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = t729;
    *(uint8_t*)0x7fff001fedee = t730;
    *(uint8_t*)0x7fff001feded = t731;
    *(uint8_t*)0x7fff001fedec = t732;
    *(uint32_t*)0x7fff001fedec = v12173;

    // 0x1815b9ced: shl eax, 0xe
    *(bytes<0>*)<sym> = t733;

    // 0x1815b9cf0: or eax, edx
    *(bytes<0>*)<sym> = t734;

    // 0x1815b9cf2: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = t735;
    *(uint8_t*)0x7fff001fedb2 = t736;
    *(uint8_t*)0x7fff001fedb1 = t737;
    *(uint32_t*)0x7fff001fedb0 = v12196;

    // 0x1815b9d15: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v12235;

    // 0x1815b9d22: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v12256;

    // 0x1815b9d2f: cmp word ptr [rbp - 0x234], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9d47: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9d57: mov dword ptr [rbp - 0x18], r15d
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1815b9d67: test edx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9d7e: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9d8c: cmp cx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9d92: test dword ptr [rbp - 0x22c], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9dba: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v12419;

    // 0x1815b9dc5: cmp word ptr [rbp - 0x248], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9ddb: test eax, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9e13: mov dword ptr [rbp - 0x98], r11d
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1815b9e21: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v12563;

    // 0x1815b9e2b: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9e31: test dword ptr [rbp - 0x12c], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9e59: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9e74: cmp ax, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9e81: cmp ax, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9e89: test dword ptr [rbp - 0x1c0], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9ede: mov dword ptr [rbp - 0xf0], edi
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1815b9f03: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v12837;

    // 0x1815b9f15: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12864;

    // 0x1815b9f1f: cmp word ptr [rbp - 0x174], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9f30: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9f3f: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1815b9f42: cmp word ptr [rbp - 0x188], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9f4d: test dword ptr [rbp - 0x120], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9f8d: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v12820;

    // 0x1815b9fab: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v13086;

    // 0x1815b9fbc: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v13113;

    // 0x1815b9fca: mov edx, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t697;

    // 0x1815b9fd0: add ecx, edx
    *(bytes<0>*)<sym> = t738;

    // 0x1815b9fd2: test ecx, 0x3fff
    *(bytes<0>*)<sym> = t739;

    // 0x1815b9fe3: cmp ax, word ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = t740;

    // 0x1815b9ff2: cmp ax, word ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815b9ffd: test dword ptr [rbp - 0x50], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ba082: cmp word ptr [rbp - 0x124], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ba08d: test dword ptr [rbp - 0x130], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ba10e: test dword ptr [rbp - 0x1c8], 0x3fff
    *(bytes<0>*)<sym> = t741;

    // 0x1815ba132: cmp r12d, esi
    *(bytes<0>*)<sym> = t742;

    // 0x1815ba1a8: mov ecx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t710;

    // 0x1815ba1ae: or r10d, ecx
    *(bytes<0>*)<sym> = t743;

    // 0x1815ba1b1: neg r10d
    *(bytes<0>*)<sym> = t744;

    // 0x1815ba1b4: test r10d, 0x3fff
    *(bytes<0>*)<sym> = t745;

    // 0x1815ba1c0: cmp word ptr [rbp - 0x44], r12w
    *(bytes<0>*)<sym> = t746;

    // 0x1815ba1cd: lea ecx, [rdx + rdx]
    *(bytes<0>*)<sym> = t747;

    // 0x1815ba1e2: and ecx, eax
    *(bytes<0>*)<sym> = t748;

    // 0x1815ba1e7: movzx eax, dl
    *(bytes<0>*)<sym> = t749;
    *(bytes<0>*)<sym> = t750;

    // 0x1815ba1ea: shl eax, 0x1c
    *(bytes<0>*)<sym> = t751;

    // 0x1815ba1ed: or ecx, eax
    *(bytes<0>*)<sym> = t752;

    // 0x1815ba1ef: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = t753;
    *(uint8_t*)0x7fff001fedb2 = t754;
    *(uint8_t*)0x7fff001fedb1 = t755;
    *(uint32_t*)0x7fff001fedb0 = v13933;

    // 0x1815ba241: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t756;
    *(uint8_t*)0x7fff001fedd6 = t757;
    *(uint8_t*)0x7fff001fedd5 = t758;
    *(uint8_t*)0x7fff001fedd4 = t759;
    *(uint8_t*)0x7fff001fedd3 = t760;
    *(uint8_t*)0x7fff001fedd2 = t761;
    *(uint8_t*)0x7fff001fedd1 = t762;
    *(uint64_t*)0x7fff001fedd0 = v14019;

    // 0x1815ba27f: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t763;
    *(uint8_t*)0x7fff001fee16 = t764;
    *(uint8_t*)0x7fff001fee15 = t765;
    *(uint8_t*)0x7fff001fee14 = t766;
    *(uint8_t*)0x7fff001fee13 = t767;
    *(uint8_t*)0x7fff001fee12 = t768;
    *(uint8_t*)0x7fff001fee11 = t769;
    *(uint64_t*)0x7fff001fee10 = v14089;

    // 0x1815ba392: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x24;

    // 0x1815ba3c1: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v14445;

    // 0x1815ba3e3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v14477;

    // 0x1815ba552: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v14898;

    // 0x1815ba56b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v14926;

    // 0x1815ba59e: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t770;
    *(uint8_t*)0x7fff001fedde = t771;
    *(uint8_t*)0x7fff001feddd = t772;
    *(uint8_t*)0x7fff001feddc = t773;
    *(uint8_t*)0x7fff001feddb = t774;
    *(uint8_t*)0x7fff001fedda = t775;
    *(uint8_t*)0x7fff001fedd9 = t776;
    *(uint64_t*)0x7fff001fedd8 = v14997;

    // 0x1815ba68a: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v15271;

    // 0x1815ba6d4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc035df979950b07;

    // 0x1815ba6ea: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v15378;

    // 0x1815ba71a: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x9e;
    *(uint8_t*)0x7fff001fed46 = 0x90;
    *(uint8_t*)0x7fff001fed45 = 0xb8;
    *(uint8_t*)0x7fff001fed44 = 0x32;
    *(uint8_t*)0x7fff001fed43 = 0xe5;
    *(uint8_t*)0x7fff001fed42 = 0x1;
    *(uint8_t*)0x7fff001fed41 = 0x5e;
    *(uint64_t*)0x7fff001fed40 = v15447;

    // 0x1815ba758: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t777;
    *(uint8_t*)0x7fff001fed4e = t778;
    *(uint8_t*)0x7fff001fed4d = t779;
    *(uint8_t*)0x7fff001fed4c = t780;
    *(uint8_t*)0x7fff001fed4b = t781;
    *(uint8_t*)0x7fff001fed4a = t782;
    *(uint8_t*)0x7fff001fed49 = t783;
    *(uint64_t*)0x7fff001fed48 = v15537;

    // 0x1815ba7e0: cmp rsi, r9
    *(bytes<0>*)<sym> = 0xffffffff9fa33c69;

    // 0x1815ba7ef: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ba7f5: cmp r14, rcx
    *(bytes<0>*)<sym> = v15600;

    // 0x1815ba7fc: cmp r14, rsi
    *(bytes<0>*)<sym> = v15600;

    // 0x1815ba84e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v15820;

    // 0x1815ba875: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v15879;

    // 0x1815ba8b1: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t784;
    *(uint8_t*)0x7fff001fed26 = t785;
    *(uint8_t*)0x7fff001fed25 = t786;
    *(uint8_t*)0x7fff001fed24 = t787;
    *(uint8_t*)0x7fff001fed23 = t788;
    *(uint8_t*)0x7fff001fed22 = t789;
    *(uint8_t*)0x7fff001fed21 = t790;
    *(uint64_t*)0x7fff001fed20 = v15988;

    // 0x1815ba8e7: and esi, ecx
    *(bytes<0>*)<sym> = t791;

    // 0x1815ba8fa: cmp rdx, rdi
    *(bytes<0>*)<sym> = t792;

    // 0x1815ba8fd: adc r10d, r8d
    *(bytes<0>*)<sym> = t793;

    // 0x1815ba903: cmp rdx, rax
    *(bytes<0>*)<sym> = t794;

    // 0x1815ba906: sbb r10d, esi
    *(bytes<0>*)<sym> = t795;

    // 0x1815ba91e: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fece7 = 0xf6;
    *(uint8_t*)0x7fff001fece6 = 0xe5;
    *(uint8_t*)0x7fff001fece5 = 0xb8;
    *(uint8_t*)0x7fff001fece4 = 0x81;
    *(uint64_t*)0x7fff001fece0 = v16141;

    // 0x1815ba929: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t796;
    *(uint8_t*)0x7fff001fed86 = t797;
    *(uint8_t*)0x7fff001fed85 = t798;
    *(uint8_t*)0x7fff001fed84 = t799;
    *(uint8_t*)0x7fff001fed83 = t800;
    *(uint8_t*)0x7fff001fed82 = t801;
    *(uint8_t*)0x7fff001fed81 = t802;
    *(uint64_t*)0x7fff001fed80 = v16161;

    // 0x1815ba93a: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v16187;

    // 0x1815ba945: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v16209;

    // 0x1815ba956: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t803;
    *(uint8_t*)0x7fff001fecce = t804;
    *(uint8_t*)0x7fff001feccd = t805;
    *(uint8_t*)0x7fff001feccc = t806;
    *(uint8_t*)0x7fff001feccb = t807;
    *(uint8_t*)0x7fff001fecca = t808;
    *(uint8_t*)0x7fff001fecc9 = t809;
    *(uint64_t*)0x7fff001fecc8 = v16229;

    // 0x1815ba992: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ba9a0: cmp dword ptr [rbp - 0x178], edi
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x1815ba9d6: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ba9e6: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ba9f7: test edx, 0x7800001
    *(bytes<0>*)<sym> = 0x7800001;

    // 0x1815baa06: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x1815baa5c: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t810;
    *(uint8_t*)0x7fff001fee06 = t811;
    *(uint8_t*)0x7fff001fee05 = t812;
    *(uint8_t*)0x7fff001fee04 = t813;
    *(uint8_t*)0x7fff001fee03 = t814;
    *(uint8_t*)0x7fff001fee02 = t815;
    *(uint8_t*)0x7fff001fee01 = t816;
    *(uint64_t*)0x7fff001fee00 = v16607;

    // 0x1815bab24: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v16849;

    // 0x1815bab35: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = t817;
    *(uint8_t*)0x7fff001fec26 = t818;
    *(uint8_t*)0x7fff001fec25 = t819;
    *(uint8_t*)0x7fff001fec24 = t820;
    *(uint8_t*)0x7fff001fec23 = t821;
    *(uint8_t*)0x7fff001fec22 = t822;
    *(uint8_t*)0x7fff001fec21 = t823;
    *(uint64_t*)0x7fff001fec20 = v16881;

    // 0x1815bab5f: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v16915;

    // 0x1815bab97: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v16966;

    // 0x1815babb6: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v17014;

    // 0x1815babf8: mov r9d, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t562;

    // 0x1815bac1c: and eax, 0xc240a404
    *(bytes<0>*)<sym> = t824;

    // 0x1815bac4b: cmp rdx, 0x30902901
    *(bytes<0>*)<sym> = t825;

    // 0x1815bac5a: cmp rcx, rsi
    *(bytes<0>*)<sym> = t826;

    // 0x1815bac60: cmp r9, r13
    *(bytes<0>*)<sym> = v17078;

    // 0x1815bac63: adc eax, 0
    *(bytes<0>*)<sym> = t827;

    // 0x1815bac7b: mov dword ptr [rsi + r13], r12d
    *(uint8_t*)0x7fff001fece3 = t753;
    *(uint8_t*)0x7fff001fece2 = t754;
    *(uint8_t*)0x7fff001fece1 = t755;
    *(uint32_t*)0x7fff001fece0 = v13933;

    // 0x1815bac7f: cmp r9, r8
    *(bytes<0>*)<sym> = t828;

    // 0x1815bac82: sbb eax, edx
    *(bytes<0>*)<sym> = t829;

    // 0x1815bad75: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v17577;

    // 0x1815badde: cmp r12, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815badea: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bae06: mov dword ptr [r9 + r12], r13d
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x24;

    // 0x1815bae0a: cmp r14, r10
    *(bytes<0>*)<sym> = v17620;

    // 0x1815bae10: cmp r14, rdi
    *(bytes<0>*)<sym> = v17620;

    // 0x1815bae21: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t830;
    *(uint8_t*)0x7fff001fee46 = t831;
    *(uint8_t*)0x7fff001fee45 = t832;
    *(uint8_t*)0x7fff001fee44 = t833;
    *(uint8_t*)0x7fff001fee43 = t834;
    *(uint8_t*)0x7fff001fee42 = t835;
    *(uint8_t*)0x7fff001fee41 = t836;
    *(uint64_t*)0x7fff001fee40 = v17770;

    // 0x1815bae2c: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t837;
    *(uint8_t*)0x7fff001fee7e = t838;
    *(uint8_t*)0x7fff001fee7d = t839;
    *(uint8_t*)0x7fff001fee7c = t840;
    *(uint8_t*)0x7fff001fee7b = t841;
    *(uint8_t*)0x7fff001fee7a = t842;
    *(uint8_t*)0x7fff001fee79 = t843;
    *(uint64_t*)0x7fff001fee78 = v17783;

    // 0x1815bae35: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t844;
    *(uint8_t*)0x7fff001feebe = t845;
    *(uint8_t*)0x7fff001feebd = t846;
    *(uint8_t*)0x7fff001feebc = t847;
    *(uint8_t*)0x7fff001feebb = t848;
    *(uint8_t*)0x7fff001feeba = t849;
    *(uint8_t*)0x7fff001feeb9 = t850;
    *(uint64_t*)0x7fff001feeb8 = v17796;

    // 0x1815bae3a: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t851;
    *(uint8_t*)0x7fff001feec6 = t852;
    *(uint8_t*)0x7fff001feec5 = t853;
    *(uint8_t*)0x7fff001feec4 = t854;
    *(uint8_t*)0x7fff001feec3 = t855;
    *(uint8_t*)0x7fff001feec2 = t856;
    *(uint8_t*)0x7fff001feec1 = t857;
    *(uint64_t*)0x7fff001feec0 = v16814;

    // 0x1815bae49: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v17820;

    // 0x1815bae51: mov qword ptr [r12 + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = t858;
    *(uint8_t*)0x7fff001feefe = t859;
    *(uint8_t*)0x7fff001feefd = t860;
    *(uint8_t*)0x7fff001feefc = t861;
    *(uint8_t*)0x7fff001feefb = t862;
    *(uint8_t*)0x7fff001feefa = t863;
    *(uint8_t*)0x7fff001feef9 = t864;
    *(uint64_t*)0x7fff001feef8 = v17045;

    // 0x1815bae59: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t865;
    *(uint8_t*)0x7fff001fef0e = t866;
    *(uint8_t*)0x7fff001fef0d = t867;
    *(uint8_t*)0x7fff001fef0c = t868;
    *(uint8_t*)0x7fff001fef0b = t869;
    *(uint8_t*)0x7fff001fef0a = t870;
    *(uint8_t*)0x7fff001fef09 = t871;
    *(uint64_t*)0x7fff001fef08 = v17466;

    // 0x1815bae61: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t872;
    *(uint8_t*)0x7fff001fef36 = t873;
    *(uint8_t*)0x7fff001fef35 = t874;
    *(uint8_t*)0x7fff001fef34 = t875;
    *(uint8_t*)0x7fff001fef33 = t876;
    *(uint8_t*)0x7fff001fef32 = t877;
    *(uint8_t*)0x7fff001fef31 = t878;
    *(uint64_t*)0x7fff001fef30 = v17490;

    // 0x1815bae70: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v17866;

    // 0x1815baeab: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v17940;

    // 0x1815baf20: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t879;
    *(uint8_t*)0x7fff001fefde = t880;
    *(uint8_t*)0x7fff001fefdd = t881;
    *(uint8_t*)0x7fff001fefdc = t882;
    *(uint8_t*)0x7fff001fefdb = t883;
    *(uint8_t*)0x7fff001fefda = t884;
    *(uint8_t*)0x7fff001fefd9 = t885;
    *(uint64_t*)0x7fff001fefd8 = v18061;

    // 0x1803bf6d6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xf6;
    *(uint64_t*)0x7fff001fee38 = 0x1803bf6db;

    // 0x1803bf6e3: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xf6;
    *(uint64_t*)0x7fff001feff8 = 0x1803bf6e8;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t886;
    *(uint8_t*)0x7fff001feff6 = t887;
    *(uint8_t*)0x7fff001feff5 = t888;
    *(uint8_t*)0x7fff001feff4 = t889;
    *(uint8_t*)0x7fff001feff3 = t890;
    *(uint8_t*)0x7fff001feff2 = t891;
    *(uint8_t*)0x7fff001feff1 = t892;
    *(uint64_t*)0x7fff001feff0 = v18286;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t893;
    *(uint8_t*)0x7fff001fefee = t894;
    *(uint8_t*)0x7fff001fefed = t895;
    *(uint8_t*)0x7fff001fefec = t896;
    *(uint8_t*)0x7fff001fefeb = t897;
    *(uint8_t*)0x7fff001fefea = t898;
    *(uint8_t*)0x7fff001fefe9 = t899;
    *(uint64_t*)0x7fff001fefe8 = v18290;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t900;
    *(uint8_t*)0x7fff001fefe6 = t901;
    *(uint8_t*)0x7fff001fefe5 = t902;
    *(uint8_t*)0x7fff001fefe4 = t903;
    *(uint8_t*)0x7fff001fefe3 = t904;
    *(uint8_t*)0x7fff001fefe2 = t905;
    *(uint8_t*)0x7fff001fefe1 = t906;
    *(uint64_t*)0x7fff001fefe0 = v18306;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t907;
    *(uint8_t*)0x7fff001fefde = t908;
    *(uint8_t*)0x7fff001fefdd = t909;
    *(uint8_t*)0x7fff001fefdc = t910;
    *(uint8_t*)0x7fff001fefdb = t911;
    *(uint8_t*)0x7fff001fefda = t912;
    *(uint8_t*)0x7fff001fefd9 = t913;
    *(uint64_t*)0x7fff001fefd8 = v18264;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t914;
    *(uint8_t*)0x7fff001fefd6 = t915;
    *(uint8_t*)0x7fff001fefd5 = t916;
    *(uint8_t*)0x7fff001fefd4 = t917;
    *(uint8_t*)0x7fff001fefd3 = t918;
    *(uint8_t*)0x7fff001fefd2 = t919;
    *(uint8_t*)0x7fff001fefd1 = t920;
    *(uint64_t*)0x7fff001fefd0 = v18298;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x53a4eff2cd5b0e26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0x53a4eff2cd5b0e28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0x53a4eff2cd5b0e2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x53a4eff2cd5b0e2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x53a4eff2cd5b0e2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x53a4eff2cd5b0e30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x53a4eff2cd5b0e32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x53a4eff2cd5b0e34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x53a4eff2cd5b0e36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x53a4eff2cd5b0e38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x53a4eff2cd5b0e3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x53a4eff2cd5b0e3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x53a4eff2cd5b0e3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x53a4eff2cd5b0e40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x53a4eff2cd5b0e42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x53a4eff2cd5b0e44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x53a4eff2cd5b0e46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x53a4eff2cd5b0e48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x53a4eff2cd5b0e4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x53a4eff2cd5b0e4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0x53a4eff2cd5b0e4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0x53a4eff2cd5b0e50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x53a4eff2cd5b0e52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x53a4eff2cd5b0e54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x53a4eff2cd5b0e56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x53a4eff2cd5b0e58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0x53a4eff2cd5b0e5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0x53a4eff2cd5b0e5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0x53a4eff2cd5b0e5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x53a4eff2cd5b0e60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x53a4eff2cd5b0e62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x53a4eff2cd5b0e64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x53a4eff2cd5b0e66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x53a4eff2cd5b0e68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x53a4eff2cd5b0e6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x53a4eff2cd5b0e6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x53a4eff2cd5b0e6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x53a4eff2cd5b0e70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x53a4eff2cd5b0e72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x53a4eff2cd5b0e74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x53a4eff2cd5b0e76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;
```
