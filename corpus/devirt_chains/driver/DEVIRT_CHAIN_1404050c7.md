# Devirtualized pseudocode — chain driver_1404050c7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404050c7` |
| seed | `0xf10421d915ad199b` |
| insns_emulated | `4000` |
| expected_insns | `1718` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25720` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1611 |
| raw mem_writes | 6301 |
| stmts after lifting | 3626 |
| constant-only writes before fold | 1858 |
| constant-only writes after fold  | 1858 |
| byte-stores coalesced | 199 |
| stmts killed by DCE | 1319 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.94 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25722
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2792)
    t2 = (v4441 ^ v4439)
    t3 = (v4443 * v4439)
    t4 = (v4454 >> 0x3c)
    t5 = (v4463 >> 0x20)
    t6 = (v4465 >> (zext<64>(extract<7:0>(v4456)) & 0x3f))
    t7 = (v4472 ^ v4450)
    t8 = (v4500 ^ v4498)
    t9 = (v4502 * v4498)
   t10 = (v4513 >> 0x3c)
   t11 = (v4522 >> 0x20)
   t12 = (v4524 >> (zext<64>(extract<7:0>(v4515)) & 0x3f))
   t13 = (v4531 ^ v4509)
   t14 = (v4538 * v4498)
   t15 = (v4491 * v4439)
   t16 = (v4549 ^ v4545)
   t17 = (v4562 ^ v4560)
   t18 = (v4564 * v4560)
   t19 = (v4575 >> 0x3c)
   t20 = (v4584 >> 0x20)
   t21 = (v4586 >> (zext<64>(extract<7:0>(v4577)) & 0x3f))
   t22 = (v4600 + v4553)
   t23 = (v4593 ^ v4571)
   t24 = (v4610 * v4560)
   t25 = (v4617 ^ v4545)
   t26 = (v4630 ^ v4628)
   t27 = (v4632 * v4628)
   t28 = (v4643 >> 0x3c)
   t29 = (v4652 >> 0x20)
   t30 = (v4654 >> (zext<64>(extract<7:0>(v4645)) & 0x3f))
   t31 = (v4668 ^ v4621)
   t32 = (v4661 ^ v4639)
   t33 = (v4677 * v4628)
   t34 = (v4684 ^ v4545)
   t35 = (v4695 ^ v4688)
   t36 = (v4697 | v4670)
   t37 = concat(0x0, ((v4784 == 1) ? 0x1 : 0x0))
   t38 = (v4016 ^ v4788)
   t39 = (v4790 * v4788)
   t40 = (v4801 >> 0x3c)
   t41 = (v4810 >> 0x20)
   t42 = (v4812 >> (zext<64>(extract<7:0>(v4803)) & 0x3f))
   t43 = (v4819 ^ v4797)
   t44 = (v4837 * v4788)
   t45 = (v4844 ^ v4545)
   t46 = concat(0x0, ((v4863 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4869)
   t48 = (v4870 * v4602)
   t49 = (v5081 - v4881)
   t50 = (v5083 + 0x85fa8)
   t51 = (v5110 + v4881)
   t52 = (v5362 - v5354)
   t53 = (v5372 + v5364)
   t54 = (v5590 - v5426)
   t55 = (v5800 - v5426)
   t56 = (v5802 - v5613)
   t57 = (v5858 + v5810)
   t58 = (v5892 + v5426)
   t59 = (v5902 - v5426)
   t60 = (v5904 - v5613)
   t61 = (v5946 - v5894)
   t62 = (v5920 - v5958)
   t63 = (v5983 + v5975)
   t64 = (v5894 + v3873)
   t65 = (v5993 + v5958)
   t66 = (v6009 + v6001)
   t67 = (v6011 + v6032)
   t68 = (v6057 - v6055)
   t69 = (v6148 + v6055)
   t70 = (v6281 - v6055)
   t71 = (v6302 * v6055)
   t72 = (v6304 - v6298)
   t73 = (v6318 + v6298)
   t74 = (v6617 + v6322)
   t75 = -(v6322)
   t76 = (v6703 - v6705)
   t77 = (v6715 + v6705)
   t78 = (v6738 - v6740)
   t79 = (v6750 + v6740)
   t80 = (v6773 - v6775)
   t81 = (v6785 + v6775)
   t82 = (v6848 - v6850)
   t83 = (v6860 + v6850)
   t84 = (v6637 + v6619)
   t85 = (v6902 - v6904)
   t86 = (v6914 + v6904)
   t87 = (v7066 - v7076)
   t88 = (v7086 + v7078)
   t89 = (v7076 + v7102)
   t90 = (v7110 + v7096)
   t91 = (v7220 + v6036)
   t92 = (v7469 ^ v6789)
   t93 = (v8292 ^ v8288)
   t94 = (v8294 * v8288)
   t95 = (v8305 >> 0x3c)
   t96 = (v8314 >> 0x20)
   t97 = (v8316 >> (zext<64>(extract<7:0>(v8307)) & 0x3f))
   t98 = (v8332 ^ v8330)
   t99 = (v8334 * v8330)
  t100 = (v8345 >> 0x3c)
  t101 = (v8354 >> 0x20)
  t102 = (v8356 >> (zext<64>(extract<7:0>(v8347)) & 0x3f))
  t103 = (v8323 ^ v8301)
  t104 = (v8370 * v8288)
  t105 = (v8363 ^ v8341)
  t106 = (v8381 * v8330)
  t107 = (v8377 ^ v8388)
  t108 = (v8399 ^ v8392)
  t109 = (v8412 ^ v8408)
  t110 = (v8414 * v8408)
  t111 = (v8425 >> 0x3c)
  t112 = (v8434 >> 0x20)
  t113 = (v8436 >> (zext<64>(extract<7:0>(v8427)) & 0x3f))
  t114 = (v8443 ^ v8421)
  t115 = (v8450 * v8408)
  t116 = (v8457 ^ v8388)
  t117 = (v8468 ^ v8461)
  t118 = (v8470 | v8401)
  t119 = concat(0x0, ((v8518 == 1) ? 0x1 : 0x0))
  t120 = (v8524 ^ v8522)
  t121 = (v8528 * v8522)
  t122 = (v8539 >> 0x3c)
  t123 = (v8548 >> 0x20)
  t124 = (v8550 >> (zext<64>(extract<7:0>(v8541)) & 0x3f))
  t125 = (v8557 ^ v8535)
  t126 = (v8564 * v8522)
  t127 = (v8571 ^ v8388)
  t128 = concat(0x0, ((v8590 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v8596)
  t130 = (v8615 * v8604)
  t131 = (v8479 + v8635)
  t132 = (v8608 - v8650)
  t133 = (v8666 + v8658)
  t134 = (v8701 - v8635)
  t135 = (v8650 + v8486)
  t136 = (v8709 - v8727)
  t137 = (v8717 + v8727)
  t138 = (v8849 ^ v8847)
  t139 = (v8851 * v8847)
  t140 = (v8862 >> 0x3c)
  t141 = (v8871 >> 0x20)
  t142 = (v8873 >> (zext<64>(extract<7:0>(v8864)) & 0x3f))
  t143 = (v8880 ^ v8858)
  t144 = (v8900 ^ v8896)
  t145 = (v8902 * v8896)
  t146 = (v8913 >> 0x3c)
  t147 = (v8922 >> 0x20)
  t148 = (v8924 >> (zext<64>(extract<7:0>(v8915)) & 0x3f))
  t149 = (v8894 * v8847)
  t150 = (v8938 ^ v8388)
  t151 = (v8931 ^ v8909)
  t152 = (v8960 * v8896)
  t153 = (v8973 ^ v8971)
  t154 = (v8975 * v8971)
  t155 = (v8986 >> 0x3c)
  t156 = (v8995 >> 0x20)
  t157 = (v8997 >> (zext<64>(extract<7:0>(v8988)) & 0x3f))
  t158 = (v9004 ^ v8982)
  t159 = (v9011 * v8971)
  t160 = (v8967 ^ v9018)
  t161 = (v9031 ^ v9029)
  t162 = (v9033 * v9029)
  t163 = (v9044 >> 0x3c)
  t164 = (v9053 >> 0x20)
  t165 = (v9055 >> (zext<64>(extract<7:0>(v9046)) & 0x3f))
  t166 = (v9069 ^ v9022)
  t167 = (v9062 ^ v9040)
  t168 = (v9078 * v9029)
  t169 = (v9085 ^ v9018)
  t170 = (v9096 ^ v9089)
  t171 = (v9105 + v8942)
  t172 = (v9107 * v8604)
  t173 = (v9098 | v9071)
  t174 = concat(0x0, ((v9131 == 1) ? 0x1 : 0x0))
  t175 = (v9137 ^ v9135)
  t176 = (v9141 * v9135)
  t177 = (v9152 >> 0x3c)
  t178 = (v9161 >> 0x20)
  t179 = (v9163 >> (zext<64>(extract<7:0>(v9154)) & 0x3f))
  t180 = (v9170 ^ v9148)
  t181 = (v9177 * v9135)
  t182 = (v9184 ^ v9018)
  t183 = concat(0x0, ((v9210 == 1) ? 0x1 : 0x0))
  t184 = (v9218 ^ v9216)
  t185 = (v9220 * v9216)
  t186 = (v9231 >> 0x3c)
  t187 = (v9240 >> 0x20)
  t188 = (v9242 >> (zext<64>(extract<7:0>(v9233)) & 0x3f))
  t189 = zext<?>(v9256)
  t190 = (v9249 ^ v9227)
  t191 = (v9275 * v9216)
  t192 = (v9282 ^ v9018)
  t193 = (v9304 - v9115)
  t194 = (v9314 + v9306)
  t195 = (v9328 ^ v9324)
  t196 = (v9330 * v9324)
  t197 = (v9341 >> 0x3c)
  t198 = (v9350 >> 0x20)
  t199 = (v9352 >> (zext<64>(extract<7:0>(v9343)) & 0x3f))
  t200 = (v9316 * v9257)
  t201 = (v9366 + v9115)
  t202 = (v9359 ^ v9337)
  t203 = (v9378 * v9324)
  t204 = (v9391 ^ v9389)
  t205 = (v9393 * v9389)
  t206 = (v9404 >> 0x3c)
  t207 = (v9413 >> 0x20)
  t208 = (v9415 >> (zext<64>(extract<7:0>(v9406)) & 0x3f))
  t209 = (v9422 ^ v9400)
  t210 = (v9429 * v9389)
  t211 = (v9436 ^ v9385)
  t212 = (v9449 ^ v9447)
  t213 = (v9453 * v9447)
  t214 = (v9464 >> 0x3c)
  t215 = (v9473 >> 0x20)
  t216 = (v9475 >> (zext<64>(extract<7:0>(v9466)) & 0x3f))
  t217 = (v9489 ^ v9440)
  t218 = (v9482 ^ v9460)
  t219 = (v9511 * v9447)
  t220 = (v9518 ^ v9385)
  t221 = (v9529 ^ v9522)
  t222 = (v9558 - v9370)
  t223 = (v9587 | v9531)
  t224 = concat(extract<63:8>(v9498), ((v9594 == 1) ? 0x1 : 0x0))
  t225 = (v9600 ^ v9598)
  t226 = (v9604 * v9598)
  t227 = (v9615 >> 0x3c)
  t228 = (v9624 >> 0x20)
  t229 = (v9626 >> (zext<64>(extract<7:0>(v9617)) & 0x3f))
  t230 = (v9633 ^ v9611)
  t231 = (v9640 * v9598)
  t232 = concat(extract<63:8>(v9498), (((v9594 == 1) ? 0x1 : 0x0) & 0x1))
  t233 = (v9647 ^ v9385)
  t234 = (v9665 ^ v9658)
  t235 = concat(0x0, ((v9679 == 1) ? 0x1 : 0x0))
  t236 = (v9698 ^ v9696)
  t237 = (v9700 * v9696)
  t238 = (v9711 >> 0x3c)
  t239 = (v9720 >> 0x20)
  t240 = (v9722 >> (zext<64>(extract<7:0>(v9713)) & 0x3f))
  t241 = zext<?>(v9737)
  t242 = zext<?>(v9740)
  t243 = (v9729 ^ v9707)
  t244 = (v9759 * v9696)
  t245 = (v9766 ^ v9385)
  t246 = (v9788 - v9370)
  t247 = (v9801 - v9585)
  t248 = (v9828 + v9820)
  t249 = (v9830 * v9741)
  t250 = (v9585 + v9838)
  t251 = (v9864 + v9370)
  t252 = (v9885 - v9877)
  t253 = (v9907 - v9899)
  t254 = (v9921 ^ v9917)
  t255 = (v9923 * v9917)
  t256 = (v9934 >> 0x3c)
  t257 = (v9943 >> 0x20)
  t258 = (v9945 >> (zext<64>(extract<7:0>(v9936)) & 0x3f))
  t259 = (v9961 ^ v9959)
  t260 = (v9963 * v9959)
  t261 = (v9974 >> 0x3c)
  t262 = (v9983 >> 0x20)
  t263 = (v9985 >> (zext<64>(extract<7:0>(v9976)) & 0x3f))
  t264 = (v9952 ^ v9930)
  t265 = (v9999 * v9917)
  t266 = (v9992 ^ v9970)
  t267 = (v10010 * v9959)
  t268 = (v10006 ^ v10017)
  t269 = (v10028 ^ v10021)
  t270 = (v10039 ^ v10037)
  t271 = (v10041 * v10037)
  t272 = (v10052 >> 0x3c)
  t273 = (v10061 >> 0x20)
  t274 = (v10063 >> (zext<64>(extract<7:0>(v10054)) & 0x3f))
  t275 = (v10070 ^ v10048)
  t276 = (v10077 * v10037)
  t277 = (v10084 ^ v10017)
  t278 = (v10095 ^ v10088)
  t279 = (v10106 ^ v10104)
  t280 = (v10108 * v10104)
  t281 = (v10119 >> 0x3c)
  t282 = (v10128 >> 0x20)
  t283 = (v10130 >> (zext<64>(extract<7:0>(v10121)) & 0x3f))
  t284 = (v10097 | v10030)
  t285 = (v10137 ^ v10115)
  t286 = (v10151 * v10104)
  t287 = (v10158 ^ v10017)
  t288 = (v10169 ^ v10162)
  t289 = (v10171 | v10144)
  t290 = concat(0x0, ((v10229 == 1) ? 0x1 : 0x0))
  t291 = (v9919 ^ v10241)
  t292 = (v10243 * v10241)
  t293 = (v10254 >> 0x3c)
  t294 = (v10263 >> 0x20)
  t295 = (v10265 >> (zext<64>(extract<7:0>(v10256)) & 0x3f))
  t296 = (v10272 ^ v10250)
  t297 = (v10286 * v10241)
  t298 = (v10293 ^ v10017)
  t299 = (v10304 - v10306)
  t300 = (v10308 - v9585)
  t301 = (v10316 - v9838)
  t302 = (v10348 + v10340)
  t303 = (v10358 + v7271)
  t304 = (v10360 + v9864)
  t305 = (v10384 + v10409)
  t306 = (v10438 - v10440)
  t307 = (v10450 | v8604)
  t308 = (v10452 * v10442)
  t309 = -(v10440)
  t310 = (v10470 + v10440)
  t311 = (v10500 - v10470)
  t312 = (v10442 - v10470)
  t313 = (v10508 + v10526)
  t314 = (v10518 - v10526)
  t315 = (v10580 * v10573)
  t316 = (v10582 + v10530)
  t317 = (v10616 - v10618)
  t318 = (v10620 * v10655)
  t319 = (v10673 + v10618)
  t320 = zext<?>(v10700)
  t321 = zext<?>(v10708)
  t322 = zext<?>(v10721)
  t323 = zext<?>(v10726)
  t324 = zext<?>(v10734)
  t325 = (v10749 >> 0x16)
  t326 = zext<?>(v10758)
  t327 = zext<?>(v10761)
  t328 = zext<?>(v10780)
  t329 = zext<?>(v10783)
  t330 = concat(0x0, (((~(v10817) & ~(v10821)) == 1) ? 0x1 : 0x0))
  t331 = zext<?>(v10835)
  t332 = zext<?>(v10851)
  t333 = zext<?>(v10860)
  t334 = (v10852 << 0x16)
  t335 = (v10698 >> 0x2c)
  t336 = zext<?>(v10898)
  t337 = concat(0x0, (((~(v10970) & ~(v10974)) == 1) ? 0x1 : 0x0))
  t338 = zext<?>(v11001)
  t339 = zext<?>(v11010)
  t340 = concat(0x0, ((v11031 == 1) ? 0x1 : 0x0))
  t341 = zext<?>(v11035)
  t342 = zext<?>(v11043)
  t343 = zext<?>(v11051)
  t344 = zext<?>(v11060)
  t345 = zext<?>(v11077)
  t346 = (v11086 & v10875)
  t347 = (v11078 << 0x2c)
  t348 = (v11088 | v11095)
  t349 = (v11109 - v11102)
  t350 = (v11111 * v10655)
  t351 = (v11119 + v11102)
  t352 = (v11131 | v9491)
  t353 = (v11133 | v9531)
  t354 = concat(extract<63:8>(v11187), ((v11157 == 0) ? 0x1 : 0x0))
  t355 = concat(extract<63:8>(v11123), 0x0)
  t356 = concat(0x0, (0x1c & ((v11157 == 0) ? 0x1 : 0x0)))
  t357 = zext<?>(v11245)
  t358 = zext<?>(v11250)
  t359 = (v11260 * v11144)
  t360 = (v11290 - v11292)
  t361 = (v11302 * v11294)
  t362 = -(v11292)
  t363 = (v11292 + v11304)
  t364 = (v11308 - v11304)
  t365 = (v11294 - v11304)
  t366 = (v11316 + v11342)
  t367 = (v11332 - v11342)
  t368 = (v11354 * v10573)
  t369 = (v11362 + v11346)
  t370 = (v11387 - v11385)
  t371 = (v11397 + v11389)
  t372 = (v11399 * v11407)
  t373 = (v11409 + v11385)
  t374 = (v11421 - v11413)
  t375 = (v11431 + v11423)
  t376 = (v11433 * v11441)
  t377 = (v11443 + v11413)
  t378 = (v11455 - v11447)
  t379 = (v11471 - v11447)
  t380 = (v10297 - v11447)
  t381 = (v11517 + v11509)
  t382 = (v11447 + v7271)
  t383 = (v11555 + v11547)
  t384 = (v11584 * v11592)
  t385 = (v11598 * v11592)
  t386 = (v11600 + v11604)
  t387 = (v11606 * v11407)
  t388 = (v11600 - v11608)
  t389 = (v11620 + v11612)
  t390 = (v11612 - v11630)
  t391 = (v11604 + v11643)
  t392 = (v11636 * v11651)
  t393 = (v11643 - v11659)
  t394 = (v11671 + v11663)
  t395 = (v11594 + v8154)
  t396 = (v11685 + v11608)
  t397 = (v11693 + v11630)
  t398 = (v11701 + v11659)
  t399 = (v11725 + v11717)
  t400 = (v11727 + v11161)
  t401 = (v11911 * v11909)
  t402 = (v11917 >> 0x20)
  t403 = (v11926 >> 0x3c)
  t404 = (v11919 >> (zext<64>(extract<7:0>(v11928)) & 0x3f))
  t405 = (v11935 ^ v11913)
  t406 = (v11944 * v11909)
  t407 = (v11951 ^ v11905)
  t408 = (v11907 << 0x30)
  t409 = (v11962 | v11801)
  t410 = (v11976 * v11955)
  t411 = -(v11978)
  t412 = (v11994 * v11955)
  t413 = (v12000 ^ v11905)
  t414 = (v12002 ^ v11996)
  t415 = (v12016 * v11955)
  t416 = (v12022 - v12018)
  t417 = extract<63:56>(v2048)
  t418 = extract<55:48>(v2048)
  t419 = extract<47:40>(v2048)
  t420 = extract<39:32>(v2048)
  t421 = extract<31:24>(v2048)
  t422 = extract<23:16>(v2048)
  t423 = extract<15:8>(v2048)
  t424 = extract<63:56>(v2050)
  t425 = extract<55:48>(v2050)
  t426 = extract<47:40>(v2050)
  t427 = extract<39:32>(v2050)
  t428 = extract<31:24>(v2050)
  t429 = extract<23:16>(v2050)
  t430 = extract<15:8>(v2050)
  t431 = extract<63:56>(v2054)
  t432 = extract<55:48>(v2054)
  t433 = extract<47:40>(v2054)
  t434 = extract<39:32>(v2054)
  t435 = extract<31:24>(v2054)
  t436 = extract<23:16>(v2054)
  t437 = extract<15:8>(v2054)
  t438 = extract<63:56>(v2058)
  t439 = extract<55:48>(v2058)
  t440 = extract<47:40>(v2058)
  t441 = extract<39:32>(v2058)
  t442 = extract<31:24>(v2058)
  t443 = extract<23:16>(v2058)
  t444 = extract<15:8>(v2058)
  t445 = extract<63:56>(v2056)
  t446 = extract<55:48>(v2056)
  t447 = extract<47:40>(v2056)
  t448 = extract<39:32>(v2056)
  t449 = extract<31:24>(v2056)
  t450 = extract<23:16>(v2056)
  t451 = extract<15:8>(v2056)
  t452 = extract<63:56>(v2051)
  t453 = extract<55:48>(v2051)
  t454 = extract<47:40>(v2051)
  t455 = extract<39:32>(v2051)
  t456 = extract<31:24>(v2051)
  t457 = extract<23:16>(v2051)
  t458 = extract<15:8>(v2051)
  t459 = extract<63:56>(v2053)
  t460 = extract<55:48>(v2053)
  t461 = extract<47:40>(v2053)
  t462 = extract<39:32>(v2053)
  t463 = extract<31:24>(v2053)
  t464 = extract<23:16>(v2053)
  t465 = extract<15:8>(v2053)
  t466 = extract<63:56>(v2055)
  t467 = extract<55:48>(v2055)
  t468 = extract<47:40>(v2055)
  t469 = extract<39:32>(v2055)
  t470 = extract<31:24>(v2055)
  t471 = extract<23:16>(v2055)
  t472 = extract<15:8>(v2055)
  t473 = extract<63:56>(v2057)
  t474 = extract<55:48>(v2057)
  t475 = extract<47:40>(v2057)
  t476 = extract<39:32>(v2057)
  t477 = extract<31:24>(v2057)
  t478 = extract<23:16>(v2057)
  t479 = extract<15:8>(v2057)
  t480 = extract<63:56>(v2403)
  t481 = extract<55:48>(v2403)
  t482 = extract<47:40>(v2403)
  t483 = extract<39:32>(v2403)
  t484 = extract<31:24>(v2403)
  t485 = extract<23:16>(v2403)
  t486 = extract<15:8>(v2403)
  t487 = extract<63:56>(v2059)
  t488 = extract<55:48>(v2059)
  t489 = extract<47:40>(v2059)
  t490 = extract<39:32>(v2059)
  t491 = extract<31:24>(v2059)
  t492 = extract<23:16>(v2059)
  t493 = extract<15:8>(v2059)
  t494 = extract<63:56>(v2049)
  t495 = extract<55:48>(v2049)
  t496 = extract<47:40>(v2049)
  t497 = extract<39:32>(v2049)
  t498 = extract<31:24>(v2049)
  t499 = extract<23:16>(v2049)
  t500 = extract<15:8>(v2049)
  t501 = extract<63:56>(v2792)
  t502 = extract<55:48>(v2792)
  t503 = extract<47:40>(v2792)
  t504 = extract<39:32>(v2792)
  t505 = extract<31:24>(v2792)
  t506 = extract<23:16>(v2792)
  t507 = extract<15:8>(v2792)
  t508 = extract<63:56>(v2938)
  t509 = extract<55:48>(v2938)
  t510 = extract<47:40>(v2938)
  t511 = extract<39:32>(v2938)
  t512 = extract<31:24>(v2938)
  t513 = extract<23:16>(v2938)
  t514 = extract<15:8>(v2938)
  t515 = extract<63:56>(v3886)
  t516 = extract<55:48>(v3886)
  t517 = extract<47:40>(v3886)
  t518 = extract<39:32>(v3886)
  t519 = extract<31:24>(v3886)
  t520 = extract<23:16>(v3886)
  t521 = extract<15:8>(v3886)
  t522 = extract<63:56>(v3912)
  t523 = extract<55:48>(v3912)
  t524 = extract<47:40>(v3912)
  t525 = extract<39:32>(v3912)
  t526 = extract<31:24>(v3912)
  t527 = extract<23:16>(v3912)
  t528 = extract<15:8>(v3912)
  t529 = extract<63:56>(v3938)
  t530 = extract<55:48>(v3938)
  t531 = extract<47:40>(v3938)
  t532 = extract<39:32>(v3938)
  t533 = extract<31:24>(v3938)
  t534 = extract<23:16>(v3938)
  t535 = extract<15:8>(v3938)
  t536 = extract<63:56>(v3951)
  t537 = extract<55:48>(v3951)
  t538 = extract<47:40>(v3951)
  t539 = extract<39:32>(v3951)
  t540 = extract<31:24>(v3951)
  t541 = extract<23:16>(v3951)
  t542 = extract<15:8>(v3951)
  t543 = extract<63:56>(v3964)
  t544 = extract<55:48>(v3964)
  t545 = extract<47:40>(v3964)
  t546 = extract<39:32>(v3964)
  t547 = extract<31:24>(v3964)
  t548 = extract<23:16>(v3964)
  t549 = extract<15:8>(v3964)
  t550 = extract<63:56>(v3977)
  t551 = extract<55:48>(v3977)
  t552 = extract<47:40>(v3977)
  t553 = extract<39:32>(v3977)
  t554 = extract<31:24>(v3977)
  t555 = extract<23:16>(v3977)
  t556 = extract<15:8>(v3977)
  t557 = extract<63:56>(v3990)
  t558 = extract<55:48>(v3990)
  t559 = extract<47:40>(v3990)
  t560 = extract<39:32>(v3990)
  t561 = extract<31:24>(v3990)
  t562 = extract<23:16>(v3990)
  t563 = extract<15:8>(v3990)
  t564 = (v4848 - v4855)
  t565 = (extract<31:0>(v4867) & extract<31:0>(v4786))
  t566 = extract<63:56>(v4881)
  t567 = extract<55:48>(v4881)
  t568 = extract<47:40>(v4881)
  t569 = extract<39:32>(v4881)
  t570 = extract<31:24>(v4881)
  t571 = extract<23:16>(v4881)
  t572 = extract<15:8>(v4881)
  t573 = extract<63:56>(v6036)
  t574 = extract<55:48>(v6036)
  t575 = extract<47:40>(v6036)
  t576 = extract<39:32>(v6036)
  t577 = extract<31:24>(v6036)
  t578 = extract<23:16>(v6036)
  t579 = extract<15:8>(v6036)
  t580 = extract<63:56>(v6160)
  t581 = extract<55:48>(v6160)
  t582 = extract<47:40>(v6160)
  t583 = extract<39:32>(v6160)
  t584 = extract<31:24>(v6160)
  t585 = extract<23:16>(v6160)
  t586 = extract<15:8>(v6160)
  t587 = extract<63:56>(v6719)
  t588 = extract<55:48>(v6719)
  t589 = extract<47:40>(v6719)
  t590 = extract<39:32>(v6719)
  t591 = extract<31:24>(v6719)
  t592 = extract<23:16>(v6719)
  t593 = extract<15:8>(v6719)
  t594 = extract<63:56>(v6754)
  t595 = extract<55:48>(v6754)
  t596 = extract<47:40>(v6754)
  t597 = extract<39:32>(v6754)
  t598 = extract<31:24>(v6754)
  t599 = extract<23:16>(v6754)
  t600 = extract<15:8>(v6754)
  t601 = extract<63:56>(v6789)
  t602 = extract<55:48>(v6789)
  t603 = extract<47:40>(v6789)
  t604 = extract<39:32>(v6789)
  t605 = extract<31:24>(v6789)
  t606 = extract<23:16>(v6789)
  t607 = extract<15:8>(v6789)
  t608 = extract<63:56>(v6829)
  t609 = extract<55:48>(v6829)
  t610 = extract<47:40>(v6829)
  t611 = extract<39:32>(v6829)
  t612 = extract<31:24>(v6829)
  t613 = extract<23:16>(v6829)
  t614 = extract<15:8>(v6829)
  t615 = extract<63:56>(v6864)
  t616 = extract<55:48>(v6864)
  t617 = extract<47:40>(v6864)
  t618 = extract<39:32>(v6864)
  t619 = extract<31:24>(v6864)
  t620 = extract<23:16>(v6864)
  t621 = extract<15:8>(v6864)
  t622 = extract<63:56>(v6883)
  t623 = extract<55:48>(v6883)
  t624 = extract<47:40>(v6883)
  t625 = extract<39:32>(v6883)
  t626 = extract<31:24>(v6883)
  t627 = extract<23:16>(v6883)
  t628 = extract<15:8>(v6883)
  t629 = extract<63:56>(v6918)
  t630 = extract<55:48>(v6918)
  t631 = extract<47:40>(v6918)
  t632 = extract<39:32>(v6918)
  t633 = extract<31:24>(v6918)
  t634 = extract<23:16>(v6918)
  t635 = extract<15:8>(v6918)
  t636 = extract<63:56>(v7118)
  t637 = extract<55:48>(v7118)
  t638 = extract<47:40>(v7118)
  t639 = extract<39:32>(v7118)
  t640 = extract<31:24>(v7118)
  t641 = extract<23:16>(v7118)
  t642 = extract<15:8>(v7118)
  t643 = extract<63:56>(v7244)
  t644 = extract<55:48>(v7244)
  t645 = extract<47:40>(v7244)
  t646 = extract<39:32>(v7244)
  t647 = extract<31:24>(v7244)
  t648 = extract<23:16>(v7244)
  t649 = extract<15:8>(v7244)
  t650 = extract<63:56>(v7271)
  t651 = extract<55:48>(v7271)
  t652 = extract<47:40>(v7271)
  t653 = extract<39:32>(v7271)
  t654 = extract<31:24>(v7271)
  t655 = extract<23:16>(v7271)
  t656 = extract<15:8>(v7271)
  t657 = extract<63:56>(v7477)
  t658 = extract<55:48>(v7477)
  t659 = extract<47:40>(v7477)
  t660 = extract<39:32>(v7477)
  t661 = extract<31:24>(v7477)
  t662 = extract<23:16>(v7477)
  t663 = extract<15:8>(v7477)
  t664 = extract<63:56>(v7495)
  t665 = extract<55:48>(v7495)
  t666 = extract<47:40>(v7495)
  t667 = extract<39:32>(v7495)
  t668 = extract<31:24>(v7495)
  t669 = extract<23:16>(v7495)
  t670 = extract<15:8>(v7495)
  t671 = extract<63:56>(v7508)
  t672 = extract<55:48>(v7508)
  t673 = extract<47:40>(v7508)
  t674 = extract<39:32>(v7508)
  t675 = extract<31:24>(v7508)
  t676 = extract<23:16>(v7508)
  t677 = extract<15:8>(v7508)
  t678 = extract<63:56>(v7521)
  t679 = extract<55:48>(v7521)
  t680 = extract<47:40>(v7521)
  t681 = extract<39:32>(v7521)
  t682 = extract<31:24>(v7521)
  t683 = extract<23:16>(v7521)
  t684 = extract<15:8>(v7521)
  t685 = extract<63:56>(v7534)
  t686 = extract<55:48>(v7534)
  t687 = extract<47:40>(v7534)
  t688 = extract<39:32>(v7534)
  t689 = extract<31:24>(v7534)
  t690 = extract<23:16>(v7534)
  t691 = extract<15:8>(v7534)
  t692 = extract<63:56>(v7549)
  t693 = extract<55:48>(v7549)
  t694 = extract<47:40>(v7549)
  t695 = extract<39:32>(v7549)
  t696 = extract<31:24>(v7549)
  t697 = extract<23:16>(v7549)
  t698 = extract<15:8>(v7549)
  t699 = extract<63:56>(v7562)
  t700 = extract<55:48>(v7562)
  t701 = extract<47:40>(v7562)
  t702 = extract<39:32>(v7562)
  t703 = extract<31:24>(v7562)
  t704 = extract<23:16>(v7562)
  t705 = extract<15:8>(v7562)
  t706 = extract<63:56>(v7575)
  t707 = extract<55:48>(v7575)
  t708 = extract<47:40>(v7575)
  t709 = extract<39:32>(v7575)
  t710 = extract<31:24>(v7575)
  t711 = extract<23:16>(v7575)
  t712 = extract<15:8>(v7575)
  t713 = extract<63:56>(v7588)
  t714 = extract<55:48>(v7588)
  t715 = extract<47:40>(v7588)
  t716 = extract<39:32>(v7588)
  t717 = extract<31:24>(v7588)
  t718 = extract<23:16>(v7588)
  t719 = extract<15:8>(v7588)
  t720 = extract<63:56>(v7601)
  t721 = extract<55:48>(v7601)
  t722 = extract<47:40>(v7601)
  t723 = extract<39:32>(v7601)
  t724 = extract<31:24>(v7601)
  t725 = extract<23:16>(v7601)
  t726 = extract<15:8>(v7601)
  t727 = (v8575 - v8582)
  t728 = (extract<31:0>(v8594) & extract<31:0>(v8520))
  t729 = extract<63:56>(v8604)
  t730 = extract<55:48>(v8604)
  t731 = extract<47:40>(v8604)
  t732 = extract<39:32>(v8604)
  t733 = extract<31:24>(v8596)
  t734 = extract<23:16>(v8596)
  t735 = extract<15:8>(v8596)
  t736 = extract<63:56>(v8751)
  t737 = extract<55:48>(v8751)
  t738 = extract<47:40>(v8751)
  t739 = extract<39:32>(v8751)
  t740 = extract<31:24>(v8751)
  t741 = extract<23:16>(v8751)
  t742 = extract<15:8>(v8751)
  t743 = extract<63:56>(v8942)
  t744 = extract<55:48>(v8942)
  t745 = extract<47:40>(v8942)
  t746 = extract<39:32>(v8942)
  t747 = extract<31:24>(v8942)
  t748 = extract<23:16>(v8942)
  t749 = extract<15:8>(v8942)
  t750 = (v9188 - v9195)
  t751 = (extract<31:0>(v9214) & extract<31:0>(v9133))
  t752 = extract<63:56>(v9257)
  t753 = extract<55:48>(v9257)
  t754 = extract<47:40>(v9257)
  t755 = extract<39:32>(v9257)
  t756 = extract<31:24>(v9256)
  t757 = extract<23:16>(v9256)
  t758 = extract<15:8>(v9256)
  t759 = extract<63:56>(v9286)
  t760 = extract<55:48>(v9286)
  t761 = extract<47:40>(v9286)
  t762 = extract<39:32>(v9286)
  t763 = extract<31:24>(v9286)
  t764 = extract<23:16>(v9286)
  t765 = extract<15:8>(v9286)
  t766 = extract<63:56>(v9491)
  t767 = extract<55:48>(v9491)
  t768 = extract<47:40>(v9491)
  t769 = extract<39:32>(v9491)
  t770 = extract<31:24>(v9491)
  t771 = extract<23:16>(v9491)
  t772 = extract<15:8>(v9491)
  t773 = extract<63:56>(v9531)
  t774 = extract<55:48>(v9531)
  t775 = extract<47:40>(v9531)
  t776 = extract<39:32>(v9531)
  t777 = extract<31:24>(v9531)
  t778 = extract<23:16>(v9531)
  t779 = extract<15:8>(v9531)
  t780 = extract<63:56>(v9674)
  t781 = extract<55:48>(v9674)
  t782 = extract<47:40>(v9674)
  t783 = extract<39:32>(v9674)
  t784 = extract<31:24>(v9674)
  t785 = extract<23:16>(v9674)
  t786 = extract<15:8>(v9674)
  t787 = (((v9594 == 1) ? 0x1 : 0x0) & 0x1)
  t788 = zext<?>(v9736)
  t789 = (extract<31:0>(v9694) & v9737)
  t790 = extract<63:56>(v9741)
  t791 = extract<55:48>(v9741)
  t792 = extract<47:40>(v9741)
  t793 = extract<39:32>(v9741)
  t794 = extract<31:24>(v9740)
  t795 = extract<23:16>(v9740)
  t796 = extract<15:8>(v9740)
  t797 = extract<63:56>(v9770)
  t798 = extract<55:48>(v9770)
  t799 = extract<47:40>(v9770)
  t800 = extract<39:32>(v9770)
  t801 = extract<31:24>(v9770)
  t802 = extract<23:16>(v9770)
  t803 = extract<15:8>(v9770)
  t804 = extract<63:56>(v9370)
  t805 = extract<55:48>(v9370)
  t806 = extract<47:40>(v9370)
  t807 = extract<39:32>(v9370)
  t808 = extract<31:24>(v9370)
  t809 = extract<23:16>(v9370)
  t810 = extract<15:8>(v9370)
  t811 = extract<63:56>(v9585)
  t812 = extract<55:48>(v9585)
  t813 = extract<47:40>(v9585)
  t814 = extract<39:32>(v9585)
  t815 = extract<31:24>(v9585)
  t816 = extract<23:16>(v9585)
  t817 = extract<15:8>(v9585)
  t818 = extract<63:56>(v9864)
  t819 = extract<55:48>(v9864)
  t820 = extract<47:40>(v9864)
  t821 = extract<39:32>(v9864)
  t822 = extract<31:24>(v9864)
  t823 = extract<23:16>(v9864)
  t824 = extract<15:8>(v9864)
  t825 = extract<63:56>(v10419)
  t826 = extract<55:48>(v10419)
  t827 = extract<47:40>(v10419)
  t828 = extract<39:32>(v10419)
  t829 = extract<31:24>(v10419)
  t830 = extract<23:16>(v10419)
  t831 = extract<15:8>(v10419)
  t832 = extract<63:56>(v10452)
  t833 = extract<55:48>(v10452)
  t834 = extract<47:40>(v10452)
  t835 = extract<39:32>(v10452)
  t836 = extract<31:24>(v10452)
  t837 = extract<23:16>(v10452)
  t838 = extract<15:8>(v10452)
  t839 = extract<63:56>(v10573)
  t840 = extract<55:48>(v10573)
  t841 = extract<47:40>(v10573)
  t842 = extract<39:32>(v10573)
  t843 = extract<63:56>(v10597)
  t844 = extract<55:48>(v10597)
  t845 = extract<47:40>(v10597)
  t846 = extract<39:32>(v10597)
  t847 = extract<31:24>(v10597)
  t848 = extract<23:16>(v10597)
  t849 = extract<15:8>(v10597)
  t850 = extract<63:56>(v10655)
  t851 = extract<55:48>(v10655)
  t852 = extract<47:40>(v10655)
  t853 = extract<39:32>(v10655)
  t854 = extract<63:56>(v10677)
  t855 = extract<55:48>(v10677)
  t856 = extract<47:40>(v10677)
  t857 = extract<39:32>(v10677)
  t858 = extract<31:24>(v10677)
  t859 = extract<23:16>(v10677)
  t860 = extract<15:8>(v10677)
  t861 = extract<31:0>(v10698)
  t862 = (v10721 & 0x3fffff)
  t863 = (v10708 & 0x3fffff)
  t864 = extract<31:0>(v10751)
  t865 = (v10758 & 0x3fffff)
  t866 = -(v10734)
  t867 = (v10780 & 0x3fffff)
  t868 = -(extract<31:0>(v10823))
  t869 = (0x3fffff & v10851)
  t870 = extract<31:0>(v10882)
  t871 = (v10860 - v10835)
  t872 = (v10783 + extract<31:0>(v10823))
  t873 = -(v11001)
  t874 = (v11010 & 0x3fffff)
  t875 = (extract<31:0>(v11033) & extract<31:0>(v10823))
  t876 = (v11035 | extract<31:0>(v10982))
  t877 = (v11043 + v10898)
  t878 = (v11060 - v11051)
  t879 = extract<63:56>(v11161)
  t880 = extract<55:48>(v11161)
  t881 = extract<47:40>(v11161)
  t882 = extract<39:32>(v11161)
  t883 = extract<31:24>(v11161)
  t884 = extract<23:16>(v11161)
  t885 = extract<15:8>(v11161)
  t886 = extract<63:56>(v11174)
  t887 = extract<55:48>(v11174)
  t888 = extract<47:40>(v11174)
  t889 = extract<39:32>(v11174)
  t890 = extract<31:24>(v11174)
  t891 = extract<23:16>(v11174)
  t892 = extract<15:8>(v11174)
  t893 = extract<63:56>(v11187)
  t894 = extract<55:48>(v11187)
  t895 = extract<47:40>(v11187)
  t896 = extract<39:32>(v11187)
  t897 = extract<31:24>(v11187)
  t898 = extract<23:16>(v11187)
  t899 = extract<15:8>(v11187)
  t900 = extract<63:56>(v11123)
  t901 = extract<55:48>(v11123)
  t902 = extract<47:40>(v11123)
  t903 = extract<39:32>(v11123)
  t904 = extract<31:24>(v11123)
  t905 = extract<23:16>(v11123)
  t906 = extract<15:8>(v11123)
  t907 = (0x1c & ((v11157 == 0) ? 0x1 : 0x0))
  t908 = zext<?>(v11244)
  t909 = (0xff & v11245)
  t910 = extract<63:56>(v11271)
  t911 = extract<55:48>(v11271)
  t912 = extract<47:40>(v11271)
  t913 = extract<39:32>(v11271)
  t914 = extract<31:24>(v11271)
  t915 = extract<23:16>(v11271)
  t916 = extract<15:8>(v11271)
  t917 = extract<63:56>(v11366)
  t918 = extract<55:48>(v11366)
  t919 = extract<47:40>(v11366)
  t920 = extract<39:32>(v11366)
  t921 = extract<31:24>(v11366)
  t922 = extract<23:16>(v11366)
  t923 = extract<15:8>(v11366)
  t924 = extract<63:56>(v11565)
  t925 = extract<55:48>(v11565)
  t926 = extract<47:40>(v11565)
  t927 = extract<39:32>(v11565)
  t928 = extract<31:24>(v11565)
  t929 = extract<23:16>(v11565)
  t930 = extract<15:8>(v11565)
  t931 = extract<63:56>(v11783)
  t932 = extract<55:48>(v11783)
  t933 = extract<47:40>(v11783)
  t934 = extract<39:32>(v11783)
  t935 = extract<31:24>(v11783)
  t936 = extract<23:16>(v11783)
  t937 = extract<15:8>(v11783)
  t938 = extract<63:56>(v11791)
  t939 = extract<55:48>(v11791)
  t940 = extract<47:40>(v11791)
  t941 = extract<39:32>(v11791)
  t942 = extract<31:24>(v11791)
  t943 = extract<23:16>(v11791)
  t944 = extract<15:8>(v11791)
  t945 = extract<63:56>(v11823)
  t946 = extract<55:48>(v11823)
  t947 = extract<47:40>(v11823)
  t948 = extract<39:32>(v11823)
  t949 = extract<31:24>(v11823)
  t950 = extract<23:16>(v11823)
  t951 = extract<15:8>(v11823)
  t952 = extract<63:56>(v11821)
  t953 = extract<55:48>(v11821)
  t954 = extract<47:40>(v11821)
  t955 = extract<39:32>(v11821)
  t956 = extract<31:24>(v11821)
  t957 = extract<23:16>(v11821)
  t958 = extract<15:8>(v11821)
  t959 = extract<7:0>(v11969)
  t960 = (0x2 * extract<7:0>(v11969))
  t961 = (0x3 * extract<7:0>(v11969))
  t962 = (0x4 * extract<7:0>(v11969))
  t963 = (0x5 * extract<7:0>(v11969))
  t964 = (0x6 * extract<7:0>(v11969))
  t965 = (0x7 * extract<7:0>(v11969))
  t966 = (0x8 * extract<7:0>(v11969))
  t967 = (0x9 * extract<7:0>(v11969))
  t968 = (0xa * extract<7:0>(v11969))
  t969 = (0xb * extract<7:0>(v11969))
  t970 = (0xc * extract<7:0>(v11969))
  t971 = (0xd * extract<7:0>(v11969))
  t972 = (0xe * extract<7:0>(v11969))
  t973 = (0xf * extract<7:0>(v11969))
  t974 = (0x10 * extract<7:0>(v11969))
  t975 = (0x11 * extract<7:0>(v11969))
  t976 = (0x12 * extract<7:0>(v11969))
  t977 = (0x13 * extract<7:0>(v11969))
  t978 = (0x14 * extract<7:0>(v11969))
  t979 = (0x15 * extract<7:0>(v11969))
  t980 = (0x16 * extract<7:0>(v11969))
  t981 = (0x17 * extract<7:0>(v11969))
  t982 = (0x18 * extract<7:0>(v11969))
  t983 = (0x19 * extract<7:0>(v11969))
  t984 = (0x1a * extract<7:0>(v11969))
  t985 = (0x1b * extract<7:0>(v11969))
  t986 = (0x1c * extract<7:0>(v11969))
  t987 = (0x1d * extract<7:0>(v11969))
  t988 = (0x1e * extract<7:0>(v11969))
  t989 = (0x1f * extract<7:0>(v11969))
  t990 = (0x20 * extract<7:0>(v11969))
  t991 = (0x21 * extract<7:0>(v11969))
  t992 = (0x22 * extract<7:0>(v11969))
  t993 = (0x23 * extract<7:0>(v11969))
  t994 = (0x24 * extract<7:0>(v11969))
  t995 = (0x25 * extract<7:0>(v11969))
  t996 = (0x26 * extract<7:0>(v11969))
  t997 = (0x27 * extract<7:0>(v11969))
  t998 = (0x28 * extract<7:0>(v11969))
  t999 = (0x29 * extract<7:0>(v11969))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14159054c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425df74f: mov rbp, rsp
    rbp = v2770;

    // 0x1425df759: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1425df76e: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1425df77d: mov rax, rsi
    rax = v2809;

    // 0x1425df780: mov r11, rsi
    r11 = v2809;

    // 0x1425df783: sub rax, rcx
    rax = t1;

    // 0x1425df7aa: mov rdi, rsi
    rdi = v2854;

    // 0x1425df7c4: mov r15, rsi
    r15 = v2886;

    // 0x1425df7e8: or rsi, rdi
    rsi = v2856;

    // 0x1425df7eb: imul rsi, rax
    rsi = v2815;

    // 0x1425df808: mov r13, rcx
    r13 = v2970;

    // 0x1425df821: mov rdx, rcx
    rdx = v3002;

    // 0x1425df835: mov rsi, rbx
    rsi = v2805;

    // 0x1425df838: xor rsi, rax
    rsi = v3017;

    // 0x1425df83f: mov rcx, rsi
    rcx = v3028;

    // 0x1425df846: mov r14, rsi
    r14 = v3028;

    // 0x1425df85a: mov r8, rbx
    r8 = v2805;

    // 0x1425df85d: xor r8, rdi
    r8 = v3057;

    // 0x1425df864: mov rcx, r8
    rcx = v3068;

    // 0x1425df86b: mov r9, r8
    r9 = v3068;

    // 0x1425df8af: mov rsi, rbx
    rsi = v2805;

    // 0x1425df8b2: xor rsi, rax
    rsi = v3142;

    // 0x1425df8b9: mov rcx, rsi
    rcx = v3164;

    // 0x1425df8c0: mov rdi, rsi
    rdi = v3164;

    // 0x1425df8fd: mov rsi, rbx
    rsi = v2805;

    // 0x1425df900: xor rsi, rax
    rsi = v3250;

    // 0x1425df907: mov rcx, rsi
    rcx = v3261;

    // 0x1425df90e: mov rdi, rsi
    rdi = v3261;

    // 0x1425df957: or rcx, rax
    rcx = v3383;

    // 0x1425df964: imul rax, rcx
    rax = v3397;

    // 0x1425df972: imul rsi, rcx
    rsi = v3403;

    // 0x1425df9ab: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1425df9b3: mov rsi, r11
    rsi = v2813;

    // 0x1425df9bd: mov rdx, r12
    rdx = v2673;

    // 0x1425df9c0: mov r12, r11
    r12 = v3475;

    // 0x1425df9da: mov rdi, r11
    rdi = v3475;

    // 0x1425df9f8: mov rdi, r11
    rdi = v3475;

    // 0x1425dfa16: mov rdi, r11
    rdi = v3475;

    // 0x1425dfa34: mov r14, r11
    r14 = v3475;

    // 0x1425dfa4e: mov r9, r11
    r9 = v3475;

    // 0x1425dfa98: imul rsi, r15
    rsi = v3799;

    // 0x1425dfabc: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2854;

    // 0x1425dfac0: imul rdi, rbx
    rdi = v3838;

    // 0x1425dfac7: mov rax, rdx
    rax = v3483;

    // 0x1425dfad1: mov rdx, qword ptr [rdx]
    rdx = v2710;

    // 0x1425dfadb: mov rdx, qword ptr [rax + 8]
    rdx = v2048;

    // 0x1425dfaf1: mov rdx, qword ptr [rax + 0x88]
    rdx = v2058;

    // 0x1425dfaff: mov rdx, qword ptr [rax + 0xc0]
    rdx = v2390;

    // 0x1425dfb0d: mov rdx, qword ptr [rax + 0xf8]
    rdx = v2053;

    // 0x1425dfb1b: mov rdx, qword ptr [rax + 0x100]
    rdx = v2055;

    // 0x1425dfb29: mov rdx, qword ptr [rax + 0x120]
    rdx = v2057;

    // 0x1425dfb37: mov rdx, qword ptr [rax + 0x150]
    rdx = v2403;

    // 0x1425dfb42: mov rdx, qword ptr [rax + 0x158]
    rdx = v2059;

    // 0x1425dfb5e: mov rdx, qword ptr [rax + 0x170]
    rdx = v2049;

    // 0x1425dfb73: mov rax, qword ptr [rbp - 0xf0]
    rax = v2792;

    // 0x1425dfb7a: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2938;

    // 0x1425dfb92: sub rax, r15
    rax = v4039;

    // 0x1425dfbbb: imul rax, r12
    rax = v4066;

    // 0x1425dfbd1: imul rax, r12
    rax = v4108;

    // 0x1425dfbe7: imul rax, r12
    rax = v4139;

    // 0x1425dfbfd: imul rax, r12
    rax = v4170;

    // 0x1425dfc12: imul rax, r12
    rax = v4201;

    // 0x1425dfc27: imul rax, r12
    rax = v4232;

    // 0x1425dfc3c: imul rax, r12
    rax = v4263;

    // 0x1425dfc97: mov r11, qword ptr [rbp - 0x30]
    r11 = v3325;

    // 0x1425dfca5: mov r12, rbx
    r12 = v3846;

    // 0x1425dfca8: imul r9, rbx
    r9 = v4324;

    // 0x1425dfcca: mov rax, rdx
    rax = v4016;

    // 0x1425dfccd: xor rax, rbx
    rax = t2;

    // 0x1425dfcd0: imul rax, rbx
    rax = t3;

    // 0x1425dfcd4: mov rcx, rax
    rcx = v4450;

    // 0x1425dfcd7: shr rcx, 0x3c
    rcx = t4;

    // 0x1425dfcdb: mov r10, rax
    r10 = v4450;

    // 0x1425dfcde: shr r10, 0x20
    r10 = t5;

    // 0x1425dfce2: shr r10, cl
    r10 = t6;

    // 0x1425dfce5: imul r8, r11
    r8 = v4351;

    // 0x1425dfcec: xor r10, rax
    r10 = t7;

    // 0x1425dfcf9: mov r9, rdx
    r9 = v4016;

    // 0x1425dfcfc: xor r9, rax
    r9 = t8;

    // 0x1425dfcff: imul r9, rax
    r9 = t9;

    // 0x1425dfd03: mov rcx, r9
    rcx = v4509;

    // 0x1425dfd06: shr rcx, 0x3c
    rcx = t10;

    // 0x1425dfd0a: mov r8, r9
    r8 = v4509;

    // 0x1425dfd0d: shr r8, 0x20
    r8 = t11;

    // 0x1425dfd11: shr r8, cl
    r8 = t12;

    // 0x1425dfd14: xor r8, r9
    r8 = t13;

    // 0x1425dfd17: imul r8, rax
    r8 = t14;

    // 0x1425dfd1b: imul r10, rbx
    r10 = t15;

    // 0x1425dfd1f: xor r10, r8
    r10 = t16;

    // 0x1425dfd2c: mov rbx, rdx
    rbx = v4016;

    // 0x1425dfd2f: xor rbx, rax
    rbx = t17;

    // 0x1425dfd32: imul rbx, rax
    rbx = t18;

    // 0x1425dfd36: mov rcx, rbx
    rcx = v4571;

    // 0x1425dfd39: shr rcx, 0x3c
    rcx = t19;

    // 0x1425dfd3d: mov r11, rbx
    r11 = v4571;

    // 0x1425dfd40: shr r11, 0x20
    r11 = t20;

    // 0x1425dfd44: shr r11, cl
    r11 = t21;

    // 0x1425dfd51: add r9, r10
    r9 = t22;

    // 0x1425dfd54: xor r11, rbx
    r11 = t23;

    // 0x1425dfd57: imul r11, rax
    r11 = t24;

    // 0x1425dfd5b: xor r11, r8
    r11 = t25;

    // 0x1425dfd68: mov r10, rdx
    r10 = v4016;

    // 0x1425dfd6b: xor r10, rax
    r10 = t26;

    // 0x1425dfd6e: imul r10, rax
    r10 = t27;

    // 0x1425dfd72: mov rcx, r10
    rcx = v4639;

    // 0x1425dfd75: shr rcx, 0x3c
    rcx = t28;

    // 0x1425dfd79: mov rbx, r10
    rbx = v4639;

    // 0x1425dfd7c: shr rbx, 0x20
    rbx = t29;

    // 0x1425dfd80: shr rbx, cl
    rbx = t30;

    // 0x1425dfd8d: xor rcx, r11
    rcx = t31;

    // 0x1425dfd90: xor rbx, r10
    rbx = t32;

    // 0x1425dfd93: imul rbx, rax
    rbx = t33;

    // 0x1425dfd97: xor rbx, r8
    rbx = t34;

    // 0x1425dfda4: xor rax, rbx
    rax = t35;

    // 0x1425dfda7: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4018;

    // 0x1425dfdcb: mov r11, qword ptr [rbp - 0x28]
    r11 = v2970;

    // 0x1425dfdcf: imul rdi, r11
    rdi = v4731;

    // 0x1425dfdd3: imul rsi, r12
    rsi = v4056;

    // 0x1425dfdd7: add rsi, r15
    rsi = v4745;

    // 0x1425dfdda: imul r13, r11
    r13 = v4483;

    // 0x1425dfde4: or rax, rcx
    rax = t36;

    // 0x1425dfde7: sete bl
    rbx = t37;

    // 0x1425dfdf4: xor rdx, rax
    rdx = t38;

    // 0x1425dfdf7: imul rdx, rax
    rdx = t39;

    // 0x1425dfdfb: mov rcx, rdx
    rcx = v4797;

    // 0x1425dfdfe: shr rcx, 0x3c
    rcx = t40;

    // 0x1425dfe02: mov r11, rdx
    r11 = v4797;

    // 0x1425dfe05: shr r11, 0x20
    r11 = t41;

    // 0x1425dfe09: shr r11, cl
    r11 = t42;

    // 0x1425dfe10: xor r11, rdx
    r11 = t43;

    // 0x1425dfe13: imul r11, rax
    r11 = t44;

    // 0x1425dfe17: xor r11, r8
    r11 = t45;

    // 0x1425dfe2c: sete al
    rax = t46;

    // 0x1425dfe2f: and eax, ebx
    rax = t47;

    // 0x1425dfe31: imul rax, r9
    rax = t48;

    // 0x1425dfe35: mov r9, rax
    r9 = v4877;

    // 0x1425dfe42: mov rsi, r15
    rsi = v4035;

    // 0x1425dfe45: xor rsi, rdx
    rsi = v4883;

    // 0x1425dfe4c: mov rcx, rsi
    rcx = v4894;

    // 0x1425dfe53: mov rax, rsi
    rax = v4894;

    // 0x1425dfe6a: mov r8, r15
    r8 = v4035;

    // 0x1425dfe6d: xor r8, rsi
    r8 = v4930;

    // 0x1425dfe74: mov rcx, r8
    rcx = v4941;

    // 0x1425dfe7b: mov rdi, r8
    rdi = v4941;

    // 0x1425dfe9d: mov rsi, r15
    rsi = v4035;

    // 0x1425dfea0: xor rsi, rdx
    rsi = v4992;

    // 0x1425dfea7: mov rcx, rsi
    rcx = v5003;

    // 0x1425dfeae: mov r8, rsi
    r8 = v5003;

    // 0x1425dfedc: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2807;

    // 0x1425dfee6: mov r10, qword ptr [rbp - 0x90]
    r10 = v2886;

    // 0x1425dfefa: sub rdx, r9
    rdx = t49;

    // 0x1425dff04: add rdx, 0x85fa8
    rdx = t50;

    // 0x1425dff0b: imul rdx, r12
    rdx = v5102;

    // 0x1425dff1f: mov rdi, r15
    rdi = v4035;

    // 0x1425dff22: xor rdi, rsi
    rdi = v5123;

    // 0x1425dff29: mov rcx, rdi
    rcx = v5134;

    // 0x1425dff30: mov r8, rdi
    r8 = v5134;

    // 0x1425dff62: mov rcx, qword ptr [rcx + rsi]
    rcx = v4749;

    // 0x1425dff78: mov rcx, qword ptr [rcx + rsi]
    rcx = v4749;

    // 0x1425dff91: mov r8, qword ptr [rcx + rsi]
    r8 = v4749;

    // 0x1425dffa3: mov rcx, qword ptr [rcx + rsi]
    rcx = v4749;

    // 0x1425dffb9: mov rcx, qword ptr [rcx + rsi]
    rcx = v4749;

    // 0x1425dffd0: mov rdi, rsi
    rdi = v5278;

    // 0x1425dffe1: xor r15, rsi
    r15 = v5298;

    // 0x1425dffe8: mov rcx, r15
    rcx = v5307;

    // 0x1425dffef: mov r14, r15
    r14 = v5307;

    // 0x1425e0003: add rdx, r9
    rdx = t51;

    // 0x1425e0006: mov rcx, r14
    rcx = v5347;

    // 0x1425e0009: sub rcx, rdx
    rcx = t52;

    // 0x1425e0016: add r9, rcx
    r9 = t53;

    // 0x1425e0027: mov rax, r8
    rax = v5236;

    // 0x1425e0031: mov rcx, r8
    rcx = v5397;

    // 0x1425e0038: mov rsi, r8
    rsi = v5397;

    // 0x1425e003f: shr rsi, cl
    rsi = v5412;

    // 0x1425e0042: add r9, rdx
    r9 = v5354;

    // 0x1425e0056: mov r8, rax
    r8 = v5388;

    // 0x1425e0060: mov rcx, r8
    rcx = v5456;

    // 0x1425e0067: mov rdx, r8
    rdx = v5456;

    // 0x1425e0092: mov rdi, rax
    rdi = v5388;

    // 0x1425e009c: mov rcx, rdi
    rcx = v5523;

    // 0x1425e00a3: mov r10, rdi
    r10 = v5523;

    // 0x1425e00aa: shr r10, cl
    r10 = v5538;

    // 0x1425e00c7: mov r11, qword ptr [rbp - 0x38]
    r11 = v2854;

    // 0x1425e00d8: sub rdi, r9
    rdi = t54;

    // 0x1425e00e2: imul rdi, rcx
    rdi = v5592;

    // 0x1425e00ec: mov r8, rax
    r8 = v5388;

    // 0x1425e00ef: mov rsi, rax
    rsi = v5388;

    // 0x1425e0107: mov rcx, r8
    rcx = v5650;

    // 0x1425e010e: mov r10, r8
    r10 = v5650;

    // 0x1425e0141: mov r10, rsi
    r10 = v5628;

    // 0x1425e014b: mov rcx, r10
    rcx = v5733;

    // 0x1425e0152: mov rsi, r10
    rsi = v5733;

    // 0x1425e016f: mov r8, rsi
    r8 = v5782;

    // 0x1425e0172: sub r8, r9
    r8 = t55;

    // 0x1425e0175: sub r8, rdi
    r8 = t56;

    // 0x1425e0182: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2805;

    // 0x1425e0189: xor rbx, r10
    rbx = v5818;

    // 0x1425e0190: mov rcx, rbx
    rcx = v5829;

    // 0x1425e0197: mov rdx, rbx
    rdx = v5829;

    // 0x1425e01ab: add rcx, r8
    rcx = t57;

    // 0x1425e01bc: mov rsi, rax
    rsi = v5764;

    // 0x1425e01c3: lea r8, [rdi + rcx]
    r8 = v5613;

    // 0x1425e01c7: add r8, r9
    r8 = t58;

    // 0x1425e01ca: mov r10, rdx
    r10 = v5879;

    // 0x1425e01cd: sub r10, r9
    r10 = t59;

    // 0x1425e01d0: sub r10, rdi
    r10 = t60;

    // 0x1425e01d3: sub r10, rcx
    r10 = v5912;

    // 0x1425e01d6: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4372;

    // 0x1425e01da: mov rax, qword ptr [rbp - 0x28]
    rax = v2970;

    // 0x1425e01ed: sub rcx, r8
    rcx = t61;

    // 0x1425e01f3: imul rcx, rax
    rcx = v5948;

    // 0x1425e01f7: mov rbx, rax
    rbx = v5956;

    // 0x1425e0201: sub r10, rcx
    r10 = t62;

    // 0x1425e020e: add rax, r10
    rax = t63;

    // 0x1425e0211: add r8, qword ptr [rbp - 0xc8]
    r8 = t64;

    // 0x1425e0218: add r8, rcx
    r8 = t65;

    // 0x1425e0225: add r9, r8
    r9 = t66;

    // 0x1425e0228: mov rcx, rdi
    rcx = v5932;

    // 0x1425e022f: imul rax, rdi
    rax = v5985;

    // 0x1425e0233: add r9, rax
    r9 = t67;

    // 0x1425e023a: mov r8, qword ptr [rbp - 0x50]
    r8 = v3977;

    // 0x1425e023e: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3886;

    // 0x1425e0245: sub rdi, r8
    rdi = t68;

    // 0x1425e0256: or r10, rcx
    r10 = v6019;

    // 0x1425e025d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2918;

    // 0x1425e0264: or rcx, rbx
    rcx = v5962;

    // 0x1425e0267: mov r13, qword ptr [rbp - 0x10]
    r13 = v5600;

    // 0x1425e0271: or rcx, qword ptr [rbp - 0x18]
    rcx = v6114;

    // 0x1425e0275: or rcx, rsi
    rcx = v6121;

    // 0x1425e0278: mov r10, rsi
    r10 = v5886;

    // 0x1425e027f: imul rcx, rdi
    rcx = v6059;

    // 0x1425e0283: add rcx, r8
    rcx = t69;

    // 0x1425e0286: mov rdi, rcx
    rdi = v6152;

    // 0x1425e0289: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5259;

    // 0x1425e02aa: mov rcx, qword ptr [rcx + rsi]
    rcx = v4749;

    // 0x1425e02bc: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4275;

    // 0x1425e02c3: mov rcx, qword ptr [rcx + rsi]
    rcx = v4749;

    // 0x1425e02d2: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4757;

    // 0x1425e02da: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3483;

    // 0x1425e02f6: mov rax, qword ptr [rbp - 0x70]
    rax = v5202;

    // 0x1425e02fa: sub rax, r8
    rax = t70;

    // 0x1425e02fd: or r13, r10
    r13 = v6105;

    // 0x1425e0300: imul rax, r13
    rax = v6283;

    // 0x1425e030e: imul r9, r8
    r9 = t71;

    // 0x1425e0312: sub r9, rax
    r9 = t72;

    // 0x1425e0315: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5956;

    // 0x1425e031c: imul r9, rsi
    r9 = v6308;

    // 0x1425e0320: add r9, rax
    r9 = t73;

    // 0x1425e0334: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3873;

    // 0x1425e0375: mov r14, qword ptr [rbp - 0x18]
    r14 = v5278;

    // 0x1425e0380: sub rcx, r8
    rcx = v6407;

    // 0x1425e0390: imul r15, r13
    r15 = v6425;

    // 0x1425e0398: sub rdi, r8
    rdi = v6341;

    // 0x1425e039b: mov rcx, rdi
    rcx = v6448;

    // 0x1425e03b1: imul rax, rsi
    rax = v6468;

    // 0x1425e03bc: mov rdx, rsi
    rdx = v6316;

    // 0x1425e03dc: imul rsi, r12
    rsi = v6527;

    // 0x1425e03ea: imul r12, rax
    r12 = v6533;

    // 0x1425e03ff: sub r12, rbx
    r12 = v6535;

    // 0x1425e040f: imul r10, r13
    r10 = v6563;

    // 0x1425e0423: mov rax, rdx
    rax = v6499;

    // 0x1425e0426: imul r13, rdx
    r13 = v6585;

    // 0x1425e043a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3977;

    // 0x1425e043e: add rdi, r9
    rdi = t74;

    // 0x1425e0441: neg r9
    r9 = t75;

    // 0x1425e0444: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5932;

    // 0x1425e0448: imul r9, rdx
    r9 = v6627;

    // 0x1425e044c: imul rcx, rdx
    rcx = v6519;

    // 0x1425e0454: imul r14, rdx
    r14 = v6609;

    // 0x1425e0460: or rdx, r12
    rdx = v6660;

    // 0x1425e046a: imul r12, rdx
    r12 = v6676;

    // 0x1425e0472: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3483;

    // 0x1425e047d: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2792;

    // 0x1425e0484: mov rax, qword ptr [rbp - 0xb8]
    rax = v6218;

    // 0x1425e048b: sub r12, rax
    r12 = t76;

    // 0x1425e048e: imul r12, rdx
    r12 = v6707;

    // 0x1425e0492: add r12, rax
    r12 = t77;

    // 0x1425e0499: mov r12, qword ptr [rbp - 0x100]
    r12 = v3912;

    // 0x1425e04a0: mov rax, qword ptr [rbp - 0x48]
    rax = v5242;

    // 0x1425e04a4: sub r12, rax
    r12 = t78;

    // 0x1425e04a7: imul r12, rdx
    r12 = v6742;

    // 0x1425e04ab: add r12, rax
    r12 = t79;

    // 0x1425e04b5: mov r12, qword ptr [rbp - 0x108]
    r12 = v3938;

    // 0x1425e04bc: mov rax, qword ptr [rbp - 0x60]
    rax = v6201;

    // 0x1425e04c0: sub r12, rax
    r12 = t80;

    // 0x1425e04c3: imul r12, rdx
    r12 = v6777;

    // 0x1425e04c7: add r12, rax
    r12 = t81;

    // 0x1425e04d1: add r11, qword ptr [rbp - 0x110]
    r11 = v3951;

    // 0x1425e04d8: mov r12, qword ptr [rbp - 0x140]
    r12 = v3002;

    // 0x1425e04df: or r12, qword ptr [rbp - 0x38]
    r12 = v6078;

    // 0x1425e04e3: imul r12, r11
    r12 = v6808;

    // 0x1425e04e7: add r12, qword ptr [rbp - 0xb0]
    r12 = v6825;

    // 0x1425e04f5: mov r11, qword ptr [rbp - 0x118]
    r11 = v3964;

    // 0x1425e04fc: mov r12, qword ptr [rbp - 0x90]
    r12 = v5219;

    // 0x1425e0503: sub r11, r12
    r11 = t82;

    // 0x1425e0506: imul r11, rdx
    r11 = v6852;

    // 0x1425e050a: add r11, r12
    r11 = t83;

    // 0x1425e0514: add r9, rdi
    r9 = t84;

    // 0x1425e051e: mov rax, qword ptr [rbp - 0x120]
    rax = v3990;

    // 0x1425e0525: mov r11, qword ptr [rbp - 0x78]
    r11 = v5388;

    // 0x1425e0529: sub rax, r11
    rax = t85;

    // 0x1425e052c: imul rax, rdx
    rax = v6906;

    // 0x1425e0530: add rax, r11
    rax = t86;

    // 0x1425e053a: mov r11, qword ptr [rbp - 0x138]
    r11 = v3432;

    // 0x1425e0541: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4003;

    // 0x1425e054c: mov rax, qword ptr [rbp - 0xe8]
    rax = v3411;

    // 0x1425e0556: add rdx, r11
    rdx = v6941;

    // 0x1425e0559: add rdx, qword ptr [rbp - 0xd0]
    rdx = v4706;

    // 0x1425e056e: mov r12, rcx
    r12 = v6690;

    // 0x1425e0571: add r8, qword ptr [rbp - 0x58]
    r8 = v6332;

    // 0x1425e05a8: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3925;

    // 0x1425e05af: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3873;

    // 0x1425e05bc: mov r8, rdx
    r8 = v7058;

    // 0x1425e05bf: mov r11, qword ptr [rbp - 0x88]
    r11 = v4881;

    // 0x1425e05c6: sub rax, r11
    rax = t87;

    // 0x1425e05d3: add rdx, rax
    rdx = t88;

    // 0x1425e05d6: imul rdx, qword ptr [rbp - 0x10]
    rdx = v7088;

    // 0x1425e05e8: add r11, rax
    r11 = t89;

    // 0x1425e05eb: add r11, rdx
    r11 = t90;

    // 0x1425e0609: add rax, rdx
    rax = v7102;

    // 0x1425e061d: add rsi, rbx
    rsi = v7178;

    // 0x1425e0636: add rax, qword ptr [rbp - 0x28]
    rax = t91;

    // 0x1425e0641: pop rbp
    rbp = v2057;

    // 0x1423f1ae9: mov rbp, rsp
    rbp = v7249;

    // 0x1423f1af3: mov rax, qword ptr [r12]
    rax = v6036;

    // 0x1423f1afe: mov r13, qword ptr [r12 + 0x198]
    r13 = v7026;

    // 0x1423f1b25: mov rax, rdx
    rax = v7312;

    // 0x1423f1b2c: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1423f1b6a: mov rdi, r8
    rdi = v7384;

    // 0x1423f1b6d: mov rax, r9
    rax = v7327;

    // 0x1423f1b92: add rcx, r9
    rcx = v7442;

    // 0x1423f1baf: xor rax, qword ptr [r12 + 0xf8]
    rax = t92;

    // 0x1423f1bbb: mov rax, qword ptr [r12 + 8]
    rax = v6160;

    // 0x1423f1bc4: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1423f1bcd: mov rax, qword ptr [r12 + 0x50]
    rax = v6719;

    // 0x1423f1bd6: mov rax, qword ptr [r12 + 0x88]
    rax = v6754;

    // 0x1423f1be5: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x1423f1bed: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1423f1bfc: mov rax, qword ptr [r12 + 0x100]
    rax = v6829;

    // 0x1423f1c0b: mov rax, qword ptr [r12 + 0x150]
    rax = v6883;

    // 0x1423f1c17: mov rax, qword ptr [r12 + 0x158]
    rax = v6918;

    // 0x1423f1c26: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1423f1c4d: mov r10, rdx
    r10 = v7616;

    // 0x1423f1c50: xor r10, r9
    r10 = v7618;

    // 0x1423f1c57: mov rcx, r10
    rcx = v7629;

    // 0x1423f1c5e: mov rdi, r10
    rdi = v7629;

    // 0x1423f1c72: mov r15, rdx
    r15 = v7616;

    // 0x1423f1c75: xor r15, r11
    r15 = v7658;

    // 0x1423f1c7c: mov rcx, r15
    rcx = v7669;

    // 0x1423f1c8a: mov r12, r15
    r12 = v7669;

    // 0x1423f1cbc: mov r11, rdx
    r11 = v7616;

    // 0x1423f1cbf: xor r11, r10
    r11 = v7747;

    // 0x1423f1cc6: mov rcx, r11
    rcx = v7758;

    // 0x1423f1ccd: mov r15, r11
    r15 = v7758;

    // 0x1423f1cf8: mov r15, rdx
    r15 = v7616;

    // 0x1423f1cfb: xor r15, r11
    r15 = v7814;

    // 0x1423f1d02: mov rcx, r15
    rcx = v7825;

    // 0x1423f1d09: mov r12, r15
    r12 = v7825;

    // 0x1423f1d41: mov rcx, rdi
    rcx = v7897;

    // 0x1423f1d5b: mov r11, rdx
    r11 = v7616;

    // 0x1423f1d62: mov r15, rdx
    r15 = v7616;

    // 0x1423f1dd5: mov r10, rdx
    r10 = v8112;

    // 0x1423f1dde: sub r9, rax
    r9 = v8130;

    // 0x1423f1de4: mov rdx, r14
    rdx = v7547;

    // 0x1423f1de7: add rbx, rax
    rbx = v8146;

    // 0x1423f1dee: add rbx, r9
    rbx = v8156;

    // 0x1423f1e19: mov r14, r10
    r14 = v8120;

    // 0x1423f1e1c: sub rax, rcx
    rax = v8214;

    // 0x1423f1e26: mov r15, rdx
    r15 = v8154;

    // 0x1423f1e30: add r9, rcx
    r9 = v8240;

    // 0x1423f1e33: add r9, rax
    r9 = v8261;

    // 0x1423f1e47: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7562;

    // 0x1423f1e4e: mov r10, rdx
    r10 = v8290;

    // 0x1423f1e51: xor r10, r9
    r10 = t93;

    // 0x1423f1e54: imul r10, r9
    r10 = t94;

    // 0x1423f1e58: mov rcx, r10
    rcx = v8301;

    // 0x1423f1e5b: shr rcx, 0x3c
    rcx = t95;

    // 0x1423f1e5f: mov r8, r10
    r8 = v8301;

    // 0x1423f1e62: shr r8, 0x20
    r8 = t96;

    // 0x1423f1e66: shr r8, cl
    r8 = t97;

    // 0x1423f1e73: mov r11, rdx
    r11 = v8290;

    // 0x1423f1e76: xor r11, rax
    r11 = t98;

    // 0x1423f1e79: imul r11, rax
    r11 = t99;

    // 0x1423f1e7d: mov rcx, r11
    rcx = v8341;

    // 0x1423f1e80: shr rcx, 0x3c
    rcx = t100;

    // 0x1423f1e84: mov rsi, r11
    rsi = v8341;

    // 0x1423f1e87: shr rsi, 0x20
    rsi = t101;

    // 0x1423f1e8b: shr rsi, cl
    rsi = t102;

    // 0x1423f1e8e: xor r8, r10
    r8 = t103;

    // 0x1423f1e91: imul r8, r9
    r8 = t104;

    // 0x1423f1e95: xor rsi, r11
    rsi = t105;

    // 0x1423f1e98: imul rsi, rax
    rsi = t106;

    // 0x1423f1e9c: xor r8, rsi
    r8 = t107;

    // 0x1423f1ea9: xor r9, r8
    r9 = t108;

    // 0x1423f1eb6: mov r11, rdx
    r11 = v8290;

    // 0x1423f1eb9: mov r8, rdx
    r8 = v8290;

    // 0x1423f1ebc: xor r8, rax
    r8 = t109;

    // 0x1423f1ebf: imul r8, rax
    r8 = t110;

    // 0x1423f1ec3: mov rcx, r8
    rcx = v8421;

    // 0x1423f1ec6: shr rcx, 0x3c
    rcx = t111;

    // 0x1423f1eca: mov r10, r8
    r10 = v8421;

    // 0x1423f1ecd: shr r10, 0x20
    r10 = t112;

    // 0x1423f1ed1: shr r10, cl
    r10 = t113;

    // 0x1423f1ed4: xor r10, r8
    r10 = t114;

    // 0x1423f1ed7: imul r10, rax
    r10 = t115;

    // 0x1423f1edb: xor r10, rsi
    r10 = t116;

    // 0x1423f1ee8: xor rax, r10
    rax = t117;

    // 0x1423f1ef8: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7327;

    // 0x1423f1f0f: or rax, r9
    rax = t118;

    // 0x1423f1f12: sete r10b
    r10 = t119;

    // 0x1423f1f20: mov r9, r11
    r9 = v8410;

    // 0x1423f1f23: mov r12, r11
    r12 = v8410;

    // 0x1423f1f26: xor r9, rax
    r9 = t120;

    // 0x1423f1f29: imul r9, rax
    r9 = t121;

    // 0x1423f1f2d: mov rcx, r9
    rcx = v8535;

    // 0x1423f1f30: shr rcx, 0x3c
    rcx = t122;

    // 0x1423f1f34: mov r11, r9
    r11 = v8535;

    // 0x1423f1f37: shr r11, 0x20
    r11 = t123;

    // 0x1423f1f3b: shr r11, cl
    r11 = t124;

    // 0x1423f1f3e: xor r11, r9
    r11 = t125;

    // 0x1423f1f41: imul r11, rax
    r11 = t126;

    // 0x1423f1f45: xor r11, rsi
    r11 = t127;

    // 0x1423f1f5a: sete al
    rax = t128;

    // 0x1423f1f5d: and eax, r10d
    rax = t129;

    // 0x1423f1f60: mov r10, rax
    r10 = v8597;

    // 0x1423f1f84: imul rcx, r10
    rcx = t130;

    // 0x1423f1f8f: add rdx, rcx
    rdx = t131;

    // 0x1423f1f92: sub rax, rdx
    rax = t132;

    // 0x1423f1f9f: add rdi, rax
    rdi = t133;

    // 0x1423f1fa6: mov r11, r14
    r11 = v8226;

    // 0x1423f1fb0: add rdi, r9
    rdi = v8668;

    // 0x1423f1fb7: sub r8, rcx
    r8 = t134;

    // 0x1423f1fba: add rdx, rbx
    rdx = t135;

    // 0x1423f1fbd: mov r14, qword ptr [rbp - 0x18]
    r14 = v7346;

    // 0x1423f1fc1: imul rdi, r14
    rdi = v8693;

    // 0x1423f1fc5: sub r8, rdi
    r8 = t136;

    // 0x1423f1fc8: add rdx, rdi
    rdx = t137;

    // 0x1423f1fd0: add rdx, r8
    rdx = v8739;

    // 0x1423f2014: imul rdx, r14
    rdx = v8798;

    // 0x1423f202c: mov rdx, r12
    rdx = v8526;

    // 0x1423f202f: xor rdx, rax
    rdx = t138;

    // 0x1423f2032: imul rdx, rax
    rdx = t139;

    // 0x1423f2036: mov rcx, rdx
    rcx = v8858;

    // 0x1423f2039: shr rcx, 0x3c
    rcx = t140;

    // 0x1423f203d: mov rdi, rdx
    rdi = v8858;

    // 0x1423f2040: shr rdi, 0x20
    rdi = t141;

    // 0x1423f2044: shr rdi, cl
    rdi = t142;

    // 0x1423f2047: xor rdi, rdx
    rdi = t143;

    // 0x1423f204a: mov r15, rdi
    r15 = v8887;

    // 0x1423f2057: mov r9, qword ptr [rbp - 0x80]
    r9 = v7575;

    // 0x1423f205b: mov r8, r9
    r8 = v8898;

    // 0x1423f205e: xor r8, rdi
    r8 = t144;

    // 0x1423f2061: imul r8, rdi
    r8 = t145;

    // 0x1423f2065: mov rcx, r8
    rcx = v8909;

    // 0x1423f2068: shr rcx, 0x3c
    rcx = t146;

    // 0x1423f206c: mov rdx, r8
    rdx = v8909;

    // 0x1423f206f: shr rdx, 0x20
    rdx = t147;

    // 0x1423f2073: shr rdx, cl
    rdx = t148;

    // 0x1423f2076: imul r15, rax
    r15 = t149;

    // 0x1423f207a: xor r15, rsi
    r15 = t150;

    // 0x1423f2084: xor rdx, r8
    rdx = t151;

    // 0x1423f2087: imul rdx, rdi
    rdx = t152;

    // 0x1423f2095: mov rdi, r9
    rdi = v8898;

    // 0x1423f2098: xor rdi, rsi
    rdi = t153;

    // 0x1423f209b: imul rdi, rsi
    rdi = t154;

    // 0x1423f209f: mov rcx, rdi
    rcx = v8982;

    // 0x1423f20a2: shr rcx, 0x3c
    rcx = t155;

    // 0x1423f20a6: mov rax, rdi
    rax = v8982;

    // 0x1423f20a9: shr rax, 0x20
    rax = t156;

    // 0x1423f20ad: shr rax, cl
    rax = t157;

    // 0x1423f20b0: xor rax, rdi
    rax = t158;

    // 0x1423f20b3: imul rax, rsi
    rax = t159;

    // 0x1423f20b7: xor rdx, rax
    rdx = t160;

    // 0x1423f20c4: mov rdi, r9
    rdi = v8898;

    // 0x1423f20c7: xor rdi, rsi
    rdi = t161;

    // 0x1423f20ca: imul rdi, rsi
    rdi = t162;

    // 0x1423f20ce: mov rcx, rdi
    rcx = v9040;

    // 0x1423f20d1: shr rcx, 0x3c
    rcx = t163;

    // 0x1423f20d5: mov r8, rdi
    r8 = v9040;

    // 0x1423f20d8: shr r8, 0x20
    r8 = t164;

    // 0x1423f20dc: shr r8, cl
    r8 = t165;

    // 0x1423f20e9: xor rcx, rdx
    rcx = t166;

    // 0x1423f20ec: xor r8, rdi
    r8 = t167;

    // 0x1423f20ef: imul r8, rsi
    r8 = t168;

    // 0x1423f20f3: xor r8, rax
    r8 = t169;

    // 0x1423f2100: xor rdi, r8
    rdi = t170;

    // 0x1423f210d: add rdx, r15
    rdx = t171;

    // 0x1423f2110: imul rdx, r10
    rdx = t172;

    // 0x1423f2116: or rdi, rcx
    rdi = t173;

    // 0x1423f2119: sete sil
    rsi = t174;

    // 0x1423f2127: mov r8, r9
    r8 = v8898;

    // 0x1423f212a: mov r10, r9
    r10 = v8898;

    // 0x1423f212d: xor r8, rdi
    r8 = t175;

    // 0x1423f2130: imul r8, rdi
    r8 = t176;

    // 0x1423f2134: mov rcx, r8
    rcx = v9148;

    // 0x1423f2137: shr rcx, 0x3c
    rcx = t177;

    // 0x1423f213b: mov r9, r8
    r9 = v9148;

    // 0x1423f213e: shr r9, 0x20
    r9 = t178;

    // 0x1423f2142: shr r9, cl
    r9 = t179;

    // 0x1423f2145: xor r9, r8
    r9 = t180;

    // 0x1423f2148: imul r9, rdi
    r9 = t181;

    // 0x1423f214c: xor r9, rax
    r9 = t182;

    // 0x1423f215e: sete dil
    rdi = t183;

    // 0x1423f2162: mov r9, rdi
    r9 = v9212;

    // 0x1423f216f: mov r8, r10
    r8 = v9139;

    // 0x1423f2172: xor r8, rdi
    r8 = t184;

    // 0x1423f2175: imul r8, rdi
    r8 = t185;

    // 0x1423f2179: mov rcx, r8
    rcx = v9227;

    // 0x1423f217c: shr rcx, 0x3c
    rcx = t186;

    // 0x1423f2180: mov r10, r8
    r10 = v9227;

    // 0x1423f2183: shr r10, 0x20
    r10 = t187;

    // 0x1423f2187: shr r10, cl
    r10 = t188;

    // 0x1423f218a: and r9d, esi
    r9 = t189;

    // 0x1423f2191: xor r10, r8
    r10 = t190;

    // 0x1423f2194: imul r10, rdi
    r10 = t191;

    // 0x1423f2198: xor r10, rax
    r10 = t192;

    // 0x1423f21a2: mov rax, r10
    rax = v9286;

    // 0x1423f21a5: sub rax, rdx
    rax = t193;

    // 0x1423f21b2: add r10, rax
    r10 = t194;

    // 0x1423f21bf: mov r8, qword ptr [rbp - 0x88]
    r8 = v7588;

    // 0x1423f21c6: mov rdi, r8
    rdi = v9326;

    // 0x1423f21c9: xor rdi, rsi
    rdi = t195;

    // 0x1423f21cc: imul rdi, rsi
    rdi = t196;

    // 0x1423f21d0: mov rcx, rdi
    rcx = v9337;

    // 0x1423f21d3: shr rcx, 0x3c
    rcx = t197;

    // 0x1423f21d7: mov rax, rdi
    rax = v9337;

    // 0x1423f21da: shr rax, 0x20
    rax = t198;

    // 0x1423f21de: shr rax, cl
    rax = t199;

    // 0x1423f21e1: imul r10, r9
    r10 = t200;

    // 0x1423f21e5: add r10, rdx
    r10 = t201;

    // 0x1423f21e8: xor rax, rdi
    rax = t202;

    // 0x1423f21eb: imul rax, rsi
    rax = t203;

    // 0x1423f21f9: mov rdi, r8
    rdi = v9326;

    // 0x1423f21fc: xor rdi, rsi
    rdi = t204;

    // 0x1423f21ff: imul rdi, rsi
    rdi = t205;

    // 0x1423f2203: mov rcx, rdi
    rcx = v9400;

    // 0x1423f2206: shr rcx, 0x3c
    rcx = t206;

    // 0x1423f220a: mov rdx, rdi
    rdx = v9400;

    // 0x1423f220d: shr rdx, 0x20
    rdx = t207;

    // 0x1423f2211: shr rdx, cl
    rdx = t208;

    // 0x1423f2214: xor rdx, rdi
    rdx = t209;

    // 0x1423f2217: imul rdx, rsi
    rdx = t210;

    // 0x1423f221b: xor rdx, rax
    rdx = t211;

    // 0x1423f2228: mov rdi, r8
    rdi = v9326;

    // 0x1423f222b: mov r9, r8
    r9 = v9326;

    // 0x1423f222e: xor rdi, rsi
    rdi = t212;

    // 0x1423f2231: imul rdi, rsi
    rdi = t213;

    // 0x1423f2235: mov rcx, rdi
    rcx = v9460;

    // 0x1423f2238: shr rcx, 0x3c
    rcx = t214;

    // 0x1423f223c: mov r8, rdi
    r8 = v9460;

    // 0x1423f223f: shr r8, 0x20
    r8 = t215;

    // 0x1423f2243: shr r8, cl
    r8 = t216;

    // 0x1423f2250: xor rcx, rdx
    rcx = t217;

    // 0x1423f2253: mov rdx, rcx
    rdx = v9491;

    // 0x1423f225d: xor r8, rdi
    r8 = t218;

    // 0x1423f2260: imul r8, rsi
    r8 = t219;

    // 0x1423f2264: xor r8, rax
    r8 = t220;

    // 0x1423f2271: xor rsi, r8
    rsi = t221;

    // 0x1423f228b: sub rdi, r10
    rdi = t222;

    // 0x1423f2295: imul rdi, rcx
    rdi = v9560;

    // 0x1423f2299: mov r12, rdi
    r12 = v9581;

    // 0x1423f229c: mov rcx, rdx
    rcx = v9498;

    // 0x1423f229f: or rcx, rsi
    rcx = t223;

    // 0x1423f22a2: sete dl
    rdx = t224;

    // 0x1423f22af: mov r8, r9
    r8 = v9451;

    // 0x1423f22b2: mov r15, r9
    r15 = v9451;

    // 0x1423f22b5: xor r8, rsi
    r8 = t225;

    // 0x1423f22b8: imul r8, rsi
    r8 = t226;

    // 0x1423f22bc: mov rcx, r8
    rcx = v9611;

    // 0x1423f22bf: shr rcx, 0x3c
    rcx = t227;

    // 0x1423f22c3: mov r9, r8
    r9 = v9611;

    // 0x1423f22c6: shr r9, 0x20
    r9 = t228;

    // 0x1423f22ca: shr r9, cl
    r9 = t229;

    // 0x1423f22cd: xor r9, r8
    r9 = t230;

    // 0x1423f22d0: imul r9, rsi
    r9 = t231;

    // 0x1423f22d4: and dl, r14b
    rdx = t232;

    // 0x1423f22d7: xor r9, rax
    r9 = t233;

    // 0x1423f22e6: xor rsi, r9
    rsi = t234;

    // 0x1423f22f0: sete cl
    rcx = t235;

    // 0x1423f22f3: mov rdi, rcx
    rdi = v9692;

    // 0x1423f2300: mov r8, r15
    r8 = v9602;

    // 0x1423f2303: xor r8, rsi
    r8 = t236;

    // 0x1423f2306: imul r8, rsi
    r8 = t237;

    // 0x1423f230a: mov rcx, r8
    rcx = v9707;

    // 0x1423f230d: shr rcx, 0x3c
    rcx = t238;

    // 0x1423f2311: mov r9, r8
    r9 = v9707;

    // 0x1423f2314: shr r9, 0x20
    r9 = t239;

    // 0x1423f2318: shr r9, cl
    r9 = t240;

    // 0x1423f231b: movzx ecx, dl
    rcx = t241;

    // 0x1423f231e: and edi, ecx
    rdi = t242;

    // 0x1423f2324: xor r9, r8
    r9 = t243;

    // 0x1423f2327: imul r9, rsi
    r9 = t244;

    // 0x1423f232b: xor r9, rax
    r9 = t245;

    // 0x1423f2335: mov rax, r9
    rax = v9770;

    // 0x1423f233c: sub rax, r10
    rax = t246;

    // 0x1423f2343: sub rax, r12
    rax = t247;

    // 0x1423f2350: add rsi, rax
    rsi = t248;

    // 0x1423f2353: imul rsi, rdi
    rsi = t249;

    // 0x1423f2357: mov rax, r14
    rax = v8725;

    // 0x1423f2364: lea rax, [r12 + rsi]
    rax = t250;

    // 0x1423f236c: add rax, r10
    rax = t251;

    // 0x1423f2379: sub r14, rax
    r14 = t252;

    // 0x1423f2380: add rax, r14
    rax = v9877;

    // 0x1423f238d: sub r12, rax
    r12 = t253;

    // 0x1423f239a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7521;

    // 0x1423f239e: mov r9, rdi
    r9 = v9919;

    // 0x1423f23a1: xor r9, rdx
    r9 = t254;

    // 0x1423f23a4: imul r9, rdx
    r9 = t255;

    // 0x1423f23a8: mov rcx, r9
    rcx = v9930;

    // 0x1423f23ab: shr rcx, 0x3c
    rcx = t256;

    // 0x1423f23af: mov r8, r9
    r8 = v9930;

    // 0x1423f23b2: shr r8, 0x20
    r8 = t257;

    // 0x1423f23b6: shr r8, cl
    r8 = t258;

    // 0x1423f23c3: mov r15, rdi
    r15 = v9919;

    // 0x1423f23c6: xor r15, r10
    r15 = t259;

    // 0x1423f23c9: imul r15, r10
    r15 = t260;

    // 0x1423f23cd: mov rcx, r15
    rcx = v9970;

    // 0x1423f23d0: shr rcx, 0x3c
    rcx = t261;

    // 0x1423f23d4: mov rax, r15
    rax = v9970;

    // 0x1423f23d7: shr rax, 0x20
    rax = t262;

    // 0x1423f23db: shr rax, cl
    rax = t263;

    // 0x1423f23de: xor r8, r9
    r8 = t264;

    // 0x1423f23e1: imul r8, rdx
    r8 = t265;

    // 0x1423f23e5: xor rax, r15
    rax = t266;

    // 0x1423f23e8: imul rax, r10
    rax = t267;

    // 0x1423f23ec: xor r8, rax
    r8 = t268;

    // 0x1423f23f9: xor rdx, r8
    rdx = t269;

    // 0x1423f2406: mov r9, rdi
    r9 = v9919;

    // 0x1423f2409: xor r9, r8
    r9 = t270;

    // 0x1423f240c: imul r9, r8
    r9 = t271;

    // 0x1423f2410: mov rcx, r9
    rcx = v10048;

    // 0x1423f2413: shr rcx, 0x3c
    rcx = t272;

    // 0x1423f2417: mov r10, r9
    r10 = v10048;

    // 0x1423f241a: shr r10, 0x20
    r10 = t273;

    // 0x1423f241e: shr r10, cl
    r10 = t274;

    // 0x1423f2421: xor r10, r9
    r10 = t275;

    // 0x1423f2424: imul r10, r8
    r10 = t276;

    // 0x1423f2428: xor r10, rax
    r10 = t277;

    // 0x1423f2435: xor r8, r10
    r8 = t278;

    // 0x1423f2442: mov r10, rdi
    r10 = v9919;

    // 0x1423f2445: xor r10, r9
    r10 = t279;

    // 0x1423f2448: imul r10, r9
    r10 = t280;

    // 0x1423f244c: mov rcx, r10
    rcx = v10115;

    // 0x1423f244f: shr rcx, 0x3c
    rcx = t281;

    // 0x1423f2453: mov r15, r10
    r15 = v10115;

    // 0x1423f2456: shr r15, 0x20
    r15 = t282;

    // 0x1423f245a: shr r15, cl
    r15 = t283;

    // 0x1423f245d: or r8, rdx
    r8 = t284;

    // 0x1423f2460: xor r15, r10
    r15 = t285;

    // 0x1423f2463: imul r15, r9
    r15 = t286;

    // 0x1423f2467: xor r15, rax
    r15 = t287;

    // 0x1423f2474: xor rcx, r15
    rcx = t288;

    // 0x1423f2480: mov rdx, r13
    rdx = v7284;

    // 0x1423f2483: mov r10, qword ptr [rbp - 0x28]
    r10 = v7312;

    // 0x1423f2499: or rcx, r8
    rcx = t289;

    // 0x1423f24a6: mov r8, qword ptr [rbp - 0x40]
    r8 = v8168;

    // 0x1423f24ae: sete r9b
    r9 = t290;

    // 0x1423f24b2: mov r15, r9
    r15 = v10237;

    // 0x1423f24bf: xor rdi, r9
    rdi = t291;

    // 0x1423f24c2: imul rdi, r9
    rdi = t292;

    // 0x1423f24c6: mov rcx, rdi
    rcx = v10250;

    // 0x1423f24c9: shr rcx, 0x3c
    rcx = t293;

    // 0x1423f24cd: mov r13, rdi
    r13 = v10250;

    // 0x1423f24d0: shr r13, 0x20
    r13 = t294;

    // 0x1423f24d4: shr r13, cl
    r13 = t295;

    // 0x1423f24da: xor r13, rdi
    r13 = t296;

    // 0x1423f24dd: imul r13, r9
    r13 = t297;

    // 0x1423f24e1: xor r13, rax
    r13 = t298;

    // 0x1423f24e4: mov rax, r13
    rax = v10297;

    // 0x1423f24e7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9370;

    // 0x1423f24eb: sub rax, rdi
    rax = t299;

    // 0x1423f24ee: sub rax, qword ptr [rbp - 0x30]
    rax = t300;

    // 0x1423f24f2: sub rax, rsi
    rax = t301;

    // 0x1423f24f5: sub rax, r14
    rax = v10324;

    // 0x1423f24f8: sub rax, r12
    rax = v10332;

    // 0x1423f2505: add rcx, rax
    rcx = t302;

    // 0x1423f2508: mov rax, rdi
    rax = v10306;

    // 0x1423f250b: add rax, qword ptr [rbp - 0xa0]
    rax = t303;

    // 0x1423f2512: add rax, qword ptr [rbp - 0x38]
    rax = t304;

    // 0x1423f2516: add rax, r14
    rax = v10368;

    // 0x1423f2519: add rax, r12
    rax = v10376;

    // 0x1423f251c: mov r9, r15
    r9 = v10279;

    // 0x1423f2531: add rax, r15
    rax = t305;

    // 0x1423f2534: add rax, rcx
    rax = v10411;

    // 0x1423f253b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7495;

    // 0x1423f253f: mov r8, qword ptr [rbp - 0x50]
    r8 = v7477;

    // 0x1423f2543: sub rdi, r8
    rdi = t306;

    // 0x1423f2546: mov rax, qword ptr [rbp - 0x20]
    rax = v9257;

    // 0x1423f254a: or rax, qword ptr [rbp - 0x90]
    rax = t307;

    // 0x1423f2555: imul rax, rdi
    rax = t308;

    // 0x1423f255f: mov rsi, r11
    rsi = v10235;

    // 0x1423f2567: sub rsi, r8
    rsi = t309;

    // 0x1423f256a: lea rcx, [rax + r8]
    rcx = t310;

    // 0x1423f256e: sub rsi, rax
    rsi = t311;

    // 0x1423f2571: sub rdi, rax
    rdi = t312;

    // 0x1423f2574: imul rsi, qword ptr [rbp - 0x78]
    rsi = v10510;

    // 0x1423f2579: add rcx, rsi
    rcx = t313;

    // 0x1423f257c: sub rdi, rsi
    rdi = t314;

    // 0x1423f257f: or r9, qword ptr [rbp - 0x68]
    r9 = v10200;

    // 0x1423f2587: mov rdx, r9
    rdx = v10546;

    // 0x1423f258a: or rdx, qword ptr [rbp - 0x70]
    rdx = v9741;

    // 0x1423f258e: or rdx, qword ptr [rbp - 0x18]
    rdx = v10566;

    // 0x1423f2592: mov rax, rdi
    rax = v10538;

    // 0x1423f2595: imul rax, rdx
    rax = t315;

    // 0x1423f259d: add rax, rcx
    rax = t316;

    // 0x1423f25a4: mov rax, qword ptr [rbp - 0x60]
    rax = v7508;

    // 0x1423f25a8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7588;

    // 0x1423f25af: sub rax, rcx
    rax = t317;

    // 0x1423f25bf: or rsi, rdx
    rsi = v10573;

    // 0x1423f25c6: imul rax, rsi
    rax = t318;

    // 0x1423f25ca: add rax, rcx
    rax = t319;

    // 0x1423f25d4: mov r12, qword ptr [rbp - 0x108]
    r12 = v7534;

    // 0x1423f25db: or eax, r12d
    rax = t320;

    // 0x1423f25de: lea r8d, [r11 + r12]
    r8 = t321;

    // 0x1423f25e2: mov edx, r8d
    rdx = t321;

    // 0x1423f25e8: mov edi, r12d
    rdi = t322;

    // 0x1423f25f0: and edi, esi
    rdi = t323;

    // 0x1423f25f2: and edx, esi
    rdx = t324;

    // 0x1423f25f7: mov rax, r12
    rax = v10698;

    // 0x1423f25fa: shr rax, 0x16
    rax = t325;

    // 0x1423f25fe: mov r10d, eax
    r10 = t326;

    // 0x1423f2601: and r10d, esi
    r10 = t327;

    // 0x1423f260a: mov rbx, r11
    rbx = v10235;

    // 0x1423f2611: lea r9d, [rbx + rax]
    r9 = t328;

    // 0x1423f2615: or eax, ebx
    rax = t329;

    // 0x1423f2624: seta dil
    rdi = t330;

    // 0x1423f2628: add r9d, esi
    r9 = t328;

    // 0x1423f262b: mov edx, r9d
    rdx = t328;

    // 0x1423f262e: and edx, r14d
    rdx = t331;

    // 0x1423f2634: sub r9d, edi
    r9 = t332;

    // 0x1423f2637: and r14d, r9d
    r14 = t333;

    // 0x1423f263a: shl r9, 0x16
    r9 = t334;

    // 0x1423f263e: or r8, r9
    r8 = v10868;

    // 0x1423f2641: shr r12, 0x2c
    r12 = t335;

    // 0x1423f264c: or r9d, r12d
    r9 = t336;

    // 0x1423f267b: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v8269;

    // 0x1423f2686: seta cl
    rcx = t337;

    // 0x1423f2693: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v8751;

    // 0x1423f269a: mov r14, qword ptr [rbp - 0xd8]
    r14 = v8828;

    // 0x1423f26a5: add eax, edi
    rax = t338;

    // 0x1423f26a7: neg eax
    rax = t339;

    // 0x1423f26b0: sete dl
    rdx = t340;

    // 0x1423f26b3: and edx, edi
    rdx = t341;

    // 0x1423f26b5: or edx, ecx
    rdx = t342;

    // 0x1423f26b7: add edx, r9d
    rdx = t343;

    // 0x1423f26ba: add r11d, r12d
    r11 = t344;

    // 0x1423f26bd: add r11d, r10d
    r11 = t344;

    // 0x1423f26c0: sub r11d, edx
    r11 = t345;

    // 0x1423f26cd: and rax, r8
    rax = t346;

    // 0x1423f26d0: shl r11, 0x2c
    r11 = t347;

    // 0x1423f26d4: or rax, r11
    rax = t348;

    // 0x1423f26d7: mov rcx, qword ptr [rbp - 0x118]
    rcx = v7549;

    // 0x1423f26de: sub rcx, rax
    rcx = t349;

    // 0x1423f26e1: imul rcx, qword ptr [rbp - 0x30]
    rcx = t350;

    // 0x1423f26e6: add rcx, rax
    rcx = t351;

    // 0x1423f26e9: mov rax, qword ptr [rbp - 0xb0]
    rax = v9674;

    // 0x1423f26f0: or rax, qword ptr [rbp - 0xb8]
    rax = t352;

    // 0x1423f26f7: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7616;

    // 0x1423f26fe: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7575;

    // 0x1423f2702: sub rsi, rdx
    rsi = v11142;

    // 0x1423f2705: or rax, qword ptr [rbp - 0xc0]
    rax = t353;

    // 0x1423f270c: mov rdi, qword ptr [rbp - 0x110]
    rdi = v6990;

    // 0x1423f2713: mov r14, qword ptr [rbp - 0x10]
    r14 = v10419;

    // 0x1423f271a: mov rax, qword ptr [rbp - 0x58]
    rax = v10597;

    // 0x1423f2722: mov rax, qword ptr [rbp - 0x60]
    rax = v10677;

    // 0x1423f2731: setne al
    rax = t354;

    // 0x1423f2734: mov cl, byte ptr [rbp - 1]
    rcx = t355;

    // 0x1423f2737: or al, cl
    rax = t354;

    // 0x1423f2739: mov r8, qword ptr [rbp - 0x38]
    r8 = v10635;

    // 0x1423f273d: and r8b, al
    r8 = t356;

    // 0x1423f2740: mov rax, qword ptr [rbp - 0xa8]
    rax = v8226;

    // 0x1423f274b: mov rcx, rax
    rcx = v11235;

    // 0x1423f274e: movzx eax, r8b
    rax = t357;

    // 0x1423f2755: and ecx, eax
    rcx = t358;

    // 0x1423f2757: mov r12, qword ptr [rbp - 0x40]
    r12 = v10546;

    // 0x1423f275b: or rcx, r12
    rcx = v11251;

    // 0x1423f275e: imul rcx, rsi
    rcx = t359;

    // 0x1423f2762: add rcx, rdx
    rcx = v11267;

    // 0x1423f276c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7601;

    // 0x1423f2773: mov rax, qword ptr [rbp - 0x98]
    rax = v7562;

    // 0x1423f277a: sub rcx, rax
    rcx = t360;

    // 0x1423f277d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10452;

    // 0x1423f2781: imul rdx, rcx
    rdx = t361;

    // 0x1423f2785: sub rbx, rax
    rbx = t362;

    // 0x1423f2788: add rax, rdx
    rax = t363;

    // 0x1423f278b: sub rbx, rdx
    rbx = t364;

    // 0x1423f278e: sub rcx, rdx
    rcx = t365;

    // 0x1423f2791: mov r9, qword ptr [rbp - 0x78]
    r9 = v9568;

    // 0x1423f2795: imul rbx, r9
    rbx = v11324;

    // 0x1423f2799: add rax, rbx
    rax = t366;

    // 0x1423f279c: sub rcx, rbx
    rcx = t367;

    // 0x1423f279f: imul rcx, qword ptr [rbp - 0x50]
    rcx = t368;

    // 0x1423f27a4: add rcx, rax
    rcx = t369;

    // 0x1423f27ae: mov rax, qword ptr [rbp - 0xe0]
    rax = v8942;

    // 0x1423f27b5: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9286;

    // 0x1423f27bc: sub rdx, rax
    rdx = t370;

    // 0x1423f27c9: add rcx, rdx
    rcx = t371;

    // 0x1423f27cc: mov r8, qword ptr [rbp - 0x20]
    r8 = v9257;

    // 0x1423f27d0: imul rcx, r8
    rcx = t372;

    // 0x1423f27d4: add rcx, rax
    rcx = t373;

    // 0x1423f27d7: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9770;

    // 0x1423f27de: sub rdx, rcx
    rdx = t374;

    // 0x1423f27eb: add rax, rdx
    rax = t375;

    // 0x1423f27ee: mov r10, qword ptr [rbp - 0x70]
    r10 = v9741;

    // 0x1423f27f2: imul rax, r10
    rax = t376;

    // 0x1423f27f6: add rax, rcx
    rax = t377;

    // 0x1423f2803: sub rcx, rax
    rcx = t378;

    // 0x1423f2806: mov r11, qword ptr [rbp - 0x18]
    r11 = v9851;

    // 0x1423f2818: sub rsi, rax
    rsi = t379;

    // 0x1423f281b: sub rsi, rcx
    rsi = v11473;

    // 0x1423f2823: sub r13, rax
    r13 = t380;

    // 0x1423f2826: sub r13, rcx
    r13 = v11493;

    // 0x1423f2829: sub r13, rsi
    r13 = v11501;

    // 0x1423f2836: add rdx, r13
    rdx = t381;

    // 0x1423f283e: add rax, qword ptr [rbp - 0xa0]
    rax = t382;

    // 0x1423f2845: add rax, rcx
    rax = v11531;

    // 0x1423f2848: add rax, rsi
    rax = v11539;

    // 0x1423f2855: add rcx, rax
    rcx = t383;

    // 0x1423f2858: add rcx, rdx
    rcx = v11557;

    // 0x1423f2869: mov rax, qword ptr [rbp - 0x90]
    rax = v8604;

    // 0x1423f2870: imul r15, rax
    r15 = t384;

    // 0x1423f287e: imul rcx, rax
    rcx = t385;

    // 0x1423f288c: lea rax, [rcx + rdx]
    rax = t386;

    // 0x1423f2890: imul rax, r8
    rax = t387;

    // 0x1423f2894: sub rcx, rax
    rcx = t388;

    // 0x1423f28a1: add rsi, rcx
    rsi = t389;

    // 0x1423f28a4: imul rsi, r9
    rsi = v11622;

    // 0x1423f28a8: mov r8, r11
    r8 = v11465;

    // 0x1423f28ab: or r8, r10
    r8 = v11441;

    // 0x1423f28ae: sub rcx, rsi
    rcx = t390;

    // 0x1423f28b1: add rdx, rcx
    rdx = t391;

    // 0x1423f28b4: imul r8, rdx
    r8 = t392;

    // 0x1423f28b8: sub rcx, r8
    rcx = t393;

    // 0x1423f28c5: add rdx, rcx
    rdx = t394;

    // 0x1423f28cc: add r15, qword ptr [rbp - 0xf8]
    r15 = t395;

    // 0x1423f28d3: add r15, rax
    r15 = t396;

    // 0x1423f28d6: add r15, rsi
    r15 = t397;

    // 0x1423f28d9: add r15, r8
    r15 = t398;

    // 0x1423f28dc: add r15, rdx
    r15 = v11709;

    // 0x1423f28e9: add rax, r15
    rax = t399;

    // 0x1423f28ec: add rax, r14
    rax = t400;

    // 0x1423f28ef: mov r12, rdi
    r12 = v11159;

    // 0x1423f28f9: pop rbp
    rbp = v7244;

    // 0x140433bfe: mov rsp, r12
    rsp = v11743;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11174;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11187;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6682;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6719;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6754;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11123;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6789;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6829;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6864;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11271;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6918;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11366;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11777;

    // 0x14014ff7b: mov rax, rcx
    rax = v11771;

    // 0x14014ff88: mov r10, rsi
    r10 = v11905;

    // 0x14014ff8b: imul r10, r8
    r10 = t401;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11913;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t402;

    // 0x14014ff96: mov rcx, r10
    rcx = v11913;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t403;

    // 0x14014ff9d: shr rbx, cl
    rbx = t404;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11827;

    // 0x14014ffa3: xor rbx, r10
    rbx = t405;

    // 0x14014ffa6: imul rbx, r8
    rbx = t406;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t407;

    // 0x14014ffad: shl rax, 0x30
    rax = t408;

    // 0x14014ffb1: or rax, r9
    rax = t409;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t410;

    // 0x14014ffc9: neg rcx
    rcx = t411;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t412;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t413;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t414;

    // 0x14014fff8: imul rdx, rbx
    rdx = t415;

    // 0x140150003: sub r9, rdx
    r9 = t416;

    // 0x140150006: mov rdx, rax
    rdx = v11969;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t417;
    *(uint8_t*)0x7fff001fee4e = t418;
    *(uint8_t*)0x7fff001fee4d = t419;
    *(uint8_t*)0x7fff001fee4c = t420;
    *(uint8_t*)0x7fff001fee4b = t421;
    *(uint8_t*)0x7fff001fee4a = t422;
    *(uint8_t*)0x7fff001fee49 = t423;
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
    *(uint8_t*)0x7fff001fee77 = t424;
    *(uint8_t*)0x7fff001fee76 = t425;
    *(uint8_t*)0x7fff001fee75 = t426;
    *(uint8_t*)0x7fff001fee74 = t427;
    *(uint8_t*)0x7fff001fee73 = t428;
    *(uint8_t*)0x7fff001fee72 = t429;
    *(uint8_t*)0x7fff001fee71 = t430;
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
    *(uint8_t*)0x7fff001fee97 = t431;
    *(uint8_t*)0x7fff001fee96 = t432;
    *(uint8_t*)0x7fff001fee95 = t433;
    *(uint8_t*)0x7fff001fee94 = t434;
    *(uint8_t*)0x7fff001fee93 = t435;
    *(uint8_t*)0x7fff001fee92 = t436;
    *(uint8_t*)0x7fff001fee91 = t437;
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
    *(uint8_t*)0x7fff001feecf = t438;
    *(uint8_t*)0x7fff001feece = t439;
    *(uint8_t*)0x7fff001feecd = t440;
    *(uint8_t*)0x7fff001feecc = t441;
    *(uint8_t*)0x7fff001feecb = t442;
    *(uint8_t*)0x7fff001feeca = t443;
    *(uint8_t*)0x7fff001feec9 = t444;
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
    *(uint8_t*)0x7fff001fee27 = t445;
    *(uint8_t*)0x7fff001fee26 = t446;
    *(uint8_t*)0x7fff001fee25 = t447;
    *(uint8_t*)0x7fff001fee24 = t448;
    *(uint8_t*)0x7fff001fee23 = t449;
    *(uint8_t*)0x7fff001fee22 = t450;
    *(uint8_t*)0x7fff001fee21 = t451;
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
    *(uint8_t*)0x7fff001fef2f = t452;
    *(uint8_t*)0x7fff001fef2e = t453;
    *(uint8_t*)0x7fff001fef2d = t454;
    *(uint8_t*)0x7fff001fef2c = t455;
    *(uint8_t*)0x7fff001fef2b = t456;
    *(uint8_t*)0x7fff001fef2a = t457;
    *(uint8_t*)0x7fff001fef29 = t458;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t459;
    *(uint8_t*)0x7fff001fef3e = t460;
    *(uint8_t*)0x7fff001fef3d = t461;
    *(uint8_t*)0x7fff001fef3c = t462;
    *(uint8_t*)0x7fff001fef3b = t463;
    *(uint8_t*)0x7fff001fef3a = t464;
    *(uint8_t*)0x7fff001fef39 = t465;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t466;
    *(uint8_t*)0x7fff001fef46 = t467;
    *(uint8_t*)0x7fff001fef45 = t468;
    *(uint8_t*)0x7fff001fef44 = t469;
    *(uint8_t*)0x7fff001fef43 = t470;
    *(uint8_t*)0x7fff001fef42 = t471;
    *(uint8_t*)0x7fff001fef41 = t472;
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
    *(uint8_t*)0x7fff001fef67 = t473;
    *(uint8_t*)0x7fff001fef66 = t474;
    *(uint8_t*)0x7fff001fef65 = t475;
    *(uint8_t*)0x7fff001fef64 = t476;
    *(uint8_t*)0x7fff001fef63 = t477;
    *(uint8_t*)0x7fff001fef62 = t478;
    *(uint8_t*)0x7fff001fef61 = t479;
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
    *(uint8_t*)0x7fff001fef97 = t480;
    *(uint8_t*)0x7fff001fef96 = t481;
    *(uint8_t*)0x7fff001fef95 = t482;
    *(uint8_t*)0x7fff001fef94 = t483;
    *(uint8_t*)0x7fff001fef93 = t484;
    *(uint8_t*)0x7fff001fef92 = t485;
    *(uint8_t*)0x7fff001fef91 = t486;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t487;
    *(uint8_t*)0x7fff001fef9e = t488;
    *(uint8_t*)0x7fff001fef9d = t489;
    *(uint8_t*)0x7fff001fef9c = t490;
    *(uint8_t*)0x7fff001fef9b = t491;
    *(uint8_t*)0x7fff001fef9a = t492;
    *(uint8_t*)0x7fff001fef99 = t493;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t494;
    *(uint8_t*)0x7fff001fefb6 = t495;
    *(uint8_t*)0x7fff001fefb5 = t496;
    *(uint8_t*)0x7fff001fefb4 = t497;
    *(uint8_t*)0x7fff001fefb3 = t498;
    *(uint8_t*)0x7fff001fefb2 = t499;
    *(uint8_t*)0x7fff001fefb1 = t500;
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

    // 0x1404050de: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14159055d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14159056e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425df74e: push rbp
    *(uint8_t*)0x7fff001fee37 = t473;
    *(uint8_t*)0x7fff001fee36 = t474;
    *(uint8_t*)0x7fff001fee35 = t475;
    *(uint8_t*)0x7fff001fee34 = t476;
    *(uint8_t*)0x7fff001fee33 = t477;
    *(uint8_t*)0x7fff001fee32 = t478;
    *(uint8_t*)0x7fff001fee31 = t479;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425df75e: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t501;
    *(uint8_t*)0x7fff001fed46 = t502;
    *(uint8_t*)0x7fff001fed45 = t503;
    *(uint8_t*)0x7fff001fed44 = t504;
    *(uint8_t*)0x7fff001fed43 = t505;
    *(uint8_t*)0x7fff001fed42 = t506;
    *(uint8_t*)0x7fff001fed41 = t507;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1425df790: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x58151162503334cf;

    // 0x1425df7a3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x58151162503334d0;

    // 0x1425df7ad: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2854;

    // 0x1425df7bd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x78906d839aac967c;

    // 0x1425df7c7: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v2886;

    // 0x1425df7da: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x78906d839aac967b;

    // 0x1425df7e1: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v2918;

    // 0x1425df7ef: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t508;
    *(uint8_t*)0x7fff001fed9e = t509;
    *(uint8_t*)0x7fff001fed9d = t510;
    *(uint8_t*)0x7fff001fed9c = t511;
    *(uint8_t*)0x7fff001fed9b = t512;
    *(uint8_t*)0x7fff001fed9a = t513;
    *(uint8_t*)0x7fff001fed99 = t514;
    *(uint64_t*)0x7fff001fed98 = v2938;

    // 0x1425df802: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5ec44d4853fc6c2;

    // 0x1425df80b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2970;

    // 0x1425df81b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5ec44d4853fc6c1;

    // 0x1425df824: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3002;

    // 0x1425df890: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425df8a8: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x1425df8d1: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v3104;

    // 0x1425df8e7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425df8f0: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x1425df92e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425df934: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3325;

    // 0x1425df983: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3411;

    // 0x1425df997: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3432;

    // 0x1425df9b6: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v2813;

    // 0x1425df9c9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3495;

    // 0x1425df9e0: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3525;

    // 0x1425df9e7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3544;

    // 0x1425df9fe: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3574;

    // 0x1425dfa05: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3593;

    // 0x1425dfa1c: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3623;

    // 0x1425dfa23: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3642;

    // 0x1425dfa3d: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3680;

    // 0x1425dfa57: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3718;

    // 0x1425dfaca: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v3483;

    // 0x1425dfad4: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3873;

    // 0x1425dfadf: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t515;
    *(uint8_t*)0x7fff001fed3e = t516;
    *(uint8_t*)0x7fff001fed3d = t517;
    *(uint8_t*)0x7fff001fed3c = t518;
    *(uint8_t*)0x7fff001fed3b = t519;
    *(uint8_t*)0x7fff001fed3a = t520;
    *(uint8_t*)0x7fff001fed39 = t521;
    *(uint64_t*)0x7fff001fed38 = v3886;

    // 0x1425dfaea: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v3899;

    // 0x1425dfaf8: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t522;
    *(uint8_t*)0x7fff001fed36 = t523;
    *(uint8_t*)0x7fff001fed35 = t524;
    *(uint8_t*)0x7fff001fed34 = t525;
    *(uint8_t*)0x7fff001fed33 = t526;
    *(uint8_t*)0x7fff001fed32 = t527;
    *(uint8_t*)0x7fff001fed31 = t528;
    *(uint64_t*)0x7fff001fed30 = v3912;

    // 0x1425dfb06: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v3925;

    // 0x1425dfb14: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t529;
    *(uint8_t*)0x7fff001fed2e = t530;
    *(uint8_t*)0x7fff001fed2d = t531;
    *(uint8_t*)0x7fff001fed2c = t532;
    *(uint8_t*)0x7fff001fed2b = t533;
    *(uint8_t*)0x7fff001fed2a = t534;
    *(uint8_t*)0x7fff001fed29 = t535;
    *(uint64_t*)0x7fff001fed28 = v3938;

    // 0x1425dfb22: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t536;
    *(uint8_t*)0x7fff001fed26 = t537;
    *(uint8_t*)0x7fff001fed25 = t538;
    *(uint8_t*)0x7fff001fed24 = t539;
    *(uint8_t*)0x7fff001fed23 = t540;
    *(uint8_t*)0x7fff001fed22 = t541;
    *(uint8_t*)0x7fff001fed21 = t542;
    *(uint64_t*)0x7fff001fed20 = v3951;

    // 0x1425dfb30: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t543;
    *(uint8_t*)0x7fff001fed1e = t544;
    *(uint8_t*)0x7fff001fed1d = t545;
    *(uint8_t*)0x7fff001fed1c = t546;
    *(uint8_t*)0x7fff001fed1b = t547;
    *(uint8_t*)0x7fff001fed1a = t548;
    *(uint8_t*)0x7fff001fed19 = t549;
    *(uint64_t*)0x7fff001fed18 = v3964;

    // 0x1425dfb3e: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t550;
    *(uint8_t*)0x7fff001fede6 = t551;
    *(uint8_t*)0x7fff001fede5 = t552;
    *(uint8_t*)0x7fff001fede4 = t553;
    *(uint8_t*)0x7fff001fede3 = t554;
    *(uint8_t*)0x7fff001fede2 = t555;
    *(uint8_t*)0x7fff001fede1 = t556;
    *(uint64_t*)0x7fff001fede0 = v3977;

    // 0x1425dfb49: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t557;
    *(uint8_t*)0x7fff001fed16 = t558;
    *(uint8_t*)0x7fff001fed15 = t559;
    *(uint8_t*)0x7fff001fed14 = t560;
    *(uint8_t*)0x7fff001fed13 = t561;
    *(uint8_t*)0x7fff001fed12 = t562;
    *(uint8_t*)0x7fff001fed11 = t563;
    *(uint64_t*)0x7fff001fed10 = v3990;

    // 0x1425dfb57: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4003;

    // 0x1425dfb6c: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v4018;

    // 0x1425dfc43: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v4275;

    // 0x1425dfc54: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v2807;

    // 0x1425dfc9e: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4372;

    // 0x1425dfdb6: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v4706;

    // 0x1425dfdde: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v4757;

    // 0x1425dfe0c: mov qword ptr [rdi + r10], rsi
    *(uint8_t*)0x7fff001fecef = 0xca;
    *(uint8_t*)0x7fff001fecee = 0x1f;
    *(uint8_t*)0x7fff001feced = 0x29;
    *(uint8_t*)0x7fff001fecec = 0xaa;
    *(uint8_t*)0x7fff001feceb = 0xa8;
    *(uint8_t*)0x7fff001fecea = 0xcc;
    *(uint8_t*)0x7fff001fece9 = 0x46;
    *(uint64_t*)0x7fff001fece8 = v4749;

    // 0x1425dfe24: cmp r11, rax
    *(bytes<0>*)<sym> = t564;

    // 0x1425dfe2f: and eax, ebx
    *(bytes<0>*)<sym> = t565;

    // 0x1425dfefd: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t566;
    *(uint8_t*)0x7fff001fedae = t567;
    *(uint8_t*)0x7fff001fedad = t568;
    *(uint8_t*)0x7fff001fedac = t569;
    *(uint8_t*)0x7fff001fedab = t570;
    *(uint8_t*)0x7fff001fedaa = t571;
    *(uint8_t*)0x7fff001feda9 = t572;
    *(uint64_t*)0x7fff001feda8 = v4881;

    // 0x1425dff51: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x4fd6672658041111;

    // 0x1425dff66: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5202;

    // 0x1425dff7c: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5219;

    // 0x1425dffa7: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5242;

    // 0x1425dffbd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5259;

    // 0x1425dffd3: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5278;

    // 0x1425e00de: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5600;

    // 0x1425e00f2: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5388;

    // 0x1425e016b: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v5782;

    // 0x1425e01fa: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v5956;

    // 0x1425e022b: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5932;

    // 0x1425e0236: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t573;
    *(uint8_t*)0x7fff001fee0e = t574;
    *(uint8_t*)0x7fff001fee0d = t575;
    *(uint8_t*)0x7fff001fee0c = t576;
    *(uint8_t*)0x7fff001fee0b = t577;
    *(uint8_t*)0x7fff001fee0a = t578;
    *(uint8_t*)0x7fff001fee09 = t579;
    *(uint64_t*)0x7fff001fee08 = v6036;

    // 0x1425e0259: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v6078;

    // 0x1425e027b: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5886;

    // 0x1425e02ae: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v6201;

    // 0x1425e02c7: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v6218;

    // 0x1425e02e1: mov qword ptr [rsi], r9
    *(uint8_t*)0x7fff001fee47 = t573;
    *(uint8_t*)0x7fff001fee46 = t574;
    *(uint8_t*)0x7fff001fee45 = t575;
    *(uint8_t*)0x7fff001fee44 = t576;
    *(uint8_t*)0x7fff001fee43 = t577;
    *(uint8_t*)0x7fff001fee42 = t578;
    *(uint8_t*)0x7fff001fee41 = t579;
    *(uint64_t*)0x7fff001fee40 = v6036;

    // 0x1425e02e4: mov qword ptr [rsi + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t580;
    *(uint8_t*)0x7fff001fee4e = t581;
    *(uint8_t*)0x7fff001fee4d = t582;
    *(uint8_t*)0x7fff001fee4c = t583;
    *(uint8_t*)0x7fff001fee4b = t584;
    *(uint8_t*)0x7fff001fee4a = t585;
    *(uint8_t*)0x7fff001fee49 = t586;
    *(uint64_t*)0x7fff001fee48 = v6160;

    // 0x1425e033e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6332;

    // 0x1425e0360: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v6380;

    // 0x1425e0394: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v6291;

    // 0x1425e03b5: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v6484;

    // 0x1425e0450: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6641;

    // 0x1425e0479: mov qword ptr [rcx + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6682;

    // 0x1425e0495: mov qword ptr [rcx + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t587;
    *(uint8_t*)0x7fff001fee96 = t588;
    *(uint8_t*)0x7fff001fee95 = t589;
    *(uint8_t*)0x7fff001fee94 = t590;
    *(uint8_t*)0x7fff001fee93 = t591;
    *(uint8_t*)0x7fff001fee92 = t592;
    *(uint8_t*)0x7fff001fee91 = t593;
    *(uint64_t*)0x7fff001fee90 = v6719;

    // 0x1425e04ae: mov qword ptr [rcx + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t594;
    *(uint8_t*)0x7fff001feece = t595;
    *(uint8_t*)0x7fff001feecd = t596;
    *(uint8_t*)0x7fff001feecc = t597;
    *(uint8_t*)0x7fff001feecb = t598;
    *(uint8_t*)0x7fff001feeca = t599;
    *(uint8_t*)0x7fff001feec9 = t600;
    *(uint64_t*)0x7fff001feec8 = v6754;

    // 0x1425e04ca: mov qword ptr [rcx + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t601;
    *(uint8_t*)0x7fff001fef3e = t602;
    *(uint8_t*)0x7fff001fef3d = t603;
    *(uint8_t*)0x7fff001fef3c = t604;
    *(uint8_t*)0x7fff001fef3b = t605;
    *(uint8_t*)0x7fff001fef3a = t606;
    *(uint8_t*)0x7fff001fef39 = t607;
    *(uint64_t*)0x7fff001fef38 = v6789;

    // 0x1425e04ee: mov qword ptr [rcx + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t608;
    *(uint8_t*)0x7fff001fef46 = t609;
    *(uint8_t*)0x7fff001fef45 = t610;
    *(uint8_t*)0x7fff001fef44 = t611;
    *(uint8_t*)0x7fff001fef43 = t612;
    *(uint8_t*)0x7fff001fef42 = t613;
    *(uint8_t*)0x7fff001fef41 = t614;
    *(uint64_t*)0x7fff001fef40 = v6829;

    // 0x1425e050d: mov qword ptr [rcx + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t615;
    *(uint8_t*)0x7fff001fef66 = t616;
    *(uint8_t*)0x7fff001fef65 = t617;
    *(uint8_t*)0x7fff001fef64 = t618;
    *(uint8_t*)0x7fff001fef63 = t619;
    *(uint8_t*)0x7fff001fef62 = t620;
    *(uint8_t*)0x7fff001fef61 = t621;
    *(uint64_t*)0x7fff001fef60 = v6864;

    // 0x1425e0517: mov qword ptr [rcx + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t622;
    *(uint8_t*)0x7fff001fef96 = t623;
    *(uint8_t*)0x7fff001fef95 = t624;
    *(uint8_t*)0x7fff001fef94 = t625;
    *(uint8_t*)0x7fff001fef93 = t626;
    *(uint8_t*)0x7fff001fef92 = t627;
    *(uint8_t*)0x7fff001fef91 = t628;
    *(uint64_t*)0x7fff001fef90 = v6883;

    // 0x1425e0533: mov qword ptr [rcx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t629;
    *(uint8_t*)0x7fff001fef9e = t630;
    *(uint8_t*)0x7fff001fef9d = t631;
    *(uint8_t*)0x7fff001fef9c = t632;
    *(uint8_t*)0x7fff001fef9b = t633;
    *(uint8_t*)0x7fff001fef9a = t634;
    *(uint8_t*)0x7fff001fef99 = t635;
    *(uint64_t*)0x7fff001fef98 = v6918;

    // 0x1425e0560: mov qword ptr [rcx + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v6960;

    // 0x1425e0567: mov qword ptr [rcx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6947;

    // 0x1425e0590: mov qword ptr [rcx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7026;

    // 0x1425e05ee: mov qword ptr [r12 + 0x1a0], r11
    *(uint8_t*)0x7fff001fefe7 = t636;
    *(uint8_t*)0x7fff001fefe6 = t637;
    *(uint8_t*)0x7fff001fefe5 = t638;
    *(uint8_t*)0x7fff001fefe4 = t639;
    *(uint8_t*)0x7fff001fefe3 = t640;
    *(uint8_t*)0x7fff001fefe2 = t641;
    *(uint8_t*)0x7fff001fefe1 = t642;
    *(uint64_t*)0x7fff001fefe0 = v7118;

    // 0x1425e0612: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7159;

    // 0x1423f1ae8: push rbp
    *(uint8_t*)0x7fff001fee37 = t643;
    *(uint8_t*)0x7fff001fee36 = t644;
    *(uint8_t*)0x7fff001fee35 = t645;
    *(uint8_t*)0x7fff001fee34 = t646;
    *(uint8_t*)0x7fff001fee33 = t647;
    *(uint8_t*)0x7fff001fee32 = t648;
    *(uint8_t*)0x7fff001fee31 = t649;
    *(uint64_t*)0x7fff001fee30 = v7244;

    // 0x1423f1af7: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t650;
    *(uint8_t*)0x7fff001fed96 = t651;
    *(uint8_t*)0x7fff001fed95 = t652;
    *(uint8_t*)0x7fff001fed94 = t653;
    *(uint8_t*)0x7fff001fed93 = t654;
    *(uint8_t*)0x7fff001fed92 = t655;
    *(uint8_t*)0x7fff001fed91 = t656;
    *(uint64_t*)0x7fff001fed90 = v7271;

    // 0x1423f1b1f: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdf91f2c04cd54cfe;

    // 0x1423f1b28: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7312;

    // 0x1423f1b40: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x1c38eed4229f9fc8;

    // 0x1423f1b47: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v7346;

    // 0x1423f1b55: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x1c38eed4229f9fc7;

    // 0x1423f1b5b: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1423f1b70: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v7327;

    // 0x1423f1b77: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7401;

    // 0x1423f1bb7: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t657;
    *(uint8_t*)0x7fff001fede6 = t658;
    *(uint8_t*)0x7fff001fede5 = t659;
    *(uint8_t*)0x7fff001fede4 = t660;
    *(uint8_t*)0x7fff001fede3 = t661;
    *(uint8_t*)0x7fff001fede2 = t662;
    *(uint8_t*)0x7fff001fede1 = t663;
    *(uint64_t*)0x7fff001fede0 = v7477;

    // 0x1423f1bc0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t664;
    *(uint8_t*)0x7fff001fedde = t665;
    *(uint8_t*)0x7fff001feddd = t666;
    *(uint8_t*)0x7fff001feddc = t667;
    *(uint8_t*)0x7fff001feddb = t668;
    *(uint8_t*)0x7fff001fedda = t669;
    *(uint8_t*)0x7fff001fedd9 = t670;
    *(uint64_t*)0x7fff001fedd8 = v7495;

    // 0x1423f1bc9: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t671;
    *(uint8_t*)0x7fff001fedd6 = t672;
    *(uint8_t*)0x7fff001fedd5 = t673;
    *(uint8_t*)0x7fff001fedd4 = t674;
    *(uint8_t*)0x7fff001fedd3 = t675;
    *(uint8_t*)0x7fff001fedd2 = t676;
    *(uint8_t*)0x7fff001fedd1 = t677;
    *(uint64_t*)0x7fff001fedd0 = v7508;

    // 0x1423f1bd2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t678;
    *(uint8_t*)0x7fff001fedee = t679;
    *(uint8_t*)0x7fff001feded = t680;
    *(uint8_t*)0x7fff001fedec = t681;
    *(uint8_t*)0x7fff001fedeb = t682;
    *(uint8_t*)0x7fff001fedea = t683;
    *(uint8_t*)0x7fff001fede9 = t684;
    *(uint64_t*)0x7fff001fede8 = v7521;

    // 0x1423f1bde: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t685;
    *(uint8_t*)0x7fff001fed2e = t686;
    *(uint8_t*)0x7fff001fed2d = t687;
    *(uint8_t*)0x7fff001fed2c = t688;
    *(uint8_t*)0x7fff001fed2b = t689;
    *(uint8_t*)0x7fff001fed2a = t690;
    *(uint8_t*)0x7fff001fed29 = t691;
    *(uint64_t*)0x7fff001fed28 = v7534;

    // 0x1423f1bf5: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t692;
    *(uint8_t*)0x7fff001fed1e = t693;
    *(uint8_t*)0x7fff001fed1d = t694;
    *(uint8_t*)0x7fff001fed1c = t695;
    *(uint8_t*)0x7fff001fed1b = t696;
    *(uint8_t*)0x7fff001fed1a = t697;
    *(uint8_t*)0x7fff001fed19 = t698;
    *(uint64_t*)0x7fff001fed18 = v7549;

    // 0x1423f1c04: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t699;
    *(uint8_t*)0x7fff001fed9e = t700;
    *(uint8_t*)0x7fff001fed9d = t701;
    *(uint8_t*)0x7fff001fed9c = t702;
    *(uint8_t*)0x7fff001fed9b = t703;
    *(uint8_t*)0x7fff001fed9a = t704;
    *(uint8_t*)0x7fff001fed99 = t705;
    *(uint64_t*)0x7fff001fed98 = v7562;

    // 0x1423f1c13: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t706;
    *(uint8_t*)0x7fff001fedb6 = t707;
    *(uint8_t*)0x7fff001fedb5 = t708;
    *(uint8_t*)0x7fff001fedb4 = t709;
    *(uint8_t*)0x7fff001fedb3 = t710;
    *(uint8_t*)0x7fff001fedb2 = t711;
    *(uint8_t*)0x7fff001fedb1 = t712;
    *(uint64_t*)0x7fff001fedb0 = v7575;

    // 0x1423f1c1f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t713;
    *(uint8_t*)0x7fff001fedae = t714;
    *(uint8_t*)0x7fff001fedad = t715;
    *(uint8_t*)0x7fff001fedac = t716;
    *(uint8_t*)0x7fff001fedab = t717;
    *(uint8_t*)0x7fff001fedaa = t718;
    *(uint8_t*)0x7fff001feda9 = t719;
    *(uint64_t*)0x7fff001feda8 = v7588;

    // 0x1423f1c2e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t720;
    *(uint8_t*)0x7fff001fed16 = t721;
    *(uint8_t*)0x7fff001fed15 = t722;
    *(uint8_t*)0x7fff001fed14 = t723;
    *(uint8_t*)0x7fff001fed13 = t724;
    *(uint8_t*)0x7fff001fed12 = t725;
    *(uint8_t*)0x7fff001fed11 = t726;
    *(uint64_t*)0x7fff001fed10 = v7601;

    // 0x1423f1c83: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v6990;

    // 0x1423f1d6d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7616;

    // 0x1423f1d7e: cmp r12d, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f1d8b: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f1df1: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v8168;

    // 0x1423f1e29: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v8154;

    // 0x1423f1e36: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x9a;
    *(uint8_t*)0x7fff001fed46 = 0x32;
    *(uint8_t*)0x7fff001fed45 = 0xaa;
    *(uint8_t*)0x7fff001fed44 = 0x54;
    *(uint8_t*)0x7fff001fed43 = 0x39;
    *(uint8_t*)0x7fff001fed42 = 0x2c;
    *(uint8_t*)0x7fff001fed41 = 0xae;
    *(uint64_t*)0x7fff001fed40 = v8269;

    // 0x1423f1f52: cmp r11, rax
    *(bytes<0>*)<sym> = t727;

    // 0x1423f1f5d: and eax, r10d
    *(bytes<0>*)<sym> = t728;

    // 0x1423f1f88: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t729;
    *(uint8_t*)0x7fff001feda6 = t730;
    *(uint8_t*)0x7fff001feda5 = t731;
    *(uint8_t*)0x7fff001feda4 = t732;
    *(uint8_t*)0x7fff001feda3 = t733;
    *(uint8_t*)0x7fff001feda2 = t734;
    *(uint8_t*)0x7fff001feda1 = t735;
    *(uint64_t*)0x7fff001feda0 = v8604;

    // 0x1423f1fa9: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8226;

    // 0x1423f1fd3: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t736;
    *(uint8_t*)0x7fff001fed4e = t737;
    *(uint8_t*)0x7fff001fed4d = t738;
    *(uint8_t*)0x7fff001fed4c = t739;
    *(uint8_t*)0x7fff001fed4b = t740;
    *(uint8_t*)0x7fff001fed4a = t741;
    *(uint8_t*)0x7fff001fed49 = t742;
    *(uint64_t*)0x7fff001fed48 = v8751;

    // 0x1423f201b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x14;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v8828;

    // 0x1423f207d: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t743;
    *(uint8_t*)0x7fff001fed56 = t744;
    *(uint8_t*)0x7fff001fed55 = t745;
    *(uint8_t*)0x7fff001fed54 = t746;
    *(uint8_t*)0x7fff001fed53 = t747;
    *(uint8_t*)0x7fff001fed52 = t748;
    *(uint8_t*)0x7fff001fed51 = t749;
    *(uint64_t*)0x7fff001fed50 = v8942;

    // 0x1423f215b: cmp r9, rcx
    *(bytes<0>*)<sym> = t750;

    // 0x1423f218a: and r9d, esi
    *(bytes<0>*)<sym> = t751;

    // 0x1423f218d: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t752;
    *(uint8_t*)0x7fff001fee16 = t753;
    *(uint8_t*)0x7fff001fee15 = t754;
    *(uint8_t*)0x7fff001fee14 = t755;
    *(uint8_t*)0x7fff001fee13 = t756;
    *(uint8_t*)0x7fff001fee12 = t757;
    *(uint8_t*)0x7fff001fee11 = t758;
    *(uint64_t*)0x7fff001fee10 = v9257;

    // 0x1423f219b: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t759;
    *(uint8_t*)0x7fff001fed66 = t760;
    *(uint8_t*)0x7fff001fed65 = t761;
    *(uint8_t*)0x7fff001fed64 = t762;
    *(uint8_t*)0x7fff001fed63 = t763;
    *(uint8_t*)0x7fff001fed62 = t764;
    *(uint8_t*)0x7fff001fed61 = t765;
    *(uint64_t*)0x7fff001fed60 = v9286;

    // 0x1423f2256: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t766;
    *(uint8_t*)0x7fff001fed7e = t767;
    *(uint8_t*)0x7fff001fed7d = t768;
    *(uint8_t*)0x7fff001fed7c = t769;
    *(uint8_t*)0x7fff001fed7b = t770;
    *(uint8_t*)0x7fff001fed7a = t771;
    *(uint8_t*)0x7fff001fed79 = t772;
    *(uint64_t*)0x7fff001fed78 = v9491;

    // 0x1423f2274: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t773;
    *(uint8_t*)0x7fff001fed76 = t774;
    *(uint8_t*)0x7fff001fed75 = t775;
    *(uint8_t*)0x7fff001fed74 = t776;
    *(uint8_t*)0x7fff001fed73 = t777;
    *(uint8_t*)0x7fff001fed72 = t778;
    *(uint8_t*)0x7fff001fed71 = t779;
    *(uint64_t*)0x7fff001fed70 = v9531;

    // 0x1423f2291: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9568;

    // 0x1423f22e9: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t780;
    *(uint8_t*)0x7fff001fed86 = t781;
    *(uint8_t*)0x7fff001fed85 = t782;
    *(uint8_t*)0x7fff001fed84 = t783;
    *(uint8_t*)0x7fff001fed83 = t784;
    *(uint8_t*)0x7fff001fed82 = t785;
    *(uint8_t*)0x7fff001fed81 = t786;
    *(uint64_t*)0x7fff001fed80 = v9674;

    // 0x1423f231b: movzx ecx, dl
    *(bytes<0>*)<sym> = t787;
    *(bytes<0>*)<sym> = t788;

    // 0x1423f231e: and edi, ecx
    *(bytes<0>*)<sym> = t789;

    // 0x1423f2320: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t790;
    *(uint8_t*)0x7fff001fedc6 = t791;
    *(uint8_t*)0x7fff001fedc5 = t792;
    *(uint8_t*)0x7fff001fedc4 = t793;
    *(uint8_t*)0x7fff001fedc3 = t794;
    *(uint8_t*)0x7fff001fedc2 = t795;
    *(uint8_t*)0x7fff001fedc1 = t796;
    *(uint64_t*)0x7fff001fedc0 = v9741;

    // 0x1423f232e: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t797;
    *(uint8_t*)0x7fff001fed6e = t798;
    *(uint8_t*)0x7fff001fed6d = t799;
    *(uint8_t*)0x7fff001fed6c = t800;
    *(uint8_t*)0x7fff001fed6b = t801;
    *(uint8_t*)0x7fff001fed6a = t802;
    *(uint8_t*)0x7fff001fed69 = t803;
    *(uint64_t*)0x7fff001fed68 = v9770;

    // 0x1423f2338: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t804;
    *(uint8_t*)0x7fff001fee26 = t805;
    *(uint8_t*)0x7fff001fee25 = t806;
    *(uint8_t*)0x7fff001fee24 = t807;
    *(uint8_t*)0x7fff001fee23 = t808;
    *(uint8_t*)0x7fff001fee22 = t809;
    *(uint8_t*)0x7fff001fee21 = t810;
    *(uint64_t*)0x7fff001fee20 = v9370;

    // 0x1423f233f: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t811;
    *(uint8_t*)0x7fff001fee06 = t812;
    *(uint8_t*)0x7fff001fee05 = t813;
    *(uint8_t*)0x7fff001fee04 = t814;
    *(uint8_t*)0x7fff001fee03 = t815;
    *(uint8_t*)0x7fff001fee02 = t816;
    *(uint8_t*)0x7fff001fee01 = t817;
    *(uint64_t*)0x7fff001fee00 = v9585;

    // 0x1423f2360: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9851;

    // 0x1423f2368: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t818;
    *(uint8_t*)0x7fff001fedfe = t819;
    *(uint8_t*)0x7fff001fedfd = t820;
    *(uint8_t*)0x7fff001fedfc = t821;
    *(uint8_t*)0x7fff001fedfb = t822;
    *(uint8_t*)0x7fff001fedfa = t823;
    *(uint8_t*)0x7fff001fedf9 = t824;
    *(uint64_t*)0x7fff001fedf8 = v9864;

    // 0x1423f248e: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10200;

    // 0x1423f251f: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10279;

    // 0x1423f2537: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t825;
    *(uint8_t*)0x7fff001fee26 = t826;
    *(uint8_t*)0x7fff001fee25 = t827;
    *(uint8_t*)0x7fff001fee24 = t828;
    *(uint8_t*)0x7fff001fee23 = t829;
    *(uint8_t*)0x7fff001fee22 = t830;
    *(uint8_t*)0x7fff001fee21 = t831;
    *(uint64_t*)0x7fff001fee20 = v10419;

    // 0x1423f2551: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t832;
    *(uint8_t*)0x7fff001fedee = t833;
    *(uint8_t*)0x7fff001feded = t834;
    *(uint8_t*)0x7fff001fedec = t835;
    *(uint8_t*)0x7fff001fedeb = t836;
    *(uint8_t*)0x7fff001fedea = t837;
    *(uint8_t*)0x7fff001fede9 = t838;
    *(uint64_t*)0x7fff001fede8 = v10452;

    // 0x1423f2583: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10546;

    // 0x1423f2599: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t839;
    *(uint8_t*)0x7fff001fede6 = t840;
    *(uint8_t*)0x7fff001fede5 = t841;
    *(uint8_t*)0x7fff001fede4 = t842;
    *(uint8_t*)0x7fff001fede3 = t794;
    *(uint8_t*)0x7fff001fede2 = t795;
    *(uint8_t*)0x7fff001fede1 = t796;
    *(uint64_t*)0x7fff001fede0 = v10573;

    // 0x1423f25a0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t843;
    *(uint8_t*)0x7fff001fedde = t844;
    *(uint8_t*)0x7fff001feddd = t845;
    *(uint8_t*)0x7fff001feddc = t846;
    *(uint8_t*)0x7fff001feddb = t847;
    *(uint8_t*)0x7fff001fedda = t848;
    *(uint8_t*)0x7fff001fedd9 = t849;
    *(uint64_t*)0x7fff001fedd8 = v10597;

    // 0x1423f25b8: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10635;

    // 0x1423f25c2: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t850;
    *(uint8_t*)0x7fff001fee06 = t851;
    *(uint8_t*)0x7fff001fee05 = t852;
    *(uint8_t*)0x7fff001fee04 = t853;
    *(uint8_t*)0x7fff001fee03 = t794;
    *(uint8_t*)0x7fff001fee02 = t795;
    *(uint8_t*)0x7fff001fee01 = t796;
    *(uint64_t*)0x7fff001fee00 = v10655;

    // 0x1423f25cd: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t854;
    *(uint8_t*)0x7fff001fedd6 = t855;
    *(uint8_t*)0x7fff001fedd5 = t856;
    *(uint8_t*)0x7fff001fedd4 = t857;
    *(uint8_t*)0x7fff001fedd3 = t858;
    *(uint8_t*)0x7fff001fedd2 = t859;
    *(uint8_t*)0x7fff001fedd1 = t860;
    *(uint64_t*)0x7fff001fedd0 = v10677;

    // 0x1423f25db: or eax, r12d
    *(bytes<0>*)<sym> = t861;

    // 0x1423f25de: lea r8d, [r11 + r12]
    *(bytes<0>*)<sym> = t861;

    // 0x1423f25e8: mov edi, r12d
    *(bytes<0>*)<sym> = t861;

    // 0x1423f25f0: and edi, esi
    *(bytes<0>*)<sym> = t862;

    // 0x1423f25f2: and edx, esi
    *(bytes<0>*)<sym> = t863;

    // 0x1423f25fe: mov r10d, eax
    *(bytes<0>*)<sym> = t864;

    // 0x1423f2601: and r10d, esi
    *(bytes<0>*)<sym> = t865;

    // 0x1423f2611: lea r9d, [rbx + rax]
    *(bytes<0>*)<sym> = t864;

    // 0x1423f2615: or eax, ebx
    *(bytes<0>*)<sym> = t864;

    // 0x1423f2619: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f2621: cmp r8d, edx
    *(bytes<0>*)<sym> = t866;

    // 0x1423f262e: and edx, r14d
    *(bytes<0>*)<sym> = t867;

    // 0x1423f2634: sub r9d, edi
    *(bytes<0>*)<sym> = t868;

    // 0x1423f2637: and r14d, r9d
    *(bytes<0>*)<sym> = t869;

    // 0x1423f264c: or r9d, r12d
    *(bytes<0>*)<sym> = t870;

    // 0x1423f2651: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f265c: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f266e: cmp r14d, edx
    *(bytes<0>*)<sym> = t871;

    // 0x1423f26a1: mov qword ptr [rdx + rsi], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10988;

    // 0x1423f26a5: add eax, edi
    *(bytes<0>*)<sym> = t872;

    // 0x1423f26a7: neg eax
    *(bytes<0>*)<sym> = t873;

    // 0x1423f26ab: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t874;

    // 0x1423f26b3: and edx, edi
    *(bytes<0>*)<sym> = t875;

    // 0x1423f26b5: or edx, ecx
    *(bytes<0>*)<sym> = t876;

    // 0x1423f26b7: add edx, r9d
    *(bytes<0>*)<sym> = t877;

    // 0x1423f26ba: add r11d, r12d
    *(bytes<0>*)<sym> = t870;

    // 0x1423f26c0: sub r11d, edx
    *(bytes<0>*)<sym> = t878;

    // 0x1423f2717: mov qword ptr [rdi], r14
    *(uint8_t*)0x7fff001fee47 = t879;
    *(uint8_t*)0x7fff001fee46 = t880;
    *(uint8_t*)0x7fff001fee45 = t881;
    *(uint8_t*)0x7fff001fee44 = t882;
    *(uint8_t*)0x7fff001fee43 = t883;
    *(uint8_t*)0x7fff001fee42 = t884;
    *(uint8_t*)0x7fff001fee41 = t885;
    *(uint64_t*)0x7fff001fee40 = v11161;

    // 0x1423f271e: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t886;
    *(uint8_t*)0x7fff001fee4e = t887;
    *(uint8_t*)0x7fff001fee4d = t888;
    *(uint8_t*)0x7fff001fee4c = t889;
    *(uint8_t*)0x7fff001fee4b = t890;
    *(uint8_t*)0x7fff001fee4a = t891;
    *(uint8_t*)0x7fff001fee49 = t892;
    *(uint64_t*)0x7fff001fee48 = v11174;

    // 0x1423f2726: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t893;
    *(uint8_t*)0x7fff001fee76 = t894;
    *(uint8_t*)0x7fff001fee75 = t895;
    *(uint8_t*)0x7fff001fee74 = t896;
    *(uint8_t*)0x7fff001fee73 = t897;
    *(uint8_t*)0x7fff001fee72 = t898;
    *(uint8_t*)0x7fff001fee71 = t899;
    *(uint64_t*)0x7fff001fee70 = v11187;

    // 0x1423f272a: mov qword ptr [rdi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t900;
    *(uint8_t*)0x7fff001fef2e = t901;
    *(uint8_t*)0x7fff001fef2d = t902;
    *(uint8_t*)0x7fff001fef2c = t903;
    *(uint8_t*)0x7fff001fef2b = t904;
    *(uint8_t*)0x7fff001fef2a = t905;
    *(uint8_t*)0x7fff001fef29 = t906;
    *(uint64_t*)0x7fff001fef28 = v11123;

    // 0x1423f274e: movzx eax, r8b
    *(bytes<0>*)<sym> = t907;
    *(bytes<0>*)<sym> = t908;

    // 0x1423f2755: and ecx, eax
    *(bytes<0>*)<sym> = t909;

    // 0x1423f2765: mov qword ptr [rdi + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t910;
    *(uint8_t*)0x7fff001fef96 = t911;
    *(uint8_t*)0x7fff001fef95 = t912;
    *(uint8_t*)0x7fff001fef94 = t913;
    *(uint8_t*)0x7fff001fef93 = t914;
    *(uint8_t*)0x7fff001fef92 = t915;
    *(uint8_t*)0x7fff001fef91 = t916;
    *(uint64_t*)0x7fff001fef90 = v11271;

    // 0x1423f27a7: mov qword ptr [rdi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t917;
    *(uint8_t*)0x7fff001fefb6 = t918;
    *(uint8_t*)0x7fff001fefb5 = t919;
    *(uint8_t*)0x7fff001fefb4 = t920;
    *(uint8_t*)0x7fff001fefb3 = t921;
    *(uint8_t*)0x7fff001fefb2 = t922;
    *(uint8_t*)0x7fff001fefb1 = t923;
    *(uint64_t*)0x7fff001fefb0 = v11366;

    // 0x1423f285b: mov qword ptr [rdi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t924;
    *(uint8_t*)0x7fff001fefde = t925;
    *(uint8_t*)0x7fff001fefdd = t926;
    *(uint8_t*)0x7fff001fefdc = t927;
    *(uint8_t*)0x7fff001fefdb = t928;
    *(uint8_t*)0x7fff001fefda = t929;
    *(uint8_t*)0x7fff001fefd9 = t930;
    *(uint64_t*)0x7fff001fefd8 = v11565;

    // 0x140433c01: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x3c;
    *(uint64_t*)0x7fff001fee38 = 0x140433c06;

    // 0x140433c0e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x3c;
    *(uint64_t*)0x7fff001feff8 = 0x140433c12;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t931;
    *(uint8_t*)0x7fff001feff6 = t932;
    *(uint8_t*)0x7fff001feff5 = t933;
    *(uint8_t*)0x7fff001feff4 = t934;
    *(uint8_t*)0x7fff001feff3 = t935;
    *(uint8_t*)0x7fff001feff2 = t936;
    *(uint8_t*)0x7fff001feff1 = t937;
    *(uint64_t*)0x7fff001feff0 = v11783;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t938;
    *(uint8_t*)0x7fff001fefee = t939;
    *(uint8_t*)0x7fff001fefed = t940;
    *(uint8_t*)0x7fff001fefec = t941;
    *(uint8_t*)0x7fff001fefeb = t942;
    *(uint8_t*)0x7fff001fefea = t943;
    *(uint8_t*)0x7fff001fefe9 = t944;
    *(uint64_t*)0x7fff001fefe8 = v11791;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t945;
    *(uint8_t*)0x7fff001fefe6 = t946;
    *(uint8_t*)0x7fff001fefe5 = t947;
    *(uint8_t*)0x7fff001fefe4 = t948;
    *(uint8_t*)0x7fff001fefe3 = t949;
    *(uint8_t*)0x7fff001fefe2 = t950;
    *(uint8_t*)0x7fff001fefe1 = t951;
    *(uint64_t*)0x7fff001fefe0 = v11823;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t952;
    *(uint8_t*)0x7fff001fefde = t953;
    *(uint8_t*)0x7fff001fefdd = t954;
    *(uint8_t*)0x7fff001fefdc = t955;
    *(uint8_t*)0x7fff001fefdb = t956;
    *(uint8_t*)0x7fff001fefda = t957;
    *(uint8_t*)0x7fff001fefd9 = t958;
    *(uint64_t*)0x7fff001fefd8 = v11821;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;
```
