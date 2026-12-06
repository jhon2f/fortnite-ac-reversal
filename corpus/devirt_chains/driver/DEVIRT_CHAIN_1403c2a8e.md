# Devirtualized pseudocode — chain driver_1403c2a8e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c2a8e` |
| seed | `0xdc2d2c4a760d706c` |
| insns_emulated | `3075` |
| expected_insns | `710` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb75025aa16b430c7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 687 |
| raw mem_writes | 5510 |
| stmts after lifting | 1675 |
| constant-only writes before fold | 928 |
| constant-only writes after fold  | 928 |
| byte-stores coalesced | 83 |
| stmts killed by DCE | 386 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.09 |

## Final register state (meta.final_regs)

```
   rax = 0xb75025aa16b41ec9
   rcx = 0x0
   rdx = 0x150
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb75025aa16b430c9
```

## CSE common sub-expressions

```
    t1 = (v2835 - v2820)
    t2 = (v2837 - v2826)
    t3 = (v2864 + v2856)
    t4 = concat(extract<63:8>(v2054), 0x1)
    t5 = (v2826 + v2820)
    t6 = (v3356 ^ v3354)
    t7 = (v3358 * v3354)
    t8 = (v3369 >> 0x3c)
    t9 = (v3378 >> 0x20)
   t10 = (v3380 >> (zext<64>(extract<7:0>(v3371)) & 0x3f))
   t11 = (v3396 ^ v3394)
   t12 = (v3398 * v3394)
   t13 = (v3409 >> 0x3c)
   t14 = (v3418 >> 0x20)
   t15 = (v3420 >> (zext<64>(extract<7:0>(v3411)) & 0x3f))
   t16 = (v3387 ^ v3365)
   t17 = (v3434 * v3354)
   t18 = (v3427 ^ v3405)
   t19 = (v3445 * v3394)
   t20 = (v3441 ^ v3452)
   t21 = (v3463 + v3456)
   t22 = (v3475 ^ v3473)
   t23 = (v3477 * v3473)
   t24 = (v3488 >> 0x3c)
   t25 = (v3497 >> 0x20)
   t26 = (v3499 >> (zext<64>(extract<7:0>(v3490)) & 0x3f))
   t27 = (v3506 ^ v3484)
   t28 = (v3513 * v3473)
   t29 = (v3520 ^ v3452)
   t30 = (v3531 ^ v3524)
   t31 = (v3542 ^ v3540)
   t32 = (v3544 * v3540)
   t33 = (v3555 >> 0x3c)
   t34 = (v3564 >> 0x20)
   t35 = (v3566 >> (zext<64>(extract<7:0>(v3557)) & 0x3f))
   t36 = (v3573 ^ v3551)
   t37 = (v3580 * v3540)
   t38 = (v3587 ^ v3452)
   t39 = (v3598 ^ v3591)
   t40 = (v3600 | v3533)
   t41 = concat(0x0, ((v3679 == 1) ? 0x1 : 0x0))
   t42 = (v3331 ^ v3683)
   t43 = (v3685 * v3683)
   t44 = (v3696 >> 0x3c)
   t45 = (v3705 >> 0x20)
   t46 = (v3707 >> (zext<64>(extract<7:0>(v3698)) & 0x3f))
   t47 = (v3714 ^ v3692)
   t48 = (v3721 * v3683)
   t49 = (v3728 ^ v3452)
   t50 = concat(0x0, ((v3747 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3753)
   t52 = (v3465 * v3754)
   t53 = (v3930 - v3772)
   t54 = (v3940 + v3772)
   t55 = (v4262 - v4254)
   t56 = (v4272 + v4264)
   t57 = (v4296 ^ v4294)
   t58 = (v4298 * v4294)
   t59 = (v4309 >> 0x3c)
   t60 = (v4318 >> 0x20)
   t61 = (v4320 >> (zext<64>(extract<7:0>(v4311)) & 0x3f))
   t62 = (v4336 ^ v4334)
   t63 = (v4338 * v4334)
   t64 = (v4349 >> 0x3c)
   t65 = (v4358 >> 0x20)
   t66 = (v4360 >> (zext<64>(extract<7:0>(v4351)) & 0x3f))
   t67 = (v4327 ^ v4305)
   t68 = (v4374 * v4294)
   t69 = (v4367 ^ v4345)
   t70 = (v4385 * v4334)
   t71 = (v4381 ^ v4392)
   t72 = (v4403 ^ v4396)
   t73 = (v4414 ^ v4412)
   t74 = (v4416 * v4412)
   t75 = (v4427 >> 0x3c)
   t76 = (v4436 >> 0x20)
   t77 = (v4438 >> (zext<64>(extract<7:0>(v4429)) & 0x3f))
   t78 = (v4445 ^ v4423)
   t79 = (v4452 * v4412)
   t80 = (v4459 ^ v4392)
   t81 = (v4470 ^ v4463)
   t82 = zext<?>(v4492)
   t83 = (v4502 - v4286)
   t84 = (v4472 | v4405)
   t85 = concat(0x0, ((v4534 == 1) ? 0x1 : 0x0))
   t86 = (v4540 ^ v4538)
   t87 = (v4542 * v4538)
   t88 = (v4553 >> 0x3c)
   t89 = (v4562 >> 0x20)
   t90 = (v4564 >> (zext<64>(extract<7:0>(v4555)) & 0x3f))
   t91 = (v4571 ^ v4549)
   t92 = (v4578 * v4538)
   t93 = concat(0x0, (((v4534 == 1) ? 0x1 : 0x0) & 0x1))
   t94 = (v4585 ^ v4392)
   t95 = concat(0x0, ((v4611 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v4618)
   t97 = zext<?>(v4621)
   t98 = (v3333 ^ v4642)
   t99 = (v4644 * v4642)
  t100 = (v4655 >> 0x3c)
  t101 = (v4664 >> 0x20)
  t102 = (v4666 >> (zext<64>(extract<7:0>(v4657)) & 0x3f))
  t103 = (v4673 ^ v4651)
  t104 = (v4680 * v4642)
  t105 = (v4687 ^ v4392)
  t106 = (v4691 - v4286)
  t107 = (v4698 - v4525)
  t108 = (v4718 ^ v4714)
  t109 = (v4720 * v4714)
  t110 = (v4731 >> 0x3c)
  t111 = (v4740 >> 0x20)
  t112 = (v4742 >> (zext<64>(extract<7:0>(v4733)) & 0x3f))
  t113 = (v4756 + v4706)
  t114 = (v4749 ^ v4727)
  t115 = (v4766 * v4714)
  t116 = (v4779 ^ v4777)
  t117 = (v4781 * v4777)
  t118 = (v4792 >> 0x3c)
  t119 = (v4801 >> 0x20)
  t120 = (v4803 >> (zext<64>(extract<7:0>(v4794)) & 0x3f))
  t121 = (v4810 ^ v4788)
  t122 = (v4817 * v4777)
  t123 = (v4773 ^ v4824)
  t124 = (v4837 ^ v4835)
  t125 = (v4839 * v4835)
  t126 = (v4850 >> 0x3c)
  t127 = (v4859 >> 0x20)
  t128 = (v4861 >> (zext<64>(extract<7:0>(v4852)) & 0x3f))
  t129 = (v4875 ^ v4828)
  t130 = (v4868 ^ v4846)
  t131 = (v4884 * v4835)
  t132 = (v4891 ^ v4824)
  t133 = (v4902 ^ v4895)
  t134 = (v4904 | v4877)
  t135 = (v4920 ^ v4918)
  t136 = (v4922 * v4918)
  t137 = (v4933 >> 0x3c)
  t138 = (v4942 >> 0x20)
  t139 = (v4944 >> (zext<64>(extract<7:0>(v4935)) & 0x3f))
  t140 = (v4951 ^ v4929)
  t141 = (v4958 * v4918)
  t142 = (v4965 ^ v4824)
  t143 = (v4976 ^ v4969)
  t144 = (v4758 * v4629)
  t145 = (v4525 + v4985)
  t146 = (v5000 + v4286)
  t147 = (v5010 - v5002)
  t148 = (v4978 | v4911)
  t149 = concat(0x0, ((v5049 == 1) ? 0x1 : 0x0))
  t150 = (v4716 ^ v5053)
  t151 = (v5055 * v5053)
  t152 = (v5066 >> 0x3c)
  t153 = (v5086 >> 0x20)
  t154 = (v5090 >> (zext<64>(extract<7:0>(v5068)) & 0x3f))
  t155 = (v5097 ^ v5088)
  t156 = (v5130 * v5053)
  t157 = (v5137 ^ v4824)
  t158 = (v5141 - v4286)
  t159 = (v5148 - v4525)
  t160 = (v5156 - v4985)
  t161 = (v5180 + v5172)
  t162 = (v5002 + v5190)
  t163 = (v5208 + v5200)
  t164 = (v5245 * v5247)
  t165 = (v5253 + v5247)
  t166 = (v5249 + v5253)
  t167 = (v5265 * v5267)
  t168 = (v5273 * v5267)
  t169 = (v5267 | v5279)
  t170 = (v5288 * v5255)
  t171 = (v5299 - v5295)
  t172 = (v5257 - v5295)
  t173 = (v5295 + v5309)
  t174 = (v5313 - v5309)
  t175 = (v5255 - v5321)
  t176 = (v5345 + v5321)
  t177 = (v5355 * v5357)
  t178 = (v5329 - v5359)
  t179 = (v5337 - v5359)
  t180 = (v5347 + v5359)
  t181 = (v5409 + v5401)
  t182 = (v5490 * v5505)
  t183 = (v5108 + v5513)
  t184 = (v5517 - v5513)
  t185 = (v5505 - v5513)
  t186 = (v5603 - v5601)
  t187 = (v5605 - v5594)
  t188 = (v5623 + v5621)
  t189 = (v5647 * v5625)
  t190 = (v5594 + v5601)
  t191 = (v5666 + v5658)
  t192 = (v5668 + v5654)
  t193 = (v5695 + v5601)
  t194 = (v5697 + v5709)
  t195 = zext<?>(v5788)
  t196 = zext<?>(v5797)
  t197 = zext<?>(v5806)
  t198 = zext<?>(v5815)
  t199 = zext<?>(v5832)
  t200 = zext<?>(v5863)
  t201 = (v5716 >> 0x20)
  t202 = zext<?>(v5898)
  t203 = zext<?>(v5911)
  t204 = zext<?>(v5927)
  t205 = zext<?>(v5947)
  t206 = (v6061 + v5275)
  t207 = (v5275 - v6071)
  t208 = (v6083 + v6075)
  t209 = (v6105 + v6097)
  t210 = (v6097 - v6115)
  t211 = (v6127 + v6119)
  t212 = (v6129 * v4622)
  t213 = (v6119 - v6137)
  t214 = (v6149 + v6141)
  t215 = (v6171 + v6163)
  t216 = (v5269 + v3318)
  t217 = (v6185 + v6071)
  t218 = (v6201 + v6115)
  t219 = (v6209 + v6137)
  t220 = (v6241 + v6233)
  t221 = (v6243 + v5224)
  t222 = extract<63:56>(v2048)
  t223 = extract<55:48>(v2048)
  t224 = extract<47:40>(v2048)
  t225 = extract<39:32>(v2048)
  t226 = extract<31:24>(v2048)
  t227 = extract<23:16>(v2048)
  t228 = extract<15:8>(v2048)
  t229 = extract<63:56>(v2050)
  t230 = extract<55:48>(v2050)
  t231 = extract<47:40>(v2050)
  t232 = extract<39:32>(v2050)
  t233 = extract<31:24>(v2050)
  t234 = extract<23:16>(v2050)
  t235 = extract<15:8>(v2050)
  t236 = extract<63:56>(v2054)
  t237 = extract<55:48>(v2054)
  t238 = extract<47:40>(v2054)
  t239 = extract<39:32>(v2054)
  t240 = extract<31:24>(v2054)
  t241 = extract<23:16>(v2054)
  t242 = extract<15:8>(v2054)
  t243 = extract<63:56>(v2058)
  t244 = extract<55:48>(v2058)
  t245 = extract<47:40>(v2058)
  t246 = extract<39:32>(v2058)
  t247 = extract<31:24>(v2058)
  t248 = extract<23:16>(v2058)
  t249 = extract<15:8>(v2058)
  t250 = extract<63:56>(v2056)
  t251 = extract<55:48>(v2056)
  t252 = extract<47:40>(v2056)
  t253 = extract<39:32>(v2056)
  t254 = extract<31:24>(v2056)
  t255 = extract<23:16>(v2056)
  t256 = extract<15:8>(v2056)
  t257 = extract<63:56>(v2051)
  t258 = extract<55:48>(v2051)
  t259 = extract<47:40>(v2051)
  t260 = extract<39:32>(v2051)
  t261 = extract<31:24>(v2051)
  t262 = extract<23:16>(v2051)
  t263 = extract<15:8>(v2051)
  t264 = extract<63:56>(v2053)
  t265 = extract<55:48>(v2053)
  t266 = extract<47:40>(v2053)
  t267 = extract<39:32>(v2053)
  t268 = extract<31:24>(v2053)
  t269 = extract<23:16>(v2053)
  t270 = extract<15:8>(v2053)
  t271 = extract<63:56>(v2055)
  t272 = extract<55:48>(v2055)
  t273 = extract<47:40>(v2055)
  t274 = extract<39:32>(v2055)
  t275 = extract<31:24>(v2055)
  t276 = extract<23:16>(v2055)
  t277 = extract<15:8>(v2055)
  t278 = extract<63:56>(v2057)
  t279 = extract<55:48>(v2057)
  t280 = extract<47:40>(v2057)
  t281 = extract<39:32>(v2057)
  t282 = extract<31:24>(v2057)
  t283 = extract<23:16>(v2057)
  t284 = extract<15:8>(v2057)
  t285 = extract<63:56>(v2403)
  t286 = extract<55:48>(v2403)
  t287 = extract<47:40>(v2403)
  t288 = extract<39:32>(v2403)
  t289 = extract<31:24>(v2403)
  t290 = extract<23:16>(v2403)
  t291 = extract<15:8>(v2403)
  t292 = extract<63:56>(v2059)
  t293 = extract<55:48>(v2059)
  t294 = extract<47:40>(v2059)
  t295 = extract<39:32>(v2059)
  t296 = extract<31:24>(v2059)
  t297 = extract<23:16>(v2059)
  t298 = extract<15:8>(v2059)
  t299 = extract<63:56>(v2049)
  t300 = extract<55:48>(v2049)
  t301 = extract<47:40>(v2049)
  t302 = extract<39:32>(v2049)
  t303 = extract<31:24>(v2049)
  t304 = extract<23:16>(v2049)
  t305 = extract<15:8>(v2049)
  t306 = extract<63:56>(v2820)
  t307 = extract<55:48>(v2820)
  t308 = extract<47:40>(v2820)
  t309 = extract<39:32>(v2820)
  t310 = extract<31:24>(v2820)
  t311 = extract<23:16>(v2820)
  t312 = extract<15:8>(v2820)
  t313 = extract<63:56>(v3259)
  t314 = extract<55:48>(v3259)
  t315 = extract<47:40>(v3259)
  t316 = extract<39:32>(v3259)
  t317 = extract<31:24>(v3259)
  t318 = extract<23:16>(v3259)
  t319 = extract<15:8>(v3259)
  t320 = extract<63:56>(v3272)
  t321 = extract<55:48>(v3272)
  t322 = extract<47:40>(v3272)
  t323 = extract<39:32>(v3272)
  t324 = extract<31:24>(v3272)
  t325 = extract<23:16>(v3272)
  t326 = extract<15:8>(v3272)
  t327 = extract<63:56>(v3335)
  t328 = extract<55:48>(v3335)
  t329 = extract<47:40>(v3335)
  t330 = extract<39:32>(v3335)
  t331 = extract<31:24>(v3335)
  t332 = extract<23:16>(v3335)
  t333 = extract<15:8>(v3335)
  t334 = (v3732 - v3739)
  t335 = (extract<31:0>(v3751) & extract<31:0>(v3681))
  t336 = extract<63:56>(v3754)
  t337 = extract<55:48>(v3754)
  t338 = extract<47:40>(v3754)
  t339 = extract<39:32>(v3754)
  t340 = extract<31:24>(v3753)
  t341 = extract<23:16>(v3753)
  t342 = extract<15:8>(v3753)
  t343 = extract<31:0>(v2914)
  t344 = (v4596 - v4603)
  t345 = (((v4534 == 1) ? 0x1 : 0x0) & 0x1)
  t346 = zext<?>(v4617)
  t347 = (extract<31:0>(v4615) & v4618)
  t348 = extract<63:56>(v4622)
  t349 = extract<55:48>(v4622)
  t350 = extract<47:40>(v4622)
  t351 = extract<39:32>(v4622)
  t352 = extract<31:24>(v4621)
  t353 = extract<23:16>(v4621)
  t354 = extract<15:8>(v4621)
  t355 = extract<63:56>(v5224)
  t356 = extract<55:48>(v5224)
  t357 = extract<47:40>(v5224)
  t358 = extract<39:32>(v5224)
  t359 = extract<31:24>(v5224)
  t360 = extract<23:16>(v5224)
  t361 = extract<15:8>(v5224)
  t362 = extract<63:56>(v5232)
  t363 = extract<55:48>(v5232)
  t364 = extract<47:40>(v5232)
  t365 = extract<39:32>(v5232)
  t366 = extract<31:24>(v5232)
  t367 = extract<23:16>(v5232)
  t368 = extract<15:8>(v5232)
  t369 = extract<63:56>(v5434)
  t370 = extract<55:48>(v5434)
  t371 = extract<47:40>(v5434)
  t372 = extract<39:32>(v5434)
  t373 = extract<31:24>(v5434)
  t374 = extract<23:16>(v5434)
  t375 = extract<15:8>(v5434)
  t376 = extract<63:56>(v5573)
  t377 = extract<55:48>(v5573)
  t378 = extract<47:40>(v5573)
  t379 = extract<39:32>(v5573)
  t380 = extract<31:24>(v5573)
  t381 = extract<23:16>(v5573)
  t382 = extract<15:8>(v5573)
  t383 = extract<63:56>(v5676)
  t384 = extract<55:48>(v5676)
  t385 = extract<47:40>(v5676)
  t386 = extract<39:32>(v5676)
  t387 = extract<31:24>(v5676)
  t388 = extract<23:16>(v5676)
  t389 = extract<15:8>(v5676)
  t390 = extract<31:0>((v5780 + v5716))
  t391 = (0xde11bdfb - v5788)
  t392 = (v5788 + 0xe19ac150)
  t393 = extract<31:0>((v5798 + v5734))
  t394 = (v5797 + 0x5a1f911f)
  t395 = (v5806 + 0x405380b5)
  t396 = extract<31:24>(v5863)
  t397 = extract<23:16>(v5863)
  t398 = extract<15:8>(v5863)
  t399 = (extract<31:0>(v5887) - 0x4039c174)
  t400 = (v5898 + 0x4039c174)
  t401 = (0xb3ca17f1 - v5911)
  t402 = (0xd86b7b45 - v5911)
  t403 = extract<31:24>(v5911)
  t404 = extract<23:16>(v5911)
  t405 = extract<15:8>(v5911)
  t406 = extract<7:0>(v5911)
  t407 = extract<7:0>(v6319)
  t408 = (0x2 * extract<7:0>(v6319))
  t409 = (0x3 * extract<7:0>(v6319))
  t410 = (0x4 * extract<7:0>(v6319))
  t411 = (0x5 * extract<7:0>(v6319))
  t412 = (0x6 * extract<7:0>(v6319))
  t413 = (0x7 * extract<7:0>(v6319))
  t414 = (0x8 * extract<7:0>(v6319))
  t415 = (0x9 * extract<7:0>(v6319))
  t416 = (0xa * extract<7:0>(v6319))
  t417 = (0xb * extract<7:0>(v6319))
  t418 = (0xc * extract<7:0>(v6319))
  t419 = (0xd * extract<7:0>(v6319))
  t420 = (0xe * extract<7:0>(v6319))
  t421 = (0xf * extract<7:0>(v6319))
  t422 = (0x10 * extract<7:0>(v6319))
  t423 = (0x11 * extract<7:0>(v6319))
  t424 = (0x12 * extract<7:0>(v6319))
  t425 = (0x13 * extract<7:0>(v6319))
  t426 = (0x14 * extract<7:0>(v6319))
  t427 = (0x15 * extract<7:0>(v6319))
  t428 = (0x16 * extract<7:0>(v6319))
  t429 = (0x17 * extract<7:0>(v6319))
  t430 = (0x18 * extract<7:0>(v6319))
  t431 = (0x19 * extract<7:0>(v6319))
  t432 = (0x1a * extract<7:0>(v6319))
  t433 = (0x1b * extract<7:0>(v6319))
  t434 = (0x1c * extract<7:0>(v6319))
  t435 = (0x1d * extract<7:0>(v6319))
  t436 = (0x1e * extract<7:0>(v6319))
  t437 = (0x1f * extract<7:0>(v6319))
  t438 = (0x20 * extract<7:0>(v6319))
  t439 = (0x21 * extract<7:0>(v6319))
  t440 = (0x22 * extract<7:0>(v6319))
  t441 = (0x23 * extract<7:0>(v6319))
  t442 = (0x24 * extract<7:0>(v6319))
  t443 = (0x25 * extract<7:0>(v6319))
  t444 = (0x26 * extract<7:0>(v6319))
  t445 = (0x27 * extract<7:0>(v6319))
  t446 = (0x28 * extract<7:0>(v6319))
  t447 = (0x29 * extract<7:0>(v6319))
  t448 = (0x2a * extract<7:0>(v6319))
  t449 = (0x2b * extract<7:0>(v6319))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14136ce03: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b18dd2: mov rbp, rsp
    rbp = v2796;

    // 0x142b18ddc: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x142b18de4: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x142b18dec: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v2757;

    // 0x142b18e08: mov rcx, rax
    rcx = v2833;

    // 0x142b18e0b: sub rcx, rdi
    rcx = t1;

    // 0x142b18e15: sub rcx, r10
    rcx = t2;

    // 0x142b18e22: add rdx, rcx
    rdx = t3;

    // 0x142b18e49: seta r14b
    r14 = t4;

    // 0x142b18e6a: add r10, rdi
    r10 = t5;

    // 0x142b18e82: add r10, rdx
    r10 = v2945;

    // 0x142b18e99: add rdx, rsi
    rdx = v2962;

    // 0x142b18eaa: mov rcx, r9
    rcx = v2818;

    // 0x142b18eb0: mov rsi, r9
    rsi = v2818;

    // 0x142b18ec1: mov rax, rsi
    rax = v3032;

    // 0x142b18ec7: mov rdi, rax
    rdi = v3043;

    // 0x142b18eec: mov rax, rcx
    rax = v3023;

    // 0x142b18ef4: add rax, rdi
    rax = v3048;

    // 0x142b18f01: lea rcx, [rax + rcx]
    rcx = v3115;

    // 0x142b18f14: add rsi, rsi
    rsi = v3129;

    // 0x142b18f17: mov rdi, rcx
    rdi = v3117;

    // 0x142b18f1a: sub rcx, rsi
    rcx = v3117;

    // 0x142b18f20: mov rsi, rax
    rsi = v3107;

    // 0x142b18f29: mov rdx, rax
    rdx = v3107;

    // 0x142b18f44: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x142b18f51: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142b18f5d: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142b18f77: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142b18f83: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x142b18f8b: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x142b18f93: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x142b18fa2: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x142b18fc2: mov r9, rdx
    r9 = v3331;

    // 0x142b18fc5: xor r9, r8
    r9 = t6;

    // 0x142b18fc8: imul r9, r8
    r9 = t7;

    // 0x142b18fcc: mov rcx, r9
    rcx = v3365;

    // 0x142b18fcf: shr rcx, 0x3c
    rcx = t8;

    // 0x142b18fd3: mov rdi, r9
    rdi = v3365;

    // 0x142b18fd6: shr rdi, 0x20
    rdi = t9;

    // 0x142b18fda: shr rdi, cl
    rdi = t10;

    // 0x142b18fe7: mov r15, rdx
    r15 = v3331;

    // 0x142b18fea: xor r15, r10
    r15 = t11;

    // 0x142b18fed: imul r15, r10
    r15 = t12;

    // 0x142b18ff1: mov rcx, r15
    rcx = v3405;

    // 0x142b18ff4: shr rcx, 0x3c
    rcx = t13;

    // 0x142b18ff8: mov rsi, r15
    rsi = v3405;

    // 0x142b18ffb: shr rsi, 0x20
    rsi = t14;

    // 0x142b18fff: shr rsi, cl
    rsi = t15;

    // 0x142b19002: xor rdi, r9
    rdi = t16;

    // 0x142b19005: imul rdi, r8
    rdi = t17;

    // 0x142b19009: xor rsi, r15
    rsi = t18;

    // 0x142b1900c: imul rsi, r10
    rsi = t19;

    // 0x142b19010: xor rdi, rsi
    rdi = t20;

    // 0x142b1901d: add r10, rdi
    r10 = t21;

    // 0x142b1902a: mov r8, rdx
    r8 = v3331;

    // 0x142b1902d: xor r8, rdi
    r8 = t22;

    // 0x142b19030: imul r8, rdi
    r8 = t23;

    // 0x142b19034: mov rcx, r8
    rcx = v3484;

    // 0x142b19037: shr rcx, 0x3c
    rcx = t24;

    // 0x142b1903b: mov r9, r8
    r9 = v3484;

    // 0x142b1903e: shr r9, 0x20
    r9 = t25;

    // 0x142b19042: shr r9, cl
    r9 = t26;

    // 0x142b19045: xor r9, r8
    r9 = t27;

    // 0x142b19048: imul r9, rdi
    r9 = t28;

    // 0x142b1904c: xor r9, rsi
    r9 = t29;

    // 0x142b19059: xor rdi, r9
    rdi = t30;

    // 0x142b19066: mov r9, rdx
    r9 = v3331;

    // 0x142b19069: xor r9, r8
    r9 = t31;

    // 0x142b1906c: imul r9, r8
    r9 = t32;

    // 0x142b19070: mov rcx, r9
    rcx = v3551;

    // 0x142b19073: shr rcx, 0x3c
    rcx = t33;

    // 0x142b19077: mov r15, r9
    r15 = v3551;

    // 0x142b1907a: shr r15, 0x20
    r15 = t34;

    // 0x142b1907e: shr r15, cl
    r15 = t35;

    // 0x142b19081: xor r15, r9
    r15 = t36;

    // 0x142b19084: imul r15, r8
    r15 = t37;

    // 0x142b19088: xor r15, rsi
    r15 = t38;

    // 0x142b19095: xor rcx, r15
    rcx = t39;

    // 0x142b190bd: add r13, r9
    r13 = v3629;

    // 0x142b190ca: or rcx, rdi
    rcx = t40;

    // 0x142b190cd: sete r8b
    r8 = t41;

    // 0x142b190db: xor rdx, rdi
    rdx = t42;

    // 0x142b190de: imul rdx, rdi
    rdx = t43;

    // 0x142b190e2: mov rcx, rdx
    rcx = v3692;

    // 0x142b190e5: shr rcx, 0x3c
    rcx = t44;

    // 0x142b190e9: mov r9, rdx
    r9 = v3692;

    // 0x142b190ec: shr r9, 0x20
    r9 = t45;

    // 0x142b190f0: shr r9, cl
    r9 = t46;

    // 0x142b190f3: xor r9, rdx
    r9 = t47;

    // 0x142b190f6: imul r9, rdi
    r9 = t48;

    // 0x142b190fa: xor r9, rsi
    r9 = t49;

    // 0x142b1910f: sete cl
    rcx = t50;

    // 0x142b19112: and ecx, r8d
    rcx = t51;

    // 0x142b1911c: imul r10, rcx
    r10 = t52;

    // 0x142b1913f: mov rsi, rax
    rsi = v3348;

    // 0x142b19149: mov rcx, rsi
    rcx = v3808;

    // 0x142b19150: mov rdi, rsi
    rdi = v3808;

    // 0x142b1916b: mov r8, rax
    r8 = v3348;

    // 0x142b19175: mov rcx, r8
    rcx = v3859;

    // 0x142b1917c: mov rsi, r8
    rsi = v3859;

    // 0x142b19190: mov r13, r11
    r13 = v2822;

    // 0x142b191ae: sub rdx, r10
    rdx = t53;

    // 0x142b191b1: imul rdx, rcx
    rdx = v3932;

    // 0x142b191dd: mov r8, rax
    r8 = v3348;

    // 0x142b191e7: mov rcx, r8
    rcx = v3990;

    // 0x142b191ee: mov r9, r8
    r9 = v3990;

    // 0x142b1922d: mov r9, rax
    r9 = v3348;

    // 0x142b19237: mov rcx, r9
    rcx = v4085;

    // 0x142b1923e: mov r15, r9
    r15 = v4085;

    // 0x142b1927e: mov rcx, rax
    rcx = v4169;

    // 0x142b19285: mov r15, rax
    r15 = v4169;

    // 0x142b192a9: add rdx, r10
    rdx = t54;

    // 0x142b192ac: mov rax, r15
    rax = v4236;

    // 0x142b192af: sub rax, rdx
    rax = t55;

    // 0x142b192bc: add r11, rax
    r11 = t56;

    // 0x142b192c3: add r11, rdx
    r11 = v4254;

    // 0x142b192d0: mov rdi, rbx
    rdi = v3333;

    // 0x142b192d3: xor rdi, rsi
    rdi = t57;

    // 0x142b192d6: imul rdi, rsi
    rdi = t58;

    // 0x142b192da: mov rcx, rdi
    rcx = v4305;

    // 0x142b192dd: shr rcx, 0x3c
    rcx = t59;

    // 0x142b192e1: mov rdx, rdi
    rdx = v4305;

    // 0x142b192e4: shr rdx, 0x20
    rdx = t60;

    // 0x142b192e8: shr rdx, cl
    rdx = t61;

    // 0x142b192f5: mov r10, rbx
    r10 = v3333;

    // 0x142b192f8: xor r10, r9
    r10 = t62;

    // 0x142b192fb: imul r10, r9
    r10 = t63;

    // 0x142b192ff: mov rcx, r10
    rcx = v4345;

    // 0x142b19302: shr rcx, 0x3c
    rcx = t64;

    // 0x142b19306: mov rax, r10
    rax = v4345;

    // 0x142b19309: shr rax, 0x20
    rax = t65;

    // 0x142b1930d: shr rax, cl
    rax = t66;

    // 0x142b19310: xor rdx, rdi
    rdx = t67;

    // 0x142b19313: imul rdx, rsi
    rdx = t68;

    // 0x142b19317: xor rax, r10
    rax = t69;

    // 0x142b1931a: imul rax, r9
    rax = t70;

    // 0x142b1931e: xor rdx, rax
    rdx = t71;

    // 0x142b1932b: xor rsi, rdx
    rsi = t72;

    // 0x142b19338: mov rdi, rbx
    rdi = v3333;

    // 0x142b1933b: xor rdi, rdx
    rdi = t73;

    // 0x142b1933e: imul rdi, rdx
    rdi = t74;

    // 0x142b19342: mov rcx, rdi
    rcx = v4423;

    // 0x142b19345: shr rcx, 0x3c
    rcx = t75;

    // 0x142b19349: mov r9, rdi
    r9 = v4423;

    // 0x142b1934c: shr r9, 0x20
    r9 = t76;

    // 0x142b19350: shr r9, cl
    r9 = t77;

    // 0x142b19353: xor r9, rdi
    r9 = t78;

    // 0x142b19356: imul r9, rdx
    r9 = t79;

    // 0x142b1935a: xor r9, rax
    r9 = t80;

    // 0x142b19367: xor rcx, r9
    rcx = t81;

    // 0x142b19371: mov r8d, r14d
    r8 = t82;

    // 0x142b19381: sub r14, r11
    r14 = t83;

    // 0x142b1938b: imul r14, rdx
    r14 = v4504;

    // 0x142b1938f: or rcx, rsi
    rcx = t84;

    // 0x142b19392: sete dl
    rdx = t85;

    // 0x142b1939f: mov rdi, rbx
    rdi = v3333;

    // 0x142b193a2: xor rdi, rsi
    rdi = t86;

    // 0x142b193a5: imul rdi, rsi
    rdi = t87;

    // 0x142b193a9: mov rcx, rdi
    rcx = v4549;

    // 0x142b193ac: shr rcx, 0x3c
    rcx = t88;

    // 0x142b193b0: mov r10, rdi
    r10 = v4549;

    // 0x142b193b3: shr r10, 0x20
    r10 = t89;

    // 0x142b193b7: shr r10, cl
    r10 = t90;

    // 0x142b193ba: xor r10, rdi
    r10 = t91;

    // 0x142b193bd: imul r10, rsi
    r10 = t92;

    // 0x142b193c1: and dl, r8b
    rdx = t93;

    // 0x142b193c4: xor r10, rax
    r10 = t94;

    // 0x142b193d9: sete sil
    rsi = t95;

    // 0x142b193dd: movzx ecx, dl
    rcx = t96;

    // 0x142b193e0: and esi, ecx
    rsi = t97;

    // 0x142b193e2: mov r8, rsi
    r8 = v4622;

    // 0x142b193f3: xor rbx, rsi
    rbx = t98;

    // 0x142b193f6: imul rbx, rsi
    rbx = t99;

    // 0x142b193fa: mov rcx, rbx
    rcx = v4651;

    // 0x142b193fd: shr rcx, 0x3c
    rcx = t100;

    // 0x142b19401: mov rdx, rbx
    rdx = v4651;

    // 0x142b19404: shr rdx, 0x20
    rdx = t101;

    // 0x142b19408: shr rdx, cl
    rdx = t102;

    // 0x142b1940b: xor rdx, rbx
    rdx = t103;

    // 0x142b1940e: imul rdx, rsi
    rdx = t104;

    // 0x142b19412: xor rdx, rax
    rdx = t105;

    // 0x142b19415: sub rdx, r11
    rdx = t106;

    // 0x142b19418: sub rdx, r14
    rdx = t107;

    // 0x142b19425: mov r9, qword ptr [rbp - 0x10]
    r9 = v3272;

    // 0x142b19429: mov rdi, r9
    rdi = v4716;

    // 0x142b1942c: xor rdi, rsi
    rdi = t108;

    // 0x142b1942f: imul rdi, rsi
    rdi = t109;

    // 0x142b19433: mov rcx, rdi
    rcx = v4727;

    // 0x142b19436: shr rcx, 0x3c
    rcx = t110;

    // 0x142b1943a: mov rax, rdi
    rax = v4727;

    // 0x142b1943d: shr rax, 0x20
    rax = t111;

    // 0x142b19441: shr rax, cl
    rax = t112;

    // 0x142b1944e: add rbx, rdx
    rbx = t113;

    // 0x142b19451: xor rax, rdi
    rax = t114;

    // 0x142b19454: imul rax, rsi
    rax = t115;

    // 0x142b19462: mov rdi, r9
    rdi = v4716;

    // 0x142b19465: xor rdi, rsi
    rdi = t116;

    // 0x142b19468: imul rdi, rsi
    rdi = t117;

    // 0x142b1946c: mov rcx, rdi
    rcx = v4788;

    // 0x142b1946f: shr rcx, 0x3c
    rcx = t118;

    // 0x142b19473: mov rdx, rdi
    rdx = v4788;

    // 0x142b19476: shr rdx, 0x20
    rdx = t119;

    // 0x142b1947a: shr rdx, cl
    rdx = t120;

    // 0x142b1947d: xor rdx, rdi
    rdx = t121;

    // 0x142b19480: imul rdx, rsi
    rdx = t122;

    // 0x142b19484: xor rax, rdx
    rax = t123;

    // 0x142b19491: mov rdi, r9
    rdi = v4716;

    // 0x142b19494: xor rdi, rsi
    rdi = t124;

    // 0x142b19497: imul rdi, rsi
    rdi = t125;

    // 0x142b1949b: mov rcx, rdi
    rcx = v4846;

    // 0x142b1949e: shr rcx, 0x3c
    rcx = t126;

    // 0x142b194a2: mov r10, rdi
    r10 = v4846;

    // 0x142b194a5: shr r10, 0x20
    r10 = t127;

    // 0x142b194a9: shr r10, cl
    r10 = t128;

    // 0x142b194b6: xor rcx, rax
    rcx = t129;

    // 0x142b194b9: xor r10, rdi
    r10 = t130;

    // 0x142b194bc: imul r10, rsi
    r10 = t131;

    // 0x142b194c0: xor r10, rdx
    r10 = t132;

    // 0x142b194cd: xor rsi, r10
    rsi = t133;

    // 0x142b194d0: or rsi, rcx
    rsi = t134;

    // 0x142b194dd: mov rdi, r9
    rdi = v4716;

    // 0x142b194e0: xor rdi, rax
    rdi = t135;

    // 0x142b194e3: imul rdi, rax
    rdi = t136;

    // 0x142b194e7: mov rcx, rdi
    rcx = v4929;

    // 0x142b194ea: shr rcx, 0x3c
    rcx = t137;

    // 0x142b194ee: mov r10, rdi
    r10 = v4929;

    // 0x142b194f1: shr r10, 0x20
    r10 = t138;

    // 0x142b194f5: shr r10, cl
    r10 = t139;

    // 0x142b194f8: xor r10, rdi
    r10 = t140;

    // 0x142b194fb: imul r10, rax
    r10 = t141;

    // 0x142b194ff: xor r10, rdx
    r10 = t142;

    // 0x142b1950c: xor rcx, r10
    rcx = t143;

    // 0x142b1950f: imul rbx, r8
    rbx = t144;

    // 0x142b19516: mov r15, qword ptr [rbp - 0x20]
    r15 = v2891;

    // 0x142b1951d: lea rax, [r14 + rbx]
    rax = t145;

    // 0x142b19521: add rax, r11
    rax = t146;

    // 0x142b1952e: sub rdi, rax
    rdi = t147;

    // 0x142b19540: or rcx, rsi
    rcx = t148;

    // 0x142b19543: sete r13b
    r13 = t149;

    // 0x142b19551: xor r9, r8
    r9 = t150;

    // 0x142b19554: imul r9, r8
    r9 = t151;

    // 0x142b19558: mov rcx, r9
    rcx = v5062;

    // 0x142b1955b: shr rcx, 0x3c
    rcx = t152;

    // 0x142b19563: mov r12, r9
    r12 = v5062;

    // 0x142b19566: mov r10, r9
    r10 = v5062;

    // 0x142b19569: shr r12, 0x20
    r12 = t153;

    // 0x142b1956d: shr r12, cl
    r12 = t154;

    // 0x142b1957a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3000;

    // 0x142b1957e: mov r9, qword ptr [rbp - 0x70]
    r9 = v3300;

    // 0x142b19586: mov rsi, r15
    rsi = v4991;

    // 0x142b1958c: xor r12, r10
    r12 = t155;

    // 0x142b1958f: imul r12, r8
    r12 = t156;

    // 0x142b19593: xor r12, rdx
    r12 = t157;

    // 0x142b19596: sub r12, r11
    r12 = t158;

    // 0x142b19599: sub r12, r14
    r12 = t159;

    // 0x142b1959c: sub r12, rbx
    r12 = t160;

    // 0x142b1959f: sub r12, rdi
    r12 = v5164;

    // 0x142b195ac: add rcx, r12
    rcx = t161;

    // 0x142b195af: mov r10, qword ptr [rbp - 0x80]
    r10 = v3230;

    // 0x142b195b3: add rax, r10
    rax = t162;

    // 0x142b195b6: add rax, rdi
    rax = v5192;

    // 0x142b195c3: add rdx, rax
    rdx = t163;

    // 0x142b195ca: mov r12, rsi
    r12 = v5123;

    // 0x142b195cd: add rdx, rcx
    rdx = v5210;

    // 0x142b195d0: mov r11, rdx
    r11 = v5224;

    // 0x142b195e1: mov rax, qword ptr [rbp - 0x90]
    rax = v3259;

    // 0x142b195e8: imul r8, rax
    r8 = t164;

    // 0x142b195ec: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3629;

    // 0x142b195f0: lea rcx, [rdx + rax]
    rcx = t165;

    // 0x142b195f4: add r8, rdx
    r8 = t166;

    // 0x142b19601: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3754;

    // 0x142b19608: imul rdx, rsi
    rdx = t167;

    // 0x142b19616: imul rax, rsi
    rax = t168;

    // 0x142b1961a: mov r14, qword ptr [rbp - 0x88]
    r14 = v3903;

    // 0x142b19621: or rsi, r14
    rsi = t169;

    // 0x142b19624: or rsi, qword ptr [rbp - 0x48]
    rsi = v5281;

    // 0x142b19628: imul rsi, rcx
    rsi = t170;

    // 0x142b1962c: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3648;

    // 0x142b19633: sub rdi, rsi
    rdi = t171;

    // 0x142b19636: imul rdi, qword ptr [rbp - 0x40]
    rdi = v5301;

    // 0x142b1963b: sub r8, rsi
    r8 = t172;

    // 0x142b1963e: add rsi, rdi
    rsi = t173;

    // 0x142b19641: sub r8, rdi
    r8 = t174;

    // 0x142b19644: sub rcx, rsi
    rcx = t175;

    // 0x142b19647: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3609;

    // 0x142b1964e: add rdi, rsi
    rdi = t176;

    // 0x142b19651: mov rsi, rcx
    rsi = v5337;

    // 0x142b19654: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4622;

    // 0x142b19658: imul rsi, rbx
    rsi = t177;

    // 0x142b1965c: sub r8, rsi
    r8 = t178;

    // 0x142b1965f: sub rcx, rsi
    rcx = t179;

    // 0x142b19662: add rdi, rsi
    rdi = t180;

    // 0x142b19665: mov r13, qword ptr [rbp - 0x58]
    r13 = v5020;

    // 0x142b1966d: sub rcx, r8
    rcx = v5371;

    // 0x142b19670: add rdi, r8
    rdi = v5379;

    // 0x142b1967d: add rsi, rdi
    rsi = t181;

    // 0x142b19688: add rsi, rcx
    rsi = v5411;

    // 0x142b1968b: mov r15, qword ptr [rbp - 0x10]
    r15 = v2673;

    // 0x142b19696: mov r11, qword ptr [rbp - 0x60]
    r11 = v3901;

    // 0x142b196a8: mov rsi, rcx
    rsi = v5481;

    // 0x142b196ab: or rsi, rbx
    rsi = v5357;

    // 0x142b196b8: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2818;

    // 0x142b196c6: imul rsi, r8
    rsi = t182;

    // 0x142b196cd: add r9, rsi
    r9 = t183;

    // 0x142b196d0: sub rdi, rsi
    rdi = t184;

    // 0x142b196d3: sub r8, rsi
    r8 = t185;

    // 0x142b196da: add r9, rdi
    r9 = v5525;

    // 0x142b196dd: sub r8, rdi
    r8 = v5541;

    // 0x142b196e4: add r8, r9
    r8 = v5553;

    // 0x142b196fb: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2820;

    // 0x142b19702: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3335;

    // 0x142b19709: sub rdi, r8
    rdi = t186;

    // 0x142b1970c: sub rdi, rsi
    rdi = t187;

    // 0x142b1970f: mov r9, rdi
    r9 = v5613;

    // 0x142b1971c: add rdi, r9
    rdi = t188;

    // 0x142b1971f: or rcx, r13
    rcx = v5387;

    // 0x142b19722: or rcx, r12
    rcx = v5222;

    // 0x142b19725: or rcx, rbx
    rcx = v5357;

    // 0x142b19728: imul rcx, rdi
    rcx = t189;

    // 0x142b1972c: add rsi, r8
    rsi = t190;

    // 0x142b19739: add rdi, rsi
    rdi = t191;

    // 0x142b1973c: add rdi, rcx
    rdi = t192;

    // 0x142b19750: add rcx, r8
    rcx = t193;

    // 0x142b1975d: mov r12, r11
    r12 = v5466;

    // 0x142b19763: add rcx, rsi
    rcx = t194;

    // 0x142b19799: lea r9d, [r8 + rcx]
    r9 = t195;

    // 0x142b1979d: mov r11, r14
    r11 = v5279;

    // 0x142b197a0: imul r9d, r11d
    r9 = t195;

    // 0x142b197a4: sub r8d, r9d
    r8 = t196;

    // 0x142b197a7: add r9d, edi
    r9 = t197;

    // 0x142b197aa: lea edi, [r8 + rsi]
    rdi = t198;

    // 0x142b197be: add r8d, r14d
    r8 = t199;

    // 0x142b197c1: sub r8d, edi
    r8 = t199;

    // 0x142b197c4: add r9d, edi
    r9 = t197;

    // 0x142b197cb: lea edi, [r8 + r9]
    rdi = t197;

    // 0x142b197cf: add edi, 0x405380b5
    rdi = t200;

    // 0x142b197e0: shr rcx, 0x20
    rcx = t201;

    // 0x142b197f2: sub ecx, r8d
    rcx = t202;

    // 0x142b197f5: imul ecx, r11d
    rcx = t202;

    // 0x142b197f9: add ecx, r8d
    rcx = t203;

    // 0x142b19800: sub esi, ecx
    rsi = t204;

    // 0x142b19809: sub r14d, ecx
    r14 = t205;

    // 0x142b1980c: add ecx, esi
    rcx = t203;

    // 0x142b1980e: sub r14d, esi
    r14 = t205;

    // 0x142b19815: add r14d, ecx
    r14 = t203;

    // 0x142b1985e: add rcx, rax
    rcx = t206;

    // 0x142b19861: imul rcx, r11
    rcx = v6063;

    // 0x142b19865: sub rax, rcx
    rax = t207;

    // 0x142b19872: add rsi, rax
    rsi = t208;

    // 0x142b1987a: sub rax, rsi
    rax = v6075;

    // 0x142b19887: add rdi, rax
    rdi = t209;

    // 0x142b1988a: imul rdi, qword ptr [rbp - 0x40]
    rdi = v6107;

    // 0x142b1988f: sub rax, rdi
    rax = t210;

    // 0x142b1989c: add r8, rax
    r8 = t211;

    // 0x142b1989f: imul r8, qword ptr [rbp - 0x38]
    r8 = t212;

    // 0x142b198a4: sub rax, r8
    rax = t213;

    // 0x142b198b1: add r9, rax
    r9 = t214;

    // 0x142b198b8: sub rax, r9
    rax = v6141;

    // 0x142b198c5: add r10, rax
    r10 = t215;

    // 0x142b198cd: add rdx, qword ptr [rbp - 0x50]
    rdx = t216;

    // 0x142b198d1: add rdx, rcx
    rdx = t217;

    // 0x142b198d4: add rdx, rsi
    rdx = v6193;

    // 0x142b198d7: add rdx, rdi
    rdx = t218;

    // 0x142b198da: add rdx, r8
    rdx = t219;

    // 0x142b198dd: add rdx, r9
    rdx = v6217;

    // 0x142b198e0: add rdx, r10
    rdx = v6225;

    // 0x142b198ed: add rax, rdx
    rax = t220;

    // 0x142b198f0: add rax, qword ptr [rbp - 0x18]
    rax = t221;

    // 0x142b198f4: mov r12, r15
    r12 = v5442;

    // 0x142b198fe: pop rbp
    rbp = v2057;

    // 0x1403ae2eb: mov rsp, r12
    rsp = v6259;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5434;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5573;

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
    rdx = v5676;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ae2fb: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t222;
    *(uint8_t*)0x7fff001fee4e = t223;
    *(uint8_t*)0x7fff001fee4d = t224;
    *(uint8_t*)0x7fff001fee4c = t225;
    *(uint8_t*)0x7fff001fee4b = t226;
    *(uint8_t*)0x7fff001fee4a = t227;
    *(uint8_t*)0x7fff001fee49 = t228;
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
    *(uint8_t*)0x7fff001fee77 = t229;
    *(uint8_t*)0x7fff001fee76 = t230;
    *(uint8_t*)0x7fff001fee75 = t231;
    *(uint8_t*)0x7fff001fee74 = t232;
    *(uint8_t*)0x7fff001fee73 = t233;
    *(uint8_t*)0x7fff001fee72 = t234;
    *(uint8_t*)0x7fff001fee71 = t235;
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
    *(uint8_t*)0x7fff001fee97 = t236;
    *(uint8_t*)0x7fff001fee96 = t237;
    *(uint8_t*)0x7fff001fee95 = t238;
    *(uint8_t*)0x7fff001fee94 = t239;
    *(uint8_t*)0x7fff001fee93 = t240;
    *(uint8_t*)0x7fff001fee92 = t241;
    *(uint8_t*)0x7fff001fee91 = t242;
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
    *(uint8_t*)0x7fff001feecf = t243;
    *(uint8_t*)0x7fff001feece = t244;
    *(uint8_t*)0x7fff001feecd = t245;
    *(uint8_t*)0x7fff001feecc = t246;
    *(uint8_t*)0x7fff001feecb = t247;
    *(uint8_t*)0x7fff001feeca = t248;
    *(uint8_t*)0x7fff001feec9 = t249;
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
    *(uint8_t*)0x7fff001fee27 = t250;
    *(uint8_t*)0x7fff001fee26 = t251;
    *(uint8_t*)0x7fff001fee25 = t252;
    *(uint8_t*)0x7fff001fee24 = t253;
    *(uint8_t*)0x7fff001fee23 = t254;
    *(uint8_t*)0x7fff001fee22 = t255;
    *(uint8_t*)0x7fff001fee21 = t256;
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
    *(uint8_t*)0x7fff001fef2f = t257;
    *(uint8_t*)0x7fff001fef2e = t258;
    *(uint8_t*)0x7fff001fef2d = t259;
    *(uint8_t*)0x7fff001fef2c = t260;
    *(uint8_t*)0x7fff001fef2b = t261;
    *(uint8_t*)0x7fff001fef2a = t262;
    *(uint8_t*)0x7fff001fef29 = t263;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t264;
    *(uint8_t*)0x7fff001fef3e = t265;
    *(uint8_t*)0x7fff001fef3d = t266;
    *(uint8_t*)0x7fff001fef3c = t267;
    *(uint8_t*)0x7fff001fef3b = t268;
    *(uint8_t*)0x7fff001fef3a = t269;
    *(uint8_t*)0x7fff001fef39 = t270;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t271;
    *(uint8_t*)0x7fff001fef46 = t272;
    *(uint8_t*)0x7fff001fef45 = t273;
    *(uint8_t*)0x7fff001fef44 = t274;
    *(uint8_t*)0x7fff001fef43 = t275;
    *(uint8_t*)0x7fff001fef42 = t276;
    *(uint8_t*)0x7fff001fef41 = t277;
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
    *(uint8_t*)0x7fff001fef67 = t278;
    *(uint8_t*)0x7fff001fef66 = t279;
    *(uint8_t*)0x7fff001fef65 = t280;
    *(uint8_t*)0x7fff001fef64 = t281;
    *(uint8_t*)0x7fff001fef63 = t282;
    *(uint8_t*)0x7fff001fef62 = t283;
    *(uint8_t*)0x7fff001fef61 = t284;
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
    *(uint8_t*)0x7fff001fef97 = t285;
    *(uint8_t*)0x7fff001fef96 = t286;
    *(uint8_t*)0x7fff001fef95 = t287;
    *(uint8_t*)0x7fff001fef94 = t288;
    *(uint8_t*)0x7fff001fef93 = t289;
    *(uint8_t*)0x7fff001fef92 = t290;
    *(uint8_t*)0x7fff001fef91 = t291;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t292;
    *(uint8_t*)0x7fff001fef9e = t293;
    *(uint8_t*)0x7fff001fef9d = t294;
    *(uint8_t*)0x7fff001fef9c = t295;
    *(uint8_t*)0x7fff001fef9b = t296;
    *(uint8_t*)0x7fff001fef9a = t297;
    *(uint8_t*)0x7fff001fef99 = t298;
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
    *(uint8_t*)0x7fff001fefb7 = t299;
    *(uint8_t*)0x7fff001fefb6 = t300;
    *(uint8_t*)0x7fff001fefb5 = t301;
    *(uint8_t*)0x7fff001fefb4 = t302;
    *(uint8_t*)0x7fff001fefb3 = t303;
    *(uint8_t*)0x7fff001fefb2 = t304;
    *(uint8_t*)0x7fff001fefb1 = t305;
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

    // 0x1403c2aa5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14136ce14: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14136ce22: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14136ce34: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14136ce49: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x88;
    *(uint8_t*)0x7fff001fefee = 0xf8;
    *(uint8_t*)0x7fff001fefed = 0x91;
    *(uint8_t*)0x7fff001fefec = 0x7a;
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x142b18dd1: push rbp
    *(uint8_t*)0x7fff001fee37 = t278;
    *(uint8_t*)0x7fff001fee36 = t279;
    *(uint8_t*)0x7fff001fee35 = t280;
    *(uint8_t*)0x7fff001fee34 = t281;
    *(uint8_t*)0x7fff001fee33 = t282;
    *(uint8_t*)0x7fff001fee32 = t283;
    *(uint8_t*)0x7fff001fee31 = t284;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b18e0e: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t306;
    *(uint8_t*)0x7fff001fed76 = t307;
    *(uint8_t*)0x7fff001fed75 = t308;
    *(uint8_t*)0x7fff001fed74 = t309;
    *(uint8_t*)0x7fff001fed73 = t310;
    *(uint8_t*)0x7fff001fed72 = t311;
    *(uint8_t*)0x7fff001fed71 = t312;
    *(uint64_t*)0x7fff001fed70 = v2820;

    // 0x142b18e31: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb841f54f9f0b19c2;

    // 0x142b18e38: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2891;

    // 0x142b18e46: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2e9bdef000ad33c;

    // 0x142b18e57: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2e9bdef000ad33b;

    // 0x142b18e5d: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142b18e9c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3000;

    // 0x142b18ed2: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x142b18f3b: cmp rdi, rdx
    *(bytes<0>*)<sym> = v3186;

    // 0x142b18f48: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x9b;
    *(uint8_t*)0x7fff001fedb6 = 0x4c;
    *(uint8_t*)0x7fff001fedb5 = 0x7;
    *(uint8_t*)0x7fff001fedb4 = 0x85;
    *(uint8_t*)0x7fff001fedb3 = 0x4f;
    *(uint8_t*)0x7fff001fedb2 = 0x4d;
    *(uint8_t*)0x7fff001fedb1 = 0xfc;
    *(uint64_t*)0x7fff001fedb0 = v3230;

    // 0x142b18f4c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b18f56: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t313;
    *(uint8_t*)0x7fff001feda6 = t314;
    *(uint8_t*)0x7fff001feda5 = t315;
    *(uint8_t*)0x7fff001feda4 = t316;
    *(uint8_t*)0x7fff001feda3 = t317;
    *(uint8_t*)0x7fff001feda2 = t318;
    *(uint8_t*)0x7fff001feda1 = t319;
    *(uint64_t*)0x7fff001feda0 = v3259;

    // 0x142b18f62: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t320;
    *(uint8_t*)0x7fff001fee26 = t321;
    *(uint8_t*)0x7fff001fee25 = t322;
    *(uint8_t*)0x7fff001fee24 = t323;
    *(uint8_t*)0x7fff001fee23 = t324;
    *(uint8_t*)0x7fff001fee22 = t325;
    *(uint8_t*)0x7fff001fee21 = t326;
    *(uint64_t*)0x7fff001fee20 = v3272;

    // 0x142b18f73: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0xb7;
    *(uint8_t*)0x7fff001fedc6 = 0x50;
    *(uint8_t*)0x7fff001fedc5 = 0x25;
    *(uint8_t*)0x7fff001fedc4 = 0xaa;
    *(uint8_t*)0x7fff001fedc3 = 0x16;
    *(uint8_t*)0x7fff001fedc2 = 0xb4;
    *(uint8_t*)0x7fff001fedc1 = 0x1e;
    *(uint64_t*)0x7fff001fedc0 = v3300;

    // 0x142b18f7f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v3318;

    // 0x142b18f9b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t327;
    *(uint8_t*)0x7fff001fed86 = t328;
    *(uint8_t*)0x7fff001fed85 = t329;
    *(uint8_t*)0x7fff001fed84 = t330;
    *(uint8_t*)0x7fff001fed83 = t331;
    *(uint8_t*)0x7fff001fed82 = t332;
    *(uint8_t*)0x7fff001fed81 = t333;
    *(uint64_t*)0x7fff001fed80 = v3335;

    // 0x142b190a5: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x70;
    *(uint8_t*)0x7fff001fed8e = 0xc;
    *(uint8_t*)0x7fff001fed8d = 0x10;
    *(uint8_t*)0x7fff001fed8c = 0xf3;
    *(uint8_t*)0x7fff001fed8b = 0x7e;
    *(uint8_t*)0x7fff001fed8a = 0xa5;
    *(uint8_t*)0x7fff001fed89 = 0x9;
    *(uint64_t*)0x7fff001fed88 = v3609;

    // 0x142b190b9: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x4e;
    *(uint8_t*)0x7fff001fedce = 0xa9;
    *(uint8_t*)0x7fff001fedcd = 0x2b;
    *(uint8_t*)0x7fff001fedcc = 0x94;
    *(uint8_t*)0x7fff001fedcb = 0xa1;
    *(uint8_t*)0x7fff001fedca = 0xee;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v3629;

    // 0x142b190c0: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x4e;
    *(uint8_t*)0x7fff001fed96 = 0xa9;
    *(uint8_t*)0x7fff001fed95 = 0x2b;
    *(uint8_t*)0x7fff001fed94 = 0x94;
    *(uint8_t*)0x7fff001fed93 = 0xa1;
    *(uint8_t*)0x7fff001fed92 = 0xee;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3648;

    // 0x142b19107: cmp r9, rcx
    *(bytes<0>*)<sym> = t334;

    // 0x142b19112: and ecx, r8d
    *(bytes<0>*)<sym> = t335;

    // 0x142b19115: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t336;
    *(uint8_t*)0x7fff001fed9e = t337;
    *(uint8_t*)0x7fff001fed9d = t338;
    *(uint8_t*)0x7fff001fed9c = t339;
    *(uint8_t*)0x7fff001fed9b = t340;
    *(uint8_t*)0x7fff001fed9a = t341;
    *(uint8_t*)0x7fff001fed99 = t342;
    *(uint64_t*)0x7fff001fed98 = v3754;

    // 0x142b1912c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3b67ede61caf622a;

    // 0x142b19196: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3903;

    // 0x142b191a0: mov dword ptr [rbp - 0x2c], r9d
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint32_t*)0x7fff001fee04 = 0x1;

    // 0x142b191c5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xdfff40c4852af276;

    // 0x142b191cf: mov dword ptr [rbp - 0x30], r8d
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x142b19215: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1d92ed48d4d89d17;

    // 0x142b1921f: mov dword ptr [rbp - 0x28], r8d
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee08 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x142b1925f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x27ab05899e845da8;

    // 0x142b19269: mov dword ptr [rbp - 0x24], r8d
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x142b19297: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4207;

    // 0x142b192a5: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x9c;
    *(uint8_t*)0x7fff001fedbe = 0x28;
    *(uint8_t*)0x7fff001fedbd = 0x3f;
    *(uint8_t*)0x7fff001fedbc = 0xbc;
    *(uint8_t*)0x7fff001fedbb = 0xf5;
    *(uint8_t*)0x7fff001fedba = 0x4d;
    *(uint8_t*)0x7fff001fedb9 = 0xe4;
    *(uint64_t*)0x7fff001fedb8 = v4236;

    // 0x142b1936a: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x88;
    *(uint8_t*)0x7fff001fedd6 = 0xf8;
    *(uint8_t*)0x7fff001fedd5 = 0x91;
    *(uint8_t*)0x7fff001fedd4 = 0x7a;
    *(uint8_t*)0x7fff001fedd3 = 0xb4;
    *(uint8_t*)0x7fff001fedd2 = 0x8d;
    *(uint8_t*)0x7fff001fedd1 = 0x40;
    *(uint64_t*)0x7fff001fedd0 = v3901;

    // 0x142b19371: mov r8d, r14d
    *(bytes<0>*)<sym> = t343;

    // 0x142b19387: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4512;

    // 0x142b193d1: cmp r10, rcx
    *(bytes<0>*)<sym> = t344;

    // 0x142b193dd: movzx ecx, dl
    *(bytes<0>*)<sym> = t345;
    *(bytes<0>*)<sym> = t346;

    // 0x142b193e0: and esi, ecx
    *(bytes<0>*)<sym> = t347;

    // 0x142b193e5: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t348;
    *(uint8_t*)0x7fff001fedfe = t349;
    *(uint8_t*)0x7fff001fedfd = t350;
    *(uint8_t*)0x7fff001fedfc = t351;
    *(uint8_t*)0x7fff001fedfb = t352;
    *(uint8_t*)0x7fff001fedfa = t353;
    *(uint8_t*)0x7fff001fedf9 = t354;
    *(uint64_t*)0x7fff001fedf8 = v4622;

    // 0x142b19535: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5020;

    // 0x142b1955f: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xee;
    *(uint64_t*)0x7fff001fee20 = v2673;

    // 0x142b19582: mov qword ptr [rcx + rsi], r9
    *(uint8_t*)0x7fff001ff00f = 0xb7;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x25;
    *(uint8_t*)0x7fff001ff00c = 0xaa;
    *(uint8_t*)0x7fff001ff00b = 0x16;
    *(uint8_t*)0x7fff001ff00a = 0xb4;
    *(uint8_t*)0x7fff001ff009 = 0x1e;
    *(uint64_t*)0x7fff001ff008 = v5108;

    // 0x142b195d3: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t355;
    *(uint8_t*)0x7fff001fee1e = t356;
    *(uint8_t*)0x7fff001fee1d = t357;
    *(uint8_t*)0x7fff001fee1c = t358;
    *(uint8_t*)0x7fff001fee1b = t359;
    *(uint8_t*)0x7fff001fee1a = t360;
    *(uint8_t*)0x7fff001fee19 = t361;
    *(uint64_t*)0x7fff001fee18 = v5224;

    // 0x142b19680: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5222;

    // 0x142b1968f: mov qword ptr [r15], r11
    *(uint8_t*)0x7fff001fee47 = t362;
    *(uint8_t*)0x7fff001fee46 = t363;
    *(uint8_t*)0x7fff001fee45 = t364;
    *(uint8_t*)0x7fff001fee44 = t365;
    *(uint8_t*)0x7fff001fee43 = t366;
    *(uint8_t*)0x7fff001fee42 = t367;
    *(uint8_t*)0x7fff001fee41 = t368;
    *(uint64_t*)0x7fff001fee40 = v5232;

    // 0x142b19692: mov qword ptr [r15 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t369;
    *(uint8_t*)0x7fff001fee4e = t370;
    *(uint8_t*)0x7fff001fee4d = t371;
    *(uint8_t*)0x7fff001fee4c = t372;
    *(uint8_t*)0x7fff001fee4b = t373;
    *(uint8_t*)0x7fff001fee4a = t374;
    *(uint8_t*)0x7fff001fee49 = t375;
    *(uint64_t*)0x7fff001fee48 = v5434;

    // 0x142b196e7: mov qword ptr [r15 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t376;
    *(uint8_t*)0x7fff001fef36 = t377;
    *(uint8_t*)0x7fff001fef35 = t378;
    *(uint8_t*)0x7fff001fef34 = t379;
    *(uint8_t*)0x7fff001fef33 = t380;
    *(uint8_t*)0x7fff001fef32 = t381;
    *(uint8_t*)0x7fff001fef31 = t382;
    *(uint64_t*)0x7fff001fef30 = v5573;

    // 0x142b1973f: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t383;
    *(uint8_t*)0x7fff001fefb6 = t384;
    *(uint8_t*)0x7fff001fefb5 = t385;
    *(uint8_t*)0x7fff001fefb4 = t386;
    *(uint8_t*)0x7fff001fefb3 = t387;
    *(uint8_t*)0x7fff001fefb2 = t388;
    *(uint8_t*)0x7fff001fefb1 = t389;
    *(uint64_t*)0x7fff001fefb0 = v5676;

    // 0x142b19799: lea r9d, [r8 + rcx]
    *(bytes<0>*)<sym> = t390;

    // 0x142b197a4: sub r8d, r9d
    *(bytes<0>*)<sym> = t391;

    // 0x142b197a7: add r9d, edi
    *(bytes<0>*)<sym> = t392;

    // 0x142b197aa: lea edi, [r8 + rsi]
    *(bytes<0>*)<sym> = t393;

    // 0x142b197be: add r8d, r14d
    *(bytes<0>*)<sym> = t394;

    // 0x142b197cf: add edi, 0x405380b5
    *(bytes<0>*)<sym> = t395;

    // 0x142b197d5: mov dword ptr [r15 + 0x198], edi
    *(uint8_t*)0x7fff001fefdb = t396;
    *(uint8_t*)0x7fff001fefda = t397;
    *(uint8_t*)0x7fff001fefd9 = t398;
    *(uint32_t*)0x7fff001fefd8 = v5863;

    // 0x142b197f2: sub ecx, r8d
    *(bytes<0>*)<sym> = t399;

    // 0x142b197f9: add ecx, r8d
    *(bytes<0>*)<sym> = t400;

    // 0x142b19800: sub esi, ecx
    *(bytes<0>*)<sym> = t401;

    // 0x142b19809: sub r14d, ecx
    *(bytes<0>*)<sym> = t402;

    // 0x142b19818: mov dword ptr [r15 + 0x19c], r14d
    *(uint8_t*)0x7fff001fefdf = t403;
    *(uint8_t*)0x7fff001fefde = t404;
    *(uint8_t*)0x7fff001fefdd = t405;
    *(uint8_t*)0x7fff001fefdc = t406;
    *(uint32_t*)0x7fff001fefdc = v5911;

    // 0x142b1983b: mov dword ptr [r15 + 0x1a0], r12d
    *(uint8_t*)0x7fff001fefe3 = 0xd9;
    *(uint8_t*)0x7fff001fefe2 = 0x65;
    *(uint8_t*)0x7fff001fefe1 = 0xb;
    *(uint32_t*)0x7fff001fefe0 = 0xd9650b37;

    // 0x142b1984d: mov qword ptr [r15 + 0x1a4], rcx
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x40;
    *(uint8_t*)0x7fff001fefe6 = 0x3d;
    *(uint8_t*)0x7fff001fefe5 = 0xa6;
    *(uint64_t*)0x7fff001fefe4 = v6042;

    // 0x1403ae2ee: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xe2;
    *(uint64_t*)0x7fff001fee38 = 0x1403ae2f3;

    // 0x1403ae2fb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xe2;
    *(uint64_t*)0x7fff001feff8 = 0x1403ae2ff;

    // 0xb75025aa16b41ec9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t407;
    *(uint8_t*)0xb75025aa16b41ec9 = t407;

    // 0xb75025aa16b41ecb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t408;
    *(uint8_t*)0xb75025aa16b41ec9 = t408;

    // 0xb75025aa16b41ecd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t409;
    *(uint8_t*)0xb75025aa16b41ec9 = t409;

    // 0xb75025aa16b41ecf: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t410;
    *(uint8_t*)0xb75025aa16b41ec9 = t410;

    // 0xb75025aa16b41ed1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t411;
    *(uint8_t*)0xb75025aa16b41ec9 = t411;

    // 0xb75025aa16b41ed3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t412;
    *(uint8_t*)0xb75025aa16b41ec9 = t412;

    // 0xb75025aa16b41ed5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t413;
    *(uint8_t*)0xb75025aa16b41ec9 = t413;

    // 0xb75025aa16b41ed7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t414;
    *(uint8_t*)0xb75025aa16b41ec9 = t414;

    // 0xb75025aa16b41ed9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t415;
    *(uint8_t*)0xb75025aa16b41ec9 = t415;

    // 0xb75025aa16b41edb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t416;
    *(uint8_t*)0xb75025aa16b41ec9 = t416;

    // 0xb75025aa16b41edd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t417;
    *(uint8_t*)0xb75025aa16b41ec9 = t417;

    // 0xb75025aa16b41edf: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t418;
    *(uint8_t*)0xb75025aa16b41ec9 = t418;

    // 0xb75025aa16b41ee1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t419;
    *(uint8_t*)0xb75025aa16b41ec9 = t419;

    // 0xb75025aa16b41ee3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t420;
    *(uint8_t*)0xb75025aa16b41ec9 = t420;

    // 0xb75025aa16b41ee5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t421;
    *(uint8_t*)0xb75025aa16b41ec9 = t421;

    // 0xb75025aa16b41ee7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t422;
    *(uint8_t*)0xb75025aa16b41ec9 = t422;

    // 0xb75025aa16b41ee9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t423;
    *(uint8_t*)0xb75025aa16b41ec9 = t423;

    // 0xb75025aa16b41eeb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t424;
    *(uint8_t*)0xb75025aa16b41ec9 = t424;

    // 0xb75025aa16b41eed: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t425;
    *(uint8_t*)0xb75025aa16b41ec9 = t425;

    // 0xb75025aa16b41eef: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t426;
    *(uint8_t*)0xb75025aa16b41ec9 = t426;

    // 0xb75025aa16b41ef1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t427;
    *(uint8_t*)0xb75025aa16b41ec9 = t427;

    // 0xb75025aa16b41ef3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t428;
    *(uint8_t*)0xb75025aa16b41ec9 = t428;

    // 0xb75025aa16b41ef5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t429;
    *(uint8_t*)0xb75025aa16b41ec9 = t429;

    // 0xb75025aa16b41ef7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t430;
    *(uint8_t*)0xb75025aa16b41ec9 = t430;

    // 0xb75025aa16b41ef9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t431;
    *(uint8_t*)0xb75025aa16b41ec9 = t431;

    // 0xb75025aa16b41efb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t432;
    *(uint8_t*)0xb75025aa16b41ec9 = t432;

    // 0xb75025aa16b41efd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t433;
    *(uint8_t*)0xb75025aa16b41ec9 = t433;

    // 0xb75025aa16b41eff: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t434;
    *(uint8_t*)0xb75025aa16b41ec9 = t434;

    // 0xb75025aa16b41f01: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t435;
    *(uint8_t*)0xb75025aa16b41ec9 = t435;

    // 0xb75025aa16b41f03: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t436;
    *(uint8_t*)0xb75025aa16b41ec9 = t436;

    // 0xb75025aa16b41f05: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t437;
    *(uint8_t*)0xb75025aa16b41ec9 = t437;

    // 0xb75025aa16b41f07: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t438;
    *(uint8_t*)0xb75025aa16b41ec9 = t438;

    // 0xb75025aa16b41f09: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t439;
    *(uint8_t*)0xb75025aa16b41ec9 = t439;

    // 0xb75025aa16b41f0b: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t440;
    *(uint8_t*)0xb75025aa16b41ec9 = t440;

    // 0xb75025aa16b41f0d: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t441;
    *(uint8_t*)0xb75025aa16b41ec9 = t441;

    // 0xb75025aa16b41f0f: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t442;
    *(uint8_t*)0xb75025aa16b41ec9 = t442;

    // 0xb75025aa16b41f11: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t443;
    *(uint8_t*)0xb75025aa16b41ec9 = t443;

    // 0xb75025aa16b41f13: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t444;
    *(uint8_t*)0xb75025aa16b41ec9 = t444;

    // 0xb75025aa16b41f15: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t445;
    *(uint8_t*)0xb75025aa16b41ec9 = t445;

    // 0xb75025aa16b41f17: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t446;
    *(uint8_t*)0xb75025aa16b41ec9 = t446;

    // 0xb75025aa16b41f19: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t447;
    *(uint8_t*)0xb75025aa16b41ec9 = t447;

    // 0xb75025aa16b41f1b: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t448;
    *(uint8_t*)0xb75025aa16b41ec9 = t448;

    // 0xb75025aa16b41f1d: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t449;
    *(uint8_t*)0xb75025aa16b41ec9 = t449;
```
