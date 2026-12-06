# Devirtualized pseudocode — chain bdll_1803badea

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803badea` |
| seed | `0xa6238b991730e4a7` |
| insns_emulated | `4000` |
| expected_insns | `1652` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe71188f70db85c78` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1497 |
| raw mem_writes | 6663 |
| stmts after lifting | 3756 |
| constant-only writes before fold | 1835 |
| constant-only writes after fold  | 1835 |
| byte-stores coalesced | 225 |
| stmts killed by DCE | 1329 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.84 |

## Final register state (meta.final_regs)

```
   rax = 0xa61ea6622c72d9dd
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feef0
   rip = 0xe71188f70db85c7a
```

## CSE common sub-expressions

```
    t1 = (v3374 - v3119)
    t2 = (v3386 - v3367)
    t3 = (v3396 + v3388)
    t4 = (v3367 + v3376)
    t5 = (v3410 + v3406)
    t6 = (v3378 - v3443)
    t7 = (v3458 + v3450)
    t8 = (v3443 + v3376)
    t9 = (v3472 + v3468)
   t10 = (v3173 + v3533)
   t11 = (v3175 + v3533)
   t12 = (v4344 ^ v4340)
   t13 = (v4346 * v4340)
   t14 = (v4357 >> 0x3c)
   t15 = (v4366 >> 0x20)
   t16 = (v4368 >> (zext<64>(extract<7:0>(v4359)) & 0x3f))
   t17 = (v4375 ^ v4353)
   t18 = (v4391 ^ v4389)
   t19 = (v4393 * v4389)
   t20 = (v4404 >> 0x3c)
   t21 = (v4413 >> 0x20)
   t22 = (v4415 >> (zext<64>(extract<7:0>(v4406)) & 0x3f))
   t23 = (v4382 * v4340)
   t24 = (v4422 ^ v4400)
   t25 = (v4433 * v4389)
   t26 = (v4429 ^ v4440)
   t27 = (v4453 ^ v4451)
   t28 = (v4455 * v4451)
   t29 = (v4466 >> 0x3c)
   t30 = (v4475 >> 0x20)
   t31 = (v4477 >> (zext<64>(extract<7:0>(v4468)) & 0x3f))
   t32 = (v4491 ^ v4444)
   t33 = (v4484 ^ v4462)
   t34 = (v4500 * v4451)
   t35 = (v4507 ^ v4440)
   t36 = (v4518 ^ v4511)
   t37 = (v4520 | v4493)
   t38 = (v4536 ^ v4534)
   t39 = (v4538 * v4534)
   t40 = (v4549 >> 0x3c)
   t41 = (v4558 >> 0x20)
   t42 = (v4560 >> (zext<64>(extract<7:0>(v4551)) & 0x3f))
   t43 = (v4567 ^ v4545)
   t44 = (v4574 * v4534)
   t45 = (v4581 ^ v4440)
   t46 = (v4592 ^ v4585)
   t47 = (v4594 | v4527)
   t48 = concat(0x0, ((v4653 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4659)
   t50 = (v4682 ^ v4680)
   t51 = (v4684 * v4680)
   t52 = (v4695 >> 0x3c)
   t53 = (v4704 >> 0x20)
   t54 = (v4706 >> (zext<64>(extract<7:0>(v4697)) & 0x3f))
   t55 = (v4713 ^ v4691)
   t56 = (v4720 * v4680)
   t57 = (v4727 ^ v4440)
   t58 = (v4757 - v4749)
   t59 = (v4767 + v4759)
   t60 = (v4769 * v4667)
   t61 = (v4781 + v4749)
   t62 = concat(extract<63:8>(v4731), 0x0)
   t63 = (v4921 - v4833)
   t64 = (v5222 - v4931)
   t65 = (v5271 + v5263)
   t66 = (v5285 ^ v5281)
   t67 = (v5287 * v5281)
   t68 = (v5298 >> 0x3c)
   t69 = (v5307 >> 0x20)
   t70 = (v5309 >> (zext<64>(extract<7:0>(v5300)) & 0x3f))
   t71 = (v5316 ^ v5294)
   t72 = (v5332 ^ v5330)
   t73 = (v5334 * v5330)
   t74 = (v5345 >> 0x3c)
   t75 = (v5354 >> 0x20)
   t76 = (v5356 >> (zext<64>(extract<7:0>(v5347)) & 0x3f))
   t77 = (v5323 * v5281)
   t78 = (v5363 ^ v5341)
   t79 = (v5374 * v5330)
   t80 = (v5430 - v5422)
   t81 = (v5370 ^ v5381)
   t82 = concat(0x72e5e65bd70638, ((v5472 == 1) ? 0x1 : 0x0))
   t83 = (v5499 ^ v5497)
   t84 = (v5501 * v5497)
   t85 = (v5512 >> 0x3c)
   t86 = (v5521 >> 0x20)
   t87 = (v5523 >> (zext<64>(extract<7:0>(v5514)) & 0x3f))
   t88 = (v5530 ^ v5508)
   t89 = (v5554 * v5497)
   t90 = (v5561 ^ v5381)
   t91 = concat(0x0, ((v5587 == 1) ? 0x1 : 0x0))
   t92 = (v5604 ^ v5602)
   t93 = (v5606 * v5602)
   t94 = (v5617 >> 0x3c)
   t95 = (v5626 >> 0x20)
   t96 = (v5628 >> (zext<64>(extract<7:0>(v5619)) & 0x3f))
   t97 = (v5635 ^ v5613)
   t98 = (v5659 * v5602)
   t99 = concat(0x72e5e65bd70638, (((v5472 == 1) ? 0x1 : 0x0) & ((v5587 == 1) ? 0x1 : 0x0)))
  t100 = (v5666 ^ v5381)
  t101 = concat(0x0, ((v5706 == 1) ? 0x1 : 0x0))
  t102 = (v5283 ^ v5710)
  t103 = (v5712 * v5710)
  t104 = (v5723 >> 0x3c)
  t105 = (v5732 >> 0x20)
  t106 = (v5734 >> (zext<64>(extract<7:0>(v5725)) & 0x3f))
  t107 = (v5741 ^ v5719)
  t108 = (v5748 * v5710)
  t109 = (v5755 ^ v5381)
  t110 = (v5759 - v4931)
  t111 = (v5798 + v5790)
  t112 = (v5422 + v3041)
  t113 = (v5824 + v5816)
  t114 = (v5903 - v5889)
  t115 = (v5967 + v5889)
  t116 = (v6251 | v4660)
  t117 = (v6278 * v6280)
  t118 = (v6335 - v6282)
  t119 = (v6377 - v6282)
  t120 = (v6282 + v6363)
  t121 = (v6473 - v6475)
  t122 = (v6485 * v6477)
  t123 = (v6466 - v6475)
  t124 = (v6475 + v6487)
  t125 = (v6491 - v6487)
  t126 = (v6477 - v6487)
  t127 = (v6573 * v3571)
  t128 = (v6586 - v6582)
  t129 = (v6582 + v6363)
  t130 = (v6627 - v6629)
  t131 = (v6639 + v6629)
  t132 = concat(0x0, (((v5706 == 1) ? 0x1 : 0x0) & ((v5472 == 1) ? 0x1 : 0x0)))
  t133 = (v6969 + v4731)
  t134 = (v6971 * v4660)
  t135 = (v6997 + v6979)
  t136 = (v7034 * v6253)
  t137 = -(v7042)
  t138 = (v7054 + v7046)
  t139 = (v7068 + v7074)
  t140 = (v7102 + v7094)
  t141 = (v7116 + v7042)
  t142 = (v7156 + v7148)
  t143 = (v7158 + v5847)
  t144 = zext<?>(v7219)
  t145 = zext<?>(v7334)
  t146 = zext<?>(v7487)
  t147 = zext<?>(v7526)
  t148 = zext<?>(v7603)
  t149 = zext<?>(v7642)
  t150 = zext<?>(v7681)
  t151 = zext<?>(v7796)
  t152 = zext<?>(v7911)
  t153 = zext<?>(v7950)
  t154 = zext<?>(v8103)
  t155 = (v8239 + v8237)
  t156 = (v8260 + v8237)
  t157 = (v8241 + 0x17fffb669)
  t158 = (v8289 + v8281)
  t159 = (v8368 ^ v8366)
  t160 = concat(0x0, (((~(v8388) & ~(v8392)) == 1) ? 0x1 : 0x0))
  t161 = (v8408 - v8370)
  t162 = (v8418 + v8410)
  t163 = (v8420 * v8394)
  t164 = (v8370 + v8396)
  t165 = (v8445 + v8441)
  t166 = (v8554 ^ v8366)
  t167 = (v8563 - v8556)
  t168 = (v8573 + v8565)
  t169 = (v8575 * v8394)
  t170 = (v8556 + v8396)
  t171 = (v8587 + v8583)
  t172 = (v8616 ^ v8366)
  t173 = (v8625 - v8618)
  t174 = (v8635 + v8627)
  t175 = (v8637 * v8394)
  t176 = (v8618 + v8396)
  t177 = (v8649 + v8645)
  t178 = (v8678 ^ v8366)
  t179 = (v8687 - v8680)
  t180 = (v8697 + v8689)
  t181 = (v8699 * v8394)
  t182 = (v8680 + v8396)
  t183 = (v8711 + v8707)
  t184 = (v8740 ^ v8366)
  t185 = (v8749 - v8742)
  t186 = (v8759 + v8751)
  t187 = (v8761 * v8394)
  t188 = (v8742 + v8396)
  t189 = (v8773 + v8769)
  t190 = (v8802 ^ v8366)
  t191 = (v8811 - v8804)
  t192 = (v8821 + v8813)
  t193 = (v8823 * v8394)
  t194 = (v8804 + v8396)
  t195 = (v8835 + v8831)
  t196 = (v8875 ^ v8366)
  t197 = (v8884 + v8877)
  t198 = (v8905 ^ v8366)
  t199 = (v8907 + v8353)
  t200 = (v8924 - v8914)
  t201 = (v8934 + v8926)
  t202 = (v8936 * v8394)
  t203 = (v8944 + v8914)
  t204 = (v8967 ^ v8366)
  t205 = (v8976 - v8969)
  t206 = (v8969 + v8396)
  t207 = (v8400 + v8978)
  t208 = (v9016 * v8394)
  t209 = (v9028 + v8997)
  t210 = (v9049 - v8922)
  t211 = concat(0x0, (((~(v9070) & ~(v9074)) == 1) ? 0x1 : 0x0))
  t212 = (v9082 ^ v9080)
  t213 = (v9084 * v9080)
  t214 = (v9095 >> 0x3c)
  t215 = (v9104 >> 0x20)
  t216 = (v9106 >> (zext<64>(extract<7:0>(v9097)) & 0x3f))
  t217 = (v9122 ^ v9120)
  t218 = (v9124 * v9120)
  t219 = (v9135 >> 0x3c)
  t220 = (v9144 >> 0x20)
  t221 = (v9146 >> (zext<64>(extract<7:0>(v9137)) & 0x3f))
  t222 = (v9113 ^ v9091)
  t223 = (v9160 * v9080)
  t224 = (v9153 ^ v9131)
  t225 = (v9171 * v9120)
  t226 = (v9184 ^ v9182)
  t227 = (v9186 * v9182)
  t228 = (v9197 >> 0x3c)
  t229 = (v9206 >> 0x20)
  t230 = (v9208 >> (zext<64>(extract<7:0>(v9199)) & 0x3f))
  t231 = (v9215 ^ v9193)
  t232 = (v9222 * v9182)
  t233 = (v9229 ^ v9167)
  t234 = (v9242 ^ v9240)
  t235 = (v9244 * v9240)
  t236 = (v9255 >> 0x3c)
  t237 = (v9264 >> 0x20)
  t238 = (v9266 >> (zext<64>(extract<7:0>(v9257)) & 0x3f))
  t239 = (v9280 ^ v9233)
  t240 = (v9273 ^ v9251)
  t241 = (v9289 * v9240)
  t242 = (v9296 ^ v9167)
  t243 = (v9307 ^ v9300)
  t244 = (v9051 * v9078)
  t245 = (v9178 ^ v9167)
  t246 = (v9349 + v9331)
  t247 = (v9309 | v9282)
  t248 = concat(0x0, ((v9371 == 1) ? 0x1 : 0x0))
  t249 = (v8351 ^ v9375)
  t250 = (v9377 * v9375)
  t251 = (v9388 >> 0x3c)
  t252 = (v9397 >> 0x20)
  t253 = (v9399 >> (zext<64>(extract<7:0>(v9390)) & 0x3f))
  t254 = (v9406 ^ v9384)
  t255 = (v9413 * v9375)
  t256 = (v9420 ^ v9167)
  t257 = concat(0x0, ((v9439 == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v9445)
  t259 = (v9351 * v9453)
  t260 = zext<?>(v9674)
  t261 = zext<?>(v9677)
  t262 = (v9696 - v9657)
  t263 = (v9698 * v9678)
  t264 = concat(extract<63:8>(v9678), 0x0)
  t265 = (v9706 + v9657)
  t266 = (v9878 - v9885)
  t267 = (v9901 + v9893)
  t268 = (v9919 ^ v9915)
  t269 = (v9921 * v9915)
  t270 = (v9932 >> 0x3c)
  t271 = (v9941 >> 0x20)
  t272 = (v9943 >> (zext<64>(extract<7:0>(v9934)) & 0x3f))
  t273 = (v9957 - v9885)
  t274 = (v9950 ^ v9928)
  t275 = (v9975 * v9915)
  t276 = (v9988 ^ v9986)
  t277 = (v9990 * v9986)
  t278 = (v10001 >> 0x3c)
  t279 = (v10010 >> 0x20)
  t280 = (v10012 >> (zext<64>(extract<7:0>(v10003)) & 0x3f))
  t281 = (v10019 ^ v9997)
  t282 = (v10026 * v9986)
  t283 = (v9982 ^ v10033)
  t284 = (v10046 ^ v10044)
  t285 = (v10048 * v10044)
  t286 = (v10059 >> 0x3c)
  t287 = (v10068 >> 0x20)
  t288 = (v10070 >> (zext<64>(extract<7:0>(v10061)) & 0x3f))
  t289 = (v10084 ^ v10037)
  t290 = (v10077 ^ v10055)
  t291 = (v10093 * v10044)
  t292 = (v10100 ^ v10033)
  t293 = (v10111 ^ v10104)
  t294 = (v10113 | v10086)
  t295 = (v10129 ^ v10127)
  t296 = (v10131 * v10127)
  t297 = (v10142 >> 0x3c)
  t298 = (v10151 >> 0x20)
  t299 = (v10153 >> (zext<64>(extract<7:0>(v10144)) & 0x3f))
  t300 = (v10160 ^ v10138)
  t301 = (v10167 * v10127)
  t302 = (v10174 ^ v10033)
  t303 = (v10185 ^ v10178)
  t304 = zext<?>(v10194)
  t305 = concat(extract<63:8>(v10195), ((((~(v9070) & ~(v9074)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9661)))
  t306 = zext<?>(v10205)
  t307 = (v9967 * v10206)
  t308 = (v10187 | v10120)
  t309 = concat(0x0, ((v10228 == 1) ? 0x1 : 0x0))
  t310 = zext<?>(v10234)
  t311 = (v10244 ^ v10242)
  t312 = (v10246 * v10242)
  t313 = (v10257 >> 0x3c)
  t314 = (v10266 >> 0x20)
  t315 = (v10268 >> (zext<64>(extract<7:0>(v10259)) & 0x3f))
  t316 = (v10275 ^ v10253)
  t317 = (v10282 * v10242)
  t318 = (v10289 ^ v10033)
  t319 = (v10300 - v9885)
  t320 = (v10310 - v10219)
  t321 = (v10326 + v10318)
  t322 = (v9885 + v8325)
  t323 = (v10344 + v10219)
  t324 = (v10328 * v10235)
  t325 = (v10352 + v10360)
  t326 = (v10396 >> 0x28)
  t327 = (v10394 + v10405)
  t328 = (v10407 & v10409)
  t329 = zext<?>(v10426)
  t330 = (v10427 << 0x28)
  t331 = (v10452 | v10411)
  t332 = (v10479 & v10475)
  t333 = (v10481 + v10481)
  t334 = (v10475 + v10477)
  t335 = (v10496 - v10488)
  t336 = (v10514 & v10409)
  t337 = (v10504 & v10409)
  t338 = (v10506 & v10409)
  t339 = (v10537 - v10459)
  t340 = (v10235 | v10206)
  t341 = (v10565 | v10468)
  t342 = (v10574 * v10539)
  t343 = (v10576 + v10459)
  t344 = (v10599 >> 0x28)
  t345 = (v10608 >> 0x27)
  t346 = zext<?>(v10617)
  t347 = concat(0x0, (((~(v10634) & ~(v10638)) == 1) ? 0x1 : 0x0))
  t348 = zext<?>(v10642)
  t349 = zext<?>(v10658)
  t350 = zext<?>(v10684)
  t351 = zext<?>(v10693)
  t352 = (v10694 << 0x28)
  t353 = (v10702 | v10530)
  t354 = (v10716 - v10709)
  t355 = (v10726 * v10728)
  t356 = (v10734 ^ v9076)
  t357 = (v10743 + v10736)
  t358 = (v10745 ^ v10753)
  t359 = (v10762 - v10709)
  t360 = (v10709 + v10730)
  t361 = (v10764 - v10730)
  t362 = (v10718 - v10730)
  t363 = (v10780 * v10468)
  t364 = (v10772 + v10796)
  t365 = (v10788 - v10796)
  t366 = (v10808 * v10558)
  t367 = (v10816 + v10800)
  t368 = (v10828 - v10830)
  t369 = (v10832 * v10567)
  t370 = (v10840 + v10830)
  t371 = (v10852 - v10459)
  t372 = (v10862 * v10728)
  t373 = (v10459 + v10864)
  t374 = (v10876 - v10864)
  t375 = (v10854 - v10864)
  t376 = (v10878 * v10468)
  t377 = (v10868 + v10894)
  t378 = (v10886 - v10894)
  t379 = (v10906 * v10558)
  t380 = (v10914 + v10898)
  t381 = (v10755 - v10477)
  t382 = (v10753 - v10477)
  t383 = (v10926 * v10468)
  t384 = (v10934 - v10942)
  t385 = (v10957 * v10558)
  t386 = (v10965 + v10942)
  t387 = (v10969 + v10477)
  t388 = (v10736 - v8997)
  t389 = (v11004 + v10996)
  t390 = (v11006 * v10468)
  t391 = (0x3534b + (v11139 + v11141))
  t392 = (v11241 - v8396)
  t393 = (v11243 - v11014)
  t394 = (v11234 + v11258)
  t395 = (v11014 + v9030)
  t396 = (v11274 * v11298)
  t397 = (v11282 - v11300)
  t398 = (v11290 + v11300)
  t399 = (v11304 * v11320)
  t400 = (v11312 + v11322)
  t401 = (v11345 ^ v9076)
  t402 = (v11354 + v11347)
  t403 = (v11366 - v11364)
  t404 = (v11368 - v11376)
  t405 = (v11356 + v11378)
  t406 = (v11386 * v11298)
  t407 = (v10293 - v11376)
  t408 = (v11398 - v11394)
  t409 = (v11414 + v11406)
  t410 = (v11376 + v11364)
  t411 = (v11424 + v11394)
  t412 = (v11440 + v11432)
  t413 = (v11416 * v11320)
  t414 = (v11442 + v11450)
  t415 = (v11475 + v11473)
  t416 = (v11485 + v11477)
  t417 = (v11139 * v11506)
  t418 = (v11512 * v11506)
  t419 = (v11518 + v11514)
  t420 = (v11520 * v10468)
  t421 = (v11514 - v11528)
  t422 = (v11540 + v11532)
  t423 = (v11542 * v11298)
  t424 = (v11532 - v11550)
  t425 = (v11562 + v11554)
  t426 = (v11564 * v11320)
  t427 = (v11508 + v11473)
  t428 = (v11576 + v11528)
  t429 = (v11584 + v11550)
  t430 = (v11592 + v11572)
  t431 = (v11608 + v11600)
  t432 = (v11610 + v11143)
  t433 = (v11802 * v11800)
  t434 = (v11808 >> 0x20)
  t435 = (v11817 >> 0x3c)
  t436 = (v11810 >> (zext<64>(extract<7:0>(v11819)) & 0x3f))
  t437 = (v11826 ^ v11804)
  t438 = (v11835 * v11800)
  t439 = (v11842 ^ v11798)
  t440 = (v11853 * v11846)
  t441 = -(v11855)
  t442 = (v11871 * v11846)
  t443 = -(v11873)
  t444 = (v11889 * v11846)
  t445 = -(v11891)
  t446 = (v11907 * v11846)
  t447 = (v11913 ^ v11798)
  t448 = (v11915 ^ v11909)
  t449 = (v11929 * v11846)
  t450 = (v11935 - v11931)
  t451 = extract<63:56>(v2059)
  t452 = extract<55:48>(v2059)
  t453 = extract<47:40>(v2059)
  t454 = extract<39:32>(v2059)
  t455 = extract<31:24>(v2059)
  t456 = extract<23:16>(v2059)
  t457 = extract<15:8>(v2059)
  t458 = extract<63:56>(v2050)
  t459 = extract<55:48>(v2050)
  t460 = extract<47:40>(v2050)
  t461 = extract<39:32>(v2050)
  t462 = extract<31:24>(v2050)
  t463 = extract<23:16>(v2050)
  t464 = extract<15:8>(v2050)
  t465 = extract<63:56>(v2056)
  t466 = extract<55:48>(v2056)
  t467 = extract<47:40>(v2056)
  t468 = extract<39:32>(v2056)
  t469 = extract<31:24>(v2056)
  t470 = extract<23:16>(v2056)
  t471 = extract<15:8>(v2056)
  t472 = extract<63:56>(v2048)
  t473 = extract<55:48>(v2048)
  t474 = extract<47:40>(v2048)
  t475 = extract<39:32>(v2048)
  t476 = extract<31:24>(v2048)
  t477 = extract<23:16>(v2048)
  t478 = extract<15:8>(v2048)
  t479 = extract<63:56>(v2049)
  t480 = extract<55:48>(v2049)
  t481 = extract<47:40>(v2049)
  t482 = extract<39:32>(v2049)
  t483 = extract<31:24>(v2049)
  t484 = extract<23:16>(v2049)
  t485 = extract<15:8>(v2049)
  t486 = extract<63:56>(v2055)
  t487 = extract<55:48>(v2055)
  t488 = extract<47:40>(v2055)
  t489 = extract<39:32>(v2055)
  t490 = extract<31:24>(v2055)
  t491 = extract<23:16>(v2055)
  t492 = extract<15:8>(v2055)
  t493 = extract<63:56>(v2054)
  t494 = extract<55:48>(v2054)
  t495 = extract<47:40>(v2054)
  t496 = extract<39:32>(v2054)
  t497 = extract<31:24>(v2054)
  t498 = extract<23:16>(v2054)
  t499 = extract<15:8>(v2054)
  t500 = extract<63:56>(v2051)
  t501 = extract<55:48>(v2051)
  t502 = extract<47:40>(v2051)
  t503 = extract<39:32>(v2051)
  t504 = extract<31:24>(v2051)
  t505 = extract<23:16>(v2051)
  t506 = extract<15:8>(v2051)
  t507 = extract<63:56>(v2247)
  t508 = extract<55:48>(v2247)
  t509 = extract<47:40>(v2247)
  t510 = extract<39:32>(v2247)
  t511 = extract<31:24>(v2247)
  t512 = extract<23:16>(v2247)
  t513 = extract<15:8>(v2247)
  t514 = extract<63:56>(v2058)
  t515 = extract<55:48>(v2058)
  t516 = extract<47:40>(v2058)
  t517 = extract<39:32>(v2058)
  t518 = extract<31:24>(v2058)
  t519 = extract<23:16>(v2058)
  t520 = extract<15:8>(v2058)
  t521 = extract<63:56>(v2053)
  t522 = extract<55:48>(v2053)
  t523 = extract<47:40>(v2053)
  t524 = extract<39:32>(v2053)
  t525 = extract<31:24>(v2053)
  t526 = extract<23:16>(v2053)
  t527 = extract<15:8>(v2053)
  t528 = extract<63:56>(v2057)
  t529 = extract<55:48>(v2057)
  t530 = extract<47:40>(v2057)
  t531 = extract<39:32>(v2057)
  t532 = extract<31:24>(v2057)
  t533 = extract<23:16>(v2057)
  t534 = extract<15:8>(v2057)
  t535 = extract<63:56>(v3054)
  t536 = extract<55:48>(v3054)
  t537 = extract<47:40>(v3054)
  t538 = extract<39:32>(v3054)
  t539 = extract<31:24>(v3054)
  t540 = extract<23:16>(v3054)
  t541 = extract<15:8>(v3054)
  t542 = extract<63:56>(v3080)
  t543 = extract<55:48>(v3080)
  t544 = extract<47:40>(v3080)
  t545 = extract<39:32>(v3080)
  t546 = extract<31:24>(v3080)
  t547 = extract<23:16>(v3080)
  t548 = extract<15:8>(v3080)
  t549 = extract<63:56>(v3093)
  t550 = extract<55:48>(v3093)
  t551 = extract<47:40>(v3093)
  t552 = extract<39:32>(v3093)
  t553 = extract<31:24>(v3093)
  t554 = extract<23:16>(v3093)
  t555 = extract<15:8>(v3093)
  t556 = extract<63:56>(v3106)
  t557 = extract<55:48>(v3106)
  t558 = extract<47:40>(v3106)
  t559 = extract<39:32>(v3106)
  t560 = extract<31:24>(v3106)
  t561 = extract<23:16>(v3106)
  t562 = extract<15:8>(v3106)
  t563 = extract<63:56>(v3376)
  t564 = extract<55:48>(v3376)
  t565 = extract<47:40>(v3376)
  t566 = extract<39:32>(v3376)
  t567 = extract<31:24>(v3376)
  t568 = extract<23:16>(v3376)
  t569 = extract<15:8>(v3376)
  t570 = extract<63:56>(v3552)
  t571 = extract<55:48>(v3552)
  t572 = extract<47:40>(v3552)
  t573 = extract<39:32>(v3552)
  t574 = extract<31:24>(v3552)
  t575 = extract<23:16>(v3552)
  t576 = extract<15:8>(v3552)
  t577 = extract<63:56>(v3571)
  t578 = extract<55:48>(v3571)
  t579 = extract<47:40>(v3571)
  t580 = extract<39:32>(v3571)
  t581 = extract<31:24>(v3571)
  t582 = extract<23:16>(v3571)
  t583 = extract<15:8>(v3571)
  t584 = (extract<31:0>(v4657) & 0x1)
  t585 = extract<63:56>(v4660)
  t586 = extract<55:48>(v4660)
  t587 = extract<47:40>(v4660)
  t588 = extract<39:32>(v4660)
  t589 = extract<31:24>(v4659)
  t590 = extract<23:16>(v4659)
  t591 = extract<15:8>(v4659)
  t592 = extract<63:56>(v4731)
  t593 = extract<55:48>(v4731)
  t594 = extract<47:40>(v4731)
  t595 = extract<39:32>(v4731)
  t596 = extract<31:24>(v4731)
  t597 = extract<23:16>(v4731)
  t598 = extract<15:8>(v4731)
  t599 = extract<63:56>(v4931)
  t600 = extract<55:48>(v4931)
  t601 = extract<47:40>(v4931)
  t602 = extract<39:32>(v4931)
  t603 = extract<31:24>(v4931)
  t604 = extract<23:16>(v4931)
  t605 = extract<15:8>(v4931)
  t606 = (v5457 - v5464)
  t607 = (v5565 - v5572)
  t608 = (v5684 - v5691)
  t609 = extract<63:56>(v5847)
  t610 = extract<55:48>(v5847)
  t611 = extract<47:40>(v5847)
  t612 = extract<39:32>(v5847)
  t613 = extract<31:24>(v5847)
  t614 = extract<23:16>(v5847)
  t615 = extract<15:8>(v5847)
  t616 = extract<63:56>(v5971)
  t617 = extract<55:48>(v5971)
  t618 = extract<47:40>(v5971)
  t619 = extract<39:32>(v5971)
  t620 = extract<31:24>(v5971)
  t621 = extract<23:16>(v5971)
  t622 = extract<15:8>(v5971)
  t623 = extract<63:56>(v6253)
  t624 = extract<55:48>(v6253)
  t625 = extract<47:40>(v6253)
  t626 = extract<39:32>(v6253)
  t627 = extract<31:24>(v6253)
  t628 = extract<23:16>(v6253)
  t629 = extract<15:8>(v6253)
  t630 = extract<63:56>(v5855)
  t631 = extract<55:48>(v5855)
  t632 = extract<47:40>(v5855)
  t633 = extract<39:32>(v5855)
  t634 = extract<31:24>(v5855)
  t635 = extract<23:16>(v5855)
  t636 = extract<15:8>(v5855)
  t637 = extract<63:56>(v6313)
  t638 = extract<55:48>(v6313)
  t639 = extract<47:40>(v6313)
  t640 = extract<39:32>(v6313)
  t641 = extract<31:24>(v6313)
  t642 = extract<23:16>(v6313)
  t643 = extract<15:8>(v6313)
  t644 = extract<63:56>(v6426)
  t645 = extract<55:48>(v6426)
  t646 = extract<47:40>(v6426)
  t647 = extract<39:32>(v6426)
  t648 = extract<31:24>(v6426)
  t649 = extract<23:16>(v6426)
  t650 = extract<15:8>(v6426)
  t651 = extract<63:56>(v6547)
  t652 = extract<55:48>(v6547)
  t653 = extract<47:40>(v6547)
  t654 = extract<39:32>(v6547)
  t655 = extract<31:24>(v6547)
  t656 = extract<23:16>(v6547)
  t657 = extract<15:8>(v6547)
  t658 = extract<63:56>(v6608)
  t659 = extract<55:48>(v6608)
  t660 = extract<47:40>(v6608)
  t661 = extract<39:32>(v6608)
  t662 = extract<31:24>(v6608)
  t663 = extract<23:16>(v6608)
  t664 = extract<15:8>(v6608)
  t665 = extract<63:56>(v6643)
  t666 = extract<55:48>(v6643)
  t667 = extract<47:40>(v6643)
  t668 = extract<39:32>(v6643)
  t669 = extract<31:24>(v6643)
  t670 = extract<23:16>(v6643)
  t671 = extract<15:8>(v6643)
  t672 = extract<63:56>(v7005)
  t673 = extract<55:48>(v7005)
  t674 = extract<47:40>(v7005)
  t675 = extract<39:32>(v7005)
  t676 = extract<31:24>(v7005)
  t677 = extract<23:16>(v7005)
  t678 = extract<15:8>(v7005)
  t679 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v6303, v6304, v6305, v6306, v6307, v6308, v6309, v6310)
  t680 = concat(v6316, v6317, v6318, v6319, v6320, v6321, v6322, v6323, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t681 = concat(v6435, v6436, v6437, v6438, v6439, v6440, v6441, v6442, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t682 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v6556, v6557, v6558, v6559, v6560, v6561, v6562, v6563)
  t683 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v6617, v6618, v6619, v6620, v6621, v6622, v6623, v6624)
  t684 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t685 = concat(v6652, v6653, v6654, v6655, v6656, v6657, v6658, v6659, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t686 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t687 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t688 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t689 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v6872, v6873, v6874, v6875, v6876, v6877, v6878, v6879)
  t690 = extract<63:56>(v8241)
  t691 = extract<55:48>(v8241)
  t692 = extract<47:40>(v8241)
  t693 = extract<39:32>(v8241)
  t694 = extract<31:24>(v8241)
  t695 = extract<23:16>(v8241)
  t696 = extract<15:8>(v8241)
  t697 = extract<63:56>(v8262)
  t698 = extract<55:48>(v8262)
  t699 = extract<47:40>(v8262)
  t700 = extract<39:32>(v8262)
  t701 = extract<31:24>(v8262)
  t702 = extract<23:16>(v8262)
  t703 = extract<15:8>(v8262)
  t704 = extract<63:56>(v7182)
  t705 = extract<55:48>(v7182)
  t706 = extract<47:40>(v7182)
  t707 = extract<39:32>(v7182)
  t708 = extract<31:24>(v7182)
  t709 = extract<23:16>(v7182)
  t710 = extract<15:8>(v7182)
  t711 = extract<63:56>(v8325)
  t712 = extract<55:48>(v8325)
  t713 = extract<47:40>(v8325)
  t714 = extract<39:32>(v8325)
  t715 = extract<31:24>(v8325)
  t716 = extract<23:16>(v8325)
  t717 = extract<15:8>(v8325)
  t718 = extract<63:56>(v8338)
  t719 = extract<55:48>(v8338)
  t720 = extract<47:40>(v8338)
  t721 = extract<39:32>(v8338)
  t722 = extract<31:24>(v8338)
  t723 = extract<23:16>(v8338)
  t724 = extract<15:8>(v8338)
  t725 = (v8366 - v8377)
  t726 = extract<63:56>(v8428)
  t727 = extract<55:48>(v8428)
  t728 = extract<47:40>(v8428)
  t729 = extract<39:32>(v8428)
  t730 = extract<31:24>(v8428)
  t731 = extract<23:16>(v8428)
  t732 = extract<15:8>(v8428)
  t733 = extract<63:56>(v8472)
  t734 = extract<55:48>(v8472)
  t735 = extract<47:40>(v8472)
  t736 = extract<39:32>(v8472)
  t737 = extract<31:24>(v8472)
  t738 = extract<23:16>(v8472)
  t739 = extract<15:8>(v8472)
  t740 = extract<63:56>(v8485)
  t741 = extract<55:48>(v8485)
  t742 = extract<47:40>(v8485)
  t743 = extract<39:32>(v8485)
  t744 = extract<31:24>(v8485)
  t745 = extract<23:16>(v8485)
  t746 = extract<15:8>(v8485)
  t747 = extract<63:56>(v8500)
  t748 = extract<55:48>(v8500)
  t749 = extract<47:40>(v8500)
  t750 = extract<39:32>(v8500)
  t751 = extract<31:24>(v8500)
  t752 = extract<23:16>(v8500)
  t753 = extract<15:8>(v8500)
  t754 = extract<63:56>(v8515)
  t755 = extract<55:48>(v8515)
  t756 = extract<47:40>(v8515)
  t757 = extract<39:32>(v8515)
  t758 = extract<31:24>(v8515)
  t759 = extract<23:16>(v8515)
  t760 = extract<15:8>(v8515)
  t761 = extract<63:56>(v8498)
  t762 = extract<55:48>(v8498)
  t763 = extract<47:40>(v8498)
  t764 = extract<39:32>(v8498)
  t765 = extract<31:24>(v8498)
  t766 = extract<23:16>(v8498)
  t767 = extract<15:8>(v8498)
  t768 = extract<63:56>(v8886)
  t769 = extract<55:48>(v8886)
  t770 = extract<47:40>(v8886)
  t771 = extract<39:32>(v8886)
  t772 = extract<31:24>(v8886)
  t773 = extract<23:16>(v8886)
  t774 = extract<15:8>(v8886)
  t775 = extract<63:56>(v8948)
  t776 = extract<55:48>(v8948)
  t777 = extract<47:40>(v8948)
  t778 = extract<39:32>(v8948)
  t779 = extract<31:24>(v8948)
  t780 = extract<23:16>(v8948)
  t781 = extract<15:8>(v8948)
  t782 = extract<63:56>(v8978)
  t783 = extract<55:48>(v8978)
  t784 = extract<47:40>(v8978)
  t785 = extract<39:32>(v8978)
  t786 = extract<31:24>(v8978)
  t787 = extract<23:16>(v8978)
  t788 = extract<15:8>(v8978)
  t789 = extract<63:56>(v8997)
  t790 = extract<55:48>(v8997)
  t791 = extract<47:40>(v8997)
  t792 = extract<39:32>(v8997)
  t793 = extract<31:24>(v8997)
  t794 = extract<23:16>(v8997)
  t795 = extract<15:8>(v8997)
  t796 = extract<63:56>(v9030)
  t797 = extract<55:48>(v9030)
  t798 = extract<47:40>(v9030)
  t799 = extract<39:32>(v9030)
  t800 = extract<31:24>(v9030)
  t801 = extract<23:16>(v9030)
  t802 = extract<15:8>(v9030)
  t803 = (v8366 - v9059)
  t804 = extract<63:56>(v9316)
  t805 = extract<55:48>(v9316)
  t806 = extract<47:40>(v9316)
  t807 = extract<39:32>(v9316)
  t808 = extract<31:24>(v9316)
  t809 = extract<23:16>(v9316)
  t810 = extract<15:8>(v9316)
  t811 = extract<63:56>(v9331)
  t812 = extract<55:48>(v9331)
  t813 = extract<47:40>(v9331)
  t814 = extract<39:32>(v9331)
  t815 = extract<31:24>(v9331)
  t816 = extract<23:16>(v9331)
  t817 = extract<15:8>(v9331)
  t818 = (v9424 - v9431)
  t819 = (extract<31:0>(v9443) & extract<31:0>(v9373))
  t820 = extract<63:56>(v9446)
  t821 = extract<55:48>(v9446)
  t822 = extract<47:40>(v9446)
  t823 = extract<39:32>(v9446)
  t824 = extract<31:24>(v9445)
  t825 = extract<23:16>(v9445)
  t826 = extract<15:8>(v9445)
  t827 = extract<63:56>(v9076)
  t828 = extract<55:48>(v9076)
  t829 = extract<47:40>(v9076)
  t830 = extract<39:32>(v9076)
  t831 = extract<31:24>(v9076)
  t832 = extract<23:16>(v9076)
  t833 = extract<15:8>(v9076)
  t834 = extract<31:0>(v9661)
  t835 = (v9674 & extract<31:0>(v8394))
  t836 = extract<63:56>(v9678)
  t837 = extract<55:48>(v9678)
  t838 = extract<47:40>(v9678)
  t839 = extract<39:32>(v9678)
  t840 = extract<31:24>(v9677)
  t841 = extract<23:16>(v9677)
  t842 = extract<15:8>(v9677)
  t843 = extract<63:56>(v9761)
  t844 = extract<55:48>(v9761)
  t845 = extract<47:40>(v9761)
  t846 = extract<39:32>(v9761)
  t847 = extract<31:24>(v9761)
  t848 = extract<23:16>(v9761)
  t849 = extract<15:8>(v9761)
  t850 = extract<31:0>(v9078)
  t851 = ((((~(v9070) & ~(v9074)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9661))
  t852 = zext<?>(v10204)
  t853 = extract<63:56>(v10206)
  t854 = extract<55:48>(v10206)
  t855 = extract<47:40>(v10206)
  t856 = extract<39:32>(v10206)
  t857 = extract<31:24>(v10205)
  t858 = extract<23:16>(v10205)
  t859 = extract<15:8>(v10205)
  t860 = (extract<31:0>(v10232) & extract<31:0>(v9078))
  t861 = extract<63:56>(v10235)
  t862 = extract<55:48>(v10235)
  t863 = extract<47:40>(v10235)
  t864 = extract<39:32>(v10235)
  t865 = extract<31:24>(v10234)
  t866 = extract<23:16>(v10234)
  t867 = extract<15:8>(v10234)
  t868 = extract<63:56>(v10375)
  t869 = extract<55:48>(v10375)
  t870 = extract<47:40>(v10375)
  t871 = extract<39:32>(v10375)
  t872 = extract<31:24>(v10375)
  t873 = extract<23:16>(v10375)
  t874 = extract<15:8>(v10375)
  t875 = (v10411 - v10405)
  t876 = (extract<31:0>(v10398) + zext<?>(v10420))
  t877 = extract<63:56>(v10439)
  t878 = extract<55:48>(v10439)
  t879 = extract<47:40>(v10439)
  t880 = extract<39:32>(v10439)
  t881 = extract<31:24>(v10439)
  t882 = extract<23:16>(v10439)
  t883 = extract<15:8>(v10439)
  t884 = extract<63:56>(v10539)
  t885 = extract<55:48>(v10539)
  t886 = extract<47:40>(v10539)
  t887 = extract<39:32>(v10539)
  t888 = extract<31:24>(v10539)
  t889 = extract<23:16>(v10539)
  t890 = extract<15:8>(v10539)
  t891 = extract<63:56>(v10580)
  t892 = extract<55:48>(v10580)
  t893 = extract<47:40>(v10580)
  t894 = extract<39:32>(v10580)
  t895 = extract<31:24>(v10580)
  t896 = extract<23:16>(v10580)
  t897 = extract<15:8>(v10580)
  t898 = (extract<31:0>(v10610) & 0x7df39c)
  t899 = (v10530 - v10523)
  t900 = (extract<31:0>(v10640) | v10617)
  t901 = (v10523 - v10516)
  t902 = (extract<31:0>(v10601) + zext<?>(v10652))
  t903 = (v10658 - v10642)
  t904 = (v10684 + 0xffbef9ce)
  t905 = extract<63:56>(v10468)
  t906 = extract<55:48>(v10468)
  t907 = extract<47:40>(v10468)
  t908 = extract<39:32>(v10468)
  t909 = extract<63:56>(v10977)
  t910 = extract<55:48>(v10977)
  t911 = extract<47:40>(v10977)
  t912 = extract<39:32>(v10977)
  t913 = extract<31:24>(v10977)
  t914 = extract<23:16>(v10977)
  t915 = extract<15:8>(v10977)
  t916 = extract<63:56>(v11143)
  t917 = extract<55:48>(v11143)
  t918 = extract<47:40>(v11143)
  t919 = extract<39:32>(v11143)
  t920 = extract<31:24>(v11143)
  t921 = extract<23:16>(v11143)
  t922 = extract<15:8>(v11143)
  t923 = extract<63:56>(v11156)
  t924 = extract<55:48>(v11156)
  t925 = extract<47:40>(v11156)
  t926 = extract<39:32>(v11156)
  t927 = extract<31:24>(v11156)
  t928 = extract<23:16>(v11156)
  t929 = extract<15:8>(v11156)
  t930 = extract<63:56>(v10820)
  t931 = extract<55:48>(v10820)
  t932 = extract<47:40>(v10820)
  t933 = extract<39:32>(v10820)
  t934 = extract<31:24>(v10820)
  t935 = extract<23:16>(v10820)
  t936 = extract<15:8>(v10820)
  t937 = extract<63:56>(v10918)
  t938 = extract<55:48>(v10918)
  t939 = extract<47:40>(v10918)
  t940 = extract<39:32>(v10918)
  t941 = extract<31:24>(v10918)
  t942 = extract<23:16>(v10918)
  t943 = extract<15:8>(v10918)
  t944 = extract<63:56>(v10844)
  t945 = extract<55:48>(v10844)
  t946 = extract<47:40>(v10844)
  t947 = extract<39:32>(v10844)
  t948 = extract<31:24>(v10844)
  t949 = extract<23:16>(v10844)
  t950 = extract<15:8>(v10844)
  t951 = extract<63:56>(v11202)
  t952 = extract<55:48>(v11202)
  t953 = extract<47:40>(v11202)
  t954 = extract<39:32>(v11202)
  t955 = extract<31:24>(v11202)
  t956 = extract<23:16>(v11202)
  t957 = extract<15:8>(v11202)
  t958 = extract<63:56>(v11326)
  t959 = extract<55:48>(v11326)
  t960 = extract<47:40>(v11326)
  t961 = extract<39:32>(v11326)
  t962 = extract<31:24>(v11326)
  t963 = extract<23:16>(v11326)
  t964 = extract<15:8>(v11326)
  t965 = extract<63:56>(v11454)
  t966 = extract<55:48>(v11454)
  t967 = extract<47:40>(v11454)
  t968 = extract<39:32>(v11454)
  t969 = extract<31:24>(v11454)
  t970 = extract<23:16>(v11454)
  t971 = extract<15:8>(v11454)
  t972 = extract<63:56>(v11487)
  t973 = extract<55:48>(v11487)
  t974 = extract<47:40>(v11487)
  t975 = extract<39:32>(v11487)
  t976 = extract<31:24>(v11487)
  t977 = extract<23:16>(v11487)
  t978 = extract<15:8>(v11487)
  t979 = extract<63:56>(v11674)
  t980 = extract<55:48>(v11674)
  t981 = extract<47:40>(v11674)
  t982 = extract<39:32>(v11674)
  t983 = extract<31:24>(v11674)
  t984 = extract<23:16>(v11674)
  t985 = extract<15:8>(v11674)
  t986 = extract<63:56>(v11678)
  t987 = extract<55:48>(v11678)
  t988 = extract<47:40>(v11678)
  t989 = extract<39:32>(v11678)
  t990 = extract<31:24>(v11678)
  t991 = extract<23:16>(v11678)
  t992 = extract<15:8>(v11678)
  t993 = extract<63:56>(v11694)
  t994 = extract<55:48>(v11694)
  t995 = extract<47:40>(v11694)
  t996 = extract<39:32>(v11694)
  t997 = extract<31:24>(v11694)
  t998 = extract<23:16>(v11694)
  t999 = extract<15:8>(v11694)
  t1000 = extract<63:56>(v11652)
  t1001 = extract<55:48>(v11652)
  t1002 = extract<47:40>(v11652)
  t1003 = extract<39:32>(v11652)
  t1004 = extract<31:24>(v11652)
  t1005 = extract<23:16>(v11652)
  t1006 = extract<15:8>(v11652)
  t1007 = extract<63:56>(v11686)
  t1008 = extract<55:48>(v11686)
  t1009 = extract<47:40>(v11686)
  t1010 = extract<39:32>(v11686)
  t1011 = extract<31:24>(v11686)
  t1012 = extract<23:16>(v11686)
  t1013 = extract<15:8>(v11686)
  t1014 = extract<7:0>(v11931)
  t1015 = (0x2 * extract<7:0>(v11931))
  t1016 = (0x3 * extract<7:0>(v11931))
  t1017 = (0x4 * extract<7:0>(v11931))
  t1018 = (0x5 * extract<7:0>(v11931))
  t1019 = (0x6 * extract<7:0>(v11931))
  t1020 = (0x7 * extract<7:0>(v11931))
  t1021 = (0x8 * extract<7:0>(v11931))
  t1022 = (0x9 * extract<7:0>(v11931))
  t1023 = (0xa * extract<7:0>(v11931))
  t1024 = (0xb * extract<7:0>(v11931))
  t1025 = (0xc * extract<7:0>(v11931))
  t1026 = (0xd * extract<7:0>(v11931))
  t1027 = (0xe * extract<7:0>(v11931))
  t1028 = (0xf * extract<7:0>(v11931))
  t1029 = (0x10 * extract<7:0>(v11931))
  t1030 = (0x11 * extract<7:0>(v11931))
  t1031 = (0x12 * extract<7:0>(v11931))
  t1032 = (0x13 * extract<7:0>(v11931))
  t1033 = (0x14 * extract<7:0>(v11931))
  t1034 = (0x15 * extract<7:0>(v11931))
  t1035 = (0x16 * extract<7:0>(v11931))
  t1036 = (0x17 * extract<7:0>(v11931))
  t1037 = (0x18 * extract<7:0>(v11931))
  t1038 = (0x19 * extract<7:0>(v11931))
  t1039 = (0x1a * extract<7:0>(v11931))
  t1040 = (0x1b * extract<7:0>(v11931))
  t1041 = (0x1c * extract<7:0>(v11931))
  t1042 = (0x1d * extract<7:0>(v11931))
  t1043 = (0x1e * extract<7:0>(v11931))
  t1044 = (0x1f * extract<7:0>(v11931))
  t1045 = (0x20 * extract<7:0>(v11931))
  t1046 = (0x21 * extract<7:0>(v11931))
  t1047 = (0x22 * extract<7:0>(v11931))
  t1048 = (0x23 * extract<7:0>(v11931))
  t1049 = (0x24 * extract<7:0>(v11931))
  t1050 = (0x25 * extract<7:0>(v11931))
  t1051 = (0x26 * extract<7:0>(v11931))
  t1052 = (0x27 * extract<7:0>(v11931))
  t1053 = (0x28 * extract<7:0>(v11931))
  t1054 = (0x29 * extract<7:0>(v11931))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a80d05: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180969bd3: mov rbp, rsp
    rbp = v2783;

    // 0x180969bdd: mov r13, r12
    r13 = v2673;

    // 0x180969be0: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x180969c1b: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x180969c4b: mov r8, r12
    r8 = v2901;

    // 0x180969c51: mov rdi, r8
    rdi = v2905;

    // 0x180969c64: imul rax, rsi
    rax = v2925;

    // 0x180969c78: mov r10, rdi
    r10 = v2947;

    // 0x180969cc2: mov rdx, qword ptr [r13]
    rdx = v2710;

    // 0x180969ccd: mov rcx, qword ptr [r13 + 0x38]
    rcx = v2050;

    // 0x180969cd5: mov rdx, qword ptr [r13 + 0x50]
    rdx = v2234;

    // 0x180969ce0: mov rcx, qword ptr [r13 + 0x80]
    rcx = v2049;

    // 0x180969cee: mov rcx, qword ptr [r13 + 0xb8]
    rcx = v2054;

    // 0x180969cfc: mov rdx, qword ptr [r13 + 0xc8]
    rdx = v2051;

    // 0x180969d0a: mov r9, qword ptr [r13 + 0xf0]
    r9 = v2247;

    // 0x180969d11: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2411;

    // 0x180969d46: mov r11, qword ptr [r13 + 0x78]
    r11 = v2048;

    // 0x180969d4a: mov rbx, qword ptr [r13 + 0xa0]
    rbx = v2055;

    // 0x180969d51: mov rcx, qword ptr [r13 + 0x198]
    rcx = v2729;

    // 0x180969d6b: mov rdx, r8
    rdx = v2905;

    // 0x180969d7e: imul rdi, rsi
    rdi = v3219;

    // 0x180969dbd: mov rdx, r8
    rdx = v2905;

    // 0x180969de4: imul rdi, rsi
    rdi = v3300;

    // 0x180969e05: mov rdx, r12
    rdx = v2901;

    // 0x180969e08: mov r10, r9
    r10 = v3119;

    // 0x180969e0b: sub rdx, r9
    rdx = t1;

    // 0x180969e0e: mov rdi, rdx
    rdi = v3378;

    // 0x180969e11: sub rdi, rax
    rdi = t2;

    // 0x180969e1e: add r9, rdi
    r9 = t3;

    // 0x180969e21: imul r9, rsi
    r9 = v3398;

    // 0x180969e25: add rax, r10
    rax = t4;

    // 0x180969e2c: add rax, r9
    rax = t5;

    // 0x180969e4a: sub rdx, rax
    rdx = t6;

    // 0x180969e57: add rdi, rdx
    rdi = t7;

    // 0x180969e5a: imul rdi, rsi
    rdi = v3460;

    // 0x180969e5e: add rax, r10
    rax = t8;

    // 0x180969e61: add rax, rdi
    rax = t9;

    // 0x180969ea3: add r11, rdx
    r11 = t10;

    // 0x180969ead: add rbx, rdx
    rbx = t11;

    // 0x180969ec1: mov rax, r12
    rax = v2901;

    // 0x180969ecb: imul rax, rsi
    rax = v3622;

    // 0x180969ee1: mov r9, rax
    r9 = v3634;

    // 0x180969f20: mov rdi, rcx
    rdi = v3752;

    // 0x180969f34: mov rax, r8
    rax = v2905;

    // 0x180969f47: imul rdx, rsi
    rdx = v3793;

    // 0x180969f78: imul r12, rsi
    r12 = v3859;

    // 0x180969f80: imul rax, rsi
    rax = v3851;

    // 0x180969f98: mov r9, qword ptr [rbp - 0x68]
    r9 = v3121;

    // 0x180969f9c: mov rsi, r9
    rsi = v3915;

    // 0x180969f9f: xor rsi, rdx
    rsi = v3913;

    // 0x180969fa6: mov rcx, rsi
    rcx = v3926;

    // 0x180969fad: mov rax, rsi
    rax = v3926;

    // 0x180969fc1: mov r8, r9
    r8 = v3915;

    // 0x180969fc4: mov r10, r9
    r10 = v3915;

    // 0x180969fc7: xor r8, rdi
    r8 = v3955;

    // 0x180969fce: mov rcx, r8
    rcx = v3968;

    // 0x180969fd5: mov r9, r8
    r9 = v3968;

    // 0x18096a007: mov rdi, r10
    rdi = v3959;

    // 0x18096a00a: xor rdi, rdx
    rdi = v4036;

    // 0x18096a011: mov rcx, rdi
    rcx = v4047;

    // 0x18096a018: mov r8, rdi
    r8 = v4047;

    // 0x18096a01f: shr r8, cl
    r8 = v4062;

    // 0x18096a043: mov r8, r10
    r8 = v3959;

    // 0x18096a046: xor r8, rdx
    r8 = v4103;

    // 0x18096a04d: mov rcx, r8
    rcx = v4114;

    // 0x18096a054: mov r9, r8
    r9 = v4114;

    // 0x18096a05b: shr r9, cl
    r9 = v4129;

    // 0x18096a0ac: mov r8, r10
    r8 = v3959;

    // 0x18096a0af: xor r8, rdi
    r8 = v4227;

    // 0x18096a0b6: mov rcx, r8
    rcx = v4238;

    // 0x18096a0bd: mov r9, r8
    r9 = v4238;

    // 0x18096a10c: mov r11, qword ptr [rbp - 0x10]
    r11 = v3054;

    // 0x18096a110: mov rdx, r11
    rdx = v4342;

    // 0x18096a113: xor rdx, r8
    rdx = t12;

    // 0x18096a116: imul rdx, r8
    rdx = t13;

    // 0x18096a11a: mov rcx, rdx
    rcx = v4353;

    // 0x18096a11d: shr rcx, 0x3c
    rcx = t14;

    // 0x18096a121: mov rdi, rdx
    rdi = v4353;

    // 0x18096a124: shr rdi, 0x20
    rdi = t15;

    // 0x18096a128: shr rdi, cl
    rdi = t16;

    // 0x18096a12b: xor rdi, rdx
    rdi = t17;

    // 0x18096a138: mov r10, r11
    r10 = v4342;

    // 0x18096a13b: xor r10, r9
    r10 = t18;

    // 0x18096a13e: imul r10, r9
    r10 = t19;

    // 0x18096a142: mov rcx, r10
    rcx = v4400;

    // 0x18096a145: shr rcx, 0x3c
    rcx = t20;

    // 0x18096a149: mov rdx, r10
    rdx = v4400;

    // 0x18096a14c: shr rdx, 0x20
    rdx = t21;

    // 0x18096a150: shr rdx, cl
    rdx = t22;

    // 0x18096a153: imul rdi, r8
    rdi = t23;

    // 0x18096a157: xor rdx, r10
    rdx = t24;

    // 0x18096a15a: imul rdx, r9
    rdx = t25;

    // 0x18096a15e: xor rdi, rdx
    rdi = t26;

    // 0x18096a16b: mov r9, r11
    r9 = v4342;

    // 0x18096a16e: xor r9, r8
    r9 = t27;

    // 0x18096a171: imul r9, r8
    r9 = t28;

    // 0x18096a175: mov rcx, r9
    rcx = v4462;

    // 0x18096a178: shr rcx, 0x3c
    rcx = t29;

    // 0x18096a17c: mov r10, r9
    r10 = v4462;

    // 0x18096a17f: shr r10, 0x20
    r10 = t30;

    // 0x18096a183: shr r10, cl
    r10 = t31;

    // 0x18096a190: xor rcx, rdi
    rcx = t32;

    // 0x18096a193: xor r10, r9
    r10 = t33;

    // 0x18096a196: imul r10, r8
    r10 = t34;

    // 0x18096a19a: xor r10, rdx
    r10 = t35;

    // 0x18096a1a7: xor rdi, r10
    rdi = t36;

    // 0x18096a1aa: or rdi, rcx
    rdi = t37;

    // 0x18096a1b7: mov r9, r11
    r9 = v4342;

    // 0x18096a1ba: xor r9, r8
    r9 = t38;

    // 0x18096a1bd: imul r9, r8
    r9 = t39;

    // 0x18096a1c1: mov rcx, r9
    rcx = v4545;

    // 0x18096a1c4: shr rcx, 0x3c
    rcx = t40;

    // 0x18096a1c8: mov r10, r9
    r10 = v4545;

    // 0x18096a1cb: shr r10, 0x20
    r10 = t41;

    // 0x18096a1cf: shr r10, cl
    r10 = t42;

    // 0x18096a1d2: xor r10, r9
    r10 = t43;

    // 0x18096a1d5: imul r10, r8
    r10 = t44;

    // 0x18096a1d9: xor r10, rdx
    r10 = t45;

    // 0x18096a1e6: xor rcx, r10
    rcx = t46;

    // 0x18096a205: sub r9, rsi
    r9 = v4634;

    // 0x18096a208: imul r9, r8
    r9 = v4636;

    // 0x18096a20c: or rcx, rdi
    rcx = t47;

    // 0x18096a214: sete cl
    rcx = t48;

    // 0x18096a217: and ecx, eax
    rcx = t49;

    // 0x18096a219: mov r8, rcx
    r8 = v4660;

    // 0x18096a22a: mov rdi, r11
    rdi = v4342;

    // 0x18096a22d: xor rdi, rax
    rdi = t50;

    // 0x18096a230: imul rdi, rax
    rdi = t51;

    // 0x18096a234: mov rcx, rdi
    rcx = v4691;

    // 0x18096a237: shr rcx, 0x3c
    rcx = t52;

    // 0x18096a23b: mov r10, rdi
    r10 = v4691;

    // 0x18096a23e: shr r10, 0x20
    r10 = t53;

    // 0x18096a242: shr r10, cl
    r10 = t54;

    // 0x18096a245: xor r10, rdi
    r10 = t55;

    // 0x18096a248: imul r10, rax
    r10 = t56;

    // 0x18096a24c: xor r10, rdx
    r10 = t57;

    // 0x18096a256: add r9, rsi
    r9 = v4644;

    // 0x18096a259: mov rax, r10
    rax = v4731;

    // 0x18096a25c: sub rax, r9
    rax = t58;

    // 0x18096a269: add rcx, rax
    rcx = t59;

    // 0x18096a26c: imul rcx, r8
    rcx = t60;

    // 0x18096a270: mov rdi, rcx
    rdi = v4777;

    // 0x18096a27d: mov r8, qword ptr [rbp - 0x58]
    r8 = v3439;

    // 0x18096a281: mov rsi, r8
    rsi = v4785;

    // 0x18096a28b: mov rcx, rsi
    rcx = v4796;

    // 0x18096a292: mov rdx, rsi
    rdx = v4796;

    // 0x18096a29c: add rdi, r9
    rdi = t61;

    // 0x18096a29f: mov r11, rdi
    r11 = v4825;

    // 0x18096a2b3: mov rdi, r8
    rdi = v4785;

    // 0x18096a2b6: mov r9, r8
    r9 = v4785;

    // 0x18096a2c0: mov rcx, rdi
    rcx = v4859;

    // 0x18096a2c7: mov rax, rdi
    rax = v4859;

    // 0x18096a2db: mov r10b, byte ptr [rbp - 1]
    r10 = t62;

    // 0x18096a2f3: sub rsi, r11
    rsi = t63;

    // 0x18096a2f6: mov r12, r11
    r12 = v4833;

    // 0x18096a307: mov r11, rsi
    r11 = v4946;

    // 0x18096a320: mov r8, rsi
    r8 = v4976;

    // 0x18096a334: mov rsi, r9
    rsi = v4850;

    // 0x18096a337: mov rbx, r9
    rbx = v4850;

    // 0x18096a341: mov rcx, rsi
    rcx = v5004;

    // 0x18096a348: mov rdi, rsi
    rdi = v5004;

    // 0x18096a37b: mov rsi, rbx
    rsi = v4995;

    // 0x18096a37e: mov r15, rbx
    r15 = v4995;

    // 0x18096a388: mov rcx, rsi
    rcx = v5080;

    // 0x18096a38f: mov rdi, rsi
    rdi = v5080;

    // 0x18096a3ce: mov rdi, r15
    rdi = v5071;

    // 0x18096a3d8: mov rcx, rdi
    rcx = v5182;

    // 0x18096a3df: mov r10, rdi
    r10 = v5182;

    // 0x18096a3f3: mov r15, r12
    r15 = v4931;

    // 0x18096a3fd: sub r10, r12
    r10 = t64;

    // 0x18096a400: mov rdi, r11
    rdi = v4950;

    // 0x18096a40a: sub r10, r11
    r10 = v5242;

    // 0x18096a417: add r11, r10
    r11 = t65;

    // 0x18096a424: mov r12, qword ptr [rbp - 0x30]
    r12 = v3376;

    // 0x18096a428: mov r10, r12
    r10 = v5283;

    // 0x18096a42b: xor r10, r8
    r10 = t66;

    // 0x18096a42e: imul r10, r8
    r10 = t67;

    // 0x18096a432: mov rcx, r10
    rcx = v5294;

    // 0x18096a435: shr rcx, 0x3c
    rcx = t68;

    // 0x18096a439: mov rax, r10
    rax = v5294;

    // 0x18096a43c: shr rax, 0x20
    rax = t69;

    // 0x18096a440: shr rax, cl
    rax = t70;

    // 0x18096a443: xor rax, r10
    rax = t71;

    // 0x18096a450: mov r10, r12
    r10 = v5283;

    // 0x18096a453: xor r10, rsi
    r10 = t72;

    // 0x18096a456: imul r10, rsi
    r10 = t73;

    // 0x18096a45a: mov rcx, r10
    rcx = v5341;

    // 0x18096a45d: shr rcx, 0x3c
    rcx = t74;

    // 0x18096a461: mov rdx, r10
    rdx = v5341;

    // 0x18096a464: shr rdx, 0x20
    rdx = t75;

    // 0x18096a468: shr rdx, cl
    rdx = t76;

    // 0x18096a46b: imul rax, r8
    rax = t77;

    // 0x18096a46f: xor rdx, r10
    rdx = t78;

    // 0x18096a472: imul rdx, rsi
    rdx = t79;

    // 0x18096a495: add r8, r15
    r8 = v5229;

    // 0x18096a4a2: sub rdi, r8
    rdi = t80;

    // 0x18096a4b3: xor rax, rdx
    rax = t81;

    // 0x18096a4c3: mov rax, qword ptr [rbp - 0x20]
    rax = v3752;

    // 0x18096a4c7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3867;

    // 0x18096a4d3: sete r9b
    r9 = t82;

    // 0x18096a4e5: mov r10, r12
    r10 = v5283;

    // 0x18096a4e8: xor r10, rax
    r10 = t83;

    // 0x18096a4eb: imul r10, rax
    r10 = t84;

    // 0x18096a4ef: mov rcx, r10
    rcx = v5508;

    // 0x18096a4f2: shr rcx, 0x3c
    rcx = t85;

    // 0x18096a4f6: mov rbx, r10
    rbx = v5508;

    // 0x18096a4f9: shr rbx, 0x20
    rbx = t86;

    // 0x18096a4fd: shr rbx, cl
    rbx = t87;

    // 0x18096a50a: mov r13, qword ptr [rbp - 0x38]
    r13 = v3318;

    // 0x18096a50e: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3813;

    // 0x18096a519: xor rbx, r10
    rbx = t88;

    // 0x18096a51c: imul rbx, rax
    rbx = t89;

    // 0x18096a520: xor rbx, rdx
    rbx = t90;

    // 0x18096a532: sete sil
    rsi = t91;

    // 0x18096a544: mov rbx, r12
    rbx = v5283;

    // 0x18096a547: xor rbx, rax
    rbx = t92;

    // 0x18096a54a: imul rbx, rax
    rbx = t93;

    // 0x18096a54e: mov rcx, rbx
    rcx = v5613;

    // 0x18096a551: shr rcx, 0x3c
    rcx = t94;

    // 0x18096a555: mov r10, rbx
    r10 = v5613;

    // 0x18096a558: shr r10, 0x20
    r10 = t95;

    // 0x18096a55c: shr r10, cl
    r10 = t96;

    // 0x18096a569: mov r13, qword ptr [rbp - 0x70]
    r13 = v4192;

    // 0x18096a56d: mov r15, qword ptr [rbp - 0x28]
    r15 = v3894;

    // 0x18096a575: xor r10, rbx
    r10 = t97;

    // 0x18096a578: imul r10, rax
    r10 = t98;

    // 0x18096a57c: and r9b, sil
    r9 = t99;

    // 0x18096a582: xor r10, rdx
    r10 = t100;

    // 0x18096a594: sete bl
    rbx = t101;

    // 0x18096a5a1: xor r12, r10
    r12 = t102;

    // 0x18096a5a4: imul r12, r10
    r12 = t103;

    // 0x18096a5a8: mov rcx, r12
    rcx = v5719;

    // 0x18096a5ab: shr rcx, 0x3c
    rcx = t104;

    // 0x18096a5af: mov r14, r12
    r14 = v5719;

    // 0x18096a5b2: shr r14, 0x20
    r14 = t105;

    // 0x18096a5b6: shr r14, cl
    r14 = t106;

    // 0x18096a5b9: xor r14, r12
    r14 = t107;

    // 0x18096a5bc: imul r14, r10
    r14 = t108;

    // 0x18096a5c0: xor r14, rdx
    r14 = t109;

    // 0x18096a5c3: sub r14, qword ptr [rbp - 0x98]
    r14 = t110;

    // 0x18096a5ca: sub r14, qword ptr [rbp - 0xa0]
    r14 = v5766;

    // 0x18096a5d1: sub r14, r11
    r14 = v5774;

    // 0x18096a5d4: sub r14, rdi
    r14 = v5782;

    // 0x18096a5e1: add rcx, r14
    rcx = t111;

    // 0x18096a5e4: add r8, qword ptr [rbp - 0x90]
    r8 = t112;

    // 0x18096a5eb: add r8, rdi
    r8 = v5808;

    // 0x18096a5f8: add rdx, r8
    rdx = t113;

    // 0x18096a606: add rdx, rcx
    rdx = v5826;

    // 0x18096a609: mov rsi, rdx
    rsi = v5847;

    // 0x18096a610: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2807;

    // 0x18096a61c: mov rax, qword ptr [rbp - 0x80]
    rax = v2947;

    // 0x18096a623: or r10, qword ptr [rbp - 0xa8]
    r10 = v5440;

    // 0x18096a62a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3054;

    // 0x18096a62e: sub rdx, rax
    rdx = t114;

    // 0x18096a642: or r9, qword ptr [rbp - 0x88]
    r9 = v2877;

    // 0x18096a649: or r9, r10
    r9 = v5942;

    // 0x18096a64c: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5387;

    // 0x18096a653: or r9, r15
    r9 = v5949;

    // 0x18096a656: mov rcx, rdx
    rcx = v5905;

    // 0x18096a659: imul rcx, r9
    rcx = v5965;

    // 0x18096a65d: add rcx, rax
    rcx = t115;

    // 0x18096a66e: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3490;

    // 0x18096a675: mov r14, rdi
    r14 = v5992;

    // 0x18096a67f: mov rcx, r14
    rcx = v6003;

    // 0x18096a686: mov r8, r14
    r8 = v6003;

    // 0x18096a69a: mov r13, rdi
    r13 = v5992;

    // 0x18096a6a4: mov rcx, r13
    rcx = v6043;

    // 0x18096a6ab: mov rax, r13
    rax = v6043;

    // 0x18096a6b2: shr rax, cl
    rax = v6058;

    // 0x18096a6dd: mov r11, rdi
    r11 = v5992;

    // 0x18096a6e7: mov rcx, r11
    rcx = v6121;

    // 0x18096a6ee: mov r14, r11
    r14 = v6121;

    // 0x18096a6f5: shr r14, cl
    r14 = v6136;

    // 0x18096a719: mov r14, rdi
    r14 = v5992;

    // 0x18096a723: mov rcx, r14
    rcx = v6188;

    // 0x18096a72a: mov r13, r14
    r13 = v6188;

    // 0x18096a74e: mov rax, qword ptr [rbp - 0x48]
    rax = v4621;

    // 0x18096a752: or rax, qword ptr [rbp - 0x60]
    rax = t116;

    // 0x18096a75a: or rax, qword ptr [rbp - 0x78]
    rax = v6253;

    // 0x18096a75e: mov rdx, rax
    rdx = v6271;

    // 0x18096a761: mov r14, qword ptr [rbp - 0xf0]
    r14 = v3552;

    // 0x18096a768: imul rdx, r14
    rdx = t117;

    // 0x18096a772: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2805;

    // 0x18096a77d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5971;

    // 0x18096a797: sub rdi, rdx
    rdi = t118;

    // 0x18096a79a: add rdi, r11
    rdi = v6343;

    // 0x18096a79d: mov r8, rdi
    r8 = v6351;

    // 0x18096a7b1: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4933;

    // 0x18096a7bc: mov r11, r14
    r11 = v6280;

    // 0x18096a7bf: sub r11, rdx
    r11 = t119;

    // 0x18096a7c2: sub r11, r8
    r11 = v6379;

    // 0x18096a7c5: add rdx, rsi
    rdx = t120;

    // 0x18096a7c8: add rdx, r8
    rdx = v6395;

    // 0x18096a7cb: mov r8, r10
    r8 = v5896;

    // 0x18096a7ce: mov rcx, r15
    rcx = v5956;

    // 0x18096a7d1: or r8, r15
    r8 = v5956;

    // 0x18096a7d8: add rdx, r11
    rdx = v6403;

    // 0x18096a7e0: mov r15, qword ptr [rbp - 0x40]
    r15 = v2807;

    // 0x18096a7f3: mov r14, qword ptr [rbp - 0x80]
    r14 = v2947;

    // 0x18096a7fa: mov r13, qword ptr [rbp - 0x120]
    r13 = v3080;

    // 0x18096a801: mov r11, qword ptr [rbp - 0x118]
    r11 = v3093;

    // 0x18096a808: sub r13, r11
    r13 = t121;

    // 0x18096a80b: mov rdx, rax
    rdx = v6271;

    // 0x18096a80e: imul rdx, r13
    rdx = t122;

    // 0x18096a812: sub r14, r11
    r14 = t123;

    // 0x18096a815: add r11, rdx
    r11 = t124;

    // 0x18096a818: sub r14, rdx
    r14 = t125;

    // 0x18096a81b: sub r13, rdx
    r13 = t126;

    // 0x18096a822: add r11, r14
    r11 = v6499;

    // 0x18096a825: sub r13, r14
    r13 = v6515;

    // 0x18096a82c: add r13, r11
    r13 = v6527;

    // 0x18096a837: or rax, rdi
    rax = v6271;

    // 0x18096a83a: or rax, rcx
    rax = v6566;

    // 0x18096a83d: mov r14, rcx
    r14 = v6413;

    // 0x18096a840: imul rax, qword ptr [rbp - 0x108]
    rax = t127;

    // 0x18096a848: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3590;

    // 0x18096a84f: sub rdx, rax
    rdx = t128;

    // 0x18096a852: add rax, rsi
    rax = t129;

    // 0x18096a859: add rax, rdx
    rax = v6596;

    // 0x18096a864: mov rax, qword ptr [rbp - 0x128]
    rax = v3106;

    // 0x18096a86b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3439;

    // 0x18096a86f: sub rax, rcx
    rax = t130;

    // 0x18096a872: imul rax, r9
    rax = v6631;

    // 0x18096a876: add rax, rcx
    rax = t131;

    // 0x18096a881: mov rax, qword ptr [rbp - 0x68]
    rax = v3121;

    // 0x18096a899: imul rcx, r9
    rcx = v6674;

    // 0x18096a8a1: mov r8, qword ptr [rbp - 0x130]
    r8 = v3147;

    // 0x18096a8b9: mov r11, qword ptr [rbp - 0x138]
    r11 = v3134;

    // 0x18096a8d3: and bl, byte ptr [rbp - 0x18]
    rbx = t132;

    // 0x18096a8d6: mov r13, r15
    r13 = v6445;

    // 0x18096a8e7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5589;

    // 0x18096a8f9: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4976;

    // 0x18096a902: mov rax, qword ptr [rbp - 0x30]
    rax = v5922;

    // 0x18096a912: or rax, r8
    rax = v6810;

    // 0x18096a915: or rax, rsi
    rax = v6817;

    // 0x18096a918: or rax, rbx
    rax = v6824;

    // 0x18096a91b: imul r11, rax
    r11 = v6726;

    // 0x18096a91f: mul rdx
    rax = v6718;

    // 0x18096a922: add rdx, r11
    rdx = v6838;

    // 0x18096a94b: mov rax, qword ptr [rbp - 0x148]
    rax = v3160;

    // 0x18096a952: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5478;

    // 0x18096a959: imul rax, r9
    rax = v6908;

    // 0x18096a994: add rax, qword ptr [rbp - 0xd8]
    rax = t133;

    // 0x18096a99b: imul rax, qword ptr [rbp - 0x60]
    rax = t134;

    // 0x18096a9a0: mov r11, qword ptr [rbp - 0x160]
    r11 = v3067;

    // 0x18096a9a7: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3041;

    // 0x18096a9be: add rcx, rax
    rcx = t135;

    // 0x18096a9d3: mov r8, qword ptr [rbp - 0x78]
    r8 = v4299;

    // 0x18096a9e5: add rax, rcx
    rax = v7032;

    // 0x18096a9e8: imul rax, qword ptr [rbp - 0x48]
    rax = t136;

    // 0x18096a9ed: sub rcx, rax
    rcx = t137;

    // 0x18096a9fa: add rdx, rcx
    rdx = t138;

    // 0x18096aa0f: sub rcx, rdx
    rcx = v7046;

    // 0x18096aa12: add rsi, rcx
    rsi = t139;

    // 0x18096aa19: sub rcx, rsi
    rcx = v7074;

    // 0x18096aa26: add r9, rcx
    r9 = t140;

    // 0x18096aa2d: add r8, r11
    r8 = v6983;

    // 0x18096aa30: add r8, rax
    r8 = t141;

    // 0x18096aa33: add r8, rdx
    r8 = v7124;

    // 0x18096aa36: add r8, rsi
    r8 = v7132;

    // 0x18096aa39: add r8, r9
    r8 = v7140;

    // 0x18096aa46: add rax, r8
    rax = t142;

    // 0x18096aa49: add rax, qword ptr [rbp - 0x28]
    rax = t143;

    // 0x18096aa54: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v6950;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v7005;

    // 0x18039059f: mov rsp, r12
    rsp = v6300;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t144;
    zmm0 = t145;
    zmm0 = t146;
    zmm0 = t147;
    zmm0 = t148;
    zmm0 = t149;
    zmm0 = t150;
    zmm0 = t151;
    zmm0 = t152;
    zmm0 = t153;
    zmm0 = t154;

    // 0x1803905d6: mov r12, rsp
    r12 = v7204;

    // 0x18009dc00: mov rax, qword ptr [r12]
    rax = v5855;

    // 0x18009dc0e: add rcx, rax
    rcx = t155;

    // 0x18009dc1f: add rdx, rax
    rdx = t156;

    // 0x18009dc2a: add rcx, qword ptr [r12 + 0x50]
    rcx = t157;

    // 0x18009dc39: add rax, rcx
    rax = t158;

    // 0x18064acd6: mov rbp, rsp
    rbp = v8301;

    // 0x18064ace0: mov r10, r12
    r10 = v8218;

    // 0x18064ace3: mov rax, qword ptr [r12]
    rax = v8241;

    // 0x18064aceb: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x18064acf4: mov r14, qword ptr [r12 + 0x38]
    r14 = v6313;

    // 0x18064ad02: mov rbx, qword ptr [r12 + 0x198]
    rbx = v8262;

    // 0x18064ad14: xor rdx, rbx
    rdx = t159;

    // 0x18064ad27: seta r12b
    r12 = t160;

    // 0x18064ad39: mov rcx, rdi
    rcx = v8400;

    // 0x18064ad3c: sub rcx, rdx
    rcx = t161;

    // 0x18064ad49: add r8, rcx
    r8 = t162;

    // 0x18064ad4c: mov rax, qword ptr [r10 + 0x78]
    rax = v6426;

    // 0x18064ad57: imul r8, r12
    r8 = t163;

    // 0x18064ad5b: add rdx, r13
    rdx = t164;

    // 0x18064ad5e: add rdx, r8
    rdx = t165;

    // 0x18064ad68: mov rax, qword ptr [r10 + 0x80]
    rax = v6547;

    // 0x18064ad73: mov rax, qword ptr [r10 + 0xa0]
    rax = v6608;

    // 0x18064ad7e: mov r8, qword ptr [r10 + 0xb8]
    r8 = v2054;

    // 0x18064ad85: mov r11, qword ptr [r10 + 0xf0]
    r11 = v2247;

    // 0x18064ad97: mov rsi, qword ptr [r10 + 0x120]
    rsi = v2058;

    // 0x18064adc5: xor rdx, rbx
    rdx = t166;

    // 0x18064adc8: mov r9, rdi
    r9 = v8400;

    // 0x18064adcb: sub r9, rdx
    r9 = t167;

    // 0x18064add8: add r10, r9
    r10 = t168;

    // 0x18064addb: imul r10, r12
    r10 = t169;

    // 0x18064addf: add rdx, r13
    rdx = t170;

    // 0x18064ade2: add rdx, r10
    rdx = t171;

    // 0x18064adfd: xor rdx, rbx
    rdx = t172;

    // 0x18064ae00: mov r8, rdi
    r8 = v8400;

    // 0x18064ae03: sub r8, rdx
    r8 = t173;

    // 0x18064ae10: add r9, r8
    r9 = t174;

    // 0x18064ae13: imul r9, r12
    r9 = t175;

    // 0x18064ae17: add rdx, r13
    rdx = t176;

    // 0x18064ae1a: add rdx, r9
    rdx = t177;

    // 0x18064ae35: xor rcx, rbx
    rcx = t178;

    // 0x18064ae38: mov rdx, rdi
    rdx = v8400;

    // 0x18064ae3b: sub rdx, rcx
    rdx = t179;

    // 0x18064ae48: add r8, rdx
    r8 = t180;

    // 0x18064ae4b: imul r8, r12
    r8 = t181;

    // 0x18064ae4f: add rcx, r13
    rcx = t182;

    // 0x18064ae52: add rcx, r8
    rcx = t183;

    // 0x18064ae6d: xor rcx, rbx
    rcx = t184;

    // 0x18064ae70: mov rdx, rdi
    rdx = v8400;

    // 0x18064ae73: sub rdx, rcx
    rdx = t185;

    // 0x18064ae80: add r8, rdx
    r8 = t186;

    // 0x18064ae83: imul r8, r12
    r8 = t187;

    // 0x18064ae87: add rcx, r13
    rcx = t188;

    // 0x18064ae8a: add rcx, r8
    rcx = t189;

    // 0x18064aea5: xor rcx, rbx
    rcx = t190;

    // 0x18064aea8: mov rdx, rdi
    rdx = v8400;

    // 0x18064aeab: sub rdx, rcx
    rdx = t191;

    // 0x18064aeb8: add r8, rdx
    r8 = t192;

    // 0x18064aebb: imul r8, r12
    r8 = t193;

    // 0x18064aebf: add rcx, r13
    rcx = t194;

    // 0x18064aec9: add rcx, r8
    rcx = t195;

    // 0x18064aee4: xor rcx, rbx
    rcx = t196;

    // 0x18064aef1: add rax, rcx
    rax = t197;

    // 0x18064af02: xor rcx, rbx
    rcx = t198;

    // 0x18064af05: add rcx, qword ptr [rbp - 0x60]
    rcx = t199;

    // 0x18064af0d: mov rdx, rsi
    rdx = v8922;

    // 0x18064af10: sub rdx, rcx
    rdx = t200;

    // 0x18064af1d: add rax, rdx
    rax = t201;

    // 0x18064af20: imul rax, r12
    rax = t202;

    // 0x18064af24: add rax, rcx
    rax = t203;

    // 0x18064af35: xor rcx, rbx
    rcx = t204;

    // 0x18064af42: sub rax, rcx
    rax = t205;

    // 0x18064af4c: add rcx, r13
    rcx = t206;

    // 0x18064af56: add rdi, rax
    rdi = t207;

    // 0x18064af59: imul rdi, r12
    rdi = t208;

    // 0x18064af67: add rax, rcx
    rax = t209;

    // 0x18064af6e: mov r10, qword ptr [rbp - 8]
    r10 = v8485;

    // 0x18064af72: sub r10, rsi
    r10 = t210;

    // 0x18064af85: mov rsi, rbx
    rsi = v8366;

    // 0x18064af88: seta r13b
    r13 = t211;

    // 0x18064af96: mov r9, r14
    r9 = v8351;

    // 0x18064af99: xor r9, r8
    r9 = t212;

    // 0x18064af9c: imul r9, r8
    r9 = t213;

    // 0x18064afa0: mov rcx, r9
    rcx = v9091;

    // 0x18064afa3: shr rcx, 0x3c
    rcx = t214;

    // 0x18064afa7: mov rdx, r9
    rdx = v9091;

    // 0x18064afaa: shr rdx, 0x20
    rdx = t215;

    // 0x18064afae: shr rdx, cl
    rdx = t216;

    // 0x18064afbb: mov rbx, r14
    rbx = v8351;

    // 0x18064afbe: xor rbx, r11
    rbx = t217;

    // 0x18064afc1: imul rbx, r11
    rbx = t218;

    // 0x18064afc5: mov rcx, rbx
    rcx = v9131;

    // 0x18064afc8: shr rcx, 0x3c
    rcx = t219;

    // 0x18064afcc: mov rax, rbx
    rax = v9131;

    // 0x18064afcf: shr rax, 0x20
    rax = t220;

    // 0x18064afd3: shr rax, cl
    rax = t221;

    // 0x18064afd6: xor rdx, r9
    rdx = t222;

    // 0x18064afd9: imul rdx, r8
    rdx = t223;

    // 0x18064afdd: xor rax, rbx
    rax = t224;

    // 0x18064afe0: imul rax, r11
    rax = t225;

    // 0x18064afee: mov r11, r14
    r11 = v8351;

    // 0x18064aff1: xor r11, r9
    r11 = t226;

    // 0x18064aff4: imul r11, r9
    r11 = t227;

    // 0x18064aff8: mov rcx, r11
    rcx = v9193;

    // 0x18064affb: shr rcx, 0x3c
    rcx = t228;

    // 0x18064afff: mov r8, r11
    r8 = v9193;

    // 0x18064b002: shr r8, 0x20
    r8 = t229;

    // 0x18064b006: shr r8, cl
    r8 = t230;

    // 0x18064b009: xor r8, r11
    r8 = t231;

    // 0x18064b00c: imul r8, r9
    r8 = t232;

    // 0x18064b010: xor r8, rdx
    r8 = t233;

    // 0x18064b01d: mov r11, r14
    r11 = v8351;

    // 0x18064b020: xor r11, r9
    r11 = t234;

    // 0x18064b023: imul r11, r9
    r11 = t235;

    // 0x18064b027: mov rcx, r11
    rcx = v9251;

    // 0x18064b02a: shr rcx, 0x3c
    rcx = t236;

    // 0x18064b02e: mov rbx, r11
    rbx = v9251;

    // 0x18064b031: shr rbx, 0x20
    rbx = t237;

    // 0x18064b035: shr rbx, cl
    rbx = t238;

    // 0x18064b042: xor rcx, r8
    rcx = t239;

    // 0x18064b045: xor rbx, r11
    rbx = t240;

    // 0x18064b048: imul rbx, r9
    rbx = t241;

    // 0x18064b04c: xor rbx, rdx
    rbx = t242;

    // 0x18064b059: xor r9, rbx
    r9 = t243;

    // 0x18064b05c: imul r10, r13
    r10 = t244;

    // 0x18064b064: xor rax, rdx
    rax = t245;

    // 0x18064b078: add rbx, rax
    rbx = t246;

    // 0x18064b07e: or r9, rcx
    r9 = t247;

    // 0x18064b081: sete r8b
    r8 = t248;

    // 0x18064b08f: xor r14, r9
    r14 = t249;

    // 0x18064b092: imul r14, r9
    r14 = t250;

    // 0x18064b096: mov rcx, r14
    rcx = v9384;

    // 0x18064b099: shr rcx, 0x3c
    rcx = t251;

    // 0x18064b09d: mov r11, r14
    r11 = v9384;

    // 0x18064b0a0: shr r11, 0x20
    r11 = t252;

    // 0x18064b0a4: shr r11, cl
    r11 = t253;

    // 0x18064b0a7: xor r11, r14
    r11 = t254;

    // 0x18064b0aa: imul r11, r9
    r11 = t255;

    // 0x18064b0ae: xor r11, rdx
    r11 = t256;

    // 0x18064b0c3: sete al
    rax = t257;

    // 0x18064b0c6: and eax, r8d
    rax = t258;

    // 0x18064b0c9: mov r10, rax
    r10 = v9446;

    // 0x18064b0da: mov rax, qword ptr [rbp - 0x50]
    rax = v8528;

    // 0x18064b0de: mov r9, rax
    r9 = v9468;

    // 0x18064b0e1: xor r9, r8
    r9 = v9466;

    // 0x18064b0e8: mov rcx, r9
    rcx = v9479;

    // 0x18064b0ef: mov rdx, r9
    rdx = v9479;

    // 0x18064b0f6: shr rdx, cl
    rdx = v9494;

    // 0x18064b103: mov r15, rax
    r15 = v9468;

    // 0x18064b106: mov r14, rax
    r14 = v9468;

    // 0x18064b109: xor r15, r11
    r15 = v9508;

    // 0x18064b110: mov rcx, r15
    rcx = v9521;

    // 0x18064b117: mov rax, r15
    rax = v9521;

    // 0x18064b149: mov r15, r14
    r15 = v9512;

    // 0x18064b14c: mov r9, r14
    r9 = v9512;

    // 0x18064b14f: xor r9, rdx
    r9 = v9588;

    // 0x18064b156: mov rcx, r9
    rcx = v9601;

    // 0x18064b15d: mov r11, r9
    r11 = v9601;

    // 0x18064b17e: imul rbx, r10
    rbx = t259;

    // 0x18064b182: mov r9, rsi
    r9 = v9076;

    // 0x18064b189: mov edx, r9d
    rdx = t260;

    // 0x18064b18c: and edx, r12d
    rdx = t261;

    // 0x18064b19d: sub r14, rbx
    r14 = t262;

    // 0x18064b1a0: imul r14, rdx
    r14 = t263;

    // 0x18064b1a7: sete dl
    rdx = t264;

    // 0x18064b1b4: mov r11, r15
    r11 = v9590;

    // 0x18064b1b7: mov rsi, r15
    rsi = v9590;

    // 0x18064b1ba: xor r11, r8
    r11 = v9719;

    // 0x18064b1c1: mov rcx, r11
    rcx = v9732;

    // 0x18064b1c8: mov r15, r11
    r15 = v9732;

    // 0x18064b1d2: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8886;

    // 0x18064b1d6: mov r10, qword ptr [rbp - 0x28]
    r10 = v9030;

    // 0x18064b20e: xor rsi, rdx
    rsi = v9829;

    // 0x18064b215: mov rcx, rsi
    rcx = v9838;

    // 0x18064b21c: mov r8, rsi
    r8 = v9838;

    // 0x18064b230: add r14, rbx
    r14 = t265;

    // 0x18064b233: sub r8, r14
    r8 = t266;

    // 0x18064b240: add rdx, r8
    rdx = t267;

    // 0x18064b251: mov r10, qword ptr [rbp - 0x30]
    r10 = v8338;

    // 0x18064b255: mov r11, r10
    r11 = v9917;

    // 0x18064b258: xor r11, rax
    r11 = t268;

    // 0x18064b25b: imul r11, rax
    r11 = t269;

    // 0x18064b25f: mov rcx, r11
    rcx = v9928;

    // 0x18064b262: shr rcx, 0x3c
    rcx = t270;

    // 0x18064b266: mov r8, r11
    r8 = v9928;

    // 0x18064b269: shr r8, 0x20
    r8 = t271;

    // 0x18064b26d: shr r8, cl
    r8 = t272;

    // 0x18064b27a: sub rsi, r14
    rsi = t273;

    // 0x18064b27d: sub rsi, rdx
    rsi = v9959;

    // 0x18064b280: xor r8, r11
    r8 = t274;

    // 0x18064b283: imul r8, rax
    r8 = t275;

    // 0x18064b291: mov rbx, r10
    rbx = v9917;

    // 0x18064b294: xor rbx, r11
    rbx = t276;

    // 0x18064b297: imul rbx, r11
    rbx = t277;

    // 0x18064b29b: mov rcx, rbx
    rcx = v9997;

    // 0x18064b29e: shr rcx, 0x3c
    rcx = t278;

    // 0x18064b2a2: mov rax, rbx
    rax = v9997;

    // 0x18064b2a5: shr rax, 0x20
    rax = t279;

    // 0x18064b2a9: shr rax, cl
    rax = t280;

    // 0x18064b2ac: xor rax, rbx
    rax = t281;

    // 0x18064b2af: imul rax, r11
    rax = t282;

    // 0x18064b2b3: xor r8, rax
    r8 = t283;

    // 0x18064b2c0: mov rbx, r10
    rbx = v9917;

    // 0x18064b2c3: xor rbx, r11
    rbx = t284;

    // 0x18064b2c6: imul rbx, r11
    rbx = t285;

    // 0x18064b2ca: mov rcx, rbx
    rcx = v10055;

    // 0x18064b2cd: shr rcx, 0x3c
    rcx = t286;

    // 0x18064b2d1: mov r15, rbx
    r15 = v10055;

    // 0x18064b2d4: shr r15, 0x20
    r15 = t287;

    // 0x18064b2d8: shr r15, cl
    r15 = t288;

    // 0x18064b2e5: xor rcx, r8
    rcx = t289;

    // 0x18064b2e8: xor r15, rbx
    r15 = t290;

    // 0x18064b2eb: imul r15, r11
    r15 = t291;

    // 0x18064b2ef: xor r15, rax
    r15 = t292;

    // 0x18064b2fc: xor r8, r15
    r8 = t293;

    // 0x18064b2ff: or r8, rcx
    r8 = t294;

    // 0x18064b30c: mov rbx, r10
    rbx = v9917;

    // 0x18064b30f: xor rbx, r11
    rbx = t295;

    // 0x18064b312: imul rbx, r11
    rbx = t296;

    // 0x18064b316: mov rcx, rbx
    rcx = v10138;

    // 0x18064b319: shr rcx, 0x3c
    rcx = t297;

    // 0x18064b31d: mov r15, rbx
    r15 = v10138;

    // 0x18064b320: shr r15, 0x20
    r15 = t298;

    // 0x18064b324: shr r15, cl
    r15 = t299;

    // 0x18064b327: xor r15, rbx
    r15 = t300;

    // 0x18064b32a: imul r15, r11
    r15 = t301;

    // 0x18064b32e: xor r15, rax
    r15 = t302;

    // 0x18064b33b: xor rcx, r15
    rcx = t303;

    // 0x18064b33e: mov ebx, r13d
    rbx = t304;

    // 0x18064b341: and bl, r9b
    rbx = t305;

    // 0x18064b344: movzx r9d, bl
    r9 = t306;

    // 0x18064b34c: imul rsi, r9
    rsi = t307;

    // 0x18064b350: or rcx, r8
    rcx = t308;

    // 0x18064b359: sete r15b
    r15 = t309;

    // 0x18064b35d: and r15d, r13d
    r15 = t310;

    // 0x18064b36a: mov r11, r10
    r11 = v9917;

    // 0x18064b36d: xor r11, r8
    r11 = t311;

    // 0x18064b370: imul r11, r8
    r11 = t312;

    // 0x18064b374: mov rcx, r11
    rcx = v10253;

    // 0x18064b377: shr rcx, 0x3c
    rcx = t313;

    // 0x18064b37b: mov r13, r11
    r13 = v10253;

    // 0x18064b37e: shr r13, 0x20
    r13 = t314;

    // 0x18064b382: shr r13, cl
    r13 = t315;

    // 0x18064b385: xor r13, r11
    r13 = t316;

    // 0x18064b388: imul r13, r8
    r13 = t317;

    // 0x18064b38c: xor r13, rax
    r13 = t318;

    // 0x18064b38f: mov rax, r13
    rax = v10293;

    // 0x18064b392: sub rax, r14
    rax = t319;

    // 0x18064b395: sub rax, rdx
    rax = v10302;

    // 0x18064b398: sub rax, rsi
    rax = t320;

    // 0x18064b3a5: add rcx, rax
    rcx = t321;

    // 0x18064b3a8: add r14, qword ptr [rbp - 0x70]
    r14 = t322;

    // 0x18064b3ac: add r14, rdx
    r14 = v10336;

    // 0x18064b3af: add r14, rsi
    r14 = t323;

    // 0x18064b3b2: imul rcx, r15
    rcx = t324;

    // 0x18064b3bd: add r14, rcx
    r14 = t325;

    // 0x18064b3c4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8472;

    // 0x18064b3c8: mov r9, rcx
    r9 = v10394;

    // 0x18064b3cb: shr r9, 0x28
    r9 = t326;

    // 0x18064b3d4: lea rsi, [rcx + rax]
    rsi = t327;

    // 0x18064b3e2: and rsi, r8
    rsi = t328;

    // 0x18064b3e8: adc r9d, 0
    r9 = t329;

    // 0x18064b3f6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8948;

    // 0x18064b3fa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9030;

    // 0x18064b402: shl r9, 0x28
    r9 = t330;

    // 0x18064b406: or r9, rsi
    r9 = t331;

    // 0x18064b409: mov r14, qword ptr [rbp - 0x20]
    r14 = v9678;

    // 0x18064b40d: or r14, rdi
    r14 = v10466;

    // 0x18064b41a: mov rbx, qword ptr [rbp - 0x90]
    rbx = v8428;

    // 0x18064b421: mov rdi, rbx
    rdi = v10477;

    // 0x18064b424: and rdi, rsi
    rdi = t332;

    // 0x18064b427: add rdi, rdi
    rdi = t333;

    // 0x18064b42a: add rsi, rbx
    rsi = t334;

    // 0x18064b42d: mov rdx, rsi
    rdx = v10496;

    // 0x18064b430: sub rsi, rdi
    rsi = t335;

    // 0x18064b433: mov rdi, rbx
    rdi = v10477;

    // 0x18064b436: and rdi, r8
    rdi = t336;

    // 0x18064b439: and rdx, r8
    rdx = t337;

    // 0x18064b43c: and rsi, r8
    rsi = t338;

    // 0x18064b43f: mov rax, r10
    rax = v9917;

    // 0x18064b442: sub rax, r9
    rax = t339;

    // 0x18064b449: or r15, qword ptr [rbp - 0x10]
    r15 = t340;

    // 0x18064b44d: mov r10, r15
    r10 = v10558;

    // 0x18064b450: or r10, r14
    r10 = t341;

    // 0x18064b453: mov rcx, r10
    rcx = v10567;

    // 0x18064b456: imul rcx, rax
    rcx = t342;

    // 0x18064b45a: add rcx, r9
    rcx = t343;

    // 0x18064b461: mov r8, rbx
    r8 = v10477;

    // 0x18064b464: shr r8, 0x28
    r8 = t344;

    // 0x18064b468: mov r11, rbx
    r11 = v10477;

    // 0x18064b46b: shr r11, 0x27
    r11 = t345;

    // 0x18064b46f: and r11d, 0x7df39c
    r11 = t346;

    // 0x18064b47b: seta al
    rax = t347;

    // 0x18064b47e: or eax, r11d
    rax = t348;

    // 0x18064b484: adc r8d, 0
    r8 = t349;

    // 0x18064b48c: mov rdx, qword ptr [rbp - 8]
    rdx = v9316;

    // 0x18064b490: mov rcx, qword ptr [rdx + rcx]
    rcx = v3134;

    // 0x18064b498: sub r8d, eax
    r8 = t350;

    // 0x18064b49b: add r8d, 0xffbef9ce
    r8 = t351;

    // 0x18064b4a2: shl r8, 0x28
    r8 = t352;

    // 0x18064b4a6: or r8, rsi
    r8 = t353;

    // 0x18064b4a9: mov r11, rbx
    r11 = v10477;

    // 0x18064b4ac: sub r11, r8
    r11 = t354;

    // 0x18064b4af: mov rdx, r11
    rdx = v10718;

    // 0x18064b4b2: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9446;

    // 0x18064b4b6: imul rdx, rsi
    rdx = t355;

    // 0x18064b4c4: xor rdi, qword ptr [rbp - 0x48]
    rdi = t356;

    // 0x18064b4d2: add rcx, rdi
    rcx = t357;

    // 0x18064b4d5: mov r12, qword ptr [rbp - 0x38]
    r12 = v8515;

    // 0x18064b4d9: xor rcx, r12
    rcx = t358;

    // 0x18064b4dc: mov rax, rcx
    rax = v10755;

    // 0x18064b4df: sub rax, r8
    rax = t359;

    // 0x18064b4e2: add r8, rdx
    r8 = t360;

    // 0x18064b4e5: sub rax, rdx
    rax = t361;

    // 0x18064b4e8: sub r11, rdx
    r11 = t362;

    // 0x18064b4eb: imul rax, r14
    rax = t363;

    // 0x18064b4ef: add r8, rax
    r8 = t364;

    // 0x18064b4f2: sub r11, rax
    r11 = t365;

    // 0x18064b4f5: imul r11, r15
    r11 = t366;

    // 0x18064b4f9: add r11, r8
    r11 = t367;

    // 0x18064b4fc: mov r8, qword ptr [rbp - 0x68]
    r8 = v8500;

    // 0x18064b500: mov rax, qword ptr [rbp - 0x58]
    rax = v8472;

    // 0x18064b504: sub r8, rax
    r8 = t368;

    // 0x18064b507: imul r8, r10
    r8 = t369;

    // 0x18064b50b: add r8, rax
    r8 = t370;

    // 0x18064b50e: mov r10, rax
    r10 = v10830;

    // 0x18064b511: sub r10, r9
    r10 = t371;

    // 0x18064b514: mov rax, r10
    rax = v10854;

    // 0x18064b517: imul rax, rsi
    rax = t372;

    // 0x18064b51b: add r9, rax
    r9 = t373;

    // 0x18064b51e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10539;

    // 0x18064b522: sub rdx, rax
    rdx = t374;

    // 0x18064b525: sub r10, rax
    r10 = t375;

    // 0x18064b528: imul rdx, r14
    rdx = t376;

    // 0x18064b52c: add r9, rdx
    r9 = t377;

    // 0x18064b52f: sub r10, rdx
    r10 = t378;

    // 0x18064b532: imul r10, r15
    r10 = t379;

    // 0x18064b536: add r10, r9
    r10 = t380;

    // 0x18064b539: sub rcx, rbx
    rcx = t381;

    // 0x18064b53c: sub r12, rbx
    r12 = t382;

    // 0x18064b53f: imul rcx, r14
    rcx = t383;

    // 0x18064b547: sub r12, rcx
    r12 = t384;

    // 0x18064b54a: imul r12, r15
    r12 = t385;

    // 0x18064b54e: add r12, rcx
    r12 = t386;

    // 0x18064b551: add r12, rbx
    r12 = t387;

    // 0x18064b558: sub rdi, qword ptr [rbp - 0x98]
    rdi = t388;

    // 0x18064b569: add rdx, rdi
    rdx = t389;

    // 0x18064b56c: imul rdx, r14
    rdx = t390;

    // 0x18064b575: mov r14, qword ptr [rbp - 8]
    r14 = v10671;

    // 0x18064b584: mov r9, r14
    r9 = v11020;

    // 0x18064b597: mov r12, qword ptr [rbp - 0xb8]
    r12 = v8323;

    // 0x18064b5d1: mov r9, qword ptr [rbp - 0x80]
    r9 = v10375;

    // 0x18064b5d5: lea r9, [rdi + r9 + 0x3534b]
    r9 = t391;

    // 0x18064b5e1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v10580;

    // 0x18064b5ff: mov r8, qword ptr [rbp - 0x38]
    r8 = v10977;

    // 0x18064b620: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8978;

    // 0x18064b627: sub rsi, qword ptr [rbp - 0xb0]
    rsi = t392;

    // 0x18064b632: sub rsi, rdx
    rsi = t393;

    // 0x18064b635: add rax, rsi
    rax = t394;

    // 0x18064b638: add rax, rcx
    rax = v11266;

    // 0x18064b63b: add rsi, qword ptr [rbp - 0x50]
    rsi = v11258;

    // 0x18064b63f: add rdx, qword ptr [rbp - 0x28]
    rdx = t395;

    // 0x18064b643: mov r10, qword ptr [rbp - 0x10]
    r10 = v10206;

    // 0x18064b647: imul rax, r10
    rax = t396;

    // 0x18064b64b: sub rsi, rax
    rsi = t397;

    // 0x18064b64e: add rdx, rax
    rdx = t398;

    // 0x18064b651: mov r11, qword ptr [rbp - 0x88]
    r11 = v10235;

    // 0x18064b658: imul rsi, r11
    rsi = t399;

    // 0x18064b65c: add rdx, rsi
    rdx = t400;

    // 0x18064b671: xor rax, qword ptr [rbp - 0x48]
    rax = t401;

    // 0x18064b67f: add rcx, rax
    rcx = t402;

    // 0x18064b682: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8325;

    // 0x18064b686: mov rax, qword ptr [rbp - 0x68]
    rax = v8500;

    // 0x18064b68a: sub rax, rdx
    rax = t403;

    // 0x18064b68d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9331;

    // 0x18064b694: sub rax, rsi
    rax = t404;

    // 0x18064b697: add rcx, rax
    rcx = t405;

    // 0x18064b69a: imul rcx, r10
    rcx = t406;

    // 0x18064b69e: sub r13, rsi
    r13 = t407;

    // 0x18064b6a1: sub r13, rcx
    r13 = t408;

    // 0x18064b6ae: add rax, r13
    rax = t409;

    // 0x18064b6b1: add rsi, rdx
    rsi = t410;

    // 0x18064b6b4: add rsi, rcx
    rsi = t411;

    // 0x18064b6c1: add rcx, rsi
    rcx = t412;

    // 0x18064b6c4: imul rax, r11
    rax = t413;

    // 0x18064b6c8: add rcx, rax
    rcx = t414;

    // 0x18064b6d3: mov r8, qword ptr [rbp - 0x60]
    r8 = v8353;

    // 0x18064b6d7: mov rcx, rdx
    rcx = v11364;

    // 0x18064b6da: add rcx, r8
    rcx = t415;

    // 0x18064b6e7: add rax, rcx
    rax = t416;

    // 0x18064b6f2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9446;

    // 0x18064b6f6: imul rdi, rcx
    rdi = t417;

    // 0x18064b704: imul rax, rcx
    rax = t418;

    // 0x18064b712: add rcx, rax
    rcx = t419;

    // 0x18064b715: imul rcx, qword ptr [rbp - 0x20]
    rcx = t420;

    // 0x18064b71a: sub rax, rcx
    rax = t421;

    // 0x18064b727: add rdx, rax
    rdx = t422;

    // 0x18064b72a: imul rdx, r10
    rdx = t423;

    // 0x18064b72e: sub rax, rdx
    rax = t424;

    // 0x18064b73b: add rsi, rax
    rsi = t425;

    // 0x18064b73e: imul rsi, r11
    rsi = t426;

    // 0x18064b742: add rdi, r8
    rdi = t427;

    // 0x18064b745: add rdi, rcx
    rdi = t428;

    // 0x18064b748: add rdi, rdx
    rdi = t429;

    // 0x18064b74b: add rdi, rsi
    rdi = t430;

    // 0x18064b758: add rax, rdi
    rax = t431;

    // 0x18064b75b: add rax, r9
    rax = t432;

    // 0x18064b765: pop rbp
    rbp = v7182;

    // 0x1803d60ae: mov rsp, r12
    rsp = v11067;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v11156;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6313;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10820;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10918;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6608;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6643;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10844;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v11202;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11326;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801987f6: mov rdi, rcx
    rdi = v11666;

    // 0x180198803: mov r8, rcx
    r8 = v11666;

    // 0x180198806: imul r8, rax
    r8 = t433;

    // 0x18019880a: mov r14, r8
    r14 = v11804;

    // 0x18019880d: shr r14, 0x20
    r14 = t434;

    // 0x180198811: mov rcx, r8
    rcx = v11804;

    // 0x180198814: shr rcx, 0x3c
    rcx = t435;

    // 0x180198818: shr r14, cl
    r14 = t436;

    // 0x18019881b: mov rsi, rdx
    rsi = v11668;

    // 0x18019881e: xor r14, r8
    r14 = t437;

    // 0x180198821: imul r14, rax
    r14 = t438;

    // 0x180198825: xor r14, rdi
    r14 = t439;

    // 0x180198832: imul rax, r14
    rax = t440;

    // 0x18019883d: neg rax
    rax = t441;

    // 0x180198840: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019884e: imul rax, r14
    rax = t442;

    // 0x180198859: neg rax
    rax = t443;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019886a: imul rax, r14
    rax = t444;

    // 0x180198875: neg rax
    rax = t445;

    // 0x180198878: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180198886: imul rax, r14
    rax = t446;

    // 0x180198894: xor r8, rdi
    r8 = t447;

    // 0x180198897: xor r8, rax
    r8 = t448;

    // 0x1801988a4: imul rax, r14
    rax = t449;

    // 0x1801988af: sub r9, rax
    r9 = t450;

    // 0x1801988b2: call r9
    rsp = 0x7fff001feef0;

    // 0x1803badf2: call 0x180390136
    *(uint64_t*)0x7fff001fee38 = 0x1803badf7;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t451;
    *(uint8_t*)0x7fff001fee4e = t452;
    *(uint8_t*)0x7fff001fee4d = t453;
    *(uint8_t*)0x7fff001fee4c = t454;
    *(uint8_t*)0x7fff001fee4b = t455;
    *(uint8_t*)0x7fff001fee4a = t456;
    *(uint8_t*)0x7fff001fee49 = t457;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t458;
    *(uint8_t*)0x7fff001fee7e = t459;
    *(uint8_t*)0x7fff001fee7d = t460;
    *(uint8_t*)0x7fff001fee7c = t461;
    *(uint8_t*)0x7fff001fee7b = t462;
    *(uint8_t*)0x7fff001fee7a = t463;
    *(uint8_t*)0x7fff001fee79 = t464;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t465;
    *(uint8_t*)0x7fff001fee26 = t466;
    *(uint8_t*)0x7fff001fee25 = t467;
    *(uint8_t*)0x7fff001fee24 = t468;
    *(uint8_t*)0x7fff001fee23 = t469;
    *(uint8_t*)0x7fff001fee22 = t470;
    *(uint8_t*)0x7fff001fee21 = t471;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t472;
    *(uint8_t*)0x7fff001feebe = t473;
    *(uint8_t*)0x7fff001feebd = t474;
    *(uint8_t*)0x7fff001feebc = t475;
    *(uint8_t*)0x7fff001feebb = t476;
    *(uint8_t*)0x7fff001feeba = t477;
    *(uint8_t*)0x7fff001feeb9 = t478;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t479;
    *(uint8_t*)0x7fff001feec6 = t480;
    *(uint8_t*)0x7fff001feec5 = t481;
    *(uint8_t*)0x7fff001feec4 = t482;
    *(uint8_t*)0x7fff001feec3 = t483;
    *(uint8_t*)0x7fff001feec2 = t484;
    *(uint8_t*)0x7fff001feec1 = t485;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t486;
    *(uint8_t*)0x7fff001feee6 = t487;
    *(uint8_t*)0x7fff001feee5 = t488;
    *(uint8_t*)0x7fff001feee4 = t489;
    *(uint8_t*)0x7fff001feee3 = t490;
    *(uint8_t*)0x7fff001feee2 = t491;
    *(uint8_t*)0x7fff001feee1 = t492;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t493;
    *(uint8_t*)0x7fff001feefe = t494;
    *(uint8_t*)0x7fff001feefd = t495;
    *(uint8_t*)0x7fff001feefc = t496;
    *(uint8_t*)0x7fff001feefb = t497;
    *(uint8_t*)0x7fff001feefa = t498;
    *(uint8_t*)0x7fff001feef9 = t499;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t500;
    *(uint8_t*)0x7fff001fef0e = t501;
    *(uint8_t*)0x7fff001fef0d = t502;
    *(uint8_t*)0x7fff001fef0c = t503;
    *(uint8_t*)0x7fff001fef0b = t504;
    *(uint8_t*)0x7fff001fef0a = t505;
    *(uint8_t*)0x7fff001fef09 = t506;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t507;
    *(uint8_t*)0x7fff001fef36 = t508;
    *(uint8_t*)0x7fff001fef35 = t509;
    *(uint8_t*)0x7fff001fef34 = t510;
    *(uint8_t*)0x7fff001fef33 = t511;
    *(uint8_t*)0x7fff001fef32 = t512;
    *(uint8_t*)0x7fff001fef31 = t513;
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
    *(uint8_t*)0x7fff001fef67 = t514;
    *(uint8_t*)0x7fff001fef66 = t515;
    *(uint8_t*)0x7fff001fef65 = t516;
    *(uint8_t*)0x7fff001fef64 = t517;
    *(uint8_t*)0x7fff001fef63 = t518;
    *(uint8_t*)0x7fff001fef62 = t519;
    *(uint8_t*)0x7fff001fef61 = t520;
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
    *(uint8_t*)0x7fff001fef7f = t521;
    *(uint8_t*)0x7fff001fef7e = t522;
    *(uint8_t*)0x7fff001fef7d = t523;
    *(uint8_t*)0x7fff001fef7c = t524;
    *(uint8_t*)0x7fff001fef7b = t525;
    *(uint8_t*)0x7fff001fef7a = t526;
    *(uint8_t*)0x7fff001fef79 = t527;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t528;
    *(uint8_t*)0x7fff001fefbe = t529;
    *(uint8_t*)0x7fff001fefbd = t530;
    *(uint8_t*)0x7fff001fefbc = t531;
    *(uint8_t*)0x7fff001fefbb = t532;
    *(uint8_t*)0x7fff001fefba = t533;
    *(uint8_t*)0x7fff001fefb9 = t534;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803bae01: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a80d16: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a80d24: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180a80d39: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180969bd2: push rbp
    *(uint8_t*)0x7fff001fee37 = t528;
    *(uint8_t*)0x7fff001fee36 = t529;
    *(uint8_t*)0x7fff001fee35 = t530;
    *(uint8_t*)0x7fff001fee34 = t531;
    *(uint8_t*)0x7fff001fee33 = t532;
    *(uint8_t*)0x7fff001fee32 = t533;
    *(uint8_t*)0x7fff001fee31 = t534;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180969c01: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6de7954358eaa140;

    // 0x180969c07: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x180969c14: cmp r15, rax
    *(bytes<0>*)<sym> = 0xeba7bfdf5feebfb2;

    // 0x180969c2f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xeba7bfdf5feebfb1;

    // 0x180969c36: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v2877;

    // 0x180969c7b: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v2947;

    // 0x180969c8c: mov qword ptr [rbp - 0x140], r9
    *(uint64_t*)0x7fff001fecf0 = v2970;

    // 0x180969ca2: mov qword ptr [rbp - 0x150], rdi
    *(uint64_t*)0x7fff001fece0 = v2997;

    // 0x180969cad: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v3016;

    // 0x180969cc6: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3041;

    // 0x180969cd1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t535;
    *(uint8_t*)0x7fff001fee26 = t536;
    *(uint8_t*)0x7fff001fee25 = t537;
    *(uint8_t*)0x7fff001fee24 = t538;
    *(uint8_t*)0x7fff001fee23 = t539;
    *(uint8_t*)0x7fff001fee22 = t540;
    *(uint8_t*)0x7fff001fee21 = t541;
    *(uint64_t*)0x7fff001fee20 = v3054;

    // 0x180969cd9: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v3067;

    // 0x180969ce7: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t542;
    *(uint8_t*)0x7fff001fed16 = t543;
    *(uint8_t*)0x7fff001fed15 = t544;
    *(uint8_t*)0x7fff001fed14 = t545;
    *(uint8_t*)0x7fff001fed13 = t546;
    *(uint8_t*)0x7fff001fed12 = t547;
    *(uint8_t*)0x7fff001fed11 = t548;
    *(uint64_t*)0x7fff001fed10 = v3080;

    // 0x180969cf5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t549;
    *(uint8_t*)0x7fff001fed1e = t550;
    *(uint8_t*)0x7fff001fed1d = t551;
    *(uint8_t*)0x7fff001fed1c = t552;
    *(uint8_t*)0x7fff001fed1b = t553;
    *(uint8_t*)0x7fff001fed1a = t554;
    *(uint8_t*)0x7fff001fed19 = t555;
    *(uint64_t*)0x7fff001fed18 = v3093;

    // 0x180969d03: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t556;
    *(uint8_t*)0x7fff001fed0e = t557;
    *(uint8_t*)0x7fff001fed0d = t558;
    *(uint8_t*)0x7fff001fed0c = t559;
    *(uint8_t*)0x7fff001fed0b = t560;
    *(uint8_t*)0x7fff001fed0a = t561;
    *(uint8_t*)0x7fff001fed09 = t562;
    *(uint64_t*)0x7fff001fed08 = v3106;

    // 0x180969d18: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3121;

    // 0x180969d23: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3134;

    // 0x180969d31: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v3147;

    // 0x180969d3f: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v3160;

    // 0x180969d58: movdqu xmmword ptr [rax + r10], xmm0
    *(uint128_t*)0x7fff001fecc0 = 0x7321eadc36e5370e;

    // 0x180969dac: mov qword ptr [rdx + rax], rdi
    *(uint64_t*)0x7fff001fecc0 = v3258;

    // 0x180969de0: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3318;

    // 0x180969df5: mov dword ptr [rdi + rdx], eax
    *(uint32_t*)0x7fff001fecc0 = 0xd70638ee;

    // 0x180969e28: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t563;
    *(uint8_t*)0x7fff001fee06 = t564;
    *(uint8_t*)0x7fff001fee05 = t565;
    *(uint8_t*)0x7fff001fee04 = t566;
    *(uint8_t*)0x7fff001fee03 = t567;
    *(uint8_t*)0x7fff001fee02 = t568;
    *(uint8_t*)0x7fff001fee01 = t569;
    *(uint64_t*)0x7fff001fee00 = v3376;

    // 0x180969e71: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3490;

    // 0x180969e88: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v3512;

    // 0x180969e9c: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v3533;

    // 0x180969ea6: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t570;
    *(uint8_t*)0x7fff001fed46 = t571;
    *(uint8_t*)0x7fff001fed45 = t572;
    *(uint8_t*)0x7fff001fed44 = t573;
    *(uint8_t*)0x7fff001fed43 = t574;
    *(uint8_t*)0x7fff001fed42 = t575;
    *(uint8_t*)0x7fff001fed41 = t576;
    *(uint64_t*)0x7fff001fed40 = v3552;

    // 0x180969eb0: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t577;
    *(uint8_t*)0x7fff001fed2e = t578;
    *(uint8_t*)0x7fff001fed2d = t579;
    *(uint8_t*)0x7fff001fed2c = t580;
    *(uint8_t*)0x7fff001fed2b = t581;
    *(uint8_t*)0x7fff001fed2a = t582;
    *(uint8_t*)0x7fff001fed29 = t583;
    *(uint64_t*)0x7fff001fed28 = v3571;

    // 0x180969eba: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3590;

    // 0x180969ec4: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3439;

    // 0x180969eee: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x30;

    // 0x180969f02: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180969f23: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3752;

    // 0x180969f51: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3813;

    // 0x180969f7c: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v3867;

    // 0x180969f8a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3894;

    // 0x18096a082: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v4172;

    // 0x18096a096: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4192;

    // 0x18096a0db: cmp r9, rax
    *(bytes<0>*)<sym> = 0x75b48a9fed554a31;

    // 0x18096a0e8: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4299;

    // 0x18096a0fc: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2bc60c9289ba721a;

    // 0x18096a1ec: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x18096a1f7: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4621;

    // 0x18096a217: and ecx, eax
    *(bytes<0>*)<sym> = t584;

    // 0x18096a21c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t585;
    *(uint8_t*)0x7fff001fedd6 = t586;
    *(uint8_t*)0x7fff001fedd5 = t587;
    *(uint8_t*)0x7fff001fedd4 = t588;
    *(uint8_t*)0x7fff001fedd3 = t589;
    *(uint8_t*)0x7fff001fedd2 = t590;
    *(uint8_t*)0x7fff001fedd1 = t591;
    *(uint64_t*)0x7fff001fedd0 = v4660;

    // 0x18096a24f: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t592;
    *(uint8_t*)0x7fff001fed5e = t593;
    *(uint8_t*)0x7fff001fed5d = t594;
    *(uint8_t*)0x7fff001fed5c = t595;
    *(uint8_t*)0x7fff001fed5b = t596;
    *(uint8_t*)0x7fff001fed5a = t597;
    *(uint8_t*)0x7fff001fed59 = t598;
    *(uint64_t*)0x7fff001fed58 = v4731;

    // 0x18096a2e2: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x18096a2fc: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4933;

    // 0x18096a319: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9e171347d8e78e91;

    // 0x18096a323: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v4976;

    // 0x18096a366: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x523def6ed053eea1;

    // 0x18096a3b8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x26ae9fc1fc7c0d74;

    // 0x18096a3c1: mov dword ptr [rbp - 0x4c], edx
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x18096a3f6: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t599;
    *(uint8_t*)0x7fff001fed9e = t600;
    *(uint8_t*)0x7fff001fed9d = t601;
    *(uint8_t*)0x7fff001fed9c = t602;
    *(uint8_t*)0x7fff001fed9b = t603;
    *(uint8_t*)0x7fff001fed9a = t604;
    *(uint8_t*)0x7fff001fed99 = t605;
    *(uint64_t*)0x7fff001fed98 = v4931;

    // 0x18096a403: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v4950;

    // 0x18096a47c: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5387;

    // 0x18096a4a8: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5440;

    // 0x18096a4c0: cmp rax, rcx
    *(bytes<0>*)<sym> = t606;

    // 0x18096a4cf: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5478;

    // 0x18096a515: mov qword ptr [rcx + r15], r13
    *(uint64_t*)0x7fff001fecc0 = v5539;

    // 0x18096a52f: cmp rbx, rax
    *(bytes<0>*)<sym> = t607;

    // 0x18096a536: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5589;

    // 0x18096a571: mov qword ptr [rcx + r15], r13
    *(uint64_t*)0x7fff001fecc0 = v5644;

    // 0x18096a591: cmp r10, rcx
    *(bytes<0>*)<sym> = t608;

    // 0x18096a60c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t609;
    *(uint8_t*)0x7fff001fee0e = t610;
    *(uint8_t*)0x7fff001fee0d = t611;
    *(uint8_t*)0x7fff001fee0c = t612;
    *(uint8_t*)0x7fff001fee0b = t613;
    *(uint8_t*)0x7fff001fee0a = t614;
    *(uint8_t*)0x7fff001fee09 = t615;
    *(uint64_t*)0x7fff001fee08 = v5847;

    // 0x18096a63a: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v5922;

    // 0x18096a660: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t616;
    *(uint8_t*)0x7fff001fee26 = t617;
    *(uint8_t*)0x7fff001fee25 = t618;
    *(uint8_t*)0x7fff001fee24 = t619;
    *(uint8_t*)0x7fff001fee23 = t620;
    *(uint8_t*)0x7fff001fee22 = t621;
    *(uint8_t*)0x7fff001fee21 = t622;
    *(uint64_t*)0x7fff001fee20 = v5971;

    // 0x18096a756: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t623;
    *(uint8_t*)0x7fff001fedee = t624;
    *(uint8_t*)0x7fff001feded = t625;
    *(uint8_t*)0x7fff001fedec = t626;
    *(uint8_t*)0x7fff001fedeb = t627;
    *(uint8_t*)0x7fff001fedea = t628;
    *(uint8_t*)0x7fff001fede9 = t629;
    *(uint64_t*)0x7fff001fede8 = v6253;

    // 0x18096a779: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t630;
    *(uint8_t*)0x7fff001fee46 = t631;
    *(uint8_t*)0x7fff001fee45 = t632;
    *(uint8_t*)0x7fff001fee44 = t633;
    *(uint8_t*)0x7fff001fee43 = t634;
    *(uint8_t*)0x7fff001fee42 = t635;
    *(uint8_t*)0x7fff001fee41 = t636;
    *(uint64_t*)0x7fff001fee40 = v5855;

    // 0x18096a781: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t637;
    *(uint8_t*)0x7fff001fee7e = t638;
    *(uint8_t*)0x7fff001fee7d = t639;
    *(uint8_t*)0x7fff001fee7c = t640;
    *(uint8_t*)0x7fff001fee7b = t641;
    *(uint8_t*)0x7fff001fee7a = t642;
    *(uint8_t*)0x7fff001fee79 = t643;
    *(uint64_t*)0x7fff001fee78 = v6313;

    // 0x18096a7db: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t644;
    *(uint8_t*)0x7fff001feebe = t645;
    *(uint8_t*)0x7fff001feebd = t646;
    *(uint8_t*)0x7fff001feebc = t647;
    *(uint8_t*)0x7fff001feebb = t648;
    *(uint8_t*)0x7fff001feeba = t649;
    *(uint8_t*)0x7fff001feeb9 = t650;
    *(uint64_t*)0x7fff001feeb8 = v6426;

    // 0x18096a82f: mov qword ptr [r12 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t651;
    *(uint8_t*)0x7fff001feec6 = t652;
    *(uint8_t*)0x7fff001feec5 = t653;
    *(uint8_t*)0x7fff001feec4 = t654;
    *(uint8_t*)0x7fff001feec3 = t655;
    *(uint8_t*)0x7fff001feec2 = t656;
    *(uint8_t*)0x7fff001feec1 = t657;
    *(uint64_t*)0x7fff001feec0 = v6547;

    // 0x18096a85c: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t658;
    *(uint8_t*)0x7fff001feee6 = t659;
    *(uint8_t*)0x7fff001feee5 = t660;
    *(uint8_t*)0x7fff001feee4 = t661;
    *(uint8_t*)0x7fff001feee3 = t662;
    *(uint8_t*)0x7fff001feee2 = t663;
    *(uint8_t*)0x7fff001feee1 = t664;
    *(uint64_t*)0x7fff001feee0 = v6608;

    // 0x18096a879: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t665;
    *(uint8_t*)0x7fff001fef0e = t666;
    *(uint8_t*)0x7fff001fef0d = t667;
    *(uint8_t*)0x7fff001fef0c = t668;
    *(uint8_t*)0x7fff001fef0b = t669;
    *(uint8_t*)0x7fff001fef0a = t670;
    *(uint8_t*)0x7fff001fef09 = t671;
    *(uint64_t*)0x7fff001fef08 = v6643;

    // 0x18096a933: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6686;

    // 0x18096a93b: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v6863;

    // 0x18096a943: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v6855;

    // 0x18096a960: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v6920;

    // 0x18096a982: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6950;

    // 0x18096a9c1: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t672;
    *(uint8_t*)0x7fff001fefe6 = t673;
    *(uint8_t*)0x7fff001fefe5 = t674;
    *(uint8_t*)0x7fff001fefe4 = t675;
    *(uint8_t*)0x7fff001fefe3 = t676;
    *(uint8_t*)0x7fff001fefe2 = t677;
    *(uint8_t*)0x7fff001fefe1 = t678;
    *(uint64_t*)0x7fff001fefe0 = v7005;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v7186;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t679;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed97 = v2075;
    *(uint8_t*)0x7fff001fed96 = v2076;
    *(uint8_t*)0x7fff001fed95 = v2077;
    *(uint8_t*)0x7fff001fed94 = v2078;
    *(uint8_t*)0x7fff001fed93 = v2079;
    *(uint8_t*)0x7fff001fed92 = v2080;
    *(uint8_t*)0x7fff001fed91 = v2081;
    *(uint8_t*)0x7fff001fed8f = v6303;
    *(uint8_t*)0x7fff001fed8e = v6304;
    *(uint8_t*)0x7fff001fed8d = v6305;
    *(uint8_t*)0x7fff001fed8c = v6306;
    *(uint8_t*)0x7fff001fed8b = v6307;
    *(uint8_t*)0x7fff001fed8a = v6308;
    *(uint8_t*)0x7fff001fed89 = v6309;
    *(uint128_t*)0x7fff001fed88 = v7219;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint128_t*)0x7fff001fed98 = 0x2;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t680;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedc7 = v6316;
    *(uint8_t*)0x7fff001fedc6 = v6317;
    *(uint8_t*)0x7fff001fedc5 = v6318;
    *(uint8_t*)0x7fff001fedc4 = v6319;
    *(uint8_t*)0x7fff001fedc3 = v6320;
    *(uint8_t*)0x7fff001fedc2 = v6321;
    *(uint8_t*)0x7fff001fedc1 = v6322;
    *(uint8_t*)0x7fff001fedbf = v2146;
    *(uint8_t*)0x7fff001fedbe = v2147;
    *(uint8_t*)0x7fff001fedbd = v2148;
    *(uint8_t*)0x7fff001fedbc = v2149;
    *(uint8_t*)0x7fff001fedbb = v2150;
    *(uint8_t*)0x7fff001fedba = v2151;
    *(uint8_t*)0x7fff001fedb9 = v2152;
    *(uint128_t*)0x7fff001fedb8 = v7334;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint128_t*)0x7fff001fedc8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x0;
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x7f;
    *(uint8_t*)0x7fff001fedda = 0xff;
    *(uint8_t*)0x7fff001fedd9 = 0xb6;
    *(uint128_t*)0x7fff001fedd8 = 0x17fffb669;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint128_t*)0x7fff001fede8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t681;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee07 = v6435;
    *(uint8_t*)0x7fff001fee06 = v6436;
    *(uint8_t*)0x7fff001fee05 = v6437;
    *(uint8_t*)0x7fff001fee04 = v6438;
    *(uint8_t*)0x7fff001fee03 = v6439;
    *(uint8_t*)0x7fff001fee02 = v6440;
    *(uint8_t*)0x7fff001fee01 = v6441;
    *(uint8_t*)0x7fff001fedff = v2275;
    *(uint8_t*)0x7fff001fedfe = v2276;
    *(uint8_t*)0x7fff001fedfd = v2277;
    *(uint8_t*)0x7fff001fedfc = v2278;
    *(uint8_t*)0x7fff001fedfb = v2279;
    *(uint8_t*)0x7fff001fedfa = v2280;
    *(uint8_t*)0x7fff001fedf9 = v2281;
    *(uint128_t*)0x7fff001fedf8 = v7487;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t682;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = v2316;
    *(uint8_t*)0x7fff001fee16 = v2317;
    *(uint8_t*)0x7fff001fee15 = v2318;
    *(uint8_t*)0x7fff001fee14 = v2319;
    *(uint8_t*)0x7fff001fee13 = v2320;
    *(uint8_t*)0x7fff001fee12 = v2321;
    *(uint8_t*)0x7fff001fee11 = v2322;
    *(uint8_t*)0x7fff001fee0f = v6556;
    *(uint8_t*)0x7fff001fee0e = v6557;
    *(uint8_t*)0x7fff001fee0d = v6558;
    *(uint8_t*)0x7fff001fee0c = v6559;
    *(uint8_t*)0x7fff001fee0b = v6560;
    *(uint8_t*)0x7fff001fee0a = v6561;
    *(uint8_t*)0x7fff001fee09 = v6562;
    *(uint128_t*)0x7fff001fee08 = v7526;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t683;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee37 = v2365;
    *(uint8_t*)0x7fff001fee36 = v2366;
    *(uint8_t*)0x7fff001fee35 = v2367;
    *(uint8_t*)0x7fff001fee34 = v2368;
    *(uint8_t*)0x7fff001fee33 = v2369;
    *(uint8_t*)0x7fff001fee32 = v2370;
    *(uint8_t*)0x7fff001fee31 = v2371;
    *(uint8_t*)0x7fff001fee2f = v6617;
    *(uint8_t*)0x7fff001fee2e = v6618;
    *(uint8_t*)0x7fff001fee2d = v6619;
    *(uint8_t*)0x7fff001fee2c = v6620;
    *(uint8_t*)0x7fff001fee2b = v6621;
    *(uint8_t*)0x7fff001fee2a = v6622;
    *(uint8_t*)0x7fff001fee29 = v6623;
    *(uint128_t*)0x7fff001fee28 = v7603;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t684;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee47 = v2376;
    *(uint8_t*)0x7fff001fee46 = v2377;
    *(uint8_t*)0x7fff001fee45 = v2378;
    *(uint8_t*)0x7fff001fee44 = v2379;
    *(uint8_t*)0x7fff001fee43 = v2380;
    *(uint8_t*)0x7fff001fee42 = v2381;
    *(uint8_t*)0x7fff001fee41 = v2382;
    *(uint8_t*)0x7fff001fee3f = v2357;
    *(uint8_t*)0x7fff001fee3e = v2358;
    *(uint8_t*)0x7fff001fee3d = v2359;
    *(uint8_t*)0x7fff001fee3c = v2360;
    *(uint8_t*)0x7fff001fee3b = v2361;
    *(uint8_t*)0x7fff001fee3a = v2362;
    *(uint8_t*)0x7fff001fee39 = v2363;
    *(uint128_t*)0x7fff001fee38 = v7642;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t685;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee57 = v6652;
    *(uint8_t*)0x7fff001fee56 = v6653;
    *(uint8_t*)0x7fff001fee55 = v6654;
    *(uint8_t*)0x7fff001fee54 = v6655;
    *(uint8_t*)0x7fff001fee53 = v6656;
    *(uint8_t*)0x7fff001fee52 = v6657;
    *(uint8_t*)0x7fff001fee51 = v6658;
    *(uint8_t*)0x7fff001fee4f = v2401;
    *(uint8_t*)0x7fff001fee4e = v2402;
    *(uint8_t*)0x7fff001fee4d = v2403;
    *(uint8_t*)0x7fff001fee4c = v2404;
    *(uint8_t*)0x7fff001fee4b = v2405;
    *(uint8_t*)0x7fff001fee4a = v2406;
    *(uint8_t*)0x7fff001fee49 = v2407;
    *(uint128_t*)0x7fff001fee48 = v7681;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t686;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee87 = v2475;
    *(uint8_t*)0x7fff001fee86 = v2476;
    *(uint8_t*)0x7fff001fee85 = v2477;
    *(uint8_t*)0x7fff001fee84 = v2478;
    *(uint8_t*)0x7fff001fee83 = v2479;
    *(uint8_t*)0x7fff001fee82 = v2480;
    *(uint8_t*)0x7fff001fee81 = v2481;
    *(uint8_t*)0x7fff001fee7f = v2464;
    *(uint8_t*)0x7fff001fee7e = v2465;
    *(uint8_t*)0x7fff001fee7d = v2466;
    *(uint8_t*)0x7fff001fee7c = v2467;
    *(uint8_t*)0x7fff001fee7b = v2468;
    *(uint8_t*)0x7fff001fee7a = v2469;
    *(uint8_t*)0x7fff001fee79 = v2470;
    *(uint128_t*)0x7fff001fee78 = v7796;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t687;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2543;
    *(uint8_t*)0x7fff001feeb6 = v2544;
    *(uint8_t*)0x7fff001feeb5 = v2545;
    *(uint8_t*)0x7fff001feeb4 = v2546;
    *(uint8_t*)0x7fff001feeb3 = v2547;
    *(uint8_t*)0x7fff001feeb2 = v2548;
    *(uint8_t*)0x7fff001feeb1 = v2549;
    *(uint8_t*)0x7fff001feeb0 = v2550;
    *(uint8_t*)0x7fff001feeaf = v2524;
    *(uint8_t*)0x7fff001feeae = v2525;
    *(uint8_t*)0x7fff001feead = v2526;
    *(uint8_t*)0x7fff001feeac = v2527;
    *(uint8_t*)0x7fff001feeab = v2528;
    *(uint8_t*)0x7fff001feeaa = v2529;
    *(uint8_t*)0x7fff001feea9 = v2530;
    *(uint128_t*)0x7fff001feea8 = v7911;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t688;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feec7 = v2554;
    *(uint8_t*)0x7fff001feec6 = v2555;
    *(uint8_t*)0x7fff001feec5 = v2556;
    *(uint8_t*)0x7fff001feec4 = v2557;
    *(uint8_t*)0x7fff001feec3 = v2558;
    *(uint8_t*)0x7fff001feec2 = v2559;
    *(uint8_t*)0x7fff001feec1 = v2560;
    *(uint8_t*)0x7fff001feebf = v2535;
    *(uint8_t*)0x7fff001feebe = v2536;
    *(uint8_t*)0x7fff001feebd = v2537;
    *(uint8_t*)0x7fff001feebc = v2538;
    *(uint8_t*)0x7fff001feebb = v2539;
    *(uint8_t*)0x7fff001feeba = v2540;
    *(uint8_t*)0x7fff001feeb9 = v2541;
    *(uint128_t*)0x7fff001feeb8 = v7950;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t689;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef07 = v2633;
    *(uint8_t*)0x7fff001fef06 = v2634;
    *(uint8_t*)0x7fff001fef05 = v2635;
    *(uint8_t*)0x7fff001fef04 = v2636;
    *(uint8_t*)0x7fff001fef03 = v2637;
    *(uint8_t*)0x7fff001fef02 = v2638;
    *(uint8_t*)0x7fff001fef01 = v2639;
    *(uint8_t*)0x7fff001feeff = v6872;
    *(uint8_t*)0x7fff001feefe = v6873;
    *(uint8_t*)0x7fff001feefd = v6874;
    *(uint8_t*)0x7fff001feefc = v6875;
    *(uint8_t*)0x7fff001feefb = v6876;
    *(uint8_t*)0x7fff001feefa = v6877;
    *(uint8_t*)0x7fff001feef9 = v6878;
    *(uint128_t*)0x7fff001feef8 = v8103;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef18 = 0xffffffffffffff480000000000000000;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18009dc11: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fed8f = t690;
    *(uint8_t*)0x7fff001fed8e = t691;
    *(uint8_t*)0x7fff001fed8d = t692;
    *(uint8_t*)0x7fff001fed8c = t693;
    *(uint8_t*)0x7fff001fed8b = t694;
    *(uint8_t*)0x7fff001fed8a = t695;
    *(uint8_t*)0x7fff001fed89 = t696;
    *(uint64_t*)0x7fff001fed88 = v8241;

    // 0x18009dc22: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fef27 = t697;
    *(uint8_t*)0x7fff001fef26 = t698;
    *(uint8_t*)0x7fff001fef25 = t699;
    *(uint8_t*)0x7fff001fef24 = t700;
    *(uint8_t*)0x7fff001fef23 = t701;
    *(uint8_t*)0x7fff001fef22 = t702;
    *(uint8_t*)0x7fff001fef21 = t703;
    *(uint64_t*)0x7fff001fef20 = v8262;

    // 0x18064acd5: push rbp
    *(uint8_t*)0x7fff001fed77 = t704;
    *(uint8_t*)0x7fff001fed76 = t705;
    *(uint8_t*)0x7fff001fed75 = t706;
    *(uint8_t*)0x7fff001fed74 = t707;
    *(uint8_t*)0x7fff001fed73 = t708;
    *(uint8_t*)0x7fff001fed72 = t709;
    *(uint8_t*)0x7fff001fed71 = t710;
    *(uint64_t*)0x7fff001fed70 = v7182;

    // 0x18064ace7: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fed07 = t711;
    *(uint8_t*)0x7fff001fed06 = t712;
    *(uint8_t*)0x7fff001fed05 = t713;
    *(uint8_t*)0x7fff001fed04 = t714;
    *(uint8_t*)0x7fff001fed03 = t715;
    *(uint8_t*)0x7fff001fed02 = t716;
    *(uint8_t*)0x7fff001fed01 = t717;
    *(uint64_t*)0x7fff001fed00 = v8325;

    // 0x18064acf0: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fed47 = t718;
    *(uint8_t*)0x7fff001fed46 = t719;
    *(uint8_t*)0x7fff001fed45 = t720;
    *(uint8_t*)0x7fff001fed44 = t721;
    *(uint8_t*)0x7fff001fed43 = t722;
    *(uint8_t*)0x7fff001fed42 = t723;
    *(uint8_t*)0x7fff001fed41 = t724;
    *(uint64_t*)0x7fff001fed40 = v8338;

    // 0x18064acfe: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v8353;

    // 0x18064ad24: cmp rbx, rcx
    *(bytes<0>*)<sym> = t725;

    // 0x18064ad50: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fece7 = t726;
    *(uint8_t*)0x7fff001fece6 = t727;
    *(uint8_t*)0x7fff001fece5 = t728;
    *(uint8_t*)0x7fff001fece4 = t729;
    *(uint8_t*)0x7fff001fece3 = t730;
    *(uint8_t*)0x7fff001fece2 = t731;
    *(uint8_t*)0x7fff001fece1 = t732;
    *(uint64_t*)0x7fff001fece0 = v8428;

    // 0x18064ad61: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xed;
    *(uint64_t*)0x7fff001fecb8 = v8323;

    // 0x18064ad6f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fed1f = t733;
    *(uint8_t*)0x7fff001fed1e = t734;
    *(uint8_t*)0x7fff001fed1d = t735;
    *(uint8_t*)0x7fff001fed1c = t736;
    *(uint8_t*)0x7fff001fed1b = t737;
    *(uint8_t*)0x7fff001fed1a = t738;
    *(uint8_t*)0x7fff001fed19 = t739;
    *(uint64_t*)0x7fff001fed18 = v8472;

    // 0x18064ad7a: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fed6f = t740;
    *(uint8_t*)0x7fff001fed6e = t741;
    *(uint8_t*)0x7fff001fed6d = t742;
    *(uint8_t*)0x7fff001fed6c = t743;
    *(uint8_t*)0x7fff001fed6b = t744;
    *(uint8_t*)0x7fff001fed6a = t745;
    *(uint8_t*)0x7fff001fed69 = t746;
    *(uint64_t*)0x7fff001fed68 = v8485;

    // 0x18064ad8c: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fed0f = t747;
    *(uint8_t*)0x7fff001fed0e = t748;
    *(uint8_t*)0x7fff001fed0d = t749;
    *(uint8_t*)0x7fff001fed0c = t750;
    *(uint8_t*)0x7fff001fed0b = t751;
    *(uint8_t*)0x7fff001fed0a = t752;
    *(uint8_t*)0x7fff001fed09 = t753;
    *(uint64_t*)0x7fff001fed08 = v8500;

    // 0x18064ad9e: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fed3f = t754;
    *(uint8_t*)0x7fff001fed3e = t755;
    *(uint8_t*)0x7fff001fed3d = t756;
    *(uint8_t*)0x7fff001fed3c = t757;
    *(uint8_t*)0x7fff001fed3b = t758;
    *(uint8_t*)0x7fff001fed3a = t759;
    *(uint8_t*)0x7fff001fed39 = t760;
    *(uint64_t*)0x7fff001fed38 = v8515;

    // 0x18064ada9: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8528;

    // 0x18064adb7: mov qword ptr [r9 + rdx], rax
    *(uint8_t*)0x7fff001fefff = t740;
    *(uint8_t*)0x7fff001feffe = t741;
    *(uint8_t*)0x7fff001feffd = t742;
    *(uint8_t*)0x7fff001feffc = t743;
    *(uint8_t*)0x7fff001feffb = t744;
    *(uint8_t*)0x7fff001feffa = t745;
    *(uint8_t*)0x7fff001feff9 = t746;
    *(uint64_t*)0x7fff001feff8 = v8485;

    // 0x18064adef: mov qword ptr [r9 + rdx], r8
    *(uint8_t*)0x7fff001feff7 = t761;
    *(uint8_t*)0x7fff001feff6 = t762;
    *(uint8_t*)0x7fff001feff5 = t763;
    *(uint8_t*)0x7fff001feff4 = t764;
    *(uint8_t*)0x7fff001feff3 = t765;
    *(uint8_t*)0x7fff001feff2 = t766;
    *(uint8_t*)0x7fff001feff1 = t767;
    *(uint64_t*)0x7fff001feff0 = v8498;

    // 0x18064ae27: mov qword ptr [r8 + rdx], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x60;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x4;
    *(uint64_t*)0x7fff001fefe8 = v8513;

    // 0x18064ae5f: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fefe7 = t754;
    *(uint8_t*)0x7fff001fefe6 = t755;
    *(uint8_t*)0x7fff001fefe5 = t756;
    *(uint8_t*)0x7fff001fefe4 = t757;
    *(uint8_t*)0x7fff001fefe3 = t758;
    *(uint8_t*)0x7fff001fefe2 = t759;
    *(uint8_t*)0x7fff001fefe1 = t760;
    *(uint64_t*)0x7fff001fefe0 = v8515;

    // 0x18064ae97: mov qword ptr [rdx + rcx], r15
    *(uint8_t*)0x7fff001fefdf = t718;
    *(uint8_t*)0x7fff001fefde = t719;
    *(uint8_t*)0x7fff001fefdd = t720;
    *(uint8_t*)0x7fff001fefdc = t721;
    *(uint8_t*)0x7fff001fefdb = t722;
    *(uint8_t*)0x7fff001fefda = t723;
    *(uint8_t*)0x7fff001fefd9 = t724;
    *(uint64_t*)0x7fff001fefd8 = v8338;

    // 0x18064aec2: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xf0;
    *(uint64_t*)0x7fff001fecc0 = v8396;

    // 0x18064aed6: mov qword ptr [rdx + rcx], r11
    *(uint8_t*)0x7fff001fefd7 = t747;
    *(uint8_t*)0x7fff001fefd6 = t748;
    *(uint8_t*)0x7fff001fefd5 = t749;
    *(uint8_t*)0x7fff001fefd4 = t750;
    *(uint8_t*)0x7fff001fefd3 = t751;
    *(uint8_t*)0x7fff001fefd2 = t752;
    *(uint8_t*)0x7fff001fefd1 = t753;
    *(uint64_t*)0x7fff001fefd0 = v8500;

    // 0x18064aef4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fed67 = t768;
    *(uint8_t*)0x7fff001fed66 = t769;
    *(uint8_t*)0x7fff001fed65 = t770;
    *(uint8_t*)0x7fff001fed64 = t771;
    *(uint8_t*)0x7fff001fed63 = t772;
    *(uint8_t*)0x7fff001fed62 = t773;
    *(uint8_t*)0x7fff001fed61 = t774;
    *(uint64_t*)0x7fff001fed60 = v8886;

    // 0x18064af27: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fed5f = t775;
    *(uint8_t*)0x7fff001fed5e = t776;
    *(uint8_t*)0x7fff001fed5d = t777;
    *(uint8_t*)0x7fff001fed5c = t778;
    *(uint8_t*)0x7fff001fed5b = t779;
    *(uint8_t*)0x7fff001fed5a = t780;
    *(uint8_t*)0x7fff001fed59 = t781;
    *(uint64_t*)0x7fff001fed58 = v8948;

    // 0x18064af45: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001feccf = t782;
    *(uint8_t*)0x7fff001fecce = t783;
    *(uint8_t*)0x7fff001feccd = t784;
    *(uint8_t*)0x7fff001feccc = t785;
    *(uint8_t*)0x7fff001feccb = t786;
    *(uint8_t*)0x7fff001fecca = t787;
    *(uint8_t*)0x7fff001fecc9 = t788;
    *(uint64_t*)0x7fff001fecc8 = v8978;

    // 0x18064af4f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fecdf = t789;
    *(uint8_t*)0x7fff001fecde = t790;
    *(uint8_t*)0x7fff001fecdd = t791;
    *(uint8_t*)0x7fff001fecdc = t792;
    *(uint8_t*)0x7fff001fecdb = t793;
    *(uint8_t*)0x7fff001fecda = t794;
    *(uint8_t*)0x7fff001fecd9 = t795;
    *(uint64_t*)0x7fff001fecd8 = v8997;

    // 0x18064af6a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fed4f = t796;
    *(uint8_t*)0x7fff001fed4e = t797;
    *(uint8_t*)0x7fff001fed4d = t798;
    *(uint8_t*)0x7fff001fed4c = t799;
    *(uint8_t*)0x7fff001fed4b = t800;
    *(uint8_t*)0x7fff001fed4a = t801;
    *(uint8_t*)0x7fff001fed49 = t802;
    *(uint64_t*)0x7fff001fed48 = v9030;

    // 0x18064af82: cmp rbx, rcx
    *(bytes<0>*)<sym> = t803;

    // 0x18064b060: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fed6f = t804;
    *(uint8_t*)0x7fff001fed6e = t805;
    *(uint8_t*)0x7fff001fed6d = t806;
    *(uint8_t*)0x7fff001fed6c = t807;
    *(uint8_t*)0x7fff001fed6b = t808;
    *(uint8_t*)0x7fff001fed6a = t809;
    *(uint8_t*)0x7fff001fed69 = t810;
    *(uint64_t*)0x7fff001fed68 = v9316;

    // 0x18064b067: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fecd7 = t811;
    *(uint8_t*)0x7fff001fecd6 = t812;
    *(uint8_t*)0x7fff001fecd5 = t813;
    *(uint8_t*)0x7fff001fecd4 = t814;
    *(uint8_t*)0x7fff001fecd3 = t815;
    *(uint8_t*)0x7fff001fecd2 = t816;
    *(uint8_t*)0x7fff001fecd1 = t817;
    *(uint64_t*)0x7fff001fecd0 = v9331;

    // 0x18064b0bb: cmp r11, rax
    *(bytes<0>*)<sym> = t818;

    // 0x18064b0c6: and eax, r8d
    *(bytes<0>*)<sym> = t819;

    // 0x18064b0cc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fed37 = t820;
    *(uint8_t*)0x7fff001fed36 = t821;
    *(uint8_t*)0x7fff001fed35 = t822;
    *(uint8_t*)0x7fff001fed34 = t823;
    *(uint8_t*)0x7fff001fed33 = t824;
    *(uint8_t*)0x7fff001fed32 = t825;
    *(uint8_t*)0x7fff001fed31 = t826;
    *(uint64_t*)0x7fff001fed30 = v9446;

    // 0x18064b185: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fed2f = t827;
    *(uint8_t*)0x7fff001fed2e = t828;
    *(uint8_t*)0x7fff001fed2d = t829;
    *(uint8_t*)0x7fff001fed2c = t830;
    *(uint8_t*)0x7fff001fed2b = t831;
    *(uint8_t*)0x7fff001fed2a = t832;
    *(uint8_t*)0x7fff001fed29 = t833;
    *(uint64_t*)0x7fff001fed28 = v9076;

    // 0x18064b189: mov edx, r9d
    *(bytes<0>*)<sym> = t834;

    // 0x18064b18c: and edx, r12d
    *(bytes<0>*)<sym> = t835;

    // 0x18064b18f: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fed57 = t836;
    *(uint8_t*)0x7fff001fed56 = t837;
    *(uint8_t*)0x7fff001fed55 = t838;
    *(uint8_t*)0x7fff001fed54 = t839;
    *(uint8_t*)0x7fff001fed53 = t840;
    *(uint8_t*)0x7fff001fed52 = t841;
    *(uint8_t*)0x7fff001fed51 = t842;
    *(uint64_t*)0x7fff001fed50 = v9678;

    // 0x18064b1da: mov qword ptr [rdi + r10], rcx
    *(uint8_t*)0x7fff001fefcf = t843;
    *(uint8_t*)0x7fff001fefce = t844;
    *(uint8_t*)0x7fff001fefcd = t845;
    *(uint8_t*)0x7fff001fefcc = t846;
    *(uint8_t*)0x7fff001fefcb = t847;
    *(uint8_t*)0x7fff001fefca = t848;
    *(uint8_t*)0x7fff001fefc9 = t849;
    *(uint64_t*)0x7fff001fefc8 = v9761;

    // 0x18064b1f7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7ec6372d57f1bfc4;

    // 0x18064b33e: mov ebx, r13d
    *(bytes<0>*)<sym> = t850;

    // 0x18064b344: movzx r9d, bl
    *(bytes<0>*)<sym> = t851;
    *(bytes<0>*)<sym> = t852;

    // 0x18064b348: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fed67 = t853;
    *(uint8_t*)0x7fff001fed66 = t854;
    *(uint8_t*)0x7fff001fed65 = t855;
    *(uint8_t*)0x7fff001fed64 = t856;
    *(uint8_t*)0x7fff001fed63 = t857;
    *(uint8_t*)0x7fff001fed62 = t858;
    *(uint8_t*)0x7fff001fed61 = t859;
    *(uint64_t*)0x7fff001fed60 = v10206;

    // 0x18064b35d: and r15d, r13d
    *(bytes<0>*)<sym> = t860;

    // 0x18064b3b6: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fecef = t861;
    *(uint8_t*)0x7fff001fecee = t862;
    *(uint8_t*)0x7fff001feced = t863;
    *(uint8_t*)0x7fff001fecec = t864;
    *(uint8_t*)0x7fff001feceb = t865;
    *(uint8_t*)0x7fff001fecea = t866;
    *(uint8_t*)0x7fff001fece9 = t867;
    *(uint64_t*)0x7fff001fece8 = v10235;

    // 0x18064b3c0: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fecf7 = t868;
    *(uint8_t*)0x7fff001fecf6 = t869;
    *(uint8_t*)0x7fff001fecf5 = t870;
    *(uint8_t*)0x7fff001fecf4 = t871;
    *(uint8_t*)0x7fff001fecf3 = t872;
    *(uint8_t*)0x7fff001fecf2 = t873;
    *(uint8_t*)0x7fff001fecf1 = t874;
    *(uint64_t*)0x7fff001fecf0 = v10375;

    // 0x18064b3e5: cmp rsi, rax
    *(bytes<0>*)<sym> = t875;

    // 0x18064b3e8: adc r9d, 0
    *(bytes<0>*)<sym> = t876;

    // 0x18064b3fe: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x180340f77 = t877;
    *(uint8_t*)0x180340f76 = t878;
    *(uint8_t*)0x180340f75 = t879;
    *(uint8_t*)0x180340f74 = t880;
    *(uint8_t*)0x180340f73 = t881;
    *(uint8_t*)0x180340f72 = t882;
    *(uint8_t*)0x180340f71 = t883;
    *(uint64_t*)0x180340f70 = v10439;

    // 0x18064b445: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fed47 = t884;
    *(uint8_t*)0x7fff001fed46 = t885;
    *(uint8_t*)0x7fff001fed45 = t886;
    *(uint8_t*)0x7fff001fed44 = t887;
    *(uint8_t*)0x7fff001fed43 = t888;
    *(uint8_t*)0x7fff001fed42 = t889;
    *(uint8_t*)0x7fff001fed41 = t890;
    *(uint64_t*)0x7fff001fed40 = v10539;

    // 0x18064b45d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fed5f = t891;
    *(uint8_t*)0x7fff001fed5e = t892;
    *(uint8_t*)0x7fff001fed5d = t893;
    *(uint8_t*)0x7fff001fed5c = t894;
    *(uint8_t*)0x7fff001fed5b = t895;
    *(uint8_t*)0x7fff001fed5a = t896;
    *(uint8_t*)0x7fff001fed59 = t897;
    *(uint64_t*)0x7fff001fed58 = v10580;

    // 0x18064b46f: and r11d, 0x7df39c
    *(bytes<0>*)<sym> = t898;

    // 0x18064b478: cmp rsi, rdx
    *(bytes<0>*)<sym> = t899;

    // 0x18064b47e: or eax, r11d
    *(bytes<0>*)<sym> = t900;

    // 0x18064b481: cmp rdx, rdi
    *(bytes<0>*)<sym> = t901;

    // 0x18064b484: adc r8d, 0
    *(bytes<0>*)<sym> = t902;

    // 0x18064b494: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10671;

    // 0x18064b498: sub r8d, eax
    *(bytes<0>*)<sym> = t903;

    // 0x18064b49b: add r8d, 0xffbef9ce
    *(bytes<0>*)<sym> = t904;

    // 0x18064b543: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fed57 = t905;
    *(uint8_t*)0x7fff001fed56 = t906;
    *(uint8_t*)0x7fff001fed55 = t907;
    *(uint8_t*)0x7fff001fed54 = t908;
    *(uint8_t*)0x7fff001fed53 = t840;
    *(uint8_t*)0x7fff001fed52 = t841;
    *(uint8_t*)0x7fff001fed51 = t842;
    *(uint64_t*)0x7fff001fed50 = v10468;

    // 0x18064b554: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fed3f = t909;
    *(uint8_t*)0x7fff001fed3e = t910;
    *(uint8_t*)0x7fff001fed3d = t911;
    *(uint8_t*)0x7fff001fed3c = t912;
    *(uint8_t*)0x7fff001fed3b = t913;
    *(uint8_t*)0x7fff001fed3a = t914;
    *(uint8_t*)0x7fff001fed39 = t915;
    *(uint64_t*)0x7fff001fed38 = v10977;

    // 0x18064b58e: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18064b5b6: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18064b5c5: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18064b5dd: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fed8f = t916;
    *(uint8_t*)0x7fff001fed8e = t917;
    *(uint8_t*)0x7fff001fed8d = t918;
    *(uint8_t*)0x7fff001fed8c = t919;
    *(uint8_t*)0x7fff001fed8b = t920;
    *(uint8_t*)0x7fff001fed8a = t921;
    *(uint8_t*)0x7fff001fed89 = t922;
    *(uint64_t*)0x7fff001fed88 = v11143;

    // 0x18064b5e5: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fed97 = t923;
    *(uint8_t*)0x7fff001fed96 = t924;
    *(uint8_t*)0x7fff001fed95 = t925;
    *(uint8_t*)0x7fff001fed94 = t926;
    *(uint8_t*)0x7fff001fed93 = t927;
    *(uint8_t*)0x7fff001fed92 = t928;
    *(uint8_t*)0x7fff001fed91 = t929;
    *(uint64_t*)0x7fff001fed90 = v11156;

    // 0x18064b5ea: mov qword ptr [r12 + 0x78], r11
    *(uint8_t*)0x7fff001fee07 = t930;
    *(uint8_t*)0x7fff001fee06 = t931;
    *(uint8_t*)0x7fff001fee05 = t932;
    *(uint8_t*)0x7fff001fee04 = t933;
    *(uint8_t*)0x7fff001fee03 = t934;
    *(uint8_t*)0x7fff001fee02 = t935;
    *(uint8_t*)0x7fff001fee01 = t936;
    *(uint64_t*)0x7fff001fee00 = v10820;

    // 0x18064b5ef: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001fee0f = t937;
    *(uint8_t*)0x7fff001fee0e = t938;
    *(uint8_t*)0x7fff001fee0d = t939;
    *(uint8_t*)0x7fff001fee0c = t940;
    *(uint8_t*)0x7fff001fee0b = t941;
    *(uint8_t*)0x7fff001fee0a = t942;
    *(uint8_t*)0x7fff001fee09 = t943;
    *(uint64_t*)0x7fff001fee08 = v10918;

    // 0x18064b5f7: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fee7f = t944;
    *(uint8_t*)0x7fff001fee7e = t945;
    *(uint8_t*)0x7fff001fee7d = t946;
    *(uint8_t*)0x7fff001fee7c = t947;
    *(uint8_t*)0x7fff001fee7b = t948;
    *(uint8_t*)0x7fff001fee7a = t949;
    *(uint8_t*)0x7fff001fee79 = t950;
    *(uint64_t*)0x7fff001fee78 = v10844;

    // 0x18064b603: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001feeaf = t951;
    *(uint8_t*)0x7fff001feeae = t952;
    *(uint8_t*)0x7fff001feead = t953;
    *(uint8_t*)0x7fff001feeac = t954;
    *(uint8_t*)0x7fff001feeab = t955;
    *(uint8_t*)0x7fff001feeaa = t956;
    *(uint8_t*)0x7fff001feea9 = t957;
    *(uint64_t*)0x7fff001feea8 = v11202;

    // 0x18064b65f: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001feeff = t958;
    *(uint8_t*)0x7fff001feefe = t959;
    *(uint8_t*)0x7fff001feefd = t960;
    *(uint8_t*)0x7fff001feefc = t961;
    *(uint8_t*)0x7fff001feefb = t962;
    *(uint8_t*)0x7fff001feefa = t963;
    *(uint8_t*)0x7fff001feef9 = t964;
    *(uint64_t*)0x7fff001feef8 = v11326;

    // 0x18064b6cb: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fef27 = t965;
    *(uint8_t*)0x7fff001fef26 = t966;
    *(uint8_t*)0x7fff001fef25 = t967;
    *(uint8_t*)0x7fff001fef24 = t968;
    *(uint8_t*)0x7fff001fef23 = t969;
    *(uint8_t*)0x7fff001fef22 = t970;
    *(uint8_t*)0x7fff001fef21 = t971;
    *(uint64_t*)0x7fff001fef20 = v11454;

    // 0x18064b6ea: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fef2f = t972;
    *(uint8_t*)0x7fff001fef2e = t973;
    *(uint8_t*)0x7fff001fef2d = t974;
    *(uint8_t*)0x7fff001fef2c = t975;
    *(uint8_t*)0x7fff001fef2b = t976;
    *(uint8_t*)0x7fff001fef2a = t977;
    *(uint8_t*)0x7fff001fef29 = t978;
    *(uint64_t*)0x7fff001fef28 = v11487;

    // 0x1803d60b1: call 0x180390039
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x80;
    *(uint8_t*)0x7fff001fed82 = 0x3d;
    *(uint8_t*)0x7fff001fed81 = 0x60;
    *(uint64_t*)0x7fff001fed80 = 0x1803d60b6;

    // 0x1803d60be: call 0x1801987eb
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x1;
    *(uint8_t*)0x7fff001fef43 = 0x80;
    *(uint8_t*)0x7fff001fef42 = 0x3d;
    *(uint8_t*)0x7fff001fef41 = 0x60;
    *(uint64_t*)0x7fff001fef40 = 0x1803d60c3;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001fef3f = t979;
    *(uint8_t*)0x7fff001fef3e = t980;
    *(uint8_t*)0x7fff001fef3d = t981;
    *(uint8_t*)0x7fff001fef3c = t982;
    *(uint8_t*)0x7fff001fef3b = t983;
    *(uint8_t*)0x7fff001fef3a = t984;
    *(uint8_t*)0x7fff001fef39 = t985;
    *(uint64_t*)0x7fff001fef38 = v11674;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fef37 = t986;
    *(uint8_t*)0x7fff001fef36 = t987;
    *(uint8_t*)0x7fff001fef35 = t988;
    *(uint8_t*)0x7fff001fef34 = t989;
    *(uint8_t*)0x7fff001fef33 = t990;
    *(uint8_t*)0x7fff001fef32 = t991;
    *(uint8_t*)0x7fff001fef31 = t992;
    *(uint64_t*)0x7fff001fef30 = v11678;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fef2f = t993;
    *(uint8_t*)0x7fff001fef2e = t994;
    *(uint8_t*)0x7fff001fef2d = t995;
    *(uint8_t*)0x7fff001fef2c = t996;
    *(uint8_t*)0x7fff001fef2b = t997;
    *(uint8_t*)0x7fff001fef2a = t998;
    *(uint8_t*)0x7fff001fef29 = t999;
    *(uint64_t*)0x7fff001fef28 = v11694;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fef27 = t1000;
    *(uint8_t*)0x7fff001fef26 = t1001;
    *(uint8_t*)0x7fff001fef25 = t1002;
    *(uint8_t*)0x7fff001fef24 = t1003;
    *(uint8_t*)0x7fff001fef23 = t1004;
    *(uint8_t*)0x7fff001fef22 = t1005;
    *(uint8_t*)0x7fff001fef21 = t1006;
    *(uint64_t*)0x7fff001fef20 = v11652;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fef1f = t1007;
    *(uint8_t*)0x7fff001fef1e = t1008;
    *(uint8_t*)0x7fff001fef1d = t1009;
    *(uint8_t*)0x7fff001fef1c = t1010;
    *(uint8_t*)0x7fff001fef1b = t1011;
    *(uint8_t*)0x7fff001fef1a = t1012;
    *(uint8_t*)0x7fff001fef19 = t1013;
    *(uint64_t*)0x7fff001fef18 = v11686;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x1;
    *(uint8_t*)0x7fff001feef3 = 0x80;
    *(uint8_t*)0x7fff001feef2 = 0x19;
    *(uint8_t*)0x7fff001feef1 = 0x88;
    *(uint64_t*)0x7fff001feef0 = 0x1801988b5;

    // 0xe71188f70db84af4: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1014;
    *(uint8_t*)0xa61ea6622c72d9dd = t1014;

    // 0xe71188f70db84af6: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1015;
    *(uint8_t*)0xa61ea6622c72d9dd = t1015;

    // 0xe71188f70db84af8: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1016;
    *(uint8_t*)0xa61ea6622c72d9dd = t1016;

    // 0xe71188f70db84afa: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1017;
    *(uint8_t*)0xa61ea6622c72d9dd = t1017;

    // 0xe71188f70db84afc: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1018;
    *(uint8_t*)0xa61ea6622c72d9dd = t1018;

    // 0xe71188f70db84afe: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1019;
    *(uint8_t*)0xa61ea6622c72d9dd = t1019;

    // 0xe71188f70db84b00: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1020;
    *(uint8_t*)0xa61ea6622c72d9dd = t1020;

    // 0xe71188f70db84b02: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1021;
    *(uint8_t*)0xa61ea6622c72d9dd = t1021;

    // 0xe71188f70db84b04: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1022;
    *(uint8_t*)0xa61ea6622c72d9dd = t1022;

    // 0xe71188f70db84b06: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1023;
    *(uint8_t*)0xa61ea6622c72d9dd = t1023;

    // 0xe71188f70db84b08: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1024;
    *(uint8_t*)0xa61ea6622c72d9dd = t1024;

    // 0xe71188f70db84b0a: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1025;
    *(uint8_t*)0xa61ea6622c72d9dd = t1025;

    // 0xe71188f70db84b0c: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1026;
    *(uint8_t*)0xa61ea6622c72d9dd = t1026;

    // 0xe71188f70db84b0e: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1027;
    *(uint8_t*)0xa61ea6622c72d9dd = t1027;

    // 0xe71188f70db84b10: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1028;
    *(uint8_t*)0xa61ea6622c72d9dd = t1028;

    // 0xe71188f70db84b12: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1029;
    *(uint8_t*)0xa61ea6622c72d9dd = t1029;

    // 0xe71188f70db84b14: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1030;
    *(uint8_t*)0xa61ea6622c72d9dd = t1030;

    // 0xe71188f70db84b16: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1031;
    *(uint8_t*)0xa61ea6622c72d9dd = t1031;

    // 0xe71188f70db84b18: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1032;
    *(uint8_t*)0xa61ea6622c72d9dd = t1032;

    // 0xe71188f70db84b1a: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1033;
    *(uint8_t*)0xa61ea6622c72d9dd = t1033;

    // 0xe71188f70db84b1c: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1034;
    *(uint8_t*)0xa61ea6622c72d9dd = t1034;

    // 0xe71188f70db84b1e: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1035;
    *(uint8_t*)0xa61ea6622c72d9dd = t1035;

    // 0xe71188f70db84b20: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1036;
    *(uint8_t*)0xa61ea6622c72d9dd = t1036;

    // 0xe71188f70db84b22: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1037;
    *(uint8_t*)0xa61ea6622c72d9dd = t1037;

    // 0xe71188f70db84b24: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1038;
    *(uint8_t*)0xa61ea6622c72d9dd = t1038;

    // 0xe71188f70db84b26: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1039;
    *(uint8_t*)0xa61ea6622c72d9dd = t1039;

    // 0xe71188f70db84b28: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1040;
    *(uint8_t*)0xa61ea6622c72d9dd = t1040;

    // 0xe71188f70db84b2a: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1041;
    *(uint8_t*)0xa61ea6622c72d9dd = t1041;

    // 0xe71188f70db84b2c: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1042;
    *(uint8_t*)0xa61ea6622c72d9dd = t1042;

    // 0xe71188f70db84b2e: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1043;
    *(uint8_t*)0xa61ea6622c72d9dd = t1043;

    // 0xe71188f70db84b30: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1044;
    *(uint8_t*)0xa61ea6622c72d9dd = t1044;

    // 0xe71188f70db84b32: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1045;
    *(uint8_t*)0xa61ea6622c72d9dd = t1045;

    // 0xe71188f70db84b34: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1046;
    *(uint8_t*)0xa61ea6622c72d9dd = t1046;

    // 0xe71188f70db84b36: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1047;
    *(uint8_t*)0xa61ea6622c72d9dd = t1047;

    // 0xe71188f70db84b38: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1048;
    *(uint8_t*)0xa61ea6622c72d9dd = t1048;

    // 0xe71188f70db84b3a: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1049;
    *(uint8_t*)0xa61ea6622c72d9dd = t1049;

    // 0xe71188f70db84b3c: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1050;
    *(uint8_t*)0xa61ea6622c72d9dd = t1050;

    // 0xe71188f70db84b3e: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1051;
    *(uint8_t*)0xa61ea6622c72d9dd = t1051;

    // 0xe71188f70db84b40: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1052;
    *(uint8_t*)0xa61ea6622c72d9dd = t1052;

    // 0xe71188f70db84b42: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1053;
    *(uint8_t*)0xa61ea6622c72d9dd = t1053;

    // 0xe71188f70db84b44: add byte ptr [rax], al
    *(uint8_t*)0xa61ea6622c72d9dd = t1054;
    *(uint8_t*)0xa61ea6622c72d9dd = t1054;
```
