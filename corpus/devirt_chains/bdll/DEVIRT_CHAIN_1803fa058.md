# Devirtualized pseudocode — chain bdll_1803fa058

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fa058` |
| seed | `0x759a0fa2e1e9502b` |
| insns_emulated | `3577` |
| expected_insns | `848` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3d797530f41203b0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 845 |
| raw mem_writes | 6371 |
| stmts after lifting | 2054 |
| constant-only writes before fold | 1049 |
| constant-only writes after fold  | 1049 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 532 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x162b7ac1d9491ef4
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x3d797530f41203b2
```

## CSE common sub-expressions

```
    t1 = (v2798 + v2792)
    t2 = (v2870 - v2860)
    t3 = (v2882 + v2874)
    t4 = (v2892 + v2860)
    t5 = (v2792 - v2872)
    t6 = (v2952 + v2959)
    t7 = (v2975 + v2967)
    t8 = (v2987 ^ v2985)
    t9 = (v2989 * v2985)
   t10 = (v3000 >> 0x3c)
   t11 = (v3009 >> 0x20)
   t12 = (v3011 >> (zext<64>(extract<7:0>(v3002)) & 0x3f))
   t13 = (v3027 ^ v3025)
   t14 = (v3029 * v3025)
   t15 = (v3040 >> 0x3c)
   t16 = (v3051 >> 0x20)
   t17 = (v3053 >> (zext<64>(extract<7:0>(v3042)) & 0x3f))
   t18 = (v3018 ^ v2996)
   t19 = (v3067 * v2985)
   t20 = (v3060 ^ v3036)
   t21 = (v3078 * v3025)
   t22 = (v3085 ^ v3074)
   t23 = (v3096 ^ v3089)
   t24 = (v3107 ^ v3105)
   t25 = (v3109 * v3105)
   t26 = (v3120 >> 0x3c)
   t27 = (v3129 >> 0x20)
   t28 = (v3131 >> (zext<64>(extract<7:0>(v3122)) & 0x3f))
   t29 = (v3138 ^ v3116)
   t30 = (v3145 * v3105)
   t31 = (v3152 ^ v3074)
   t32 = (v3163 ^ v3156)
   t33 = (v3165 | v3098)
   t34 = concat(0x0, ((v3188 == 1) ? 0x1 : 0x0))
   t35 = (v3194 ^ v3192)
   t36 = (v3196 * v3192)
   t37 = (v3207 >> 0x3c)
   t38 = (v3216 >> 0x20)
   t39 = (v3218 >> (zext<64>(extract<7:0>(v3209)) & 0x3f))
   t40 = (v3225 ^ v3203)
   t41 = (v3232 * v3192)
   t42 = (v3239 ^ v3074)
   t43 = concat(0x0, ((v3258 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v3264)
   t45 = (v3272 * v3265)
   t46 = (v3274 + v2234)
   t47 = (v3461 + v2959)
   t48 = (v2948 ^ v3476)
   t49 = (v3478 * v3476)
   t50 = (v3489 >> 0x3c)
   t51 = (v3498 >> 0x20)
   t52 = (v3500 >> (zext<64>(extract<7:0>(v3491)) & 0x3f))
   t53 = (v3514 + v3468)
   t54 = (v3507 ^ v3485)
   t55 = (v3524 * v3476)
   t56 = (v3531 ^ v3074)
   t57 = (v3553 + v3535)
   t58 = (v3555 * v3278)
   t59 = (v3585 - v3563)
   t60 = (v3824 - v3607)
   t61 = (v4048 - v3607)
   t62 = (v4066 - v3834)
   t63 = (v4093 + v4085)
   t64 = (v3834 + v3607)
   t65 = (v4154 - v4146)
   t66 = (v4146 + v4862)
   t67 = (v4855 - v4864)
   t68 = (v4922 + v4872)
   t69 = (v5262 - v5264)
   t70 = (v5266 - v5274)
   t71 = (v5286 - v4862)
   t72 = (v5294 - v5090)
   t73 = (v5310 + v5302)
   t74 = (v5320 + v3321)
   t75 = (v5322 + v5274)
   t76 = (v5338 + v4862)
   t77 = (v5346 + v5090)
   t78 = (v5362 + v5354)
   t79 = concat(extract<63:8>(v5387), 0x24)
   t80 = (v5537 - v5539)
   t81 = (v5541 + v5530)
   t82 = (v5557 + v5549)
   t83 = zext<?>(v5716)
   t84 = zext<?>(v5724)
   t85 = zext<?>(v5733)
   t86 = zext<?>(v5738)
   t87 = (v5747 >> 0x16)
   t88 = zext<?>(v5765)
   t89 = (v5559 * v5775)
   t90 = (v5808 + v5793)
   t91 = (v5578 ^ v5714)
   t92 = (v5838 - v5810)
   t93 = (v5810 + v5853)
   t94 = -(v5857)
   t95 = (v5857 + v5873)
   t96 = zext<?>(v5918)
   t97 = zext<?>(v5926)
   t98 = (v5934 >> 0x17)
   t99 = zext<?>(v5963)
  t100 = concat(0x0, (((~(v5981) & ~(v5985)) == 1) ? 0x1 : 0x0))
  t101 = concat(0x0, (((~(v5998) & ~(v6002)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v6006)
  t103 = zext<?>(v6017)
  t104 = zext<?>(v6025)
  t105 = zext<?>(v6034)
  t106 = zext<?>(v6043)
  t107 = (v6035 << 0x17)
  t108 = (v5927 | v6051)
  t109 = (v6065 >> 0x2d)
  t110 = zext<?>(v6083)
  t111 = (v5714 >> 0x2e)
  t112 = concat(0x0, (((~(v6114) & ~(v6118)) == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v6122)
  t114 = concat(0x0, ((v6143 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v6147)
  t116 = zext<?>(v6155)
  t117 = concat(0x0, (((~(v6172) & ~(v6176)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v6208)
  t119 = zext<?>(v6217)
  t120 = concat(0x0, ((v6238 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v6242)
  t122 = zext<?>(v6250)
  t123 = zext<?>(v6258)
  t124 = zext<?>(v6267)
  t125 = zext<?>(v6276)
  t126 = zext<?>(v6285)
  t127 = (v6058 & v6294)
  t128 = (v6286 << 0x2e)
  t129 = (v6296 - v6310)
  t130 = (v6312 + v6303)
  t131 = (v5853 + v5793)
  t132 = (v6328 + v5873)
  t133 = (v6310 + v6346)
  t134 = (v6336 + v6346)
  t135 = -(v6358)
  t136 = (v6412 ^ v6420)
  t137 = (v6422 - v6429)
  t138 = (v6431 * v5775)
  t139 = (v6454 ^ v6420)
  t140 = (v6478 - v6462)
  t141 = (v6429 + v6439)
  t142 = (v6525 - v6517)
  t143 = (v6513 + v6462)
  t144 = (v6462 - v6517)
  t145 = (v6549 - v6537)
  t146 = (v6569 + v6565)
  t147 = (v6517 + v6573)
  t148 = (v6527 - v6573)
  t149 = (v6573 + v6439)
  t150 = (v6581 + v6605)
  t151 = (v6597 + v6605)
  t152 = -(v6617)
  t153 = (v6658 - v6656)
  t154 = (v6668 + v6656)
  t155 = -(v6737)
  t156 = (v6749 + v6737)
  t157 = (v6772 + v3535)
  t158 = (v6774 * v6782)
  t159 = (v6784 + v6788)
  t160 = (v6798 - v6790)
  t161 = (v6808 + v6790)
  t162 = (v6870 * v6782)
  t163 = (v6876 + v6872)
  t164 = (v6898 + v6890)
  t165 = (v6890 - v6908)
  t166 = (v6920 + v6912)
  t167 = (v6942 + v6934)
  t168 = (v6934 - v6952)
  t169 = (v6964 + v6956)
  t170 = (v6956 - v6974)
  t171 = (v6986 + v6978)
  t172 = (v7000 + v6908)
  t173 = (v7016 + v6952)
  t174 = (v7024 + v6974)
  t175 = (v7040 + v6180)
  t176 = (v7056 + v7048)
  t177 = (v7242 * v7240)
  t178 = (v7248 >> 0x20)
  t179 = (v7257 >> 0x3c)
  t180 = (v7250 >> (zext<64>(extract<7:0>(v7259)) & 0x3f))
  t181 = (v7266 ^ v7244)
  t182 = (v7275 * v7240)
  t183 = (v7282 ^ v7238)
  t184 = (v7293 * v7286)
  t185 = -(v7295)
  t186 = (v7311 * v7286)
  t187 = -(v7313)
  t188 = (v7329 * v7286)
  t189 = -(v7331)
  t190 = (v7347 * v7286)
  t191 = (v7353 ^ v7238)
  t192 = (v7355 ^ v7349)
  t193 = (v7369 * v7286)
  t194 = (v7375 - v7371)
  t195 = extract<63:56>(v2059)
  t196 = extract<55:48>(v2059)
  t197 = extract<47:40>(v2059)
  t198 = extract<39:32>(v2059)
  t199 = extract<31:24>(v2059)
  t200 = extract<23:16>(v2059)
  t201 = extract<15:8>(v2059)
  t202 = extract<63:56>(v2050)
  t203 = extract<55:48>(v2050)
  t204 = extract<47:40>(v2050)
  t205 = extract<39:32>(v2050)
  t206 = extract<31:24>(v2050)
  t207 = extract<23:16>(v2050)
  t208 = extract<15:8>(v2050)
  t209 = extract<63:56>(v2056)
  t210 = extract<55:48>(v2056)
  t211 = extract<47:40>(v2056)
  t212 = extract<39:32>(v2056)
  t213 = extract<31:24>(v2056)
  t214 = extract<23:16>(v2056)
  t215 = extract<15:8>(v2056)
  t216 = extract<63:56>(v2048)
  t217 = extract<55:48>(v2048)
  t218 = extract<47:40>(v2048)
  t219 = extract<39:32>(v2048)
  t220 = extract<31:24>(v2048)
  t221 = extract<23:16>(v2048)
  t222 = extract<15:8>(v2048)
  t223 = extract<63:56>(v2049)
  t224 = extract<55:48>(v2049)
  t225 = extract<47:40>(v2049)
  t226 = extract<39:32>(v2049)
  t227 = extract<31:24>(v2049)
  t228 = extract<23:16>(v2049)
  t229 = extract<15:8>(v2049)
  t230 = extract<63:56>(v2055)
  t231 = extract<55:48>(v2055)
  t232 = extract<47:40>(v2055)
  t233 = extract<39:32>(v2055)
  t234 = extract<31:24>(v2055)
  t235 = extract<23:16>(v2055)
  t236 = extract<15:8>(v2055)
  t237 = extract<63:56>(v2054)
  t238 = extract<55:48>(v2054)
  t239 = extract<47:40>(v2054)
  t240 = extract<39:32>(v2054)
  t241 = extract<31:24>(v2054)
  t242 = extract<23:16>(v2054)
  t243 = extract<15:8>(v2054)
  t244 = extract<63:56>(v2051)
  t245 = extract<55:48>(v2051)
  t246 = extract<47:40>(v2051)
  t247 = extract<39:32>(v2051)
  t248 = extract<31:24>(v2051)
  t249 = extract<23:16>(v2051)
  t250 = extract<15:8>(v2051)
  t251 = extract<63:56>(v2247)
  t252 = extract<55:48>(v2247)
  t253 = extract<47:40>(v2247)
  t254 = extract<39:32>(v2247)
  t255 = extract<31:24>(v2247)
  t256 = extract<23:16>(v2247)
  t257 = extract<15:8>(v2247)
  t258 = extract<63:56>(v2058)
  t259 = extract<55:48>(v2058)
  t260 = extract<47:40>(v2058)
  t261 = extract<39:32>(v2058)
  t262 = extract<31:24>(v2058)
  t263 = extract<23:16>(v2058)
  t264 = extract<15:8>(v2058)
  t265 = extract<63:56>(v2053)
  t266 = extract<55:48>(v2053)
  t267 = extract<47:40>(v2053)
  t268 = extract<39:32>(v2053)
  t269 = extract<31:24>(v2053)
  t270 = extract<23:16>(v2053)
  t271 = extract<15:8>(v2053)
  t272 = extract<63:56>(v2057)
  t273 = extract<55:48>(v2057)
  t274 = extract<47:40>(v2057)
  t275 = extract<39:32>(v2057)
  t276 = extract<31:24>(v2057)
  t277 = extract<23:16>(v2057)
  t278 = extract<15:8>(v2057)
  t279 = extract<63:56>(v2792)
  t280 = extract<55:48>(v2792)
  t281 = extract<47:40>(v2792)
  t282 = extract<39:32>(v2792)
  t283 = extract<31:24>(v2792)
  t284 = extract<23:16>(v2792)
  t285 = extract<15:8>(v2792)
  t286 = (v3243 - v3250)
  t287 = (extract<31:0>(v3262) & extract<31:0>(v3190))
  t288 = extract<63:56>(v3265)
  t289 = extract<55:48>(v3265)
  t290 = extract<47:40>(v3265)
  t291 = extract<39:32>(v3265)
  t292 = extract<31:24>(v3264)
  t293 = extract<23:16>(v3264)
  t294 = extract<15:8>(v3264)
  t295 = extract<63:56>(v3302)
  t296 = extract<55:48>(v3302)
  t297 = extract<47:40>(v3302)
  t298 = extract<39:32>(v3302)
  t299 = extract<31:24>(v3302)
  t300 = extract<23:16>(v3302)
  t301 = extract<15:8>(v3302)
  t302 = extract<63:56>(v3334)
  t303 = extract<55:48>(v3334)
  t304 = extract<47:40>(v3334)
  t305 = extract<39:32>(v3334)
  t306 = extract<31:24>(v3334)
  t307 = extract<23:16>(v3334)
  t308 = extract<15:8>(v3334)
  t309 = extract<63:56>(v3347)
  t310 = extract<55:48>(v3347)
  t311 = extract<47:40>(v3347)
  t312 = extract<39:32>(v3347)
  t313 = extract<31:24>(v3347)
  t314 = extract<23:16>(v3347)
  t315 = extract<15:8>(v3347)
  t316 = extract<63:56>(v3360)
  t317 = extract<55:48>(v3360)
  t318 = extract<47:40>(v3360)
  t319 = extract<39:32>(v3360)
  t320 = extract<31:24>(v3360)
  t321 = extract<23:16>(v3360)
  t322 = extract<15:8>(v3360)
  t323 = extract<63:56>(v3373)
  t324 = extract<55:48>(v3373)
  t325 = extract<47:40>(v3373)
  t326 = extract<39:32>(v3373)
  t327 = extract<31:24>(v3373)
  t328 = extract<23:16>(v3373)
  t329 = extract<15:8>(v3373)
  t330 = extract<63:56>(v3386)
  t331 = extract<55:48>(v3386)
  t332 = extract<47:40>(v3386)
  t333 = extract<39:32>(v3386)
  t334 = extract<31:24>(v3386)
  t335 = extract<23:16>(v3386)
  t336 = extract<15:8>(v3386)
  t337 = extract<63:56>(v3412)
  t338 = extract<55:48>(v3412)
  t339 = extract<47:40>(v3412)
  t340 = extract<39:32>(v3412)
  t341 = extract<31:24>(v3412)
  t342 = extract<23:16>(v3412)
  t343 = extract<15:8>(v3412)
  t344 = extract<63:56>(v3425)
  t345 = extract<55:48>(v3425)
  t346 = extract<47:40>(v3425)
  t347 = extract<39:32>(v3425)
  t348 = extract<31:24>(v3425)
  t349 = extract<23:16>(v3425)
  t350 = extract<15:8>(v3425)
  t351 = extract<63:56>(v3440)
  t352 = extract<55:48>(v3440)
  t353 = extract<47:40>(v3440)
  t354 = extract<39:32>(v3440)
  t355 = extract<31:24>(v3440)
  t356 = extract<23:16>(v3440)
  t357 = extract<15:8>(v3440)
  t358 = extract<63:56>(v3535)
  t359 = extract<55:48>(v3535)
  t360 = extract<47:40>(v3535)
  t361 = extract<39:32>(v3535)
  t362 = extract<31:24>(v3535)
  t363 = extract<23:16>(v3535)
  t364 = extract<15:8>(v3535)
  t365 = extract<63:56>(v3607)
  t366 = extract<55:48>(v3607)
  t367 = extract<47:40>(v3607)
  t368 = extract<39:32>(v3607)
  t369 = extract<31:24>(v3607)
  t370 = extract<23:16>(v3607)
  t371 = extract<15:8>(v3607)
  t372 = extract<63:56>(v3834)
  t373 = extract<55:48>(v3834)
  t374 = extract<47:40>(v3834)
  t375 = extract<39:32>(v3834)
  t376 = extract<31:24>(v3834)
  t377 = extract<23:16>(v3834)
  t378 = extract<15:8>(v3834)
  t379 = extract<63:56>(v4177)
  t380 = extract<55:48>(v4177)
  t381 = extract<47:40>(v4177)
  t382 = extract<39:32>(v4177)
  t383 = extract<31:24>(v4177)
  t384 = extract<23:16>(v4177)
  t385 = extract<15:8>(v4177)
  t386 = extract<63:56>(v5387)
  t387 = extract<55:48>(v5387)
  t388 = extract<47:40>(v5387)
  t389 = extract<39:32>(v5387)
  t390 = extract<31:24>(v5387)
  t391 = extract<23:16>(v5387)
  t392 = extract<15:8>(v5387)
  t393 = extract<63:56>(v5507)
  t394 = extract<55:48>(v5507)
  t395 = extract<47:40>(v5507)
  t396 = extract<39:32>(v5507)
  t397 = extract<31:24>(v5507)
  t398 = extract<23:16>(v5507)
  t399 = extract<15:8>(v5507)
  t400 = (0xaa2c1d26 & extract<31:0>(v5714))
  t401 = (v5716 + v5716)
  t402 = extract<31:0>((v5704 + v5714))
  t403 = (v5733 - v5724)
  t404 = (extract<31:0>(v5749) & 0x653d96a8)
  t405 = extract<63:56>(v5775)
  t406 = extract<55:48>(v5775)
  t407 = extract<47:40>(v5775)
  t408 = extract<39:32>(v5775)
  t409 = extract<63:56>(v5793)
  t410 = extract<55:48>(v5793)
  t411 = extract<47:40>(v5793)
  t412 = extract<39:32>(v5793)
  t413 = extract<31:24>(v5793)
  t414 = extract<23:16>(v5793)
  t415 = extract<15:8>(v5793)
  t416 = extract<63:56>(v5873)
  t417 = extract<55:48>(v5873)
  t418 = extract<47:40>(v5873)
  t419 = extract<39:32>(v5873)
  t420 = extract<31:24>(v5873)
  t421 = extract<23:16>(v5873)
  t422 = extract<15:8>(v5873)
  t423 = extract<63:56>(v5888)
  t424 = extract<55:48>(v5888)
  t425 = extract<47:40>(v5888)
  t426 = extract<39:32>(v5888)
  t427 = extract<31:24>(v5888)
  t428 = extract<23:16>(v5888)
  t429 = extract<15:8>(v5888)
  t430 = (v5733 & 0x7fffff)
  t431 = (v5738 & 0x7fffff)
  t432 = (0x329ecb54 + extract<31:0>(v5936))
  t433 = (0x2c1d26 - v5918)
  t434 = (v5926 - v5918)
  t435 = (v5963 + extract<31:0>(v5987))
  t436 = (v6006 & 0x7fffff)
  t437 = (v6006 - v5765)
  t438 = (v6025 - extract<31:0>(v6004))
  t439 = (0x7fffff & v6034)
  t440 = (extract<31:0>(v6067) & 0x480ca)
  t441 = (0x1ecb54 - v6017)
  t442 = (extract<31:0>(v5936) + extract<31:0>(v5987))
  t443 = (v6122 & 0x7fffff)
  t444 = (extract<31:0>(v6145) & extract<31:0>(v5987))
  t445 = (v6147 | extract<31:0>(v6120))
  t446 = (v6043 - v6017)
  t447 = extract<63:56>(v6180)
  t448 = extract<55:48>(v6180)
  t449 = extract<47:40>(v6180)
  t450 = extract<39:32>(v6180)
  t451 = extract<31:24>(v6180)
  t452 = extract<23:16>(v6180)
  t453 = extract<15:8>(v6180)
  t454 = extract<63:56>(v6193)
  t455 = extract<55:48>(v6193)
  t456 = extract<47:40>(v6193)
  t457 = extract<39:32>(v6193)
  t458 = extract<31:24>(v6193)
  t459 = extract<23:16>(v6193)
  t460 = extract<15:8>(v6193)
  t461 = (v5765 + extract<31:0>(v6004))
  t462 = -(v6208)
  t463 = (v6217 & 0x7fffff)
  t464 = (extract<31:0>(v6240) & extract<31:0>(v6004))
  t465 = (v6242 | extract<31:0>(v6206))
  t466 = (v6250 + v6083)
  t467 = (0x24065 + extract<31:0>(v6091))
  t468 = (v6267 + v6155)
  t469 = (v6276 - v6258)
  t470 = extract<63:56>(v6380)
  t471 = extract<55:48>(v6380)
  t472 = extract<47:40>(v6380)
  t473 = extract<39:32>(v6380)
  t474 = extract<31:24>(v6380)
  t475 = extract<23:16>(v6380)
  t476 = extract<15:8>(v6380)
  t477 = extract<63:56>(v6637)
  t478 = extract<55:48>(v6637)
  t479 = extract<47:40>(v6637)
  t480 = extract<39:32>(v6637)
  t481 = extract<31:24>(v6637)
  t482 = extract<23:16>(v6637)
  t483 = extract<15:8>(v6637)
  t484 = extract<63:56>(v6672)
  t485 = extract<55:48>(v6672)
  t486 = extract<47:40>(v6672)
  t487 = extract<39:32>(v6672)
  t488 = extract<31:24>(v6672)
  t489 = extract<23:16>(v6672)
  t490 = extract<15:8>(v6672)
  t491 = extract<63:56>(v6541)
  t492 = extract<55:48>(v6541)
  t493 = extract<47:40>(v6541)
  t494 = extract<39:32>(v6541)
  t495 = extract<31:24>(v6541)
  t496 = extract<23:16>(v6541)
  t497 = extract<15:8>(v6541)
  t498 = extract<63:56>(v6753)
  t499 = extract<55:48>(v6753)
  t500 = extract<47:40>(v6753)
  t501 = extract<39:32>(v6753)
  t502 = extract<31:24>(v6753)
  t503 = extract<23:16>(v6753)
  t504 = extract<15:8>(v6753)
  t505 = extract<63:56>(v6822)
  t506 = extract<55:48>(v6822)
  t507 = extract<47:40>(v6822)
  t508 = extract<39:32>(v6822)
  t509 = extract<31:24>(v6822)
  t510 = extract<23:16>(v6822)
  t511 = extract<15:8>(v6822)
  t512 = extract<63:56>(v7114)
  t513 = extract<55:48>(v7114)
  t514 = extract<47:40>(v7114)
  t515 = extract<39:32>(v7114)
  t516 = extract<31:24>(v7114)
  t517 = extract<23:16>(v7114)
  t518 = extract<15:8>(v7114)
  t519 = extract<63:56>(v7118)
  t520 = extract<55:48>(v7118)
  t521 = extract<47:40>(v7118)
  t522 = extract<39:32>(v7118)
  t523 = extract<31:24>(v7118)
  t524 = extract<23:16>(v7118)
  t525 = extract<15:8>(v7118)
  t526 = extract<63:56>(v7134)
  t527 = extract<55:48>(v7134)
  t528 = extract<47:40>(v7134)
  t529 = extract<39:32>(v7134)
  t530 = extract<31:24>(v7134)
  t531 = extract<23:16>(v7134)
  t532 = extract<15:8>(v7134)
  t533 = extract<63:56>(v7092)
  t534 = extract<55:48>(v7092)
  t535 = extract<47:40>(v7092)
  t536 = extract<39:32>(v7092)
  t537 = extract<31:24>(v7092)
  t538 = extract<23:16>(v7092)
  t539 = extract<15:8>(v7092)
  t540 = extract<63:56>(v7126)
  t541 = extract<55:48>(v7126)
  t542 = extract<47:40>(v7126)
  t543 = extract<39:32>(v7126)
  t544 = extract<31:24>(v7126)
  t545 = extract<23:16>(v7126)
  t546 = extract<15:8>(v7126)
  t547 = extract<7:0>(v7371)
  t548 = (0x2 * extract<7:0>(v7371))
  t549 = (0x3 * extract<7:0>(v7371))
  t550 = (0x4 * extract<7:0>(v7371))
  t551 = (0x5 * extract<7:0>(v7371))
  t552 = (0x6 * extract<7:0>(v7371))
  t553 = (0x7 * extract<7:0>(v7371))
  t554 = (0x8 * extract<7:0>(v7371))
  t555 = (0x9 * extract<7:0>(v7371))
  t556 = (0xa * extract<7:0>(v7371))
  t557 = (0xb * extract<7:0>(v7371))
  t558 = (0xc * extract<7:0>(v7371))
  t559 = (0xd * extract<7:0>(v7371))
  t560 = (0xe * extract<7:0>(v7371))
  t561 = (0xf * extract<7:0>(v7371))
  t562 = (0x10 * extract<7:0>(v7371))
  t563 = (0x11 * extract<7:0>(v7371))
  t564 = (0x12 * extract<7:0>(v7371))
  t565 = (0x13 * extract<7:0>(v7371))
  t566 = (0x14 * extract<7:0>(v7371))
  t567 = (0x15 * extract<7:0>(v7371))
  t568 = (0x16 * extract<7:0>(v7371))
  t569 = (0x17 * extract<7:0>(v7371))
  t570 = (0x18 * extract<7:0>(v7371))
  t571 = (0x19 * extract<7:0>(v7371))
  t572 = (0x1a * extract<7:0>(v7371))
  t573 = (0x1b * extract<7:0>(v7371))
  t574 = (0x1c * extract<7:0>(v7371))
  t575 = (0x1d * extract<7:0>(v7371))
  t576 = (0x1e * extract<7:0>(v7371))
  t577 = (0x1f * extract<7:0>(v7371))
  t578 = (0x20 * extract<7:0>(v7371))
  t579 = (0x21 * extract<7:0>(v7371))
  t580 = (0x22 * extract<7:0>(v7371))
  t581 = (0x23 * extract<7:0>(v7371))
  t582 = (0x24 * extract<7:0>(v7371))
  t583 = (0x25 * extract<7:0>(v7371))
  t584 = (0x26 * extract<7:0>(v7371))
  t585 = (0x27 * extract<7:0>(v7371))
  t586 = (0x28 * extract<7:0>(v7371))
  t587 = (0x29 * extract<7:0>(v7371))
  t588 = (0x2a * extract<7:0>(v7371))
  t589 = (0x2b * extract<7:0>(v7371))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18128f918: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805931cb: mov rbp, rsp
    rbp = v2770;

    // 0x1805931d5: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2247;

    // 0x1805931dd: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x18059321f: add rax, r11
    rax = t1;

    // 0x180593229: mov rcx, rsi
    rcx = v2868;

    // 0x18059322c: mov rdi, rsi
    rdi = v2868;

    // 0x18059322f: sub rcx, rax
    rcx = t2;

    // 0x18059323c: add r9, rcx
    r9 = t3;

    // 0x18059323f: imul r9, r14
    r9 = v2884;

    // 0x180593243: add r9, rax
    r9 = t4;

    // 0x18059326e: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180593280: sub r11, rdi
    r11 = t5;

    // 0x180593283: add rcx, r11
    rcx = t6;

    // 0x180593290: add r8, rcx
    r8 = t7;

    // 0x18059329d: mov rdi, rax
    rdi = v2948;

    // 0x1805932a0: xor rdi, rdx
    rdi = t8;

    // 0x1805932a3: imul rdi, rdx
    rdi = t9;

    // 0x1805932a7: mov rcx, rdi
    rcx = v2996;

    // 0x1805932aa: shr rcx, 0x3c
    rcx = t10;

    // 0x1805932ae: mov r10, rdi
    r10 = v2996;

    // 0x1805932b1: shr r10, 0x20
    r10 = t11;

    // 0x1805932b5: shr r10, cl
    r10 = t12;

    // 0x1805932c2: mov r15, rax
    r15 = v2948;

    // 0x1805932c5: xor r15, rbx
    r15 = t13;

    // 0x1805932c8: imul r15, rbx
    r15 = t14;

    // 0x1805932cc: mov rcx, r15
    rcx = v3036;

    // 0x1805932cf: shr rcx, 0x3c
    rcx = t15;

    // 0x1805932d3: mov r13, r12
    r13 = v2673;

    // 0x1805932d6: mov r12, r15
    r12 = v3036;

    // 0x1805932d9: shr r12, 0x20
    r12 = t16;

    // 0x1805932dd: shr r12, cl
    r12 = t17;

    // 0x1805932e0: xor r10, rdi
    r10 = t18;

    // 0x1805932e3: imul r10, rdx
    r10 = t19;

    // 0x1805932e7: xor r12, r15
    r12 = t20;

    // 0x1805932ea: imul r12, rbx
    r12 = t21;

    // 0x1805932ee: xor r12, r10
    r12 = t22;

    // 0x1805932fb: xor rdi, r12
    rdi = t23;

    // 0x180593308: mov rbx, rax
    rbx = v2948;

    // 0x18059330b: xor rbx, rdx
    rbx = t24;

    // 0x18059330e: imul rbx, rdx
    rbx = t25;

    // 0x180593312: mov rcx, rbx
    rcx = v3116;

    // 0x180593315: shr rcx, 0x3c
    rcx = t26;

    // 0x180593319: mov r15, rbx
    r15 = v3116;

    // 0x18059331c: shr r15, 0x20
    r15 = t27;

    // 0x180593320: shr r15, cl
    r15 = t28;

    // 0x180593323: xor r15, rbx
    r15 = t29;

    // 0x180593326: imul r15, rdx
    r15 = t30;

    // 0x18059332a: xor r15, r10
    r15 = t31;

    // 0x180593337: xor rcx, r15
    rcx = t32;

    // 0x18059333a: imul r8, rsi
    r8 = v2977;

    // 0x180593340: or rcx, rdi
    rcx = t33;

    // 0x180593343: sete dl
    rdx = t34;

    // 0x180593350: mov rbx, rax
    rbx = v2948;

    // 0x180593353: xor rbx, rdi
    rbx = t35;

    // 0x180593356: imul rbx, rdi
    rbx = t36;

    // 0x18059335a: mov rcx, rbx
    rcx = v3203;

    // 0x18059335d: shr rcx, 0x3c
    rcx = t37;

    // 0x180593361: mov r15, rbx
    r15 = v3203;

    // 0x180593364: shr r15, 0x20
    r15 = t38;

    // 0x180593368: shr r15, cl
    r15 = t39;

    // 0x18059336b: xor r15, rbx
    r15 = t40;

    // 0x18059336e: imul r15, rdi
    r15 = t41;

    // 0x180593372: xor r15, r10
    r15 = t42;

    // 0x180593387: sete dil
    rdi = t43;

    // 0x18059338b: and edi, edx
    rdi = t44;

    // 0x180593397: imul rcx, rdi
    rcx = t45;

    // 0x18059339b: mov r15, rdi
    r15 = v3265;

    // 0x1805933ac: add rcx, qword ptr [r13 + 0x50]
    rcx = t46;

    // 0x1805933b7: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x1805933c2: mov rcx, qword ptr [r13 + 0x38]
    rcx = v2050;

    // 0x1805933ca: mov rcx, qword ptr [r13 + 0x78]
    rcx = v2048;

    // 0x1805933d2: mov rcx, qword ptr [r13 + 0x80]
    rcx = v2049;

    // 0x1805933e0: mov rcx, qword ptr [r13 + 0xb8]
    rcx = v2054;

    // 0x1805933ee: mov rcx, qword ptr [r13 + 0xc8]
    rcx = v2051;

    // 0x18059340a: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2058;

    // 0x180593415: mov rcx, qword ptr [r13 + 0x138]
    rcx = v2053;

    // 0x180593423: mov r12, qword ptr [r13 + 0x170]
    r12 = v2411;

    // 0x18059342a: mov rcx, qword ptr [r13 + 0x178]
    rcx = v2057;

    // 0x180593451: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2794;

    // 0x180593458: add rdx, r11
    rdx = t47;

    // 0x180593465: xor rax, rdi
    rax = t48;

    // 0x180593468: imul rax, rdi
    rax = t49;

    // 0x18059346c: mov rcx, rax
    rcx = v3485;

    // 0x18059346f: shr rcx, 0x3c
    rcx = t50;

    // 0x180593473: mov r11, rax
    r11 = v3485;

    // 0x180593476: shr r11, 0x20
    r11 = t51;

    // 0x18059347a: shr r11, cl
    r11 = t52;

    // 0x180593487: add r9, rdx
    r9 = t53;

    // 0x18059348a: xor r11, rax
    r11 = t54;

    // 0x18059348d: imul r11, rdi
    r11 = t55;

    // 0x180593491: xor r11, r10
    r11 = t56;

    // 0x1805934a5: add rax, r11
    rax = t57;

    // 0x1805934a8: imul rax, r15
    rax = t58;

    // 0x1805934c0: sub rcx, rax
    rcx = t59;

    // 0x1805934c7: add rcx, rax
    rcx = v3563;

    // 0x1805934ca: mov r13, rcx
    r13 = v3599;

    // 0x1805934d7: mov r11, r12
    r11 = v3438;

    // 0x1805934da: mov rdx, r12
    rdx = v3438;

    // 0x1805934dd: xor rdx, r10
    rdx = v3609;

    // 0x1805934e4: mov rcx, rdx
    rcx = v3622;

    // 0x1805934eb: mov rax, rdx
    rax = v3622;

    // 0x1805934ff: mov r15, r12
    r15 = v3438;

    // 0x180593502: xor r15, rdi
    r15 = v3651;

    // 0x180593509: mov rcx, r15
    rcx = v3662;

    // 0x180593510: mov r12, r15
    r12 = v3662;

    // 0x180593542: mov r12, r11
    r12 = v3611;

    // 0x180593545: mov rdi, r11
    rdi = v3611;

    // 0x180593548: xor rdi, rdx
    rdi = v3729;

    // 0x18059354f: mov rcx, rdi
    rcx = v3742;

    // 0x180593556: mov r15, rdi
    r15 = v3742;

    // 0x180593577: mov r11, qword ptr [rbp - 0x10]
    r11 = v2935;

    // 0x18059357b: imul r9, r11
    r9 = v3516;

    // 0x180593595: sub rbx, r13
    rbx = t60;

    // 0x180593598: imul rbx, rcx
    rbx = v3826;

    // 0x1805935b0: mov r10, r12
    r10 = v3731;

    // 0x1805935b3: mov rsi, r12
    rsi = v3731;

    // 0x1805935bd: xor r10, rdi
    r10 = v3858;

    // 0x1805935c4: mov rcx, r10
    rcx = v3882;

    // 0x1805935cb: mov r15, r10
    r15 = v3882;

    // 0x180593614: mov r8, rdx
    r8 = v3979;

    // 0x180593625: xor rsi, rdx
    rsi = v3999;

    // 0x18059362c: mov rcx, rsi
    rcx = v4008;

    // 0x180593633: mov rdi, rsi
    rdi = v4008;

    // 0x18059363a: shr rdi, cl
    rdi = v4023;

    // 0x18059364b: sub rdi, r13
    rdi = t61;

    // 0x180593652: sub rdi, rbx
    rdi = t62;

    // 0x18059365f: add rax, rdi
    rax = t63;

    // 0x180593666: mov rdx, rax
    rdx = v4103;

    // 0x18059366d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2794;

    // 0x18059367d: lea r15, [rbx + r13]
    r15 = t64;

    // 0x180593681: add r15, rdx
    r15 = v4144;

    // 0x18059368e: sub rcx, r15
    rcx = t65;

    // 0x180593698: imul rcx, rax
    rcx = v4156;

    // 0x1805936a9: mov r11, qword ptr [rbp - 0x68]
    r11 = v3913;

    // 0x1805936b6: mov rsi, r12
    rsi = v3926;

    // 0x1805936c3: mov r13, r11
    r13 = v4194;

    // 0x1805936d0: mov r14, r12
    r14 = v3926;

    // 0x180593707: or r10, r13
    r10 = v4333;

    // 0x180593710: mov r13, r11
    r13 = v4194;

    // 0x180593760: or r10, rdx
    r10 = v4488;

    // 0x18059376d: mov rdx, r10
    rdx = v4504;

    // 0x180593770: xor rdx, rax
    rdx = v4511;

    // 0x180593777: mov rcx, rdx
    rcx = v4522;

    // 0x18059377e: mov r8, rdx
    r8 = v4522;

    // 0x180593799: mov rdx, r10
    rdx = v4504;

    // 0x18059379c: xor rdx, rax
    rdx = v4562;

    // 0x1805937a3: mov rcx, rdx
    rcx = v4573;

    // 0x1805937aa: mov rsi, rdx
    rsi = v4573;

    // 0x1805937c8: mov rdx, r10
    rdx = v4504;

    // 0x1805937cb: xor rdx, rax
    rdx = v4620;

    // 0x1805937d2: mov rcx, rdx
    rcx = v4631;

    // 0x1805937d9: mov rdi, rdx
    rdi = v4631;

    // 0x180593807: or rax, rcx
    rax = v4662;

    // 0x180593818: mov rdx, r10
    rdx = v4504;

    // 0x18059381b: xor rdx, rax
    rdx = v4705;

    // 0x180593822: mov rcx, rdx
    rcx = v4716;

    // 0x180593829: mov rdi, rdx
    rdi = v4716;

    // 0x18059383a: mov r13, qword ptr [rbp - 0x10]
    r13 = v2935;

    // 0x180593856: mov rdi, rcx
    rdi = v4789;

    // 0x180593863: mov rdx, r10
    rdx = v4504;

    // 0x180593866: xor rdx, rax
    rdx = v4793;

    // 0x18059386d: mov rcx, rdx
    rcx = v4804;

    // 0x180593874: mov r14, rdx
    r14 = v4804;

    // 0x180593884: mov rbx, rdi
    rbx = v4835;

    // 0x180593891: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4177;

    // 0x180593898: add r15, r12
    r15 = t66;

    // 0x18059389b: sub r14, r15
    r14 = t67;

    // 0x1805938a8: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3731;

    // 0x1805938af: mov rsi, r9
    rsi = v4882;

    // 0x1805938b2: xor rsi, rdx
    rsi = v4880;

    // 0x1805938b9: mov rcx, rsi
    rcx = v4893;

    // 0x1805938c0: mov r8, rsi
    r8 = v4893;

    // 0x1805938d4: add rax, r14
    rax = t68;

    // 0x1805938e8: mov rdi, r9
    rdi = v4882;

    // 0x1805938eb: mov r14, r9
    r14 = v4882;

    // 0x1805938ee: xor rdi, rdx
    rdi = v4943;

    // 0x1805938f5: mov rcx, rdi
    rcx = v4956;

    // 0x1805938fc: mov rsi, rdi
    rsi = v4956;

    // 0x180593927: mov r8, r9
    r8 = v4882;

    // 0x18059392a: xor r8, rdi
    r8 = v5012;

    // 0x180593931: mov rcx, r8
    rcx = v5023;

    // 0x180593938: mov r9, r8
    r9 = v5023;

    // 0x180593960: imul rax, rbx
    rax = v4924;

    // 0x180593974: mov r8, r14
    r8 = v4947;

    // 0x180593977: xor r8, rdi
    r8 = v5103;

    // 0x18059397e: mov rcx, r8
    rcx = v5114;

    // 0x180593985: mov r9, r8
    r9 = v5114;

    // 0x1805939b7: mov r8, rdi
    r8 = v5184;

    // 0x1805939c4: mov rdi, r14
    rdi = v4947;

    // 0x1805939c7: xor rdi, rdx
    rdi = v5193;

    // 0x1805939ce: mov rcx, rdi
    rcx = v5204;

    // 0x1805939d5: mov r9, rdi
    r9 = v5204;

    // 0x1805939ed: mov rcx, r9
    rcx = v5244;

    // 0x1805939f0: mov r9, qword ptr [rbp - 0x20]
    r9 = v3607;

    // 0x1805939f4: sub rcx, r9
    rcx = t69;

    // 0x1805939f7: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3834;

    // 0x1805939fb: sub rcx, rsi
    rcx = t70;

    // 0x1805939fe: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4103;

    // 0x180593a02: sub rcx, rdi
    rcx = v5276;

    // 0x180593a05: sub rcx, r12
    rcx = t71;

    // 0x180593a08: sub rcx, rax
    rcx = t72;

    // 0x180593a15: add rdx, rcx
    rdx = t73;

    // 0x180593a18: mov rcx, r9
    rcx = v5264;

    // 0x180593a1b: add rcx, qword ptr [rbp - 0xa0]
    rcx = t74;

    // 0x180593a22: add rcx, rsi
    rcx = t75;

    // 0x180593a25: add rcx, rdi
    rcx = v5330;

    // 0x180593a28: add rcx, r12
    rcx = t76;

    // 0x180593a2b: add rcx, rax
    rcx = t77;

    // 0x180593a38: add rax, rcx
    rax = t78;

    // 0x180593a46: add rax, rdx
    rax = v5364;

    // 0x180593a4d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3334;

    // 0x180593a51: sub rsi, r14
    rsi = v5406;

    // 0x180593a54: mov r9, r8
    r9 = v5191;

    // 0x180593a57: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4164;

    // 0x180593a5b: or r9, rdi
    r9 = v5418;

    // 0x180593a5e: mov al, byte ptr [rbp - 1]
    rax = t79;

    // 0x180593a64: or al, dl
    rax = t79;

    // 0x180593a66: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3955;

    // 0x180593a7f: or rcx, r9
    rcx = v5463;

    // 0x180593a86: mov rax, rsi
    rax = v5408;

    // 0x180593a89: imul rax, rcx
    rax = v5501;

    // 0x180593a8d: add rax, r14
    rax = v5503;

    // 0x180593a9e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2794;

    // 0x180593aa5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2792;

    // 0x180593aa9: mov r8, qword ptr [rbp - 0x60]
    r8 = v3347;

    // 0x180593aad: sub rcx, r8
    rcx = t80;

    // 0x180593ab0: add rcx, rax
    rcx = t81;

    // 0x180593abd: add rbx, rcx
    rbx = t82;

    // 0x180593ae4: mov rdx, r10
    rdx = v4504;

    // 0x180593ae7: xor rdx, rax
    rdx = v5586;

    // 0x180593aee: mov rcx, rdx
    rcx = v5597;

    // 0x180593af5: mov rsi, rdx
    rsi = v5597;

    // 0x180593b10: xor r10, rax
    r10 = v5637;

    // 0x180593b17: mov rcx, r10
    rcx = v5646;

    // 0x180593b1e: mov rdx, r10
    rdx = v5646;

    // 0x180593b4e: mov r15, qword ptr [rbp - 0x78]
    r15 = v3412;

    // 0x180593b52: and edx, r15d
    rdx = t83;

    // 0x180593b55: add edx, edx
    rdx = t84;

    // 0x180593b57: lea r10d, [rcx + r15]
    r10 = t85;

    // 0x180593b5b: mov eax, r10d
    rax = t85;

    // 0x180593b5e: sub r10d, edx
    r10 = t86;

    // 0x180593b61: mov rdx, r15
    rdx = v5714;

    // 0x180593b64: shr rdx, 0x16
    rdx = t87;

    // 0x180593b68: mov rsi, rcx
    rsi = v5704;

    // 0x180593b6f: and edx, esi
    rdx = t88;

    // 0x180593b71: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3567;

    // 0x180593b78: or rsi, qword ptr [rbp - 0x90]
    rsi = v3265;

    // 0x180593b83: imul rbx, rsi
    rbx = t89;

    // 0x180593b8b: mov rsi, r8
    rsi = v5539;

    // 0x180593b8e: add rsi, rbx
    rsi = t90;

    // 0x180593b91: mov r8, qword ptr [rbp - 0x80]
    r8 = v3979;

    // 0x180593b95: or r8, qword ptr [rbp - 0x88]
    r8 = v3806;

    // 0x180593ba0: xor r9, r15
    r9 = t91;

    // 0x180593ba3: sub r9, rsi
    r9 = t92;

    // 0x180593ba6: imul r9, r8
    r9 = v5845;

    // 0x180593baa: add rsi, r9
    rsi = t93;

    // 0x180593bad: sub r11, rsi
    r11 = t94;

    // 0x180593bb0: imul r11, rdi
    r11 = v5865;

    // 0x180593bb8: add rsi, r11
    rsi = t95;

    // 0x180593bca: and eax, r8d
    rax = t96;

    // 0x180593bcd: and r10d, r8d
    r10 = t97;

    // 0x180593bd0: mov rsi, r15
    rsi = v5714;

    // 0x180593bd3: shr rsi, 0x17
    rsi = t98;

    // 0x180593bd7: mov rdi, rcx
    rdi = v5704;

    // 0x180593bea: add edi, esi
    rdi = t99;

    // 0x180593bf1: seta r13b
    r13 = t100;

    // 0x180593bfb: seta r8b
    r8 = t101;

    // 0x180593bff: add edi, r13d
    rdi = t102;

    // 0x180593c02: mov ebx, edi
    rbx = t102;

    // 0x180593c04: and ebx, r12d
    rbx = t103;

    // 0x180593c07: sub edi, edx
    rdi = t104;

    // 0x180593c09: sub edi, r8d
    rdi = t105;

    // 0x180593c0c: and r12d, edi
    r12 = t106;

    // 0x180593c0f: shl rdi, 0x17
    rdi = t107;

    // 0x180593c13: or r10, rdi
    r10 = t108;

    // 0x180593c16: mov rdi, r15
    rdi = v5714;

    // 0x180593c19: shr rdi, 0x2d
    rdi = t109;

    // 0x180593c1d: mov rax, rcx
    rax = v5704;

    // 0x180593c24: and edi, ecx
    rdi = t110;

    // 0x180593c26: shr r15, 0x2e
    r15 = t111;

    // 0x180593c33: seta cl
    rcx = t112;

    // 0x180593c36: add esi, r13d
    rsi = t113;

    // 0x180593c42: sete r11b
    r11 = t114;

    // 0x180593c46: and r11d, r13d
    r11 = t115;

    // 0x180593c49: or r11d, ecx
    r11 = t116;

    // 0x180593c51: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3049;

    // 0x180593c58: mov r14, qword ptr [rbp - 0x30]
    r14 = v5387;

    // 0x180593c60: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5507;

    // 0x180593c69: seta cl
    rcx = t117;

    // 0x180593c6c: add edx, r8d
    rdx = t118;

    // 0x180593c6f: neg edx
    rdx = t119;

    // 0x180593c79: sete sil
    rsi = t120;

    // 0x180593c7d: and esi, r8d
    rsi = t121;

    // 0x180593c80: or esi, ecx
    rsi = t122;

    // 0x180593c82: add esi, edi
    rsi = t123;

    // 0x180593c84: add eax, r15d
    rax = t124;

    // 0x180593c87: add eax, r11d
    rax = t125;

    // 0x180593c8a: sub eax, esi
    rax = t126;

    // 0x180593c96: and r10, rcx
    r10 = t127;

    // 0x180593c99: shl rax, 0x2e
    rax = t128;

    // 0x180593c9d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5888;

    // 0x180593ca1: sub r10, rcx
    r10 = t129;

    // 0x180593ca4: add r10, rax
    r10 = t130;

    // 0x180593ca7: add r9, qword ptr [rbp - 0x28]
    r9 = t131;

    // 0x180593cab: add r9, qword ptr [rbp - 0x20]
    r9 = t132;

    // 0x180593caf: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4842;

    // 0x180593cb6: imul r10, r8
    r10 = v6320;

    // 0x180593cba: add rcx, r10
    rcx = t133;

    // 0x180593cbd: add r9, r10
    r9 = t134;

    // 0x180593cc0: neg r9
    r9 = t135;

    // 0x180593cc3: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5191;

    // 0x180593cce: add r9, rcx
    r9 = v6350;

    // 0x180593ce0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2794;

    // 0x180593cf4: mov r9, qword ptr [rbp - 0x78]
    r9 = v3412;

    // 0x180593cf8: xor rax, r9
    rax = t136;

    // 0x180593cfb: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3360;

    // 0x180593d02: sub rax, rsi
    rax = t137;

    // 0x180593d05: imul rax, qword ptr [rbp - 0x38]
    rax = t138;

    // 0x180593d24: xor rcx, r9
    rcx = t139;

    // 0x180593d2d: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3425;

    // 0x180593d34: sub rdi, rcx
    rdi = t140;

    // 0x180593d3d: or rdx, r10
    rdx = v6374;

    // 0x180593d40: mov r9, r8
    r9 = v6344;

    // 0x180593d43: or rdx, r8
    rdx = v6344;

    // 0x180593d46: imul rdx, rdi
    rdx = v6480;

    // 0x180593d4a: add rsi, rax
    rsi = t141;

    // 0x180593d4d: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3373;

    // 0x180593d54: sub rdi, rsi
    rdi = t142;

    // 0x180593d57: mov r8, qword ptr [rbp - 0x48]
    r8 = v5820;

    // 0x180593d5b: imul r8, rdi
    r8 = v6527;

    // 0x180593d5f: add rdx, rcx
    rdx = t143;

    // 0x180593d62: sub rcx, rsi
    rcx = t144;

    // 0x180593d65: sub rcx, r8
    rcx = t145;

    // 0x180593d68: mov r11, r8
    r11 = v6537;

    // 0x180593d6b: mov r8, qword ptr [rbp - 0x70]
    r8 = v4164;

    // 0x180593d6f: imul rcx, r8
    rcx = v6557;

    // 0x180593d73: add rcx, r11
    rcx = t146;

    // 0x180593d76: add rsi, rcx
    rsi = t147;

    // 0x180593d79: sub rdi, rcx
    rdi = t148;

    // 0x180593d7c: add rcx, rax
    rcx = t149;

    // 0x180593d7f: imul rdi, r9
    rdi = v6589;

    // 0x180593d83: add rsi, rdi
    rsi = t150;

    // 0x180593d86: add rcx, rdi
    rcx = t151;

    // 0x180593d89: neg rcx
    rcx = t152;

    // 0x180593d90: add rcx, rsi
    rcx = v6609;

    // 0x180593d9b: mov rax, qword ptr [rbp - 0xf8]
    rax = v3399;

    // 0x180593da2: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3386;

    // 0x180593da9: sub rcx, rax
    rcx = t153;

    // 0x180593dac: imul rcx, qword ptr [rbp - 0x40]
    rcx = v6660;

    // 0x180593db1: add rcx, rax
    rcx = t154;

    // 0x180593dbc: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3913;

    // 0x180593dc3: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5463;

    // 0x180593dc7: imul rcx, rsi
    rcx = v6693;

    // 0x180593dde: mov rax, qword ptr [rbp - 0x108]
    rax = v3440;

    // 0x180593de5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3926;

    // 0x180593dec: sub rcx, rax
    rcx = t155;

    // 0x180593def: imul rcx, rsi
    rcx = v6741;

    // 0x180593df3: add rcx, rax
    rcx = t156;

    // 0x180593e08: add rax, qword ptr [rbp - 0xe8]
    rax = t157;

    // 0x180593e0f: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3265;

    // 0x180593e16: imul rax, rsi
    rax = t158;

    // 0x180593e1a: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3321;

    // 0x180593e21: add rax, rdi
    rax = t159;

    // 0x180593e2e: sub rcx, rax
    rcx = t160;

    // 0x180593e3b: add rdx, rax
    rdx = t161;

    // 0x180593e42: add rdx, rcx
    rdx = v6810;

    // 0x180593e70: imul rcx, rsi
    rcx = t162;

    // 0x180593e7e: add rax, rcx
    rax = t163;

    // 0x180593e89: sub rcx, rax
    rcx = v6872;

    // 0x180593e96: add rdx, rcx
    rdx = t164;

    // 0x180593e99: imul rdx, qword ptr [rbp - 0x88]
    rdx = v6900;

    // 0x180593ea1: sub rcx, rdx
    rcx = t165;

    // 0x180593eae: add rsi, rcx
    rsi = t166;

    // 0x180593eb6: sub rcx, rsi
    rcx = v6912;

    // 0x180593ec3: add rdi, rcx
    rdi = t167;

    // 0x180593ec6: imul rdi, r8
    rdi = v6944;

    // 0x180593eca: sub rcx, rdi
    rcx = t168;

    // 0x180593ed7: add r8, rcx
    r8 = t169;

    // 0x180593eda: imul r8, r9
    r8 = v6966;

    // 0x180593ede: sub rcx, r8
    rcx = t170;

    // 0x180593eeb: add r9, rcx
    r9 = t171;

    // 0x180593ef2: add rax, qword ptr [rbp - 0x110]
    rax = v3302;

    // 0x180593ef9: add rax, rdx
    rax = t172;

    // 0x180593efc: add rax, rsi
    rax = v7008;

    // 0x180593eff: add rax, rdi
    rax = t173;

    // 0x180593f02: add rax, r8
    rax = t174;

    // 0x180593f05: add rax, r9
    rax = v7032;

    // 0x180593f08: add rax, r14
    rax = t175;

    // 0x180593f15: add rcx, rax
    rcx = t176;

    // 0x180593f1f: pop rbp
    rbp = v2057;

    // 0x1803c7584: mov rsp, r12
    rsp = v6178;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6193;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6380;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6637;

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
    r9 = v6672;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6707;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6541;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6753;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v7106;

    // 0x180198970: mov r8, rcx
    r8 = v7106;

    // 0x180198973: imul r8, rax
    r8 = t177;

    // 0x180198977: mov r14, r8
    r14 = v7244;

    // 0x18019897a: shr r14, 0x20
    r14 = t178;

    // 0x18019897e: mov rcx, r8
    rcx = v7244;

    // 0x180198981: shr rcx, 0x3c
    rcx = t179;

    // 0x180198985: shr r14, cl
    r14 = t180;

    // 0x180198988: mov rsi, rdx
    rsi = v7108;

    // 0x18019898b: xor r14, r8
    r14 = t181;

    // 0x18019898e: imul r14, rax
    r14 = t182;

    // 0x180198992: xor r14, rdi
    r14 = t183;

    // 0x18019899f: imul rax, r14
    rax = t184;

    // 0x1801989aa: neg rax
    rax = t185;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t186;

    // 0x1801989c6: neg rax
    rax = t187;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t188;

    // 0x1801989e2: neg rax
    rax = t189;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t190;

    // 0x180198a01: xor r8, rdi
    r8 = t191;

    // 0x180198a04: xor r8, rax
    r8 = t192;

    // 0x180198a11: imul rax, r14
    rax = t193;

    // 0x180198a1c: sub r9, rax
    r9 = t194;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t195;
    *(uint8_t*)0x7fff001fee4e = t196;
    *(uint8_t*)0x7fff001fee4d = t197;
    *(uint8_t*)0x7fff001fee4c = t198;
    *(uint8_t*)0x7fff001fee4b = t199;
    *(uint8_t*)0x7fff001fee4a = t200;
    *(uint8_t*)0x7fff001fee49 = t201;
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
    *(uint8_t*)0x7fff001fee7f = t202;
    *(uint8_t*)0x7fff001fee7e = t203;
    *(uint8_t*)0x7fff001fee7d = t204;
    *(uint8_t*)0x7fff001fee7c = t205;
    *(uint8_t*)0x7fff001fee7b = t206;
    *(uint8_t*)0x7fff001fee7a = t207;
    *(uint8_t*)0x7fff001fee79 = t208;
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
    *(uint8_t*)0x7fff001fee27 = t209;
    *(uint8_t*)0x7fff001fee26 = t210;
    *(uint8_t*)0x7fff001fee25 = t211;
    *(uint8_t*)0x7fff001fee24 = t212;
    *(uint8_t*)0x7fff001fee23 = t213;
    *(uint8_t*)0x7fff001fee22 = t214;
    *(uint8_t*)0x7fff001fee21 = t215;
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
    *(uint8_t*)0x7fff001feebf = t216;
    *(uint8_t*)0x7fff001feebe = t217;
    *(uint8_t*)0x7fff001feebd = t218;
    *(uint8_t*)0x7fff001feebc = t219;
    *(uint8_t*)0x7fff001feebb = t220;
    *(uint8_t*)0x7fff001feeba = t221;
    *(uint8_t*)0x7fff001feeb9 = t222;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t223;
    *(uint8_t*)0x7fff001feec6 = t224;
    *(uint8_t*)0x7fff001feec5 = t225;
    *(uint8_t*)0x7fff001feec4 = t226;
    *(uint8_t*)0x7fff001feec3 = t227;
    *(uint8_t*)0x7fff001feec2 = t228;
    *(uint8_t*)0x7fff001feec1 = t229;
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
    *(uint8_t*)0x7fff001feee7 = t230;
    *(uint8_t*)0x7fff001feee6 = t231;
    *(uint8_t*)0x7fff001feee5 = t232;
    *(uint8_t*)0x7fff001feee4 = t233;
    *(uint8_t*)0x7fff001feee3 = t234;
    *(uint8_t*)0x7fff001feee2 = t235;
    *(uint8_t*)0x7fff001feee1 = t236;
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
    *(uint8_t*)0x7fff001feeff = t237;
    *(uint8_t*)0x7fff001feefe = t238;
    *(uint8_t*)0x7fff001feefd = t239;
    *(uint8_t*)0x7fff001feefc = t240;
    *(uint8_t*)0x7fff001feefb = t241;
    *(uint8_t*)0x7fff001feefa = t242;
    *(uint8_t*)0x7fff001feef9 = t243;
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
    *(uint8_t*)0x7fff001fef0f = t244;
    *(uint8_t*)0x7fff001fef0e = t245;
    *(uint8_t*)0x7fff001fef0d = t246;
    *(uint8_t*)0x7fff001fef0c = t247;
    *(uint8_t*)0x7fff001fef0b = t248;
    *(uint8_t*)0x7fff001fef0a = t249;
    *(uint8_t*)0x7fff001fef09 = t250;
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
    *(uint8_t*)0x7fff001fef37 = t251;
    *(uint8_t*)0x7fff001fef36 = t252;
    *(uint8_t*)0x7fff001fef35 = t253;
    *(uint8_t*)0x7fff001fef34 = t254;
    *(uint8_t*)0x7fff001fef33 = t255;
    *(uint8_t*)0x7fff001fef32 = t256;
    *(uint8_t*)0x7fff001fef31 = t257;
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
    *(uint8_t*)0x7fff001fef67 = t258;
    *(uint8_t*)0x7fff001fef66 = t259;
    *(uint8_t*)0x7fff001fef65 = t260;
    *(uint8_t*)0x7fff001fef64 = t261;
    *(uint8_t*)0x7fff001fef63 = t262;
    *(uint8_t*)0x7fff001fef62 = t263;
    *(uint8_t*)0x7fff001fef61 = t264;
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
    *(uint8_t*)0x7fff001fef7f = t265;
    *(uint8_t*)0x7fff001fef7e = t266;
    *(uint8_t*)0x7fff001fef7d = t267;
    *(uint8_t*)0x7fff001fef7c = t268;
    *(uint8_t*)0x7fff001fef7b = t269;
    *(uint8_t*)0x7fff001fef7a = t270;
    *(uint8_t*)0x7fff001fef79 = t271;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t272;
    *(uint8_t*)0x7fff001fefbe = t273;
    *(uint8_t*)0x7fff001fefbd = t274;
    *(uint8_t*)0x7fff001fefbc = t275;
    *(uint8_t*)0x7fff001fefbb = t276;
    *(uint8_t*)0x7fff001fefba = t277;
    *(uint8_t*)0x7fff001fefb9 = t278;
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

    // 0x1803fa06f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18128f929: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18128f93a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805931ca: push rbp
    *(uint8_t*)0x7fff001fee37 = t272;
    *(uint8_t*)0x7fff001fee36 = t273;
    *(uint8_t*)0x7fff001fee35 = t274;
    *(uint8_t*)0x7fff001fee34 = t275;
    *(uint8_t*)0x7fff001fee33 = t276;
    *(uint8_t*)0x7fff001fee32 = t277;
    *(uint8_t*)0x7fff001fee31 = t278;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805931fc: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xcb0852bc630c858b;

    // 0x180593210: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xcb0852bc630c858c;

    // 0x180593213: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0xe2;
    *(uint8_t*)0x7fff001fee1e = 0xfa;
    *(uint8_t*)0x7fff001fee1d = 0x3d;
    *(uint8_t*)0x7fff001fee1c = 0x53;
    *(uint8_t*)0x7fff001fee1b = 0x1e;
    *(uint8_t*)0x7fff001fee1a = 0x78;
    *(uint8_t*)0x7fff001fee19 = 0xac;
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x18059321b: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t279;
    *(uint8_t*)0x7fff001fedee = t280;
    *(uint8_t*)0x7fff001feded = t281;
    *(uint8_t*)0x7fff001fedec = t282;
    *(uint8_t*)0x7fff001fedeb = t283;
    *(uint8_t*)0x7fff001fedea = t284;
    *(uint8_t*)0x7fff001fede9 = t285;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x180593250: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x68516acf6e77d53d;

    // 0x180593253: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180593263: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x68516acf6e77d53e;

    // 0x18059326a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2935;

    // 0x18059337f: cmp r15, rcx
    *(bytes<0>*)<sym> = t286;

    // 0x18059338b: and edi, edx
    *(bytes<0>*)<sym> = t287;

    // 0x18059339e: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t288;
    *(uint8_t*)0x7fff001feda6 = t289;
    *(uint8_t*)0x7fff001feda5 = t290;
    *(uint8_t*)0x7fff001feda4 = t291;
    *(uint8_t*)0x7fff001feda3 = t292;
    *(uint8_t*)0x7fff001feda2 = t293;
    *(uint8_t*)0x7fff001feda1 = t294;
    *(uint64_t*)0x7fff001feda0 = v3265;

    // 0x1805933a5: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v3049;

    // 0x1805933b0: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t295;
    *(uint8_t*)0x7fff001fed26 = t296;
    *(uint8_t*)0x7fff001fed25 = t297;
    *(uint8_t*)0x7fff001fed24 = t298;
    *(uint8_t*)0x7fff001fed23 = t299;
    *(uint8_t*)0x7fff001fed22 = t300;
    *(uint8_t*)0x7fff001fed21 = t301;
    *(uint64_t*)0x7fff001fed20 = v3302;

    // 0x1805933bb: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xe3;
    *(uint8_t*)0x7fff001fed96 = 0xed;
    *(uint8_t*)0x7fff001fed95 = 0x10;
    *(uint8_t*)0x7fff001fed94 = 0x43;
    *(uint8_t*)0x7fff001fed93 = 0x6d;
    *(uint8_t*)0x7fff001fed92 = 0xd;
    *(uint8_t*)0x7fff001fed91 = 0xab;
    *(uint64_t*)0x7fff001fed90 = v3321;

    // 0x1805933c6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t302;
    *(uint8_t*)0x7fff001fedde = t303;
    *(uint8_t*)0x7fff001feddd = t304;
    *(uint8_t*)0x7fff001feddc = t305;
    *(uint8_t*)0x7fff001feddb = t306;
    *(uint8_t*)0x7fff001fedda = t307;
    *(uint8_t*)0x7fff001fedd9 = t308;
    *(uint64_t*)0x7fff001fedd8 = v3334;

    // 0x1805933ce: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t309;
    *(uint8_t*)0x7fff001fedd6 = t310;
    *(uint8_t*)0x7fff001fedd5 = t311;
    *(uint8_t*)0x7fff001fedd4 = t312;
    *(uint8_t*)0x7fff001fedd3 = t313;
    *(uint8_t*)0x7fff001fedd2 = t314;
    *(uint8_t*)0x7fff001fedd1 = t315;
    *(uint64_t*)0x7fff001fedd0 = v3347;

    // 0x1805933d9: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t316;
    *(uint8_t*)0x7fff001fed5e = t317;
    *(uint8_t*)0x7fff001fed5d = t318;
    *(uint8_t*)0x7fff001fed5c = t319;
    *(uint8_t*)0x7fff001fed5b = t320;
    *(uint8_t*)0x7fff001fed5a = t321;
    *(uint8_t*)0x7fff001fed59 = t322;
    *(uint64_t*)0x7fff001fed58 = v3360;

    // 0x1805933e7: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t323;
    *(uint8_t*)0x7fff001fed46 = t324;
    *(uint8_t*)0x7fff001fed45 = t325;
    *(uint8_t*)0x7fff001fed44 = t326;
    *(uint8_t*)0x7fff001fed43 = t327;
    *(uint8_t*)0x7fff001fed42 = t328;
    *(uint8_t*)0x7fff001fed41 = t329;
    *(uint64_t*)0x7fff001fed40 = v3373;

    // 0x1805933f5: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t330;
    *(uint8_t*)0x7fff001fed36 = t331;
    *(uint8_t*)0x7fff001fed35 = t332;
    *(uint8_t*)0x7fff001fed34 = t333;
    *(uint8_t*)0x7fff001fed33 = t334;
    *(uint8_t*)0x7fff001fed32 = t335;
    *(uint8_t*)0x7fff001fed31 = t336;
    *(uint64_t*)0x7fff001fed30 = v3386;

    // 0x180593403: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v3399;

    // 0x180593411: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t337;
    *(uint8_t*)0x7fff001fedbe = t338;
    *(uint8_t*)0x7fff001fedbd = t339;
    *(uint8_t*)0x7fff001fedbc = t340;
    *(uint8_t*)0x7fff001fedbb = t341;
    *(uint8_t*)0x7fff001fedba = t342;
    *(uint8_t*)0x7fff001fedb9 = t343;
    *(uint64_t*)0x7fff001fedb8 = v3412;

    // 0x18059341c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t344;
    *(uint8_t*)0x7fff001fed56 = t345;
    *(uint8_t*)0x7fff001fed55 = t346;
    *(uint8_t*)0x7fff001fed54 = t347;
    *(uint8_t*)0x7fff001fed53 = t348;
    *(uint8_t*)0x7fff001fed52 = t349;
    *(uint8_t*)0x7fff001fed51 = t350;
    *(uint64_t*)0x7fff001fed50 = v3425;

    // 0x180593431: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t351;
    *(uint8_t*)0x7fff001fed2e = t352;
    *(uint8_t*)0x7fff001fed2d = t353;
    *(uint8_t*)0x7fff001fed2c = t354;
    *(uint8_t*)0x7fff001fed2b = t355;
    *(uint8_t*)0x7fff001fed2a = t356;
    *(uint8_t*)0x7fff001fed29 = t357;
    *(uint64_t*)0x7fff001fed28 = v3440;

    // 0x180593494: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t358;
    *(uint8_t*)0x7fff001fed4e = t359;
    *(uint8_t*)0x7fff001fed4d = t360;
    *(uint8_t*)0x7fff001fed4c = t361;
    *(uint8_t*)0x7fff001fed4b = t362;
    *(uint8_t*)0x7fff001fed4a = t363;
    *(uint8_t*)0x7fff001fed49 = t364;
    *(uint64_t*)0x7fff001fed48 = v3535;

    // 0x1805934af: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3567;

    // 0x180593584: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3806;

    // 0x18059359f: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3838;

    // 0x1805935b6: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3731;

    // 0x1805935e0: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3913;

    // 0x180593602: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3955;

    // 0x180593617: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3979;

    // 0x180593647: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t365;
    *(uint8_t*)0x7fff001fee16 = t366;
    *(uint8_t*)0x7fff001fee15 = t367;
    *(uint8_t*)0x7fff001fee14 = t368;
    *(uint8_t*)0x7fff001fee13 = t369;
    *(uint8_t*)0x7fff001fee12 = t370;
    *(uint8_t*)0x7fff001fee11 = t371;
    *(uint64_t*)0x7fff001fee10 = v3607;

    // 0x18059364e: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t372;
    *(uint8_t*)0x7fff001fee06 = t373;
    *(uint8_t*)0x7fff001fee05 = t374;
    *(uint8_t*)0x7fff001fee04 = t375;
    *(uint8_t*)0x7fff001fee03 = t376;
    *(uint8_t*)0x7fff001fee02 = t377;
    *(uint8_t*)0x7fff001fee01 = t378;
    *(uint64_t*)0x7fff001fee00 = v3834;

    // 0x180593669: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4103;

    // 0x180593675: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x24;

    // 0x180593694: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4164;

    // 0x18059369c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t379;
    *(uint8_t*)0x7fff001fed8e = t380;
    *(uint8_t*)0x7fff001fed8d = t381;
    *(uint8_t*)0x7fff001fed8c = t382;
    *(uint8_t*)0x7fff001fed8b = t383;
    *(uint8_t*)0x7fff001fed8a = t384;
    *(uint8_t*)0x7fff001fed89 = t385;
    *(uint64_t*)0x7fff001fed88 = v4177;

    // 0x1805936d3: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3926;

    // 0x1805936e0: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805936ea: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18059371f: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180593733: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18059373a: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180593850: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180593959: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4842;

    // 0x1805939a6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa2015b989865f0d5;

    // 0x1805939e9: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0xf0;
    *(uint8_t*)0x7fff001fee26 = 0x28;
    *(uint8_t*)0x7fff001fee25 = 0xf4;
    *(uint8_t*)0x7fff001fee24 = 0x2c;
    *(uint8_t*)0x7fff001fee23 = 0x88;
    *(uint8_t*)0x7fff001fee22 = 0x7a;
    *(uint8_t*)0x7fff001fee21 = 0xad;
    *(uint64_t*)0x7fff001fee20 = v5244;

    // 0x180593a3b: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5191;

    // 0x180593a49: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t386;
    *(uint8_t*)0x7fff001fee06 = t387;
    *(uint8_t*)0x7fff001fee05 = t388;
    *(uint8_t*)0x7fff001fee04 = t389;
    *(uint8_t*)0x7fff001fee03 = t390;
    *(uint8_t*)0x7fff001fee02 = t391;
    *(uint8_t*)0x7fff001fee01 = t392;
    *(uint64_t*)0x7fff001fee00 = v5387;

    // 0x180593a78: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5463;

    // 0x180593a82: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5483;

    // 0x180593a90: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t393;
    *(uint8_t*)0x7fff001fedde = t394;
    *(uint8_t*)0x7fff001feddd = t395;
    *(uint8_t*)0x7fff001feddc = t396;
    *(uint8_t*)0x7fff001feddb = t397;
    *(uint8_t*)0x7fff001fedda = t398;
    *(uint8_t*)0x7fff001fedd9 = t399;
    *(uint64_t*)0x7fff001fedd8 = v5507;

    // 0x180593b52: and edx, r15d
    *(bytes<0>*)<sym> = t400;

    // 0x180593b55: add edx, edx
    *(bytes<0>*)<sym> = t401;

    // 0x180593b57: lea r10d, [rcx + r15]
    *(bytes<0>*)<sym> = t402;

    // 0x180593b5e: sub r10d, edx
    *(bytes<0>*)<sym> = t403;

    // 0x180593b6f: and edx, esi
    *(bytes<0>*)<sym> = t404;

    // 0x180593b7f: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t405;
    *(uint8_t*)0x7fff001fedfe = t406;
    *(uint8_t*)0x7fff001fedfd = t407;
    *(uint8_t*)0x7fff001fedfc = t408;
    *(uint8_t*)0x7fff001fedfb = t292;
    *(uint8_t*)0x7fff001fedfa = t293;
    *(uint8_t*)0x7fff001fedf9 = t294;
    *(uint64_t*)0x7fff001fedf8 = v5775;

    // 0x180593b87: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t409;
    *(uint8_t*)0x7fff001fee0e = t410;
    *(uint8_t*)0x7fff001fee0d = t411;
    *(uint8_t*)0x7fff001fee0c = t412;
    *(uint8_t*)0x7fff001fee0b = t413;
    *(uint8_t*)0x7fff001fee0a = t414;
    *(uint8_t*)0x7fff001fee09 = t415;
    *(uint64_t*)0x7fff001fee08 = v5793;

    // 0x180593b9c: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5820;

    // 0x180593bb4: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t416;
    *(uint8_t*)0x7fff001fee16 = t417;
    *(uint8_t*)0x7fff001fee15 = t418;
    *(uint8_t*)0x7fff001fee14 = t419;
    *(uint8_t*)0x7fff001fee13 = t420;
    *(uint8_t*)0x7fff001fee12 = t421;
    *(uint8_t*)0x7fff001fee11 = t422;
    *(uint64_t*)0x7fff001fee10 = v5873;

    // 0x180593bbb: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t423;
    *(uint8_t*)0x7fff001fedd6 = t424;
    *(uint8_t*)0x7fff001fedd5 = t425;
    *(uint8_t*)0x7fff001fedd4 = t426;
    *(uint8_t*)0x7fff001fedd3 = t427;
    *(uint8_t*)0x7fff001fedd2 = t428;
    *(uint8_t*)0x7fff001fedd1 = t429;
    *(uint64_t*)0x7fff001fedd0 = v5888;

    // 0x180593bca: and eax, r8d
    *(bytes<0>*)<sym> = t430;

    // 0x180593bcd: and r10d, r8d
    *(bytes<0>*)<sym> = t431;

    // 0x180593bea: add edi, esi
    *(bytes<0>*)<sym> = t432;

    // 0x180593bef: cmp ebx, eax
    *(bytes<0>*)<sym> = t433;

    // 0x180593bf8: cmp r10d, eax
    *(bytes<0>*)<sym> = t434;

    // 0x180593bff: add edi, r13d
    *(bytes<0>*)<sym> = t435;

    // 0x180593c04: and ebx, r12d
    *(bytes<0>*)<sym> = t436;

    // 0x180593c07: sub edi, edx
    *(bytes<0>*)<sym> = t437;

    // 0x180593c09: sub edi, r8d
    *(bytes<0>*)<sym> = t438;

    // 0x180593c0c: and r12d, edi
    *(bytes<0>*)<sym> = t439;

    // 0x180593c24: and edi, ecx
    *(bytes<0>*)<sym> = t440;

    // 0x180593c30: cmp r11d, ebx
    *(bytes<0>*)<sym> = t441;

    // 0x180593c36: add esi, r13d
    *(bytes<0>*)<sym> = t442;

    // 0x180593c3c: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t443;

    // 0x180593c46: and r11d, r13d
    *(bytes<0>*)<sym> = t444;

    // 0x180593c49: or r11d, ecx
    *(bytes<0>*)<sym> = t445;

    // 0x180593c4e: cmp r12d, ebx
    *(bytes<0>*)<sym> = t446;

    // 0x180593c5c: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t447;
    *(uint8_t*)0x7fff001fee46 = t448;
    *(uint8_t*)0x7fff001fee45 = t449;
    *(uint8_t*)0x7fff001fee44 = t450;
    *(uint8_t*)0x7fff001fee43 = t451;
    *(uint8_t*)0x7fff001fee42 = t452;
    *(uint8_t*)0x7fff001fee41 = t453;
    *(uint64_t*)0x7fff001fee40 = v6180;

    // 0x180593c64: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t454;
    *(uint8_t*)0x7fff001fee7e = t455;
    *(uint8_t*)0x7fff001fee7d = t456;
    *(uint8_t*)0x7fff001fee7c = t457;
    *(uint8_t*)0x7fff001fee7b = t458;
    *(uint8_t*)0x7fff001fee7a = t459;
    *(uint8_t*)0x7fff001fee79 = t460;
    *(uint64_t*)0x7fff001fee78 = v6193;

    // 0x180593c6c: add edx, r8d
    *(bytes<0>*)<sym> = t461;

    // 0x180593c6f: neg edx
    *(bytes<0>*)<sym> = t462;

    // 0x180593c73: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t463;

    // 0x180593c7d: and esi, r8d
    *(bytes<0>*)<sym> = t464;

    // 0x180593c80: or esi, ecx
    *(bytes<0>*)<sym> = t465;

    // 0x180593c82: add esi, edi
    *(bytes<0>*)<sym> = t466;

    // 0x180593c84: add eax, r15d
    *(bytes<0>*)<sym> = t467;

    // 0x180593c87: add eax, r11d
    *(bytes<0>*)<sym> = t468;

    // 0x180593c8a: sub eax, esi
    *(bytes<0>*)<sym> = t469;

    // 0x180593cd1: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t470;
    *(uint8_t*)0x7fff001feebe = t471;
    *(uint8_t*)0x7fff001feebd = t472;
    *(uint8_t*)0x7fff001feebc = t473;
    *(uint8_t*)0x7fff001feebb = t474;
    *(uint8_t*)0x7fff001feeba = t475;
    *(uint8_t*)0x7fff001feeb9 = t476;
    *(uint64_t*)0x7fff001feeb8 = v6380;

    // 0x180593d93: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t477;
    *(uint8_t*)0x7fff001feec6 = t478;
    *(uint8_t*)0x7fff001feec5 = t479;
    *(uint8_t*)0x7fff001feec4 = t480;
    *(uint8_t*)0x7fff001feec3 = t481;
    *(uint8_t*)0x7fff001feec2 = t482;
    *(uint8_t*)0x7fff001feec1 = t483;
    *(uint64_t*)0x7fff001feec0 = v6637;

    // 0x180593db4: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t484;
    *(uint8_t*)0x7fff001fef0e = t485;
    *(uint8_t*)0x7fff001fef0d = t486;
    *(uint8_t*)0x7fff001fef0c = t487;
    *(uint8_t*)0x7fff001fef0b = t488;
    *(uint8_t*)0x7fff001fef0a = t489;
    *(uint8_t*)0x7fff001fef09 = t490;
    *(uint64_t*)0x7fff001fef08 = v6672;

    // 0x180593dce: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v6707;

    // 0x180593dd6: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t491;
    *(uint8_t*)0x7fff001fef7e = t492;
    *(uint8_t*)0x7fff001fef7d = t493;
    *(uint8_t*)0x7fff001fef7c = t494;
    *(uint8_t*)0x7fff001fef7b = t495;
    *(uint8_t*)0x7fff001fef7a = t496;
    *(uint8_t*)0x7fff001fef79 = t497;
    *(uint64_t*)0x7fff001fef78 = v6541;

    // 0x180593df6: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t498;
    *(uint8_t*)0x7fff001fefbe = t499;
    *(uint8_t*)0x7fff001fefbd = t500;
    *(uint8_t*)0x7fff001fefbc = t501;
    *(uint8_t*)0x7fff001fefbb = t502;
    *(uint8_t*)0x7fff001fefba = t503;
    *(uint8_t*)0x7fff001fefb9 = t504;
    *(uint64_t*)0x7fff001fefb8 = v6753;

    // 0x180593e45: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t505;
    *(uint8_t*)0x7fff001fefde = t506;
    *(uint8_t*)0x7fff001fefdd = t507;
    *(uint8_t*)0x7fff001fefdc = t508;
    *(uint8_t*)0x7fff001fefdb = t509;
    *(uint8_t*)0x7fff001fefda = t510;
    *(uint8_t*)0x7fff001fefd9 = t511;
    *(uint64_t*)0x7fff001fefd8 = v6822;

    // 0x180593e5e: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6851;

    // 0x1803c7587: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x75;
    *(uint64_t*)0x7fff001fee38 = 0x1803c758c;

    // 0x1803c7594: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x75;
    *(uint64_t*)0x7fff001feff8 = 0x1803c7599;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t512;
    *(uint8_t*)0x7fff001feff6 = t513;
    *(uint8_t*)0x7fff001feff5 = t514;
    *(uint8_t*)0x7fff001feff4 = t515;
    *(uint8_t*)0x7fff001feff3 = t516;
    *(uint8_t*)0x7fff001feff2 = t517;
    *(uint8_t*)0x7fff001feff1 = t518;
    *(uint64_t*)0x7fff001feff0 = v7114;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t519;
    *(uint8_t*)0x7fff001fefee = t520;
    *(uint8_t*)0x7fff001fefed = t521;
    *(uint8_t*)0x7fff001fefec = t522;
    *(uint8_t*)0x7fff001fefeb = t523;
    *(uint8_t*)0x7fff001fefea = t524;
    *(uint8_t*)0x7fff001fefe9 = t525;
    *(uint64_t*)0x7fff001fefe8 = v7118;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t526;
    *(uint8_t*)0x7fff001fefe6 = t527;
    *(uint8_t*)0x7fff001fefe5 = t528;
    *(uint8_t*)0x7fff001fefe4 = t529;
    *(uint8_t*)0x7fff001fefe3 = t530;
    *(uint8_t*)0x7fff001fefe2 = t531;
    *(uint8_t*)0x7fff001fefe1 = t532;
    *(uint64_t*)0x7fff001fefe0 = v7134;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t533;
    *(uint8_t*)0x7fff001fefde = t534;
    *(uint8_t*)0x7fff001fefdd = t535;
    *(uint8_t*)0x7fff001fefdc = t536;
    *(uint8_t*)0x7fff001fefdb = t537;
    *(uint8_t*)0x7fff001fefda = t538;
    *(uint8_t*)0x7fff001fefd9 = t539;
    *(uint64_t*)0x7fff001fefd8 = v7092;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t540;
    *(uint8_t*)0x7fff001fefd6 = t541;
    *(uint8_t*)0x7fff001fefd5 = t542;
    *(uint8_t*)0x7fff001fefd4 = t543;
    *(uint8_t*)0x7fff001fefd3 = t544;
    *(uint8_t*)0x7fff001fefd2 = t545;
    *(uint8_t*)0x7fff001fefd1 = t546;
    *(uint64_t*)0x7fff001fefd0 = v7126;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x3d797530f411ef32: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t547;
    *(uint8_t*)0x162b7ac1d9491ef4 = t547;

    // 0x3d797530f411ef34: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t548;
    *(uint8_t*)0x162b7ac1d9491ef4 = t548;

    // 0x3d797530f411ef36: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t549;
    *(uint8_t*)0x162b7ac1d9491ef4 = t549;

    // 0x3d797530f411ef38: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t550;
    *(uint8_t*)0x162b7ac1d9491ef4 = t550;

    // 0x3d797530f411ef3a: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t551;
    *(uint8_t*)0x162b7ac1d9491ef4 = t551;

    // 0x3d797530f411ef3c: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t552;
    *(uint8_t*)0x162b7ac1d9491ef4 = t552;

    // 0x3d797530f411ef3e: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t553;
    *(uint8_t*)0x162b7ac1d9491ef4 = t553;

    // 0x3d797530f411ef40: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t554;
    *(uint8_t*)0x162b7ac1d9491ef4 = t554;

    // 0x3d797530f411ef42: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t555;
    *(uint8_t*)0x162b7ac1d9491ef4 = t555;

    // 0x3d797530f411ef44: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t556;
    *(uint8_t*)0x162b7ac1d9491ef4 = t556;

    // 0x3d797530f411ef46: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t557;
    *(uint8_t*)0x162b7ac1d9491ef4 = t557;

    // 0x3d797530f411ef48: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t558;
    *(uint8_t*)0x162b7ac1d9491ef4 = t558;

    // 0x3d797530f411ef4a: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t559;
    *(uint8_t*)0x162b7ac1d9491ef4 = t559;

    // 0x3d797530f411ef4c: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t560;
    *(uint8_t*)0x162b7ac1d9491ef4 = t560;

    // 0x3d797530f411ef4e: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t561;
    *(uint8_t*)0x162b7ac1d9491ef4 = t561;

    // 0x3d797530f411ef50: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t562;
    *(uint8_t*)0x162b7ac1d9491ef4 = t562;

    // 0x3d797530f411ef52: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t563;
    *(uint8_t*)0x162b7ac1d9491ef4 = t563;

    // 0x3d797530f411ef54: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t564;
    *(uint8_t*)0x162b7ac1d9491ef4 = t564;

    // 0x3d797530f411ef56: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t565;
    *(uint8_t*)0x162b7ac1d9491ef4 = t565;

    // 0x3d797530f411ef58: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t566;
    *(uint8_t*)0x162b7ac1d9491ef4 = t566;

    // 0x3d797530f411ef5a: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t567;
    *(uint8_t*)0x162b7ac1d9491ef4 = t567;

    // 0x3d797530f411ef5c: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t568;
    *(uint8_t*)0x162b7ac1d9491ef4 = t568;

    // 0x3d797530f411ef5e: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t569;
    *(uint8_t*)0x162b7ac1d9491ef4 = t569;

    // 0x3d797530f411ef60: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t570;
    *(uint8_t*)0x162b7ac1d9491ef4 = t570;

    // 0x3d797530f411ef62: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t571;
    *(uint8_t*)0x162b7ac1d9491ef4 = t571;

    // 0x3d797530f411ef64: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t572;
    *(uint8_t*)0x162b7ac1d9491ef4 = t572;

    // 0x3d797530f411ef66: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t573;
    *(uint8_t*)0x162b7ac1d9491ef4 = t573;

    // 0x3d797530f411ef68: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t574;
    *(uint8_t*)0x162b7ac1d9491ef4 = t574;

    // 0x3d797530f411ef6a: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t575;
    *(uint8_t*)0x162b7ac1d9491ef4 = t575;

    // 0x3d797530f411ef6c: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t576;
    *(uint8_t*)0x162b7ac1d9491ef4 = t576;

    // 0x3d797530f411ef6e: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t577;
    *(uint8_t*)0x162b7ac1d9491ef4 = t577;

    // 0x3d797530f411ef70: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t578;
    *(uint8_t*)0x162b7ac1d9491ef4 = t578;

    // 0x3d797530f411ef72: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t579;
    *(uint8_t*)0x162b7ac1d9491ef4 = t579;

    // 0x3d797530f411ef74: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t580;
    *(uint8_t*)0x162b7ac1d9491ef4 = t580;

    // 0x3d797530f411ef76: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t581;
    *(uint8_t*)0x162b7ac1d9491ef4 = t581;

    // 0x3d797530f411ef78: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t582;
    *(uint8_t*)0x162b7ac1d9491ef4 = t582;

    // 0x3d797530f411ef7a: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t583;
    *(uint8_t*)0x162b7ac1d9491ef4 = t583;

    // 0x3d797530f411ef7c: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t584;
    *(uint8_t*)0x162b7ac1d9491ef4 = t584;

    // 0x3d797530f411ef7e: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t585;
    *(uint8_t*)0x162b7ac1d9491ef4 = t585;

    // 0x3d797530f411ef80: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t586;
    *(uint8_t*)0x162b7ac1d9491ef4 = t586;

    // 0x3d797530f411ef82: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t587;
    *(uint8_t*)0x162b7ac1d9491ef4 = t587;

    // 0x3d797530f411ef84: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t588;
    *(uint8_t*)0x162b7ac1d9491ef4 = t588;

    // 0x3d797530f411ef86: add byte ptr [rax], al
    *(uint8_t*)0x162b7ac1d9491ef4 = t589;
    *(uint8_t*)0x162b7ac1d9491ef4 = t589;
```
