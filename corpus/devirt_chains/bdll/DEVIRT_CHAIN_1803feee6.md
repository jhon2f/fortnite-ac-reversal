# Devirtualized pseudocode — chain bdll_1803feee6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803feee6` |
| seed | `0x2e8fdb09d5f5e1b1` |
| insns_emulated | `4000` |
| expected_insns | `2291` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa375d6adeb357b4f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2167 |
| raw mem_writes | 5084 |
| stmts after lifting | 4109 |
| constant-only writes before fold | 2366 |
| constant-only writes after fold  | 2366 |
| byte-stores coalesced | 196 |
| stmts killed by DCE | 1644 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.20 |

## Final register state (meta.final_regs)

```
   rax = 0xf827bf9e19b2a65f
   rcx = 0xd522506e6f8408f4
   rdx = 0xf955f4bd50f64b99
   r12 = 0x360eafe3aeb92b01
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0xa375d6adeb357b51
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2824)
    t2 = (v2893 ^ v2891)
    t3 = (v2895 * v2891)
    t4 = (v2906 >> 0x3c)
    t5 = (v2915 >> 0x20)
    t6 = (v2917 >> (zext<64>(extract<7:0>(v2908)) & 0x3f))
    t7 = (v2924 ^ v2902)
    t8 = (v2931 * v2891)
    t9 = (v2944 ^ v2942)
   t10 = (v2946 * v2942)
   t11 = (v2957 >> 0x3c)
   t12 = (v2966 >> 0x20)
   t13 = (v2968 >> (zext<64>(extract<7:0>(v2959)) & 0x3f))
   t14 = (v2975 ^ v2953)
   t15 = (v2984 * v2942)
   t16 = (v3013 ^ v2938)
   t17 = (v3024 ^ v3017)
   t18 = concat(0x0, ((v3038 == 1) ? 0x1 : 0x0))
   t19 = (v3055 ^ v3053)
   t20 = (v3057 * v3053)
   t21 = (v3068 >> 0x3c)
   t22 = (v3077 >> 0x20)
   t23 = (v3079 >> (zext<64>(extract<7:0>(v3070)) & 0x3f))
   t24 = (v3086 ^ v3064)
   t25 = (v3093 * v3053)
   t26 = (v3100 ^ v2938)
   t27 = (v3111 ^ v3104)
   t28 = (v2805 ^ v3120)
   t29 = (v3122 * v3120)
   t30 = (v3133 >> 0x3c)
   t31 = (v3142 >> 0x20)
   t32 = (v3144 >> (zext<64>(extract<7:0>(v3135)) & 0x3f))
   t33 = (v3151 ^ v3129)
   t34 = (v3158 * v3120)
   t35 = (v3165 ^ v2938)
   t36 = (v3176 ^ v3169)
   t37 = (v3178 | v3113)
   t38 = (v3033 | v3185)
   t39 = concat(0x0, ((v3215 == 0) ? 0x1 : 0x0))
   t40 = zext<?>(v3219)
   t41 = (v3231 * v3220)
   t42 = (v3233 + v2234)
   t43 = (v3549 ^ v3547)
   t44 = (v3551 * v3547)
   t45 = (v3562 >> 0x3c)
   t46 = (v3571 >> 0x20)
   t47 = (v3573 >> (zext<64>(extract<7:0>(v3564)) & 0x3f))
   t48 = (v3580 ^ v3558)
   t49 = (v3602 * v3547)
   t50 = (v3615 ^ v3613)
   t51 = (v3617 * v3613)
   t52 = (v3628 >> 0x3c)
   t53 = (v3637 >> 0x20)
   t54 = (v3639 >> (zext<64>(extract<7:0>(v3630)) & 0x3f))
   t55 = (v3646 ^ v3624)
   t56 = (v3653 * v3613)
   t57 = (v3660 ^ v3609)
   t58 = (v3673 ^ v3671)
   t59 = (v3675 * v3671)
   t60 = (v3686 >> 0x3c)
   t61 = (v3695 >> 0x20)
   t62 = (v3697 >> (zext<64>(extract<7:0>(v3688)) & 0x3f))
   t63 = (v3711 ^ v3664)
   t64 = (v3704 ^ v3682)
   t65 = (v3720 * v3671)
   t66 = (v3727 ^ v3609)
   t67 = (v3738 ^ v3731)
   t68 = (v3749 * v3220)
   t69 = (v3229 * v3220)
   t70 = (v3802 + v3785)
   t71 = (v3740 | v3713)
   t72 = concat(0x0, ((v3834 == 1) ? 0x1 : 0x0))
   t73 = concat(0x0, (((v3834 == 1) ? 0x1 : 0x0) & 0x1))
   t74 = (v3847 ^ v3845)
   t75 = (v3849 * v3845)
   t76 = (v3860 >> 0x3c)
   t77 = (v3869 >> 0x20)
   t78 = (v3871 >> (zext<64>(extract<7:0>(v3862)) & 0x3f))
   t79 = (v3878 ^ v3856)
   t80 = (v3885 * v3845)
   t81 = (v3892 ^ v3609)
   t82 = concat(0x0, ((v3911 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v3918)
   t84 = zext<?>(v3921)
   t85 = (v3299 ^ v3942)
   t86 = (v3944 * v3942)
   t87 = (v3955 >> 0x3c)
   t88 = (v3964 >> 0x20)
   t89 = (v3966 >> (zext<64>(extract<7:0>(v3957)) & 0x3f))
   t90 = (v3973 ^ v3951)
   t91 = (v3980 * v3942)
   t92 = (v3987 ^ v3609)
   t93 = (v3998 + v3991)
   t94 = (v3785 - v3816)
   t95 = (v4000 + v4195)
   t96 = (v4203 * v3929)
   t97 = concat(extract<63:8>(v3929), 0x1)
   t98 = (v4195 - v4211)
   t99 = (v4258 + v4250)
  t100 = (v4250 + v4453)
  t101 = (v4471 - v4281)
  t102 = (v4523 + v4473)
  t103 = (v4550 - v4537)
  t104 = (v4552 + v4560)
  t105 = (v4894 + v4250)
  t106 = (v4901 - v4281)
  t107 = (v4917 - v4739)
  t108 = (v4933 + v4925)
  t109 = (v3768 + v3260)
  t110 = (v4943 + v3812)
  t111 = (v4951 + v4211)
  t112 = (v4959 + v4537)
  t113 = (v4967 + v4739)
  t114 = (v4983 + v4975)
  t115 = (v5016 - v2807)
  t116 = concat(0x0, ((v5052 == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v5058)
  t118 = (v5059 | v5032)
  t119 = (v5073 * v5075)
  t120 = (v5077 + v5095)
  t121 = (v5105 | v5112)
  t122 = (v5077 - v5099)
  t123 = (v5121 + v5129)
  t124 = (v5131 * v5112)
  t125 = (v5121 - v5133)
  t126 = (v5156 + v5148)
  t127 = (v5148 - v5166)
  t128 = (v5178 + v5170)
  t129 = (v5095 + v5194)
  t130 = (v5194 - v5212)
  t131 = (v5216 + v5129)
  t132 = (v5066 | v5247)
  t133 = (v5261 | v5254)
  t134 = (v5275 * v5268)
  t135 = (v5277 + v2807)
  t136 = (v5326 - v5319)
  t137 = (v5336 + v5328)
  t138 = (v5338 * v5268)
  t139 = (v5348 + v5356)
  t140 = (v5099 + v3237)
  t141 = (v5653 + v5133)
  t142 = (v5661 + v5166)
  t143 = (v5677 + v5212)
  t144 = (v5701 + v5693)
  t145 = (v5703 + v4997)
  t146 = zext<?>(v6027)
  t147 = (v5903 - v6100)
  t148 = (v6093 + v6102)
  t149 = (v6118 + v6110)
  t150 = (v7150 + v6102)
  t151 = (v7165 + v7157)
  t152 = (v11213 + v11211)
  t153 = (v11268 - v11266)
  t154 = concat(extract<63:8>(v11240), 0x1)
  t155 = (v11441 + v11266)
  t156 = (v11653 - v11605)
  t157 = (v11674 + v11628)
  t158 = (v11674 + v11886)
  t159 = (v12532 - v12534)
  t160 = (v12550 - v12548)
  t161 = (v12215 - v12548)
  t162 = (v12598 + v8639)
  t163 = (v12642 + v12634)
  t164 = zext<?>(v12738)
  t165 = zext<?>(v12746)
  t166 = zext<?>(v12755)
  t167 = zext<?>(v12769)
  t168 = (v12800 >> 0x17)
  t169 = zext<?>(v12809)
  t170 = zext<?>(v12817)
  t171 = zext<?>(v12822)
  t172 = zext<?>(v12830)
  t173 = zext<?>(v12838)
  t174 = (v12846 >> 0x18)
  t175 = zext<?>(v12864)
  t176 = zext<?>(v12867)
  t177 = concat(0x0, (((~(v12884) & ~(v12888)) == 1) ? 0x1 : 0x0))
  t178 = concat(0x0, (((~(v12901) & ~(v12905)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v12909)
  t180 = zext<?>(v12922)
  t181 = zext<?>(v12930)
  t182 = zext<?>(v12939)
  t183 = zext<?>(v12948)
  t184 = (v12940 << 0x18)
  t185 = (v12839 | v12963)
  t186 = (v12979 >> 0x2f)
  t187 = (v12977 >> 0x30)
  t188 = concat(0x0, (((~(v13029) & ~(v13033)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v13054)
  t190 = concat(0x0, ((v13075 == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v13079)
  t192 = zext<?>(v13087)
  t193 = concat(0x0, (((~(v13104) & ~(v13108)) == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v13112)
  t195 = zext<?>(v13121)
  t196 = concat(0x0, ((v13142 == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v13146)
  t198 = zext<?>(v13154)
  t199 = zext<?>(v13170)
  t200 = zext<?>(v13179)
  t201 = zext<?>(v13188)
  t202 = (v12970 & v13197)
  t203 = (v13189 << 0x30)
  t204 = (v13199 - v5975)
  t205 = (v13213 + v13206)
  t206 = (v13268 >> 0x1c)
  t207 = zext<?>(v13277)
  t208 = zext<?>(v13298)
  t209 = zext<?>(v13308)
  t210 = (v13338 >> 0x1d)
  t211 = zext<?>(v13349)
  t212 = concat(0x0, (((~(v13367) & ~(v13371)) == 1) ? 0x1 : 0x0))
  t213 = concat(0x0, (((~(v13386) & ~(v13390)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v13394)
  t215 = zext<?>(v13405)
  t216 = zext<?>(v13413)
  t217 = zext<?>(v13422)
  t218 = zext<?>(v13431)
  t219 = (v13423 << 0x1d)
  t220 = (v13309 | v13439)
  t221 = (v13340 >> 0x39)
  t222 = (v13462 >> 0x3a)
  t223 = concat(extract<63:8>(v13464), (((~(v13494) & ~(v13498)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v13502)
  t225 = concat(extract<63:8>(v13503), ((v13516 == 1) ? 0x1 : 0x0))
  t226 = concat(0x0, ((((~(v13367) & ~(v13371)) == 1) ? 0x1 : 0x0) & ((v13516 == 1) ? 0x1 : 0x0)))
  t227 = concat(0x0, (((((~(v13367) & ~(v13371)) == 1) ? 0x1 : 0x0) & ((v13516 == 1) ? 0x1 : 0x0)) | (((~(v13494) & ~(v13498)) == 1) ? 0x1 : 0x0)))
  t228 = concat(0x7fff001fee, (((~(v13536) & ~(v13540)) == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v13596)
  t230 = zext<?>(v13605)
  t231 = concat(0x7fff001ff1, ((v13619 == 1) ? 0x1 : 0x0))
  t232 = concat(0x0, ((((~(v13386) & ~(v13390)) == 1) ? 0x1 : 0x0) & ((v13619 == 1) ? 0x1 : 0x0)))
  t233 = concat(0x0, (((((~(v13386) & ~(v13390)) == 1) ? 0x1 : 0x0) & ((v13619 == 1) ? 0x1 : 0x0)) | (((~(v13536) & ~(v13540)) == 1) ? 0x1 : 0x0)))
  t234 = concat(extract<63:8>(v13645), (extract<7:0>(v13645) + (((((~(v13367) & ~(v13371)) == 1) ? 0x1 : 0x0) & ((v13516 == 1) ? 0x1 : 0x0)) | (((~(v13494) & ~(v13498)) == 1) ? 0x1 : 0x0))))
  t235 = concat(extract<63:8>(v13645), ((extract<7:0>(v13645) + (((((~(v13367) & ~(v13371)) == 1) ? 0x1 : 0x0) & ((v13516 == 1) ? 0x1 : 0x0)) | (((~(v13494) & ~(v13498)) == 1) ? 0x1 : 0x0))) - (((((~(v13386) & ~(v13390)) == 1) ? 0x1 : 0x0) & ((v13619 == 1) ? 0x1 : 0x0)) | (((~(v13536) & ~(v13540)) == 1) ? 0x1 : 0x0))))
  t236 = (v13446 & v13669)
  t237 = zext<?>(v13679)
  t238 = (v13680 << 0x3a)
  t239 = (v13671 | v13682)
  t240 = (v13709 - v5962)
  t241 = (v13711 - v8455)
  t242 = (v13719 + v13727)
  t243 = (v13696 - v13833)
  t244 = (v13835 - v13843)
  t245 = (v13833 + v14049)
  t246 = (v14069 - v14065)
  t247 = -(v14049)
  t248 = (v14214 - v14212)
  t249 = (v14256 - v14065)
  t250 = (v14065 + v9408)
  t251 = (v14396 + v5754)
  t252 = (v14398 + v9628)
  t253 = (v14501 + v11240)
  t254 = (v14517 + v14509)
  t255 = (v14723 * v14721)
  t256 = (v14729 >> 0x20)
  t257 = (v14738 >> 0x3c)
  t258 = (v14731 >> (zext<64>(extract<7:0>(v14740)) & 0x3f))
  t259 = (v14747 ^ v14725)
  t260 = (v14754 * v14721)
  t261 = (v14761 ^ v14583)
  t262 = (v14772 * v14765)
  t263 = (v14778 ^ v14583)
  t264 = (v14780 ^ v14774)
  t265 = (v14794 * v14765)
  t266 = (v14800 ^ v14796)
  t267 = (v14809 * v14765)
  t268 = (v14815 - v14811)
  t269 = extract<63:56>(v2059)
  t270 = extract<55:48>(v2059)
  t271 = extract<47:40>(v2059)
  t272 = extract<39:32>(v2059)
  t273 = extract<31:24>(v2059)
  t274 = extract<23:16>(v2059)
  t275 = extract<15:8>(v2059)
  t276 = extract<63:56>(v2050)
  t277 = extract<55:48>(v2050)
  t278 = extract<47:40>(v2050)
  t279 = extract<39:32>(v2050)
  t280 = extract<31:24>(v2050)
  t281 = extract<23:16>(v2050)
  t282 = extract<15:8>(v2050)
  t283 = extract<63:56>(v2056)
  t284 = extract<55:48>(v2056)
  t285 = extract<47:40>(v2056)
  t286 = extract<39:32>(v2056)
  t287 = extract<31:24>(v2056)
  t288 = extract<23:16>(v2056)
  t289 = extract<15:8>(v2056)
  t290 = extract<63:56>(v2048)
  t291 = extract<55:48>(v2048)
  t292 = extract<47:40>(v2048)
  t293 = extract<39:32>(v2048)
  t294 = extract<31:24>(v2048)
  t295 = extract<23:16>(v2048)
  t296 = extract<15:8>(v2048)
  t297 = extract<63:56>(v2049)
  t298 = extract<55:48>(v2049)
  t299 = extract<47:40>(v2049)
  t300 = extract<39:32>(v2049)
  t301 = extract<31:24>(v2049)
  t302 = extract<23:16>(v2049)
  t303 = extract<15:8>(v2049)
  t304 = extract<63:56>(v2055)
  t305 = extract<55:48>(v2055)
  t306 = extract<47:40>(v2055)
  t307 = extract<39:32>(v2055)
  t308 = extract<31:24>(v2055)
  t309 = extract<23:16>(v2055)
  t310 = extract<15:8>(v2055)
  t311 = extract<63:56>(v2054)
  t312 = extract<55:48>(v2054)
  t313 = extract<47:40>(v2054)
  t314 = extract<39:32>(v2054)
  t315 = extract<31:24>(v2054)
  t316 = extract<23:16>(v2054)
  t317 = extract<15:8>(v2054)
  t318 = extract<63:56>(v2051)
  t319 = extract<55:48>(v2051)
  t320 = extract<47:40>(v2051)
  t321 = extract<39:32>(v2051)
  t322 = extract<31:24>(v2051)
  t323 = extract<23:16>(v2051)
  t324 = extract<15:8>(v2051)
  t325 = extract<63:56>(v2247)
  t326 = extract<55:48>(v2247)
  t327 = extract<47:40>(v2247)
  t328 = extract<39:32>(v2247)
  t329 = extract<31:24>(v2247)
  t330 = extract<23:16>(v2247)
  t331 = extract<15:8>(v2247)
  t332 = extract<63:56>(v2058)
  t333 = extract<55:48>(v2058)
  t334 = extract<47:40>(v2058)
  t335 = extract<39:32>(v2058)
  t336 = extract<31:24>(v2058)
  t337 = extract<23:16>(v2058)
  t338 = extract<15:8>(v2058)
  t339 = extract<63:56>(v2053)
  t340 = extract<55:48>(v2053)
  t341 = extract<47:40>(v2053)
  t342 = extract<39:32>(v2053)
  t343 = extract<31:24>(v2053)
  t344 = extract<23:16>(v2053)
  t345 = extract<15:8>(v2053)
  t346 = extract<63:56>(v2057)
  t347 = extract<55:48>(v2057)
  t348 = extract<47:40>(v2057)
  t349 = extract<39:32>(v2057)
  t350 = extract<31:24>(v2057)
  t351 = extract<23:16>(v2057)
  t352 = extract<15:8>(v2057)
  t353 = extract<63:56>(v2807)
  t354 = extract<55:48>(v2807)
  t355 = extract<47:40>(v2807)
  t356 = extract<39:32>(v2807)
  t357 = extract<31:24>(v2807)
  t358 = extract<23:16>(v2807)
  t359 = extract<15:8>(v2807)
  t360 = extract<63:56>(v3185)
  t361 = extract<55:48>(v3185)
  t362 = extract<47:40>(v3185)
  t363 = extract<39:32>(v3185)
  t364 = extract<31:24>(v3185)
  t365 = extract<23:16>(v3185)
  t366 = extract<15:8>(v3185)
  t367 = (extract<31:0>(v3217) & 0x5f96b8)
  t368 = extract<63:56>(v3237)
  t369 = extract<55:48>(v3237)
  t370 = extract<47:40>(v3237)
  t371 = extract<39:32>(v3237)
  t372 = extract<31:24>(v3237)
  t373 = extract<23:16>(v3237)
  t374 = extract<15:8>(v3237)
  t375 = extract<63:56>(v3273)
  t376 = extract<55:48>(v3273)
  t377 = extract<47:40>(v3273)
  t378 = extract<39:32>(v3273)
  t379 = extract<31:24>(v3273)
  t380 = extract<23:16>(v3273)
  t381 = extract<15:8>(v3273)
  t382 = extract<63:56>(v3286)
  t383 = extract<55:48>(v3286)
  t384 = extract<47:40>(v3286)
  t385 = extract<39:32>(v3286)
  t386 = extract<31:24>(v3286)
  t387 = extract<23:16>(v3286)
  t388 = extract<15:8>(v3286)
  t389 = extract<63:56>(v3303)
  t390 = extract<55:48>(v3303)
  t391 = extract<47:40>(v3303)
  t392 = extract<39:32>(v3303)
  t393 = extract<31:24>(v3303)
  t394 = extract<23:16>(v3303)
  t395 = extract<15:8>(v3303)
  t396 = extract<63:56>(v3589)
  t397 = extract<55:48>(v3589)
  t398 = extract<47:40>(v3589)
  t399 = extract<39:32>(v3589)
  t400 = extract<31:24>(v3589)
  t401 = extract<23:16>(v3589)
  t402 = extract<15:8>(v3589)
  t403 = extract<63:56>(v3220)
  t404 = extract<55:48>(v3220)
  t405 = extract<47:40>(v3220)
  t406 = extract<39:32>(v3220)
  t407 = extract<31:24>(v3219)
  t408 = extract<23:16>(v3219)
  t409 = extract<15:8>(v3219)
  t410 = extract<63:56>(v3812)
  t411 = extract<55:48>(v3812)
  t412 = extract<47:40>(v3812)
  t413 = extract<39:32>(v3812)
  t414 = extract<31:24>(v3812)
  t415 = extract<23:16>(v3812)
  t416 = extract<15:8>(v3812)
  t417 = (v3896 - v3903)
  t418 = (((v3834 == 1) ? 0x1 : 0x0) & 0x1)
  t419 = zext<?>(v3917)
  t420 = (extract<31:0>(v3915) & v3918)
  t421 = extract<63:56>(v3922)
  t422 = extract<55:48>(v3922)
  t423 = extract<47:40>(v3922)
  t424 = extract<39:32>(v3922)
  t425 = extract<31:24>(v3921)
  t426 = extract<23:16>(v3921)
  t427 = extract<15:8>(v3921)
  t428 = extract<63:56>(v4211)
  t429 = extract<55:48>(v4211)
  t430 = extract<47:40>(v4211)
  t431 = extract<39:32>(v4211)
  t432 = extract<31:24>(v4211)
  t433 = extract<23:16>(v4211)
  t434 = extract<15:8>(v4211)
  t435 = extract<63:56>(v4537)
  t436 = extract<55:48>(v4537)
  t437 = extract<47:40>(v4537)
  t438 = extract<39:32>(v4537)
  t439 = extract<31:24>(v4537)
  t440 = extract<23:16>(v4537)
  t441 = extract<15:8>(v4537)
  t442 = extract<63:56>(v4997)
  t443 = extract<55:48>(v4997)
  t444 = extract<47:40>(v4997)
  t445 = extract<39:32>(v4997)
  t446 = extract<31:24>(v4997)
  t447 = extract<23:16>(v4997)
  t448 = extract<15:8>(v4997)
  t449 = (extract<31:0>(v5056) & extract<31:0>(v5054))
  t450 = extract<63:56>(v5133)
  t451 = extract<55:48>(v5133)
  t452 = extract<47:40>(v5133)
  t453 = extract<39:32>(v5133)
  t454 = extract<31:24>(v5133)
  t455 = extract<23:16>(v5133)
  t456 = extract<15:8>(v5133)
  t457 = extract<63:56>(v5291)
  t458 = extract<55:48>(v5291)
  t459 = extract<47:40>(v5291)
  t460 = extract<39:32>(v5291)
  t461 = extract<31:24>(v5291)
  t462 = extract<23:16>(v5291)
  t463 = extract<15:8>(v5291)
  t464 = extract<63:56>(v5281)
  t465 = extract<55:48>(v5281)
  t466 = extract<47:40>(v5281)
  t467 = extract<39:32>(v5281)
  t468 = extract<31:24>(v5281)
  t469 = extract<23:16>(v5281)
  t470 = extract<15:8>(v5281)
  t471 = extract<63:56>(v5360)
  t472 = extract<55:48>(v5360)
  t473 = extract<47:40>(v5360)
  t474 = extract<39:32>(v5360)
  t475 = extract<31:24>(v5360)
  t476 = extract<23:16>(v5360)
  t477 = extract<15:8>(v5360)
  t478 = extract<63:56>(v5429)
  t479 = extract<55:48>(v5429)
  t480 = extract<47:40>(v5429)
  t481 = extract<39:32>(v5429)
  t482 = extract<31:24>(v5429)
  t483 = extract<23:16>(v5429)
  t484 = extract<15:8>(v5429)
  t485 = extract<63:56>(v5727)
  t486 = extract<55:48>(v5727)
  t487 = extract<47:40>(v5727)
  t488 = extract<39:32>(v5727)
  t489 = extract<31:24>(v5727)
  t490 = extract<23:16>(v5727)
  t491 = extract<15:8>(v5727)
  t492 = extract<63:56>(v5754)
  t493 = extract<55:48>(v5754)
  t494 = extract<47:40>(v5754)
  t495 = extract<39:32>(v5754)
  t496 = extract<31:24>(v5754)
  t497 = extract<23:16>(v5754)
  t498 = extract<15:8>(v5754)
  t499 = extract<63:56>(v5767)
  t500 = extract<55:48>(v5767)
  t501 = extract<47:40>(v5767)
  t502 = extract<39:32>(v5767)
  t503 = extract<31:24>(v5767)
  t504 = extract<23:16>(v5767)
  t505 = extract<15:8>(v5767)
  t506 = extract<63:56>(v5780)
  t507 = extract<55:48>(v5780)
  t508 = extract<47:40>(v5780)
  t509 = extract<39:32>(v5780)
  t510 = extract<31:24>(v5780)
  t511 = extract<23:16>(v5780)
  t512 = extract<15:8>(v5780)
  t513 = extract<63:56>(v5806)
  t514 = extract<55:48>(v5806)
  t515 = extract<47:40>(v5806)
  t516 = extract<39:32>(v5806)
  t517 = extract<31:24>(v5806)
  t518 = extract<23:16>(v5806)
  t519 = extract<15:8>(v5806)
  t520 = extract<63:56>(v5863)
  t521 = extract<55:48>(v5863)
  t522 = extract<47:40>(v5863)
  t523 = extract<39:32>(v5863)
  t524 = extract<31:24>(v5863)
  t525 = extract<23:16>(v5863)
  t526 = extract<15:8>(v5863)
  t527 = extract<63:56>(v5903)
  t528 = extract<55:48>(v5903)
  t529 = extract<47:40>(v5903)
  t530 = extract<39:32>(v5903)
  t531 = extract<31:24>(v5903)
  t532 = extract<23:16>(v5903)
  t533 = extract<15:8>(v5903)
  t534 = extract<63:56>(v5949)
  t535 = extract<55:48>(v5949)
  t536 = extract<47:40>(v5949)
  t537 = extract<39:32>(v5949)
  t538 = extract<31:24>(v5949)
  t539 = extract<23:16>(v5949)
  t540 = extract<15:8>(v5949)
  t541 = extract<63:56>(v5975)
  t542 = extract<55:48>(v5975)
  t543 = extract<47:40>(v5975)
  t544 = extract<39:32>(v5975)
  t545 = extract<31:24>(v5975)
  t546 = extract<23:16>(v5975)
  t547 = extract<15:8>(v5975)
  t548 = extract<63:56>(v6001)
  t549 = extract<55:48>(v6001)
  t550 = extract<47:40>(v6001)
  t551 = extract<39:32>(v6001)
  t552 = extract<31:24>(v6001)
  t553 = extract<23:16>(v6001)
  t554 = extract<15:8>(v6001)
  t555 = extract<31:0>(v2057)
  t556 = extract<63:56>(v6120)
  t557 = extract<55:48>(v6120)
  t558 = extract<47:40>(v6120)
  t559 = extract<39:32>(v6120)
  t560 = extract<31:24>(v6120)
  t561 = extract<23:16>(v6120)
  t562 = extract<15:8>(v6120)
  t563 = extract<7:0>(v2057)
  t564 = extract<63:56>(v11240)
  t565 = extract<55:48>(v11240)
  t566 = extract<47:40>(v11240)
  t567 = extract<39:32>(v11240)
  t568 = extract<31:24>(v11240)
  t569 = extract<23:16>(v11240)
  t570 = extract<15:8>(v11240)
  t571 = extract<63:56>(v11445)
  t572 = extract<55:48>(v11445)
  t573 = extract<47:40>(v11445)
  t574 = extract<39:32>(v11445)
  t575 = extract<31:24>(v11445)
  t576 = extract<23:16>(v11445)
  t577 = extract<15:8>(v11445)
  t578 = (0x400 & extract<31:0>(v12736))
  t579 = (v12738 + v12738)
  t580 = extract<31:0>((v12732 + v12736))
  t581 = extract<31:24>((v12732 + v12736))
  t582 = extract<23:16>((v12732 + v12736))
  t583 = extract<15:8>((v12732 + v12736))
  t584 = (v12755 - v12746)
  t585 = extract<63:56>(v12770)
  t586 = extract<55:48>(v12770)
  t587 = extract<47:40>(v12770)
  t588 = extract<39:32>(v12770)
  t589 = extract<31:24>(v12769)
  t590 = extract<23:16>(v12769)
  t591 = extract<15:8>(v12769)
  t592 = (0xc00000 & extract<31:0>(v12802))
  t593 = extract<31:0>(v12736)
  t594 = (v12817 & 0xffffff)
  t595 = (v12755 & 0xffffff)
  t596 = (v12769 & 0xffffff)
  t597 = extract<31:0>((v12857 + v12848))
  t598 = (extract<31:0>(v12848) & 0xffffff)
  t599 = (v12822 - v12830)
  t600 = (v12838 - v12830)
  t601 = (v12864 + extract<31:0>(v12890))
  t602 = (v12909 & 0xffffff)
  t603 = (v12909 - v12809)
  t604 = (v12930 - extract<31:0>(v12907))
  t605 = (0xffffff & v12939)
  t606 = extract<31:24>(v12948)
  t607 = extract<23:16>(v12948)
  t608 = extract<15:8>(v12948)
  t609 = (v12867 - v12922)
  t610 = (0x600000 + extract<31:0>(v12890))
  t611 = (v13054 & 0xffffff)
  t612 = (extract<31:0>(v13077) & extract<31:0>(v12890))
  t613 = (v13079 | extract<31:0>(v13035))
  t614 = (v12948 - v12922)
  t615 = (v12809 + extract<31:0>(v12907))
  t616 = -(v13112)
  t617 = (v13121 & 0xffffff)
  t618 = (extract<31:0>(v13144) & extract<31:0>(v12907))
  t619 = (v13146 | extract<31:0>(v13110))
  t620 = extract<31:0>(v13004)
  t621 = (v13170 + v13087)
  t622 = (v13179 - v13154)
  t623 = extract<63:56>(v13240)
  t624 = extract<55:48>(v13240)
  t625 = extract<47:40>(v13240)
  t626 = extract<39:32>(v13240)
  t627 = extract<31:24>(v13240)
  t628 = extract<23:16>(v13240)
  t629 = extract<15:8>(v13240)
  t630 = (0x60000 & extract<31:0>(v13270))
  t631 = (v12755 & 0x1fffffff)
  t632 = (v12769 & 0x1fffffff)
  t633 = (0x30000 + extract<31:0>(v13342))
  t634 = (0x400 - v13298)
  t635 = (v13308 - v13298)
  t636 = (v13349 + extract<31:0>(v13375))
  t637 = (v13394 & 0x1fffffff)
  t638 = (v13394 - v13277)
  t639 = (v13413 - extract<31:0>(v13392))
  t640 = (0x1fffffff & v13422)
  t641 = (0x30000 - v13405)
  t642 = (extract<31:0>(v13342) + extract<31:0>(v13375))
  t643 = (v13502 & 0x1fffffff)
  t644 = (v13431 - v13405)
  t645 = extract<63:56>(v13544)
  t646 = extract<55:48>(v13544)
  t647 = extract<47:40>(v13544)
  t648 = extract<39:32>(v13544)
  t649 = extract<31:24>(v13544)
  t650 = extract<23:16>(v13544)
  t651 = extract<15:8>(v13544)
  t652 = extract<63:56>(v13557)
  t653 = extract<55:48>(v13557)
  t654 = extract<47:40>(v13557)
  t655 = extract<39:32>(v13557)
  t656 = extract<31:24>(v13557)
  t657 = extract<23:16>(v13557)
  t658 = extract<15:8>(v13557)
  t659 = extract<63:56>(v12724)
  t660 = extract<55:48>(v12724)
  t661 = extract<47:40>(v12724)
  t662 = extract<39:32>(v12724)
  t663 = extract<31:24>(v12724)
  t664 = extract<23:16>(v12724)
  t665 = extract<15:8>(v12724)
  t666 = (v13277 + extract<31:0>(v13392))
  t667 = -(v13596)
  t668 = (v13605 & 0x1fffffff)
  t669 = ((extract<7:0>(v13645) + (((((~(v13367) & ~(v13371)) == 1) ? 0x1 : 0x0) & ((v13516 == 1) ? 0x1 : 0x0)) | (((~(v13494) & ~(v13498)) == 1) ? 0x1 : 0x0))) - (((((~(v13386) & ~(v13390)) == 1) ? 0x1 : 0x0) & ((v13619 == 1) ? 0x1 : 0x0)) | (((~(v13536) & ~(v13540)) == 1) ? 0x1 : 0x0)))
  t670 = zext<?>(v13678)
  t671 = extract<63:56>(v13689)
  t672 = extract<55:48>(v13689)
  t673 = extract<47:40>(v13689)
  t674 = extract<39:32>(v13689)
  t675 = extract<31:24>(v13689)
  t676 = extract<23:16>(v13689)
  t677 = extract<15:8>(v13689)
  t678 = extract<63:56>(v13729)
  t679 = extract<55:48>(v13729)
  t680 = extract<47:40>(v13729)
  t681 = extract<39:32>(v13729)
  t682 = extract<31:24>(v13729)
  t683 = extract<23:16>(v13729)
  t684 = extract<15:8>(v13729)
  t685 = extract<63:56>(v14191)
  t686 = extract<55:48>(v14191)
  t687 = extract<47:40>(v14191)
  t688 = extract<39:32>(v14191)
  t689 = extract<31:24>(v14191)
  t690 = extract<23:16>(v14191)
  t691 = extract<15:8>(v14191)
  t692 = extract<63:56>(v14294)
  t693 = extract<55:48>(v14294)
  t694 = extract<47:40>(v14294)
  t695 = extract<39:32>(v14294)
  t696 = extract<31:24>(v14294)
  t697 = extract<23:16>(v14294)
  t698 = extract<15:8>(v14294)
  t699 = extract<63:56>(v14406)
  t700 = extract<55:48>(v14406)
  t701 = extract<47:40>(v14406)
  t702 = extract<39:32>(v14406)
  t703 = extract<31:24>(v14406)
  t704 = extract<23:16>(v14406)
  t705 = extract<15:8>(v14406)
  t706 = extract<63:56>(v14577)
  t707 = extract<55:48>(v14577)
  t708 = extract<47:40>(v14577)
  t709 = extract<39:32>(v14577)
  t710 = extract<31:24>(v14577)
  t711 = extract<23:16>(v14577)
  t712 = extract<15:8>(v14577)
  t713 = extract<63:56>(v14581)
  t714 = extract<55:48>(v14581)
  t715 = extract<47:40>(v14581)
  t716 = extract<39:32>(v14581)
  t717 = extract<31:24>(v14581)
  t718 = extract<23:16>(v14581)
  t719 = extract<15:8>(v14581)
  t720 = extract<63:56>(v14597)
  t721 = extract<55:48>(v14597)
  t722 = extract<47:40>(v14597)
  t723 = extract<39:32>(v14597)
  t724 = extract<31:24>(v14597)
  t725 = extract<23:16>(v14597)
  t726 = extract<15:8>(v14597)
  t727 = extract<63:56>(v14555)
  t728 = extract<55:48>(v14555)
  t729 = extract<47:40>(v14555)
  t730 = extract<39:32>(v14555)
  t731 = extract<31:24>(v14555)
  t732 = extract<23:16>(v14555)
  t733 = extract<15:8>(v14555)
  t734 = extract<63:56>(v14589)
  t735 = extract<55:48>(v14589)
  t736 = extract<47:40>(v14589)
  t737 = extract<39:32>(v14589)
  t738 = extract<31:24>(v14589)
  t739 = extract<23:16>(v14589)
  t740 = extract<15:8>(v14589)
  t741 = extract<7:0>(v14811)
  t742 = (0x2 * extract<7:0>(v14811))
  t743 = (0x3 * extract<7:0>(v14811))
  t744 = (0x4 * extract<7:0>(v14811))
  t745 = (0x5 * extract<7:0>(v14811))
  t746 = (0x6 * extract<7:0>(v14811))
  t747 = (0x7 * extract<7:0>(v14811))
  t748 = (0x8 * extract<7:0>(v14811))
  t749 = (0x9 * extract<7:0>(v14811))
  t750 = (0xa * extract<7:0>(v14811))
  t751 = (0xb * extract<7:0>(v14811))
  t752 = (0xc * extract<7:0>(v14811))
  t753 = (0xd * extract<7:0>(v14811))
  t754 = (0xe * extract<7:0>(v14811))
  t755 = (0xf * extract<7:0>(v14811))
  t756 = (0x10 * extract<7:0>(v14811))
  t757 = (0x11 * extract<7:0>(v14811))
  t758 = (0x12 * extract<7:0>(v14811))
  t759 = (0x13 * extract<7:0>(v14811))
  t760 = (0x14 * extract<7:0>(v14811))
  t761 = (0x15 * extract<7:0>(v14811))
  t762 = (0x16 * extract<7:0>(v14811))
  t763 = (0x17 * extract<7:0>(v14811))
  t764 = (0x18 * extract<7:0>(v14811))
  t765 = (0x19 * extract<7:0>(v14811))
  t766 = (0x1a * extract<7:0>(v14811))
  t767 = (0x1b * extract<7:0>(v14811))
  t768 = (0x1c * extract<7:0>(v14811))
  t769 = (0x1d * extract<7:0>(v14811))
  t770 = (0x1e * extract<7:0>(v14811))
  t771 = (0x1f * extract<7:0>(v14811))
  t772 = (0x20 * extract<7:0>(v14811))
  t773 = (0x21 * extract<7:0>(v14811))
  t774 = (0x22 * extract<7:0>(v14811))
  t775 = (0x23 * extract<7:0>(v14811))
  t776 = (0x24 * extract<7:0>(v14811))
  t777 = (0x25 * extract<7:0>(v14811))
  t778 = (0x26 * extract<7:0>(v14811))
  t779 = (0x27 * extract<7:0>(v14811))
  t780 = (0x28 * extract<7:0>(v14811))
  t781 = (0x29 * extract<7:0>(v14811))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18006f717: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813429af: mov rbp, rsp
    rbp = v2783;

    // 0x1813429b9: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x1813429be: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1813429d2: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x1813429e1: sub rax, r14
    rax = t1;

    // 0x181342a15: mov r9, rsi
    r9 = v2805;

    // 0x181342a18: xor r9, rdi
    r9 = t2;

    // 0x181342a1b: imul r9, rdi
    r9 = t3;

    // 0x181342a1f: mov rcx, r9
    rcx = v2902;

    // 0x181342a22: shr rcx, 0x3c
    rcx = t4;

    // 0x181342a26: mov r10, r9
    r10 = v2902;

    // 0x181342a29: shr r10, 0x20
    r10 = t5;

    // 0x181342a2d: shr r10, cl
    r10 = t6;

    // 0x181342a30: xor r10, r9
    r10 = t7;

    // 0x181342a33: imul r10, rdi
    r10 = t8;

    // 0x181342a41: mov rdi, rsi
    rdi = v2805;

    // 0x181342a44: xor rdi, r11
    rdi = t9;

    // 0x181342a47: imul rdi, r11
    rdi = t10;

    // 0x181342a4b: mov rcx, rdi
    rcx = v2953;

    // 0x181342a4e: shr rcx, 0x3c
    rcx = t11;

    // 0x181342a52: mov rbx, rdi
    rbx = v2953;

    // 0x181342a55: shr rbx, 0x20
    rbx = t12;

    // 0x181342a59: shr rbx, cl
    rbx = t13;

    // 0x181342a63: xor rbx, rdi
    rbx = t14;

    // 0x181342a66: mov rdi, r9
    rdi = v2982;

    // 0x181342a6c: sub rdi, r8
    rdi = v2993;

    // 0x181342a6f: imul rdi, rax
    rdi = v3001;

    // 0x181342a73: imul rbx, r11
    rbx = t15;

    // 0x181342a77: xor rbx, r10
    rbx = t16;

    // 0x181342a86: xor r11, rbx
    r11 = t17;

    // 0x181342a89: sete al
    rax = t18;

    // 0x181342a9a: mov r14, rsi
    r14 = v2805;

    // 0x181342a9d: xor r14, rbx
    r14 = t19;

    // 0x181342aa0: imul r14, rbx
    r14 = t20;

    // 0x181342aa4: mov rcx, r14
    rcx = v3064;

    // 0x181342aa7: shr rcx, 0x3c
    rcx = t21;

    // 0x181342aab: mov r15, r14
    r15 = v3064;

    // 0x181342aae: shr r15, 0x20
    r15 = t22;

    // 0x181342ab2: shr r15, cl
    r15 = t23;

    // 0x181342ab5: xor r15, r14
    r15 = t24;

    // 0x181342ab8: imul r15, rbx
    r15 = t25;

    // 0x181342abc: xor r15, r10
    r15 = t26;

    // 0x181342ac9: xor rbx, r15
    rbx = t27;

    // 0x181342ad6: xor rsi, r14
    rsi = t28;

    // 0x181342ad9: imul rsi, r14
    rsi = t29;

    // 0x181342add: mov rcx, rsi
    rcx = v3129;

    // 0x181342ae0: shr rcx, 0x3c
    rcx = t30;

    // 0x181342ae4: mov r15, rsi
    r15 = v3129;

    // 0x181342ae7: shr r15, 0x20
    r15 = t31;

    // 0x181342aeb: shr r15, cl
    r15 = t32;

    // 0x181342aee: xor r15, rsi
    r15 = t33;

    // 0x181342af1: imul r15, r14
    r15 = t34;

    // 0x181342af5: xor r15, r10
    r15 = t35;

    // 0x181342b02: xor rax, r15
    rax = t36;

    // 0x181342b05: or rax, rbx
    rax = t37;

    // 0x181342b12: or r11, rax
    r11 = t38;

    // 0x181342b15: setne r10b
    r10 = t39;

    // 0x181342b19: and r10d, edx
    r10 = t40;

    // 0x181342b30: imul rcx, r10
    rcx = t41;

    // 0x181342b34: add rcx, qword ptr [r12 + 0x50]
    rcx = t42;

    // 0x181342b47: lea rdx, [r8 + rax]
    rdx = v3256;

    // 0x181342b4b: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x181342b53: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x181342b5f: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181342b6e: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x181342b76: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x181342b7e: mov r11, qword ptr [r12 + 0x138]
    r11 = v2053;

    // 0x181342b8d: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x181342bae: mov rcx, r13
    rcx = v2822;

    // 0x181342bea: mov r13, rbx
    r13 = v3400;

    // 0x181342bf7: mov rdi, r9
    rdi = v3415;

    // 0x181342c1b: imul rbx, r12
    rbx = v3435;

    // 0x181342c40: mov rax, rcx
    rax = v3344;

    // 0x181342c53: imul rdx, r12
    rdx = v3519;

    // 0x181342c67: mov rbx, r8
    rbx = v3299;

    // 0x181342c6a: xor rbx, r9
    rbx = t43;

    // 0x181342c6d: imul rbx, r9
    rbx = t44;

    // 0x181342c71: mov rcx, rbx
    rcx = v3558;

    // 0x181342c74: shr rcx, 0x3c
    rcx = t45;

    // 0x181342c78: mov rdx, rbx
    rdx = v3558;

    // 0x181342c7b: shr rdx, 0x20
    rdx = t46;

    // 0x181342c7f: shr rdx, cl
    rdx = t47;

    // 0x181342c8c: mov r11, qword ptr [rbp - 0x30]
    r11 = v2807;

    // 0x181342c94: xor rdx, rbx
    rdx = t48;

    // 0x181342c97: imul rdx, r9
    rdx = t49;

    // 0x181342ca5: mov rbx, r8
    rbx = v3299;

    // 0x181342ca8: xor rbx, r9
    rbx = t50;

    // 0x181342cab: imul rbx, r9
    rbx = t51;

    // 0x181342caf: mov rcx, rbx
    rcx = v3624;

    // 0x181342cb2: shr rcx, 0x3c
    rcx = t52;

    // 0x181342cb6: mov rdi, rbx
    rdi = v3624;

    // 0x181342cb9: shr rdi, 0x20
    rdi = t53;

    // 0x181342cbd: shr rdi, cl
    rdi = t54;

    // 0x181342cc0: xor rdi, rbx
    rdi = t55;

    // 0x181342cc3: imul rdi, r9
    rdi = t56;

    // 0x181342cc7: xor rdi, rdx
    rdi = t57;

    // 0x181342cd4: mov rbx, r8
    rbx = v3299;

    // 0x181342cd7: xor rbx, r9
    rbx = t58;

    // 0x181342cda: imul rbx, r9
    rbx = t59;

    // 0x181342cde: mov rcx, rbx
    rcx = v3682;

    // 0x181342ce1: shr rcx, 0x3c
    rcx = t60;

    // 0x181342ce5: mov r12, rbx
    r12 = v3682;

    // 0x181342ce8: shr r12, 0x20
    r12 = t61;

    // 0x181342cec: shr r12, cl
    r12 = t62;

    // 0x181342cf9: xor rcx, rdi
    rcx = t63;

    // 0x181342cfc: xor r12, rbx
    r12 = t64;

    // 0x181342cff: imul r12, r9
    r12 = t65;

    // 0x181342d03: xor r12, rdx
    r12 = t66;

    // 0x181342d10: xor rdi, r12
    rdi = t67;

    // 0x181342d24: imul r14, r10
    r14 = t68;

    // 0x181342d28: mov r9, qword ptr [rbp - 0x18]
    r9 = v2878;

    // 0x181342d31: mov r11, rax
    r11 = v3507;

    // 0x181342d34: imul r15, r10
    r15 = t69;

    // 0x181342d4c: add rsi, r15
    rsi = t70;

    // 0x181342d4f: imul rsi, rax
    rsi = v3804;

    // 0x181342d53: mov r13, rsi
    r13 = v3812;

    // 0x181342d5a: or rdi, rcx
    rdi = t71;

    // 0x181342d5d: sete bl
    rbx = t72;

    // 0x181342d60: and bl, r9b
    rbx = t73;

    // 0x181342d6d: mov rdi, r8
    rdi = v3299;

    // 0x181342d70: xor rdi, rax
    rdi = t74;

    // 0x181342d73: imul rdi, rax
    rdi = t75;

    // 0x181342d77: mov rcx, rdi
    rcx = v3856;

    // 0x181342d7a: shr rcx, 0x3c
    rcx = t76;

    // 0x181342d7e: mov r9, rdi
    r9 = v3856;

    // 0x181342d81: shr r9, 0x20
    r9 = t77;

    // 0x181342d85: shr r9, cl
    r9 = t78;

    // 0x181342d88: xor r9, rdi
    r9 = t79;

    // 0x181342d8b: imul r9, rax
    r9 = t80;

    // 0x181342d8f: xor r9, rdx
    r9 = t81;

    // 0x181342da4: sete cl
    rcx = t82;

    // 0x181342da7: movzx eax, bl
    rax = t83;

    // 0x181342daa: and ecx, eax
    rcx = t84;

    // 0x181342dac: mov r10, rcx
    r10 = v3922;

    // 0x181342dbd: xor r8, rax
    r8 = t85;

    // 0x181342dc0: imul r8, rax
    r8 = t86;

    // 0x181342dc4: mov rcx, r8
    rcx = v3951;

    // 0x181342dc7: shr rcx, 0x3c
    rcx = t87;

    // 0x181342dcb: mov rdi, r8
    rdi = v3951;

    // 0x181342dce: shr rdi, 0x20
    rdi = t88;

    // 0x181342dd2: shr rdi, cl
    rdi = t89;

    // 0x181342dd5: xor rdi, r8
    rdi = t90;

    // 0x181342dd8: imul rdi, rax
    rdi = t91;

    // 0x181342ddc: xor rdi, rdx
    rdi = t92;

    // 0x181342de9: add rbx, rdi
    rbx = t93;

    // 0x181342df6: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3316;

    // 0x181342dfa: mov rdi, rsi
    rdi = v4010;

    // 0x181342dfd: xor rdi, rdx
    rdi = v4008;

    // 0x181342e04: mov rcx, rdi
    rcx = v4021;

    // 0x181342e0b: mov rax, rdi
    rax = v4021;

    // 0x181342e1f: mov r9, rsi
    r9 = v4010;

    // 0x181342e22: xor r9, r8
    r9 = v4050;

    // 0x181342e29: mov rcx, r9
    rcx = v4061;

    // 0x181342e30: mov r12, r9
    r12 = v4061;

    // 0x181342e62: mov r8, rsi
    r8 = v4010;

    // 0x181342e65: xor r8, rdi
    r8 = v4128;

    // 0x181342e6c: mov rcx, r8
    rcx = v4139;

    // 0x181342e73: mov r9, r8
    r9 = v4139;

    // 0x181342e94: sub r15, r13
    r15 = t94;

    // 0x181342e97: add rbx, r15
    rbx = t95;

    // 0x181342e9a: imul rbx, r10
    rbx = t96;

    // 0x181342ea2: mov r12, r11
    r12 = v3783;

    // 0x181342eac: mov r10b, byte ptr [rbp - 8]
    r10 = t97;

    // 0x181342eb3: sub r15, rbx
    r15 = t98;

    // 0x181342ec0: add rbx, r15
    rbx = t99;

    // 0x181342ecb: imul rbx, rdi
    rbx = v4260;

    // 0x181342edf: mov r9, rsi
    r9 = v4010;

    // 0x181342ee2: xor r9, r8
    r9 = v4294;

    // 0x181342ee9: mov rcx, r9
    rcx = v4305;

    // 0x181342ef0: mov r13, r9
    r13 = v4305;

    // 0x181342f1a: mov r9, rdi
    r9 = v4376;

    // 0x181342f27: mov r10, rsi
    r10 = v4010;

    // 0x181342f2a: mov rdi, rsi
    rdi = v4010;

    // 0x181342f2d: xor r10, r8
    r10 = v4380;

    // 0x181342f34: mov rcx, r10
    rcx = v4393;

    // 0x181342f3b: mov rsi, r10
    rsi = v4393;

    // 0x181342f5d: lea r8, [r15 + rsi]
    r8 = t100;

    // 0x181342f61: sub r8, rbx
    r8 = t101;

    // 0x181342f6e: mov rax, rdi
    rax = v4384;

    // 0x181342f71: mov rsi, rdi
    rsi = v4384;

    // 0x181342f74: xor rax, r13
    rax = v4481;

    // 0x181342f7b: mov rcx, rax
    rcx = v4494;

    // 0x181342f82: mov rdx, rax
    rdx = v4494;

    // 0x181342f96: add r11, r8
    r11 = t102;

    // 0x181342f9d: lea rcx, [rbx + r11]
    rcx = v4281;

    // 0x181342fa5: mov r10, r15
    r10 = v4250;

    // 0x181342fa8: sub r10, rcx
    r10 = t103;

    // 0x181342fb5: add r10, rcx
    r10 = t104;

    // 0x181342fc9: mov r13, rdi
    r13 = v4384;

    // 0x181342fcc: xor r13, rax
    r13 = v4581;

    // 0x181342fd3: mov rcx, r13
    rcx = v4592;

    // 0x181342fda: mov r8, r13
    r8 = v4592;

    // 0x181342ff8: mov rax, rsi
    rax = v4485;

    // 0x181342ffb: xor rax, rdi
    rax = v4639;

    // 0x181343002: mov rcx, rax
    rcx = v4650;

    // 0x181343009: mov r13, rax
    r13 = v4650;

    // 0x181343049: imul r10, rdi
    r10 = v4562;

    // 0x18134305e: mov r8, rsi
    r8 = v4485;

    // 0x181343061: xor r8, rax
    r8 = v4752;

    // 0x181343068: mov rcx, r8
    rcx = v4763;

    // 0x18134306f: mov rdi, r8
    rdi = v4763;

    // 0x1813430a4: xor rsi, r8
    rsi = v4836;

    // 0x1813430ab: mov rcx, rsi
    rcx = v4845;

    // 0x1813430b2: mov rdi, rsi
    rdi = v4845;

    // 0x1813430cd: add rdi, r15
    rdi = t105;

    // 0x1813430d0: sub rdi, rbx
    rdi = t106;

    // 0x1813430d3: sub rdi, r11
    rdi = v4909;

    // 0x1813430d6: sub rdi, r10
    rdi = t107;

    // 0x1813430e3: add rax, rdi
    rax = t108;

    // 0x1813430e6: add r14, qword ptr [rbp - 0x48]
    r14 = t109;

    // 0x1813430ea: add r14, qword ptr [rbp - 0x60]
    r14 = t110;

    // 0x1813430ee: add r14, qword ptr [rbp - 0x58]
    r14 = t111;

    // 0x1813430f2: add r14, qword ptr [rbp - 0x50]
    r14 = t112;

    // 0x1813430f6: add r14, r10
    r14 = t113;

    // 0x181343103: add rcx, r14
    rcx = t114;

    // 0x18134310a: add rcx, rax
    rcx = v4985;

    // 0x181343111: mov r12, qword ptr [rbp - 0x90]
    r12 = v3273;

    // 0x181343118: sub r12, qword ptr [rbp - 0x30]
    r12 = t115;

    // 0x181343131: sete dl
    rdx = t116;

    // 0x181343134: mov r8, qword ptr [rbp - 0x20]
    r8 = v3040;

    // 0x181343138: and r8d, edx
    r8 = t117;

    // 0x18134313b: or r8, rax
    r8 = t118;

    // 0x18134313e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3220;

    // 0x18134314c: imul rdx, rcx
    rdx = t119;

    // 0x18134315a: mov r13, qword ptr [rbp - 0x88]
    r13 = v3789;

    // 0x181343161: imul rdi, r13
    rdi = v5081;

    // 0x18134316f: imul rbx, r13
    rbx = v5089;

    // 0x18134317d: lea rcx, [rdx + r10]
    rcx = t120;

    // 0x181343181: imul rcx, r13
    rcx = v5097;

    // 0x181343185: mov r14, qword ptr [rbp - 0x18]
    r14 = v4268;

    // 0x181343189: or r13, r14
    r13 = v5083;

    // 0x18134318c: mov r11, qword ptr [rbp - 0x78]
    r11 = v3922;

    // 0x181343190: or r13, r11
    r13 = t121;

    // 0x181343193: sub rdx, rcx
    rdx = t122;

    // 0x1813431a0: lea rax, [rdx + rsi]
    rax = t123;

    // 0x1813431a4: imul rax, r11
    rax = t124;

    // 0x1813431ac: sub rdx, rax
    rdx = t125;

    // 0x1813431b9: add r11, rdx
    r11 = t126;

    // 0x1813431bc: imul r11, r14
    r11 = v5158;

    // 0x1813431c0: sub rdx, r11
    rdx = t127;

    // 0x1813431cd: add r14, rdx
    r14 = t128;

    // 0x1813431d0: mov r15, qword ptr [rbp - 0x70]
    r15 = v4424;

    // 0x1813431d8: sub rdx, r14
    rdx = v5170;

    // 0x1813431db: add r10, rdx
    r10 = t129;

    // 0x1813431de: mov rax, qword ptr [rbp - 8]
    rax = v4726;

    // 0x1813431e2: imul r10, rax
    r10 = v5202;

    // 0x1813431e6: sub rdx, r10
    rdx = t130;

    // 0x1813431e9: add rdx, rsi
    rdx = t131;

    // 0x1813431f4: or r9, rax
    r9 = v5210;

    // 0x1813431f7: or r8, r9
    r8 = t132;

    // 0x1813431fa: or r13, r15
    r13 = v5114;

    // 0x1813431fd: or r13, r8
    r13 = t133;

    // 0x181343200: mov rax, r12
    rax = v5018;

    // 0x181343203: imul rax, r13
    rax = t134;

    // 0x181343207: add rax, qword ptr [rbp - 0x30]
    rax = t135;

    // 0x18134320b: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x181343212: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4997;

    // 0x181343229: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3783;

    // 0x181343230: mov rax, qword ptr [rbp - 0xb8]
    rax = v3286;

    // 0x181343237: sub rax, rsi
    rax = t136;

    // 0x181343244: add r8, rax
    r8 = t137;

    // 0x181343254: imul r8, r13
    r8 = t138;

    // 0x181343258: add rax, r8
    rax = t139;

    // 0x18134326d: or rax, qword ptr [rbp - 0xb0]
    rax = v3400;

    // 0x181343274: or rax, r15
    rax = v5188;

    // 0x181343277: or rax, r9
    rax = v5247;

    // 0x181343284: imul rsi, rax
    rsi = v5413;

    // 0x181343295: imul rax, qword ptr [rbp - 0xa8]
    rax = v3303;

    // 0x1813432a5: mov rax, qword ptr [rbp - 0x40]
    rax = v3316;

    // 0x1813432a9: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3329;

    // 0x1813432b0: sub rax, rsi
    rax = v5444;

    // 0x1813432b7: add rax, rsi
    rax = v5446;

    // 0x1813432c2: mov rax, rbx
    rax = v5091;

    // 0x1813432c5: mov r9, qword ptr [rbp - 0x48]
    r9 = v3260;

    // 0x1813432d9: imul rsi, qword ptr [rbp - 0x18]
    rsi = v5493;

    // 0x1813432f5: sub rbx, r8
    rbx = v5527;

    // 0x181343305: imul rax, qword ptr [rbp - 8]
    rax = v5545;

    // 0x181343310: add rdi, r8
    rdi = v5565;

    // 0x18134334a: add rsi, rax
    rsi = v5626;

    // 0x181343355: add rcx, qword ptr [rbp - 0xc8]
    rcx = t140;

    // 0x18134335c: add rcx, qword ptr [rbp - 0x20]
    rcx = t141;

    // 0x181343360: add rcx, r11
    rcx = t142;

    // 0x181343363: add rcx, r14
    rcx = v5669;

    // 0x181343366: add rcx, r10
    rcx = t143;

    // 0x181343369: add rcx, qword ptr [rbp - 0x28]
    rcx = v5685;

    // 0x181343377: add rax, rcx
    rax = t144;

    // 0x18134337a: add rax, qword ptr [rbp - 0x10]
    rax = t145;

    // 0x181343385: pop rbp
    rbp = v2057;

    // 0x180d8228a: mov rbp, rsp
    rbp = v5732;

    // 0x180d82294: mov rax, qword ptr [r12]
    rax = v5291;

    // 0x180d8229f: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180d822ab: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180d822b4: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180d822c0: mov rax, qword ptr [r12 + 0x78]
    rax = v5281;

    // 0x180d822c9: mov r8, qword ptr [r12 + 0x198]
    r8 = v5591;

    // 0x180d82305: mov rcx, qword ptr [r12 + 0x80]
    rcx = v5360;

    // 0x180d82331: mov r13, qword ptr [r12 + 0xa0]
    r13 = v2055;

    // 0x180d82344: mov r15, rdi
    r15 = v5861;

    // 0x180d8234e: add rax, rdx
    rax = v5933;

    // 0x180d82351: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x180d82360: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180d8236c: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180d8238a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180d82399: mov rcx, qword ptr [r12 + 0x170]
    rcx = v5460;

    // 0x180d823a8: mov ecx, dword ptr [r12 + 0x178]
    rcx = t146;

    // 0x180d823d9: mov rcx, rdx
    rcx = v5962;

    // 0x180d82403: sub r13, rcx
    r13 = t147;

    // 0x180d82406: add rax, r13
    rax = t148;

    // 0x180d82413: add rcx, rax
    rcx = t149;

    // 0x180d82424: mov r9, rsi
    r9 = v6039;

    // 0x180d82427: mov rax, rsi
    rax = v6039;

    // 0x180d8242a: xor rax, r10
    rax = v6139;

    // 0x180d82431: mov rcx, rax
    rcx = v6152;

    // 0x180d82438: mov r8, rax
    r8 = v6152;

    // 0x180d8244f: mov r14, rsi
    r14 = v6039;

    // 0x180d82452: xor r14, rbx
    r14 = v6188;

    // 0x180d82459: mov rcx, r14
    rcx = v6199;

    // 0x180d82460: mov rax, r14
    rax = v6199;

    // 0x180d82499: mov r10, rsi
    r10 = v6039;

    // 0x180d8249c: xor r10, r8
    r10 = v6270;

    // 0x180d824a3: mov rcx, r10
    rcx = v6281;

    // 0x180d824aa: mov rbx, r10
    rbx = v6281;

    // 0x180d824dd: mov r10, r9
    r10 = v6141;

    // 0x180d824e0: xor r10, r8
    r10 = v6344;

    // 0x180d824e7: mov rcx, r10
    rcx = v6355;

    // 0x180d824ee: mov rbx, r10
    rbx = v6355;

    // 0x180d82526: mov rbx, rcx
    rbx = v6427;

    // 0x180d82529: mov rsi, rcx
    rsi = v6427;

    // 0x180d8252c: xor rbx, r10
    rbx = v6429;

    // 0x180d82533: mov rcx, rbx
    rcx = v6442;

    // 0x180d8253a: mov r8, rbx
    r8 = v6442;

    // 0x180d82551: mov r14, rsi
    r14 = v6433;

    // 0x180d82554: xor r14, rbx
    r14 = v6478;

    // 0x180d8255b: mov rcx, r14
    rcx = v6489;

    // 0x180d82562: mov r15, r14
    r15 = v6489;

    // 0x180d82596: mov r14, rsi
    r14 = v6433;

    // 0x180d82599: xor r14, r10
    r14 = v6559;

    // 0x180d825a0: mov rcx, r14
    rcx = v6570;

    // 0x180d825a7: mov r15, r14
    r15 = v6570;

    // 0x180d825d6: mov r15, rsi
    r15 = v6433;

    // 0x180d825d9: xor r15, r14
    r15 = v6629;

    // 0x180d825e0: mov rcx, r15
    rcx = v6640;

    // 0x180d825ee: mov r12, r15
    r12 = v6640;

    // 0x180d82648: mov r10, rcx
    r10 = v6808;

    // 0x180d8264b: mov rdx, rcx
    rdx = v6808;

    // 0x180d8264e: xor r10, rax
    r10 = v6810;

    // 0x180d82655: mov rcx, r10
    rcx = v6823;

    // 0x180d8265c: mov rbx, r10
    rbx = v6823;

    // 0x180d82673: mov r15, rdx
    r15 = v6814;

    // 0x180d82676: xor r15, r10
    r15 = v6859;

    // 0x180d8267d: mov rcx, r15
    rcx = v6870;

    // 0x180d82684: mov r14, r15
    r14 = v6870;

    // 0x180d826a6: mov r15, rdx
    r15 = v6814;

    // 0x180d826ad: xor r15, rax
    r15 = v6921;

    // 0x180d826b4: mov rcx, r15
    rcx = v6943;

    // 0x180d826bb: mov r12, r15
    r12 = v6943;

    // 0x180d826d2: mov rdi, rcx
    rdi = v6974;

    // 0x180d8270e: mov r15, rdx
    r15 = v6814;

    // 0x180d82711: xor r15, r14
    r15 = v7057;

    // 0x180d82718: mov rcx, r15
    rcx = v7068;

    // 0x180d8271f: mov r12, r15
    r12 = v7068;

    // 0x180d8274a: mov rdi, rcx
    rdi = v7128;

    // 0x180d8275f: add rax, r13
    rax = t150;

    // 0x180d8276c: add r13, rax
    r13 = t151;

    // 0x180d82779: mov rdx, rsi
    rdx = v6433;

    // 0x180d8277c: mov rax, rsi
    rax = v6433;

    // 0x180d8277f: xor rax, r12
    rax = v7175;

    // 0x180d82786: mov rcx, rax
    rcx = v7188;

    // 0x180d8278d: mov r15, rax
    r15 = v7188;

    // 0x180d827a4: mov rax, rdx
    rax = v7177;

    // 0x180d827a7: mov r14, rdx
    r14 = v7177;

    // 0x180d827aa: xor rax, rsi
    rax = v7224;

    // 0x180d827b1: mov rcx, rax
    rcx = v7237;

    // 0x180d827b8: mov rdx, rax
    rdx = v7237;

    // 0x180d827cd: mov rax, qword ptr [rbp - 0x10]
    rax = v6120;

    // 0x180d827f7: mov rsi, r14
    rsi = v7228;

    // 0x180d827fe: xor rsi, rax
    rsi = v7317;

    // 0x180d82805: mov rcx, rsi
    rcx = v7339;

    // 0x180d8280c: mov r15, rsi
    r15 = v7339;

    // 0x180d8283b: mov rax, r14
    rax = v7228;

    // 0x180d8283e: xor rax, rdi
    rax = v7398;

    // 0x180d82845: mov rcx, rax
    rcx = v7409;

    // 0x180d8284c: mov rsi, rax
    rsi = v7409;

    // 0x180d8287e: mov rsi, r9
    rsi = v6141;

    // 0x180d82881: xor rsi, rdx
    rsi = v7475;

    // 0x180d82888: mov rcx, rsi
    rcx = v7486;

    // 0x180d8288f: mov rax, rsi
    rax = v7486;

    // 0x180d82899: mov ecx, dword ptr [rbp - 0x30]
    rcx = t146;

    // 0x180d828b8: mov rsi, r9
    rsi = v6141;

    // 0x180d828bb: mov r8, r9
    r8 = v6141;

    // 0x180d828be: xor rsi, rdx
    rsi = v7537;

    // 0x180d828c5: mov rcx, rsi
    rcx = v7550;

    // 0x180d828cc: mov rdi, rsi
    rdi = v7550;

    // 0x180d828fe: mov rsi, r8
    rsi = v7541;

    // 0x180d82901: xor rsi, rdx
    rsi = v7606;

    // 0x180d82908: mov rcx, rsi
    rcx = v7628;

    // 0x180d8290f: mov r11, rsi
    r11 = v7628;

    // 0x180d8292d: mov rsi, r8
    rsi = v7541;

    // 0x180d82930: xor rsi, rdx
    rsi = v7675;

    // 0x180d82937: mov rcx, rsi
    rcx = v7686;

    // 0x180d8293e: mov rdi, rsi
    rdi = v7686;

    // 0x180d82955: or rcx, r9
    rcx = v7599;

    // 0x180d82974: or rax, rcx
    rax = v7724;

    // 0x180d829bb: mov r15, rcx
    r15 = v7870;

    // 0x180d829be: mov rdi, rcx
    rdi = v7870;

    // 0x180d829c1: xor r15, rax
    r15 = v7872;

    // 0x180d829c8: mov rcx, r15
    rcx = v7885;

    // 0x180d829cf: mov r9, r15
    r9 = v7885;

    // 0x180d829e3: mov rsi, rdi
    rsi = v7876;

    // 0x180d829e6: xor rsi, rdx
    rsi = v7914;

    // 0x180d829ed: mov rcx, rsi
    rcx = v7925;

    // 0x180d829f4: mov r8, rsi
    r8 = v7925;

    // 0x180d82a0f: mov r11, r8
    r11 = v7972;

    // 0x180d82a29: mov r8, rdi
    r8 = v7876;

    // 0x180d82a33: mov rsi, rdi
    rsi = v7876;

    // 0x180d82a36: xor rsi, rdx
    rsi = v7994;

    // 0x180d82a3d: mov rcx, rsi
    rcx = v8018;

    // 0x180d82a44: mov rdi, rsi
    rdi = v8018;

    // 0x180d82a76: mov rsi, r8
    rsi = v7996;

    // 0x180d82a79: xor rsi, rdx
    rsi = v8085;

    // 0x180d82a80: mov rcx, rsi
    rcx = v8096;

    // 0x180d82a87: mov rdi, rsi
    rdi = v8096;

    // 0x180d82ad2: mov rax, qword ptr [rbp - 0x10]
    rax = v7283;

    // 0x180d82ad6: sub r13, rax
    r13 = v8236;

    // 0x180d82ae0: add rax, r11
    rax = v8250;

    // 0x180d82af8: mov rdx, r8
    rdx = v8264;

    // 0x180d82afb: xor rdx, rax
    rdx = v8266;

    // 0x180d82b02: mov rcx, rdx
    rcx = v8277;

    // 0x180d82b09: mov rdi, rdx
    rdi = v8277;

    // 0x180d82b24: mov rdx, r8
    rdx = v8264;

    // 0x180d82b27: xor rdx, rax
    rdx = v8317;

    // 0x180d82b2e: mov rcx, rdx
    rcx = v8328;

    // 0x180d82b35: mov rsi, rdx
    rsi = v8328;

    // 0x180d82b60: mov rdx, r8
    rdx = v8264;

    // 0x180d82b63: xor rdx, rax
    rdx = v8384;

    // 0x180d82b6a: mov rcx, rdx
    rcx = v8395;

    // 0x180d82b71: mov rsi, rdx
    rsi = v8395;

    // 0x180d82b9c: mov r13, qword ptr [rbp - 0x18]
    r13 = v5819;

    // 0x180d82ba7: mov rax, r11
    rax = v8462;

    // 0x180d82bbd: or rcx, r9
    rcx = v8377;

    // 0x180d82bce: mov rsi, r8
    rsi = v8264;

    // 0x180d82bd1: xor rsi, rdx
    rsi = v8506;

    // 0x180d82bd8: mov rcx, rsi
    rcx = v8517;

    // 0x180d82bdf: mov r9, rsi
    r9 = v8517;

    // 0x180d82c18: or rcx, qword ptr [rbp - 0xd8]
    rcx = v8604;

    // 0x180d82c22: imul rcx, rax
    rcx = v8482;

    // 0x180d82c26: mov r12, rcx
    r12 = v8631;

    // 0x180d82c39: mov r15, rax
    r15 = v8639;

    // 0x180d82c5a: mov rdx, r8
    rdx = v8264;

    // 0x180d82c5d: xor rdx, rax
    rdx = v8677;

    // 0x180d82c64: mov rcx, rdx
    rcx = v8688;

    // 0x180d82c6b: mov rsi, rdx
    rsi = v8688;

    // 0x180d82c82: mov r10, r8
    r10 = v8264;

    // 0x180d82c85: xor r10, rdx
    r10 = v8724;

    // 0x180d82c8c: mov rcx, r10
    rcx = v8735;

    // 0x180d82c93: mov r9, r10
    r9 = v8735;

    // 0x180d82cb5: mov rdx, r8
    rdx = v8264;

    // 0x180d82cbc: xor rdx, rax
    rdx = v8786;

    // 0x180d82cc3: mov rcx, rdx
    rcx = v8808;

    // 0x180d82cca: mov r10, rdx
    r10 = v8808;

    // 0x180d82cf8: mov rax, r15
    rax = v8654;

    // 0x180d82cfb: mov r15, r14
    r15 = v8455;

    // 0x180d82d0b: or rdx, rcx
    rdx = v8839;

    // 0x180d82d1c: xor r8, rdx
    r8 = v8912;

    // 0x180d82d23: mov rcx, r8
    rcx = v8921;

    // 0x180d82d2a: mov r14, r8
    r14 = v8921;

    // 0x180d82d53: mov r10, qword ptr [rbp - 0x40]
    r10 = v8205;

    // 0x180d82d5b: or r10, rdx
    r10 = v8996;

    // 0x180d82d5e: imul r10, rdi
    r10 = v8669;

    // 0x180d82dad: mov r14, qword ptr [rbp - 0x38]
    r14 = v5861;

    // 0x180d82db5: add rcx, rdx
    rcx = v9083;

    // 0x180d82dc9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6814;

    // 0x180d82dcd: xor rdx, rax
    rdx = v9106;

    // 0x180d82dd4: mov rcx, rdx
    rcx = v9117;

    // 0x180d82ddb: mov rsi, rdx
    rsi = v9117;

    // 0x180d82de2: shr rsi, cl
    rsi = v9132;

    // 0x180d82df9: mov r13, qword ptr [rbp - 0xa8]
    r13 = v7541;

    // 0x180d82e00: mov rdi, r13
    rdi = v9166;

    // 0x180d82e03: xor rdi, rdx
    rdi = v9164;

    // 0x180d82e0a: mov rcx, rdi
    rcx = v9177;

    // 0x180d82e11: mov r8, rdi
    r8 = v9177;

    // 0x180d82e39: mov rdi, r13
    rdi = v9166;

    // 0x180d82e3c: xor rdi, rdx
    rdi = v9227;

    // 0x180d82e43: mov rcx, rdi
    rcx = v9238;

    // 0x180d82e4a: mov rsi, rdi
    rsi = v9238;

    // 0x180d82e75: mov r8, r13
    r8 = v9166;

    // 0x180d82e78: xor r8, rdx
    r8 = v9294;

    // 0x180d82e7f: mov rcx, r8
    rcx = v9305;

    // 0x180d82e86: mov r9, r8
    r9 = v9305;

    // 0x180d82ea7: mov r9, rcx
    r9 = v9354;

    // 0x180d82ead: mov rdx, r12
    rdx = v8635;

    // 0x180d82ebe: mov r12, r14
    r12 = v9081;

    // 0x180d82f01: mov rdi, r13
    rdi = v9166;

    // 0x180d82f04: xor rdi, rdx
    rdi = v9477;

    // 0x180d82f0b: mov rcx, rdi
    rcx = v9488;

    // 0x180d82f12: mov r8, rdi
    r8 = v9488;

    // 0x180d82f44: mov r11, rcx
    r11 = v9559;

    // 0x180d82f55: xor r13, rdx
    r13 = v9579;

    // 0x180d82f5c: mov rcx, r13
    rcx = v9588;

    // 0x180d82f63: mov rdi, r13
    rdi = v9588;

    // 0x180d82f7e: mov rcx, rdi
    rcx = v9628;

    // 0x180d82f81: sub rcx, rax
    rcx = v9646;

    // 0x180d82fbc: mov r10, rdx
    r10 = v9710;

    // 0x180d82fbf: xor r10, r9
    r10 = v9717;

    // 0x180d82fc6: mov rcx, r10
    rcx = v9728;

    // 0x180d82fcd: mov r8, r10
    r8 = v9728;

    // 0x180d82fe1: mov r14, rdx
    r14 = v9710;

    // 0x180d82fe4: xor r14, rbx
    r14 = v9757;

    // 0x180d82feb: mov rcx, r14
    rcx = v9768;

    // 0x180d82ff2: mov rsi, r14
    rsi = v9768;

    // 0x180d83024: mov r10, rdx
    r10 = v9710;

    // 0x180d83027: xor r10, r8
    r10 = v9835;

    // 0x180d8302e: mov rcx, r10
    rcx = v9846;

    // 0x180d83035: mov rbx, r10
    rbx = v9846;

    // 0x180d8303c: shr rbx, cl
    rbx = v9861;

    // 0x180d8306c: mov r9, rdx
    r9 = v9710;

    // 0x180d8306f: xor r9, r8
    r9 = v9922;

    // 0x180d83076: mov rcx, r9
    rcx = v9933;

    // 0x180d8307d: mov r10, r9
    r10 = v9933;

    // 0x180d830a8: mov rdi, rcx
    rdi = v9994;

    // 0x180d830b9: xor rdx, r9
    rdx = v10014;

    // 0x180d830c0: mov rcx, rdx
    rcx = v10023;

    // 0x180d830c7: mov r8, rdx
    r8 = v10023;

    // 0x180d830db: add r15, rax
    r15 = v9446;

    // 0x180d830de: sub r8, r15
    r8 = v10063;

    // 0x180d830eb: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6014;

    // 0x180d830f2: mov rdx, rsi
    rdx = v10088;

    // 0x180d830f5: xor rdx, rax
    rdx = v10086;

    // 0x180d830fc: mov rcx, rdx
    rcx = v10099;

    // 0x180d83103: mov r9, rdx
    r9 = v10099;

    // 0x180d8312b: mov rdx, rsi
    rdx = v10088;

    // 0x180d8312e: xor rdx, rax
    rdx = v10149;

    // 0x180d83135: mov rcx, rdx
    rcx = v10160;

    // 0x180d8313c: mov r10, rdx
    r10 = v10160;

    // 0x180d83143: shr r10, cl
    r10 = v10175;

    // 0x180d83151: mov rax, r12
    rax = v9396;

    // 0x180d83164: mov r12, r11
    r12 = v10200;

    // 0x180d83171: sub r13, rdx
    r13 = v10230;

    // 0x180d831a7: mov rbx, rsi
    rbx = v10088;

    // 0x180d831aa: xor rbx, r9
    rbx = v10293;

    // 0x180d831b1: mov rcx, rbx
    rcx = v10304;

    // 0x180d831b8: mov r14, rbx
    r14 = v10304;

    // 0x180d831cc: mov rbx, rax
    rbx = v10204;

    // 0x180d831f7: mov rdx, rsi
    rdx = v10088;

    // 0x180d831fa: xor rdx, r14
    rdx = v10389;

    // 0x180d83201: mov rcx, rdx
    rcx = v10400;

    // 0x180d83208: mov rax, rdx
    rax = v10400;

    // 0x180d83237: mov r11, rax
    r11 = v10467;

    // 0x180d83248: mov rdx, rsi
    rdx = v10088;

    // 0x180d8324b: xor rdx, rax
    rdx = v10487;

    // 0x180d83252: mov rcx, rdx
    rcx = v10498;

    // 0x180d83259: mov r8, rdx
    r8 = v10498;

    // 0x180d83274: sub r8, r15
    r8 = v10538;

    // 0x180d83277: sub r8, r12
    r8 = v10556;

    // 0x180d8327a: sub r8, r13
    r8 = v10564;

    // 0x180d83294: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7876;

    // 0x180d8329b: xor rdx, rax
    rdx = v10590;

    // 0x180d832a2: mov rcx, rdx
    rcx = v10601;

    // 0x180d832a9: mov r9, rdx
    r9 = v10601;

    // 0x180d832ec: sub r9, r15
    r9 = v10641;

    // 0x180d832ef: sub r9, r12
    r9 = v10703;

    // 0x180d832f2: mov rdi, r12
    rdi = v10228;

    // 0x180d832f5: sub r9, r13
    r9 = v10711;

    // 0x180d832f8: sub r9, r10
    r9 = v10721;

    // 0x180d83305: mov rdx, rsi
    rdx = v10692;

    // 0x180d83308: xor rdx, rax
    rdx = v10737;

    // 0x180d8330f: mov rcx, rdx
    rcx = v10748;

    // 0x180d83316: mov r12, rdx
    r12 = v10748;

    // 0x180d8333e: mov rdx, rsi
    rdx = v10692;

    // 0x180d83341: xor rdx, rax
    rdx = v10798;

    // 0x180d83348: mov rcx, rdx
    rcx = v10809;

    // 0x180d8334f: mov r15, rdx
    r15 = v10809;

    // 0x180d83360: mov rax, qword ptr [rbp - 0x30]
    rax = v8218;

    // 0x180d8338f: mov r12, rsi
    r12 = v10692;

    // 0x180d83392: xor r12, rax
    r12 = v10899;

    // 0x180d83399: mov rcx, r12
    rcx = v10910;

    // 0x180d833a0: mov rdx, r12
    rdx = v10910;

    // 0x180d833d5: mov r8, rsi
    r8 = v10692;

    // 0x180d833d8: xor r8, rax
    r8 = v10983;

    // 0x180d833df: mov rcx, r8
    rcx = v10994;

    // 0x180d833e6: mov rdx, r8
    rdx = v10994;

    // 0x180d83415: mov r8, rax
    r8 = v11062;

    // 0x180d83422: xor rsi, rax
    rsi = v11071;

    // 0x180d83429: mov rcx, rsi
    rcx = v11080;

    // 0x180d83430: mov rdx, rsi
    rdx = v11080;

    // 0x180d83444: sub rdx, qword ptr [rbp - 0x120]
    rdx = v11120;

    // 0x180d8344b: sub rdx, rdi
    rdx = v11127;

    // 0x180d8344e: sub rdx, r13
    rdx = v11135;

    // 0x180d83451: sub rdx, r10
    rdx = v11143;

    // 0x180d83454: sub rdx, r11
    rdx = v11151;

    // 0x180d83464: mov rcx, qword ptr [rbp - 0x130]
    rcx = v10215;

    // 0x180d8346b: add rcx, qword ptr [rbp - 0x118]
    rcx = v5754;

    // 0x180d83472: add rcx, r13
    rcx = v11179;

    // 0x180d83475: add rcx, r10
    rcx = v11187;

    // 0x180d83478: add rcx, r11
    rcx = v11195;

    // 0x180d8347b: mov rdx, rcx
    rdx = v11203;

    // 0x180d83488: add rcx, rdx
    rcx = t152;

    // 0x180d8348b: mov r9, r8
    r9 = v11069;

    // 0x180d83499: add rcx, rax
    rcx = v11215;

    // 0x180d834aa: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5780;

    // 0x180d834ae: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5903;

    // 0x180d834b5: sub rsi, rdx
    rsi = t153;

    // 0x180d834c2: mov cl, byte ptr [rbp - 0xb8]
    rcx = t154;

    // 0x180d834c8: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8167;

    // 0x180d834cf: mov r8, qword ptr [rbp - 0x40]
    r8 = v8205;

    // 0x180d834e1: mov rcx, rax
    rcx = v11318;

    // 0x180d834e8: mov rax, qword ptr [rbp - 0x58]
    rax = v9994;

    // 0x180d834ec: or rax, qword ptr [rbp - 0x68]
    rax = v10240;

    // 0x180d834f0: mov r10, rax
    r10 = v11340;

    // 0x180d834fc: mov rax, qword ptr [rbp - 0x148]
    rax = v9537;

    // 0x180d83512: mov rax, qword ptr [rbp - 0xf8]
    rax = v8604;

    // 0x180d83535: imul rax, rsi
    rax = v11270;

    // 0x180d83539: add rax, rdx
    rax = t155;

    // 0x180d8354d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8264;

    // 0x180d83551: mov rsi, rdi
    rsi = v11466;

    // 0x180d83554: xor rsi, rax
    rsi = v11464;

    // 0x180d8355b: mov rcx, rsi
    rcx = v11477;

    // 0x180d83562: mov rdx, rsi
    rdx = v11477;

    // 0x180d83579: xor rdi, rsi
    rdi = v11513;

    // 0x180d83580: mov rcx, rdi
    rcx = v11522;

    // 0x180d83587: mov r8, rdi
    r8 = v11522;

    // 0x180d835c3: mov r8, qword ptr [rbp - 0x18]
    r8 = v5819;

    // 0x180d835ca: mov r13, qword ptr [rbp - 0x50]
    r13 = v5962;

    // 0x180d835d2: mov rax, qword ptr [rbp - 0x20]
    rax = v7228;

    // 0x180d835f3: mov r12, qword ptr [rbp - 0x28]
    r12 = v5806;

    // 0x180d835f7: sub r12, r8
    r12 = t156;

    // 0x180d83601: sub r12, rax
    r12 = v11655;

    // 0x180d83604: lea r11, [r12 + rdi]
    r11 = t157;

    // 0x180d8361e: mov rax, r13
    rax = v11603;

    // 0x180d83625: mov r15, rdx
    r15 = v11584;

    // 0x180d8364c: mov r15, r13
    r15 = v11603;

    // 0x180d8368d: sub rdi, r11
    rdi = v11628;

    // 0x180d83690: mov rax, rdi
    rax = v11886;

    // 0x180d836a0: add rsi, r10
    rsi = v11870;

    // 0x180d836b1: mov r8, qword ptr [rbp - 0x80]
    r8 = v11638;

    // 0x180d836b5: add r11, r8
    r11 = v11940;

    // 0x180d836b8: sub rax, r11
    rax = v11933;

    // 0x180d836be: sub rsi, r8
    rsi = v11923;

    // 0x180d836c6: sub rax, rsi
    rax = v11958;

    // 0x180d836e0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8264;

    // 0x180d836e4: mov r14, rdx
    r14 = v11998;

    // 0x180d836e7: xor r14, r10
    r14 = v11996;

    // 0x180d836ee: mov rcx, r14
    rcx = v12009;

    // 0x180d836f5: mov rax, r14
    rax = v12009;

    // 0x180d836ff: add r12, rdi
    r12 = t158;

    // 0x180d83717: xor rdx, r10
    rdx = v12065;

    // 0x180d8371e: mov rcx, rdx
    rcx = v12074;

    // 0x180d83725: mov r14, rdx
    r14 = v12074;

    // 0x180d83758: mov rax, r12
    rax = v12038;

    // 0x180d8375b: sub rax, rsi
    rax = v12144;

    // 0x180d8375e: sub rax, r9
    rax = v12146;

    // 0x180d8376a: sub rdi, r8
    rdi = v12046;

    // 0x180d8376d: sub rdi, rsi
    rdi = v12177;

    // 0x180d83770: sub rdi, r9
    rdi = v12185;

    // 0x180d83773: sub rdi, rax
    rdi = v12193;

    // 0x180d83780: mov r12, r13
    r12 = v11603;

    // 0x180d8378c: mov rax, r12
    rax = v12215;

    // 0x180d83799: mov r15, rdx
    r15 = v12132;

    // 0x180d837ba: mov rax, r12
    rax = v12215;

    // 0x180d83800: add rcx, rax
    rcx = v12390;

    // 0x180d83803: sub rcx, qword ptr [rbp - 0x80]
    rcx = v12407;

    // 0x180d83807: add r11, qword ptr [rbp - 0xa0]
    r11 = v11605;

    // 0x180d8380e: sub rcx, rsi
    rcx = v12415;

    // 0x180d83811: add r11, rsi
    r11 = v12423;

    // 0x180d83814: sub rcx, r9
    rcx = v12431;

    // 0x180d83817: add r11, r9
    r11 = v12439;

    // 0x180d8381a: mov rax, qword ptr [rbp - 0x28]
    rax = v12162;

    // 0x180d8381e: sub rcx, rax
    rcx = v12447;

    // 0x180d83821: add r11, rax
    r11 = v12455;

    // 0x180d83824: sub rcx, rdi
    rcx = v12465;

    // 0x180d83827: add r11, rdi
    r11 = v12473;

    // 0x180d83837: mov r9, qword ptr [rbp - 0x88]
    r9 = v11069;

    // 0x180d83842: add rax, rcx
    rax = v12499;

    // 0x180d83849: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9408;

    // 0x180d83850: mov r8, qword ptr [rbp - 0x180]
    r8 = v5949;

    // 0x180d83857: sub rcx, r8
    rcx = t159;

    // 0x180d8385f: lea rdx, [r8 + rcx]
    rdx = v12534;

    // 0x180d83863: mov rdi, qword ptr [rbp - 0x188]
    rdi = v5863;

    // 0x180d8386a: sub rdi, rdx
    rdi = t160;

    // 0x180d8386d: mov r15, qword ptr [rbp - 0x70]
    r15 = v9559;

    // 0x180d8387c: mov r10, qword ptr [rbp - 0xb0]
    r10 = v11340;

    // 0x180d83887: sub rdi, r15
    rdi = v12552;

    // 0x180d8388a: sub rdi, r10
    rdi = v12582;

    // 0x180d8388d: sub r12, rdx
    r12 = t161;

    // 0x180d83890: add r12, qword ptr [rbp - 0x160]
    r12 = t162;

    // 0x180d8389c: sub r12, r15
    r12 = v12606;

    // 0x180d8389f: sub r12, rdi
    r12 = v12618;

    // 0x180d838a2: sub r12, r10
    r12 = v12626;

    // 0x180d838af: add rdx, r12
    rdx = t163;

    // 0x180d838b2: sub rax, r10
    rax = v12568;

    // 0x180d838b5: sub rax, rdi
    rax = v12652;

    // 0x180d838b8: add r15, r8
    r15 = v12534;

    // 0x180d838bb: add r15, rcx
    r15 = v12668;

    // 0x180d838be: add r15, r10
    r15 = v12676;

    // 0x180d838c1: add r15, rdi
    r15 = v12684;

    // 0x180d838c9: sub rax, rdx
    rax = v12660;

    // 0x180d838cc: add r15, rdx
    r15 = v12692;

    // 0x180d838d3: add r15, rax
    r15 = v12712;

    // 0x180d838d6: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5988;

    // 0x180d838df: mov r13, qword ptr [rbp - 0x108]
    r13 = v5767;

    // 0x180d838e6: and eax, r13d
    rax = t164;

    // 0x180d838e9: add eax, eax
    rax = t165;

    // 0x180d838eb: lea edx, [rcx + r13]
    rdx = t166;

    // 0x180d838ef: mov r12, rcx
    r12 = v12732;

    // 0x180d838f2: mov ecx, edx
    rcx = t166;

    // 0x180d838f7: sub ecx, eax
    rcx = t167;

    // 0x180d838f9: mov r8, rcx
    r8 = v12770;

    // 0x180d83900: mov r9, r12
    r9 = v12758;

    // 0x180d83907: mov rax, r13
    rax = v12736;

    // 0x180d8390a: shr rax, 0x17
    rax = t168;

    // 0x180d8390e: and r9d, eax
    r9 = t169;

    // 0x180d83911: mov eax, r13d
    rax = t170;

    // 0x180d83919: and eax, esi
    rax = t171;

    // 0x180d8391b: and edx, esi
    rdx = t172;

    // 0x180d8391d: and r8d, esi
    r8 = t173;

    // 0x180d83920: mov rcx, r13
    rcx = v12736;

    // 0x180d83923: shr rcx, 0x18
    rcx = t174;

    // 0x180d83927: mov r11, r12
    r11 = v12758;

    // 0x180d8392e: lea r10d, [r11 + rcx]
    r10 = t175;

    // 0x180d83932: and ecx, esi
    rcx = t176;

    // 0x180d83938: seta dil
    rdi = t177;

    // 0x180d83942: seta r14b
    r14 = t178;

    // 0x180d83946: add r10d, edi
    r10 = t179;

    // 0x180d83949: mov ebx, r10d
    rbx = t179;

    // 0x180d83951: and ebx, eax
    rbx = t180;

    // 0x180d83953: sub r10d, r9d
    r10 = t181;

    // 0x180d83956: sub r10d, r14d
    r10 = t182;

    // 0x180d83959: and eax, r10d
    rax = t183;

    // 0x180d8395f: shl r10, 0x18
    r10 = t184;

    // 0x180d83963: or r8, r10
    r8 = t185;

    // 0x180d83966: mov r10, r13
    r10 = v12736;

    // 0x180d83969: mov rax, r13
    rax = v12736;

    // 0x180d8396c: shr rax, 0x2f
    rax = t186;

    // 0x180d83970: mov rsi, r12
    rsi = v12758;

    // 0x180d83979: shr r10, 0x30
    r10 = t187;

    // 0x180d8397d: mov rax, r12
    rax = v12758;

    // 0x180d83988: seta dl
    rdx = t188;

    // 0x180d8398b: mov rcx, qword ptr [rbp - 0x168]
    rcx = v9087;

    // 0x180d83992: mov r12, qword ptr [rbp - 0x158]
    r12 = v9381;

    // 0x180d83999: mov r13, qword ptr [rbp - 0x150]
    r13 = v9427;

    // 0x180d839a4: add r11d, edi
    r11 = t189;

    // 0x180d839b0: sete cl
    rcx = t190;

    // 0x180d839b3: and ecx, edi
    rcx = t191;

    // 0x180d839b5: or ecx, edx
    rcx = t192;

    // 0x180d839bc: seta dl
    rdx = t193;

    // 0x180d839bf: add r9d, r14d
    r9 = t194;

    // 0x180d839c2: neg r9d
    r9 = t195;

    // 0x180d839ce: sete dil
    rdi = t196;

    // 0x180d839d2: and edi, r14d
    rdi = t197;

    // 0x180d839d5: or edi, edx
    rdi = t198;

    // 0x180d839d7: add edi, esi
    rdi = t198;

    // 0x180d839d9: add eax, r10d
    rax = t199;

    // 0x180d839dc: add eax, ecx
    rax = t200;

    // 0x180d839de: sub eax, edi
    rax = t201;

    // 0x180d839ea: and r8, rcx
    r8 = t202;

    // 0x180d839ed: shl rax, 0x30
    rax = t203;

    // 0x180d839f1: sub r8, qword ptr [rbp - 0x110]
    r8 = t204;

    // 0x180d839f8: add r8, rax
    r8 = t205;

    // 0x180d839fb: mov r13, qword ptr [rbp - 0x58]
    r13 = v9994;

    // 0x180d839ff: mov rax, qword ptr [rbp - 0x38]
    rax = v11400;

    // 0x180d83a06: imul rax, r8
    rax = v13221;

    // 0x180d83a0e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5988;

    // 0x180d83a15: mov r8, rcx
    r8 = v13255;

    // 0x180d83a1c: mov r10, qword ptr [rbp - 0x108]
    r10 = v5767;

    // 0x180d83a23: mov rax, r10
    rax = v13266;

    // 0x180d83a26: shr rax, 0x1c
    rax = t206;

    // 0x180d83a2a: and r8d, eax
    r8 = t207;

    // 0x180d83a36: mov r9d, dword ptr [rbp - 0x28]
    r9 = t166;

    // 0x180d83a3a: and r9d, esi
    r9 = t208;

    // 0x180d83a3d: mov r11, qword ptr [rbp - 0x18]
    r11 = v12770;

    // 0x180d83a41: and r11d, esi
    r11 = t209;

    // 0x180d83a44: mov rax, rcx
    rax = v13255;

    // 0x180d83a47: mov rdi, rcx
    rdi = v13255;

    // 0x180d83a5a: mov rsi, r10
    rsi = v13266;

    // 0x180d83a5d: mov rcx, r10
    rcx = v13266;

    // 0x180d83a60: shr rsi, 0x1d
    rsi = t210;

    // 0x180d83a64: add eax, esi
    rax = t211;

    // 0x180d83a6b: mov edx, r9d
    rdx = t208;

    // 0x180d83a6e: seta bl
    rbx = t212;

    // 0x180d83a77: seta r9b
    r9 = t213;

    // 0x180d83a7b: add eax, ebx
    rax = t214;

    // 0x180d83a7d: mov edx, eax
    rdx = t214;

    // 0x180d83a7f: and edx, r12d
    rdx = t215;

    // 0x180d83a82: sub eax, r8d
    rax = t216;

    // 0x180d83a85: sub eax, r9d
    rax = t217;

    // 0x180d83a88: and r12d, eax
    r12 = t218;

    // 0x180d83a8b: shl rax, 0x1d
    rax = t219;

    // 0x180d83a8f: or r11, rax
    r11 = t220;

    // 0x180d83a92: mov r10, rdi
    r10 = v13318;

    // 0x180d83a99: mov rax, rcx
    rax = v13340;

    // 0x180d83a9c: shr rcx, 0x39
    rcx = t221;

    // 0x180d83aa6: shr rax, 0x3a
    rax = t222;

    // 0x180d83aad: seta cl
    rcx = t223;

    // 0x180d83ab0: add esi, ebx
    rsi = t224;

    // 0x180d83ab8: sete sil
    rsi = t225;

    // 0x180d83abc: and bl, sil
    rbx = t226;

    // 0x180d83abf: or bl, cl
    rbx = t227;

    // 0x180d83ac4: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5289;

    // 0x180d83acb: mov rdx, qword ptr [rbp - 0x90]
    rdx = v11240;

    // 0x180d83ad5: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v11445;

    // 0x180d83ae0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12513;

    // 0x180d83aef: seta cl
    rcx = t228;

    // 0x180d83af2: add r8d, r9d
    r8 = t229;

    // 0x180d83af5: neg r8d
    r8 = t230;

    // 0x180d83aff: sete dl
    rdx = t231;

    // 0x180d83b02: and r9b, dl
    r9 = t232;

    // 0x180d83b05: or r9b, cl
    r9 = t233;

    // 0x180d83b08: add r9b, dil
    r9 = t233;

    // 0x180d83b0b: add al, r10b
    rax = v13485;

    // 0x180d83b0e: add al, bl
    rax = t234;

    // 0x180d83b10: sub al, r9b
    rax = t235;

    // 0x180d83b1d: and r11, rdx
    r11 = t236;

    // 0x180d83b20: movzx eax, al
    rax = t237;

    // 0x180d83b23: shl rax, 0x3a
    rax = t238;

    // 0x180d83b27: or r11, rax
    r11 = t239;

    // 0x180d83b2a: mov rdi, r11
    rdi = v13689;

    // 0x180d83b31: mov r8, qword ptr [rbp - 0xe0]
    r8 = v6001;

    // 0x180d83b38: sub r8, qword ptr [rbp - 0x50]
    r8 = t240;

    // 0x180d83b3c: sub r8, qword ptr [rbp - 0x170]
    r8 = t241;

    // 0x180d83b4d: add r8, rax
    r8 = t242;

    // 0x180d83b50: mov r11, r8
    r11 = v13729;

    // 0x180d83b65: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6014;

    // 0x180d83b6c: mov rax, rcx
    rax = v13768;

    // 0x180d83b75: sub rax, rcx
    rax = v13772;

    // 0x180d83b7b: add rcx, rax
    rcx = v13779;

    // 0x180d83b7e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11376;

    // 0x180d83b82: or rdx, r13
    rdx = v13797;

    // 0x180d83b89: mov r8, rdx
    r8 = v13806;

    // 0x180d83b90: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7779;

    // 0x180d83b97: add rcx, rax
    rcx = v13779;

    // 0x180d83b9a: mov rbx, qword ptr [rbp - 0x110]
    rbx = v5975;

    // 0x180d83ba1: sub rdi, rbx
    rdi = t243;

    // 0x180d83ba4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v13240;

    // 0x180d83ba8: sub rdi, rsi
    rdi = t244;

    // 0x180d83bab: mov rax, rdi
    rax = v13845;

    // 0x180d83bae: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10240;

    // 0x180d83bb6: mov r15, rax
    r15 = v13857;

    // 0x180d83bbd: mov rax, qword ptr [rbp - 0x48]
    rax = v11318;

    // 0x180d83bc7: sub rcx, r8
    rcx = v13825;

    // 0x180d83bd9: mov rcx, rdx
    rcx = v13855;

    // 0x180d83bf5: add r9, rdx
    r9 = v13936;

    // 0x180d83bf8: mov r8, qword ptr [rbp - 0x70]
    r8 = v9559;

    // 0x180d83c00: sub rdx, r9
    rdx = v13932;

    // 0x180d83c03: mov rax, rdx
    rax = v13952;

    // 0x180d83c0e: sub rdx, rax
    rdx = v13952;

    // 0x180d83c1b: add rax, rdx
    rax = v13985;

    // 0x180d83c22: mov r12, rax
    r12 = v13995;

    // 0x180d83c29: mov r14, qword ptr [rbp - 0x60]
    r14 = v10467;

    // 0x180d83c2d: or rcx, r14
    rcx = v14012;

    // 0x180d83c30: or rcx, r8
    rcx = v13946;

    // 0x180d83c33: or rcx, qword ptr [rbp - 0xd8]
    rcx = v7028;

    // 0x180d83c41: or rcx, r13
    rcx = v14035;

    // 0x180d83c44: add rsi, r15
    rsi = v13843;

    // 0x180d83c47: add rbx, rsi
    rbx = t245;

    // 0x180d83c4a: imul rcx, r11
    rcx = v13737;

    // 0x180d83c4e: mov r13, qword ptr [rbp - 0x178]
    r13 = v9016;

    // 0x180d83c55: sub r13, rcx
    r13 = t246;

    // 0x180d83c58: mov rax, qword ptr [rbp - 0x30]
    rax = v10851;

    // 0x180d83c60: mov r15, qword ptr [rbp - 0x88]
    r15 = v11069;

    // 0x180d83c67: mov r8, r15
    r8 = v14085;

    // 0x180d83c6a: or r8, rax
    r8 = v14079;

    // 0x180d83c6d: sub rdx, r12
    rdx = v13977;

    // 0x180d83c7a: add r10, rdx
    r10 = v14104;

    // 0x180d83c81: mov r11, r14
    r11 = v14012;

    // 0x180d83c84: sub rdx, r10
    rdx = v14096;

    // 0x180d83c91: add r12, rdx
    r12 = v14128;

    // 0x180d83c98: or rax, r14
    rax = v14012;

    // 0x180d83c9b: neg rsi
    rsi = t247;

    // 0x180d83ca2: sub rdi, qword ptr [rbp - 0x20]
    rdi = v13845;

    // 0x180d83ca6: mov rax, rbx
    rax = v14057;

    // 0x180d83ca9: add rax, rsi
    rax = v14169;

    // 0x180d83cac: sub rdi, rsi
    rdi = v14161;

    // 0x180d83cb3: add rdi, rax
    rdi = v14171;

    // 0x180d83cb6: mov r14, qword ptr [rbp - 0x100]
    r14 = v5289;

    // 0x180d83cc4: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5988;

    // 0x180d83ccb: mov rdi, qword ptr [rbp - 0x18]
    rdi = v13689;

    // 0x180d83ccf: sub rdi, rsi
    rdi = t248;

    // 0x180d83cd2: mov rax, qword ptr [rbp - 0x48]
    rax = v13876;

    // 0x180d83cdd: add rax, rsi
    rax = v14212;

    // 0x180d83ce7: mov rax, qword ptr [rbp - 0xe0]
    rax = v13729;

    // 0x180d83cee: sub rax, rcx
    rax = t249;

    // 0x180d83cf1: add rcx, qword ptr [rbp - 0xf0]
    rcx = t250;

    // 0x180d83cf8: sub rax, r13
    rax = v14258;

    // 0x180d83cfb: add rcx, r13
    rcx = v14266;

    // 0x180d83d02: add rcx, rax
    rcx = v14282;

    // 0x180d83d0c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v13806;

    // 0x180d83d10: mov rdi, qword ptr [rbp - 0x50]
    rdi = v13913;

    // 0x180d83d14: add rsi, rdi
    rsi = v14315;

    // 0x180d83d17: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6014;

    // 0x180d83d1e: add rcx, rsi
    rcx = v14317;

    // 0x180d83d28: mov rax, qword ptr [rbp - 0xc8]
    rax = v13894;

    // 0x180d83d2f: sub rax, rdi
    rax = v14347;

    // 0x180d83d32: add rcx, rsi
    rcx = v14343;

    // 0x180d83d35: sub rax, rsi
    rax = v14349;

    // 0x180d83d3c: add rax, rcx
    rax = v14357;

    // 0x180d83d50: add rax, qword ptr [rbp - 0x118]
    rax = t251;

    // 0x180d83d57: add rax, qword ptr [rbp - 0xa8]
    rax = t252;

    // 0x180d83d74: sub rdx, r12
    rdx = v14120;

    // 0x180d83d81: add rdx, rcx
    rdx = v14439;

    // 0x180d83d88: add rax, qword ptr [rbp - 0x190]
    rax = v5793;

    // 0x180d83d8f: add rax, r9
    rax = v14453;

    // 0x180d83d92: add rax, qword ptr [rbp - 0x10]
    rax = v14461;

    // 0x180d83d96: add rax, qword ptr [rbp - 0x28]
    rax = v14469;

    // 0x180d83d9a: add rax, r10
    rax = v14477;

    // 0x180d83d9d: add rax, r12
    rax = v14485;

    // 0x180d83da0: add rax, rdx
    rax = v14493;

    // 0x180d83da3: add rax, qword ptr [rbp - 0x90]
    rax = t253;

    // 0x180d83db4: add rcx, rax
    rcx = t254;

    // 0x180d83db7: mov r12, r14
    r12 = v14199;

    // 0x180d83dc1: pop rbp
    rbp = v5727;

    // 0x1803c90df: mov rsp, r12
    rsp = v14527;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13557;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13570;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12724;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14191;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v14237;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14294;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v5429;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14377;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1800cb36b: mov r14, r9
    r14 = v14583;

    // 0x1800cb36e: mov rbx, r8
    rbx = v14561;

    // 0x1800cb371: mov rdi, rdx
    rdi = v14571;

    // 0x1800cb374: mov rsi, rcx
    rsi = v14569;

    // 0x1800cb381: mov rdx, r9
    rdx = v14583;

    // 0x1800cb384: imul rdx, rax
    rdx = t255;

    // 0x1800cb388: mov r12, rdx
    r12 = v14725;

    // 0x1800cb38b: shr r12, 0x20
    r12 = t256;

    // 0x1800cb38f: mov rcx, rdx
    rcx = v14725;

    // 0x1800cb392: shr rcx, 0x3c
    rcx = t257;

    // 0x1800cb396: shr r12, cl
    r12 = t258;

    // 0x1800cb399: xor r12, rdx
    r12 = t259;

    // 0x1800cb39c: imul r12, rax
    r12 = t260;

    // 0x1800cb3a0: xor r12, r9
    r12 = t261;

    // 0x1800cb3ad: imul rax, r12
    rax = t262;

    // 0x1800cb3bb: xor rcx, r9
    rcx = t263;

    // 0x1800cb3be: xor rcx, rax
    rcx = t264;

    // 0x1800cb3cb: imul rax, r12
    rax = t265;

    // 0x1800cb3d9: xor rdx, rax
    rdx = t266;

    // 0x1800cb3e6: imul rax, r12
    rax = t267;

    // 0x1800cb3f1: sub r8, rax
    r8 = t268;

    // 0x1800cb3f4: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t269;
    *(uint8_t*)0x7fff001fee4e = t270;
    *(uint8_t*)0x7fff001fee4d = t271;
    *(uint8_t*)0x7fff001fee4c = t272;
    *(uint8_t*)0x7fff001fee4b = t273;
    *(uint8_t*)0x7fff001fee4a = t274;
    *(uint8_t*)0x7fff001fee49 = t275;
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
    *(uint8_t*)0x7fff001fee7f = t276;
    *(uint8_t*)0x7fff001fee7e = t277;
    *(uint8_t*)0x7fff001fee7d = t278;
    *(uint8_t*)0x7fff001fee7c = t279;
    *(uint8_t*)0x7fff001fee7b = t280;
    *(uint8_t*)0x7fff001fee7a = t281;
    *(uint8_t*)0x7fff001fee79 = t282;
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
    *(uint8_t*)0x7fff001fee27 = t283;
    *(uint8_t*)0x7fff001fee26 = t284;
    *(uint8_t*)0x7fff001fee25 = t285;
    *(uint8_t*)0x7fff001fee24 = t286;
    *(uint8_t*)0x7fff001fee23 = t287;
    *(uint8_t*)0x7fff001fee22 = t288;
    *(uint8_t*)0x7fff001fee21 = t289;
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
    *(uint8_t*)0x7fff001feebf = t290;
    *(uint8_t*)0x7fff001feebe = t291;
    *(uint8_t*)0x7fff001feebd = t292;
    *(uint8_t*)0x7fff001feebc = t293;
    *(uint8_t*)0x7fff001feebb = t294;
    *(uint8_t*)0x7fff001feeba = t295;
    *(uint8_t*)0x7fff001feeb9 = t296;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t297;
    *(uint8_t*)0x7fff001feec6 = t298;
    *(uint8_t*)0x7fff001feec5 = t299;
    *(uint8_t*)0x7fff001feec4 = t300;
    *(uint8_t*)0x7fff001feec3 = t301;
    *(uint8_t*)0x7fff001feec2 = t302;
    *(uint8_t*)0x7fff001feec1 = t303;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t304;
    *(uint8_t*)0x7fff001feee6 = t305;
    *(uint8_t*)0x7fff001feee5 = t306;
    *(uint8_t*)0x7fff001feee4 = t307;
    *(uint8_t*)0x7fff001feee3 = t308;
    *(uint8_t*)0x7fff001feee2 = t309;
    *(uint8_t*)0x7fff001feee1 = t310;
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
    *(uint8_t*)0x7fff001feeff = t311;
    *(uint8_t*)0x7fff001feefe = t312;
    *(uint8_t*)0x7fff001feefd = t313;
    *(uint8_t*)0x7fff001feefc = t314;
    *(uint8_t*)0x7fff001feefb = t315;
    *(uint8_t*)0x7fff001feefa = t316;
    *(uint8_t*)0x7fff001feef9 = t317;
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
    *(uint8_t*)0x7fff001fef0f = t318;
    *(uint8_t*)0x7fff001fef0e = t319;
    *(uint8_t*)0x7fff001fef0d = t320;
    *(uint8_t*)0x7fff001fef0c = t321;
    *(uint8_t*)0x7fff001fef0b = t322;
    *(uint8_t*)0x7fff001fef0a = t323;
    *(uint8_t*)0x7fff001fef09 = t324;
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
    *(uint8_t*)0x7fff001fef37 = t325;
    *(uint8_t*)0x7fff001fef36 = t326;
    *(uint8_t*)0x7fff001fef35 = t327;
    *(uint8_t*)0x7fff001fef34 = t328;
    *(uint8_t*)0x7fff001fef33 = t329;
    *(uint8_t*)0x7fff001fef32 = t330;
    *(uint8_t*)0x7fff001fef31 = t331;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t332;
    *(uint8_t*)0x7fff001fef66 = t333;
    *(uint8_t*)0x7fff001fef65 = t334;
    *(uint8_t*)0x7fff001fef64 = t335;
    *(uint8_t*)0x7fff001fef63 = t336;
    *(uint8_t*)0x7fff001fef62 = t337;
    *(uint8_t*)0x7fff001fef61 = t338;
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
    *(uint8_t*)0x7fff001fef7f = t339;
    *(uint8_t*)0x7fff001fef7e = t340;
    *(uint8_t*)0x7fff001fef7d = t341;
    *(uint8_t*)0x7fff001fef7c = t342;
    *(uint8_t*)0x7fff001fef7b = t343;
    *(uint8_t*)0x7fff001fef7a = t344;
    *(uint8_t*)0x7fff001fef79 = t345;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t346;
    *(uint8_t*)0x7fff001fefbe = t347;
    *(uint8_t*)0x7fff001fefbd = t348;
    *(uint8_t*)0x7fff001fefbc = t349;
    *(uint8_t*)0x7fff001fefbb = t350;
    *(uint8_t*)0x7fff001fefba = t351;
    *(uint8_t*)0x7fff001fefb9 = t352;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803feefd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18006f728: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18006f736: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18006f74b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1813429ae: push rbp
    *(uint8_t*)0x7fff001fee37 = t346;
    *(uint8_t*)0x7fff001fee36 = t347;
    *(uint8_t*)0x7fff001fee35 = t348;
    *(uint8_t*)0x7fff001fee34 = t349;
    *(uint8_t*)0x7fff001fee33 = t350;
    *(uint8_t*)0x7fff001fee32 = t351;
    *(uint8_t*)0x7fff001fee31 = t352;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813429c6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t353;
    *(uint8_t*)0x7fff001fee06 = t354;
    *(uint8_t*)0x7fff001fee05 = t355;
    *(uint8_t*)0x7fff001fee04 = t356;
    *(uint8_t*)0x7fff001fee03 = t357;
    *(uint8_t*)0x7fff001fee02 = t358;
    *(uint8_t*)0x7fff001fee01 = t359;
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x1813429ea: mov dword ptr [rbp - 0x34], edx
    *(uint32_t*)0x7fff001fedfc = 0x5f96b8;

    // 0x181342a01: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xafef849ee715d5c4;

    // 0x181342a07: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2878;

    // 0x181342a8c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3040;

    // 0x181342b08: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t360;
    *(uint8_t*)0x7fff001fed9e = t361;
    *(uint8_t*)0x7fff001fed9d = t362;
    *(uint8_t*)0x7fff001fed9c = t363;
    *(uint8_t*)0x7fff001fed9b = t364;
    *(uint8_t*)0x7fff001fed9a = t365;
    *(uint8_t*)0x7fff001fed99 = t366;
    *(uint64_t*)0x7fff001fed98 = v3185;

    // 0x181342b19: and r10d, edx
    *(bytes<0>*)<sym> = t367;

    // 0x181342b39: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t368;
    *(uint8_t*)0x7fff001fed6e = t369;
    *(uint8_t*)0x7fff001fed6d = t370;
    *(uint8_t*)0x7fff001fed6c = t371;
    *(uint8_t*)0x7fff001fed6b = t372;
    *(uint8_t*)0x7fff001fed6a = t373;
    *(uint8_t*)0x7fff001fed69 = t374;
    *(uint64_t*)0x7fff001fed68 = v3237;

    // 0x181342b4f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3260;

    // 0x181342b58: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t375;
    *(uint8_t*)0x7fff001feda6 = t376;
    *(uint8_t*)0x7fff001feda5 = t377;
    *(uint8_t*)0x7fff001feda4 = t378;
    *(uint8_t*)0x7fff001feda3 = t379;
    *(uint8_t*)0x7fff001feda2 = t380;
    *(uint8_t*)0x7fff001feda1 = t381;
    *(uint64_t*)0x7fff001feda0 = v3273;

    // 0x181342b67: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t382;
    *(uint8_t*)0x7fff001fed7e = t383;
    *(uint8_t*)0x7fff001fed7d = t384;
    *(uint8_t*)0x7fff001fed7c = t385;
    *(uint8_t*)0x7fff001fed7b = t386;
    *(uint8_t*)0x7fff001fed7a = t387;
    *(uint8_t*)0x7fff001fed79 = t388;
    *(uint64_t*)0x7fff001fed78 = v3286;

    // 0x181342b86: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t389;
    *(uint8_t*)0x7fff001fed8e = t390;
    *(uint8_t*)0x7fff001fed8d = t391;
    *(uint8_t*)0x7fff001fed8c = t392;
    *(uint8_t*)0x7fff001fed8b = t393;
    *(uint8_t*)0x7fff001fed8a = t394;
    *(uint8_t*)0x7fff001fed89 = t395;
    *(uint64_t*)0x7fff001fed88 = v3303;

    // 0x181342b95: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3316;

    // 0x181342b9d: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3329;

    // 0x181342bbe: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x16903017fef4a9ca;

    // 0x181342bd1: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x64df8bcde947d03e;

    // 0x181342be4: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x64df8bcde947d03d;

    // 0x181342bed: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v3400;

    // 0x181342c10: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x181342c2f: mov qword ptr [rdi + rdx], r11
    *(uint8_t*)0x7fff001fed5f = t389;
    *(uint8_t*)0x7fff001fed5e = t390;
    *(uint8_t*)0x7fff001fed5d = t391;
    *(uint8_t*)0x7fff001fed5c = t392;
    *(uint8_t*)0x7fff001fed5b = t393;
    *(uint8_t*)0x7fff001fed5a = t394;
    *(uint8_t*)0x7fff001fed59 = t395;
    *(uint64_t*)0x7fff001fed58 = v3303;

    // 0x181342c90: mov qword ptr [rcx + rdi], r11
    *(uint8_t*)0x7fff001fed5f = t396;
    *(uint8_t*)0x7fff001fed5e = t397;
    *(uint8_t*)0x7fff001fed5d = t398;
    *(uint8_t*)0x7fff001fed5c = t399;
    *(uint8_t*)0x7fff001fed5b = t400;
    *(uint8_t*)0x7fff001fed5a = t401;
    *(uint8_t*)0x7fff001fed59 = t402;
    *(uint64_t*)0x7fff001fed58 = v3589;

    // 0x181342d20: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t403;
    *(uint8_t*)0x7fff001fee0e = t404;
    *(uint8_t*)0x7fff001fee0d = t405;
    *(uint8_t*)0x7fff001fee0c = t406;
    *(uint8_t*)0x7fff001fee0b = t407;
    *(uint8_t*)0x7fff001fee0a = t408;
    *(uint8_t*)0x7fff001fee09 = t409;
    *(uint64_t*)0x7fff001fee08 = v3220;

    // 0x181342d3b: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3789;

    // 0x181342d56: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t410;
    *(uint8_t*)0x7fff001fedd6 = t411;
    *(uint8_t*)0x7fff001fedd5 = t412;
    *(uint8_t*)0x7fff001fedd4 = t413;
    *(uint8_t*)0x7fff001fedd3 = t414;
    *(uint8_t*)0x7fff001fedd2 = t415;
    *(uint8_t*)0x7fff001fedd1 = t416;
    *(uint64_t*)0x7fff001fedd0 = v3812;

    // 0x181342d9c: cmp r9, rax
    *(bytes<0>*)<sym> = t417;

    // 0x181342da7: movzx eax, bl
    *(bytes<0>*)<sym> = t418;
    *(bytes<0>*)<sym> = t419;

    // 0x181342daa: and ecx, eax
    *(bytes<0>*)<sym> = t420;

    // 0x181342daf: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t421;
    *(uint8_t*)0x7fff001fedbe = t422;
    *(uint8_t*)0x7fff001fedbd = t423;
    *(uint8_t*)0x7fff001fedbc = t424;
    *(uint8_t*)0x7fff001fedbb = t425;
    *(uint8_t*)0x7fff001fedba = t426;
    *(uint8_t*)0x7fff001fedb9 = t427;
    *(uint64_t*)0x7fff001fedb8 = v3922;

    // 0x181342e9e: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t428;
    *(uint8_t*)0x7fff001fedde = t429;
    *(uint8_t*)0x7fff001feddd = t430;
    *(uint8_t*)0x7fff001feddc = t431;
    *(uint8_t*)0x7fff001feddb = t432;
    *(uint8_t*)0x7fff001fedda = t433;
    *(uint8_t*)0x7fff001fedd9 = t434;
    *(uint64_t*)0x7fff001fedd8 = v4211;

    // 0x181342ea5: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3783;

    // 0x181342ec7: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4268;

    // 0x181342f13: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2aa68fdbce9174e8;

    // 0x181342f4b: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4424;

    // 0x181342f59: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4453;

    // 0x181342fa1: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t435;
    *(uint8_t*)0x7fff001fede6 = t436;
    *(uint8_t*)0x7fff001fede5 = t437;
    *(uint8_t*)0x7fff001fede4 = t438;
    *(uint8_t*)0x7fff001fede3 = t439;
    *(uint8_t*)0x7fff001fede2 = t440;
    *(uint8_t*)0x7fff001fede1 = t441;
    *(uint64_t*)0x7fff001fede0 = v4537;

    // 0x181343045: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4726;

    // 0x181343093: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc8ab2ece774e8160;

    // 0x18134310d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t442;
    *(uint8_t*)0x7fff001fee26 = t443;
    *(uint8_t*)0x7fff001fee25 = t444;
    *(uint8_t*)0x7fff001fee24 = t445;
    *(uint8_t*)0x7fff001fee23 = t446;
    *(uint8_t*)0x7fff001fee22 = t447;
    *(uint8_t*)0x7fff001fee21 = t448;
    *(uint64_t*)0x7fff001fee20 = v4997;

    // 0x181343129: cmp qword ptr [rbp - 0x98], 0
    *(bytes<0>*)<sym> = v3185;

    // 0x181343138: and r8d, edx
    *(bytes<0>*)<sym> = t449;

    // 0x1813431a8: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t450;
    *(uint8_t*)0x7fff001fee16 = t451;
    *(uint8_t*)0x7fff001fee15 = t452;
    *(uint8_t*)0x7fff001fee14 = t453;
    *(uint8_t*)0x7fff001fee13 = t454;
    *(uint8_t*)0x7fff001fee12 = t455;
    *(uint8_t*)0x7fff001fee11 = t456;
    *(uint64_t*)0x7fff001fee10 = v5133;

    // 0x1813431f0: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5232;

    // 0x181343216: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t457;
    *(uint8_t*)0x7fff001fee46 = t458;
    *(uint8_t*)0x7fff001fee45 = t459;
    *(uint8_t*)0x7fff001fee44 = t460;
    *(uint8_t*)0x7fff001fee43 = t461;
    *(uint8_t*)0x7fff001fee42 = t462;
    *(uint8_t*)0x7fff001fee41 = t463;
    *(uint64_t*)0x7fff001fee40 = v5291;

    // 0x18134321a: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t464;
    *(uint8_t*)0x7fff001feebe = t465;
    *(uint8_t*)0x7fff001feebd = t466;
    *(uint8_t*)0x7fff001feebc = t467;
    *(uint8_t*)0x7fff001feebb = t468;
    *(uint8_t*)0x7fff001feeba = t469;
    *(uint8_t*)0x7fff001feeb9 = t470;
    *(uint64_t*)0x7fff001feeb8 = v5281;

    // 0x18134325b: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t471;
    *(uint8_t*)0x7fff001feec6 = t472;
    *(uint8_t*)0x7fff001feec5 = t473;
    *(uint8_t*)0x7fff001feec4 = t474;
    *(uint8_t*)0x7fff001feec3 = t475;
    *(uint8_t*)0x7fff001feec2 = t476;
    *(uint8_t*)0x7fff001feec1 = t477;
    *(uint64_t*)0x7fff001feec0 = v5360;

    // 0x18134329d: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t478;
    *(uint8_t*)0x7fff001fef7e = t479;
    *(uint8_t*)0x7fff001fef7d = t480;
    *(uint8_t*)0x7fff001fef7c = t481;
    *(uint8_t*)0x7fff001fef7b = t482;
    *(uint8_t*)0x7fff001fef7a = t483;
    *(uint8_t*)0x7fff001fef79 = t484;
    *(uint64_t*)0x7fff001fef78 = v5429;

    // 0x1813432ba: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v5460;

    // 0x181343323: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v5591;

    // 0x18134334d: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v5634;

    // 0x180d82289: push rbp
    *(uint8_t*)0x7fff001fee37 = t485;
    *(uint8_t*)0x7fff001fee36 = t486;
    *(uint8_t*)0x7fff001fee35 = t487;
    *(uint8_t*)0x7fff001fee34 = t488;
    *(uint8_t*)0x7fff001fee33 = t489;
    *(uint8_t*)0x7fff001fee32 = t490;
    *(uint8_t*)0x7fff001fee31 = t491;
    *(uint64_t*)0x7fff001fee30 = v5727;

    // 0x180d82298: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t492;
    *(uint8_t*)0x7fff001fed1e = t493;
    *(uint8_t*)0x7fff001fed1d = t494;
    *(uint8_t*)0x7fff001fed1c = t495;
    *(uint8_t*)0x7fff001fed1b = t496;
    *(uint8_t*)0x7fff001fed1a = t497;
    *(uint8_t*)0x7fff001fed19 = t498;
    *(uint64_t*)0x7fff001fed18 = v5754;

    // 0x180d822a4: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t499;
    *(uint8_t*)0x7fff001fed2e = t500;
    *(uint8_t*)0x7fff001fed2d = t501;
    *(uint8_t*)0x7fff001fed2c = t502;
    *(uint8_t*)0x7fff001fed2b = t503;
    *(uint8_t*)0x7fff001fed2a = t504;
    *(uint8_t*)0x7fff001fed29 = t505;
    *(uint64_t*)0x7fff001fed28 = v5767;

    // 0x180d822b0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t506;
    *(uint8_t*)0x7fff001fedb6 = t507;
    *(uint8_t*)0x7fff001fedb5 = t508;
    *(uint8_t*)0x7fff001fedb4 = t509;
    *(uint8_t*)0x7fff001fedb3 = t510;
    *(uint8_t*)0x7fff001fedb2 = t511;
    *(uint8_t*)0x7fff001fedb1 = t512;
    *(uint64_t*)0x7fff001fedb0 = v5780;

    // 0x180d822b9: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x7f;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xb6;
    *(uint64_t*)0x7fff001feca0 = v5793;

    // 0x180d822c5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t513;
    *(uint8_t*)0x7fff001fee0e = t514;
    *(uint8_t*)0x7fff001fee0d = t515;
    *(uint8_t*)0x7fff001fee0c = t516;
    *(uint8_t*)0x7fff001fee0b = t517;
    *(uint8_t*)0x7fff001fee0a = t518;
    *(uint8_t*)0x7fff001fee09 = t519;
    *(uint64_t*)0x7fff001fee08 = v5806;

    // 0x180d822e8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xbce34ccd2eacba79;

    // 0x180d822fe: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xbce34ccd2eacba7a;

    // 0x180d8230d: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t520;
    *(uint8_t*)0x7fff001fecae = t521;
    *(uint8_t*)0x7fff001fecad = t522;
    *(uint8_t*)0x7fff001fecac = t523;
    *(uint8_t*)0x7fff001fecab = t524;
    *(uint8_t*)0x7fff001fecaa = t525;
    *(uint8_t*)0x7fff001feca9 = t526;
    *(uint64_t*)0x7fff001feca8 = v5863;

    // 0x180d82339: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t527;
    *(uint8_t*)0x7fff001fed86 = t528;
    *(uint8_t*)0x7fff001fed85 = t529;
    *(uint8_t*)0x7fff001fed84 = t530;
    *(uint8_t*)0x7fff001fed83 = t531;
    *(uint8_t*)0x7fff001fed82 = t532;
    *(uint8_t*)0x7fff001fed81 = t533;
    *(uint64_t*)0x7fff001fed80 = v5903;

    // 0x180d82347: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5861;

    // 0x180d82359: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t534;
    *(uint8_t*)0x7fff001fecb6 = t535;
    *(uint8_t*)0x7fff001fecb5 = t536;
    *(uint8_t*)0x7fff001fecb4 = t537;
    *(uint8_t*)0x7fff001fecb3 = t538;
    *(uint8_t*)0x7fff001fecb2 = t539;
    *(uint8_t*)0x7fff001fecb1 = t540;
    *(uint64_t*)0x7fff001fecb0 = v5949;

    // 0x180d82368: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5962;

    // 0x180d82374: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t541;
    *(uint8_t*)0x7fff001fed26 = t542;
    *(uint8_t*)0x7fff001fed25 = t543;
    *(uint8_t*)0x7fff001fed24 = t544;
    *(uint8_t*)0x7fff001fed23 = t545;
    *(uint8_t*)0x7fff001fed22 = t546;
    *(uint8_t*)0x7fff001fed21 = t547;
    *(uint64_t*)0x7fff001fed20 = v5975;

    // 0x180d82383: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v5988;

    // 0x180d82392: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t548;
    *(uint8_t*)0x7fff001fed56 = t549;
    *(uint8_t*)0x7fff001fed55 = t550;
    *(uint8_t*)0x7fff001fed54 = t551;
    *(uint8_t*)0x7fff001fed53 = t552;
    *(uint8_t*)0x7fff001fed52 = t553;
    *(uint8_t*)0x7fff001fed51 = t554;
    *(uint64_t*)0x7fff001fed50 = v6001;

    // 0x180d823a1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6014;

    // 0x180d823a8: mov ecx, dword ptr [r12 + 0x178]
    *(bytes<0>*)<sym> = t555;

    // 0x180d823b0: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = t350;
    *(uint8_t*)0x7fff001fee02 = t351;
    *(uint8_t*)0x7fff001fee01 = t352;
    *(uint32_t*)0x7fff001fee00 = v6027;

    // 0x180d823cb: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5819;

    // 0x180d82416: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t556;
    *(uint8_t*)0x7fff001fee26 = t557;
    *(uint8_t*)0x7fff001fee25 = t558;
    *(uint8_t*)0x7fff001fee24 = t559;
    *(uint8_t*)0x7fff001fee23 = t560;
    *(uint8_t*)0x7fff001fee22 = t561;
    *(uint8_t*)0x7fff001fee21 = t562;
    *(uint64_t*)0x7fff001fee20 = v6120;

    // 0x180d82486: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8248c: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180d824c8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d824cf: mov byte ptr [rbp - 3], sil
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180d82510: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d82516: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180d82586: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d825c5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d825e7: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v5289;

    // 0x180d8260f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d82625: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8262a: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d826a9: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v6814;

    // 0x180d826d5: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6974;

    // 0x180d826f5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7028;

    // 0x180d8274d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7128;

    // 0x180d827d5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7283;

    // 0x180d827e6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d827fa: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v7228;

    // 0x180d8282a: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8286d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d828a3: mov dword ptr [r11 + rdi], ecx
    *(uint8_t*)0x7fff001fed4f = t350;
    *(uint8_t*)0x7fff001fed4e = t351;
    *(uint8_t*)0x7fff001fed4d = t352;
    *(uint8_t*)0x7fff001fed4c = t563;
    *(uint32_t*)0x7fff001fed4c = v6027;

    // 0x180d828f7: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v7541;

    // 0x180d8297a: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v7779;

    // 0x180d82994: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8299a: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d82a2c: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v7876;

    // 0x180d82a58: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x67;
    *(uint8_t*)0x7fff001fecfe = 0x6d;
    *(uint8_t*)0x7fff001fecfd = 0x3;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x53;
    *(uint8_t*)0x7fff001fecfa = 0x10;
    *(uint8_t*)0x7fff001fecf9 = 0x6f;
    *(uint64_t*)0x7fff001fecf8 = v7983;

    // 0x180d82aa9: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x9b61488a6be3ff90;

    // 0x180d82aaf: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v8167;

    // 0x180d82ac4: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v8205;

    // 0x180d82aca: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v8218;

    // 0x180d82bff: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d82c11: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8604;

    // 0x180d82c3c: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x5d;
    *(uint8_t*)0x7fff001fecd6 = 0x42;
    *(uint8_t*)0x7fff001fecd5 = 0x68;
    *(uint8_t*)0x7fff001fecd4 = 0xb2;
    *(uint8_t*)0x7fff001fecd3 = 0x9e;
    *(uint8_t*)0x7fff001fecd2 = 0xb4;
    *(uint8_t*)0x7fff001fecd1 = 0x61;
    *(uint64_t*)0x7fff001fecd0 = v8639;

    // 0x180d82cb8: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8264;

    // 0x180d82cfe: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0xab;
    *(uint8_t*)0x7fff001fecc6 = 0x3e;
    *(uint8_t*)0x7fff001fecc5 = 0xb1;
    *(uint8_t*)0x7fff001fecc4 = 0x97;
    *(uint8_t*)0x7fff001fecc3 = 0x37;
    *(uint8_t*)0x7fff001fecc2 = 0x17;
    *(uint8_t*)0x7fff001fecc1 = 0x85;
    *(uint64_t*)0x7fff001fecc0 = v8455;

    // 0x180d82d4a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d82d6f: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = 0xca;
    *(uint8_t*)0x7fff001fecbe = 0x3f;
    *(uint8_t*)0x7fff001fecbd = 0x9f;
    *(uint8_t*)0x7fff001fecbc = 0x83;
    *(uint8_t*)0x7fff001fecbb = 0x32;
    *(uint8_t*)0x7fff001fecba = 0x23;
    *(uint8_t*)0x7fff001fecb9 = 0xea;
    *(uint64_t*)0x7fff001fecb8 = v9016;

    // 0x180d82db8: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v9087;

    // 0x180d82eb7: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9381;

    // 0x180d82ed2: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v9408;

    // 0x180d82edc: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xec;
    *(uint64_t*)0x7fff001fece0 = v9427;

    // 0x180d82eed: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v9457;

    // 0x180d82f33: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x11;
    *(uint8_t*)0x7fff001fecee = 0x33;
    *(uint8_t*)0x7fff001feced = 0x35;
    *(uint8_t*)0x7fff001fecec = 0x11;
    *(uint8_t*)0x7fff001feceb = 0x3f;
    *(uint8_t*)0x7fff001fecea = 0xb5;
    *(uint8_t*)0x7fff001fece9 = 0xc6;
    *(uint64_t*)0x7fff001fece8 = v9537;

    // 0x180d82f47: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9559;

    // 0x180d82f77: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x87;
    *(uint8_t*)0x7fff001fed8e = 0x86;
    *(uint8_t*)0x7fff001fed8d = 0x26;
    *(uint8_t*)0x7fff001fed8c = 0x2b;
    *(uint8_t*)0x7fff001fed8b = 0xb4;
    *(uint8_t*)0x7fff001fed8a = 0x2b;
    *(uint8_t*)0x7fff001fed89 = 0xf9;
    *(uint64_t*)0x7fff001fed88 = v9628;

    // 0x180d8309b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2b0c575b79daa050;

    // 0x180d830ab: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9994;

    // 0x180d8315d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10215;

    // 0x180d83177: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10240;

    // 0x180d83192: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xbf;
    *(uint8_t*)0x7fff001fecf6 = 0x2;
    *(uint8_t*)0x7fff001fecf5 = 0x24;
    *(uint8_t*)0x7fff001fecf4 = 0xb3;
    *(uint8_t*)0x7fff001fecf3 = 0x43;
    *(uint8_t*)0x7fff001fecf2 = 0xaf;
    *(uint8_t*)0x7fff001fecf1 = 0x32;
    *(uint64_t*)0x7fff001fecf0 = v10273;

    // 0x180d831e2: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x34;
    *(uint8_t*)0x7fff001fed0e = 0x5f;
    *(uint8_t*)0x7fff001fed0d = 0x4d;
    *(uint8_t*)0x7fff001fed0c = 0x9a;
    *(uint8_t*)0x7fff001fed0b = 0x4c;
    *(uint8_t*)0x7fff001fed0a = 0x6a;
    *(uint8_t*)0x7fff001fed09 = 0xda;
    *(uint64_t*)0x7fff001fed08 = v10369;

    // 0x180d8323a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10467;

    // 0x180d8326d: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10070;

    // 0x180d83366: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10851;

    // 0x180d8337e: cmp r12, rax
    *(bytes<0>*)<sym> = 0xcf9a1f019759dbea;

    // 0x180d833c4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x47fc9d8a79ad0d98;

    // 0x180d83404: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xccdf70db7b55f708;

    // 0x180d8348e: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11069;

    // 0x180d8349c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t564;
    *(uint8_t*)0x7fff001feda6 = t565;
    *(uint8_t*)0x7fff001feda5 = t566;
    *(uint8_t*)0x7fff001feda4 = t567;
    *(uint8_t*)0x7fff001feda3 = t568;
    *(uint8_t*)0x7fff001feda2 = t569;
    *(uint8_t*)0x7fff001feda1 = t570;
    *(uint64_t*)0x7fff001feda0 = v11240;

    // 0x180d834e4: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v11318;

    // 0x180d834f3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11340;

    // 0x180d8350e: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v11376;

    // 0x180d83526: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v11400;

    // 0x180d8353c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t571;
    *(uint8_t*)0x7fff001fed7e = t572;
    *(uint8_t*)0x7fff001fed7d = t573;
    *(uint8_t*)0x7fff001fed7c = t574;
    *(uint8_t*)0x7fff001fed7b = t575;
    *(uint8_t*)0x7fff001fed7a = t576;
    *(uint8_t*)0x7fff001fed79 = t577;
    *(uint64_t*)0x7fff001fed78 = v11445;

    // 0x180d835d9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v11609;

    // 0x180d835ef: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11638;

    // 0x180d835fa: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x8a;
    *(uint8_t*)0x7fff001fed96 = 0xa9;
    *(uint8_t*)0x7fff001fed95 = 0x5a;
    *(uint8_t*)0x7fff001fed94 = 0xaf;
    *(uint8_t*)0x7fff001fed93 = 0xce;
    *(uint8_t*)0x7fff001fed92 = 0x27;
    *(uint8_t*)0x7fff001fed91 = 0x92;
    *(uint64_t*)0x7fff001fed90 = v11605;

    // 0x180d83635: cmp r14d, esi
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x180d83660: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0xff800100;

    // 0x180d8366a: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x7fff00;

    // 0x180d83696: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xff;
    *(uint8_t*)0x7fff001fed9e = 0xff;
    *(uint8_t*)0x7fff001fed9d = 0x80;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0xff;
    *(uint8_t*)0x7fff001fed9a = 0xe0;
    *(uint8_t*)0x7fff001fed99 = 0xe;
    *(uint64_t*)0x7fff001fed98 = v11896;

    // 0x180d83766: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12162;

    // 0x180d837a3: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0xffffffd0;

    // 0x180d837ca: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d837d0: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d83845: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v12513;

    // 0x180d838e6: and eax, r13d
    *(bytes<0>*)<sym> = t578;

    // 0x180d838e9: add eax, eax
    *(bytes<0>*)<sym> = t579;

    // 0x180d838eb: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t580;

    // 0x180d838f4: mov dword ptr [rbp - 0x28], edx
    *(uint8_t*)0x7fff001fee0b = t581;
    *(uint8_t*)0x7fff001fee0a = t582;
    *(uint8_t*)0x7fff001fee09 = t583;
    *(uint32_t*)0x7fff001fee08 = v12755;

    // 0x180d838f7: sub ecx, eax
    *(bytes<0>*)<sym> = t584;

    // 0x180d838fc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t585;
    *(uint8_t*)0x7fff001fee1e = t586;
    *(uint8_t*)0x7fff001fee1d = t587;
    *(uint8_t*)0x7fff001fee1c = t588;
    *(uint8_t*)0x7fff001fee1b = t589;
    *(uint8_t*)0x7fff001fee1a = t590;
    *(uint8_t*)0x7fff001fee19 = t591;
    *(uint64_t*)0x7fff001fee18 = v12770;

    // 0x180d8390e: and r9d, eax
    *(bytes<0>*)<sym> = t592;

    // 0x180d83911: mov eax, r13d
    *(bytes<0>*)<sym> = t593;

    // 0x180d83919: and eax, esi
    *(bytes<0>*)<sym> = t594;

    // 0x180d8391b: and edx, esi
    *(bytes<0>*)<sym> = t595;

    // 0x180d8391d: and r8d, esi
    *(bytes<0>*)<sym> = t596;

    // 0x180d8392e: lea r10d, [r11 + rcx]
    *(bytes<0>*)<sym> = t597;

    // 0x180d83932: and ecx, esi
    *(bytes<0>*)<sym> = t598;

    // 0x180d83936: cmp eax, edx
    *(bytes<0>*)<sym> = t599;

    // 0x180d8393f: cmp r8d, edx
    *(bytes<0>*)<sym> = t600;

    // 0x180d83946: add r10d, edi
    *(bytes<0>*)<sym> = t601;

    // 0x180d83951: and ebx, eax
    *(bytes<0>*)<sym> = t602;

    // 0x180d83953: sub r10d, r9d
    *(bytes<0>*)<sym> = t603;

    // 0x180d83956: sub r10d, r14d
    *(bytes<0>*)<sym> = t604;

    // 0x180d83959: and eax, r10d
    *(bytes<0>*)<sym> = t605;

    // 0x180d8395c: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = t606;
    *(uint8_t*)0x7fff001fee12 = t607;
    *(uint8_t*)0x7fff001fee11 = t608;
    *(uint32_t*)0x7fff001fee10 = v12948;

    // 0x180d83986: cmp ecx, ebx
    *(bytes<0>*)<sym> = t609;

    // 0x180d839a0: mov qword ptr [r12 + r13], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v13037;

    // 0x180d839a4: add r11d, edi
    *(bytes<0>*)<sym> = t610;

    // 0x180d839a9: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t611;

    // 0x180d839b3: and ecx, edi
    *(bytes<0>*)<sym> = t612;

    // 0x180d839b5: or ecx, edx
    *(bytes<0>*)<sym> = t613;

    // 0x180d839b9: cmp dword ptr [rbp - 0x20], ebx
    *(bytes<0>*)<sym> = t614;

    // 0x180d839bf: add r9d, r14d
    *(bytes<0>*)<sym> = t615;

    // 0x180d839c2: neg r9d
    *(bytes<0>*)<sym> = t616;

    // 0x180d839c7: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t617;

    // 0x180d839d2: and edi, r14d
    *(bytes<0>*)<sym> = t618;

    // 0x180d839d5: or edi, edx
    *(bytes<0>*)<sym> = t619;

    // 0x180d839d9: add eax, r10d
    *(bytes<0>*)<sym> = t620;

    // 0x180d839dc: add eax, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x180d839de: sub eax, edi
    *(bytes<0>*)<sym> = t622;

    // 0x180d83a0a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t623;
    *(uint8_t*)0x7fff001fedfe = t624;
    *(uint8_t*)0x7fff001fedfd = t625;
    *(uint8_t*)0x7fff001fedfc = t626;
    *(uint8_t*)0x7fff001fedfb = t627;
    *(uint8_t*)0x7fff001fedfa = t628;
    *(uint8_t*)0x7fff001fedf9 = t629;
    *(uint64_t*)0x7fff001fedf8 = v13240;

    // 0x180d83a2a: and r8d, eax
    *(bytes<0>*)<sym> = t630;

    // 0x180d83a3a: and r9d, esi
    *(bytes<0>*)<sym> = t631;

    // 0x180d83a41: and r11d, esi
    *(bytes<0>*)<sym> = t632;

    // 0x180d83a64: add eax, esi
    *(bytes<0>*)<sym> = t633;

    // 0x180d83a68: cmp edx, r9d
    *(bytes<0>*)<sym> = t634;

    // 0x180d83a74: cmp r11d, edx
    *(bytes<0>*)<sym> = t635;

    // 0x180d83a7b: add eax, ebx
    *(bytes<0>*)<sym> = t636;

    // 0x180d83a7f: and edx, r12d
    *(bytes<0>*)<sym> = t637;

    // 0x180d83a82: sub eax, r8d
    *(bytes<0>*)<sym> = t638;

    // 0x180d83a85: sub eax, r9d
    *(bytes<0>*)<sym> = t639;

    // 0x180d83a88: and r12d, eax
    *(bytes<0>*)<sym> = t640;

    // 0x180d83aaa: cmp r14d, edx
    *(bytes<0>*)<sym> = t641;

    // 0x180d83ab0: add esi, ebx
    *(bytes<0>*)<sym> = t642;

    // 0x180d83ab2: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t643;

    // 0x180d83ac1: cmp r12d, edx
    *(bytes<0>*)<sym> = t644;

    // 0x180d83ad2: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t645;
    *(uint8_t*)0x7fff001fee46 = t646;
    *(uint8_t*)0x7fff001fee45 = t647;
    *(uint8_t*)0x7fff001fee44 = t648;
    *(uint8_t*)0x7fff001fee43 = t649;
    *(uint8_t*)0x7fff001fee42 = t650;
    *(uint8_t*)0x7fff001fee41 = t651;
    *(uint64_t*)0x7fff001fee40 = v13544;

    // 0x180d83adc: mov qword ptr [rcx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t652;
    *(uint8_t*)0x7fff001fee7e = t653;
    *(uint8_t*)0x7fff001fee7d = t654;
    *(uint8_t*)0x7fff001fee7c = t655;
    *(uint8_t*)0x7fff001fee7b = t656;
    *(uint8_t*)0x7fff001fee7a = t657;
    *(uint8_t*)0x7fff001fee79 = t658;
    *(uint64_t*)0x7fff001fee78 = v13557;

    // 0x180d83ae4: mov qword ptr [rcx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf1;
    *(uint64_t*)0x7fff001feeb8 = v13570;

    // 0x180d83ae8: mov qword ptr [rcx + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t659;
    *(uint8_t*)0x7fff001feec6 = t660;
    *(uint8_t*)0x7fff001feec5 = t661;
    *(uint8_t*)0x7fff001feec4 = t662;
    *(uint8_t*)0x7fff001feec3 = t663;
    *(uint8_t*)0x7fff001feec2 = t664;
    *(uint8_t*)0x7fff001feec1 = t665;
    *(uint64_t*)0x7fff001feec0 = v12724;

    // 0x180d83af2: add r8d, r9d
    *(bytes<0>*)<sym> = t666;

    // 0x180d83af5: neg r8d
    *(bytes<0>*)<sym> = t667;

    // 0x180d83af8: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t668;

    // 0x180d83b20: movzx eax, al
    *(bytes<0>*)<sym> = t669;
    *(bytes<0>*)<sym> = t670;

    // 0x180d83b2d: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t671;
    *(uint8_t*)0x7fff001fee1e = t672;
    *(uint8_t*)0x7fff001fee1d = t673;
    *(uint8_t*)0x7fff001fee1c = t674;
    *(uint8_t*)0x7fff001fee1b = t675;
    *(uint8_t*)0x7fff001fee1a = t676;
    *(uint8_t*)0x7fff001fee19 = t677;
    *(uint64_t*)0x7fff001fee18 = v13689;

    // 0x180d83b53: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t678;
    *(uint8_t*)0x7fff001fed56 = t679;
    *(uint8_t*)0x7fff001fed55 = t680;
    *(uint8_t*)0x7fff001fed54 = t681;
    *(uint8_t*)0x7fff001fed53 = t682;
    *(uint8_t*)0x7fff001fed52 = t683;
    *(uint8_t*)0x7fff001fed51 = t684;
    *(uint64_t*)0x7fff001fed50 = v13729;

    // 0x180d83b8c: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13806;

    // 0x180d83bb9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13857;

    // 0x180d83bc3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13876;

    // 0x180d83bca: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v13894;

    // 0x180d83bd5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13913;

    // 0x180d83c0a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13962;

    // 0x180d83c25: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13995;

    // 0x180d83cbd: mov qword ptr [r14 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t685;
    *(uint8_t*)0x7fff001fef0e = t686;
    *(uint8_t*)0x7fff001fef0d = t687;
    *(uint8_t*)0x7fff001fef0c = t688;
    *(uint8_t*)0x7fff001fef0b = t689;
    *(uint8_t*)0x7fff001fef0a = t690;
    *(uint8_t*)0x7fff001fef09 = t691;
    *(uint64_t*)0x7fff001fef08 = v14191;

    // 0x180d83ce0: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v14237;

    // 0x180d83d05: mov qword ptr [r14 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t692;
    *(uint8_t*)0x7fff001fef66 = t693;
    *(uint8_t*)0x7fff001fef65 = t694;
    *(uint8_t*)0x7fff001fef64 = t695;
    *(uint8_t*)0x7fff001fef63 = t696;
    *(uint8_t*)0x7fff001fef62 = t697;
    *(uint8_t*)0x7fff001fef61 = t698;
    *(uint64_t*)0x7fff001fef60 = v14294;

    // 0x180d83d3f: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14377;

    // 0x180d83d5e: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t699;
    *(uint8_t*)0x7fff001fefde = t700;
    *(uint8_t*)0x7fff001fefdd = t701;
    *(uint8_t*)0x7fff001fefdc = t702;
    *(uint8_t*)0x7fff001fefdb = t703;
    *(uint8_t*)0x7fff001fefda = t704;
    *(uint8_t*)0x7fff001fefd9 = t705;
    *(uint64_t*)0x7fff001fefd8 = v14406;

    // 0x1803c90e2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x90;
    *(uint64_t*)0x7fff001fee38 = 0x1803c90e7;

    // 0x1803c90ef: call 0x1800cb35e
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x90;
    *(uint64_t*)0x7fff001feff8 = 0x1803c90f4;

    // 0x1800cb35e: push r15
    *(uint8_t*)0x7fff001feff7 = t706;
    *(uint8_t*)0x7fff001feff6 = t707;
    *(uint8_t*)0x7fff001feff5 = t708;
    *(uint8_t*)0x7fff001feff4 = t709;
    *(uint8_t*)0x7fff001feff3 = t710;
    *(uint8_t*)0x7fff001feff2 = t711;
    *(uint8_t*)0x7fff001feff1 = t712;
    *(uint64_t*)0x7fff001feff0 = v14577;

    // 0x1800cb360: push r14
    *(uint8_t*)0x7fff001fefef = t713;
    *(uint8_t*)0x7fff001fefee = t714;
    *(uint8_t*)0x7fff001fefed = t715;
    *(uint8_t*)0x7fff001fefec = t716;
    *(uint8_t*)0x7fff001fefeb = t717;
    *(uint8_t*)0x7fff001fefea = t718;
    *(uint8_t*)0x7fff001fefe9 = t719;
    *(uint64_t*)0x7fff001fefe8 = v14581;

    // 0x1800cb362: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v14591;

    // 0x1800cb364: push rsi
    *(uint8_t*)0x7fff001fefdf = t720;
    *(uint8_t*)0x7fff001fefde = t721;
    *(uint8_t*)0x7fff001fefdd = t722;
    *(uint8_t*)0x7fff001fefdc = t723;
    *(uint8_t*)0x7fff001fefdb = t724;
    *(uint8_t*)0x7fff001fefda = t725;
    *(uint8_t*)0x7fff001fefd9 = t726;
    *(uint64_t*)0x7fff001fefd8 = v14597;

    // 0x1800cb365: push rdi
    *(uint8_t*)0x7fff001fefd7 = t727;
    *(uint8_t*)0x7fff001fefd6 = t728;
    *(uint8_t*)0x7fff001fefd5 = t729;
    *(uint8_t*)0x7fff001fefd4 = t730;
    *(uint8_t*)0x7fff001fefd3 = t731;
    *(uint8_t*)0x7fff001fefd2 = t732;
    *(uint8_t*)0x7fff001fefd1 = t733;
    *(uint64_t*)0x7fff001fefd0 = v14555;

    // 0x1800cb366: push rbx
    *(uint8_t*)0x7fff001fefcf = t734;
    *(uint8_t*)0x7fff001fefce = t735;
    *(uint8_t*)0x7fff001fefcd = t736;
    *(uint8_t*)0x7fff001fefcc = t737;
    *(uint8_t*)0x7fff001fefcb = t738;
    *(uint8_t*)0x7fff001fefca = t739;
    *(uint8_t*)0x7fff001fefc9 = t740;
    *(uint64_t*)0x7fff001fefc8 = v14589;

    // 0x1800cb3f4: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0xc;
    *(uint8_t*)0x7fff001fef89 = 0xb3;
    *(uint64_t*)0x7fff001fef88 = 0x1800cb3f7;

    // 0xa375d6adeb356eb9: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t741;
    *(uint8_t*)0xf827bf9e19b2a65f = t741;

    // 0xa375d6adeb356ebb: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t742;
    *(uint8_t*)0xf827bf9e19b2a65f = t742;

    // 0xa375d6adeb356ebd: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t743;
    *(uint8_t*)0xf827bf9e19b2a65f = t743;

    // 0xa375d6adeb356ebf: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t744;
    *(uint8_t*)0xf827bf9e19b2a65f = t744;

    // 0xa375d6adeb356ec1: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t745;
    *(uint8_t*)0xf827bf9e19b2a65f = t745;

    // 0xa375d6adeb356ec3: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t746;
    *(uint8_t*)0xf827bf9e19b2a65f = t746;

    // 0xa375d6adeb356ec5: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t747;
    *(uint8_t*)0xf827bf9e19b2a65f = t747;

    // 0xa375d6adeb356ec7: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t748;
    *(uint8_t*)0xf827bf9e19b2a65f = t748;

    // 0xa375d6adeb356ec9: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t749;
    *(uint8_t*)0xf827bf9e19b2a65f = t749;

    // 0xa375d6adeb356ecb: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t750;
    *(uint8_t*)0xf827bf9e19b2a65f = t750;

    // 0xa375d6adeb356ecd: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t751;
    *(uint8_t*)0xf827bf9e19b2a65f = t751;

    // 0xa375d6adeb356ecf: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t752;
    *(uint8_t*)0xf827bf9e19b2a65f = t752;

    // 0xa375d6adeb356ed1: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t753;
    *(uint8_t*)0xf827bf9e19b2a65f = t753;

    // 0xa375d6adeb356ed3: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t754;
    *(uint8_t*)0xf827bf9e19b2a65f = t754;

    // 0xa375d6adeb356ed5: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t755;
    *(uint8_t*)0xf827bf9e19b2a65f = t755;

    // 0xa375d6adeb356ed7: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t756;
    *(uint8_t*)0xf827bf9e19b2a65f = t756;

    // 0xa375d6adeb356ed9: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t757;
    *(uint8_t*)0xf827bf9e19b2a65f = t757;

    // 0xa375d6adeb356edb: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t758;
    *(uint8_t*)0xf827bf9e19b2a65f = t758;

    // 0xa375d6adeb356edd: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t759;
    *(uint8_t*)0xf827bf9e19b2a65f = t759;

    // 0xa375d6adeb356edf: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t760;
    *(uint8_t*)0xf827bf9e19b2a65f = t760;

    // 0xa375d6adeb356ee1: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t761;
    *(uint8_t*)0xf827bf9e19b2a65f = t761;

    // 0xa375d6adeb356ee3: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t762;
    *(uint8_t*)0xf827bf9e19b2a65f = t762;

    // 0xa375d6adeb356ee5: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t763;
    *(uint8_t*)0xf827bf9e19b2a65f = t763;

    // 0xa375d6adeb356ee7: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t764;
    *(uint8_t*)0xf827bf9e19b2a65f = t764;

    // 0xa375d6adeb356ee9: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t765;
    *(uint8_t*)0xf827bf9e19b2a65f = t765;

    // 0xa375d6adeb356eeb: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t766;
    *(uint8_t*)0xf827bf9e19b2a65f = t766;

    // 0xa375d6adeb356eed: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t767;
    *(uint8_t*)0xf827bf9e19b2a65f = t767;

    // 0xa375d6adeb356eef: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t768;
    *(uint8_t*)0xf827bf9e19b2a65f = t768;

    // 0xa375d6adeb356ef1: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t769;
    *(uint8_t*)0xf827bf9e19b2a65f = t769;

    // 0xa375d6adeb356ef3: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t770;
    *(uint8_t*)0xf827bf9e19b2a65f = t770;

    // 0xa375d6adeb356ef5: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t771;
    *(uint8_t*)0xf827bf9e19b2a65f = t771;

    // 0xa375d6adeb356ef7: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t772;
    *(uint8_t*)0xf827bf9e19b2a65f = t772;

    // 0xa375d6adeb356ef9: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t773;
    *(uint8_t*)0xf827bf9e19b2a65f = t773;

    // 0xa375d6adeb356efb: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t774;
    *(uint8_t*)0xf827bf9e19b2a65f = t774;

    // 0xa375d6adeb356efd: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t775;
    *(uint8_t*)0xf827bf9e19b2a65f = t775;

    // 0xa375d6adeb356eff: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t776;
    *(uint8_t*)0xf827bf9e19b2a65f = t776;

    // 0xa375d6adeb356f01: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t777;
    *(uint8_t*)0xf827bf9e19b2a65f = t777;

    // 0xa375d6adeb356f03: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t778;
    *(uint8_t*)0xf827bf9e19b2a65f = t778;

    // 0xa375d6adeb356f05: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t779;
    *(uint8_t*)0xf827bf9e19b2a65f = t779;

    // 0xa375d6adeb356f07: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t780;
    *(uint8_t*)0xf827bf9e19b2a65f = t780;

    // 0xa375d6adeb356f09: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t781;
    *(uint8_t*)0xf827bf9e19b2a65f = t781;
```
