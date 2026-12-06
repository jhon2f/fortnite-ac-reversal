# Devirtualized pseudocode — chain driver_140463377

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140463377` |
| seed | `0x8a3093173d3357c6` |
| insns_emulated | `4000` |
| expected_insns | `1784` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x30517eb8e4477a12` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1683 |
| raw mem_writes | 5755 |
| stmts after lifting | 3210 |
| constant-only writes before fold | 1755 |
| constant-only writes after fold  | 1755 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 1099 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.93 |

## Final register state (meta.final_regs)

```
   rax = 0x30517eb8e447693e
   rcx = 0x7fff001ff040
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x30517eb8e4477a14
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2873)
    t2 = zext<?>(v2880)
    t3 = (v2890 ^ v2888)
    t4 = (v2894 * v2888)
    t5 = (v2905 >> 0x3c)
    t6 = (v2914 >> 0x20)
    t7 = (v2916 >> (zext<64>(extract<7:0>(v2907)) & 0x3f))
    t8 = (v2923 ^ v2901)
    t9 = (v2941 ^ v2939)
   t10 = (v2943 * v2939)
   t11 = (v2954 >> 0x3c)
   t12 = (v2963 >> 0x20)
   t13 = (v2965 >> (zext<64>(extract<7:0>(v2956)) & 0x3f))
   t14 = (v2937 * v2888)
   t15 = (v2972 ^ v2950)
   t16 = (v2983 * v2939)
   t17 = (v2990 ^ v2979)
   t18 = (v3003 ^ v3001)
   t19 = (v3005 * v3001)
   t20 = (v3016 >> 0x3c)
   t21 = (v3025 >> 0x20)
   t22 = (v3027 >> (zext<64>(extract<7:0>(v3018)) & 0x3f))
   t23 = (v3041 ^ v2994)
   t24 = (v3034 ^ v3012)
   t25 = (v3063 * v3001)
   t26 = (v3072 ^ v2979)
   t27 = (v3094 ^ v3087)
   t28 = (v3103 | v3050)
   t29 = concat(0x0, ((v3237 == 1) ? 0x1 : 0x0))
   t30 = (v3243 ^ v3241)
   t31 = (v3245 * v3241)
   t32 = (v3256 >> 0x3c)
   t33 = (v3265 >> 0x20)
   t34 = (v3267 >> (zext<64>(extract<7:0>(v3258)) & 0x3f))
   t35 = (v3274 ^ v3252)
   t36 = (v3281 * v3241)
   t37 = (v3288 ^ v2979)
   t38 = (v3299 ^ v3292)
   t39 = concat(0x0, ((v3306 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3323)
   t41 = (v3359 ^ v3344)
   t42 = (v3361 * v3344)
   t43 = (v3372 >> 0x3c)
   t44 = (v3381 >> 0x20)
   t45 = (v3383 >> (zext<64>(extract<7:0>(v3374)) & 0x3f))
   t46 = (v3346 ^ v3397)
   t47 = (v3399 * v3397)
   t48 = (v3410 >> 0x3c)
   t49 = (v3419 >> 0x20)
   t50 = (v3421 >> (zext<64>(extract<7:0>(v3412)) & 0x3f))
   t51 = (v3390 ^ v3368)
   t52 = (v3435 * v3344)
   t53 = (v3428 ^ v3406)
   t54 = (v3446 * v3397)
   t55 = (v3453 ^ v3442)
   t56 = (v3464 ^ v3457)
   t57 = (v3484 * v3466)
   t58 = (v3486 + v2049)
   t59 = (v3511 * v3509)
   t60 = (v3513 + v2390)
   t61 = (v5735 * v4160)
   t62 = zext<?>(v5752)
   t63 = (v5791 * v5773)
   t64 = (v5797 - v5793)
   t65 = (v5793 + v3206)
   t66 = (v6291 ^ v6289)
   t67 = (v6293 * v6289)
   t68 = (v6304 >> 0x3c)
   t69 = (v6313 >> 0x20)
   t70 = (v6315 >> (zext<64>(extract<7:0>(v6306)) & 0x3f))
   t71 = (v6322 ^ v6300)
   t72 = (v6329 * v6289)
   t73 = (v6336 ^ v2979)
   t74 = (v6464 + v6347)
   t75 = (v6476 * v6466)
   t76 = (v6822 - v6482)
   t77 = (v6843 + v6824)
   t78 = (v7252 - v7259)
   t79 = (v7269 + v7261)
   t80 = (v7563 - v7555)
   t81 = (v7565 * v5753)
   t82 = (v7555 + v7573)
   t83 = -(v7577)
   t84 = (v6466 - v7555)
   t85 = (v7617 - v7573)
   t86 = (v7741 - v7555)
   t87 = (v7743 - v7573)
   t88 = (v7775 + v7767)
   t89 = (v7836 + v7828)
   t90 = (v8229 - v7555)
   t91 = (v8231 - v7573)
   t92 = (v8263 - v8133)
   t93 = (v8279 + v8271)
   t94 = (v8289 + v4095)
   t95 = (v8307 + v7573)
   t96 = (v8331 + v8133)
   t97 = (v8339 + v8351)
   t98 = (v8393 - v8391)
   t99 = (v8395 - v8384)
  t100 = (v8413 + v8411)
  t101 = (v8504 * v8506)
  t102 = zext<?>(v8513)
  t103 = (v8516 * v8514)
  t104 = (v8522 * v8514)
  t105 = (v8508 + v8524)
  t106 = (v8538 * v8528)
  t107 = (v8544 * v8506)
  t108 = (v8550 - v8540)
  t109 = (v8552 + v8546)
  t110 = (v8518 + v8540)
  t111 = (v8506 - v8584)
  t112 = (v8592 + v8524)
  t113 = (v8528 - v8584)
  t114 = (v8632 * v8634)
  t115 = (v8584 + v8640)
  t116 = (v8608 - v8640)
  t117 = -(v8642)
  t118 = (v8666 - v8636)
  t119 = (v8736 - v8712)
  t120 = (v8728 + v8712)
  t121 = (v8798 + v8813)
  t122 = zext<?>(v8880)
  t123 = zext<?>(v8906)
  t124 = (v8934 | v8907)
  t125 = (v8950 * v8943)
  t126 = (v8956 + v8952)
  t127 = (v8966 * v4134)
  t128 = (v9084 * v8536)
  t129 = (v9090 * v9086)
  t130 = (v9092 + v9080)
  t131 = (v9104 * v9086)
  t132 = (v9112 + v9106)
  t133 = (v9164 * v9166)
  t134 = (v9168 + v9160)
  t135 = (v9180 * v9166)
  t136 = (v9182 + v9160)
  t137 = (v9194 * v9166)
  t138 = (v9196 + v9160)
  t139 = (v9160 + v9166)
  t140 = (v9150 + v9138)
  t141 = (v9156 + v9138)
  t142 = (v9172 + v9138)
  t143 = (v9186 + v9138)
  t144 = (v9200 + v9138)
  t145 = (v9208 + v9138)
  t146 = (v9276 * v8860)
  t147 = (v9268 + v9316)
  t148 = (v9284 - v9316)
  t149 = (v9292 - v9316)
  t150 = (v9300 - v9316)
  t151 = (v9308 - v9316)
  t152 = (v9450 + v9432)
  t153 = (v9483 + v9473)
  t154 = concat(extract<63:8>(v9481), ~(extract<7:0>(v9481)))
  t155 = concat(0x0, (0x1 & ~(extract<7:0>(v9481))))
  t156 = concat(0x0, ((0x1 & ~(extract<7:0>(v9481))) & v8903))
  t157 = zext<?>(v9539)
  t158 = zext<?>(v9542)
  t159 = (v9550 * v9485)
  t160 = (v9473 + v4160)
  t161 = (v9561 - v9557)
  t162 = (v9557 + v9464)
  t163 = (v9585 + v9577)
  t164 = (v9587 + v9595)
  t165 = (v9626 * v8878)
  t166 = (v9634 * v9630)
  t167 = (v9636 + v9622)
  t168 = (v9648 * v9630)
  t169 = (v9656 + v9650)
  t170 = (v9692 + v9680)
  t171 = (v9698 + v9680)
  t172 = (v9732 + v9680)
  t173 = (v9740 + v9680)
  t174 = (v9748 + v9680)
  t175 = (v9758 + v9680)
  t176 = (v9766 + v9680)
  t177 = (v9842 * v5753)
  t178 = (v9834 + v9890)
  t179 = (v9850 - v9890)
  t180 = (v9858 - v9890)
  t181 = (v9866 - v9890)
  t182 = (v9874 - v9890)
  t183 = (v9882 - v9890)
  t184 = (v10030 + v10054)
  t185 = (v10046 - v10054)
  t186 = (v10094 * v10088)
  t187 = (v10100 * v10096)
  t188 = (v10102 + v10090)
  t189 = (v10114 * v10096)
  t190 = (v10122 + v10116)
  t191 = (v10130 + v10156)
  t192 = (v10136 + v10156)
  t193 = (v10140 + v10156)
  t194 = (v10252 * v5753)
  t195 = (v10260 - v10300)
  t196 = (v10268 - v10300)
  t197 = (v10276 - v10300)
  t198 = (v10284 - v10300)
  t199 = (v10292 + v10300)
  t200 = (v10422 + v10430)
  t201 = (v10604 * v10606)
  t202 = (v10620 * v10606)
  t203 = (v10634 * v10606)
  t204 = (v10912 * v3324)
  t205 = (v10926 - v10930)
  t206 = -(v10955)
  t207 = (v11029 * v11021)
  t208 = (v11035 - v11031)
  t209 = (v11055 - v11031)
  t210 = (v11081 - v11031)
  t211 = (v11021 - v11097)
  t212 = (v11117 + v11097)
  t213 = (v11155 - v11171)
  t214 = (v11163 + v11171)
  t215 = (v11232 * v11234)
  t216 = (v11244 * v11240)
  t217 = (v11240 * v11250)
  t218 = (v11252 + v11236)
  t219 = (v11264 * v11234)
  t220 = (v11234 * v11250)
  t221 = (v11266 + v11246)
  t222 = (v11282 * v11284)
  t223 = (v11246 - v11286)
  t224 = (v11270 + v11290)
  t225 = (v11256 + v11310)
  t226 = (v11274 - v11310)
  t227 = (v11362 + v11346)
  t228 = (v11374 * v3466)
  t229 = (v11380 + v3490)
  t230 = (v11390 | v3043)
  t231 = (v11392 | v3096)
  t232 = concat(0x7fff001fee, ((v11404 == 0) ? 0x1 : 0x0))
  t233 = (v11541 + v6340)
  t234 = (v11551 * v11553)
  t235 = (v11553 * v11543)
  t236 = (v11563 - v11559)
  t237 = (v11573 + v11565)
  t238 = (v11555 + v11597)
  t239 = (v11613 + v11605)
  t240 = (v11627 - v11589)
  t241 = (v11629 * v11284)
  t242 = (v11649 + v11641)
  t243 = (v11651 + 0x3e690)
  t244 = (v11659 * v11284)
  t245 = (v11589 + v11637)
  t246 = -(v11684)
  t247 = (v11641 - v11667)
  t248 = concat(0x0, ((v11404 == 0) ? 0x1 : 0x0))
  t249 = zext<?>(v11733)
  t250 = zext<?>(v11736)
  t251 = concat(0x7fff001fee, (((v11404 == 0) ? 0x1 : 0x0) | v8903))
  t252 = zext<?>(v11752)
  t253 = zext<?>(v11755)
  t254 = (v11756 | v8916)
  t255 = (v11763 * v11382)
  t256 = (v11774 + v11376)
  t257 = (v11776 + v11770)
  t258 = (v11543 - v11589)
  t259 = (v11805 - v11637)
  t260 = (v11835 - v11589)
  t261 = (v11837 - v11637)
  t262 = (v11871 + v11869)
  t263 = (v11881 - v11589)
  t264 = (v11883 - v11637)
  t265 = (v11931 + v11929)
  t266 = (v11682 + v4095)
  t267 = (v11973 + v11965)
  t268 = (v12020 + v12012)
  t269 = (v11597 + v12034)
  t270 = (v12064 + v12056)
  t271 = (v12056 - v12074)
  t272 = (v12086 + v12078)
  t273 = (v12108 + v11667)
  t274 = (v12140 + v12074)
  t275 = (v12164 + v12156)
  t276 = (v12166 + v8361)
  t277 = extract<63:56>(v2048)
  t278 = extract<55:48>(v2048)
  t279 = extract<47:40>(v2048)
  t280 = extract<39:32>(v2048)
  t281 = extract<31:24>(v2048)
  t282 = extract<23:16>(v2048)
  t283 = extract<15:8>(v2048)
  t284 = extract<63:56>(v2050)
  t285 = extract<55:48>(v2050)
  t286 = extract<47:40>(v2050)
  t287 = extract<39:32>(v2050)
  t288 = extract<31:24>(v2050)
  t289 = extract<23:16>(v2050)
  t290 = extract<15:8>(v2050)
  t291 = extract<63:56>(v2054)
  t292 = extract<55:48>(v2054)
  t293 = extract<47:40>(v2054)
  t294 = extract<39:32>(v2054)
  t295 = extract<31:24>(v2054)
  t296 = extract<23:16>(v2054)
  t297 = extract<15:8>(v2054)
  t298 = extract<63:56>(v2058)
  t299 = extract<55:48>(v2058)
  t300 = extract<47:40>(v2058)
  t301 = extract<39:32>(v2058)
  t302 = extract<31:24>(v2058)
  t303 = extract<23:16>(v2058)
  t304 = extract<15:8>(v2058)
  t305 = extract<63:56>(v2056)
  t306 = extract<55:48>(v2056)
  t307 = extract<47:40>(v2056)
  t308 = extract<39:32>(v2056)
  t309 = extract<31:24>(v2056)
  t310 = extract<23:16>(v2056)
  t311 = extract<15:8>(v2056)
  t312 = extract<63:56>(v2051)
  t313 = extract<55:48>(v2051)
  t314 = extract<47:40>(v2051)
  t315 = extract<39:32>(v2051)
  t316 = extract<31:24>(v2051)
  t317 = extract<23:16>(v2051)
  t318 = extract<15:8>(v2051)
  t319 = extract<63:56>(v2053)
  t320 = extract<55:48>(v2053)
  t321 = extract<47:40>(v2053)
  t322 = extract<39:32>(v2053)
  t323 = extract<31:24>(v2053)
  t324 = extract<23:16>(v2053)
  t325 = extract<15:8>(v2053)
  t326 = extract<63:56>(v2055)
  t327 = extract<55:48>(v2055)
  t328 = extract<47:40>(v2055)
  t329 = extract<39:32>(v2055)
  t330 = extract<31:24>(v2055)
  t331 = extract<23:16>(v2055)
  t332 = extract<15:8>(v2055)
  t333 = extract<63:56>(v2057)
  t334 = extract<55:48>(v2057)
  t335 = extract<47:40>(v2057)
  t336 = extract<39:32>(v2057)
  t337 = extract<31:24>(v2057)
  t338 = extract<23:16>(v2057)
  t339 = extract<15:8>(v2057)
  t340 = extract<63:56>(v2403)
  t341 = extract<55:48>(v2403)
  t342 = extract<47:40>(v2403)
  t343 = extract<39:32>(v2403)
  t344 = extract<31:24>(v2403)
  t345 = extract<23:16>(v2403)
  t346 = extract<15:8>(v2403)
  t347 = extract<63:56>(v2059)
  t348 = extract<55:48>(v2059)
  t349 = extract<47:40>(v2059)
  t350 = extract<39:32>(v2059)
  t351 = extract<31:24>(v2059)
  t352 = extract<23:16>(v2059)
  t353 = extract<15:8>(v2059)
  t354 = extract<63:56>(v2049)
  t355 = extract<55:48>(v2049)
  t356 = extract<47:40>(v2049)
  t357 = extract<39:32>(v2049)
  t358 = extract<31:24>(v2049)
  t359 = extract<23:16>(v2049)
  t360 = extract<15:8>(v2049)
  t361 = extract<63:56>(v2792)
  t362 = extract<55:48>(v2792)
  t363 = extract<47:40>(v2792)
  t364 = extract<39:32>(v2792)
  t365 = extract<31:24>(v2792)
  t366 = extract<23:16>(v2792)
  t367 = extract<15:8>(v2792)
  t368 = (extract<31:0>(v2792) * 0x60b30127)
  t369 = (v2873 & 0xffff)
  t370 = extract<63:56>(v3043)
  t371 = extract<55:48>(v3043)
  t372 = extract<47:40>(v3043)
  t373 = extract<39:32>(v3043)
  t374 = extract<31:24>(v3043)
  t375 = extract<23:16>(v3043)
  t376 = extract<15:8>(v3043)
  t377 = extract<63:56>(v2979)
  t378 = extract<55:48>(v2979)
  t379 = extract<47:40>(v2979)
  t380 = extract<39:32>(v2979)
  t381 = extract<31:24>(v2979)
  t382 = extract<23:16>(v2979)
  t383 = extract<15:8>(v2979)
  t384 = extract<63:56>(v3096)
  t385 = extract<55:48>(v3096)
  t386 = extract<47:40>(v3096)
  t387 = extract<39:32>(v3096)
  t388 = extract<31:24>(v3096)
  t389 = extract<23:16>(v3096)
  t390 = extract<15:8>(v3096)
  t391 = extract<63:56>(v3301)
  t392 = extract<55:48>(v3301)
  t393 = extract<47:40>(v3301)
  t394 = extract<39:32>(v3301)
  t395 = extract<31:24>(v3301)
  t396 = extract<23:16>(v3301)
  t397 = extract<15:8>(v3301)
  t398 = (extract<31:0>(v3321) & extract<31:0>(v3239))
  t399 = extract<63:56>(v3324)
  t400 = extract<55:48>(v3324)
  t401 = extract<47:40>(v3324)
  t402 = extract<39:32>(v3324)
  t403 = extract<31:24>(v3323)
  t404 = extract<23:16>(v3323)
  t405 = extract<15:8>(v3323)
  t406 = extract<63:56>(v2892)
  t407 = extract<55:48>(v2892)
  t408 = extract<47:40>(v2892)
  t409 = extract<39:32>(v2892)
  t410 = extract<31:24>(v2880)
  t411 = extract<23:16>(v2880)
  t412 = extract<15:8>(v2880)
  t413 = extract<63:56>(v3466)
  t414 = extract<55:48>(v3466)
  t415 = extract<47:40>(v3466)
  t416 = extract<39:32>(v3466)
  t417 = extract<31:24>(v3466)
  t418 = extract<23:16>(v3466)
  t419 = extract<15:8>(v3466)
  t420 = extract<63:56>(v3490)
  t421 = extract<55:48>(v3490)
  t422 = extract<47:40>(v3490)
  t423 = extract<39:32>(v3490)
  t424 = extract<31:24>(v3490)
  t425 = extract<23:16>(v3490)
  t426 = extract<15:8>(v3490)
  t427 = extract<63:56>(v3517)
  t428 = extract<55:48>(v3517)
  t429 = extract<47:40>(v3517)
  t430 = extract<39:32>(v3517)
  t431 = extract<31:24>(v3517)
  t432 = extract<23:16>(v3517)
  t433 = extract<15:8>(v3517)
  t434 = extract<63:56>(v4108)
  t435 = extract<55:48>(v4108)
  t436 = extract<47:40>(v4108)
  t437 = extract<39:32>(v4108)
  t438 = extract<31:24>(v4108)
  t439 = extract<23:16>(v4108)
  t440 = extract<15:8>(v4108)
  t441 = extract<63:56>(v4121)
  t442 = extract<55:48>(v4121)
  t443 = extract<47:40>(v4121)
  t444 = extract<39:32>(v4121)
  t445 = extract<31:24>(v4121)
  t446 = extract<23:16>(v4121)
  t447 = extract<15:8>(v4121)
  t448 = extract<63:56>(v4147)
  t449 = extract<55:48>(v4147)
  t450 = extract<47:40>(v4147)
  t451 = extract<39:32>(v4147)
  t452 = extract<31:24>(v4147)
  t453 = extract<23:16>(v4147)
  t454 = extract<15:8>(v4147)
  t455 = extract<63:56>(v4160)
  t456 = extract<55:48>(v4160)
  t457 = extract<47:40>(v4160)
  t458 = extract<39:32>(v4160)
  t459 = extract<31:24>(v4160)
  t460 = extract<23:16>(v4160)
  t461 = extract<15:8>(v4160)
  t462 = extract<63:56>(v4175)
  t463 = extract<55:48>(v4175)
  t464 = extract<47:40>(v4175)
  t465 = extract<39:32>(v4175)
  t466 = extract<31:24>(v4175)
  t467 = extract<23:16>(v4175)
  t468 = extract<15:8>(v4175)
  t469 = extract<63:56>(v5737)
  t470 = extract<55:48>(v5737)
  t471 = extract<47:40>(v5737)
  t472 = extract<39:32>(v5737)
  t473 = extract<31:24>(v5737)
  t474 = extract<23:16>(v5737)
  t475 = extract<15:8>(v5737)
  t476 = (extract<31:0>(v5737) & 0x1)
  t477 = extract<63:56>(v5753)
  t478 = extract<55:48>(v5753)
  t479 = extract<47:40>(v5753)
  t480 = extract<39:32>(v5753)
  t481 = extract<31:24>(v5752)
  t482 = extract<23:16>(v5752)
  t483 = extract<15:8>(v5752)
  t484 = extract<63:56>(v5773)
  t485 = extract<55:48>(v5773)
  t486 = extract<47:40>(v5773)
  t487 = extract<39:32>(v5773)
  t488 = extract<63:56>(v5807)
  t489 = extract<55:48>(v5807)
  t490 = extract<47:40>(v5807)
  t491 = extract<39:32>(v5807)
  t492 = extract<31:24>(v5807)
  t493 = extract<23:16>(v5807)
  t494 = extract<15:8>(v5807)
  t495 = extract<63:56>(v6340)
  t496 = extract<55:48>(v6340)
  t497 = extract<47:40>(v6340)
  t498 = extract<39:32>(v6340)
  t499 = extract<31:24>(v6340)
  t500 = extract<23:16>(v6340)
  t501 = extract<15:8>(v6340)
  t502 = extract<63:56>(v6482)
  t503 = extract<55:48>(v6482)
  t504 = extract<47:40>(v6482)
  t505 = extract<39:32>(v6482)
  t506 = extract<31:24>(v6482)
  t507 = extract<23:16>(v6482)
  t508 = extract<15:8>(v6482)
  t509 = extract<63:56>(v7555)
  t510 = extract<55:48>(v7555)
  t511 = extract<47:40>(v7555)
  t512 = extract<39:32>(v7555)
  t513 = extract<31:24>(v7555)
  t514 = extract<23:16>(v7555)
  t515 = extract<15:8>(v7555)
  t516 = extract<63:56>(v8361)
  t517 = extract<55:48>(v8361)
  t518 = extract<47:40>(v8361)
  t519 = extract<39:32>(v8361)
  t520 = extract<31:24>(v8361)
  t521 = extract<23:16>(v8361)
  t522 = extract<15:8>(v8361)
  t523 = extract<15:0>(v8508)
  t524 = zext<?>(v8512)
  t525 = extract<63:56>(v8830)
  t526 = extract<55:48>(v8830)
  t527 = extract<47:40>(v8830)
  t528 = extract<39:32>(v8830)
  t529 = extract<31:24>(v8830)
  t530 = extract<23:16>(v8830)
  t531 = extract<15:8>(v8830)
  t532 = extract<7:0>(v5752)
  t533 = (v5752 | v3323)
  t534 = (v8880 & 0x1)
  t535 = extract<63:56>(v9007)
  t536 = extract<55:48>(v9007)
  t537 = extract<47:40>(v9007)
  t538 = extract<39:32>(v9007)
  t539 = extract<31:24>(v9007)
  t540 = extract<23:16>(v9007)
  t541 = extract<15:8>(v9007)
  t542 = ((0x1 & ~(extract<7:0>(v9481))) & v8903)
  t543 = zext<?>(v9538)
  t544 = (v9539 & v3323)
  t545 = extract<63:56>(v9599)
  t546 = extract<55:48>(v9599)
  t547 = extract<47:40>(v9599)
  t548 = extract<39:32>(v9599)
  t549 = extract<31:24>(v9599)
  t550 = extract<23:16>(v9599)
  t551 = extract<15:8>(v9599)
  t552 = extract<63:56>(v10930)
  t553 = extract<55:48>(v10930)
  t554 = extract<47:40>(v10930)
  t555 = extract<39:32>(v10930)
  t556 = extract<31:24>(v10930)
  t557 = extract<23:16>(v10930)
  t558 = extract<15:8>(v10930)
  t559 = extract<63:56>(v11408)
  t560 = extract<55:48>(v11408)
  t561 = extract<47:40>(v11408)
  t562 = extract<39:32>(v11408)
  t563 = extract<31:24>(v11408)
  t564 = extract<23:16>(v11408)
  t565 = extract<15:8>(v11408)
  t566 = extract<63:56>(v11434)
  t567 = extract<55:48>(v11434)
  t568 = extract<47:40>(v11434)
  t569 = extract<39:32>(v11434)
  t570 = extract<31:24>(v11434)
  t571 = extract<23:16>(v11434)
  t572 = extract<15:8>(v11434)
  t573 = extract<63:56>(v11447)
  t574 = extract<55:48>(v11447)
  t575 = extract<47:40>(v11447)
  t576 = extract<39:32>(v11447)
  t577 = extract<31:24>(v11447)
  t578 = extract<23:16>(v11447)
  t579 = extract<15:8>(v11447)
  t580 = extract<63:56>(v9454)
  t581 = extract<55:48>(v9454)
  t582 = extract<47:40>(v9454)
  t583 = extract<39:32>(v9454)
  t584 = extract<31:24>(v9454)
  t585 = extract<23:16>(v9454)
  t586 = extract<15:8>(v9454)
  t587 = extract<63:56>(v11471)
  t588 = extract<55:48>(v11471)
  t589 = extract<47:40>(v11471)
  t590 = extract<39:32>(v11471)
  t591 = extract<31:24>(v11471)
  t592 = extract<23:16>(v11471)
  t593 = extract<15:8>(v11471)
  t594 = extract<63:56>(v10078)
  t595 = extract<55:48>(v10078)
  t596 = extract<47:40>(v10078)
  t597 = extract<39:32>(v10078)
  t598 = extract<31:24>(v10078)
  t599 = extract<23:16>(v10078)
  t600 = extract<15:8>(v10078)
  t601 = extract<63:56>(v10434)
  t602 = extract<55:48>(v10434)
  t603 = extract<47:40>(v10434)
  t604 = extract<39:32>(v10434)
  t605 = extract<31:24>(v10434)
  t606 = extract<23:16>(v10434)
  t607 = extract<15:8>(v10434)
  t608 = extract<63:56>(v10892)
  t609 = extract<55:48>(v10892)
  t610 = extract<47:40>(v10892)
  t611 = extract<39:32>(v10892)
  t612 = extract<31:24>(v10892)
  t613 = extract<23:16>(v10892)
  t614 = extract<15:8>(v10892)
  t615 = extract<63:56>(v11203)
  t616 = extract<55:48>(v11203)
  t617 = extract<47:40>(v11203)
  t618 = extract<39:32>(v11203)
  t619 = extract<31:24>(v11203)
  t620 = extract<23:16>(v11203)
  t621 = extract<15:8>(v11203)
  t622 = extract<63:56>(v11366)
  t623 = extract<55:48>(v11366)
  t624 = extract<47:40>(v11366)
  t625 = extract<39:32>(v11366)
  t626 = extract<31:24>(v11366)
  t627 = extract<23:16>(v11366)
  t628 = extract<15:8>(v11366)
  t629 = extract<63:56>(v11667)
  t630 = extract<55:48>(v11667)
  t631 = extract<47:40>(v11667)
  t632 = extract<39:32>(v11667)
  t633 = extract<31:24>(v11667)
  t634 = extract<23:16>(v11667)
  t635 = extract<15:8>(v11667)
  t636 = ((v11404 == 0) ? 0x1 : 0x0)
  t637 = zext<?>(v11732)
  t638 = (v11733 | v5752)
  t639 = (((v11404 == 0) ? 0x1 : 0x0) | v8903)
  t640 = zext<?>(v11751)
  t641 = (v11752 & v11736)
  t642 = extract<63:56>(v11784)
  t643 = extract<55:48>(v11784)
  t644 = extract<47:40>(v11784)
  t645 = extract<39:32>(v11784)
  t646 = extract<31:24>(v11784)
  t647 = extract<23:16>(v11784)
  t648 = extract<15:8>(v11784)
  t649 = extract<63:56>(v11989)
  t650 = extract<55:48>(v11989)
  t651 = extract<47:40>(v11989)
  t652 = extract<39:32>(v11989)
  t653 = extract<31:24>(v11989)
  t654 = extract<23:16>(v11989)
  t655 = extract<15:8>(v11989)
  t656 = extract<7:0>(v12240)
  t657 = (0x2 * extract<7:0>(v12240))
  t658 = (0x3 * extract<7:0>(v12240))
  t659 = (0x4 * extract<7:0>(v12240))
  t660 = (0x5 * extract<7:0>(v12240))
  t661 = (0x6 * extract<7:0>(v12240))
  t662 = (0x7 * extract<7:0>(v12240))
  t663 = (0x8 * extract<7:0>(v12240))
  t664 = (0x9 * extract<7:0>(v12240))
  t665 = (0xa * extract<7:0>(v12240))
  t666 = (0xb * extract<7:0>(v12240))
  t667 = (0xc * extract<7:0>(v12240))
  t668 = (0xd * extract<7:0>(v12240))
  t669 = (0xe * extract<7:0>(v12240))
  t670 = (0xf * extract<7:0>(v12240))
  t671 = (0x10 * extract<7:0>(v12240))
  t672 = (0x11 * extract<7:0>(v12240))
  t673 = (0x12 * extract<7:0>(v12240))
  t674 = (0x13 * extract<7:0>(v12240))
  t675 = (0x14 * extract<7:0>(v12240))
  t676 = (0x15 * extract<7:0>(v12240))
  t677 = (0x16 * extract<7:0>(v12240))
  t678 = (0x17 * extract<7:0>(v12240))
  t679 = (0x18 * extract<7:0>(v12240))
  t680 = (0x19 * extract<7:0>(v12240))
  t681 = (0x1a * extract<7:0>(v12240))
  t682 = (0x1b * extract<7:0>(v12240))
  t683 = (0x1c * extract<7:0>(v12240))
  t684 = (0x1d * extract<7:0>(v12240))
  t685 = (0x1e * extract<7:0>(v12240))
  t686 = (0x1f * extract<7:0>(v12240))
  t687 = (0x20 * extract<7:0>(v12240))
  t688 = (0x21 * extract<7:0>(v12240))
  t689 = (0x22 * extract<7:0>(v12240))
  t690 = (0x23 * extract<7:0>(v12240))
  t691 = (0x24 * extract<7:0>(v12240))
  t692 = (0x25 * extract<7:0>(v12240))
  t693 = (0x26 * extract<7:0>(v12240))
  t694 = (0x27 * extract<7:0>(v12240))
  t695 = (0x28 * extract<7:0>(v12240))
  t696 = (0x29 * extract<7:0>(v12240))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140045546: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141623fea: mov rbp, rsp
    rbp = v2770;

    // 0x141623ff4: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141624003: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141624040: mov rbx, rsi
    rbx = v2858;

    // 0x141624047: imul ecx, ecx, 0x60b30127
    rcx = t1;

    // 0x141624052: and ecx, eax
    rcx = t2;

    // 0x14162405e: mov rdx, rcx
    rdx = v2881;

    // 0x141624061: mov r9, rcx
    r9 = v2881;

    // 0x141624064: xor rdx, rax
    rdx = t3;

    // 0x141624067: imul rdx, rax
    rdx = t4;

    // 0x14162406b: mov rcx, rdx
    rcx = v2901;

    // 0x14162406e: shr rcx, 0x3c
    rcx = t5;

    // 0x141624072: mov rsi, rdx
    rsi = v2901;

    // 0x141624075: shr rsi, 0x20
    rsi = t6;

    // 0x141624079: shr rsi, cl
    rsi = t7;

    // 0x14162407c: xor rsi, rdx
    rsi = t8;

    // 0x14162407f: mov r8, rsi
    r8 = v2930;

    // 0x14162408c: mov rdi, r9
    rdi = v2892;

    // 0x14162408f: xor rdi, rsi
    rdi = t9;

    // 0x141624092: imul rdi, rsi
    rdi = t10;

    // 0x141624096: mov rcx, rdi
    rcx = v2950;

    // 0x141624099: shr rcx, 0x3c
    rcx = t11;

    // 0x14162409d: mov rdx, rdi
    rdx = v2950;

    // 0x1416240a0: shr rdx, 0x20
    rdx = t12;

    // 0x1416240a4: shr rdx, cl
    rdx = t13;

    // 0x1416240a7: imul r8, rax
    r8 = t14;

    // 0x1416240ab: xor rdx, rdi
    rdx = t15;

    // 0x1416240ae: imul rdx, rsi
    rdx = t16;

    // 0x1416240b2: xor rdx, r8
    rdx = t17;

    // 0x1416240bf: mov rsi, r9
    rsi = v2892;

    // 0x1416240c2: xor rsi, rax
    rsi = t18;

    // 0x1416240c5: imul rsi, rax
    rsi = t19;

    // 0x1416240c9: mov rcx, rsi
    rcx = v3012;

    // 0x1416240cc: shr rcx, 0x3c
    rcx = t20;

    // 0x1416240d0: mov rdi, rsi
    rdi = v3012;

    // 0x1416240d3: shr rdi, 0x20
    rdi = t21;

    // 0x1416240d7: shr rdi, cl
    rdi = t22;

    // 0x1416240e4: xor rcx, rdx
    rcx = t23;

    // 0x1416240e7: mov rdx, rcx
    rdx = v3043;

    // 0x1416240f1: xor rdi, rsi
    rdi = t24;

    // 0x1416240f4: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1416240fc: imul rdi, rax
    rdi = t25;

    // 0x141624104: xor rdi, r8
    rdi = t26;

    // 0x141624111: xor rax, rdi
    rax = t27;

    // 0x141624114: mov rcx, rax
    rcx = v3096;

    // 0x14162412c: mov rax, rdi
    rax = v3118;

    // 0x141624147: imul rax, rbx
    rax = v3160;

    // 0x14162415c: mov rbx, rsi
    rbx = v3070;

    // 0x141624168: or rcx, rdx
    rcx = t28;

    // 0x14162416b: sete al
    rax = t29;

    // 0x141624178: mov rsi, r9
    rsi = v2892;

    // 0x14162417b: xor rsi, rdx
    rsi = t30;

    // 0x14162417e: imul rsi, rdx
    rsi = t31;

    // 0x141624182: mov rcx, rsi
    rcx = v3252;

    // 0x141624185: shr rcx, 0x3c
    rcx = t32;

    // 0x141624189: mov rdi, rsi
    rdi = v3252;

    // 0x14162418c: shr rdi, 0x20
    rdi = t33;

    // 0x141624190: shr rdi, cl
    rdi = t34;

    // 0x141624193: xor rdi, rsi
    rdi = t35;

    // 0x141624196: imul rdi, rdx
    rdi = t36;

    // 0x14162419a: xor rdi, r8
    rdi = t37;

    // 0x1416241a7: xor rcx, rdi
    rcx = t38;

    // 0x1416241b6: sete cl
    rcx = t39;

    // 0x1416241b9: and ecx, eax
    rcx = t40;

    // 0x1416241bb: mov r10, rcx
    r10 = v3324;

    // 0x1416241cc: mov r8, r9
    r8 = v2892;

    // 0x1416241d3: mov rsi, r9
    rsi = v2892;

    // 0x1416241d6: xor rsi, rax
    rsi = t41;

    // 0x1416241d9: imul rsi, rax
    rsi = t42;

    // 0x1416241dd: mov rcx, rsi
    rcx = v3368;

    // 0x1416241e0: shr rcx, 0x3c
    rcx = t43;

    // 0x1416241e4: mov rdx, rsi
    rdx = v3368;

    // 0x1416241e7: shr rdx, 0x20
    rdx = t44;

    // 0x1416241eb: shr rdx, cl
    rdx = t45;

    // 0x1416241f8: xor r8, rdi
    r8 = t46;

    // 0x1416241fb: imul r8, rdi
    r8 = t47;

    // 0x1416241ff: mov rcx, r8
    rcx = v3406;

    // 0x141624202: shr rcx, 0x3c
    rcx = t48;

    // 0x141624206: mov r9, r8
    r9 = v3406;

    // 0x141624209: shr r9, 0x20
    r9 = t49;

    // 0x14162420d: shr r9, cl
    r9 = t50;

    // 0x141624210: xor rdx, rsi
    rdx = t51;

    // 0x141624213: imul rdx, rax
    rdx = t52;

    // 0x141624217: xor r9, r8
    r9 = t53;

    // 0x14162421a: imul r9, rdi
    r9 = t54;

    // 0x14162421e: xor r9, rdx
    r9 = t55;

    // 0x14162422b: xor rax, r9
    rax = t56;

    // 0x14162423f: imul rcx, rax
    rcx = t57;

    // 0x141624243: add rcx, qword ptr [r12 + 0x170]
    rcx = t58;

    // 0x14162425c: mov rax, r10
    rax = v3331;

    // 0x14162425f: imul rax, rcx
    rax = t59;

    // 0x141624263: add rax, qword ptr [r12 + 0xc0]
    rax = t60;

    // 0x14162429e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141624304: mov r12, rsi
    r12 = v3701;

    // 0x141624307: xor r12, rdx
    r12 = v3703;

    // 0x14162430e: mov rcx, r12
    rcx = v3725;

    // 0x141624315: mov rdi, r12
    rdi = v3725;

    // 0x141624333: mov r12, rsi
    r12 = v3701;

    // 0x141624336: xor r12, rax
    r12 = v3772;

    // 0x14162433d: mov rcx, r12
    rcx = v3783;

    // 0x141624344: mov rdx, r12
    rdx = v3783;

    // 0x14162436f: mov r10, rsi
    r10 = v3701;

    // 0x141624379: xor r10, r12
    r10 = v3839;

    // 0x141624380: mov rcx, r10
    rcx = v3861;

    // 0x141624387: mov rdi, r10
    rdi = v3861;

    // 0x1416243a5: xor rsi, r10
    rsi = v3908;

    // 0x1416243ac: mov rcx, rsi
    rcx = v3917;

    // 0x1416243b3: mov r12, rsi
    r12 = v3917;

    // 0x14162440d: sub r9, rax
    r9 = v4049;

    // 0x141624413: add r15, rax
    r15 = v4065;

    // 0x141624416: imul r9, qword ptr [rbp - 0x18]
    r9 = v4057;

    // 0x14162441e: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2673;

    // 0x141624425: mov rax, qword ptr [rbx]
    rax = v2710;

    // 0x14162442f: mov rax, qword ptr [rbx + 8]
    rax = v2048;

    // 0x14162443a: mov rax, qword ptr [rbx + 0x30]
    rax = v2050;

    // 0x14162444d: mov rax, qword ptr [rbx + 0x88]
    rax = v2058;

    // 0x14162445b: mov rax, qword ptr [rbx + 0xe8]
    rax = v2051;

    // 0x141624470: mov rax, qword ptr [rbx + 0x120]
    rax = v2057;

    // 0x14162448c: mov rax, qword ptr [rbp - 0x40]
    rax = v3206;

    // 0x141624490: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3179;

    // 0x141624539: add rdx, rsi
    rdx = v4420;

    // 0x141624553: mov r11, rdx
    r11 = v4437;

    // 0x1416246c0: mov rdi, rsi
    rdi = v5095;

    // 0x1416246ed: lea rdx, [rcx + r8]
    rdx = v5127;

    // 0x1416246f1: mov r14, qword ptr [rbp - 0x28]
    r14 = v4030;

    // 0x1416246f9: add rax, rdx
    rax = v5133;

    // 0x141624703: add rcx, r10
    rcx = v5145;

    // 0x141624706: sub rcx, rdx
    rcx = v5147;

    // 0x141624717: mov r12, qword ptr [rbp - 0x18]
    r12 = v2858;

    // 0x14162471b: imul rcx, r12
    rcx = v5155;

    // 0x141624724: mov r9, qword ptr [rbp - 0x80]
    r9 = v4205;

    // 0x141624728: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3701;

    // 0x14162474f: or r9, rax
    r9 = v5188;

    // 0x141624752: sub r8, r9
    r8 = v5127;

    // 0x141624759: sub r10, r9
    r10 = v5145;

    // 0x14162475c: sub r10, r8
    r10 = v5244;

    // 0x14162475f: imul r10, r12
    r10 = v5252;

    // 0x141624768: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3602;

    // 0x141624823: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2805;

    // 0x141624837: mov r8, qword ptr [rbp - 0x10]
    r8 = v3547;

    // 0x141624847: sub rax, rcx
    rax = v5606;

    // 0x14162484a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3204;

    // 0x141624851: add rdi, rcx
    rdi = v5628;

    // 0x141624854: imul rax, r12
    rax = v5618;

    // 0x14162489f: imul rax, qword ptr [rbp - 0xc8]
    rax = t61;

    // 0x1416248ae: and eax, 1
    rax = t62;

    // 0x1416248b5: mov rcx, r14
    rcx = v5131;

    // 0x1416248b8: or rcx, rax
    rcx = v5753;

    // 0x1416248c2: mov rax, r8
    rax = v5727;

    // 0x1416248c5: imul rax, rcx
    rax = t63;

    // 0x1416248c9: mov r14, qword ptr [rbp - 0x30]
    r14 = v3160;

    // 0x1416248cd: sub r14, rax
    r14 = t64;

    // 0x1416248d0: add rax, qword ptr [rbp - 0x40]
    rax = t65;

    // 0x1416248e5: mov rcx, rsi
    rcx = v5626;

    // 0x141624907: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3587;

    // 0x14162490e: mov rdx, rsi
    rdx = v5867;

    // 0x141624914: mov rax, rsi
    rax = v5867;

    // 0x141624917: mov r12, rsi
    r12 = v5867;

    // 0x141624928: mov rsi, rcx
    rsi = v5896;

    // 0x141624936: mov rbx, r9
    rbx = v5909;

    // 0x141624944: add rbx, r15
    rbx = v5922;

    // 0x141624947: mov r13, rbx
    r13 = v5926;

    // 0x14162494a: add rbx, rsi
    rbx = v5902;

    // 0x141624957: add r8, r8
    r8 = v5946;

    // 0x14162495f: add rsi, rbx
    rsi = v5961;

    // 0x141624962: mov r10, rsi
    r10 = v5963;

    // 0x141624965: sub rsi, r8
    rsi = v5963;

    // 0x14162496e: mov r8, r12
    r8 = v5880;

    // 0x141624996: mov rax, qword ptr [rbp - 0x18]
    rax = v2858;

    // 0x14162499a: imul r14, rax
    r14 = v5799;

    // 0x14162499e: imul r11, rax
    r11 = v5857;

    // 0x1416249b6: mov rcx, rbx
    rcx = v5936;

    // 0x1416249c9: mov r8, rax
    r8 = v6078;

    // 0x1416249de: mov r9, qword ptr [rbp - 0x88]
    r9 = v5699;

    // 0x141624a17: mov rcx, r8
    rcx = v6105;

    // 0x141624a1c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5807;

    // 0x141624a33: mov r11, rcx
    r11 = v6269;

    // 0x141624a47: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2892;

    // 0x141624a4b: xor rsi, rax
    rsi = t66;

    // 0x141624a4e: imul rsi, rax
    rsi = t67;

    // 0x141624a52: mov rcx, rsi
    rcx = v6300;

    // 0x141624a55: shr rcx, 0x3c
    rcx = t68;

    // 0x141624a59: mov rdx, rsi
    rdx = v6300;

    // 0x141624a5c: shr rdx, 0x20
    rdx = t69;

    // 0x141624a60: shr rdx, cl
    rdx = t70;

    // 0x141624a63: xor rdx, rsi
    rdx = t71;

    // 0x141624a66: imul rdx, rax
    rdx = t72;

    // 0x141624a6a: xor rdx, qword ptr [rbp - 0x58]
    rdx = t73;

    // 0x141624a6e: mov r9, rdx
    r9 = v6340;

    // 0x141624a82: mov rsi, r8
    rsi = v6244;

    // 0x141624a8c: mov rcx, rsi
    rcx = v6371;

    // 0x141624a93: mov rdx, rsi
    rdx = v6371;

    // 0x141624aaa: mov rdi, r8
    rdi = v6244;

    // 0x141624aad: mov rbx, r8
    rbx = v6244;

    // 0x141624ab7: mov rcx, rdi
    rcx = v6420;

    // 0x141624abe: mov r8, rdi
    r8 = v6420;

    // 0x141624add: add r13, r9
    r13 = t74;

    // 0x141624ae0: mov r10, qword ptr [rbp - 0x20]
    r10 = v3324;

    // 0x141624ae4: mov rax, r10
    rax = v6474;

    // 0x141624ae7: imul rax, r13
    rax = t75;

    // 0x141624aeb: mov r15, rax
    r15 = v6478;

    // 0x141624b1b: mov rdi, rbx
    rdi = v6411;

    // 0x141624b25: mov rcx, rdi
    rcx = v6542;

    // 0x141624b2c: mov r8, rdi
    r8 = v6542;

    // 0x141624b6b: mov rdi, rbx
    rdi = v6411;

    // 0x141624b75: mov rcx, rdi
    rcx = v6645;

    // 0x141624b7c: mov r8, rdi
    r8 = v6645;

    // 0x141624bb0: mov r8, rsi
    r8 = v6729;

    // 0x141624bbd: mov rdi, rbx
    rdi = v6411;

    // 0x141624bc7: mov rcx, rdi
    rcx = v6744;

    // 0x141624bce: mov r9, rdi
    r9 = v6744;

    // 0x141624bdb: mov r14, r8
    r14 = v6773;

    // 0x141624bf3: mov rax, r9
    rax = v6804;

    // 0x141624bf6: sub rax, r15
    rax = t76;

    // 0x141624c07: add rcx, rax
    rcx = t77;

    // 0x141624c0a: mov r12, rcx
    r12 = v6845;

    // 0x141624c17: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3602;

    // 0x141624c1b: mov rsi, rbx
    rsi = v6857;

    // 0x141624c1e: xor rsi, rax
    rsi = v6855;

    // 0x141624c25: mov rcx, rsi
    rcx = v6868;

    // 0x141624c2c: mov rdx, rsi
    rdx = v6868;

    // 0x141624c40: mov r8, rbx
    r8 = v6857;

    // 0x141624c43: xor r8, rdi
    r8 = v6897;

    // 0x141624c4a: mov rcx, r8
    rcx = v6908;

    // 0x141624c51: mov r9, r8
    r9 = v6908;

    // 0x141624c83: mov rdi, rbx
    rdi = v6857;

    // 0x141624c86: xor rdi, rax
    rdi = v6975;

    // 0x141624c8d: mov rcx, rdi
    rcx = v6986;

    // 0x141624c94: mov r8, rdi
    r8 = v6986;

    // 0x141624c9b: shr r8, cl
    r8 = v7001;

    // 0x141624cd9: mov rdi, rbx
    rdi = v6857;

    // 0x141624cdc: xor rdi, rsi
    rdi = v7084;

    // 0x141624ce3: mov rcx, rdi
    rcx = v7095;

    // 0x141624cea: mov r8, rdi
    r8 = v7095;

    // 0x141624cfb: mov r9, qword ptr [rbp - 0x30]
    r9 = v6054;

    // 0x141624d2b: mov r9, rcx
    r9 = v7181;

    // 0x141624d3c: mov rdi, rbx
    rdi = v6857;

    // 0x141624d3f: xor rdi, rax
    rdi = v7201;

    // 0x141624d46: mov rcx, rdi
    rcx = v7212;

    // 0x141624d4d: mov rsi, rdi
    rsi = v7212;

    // 0x141624d61: lea r14, [r15 + r12]
    r14 = v6482;

    // 0x141624d65: sub rsi, r14
    rsi = t78;

    // 0x141624d72: add rbx, rsi
    rbx = t79;

    // 0x141624d7f: mov r11, qword ptr [rbp - 0x80]
    r11 = v4205;

    // 0x141624d83: mov rsi, r11
    rsi = v7281;

    // 0x141624d86: xor rsi, rax
    rsi = v7279;

    // 0x141624d8d: mov rcx, rsi
    rcx = v7292;

    // 0x141624d94: mov rdx, rsi
    rdx = v7292;

    // 0x141624dab: mov r8, r11
    r8 = v7281;

    // 0x141624dae: xor r8, rdi
    r8 = v7328;

    // 0x141624db5: mov rcx, r8
    rcx = v7339;

    // 0x141624dbc: mov rsi, r8
    rsi = v7339;

    // 0x141624dde: mov rdi, r11
    rdi = v7281;

    // 0x141624de1: xor rdi, rax
    rdi = v7390;

    // 0x141624de8: mov rcx, rdi
    rcx = v7401;

    // 0x141624def: mov r8, rdi
    r8 = v7401;

    // 0x141624e1d: or rdi, rcx
    rdi = v7432;

    // 0x141624e2a: mov rsi, r11
    rsi = v7281;

    // 0x141624e2d: xor rsi, rax
    rsi = v7473;

    // 0x141624e34: mov rcx, rsi
    rcx = v7484;

    // 0x141624e3b: mov r8, rsi
    r8 = v7484;

    // 0x141624e67: add r14, rbx
    r14 = v7259;

    // 0x141624e74: sub rbx, r14
    rbx = t80;

    // 0x141624e77: imul rbx, qword ptr [rbp - 8]
    rbx = t81;

    // 0x141624e7c: lea rax, [r14 + rbx]
    rax = t82;

    // 0x141624e80: neg rax
    rax = t83;

    // 0x141624e83: mov r12, rax
    r12 = v7579;

    // 0x141624e86: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4030;

    // 0x141624e91: mov r9, rsi
    r9 = v7589;

    // 0x141624e9b: sub r13, r14
    r13 = t84;

    // 0x141624ea5: sub r13, rbx
    r13 = t85;

    // 0x141624ea8: sub r13, r12
    r13 = v7636;

    // 0x141624eb2: or rcx, rdi
    rcx = v7466;

    // 0x141624ec3: mov rdi, r11
    rdi = v7281;

    // 0x141624ec6: xor rdi, rsi
    rdi = v7672;

    // 0x141624ecd: mov rcx, rdi
    rcx = v7683;

    // 0x141624ed4: mov r10, rdi
    r10 = v7683;

    // 0x141624eef: mov rcx, r10
    rcx = v7723;

    // 0x141624ef2: sub rcx, r14
    rcx = t86;

    // 0x141624ef5: sub rcx, rbx
    rcx = t87;

    // 0x141624ef8: sub rcx, r12
    rcx = v7751;

    // 0x141624efb: sub rcx, r13
    rcx = v7759;

    // 0x141624f08: add r11, rcx
    r11 = t88;

    // 0x141624f21: sub rax, rcx
    rax = v7579;

    // 0x141624f24: sub rax, r11
    rax = v7820;

    // 0x141624f31: add r14, rax
    r14 = t89;

    // 0x141624f3e: mov r8, qword ptr [rbp - 0x78]
    r8 = v4134;

    // 0x141624f42: mov rdx, r8
    rdx = v7848;

    // 0x141624f4c: mov rcx, rdx
    rcx = v7859;

    // 0x141624f53: mov rax, rdx
    rax = v7859;

    // 0x141624f67: mov rsi, r8
    rsi = v7848;

    // 0x141624f71: mov rcx, rsi
    rcx = v7899;

    // 0x141624f78: mov rdi, rsi
    rdi = v7899;

    // 0x141624faa: mov rdx, r8
    rdx = v7848;

    // 0x141624fb4: mov rcx, rdx
    rcx = v7977;

    // 0x141624fbb: mov rsi, rdx
    rsi = v7977;

    // 0x141624fe6: mov rsi, r8
    rsi = v7848;

    // 0x141624fe9: mov r9, r8
    r9 = v7848;

    // 0x141624ff3: mov rcx, rsi
    rcx = v8046;

    // 0x141624ffa: mov r8, rsi
    r8 = v8046;

    // 0x14162501e: mov r15, qword ptr [rbp - 0x70]
    r15 = v2805;

    // 0x141625025: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2858;

    // 0x14162502f: imul r14, rdx
    r14 = v7838;

    // 0x141625047: mov rdx, r9
    rdx = v8037;

    // 0x141625051: mov rcx, rdx
    rcx = v8164;

    // 0x141625058: mov r8, rdx
    r8 = v8164;

    // 0x141625076: mov rax, r8
    rax = v8211;

    // 0x141625079: sub rax, qword ptr [rbp - 0xd8]
    rax = t90;

    // 0x141625080: sub rax, rbx
    rax = t91;

    // 0x141625083: sub rax, r12
    rax = v8239;

    // 0x141625086: sub rax, r13
    rax = v8247;

    // 0x141625089: sub rax, r11
    rax = v8255;

    // 0x14162508c: sub rax, r14
    rax = t92;

    // 0x141625099: add rcx, rax
    rcx = t93;

    // 0x14162509c: mov rax, qword ptr [rbp - 0x40]
    rax = v6482;

    // 0x1416250a0: add rax, qword ptr [rbp - 0xd0]
    rax = t94;

    // 0x1416250a7: add rax, qword ptr [rbp - 0x90]
    rax = v8291;

    // 0x1416250ae: add rax, qword ptr [rbp - 0xe8]
    rax = v8299;

    // 0x1416250b5: add rax, rbx
    rax = t95;

    // 0x1416250b8: add rax, qword ptr [rbp - 0xe0]
    rax = v8315;

    // 0x1416250bf: add rax, r11
    rax = v8323;

    // 0x1416250c2: add rax, r14
    rax = t96;

    // 0x1416250d3: add rax, rdx
    rax = t97;

    // 0x1416250d6: add rax, rcx
    rax = v8353;

    // 0x1416250e7: mov r8, r15
    r8 = v8109;

    // 0x1416250ed: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3204;

    // 0x1416250f1: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4108;

    // 0x1416250f8: sub rcx, rsi
    rcx = t98;

    // 0x1416250fb: sub rcx, rax
    rcx = t99;

    // 0x1416250fe: mov rdx, rcx
    rdx = v8403;

    // 0x14162510b: add rcx, rdx
    rcx = t100;

    // 0x14162511c: or rdx, r10
    rdx = v8193;

    // 0x14162511f: mov r13, r10
    r13 = v8193;

    // 0x14162513a: add rcx, rdx
    rcx = v8477;

    // 0x14162514e: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4121;

    // 0x141625155: imul rax, r12
    rax = t101;

    // 0x141625159: movzx edx, ax
    rdx = t102;

    // 0x141625166: imul rcx, rdx
    rcx = t103;

    // 0x141625174: imul rdi, rdx
    rdi = t104;

    // 0x141625178: add rax, rdi
    rax = t105;

    // 0x14162517b: mov r15, qword ptr [rbp - 0x20]
    r15 = v3324;

    // 0x14162517f: mov rsi, r15
    rsi = v8536;

    // 0x141625182: imul rsi, rax
    rsi = t106;

    // 0x141625190: imul r8, r12
    r8 = t107;

    // 0x141625194: mov rdx, rdi
    rdx = v8524;

    // 0x141625197: sub rdx, rsi
    rdx = t108;

    // 0x14162519a: add rdx, r8
    rdx = t109;

    // 0x14162519d: add rcx, rsi
    rcx = t110;

    // 0x1416251a0: mov rbx, qword ptr [rbp - 0x68]
    rbx = v6773;

    // 0x1416251a4: mov r10, rbx
    r10 = v8576;

    // 0x1416251ab: add rsi, r10
    rsi = v8540;

    // 0x1416251ae: sub r12, rsi
    r12 = t111;

    // 0x1416251b1: add r12, rdi
    r12 = t112;

    // 0x1416251b4: sub rax, rsi
    rax = t113;

    // 0x1416251b7: mov rdi, rax
    rdi = v8608;

    // 0x1416251ba: mov r14, qword ptr [rbp - 0x58]
    r14 = v7181;

    // 0x1416251c2: sub r12, rdi
    r12 = v8600;

    // 0x1416251c5: mov r8, r12
    r8 = v8624;

    // 0x1416251c8: mov r11, qword ptr [rbp - 8]
    r11 = v5753;

    // 0x1416251cc: imul r8, r11
    r8 = t114;

    // 0x1416251d0: lea r9, [rdi + r8]
    r9 = v8636;

    // 0x1416251d4: add rsi, r9
    rsi = t115;

    // 0x1416251d7: sub rax, r9
    rax = t116;

    // 0x1416251da: sub rdx, r10
    rdx = v8560;

    // 0x1416251dd: sub rdx, rdi
    rdx = v8658;

    // 0x1416251e0: neg rsi
    rsi = t117;

    // 0x1416251e3: mov r9, qword ptr [rbp - 0x28]
    r9 = v4030;

    // 0x1416251eb: sub rax, rsi
    rax = v8650;

    // 0x1416251ee: sub rdx, r8
    rdx = t118;

    // 0x1416251f1: sub rdx, rsi
    rdx = v8696;

    // 0x1416251f4: add rsi, r8
    rsi = v8636;

    // 0x1416251f7: add r10, rcx
    r10 = v8568;

    // 0x1416251fa: add r10, rdi
    r10 = v8720;

    // 0x1416251fd: mov rcx, r12
    rcx = v8624;

    // 0x141625200: sub rcx, rsi
    rcx = t119;

    // 0x141625203: add r10, rsi
    r10 = t120;

    // 0x141625206: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7599;

    // 0x14162520e: sub rdx, rax
    rdx = v8704;

    // 0x141625211: sub rcx, rax
    rcx = v8738;

    // 0x141625214: add r10, rax
    r10 = v8746;

    // 0x141625217: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7785;

    // 0x14162521f: sub rcx, rdx
    rcx = v8768;

    // 0x141625222: add r10, rdx
    r10 = v8776;

    // 0x141625225: or r13, qword ptr [rbp - 0x38]
    r13 = v8115;

    // 0x141625229: imul rcx, r13
    rcx = v8790;

    // 0x14162522d: mov rdx, r13
    rdx = v8806;

    // 0x141625234: add r10, rcx
    r10 = t121;

    // 0x141625241: mov r12, r14
    r12 = v8618;

    // 0x141625244: or eax, r11d
    rax = t62;

    // 0x141625247: mov r13, r11
    r13 = v8634;

    // 0x14162524a: mov r8, rbx
    r8 = v8576;

    // 0x14162524d: or eax, r8d
    rax = t62;

    // 0x141625253: mov r14, r15
    r14 = v8536;

    // 0x141625256: or eax, r14d
    rax = t122;

    // 0x141625265: and eax, ecx
    rax = t123;

    // 0x141625267: mov rcx, rdi
    rcx = v8784;

    // 0x14162526a: or rcx, rdx
    rcx = v8817;

    // 0x141625274: or rcx, rsi
    rcx = v8916;

    // 0x141625277: mov rbx, rsi
    rbx = v8754;

    // 0x14162527a: or rcx, rax
    rcx = t124;

    // 0x141625287: imul rax, rcx
    rax = t125;

    // 0x141625295: add rcx, rax
    rcx = t126;

    // 0x141625298: mov rdi, rcx
    rdi = v8958;

    // 0x14162529b: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5333;

    // 0x1416252a4: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5178;

    // 0x1416252b2: mov r10, rdx
    r10 = v8981;

    // 0x1416252b8: imul rdi, qword ptr [rbp - 0x78]
    rdi = t127;

    // 0x1416252e3: or r10, rax
    r10 = v9064;

    // 0x1416252f4: mov rdi, r10
    rdi = v9071;

    // 0x1416252f7: imul rdi, r15
    rdi = t128;

    // 0x141625305: imul rdx, rdi
    rdx = t129;

    // 0x141625309: add rdx, rax
    rdx = t130;

    // 0x141625316: imul rsi, rdi
    rsi = t131;

    // 0x141625328: add rax, rsi
    rax = t132;

    // 0x14162532f: mov rcx, r8
    rcx = v8862;

    // 0x141625332: add rdx, rax
    rdx = v9096;

    // 0x141625335: sub rsi, rax
    rsi = v9106;

    // 0x141625366: mov r15, qword ptr [rbp - 0x130]
    r15 = v4147;

    // 0x14162536d: imul rax, r15
    rax = t133;

    // 0x141625371: add rax, r10
    rax = t134;

    // 0x14162537e: imul r9, r15
    r9 = t135;

    // 0x141625382: add r9, r10
    r9 = t136;

    // 0x14162538f: imul r11, r15
    r11 = t137;

    // 0x141625393: add r11, r10
    r11 = t138;

    // 0x141625396: add r10, r15
    r10 = t139;

    // 0x141625399: add rdi, rsi
    rdi = t140;

    // 0x14162539c: add r8, rsi
    r8 = t141;

    // 0x14162539f: add rax, rsi
    rax = t142;

    // 0x1416253a2: add r9, rsi
    r9 = t143;

    // 0x1416253a5: add r11, rsi
    r11 = t144;

    // 0x1416253a8: add r10, rsi
    r10 = t145;

    // 0x1416253af: add rdx, rdi
    rdx = v9130;

    // 0x1416253b2: sub r8, rdi
    r8 = v9224;

    // 0x1416253b5: sub rax, rdi
    rax = v9232;

    // 0x1416253b8: sub r9, rdi
    r9 = v9240;

    // 0x1416253bb: sub r11, rdi
    r11 = v9248;

    // 0x1416253be: sub r10, rdi
    r10 = v9256;

    // 0x1416253c1: imul r8, r13
    r8 = t146;

    // 0x1416253c5: add rdx, r8
    rdx = t147;

    // 0x1416253c8: sub rax, r8
    rax = t148;

    // 0x1416253cb: sub r9, r8
    r9 = t149;

    // 0x1416253ce: sub r11, r8
    r11 = t150;

    // 0x1416253d1: sub r10, r8
    r10 = t151;

    // 0x1416253d4: mov r15, qword ptr [rbp - 0x28]
    r15 = v4030;

    // 0x1416253dc: add rdx, rax
    rdx = v9320;

    // 0x1416253df: sub r9, rax
    r9 = v9336;

    // 0x1416253e2: sub r11, rax
    r11 = v9344;

    // 0x1416253e5: sub r10, rax
    r10 = v9352;

    // 0x1416253ec: add rdx, r9
    rdx = v9366;

    // 0x1416253ef: sub r11, r9
    r11 = v9382;

    // 0x1416253f2: sub r10, r9
    r10 = v9390;

    // 0x1416253f5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7785;

    // 0x1416253fd: add rdx, r11
    rdx = v9402;

    // 0x141625400: sub r10, r11
    r10 = v9418;

    // 0x141625403: mov r12, qword ptr [rbp - 0x18]
    r12 = v8806;

    // 0x141625407: imul r10, r12
    r10 = v9440;

    // 0x14162540b: add r10, rdx
    r10 = t152;

    // 0x141625429: mov r11, qword ptr [rbp - 0x110]
    r11 = v5737;

    // 0x141625430: mov rsi, r11
    rsi = v9481;

    // 0x141625433: add rsi, rax
    rsi = t153;

    // 0x141625436: or rdi, rbx
    rdi = v8941;

    // 0x141625439: mov r8, qword ptr [rbp - 0xf0]
    r8 = v7159;

    // 0x141625447: not r11b
    r11 = t154;

    // 0x14162544d: and bl, r11b
    rbx = t155;

    // 0x141625453: mov r11, r14
    r11 = v8878;

    // 0x141625456: or r8d, r11d
    r8 = t40;

    // 0x141625459: and bl, byte ptr [rbp - 0x60]
    rbx = t156;

    // 0x14162545c: movzx r9d, bl
    r9 = t157;

    // 0x141625460: and r9d, r8d
    r9 = t158;

    // 0x141625463: or r9, rdi
    r9 = v9543;

    // 0x141625466: imul r9, rsi
    r9 = t159;

    // 0x14162546a: add rax, qword ptr [rbp - 0xc8]
    rax = t160;

    // 0x141625471: sub rax, r9
    rax = t161;

    // 0x141625474: add r9, rdx
    r9 = t162;

    // 0x141625481: add rdx, r9
    rdx = t163;

    // 0x141625484: imul rax, r12
    rax = v9569;

    // 0x141625488: add rdx, rax
    rdx = t164;

    // 0x141625499: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5699;

    // 0x1416254a4: mov r8, rdx
    r8 = v9620;

    // 0x1416254a7: mov rsi, rdx
    rsi = v9620;

    // 0x1416254aa: imul r8, r14
    r8 = t165;

    // 0x1416254b8: imul rdx, r8
    rdx = t166;

    // 0x1416254bc: add rdx, rax
    rdx = t167;

    // 0x1416254c9: imul rdi, r8
    rdi = t168;

    // 0x1416254db: add rax, rdi
    rax = t169;

    // 0x1416254e2: add rdx, rax
    rdx = v9640;

    // 0x1416254e5: sub rdi, rax
    rdi = v9650;

    // 0x141625516: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3587;

    // 0x14162554b: add r11, rsi
    r11 = v9702;

    // 0x14162554e: add r13, rsi
    r13 = v9702;

    // 0x141625551: add rax, rsi
    rax = v9702;

    // 0x141625554: mov rbx, qword ptr [rbp - 0x100]
    rbx = v6269;

    // 0x14162555e: add r14, rsi
    r14 = v9702;

    // 0x141625561: add r8, rdi
    r8 = t170;

    // 0x141625564: add r9, rdi
    r9 = t171;

    // 0x141625567: add r11, rdi
    r11 = t172;

    // 0x14162556a: add r13, rdi
    r13 = t173;

    // 0x14162556d: add rax, rdi
    rax = t174;

    // 0x141625570: add rbx, rdi
    rbx = t175;

    // 0x141625573: add r14, rdi
    r14 = t176;

    // 0x14162557b: add rdx, r8
    rdx = v9672;

    // 0x14162557e: sub r9, r8
    r9 = v9782;

    // 0x141625581: sub r11, r8
    r11 = v9790;

    // 0x141625584: sub r13, r8
    r13 = v9798;

    // 0x141625587: sub rax, r8
    rax = v9806;

    // 0x14162558a: sub rbx, r8
    rbx = v9814;

    // 0x14162558d: sub r14, r8
    r14 = v9822;

    // 0x141625590: imul r9, qword ptr [rbp - 8]
    r9 = t177;

    // 0x141625595: add rdx, r9
    rdx = t178;

    // 0x141625598: sub r11, r9
    r11 = t179;

    // 0x14162559b: sub r13, r9
    r13 = t180;

    // 0x14162559e: sub rax, r9
    rax = t181;

    // 0x1416255a1: sub rbx, r9
    rbx = t182;

    // 0x1416255a4: sub r14, r9
    r14 = t183;

    // 0x1416255ab: add rdx, r11
    rdx = v9894;

    // 0x1416255ae: sub r13, r11
    r13 = v9910;

    // 0x1416255b1: sub rax, r11
    rax = v9918;

    // 0x1416255b4: sub rbx, r11
    rbx = v9926;

    // 0x1416255b7: mov rsi, rbx
    rsi = v9970;

    // 0x1416255ba: sub r14, r11
    r14 = v9934;

    // 0x1416255bd: mov r12, qword ptr [rbp - 0x50]
    r12 = v7599;

    // 0x1416255c5: add rdx, r13
    rdx = v9946;

    // 0x1416255c8: sub rax, r13
    rax = v9962;

    // 0x1416255cb: sub rsi, r13
    rsi = v9978;

    // 0x1416255ce: sub r14, r13
    r14 = v9980;

    // 0x1416255d6: add rdx, rax
    rdx = v9994;

    // 0x1416255d9: sub rsi, rax
    rsi = v10010;

    // 0x1416255dc: sub r14, rax
    r14 = v10018;

    // 0x1416255df: imul rsi, qword ptr [rbp - 0x38]
    rsi = v10038;

    // 0x1416255e4: add rdx, rsi
    rdx = t184;

    // 0x1416255e7: sub r14, rsi
    r14 = t185;

    // 0x1416255ef: add r14, rdx
    r14 = v10058;

    // 0x1416255fc: mov r15, qword ptr [rbp - 0x78]
    r15 = v4134;

    // 0x141625604: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3324;

    // 0x141625608: imul rdx, r15
    rdx = t186;

    // 0x141625616: imul rdi, rdx
    rdi = t187;

    // 0x14162561a: add rdi, rax
    rdi = t188;

    // 0x141625627: imul rax, rdx
    rax = t189;

    // 0x14162565d: add rdx, rax
    rdx = t190;

    // 0x141625664: sub rax, rdx
    rax = v10116;

    // 0x141625667: add r8, rax
    r8 = t191;

    // 0x14162566a: add r9, rax
    r9 = t192;

    // 0x14162566d: add r15, rax
    r15 = t193;

    // 0x14162567a: mov r13, qword ptr [rbp - 0x150]
    r13 = v4173;

    // 0x141625685: add rax, r15
    rax = v10180;

    // 0x141625696: add r11, r15
    r11 = v10180;

    // 0x1416256a7: add rbx, r15
    rbx = v10180;

    // 0x1416256aa: add r15, r13
    r15 = v10180;

    // 0x1416256ad: add rdx, rdi
    rdx = v10106;

    // 0x1416256b5: sub r9, r8
    r9 = v10172;

    // 0x1416256b8: sub rax, r8
    rax = v10196;

    // 0x1416256bb: sub r11, r8
    r11 = v10210;

    // 0x1416256be: sub rbx, r8
    rbx = v10224;

    // 0x1416256c1: sub r15, r8
    r15 = v10232;

    // 0x1416256c4: add rdx, r8
    rdx = v10240;

    // 0x1416256c7: imul r9, qword ptr [rbp - 8]
    r9 = t194;

    // 0x1416256cc: sub rax, r9
    rax = t195;

    // 0x1416256cf: sub r11, r9
    r11 = t196;

    // 0x1416256d2: sub rbx, r9
    rbx = t197;

    // 0x1416256d5: sub r15, r9
    r15 = t198;

    // 0x1416256d8: add rdx, r9
    rdx = t199;

    // 0x1416256e0: sub r11, rax
    r11 = v10312;

    // 0x1416256e3: sub rbx, rax
    rbx = v10320;

    // 0x1416256e6: mov rdi, r15
    rdi = v10328;

    // 0x1416256e9: sub rdi, rax
    rdi = v10364;

    // 0x1416256ec: add rdx, rax
    rdx = v10336;

    // 0x1416256f3: sub rbx, r11
    rbx = v10356;

    // 0x1416256f6: sub rdi, r11
    rdi = v10366;

    // 0x1416256f9: add rdx, r11
    rdx = v10374;

    // 0x141625701: sub rdi, rbx
    rdi = v10394;

    // 0x141625704: add rdx, rbx
    rdx = v10402;

    // 0x141625707: imul rdi, qword ptr [rbp - 0x18]
    rdi = v10414;

    // 0x14162570c: add rdx, rdi
    rdx = t200;

    // 0x14162570f: mov rdi, qword ptr [rbp - 0x178]
    rdi = v4220;

    // 0x141625716: mov r9, qword ptr [rbp - 0x170]
    r9 = v4251;

    // 0x14162571d: add rdi, r9
    rdi = v10444;

    // 0x141625720: mov r8, rdi
    r8 = v10446;

    // 0x141625723: sub r8, qword ptr [rbp - 0x180]
    r8 = v10454;

    // 0x141625749: or r8, rax
    r8 = v10506;

    // 0x14162575a: mov r11, r8
    r11 = v10513;

    // 0x141625770: add rdi, rax
    rdi = v10522;

    // 0x14162578f: add rax, r9
    rax = v10548;

    // 0x141625796: add rdi, rax
    rdi = v10566;

    // 0x141625799: sub r9, rax
    r9 = v10548;

    // 0x1416257ca: mov r15, qword ptr [rbp - 0x188]
    r15 = v4175;

    // 0x1416257d1: imul rax, r15
    rax = t201;

    // 0x1416257d5: add rax, r8
    rax = v10608;

    // 0x1416257e2: imul r12, r15
    r12 = t202;

    // 0x1416257e6: add r12, r8
    r12 = v10622;

    // 0x1416257f3: imul r13, r15
    r13 = t203;

    // 0x1416257f7: add r13, r8
    r13 = v10636;

    // 0x1416257fa: add r8, r15
    r8 = v10606;

    // 0x1416257fd: add r11, r9
    r11 = v10578;

    // 0x141625800: add rbx, r9
    rbx = v10578;

    // 0x141625803: add rax, r9
    rax = v10612;

    // 0x141625806: add r12, r9
    r12 = v10626;

    // 0x141625809: add r13, r9
    r13 = v10640;

    // 0x14162580c: add r8, r9
    r8 = v10648;

    // 0x14162580f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7181;

    // 0x141625817: add rdi, r11
    rdi = v10706;

    // 0x14162581a: sub rbx, r11
    rbx = v10664;

    // 0x14162581d: sub rax, r11
    rax = v10672;

    // 0x141625820: sub r12, r11
    r12 = v10680;

    // 0x141625823: sub r13, r11
    r13 = v10688;

    // 0x141625826: sub r8, r11
    r8 = v10696;

    // 0x14162582e: add rdi, rbx
    rdi = v10758;

    // 0x141625831: sub rax, rbx
    rax = v10726;

    // 0x141625834: sub r12, rbx
    r12 = v10734;

    // 0x141625837: sub r13, rbx
    r13 = v10742;

    // 0x14162583a: sub r8, rbx
    r8 = v10750;

    // 0x141625842: add rdi, rax
    rdi = v10802;

    // 0x141625845: sub r12, rax
    r12 = v10778;

    // 0x141625848: sub r13, rax
    r13 = v10786;

    // 0x14162584b: sub r8, rax
    r8 = v10794;

    // 0x14162584e: mov r9, qword ptr [rbp - 0x50]
    r9 = v7599;

    // 0x141625856: add rdi, r12
    rdi = v10840;

    // 0x141625859: sub r13, r12
    r13 = v10822;

    // 0x14162585c: sub r8, r12
    r8 = v10830;

    // 0x141625864: add rdi, r13
    rdi = v10868;

    // 0x141625867: sub r8, r13
    r8 = v10860;

    // 0x14162586a: imul r8, qword ptr [rbp - 0x18]
    r8 = v10880;

    // 0x14162586f: add r8, rdi
    r8 = v10888;

    // 0x14162587c: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6411;

    // 0x141625883: mov rdi, rsi
    rdi = v10902;

    // 0x14162588a: mov r13, qword ptr [rbp - 0x190]
    r13 = v4188;

    // 0x141625891: sub rdi, r13
    rdi = v10906;

    // 0x141625894: imul rdi, qword ptr [rbp - 0x20]
    rdi = t204;

    // 0x1416258a7: lea r11, [rdi + r13]
    r11 = v10920;

    // 0x1416258af: sub rsi, r11
    rsi = t205;

    // 0x1416258b7: add rdi, rsi
    rdi = v10920;

    // 0x1416258ba: neg rdi
    rdi = t206;

    // 0x1416258bd: mov r15, rdi
    r15 = v10963;

    // 0x1416258c0: sub r15, r13
    r15 = v10971;

    // 0x1416258c3: mov r12, qword ptr [rbp - 0x80]
    r12 = v4205;

    // 0x1416258cb: lea r11, [r15 + r12]
    r11 = v10973;

    // 0x1416258d3: add rax, r15
    rax = v10973;

    // 0x1416258d6: add r12, r15
    r12 = v10973;

    // 0x1416258d9: mov r15, r12
    r15 = v11001;

    // 0x1416258ee: sub rdi, r11
    rdi = v10963;

    // 0x1416258f1: mov r13, qword ptr [rbp - 0x168]
    r13 = v5773;

    // 0x1416258f8: imul r13, rdi
    r13 = t207;

    // 0x1416258fc: sub rax, r11
    rax = v10993;

    // 0x1416258ff: sub rax, r13
    rax = t208;

    // 0x141625906: sub r15, r11
    r15 = v11009;

    // 0x141625909: sub r15, r13
    r15 = t209;

    // 0x14162590c: sub r15, rax
    r15 = v11063;

    // 0x14162590f: mov r12, r15
    r12 = v11071;

    // 0x141625912: add rbx, rdi
    rbx = v11021;

    // 0x141625915: sub rbx, r13
    rbx = t210;

    // 0x141625918: lea r15, [rax + r13]
    r15 = v11031;

    // 0x14162591c: sub rbx, rax
    rbx = v11089;

    // 0x14162591f: mov rax, rsi
    rax = v10951;

    // 0x141625922: add rax, qword ptr [rbp - 0x78]
    rax = v10930;

    // 0x141625926: add rax, r11
    rax = v11109;

    // 0x141625929: sub rdi, r15
    rdi = t211;

    // 0x14162592c: add rax, r15
    rax = t212;

    // 0x14162592f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7785;

    // 0x141625937: sub rdi, r12
    rdi = v11125;

    // 0x14162593a: sub rbx, r12
    rbx = v11099;

    // 0x14162593d: add rax, r12
    rax = v11133;

    // 0x141625940: imul rdi, qword ptr [rbp - 0x38]
    rdi = v11147;

    // 0x141625945: sub rbx, rdi
    rbx = t213;

    // 0x141625948: add rax, rdi
    rax = t214;

    // 0x141625950: add rax, rbx
    rax = v11183;

    // 0x141625953: mov r15, rax
    r15 = v11195;

    // 0x141625956: mov rax, qword ptr [rbp - 0x148]
    rax = v6507;

    // 0x141625964: mov rdi, qword ptr [rbp - 0x140]
    rdi = v6605;

    // 0x14162596b: or rdi, rcx
    rdi = v11214;

    // 0x14162596e: mov r13, rcx
    r13 = v10704;

    // 0x14162597e: mov rbx, qword ptr [rbp - 0x1c0]
    rbx = v2792;

    // 0x141625985: imul rax, rbx
    rax = t215;

    // 0x141625989: imul rdi, rbx
    rdi = v11234;

    // 0x141625997: imul r9, rdi
    r9 = t216;

    // 0x1416259a5: imul rdi, r11
    rdi = t217;

    // 0x1416259a9: add rdi, rax
    rdi = t218;

    // 0x1416259b6: imul rax, rbx
    rax = t219;

    // 0x1416259ba: imul rbx, r11
    rbx = t220;

    // 0x1416259be: add rax, r9
    rax = t221;

    // 0x1416259c1: mov r11, rax
    r11 = v11274;

    // 0x1416259c4: mov r12, qword ptr [rbp - 8]
    r12 = v5753;

    // 0x1416259c8: imul r11, r12
    r11 = t222;

    // 0x1416259cc: sub r9, r11
    r9 = t223;

    // 0x1416259cf: add rbx, r9
    rbx = t224;

    // 0x1416259d7: add r11, rbx
    r11 = v11286;

    // 0x1416259da: sub r9, rbx
    r9 = v11290;

    // 0x1416259dd: add rdi, r11
    rdi = t225;

    // 0x1416259e0: sub rax, r11
    rax = t226;

    // 0x1416259e7: add rdi, r9
    rdi = v11326;

    // 0x1416259ea: sub rax, r9
    rax = v11334;

    // 0x1416259ed: imul rax, qword ptr [rbp - 0x18]
    rax = v11354;

    // 0x1416259f2: add rax, rdi
    rax = t227;

    // 0x1416259ff: imul rbx, qword ptr [rbp - 0x198]
    rbx = t228;

    // 0x141625a11: add r11, qword ptr [rbp - 0x1a0]
    r11 = t229;

    // 0x141625a18: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v3301;

    // 0x141625a1f: or rdi, qword ptr [rbp - 0x1b0]
    rdi = t230;

    // 0x141625a26: or rdi, qword ptr [rbp - 0x1b8]
    rdi = t231;

    // 0x141625a2d: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2673;

    // 0x141625a34: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8361;

    // 0x141625a3b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8485;

    // 0x141625a46: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8830;

    // 0x141625a51: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9007;

    // 0x141625a63: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9599;

    // 0x141625a91: setne dil
    rdi = t232;

    // 0x141625a9f: add rcx, qword ptr [rbp - 0x160]
    rcx = t233;

    // 0x141625ab0: mov rax, qword ptr [rbp - 0x20]
    rax = v3324;

    // 0x141625ab4: imul r9, rax
    r9 = t234;

    // 0x141625ab8: imul rax, rcx
    rax = t235;

    // 0x141625abc: mov rdx, qword ptr [rbp - 0x158]
    rdx = v6804;

    // 0x141625ac3: sub rdx, rax
    rdx = t236;

    // 0x141625ad0: add r14, rdx
    r14 = t237;

    // 0x141625ad3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6773;

    // 0x141625adb: add r14, rax
    r14 = v11559;

    // 0x141625ae8: lea rsi, [r9 + r8]
    rsi = t238;

    // 0x141625af0: sub r9, rsi
    r9 = v11555;

    // 0x141625afd: add r10, r9
    r10 = t239;

    // 0x141625b0e: sub r13, r14
    r13 = t240;

    // 0x141625b11: imul r13, r12
    r13 = t241;

    // 0x141625b15: sub r9, r10
    r9 = v11605;

    // 0x141625b22: add rdx, r9
    rdx = t242;

    // 0x141625b25: add rdx, 0x3e690
    rdx = t243;

    // 0x141625b2c: imul rdx, r12
    rdx = t244;

    // 0x141625b34: lea r12, [r14 + r13]
    r12 = t245;

    // 0x141625b38: mov rax, r12
    rax = v11682;

    // 0x141625b3b: neg rax
    rax = t246;

    // 0x141625b3e: mov r15, qword ptr [rbp - 0x28]
    r15 = v4030;

    // 0x141625b46: sub r9, rdx
    r9 = t247;

    // 0x141625b49: mov rdx, r9
    rdx = v11700;

    // 0x141625b54: or r15b, dil
    r15 = t248;

    // 0x141625b57: movzx r15d, r15b
    r15 = t249;

    // 0x141625b5b: or r15d, dword ptr [rbp - 0x44]
    r15 = t250;

    // 0x141625b5f: or dil, byte ptr [rbp - 0x60]
    rdi = t251;

    // 0x141625b63: movzx edi, dil
    rdi = t252;

    // 0x141625b67: and edi, r15d
    rdi = t253;

    // 0x141625b6a: or rdi, qword ptr [rbp - 0xa8]
    rdi = t254;

    // 0x141625b71: imul rdi, r11
    rdi = t255;

    // 0x141625b7f: add r11, rbx
    r11 = t256;

    // 0x141625b82: add r11, rdi
    r11 = t257;

    // 0x141625b85: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2673;

    // 0x141625b93: sub rcx, r14
    rcx = t258;

    // 0x141625b96: sub rcx, r13
    rcx = t259;

    // 0x141625b99: sub rcx, rax
    rcx = v11813;

    // 0x141625b9c: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7599;

    // 0x141625ba4: mov rdi, qword ptr [rbp - 0x128]
    rdi = v7723;

    // 0x141625bab: sub rdi, r14
    rdi = t260;

    // 0x141625bae: sub rdi, r13
    rdi = t261;

    // 0x141625bb1: sub rdi, rax
    rdi = v11845;

    // 0x141625bb4: sub rdi, rcx
    rdi = v11853;

    // 0x141625bb7: mov r11, rdi
    r11 = v11861;

    // 0x141625bc4: add rdi, r11
    rdi = t262;

    // 0x141625bc7: mov r11, qword ptr [rbp - 0x118]
    r11 = v8211;

    // 0x141625bce: sub r11, r14
    r11 = t263;

    // 0x141625bd1: sub r11, r13
    r11 = t264;

    // 0x141625bd4: mov r15, qword ptr [rbp - 0x10]
    r15 = v7785;

    // 0x141625bdc: sub r11, rax
    r11 = v11891;

    // 0x141625bdf: sub r11, rcx
    r11 = v11905;

    // 0x141625be2: sub r11, rdi
    r11 = v11913;

    // 0x141625be5: mov r14, r11
    r14 = v11921;

    // 0x141625bf2: add r11, r14
    r11 = t265;

    // 0x141625bf5: add r12, qword ptr [rbp - 0xd0]
    r12 = t266;

    // 0x141625bfc: add r12, rax
    r12 = v11941;

    // 0x141625bff: add r12, rcx
    r12 = v11949;

    // 0x141625c02: add r12, rdi
    r12 = v11957;

    // 0x141625c0f: add rax, r12
    rax = t267;

    // 0x141625c12: mov r14, qword ptr [rbp - 0x30]
    r14 = v8193;

    // 0x141625c1a: add rax, r11
    rax = v11975;

    // 0x141625c1d: mov r12, rdx
    r12 = v11792;

    // 0x141625c27: mov rdx, qword ptr [rbp - 8]
    rdx = v11710;

    // 0x141625c2b: sub r9, rdx
    r9 = v11700;

    // 0x141625c38: add rax, r9
    rax = t268;

    // 0x141625c3f: sub r9, rax
    r9 = v12012;

    // 0x141625c42: mov rdi, rax
    rdi = v12030;

    // 0x141625c45: add r8, r9
    r8 = t269;

    // 0x141625c4c: sub r9, r8
    r9 = v12034;

    // 0x141625c59: add rax, r9
    rax = t270;

    // 0x141625c5c: imul rax, qword ptr [rbp - 0x38]
    rax = v12066;

    // 0x141625c61: sub r9, rax
    r9 = t271;

    // 0x141625c6e: add rcx, r9
    rcx = t272;

    // 0x141625c75: add rsi, qword ptr [rbp - 0x1c8]
    rsi = v3517;

    // 0x141625c7c: add rsi, r10
    rsi = v12100;

    // 0x141625c7f: add rsi, qword ptr [rbp - 0x20]
    rsi = t273;

    // 0x141625c83: add rsi, rdx
    rsi = v12116;

    // 0x141625c86: add rsi, rdi
    rsi = v12124;

    // 0x141625c89: add rsi, r8
    rsi = v12132;

    // 0x141625c8c: add rsi, rax
    rsi = t274;

    // 0x141625c8f: add rsi, rcx
    rsi = v12148;

    // 0x141625c9c: add rax, rsi
    rax = t275;

    // 0x141625c9f: add rax, qword ptr [rbp - 0x40]
    rax = t276;

    // 0x141625caa: pop rbp
    rbp = v2057;

    // 0x140451371: mov rsp, r12
    rsp = v11997;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11421;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11434;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11447;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9454;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11471;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10078;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v10434;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10892;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v11203;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11366;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11784;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140451381: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t277;
    *(uint8_t*)0x7fff001fee4e = t278;
    *(uint8_t*)0x7fff001fee4d = t279;
    *(uint8_t*)0x7fff001fee4c = t280;
    *(uint8_t*)0x7fff001fee4b = t281;
    *(uint8_t*)0x7fff001fee4a = t282;
    *(uint8_t*)0x7fff001fee49 = t283;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t284;
    *(uint8_t*)0x7fff001fee76 = t285;
    *(uint8_t*)0x7fff001fee75 = t286;
    *(uint8_t*)0x7fff001fee74 = t287;
    *(uint8_t*)0x7fff001fee73 = t288;
    *(uint8_t*)0x7fff001fee72 = t289;
    *(uint8_t*)0x7fff001fee71 = t290;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t291;
    *(uint8_t*)0x7fff001fee96 = t292;
    *(uint8_t*)0x7fff001fee95 = t293;
    *(uint8_t*)0x7fff001fee94 = t294;
    *(uint8_t*)0x7fff001fee93 = t295;
    *(uint8_t*)0x7fff001fee92 = t296;
    *(uint8_t*)0x7fff001fee91 = t297;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t298;
    *(uint8_t*)0x7fff001feece = t299;
    *(uint8_t*)0x7fff001feecd = t300;
    *(uint8_t*)0x7fff001feecc = t301;
    *(uint8_t*)0x7fff001feecb = t302;
    *(uint8_t*)0x7fff001feeca = t303;
    *(uint8_t*)0x7fff001feec9 = t304;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t305;
    *(uint8_t*)0x7fff001fee26 = t306;
    *(uint8_t*)0x7fff001fee25 = t307;
    *(uint8_t*)0x7fff001fee24 = t308;
    *(uint8_t*)0x7fff001fee23 = t309;
    *(uint8_t*)0x7fff001fee22 = t310;
    *(uint8_t*)0x7fff001fee21 = t311;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t312;
    *(uint8_t*)0x7fff001fef2e = t313;
    *(uint8_t*)0x7fff001fef2d = t314;
    *(uint8_t*)0x7fff001fef2c = t315;
    *(uint8_t*)0x7fff001fef2b = t316;
    *(uint8_t*)0x7fff001fef2a = t317;
    *(uint8_t*)0x7fff001fef29 = t318;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t319;
    *(uint8_t*)0x7fff001fef3e = t320;
    *(uint8_t*)0x7fff001fef3d = t321;
    *(uint8_t*)0x7fff001fef3c = t322;
    *(uint8_t*)0x7fff001fef3b = t323;
    *(uint8_t*)0x7fff001fef3a = t324;
    *(uint8_t*)0x7fff001fef39 = t325;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t326;
    *(uint8_t*)0x7fff001fef46 = t327;
    *(uint8_t*)0x7fff001fef45 = t328;
    *(uint8_t*)0x7fff001fef44 = t329;
    *(uint8_t*)0x7fff001fef43 = t330;
    *(uint8_t*)0x7fff001fef42 = t331;
    *(uint8_t*)0x7fff001fef41 = t332;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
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

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t333;
    *(uint8_t*)0x7fff001fef66 = t334;
    *(uint8_t*)0x7fff001fef65 = t335;
    *(uint8_t*)0x7fff001fef64 = t336;
    *(uint8_t*)0x7fff001fef63 = t337;
    *(uint8_t*)0x7fff001fef62 = t338;
    *(uint8_t*)0x7fff001fef61 = t339;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t340;
    *(uint8_t*)0x7fff001fef96 = t341;
    *(uint8_t*)0x7fff001fef95 = t342;
    *(uint8_t*)0x7fff001fef94 = t343;
    *(uint8_t*)0x7fff001fef93 = t344;
    *(uint8_t*)0x7fff001fef92 = t345;
    *(uint8_t*)0x7fff001fef91 = t346;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t347;
    *(uint8_t*)0x7fff001fef9e = t348;
    *(uint8_t*)0x7fff001fef9d = t349;
    *(uint8_t*)0x7fff001fef9c = t350;
    *(uint8_t*)0x7fff001fef9b = t351;
    *(uint8_t*)0x7fff001fef9a = t352;
    *(uint8_t*)0x7fff001fef99 = t353;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t354;
    *(uint8_t*)0x7fff001fefb6 = t355;
    *(uint8_t*)0x7fff001fefb5 = t356;
    *(uint8_t*)0x7fff001fefb4 = t357;
    *(uint8_t*)0x7fff001fefb3 = t358;
    *(uint8_t*)0x7fff001fefb2 = t359;
    *(uint8_t*)0x7fff001fefb1 = t360;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14046338e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140045557: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140045568: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141623fe9: push rbp
    *(uint8_t*)0x7fff001fee37 = t333;
    *(uint8_t*)0x7fff001fee36 = t334;
    *(uint8_t*)0x7fff001fee35 = t335;
    *(uint8_t*)0x7fff001fee34 = t336;
    *(uint8_t*)0x7fff001fee33 = t337;
    *(uint8_t*)0x7fff001fee32 = t338;
    *(uint8_t*)0x7fff001fee31 = t339;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141623ffc: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t361;
    *(uint8_t*)0x7fff001fec76 = t362;
    *(uint8_t*)0x7fff001fec75 = t363;
    *(uint8_t*)0x7fff001fec74 = t364;
    *(uint8_t*)0x7fff001fec73 = t365;
    *(uint8_t*)0x7fff001fec72 = t366;
    *(uint8_t*)0x7fff001fec71 = t367;
    *(uint64_t*)0x7fff001fec70 = v2792;

    // 0x141624022: cmp r11, rax
    *(bytes<0>*)<sym> = 0x39935119527b1519;

    // 0x141624035: cmp r11, rax
    *(bytes<0>*)<sym> = 0x39935119527b151a;

    // 0x141624038: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x141624043: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2858;

    // 0x141624047: imul ecx, ecx, 0x60b30127
    *(bytes<0>*)<sym> = t368;

    // 0x141624052: and ecx, eax
    *(bytes<0>*)<sym> = t369;

    // 0x1416240ea: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t370;
    *(uint8_t*)0x7fff001fec86 = t371;
    *(uint8_t*)0x7fff001fec85 = t372;
    *(uint8_t*)0x7fff001fec84 = t373;
    *(uint8_t*)0x7fff001fec83 = t374;
    *(uint8_t*)0x7fff001fec82 = t375;
    *(uint8_t*)0x7fff001fec81 = t376;
    *(uint64_t*)0x7fff001fec80 = v3043;

    // 0x141624100: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t377;
    *(uint8_t*)0x7fff001fedde = t378;
    *(uint8_t*)0x7fff001feddd = t379;
    *(uint8_t*)0x7fff001feddc = t380;
    *(uint8_t*)0x7fff001feddb = t381;
    *(uint8_t*)0x7fff001fedda = t382;
    *(uint8_t*)0x7fff001fedd9 = t383;
    *(uint64_t*)0x7fff001fedd8 = v2979;

    // 0x141624117: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t384;
    *(uint8_t*)0x7fff001fec7e = t385;
    *(uint8_t*)0x7fff001fec7d = t386;
    *(uint8_t*)0x7fff001fec7c = t387;
    *(uint8_t*)0x7fff001fec7b = t388;
    *(uint8_t*)0x7fff001fec7a = t389;
    *(uint8_t*)0x7fff001fec79 = t390;
    *(uint64_t*)0x7fff001fec78 = v3096;

    // 0x141624128: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3118;

    // 0x14162412f: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v2809;

    // 0x141624143: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3160;

    // 0x14162414b: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3179;

    // 0x141624162: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3206;

    // 0x1416241aa: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t391;
    *(uint8_t*)0x7fff001fec8e = t392;
    *(uint8_t*)0x7fff001fec8d = t393;
    *(uint8_t*)0x7fff001fec8c = t394;
    *(uint8_t*)0x7fff001fec8b = t395;
    *(uint8_t*)0x7fff001fec8a = t396;
    *(uint8_t*)0x7fff001fec89 = t397;
    *(uint64_t*)0x7fff001fec88 = v3301;

    // 0x1416241b9: and ecx, eax
    *(bytes<0>*)<sym> = t398;

    // 0x1416241be: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t399;
    *(uint8_t*)0x7fff001fee16 = t400;
    *(uint8_t*)0x7fff001fee15 = t401;
    *(uint8_t*)0x7fff001fee14 = t402;
    *(uint8_t*)0x7fff001fee13 = t403;
    *(uint8_t*)0x7fff001fee12 = t404;
    *(uint8_t*)0x7fff001fee11 = t405;
    *(uint64_t*)0x7fff001fee10 = v3324;

    // 0x1416241cf: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t406;
    *(uint8_t*)0x7fff001fede6 = t407;
    *(uint8_t*)0x7fff001fede5 = t408;
    *(uint8_t*)0x7fff001fede4 = t409;
    *(uint8_t*)0x7fff001fede3 = t410;
    *(uint8_t*)0x7fff001fede2 = t411;
    *(uint8_t*)0x7fff001fede1 = t412;
    *(uint64_t*)0x7fff001fede0 = v2892;

    // 0x14162422e: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t413;
    *(uint8_t*)0x7fff001fec9e = t414;
    *(uint8_t*)0x7fff001fec9d = t415;
    *(uint8_t*)0x7fff001fec9c = t416;
    *(uint8_t*)0x7fff001fec9b = t417;
    *(uint8_t*)0x7fff001fec9a = t418;
    *(uint8_t*)0x7fff001fec99 = t419;
    *(uint64_t*)0x7fff001fec98 = v3466;

    // 0x14162424b: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t420;
    *(uint8_t*)0x7fff001fec96 = t421;
    *(uint8_t*)0x7fff001fec95 = t422;
    *(uint8_t*)0x7fff001fec94 = t423;
    *(uint8_t*)0x7fff001fec93 = t424;
    *(uint8_t*)0x7fff001fec92 = t425;
    *(uint8_t*)0x7fff001fec91 = t426;
    *(uint64_t*)0x7fff001fec90 = v3490;

    // 0x14162426b: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t427;
    *(uint8_t*)0x7fff001fec6e = t428;
    *(uint8_t*)0x7fff001fec6d = t429;
    *(uint8_t*)0x7fff001fec6c = t430;
    *(uint8_t*)0x7fff001fec6b = t431;
    *(uint8_t*)0x7fff001fec6a = t432;
    *(uint8_t*)0x7fff001fec69 = t433;
    *(uint64_t*)0x7fff001fec68 = v3517;

    // 0x141624289: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3547;

    // 0x14162428d: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint64_t*)0x7fff001fedd0 = v3204;

    // 0x1416242a6: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3587;

    // 0x1416242cf: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416242dd: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3602;

    // 0x1416242fd: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x141624372: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3701;

    // 0x1416243fd: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4030;

    // 0x141624428: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xe9;
    *(uint8_t*)0x7fff001fed66 = 0x60;
    *(uint8_t*)0x7fff001fed65 = 0xe;
    *(uint8_t*)0x7fff001fed64 = 0x15;
    *(uint8_t*)0x7fff001fed63 = 0x62;
    *(uint8_t*)0x7fff001fed62 = 0x4d;
    *(uint8_t*)0x7fff001fed61 = 0x9e;
    *(uint64_t*)0x7fff001fed60 = v4095;

    // 0x141624433: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t434;
    *(uint8_t*)0x7fff001fed96 = t435;
    *(uint8_t*)0x7fff001fed95 = t436;
    *(uint8_t*)0x7fff001fed94 = t437;
    *(uint8_t*)0x7fff001fed93 = t438;
    *(uint8_t*)0x7fff001fed92 = t439;
    *(uint8_t*)0x7fff001fed91 = t440;
    *(uint64_t*)0x7fff001fed90 = v4108;

    // 0x14162443e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t441;
    *(uint8_t*)0x7fff001fed8e = t442;
    *(uint8_t*)0x7fff001fed8d = t443;
    *(uint8_t*)0x7fff001fed8c = t444;
    *(uint8_t*)0x7fff001fed8b = t445;
    *(uint8_t*)0x7fff001fed8a = t446;
    *(uint8_t*)0x7fff001fed89 = t447;
    *(uint64_t*)0x7fff001fed88 = v4121;

    // 0x141624449: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4134;

    // 0x141624454: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t448;
    *(uint8_t*)0x7fff001fed06 = t449;
    *(uint8_t*)0x7fff001fed05 = t450;
    *(uint8_t*)0x7fff001fed04 = t451;
    *(uint8_t*)0x7fff001fed03 = t452;
    *(uint8_t*)0x7fff001fed02 = t453;
    *(uint8_t*)0x7fff001fed01 = t454;
    *(uint64_t*)0x7fff001fed00 = v4147;

    // 0x141624462: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t455;
    *(uint8_t*)0x7fff001fed6e = t456;
    *(uint8_t*)0x7fff001fed6d = t457;
    *(uint8_t*)0x7fff001fed6c = t458;
    *(uint8_t*)0x7fff001fed6b = t459;
    *(uint8_t*)0x7fff001fed6a = t460;
    *(uint8_t*)0x7fff001fed69 = t461;
    *(uint64_t*)0x7fff001fed68 = v4160;

    // 0x141624477: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t462;
    *(uint8_t*)0x7fff001fecae = t463;
    *(uint8_t*)0x7fff001fecad = t464;
    *(uint8_t*)0x7fff001fecac = t465;
    *(uint8_t*)0x7fff001fecab = t466;
    *(uint8_t*)0x7fff001fecaa = t467;
    *(uint8_t*)0x7fff001feca9 = t468;
    *(uint64_t*)0x7fff001feca8 = v4175;

    // 0x141624485: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4188;

    // 0x141624498: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4205;

    // 0x1416244aa: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4220;

    // 0x1416244db: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4251;

    // 0x1416244e8: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4302;

    // 0x141624506: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14162450d: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14162455a: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x3897;

    // 0x1416245da: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x6006;

    // 0x1416245e0: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x3897;

    // 0x141624616: cmp edx, edi
    *(bytes<0>*)<sym> = 0x1b;

    // 0x141624623: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x20;

    // 0x14162466d: cmp esi, edx
    *(bytes<0>*)<sym> = 0x2cac7;

    // 0x1416246b5: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x9b66;

    // 0x1416246cd: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4173;

    // 0x141624744: cmp rax, rcx
    *(bytes<0>*)<sym> = v5188;

    // 0x14162477a: cmp sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141624784: cmp sil, dl
    *(bytes<0>*)<sym> = 0x1f;

    // 0x14162479a: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x61;
    *(uint8_t*)0x7fff001fed2a = 0x80;
    *(uint8_t*)0x7fff001fed29 = 0x9b;
    *(uint64_t*)0x7fff001fed28 = v5333;

    // 0x1416247ba: cmp bl, al
    *(bytes<0>*)<sym> = 0x6;

    // 0x1416247c2: cmp bl, dl
    *(bytes<0>*)<sym> = 0xc;

    // 0x1416247e6: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v5178;

    // 0x141624800: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x9b00;

    // 0x14162480a: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141624871: cmp eax, 1
    *(bytes<0>*)<sym> = 0x9b66;

    // 0x14162487d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x61;
    *(uint8_t*)0x7fff001fedaa = 0x80;
    *(uint8_t*)0x7fff001feda9 = 0x9b;
    *(uint64_t*)0x7fff001feda8 = v5699;

    // 0x1416248a7: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t469;
    *(uint8_t*)0x7fff001fed26 = t470;
    *(uint8_t*)0x7fff001fed25 = t471;
    *(uint8_t*)0x7fff001fed24 = t472;
    *(uint8_t*)0x7fff001fed23 = t473;
    *(uint8_t*)0x7fff001fed22 = t474;
    *(uint8_t*)0x7fff001fed21 = t475;
    *(uint64_t*)0x7fff001fed20 = v5737;

    // 0x1416248ae: and eax, 1
    *(bytes<0>*)<sym> = t476;

    // 0x1416248b1: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t477;
    *(uint8_t*)0x7fff001fee2e = t478;
    *(uint8_t*)0x7fff001fee2d = t479;
    *(uint8_t*)0x7fff001fee2c = t480;
    *(uint8_t*)0x7fff001fee2b = t481;
    *(uint8_t*)0x7fff001fee2a = t482;
    *(uint8_t*)0x7fff001fee29 = t483;
    *(uint64_t*)0x7fff001fee28 = v5753;

    // 0x1416248bb: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t484;
    *(uint8_t*)0x7fff001fecce = t485;
    *(uint8_t*)0x7fff001feccd = t486;
    *(uint8_t*)0x7fff001feccc = t487;
    *(uint8_t*)0x7fff001feccb = t481;
    *(uint8_t*)0x7fff001fecca = t482;
    *(uint8_t*)0x7fff001fecc9 = t483;
    *(uint64_t*)0x7fff001fecc8 = v5773;

    // 0x1416248d4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t488;
    *(uint8_t*)0x7fff001fee26 = t489;
    *(uint8_t*)0x7fff001fee25 = t490;
    *(uint8_t*)0x7fff001fee24 = t491;
    *(uint8_t*)0x7fff001fee23 = t492;
    *(uint8_t*)0x7fff001fee22 = t493;
    *(uint8_t*)0x7fff001fee21 = t494;
    *(uint64_t*)0x7fff001fee20 = v5807;

    // 0x1416249a2: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v6054;

    // 0x1416249d2: cmp r15, r13
    *(bytes<0>*)<sym> = v5922;

    // 0x1416249d8: cmp rax, r13
    *(bytes<0>*)<sym> = v6078;

    // 0x1416249ef: mov dword ptr [r11 + rdi], r9d
    *(uint8_t*)0x7fff001fed7b = 0x61;
    *(uint8_t*)0x7fff001fed7a = 0x80;
    *(uint8_t*)0x7fff001fed79 = 0x9b;
    *(uint8_t*)0x7fff001fed78 = 0x67;
    *(uint32_t*)0x7fff001fed78 = 0x61809b67;

    // 0x1416249fd: cmp rsi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141624a14: cmp r10, rcx
    *(bytes<0>*)<sym> = v6096;

    // 0x141624a36: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x30;
    *(uint8_t*)0x7fff001fed36 = 0x51;
    *(uint8_t*)0x7fff001fed35 = 0x7e;
    *(uint8_t*)0x7fff001fed34 = 0xb8;
    *(uint8_t*)0x7fff001fed33 = 0xe4;
    *(uint8_t*)0x7fff001fed32 = 0x47;
    *(uint8_t*)0x7fff001fed31 = 0x69;
    *(uint64_t*)0x7fff001fed30 = v6269;

    // 0x141624a71: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t495;
    *(uint8_t*)0x7fff001fecd6 = t496;
    *(uint8_t*)0x7fff001fecd5 = t497;
    *(uint8_t*)0x7fff001fecd4 = t498;
    *(uint8_t*)0x7fff001fecd3 = t499;
    *(uint8_t*)0x7fff001fecd2 = t500;
    *(uint8_t*)0x7fff001fecd1 = t501;
    *(uint64_t*)0x7fff001fecd0 = v6340;

    // 0x141624b03: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6507;

    // 0x141624b14: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x61;
    *(uint8_t*)0x7fff001fed12 = 0x80;
    *(uint8_t*)0x7fff001fed11 = 0x9b;
    *(uint64_t*)0x7fff001fed10 = v6411;

    // 0x141624b52: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6605;

    // 0x141624b9e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd692d7ea4770544a;

    // 0x141624ba5: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6716;

    // 0x141624bde: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6773;

    // 0x141624bec: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0xc;
    *(uint8_t*)0x7fff001fecde = 0x5c;
    *(uint8_t*)0x7fff001fecdd = 0x45;
    *(uint8_t*)0x7fff001fecdc = 0xe8;
    *(uint8_t*)0x7fff001fecdb = 0x1b;
    *(uint8_t*)0x7fff001fecda = 0xbf;
    *(uint8_t*)0x7fff001fecd9 = 0xf2;
    *(uint64_t*)0x7fff001fecd8 = v6804;

    // 0x141624bf9: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t502;
    *(uint8_t*)0x7fff001fedf6 = t503;
    *(uint8_t*)0x7fff001fedf5 = t504;
    *(uint8_t*)0x7fff001fedf4 = t505;
    *(uint8_t*)0x7fff001fedf3 = t506;
    *(uint8_t*)0x7fff001fedf2 = t507;
    *(uint8_t*)0x7fff001fedf1 = t508;
    *(uint64_t*)0x7fff001fedf0 = v6482;

    // 0x141624cb9: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v7042;

    // 0x141624cc5: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0xd9;
    *(uint8_t*)0x7fff001fed3d = 0xdf;
    *(uint8_t*)0x7fff001fed3c = 0xfd;
    *(uint8_t*)0x7fff001fed3b = 0xf5;
    *(uint8_t*)0x7fff001fed3a = 0xcd;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v7064;

    // 0x141624cff: mov qword ptr [r9 + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0x30;
    *(uint8_t*)0x7fff001ff00e = 0x51;
    *(uint8_t*)0x7fff001ff00d = 0x7e;
    *(uint8_t*)0x7fff001ff00c = 0xb8;
    *(uint8_t*)0x7fff001ff00b = 0xe4;
    *(uint8_t*)0x7fff001ff00a = 0x47;
    *(uint8_t*)0x7fff001ff009 = 0x69;
    *(uint64_t*)0x7fff001ff008 = v6276;

    // 0x141624d1a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x92;
    *(uint8_t*)0x7fff001fed46 = 0xbe;
    *(uint8_t*)0x7fff001fed45 = 0x92;
    *(uint8_t*)0x7fff001fed44 = 0xb3;
    *(uint8_t*)0x7fff001fed43 = 0x33;
    *(uint8_t*)0x7fff001fed42 = 0x19;
    *(uint8_t*)0x7fff001fed41 = 0xda;
    *(uint64_t*)0x7fff001fed40 = v7159;

    // 0x141624d2e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7181;

    // 0x141624e60: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7540;

    // 0x141624e97: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7599;

    // 0x141624e9e: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t509;
    *(uint8_t*)0x7fff001fed5e = t510;
    *(uint8_t*)0x7fff001fed5d = t511;
    *(uint8_t*)0x7fff001fed5c = t512;
    *(uint8_t*)0x7fff001fed5b = t513;
    *(uint8_t*)0x7fff001fed5a = t514;
    *(uint8_t*)0x7fff001fed59 = t515;
    *(uint64_t*)0x7fff001fed58 = v7555;

    // 0x141624ee8: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x61;
    *(uint8_t*)0x7fff001fed0e = 0x90;
    *(uint8_t*)0x7fff001fed0d = 0xde;
    *(uint8_t*)0x7fff001fed0c = 0x90;
    *(uint8_t*)0x7fff001fed0b = 0x4d;
    *(uint8_t*)0x7fff001fed0a = 0x30;
    *(uint8_t*)0x7fff001fed09 = 0x17;
    *(uint64_t*)0x7fff001fed08 = v7723;

    // 0x141624f0e: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7785;

    // 0x141624f1a: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7807;

    // 0x14162502b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8115;

    // 0x14162506f: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x18;
    *(uint8_t*)0x7fff001fed1e = 0x24;
    *(uint8_t*)0x7fff001fed1d = 0xf0;
    *(uint8_t*)0x7fff001fed1c = 0xca;
    *(uint8_t*)0x7fff001fed1b = 0xba;
    *(uint8_t*)0x7fff001fed1a = 0x4f;
    *(uint8_t*)0x7fff001fed19 = 0xc7;
    *(uint64_t*)0x7fff001fed18 = v8211;

    // 0x1416250d9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t516;
    *(uint8_t*)0x7fff001fedf6 = t517;
    *(uint8_t*)0x7fff001fedf5 = t518;
    *(uint8_t*)0x7fff001fedf4 = t519;
    *(uint8_t*)0x7fff001fedf3 = t520;
    *(uint8_t*)0x7fff001fedf2 = t521;
    *(uint8_t*)0x7fff001fedf1 = t522;
    *(uint64_t*)0x7fff001fedf0 = v8361;

    // 0x141625122: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8193;

    // 0x14162513d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v8485;

    // 0x141625159: movzx edx, ax
    *(bytes<0>*)<sym> = t523;
    *(bytes<0>*)<sym> = t524;

    // 0x141625230: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8806;

    // 0x141625237: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t525;
    *(uint8_t*)0x7fff001feda6 = t526;
    *(uint8_t*)0x7fff001feda5 = t527;
    *(uint8_t*)0x7fff001feda4 = t528;
    *(uint8_t*)0x7fff001feda3 = t529;
    *(uint8_t*)0x7fff001feda2 = t530;
    *(uint8_t*)0x7fff001feda1 = t531;
    *(uint64_t*)0x7fff001feda0 = v8830;

    // 0x141625250: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = t481;
    *(uint8_t*)0x7fff001fedee = t482;
    *(uint8_t*)0x7fff001feded = t483;
    *(uint8_t*)0x7fff001fedec = t532;
    *(uint32_t*)0x7fff001fedec = v5752;

    // 0x141625256: or eax, r14d
    *(bytes<0>*)<sym> = t533;

    // 0x141625262: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x141625265: and eax, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x14162526d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8916;

    // 0x1416252bd: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t535;
    *(uint8_t*)0x7fff001fed9e = t536;
    *(uint8_t*)0x7fff001fed9d = t537;
    *(uint8_t*)0x7fff001fed9c = t538;
    *(uint8_t*)0x7fff001fed9b = t539;
    *(uint8_t*)0x7fff001fed9a = t540;
    *(uint8_t*)0x7fff001fed99 = t541;
    *(uint64_t*)0x7fff001fed98 = v9007;

    // 0x1416252c6: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xffffffffffffff9a;

    // 0x1416252cc: cmp rdx, r10
    *(bytes<0>*)<sym> = 0xcc;

    // 0x14162545c: movzx r9d, bl
    *(bytes<0>*)<sym> = t542;
    *(bytes<0>*)<sym> = t543;

    // 0x141625460: and r9d, r8d
    *(bytes<0>*)<sym> = t544;

    // 0x14162548b: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t545;
    *(uint8_t*)0x7fff001fedc6 = t546;
    *(uint8_t*)0x7fff001fedc5 = t547;
    *(uint8_t*)0x7fff001fedc4 = t548;
    *(uint8_t*)0x7fff001fedc3 = t549;
    *(uint8_t*)0x7fff001fedc2 = t550;
    *(uint8_t*)0x7fff001fedc1 = t551;
    *(uint64_t*)0x7fff001fedc0 = v9599;

    // 0x14162572c: cmp r9, rdi
    *(bytes<0>*)<sym> = v10444;

    // 0x141625732: cmp rdi, r8
    *(bytes<0>*)<sym> = v10446;

    // 0x1416258ab: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t552;
    *(uint8_t*)0x7fff001fedbe = t553;
    *(uint8_t*)0x7fff001fedbd = t554;
    *(uint8_t*)0x7fff001fedbc = t555;
    *(uint8_t*)0x7fff001fedbb = t556;
    *(uint8_t*)0x7fff001fedba = t557;
    *(uint8_t*)0x7fff001fedb9 = t558;
    *(uint64_t*)0x7fff001fedb8 = v10930;

    // 0x141625a38: mov qword ptr [rdi], rsi
    *(uint8_t*)0x7fff001fee47 = t559;
    *(uint8_t*)0x7fff001fee46 = t560;
    *(uint8_t*)0x7fff001fee45 = t561;
    *(uint8_t*)0x7fff001fee44 = t562;
    *(uint8_t*)0x7fff001fee43 = t563;
    *(uint8_t*)0x7fff001fee42 = t564;
    *(uint8_t*)0x7fff001fee41 = t565;
    *(uint64_t*)0x7fff001fee40 = v11408;

    // 0x141625a42: mov qword ptr [rdi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v11421;

    // 0x141625a4d: mov qword ptr [rdi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t566;
    *(uint8_t*)0x7fff001fee76 = t567;
    *(uint8_t*)0x7fff001fee75 = t568;
    *(uint8_t*)0x7fff001fee74 = t569;
    *(uint8_t*)0x7fff001fee73 = t570;
    *(uint8_t*)0x7fff001fee72 = t571;
    *(uint8_t*)0x7fff001fee71 = t572;
    *(uint64_t*)0x7fff001fee70 = v11434;

    // 0x141625a58: mov qword ptr [rdi + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t573;
    *(uint8_t*)0x7fff001fee8e = t574;
    *(uint8_t*)0x7fff001fee8d = t575;
    *(uint8_t*)0x7fff001fee8c = t576;
    *(uint8_t*)0x7fff001fee8b = t577;
    *(uint8_t*)0x7fff001fee8a = t578;
    *(uint8_t*)0x7fff001fee89 = t579;
    *(uint64_t*)0x7fff001fee88 = v11447;

    // 0x141625a5c: mov qword ptr [rdi + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t580;
    *(uint8_t*)0x7fff001feece = t581;
    *(uint8_t*)0x7fff001feecd = t582;
    *(uint8_t*)0x7fff001feecc = t583;
    *(uint8_t*)0x7fff001feecb = t584;
    *(uint8_t*)0x7fff001feeca = t585;
    *(uint8_t*)0x7fff001feec9 = t586;
    *(uint64_t*)0x7fff001feec8 = v9454;

    // 0x141625a67: mov qword ptr [rdi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t587;
    *(uint8_t*)0x7fff001fef2e = t588;
    *(uint8_t*)0x7fff001fef2d = t589;
    *(uint8_t*)0x7fff001fef2c = t590;
    *(uint8_t*)0x7fff001fef2b = t591;
    *(uint8_t*)0x7fff001fef2a = t592;
    *(uint8_t*)0x7fff001fef29 = t593;
    *(uint64_t*)0x7fff001fef28 = v11471;

    // 0x141625a6e: mov qword ptr [rdi + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t594;
    *(uint8_t*)0x7fff001fef36 = t595;
    *(uint8_t*)0x7fff001fef35 = t596;
    *(uint8_t*)0x7fff001fef34 = t597;
    *(uint8_t*)0x7fff001fef33 = t598;
    *(uint8_t*)0x7fff001fef32 = t599;
    *(uint8_t*)0x7fff001fef31 = t600;
    *(uint64_t*)0x7fff001fef30 = v10078;

    // 0x141625a75: mov qword ptr [rdi + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = t601;
    *(uint8_t*)0x7fff001fef4e = t602;
    *(uint8_t*)0x7fff001fef4d = t603;
    *(uint8_t*)0x7fff001fef4c = t604;
    *(uint8_t*)0x7fff001fef4b = t605;
    *(uint8_t*)0x7fff001fef4a = t606;
    *(uint8_t*)0x7fff001fef49 = t607;
    *(uint64_t*)0x7fff001fef48 = v10434;

    // 0x141625a7c: mov qword ptr [rdi + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t608;
    *(uint8_t*)0x7fff001fef66 = t609;
    *(uint8_t*)0x7fff001fef65 = t610;
    *(uint8_t*)0x7fff001fef64 = t611;
    *(uint8_t*)0x7fff001fef63 = t612;
    *(uint8_t*)0x7fff001fef62 = t613;
    *(uint8_t*)0x7fff001fef61 = t614;
    *(uint64_t*)0x7fff001fef60 = v10892;

    // 0x141625a83: mov qword ptr [rdi + 0x128], r15
    *(uint8_t*)0x7fff001fef6f = t615;
    *(uint8_t*)0x7fff001fef6e = t616;
    *(uint8_t*)0x7fff001fef6d = t617;
    *(uint8_t*)0x7fff001fef6c = t618;
    *(uint8_t*)0x7fff001fef6b = t619;
    *(uint8_t*)0x7fff001fef6a = t620;
    *(uint8_t*)0x7fff001fef69 = t621;
    *(uint64_t*)0x7fff001fef68 = v11203;

    // 0x141625a8a: mov qword ptr [rdi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t622;
    *(uint8_t*)0x7fff001fef96 = t623;
    *(uint8_t*)0x7fff001fef95 = t624;
    *(uint8_t*)0x7fff001fef94 = t625;
    *(uint8_t*)0x7fff001fef93 = t626;
    *(uint8_t*)0x7fff001fef92 = t627;
    *(uint8_t*)0x7fff001fef91 = t628;
    *(uint64_t*)0x7fff001fef90 = v11366;

    // 0x141625b30: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t629;
    *(uint8_t*)0x7fff001fee16 = t630;
    *(uint8_t*)0x7fff001fee15 = t631;
    *(uint8_t*)0x7fff001fee14 = t632;
    *(uint8_t*)0x7fff001fee13 = t633;
    *(uint8_t*)0x7fff001fee12 = t634;
    *(uint8_t*)0x7fff001fee11 = t635;
    *(uint64_t*)0x7fff001fee10 = v11667;

    // 0x141625b50: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11710;

    // 0x141625b57: movzx r15d, r15b
    *(bytes<0>*)<sym> = t636;
    *(bytes<0>*)<sym> = t637;

    // 0x141625b5b: or r15d, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t638;

    // 0x141625b63: movzx edi, dil
    *(bytes<0>*)<sym> = t639;
    *(bytes<0>*)<sym> = t640;

    // 0x141625b67: and edi, r15d
    *(bytes<0>*)<sym> = t641;

    // 0x141625b8c: mov qword ptr [rdx + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t642;
    *(uint8_t*)0x7fff001fefb6 = t643;
    *(uint8_t*)0x7fff001fefb5 = t644;
    *(uint8_t*)0x7fff001fefb4 = t645;
    *(uint8_t*)0x7fff001fefb3 = t646;
    *(uint8_t*)0x7fff001fefb2 = t647;
    *(uint8_t*)0x7fff001fefb1 = t648;
    *(uint64_t*)0x7fff001fefb0 = v11784;

    // 0x141625c20: mov qword ptr [rdx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t649;
    *(uint8_t*)0x7fff001fefde = t650;
    *(uint8_t*)0x7fff001fefdd = t651;
    *(uint8_t*)0x7fff001fefdc = t652;
    *(uint8_t*)0x7fff001fefdb = t653;
    *(uint8_t*)0x7fff001fefda = t654;
    *(uint8_t*)0x7fff001fefd9 = t655;
    *(uint64_t*)0x7fff001fefd8 = v11989;

    // 0x140451374: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x13;
    *(uint64_t*)0x7fff001fee38 = 0x140451379;

    // 0x140451381: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x13;
    *(uint64_t*)0x7fff001feff8 = 0x140451385;

    // 0x30517eb8e447693e: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t656;
    *(uint8_t*)0x30517eb8e447693e = t656;

    // 0x30517eb8e4476940: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t657;
    *(uint8_t*)0x30517eb8e447693e = t657;

    // 0x30517eb8e4476942: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t658;
    *(uint8_t*)0x30517eb8e447693e = t658;

    // 0x30517eb8e4476944: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t659;
    *(uint8_t*)0x30517eb8e447693e = t659;

    // 0x30517eb8e4476946: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t660;
    *(uint8_t*)0x30517eb8e447693e = t660;

    // 0x30517eb8e4476948: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t661;
    *(uint8_t*)0x30517eb8e447693e = t661;

    // 0x30517eb8e447694a: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t662;
    *(uint8_t*)0x30517eb8e447693e = t662;

    // 0x30517eb8e447694c: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t663;
    *(uint8_t*)0x30517eb8e447693e = t663;

    // 0x30517eb8e447694e: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t664;
    *(uint8_t*)0x30517eb8e447693e = t664;

    // 0x30517eb8e4476950: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t665;
    *(uint8_t*)0x30517eb8e447693e = t665;

    // 0x30517eb8e4476952: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t666;
    *(uint8_t*)0x30517eb8e447693e = t666;

    // 0x30517eb8e4476954: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t667;
    *(uint8_t*)0x30517eb8e447693e = t667;

    // 0x30517eb8e4476956: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t668;
    *(uint8_t*)0x30517eb8e447693e = t668;

    // 0x30517eb8e4476958: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t669;
    *(uint8_t*)0x30517eb8e447693e = t669;

    // 0x30517eb8e447695a: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t670;
    *(uint8_t*)0x30517eb8e447693e = t670;

    // 0x30517eb8e447695c: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t671;
    *(uint8_t*)0x30517eb8e447693e = t671;

    // 0x30517eb8e447695e: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t672;
    *(uint8_t*)0x30517eb8e447693e = t672;

    // 0x30517eb8e4476960: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t673;
    *(uint8_t*)0x30517eb8e447693e = t673;

    // 0x30517eb8e4476962: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t674;
    *(uint8_t*)0x30517eb8e447693e = t674;

    // 0x30517eb8e4476964: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t675;
    *(uint8_t*)0x30517eb8e447693e = t675;

    // 0x30517eb8e4476966: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t676;
    *(uint8_t*)0x30517eb8e447693e = t676;

    // 0x30517eb8e4476968: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t677;
    *(uint8_t*)0x30517eb8e447693e = t677;

    // 0x30517eb8e447696a: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t678;
    *(uint8_t*)0x30517eb8e447693e = t678;

    // 0x30517eb8e447696c: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t679;
    *(uint8_t*)0x30517eb8e447693e = t679;

    // 0x30517eb8e447696e: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t680;
    *(uint8_t*)0x30517eb8e447693e = t680;

    // 0x30517eb8e4476970: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t681;
    *(uint8_t*)0x30517eb8e447693e = t681;

    // 0x30517eb8e4476972: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t682;
    *(uint8_t*)0x30517eb8e447693e = t682;

    // 0x30517eb8e4476974: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t683;
    *(uint8_t*)0x30517eb8e447693e = t683;

    // 0x30517eb8e4476976: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t684;
    *(uint8_t*)0x30517eb8e447693e = t684;

    // 0x30517eb8e4476978: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t685;
    *(uint8_t*)0x30517eb8e447693e = t685;

    // 0x30517eb8e447697a: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t686;
    *(uint8_t*)0x30517eb8e447693e = t686;

    // 0x30517eb8e447697c: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t687;
    *(uint8_t*)0x30517eb8e447693e = t687;

    // 0x30517eb8e447697e: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t688;
    *(uint8_t*)0x30517eb8e447693e = t688;

    // 0x30517eb8e4476980: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t689;
    *(uint8_t*)0x30517eb8e447693e = t689;

    // 0x30517eb8e4476982: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t690;
    *(uint8_t*)0x30517eb8e447693e = t690;

    // 0x30517eb8e4476984: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t691;
    *(uint8_t*)0x30517eb8e447693e = t691;

    // 0x30517eb8e4476986: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t692;
    *(uint8_t*)0x30517eb8e447693e = t692;

    // 0x30517eb8e4476988: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t693;
    *(uint8_t*)0x30517eb8e447693e = t693;

    // 0x30517eb8e447698a: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t694;
    *(uint8_t*)0x30517eb8e447693e = t694;

    // 0x30517eb8e447698c: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t695;
    *(uint8_t*)0x30517eb8e447693e = t695;

    // 0x30517eb8e447698e: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t696;
    *(uint8_t*)0x30517eb8e447693e = t696;
```
