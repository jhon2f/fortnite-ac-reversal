# Devirtualized pseudocode — chain driver_14043df1b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043df1b` |
| seed | `0x52e7e8d2f99ca9b3` |
| insns_emulated | `3516` |
| expected_insns | `877` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1422` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 841 |
| raw mem_writes | 6203 |
| stmts after lifting | 1974 |
| constant-only writes before fold | 1051 |
| constant-only writes after fold  | 1051 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 492 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff034
   rcx = 0x0
   rdx = 0x400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1424
```

## CSE common sub-expressions

```
    t1 = (v3045 ^ v3043)
    t2 = (v3047 * v3043)
    t3 = (v3058 >> 0x3c)
    t4 = (v3067 >> 0x20)
    t5 = (v3069 >> (zext<64>(extract<7:0>(v3060)) & 0x3f))
    t6 = (v3076 ^ v3054)
    t7 = (v3106 * v3043)
    t8 = (v3119 ^ v3117)
    t9 = (v3121 * v3117)
   t10 = (v3132 >> 0x3c)
   t11 = (v3141 >> 0x20)
   t12 = (v3143 >> (zext<64>(extract<7:0>(v3134)) & 0x3f))
   t13 = (v3150 ^ v3128)
   t14 = (v3157 * v3117)
   t15 = (v3164 ^ v3113)
   t16 = (v3175 ^ v3168)
   t17 = (v3186 ^ v3184)
   t18 = (v3201 * v3184)
   t19 = (v3212 >> 0x3c)
   t20 = (v3221 >> 0x20)
   t21 = (v3223 >> (zext<64>(extract<7:0>(v3214)) & 0x3f))
   t22 = (v3230 ^ v3208)
   t23 = (v3237 * v3184)
   t24 = (v3244 ^ v3113)
   t25 = (v3266 ^ v3248)
   t26 = (v3367 + v2055)
   t27 = (v3268 | v3177)
   t28 = concat(0x0, ((v3405 == 1) ? 0x1 : 0x0))
   t29 = (v3188 ^ v3409)
   t30 = (v3411 * v3409)
   t31 = (v3422 >> 0x3c)
   t32 = (v3431 >> 0x20)
   t33 = (v3433 >> (zext<64>(extract<7:0>(v3424)) & 0x3f))
   t34 = (v3440 ^ v3418)
   t35 = (v3447 * v3409)
   t36 = (v3454 ^ v3113)
   t37 = concat(0x0, ((v3473 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3479)
   t39 = (v3498 * v3480)
   t40 = (v3500 + v2390)
   t41 = zext<?>(v3629)
   t42 = zext<?>(v3779)
   t43 = zext<?>(v3792)
   t44 = (v3966 - v3645)
   t45 = (v4367 ^ v4363)
   t46 = (v4369 * v4363)
   t47 = (v4380 >> 0x3c)
   t48 = (v4389 >> 0x20)
   t49 = (v4391 >> (zext<64>(extract<7:0>(v4382)) & 0x3f))
   t50 = (v4398 ^ v4376)
   t51 = (v4405 * v4363)
   t52 = (v4412 ^ v3113)
   t53 = (v4425 ^ v4423)
   t54 = (v4429 * v4423)
   t55 = (v4440 >> 0x3c)
   t56 = (v4449 >> 0x20)
   t57 = (v4451 >> (zext<64>(extract<7:0>(v4442)) & 0x3f))
   t58 = (v4465 + v4416)
   t59 = (v4458 ^ v4436)
   t60 = (v4475 * v4423)
   t61 = (v4488 ^ v4486)
   t62 = (v4490 * v4486)
   t63 = (v4501 >> 0x3c)
   t64 = (v4510 >> 0x20)
   t65 = (v4512 >> (zext<64>(extract<7:0>(v4503)) & 0x3f))
   t66 = (v4519 ^ v4497)
   t67 = (v4526 * v4486)
   t68 = (v4482 ^ v4533)
   t69 = (v4544 ^ v4537)
   t70 = (v4555 ^ v4553)
   t71 = (v4557 * v4553)
   t72 = (v4568 >> 0x3c)
   t73 = (v4577 >> 0x20)
   t74 = (v4579 >> (zext<64>(extract<7:0>(v4570)) & 0x3f))
   t75 = (v4586 ^ v4564)
   t76 = (v4593 * v4553)
   t77 = (v4600 ^ v4533)
   t78 = (v4613 ^ v4611)
   t79 = (v4615 * v4611)
   t80 = (v4626 >> 0x3c)
   t81 = (v4635 >> 0x20)
   t82 = (v4637 >> (zext<64>(extract<7:0>(v4628)) & 0x3f))
   t83 = (v4651 ^ v4604)
   t84 = (v4653 | v4546)
   t85 = (v4644 ^ v4622)
   t86 = (v4667 * v4611)
   t87 = (v4674 ^ v4533)
   t88 = (v4685 ^ v4678)
   t89 = (v4467 * v3480)
   t90 = (v4718 - v4694)
   t91 = (v4687 | v4660)
   t92 = concat(0x0, ((v4737 == 1) ? 0x1 : 0x0))
   t93 = (v4765 ^ v4763)
   t94 = (v4767 * v4763)
   t95 = (v4778 >> 0x3c)
   t96 = (v4787 >> 0x20)
   t97 = (v4789 >> (zext<64>(extract<7:0>(v4780)) & 0x3f))
   t98 = (v4796 ^ v4774)
   t99 = (v4803 * v4763)
  t100 = (v4810 ^ v4533)
  t101 = (v4840 - v4832)
  t102 = (v4850 + v4842)
  t103 = (v5074 - v4914)
  t104 = (v5284 - v5084)
  t105 = (v5324 + v5305)
  t106 = (v5546 - v5538)
  t107 = (v5756 - v5084)
  t108 = (v5790 + v5782)
  t109 = (v5538 + v3536)
  t110 = (v5816 + v5808)
  t111 = (v5849 * v5851)
  t112 = (v5851 - v5857)
  t113 = (v5869 * v5859)
  t114 = (v5857 + v5871)
  t115 = -(v5875)
  t116 = (v5859 - v5895)
  t117 = (v5913 - v5911)
  t118 = (v5923 + v5915)
  t119 = (v5947 - v5939)
  t120 = (v5749 - v5939)
  t121 = (v5990 + v5982)
  t122 = (v6030 - v5875)
  t123 = (v5853 - v5875)
  t124 = (v6174 - v6167)
  t125 = (v6176 + v6184)
  t126 = (v6194 * v5867)
  t127 = (v6209 - v6196)
  t128 = (v6225 + v6217)
  t129 = (v6268 - v6196)
  t130 = (v6186 - v6278)
  t131 = (v6419 - v6421)
  t132 = (v6456 - v6167)
  t133 = (v6466 - v6167)
  t134 = (v6458 + v6476)
  t135 = (v6486 * v5867)
  t136 = (v6468 - v6488)
  t137 = (v6492 + v6476)
  t138 = (v6254 - v6488)
  t139 = (v6478 - v6520)
  t140 = zext<?>(v6685)
  t141 = (v6693 * v6695)
  t142 = (v6695 - v6681)
  t143 = (v6709 * v6701)
  t144 = (v6716 + v6681)
  t145 = (v6665 - v6720)
  t146 = (v6736 + v6728)
  t147 = (v6746 * v5867)
  t148 = (v6752 * v6653)
  t149 = (v6758 - v6754)
  t150 = (v6653 - v6754)
  t151 = (v6807 - v6754)
  t152 = (v6817 - v3006)
  t153 = (v6841 + v6849)
  t154 = (v6754 + v3312)
  t155 = (v6411 - v6908)
  t156 = (v6697 - v6720)
  t157 = (v5939 + v3536)
  t158 = (v7004 + v6996)
  t159 = (v7035 + v6748)
  t160 = (v7057 + v7049)
  t161 = (v7079 + v7071)
  t162 = (v7108 + v7100)
  t163 = (v7154 + v7146)
  t164 = (v7156 + v5830)
  t165 = extract<63:56>(v2048)
  t166 = extract<55:48>(v2048)
  t167 = extract<47:40>(v2048)
  t168 = extract<39:32>(v2048)
  t169 = extract<31:24>(v2048)
  t170 = extract<23:16>(v2048)
  t171 = extract<15:8>(v2048)
  t172 = extract<63:56>(v2050)
  t173 = extract<55:48>(v2050)
  t174 = extract<47:40>(v2050)
  t175 = extract<39:32>(v2050)
  t176 = extract<31:24>(v2050)
  t177 = extract<23:16>(v2050)
  t178 = extract<15:8>(v2050)
  t179 = extract<63:56>(v2054)
  t180 = extract<55:48>(v2054)
  t181 = extract<47:40>(v2054)
  t182 = extract<39:32>(v2054)
  t183 = extract<31:24>(v2054)
  t184 = extract<23:16>(v2054)
  t185 = extract<15:8>(v2054)
  t186 = extract<63:56>(v2058)
  t187 = extract<55:48>(v2058)
  t188 = extract<47:40>(v2058)
  t189 = extract<39:32>(v2058)
  t190 = extract<31:24>(v2058)
  t191 = extract<23:16>(v2058)
  t192 = extract<15:8>(v2058)
  t193 = extract<63:56>(v2056)
  t194 = extract<55:48>(v2056)
  t195 = extract<47:40>(v2056)
  t196 = extract<39:32>(v2056)
  t197 = extract<31:24>(v2056)
  t198 = extract<23:16>(v2056)
  t199 = extract<15:8>(v2056)
  t200 = extract<63:56>(v2051)
  t201 = extract<55:48>(v2051)
  t202 = extract<47:40>(v2051)
  t203 = extract<39:32>(v2051)
  t204 = extract<31:24>(v2051)
  t205 = extract<23:16>(v2051)
  t206 = extract<15:8>(v2051)
  t207 = extract<63:56>(v2053)
  t208 = extract<55:48>(v2053)
  t209 = extract<47:40>(v2053)
  t210 = extract<39:32>(v2053)
  t211 = extract<31:24>(v2053)
  t212 = extract<23:16>(v2053)
  t213 = extract<15:8>(v2053)
  t214 = extract<63:56>(v2055)
  t215 = extract<55:48>(v2055)
  t216 = extract<47:40>(v2055)
  t217 = extract<39:32>(v2055)
  t218 = extract<31:24>(v2055)
  t219 = extract<23:16>(v2055)
  t220 = extract<15:8>(v2055)
  t221 = extract<63:56>(v2057)
  t222 = extract<55:48>(v2057)
  t223 = extract<47:40>(v2057)
  t224 = extract<39:32>(v2057)
  t225 = extract<31:24>(v2057)
  t226 = extract<23:16>(v2057)
  t227 = extract<15:8>(v2057)
  t228 = extract<63:56>(v2403)
  t229 = extract<55:48>(v2403)
  t230 = extract<47:40>(v2403)
  t231 = extract<39:32>(v2403)
  t232 = extract<31:24>(v2403)
  t233 = extract<23:16>(v2403)
  t234 = extract<15:8>(v2403)
  t235 = extract<63:56>(v2059)
  t236 = extract<55:48>(v2059)
  t237 = extract<47:40>(v2059)
  t238 = extract<39:32>(v2059)
  t239 = extract<31:24>(v2059)
  t240 = extract<23:16>(v2059)
  t241 = extract<15:8>(v2059)
  t242 = extract<63:56>(v2049)
  t243 = extract<55:48>(v2049)
  t244 = extract<47:40>(v2049)
  t245 = extract<39:32>(v2049)
  t246 = extract<31:24>(v2049)
  t247 = extract<23:16>(v2049)
  t248 = extract<15:8>(v2049)
  t249 = extract<63:56>(v2794)
  t250 = extract<55:48>(v2794)
  t251 = extract<47:40>(v2794)
  t252 = extract<39:32>(v2794)
  t253 = extract<31:24>(v2794)
  t254 = extract<23:16>(v2794)
  t255 = extract<15:8>(v2794)
  t256 = extract<63:56>(v3113)
  t257 = extract<55:48>(v3113)
  t258 = extract<47:40>(v3113)
  t259 = extract<39:32>(v3113)
  t260 = extract<31:24>(v3113)
  t261 = extract<23:16>(v3113)
  t262 = extract<15:8>(v3113)
  t263 = (v3458 - v3465)
  t264 = (extract<31:0>(v3477) & extract<31:0>(v3407))
  t265 = extract<63:56>(v3480)
  t266 = extract<55:48>(v3480)
  t267 = extract<47:40>(v3480)
  t268 = extract<39:32>(v3480)
  t269 = extract<31:24>(v3479)
  t270 = extract<23:16>(v3479)
  t271 = extract<15:8>(v3479)
  t272 = extract<63:56>(v3517)
  t273 = extract<55:48>(v3517)
  t274 = extract<47:40>(v3517)
  t275 = extract<39:32>(v3517)
  t276 = extract<31:24>(v3517)
  t277 = extract<23:16>(v3517)
  t278 = extract<15:8>(v3517)
  t279 = extract<63:56>(v3549)
  t280 = extract<55:48>(v3549)
  t281 = extract<47:40>(v3549)
  t282 = extract<39:32>(v3549)
  t283 = extract<31:24>(v3549)
  t284 = extract<23:16>(v3549)
  t285 = extract<15:8>(v3549)
  t286 = extract<63:56>(v3562)
  t287 = extract<55:48>(v3562)
  t288 = extract<47:40>(v3562)
  t289 = extract<39:32>(v3562)
  t290 = extract<31:24>(v3562)
  t291 = extract<23:16>(v3562)
  t292 = extract<15:8>(v3562)
  t293 = extract<63:56>(v3588)
  t294 = extract<55:48>(v3588)
  t295 = extract<47:40>(v3588)
  t296 = extract<39:32>(v3588)
  t297 = extract<31:24>(v3588)
  t298 = extract<23:16>(v3588)
  t299 = extract<15:8>(v3588)
  t300 = extract<63:56>(v3601)
  t301 = extract<55:48>(v3601)
  t302 = extract<47:40>(v3601)
  t303 = extract<39:32>(v3601)
  t304 = extract<31:24>(v3601)
  t305 = extract<23:16>(v3601)
  t306 = extract<15:8>(v3601)
  t307 = extract<31:0>(v2057)
  t308 = extract<63:56>(v3632)
  t309 = extract<55:48>(v3632)
  t310 = extract<47:40>(v3632)
  t311 = extract<39:32>(v3632)
  t312 = extract<31:24>(v3632)
  t313 = extract<23:16>(v3632)
  t314 = extract<15:8>(v3632)
  t315 = extract<63:56>(v3647)
  t316 = extract<55:48>(v3647)
  t317 = extract<47:40>(v3647)
  t318 = extract<39:32>(v3647)
  t319 = extract<31:24>(v3647)
  t320 = extract<23:16>(v3647)
  t321 = extract<15:8>(v3647)
  t322 = (v3629 - extract<31:0>(v3627))
  t323 = extract<31:0>(v3627)
  t324 = extract<63:56>(v3627)
  t325 = extract<55:48>(v3627)
  t326 = extract<47:40>(v3627)
  t327 = extract<39:32>(v3627)
  t328 = extract<31:24>(v3627)
  t329 = extract<23:16>(v3627)
  t330 = extract<15:8>(v3627)
  t331 = extract<7:0>(v3627)
  t332 = extract<63:56>(v3645)
  t333 = extract<55:48>(v3645)
  t334 = extract<47:40>(v3645)
  t335 = extract<39:32>(v3645)
  t336 = extract<31:24>(v3645)
  t337 = extract<23:16>(v3645)
  t338 = extract<15:8>(v3645)
  t339 = extract<63:56>(v3993)
  t340 = extract<55:48>(v3993)
  t341 = extract<47:40>(v3993)
  t342 = extract<39:32>(v3993)
  t343 = extract<31:24>(v3993)
  t344 = extract<23:16>(v3993)
  t345 = extract<15:8>(v3993)
  t346 = extract<63:56>(v4814)
  t347 = extract<55:48>(v4814)
  t348 = extract<47:40>(v4814)
  t349 = extract<39:32>(v4814)
  t350 = extract<31:24>(v4814)
  t351 = extract<23:16>(v4814)
  t352 = extract<15:8>(v4814)
  t353 = extract<63:56>(v5084)
  t354 = extract<55:48>(v5084)
  t355 = extract<47:40>(v5084)
  t356 = extract<39:32>(v5084)
  t357 = extract<31:24>(v5084)
  t358 = extract<23:16>(v5084)
  t359 = extract<15:8>(v5084)
  t360 = extract<63:56>(v5830)
  t361 = extract<55:48>(v5830)
  t362 = extract<47:40>(v5830)
  t363 = extract<39:32>(v5830)
  t364 = extract<31:24>(v5830)
  t365 = extract<23:16>(v5830)
  t366 = extract<15:8>(v5830)
  t367 = extract<63:56>(v6139)
  t368 = extract<55:48>(v6139)
  t369 = extract<47:40>(v6139)
  t370 = extract<39:32>(v6139)
  t371 = extract<31:24>(v6139)
  t372 = extract<23:16>(v6139)
  t373 = extract<15:8>(v6139)
  t374 = extract<63:56>(v6129)
  t375 = extract<55:48>(v6129)
  t376 = extract<47:40>(v6129)
  t377 = extract<39:32>(v6129)
  t378 = extract<31:24>(v6129)
  t379 = extract<23:16>(v6129)
  t380 = extract<15:8>(v6129)
  t381 = extract<63:56>(v6379)
  t382 = extract<55:48>(v6379)
  t383 = extract<47:40>(v6379)
  t384 = extract<39:32>(v6379)
  t385 = extract<31:24>(v6379)
  t386 = extract<23:16>(v6379)
  t387 = extract<15:8>(v6379)
  t388 = extract<63:56>(v6435)
  t389 = extract<55:48>(v6435)
  t390 = extract<47:40>(v6435)
  t391 = extract<39:32>(v6435)
  t392 = extract<31:24>(v6435)
  t393 = extract<23:16>(v6435)
  t394 = extract<15:8>(v6435)
  t395 = extract<63:56>(v6606)
  t396 = extract<55:48>(v6606)
  t397 = extract<47:40>(v6606)
  t398 = extract<39:32>(v6606)
  t399 = extract<31:24>(v6606)
  t400 = extract<23:16>(v6606)
  t401 = extract<15:8>(v6606)
  t402 = (0x9d & v3479)
  t403 = extract<63:56>(v6887)
  t404 = extract<55:48>(v6887)
  t405 = extract<47:40>(v6887)
  t406 = extract<39:32>(v6887)
  t407 = extract<31:24>(v6887)
  t408 = extract<23:16>(v6887)
  t409 = extract<15:8>(v6887)
  t410 = extract<63:56>(v6922)
  t411 = extract<55:48>(v6922)
  t412 = extract<47:40>(v6922)
  t413 = extract<39:32>(v6922)
  t414 = extract<31:24>(v6922)
  t415 = extract<23:16>(v6922)
  t416 = extract<15:8>(v6922)
  t417 = extract<63:56>(v6969)
  t418 = extract<55:48>(v6969)
  t419 = extract<47:40>(v6969)
  t420 = extract<39:32>(v6969)
  t421 = extract<31:24>(v6969)
  t422 = extract<23:16>(v6969)
  t423 = extract<15:8>(v6969)
  t424 = extract<63:56>(v7014)
  t425 = extract<55:48>(v7014)
  t426 = extract<47:40>(v7014)
  t427 = extract<39:32>(v7014)
  t428 = extract<31:24>(v7014)
  t429 = extract<23:16>(v7014)
  t430 = extract<15:8>(v7014)
  t431 = extract<7:0>(v7232)
  t432 = (0x2 * extract<7:0>(v7232))
  t433 = (0x3 * extract<7:0>(v7232))
  t434 = (0x4 * extract<7:0>(v7232))
  t435 = (0x5 * extract<7:0>(v7232))
  t436 = (0x6 * extract<7:0>(v7232))
  t437 = (0x7 * extract<7:0>(v7232))
  t438 = (0x8 * extract<7:0>(v7232))
  t439 = (0x9 * extract<7:0>(v7232))
  t440 = (0xa * extract<7:0>(v7232))
  t441 = (0xb * extract<7:0>(v7232))
  t442 = (0xc * extract<7:0>(v7232))
  t443 = (0xd * extract<7:0>(v7232))
  t444 = (0xe * extract<7:0>(v7232))
  t445 = (0xf * extract<7:0>(v7232))
  t446 = (0x10 * extract<7:0>(v7232))
  t447 = (0x11 * extract<7:0>(v7232))
  t448 = (0x12 * extract<7:0>(v7232))
  t449 = (0x13 * extract<7:0>(v7232))
  t450 = (0x14 * extract<7:0>(v7232))
  t451 = (0x15 * extract<7:0>(v7232))
  t452 = (0x16 * extract<7:0>(v7232))
  t453 = (0x17 * extract<7:0>(v7232))
  t454 = (0x18 * extract<7:0>(v7232))
  t455 = (0x19 * extract<7:0>(v7232))
  t456 = (0x1a * extract<7:0>(v7232))
  t457 = (0x1b * extract<7:0>(v7232))
  t458 = (0x1c * extract<7:0>(v7232))
  t459 = (0x1d * extract<7:0>(v7232))
  t460 = (0x1e * extract<7:0>(v7232))
  t461 = (0x1f * extract<7:0>(v7232))
  t462 = (0x20 * extract<7:0>(v7232))
  t463 = (0x21 * extract<7:0>(v7232))
  t464 = (0x22 * extract<7:0>(v7232))
  t465 = (0x23 * extract<7:0>(v7232))
  t466 = (0x24 * extract<7:0>(v7232))
  t467 = (0x25 * extract<7:0>(v7232))
  t468 = (0x26 * extract<7:0>(v7232))
  t469 = (0x27 * extract<7:0>(v7232))
  t470 = (0x28 * extract<7:0>(v7232))
  t471 = (0x29 * extract<7:0>(v7232))
  t472 = (0x2a * extract<7:0>(v7232))
  t473 = (0x2b * extract<7:0>(v7232))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141799f37: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142598333: mov rbp, rsp
    rbp = v2770;

    // 0x14259833d: mov r13, r12
    r13 = v2673;

    // 0x142598340: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x142598348: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x142598350: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x142598388: mov rdi, rcx
    rdi = v2840;

    // 0x1425983c2: mov rdi, rdx
    rdi = v2903;

    // 0x1425983da: sub rcx, rax
    rcx = v2939;

    // 0x1425983f1: add rsi, rax
    rsi = v2969;

    // 0x1425983f4: add rsi, rdx
    rsi = v2977;

    // 0x142598418: mov r8, rcx
    r8 = v3006;

    // 0x14259842c: mov r11, r10
    r11 = v2794;

    // 0x14259842f: xor r11, r9
    r11 = t1;

    // 0x142598432: imul r11, r9
    r11 = t2;

    // 0x142598436: mov rcx, r11
    rcx = v3054;

    // 0x142598439: shr rcx, 0x3c
    rcx = t3;

    // 0x14259843d: mov r14, r11
    r14 = v3054;

    // 0x142598440: shr r14, 0x20
    r14 = t4;

    // 0x142598444: shr r14, cl
    r14 = t5;

    // 0x142598454: mov rbx, rcx
    rbx = v3085;

    // 0x14259845e: xor r14, r11
    r14 = t6;

    // 0x142598461: imul r14, r9
    r14 = t7;

    // 0x14259846f: mov r9, r10
    r9 = v2794;

    // 0x142598472: xor r9, rax
    r9 = t8;

    // 0x142598475: imul r9, rax
    r9 = t9;

    // 0x142598479: mov rcx, r9
    rcx = v3128;

    // 0x14259847c: shr rcx, 0x3c
    rcx = t10;

    // 0x142598480: mov r11, r9
    r11 = v3128;

    // 0x142598483: shr r11, 0x20
    r11 = t11;

    // 0x142598487: shr r11, cl
    r11 = t12;

    // 0x14259848a: xor r11, r9
    r11 = t13;

    // 0x14259848d: imul r11, rax
    r11 = t14;

    // 0x142598491: xor r11, r14
    r11 = t15;

    // 0x14259849e: xor r12, r11
    r12 = t16;

    // 0x1425984ab: mov r9, r10
    r9 = v2794;

    // 0x1425984ae: mov rdi, r10
    rdi = v2794;

    // 0x1425984b5: xor r9, rax
    r9 = t17;

    // 0x1425984b8: imul r9, rax
    r9 = t18;

    // 0x1425984bc: mov rcx, r9
    rcx = v3208;

    // 0x1425984bf: shr rcx, 0x3c
    rcx = t19;

    // 0x1425984c3: mov r11, r9
    r11 = v3208;

    // 0x1425984c6: shr r11, 0x20
    r11 = t20;

    // 0x1425984ca: shr r11, cl
    r11 = t21;

    // 0x1425984cd: xor r11, r9
    r11 = t22;

    // 0x1425984d0: imul r11, rax
    r11 = t23;

    // 0x1425984d4: xor r11, r14
    r11 = t24;

    // 0x1425984e5: xor rcx, r11
    rcx = t25;

    // 0x1425984e8: mov rax, r15
    rax = v2796;

    // 0x142598504: mov rdx, r15
    rdx = v2796;

    // 0x14259850a: mov r8, rax
    r8 = v3312;

    // 0x14259851e: mov r11, qword ptr [rbp - 0x58]
    r11 = v2798;

    // 0x142598536: mov r15, r9
    r15 = v3357;

    // 0x14259853c: mov rax, r13
    rax = v2792;

    // 0x14259853f: add r15, qword ptr [r13 + 0x100]
    r15 = t26;

    // 0x142598546: add rbx, r8
    rbx = v3320;

    // 0x14259854c: or rcx, r12
    rcx = t27;

    // 0x14259854f: sete r13b
    r13 = t28;

    // 0x14259855d: xor rdi, r12
    rdi = t29;

    // 0x142598560: imul rdi, r12
    rdi = t30;

    // 0x142598564: mov rcx, rdi
    rcx = v3418;

    // 0x142598567: shr rcx, 0x3c
    rcx = t31;

    // 0x14259856b: mov r8, rdi
    r8 = v3418;

    // 0x14259856e: shr r8, 0x20
    r8 = t32;

    // 0x142598572: shr r8, cl
    r8 = t33;

    // 0x142598575: xor r8, rdi
    r8 = t34;

    // 0x142598578: imul r8, r12
    r8 = t35;

    // 0x14259857c: xor r8, r14
    r8 = t36;

    // 0x142598592: sete r8b
    r8 = t37;

    // 0x142598596: and r8d, r13d
    r8 = t38;

    // 0x1425985a7: imul rcx, r8
    rcx = t39;

    // 0x1425985ab: mov r14, rax
    r14 = v3375;

    // 0x1425985b2: add rcx, qword ptr [rax + 0xc0]
    rcx = t40;

    // 0x1425985c0: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1425985ca: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x1425985d2: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x1425985e5: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x1425985f0: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1425985fe: mov rax, qword ptr [rax + 0xf0]
    rax = v2406;

    // 0x142598609: mov r12, qword ptr [r14 + 0xf8]
    r12 = v2053;

    // 0x142598610: mov ecx, dword ptr [r14 + 0x120]
    rcx = t41;

    // 0x142598617: mov r8, qword ptr [r14 + 0x150]
    r8 = v2403;

    // 0x142598625: mov r13, qword ptr [r14 + 0x158]
    r13 = v2059;

    // 0x14259862c: mov r8, qword ptr [r14 + 0x170]
    r8 = v2049;

    // 0x142598662: mov r14, r11
    r14 = v3335;

    // 0x142598675: mov rax, qword ptr [rbp - 0x10]
    rax = v2840;

    // 0x14259867d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2920;

    // 0x142598681: mov r8, rdi
    r8 = v3717;

    // 0x142598687: sub r8, r10
    r8 = v3721;

    // 0x14259869a: mov r11, rdx
    r11 = v3310;

    // 0x14259869d: add rsi, r10
    rsi = v3747;

    // 0x1425986a0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2903;

    // 0x1425986a8: add rsi, rbx
    rsi = v3757;

    // 0x1425986ab: sub ecx, r12d
    rcx = t42;

    // 0x1425986b1: add ecx, r12d
    rcx = t43;

    // 0x1425986d6: mov r8, rdi
    r8 = v3717;

    // 0x1425986e9: mov rbx, rsi
    rbx = v3842;

    // 0x142598700: sub r8, rbx
    r8 = v3865;

    // 0x142598726: sub rsi, rbx
    rsi = v3842;

    // 0x14259872c: add rcx, rbx
    rcx = v3922;

    // 0x14259872f: sub rsi, r10
    rsi = v3914;

    // 0x142598732: add rcx, r10
    rcx = v3930;

    // 0x142598739: add rcx, rsi
    rcx = v3946;

    // 0x14259873c: mov rsi, r12
    rsi = v3627;

    // 0x142598743: sub rsi, r13
    rsi = t44;

    // 0x142598746: mov r10, rdx
    r10 = v3765;

    // 0x14259874d: add rsi, r13
    rsi = v3645;

    // 0x14259876b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2920;

    // 0x14259876f: mov rcx, rdi
    rcx = v4023;

    // 0x142598788: mov r13, rdx
    r13 = v3765;

    // 0x14259878e: imul rcx, rsi
    rcx = v4037;

    // 0x142598792: mov r10, r11
    r10 = v3755;

    // 0x1425987ac: mov r11, qword ptr [rbp - 0x40]
    r11 = v3337;

    // 0x1425987c0: mov r8, qword ptr [rbp - 0x10]
    r8 = v2840;

    // 0x1425987c8: sub r15, rsi
    r15 = v3377;

    // 0x1425987ce: sub r9, rsi
    r9 = v4134;

    // 0x1425987d4: add r11, rsi
    r11 = v4150;

    // 0x1425987db: sub r9, r15
    r9 = v4142;

    // 0x1425987de: add r11, r15
    r11 = v4158;

    // 0x1425987e1: mov rdx, rax
    rdx = v3912;

    // 0x1425987ef: add r11, r9
    r11 = v4178;

    // 0x1425987f2: mov r12, r11
    r12 = v4203;

    // 0x142598823: mov r11, r8
    r11 = v4120;

    // 0x142598826: add rsi, rax
    rsi = v4215;

    // 0x14259884a: mov rax, rdi
    rax = v4023;

    // 0x142598850: sub rax, rcx
    rax = v4296;

    // 0x142598853: mov rdi, rax
    rdi = v4304;

    // 0x142598866: add rsi, rcx
    rsi = v4324;

    // 0x14259886d: add rsi, rax
    rsi = v4332;

    // 0x142598881: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2794;

    // 0x142598885: mov r8, rsi
    r8 = v4365;

    // 0x142598888: xor r8, rax
    r8 = t45;

    // 0x14259888b: imul r8, rax
    r8 = t46;

    // 0x14259888f: mov rcx, r8
    rcx = v4376;

    // 0x142598892: shr rcx, 0x3c
    rcx = t47;

    // 0x142598896: mov rdi, r8
    rdi = v4376;

    // 0x142598899: shr rdi, 0x20
    rdi = t48;

    // 0x14259889d: shr rdi, cl
    rdi = t49;

    // 0x1425988a0: xor rdi, r8
    rdi = t50;

    // 0x1425988a3: imul rdi, rax
    rdi = t51;

    // 0x1425988a7: xor rdi, qword ptr [rbp - 0x28]
    rdi = t52;

    // 0x1425988b5: mov r8, rsi
    r8 = v4365;

    // 0x1425988b8: mov r15, rsi
    r15 = v4365;

    // 0x1425988bb: xor r8, rdx
    r8 = t53;

    // 0x1425988be: imul r8, rdx
    r8 = t54;

    // 0x1425988c2: mov rcx, r8
    rcx = v4436;

    // 0x1425988c5: shr rcx, 0x3c
    rcx = t55;

    // 0x1425988c9: mov r9, r8
    r9 = v4436;

    // 0x1425988cc: shr r9, 0x20
    r9 = t56;

    // 0x1425988d0: shr r9, cl
    r9 = t57;

    // 0x1425988dd: add rax, rdi
    rax = t58;

    // 0x1425988e0: xor r9, r8
    r9 = t59;

    // 0x1425988e3: imul r9, rdx
    r9 = t60;

    // 0x1425988f1: mov r8, rsi
    r8 = v4365;

    // 0x1425988f4: xor r8, rdi
    r8 = t61;

    // 0x1425988f7: imul r8, rdi
    r8 = t62;

    // 0x1425988fb: mov rcx, r8
    rcx = v4497;

    // 0x1425988fe: shr rcx, 0x3c
    rcx = t63;

    // 0x142598902: mov rdx, r8
    rdx = v4497;

    // 0x142598905: shr rdx, 0x20
    rdx = t64;

    // 0x142598909: shr rdx, cl
    rdx = t65;

    // 0x14259890c: xor rdx, r8
    rdx = t66;

    // 0x14259890f: imul rdx, rdi
    rdx = t67;

    // 0x142598913: xor r9, rdx
    r9 = t68;

    // 0x142598920: xor rdi, r9
    rdi = t69;

    // 0x14259892d: mov r10, rsi
    r10 = v4365;

    // 0x142598930: xor r10, r8
    r10 = t70;

    // 0x142598933: imul r10, r8
    r10 = t71;

    // 0x142598937: mov rcx, r10
    rcx = v4564;

    // 0x14259893a: shr rcx, 0x3c
    rcx = t72;

    // 0x14259893e: mov r9, r10
    r9 = v4564;

    // 0x142598941: shr r9, 0x20
    r9 = t73;

    // 0x142598945: shr r9, cl
    r9 = t74;

    // 0x142598948: xor r9, r10
    r9 = t75;

    // 0x14259894b: imul r9, r8
    r9 = t76;

    // 0x14259894f: xor r9, rdx
    r9 = t77;

    // 0x14259895c: mov r10, rsi
    r10 = v4365;

    // 0x14259895f: xor r10, r8
    r10 = t78;

    // 0x142598962: imul r10, r8
    r10 = t79;

    // 0x142598966: mov rcx, r10
    rcx = v4622;

    // 0x142598969: shr rcx, 0x3c
    rcx = t80;

    // 0x14259896d: mov rbx, r10
    rbx = v4622;

    // 0x142598970: shr rbx, 0x20
    rbx = t81;

    // 0x142598974: shr rbx, cl
    rbx = t82;

    // 0x142598981: xor rcx, r9
    rcx = t83;

    // 0x142598984: or rcx, rdi
    rcx = t84;

    // 0x142598987: xor rbx, r10
    rbx = t85;

    // 0x14259898a: imul rbx, r8
    rbx = t86;

    // 0x14259898e: xor rbx, rdx
    rbx = t87;

    // 0x14259899b: xor rdi, rbx
    rdi = t88;

    // 0x14259899e: imul rax, qword ptr [rbp - 0x70]
    rax = t89;

    // 0x1425989b7: sub r9, rax
    r9 = t90;

    // 0x1425989be: or rdi, rcx
    rdi = t91;

    // 0x1425989c6: sete cl
    rcx = t92;

    // 0x1425989cc: mov r10, rcx
    r10 = v4743;

    // 0x1425989dd: mov r8, r15
    r8 = v4427;

    // 0x1425989e0: xor r8, rdi
    r8 = t93;

    // 0x1425989e3: imul r8, rdi
    r8 = t94;

    // 0x1425989e7: mov rcx, r8
    rcx = v4774;

    // 0x1425989ea: shr rcx, 0x3c
    rcx = t95;

    // 0x1425989ee: mov rsi, r8
    rsi = v4774;

    // 0x1425989f1: shr rsi, 0x20
    rsi = t96;

    // 0x1425989f5: shr rsi, cl
    rsi = t97;

    // 0x1425989f8: xor rsi, r8
    rsi = t98;

    // 0x1425989fb: imul rsi, rdi
    rsi = t99;

    // 0x1425989ff: xor rsi, rdx
    rsi = t100;

    // 0x142598a06: add r9, rax
    r9 = v4694;

    // 0x142598a09: mov rax, rsi
    rax = v4814;

    // 0x142598a0c: sub rax, r9
    rax = t101;

    // 0x142598a19: add rdi, rax
    rdi = t102;

    // 0x142598a26: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3614;

    // 0x142598a2a: mov r8, rsi
    r8 = v4862;

    // 0x142598a2d: xor r8, rdx
    r8 = v4860;

    // 0x142598a34: mov rcx, r8
    rcx = v4873;

    // 0x142598a3b: mov rax, r8
    rax = v4873;

    // 0x142598a49: add rdi, r9
    rdi = v4832;

    // 0x142598a4c: mov r11, rdi
    r11 = v4906;

    // 0x142598a60: mov r9, rsi
    r9 = v4862;

    // 0x142598a63: xor r9, r8
    r9 = v4927;

    // 0x142598a6a: mov rcx, r9
    rcx = v4938;

    // 0x142598a71: mov rdx, r9
    rdx = v4938;

    // 0x142598a8f: mov r9, rsi
    r9 = v4862;

    // 0x142598a92: mov rdi, rsi
    rdi = v4862;

    // 0x142598a95: xor r9, r8
    r9 = v4985;

    // 0x142598a9c: mov rcx, r9
    rcx = v4998;

    // 0x142598aa3: mov r10, r9
    r10 = v4998;

    // 0x142598ad4: mov r9, r14
    r9 = v3691;

    // 0x142598ae4: sub r8, r11
    r8 = t103;

    // 0x142598ae7: mov r14, r11
    r14 = v4914;

    // 0x142598af5: mov r11, r8
    r11 = v5099;

    // 0x142598b0b: mov r10, rdi
    r10 = v4989;

    // 0x142598b0e: xor r10, r8
    r10 = v5121;

    // 0x142598b15: mov rcx, r10
    rcx = v5132;

    // 0x142598b1c: mov rbx, r10
    rbx = v5132;

    // 0x142598b4b: mov r10, rsi
    r10 = v5195;

    // 0x142598b5c: mov r8, rdi
    r8 = v4989;

    // 0x142598b5f: xor r8, rdx
    r8 = v5215;

    // 0x142598b66: mov rcx, r8
    rcx = v5226;

    // 0x142598b6d: mov rsi, r8
    rsi = v5226;

    // 0x142598b85: mov rax, rsi
    rax = v5266;

    // 0x142598b88: sub rax, r14
    rax = t104;

    // 0x142598b92: sub rax, r11
    rax = v5286;

    // 0x142598ba6: add r15, rax
    r15 = t105;

    // 0x142598bb3: mov r8, rdi
    r8 = v4989;

    // 0x142598bb6: mov rdx, rdi
    rdx = v4989;

    // 0x142598bb9: xor r8, rsi
    r8 = v5334;

    // 0x142598bc0: mov rcx, r8
    rcx = v5347;

    // 0x142598bc7: mov rdi, r8
    rdi = v5347;

    // 0x142598bdb: mov rax, rdx
    rax = v5338;

    // 0x142598bde: xor rax, rbx
    rax = v5376;

    // 0x142598be5: mov rcx, rax
    rcx = v5387;

    // 0x142598bec: mov r13, rax
    r13 = v5387;

    // 0x142598c1e: mov rsi, rdx
    rsi = v5338;

    // 0x142598c21: xor rsi, rax
    rsi = v5454;

    // 0x142598c28: mov rcx, rsi
    rcx = v5465;

    // 0x142598c2f: mov rbx, rsi
    rbx = v5465;

    // 0x142598c57: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3912;

    // 0x142598c65: add r13, r14
    r13 = v5084;

    // 0x142598c72: sub r9, r13
    r9 = t106;

    // 0x142598c90: mov rax, qword ptr [rbp - 0x30]
    rax = v4072;

    // 0x142598cb4: mov rsi, rdx
    rsi = v5338;

    // 0x142598cb7: xor rdx, rbx
    rdx = v5592;

    // 0x142598cbe: mov rcx, rdx
    rcx = v5603;

    // 0x142598cc5: mov rax, rdx
    rax = v5603;

    // 0x142598cd9: mov r12, qword ptr [rbp - 0xb8]
    r12 = v4344;

    // 0x142598d13: xor rsi, rdx
    rsi = v5700;

    // 0x142598d1a: mov rcx, rsi
    rcx = v5709;

    // 0x142598d21: mov rax, rsi
    rax = v5709;

    // 0x142598d35: mov rcx, rax
    rcx = v5749;

    // 0x142598d38: sub rcx, qword ptr [rbp - 0x98]
    rcx = t107;

    // 0x142598d3f: sub rcx, qword ptr [rbp - 0xa0]
    rcx = v5758;

    // 0x142598d46: sub rcx, r15
    rcx = v5766;

    // 0x142598d49: sub rcx, r9
    rcx = v5774;

    // 0x142598d56: add rdx, rcx
    rdx = t108;

    // 0x142598d59: add r13, qword ptr [rbp - 0x88]
    r13 = t109;

    // 0x142598d60: add r13, r9
    r13 = v5800;

    // 0x142598d6d: add rcx, r13
    rcx = t110;

    // 0x142598d74: add rcx, rdx
    rcx = v5818;

    // 0x142598d85: mov r11, qword ptr [rbp - 0x50]
    r11 = v3549;

    // 0x142598d89: imul rdx, r11
    rdx = t111;

    // 0x142598d8d: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3645;

    // 0x142598d91: sub r11, rsi
    r11 = t112;

    // 0x142598d94: mov r12, qword ptr [rbp - 0x70]
    r12 = v3480;

    // 0x142598d98: mov rcx, r12
    rcx = v5867;

    // 0x142598d9b: imul rcx, r11
    rcx = t113;

    // 0x142598d9f: add rsi, rcx
    rsi = t114;

    // 0x142598da2: sub r14, rsi
    r14 = t115;

    // 0x142598daa: add rcx, r14
    rcx = v5871;

    // 0x142598dad: sub r11, rcx
    r11 = t116;

    // 0x142598db0: mov r15, qword ptr [rbp - 0x20]
    r15 = v4814;

    // 0x142598db4: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5266;

    // 0x142598db8: sub rcx, r15
    rcx = t117;

    // 0x142598dc5: add rdi, rcx
    rdi = t118;

    // 0x142598dc8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5195;

    // 0x142598dd0: add rdi, r15
    rdi = v5911;

    // 0x142598ddd: sub r10, rdi
    r10 = t119;

    // 0x142598de0: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5556;

    // 0x142598def: sub rax, rdi
    rax = t120;

    // 0x142598df2: sub rax, r10
    rax = v5974;

    // 0x142598dff: add r10, rax
    r10 = t121;

    // 0x142598e0a: mov r13, rbx
    r13 = v5693;

    // 0x142598e0d: or r13, r9
    r13 = v5957;

    // 0x142598e10: mov r10, qword ptr [rbp - 0x40]
    r10 = v4743;

    // 0x142598e18: mov rax, qword ptr [rbp - 0x78]
    rax = v3575;

    // 0x142598e1c: sub rax, rsi
    rax = t122;

    // 0x142598e1f: sub rax, r11
    rax = v6032;

    // 0x142598e22: sub rax, r14
    rax = v6040;

    // 0x142598e25: sub rdx, rsi
    rdx = t123;

    // 0x142598e28: sub rdx, r11
    rdx = v6056;

    // 0x142598e2b: sub rdx, r14
    rdx = v6064;

    // 0x142598e2e: add r14, rsi
    r14 = v5875;

    // 0x142598e31: add r14, r11
    r14 = v6080;

    // 0x142598e34: mov r11, rcx
    r11 = v5933;

    // 0x142598e37: or r11, qword ptr [rbp - 0x10]
    r11 = v5086;

    // 0x142598e3f: sub rdx, rax
    rdx = v6072;

    // 0x142598e42: add r14, rax
    r14 = v6088;

    // 0x142598e49: add r14, rdx
    r14 = v6117;

    // 0x142598e4c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3375;

    // 0x142598e50: mov rax, qword ptr [rbp - 0x30]
    rax = v5830;

    // 0x142598e65: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2798;

    // 0x142598e6c: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3562;

    // 0x142598e73: sub r15, rbx
    r15 = t124;

    // 0x142598e80: add r15, rax
    r15 = t125;

    // 0x142598e83: mov rax, r15
    rax = v6186;

    // 0x142598e86: imul rax, r12
    rax = t126;

    // 0x142598e9a: sub rdx, rax
    rdx = t127;

    // 0x142598ea7: add r9, rdx
    r9 = t128;

    // 0x142598ec7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4700;

    // 0x142598ecf: mov rdx, r8
    rdx = v6254;

    // 0x142598ed2: sub rdx, rax
    rdx = t129;

    // 0x142598ed5: lea r14, [rax + r9]
    r14 = v6196;

    // 0x142598ed9: sub rdx, r9
    rdx = v6270;

    // 0x142598edc: sub r15, r14
    r15 = t130;

    // 0x142598edf: mov r9, r15
    r9 = v6288;

    // 0x142598ee6: sub rdx, r9
    rdx = v6280;

    // 0x142598ee9: sub r15, r9
    r15 = v6288;

    // 0x142598ef9: add r14, rax
    r14 = v6278;

    // 0x142598efc: add r14, r9
    r14 = v6328;

    // 0x142598f07: sub r15, rdx
    r15 = v6310;

    // 0x142598f0a: add r14, rdx
    r14 = v6336;

    // 0x142598f11: add r14, r15
    r14 = v6367;

    // 0x142598f14: mov r15, qword ptr [rbp - 0x60]
    r15 = v3375;

    // 0x142598f36: mov r9, rdx
    r9 = v6411;

    // 0x142598f39: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3588;

    // 0x142598f40: sub r9, r14
    r9 = t131;

    // 0x142598f47: add r9, r14
    r9 = v6421;

    // 0x142598f4e: mov rsi, r15
    rsi = v6387;

    // 0x142598f51: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3601;

    // 0x142598f58: sub r14, rbx
    r14 = t132;

    // 0x142598f5b: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3632;

    // 0x142598f62: sub r15, rbx
    r15 = t133;

    // 0x142598f6f: add r14, rbx
    r14 = t134;

    // 0x142598f72: mov r9, r14
    r9 = v6478;

    // 0x142598f75: imul r9, r12
    r9 = t135;

    // 0x142598f79: sub r15, r9
    r15 = t136;

    // 0x142598f7c: add r15, rbx
    r15 = t137;

    // 0x142598f83: sub r8, r9
    r8 = t138;

    // 0x142598f86: add r9, r15
    r9 = v6488;

    // 0x142598f89: sub r8, r15
    r8 = v6512;

    // 0x142598f8c: sub r14, r9
    r14 = t139;

    // 0x142598f8f: add rax, r9
    rax = v6520;

    // 0x142598f92: mov r9, r14
    r9 = v6536;

    // 0x142598f99: sub r8, r9
    r8 = v6528;

    // 0x142598f9c: sub r14, r9
    r14 = v6536;

    // 0x142598f9f: add rax, r9
    rax = v6544;

    // 0x142598fa6: sub r14, r8
    r14 = v6566;

    // 0x142598fa9: add rax, r8
    rax = v6574;

    // 0x142598fb0: add rax, r14
    rax = v6594;

    // 0x142598fc4: mov rax, qword ptr [rbp - 0x68]
    rax = v3614;

    // 0x142598fd6: add rax, rsi
    rax = v6633;

    // 0x142598fd9: mov r14, qword ptr [rbp - 0x80]
    r14 = v3277;

    // 0x142598ff1: mov rax, qword ptr [rbp - 0x58]
    rax = v2798;

    // 0x142599005: and r11d, r12d
    r11 = t140;

    // 0x142599012: mov rax, qword ptr [rbp - 0xe8]
    rax = v3647;

    // 0x142599019: imul rbx, rax
    rbx = t141;

    // 0x14259901d: sub rax, r9
    rax = t142;

    // 0x142599020: or r11d, r10d
    r11 = t140;

    // 0x142599023: imul r11, rax
    r11 = t143;

    // 0x142599027: add r11, r9
    r11 = t144;

    // 0x14259902a: sub r8, r11
    r8 = t145;

    // 0x142599037: add rcx, r8
    rcx = t146;

    // 0x142599044: imul r8, r12
    r8 = t147;

    // 0x142599048: mov r9, r12
    r9 = v5867;

    // 0x14259904b: imul r9, r14
    r9 = t148;

    // 0x14259904f: mov rax, qword ptr [rbp - 0xf0]
    rax = v3085;

    // 0x142599056: sub rax, r9
    rax = t149;

    // 0x142599059: mov r12, qword ptr [rbp - 0x18]
    r12 = v4700;

    // 0x142599061: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6098;

    // 0x142599069: or rsi, r10
    rsi = v6024;

    // 0x14259906c: sub r14, r9
    r14 = t150;

    // 0x14259906f: sub r14, rax
    r14 = v6787;

    // 0x142599076: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3277;

    // 0x14259907a: sub rsi, r9
    rsi = t151;

    // 0x14259907d: add rsi, r15
    rsi = v6809;

    // 0x142599080: sub rsi, qword ptr [rbp - 0x90]
    rsi = t152;

    // 0x142599087: sub rsi, rax
    rsi = v6825;

    // 0x14259908a: sub rsi, r14
    rsi = v6833;

    // 0x142599097: add rsi, r15
    rsi = t153;

    // 0x14259909a: add r9, qword ptr [rbp - 0xf8]
    r9 = t154;

    // 0x1425990a1: add r9, rax
    r9 = v6859;

    // 0x1425990a4: add r9, r14
    r9 = v6867;

    // 0x1425990ab: add r9, rsi
    r9 = v6875;

    // 0x1425990ae: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3375;

    // 0x1425990b9: mov rax, qword ptr [rbp - 0xc8]
    rax = v3627;

    // 0x1425990c0: sub rdx, rax
    rdx = t155;

    // 0x1425990c7: add rdx, rax
    rdx = v6908;

    // 0x1425990d1: sub rbx, r11
    rbx = t156;

    // 0x1425990d4: sub rbx, rcx
    rbx = v6941;

    // 0x1425990d7: add rcx, r11
    rcx = v6720;

    // 0x1425990de: add rcx, rbx
    rcx = v6957;

    // 0x1425990e8: add rdi, qword ptr [rbp - 0x88]
    rdi = t157;

    // 0x1425990ef: add rdi, qword ptr [rbp - 0x50]
    rdi = v6988;

    // 0x1425990fd: add rax, rdi
    rax = t158;

    // 0x142599100: add rax, qword ptr [rbp - 0x48]
    rax = v7006;

    // 0x14259910b: mov rdi, rsi
    rdi = v6895;

    // 0x142599118: add rax, r8
    rax = t159;

    // 0x14259911f: sub r8, rax
    r8 = v6748;

    // 0x14259912c: add rcx, r8
    rcx = t160;

    // 0x142599133: sub r8, rcx
    r8 = v7049;

    // 0x142599140: add rdx, r8
    rdx = t161;

    // 0x142599148: or r13, qword ptr [rbp - 0x28]
    r13 = v5195;

    // 0x14259914c: sub r8, rdx
    r8 = v7071;

    // 0x142599159: add rsi, r8
    rsi = t162;

    // 0x142599160: add rax, qword ptr [rbp - 0x100]
    rax = v3517;

    // 0x142599167: add rax, rcx
    rax = v7122;

    // 0x14259916a: add rax, rdx
    rax = v7130;

    // 0x14259916d: add rax, rsi
    rax = v7138;

    // 0x14259917a: add rcx, rax
    rcx = t163;

    // 0x14259917d: add rcx, qword ptr [rbp - 0x30]
    rcx = t164;

    // 0x142599181: mov r12, rdi
    r12 = v7033;

    // 0x14259918b: pop rbp
    rbp = v2057;

    // 0x140409e30: mov rsp, r12
    rsp = v7172;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6129;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6379;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6435;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6606;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6887;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6922;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v6969;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140409e40: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t165;
    *(uint8_t*)0x7fff001fee4e = t166;
    *(uint8_t*)0x7fff001fee4d = t167;
    *(uint8_t*)0x7fff001fee4c = t168;
    *(uint8_t*)0x7fff001fee4b = t169;
    *(uint8_t*)0x7fff001fee4a = t170;
    *(uint8_t*)0x7fff001fee49 = t171;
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
    *(uint8_t*)0x7fff001fee77 = t172;
    *(uint8_t*)0x7fff001fee76 = t173;
    *(uint8_t*)0x7fff001fee75 = t174;
    *(uint8_t*)0x7fff001fee74 = t175;
    *(uint8_t*)0x7fff001fee73 = t176;
    *(uint8_t*)0x7fff001fee72 = t177;
    *(uint8_t*)0x7fff001fee71 = t178;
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
    *(uint8_t*)0x7fff001fee97 = t179;
    *(uint8_t*)0x7fff001fee96 = t180;
    *(uint8_t*)0x7fff001fee95 = t181;
    *(uint8_t*)0x7fff001fee94 = t182;
    *(uint8_t*)0x7fff001fee93 = t183;
    *(uint8_t*)0x7fff001fee92 = t184;
    *(uint8_t*)0x7fff001fee91 = t185;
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
    *(uint8_t*)0x7fff001feecf = t186;
    *(uint8_t*)0x7fff001feece = t187;
    *(uint8_t*)0x7fff001feecd = t188;
    *(uint8_t*)0x7fff001feecc = t189;
    *(uint8_t*)0x7fff001feecb = t190;
    *(uint8_t*)0x7fff001feeca = t191;
    *(uint8_t*)0x7fff001feec9 = t192;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t193;
    *(uint8_t*)0x7fff001fee26 = t194;
    *(uint8_t*)0x7fff001fee25 = t195;
    *(uint8_t*)0x7fff001fee24 = t196;
    *(uint8_t*)0x7fff001fee23 = t197;
    *(uint8_t*)0x7fff001fee22 = t198;
    *(uint8_t*)0x7fff001fee21 = t199;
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
    *(uint8_t*)0x7fff001fef2f = t200;
    *(uint8_t*)0x7fff001fef2e = t201;
    *(uint8_t*)0x7fff001fef2d = t202;
    *(uint8_t*)0x7fff001fef2c = t203;
    *(uint8_t*)0x7fff001fef2b = t204;
    *(uint8_t*)0x7fff001fef2a = t205;
    *(uint8_t*)0x7fff001fef29 = t206;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t207;
    *(uint8_t*)0x7fff001fef3e = t208;
    *(uint8_t*)0x7fff001fef3d = t209;
    *(uint8_t*)0x7fff001fef3c = t210;
    *(uint8_t*)0x7fff001fef3b = t211;
    *(uint8_t*)0x7fff001fef3a = t212;
    *(uint8_t*)0x7fff001fef39 = t213;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t214;
    *(uint8_t*)0x7fff001fef46 = t215;
    *(uint8_t*)0x7fff001fef45 = t216;
    *(uint8_t*)0x7fff001fef44 = t217;
    *(uint8_t*)0x7fff001fef43 = t218;
    *(uint8_t*)0x7fff001fef42 = t219;
    *(uint8_t*)0x7fff001fef41 = t220;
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
    *(uint8_t*)0x7fff001fef67 = t221;
    *(uint8_t*)0x7fff001fef66 = t222;
    *(uint8_t*)0x7fff001fef65 = t223;
    *(uint8_t*)0x7fff001fef64 = t224;
    *(uint8_t*)0x7fff001fef63 = t225;
    *(uint8_t*)0x7fff001fef62 = t226;
    *(uint8_t*)0x7fff001fef61 = t227;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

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
    *(uint8_t*)0x7fff001fef97 = t228;
    *(uint8_t*)0x7fff001fef96 = t229;
    *(uint8_t*)0x7fff001fef95 = t230;
    *(uint8_t*)0x7fff001fef94 = t231;
    *(uint8_t*)0x7fff001fef93 = t232;
    *(uint8_t*)0x7fff001fef92 = t233;
    *(uint8_t*)0x7fff001fef91 = t234;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t235;
    *(uint8_t*)0x7fff001fef9e = t236;
    *(uint8_t*)0x7fff001fef9d = t237;
    *(uint8_t*)0x7fff001fef9c = t238;
    *(uint8_t*)0x7fff001fef9b = t239;
    *(uint8_t*)0x7fff001fef9a = t240;
    *(uint8_t*)0x7fff001fef99 = t241;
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
    *(uint8_t*)0x7fff001fefb7 = t242;
    *(uint8_t*)0x7fff001fefb6 = t243;
    *(uint8_t*)0x7fff001fefb5 = t244;
    *(uint8_t*)0x7fff001fefb4 = t245;
    *(uint8_t*)0x7fff001fefb3 = t246;
    *(uint8_t*)0x7fff001fefb2 = t247;
    *(uint8_t*)0x7fff001fefb1 = t248;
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

    // 0x14043df32: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141799f48: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141799f59: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142598332: push rbp
    *(uint8_t*)0x7fff001fee37 = t221;
    *(uint8_t*)0x7fff001fee36 = t222;
    *(uint8_t*)0x7fff001fee35 = t223;
    *(uint8_t*)0x7fff001fee34 = t224;
    *(uint8_t*)0x7fff001fee33 = t225;
    *(uint8_t*)0x7fff001fee32 = t226;
    *(uint8_t*)0x7fff001fee31 = t227;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14259836f: cmp r8, rax
    *(bytes<0>*)<sym> = 0xcb486da3339d298d;

    // 0x142598372: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142598382: cmp r8, rax
    *(bytes<0>*)<sym> = 0xcb486da3339d298e;

    // 0x14259838b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2840;

    // 0x1425983bc: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x53f3540f53bc5f02;

    // 0x1425983c5: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2903;

    // 0x1425983d3: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2920;

    // 0x142598401: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x1f;
    *(uint8_t*)0x7fff001fedde = 0xb;
    *(uint8_t*)0x7fff001feddd = 0x25;
    *(uint8_t*)0x7fff001feddc = 0xa7;
    *(uint8_t*)0x7fff001feddb = 0x5f;
    *(uint8_t*)0x7fff001fedda = 0x31;
    *(uint8_t*)0x7fff001fedd9 = 0x94;
    *(uint64_t*)0x7fff001fedd8 = v2798;

    // 0x14259841b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x12;
    *(uint8_t*)0x7fff001feda6 = 0xe7;
    *(uint8_t*)0x7fff001feda5 = 0x24;
    *(uint8_t*)0x7fff001feda4 = 0xca;
    *(uint8_t*)0x7fff001feda3 = 0x88;
    *(uint8_t*)0x7fff001feda2 = 0x8d;
    *(uint8_t*)0x7fff001feda1 = 0x80;
    *(uint64_t*)0x7fff001feda0 = v3006;

    // 0x142598457: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x86;
    *(uint8_t*)0x7fff001fed46 = 0x99;
    *(uint8_t*)0x7fff001fed45 = 0x3c;
    *(uint8_t*)0x7fff001fed44 = 0xcb;
    *(uint8_t*)0x7fff001fed43 = 0xbc;
    *(uint8_t*)0x7fff001fed42 = 0xe5;
    *(uint8_t*)0x7fff001fed41 = 0x80;
    *(uint64_t*)0x7fff001fed40 = v3085;

    // 0x1425984b1: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t249;
    *(uint8_t*)0x7fff001fee16 = t250;
    *(uint8_t*)0x7fff001fee15 = t251;
    *(uint8_t*)0x7fff001fee14 = t252;
    *(uint8_t*)0x7fff001fee13 = t253;
    *(uint8_t*)0x7fff001fee12 = t254;
    *(uint8_t*)0x7fff001fee11 = t255;
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x1425984d7: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t256;
    *(uint8_t*)0x7fff001fee0e = t257;
    *(uint8_t*)0x7fff001fee0d = t258;
    *(uint8_t*)0x7fff001fee0c = t259;
    *(uint8_t*)0x7fff001fee0b = t260;
    *(uint8_t*)0x7fff001fee0a = t261;
    *(uint8_t*)0x7fff001fee09 = t262;
    *(uint64_t*)0x7fff001fee08 = v3113;

    // 0x1425984ee: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0x80;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0xff;
    *(uint8_t*)0x7fff001fedb2 = 0xe0;
    *(uint8_t*)0x7fff001fedb1 = 0x10;
    *(uint64_t*)0x7fff001fedb0 = v3277;

    // 0x14259850d: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v3312;

    // 0x142598525: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3337;

    // 0x142598589: cmp r8, rcx
    *(bytes<0>*)<sym> = t263;

    // 0x142598596: and r8d, r13d
    *(bytes<0>*)<sym> = t264;

    // 0x142598599: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t265;
    *(uint8_t*)0x7fff001fedc6 = t266;
    *(uint8_t*)0x7fff001fedc5 = t267;
    *(uint8_t*)0x7fff001fedc4 = t268;
    *(uint8_t*)0x7fff001fedc3 = t269;
    *(uint8_t*)0x7fff001fedc2 = t270;
    *(uint8_t*)0x7fff001fedc1 = t271;
    *(uint64_t*)0x7fff001fedc0 = v3480;

    // 0x1425985ae: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v3375;

    // 0x1425985b9: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t272;
    *(uint8_t*)0x7fff001fed36 = t273;
    *(uint8_t*)0x7fff001fed35 = t274;
    *(uint8_t*)0x7fff001fed34 = t275;
    *(uint8_t*)0x7fff001fed33 = t276;
    *(uint8_t*)0x7fff001fed32 = t277;
    *(uint8_t*)0x7fff001fed31 = t278;
    *(uint64_t*)0x7fff001fed30 = v3517;

    // 0x1425985c3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x95;
    *(uint8_t*)0x7fff001fedae = 0xd7;
    *(uint8_t*)0x7fff001fedad = 0xb6;
    *(uint8_t*)0x7fff001fedac = 0x25;
    *(uint8_t*)0x7fff001fedab = 0x1a;
    *(uint8_t*)0x7fff001fedaa = 0xaa;
    *(uint8_t*)0x7fff001feda9 = 0x6e;
    *(uint64_t*)0x7fff001feda8 = v3536;

    // 0x1425985ce: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t279;
    *(uint8_t*)0x7fff001fede6 = t280;
    *(uint8_t*)0x7fff001fede5 = t281;
    *(uint8_t*)0x7fff001fede4 = t282;
    *(uint8_t*)0x7fff001fede3 = t283;
    *(uint8_t*)0x7fff001fede2 = t284;
    *(uint8_t*)0x7fff001fede1 = t285;
    *(uint64_t*)0x7fff001fede0 = v3549;

    // 0x1425985d6: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t286;
    *(uint8_t*)0x7fff001fed76 = t287;
    *(uint8_t*)0x7fff001fed75 = t288;
    *(uint8_t*)0x7fff001fed74 = t289;
    *(uint8_t*)0x7fff001fed73 = t290;
    *(uint8_t*)0x7fff001fed72 = t291;
    *(uint8_t*)0x7fff001fed71 = t292;
    *(uint64_t*)0x7fff001fed70 = v3562;

    // 0x1425985e1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v3575;

    // 0x1425985e9: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t293;
    *(uint8_t*)0x7fff001fed66 = t294;
    *(uint8_t*)0x7fff001fed65 = t295;
    *(uint8_t*)0x7fff001fed64 = t296;
    *(uint8_t*)0x7fff001fed63 = t297;
    *(uint8_t*)0x7fff001fed62 = t298;
    *(uint8_t*)0x7fff001fed61 = t299;
    *(uint64_t*)0x7fff001fed60 = v3588;

    // 0x1425985f7: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t300;
    *(uint8_t*)0x7fff001fed56 = t301;
    *(uint8_t*)0x7fff001fed55 = t302;
    *(uint8_t*)0x7fff001fed54 = t303;
    *(uint8_t*)0x7fff001fed53 = t304;
    *(uint8_t*)0x7fff001fed52 = t305;
    *(uint8_t*)0x7fff001fed51 = t306;
    *(uint64_t*)0x7fff001fed50 = v3601;

    // 0x142598605: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3614;

    // 0x142598610: mov ecx, dword ptr [r14 + 0x120]
    *(bytes<0>*)<sym> = t307;

    // 0x14259861e: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t308;
    *(uint8_t*)0x7fff001fed5e = t309;
    *(uint8_t*)0x7fff001fed5d = t310;
    *(uint8_t*)0x7fff001fed5c = t311;
    *(uint8_t*)0x7fff001fed5b = t312;
    *(uint8_t*)0x7fff001fed5a = t313;
    *(uint8_t*)0x7fff001fed59 = t314;
    *(uint64_t*)0x7fff001fed58 = v3632;

    // 0x142598633: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t315;
    *(uint8_t*)0x7fff001fed4e = t316;
    *(uint8_t*)0x7fff001fed4d = t317;
    *(uint8_t*)0x7fff001fed4c = t318;
    *(uint8_t*)0x7fff001fed4b = t319;
    *(uint8_t*)0x7fff001fed4a = t320;
    *(uint8_t*)0x7fff001fed49 = t321;
    *(uint64_t*)0x7fff001fed48 = v3647;

    // 0x142598644: mov qword ptr [r8 + rsi], rbx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x7f;
    *(uint8_t*)0x7fff001ff02c = 0xff;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x1f;
    *(uint8_t*)0x7fff001ff029 = 0xf0;
    *(uint64_t*)0x7fff001ff028 = v3385;

    // 0x1425986ab: sub ecx, r12d
    *(bytes<0>*)<sym> = t322;

    // 0x1425986b1: add ecx, r12d
    *(bytes<0>*)<sym> = t323;

    // 0x1425986b4: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t324;
    *(uint8_t*)0x7fff001fed6e = t325;
    *(uint8_t*)0x7fff001fed6d = t326;
    *(uint8_t*)0x7fff001fed6c = t327;
    *(uint8_t*)0x7fff001fed6b = t328;
    *(uint8_t*)0x7fff001fed6a = t329;
    *(uint8_t*)0x7fff001fed69 = t330;
    *(uint64_t*)0x7fff001fed68 = v3627;

    // 0x1425986c5: mov dword ptr [r8 + rsi], ecx
    *(uint8_t*)0x7fff001ff023 = t328;
    *(uint8_t*)0x7fff001ff022 = t329;
    *(uint8_t*)0x7fff001ff021 = t330;
    *(uint8_t*)0x7fff001ff020 = t331;
    *(uint32_t*)0x7fff001ff020 = v3792;

    // 0x142598720: cmp r14, r8
    *(bytes<0>*)<sym> = 0x478bf67785894f32;

    // 0x14259873f: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t332;
    *(uint8_t*)0x7fff001fedee = t333;
    *(uint8_t*)0x7fff001feded = t334;
    *(uint8_t*)0x7fff001fedec = t335;
    *(uint8_t*)0x7fff001fedeb = t336;
    *(uint8_t*)0x7fff001fedea = t337;
    *(uint8_t*)0x7fff001fede9 = t338;
    *(uint64_t*)0x7fff001fede8 = v3645;

    // 0x14259875a: mov qword ptr [r8 + rcx], rsi
    *(uint8_t*)0x7fff001ff087 = t339;
    *(uint8_t*)0x7fff001ff086 = t340;
    *(uint8_t*)0x7fff001ff085 = t341;
    *(uint8_t*)0x7fff001ff084 = t342;
    *(uint8_t*)0x7fff001ff083 = t343;
    *(uint8_t*)0x7fff001ff082 = t344;
    *(uint8_t*)0x7fff001ff081 = t345;
    *(uint64_t*)0x7fff001ff080 = v3993;

    // 0x14259879b: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4072;

    // 0x1425987e4: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3912;

    // 0x142598870: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x39;
    *(uint8_t*)0x7fff001fed7e = 0xab;
    *(uint8_t*)0x7fff001fed7d = 0x97;
    *(uint8_t*)0x7fff001fed7c = 0x15;
    *(uint8_t*)0x7fff001fed7b = 0x37;
    *(uint8_t*)0x7fff001fed7a = 0xb;
    *(uint8_t*)0x7fff001fed79 = 0x62;
    *(uint64_t*)0x7fff001fed78 = v4344;

    // 0x1425989a9: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4700;

    // 0x1425989cf: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4743;

    // 0x142598a02: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t346;
    *(uint8_t*)0x7fff001fee16 = t347;
    *(uint8_t*)0x7fff001fee15 = t348;
    *(uint8_t*)0x7fff001fee14 = t349;
    *(uint8_t*)0x7fff001fee13 = t350;
    *(uint8_t*)0x7fff001fee12 = t351;
    *(uint8_t*)0x7fff001fee11 = t352;
    *(uint64_t*)0x7fff001fee10 = v4814;

    // 0x142598aed: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5086;

    // 0x142598b3a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x570250fa13c0d54f;

    // 0x142598b4e: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5195;

    // 0x142598b81: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x94;
    *(uint8_t*)0x7fff001fedfe = 0x48;
    *(uint8_t*)0x7fff001fedfd = 0x96;
    *(uint8_t*)0x7fff001fedfc = 0xc6;
    *(uint8_t*)0x7fff001fedfb = 0x82;
    *(uint8_t*)0x7fff001fedfa = 0xd;
    *(uint8_t*)0x7fff001fedf9 = 0xa1;
    *(uint64_t*)0x7fff001fedf8 = v5266;

    // 0x142598b8b: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t353;
    *(uint8_t*)0x7fff001fed9e = t354;
    *(uint8_t*)0x7fff001fed9d = t355;
    *(uint8_t*)0x7fff001fed9c = t356;
    *(uint8_t*)0x7fff001fed9b = t357;
    *(uint8_t*)0x7fff001fed9a = t358;
    *(uint8_t*)0x7fff001fed99 = t359;
    *(uint64_t*)0x7fff001fed98 = v5084;

    // 0x142598b95: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5103;

    // 0x142598c78: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5556;

    // 0x142598ce0: mov qword ptr [rcx + r12], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5588;

    // 0x142598cfd: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x83e15a4588265b7d;

    // 0x142598d77: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t360;
    *(uint8_t*)0x7fff001fee06 = t361;
    *(uint8_t*)0x7fff001fee05 = t362;
    *(uint8_t*)0x7fff001fee04 = t363;
    *(uint8_t*)0x7fff001fee03 = t364;
    *(uint8_t*)0x7fff001fee02 = t365;
    *(uint8_t*)0x7fff001fee01 = t366;
    *(uint64_t*)0x7fff001fee00 = v5830;

    // 0x142598deb: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5959;

    // 0x142598e06: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6000;

    // 0x142598e54: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t367;
    *(uint8_t*)0x7fff001fee46 = t368;
    *(uint8_t*)0x7fff001fee45 = t369;
    *(uint8_t*)0x7fff001fee44 = t370;
    *(uint8_t*)0x7fff001fee43 = t371;
    *(uint8_t*)0x7fff001fee42 = t372;
    *(uint8_t*)0x7fff001fee41 = t373;
    *(uint64_t*)0x7fff001fee40 = v6139;

    // 0x142598e57: mov qword ptr [rcx + 8], r14
    *(uint8_t*)0x7fff001fee4f = t374;
    *(uint8_t*)0x7fff001fee4e = t375;
    *(uint8_t*)0x7fff001fee4d = t376;
    *(uint8_t*)0x7fff001fee4c = t377;
    *(uint8_t*)0x7fff001fee4b = t378;
    *(uint8_t*)0x7fff001fee4a = t379;
    *(uint8_t*)0x7fff001fee49 = t380;
    *(uint64_t*)0x7fff001fee48 = v6129;

    // 0x142598f03: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6098;

    // 0x142598f18: mov qword ptr [r15 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t381;
    *(uint8_t*)0x7fff001fee76 = t382;
    *(uint8_t*)0x7fff001fee75 = t383;
    *(uint8_t*)0x7fff001fee74 = t384;
    *(uint8_t*)0x7fff001fee73 = t385;
    *(uint8_t*)0x7fff001fee72 = t386;
    *(uint8_t*)0x7fff001fee71 = t387;
    *(uint64_t*)0x7fff001fee70 = v6379;

    // 0x142598f4a: mov qword ptr [r15 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t388;
    *(uint8_t*)0x7fff001fee96 = t389;
    *(uint8_t*)0x7fff001fee95 = t390;
    *(uint8_t*)0x7fff001fee94 = t391;
    *(uint8_t*)0x7fff001fee93 = t392;
    *(uint8_t*)0x7fff001fee92 = t393;
    *(uint8_t*)0x7fff001fee91 = t394;
    *(uint64_t*)0x7fff001fee90 = v6435;

    // 0x142598fb3: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t395;
    *(uint8_t*)0x7fff001fef2e = t396;
    *(uint8_t*)0x7fff001fef2d = t397;
    *(uint8_t*)0x7fff001fef2c = t398;
    *(uint8_t*)0x7fff001fef2b = t399;
    *(uint8_t*)0x7fff001fef2a = t400;
    *(uint8_t*)0x7fff001fef29 = t401;
    *(uint64_t*)0x7fff001fef28 = v6606;

    // 0x142599005: and r11d, r12d
    *(bytes<0>*)<sym> = t402;

    // 0x1425990b2: mov qword ptr [rsi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t403;
    *(uint8_t*)0x7fff001fef36 = t404;
    *(uint8_t*)0x7fff001fef35 = t405;
    *(uint8_t*)0x7fff001fef34 = t406;
    *(uint8_t*)0x7fff001fef33 = t407;
    *(uint8_t*)0x7fff001fef32 = t408;
    *(uint8_t*)0x7fff001fef31 = t409;
    *(uint64_t*)0x7fff001fef30 = v6887;

    // 0x1425990ca: mov qword ptr [rsi + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t410;
    *(uint8_t*)0x7fff001fef3e = t411;
    *(uint8_t*)0x7fff001fef3d = t412;
    *(uint8_t*)0x7fff001fef3c = t413;
    *(uint8_t*)0x7fff001fef3b = t414;
    *(uint8_t*)0x7fff001fef3a = t415;
    *(uint8_t*)0x7fff001fef39 = t416;
    *(uint64_t*)0x7fff001fef38 = v6922;

    // 0x1425990e1: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t417;
    *(uint8_t*)0x7fff001fefb6 = t418;
    *(uint8_t*)0x7fff001fefb5 = t419;
    *(uint8_t*)0x7fff001fefb4 = t420;
    *(uint8_t*)0x7fff001fefb3 = t421;
    *(uint8_t*)0x7fff001fefb2 = t422;
    *(uint8_t*)0x7fff001fefb1 = t423;
    *(uint64_t*)0x7fff001fefb0 = v6969;

    // 0x142599104: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t424;
    *(uint8_t*)0x7fff001fefde = t425;
    *(uint8_t*)0x7fff001fefdd = t426;
    *(uint8_t*)0x7fff001fefdc = t427;
    *(uint8_t*)0x7fff001fefdb = t428;
    *(uint8_t*)0x7fff001fefda = t429;
    *(uint8_t*)0x7fff001fefd9 = t430;
    *(uint64_t*)0x7fff001fefd8 = v7014;

    // 0x140409e33: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x9e;
    *(uint64_t*)0x7fff001fee38 = 0x140409e38;

    // 0x140409e40: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x9e;
    *(uint64_t*)0x7fff001feff8 = 0x140409e44;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t431;
    *(uint8_t*)0x7fff001ff034 = t431;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t432;
    *(uint8_t*)0x7fff001ff034 = t432;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t433;
    *(uint8_t*)0x7fff001ff034 = t433;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t434;
    *(uint8_t*)0x7fff001ff034 = t434;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t435;
    *(uint8_t*)0x7fff001ff034 = t435;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t436;
    *(uint8_t*)0x7fff001ff034 = t436;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t437;
    *(uint8_t*)0x7fff001ff034 = t437;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t438;
    *(uint8_t*)0x7fff001ff034 = t438;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t439;
    *(uint8_t*)0x7fff001ff034 = t439;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t440;
    *(uint8_t*)0x7fff001ff034 = t440;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t441;
    *(uint8_t*)0x7fff001ff034 = t441;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t442;
    *(uint8_t*)0x7fff001ff034 = t442;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t443;
    *(uint8_t*)0x7fff001ff034 = t443;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t444;
    *(uint8_t*)0x7fff001ff034 = t444;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t445;
    *(uint8_t*)0x7fff001ff034 = t445;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t446;
    *(uint8_t*)0x7fff001ff034 = t446;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t447;
    *(uint8_t*)0x7fff001ff034 = t447;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t448;
    *(uint8_t*)0x7fff001ff034 = t448;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t449;
    *(uint8_t*)0x7fff001ff034 = t449;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t450;
    *(uint8_t*)0x7fff001ff034 = t450;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t451;
    *(uint8_t*)0x7fff001ff034 = t451;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t452;
    *(uint8_t*)0x7fff001ff034 = t452;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t453;
    *(uint8_t*)0x7fff001ff034 = t453;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t454;
    *(uint8_t*)0x7fff001ff034 = t454;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t455;
    *(uint8_t*)0x7fff001ff034 = t455;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t456;
    *(uint8_t*)0x7fff001ff034 = t456;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t457;
    *(uint8_t*)0x7fff001ff034 = t457;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t458;
    *(uint8_t*)0x7fff001ff034 = t458;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t459;
    *(uint8_t*)0x7fff001ff034 = t459;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t460;
    *(uint8_t*)0x7fff001ff034 = t460;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t461;
    *(uint8_t*)0x7fff001ff034 = t461;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t462;
    *(uint8_t*)0x7fff001ff034 = t462;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t463;
    *(uint8_t*)0x7fff001ff034 = t463;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t464;
    *(uint8_t*)0x7fff001ff034 = t464;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t465;
    *(uint8_t*)0x7fff001ff034 = t465;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t466;
    *(uint8_t*)0x7fff001ff034 = t466;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t467;
    *(uint8_t*)0x7fff001ff034 = t467;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t468;
    *(uint8_t*)0x7fff001ff034 = t468;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t469;
    *(uint8_t*)0x7fff001ff034 = t469;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t470;
    *(uint8_t*)0x7fff001ff034 = t470;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t471;
    *(uint8_t*)0x7fff001ff034 = t471;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t472;
    *(uint8_t*)0x7fff001ff034 = t472;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = t473;
    *(uint8_t*)0x7fff001ff034 = t473;
```
