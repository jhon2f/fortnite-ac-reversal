# Devirtualized pseudocode — chain bdll_18039eb7d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039eb7d` |
| seed | `0x7c94f34219b2fac9` |
| insns_emulated | `4177` |
| expected_insns | `848` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcf359eec7bee3e3b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1649 |
| raw mem_writes | 7071 |
| stmts after lifting | 4208 |
| constant-only writes before fold | 2457 |
| constant-only writes after fold  | 2457 |
| byte-stores coalesced | 251 |
| stmts killed by DCE | 1804 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.74 |

## Final register state (meta.final_regs)

```
   rax = 0x67c4e80c98fdbd44
   rcx = 0x25850a47267d0c5a
   rdx = 0x17c0
   r12 = 0x600000000400
   r13 = 0xa911bcdc41ad7b88
   rsp = 0x7fff001fef58
   rip = 0xcf359eec7bee3e3d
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
   t66 = (v4855 - v4864)
   t67 = (v4922 + v4872)
   t68 = (v5262 - v5264)
   t69 = (v5266 - v5274)
   t70 = (v5310 + v5302)
   t71 = (v5320 + v3321)
   t72 = (v5322 + v5274)
   t73 = (v5362 + v5354)
   t74 = concat(extract<63:8>(v5387), 0x6)
   t75 = (v5537 - v5539)
   t76 = (v5541 + v5530)
   t77 = (v5557 + v5549)
   t78 = zext<?>(v5716)
   t79 = zext<?>(v5724)
   t80 = zext<?>(v5733)
   t81 = zext<?>(v5738)
   t82 = (v5747 >> 0x16)
   t83 = zext<?>(v5765)
   t84 = (v5559 * v5775)
   t85 = (v5808 + v5793)
   t86 = (v5578 ^ v5714)
   t87 = (v5838 - v5810)
   t88 = (v5810 + v5853)
   t89 = -(v5857)
   t90 = zext<?>(v5918)
   t91 = zext<?>(v5926)
   t92 = (v5934 >> 0x17)
   t93 = zext<?>(v5963)
   t94 = concat(0x0, (((~(v5981) & ~(v5985)) == 1) ? 0x1 : 0x0))
   t95 = concat(0x0, (((~(v5998) & ~(v6002)) == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v6006)
   t97 = zext<?>(v6017)
   t98 = zext<?>(v6025)
   t99 = zext<?>(v6034)
  t100 = zext<?>(v6043)
  t101 = (v6035 << 0x17)
  t102 = (v5927 | v6051)
  t103 = (v6065 >> 0x2d)
  t104 = zext<?>(v6083)
  t105 = (v5714 >> 0x2e)
  t106 = concat(0x0, (((~(v6114) & ~(v6118)) == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v6122)
  t108 = concat(0x0, ((v6143 == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v6147)
  t110 = zext<?>(v6155)
  t111 = concat(0x0, (((~(v6172) & ~(v6176)) == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v6208)
  t113 = zext<?>(v6217)
  t114 = concat(0x0, ((v6238 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v6242)
  t116 = zext<?>(v6250)
  t117 = zext<?>(v6258)
  t118 = zext<?>(v6267)
  t119 = zext<?>(v6276)
  t120 = zext<?>(v6285)
  t121 = (v6058 & v6294)
  t122 = (v6286 << 0x2e)
  t123 = (v6296 - v6310)
  t124 = (v6312 + v6303)
  t125 = (v5853 + v5793)
  t126 = -(v6358)
  t127 = (v6412 ^ v6420)
  t128 = (v6422 - v6429)
  t129 = (v6431 * v5775)
  t130 = (v6454 ^ v6420)
  t131 = (v6478 - v6462)
  t132 = (v6429 + v6439)
  t133 = (v6525 - v6517)
  t134 = (v6513 + v6462)
  t135 = (v6462 - v6517)
  t136 = (v6549 - v6537)
  t137 = (v6517 + v6573)
  t138 = (v6527 - v6573)
  t139 = (v6573 + v6439)
  t140 = -(v6617)
  t141 = (v6658 - v6656)
  t142 = -(v6737)
  t143 = (v6772 + v3535)
  t144 = (v6774 * v6782)
  t145 = (v6784 + v6788)
  t146 = (v6798 - v6790)
  t147 = (v6808 + v6790)
  t148 = (v6870 * v6782)
  t149 = (v6876 + v6872)
  t150 = (v6898 + v6890)
  t151 = (v6890 - v6908)
  t152 = (v6920 + v6912)
  t153 = (v6942 + v6934)
  t154 = (v6964 + v6956)
  t155 = (v6986 + v6978)
  t156 = (v7000 + v6908)
  t157 = (v7040 + v6180)
  t158 = (v7056 + v7048)
  t159 = (v7280 * v7278)
  t160 = (v7286 >> 0x20)
  t161 = (v7295 >> 0x3c)
  t162 = (v7288 >> (zext<64>(extract<7:0>(v7297)) & 0x3f))
  t163 = (v7304 ^ v7282)
  t164 = (v7311 * v7278)
  t165 = (v7318 ^ v7276)
  t166 = concat(v1087, v1085, v1083, v1081, v1079, v1077, v1075, v1073)
  t167 = (v7331 * v7322)
  t168 = (v7337 ^ v7333)
  t169 = (v8318 - v8320)
  t170 = (v9262 ^ v9258)
  t171 = (v9264 * v9258)
  t172 = (v9275 >> 0x3c)
  t173 = (v9284 >> 0x20)
  t174 = (v9286 >> (zext<64>(extract<7:0>(v9277)) & 0x3f))
  t175 = (v9293 ^ v9271)
  t176 = (v9300 * v9258)
  t177 = (v9311 ^ v9313)
  t178 = (v9315 * v9313)
  t179 = (v9326 >> 0x3c)
  t180 = (v9335 >> 0x20)
  t181 = (v9337 >> (zext<64>(extract<7:0>(v9328)) & 0x3f))
  t182 = (v9344 ^ v9322)
  t183 = (v9351 * v9313)
  t184 = (v9358 ^ v9307)
  t185 = (v9369 ^ v9362)
  t186 = (v9378 ^ v9380)
  t187 = (v9382 * v9380)
  t188 = (v9393 >> 0x3c)
  t189 = (v9402 >> 0x20)
  t190 = (v9404 >> (zext<64>(extract<7:0>(v9395)) & 0x3f))
  t191 = (v9411 ^ v9389)
  t192 = (v9418 * v9380)
  t193 = (v9425 ^ v9307)
  t194 = (v9436 ^ v9438)
  t195 = (v9440 * v9438)
  t196 = (v9451 >> 0x3c)
  t197 = (v9460 >> 0x20)
  t198 = (v9462 >> (zext<64>(extract<7:0>(v9453)) & 0x3f))
  t199 = (v9476 ^ v9429)
  t200 = (v9478 | v9371)
  t201 = (v9469 ^ v9447)
  t202 = (v9492 * v9438)
  t203 = (v9499 ^ v9307)
  t204 = (v9510 ^ v9503)
  t205 = (v9512 | v9485)
  t206 = concat(0x0, ((v9568 == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v9574)
  t208 = (v9595 ^ v9597)
  t209 = (v9599 * v9597)
  t210 = (v9610 >> 0x3c)
  t211 = (v9619 >> 0x20)
  t212 = (v9621 >> (zext<64>(extract<7:0>(v9612)) & 0x3f))
  t213 = (v9628 ^ v9606)
  t214 = (v9635 * v9597)
  t215 = (v9642 ^ v9307)
  t216 = (v9646 - v9674)
  t217 = (v9692 + v9682)
  t218 = (v9694 * v9582)
  t219 = concat(extract<63:8>(v9307), 0x0)
  t220 = (v9690 + v9702)
  t221 = (v9944 - v9925)
  t222 = concat(extract<63:8>(v9702), 0x0)
  t223 = (v10216 - v10218)
  t224 = (v10236 + v10228)
  t225 = (v10324 - v10316)
  t226 = (v10897 - v9925)
  t227 = (v10975 + v10967)
  t228 = (v10985 + v9702)
  t229 = (v11017 + v11009)
  t230 = zext<?>(v11073)
  t231 = (v11065 ^ v11076)
  t232 = (v11095 | v11097)
  t233 = (v11087 * v11099)
  t234 = (v11150 - v11120)
  t235 = (v11112 - v11106)
  t236 = -(v11208)
  t237 = (v11260 + v11262)
  t238 = (v11262 - v11283)
  t239 = (v11285 + v10617)
  t240 = (v11301 + v11293)
  t241 = (v11303 * v11099)
  t242 = (v11283 + v11321)
  t243 = (v11335 - v11325)
  t244 = (v11313 + v11337)
  t245 = (v11355 ^ v11076)
  t246 = (v11377 - v11325)
  t247 = (v11410 - v11420)
  t248 = (v11422 + v10677)
  t249 = (v11438 + v11430)
  t250 = (v11440 * v11099)
  t251 = (v11496 * v9575)
  t252 = (v11521 - v11420)
  t253 = (v11523 + v10697)
  t254 = (v11531 - v11448)
  t255 = (v11490 - v11508)
  t256 = (v11561 + v11553)
  t257 = (v11586 + v11420)
  t258 = -(v11586)
  t259 = (v11631 + v11623)
  t260 = -(v11369)
  t261 = (v11741 - v8255)
  t262 = (v11743 + v10717)
  t263 = (v11751 - v11448)
  t264 = (v11844 - v9044)
  t265 = (v11854 + v11846)
  t266 = (v11864 + v9064)
  t267 = (v11889 ^ v8364)
  t268 = (v11904 - v11906)
  t269 = (v11074 - v11906)
  t270 = (v11897 - v11989)
  t271 = (v12080 - v12078)
  t272 = (v12082 + v10697)
  t273 = (v12102 - v12078)
  t274 = (v12292 + v12284)
  t275 = (v12314 + v12306)
  t276 = (v12328 + v11504)
  t277 = (v12376 + v12368)
  t278 = (v12378 + v11042)
  t279 = (v12619 * v12617)
  t280 = (v12625 >> 0x20)
  t281 = (v12634 >> 0x3c)
  t282 = (v12627 >> (zext<64>(extract<7:0>(v12636)) & 0x3f))
  t283 = (v12643 ^ v12621)
  t284 = (v12650 * v12617)
  t285 = (v12657 ^ v12426)
  t286 = (v12668 * v12661)
  t287 = (v12674 ^ v12426)
  t288 = (v12676 ^ v12670)
  t289 = (v12690 * v12661)
  t290 = (v12696 - v12692)
  t291 = extract<63:56>(v2059)
  t292 = extract<55:48>(v2059)
  t293 = extract<47:40>(v2059)
  t294 = extract<39:32>(v2059)
  t295 = extract<31:24>(v2059)
  t296 = extract<23:16>(v2059)
  t297 = extract<15:8>(v2059)
  t298 = extract<63:56>(v2050)
  t299 = extract<55:48>(v2050)
  t300 = extract<47:40>(v2050)
  t301 = extract<39:32>(v2050)
  t302 = extract<31:24>(v2050)
  t303 = extract<23:16>(v2050)
  t304 = extract<15:8>(v2050)
  t305 = extract<63:56>(v2056)
  t306 = extract<55:48>(v2056)
  t307 = extract<47:40>(v2056)
  t308 = extract<39:32>(v2056)
  t309 = extract<31:24>(v2056)
  t310 = extract<23:16>(v2056)
  t311 = extract<15:8>(v2056)
  t312 = extract<63:56>(v2048)
  t313 = extract<55:48>(v2048)
  t314 = extract<47:40>(v2048)
  t315 = extract<39:32>(v2048)
  t316 = extract<31:24>(v2048)
  t317 = extract<23:16>(v2048)
  t318 = extract<15:8>(v2048)
  t319 = extract<63:56>(v2049)
  t320 = extract<55:48>(v2049)
  t321 = extract<47:40>(v2049)
  t322 = extract<39:32>(v2049)
  t323 = extract<31:24>(v2049)
  t324 = extract<23:16>(v2049)
  t325 = extract<15:8>(v2049)
  t326 = extract<63:56>(v2055)
  t327 = extract<55:48>(v2055)
  t328 = extract<47:40>(v2055)
  t329 = extract<39:32>(v2055)
  t330 = extract<31:24>(v2055)
  t331 = extract<23:16>(v2055)
  t332 = extract<15:8>(v2055)
  t333 = extract<63:56>(v2054)
  t334 = extract<55:48>(v2054)
  t335 = extract<47:40>(v2054)
  t336 = extract<39:32>(v2054)
  t337 = extract<31:24>(v2054)
  t338 = extract<23:16>(v2054)
  t339 = extract<15:8>(v2054)
  t340 = extract<63:56>(v2051)
  t341 = extract<55:48>(v2051)
  t342 = extract<47:40>(v2051)
  t343 = extract<39:32>(v2051)
  t344 = extract<31:24>(v2051)
  t345 = extract<23:16>(v2051)
  t346 = extract<15:8>(v2051)
  t347 = extract<63:56>(v2247)
  t348 = extract<55:48>(v2247)
  t349 = extract<47:40>(v2247)
  t350 = extract<39:32>(v2247)
  t351 = extract<31:24>(v2247)
  t352 = extract<23:16>(v2247)
  t353 = extract<15:8>(v2247)
  t354 = extract<63:56>(v2058)
  t355 = extract<55:48>(v2058)
  t356 = extract<47:40>(v2058)
  t357 = extract<39:32>(v2058)
  t358 = extract<31:24>(v2058)
  t359 = extract<23:16>(v2058)
  t360 = extract<15:8>(v2058)
  t361 = extract<63:56>(v2053)
  t362 = extract<55:48>(v2053)
  t363 = extract<47:40>(v2053)
  t364 = extract<39:32>(v2053)
  t365 = extract<31:24>(v2053)
  t366 = extract<23:16>(v2053)
  t367 = extract<15:8>(v2053)
  t368 = extract<63:56>(v2057)
  t369 = extract<55:48>(v2057)
  t370 = extract<47:40>(v2057)
  t371 = extract<39:32>(v2057)
  t372 = extract<31:24>(v2057)
  t373 = extract<23:16>(v2057)
  t374 = extract<15:8>(v2057)
  t375 = extract<63:56>(v2792)
  t376 = extract<55:48>(v2792)
  t377 = extract<47:40>(v2792)
  t378 = extract<39:32>(v2792)
  t379 = extract<31:24>(v2792)
  t380 = extract<23:16>(v2792)
  t381 = extract<15:8>(v2792)
  t382 = (v3243 - v3250)
  t383 = (extract<31:0>(v3262) & extract<31:0>(v3190))
  t384 = extract<63:56>(v3265)
  t385 = extract<55:48>(v3265)
  t386 = extract<47:40>(v3265)
  t387 = extract<39:32>(v3265)
  t388 = extract<31:24>(v3264)
  t389 = extract<23:16>(v3264)
  t390 = extract<15:8>(v3264)
  t391 = extract<63:56>(v3302)
  t392 = extract<55:48>(v3302)
  t393 = extract<47:40>(v3302)
  t394 = extract<39:32>(v3302)
  t395 = extract<31:24>(v3302)
  t396 = extract<23:16>(v3302)
  t397 = extract<15:8>(v3302)
  t398 = extract<63:56>(v3334)
  t399 = extract<55:48>(v3334)
  t400 = extract<47:40>(v3334)
  t401 = extract<39:32>(v3334)
  t402 = extract<31:24>(v3334)
  t403 = extract<23:16>(v3334)
  t404 = extract<15:8>(v3334)
  t405 = extract<63:56>(v3347)
  t406 = extract<55:48>(v3347)
  t407 = extract<47:40>(v3347)
  t408 = extract<39:32>(v3347)
  t409 = extract<31:24>(v3347)
  t410 = extract<23:16>(v3347)
  t411 = extract<15:8>(v3347)
  t412 = extract<63:56>(v3360)
  t413 = extract<55:48>(v3360)
  t414 = extract<47:40>(v3360)
  t415 = extract<39:32>(v3360)
  t416 = extract<31:24>(v3360)
  t417 = extract<23:16>(v3360)
  t418 = extract<15:8>(v3360)
  t419 = extract<63:56>(v3373)
  t420 = extract<55:48>(v3373)
  t421 = extract<47:40>(v3373)
  t422 = extract<39:32>(v3373)
  t423 = extract<31:24>(v3373)
  t424 = extract<23:16>(v3373)
  t425 = extract<15:8>(v3373)
  t426 = extract<63:56>(v3386)
  t427 = extract<55:48>(v3386)
  t428 = extract<47:40>(v3386)
  t429 = extract<39:32>(v3386)
  t430 = extract<31:24>(v3386)
  t431 = extract<23:16>(v3386)
  t432 = extract<15:8>(v3386)
  t433 = extract<63:56>(v3412)
  t434 = extract<55:48>(v3412)
  t435 = extract<47:40>(v3412)
  t436 = extract<39:32>(v3412)
  t437 = extract<31:24>(v3412)
  t438 = extract<23:16>(v3412)
  t439 = extract<15:8>(v3412)
  t440 = extract<63:56>(v3425)
  t441 = extract<55:48>(v3425)
  t442 = extract<47:40>(v3425)
  t443 = extract<39:32>(v3425)
  t444 = extract<31:24>(v3425)
  t445 = extract<23:16>(v3425)
  t446 = extract<15:8>(v3425)
  t447 = extract<63:56>(v3440)
  t448 = extract<55:48>(v3440)
  t449 = extract<47:40>(v3440)
  t450 = extract<39:32>(v3440)
  t451 = extract<31:24>(v3440)
  t452 = extract<23:16>(v3440)
  t453 = extract<15:8>(v3440)
  t454 = extract<63:56>(v3535)
  t455 = extract<55:48>(v3535)
  t456 = extract<47:40>(v3535)
  t457 = extract<39:32>(v3535)
  t458 = extract<31:24>(v3535)
  t459 = extract<23:16>(v3535)
  t460 = extract<15:8>(v3535)
  t461 = extract<63:56>(v3607)
  t462 = extract<55:48>(v3607)
  t463 = extract<47:40>(v3607)
  t464 = extract<39:32>(v3607)
  t465 = extract<31:24>(v3607)
  t466 = extract<23:16>(v3607)
  t467 = extract<15:8>(v3607)
  t468 = extract<63:56>(v3834)
  t469 = extract<55:48>(v3834)
  t470 = extract<47:40>(v3834)
  t471 = extract<39:32>(v3834)
  t472 = extract<31:24>(v3834)
  t473 = extract<23:16>(v3834)
  t474 = extract<15:8>(v3834)
  t475 = extract<63:56>(v5387)
  t476 = extract<55:48>(v5387)
  t477 = extract<47:40>(v5387)
  t478 = extract<39:32>(v5387)
  t479 = extract<31:24>(v5387)
  t480 = extract<23:16>(v5387)
  t481 = extract<15:8>(v5387)
  t482 = (0xaa2c1d26 & extract<31:0>(v5714))
  t483 = (v5716 + v5716)
  t484 = extract<31:0>((v5704 + v5714))
  t485 = (v5733 - v5724)
  t486 = (extract<31:0>(v5749) & 0x653d96a8)
  t487 = extract<63:56>(v5775)
  t488 = extract<55:48>(v5775)
  t489 = extract<47:40>(v5775)
  t490 = extract<39:32>(v5775)
  t491 = extract<63:56>(v5793)
  t492 = extract<55:48>(v5793)
  t493 = extract<47:40>(v5793)
  t494 = extract<39:32>(v5793)
  t495 = extract<31:24>(v5793)
  t496 = extract<23:16>(v5793)
  t497 = extract<15:8>(v5793)
  t498 = extract<63:56>(v5888)
  t499 = extract<55:48>(v5888)
  t500 = extract<47:40>(v5888)
  t501 = extract<39:32>(v5888)
  t502 = extract<31:24>(v5888)
  t503 = extract<23:16>(v5888)
  t504 = extract<15:8>(v5888)
  t505 = (v5733 & 0x7fffff)
  t506 = (v5738 & 0x7fffff)
  t507 = (0x329ecb54 + extract<31:0>(v5936))
  t508 = (0x2c1d26 - v5918)
  t509 = (v5926 - v5918)
  t510 = (v5963 + extract<31:0>(v5987))
  t511 = (v6006 & 0x7fffff)
  t512 = (v6006 - v5765)
  t513 = (v6025 - extract<31:0>(v6004))
  t514 = (0x7fffff & v6034)
  t515 = (extract<31:0>(v6067) & 0x480ca)
  t516 = (0x1ecb54 - v6017)
  t517 = (extract<31:0>(v5936) + extract<31:0>(v5987))
  t518 = (v6122 & 0x7fffff)
  t519 = (extract<31:0>(v6145) & extract<31:0>(v5987))
  t520 = (v6147 | extract<31:0>(v6120))
  t521 = (v6043 - v6017)
  t522 = extract<63:56>(v6180)
  t523 = extract<55:48>(v6180)
  t524 = extract<47:40>(v6180)
  t525 = extract<39:32>(v6180)
  t526 = extract<31:24>(v6180)
  t527 = extract<23:16>(v6180)
  t528 = extract<15:8>(v6180)
  t529 = (v5765 + extract<31:0>(v6004))
  t530 = -(v6208)
  t531 = (v6217 & 0x7fffff)
  t532 = (extract<31:0>(v6240) & extract<31:0>(v6004))
  t533 = (v6242 | extract<31:0>(v6206))
  t534 = (v6250 + v6083)
  t535 = (0x24065 + extract<31:0>(v6091))
  t536 = (v6267 + v6155)
  t537 = (v6276 - v6258)
  t538 = extract<63:56>(v6380)
  t539 = extract<55:48>(v6380)
  t540 = extract<47:40>(v6380)
  t541 = extract<39:32>(v6380)
  t542 = extract<31:24>(v6380)
  t543 = extract<23:16>(v6380)
  t544 = extract<15:8>(v6380)
  t545 = extract<63:56>(v6637)
  t546 = extract<55:48>(v6637)
  t547 = extract<47:40>(v6637)
  t548 = extract<39:32>(v6637)
  t549 = extract<31:24>(v6637)
  t550 = extract<23:16>(v6637)
  t551 = extract<15:8>(v6637)
  t552 = extract<63:56>(v6541)
  t553 = extract<55:48>(v6541)
  t554 = extract<47:40>(v6541)
  t555 = extract<39:32>(v6541)
  t556 = extract<31:24>(v6541)
  t557 = extract<23:16>(v6541)
  t558 = extract<15:8>(v6541)
  t559 = extract<63:56>(v6753)
  t560 = extract<55:48>(v6753)
  t561 = extract<47:40>(v6753)
  t562 = extract<39:32>(v6753)
  t563 = extract<31:24>(v6753)
  t564 = extract<23:16>(v6753)
  t565 = extract<15:8>(v6753)
  t566 = extract<63:56>(v6822)
  t567 = extract<55:48>(v6822)
  t568 = extract<47:40>(v6822)
  t569 = extract<39:32>(v6822)
  t570 = extract<31:24>(v6822)
  t571 = extract<23:16>(v6822)
  t572 = extract<15:8>(v6822)
  t573 = extract<63:56>(v7114)
  t574 = extract<55:48>(v7114)
  t575 = extract<47:40>(v7114)
  t576 = extract<39:32>(v7114)
  t577 = extract<31:24>(v7114)
  t578 = extract<23:16>(v7114)
  t579 = extract<15:8>(v7114)
  t580 = extract<63:56>(v7118)
  t581 = extract<55:48>(v7118)
  t582 = extract<47:40>(v7118)
  t583 = extract<39:32>(v7118)
  t584 = extract<31:24>(v7118)
  t585 = extract<23:16>(v7118)
  t586 = extract<15:8>(v7118)
  t587 = extract<63:56>(v7138)
  t588 = extract<55:48>(v7138)
  t589 = extract<47:40>(v7138)
  t590 = extract<39:32>(v7138)
  t591 = extract<31:24>(v7138)
  t592 = extract<23:16>(v7138)
  t593 = extract<15:8>(v7138)
  t594 = extract<63:56>(v7134)
  t595 = extract<55:48>(v7134)
  t596 = extract<47:40>(v7134)
  t597 = extract<39:32>(v7134)
  t598 = extract<31:24>(v7134)
  t599 = extract<23:16>(v7134)
  t600 = extract<15:8>(v7134)
  t601 = extract<63:56>(v7092)
  t602 = extract<55:48>(v7092)
  t603 = extract<47:40>(v7092)
  t604 = extract<39:32>(v7092)
  t605 = extract<31:24>(v7092)
  t606 = extract<23:16>(v7092)
  t607 = extract<15:8>(v7092)
  t608 = extract<63:56>(v7148)
  t609 = extract<55:48>(v7148)
  t610 = extract<47:40>(v7148)
  t611 = extract<39:32>(v7148)
  t612 = extract<31:24>(v7148)
  t613 = extract<23:16>(v7148)
  t614 = extract<15:8>(v7148)
  t615 = extract<63:56>(v7126)
  t616 = extract<55:48>(v7126)
  t617 = extract<47:40>(v7126)
  t618 = extract<39:32>(v7126)
  t619 = extract<31:24>(v7126)
  t620 = extract<23:16>(v7126)
  t621 = extract<15:8>(v7126)
  t622 = -(v7329)
  t623 = (v7329 - v7339)
  t624 = extract<63:56>(v7438)
  t625 = extract<55:48>(v7438)
  t626 = extract<47:40>(v7438)
  t627 = extract<39:32>(v7438)
  t628 = extract<31:24>(v7438)
  t629 = extract<23:16>(v7438)
  t630 = extract<15:8>(v7438)
  t631 = extract<63:56>(v7432)
  t632 = extract<55:48>(v7432)
  t633 = extract<47:40>(v7432)
  t634 = extract<39:32>(v7432)
  t635 = extract<31:24>(v7432)
  t636 = extract<23:16>(v7432)
  t637 = extract<15:8>(v7432)
  t638 = extract<63:56>(v7108)
  t639 = extract<55:48>(v7108)
  t640 = extract<47:40>(v7108)
  t641 = extract<39:32>(v7108)
  t642 = extract<31:24>(v7108)
  t643 = extract<23:16>(v7108)
  t644 = extract<15:8>(v7108)
  t645 = extract<63:56>(v7453)
  t646 = extract<55:48>(v7453)
  t647 = extract<47:40>(v7453)
  t648 = extract<39:32>(v7453)
  t649 = extract<31:24>(v7453)
  t650 = extract<23:16>(v7453)
  t651 = extract<15:8>(v7453)
  t652 = extract<63:56>(v7450)
  t653 = extract<55:48>(v7450)
  t654 = extract<47:40>(v7450)
  t655 = extract<39:32>(v7450)
  t656 = extract<31:24>(v7450)
  t657 = extract<23:16>(v7450)
  t658 = extract<15:8>(v7450)
  t659 = extract<63:56>(v7645)
  t660 = extract<55:48>(v7645)
  t661 = extract<47:40>(v7645)
  t662 = extract<39:32>(v7645)
  t663 = extract<31:24>(v7645)
  t664 = extract<23:16>(v7645)
  t665 = extract<15:8>(v7645)
  t666 = extract<63:56>(v7441)
  t667 = extract<55:48>(v7441)
  t668 = extract<47:40>(v7441)
  t669 = extract<39:32>(v7441)
  t670 = extract<31:24>(v7441)
  t671 = extract<23:16>(v7441)
  t672 = extract<15:8>(v7441)
  t673 = extract<63:56>(v7447)
  t674 = extract<55:48>(v7447)
  t675 = extract<47:40>(v7447)
  t676 = extract<39:32>(v7447)
  t677 = extract<31:24>(v7447)
  t678 = extract<23:16>(v7447)
  t679 = extract<15:8>(v7447)
  t680 = extract<63:56>(v7435)
  t681 = extract<55:48>(v7435)
  t682 = extract<47:40>(v7435)
  t683 = extract<39:32>(v7435)
  t684 = extract<31:24>(v7435)
  t685 = extract<23:16>(v7435)
  t686 = extract<15:8>(v7435)
  t687 = extract<63:56>(v8203)
  t688 = extract<55:48>(v8203)
  t689 = extract<47:40>(v8203)
  t690 = extract<39:32>(v8203)
  t691 = extract<31:24>(v8203)
  t692 = extract<23:16>(v8203)
  t693 = extract<15:8>(v8203)
  t694 = extract<63:56>(v8255)
  t695 = extract<55:48>(v8255)
  t696 = extract<47:40>(v8255)
  t697 = extract<39:32>(v8255)
  t698 = extract<31:24>(v8255)
  t699 = extract<23:16>(v8255)
  t700 = extract<15:8>(v8255)
  t701 = extract<63:56>(v8268)
  t702 = extract<55:48>(v8268)
  t703 = extract<47:40>(v8268)
  t704 = extract<39:32>(v8268)
  t705 = extract<31:24>(v8268)
  t706 = extract<23:16>(v8268)
  t707 = extract<15:8>(v8268)
  t708 = extract<63:56>(v8338)
  t709 = extract<55:48>(v8338)
  t710 = extract<47:40>(v8338)
  t711 = extract<39:32>(v8338)
  t712 = extract<31:24>(v8338)
  t713 = extract<23:16>(v8338)
  t714 = extract<15:8>(v8338)
  t715 = extract<63:56>(v8364)
  t716 = extract<55:48>(v8364)
  t717 = extract<47:40>(v8364)
  t718 = extract<39:32>(v8364)
  t719 = extract<31:24>(v8364)
  t720 = extract<23:16>(v8364)
  t721 = extract<15:8>(v8364)
  t722 = extract<63:56>(v8377)
  t723 = extract<55:48>(v8377)
  t724 = extract<47:40>(v8377)
  t725 = extract<39:32>(v8377)
  t726 = extract<31:24>(v8377)
  t727 = extract<23:16>(v8377)
  t728 = extract<15:8>(v8377)
  t729 = (extract<31:0>(v9572) & 0x1)
  t730 = extract<63:56>(v9575)
  t731 = extract<55:48>(v9575)
  t732 = extract<47:40>(v9575)
  t733 = extract<39:32>(v9575)
  t734 = extract<31:24>(v9574)
  t735 = extract<23:16>(v9574)
  t736 = extract<15:8>(v9574)
  t737 = extract<63:56>(v9702)
  t738 = extract<55:48>(v9702)
  t739 = extract<47:40>(v9702)
  t740 = extract<39:32>(v9702)
  t741 = extract<31:24>(v9702)
  t742 = extract<23:16>(v9702)
  t743 = extract<15:8>(v9702)
  t744 = extract<63:56>(v9925)
  t745 = extract<55:48>(v9925)
  t746 = extract<47:40>(v9925)
  t747 = extract<39:32>(v9925)
  t748 = extract<31:24>(v9925)
  t749 = extract<23:16>(v9925)
  t750 = extract<15:8>(v9925)
  t751 = extract<63:56>(v11042)
  t752 = extract<55:48>(v11042)
  t753 = extract<47:40>(v11042)
  t754 = extract<39:32>(v11042)
  t755 = extract<31:24>(v11042)
  t756 = extract<23:16>(v11042)
  t757 = extract<15:8>(v11042)
  t758 = extract<31:0>(v8203)
  t759 = extract<63:56>(v11050)
  t760 = extract<55:48>(v11050)
  t761 = extract<47:40>(v11050)
  t762 = extract<39:32>(v11050)
  t763 = extract<31:24>(v11050)
  t764 = extract<23:16>(v11050)
  t765 = extract<15:8>(v11050)
  t766 = extract<63:56>(v11228)
  t767 = extract<55:48>(v11228)
  t768 = extract<47:40>(v11228)
  t769 = extract<39:32>(v11228)
  t770 = extract<31:24>(v11228)
  t771 = extract<23:16>(v11228)
  t772 = extract<15:8>(v11228)
  t773 = extract<63:56>(v11264)
  t774 = extract<55:48>(v11264)
  t775 = extract<47:40>(v11264)
  t776 = extract<39:32>(v11264)
  t777 = extract<31:24>(v11264)
  t778 = extract<23:16>(v11264)
  t779 = extract<15:8>(v11264)
  t780 = extract<63:56>(v11448)
  t781 = extract<55:48>(v11448)
  t782 = extract<47:40>(v11448)
  t783 = extract<39:32>(v11448)
  t784 = extract<31:24>(v11448)
  t785 = extract<23:16>(v11448)
  t786 = extract<15:8>(v11448)
  t787 = extract<63:56>(v11504)
  t788 = extract<55:48>(v11504)
  t789 = extract<47:40>(v11504)
  t790 = extract<39:32>(v11504)
  t791 = extract<31:24>(v11504)
  t792 = extract<23:16>(v11504)
  t793 = extract<15:8>(v11504)
  t794 = extract<63:56>(v11720)
  t795 = extract<55:48>(v11720)
  t796 = extract<47:40>(v11720)
  t797 = extract<39:32>(v11720)
  t798 = extract<31:24>(v11720)
  t799 = extract<23:16>(v11720)
  t800 = extract<15:8>(v11720)
  t801 = extract<63:56>(v11825)
  t802 = extract<55:48>(v11825)
  t803 = extract<47:40>(v11825)
  t804 = extract<39:32>(v11825)
  t805 = extract<31:24>(v11825)
  t806 = extract<23:16>(v11825)
  t807 = extract<15:8>(v11825)
  t808 = extract<63:56>(v11868)
  t809 = extract<55:48>(v11868)
  t810 = extract<47:40>(v11868)
  t811 = extract<39:32>(v11868)
  t812 = extract<31:24>(v11868)
  t813 = extract<23:16>(v11868)
  t814 = extract<15:8>(v11868)
  t815 = extract<63:56>(v12152)
  t816 = extract<55:48>(v12152)
  t817 = extract<47:40>(v12152)
  t818 = extract<39:32>(v12152)
  t819 = extract<31:24>(v12152)
  t820 = extract<23:16>(v12152)
  t821 = extract<15:8>(v12152)
  t822 = extract<63:56>(v12442)
  t823 = extract<55:48>(v12442)
  t824 = extract<47:40>(v12442)
  t825 = extract<39:32>(v12442)
  t826 = extract<31:24>(v12442)
  t827 = extract<23:16>(v12442)
  t828 = extract<15:8>(v12442)
  t829 = extract<63:56>(v12446)
  t830 = extract<55:48>(v12446)
  t831 = extract<47:40>(v12446)
  t832 = extract<39:32>(v12446)
  t833 = extract<31:24>(v12446)
  t834 = extract<23:16>(v12446)
  t835 = extract<15:8>(v12446)
  t836 = extract<63:56>(v12466)
  t837 = extract<55:48>(v12466)
  t838 = extract<47:40>(v12466)
  t839 = extract<39:32>(v12466)
  t840 = extract<31:24>(v12466)
  t841 = extract<23:16>(v12466)
  t842 = extract<15:8>(v12466)
  t843 = extract<63:56>(v12462)
  t844 = extract<55:48>(v12462)
  t845 = extract<47:40>(v12462)
  t846 = extract<39:32>(v12462)
  t847 = extract<31:24>(v12462)
  t848 = extract<23:16>(v12462)
  t849 = extract<15:8>(v12462)
  t850 = extract<63:56>(v12420)
  t851 = extract<55:48>(v12420)
  t852 = extract<47:40>(v12420)
  t853 = extract<39:32>(v12420)
  t854 = extract<31:24>(v12420)
  t855 = extract<23:16>(v12420)
  t856 = extract<15:8>(v12420)
  t857 = extract<63:56>(v12476)
  t858 = extract<55:48>(v12476)
  t859 = extract<47:40>(v12476)
  t860 = extract<39:32>(v12476)
  t861 = extract<31:24>(v12476)
  t862 = extract<23:16>(v12476)
  t863 = extract<15:8>(v12476)
  t864 = extract<63:56>(v12454)
  t865 = extract<55:48>(v12454)
  t866 = extract<47:40>(v12454)
  t867 = extract<39:32>(v12454)
  t868 = extract<31:24>(v12454)
  t869 = extract<23:16>(v12454)
  t870 = extract<15:8>(v12454)
  t871 = extract<63:56>(v12436)
  t872 = extract<55:48>(v12436)
  t873 = extract<47:40>(v12436)
  t874 = extract<39:32>(v12436)
  t875 = extract<31:24>(v12436)
  t876 = extract<23:16>(v12436)
  t877 = extract<15:8>(v12436)
  t878 = extract<7:0>(v12692)
  t879 = (0x2 * extract<7:0>(v12692))
  t880 = (0x3 * extract<7:0>(v12692))
  t881 = (0x4 * extract<7:0>(v12692))
  t882 = (0x5 * extract<7:0>(v12692))
  t883 = (0x6 * extract<7:0>(v12692))
  t884 = (0x7 * extract<7:0>(v12692))
  t885 = (0x8 * extract<7:0>(v12692))
  t886 = (0x9 * extract<7:0>(v12692))
  t887 = (0xa * extract<7:0>(v12692))
  t888 = (0xb * extract<7:0>(v12692))
  t889 = (0xc * extract<7:0>(v12692))
  t890 = (0xd * extract<7:0>(v12692))
  t891 = (0xe * extract<7:0>(v12692))
  t892 = (0xf * extract<7:0>(v12692))
  t893 = (0x10 * extract<7:0>(v12692))
  t894 = (0x11 * extract<7:0>(v12692))
  t895 = (0x12 * extract<7:0>(v12692))
  t896 = (0x13 * extract<7:0>(v12692))
  t897 = (0x14 * extract<7:0>(v12692))
  t898 = (0x15 * extract<7:0>(v12692))
  t899 = (0x16 * extract<7:0>(v12692))
  t900 = (0x17 * extract<7:0>(v12692))
  t901 = (0x18 * extract<7:0>(v12692))
  t902 = (0x19 * extract<7:0>(v12692))
  t903 = (0x1a * extract<7:0>(v12692))
  t904 = (0x1b * extract<7:0>(v12692))
  t905 = (0x1c * extract<7:0>(v12692))
  t906 = (0x1d * extract<7:0>(v12692))
  t907 = (0x1e * extract<7:0>(v12692))
  t908 = (0x1f * extract<7:0>(v12692))
  t909 = (0x20 * extract<7:0>(v12692))
  t910 = (0x21 * extract<7:0>(v12692))
  t911 = (0x22 * extract<7:0>(v12692))
  t912 = (0x23 * extract<7:0>(v12692))
  t913 = (0x24 * extract<7:0>(v12692))
  t914 = (0x25 * extract<7:0>(v12692))
  t915 = (0x26 * extract<7:0>(v12692))
  t916 = (0x27 * extract<7:0>(v12692))
  t917 = (0x28 * extract<7:0>(v12692))
  t918 = (0x29 * extract<7:0>(v12692))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811d2e7e: mov rax, qword ptr [r12]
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
    r15 = v4146;

    // 0x18059389b: sub r14, r15
    r14 = t66;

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
    rax = t67;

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
    rcx = t68;

    // 0x1805939f7: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3834;

    // 0x1805939fb: sub rcx, rsi
    rcx = t69;

    // 0x1805939fe: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4103;

    // 0x180593a02: sub rcx, rdi
    rcx = v5276;

    // 0x180593a05: sub rcx, r12
    rcx = v5286;

    // 0x180593a08: sub rcx, rax
    rcx = v5294;

    // 0x180593a15: add rdx, rcx
    rdx = t70;

    // 0x180593a18: mov rcx, r9
    rcx = v5264;

    // 0x180593a1b: add rcx, qword ptr [rbp - 0xa0]
    rcx = t71;

    // 0x180593a22: add rcx, rsi
    rcx = t72;

    // 0x180593a25: add rcx, rdi
    rcx = v5330;

    // 0x180593a28: add rcx, r12
    rcx = v5338;

    // 0x180593a2b: add rcx, rax
    rcx = v5346;

    // 0x180593a38: add rax, rcx
    rax = t73;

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
    rax = t74;

    // 0x180593a64: or al, dl
    rax = t74;

    // 0x180593a66: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3955;

    // 0x180593a75: or r9, rbx
    r9 = v4842;

    // 0x180593a7f: or rcx, r9
    rcx = v5463;

    // 0x180593a86: mov rax, rsi
    rax = v5408;

    // 0x180593a8d: add rax, r14
    rax = v4947;

    // 0x180593a9e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2794;

    // 0x180593aa5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2792;

    // 0x180593aa9: mov r8, qword ptr [rbp - 0x60]
    r8 = v3347;

    // 0x180593aad: sub rcx, r8
    rcx = t75;

    // 0x180593ab0: add rcx, rax
    rcx = t76;

    // 0x180593abd: add rbx, rcx
    rbx = t77;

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
    rdx = t78;

    // 0x180593b55: add edx, edx
    rdx = t79;

    // 0x180593b57: lea r10d, [rcx + r15]
    r10 = t80;

    // 0x180593b5b: mov eax, r10d
    rax = t80;

    // 0x180593b5e: sub r10d, edx
    r10 = t81;

    // 0x180593b61: mov rdx, r15
    rdx = v5714;

    // 0x180593b64: shr rdx, 0x16
    rdx = t82;

    // 0x180593b68: mov rsi, rcx
    rsi = v5704;

    // 0x180593b6f: and edx, esi
    rdx = t83;

    // 0x180593b71: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3567;

    // 0x180593b78: or rsi, qword ptr [rbp - 0x90]
    rsi = v3265;

    // 0x180593b83: imul rbx, rsi
    rbx = t84;

    // 0x180593b8b: mov rsi, r8
    rsi = v5539;

    // 0x180593b8e: add rsi, rbx
    rsi = t85;

    // 0x180593b91: mov r8, qword ptr [rbp - 0x80]
    r8 = v3979;

    // 0x180593b95: or r8, qword ptr [rbp - 0x88]
    r8 = v3806;

    // 0x180593ba0: xor r9, r15
    r9 = t86;

    // 0x180593ba3: sub r9, rsi
    r9 = t87;

    // 0x180593ba6: imul r9, r8
    r9 = v5845;

    // 0x180593baa: add rsi, r9
    rsi = t88;

    // 0x180593bad: sub r11, rsi
    r11 = t89;

    // 0x180593bb8: add rsi, r11
    rsi = v5857;

    // 0x180593bca: and eax, r8d
    rax = t90;

    // 0x180593bcd: and r10d, r8d
    r10 = t91;

    // 0x180593bd0: mov rsi, r15
    rsi = v5714;

    // 0x180593bd3: shr rsi, 0x17
    rsi = t92;

    // 0x180593bd7: mov rdi, rcx
    rdi = v5704;

    // 0x180593bea: add edi, esi
    rdi = t93;

    // 0x180593bf1: seta r13b
    r13 = t94;

    // 0x180593bfb: seta r8b
    r8 = t95;

    // 0x180593bff: add edi, r13d
    rdi = t96;

    // 0x180593c02: mov ebx, edi
    rbx = t96;

    // 0x180593c04: and ebx, r12d
    rbx = t97;

    // 0x180593c07: sub edi, edx
    rdi = t98;

    // 0x180593c09: sub edi, r8d
    rdi = t99;

    // 0x180593c0c: and r12d, edi
    r12 = t100;

    // 0x180593c0f: shl rdi, 0x17
    rdi = t101;

    // 0x180593c13: or r10, rdi
    r10 = t102;

    // 0x180593c16: mov rdi, r15
    rdi = v5714;

    // 0x180593c19: shr rdi, 0x2d
    rdi = t103;

    // 0x180593c1d: mov rax, rcx
    rax = v5704;

    // 0x180593c24: and edi, ecx
    rdi = t104;

    // 0x180593c26: shr r15, 0x2e
    r15 = t105;

    // 0x180593c33: seta cl
    rcx = t106;

    // 0x180593c36: add esi, r13d
    rsi = t107;

    // 0x180593c42: sete r11b
    r11 = t108;

    // 0x180593c46: and r11d, r13d
    r11 = t109;

    // 0x180593c49: or r11d, ecx
    r11 = t110;

    // 0x180593c51: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3049;

    // 0x180593c58: mov r14, qword ptr [rbp - 0x30]
    r14 = v5387;

    // 0x180593c60: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5507;

    // 0x180593c69: seta cl
    rcx = t111;

    // 0x180593c6c: add edx, r8d
    rdx = t112;

    // 0x180593c6f: neg edx
    rdx = t113;

    // 0x180593c79: sete sil
    rsi = t114;

    // 0x180593c7d: and esi, r8d
    rsi = t115;

    // 0x180593c80: or esi, ecx
    rsi = t116;

    // 0x180593c82: add esi, edi
    rsi = t117;

    // 0x180593c84: add eax, r15d
    rax = t118;

    // 0x180593c87: add eax, r11d
    rax = t119;

    // 0x180593c8a: sub eax, esi
    rax = t120;

    // 0x180593c96: and r10, rcx
    r10 = t121;

    // 0x180593c99: shl rax, 0x2e
    rax = t122;

    // 0x180593c9d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5888;

    // 0x180593ca1: sub r10, rcx
    r10 = t123;

    // 0x180593ca4: add r10, rax
    r10 = t124;

    // 0x180593ca7: add r9, qword ptr [rbp - 0x28]
    r9 = t125;

    // 0x180593cab: add r9, qword ptr [rbp - 0x20]
    r9 = v6328;

    // 0x180593caf: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4842;

    // 0x180593cba: add rcx, r10
    rcx = v6310;

    // 0x180593cbd: add r9, r10
    r9 = v6336;

    // 0x180593cc0: neg r9
    r9 = t126;

    // 0x180593cc3: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5191;

    // 0x180593cce: add r9, rcx
    r9 = v6350;

    // 0x180593ce0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2794;

    // 0x180593cf4: mov r9, qword ptr [rbp - 0x78]
    r9 = v3412;

    // 0x180593cf8: xor rax, r9
    rax = t127;

    // 0x180593cfb: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3360;

    // 0x180593d02: sub rax, rsi
    rax = t128;

    // 0x180593d05: imul rax, qword ptr [rbp - 0x38]
    rax = t129;

    // 0x180593d24: xor rcx, r9
    rcx = t130;

    // 0x180593d2d: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3425;

    // 0x180593d34: sub rdi, rcx
    rdi = t131;

    // 0x180593d3d: or rdx, r10
    rdx = v6490;

    // 0x180593d40: mov r9, r8
    r9 = v6344;

    // 0x180593d43: or rdx, r8
    rdx = v6497;

    // 0x180593d46: imul rdx, rdi
    rdx = v6480;

    // 0x180593d4a: add rsi, rax
    rsi = t132;

    // 0x180593d4d: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3373;

    // 0x180593d54: sub rdi, rsi
    rdi = t133;

    // 0x180593d57: mov r8, qword ptr [rbp - 0x48]
    r8 = v5820;

    // 0x180593d5b: imul r8, rdi
    r8 = v6527;

    // 0x180593d5f: add rdx, rcx
    rdx = t134;

    // 0x180593d62: sub rcx, rsi
    rcx = t135;

    // 0x180593d65: sub rcx, r8
    rcx = t136;

    // 0x180593d68: mov r11, r8
    r11 = v6537;

    // 0x180593d6b: mov r8, qword ptr [rbp - 0x70]
    r8 = v4164;

    // 0x180593d73: add rcx, r11
    rcx = v6565;

    // 0x180593d76: add rsi, rcx
    rsi = t137;

    // 0x180593d79: sub rdi, rcx
    rdi = t138;

    // 0x180593d7c: add rcx, rax
    rcx = t139;

    // 0x180593d83: add rsi, rdi
    rsi = v6581;

    // 0x180593d86: add rcx, rdi
    rcx = v6597;

    // 0x180593d89: neg rcx
    rcx = t140;

    // 0x180593d90: add rcx, rsi
    rcx = v6609;

    // 0x180593d9b: mov rax, qword ptr [rbp - 0xf8]
    rax = v3399;

    // 0x180593da2: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3386;

    // 0x180593da9: sub rcx, rax
    rcx = t141;

    // 0x180593db1: add rcx, rax
    rcx = v6656;

    // 0x180593dbc: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3913;

    // 0x180593dc3: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5463;

    // 0x180593dcb: add rcx, rax
    rcx = v6656;

    // 0x180593dde: mov rax, qword ptr [rbp - 0x108]
    rax = v3440;

    // 0x180593de5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3926;

    // 0x180593dec: sub rcx, rax
    rcx = t142;

    // 0x180593df3: add rcx, rax
    rcx = v6737;

    // 0x180593e08: add rax, qword ptr [rbp - 0xe8]
    rax = t143;

    // 0x180593e0f: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3265;

    // 0x180593e16: imul rax, rsi
    rax = t144;

    // 0x180593e1a: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3321;

    // 0x180593e21: add rax, rdi
    rax = t145;

    // 0x180593e2e: sub rcx, rax
    rcx = t146;

    // 0x180593e3b: add rdx, rax
    rdx = t147;

    // 0x180593e42: add rdx, rcx
    rdx = v6810;

    // 0x180593e70: imul rcx, rsi
    rcx = t148;

    // 0x180593e7e: add rax, rcx
    rax = t149;

    // 0x180593e89: sub rcx, rax
    rcx = v6872;

    // 0x180593e96: add rdx, rcx
    rdx = t150;

    // 0x180593e99: imul rdx, qword ptr [rbp - 0x88]
    rdx = v6900;

    // 0x180593ea1: sub rcx, rdx
    rcx = t151;

    // 0x180593eae: add rsi, rcx
    rsi = t152;

    // 0x180593eb6: sub rcx, rsi
    rcx = v6912;

    // 0x180593ec3: add rdi, rcx
    rdi = t153;

    // 0x180593eca: sub rcx, rdi
    rcx = v6934;

    // 0x180593ed7: add r8, rcx
    r8 = t154;

    // 0x180593ede: sub rcx, r8
    rcx = v6956;

    // 0x180593eeb: add r9, rcx
    r9 = t155;

    // 0x180593ef2: add rax, qword ptr [rbp - 0x110]
    rax = v3302;

    // 0x180593ef9: add rax, rdx
    rax = t156;

    // 0x180593efc: add rax, rsi
    rax = v7008;

    // 0x180593eff: add rax, rdi
    rax = v7016;

    // 0x180593f02: add rax, r8
    rax = v7024;

    // 0x180593f05: add rax, r9
    rax = v7032;

    // 0x180593f08: add rax, r14
    rax = t157;

    // 0x180593f15: add rcx, rax
    rcx = t158;

    // 0x180593f1f: pop rbp
    rbp = v2057;

    // 0x1803e1b31: mov rsp, r12
    rsp = v6178;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6193;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6380;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6637;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6672;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6707;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6541;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6753;

    // 0x180002790: mov rbx, r8
    rbx = v7098;

    // 0x180002793: mov rdi, rcx
    rdi = v7106;

    // 0x1800027a0: mov r8, rcx
    r8 = v7106;

    // 0x1800027a3: imul r8, rax
    r8 = t159;

    // 0x1800027a7: mov r13, r8
    r13 = v7282;

    // 0x1800027aa: shr r13, 0x20
    r13 = t160;

    // 0x1800027ae: mov rcx, r8
    rcx = v7282;

    // 0x1800027b1: shr rcx, 0x3c
    rcx = t161;

    // 0x1800027b5: shr r13, cl
    r13 = t162;

    // 0x1800027b8: xor r13, r8
    r13 = t163;

    // 0x1800027bb: imul r13, rax
    r13 = t164;

    // 0x1800027bf: xor r13, rdi
    r13 = t165;

    // 0x1800027c2: mov rbp, qword ptr [r9 + 0x18]
    rbp = t166;

    // 0x1800027d0: imul rax, r13
    rax = t167;

    // 0x1800027de: xor r15, rax
    r15 = t168;

    // 0x180002965: mov rdi, r9
    rdi = v7120;

    // 0x180002974: mov rcx, rdi
    rcx = v7355;

    // 0x180002977: mov r8, rbx
    r8 = v7274;

    // 0x180291f30: mov rax, rcx
    rax = v7377;

    // 0x180002987: pop rbx
    rbx = v7126;

    // 0x180002988: pop rbp
    rbp = v7148;

    // 0x180002989: pop rdi
    rdi = v7092;

    // 0x18000298a: pop rsi
    rsi = v7134;

    // 0x18000298b: pop r12
    r12 = v7128;

    // 0x18000298d: pop r13
    r13 = v7138;

    // 0x18000298f: pop r14
    r14 = v7118;

    // 0x180002991: pop r15
    r15 = v7114;

    // 0x180390143: pop rax
    rax = v7393;

    // 0x18039025e: pop rbx
    rbx = v7432;

    // 0x18039025f: pop rax
    rax = v7521;

    // 0x1803901b4: pop rax
    rax = v7648;

    // 0x180d6ed7e: mov rax, qword ptr [r12]
    rax = v8075;

    // 0x18087c180: mov rbp, rsp
    rbp = v8168;

    // 0x18087c18a: mov rax, qword ptr [r12]
    rax = v8108;

    // 0x18087c192: mov rax, qword ptr [r12 + 8]
    rax = v7438;

    // 0x18087c19b: mov rax, qword ptr [r12 + 0x38]
    rax = v7379;

    // 0x18087c1a4: mov rax, qword ptr [r12 + 0x50]
    rax = v7632;

    // 0x18087c1b0: mov rax, qword ptr [r12 + 0x78]
    rax = v7377;

    // 0x18087c1b9: mov rax, qword ptr [r12 + 0x80]
    rax = v7108;

    // 0x18087c1c8: mov rax, qword ptr [r12 + 0xa0]
    rax = v7453;

    // 0x18087c1e0: mov r15, qword ptr [r12 + 0x198]
    r15 = v8129;

    // 0x18087c20d: mov rax, qword ptr [r12 + 0x178]
    rax = v7435;

    // 0x18087c21c: sub rax, r11
    rax = t169;

    // 0x18087c223: mov r8, qword ptr [r12 + 0xc0]
    r8 = v7796;

    // 0x18087c22b: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v7409;

    // 0x18087c233: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v7645;

    // 0x18087c23f: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v7444;

    // 0x18087c24e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v7441;

    // 0x18087c25d: mov rcx, qword ptr [r12 + 0x138]
    rcx = v7447;

    // 0x18087c26c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7809;

    // 0x18087c284: mov rdx, rcx
    rdx = v8403;

    // 0x18087c287: mov r9, rcx
    r9 = v8403;

    // 0x18087c29f: mov rdi, rdx
    rdi = v8453;

    // 0x18087c2a6: or rax, rdi
    rax = v8407;

    // 0x18087c2a9: mov rdi, r9
    rdi = v8416;

    // 0x18087c2d5: add r10, rax
    r10 = v8528;

    // 0x18087c2ef: mov rcx, r8
    rcx = v8334;

    // 0x18087c36f: mov rdi, rsi
    rdi = v8336;

    // 0x18087c379: mov rcx, rdi
    rcx = v8709;

    // 0x18087c380: mov rax, rdi
    rax = v8709;

    // 0x18087c394: mov r11, rsi
    r11 = v8336;

    // 0x18087c39e: mov rcx, r11
    rcx = v8749;

    // 0x18087c3a5: mov r14, r11
    r14 = v8749;

    // 0x18087c3d7: mov rdi, rsi
    rdi = v8336;

    // 0x18087c3e1: mov rcx, rdi
    rcx = v8828;

    // 0x18087c3e8: mov r11, rdi
    r11 = v8828;

    // 0x18087c413: mov rdi, rsi
    rdi = v8336;

    // 0x18087c424: mov rcx, rdi
    rcx = v8906;

    // 0x18087c42b: mov r11, rdi
    r11 = v8906;

    // 0x18087c464: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8576;

    // 0x18087c476: mov r11, rdi
    r11 = v9021;

    // 0x18087c4a9: mov rdx, qword ptr [rbp - 8]
    rdx = v8649;

    // 0x18087c4e2: mov r12, rsi
    r12 = v8336;

    // 0x18087c4ec: mov rcx, r12
    rcx = v9162;

    // 0x18087c4f3: mov r13, r12
    r13 = v9162;

    // 0x18087c540: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8203;

    // 0x18087c544: mov r12, rsi
    r12 = v9260;

    // 0x18087c547: xor r12, rbx
    r12 = t170;

    // 0x18087c54a: imul r12, rbx
    r12 = t171;

    // 0x18087c54e: mov rcx, r12
    rcx = v9271;

    // 0x18087c551: shr rcx, 0x3c
    rcx = t172;

    // 0x18087c555: mov r14, r12
    r14 = v9271;

    // 0x18087c558: shr r14, 0x20
    r14 = t173;

    // 0x18087c55c: shr r14, cl
    r14 = t174;

    // 0x18087c55f: xor r14, r12
    r14 = t175;

    // 0x18087c562: imul r14, rbx
    r14 = t176;

    // 0x18087c566: mov rbx, rsi
    rbx = v9260;

    // 0x18087c573: xor rbx, r12
    rbx = t177;

    // 0x18087c576: imul rbx, r12
    rbx = t178;

    // 0x18087c57a: mov rcx, rbx
    rcx = v9322;

    // 0x18087c57d: shr rcx, 0x3c
    rcx = t179;

    // 0x18087c581: mov r13, rbx
    r13 = v9322;

    // 0x18087c584: shr r13, 0x20
    r13 = t180;

    // 0x18087c588: shr r13, cl
    r13 = t181;

    // 0x18087c58b: xor r13, rbx
    r13 = t182;

    // 0x18087c58e: imul r13, r12
    r13 = t183;

    // 0x18087c592: xor r13, r14
    r13 = t184;

    // 0x18087c59f: xor rbx, r13
    rbx = t185;

    // 0x18087c5a2: mov r13, rsi
    r13 = v9260;

    // 0x18087c5af: xor r13, rax
    r13 = t186;

    // 0x18087c5b2: imul r13, rax
    r13 = t187;

    // 0x18087c5b6: mov rcx, r13
    rcx = v9389;

    // 0x18087c5b9: shr rcx, 0x3c
    rcx = t188;

    // 0x18087c5bd: mov r12, r13
    r12 = v9389;

    // 0x18087c5c0: shr r12, 0x20
    r12 = t189;

    // 0x18087c5c4: shr r12, cl
    r12 = t190;

    // 0x18087c5c7: xor r12, r13
    r12 = t191;

    // 0x18087c5ca: imul r12, rax
    r12 = t192;

    // 0x18087c5ce: xor r12, r14
    r12 = t193;

    // 0x18087c5d1: mov rdx, rsi
    rdx = v9260;

    // 0x18087c5de: xor rdx, r13
    rdx = t194;

    // 0x18087c5e1: imul rdx, r13
    rdx = t195;

    // 0x18087c5e5: mov rcx, rdx
    rcx = v9447;

    // 0x18087c5e8: shr rcx, 0x3c
    rcx = t196;

    // 0x18087c5ec: mov rax, rdx
    rax = v9447;

    // 0x18087c5ef: shr rax, 0x20
    rax = t197;

    // 0x18087c5f3: shr rax, cl
    rax = t198;

    // 0x18087c600: xor rcx, r12
    rcx = t199;

    // 0x18087c603: or rcx, rbx
    rcx = t200;

    // 0x18087c606: xor rax, rdx
    rax = t201;

    // 0x18087c609: imul rax, r13
    rax = t202;

    // 0x18087c60d: xor rax, r14
    rax = t203;

    // 0x18087c61a: xor rdx, rax
    rdx = t204;

    // 0x18087c637: sub rbx, r9
    rbx = v9541;

    // 0x18087c641: imul rbx, rax
    rbx = v9551;

    // 0x18087c645: or rdx, rcx
    rdx = t205;

    // 0x18087c64d: sete al
    rax = t206;

    // 0x18087c650: and eax, r8d
    rax = t207;

    // 0x18087c653: mov rdi, rax
    rdi = v9575;

    // 0x18087c65a: mov rax, rsi
    rax = v9260;

    // 0x18087c667: xor rax, rdx
    rax = t208;

    // 0x18087c66a: imul rax, rdx
    rax = t209;

    // 0x18087c66e: mov rcx, rax
    rcx = v9606;

    // 0x18087c671: shr rcx, 0x3c
    rcx = t210;

    // 0x18087c675: mov rsi, rax
    rsi = v9606;

    // 0x18087c678: shr rsi, 0x20
    rsi = t211;

    // 0x18087c67c: shr rsi, cl
    rsi = t212;

    // 0x18087c67f: xor rsi, rax
    rsi = t213;

    // 0x18087c682: imul rsi, rdx
    rsi = t214;

    // 0x18087c686: xor rsi, r14
    rsi = t215;

    // 0x18087c689: mov rax, qword ptr [rbp - 0x58]
    rax = v8190;

    // 0x18087c68d: add rax, r9
    rax = v9653;

    // 0x18087c697: add r9, rbx
    r9 = v9559;

    // 0x18087c69a: sub rsi, r9
    rsi = t216;

    // 0x18087c69d: mov r10, r9
    r10 = v9674;

    // 0x18087c6aa: add r9, rsi
    r9 = t217;

    // 0x18087c6ad: imul r9, rdi
    r9 = t218;

    // 0x18087c6c5: seta r14b
    r14 = t219;

    // 0x18087c6d3: mov r8, qword ptr [rbp - 0x50]
    r8 = v8390;

    // 0x18087c6d7: mov r13, r8
    r13 = v9731;

    // 0x18087c6e1: mov rcx, r13
    rcx = v9742;

    // 0x18087c6e8: mov rdx, r13
    rdx = v9742;

    // 0x18087c6fc: mov rax, r8
    rax = v9731;

    // 0x18087c706: mov rcx, rax
    rcx = v9782;

    // 0x18087c70d: mov rsi, rax
    rsi = v9782;

    // 0x18087c73f: mov rsi, r8
    rsi = v9731;

    // 0x18087c749: mov rcx, rsi
    rcx = v9860;

    // 0x18087c750: mov rdi, rsi
    rdi = v9860;

    // 0x18087c777: add r10, r9
    r10 = t220;

    // 0x18087c788: sub r13, r10
    r13 = t221;

    // 0x18087c7a3: mov rax, qword ptr [rbp - 0x28]
    rax = v8973;

    // 0x18087c7af: mov r10, r11
    r10 = v9025;

    // 0x18087c7b7: mov rax, qword ptr [rbp - 0x98]
    rax = v9064;

    // 0x18087c7be: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9027;

    // 0x18087c7c6: sete r9b
    r9 = t222;

    // 0x18087c7d4: mov rsi, r8
    rsi = v9731;

    // 0x18087c7de: mov rcx, rsi
    rcx = v10037;

    // 0x18087c7e5: mov rdi, rsi
    rdi = v10037;

    // 0x18087c7ef: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8679;

    // 0x18087c7f6: mov r11, qword ptr [rbp - 8]
    r11 = v9085;

    // 0x18087c80d: and r9b, r14b
    r9 = t222;

    // 0x18087c82e: mov r9, rcx
    r9 = v10129;

    // 0x18087c846: mov rcx, r8
    rcx = v10158;

    // 0x18087c84d: mov rdi, r8
    rdi = v10158;

    // 0x18087c865: mov rax, rdi
    rax = v10198;

    // 0x18087c868: mov r8, qword ptr [rbp - 0x20]
    r8 = v9925;

    // 0x18087c86c: sub rax, r8
    rax = t223;

    // 0x18087c86f: sub rax, r13
    rax = v10220;

    // 0x18087c87c: add rdx, rax
    rdx = t224;

    // 0x18087c889: mov r14, qword ptr [rbp - 0xf8]
    r14 = v8403;

    // 0x18087c890: mov rdi, r14
    rdi = v10248;

    // 0x18087c893: xor rdi, rsi
    rdi = v10246;

    // 0x18087c89a: mov rcx, rdi
    rcx = v10259;

    // 0x18087c8a1: mov rax, rdi
    rax = v10259;

    // 0x18087c8be: add rcx, r8
    rcx = v10218;

    // 0x18087c8cb: sub r10, rcx
    r10 = t225;

    // 0x18087c8df: mov rdi, r14
    rdi = v10248;

    // 0x18087c8e2: xor rdi, rsi
    rdi = v10345;

    // 0x18087c8e9: mov rcx, rdi
    rcx = v10356;

    // 0x18087c8f0: mov r9, rdi
    r9 = v10356;

    // 0x18087c91b: mov r9, r14
    r9 = v10248;

    // 0x18087c91e: xor r9, rsi
    r9 = v10412;

    // 0x18087c925: mov rcx, r9
    rcx = v10423;

    // 0x18087c92c: mov r11, r9
    r11 = v10423;

    // 0x18087c950: mov r9, qword ptr [rbp - 0x30]
    r9 = v8316;

    // 0x18087c977: mov r9, r14
    r9 = v10248;

    // 0x18087c97a: xor r9, rdi
    r9 = v10523;

    // 0x18087c981: mov rcx, r9
    rcx = v10534;

    // 0x18087c988: mov r11, r9
    r11 = v10534;

    // 0x18087c9b8: mov r11, rdi
    r11 = v10597;

    // 0x18087ca70: or rdi, r11
    rdi = v10788;

    // 0x18087ca77: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8390;

    // 0x18087ca7b: mov rsi, r14
    rsi = v10248;

    // 0x18087ca7e: sub rcx, r14
    rcx = v10813;

    // 0x18087ca81: imul rcx, rdi
    rcx = v10817;

    // 0x18087ca85: add rcx, r14
    rcx = v10825;

    // 0x18087ca96: xor rsi, rdi
    rsi = v10848;

    // 0x18087ca9d: mov rcx, rsi
    rcx = v10857;

    // 0x18087caa4: mov r9, rsi
    r9 = v10857;

    // 0x18087caab: shr r9, cl
    r9 = v10872;

    // 0x18087cab8: mov rax, qword ptr [rbp - 0x58]
    rax = v8190;

    // 0x18087cad3: sub r9, qword ptr [rbp - 0x20]
    r9 = t226;

    // 0x18087cad7: sub r9, r13
    r9 = v10943;

    // 0x18087cada: sub r9, qword ptr [rbp - 0xf0]
    r9 = v10951;

    // 0x18087cae1: sub r9, r10
    r9 = v10959;

    // 0x18087caee: add rax, r9
    rax = t227;

    // 0x18087caf8: add rbx, qword ptr [rbp - 0x100]
    rbx = t228;

    // 0x18087caff: add rbx, qword ptr [rbp - 0x60]
    rbx = v10993;

    // 0x18087cb03: add rbx, r10
    rbx = v11001;

    // 0x18087cb10: add rcx, rbx
    rcx = t229;

    // 0x18087cb1e: add rcx, rax
    rcx = v11019;

    // 0x18087cb21: mov r9, rcx
    r9 = v11042;

    // 0x18087cb35: mov r10d, dword ptr [rbp - 0x40]
    r10 = t230;

    // 0x18087cb39: mov r8, qword ptr [rbp - 0xa0]
    r8 = v8364;

    // 0x18087cb40: xor rcx, r8
    rcx = t231;

    // 0x18087cb43: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8216;

    // 0x18087cb47: sub rcx, rdx
    rcx = v11078;

    // 0x18087cb4a: mov rax, qword ptr [rbp - 0x48]
    rax = v9575;

    // 0x18087cb4e: mov r13, qword ptr [rbp - 0x110]
    r13 = v9528;

    // 0x18087cb55: or rax, r13
    rax = t232;

    // 0x18087cb58: imul rcx, rax
    rcx = t233;

    // 0x18087cb5c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8576;

    // 0x18087cb60: sub rdi, rdx
    rdi = v11110;

    // 0x18087cb63: add rdx, rcx
    rdx = v11106;

    // 0x18087cb66: mov r14, qword ptr [rbp - 0x38]
    r14 = v10129;

    // 0x18087cb6a: mov rbx, qword ptr [rbp - 0x108]
    rbx = v9954;

    // 0x18087cb71: or r14, rbx
    r14 = v11130;

    // 0x18087cb78: mov rsi, r10
    rsi = v11074;

    // 0x18087cb7b: sub rsi, rdx
    rsi = t234;

    // 0x18087cb82: add rdx, rsi
    rdx = v11120;

    // 0x18087cb85: sub rdi, rcx
    rdi = t235;

    // 0x18087cb88: sub rdi, rsi
    rdi = v11172;

    // 0x18087cb8b: add rsi, rcx
    rsi = v11106;

    // 0x18087cb93: add rdx, rdi
    rdx = v11164;

    // 0x18087cb96: add rsi, rdi
    rsi = v11188;

    // 0x18087cb99: neg rsi
    rsi = t236;

    // 0x18087cba0: add rsi, rdx
    rsi = v11200;

    // 0x18087cba3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8071;

    // 0x18087cbbb: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8338;

    // 0x18087cbbf: add rdx, rcx
    rdx = t237;

    // 0x18087cbc6: mov r11, qword ptr [rbp - 0x80]
    r11 = v8242;

    // 0x18087cbca: sub rcx, r11
    rcx = t238;

    // 0x18087cbcd: add rcx, qword ptr [rbp - 0xe8]
    rcx = t239;

    // 0x18087cbde: add rdi, rcx
    rdi = t240;

    // 0x18087cbf2: imul rdi, rax
    rdi = t241;

    // 0x18087cbf6: add r11, rdi
    r11 = t242;

    // 0x18087cbf9: mov rcx, qword ptr [rbp - 0x128]
    rcx = v8334;

    // 0x18087cc00: mov rsi, rcx
    rsi = v11333;

    // 0x18087cc03: sub rsi, r11
    rsi = t243;

    // 0x18087cc06: add rdx, rsi
    rdx = t244;

    // 0x18087cc1e: mov r14, rbx
    r14 = v11130;

    // 0x18087cc21: add rdi, rdx
    rdi = v11321;

    // 0x18087cc24: xor r9, r8
    r9 = t245;

    // 0x18087cc27: sub r9, r11
    r9 = t246;

    // 0x18087cc2a: sub r9, rdx
    r9 = v11384;

    // 0x18087cc2d: add rdx, r11
    rdx = v11325;

    // 0x18087cc3a: mov r8, rcx
    r8 = v11333;

    // 0x18087cc40: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8255;

    // 0x18087cc47: sub r8, rcx
    r8 = t247;

    // 0x18087cc4a: add r8, qword ptr [rbp - 0xc8]
    r8 = t248;

    // 0x18087cc5b: add r11, r8
    r11 = t249;

    // 0x18087cc5e: imul r11, rax
    r11 = t250;

    // 0x18087cc78: imul rbx, r13
    rbx = v11482;

    // 0x18087cc86: imul r13, rax
    r13 = v11488;

    // 0x18087cc97: imul rax, qword ptr [rbp - 0x48]
    rax = t251;

    // 0x18087cc9c: mov r8, rax
    r8 = v11504;

    // 0x18087cca3: mov r15, qword ptr [rbp - 0x10]
    r15 = v11264;

    // 0x18087cca7: sub r15, rcx
    r15 = t252;

    // 0x18087ccaa: add r15, qword ptr [rbp - 0x30]
    r15 = t253;

    // 0x18087ccae: sub r15, r11
    r15 = t254;

    // 0x18087ccb1: mov rax, r14
    rax = v11367;

    // 0x18087ccb8: sub r13, r8
    r13 = t255;

    // 0x18087ccc5: add r14, r13
    r14 = t256;

    // 0x18087ccd0: lea rax, [r11 + r15]
    rax = v11448;

    // 0x18087ccd4: lea r11, [rax + rcx]
    r11 = t257;

    // 0x18087ccd8: neg rax
    rax = t258;

    // 0x18087ccdb: mov r8, rax
    r8 = v11590;

    // 0x18087ccde: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10129;

    // 0x18087cce6: mov r12, qword ptr [rbp - 8]
    r12 = v11463;

    // 0x18087ccf2: sub r13, r14
    r13 = v11553;

    // 0x18087ccff: add r14, r13
    r14 = t259;

    // 0x18087cd0a: neg rdi
    rdi = t260;

    // 0x18087cd11: sub r9, rcx
    r9 = v11392;

    // 0x18087cd14: sub rdi, rcx
    rdi = v11656;

    // 0x18087cd17: add rdx, rcx
    rdx = v11400;

    // 0x18087cd1a: mov r14, qword ptr [rbp - 0x18]
    r14 = v10490;

    // 0x18087cd22: sub rdi, r9
    rdi = v11676;

    // 0x18087cd25: add rdx, r9
    rdx = v11684;

    // 0x18087cd28: mov r9, qword ptr [rbp - 0xb8]
    r9 = v10604;

    // 0x18087cd33: add rdx, rdi
    rdx = v11706;

    // 0x18087cd36: mov r12, qword ptr [rbp - 0x90]
    r12 = v8071;

    // 0x18087cd42: mov rcx, rsi
    rcx = v11412;

    // 0x18087cd45: sub rcx, qword ptr [rbp - 0xb0]
    rcx = t261;

    // 0x18087cd4c: add rcx, qword ptr [rbp - 0x28]
    rcx = t262;

    // 0x18087cd50: sub rcx, qword ptr [rbp - 0x70]
    rcx = t263;

    // 0x18087cd54: sub rcx, r15
    rcx = v11759;

    // 0x18087cd57: add r11, r8
    r11 = v11588;

    // 0x18087cd5a: sub rcx, r8
    rcx = v11767;

    // 0x18087cd5d: sub rax, r8
    rax = v11590;

    // 0x18087cd64: add r11, rcx
    r11 = v11775;

    // 0x18087cd67: sub rax, rcx
    rax = v11791;

    // 0x18087cd6e: mov r8, r9
    r8 = v11714;

    // 0x18087cd71: add rax, r11
    rax = v11803;

    // 0x18087cd7c: mov rcx, qword ptr [rbp - 0x138]
    rcx = v8268;

    // 0x18087cd83: sub rcx, qword ptr [rbp - 0x120]
    rcx = t264;

    // 0x18087cd94: add rax, rcx
    rax = t265;

    // 0x18087cd97: imul rax, qword ptr [rbp - 0x68]
    rax = v11856;

    // 0x18087cd9c: add rax, qword ptr [rbp - 0x98]
    rax = t266;

    // 0x18087cdbc: xor rax, qword ptr [rbp - 0xa0]
    rax = t267;

    // 0x18087cdc3: mov rcx, rax
    rcx = v11897;

    // 0x18087cdc6: mov rdx, qword ptr [rbp - 0x118]
    rdx = v8336;

    // 0x18087cdcd: sub rcx, rdx
    rcx = t268;

    // 0x18087cdd0: mov r9, qword ptr [rbp - 0x40]
    r9 = v11132;

    // 0x18087cdd8: sub r10, rdx
    r10 = t269;

    // 0x18087cddb: sub r10, rcx
    r10 = v11922;

    // 0x18087cde2: add r10, rcx
    r10 = v11918;

    // 0x18087cde5: add rdx, r10
    rdx = v11906;

    // 0x18087cdef: add r10, rdx
    r10 = v11950;

    // 0x18087cdfa: mov rcx, qword ptr [rbp - 0x130]
    rcx = v8351;

    // 0x18087ce08: sub rax, rcx
    rax = t270;

    // 0x18087ce0f: sub rsi, rax
    rsi = v11999;

    // 0x18087ce16: add rsi, rax
    rsi = v12015;

    // 0x18087ce19: add rcx, rsi
    rcx = v11989;

    // 0x18087ce23: add rsi, rcx
    rsi = v12039;

    // 0x18087ce2e: mov rax, qword ptr [rbp - 0x140]
    rax = v8377;

    // 0x18087ce35: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11264;

    // 0x18087ce39: sub rsi, rax
    rsi = t271;

    // 0x18087ce3c: add rsi, qword ptr [rbp - 0x30]
    rsi = t272;

    // 0x18087ce44: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8679;

    // 0x18087ce4b: sub rcx, rax
    rcx = t273;

    // 0x18087ce4e: sub rcx, rsi
    rcx = v12104;

    // 0x18087ce55: add rcx, rsi
    rcx = v12098;

    // 0x18087ce58: add rax, rcx
    rax = v12078;

    // 0x18087ce62: add rcx, rax
    rcx = v12132;

    // 0x18087ce6d: mov rax, qword ptr [rbp - 0x50]
    rax = v10829;

    // 0x18087ce79: mov rcx, qword ptr [rbp - 8]
    rcx = v11608;

    // 0x18087ce7d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v10924;

    // 0x18087ce81: sub rsi, rcx
    rsi = v12186;

    // 0x18087ce91: add rcx, qword ptr [rbp - 0xc0]
    rcx = v10757;

    // 0x18087ce98: mov rsi, rcx
    rsi = v12206;

    // 0x18087ceac: mov rsi, r8
    rsi = v11823;

    // 0x18087ceaf: add rcx, rax
    rcx = v12218;

    // 0x18087cec4: mov rdx, qword ptr [rbp - 0x148]
    rdx = v8229;

    // 0x18087cedd: mov r8, qword ptr [rbp - 0x78]
    r8 = v11641;

    // 0x18087cee1: sub r13, r8
    r13 = v11623;

    // 0x18087ceee: add rax, r13
    rax = t274;

    // 0x18087cef5: sub r13, rax
    r13 = v12284;

    // 0x18087cf02: add rcx, r13
    rcx = t275;

    // 0x18087cf0c: add rbx, qword ptr [rbp - 0x48]
    rbx = t276;

    // 0x18087cf10: add rbx, qword ptr [rbp - 0x80]
    rbx = v12336;

    // 0x18087cf14: add rbx, r8
    rbx = v12344;

    // 0x18087cf17: add rbx, rax
    rbx = v12352;

    // 0x18087cf1a: add rbx, rcx
    rbx = v12360;

    // 0x18087cf27: add rax, rbx
    rax = t277;

    // 0x18087cf2a: add rax, qword ptr [rbp - 0x20]
    rax = t278;

    // 0x18087cf35: pop rbp
    rbp = v7435;

    // 0x1803dd119: mov rsp, r12
    rsp = v11728;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7438;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11228;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11720;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11825;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7110;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11868;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7450;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11970;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7645;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v12059;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7441;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v12152;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12171;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7435;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7395;

    // 0x1800fc088: mov r13, r8
    r13 = v12426;

    // 0x1800fc090: mov rdi, rcx
    rdi = v12434;

    // 0x1800fc09d: mov rdx, r8
    rdx = v12426;

    // 0x1800fc0a0: imul rdx, rax
    rdx = t279;

    // 0x1800fc0a4: mov rsi, rdx
    rsi = v12621;

    // 0x1800fc0a7: shr rsi, 0x20
    rsi = t280;

    // 0x1800fc0ab: mov rcx, rdx
    rcx = v12621;

    // 0x1800fc0ae: shr rcx, 0x3c
    rcx = t281;

    // 0x1800fc0b2: shr rsi, cl
    rsi = t282;

    // 0x1800fc0b5: xor rsi, rdx
    rsi = t283;

    // 0x1800fc0b8: imul rsi, rax
    rsi = t284;

    // 0x1800fc0bc: xor rsi, r8
    rsi = t285;

    // 0x1800fc0c9: imul rax, rsi
    rax = t286;

    // 0x1800fc0d7: xor rcx, r8
    rcx = t287;

    // 0x1800fc0da: xor rcx, rax
    rcx = t288;

    // 0x1800fc0e7: imul rax, rsi
    rax = t289;

    // 0x1800fc0f2: sub r8, rax
    r8 = t290;

    // 0x1800fc0f5: mov rdx, rdi
    rdx = v12615;

    // 0x1800fc0f8: call r8
    rsp = 0x7fff001fef58;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t291;
    *(uint8_t*)0x7fff001fee4e = t292;
    *(uint8_t*)0x7fff001fee4d = t293;
    *(uint8_t*)0x7fff001fee4c = t294;
    *(uint8_t*)0x7fff001fee4b = t295;
    *(uint8_t*)0x7fff001fee4a = t296;
    *(uint8_t*)0x7fff001fee49 = t297;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t298;
    *(uint8_t*)0x7fff001fee7e = t299;
    *(uint8_t*)0x7fff001fee7d = t300;
    *(uint8_t*)0x7fff001fee7c = t301;
    *(uint8_t*)0x7fff001fee7b = t302;
    *(uint8_t*)0x7fff001fee7a = t303;
    *(uint8_t*)0x7fff001fee79 = t304;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t305;
    *(uint8_t*)0x7fff001fee26 = t306;
    *(uint8_t*)0x7fff001fee25 = t307;
    *(uint8_t*)0x7fff001fee24 = t308;
    *(uint8_t*)0x7fff001fee23 = t309;
    *(uint8_t*)0x7fff001fee22 = t310;
    *(uint8_t*)0x7fff001fee21 = t311;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t312;
    *(uint8_t*)0x7fff001feebe = t313;
    *(uint8_t*)0x7fff001feebd = t314;
    *(uint8_t*)0x7fff001feebc = t315;
    *(uint8_t*)0x7fff001feebb = t316;
    *(uint8_t*)0x7fff001feeba = t317;
    *(uint8_t*)0x7fff001feeb9 = t318;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t319;
    *(uint8_t*)0x7fff001feec6 = t320;
    *(uint8_t*)0x7fff001feec5 = t321;
    *(uint8_t*)0x7fff001feec4 = t322;
    *(uint8_t*)0x7fff001feec3 = t323;
    *(uint8_t*)0x7fff001feec2 = t324;
    *(uint8_t*)0x7fff001feec1 = t325;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t326;
    *(uint8_t*)0x7fff001feee6 = t327;
    *(uint8_t*)0x7fff001feee5 = t328;
    *(uint8_t*)0x7fff001feee4 = t329;
    *(uint8_t*)0x7fff001feee3 = t330;
    *(uint8_t*)0x7fff001feee2 = t331;
    *(uint8_t*)0x7fff001feee1 = t332;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t333;
    *(uint8_t*)0x7fff001feefe = t334;
    *(uint8_t*)0x7fff001feefd = t335;
    *(uint8_t*)0x7fff001feefc = t336;
    *(uint8_t*)0x7fff001feefb = t337;
    *(uint8_t*)0x7fff001feefa = t338;
    *(uint8_t*)0x7fff001feef9 = t339;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t340;
    *(uint8_t*)0x7fff001fef0e = t341;
    *(uint8_t*)0x7fff001fef0d = t342;
    *(uint8_t*)0x7fff001fef0c = t343;
    *(uint8_t*)0x7fff001fef0b = t344;
    *(uint8_t*)0x7fff001fef0a = t345;
    *(uint8_t*)0x7fff001fef09 = t346;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t347;
    *(uint8_t*)0x7fff001fef36 = t348;
    *(uint8_t*)0x7fff001fef35 = t349;
    *(uint8_t*)0x7fff001fef34 = t350;
    *(uint8_t*)0x7fff001fef33 = t351;
    *(uint8_t*)0x7fff001fef32 = t352;
    *(uint8_t*)0x7fff001fef31 = t353;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t354;
    *(uint8_t*)0x7fff001fef66 = t355;
    *(uint8_t*)0x7fff001fef65 = t356;
    *(uint8_t*)0x7fff001fef64 = t357;
    *(uint8_t*)0x7fff001fef63 = t358;
    *(uint8_t*)0x7fff001fef62 = t359;
    *(uint8_t*)0x7fff001fef61 = t360;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t361;
    *(uint8_t*)0x7fff001fef7e = t362;
    *(uint8_t*)0x7fff001fef7d = t363;
    *(uint8_t*)0x7fff001fef7c = t364;
    *(uint8_t*)0x7fff001fef7b = t365;
    *(uint8_t*)0x7fff001fef7a = t366;
    *(uint8_t*)0x7fff001fef79 = t367;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t368;
    *(uint8_t*)0x7fff001fefbe = t369;
    *(uint8_t*)0x7fff001fefbd = t370;
    *(uint8_t*)0x7fff001fefbc = t371;
    *(uint8_t*)0x7fff001fefbb = t372;
    *(uint8_t*)0x7fff001fefba = t373;
    *(uint8_t*)0x7fff001fefb9 = t374;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x18039eb94: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811d2e8f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811d2ea0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805931ca: push rbp
    *(uint8_t*)0x7fff001fee37 = t368;
    *(uint8_t*)0x7fff001fee36 = t369;
    *(uint8_t*)0x7fff001fee35 = t370;
    *(uint8_t*)0x7fff001fee34 = t371;
    *(uint8_t*)0x7fff001fee33 = t372;
    *(uint8_t*)0x7fff001fee32 = t373;
    *(uint8_t*)0x7fff001fee31 = t374;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805931fc: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x28a586d402b5e36d;

    // 0x180593210: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x28a586d402b5e36e;

    // 0x180593213: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x18059321b: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t375;
    *(uint8_t*)0x7fff001fedee = t376;
    *(uint8_t*)0x7fff001feded = t377;
    *(uint8_t*)0x7fff001fedec = t378;
    *(uint8_t*)0x7fff001fedeb = t379;
    *(uint8_t*)0x7fff001fedea = t380;
    *(uint8_t*)0x7fff001fede9 = t381;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x180593250: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc5ee9ee70e21331f;

    // 0x180593263: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc5ee9ee70e213320;

    // 0x18059326a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2935;

    // 0x18059337f: cmp r15, rcx
    *(bytes<0>*)<sym> = t382;

    // 0x18059338b: and edi, edx
    *(bytes<0>*)<sym> = t383;

    // 0x18059339e: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t384;
    *(uint8_t*)0x7fff001feda6 = t385;
    *(uint8_t*)0x7fff001feda5 = t386;
    *(uint8_t*)0x7fff001feda4 = t387;
    *(uint8_t*)0x7fff001feda3 = t388;
    *(uint8_t*)0x7fff001feda2 = t389;
    *(uint8_t*)0x7fff001feda1 = t390;
    *(uint64_t*)0x7fff001feda0 = v3265;

    // 0x1805933a5: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v3049;

    // 0x1805933b0: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t391;
    *(uint8_t*)0x7fff001fed26 = t392;
    *(uint8_t*)0x7fff001fed25 = t393;
    *(uint8_t*)0x7fff001fed24 = t394;
    *(uint8_t*)0x7fff001fed23 = t395;
    *(uint8_t*)0x7fff001fed22 = t396;
    *(uint8_t*)0x7fff001fed21 = t397;
    *(uint64_t*)0x7fff001fed20 = v3302;

    // 0x1805933bb: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3321;

    // 0x1805933c6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t398;
    *(uint8_t*)0x7fff001fedde = t399;
    *(uint8_t*)0x7fff001feddd = t400;
    *(uint8_t*)0x7fff001feddc = t401;
    *(uint8_t*)0x7fff001feddb = t402;
    *(uint8_t*)0x7fff001fedda = t403;
    *(uint8_t*)0x7fff001fedd9 = t404;
    *(uint64_t*)0x7fff001fedd8 = v3334;

    // 0x1805933ce: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t405;
    *(uint8_t*)0x7fff001fedd6 = t406;
    *(uint8_t*)0x7fff001fedd5 = t407;
    *(uint8_t*)0x7fff001fedd4 = t408;
    *(uint8_t*)0x7fff001fedd3 = t409;
    *(uint8_t*)0x7fff001fedd2 = t410;
    *(uint8_t*)0x7fff001fedd1 = t411;
    *(uint64_t*)0x7fff001fedd0 = v3347;

    // 0x1805933d9: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t412;
    *(uint8_t*)0x7fff001fed5e = t413;
    *(uint8_t*)0x7fff001fed5d = t414;
    *(uint8_t*)0x7fff001fed5c = t415;
    *(uint8_t*)0x7fff001fed5b = t416;
    *(uint8_t*)0x7fff001fed5a = t417;
    *(uint8_t*)0x7fff001fed59 = t418;
    *(uint64_t*)0x7fff001fed58 = v3360;

    // 0x1805933e7: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t419;
    *(uint8_t*)0x7fff001fed46 = t420;
    *(uint8_t*)0x7fff001fed45 = t421;
    *(uint8_t*)0x7fff001fed44 = t422;
    *(uint8_t*)0x7fff001fed43 = t423;
    *(uint8_t*)0x7fff001fed42 = t424;
    *(uint8_t*)0x7fff001fed41 = t425;
    *(uint64_t*)0x7fff001fed40 = v3373;

    // 0x1805933f5: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t426;
    *(uint8_t*)0x7fff001fed36 = t427;
    *(uint8_t*)0x7fff001fed35 = t428;
    *(uint8_t*)0x7fff001fed34 = t429;
    *(uint8_t*)0x7fff001fed33 = t430;
    *(uint8_t*)0x7fff001fed32 = t431;
    *(uint8_t*)0x7fff001fed31 = t432;
    *(uint64_t*)0x7fff001fed30 = v3386;

    // 0x180593403: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3399;

    // 0x180593411: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t433;
    *(uint8_t*)0x7fff001fedbe = t434;
    *(uint8_t*)0x7fff001fedbd = t435;
    *(uint8_t*)0x7fff001fedbc = t436;
    *(uint8_t*)0x7fff001fedbb = t437;
    *(uint8_t*)0x7fff001fedba = t438;
    *(uint8_t*)0x7fff001fedb9 = t439;
    *(uint64_t*)0x7fff001fedb8 = v3412;

    // 0x18059341c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t440;
    *(uint8_t*)0x7fff001fed56 = t441;
    *(uint8_t*)0x7fff001fed55 = t442;
    *(uint8_t*)0x7fff001fed54 = t443;
    *(uint8_t*)0x7fff001fed53 = t444;
    *(uint8_t*)0x7fff001fed52 = t445;
    *(uint8_t*)0x7fff001fed51 = t446;
    *(uint64_t*)0x7fff001fed50 = v3425;

    // 0x180593431: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t447;
    *(uint8_t*)0x7fff001fed2e = t448;
    *(uint8_t*)0x7fff001fed2d = t449;
    *(uint8_t*)0x7fff001fed2c = t450;
    *(uint8_t*)0x7fff001fed2b = t451;
    *(uint8_t*)0x7fff001fed2a = t452;
    *(uint8_t*)0x7fff001fed29 = t453;
    *(uint64_t*)0x7fff001fed28 = v3440;

    // 0x180593494: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t454;
    *(uint8_t*)0x7fff001fed4e = t455;
    *(uint8_t*)0x7fff001fed4d = t456;
    *(uint8_t*)0x7fff001fed4c = t457;
    *(uint8_t*)0x7fff001fed4b = t458;
    *(uint8_t*)0x7fff001fed4a = t459;
    *(uint8_t*)0x7fff001fed49 = t460;
    *(uint64_t*)0x7fff001fed48 = v3535;

    // 0x1805934af: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v3567;

    // 0x180593584: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3806;

    // 0x18059359f: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3838;

    // 0x1805935b6: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v3731;

    // 0x1805935e0: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3913;

    // 0x180593602: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3955;

    // 0x180593617: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3979;

    // 0x180593647: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t461;
    *(uint8_t*)0x7fff001fee16 = t462;
    *(uint8_t*)0x7fff001fee15 = t463;
    *(uint8_t*)0x7fff001fee14 = t464;
    *(uint8_t*)0x7fff001fee13 = t465;
    *(uint8_t*)0x7fff001fee12 = t466;
    *(uint8_t*)0x7fff001fee11 = t467;
    *(uint64_t*)0x7fff001fee10 = v3607;

    // 0x18059364e: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t468;
    *(uint8_t*)0x7fff001fee06 = t469;
    *(uint8_t*)0x7fff001fee05 = t470;
    *(uint8_t*)0x7fff001fee04 = t471;
    *(uint8_t*)0x7fff001fee03 = t472;
    *(uint8_t*)0x7fff001fee02 = t473;
    *(uint8_t*)0x7fff001fee01 = t474;
    *(uint64_t*)0x7fff001fee00 = v3834;

    // 0x180593669: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4103;

    // 0x180593694: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4164;

    // 0x18059369c: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4177;

    // 0x1805936d3: mov qword ptr [rbp - 0xc8], r12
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
    *(uint64_t*)0x7fff001fed80 = v4842;

    // 0x1805939a6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa2015b989865f0d5;

    // 0x1805939e9: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5244;

    // 0x180593a3b: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v5191;

    // 0x180593a49: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t475;
    *(uint8_t*)0x7fff001fee06 = t476;
    *(uint8_t*)0x7fff001fee05 = t477;
    *(uint8_t*)0x7fff001fee04 = t478;
    *(uint8_t*)0x7fff001fee03 = t479;
    *(uint8_t*)0x7fff001fee02 = t480;
    *(uint8_t*)0x7fff001fee01 = t481;
    *(uint64_t*)0x7fff001fee00 = v5387;

    // 0x180593a78: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v5463;

    // 0x180593a82: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5483;

    // 0x180593a90: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5507;

    // 0x180593b52: and edx, r15d
    *(bytes<0>*)<sym> = t482;

    // 0x180593b55: add edx, edx
    *(bytes<0>*)<sym> = t483;

    // 0x180593b57: lea r10d, [rcx + r15]
    *(bytes<0>*)<sym> = t484;

    // 0x180593b5e: sub r10d, edx
    *(bytes<0>*)<sym> = t485;

    // 0x180593b6f: and edx, esi
    *(bytes<0>*)<sym> = t486;

    // 0x180593b7f: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t487;
    *(uint8_t*)0x7fff001fedfe = t488;
    *(uint8_t*)0x7fff001fedfd = t489;
    *(uint8_t*)0x7fff001fedfc = t490;
    *(uint8_t*)0x7fff001fedfb = t388;
    *(uint8_t*)0x7fff001fedfa = t389;
    *(uint8_t*)0x7fff001fedf9 = t390;
    *(uint64_t*)0x7fff001fedf8 = v5775;

    // 0x180593b87: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t491;
    *(uint8_t*)0x7fff001fee0e = t492;
    *(uint8_t*)0x7fff001fee0d = t493;
    *(uint8_t*)0x7fff001fee0c = t494;
    *(uint8_t*)0x7fff001fee0b = t495;
    *(uint8_t*)0x7fff001fee0a = t496;
    *(uint8_t*)0x7fff001fee09 = t497;
    *(uint64_t*)0x7fff001fee08 = v5793;

    // 0x180593b9c: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v5820;

    // 0x180593bb4: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v5873;

    // 0x180593bbb: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t498;
    *(uint8_t*)0x7fff001fedd6 = t499;
    *(uint8_t*)0x7fff001fedd5 = t500;
    *(uint8_t*)0x7fff001fedd4 = t501;
    *(uint8_t*)0x7fff001fedd3 = t502;
    *(uint8_t*)0x7fff001fedd2 = t503;
    *(uint8_t*)0x7fff001fedd1 = t504;
    *(uint64_t*)0x7fff001fedd0 = v5888;

    // 0x180593bca: and eax, r8d
    *(bytes<0>*)<sym> = t505;

    // 0x180593bcd: and r10d, r8d
    *(bytes<0>*)<sym> = t506;

    // 0x180593bea: add edi, esi
    *(bytes<0>*)<sym> = t507;

    // 0x180593bef: cmp ebx, eax
    *(bytes<0>*)<sym> = t508;

    // 0x180593bf8: cmp r10d, eax
    *(bytes<0>*)<sym> = t509;

    // 0x180593bff: add edi, r13d
    *(bytes<0>*)<sym> = t510;

    // 0x180593c04: and ebx, r12d
    *(bytes<0>*)<sym> = t511;

    // 0x180593c07: sub edi, edx
    *(bytes<0>*)<sym> = t512;

    // 0x180593c09: sub edi, r8d
    *(bytes<0>*)<sym> = t513;

    // 0x180593c0c: and r12d, edi
    *(bytes<0>*)<sym> = t514;

    // 0x180593c24: and edi, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x180593c30: cmp r11d, ebx
    *(bytes<0>*)<sym> = t516;

    // 0x180593c36: add esi, r13d
    *(bytes<0>*)<sym> = t517;

    // 0x180593c3c: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t518;

    // 0x180593c46: and r11d, r13d
    *(bytes<0>*)<sym> = t519;

    // 0x180593c49: or r11d, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x180593c4e: cmp r12d, ebx
    *(bytes<0>*)<sym> = t521;

    // 0x180593c5c: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t522;
    *(uint8_t*)0x7fff001fee46 = t523;
    *(uint8_t*)0x7fff001fee45 = t524;
    *(uint8_t*)0x7fff001fee44 = t525;
    *(uint8_t*)0x7fff001fee43 = t526;
    *(uint8_t*)0x7fff001fee42 = t527;
    *(uint8_t*)0x7fff001fee41 = t528;
    *(uint64_t*)0x7fff001fee40 = v6180;

    // 0x180593c64: mov qword ptr [r12 + 0x38], rsi
    *(uint64_t*)0x7fff001fee78 = v6193;

    // 0x180593c6c: add edx, r8d
    *(bytes<0>*)<sym> = t529;

    // 0x180593c6f: neg edx
    *(bytes<0>*)<sym> = t530;

    // 0x180593c73: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t531;

    // 0x180593c7d: and esi, r8d
    *(bytes<0>*)<sym> = t532;

    // 0x180593c80: or esi, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x180593c82: add esi, edi
    *(bytes<0>*)<sym> = t534;

    // 0x180593c84: add eax, r15d
    *(bytes<0>*)<sym> = t535;

    // 0x180593c87: add eax, r11d
    *(bytes<0>*)<sym> = t536;

    // 0x180593c8a: sub eax, esi
    *(bytes<0>*)<sym> = t537;

    // 0x180593cd1: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t538;
    *(uint8_t*)0x7fff001feebe = t539;
    *(uint8_t*)0x7fff001feebd = t540;
    *(uint8_t*)0x7fff001feebc = t541;
    *(uint8_t*)0x7fff001feebb = t542;
    *(uint8_t*)0x7fff001feeba = t543;
    *(uint8_t*)0x7fff001feeb9 = t544;
    *(uint64_t*)0x7fff001feeb8 = v6380;

    // 0x180593d93: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t545;
    *(uint8_t*)0x7fff001feec6 = t546;
    *(uint8_t*)0x7fff001feec5 = t547;
    *(uint8_t*)0x7fff001feec4 = t548;
    *(uint8_t*)0x7fff001feec3 = t549;
    *(uint8_t*)0x7fff001feec2 = t550;
    *(uint8_t*)0x7fff001feec1 = t551;
    *(uint64_t*)0x7fff001feec0 = v6637;

    // 0x180593db4: mov qword ptr [r12 + 0xc8], rcx
    *(uint64_t*)0x7fff001fef08 = v6672;

    // 0x180593dce: mov qword ptr [r12 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v6707;

    // 0x180593dd6: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t552;
    *(uint8_t*)0x7fff001fef7e = t553;
    *(uint8_t*)0x7fff001fef7d = t554;
    *(uint8_t*)0x7fff001fef7c = t555;
    *(uint8_t*)0x7fff001fef7b = t556;
    *(uint8_t*)0x7fff001fef7a = t557;
    *(uint8_t*)0x7fff001fef79 = t558;
    *(uint64_t*)0x7fff001fef78 = v6541;

    // 0x180593df6: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t559;
    *(uint8_t*)0x7fff001fefbe = t560;
    *(uint8_t*)0x7fff001fefbd = t561;
    *(uint8_t*)0x7fff001fefbc = t562;
    *(uint8_t*)0x7fff001fefbb = t563;
    *(uint8_t*)0x7fff001fefba = t564;
    *(uint8_t*)0x7fff001fefb9 = t565;
    *(uint64_t*)0x7fff001fefb8 = v6753;

    // 0x180593e45: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t566;
    *(uint8_t*)0x7fff001fefde = t567;
    *(uint8_t*)0x7fff001fefdd = t568;
    *(uint8_t*)0x7fff001fefdc = t569;
    *(uint8_t*)0x7fff001fefdb = t570;
    *(uint8_t*)0x7fff001fefda = t571;
    *(uint8_t*)0x7fff001fefd9 = t572;
    *(uint64_t*)0x7fff001fefd8 = v6822;

    // 0x180593e5e: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6851;

    // 0x180002780: push r15
    *(uint8_t*)0x7fff001feff7 = t573;
    *(uint8_t*)0x7fff001feff6 = t574;
    *(uint8_t*)0x7fff001feff5 = t575;
    *(uint8_t*)0x7fff001feff4 = t576;
    *(uint8_t*)0x7fff001feff3 = t577;
    *(uint8_t*)0x7fff001feff2 = t578;
    *(uint8_t*)0x7fff001feff1 = t579;
    *(uint64_t*)0x7fff001feff0 = v7114;

    // 0x180002782: push r14
    *(uint8_t*)0x7fff001fefef = t580;
    *(uint8_t*)0x7fff001fefee = t581;
    *(uint8_t*)0x7fff001fefed = t582;
    *(uint8_t*)0x7fff001fefec = t583;
    *(uint8_t*)0x7fff001fefeb = t584;
    *(uint8_t*)0x7fff001fefea = t585;
    *(uint8_t*)0x7fff001fefe9 = t586;
    *(uint64_t*)0x7fff001fefe8 = v7118;

    // 0x180002784: push r13
    *(uint8_t*)0x7fff001fefe7 = t587;
    *(uint8_t*)0x7fff001fefe6 = t588;
    *(uint8_t*)0x7fff001fefe5 = t589;
    *(uint8_t*)0x7fff001fefe4 = t590;
    *(uint8_t*)0x7fff001fefe3 = t591;
    *(uint8_t*)0x7fff001fefe2 = t592;
    *(uint8_t*)0x7fff001fefe1 = t593;
    *(uint64_t*)0x7fff001fefe0 = v7138;

    // 0x180002786: push r12
    *(uint64_t*)0x7fff001fefd8 = v7128;

    // 0x180002788: push rsi
    *(uint8_t*)0x7fff001fefd7 = t594;
    *(uint8_t*)0x7fff001fefd6 = t595;
    *(uint8_t*)0x7fff001fefd5 = t596;
    *(uint8_t*)0x7fff001fefd4 = t597;
    *(uint8_t*)0x7fff001fefd3 = t598;
    *(uint8_t*)0x7fff001fefd2 = t599;
    *(uint8_t*)0x7fff001fefd1 = t600;
    *(uint64_t*)0x7fff001fefd0 = v7134;

    // 0x180002789: push rdi
    *(uint8_t*)0x7fff001fefcf = t601;
    *(uint8_t*)0x7fff001fefce = t602;
    *(uint8_t*)0x7fff001fefcd = t603;
    *(uint8_t*)0x7fff001fefcc = t604;
    *(uint8_t*)0x7fff001fefcb = t605;
    *(uint8_t*)0x7fff001fefca = t606;
    *(uint8_t*)0x7fff001fefc9 = t607;
    *(uint64_t*)0x7fff001fefc8 = v7092;

    // 0x18000278a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t608;
    *(uint8_t*)0x7fff001fefc6 = t609;
    *(uint8_t*)0x7fff001fefc5 = t610;
    *(uint8_t*)0x7fff001fefc4 = t611;
    *(uint8_t*)0x7fff001fefc3 = t612;
    *(uint8_t*)0x7fff001fefc2 = t613;
    *(uint8_t*)0x7fff001fefc1 = t614;
    *(uint64_t*)0x7fff001fefc0 = v7148;

    // 0x18000278b: push rbx
    *(uint8_t*)0x7fff001fefbf = t615;
    *(uint8_t*)0x7fff001fefbe = t616;
    *(uint8_t*)0x7fff001fefbd = t617;
    *(uint8_t*)0x7fff001fefbc = t618;
    *(uint8_t*)0x7fff001fefbb = t619;
    *(uint8_t*)0x7fff001fefba = t620;
    *(uint8_t*)0x7fff001fefb9 = t621;
    *(uint64_t*)0x7fff001fefb8 = v7126;

    // 0x1800027e1: cmp rbx, rbp
    *(bytes<0>*)<sym> = t622;

    // 0x180002968: cmp rbp, r15
    *(bytes<0>*)<sym> = t623;

    // 0x180002970: mov qword ptr [r9 + 0x10], rbx
    *(uint8_t*)0x600000000417 = 0x0;
    *(uint8_t*)0x600000000416 = 0x0;
    *(uint8_t*)0x600000000415 = 0x0;
    *(uint8_t*)0x600000000414 = 0x0;
    *(uint8_t*)0x600000000413 = 0x0;
    *(uint8_t*)0x600000000412 = 0x0;
    *(uint8_t*)0x600000000411 = 0x0;
    *(uint64_t*)0x600000000410 = v7274;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x18000297f: mov byte ptr [rdi + rbx], 0
    *(uint8_t*)0x600000000400 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t624;
    *(uint8_t*)0x7fff001fee4e = t625;
    *(uint8_t*)0x7fff001fee4d = t626;
    *(uint8_t*)0x7fff001fee4c = t627;
    *(uint8_t*)0x7fff001fee4b = t628;
    *(uint8_t*)0x7fff001fee4a = t629;
    *(uint8_t*)0x7fff001fee49 = t630;
    *(uint64_t*)0x7fff001fee48 = v7438;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v7393;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7507;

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
    *(uint64_t*)0x7fff001fee78 = v7379;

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
    *(uint64_t*)0x7fff001fee28 = v7521;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t631;
    *(uint8_t*)0x7fff001fee26 = t632;
    *(uint8_t*)0x7fff001fee25 = t633;
    *(uint8_t*)0x7fff001fee24 = t634;
    *(uint8_t*)0x7fff001fee23 = t635;
    *(uint8_t*)0x7fff001fee22 = t636;
    *(uint8_t*)0x7fff001fee21 = t637;
    *(uint64_t*)0x7fff001fee20 = v7432;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v7632;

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
    *(uint64_t*)0x7fff001feeb8 = v7377;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t638;
    *(uint8_t*)0x7fff001feec6 = t639;
    *(uint8_t*)0x7fff001feec5 = t640;
    *(uint8_t*)0x7fff001feec4 = t641;
    *(uint8_t*)0x7fff001feec3 = t642;
    *(uint8_t*)0x7fff001feec2 = t643;
    *(uint8_t*)0x7fff001feec1 = t644;
    *(uint64_t*)0x7fff001feec0 = v7108;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7110;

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
    *(uint8_t*)0x7fff001feee7 = t645;
    *(uint8_t*)0x7fff001feee6 = t646;
    *(uint8_t*)0x7fff001feee5 = t647;
    *(uint8_t*)0x7fff001feee4 = t648;
    *(uint8_t*)0x7fff001feee3 = t649;
    *(uint8_t*)0x7fff001feee2 = t650;
    *(uint8_t*)0x7fff001feee1 = t651;
    *(uint64_t*)0x7fff001feee0 = v7453;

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
    *(uint8_t*)0x7fff001feeff = t652;
    *(uint8_t*)0x7fff001feefe = t653;
    *(uint8_t*)0x7fff001feefd = t654;
    *(uint8_t*)0x7fff001feefc = t655;
    *(uint8_t*)0x7fff001feefb = t656;
    *(uint8_t*)0x7fff001feefa = t657;
    *(uint8_t*)0x7fff001feef9 = t658;
    *(uint64_t*)0x7fff001feef8 = v7450;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v7648;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7796;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v7409;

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
    *(uint8_t*)0x7fff001fef37 = t659;
    *(uint8_t*)0x7fff001fef36 = t660;
    *(uint8_t*)0x7fff001fef35 = t661;
    *(uint8_t*)0x7fff001fef34 = t662;
    *(uint8_t*)0x7fff001fef33 = t663;
    *(uint8_t*)0x7fff001fef32 = t664;
    *(uint8_t*)0x7fff001fef31 = t665;
    *(uint64_t*)0x7fff001fef30 = v7645;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v7444;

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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t666;
    *(uint8_t*)0x7fff001fef66 = t667;
    *(uint8_t*)0x7fff001fef65 = t668;
    *(uint8_t*)0x7fff001fef64 = t669;
    *(uint8_t*)0x7fff001fef63 = t670;
    *(uint8_t*)0x7fff001fef62 = t671;
    *(uint8_t*)0x7fff001fef61 = t672;
    *(uint64_t*)0x7fff001fef60 = v7441;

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
    *(uint8_t*)0x7fff001fef7f = t673;
    *(uint8_t*)0x7fff001fef7e = t674;
    *(uint8_t*)0x7fff001fef7d = t675;
    *(uint8_t*)0x7fff001fef7c = t676;
    *(uint8_t*)0x7fff001fef7b = t677;
    *(uint8_t*)0x7fff001fef7a = t678;
    *(uint8_t*)0x7fff001fef79 = t679;
    *(uint64_t*)0x7fff001fef78 = v7447;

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
    *(uint64_t*)0x7fff001fefb0 = v7809;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t680;
    *(uint8_t*)0x7fff001fefbe = t681;
    *(uint8_t*)0x7fff001fefbd = t682;
    *(uint8_t*)0x7fff001fefbc = t683;
    *(uint8_t*)0x7fff001fefbb = t684;
    *(uint8_t*)0x7fff001fefba = t685;
    *(uint8_t*)0x7fff001fefb9 = t686;
    *(uint64_t*)0x7fff001fefb8 = v7435;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v7395;

    // 0x1803e1b5d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8075;

    // 0x180d6ed8f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8108;

    // 0x180d6eda0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8129;

    // 0x18087c17f: push rbp
    *(uint8_t*)0x7fff001fee37 = t680;
    *(uint8_t*)0x7fff001fee36 = t681;
    *(uint8_t*)0x7fff001fee35 = t682;
    *(uint8_t*)0x7fff001fee34 = t683;
    *(uint8_t*)0x7fff001fee33 = t684;
    *(uint8_t*)0x7fff001fee32 = t685;
    *(uint8_t*)0x7fff001fee31 = t686;
    *(uint64_t*)0x7fff001fee30 = v7435;

    // 0x18087c18e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8190;

    // 0x18087c197: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t687;
    *(uint8_t*)0x7fff001fedf6 = t688;
    *(uint8_t*)0x7fff001fedf5 = t689;
    *(uint8_t*)0x7fff001fedf4 = t690;
    *(uint8_t*)0x7fff001fedf3 = t691;
    *(uint8_t*)0x7fff001fedf2 = t692;
    *(uint8_t*)0x7fff001fedf1 = t693;
    *(uint64_t*)0x7fff001fedf0 = v8203;

    // 0x18087c1a0: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v8216;

    // 0x18087c1a9: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x7f;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xb6;
    *(uint64_t*)0x7fff001fece8 = v8229;

    // 0x18087c1b5: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v8242;

    // 0x18087c1c1: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t694;
    *(uint8_t*)0x7fff001fed86 = t695;
    *(uint8_t*)0x7fff001fed85 = t696;
    *(uint8_t*)0x7fff001fed84 = t697;
    *(uint8_t*)0x7fff001fed83 = t698;
    *(uint8_t*)0x7fff001fed82 = t699;
    *(uint8_t*)0x7fff001fed81 = t700;
    *(uint64_t*)0x7fff001fed80 = v8255;

    // 0x18087c1d0: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t701;
    *(uint8_t*)0x7fff001fecfe = t702;
    *(uint8_t*)0x7fff001fecfd = t703;
    *(uint8_t*)0x7fff001fecfc = t704;
    *(uint8_t*)0x7fff001fecfb = t705;
    *(uint8_t*)0x7fff001fecfa = t706;
    *(uint8_t*)0x7fff001fecf9 = t707;
    *(uint64_t*)0x7fff001fecf8 = v8268;

    // 0x18087c1f2: cmp r15, rax
    *(bytes<0>*)<sym> = 0x82ce382a175d3187;

    // 0x18087c206: cmp r15, rax
    *(bytes<0>*)<sym> = 0x82ce382a175d3188;

    // 0x18087c23b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t708;
    *(uint8_t*)0x7fff001fedc6 = t709;
    *(uint8_t*)0x7fff001fedc5 = t710;
    *(uint8_t*)0x7fff001fedc4 = t711;
    *(uint8_t*)0x7fff001fedc3 = t712;
    *(uint8_t*)0x7fff001fedc2 = t713;
    *(uint8_t*)0x7fff001fedc1 = t714;
    *(uint64_t*)0x7fff001fedc0 = v8338;

    // 0x18087c247: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v8351;

    // 0x18087c256: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t715;
    *(uint8_t*)0x7fff001fed96 = t716;
    *(uint8_t*)0x7fff001fed95 = t717;
    *(uint8_t*)0x7fff001fed94 = t718;
    *(uint8_t*)0x7fff001fed93 = t719;
    *(uint8_t*)0x7fff001fed92 = t720;
    *(uint8_t*)0x7fff001fed91 = t721;
    *(uint64_t*)0x7fff001fed90 = v8364;

    // 0x18087c265: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t722;
    *(uint8_t*)0x7fff001fecf6 = t723;
    *(uint8_t*)0x7fff001fecf5 = t724;
    *(uint8_t*)0x7fff001fecf4 = t725;
    *(uint8_t*)0x7fff001fecf3 = t726;
    *(uint8_t*)0x7fff001fecf2 = t727;
    *(uint8_t*)0x7fff001fecf1 = t728;
    *(uint64_t*)0x7fff001fecf0 = v8377;

    // 0x18087c274: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v8390;

    // 0x18087c28a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8403;

    // 0x18087c297: cmp eax, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087c2b0: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087c2f2: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v8334;

    // 0x18087c2ff: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8576;

    // 0x18087c340: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v8649;

    // 0x18087c35e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x8f;
    *(uint8_t*)0x7fff001fed8e = 0xaf;
    *(uint8_t*)0x7fff001fed8d = 0xee;
    *(uint8_t*)0x7fff001fed8c = 0xea;
    *(uint8_t*)0x7fff001fed8b = 0xea;
    *(uint8_t*)0x7fff001fed8a = 0x7c;
    *(uint8_t*)0x7fff001fed89 = 0xa4;
    *(uint64_t*)0x7fff001fed88 = v8679;

    // 0x18087c416: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x80;
    *(uint8_t*)0x7fff001fed1a = 0x29;
    *(uint8_t*)0x7fff001fed19 = 0x1f;
    *(uint64_t*)0x7fff001fed18 = v8336;

    // 0x18087c44c: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v8316;

    // 0x18087c454: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v8973;

    // 0x18087c47d: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v9027;

    // 0x18087c48e: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x2f;
    *(uint8_t*)0x7fff001fed16 = 0x1f;
    *(uint8_t*)0x7fff001fed15 = 0xcd;
    *(uint8_t*)0x7fff001fed14 = 0x44;
    *(uint8_t*)0x7fff001fed13 = 0x2d;
    *(uint8_t*)0x7fff001fed12 = 0xef;
    *(uint8_t*)0x7fff001fed11 = 0x10;
    *(uint64_t*)0x7fff001fed10 = v9044;

    // 0x18087c4a2: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x72;
    *(uint8_t*)0x7fff001fed9e = 0x6f;
    *(uint8_t*)0x7fff001fed9d = 0xf0;
    *(uint8_t*)0x7fff001fed9c = 0xcb;
    *(uint8_t*)0x7fff001fed9b = 0x1a;
    *(uint8_t*)0x7fff001fed9a = 0x86;
    *(uint8_t*)0x7fff001fed99 = 0x9b;
    *(uint64_t*)0x7fff001fed98 = v9064;

    // 0x18087c4b1: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v9085;

    // 0x18087c4c4: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = 0xad8c16b4;

    // 0x18087c4db: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v8071;

    // 0x18087c514: cmp r13, rax
    *(bytes<0>*)<sym> = 0xde02d0e2dde2f083;

    // 0x18087c52f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf3ae6db6e237b4a;

    // 0x18087c626: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9528;

    // 0x18087c650: and eax, r8d
    *(bytes<0>*)<sym> = t729;

    // 0x18087c656: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t730;
    *(uint8_t*)0x7fff001fedee = t731;
    *(uint8_t*)0x7fff001feded = t732;
    *(uint8_t*)0x7fff001fedec = t733;
    *(uint8_t*)0x7fff001fedeb = t734;
    *(uint8_t*)0x7fff001fedea = t735;
    *(uint8_t*)0x7fff001fede9 = t736;
    *(uint64_t*)0x7fff001fede8 = v9575;

    // 0x18087c690: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xd4;
    *(uint8_t*)0x7fff001fedae = 0x68;
    *(uint8_t*)0x7fff001fedad = 0xbe;
    *(uint8_t*)0x7fff001fedac = 0x5c;
    *(uint8_t*)0x7fff001fedab = 0x33;
    *(uint8_t*)0x7fff001fedaa = 0x5d;
    *(uint8_t*)0x7fff001feda9 = 0x72;
    *(uint64_t*)0x7fff001feda8 = v9655;

    // 0x18087c6b1: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t737;
    *(uint8_t*)0x7fff001fed36 = t738;
    *(uint8_t*)0x7fff001fed35 = t739;
    *(uint8_t*)0x7fff001fed34 = t740;
    *(uint8_t*)0x7fff001fed33 = t741;
    *(uint8_t*)0x7fff001fed32 = t742;
    *(uint8_t*)0x7fff001fed31 = t743;
    *(uint64_t*)0x7fff001fed30 = v9702;

    // 0x18087c6c2: cmp r15, rax
    *(bytes<0>*)<sym> = 0xafc82b3a4231c5f8;

    // 0x18087c77a: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t744;
    *(uint8_t*)0x7fff001fee16 = t745;
    *(uint8_t*)0x7fff001fee15 = t746;
    *(uint8_t*)0x7fff001fee14 = t747;
    *(uint8_t*)0x7fff001fee13 = t748;
    *(uint8_t*)0x7fff001fee12 = t749;
    *(uint8_t*)0x7fff001fee11 = t750;
    *(uint64_t*)0x7fff001fee10 = v9925;

    // 0x18087c78e: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9954;

    // 0x18087c7b2: movups xmmword ptr [r11 + r12], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x18087c7c2: mov qword ptr [rsi + r12], rax
    *(uint64_t*)0x7fff001fecd0 = v10009;

    // 0x18087c7fa: mov qword ptr [r11 + r12], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x8f;
    *(uint8_t*)0x7fff001fecd6 = 0xaf;
    *(uint8_t*)0x7fff001fecd5 = 0xee;
    *(uint8_t*)0x7fff001fecd4 = 0xea;
    *(uint8_t*)0x7fff001fecd3 = 0xea;
    *(uint8_t*)0x7fff001fecd2 = 0x7c;
    *(uint64_t*)0x7fff001fecd0 = v10066;

    // 0x18087c801: mov word ptr [r10 + r12], cx
    *(uint8_t*)0x7fff001fecd1 = 0x16;
    *(uint16_t*)0x7fff001fecd0 = 0x16b4;

    // 0x18087c81d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa6ba8426367f91a3;

    // 0x18087c831: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10129;

    // 0x18087c861: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v10198;

    // 0x18087c8af: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10288;

    // 0x18087c8ba: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10303;

    // 0x18087c95b: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10490;

    // 0x18087c9a6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3d657ef640367d0f;

    // 0x18087c9d5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x75;
    *(uint8_t*)0x7fff001fed4e = 0xa6;
    *(uint8_t*)0x7fff001fed4d = 0x33;
    *(uint8_t*)0x7fff001fed4c = 0x32;
    *(uint8_t*)0x7fff001fed4b = 0x14;
    *(uint8_t*)0x7fff001fed4a = 0xdc;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v10617;

    // 0x18087c9e9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x6b;
    *(uint8_t*)0x7fff001fed56 = 0x10;
    *(uint8_t*)0x7fff001fed55 = 0xf0;
    *(uint8_t*)0x7fff001fed54 = 0xdc;
    *(uint8_t*)0x7fff001fed53 = 0x98;
    *(uint8_t*)0x7fff001fed52 = 0xcb;
    *(uint8_t*)0x7fff001fed51 = 0x98;
    *(uint64_t*)0x7fff001fed50 = v10637;

    // 0x18087c9fd: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xd;
    *(uint8_t*)0x7fff001fed5e = 0x6a;
    *(uint8_t*)0x7fff001fed5d = 0xb5;
    *(uint8_t*)0x7fff001fed5c = 0xa5;
    *(uint8_t*)0x7fff001fed5b = 0xd2;
    *(uint8_t*)0x7fff001fed5a = 0x73;
    *(uint8_t*)0x7fff001fed59 = 0xf3;
    *(uint64_t*)0x7fff001fed58 = v10657;

    // 0x18087ca11: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xbe;
    *(uint8_t*)0x7fff001fed6e = 0xe3;
    *(uint8_t*)0x7fff001fed6d = 0x68;
    *(uint8_t*)0x7fff001fed6c = 0x9f;
    *(uint8_t*)0x7fff001fed6b = 0x94;
    *(uint8_t*)0x7fff001fed6a = 0x8d;
    *(uint8_t*)0x7fff001fed69 = 0xba;
    *(uint64_t*)0x7fff001fed68 = v10677;

    // 0x18087ca25: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x46;
    *(uint8_t*)0x7fff001fee06 = 0x3e;
    *(uint8_t*)0x7fff001fee05 = 0x1d;
    *(uint8_t*)0x7fff001fee04 = 0xaf;
    *(uint8_t*)0x7fff001fee03 = 0x6f;
    *(uint8_t*)0x7fff001fee02 = 0xd7;
    *(uint8_t*)0x7fff001fee01 = 0x5c;
    *(uint64_t*)0x7fff001fee00 = v10697;

    // 0x18087ca36: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x53;
    *(uint8_t*)0x7fff001fee0e = 0x22;
    *(uint8_t*)0x7fff001fee0d = 0x68;
    *(uint8_t*)0x7fff001fee0c = 0xab;
    *(uint8_t*)0x7fff001fee0b = 0x7;
    *(uint8_t*)0x7fff001fee0a = 0x6a;
    *(uint8_t*)0x7fff001fee09 = 0xc0;
    *(uint64_t*)0x7fff001fee08 = v10717;

    // 0x18087ca47: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x1a;
    *(uint8_t*)0x7fff001fed66 = 0x42;
    *(uint8_t*)0x7fff001fed65 = 0x83;
    *(uint8_t*)0x7fff001fed64 = 0xc;
    *(uint8_t*)0x7fff001fed63 = 0xc8;
    *(uint8_t*)0x7fff001fed62 = 0x96;
    *(uint8_t*)0x7fff001fed61 = 0x74;
    *(uint64_t*)0x7fff001fed60 = v10737;

    // 0x18087ca5b: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xf2;
    *(uint8_t*)0x7fff001fed76 = 0x7;
    *(uint8_t*)0x7fff001fed75 = 0x2b;
    *(uint8_t*)0x7fff001fed74 = 0xd0;
    *(uint8_t*)0x7fff001fed73 = 0xe1;
    *(uint8_t*)0x7fff001fed72 = 0x11;
    *(uint8_t*)0x7fff001fed71 = 0x36;
    *(uint64_t*)0x7fff001fed70 = v10757;

    // 0x18087ca73: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10795;

    // 0x18087ca88: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v10829;

    // 0x18087cacf: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xeb;
    *(uint8_t*)0x7fff001fedde = 0xe7;
    *(uint8_t*)0x7fff001feddd = 0xfc;
    *(uint8_t*)0x7fff001feddc = 0x53;
    *(uint8_t*)0x7fff001feddb = 0x72;
    *(uint8_t*)0x7fff001fedda = 0xed;
    *(uint8_t*)0x7fff001fedd9 = 0xb6;
    *(uint64_t*)0x7fff001fedd8 = v10924;

    // 0x18087cb13: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10604;

    // 0x18087cb24: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t751;
    *(uint8_t*)0x7fff001fee16 = t752;
    *(uint8_t*)0x7fff001fee15 = t753;
    *(uint8_t*)0x7fff001fee14 = t754;
    *(uint8_t*)0x7fff001fee13 = t755;
    *(uint8_t*)0x7fff001fee12 = t756;
    *(uint8_t*)0x7fff001fee11 = t757;
    *(uint64_t*)0x7fff001fee10 = v11042;

    // 0x18087cb35: mov r10d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t758;

    // 0x18087cb74: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11132;

    // 0x18087cbaa: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fee47 = t759;
    *(uint8_t*)0x7fff001fee46 = t760;
    *(uint8_t*)0x7fff001fee45 = t761;
    *(uint8_t*)0x7fff001fee44 = t762;
    *(uint8_t*)0x7fff001fee43 = t763;
    *(uint8_t*)0x7fff001fee42 = t764;
    *(uint8_t*)0x7fff001fee41 = t765;
    *(uint64_t*)0x7fff001fee40 = v11050;

    // 0x18087cbad: mov qword ptr [rcx + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t766;
    *(uint8_t*)0x7fff001fee7e = t767;
    *(uint8_t*)0x7fff001fee7d = t768;
    *(uint8_t*)0x7fff001fee7c = t769;
    *(uint8_t*)0x7fff001fee7b = t770;
    *(uint8_t*)0x7fff001fee7a = t771;
    *(uint8_t*)0x7fff001fee79 = t772;
    *(uint64_t*)0x7fff001fee78 = v11228;

    // 0x18087cbc2: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t773;
    *(uint8_t*)0x7fff001fee26 = t774;
    *(uint8_t*)0x7fff001fee25 = t775;
    *(uint8_t*)0x7fff001fee24 = t776;
    *(uint8_t*)0x7fff001fee23 = t777;
    *(uint8_t*)0x7fff001fee22 = t778;
    *(uint8_t*)0x7fff001fee21 = t779;
    *(uint64_t*)0x7fff001fee20 = v11264;

    // 0x18087cc62: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t780;
    *(uint8_t*)0x7fff001fedc6 = t781;
    *(uint8_t*)0x7fff001fedc5 = t782;
    *(uint8_t*)0x7fff001fedc4 = t783;
    *(uint8_t*)0x7fff001fedc3 = t784;
    *(uint8_t*)0x7fff001fedc2 = t785;
    *(uint8_t*)0x7fff001fedc1 = t786;
    *(uint64_t*)0x7fff001fedc0 = v11448;

    // 0x18087cc6a: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v11463;

    // 0x18087cc9f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t787;
    *(uint8_t*)0x7fff001fedee = t788;
    *(uint8_t*)0x7fff001feded = t789;
    *(uint8_t*)0x7fff001fedec = t790;
    *(uint8_t*)0x7fff001fedeb = t791;
    *(uint8_t*)0x7fff001fedea = t792;
    *(uint8_t*)0x7fff001fede9 = t793;
    *(uint64_t*)0x7fff001fede8 = v11504;

    // 0x18087cccc: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11571;

    // 0x18087ccee: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11608;

    // 0x18087cd06: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11641;

    // 0x18087cd3d: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t794;
    *(uint8_t*)0x7fff001feebe = t795;
    *(uint8_t*)0x7fff001feebd = t796;
    *(uint8_t*)0x7fff001feebc = t797;
    *(uint8_t*)0x7fff001feebb = t798;
    *(uint8_t*)0x7fff001feeba = t799;
    *(uint8_t*)0x7fff001feeb9 = t800;
    *(uint64_t*)0x7fff001feeb8 = v11720;

    // 0x18087cd74: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t801;
    *(uint8_t*)0x7fff001feec6 = t802;
    *(uint8_t*)0x7fff001feec5 = t803;
    *(uint8_t*)0x7fff001feec4 = t804;
    *(uint8_t*)0x7fff001feec3 = t805;
    *(uint8_t*)0x7fff001feec2 = t806;
    *(uint8_t*)0x7fff001feec1 = t807;
    *(uint64_t*)0x7fff001feec0 = v11825;

    // 0x18087cda3: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t808;
    *(uint8_t*)0x7fff001feee6 = t809;
    *(uint8_t*)0x7fff001feee5 = t810;
    *(uint8_t*)0x7fff001feee4 = t811;
    *(uint8_t*)0x7fff001feee3 = t812;
    *(uint8_t*)0x7fff001feee2 = t813;
    *(uint8_t*)0x7fff001feee1 = t814;
    *(uint64_t*)0x7fff001feee0 = v11868;

    // 0x18087cdf2: mov qword ptr [r12 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x29;
    *(uint8_t*)0x7fff001fef09 = 0x1f;
    *(uint64_t*)0x7fff001fef08 = v11970;

    // 0x18087ce26: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v12059;

    // 0x18087ce65: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t815;
    *(uint8_t*)0x7fff001fef7e = t816;
    *(uint8_t*)0x7fff001fef7d = t817;
    *(uint8_t*)0x7fff001fef7c = t818;
    *(uint8_t*)0x7fff001fef7b = t819;
    *(uint8_t*)0x7fff001fef7a = t820;
    *(uint8_t*)0x7fff001fef79 = t821;
    *(uint64_t*)0x7fff001fef78 = v12152;

    // 0x18087ce71: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v12171;

    // 0x18087ceb2: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12232;

    // 0x18087ced5: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v12263;

    // 0x1803dd11c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xd1;
    *(uint64_t*)0x7fff001fee38 = 0x1803dd121;

    // 0x1803dd129: call 0x1800fc078
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xd1;
    *(uint64_t*)0x7fff001feff8 = 0x1803dd12e;

    // 0x1800fc078: push r15
    *(uint8_t*)0x7fff001feff7 = t822;
    *(uint8_t*)0x7fff001feff6 = t823;
    *(uint8_t*)0x7fff001feff5 = t824;
    *(uint8_t*)0x7fff001feff4 = t825;
    *(uint8_t*)0x7fff001feff3 = t826;
    *(uint8_t*)0x7fff001feff2 = t827;
    *(uint8_t*)0x7fff001feff1 = t828;
    *(uint64_t*)0x7fff001feff0 = v12442;

    // 0x1800fc07a: push r14
    *(uint8_t*)0x7fff001fefef = t829;
    *(uint8_t*)0x7fff001fefee = t830;
    *(uint8_t*)0x7fff001fefed = t831;
    *(uint8_t*)0x7fff001fefec = t832;
    *(uint8_t*)0x7fff001fefeb = t833;
    *(uint8_t*)0x7fff001fefea = t834;
    *(uint8_t*)0x7fff001fefe9 = t835;
    *(uint64_t*)0x7fff001fefe8 = v12446;

    // 0x1800fc07c: push r13
    *(uint8_t*)0x7fff001fefe7 = t836;
    *(uint8_t*)0x7fff001fefe6 = t837;
    *(uint8_t*)0x7fff001fefe5 = t838;
    *(uint8_t*)0x7fff001fefe4 = t839;
    *(uint8_t*)0x7fff001fefe3 = t840;
    *(uint8_t*)0x7fff001fefe2 = t841;
    *(uint8_t*)0x7fff001fefe1 = t842;
    *(uint64_t*)0x7fff001fefe0 = v12466;

    // 0x1800fc07e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v12456;

    // 0x1800fc080: push rsi
    *(uint8_t*)0x7fff001fefd7 = t843;
    *(uint8_t*)0x7fff001fefd6 = t844;
    *(uint8_t*)0x7fff001fefd5 = t845;
    *(uint8_t*)0x7fff001fefd4 = t846;
    *(uint8_t*)0x7fff001fefd3 = t847;
    *(uint8_t*)0x7fff001fefd2 = t848;
    *(uint8_t*)0x7fff001fefd1 = t849;
    *(uint64_t*)0x7fff001fefd0 = v12462;

    // 0x1800fc081: push rdi
    *(uint8_t*)0x7fff001fefcf = t850;
    *(uint8_t*)0x7fff001fefce = t851;
    *(uint8_t*)0x7fff001fefcd = t852;
    *(uint8_t*)0x7fff001fefcc = t853;
    *(uint8_t*)0x7fff001fefcb = t854;
    *(uint8_t*)0x7fff001fefca = t855;
    *(uint8_t*)0x7fff001fefc9 = t856;
    *(uint64_t*)0x7fff001fefc8 = v12420;

    // 0x1800fc082: push rbp
    *(uint8_t*)0x7fff001fefc7 = t857;
    *(uint8_t*)0x7fff001fefc6 = t858;
    *(uint8_t*)0x7fff001fefc5 = t859;
    *(uint8_t*)0x7fff001fefc4 = t860;
    *(uint8_t*)0x7fff001fefc3 = t861;
    *(uint8_t*)0x7fff001fefc2 = t862;
    *(uint8_t*)0x7fff001fefc1 = t863;
    *(uint64_t*)0x7fff001fefc0 = v12476;

    // 0x1800fc083: push rbx
    *(uint8_t*)0x7fff001fefbf = t864;
    *(uint8_t*)0x7fff001fefbe = t865;
    *(uint8_t*)0x7fff001fefbd = t866;
    *(uint8_t*)0x7fff001fefbc = t867;
    *(uint8_t*)0x7fff001fefbb = t868;
    *(uint8_t*)0x7fff001fefba = t869;
    *(uint8_t*)0x7fff001fefb9 = t870;
    *(uint64_t*)0x7fff001fefb8 = v12454;

    // 0x1800fc08b: mov qword ptr [rsp + 0x50], rdx
    *(uint8_t*)0x7fff001fefb7 = t871;
    *(uint8_t*)0x7fff001fefb6 = t872;
    *(uint8_t*)0x7fff001fefb5 = t873;
    *(uint8_t*)0x7fff001fefb4 = t874;
    *(uint8_t*)0x7fff001fefb3 = t875;
    *(uint8_t*)0x7fff001fefb2 = t876;
    *(uint8_t*)0x7fff001fefb1 = t877;
    *(uint64_t*)0x7fff001fefb0 = v12436;

    // 0x1800fc0f8: call r8
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0xf;
    *(uint8_t*)0x7fff001fef59 = 0xc0;
    *(uint64_t*)0x7fff001fef58 = 0x1800fc0fb;

    // 0xcf359eec7bee2c4b: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t878;
    *(uint8_t*)0x67c4e80c98fdbd44 = t878;

    // 0xcf359eec7bee2c4d: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t879;
    *(uint8_t*)0x67c4e80c98fdbd44 = t879;

    // 0xcf359eec7bee2c4f: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t880;
    *(uint8_t*)0x67c4e80c98fdbd44 = t880;

    // 0xcf359eec7bee2c51: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t881;
    *(uint8_t*)0x67c4e80c98fdbd44 = t881;

    // 0xcf359eec7bee2c53: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t882;
    *(uint8_t*)0x67c4e80c98fdbd44 = t882;

    // 0xcf359eec7bee2c55: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t883;
    *(uint8_t*)0x67c4e80c98fdbd44 = t883;

    // 0xcf359eec7bee2c57: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t884;
    *(uint8_t*)0x67c4e80c98fdbd44 = t884;

    // 0xcf359eec7bee2c59: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t885;
    *(uint8_t*)0x67c4e80c98fdbd44 = t885;

    // 0xcf359eec7bee2c5b: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t886;
    *(uint8_t*)0x67c4e80c98fdbd44 = t886;

    // 0xcf359eec7bee2c5d: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t887;
    *(uint8_t*)0x67c4e80c98fdbd44 = t887;

    // 0xcf359eec7bee2c5f: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t888;
    *(uint8_t*)0x67c4e80c98fdbd44 = t888;

    // 0xcf359eec7bee2c61: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t889;
    *(uint8_t*)0x67c4e80c98fdbd44 = t889;

    // 0xcf359eec7bee2c63: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t890;
    *(uint8_t*)0x67c4e80c98fdbd44 = t890;

    // 0xcf359eec7bee2c65: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t891;
    *(uint8_t*)0x67c4e80c98fdbd44 = t891;

    // 0xcf359eec7bee2c67: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t892;
    *(uint8_t*)0x67c4e80c98fdbd44 = t892;

    // 0xcf359eec7bee2c69: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t893;
    *(uint8_t*)0x67c4e80c98fdbd44 = t893;

    // 0xcf359eec7bee2c6b: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t894;
    *(uint8_t*)0x67c4e80c98fdbd44 = t894;

    // 0xcf359eec7bee2c6d: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t895;
    *(uint8_t*)0x67c4e80c98fdbd44 = t895;

    // 0xcf359eec7bee2c6f: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t896;
    *(uint8_t*)0x67c4e80c98fdbd44 = t896;

    // 0xcf359eec7bee2c71: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t897;
    *(uint8_t*)0x67c4e80c98fdbd44 = t897;

    // 0xcf359eec7bee2c73: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t898;
    *(uint8_t*)0x67c4e80c98fdbd44 = t898;

    // 0xcf359eec7bee2c75: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t899;
    *(uint8_t*)0x67c4e80c98fdbd44 = t899;

    // 0xcf359eec7bee2c77: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t900;
    *(uint8_t*)0x67c4e80c98fdbd44 = t900;

    // 0xcf359eec7bee2c79: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t901;
    *(uint8_t*)0x67c4e80c98fdbd44 = t901;

    // 0xcf359eec7bee2c7b: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t902;
    *(uint8_t*)0x67c4e80c98fdbd44 = t902;

    // 0xcf359eec7bee2c7d: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t903;
    *(uint8_t*)0x67c4e80c98fdbd44 = t903;

    // 0xcf359eec7bee2c7f: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t904;
    *(uint8_t*)0x67c4e80c98fdbd44 = t904;

    // 0xcf359eec7bee2c81: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t905;
    *(uint8_t*)0x67c4e80c98fdbd44 = t905;

    // 0xcf359eec7bee2c83: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t906;
    *(uint8_t*)0x67c4e80c98fdbd44 = t906;

    // 0xcf359eec7bee2c85: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t907;
    *(uint8_t*)0x67c4e80c98fdbd44 = t907;

    // 0xcf359eec7bee2c87: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t908;
    *(uint8_t*)0x67c4e80c98fdbd44 = t908;

    // 0xcf359eec7bee2c89: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t909;
    *(uint8_t*)0x67c4e80c98fdbd44 = t909;

    // 0xcf359eec7bee2c8b: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t910;
    *(uint8_t*)0x67c4e80c98fdbd44 = t910;

    // 0xcf359eec7bee2c8d: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t911;
    *(uint8_t*)0x67c4e80c98fdbd44 = t911;

    // 0xcf359eec7bee2c8f: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t912;
    *(uint8_t*)0x67c4e80c98fdbd44 = t912;

    // 0xcf359eec7bee2c91: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t913;
    *(uint8_t*)0x67c4e80c98fdbd44 = t913;

    // 0xcf359eec7bee2c93: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t914;
    *(uint8_t*)0x67c4e80c98fdbd44 = t914;

    // 0xcf359eec7bee2c95: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t915;
    *(uint8_t*)0x67c4e80c98fdbd44 = t915;

    // 0xcf359eec7bee2c97: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t916;
    *(uint8_t*)0x67c4e80c98fdbd44 = t916;

    // 0xcf359eec7bee2c99: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t917;
    *(uint8_t*)0x67c4e80c98fdbd44 = t917;

    // 0xcf359eec7bee2c9b: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t918;
    *(uint8_t*)0x67c4e80c98fdbd44 = t918;
```
