# Devirtualized pseudocode — chain bdll_1803c077e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c077e` |
| seed | `0x9c86c49855c547d` |
| insns_emulated | `3659` |
| expected_insns | `921` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b35` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 936 |
| raw mem_writes | 6406 |
| stmts after lifting | 2216 |
| constant-only writes before fold | 1151 |
| constant-only writes after fold  | 1151 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 597 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x1
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b37
```

## CSE common sub-expressions

```
    t1 = (v2798 & v2796)
    t2 = (0x58 + v2792)
    t3 = (v2807 & v2796)
    t4 = (v2816 >> 0x26)
    t5 = zext<?>(v2833)
    t6 = (v2834 << 0x26)
    t7 = (v2842 | v2809)
    t8 = (v2904 - v2849)
    t9 = (v2916 ^ v2914)
   t10 = (v2918 * v2914)
   t11 = (v2929 >> 0x3c)
   t12 = (v2938 >> 0x20)
   t13 = (v2940 >> (zext<64>(extract<7:0>(v2931)) & 0x3f))
   t14 = (v2947 ^ v2925)
   t15 = (v2963 ^ v2961)
   t16 = (v2965 * v2961)
   t17 = (v2976 >> 0x3c)
   t18 = (v2985 >> 0x20)
   t19 = (v2987 >> (zext<64>(extract<7:0>(v2978)) & 0x3f))
   t20 = (v2954 * v2914)
   t21 = (v2994 ^ v2972)
   t22 = (v3009 * v2961)
   t23 = (v3016 ^ v3005)
   t24 = (v3027 ^ v3020)
   t25 = (v3038 ^ v3036)
   t26 = (v3040 * v3036)
   t27 = (v3051 >> 0x3c)
   t28 = (v3060 >> 0x20)
   t29 = (v3062 >> (zext<64>(extract<7:0>(v3053)) & 0x3f))
   t30 = (v3069 ^ v3047)
   t31 = (v3076 * v3036)
   t32 = (v3083 ^ v3005)
   t33 = (v3094 ^ v3087)
   t34 = (v3096 | v3029)
   t35 = concat(0x0, ((v3115 == 1) ? 0x1 : 0x0))
   t36 = (v3121 ^ v3119)
   t37 = (v3123 * v3119)
   t38 = (v3134 >> 0x3c)
   t39 = (v3143 >> 0x20)
   t40 = (v3145 >> (zext<64>(extract<7:0>(v3136)) & 0x3f))
   t41 = (v3152 ^ v3130)
   t42 = (v3159 * v3119)
   t43 = (v3166 ^ v3005)
   t44 = concat(0x0, ((v3185 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v3191)
   t46 = (v3192 * v3210)
   t47 = (v3212 + v2234)
   t48 = (v3531 >> 0x27)
   t49 = (0x48 + v2792)
   t50 = (v3540 & v3542)
   t51 = zext<?>(v3559)
   t52 = zext<?>(v3562)
   t53 = (v3563 << 0x27)
   t54 = (v3544 - v2902)
   t55 = (v3578 + v3571)
   t56 = (0x50 + v2792)
   t57 = (v3637 & v3542)
   t58 = zext<?>(v3654)
   t59 = (v3655 << 0x27)
   t60 = (v3639 - v2902)
   t61 = (v3670 + v3663)
   t62 = (v3728 + v3328)
   t63 = (v3748 - v3778)
   t64 = (v3794 + v3786)
   t65 = (v3839 - v3778)
   t66 = (v3841 + v3821)
   t67 = (v3871 + v3863)
   t68 = (v2792 ^ v4091)
   t69 = (v4093 * v4091)
   t70 = (v4104 >> 0x3c)
   t71 = (v4113 >> 0x20)
   t72 = (v4115 >> (zext<64>(extract<7:0>(v4106)) & 0x3f))
   t73 = (v4122 ^ v4100)
   t74 = (v4135 * v4091)
   t75 = (v4142 ^ v3005)
   t76 = (v4168 ^ v4164)
   t77 = (v4170 * v4164)
   t78 = (v4181 >> 0x3c)
   t79 = (v4190 >> 0x20)
   t80 = (v4192 >> (zext<64>(extract<7:0>(v4183)) & 0x3f))
   t81 = (v4208 ^ v4206)
   t82 = (v4210 * v4206)
   t83 = (v4221 >> 0x3c)
   t84 = (v4241 >> 0x20)
   t85 = (v4243 >> (zext<64>(extract<7:0>(v4223)) & 0x3f))
   t86 = (v4199 ^ v4177)
   t87 = (v4257 * v4164)
   t88 = (v4250 ^ v4217)
   t89 = (v4268 * v4206)
   t90 = (v4275 ^ v4264)
   t91 = (v4286 ^ v4279)
   t92 = (v4297 ^ v4295)
   t93 = (v4299 * v4295)
   t94 = (v4310 >> 0x3c)
   t95 = (v4319 >> 0x20)
   t96 = (v4321 >> (zext<64>(extract<7:0>(v4312)) & 0x3f))
   t97 = (v4328 ^ v4306)
   t98 = (v4335 * v4295)
   t99 = (v4342 ^ v4264)
  t100 = (v4353 ^ v4346)
  t101 = (v4364 ^ v4362)
  t102 = (v4366 * v4362)
  t103 = (v4377 >> 0x3c)
  t104 = (v4386 >> 0x20)
  t105 = (v4388 >> (zext<64>(extract<7:0>(v4379)) & 0x3f))
  t106 = (v4355 | v4288)
  t107 = (v4395 ^ v4373)
  t108 = (v4409 * v4362)
  t109 = (v4416 ^ v4264)
  t110 = (v4427 ^ v4420)
  t111 = (v4436 + v4146)
  t112 = (v4438 * v3192)
  t113 = (v4474 - v4446)
  t114 = (v4429 | v4402)
  t115 = concat(0x0, ((v4500 == 1) ? 0x1 : 0x0))
  t116 = (v4508 ^ v4506)
  t117 = (v4510 * v4506)
  t118 = (v4521 >> 0x3c)
  t119 = (v4530 >> 0x20)
  t120 = (v4532 >> (zext<64>(extract<7:0>(v4523)) & 0x3f))
  t121 = (v4539 ^ v4517)
  t122 = (v4546 * v4506)
  t123 = (v4553 ^ v4264)
  t124 = (v4583 - v4575)
  t125 = (v4593 + v4585)
  t126 = (v5027 - v5019)
  t127 = (v5037 + v5029)
  t128 = (v4472 - v5019)
  t129 = (v5475 - v5019)
  t130 = (v5501 + v5493)
  t131 = (v5990 - v5019)
  t132 = (v6024 + v6016)
  t133 = (v5019 + v3235)
  t134 = (v6080 - v6082)
  t135 = (v6255 * v3192)
  t136 = (v6265 - v6273)
  t137 = (v6277 + v6285)
  t138 = (v6295 * v6297)
  t139 = (v6299 + v6303)
  t140 = (v6303 + v6297)
  t141 = (v6305 - v6239)
  t142 = (v6313 - v6239)
  t143 = (v6321 - v6273)
  t144 = (v6329 - v6273)
  t145 = (v6273 + v3475)
  t146 = -(v6475)
  t147 = (0x28eee + (v6494 + v6072))
  t148 = concat(extract<63:8>(v6522), 0x1)
  t149 = (v6613 - v6611)
  t150 = concat(extract<63:8>(v6627), 0x1f)
  t151 = concat(extract<63:8>(v6627), 0xe0)
  t152 = concat(extract<63:8>(v6627), 0xe1)
  t153 = -(v6689)
  t154 = -(v6928)
  t155 = (v6963 - v6965)
  t156 = (v6987 - v6979)
  t157 = (v6997 + v6989)
  t158 = -(v7007)
  t159 = (v7033 + v7025)
  t160 = (v7035 + v5001)
  t161 = (v7025 + v5457)
  t162 = (v7081 + v7065)
  t163 = (v7113 + v7105)
  t164 = (v7123 + v5983)
  t165 = (v7153 + v7145)
  t166 = (v6979 + v3235)
  t167 = (v7203 + v7195)
  t168 = (v7238 * v6777)
  t169 = (v7240 + v7244)
  t170 = (v7260 + v7252)
  t171 = (v7282 + v7274)
  t172 = (v7244 + v7296)
  t173 = (v7333 + v7325)
  t174 = (v7387 + v7379)
  t175 = (v7389 + v6496)
  t176 = (v7623 * v7621)
  t177 = (v7629 >> 0x20)
  t178 = (v7638 >> 0x3c)
  t179 = (v7631 >> (zext<64>(extract<7:0>(v7640)) & 0x3f))
  t180 = (v7625 ^ v7647)
  t181 = (v7685 * v7621)
  t182 = (v7692 ^ v7459)
  t183 = (v7747 * v7696)
  t184 = (v7753 ^ v7749)
  t185 = zext<?>(v7775)
  t186 = (v7785 * v7696)
  t187 = (v7791 ^ v7787)
  t188 = (((~(v7840) & ~(v7844)) == 1) ? v7793 : v7836)
  t189 = (v7848 * v7696)
  t190 = (v7854 ^ v7459)
  t191 = (v7867 ^ v7850)
  t192 = (v7881 * v7696)
  t193 = (v7887 - v7883)
  t194 = extract<63:56>(v2059)
  t195 = extract<55:48>(v2059)
  t196 = extract<47:40>(v2059)
  t197 = extract<39:32>(v2059)
  t198 = extract<31:24>(v2059)
  t199 = extract<23:16>(v2059)
  t200 = extract<15:8>(v2059)
  t201 = extract<63:56>(v2050)
  t202 = extract<55:48>(v2050)
  t203 = extract<47:40>(v2050)
  t204 = extract<39:32>(v2050)
  t205 = extract<31:24>(v2050)
  t206 = extract<23:16>(v2050)
  t207 = extract<15:8>(v2050)
  t208 = extract<63:56>(v2056)
  t209 = extract<55:48>(v2056)
  t210 = extract<47:40>(v2056)
  t211 = extract<39:32>(v2056)
  t212 = extract<31:24>(v2056)
  t213 = extract<23:16>(v2056)
  t214 = extract<15:8>(v2056)
  t215 = extract<63:56>(v2048)
  t216 = extract<55:48>(v2048)
  t217 = extract<47:40>(v2048)
  t218 = extract<39:32>(v2048)
  t219 = extract<31:24>(v2048)
  t220 = extract<23:16>(v2048)
  t221 = extract<15:8>(v2048)
  t222 = extract<63:56>(v2049)
  t223 = extract<55:48>(v2049)
  t224 = extract<47:40>(v2049)
  t225 = extract<39:32>(v2049)
  t226 = extract<31:24>(v2049)
  t227 = extract<23:16>(v2049)
  t228 = extract<15:8>(v2049)
  t229 = extract<63:56>(v2055)
  t230 = extract<55:48>(v2055)
  t231 = extract<47:40>(v2055)
  t232 = extract<39:32>(v2055)
  t233 = extract<31:24>(v2055)
  t234 = extract<23:16>(v2055)
  t235 = extract<15:8>(v2055)
  t236 = extract<63:56>(v2054)
  t237 = extract<55:48>(v2054)
  t238 = extract<47:40>(v2054)
  t239 = extract<39:32>(v2054)
  t240 = extract<31:24>(v2054)
  t241 = extract<23:16>(v2054)
  t242 = extract<15:8>(v2054)
  t243 = extract<63:56>(v2051)
  t244 = extract<55:48>(v2051)
  t245 = extract<47:40>(v2051)
  t246 = extract<39:32>(v2051)
  t247 = extract<31:24>(v2051)
  t248 = extract<23:16>(v2051)
  t249 = extract<15:8>(v2051)
  t250 = extract<63:56>(v2247)
  t251 = extract<55:48>(v2247)
  t252 = extract<47:40>(v2247)
  t253 = extract<39:32>(v2247)
  t254 = extract<31:24>(v2247)
  t255 = extract<23:16>(v2247)
  t256 = extract<15:8>(v2247)
  t257 = extract<63:56>(v2058)
  t258 = extract<55:48>(v2058)
  t259 = extract<47:40>(v2058)
  t260 = extract<39:32>(v2058)
  t261 = extract<31:24>(v2058)
  t262 = extract<23:16>(v2058)
  t263 = extract<15:8>(v2058)
  t264 = extract<63:56>(v2053)
  t265 = extract<55:48>(v2053)
  t266 = extract<47:40>(v2053)
  t267 = extract<39:32>(v2053)
  t268 = extract<31:24>(v2053)
  t269 = extract<23:16>(v2053)
  t270 = extract<15:8>(v2053)
  t271 = extract<63:56>(v2057)
  t272 = extract<55:48>(v2057)
  t273 = extract<47:40>(v2057)
  t274 = extract<39:32>(v2057)
  t275 = extract<31:24>(v2057)
  t276 = extract<23:16>(v2057)
  t277 = extract<15:8>(v2057)
  t278 = (v2809 - v2800)
  t279 = (extract<31:0>(v2818) + zext<?>(v2827))
  t280 = (v3170 - v3177)
  t281 = (extract<31:0>(v3189) & extract<31:0>(v3117))
  t282 = extract<63:56>(v3192)
  t283 = extract<55:48>(v3192)
  t284 = extract<47:40>(v3192)
  t285 = extract<39:32>(v3192)
  t286 = extract<31:24>(v3191)
  t287 = extract<23:16>(v3191)
  t288 = extract<15:8>(v3191)
  t289 = extract<63:56>(v3216)
  t290 = extract<55:48>(v3216)
  t291 = extract<47:40>(v3216)
  t292 = extract<39:32>(v3216)
  t293 = extract<31:24>(v3216)
  t294 = extract<23:16>(v3216)
  t295 = extract<15:8>(v3216)
  t296 = extract<63:56>(v3248)
  t297 = extract<55:48>(v3248)
  t298 = extract<47:40>(v3248)
  t299 = extract<39:32>(v3248)
  t300 = extract<31:24>(v3248)
  t301 = extract<23:16>(v3248)
  t302 = extract<15:8>(v3248)
  t303 = extract<63:56>(v3261)
  t304 = extract<55:48>(v3261)
  t305 = extract<47:40>(v3261)
  t306 = extract<39:32>(v3261)
  t307 = extract<31:24>(v3261)
  t308 = extract<23:16>(v3261)
  t309 = extract<15:8>(v3261)
  t310 = extract<63:56>(v3274)
  t311 = extract<55:48>(v3274)
  t312 = extract<47:40>(v3274)
  t313 = extract<39:32>(v3274)
  t314 = extract<31:24>(v3274)
  t315 = extract<23:16>(v3274)
  t316 = extract<15:8>(v3274)
  t317 = extract<63:56>(v3287)
  t318 = extract<55:48>(v3287)
  t319 = extract<47:40>(v3287)
  t320 = extract<39:32>(v3287)
  t321 = extract<31:24>(v3287)
  t322 = extract<23:16>(v3287)
  t323 = extract<15:8>(v3287)
  t324 = extract<63:56>(v3300)
  t325 = extract<55:48>(v3300)
  t326 = extract<47:40>(v3300)
  t327 = extract<39:32>(v3300)
  t328 = extract<31:24>(v3300)
  t329 = extract<23:16>(v3300)
  t330 = extract<15:8>(v3300)
  t331 = extract<63:56>(v3315)
  t332 = extract<55:48>(v3315)
  t333 = extract<47:40>(v3315)
  t334 = extract<39:32>(v3315)
  t335 = extract<31:24>(v3315)
  t336 = extract<23:16>(v3315)
  t337 = extract<15:8>(v3315)
  t338 = extract<63:56>(v3328)
  t339 = extract<55:48>(v3328)
  t340 = extract<47:40>(v3328)
  t341 = extract<39:32>(v3328)
  t342 = extract<31:24>(v3328)
  t343 = extract<23:16>(v3328)
  t344 = extract<15:8>(v3328)
  t345 = extract<63:56>(v3341)
  t346 = extract<55:48>(v3341)
  t347 = extract<47:40>(v3341)
  t348 = extract<39:32>(v3341)
  t349 = extract<31:24>(v3341)
  t350 = extract<23:16>(v3341)
  t351 = extract<15:8>(v3341)
  t352 = extract<63:56>(v3367)
  t353 = extract<55:48>(v3367)
  t354 = extract<47:40>(v3367)
  t355 = extract<39:32>(v3367)
  t356 = extract<31:24>(v3367)
  t357 = extract<23:16>(v3367)
  t358 = extract<15:8>(v3367)
  t359 = (v3544 - 0x48)
  t360 = extract<31:0>(v3533)
  t361 = (v3559 + zext<?>(v3553))
  t362 = (v3639 - 0x50)
  t363 = (extract<31:0>(v3533) + zext<?>(v3648))
  t364 = extract<63:56>(v4146)
  t365 = extract<55:48>(v4146)
  t366 = extract<47:40>(v4146)
  t367 = extract<39:32>(v4146)
  t368 = extract<31:24>(v4146)
  t369 = extract<23:16>(v4146)
  t370 = extract<15:8>(v4146)
  t371 = extract<63:56>(v4557)
  t372 = extract<55:48>(v4557)
  t373 = extract<47:40>(v4557)
  t374 = extract<39:32>(v4557)
  t375 = extract<31:24>(v4557)
  t376 = extract<23:16>(v4557)
  t377 = extract<15:8>(v4557)
  t378 = extract<63:56>(v6154)
  t379 = extract<55:48>(v6154)
  t380 = extract<47:40>(v6154)
  t381 = extract<39:32>(v6154)
  t382 = extract<31:24>(v6154)
  t383 = extract<23:16>(v6154)
  t384 = extract<15:8>(v6154)
  t385 = extract<63:56>(v6496)
  t386 = extract<55:48>(v6496)
  t387 = extract<47:40>(v6496)
  t388 = extract<39:32>(v6496)
  t389 = extract<31:24>(v6496)
  t390 = extract<23:16>(v6496)
  t391 = extract<15:8>(v6496)
  t392 = extract<63:56>(v6522)
  t393 = extract<55:48>(v6522)
  t394 = extract<47:40>(v6522)
  t395 = extract<39:32>(v6522)
  t396 = extract<31:24>(v6522)
  t397 = extract<23:16>(v6522)
  t398 = extract<15:8>(v6522)
  t399 = extract<63:56>(v6457)
  t400 = extract<55:48>(v6457)
  t401 = extract<47:40>(v6457)
  t402 = extract<39:32>(v6457)
  t403 = extract<31:24>(v6457)
  t404 = extract<23:16>(v6457)
  t405 = extract<15:8>(v6457)
  t406 = extract<63:56>(v6592)
  t407 = extract<55:48>(v6592)
  t408 = extract<47:40>(v6592)
  t409 = extract<39:32>(v6592)
  t410 = extract<31:24>(v6592)
  t411 = extract<23:16>(v6592)
  t412 = extract<15:8>(v6592)
  t413 = extract<63:56>(v6627)
  t414 = extract<55:48>(v6627)
  t415 = extract<47:40>(v6627)
  t416 = extract<39:32>(v6627)
  t417 = extract<31:24>(v6627)
  t418 = extract<23:16>(v6627)
  t419 = extract<15:8>(v6627)
  t420 = extract<63:56>(v6725)
  t421 = extract<55:48>(v6725)
  t422 = extract<47:40>(v6725)
  t423 = extract<39:32>(v6725)
  t424 = extract<31:24>(v6725)
  t425 = extract<23:16>(v6725)
  t426 = extract<15:8>(v6725)
  t427 = extract<63:56>(v6944)
  t428 = extract<55:48>(v6944)
  t429 = extract<47:40>(v6944)
  t430 = extract<39:32>(v6944)
  t431 = extract<31:24>(v6944)
  t432 = extract<23:16>(v6944)
  t433 = extract<15:8>(v6944)
  t434 = extract<63:56>(v7219)
  t435 = extract<55:48>(v7219)
  t436 = extract<47:40>(v7219)
  t437 = extract<39:32>(v7219)
  t438 = extract<31:24>(v7219)
  t439 = extract<23:16>(v7219)
  t440 = extract<15:8>(v7219)
  t441 = extract<63:56>(v7453)
  t442 = extract<55:48>(v7453)
  t443 = extract<47:40>(v7453)
  t444 = extract<39:32>(v7453)
  t445 = extract<31:24>(v7453)
  t446 = extract<23:16>(v7453)
  t447 = extract<15:8>(v7453)
  t448 = extract<63:56>(v7457)
  t449 = extract<55:48>(v7457)
  t450 = extract<47:40>(v7457)
  t451 = extract<39:32>(v7457)
  t452 = extract<31:24>(v7457)
  t453 = extract<23:16>(v7457)
  t454 = extract<15:8>(v7457)
  t455 = extract<63:56>(v7477)
  t456 = extract<55:48>(v7477)
  t457 = extract<47:40>(v7477)
  t458 = extract<39:32>(v7477)
  t459 = extract<31:24>(v7477)
  t460 = extract<23:16>(v7477)
  t461 = extract<15:8>(v7477)
  t462 = extract<63:56>(v7473)
  t463 = extract<55:48>(v7473)
  t464 = extract<47:40>(v7473)
  t465 = extract<39:32>(v7473)
  t466 = extract<31:24>(v7473)
  t467 = extract<23:16>(v7473)
  t468 = extract<15:8>(v7473)
  t469 = extract<63:56>(v7431)
  t470 = extract<55:48>(v7431)
  t471 = extract<47:40>(v7431)
  t472 = extract<39:32>(v7431)
  t473 = extract<31:24>(v7431)
  t474 = extract<23:16>(v7431)
  t475 = extract<15:8>(v7431)
  t476 = extract<63:56>(v7487)
  t477 = extract<55:48>(v7487)
  t478 = extract<47:40>(v7487)
  t479 = extract<39:32>(v7487)
  t480 = extract<31:24>(v7487)
  t481 = extract<23:16>(v7487)
  t482 = extract<15:8>(v7487)
  t483 = extract<63:56>(v7465)
  t484 = extract<55:48>(v7465)
  t485 = extract<47:40>(v7465)
  t486 = extract<39:32>(v7465)
  t487 = extract<31:24>(v7465)
  t488 = extract<23:16>(v7465)
  t489 = extract<15:8>(v7465)
  t490 = extract<63:56>(v7613)
  t491 = extract<55:48>(v7613)
  t492 = extract<47:40>(v7613)
  t493 = extract<39:32>(v7613)
  t494 = extract<31:24>(v7613)
  t495 = extract<23:16>(v7613)
  t496 = extract<15:8>(v7613)
  t497 = extract<63:56>(v7615)
  t498 = extract<55:48>(v7615)
  t499 = extract<47:40>(v7615)
  t500 = extract<39:32>(v7615)
  t501 = extract<31:24>(v7615)
  t502 = extract<23:16>(v7615)
  t503 = extract<15:8>(v7615)
  t504 = extract<31:0>(v7755)
  t505 = -(v7802)
  t506 = extract<63:56>(v7459)
  t507 = extract<55:48>(v7459)
  t508 = extract<47:40>(v7459)
  t509 = extract<39:32>(v7459)
  t510 = extract<31:24>(v7459)
  t511 = extract<23:16>(v7459)
  t512 = extract<15:8>(v7459)
  t513 = extract<7:0>(v7883)
  t514 = (0x2 * extract<7:0>(v7883))
  t515 = (0x3 * extract<7:0>(v7883))
  t516 = (0x4 * extract<7:0>(v7883))
  t517 = (0x5 * extract<7:0>(v7883))
  t518 = (0x6 * extract<7:0>(v7883))
  t519 = (0x7 * extract<7:0>(v7883))
  t520 = (0x8 * extract<7:0>(v7883))
  t521 = (0x9 * extract<7:0>(v7883))
  t522 = (0xa * extract<7:0>(v7883))
  t523 = (0xb * extract<7:0>(v7883))
  t524 = (0xc * extract<7:0>(v7883))
  t525 = (0xd * extract<7:0>(v7883))
  t526 = (0xe * extract<7:0>(v7883))
  t527 = (0xf * extract<7:0>(v7883))
  t528 = (0x10 * extract<7:0>(v7883))
  t529 = (0x11 * extract<7:0>(v7883))
  t530 = (0x12 * extract<7:0>(v7883))
  t531 = (0x13 * extract<7:0>(v7883))
  t532 = (0x14 * extract<7:0>(v7883))
  t533 = (0x15 * extract<7:0>(v7883))
  t534 = (0x16 * extract<7:0>(v7883))
  t535 = (0x17 * extract<7:0>(v7883))
  t536 = (0x18 * extract<7:0>(v7883))
  t537 = (0x19 * extract<7:0>(v7883))
  t538 = (0x1a * extract<7:0>(v7883))
  t539 = (0x1b * extract<7:0>(v7883))
  t540 = (0x1c * extract<7:0>(v7883))
  t541 = (0x1d * extract<7:0>(v7883))
  t542 = (0x1e * extract<7:0>(v7883))
  t543 = (0x1f * extract<7:0>(v7883))
  t544 = (0x20 * extract<7:0>(v7883))
  t545 = (0x21 * extract<7:0>(v7883))
  t546 = (0x22 * extract<7:0>(v7883))
  t547 = (0x23 * extract<7:0>(v7883))
  t548 = (0x24 * extract<7:0>(v7883))
  t549 = (0x25 * extract<7:0>(v7883))
  t550 = (0x26 * extract<7:0>(v7883))
  t551 = (0x27 * extract<7:0>(v7883))
  t552 = (0x28 * extract<7:0>(v7883))
  t553 = (0x29 * extract<7:0>(v7883))
  t554 = (0x2a * extract<7:0>(v7883))
  t555 = (0x2b * extract<7:0>(v7883))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18113c156: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c4bbe5: mov rbp, rsp
    rbp = v2770;

    // 0x180c4bbef: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180c4bbf7: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180c4bc09: mov rcx, rsi
    rcx = v2792;

    // 0x180c4bc0c: and rcx, rax
    rcx = t1;

    // 0x180c4bc0f: lea rdx, [rsi + 0x58]
    rdx = t2;

    // 0x180c4bc13: and rdx, rax
    rdx = t3;

    // 0x180c4bc16: mov r8, rsi
    r8 = v2792;

    // 0x180c4bc19: shr r8, 0x26
    r8 = t4;

    // 0x180c4bc20: adc r8d, 0
    r8 = t5;

    // 0x180c4bc24: shl r8, 0x26
    r8 = t6;

    // 0x180c4bc28: or r8, rdx
    r8 = t7;

    // 0x180c4bc4e: mov rax, rcx
    rax = v2887;

    // 0x180c4bc5c: mov rdi, rbx
    rdi = v2902;

    // 0x180c4bc5f: sub rdi, r8
    rdi = t8;

    // 0x180c4bc6c: mov r11, rsi
    r11 = v2792;

    // 0x180c4bc6f: xor r11, r10
    r11 = t9;

    // 0x180c4bc72: imul r11, r10
    r11 = t10;

    // 0x180c4bc76: mov rcx, r11
    rcx = v2925;

    // 0x180c4bc79: shr rcx, 0x3c
    rcx = t11;

    // 0x180c4bc7d: mov rdx, r11
    rdx = v2925;

    // 0x180c4bc80: shr rdx, 0x20
    rdx = t12;

    // 0x180c4bc84: shr rdx, cl
    rdx = t13;

    // 0x180c4bc87: xor rdx, r11
    rdx = t14;

    // 0x180c4bc94: mov r14, rsi
    r14 = v2792;

    // 0x180c4bc97: xor r14, r11
    r14 = t15;

    // 0x180c4bc9a: imul r14, r11
    r14 = t16;

    // 0x180c4bc9e: mov rcx, r14
    rcx = v2972;

    // 0x180c4bca1: shr rcx, 0x3c
    rcx = t17;

    // 0x180c4bca5: mov r15, r14
    r15 = v2972;

    // 0x180c4bca8: shr r15, 0x20
    r15 = t18;

    // 0x180c4bcac: shr r15, cl
    r15 = t19;

    // 0x180c4bcb3: imul rdx, r10
    rdx = t20;

    // 0x180c4bcb7: xor r15, r14
    r15 = t21;

    // 0x180c4bcba: imul r15, r11
    r15 = t22;

    // 0x180c4bcbe: xor r15, rdx
    r15 = t23;

    // 0x180c4bccb: xor r11, r15
    r11 = t24;

    // 0x180c4bcd8: mov r14, rsi
    r14 = v2792;

    // 0x180c4bcdb: xor r14, r10
    r14 = t25;

    // 0x180c4bcde: imul r14, r10
    r14 = t26;

    // 0x180c4bce2: mov rcx, r14
    rcx = v3047;

    // 0x180c4bce5: shr rcx, 0x3c
    rcx = t27;

    // 0x180c4bce9: mov r15, r14
    r15 = v3047;

    // 0x180c4bcec: shr r15, 0x20
    r15 = t28;

    // 0x180c4bcf0: shr r15, cl
    r15 = t29;

    // 0x180c4bcf3: xor r15, r14
    r15 = t30;

    // 0x180c4bcf6: imul r15, r10
    r15 = t31;

    // 0x180c4bcfa: xor r15, rdx
    r15 = t32;

    // 0x180c4bd07: xor rcx, r15
    rcx = t33;

    // 0x180c4bd0d: or rcx, r11
    rcx = t34;

    // 0x180c4bd10: sete r10b
    r10 = t35;

    // 0x180c4bd1e: mov r14, rsi
    r14 = v2792;

    // 0x180c4bd21: xor r14, r11
    r14 = t36;

    // 0x180c4bd24: imul r14, r11
    r14 = t37;

    // 0x180c4bd28: mov rcx, r14
    rcx = v3130;

    // 0x180c4bd2b: shr rcx, 0x3c
    rcx = t38;

    // 0x180c4bd2f: mov r15, r14
    r15 = v3130;

    // 0x180c4bd32: shr r15, 0x20
    r15 = t39;

    // 0x180c4bd36: shr r15, cl
    r15 = t40;

    // 0x180c4bd39: xor r15, r14
    r15 = t41;

    // 0x180c4bd3c: imul r15, r11
    r15 = t42;

    // 0x180c4bd40: xor r15, rdx
    r15 = t43;

    // 0x180c4bd55: sete cl
    rcx = t44;

    // 0x180c4bd58: and ecx, r10d
    rcx = t45;

    // 0x180c4bd69: imul rcx, r10
    rcx = t46;

    // 0x180c4bd6d: add rcx, qword ptr [r12 + 0x50]
    rcx = t47;

    // 0x180c4bd79: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180c4bd81: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180c4bd8d: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180c4bd96: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180c4bda2: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180c4bdb1: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180c4bdbd: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180c4bdc5: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180c4bdd4: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180c4bde0: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180c4bdef: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180c4bdfe: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180c4be2d: mov rcx, rbx
    rcx = v2902;

    // 0x180c4be4a: mov r15, qword ptr [rbp - 0x10]
    r15 = v2887;

    // 0x180c4be5d: mov r9, r11
    r9 = v3313;

    // 0x180c4be9b: mov rdi, rsi
    rdi = v2792;

    // 0x180c4be9e: shr rdi, 0x27
    rdi = t48;

    // 0x180c4bea2: lea r8, [rsi + 0x48]
    r8 = t49;

    // 0x180c4beb0: and r8, r14
    r8 = t50;

    // 0x180c4beb7: mov r10d, edi
    r10 = t51;

    // 0x180c4beba: adc r10d, 0
    r10 = t52;

    // 0x180c4bebe: shl r10, 0x27
    r10 = t53;

    // 0x180c4bec2: sub r8, rbx
    r8 = t54;

    // 0x180c4bec5: add r8, r10
    r8 = t55;

    // 0x180c4bef0: lea r11, [rsi + 0x50]
    r11 = t56;

    // 0x180c4bef4: and r11, r14
    r11 = t57;

    // 0x180c4befb: adc edi, 0
    rdi = t58;

    // 0x180c4befe: shl rdi, 0x27
    rdi = t59;

    // 0x180c4bf02: sub r11, rbx
    r11 = t60;

    // 0x180c4bf05: add r11, rdi
    r11 = t61;

    // 0x180c4bf10: sub r11, r10
    r11 = v3678;

    // 0x180c4bf13: lea rdi, [r10 + rbx]
    rdi = v2902;

    // 0x180c4bf3a: mov r10, r15
    r10 = v3713;

    // 0x180c4bf52: add r8, qword ptr [rbp - 0x68]
    r8 = t62;

    // 0x180c4bf56: sub r11, r8
    r11 = t63;

    // 0x180c4bf63: add r10, r11
    r10 = t64;

    // 0x180c4bf6a: add r10, r15
    r10 = v3796;

    // 0x180c4bf81: mov r15, r9
    r15 = v3471;

    // 0x180c4bf84: sub r15, r8
    r15 = t65;

    // 0x180c4bf87: add r15, r11
    r15 = t66;

    // 0x180c4bf8a: mov r14, qword ptr [rbp - 0x10]
    r14 = v2887;

    // 0x180c4bf92: sub r15, r10
    r15 = v3849;

    // 0x180c4bf9f: add r11, r15
    r11 = t67;

    // 0x180c4bfa2: add r10, r8
    r10 = v3778;

    // 0x180c4bfad: add r10, r11
    r10 = v3881;

    // 0x180c4bfe2: add r8, r10
    r8 = v3947;

    // 0x180c4c011: mov r8, r11
    r8 = v3914;

    // 0x180c4c018: mov rcx, r11
    rcx = v3914;

    // 0x180c4c034: or r8, r10
    r8 = v4030;

    // 0x180c4c04b: xor rsi, r10
    rsi = t68;

    // 0x180c4c04e: imul rsi, r10
    rsi = t69;

    // 0x180c4c052: mov rcx, rsi
    rcx = v4100;

    // 0x180c4c055: shr rcx, 0x3c
    rcx = t70;

    // 0x180c4c059: mov r9, rsi
    r9 = v4100;

    // 0x180c4c05c: shr r9, 0x20
    r9 = t71;

    // 0x180c4c060: shr r9, cl
    r9 = t72;

    // 0x180c4c067: imul rbx, rcx
    rbx = v4083;

    // 0x180c4c06b: xor r9, rsi
    r9 = t73;

    // 0x180c4c06e: imul r9, r10
    r9 = t74;

    // 0x180c4c072: xor r9, rdx
    r9 = t75;

    // 0x180c4c086: mov r11, qword ptr [rbp - 0x60]
    r11 = v3300;

    // 0x180c4c08a: mov rdi, r11
    rdi = v4166;

    // 0x180c4c08d: xor rdi, rsi
    rdi = t76;

    // 0x180c4c090: imul rdi, rsi
    rdi = t77;

    // 0x180c4c094: mov rcx, rdi
    rcx = v4177;

    // 0x180c4c097: shr rcx, 0x3c
    rcx = t78;

    // 0x180c4c09b: mov rdx, rdi
    rdx = v4177;

    // 0x180c4c09e: shr rdx, 0x20
    rdx = t79;

    // 0x180c4c0a2: shr rdx, cl
    rdx = t80;

    // 0x180c4c0af: mov r15, r11
    r15 = v4166;

    // 0x180c4c0b2: xor r15, r10
    r15 = t81;

    // 0x180c4c0b5: imul r15, r10
    r15 = t82;

    // 0x180c4c0b9: mov rcx, r15
    rcx = v4217;

    // 0x180c4c0bc: shr rcx, 0x3c
    rcx = t83;

    // 0x180c4c0c7: mov r12, r15
    r12 = v4217;

    // 0x180c4c0ca: shr r12, 0x20
    r12 = t84;

    // 0x180c4c0ce: shr r12, cl
    r12 = t85;

    // 0x180c4c0d1: xor rdx, rdi
    rdx = t86;

    // 0x180c4c0d4: imul rdx, rsi
    rdx = t87;

    // 0x180c4c0d8: xor r12, r15
    r12 = t88;

    // 0x180c4c0db: imul r12, r10
    r12 = t89;

    // 0x180c4c0df: xor r12, rdx
    r12 = t90;

    // 0x180c4c0ec: xor rsi, r12
    rsi = t91;

    // 0x180c4c0f9: mov r10, r11
    r10 = v4166;

    // 0x180c4c0fc: xor r10, rdi
    r10 = t92;

    // 0x180c4c0ff: imul r10, rdi
    r10 = t93;

    // 0x180c4c103: mov rcx, r10
    rcx = v4306;

    // 0x180c4c106: shr rcx, 0x3c
    rcx = t94;

    // 0x180c4c10a: mov r15, r10
    r15 = v4306;

    // 0x180c4c10d: shr r15, 0x20
    r15 = t95;

    // 0x180c4c111: shr r15, cl
    r15 = t96;

    // 0x180c4c114: xor r15, r10
    r15 = t97;

    // 0x180c4c117: imul r15, rdi
    r15 = t98;

    // 0x180c4c11b: xor r15, rdx
    r15 = t99;

    // 0x180c4c128: xor r10, r15
    r10 = t100;

    // 0x180c4c135: mov r15, r11
    r15 = v4166;

    // 0x180c4c138: xor r15, rdi
    r15 = t101;

    // 0x180c4c13b: imul r15, rdi
    r15 = t102;

    // 0x180c4c13f: mov rcx, r15
    rcx = v4373;

    // 0x180c4c142: shr rcx, 0x3c
    rcx = t103;

    // 0x180c4c146: mov r12, r15
    r12 = v4373;

    // 0x180c4c149: shr r12, 0x20
    r12 = t104;

    // 0x180c4c14d: shr r12, cl
    r12 = t105;

    // 0x180c4c150: or r10, rsi
    r10 = t106;

    // 0x180c4c153: xor r12, r15
    r12 = t107;

    // 0x180c4c156: imul r12, rdi
    r12 = t108;

    // 0x180c4c15a: xor r12, rdx
    r12 = t109;

    // 0x180c4c167: xor rcx, r12
    rcx = t110;

    // 0x180c4c174: add rdi, r9
    rdi = t111;

    // 0x180c4c177: imul rdi, qword ptr [rbp - 0x38]
    rdi = t112;

    // 0x180c4c182: mov r13, r14
    r13 = v3857;

    // 0x180c4c193: mov rsi, r14
    rsi = v4472;

    // 0x180c4c196: sub rsi, rdi
    rsi = t113;

    // 0x180c4c1a0: or rcx, r10
    rcx = t114;

    // 0x180c4c1a8: sete r9b
    r9 = t115;

    // 0x180c4c1b6: mov r10, r11
    r10 = v4166;

    // 0x180c4c1b9: xor r10, r8
    r10 = t116;

    // 0x180c4c1bc: imul r10, r8
    r10 = t117;

    // 0x180c4c1c0: mov rcx, r10
    rcx = v4517;

    // 0x180c4c1c3: shr rcx, 0x3c
    rcx = t118;

    // 0x180c4c1c7: mov r11, r10
    r11 = v4517;

    // 0x180c4c1ca: shr r11, 0x20
    r11 = t119;

    // 0x180c4c1ce: shr r11, cl
    r11 = t120;

    // 0x180c4c1d1: xor r11, r10
    r11 = t121;

    // 0x180c4c1d4: imul r11, r8
    r11 = t122;

    // 0x180c4c1d8: xor r11, rdx
    r11 = t123;

    // 0x180c4c1e2: add rsi, rdi
    rsi = v4446;

    // 0x180c4c1e5: mov rcx, r11
    rcx = v4557;

    // 0x180c4c1e8: sub rcx, rsi
    rcx = t124;

    // 0x180c4c1f5: add rdi, rcx
    rdi = t125;

    // 0x180c4c202: mov r10, rax
    r10 = v4502;

    // 0x180c4c205: xor r10, r8
    r10 = v4603;

    // 0x180c4c20c: mov rcx, r10
    rcx = v4614;

    // 0x180c4c213: mov rdx, r10
    rdx = v4614;

    // 0x180c4c22a: mov r12, rax
    r12 = v4502;

    // 0x180c4c22d: xor r12, r15
    r12 = v4650;

    // 0x180c4c234: mov rcx, r12
    rcx = v4661;

    // 0x180c4c23b: mov r10, r12
    r10 = v4661;

    // 0x180c4c25d: mov r15, rax
    r15 = v4502;

    // 0x180c4c260: xor r15, r8
    r15 = v4712;

    // 0x180c4c267: mov rcx, r15
    rcx = v4723;

    // 0x180c4c26e: mov r12, r15
    r12 = v4723;

    // 0x180c4c275: shr r12, cl
    r12 = v4738;

    // 0x180c4c2b8: or rcx, r8
    rcx = v4792;

    // 0x180c4c2c9: mov r15, rax
    r15 = v4502;

    // 0x180c4c2cc: xor r15, r10
    r15 = v4841;

    // 0x180c4c2d3: mov rcx, r15
    rcx = v4852;

    // 0x180c4c2da: mov r12, r15
    r12 = v4852;

    // 0x180c4c316: mov r9, r8
    r9 = v4932;

    // 0x180c4c327: xor rax, r8
    rax = v4952;

    // 0x180c4c32e: mov rcx, rax
    rcx = v4961;

    // 0x180c4c335: mov r10, rax
    r10 = v4961;

    // 0x180c4c350: add rdi, rsi
    rdi = v4575;

    // 0x180c4c353: mov rax, r10
    rax = v5001;

    // 0x180c4c356: sub rax, rdi
    rax = t126;

    // 0x180c4c363: add r11, rax
    r11 = t127;

    // 0x180c4c374: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3914;

    // 0x180c4c378: mov rsi, rbx
    rsi = v5053;

    // 0x180c4c37b: xor rsi, rax
    rsi = v5051;

    // 0x180c4c382: mov rcx, rsi
    rcx = v5064;

    // 0x180c4c389: mov rdx, rsi
    rdx = v5064;

    // 0x180c4c393: sub r14, rdi
    r14 = t128;

    // 0x180c4c396: sub r14, r11
    r14 = v5093;

    // 0x180c4c3aa: mov r8, rbx
    r8 = v5053;

    // 0x180c4c3ad: xor r8, rsi
    r8 = v5120;

    // 0x180c4c3b4: mov rcx, r8
    rcx = v5131;

    // 0x180c4c3bb: mov rax, r8
    rax = v5131;

    // 0x180c4c3d9: mov r8, rbx
    r8 = v5053;

    // 0x180c4c3dc: xor r8, rsi
    r8 = v5178;

    // 0x180c4c3e3: mov rcx, r8
    rcx = v5189;

    // 0x180c4c3ea: mov r10, r8
    r10 = v5189;

    // 0x180c4c418: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2794;

    // 0x180c4c41f: mov r15, qword ptr [rbp - 0x20]
    r15 = v3529;

    // 0x180c4c448: mov r8, rbx
    r8 = v5053;

    // 0x180c4c44b: xor r8, rsi
    r8 = v5306;

    // 0x180c4c452: mov rcx, r8
    rcx = v5317;

    // 0x180c4c459: mov r10, r8
    r10 = v5317;

    // 0x180c4c48f: mov r12, rsi
    r12 = v5397;

    // 0x180c4c49c: mov rsi, rbx
    rsi = v5053;

    // 0x180c4c49f: xor rsi, rdx
    rsi = v5406;

    // 0x180c4c4a6: mov rcx, rsi
    rcx = v5417;

    // 0x180c4c4ad: mov r8, rsi
    r8 = v5417;

    // 0x180c4c4c5: mov rax, r8
    rax = v5457;

    // 0x180c4c4c8: sub rax, rdi
    rax = t129;

    // 0x180c4c4cb: sub rax, r11
    rax = v5477;

    // 0x180c4c4ce: sub rax, r14
    rax = v5485;

    // 0x180c4c4db: add r9, rax
    r9 = t130;

    // 0x180c4c4de: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3686;

    // 0x180c4c4e2: mov rcx, rsi
    rcx = v5511;

    // 0x180c4c4f2: mov rax, qword ptr [rbp - 0x30]
    rax = v3713;

    // 0x180c4c4f6: mov rdx, rax
    rdx = v5524;

    // 0x180c4c4ff: mov r8, rsi
    r8 = v5511;

    // 0x180c4c502: sub r8, rax
    r8 = v5543;

    // 0x180c4c514: mov rbx, rax
    rbx = v5524;

    // 0x180c4c52e: or rsi, r8
    rsi = v5553;

    // 0x180c4c53b: mov rbx, rsi
    rbx = v5638;

    // 0x180c4c53e: xor rbx, r8
    rbx = v5645;

    // 0x180c4c545: mov rcx, rbx
    rcx = v5656;

    // 0x180c4c54c: mov rdx, rbx
    rdx = v5656;

    // 0x180c4c567: mov rbx, rsi
    rbx = v5638;

    // 0x180c4c56a: xor rbx, r8
    rbx = v5696;

    // 0x180c4c571: mov rcx, rbx
    rcx = v5707;

    // 0x180c4c578: mov r13, rbx
    r13 = v5707;

    // 0x180c4c596: mov rax, rsi
    rax = v5638;

    // 0x180c4c599: xor rax, r8
    rax = v5754;

    // 0x180c4c5a0: mov rcx, rax
    rcx = v5765;

    // 0x180c4c5a7: mov rbx, rax
    rbx = v5765;

    // 0x180c4c5d5: or rax, rcx
    rax = v5796;

    // 0x180c4c5e5: mov r8, rsi
    r8 = v5638;

    // 0x180c4c5e8: xor r8, rax
    r8 = v5839;

    // 0x180c4c5ef: mov rcx, r8
    rcx = v5850;

    // 0x180c4c5f6: mov rdx, r8
    rdx = v5850;

    // 0x180c4c61f: mov rdx, rcx
    rdx = v5921;

    // 0x180c4c62c: xor rsi, rax
    rsi = v5925;

    // 0x180c4c633: mov rcx, rsi
    rcx = v5934;

    // 0x180c4c63a: mov r15, rsi
    r15 = v5934;

    // 0x180c4c653: mov rax, r15
    rax = v5983;

    // 0x180c4c656: sub rax, rdi
    rax = t131;

    // 0x180c4c659: sub rax, r11
    rax = v5992;

    // 0x180c4c65c: sub rax, r14
    rax = v6000;

    // 0x180c4c65f: sub rax, r9
    rax = v6008;

    // 0x180c4c66c: add rcx, rax
    rcx = t132;

    // 0x180c4c66f: add rdi, qword ptr [rbp - 0x70]
    rdi = t133;

    // 0x180c4c673: add rdi, r11
    rdi = v6034;

    // 0x180c4c676: add rdi, r14
    rdi = v6042;

    // 0x180c4c679: add rdi, r9
    rdi = v6050;

    // 0x180c4c67c: mov r8, rdx
    r8 = v5965;

    // 0x180c4c683: add rdi, rcx
    rdi = v6058;

    // 0x180c4c686: mov rax, qword ptr [rbp - 0x40]
    rax = v3261;

    // 0x180c4c68a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3328;

    // 0x180c4c68e: sub rax, rcx
    rax = t134;

    // 0x180c4c691: mov rbx, r12
    rbx = v5404;

    // 0x180c4c694: or rbx, qword ptr [rbp - 0x10]
    rbx = v5269;

    // 0x180c4c698: mov r14, qword ptr [rbp - 0x50]
    r14 = v4452;

    // 0x180c4c69c: mov rsi, r14
    rsi = v6101;

    // 0x180c4c69f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4810;

    // 0x180c4c6a6: or rsi, rdx
    rsi = v6105;

    // 0x180c4c6a9: or rsi, rbx
    rsi = v6094;

    // 0x180c4c6ac: or rsi, r8
    rsi = v6066;

    // 0x180c4c6af: mov r11, r8
    r11 = v6066;

    // 0x180c4c6b6: mov r8, qword ptr [rbp - 0x48]
    r8 = v4932;

    // 0x180c4c6ba: or rsi, r8
    rsi = v6141;

    // 0x180c4c6c1: add rax, rcx
    rax = v6082;

    // 0x180c4c6c8: mov rax, qword ptr [rbp - 0x90]
    rax = v4908;

    // 0x180c4c6cf: or rax, qword ptr [rbp - 0xa0]
    rax = v4754;

    // 0x180c4c6d6: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3274;

    // 0x180c4c6dd: sub rcx, qword ptr [rbp - 0x18]
    rcx = v6182;

    // 0x180c4c6e1: or rax, qword ptr [rbp - 0xa8]
    rax = v4792;

    // 0x180c4c6f5: mov r10, rdx
    r10 = v6105;

    // 0x180c4c6f8: or rbx, r11
    rbx = v6128;

    // 0x180c4c6fb: or r9, rbx
    r9 = v6219;

    // 0x180c4c70c: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3471;

    // 0x180c4c72b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3713;

    // 0x180c4c736: imul r13, qword ptr [rbp - 0x38]
    r13 = t135;

    // 0x180c4c73b: sub rcx, r13
    rcx = t136;

    // 0x180c4c748: add rcx, rax
    rcx = t137;

    // 0x180c4c755: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3287;

    // 0x180c4c75c: imul rax, r11
    rax = t138;

    // 0x180c4c760: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3425;

    // 0x180c4c767: add rax, r12
    rax = t139;

    // 0x180c4c76a: add r12, r11
    r12 = t140;

    // 0x180c4c76d: sub rax, rdx
    rax = t141;

    // 0x180c4c770: sub r12, rdx
    r12 = t142;

    // 0x180c4c773: sub rax, r13
    rax = t143;

    // 0x180c4c776: sub r12, r13
    r12 = t144;

    // 0x180c4c779: add r13, qword ptr [rbp - 0x100]
    r13 = t145;

    // 0x180c4c780: mov r11, rcx
    r11 = v6287;

    // 0x180c4c783: mov rdx, r14
    rdx = v6101;

    // 0x180c4c78a: sub rax, r11
    rax = v6337;

    // 0x180c4c78d: sub rcx, r11
    rcx = v6287;

    // 0x180c4c790: sub r12, r11
    r12 = v6345;

    // 0x180c4c793: add r13, r11
    r13 = v6353;

    // 0x180c4c79a: mov r14, r10
    r14 = v6217;

    // 0x180c4c79d: sub rcx, rax
    rcx = v6377;

    // 0x180c4c7a0: mov r11, r12
    r11 = v6385;

    // 0x180c4c7a3: sub r11, rax
    r11 = v6415;

    // 0x180c4c7a6: add r13, rax
    r13 = v6393;

    // 0x180c4c7ad: sub r11, rcx
    r11 = v6417;

    // 0x180c4c7b0: add r13, rcx
    r13 = v6425;

    // 0x180c4c7b7: add r13, r11
    r13 = v6445;

    // 0x180c4c7ba: mov r11, qword ptr [rbp - 0x18]
    r11 = v3914;

    // 0x180c4c7be: add r9, r11
    r9 = v6465;

    // 0x180c4c7c1: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3300;

    // 0x180c4c7c5: sub r11, rcx
    r11 = t146;

    // 0x180c4c7c8: mov rax, qword ptr [rbp - 0x80]
    rax = v5373;

    // 0x180c4c7dd: lea rax, [rax + rdi + 0x28eee]
    rax = t147;

    // 0x180c4c7e9: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x180c4c7f4: mov rax, qword ptr [rbp - 0x40]
    rax = v6154;

    // 0x180c4c80a: setne al
    rax = t148;

    // 0x180c4c811: or al, r9b
    rax = t148;

    // 0x180c4c81c: mov r8, qword ptr [rbp - 0x20]
    r8 = v6066;

    // 0x180c4c823: mov rax, r11
    rax = v6477;

    // 0x180c4c82a: add rax, rcx
    rax = v6475;

    // 0x180c4c835: mov rax, qword ptr [rbp - 0x110]
    rax = v3248;

    // 0x180c4c83c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3315;

    // 0x180c4c843: sub rcx, rax
    rcx = t149;

    // 0x180c4c84a: add rcx, rax
    rcx = v6611;

    // 0x180c4c85f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3686;

    // 0x180c4c867: add rax, qword ptr [rbp - 0x118]
    rax = v3341;

    // 0x180c4c86e: mov cl, byte ptr [rbp - 2]
    rcx = t150;

    // 0x180c4c871: not cl
    rcx = t151;

    // 0x180c4c873: or cl, r9b
    rcx = t152;

    // 0x180c4c87c: or rsi, qword ptr [rbp - 0x28]
    rsi = v6675;

    // 0x180c4c880: imul rsi, rax
    rsi = v6654;

    // 0x180c4c8a0: add rax, rsi
    rax = v6689;

    // 0x180c4c8a3: sub r9, rsi
    r9 = t153;

    // 0x180c4c8aa: add r9, rax
    r9 = v6705;

    // 0x180c4c8b5: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3354;

    // 0x180c4c8bc: mov rsi, rcx
    rsi = v6744;

    // 0x180c4c8c6: add rsi, qword ptr [rbp - 0x120]
    rsi = v3380;

    // 0x180c4c8db: sub rax, rsi
    rax = v6765;

    // 0x180c4c8de: mov r13, qword ptr [rbp - 0x38]
    r13 = v3192;

    // 0x180c4c8e6: add rax, rsi
    rax = v6755;

    // 0x180c4c8f7: sub rsi, rax
    rsi = v6793;

    // 0x180c4c8fa: mov r9, rsi
    r9 = v6797;

    // 0x180c4c8fd: mov rdi, rdx
    rdi = v6363;

    // 0x180c4c912: sub r11, rax
    r11 = v6815;

    // 0x180c4c915: sub r11, r9
    r11 = v6819;

    // 0x180c4c918: mov r8, r14
    r8 = v6405;

    // 0x180c4c923: sub rsi, r14
    rsi = v6797;

    // 0x180c4c926: add r14, rax
    r14 = v6783;

    // 0x180c4c929: sub rcx, rax
    rcx = v6744;

    // 0x180c4c92c: sub rcx, r9
    rcx = v6859;

    // 0x180c4c92f: sub rcx, r11
    rcx = v6867;

    // 0x180c4c932: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4932;

    // 0x180c4c93a: add r14, rsi
    r14 = v6885;

    // 0x180c4c93d: sub rcx, rsi
    rcx = v6875;

    // 0x180c4c944: add rcx, r14
    rcx = v6889;

    // 0x180c4c94f: mov rax, qword ptr [rbp - 0x130]
    rax = v3367;

    // 0x180c4c956: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3713;

    // 0x180c4c95a: sub rcx, rax
    rcx = t154;

    // 0x180c4c961: add rcx, rax
    rcx = v6928;

    // 0x180c4c976: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4146;

    // 0x180c4c97d: sub rax, rcx
    rax = t155;

    // 0x180c4c984: add rax, rcx
    rax = v6965;

    // 0x180c4c987: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4557;

    // 0x180c4c98e: sub rcx, rax
    rcx = t156;

    // 0x180c4c99b: add rsi, rcx
    rsi = t157;

    // 0x180c4c99e: mov r9, rax
    r9 = v6979;

    // 0x180c4c9a1: neg r9
    r9 = t158;

    // 0x180c4c9a8: mov r14, r8
    r14 = v6835;

    // 0x180c4c9ab: mov r11, r9
    r11 = v7009;

    // 0x180c4c9ae: sub r11, rsi
    r11 = v7023;

    // 0x180c4c9bb: add rdi, r11
    rdi = t159;

    // 0x180c4c9be: add rdi, qword ptr [rbp - 0xb0]
    rdi = t160;

    // 0x180c4c9c9: mov rcx, rdx
    rcx = v6883;

    // 0x180c4c9cc: sub r9, rsi
    r9 = v7009;

    // 0x180c4c9cf: sub r9, rdi
    r9 = v7057;

    // 0x180c4c9d2: add r11, qword ptr [rbp - 0x78]
    r11 = t161;

    // 0x180c4c9e0: add r10, r9
    r10 = t162;

    // 0x180c4c9e3: mov r8, qword ptr [rbp - 0x10]
    r8 = v5269;

    // 0x180c4c9eb: sub r11, r10
    r11 = v7073;

    // 0x180c4c9ee: sub r11, rdi
    r11 = v7097;

    // 0x180c4c9fb: add rbx, r11
    rbx = t163;

    // 0x180c4c9fe: sub r9, r10
    r9 = v7065;

    // 0x180c4ca01: add r9, r15
    r9 = t164;

    // 0x180c4ca04: mov r11, qword ptr [rbp - 0x28]
    r11 = v5404;

    // 0x180c4ca0c: sub r9, rbx
    r9 = v7131;

    // 0x180c4ca19: add rdx, r9
    rdx = t165;

    // 0x180c4ca1c: add rax, qword ptr [rbp - 0x70]
    rax = t166;

    // 0x180c4ca20: add rax, rsi
    rax = v7163;

    // 0x180c4ca23: add rax, rdi
    rax = v7171;

    // 0x180c4ca26: add rax, r10
    rax = v7179;

    // 0x180c4ca29: add rax, rbx
    rax = v7187;

    // 0x180c4ca36: add rsi, rax
    rsi = t167;

    // 0x180c4ca39: mov r10, qword ptr [rbp - 0x20]
    r10 = v6066;

    // 0x180c4ca41: add rsi, rdx
    rsi = v7205;

    // 0x180c4ca56: imul rsi, r13
    rsi = t168;

    // 0x180c4ca64: lea rax, [rsi + rdx]
    rax = t169;

    // 0x180c4ca6d: sub rsi, rax
    rsi = v7240;

    // 0x180c4ca7a: add rdi, rsi
    rdi = t170;

    // 0x180c4ca81: sub rsi, rdi
    rsi = v7252;

    // 0x180c4ca8e: add r9, rsi
    r9 = t171;

    // 0x180c4ca95: sub rsi, r9
    rsi = v7274;

    // 0x180c4ca98: add rdx, rsi
    rdx = t172;

    // 0x180c4ca9f: mov rcx, r11
    rcx = v7139;

    // 0x180c4caa2: or rcx, r10
    rcx = v7213;

    // 0x180c4caa5: sub rsi, rdx
    rsi = v7296;

    // 0x180c4cab2: add r8, rsi
    r8 = t173;

    // 0x180c4cab9: add rax, qword ptr [rbp - 0x138]
    rax = v3216;

    // 0x180c4cac0: add rax, rdi
    rax = v7347;

    // 0x180c4cac3: add rax, r9
    rax = v7355;

    // 0x180c4cac6: add rax, rdx
    rax = v7363;

    // 0x180c4cac9: add rax, r8
    rax = v7371;

    // 0x180c4cad6: add rdx, rax
    rdx = t174;

    // 0x180c4cad9: add rdx, qword ptr [rbp - 0x18]
    rdx = t175;

    // 0x180c4cae4: pop rbp
    rbp = v2057;

    // 0x1803eeecd: mov rsp, r12
    rsp = v6509;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6522;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6467;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6457;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6592;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6627;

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
    r13 = v6725;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6909;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6944;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v7437;

    // 0x180019c53: mov rbp, rdx
    rbp = v7447;

    // 0x180019c56: mov rsi, rcx
    rsi = v7445;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v3985;

    // 0x180019c6b: mov rdi, r9
    rdi = v7459;

    // 0x180019c6e: imul rdi, rdx
    rdi = t176;

    // 0x180019c72: mov r8, rdi
    r8 = v7625;

    // 0x180019c75: shr r8, 0x20
    r8 = t177;

    // 0x180019c79: mov rcx, rdi
    rcx = v7625;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t178;

    // 0x180019c80: shr r8, cl
    r8 = t179;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v7664;

    // 0x180019c97: sub rcx, r12
    rcx = v7666;

    // 0x180019ca3: xor rdi, r8
    rdi = t180;

    // 0x180019ca6: imul rdi, rdx
    rdi = t181;

    // 0x180019caa: xor rdi, r9
    rdi = t182;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v7662;

    // 0x180019cb8: sub rcx, r13
    rcx = v7716;

    // 0x180019cc4: sub rax, r13
    rax = v7664;

    // 0x180019cd1: imul rcx, rdi
    rcx = t183;

    // 0x180019cdf: xor r15, rcx
    r15 = t184;

    // 0x180019ce7: mov rbp, rax
    rbp = v7739;

    // 0x180019cea: mov ecx, r15d
    rcx = t185;

    // 0x180019cfa: imul rcx, rdi
    rcx = t186;

    // 0x180019d08: xor rdx, rcx
    rdx = t187;

    // 0x180019d0b: mov rcx, rdx
    rcx = v7793;

    // 0x180019d0e: xor rcx, rbp
    rcx = v7800;

    // 0x180019d11: add rbp, rax
    rbp = v7739;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v7737;

    // 0x180019d23: cmova rbp, rdx
    rbp = t188;

    // 0x180019d31: imul rax, rdi
    rax = t189;

    // 0x180019d44: xor rcx, r9
    rcx = t190;

    // 0x180019d47: xor rcx, rax
    rcx = t191;

    // 0x180019d54: imul rax, rdi
    rax = t192;

    // 0x180019d5f: sub r8, rax
    r8 = t193;

    // 0x180019d62: mov rdx, rbp
    rdx = v7846;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t194;
    *(uint8_t*)0x7fff001fee4e = t195;
    *(uint8_t*)0x7fff001fee4d = t196;
    *(uint8_t*)0x7fff001fee4c = t197;
    *(uint8_t*)0x7fff001fee4b = t198;
    *(uint8_t*)0x7fff001fee4a = t199;
    *(uint8_t*)0x7fff001fee49 = t200;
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
    *(uint8_t*)0x7fff001fee7f = t201;
    *(uint8_t*)0x7fff001fee7e = t202;
    *(uint8_t*)0x7fff001fee7d = t203;
    *(uint8_t*)0x7fff001fee7c = t204;
    *(uint8_t*)0x7fff001fee7b = t205;
    *(uint8_t*)0x7fff001fee7a = t206;
    *(uint8_t*)0x7fff001fee79 = t207;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t208;
    *(uint8_t*)0x7fff001fee26 = t209;
    *(uint8_t*)0x7fff001fee25 = t210;
    *(uint8_t*)0x7fff001fee24 = t211;
    *(uint8_t*)0x7fff001fee23 = t212;
    *(uint8_t*)0x7fff001fee22 = t213;
    *(uint8_t*)0x7fff001fee21 = t214;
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
    *(uint8_t*)0x7fff001feebf = t215;
    *(uint8_t*)0x7fff001feebe = t216;
    *(uint8_t*)0x7fff001feebd = t217;
    *(uint8_t*)0x7fff001feebc = t218;
    *(uint8_t*)0x7fff001feebb = t219;
    *(uint8_t*)0x7fff001feeba = t220;
    *(uint8_t*)0x7fff001feeb9 = t221;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t222;
    *(uint8_t*)0x7fff001feec6 = t223;
    *(uint8_t*)0x7fff001feec5 = t224;
    *(uint8_t*)0x7fff001feec4 = t225;
    *(uint8_t*)0x7fff001feec3 = t226;
    *(uint8_t*)0x7fff001feec2 = t227;
    *(uint8_t*)0x7fff001feec1 = t228;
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
    *(uint8_t*)0x7fff001feee7 = t229;
    *(uint8_t*)0x7fff001feee6 = t230;
    *(uint8_t*)0x7fff001feee5 = t231;
    *(uint8_t*)0x7fff001feee4 = t232;
    *(uint8_t*)0x7fff001feee3 = t233;
    *(uint8_t*)0x7fff001feee2 = t234;
    *(uint8_t*)0x7fff001feee1 = t235;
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
    *(uint8_t*)0x7fff001feeff = t236;
    *(uint8_t*)0x7fff001feefe = t237;
    *(uint8_t*)0x7fff001feefd = t238;
    *(uint8_t*)0x7fff001feefc = t239;
    *(uint8_t*)0x7fff001feefb = t240;
    *(uint8_t*)0x7fff001feefa = t241;
    *(uint8_t*)0x7fff001feef9 = t242;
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
    *(uint8_t*)0x7fff001fef0f = t243;
    *(uint8_t*)0x7fff001fef0e = t244;
    *(uint8_t*)0x7fff001fef0d = t245;
    *(uint8_t*)0x7fff001fef0c = t246;
    *(uint8_t*)0x7fff001fef0b = t247;
    *(uint8_t*)0x7fff001fef0a = t248;
    *(uint8_t*)0x7fff001fef09 = t249;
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
    *(uint8_t*)0x7fff001fef37 = t250;
    *(uint8_t*)0x7fff001fef36 = t251;
    *(uint8_t*)0x7fff001fef35 = t252;
    *(uint8_t*)0x7fff001fef34 = t253;
    *(uint8_t*)0x7fff001fef33 = t254;
    *(uint8_t*)0x7fff001fef32 = t255;
    *(uint8_t*)0x7fff001fef31 = t256;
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
    *(uint8_t*)0x7fff001fef67 = t257;
    *(uint8_t*)0x7fff001fef66 = t258;
    *(uint8_t*)0x7fff001fef65 = t259;
    *(uint8_t*)0x7fff001fef64 = t260;
    *(uint8_t*)0x7fff001fef63 = t261;
    *(uint8_t*)0x7fff001fef62 = t262;
    *(uint8_t*)0x7fff001fef61 = t263;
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
    *(uint8_t*)0x7fff001fef7f = t264;
    *(uint8_t*)0x7fff001fef7e = t265;
    *(uint8_t*)0x7fff001fef7d = t266;
    *(uint8_t*)0x7fff001fef7c = t267;
    *(uint8_t*)0x7fff001fef7b = t268;
    *(uint8_t*)0x7fff001fef7a = t269;
    *(uint8_t*)0x7fff001fef79 = t270;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t271;
    *(uint8_t*)0x7fff001fefbe = t272;
    *(uint8_t*)0x7fff001fefbd = t273;
    *(uint8_t*)0x7fff001fefbc = t274;
    *(uint8_t*)0x7fff001fefbb = t275;
    *(uint8_t*)0x7fff001fefba = t276;
    *(uint8_t*)0x7fff001fefb9 = t277;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c0795: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18113c167: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18113c178: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c4bbe4: push rbp
    *(uint8_t*)0x7fff001fee37 = t271;
    *(uint8_t*)0x7fff001fee36 = t272;
    *(uint8_t*)0x7fff001fee35 = t273;
    *(uint8_t*)0x7fff001fee34 = t274;
    *(uint8_t*)0x7fff001fee33 = t275;
    *(uint8_t*)0x7fff001fee32 = t276;
    *(uint8_t*)0x7fff001fee31 = t277;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c4bc1d: cmp rdx, rcx
    *(bytes<0>*)<sym> = t278;

    // 0x180c4bc20: adc r8d, 0
    *(bytes<0>*)<sym> = t279;

    // 0x180c4bc35: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe42b9ccb905d99b5;

    // 0x180c4bc38: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180c4bc48: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe42b9ccb905d99b6;

    // 0x180c4bc51: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2887;

    // 0x180c4bd4d: cmp r15, rcx
    *(bytes<0>*)<sym> = t280;

    // 0x180c4bd58: and ecx, r10d
    *(bytes<0>*)<sym> = t281;

    // 0x180c4bd5b: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t282;
    *(uint8_t*)0x7fff001fedfe = t283;
    *(uint8_t*)0x7fff001fedfd = t284;
    *(uint8_t*)0x7fff001fedfc = t285;
    *(uint8_t*)0x7fff001fedfb = t286;
    *(uint8_t*)0x7fff001fedfa = t287;
    *(uint8_t*)0x7fff001fedf9 = t288;
    *(uint64_t*)0x7fff001fedf8 = v3192;

    // 0x180c4bd72: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t289;
    *(uint8_t*)0x7fff001fecfe = t290;
    *(uint8_t*)0x7fff001fecfd = t291;
    *(uint8_t*)0x7fff001fecfc = t292;
    *(uint8_t*)0x7fff001fecfb = t293;
    *(uint8_t*)0x7fff001fecfa = t294;
    *(uint8_t*)0x7fff001fecf9 = t295;
    *(uint64_t*)0x7fff001fecf8 = v3216;

    // 0x180c4bd7d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x77;
    *(uint8_t*)0x7fff001fedc6 = 0x2f;
    *(uint8_t*)0x7fff001fedc5 = 0xa1;
    *(uint8_t*)0x7fff001fedc4 = 0x43;
    *(uint8_t*)0x7fff001fedc3 = 0xe8;
    *(uint8_t*)0x7fff001fedc2 = 0xcb;
    *(uint8_t*)0x7fff001fedc1 = 0x44;
    *(uint64_t*)0x7fff001fedc0 = v3235;

    // 0x180c4bd86: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t296;
    *(uint8_t*)0x7fff001fed26 = t297;
    *(uint8_t*)0x7fff001fed25 = t298;
    *(uint8_t*)0x7fff001fed24 = t299;
    *(uint8_t*)0x7fff001fed23 = t300;
    *(uint8_t*)0x7fff001fed22 = t301;
    *(uint8_t*)0x7fff001fed21 = t302;
    *(uint64_t*)0x7fff001fed20 = v3248;

    // 0x180c4bd92: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t303;
    *(uint8_t*)0x7fff001fedf6 = t304;
    *(uint8_t*)0x7fff001fedf5 = t305;
    *(uint8_t*)0x7fff001fedf4 = t306;
    *(uint8_t*)0x7fff001fedf3 = t307;
    *(uint8_t*)0x7fff001fedf2 = t308;
    *(uint8_t*)0x7fff001fedf1 = t309;
    *(uint64_t*)0x7fff001fedf0 = v3261;

    // 0x180c4bd9b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t310;
    *(uint8_t*)0x7fff001fed56 = t311;
    *(uint8_t*)0x7fff001fed55 = t312;
    *(uint8_t*)0x7fff001fed54 = t313;
    *(uint8_t*)0x7fff001fed53 = t314;
    *(uint8_t*)0x7fff001fed52 = t315;
    *(uint8_t*)0x7fff001fed51 = t316;
    *(uint64_t*)0x7fff001fed50 = v3274;

    // 0x180c4bdaa: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t317;
    *(uint8_t*)0x7fff001fed3e = t318;
    *(uint8_t*)0x7fff001fed3d = t319;
    *(uint8_t*)0x7fff001fed3c = t320;
    *(uint8_t*)0x7fff001fed3b = t321;
    *(uint8_t*)0x7fff001fed3a = t322;
    *(uint8_t*)0x7fff001fed39 = t323;
    *(uint64_t*)0x7fff001fed38 = v3287;

    // 0x180c4bdb9: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t324;
    *(uint8_t*)0x7fff001fedd6 = t325;
    *(uint8_t*)0x7fff001fedd5 = t326;
    *(uint8_t*)0x7fff001fedd4 = t327;
    *(uint8_t*)0x7fff001fedd3 = t328;
    *(uint8_t*)0x7fff001fedd2 = t329;
    *(uint8_t*)0x7fff001fedd1 = t330;
    *(uint64_t*)0x7fff001fedd0 = v3300;

    // 0x180c4bdcd: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t331;
    *(uint8_t*)0x7fff001fed2e = t332;
    *(uint8_t*)0x7fff001fed2d = t333;
    *(uint8_t*)0x7fff001fed2c = t334;
    *(uint8_t*)0x7fff001fed2b = t335;
    *(uint8_t*)0x7fff001fed2a = t336;
    *(uint8_t*)0x7fff001fed29 = t337;
    *(uint64_t*)0x7fff001fed28 = v3315;

    // 0x180c4bddc: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t338;
    *(uint8_t*)0x7fff001fedce = t339;
    *(uint8_t*)0x7fff001fedcd = t340;
    *(uint8_t*)0x7fff001fedcc = t341;
    *(uint8_t*)0x7fff001fedcb = t342;
    *(uint8_t*)0x7fff001fedca = t343;
    *(uint8_t*)0x7fff001fedc9 = t344;
    *(uint64_t*)0x7fff001fedc8 = v3328;

    // 0x180c4bde8: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t345;
    *(uint8_t*)0x7fff001fed1e = t346;
    *(uint8_t*)0x7fff001fed1d = t347;
    *(uint8_t*)0x7fff001fed1c = t348;
    *(uint8_t*)0x7fff001fed1b = t349;
    *(uint8_t*)0x7fff001fed1a = t350;
    *(uint8_t*)0x7fff001fed19 = t351;
    *(uint64_t*)0x7fff001fed18 = v3341;

    // 0x180c4bdf7: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3354;

    // 0x180c4be06: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t352;
    *(uint8_t*)0x7fff001fed06 = t353;
    *(uint8_t*)0x7fff001fed05 = t354;
    *(uint8_t*)0x7fff001fed04 = t355;
    *(uint8_t*)0x7fff001fed03 = t356;
    *(uint8_t*)0x7fff001fed02 = t357;
    *(uint8_t*)0x7fff001fed01 = t358;
    *(uint64_t*)0x7fff001fed00 = v3367;

    // 0x180c4be12: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3380;

    // 0x180c4be26: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x60;
    *(uint8_t*)0x7fff001fed5e = 0xf5;
    *(uint8_t*)0x7fff001fed5d = 0x1a;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x62;
    *(uint8_t*)0x7fff001fed5a = 0xef;
    *(uint8_t*)0x7fff001fed59 = 0x89;
    *(uint64_t*)0x7fff001fed58 = v3395;

    // 0x180c4be40: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0xff;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xff;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0xff;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v3425;

    // 0x180c4be56: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x60;
    *(uint8_t*)0x7fff001fed4e = 0xf5;
    *(uint8_t*)0x7fff001fed4d = 0x9a;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x63;
    *(uint8_t*)0x7fff001fed4a = 0xf;
    *(uint8_t*)0x7fff001fed49 = 0x79;
    *(uint64_t*)0x7fff001fed48 = v3458;

    // 0x180c4be6d: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3475;

    // 0x180c4be74: mov byte ptr [rdi + r10], r8b
    *(uint8_t*)0x7fff001ff033 = 0x0;

    // 0x180c4be82: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xcb58e872fefddf21;

    // 0x180c4be85: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180c4be95: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xcb58e872fefddf22;

    // 0x180c4beb3: cmp r8, 0x48
    *(bytes<0>*)<sym> = t359;

    // 0x180c4beb7: mov r10d, edi
    *(bytes<0>*)<sym> = t360;

    // 0x180c4beba: adc r10d, 0
    *(bytes<0>*)<sym> = t361;

    // 0x180c4bef7: cmp r11, 0x50
    *(bytes<0>*)<sym> = t362;

    // 0x180c4befb: adc edi, 0
    *(bytes<0>*)<sym> = t363;

    // 0x180c4bf0c: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3686;

    // 0x180c4bf1f: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3713;

    // 0x180c4bf4b: cmp r11, r10
    *(bytes<0>*)<sym> = v3748;

    // 0x180c4bf7a: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v3471;

    // 0x180c4bfa5: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3529;

    // 0x180c4bff2: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x180c4c00d: mov qword ptr [rcx + r8], r10
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v3985;

    // 0x180c4c014: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3914;

    // 0x180c4c029: cmp r10, rcx
    *(bytes<0>*)<sym> = v4030;

    // 0x180c4c075: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t364;
    *(uint8_t*)0x7fff001fed66 = t365;
    *(uint8_t*)0x7fff001fed65 = t366;
    *(uint8_t*)0x7fff001fed64 = t367;
    *(uint8_t*)0x7fff001fed63 = t368;
    *(uint8_t*)0x7fff001fed62 = t369;
    *(uint8_t*)0x7fff001fed61 = t370;
    *(uint64_t*)0x7fff001fed60 = v4146;

    // 0x180c4c0c0: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x180c4c185: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4452;

    // 0x180c4c1db: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t371;
    *(uint8_t*)0x7fff001fed6e = t372;
    *(uint8_t*)0x7fff001fed6d = t373;
    *(uint8_t*)0x7fff001fed6c = t374;
    *(uint8_t*)0x7fff001fed6b = t375;
    *(uint8_t*)0x7fff001fed6a = t376;
    *(uint8_t*)0x7fff001fed69 = t377;
    *(uint64_t*)0x7fff001fed68 = v4557;

    // 0x180c4c285: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4754;

    // 0x180c4c2a3: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4792;

    // 0x180c4c2ad: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4810;

    // 0x180c4c2fe: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4908;

    // 0x180c4c319: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4932;

    // 0x180c4c349: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0xd4;
    *(uint8_t*)0x7fff001fed86 = 0x78;
    *(uint8_t*)0x7fff001fed85 = 0x2c;
    *(uint8_t*)0x7fff001fed84 = 0xca;
    *(uint8_t*)0x7fff001fed83 = 0x3;
    *(uint8_t*)0x7fff001fed82 = 0xfb;
    *(uint8_t*)0x7fff001fed81 = 0xf2;
    *(uint64_t*)0x7fff001fed80 = v5001;

    // 0x180c4c41c: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x1f;

    // 0x180c4c429: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5269;

    // 0x180c4c434: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x9f;
    *(uint8_t*)0x7fff001fedae = 0xee;
    *(uint8_t*)0x7fff001fedad = 0xfd;
    *(uint8_t*)0x7fff001fedac = 0xfb;
    *(uint8_t*)0x7fff001fedab = 0xff;
    *(uint8_t*)0x7fff001fedaa = 0x8a;
    *(uint8_t*)0x7fff001feda9 = 0xed;
    *(uint64_t*)0x7fff001feda8 = v5286;

    // 0x180c4c47d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x2;
    *(uint8_t*)0x7fff001fedb6 = 0x18;
    *(uint8_t*)0x7fff001fedb5 = 0x88;
    *(uint8_t*)0x7fff001fedb4 = 0xd;
    *(uint8_t*)0x7fff001fedb3 = 0xac;
    *(uint8_t*)0x7fff001fedb2 = 0xa5;
    *(uint8_t*)0x7fff001fedb1 = 0x3a;
    *(uint64_t*)0x7fff001fedb0 = v5373;

    // 0x180c4c4c1: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x75;
    *(uint8_t*)0x7fff001fedbe = 0xed;
    *(uint8_t*)0x7fff001fedbd = 0xa1;
    *(uint8_t*)0x7fff001fedbc = 0x4f;
    *(uint8_t*)0x7fff001fedbb = 0x1e;
    *(uint8_t*)0x7fff001fedba = 0x99;
    *(uint8_t*)0x7fff001fedb9 = 0xda;
    *(uint64_t*)0x7fff001fedb8 = v5457;

    // 0x180c4c50c: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5404;

    // 0x180c4c51b: cmp r8, rcx
    *(bytes<0>*)<sym> = v5553;

    // 0x180c4c521: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c4c619: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c4c6b2: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6066;

    // 0x180c4c6c4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t378;
    *(uint8_t*)0x7fff001fedf6 = t379;
    *(uint8_t*)0x7fff001fedf5 = t380;
    *(uint8_t*)0x7fff001fedf4 = t381;
    *(uint8_t*)0x7fff001fedf3 = t382;
    *(uint8_t*)0x7fff001fedf2 = t383;
    *(uint8_t*)0x7fff001fedf1 = t384;
    *(uint64_t*)0x7fff001fedf0 = v6154;

    // 0x180c4c7e5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t385;
    *(uint8_t*)0x7fff001fee1e = t386;
    *(uint8_t*)0x7fff001fee1d = t387;
    *(uint8_t*)0x7fff001fee1c = t388;
    *(uint8_t*)0x7fff001fee1b = t389;
    *(uint8_t*)0x7fff001fee1a = t390;
    *(uint8_t*)0x7fff001fee19 = t391;
    *(uint64_t*)0x7fff001fee18 = v6496;

    // 0x180c4c7f0: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t385;
    *(uint8_t*)0x7fff001fee46 = t386;
    *(uint8_t*)0x7fff001fee45 = t387;
    *(uint8_t*)0x7fff001fee44 = t388;
    *(uint8_t*)0x7fff001fee43 = t389;
    *(uint8_t*)0x7fff001fee42 = t390;
    *(uint8_t*)0x7fff001fee41 = t391;
    *(uint64_t*)0x7fff001fee40 = v6496;

    // 0x180c4c7f8: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t392;
    *(uint8_t*)0x7fff001fee7e = t393;
    *(uint8_t*)0x7fff001fee7d = t394;
    *(uint8_t*)0x7fff001fee7c = t395;
    *(uint8_t*)0x7fff001fee7b = t396;
    *(uint8_t*)0x7fff001fee7a = t397;
    *(uint8_t*)0x7fff001fee79 = t398;
    *(uint64_t*)0x7fff001fee78 = v6522;

    // 0x180c4c7fd: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6467;

    // 0x180c4c802: mov qword ptr [r12 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t399;
    *(uint8_t*)0x7fff001feec6 = t400;
    *(uint8_t*)0x7fff001feec5 = t401;
    *(uint8_t*)0x7fff001feec4 = t402;
    *(uint8_t*)0x7fff001feec3 = t403;
    *(uint8_t*)0x7fff001feec2 = t404;
    *(uint8_t*)0x7fff001feec1 = t405;
    *(uint64_t*)0x7fff001feec0 = v6457;

    // 0x180c4c82d: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t406;
    *(uint8_t*)0x7fff001feee6 = t407;
    *(uint8_t*)0x7fff001feee5 = t408;
    *(uint8_t*)0x7fff001feee4 = t409;
    *(uint8_t*)0x7fff001feee3 = t410;
    *(uint8_t*)0x7fff001feee2 = t411;
    *(uint8_t*)0x7fff001feee1 = t412;
    *(uint64_t*)0x7fff001feee0 = v6592;

    // 0x180c4c84d: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t413;
    *(uint8_t*)0x7fff001fef0e = t414;
    *(uint8_t*)0x7fff001fef0d = t415;
    *(uint8_t*)0x7fff001fef0c = t416;
    *(uint8_t*)0x7fff001fef0b = t417;
    *(uint8_t*)0x7fff001fef0a = t418;
    *(uint8_t*)0x7fff001fef09 = t419;
    *(uint64_t*)0x7fff001fef08 = v6627;

    // 0x180c4c8ad: mov qword ptr [r12 + 0x138], r9
    *(uint8_t*)0x7fff001fef7f = t420;
    *(uint8_t*)0x7fff001fef7e = t421;
    *(uint8_t*)0x7fff001fef7d = t422;
    *(uint8_t*)0x7fff001fef7c = t423;
    *(uint8_t*)0x7fff001fef7b = t424;
    *(uint8_t*)0x7fff001fef7a = t425;
    *(uint8_t*)0x7fff001fef79 = t426;
    *(uint64_t*)0x7fff001fef78 = v6725;

    // 0x180c4c947: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v6909;

    // 0x180c4c964: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t427;
    *(uint8_t*)0x7fff001fefbe = t428;
    *(uint8_t*)0x7fff001fefbd = t429;
    *(uint8_t*)0x7fff001fefbc = t430;
    *(uint8_t*)0x7fff001fefbb = t431;
    *(uint8_t*)0x7fff001fefba = t432;
    *(uint8_t*)0x7fff001fefb9 = t433;
    *(uint64_t*)0x7fff001fefb8 = v6944;

    // 0x180c4ca44: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t434;
    *(uint8_t*)0x7fff001fefde = t435;
    *(uint8_t*)0x7fff001fefdd = t436;
    *(uint8_t*)0x7fff001fefdc = t437;
    *(uint8_t*)0x7fff001fefdb = t438;
    *(uint8_t*)0x7fff001fefda = t439;
    *(uint8_t*)0x7fff001fefd9 = t440;
    *(uint64_t*)0x7fff001fefd8 = v7219;

    // 0x1803eeed0: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xee;
    *(uint64_t*)0x7fff001fee38 = 0x1803eeed5;

    // 0x1803eeedd: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xee;
    *(uint64_t*)0x7fff001feff8 = 0x1803eeee2;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t441;
    *(uint8_t*)0x7fff001feff6 = t442;
    *(uint8_t*)0x7fff001feff5 = t443;
    *(uint8_t*)0x7fff001feff4 = t444;
    *(uint8_t*)0x7fff001feff3 = t445;
    *(uint8_t*)0x7fff001feff2 = t446;
    *(uint8_t*)0x7fff001feff1 = t447;
    *(uint64_t*)0x7fff001feff0 = v7453;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t448;
    *(uint8_t*)0x7fff001fefee = t449;
    *(uint8_t*)0x7fff001fefed = t450;
    *(uint8_t*)0x7fff001fefec = t451;
    *(uint8_t*)0x7fff001fefeb = t452;
    *(uint8_t*)0x7fff001fefea = t453;
    *(uint8_t*)0x7fff001fefe9 = t454;
    *(uint64_t*)0x7fff001fefe8 = v7457;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t455;
    *(uint8_t*)0x7fff001fefe6 = t456;
    *(uint8_t*)0x7fff001fefe5 = t457;
    *(uint8_t*)0x7fff001fefe4 = t458;
    *(uint8_t*)0x7fff001fefe3 = t459;
    *(uint8_t*)0x7fff001fefe2 = t460;
    *(uint8_t*)0x7fff001fefe1 = t461;
    *(uint64_t*)0x7fff001fefe0 = v7477;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7467;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t462;
    *(uint8_t*)0x7fff001fefd6 = t463;
    *(uint8_t*)0x7fff001fefd5 = t464;
    *(uint8_t*)0x7fff001fefd4 = t465;
    *(uint8_t*)0x7fff001fefd3 = t466;
    *(uint8_t*)0x7fff001fefd2 = t467;
    *(uint8_t*)0x7fff001fefd1 = t468;
    *(uint64_t*)0x7fff001fefd0 = v7473;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t469;
    *(uint8_t*)0x7fff001fefce = t470;
    *(uint8_t*)0x7fff001fefcd = t471;
    *(uint8_t*)0x7fff001fefcc = t472;
    *(uint8_t*)0x7fff001fefcb = t473;
    *(uint8_t*)0x7fff001fefca = t474;
    *(uint8_t*)0x7fff001fefc9 = t475;
    *(uint64_t*)0x7fff001fefc8 = v7431;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t476;
    *(uint8_t*)0x7fff001fefc6 = t477;
    *(uint8_t*)0x7fff001fefc5 = t478;
    *(uint8_t*)0x7fff001fefc4 = t479;
    *(uint8_t*)0x7fff001fefc3 = t480;
    *(uint8_t*)0x7fff001fefc2 = t481;
    *(uint8_t*)0x7fff001fefc1 = t482;
    *(uint64_t*)0x7fff001fefc0 = v7487;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t483;
    *(uint8_t*)0x7fff001fefbe = t484;
    *(uint8_t*)0x7fff001fefbd = t485;
    *(uint8_t*)0x7fff001fefbc = t486;
    *(uint8_t*)0x7fff001fefbb = t487;
    *(uint8_t*)0x7fff001fefba = t488;
    *(uint8_t*)0x7fff001fefb9 = t489;
    *(uint64_t*)0x7fff001fefb8 = v7465;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v7619;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v7619;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t490;
    *(uint8_t*)0x7fff001fefb6 = t491;
    *(uint8_t*)0x7fff001fefb5 = t492;
    *(uint8_t*)0x7fff001fefb4 = t493;
    *(uint8_t*)0x7fff001fefb3 = t494;
    *(uint8_t*)0x7fff001fefb2 = t495;
    *(uint8_t*)0x7fff001fefb1 = t496;
    *(uint64_t*)0x7fff001fefb0 = v7613;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7718;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t497;
    *(uint8_t*)0x7fff001fef86 = t498;
    *(uint8_t*)0x7fff001fef85 = t499;
    *(uint8_t*)0x7fff001fef84 = t500;
    *(uint8_t*)0x7fff001fef83 = t501;
    *(uint8_t*)0x7fff001fef82 = t502;
    *(uint8_t*)0x7fff001fef81 = t503;
    *(uint64_t*)0x7fff001fef80 = v7615;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t504;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7737;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t505;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t506;
    *(uint8_t*)0x7fff001fefa6 = t507;
    *(uint8_t*)0x7fff001fefa5 = t508;
    *(uint8_t*)0x7fff001fefa4 = t509;
    *(uint8_t*)0x7fff001fefa3 = t510;
    *(uint8_t*)0x7fff001fefa2 = t511;
    *(uint8_t*)0x7fff001fefa1 = t512;
    *(uint64_t*)0x7fff001fefa0 = v7459;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;
```
