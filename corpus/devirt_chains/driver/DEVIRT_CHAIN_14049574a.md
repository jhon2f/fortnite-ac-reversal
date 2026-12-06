# Devirtualized pseudocode — chain driver_14049574a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049574a` |
| seed | `0xf53c314ccfef3410` |
| insns_emulated | `4000` |
| expected_insns | `1323` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x146e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1241 |
| raw mem_writes | 6672 |
| stmts after lifting | 2767 |
| constant-only writes before fold | 1374 |
| constant-only writes after fold  | 1374 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 681 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.96 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1470
```

## CSE common sub-expressions

```
    t1 = (v2878 - v2867)
    t2 = (v2880 - v2871)
    t3 = (v2907 * v2792)
    t4 = zext<?>(v2925)
    t5 = (v2930 ^ v2928)
    t6 = (v2934 * v2928)
    t7 = (v2945 >> 0x3c)
    t8 = (v2954 >> 0x20)
    t9 = (v2956 >> (zext<64>(extract<7:0>(v2947)) & 0x3f))
   t10 = (v2970 + v2899)
   t11 = (v2963 ^ v2941)
   t12 = (v2980 * v2928)
   t13 = (v2993 ^ v2991)
   t14 = (v2995 * v2991)
   t15 = (v3006 >> 0x3c)
   t16 = (v3015 >> 0x20)
   t17 = (v3017 >> (zext<64>(extract<7:0>(v3008)) & 0x3f))
   t18 = (v3024 ^ v3002)
   t19 = (v3031 * v2991)
   t20 = (v3038 ^ v2987)
   t21 = (v3049 ^ v3042)
   t22 = (v3071 ^ v3069)
   t23 = (v3073 * v3069)
   t24 = (v3084 >> 0x3c)
   t25 = (v3093 >> 0x20)
   t26 = (v3095 >> (zext<64>(extract<7:0>(v3086)) & 0x3f))
   t27 = (v3102 ^ v3080)
   t28 = (v3109 * v3069)
   t29 = (v3116 ^ v2987)
   t30 = (v3140 ^ v3120)
   t31 = concat(0x0, ((v3154 == 1) ? 0x1 : 0x0))
   t32 = (v3171 ^ v3169)
   t33 = (v3173 * v3169)
   t34 = (v3184 >> 0x3c)
   t35 = (v3193 >> 0x20)
   t36 = (v3195 >> (zext<64>(extract<7:0>(v3186)) & 0x3f))
   t37 = (v3202 ^ v3180)
   t38 = (v3209 * v3169)
   t39 = (v3216 ^ v3127)
   t40 = (v3227 ^ v3220)
   t41 = (v3149 | v3051)
   t42 = (v3236 | v3229)
   t43 = concat(0x0, ((v3255 == 0) ? 0x1 : 0x0))
   t44 = (v3276 ^ v3272)
   t45 = (v3278 * v3272)
   t46 = (v3289 >> 0x3c)
   t47 = (v3298 >> 0x20)
   t48 = (v3300 >> (zext<64>(extract<7:0>(v3291)) & 0x3f))
   t49 = (v3307 ^ v3285)
   t50 = (v3314 * v3272)
   t51 = (v3329 ^ v3327)
   t52 = (v3331 * v3327)
   t53 = (v3342 >> 0x3c)
   t54 = (v3351 >> 0x20)
   t55 = (v3353 >> (zext<64>(extract<7:0>(v3344)) & 0x3f))
   t56 = (v3360 ^ v3338)
   t57 = (v3367 * v3327)
   t58 = (v3374 ^ v3325)
   t59 = (v3387 ^ v3380)
   t60 = (v3398 ^ v3396)
   t61 = (v3411 * v3396)
   t62 = (v3422 >> 0x3c)
   t63 = (v3431 >> 0x20)
   t64 = (v3433 >> (zext<64>(extract<7:0>(v3424)) & 0x3f))
   t65 = (v3440 ^ v3418)
   t66 = (v3447 * v3396)
   t67 = (v3454 ^ v3378)
   t68 = (v3476 ^ v3458)
   t69 = (v3478 | v3389)
   t70 = concat(0x0, ((v3497 == 1) ? 0x1 : 0x0))
   t71 = (v3274 ^ v3501)
   t72 = (v3503 * v3501)
   t73 = (v3514 >> 0x3c)
   t74 = (v3523 >> 0x20)
   t75 = (v3525 >> (zext<64>(extract<7:0>(v3516)) & 0x3f))
   t76 = (v3532 ^ v3510)
   t77 = (v3539 * v3501)
   t78 = (v3546 ^ v3378)
   t79 = concat(0x0, ((v3565 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v3571)
   t81 = (v3579 | v3259)
   t82 = (v3594 * v2972)
   t83 = (v3609 - v3605)
   t84 = (v2871 + v3611)
   t85 = (v3638 + v3630)
   t86 = (v3640 + v3601)
   t87 = (v3667 - v3660)
   t88 = (v3677 + v3669)
   t89 = (v3229 | v3051)
   t90 = concat(0x0, ((v3894 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v3900)
   t92 = zext<?>(v3937)
   t93 = (v3679 * v3938)
   t94 = (v3929 + v3956)
   t95 = (v3875 + v3607)
   t96 = (v4077 & v4053)
   t97 = (v4075 >> 0x1b)
   t98 = (v4086 & v4053)
   t99 = zext<?>(v4252)
  t100 = (v4280 >> 0x17)
  t101 = zext<?>(v4325)
  t102 = zext<?>(v4333)
  t103 = (v4343 >> 0x18)
  t104 = zext<?>(v4370)
  t105 = concat(0x0, (((~(v4388) & ~(v4392)) == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v4420)
  t107 = (v4439 << 0x18)
  t108 = (v4334 | v4449)
  t109 = zext<?>(v4476)
  t110 = zext<?>(v4484)
  t111 = (v4250 >> 0x30)
  t112 = concat(0x0, (((~(v4510) & ~(v4514)) == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v4527)
  t114 = zext<?>(v4536)
  t115 = zext<?>(v4545)
  t116 = concat(0x0, ((v4568 == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v4572)
  t118 = zext<?>(v4580)
  t119 = (v4592 >> 0x36)
  t120 = (v4733 >> 0x2f)
  t121 = zext<?>(v4872)
  t122 = zext<?>(v4889)
  t123 = (v4906 & v4456)
  t124 = (v4898 << 0x30)
  t125 = (v4908 | v4915)
  t126 = (v4953 - v4946)
  t127 = (v4963 + v4955)
  t128 = (v5291 ^ v5287)
  t129 = (v5293 * v5287)
  t130 = (v5304 >> 0x3c)
  t131 = (v5313 >> 0x20)
  t132 = (v5315 >> (zext<64>(extract<7:0>(v5306)) & 0x3f))
  t133 = (v5322 ^ v5300)
  t134 = (v5336 * v5287)
  t135 = (v5349 ^ v5347)
  t136 = (v5351 * v5347)
  t137 = (v5362 >> 0x3c)
  t138 = (v5371 >> 0x20)
  t139 = (v5373 >> (zext<64>(extract<7:0>(v5364)) & 0x3f))
  t140 = (v5380 ^ v5358)
  t141 = (v5387 * v5347)
  t142 = (v5394 ^ v5343)
  t143 = (v5405 ^ v5398)
  t144 = (v5416 ^ v5414)
  t145 = (v5418 * v5414)
  t146 = (v5429 >> 0x3c)
  t147 = (v5438 >> 0x20)
  t148 = (v5440 >> (zext<64>(extract<7:0>(v5431)) & 0x3f))
  t149 = (v5447 ^ v5425)
  t150 = (v5454 * v5414)
  t151 = (v5461 ^ v5343)
  t152 = (v5472 ^ v5465)
  t153 = (v5474 | v5407)
  t154 = concat(0x0, ((v5493 == 1) ? 0x1 : 0x0))
  t155 = (v5510 ^ v5508)
  t156 = (v5512 * v5508)
  t157 = (v5523 >> 0x3c)
  t158 = (v5532 >> 0x20)
  t159 = (v5534 >> (zext<64>(extract<7:0>(v5525)) & 0x3f))
  t160 = (v5541 ^ v5519)
  t161 = (v5548 * v5508)
  t162 = (v5555 ^ v5343)
  t163 = (v5566 ^ v5559)
  t164 = concat(0x0, ((v5580 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v5595)
  t166 = zext<?>(v5605)
  t167 = zext<?>(v5613)
  t168 = (v5614 * v4965)
  t169 = (v4946 + v3611)
  t170 = (v5633 + v5625)
  t171 = (v5635 + v5621)
  t172 = zext<?>(v6042)
  t173 = (v6100 ^ v6096)
  t174 = (v6102 * v6096)
  t175 = (v6113 >> 0x3c)
  t176 = (v6122 >> 0x20)
  t177 = (v6124 >> (zext<64>(extract<7:0>(v6115)) & 0x3f))
  t178 = (v6140 ^ v6138)
  t179 = (v6142 * v6138)
  t180 = (v6153 >> 0x3c)
  t181 = (v6162 >> 0x20)
  t182 = (v6164 >> (zext<64>(extract<7:0>(v6155)) & 0x3f))
  t183 = (v6131 ^ v6109)
  t184 = (v6178 * v6096)
  t185 = (v6171 ^ v6149)
  t186 = (v6189 * v6138)
  t187 = (v6196 ^ v6185)
  t188 = (v6207 ^ v6200)
  t189 = (v6218 ^ v6216)
  t190 = (v6220 * v6216)
  t191 = (v6231 >> 0x3c)
  t192 = (v6240 >> 0x20)
  t193 = (v6242 >> (zext<64>(extract<7:0>(v6233)) & 0x3f))
  t194 = (v6249 ^ v6227)
  t195 = (v6256 * v6216)
  t196 = (v6263 ^ v6185)
  t197 = (v6274 ^ v6267)
  t198 = (v6276 | v6209)
  t199 = concat(0x0, ((v6324 == 1) ? 0x1 : 0x0))
  t200 = (v6330 ^ v6328)
  t201 = (v6332 * v6328)
  t202 = (v6343 >> 0x3c)
  t203 = (v6352 >> 0x20)
  t204 = (v6354 >> (zext<64>(extract<7:0>(v6345)) & 0x3f))
  t205 = (v6361 ^ v6339)
  t206 = (v6368 * v6328)
  t207 = (v6375 ^ v6185)
  t208 = concat(0x0, ((v6403 == 1) ? 0x1 : 0x0))
  t209 = (v6485 * v6098)
  t210 = (v6458 * v6098)
  t211 = (v6517 * v6098)
  t212 = (v6464 ^ v6534)
  t213 = (v6536 * v6534)
  t214 = (v6547 >> 0x3c)
  t215 = (v6556 >> 0x20)
  t216 = (v6558 >> (zext<64>(extract<7:0>(v6549)) & 0x3f))
  t217 = (v6565 ^ v6543)
  t218 = (v6572 * v6534)
  t219 = (v6579 ^ v6185)
  t220 = (v6619 + v6611)
  t221 = (v6633 ^ v6629)
  t222 = (v6635 * v6629)
  t223 = (v6646 >> 0x3c)
  t224 = (v6655 >> 0x20)
  t225 = (v6657 >> (zext<64>(extract<7:0>(v6648)) & 0x3f))
  t226 = (v6664 ^ v6642)
  t227 = (v6671 * v6629)
  t228 = (v6678 ^ v2987)
  t229 = (v6761 + v6753)
  t230 = (v6783 + v6775)
  t231 = (v6631 ^ v6805)
  t232 = (v6807 * v6805)
  t233 = (v6818 >> 0x3c)
  t234 = (v6827 >> 0x20)
  t235 = (v6829 >> (zext<64>(extract<7:0>(v6820)) & 0x3f))
  t236 = (v6843 + v6797)
  t237 = (v6836 ^ v6814)
  t238 = (v6873 * v6805)
  t239 = (v6880 ^ v3378)
  t240 = (v6958 + v6950)
  t241 = (v7069 * v7071)
  t242 = (v7153 * v7071)
  t243 = sext<?>(v2924)
  t244 = (v7245 * v7243)
  t245 = (v7251 * v7243)
  t246 = -(v7263)
  t247 = (v7247 + v7288)
  t248 = (v7253 + v7288)
  t249 = (v7350 ^ v7348)
  t250 = (v7352 * v7348)
  t251 = (v7363 >> 0x3c)
  t252 = (v7372 >> 0x20)
  t253 = (v7374 >> (zext<64>(extract<7:0>(v7365)) & 0x3f))
  t254 = (v7381 ^ v7359)
  t255 = (v7241 ^ v7395)
  t256 = (v7397 * v7395)
  t257 = (v7408 >> 0x3c)
  t258 = (v7417 >> 0x20)
  t259 = (v7419 >> (zext<64>(extract<7:0>(v7410)) & 0x3f))
  t260 = (v7388 * v7348)
  t261 = (v7426 ^ v7404)
  t262 = (v7437 * v7395)
  t263 = (v7444 ^ v7433)
  t264 = (v7455 ^ v7448)
  t265 = (v7457 * v7464)
  t266 = (v7466 + v7288)
  t267 = (v7701 + v7693)
  t268 = (v7778 - v7754)
  t269 = (v7798 + v7796)
  t270 = (v7879 - v7754)
  t271 = (v7932 + v7924)
  t272 = (v6884 - v7754)
  t273 = (v8005 + v7997)
  t274 = -(v8096)
  t275 = (v8130 * v8096)
  t276 = (v8136 * v8096)
  t277 = (v8899 - v8908)
  t278 = (v8934 + v8926)
  t279 = (v8990 * v8908)
  t280 = (v9036 * v8908)
  t281 = concat(0x0, (0x1 | v3269))
  t282 = zext<?>(v9178)
  t283 = (v9257 | v5488)
  t284 = concat(0x0, ((v9264 == 0) ? 0x1 : 0x0))
  t285 = (v9408 + v6682)
  t286 = (v9410 - v9404)
  t287 = extract<63:56>(v2048)
  t288 = extract<55:48>(v2048)
  t289 = extract<47:40>(v2048)
  t290 = extract<39:32>(v2048)
  t291 = extract<31:24>(v2048)
  t292 = extract<23:16>(v2048)
  t293 = extract<15:8>(v2048)
  t294 = extract<63:56>(v2050)
  t295 = extract<55:48>(v2050)
  t296 = extract<47:40>(v2050)
  t297 = extract<39:32>(v2050)
  t298 = extract<31:24>(v2050)
  t299 = extract<23:16>(v2050)
  t300 = extract<15:8>(v2050)
  t301 = extract<63:56>(v2054)
  t302 = extract<55:48>(v2054)
  t303 = extract<47:40>(v2054)
  t304 = extract<39:32>(v2054)
  t305 = extract<31:24>(v2054)
  t306 = extract<23:16>(v2054)
  t307 = extract<15:8>(v2054)
  t308 = extract<63:56>(v2058)
  t309 = extract<55:48>(v2058)
  t310 = extract<47:40>(v2058)
  t311 = extract<39:32>(v2058)
  t312 = extract<31:24>(v2058)
  t313 = extract<23:16>(v2058)
  t314 = extract<15:8>(v2058)
  t315 = extract<63:56>(v2056)
  t316 = extract<55:48>(v2056)
  t317 = extract<47:40>(v2056)
  t318 = extract<39:32>(v2056)
  t319 = extract<31:24>(v2056)
  t320 = extract<23:16>(v2056)
  t321 = extract<15:8>(v2056)
  t322 = extract<63:56>(v2051)
  t323 = extract<55:48>(v2051)
  t324 = extract<47:40>(v2051)
  t325 = extract<39:32>(v2051)
  t326 = extract<31:24>(v2051)
  t327 = extract<23:16>(v2051)
  t328 = extract<15:8>(v2051)
  t329 = extract<63:56>(v2053)
  t330 = extract<55:48>(v2053)
  t331 = extract<47:40>(v2053)
  t332 = extract<39:32>(v2053)
  t333 = extract<31:24>(v2053)
  t334 = extract<23:16>(v2053)
  t335 = extract<15:8>(v2053)
  t336 = extract<63:56>(v2055)
  t337 = extract<55:48>(v2055)
  t338 = extract<47:40>(v2055)
  t339 = extract<39:32>(v2055)
  t340 = extract<31:24>(v2055)
  t341 = extract<23:16>(v2055)
  t342 = extract<15:8>(v2055)
  t343 = extract<63:56>(v2057)
  t344 = extract<55:48>(v2057)
  t345 = extract<47:40>(v2057)
  t346 = extract<39:32>(v2057)
  t347 = extract<31:24>(v2057)
  t348 = extract<23:16>(v2057)
  t349 = extract<15:8>(v2057)
  t350 = extract<63:56>(v2403)
  t351 = extract<55:48>(v2403)
  t352 = extract<47:40>(v2403)
  t353 = extract<39:32>(v2403)
  t354 = extract<31:24>(v2403)
  t355 = extract<23:16>(v2403)
  t356 = extract<15:8>(v2403)
  t357 = extract<63:56>(v2059)
  t358 = extract<55:48>(v2059)
  t359 = extract<47:40>(v2059)
  t360 = extract<39:32>(v2059)
  t361 = extract<31:24>(v2059)
  t362 = extract<23:16>(v2059)
  t363 = extract<15:8>(v2059)
  t364 = extract<63:56>(v2049)
  t365 = extract<55:48>(v2049)
  t366 = extract<47:40>(v2049)
  t367 = extract<39:32>(v2049)
  t368 = extract<31:24>(v2049)
  t369 = extract<23:16>(v2049)
  t370 = extract<15:8>(v2049)
  t371 = extract<63:56>(v2792)
  t372 = extract<55:48>(v2792)
  t373 = extract<47:40>(v2792)
  t374 = extract<39:32>(v2792)
  t375 = extract<31:24>(v2792)
  t376 = extract<23:16>(v2792)
  t377 = extract<15:8>(v2792)
  t378 = extract<63:56>(v2880)
  t379 = extract<55:48>(v2880)
  t380 = extract<47:40>(v2880)
  t381 = extract<39:32>(v2880)
  t382 = extract<31:24>(v2880)
  t383 = extract<23:16>(v2880)
  t384 = extract<15:8>(v2880)
  t385 = extract<63:56>(v2909)
  t386 = extract<55:48>(v2909)
  t387 = extract<47:40>(v2909)
  t388 = extract<39:32>(v2909)
  t389 = extract<31:24>(v2909)
  t390 = extract<23:16>(v2909)
  t391 = extract<15:8>(v2909)
  t392 = extract<7:0>(v2909)
  t393 = zext<?>(v2924)
  t394 = extract<63:56>(v3051)
  t395 = extract<55:48>(v3051)
  t396 = extract<47:40>(v3051)
  t397 = extract<39:32>(v3051)
  t398 = extract<31:24>(v3051)
  t399 = extract<23:16>(v3051)
  t400 = extract<15:8>(v3051)
  t401 = extract<63:56>(v2987)
  t402 = extract<55:48>(v2987)
  t403 = extract<47:40>(v2987)
  t404 = extract<39:32>(v2987)
  t405 = extract<31:24>(v2987)
  t406 = extract<23:16>(v2987)
  t407 = extract<15:8>(v2987)
  t408 = extract<63:56>(v3274)
  t409 = extract<55:48>(v3274)
  t410 = extract<47:40>(v3274)
  t411 = extract<39:32>(v3274)
  t412 = extract<31:24>(v2925)
  t413 = extract<23:16>(v2925)
  t414 = extract<15:8>(v2925)
  t415 = extract<63:56>(v3378)
  t416 = extract<55:48>(v3378)
  t417 = extract<47:40>(v3378)
  t418 = extract<39:32>(v3378)
  t419 = extract<31:24>(v3378)
  t420 = extract<23:16>(v3378)
  t421 = extract<15:8>(v3378)
  t422 = (v3550 - v3557)
  t423 = (extract<31:0>(v3569) & extract<31:0>(v3499))
  t424 = extract<63:56>(v3572)
  t425 = extract<55:48>(v3572)
  t426 = extract<47:40>(v3572)
  t427 = extract<39:32>(v3572)
  t428 = extract<31:24>(v3571)
  t429 = extract<23:16>(v3571)
  t430 = extract<15:8>(v3571)
  t431 = extract<63:56>(v3611)
  t432 = extract<55:48>(v3611)
  t433 = extract<47:40>(v3611)
  t434 = extract<39:32>(v3611)
  t435 = extract<31:24>(v3611)
  t436 = extract<23:16>(v3611)
  t437 = extract<15:8>(v3611)
  t438 = extract<63:56>(v3748)
  t439 = extract<55:48>(v3748)
  t440 = extract<47:40>(v3748)
  t441 = extract<39:32>(v3748)
  t442 = extract<31:24>(v3748)
  t443 = extract<23:16>(v3748)
  t444 = extract<15:8>(v3748)
  t445 = extract<63:56>(v3761)
  t446 = extract<55:48>(v3761)
  t447 = extract<47:40>(v3761)
  t448 = extract<39:32>(v3761)
  t449 = extract<31:24>(v3761)
  t450 = extract<23:16>(v3761)
  t451 = extract<15:8>(v3761)
  t452 = extract<63:56>(v3787)
  t453 = extract<55:48>(v3787)
  t454 = extract<47:40>(v3787)
  t455 = extract<39:32>(v3787)
  t456 = extract<31:24>(v3787)
  t457 = extract<23:16>(v3787)
  t458 = extract<15:8>(v3787)
  t459 = extract<63:56>(v3802)
  t460 = extract<55:48>(v3802)
  t461 = extract<47:40>(v3802)
  t462 = extract<39:32>(v3802)
  t463 = extract<31:24>(v3802)
  t464 = extract<23:16>(v3802)
  t465 = extract<15:8>(v3802)
  t466 = extract<63:56>(v3828)
  t467 = extract<55:48>(v3828)
  t468 = extract<47:40>(v3828)
  t469 = extract<39:32>(v3828)
  t470 = extract<31:24>(v3828)
  t471 = extract<23:16>(v3828)
  t472 = extract<15:8>(v3828)
  t473 = extract<63:56>(v3841)
  t474 = extract<55:48>(v3841)
  t475 = extract<47:40>(v3841)
  t476 = extract<39:32>(v3841)
  t477 = extract<31:24>(v3841)
  t478 = extract<23:16>(v3841)
  t479 = extract<15:8>(v3841)
  t480 = (extract<31:0>(v3898) & extract<31:0>(v3896))
  t481 = extract<63:56>(v3901)
  t482 = extract<55:48>(v3901)
  t483 = extract<47:40>(v3901)
  t484 = extract<39:32>(v3901)
  t485 = extract<31:24>(v3900)
  t486 = extract<23:16>(v3900)
  t487 = extract<15:8>(v3900)
  t488 = (v3571 | v3900)
  t489 = extract<63:56>(v3938)
  t490 = extract<55:48>(v3938)
  t491 = extract<47:40>(v3938)
  t492 = extract<39:32>(v3938)
  t493 = extract<31:24>(v3937)
  t494 = extract<23:16>(v3937)
  t495 = extract<15:8>(v3937)
  t496 = extract<63:56>(v3991)
  t497 = extract<55:48>(v3991)
  t498 = extract<47:40>(v3991)
  t499 = extract<39:32>(v3991)
  t500 = extract<31:24>(v3991)
  t501 = extract<23:16>(v3991)
  t502 = extract<15:8>(v3991)
  t503 = extract<63:56>(v4079)
  t504 = extract<55:48>(v4079)
  t505 = extract<47:40>(v4079)
  t506 = extract<39:32>(v4079)
  t507 = extract<31:24>(v4079)
  t508 = extract<23:16>(v4079)
  t509 = extract<15:8>(v4079)
  t510 = extract<31:0>(v4250)
  t511 = (v4252 & 0xffffff)
  t512 = extract<31:0>(v4345)
  t513 = -(v4325)
  t514 = (v4370 + extract<31:0>(v4394))
  t515 = extract<63:56>(v4456)
  t516 = extract<55:48>(v4456)
  t517 = extract<47:40>(v4456)
  t518 = extract<39:32>(v4456)
  t519 = extract<31:24>(v4456)
  t520 = extract<23:16>(v4456)
  t521 = extract<15:8>(v4456)
  t522 = (v4420 & 0xffffff)
  t523 = -(v4476)
  t524 = (extract<31:0>(v4345) - 0x3800efd7)
  t525 = (v4527 + extract<31:0>(v4394))
  t526 = (v4536 & 0xffffff)
  t527 = (v4545 - 0xff1029)
  t528 = (extract<31:0>(v4570) & extract<31:0>(v4394))
  t529 = (v4572 | extract<31:0>(v4516))
  t530 = extract<31:0>(v4494)
  t531 = (v4872 + v4580)
  t532 = extract<63:56>(v4922)
  t533 = extract<55:48>(v4922)
  t534 = extract<47:40>(v4922)
  t535 = extract<39:32>(v4922)
  t536 = extract<31:24>(v4922)
  t537 = extract<23:16>(v4922)
  t538 = extract<15:8>(v4922)
  t539 = extract<63:56>(v4929)
  t540 = extract<55:48>(v4929)
  t541 = extract<47:40>(v4929)
  t542 = extract<39:32>(v4929)
  t543 = extract<31:24>(v4929)
  t544 = extract<23:16>(v4929)
  t545 = extract<15:8>(v4929)
  t546 = extract<63:56>(v5488)
  t547 = extract<55:48>(v5488)
  t548 = extract<47:40>(v5488)
  t549 = extract<39:32>(v5488)
  t550 = extract<31:24>(v5488)
  t551 = extract<23:16>(v5488)
  t552 = extract<15:8>(v5488)
  t553 = extract<63:56>(v5575)
  t554 = extract<55:48>(v5575)
  t555 = extract<47:40>(v5575)
  t556 = extract<39:32>(v5575)
  t557 = extract<31:24>(v5575)
  t558 = extract<23:16>(v5575)
  t559 = extract<15:8>(v5575)
  t560 = (extract<31:0>(v5593) & extract<31:0>(v5506))
  t561 = (v3937 | v5595)
  t562 = (v5605 | 0x1)
  t563 = (v5595 | 0x1)
  t564 = (v6388 - v6395)
  t565 = extract<63:56>(v6466)
  t566 = extract<55:48>(v6466)
  t567 = extract<47:40>(v6466)
  t568 = extract<39:32>(v6466)
  t569 = extract<31:24>(v6466)
  t570 = extract<23:16>(v6466)
  t571 = extract<15:8>(v6466)
  t572 = extract<63:56>(v6487)
  t573 = extract<55:48>(v6487)
  t574 = extract<47:40>(v6487)
  t575 = extract<39:32>(v6487)
  t576 = extract<31:24>(v6487)
  t577 = extract<23:16>(v6487)
  t578 = extract<15:8>(v6487)
  t579 = extract<63:56>(v6502)
  t580 = extract<55:48>(v6502)
  t581 = extract<47:40>(v6502)
  t582 = extract<39:32>(v6502)
  t583 = extract<31:24>(v6502)
  t584 = extract<23:16>(v6502)
  t585 = extract<15:8>(v6502)
  t586 = extract<63:56>(v6519)
  t587 = extract<55:48>(v6519)
  t588 = extract<47:40>(v6519)
  t589 = extract<39:32>(v6519)
  t590 = extract<31:24>(v6519)
  t591 = extract<23:16>(v6519)
  t592 = extract<15:8>(v6519)
  t593 = extract<63:56>(v6583)
  t594 = extract<55:48>(v6583)
  t595 = extract<47:40>(v6583)
  t596 = extract<39:32>(v6583)
  t597 = extract<31:24>(v6583)
  t598 = extract<23:16>(v6583)
  t599 = extract<15:8>(v6583)
  t600 = extract<63:56>(v6682)
  t601 = extract<55:48>(v6682)
  t602 = extract<47:40>(v6682)
  t603 = extract<39:32>(v6682)
  t604 = extract<31:24>(v6682)
  t605 = extract<23:16>(v6682)
  t606 = extract<15:8>(v6682)
  t607 = extract<63:56>(v7203)
  t608 = extract<55:48>(v7203)
  t609 = extract<47:40>(v7203)
  t610 = extract<39:32>(v7203)
  t611 = extract<31:24>(v7203)
  t612 = extract<23:16>(v7203)
  t613 = extract<15:8>(v7203)
  t614 = extract<63:56>(v8581)
  t615 = extract<55:48>(v8581)
  t616 = extract<47:40>(v8581)
  t617 = extract<39:32>(v8581)
  t618 = extract<31:24>(v8581)
  t619 = extract<23:16>(v8581)
  t620 = extract<15:8>(v8581)
  t621 = extract<63:56>(v8646)
  t622 = extract<55:48>(v8646)
  t623 = extract<47:40>(v8646)
  t624 = extract<39:32>(v8646)
  t625 = extract<31:24>(v8646)
  t626 = extract<23:16>(v8646)
  t627 = extract<15:8>(v8646)
  t628 = (0x1 | v3269)
  t629 = zext<?>(v9177)
  t630 = extract<63:56>(v8310)
  t631 = extract<55:48>(v8310)
  t632 = extract<47:40>(v8310)
  t633 = extract<39:32>(v8310)
  t634 = extract<31:24>(v8310)
  t635 = extract<23:16>(v8310)
  t636 = extract<15:8>(v8310)
  t637 = extract<63:56>(v9318)
  t638 = extract<55:48>(v9318)
  t639 = extract<47:40>(v9318)
  t640 = extract<39:32>(v9318)
  t641 = extract<31:24>(v9318)
  t642 = extract<23:16>(v9318)
  t643 = extract<15:8>(v9318)
  t644 = extract<63:56>(v9331)
  t645 = extract<55:48>(v9331)
  t646 = extract<47:40>(v9331)
  t647 = extract<39:32>(v9331)
  t648 = extract<31:24>(v9331)
  t649 = extract<23:16>(v9331)
  t650 = extract<15:8>(v9331)
  t651 = extract<63:56>(v9106)
  t652 = extract<55:48>(v9106)
  t653 = extract<47:40>(v9106)
  t654 = extract<39:32>(v9106)
  t655 = extract<31:24>(v9106)
  t656 = extract<23:16>(v9106)
  t657 = extract<15:8>(v9106)
  t658 = extract<7:0>(v9758)
  t659 = (0x2 * extract<7:0>(v9758))
  t660 = (0x3 * extract<7:0>(v9758))
  t661 = (0x4 * extract<7:0>(v9758))
  t662 = (0x5 * extract<7:0>(v9758))
  t663 = (0x6 * extract<7:0>(v9758))
  t664 = (0x7 * extract<7:0>(v9758))
  t665 = (0x8 * extract<7:0>(v9758))
  t666 = (0x9 * extract<7:0>(v9758))
  t667 = (0xa * extract<7:0>(v9758))
  t668 = (0xb * extract<7:0>(v9758))
  t669 = (0xc * extract<7:0>(v9758))
  t670 = (0xd * extract<7:0>(v9758))
  t671 = (0xe * extract<7:0>(v9758))
  t672 = (0xf * extract<7:0>(v9758))
  t673 = (0x10 * extract<7:0>(v9758))
  t674 = (0x11 * extract<7:0>(v9758))
  t675 = (0x12 * extract<7:0>(v9758))
  t676 = (0x13 * extract<7:0>(v9758))
  t677 = (0x14 * extract<7:0>(v9758))
  t678 = (0x15 * extract<7:0>(v9758))
  t679 = (0x16 * extract<7:0>(v9758))
  t680 = (0x17 * extract<7:0>(v9758))
  t681 = (0x18 * extract<7:0>(v9758))
  t682 = (0x19 * extract<7:0>(v9758))
  t683 = (0x1a * extract<7:0>(v9758))
  t684 = (0x1b * extract<7:0>(v9758))
  t685 = (0x1c * extract<7:0>(v9758))
  t686 = (0x1d * extract<7:0>(v9758))
  t687 = (0x1e * extract<7:0>(v9758))
  t688 = (0x1f * extract<7:0>(v9758))
  t689 = (0x20 * extract<7:0>(v9758))
  t690 = (0x21 * extract<7:0>(v9758))
  t691 = (0x22 * extract<7:0>(v9758))
  t692 = (0x23 * extract<7:0>(v9758))
  t693 = (0x24 * extract<7:0>(v9758))
  t694 = (0x25 * extract<7:0>(v9758))
  t695 = (0x26 * extract<7:0>(v9758))
  t696 = (0x27 * extract<7:0>(v9758))
  t697 = (0x28 * extract<7:0>(v9758))
  t698 = (0x29 * extract<7:0>(v9758))
  t699 = (0x2a * extract<7:0>(v9758))
  t700 = (0x2b * extract<7:0>(v9758))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427a2a54: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424705a3: mov rbp, rsp
    rbp = v2770;

    // 0x1424705ad: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x1424705b6: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1424705f2: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x14247060e: sub rsi, rbx
    rsi = t1;

    // 0x142470615: sub rsi, rdi
    rsi = t2;

    // 0x142470622: imul rcx, r8
    rcx = t3;

    // 0x14247062d: movzx ecx, cl
    rcx = t4;

    // 0x14247063a: mov r9, rcx
    r9 = v2926;

    // 0x14247063d: mov r13, rcx
    r13 = v2926;

    // 0x142470640: xor r9, r8
    r9 = t5;

    // 0x142470643: imul r9, r8
    r9 = t6;

    // 0x142470647: mov rcx, r9
    rcx = v2941;

    // 0x14247064a: shr rcx, 0x3c
    rcx = t7;

    // 0x14247064e: mov r10, r9
    r10 = v2941;

    // 0x142470651: shr r10, 0x20
    r10 = t8;

    // 0x142470655: shr r10, cl
    r10 = t9;

    // 0x142470662: add rdx, rsi
    rdx = t10;

    // 0x142470665: xor r10, r9
    r10 = t11;

    // 0x142470668: imul r10, r8
    r10 = t12;

    // 0x142470676: mov r8, r13
    r8 = v2932;

    // 0x142470679: xor r8, rsi
    r8 = t13;

    // 0x14247067c: imul r8, rsi
    r8 = t14;

    // 0x142470680: mov rcx, r8
    rcx = v3002;

    // 0x142470683: shr rcx, 0x3c
    rcx = t15;

    // 0x142470687: mov r9, r8
    r9 = v3002;

    // 0x14247068a: shr r9, 0x20
    r9 = t16;

    // 0x14247068e: shr r9, cl
    r9 = t17;

    // 0x142470691: xor r9, r8
    r9 = t18;

    // 0x142470694: imul r9, rsi
    r9 = t19;

    // 0x142470698: xor r9, r10
    r9 = t20;

    // 0x1424706a5: xor rax, r9
    rax = t21;

    // 0x1424706b6: mov r8, r13
    r8 = v2932;

    // 0x1424706b9: xor r8, rsi
    r8 = t22;

    // 0x1424706bc: imul r8, rsi
    r8 = t23;

    // 0x1424706c0: mov rcx, r8
    rcx = v3080;

    // 0x1424706c3: shr rcx, 0x3c
    rcx = t24;

    // 0x1424706c7: mov r9, r8
    r9 = v3080;

    // 0x1424706ca: shr r9, 0x20
    r9 = t25;

    // 0x1424706ce: shr r9, cl
    r9 = t26;

    // 0x1424706d1: xor r9, r8
    r9 = t27;

    // 0x1424706d4: imul r9, rsi
    r9 = t28;

    // 0x1424706d8: xor r9, r10
    r9 = t29;

    // 0x1424706db: mov r14, r10
    r14 = v2987;

    // 0x1424706ee: xor rsi, r9
    rsi = t30;

    // 0x1424706f1: sete cl
    rcx = t31;

    // 0x142470702: mov r9, r13
    r9 = v2932;

    // 0x142470705: xor r9, r8
    r9 = t32;

    // 0x142470708: imul r9, r8
    r9 = t33;

    // 0x14247070c: mov rcx, r9
    rcx = v3180;

    // 0x14247070f: shr rcx, 0x3c
    rcx = t34;

    // 0x142470713: mov r10, r9
    r10 = v3180;

    // 0x142470716: shr r10, 0x20
    r10 = t35;

    // 0x14247071a: shr r10, cl
    r10 = t36;

    // 0x14247071d: xor r10, r9
    r10 = t37;

    // 0x142470720: imul r10, r8
    r10 = t38;

    // 0x142470724: xor r10, r14
    r10 = t39;

    // 0x142470731: xor r14, r10
    r14 = t40;

    // 0x142470734: or rsi, rax
    rsi = t41;

    // 0x142470739: or rsi, r14
    rsi = t42;

    // 0x14247073c: setne cl
    rcx = t43;

    // 0x14247073f: mov r15, rcx
    r15 = v3257;

    // 0x142470753: mov rax, r13
    rax = v2932;

    // 0x142470756: mov r8, r13
    r8 = v2932;

    // 0x142470759: xor r8, rsi
    r8 = t44;

    // 0x14247075c: imul r8, rsi
    r8 = t45;

    // 0x142470760: mov rcx, r8
    rcx = v3285;

    // 0x142470763: shr rcx, 0x3c
    rcx = t46;

    // 0x142470767: mov r9, r8
    r9 = v3285;

    // 0x14247076a: shr r9, 0x20
    r9 = t47;

    // 0x14247076e: shr r9, cl
    r9 = t48;

    // 0x142470771: xor r9, r8
    r9 = t49;

    // 0x142470774: imul r9, rsi
    r9 = t50;

    // 0x142470778: mov r10, r9
    r10 = v3321;

    // 0x142470785: mov r8, r13
    r8 = v2932;

    // 0x142470788: xor r8, rsi
    r8 = t51;

    // 0x14247078b: imul r8, rsi
    r8 = t52;

    // 0x14247078f: mov rcx, r8
    rcx = v3338;

    // 0x142470792: shr rcx, 0x3c
    rcx = t53;

    // 0x142470796: mov r9, r8
    r9 = v3338;

    // 0x142470799: shr r9, 0x20
    r9 = t54;

    // 0x14247079d: shr r9, cl
    r9 = t55;

    // 0x1424707a0: xor r9, r8
    r9 = t56;

    // 0x1424707a3: imul r9, rsi
    r9 = t57;

    // 0x1424707a7: mov r13, r10
    r13 = v3325;

    // 0x1424707aa: xor r9, r10
    r9 = t58;

    // 0x1424707b7: xor r8, r9
    r8 = t59;

    // 0x1424707c4: mov r9, rax
    r9 = v3274;

    // 0x1424707cb: xor r9, rsi
    r9 = t60;

    // 0x1424707ce: imul r9, rsi
    r9 = t61;

    // 0x1424707d2: mov rcx, r9
    rcx = v3418;

    // 0x1424707d5: shr rcx, 0x3c
    rcx = t62;

    // 0x1424707d9: mov r10, r9
    r10 = v3418;

    // 0x1424707dc: shr r10, 0x20
    r10 = t63;

    // 0x1424707e0: shr r10, cl
    r10 = t64;

    // 0x1424707e3: xor r10, r9
    r10 = t65;

    // 0x1424707e6: imul r10, rsi
    r10 = t66;

    // 0x1424707ea: xor r10, r13
    r10 = t67;

    // 0x1424707fe: xor rcx, r10
    rcx = t68;

    // 0x142470803: or rcx, r8
    rcx = t69;

    // 0x142470806: sete sil
    rsi = t70;

    // 0x142470814: xor rax, r8
    rax = t71;

    // 0x142470817: imul rax, r8
    rax = t72;

    // 0x14247081b: mov rcx, rax
    rcx = v3510;

    // 0x14247081e: shr rcx, 0x3c
    rcx = t73;

    // 0x142470822: mov r10, rax
    r10 = v3510;

    // 0x142470825: shr r10, 0x20
    r10 = t74;

    // 0x142470829: shr r10, cl
    r10 = t75;

    // 0x14247082c: xor r10, rax
    r10 = t76;

    // 0x14247082f: imul r10, r8
    r10 = t77;

    // 0x142470833: xor r10, r13
    r10 = t78;

    // 0x142470849: sete r8b
    r8 = t79;

    // 0x14247084d: and r8d, esi
    r8 = t80;

    // 0x142470850: mov rcx, r8
    rcx = v3572;

    // 0x142470853: mov r10, r8
    r10 = v3572;

    // 0x14247085a: or rcx, r15
    rcx = t81;

    // 0x14247085d: imul rcx, rdx
    rcx = t82;

    // 0x142470868: mov r9, rbx
    r9 = v2867;

    // 0x14247086b: mov rsi, rbx
    rsi = v2867;

    // 0x14247086e: sub rsi, r13
    rsi = t83;

    // 0x142470875: add rdi, rsi
    rdi = t84;

    // 0x142470882: add rdx, rdi
    rdx = t85;

    // 0x142470885: add rdx, rcx
    rdx = t86;

    // 0x142470892: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2805;

    // 0x14247089c: mov rcx, qword ptr [rbp - 8]
    rcx = v2880;

    // 0x1424708a0: sub rcx, rdi
    rcx = t87;

    // 0x1424708ad: add rsi, rcx
    rsi = t88;

    // 0x1424708c6: mov r15, r11
    r15 = v2865;

    // 0x1424708de: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x1424708e9: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x1424708f5: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x142470904: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x142470913: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x14247091f: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x142470927: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x142470942: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14247094e: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x142470985: or r14, qword ptr [rbp - 0x20]
    r14 = t89;

    // 0x142470989: sete dl
    rdx = t90;

    // 0x14247098c: mov rax, qword ptr [rbp - 0x30]
    rax = v3156;

    // 0x142470990: and eax, edx
    rax = t91;

    // 0x1424709a6: or r10d, eax
    r10 = t92;

    // 0x1424709ad: imul rsi, r10
    rsi = t93;

    // 0x1424709b1: add rdx, rsi
    rdx = t94;

    // 0x1424709b4: add r8, r9
    r8 = t95;

    // 0x1424709bf: add r8, rdx
    r8 = v3968;

    // 0x1424709c6: mov rax, r13
    rax = v3605;

    // 0x1424709dd: add rdx, rcx
    rdx = v3727;

    // 0x1424709f0: mov rdi, r11
    rdi = v3800;

    // 0x1424709f6: mov r15, qword ptr [rbp - 0x18]
    r15 = v3802;

    // 0x1424709fa: mov rsi, r15
    rsi = v4075;

    // 0x1424709fd: and rsi, rax
    rsi = t96;

    // 0x142470a00: shr r15, 0x1b
    r15 = t97;

    // 0x142470a04: and r15, rax
    r15 = t98;

    // 0x142470a1c: mov rcx, rsi
    rcx = v4079;

    // 0x142470a31: mov r13, r15
    r13 = v4093;

    // 0x142470a38: mov rax, r13
    rax = v4166;

    // 0x142470a3f: add rax, rcx
    rax = v4149;

    // 0x142470a49: mov r12, rsi
    r12 = v4079;

    // 0x142470a50: mov rcx, r12
    rcx = v4200;

    // 0x142470a57: add rcx, rax
    rcx = v4179;

    // 0x142470a73: mov r11, qword ptr [rbp - 0x10]
    r11 = v3828;

    // 0x142470a77: lea r8d, [rcx + r11]
    r8 = t99;

    // 0x142470a80: mov esi, r8d
    rsi = t99;

    // 0x142470a83: sub r8d, ecx
    r8 = t99;

    // 0x142470a86: mov rax, r11
    rax = v4250;

    // 0x142470a89: shr rax, 0x17
    rax = t100;

    // 0x142470a8d: mov rdx, rdi
    rdx = v4241;

    // 0x142470aa4: and esi, eax
    rsi = t101;

    // 0x142470aa6: and r8d, eax
    r8 = t102;

    // 0x142470aae: mov r9, r11
    r9 = v4250;

    // 0x142470ab1: shr r9, 0x18
    r9 = t103;

    // 0x142470ab5: mov r14, rdi
    r14 = v4241;

    // 0x142470ac1: add r14d, r9d
    r14 = t104;

    // 0x142470ac8: seta cl
    rcx = t105;

    // 0x142470adc: add r14d, ecx
    r14 = t106;

    // 0x142470adf: mov ebx, r14d
    rbx = t106;

    // 0x142470ae2: sub r14d, edx
    r14 = t106;

    // 0x142470ae5: sub r14d, r10d
    r14 = t106;

    // 0x142470ae8: mov edx, r14d
    rdx = t106;

    // 0x142470aeb: shl r14, 0x18
    r14 = t107;

    // 0x142470aef: or r8, r14
    r8 = t108;

    // 0x142470afb: and ebx, esi
    rbx = t109;

    // 0x142470afd: and edx, esi
    rdx = t110;

    // 0x142470aff: mov r8d, edx
    r8 = t110;

    // 0x142470b02: shr r11, 0x30
    r11 = t111;

    // 0x142470b0b: seta r14b
    r14 = t112;

    // 0x142470b0f: mov rax, qword ptr [rbp - 0x88]
    rax = v2805;

    // 0x142470b1b: sub r9d, eax
    r9 = t113;

    // 0x142470b1e: add r9d, ecx
    r9 = t114;

    // 0x142470b21: and r9d, esi
    r9 = t115;

    // 0x142470b2f: sete r10b
    r10 = t116;

    // 0x142470b33: and r10d, ecx
    r10 = t117;

    // 0x142470b36: or r10d, r14d
    r10 = t118;

    // 0x142470b41: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3802;

    // 0x142470b45: shr rcx, 0x36
    rcx = t119;

    // 0x142470b50: mov r14, rcx
    r14 = v4601;

    // 0x142470b53: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3800;

    // 0x142470b62: mov rdx, rdi
    rdx = v4241;

    // 0x142470b74: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4223;

    // 0x142470ba6: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3828;

    // 0x142470baa: shr rsi, 0x2f
    rsi = t120;

    // 0x142470be6: mov r8, qword ptr [rbp - 0x78]
    r8 = v3701;

    // 0x142470bff: mov r8, qword ptr [rbp - 0x60]
    r8 = v3991;

    // 0x142470c11: add edx, r11d
    rdx = t121;

    // 0x142470c14: add edx, ecx
    rdx = t121;

    // 0x142470c16: add edx, r10d
    rdx = t122;

    // 0x142470c19: sub edx, ebx
    rdx = t122;

    // 0x142470c25: and rax, qword ptr [rbp - 0x48]
    rax = t123;

    // 0x142470c29: shl rdx, 0x30
    rdx = t124;

    // 0x142470c2d: or rax, rdx
    rax = t125;

    // 0x142470c30: mov rbx, rax
    rbx = v4922;

    // 0x142470c41: mov r14, qword ptr [rbp - 0x88]
    r14 = v2805;

    // 0x142470c4b: mov rax, qword ptr [rbp - 8]
    rax = v2880;

    // 0x142470c4f: sub rax, r9
    rax = t126;

    // 0x142470c5c: add r10, rax
    r10 = t127;

    // 0x142470c69: mov rsi, r15
    rsi = v4846;

    // 0x142470c6c: xor rsi, rdx
    rsi = v4973;

    // 0x142470c73: mov rcx, rsi
    rcx = v4984;

    // 0x142470c7a: mov rax, rsi
    rax = v4984;

    // 0x142470c8e: mov r8, r15
    r8 = v4846;

    // 0x142470c91: xor r8, rdi
    r8 = v5013;

    // 0x142470c98: mov rcx, r8
    rcx = v5024;

    // 0x142470c9f: mov r11, r8
    r11 = v5024;

    // 0x142470cd1: mov rdi, r15
    rdi = v4846;

    // 0x142470cd4: xor rdi, rdx
    rdi = v5091;

    // 0x142470cdb: mov rcx, rdi
    rcx = v5102;

    // 0x142470ce2: mov r8, rdi
    r8 = v5102;

    // 0x142470d05: or rcx, rsi
    rcx = v5084;

    // 0x142470d1c: mov rdi, r15
    rdi = v4846;

    // 0x142470d1f: xor rdi, rsi
    rdi = v5185;

    // 0x142470d26: mov rcx, rdi
    rcx = v5196;

    // 0x142470d2d: mov r8, rdi
    r8 = v5196;

    // 0x142470d41: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4034;

    // 0x142470d7a: mov r12, qword ptr [rbp - 0x38]
    r12 = v3274;

    // 0x142470d7e: mov r8, r12
    r8 = v5289;

    // 0x142470d81: xor r8, rdi
    r8 = t128;

    // 0x142470d84: imul r8, rdi
    r8 = t129;

    // 0x142470d88: mov rcx, r8
    rcx = v5300;

    // 0x142470d8b: shr rcx, 0x3c
    rcx = t130;

    // 0x142470d8f: mov rax, r8
    rax = v5300;

    // 0x142470d92: shr rax, 0x20
    rax = t131;

    // 0x142470d96: shr rax, cl
    rax = t132;

    // 0x142470d9b: xor rax, r8
    rax = t133;

    // 0x142470d9e: imul rax, rdi
    rax = t134;

    // 0x142470dac: mov rdi, r12
    rdi = v5289;

    // 0x142470daf: xor rdi, rdx
    rdi = t135;

    // 0x142470db2: imul rdi, rdx
    rdi = t136;

    // 0x142470db6: mov rcx, rdi
    rcx = v5358;

    // 0x142470db9: shr rcx, 0x3c
    rcx = t137;

    // 0x142470dbd: mov r8, rdi
    r8 = v5358;

    // 0x142470dc0: shr r8, 0x20
    r8 = t138;

    // 0x142470dc4: shr r8, cl
    r8 = t139;

    // 0x142470dc7: xor r8, rdi
    r8 = t140;

    // 0x142470dca: imul r8, rdx
    r8 = t141;

    // 0x142470dce: xor r8, rax
    r8 = t142;

    // 0x142470ddb: xor rdi, r8
    rdi = t143;

    // 0x142470de8: mov r8, r12
    r8 = v5289;

    // 0x142470deb: xor r8, rdx
    r8 = t144;

    // 0x142470dee: imul r8, rdx
    r8 = t145;

    // 0x142470df2: mov rcx, r8
    rcx = v5425;

    // 0x142470df5: shr rcx, 0x3c
    rcx = t146;

    // 0x142470df9: mov r11, r8
    r11 = v5425;

    // 0x142470dfc: shr r11, 0x20
    r11 = t147;

    // 0x142470e00: shr r11, cl
    r11 = t148;

    // 0x142470e03: xor r11, r8
    r11 = t149;

    // 0x142470e06: imul r11, rdx
    r11 = t150;

    // 0x142470e0a: xor r11, rax
    r11 = t151;

    // 0x142470e17: xor rcx, r11
    rcx = t152;

    // 0x142470e1c: or rcx, rdi
    rcx = t153;

    // 0x142470e26: sete dl
    rdx = t154;

    // 0x142470e33: mov r8, r12
    r8 = v5289;

    // 0x142470e36: xor r8, rdi
    r8 = t155;

    // 0x142470e39: imul r8, rdi
    r8 = t156;

    // 0x142470e3d: mov rcx, r8
    rcx = v5519;

    // 0x142470e40: shr rcx, 0x3c
    rcx = t157;

    // 0x142470e44: mov r11, r8
    r11 = v5519;

    // 0x142470e47: shr r11, 0x20
    r11 = t158;

    // 0x142470e4b: shr r11, cl
    r11 = t159;

    // 0x142470e4e: xor r11, r8
    r11 = t160;

    // 0x142470e51: imul r11, rdi
    r11 = t161;

    // 0x142470e55: xor r11, rax
    r11 = t162;

    // 0x142470e64: xor rcx, r11
    rcx = t163;

    // 0x142470e6e: sete al
    rax = t164;

    // 0x142470e71: and eax, edx
    rax = t165;

    // 0x142470e73: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3938;

    // 0x142470e77: or ecx, eax
    rcx = t166;

    // 0x142470e79: or ecx, esi
    rcx = t167;

    // 0x142470e7b: imul rcx, r10
    rcx = t168;

    // 0x142470e7f: add r9, qword ptr [rbp - 0x58]
    r9 = t169;

    // 0x142470e8d: add rdx, r9
    rdx = t170;

    // 0x142470e90: add rdx, rcx
    rdx = t171;

    // 0x142470e9d: mov r9, r15
    r9 = v4846;

    // 0x142470ea0: xor r9, r8
    r9 = v5651;

    // 0x142470ea7: mov rcx, r9
    rcx = v5662;

    // 0x142470eae: mov rdi, r9
    rdi = v5662;

    // 0x142470eb5: shr rdi, cl
    rdi = v5677;

    // 0x142470ec5: mov r10, r15
    r10 = v4846;

    // 0x142470ec8: xor r10, r9
    r10 = v5698;

    // 0x142470ecf: mov rcx, r10
    rcx = v5709;

    // 0x142470ed6: mov r11, r10
    r11 = v5709;

    // 0x142470eeb: mov rbx, r11
    rbx = v5749;

    // 0x142470ef8: mov r9, r15
    r9 = v4846;

    // 0x142470efb: xor r9, r8
    r9 = v5755;

    // 0x142470f02: mov rcx, r9
    rcx = v5766;

    // 0x142470f09: mov r10, r9
    r10 = v5766;

    // 0x142470f34: mov r10, r15
    r10 = v4846;

    // 0x142470f37: mov r12, r15
    r12 = v4846;

    // 0x142470f3e: xor r10, r8
    r10 = v5822;

    // 0x142470f45: mov rcx, r10
    rcx = v5846;

    // 0x142470f4c: mov r11, r10
    r11 = v5846;

    // 0x142470f6d: mov r15, qword ptr [rbp - 0x50]
    r15 = v3716;

    // 0x142470f9b: mov r10, r12
    r10 = v5826;

    // 0x142470f9e: xor r10, r9
    r10 = v5952;

    // 0x142470fa5: mov rcx, r10
    rcx = v5963;

    // 0x142470fac: mov r11, r10
    r11 = v5963;

    // 0x142470fdb: or eax, esi
    rax = t172;

    // 0x142470fe8: mov rbx, r15
    rbx = v5902;

    // 0x142470ff5: sub r12, r8
    r12 = v6074;

    // 0x142470ffc: add r12, r8
    r12 = v6050;

    // 0x142471009: mov r15, qword ptr [rbp - 0x70]
    r15 = v3787;

    // 0x14247100d: mov rdi, r15
    rdi = v6098;

    // 0x142471010: xor rdi, rsi
    rdi = t173;

    // 0x142471013: imul rdi, rsi
    rdi = t174;

    // 0x142471017: mov rcx, rdi
    rcx = v6109;

    // 0x14247101a: shr rcx, 0x3c
    rcx = t175;

    // 0x14247101e: mov r14, rdi
    r14 = v6109;

    // 0x142471021: shr r14, 0x20
    r14 = t176;

    // 0x142471025: shr r14, cl
    r14 = t177;

    // 0x142471032: mov r9, r15
    r9 = v6098;

    // 0x142471035: xor r9, r8
    r9 = t178;

    // 0x142471038: imul r9, r8
    r9 = t179;

    // 0x14247103c: mov rcx, r9
    rcx = v6149;

    // 0x14247103f: shr rcx, 0x3c
    rcx = t180;

    // 0x142471043: mov r10, r9
    r10 = v6149;

    // 0x142471046: shr r10, 0x20
    r10 = t181;

    // 0x14247104a: shr r10, cl
    r10 = t182;

    // 0x14247104d: xor r14, rdi
    r14 = t183;

    // 0x142471050: imul r14, rsi
    r14 = t184;

    // 0x142471054: xor r10, r9
    r10 = t185;

    // 0x142471057: imul r10, r8
    r10 = t186;

    // 0x14247105b: xor r10, r14
    r10 = t187;

    // 0x142471068: xor rsi, r10
    rsi = t188;

    // 0x142471075: mov r8, r15
    r8 = v6098;

    // 0x142471078: xor r8, rdi
    r8 = t189;

    // 0x14247107b: imul r8, rdi
    r8 = t190;

    // 0x14247107f: mov rcx, r8
    rcx = v6227;

    // 0x142471082: shr rcx, 0x3c
    rcx = t191;

    // 0x142471086: mov r9, r8
    r9 = v6227;

    // 0x142471089: shr r9, 0x20
    r9 = t192;

    // 0x14247108d: shr r9, cl
    r9 = t193;

    // 0x142471090: xor r9, r8
    r9 = t194;

    // 0x142471093: imul r9, rdi
    r9 = t195;

    // 0x142471097: xor r9, r14
    r9 = t196;

    // 0x1424710a4: xor rcx, r9
    rcx = t197;

    // 0x1424710a7: mov edi, eax
    rdi = t172;

    // 0x1424710a9: mov r9, rbx
    r9 = v6072;

    // 0x1424710bd: sub r13, r12
    r13 = v6305;

    // 0x1424710c4: or rcx, rsi
    rcx = t198;

    // 0x1424710c7: sete bl
    rbx = t199;

    // 0x1424710d4: mov rdi, r15
    rdi = v6098;

    // 0x1424710d7: xor rdi, rsi
    rdi = t200;

    // 0x1424710da: imul rdi, rsi
    rdi = t201;

    // 0x1424710de: mov rcx, rdi
    rcx = v6339;

    // 0x1424710e1: shr rcx, 0x3c
    rcx = t202;

    // 0x1424710e5: mov r8, rdi
    r8 = v6339;

    // 0x1424710e8: shr r8, 0x20
    r8 = t203;

    // 0x1424710ec: shr r8, cl
    r8 = t204;

    // 0x1424710ef: xor r8, rdi
    r8 = t205;

    // 0x1424710f2: imul r8, rsi
    r8 = t206;

    // 0x1424710fb: xor r8, r14
    r8 = t207;

    // 0x142471122: sete r9b
    r9 = t208;

    // 0x14247112c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6054;

    // 0x142471149: mov rsi, rcx
    rsi = v6435;

    // 0x14247115a: mov rdx, r15
    rdx = v6098;

    // 0x14247115d: add rsi, r15
    rsi = v6098;

    // 0x142471171: imul rsi, r15
    rsi = t209;

    // 0x14247117c: imul rcx, r15
    rcx = t210;

    // 0x142471191: imul rcx, r15
    rcx = t211;

    // 0x1424711a3: xor rdx, rdi
    rdx = t212;

    // 0x1424711a6: imul rdx, rdi
    rdx = t213;

    // 0x1424711aa: mov rcx, rdx
    rcx = v6543;

    // 0x1424711ad: shr rcx, 0x3c
    rcx = t214;

    // 0x1424711b1: mov rsi, rdx
    rsi = v6543;

    // 0x1424711b4: shr rsi, 0x20
    rsi = t215;

    // 0x1424711b8: shr rsi, cl
    rsi = t216;

    // 0x1424711bb: xor rsi, rdx
    rsi = t217;

    // 0x1424711be: imul rsi, rdi
    rsi = t218;

    // 0x1424711c2: xor rsi, r14
    rsi = t219;

    // 0x1424711cc: mov rcx, rsi
    rcx = v6583;

    // 0x1424711cf: sub rcx, r12
    rcx = v6601;

    // 0x1424711d2: sub rcx, r13
    rcx = v6603;

    // 0x1424711df: add r8, rcx
    r8 = t220;

    // 0x1424711ec: mov r14, qword ptr [rbp - 0x38]
    r14 = v3274;

    // 0x1424711f0: mov rdi, r14
    rdi = v6631;

    // 0x1424711f3: xor rdi, rdx
    rdi = t221;

    // 0x1424711f6: imul rdi, rdx
    rdi = t222;

    // 0x1424711fa: mov rcx, rdi
    rcx = v6642;

    // 0x1424711fd: shr rcx, 0x3c
    rcx = t223;

    // 0x142471201: mov r10, rdi
    r10 = v6642;

    // 0x142471204: shr r10, 0x20
    r10 = t224;

    // 0x142471208: shr r10, cl
    r10 = t225;

    // 0x14247120b: xor r10, rdi
    r10 = t226;

    // 0x14247120e: imul r10, rdx
    r10 = t227;

    // 0x142471212: xor r10, qword ptr [rbp - 0x28]
    r10 = t228;

    // 0x14247121a: mov r11, qword ptr [rbp - 0x30]
    r11 = v3901;

    // 0x14247121e: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3716;

    // 0x14247122a: mov rcx, rdx
    rcx = v6713;

    // 0x142471235: sub r10, r12
    r10 = v6682;

    // 0x142471238: sub r10, r13
    r10 = v6737;

    // 0x14247123b: sub r10, r8
    r10 = v6745;

    // 0x142471248: add rax, r10
    rax = t229;

    // 0x14247124f: sub r10, rax
    r10 = v6753;

    // 0x14247125c: add rdx, r10
    rdx = t230;

    // 0x142471263: sub r10, rdx
    r10 = v6775;

    // 0x142471270: xor r14, rbx
    r14 = t231;

    // 0x142471273: imul r14, rbx
    r14 = t232;

    // 0x142471277: mov rcx, r14
    rcx = v6814;

    // 0x14247127a: shr rcx, 0x3c
    rcx = t233;

    // 0x14247127e: mov r15, r14
    r15 = v6814;

    // 0x142471281: shr r15, 0x20
    r15 = t234;

    // 0x142471285: shr r15, cl
    r15 = t235;

    // 0x142471292: add rcx, r10
    rcx = t236;

    // 0x142471295: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3572;

    // 0x14247129f: xor r15, r14
    r15 = t237;

    // 0x1424712a2: imul r15, rbx
    r15 = t238;

    // 0x1424712a6: xor r15, qword ptr [rbp - 0xb0]
    r15 = t239;

    // 0x1424712ad: mov rdi, r11
    rdi = v6704;

    // 0x1424712b8: mov r10, r15
    r10 = v6884;

    // 0x1424712bb: sub r10, r12
    r10 = v6908;

    // 0x1424712be: sub r10, r13
    r10 = v6910;

    // 0x1424712c1: sub r10, r8
    r10 = v6918;

    // 0x1424712c4: sub r10, rax
    r10 = v6926;

    // 0x1424712c7: sub r10, rdx
    r10 = v6934;

    // 0x1424712ca: sub r10, rcx
    r10 = v6942;

    // 0x1424712d7: add rbx, r10
    rbx = t240;

    // 0x1424712da: add r12, qword ptr [rbp - 0xf8]
    r12 = v3735;

    // 0x1424712e1: add r12, r13
    r12 = v6968;

    // 0x1424712e4: add r12, r8
    r12 = v6976;

    // 0x1424712e7: add r12, rax
    r12 = v6984;

    // 0x1424712ea: add r12, rdx
    r12 = v6992;

    // 0x1424712ed: add r12, rcx
    r12 = v7000;

    // 0x142471301: add rax, rbx
    rax = v7018;

    // 0x142471308: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2909;

    // 0x14247130f: mov r13, qword ptr [rbp - 0x60]
    r13 = v4846;

    // 0x142471313: sub r8, r13
    r8 = v7049;

    // 0x142471316: mov rax, r8
    rax = v7053;

    // 0x142471319: mov r11, qword ptr [rbp - 0x10]
    r11 = v6054;

    // 0x14247132b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2792;

    // 0x14247132f: imul rcx, rsi
    rcx = t241;

    // 0x142471337: sub rcx, rdx
    rcx = v7073;

    // 0x14247133a: mov r10, qword ptr [rbp - 8]
    r10 = v6287;

    // 0x14247133e: mov rbx, r10
    rbx = v7087;

    // 0x142471345: add rax, rbx
    rax = v7091;

    // 0x142471348: sub r8, rax
    r8 = v7053;

    // 0x14247134b: mov rax, rdi
    rax = v6891;

    // 0x14247134e: or rax, r9
    rax = v6426;

    // 0x142471351: mov rdi, r9
    rdi = v6426;

    // 0x14247135c: sub rcx, rbx
    rcx = v7079;

    // 0x14247135f: sub rcx, r8
    rcx = v7137;

    // 0x14247136c: imul rax, rsi
    rax = t242;

    // 0x142471370: sub rax, rdx
    rax = v7155;

    // 0x142471373: sub rax, r8
    rax = v7159;

    // 0x142471376: sub rax, rbx
    rax = v7167;

    // 0x142471379: add rbx, rdx
    rbx = v7077;

    // 0x14247137c: add rbx, r8
    rbx = v7133;

    // 0x142471384: sub rax, rcx
    rax = v7175;

    // 0x14247138e: add rbx, rcx
    rbx = v7199;

    // 0x142471395: mov r12, qword ptr [rbp - 0x38]
    r12 = v3274;

    // 0x142471399: movsx rax, r12b
    rax = t243;

    // 0x1424713a7: imul rbx, rax
    rbx = t244;

    // 0x1424713b5: imul r13, rax
    r13 = t245;

    // 0x1424713c8: mov rax, qword ptr [rbp - 0x78]
    rax = v4922;

    // 0x1424713cc: mov rcx, rax
    rcx = v7263;

    // 0x1424713e6: sub r9, rax
    r9 = t246;

    // 0x1424713e9: add rbx, r9
    rbx = t247;

    // 0x1424713ec: mov rsi, rbx
    rsi = v7296;

    // 0x1424713f3: add r13, r9
    r13 = t248;

    // 0x1424713f6: sub r13, rsi
    r13 = v7310;

    // 0x1424713f9: mov r8, r13
    r8 = v7318;

    // 0x142471400: sub rbx, rsi
    rbx = v7296;

    // 0x142471403: sub rbx, r8
    rbx = v7332;

    // 0x142471410: mov r14, r12
    r14 = v7241;

    // 0x142471413: xor r14, r10
    r14 = t249;

    // 0x142471416: imul r14, r10
    r14 = t250;

    // 0x14247141a: mov rcx, r14
    rcx = v7359;

    // 0x14247141d: shr rcx, 0x3c
    rcx = t251;

    // 0x142471421: mov r11, r14
    r11 = v7359;

    // 0x142471424: shr r11, 0x20
    r11 = t252;

    // 0x142471428: shr r11, cl
    r11 = t253;

    // 0x14247142b: xor r11, r14
    r11 = t254;

    // 0x142471438: xor r12, r14
    r12 = t255;

    // 0x14247143b: imul r12, r14
    r12 = t256;

    // 0x14247143f: mov rcx, r12
    rcx = v7404;

    // 0x142471442: shr rcx, 0x3c
    rcx = t257;

    // 0x142471446: mov rax, r12
    rax = v7404;

    // 0x142471449: shr rax, 0x20
    rax = t258;

    // 0x14247144d: shr rax, cl
    rax = t259;

    // 0x142471450: imul r11, r10
    r11 = t260;

    // 0x142471454: xor rax, r12
    rax = t261;

    // 0x142471457: imul rax, r14
    rax = t262;

    // 0x14247145b: xor rax, r11
    rax = t263;

    // 0x142471468: xor rcx, rax
    rcx = t264;

    // 0x142471475: imul rcx, rax
    rcx = t265;

    // 0x142471479: add rdx, r9
    rdx = v7288;

    // 0x14247147c: mov rax, qword ptr [rbp - 0xe8]
    rax = v3858;

    // 0x142471483: add rax, r9
    rax = v7288;

    // 0x142471486: add rcx, r9
    rcx = t266;

    // 0x142471490: sub rdx, rsi
    rdx = v7470;

    // 0x142471493: sub rdx, r8
    rdx = v7507;

    // 0x14247149a: sub rax, rsi
    rax = v7480;

    // 0x14247149d: sub rax, r8
    rax = v7527;

    // 0x1424714a0: sub rcx, rsi
    rcx = v7488;

    // 0x1424714a3: sub rcx, r8
    rcx = v7543;

    // 0x1424714b1: sub rbx, rdx
    rbx = v7340;

    // 0x1424714b4: sub rax, rdx
    rax = v7535;

    // 0x1424714b7: sub rcx, rdx
    rcx = v7551;

    // 0x1424714ba: mov r8, qword ptr [rbp - 0x30]
    r8 = v6704;

    // 0x1424714c9: sub r13, rsi
    r13 = v7318;

    // 0x1424714cc: sub r13, rbx
    r13 = v7613;

    // 0x1424714cf: mov r14, qword ptr [rbp - 0x28]
    r14 = v6713;

    // 0x1424714de: sub rax, rbx
    rax = v7580;

    // 0x1424714e1: sub rax, r13
    rax = v7646;

    // 0x1424714ef: sub rcx, rbx
    rcx = v7588;

    // 0x1424714f2: sub rcx, r13
    rcx = v7677;

    // 0x1424714f5: sub rcx, rax
    rcx = v7685;

    // 0x142471502: add r10, rcx
    r10 = t267;

    // 0x142471505: mov rax, qword ptr [rbp - 0xf8]
    rax = v3735;

    // 0x14247150c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5908;

    // 0x14247151e: mov rax, rsi
    rax = v7717;

    // 0x142471524: mov r9, qword ptr [rbp - 0x10]
    r9 = v6054;

    // 0x14247152c: add r12, rax
    r12 = v7715;

    // 0x142471536: add rax, rcx
    rax = v7713;

    // 0x142471543: mov r11, rdx
    r11 = v7762;

    // 0x14247154e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6583;

    // 0x142471555: sub rcx, rax
    rcx = t268;

    // 0x142471558: sub rcx, r11
    rcx = v7780;

    // 0x14247155b: mov rdi, rcx
    rdi = v7788;

    // 0x142471568: add rcx, rdi
    rcx = t269;

    // 0x14247156e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6426;

    // 0x14247157e: sub r12, rdi
    r12 = v7808;

    // 0x142471581: mov rdi, rsi
    rdi = v7717;

    // 0x142471587: mov r13, r8
    r13 = v7596;

    // 0x14247158e: sub r12, rdi
    r12 = v7835;

    // 0x142471598: mov r14, qword ptr [rbp - 0x70]
    r14 = v6682;

    // 0x14247159c: sub r14, rax
    r14 = t270;

    // 0x14247159f: sub r14, r11
    r14 = v7881;

    // 0x1424715a2: sub r14, rcx
    r14 = v7889;

    // 0x1424715a5: sub r14, rdi
    r14 = v7897;

    // 0x1424715af: sub r14, r12
    r14 = v7905;

    // 0x1424715bc: add rdx, r14
    rdx = t271;

    // 0x1424715bf: sub r15, rax
    r15 = t272;

    // 0x1424715c2: sub r15, r11
    r15 = v7942;

    // 0x1424715c5: sub r15, rcx
    r15 = v7950;

    // 0x1424715d3: sub r15, rdi
    r15 = v7958;

    // 0x1424715d6: sub r15, r12
    r15 = v7981;

    // 0x1424715d9: sub r15, rdx
    r15 = v7989;

    // 0x1424715e6: add rax, r15
    rax = t273;

    // 0x1424715e9: mov r14, qword ptr [rbp - 0x40]
    r14 = v6855;

    // 0x142471600: or r14, r8
    r14 = v7596;

    // 0x142471607: mov rax, qword ptr [rbp - 0xd8]
    rax = v7203;

    // 0x142471628: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6024;

    // 0x14247162c: mov rax, qword ptr [rbp - 0x148]
    rax = v3748;

    // 0x142471653: add rdx, rax
    rdx = v8096;

    // 0x142471656: sub rcx, rax
    rcx = t274;

    // 0x142471663: imul r15, rax
    r15 = t275;

    // 0x142471671: imul r14, rax
    r14 = t276;

    // 0x142471675: add rcx, r10
    rcx = v8122;

    // 0x142471678: mov rax, rcx
    rax = v8142;

    // 0x14247167f: sub r10, rax
    r10 = v8110;

    // 0x142471682: add r15, r10
    r15 = v8132;

    // 0x142471685: add r14, r10
    r14 = v8138;

    // 0x142471688: mov r10, r15
    r10 = v8164;

    // 0x14247168b: mov r11, qword ptr [rbp - 8]
    r11 = v6287;

    // 0x142471693: add rax, r10
    rax = v8184;

    // 0x142471696: add rdx, rax
    rdx = v8114;

    // 0x142471699: sub rcx, rax
    rcx = v8142;

    // 0x14247169c: sub r14, r10
    r14 = v8172;

    // 0x14247169f: mov rax, r14
    rax = v8212;

    // 0x1424716a2: mov r8, rbx
    r8 = v7816;

    // 0x1424716a9: sub rcx, rax
    rcx = v8204;

    // 0x1424716b4: add rax, r10
    rax = v8184;

    // 0x1424716b7: sub r15, rax
    r15 = v8164;

    // 0x1424716ba: sub r15, rcx
    r15 = v8250;

    // 0x1424716bd: add rdx, rsi
    rdx = v8196;

    // 0x1424716c0: sub r14, rsi
    r14 = v8212;

    // 0x1424716c3: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6713;

    // 0x1424716cb: add rdx, r15
    rdx = v8266;

    // 0x1424716ce: sub r14, r15
    r14 = v8274;

    // 0x1424716d1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8047;

    // 0x1424716d9: add r14, rdx
    r14 = v8288;

    // 0x1424716dc: mov rax, qword ptr [rbp - 0xf0]
    rax = v3761;

    // 0x1424716e3: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4846;

    // 0x1424716e7: sub rax, rdx
    rax = v8318;

    // 0x1424716ea: mov r10, r11
    r10 = v8182;

    // 0x1424716ed: mov r15, r8
    r15 = v8222;

    // 0x1424716f0: or r11, r8
    r11 = v8222;

    // 0x1424716f3: mov rcx, r11
    rcx = v8334;

    // 0x1424716f6: or rcx, r9
    rcx = v7729;

    // 0x1424716fd: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4829;

    // 0x142471704: sub rsi, rdx
    rsi = v8354;

    // 0x142471707: add rdx, rcx
    rdx = v8350;

    // 0x14247170a: sub rsi, rcx
    rsi = v8356;

    // 0x14247170d: sub rax, rcx
    rax = v8322;

    // 0x142471714: add rdx, rsi
    rdx = v8388;

    // 0x142471717: sub rax, rsi
    rax = v8380;

    // 0x14247171e: add rax, rdx
    rax = v8392;

    // 0x142471728: mov r8, qword ptr [rbp - 0x140]
    r8 = v6487;

    // 0x14247172f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6441;

    // 0x142471736: add r8, rdx
    r8 = v8431;

    // 0x142471739: mov rcx, r10
    rcx = v8330;

    // 0x142471740: sub rdx, rcx
    rdx = v8433;

    // 0x142471743: mov rax, qword ptr [rbp - 0x138]
    rax = v6502;

    // 0x14247174a: add rax, rdx
    rax = v8457;

    // 0x14247174d: mov r9, qword ptr [rbp - 0x58]
    r9 = v6519;

    // 0x142471751: add r9, rdx
    r9 = v8467;

    // 0x142471758: add rcx, rdx
    rcx = v8477;

    // 0x14247175b: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6466;

    // 0x142471762: add rsi, rcx
    rsi = v8489;

    // 0x142471765: sub r8, rcx
    r8 = v8435;

    // 0x142471768: mov rcx, rax
    rcx = v8459;

    // 0x14247176b: sub rcx, rdx
    rcx = v8507;

    // 0x14247176e: mov rax, r9
    rax = v8469;

    // 0x142471771: sub rax, rdx
    rax = v8517;

    // 0x142471778: add rsi, rcx
    rsi = v8491;

    // 0x14247177b: sub r8, rcx
    r8 = v8499;

    // 0x14247177e: sub rax, rcx
    rax = v8519;

    // 0x142471785: add rsi, r8
    rsi = v8531;

    // 0x142471788: sub rax, r8
    rax = v8547;

    // 0x14247178f: mov r8, rdi
    r8 = v8304;

    // 0x142471792: add rax, rsi
    rax = v8559;

    // 0x1424717a8: add rcx, qword ptr [rbp - 0x78]
    rcx = v4922;

    // 0x1424717ac: add rcx, qword ptr [rbp - 0xb0]
    rcx = v8606;

    // 0x1424717b3: add rcx, qword ptr [rbp - 0x130]
    rcx = v8614;

    // 0x1424717ba: add rcx, qword ptr [rbp - 0x128]
    rcx = v8622;

    // 0x1424717c1: add rcx, qword ptr [rbp - 0x108]
    rcx = v8630;

    // 0x1424717c8: add rcx, qword ptr [rbp - 0xe8]
    rcx = v8638;

    // 0x1424717d3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6024;

    // 0x1424717d7: mov rax, qword ptr [rbp - 0x150]
    rax = v3815;

    // 0x1424717fe: add rcx, rax
    rcx = v8673;

    // 0x14247182b: add rdx, rsi
    rdx = v8687;

    // 0x14247182e: mov r15, rdx
    r15 = v8717;

    // 0x142471831: mov r9, qword ptr [rbp - 0x10]
    r9 = v6054;

    // 0x142471839: add rcx, r15
    rcx = v8729;

    // 0x14247183c: sub rsi, r15
    rsi = v8687;

    // 0x14247183f: add rbx, rsi
    rbx = v8741;

    // 0x142471842: mov r13, rbx
    r13 = v8749;

    // 0x14247184a: sub rsi, r13
    rsi = v8741;

    // 0x14247184d: add r10, rsi
    r10 = v8763;

    // 0x142471859: add r13, r15
    r13 = v8729;

    // 0x14247185c: sub rdx, r13
    rdx = v8717;

    // 0x14247185f: add rcx, rax
    rcx = v8783;

    // 0x142471862: sub rbx, rax
    rbx = v8749;

    // 0x142471865: sub rdx, rsi
    rdx = v8793;

    // 0x142471868: sub r10, rsi
    r10 = v8771;

    // 0x14247186b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6704;

    // 0x142471873: add rcx, rdx
    rcx = v8835;

    // 0x142471876: sub rbx, rdx
    rbx = v8809;

    // 0x142471879: sub r10, rdx
    r10 = v8825;

    // 0x14247187c: mov r13, qword ptr [rbp - 0x28]
    r13 = v6713;

    // 0x142471884: add rcx, rbx
    rcx = v8865;

    // 0x142471887: sub r10, rbx
    r10 = v8855;

    // 0x14247188e: add r10, rcx
    r10 = v8869;

    // 0x1424718a2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6024;

    // 0x1424718a6: mov r15, qword ptr [rbp - 0x158]
    r15 = v3841;

    // 0x1424718cd: sub rax, r15
    rax = t277;

    // 0x1424718da: add rbx, rax
    rbx = t278;

    // 0x1424718dd: add rcx, r15
    rcx = v8908;

    // 0x1424718e0: add rbx, rsi
    rbx = v8936;

    // 0x1424718e3: mov rax, rbx
    rax = v8952;

    // 0x1424718ea: add rcx, rax
    rcx = v8944;

    // 0x1424718ed: sub rsi, rax
    rsi = v8922;

    // 0x1424718f0: sub rbx, rax
    rbx = v8952;

    // 0x1424718fd: imul rax, r15
    rax = t279;

    // 0x142471901: add rax, rsi
    rax = v8992;

    // 0x142471908: sub rbx, r11
    rbx = v8982;

    // 0x14247190f: sub rax, r11
    rax = v8996;

    // 0x142471912: sub rax, rbx
    rax = v9020;

    // 0x14247191f: imul rdx, r15
    rdx = t280;

    // 0x142471923: add rdx, rsi
    rdx = v9038;

    // 0x142471926: add rcx, r11
    rcx = v8966;

    // 0x142471929: sub rdx, r11
    rdx = v9042;

    // 0x142471930: sub rdx, rax
    rdx = v9058;

    // 0x142471933: sub rdx, rbx
    rdx = v9070;

    // 0x142471936: add rbx, rcx
    rbx = v9050;

    // 0x142471939: add rbx, rax
    rbx = v9086;

    // 0x142471940: add rbx, rdx
    rbx = v9094;

    // 0x142471943: mov rax, qword ptr [rbp - 0x120]
    rax = v7735;

    // 0x14247194a: add rax, qword ptr [rbp - 0x48]
    rax = v9114;

    // 0x14247194e: add rax, qword ptr [rbp - 0x118]
    rax = v9116;

    // 0x142471955: add rax, r12
    rax = v9124;

    // 0x142471958: add rax, qword ptr [rbp - 0x90]
    rax = v9132;

    // 0x14247196c: add rsi, qword ptr [rbp - 0x110]
    rsi = v9150;

    // 0x142471973: mov r8, qword ptr [rbp - 0x178]
    r8 = v2835;

    // 0x14247197d: or al, byte ptr [rbp - 0x168]
    rax = t281;

    // 0x142471983: movzx eax, al
    rax = t282;

    // 0x1424719a4: add rdx, rcx
    rdx = v9201;

    // 0x1424719b1: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3735;

    // 0x1424719bb: or r8, rdi
    r8 = v9166;

    // 0x1424719be: mov r9, r8
    r9 = v9223;

    // 0x1424719c4: mov rax, qword ptr [rbp - 0xd0]
    rax = v5267;

    // 0x1424719cb: or rax, qword ptr [rbp - 0xe0]
    rax = v5165;

    // 0x1424719d8: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5575;

    // 0x1424719df: or r11, qword ptr [rbp - 0xc0]
    r11 = t283;

    // 0x1424719e6: mov r12, qword ptr [rbp - 0x160]
    r12 = v2673;

    // 0x1424719ed: mov r11, qword ptr [rbp - 0x50]
    r11 = v7030;

    // 0x1424719f5: mov r11, qword ptr [rbp - 0x68]
    r11 = v8067;

    // 0x142471a03: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v8412;

    // 0x142471a12: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8581;

    // 0x142471a1e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8646;

    // 0x142471a4a: setne al
    rax = t284;

    // 0x142471a50: or rax, r9
    rax = v9230;

    // 0x142471a53: imul rax, rcx
    rax = v9215;

    // 0x142471a61: add rsi, qword ptr [rbp - 0x70]
    rsi = t285;

    // 0x142471a6f: mov r13, qword ptr [rbp - 0x18]
    r13 = v6024;

    // 0x142471a81: lea rcx, [r9 + rdi]
    rcx = v9426;

    // 0x142471a8a: sub r9, rcx
    r9 = v9422;

    // 0x142471a97: lea r10, [r9 + r8]
    r10 = v9442;

    // 0x142471aa0: sub r9, r10
    r9 = v9434;

    // 0x142471aad: add r11, r9
    r11 = v9458;

    // 0x142471ab5: sub r9, r11
    r9 = v9450;

    // 0x142471ab8: add rdi, r9
    rdi = v9426;

    // 0x142471abb: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6704;

    // 0x142471ac7: sub rsi, rax
    rsi = t286;

    // 0x142471ada: mov r14, qword ptr [rbp - 0x28]
    r14 = v6713;

    // 0x142471ae2: add rbx, rsi
    rbx = v9516;

    // 0x142471afa: add rax, rdx
    rax = v9551;

    // 0x142471b13: add rax, qword ptr [rbp - 0x170]
    rax = v3774;

    // 0x142471b1a: sub r9, rdi
    r9 = v9472;

    // 0x142471b1d: add r8, r9
    r8 = v9442;

    // 0x142471b24: sub r9, r8
    r9 = v9592;

    // 0x142471b31: add rdx, r9
    rdx = v9620;

    // 0x142471b39: add rcx, rax
    rcx = v9584;

    // 0x142471b3c: add rcx, r10
    rcx = v9634;

    // 0x142471b3f: add rcx, r11
    rcx = v9642;

    // 0x142471b42: add rcx, rdi
    rcx = v9650;

    // 0x142471b45: add rcx, r8
    rcx = v9658;

    // 0x142471b48: add rcx, rdx
    rcx = v9666;

    // 0x142471b63: pop rbp
    rbp = v2057;

    // 0x1404909a8: mov rsp, r12
    rsp = v9266;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9281;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8310;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9305;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9318;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9331;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8889;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9106;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404909b8: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t287;
    *(uint8_t*)0x7fff001fee4e = t288;
    *(uint8_t*)0x7fff001fee4d = t289;
    *(uint8_t*)0x7fff001fee4c = t290;
    *(uint8_t*)0x7fff001fee4b = t291;
    *(uint8_t*)0x7fff001fee4a = t292;
    *(uint8_t*)0x7fff001fee49 = t293;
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
    *(uint8_t*)0x7fff001fee77 = t294;
    *(uint8_t*)0x7fff001fee76 = t295;
    *(uint8_t*)0x7fff001fee75 = t296;
    *(uint8_t*)0x7fff001fee74 = t297;
    *(uint8_t*)0x7fff001fee73 = t298;
    *(uint8_t*)0x7fff001fee72 = t299;
    *(uint8_t*)0x7fff001fee71 = t300;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t301;
    *(uint8_t*)0x7fff001fee96 = t302;
    *(uint8_t*)0x7fff001fee95 = t303;
    *(uint8_t*)0x7fff001fee94 = t304;
    *(uint8_t*)0x7fff001fee93 = t305;
    *(uint8_t*)0x7fff001fee92 = t306;
    *(uint8_t*)0x7fff001fee91 = t307;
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
    *(uint8_t*)0x7fff001feecf = t308;
    *(uint8_t*)0x7fff001feece = t309;
    *(uint8_t*)0x7fff001feecd = t310;
    *(uint8_t*)0x7fff001feecc = t311;
    *(uint8_t*)0x7fff001feecb = t312;
    *(uint8_t*)0x7fff001feeca = t313;
    *(uint8_t*)0x7fff001feec9 = t314;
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
    *(uint8_t*)0x7fff001fee27 = t315;
    *(uint8_t*)0x7fff001fee26 = t316;
    *(uint8_t*)0x7fff001fee25 = t317;
    *(uint8_t*)0x7fff001fee24 = t318;
    *(uint8_t*)0x7fff001fee23 = t319;
    *(uint8_t*)0x7fff001fee22 = t320;
    *(uint8_t*)0x7fff001fee21 = t321;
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
    *(uint8_t*)0x7fff001fef2f = t322;
    *(uint8_t*)0x7fff001fef2e = t323;
    *(uint8_t*)0x7fff001fef2d = t324;
    *(uint8_t*)0x7fff001fef2c = t325;
    *(uint8_t*)0x7fff001fef2b = t326;
    *(uint8_t*)0x7fff001fef2a = t327;
    *(uint8_t*)0x7fff001fef29 = t328;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t329;
    *(uint8_t*)0x7fff001fef3e = t330;
    *(uint8_t*)0x7fff001fef3d = t331;
    *(uint8_t*)0x7fff001fef3c = t332;
    *(uint8_t*)0x7fff001fef3b = t333;
    *(uint8_t*)0x7fff001fef3a = t334;
    *(uint8_t*)0x7fff001fef39 = t335;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t336;
    *(uint8_t*)0x7fff001fef46 = t337;
    *(uint8_t*)0x7fff001fef45 = t338;
    *(uint8_t*)0x7fff001fef44 = t339;
    *(uint8_t*)0x7fff001fef43 = t340;
    *(uint8_t*)0x7fff001fef42 = t341;
    *(uint8_t*)0x7fff001fef41 = t342;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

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
    *(uint8_t*)0x7fff001fef67 = t343;
    *(uint8_t*)0x7fff001fef66 = t344;
    *(uint8_t*)0x7fff001fef65 = t345;
    *(uint8_t*)0x7fff001fef64 = t346;
    *(uint8_t*)0x7fff001fef63 = t347;
    *(uint8_t*)0x7fff001fef62 = t348;
    *(uint8_t*)0x7fff001fef61 = t349;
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
    *(uint8_t*)0x7fff001fef97 = t350;
    *(uint8_t*)0x7fff001fef96 = t351;
    *(uint8_t*)0x7fff001fef95 = t352;
    *(uint8_t*)0x7fff001fef94 = t353;
    *(uint8_t*)0x7fff001fef93 = t354;
    *(uint8_t*)0x7fff001fef92 = t355;
    *(uint8_t*)0x7fff001fef91 = t356;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t357;
    *(uint8_t*)0x7fff001fef9e = t358;
    *(uint8_t*)0x7fff001fef9d = t359;
    *(uint8_t*)0x7fff001fef9c = t360;
    *(uint8_t*)0x7fff001fef9b = t361;
    *(uint8_t*)0x7fff001fef9a = t362;
    *(uint8_t*)0x7fff001fef99 = t363;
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
    *(uint8_t*)0x7fff001fefb7 = t364;
    *(uint8_t*)0x7fff001fefb6 = t365;
    *(uint8_t*)0x7fff001fefb5 = t366;
    *(uint8_t*)0x7fff001fefb4 = t367;
    *(uint8_t*)0x7fff001fefb3 = t368;
    *(uint8_t*)0x7fff001fefb2 = t369;
    *(uint8_t*)0x7fff001fefb1 = t370;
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

    // 0x140495761: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427a2a65: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427a2a76: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1424705a2: push rbp
    *(uint8_t*)0x7fff001fee37 = t343;
    *(uint8_t*)0x7fff001fee36 = t344;
    *(uint8_t*)0x7fff001fee35 = t345;
    *(uint8_t*)0x7fff001fee34 = t346;
    *(uint8_t*)0x7fff001fee33 = t347;
    *(uint8_t*)0x7fff001fee32 = t348;
    *(uint8_t*)0x7fff001fee31 = t349;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424705b2: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t371;
    *(uint8_t*)0x7fff001fedce = t372;
    *(uint8_t*)0x7fff001fedcd = t373;
    *(uint8_t*)0x7fff001fedcc = t374;
    *(uint8_t*)0x7fff001fedcb = t375;
    *(uint8_t*)0x7fff001fedca = t376;
    *(uint8_t*)0x7fff001fedc9 = t377;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x1424705be: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x5f;
    *(uint8_t*)0x7fff001fedae = 0xf2;
    *(uint8_t*)0x7fff001fedad = 0xd1;
    *(uint8_t*)0x7fff001fedac = 0x13;
    *(uint8_t*)0x7fff001fedab = 0xc7;
    *(uint8_t*)0x7fff001fedaa = 0xd3;
    *(uint8_t*)0x7fff001feda9 = 0xf5;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x1424705d1: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdd23e17d60c43565;

    // 0x1424705d7: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2835;

    // 0x1424705eb: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdd23e17d60c43566;

    // 0x142470611: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t378;
    *(uint8_t*)0x7fff001fee2e = t379;
    *(uint8_t*)0x7fff001fee2d = t380;
    *(uint8_t*)0x7fff001fee2c = t381;
    *(uint8_t*)0x7fff001fee2b = t382;
    *(uint8_t*)0x7fff001fee2a = t383;
    *(uint8_t*)0x7fff001fee29 = t384;
    *(uint64_t*)0x7fff001fee28 = v2880;

    // 0x142470626: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t385;
    *(uint8_t*)0x7fff001fed5e = t386;
    *(uint8_t*)0x7fff001fed5d = t387;
    *(uint8_t*)0x7fff001fed5c = t388;
    *(uint8_t*)0x7fff001fed5b = t389;
    *(uint8_t*)0x7fff001fed5a = t390;
    *(uint8_t*)0x7fff001fed59 = t391;
    *(uint64_t*)0x7fff001fed58 = v2909;

    // 0x14247062d: movzx ecx, cl
    *(bytes<0>*)<sym> = t392;
    *(bytes<0>*)<sym> = t393;

    // 0x1424706a8: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t394;
    *(uint8_t*)0x7fff001fee16 = t395;
    *(uint8_t*)0x7fff001fee15 = t396;
    *(uint8_t*)0x7fff001fee14 = t397;
    *(uint8_t*)0x7fff001fee13 = t398;
    *(uint8_t*)0x7fff001fee12 = t399;
    *(uint8_t*)0x7fff001fee11 = t400;
    *(uint64_t*)0x7fff001fee10 = v3051;

    // 0x1424706de: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t401;
    *(uint8_t*)0x7fff001fee0e = t402;
    *(uint8_t*)0x7fff001fee0d = t403;
    *(uint8_t*)0x7fff001fee0c = t404;
    *(uint8_t*)0x7fff001fee0b = t405;
    *(uint8_t*)0x7fff001fee0a = t406;
    *(uint8_t*)0x7fff001fee09 = t407;
    *(uint64_t*)0x7fff001fee08 = v2987;

    // 0x1424706f4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3156;

    // 0x142470742: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3257;

    // 0x1424707c7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t408;
    *(uint8_t*)0x7fff001fedfe = t409;
    *(uint8_t*)0x7fff001fedfd = t410;
    *(uint8_t*)0x7fff001fedfc = t411;
    *(uint8_t*)0x7fff001fedfb = t412;
    *(uint8_t*)0x7fff001fedfa = t413;
    *(uint8_t*)0x7fff001fedf9 = t414;
    *(uint64_t*)0x7fff001fedf8 = v3274;

    // 0x1424707ed: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t415;
    *(uint8_t*)0x7fff001fed86 = t416;
    *(uint8_t*)0x7fff001fed85 = t417;
    *(uint8_t*)0x7fff001fed84 = t418;
    *(uint8_t*)0x7fff001fed83 = t419;
    *(uint8_t*)0x7fff001fed82 = t420;
    *(uint8_t*)0x7fff001fed81 = t421;
    *(uint64_t*)0x7fff001fed80 = v3378;

    // 0x142470840: cmp r10, rcx
    *(bytes<0>*)<sym> = t422;

    // 0x14247084d: and r8d, esi
    *(bytes<0>*)<sym> = t423;

    // 0x142470856: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t424;
    *(uint8_t*)0x7fff001fedf6 = t425;
    *(uint8_t*)0x7fff001fedf5 = t426;
    *(uint8_t*)0x7fff001fedf4 = t427;
    *(uint8_t*)0x7fff001fedf3 = t428;
    *(uint8_t*)0x7fff001fedf2 = t429;
    *(uint8_t*)0x7fff001fedf1 = t430;
    *(uint64_t*)0x7fff001fedf0 = v3572;

    // 0x142470871: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t431;
    *(uint8_t*)0x7fff001fedde = t432;
    *(uint8_t*)0x7fff001feddd = t433;
    *(uint8_t*)0x7fff001feddc = t434;
    *(uint8_t*)0x7fff001feddb = t435;
    *(uint8_t*)0x7fff001fedda = t436;
    *(uint8_t*)0x7fff001fedd9 = t437;
    *(uint64_t*)0x7fff001fedd8 = v3611;

    // 0x1424708c2: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3701;

    // 0x1424708e2: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0xf6;
    *(uint8_t*)0x7fff001fed3e = 0x61;
    *(uint8_t*)0x7fff001fed3d = 0x45;
    *(uint8_t*)0x7fff001fed3c = 0x57;
    *(uint8_t*)0x7fff001fed3b = 0x32;
    *(uint8_t*)0x7fff001fed3a = 0x52;
    *(uint8_t*)0x7fff001fed39 = 0x48;
    *(uint64_t*)0x7fff001fed38 = v3735;

    // 0x1424708ee: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t438;
    *(uint8_t*)0x7fff001fecee = t439;
    *(uint8_t*)0x7fff001feced = t440;
    *(uint8_t*)0x7fff001fecec = t441;
    *(uint8_t*)0x7fff001feceb = t442;
    *(uint8_t*)0x7fff001fecea = t443;
    *(uint8_t*)0x7fff001fece9 = t444;
    *(uint64_t*)0x7fff001fece8 = v3748;

    // 0x1424708fd: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t445;
    *(uint8_t*)0x7fff001fed46 = t446;
    *(uint8_t*)0x7fff001fed45 = t447;
    *(uint8_t*)0x7fff001fed44 = t448;
    *(uint8_t*)0x7fff001fed43 = t449;
    *(uint8_t*)0x7fff001fed42 = t450;
    *(uint8_t*)0x7fff001fed41 = t451;
    *(uint64_t*)0x7fff001fed40 = v3761;

    // 0x14247090c: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x3d;
    *(uint64_t*)0x7fff001fecc0 = v3774;

    // 0x14247091b: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t452;
    *(uint8_t*)0x7fff001fedc6 = t453;
    *(uint8_t*)0x7fff001fedc5 = t454;
    *(uint8_t*)0x7fff001fedc4 = t455;
    *(uint8_t*)0x7fff001fedc3 = t456;
    *(uint8_t*)0x7fff001fedc2 = t457;
    *(uint8_t*)0x7fff001fedc1 = t458;
    *(uint64_t*)0x7fff001fedc0 = v3787;

    // 0x14247092f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t459;
    *(uint8_t*)0x7fff001fee1e = t460;
    *(uint8_t*)0x7fff001fee1d = t461;
    *(uint8_t*)0x7fff001fee1c = t462;
    *(uint8_t*)0x7fff001fee1b = t463;
    *(uint8_t*)0x7fff001fee1a = t464;
    *(uint8_t*)0x7fff001fee19 = t465;
    *(uint64_t*)0x7fff001fee18 = v3802;

    // 0x14247093b: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3815;

    // 0x14247094a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t466;
    *(uint8_t*)0x7fff001fee26 = t467;
    *(uint8_t*)0x7fff001fee25 = t468;
    *(uint8_t*)0x7fff001fee24 = t469;
    *(uint8_t*)0x7fff001fee23 = t470;
    *(uint8_t*)0x7fff001fee22 = t471;
    *(uint8_t*)0x7fff001fee21 = t472;
    *(uint64_t*)0x7fff001fee20 = v3828;

    // 0x142470956: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t473;
    *(uint8_t*)0x7fff001fecde = t474;
    *(uint8_t*)0x7fff001fecdd = t475;
    *(uint8_t*)0x7fff001fecdc = t476;
    *(uint8_t*)0x7fff001fecdb = t477;
    *(uint8_t*)0x7fff001fecda = t478;
    *(uint8_t*)0x7fff001fecd9 = t479;
    *(uint64_t*)0x7fff001fecd8 = v3841;

    // 0x14247096f: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v3858;

    // 0x142470990: and eax, edx
    *(bytes<0>*)<sym> = t480;

    // 0x142470992: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t481;
    *(uint8_t*)0x7fff001fee06 = t482;
    *(uint8_t*)0x7fff001fee05 = t483;
    *(uint8_t*)0x7fff001fee04 = t484;
    *(uint8_t*)0x7fff001fee03 = t485;
    *(uint8_t*)0x7fff001fee02 = t486;
    *(uint8_t*)0x7fff001fee01 = t487;
    *(uint64_t*)0x7fff001fee00 = v3901;

    // 0x1424709a6: or r10d, eax
    *(bytes<0>*)<sym> = t488;

    // 0x1424709a9: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t489;
    *(uint8_t*)0x7fff001fee16 = t490;
    *(uint8_t*)0x7fff001fee15 = t491;
    *(uint8_t*)0x7fff001fee14 = t492;
    *(uint8_t*)0x7fff001fee13 = t493;
    *(uint8_t*)0x7fff001fee12 = t494;
    *(uint8_t*)0x7fff001fee11 = t495;
    *(uint64_t*)0x7fff001fee10 = v3938;

    // 0x1424709b7: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3716;

    // 0x1424709c2: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t496;
    *(uint8_t*)0x7fff001fedd6 = t497;
    *(uint8_t*)0x7fff001fedd5 = t498;
    *(uint8_t*)0x7fff001fedd4 = t499;
    *(uint8_t*)0x7fff001fedd3 = t500;
    *(uint8_t*)0x7fff001fedd2 = t501;
    *(uint8_t*)0x7fff001fedd1 = t502;
    *(uint64_t*)0x7fff001fedd0 = v3991;

    // 0x1424709e0: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v4034;

    // 0x1424709ec: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v3800;

    // 0x142470a0e: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v4107;

    // 0x142470a15: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t503;
    *(uint8_t*)0x7fff001fed6e = t504;
    *(uint8_t*)0x7fff001fed6d = t505;
    *(uint8_t*)0x7fff001fed6c = t506;
    *(uint8_t*)0x7fff001fed6b = t507;
    *(uint8_t*)0x7fff001fed6a = t508;
    *(uint8_t*)0x7fff001fed69 = t509;
    *(uint64_t*)0x7fff001fed68 = v4079;

    // 0x142470a1f: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v4068;

    // 0x142470a2a: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4149;

    // 0x142470a42: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x142470a67: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4223;

    // 0x142470a77: lea r8d, [rcx + r11]
    *(bytes<0>*)<sym> = t510;

    // 0x142470a96: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4298;

    // 0x142470aa4: and esi, eax
    *(bytes<0>*)<sym> = t511;

    // 0x142470aa6: and r8d, eax
    *(bytes<0>*)<sym> = t511;

    // 0x142470ac1: add r14d, r9d
    *(bytes<0>*)<sym> = t512;

    // 0x142470ac6: cmp ebx, esi
    *(bytes<0>*)<sym> = t513;

    // 0x142470ace: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142470ad5: mov dword ptr [rbp - 0x98], r10d
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x142470adc: add r14d, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x142470af2: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t515;
    *(uint8_t*)0x7fff001fedee = t516;
    *(uint8_t*)0x7fff001feded = t517;
    *(uint8_t*)0x7fff001fedec = t518;
    *(uint8_t*)0x7fff001fedeb = t519;
    *(uint8_t*)0x7fff001fedea = t520;
    *(uint8_t*)0x7fff001fede9 = t521;
    *(uint64_t*)0x7fff001fede8 = v4456;

    // 0x142470afb: and ebx, esi
    *(bytes<0>*)<sym> = t522;

    // 0x142470afd: and edx, esi
    *(bytes<0>*)<sym> = t522;

    // 0x142470b09: cmp eax, ebx
    *(bytes<0>*)<sym> = t523;

    // 0x142470b1b: sub r9d, eax
    *(bytes<0>*)<sym> = t524;

    // 0x142470b1e: add r9d, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x142470b21: and r9d, esi
    *(bytes<0>*)<sym> = t526;

    // 0x142470b2c: cmp r9d, edx
    *(bytes<0>*)<sym> = t527;

    // 0x142470b33: and r10d, ecx
    *(bytes<0>*)<sym> = t528;

    // 0x142470b36: or r10d, r14d
    *(bytes<0>*)<sym> = t529;

    // 0x142470b7b: cmp qword ptr [rbp - 0xe0], rsi
    *(bytes<0>*)<sym> = v4149;

    // 0x142470b92: cmp rdi, rsi
    *(bytes<0>*)<sym> = v4241;

    // 0x142470bb6: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142470bdc: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142470bee: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4829;

    // 0x142470c11: add edx, r11d
    *(bytes<0>*)<sym> = t530;

    // 0x142470c16: add edx, r10d
    *(bytes<0>*)<sym> = t531;

    // 0x142470c33: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t532;
    *(uint8_t*)0x7fff001fedbe = t533;
    *(uint8_t*)0x7fff001fedbd = t534;
    *(uint8_t*)0x7fff001fedbc = t535;
    *(uint8_t*)0x7fff001fedbb = t536;
    *(uint8_t*)0x7fff001fedba = t537;
    *(uint8_t*)0x7fff001fedb9 = t538;
    *(uint64_t*)0x7fff001fedb8 = v4922;

    // 0x142470d08: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5165;

    // 0x142470d48: mov qword ptr [rcx + r11], rbx
    *(uint8_t*)0x7fff001ff00f = t539;
    *(uint8_t*)0x7fff001ff00e = t540;
    *(uint8_t*)0x7fff001ff00d = t541;
    *(uint8_t*)0x7fff001ff00c = t542;
    *(uint8_t*)0x7fff001ff00b = t543;
    *(uint8_t*)0x7fff001ff00a = t544;
    *(uint8_t*)0x7fff001ff009 = t545;
    *(uint64_t*)0x7fff001ff008 = v4929;

    // 0x142470d65: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5267;

    // 0x142470e1f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t546;
    *(uint8_t*)0x7fff001fed76 = t547;
    *(uint8_t*)0x7fff001fed75 = t548;
    *(uint8_t*)0x7fff001fed74 = t549;
    *(uint8_t*)0x7fff001fed73 = t550;
    *(uint8_t*)0x7fff001fed72 = t551;
    *(uint8_t*)0x7fff001fed71 = t552;
    *(uint64_t*)0x7fff001fed70 = v5488;

    // 0x142470e67: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t553;
    *(uint8_t*)0x7fff001fed7e = t554;
    *(uint8_t*)0x7fff001fed7d = t555;
    *(uint8_t*)0x7fff001fed7c = t556;
    *(uint8_t*)0x7fff001fed7b = t557;
    *(uint8_t*)0x7fff001fed7a = t558;
    *(uint8_t*)0x7fff001fed79 = t559;
    *(uint64_t*)0x7fff001fed78 = v5575;

    // 0x142470e71: and eax, edx
    *(bytes<0>*)<sym> = t560;

    // 0x142470e77: or ecx, eax
    *(bytes<0>*)<sym> = t561;

    // 0x142470e79: or ecx, esi
    *(bytes<0>*)<sym> = t562;

    // 0x142470f3a: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4846;

    // 0x142470f78: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v5908;

    // 0x142470fca: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xde533586793ff94f;

    // 0x142470fd7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6024;

    // 0x142470fdb: or eax, esi
    *(bytes<0>*)<sym> = t563;

    // 0x142470fe4: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6054;

    // 0x1424710af: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6287;

    // 0x142471108: cmp r8, rsi
    *(bytes<0>*)<sym> = t564;

    // 0x142471115: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6407;

    // 0x142471142: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6441;

    // 0x142471160: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t565;
    *(uint8_t*)0x7fff001fed96 = t566;
    *(uint8_t*)0x7fff001fed95 = t567;
    *(uint8_t*)0x7fff001fed94 = t568;
    *(uint8_t*)0x7fff001fed93 = t569;
    *(uint8_t*)0x7fff001fed92 = t570;
    *(uint8_t*)0x7fff001fed91 = t571;
    *(uint64_t*)0x7fff001fed90 = v6466;

    // 0x142471175: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t572;
    *(uint8_t*)0x7fff001fecf6 = t573;
    *(uint8_t*)0x7fff001fecf5 = t574;
    *(uint8_t*)0x7fff001fecf4 = t575;
    *(uint8_t*)0x7fff001fecf3 = t576;
    *(uint8_t*)0x7fff001fecf2 = t577;
    *(uint8_t*)0x7fff001fecf1 = t578;
    *(uint64_t*)0x7fff001fecf0 = v6487;

    // 0x142471180: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t579;
    *(uint8_t*)0x7fff001fecfe = t580;
    *(uint8_t*)0x7fff001fecfd = t581;
    *(uint8_t*)0x7fff001fecfc = t582;
    *(uint8_t*)0x7fff001fecfb = t583;
    *(uint8_t*)0x7fff001fecfa = t584;
    *(uint8_t*)0x7fff001fecf9 = t585;
    *(uint64_t*)0x7fff001fecf8 = v6502;

    // 0x142471195: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t586;
    *(uint8_t*)0x7fff001fedde = t587;
    *(uint8_t*)0x7fff001feddd = t588;
    *(uint8_t*)0x7fff001feddc = t589;
    *(uint8_t*)0x7fff001feddb = t590;
    *(uint8_t*)0x7fff001fedda = t591;
    *(uint8_t*)0x7fff001fedd9 = t592;
    *(uint64_t*)0x7fff001fedd8 = v6519;

    // 0x1424711c5: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t593;
    *(uint8_t*)0x7fff001feda6 = t594;
    *(uint8_t*)0x7fff001feda5 = t595;
    *(uint8_t*)0x7fff001feda4 = t596;
    *(uint8_t*)0x7fff001feda3 = t597;
    *(uint8_t*)0x7fff001feda2 = t598;
    *(uint8_t*)0x7fff001feda1 = t599;
    *(uint64_t*)0x7fff001feda0 = v6583;

    // 0x142471216: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t600;
    *(uint8_t*)0x7fff001fedc6 = t601;
    *(uint8_t*)0x7fff001fedc5 = t602;
    *(uint8_t*)0x7fff001fedc4 = t603;
    *(uint8_t*)0x7fff001fedc3 = t604;
    *(uint8_t*)0x7fff001fedc2 = t605;
    *(uint8_t*)0x7fff001fedc1 = t606;
    *(uint64_t*)0x7fff001fedc0 = v6682;

    // 0x14247122d: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6713;

    // 0x14247129b: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v6855;

    // 0x1424712b0: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6704;

    // 0x142471304: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x77;
    *(uint8_t*)0x7fff001fede6 = 0x14;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x34;
    *(uint8_t*)0x7fff001fede3 = 0x26;
    *(uint8_t*)0x7fff001fede2 = 0x6c;
    *(uint8_t*)0x7fff001fede1 = 0xe9;
    *(uint64_t*)0x7fff001fede0 = v7030;

    // 0x142471354: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6426;

    // 0x142471387: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t607;
    *(uint8_t*)0x7fff001fed5e = t608;
    *(uint8_t*)0x7fff001fed5d = t609;
    *(uint8_t*)0x7fff001fed5c = t610;
    *(uint8_t*)0x7fff001fed5b = t611;
    *(uint8_t*)0x7fff001fed5a = t612;
    *(uint8_t*)0x7fff001fed59 = t613;
    *(uint64_t*)0x7fff001fed58 = v7203;

    // 0x142471391: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v7222;

    // 0x1424713d4: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7267;

    // 0x142471489: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7306;

    // 0x1424714aa: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7559;

    // 0x1424714c2: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7598;

    // 0x1424714d7: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7631;

    // 0x1424714e8: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7662;

    // 0x14247152f: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x9d;
    *(uint8_t*)0x7fff001fed16 = 0xfa;
    *(uint8_t*)0x7fff001fed15 = 0xf5;
    *(uint8_t*)0x7fff001fed14 = 0xf6;
    *(uint8_t*)0x7fff001fed13 = 0x65;
    *(uint8_t*)0x7fff001fed12 = 0xe5;
    *(uint8_t*)0x7fff001fed11 = 0x70;
    *(uint64_t*)0x7fff001fed10 = v7735;

    // 0x14247157a: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7822;

    // 0x1424715a8: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7855;

    // 0x1424715cc: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7966;

    // 0x1424715f1: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v8017;

    // 0x1424715f9: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8032;

    // 0x142471603: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8047;

    // 0x142471612: add qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8067;

    // 0x142471721: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8412;

    // 0x142471795: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t614;
    *(uint8_t*)0x7fff001fedde = t615;
    *(uint8_t*)0x7fff001feddd = t616;
    *(uint8_t*)0x7fff001feddc = t617;
    *(uint8_t*)0x7fff001feddb = t618;
    *(uint8_t*)0x7fff001fedda = t619;
    *(uint8_t*)0x7fff001fedd9 = t620;
    *(uint64_t*)0x7fff001fedd8 = v8581;

    // 0x1424717cf: add qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t621;
    *(uint8_t*)0x7fff001fedfe = t622;
    *(uint8_t*)0x7fff001fedfd = t623;
    *(uint8_t*)0x7fff001fedfc = t624;
    *(uint8_t*)0x7fff001fedfb = t625;
    *(uint8_t*)0x7fff001fedfa = t626;
    *(uint8_t*)0x7fff001fedf9 = t627;
    *(uint64_t*)0x7fff001fedf8 = v8646;

    // 0x142471983: movzx eax, al
    *(bytes<0>*)<sym> = t628;
    *(bytes<0>*)<sym> = t629;

    // 0x1424719f1: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0x77;
    *(uint8_t*)0x7fff001fee46 = 0x14;
    *(uint8_t*)0x7fff001fee45 = 0x60;
    *(uint8_t*)0x7fff001fee44 = 0x34;
    *(uint8_t*)0x7fff001fee43 = 0x26;
    *(uint8_t*)0x7fff001fee42 = 0x6c;
    *(uint8_t*)0x7fff001fee41 = 0xe9;
    *(uint64_t*)0x7fff001fee40 = v9268;

    // 0x1424719f9: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9281;

    // 0x1424719fe: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t630;
    *(uint8_t*)0x7fff001fee76 = t631;
    *(uint8_t*)0x7fff001fee75 = t632;
    *(uint8_t*)0x7fff001fee74 = t633;
    *(uint8_t*)0x7fff001fee73 = t634;
    *(uint8_t*)0x7fff001fee72 = t635;
    *(uint8_t*)0x7fff001fee71 = t636;
    *(uint64_t*)0x7fff001fee70 = v8310;

    // 0x142471a0a: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v9305;

    // 0x142471a16: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t637;
    *(uint8_t*)0x7fff001fef2e = t638;
    *(uint8_t*)0x7fff001fef2d = t639;
    *(uint8_t*)0x7fff001fef2c = t640;
    *(uint8_t*)0x7fff001fef2b = t641;
    *(uint8_t*)0x7fff001fef2a = t642;
    *(uint8_t*)0x7fff001fef29 = t643;
    *(uint64_t*)0x7fff001fef28 = v9318;

    // 0x142471a22: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t644;
    *(uint8_t*)0x7fff001fef36 = t645;
    *(uint8_t*)0x7fff001fef35 = t646;
    *(uint8_t*)0x7fff001fef34 = t647;
    *(uint8_t*)0x7fff001fef33 = t648;
    *(uint8_t*)0x7fff001fef32 = t649;
    *(uint8_t*)0x7fff001fef31 = t650;
    *(uint64_t*)0x7fff001fef30 = v9331;

    // 0x142471a2a: mov qword ptr [r12 + 0x128], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8889;

    // 0x142471a32: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t651;
    *(uint8_t*)0x7fff001fefb6 = t652;
    *(uint8_t*)0x7fff001fefb5 = t653;
    *(uint8_t*)0x7fff001fefb4 = t654;
    *(uint8_t*)0x7fff001fefb3 = t655;
    *(uint8_t*)0x7fff001fefb2 = t656;
    *(uint8_t*)0x7fff001fefb1 = t657;
    *(uint64_t*)0x7fff001fefb0 = v9106;

    // 0x142471a3a: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x1;
    *(uint8_t*)0x7fff001fefde = 0x18;
    *(uint8_t*)0x7fff001fefdd = 0x9f;
    *(uint8_t*)0x7fff001fefdc = 0xde;
    *(uint8_t*)0x7fff001fefdb = 0x5e;
    *(uint8_t*)0x7fff001fefda = 0x38;
    *(uint8_t*)0x7fff001fefd9 = 0x43;
    *(uint64_t*)0x7fff001fefd8 = v9158;

    // 0x142471a42: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xc9;
    *(uint8_t*)0x7fff001fefe6 = 0x90;
    *(uint8_t*)0x7fff001fefe5 = 0x40;
    *(uint8_t*)0x7fff001fefe4 = 0x46;
    *(uint8_t*)0x7fff001fefe3 = 0x42;
    *(uint8_t*)0x7fff001fefe2 = 0xb0;
    *(uint8_t*)0x7fff001fefe1 = 0xf7;
    *(uint64_t*)0x7fff001fefe0 = v9203;

    // 0x142471ae5: mov qword ptr [r12 + 0x1a8], rbx
    *(uint8_t*)0x7fff001fefef = 0x44;
    *(uint8_t*)0x7fff001fefee = 0x25;
    *(uint8_t*)0x7fff001fefed = 0xd1;
    *(uint8_t*)0x7fff001fefec = 0x86;
    *(uint8_t*)0x7fff001fefeb = 0xa9;
    *(uint8_t*)0x7fff001fefea = 0xbd;
    *(uint8_t*)0x7fff001fefe9 = 0x82;
    *(uint64_t*)0x7fff001fefe8 = v9530;

    // 0x142471afd: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xc2;
    *(uint8_t*)0x7fff001feff6 = 0xde;
    *(uint8_t*)0x7fff001feff5 = 0x83;
    *(uint8_t*)0x7fff001feff4 = 0x6;
    *(uint8_t*)0x7fff001feff3 = 0x17;
    *(uint8_t*)0x7fff001feff2 = 0x34;
    *(uint8_t*)0x7fff001feff1 = 0xce;
    *(uint64_t*)0x7fff001feff0 = v9559;

    // 0x1404909ab: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x9;
    *(uint64_t*)0x7fff001fee38 = 0x1404909b0;

    // 0x1404909b8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x9;
    *(uint64_t*)0x7fff001feff8 = 0x1404909bc;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;
```
