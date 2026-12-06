# Devirtualized pseudocode — chain bdll_1803da056

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803da056` |
| seed | `0x6af11c6dc9377b52` |
| insns_emulated | `3877` |
| expected_insns | `1165` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a5808b00` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1149 |
| raw mem_writes | 6601 |
| stmts after lifting | 2656 |
| constant-only writes before fold | 1394 |
| constant-only writes after fold  | 1394 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 747 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a5808b02
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2051), 0x1)
    t2 = concat(extract<63:8>(v2247), 0x1)
    t3 = (v2948 ^ v2946)
    t4 = (v2950 * v2946)
    t5 = (v2980 >> 0x3c)
    t6 = (v2998 >> 0x20)
    t7 = zext<?>(v3007)
    t8 = (v3000 >> (zext<64>(extract<7:0>(v2984)) & 0x3f))
    t9 = (v3010 ^ v2957)
   t10 = (v3051 ^ v3049)
   t11 = (v3053 * v3049)
   t12 = (v3064 >> 0x3c)
   t13 = (v3042 * v2946)
   t14 = (v3079 >> 0x20)
   t15 = zext<?>(v3088)
   t16 = (v3081 >> (zext<64>(extract<7:0>(v3068)) & 0x3f))
   t17 = (v3091 ^ v3060)
   t18 = (v3098 * v3049)
   t19 = (v3105 ^ v3075)
   t20 = (v3118 ^ v3116)
   t21 = (v3131 * v3116)
   t22 = (v3142 >> 0x3c)
   t23 = (v3157 ^ v3109)
   t24 = (v3166 >> 0x20)
   t25 = zext<?>(v3175)
   t26 = (v3168 >> (zext<64>(extract<7:0>(v3150)) & 0x3f))
   t27 = (v3178 ^ v3138)
   t28 = (v3185 * v3116)
   t29 = (v3192 ^ v3075)
   t30 = (v3214 ^ v3207)
   t31 = (v3216 | v3159)
   t32 = concat(0x0, ((v3235 == 1) ? 0x1 : 0x0))
   t33 = (v3241 ^ v3239)
   t34 = (v3243 * v3239)
   t35 = (v3254 >> 0x3c)
   t36 = (v3265 >> 0x20)
   t37 = zext<?>(v3274)
   t38 = (v3267 >> (zext<64>(extract<7:0>(v3258)) & 0x3f))
   t39 = (v3277 ^ v3250)
   t40 = (v3284 * v3239)
   t41 = (v3291 ^ v3075)
   t42 = concat(0x0, ((v3310 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v3316)
   t44 = (v3337 * v3335)
   t45 = (v3354 * v3339)
   t46 = (v3356 - v3335)
   t47 = (v3381 + v3360)
   t48 = (v3402 + v3360)
   t49 = (v3425 - v3379)
   t50 = zext<?>(v3495)
   t51 = zext<?>(v3498)
   t52 = zext<?>(v3515)
   t53 = zext<?>(v3518)
   t54 = (v3526 >> 0x1b)
   t55 = zext<?>(v3559)
   t56 = zext<?>(v3562)
   t57 = zext<?>(v3589)
   t58 = zext<?>(v3592)
   t59 = (v3593 << 0x1b)
   t60 = (v3519 | v3603)
   t61 = zext<?>(v3617)
   t62 = (v3625 >> 0x36)
   t63 = concat(extract<63:16>(v3627), (extract<15:0>(v3627) + zext<?>(v3647)))
   t64 = zext<?>(v3662)
   t65 = (v3663 << 0x36)
   t66 = (v3610 & v3672)
   t67 = (v3674 | v3665)
   t68 = (v3688 - v3681)
   t69 = zext<?>(v3715)
   t70 = zext<?>(v3718)
   t71 = (v3726 >> 0x1b)
   t72 = concat(0x0, ((v3757 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v3765)
   t74 = (v3774 << 0x1b)
   t75 = (v3719 | v3776)
   t76 = (v3790 >> 0x36)
   t77 = concat(0x0, ((v3811 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v3815)
   t79 = zext<?>(v3823)
   t80 = (v3824 << 0x36)
   t81 = (v3783 & v3672)
   t82 = (v3839 - v3423)
   t83 = (v3846 + v3832)
   t84 = (v4681 - v4683)
   t85 = zext<?>(v4915)
   t86 = zext<?>(v4920)
   t87 = zext<?>(v4938)
   t88 = zext<?>(v4947)
   t89 = (v4939 << 0x1b)
   t90 = (v4921 | v4955)
   t91 = concat(extract<63:16>(v4977), (extract<15:0>(v4977) + zext<?>(v4971)))
   t92 = (v4962 & v4987)
   t93 = zext<?>(v4997)
   t94 = (v4998 << 0x36)
   t95 = (v4989 - v4749)
   t96 = (v5007 + v5000)
   t97 = (v5067 ^ v5204)
   t98 = (v5206 * v5204)
   t99 = (v5217 >> 0x3c)
  t100 = (v5236 >> 0x20)
  t101 = zext<?>(v5247)
  t102 = (v5240 >> (zext<64>(extract<7:0>(v5221)) & 0x3f))
  t103 = (v5250 ^ v5238)
  t104 = (v5298 * v5204)
  t105 = (v5323 ^ v3075)
  t106 = (v5524 + v5327)
  t107 = (v5526 * v3317)
  t108 = (v5560 - v5534)
  t109 = (v5803 - v5795)
  t110 = (v5817 ^ v5813)
  t111 = (v5819 * v5813)
  t112 = (v5849 >> 0x1e)
  t113 = (v5860 + v5805)
  t114 = (v5870 >> 0x20)
  t115 = zext<?>(v5879)
  t116 = (v5872 >> (zext<64>(extract<7:0>(v5853)) & 0x3f))
  t117 = (v5891 ^ v5889)
  t118 = (v5893 * v5889)
  t119 = (v5904 >> 0x1e)
  t120 = (v5927 >> 0x20)
  t121 = zext<?>(v5936)
  t122 = (v5929 >> (zext<64>(extract<7:0>(v5908)) & 0x3f))
  t123 = (v5882 ^ v5826)
  t124 = (v5946 * v5813)
  t125 = (v5939 ^ v5900)
  t126 = (v5966 ^ v5964)
  t127 = (v5968 * v5964)
  t128 = (v5979 >> 0x1e)
  t129 = (v5957 * v5889)
  t130 = (v5953 ^ v5990)
  t131 = (v6001 >> 0x20)
  t132 = zext<?>(v6010)
  t133 = (v6003 >> (zext<64>(extract<7:0>(v5983)) & 0x3f))
  t134 = (v6020 ^ v5994)
  t135 = (v6013 ^ v5975)
  t136 = (v6029 * v5964)
  t137 = (v6036 ^ v5990)
  t138 = (v6047 ^ v6040)
  t139 = (v6065 - v5919)
  t140 = (v6049 | v6022)
  t141 = concat(0x0, ((v6097 == 1) ? 0x1 : 0x0))
  t142 = (v6103 ^ v6101)
  t143 = (v6105 * v6101)
  t144 = (v6116 >> 0x1e)
  t145 = (v6134 >> 0x20)
  t146 = zext<?>(v6143)
  t147 = (v6136 >> (zext<64>(extract<7:0>(v6120)) & 0x3f))
  t148 = (v6146 ^ v6112)
  t149 = (v6153 * v6101)
  t150 = (v6160 ^ v5990)
  t151 = concat(0x0, ((v6186 == 1) ? 0x1 : 0x0))
  t152 = (v6194 ^ v6192)
  t153 = (v6196 * v6192)
  t154 = (v6207 >> 0x1e)
  t155 = (v6218 >> 0x20)
  t156 = zext<?>(v6227)
  t157 = (v6220 >> (zext<64>(extract<7:0>(v6211)) & 0x3f))
  t158 = (v6230 ^ v6203)
  t159 = (v6237 * v6192)
  t160 = (v6244 ^ v5990)
  t161 = (v6266 - v5919)
  t162 = (v6314 + v6276)
  t163 = (v6618 - v6610)
  t164 = (v6660 - v6652)
  t165 = (v5919 + v4307)
  t166 = (v6702 + v6694)
  t167 = (v6757 * v6759)
  t168 = (v6919 * v6921)
  t169 = (v6985 - v6978)
  t170 = (v6987 + v6995)
  t171 = (v6885 * v6997)
  t172 = (v6978 + v7005)
  t173 = (v7013 - v7020)
  t174 = (v7036 + v7028)
  t175 = (v7061 - v7020)
  t176 = (v7071 + v6995)
  t177 = (v7009 - v7005)
  t178 = (v7169 * v3339)
  t179 = (v7175 + v3713)
  t180 = (v7171 + v7189)
  t181 = (v7360 + v7352)
  t182 = concat(extract<63:8>(v7020), 0x1)
  t183 = zext<?>(v7400)
  t184 = concat(extract<63:8>(v7401), 0x77)
  t185 = concat(extract<63:8>(v7342), 0x1)
  t186 = (v7569 * v7571)
  t187 = (v7587 * v7577)
  t188 = (v7593 - v7589)
  t189 = (v7577 - v7589)
  t190 = (v7898 & v7894)
  t191 = (0x58 + v7896)
  t192 = (v7907 & v7894)
  t193 = (v7896 >> 0x24)
  t194 = zext<?>(v7931)
  t195 = (v7932 << 0x24)
  t196 = (v7951 | v7909)
  t197 = (v7967 * v7958)
  t198 = (v7965 - v7419)
  t199 = (v7969 - v7419)
  t200 = (v8167 - v8165)
  t201 = (v8177 + v8169)
  t202 = (v8193 - v8191)
  t203 = (v8203 + v8195)
  t204 = (v8227 - v8219)
  t205 = (v8237 + v4307)
  t206 = (v8263 + v8255)
  t207 = (v8298 * v7585)
  t208 = (v8304 * v7585)
  t209 = (v8310 + v8306)
  t210 = (v8332 + v8324)
  t211 = (v8354 + v8346)
  t212 = (v8376 + v8368)
  t213 = (v8398 + v8390)
  t214 = (v8420 + v8412)
  t215 = (v8300 + v2794)
  t216 = (v8482 + v6738)
  t217 = (v8498 + v8490)
  t218 = (v8712 * v8710)
  t219 = (v8718 >> 0x20)
  t220 = (v8727 >> 0x3c)
  t221 = zext<?>(v8738)
  t222 = (v8736 >> (zext<64>(extract<7:0>(v8729)) & 0x3f))
  t223 = (v8741 ^ v8714)
  t224 = (v8748 * v8710)
  t225 = (v8755 ^ v8708)
  t226 = (v8706 << 0x9)
  t227 = zext<?>(v8781)
  t228 = (v8720 >> (zext<64>(extract<7:0>(v8729)) & 0x3f))
  t229 = (v8714 ^ v8784)
  t230 = (v8791 * v8710)
  t231 = (v8798 ^ v8708)
  t232 = (v8809 * v8759)
  t233 = -(v8811)
  t234 = (v8827 * v8759)
  t235 = -(v8829)
  t236 = (v8845 * v8759)
  t237 = -(v8847)
  t238 = (v8863 * v8759)
  t239 = -(v8865)
  t240 = (v8881 * v8802)
  t241 = (v8887 ^ v8708)
  t242 = (v8889 ^ v8883)
  t243 = (v8903 * v8759)
  t244 = (v8909 - v8905)
  t245 = extract<63:56>(v2059)
  t246 = extract<55:48>(v2059)
  t247 = extract<47:40>(v2059)
  t248 = extract<39:32>(v2059)
  t249 = extract<31:24>(v2059)
  t250 = extract<23:16>(v2059)
  t251 = extract<15:8>(v2059)
  t252 = extract<63:56>(v2050)
  t253 = extract<55:48>(v2050)
  t254 = extract<47:40>(v2050)
  t255 = extract<39:32>(v2050)
  t256 = extract<31:24>(v2050)
  t257 = extract<23:16>(v2050)
  t258 = extract<15:8>(v2050)
  t259 = extract<63:56>(v2056)
  t260 = extract<55:48>(v2056)
  t261 = extract<47:40>(v2056)
  t262 = extract<39:32>(v2056)
  t263 = extract<31:24>(v2056)
  t264 = extract<23:16>(v2056)
  t265 = extract<15:8>(v2056)
  t266 = extract<63:56>(v2048)
  t267 = extract<55:48>(v2048)
  t268 = extract<47:40>(v2048)
  t269 = extract<39:32>(v2048)
  t270 = extract<31:24>(v2048)
  t271 = extract<23:16>(v2048)
  t272 = extract<15:8>(v2048)
  t273 = extract<63:56>(v2049)
  t274 = extract<55:48>(v2049)
  t275 = extract<47:40>(v2049)
  t276 = extract<39:32>(v2049)
  t277 = extract<31:24>(v2049)
  t278 = extract<23:16>(v2049)
  t279 = extract<15:8>(v2049)
  t280 = extract<63:56>(v2055)
  t281 = extract<55:48>(v2055)
  t282 = extract<47:40>(v2055)
  t283 = extract<39:32>(v2055)
  t284 = extract<31:24>(v2055)
  t285 = extract<23:16>(v2055)
  t286 = extract<15:8>(v2055)
  t287 = extract<63:56>(v2054)
  t288 = extract<55:48>(v2054)
  t289 = extract<47:40>(v2054)
  t290 = extract<39:32>(v2054)
  t291 = extract<31:24>(v2054)
  t292 = extract<23:16>(v2054)
  t293 = extract<15:8>(v2054)
  t294 = extract<63:56>(v2051)
  t295 = extract<55:48>(v2051)
  t296 = extract<47:40>(v2051)
  t297 = extract<39:32>(v2051)
  t298 = extract<31:24>(v2051)
  t299 = extract<23:16>(v2051)
  t300 = extract<15:8>(v2051)
  t301 = extract<63:56>(v2247)
  t302 = extract<55:48>(v2247)
  t303 = extract<47:40>(v2247)
  t304 = extract<39:32>(v2247)
  t305 = extract<31:24>(v2247)
  t306 = extract<23:16>(v2247)
  t307 = extract<15:8>(v2247)
  t308 = extract<63:56>(v2058)
  t309 = extract<55:48>(v2058)
  t310 = extract<47:40>(v2058)
  t311 = extract<39:32>(v2058)
  t312 = extract<31:24>(v2058)
  t313 = extract<23:16>(v2058)
  t314 = extract<15:8>(v2058)
  t315 = extract<63:56>(v2053)
  t316 = extract<55:48>(v2053)
  t317 = extract<47:40>(v2053)
  t318 = extract<39:32>(v2053)
  t319 = extract<31:24>(v2053)
  t320 = extract<23:16>(v2053)
  t321 = extract<15:8>(v2053)
  t322 = extract<63:56>(v2057)
  t323 = extract<55:48>(v2057)
  t324 = extract<47:40>(v2057)
  t325 = extract<39:32>(v2057)
  t326 = extract<31:24>(v2057)
  t327 = extract<23:16>(v2057)
  t328 = extract<15:8>(v2057)
  t329 = extract<31:0>(v2984)
  t330 = extract<31:0>(v3068)
  t331 = extract<63:56>(v2807)
  t332 = extract<55:48>(v2807)
  t333 = extract<47:40>(v2807)
  t334 = extract<39:32>(v2807)
  t335 = extract<31:24>(v2807)
  t336 = extract<23:16>(v2807)
  t337 = extract<15:8>(v2807)
  t338 = extract<31:0>(v3150)
  t339 = extract<63:56>(v3075)
  t340 = extract<55:48>(v3075)
  t341 = extract<47:40>(v3075)
  t342 = extract<39:32>(v3075)
  t343 = extract<31:24>(v3075)
  t344 = extract<23:16>(v3075)
  t345 = extract<15:8>(v3075)
  t346 = extract<31:0>(v3258)
  t347 = (v3295 - v3302)
  t348 = (extract<31:0>(v3314) & extract<31:0>(v3237))
  t349 = extract<63:56>(v3317)
  t350 = extract<55:48>(v3317)
  t351 = extract<47:40>(v3317)
  t352 = extract<39:32>(v3317)
  t353 = extract<31:24>(v3316)
  t354 = extract<23:16>(v3316)
  t355 = extract<15:8>(v3316)
  t356 = extract<63:56>(v3339)
  t357 = extract<55:48>(v3339)
  t358 = extract<47:40>(v3339)
  t359 = extract<39:32>(v3339)
  t360 = extract<31:24>(v3339)
  t361 = extract<23:16>(v3339)
  t362 = extract<15:8>(v3339)
  t363 = extract<63:56>(v3360)
  t364 = extract<55:48>(v3360)
  t365 = extract<47:40>(v3360)
  t366 = extract<39:32>(v3360)
  t367 = extract<31:24>(v3360)
  t368 = extract<23:16>(v3360)
  t369 = extract<15:8>(v3360)
  t370 = extract<63:56>(v3383)
  t371 = extract<55:48>(v3383)
  t372 = extract<47:40>(v3383)
  t373 = extract<39:32>(v3383)
  t374 = extract<31:24>(v3383)
  t375 = extract<23:16>(v3383)
  t376 = extract<15:8>(v3383)
  t377 = extract<63:56>(v3404)
  t378 = extract<55:48>(v3404)
  t379 = extract<47:40>(v3404)
  t380 = extract<39:32>(v3404)
  t381 = extract<31:24>(v3404)
  t382 = extract<23:16>(v3404)
  t383 = extract<15:8>(v3404)
  t384 = extract<63:56>(v3478)
  t385 = extract<55:48>(v3478)
  t386 = extract<47:40>(v3478)
  t387 = extract<39:32>(v3478)
  t388 = extract<31:24>(v3478)
  t389 = extract<23:16>(v3478)
  t390 = extract<15:8>(v3478)
  t391 = extract<31:0>(v3379)
  t392 = (v3495 & 0x7ffffff)
  t393 = extract<31:24>(v3498)
  t394 = extract<23:16>(v3498)
  t395 = extract<15:8>(v3498)
  t396 = extract<31:0>((0x10 + v3379))
  t397 = (v3515 & 0x7ffffff)
  t398 = extract<63:56>(v3379)
  t399 = extract<55:48>(v3379)
  t400 = extract<47:40>(v3379)
  t401 = extract<39:32>(v3379)
  t402 = extract<31:24>(v3379)
  t403 = extract<23:16>(v3379)
  t404 = extract<15:8>(v3379)
  t405 = extract<63:56>(v3541)
  t406 = extract<55:48>(v3541)
  t407 = extract<47:40>(v3541)
  t408 = extract<39:32>(v3541)
  t409 = extract<31:24>(v3541)
  t410 = extract<23:16>(v3541)
  t411 = extract<15:8>(v3541)
  t412 = extract<31:0>(v3541)
  t413 = (v3559 & 0x7ffffff)
  t414 = extract<31:24>(v3562)
  t415 = extract<23:16>(v3562)
  t416 = extract<15:8>(v3562)
  t417 = (v3518 - v3498)
  t418 = (v3589 + zext<?>(v3583))
  t419 = (v3592 & 0x7ffffff)
  t420 = extract<63:56>(v3627)
  t421 = extract<55:48>(v3627)
  t422 = extract<47:40>(v3627)
  t423 = extract<39:32>(v3627)
  t424 = extract<31:24>(v3627)
  t425 = extract<23:16>(v3627)
  t426 = extract<15:8>(v3627)
  t427 = (v3617 - v3562)
  t428 = (extract<15:0>(v3627) + zext<?>(v3647))
  t429 = zext<?>(v3661)
  t430 = extract<63:56>(v3698)
  t431 = extract<55:48>(v3698)
  t432 = extract<47:40>(v3698)
  t433 = extract<39:32>(v3698)
  t434 = extract<31:24>(v3698)
  t435 = extract<23:16>(v3698)
  t436 = extract<15:8>(v3698)
  t437 = extract<31:0>((0x10 + v3713))
  t438 = (v3715 & 0x7ffffff)
  t439 = extract<63:56>(v3713)
  t440 = extract<55:48>(v3713)
  t441 = extract<47:40>(v3713)
  t442 = extract<39:32>(v3713)
  t443 = extract<31:24>(v3713)
  t444 = extract<23:16>(v3713)
  t445 = extract<15:8>(v3713)
  t446 = (v3718 - 0x10)
  t447 = (extract<31:0>(v3741) + extract<31:0>(v3763))
  t448 = (v3765 & 0x7ffffff)
  t449 = (extract<31:0>(v3813) & extract<31:0>(v3763))
  t450 = (v3815 + extract<31:0>(v3792))
  t451 = extract<63:56>(v4320)
  t452 = extract<55:48>(v4320)
  t453 = extract<47:40>(v4320)
  t454 = extract<39:32>(v4320)
  t455 = extract<31:24>(v4320)
  t456 = extract<23:16>(v4320)
  t457 = extract<15:8>(v4320)
  t458 = extract<63:56>(v4333)
  t459 = extract<55:48>(v4333)
  t460 = extract<47:40>(v4333)
  t461 = extract<39:32>(v4333)
  t462 = extract<31:24>(v4333)
  t463 = extract<23:16>(v4333)
  t464 = extract<15:8>(v4333)
  t465 = extract<63:56>(v4359)
  t466 = extract<55:48>(v4359)
  t467 = extract<47:40>(v4359)
  t468 = extract<39:32>(v4359)
  t469 = extract<31:24>(v4359)
  t470 = extract<23:16>(v4359)
  t471 = extract<15:8>(v4359)
  t472 = extract<63:56>(v4372)
  t473 = extract<55:48>(v4372)
  t474 = extract<47:40>(v4372)
  t475 = extract<39:32>(v4372)
  t476 = extract<31:24>(v4372)
  t477 = extract<23:16>(v4372)
  t478 = extract<15:8>(v4372)
  t479 = extract<63:56>(v4415)
  t480 = extract<55:48>(v4415)
  t481 = extract<47:40>(v4415)
  t482 = extract<39:32>(v4415)
  t483 = extract<31:24>(v4415)
  t484 = extract<23:16>(v4415)
  t485 = extract<15:8>(v4415)
  t486 = extract<63:56>(v4869)
  t487 = extract<55:48>(v4869)
  t488 = extract<47:40>(v4869)
  t489 = extract<39:32>(v4869)
  t490 = extract<31:24>(v4869)
  t491 = extract<23:16>(v4869)
  t492 = extract<15:8>(v4869)
  t493 = extract<31:0>((0x18 + v4560))
  t494 = (v4915 & 0x7ffffff)
  t495 = (v4920 - v3498)
  t496 = (extract<31:0>(v4936) + zext<?>(v4930))
  t497 = (0x7ffffff & v4938)
  t498 = (v4947 - v3562)
  t499 = (extract<15:0>(v4977) + zext<?>(v4971))
  t500 = zext<?>(v4996)
  t501 = extract<31:0>(v5221)
  t502 = extract<63:56>(v5327)
  t503 = extract<55:48>(v5327)
  t504 = extract<47:40>(v5327)
  t505 = extract<39:32>(v5327)
  t506 = extract<31:24>(v5327)
  t507 = extract<23:16>(v5327)
  t508 = extract<15:8>(v5327)
  t509 = extract<31:0>(v5853)
  t510 = extract<31:0>(v5908)
  t511 = extract<31:0>(v5983)
  t512 = extract<31:0>(v6120)
  t513 = (v6164 - v6171)
  t514 = extract<31:0>(v6211)
  t515 = extract<63:56>(v6248)
  t516 = extract<55:48>(v6248)
  t517 = extract<47:40>(v6248)
  t518 = extract<39:32>(v6248)
  t519 = extract<31:24>(v6248)
  t520 = extract<23:16>(v6248)
  t521 = extract<15:8>(v6248)
  t522 = extract<63:56>(v6738)
  t523 = extract<55:48>(v6738)
  t524 = extract<47:40>(v6738)
  t525 = extract<39:32>(v6738)
  t526 = extract<31:24>(v6738)
  t527 = extract<23:16>(v6738)
  t528 = extract<15:8>(v6738)
  t529 = extract<63:56>(v6769)
  t530 = extract<55:48>(v6769)
  t531 = extract<47:40>(v6769)
  t532 = extract<39:32>(v6769)
  t533 = extract<31:24>(v6769)
  t534 = extract<23:16>(v6769)
  t535 = extract<15:8>(v6769)
  t536 = extract<31:0>(v7398)
  t537 = extract<63:56>(v7427)
  t538 = extract<55:48>(v7427)
  t539 = extract<47:40>(v7427)
  t540 = extract<39:32>(v7427)
  t541 = extract<31:24>(v7427)
  t542 = extract<23:16>(v7427)
  t543 = extract<15:8>(v7427)
  t544 = extract<63:56>(v7440)
  t545 = extract<55:48>(v7440)
  t546 = extract<47:40>(v7440)
  t547 = extract<39:32>(v7440)
  t548 = extract<31:24>(v7440)
  t549 = extract<23:16>(v7440)
  t550 = extract<15:8>(v7440)
  t551 = extract<63:56>(v7342)
  t552 = extract<55:48>(v7342)
  t553 = extract<47:40>(v7342)
  t554 = extract<39:32>(v7342)
  t555 = extract<31:24>(v7342)
  t556 = extract<23:16>(v7342)
  t557 = extract<15:8>(v7342)
  t558 = extract<63:56>(v7370)
  t559 = extract<55:48>(v7370)
  t560 = extract<47:40>(v7370)
  t561 = extract<39:32>(v7370)
  t562 = extract<31:24>(v7370)
  t563 = extract<23:16>(v7370)
  t564 = extract<15:8>(v7370)
  t565 = extract<63:56>(v7649)
  t566 = extract<55:48>(v7649)
  t567 = extract<47:40>(v7649)
  t568 = extract<39:32>(v7649)
  t569 = extract<31:24>(v7649)
  t570 = extract<23:16>(v7649)
  t571 = extract<15:8>(v7649)
  t572 = (v7909 - v7900)
  t573 = (extract<31:0>(v7916) + zext<?>(v7925))
  t574 = extract<63:56>(v8035)
  t575 = extract<55:48>(v8035)
  t576 = extract<47:40>(v8035)
  t577 = extract<39:32>(v8035)
  t578 = extract<31:24>(v8035)
  t579 = extract<23:16>(v8035)
  t580 = extract<15:8>(v8035)
  t581 = extract<63:56>(v8279)
  t582 = extract<55:48>(v8279)
  t583 = extract<47:40>(v8279)
  t584 = extract<39:32>(v8279)
  t585 = extract<31:24>(v8279)
  t586 = extract<23:16>(v8279)
  t587 = extract<15:8>(v8279)
  t588 = extract<63:56>(v8558)
  t589 = extract<55:48>(v8558)
  t590 = extract<47:40>(v8558)
  t591 = extract<39:32>(v8558)
  t592 = extract<31:24>(v8558)
  t593 = extract<23:16>(v8558)
  t594 = extract<15:8>(v8558)
  t595 = extract<63:56>(v8562)
  t596 = extract<55:48>(v8562)
  t597 = extract<47:40>(v8562)
  t598 = extract<39:32>(v8562)
  t599 = extract<31:24>(v8562)
  t600 = extract<23:16>(v8562)
  t601 = extract<15:8>(v8562)
  t602 = extract<63:56>(v8582)
  t603 = extract<55:48>(v8582)
  t604 = extract<47:40>(v8582)
  t605 = extract<39:32>(v8582)
  t606 = extract<31:24>(v8582)
  t607 = extract<23:16>(v8582)
  t608 = extract<15:8>(v8582)
  t609 = extract<63:56>(v8578)
  t610 = extract<55:48>(v8578)
  t611 = extract<47:40>(v8578)
  t612 = extract<39:32>(v8578)
  t613 = extract<31:24>(v8578)
  t614 = extract<23:16>(v8578)
  t615 = extract<15:8>(v8578)
  t616 = extract<63:56>(v8536)
  t617 = extract<55:48>(v8536)
  t618 = extract<47:40>(v8536)
  t619 = extract<39:32>(v8536)
  t620 = extract<31:24>(v8536)
  t621 = extract<23:16>(v8536)
  t622 = extract<15:8>(v8536)
  t623 = extract<63:56>(v8570)
  t624 = extract<55:48>(v8570)
  t625 = extract<47:40>(v8570)
  t626 = extract<39:32>(v8570)
  t627 = extract<31:24>(v8570)
  t628 = extract<23:16>(v8570)
  t629 = extract<15:8>(v8570)
  t630 = extract<31:0>(v8729)
  t631 = extract<7:0>(v8905)
  t632 = (0x2 * extract<7:0>(v8905))
  t633 = (0x3 * extract<7:0>(v8905))
  t634 = (0x4 * extract<7:0>(v8905))
  t635 = (0x5 * extract<7:0>(v8905))
  t636 = (0x6 * extract<7:0>(v8905))
  t637 = (0x7 * extract<7:0>(v8905))
  t638 = (0x8 * extract<7:0>(v8905))
  t639 = (0x9 * extract<7:0>(v8905))
  t640 = (0xa * extract<7:0>(v8905))
  t641 = (0xb * extract<7:0>(v8905))
  t642 = (0xc * extract<7:0>(v8905))
  t643 = (0xd * extract<7:0>(v8905))
  t644 = (0xe * extract<7:0>(v8905))
  t645 = (0xf * extract<7:0>(v8905))
  t646 = (0x10 * extract<7:0>(v8905))
  t647 = (0x11 * extract<7:0>(v8905))
  t648 = (0x12 * extract<7:0>(v8905))
  t649 = (0x13 * extract<7:0>(v8905))
  t650 = (0x14 * extract<7:0>(v8905))
  t651 = (0x15 * extract<7:0>(v8905))
  t652 = (0x16 * extract<7:0>(v8905))
  t653 = (0x17 * extract<7:0>(v8905))
  t654 = (0x18 * extract<7:0>(v8905))
  t655 = (0x19 * extract<7:0>(v8905))
  t656 = (0x1a * extract<7:0>(v8905))
  t657 = (0x1b * extract<7:0>(v8905))
  t658 = (0x1c * extract<7:0>(v8905))
  t659 = (0x1d * extract<7:0>(v8905))
  t660 = (0x1e * extract<7:0>(v8905))
  t661 = (0x1f * extract<7:0>(v8905))
  t662 = (0x20 * extract<7:0>(v8905))
  t663 = (0x21 * extract<7:0>(v8905))
  t664 = (0x22 * extract<7:0>(v8905))
  t665 = (0x23 * extract<7:0>(v8905))
  t666 = (0x24 * extract<7:0>(v8905))
  t667 = (0x25 * extract<7:0>(v8905))
  t668 = (0x26 * extract<7:0>(v8905))
  t669 = (0x27 * extract<7:0>(v8905))
  t670 = (0x28 * extract<7:0>(v8905))
  t671 = (0x29 * extract<7:0>(v8905))
  t672 = (0x2a * extract<7:0>(v8905))
  t673 = (0x2b * extract<7:0>(v8905))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f7ba7e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e0d24e: mov rbp, rsp
    rbp = v2770;

    // 0x180e0d258: mov r10, r12
    r10 = v2673;

    // 0x180e0d25b: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180e0d267: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2247;

    // 0x180e0d26f: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180e0d28e: mov rcx, rsi
    rcx = v2828;

    // 0x180e0d291: mov r12, rsi
    r12 = v2828;

    // 0x180e0d2b1: setb r9b
    r9 = t1;

    // 0x180e0d2cc: mov r14, rdi
    r14 = v2885;

    // 0x180e0d2f7: setb bl
    rbx = t2;

    // 0x180e0d307: mov r8, r11
    r8 = v2807;

    // 0x180e0d30a: xor r8, rdi
    r8 = t3;

    // 0x180e0d30d: imul r8, rdi
    r8 = t4;

    // 0x180e0d313: mov r13, rdx
    r13 = v2809;

    // 0x180e0d31c: mov rdx, r8
    rdx = v2957;

    // 0x180e0d322: shr rdx, cl
    rdx = t5;

    // 0x180e0d325: or bl, r14b
    rbx = t2;

    // 0x180e0d328: mov r14, r8
    r14 = v2957;

    // 0x180e0d32b: shr r14, 0x20
    r14 = t6;

    // 0x180e0d32f: mov ecx, edx
    rcx = t7;

    // 0x180e0d331: shr r14, cl
    r14 = t8;

    // 0x180e0d337: imul rcx, rsi
    rcx = v2844;

    // 0x180e0d342: xor r14, r8
    r14 = t9;

    // 0x180e0d34f: mov rsi, r11
    rsi = v2807;

    // 0x180e0d352: xor rsi, rax
    rsi = t10;

    // 0x180e0d355: imul rsi, rax
    rsi = t11;

    // 0x180e0d359: mov rdx, rsi
    rdx = v3060;

    // 0x180e0d35f: shr rdx, cl
    rdx = t12;

    // 0x180e0d362: imul r14, rdi
    r14 = t13;

    // 0x180e0d366: mov rdi, rsi
    rdi = v3060;

    // 0x180e0d369: shr rdi, 0x20
    rdi = t14;

    // 0x180e0d36d: mov ecx, edx
    rcx = t15;

    // 0x180e0d36f: shr rdi, cl
    rdi = t16;

    // 0x180e0d372: xor rdi, rsi
    rdi = t17;

    // 0x180e0d375: imul rdi, rax
    rdi = t18;

    // 0x180e0d379: xor rdi, r14
    rdi = t19;

    // 0x180e0d386: mov rsi, r11
    rsi = v2807;

    // 0x180e0d38d: xor rsi, rax
    rsi = t20;

    // 0x180e0d390: imul rsi, rax
    rsi = t21;

    // 0x180e0d394: mov rdx, rsi
    rdx = v3138;

    // 0x180e0d3a1: shr rdx, cl
    rdx = t22;

    // 0x180e0d3ae: xor r8, rdi
    r8 = t23;

    // 0x180e0d3b1: mov rdi, rsi
    rdi = v3138;

    // 0x180e0d3b4: shr rdi, 0x20
    rdi = t24;

    // 0x180e0d3b8: mov ecx, edx
    rcx = t25;

    // 0x180e0d3ba: shr rdi, cl
    rdi = t26;

    // 0x180e0d3bd: xor rdi, rsi
    rdi = t27;

    // 0x180e0d3c0: imul rdi, rax
    rdi = t28;

    // 0x180e0d3c8: xor rdi, r14
    rdi = t29;

    // 0x180e0d3d5: xor rcx, rdi
    rcx = t30;

    // 0x180e0d3da: or rcx, r8
    rcx = t31;

    // 0x180e0d3dd: sete al
    rax = t32;

    // 0x180e0d3ea: mov rdi, r11
    rdi = v2807;

    // 0x180e0d3ed: xor rdi, rsi
    rdi = t33;

    // 0x180e0d3f0: imul rdi, rsi
    rdi = t34;

    // 0x180e0d3f4: mov rdx, rdi
    rdx = v3250;

    // 0x180e0d3fa: shr rdx, cl
    rdx = t35;

    // 0x180e0d3fd: mov r8, rdi
    r8 = v3250;

    // 0x180e0d400: shr r8, 0x20
    r8 = t36;

    // 0x180e0d404: mov ecx, edx
    rcx = t37;

    // 0x180e0d406: shr r8, cl
    r8 = t38;

    // 0x180e0d409: xor r8, rdi
    r8 = t39;

    // 0x180e0d40c: imul r8, rsi
    r8 = t40;

    // 0x180e0d410: xor r8, r14
    r8 = t41;

    // 0x180e0d425: sete cl
    rcx = t42;

    // 0x180e0d428: and ecx, eax
    rcx = t43;

    // 0x180e0d431: mov rax, qword ptr [r10 + 0x120]
    rax = v2058;

    // 0x180e0d438: mov rdx, rcx
    rdx = v3317;

    // 0x180e0d43b: imul rdx, rax
    rdx = t44;

    // 0x180e0d450: imul rsi, rdx
    rsi = t45;

    // 0x180e0d454: sub rsi, rax
    rsi = t46;

    // 0x180e0d45e: mov rcx, rax
    rcx = v3335;

    // 0x180e0d461: mov rax, qword ptr [r10 + 0xb8]
    rax = v2054;

    // 0x180e0d468: add rax, rsi
    rax = t47;

    // 0x180e0d472: mov rax, qword ptr [r10 + 0x78]
    rax = v2048;

    // 0x180e0d476: add rax, rsi
    rax = t48;

    // 0x180e0d480: mov rdi, r12
    rdi = v2832;

    // 0x180e0d483: mov rax, r12
    rax = v2832;

    // 0x180e0d486: sub rax, rcx
    rax = t49;

    // 0x180e0d489: mov rdx, rax
    rdx = v3427;

    // 0x180e0d4ab: imul rdx, rax
    rdx = v3435;

    // 0x180e0d4bb: mov esi, ecx
    rsi = t50;

    // 0x180e0d4bd: and esi, edx
    rsi = t51;

    // 0x180e0d4bf: mov r9d, esi
    r9 = t51;

    // 0x180e0d4c5: lea r12d, [rcx + 0x10]
    r12 = t52;

    // 0x180e0d4c9: and r12d, edx
    r12 = t53;

    // 0x180e0d4cc: mov r11, rcx
    r11 = v3379;

    // 0x180e0d4cf: mov rsi, rcx
    rsi = v3379;

    // 0x180e0d4d6: shr r11, 0x1b
    r11 = t54;

    // 0x180e0d4de: mov ecx, r11d
    rcx = t55;

    // 0x180e0d4e1: and ecx, edx
    rcx = t56;

    // 0x180e0d4e3: mov ebx, ecx
    rbx = t56;

    // 0x180e0d4f1: mov ecx, r11d
    rcx = t57;

    // 0x180e0d4f4: adc ecx, 0
    rcx = t58;

    // 0x180e0d4f7: mov edx, ecx
    rdx = t58;

    // 0x180e0d4f9: shl rcx, 0x1b
    rcx = t59;

    // 0x180e0d4fd: or r12, rcx
    r12 = t60;

    // 0x180e0d500: and edx, r8d
    rdx = t61;

    // 0x180e0d503: mov rcx, rsi
    rcx = v3528;

    // 0x180e0d506: shr rcx, 0x36
    rcx = t62;

    // 0x180e0d510: adc cx, 0
    rcx = t63;

    // 0x180e0d514: movzx ecx, cx
    rcx = t64;

    // 0x180e0d517: shl rcx, 0x36
    rcx = t65;

    // 0x180e0d525: and r12, r9
    r12 = t66;

    // 0x180e0d528: or r12, rcx
    r12 = t67;

    // 0x180e0d52b: mov rcx, rdi
    rcx = v3423;

    // 0x180e0d52e: sub rcx, r12
    rcx = t68;

    // 0x180e0d531: imul rcx, rax
    rcx = v3690;

    // 0x180e0d539: mov rcx, qword ptr [r10 + 8]
    rcx = v2059;

    // 0x180e0d53d: lea r11d, [rcx + 0x10]
    r11 = t69;

    // 0x180e0d541: and r11d, r8d
    r11 = t70;

    // 0x180e0d544: mov rax, rcx
    rax = v3713;

    // 0x180e0d547: mov rsi, rcx
    rsi = v3713;

    // 0x180e0d551: shr rax, 0x1b
    rax = t71;

    // 0x180e0d55b: setb cl
    rcx = t72;

    // 0x180e0d55e: add eax, ecx
    rax = t73;

    // 0x180e0d560: mov rdx, rax
    rdx = v3766;

    // 0x180e0d563: shl rdx, 0x1b
    rdx = t74;

    // 0x180e0d567: or r11, rdx
    r11 = t75;

    // 0x180e0d56a: mov rdx, rsi
    rdx = v3728;

    // 0x180e0d56d: shr rdx, 0x36
    rdx = t76;

    // 0x180e0d578: sete sil
    rsi = t77;

    // 0x180e0d57c: and esi, ecx
    rsi = t78;

    // 0x180e0d57e: add esi, edx
    rsi = t79;

    // 0x180e0d580: shl rsi, 0x36
    rsi = t80;

    // 0x180e0d584: and r11, r9
    r11 = t81;

    // 0x180e0d587: sub r11, rdi
    r11 = t82;

    // 0x180e0d58a: add r11, rsi
    r11 = t83;

    // 0x180e0d5a1: mov rax, qword ptr [r10 + 0xc0]
    rax = v2398;

    // 0x180e0d5c4: mov rax, qword ptr [r10 + 0x170]
    rax = v2411;

    // 0x180e0d5de: mov rsi, rdx
    rsi = v3940;

    // 0x180e0d5e1: xor rsi, rax
    rsi = v3942;

    // 0x180e0d5f3: mov r15, rsi
    r15 = v3953;

    // 0x180e0d5ff: mov r8, rsi
    r8 = v3953;

    // 0x180e0d626: mov rsi, rdx
    rsi = v3940;

    // 0x180e0d629: xor rsi, r9
    rsi = v4028;

    // 0x180e0d630: mov r14, rsi
    r14 = v4039;

    // 0x180e0d63d: mov rax, rsi
    rax = v4039;

    // 0x180e0d65e: mov r14, rdx
    r14 = v3940;

    // 0x180e0d661: xor r14, rbx
    r14 = v4094;

    // 0x180e0d668: mov rsi, r14
    rsi = v4105;

    // 0x180e0d682: mov r8, r14
    r8 = v4105;

    // 0x180e0d6aa: mov r13, qword ptr [rbp - 0x18]
    r13 = v3882;

    // 0x180e0d6b8: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3927;

    // 0x180e0d6e5: xor rdx, r9
    rdx = v4235;

    // 0x180e0d6ec: mov rsi, rdx
    rsi = v4244;

    // 0x180e0d6f5: mov r10, rdx
    r10 = v4244;

    // 0x180e0d718: mov rax, qword ptr [rbp - 0xe0]
    rax = v2792;

    // 0x180e0d71f: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x180e0d729: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x180e0d731: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x180e0d74d: mov rcx, qword ptr [rax + 0xa0]
    rcx = v2055;

    // 0x180e0d75b: mov rcx, qword ptr [rax + 0xc8]
    rcx = v2051;

    // 0x180e0d793: mov rsi, qword ptr [rax + 0x178]
    rsi = v2057;

    // 0x180e0d7d5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3023;

    // 0x180e0d7f8: sub rdi, r11
    rdi = v4495;

    // 0x180e0d816: add rsi, r15
    rsi = v4513;

    // 0x180e0d819: mov rax, qword ptr [rbp - 0xe8]
    rax = v3478;

    // 0x180e0d820: mov r15, qword ptr [rbp - 0x48]
    r15 = v3379;

    // 0x180e0d82a: mov rax, qword ptr [rbp - 0x28]
    rax = v3698;

    // 0x180e0d839: mov r9, qword ptr [rbp - 0x50]
    r9 = v3454;

    // 0x180e0d84d: mov rax, rdx
    rax = v4413;

    // 0x180e0d850: sub rax, r8
    rax = v4589;

    // 0x180e0d85f: mov rdi, rcx
    rdi = v4411;

    // 0x180e0d862: sbb rdi, r10
    rdi = v4612;

    // 0x180e0d86d: add rax, r8
    rax = v4576;

    // 0x180e0d887: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2963;

    // 0x180e0d891: mov rax, qword ptr [rbp - 0x98]
    rax = v3908;

    // 0x180e0d8a8: mov rax, qword ptr [rbp - 0xb0]
    rax = v3713;

    // 0x180e0d8b6: sub rax, r8
    rax = t84;

    // 0x180e0d8c1: sub r9, rax
    r9 = v4697;

    // 0x180e0d8d5: add rdi, r10
    rdi = v4715;

    // 0x180e0d8e1: lea r9, [r11 + r8]
    r9 = v4683;

    // 0x180e0d8e5: add rax, r8
    rax = v4683;

    // 0x180e0d8e8: mov r11, r8
    r11 = v4683;

    // 0x180e0d8eb: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3454;

    // 0x180e0d8ff: sub rdx, r8
    rdx = v4413;

    // 0x180e0d90e: sbb rcx, r10
    rcx = v4411;

    // 0x180e0d91f: add rdx, r8
    rdx = v4757;

    // 0x180e0d938: mov rax, qword ptr [rbp - 0x28]
    rax = v3698;

    // 0x180e0d93c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4415;

    // 0x180e0d964: mov r9, qword ptr [rbp - 0x38]
    r9 = v2917;

    // 0x180e0d96c: lea eax, [r15 + 0x18]
    rax = t85;

    // 0x180e0d975: and eax, esi
    rax = t86;

    // 0x180e0d97a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3541;

    // 0x180e0d97e: adc edx, 0
    rdx = t87;

    // 0x180e0d981: and esi, edx
    rsi = t88;

    // 0x180e0d983: shl rdx, 0x1b
    rdx = t89;

    // 0x180e0d987: or rax, rdx
    rax = t90;

    // 0x180e0d98d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3627;

    // 0x180e0d991: adc dx, 0
    rdx = t91;

    // 0x180e0d99f: and rax, rsi
    rax = t92;

    // 0x180e0d9a2: movzx edx, dx
    rdx = t93;

    // 0x180e0d9a5: shl rdx, 0x36
    rdx = t94;

    // 0x180e0d9a9: sub rax, r11
    rax = t95;

    // 0x180e0d9ac: add rax, rdx
    rax = t96;

    // 0x180e0d9af: sub rax, rcx
    rax = v5015;

    // 0x180e0d9b2: mov r13, qword ptr [rbp - 0x20]
    r13 = v2885;

    // 0x180e0d9ba: add rax, rcx
    rax = v4911;

    // 0x180e0d9bd: lea rcx, [rax + rbp]
    rcx = v2782;

    // 0x180e0d9cf: mov r10, qword ptr [rbp - 0x78]
    r10 = v2807;

    // 0x180e0d9d3: mov rdx, r10
    rdx = v5067;

    // 0x180e0d9d6: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4471;

    // 0x180e0d9dd: sub rdx, rsi
    rdx = v5069;

    // 0x180e0d9e4: add rdx, rsi
    rdx = v5071;

    // 0x180e0da05: mov r12, r14
    r12 = v4652;

    // 0x180e0da1c: mov rax, r11
    rax = v4749;

    // 0x180e0da1f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3882;

    // 0x180e0da29: sub rax, rcx
    rax = v5158;

    // 0x180e0da3c: add rdx, rcx
    rdx = v5184;

    // 0x180e0da4d: xor r10, rax
    r10 = t97;

    // 0x180e0da50: imul r10, rax
    r10 = t98;

    // 0x180e0da54: mov rsi, r10
    rsi = v5213;

    // 0x180e0da5d: shr rsi, cl
    rsi = t99;

    // 0x180e0da60: add rdx, rdi
    rdx = v5192;

    // 0x180e0da63: mov r8, r10
    r8 = v5213;

    // 0x180e0da66: mov rdi, r10
    rdi = v5213;

    // 0x180e0da69: shr r8, 0x20
    r8 = t100;

    // 0x180e0da6d: mov ecx, esi
    rcx = t101;

    // 0x180e0da6f: shr r8, cl
    r8 = t102;

    // 0x180e0da8a: mov r10, rcx
    r10 = v5259;

    // 0x180e0da8d: mov r11, rcx
    r11 = v5259;

    // 0x180e0da90: xor r10, rdx
    r10 = v5261;

    // 0x180e0da9d: mov rsi, r10
    rsi = v5274;

    // 0x180e0daa5: xor r8, rdi
    r8 = t103;

    // 0x180e0daa8: mov rdi, r10
    rdi = v5274;

    // 0x180e0dab4: imul r8, rax
    r8 = t104;

    // 0x180e0dab8: xor r8, qword ptr [rbp - 0x40]
    r8 = t105;

    // 0x180e0dac3: xor rdi, r10
    rdi = v5274;

    // 0x180e0dad0: mov r10, r11
    r10 = v5265;

    // 0x180e0dad3: xor r10, rax
    r10 = v5352;

    // 0x180e0dada: mov rsi, r10
    rsi = v5363;

    // 0x180e0dae6: mov rdx, r10
    rdx = v5363;

    // 0x180e0daf2: xor rdx, r10
    rdx = v5363;

    // 0x180e0db06: mov r10, r11
    r10 = v5265;

    // 0x180e0db09: mov r15, r11
    r15 = v5265;

    // 0x180e0db0c: xor r10, rax
    r10 = v5418;

    // 0x180e0db13: mov rsi, r10
    rsi = v5431;

    // 0x180e0db28: mov r11, rcx
    r11 = v5448;

    // 0x180e0db2f: mov rdi, r10
    rdi = v5431;

    // 0x180e0db60: add rdi, r8
    rdi = t106;

    // 0x180e0db63: imul rdi, qword ptr [rbp - 0xb8]
    rdi = t107;

    // 0x180e0db6e: mov r8, r9
    r8 = v4909;

    // 0x180e0db82: sub rax, rdi
    rax = t108;

    // 0x180e0db89: mov rcx, r11
    rcx = v5455;

    // 0x180e0db9d: mov r14, r15
    r14 = v5422;

    // 0x180e0dba0: mov r9, r15
    r9 = v5422;

    // 0x180e0dba7: xor r14, r11
    r14 = v5585;

    // 0x180e0dbae: mov rsi, r14
    rsi = v5609;

    // 0x180e0dbb6: mov r15, r14
    r15 = v5609;

    // 0x180e0dbc2: xor r15, r14
    r15 = v5609;

    // 0x180e0dbcc: mov r14, r8
    r14 = v5653;

    // 0x180e0dbe8: mov r8, rcx
    r8 = v5696;

    // 0x180e0dbf5: mov r11, r9
    r11 = v5589;

    // 0x180e0dbf8: xor r11, r10
    r11 = v5700;

    // 0x180e0dbff: mov rsi, r11
    rsi = v5711;

    // 0x180e0dc0b: mov r9, r11
    r9 = v5711;

    // 0x180e0dc1a: mov r14, r8
    r14 = v5746;

    // 0x180e0dc21: xor r9, r11
    r9 = v5711;

    // 0x180e0dc2f: add rax, rdi
    rax = v5534;

    // 0x180e0dc32: mov rdi, r9
    rdi = v5777;

    // 0x180e0dc35: sub rdi, rax
    rdi = t109;

    // 0x180e0dc42: mov r8, qword ptr [rbp - 0x48]
    r8 = v3379;

    // 0x180e0dc46: mov r11, r8
    r11 = v5815;

    // 0x180e0dc49: xor r11, r10
    r11 = t110;

    // 0x180e0dc4c: imul r11, r10
    r11 = t111;

    // 0x180e0dc50: mov r9, r12
    r9 = v5122;

    // 0x180e0dc5c: mov rsi, r11
    rsi = v5826;

    // 0x180e0dc61: shr rsi, cl
    rsi = t112;

    // 0x180e0dc6e: add rdx, rdi
    rdx = t113;

    // 0x180e0dc71: mov rdi, r11
    rdi = v5826;

    // 0x180e0dc74: shr rdi, 0x20
    rdi = t114;

    // 0x180e0dc78: mov ecx, esi
    rcx = t115;

    // 0x180e0dc7a: shr rdi, cl
    rdi = t116;

    // 0x180e0dc87: mov r12, r8
    r12 = v5815;

    // 0x180e0dc8a: xor r12, r15
    r12 = t117;

    // 0x180e0dc8d: imul r12, r15
    r12 = t118;

    // 0x180e0dc91: mov rsi, r12
    rsi = v5900;

    // 0x180e0dc96: shr rsi, cl
    rsi = t119;

    // 0x180e0dc9d: add rdx, rax
    rdx = v5795;

    // 0x180e0dca0: mov rax, r12
    rax = v5900;

    // 0x180e0dca3: shr rax, 0x20
    rax = t120;

    // 0x180e0dca7: mov ecx, esi
    rcx = t121;

    // 0x180e0dca9: shr rax, cl
    rax = t122;

    // 0x180e0dcac: xor rdi, r11
    rdi = t123;

    // 0x180e0dcaf: imul rdi, r10
    rdi = t124;

    // 0x180e0dcb3: xor rax, r12
    rax = t125;

    // 0x180e0dcc0: mov r11, r8
    r11 = v5815;

    // 0x180e0dcc3: xor r11, r10
    r11 = t126;

    // 0x180e0dcc6: imul r11, r10
    r11 = t127;

    // 0x180e0dcca: mov rsi, r11
    rsi = v5975;

    // 0x180e0dccf: shr rsi, cl
    rsi = t128;

    // 0x180e0dcd2: imul rax, r15
    rax = t129;

    // 0x180e0dcd6: xor rdi, rax
    rdi = t130;

    // 0x180e0dcd9: mov r15, r11
    r15 = v5975;

    // 0x180e0dcdc: shr r15, 0x20
    r15 = t131;

    // 0x180e0dce0: mov ecx, esi
    rcx = t132;

    // 0x180e0dce2: shr r15, cl
    r15 = t133;

    // 0x180e0dcef: xor rcx, rdi
    rcx = t134;

    // 0x180e0dcf2: xor r15, r11
    r15 = t135;

    // 0x180e0dcf5: imul r15, r10
    r15 = t136;

    // 0x180e0dcf9: xor r15, rax
    r15 = t137;

    // 0x180e0dd06: xor rsi, r15
    rsi = t138;

    // 0x180e0dd19: sub r9, rdx
    r9 = t139;

    // 0x180e0dd28: or rsi, rcx
    rsi = t140;

    // 0x180e0dd2b: sete r10b
    r10 = t141;

    // 0x180e0dd39: mov r15, r8
    r15 = v5815;

    // 0x180e0dd3c: xor r15, r11
    r15 = t142;

    // 0x180e0dd3f: imul r15, r11
    r15 = t143;

    // 0x180e0dd43: mov rsi, r15
    rsi = v6112;

    // 0x180e0dd48: shr rsi, cl
    rsi = t144;

    // 0x180e0dd4e: mov r12, r15
    r12 = v6112;

    // 0x180e0dd51: shr r12, 0x20
    r12 = t145;

    // 0x180e0dd55: mov ecx, esi
    rcx = t146;

    // 0x180e0dd57: shr r12, cl
    r12 = t147;

    // 0x180e0dd5a: xor r12, r15
    r12 = t148;

    // 0x180e0dd5d: imul r12, r11
    r12 = t149;

    // 0x180e0dd61: xor r12, rax
    r12 = t150;

    // 0x180e0dd73: sete sil
    rsi = t151;

    // 0x180e0dd77: mov r14, rsi
    r14 = v6188;

    // 0x180e0dd84: mov r12, r8
    r12 = v5815;

    // 0x180e0dd87: xor r12, r11
    r12 = t152;

    // 0x180e0dd8a: imul r12, r11
    r12 = t153;

    // 0x180e0dd8e: mov rsi, r12
    rsi = v6203;

    // 0x180e0dd93: shr rsi, cl
    rsi = t154;

    // 0x180e0dd96: mov rdi, r12
    rdi = v6203;

    // 0x180e0dd99: shr rdi, 0x20
    rdi = t155;

    // 0x180e0dd9d: mov ecx, esi
    rcx = t156;

    // 0x180e0dd9f: shr rdi, cl
    rdi = t157;

    // 0x180e0dda2: xor rdi, r12
    rdi = t158;

    // 0x180e0dda5: imul rdi, r11
    rdi = t159;

    // 0x180e0dda9: xor rdi, rax
    rdi = t160;

    // 0x180e0ddb0: mov r11, rdi
    r11 = v6248;

    // 0x180e0ddb3: sub r11, rdx
    r11 = t161;

    // 0x180e0ddb6: sub r11, r9
    r11 = v6268;

    // 0x180e0ddc3: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3927;

    // 0x180e0ddca: mov r12, r8
    r12 = v6286;

    // 0x180e0ddcd: xor r12, r13
    r12 = v6284;

    // 0x180e0ddd4: mov rsi, r12
    rsi = v6297;

    // 0x180e0dde9: add rax, r11
    rax = t162;

    // 0x180e0ddec: mov r11, r12
    r11 = v6297;

    // 0x180e0ddff: mov r15, r14
    r15 = v6344;

    // 0x180e0de0f: mov rsi, r8
    rsi = v6286;

    // 0x180e0de12: xor rsi, rdi
    rsi = v6360;

    // 0x180e0de19: mov r12, rsi
    r12 = v6371;

    // 0x180e0de25: mov r10, rsi
    r10 = v6371;

    // 0x180e0de46: mov r12, r8
    r12 = v6286;

    // 0x180e0de49: mov r14, r8
    r14 = v6286;

    // 0x180e0de4c: xor r12, rdi
    r12 = v6426;

    // 0x180e0de53: mov rsi, r12
    rsi = v6439;

    // 0x180e0de68: mov r11, r12
    r11 = v6439;

    // 0x180e0de74: xor r11, r12
    r11 = v6439;

    // 0x180e0de88: mov r12, r14
    r12 = v6430;

    // 0x180e0de8b: xor r12, r8
    r12 = v6499;

    // 0x180e0de92: mov rsi, r12
    rsi = v6510;

    // 0x180e0deaa: mov r11, r12
    r11 = v6510;

    // 0x180e0ded1: mov rbx, r15
    rbx = v6351;

    // 0x180e0dede: lea rcx, [rdx + r9]
    rcx = v5919;

    // 0x180e0dee2: add rcx, rax
    rcx = v6608;

    // 0x180e0deef: sub rdi, rcx
    rdi = t163;

    // 0x180e0def2: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3454;

    // 0x180e0df01: add rcx, rdi
    rcx = v6610;

    // 0x180e0df0e: sub r8, rcx
    r8 = t164;

    // 0x180e0df11: add rdx, qword ptr [rbp - 0xf0]
    rdx = t165;

    // 0x180e0df18: add rdx, r9
    rdx = v6670;

    // 0x180e0df1b: add rdx, rax
    rdx = v6678;

    // 0x180e0df1e: add rdx, rdi
    rdx = v6686;

    // 0x180e0df2b: add rcx, rdx
    rcx = t166;

    // 0x180e0df2e: mov rax, qword ptr [rbp - 0x10]
    rax = v4528;

    // 0x180e0df38: mov rdx, rax
    rdx = v6714;

    // 0x180e0df3f: add rcx, r8
    rcx = v6704;

    // 0x180e0df50: mov rax, qword ptr [rbp - 0xb0]
    rax = v3713;

    // 0x180e0df57: imul rcx, rax
    rcx = t167;

    // 0x180e0df5f: add rcx, rax
    rcx = v6759;

    // 0x180e0df71: mov rdx, rax
    rdx = v6788;

    // 0x180e0df74: or rdx, rdi
    rdx = v6790;

    // 0x180e0df77: add rdi, rax
    rdi = v6790;

    // 0x180e0df7d: lea r8, [rax + rdx]
    r8 = v6809;

    // 0x180e0dfa7: or rdx, rax
    rdx = v6846;

    // 0x180e0dfaa: mov rdi, rdx
    rdi = v6876;

    // 0x180e0dfad: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3317;

    // 0x180e0dfd4: add rax, rdx
    rax = v6876;

    // 0x180e0dfd7: sub r10, rdx
    r10 = v6899;

    // 0x180e0dfe4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4320;

    // 0x180e0dfe8: imul rdi, rcx
    rdi = t168;

    // 0x180e0dfec: add rdi, r10
    rdi = v6923;

    // 0x180e0dfef: add r10, rcx
    r10 = v6921;

    // 0x180e0dff2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5746;

    // 0x180e0dff6: or rcx, qword ptr [rbp - 0x28]
    rcx = v5542;

    // 0x180e0dffe: mov rdx, rcx
    rdx = v6945;

    // 0x180e0e001: add rax, rdi
    rax = v6952;

    // 0x180e0e004: sub r10, rdi
    r10 = v6935;

    // 0x180e0e011: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2963;

    // 0x180e0e01b: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4333;

    // 0x180e0e022: sub rcx, r11
    rcx = t169;

    // 0x180e0e02f: add rcx, rdi
    rcx = t170;

    // 0x180e0e032: imul r8, rcx
    r8 = t171;

    // 0x180e0e036: mov r12, rcx
    r12 = v6997;

    // 0x180e0e046: add r11, r8
    r11 = t172;

    // 0x180e0e049: sub r9, r11
    r9 = t173;

    // 0x180e0e056: add r13, r9
    r13 = t174;

    // 0x180e0e061: mov r14, qword ptr [rbp - 0x90]
    r14 = v4359;

    // 0x180e0e068: sub r14, r11
    r14 = t175;

    // 0x180e0e06b: sub r14, r13
    r14 = v7063;

    // 0x180e0e06e: add r14, rdi
    r14 = t176;

    // 0x180e0e071: sub r12, r8
    r12 = t177;

    // 0x180e0e074: mov r15, qword ptr [rbp - 0x30]
    r15 = v6630;

    // 0x180e0e078: mov rdi, r15
    rdi = v7095;

    // 0x180e0e07b: or rdi, rbx
    rdi = v6590;

    // 0x180e0e07e: or rdi, qword ptr [rbp - 0x10]
    rdi = v6714;

    // 0x180e0e082: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6075;

    // 0x180e0e08a: sub r12, r13
    r12 = v7087;

    // 0x180e0e08d: sub r12, r14
    r12 = v7119;

    // 0x180e0e094: or rdi, rsi
    rdi = v7113;

    // 0x180e0e0a2: add r10, rax
    r10 = v6958;

    // 0x180e0e0af: imul rax, qword ptr [rbp - 0x180]
    rax = t178;

    // 0x180e0e0b7: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3360;

    // 0x180e0e0be: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5422;

    // 0x180e0e0c2: lea r8, [rcx + rdi]
    r8 = v7175;

    // 0x180e0e0c6: add rcx, qword ptr [rbp - 0xb0]
    rcx = t179;

    // 0x180e0e0cd: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3379;

    // 0x180e0e0d1: add rax, rdi
    rax = t180;

    // 0x180e0e0d8: add rax, r8
    rax = v7191;

    // 0x180e0e0db: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3383;

    // 0x180e0e0e2: sub rdx, r8
    rdx = v7211;

    // 0x180e0e0e5: mov r9, qword ptr [rbp - 0x178]
    r9 = v3404;

    // 0x180e0e0ec: sub r9, r8
    r9 = v7221;

    // 0x180e0e0ef: sub rcx, r8
    rcx = v7181;

    // 0x180e0e0f6: add rax, rdx
    rax = v7203;

    // 0x180e0e0f9: sub r9, rdx
    r9 = v7223;

    // 0x180e0e0fc: sub rcx, rdx
    rcx = v7231;

    // 0x180e0e0ff: mov r8, r9
    r8 = v7251;

    // 0x180e0e10d: add rax, r8
    rax = v7243;

    // 0x180e0e110: sub rcx, r8
    rcx = v7259;

    // 0x180e0e113: sub r9, r8
    r9 = v7251;

    // 0x180e0e11a: mov rsi, r15
    rsi = v7095;

    // 0x180e0e11d: add rax, rcx
    rax = v7284;

    // 0x180e0e120: sub r9, rcx
    r9 = v7300;

    // 0x180e0e128: add r9, rax
    r9 = v7314;

    // 0x180e0e12b: mov rcx, r9
    rcx = v7334;

    // 0x180e0e12e: add r13, r11
    r13 = v7020;

    // 0x180e0e131: add r13, r14
    r13 = v7344;

    // 0x180e0e13e: add r8, r13
    r8 = t181;

    // 0x180e0e141: add r8, r12
    r8 = v7362;

    // 0x180e0e144: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5678;

    // 0x180e0e14c: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2963;

    // 0x180e0e158: mov r11b, byte ptr [rbp - 2]
    r11 = t182;

    // 0x180e0e15c: mov r9d, r11d
    r9 = t183;

    // 0x180e0e15f: or r9b, al
    r9 = t184;

    // 0x180e0e166: mov r13, qword ptr [rbp - 0xe8]
    r13 = v3478;

    // 0x180e0e16d: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4415;

    // 0x180e0e179: mov r13, qword ptr [rbp - 0xe0]
    r13 = v2792;

    // 0x180e0e180: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6738;

    // 0x180e0e188: mov rdx, qword ptr [rbp - 0x110]
    rdx = v6769;

    // 0x180e0e1a2: setne cl
    rcx = t185;

    // 0x180e0e1a5: or cl, r11b
    rcx = t185;

    // 0x180e0e1a8: and cl, r9b
    rcx = t185;

    // 0x180e0e1af: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7139;

    // 0x180e0e1b6: or r10, rdi
    r10 = v7502;

    // 0x180e0e1c3: imul rcx, r10
    rcx = v7513;

    // 0x180e0e1dc: mov rcx, r14
    rcx = v7387;

    // 0x180e0e1e4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5422;

    // 0x180e0e1fc: mov r8, qword ptr [rbp - 0x138]
    r8 = v4372;

    // 0x180e0e203: imul rcx, r8
    rcx = t186;

    // 0x180e0e207: sub r8, rdx
    r8 = v7571;

    // 0x180e0e20a: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3317;

    // 0x180e0e211: mov r9, r15
    r9 = v7585;

    // 0x180e0e214: imul r9, r8
    r9 = t187;

    // 0x180e0e218: sub rcx, rdx
    rcx = v7573;

    // 0x180e0e21b: sub rcx, r9
    rcx = t188;

    // 0x180e0e223: add rdx, r9
    rdx = v7589;

    // 0x180e0e226: sub r8, r9
    r8 = t189;

    // 0x180e0e229: add rdx, rcx
    rdx = v7613;

    // 0x180e0e22c: sub r8, rcx
    r8 = v7621;

    // 0x180e0e233: add r8, rdx
    r8 = v7629;

    // 0x180e0e23d: mov r8, qword ptr [rbp - 0x140]
    r8 = v4398;

    // 0x180e0e244: mov r9, qword ptr [rbp - 0x128]
    r9 = v4576;

    // 0x180e0e24b: sub r8, r9
    r8 = v7668;

    // 0x180e0e24e: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4385;

    // 0x180e0e255: mov r11, qword ptr [rbp - 0x120]
    r11 = v4599;

    // 0x180e0e25c: sbb rdx, r11
    rdx = v7680;

    // 0x180e0e280: or rax, rbx
    rax = v7726;

    // 0x180e0e283: or rax, rsi
    rax = v7733;

    // 0x180e0e286: or rcx, rax
    rcx = v7740;

    // 0x180e0e28d: mov rsi, rdx
    rsi = v7754;

    // 0x180e0e290: mov rax, rcx
    rax = v7747;

    // 0x180e0e296: or rdx, rsi
    rdx = v7758;

    // 0x180e0e299: add rax, r9
    rax = v7670;

    // 0x180e0e2b7: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4471;

    // 0x180e0e2c2: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3927;

    // 0x180e0e2c9: sub rdx, r8
    rdx = v7814;

    // 0x180e0e2cc: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5542;

    // 0x180e0e2d4: sub rax, r8
    rax = v7816;

    // 0x180e0e2d7: sub rax, rdx
    rax = v7836;

    // 0x180e0e2da: mov r14, qword ptr [rbp - 0x40]
    r14 = v5746;

    // 0x180e0e2e2: add rax, rdx
    rax = v7832;

    // 0x180e0e2e5: add r8, rax
    r8 = v7858;

    // 0x180e0e2ef: add rax, r8
    rax = v7866;

    // 0x180e0e2fc: mov r11, qword ptr [rbp - 0x48]
    r11 = v3379;

    // 0x180e0e300: mov r8, r11
    r8 = v7896;

    // 0x180e0e303: and r8, rdx
    r8 = t190;

    // 0x180e0e306: lea r9, [r11 + 0x58]
    r9 = t191;

    // 0x180e0e30a: and r9, rdx
    r9 = t192;

    // 0x180e0e30d: shr r11, 0x24
    r11 = t193;

    // 0x180e0e314: adc r11d, 0
    r11 = t194;

    // 0x180e0e31f: shl r11, 0x24
    r11 = t195;

    // 0x180e0e323: or r11, r9
    r11 = t196;

    // 0x180e0e326: mov rdx, r11
    rdx = v7958;

    // 0x180e0e333: imul rax, r11
    rax = t197;

    // 0x180e0e337: sub rdx, r12
    rdx = t198;

    // 0x180e0e33e: mov r9, rbx
    r9 = v7830;

    // 0x180e0e341: sub rax, r12
    rax = t199;

    // 0x180e0e344: sub rax, rdx
    rax = v7987;

    // 0x180e0e34b: add rax, rdx
    rax = v7981;

    // 0x180e0e34e: add r12, rax
    r12 = v7419;

    // 0x180e0e358: add rax, r12
    rax = v8015;

    // 0x180e0e362: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4441;

    // 0x180e0e369: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4757;

    // 0x180e0e370: sub rdx, rdi
    rdx = v8054;

    // 0x180e0e373: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4428;

    // 0x180e0e37a: mov r8, qword ptr [rbp - 0x150]
    r8 = v4778;

    // 0x180e0e381: sbb rsi, r8
    rsi = v8066;

    // 0x180e0e388: mov rax, rcx
    rax = v7747;

    // 0x180e0e38e: or rsi, rdx
    rsi = v8085;

    // 0x180e0e391: add rax, rdi
    rax = v8056;

    // 0x180e0e3af: imul rax, r10
    rax = v8134;

    // 0x180e0e3cf: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5327;

    // 0x180e0e3d6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5777;

    // 0x180e0e3da: sub rcx, rsi
    rcx = t200;

    // 0x180e0e3e7: add rax, rcx
    rax = t201;

    // 0x180e0e3ee: lea rcx, [rsi + rax]
    rcx = v8165;

    // 0x180e0e3f2: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6248;

    // 0x180e0e3f6: sub rdi, rcx
    rdi = t202;

    // 0x180e0e403: add rdx, rdi
    rdx = t203;

    // 0x180e0e406: mov r10, qword ptr [rbp - 0x108]
    r10 = v6590;

    // 0x180e0e411: add rcx, rdx
    rcx = v8191;

    // 0x180e0e41e: sub rdi, rcx
    rdi = t204;

    // 0x180e0e421: mov rcx, rsi
    rcx = v8165;

    // 0x180e0e424: add rcx, qword ptr [rbp - 0xf0]
    rcx = t205;

    // 0x180e0e42b: add rcx, rax
    rcx = v8239;

    // 0x180e0e42e: add rcx, rdx
    rcx = v8247;

    // 0x180e0e43b: add rax, rcx
    rax = t206;

    // 0x180e0e43e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6714;

    // 0x180e0e446: add rax, rdi
    rax = v8265;

    // 0x180e0e45a: imul rax, r15
    rax = t207;

    // 0x180e0e468: imul rdx, r15
    rdx = t208;

    // 0x180e0e476: add rcx, rdx
    rcx = t209;

    // 0x180e0e47d: sub rdx, rcx
    rdx = v8306;

    // 0x180e0e48a: add rdi, rdx
    rdi = t210;

    // 0x180e0e491: sub rdx, rdi
    rdx = v8324;

    // 0x180e0e49e: add r8, rdx
    r8 = t211;

    // 0x180e0e4a6: sub rdx, r8
    rdx = v8346;

    // 0x180e0e4b3: add r9, rdx
    r9 = t212;

    // 0x180e0e4ba: sub rdx, r9
    rdx = v8368;

    // 0x180e0e4c7: add r10, rdx
    r10 = t213;

    // 0x180e0e4cf: sub rdx, r10
    rdx = v8390;

    // 0x180e0e4dc: add rsi, rdx
    rsi = t214;

    // 0x180e0e4e3: add rax, qword ptr [rbp - 0x190]
    rax = t215;

    // 0x180e0e4ea: add rax, rcx
    rax = v8434;

    // 0x180e0e4ed: add rax, rdi
    rax = v8442;

    // 0x180e0e4f0: add rax, r8
    rax = v8450;

    // 0x180e0e4f3: add rax, r9
    rax = v8458;

    // 0x180e0e4f6: add rax, r10
    rax = v8466;

    // 0x180e0e4f9: add rax, rsi
    rax = v8474;

    // 0x180e0e4fc: add rax, qword ptr [rbp - 0x20]
    rax = t216;

    // 0x180e0e50a: add rcx, rax
    rcx = t217;

    // 0x180e0e50d: mov r12, r13
    r12 = v7425;

    // 0x180e0e517: pop rbp
    rbp = v2057;

    // 0x1803fd0d9: mov rsp, r12
    rsp = v8508;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7440;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7161;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7342;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7370;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7529;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7649;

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
    rax = v7886;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8035;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8150;

    // 0x180185f47: mov rsi, r9
    rsi = v8564;

    // 0x180185f4a: mov rdi, rcx
    rdi = v8550;

    // 0x180185f57: mov r15, rcx
    r15 = v8550;

    // 0x180185f5a: imul r15, r14
    r15 = t218;

    // 0x180185f5e: mov r13, r15
    r13 = v8714;

    // 0x180185f61: shr r13, 0x20
    r13 = t219;

    // 0x180185f65: mov rbx, r15
    rbx = v8714;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t220;

    // 0x180185f6c: mov r12, r13
    r12 = v8720;

    // 0x180185f6f: mov ecx, ebx
    rcx = t221;

    // 0x180185f71: shr r12, cl
    r12 = t222;

    // 0x180185f74: xor r12, r15
    r12 = t223;

    // 0x180185f77: imul r12, r14
    r12 = t224;

    // 0x180185f7b: xor r12, rdi
    r12 = t225;

    // 0x180185f7e: shl rsi, 9
    rsi = t226;

    // 0x180185f82: or rsi, r8
    rsi = v8766;

    // 0x180185f97: mov ecx, ebx
    rcx = t227;

    // 0x180185f99: shr r13, cl
    r13 = t228;

    // 0x180185f9c: xor r15, r13
    r15 = t229;

    // 0x180185f9f: imul r15, r14
    r15 = t230;

    // 0x180185fa3: xor r15, rdi
    r15 = t231;

    // 0x180185fb0: imul rax, r12
    rax = t232;

    // 0x180185fbb: neg rax
    rax = t233;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t234;

    // 0x180185fd7: neg rax
    rax = t235;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t236;

    // 0x180185ff3: neg rax
    rax = t237;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t238;

    // 0x18018600f: neg rax
    rax = t239;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t240;

    // 0x18018602e: xor r8, rdi
    r8 = t241;

    // 0x180186031: xor r8, rax
    r8 = t242;

    // 0x18018603e: imul rax, r12
    rax = t243;

    // 0x180186049: sub r9, rax
    r9 = t244;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t245;
    *(uint8_t*)0x7fff001fee4e = t246;
    *(uint8_t*)0x7fff001fee4d = t247;
    *(uint8_t*)0x7fff001fee4c = t248;
    *(uint8_t*)0x7fff001fee4b = t249;
    *(uint8_t*)0x7fff001fee4a = t250;
    *(uint8_t*)0x7fff001fee49 = t251;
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
    *(uint8_t*)0x7fff001fee7f = t252;
    *(uint8_t*)0x7fff001fee7e = t253;
    *(uint8_t*)0x7fff001fee7d = t254;
    *(uint8_t*)0x7fff001fee7c = t255;
    *(uint8_t*)0x7fff001fee7b = t256;
    *(uint8_t*)0x7fff001fee7a = t257;
    *(uint8_t*)0x7fff001fee79 = t258;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t259;
    *(uint8_t*)0x7fff001fee26 = t260;
    *(uint8_t*)0x7fff001fee25 = t261;
    *(uint8_t*)0x7fff001fee24 = t262;
    *(uint8_t*)0x7fff001fee23 = t263;
    *(uint8_t*)0x7fff001fee22 = t264;
    *(uint8_t*)0x7fff001fee21 = t265;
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
    *(uint8_t*)0x7fff001feebf = t266;
    *(uint8_t*)0x7fff001feebe = t267;
    *(uint8_t*)0x7fff001feebd = t268;
    *(uint8_t*)0x7fff001feebc = t269;
    *(uint8_t*)0x7fff001feebb = t270;
    *(uint8_t*)0x7fff001feeba = t271;
    *(uint8_t*)0x7fff001feeb9 = t272;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t273;
    *(uint8_t*)0x7fff001feec6 = t274;
    *(uint8_t*)0x7fff001feec5 = t275;
    *(uint8_t*)0x7fff001feec4 = t276;
    *(uint8_t*)0x7fff001feec3 = t277;
    *(uint8_t*)0x7fff001feec2 = t278;
    *(uint8_t*)0x7fff001feec1 = t279;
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
    *(uint8_t*)0x7fff001feee7 = t280;
    *(uint8_t*)0x7fff001feee6 = t281;
    *(uint8_t*)0x7fff001feee5 = t282;
    *(uint8_t*)0x7fff001feee4 = t283;
    *(uint8_t*)0x7fff001feee3 = t284;
    *(uint8_t*)0x7fff001feee2 = t285;
    *(uint8_t*)0x7fff001feee1 = t286;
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
    *(uint8_t*)0x7fff001feeff = t287;
    *(uint8_t*)0x7fff001feefe = t288;
    *(uint8_t*)0x7fff001feefd = t289;
    *(uint8_t*)0x7fff001feefc = t290;
    *(uint8_t*)0x7fff001feefb = t291;
    *(uint8_t*)0x7fff001feefa = t292;
    *(uint8_t*)0x7fff001feef9 = t293;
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
    *(uint8_t*)0x7fff001fef0f = t294;
    *(uint8_t*)0x7fff001fef0e = t295;
    *(uint8_t*)0x7fff001fef0d = t296;
    *(uint8_t*)0x7fff001fef0c = t297;
    *(uint8_t*)0x7fff001fef0b = t298;
    *(uint8_t*)0x7fff001fef0a = t299;
    *(uint8_t*)0x7fff001fef09 = t300;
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
    *(uint8_t*)0x7fff001fef37 = t301;
    *(uint8_t*)0x7fff001fef36 = t302;
    *(uint8_t*)0x7fff001fef35 = t303;
    *(uint8_t*)0x7fff001fef34 = t304;
    *(uint8_t*)0x7fff001fef33 = t305;
    *(uint8_t*)0x7fff001fef32 = t306;
    *(uint8_t*)0x7fff001fef31 = t307;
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
    *(uint8_t*)0x7fff001fef67 = t308;
    *(uint8_t*)0x7fff001fef66 = t309;
    *(uint8_t*)0x7fff001fef65 = t310;
    *(uint8_t*)0x7fff001fef64 = t311;
    *(uint8_t*)0x7fff001fef63 = t312;
    *(uint8_t*)0x7fff001fef62 = t313;
    *(uint8_t*)0x7fff001fef61 = t314;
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
    *(uint8_t*)0x7fff001fef7f = t315;
    *(uint8_t*)0x7fff001fef7e = t316;
    *(uint8_t*)0x7fff001fef7d = t317;
    *(uint8_t*)0x7fff001fef7c = t318;
    *(uint8_t*)0x7fff001fef7b = t319;
    *(uint8_t*)0x7fff001fef7a = t320;
    *(uint8_t*)0x7fff001fef79 = t321;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t322;
    *(uint8_t*)0x7fff001fefbe = t323;
    *(uint8_t*)0x7fff001fefbd = t324;
    *(uint8_t*)0x7fff001fefbc = t325;
    *(uint8_t*)0x7fff001fefbb = t326;
    *(uint8_t*)0x7fff001fefba = t327;
    *(uint8_t*)0x7fff001fefb9 = t328;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803da06d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f7ba8f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f7baa0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e0d24d: push rbp
    *(uint8_t*)0x7fff001fee37 = t322;
    *(uint8_t*)0x7fff001fee36 = t323;
    *(uint8_t*)0x7fff001fee35 = t324;
    *(uint8_t*)0x7fff001fee34 = t325;
    *(uint8_t*)0x7fff001fee33 = t326;
    *(uint8_t*)0x7fff001fee32 = t327;
    *(uint8_t*)0x7fff001fee31 = t328;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e0d260: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x7f;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xb6;
    *(uint64_t*)0x7fff001feca0 = v2794;

    // 0x180e0d2ae: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb55e8ea8f7264a87;

    // 0x180e0d2b5: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180e0d2c5: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb55e8ea8f7264a88;

    // 0x180e0d2cf: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2885;

    // 0x180e0d2df: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xdee4d497938baab6;

    // 0x180e0d2e6: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2917;

    // 0x180e0d2f4: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xdee4d497938baab5;

    // 0x180e0d2fa: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180e0d32f: mov ecx, edx
    *(bytes<0>*)<sym> = t329;

    // 0x180e0d33e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3023;

    // 0x180e0d36d: mov ecx, edx
    *(bytes<0>*)<sym> = t330;

    // 0x180e0d389: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t331;
    *(uint8_t*)0x7fff001fedbe = t332;
    *(uint8_t*)0x7fff001fedbd = t333;
    *(uint8_t*)0x7fff001fedbc = t334;
    *(uint8_t*)0x7fff001fedbb = t335;
    *(uint8_t*)0x7fff001fedba = t336;
    *(uint8_t*)0x7fff001fedb9 = t337;
    *(uint64_t*)0x7fff001fedb8 = v2807;

    // 0x180e0d3b8: mov ecx, edx
    *(bytes<0>*)<sym> = t338;

    // 0x180e0d3c4: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t339;
    *(uint8_t*)0x7fff001fedf6 = t340;
    *(uint8_t*)0x7fff001fedf5 = t341;
    *(uint8_t*)0x7fff001fedf4 = t342;
    *(uint8_t*)0x7fff001fedf3 = t343;
    *(uint8_t*)0x7fff001fedf2 = t344;
    *(uint8_t*)0x7fff001fedf1 = t345;
    *(uint64_t*)0x7fff001fedf0 = v3075;

    // 0x180e0d404: mov ecx, edx
    *(bytes<0>*)<sym> = t346;

    // 0x180e0d41d: cmp r8, rcx
    *(bytes<0>*)<sym> = t347;

    // 0x180e0d428: and ecx, eax
    *(bytes<0>*)<sym> = t348;

    // 0x180e0d42a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t349;
    *(uint8_t*)0x7fff001fed7e = t350;
    *(uint8_t*)0x7fff001fed7d = t351;
    *(uint8_t*)0x7fff001fed7c = t352;
    *(uint8_t*)0x7fff001fed7b = t353;
    *(uint8_t*)0x7fff001fed7a = t354;
    *(uint8_t*)0x7fff001fed79 = t355;
    *(uint64_t*)0x7fff001fed78 = v3317;

    // 0x180e0d43f: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t356;
    *(uint8_t*)0x7fff001fecb6 = t357;
    *(uint8_t*)0x7fff001fecb5 = t358;
    *(uint8_t*)0x7fff001fecb4 = t359;
    *(uint8_t*)0x7fff001fecb3 = t360;
    *(uint8_t*)0x7fff001fecb2 = t361;
    *(uint8_t*)0x7fff001fecb1 = t362;
    *(uint64_t*)0x7fff001fecb0 = v3339;

    // 0x180e0d457: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t363;
    *(uint8_t*)0x7fff001fecc6 = t364;
    *(uint8_t*)0x7fff001fecc5 = t365;
    *(uint8_t*)0x7fff001fecc4 = t366;
    *(uint8_t*)0x7fff001fecc3 = t367;
    *(uint8_t*)0x7fff001fecc2 = t368;
    *(uint8_t*)0x7fff001fecc1 = t369;
    *(uint64_t*)0x7fff001fecc0 = v3360;

    // 0x180e0d46b: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t370;
    *(uint8_t*)0x7fff001fecae = t371;
    *(uint8_t*)0x7fff001fecad = t372;
    *(uint8_t*)0x7fff001fecac = t373;
    *(uint8_t*)0x7fff001fecab = t374;
    *(uint8_t*)0x7fff001fecaa = t375;
    *(uint8_t*)0x7fff001feca9 = t376;
    *(uint64_t*)0x7fff001feca8 = v3383;

    // 0x180e0d479: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t377;
    *(uint8_t*)0x7fff001fecbe = t378;
    *(uint8_t*)0x7fff001fecbd = t379;
    *(uint8_t*)0x7fff001fecbc = t380;
    *(uint8_t*)0x7fff001fecbb = t381;
    *(uint8_t*)0x7fff001fecba = t382;
    *(uint8_t*)0x7fff001fecb9 = t383;
    *(uint64_t*)0x7fff001fecb8 = v3404;

    // 0x180e0d498: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5b384e5cb1362ee0;

    // 0x180e0d49f: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3454;

    // 0x180e0d4af: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t384;
    *(uint8_t*)0x7fff001fed4e = t385;
    *(uint8_t*)0x7fff001fed4d = t386;
    *(uint8_t*)0x7fff001fed4c = t387;
    *(uint8_t*)0x7fff001fed4b = t388;
    *(uint8_t*)0x7fff001fed4a = t389;
    *(uint8_t*)0x7fff001fed49 = t390;
    *(uint64_t*)0x7fff001fed48 = v3478;

    // 0x180e0d4bb: mov esi, ecx
    *(bytes<0>*)<sym> = t391;

    // 0x180e0d4bd: and esi, edx
    *(bytes<0>*)<sym> = t392;

    // 0x180e0d4c2: mov dword ptr [rbp - 0x68], esi
    *(uint8_t*)0x7fff001fedcb = t393;
    *(uint8_t*)0x7fff001fedca = t394;
    *(uint8_t*)0x7fff001fedc9 = t395;
    *(uint32_t*)0x7fff001fedc8 = v3498;

    // 0x180e0d4c5: lea r12d, [rcx + 0x10]
    *(bytes<0>*)<sym> = t396;

    // 0x180e0d4c9: and r12d, edx
    *(bytes<0>*)<sym> = t397;

    // 0x180e0d4d2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t398;
    *(uint8_t*)0x7fff001fedee = t399;
    *(uint8_t*)0x7fff001feded = t400;
    *(uint8_t*)0x7fff001fedec = t401;
    *(uint8_t*)0x7fff001fedeb = t402;
    *(uint8_t*)0x7fff001fedea = t403;
    *(uint8_t*)0x7fff001fede9 = t404;
    *(uint64_t*)0x7fff001fede8 = v3379;

    // 0x180e0d4da: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t405;
    *(uint8_t*)0x7fff001fedc6 = t406;
    *(uint8_t*)0x7fff001fedc5 = t407;
    *(uint8_t*)0x7fff001fedc4 = t408;
    *(uint8_t*)0x7fff001fedc3 = t409;
    *(uint8_t*)0x7fff001fedc2 = t410;
    *(uint8_t*)0x7fff001fedc1 = t411;
    *(uint64_t*)0x7fff001fedc0 = v3541;

    // 0x180e0d4de: mov ecx, r11d
    *(bytes<0>*)<sym> = t412;

    // 0x180e0d4e1: and ecx, edx
    *(bytes<0>*)<sym> = t413;

    // 0x180e0d4e5: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = t414;
    *(uint8_t*)0x7fff001fedda = t415;
    *(uint8_t*)0x7fff001fedd9 = t416;
    *(uint32_t*)0x7fff001fedd8 = v3562;

    // 0x180e0d4ee: cmp r12d, r9d
    *(bytes<0>*)<sym> = t417;

    // 0x180e0d4f1: mov ecx, r11d
    *(bytes<0>*)<sym> = t412;

    // 0x180e0d4f4: adc ecx, 0
    *(bytes<0>*)<sym> = t418;

    // 0x180e0d500: and edx, r8d
    *(bytes<0>*)<sym> = t419;

    // 0x180e0d50a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t420;
    *(uint8_t*)0x7fff001fedd6 = t421;
    *(uint8_t*)0x7fff001fedd5 = t422;
    *(uint8_t*)0x7fff001fedd4 = t423;
    *(uint8_t*)0x7fff001fedd3 = t424;
    *(uint8_t*)0x7fff001fedd2 = t425;
    *(uint8_t*)0x7fff001fedd1 = t426;
    *(uint64_t*)0x7fff001fedd0 = v3627;

    // 0x180e0d50e: cmp edx, ebx
    *(bytes<0>*)<sym> = t427;

    // 0x180e0d514: movzx ecx, cx
    *(bytes<0>*)<sym> = t428;
    *(bytes<0>*)<sym> = t429;

    // 0x180e0d535: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t430;
    *(uint8_t*)0x7fff001fee0e = t431;
    *(uint8_t*)0x7fff001fee0d = t432;
    *(uint8_t*)0x7fff001fee0c = t433;
    *(uint8_t*)0x7fff001fee0b = t434;
    *(uint8_t*)0x7fff001fee0a = t435;
    *(uint8_t*)0x7fff001fee09 = t436;
    *(uint64_t*)0x7fff001fee08 = v3698;

    // 0x180e0d53d: lea r11d, [rcx + 0x10]
    *(bytes<0>*)<sym> = t437;

    // 0x180e0d541: and r11d, r8d
    *(bytes<0>*)<sym> = t438;

    // 0x180e0d54a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t439;
    *(uint8_t*)0x7fff001fed86 = t440;
    *(uint8_t*)0x7fff001fed85 = t441;
    *(uint8_t*)0x7fff001fed84 = t442;
    *(uint8_t*)0x7fff001fed83 = t443;
    *(uint8_t*)0x7fff001fed82 = t444;
    *(uint8_t*)0x7fff001fed81 = t445;
    *(uint64_t*)0x7fff001fed80 = v3713;

    // 0x180e0d557: cmp r11d, 0x10
    *(bytes<0>*)<sym> = t446;

    // 0x180e0d55e: add eax, ecx
    *(bytes<0>*)<sym> = t447;

    // 0x180e0d573: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t448;

    // 0x180e0d57c: and esi, ecx
    *(bytes<0>*)<sym> = t449;

    // 0x180e0d57e: add esi, edx
    *(bytes<0>*)<sym> = t450;

    // 0x180e0d597: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x21;
    *(uint8_t*)0x7fff001fed96 = 0x9f;
    *(uint8_t*)0x7fff001fed95 = 0xc6;
    *(uint8_t*)0x7fff001fed94 = 0xb4;
    *(uint8_t*)0x7fff001fed93 = 0xdb;
    *(uint8_t*)0x7fff001fed92 = 0x4;
    *(uint8_t*)0x7fff001fed91 = 0xc4;
    *(uint64_t*)0x7fff001fed90 = v2963;

    // 0x180e0d5a8: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3882;

    // 0x180e0d5ac: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x180e0d5bd: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v3908;

    // 0x180e0d5cb: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3927;

    // 0x180e0d6c6: mov dword ptr [rbp - 0xc4], r8d
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x180e0d6d5: mov dword ptr [rbp - 0xc0], ebx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180e0d715: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf95222b6ef341bcb;

    // 0x180e0d722: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x3f;
    *(uint8_t*)0x7fff001fed46 = 0x68;
    *(uint8_t*)0x7fff001fed45 = 0x45;
    *(uint8_t*)0x7fff001fed44 = 0xc8;
    *(uint8_t*)0x7fff001fed43 = 0xb9;
    *(uint8_t*)0x7fff001fed42 = 0xac;
    *(uint8_t*)0x7fff001fed41 = 0xa;
    *(uint64_t*)0x7fff001fed40 = v4307;

    // 0x180e0d72d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t451;
    *(uint8_t*)0x7fff001fedb6 = t452;
    *(uint8_t*)0x7fff001fedb5 = t453;
    *(uint8_t*)0x7fff001fedb4 = t454;
    *(uint8_t*)0x7fff001fedb3 = t455;
    *(uint8_t*)0x7fff001fedb2 = t456;
    *(uint8_t*)0x7fff001fedb1 = t457;
    *(uint64_t*)0x7fff001fedb0 = v4320;

    // 0x180e0d738: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t458;
    *(uint8_t*)0x7fff001fed1e = t459;
    *(uint8_t*)0x7fff001fed1d = t460;
    *(uint8_t*)0x7fff001fed1c = t461;
    *(uint8_t*)0x7fff001fed1b = t462;
    *(uint8_t*)0x7fff001fed1a = t463;
    *(uint8_t*)0x7fff001fed19 = t464;
    *(uint64_t*)0x7fff001fed18 = v4333;

    // 0x180e0d746: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4346;

    // 0x180e0d754: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t465;
    *(uint8_t*)0x7fff001feda6 = t466;
    *(uint8_t*)0x7fff001feda5 = t467;
    *(uint8_t*)0x7fff001feda4 = t468;
    *(uint8_t*)0x7fff001feda3 = t469;
    *(uint8_t*)0x7fff001feda2 = t470;
    *(uint8_t*)0x7fff001feda1 = t471;
    *(uint64_t*)0x7fff001feda0 = v4359;

    // 0x180e0d762: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t472;
    *(uint8_t*)0x7fff001fecfe = t473;
    *(uint8_t*)0x7fff001fecfd = t474;
    *(uint8_t*)0x7fff001fecfc = t475;
    *(uint8_t*)0x7fff001fecfb = t476;
    *(uint8_t*)0x7fff001fecfa = t477;
    *(uint8_t*)0x7fff001fecf9 = t478;
    *(uint64_t*)0x7fff001fecf8 = v4372;

    // 0x180e0d770: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4385;

    // 0x180e0d77e: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4398;

    // 0x180e0d79a: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t479;
    *(uint8_t*)0x7fff001fed66 = t480;
    *(uint8_t*)0x7fff001fed65 = t481;
    *(uint8_t*)0x7fff001fed64 = t482;
    *(uint8_t*)0x7fff001fed63 = t483;
    *(uint8_t*)0x7fff001fed62 = t484;
    *(uint8_t*)0x7fff001fed61 = t485;
    *(uint64_t*)0x7fff001fed60 = v4415;

    // 0x180e0d7a8: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4428;

    // 0x180e0d7b6: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4441;

    // 0x180e0d7c4: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4454;

    // 0x180e0d7dd: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4471;

    // 0x180e0d7ee: mov dword ptr [rbp - 0xbc], r9d
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x180e0d812: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v4528;

    // 0x180e0d846: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4576;

    // 0x180e0d858: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4599;

    // 0x180e0d8f8: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4757;

    // 0x180e0d907: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4778;

    // 0x180e0d933: movdqu xmmword ptr [rdi + rax], xmm1
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x180e0d943: mov qword ptr [rax + r12], rcx
    *(uint8_t*)0x7fff001fed37 = t486;
    *(uint8_t*)0x7fff001fed36 = t487;
    *(uint8_t*)0x7fff001fed35 = t488;
    *(uint8_t*)0x7fff001fed34 = t489;
    *(uint8_t*)0x7fff001fed33 = t490;
    *(uint8_t*)0x7fff001fed32 = t491;
    *(uint8_t*)0x7fff001fed31 = t492;
    *(uint64_t*)0x7fff001fed30 = v4869;

    // 0x180e0d96c: lea eax, [r15 + 0x18]
    *(bytes<0>*)<sym> = t493;

    // 0x180e0d975: and eax, esi
    *(bytes<0>*)<sym> = t494;

    // 0x180e0d977: cmp eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t495;

    // 0x180e0d97e: adc edx, 0
    *(bytes<0>*)<sym> = t496;

    // 0x180e0d981: and esi, edx
    *(bytes<0>*)<sym> = t497;

    // 0x180e0d98a: cmp esi, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t498;

    // 0x180e0d9a2: movzx edx, dx
    *(bytes<0>*)<sym> = t499;
    *(bytes<0>*)<sym> = t500;

    // 0x180e0d9e7: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5085;

    // 0x180e0da6d: mov ecx, esi
    *(bytes<0>*)<sym> = t501;

    // 0x180e0dabc: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t502;
    *(uint8_t*)0x7fff001fedae = t503;
    *(uint8_t*)0x7fff001fedad = t504;
    *(uint8_t*)0x7fff001fedac = t505;
    *(uint8_t*)0x7fff001fedab = t506;
    *(uint8_t*)0x7fff001fedaa = t507;
    *(uint8_t*)0x7fff001feda9 = t508;
    *(uint64_t*)0x7fff001feda8 = v5327;

    // 0x180e0db2b: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xb1;
    *(uint8_t*)0x7fff001fedd6 = 0x35;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x2f;
    *(uint8_t*)0x7fff001fedd3 = 0x46;
    *(uint8_t*)0x7fff001fedd2 = 0xfd;
    *(uint8_t*)0x7fff001fedd1 = 0xdc;
    *(uint64_t*)0x7fff001fedd0 = v5448;

    // 0x180e0db52: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x8b;
    *(uint8_t*)0x7fff001fedce = 0xe0;
    *(uint8_t*)0x7fff001fedcd = 0x17;
    *(uint8_t*)0x7fff001fedcc = 0xb;
    *(uint8_t*)0x7fff001fedcb = 0x4a;
    *(uint8_t*)0x7fff001fedca = 0x2b;
    *(uint8_t*)0x7fff001fedc9 = 0x89;
    *(uint64_t*)0x7fff001fedc8 = v5506;

    // 0x180e0db74: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5542;

    // 0x180e0dba3: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5422;

    // 0x180e0dbe1: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x1a;
    *(uint8_t*)0x7fff001fedde = 0x30;
    *(uint8_t*)0x7fff001feddd = 0x9;
    *(uint8_t*)0x7fff001feddc = 0x1c;
    *(uint8_t*)0x7fff001feddb = 0x4c;
    *(uint8_t*)0x7fff001fedda = 0x96;
    *(uint8_t*)0x7fff001fedd9 = 0x30;
    *(uint64_t*)0x7fff001fedd8 = v5678;

    // 0x180e0dc1d: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5746;

    // 0x180e0dc2b: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0xe1;
    *(uint8_t*)0x7fff001fedbe = 0x16;
    *(uint8_t*)0x7fff001fedbd = 0x58;
    *(uint8_t*)0x7fff001fedbc = 0xa;
    *(uint8_t*)0x7fff001fedbb = 0x1c;
    *(uint8_t*)0x7fff001fedba = 0x4c;
    *(uint8_t*)0x7fff001fedb9 = 0x4c;
    *(uint64_t*)0x7fff001fedb8 = v5777;

    // 0x180e0dc78: mov ecx, esi
    *(bytes<0>*)<sym> = t509;

    // 0x180e0dca7: mov ecx, esi
    *(bytes<0>*)<sym> = t510;

    // 0x180e0dce0: mov ecx, esi
    *(bytes<0>*)<sym> = t511;

    // 0x180e0dd20: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6075;

    // 0x180e0dd55: mov ecx, esi
    *(bytes<0>*)<sym> = t512;

    // 0x180e0dd70: cmp r12, rcx
    *(bytes<0>*)<sym> = t513;

    // 0x180e0dd9d: mov ecx, esi
    *(bytes<0>*)<sym> = t514;

    // 0x180e0ddac: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t515;
    *(uint8_t*)0x7fff001fedc6 = t516;
    *(uint8_t*)0x7fff001fedc5 = t517;
    *(uint8_t*)0x7fff001fedc4 = t518;
    *(uint8_t*)0x7fff001fedc3 = t519;
    *(uint8_t*)0x7fff001fedc2 = t520;
    *(uint8_t*)0x7fff001fedc1 = t521;
    *(uint64_t*)0x7fff001fedc0 = v6248;

    // 0x180e0def9: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6630;

    // 0x180e0df3b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6714;

    // 0x180e0df42: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t522;
    *(uint8_t*)0x7fff001fee16 = t523;
    *(uint8_t*)0x7fff001fee15 = t524;
    *(uint8_t*)0x7fff001fee14 = t525;
    *(uint8_t*)0x7fff001fee13 = t526;
    *(uint8_t*)0x7fff001fee12 = t527;
    *(uint8_t*)0x7fff001fee11 = t528;
    *(uint64_t*)0x7fff001fee10 = v6738;

    // 0x180e0df62: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t529;
    *(uint8_t*)0x7fff001fed26 = t530;
    *(uint8_t*)0x7fff001fed25 = t531;
    *(uint8_t*)0x7fff001fed24 = t532;
    *(uint8_t*)0x7fff001fed23 = t533;
    *(uint8_t*)0x7fff001fed22 = t534;
    *(uint8_t*)0x7fff001fed21 = t535;
    *(uint64_t*)0x7fff001fed20 = v6769;

    // 0x180e0df8a: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180e0df9d: cmp rdi, rax
    *(bytes<0>*)<sym> = v6801;

    // 0x180e0e059: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6956;

    // 0x180e0e097: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7139;

    // 0x180e0e106: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6590;

    // 0x180e0e15c: mov r9d, r11d
    *(bytes<0>*)<sym> = t536;

    // 0x180e0e184: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t537;
    *(uint8_t*)0x7fff001fee46 = t538;
    *(uint8_t*)0x7fff001fee45 = t539;
    *(uint8_t*)0x7fff001fee44 = t540;
    *(uint8_t*)0x7fff001fee43 = t541;
    *(uint8_t*)0x7fff001fee42 = t542;
    *(uint8_t*)0x7fff001fee41 = t543;
    *(uint64_t*)0x7fff001fee40 = v7427;

    // 0x180e0e18f: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t544;
    *(uint8_t*)0x7fff001fee4e = t545;
    *(uint8_t*)0x7fff001fee4d = t546;
    *(uint8_t*)0x7fff001fee4c = t547;
    *(uint8_t*)0x7fff001fee4b = t548;
    *(uint8_t*)0x7fff001fee4a = t549;
    *(uint8_t*)0x7fff001fee49 = t550;
    *(uint64_t*)0x7fff001fee48 = v7440;

    // 0x180e0e193: mov qword ptr [r13 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v7161;

    // 0x180e0e197: mov qword ptr [r13 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t551;
    *(uint8_t*)0x7fff001feebe = t552;
    *(uint8_t*)0x7fff001feebd = t553;
    *(uint8_t*)0x7fff001feebc = t554;
    *(uint8_t*)0x7fff001feebb = t555;
    *(uint8_t*)0x7fff001feeba = t556;
    *(uint8_t*)0x7fff001feeb9 = t557;
    *(uint64_t*)0x7fff001feeb8 = v7342;

    // 0x180e0e19b: mov qword ptr [r13 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t558;
    *(uint8_t*)0x7fff001feec6 = t559;
    *(uint8_t*)0x7fff001feec5 = t560;
    *(uint8_t*)0x7fff001feec4 = t561;
    *(uint8_t*)0x7fff001feec3 = t562;
    *(uint8_t*)0x7fff001feec2 = t563;
    *(uint8_t*)0x7fff001feec1 = t564;
    *(uint64_t*)0x7fff001feec0 = v7370;

    // 0x180e0e1eb: mov qword ptr [r13 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7529;

    // 0x180e0e236: mov qword ptr [r13 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t565;
    *(uint8_t*)0x7fff001fef0e = t566;
    *(uint8_t*)0x7fff001fef0d = t567;
    *(uint8_t*)0x7fff001fef0c = t568;
    *(uint8_t*)0x7fff001fef0b = t569;
    *(uint8_t*)0x7fff001fef0a = t570;
    *(uint8_t*)0x7fff001fef09 = t571;
    *(uint64_t*)0x7fff001fef08 = v7649;

    // 0x180e0e29f: mov qword ptr [r13 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v7782;

    // 0x180e0e2a6: mov qword ptr [r13 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v7774;

    // 0x180e0e311: cmp r9, r8
    *(bytes<0>*)<sym> = t572;

    // 0x180e0e314: adc r11d, 0
    *(bytes<0>*)<sym> = t573;

    // 0x180e0e318: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7886;

    // 0x180e0e35b: mov qword ptr [r13 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t574;
    *(uint8_t*)0x7fff001fefbe = t575;
    *(uint8_t*)0x7fff001fefbd = t576;
    *(uint8_t*)0x7fff001fefbc = t577;
    *(uint8_t*)0x7fff001fefbb = t578;
    *(uint8_t*)0x7fff001fefba = t579;
    *(uint8_t*)0x7fff001fefb9 = t580;
    *(uint64_t*)0x7fff001fefb8 = v8035;

    // 0x180e0e397: mov qword ptr [r13 + 0x188], rsi
    *(uint64_t*)0x7fff001fefc8 = v8104;

    // 0x180e0e39e: mov qword ptr [r13 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v8096;

    // 0x180e0e3c8: mov qword ptr [r13 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v8150;

    // 0x180e0e449: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t581;
    *(uint8_t*)0x7fff001fefde = t582;
    *(uint8_t*)0x7fff001fefdd = t583;
    *(uint8_t*)0x7fff001fefdc = t584;
    *(uint8_t*)0x7fff001fefdb = t585;
    *(uint8_t*)0x7fff001fefda = t586;
    *(uint8_t*)0x7fff001fefd9 = t587;
    *(uint64_t*)0x7fff001fefd8 = v8279;

    // 0x1803fd0dc: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xd0;
    *(uint64_t*)0x7fff001fee38 = 0x1803fd0e1;

    // 0x1803fd0e9: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xd0;
    *(uint64_t*)0x7fff001feff8 = 0x1803fd0ee;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t588;
    *(uint8_t*)0x7fff001feff6 = t589;
    *(uint8_t*)0x7fff001feff5 = t590;
    *(uint8_t*)0x7fff001feff4 = t591;
    *(uint8_t*)0x7fff001feff3 = t592;
    *(uint8_t*)0x7fff001feff2 = t593;
    *(uint8_t*)0x7fff001feff1 = t594;
    *(uint64_t*)0x7fff001feff0 = v8558;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t595;
    *(uint8_t*)0x7fff001fefee = t596;
    *(uint8_t*)0x7fff001fefed = t597;
    *(uint8_t*)0x7fff001fefec = t598;
    *(uint8_t*)0x7fff001fefeb = t599;
    *(uint8_t*)0x7fff001fefea = t600;
    *(uint8_t*)0x7fff001fefe9 = t601;
    *(uint64_t*)0x7fff001fefe8 = v8562;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t602;
    *(uint8_t*)0x7fff001fefe6 = t603;
    *(uint8_t*)0x7fff001fefe5 = t604;
    *(uint8_t*)0x7fff001fefe4 = t605;
    *(uint8_t*)0x7fff001fefe3 = t606;
    *(uint8_t*)0x7fff001fefe2 = t607;
    *(uint8_t*)0x7fff001fefe1 = t608;
    *(uint64_t*)0x7fff001fefe0 = v8582;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8572;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t609;
    *(uint8_t*)0x7fff001fefd6 = t610;
    *(uint8_t*)0x7fff001fefd5 = t611;
    *(uint8_t*)0x7fff001fefd4 = t612;
    *(uint8_t*)0x7fff001fefd3 = t613;
    *(uint8_t*)0x7fff001fefd2 = t614;
    *(uint8_t*)0x7fff001fefd1 = t615;
    *(uint64_t*)0x7fff001fefd0 = v8578;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t616;
    *(uint8_t*)0x7fff001fefce = t617;
    *(uint8_t*)0x7fff001fefcd = t618;
    *(uint8_t*)0x7fff001fefcc = t619;
    *(uint8_t*)0x7fff001fefcb = t620;
    *(uint8_t*)0x7fff001fefca = t621;
    *(uint8_t*)0x7fff001fefc9 = t622;
    *(uint64_t*)0x7fff001fefc8 = v8536;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t623;
    *(uint8_t*)0x7fff001fefc6 = t624;
    *(uint8_t*)0x7fff001fefc5 = t625;
    *(uint8_t*)0x7fff001fefc4 = t626;
    *(uint8_t*)0x7fff001fefc3 = t627;
    *(uint8_t*)0x7fff001fefc2 = t628;
    *(uint8_t*)0x7fff001fefc1 = t629;
    *(uint64_t*)0x7fff001fefc0 = v8570;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t630;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t630;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a58076c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0xf8d9d311a5807718: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0xf8d9d311a580771a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;
```
