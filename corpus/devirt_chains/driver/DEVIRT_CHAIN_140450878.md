# Devirtualized pseudocode — chain driver_140450878

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140450878` |
| seed | `0x879b66c2230d55f7` |
| insns_emulated | `3671` |
| expected_insns | `1017` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1c18dc8517cfb12b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 942 |
| raw mem_writes | 6479 |
| stmts after lifting | 2321 |
| constant-only writes before fold | 1253 |
| constant-only writes after fold  | 1253 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 667 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x1c18dc8517cf9ceb
   rcx = 0x7fff001ff260
   rdx = 0x7fff001ff130
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1c18dc8517cfb12d
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3544 ^ v3542)
    t3 = (v3548 * v3542)
    t4 = (v3559 >> 0x3c)
    t5 = (v3587 >> 0x32)
    t6 = zext<?>(v3598)
    t7 = (v3591 >> (zext<64>(extract<7:0>(v3561)) & 0x3f))
    t8 = (v3601 ^ v3555)
    t9 = (v3617 ^ v3615)
   t10 = (v3619 * v3615)
   t11 = (v3630 >> 0x3c)
   t12 = (v3639 >> 0x32)
   t13 = zext<?>(v3650)
   t14 = (v3643 >> (zext<64>(extract<7:0>(v3632)) & 0x3f))
   t15 = (v3608 * v3542)
   t16 = (v3653 ^ v3626)
   t17 = (v3664 * v3615)
   t18 = (v3671 ^ v3660)
   t19 = (v3684 ^ v3682)
   t20 = (v3686 * v3682)
   t21 = (v3697 >> 0x3c)
   t22 = (v3706 >> 0x32)
   t23 = zext<?>(v3717)
   t24 = (v3710 >> (zext<64>(extract<7:0>(v3699)) & 0x3f))
   t25 = (v3727 ^ v3675)
   t26 = (v3720 ^ v3693)
   t27 = (v3736 * v3682)
   t28 = (v3743 ^ v3660)
   t29 = (v3754 ^ v3747)
   t30 = (v3756 | v3729)
   t31 = concat(0x0, ((v3775 == 1) ? 0x1 : 0x0))
   t32 = (v3781 ^ v3779)
   t33 = (v3794 * v3779)
   t34 = (v3805 >> 0x3c)
   t35 = (v3814 >> 0x32)
   t36 = zext<?>(v3825)
   t37 = (v3818 >> (zext<64>(extract<7:0>(v3807)) & 0x3f))
   t38 = (v3828 ^ v3801)
   t39 = (v3835 * v3779)
   t40 = (v3842 ^ v3660)
   t41 = concat(0x0, ((v3861 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v3867)
   t43 = (v3886 * v3868)
   t44 = (v3888 + v2390)
   t45 = (v4002 ^ v4000)
   t46 = (v4004 * v4000)
   t47 = (v4015 >> 0x3c)
   t48 = (v4024 >> 0x32)
   t49 = zext<?>(v4035)
   t50 = (v4028 >> (zext<64>(extract<7:0>(v4017)) & 0x3f))
   t51 = (v4038 ^ v4011)
   t52 = (v4077 ^ v4075)
   t53 = (v4079 * v4075)
   t54 = (v4090 >> 0x3c)
   t55 = (v4108 >> 0x20)
   t56 = zext<?>(v4119)
   t57 = (v4112 >> (zext<64>(extract<7:0>(v4092)) & 0x3f))
   t58 = (v4066 * v4000)
   t59 = (v4129 ^ v3660)
   t60 = (v4122 ^ v4086)
   t61 = (v4153 * v4075)
   t62 = (v4166 ^ v4164)
   t63 = (v4168 * v4164)
   t64 = (v4179 >> 0x3c)
   t65 = (v4188 >> 0x20)
   t66 = zext<?>(v4199)
   t67 = (v4192 >> (zext<64>(extract<7:0>(v4181)) & 0x3f))
   t68 = (v4202 ^ v4175)
   t69 = (v4209 * v4164)
   t70 = (v4263 + v4140)
   t71 = (v4265 * v3868)
   t72 = (v4301 - v4273)
   t73 = (v4216 ^ v4160)
   t74 = (v4322 ^ v4315)
   t75 = concat(0x0, ((v4336 == 0) ? 0x1 : 0x0))
   t76 = (v4353 ^ v4351)
   t77 = (v4355 * v4351)
   t78 = (v4366 >> 0x3c)
   t79 = (v4375 >> 0x20)
   t80 = zext<?>(v4386)
   t81 = (v4379 >> (zext<64>(extract<7:0>(v4368)) & 0x3f))
   t82 = (v4389 ^ v4362)
   t83 = (v4396 * v4351)
   t84 = (v4403 ^ v4160)
   t85 = (v4414 ^ v4407)
   t86 = concat(0x0, ((v4428 == 0) ? 0x1 : 0x0))
   t87 = (v4423 | v4331)
   t88 = concat(extract<63:8>(v4331), ((v4448 == 1) ? 0x1 : 0x0))
   t89 = (v4454 ^ v4452)
   t90 = (v4456 * v4452)
   t91 = (v4467 >> 0x3c)
   t92 = (v4476 >> 0x20)
   t93 = zext<?>(v4487)
   t94 = (v4480 >> (zext<64>(extract<7:0>(v4469)) & 0x3f))
   t95 = (v4490 ^ v4463)
   t96 = (v4657 * v4452)
   t97 = concat(0x0, (0x1 & ((v4448 == 1) ? 0x1 : 0x0)))
   t98 = (v4664 ^ v4160)
   t99 = concat(0x0, ((v4697 == 0) ? 0x1 : 0x0))
  t100 = concat(0x0, ((v4697 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v4717)
  t102 = zext<?>(v4720)
  t103 = (v4073 ^ v4741)
  t104 = (v4743 * v4741)
  t105 = (v4754 >> 0x3c)
  t106 = (v4763 >> 0x20)
  t107 = zext<?>(v4774)
  t108 = (v4767 >> (zext<64>(extract<7:0>(v4756)) & 0x3f))
  t109 = (v4777 ^ v4750)
  t110 = (v4784 * v4741)
  t111 = (v4791 ^ v4160)
  t112 = (v4311 + v4273)
  t113 = (v4821 - v4813)
  t114 = (v4831 + v4823)
  t115 = (v4833 * v4728)
  t116 = (v4841 + v4813)
  t117 = (v5086 - v4853)
  t118 = (v5347 - v5096)
  t119 = (v5441 + v5357)
  t120 = (v5662 - v5654)
  t121 = (v5927 - v5652)
  t122 = (v5961 + v5953)
  t123 = (v5654 + v4508)
  t124 = (v5987 + v5979)
  t125 = (v6035 - v6037)
  t126 = (v6039 + v6026)
  t127 = (v6055 + v6047)
  t128 = (v6067 - v6037)
  t129 = (v6077 - v6073)
  t130 = (v6093 + v6085)
  t131 = (v6095 * v6103)
  t132 = (v6105 + v6073)
  t133 = (v6117 * v6037)
  t134 = (v6037 + v6109)
  t135 = (v6119 - v6109)
  t136 = -(v6109)
  t137 = (v6225 - v6227)
  t138 = (v6241 * v6223)
  t139 = (v6243 - v6227)
  t140 = (v6247 - v6237)
  t141 = (v6255 * v6103)
  t142 = (v6263 + v6237)
  t143 = (v6227 + v6267)
  t144 = -(v6267)
  t145 = (v6401 * v6408)
  t146 = (v6425 * v6421)
  t147 = (v6427 + v6410)
  t148 = concat(0x0, (((v4428 == 0) ? 0x1 : 0x0) | ((v4697 == 0) ? 0x1 : 0x0)))
  t149 = (v6463 | v6456)
  t150 = (v6481 | v6472)
  t151 = concat(extract<63:8>(v6472), 0xe2)
  t152 = concat(0x0, (((v4336 == 0) ? 0x1 : 0x0) | (((v4428 == 0) ? 0x1 : 0x0) | ((v4697 == 0) ? 0x1 : 0x0))))
  t153 = concat(0x0, ((((v4336 == 0) ? 0x1 : 0x0) | (((v4428 == 0) ? 0x1 : 0x0) | ((v4697 == 0) ? 0x1 : 0x0))) & 0xe2))
  t154 = zext<?>(v6555)
  t155 = (v6558 * v6567)
  t156 = (v6584 * v6565)
  t157 = (v6628 - v4627)
  t158 = (v6639 + v6632)
  t159 = (v6655 + v6647)
  t160 = (v6713 * v6715)
  t161 = (v6721 + v6717)
  t162 = (v6681 | v6715)
  t163 = (v6735 | v6742)
  t164 = (v6782 + v4133)
  t165 = (v6784 * v6715)
  t166 = (v6796 - v6792)
  t167 = (v6806 + v6798)
  t168 = (v6808 * v6742)
  t169 = (v6816 + v6792)
  t170 = (v6828 - v6820)
  t171 = (v6844 - v6820)
  t172 = (v6862 + v6854)
  t173 = (v6893 - v6891)
  t174 = (v5920 - v6820)
  t175 = (v6952 + v6944)
  t176 = (v6717 - v6731)
  t177 = (v6972 + v6964)
  t178 = (v6974 * v4721)
  t179 = (v6964 - v6982)
  t180 = (v7005 + v6997)
  t181 = (v7038 + v7030)
  t182 = (v7071 + v7063)
  t183 = (v7095 + v7087)
  t184 = (v7116 - v7118)
  t185 = -(v7159)
  t186 = (v7173 * v7159)
  t187 = (v7228 * v3546)
  t188 = (v6421 * v7234)
  t189 = (v7236 + v7230)
  t190 = (v7282 - v7275)
  t191 = (v7292 + v7284)
  t192 = (v7109 * v7294)
  t193 = (v7308 + v7302)
  t194 = (v7118 + v6526)
  t195 = (v7343 + v7335)
  t196 = (v7384 * v7392)
  t197 = (v7394 + v7382)
  t198 = -(v7398)
  t199 = -(v7434)
  t200 = (v7507 * v7509)
  t201 = (v7515 + v7511)
  t202 = (v7569 * v7509)
  t203 = (v7575 + v7571)
  t204 = (v7615 - v7613)
  t205 = (v7617 - v7625)
  t206 = (v7637 + v7635)
  t207 = (v7639 * v7392)
  t208 = (v7647 + v7625)
  t209 = (v7613 + v7651)
  t210 = -(v7651)
  t211 = (v6820 + v4508)
  t212 = (v7722 + v7714)
  t213 = (v6731 + v3892)
  t214 = (v7751 + v6982)
  t215 = (v7799 + v7791)
  t216 = (v7801 + v6001)
  t217 = extract<63:56>(v2048)
  t218 = extract<55:48>(v2048)
  t219 = extract<47:40>(v2048)
  t220 = extract<39:32>(v2048)
  t221 = extract<31:24>(v2048)
  t222 = extract<23:16>(v2048)
  t223 = extract<15:8>(v2048)
  t224 = extract<63:56>(v2050)
  t225 = extract<55:48>(v2050)
  t226 = extract<47:40>(v2050)
  t227 = extract<39:32>(v2050)
  t228 = extract<31:24>(v2050)
  t229 = extract<23:16>(v2050)
  t230 = extract<15:8>(v2050)
  t231 = extract<63:56>(v2054)
  t232 = extract<55:48>(v2054)
  t233 = extract<47:40>(v2054)
  t234 = extract<39:32>(v2054)
  t235 = extract<31:24>(v2054)
  t236 = extract<23:16>(v2054)
  t237 = extract<15:8>(v2054)
  t238 = extract<63:56>(v2058)
  t239 = extract<55:48>(v2058)
  t240 = extract<47:40>(v2058)
  t241 = extract<39:32>(v2058)
  t242 = extract<31:24>(v2058)
  t243 = extract<23:16>(v2058)
  t244 = extract<15:8>(v2058)
  t245 = extract<63:56>(v2056)
  t246 = extract<55:48>(v2056)
  t247 = extract<47:40>(v2056)
  t248 = extract<39:32>(v2056)
  t249 = extract<31:24>(v2056)
  t250 = extract<23:16>(v2056)
  t251 = extract<15:8>(v2056)
  t252 = extract<63:56>(v2051)
  t253 = extract<55:48>(v2051)
  t254 = extract<47:40>(v2051)
  t255 = extract<39:32>(v2051)
  t256 = extract<31:24>(v2051)
  t257 = extract<23:16>(v2051)
  t258 = extract<15:8>(v2051)
  t259 = extract<63:56>(v2053)
  t260 = extract<55:48>(v2053)
  t261 = extract<47:40>(v2053)
  t262 = extract<39:32>(v2053)
  t263 = extract<31:24>(v2053)
  t264 = extract<23:16>(v2053)
  t265 = extract<15:8>(v2053)
  t266 = extract<63:56>(v2055)
  t267 = extract<55:48>(v2055)
  t268 = extract<47:40>(v2055)
  t269 = extract<39:32>(v2055)
  t270 = extract<31:24>(v2055)
  t271 = extract<23:16>(v2055)
  t272 = extract<15:8>(v2055)
  t273 = extract<63:56>(v2057)
  t274 = extract<55:48>(v2057)
  t275 = extract<47:40>(v2057)
  t276 = extract<39:32>(v2057)
  t277 = extract<31:24>(v2057)
  t278 = extract<23:16>(v2057)
  t279 = extract<15:8>(v2057)
  t280 = extract<63:56>(v2403)
  t281 = extract<55:48>(v2403)
  t282 = extract<47:40>(v2403)
  t283 = extract<39:32>(v2403)
  t284 = extract<31:24>(v2403)
  t285 = extract<23:16>(v2403)
  t286 = extract<15:8>(v2403)
  t287 = extract<63:56>(v2059)
  t288 = extract<55:48>(v2059)
  t289 = extract<47:40>(v2059)
  t290 = extract<39:32>(v2059)
  t291 = extract<31:24>(v2059)
  t292 = extract<23:16>(v2059)
  t293 = extract<15:8>(v2059)
  t294 = extract<63:56>(v2049)
  t295 = extract<55:48>(v2049)
  t296 = extract<47:40>(v2049)
  t297 = extract<39:32>(v2049)
  t298 = extract<31:24>(v2049)
  t299 = extract<23:16>(v2049)
  t300 = extract<15:8>(v2049)
  t301 = extract<31:0>(v3561)
  t302 = extract<31:0>(v3632)
  t303 = extract<31:0>(v3699)
  t304 = extract<63:56>(v3546)
  t305 = extract<55:48>(v3546)
  t306 = extract<47:40>(v3546)
  t307 = extract<39:32>(v3546)
  t308 = extract<31:24>(v3546)
  t309 = extract<23:16>(v3546)
  t310 = extract<15:8>(v3546)
  t311 = extract<31:0>(v3807)
  t312 = (v3846 - v3853)
  t313 = (extract<31:0>(v3865) & extract<31:0>(v3777))
  t314 = extract<63:56>(v3868)
  t315 = extract<55:48>(v3868)
  t316 = extract<47:40>(v3868)
  t317 = extract<39:32>(v3868)
  t318 = extract<31:24>(v3867)
  t319 = extract<23:16>(v3867)
  t320 = extract<15:8>(v3867)
  t321 = extract<63:56>(v3892)
  t322 = extract<55:48>(v3892)
  t323 = extract<47:40>(v3892)
  t324 = extract<39:32>(v3892)
  t325 = extract<31:24>(v3892)
  t326 = extract<23:16>(v3892)
  t327 = extract<15:8>(v3892)
  t328 = extract<31:0>(v4017)
  t329 = extract<31:0>(v4092)
  t330 = extract<63:56>(v4133)
  t331 = extract<55:48>(v4133)
  t332 = extract<47:40>(v4133)
  t333 = extract<39:32>(v4133)
  t334 = extract<31:24>(v4133)
  t335 = extract<23:16>(v4133)
  t336 = extract<15:8>(v4133)
  t337 = extract<31:0>(v4181)
  t338 = extract<31:0>(v4368)
  t339 = extract<31:0>(v4469)
  t340 = extract<63:56>(v4521)
  t341 = extract<55:48>(v4521)
  t342 = extract<47:40>(v4521)
  t343 = extract<39:32>(v4521)
  t344 = extract<31:24>(v4521)
  t345 = extract<23:16>(v4521)
  t346 = extract<15:8>(v4521)
  t347 = extract<63:56>(v4534)
  t348 = extract<55:48>(v4534)
  t349 = extract<47:40>(v4534)
  t350 = extract<39:32>(v4534)
  t351 = extract<31:24>(v4534)
  t352 = extract<23:16>(v4534)
  t353 = extract<15:8>(v4534)
  t354 = extract<63:56>(v4549)
  t355 = extract<55:48>(v4549)
  t356 = extract<47:40>(v4549)
  t357 = extract<39:32>(v4549)
  t358 = extract<31:24>(v4549)
  t359 = extract<23:16>(v4549)
  t360 = extract<15:8>(v4549)
  t361 = extract<63:56>(v4562)
  t362 = extract<55:48>(v4562)
  t363 = extract<47:40>(v4562)
  t364 = extract<39:32>(v4562)
  t365 = extract<31:24>(v4562)
  t366 = extract<23:16>(v4562)
  t367 = extract<15:8>(v4562)
  t368 = extract<63:56>(v4588)
  t369 = extract<55:48>(v4588)
  t370 = extract<47:40>(v4588)
  t371 = extract<39:32>(v4588)
  t372 = extract<31:24>(v4588)
  t373 = extract<23:16>(v4588)
  t374 = extract<15:8>(v4588)
  t375 = extract<63:56>(v4614)
  t376 = extract<55:48>(v4614)
  t377 = extract<47:40>(v4614)
  t378 = extract<39:32>(v4614)
  t379 = extract<31:24>(v4614)
  t380 = extract<23:16>(v4614)
  t381 = extract<15:8>(v4614)
  t382 = extract<63:56>(v4627)
  t383 = extract<55:48>(v4627)
  t384 = extract<47:40>(v4627)
  t385 = extract<39:32>(v4627)
  t386 = extract<31:24>(v4627)
  t387 = extract<23:16>(v4627)
  t388 = extract<15:8>(v4627)
  t389 = (v4675 - v4682)
  t390 = (0x1 & ((v4448 == 1) ? 0x1 : 0x0))
  t391 = zext<?>(v4716)
  t392 = (extract<31:0>(v4714) & v4717)
  t393 = extract<63:56>(v4721)
  t394 = extract<55:48>(v4721)
  t395 = extract<47:40>(v4721)
  t396 = extract<39:32>(v4721)
  t397 = extract<31:24>(v4720)
  t398 = extract<23:16>(v4720)
  t399 = extract<15:8>(v4720)
  t400 = extract<31:0>(v4756)
  t401 = extract<63:56>(v4795)
  t402 = extract<55:48>(v4795)
  t403 = extract<47:40>(v4795)
  t404 = extract<39:32>(v4795)
  t405 = extract<31:24>(v4795)
  t406 = extract<23:16>(v4795)
  t407 = extract<15:8>(v4795)
  t408 = extract<63:56>(v4853)
  t409 = extract<55:48>(v4853)
  t410 = extract<47:40>(v4853)
  t411 = extract<39:32>(v4853)
  t412 = extract<31:24>(v4853)
  t413 = extract<23:16>(v4853)
  t414 = extract<15:8>(v4853)
  t415 = extract<63:56>(v5890)
  t416 = extract<55:48>(v5890)
  t417 = extract<47:40>(v5890)
  t418 = extract<39:32>(v5890)
  t419 = extract<31:24>(v5890)
  t420 = extract<23:16>(v5890)
  t421 = extract<15:8>(v5890)
  t422 = extract<63:56>(v6001)
  t423 = extract<55:48>(v6001)
  t424 = extract<47:40>(v6001)
  t425 = extract<39:32>(v6001)
  t426 = extract<31:24>(v6001)
  t427 = extract<23:16>(v6001)
  t428 = extract<15:8>(v6001)
  t429 = extract<63:56>(v6009)
  t430 = extract<55:48>(v6009)
  t431 = extract<47:40>(v6009)
  t432 = extract<39:32>(v6009)
  t433 = extract<31:24>(v6009)
  t434 = extract<23:16>(v6009)
  t435 = extract<15:8>(v6009)
  t436 = extract<63:56>(v6191)
  t437 = extract<55:48>(v6191)
  t438 = extract<47:40>(v6191)
  t439 = extract<39:32>(v6191)
  t440 = extract<31:24>(v6191)
  t441 = extract<23:16>(v6191)
  t442 = extract<15:8>(v6191)
  t443 = extract<63:56>(v6326)
  t444 = extract<55:48>(v6326)
  t445 = extract<47:40>(v6326)
  t446 = extract<39:32>(v6326)
  t447 = extract<31:24>(v6326)
  t448 = extract<23:16>(v6326)
  t449 = extract<15:8>(v6326)
  t450 = extract<63:56>(v6431)
  t451 = extract<55:48>(v6431)
  t452 = extract<47:40>(v6431)
  t453 = extract<39:32>(v6431)
  t454 = extract<31:24>(v6431)
  t455 = extract<23:16>(v6431)
  t456 = extract<15:8>(v6431)
  t457 = ((((v4336 == 0) ? 0x1 : 0x0) | (((v4428 == 0) ? 0x1 : 0x0) | ((v4697 == 0) ? 0x1 : 0x0))) & 0xe2)
  t458 = zext<?>(v6554)
  t459 = extract<63:56>(v6569)
  t460 = extract<55:48>(v6569)
  t461 = extract<47:40>(v6569)
  t462 = extract<39:32>(v6569)
  t463 = extract<31:24>(v6569)
  t464 = extract<23:16>(v6569)
  t465 = extract<15:8>(v6569)
  t466 = extract<63:56>(v6590)
  t467 = extract<55:48>(v6590)
  t468 = extract<47:40>(v6590)
  t469 = extract<39:32>(v6590)
  t470 = extract<31:24>(v6590)
  t471 = extract<23:16>(v6590)
  t472 = extract<15:8>(v6590)
  t473 = extract<63:56>(v6698)
  t474 = extract<55:48>(v6698)
  t475 = extract<47:40>(v6698)
  t476 = extract<39:32>(v6698)
  t477 = extract<31:24>(v6698)
  t478 = extract<23:16>(v6698)
  t479 = extract<15:8>(v6698)
  t480 = extract<63:56>(v6758)
  t481 = extract<55:48>(v6758)
  t482 = extract<47:40>(v6758)
  t483 = extract<39:32>(v6758)
  t484 = extract<31:24>(v6758)
  t485 = extract<23:16>(v6758)
  t486 = extract<15:8>(v6758)
  t487 = extract<63:56>(v6982)
  t488 = extract<55:48>(v6982)
  t489 = extract<47:40>(v6982)
  t490 = extract<39:32>(v6982)
  t491 = extract<31:24>(v6982)
  t492 = extract<23:16>(v6982)
  t493 = extract<15:8>(v6982)
  t494 = extract<63:56>(v7252)
  t495 = extract<55:48>(v7252)
  t496 = extract<47:40>(v7252)
  t497 = extract<39:32>(v7252)
  t498 = extract<31:24>(v7252)
  t499 = extract<23:16>(v7252)
  t500 = extract<15:8>(v7252)
  t501 = extract<63:56>(v7316)
  t502 = extract<55:48>(v7316)
  t503 = extract<47:40>(v7316)
  t504 = extract<39:32>(v7316)
  t505 = extract<31:24>(v7316)
  t506 = extract<23:16>(v7316)
  t507 = extract<15:8>(v7316)
  t508 = extract<63:56>(v7353)
  t509 = extract<55:48>(v7353)
  t510 = extract<47:40>(v7353)
  t511 = extract<39:32>(v7353)
  t512 = extract<31:24>(v7353)
  t513 = extract<23:16>(v7353)
  t514 = extract<15:8>(v7353)
  t515 = extract<63:56>(v7488)
  t516 = extract<55:48>(v7488)
  t517 = extract<47:40>(v7488)
  t518 = extract<39:32>(v7488)
  t519 = extract<31:24>(v7488)
  t520 = extract<23:16>(v7488)
  t521 = extract<15:8>(v7488)
  t522 = extract<63:56>(v7550)
  t523 = extract<55:48>(v7550)
  t524 = extract<47:40>(v7550)
  t525 = extract<39:32>(v7550)
  t526 = extract<31:24>(v7550)
  t527 = extract<23:16>(v7550)
  t528 = extract<15:8>(v7550)
  t529 = extract<63:56>(v7600)
  t530 = extract<55:48>(v7600)
  t531 = extract<47:40>(v7600)
  t532 = extract<39:32>(v7600)
  t533 = extract<31:24>(v7600)
  t534 = extract<23:16>(v7600)
  t535 = extract<15:8>(v7600)
  t536 = extract<63:56>(v7679)
  t537 = extract<55:48>(v7679)
  t538 = extract<47:40>(v7679)
  t539 = extract<39:32>(v7679)
  t540 = extract<31:24>(v7679)
  t541 = extract<23:16>(v7679)
  t542 = extract<15:8>(v7679)
  t543 = extract<63:56>(v7732)
  t544 = extract<55:48>(v7732)
  t545 = extract<47:40>(v7732)
  t546 = extract<39:32>(v7732)
  t547 = extract<31:24>(v7732)
  t548 = extract<23:16>(v7732)
  t549 = extract<15:8>(v7732)
  t550 = extract<7:0>(v7877)
  t551 = (0x2 * extract<7:0>(v7877))
  t552 = (0x3 * extract<7:0>(v7877))
  t553 = (0x4 * extract<7:0>(v7877))
  t554 = (0x5 * extract<7:0>(v7877))
  t555 = (0x6 * extract<7:0>(v7877))
  t556 = (0x7 * extract<7:0>(v7877))
  t557 = (0x8 * extract<7:0>(v7877))
  t558 = (0x9 * extract<7:0>(v7877))
  t559 = (0xa * extract<7:0>(v7877))
  t560 = (0xb * extract<7:0>(v7877))
  t561 = (0xc * extract<7:0>(v7877))
  t562 = (0xd * extract<7:0>(v7877))
  t563 = (0xe * extract<7:0>(v7877))
  t564 = (0xf * extract<7:0>(v7877))
  t565 = (0x10 * extract<7:0>(v7877))
  t566 = (0x11 * extract<7:0>(v7877))
  t567 = (0x12 * extract<7:0>(v7877))
  t568 = (0x13 * extract<7:0>(v7877))
  t569 = (0x14 * extract<7:0>(v7877))
  t570 = (0x15 * extract<7:0>(v7877))
  t571 = (0x16 * extract<7:0>(v7877))
  t572 = (0x17 * extract<7:0>(v7877))
  t573 = (0x18 * extract<7:0>(v7877))
  t574 = (0x19 * extract<7:0>(v7877))
  t575 = (0x1a * extract<7:0>(v7877))
  t576 = (0x1b * extract<7:0>(v7877))
  t577 = (0x1c * extract<7:0>(v7877))
  t578 = (0x1d * extract<7:0>(v7877))
  t579 = (0x1e * extract<7:0>(v7877))
  t580 = (0x1f * extract<7:0>(v7877))
  t581 = (0x20 * extract<7:0>(v7877))
  t582 = (0x21 * extract<7:0>(v7877))
  t583 = (0x22 * extract<7:0>(v7877))
  t584 = (0x23 * extract<7:0>(v7877))
  t585 = (0x24 * extract<7:0>(v7877))
  t586 = (0x25 * extract<7:0>(v7877))
  t587 = (0x26 * extract<7:0>(v7877))
  t588 = (0x27 * extract<7:0>(v7877))
  t589 = (0x28 * extract<7:0>(v7877))
  t590 = (0x29 * extract<7:0>(v7877))
  t591 = (0x2a * extract<7:0>(v7877))
  t592 = (0x2b * extract<7:0>(v7877))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401859f7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ea09e6: mov rbp, rsp
    rbp = v2770;

    // 0x140ea09f0: mov r11, r12
    r11 = v2673;

    // 0x140ea09f3: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140ea09ff: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140ea0a50: seta bl
    rbx = t1;

    // 0x140ea0a6c: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140ea0a99: add rcx, rax
    rcx = v2829;

    // 0x140ea0aa5: mov r12, r8
    r12 = v2913;

    // 0x140ea0ab2: mov rcx, r8
    rcx = v2913;

    // 0x140ea0ac3: mov r15, r10
    r15 = v2983;

    // 0x140ea0ad1: add r15, r14
    r15 = v3023;

    // 0x140ea0adb: mov rdx, r13
    rdx = v3035;

    // 0x140ea0ae2: add rdx, r15
    rdx = v3027;

    // 0x140ea0b55: mov r10, rax
    r10 = v3065;

    // 0x140ea0bdd: mov r8, qword ptr [r11 + 0x50]
    r8 = v2054;

    // 0x140ea0bfb: or rcx, rax
    rcx = v3517;

    // 0x140ea0c0c: mov rdi, r8
    rdi = v3489;

    // 0x140ea0c0f: mov r10, r8
    r10 = v3489;

    // 0x140ea0c12: xor rdi, rsi
    rdi = t2;

    // 0x140ea0c15: imul rdi, rsi
    rdi = t3;

    // 0x140ea0c19: mov rdx, rdi
    rdx = v3555;

    // 0x140ea0c1c: shr rdx, 0x3c
    rdx = t4;

    // 0x140ea0c20: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2807;

    // 0x140ea0c2a: mov r14, rdi
    r14 = v3555;

    // 0x140ea0c2f: shr r14, cl
    r14 = t5;

    // 0x140ea0c32: mov ecx, edx
    rcx = t6;

    // 0x140ea0c34: shr r14, cl
    r14 = t7;

    // 0x140ea0c37: xor r14, rdi
    r14 = t8;

    // 0x140ea0c44: mov r9, r10
    r9 = v3546;

    // 0x140ea0c47: xor r9, r8
    r9 = t9;

    // 0x140ea0c4a: imul r9, r8
    r9 = t10;

    // 0x140ea0c4e: mov rdx, r9
    rdx = v3626;

    // 0x140ea0c51: shr rdx, 0x3c
    rdx = t11;

    // 0x140ea0c55: mov rdi, r9
    rdi = v3626;

    // 0x140ea0c5a: shr rdi, cl
    rdi = t12;

    // 0x140ea0c5d: mov ecx, edx
    rcx = t13;

    // 0x140ea0c5f: shr rdi, cl
    rdi = t14;

    // 0x140ea0c62: imul r14, rsi
    r14 = t15;

    // 0x140ea0c66: xor rdi, r9
    rdi = t16;

    // 0x140ea0c69: imul rdi, r8
    rdi = t17;

    // 0x140ea0c6d: xor rdi, r14
    rdi = t18;

    // 0x140ea0c7a: mov r8, r10
    r8 = v3546;

    // 0x140ea0c7d: xor r8, rsi
    r8 = t19;

    // 0x140ea0c80: imul r8, rsi
    r8 = t20;

    // 0x140ea0c84: mov rdx, r8
    rdx = v3693;

    // 0x140ea0c87: shr rdx, 0x3c
    rdx = t21;

    // 0x140ea0c8b: mov r9, r8
    r9 = v3693;

    // 0x140ea0c90: shr r9, cl
    r9 = t22;

    // 0x140ea0c93: mov ecx, edx
    rcx = t23;

    // 0x140ea0c95: shr r9, cl
    r9 = t24;

    // 0x140ea0ca2: xor rcx, rdi
    rcx = t25;

    // 0x140ea0ca5: xor r9, r8
    r9 = t26;

    // 0x140ea0ca8: imul r9, rsi
    r9 = t27;

    // 0x140ea0cac: xor r9, r14
    r9 = t28;

    // 0x140ea0cb9: xor rdx, r9
    rdx = t29;

    // 0x140ea0cbe: or rdx, rcx
    rdx = t30;

    // 0x140ea0cc1: sete sil
    rsi = t31;

    // 0x140ea0ccf: mov r8, r10
    r8 = v3546;

    // 0x140ea0cd9: xor r8, rdi
    r8 = t32;

    // 0x140ea0cdc: imul r8, rdi
    r8 = t33;

    // 0x140ea0ce0: mov rdx, r8
    rdx = v3801;

    // 0x140ea0ce3: shr rdx, 0x3c
    rdx = t34;

    // 0x140ea0ce7: mov r9, r8
    r9 = v3801;

    // 0x140ea0cec: shr r9, cl
    r9 = t35;

    // 0x140ea0cef: mov ecx, edx
    rcx = t36;

    // 0x140ea0cf1: shr r9, cl
    r9 = t37;

    // 0x140ea0cf4: xor r9, r8
    r9 = t38;

    // 0x140ea0cf7: imul r9, rdi
    r9 = t39;

    // 0x140ea0cfb: xor r9, r14
    r9 = t40;

    // 0x140ea0d10: sete dl
    rdx = t41;

    // 0x140ea0d13: and edx, esi
    rdx = t42;

    // 0x140ea0d23: imul rcx, rdx
    rcx = t43;

    // 0x140ea0d27: add rcx, qword ptr [r11 + 0xc0]
    rcx = t44;

    // 0x140ea0d6a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2794;

    // 0x140ea0da2: mov rdi, r10
    rdi = v3546;

    // 0x140ea0da5: xor rdi, r13
    rdi = t45;

    // 0x140ea0da8: imul rdi, r13
    rdi = t46;

    // 0x140ea0dac: mov rdx, rdi
    rdx = v4011;

    // 0x140ea0daf: shr rdx, 0x3c
    rdx = t47;

    // 0x140ea0db3: mov r10, rdi
    r10 = v4011;

    // 0x140ea0db8: shr r10, cl
    r10 = t48;

    // 0x140ea0dbb: mov ecx, edx
    rcx = t49;

    // 0x140ea0dbd: shr r10, cl
    r10 = t50;

    // 0x140ea0dd1: xor r10, rdi
    r10 = t51;

    // 0x140ea0dd4: mov r15, qword ptr [r11 + 0x158]
    r15 = v2059;

    // 0x140ea0de5: mov rdi, r15
    rdi = v4073;

    // 0x140ea0de8: xor rdi, rsi
    rdi = t52;

    // 0x140ea0deb: imul rdi, rsi
    rdi = t53;

    // 0x140ea0def: mov rdx, rdi
    rdx = v4086;

    // 0x140ea0df2: shr rdx, 0x3c
    rdx = t54;

    // 0x140ea0dfa: mov r12, rdi
    r12 = v4086;

    // 0x140ea0dff: shr r12, cl
    r12 = t55;

    // 0x140ea0e02: mov ecx, edx
    rcx = t56;

    // 0x140ea0e04: shr r12, cl
    r12 = t57;

    // 0x140ea0e07: imul r10, r13
    r10 = t58;

    // 0x140ea0e0b: xor r10, r14
    r10 = t59;

    // 0x140ea0e0e: mov r13, r10
    r13 = v4133;

    // 0x140ea0e18: xor r12, rdi
    r12 = t60;

    // 0x140ea0e1b: imul r12, rsi
    r12 = t61;

    // 0x140ea0e29: mov rdi, r15
    rdi = v4073;

    // 0x140ea0e2c: xor rdi, rsi
    rdi = t62;

    // 0x140ea0e2f: imul rdi, rsi
    rdi = t63;

    // 0x140ea0e33: mov rdx, rdi
    rdx = v4175;

    // 0x140ea0e36: shr rdx, 0x3c
    rdx = t64;

    // 0x140ea0e3a: mov r10, rdi
    r10 = v4175;

    // 0x140ea0e3f: shr r10, cl
    r10 = t65;

    // 0x140ea0e42: mov ecx, edx
    rcx = t66;

    // 0x140ea0e44: shr r10, cl
    r10 = t67;

    // 0x140ea0e47: xor r10, rdi
    r10 = t68;

    // 0x140ea0e4a: imul r10, rsi
    r10 = t69;

    // 0x140ea0e5a: mov rcx, qword ptr [rbp - 8]
    rcx = v4047;

    // 0x140ea0e70: add r14, r13
    r14 = t70;

    // 0x140ea0e73: imul r14, qword ptr [rbp - 0x48]
    r14 = t71;

    // 0x140ea0e93: sub r13, r14
    r13 = t72;

    // 0x140ea0e96: imul r13, rcx
    r13 = v4303;

    // 0x140ea0e9a: xor r10, r12
    r10 = t73;

    // 0x140ea0ea9: xor rsi, r10
    rsi = t74;

    // 0x140ea0eac: setne cl
    rcx = t75;

    // 0x140ea0ec0: mov rdx, r15
    rdx = v4073;

    // 0x140ea0ec3: xor rdx, r8
    rdx = t76;

    // 0x140ea0ec6: imul rdx, r8
    rdx = t77;

    // 0x140ea0eca: mov rdi, rdx
    rdi = v4362;

    // 0x140ea0ecd: shr rdi, 0x3c
    rdi = t78;

    // 0x140ea0ed1: mov r10, rdx
    r10 = v4362;

    // 0x140ea0ed6: shr r10, cl
    r10 = t79;

    // 0x140ea0ed9: mov ecx, edi
    rcx = t80;

    // 0x140ea0edb: shr r10, cl
    r10 = t81;

    // 0x140ea0ede: xor r10, rdx
    r10 = t82;

    // 0x140ea0ee1: imul r10, r8
    r10 = t83;

    // 0x140ea0ee5: xor r10, r12
    r10 = t84;

    // 0x140ea0ef4: xor rcx, r10
    rcx = t85;

    // 0x140ea0ef7: setne dl
    rdx = t86;

    // 0x140ea0f01: or rcx, rsi
    rcx = t87;

    // 0x140ea0f04: sete sil
    rsi = t88;

    // 0x140ea0f12: mov r8, r15
    r8 = v4073;

    // 0x140ea0f15: xor r8, r10
    r8 = t89;

    // 0x140ea0f18: imul r8, r10
    r8 = t90;

    // 0x140ea0f1c: mov rdx, r8
    rdx = v4463;

    // 0x140ea0f1f: shr rdx, 0x3c
    rdx = t91;

    // 0x140ea0f23: mov rdi, r8
    rdi = v4463;

    // 0x140ea0f28: shr rdi, cl
    rdi = t92;

    // 0x140ea0f2b: mov ecx, edx
    rcx = t93;

    // 0x140ea0f2d: shr rdi, cl
    rdi = t94;

    // 0x140ea0f37: mov rdx, qword ptr [r11]
    rdx = v2710;

    // 0x140ea0f41: mov rdx, qword ptr [r11 + 8]
    rdx = v2048;

    // 0x140ea0f49: mov rdx, qword ptr [r11 + 0x30]
    rdx = v2050;

    // 0x140ea0f55: mov rdx, qword ptr [r11 + 0x88]
    rdx = v2058;

    // 0x140ea0f63: mov rdx, qword ptr [r11 + 0xe8]
    rdx = v2051;

    // 0x140ea0f7f: mov rdx, qword ptr [r11 + 0x120]
    rdx = v2057;

    // 0x140ea0f9b: mov rdx, qword ptr [r11 + 0x150]
    rdx = v2403;

    // 0x140ea0fa6: mov rdx, qword ptr [r11 + 0x170]
    rdx = v2049;

    // 0x140ea0fbe: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2953;

    // 0x140ea0fc2: mov r11, qword ptr [rbp - 0x38]
    r11 = v3524;

    // 0x140ea0fca: xor rdi, r8
    rdi = t95;

    // 0x140ea0fcd: imul rdi, r10
    rdi = t96;

    // 0x140ea0fd1: and bl, sil
    rbx = t97;

    // 0x140ea0fd4: xor rdi, r12
    rdi = t98;

    // 0x140ea0fe6: setne dl
    rdx = t99;

    // 0x140ea0ff2: sete dl
    rdx = t100;

    // 0x140ea0ff5: movzx ecx, bl
    rcx = t101;

    // 0x140ea0ff8: and edx, ecx
    rdx = t102;

    // 0x140ea0ffa: mov r8, rdx
    r8 = v4721;

    // 0x140ea100b: xor r15, rsi
    r15 = t103;

    // 0x140ea100e: imul r15, rsi
    r15 = t104;

    // 0x140ea1012: mov rdx, r15
    rdx = v4750;

    // 0x140ea1015: shr rdx, 0x3c
    rdx = t105;

    // 0x140ea1019: mov rdi, r15
    rdi = v4750;

    // 0x140ea101e: shr rdi, cl
    rdi = t106;

    // 0x140ea1021: mov ecx, edx
    rcx = t107;

    // 0x140ea1023: shr rdi, cl
    rdi = t108;

    // 0x140ea1026: xor rdi, r15
    rdi = t109;

    // 0x140ea1029: imul rdi, rsi
    rdi = t110;

    // 0x140ea102d: xor rdi, r12
    rdi = t111;

    // 0x140ea1037: add r13, r14
    r13 = t112;

    // 0x140ea103a: mov rax, rdi
    rax = v4795;

    // 0x140ea103d: sub rax, r13
    rax = t113;

    // 0x140ea104a: add rcx, rax
    rcx = t114;

    // 0x140ea104d: imul rcx, r8
    rcx = t115;

    // 0x140ea1051: add rcx, r13
    rcx = t116;

    // 0x140ea1054: mov r10, rcx
    r10 = v4845;

    // 0x140ea1061: mov r12, r9
    r12 = v4547;

    // 0x140ea1064: mov r8, r9
    r8 = v4547;

    // 0x140ea106e: mov rdx, r8
    rdx = v4868;

    // 0x140ea1075: mov r9, qword ptr [rbp - 0x50]
    r9 = v2807;

    // 0x140ea1080: mov rsi, r8
    rsi = v4868;

    // 0x140ea108d: xor rsi, r8
    rsi = v4868;

    // 0x140ea109e: mov r8, r12
    r8 = v4857;

    // 0x140ea10a8: mov rdx, r8
    rdx = v4942;

    // 0x140ea10af: mov r11, r8
    r11 = v4942;

    // 0x140ea10bc: xor r11, r8
    r11 = v4942;

    // 0x140ea10dd: mov rdi, r12
    rdi = v4857;

    // 0x140ea10e7: mov rdx, rdi
    rdx = v5013;

    // 0x140ea10ee: mov r8, rdi
    r8 = v5013;

    // 0x140ea10fb: xor r8, rdi
    r8 = v5013;

    // 0x140ea1115: mov r13, r9
    r13 = v4881;

    // 0x140ea1129: sub rsi, r10
    rsi = t117;

    // 0x140ea112c: mov r14, r10
    r14 = v4853;

    // 0x140ea1141: mov r10, rsi
    r10 = v5122;

    // 0x140ea1154: mov rdi, r12
    rdi = v4857;

    // 0x140ea1165: mov rdx, rdi
    rdx = v5159;

    // 0x140ea116c: mov r8, rdi
    r8 = v5159;

    // 0x140ea119a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4231;

    // 0x140ea11a6: mov rcx, qword ptr [rbp - 8]
    rcx = v4248;

    // 0x140ea11bb: mov rbx, rdx
    rbx = v5254;

    // 0x140ea11cc: mov rdi, r12
    rdi = v4857;

    // 0x140ea11d6: mov rdx, rdi
    rdx = v5285;

    // 0x140ea11dd: mov r8, rdi
    r8 = v5285;

    // 0x140ea11ea: xor r8, rdi
    r8 = v5285;

    // 0x140ea11fb: mov rsi, r8
    rsi = v5329;

    // 0x140ea11fe: sub rsi, r14
    rsi = t118;

    // 0x140ea1201: sub rsi, r10
    rsi = v5349;

    // 0x140ea1204: mov r12, r10
    r12 = v5126;

    // 0x140ea1218: mov r9, r15
    r9 = v5246;

    // 0x140ea121b: xor r9, r8
    r9 = v5378;

    // 0x140ea1222: mov rdx, r9
    rdx = v5389;

    // 0x140ea122c: mov rax, r13
    rax = v5075;

    // 0x140ea1237: mov rdi, r9
    rdi = v5389;

    // 0x140ea124f: add r13, rsi
    r13 = t119;

    // 0x140ea125c: mov r11, r15
    r11 = v5246;

    // 0x140ea125f: xor r11, r10
    r11 = v5451;

    // 0x140ea1266: mov rdx, r11
    rdx = v5462;

    // 0x140ea126d: mov rsi, r11
    rsi = v5462;

    // 0x140ea1296: mov r9, r15
    r9 = v5246;

    // 0x140ea12a0: xor r9, r8
    r9 = v5524;

    // 0x140ea12a7: mov rdx, r9
    rdx = v5546;

    // 0x140ea12ae: mov r10, r9
    r10 = v5546;

    // 0x140ea12b9: shr r10, cl
    r10 = v5563;

    // 0x140ea12f0: mov r11, qword ptr [rbp - 0x58]
    r11 = v3942;

    // 0x140ea12fb: mov r12, qword ptr [rbp - 0x108]
    r12 = v4853;

    // 0x140ea1302: add r8, r12
    r8 = v5652;

    // 0x140ea130f: sub r9, r8
    r9 = t120;

    // 0x140ea1331: mov r11, r15
    r11 = v5246;

    // 0x140ea1334: xor r11, r10
    r11 = v5705;

    // 0x140ea133b: mov rdx, r11
    rdx = v5716;

    // 0x140ea1342: mov r15, r11
    r15 = v5716;

    // 0x140ea1386: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4614;

    // 0x140ea138a: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5246;

    // 0x140ea1391: sub rcx, rdx
    rcx = v5810;

    // 0x140ea139b: or rdi, r13
    rdi = v5824;

    // 0x140ea139e: imul rdi, rcx
    rdi = v5814;

    // 0x140ea13a2: mov r15, rdi
    r15 = v5838;

    // 0x140ea13af: mov r10, rdx
    r10 = v5812;

    // 0x140ea13b2: mov rbx, rdx
    rbx = v5812;

    // 0x140ea13b5: xor r10, rdi
    r10 = v5844;

    // 0x140ea13bc: mov rdx, r10
    rdx = v5857;

    // 0x140ea13c3: mov r11, r10
    r11 = v5857;

    // 0x140ea13d1: add r15, rbx
    r15 = v5842;

    // 0x140ea13e5: mov rax, r11
    rax = v5920;

    // 0x140ea13e8: sub rax, r12
    rax = t121;

    // 0x140ea13eb: sub rax, qword ptr [rbp - 0x120]
    rax = v5929;

    // 0x140ea13f2: sub rax, qword ptr [rbp - 8]
    rax = v5937;

    // 0x140ea13f6: sub rax, r9
    rax = v5945;

    // 0x140ea1403: add rcx, rax
    rcx = t122;

    // 0x140ea1406: add r8, qword ptr [rbp - 0xf0]
    r8 = t123;

    // 0x140ea140d: add r8, r9
    r8 = v5971;

    // 0x140ea141a: add rax, r8
    rax = t124;

    // 0x140ea1421: add rax, rcx
    rax = v5989;

    // 0x140ea1424: mov r14, rax
    r14 = v6001;

    // 0x140ea1435: mov r9, qword ptr [rbp - 0x50]
    r9 = v2807;

    // 0x140ea143c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2794;

    // 0x140ea1440: mov rcx, rdx
    rcx = v6033;

    // 0x140ea1443: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4521;

    // 0x140ea1447: sub rcx, rsi
    rcx = t125;

    // 0x140ea144a: add rcx, rax
    rcx = t126;

    // 0x140ea1457: add rax, rcx
    rax = t127;

    // 0x140ea1468: mov r10, qword ptr [rbp - 0x88]
    r10 = v4288;

    // 0x140ea146f: imul rax, r10
    rax = v6057;

    // 0x140ea1473: sub rcx, rsi
    rcx = t128;

    // 0x140ea1476: sub rcx, rax
    rcx = t129;

    // 0x140ea1483: add rdx, rcx
    rdx = t130;

    // 0x140ea1486: mov r8, qword ptr [rbp - 0x18]
    r8 = v4721;

    // 0x140ea148a: imul rdx, r8
    rdx = t131;

    // 0x140ea148e: add rdx, rax
    rdx = t132;

    // 0x140ea149b: imul rcx, rsi
    rcx = t133;

    // 0x140ea149f: add rsi, rdx
    rsi = t134;

    // 0x140ea14a2: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5254;

    // 0x140ea14a6: mov rax, rbx
    rax = v6131;

    // 0x140ea14a9: or rax, qword ptr [rbp - 0x30]
    rax = v5672;

    // 0x140ea14ad: mov r15, rax
    r15 = v6135;

    // 0x140ea14b0: or r15, qword ptr [rbp - 0x20]
    r15 = v5109;

    // 0x140ea14b4: sub rcx, rdx
    rcx = t135;

    // 0x140ea14b7: neg rdx
    rdx = t136;

    // 0x140ea14be: add rsi, rdx
    rsi = v6123;

    // 0x140ea14c1: sub rcx, rdx
    rcx = v6151;

    // 0x140ea14c8: add rcx, rsi
    rcx = v6171;

    // 0x140ea14cb: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2792;

    // 0x140ea14d9: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4549;

    // 0x140ea14e0: mov rcx, rsi
    rcx = v6223;

    // 0x140ea14e3: mov r14, qword ptr [rbp - 0x78]
    r14 = v4534;

    // 0x140ea14e7: sub rcx, r14
    rcx = t137;

    // 0x140ea14ea: imul rcx, r10
    rcx = v6229;

    // 0x140ea14f8: imul rdx, rsi
    rdx = t138;

    // 0x140ea14fc: sub rdx, r14
    rdx = t139;

    // 0x140ea14ff: sub rdx, rcx
    rdx = t140;

    // 0x140ea1502: imul rdx, r8
    rdx = t141;

    // 0x140ea1506: add rdx, rcx
    rdx = t142;

    // 0x140ea1509: add r14, rdx
    r14 = t143;

    // 0x140ea1513: mov rcx, r13
    rcx = v5783;

    // 0x140ea1516: or rcx, r15
    rcx = v6144;

    // 0x140ea151d: neg rdx
    rdx = t144;

    // 0x140ea1524: add rdx, r14
    rdx = v6275;

    // 0x140ea1534: or rax, r12
    rax = v6347;

    // 0x140ea1537: or rax, r13
    rax = v6354;

    // 0x140ea1544: imul rcx, rax
    rcx = v6368;

    // 0x140ea1555: imul rax, qword ptr [rbp - 0x128]
    rax = v4857;

    // 0x140ea156e: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3546;

    // 0x140ea1575: imul rax, rcx
    rax = t145;

    // 0x140ea1579: or r12, rbx
    r12 = v6347;

    // 0x140ea157c: imul r12, rcx
    r12 = v6408;

    // 0x140ea158a: imul rcx, r12
    rcx = t146;

    // 0x140ea158e: add rcx, rax
    rcx = t147;

    // 0x140ea1595: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4430;

    // 0x140ea159c: mov rax, rdx
    rax = v6450;

    // 0x140ea159f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2927;

    // 0x140ea15a6: or rax, rcx
    rax = v6452;

    // 0x140ea15a9: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4699;

    // 0x140ea15ad: or dl, sil
    rdx = t148;

    // 0x140ea15b0: or rsi, rax
    rsi = t149;

    // 0x140ea15b3: mov rax, qword ptr [rbp - 0xa0]
    rax = v4338;

    // 0x140ea15ba: mov r14, rax
    r14 = v6479;

    // 0x140ea15bd: or r14, rsi
    r14 = t150;

    // 0x140ea15c0: mov r8, r14
    r8 = v6483;

    // 0x140ea15c3: mov sil, byte ptr [rbp - 0x58]
    rsi = t151;

    // 0x140ea15c7: or sil, cl
    rsi = t151;

    // 0x140ea15ca: or al, cl
    rax = t75;

    // 0x140ea15cc: or al, dl
    rax = t152;

    // 0x140ea15ce: and al, sil
    rax = t153;

    // 0x140ea15d1: mov rcx, rax
    rcx = v6515;

    // 0x140ea15f5: movzx edi, cl
    rdi = t154;

    // 0x140ea15f8: or rdi, r15
    rdi = v6556;

    // 0x140ea15fb: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4562;

    // 0x140ea1602: lea rcx, [rax + rdx]
    rcx = v6565;

    // 0x140ea1606: imul rdi, rcx
    rdi = t155;

    // 0x140ea161b: imul rcx, rdx
    rcx = t156;

    // 0x140ea161f: add rcx, rax
    rcx = v6586;

    // 0x140ea1630: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2794;

    // 0x140ea163c: mov rax, rcx
    rax = v6611;

    // 0x140ea164c: sub rax, qword ptr [rbp - 0xe8]
    rax = t157;

    // 0x140ea1653: add rax, rcx
    rax = t158;

    // 0x140ea1660: add rcx, rax
    rcx = t159;

    // 0x140ea166d: mov rax, qword ptr [rbp - 0x38]
    rax = v3524;

    // 0x140ea1675: sub rax, qword ptr [rbp - 0xf8]
    rax = v6667;

    // 0x140ea167c: mov rdx, r10
    rdx = v6071;

    // 0x140ea167f: imul rax, r10
    rax = v6673;

    // 0x140ea168a: imul rcx, r10
    rcx = v6657;

    // 0x140ea169c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3868;

    // 0x140ea16a0: imul rax, rcx
    rax = t160;

    // 0x140ea16ae: add rdi, rax
    rdi = t161;

    // 0x140ea16b1: imul rdi, r10
    rdi = v6723;

    // 0x140ea16b5: or rdx, rcx
    rdx = t162;

    // 0x140ea16b8: mov r9, qword ptr [rbp - 0x18]
    r9 = v4721;

    // 0x140ea16bc: or rdx, r9
    rdx = t163;

    // 0x140ea16bf: or rdx, r15
    rdx = v6744;

    // 0x140ea16c2: or r8, r15
    r8 = v6490;

    // 0x140ea16e2: add rsi, qword ptr [rbp - 0xb8]
    rsi = t164;

    // 0x140ea16e9: imul rsi, rcx
    rsi = t165;

    // 0x140ea16ed: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4795;

    // 0x140ea16f4: sub rcx, rsi
    rcx = t166;

    // 0x140ea1701: add r15, rcx
    r15 = t167;

    // 0x140ea1704: imul r15, r9
    r15 = t168;

    // 0x140ea1708: add r15, rsi
    r15 = t169;

    // 0x140ea1715: sub rsi, r15
    rsi = t170;

    // 0x140ea1718: mov r9, qword ptr [rbp - 0x20]
    r9 = v5109;

    // 0x140ea1720: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5329;

    // 0x140ea1727: sub rcx, r15
    rcx = t171;

    // 0x140ea172a: sub rcx, rsi
    rcx = v6846;

    // 0x140ea1737: add r10, rcx
    r10 = t172;

    // 0x140ea173a: mov r8, rbx
    r8 = v6131;

    // 0x140ea1749: lea rbx, [rcx + r15]
    rbx = v6820;

    // 0x140ea1757: sub rcx, rbx
    rcx = t173;

    // 0x140ea175a: sub r11, r15
    r11 = t174;

    // 0x140ea175d: sub r11, rsi
    r11 = v6903;

    // 0x140ea1760: sub r11, r10
    r11 = v6911;

    // 0x140ea1763: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5672;

    // 0x140ea1772: sub r11, rcx
    r11 = v6919;

    // 0x140ea177f: add rcx, r11
    rcx = t175;

    // 0x140ea1782: mov r10, rcx
    r10 = v6954;

    // 0x140ea1785: sub rax, rdi
    rax = t176;

    // 0x140ea1792: add rcx, rax
    rcx = t177;

    // 0x140ea1795: imul rcx, qword ptr [rbp - 0x18]
    rcx = t178;

    // 0x140ea17a1: sub rax, rcx
    rax = t179;

    // 0x140ea17ae: add rcx, rax
    rcx = t180;

    // 0x140ea17bc: sub rax, rcx
    rax = v6997;

    // 0x140ea17c9: add rcx, rax
    rcx = t181;

    // 0x140ea17d7: sub rax, rcx
    rax = v7030;

    // 0x140ea17e4: add rbx, rax
    rbx = t182;

    // 0x140ea17e7: mov r9, rsi
    r9 = v6927;

    // 0x140ea17ee: sub rax, rbx
    rax = v7063;

    // 0x140ea17fb: add rsi, rax
    rsi = t183;

    // 0x140ea17fe: mov r8, rsi
    r8 = v7097;

    // 0x140ea1801: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5783;

    // 0x140ea1808: or rdx, rsi
    rdx = v6751;

    // 0x140ea180b: mov rax, qword ptr [rbp - 8]
    rax = v6590;

    // 0x140ea180f: mov r11, qword ptr [rbp - 0x98]
    r11 = v6569;

    // 0x140ea1816: sub rax, r11
    rax = t184;

    // 0x140ea1825: mov rax, qword ptr [rbp - 0xe0]
    rax = v4588;

    // 0x140ea182c: sub r13, rax
    r13 = t185;

    // 0x140ea183d: imul rcx, rax
    rcx = t186;

    // 0x140ea1841: sub rcx, r13
    rcx = v7175;

    // 0x140ea1858: or rsi, r9
    rsi = v7081;

    // 0x140ea1865: imul rax, qword ptr [rbp - 0xd8]
    rax = t187;

    // 0x140ea1877: imul r12, r9
    r12 = t188;

    // 0x140ea187b: add r12, rax
    r12 = t189;

    // 0x140ea1882: add r12, qword ptr [rbp - 0x68]
    r12 = v6431;

    // 0x140ea1886: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2792;

    // 0x140ea189f: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4549;

    // 0x140ea18a6: sub r9, rax
    r9 = t190;

    // 0x140ea18b3: add r8, r9
    r8 = t191;

    // 0x140ea18b6: imul rdx, r8
    rdx = t192;

    // 0x140ea18c7: add r8, rdx
    r8 = t193;

    // 0x140ea18d1: add r11, qword ptr [rbp - 0xc0]
    r11 = t194;

    // 0x140ea18e2: add rax, r11
    rax = t195;

    // 0x140ea18e5: add rax, qword ptr [rbp - 8]
    rax = v7345;

    // 0x140ea18f0: mov r9, qword ptr [rbp - 0xf8]
    r9 = v2913;

    // 0x140ea18f7: sub r14, r9
    r14 = v6669;

    // 0x140ea18fa: mov rax, qword ptr [rbp - 0xa0]
    rax = v6683;

    // 0x140ea1904: mov r11, qword ptr [rbp - 0x18]
    r11 = v4721;

    // 0x140ea1908: imul r14, r11
    r14 = t196;

    // 0x140ea190c: add r14, rax
    r14 = t197;

    // 0x140ea191d: sub rax, r14
    rax = t198;

    // 0x140ea1925: lea rdx, [r14 + r9]
    rdx = v7398;

    // 0x140ea1929: add rdx, rax
    rdx = v7424;

    // 0x140ea192c: add rax, r14
    rax = v7398;

    // 0x140ea193d: sub r8, rax
    r8 = t199;

    // 0x140ea1940: neg rax
    rax = t199;

    // 0x140ea1948: add rdx, rax
    rdx = v7426;

    // 0x140ea194b: sub r8, rax
    r8 = v7448;

    // 0x140ea1952: add r8, rdx
    r8 = v7468;

    // 0x140ea1966: mov r8, qword ptr [rbp - 0x10]
    r8 = v6758;

    // 0x140ea196a: imul rax, r8
    rax = t200;

    // 0x140ea1978: add rdx, rax
    rdx = t201;

    // 0x140ea198a: mov rax, qword ptr [rbp - 0xe0]
    rax = v4588;

    // 0x140ea1991: add rax, r13
    rax = v7540;

    // 0x140ea1994: add rcx, rax
    rcx = v7542;

    // 0x140ea19a8: imul rax, r8
    rax = t202;

    // 0x140ea19b6: add rcx, rax
    rcx = t203;

    // 0x140ea19c8: mov rax, qword ptr [rbp - 0xa8]
    rax = v5890;

    // 0x140ea19d6: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4627;

    // 0x140ea19dd: mov rax, qword ptr [rbp - 0x40]
    rax = v6613;

    // 0x140ea19e1: sub rax, rcx
    rax = t204;

    // 0x140ea19e4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6698;

    // 0x140ea19e8: sub rax, rsi
    rax = t205;

    // 0x140ea19eb: mov rdx, rax
    rdx = v7627;

    // 0x140ea19f8: add rax, rdx
    rax = t206;

    // 0x140ea19fb: imul rax, r11
    rax = t207;

    // 0x140ea19ff: add rax, rsi
    rax = t208;

    // 0x140ea1a02: add rcx, rax
    rcx = t209;

    // 0x140ea1a05: neg rax
    rax = t210;

    // 0x140ea1a0d: add rax, rcx
    rax = v7659;

    // 0x140ea1a17: add r15, qword ptr [rbp - 0xf0]
    r15 = t211;

    // 0x140ea1a1e: add r15, qword ptr [rbp - 0x48]
    r15 = v7698;

    // 0x140ea1a22: add r15, qword ptr [rbp - 0xb8]
    r15 = v7706;

    // 0x140ea1a33: add rax, r15
    rax = t212;

    // 0x140ea1a36: add rax, qword ptr [rbp - 0x70]
    rax = v7724;

    // 0x140ea1a41: add rdi, qword ptr [rbp - 0x148]
    rdi = t213;

    // 0x140ea1a48: add rdi, qword ptr [rbp - 0xb0]
    rdi = t214;

    // 0x140ea1a4f: add rdi, qword ptr [rbp - 0x90]
    rdi = v7759;

    // 0x140ea1a56: add rdi, qword ptr [rbp - 0x88]
    rdi = v7767;

    // 0x140ea1a5d: add rdi, rbx
    rdi = v7775;

    // 0x140ea1a60: add rdi, qword ptr [rbp - 0x80]
    rdi = v7783;

    // 0x140ea1a6e: add rax, rdi
    rax = t215;

    // 0x140ea1a71: add rax, qword ptr [rbp - 0x60]
    rax = t216;

    // 0x140ea1a75: mov r12, r10
    r12 = v7260;

    // 0x140ea1a7f: pop rbp
    rbp = v2057;

    // 0x1404273e5: mov rsp, r12
    rsp = v7817;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6191;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6326;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6384;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7252;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7316;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7353;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7488;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7525;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7550;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7585;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7600;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7679;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404273f5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t217;
    *(uint8_t*)0x7fff001fee4e = t218;
    *(uint8_t*)0x7fff001fee4d = t219;
    *(uint8_t*)0x7fff001fee4c = t220;
    *(uint8_t*)0x7fff001fee4b = t221;
    *(uint8_t*)0x7fff001fee4a = t222;
    *(uint8_t*)0x7fff001fee49 = t223;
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
    *(uint8_t*)0x7fff001fee77 = t224;
    *(uint8_t*)0x7fff001fee76 = t225;
    *(uint8_t*)0x7fff001fee75 = t226;
    *(uint8_t*)0x7fff001fee74 = t227;
    *(uint8_t*)0x7fff001fee73 = t228;
    *(uint8_t*)0x7fff001fee72 = t229;
    *(uint8_t*)0x7fff001fee71 = t230;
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
    *(uint8_t*)0x7fff001fee97 = t231;
    *(uint8_t*)0x7fff001fee96 = t232;
    *(uint8_t*)0x7fff001fee95 = t233;
    *(uint8_t*)0x7fff001fee94 = t234;
    *(uint8_t*)0x7fff001fee93 = t235;
    *(uint8_t*)0x7fff001fee92 = t236;
    *(uint8_t*)0x7fff001fee91 = t237;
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
    *(uint8_t*)0x7fff001feecf = t238;
    *(uint8_t*)0x7fff001feece = t239;
    *(uint8_t*)0x7fff001feecd = t240;
    *(uint8_t*)0x7fff001feecc = t241;
    *(uint8_t*)0x7fff001feecb = t242;
    *(uint8_t*)0x7fff001feeca = t243;
    *(uint8_t*)0x7fff001feec9 = t244;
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
    *(uint8_t*)0x7fff001fee27 = t245;
    *(uint8_t*)0x7fff001fee26 = t246;
    *(uint8_t*)0x7fff001fee25 = t247;
    *(uint8_t*)0x7fff001fee24 = t248;
    *(uint8_t*)0x7fff001fee23 = t249;
    *(uint8_t*)0x7fff001fee22 = t250;
    *(uint8_t*)0x7fff001fee21 = t251;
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
    *(uint8_t*)0x7fff001fef2f = t252;
    *(uint8_t*)0x7fff001fef2e = t253;
    *(uint8_t*)0x7fff001fef2d = t254;
    *(uint8_t*)0x7fff001fef2c = t255;
    *(uint8_t*)0x7fff001fef2b = t256;
    *(uint8_t*)0x7fff001fef2a = t257;
    *(uint8_t*)0x7fff001fef29 = t258;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t259;
    *(uint8_t*)0x7fff001fef3e = t260;
    *(uint8_t*)0x7fff001fef3d = t261;
    *(uint8_t*)0x7fff001fef3c = t262;
    *(uint8_t*)0x7fff001fef3b = t263;
    *(uint8_t*)0x7fff001fef3a = t264;
    *(uint8_t*)0x7fff001fef39 = t265;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t266;
    *(uint8_t*)0x7fff001fef46 = t267;
    *(uint8_t*)0x7fff001fef45 = t268;
    *(uint8_t*)0x7fff001fef44 = t269;
    *(uint8_t*)0x7fff001fef43 = t270;
    *(uint8_t*)0x7fff001fef42 = t271;
    *(uint8_t*)0x7fff001fef41 = t272;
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
    *(uint8_t*)0x7fff001fef67 = t273;
    *(uint8_t*)0x7fff001fef66 = t274;
    *(uint8_t*)0x7fff001fef65 = t275;
    *(uint8_t*)0x7fff001fef64 = t276;
    *(uint8_t*)0x7fff001fef63 = t277;
    *(uint8_t*)0x7fff001fef62 = t278;
    *(uint8_t*)0x7fff001fef61 = t279;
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
    *(uint8_t*)0x7fff001fef97 = t280;
    *(uint8_t*)0x7fff001fef96 = t281;
    *(uint8_t*)0x7fff001fef95 = t282;
    *(uint8_t*)0x7fff001fef94 = t283;
    *(uint8_t*)0x7fff001fef93 = t284;
    *(uint8_t*)0x7fff001fef92 = t285;
    *(uint8_t*)0x7fff001fef91 = t286;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t287;
    *(uint8_t*)0x7fff001fef9e = t288;
    *(uint8_t*)0x7fff001fef9d = t289;
    *(uint8_t*)0x7fff001fef9c = t290;
    *(uint8_t*)0x7fff001fef9b = t291;
    *(uint8_t*)0x7fff001fef9a = t292;
    *(uint8_t*)0x7fff001fef99 = t293;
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
    *(uint8_t*)0x7fff001fefb7 = t294;
    *(uint8_t*)0x7fff001fefb6 = t295;
    *(uint8_t*)0x7fff001fefb5 = t296;
    *(uint8_t*)0x7fff001fefb4 = t297;
    *(uint8_t*)0x7fff001fefb3 = t298;
    *(uint8_t*)0x7fff001fefb2 = t299;
    *(uint8_t*)0x7fff001fefb1 = t300;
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

    // 0x14045088f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140185a08: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140185a19: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ea09e5: push rbp
    *(uint8_t*)0x7fff001fee37 = t273;
    *(uint8_t*)0x7fff001fee36 = t274;
    *(uint8_t*)0x7fff001fee35 = t275;
    *(uint8_t*)0x7fff001fee34 = t276;
    *(uint8_t*)0x7fff001fee33 = t277;
    *(uint8_t*)0x7fff001fee32 = t278;
    *(uint8_t*)0x7fff001fee31 = t279;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ea09fb: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x140ea0a07: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x5e;
    *(uint8_t*)0x7fff001fede6 = 0xef;
    *(uint8_t*)0x7fff001fede5 = 0x89;
    *(uint8_t*)0x7fff001fede4 = 0x8e;
    *(uint8_t*)0x7fff001fede3 = 0x67;
    *(uint8_t*)0x7fff001fede2 = 0x55;
    *(uint8_t*)0x7fff001fede1 = 0xa1;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x140ea0a3c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfb1a9fa70adda4e7;

    // 0x140ea0a4d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfb1a9fa70adda4e8;

    // 0x140ea0a62: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1d9f1187f5e9c9ea;

    // 0x140ea0a69: mov dword ptr [rbp - 0x20], edi
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x140ea0a7e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1d9f1187f5e9c9e9;

    // 0x140ea0a89: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v2927;

    // 0x140ea0a9c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2953;

    // 0x140ea0ab5: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2913;

    // 0x140ea0b1a: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ea0b24: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ea0b5f: cmp r14, r15
    *(bytes<0>*)<sym> = v3023;

    // 0x140ea0b66: cmp rax, r15
    *(bytes<0>*)<sym> = v3065;

    // 0x140ea0bad: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ea0bc0: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ea0bcc: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ea0bd2: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ea0bfe: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3524;

    // 0x140ea0c32: mov ecx, edx
    *(bytes<0>*)<sym> = t301;

    // 0x140ea0c5d: mov ecx, edx
    *(bytes<0>*)<sym> = t302;

    // 0x140ea0c93: mov ecx, edx
    *(bytes<0>*)<sym> = t303;

    // 0x140ea0cd2: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t304;
    *(uint8_t*)0x7fff001fed5e = t305;
    *(uint8_t*)0x7fff001fed5d = t306;
    *(uint8_t*)0x7fff001fed5c = t307;
    *(uint8_t*)0x7fff001fed5b = t308;
    *(uint8_t*)0x7fff001fed5a = t309;
    *(uint8_t*)0x7fff001fed59 = t310;
    *(uint64_t*)0x7fff001fed58 = v3546;

    // 0x140ea0cef: mov ecx, edx
    *(bytes<0>*)<sym> = t311;

    // 0x140ea0d08: cmp r9, rcx
    *(bytes<0>*)<sym> = t312;

    // 0x140ea0d13: and edx, esi
    *(bytes<0>*)<sym> = t313;

    // 0x140ea0d15: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t314;
    *(uint8_t*)0x7fff001fedee = t315;
    *(uint8_t*)0x7fff001feded = t316;
    *(uint8_t*)0x7fff001fedec = t317;
    *(uint8_t*)0x7fff001fedeb = t318;
    *(uint8_t*)0x7fff001fedea = t319;
    *(uint8_t*)0x7fff001fede9 = t320;
    *(uint64_t*)0x7fff001fede8 = v3868;

    // 0x140ea0d2e: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t321;
    *(uint8_t*)0x7fff001fecee = t322;
    *(uint8_t*)0x7fff001feced = t323;
    *(uint8_t*)0x7fff001fecec = t324;
    *(uint8_t*)0x7fff001feceb = t325;
    *(uint8_t*)0x7fff001fecea = t326;
    *(uint8_t*)0x7fff001fece9 = t327;
    *(uint64_t*)0x7fff001fece8 = v3892;

    // 0x140ea0d3f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa0ff5a9d8bacf94d;

    // 0x140ea0d56: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa0ff5a9d8bacf94e;

    // 0x140ea0dbb: mov ecx, edx
    *(bytes<0>*)<sym> = t328;

    // 0x140ea0dcd: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4047;

    // 0x140ea0e02: mov ecx, edx
    *(bytes<0>*)<sym> = t329;

    // 0x140ea0e11: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t330;
    *(uint8_t*)0x7fff001fed7e = t331;
    *(uint8_t*)0x7fff001fed7d = t332;
    *(uint8_t*)0x7fff001fed7c = t333;
    *(uint8_t*)0x7fff001fed7b = t334;
    *(uint8_t*)0x7fff001fed7a = t335;
    *(uint8_t*)0x7fff001fed79 = t336;
    *(uint64_t*)0x7fff001fed78 = v4133;

    // 0x140ea0e42: mov ecx, edx
    *(bytes<0>*)<sym> = t337;

    // 0x140ea0e4e: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3942;

    // 0x140ea0e56: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4231;

    // 0x140ea0e62: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4248;

    // 0x140ea0e82: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4288;

    // 0x140ea0eaf: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4338;

    // 0x140ea0ed9: mov ecx, edi
    *(bytes<0>*)<sym> = t338;

    // 0x140ea0efa: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4430;

    // 0x140ea0f2b: mov ecx, edx
    *(bytes<0>*)<sym> = t339;

    // 0x140ea0f30: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x140ea0f3a: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x34;
    *(uint8_t*)0x7fff001fed46 = 0xf;
    *(uint8_t*)0x7fff001fed45 = 0xf6;
    *(uint8_t*)0x7fff001fed44 = 0x5d;
    *(uint8_t*)0x7fff001fed43 = 0xf1;
    *(uint8_t*)0x7fff001fed42 = 0x57;
    *(uint8_t*)0x7fff001fed41 = 0x5f;
    *(uint64_t*)0x7fff001fed40 = v4508;

    // 0x140ea0f45: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t340;
    *(uint8_t*)0x7fff001fedce = t341;
    *(uint8_t*)0x7fff001fedcd = t342;
    *(uint8_t*)0x7fff001fedcc = t343;
    *(uint8_t*)0x7fff001fedcb = t344;
    *(uint8_t*)0x7fff001fedca = t345;
    *(uint8_t*)0x7fff001fedc9 = t346;
    *(uint64_t*)0x7fff001fedc8 = v4521;

    // 0x140ea0f4d: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t347;
    *(uint8_t*)0x7fff001fedbe = t348;
    *(uint8_t*)0x7fff001fedbd = t349;
    *(uint8_t*)0x7fff001fedbc = t350;
    *(uint8_t*)0x7fff001fedbb = t351;
    *(uint8_t*)0x7fff001fedba = t352;
    *(uint8_t*)0x7fff001fedb9 = t353;
    *(uint64_t*)0x7fff001fedb8 = v4534;

    // 0x140ea0f5c: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t354;
    *(uint8_t*)0x7fff001fed66 = t355;
    *(uint8_t*)0x7fff001fed65 = t356;
    *(uint8_t*)0x7fff001fed64 = t357;
    *(uint8_t*)0x7fff001fed63 = t358;
    *(uint8_t*)0x7fff001fed62 = t359;
    *(uint8_t*)0x7fff001fed61 = t360;
    *(uint64_t*)0x7fff001fed60 = v4549;

    // 0x140ea0f6a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t361;
    *(uint8_t*)0x7fff001feda6 = t362;
    *(uint8_t*)0x7fff001feda5 = t363;
    *(uint8_t*)0x7fff001feda4 = t364;
    *(uint8_t*)0x7fff001feda3 = t365;
    *(uint8_t*)0x7fff001feda2 = t366;
    *(uint8_t*)0x7fff001feda1 = t367;
    *(uint64_t*)0x7fff001feda0 = v4562;

    // 0x140ea0f78: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4575;

    // 0x140ea0f86: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t368;
    *(uint8_t*)0x7fff001fed56 = t369;
    *(uint8_t*)0x7fff001fed55 = t370;
    *(uint8_t*)0x7fff001fed54 = t371;
    *(uint8_t*)0x7fff001fed53 = t372;
    *(uint8_t*)0x7fff001fed52 = t373;
    *(uint8_t*)0x7fff001fed51 = t374;
    *(uint64_t*)0x7fff001fed50 = v4588;

    // 0x140ea0f94: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4601;

    // 0x140ea0fa2: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t375;
    *(uint8_t*)0x7fff001fedd6 = t376;
    *(uint8_t*)0x7fff001fedd5 = t377;
    *(uint8_t*)0x7fff001fedd4 = t378;
    *(uint8_t*)0x7fff001fedd3 = t379;
    *(uint8_t*)0x7fff001fedd2 = t380;
    *(uint8_t*)0x7fff001fedd1 = t381;
    *(uint64_t*)0x7fff001fedd0 = v4614;

    // 0x140ea0fad: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t382;
    *(uint8_t*)0x7fff001fed4e = t383;
    *(uint8_t*)0x7fff001fed4d = t384;
    *(uint8_t*)0x7fff001fed4c = t385;
    *(uint8_t*)0x7fff001fed4b = t386;
    *(uint8_t*)0x7fff001fed4a = t387;
    *(uint8_t*)0x7fff001fed49 = t388;
    *(uint64_t*)0x7fff001fed48 = v4627;

    // 0x140ea0fc6: mov qword ptr [rcx + rdx], r11
    *(uint8_t*)0x7fff001ff00f = 0x1c;
    *(uint8_t*)0x7fff001ff00e = 0x18;
    *(uint8_t*)0x7fff001ff00d = 0xdc;
    *(uint8_t*)0x7fff001ff00c = 0x85;
    *(uint8_t*)0x7fff001ff00b = 0x17;
    *(uint8_t*)0x7fff001ff00a = 0xcf;
    *(uint8_t*)0x7fff001ff009 = 0x9c;
    *(uint64_t*)0x7fff001ff008 = v4644;

    // 0x140ea0fe3: cmp rdi, rcx
    *(bytes<0>*)<sym> = t389;

    // 0x140ea0fe9: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4699;

    // 0x140ea0ff5: movzx ecx, bl
    *(bytes<0>*)<sym> = t390;
    *(bytes<0>*)<sym> = t391;

    // 0x140ea0ff8: and edx, ecx
    *(bytes<0>*)<sym> = t392;

    // 0x140ea0ffd: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t393;
    *(uint8_t*)0x7fff001fee1e = t394;
    *(uint8_t*)0x7fff001fee1d = t395;
    *(uint8_t*)0x7fff001fee1c = t396;
    *(uint8_t*)0x7fff001fee1b = t397;
    *(uint8_t*)0x7fff001fee1a = t398;
    *(uint8_t*)0x7fff001fee19 = t399;
    *(uint64_t*)0x7fff001fee18 = v4721;

    // 0x140ea1021: mov ecx, edx
    *(bytes<0>*)<sym> = t400;

    // 0x140ea1030: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t401;
    *(uint8_t*)0x7fff001fed86 = t402;
    *(uint8_t*)0x7fff001fed85 = t403;
    *(uint8_t*)0x7fff001fed84 = t404;
    *(uint8_t*)0x7fff001fed83 = t405;
    *(uint8_t*)0x7fff001fed82 = t406;
    *(uint8_t*)0x7fff001fed81 = t407;
    *(uint64_t*)0x7fff001fed80 = v4795;

    // 0x140ea112f: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t408;
    *(uint8_t*)0x7fff001fed2e = t409;
    *(uint8_t*)0x7fff001fed2d = t410;
    *(uint8_t*)0x7fff001fed2c = t411;
    *(uint8_t*)0x7fff001fed2b = t412;
    *(uint8_t*)0x7fff001fed2a = t413;
    *(uint8_t*)0x7fff001fed29 = t414;
    *(uint64_t*)0x7fff001fed28 = v4853;

    // 0x140ea1139: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5109;

    // 0x140ea1157: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v4857;

    // 0x140ea1190: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3b9556347f2e33ea;

    // 0x140ea11a2: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5231;

    // 0x140ea11be: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5254;

    // 0x140ea11f4: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x31;
    *(uint8_t*)0x7fff001fed06 = 0xc2;
    *(uint8_t*)0x7fff001fed05 = 0x23;
    *(uint8_t*)0x7fff001fed04 = 0x14;
    *(uint8_t*)0x7fff001fed03 = 0xe3;
    *(uint8_t*)0x7fff001fed02 = 0xc9;
    *(uint8_t*)0x7fff001fed01 = 0x64;
    *(uint64_t*)0x7fff001fed00 = v5329;

    // 0x140ea1207: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5126;

    // 0x140ea1299: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5246;

    // 0x140ea12e4: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v5615;

    // 0x140ea1316: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5672;

    // 0x140ea1364: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5f76b98db4fff410;

    // 0x140ea13d4: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t415;
    *(uint8_t*)0x7fff001fed8e = t416;
    *(uint8_t*)0x7fff001fed8d = t417;
    *(uint8_t*)0x7fff001fed8c = t418;
    *(uint8_t*)0x7fff001fed8b = t419;
    *(uint8_t*)0x7fff001fed8a = t420;
    *(uint8_t*)0x7fff001fed89 = t421;
    *(uint64_t*)0x7fff001fed88 = v5890;

    // 0x140ea1427: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t422;
    *(uint8_t*)0x7fff001fedd6 = t423;
    *(uint8_t*)0x7fff001fedd5 = t424;
    *(uint8_t*)0x7fff001fedd4 = t425;
    *(uint8_t*)0x7fff001fedd3 = t426;
    *(uint8_t*)0x7fff001fedd2 = t427;
    *(uint8_t*)0x7fff001fedd1 = t428;
    *(uint64_t*)0x7fff001fedd0 = v6001;

    // 0x140ea14d2: mov qword ptr [rdi], r14
    *(uint8_t*)0x7fff001fee47 = t429;
    *(uint8_t*)0x7fff001fee46 = t430;
    *(uint8_t*)0x7fff001fee45 = t431;
    *(uint8_t*)0x7fff001fee44 = t432;
    *(uint8_t*)0x7fff001fee43 = t433;
    *(uint8_t*)0x7fff001fee42 = t434;
    *(uint8_t*)0x7fff001fee41 = t435;
    *(uint64_t*)0x7fff001fee40 = v6009;

    // 0x140ea14d5: mov qword ptr [rdi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t436;
    *(uint8_t*)0x7fff001fee4e = t437;
    *(uint8_t*)0x7fff001fee4d = t438;
    *(uint8_t*)0x7fff001fee4c = t439;
    *(uint8_t*)0x7fff001fee4b = t440;
    *(uint8_t*)0x7fff001fee4a = t441;
    *(uint8_t*)0x7fff001fee49 = t442;
    *(uint64_t*)0x7fff001fee48 = v6191;

    // 0x140ea150c: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5783;

    // 0x140ea1519: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6296;

    // 0x140ea1527: mov qword ptr [rdi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t443;
    *(uint8_t*)0x7fff001fee76 = t444;
    *(uint8_t*)0x7fff001fee75 = t445;
    *(uint8_t*)0x7fff001fee74 = t446;
    *(uint8_t*)0x7fff001fee73 = t447;
    *(uint8_t*)0x7fff001fee72 = t448;
    *(uint8_t*)0x7fff001fee71 = t449;
    *(uint64_t*)0x7fff001fee70 = v6326;

    // 0x140ea155d: mov qword ptr [rdi + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6384;

    // 0x140ea1591: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t450;
    *(uint8_t*)0x7fff001fedce = t451;
    *(uint8_t*)0x7fff001fedcd = t452;
    *(uint8_t*)0x7fff001fedcc = t453;
    *(uint8_t*)0x7fff001fedcb = t454;
    *(uint8_t*)0x7fff001fedca = t455;
    *(uint8_t*)0x7fff001fedc9 = t456;
    *(uint64_t*)0x7fff001fedc8 = v6431;

    // 0x140ea15e1: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xf0;
    *(uint8_t*)0x7fff001fed76 = 0x4f;
    *(uint8_t*)0x7fff001fed75 = 0x9a;
    *(uint8_t*)0x7fff001fed74 = 0x1a;
    *(uint8_t*)0x7fff001fed73 = 0x38;
    *(uint8_t*)0x7fff001fed72 = 0x43;
    *(uint8_t*)0x7fff001fed71 = 0x38;
    *(uint64_t*)0x7fff001fed70 = v6526;

    // 0x140ea15f5: movzx edi, cl
    *(bytes<0>*)<sym> = t457;
    *(bytes<0>*)<sym> = t458;

    // 0x140ea160a: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t459;
    *(uint8_t*)0x7fff001fed9e = t460;
    *(uint8_t*)0x7fff001fed9d = t461;
    *(uint8_t*)0x7fff001fed9c = t462;
    *(uint8_t*)0x7fff001fed9b = t463;
    *(uint8_t*)0x7fff001fed9a = t464;
    *(uint8_t*)0x7fff001fed99 = t465;
    *(uint64_t*)0x7fff001fed98 = v6569;

    // 0x140ea1622: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t466;
    *(uint8_t*)0x7fff001fee2e = t467;
    *(uint8_t*)0x7fff001fee2d = t468;
    *(uint8_t*)0x7fff001fee2c = t469;
    *(uint8_t*)0x7fff001fee2b = t470;
    *(uint8_t*)0x7fff001fee2a = t471;
    *(uint8_t*)0x7fff001fee29 = t472;
    *(uint64_t*)0x7fff001fee28 = v6590;

    // 0x140ea1638: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xba;
    *(uint8_t*)0x7fff001fedf6 = 0xd2;
    *(uint8_t*)0x7fff001fedf5 = 0xe2;
    *(uint8_t*)0x7fff001fedf4 = 0xc3;
    *(uint8_t*)0x7fff001fedf3 = 0x2d;
    *(uint8_t*)0x7fff001fedf2 = 0x1a;
    *(uint8_t*)0x7fff001fedf1 = 0x50;
    *(uint64_t*)0x7fff001fedf0 = v6613;

    // 0x140ea1683: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x1c;
    *(uint8_t*)0x7fff001fed96 = 0x18;
    *(uint8_t*)0x7fff001fed95 = 0xdc;
    *(uint8_t*)0x7fff001fed94 = 0x85;
    *(uint8_t*)0x7fff001fed93 = 0x17;
    *(uint8_t*)0x7fff001fed92 = 0xcf;
    *(uint8_t*)0x7fff001fed91 = 0x9c;
    *(uint64_t*)0x7fff001fed90 = v6683;

    // 0x140ea168e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t473;
    *(uint8_t*)0x7fff001fedfe = t474;
    *(uint8_t*)0x7fff001fedfd = t475;
    *(uint8_t*)0x7fff001fedfc = t476;
    *(uint8_t*)0x7fff001fedfb = t477;
    *(uint8_t*)0x7fff001fedfa = t478;
    *(uint8_t*)0x7fff001fedf9 = t479;
    *(uint64_t*)0x7fff001fedf8 = v6698;

    // 0x140ea16c5: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t480;
    *(uint8_t*)0x7fff001fee26 = t481;
    *(uint8_t*)0x7fff001fee25 = t482;
    *(uint8_t*)0x7fff001fee24 = t483;
    *(uint8_t*)0x7fff001fee23 = t484;
    *(uint8_t*)0x7fff001fee22 = t485;
    *(uint8_t*)0x7fff001fee21 = t486;
    *(uint64_t*)0x7fff001fee20 = v6758;

    // 0x140ea1745: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6878;

    // 0x140ea176b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6929;

    // 0x140ea179a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t487;
    *(uint8_t*)0x7fff001fed86 = t488;
    *(uint8_t*)0x7fff001fed85 = t489;
    *(uint8_t*)0x7fff001fed84 = t490;
    *(uint8_t*)0x7fff001fed83 = t491;
    *(uint8_t*)0x7fff001fed82 = t492;
    *(uint8_t*)0x7fff001fed81 = t493;
    *(uint64_t*)0x7fff001fed80 = v6982;

    // 0x140ea17b5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7015;

    // 0x140ea17d0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7048;

    // 0x140ea181d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7128;

    // 0x140ea1821: or qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t480;
    *(uint8_t*)0x7fff001fee26 = t481;
    *(uint8_t*)0x7fff001fee25 = t482;
    *(uint8_t*)0x7fff001fee24 = t483;
    *(uint8_t*)0x7fff001fee23 = t484;
    *(uint8_t*)0x7fff001fee22 = t485;
    *(uint8_t*)0x7fff001fee21 = t486;
    *(uint64_t*)0x7fff001fee20 = v6758;

    // 0x140ea184c: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7191;

    // 0x140ea1854: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7206;

    // 0x140ea188d: mov qword ptr [r10 + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t494;
    *(uint8_t*)0x7fff001fee96 = t495;
    *(uint8_t*)0x7fff001fee95 = t496;
    *(uint8_t*)0x7fff001fee94 = t497;
    *(uint8_t*)0x7fff001fee93 = t498;
    *(uint8_t*)0x7fff001fee92 = t499;
    *(uint8_t*)0x7fff001fee91 = t500;
    *(uint64_t*)0x7fff001fee90 = v7252;

    // 0x140ea18ca: mov qword ptr [r10 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t501;
    *(uint8_t*)0x7fff001feece = t502;
    *(uint8_t*)0x7fff001feecd = t503;
    *(uint8_t*)0x7fff001feecc = t504;
    *(uint8_t*)0x7fff001feecb = t505;
    *(uint8_t*)0x7fff001feeca = t506;
    *(uint8_t*)0x7fff001feec9 = t507;
    *(uint64_t*)0x7fff001feec8 = v7316;

    // 0x140ea18e9: mov qword ptr [r10 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t508;
    *(uint8_t*)0x7fff001fef2e = t509;
    *(uint8_t*)0x7fff001fef2d = t510;
    *(uint8_t*)0x7fff001fef2c = t511;
    *(uint8_t*)0x7fff001fef2b = t512;
    *(uint8_t*)0x7fff001fef2a = t513;
    *(uint8_t*)0x7fff001fef29 = t514;
    *(uint64_t*)0x7fff001fef28 = v7353;

    // 0x140ea1955: mov qword ptr [r10 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t515;
    *(uint8_t*)0x7fff001fef36 = t516;
    *(uint8_t*)0x7fff001fef35 = t517;
    *(uint8_t*)0x7fff001fef34 = t518;
    *(uint8_t*)0x7fff001fef33 = t519;
    *(uint8_t*)0x7fff001fef32 = t520;
    *(uint8_t*)0x7fff001fef31 = t521;
    *(uint64_t*)0x7fff001fef30 = v7488;

    // 0x140ea1983: mov qword ptr [r10 + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7525;

    // 0x140ea1997: mov qword ptr [r10 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t522;
    *(uint8_t*)0x7fff001fef66 = t523;
    *(uint8_t*)0x7fff001fef65 = t524;
    *(uint8_t*)0x7fff001fef64 = t525;
    *(uint8_t*)0x7fff001fef63 = t526;
    *(uint8_t*)0x7fff001fef62 = t527;
    *(uint8_t*)0x7fff001fef61 = t528;
    *(uint64_t*)0x7fff001fef60 = v7550;

    // 0x140ea19c1: mov qword ptr [r10 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7585;

    // 0x140ea19cf: mov qword ptr [r10 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t529;
    *(uint8_t*)0x7fff001fef96 = t530;
    *(uint8_t*)0x7fff001fef95 = t531;
    *(uint8_t*)0x7fff001fef94 = t532;
    *(uint8_t*)0x7fff001fef93 = t533;
    *(uint8_t*)0x7fff001fef92 = t534;
    *(uint8_t*)0x7fff001fef91 = t535;
    *(uint64_t*)0x7fff001fef90 = v7600;

    // 0x140ea1a10: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t536;
    *(uint8_t*)0x7fff001fefb6 = t537;
    *(uint8_t*)0x7fff001fefb5 = t538;
    *(uint8_t*)0x7fff001fefb4 = t539;
    *(uint8_t*)0x7fff001fefb3 = t540;
    *(uint8_t*)0x7fff001fefb2 = t541;
    *(uint8_t*)0x7fff001fefb1 = t542;
    *(uint64_t*)0x7fff001fefb0 = v7679;

    // 0x140ea1a3a: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t543;
    *(uint8_t*)0x7fff001fefde = t544;
    *(uint8_t*)0x7fff001fefdd = t545;
    *(uint8_t*)0x7fff001fefdc = t546;
    *(uint8_t*)0x7fff001fefdb = t547;
    *(uint8_t*)0x7fff001fefda = t548;
    *(uint8_t*)0x7fff001fefd9 = t549;
    *(uint64_t*)0x7fff001fefd8 = v7732;

    // 0x1404273e8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x73;
    *(uint64_t*)0x7fff001fee38 = 0x1404273ed;

    // 0x1404273f5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x73;
    *(uint64_t*)0x7fff001feff8 = 0x1404273f9;

    // 0x1c18dc8517cf9ceb: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t550;
    *(uint8_t*)0x1c18dc8517cf9ceb = t550;

    // 0x1c18dc8517cf9ced: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t551;
    *(uint8_t*)0x1c18dc8517cf9ceb = t551;

    // 0x1c18dc8517cf9cef: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t552;
    *(uint8_t*)0x1c18dc8517cf9ceb = t552;

    // 0x1c18dc8517cf9cf1: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t553;
    *(uint8_t*)0x1c18dc8517cf9ceb = t553;

    // 0x1c18dc8517cf9cf3: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t554;
    *(uint8_t*)0x1c18dc8517cf9ceb = t554;

    // 0x1c18dc8517cf9cf5: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t555;
    *(uint8_t*)0x1c18dc8517cf9ceb = t555;

    // 0x1c18dc8517cf9cf7: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t556;
    *(uint8_t*)0x1c18dc8517cf9ceb = t556;

    // 0x1c18dc8517cf9cf9: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t557;
    *(uint8_t*)0x1c18dc8517cf9ceb = t557;

    // 0x1c18dc8517cf9cfb: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t558;
    *(uint8_t*)0x1c18dc8517cf9ceb = t558;

    // 0x1c18dc8517cf9cfd: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t559;
    *(uint8_t*)0x1c18dc8517cf9ceb = t559;

    // 0x1c18dc8517cf9cff: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t560;
    *(uint8_t*)0x1c18dc8517cf9ceb = t560;

    // 0x1c18dc8517cf9d01: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t561;
    *(uint8_t*)0x1c18dc8517cf9ceb = t561;

    // 0x1c18dc8517cf9d03: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t562;
    *(uint8_t*)0x1c18dc8517cf9ceb = t562;

    // 0x1c18dc8517cf9d05: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t563;
    *(uint8_t*)0x1c18dc8517cf9ceb = t563;

    // 0x1c18dc8517cf9d07: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t564;
    *(uint8_t*)0x1c18dc8517cf9ceb = t564;

    // 0x1c18dc8517cf9d09: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t565;
    *(uint8_t*)0x1c18dc8517cf9ceb = t565;

    // 0x1c18dc8517cf9d0b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t566;
    *(uint8_t*)0x1c18dc8517cf9ceb = t566;

    // 0x1c18dc8517cf9d0d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t567;
    *(uint8_t*)0x1c18dc8517cf9ceb = t567;

    // 0x1c18dc8517cf9d0f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t568;
    *(uint8_t*)0x1c18dc8517cf9ceb = t568;

    // 0x1c18dc8517cf9d11: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t569;
    *(uint8_t*)0x1c18dc8517cf9ceb = t569;

    // 0x1c18dc8517cf9d13: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t570;
    *(uint8_t*)0x1c18dc8517cf9ceb = t570;

    // 0x1c18dc8517cf9d15: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t571;
    *(uint8_t*)0x1c18dc8517cf9ceb = t571;

    // 0x1c18dc8517cf9d17: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t572;
    *(uint8_t*)0x1c18dc8517cf9ceb = t572;

    // 0x1c18dc8517cf9d19: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t573;
    *(uint8_t*)0x1c18dc8517cf9ceb = t573;

    // 0x1c18dc8517cf9d1b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t574;
    *(uint8_t*)0x1c18dc8517cf9ceb = t574;

    // 0x1c18dc8517cf9d1d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t575;
    *(uint8_t*)0x1c18dc8517cf9ceb = t575;

    // 0x1c18dc8517cf9d1f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t576;
    *(uint8_t*)0x1c18dc8517cf9ceb = t576;

    // 0x1c18dc8517cf9d21: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t577;
    *(uint8_t*)0x1c18dc8517cf9ceb = t577;

    // 0x1c18dc8517cf9d23: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t578;
    *(uint8_t*)0x1c18dc8517cf9ceb = t578;

    // 0x1c18dc8517cf9d25: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t579;
    *(uint8_t*)0x1c18dc8517cf9ceb = t579;

    // 0x1c18dc8517cf9d27: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t580;
    *(uint8_t*)0x1c18dc8517cf9ceb = t580;

    // 0x1c18dc8517cf9d29: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t581;
    *(uint8_t*)0x1c18dc8517cf9ceb = t581;

    // 0x1c18dc8517cf9d2b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t582;
    *(uint8_t*)0x1c18dc8517cf9ceb = t582;

    // 0x1c18dc8517cf9d2d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t583;
    *(uint8_t*)0x1c18dc8517cf9ceb = t583;

    // 0x1c18dc8517cf9d2f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t584;
    *(uint8_t*)0x1c18dc8517cf9ceb = t584;

    // 0x1c18dc8517cf9d31: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t585;
    *(uint8_t*)0x1c18dc8517cf9ceb = t585;

    // 0x1c18dc8517cf9d33: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t586;
    *(uint8_t*)0x1c18dc8517cf9ceb = t586;

    // 0x1c18dc8517cf9d35: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t587;
    *(uint8_t*)0x1c18dc8517cf9ceb = t587;

    // 0x1c18dc8517cf9d37: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t588;
    *(uint8_t*)0x1c18dc8517cf9ceb = t588;

    // 0x1c18dc8517cf9d39: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t589;
    *(uint8_t*)0x1c18dc8517cf9ceb = t589;

    // 0x1c18dc8517cf9d3b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t590;
    *(uint8_t*)0x1c18dc8517cf9ceb = t590;

    // 0x1c18dc8517cf9d3d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t591;
    *(uint8_t*)0x1c18dc8517cf9ceb = t591;

    // 0x1c18dc8517cf9d3f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t592;
    *(uint8_t*)0x1c18dc8517cf9ceb = t592;
```
