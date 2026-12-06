# Devirtualized pseudocode — chain bdll_1803d2315

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d2315` |
| seed | `0xa3baca1178e165` |
| insns_emulated | `4000` |
| expected_insns | `2867` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x55ebce6617155b2c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1316 |
| raw mem_writes | 7296 |
| stmts after lifting | 3854 |
| constant-only writes before fold | 2178 |
| constant-only writes after fold  | 2178 |
| byte-stores coalesced | 264 |
| stmts killed by DCE | 1599 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0x7230bac99d687a94
   rcx = 0x0
   rdx = 0x0
   r12 = 0xd816cf4b70e404f3
   r13 = 0x0
   rsp = 0x7fff001feef8
   rip = 0x55ebce6617155b2e
```

## CSE common sub-expressions

```
    t1 = (v3200 + v3372)
    t2 = (v3202 + v3430)
    t3 = zext<?>(v3580)
    t4 = zext<?>(v3585)
    t5 = (v3593 >> 0x1a)
    t6 = concat(0x0, ((v3611 == 1) ? 0x1 : 0x0))
    t7 = zext<?>(v3619)
    t8 = (v3628 << 0x1a)
    t9 = (v3586 | v3630)
   t10 = (v3644 >> 0x34)
   t11 = concat(0x0, ((v3676 == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3680)
   t13 = zext<?>(v3688)
   t14 = (v3689 << 0x34)
   t15 = (v3637 & v3704)
   t16 = (v3706 | v3697)
   t17 = (v3729 - v3713)
   t18 = (v4270 ^ v4266)
   t19 = (v4272 * v4266)
   t20 = (v4283 >> 0x3c)
   t21 = (v4292 >> 0x20)
   t22 = (v4294 >> (zext<64>(extract<7:0>(v4285)) & 0x3f))
   t23 = (v4308 ^ v4312)
   t24 = (v4314 * v4312)
   t25 = (v4325 >> 0x3c)
   t26 = (v4334 >> 0x20)
   t27 = (v4336 >> (zext<64>(extract<7:0>(v4327)) & 0x3f))
   t28 = (v4301 ^ v4279)
   t29 = (v4350 * v4266)
   t30 = (v4343 ^ v4321)
   t31 = (v4361 * v4312)
   t32 = (v4368 ^ v4357)
   t33 = (v4379 ^ v4372)
   t34 = (v4388 ^ v4390)
   t35 = (v4392 * v4390)
   t36 = (v4403 >> 0x3c)
   t37 = (v4412 >> 0x20)
   t38 = (v4414 >> (zext<64>(extract<7:0>(v4405)) & 0x3f))
   t39 = (v4421 ^ v4399)
   t40 = (v4428 * v4390)
   t41 = (v4435 ^ v4357)
   t42 = (v4446 ^ v4439)
   t43 = (v4448 | v4381)
   t44 = concat(0x0, ((v4471 == 1) ? 0x1 : 0x0))
   t45 = (v4486 ^ v4488)
   t46 = (v4490 * v4488)
   t47 = (v4501 >> 0x3c)
   t48 = (v4510 >> 0x20)
   t49 = (v4512 >> (zext<64>(extract<7:0>(v4503)) & 0x3f))
   t50 = (v4519 ^ v4497)
   t51 = (v4526 * v4488)
   t52 = (v4533 ^ v4357)
   t53 = (v4544 ^ v4537)
   t54 = concat(0x0, ((v4551 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4568)
   t56 = (v4589 ^ v4591)
   t57 = (v4593 * v4591)
   t58 = (v4604 >> 0x3c)
   t59 = (v4613 >> 0x20)
   t60 = (v4615 >> (zext<64>(extract<7:0>(v4606)) & 0x3f))
   t61 = (v4622 ^ v4600)
   t62 = (v4629 * v4591)
   t63 = (v4636 ^ v4357)
   t64 = (v4640 - v4455)
   t65 = (v4655 + v4647)
   t66 = (v4657 * v4576)
   t67 = (v4665 + v4455)
   t68 = (v4873 - v4669)
   t69 = (v5081 - v4669)
   t70 = (v5088 - v4900)
   t71 = (v5146 + v5096)
   t72 = (v5486 - v4669)
   t73 = (v5488 - v4900)
   t74 = (v5507 - v5303)
   t75 = (v5523 + v5515)
   t76 = (v4900 + v5303)
   t77 = (v5537 + v4669)
   t78 = (v5553 ^ v5549)
   t79 = (v5555 * v5549)
   t80 = (v5566 >> 0x3c)
   t81 = (v5575 >> 0x20)
   t82 = (v5577 >> (zext<64>(extract<7:0>(v5568)) & 0x3f))
   t83 = (v5591 - v5541)
   t84 = (v5584 ^ v5562)
   t85 = (v5601 * v5549)
   t86 = (v5614 ^ v5612)
   t87 = (v5616 * v5612)
   t88 = (v5627 >> 0x3c)
   t89 = (v5636 >> 0x20)
   t90 = (v5638 >> (zext<64>(extract<7:0>(v5629)) & 0x3f))
   t91 = (v5645 ^ v5623)
   t92 = (v5652 * v5612)
   t93 = (v5659 ^ v5608)
   t94 = (v5672 ^ v5670)
   t95 = (v5674 * v5670)
   t96 = (v5685 >> 0x3c)
   t97 = (v5694 >> 0x20)
   t98 = (v5696 >> (zext<64>(extract<7:0>(v5687)) & 0x3f))
   t99 = (v5710 ^ v5663)
  t100 = (v5703 ^ v5681)
  t101 = (v5719 * v5670)
  t102 = (v5726 ^ v5608)
  t103 = (v5737 ^ v5730)
  t104 = (v5739 | v5712)
  t105 = concat(0x0, ((v5781 == 1) ? 0x1 : 0x0))
  t106 = (v5787 ^ v5785)
  t107 = (v5789 * v5785)
  t108 = (v5800 >> 0x3c)
  t109 = (v5809 >> 0x20)
  t110 = (v5811 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
  t111 = (v5818 ^ v5796)
  t112 = (v5832 * v5785)
  t113 = (v5839 ^ v5608)
  t114 = concat(0x0, ((v5865 == 1) ? 0x1 : 0x0))
  t115 = (v5551 ^ v5871)
  t116 = (v5873 * v5871)
  t117 = (v5884 >> 0x3c)
  t118 = (v5893 >> 0x20)
  t119 = (v5895 >> (zext<64>(extract<7:0>(v5886)) & 0x3f))
  t120 = (v5902 ^ v5880)
  t121 = (v5929 * v5871)
  t122 = (v5936 ^ v5608)
  t123 = (v5958 - v4669)
  t124 = (v5960 - v4900)
  t125 = (v5968 - v5303)
  t126 = (v6000 + v5992)
  t127 = (v4669 + v3057)
  t128 = (v6010 + v5537)
  t129 = (v6076 ^ v3109)
  t130 = (v6091 - v6084)
  t131 = (v6108 | v4466)
  t132 = concat(0x0, ((v6115 == 0) ? 0x1 : 0x0))
  t133 = zext<?>(v6251)
  t134 = (v6252 | v4883)
  t135 = (v6266 * v6093)
  t136 = (v6084 + v6279)
  t137 = (v6500 - v6283)
  t138 = (v6279 + v6525)
  t139 = (v6093 - v6529)
  t140 = (v6551 - v6283)
  t141 = (v6561 - v6525)
  t142 = (v6525 + v6283)
  t143 = (v6627 + v6625)
  t144 = (v6637 * v6629)
  t145 = (v6665 - v6639)
  t146 = (v6675 + v6667)
  t147 = (v6677 + v6645)
  t148 = (v6629 - v6639)
  t149 = (v6724 - v6720)
  t150 = (v6746 & v6744)
  t151 = (v6710 & v6744)
  t152 = (v6762 >> 0x28)
  t153 = zext<?>(v6782)
  t154 = zext<?>(v6798)
  t155 = zext<?>(v6822)
  t156 = (v6823 << 0x28)
  t157 = (v6856 + v6838)
  t158 = (v6858 - v6720)
  t159 = (v6874 + v6882)
  t160 = (v6894 + v6639)
  t161 = (v6902 + v6720)
  t162 = (v6926 + v6918)
  t163 = zext<?>(v6982)
  t164 = zext<?>(v6990)
  t165 = zext<?>(v6999)
  t166 = zext<?>(v7004)
  t167 = (v7013 >> 0x19)
  t168 = zext<?>(v7031)
  t169 = (v7041 + v7039)
  t170 = (v7062 * v7043)
  t171 = zext<?>(v7090)
  t172 = zext<?>(v7098)
  t173 = (v7108 >> 0x1a)
  t174 = zext<?>(v7135)
  t175 = concat(0x0, (((~(v7153) & ~(v7157)) == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, (((~(v7170) & ~(v7174)) == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v7178)
  t178 = zext<?>(v7189)
  t179 = zext<?>(v7198)
  t180 = (v7199 << 0x1a)
  t181 = (v7099 | v7209)
  t182 = (v6980 >> 0x33)
  t183 = zext<?>(v7241)
  t184 = zext<?>(v7249)
  t185 = zext<?>(v7257)
  t186 = (v7223 >> 0x34)
  t187 = concat(0x0, (((~(v7288) & ~(v7292)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v7296)
  t189 = concat(0x0, ((v7317 == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v7321)
  t191 = zext<?>(v7329)
  t192 = concat(0x0, (((~(v7346) & ~(v7350)) == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v7364)
  t194 = zext<?>(v7373)
  t195 = concat(0x0, ((v7394 == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v7398)
  t197 = zext<?>(v7406)
  t198 = zext<?>(v7414)
  t199 = zext<?>(v7423)
  t200 = zext<?>(v7432)
  t201 = zext<?>(v7441)
  t202 = (v7216 & v7450)
  t203 = (v7470 - v7480)
  t204 = (v7482 + v7452)
  t205 = (v7490 + v7498)
  t206 = (v7442 << 0x34)
  t207 = (v7500 + v7508)
  t208 = (v7527 - v7480)
  t209 = (v7529 - v7523)
  t210 = (v7472 - v7480)
  t211 = (v7549 - v7523)
  t212 = (v7575 + v7565)
  t213 = (v7589 + v7480)
  t214 = (v7597 + v7523)
  t215 = (v7621 + v7613)
  t216 = zext<?>(v7645)
  t217 = (v7646 - v7648)
  t218 = (v7681 - v7683)
  t219 = (v7709 + v7683)
  t220 = (0x36dd7 + (v7896 + v7898))
  t221 = (v8350 & 0xffffffffffffff00)
  t222 = (v8359 | v8352)
  t223 = (v8385 | v8352)
  t224 = (v8394 * v8361)
  t225 = (v8400 * v8361)
  t226 = (v8387 + v8402)
  t227 = (v8417 * v8410)
  t228 = (v8483 * v8408)
  t229 = (v8477 - v8491)
  t230 = (v8507 + v8499)
  t231 = (v8499 - v8517)
  t232 = (v8529 + v8521)
  t233 = (v8521 - v8541)
  t234 = (v8545 + v8553)
  t235 = (v8396 + v8425)
  t236 = (v8402 - v8425)
  t237 = (v8583 + v8591)
  t238 = (v8599 * v8591)
  t239 = (v8601 + v8583)
  t240 = (v8575 + v8595)
  t241 = (v8605 - v8595)
  t242 = (v8654 - v8447)
  t243 = (v8672 + v8664)
  t244 = (v8747 + v8739)
  t245 = (v8761 + v8769)
  t246 = (v8783 + v8491)
  t247 = (v8791 + v8517)
  t248 = (v8799 + v8541)
  t249 = (v8839 + v8831)
  t250 = (v8841 + v7900)
  t251 = zext<?>(v9663)
  t252 = zext<?>(v9778)
  t253 = zext<?>(v9931)
  t254 = zext<?>(v10008)
  t255 = zext<?>(v10085)
  t256 = zext<?>(v10124)
  t257 = zext<?>(v10201)
  t258 = zext<?>(v10316)
  t259 = zext<?>(v10393)
  t260 = zext<?>(v10546)
  t261 = zext<?>(v10648)
  t262 = (v10805 ^ v10651)
  t263 = (v10838 ^ v10651)
  t264 = (v10858 ^ v10651)
  t265 = (v10889 ^ v10651)
  t266 = (v11118 * v11116)
  t267 = (v11124 >> 0x20)
  t268 = (v11133 >> 0x3c)
  t269 = (v11126 >> (zext<64>(extract<7:0>(v11135)) & 0x3f))
  t270 = (v11142 ^ v11120)
  t271 = (v11149 * v11116)
  t272 = (v11156 ^ v11114)
  t273 = (v11167 * v11160)
  t274 = -(v11169)
  t275 = (v11185 * v11160)
  t276 = -(v11187)
  t277 = (v11203 * v11160)
  t278 = -(v11205)
  t279 = (v11221 * v11160)
  t280 = -(v11223)
  t281 = (v11239 * v11160)
  t282 = (v11245 ^ v11114)
  t283 = (v11247 ^ v11241)
  t284 = (v11261 * v11160)
  t285 = (v11267 - v11263)
  t286 = extract<63:56>(v2059)
  t287 = extract<55:48>(v2059)
  t288 = extract<47:40>(v2059)
  t289 = extract<39:32>(v2059)
  t290 = extract<31:24>(v2059)
  t291 = extract<23:16>(v2059)
  t292 = extract<15:8>(v2059)
  t293 = extract<63:56>(v2050)
  t294 = extract<55:48>(v2050)
  t295 = extract<47:40>(v2050)
  t296 = extract<39:32>(v2050)
  t297 = extract<31:24>(v2050)
  t298 = extract<23:16>(v2050)
  t299 = extract<15:8>(v2050)
  t300 = extract<63:56>(v2056)
  t301 = extract<55:48>(v2056)
  t302 = extract<47:40>(v2056)
  t303 = extract<39:32>(v2056)
  t304 = extract<31:24>(v2056)
  t305 = extract<23:16>(v2056)
  t306 = extract<15:8>(v2056)
  t307 = extract<63:56>(v2048)
  t308 = extract<55:48>(v2048)
  t309 = extract<47:40>(v2048)
  t310 = extract<39:32>(v2048)
  t311 = extract<31:24>(v2048)
  t312 = extract<23:16>(v2048)
  t313 = extract<15:8>(v2048)
  t314 = extract<63:56>(v2049)
  t315 = extract<55:48>(v2049)
  t316 = extract<47:40>(v2049)
  t317 = extract<39:32>(v2049)
  t318 = extract<31:24>(v2049)
  t319 = extract<23:16>(v2049)
  t320 = extract<15:8>(v2049)
  t321 = extract<63:56>(v2055)
  t322 = extract<55:48>(v2055)
  t323 = extract<47:40>(v2055)
  t324 = extract<39:32>(v2055)
  t325 = extract<31:24>(v2055)
  t326 = extract<23:16>(v2055)
  t327 = extract<15:8>(v2055)
  t328 = extract<63:56>(v2054)
  t329 = extract<55:48>(v2054)
  t330 = extract<47:40>(v2054)
  t331 = extract<39:32>(v2054)
  t332 = extract<31:24>(v2054)
  t333 = extract<23:16>(v2054)
  t334 = extract<15:8>(v2054)
  t335 = extract<63:56>(v2051)
  t336 = extract<55:48>(v2051)
  t337 = extract<47:40>(v2051)
  t338 = extract<39:32>(v2051)
  t339 = extract<31:24>(v2051)
  t340 = extract<23:16>(v2051)
  t341 = extract<15:8>(v2051)
  t342 = extract<63:56>(v2247)
  t343 = extract<55:48>(v2247)
  t344 = extract<47:40>(v2247)
  t345 = extract<39:32>(v2247)
  t346 = extract<31:24>(v2247)
  t347 = extract<23:16>(v2247)
  t348 = extract<15:8>(v2247)
  t349 = extract<63:56>(v2058)
  t350 = extract<55:48>(v2058)
  t351 = extract<47:40>(v2058)
  t352 = extract<39:32>(v2058)
  t353 = extract<31:24>(v2058)
  t354 = extract<23:16>(v2058)
  t355 = extract<15:8>(v2058)
  t356 = extract<63:56>(v2053)
  t357 = extract<55:48>(v2053)
  t358 = extract<47:40>(v2053)
  t359 = extract<39:32>(v2053)
  t360 = extract<31:24>(v2053)
  t361 = extract<23:16>(v2053)
  t362 = extract<15:8>(v2053)
  t363 = extract<63:56>(v2057)
  t364 = extract<55:48>(v2057)
  t365 = extract<47:40>(v2057)
  t366 = extract<39:32>(v2057)
  t367 = extract<31:24>(v2057)
  t368 = extract<23:16>(v2057)
  t369 = extract<15:8>(v2057)
  t370 = extract<63:56>(v3070)
  t371 = extract<55:48>(v3070)
  t372 = extract<47:40>(v3070)
  t373 = extract<39:32>(v3070)
  t374 = extract<31:24>(v3070)
  t375 = extract<23:16>(v3070)
  t376 = extract<15:8>(v3070)
  t377 = extract<63:56>(v3083)
  t378 = extract<55:48>(v3083)
  t379 = extract<47:40>(v3083)
  t380 = extract<39:32>(v3083)
  t381 = extract<31:24>(v3083)
  t382 = extract<23:16>(v3083)
  t383 = extract<15:8>(v3083)
  t384 = extract<63:56>(v3109)
  t385 = extract<55:48>(v3109)
  t386 = extract<47:40>(v3109)
  t387 = extract<39:32>(v3109)
  t388 = extract<31:24>(v3109)
  t389 = extract<23:16>(v3109)
  t390 = extract<15:8>(v3109)
  t391 = extract<63:56>(v3122)
  t392 = extract<55:48>(v3122)
  t393 = extract<47:40>(v3122)
  t394 = extract<39:32>(v3122)
  t395 = extract<31:24>(v3122)
  t396 = extract<23:16>(v3122)
  t397 = extract<15:8>(v3122)
  t398 = extract<63:56>(v3135)
  t399 = extract<55:48>(v3135)
  t400 = extract<47:40>(v3135)
  t401 = extract<39:32>(v3135)
  t402 = extract<31:24>(v3135)
  t403 = extract<23:16>(v3135)
  t404 = extract<15:8>(v3135)
  t405 = extract<63:56>(v3148)
  t406 = extract<55:48>(v3148)
  t407 = extract<47:40>(v3148)
  t408 = extract<39:32>(v3148)
  t409 = extract<31:24>(v3148)
  t410 = extract<23:16>(v3148)
  t411 = extract<15:8>(v3148)
  t412 = extract<63:56>(v3161)
  t413 = extract<55:48>(v3161)
  t414 = extract<47:40>(v3161)
  t415 = extract<39:32>(v3161)
  t416 = extract<31:24>(v3161)
  t417 = extract<23:16>(v3161)
  t418 = extract<15:8>(v3161)
  t419 = extract<63:56>(v3187)
  t420 = extract<55:48>(v3187)
  t421 = extract<47:40>(v3187)
  t422 = extract<39:32>(v3187)
  t423 = extract<31:24>(v3187)
  t424 = extract<23:16>(v3187)
  t425 = extract<15:8>(v3187)
  t426 = extract<63:56>(v3391)
  t427 = extract<55:48>(v3391)
  t428 = extract<47:40>(v3391)
  t429 = extract<39:32>(v3391)
  t430 = extract<31:24>(v3391)
  t431 = extract<23:16>(v3391)
  t432 = extract<15:8>(v3391)
  t433 = extract<63:56>(v3449)
  t434 = extract<55:48>(v3449)
  t435 = extract<47:40>(v3449)
  t436 = extract<39:32>(v3449)
  t437 = extract<31:24>(v3449)
  t438 = extract<23:16>(v3449)
  t439 = extract<15:8>(v3449)
  t440 = extract<31:0>((0x34 + v3578))
  t441 = (v3580 & 0x3ffffff)
  t442 = (v3585 - 0x34)
  t443 = (extract<31:0>(v3595) + extract<31:0>(v3617))
  t444 = (v3619 & 0x3ffffff)
  t445 = (extract<31:0>(v3678) & extract<31:0>(v3617))
  t446 = (v3680 + extract<31:0>(v3646))
  t447 = extract<63:56>(v4466)
  t448 = extract<55:48>(v4466)
  t449 = extract<47:40>(v4466)
  t450 = extract<39:32>(v4466)
  t451 = extract<31:24>(v4466)
  t452 = extract<23:16>(v4466)
  t453 = extract<15:8>(v4466)
  t454 = extract<63:56>(v4546)
  t455 = extract<55:48>(v4546)
  t456 = extract<47:40>(v4546)
  t457 = extract<39:32>(v4546)
  t458 = extract<31:24>(v4546)
  t459 = extract<23:16>(v4546)
  t460 = extract<15:8>(v4546)
  t461 = (extract<31:0>(v4566) & extract<31:0>(v4484))
  t462 = extract<63:56>(v4569)
  t463 = extract<55:48>(v4569)
  t464 = extract<47:40>(v4569)
  t465 = extract<39:32>(v4569)
  t466 = extract<31:24>(v4568)
  t467 = extract<23:16>(v4568)
  t468 = extract<15:8>(v4568)
  t469 = extract<63:56>(v4900)
  t470 = extract<55:48>(v4900)
  t471 = extract<47:40>(v4900)
  t472 = extract<39:32>(v4900)
  t473 = extract<31:24>(v4900)
  t474 = extract<23:16>(v4900)
  t475 = extract<15:8>(v4900)
  t476 = (v5843 - v5850)
  t477 = extract<63:56>(v5940)
  t478 = extract<55:48>(v5940)
  t479 = extract<47:40>(v5940)
  t480 = extract<39:32>(v5940)
  t481 = extract<31:24>(v5940)
  t482 = extract<23:16>(v5940)
  t483 = extract<15:8>(v5940)
  t484 = extract<63:56>(v6046)
  t485 = extract<55:48>(v6046)
  t486 = extract<47:40>(v6046)
  t487 = extract<39:32>(v6046)
  t488 = extract<31:24>(v6046)
  t489 = extract<23:16>(v6046)
  t490 = extract<15:8>(v6046)
  t491 = (extract<31:0>(v6117) & 0x1)
  t492 = extract<63:56>(v6259)
  t493 = extract<55:48>(v6259)
  t494 = extract<47:40>(v6259)
  t495 = extract<39:32>(v6259)
  t496 = extract<31:24>(v6259)
  t497 = extract<23:16>(v6259)
  t498 = extract<15:8>(v6259)
  t499 = extract<31:0>(v6764)
  t500 = (v6755 - v6748)
  t501 = (extract<31:0>(v6764) + zext<?>(v6792))
  t502 = (v6798 - (v6782 + zext<?>(v6816)))
  t503 = extract<63:56>(v6838)
  t504 = extract<55:48>(v6838)
  t505 = extract<47:40>(v6838)
  t506 = extract<39:32>(v6838)
  t507 = extract<31:24>(v6838)
  t508 = extract<23:16>(v6838)
  t509 = extract<15:8>(v6838)
  t510 = extract<63:56>(v6940)
  t511 = extract<55:48>(v6940)
  t512 = extract<47:40>(v6940)
  t513 = extract<39:32>(v6940)
  t514 = extract<31:24>(v6940)
  t515 = extract<23:16>(v6940)
  t516 = extract<15:8>(v6940)
  t517 = (0xc72cb53 & extract<31:0>(v6980))
  t518 = (v6982 + v6982)
  t519 = extract<31:0>((v6970 + v6980))
  t520 = (v6999 - v6990)
  t521 = (extract<31:0>(v7015) & 0x36a0db06)
  t522 = extract<63:56>(v7043)
  t523 = extract<55:48>(v7043)
  t524 = extract<47:40>(v7043)
  t525 = extract<39:32>(v7043)
  t526 = extract<31:24>(v7043)
  t527 = extract<23:16>(v7043)
  t528 = extract<15:8>(v7043)
  t529 = extract<63:56>(v7064)
  t530 = extract<55:48>(v7064)
  t531 = extract<47:40>(v7064)
  t532 = extract<39:32>(v7064)
  t533 = extract<31:24>(v7064)
  t534 = extract<23:16>(v7064)
  t535 = extract<15:8>(v7064)
  t536 = (v6999 & 0x3ffffff)
  t537 = (v7004 & 0x3ffffff)
  t538 = (0x9b506d83 + extract<31:0>(v7110))
  t539 = (0x72cb53 - v7090)
  t540 = (v7098 - v7090)
  t541 = (v7135 + extract<31:0>(v7159))
  t542 = (v7178 - v7031)
  t543 = (v7189 - extract<31:0>(v7176))
  t544 = (extract<31:0>(v7225) & 0x1ecd)
  t545 = (v7178 & 0x3ffffff)
  t546 = (v7198 & 0x3ffffff)
  t547 = (0x3506d83 - v7249)
  t548 = (extract<31:0>(v7110) + extract<31:0>(v7159))
  t549 = (v7296 & 0x3ffffff)
  t550 = (extract<31:0>(v7319) & extract<31:0>(v7159))
  t551 = (v7321 | extract<31:0>(v7294))
  t552 = (v7257 - v7249)
  t553 = (v7031 + extract<31:0>(v7176))
  t554 = -(v7364)
  t555 = (v7373 & 0x3ffffff)
  t556 = (extract<31:0>(v7396) & extract<31:0>(v7176))
  t557 = (v7398 | extract<31:0>(v7352))
  t558 = (v7406 + v7241)
  t559 = (0xf66 + extract<31:0>(v7265))
  t560 = (v7423 + v7329)
  t561 = (v7432 - v7414)
  t562 = extract<31:0>(v3070)
  t563 = extract<63:56>(v7900)
  t564 = extract<55:48>(v7900)
  t565 = extract<47:40>(v7900)
  t566 = extract<39:32>(v7900)
  t567 = extract<31:24>(v7900)
  t568 = extract<23:16>(v7900)
  t569 = extract<15:8>(v7900)
  t570 = extract<63:56>(v6617)
  t571 = extract<55:48>(v6617)
  t572 = extract<47:40>(v6617)
  t573 = extract<39:32>(v6617)
  t574 = extract<31:24>(v6617)
  t575 = extract<23:16>(v6617)
  t576 = extract<15:8>(v6617)
  t577 = extract<63:56>(v7937)
  t578 = extract<55:48>(v7937)
  t579 = extract<47:40>(v7937)
  t580 = extract<39:32>(v7937)
  t581 = extract<31:24>(v7937)
  t582 = extract<23:16>(v7937)
  t583 = extract<15:8>(v7937)
  t584 = extract<63:56>(v7637)
  t585 = extract<55:48>(v7637)
  t586 = extract<47:40>(v7637)
  t587 = extract<39:32>(v7637)
  t588 = extract<31:24>(v7637)
  t589 = extract<23:16>(v7637)
  t590 = extract<15:8>(v7637)
  t591 = extract<63:56>(v7662)
  t592 = extract<55:48>(v7662)
  t593 = extract<47:40>(v7662)
  t594 = extract<39:32>(v7662)
  t595 = extract<31:24>(v7662)
  t596 = extract<23:16>(v7662)
  t597 = extract<15:8>(v7662)
  t598 = extract<63:56>(v7713)
  t599 = extract<55:48>(v7713)
  t600 = extract<47:40>(v7713)
  t601 = extract<39:32>(v7713)
  t602 = extract<31:24>(v7713)
  t603 = extract<23:16>(v7713)
  t604 = extract<15:8>(v7713)
  t605 = extract<63:56>(v8633)
  t606 = extract<55:48>(v8633)
  t607 = extract<47:40>(v8633)
  t608 = extract<39:32>(v8633)
  t609 = extract<31:24>(v8633)
  t610 = extract<23:16>(v8633)
  t611 = extract<15:8>(v8633)
  t612 = extract<63:56>(v8883)
  t613 = extract<55:48>(v8883)
  t614 = extract<47:40>(v8883)
  t615 = extract<39:32>(v8883)
  t616 = extract<31:24>(v8883)
  t617 = extract<23:16>(v8883)
  t618 = extract<15:8>(v8883)
  t619 = extract<63:56>(v8889)
  t620 = extract<55:48>(v8889)
  t621 = extract<47:40>(v8889)
  t622 = extract<39:32>(v8889)
  t623 = extract<31:24>(v8889)
  t624 = extract<23:16>(v8889)
  t625 = extract<15:8>(v8889)
  t626 = extract<63:56>(v8917)
  t627 = extract<55:48>(v8917)
  t628 = extract<47:40>(v8917)
  t629 = extract<39:32>(v8917)
  t630 = extract<31:24>(v8917)
  t631 = extract<23:16>(v8917)
  t632 = extract<15:8>(v8917)
  t633 = extract<63:56>(v8897)
  t634 = extract<55:48>(v8897)
  t635 = extract<47:40>(v8897)
  t636 = extract<39:32>(v8897)
  t637 = extract<31:24>(v8897)
  t638 = extract<23:16>(v8897)
  t639 = extract<15:8>(v8897)
  t640 = extract<63:56>(v8899)
  t641 = extract<55:48>(v8899)
  t642 = extract<47:40>(v8899)
  t643 = extract<39:32>(v8899)
  t644 = extract<31:24>(v8899)
  t645 = extract<23:16>(v8899)
  t646 = extract<15:8>(v8899)
  t647 = extract<63:56>(v8905)
  t648 = extract<55:48>(v8905)
  t649 = extract<47:40>(v8905)
  t650 = extract<39:32>(v8905)
  t651 = extract<31:24>(v8905)
  t652 = extract<23:16>(v8905)
  t653 = extract<15:8>(v8905)
  t654 = extract<63:56>(v8909)
  t655 = extract<55:48>(v8909)
  t656 = extract<47:40>(v8909)
  t657 = extract<39:32>(v8909)
  t658 = extract<31:24>(v8909)
  t659 = extract<23:16>(v8909)
  t660 = extract<15:8>(v8909)
  t661 = extract<63:56>(v8911)
  t662 = extract<55:48>(v8911)
  t663 = extract<47:40>(v8911)
  t664 = extract<39:32>(v8911)
  t665 = extract<31:24>(v8911)
  t666 = extract<23:16>(v8911)
  t667 = extract<15:8>(v8911)
  t668 = extract<63:56>(v9149)
  t669 = extract<55:48>(v9149)
  t670 = extract<47:40>(v9149)
  t671 = extract<39:32>(v9149)
  t672 = extract<31:24>(v9149)
  t673 = extract<23:16>(v9149)
  t674 = extract<15:8>(v9149)
  t675 = extract<63:56>(v8925)
  t676 = extract<55:48>(v8925)
  t677 = extract<47:40>(v8925)
  t678 = extract<39:32>(v8925)
  t679 = extract<31:24>(v8925)
  t680 = extract<23:16>(v8925)
  t681 = extract<15:8>(v8925)
  t682 = extract<63:56>(v8929)
  t683 = extract<55:48>(v8929)
  t684 = extract<47:40>(v8929)
  t685 = extract<39:32>(v8929)
  t686 = extract<31:24>(v8929)
  t687 = extract<23:16>(v8929)
  t688 = extract<15:8>(v8929)
  t689 = extract<63:56>(v8939)
  t690 = extract<55:48>(v8939)
  t691 = extract<47:40>(v8939)
  t692 = extract<39:32>(v8939)
  t693 = extract<31:24>(v8939)
  t694 = extract<23:16>(v8939)
  t695 = extract<15:8>(v8939)
  t696 = concat(v9015, v9016, v9017, v9018, v9019, v9020, v9021, v9022, v8977, v8978, v8979, v8980, v8981, v8982, v8983, v8984)
  t697 = concat(v9086, v9087, v9088, v9089, v9090, v9091, v9092, v9093, v9067, v9068, v9069, v9070, v9071, v9072, v9073, v9074)
  t698 = concat(v9207, v9208, v9209, v9210, v9211, v9212, v9213, v9214, v9196, v9197, v9198, v9199, v9200, v9201, v9202, v9203)
  t699 = concat(v9248, v9249, v9250, v9251, v9252, v9253, v9254, v9255, v9229, v9230, v9231, v9232, v9233, v9234, v9235, v9236)
  t700 = concat(v9303, v9304, v9305, v9306, v9307, v9308, v9309, v9310, v9278, v9279, v9280, v9281, v9282, v9283, v9284, v9285)
  t701 = concat(v9336, v9337, v9338, v9339, v9340, v9341, v9342, v9343, v9317, v9318, v9319, v9320, v9321, v9322, v9323, v9324)
  t702 = concat(v9366, v9367, v9368, v9369, v9370, v9371, v9372, v9373, v9347, v9348, v9349, v9350, v9351, v9352, v9353, v9354)
  t703 = concat(v9426, v9427, v9428, v9429, v9430, v9431, v9432, v9433, v9407, v9408, v9409, v9410, v9411, v9412, v9413, v9414)
  t704 = concat(v9475, v9476, v9477, v9478, v9479, v9480, v9481, v9482, v9456, v9457, v9458, v9459, v9460, v9461, v9462, v9463)
  t705 = concat(v9554, v9555, v9556, v9557, v9558, v9559, v9560, v9561, v9535, v9536, v9537, v9538, v9539, v9540, v9541, v9542)
  t706 = extract<31:0>(v8897)
  t707 = extract<63:56>(v10653)
  t708 = extract<55:48>(v10653)
  t709 = extract<47:40>(v10653)
  t710 = extract<39:32>(v10653)
  t711 = extract<31:24>(v10653)
  t712 = extract<23:16>(v10653)
  t713 = extract<15:8>(v10653)
  t714 = extract<63:56>(v10655)
  t715 = extract<55:48>(v10655)
  t716 = extract<47:40>(v10655)
  t717 = extract<39:32>(v10655)
  t718 = extract<31:24>(v10655)
  t719 = extract<23:16>(v10655)
  t720 = extract<15:8>(v10655)
  t721 = extract<63:56>(v10665)
  t722 = extract<55:48>(v10665)
  t723 = extract<47:40>(v10665)
  t724 = extract<39:32>(v10665)
  t725 = extract<31:24>(v10665)
  t726 = extract<23:16>(v10665)
  t727 = extract<15:8>(v10665)
  t728 = extract<63:56>(v10663)
  t729 = extract<55:48>(v10663)
  t730 = extract<47:40>(v10663)
  t731 = extract<39:32>(v10663)
  t732 = extract<31:24>(v10663)
  t733 = extract<23:16>(v10663)
  t734 = extract<15:8>(v10663)
  t735 = extract<63:56>(v10642)
  t736 = extract<55:48>(v10642)
  t737 = extract<47:40>(v10642)
  t738 = extract<39:32>(v10642)
  t739 = extract<31:24>(v10642)
  t740 = extract<23:16>(v10642)
  t741 = extract<15:8>(v10642)
  t742 = extract<63:56>(v10667)
  t743 = extract<55:48>(v10667)
  t744 = extract<47:40>(v10667)
  t745 = extract<39:32>(v10667)
  t746 = extract<31:24>(v10667)
  t747 = extract<23:16>(v10667)
  t748 = extract<15:8>(v10667)
  t749 = extract<63:56>(v10659)
  t750 = extract<55:48>(v10659)
  t751 = extract<47:40>(v10659)
  t752 = extract<39:32>(v10659)
  t753 = extract<31:24>(v10659)
  t754 = extract<23:16>(v10659)
  t755 = extract<15:8>(v10659)
  t756 = extract<63:56>(v10644)
  t757 = extract<55:48>(v10644)
  t758 = extract<47:40>(v10644)
  t759 = extract<39:32>(v10644)
  t760 = extract<31:24>(v10644)
  t761 = extract<23:16>(v10644)
  t762 = extract<15:8>(v10644)
  t763 = extract<7:0>(v8897)
  t764 = extract<63:56>(v10807)
  t765 = extract<55:48>(v10807)
  t766 = extract<47:40>(v10807)
  t767 = extract<39:32>(v10807)
  t768 = extract<31:24>(v10807)
  t769 = extract<23:16>(v10807)
  t770 = extract<15:8>(v10807)
  t771 = extract<63:56>(v10840)
  t772 = extract<55:48>(v10840)
  t773 = extract<47:40>(v10840)
  t774 = extract<39:32>(v10840)
  t775 = extract<31:24>(v10840)
  t776 = extract<23:16>(v10840)
  t777 = extract<15:8>(v10840)
  t778 = extract<63:56>(v10860)
  t779 = extract<55:48>(v10860)
  t780 = extract<47:40>(v10860)
  t781 = extract<39:32>(v10860)
  t782 = extract<31:24>(v10860)
  t783 = extract<23:16>(v10860)
  t784 = extract<15:8>(v10860)
  t785 = extract<63:56>(v10891)
  t786 = extract<55:48>(v10891)
  t787 = extract<47:40>(v10891)
  t788 = extract<39:32>(v10891)
  t789 = extract<31:24>(v10891)
  t790 = extract<23:16>(v10891)
  t791 = extract<15:8>(v10891)
  t792 = extract<63:56>(v10976)
  t793 = extract<55:48>(v10976)
  t794 = extract<47:40>(v10976)
  t795 = extract<39:32>(v10976)
  t796 = extract<31:24>(v10976)
  t797 = extract<23:16>(v10976)
  t798 = extract<15:8>(v10976)
  t799 = extract<63:56>(v10980)
  t800 = extract<55:48>(v10980)
  t801 = extract<47:40>(v10980)
  t802 = extract<39:32>(v10980)
  t803 = extract<31:24>(v10980)
  t804 = extract<23:16>(v10980)
  t805 = extract<15:8>(v10980)
  t806 = extract<63:56>(v10990)
  t807 = extract<55:48>(v10990)
  t808 = extract<47:40>(v10990)
  t809 = extract<39:32>(v10990)
  t810 = extract<31:24>(v10990)
  t811 = extract<23:16>(v10990)
  t812 = extract<15:8>(v10990)
  t813 = extract<63:56>(v10996)
  t814 = extract<55:48>(v10996)
  t815 = extract<47:40>(v10996)
  t816 = extract<39:32>(v10996)
  t817 = extract<31:24>(v10996)
  t818 = extract<23:16>(v10996)
  t819 = extract<15:8>(v10996)
  t820 = extract<63:56>(v10954)
  t821 = extract<55:48>(v10954)
  t822 = extract<47:40>(v10954)
  t823 = extract<39:32>(v10954)
  t824 = extract<31:24>(v10954)
  t825 = extract<23:16>(v10954)
  t826 = extract<15:8>(v10954)
  t827 = extract<63:56>(v10988)
  t828 = extract<55:48>(v10988)
  t829 = extract<47:40>(v10988)
  t830 = extract<39:32>(v10988)
  t831 = extract<31:24>(v10988)
  t832 = extract<23:16>(v10988)
  t833 = extract<15:8>(v10988)
  t834 = extract<7:0>(v11263)
  t835 = (0x2 * extract<7:0>(v11263))
  t836 = (0x3 * extract<7:0>(v11263))
  t837 = (0x4 * extract<7:0>(v11263))
  t838 = (0x5 * extract<7:0>(v11263))
  t839 = (0x6 * extract<7:0>(v11263))
  t840 = (0x7 * extract<7:0>(v11263))
  t841 = (0x8 * extract<7:0>(v11263))
  t842 = (0x9 * extract<7:0>(v11263))
  t843 = (0xa * extract<7:0>(v11263))
  t844 = (0xb * extract<7:0>(v11263))
  t845 = (0xc * extract<7:0>(v11263))
  t846 = (0xd * extract<7:0>(v11263))
  t847 = (0xe * extract<7:0>(v11263))
  t848 = (0xf * extract<7:0>(v11263))
  t849 = (0x10 * extract<7:0>(v11263))
  t850 = (0x11 * extract<7:0>(v11263))
  t851 = (0x12 * extract<7:0>(v11263))
  t852 = (0x13 * extract<7:0>(v11263))
  t853 = (0x14 * extract<7:0>(v11263))
  t854 = (0x15 * extract<7:0>(v11263))
  t855 = (0x16 * extract<7:0>(v11263))
  t856 = (0x17 * extract<7:0>(v11263))
  t857 = (0x18 * extract<7:0>(v11263))
  t858 = (0x19 * extract<7:0>(v11263))
  t859 = (0x1a * extract<7:0>(v11263))
  t860 = (0x1b * extract<7:0>(v11263))
  t861 = (0x1c * extract<7:0>(v11263))
  t862 = (0x1d * extract<7:0>(v11263))
  t863 = (0x1e * extract<7:0>(v11263))
  t864 = (0x1f * extract<7:0>(v11263))
  t865 = (0x20 * extract<7:0>(v11263))
  t866 = (0x21 * extract<7:0>(v11263))
  t867 = (0x22 * extract<7:0>(v11263))
  t868 = (0x23 * extract<7:0>(v11263))
  t869 = (0x24 * extract<7:0>(v11263))
  t870 = (0x25 * extract<7:0>(v11263))
  t871 = (0x26 * extract<7:0>(v11263))
  t872 = (0x27 * extract<7:0>(v11263))
  t873 = (0x28 * extract<7:0>(v11263))
  t874 = (0x29 * extract<7:0>(v11263))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e1b970: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180857f11: mov rbp, rsp
    rbp = v2770;

    // 0x180857f1b: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180857f4a: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180857f80: imul rdx, rcx
    rdx = v2880;

    // 0x180857fa7: mov r13, rsi
    r13 = v2838;

    // 0x180857faa: mov r11, rsi
    r11 = v2838;

    // 0x180857fb7: mov rsi, r8
    rsi = v2878;

    // 0x180858015: add rdi, r10
    rdi = v3023;

    // 0x180858018: mov r10, rsi
    r10 = v2948;

    // 0x180858022: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x18085802d: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x180858039: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x180858042: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x18085804e: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x18085805d: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180858069: mov r9, qword ptr [r12 + 0xc8]
    r9 = v2051;

    // 0x180858078: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180858084: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x180858093: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x18085809f: mov r9, qword ptr [r12 + 0x178]
    r9 = v2057;

    // 0x1808580ae: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x1808580b3: mov r9, qword ptr [r12 + 0x80]
    r9 = v2049;

    // 0x1808580bf: mov rdx, r8
    rdx = v3096;

    // 0x1808580ff: imul r14, qword ptr [rbp - 0x20]
    r14 = v3271;

    // 0x180858124: mov r8, rdx
    r8 = v3310;

    // 0x180858127: mov r10, r11
    r10 = v2927;

    // 0x18085812d: mov rdi, r10
    rdi = v3322;

    // 0x180858130: mov rdx, r10
    rdx = v3322;

    // 0x18085815e: add rsi, rdi
    rsi = t1;

    // 0x180858186: add r9, rdx
    r9 = t2;

    // 0x18085818d: mov rsi, rbx
    rsi = v2923;

    // 0x1808581ad: mov rdx, r15
    rdx = v2792;

    // 0x1808581c6: add r11, rax
    r11 = v3344;

    // 0x1808581cd: mov rdi, rsi
    rdi = v3468;

    // 0x1808581d4: add r11, qword ptr [rbp - 0xc0]
    r11 = v2859;

    // 0x1808581db: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3122;

    // 0x1808581df: lea r8d, [rsi + 0x34]
    r8 = t3;

    // 0x1808581e8: and r8d, eax
    r8 = t4;

    // 0x1808581eb: mov rcx, rsi
    rcx = v3578;

    // 0x1808581ee: shr rcx, 0x1a
    rcx = t5;

    // 0x1808581f9: setb r10b
    r10 = t6;

    // 0x1808581fd: add ecx, r10d
    rcx = t7;

    // 0x180858200: mov r15, rcx
    r15 = v3620;

    // 0x180858203: shl r15, 0x1a
    r15 = t8;

    // 0x180858207: or r8, r15
    r8 = t9;

    // 0x18085820a: mov r15, rsi
    r15 = v3578;

    // 0x18085820d: shr r15, 0x34
    r15 = t10;

    // 0x180858221: sete r12b
    r12 = t11;

    // 0x180858225: and r12d, r10d
    r12 = t12;

    // 0x180858228: add r12d, r15d
    r12 = t13;

    // 0x18085822b: shl r12, 0x34
    r12 = t14;

    // 0x180858239: and r8, rax
    r8 = t15;

    // 0x18085823c: or r8, r12
    r8 = t16;

    // 0x180858245: mov r10, rbx
    r10 = v3474;

    // 0x180858248: sub r10, r8
    r10 = t17;

    // 0x180858271: mov r12, r9
    r12 = v3762;

    // 0x180858274: xor r12, r15
    r12 = v3764;

    // 0x18085827b: mov rcx, r12
    rcx = v3775;

    // 0x180858282: mov rsi, r12
    rsi = v3775;

    // 0x1808582aa: mov r15, r9
    r15 = v3762;

    // 0x1808582ad: xor r15, rbx
    r15 = v3825;

    // 0x1808582b4: mov rcx, r15
    rcx = v3836;

    // 0x1808582bb: mov rdx, r15
    rdx = v3836;

    // 0x1808582cf: mov rax, r9
    rax = v3762;

    // 0x1808582d2: xor rax, r12
    rax = v3865;

    // 0x1808582d9: mov rcx, rax
    rcx = v3876;

    // 0x1808582e0: mov r13, rax
    r13 = v3876;

    // 0x180858304: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x180858353: mov r15, r9
    r15 = v3762;

    // 0x180858356: xor r15, rax
    r15 = v4027;

    // 0x18085835d: mov rcx, r15
    rcx = v4049;

    // 0x180858364: mov r13, r15
    r13 = v4049;

    // 0x180858394: or rax, r12
    rax = v4007;

    // 0x1808583a5: xor r9, rax
    r9 = v4141;

    // 0x1808583ac: mov rcx, r9
    rcx = v4150;

    // 0x1808583b3: mov r13, r9
    r13 = v4150;

    // 0x1808583bd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3530;

    // 0x1808583f8: mov r11, rax
    r11 = v4246;

    // 0x180858409: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3070;

    // 0x180858410: mov rsi, r8
    rsi = v4268;

    // 0x180858413: xor rsi, rdx
    rsi = t18;

    // 0x180858416: imul rsi, rdx
    rsi = t19;

    // 0x18085841a: mov rcx, rsi
    rcx = v4279;

    // 0x18085841d: shr rcx, 0x3c
    rcx = t20;

    // 0x180858421: mov rax, rsi
    rax = v4279;

    // 0x180858424: shr rax, 0x20
    rax = t21;

    // 0x180858428: shr rax, cl
    rax = t22;

    // 0x18085842b: mov rdi, r8
    rdi = v4268;

    // 0x18085842e: mov r14, r8
    r14 = v4268;

    // 0x18085843b: xor rdi, r8
    rdi = t23;

    // 0x18085843e: imul rdi, r8
    rdi = t24;

    // 0x180858442: mov rcx, rdi
    rcx = v4321;

    // 0x180858445: shr rcx, 0x3c
    rcx = t25;

    // 0x180858449: mov r9, rdi
    r9 = v4321;

    // 0x18085844c: shr r9, 0x20
    r9 = t26;

    // 0x180858450: shr r9, cl
    r9 = t27;

    // 0x180858453: xor rax, rsi
    rax = t28;

    // 0x180858456: imul rax, rdx
    rax = t29;

    // 0x18085845a: xor r9, rdi
    r9 = t30;

    // 0x18085845d: imul r9, r8
    r9 = t31;

    // 0x180858461: xor r9, rax
    r9 = t32;

    // 0x18085846e: xor rsi, r9
    rsi = t33;

    // 0x180858471: mov rdx, r14
    rdx = v4310;

    // 0x18085847e: xor rdx, rdi
    rdx = t34;

    // 0x180858481: imul rdx, rdi
    rdx = t35;

    // 0x180858485: mov rcx, rdx
    rcx = v4399;

    // 0x180858488: shr rcx, 0x3c
    rcx = t36;

    // 0x18085848c: mov r8, rdx
    r8 = v4399;

    // 0x18085848f: shr r8, 0x20
    r8 = t37;

    // 0x180858493: shr r8, cl
    r8 = t38;

    // 0x180858496: xor r8, rdx
    r8 = t39;

    // 0x180858499: imul r8, rdi
    r8 = t40;

    // 0x18085849d: xor r8, rax
    r8 = t41;

    // 0x1808584aa: xor rcx, r8
    rcx = t42;

    // 0x1808584ad: imul rbx, r11
    rbx = v3983;

    // 0x1808584b3: or rcx, rsi
    rcx = t43;

    // 0x1808584ba: sete dl
    rdx = t44;

    // 0x1808584bd: mov rsi, r14
    rsi = v4310;

    // 0x1808584ca: xor rsi, rdi
    rsi = t45;

    // 0x1808584cd: imul rsi, rdi
    rsi = t46;

    // 0x1808584d1: mov rcx, rsi
    rcx = v4497;

    // 0x1808584d4: shr rcx, 0x3c
    rcx = t47;

    // 0x1808584d8: mov r8, rsi
    r8 = v4497;

    // 0x1808584db: shr r8, 0x20
    r8 = t48;

    // 0x1808584df: shr r8, cl
    r8 = t49;

    // 0x1808584e2: xor r8, rsi
    r8 = t50;

    // 0x1808584e5: imul r8, rdi
    r8 = t51;

    // 0x1808584e9: xor r8, rax
    r8 = t52;

    // 0x1808584f6: xor rcx, r8
    rcx = t53;

    // 0x180858502: sete cl
    rcx = t54;

    // 0x180858505: and ecx, edx
    rcx = t55;

    // 0x180858507: mov r8, rcx
    r8 = v4569;

    // 0x180858511: mov rdx, r14
    rdx = v4310;

    // 0x18085851e: xor rdx, rsi
    rdx = t56;

    // 0x180858521: imul rdx, rsi
    rdx = t57;

    // 0x180858525: mov rcx, rdx
    rcx = v4600;

    // 0x180858528: shr rcx, 0x3c
    rcx = t58;

    // 0x18085852c: mov rdi, rdx
    rdi = v4600;

    // 0x18085852f: shr rdi, 0x20
    rdi = t59;

    // 0x180858533: shr rdi, cl
    rdi = t60;

    // 0x180858536: xor rdi, rdx
    rdi = t61;

    // 0x180858539: imul rdi, rsi
    rdi = t62;

    // 0x18085853d: xor rdi, rax
    rdi = t63;

    // 0x180858540: sub rdi, rbx
    rdi = t64;

    // 0x18085854d: add r10, rdi
    r10 = t65;

    // 0x180858550: imul r10, r8
    r10 = t66;

    // 0x180858554: add r10, rbx
    r10 = t67;

    // 0x180858561: mov rsi, r12
    rsi = v4227;

    // 0x180858564: xor rsi, rdx
    rsi = v4677;

    // 0x18085856b: mov rcx, rsi
    rcx = v4688;

    // 0x180858572: mov rax, rsi
    rax = v4688;

    // 0x180858586: mov r8, r12
    r8 = v4227;

    // 0x180858589: xor r8, rdi
    r8 = v4717;

    // 0x180858590: mov rcx, r8
    rcx = v4728;

    // 0x180858597: mov r9, r8
    r9 = v4728;

    // 0x18085859e: shr r9, cl
    r9 = v4743;

    // 0x1808585c9: mov rdi, r12
    rdi = v4227;

    // 0x1808585cc: xor rdi, rsi
    rdi = v4795;

    // 0x1808585d3: mov rcx, rdi
    rcx = v4806;

    // 0x1808585da: mov r8, rdi
    r8 = v4806;

    // 0x1808585fb: mov r14, qword ptr [rbp - 0x20]
    r14 = v2825;

    // 0x18085860f: sub rdi, r10
    rdi = t68;

    // 0x180858619: imul rdi, rsi
    rdi = v4875;

    // 0x18085861d: mov r15, rdi
    r15 = v4896;

    // 0x180858620: or rcx, rdx
    rcx = v4788;

    // 0x180858637: mov r8, r12
    r8 = v4227;

    // 0x18085863a: xor r8, rsi
    r8 = v4911;

    // 0x180858641: mov rcx, r8
    rcx = v4933;

    // 0x180858648: mov r9, r8
    r9 = v4933;

    // 0x180858672: mov rbx, rsi
    rbx = v5004;

    // 0x18085867f: mov r9, r12
    r9 = v4227;

    // 0x180858682: xor r9, rsi
    r9 = v5008;

    // 0x180858689: mov rcx, r9
    rcx = v5019;

    // 0x180858690: mov r8, r9
    r8 = v5019;

    // 0x18085869f: mov rdi, rbx
    rdi = v5050;

    // 0x1808586b0: sub r8, r10
    r8 = t69;

    // 0x1808586b3: sub r8, r15
    r8 = t70;

    // 0x1808586c0: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3174;

    // 0x1808586c4: mov r9, rbx
    r9 = v5106;

    // 0x1808586c7: xor r9, rdx
    r9 = v5104;

    // 0x1808586ce: mov rcx, r9
    rcx = v5117;

    // 0x1808586d5: mov rax, r9
    rax = v5117;

    // 0x1808586e9: add r11, r8
    r11 = t71;

    // 0x1808586fd: mov r8, rbx
    r8 = v5106;

    // 0x180858700: xor r8, rdx
    r8 = v5167;

    // 0x180858707: mov rcx, r8
    rcx = v5178;

    // 0x18085870e: mov r9, r8
    r9 = v5178;

    // 0x180858739: mov r9, rbx
    r9 = v5106;

    // 0x18085873c: mov rsi, rbx
    rsi = v5106;

    // 0x18085873f: xor r9, r8
    r9 = v5234;

    // 0x180858746: mov rcx, r9
    rcx = v5247;

    // 0x18085874d: mov rbx, r9
    rbx = v5247;

    // 0x18085876e: imul r11, rdi
    r11 = v5148;

    // 0x180858782: mov r9, rsi
    r9 = v5238;

    // 0x180858785: xor r9, r8
    r9 = v5316;

    // 0x18085878c: mov rcx, r9
    rcx = v5327;

    // 0x180858793: mov rbx, r9
    rbx = v5327;

    // 0x1808587c7: mov rdi, r8
    rdi = v5397;

    // 0x1808587db: mov r8, rsi
    r8 = v5238;

    // 0x1808587de: xor r8, rdx
    r8 = v5417;

    // 0x1808587e5: mov rcx, r8
    rcx = v5428;

    // 0x1808587ec: mov rbx, r8
    rbx = v5428;

    // 0x180858807: mov rax, rbx
    rax = v5468;

    // 0x18085880a: sub rax, r10
    rax = t72;

    // 0x180858811: sub rax, r15
    rax = t73;

    // 0x180858814: sub rax, r11
    rax = t74;

    // 0x180858821: add r8, rax
    r8 = t75;

    // 0x180858828: lea rbx, [r15 + r11]
    rbx = t76;

    // 0x18085882c: lea r9, [rbx + r10]
    r9 = t77;

    // 0x180858830: add r9, r8
    r9 = v5539;

    // 0x18085883d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3122;

    // 0x180858841: mov r12, rdi
    r12 = v5551;

    // 0x180858844: xor r12, r15
    r12 = t78;

    // 0x180858847: imul r12, r15
    r12 = t79;

    // 0x18085884b: mov rcx, r12
    rcx = v5562;

    // 0x18085884e: shr rcx, 0x3c
    rcx = t80;

    // 0x180858852: mov rax, r12
    rax = v5562;

    // 0x180858855: shr rax, 0x20
    rax = t81;

    // 0x180858859: shr rax, cl
    rax = t82;

    // 0x180858866: sub rsi, r9
    rsi = t83;

    // 0x180858869: xor rax, r12
    rax = t84;

    // 0x18085886c: imul rax, r15
    rax = t85;

    // 0x18085887a: mov r12, rdi
    r12 = v5551;

    // 0x18085887d: xor r12, r9
    r12 = t86;

    // 0x180858880: imul r12, r9
    r12 = t87;

    // 0x180858884: mov rcx, r12
    rcx = v5623;

    // 0x180858887: shr rcx, 0x3c
    rcx = t88;

    // 0x18085888b: mov r15, r12
    r15 = v5623;

    // 0x18085888e: shr r15, 0x20
    r15 = t89;

    // 0x180858892: shr r15, cl
    r15 = t90;

    // 0x180858895: xor r15, r12
    r15 = t91;

    // 0x180858898: imul r15, r9
    r15 = t92;

    // 0x18085889c: xor r15, rax
    r15 = t93;

    // 0x1808588a9: mov r12, rdi
    r12 = v5551;

    // 0x1808588ac: xor r12, r9
    r12 = t94;

    // 0x1808588af: imul r12, r9
    r12 = t95;

    // 0x1808588b3: mov rcx, r12
    rcx = v5681;

    // 0x1808588b6: shr rcx, 0x3c
    rcx = t96;

    // 0x1808588ba: mov r13, r12
    r13 = v5681;

    // 0x1808588bd: shr r13, 0x20
    r13 = t97;

    // 0x1808588c1: shr r13, cl
    r13 = t98;

    // 0x1808588ce: xor rcx, r15
    rcx = t99;

    // 0x1808588d1: xor r13, r12
    r13 = t100;

    // 0x1808588d4: imul r13, r9
    r13 = t101;

    // 0x1808588d8: xor r13, rax
    r13 = t102;

    // 0x1808588e5: xor r9, r13
    r9 = t103;

    // 0x1808588e8: mov r14, qword ptr [rbp - 0x40]
    r14 = v2792;

    // 0x1808588ef: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3468;

    // 0x180858902: or r9, rcx
    r9 = t104;

    // 0x180858905: sete r15b
    r15 = t105;

    // 0x180858913: mov r12, rdi
    r12 = v5551;

    // 0x180858916: xor r12, r9
    r12 = t106;

    // 0x180858919: imul r12, r9
    r12 = t107;

    // 0x18085891d: mov rcx, r12
    rcx = v5796;

    // 0x180858920: shr rcx, 0x3c
    rcx = t108;

    // 0x180858924: mov r13, r12
    r13 = v5796;

    // 0x180858927: shr r13, 0x20
    r13 = t109;

    // 0x18085892b: shr r13, cl
    r13 = t110;

    // 0x180858931: xor r13, r12
    r13 = t111;

    // 0x180858934: imul r13, r9
    r13 = t112;

    // 0x180858938: xor r13, rax
    r13 = t113;

    // 0x18085894b: sete r9b
    r9 = t114;

    // 0x18085894f: mov r12, r9
    r12 = v5867;

    // 0x18085895c: xor rdi, r9
    rdi = t115;

    // 0x18085895f: imul rdi, r9
    rdi = t116;

    // 0x180858963: mov rcx, rdi
    rcx = v5880;

    // 0x180858966: shr rcx, 0x3c
    rcx = t117;

    // 0x18085896a: mov r13, rdi
    r13 = v5880;

    // 0x18085896d: shr r13, 0x20
    r13 = t118;

    // 0x180858971: shr r13, cl
    r13 = t119;

    // 0x18085897f: xor r13, rdi
    r13 = t120;

    // 0x180858982: imul r13, r9
    r13 = t121;

    // 0x180858986: xor r13, rax
    r13 = t122;

    // 0x180858990: mov rax, r13
    rax = v5940;

    // 0x180858993: sub rax, r10
    rax = t123;

    // 0x180858996: sub rax, qword ptr [rbp - 0x68]
    rax = t124;

    // 0x18085899a: sub rax, r11
    rax = t125;

    // 0x18085899d: sub rax, r8
    rax = v5976;

    // 0x1808589a0: sub rax, rsi
    rax = v5984;

    // 0x1808589ad: add rcx, rax
    rcx = t126;

    // 0x1808589b0: add r10, qword ptr [rbp - 0xd0]
    r10 = t127;

    // 0x1808589b7: add r10, rbx
    r10 = t128;

    // 0x1808589ba: add r10, r8
    r10 = v6018;

    // 0x1808589bd: add r10, rsi
    r10 = v6026;

    // 0x1808589c4: add r10, rcx
    r10 = v6034;

    // 0x1808589e5: xor r8, qword ptr [rbp - 0xa0]
    r8 = t129;

    // 0x1808589ec: mov r11, qword ptr [rbp - 0x70]
    r11 = v3083;

    // 0x1808589f0: sub r11, r8
    r11 = t130;

    // 0x1808589f6: mov rax, qword ptr [rbp - 0x58]
    rax = v4546;

    // 0x1808589fa: or rax, qword ptr [rbp - 0x60]
    rax = t131;

    // 0x1808589fe: setne r14b
    r14 = t132;

    // 0x180858a0c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4227;

    // 0x180858a13: mov rdx, rdi
    rdx = v6121;

    // 0x180858a16: xor rdx, rax
    rdx = v6119;

    // 0x180858a1d: mov rcx, rdx
    rcx = v6132;

    // 0x180858a24: mov rsi, rdx
    rsi = v6132;

    // 0x180858a2b: shr rsi, cl
    rsi = v6147;

    // 0x180858a3f: mov rdx, rdi
    rdx = v6121;

    // 0x180858a42: xor rdx, rax
    rdx = v6172;

    // 0x180858a49: mov rcx, rdx
    rcx = v6183;

    // 0x180858a50: mov rdi, rdx
    rdi = v6183;

    // 0x180858a71: mov r13, rdi
    r13 = v6223;

    // 0x180858a81: and r14d, dword ptr [rbp - 0x38]
    r14 = t133;

    // 0x180858a85: or r14, qword ptr [rbp - 0x28]
    r14 = t134;

    // 0x180858a89: mov rsi, r14
    rsi = v6259;

    // 0x180858a90: imul rsi, r11
    rsi = t135;

    // 0x180858a94: add r8, rsi
    r8 = t136;

    // 0x180858a97: mov r9, qword ptr [rbp - 0x90]
    r9 = v2838;

    // 0x180858aaf: mov rbx, r9
    rbx = v6291;

    // 0x180858ac4: mov rcx, r10
    rcx = v6243;

    // 0x180858b1e: sub r12, r8
    r12 = t137;

    // 0x180858b21: add r12, rdx
    r12 = v6507;

    // 0x180858b24: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5050;

    // 0x180858b28: imul r12, rdi
    r12 = v6515;

    // 0x180858b2c: add rsi, r12
    rsi = t138;

    // 0x180858b2f: sub r11, rsi
    r11 = t139;

    // 0x180858b32: mov r9, qword ptr [rbp - 0x88]
    r9 = v5397;

    // 0x180858b3d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3148;

    // 0x180858b41: sub rcx, r8
    rcx = t140;

    // 0x180858b44: sub rcx, r11
    rcx = v6553;

    // 0x180858b47: sub rcx, r12
    rcx = t141;

    // 0x180858b4a: add r12, r8
    r12 = t142;

    // 0x180858b4d: add r12, r11
    r12 = v6577;

    // 0x180858b50: mov r8, qword ptr [rbp - 0x10]
    r8 = v5911;

    // 0x180858b54: or r8, qword ptr [rbp - 0x20]
    r8 = v5759;

    // 0x180858b60: add r12, rcx
    r12 = v6585;

    // 0x180858b6d: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3391;

    // 0x180858b74: add r15, rax
    r15 = t143;

    // 0x180858b77: mov rsi, r14
    rsi = v6259;

    // 0x180858b7a: imul rsi, r15
    rsi = t144;

    // 0x180858b8b: mov r14, r13
    r14 = v6239;

    // 0x180858b92: mov r13, qword ptr [rbp - 0x100]
    r13 = v3372;

    // 0x180858b99: sub r13, rsi
    r13 = t145;

    // 0x180858ba6: add r10, r13
    r10 = t146;

    // 0x180858ba9: add r10, rax
    r10 = t147;

    // 0x180858bac: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3476;

    // 0x180858bb3: mov rcx, rdx
    rcx = v6693;

    // 0x180858bb6: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3161;

    // 0x180858bbd: or rcx, r11
    rcx = v6697;

    // 0x180858bc0: lea rax, [rdx + r11]
    rax = v6697;

    // 0x180858bc4: mov rbx, rdx
    rbx = v6693;

    // 0x180858bc7: mov rdx, rax
    rdx = v6706;

    // 0x180858bcd: imul r10, rdi
    r10 = v6685;

    // 0x180858bd1: sub r15, rsi
    r15 = t148;

    // 0x180858bd4: sub r15, r10
    r15 = t149;

    // 0x180858be5: mov rdi, r11
    rdi = v6697;

    // 0x180858be8: and rdi, rcx
    rdi = t150;

    // 0x180858beb: and rdx, rcx
    rdx = t151;

    // 0x180858bee: mov r9, r11
    r9 = v6697;

    // 0x180858bf1: shr r9, 0x28
    r9 = t152;

    // 0x180858bf5: mov r11, rbx
    r11 = v6708;

    // 0x180858bff: or ebx, r9d
    rbx = t153;

    // 0x180858c05: adc r11d, r9d
    r11 = t154;

    // 0x180858c0e: sbb r11d, ebx
    r11 = t155;

    // 0x180858c11: shl r11, 0x28
    r11 = t156;

    // 0x180858c15: or r11, rax
    r11 = v6831;

    // 0x180858c1f: mov rax, r13
    rax = v6667;

    // 0x180858c22: add rax, r11
    rax = t157;

    // 0x180858c25: sub rax, r10
    rax = t158;

    // 0x180858c28: sub rax, r15
    rax = v6866;

    // 0x180858c35: add rax, rcx
    rax = t159;

    // 0x180858c38: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3354;

    // 0x180858c43: add rcx, rsi
    rcx = t160;

    // 0x180858c46: add rcx, r10
    rcx = t161;

    // 0x180858c49: add rcx, r15
    rcx = v6910;

    // 0x180858c56: add rdx, rcx
    rdx = t162;

    // 0x180858c5d: add rdx, rax
    rdx = v6928;

    // 0x180858c81: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3109;

    // 0x180858c88: and eax, r14d
    rax = t163;

    // 0x180858c8b: add eax, eax
    rax = t164;

    // 0x180858c8d: lea r8d, [r11 + r14]
    r8 = t165;

    // 0x180858c91: mov edx, r8d
    rdx = t165;

    // 0x180858c94: sub r8d, eax
    r8 = t166;

    // 0x180858c97: mov r10, r14
    r10 = v6980;

    // 0x180858c9a: shr r10, 0x19
    r10 = t167;

    // 0x180858c9e: mov rax, r11
    rax = v6970;

    // 0x180858ca5: and r10d, eax
    r10 = t168;

    // 0x180858cb2: mov rax, qword ptr [rbp - 0x30]
    rax = v3449;

    // 0x180858cb6: add rax, rcx
    rax = t169;

    // 0x180858cbd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6259;

    // 0x180858cc1: imul rcx, rax
    rcx = t170;

    // 0x180858cd3: and edx, eax
    rdx = t171;

    // 0x180858cd5: and r8d, eax
    r8 = t172;

    // 0x180858cde: mov rax, r14
    rax = v6980;

    // 0x180858ce1: shr rax, 0x1a
    rax = t173;

    // 0x180858ce5: mov r9, r11
    r9 = v6970;

    // 0x180858cf2: add r9d, eax
    r9 = t174;

    // 0x180858cf9: seta cl
    rcx = t175;

    // 0x180858d01: seta sil
    rsi = t176;

    // 0x180858d05: add r9d, ecx
    r9 = t177;

    // 0x180858d08: mov edx, r9d
    rdx = t177;

    // 0x180858d0b: sub r9d, r10d
    r9 = t178;

    // 0x180858d0e: sub r9d, esi
    r9 = t179;

    // 0x180858d11: mov r15d, r9d
    r15 = t179;

    // 0x180858d14: shl r9, 0x1a
    r9 = t180;

    // 0x180858d18: or r8, r9
    r8 = t181;

    // 0x180858d1b: mov r9, r14
    r9 = v6980;

    // 0x180858d1e: shr r14, 0x33
    r14 = t182;

    // 0x180858d22: mov rbx, r11
    rbx = v6970;

    // 0x180858d29: and r14d, r11d
    r14 = t183;

    // 0x180858d2c: and edx, r13d
    rdx = t184;

    // 0x180858d2f: and r15d, r13d
    r15 = t185;

    // 0x180858d32: shr r9, 0x34
    r9 = t186;

    // 0x180858d3f: seta r11b
    r11 = t187;

    // 0x180858d43: add eax, ecx
    rax = t188;

    // 0x180858d4c: sete dil
    rdi = t189;

    // 0x180858d50: and edi, ecx
    rdi = t190;

    // 0x180858d52: or edi, r11d
    rdi = t191;

    // 0x180858d5a: seta al
    rax = t192;

    // 0x180858d64: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3927;

    // 0x180858d73: add r10d, esi
    r10 = t193;

    // 0x180858d76: neg r10d
    r10 = t194;

    // 0x180858d82: sete cl
    rcx = t195;

    // 0x180858d85: and ecx, esi
    rcx = t196;

    // 0x180858d87: or ecx, eax
    rcx = t197;

    // 0x180858d89: add ecx, r14d
    rcx = t198;

    // 0x180858d8c: add ebx, r9d
    rbx = t199;

    // 0x180858d8f: add ebx, edi
    rbx = t200;

    // 0x180858d91: sub ebx, ecx
    rbx = t201;

    // 0x180858d9d: and r8, rax
    r8 = t202;

    // 0x180858daa: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2792;

    // 0x180858db1: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3430;

    // 0x180858dbb: mov r9, qword ptr [rbp - 0x18]
    r9 = v7064;

    // 0x180858dbf: sub rcx, r9
    rcx = t203;

    // 0x180858dc2: add rcx, r8
    rcx = t204;

    // 0x180858dcf: add rcx, rdx
    rcx = t205;

    // 0x180858dd2: shl rbx, 0x34
    rbx = t206;

    // 0x180858dd6: add rcx, rbx
    rcx = t207;

    // 0x180858dd9: imul rcx, qword ptr [rbp - 0x80]
    rcx = v7515;

    // 0x180858dde: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7043;

    // 0x180858de2: sub rdx, r9
    rdx = t208;

    // 0x180858de5: sub rdx, rcx
    rdx = t209;

    // 0x180858df0: sub rax, r9
    rax = t210;

    // 0x180858df3: sub rax, rcx
    rax = t211;

    // 0x180858df6: sub rax, rdx
    rax = v7557;

    // 0x180858df9: mov rdi, rdx
    rdi = v7545;

    // 0x180858e06: add rdx, rax
    rdx = t212;

    // 0x180858e09: mov rax, qword ptr [rbp - 0x128]
    rax = v3412;

    // 0x180858e10: mov r8, qword ptr [rbp - 0x90]
    r8 = v2838;

    // 0x180858e1a: add rax, r9
    rax = t213;

    // 0x180858e1d: add rax, rcx
    rax = t214;

    // 0x180858e20: add rax, rdi
    rax = v7605;

    // 0x180858e2d: add r10, rax
    r10 = t215;

    // 0x180858e30: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6595;

    // 0x180858e38: add r10, rdx
    r10 = v7623;

    // 0x180858e3b: mov r11d, dword ptr [rbp - 0xa8]
    r11 = t216;

    // 0x180858e42: mov rax, qword ptr [rbp - 0x148]
    rax = v3135;

    // 0x180858e49: sub r11, rax
    r11 = t217;

    // 0x180858e50: add r11, rax
    r11 = v7648;

    // 0x180858e5a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3161;

    // 0x180858e61: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6838;

    // 0x180858e68: sub rcx, rdx
    rcx = t218;

    // 0x180858e71: or rbx, qword ptr [rbp - 0x10]
    rbx = v7695;

    // 0x180858e75: imul rbx, rcx
    rbx = v7685;

    // 0x180858e79: add rbx, rdx
    rbx = t219;

    // 0x180858e8a: sub rax, qword ptr [rbp - 0x50]
    rax = v7723;

    // 0x180858eb6: imul rsi, qword ptr [rbp - 0x28]
    rsi = v7737;

    // 0x180858ec7: mov rdx, r14
    rdx = v7756;

    // 0x180858edb: mov r15, qword ptr [rbp - 0x70]
    r15 = v6315;

    // 0x180858f07: mov rax, qword ptr [rbp - 0x68]
    rax = v6046;

    // 0x180858f0b: lea rdi, [rdx + rax + 0x36dd7]
    rdi = t220;

    // 0x180858f17: mov rax, qword ptr [rbp - 0xb8]
    rax = v2673;

    // 0x180858f25: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6940;

    // 0x180858f46: mov r10, rax
    r10 = v7913;

    // 0x180858f6f: mov r9, qword ptr [rbp - 0x50]
    r9 = v3174;

    // 0x180858f73: lea rcx, [rsi + r9]
    rcx = v7764;

    // 0x180858f7a: add r8, rdi
    r8 = v8045;

    // 0x180858f7d: mov rax, qword ptr [rbp - 0xc0]
    rax = v2859;

    // 0x180858f84: sub rax, r9
    rax = v8061;

    // 0x180858f87: mov r15, qword ptr [rbp - 0x80]
    r15 = v5050;

    // 0x180858f8b: imul r8, r15
    r8 = v8053;

    // 0x180858f8f: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3512;

    // 0x180858fa8: mov r13, qword ptr [rbp - 0x88]
    r13 = v5397;

    // 0x180858fb3: add rcx, rax
    rcx = v8087;

    // 0x180858fb6: sub rdi, rax
    rdi = v8111;

    // 0x180858fb9: add r8, rax
    r8 = v8119;

    // 0x180858fc1: add rcx, rdi
    rcx = v8133;

    // 0x180858fc4: add r8, rdi
    r8 = v8149;

    // 0x180858fcf: add r8, rcx
    r8 = v8161;

    // 0x180858fe3: mov rax, qword ptr [rbp - 0x120]
    rax = v3762;

    // 0x180858fea: mov rsi, rax
    rsi = v8210;

    // 0x180858fed: xor rsi, rdi
    rsi = v8208;

    // 0x180858ff4: mov rcx, rsi
    rcx = v8221;

    // 0x180858ffb: mov r8, rsi
    r8 = v8221;

    // 0x180859015: xor rax, rsi
    rax = v8261;

    // 0x18085901c: mov rcx, rax
    rcx = v8270;

    // 0x180859023: mov r8, rax
    r8 = v8270;

    // 0x180859035: mov rax, qword ptr [rbp - 0x140]
    rax = v4014;

    // 0x18085903c: or rax, qword ptr [rbp - 0x138]
    rax = v4112;

    // 0x180859043: mov r9, qword ptr [rbp - 0x130]
    r9 = v4229;

    // 0x18085904a: or r9, rax
    r9 = v8319;

    // 0x180859055: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3187;

    // 0x18085905c: and rcx, 0xffffffffffffff00
    rcx = t221;

    // 0x180859067: or r8, rcx
    r8 = t222;

    // 0x18085906a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2792;

    // 0x18085907a: or rsi, rcx
    rsi = t223;

    // 0x180859087: imul rcx, r8
    rcx = t224;

    // 0x180859095: imul rdi, r8
    rdi = t225;

    // 0x180859099: mov r8, r9
    r8 = v8328;

    // 0x18085909c: mov rbx, qword ptr [rbp - 0x110]
    rbx = v4569;

    // 0x1808590a3: or r8, rbx
    r8 = v8408;

    // 0x1808590a6: add rsi, rdi
    rsi = t226;

    // 0x1808590a9: imul rsi, r8
    rsi = t227;

    // 0x1808590b7: mov r9, qword ptr [rbp - 0x158]
    r9 = v3963;

    // 0x1808590c1: mov r12, qword ptr [rbp - 0x28]
    r12 = v4883;

    // 0x1808590c5: imul r8, r12
    r8 = v8433;

    // 0x1808590cc: mov rax, qword ptr [rbp - 0xf0]
    rax = v5468;

    // 0x1808590ed: imul r9, qword ptr [rbp - 0x38]
    r9 = v8475;

    // 0x1808590ff: imul r11, rbx
    r11 = t228;

    // 0x180859107: sub r9, r11
    r9 = t229;

    // 0x180859114: add rbx, r9
    rbx = t230;

    // 0x180859117: imul rbx, r12
    rbx = v8509;

    // 0x18085911b: sub r9, rbx
    r9 = t231;

    // 0x180859128: add r14, r9
    r14 = t232;

    // 0x18085912b: mov rax, r15
    rax = v8071;

    // 0x18085912e: imul r14, r15
    r14 = v8531;

    // 0x180859132: sub r9, r14
    r9 = t233;

    // 0x18085913f: lea r15, [r9 + rdx]
    r15 = t234;

    // 0x180859147: or r13, r12
    r13 = v8441;

    // 0x18085914a: or r13, rax
    r13 = v8561;

    // 0x18085914d: add rcx, rsi
    rcx = t235;

    // 0x180859150: sub rdi, rsi
    rdi = t236;

    // 0x180859153: mov rax, qword ptr [rbp - 0xc8]
    rax = v3187;

    // 0x18085915a: lea rsi, [rdi + rax]
    rsi = t237;

    // 0x18085915e: imul rsi, r13
    rsi = v8593;

    // 0x18085916c: imul r13, rax
    r13 = t238;

    // 0x180859170: add r13, rdi
    r13 = t239;

    // 0x180859173: add rcx, rsi
    rcx = t240;

    // 0x180859176: sub r13, rsi
    r13 = t241;

    // 0x18085917e: add r13, rcx
    r13 = v8613;

    // 0x180859181: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x180859190: mov rax, qword ptr [rbp - 0xe8]
    rax = v5940;

    // 0x180859197: sub rax, r8
    rax = t242;

    // 0x18085919a: sub rax, r10
    rax = v8656;

    // 0x1808591a7: add rcx, rax
    rcx = t243;

    // 0x1808591b1: add r8, r10
    r8 = v8682;

    // 0x1808591c1: mov rax, qword ptr [rbp - 0x10]
    rax = v5911;

    // 0x1808591c9: add rsi, rcx
    rsi = v8700;

    // 0x1808591de: imul rdx, qword ptr [rbp - 0x38]
    rdx = v8733;

    // 0x1808591e3: sub r9, r15
    r9 = v8545;

    // 0x1808591f0: add rcx, r9
    rcx = t244;

    // 0x1808591f8: sub r9, rcx
    r9 = v8739;

    // 0x180859205: add r9, rsi
    r9 = t245;

    // 0x180859213: add rdx, r11
    rdx = t246;

    // 0x180859216: add rdx, rbx
    rdx = t247;

    // 0x180859219: add rdx, r14
    rdx = t248;

    // 0x18085921c: add rdx, r15
    rdx = v8807;

    // 0x18085921f: add rdx, rcx
    rdx = v8815;

    // 0x180859222: add rdx, r9
    rdx = v8823;

    // 0x18085922f: add rcx, rdx
    rcx = t249;

    // 0x180859232: add rcx, qword ptr [rbp - 0x30]
    rcx = t250;

    // 0x18085923d: pop rbp
    rbp = v2057;

    // 0x1803b16b7: mov rsp, r12
    rsp = v8641;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6617;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7937;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7637;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7662;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7713;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8189;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8633;

    // 0x1803902ea: pop rax
    rax = v8937;

    // 0x180390402: pop rbx
    rbx = v8917;

    // 0x180390403: pop rax
    rax = v9025;

    // 0x180390358: pop rax
    rax = v9152;

    // 0x180022183: mov rax, qword ptr [r12 + 0x48]
    rax = v9136;

    // 0x18039394a: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9608;

    // 0x180393959: mov rsp, r12
    rsp = v9575;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t251;
    zmm0 = t252;
    zmm0 = t253;
    zmm0 = t254;
    zmm0 = t255;
    zmm0 = t256;
    zmm0 = t257;
    zmm0 = t258;
    zmm0 = t259;
    zmm0 = t260;

    // 0x180393990: mov r12, rsp
    r12 = v9648;

    // 0x18122ca24: mov rsi, qword ptr [r12]
    rsi = v8883;

    // 0x18122ca28: mov rdi, qword ptr [r12 + 0x30]
    rdi = v8889;

    // 0x18122ca32: mov ebx, dword ptr [r12 + 0x70]
    rbx = t261;

    // 0x18122ca37: mov rcx, qword ptr [r12 + 0x78]
    rcx = v8899;

    // 0x18122ca3c: mov r8, qword ptr [r12 + 0x98]
    r8 = v8905;

    // 0x18122ca44: mov r9, qword ptr [r12 + 0xb0]
    r9 = v8909;

    // 0x18122ca54: mov r10, qword ptr [r12 + 0xe8]
    r10 = v9149;

    // 0x18122ca64: mov r14, qword ptr [r12 + 0x118]
    r14 = v8925;

    // 0x18122ca6c: mov r15, qword ptr [r12 + 0x130]
    r15 = v8929;

    // 0x18122ca74: mov r13, qword ptr [r12 + 0x170]
    r13 = v8939;

    // 0x18122cac0: xor rsi, rcx
    rsi = t262;

    // 0x18122cadc: xor r8, rcx
    r8 = t263;

    // 0x18122caf1: xor r8, rcx
    r8 = t264;

    // 0x18122cb0e: xor rsi, rcx
    rsi = t265;

    // 0x1803adf5f: mov rsp, r12
    rsp = v10623;

    // 0x180390405: mov rdi, qword ptr [rsp + 8]
    rdi = v8883;

    // 0x18039040a: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x18039040f: movups xmm3, xmmword ptr [rsp + 0x28]
    zmm3 = 0x0;

    // 0x180390414: mov r8, qword ptr [rsp + 0x38]
    r8 = v8889;

    // 0x180390419: movups xmm11, xmmword ptr [rsp + 0x40]
    zmm11 = 0x0;

    // 0x18039041f: movups xmm8, xmmword ptr [rsp + 0x58]
    zmm8 = 0x0;

    // 0x180390425: movups xmm7, xmmword ptr [rsp + 0x68]
    zmm7 = 0x0;

    // 0x18039042a: mov rcx, qword ptr [rsp + 0x78]
    rcx = v10807;

    // 0x18039042f: mov rdx, qword ptr [rsp + 0x80]
    rdx = v10825;

    // 0x180390437: mov r11, qword ptr [rsp + 0x88]
    r11 = 0x0;

    // 0x18039043f: movups xmm10, xmmword ptr [rsp + 0x90]
    zmm10 = 0x0;

    // 0x180390448: mov r15, qword ptr [rsp + 0xa0]
    r15 = v10840;

    // 0x180390450: movups xmm13, xmmword ptr [rsp + 0xa8]
    zmm13 = 0x0;

    // 0x180390459: mov r14, qword ptr [rsp + 0xb8]
    r14 = v10860;

    // 0x180390461: mov r9, qword ptr [rsp + 0xc8]
    r9 = v8911;

    // 0x180390469: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x180390472: movups xmm4, xmmword ptr [rsp + 0xe0]
    zmm4 = 0x0;

    // 0x18039047a: mov rbx, qword ptr [rsp + 0xf0]
    rbx = v10807;

    // 0x180390482: mov r12, qword ptr [rsp + 0xf8]
    r12 = v10891;

    // 0x18039048a: movups xmm15, xmmword ptr [rsp + 0x100]
    zmm15 = 0x0;

    // 0x180390493: movups xmm5, xmmword ptr [rsp + 0x110]
    zmm5 = 0x0;

    // 0x18039049b: mov rsi, qword ptr [rsp + 0x120]
    rsi = v8925;

    // 0x1803904a3: movups xmm9, xmmword ptr [rsp + 0x128]
    zmm9 = 0x0;

    // 0x1803904ac: mov r13, qword ptr [rsp + 0x138]
    r13 = v8929;

    // 0x1803904b4: movups xmm1, xmmword ptr [rsp + 0x140]
    zmm1 = 0x0;

    // 0x1803904bc: movups xmm6, xmmword ptr [rsp + 0x150]
    zmm6 = 0x0;

    // 0x1803904c4: movups xmm12, xmmword ptr [rsp + 0x160]
    zmm12 = 0x0;

    // 0x1803904cd: mov rax, qword ptr [rsp + 0x170]
    rax = v10786;

    // 0x1803904d5: mov rbp, qword ptr [rsp + 0x178]
    rbp = v10825;

    // 0x1803904dd: movups xmm0, xmmword ptr [rsp + 0x180]
    zmm0 = 0x0;

    // 0x1803904e5: mov r10, qword ptr [rsp + 0x190]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v10970;

    // 0x180185aa0: mov rbx, rcx
    rbx = v10968;

    // 0x180185aad: mov rdx, rcx
    rdx = v10968;

    // 0x180185ab0: imul rdx, rax
    rdx = t266;

    // 0x180185ab4: mov r15, rdx
    r15 = v11120;

    // 0x180185ab7: shr r15, 0x20
    r15 = t267;

    // 0x180185abb: mov rcx, rdx
    rcx = v11120;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t268;

    // 0x180185ac2: shr r15, cl
    r15 = t269;

    // 0x180185ac5: xor r15, rdx
    r15 = t270;

    // 0x180185ac8: imul r15, rax
    r15 = t271;

    // 0x180185acc: xor r15, rbx
    r15 = t272;

    // 0x180185ad9: imul rax, r15
    rax = t273;

    // 0x180185ae4: neg rax
    rax = t274;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t275;

    // 0x180185b00: neg rax
    rax = t276;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t277;

    // 0x180185b1c: neg rax
    rax = t278;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t279;

    // 0x180185b38: neg rax
    rax = t280;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t281;

    // 0x180185b57: xor r8, rbx
    r8 = t282;

    // 0x180185b5a: xor r8, rax
    r8 = t283;

    // 0x180185b67: imul rax, r15
    rax = t284;

    // 0x180185b72: sub r9, rax
    r9 = t285;

    // 0x180185b75: call r9
    rsp = 0x7fff001feef8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t286;
    *(uint8_t*)0x7fff001fee4e = t287;
    *(uint8_t*)0x7fff001fee4d = t288;
    *(uint8_t*)0x7fff001fee4c = t289;
    *(uint8_t*)0x7fff001fee4b = t290;
    *(uint8_t*)0x7fff001fee4a = t291;
    *(uint8_t*)0x7fff001fee49 = t292;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t293;
    *(uint8_t*)0x7fff001fee7e = t294;
    *(uint8_t*)0x7fff001fee7d = t295;
    *(uint8_t*)0x7fff001fee7c = t296;
    *(uint8_t*)0x7fff001fee7b = t297;
    *(uint8_t*)0x7fff001fee7a = t298;
    *(uint8_t*)0x7fff001fee79 = t299;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t300;
    *(uint8_t*)0x7fff001fee26 = t301;
    *(uint8_t*)0x7fff001fee25 = t302;
    *(uint8_t*)0x7fff001fee24 = t303;
    *(uint8_t*)0x7fff001fee23 = t304;
    *(uint8_t*)0x7fff001fee22 = t305;
    *(uint8_t*)0x7fff001fee21 = t306;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t307;
    *(uint8_t*)0x7fff001feebe = t308;
    *(uint8_t*)0x7fff001feebd = t309;
    *(uint8_t*)0x7fff001feebc = t310;
    *(uint8_t*)0x7fff001feebb = t311;
    *(uint8_t*)0x7fff001feeba = t312;
    *(uint8_t*)0x7fff001feeb9 = t313;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t314;
    *(uint8_t*)0x7fff001feec6 = t315;
    *(uint8_t*)0x7fff001feec5 = t316;
    *(uint8_t*)0x7fff001feec4 = t317;
    *(uint8_t*)0x7fff001feec3 = t318;
    *(uint8_t*)0x7fff001feec2 = t319;
    *(uint8_t*)0x7fff001feec1 = t320;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t321;
    *(uint8_t*)0x7fff001feee6 = t322;
    *(uint8_t*)0x7fff001feee5 = t323;
    *(uint8_t*)0x7fff001feee4 = t324;
    *(uint8_t*)0x7fff001feee3 = t325;
    *(uint8_t*)0x7fff001feee2 = t326;
    *(uint8_t*)0x7fff001feee1 = t327;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t328;
    *(uint8_t*)0x7fff001feefe = t329;
    *(uint8_t*)0x7fff001feefd = t330;
    *(uint8_t*)0x7fff001feefc = t331;
    *(uint8_t*)0x7fff001feefb = t332;
    *(uint8_t*)0x7fff001feefa = t333;
    *(uint8_t*)0x7fff001feef9 = t334;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t335;
    *(uint8_t*)0x7fff001fef0e = t336;
    *(uint8_t*)0x7fff001fef0d = t337;
    *(uint8_t*)0x7fff001fef0c = t338;
    *(uint8_t*)0x7fff001fef0b = t339;
    *(uint8_t*)0x7fff001fef0a = t340;
    *(uint8_t*)0x7fff001fef09 = t341;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t342;
    *(uint8_t*)0x7fff001fef36 = t343;
    *(uint8_t*)0x7fff001fef35 = t344;
    *(uint8_t*)0x7fff001fef34 = t345;
    *(uint8_t*)0x7fff001fef33 = t346;
    *(uint8_t*)0x7fff001fef32 = t347;
    *(uint8_t*)0x7fff001fef31 = t348;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t349;
    *(uint8_t*)0x7fff001fef66 = t350;
    *(uint8_t*)0x7fff001fef65 = t351;
    *(uint8_t*)0x7fff001fef64 = t352;
    *(uint8_t*)0x7fff001fef63 = t353;
    *(uint8_t*)0x7fff001fef62 = t354;
    *(uint8_t*)0x7fff001fef61 = t355;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t356;
    *(uint8_t*)0x7fff001fef7e = t357;
    *(uint8_t*)0x7fff001fef7d = t358;
    *(uint8_t*)0x7fff001fef7c = t359;
    *(uint8_t*)0x7fff001fef7b = t360;
    *(uint8_t*)0x7fff001fef7a = t361;
    *(uint8_t*)0x7fff001fef79 = t362;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t363;
    *(uint8_t*)0x7fff001fefbe = t364;
    *(uint8_t*)0x7fff001fefbd = t365;
    *(uint8_t*)0x7fff001fefbc = t366;
    *(uint8_t*)0x7fff001fefbb = t367;
    *(uint8_t*)0x7fff001fefba = t368;
    *(uint8_t*)0x7fff001fefb9 = t369;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d232c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e1b981: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e1b992: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180857f10: push rbp
    *(uint8_t*)0x7fff001fee37 = t363;
    *(uint8_t*)0x7fff001fee36 = t364;
    *(uint8_t*)0x7fff001fee35 = t365;
    *(uint8_t*)0x7fff001fee34 = t366;
    *(uint8_t*)0x7fff001fee33 = t367;
    *(uint8_t*)0x7fff001fee32 = t368;
    *(uint8_t*)0x7fff001fee31 = t369;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180857f2d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1b5daccaa5f241e5;

    // 0x180857f40: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1b5daccaa5f241e6;

    // 0x180857f46: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2825;

    // 0x180857f6f: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2859;

    // 0x180857f8e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfe06551134cd54cf;

    // 0x180857fa1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfe06551134cd54d0;

    // 0x180857fad: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v2838;

    // 0x180858026: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xa7;
    *(uint8_t*)0x7fff001fed66 = 0x19;
    *(uint8_t*)0x7fff001fed65 = 0xa2;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x1d;
    *(uint8_t*)0x7fff001fed62 = 0x8b;
    *(uint8_t*)0x7fff001fed61 = 0xf9;
    *(uint64_t*)0x7fff001fed60 = v3057;

    // 0x180858032: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t370;
    *(uint8_t*)0x7fff001fed8e = t371;
    *(uint8_t*)0x7fff001fed8d = t372;
    *(uint8_t*)0x7fff001fed8c = t373;
    *(uint8_t*)0x7fff001fed8b = t374;
    *(uint8_t*)0x7fff001fed8a = t375;
    *(uint8_t*)0x7fff001fed89 = t376;
    *(uint64_t*)0x7fff001fed88 = v3070;

    // 0x18085803e: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t377;
    *(uint8_t*)0x7fff001fedc6 = t378;
    *(uint8_t*)0x7fff001fedc5 = t379;
    *(uint8_t*)0x7fff001fedc4 = t380;
    *(uint8_t*)0x7fff001fedc3 = t381;
    *(uint8_t*)0x7fff001fedc2 = t382;
    *(uint8_t*)0x7fff001fedc1 = t383;
    *(uint64_t*)0x7fff001fedc0 = v3083;

    // 0x180858047: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v3096;

    // 0x180858056: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t384;
    *(uint8_t*)0x7fff001fed96 = t385;
    *(uint8_t*)0x7fff001fed95 = t386;
    *(uint8_t*)0x7fff001fed94 = t387;
    *(uint8_t*)0x7fff001fed93 = t388;
    *(uint8_t*)0x7fff001fed92 = t389;
    *(uint8_t*)0x7fff001fed91 = t390;
    *(uint64_t*)0x7fff001fed90 = v3109;

    // 0x180858065: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t391;
    *(uint8_t*)0x7fff001fee1e = t392;
    *(uint8_t*)0x7fff001fee1d = t393;
    *(uint8_t*)0x7fff001fee1c = t394;
    *(uint8_t*)0x7fff001fee1b = t395;
    *(uint8_t*)0x7fff001fee1a = t396;
    *(uint8_t*)0x7fff001fee19 = t397;
    *(uint64_t*)0x7fff001fee18 = v3122;

    // 0x180858071: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t398;
    *(uint8_t*)0x7fff001fecee = t399;
    *(uint8_t*)0x7fff001feced = t400;
    *(uint8_t*)0x7fff001fecec = t401;
    *(uint8_t*)0x7fff001feceb = t402;
    *(uint8_t*)0x7fff001fecea = t403;
    *(uint8_t*)0x7fff001fece9 = t404;
    *(uint64_t*)0x7fff001fece8 = v3135;

    // 0x180858080: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t405;
    *(uint8_t*)0x7fff001fedee = t406;
    *(uint8_t*)0x7fff001feded = t407;
    *(uint8_t*)0x7fff001fedec = t408;
    *(uint8_t*)0x7fff001fedeb = t409;
    *(uint8_t*)0x7fff001fedea = t410;
    *(uint8_t*)0x7fff001fede9 = t411;
    *(uint64_t*)0x7fff001fede8 = v3148;

    // 0x18085808c: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t412;
    *(uint8_t*)0x7fff001fed86 = t413;
    *(uint8_t*)0x7fff001fed85 = t414;
    *(uint8_t*)0x7fff001fed84 = t415;
    *(uint8_t*)0x7fff001fed83 = t416;
    *(uint8_t*)0x7fff001fed82 = t417;
    *(uint8_t*)0x7fff001fed81 = t418;
    *(uint64_t*)0x7fff001fed80 = v3161;

    // 0x18085809b: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3174;

    // 0x1808580a7: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t419;
    *(uint8_t*)0x7fff001fed6e = t420;
    *(uint8_t*)0x7fff001fed6d = t421;
    *(uint8_t*)0x7fff001fed6c = t422;
    *(uint8_t*)0x7fff001fed6b = t423;
    *(uint8_t*)0x7fff001fed6a = t424;
    *(uint8_t*)0x7fff001fed69 = t425;
    *(uint64_t*)0x7fff001fed68 = v3187;

    // 0x1808580bb: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0xe;
    *(uint8_t*)0x7fff001ff0ba = 0xac;
    *(uint8_t*)0x7fff001ff0b9 = 0x91;
    *(uint64_t*)0x7fff001ff0b8 = v3035;

    // 0x180858150: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3354;

    // 0x180858157: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0xa8;
    *(uint8_t*)0x7fff001fed36 = 0xc0;
    *(uint8_t*)0x7fff001fed35 = 0xac;
    *(uint8_t*)0x7fff001fed34 = 0x66;
    *(uint8_t*)0x7fff001fed33 = 0x57;
    *(uint8_t*)0x7fff001fed32 = 0x97;
    *(uint8_t*)0x7fff001fed31 = 0xdf;
    *(uint64_t*)0x7fff001fed30 = v3372;

    // 0x180858161: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t426;
    *(uint8_t*)0x7fff001fed3e = t427;
    *(uint8_t*)0x7fff001fed3d = t428;
    *(uint8_t*)0x7fff001fed3c = t429;
    *(uint8_t*)0x7fff001fed3b = t430;
    *(uint8_t*)0x7fff001fed3a = t431;
    *(uint8_t*)0x7fff001fed39 = t432;
    *(uint64_t*)0x7fff001fed38 = v3391;

    // 0x180858175: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xae;
    *(uint8_t*)0x7fff001fed0e = 0xb8;
    *(uint8_t*)0x7fff001fed0d = 0x2e;
    *(uint8_t*)0x7fff001fed0c = 0xd5;
    *(uint8_t*)0x7fff001fed0b = 0x6a;
    *(uint8_t*)0x7fff001fed0a = 0xc6;
    *(uint8_t*)0x7fff001fed09 = 0x91;
    *(uint64_t*)0x7fff001fed08 = v3412;

    // 0x18085817f: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x51;
    *(uint8_t*)0x7fff001fed1e = 0x47;
    *(uint8_t*)0x7fff001fed1d = 0x51;
    *(uint8_t*)0x7fff001fed1c = 0x2b;
    *(uint8_t*)0x7fff001fed1b = 0x95;
    *(uint8_t*)0x7fff001fed1a = 0x19;
    *(uint8_t*)0x7fff001fed19 = 0x7e;
    *(uint64_t*)0x7fff001fed18 = v3430;

    // 0x180858189: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t433;
    *(uint8_t*)0x7fff001fee06 = t434;
    *(uint8_t*)0x7fff001fee05 = t435;
    *(uint8_t*)0x7fff001fee04 = t436;
    *(uint8_t*)0x7fff001fee03 = t437;
    *(uint8_t*)0x7fff001fee02 = t438;
    *(uint8_t*)0x7fff001fee01 = t439;
    *(uint64_t*)0x7fff001fee00 = v3449;

    // 0x18085819f: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3476;

    // 0x1808581b0: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x1808581b7: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3512;

    // 0x1808581c2: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3530;

    // 0x1808581d0: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3468;

    // 0x1808581df: lea r8d, [rsi + 0x34]
    *(bytes<0>*)<sym> = t440;

    // 0x1808581e8: and r8d, eax
    *(bytes<0>*)<sym> = t441;

    // 0x1808581f5: cmp r8d, 0x34
    *(bytes<0>*)<sym> = t442;

    // 0x1808581fd: add ecx, r10d
    *(bytes<0>*)<sym> = t443;

    // 0x180858211: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x18085821b: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t444;

    // 0x180858225: and r12d, r10d
    *(bytes<0>*)<sym> = t445;

    // 0x180858228: add r12d, r15d
    *(bytes<0>*)<sym> = t446;

    // 0x1808582fd: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3927;

    // 0x180858312: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x7a;
    *(uint8_t*)0x7fff001fecde = 0x19;
    *(uint8_t*)0x7fff001fecdd = 0xe;
    *(uint8_t*)0x7fff001fecdc = 0xb6;
    *(uint8_t*)0x7fff001fecdb = 0x51;
    *(uint8_t*)0x7fff001fecda = 0xd0;
    *(uint8_t*)0x7fff001fecd9 = 0x1e;
    *(uint64_t*)0x7fff001fecd8 = v3963;

    // 0x18085833b: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4014;

    // 0x18085834c: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3762;

    // 0x18085838a: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4112;

    // 0x1808583c1: mov qword ptr [rcx + r14], r11
    *(uint64_t*)0x180340f70 = v3570;

    // 0x1808583db: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808583e6: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4229;

    // 0x1808583fb: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4246;

    // 0x1808584b6: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t447;
    *(uint8_t*)0x7fff001fedd6 = t448;
    *(uint8_t*)0x7fff001fedd5 = t449;
    *(uint8_t*)0x7fff001fedd4 = t450;
    *(uint8_t*)0x7fff001fedd3 = t451;
    *(uint8_t*)0x7fff001fedd2 = t452;
    *(uint8_t*)0x7fff001fedd1 = t453;
    *(uint64_t*)0x7fff001fedd0 = v4466;

    // 0x1808584f9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t454;
    *(uint8_t*)0x7fff001fedde = t455;
    *(uint8_t*)0x7fff001feddd = t456;
    *(uint8_t*)0x7fff001feddc = t457;
    *(uint8_t*)0x7fff001feddb = t458;
    *(uint8_t*)0x7fff001fedda = t459;
    *(uint8_t*)0x7fff001fedd9 = t460;
    *(uint64_t*)0x7fff001fedd8 = v4546;

    // 0x180858505: and ecx, edx
    *(bytes<0>*)<sym> = t461;

    // 0x18085850a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t462;
    *(uint8_t*)0x7fff001fed26 = t463;
    *(uint8_t*)0x7fff001fed25 = t464;
    *(uint8_t*)0x7fff001fed24 = t465;
    *(uint8_t*)0x7fff001fed23 = t466;
    *(uint8_t*)0x7fff001fed22 = t467;
    *(uint8_t*)0x7fff001fed21 = t468;
    *(uint64_t*)0x7fff001fed20 = v4569;

    // 0x180858615: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4883;

    // 0x180858630: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4227;

    // 0x18085866b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808586a2: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v5050;

    // 0x1808587b4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf43e889d67835e79;

    // 0x1808587ca: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5397;

    // 0x180858800: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0xfb;
    *(uint8_t*)0x7fff001fed46 = 0xc4;
    *(uint8_t*)0x7fff001fed45 = 0xac;
    *(uint8_t*)0x7fff001fed44 = 0x61;
    *(uint8_t*)0x7fff001fed43 = 0x71;
    *(uint8_t*)0x7fff001fed42 = 0xf1;
    *(uint8_t*)0x7fff001fed41 = 0x90;
    *(uint64_t*)0x7fff001fed40 = v5468;

    // 0x18085880d: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t469;
    *(uint8_t*)0x7fff001fedce = t470;
    *(uint8_t*)0x7fff001fedcd = t471;
    *(uint8_t*)0x7fff001fedcc = t472;
    *(uint8_t*)0x7fff001fedcb = t473;
    *(uint8_t*)0x7fff001fedca = t474;
    *(uint8_t*)0x7fff001fedc9 = t475;
    *(uint64_t*)0x7fff001fedc8 = v4900;

    // 0x1808588fa: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v5759;

    // 0x180858948: cmp r13, rcx
    *(bytes<0>*)<sym> = t476;

    // 0x18085897b: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v5911;

    // 0x180858989: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t477;
    *(uint8_t*)0x7fff001fed4e = t478;
    *(uint8_t*)0x7fff001fed4d = t479;
    *(uint8_t*)0x7fff001fed4c = t480;
    *(uint8_t*)0x7fff001fed4b = t481;
    *(uint8_t*)0x7fff001fed4a = t482;
    *(uint8_t*)0x7fff001fed49 = t483;
    *(uint64_t*)0x7fff001fed48 = v5940;

    // 0x1808589c7: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t484;
    *(uint8_t*)0x7fff001fedce = t485;
    *(uint8_t*)0x7fff001fedcd = t486;
    *(uint8_t*)0x7fff001fedcc = t487;
    *(uint8_t*)0x7fff001fedcb = t488;
    *(uint8_t*)0x7fff001fedca = t489;
    *(uint8_t*)0x7fff001fedc9 = t490;
    *(uint64_t*)0x7fff001fedc8 = v6046;

    // 0x180858a81: and r14d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t491;

    // 0x180858a8c: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t492;
    *(uint8_t*)0x7fff001fee1e = t493;
    *(uint8_t*)0x7fff001fee1d = t494;
    *(uint8_t*)0x7fff001fee1c = t495;
    *(uint8_t*)0x7fff001fee1b = t496;
    *(uint8_t*)0x7fff001fee1a = t497;
    *(uint8_t*)0x7fff001fee19 = t498;
    *(uint64_t*)0x7fff001fee18 = v6259;

    // 0x180858ab8: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v6315;

    // 0x180858acd: cmp edi, r12d
    *(bytes<0>*)<sym> = 0xffffffb0;

    // 0x180858ae8: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v6403;

    // 0x180858af5: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180858afd: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180858b5c: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v6595;

    // 0x180858b8e: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v6239;

    // 0x180858bff: or ebx, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x180858c02: cmp rdx, rdi
    *(bytes<0>*)<sym> = t500;

    // 0x180858c05: adc r11d, r9d
    *(bytes<0>*)<sym> = t501;

    // 0x180858c0b: cmp rdx, rax
    *(bytes<0>*)<sym> = v6755;

    // 0x180858c0e: sbb r11d, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x180858c18: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t503;
    *(uint8_t*)0x7fff001fed9e = t504;
    *(uint8_t*)0x7fff001fed9d = t505;
    *(uint8_t*)0x7fff001fed9c = t506;
    *(uint8_t*)0x7fff001fed9b = t507;
    *(uint8_t*)0x7fff001fed9a = t508;
    *(uint8_t*)0x7fff001fed99 = t509;
    *(uint64_t*)0x7fff001fed98 = v6838;

    // 0x180858c60: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t510;
    *(uint8_t*)0x7fff001fedbe = t511;
    *(uint8_t*)0x7fff001fedbd = t512;
    *(uint8_t*)0x7fff001fedbc = t513;
    *(uint8_t*)0x7fff001fedbb = t514;
    *(uint8_t*)0x7fff001fedba = t515;
    *(uint8_t*)0x7fff001fedb9 = t516;
    *(uint64_t*)0x7fff001fedb8 = v6940;

    // 0x180858c88: and eax, r14d
    *(bytes<0>*)<sym> = t517;

    // 0x180858c8b: add eax, eax
    *(bytes<0>*)<sym> = t518;

    // 0x180858c8d: lea r8d, [r11 + r14]
    *(bytes<0>*)<sym> = t519;

    // 0x180858c94: sub r8d, eax
    *(bytes<0>*)<sym> = t520;

    // 0x180858ca5: and r10d, eax
    *(bytes<0>*)<sym> = t521;

    // 0x180858cb9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t522;
    *(uint8_t*)0x7fff001fee06 = t523;
    *(uint8_t*)0x7fff001fee05 = t524;
    *(uint8_t*)0x7fff001fee04 = t525;
    *(uint8_t*)0x7fff001fee03 = t526;
    *(uint8_t*)0x7fff001fee02 = t527;
    *(uint8_t*)0x7fff001fee01 = t528;
    *(uint64_t*)0x7fff001fee00 = v7043;

    // 0x180858cc5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t529;
    *(uint8_t*)0x7fff001fee1e = t530;
    *(uint8_t*)0x7fff001fee1d = t531;
    *(uint8_t*)0x7fff001fee1c = t532;
    *(uint8_t*)0x7fff001fee1b = t533;
    *(uint8_t*)0x7fff001fee1a = t534;
    *(uint8_t*)0x7fff001fee19 = t535;
    *(uint64_t*)0x7fff001fee18 = v7064;

    // 0x180858cd3: and edx, eax
    *(bytes<0>*)<sym> = t536;

    // 0x180858cd5: and r8d, eax
    *(bytes<0>*)<sym> = t537;

    // 0x180858cf2: add r9d, eax
    *(bytes<0>*)<sym> = t538;

    // 0x180858cf7: cmp esi, edx
    *(bytes<0>*)<sym> = t539;

    // 0x180858cfe: cmp r8d, edx
    *(bytes<0>*)<sym> = t540;

    // 0x180858d05: add r9d, ecx
    *(bytes<0>*)<sym> = t541;

    // 0x180858d0b: sub r9d, r10d
    *(bytes<0>*)<sym> = t542;

    // 0x180858d0e: sub r9d, esi
    *(bytes<0>*)<sym> = t543;

    // 0x180858d29: and r14d, r11d
    *(bytes<0>*)<sym> = t544;

    // 0x180858d2c: and edx, r13d
    *(bytes<0>*)<sym> = t545;

    // 0x180858d2f: and r15d, r13d
    *(bytes<0>*)<sym> = t546;

    // 0x180858d3d: cmp edi, edx
    *(bytes<0>*)<sym> = t547;

    // 0x180858d43: add eax, ecx
    *(bytes<0>*)<sym> = t548;

    // 0x180858d47: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t549;

    // 0x180858d50: and edi, ecx
    *(bytes<0>*)<sym> = t550;

    // 0x180858d52: or edi, r11d
    *(bytes<0>*)<sym> = t551;

    // 0x180858d57: cmp r15d, edx
    *(bytes<0>*)<sym> = t552;

    // 0x180858d6f: mov byte ptr [rdx + rcx], r11b
    *(uint8_t*)0x7fff001fed58 = 0xe5;

    // 0x180858d73: add r10d, esi
    *(bytes<0>*)<sym> = t553;

    // 0x180858d76: neg r10d
    *(bytes<0>*)<sym> = t554;

    // 0x180858d7b: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t555;

    // 0x180858d85: and ecx, esi
    *(bytes<0>*)<sym> = t556;

    // 0x180858d87: or ecx, eax
    *(bytes<0>*)<sym> = t557;

    // 0x180858d89: add ecx, r14d
    *(bytes<0>*)<sym> = t558;

    // 0x180858d8c: add ebx, r9d
    *(bytes<0>*)<sym> = t559;

    // 0x180858d8f: add ebx, edi
    *(bytes<0>*)<sym> = t560;

    // 0x180858d91: sub ebx, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x180858e3b: mov r11d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t562;

    // 0x180858ed5: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x180858efa: cmp edi, r13d
    *(bytes<0>*)<sym> = 0xffe00040;

    // 0x180858f13: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t563;
    *(uint8_t*)0x7fff001fee06 = t564;
    *(uint8_t*)0x7fff001fee05 = t565;
    *(uint8_t*)0x7fff001fee04 = t566;
    *(uint8_t*)0x7fff001fee03 = t567;
    *(uint8_t*)0x7fff001fee02 = t568;
    *(uint8_t*)0x7fff001fee01 = t569;
    *(uint64_t*)0x7fff001fee00 = v7900;

    // 0x180858f1e: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = t563;
    *(uint8_t*)0x7fff001fee46 = t564;
    *(uint8_t*)0x7fff001fee45 = t565;
    *(uint8_t*)0x7fff001fee44 = t566;
    *(uint8_t*)0x7fff001fee43 = t567;
    *(uint8_t*)0x7fff001fee42 = t568;
    *(uint8_t*)0x7fff001fee41 = t569;
    *(uint64_t*)0x7fff001fee40 = v7900;

    // 0x180858f21: mov qword ptr [rax + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t570;
    *(uint8_t*)0x7fff001fee7e = t571;
    *(uint8_t*)0x7fff001fee7d = t572;
    *(uint8_t*)0x7fff001fee7c = t573;
    *(uint8_t*)0x7fff001fee7b = t574;
    *(uint8_t*)0x7fff001fee7a = t575;
    *(uint8_t*)0x7fff001fee79 = t576;
    *(uint64_t*)0x7fff001fee78 = v6617;

    // 0x180858f29: mov qword ptr [rax + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t577;
    *(uint8_t*)0x7fff001feebe = t578;
    *(uint8_t*)0x7fff001feebd = t579;
    *(uint8_t*)0x7fff001feebc = t580;
    *(uint8_t*)0x7fff001feebb = t581;
    *(uint8_t*)0x7fff001feeba = t582;
    *(uint8_t*)0x7fff001feeb9 = t583;
    *(uint64_t*)0x7fff001feeb8 = v7937;

    // 0x180858f2d: mov qword ptr [rax + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t584;
    *(uint8_t*)0x7fff001feec6 = t585;
    *(uint8_t*)0x7fff001feec5 = t586;
    *(uint8_t*)0x7fff001feec4 = t587;
    *(uint8_t*)0x7fff001feec3 = t588;
    *(uint8_t*)0x7fff001feec2 = t589;
    *(uint8_t*)0x7fff001feec1 = t590;
    *(uint64_t*)0x7fff001feec0 = v7637;

    // 0x180858f34: mov qword ptr [rax + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t591;
    *(uint8_t*)0x7fff001fef0e = t592;
    *(uint8_t*)0x7fff001fef0d = t593;
    *(uint8_t*)0x7fff001fef0c = t594;
    *(uint8_t*)0x7fff001fef0b = t595;
    *(uint8_t*)0x7fff001fef0a = t596;
    *(uint8_t*)0x7fff001fef09 = t597;
    *(uint64_t*)0x7fff001fef08 = v7662;

    // 0x180858f3f: mov qword ptr [rax + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t598;
    *(uint8_t*)0x7fff001fef66 = t599;
    *(uint8_t*)0x7fff001fef65 = t600;
    *(uint8_t*)0x7fff001fef64 = t601;
    *(uint8_t*)0x7fff001fef63 = t602;
    *(uint8_t*)0x7fff001fef62 = t603;
    *(uint8_t*)0x7fff001fef61 = t604;
    *(uint64_t*)0x7fff001fef60 = v7713;

    // 0x180858f4b: test r15d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x1fffc0;

    // 0x180858fd2: mov qword ptr [r10 + 0x170], r8
    *(uint64_t*)0x7fff001fefb0 = v8189;

    // 0x180859188: mov qword ptr [r12 + 0x178], r13
    *(uint8_t*)0x7fff001fefbf = t605;
    *(uint8_t*)0x7fff001fefbe = t606;
    *(uint8_t*)0x7fff001fefbd = t607;
    *(uint8_t*)0x7fff001fefbc = t608;
    *(uint8_t*)0x7fff001fefbb = t609;
    *(uint8_t*)0x7fff001fefba = t610;
    *(uint8_t*)0x7fff001fefb9 = t611;
    *(uint64_t*)0x7fff001fefb8 = v8633;

    // 0x1808591cc: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8714;

    // 0x1803b16c7: call 0x180177340
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x16;
    *(uint64_t*)0x7fff001feff8 = 0x1803b16cc;

    // 0x180391f03: call 0x1803902dd
    *(uint64_t*)0x7fff001fee30 = 0x180391f08;

    // 0x1803902dd: mov qword ptr [rsp + 8], rdi
    *(uint8_t*)0x7fff001fee3f = t612;
    *(uint8_t*)0x7fff001fee3e = t613;
    *(uint8_t*)0x7fff001fee3d = t614;
    *(uint8_t*)0x7fff001fee3c = t615;
    *(uint8_t*)0x7fff001fee3b = t616;
    *(uint8_t*)0x7fff001fee3a = t617;
    *(uint8_t*)0x7fff001fee39 = t618;
    *(uint64_t*)0x7fff001fee38 = v8883;

    // 0x1803902e2: push rax
    *(uint64_t*)0x7fff001fee28 = v8937;

    // 0x1803902e5: mov qword ptr [rsp + 0x18], rax
    *(uint64_t*)0x7fff001fee40 = v9011;

    // 0x1803902eb: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x1803902f0: movups xmmword ptr [rsp + 0x28], xmm3
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x1803902f5: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee6f = t619;
    *(uint8_t*)0x7fff001fee6e = t620;
    *(uint8_t*)0x7fff001fee6d = t621;
    *(uint8_t*)0x7fff001fee6c = t622;
    *(uint8_t*)0x7fff001fee6b = t623;
    *(uint8_t*)0x7fff001fee6a = t624;
    *(uint8_t*)0x7fff001fee69 = t625;
    *(uint64_t*)0x7fff001fee68 = v8889;

    // 0x1803903eb: push rax
    *(uint64_t*)0x7fff001fee20 = v9025;

    // 0x1803903ec: push rbx
    *(uint8_t*)0x7fff001fee1f = t626;
    *(uint8_t*)0x7fff001fee1e = t627;
    *(uint8_t*)0x7fff001fee1d = t628;
    *(uint8_t*)0x7fff001fee1c = t629;
    *(uint8_t*)0x7fff001fee1b = t630;
    *(uint8_t*)0x7fff001fee1a = t631;
    *(uint8_t*)0x7fff001fee19 = t632;
    *(uint64_t*)0x7fff001fee18 = v8917;

    // 0x1803903fd: mov qword ptr [rsp + 0x68], rbx
    *(uint64_t*)0x7fff001fee80 = v9136;

    // 0x180390305: movups xmmword ptr [rsp + 0x58], xmm8
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x18039030b: movups xmmword ptr [rsp + 0x68], xmm7
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390310: mov qword ptr [rsp + 0x78], rcx
    *(uint8_t*)0x7fff001feeaf = t633;
    *(uint8_t*)0x7fff001feeae = t634;
    *(uint8_t*)0x7fff001feead = t635;
    *(uint8_t*)0x7fff001feeac = t636;
    *(uint8_t*)0x7fff001feeab = t637;
    *(uint8_t*)0x7fff001feeaa = t638;
    *(uint8_t*)0x7fff001feea9 = t639;
    *(uint64_t*)0x7fff001feea8 = v8897;

    // 0x180390315: mov qword ptr [rsp + 0x80], rdx
    *(uint8_t*)0x7fff001feeb7 = t640;
    *(uint8_t*)0x7fff001feeb6 = t641;
    *(uint8_t*)0x7fff001feeb5 = t642;
    *(uint8_t*)0x7fff001feeb4 = t643;
    *(uint8_t*)0x7fff001feeb3 = t644;
    *(uint8_t*)0x7fff001feeb2 = t645;
    *(uint8_t*)0x7fff001feeb1 = t646;
    *(uint64_t*)0x7fff001feeb0 = v8899;

    // 0x18039031d: mov qword ptr [rsp + 0x88], r11
    *(uint64_t*)0x7fff001feeb8 = v8901;

    // 0x18039032e: mov qword ptr [rsp + 0xa0], r15
    *(uint8_t*)0x7fff001feed7 = t647;
    *(uint8_t*)0x7fff001feed6 = t648;
    *(uint8_t*)0x7fff001feed5 = t649;
    *(uint8_t*)0x7fff001feed4 = t650;
    *(uint8_t*)0x7fff001feed3 = t651;
    *(uint8_t*)0x7fff001feed2 = t652;
    *(uint8_t*)0x7fff001feed1 = t653;
    *(uint64_t*)0x7fff001feed0 = v8905;

    // 0x180390336: movups xmmword ptr [rsp + 0xa8], xmm13
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x18039033f: mov qword ptr [rsp + 0xb8], r14
    *(uint8_t*)0x7fff001feeef = t654;
    *(uint8_t*)0x7fff001feeee = t655;
    *(uint8_t*)0x7fff001feeed = t656;
    *(uint8_t*)0x7fff001feeec = t657;
    *(uint8_t*)0x7fff001feeeb = t658;
    *(uint8_t*)0x7fff001feeea = t659;
    *(uint8_t*)0x7fff001feee9 = t660;
    *(uint64_t*)0x7fff001feee8 = v8909;

    // 0x180390347: push rax
    *(uint64_t*)0x7fff001fee28 = v9152;

    // 0x180390350: mov qword ptr [rsp + 0xc8], rax
    *(uint64_t*)0x7fff001feef0 = v9300;

    // 0x180390359: mov qword ptr [rsp + 0xc8], r9
    *(uint8_t*)0x7fff001feeff = t661;
    *(uint8_t*)0x7fff001feefe = t662;
    *(uint8_t*)0x7fff001feefd = t663;
    *(uint8_t*)0x7fff001feefc = t664;
    *(uint8_t*)0x7fff001feefb = t665;
    *(uint8_t*)0x7fff001feefa = t666;
    *(uint8_t*)0x7fff001feef9 = t667;
    *(uint64_t*)0x7fff001feef8 = v8911;

    // 0x180390372: mov qword ptr [rsp + 0xf0], rbx
    *(uint8_t*)0x7fff001fef27 = t668;
    *(uint8_t*)0x7fff001fef26 = t669;
    *(uint8_t*)0x7fff001fef25 = t670;
    *(uint8_t*)0x7fff001fef24 = t671;
    *(uint8_t*)0x7fff001fef23 = t672;
    *(uint8_t*)0x7fff001fef22 = t673;
    *(uint8_t*)0x7fff001fef21 = t674;
    *(uint64_t*)0x7fff001fef20 = v9149;

    // 0x18039037a: mov qword ptr [rsp + 0xf8], r12
    *(uint64_t*)0x7fff001fef28 = v8919;

    // 0x180390382: movups xmmword ptr [rsp + 0x100], xmm15
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18039038b: movups xmmword ptr [rsp + 0x110], xmm5
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x180390393: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef57 = t675;
    *(uint8_t*)0x7fff001fef56 = t676;
    *(uint8_t*)0x7fff001fef55 = t677;
    *(uint8_t*)0x7fff001fef54 = t678;
    *(uint8_t*)0x7fff001fef53 = t679;
    *(uint8_t*)0x7fff001fef52 = t680;
    *(uint8_t*)0x7fff001fef51 = t681;
    *(uint64_t*)0x7fff001fef50 = v8925;

    // 0x18039039b: movups xmmword ptr [rsp + 0x128], xmm9
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x1803903a4: mov qword ptr [rsp + 0x138], r13
    *(uint8_t*)0x7fff001fef6f = t682;
    *(uint8_t*)0x7fff001fef6e = t683;
    *(uint8_t*)0x7fff001fef6d = t684;
    *(uint8_t*)0x7fff001fef6c = t685;
    *(uint8_t*)0x7fff001fef6b = t686;
    *(uint8_t*)0x7fff001fef6a = t687;
    *(uint8_t*)0x7fff001fef69 = t688;
    *(uint64_t*)0x7fff001fef68 = v8929;

    // 0x1803903ac: movups xmmword ptr [rsp + 0x140], xmm1
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x1803903b4: movups xmmword ptr [rsp + 0x150], xmm6
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x1803903bc: movups xmmword ptr [rsp + 0x160], xmm12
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

    // 0x1803903c5: mov qword ptr [rsp + 0x170], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x7f;
    *(uint8_t*)0x7fff001fefa4 = 0xff;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x1f;
    *(uint8_t*)0x7fff001fefa1 = 0xf0;
    *(uint64_t*)0x7fff001fefa0 = v9313;

    // 0x1803903cd: mov qword ptr [rsp + 0x178], rbp
    *(uint8_t*)0x7fff001fefaf = t689;
    *(uint8_t*)0x7fff001fefae = t690;
    *(uint8_t*)0x7fff001fefad = t691;
    *(uint8_t*)0x7fff001fefac = t692;
    *(uint8_t*)0x7fff001fefab = t693;
    *(uint8_t*)0x7fff001fefaa = t694;
    *(uint8_t*)0x7fff001fefa9 = t695;
    *(uint64_t*)0x7fff001fefa8 = v8939;

    // 0x1803903d5: movups xmmword ptr [rsp + 0x180], xmm0
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x1803903dd: mov qword ptr [rsp + 0x190], r10
    *(uint64_t*)0x7fff001fefc0 = v8943;

    // 0x18002219b: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v9608;

    // 0x180393960: test rax, rax
    *(bytes<0>*)<sym> = v9630;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t696;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v9015;
    *(uint8_t*)0x7fff001fedae = v9016;
    *(uint8_t*)0x7fff001fedad = v9017;
    *(uint8_t*)0x7fff001fedac = v9018;
    *(uint8_t*)0x7fff001fedab = v9019;
    *(uint8_t*)0x7fff001fedaa = v9020;
    *(uint8_t*)0x7fff001feda9 = v9021;
    *(uint8_t*)0x7fff001feda7 = v8977;
    *(uint8_t*)0x7fff001feda6 = v8978;
    *(uint8_t*)0x7fff001feda5 = v8979;
    *(uint8_t*)0x7fff001feda4 = v8980;
    *(uint8_t*)0x7fff001feda3 = v8981;
    *(uint8_t*)0x7fff001feda2 = v8982;
    *(uint8_t*)0x7fff001feda1 = v8983;
    *(uint128_t*)0x7fff001feda0 = v9663;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t697;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v9086;
    *(uint8_t*)0x7fff001fedde = v9087;
    *(uint8_t*)0x7fff001feddd = v9088;
    *(uint8_t*)0x7fff001feddc = v9089;
    *(uint8_t*)0x7fff001feddb = v9090;
    *(uint8_t*)0x7fff001fedda = v9091;
    *(uint8_t*)0x7fff001fedd9 = v9092;
    *(uint8_t*)0x7fff001fedd7 = v9067;
    *(uint8_t*)0x7fff001fedd6 = v9068;
    *(uint8_t*)0x7fff001fedd5 = v9069;
    *(uint8_t*)0x7fff001fedd4 = v9070;
    *(uint8_t*)0x7fff001fedd3 = v9071;
    *(uint8_t*)0x7fff001fedd2 = v9072;
    *(uint8_t*)0x7fff001fedd1 = v9073;
    *(uint128_t*)0x7fff001fedd0 = v9778;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x7f;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xb6;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x17fffb6690000000000000000;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t698;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v9207;
    *(uint8_t*)0x7fff001fee1e = v9208;
    *(uint8_t*)0x7fff001fee1d = v9209;
    *(uint8_t*)0x7fff001fee1c = v9210;
    *(uint8_t*)0x7fff001fee1b = v9211;
    *(uint8_t*)0x7fff001fee1a = v9212;
    *(uint8_t*)0x7fff001fee19 = v9213;
    *(uint8_t*)0x7fff001fee17 = v9196;
    *(uint8_t*)0x7fff001fee16 = v9197;
    *(uint8_t*)0x7fff001fee15 = v9198;
    *(uint8_t*)0x7fff001fee14 = v9199;
    *(uint8_t*)0x7fff001fee13 = v9200;
    *(uint8_t*)0x7fff001fee12 = v9201;
    *(uint8_t*)0x7fff001fee11 = v9202;
    *(uint128_t*)0x7fff001fee10 = v9931;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t699;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v9248;
    *(uint8_t*)0x7fff001fee3e = v9249;
    *(uint8_t*)0x7fff001fee3d = v9250;
    *(uint8_t*)0x7fff001fee3c = v9251;
    *(uint8_t*)0x7fff001fee3b = v9252;
    *(uint8_t*)0x7fff001fee3a = v9253;
    *(uint8_t*)0x7fff001fee39 = v9254;
    *(uint8_t*)0x7fff001fee37 = v9229;
    *(uint8_t*)0x7fff001fee36 = v9230;
    *(uint8_t*)0x7fff001fee35 = v9231;
    *(uint8_t*)0x7fff001fee34 = v9232;
    *(uint8_t*)0x7fff001fee33 = v9233;
    *(uint8_t*)0x7fff001fee32 = v9234;
    *(uint8_t*)0x7fff001fee31 = v9235;
    *(uint128_t*)0x7fff001fee30 = v10008;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t700;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v9303;
    *(uint8_t*)0x7fff001fee5e = v9304;
    *(uint8_t*)0x7fff001fee5d = v9305;
    *(uint8_t*)0x7fff001fee5c = v9306;
    *(uint8_t*)0x7fff001fee5b = v9307;
    *(uint8_t*)0x7fff001fee5a = v9308;
    *(uint8_t*)0x7fff001fee59 = v9309;
    *(uint8_t*)0x7fff001fee57 = v9278;
    *(uint8_t*)0x7fff001fee56 = v9279;
    *(uint8_t*)0x7fff001fee55 = v9280;
    *(uint8_t*)0x7fff001fee54 = v9281;
    *(uint8_t*)0x7fff001fee53 = v9282;
    *(uint8_t*)0x7fff001fee52 = v9283;
    *(uint8_t*)0x7fff001fee51 = v9284;
    *(uint128_t*)0x7fff001fee50 = v10085;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t701;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v9336;
    *(uint8_t*)0x7fff001fee6e = v9337;
    *(uint8_t*)0x7fff001fee6d = v9338;
    *(uint8_t*)0x7fff001fee6c = v9339;
    *(uint8_t*)0x7fff001fee6b = v9340;
    *(uint8_t*)0x7fff001fee6a = v9341;
    *(uint8_t*)0x7fff001fee69 = v9342;
    *(uint8_t*)0x7fff001fee67 = v9317;
    *(uint8_t*)0x7fff001fee66 = v9318;
    *(uint8_t*)0x7fff001fee65 = v9319;
    *(uint8_t*)0x7fff001fee64 = v9320;
    *(uint8_t*)0x7fff001fee63 = v9321;
    *(uint8_t*)0x7fff001fee62 = v9322;
    *(uint8_t*)0x7fff001fee61 = v9323;
    *(uint128_t*)0x7fff001fee60 = v10124;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t702;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v9366;
    *(uint8_t*)0x7fff001fee8e = v9367;
    *(uint8_t*)0x7fff001fee8d = v9368;
    *(uint8_t*)0x7fff001fee8c = v9369;
    *(uint8_t*)0x7fff001fee8b = v9370;
    *(uint8_t*)0x7fff001fee8a = v9371;
    *(uint8_t*)0x7fff001fee89 = v9372;
    *(uint8_t*)0x7fff001fee87 = v9347;
    *(uint8_t*)0x7fff001fee86 = v9348;
    *(uint8_t*)0x7fff001fee85 = v9349;
    *(uint8_t*)0x7fff001fee84 = v9350;
    *(uint8_t*)0x7fff001fee83 = v9351;
    *(uint8_t*)0x7fff001fee82 = v9352;
    *(uint8_t*)0x7fff001fee81 = v9353;
    *(uint128_t*)0x7fff001fee80 = v10201;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x600000000400;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t703;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v9426;
    *(uint8_t*)0x7fff001feebe = v9427;
    *(uint8_t*)0x7fff001feebd = v9428;
    *(uint8_t*)0x7fff001feebc = v9429;
    *(uint8_t*)0x7fff001feebb = v9430;
    *(uint8_t*)0x7fff001feeba = v9431;
    *(uint8_t*)0x7fff001feeb9 = v9432;
    *(uint8_t*)0x7fff001feeb7 = v9407;
    *(uint8_t*)0x7fff001feeb6 = v9408;
    *(uint8_t*)0x7fff001feeb5 = v9409;
    *(uint8_t*)0x7fff001feeb4 = v9410;
    *(uint8_t*)0x7fff001feeb3 = v9411;
    *(uint8_t*)0x7fff001feeb2 = v9412;
    *(uint8_t*)0x7fff001feeb1 = v9413;
    *(uint128_t*)0x7fff001feeb0 = v10316;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t704;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v9475;
    *(uint8_t*)0x7fff001feede = v9476;
    *(uint8_t*)0x7fff001feedd = v9477;
    *(uint8_t*)0x7fff001feedc = v9478;
    *(uint8_t*)0x7fff001feedb = v9479;
    *(uint8_t*)0x7fff001feeda = v9480;
    *(uint8_t*)0x7fff001feed9 = v9481;
    *(uint8_t*)0x7fff001feed7 = v9456;
    *(uint8_t*)0x7fff001feed6 = v9457;
    *(uint8_t*)0x7fff001feed5 = v9458;
    *(uint8_t*)0x7fff001feed4 = v9459;
    *(uint8_t*)0x7fff001feed3 = v9460;
    *(uint8_t*)0x7fff001feed2 = v9461;
    *(uint8_t*)0x7fff001feed1 = v9462;
    *(uint128_t*)0x7fff001feed0 = v10393;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x7fff001ff0b80000000000000000;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t705;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v9554;
    *(uint8_t*)0x7fff001fef1e = v9555;
    *(uint8_t*)0x7fff001fef1d = v9556;
    *(uint8_t*)0x7fff001fef1c = v9557;
    *(uint8_t*)0x7fff001fef1b = v9558;
    *(uint8_t*)0x7fff001fef1a = v9559;
    *(uint8_t*)0x7fff001fef19 = v9560;
    *(uint8_t*)0x7fff001fef18 = v9561;
    *(uint8_t*)0x7fff001fef17 = v9535;
    *(uint8_t*)0x7fff001fef16 = v9536;
    *(uint8_t*)0x7fff001fef15 = v9537;
    *(uint8_t*)0x7fff001fef14 = v9538;
    *(uint8_t*)0x7fff001fef13 = v9539;
    *(uint8_t*)0x7fff001fef12 = v9540;
    *(uint8_t*)0x7fff001fef11 = v9541;
    *(uint128_t*)0x7fff001fef10 = v10546;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18122ca32: mov ebx, dword ptr [r12 + 0x70]
    *(bytes<0>*)<sym> = t706;

    // 0x18122ca7c: mov qword ptr [rdx - 8], r8
    *(uint8_t*)0x7fff001feff7 = t707;
    *(uint8_t*)0x7fff001feff6 = t708;
    *(uint8_t*)0x7fff001feff5 = t709;
    *(uint8_t*)0x7fff001feff4 = t710;
    *(uint8_t*)0x7fff001feff3 = t711;
    *(uint8_t*)0x7fff001feff2 = t712;
    *(uint8_t*)0x7fff001feff1 = t713;
    *(uint64_t*)0x7fff001feff0 = v10653;

    // 0x18122ca80: mov qword ptr [rdx - 0x10], r9
    *(uint8_t*)0x7fff001fefef = t714;
    *(uint8_t*)0x7fff001fefee = t715;
    *(uint8_t*)0x7fff001fefed = t716;
    *(uint8_t*)0x7fff001fefec = t717;
    *(uint8_t*)0x7fff001fefeb = t718;
    *(uint8_t*)0x7fff001fefea = t719;
    *(uint8_t*)0x7fff001fefe9 = t720;
    *(uint64_t*)0x7fff001fefe8 = v10655;

    // 0x18122ca84: mov qword ptr [rdx - 0x18], r15
    *(uint8_t*)0x7fff001fefe7 = t721;
    *(uint8_t*)0x7fff001fefe6 = t722;
    *(uint8_t*)0x7fff001fefe5 = t723;
    *(uint8_t*)0x7fff001fefe4 = t724;
    *(uint8_t*)0x7fff001fefe3 = t725;
    *(uint8_t*)0x7fff001fefe2 = t726;
    *(uint8_t*)0x7fff001fefe1 = t727;
    *(uint64_t*)0x7fff001fefe0 = v10665;

    // 0x18122ca88: mov qword ptr [rdx - 0x20], r11
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10661;

    // 0x18122ca8c: mov qword ptr [rdx - 0x28], r14
    *(uint8_t*)0x7fff001fefd7 = t728;
    *(uint8_t*)0x7fff001fefd6 = t729;
    *(uint8_t*)0x7fff001fefd5 = t730;
    *(uint8_t*)0x7fff001fefd4 = t731;
    *(uint8_t*)0x7fff001fefd3 = t732;
    *(uint8_t*)0x7fff001fefd2 = t733;
    *(uint8_t*)0x7fff001fefd1 = t734;
    *(uint64_t*)0x7fff001fefd0 = v10663;

    // 0x18122ca90: mov qword ptr [rdx - 0x30], rsi
    *(uint8_t*)0x7fff001fefcf = t735;
    *(uint8_t*)0x7fff001fefce = t736;
    *(uint8_t*)0x7fff001fefcd = t737;
    *(uint8_t*)0x7fff001fefcc = t738;
    *(uint8_t*)0x7fff001fefcb = t739;
    *(uint8_t*)0x7fff001fefca = t740;
    *(uint8_t*)0x7fff001fefc9 = t741;
    *(uint64_t*)0x7fff001fefc8 = v10642;

    // 0x18122ca94: mov qword ptr [rdx - 0x38], r13
    *(uint8_t*)0x7fff001fefc7 = t742;
    *(uint8_t*)0x7fff001fefc6 = t743;
    *(uint8_t*)0x7fff001fefc5 = t744;
    *(uint8_t*)0x7fff001fefc4 = t745;
    *(uint8_t*)0x7fff001fefc3 = t746;
    *(uint8_t*)0x7fff001fefc2 = t747;
    *(uint8_t*)0x7fff001fefc1 = t748;
    *(uint64_t*)0x7fff001fefc0 = v10667;

    // 0x18122ca98: mov qword ptr [rdx - 0x40], r10
    *(uint8_t*)0x7fff001fefbf = t749;
    *(uint8_t*)0x7fff001fefbe = t750;
    *(uint8_t*)0x7fff001fefbd = t751;
    *(uint8_t*)0x7fff001fefbc = t752;
    *(uint8_t*)0x7fff001fefbb = t753;
    *(uint8_t*)0x7fff001fefba = t754;
    *(uint8_t*)0x7fff001fefb9 = t755;
    *(uint64_t*)0x7fff001fefb8 = v10659;

    // 0x18122ca9c: mov qword ptr [rdx - 0x70], rdi
    *(uint8_t*)0x7fff001fef8f = t756;
    *(uint8_t*)0x7fff001fef8e = t757;
    *(uint8_t*)0x7fff001fef8d = t758;
    *(uint8_t*)0x7fff001fef8c = t759;
    *(uint8_t*)0x7fff001fef8b = t760;
    *(uint8_t*)0x7fff001fef8a = t761;
    *(uint8_t*)0x7fff001fef89 = t762;
    *(uint64_t*)0x7fff001fef88 = v10644;

    // 0x18122caa0: mov dword ptr [rdx - 0x74], ebx
    *(uint8_t*)0x7fff001fef87 = t637;
    *(uint8_t*)0x7fff001fef86 = t638;
    *(uint8_t*)0x7fff001fef85 = t639;
    *(uint8_t*)0x7fff001fef84 = t763;
    *(uint32_t*)0x7fff001fef84 = v10648;

    // 0x18122caa3: mov qword ptr [rdx - 0x48], 0xeaca4d5
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xe;
    *(uint8_t*)0x7fff001fefb2 = 0xac;
    *(uint8_t*)0x7fff001fefb1 = 0xa4;
    *(uint64_t*)0x7fff001fefb0 = 0xeaca4d5;

    // 0x18122caaf: mov qword ptr [rax + 0x345907], rdx
    *(uint8_t*)0x180340f77 = 0x0;
    *(uint8_t*)0x180340f76 = 0x0;
    *(uint8_t*)0x180340f75 = 0x7f;
    *(uint8_t*)0x180340f74 = 0xff;
    *(uint8_t*)0x180340f73 = 0x0;
    *(uint8_t*)0x180340f72 = 0x1f;
    *(uint8_t*)0x180340f71 = 0xef;
    *(uint64_t*)0x180340f70 = v10786;

    // 0x18122cac3: mov qword ptr [r12 + 0x70], rsi
    *(uint8_t*)0x7fff001fee17 = t764;
    *(uint8_t*)0x7fff001fee16 = t765;
    *(uint8_t*)0x7fff001fee15 = t766;
    *(uint8_t*)0x7fff001fee14 = t767;
    *(uint8_t*)0x7fff001fee13 = t768;
    *(uint8_t*)0x7fff001fee12 = t769;
    *(uint8_t*)0x7fff001fee11 = t770;
    *(uint64_t*)0x7fff001fee10 = v10807;

    // 0x18122cacd: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x10;
    *(uint64_t*)0x7fff001fee18 = v10825;

    // 0x18122cadf: mov qword ptr [r12 + 0x98], r8
    *(uint8_t*)0x7fff001fee3f = t771;
    *(uint8_t*)0x7fff001fee3e = t772;
    *(uint8_t*)0x7fff001fee3d = t773;
    *(uint8_t*)0x7fff001fee3c = t774;
    *(uint8_t*)0x7fff001fee3b = t775;
    *(uint8_t*)0x7fff001fee3a = t776;
    *(uint8_t*)0x7fff001fee39 = t777;
    *(uint64_t*)0x7fff001fee38 = v10840;

    // 0x18122caf4: mov qword ptr [r12 + 0xb0], r8
    *(uint8_t*)0x7fff001fee57 = t778;
    *(uint8_t*)0x7fff001fee56 = t779;
    *(uint8_t*)0x7fff001fee55 = t780;
    *(uint8_t*)0x7fff001fee54 = t781;
    *(uint8_t*)0x7fff001fee53 = t782;
    *(uint8_t*)0x7fff001fee52 = t783;
    *(uint8_t*)0x7fff001fee51 = t784;
    *(uint64_t*)0x7fff001fee50 = v10860;

    // 0x18122cafc: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fee8f = t764;
    *(uint8_t*)0x7fff001fee8e = t765;
    *(uint8_t*)0x7fff001fee8d = t766;
    *(uint8_t*)0x7fff001fee8c = t767;
    *(uint8_t*)0x7fff001fee8b = t768;
    *(uint8_t*)0x7fff001fee8a = t769;
    *(uint8_t*)0x7fff001fee89 = t770;
    *(uint64_t*)0x7fff001fee88 = v10807;

    // 0x18122cb11: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fee97 = t785;
    *(uint8_t*)0x7fff001fee96 = t786;
    *(uint8_t*)0x7fff001fee95 = t787;
    *(uint8_t*)0x7fff001fee94 = t788;
    *(uint8_t*)0x7fff001fee93 = t789;
    *(uint8_t*)0x7fff001fee92 = t790;
    *(uint8_t*)0x7fff001fee91 = t791;
    *(uint64_t*)0x7fff001fee90 = v10891;

    // 0x18122cb19: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x7f;
    *(uint8_t*)0x7fff001fef0c = 0xff;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x1f;
    *(uint8_t*)0x7fff001fef09 = 0xef;
    *(uint64_t*)0x7fff001fef08 = v10786;

    // 0x18122cb21: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x10;
    *(uint64_t*)0x7fff001fef10 = v10825;

    // 0x1803adf62: call 0x180390405
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x80;
    *(uint8_t*)0x7fff001fed9a = 0x3a;
    *(uint8_t*)0x7fff001fed99 = 0xdf;
    *(uint64_t*)0x7fff001fed98 = 0x1803adf67;

    // 0x1803adf6f: call 0x180185a90
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0x3a;
    *(uint8_t*)0x7fff001fef59 = 0xdf;
    *(uint64_t*)0x7fff001fef58 = 0x1803adf74;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001fef57 = t792;
    *(uint8_t*)0x7fff001fef56 = t793;
    *(uint8_t*)0x7fff001fef55 = t794;
    *(uint8_t*)0x7fff001fef54 = t795;
    *(uint8_t*)0x7fff001fef53 = t796;
    *(uint8_t*)0x7fff001fef52 = t797;
    *(uint8_t*)0x7fff001fef51 = t798;
    *(uint64_t*)0x7fff001fef50 = v10976;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fef4f = t799;
    *(uint8_t*)0x7fff001fef4e = t800;
    *(uint8_t*)0x7fff001fef4d = t801;
    *(uint8_t*)0x7fff001fef4c = t802;
    *(uint8_t*)0x7fff001fef4b = t803;
    *(uint8_t*)0x7fff001fef4a = t804;
    *(uint8_t*)0x7fff001fef49 = t805;
    *(uint64_t*)0x7fff001fef48 = v10980;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fef47 = t806;
    *(uint8_t*)0x7fff001fef46 = t807;
    *(uint8_t*)0x7fff001fef45 = t808;
    *(uint8_t*)0x7fff001fef44 = t809;
    *(uint8_t*)0x7fff001fef43 = t810;
    *(uint8_t*)0x7fff001fef42 = t811;
    *(uint8_t*)0x7fff001fef41 = t812;
    *(uint64_t*)0x7fff001fef40 = v10990;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fef3f = t813;
    *(uint8_t*)0x7fff001fef3e = t814;
    *(uint8_t*)0x7fff001fef3d = t815;
    *(uint8_t*)0x7fff001fef3c = t816;
    *(uint8_t*)0x7fff001fef3b = t817;
    *(uint8_t*)0x7fff001fef3a = t818;
    *(uint8_t*)0x7fff001fef39 = t819;
    *(uint64_t*)0x7fff001fef38 = v10996;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fef37 = t820;
    *(uint8_t*)0x7fff001fef36 = t821;
    *(uint8_t*)0x7fff001fef35 = t822;
    *(uint8_t*)0x7fff001fef34 = t823;
    *(uint8_t*)0x7fff001fef33 = t824;
    *(uint8_t*)0x7fff001fef32 = t825;
    *(uint8_t*)0x7fff001fef31 = t826;
    *(uint64_t*)0x7fff001fef30 = v10954;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fef2f = t827;
    *(uint8_t*)0x7fff001fef2e = t828;
    *(uint8_t*)0x7fff001fef2d = t829;
    *(uint8_t*)0x7fff001fef2c = t830;
    *(uint8_t*)0x7fff001fef2b = t831;
    *(uint8_t*)0x7fff001fef2a = t832;
    *(uint8_t*)0x7fff001fef29 = t833;
    *(uint64_t*)0x7fff001fef28 = v10988;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x80;
    *(uint8_t*)0x7fff001feefa = 0x18;
    *(uint8_t*)0x7fff001feef9 = 0x5b;
    *(uint64_t*)0x7fff001feef8 = 0x180185b78;

    // 0x55ebce6617154846: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t834;
    *(uint8_t*)0x7230bac99d687a94 = t834;

    // 0x55ebce6617154848: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t835;
    *(uint8_t*)0x7230bac99d687a94 = t835;

    // 0x55ebce661715484a: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t836;
    *(uint8_t*)0x7230bac99d687a94 = t836;

    // 0x55ebce661715484c: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t837;
    *(uint8_t*)0x7230bac99d687a94 = t837;

    // 0x55ebce661715484e: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t838;
    *(uint8_t*)0x7230bac99d687a94 = t838;

    // 0x55ebce6617154850: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t839;
    *(uint8_t*)0x7230bac99d687a94 = t839;

    // 0x55ebce6617154852: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t840;
    *(uint8_t*)0x7230bac99d687a94 = t840;

    // 0x55ebce6617154854: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t841;
    *(uint8_t*)0x7230bac99d687a94 = t841;

    // 0x55ebce6617154856: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t842;
    *(uint8_t*)0x7230bac99d687a94 = t842;

    // 0x55ebce6617154858: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t843;
    *(uint8_t*)0x7230bac99d687a94 = t843;

    // 0x55ebce661715485a: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t844;
    *(uint8_t*)0x7230bac99d687a94 = t844;

    // 0x55ebce661715485c: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t845;
    *(uint8_t*)0x7230bac99d687a94 = t845;

    // 0x55ebce661715485e: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t846;
    *(uint8_t*)0x7230bac99d687a94 = t846;

    // 0x55ebce6617154860: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t847;
    *(uint8_t*)0x7230bac99d687a94 = t847;

    // 0x55ebce6617154862: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t848;
    *(uint8_t*)0x7230bac99d687a94 = t848;

    // 0x55ebce6617154864: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t849;
    *(uint8_t*)0x7230bac99d687a94 = t849;

    // 0x55ebce6617154866: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t850;
    *(uint8_t*)0x7230bac99d687a94 = t850;

    // 0x55ebce6617154868: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t851;
    *(uint8_t*)0x7230bac99d687a94 = t851;

    // 0x55ebce661715486a: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t852;
    *(uint8_t*)0x7230bac99d687a94 = t852;

    // 0x55ebce661715486c: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t853;
    *(uint8_t*)0x7230bac99d687a94 = t853;

    // 0x55ebce661715486e: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t854;
    *(uint8_t*)0x7230bac99d687a94 = t854;

    // 0x55ebce6617154870: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t855;
    *(uint8_t*)0x7230bac99d687a94 = t855;

    // 0x55ebce6617154872: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t856;
    *(uint8_t*)0x7230bac99d687a94 = t856;

    // 0x55ebce6617154874: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t857;
    *(uint8_t*)0x7230bac99d687a94 = t857;

    // 0x55ebce6617154876: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t858;
    *(uint8_t*)0x7230bac99d687a94 = t858;

    // 0x55ebce6617154878: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t859;
    *(uint8_t*)0x7230bac99d687a94 = t859;

    // 0x55ebce661715487a: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t860;
    *(uint8_t*)0x7230bac99d687a94 = t860;

    // 0x55ebce661715487c: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t861;
    *(uint8_t*)0x7230bac99d687a94 = t861;

    // 0x55ebce661715487e: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t862;
    *(uint8_t*)0x7230bac99d687a94 = t862;

    // 0x55ebce6617154880: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t863;
    *(uint8_t*)0x7230bac99d687a94 = t863;

    // 0x55ebce6617154882: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t864;
    *(uint8_t*)0x7230bac99d687a94 = t864;

    // 0x55ebce6617154884: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t865;
    *(uint8_t*)0x7230bac99d687a94 = t865;

    // 0x55ebce6617154886: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t866;
    *(uint8_t*)0x7230bac99d687a94 = t866;

    // 0x55ebce6617154888: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t867;
    *(uint8_t*)0x7230bac99d687a94 = t867;

    // 0x55ebce661715488a: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t868;
    *(uint8_t*)0x7230bac99d687a94 = t868;

    // 0x55ebce661715488c: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t869;
    *(uint8_t*)0x7230bac99d687a94 = t869;

    // 0x55ebce661715488e: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t870;
    *(uint8_t*)0x7230bac99d687a94 = t870;

    // 0x55ebce6617154890: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t871;
    *(uint8_t*)0x7230bac99d687a94 = t871;

    // 0x55ebce6617154892: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t872;
    *(uint8_t*)0x7230bac99d687a94 = t872;

    // 0x55ebce6617154894: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t873;
    *(uint8_t*)0x7230bac99d687a94 = t873;

    // 0x55ebce6617154896: add byte ptr [rax], al
    *(uint8_t*)0x7230bac99d687a94 = t874;
    *(uint8_t*)0x7230bac99d687a94 = t874;
```
