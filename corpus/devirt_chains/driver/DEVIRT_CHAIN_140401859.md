# Devirtualized pseudocode — chain driver_140401859

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140401859` |
| seed | `0xd83f00860cf702b9` |
| insns_emulated | `3792` |
| expected_insns | `1151` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1426` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1080 |
| raw mem_writes | 6411 |
| stmts after lifting | 2417 |
| constant-only writes before fold | 1300 |
| constant-only writes after fold  | 1300 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 706 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1428
```

## CSE common sub-expressions

```
    t1 = (v2848 - v2844)
    t2 = (v4615 >> 0x24)
    t3 = (v4664 & v4613)
    t4 = zext<?>(v4738)
    t5 = (v4751 >> 0x1a)
    t6 = zext<?>(v4787)
    t7 = zext<?>(v4795)
    t8 = (v4803 >> 0x1b)
    t9 = zext<?>(v4830)
   t10 = concat(0x0, (((~(v4848) & ~(v4852)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v4873)
   t12 = zext<?>(v4884)
   t13 = zext<?>(v4910)
   t14 = (v4900 << 0x1b)
   t15 = (v4918 | v4796)
   t16 = (v4955 >> 0x36)
   t17 = concat(0x0, (((~(v4987) & ~(v4991)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v4995)
   t19 = concat(0x0, ((v5016 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v5020)
   t21 = zext<?>(v5028)
   t22 = zext<?>(v5107)
   t23 = zext<?>(v5116)
   t24 = (v5133 & v4925)
   t25 = (v5125 << 0x36)
   t26 = (v5135 | v5142)
   t27 = (v5167 - v5169)
   t28 = (v5190 - v5192)
   t29 = (v5212 + v5202)
   t30 = (v5239 ^ v5235)
   t31 = (v5241 * v5235)
   t32 = (v5252 >> 0x3c)
   t33 = (v5261 >> 0x20)
   t34 = (v5263 >> (zext<64>(extract<7:0>(v5254)) & 0x3f))
   t35 = (v5279 ^ v5277)
   t36 = (v5283 * v5277)
   t37 = (v5294 >> 0x3c)
   t38 = (v5303 >> 0x20)
   t39 = (v5305 >> (zext<64>(extract<7:0>(v5296)) & 0x3f))
   t40 = (v5270 ^ v5248)
   t41 = (v5319 * v5235)
   t42 = (v5312 ^ v5290)
   t43 = (v5330 * v5277)
   t44 = (v5326 ^ v5337)
   t45 = (v5348 + v5341)
   t46 = (v5360 ^ v5358)
   t47 = (v5362 * v5358)
   t48 = (v5373 >> 0x3c)
   t49 = (v5382 >> 0x20)
   t50 = (v5384 >> (zext<64>(extract<7:0>(v5375)) & 0x3f))
   t51 = (v5391 ^ v5369)
   t52 = (v5398 * v5358)
   t53 = (v5405 ^ v5337)
   t54 = (v5416 ^ v5409)
   t55 = (v5427 ^ v5425)
   t56 = (v5429 * v5425)
   t57 = (v5440 >> 0x3c)
   t58 = (v5449 >> 0x20)
   t59 = (v5451 >> (zext<64>(extract<7:0>(v5442)) & 0x3f))
   t60 = (v5458 ^ v5436)
   t61 = (v5465 * v5425)
   t62 = (v5472 ^ v5337)
   t63 = (v5483 ^ v5476)
   t64 = (v5485 | v5418)
   t65 = concat(0x0, ((v5504 == 1) ? 0x1 : 0x0))
   t66 = (v5510 ^ v5508)
   t67 = (v5512 * v5508)
   t68 = (v5523 >> 0x3c)
   t69 = (v5532 >> 0x20)
   t70 = (v5534 >> (zext<64>(extract<7:0>(v5525)) & 0x3f))
   t71 = (v5541 ^ v5519)
   t72 = (v5548 * v5508)
   t73 = (v5555 ^ v5337)
   t74 = concat(0x0, ((v5574 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v5580)
   t76 = (v5605 ^ v5601)
   t77 = (v5607 * v5601)
   t78 = (v5618 >> 0x3c)
   t79 = (v5627 >> 0x20)
   t80 = (v5629 >> (zext<64>(extract<7:0>(v5620)) & 0x3f))
   t81 = (v5645 ^ v5643)
   t82 = (v5649 * v5643)
   t83 = (v5660 >> 0x3c)
   t84 = (v5669 >> 0x20)
   t85 = (v5671 >> (zext<64>(extract<7:0>(v5662)) & 0x3f))
   t86 = (v5636 ^ v5614)
   t87 = (v5685 * v5601)
   t88 = (v5678 ^ v5656)
   t89 = (v5696 * v5643)
   t90 = (v5703 ^ v5692)
   t91 = (v5714 ^ v5707)
   t92 = (v5725 ^ v5723)
   t93 = (v5727 * v5723)
   t94 = (v5738 >> 0x3c)
   t95 = (v5747 >> 0x20)
   t96 = (v5749 >> (zext<64>(extract<7:0>(v5740)) & 0x3f))
   t97 = (v5756 ^ v5734)
   t98 = (v5763 * v5723)
   t99 = (v5770 ^ v5692)
  t100 = (v5781 ^ v5774)
  t101 = (v5792 ^ v5790)
  t102 = (v5794 * v5790)
  t103 = (v5805 >> 0x3c)
  t104 = (v5814 >> 0x20)
  t105 = (v5816 >> (zext<64>(extract<7:0>(v5807)) & 0x3f))
  t106 = (v5783 | v5716)
  t107 = (v5823 ^ v5801)
  t108 = (v5837 * v5790)
  t109 = (v5844 ^ v5692)
  t110 = (v5855 ^ v5848)
  t111 = (v5350 * v5588)
  t112 = (v5892 - v5864)
  t113 = (v5857 | v5830)
  t114 = concat(0x0, ((v5918 == 1) ? 0x1 : 0x0))
  t115 = (v5960 ^ v5958)
  t116 = (v5962 * v5958)
  t117 = (v5973 >> 0x3c)
  t118 = (v5982 >> 0x20)
  t119 = (v5984 >> (zext<64>(extract<7:0>(v5975)) & 0x3f))
  t120 = zext<?>(v6004)
  t121 = (v5991 ^ v5969)
  t122 = (v6025 * v5958)
  t123 = (v6032 ^ v5692)
  t124 = (v5902 + v5864)
  t125 = (v6062 - v6054)
  t126 = (v6114 + v6064)
  t127 = (v6116 * v6012)
  t128 = (v6360 + v6054)
  t129 = (v6523 - v6404)
  t130 = (v6537 - v6404)
  t131 = (v6539 - v6533)
  t132 = (v6555 + v6547)
  t133 = (v6533 + v6752)
  t134 = (v6769 + v6404)
  t135 = (v6779 - v6771)
  t136 = (v6975 - v6404)
  t137 = (v6977 - v6533)
  t138 = (v6985 - v6752)
  t139 = (v6993 - v6802)
  t140 = (v7009 + v7001)
  t141 = (v6771 + v2792)
  t142 = (v7019 + v6802)
  t143 = (v7035 + v7027)
  t144 = (v7070 - v7072)
  t145 = (v7082 | v5581)
  t146 = (v7084 | v6005)
  t147 = (v7091 * v7074)
  t148 = (v7109 + v7072)
  t149 = -(v7141)
  t150 = (v7109 + v7151)
  t151 = (v7074 - v7155)
  t152 = (v7188 & 0xffffffffffffff00)
  t153 = (v7197 | v7190)
  t154 = (v7212 * v7199)
  t155 = (v7199 - v7141)
  t156 = (v7218 - v7208)
  t157 = (v7226 - v7151)
  t158 = (v7214 - v7141)
  t159 = (v7242 - v7208)
  t160 = (v7250 - v7151)
  t161 = (v7151 + v7141)
  t162 = (v7266 + v7208)
  t163 = (v7258 - v7284)
  t164 = (v7274 + v7284)
  t165 = zext<?>(v7457)
  t166 = zext<?>(v7465)
  t167 = zext<?>(v7480)
  t168 = zext<?>(v7485)
  t169 = zext<?>(v7493)
  t170 = (v7519 >> 0x16)
  t171 = zext<?>(v7528)
  t172 = zext<?>(v7531)
  t173 = zext<?>(v7539)
  t174 = zext<?>(v7542)
  t175 = concat(0x0, (((~(v7576) & ~(v7580)) == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v7594)
  t177 = zext<?>(v7610)
  t178 = zext<?>(v7619)
  t179 = (v7611 << 0x16)
  t180 = (v7641 >> 0x2c)
  t181 = zext<?>(v7668)
  t182 = concat(0x0, (((~(v7757) & ~(v7761)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v7765)
  t184 = zext<?>(v7774)
  t185 = concat(0x0, ((v7795 == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v7799)
  t187 = zext<?>(v7807)
  t188 = zext<?>(v7815)
  t189 = zext<?>(v7826)
  t190 = zext<?>(v7843)
  t191 = (v7634 & v7852)
  t192 = (v7844 << 0x2c)
  t193 = (v7854 | v7861)
  t194 = (v7884 - v7868)
  t195 = (v7896 + v7868)
  t196 = concat(extract<63:8>(v7900), 0x0)
  t197 = (v8049 - v7868)
  t198 = (v8059 + v7868)
  t199 = (v8092 * v7091)
  t200 = (v8133 * v8135)
  t201 = (v8141 + v8137)
  t202 = (v8090 + v8100)
  t203 = (v8165 | v8017)
  t204 = (v8172 | v8179)
  t205 = (v8181 | v8188)
  t206 = (v8137 - v8151)
  t207 = (v8205 + v8197)
  t208 = (v8207 * v8163)
  t209 = (v8197 - v8215)
  t210 = (v8227 + v8219)
  t211 = -(v8155)
  t212 = (v8100 + v8256)
  t213 = (v8268 - v8260)
  t214 = (v8278 * v5149)
  t215 = (v8280 - v8155)
  t216 = (v8155 + v8256)
  t217 = (v8284 - v8256)
  t218 = (v8292 + v8304)
  t219 = (v8294 - v8304)
  t220 = (v8349 * v8190)
  t221 = (v8355 + v8351)
  t222 = (v8357 * v3017)
  t223 = (v8380 * v8382)
  t224 = (v8438 - v8434)
  t225 = (v8456 + v8448)
  t226 = (v8466 + v8446)
  t227 = (v8489 + v6036)
  t228 = (v8491 * v6005)
  t229 = (v8503 - v8499)
  t230 = (v8513 + v8505)
  t231 = (v8527 - v8499)
  t232 = (v8529 - v8523)
  t233 = (v8547 + v8545)
  t234 = (v8499 + v2792)
  t235 = (v8557 + v8523)
  t236 = (v8573 + v8565)
  t237 = (v8606 * v8135)
  t238 = (v8219 - v8237)
  t239 = (v8620 + v8612)
  t240 = (v8612 - v8630)
  t241 = (v8642 + v8634)
  t242 = (v8634 - v8652)
  t243 = (v8664 + v8656)
  t244 = (v8608 + v2989)
  t245 = (v8678 + v8151)
  t246 = (v8686 + v8215)
  t247 = (v8694 + v8237)
  t248 = (v8702 + v8630)
  t249 = (v8710 + v8652)
  t250 = (v8734 + v8726)
  t251 = (v8736 + v7049)
  t252 = extract<63:56>(v2048)
  t253 = extract<55:48>(v2048)
  t254 = extract<47:40>(v2048)
  t255 = extract<39:32>(v2048)
  t256 = extract<31:24>(v2048)
  t257 = extract<23:16>(v2048)
  t258 = extract<15:8>(v2048)
  t259 = extract<63:56>(v2050)
  t260 = extract<55:48>(v2050)
  t261 = extract<47:40>(v2050)
  t262 = extract<39:32>(v2050)
  t263 = extract<31:24>(v2050)
  t264 = extract<23:16>(v2050)
  t265 = extract<15:8>(v2050)
  t266 = extract<63:56>(v2054)
  t267 = extract<55:48>(v2054)
  t268 = extract<47:40>(v2054)
  t269 = extract<39:32>(v2054)
  t270 = extract<31:24>(v2054)
  t271 = extract<23:16>(v2054)
  t272 = extract<15:8>(v2054)
  t273 = extract<63:56>(v2058)
  t274 = extract<55:48>(v2058)
  t275 = extract<47:40>(v2058)
  t276 = extract<39:32>(v2058)
  t277 = extract<31:24>(v2058)
  t278 = extract<23:16>(v2058)
  t279 = extract<15:8>(v2058)
  t280 = extract<63:56>(v2056)
  t281 = extract<55:48>(v2056)
  t282 = extract<47:40>(v2056)
  t283 = extract<39:32>(v2056)
  t284 = extract<31:24>(v2056)
  t285 = extract<23:16>(v2056)
  t286 = extract<15:8>(v2056)
  t287 = extract<63:56>(v2051)
  t288 = extract<55:48>(v2051)
  t289 = extract<47:40>(v2051)
  t290 = extract<39:32>(v2051)
  t291 = extract<31:24>(v2051)
  t292 = extract<23:16>(v2051)
  t293 = extract<15:8>(v2051)
  t294 = extract<63:56>(v2053)
  t295 = extract<55:48>(v2053)
  t296 = extract<47:40>(v2053)
  t297 = extract<39:32>(v2053)
  t298 = extract<31:24>(v2053)
  t299 = extract<23:16>(v2053)
  t300 = extract<15:8>(v2053)
  t301 = extract<63:56>(v2055)
  t302 = extract<55:48>(v2055)
  t303 = extract<47:40>(v2055)
  t304 = extract<39:32>(v2055)
  t305 = extract<31:24>(v2055)
  t306 = extract<23:16>(v2055)
  t307 = extract<15:8>(v2055)
  t308 = extract<63:56>(v2057)
  t309 = extract<55:48>(v2057)
  t310 = extract<47:40>(v2057)
  t311 = extract<39:32>(v2057)
  t312 = extract<31:24>(v2057)
  t313 = extract<23:16>(v2057)
  t314 = extract<15:8>(v2057)
  t315 = extract<63:56>(v2403)
  t316 = extract<55:48>(v2403)
  t317 = extract<47:40>(v2403)
  t318 = extract<39:32>(v2403)
  t319 = extract<31:24>(v2403)
  t320 = extract<23:16>(v2403)
  t321 = extract<15:8>(v2403)
  t322 = extract<63:56>(v2059)
  t323 = extract<55:48>(v2059)
  t324 = extract<47:40>(v2059)
  t325 = extract<39:32>(v2059)
  t326 = extract<31:24>(v2059)
  t327 = extract<23:16>(v2059)
  t328 = extract<15:8>(v2059)
  t329 = extract<63:56>(v2049)
  t330 = extract<55:48>(v2049)
  t331 = extract<47:40>(v2049)
  t332 = extract<39:32>(v2049)
  t333 = extract<31:24>(v2049)
  t334 = extract<23:16>(v2049)
  t335 = extract<15:8>(v2049)
  t336 = extract<63:56>(v2805)
  t337 = extract<55:48>(v2805)
  t338 = extract<47:40>(v2805)
  t339 = extract<39:32>(v2805)
  t340 = extract<31:24>(v2805)
  t341 = extract<23:16>(v2805)
  t342 = extract<15:8>(v2805)
  t343 = extract<63:56>(v2818)
  t344 = extract<55:48>(v2818)
  t345 = extract<47:40>(v2818)
  t346 = extract<39:32>(v2818)
  t347 = extract<31:24>(v2818)
  t348 = extract<23:16>(v2818)
  t349 = extract<15:8>(v2818)
  t350 = extract<63:56>(v2831)
  t351 = extract<55:48>(v2831)
  t352 = extract<47:40>(v2831)
  t353 = extract<39:32>(v2831)
  t354 = extract<31:24>(v2831)
  t355 = extract<23:16>(v2831)
  t356 = extract<15:8>(v2831)
  t357 = extract<63:56>(v2963)
  t358 = extract<55:48>(v2963)
  t359 = extract<47:40>(v2963)
  t360 = extract<39:32>(v2963)
  t361 = extract<31:24>(v2963)
  t362 = extract<23:16>(v2963)
  t363 = extract<15:8>(v2963)
  t364 = extract<63:56>(v2991)
  t365 = extract<55:48>(v2991)
  t366 = extract<47:40>(v2991)
  t367 = extract<39:32>(v2991)
  t368 = extract<31:24>(v2991)
  t369 = extract<23:16>(v2991)
  t370 = extract<15:8>(v2991)
  t371 = extract<63:56>(v3017)
  t372 = extract<55:48>(v3017)
  t373 = extract<47:40>(v3017)
  t374 = extract<39:32>(v3017)
  t375 = extract<31:24>(v3017)
  t376 = extract<23:16>(v3017)
  t377 = extract<15:8>(v3017)
  t378 = extract<63:56>(v3030)
  t379 = extract<55:48>(v3030)
  t380 = extract<47:40>(v3030)
  t381 = extract<39:32>(v3030)
  t382 = extract<31:24>(v3030)
  t383 = extract<23:16>(v3030)
  t384 = extract<15:8>(v3030)
  t385 = extract<63:56>(v3043)
  t386 = extract<55:48>(v3043)
  t387 = extract<47:40>(v3043)
  t388 = extract<39:32>(v3043)
  t389 = extract<31:24>(v3043)
  t390 = extract<23:16>(v3043)
  t391 = extract<15:8>(v3043)
  t392 = extract<31:0>(v4721)
  t393 = (v4738 & 0x7ffffff)
  t394 = extract<31:0>(v4805)
  t395 = -(v4787)
  t396 = (v4830 + extract<31:0>(v4854))
  t397 = (v4873 & 0x7ffffff)
  t398 = -(v4884)
  t399 = (extract<31:0>(v4805) + extract<31:0>(v4854))
  t400 = (v4995 & 0x7ffffff)
  t401 = (extract<31:0>(v5018) & extract<31:0>(v4854))
  t402 = (v5020 | extract<31:0>(v4993))
  t403 = extract<31:0>(v4957)
  t404 = (v5107 + v5028)
  t405 = extract<63:56>(v5149)
  t406 = extract<55:48>(v5149)
  t407 = extract<47:40>(v5149)
  t408 = extract<39:32>(v5149)
  t409 = extract<31:24>(v5149)
  t410 = extract<23:16>(v5149)
  t411 = extract<15:8>(v5149)
  t412 = extract<63:56>(v5171)
  t413 = extract<55:48>(v5171)
  t414 = extract<47:40>(v5171)
  t415 = extract<39:32>(v5171)
  t416 = extract<31:24>(v5171)
  t417 = extract<23:16>(v5171)
  t418 = extract<15:8>(v5171)
  t419 = extract<63:56>(v5216)
  t420 = extract<55:48>(v5216)
  t421 = extract<47:40>(v5216)
  t422 = extract<39:32>(v5216)
  t423 = extract<31:24>(v5216)
  t424 = extract<23:16>(v5216)
  t425 = extract<15:8>(v5216)
  t426 = (v5559 - v5566)
  t427 = (extract<31:0>(v5578) & extract<31:0>(v5506))
  t428 = extract<63:56>(v5581)
  t429 = extract<55:48>(v5581)
  t430 = extract<47:40>(v5581)
  t431 = extract<39:32>(v5581)
  t432 = extract<31:24>(v5580)
  t433 = extract<23:16>(v5580)
  t434 = extract<15:8>(v5580)
  t435 = (extract<31:0>(v5956) & 0x1)
  t436 = extract<63:56>(v6005)
  t437 = extract<55:48>(v6005)
  t438 = extract<47:40>(v6005)
  t439 = extract<39:32>(v6005)
  t440 = extract<31:24>(v6004)
  t441 = extract<23:16>(v6004)
  t442 = extract<15:8>(v6004)
  t443 = extract<63:56>(v6036)
  t444 = extract<55:48>(v6036)
  t445 = extract<47:40>(v6036)
  t446 = extract<39:32>(v6036)
  t447 = extract<31:24>(v6036)
  t448 = extract<23:16>(v6036)
  t449 = extract<15:8>(v6036)
  t450 = extract<63:56>(v7049)
  t451 = extract<55:48>(v7049)
  t452 = extract<47:40>(v7049)
  t453 = extract<39:32>(v7049)
  t454 = extract<31:24>(v7049)
  t455 = extract<23:16>(v7049)
  t456 = extract<15:8>(v7049)
  t457 = extract<63:56>(v7091)
  t458 = extract<55:48>(v7091)
  t459 = extract<47:40>(v7091)
  t460 = extract<39:32>(v7091)
  t461 = extract<31:24>(v7091)
  t462 = extract<23:16>(v7091)
  t463 = extract<15:8>(v7091)
  t464 = extract<63:56>(v7432)
  t465 = extract<55:48>(v7432)
  t466 = extract<47:40>(v7432)
  t467 = extract<39:32>(v7432)
  t468 = extract<31:24>(v7432)
  t469 = extract<23:16>(v7432)
  t470 = extract<15:8>(v7432)
  t471 = extract<31:0>(v7455)
  t472 = (v7480 & 0x3fffff)
  t473 = (v7465 & 0x3fffff)
  t474 = extract<31:0>(v7521)
  t475 = (v7528 & 0x3fffff)
  t476 = -(v7493)
  t477 = (v7539 & 0x3fffff)
  t478 = -(extract<31:0>(v7582))
  t479 = (0x3fffff & v7610)
  t480 = extract<31:0>(v7643)
  t481 = extract<63:56>(v7697)
  t482 = extract<55:48>(v7697)
  t483 = extract<47:40>(v7697)
  t484 = extract<39:32>(v7697)
  t485 = extract<31:24>(v7697)
  t486 = extract<23:16>(v7697)
  t487 = extract<15:8>(v7697)
  t488 = (v7619 - v7594)
  t489 = (v7542 + extract<31:0>(v7582))
  t490 = -(v7765)
  t491 = (v7774 & 0x3fffff)
  t492 = (extract<31:0>(v7797) & extract<31:0>(v7582))
  t493 = (v7799 | extract<31:0>(v7763))
  t494 = (v7807 + v7668)
  t495 = (v7826 - v7815)
  t496 = extract<63:56>(v7951)
  t497 = extract<55:48>(v7951)
  t498 = extract<47:40>(v7951)
  t499 = extract<39:32>(v7951)
  t500 = extract<31:24>(v7951)
  t501 = extract<23:16>(v7951)
  t502 = extract<15:8>(v7951)
  t503 = extract<63:56>(v7319)
  t504 = extract<55:48>(v7319)
  t505 = extract<47:40>(v7319)
  t506 = extract<39:32>(v7319)
  t507 = extract<31:24>(v7319)
  t508 = extract<23:16>(v7319)
  t509 = extract<15:8>(v7319)
  t510 = extract<63:56>(v7975)
  t511 = extract<55:48>(v7975)
  t512 = extract<47:40>(v7975)
  t513 = extract<39:32>(v7975)
  t514 = extract<31:24>(v7975)
  t515 = extract<23:16>(v7975)
  t516 = extract<15:8>(v7975)
  t517 = extract<63:56>(v7900)
  t518 = extract<55:48>(v7900)
  t519 = extract<47:40>(v7900)
  t520 = extract<39:32>(v7900)
  t521 = extract<31:24>(v7900)
  t522 = extract<23:16>(v7900)
  t523 = extract<15:8>(v7900)
  t524 = extract<63:56>(v8030)
  t525 = extract<55:48>(v8030)
  t526 = extract<47:40>(v8030)
  t527 = extract<39:32>(v8030)
  t528 = extract<31:24>(v8030)
  t529 = extract<23:16>(v8030)
  t530 = extract<15:8>(v8030)
  t531 = extract<63:56>(v8063)
  t532 = extract<55:48>(v8063)
  t533 = extract<47:40>(v8063)
  t534 = extract<39:32>(v8063)
  t535 = extract<31:24>(v8063)
  t536 = extract<23:16>(v8063)
  t537 = extract<15:8>(v8063)
  t538 = extract<63:56>(v8330)
  t539 = extract<55:48>(v8330)
  t540 = extract<47:40>(v8330)
  t541 = extract<39:32>(v8330)
  t542 = extract<31:24>(v8330)
  t543 = extract<23:16>(v8330)
  t544 = extract<15:8>(v8330)
  t545 = extract<63:56>(v8365)
  t546 = extract<55:48>(v8365)
  t547 = extract<47:40>(v8365)
  t548 = extract<39:32>(v8365)
  t549 = extract<31:24>(v8365)
  t550 = extract<23:16>(v8365)
  t551 = extract<15:8>(v8365)
  t552 = extract<63:56>(v8392)
  t553 = extract<55:48>(v8392)
  t554 = extract<47:40>(v8392)
  t555 = extract<39:32>(v8392)
  t556 = extract<31:24>(v8392)
  t557 = extract<23:16>(v8392)
  t558 = extract<15:8>(v8392)
  t559 = extract<63:56>(v8470)
  t560 = extract<55:48>(v8470)
  t561 = extract<47:40>(v8470)
  t562 = extract<39:32>(v8470)
  t563 = extract<31:24>(v8470)
  t564 = extract<23:16>(v8470)
  t565 = extract<15:8>(v8470)
  t566 = extract<63:56>(v8587)
  t567 = extract<55:48>(v8587)
  t568 = extract<47:40>(v8587)
  t569 = extract<39:32>(v8587)
  t570 = extract<31:24>(v8587)
  t571 = extract<23:16>(v8587)
  t572 = extract<15:8>(v8587)
  t573 = extract<7:0>(v8812)
  t574 = (0x2 * extract<7:0>(v8812))
  t575 = (0x3 * extract<7:0>(v8812))
  t576 = (0x4 * extract<7:0>(v8812))
  t577 = (0x5 * extract<7:0>(v8812))
  t578 = (0x6 * extract<7:0>(v8812))
  t579 = (0x7 * extract<7:0>(v8812))
  t580 = (0x8 * extract<7:0>(v8812))
  t581 = (0x9 * extract<7:0>(v8812))
  t582 = (0xa * extract<7:0>(v8812))
  t583 = (0xb * extract<7:0>(v8812))
  t584 = (0xc * extract<7:0>(v8812))
  t585 = (0xd * extract<7:0>(v8812))
  t586 = (0xe * extract<7:0>(v8812))
  t587 = (0xf * extract<7:0>(v8812))
  t588 = (0x10 * extract<7:0>(v8812))
  t589 = (0x11 * extract<7:0>(v8812))
  t590 = (0x12 * extract<7:0>(v8812))
  t591 = (0x13 * extract<7:0>(v8812))
  t592 = (0x14 * extract<7:0>(v8812))
  t593 = (0x15 * extract<7:0>(v8812))
  t594 = (0x16 * extract<7:0>(v8812))
  t595 = (0x17 * extract<7:0>(v8812))
  t596 = (0x18 * extract<7:0>(v8812))
  t597 = (0x19 * extract<7:0>(v8812))
  t598 = (0x1a * extract<7:0>(v8812))
  t599 = (0x1b * extract<7:0>(v8812))
  t600 = (0x1c * extract<7:0>(v8812))
  t601 = (0x1d * extract<7:0>(v8812))
  t602 = (0x1e * extract<7:0>(v8812))
  t603 = (0x1f * extract<7:0>(v8812))
  t604 = (0x20 * extract<7:0>(v8812))
  t605 = (0x21 * extract<7:0>(v8812))
  t606 = (0x22 * extract<7:0>(v8812))
  t607 = (0x23 * extract<7:0>(v8812))
  t608 = (0x24 * extract<7:0>(v8812))
  t609 = (0x25 * extract<7:0>(v8812))
  t610 = (0x26 * extract<7:0>(v8812))
  t611 = (0x27 * extract<7:0>(v8812))
  t612 = (0x28 * extract<7:0>(v8812))
  t613 = (0x29 * extract<7:0>(v8812))
  t614 = (0x2a * extract<7:0>(v8812))
  t615 = (0x2b * extract<7:0>(v8812))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142123cc6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1405dc6a1: mov rbp, rsp
    rbp = v2770;

    // 0x1405dc6ab: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1405dc6b6: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1405dc6bf: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1405dc6c8: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1405dc6d1: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1405dc6d9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1405dc6e8: sub rsi, rcx
    rsi = t1;

    // 0x1405dc6ff: mov rdx, r8
    rdx = v2875;

    // 0x1405dc739: mov rdi, r8
    rdi = v2937;

    // 0x1405dc73c: or rdi, rdx
    rdi = v2877;

    // 0x1405dc73f: imul rsi, rdi
    rsi = v2850;

    // 0x1405dc743: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1405dc74f: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1405dc75b: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x1405dc763: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x1405dc772: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1405dc77e: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x1405dc78d: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1405dc79c: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1405dc7b9: mov r8, rcx
    r8 = v3056;

    // 0x1405dc7bc: mov r9, rcx
    r9 = v3056;

    // 0x1405dc7bf: xor r8, rsi
    r8 = v3058;

    // 0x1405dc7c6: mov rcx, r8
    rcx = v3071;

    // 0x1405dc7cd: mov rdx, r8
    rdx = v3071;

    // 0x1405dc7e8: mov r8, r9
    r8 = v3062;

    // 0x1405dc7eb: mov r10, r9
    r10 = v3062;

    // 0x1405dc7ee: xor r8, rsi
    r8 = v3111;

    // 0x1405dc7f5: mov rcx, r8
    rcx = v3124;

    // 0x1405dc7fc: mov r9, r8
    r9 = v3124;

    // 0x1405dc81d: mov r11, rcx
    r11 = v3173;

    // 0x1405dc831: mov r8, r10
    r8 = v3115;

    // 0x1405dc834: mov r14, r10
    r14 = v3115;

    // 0x1405dc83e: xor r8, rsi
    r8 = v3193;

    // 0x1405dc845: mov rcx, r8
    rcx = v3217;

    // 0x1405dc84c: mov r9, r8
    r9 = v3217;

    // 0x1405dc88c: mov rsi, r10
    rsi = v3304;

    // 0x1405dc8a1: or rcx, r11
    rcx = v3180;

    // 0x1405dc8b1: mov r11, r14
    r11 = v3197;

    // 0x1405dc8b4: xor r11, r9
    r11 = v3342;

    // 0x1405dc8bb: mov rcx, r11
    rcx = v3353;

    // 0x1405dc8c2: mov r14, r11
    r14 = v3353;

    // 0x1405dc8fb: imul rcx, r9
    rcx = v3431;

    // 0x1405dc8ff: mov r11, r9
    r11 = v3424;

    // 0x1405dc909: mov r9, rdx
    r9 = v3439;

    // 0x1405dc922: imul r8, rdi
    r8 = v3459;

    // 0x1405dc94d: imul rsi, r11
    rsi = v3536;

    // 0x1405dc95a: imul rcx, rdi
    rcx = v3556;

    // 0x1405dc972: mov r8, qword ptr [rbp - 8]
    r8 = v2976;

    // 0x1405dc98a: imul rsi, r11
    rsi = v3632;

    // 0x1405dc99b: imul rcx, rdi
    rcx = v3665;

    // 0x1405dca1a: imul rdi, rax
    rdi = v3791;

    // 0x1405dca31: imul rsi, r11
    rsi = v3829;

    // 0x1405dca38: imul rcx, qword ptr [rbp - 0x18]
    rcx = v3871;

    // 0x1405dca63: imul rsi, qword ptr [rbp - 0x20]
    rsi = v3910;

    // 0x1405dca77: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3004;

    // 0x1405dca7b: mov r15, rbx
    r15 = v3959;

    // 0x1405dca8f: mov r11, r10
    r11 = v3984;

    // 0x1405dcaa1: add r11, rax
    r11 = v3997;

    // 0x1405dcaab: mov rcx, r8
    rcx = v4020;

    // 0x1405dcab2: add rcx, r11
    rcx = v4012;

    // 0x1405dcafa: mov rdx, rcx
    rdx = v4033;

    // 0x1405dcb67: mov r15, qword ptr [rbp - 0x50]
    r15 = v3004;

    // 0x1405dcb6b: mov rdx, r15
    rdx = v4310;

    // 0x1405dcb90: mov r10, rsi
    r10 = v4061;

    // 0x1405dcb99: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4043;

    // 0x1405dcc23: mov r8, rcx
    r8 = v4603;

    // 0x1405dcc26: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2963;

    // 0x1405dcc2a: mov rax, rsi
    rax = v4613;

    // 0x1405dcc2d: shr rax, 0x24
    rax = t2;

    // 0x1405dcc35: mov rdi, r15
    rdi = v4310;

    // 0x1405dcc40: add rdi, rax
    rdi = v4624;

    // 0x1405dcc43: imul r8, qword ptr [rbp - 0x18]
    r8 = v4611;

    // 0x1405dcc56: mov rax, r15
    rax = v4310;

    // 0x1405dcc5c: and rdx, rsi
    rdx = t3;

    // 0x1405dcc62: mov r10, rdi
    r10 = v4641;

    // 0x1405dcc6d: add rdi, rax
    rdi = v4682;

    // 0x1405dcc75: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2831;

    // 0x1405dcc7d: lea r11d, [rdi + rcx]
    r11 = t4;

    // 0x1405dcc81: mov r8d, r11d
    r8 = t4;

    // 0x1405dcc84: sub r11d, eax
    r11 = t4;

    // 0x1405dcc87: mov rax, rcx
    rax = v4721;

    // 0x1405dcc8a: shr rax, 0x1a
    rax = t5;

    // 0x1405dcc8e: mov rdx, rdi
    rdx = v4703;

    // 0x1405dcca2: and r8d, r13d
    r8 = t6;

    // 0x1405dcca5: and r11d, r13d
    r11 = t7;

    // 0x1405dcca8: mov rbx, rcx
    rbx = v4721;

    // 0x1405dccab: shr rbx, 0x1b
    rbx = t8;

    // 0x1405dccaf: mov rax, rdi
    rax = v4703;

    // 0x1405dccbc: add eax, ebx
    rax = t9;

    // 0x1405dccc4: seta r14b
    r14 = t10;

    // 0x1405dccd1: add eax, r14d
    rax = t11;

    // 0x1405dccd4: mov r15d, eax
    r15 = t11;

    // 0x1405dccd7: and r15d, r13d
    r15 = t12;

    // 0x1405dccda: sub eax, edx
    rax = t11;

    // 0x1405dccdc: sub eax, esi
    rax = t11;

    // 0x1405dccde: mov r9d, eax
    r9 = t11;

    // 0x1405dcce1: and r9d, r13d
    r9 = t13;

    // 0x1405dcce4: shl rax, 0x1b
    rax = t14;

    // 0x1405dcce8: or rax, r11
    rax = t15;

    // 0x1405dccef: mov r11, rdi
    r11 = v4703;

    // 0x1405dccf9: mov r8, rcx
    r8 = v4721;

    // 0x1405dccfc: shr r8, 0x36
    r8 = t16;

    // 0x1405dcd0d: seta r13b
    r13 = t17;

    // 0x1405dcd11: add ebx, r14d
    rbx = t18;

    // 0x1405dcd1d: sete r10b
    r10 = t19;

    // 0x1405dcd21: and r10d, r14d
    r10 = t20;

    // 0x1405dcd24: or r10d, r13d
    r10 = t21;

    // 0x1405dcd49: add r11d, r8d
    r11 = t22;

    // 0x1405dcd4c: add r11d, r10d
    r11 = t23;

    // 0x1405dcd4f: sub r11d, r9d
    r11 = t23;

    // 0x1405dcd5c: and rdx, rax
    rdx = t24;

    // 0x1405dcd5f: shl r11, 0x36
    r11 = t25;

    // 0x1405dcd63: or rdx, r11
    rdx = t26;

    // 0x1405dcd6d: mov rax, rdx
    rax = v5149;

    // 0x1405dcd70: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4558;

    // 0x1405dcd74: sub rax, rdx
    rax = t27;

    // 0x1405dcd7e: mov rcx, rax
    rcx = v5171;

    // 0x1405dcd81: mov rax, qword ptr [rbp - 8]
    rax = v4649;

    // 0x1405dcd85: sub rcx, rax
    rcx = t28;

    // 0x1405dcd8b: mov r15, qword ptr [rbp - 0x20]
    r15 = v2875;

    // 0x1405dcd8f: imul rcx, r15
    rcx = v5194;

    // 0x1405dcd93: add rcx, rax
    rcx = t29;

    // 0x1405dcda7: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2963;

    // 0x1405dcdab: mov rdi, rdx
    rdi = v5237;

    // 0x1405dcdae: xor rdi, rax
    rdi = t30;

    // 0x1405dcdb1: imul rdi, rax
    rdi = t31;

    // 0x1405dcdb5: mov rcx, rdi
    rcx = v5248;

    // 0x1405dcdb8: shr rcx, 0x3c
    rcx = t32;

    // 0x1405dcdbc: mov rsi, rdi
    rsi = v5248;

    // 0x1405dcdbf: shr rsi, 0x20
    rsi = t33;

    // 0x1405dcdc3: shr rsi, cl
    rsi = t34;

    // 0x1405dcdd0: mov r9, rdx
    r9 = v5237;

    // 0x1405dcdd3: mov r10, rdx
    r10 = v5237;

    // 0x1405dcdd6: xor r9, r8
    r9 = t35;

    // 0x1405dcdd9: imul r9, r8
    r9 = t36;

    // 0x1405dcddd: mov rcx, r9
    rcx = v5290;

    // 0x1405dcde0: shr rcx, 0x3c
    rcx = t37;

    // 0x1405dcde4: mov rdx, r9
    rdx = v5290;

    // 0x1405dcde7: shr rdx, 0x20
    rdx = t38;

    // 0x1405dcdeb: shr rdx, cl
    rdx = t39;

    // 0x1405dcdee: xor rsi, rdi
    rsi = t40;

    // 0x1405dcdf1: imul rsi, rax
    rsi = t41;

    // 0x1405dcdf5: xor rdx, r9
    rdx = t42;

    // 0x1405dcdf8: imul rdx, r8
    rdx = t43;

    // 0x1405dcdfc: xor rsi, rdx
    rsi = t44;

    // 0x1405dce09: add rax, rsi
    rax = t45;

    // 0x1405dce16: mov rdi, r10
    rdi = v5281;

    // 0x1405dce19: xor rdi, rsi
    rdi = t46;

    // 0x1405dce1c: imul rdi, rsi
    rdi = t47;

    // 0x1405dce20: mov rcx, rdi
    rcx = v5369;

    // 0x1405dce23: shr rcx, 0x3c
    rcx = t48;

    // 0x1405dce27: mov r8, rdi
    r8 = v5369;

    // 0x1405dce2a: shr r8, 0x20
    r8 = t49;

    // 0x1405dce2e: shr r8, cl
    r8 = t50;

    // 0x1405dce31: xor r8, rdi
    r8 = t51;

    // 0x1405dce34: imul r8, rsi
    r8 = t52;

    // 0x1405dce38: xor r8, rdx
    r8 = t53;

    // 0x1405dce45: xor rdi, r8
    rdi = t54;

    // 0x1405dce52: mov r8, r10
    r8 = v5281;

    // 0x1405dce55: xor r8, rsi
    r8 = t55;

    // 0x1405dce58: imul r8, rsi
    r8 = t56;

    // 0x1405dce5c: mov rcx, r8
    rcx = v5436;

    // 0x1405dce5f: shr rcx, 0x3c
    rcx = t57;

    // 0x1405dce63: mov r9, r8
    r9 = v5436;

    // 0x1405dce66: shr r9, 0x20
    r9 = t58;

    // 0x1405dce6a: shr r9, cl
    r9 = t59;

    // 0x1405dce6d: xor r9, r8
    r9 = t60;

    // 0x1405dce70: imul r9, rsi
    r9 = t61;

    // 0x1405dce74: xor r9, rdx
    r9 = t62;

    // 0x1405dce81: xor rcx, r9
    rcx = t63;

    // 0x1405dce86: or rcx, rdi
    rcx = t64;

    // 0x1405dce89: sete sil
    rsi = t65;

    // 0x1405dce97: mov r8, r10
    r8 = v5281;

    // 0x1405dce9a: xor r8, rdi
    r8 = t66;

    // 0x1405dce9d: imul r8, rdi
    r8 = t67;

    // 0x1405dcea1: mov rcx, r8
    rcx = v5519;

    // 0x1405dcea4: shr rcx, 0x3c
    rcx = t68;

    // 0x1405dcea8: mov r9, r8
    r9 = v5519;

    // 0x1405dceab: shr r9, 0x20
    r9 = t69;

    // 0x1405dceaf: shr r9, cl
    r9 = t70;

    // 0x1405dceb2: xor r9, r8
    r9 = t71;

    // 0x1405dceb5: imul r9, rdi
    r9 = t72;

    // 0x1405dceb9: xor r9, rdx
    r9 = t73;

    // 0x1405dcece: sete cl
    rcx = t74;

    // 0x1405dced1: and ecx, esi
    rcx = t75;

    // 0x1405dced3: mov r11, rcx
    r11 = v5581;

    // 0x1405dcee7: mov r9, r10
    r9 = v5281;

    // 0x1405dceea: mov rsi, r10
    rsi = v5281;

    // 0x1405dceed: xor rsi, rdx
    rsi = t76;

    // 0x1405dcef0: imul rsi, rdx
    rsi = t77;

    // 0x1405dcef4: mov rcx, rsi
    rcx = v5614;

    // 0x1405dcef7: shr rcx, 0x3c
    rcx = t78;

    // 0x1405dcefb: mov r10, rsi
    r10 = v5614;

    // 0x1405dcefe: shr r10, 0x20
    r10 = t79;

    // 0x1405dcf02: shr r10, cl
    r10 = t80;

    // 0x1405dcf0f: mov r8, r9
    r8 = v5603;

    // 0x1405dcf12: mov rbx, r9
    rbx = v5603;

    // 0x1405dcf15: xor r8, rdi
    r8 = t81;

    // 0x1405dcf18: imul r8, rdi
    r8 = t82;

    // 0x1405dcf1c: mov rcx, r8
    rcx = v5656;

    // 0x1405dcf1f: shr rcx, 0x3c
    rcx = t83;

    // 0x1405dcf23: mov r9, r8
    r9 = v5656;

    // 0x1405dcf26: shr r9, 0x20
    r9 = t84;

    // 0x1405dcf2a: shr r9, cl
    r9 = t85;

    // 0x1405dcf2d: xor r10, rsi
    r10 = t86;

    // 0x1405dcf30: imul r10, rdx
    r10 = t87;

    // 0x1405dcf34: xor r9, r8
    r9 = t88;

    // 0x1405dcf37: imul r9, rdi
    r9 = t89;

    // 0x1405dcf3b: xor r9, r10
    r9 = t90;

    // 0x1405dcf48: xor rdx, r9
    rdx = t91;

    // 0x1405dcf55: mov rdi, rbx
    rdi = v5647;

    // 0x1405dcf58: xor rdi, rsi
    rdi = t92;

    // 0x1405dcf5b: imul rdi, rsi
    rdi = t93;

    // 0x1405dcf5f: mov rcx, rdi
    rcx = v5734;

    // 0x1405dcf62: shr rcx, 0x3c
    rcx = t94;

    // 0x1405dcf66: mov r8, rdi
    r8 = v5734;

    // 0x1405dcf69: shr r8, 0x20
    r8 = t95;

    // 0x1405dcf6d: shr r8, cl
    r8 = t96;

    // 0x1405dcf70: xor r8, rdi
    r8 = t97;

    // 0x1405dcf73: imul r8, rsi
    r8 = t98;

    // 0x1405dcf77: xor r8, r10
    r8 = t99;

    // 0x1405dcf84: xor rsi, r8
    rsi = t100;

    // 0x1405dcf91: mov r8, rbx
    r8 = v5647;

    // 0x1405dcf94: xor r8, rdi
    r8 = t101;

    // 0x1405dcf97: imul r8, rdi
    r8 = t102;

    // 0x1405dcf9b: mov rcx, r8
    rcx = v5801;

    // 0x1405dcf9e: shr rcx, 0x3c
    rcx = t103;

    // 0x1405dcfa2: mov r9, r8
    r9 = v5801;

    // 0x1405dcfa5: shr r9, 0x20
    r9 = t104;

    // 0x1405dcfa9: shr r9, cl
    r9 = t105;

    // 0x1405dcfac: or rsi, rdx
    rsi = t106;

    // 0x1405dcfaf: xor r9, r8
    r9 = t107;

    // 0x1405dcfb2: imul r9, rdi
    r9 = t108;

    // 0x1405dcfb6: xor r9, r10
    r9 = t109;

    // 0x1405dcfc3: xor rcx, r9
    rcx = t110;

    // 0x1405dcfc6: imul rax, r11
    rax = t111;

    // 0x1405dcfca: mov r11, qword ptr [rbp - 0x70]
    r11 = v2846;

    // 0x1405dcfd1: mov r14, qword ptr [rbp - 0x60]
    r14 = v3768;

    // 0x1405dcfe9: sub rdx, rax
    rdx = t112;

    // 0x1405dcfec: imul rdx, rdi
    rdx = v5894;

    // 0x1405dcff2: or rcx, rsi
    rcx = t113;

    // 0x1405dcfff: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3498;

    // 0x1405dd015: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3584;

    // 0x1405dd024: sete dil
    rdi = t114;

    // 0x1405dd028: mov r9, rdi
    r9 = v5954;

    // 0x1405dd035: mov rdi, rbx
    rdi = v5647;

    // 0x1405dd038: xor rdi, rsi
    rdi = t115;

    // 0x1405dd03b: imul rdi, rsi
    rdi = t116;

    // 0x1405dd03f: mov rcx, rdi
    rcx = v5969;

    // 0x1405dd042: shr rcx, 0x3c
    rcx = t117;

    // 0x1405dd046: mov r8, rdi
    r8 = v5969;

    // 0x1405dd049: shr r8, 0x20
    r8 = t118;

    // 0x1405dd04d: shr r8, cl
    r8 = t119;

    // 0x1405dd05a: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3693;

    // 0x1405dd062: and r9d, r14d
    r9 = t120;

    // 0x1405dd065: mov rbx, r9
    rbx = v6005;

    // 0x1405dd06c: xor r8, rdi
    r8 = t121;

    // 0x1405dd06f: imul r8, rsi
    r8 = t122;

    // 0x1405dd073: xor r8, r10
    r8 = t123;

    // 0x1405dd07a: add rdx, rax
    rdx = t124;

    // 0x1405dd07d: mov rsi, r8
    rsi = v6036;

    // 0x1405dd080: sub rsi, rdx
    rsi = t125;

    // 0x1405dd08d: mov r10, rcx
    r10 = v6002;

    // 0x1405dd090: mov r9, rcx
    r9 = v6002;

    // 0x1405dd093: xor r9, r8
    r9 = v6072;

    // 0x1405dd09a: mov rcx, r9
    rcx = v6085;

    // 0x1405dd0a1: mov rax, r9
    rax = v6085;

    // 0x1405dd0b5: add rdi, rsi
    rdi = t126;

    // 0x1405dd0c9: mov r9, r10
    r9 = v6074;

    // 0x1405dd0cc: xor r9, r8
    r9 = v6135;

    // 0x1405dd0d3: mov rcx, r9
    rcx = v6146;

    // 0x1405dd0da: mov rsi, r9
    rsi = v6146;

    // 0x1405dd0f8: mov r9, r10
    r9 = v6074;

    // 0x1405dd0fb: mov r14, r10
    r14 = v6074;

    // 0x1405dd105: xor r9, r8
    r9 = v6193;

    // 0x1405dd10c: mov rcx, r9
    rcx = v6217;

    // 0x1405dd113: mov r10, r9
    r10 = v6217;

    // 0x1405dd144: mov r10, rsi
    r10 = v6282;

    // 0x1405dd158: mov r8, r14
    r8 = v6197;

    // 0x1405dd15b: xor r8, rsi
    r8 = v6302;

    // 0x1405dd162: mov rcx, r8
    rcx = v6313;

    // 0x1405dd169: mov r9, r8
    r9 = v6313;

    // 0x1405dd17d: imul rdi, rbx
    rdi = t127;

    // 0x1405dd1a2: add rdi, rdx
    rdi = t128;

    // 0x1405dd1a5: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2907;

    // 0x1405dd1ab: mov r9, rax
    r9 = v6414;

    // 0x1405dd1bc: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3115;

    // 0x1405dd1c3: xor rdx, rax
    rdx = v6434;

    // 0x1405dd1ca: mov rcx, rdx
    rcx = v6445;

    // 0x1405dd1d1: mov r8, rdx
    r8 = v6445;

    // 0x1405dd1db: mov r12, qword ptr [rbp - 0x58]
    r12 = v3437;

    // 0x1405dd202: sub rdx, rdi
    rdx = t129;

    // 0x1405dd205: imul rdx, r9
    rdx = v6525;

    // 0x1405dd209: mov rax, r8
    rax = v6505;

    // 0x1405dd20c: sub rax, rdi
    rax = t130;

    // 0x1405dd20f: sub rax, rdx
    rax = t131;

    // 0x1405dd21c: add rsi, rax
    rsi = t132;

    // 0x1405dd229: mov r14, qword ptr [rbp - 0x50]
    r14 = v3004;

    // 0x1405dd22d: mov r8, r14
    r8 = v6567;

    // 0x1405dd230: xor r8, rax
    r8 = v6565;

    // 0x1405dd237: mov rcx, r8
    rcx = v6578;

    // 0x1405dd23e: mov r13, r8
    r13 = v6578;

    // 0x1405dd252: mov r10, r14
    r10 = v6567;

    // 0x1405dd255: xor r10, r9
    r10 = v6607;

    // 0x1405dd25c: mov rcx, r10
    rcx = v6618;

    // 0x1405dd263: mov rbx, r10
    rbx = v6618;

    // 0x1405dd295: mov r9, r14
    r9 = v6567;

    // 0x1405dd298: xor r9, rax
    r9 = v6685;

    // 0x1405dd29f: mov rcx, r9
    rcx = v6696;

    // 0x1405dd2a6: mov r10, r9
    r10 = v6696;

    // 0x1405dd2c7: imul rsi, r12
    rsi = v6557;

    // 0x1405dd2cb: mov r12, r11
    r12 = v5868;

    // 0x1405dd2d1: mov r9, r15
    r9 = v5210;

    // 0x1405dd2d7: lea r15, [rdx + rsi]
    r15 = t133;

    // 0x1405dd2db: add r15, rdi
    r15 = t134;

    // 0x1405dd2e8: sub rax, r15
    rax = t135;

    // 0x1405dd2f3: imul rax, r10
    rax = v6781;

    // 0x1405dd30b: mov r9, r14
    r9 = v6567;

    // 0x1405dd30e: xor r9, r8
    r9 = v6822;

    // 0x1405dd315: mov rcx, r9
    rcx = v6833;

    // 0x1405dd31c: mov rbx, r9
    rbx = v6833;

    // 0x1405dd34e: xor r14, r8
    r14 = v6899;

    // 0x1405dd355: mov rcx, r14
    rcx = v6908;

    // 0x1405dd35c: mov rbx, r14
    rbx = v6908;

    // 0x1405dd37e: mov rcx, rbx
    rcx = v6957;

    // 0x1405dd381: sub rcx, rdi
    rcx = t136;

    // 0x1405dd384: sub rcx, rdx
    rcx = t137;

    // 0x1405dd387: sub rcx, rsi
    rcx = t138;

    // 0x1405dd38a: sub rcx, rax
    rcx = t139;

    // 0x1405dd397: add rdx, rcx
    rdx = t140;

    // 0x1405dd39a: add r15, qword ptr [rbp - 0xb0]
    r15 = t141;

    // 0x1405dd3a1: add r15, rax
    r15 = t142;

    // 0x1405dd3ae: add rax, r15
    rax = t143;

    // 0x1405dd3b5: add rax, rdx
    rax = v7037;

    // 0x1405dd3bc: mov r8, qword ptr [rbp - 0x68]
    r8 = v2805;

    // 0x1405dd3c0: mov rax, r8
    rax = v7068;

    // 0x1405dd3c3: mov r9, qword ptr [rbp - 0x48]
    r9 = v2963;

    // 0x1405dd3c7: sub rax, r9
    rax = t144;

    // 0x1405dd3ca: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5874;

    // 0x1405dd3d1: or rsi, qword ptr [rbp - 0x88]
    rsi = t145;

    // 0x1405dd3d8: or rsi, qword ptr [rbp - 0x28]
    rsi = t146;

    // 0x1405dd3e3: imul rsi, rax
    rsi = t147;

    // 0x1405dd3f0: mov r10, qword ptr [rbp - 8]
    r10 = v5924;

    // 0x1405dd3f4: mov rdx, r10
    rdx = v7130;

    // 0x1405dd3fa: lea rcx, [rsi + r9]
    rcx = t148;

    // 0x1405dd3fe: sub rdx, rcx
    rdx = t149;

    // 0x1405dd401: imul rdx, qword ptr [rbp - 0x38]
    rdx = v7143;

    // 0x1405dd406: add rsi, rdx
    rsi = t150;

    // 0x1405dd409: sub rax, rsi
    rax = t151;

    // 0x1405dd415: mov rdi, r8
    rdi = v7068;

    // 0x1405dd418: and rdi, 0xffffffffffffff00
    rdi = t152;

    // 0x1405dd422: or rsi, rdi
    rsi = t153;

    // 0x1405dd425: mov r8, qword ptr [rbp - 0x58]
    r8 = v6476;

    // 0x1405dd429: imul rax, r8
    rax = v7163;

    // 0x1405dd437: imul rdi, rsi
    rdi = t154;

    // 0x1405dd43b: sub rsi, rcx
    rsi = t155;

    // 0x1405dd43e: sub rsi, rax
    rsi = t156;

    // 0x1405dd441: sub rsi, rdx
    rsi = t157;

    // 0x1405dd444: sub rdi, rcx
    rdi = t158;

    // 0x1405dd447: sub rdi, rax
    rdi = t159;

    // 0x1405dd44a: sub rdi, rdx
    rdi = t160;

    // 0x1405dd44d: add rdx, rcx
    rdx = t161;

    // 0x1405dd450: add rdx, rax
    rdx = t162;

    // 0x1405dd453: mov r9, qword ptr [rbp - 0x30]
    r9 = v6789;

    // 0x1405dd457: imul rsi, r9
    rsi = v7234;

    // 0x1405dd45b: sub rdi, rsi
    rdi = t163;

    // 0x1405dd45e: add rdx, rsi
    rdx = t164;

    // 0x1405dd46c: add rdx, rdi
    rdx = v7296;

    // 0x1405dd46f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2818;

    // 0x1405dd473: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v6074;

    // 0x1405dd47a: sub rcx, rdi
    rcx = v7327;

    // 0x1405dd48a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6380;

    // 0x1405dd494: or r11, r9
    r11 = v7282;

    // 0x1405dd49b: or r11, qword ptr [rbp - 0xa0]
    r11 = v7376;

    // 0x1405dd4a5: or r11, rsi
    r11 = v7401;

    // 0x1405dd4ac: mov rax, rcx
    rax = v7331;

    // 0x1405dd4af: imul rax, r11
    rax = v7426;

    // 0x1405dd4b3: add rax, rdi
    rax = v7428;

    // 0x1405dd4ba: mov rcx, r10
    rcx = v7130;

    // 0x1405dd4bf: mov r15, qword ptr [rbp - 0x78]
    r15 = v2831;

    // 0x1405dd4c3: or eax, r15d
    rax = t165;

    // 0x1405dd4c6: lea r14d, [r10 + r15]
    r14 = t166;

    // 0x1405dd4ca: mov r11, r10
    r11 = v7130;

    // 0x1405dd4cd: mov ecx, r14d
    rcx = t166;

    // 0x1405dd4d3: mov esi, r15d
    rsi = t167;

    // 0x1405dd4db: and esi, eax
    rsi = t168;

    // 0x1405dd4dd: and ecx, eax
    rcx = t169;

    // 0x1405dd4e8: mov rdi, r11
    rdi = v7468;

    // 0x1405dd4ef: mov rax, r15
    rax = v7455;

    // 0x1405dd4f2: shr rax, 0x16
    rax = t170;

    // 0x1405dd4f6: mov r9d, eax
    r9 = t171;

    // 0x1405dd4f9: and r9d, r10d
    r9 = t172;

    // 0x1405dd4fc: lea r8d, [rdi + rax]
    r8 = t173;

    // 0x1405dd500: or eax, edi
    rax = t174;

    // 0x1405dd510: seta bl
    rbx = t175;

    // 0x1405dd513: add r8d, r13d
    r8 = t173;

    // 0x1405dd516: mov esi, r8d
    rsi = t173;

    // 0x1405dd519: and esi, r10d
    rsi = t176;

    // 0x1405dd51f: sub r8d, ebx
    r8 = t177;

    // 0x1405dd522: and r10d, r8d
    r10 = t178;

    // 0x1405dd525: shl r8, 0x16
    r8 = t179;

    // 0x1405dd529: or r14, r8
    r14 = v7627;

    // 0x1405dd52c: mov r8, r15
    r8 = v7455;

    // 0x1405dd52f: shr r8, 0x2c
    r8 = t180;

    // 0x1405dd53b: or r11d, r8d
    r11 = t181;

    // 0x1405dd550: mov r15, qword ptr [rbp - 0x108]
    r15 = v3938;

    // 0x1405dd557: mov r12, qword ptr [rbp - 0xe8]
    r12 = v5216;

    // 0x1405dd57d: seta cl
    rcx = t182;

    // 0x1405dd580: add eax, ebx
    rax = t183;

    // 0x1405dd582: neg eax
    rax = t184;

    // 0x1405dd58b: sete sil
    rsi = t185;

    // 0x1405dd58f: and esi, ebx
    rsi = t186;

    // 0x1405dd591: or esi, ecx
    rsi = t187;

    // 0x1405dd593: add esi, r11d
    rsi = t188;

    // 0x1405dd596: mov rcx, qword ptr [rbp - 8]
    rcx = v7650;

    // 0x1405dd59a: add ecx, r8d
    rcx = t189;

    // 0x1405dd59d: add ecx, r9d
    rcx = t189;

    // 0x1405dd5a0: sub ecx, esi
    rcx = t190;

    // 0x1405dd5ac: and r14, rax
    r14 = t191;

    // 0x1405dd5af: shl rcx, 0x2c
    rcx = t192;

    // 0x1405dd5b3: or r14, rcx
    r14 = t193;

    // 0x1405dd5b6: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3402;

    // 0x1405dd5bd: or rdi, qword ptr [rbp - 0x120]
    rdi = v3277;

    // 0x1405dd5c4: mov rax, qword ptr [rbp - 0x78]
    rax = v2831;

    // 0x1405dd5c8: sub rax, r14
    rax = t194;

    // 0x1405dd5cb: mov r11, qword ptr [rbp - 0x68]
    r11 = v7408;

    // 0x1405dd5cf: imul rax, r11
    rax = v7886;

    // 0x1405dd5d3: add rax, r14
    rax = t195;

    // 0x1405dd5d6: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3115;

    // 0x1405dd5dd: mov r9, qword ptr [rbp - 0x48]
    r9 = v2963;

    // 0x1405dd5e1: sub r9, rsi
    r9 = v7910;

    // 0x1405dd5e4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2937;

    // 0x1405dd5eb: mov r8, qword ptr [rbp - 0x10]
    r8 = v7358;

    // 0x1405dd5ef: or r8, rcx
    r8 = v7920;

    // 0x1405dd5f6: or rdi, qword ptr [rbp - 0x128]
    rdi = v3173;

    // 0x1405dd5fd: mov r10, qword ptr [rbp - 0x110]
    r10 = v2673;

    // 0x1405dd604: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7049;

    // 0x1405dd60f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7432;

    // 0x1405dd61b: setne al
    rax = t196;

    // 0x1405dd626: mov r8, qword ptr [rbp - 0x20]
    r8 = v7376;

    // 0x1405dd62a: or rax, r8
    rax = v8017;

    // 0x1405dd62d: imul rax, r9
    rax = v7912;

    // 0x1405dd631: add rax, rsi
    rax = v8026;

    // 0x1405dd63b: mov rax, qword ptr [rbp - 0x138]
    rax = v2991;

    // 0x1405dd642: sub rax, r14
    rax = t197;

    // 0x1405dd645: imul rax, r11
    rax = v8051;

    // 0x1405dd649: add rax, r14
    rax = t198;

    // 0x1405dd65d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3004;

    // 0x1405dd665: mov r15, qword ptr [rbp - 0x40]
    r15 = v4558;

    // 0x1405dd66c: imul rdi, qword ptr [rbp - 0xb8]
    rdi = t199;

    // 0x1405dd67e: mov rax, qword ptr [rbp - 0x70]
    rax = v2846;

    // 0x1405dd68f: or r13, qword ptr [rbp - 0x130]
    r13 = v3738;

    // 0x1405dd6a0: mov r12, qword ptr [rbp - 0x88]
    r12 = v5581;

    // 0x1405dd6a7: imul r11, r12
    r11 = t200;

    // 0x1405dd6b5: add rsi, r11
    rsi = t201;

    // 0x1405dd6b8: imul rsi, qword ptr [rbp - 0x90]
    rsi = v8143;

    // 0x1405dd6c0: add r15, rdi
    r15 = t202;

    // 0x1405dd6c3: mov rax, qword ptr [rbp - 0x28]
    rax = v6005;

    // 0x1405dd6c7: or r13, rax
    r13 = v8163;

    // 0x1405dd6ca: or r13, r8
    r13 = t203;

    // 0x1405dd6cd: mov r9, qword ptr [rbp - 0x58]
    r9 = v6476;

    // 0x1405dd6d1: or r13, r9
    r13 = t204;

    // 0x1405dd6d4: mov r8, qword ptr [rbp - 0x38]
    r8 = v6414;

    // 0x1405dd6d8: or r13, r8
    r13 = t205;

    // 0x1405dd6db: sub r11, rsi
    r11 = t206;

    // 0x1405dd6e8: add r14, r11
    r14 = t207;

    // 0x1405dd6eb: imul r14, rax
    r14 = t208;

    // 0x1405dd6ef: sub r11, r14
    r11 = t209;

    // 0x1405dd6fc: add rax, r11
    rax = t210;

    // 0x1405dd6ff: imul rax, r8
    rax = v8229;

    // 0x1405dd703: or r8, r9
    r8 = v8188;

    // 0x1405dd706: sub rdx, r15
    rdx = t211;

    // 0x1405dd709: imul rdx, r8
    rdx = v8248;

    // 0x1405dd70d: add rdi, rdx
    rdi = t212;

    // 0x1405dd710: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v5171;

    // 0x1405dd717: sub rbx, rdi
    rbx = t213;

    // 0x1405dd724: imul rdi, qword ptr [rbp - 0x100]
    rdi = t214;

    // 0x1405dd72c: sub rdi, r15
    rdi = t215;

    // 0x1405dd72f: lea r8, [r15 + rdx]
    r8 = t216;

    // 0x1405dd733: sub rdi, rdx
    rdi = t217;

    // 0x1405dd736: mov r15, qword ptr [rbp - 0x30]
    r15 = v6789;

    // 0x1405dd73a: imul rbx, r15
    rbx = v8270;

    // 0x1405dd73e: add r8, rbx
    r8 = t218;

    // 0x1405dd741: sub rdi, rbx
    rdi = t219;

    // 0x1405dd744: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v6939;

    // 0x1405dd74f: add rdi, r8
    rdi = v8308;

    // 0x1405dd763: imul rdx, r13
    rdx = t220;

    // 0x1405dd771: add rdi, rdx
    rdi = t221;

    // 0x1405dd774: imul rdi, qword ptr [rbp - 0x140]
    rdi = t222;

    // 0x1405dd78d: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3030;

    // 0x1405dd794: imul rdx, rdi
    rdx = t223;

    // 0x1405dd79c: add rdx, rdi
    rdx = v8382;

    // 0x1405dd7a6: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3043;

    // 0x1405dd7ad: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5941;

    // 0x1405dd7b4: sub rdx, rdi
    rdx = v8411;

    // 0x1405dd7b7: mov r8, r9
    r8 = v8179;

    // 0x1405dd7ba: mov r9, qword ptr [rbp - 0x10]
    r9 = v7924;

    // 0x1405dd7be: or r9, r8
    r9 = v8423;

    // 0x1405dd7c1: imul r9, rdx
    r9 = v8415;

    // 0x1405dd7c5: sub rcx, rdi
    rcx = v8108;

    // 0x1405dd7c8: lea rdx, [r9 + rdi]
    rdx = v8434;

    // 0x1405dd7cc: sub rcx, r9
    rcx = t224;

    // 0x1405dd7d9: add rdi, rcx
    rdi = t225;

    // 0x1405dd7dc: imul rdi, qword ptr [rbp - 0x20]
    rdi = v8458;

    // 0x1405dd7e1: add rdi, rdx
    rdi = t226;

    // 0x1405dd7f5: add rcx, qword ptr [rbp - 0x60]
    rcx = t227;

    // 0x1405dd7f9: imul rcx, qword ptr [rbp - 0x28]
    rcx = t228;

    // 0x1405dd7fe: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v6505;

    // 0x1405dd805: sub rdi, rcx
    rdi = t229;

    // 0x1405dd812: add rdx, rdi
    rdx = t230;

    // 0x1405dd815: imul rdx, r8
    rdx = v8515;

    // 0x1405dd819: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v6957;

    // 0x1405dd820: sub rdi, rcx
    rdi = t231;

    // 0x1405dd823: sub rdi, rdx
    rdi = t232;

    // 0x1405dd826: mov r9, rdi
    r9 = v8537;

    // 0x1405dd833: add rdi, r9
    rdi = t233;

    // 0x1405dd836: add rcx, qword ptr [rbp - 0xb0]
    rcx = t234;

    // 0x1405dd83d: add rcx, rdx
    rcx = t235;

    // 0x1405dd84a: add rdx, rcx
    rdx = t236;

    // 0x1405dd851: add rdx, rdi
    rdx = v8575;

    // 0x1405dd865: imul rcx, r12
    rcx = t237;

    // 0x1405dd869: sub r11, rax
    r11 = t238;

    // 0x1405dd876: add rdx, r11
    rdx = t239;

    // 0x1405dd879: imul rdx, r8
    rdx = v8622;

    // 0x1405dd87d: sub r11, rdx
    r11 = t240;

    // 0x1405dd88a: add rdi, r11
    rdi = t241;

    // 0x1405dd88d: imul rdi, r15
    rdi = v8644;

    // 0x1405dd891: sub r11, rdi
    r11 = t242;

    // 0x1405dd89e: add r8, r11
    r8 = t243;

    // 0x1405dd8a5: add rcx, qword ptr [rbp - 0xa8]
    rcx = t244;

    // 0x1405dd8ac: add rcx, rsi
    rcx = t245;

    // 0x1405dd8af: add rcx, r14
    rcx = t246;

    // 0x1405dd8b2: add rcx, rax
    rcx = t247;

    // 0x1405dd8b5: add rcx, rdx
    rcx = t248;

    // 0x1405dd8b8: add rcx, rdi
    rcx = t249;

    // 0x1405dd8bb: add rcx, r8
    rcx = v8718;

    // 0x1405dd8c8: add rax, rcx
    rax = t250;

    // 0x1405dd8cb: add rax, qword ptr [rbp - 0x18]
    rax = t251;

    // 0x1405dd8cf: mov r12, r10
    r12 = v7949;

    // 0x1405dd8d9: pop rbp
    rbp = v2057;

    // 0x1403c58df: mov rsp, r12
    rsp = v8752;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7319;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7975;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7900;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8030;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8063;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8330;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8365;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8392;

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
    rdx = v8470;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c58ef: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t252;
    *(uint8_t*)0x7fff001fee4e = t253;
    *(uint8_t*)0x7fff001fee4d = t254;
    *(uint8_t*)0x7fff001fee4c = t255;
    *(uint8_t*)0x7fff001fee4b = t256;
    *(uint8_t*)0x7fff001fee4a = t257;
    *(uint8_t*)0x7fff001fee49 = t258;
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
    *(uint8_t*)0x7fff001fee77 = t259;
    *(uint8_t*)0x7fff001fee76 = t260;
    *(uint8_t*)0x7fff001fee75 = t261;
    *(uint8_t*)0x7fff001fee74 = t262;
    *(uint8_t*)0x7fff001fee73 = t263;
    *(uint8_t*)0x7fff001fee72 = t264;
    *(uint8_t*)0x7fff001fee71 = t265;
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
    *(uint8_t*)0x7fff001fee97 = t266;
    *(uint8_t*)0x7fff001fee96 = t267;
    *(uint8_t*)0x7fff001fee95 = t268;
    *(uint8_t*)0x7fff001fee94 = t269;
    *(uint8_t*)0x7fff001fee93 = t270;
    *(uint8_t*)0x7fff001fee92 = t271;
    *(uint8_t*)0x7fff001fee91 = t272;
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
    *(uint8_t*)0x7fff001feecf = t273;
    *(uint8_t*)0x7fff001feece = t274;
    *(uint8_t*)0x7fff001feecd = t275;
    *(uint8_t*)0x7fff001feecc = t276;
    *(uint8_t*)0x7fff001feecb = t277;
    *(uint8_t*)0x7fff001feeca = t278;
    *(uint8_t*)0x7fff001feec9 = t279;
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
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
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
    *(uint8_t*)0x7fff001fef2f = t287;
    *(uint8_t*)0x7fff001fef2e = t288;
    *(uint8_t*)0x7fff001fef2d = t289;
    *(uint8_t*)0x7fff001fef2c = t290;
    *(uint8_t*)0x7fff001fef2b = t291;
    *(uint8_t*)0x7fff001fef2a = t292;
    *(uint8_t*)0x7fff001fef29 = t293;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t294;
    *(uint8_t*)0x7fff001fef3e = t295;
    *(uint8_t*)0x7fff001fef3d = t296;
    *(uint8_t*)0x7fff001fef3c = t297;
    *(uint8_t*)0x7fff001fef3b = t298;
    *(uint8_t*)0x7fff001fef3a = t299;
    *(uint8_t*)0x7fff001fef39 = t300;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t301;
    *(uint8_t*)0x7fff001fef46 = t302;
    *(uint8_t*)0x7fff001fef45 = t303;
    *(uint8_t*)0x7fff001fef44 = t304;
    *(uint8_t*)0x7fff001fef43 = t305;
    *(uint8_t*)0x7fff001fef42 = t306;
    *(uint8_t*)0x7fff001fef41 = t307;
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
    *(uint8_t*)0x7fff001fef67 = t308;
    *(uint8_t*)0x7fff001fef66 = t309;
    *(uint8_t*)0x7fff001fef65 = t310;
    *(uint8_t*)0x7fff001fef64 = t311;
    *(uint8_t*)0x7fff001fef63 = t312;
    *(uint8_t*)0x7fff001fef62 = t313;
    *(uint8_t*)0x7fff001fef61 = t314;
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
    *(uint8_t*)0x7fff001fef97 = t315;
    *(uint8_t*)0x7fff001fef96 = t316;
    *(uint8_t*)0x7fff001fef95 = t317;
    *(uint8_t*)0x7fff001fef94 = t318;
    *(uint8_t*)0x7fff001fef93 = t319;
    *(uint8_t*)0x7fff001fef92 = t320;
    *(uint8_t*)0x7fff001fef91 = t321;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t322;
    *(uint8_t*)0x7fff001fef9e = t323;
    *(uint8_t*)0x7fff001fef9d = t324;
    *(uint8_t*)0x7fff001fef9c = t325;
    *(uint8_t*)0x7fff001fef9b = t326;
    *(uint8_t*)0x7fff001fef9a = t327;
    *(uint8_t*)0x7fff001fef99 = t328;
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
    *(uint8_t*)0x7fff001fefb7 = t329;
    *(uint8_t*)0x7fff001fefb6 = t330;
    *(uint8_t*)0x7fff001fefb5 = t331;
    *(uint8_t*)0x7fff001fefb4 = t332;
    *(uint8_t*)0x7fff001fefb3 = t333;
    *(uint8_t*)0x7fff001fefb2 = t334;
    *(uint8_t*)0x7fff001fefb1 = t335;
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

    // 0x140401870: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142123cd7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142123ce8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1405dc6a0: push rbp
    *(uint8_t*)0x7fff001fee37 = t308;
    *(uint8_t*)0x7fff001fee36 = t309;
    *(uint8_t*)0x7fff001fee35 = t310;
    *(uint8_t*)0x7fff001fee34 = t311;
    *(uint8_t*)0x7fff001fee33 = t312;
    *(uint8_t*)0x7fff001fee32 = t313;
    *(uint8_t*)0x7fff001fee31 = t314;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1405dc6af: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x3f;
    *(uint8_t*)0x7fff001fed86 = 0xf4;
    *(uint8_t*)0x7fff001fed85 = 0xb8;
    *(uint8_t*)0x7fff001fed84 = 0x95;
    *(uint8_t*)0x7fff001fed83 = 0x2d;
    *(uint8_t*)0x7fff001fed82 = 0xd6;
    *(uint8_t*)0x7fff001fed81 = 0xa8;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x1405dc6bb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t336;
    *(uint8_t*)0x7fff001fedce = t337;
    *(uint8_t*)0x7fff001fedcd = t338;
    *(uint8_t*)0x7fff001fedcc = t339;
    *(uint8_t*)0x7fff001fedcb = t340;
    *(uint8_t*)0x7fff001fedca = t341;
    *(uint8_t*)0x7fff001fedc9 = t342;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x1405dc6c4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t343;
    *(uint8_t*)0x7fff001fedb6 = t344;
    *(uint8_t*)0x7fff001fedb5 = t345;
    *(uint8_t*)0x7fff001fedb4 = t346;
    *(uint8_t*)0x7fff001fedb3 = t347;
    *(uint8_t*)0x7fff001fedb2 = t348;
    *(uint8_t*)0x7fff001fedb1 = t349;
    *(uint64_t*)0x7fff001fedb0 = v2818;

    // 0x1405dc6cd: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t350;
    *(uint8_t*)0x7fff001fedbe = t351;
    *(uint8_t*)0x7fff001fedbd = t352;
    *(uint8_t*)0x7fff001fedbc = t353;
    *(uint8_t*)0x7fff001fedbb = t354;
    *(uint8_t*)0x7fff001fedba = t355;
    *(uint8_t*)0x7fff001fedb9 = t356;
    *(uint64_t*)0x7fff001fedb8 = v2831;

    // 0x1405dc6f8: cmp r13, rax
    *(bytes<0>*)<sym> = 0x254318aaebea22b8;

    // 0x1405dc702: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2875;

    // 0x1405dc713: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4e21e1ec2b8a08b8;

    // 0x1405dc71a: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2907;

    // 0x1405dc72b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4e21e1ec2b8a08b7;

    // 0x1405dc732: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2937;

    // 0x1405dc74b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t357;
    *(uint8_t*)0x7fff001fedee = t358;
    *(uint8_t*)0x7fff001feded = t359;
    *(uint8_t*)0x7fff001fedec = t360;
    *(uint8_t*)0x7fff001fedeb = t361;
    *(uint8_t*)0x7fff001fedea = t362;
    *(uint8_t*)0x7fff001fede9 = t363;
    *(uint64_t*)0x7fff001fede8 = v2963;

    // 0x1405dc757: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2976;

    // 0x1405dc76b: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t364;
    *(uint8_t*)0x7fff001fecfe = t365;
    *(uint8_t*)0x7fff001fecfd = t366;
    *(uint8_t*)0x7fff001fecfc = t367;
    *(uint8_t*)0x7fff001fecfb = t368;
    *(uint8_t*)0x7fff001fecfa = t369;
    *(uint8_t*)0x7fff001fecf9 = t370;
    *(uint64_t*)0x7fff001fecf8 = v2991;

    // 0x1405dc77a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3004;

    // 0x1405dc786: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t371;
    *(uint8_t*)0x7fff001fecf6 = t372;
    *(uint8_t*)0x7fff001fecf5 = t373;
    *(uint8_t*)0x7fff001fecf4 = t374;
    *(uint8_t*)0x7fff001fecf3 = t375;
    *(uint8_t*)0x7fff001fecf2 = t376;
    *(uint8_t*)0x7fff001fecf1 = t377;
    *(uint64_t*)0x7fff001fecf0 = v3017;

    // 0x1405dc795: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t378;
    *(uint8_t*)0x7fff001fecee = t379;
    *(uint8_t*)0x7fff001feced = t380;
    *(uint8_t*)0x7fff001fecec = t381;
    *(uint8_t*)0x7fff001feceb = t382;
    *(uint8_t*)0x7fff001fecea = t383;
    *(uint8_t*)0x7fff001fece9 = t384;
    *(uint64_t*)0x7fff001fece8 = v3030;

    // 0x1405dc7a4: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t385;
    *(uint8_t*)0x7fff001fece6 = t386;
    *(uint8_t*)0x7fff001fece5 = t387;
    *(uint8_t*)0x7fff001fece4 = t388;
    *(uint8_t*)0x7fff001fece3 = t389;
    *(uint8_t*)0x7fff001fece2 = t390;
    *(uint8_t*)0x7fff001fece1 = t391;
    *(uint64_t*)0x7fff001fece0 = v3043;

    // 0x1405dc820: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3173;

    // 0x1405dc837: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3115;

    // 0x1405dc860: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3107;

    // 0x1405dc871: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3277;

    // 0x1405dc8e3: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3402;

    // 0x1405dc918: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2989;

    // 0x1405dc929: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3498;

    // 0x1405dc961: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3584;

    // 0x1405dc98e: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3437;

    // 0x1405dc9a8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3693;

    // 0x1405dc9c5: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xc2c39c3c689102c5;

    // 0x1405dc9cc: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3738;

    // 0x1405dc9df: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xc2c39c3c689102c6;

    // 0x1405dc9e5: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3768;

    // 0x1405dca06: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0xf6;
    *(uint8_t*)0x7fff001fedc6 = 0xa0;
    *(uint8_t*)0x7fff001fedc5 = 0x75;
    *(uint8_t*)0x7fff001fedc4 = 0x6f;
    *(uint8_t*)0x7fff001fedc3 = 0x2d;
    *(uint8_t*)0x7fff001fedc2 = 0x43;
    *(uint8_t*)0x7fff001fedc1 = 0xe6;
    *(uint64_t*)0x7fff001fedc0 = v2846;

    // 0x1405dca6b: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0xe5;
    *(uint8_t*)0x7fff001fed2e = 0x9b;
    *(uint8_t*)0x7fff001fed2d = 0xb4;
    *(uint8_t*)0x7fff001fed2c = 0x4f;
    *(uint8_t*)0x7fff001fed2b = 0x93;
    *(uint8_t*)0x7fff001fed2a = 0x16;
    *(uint8_t*)0x7fff001fed29 = 0xe6;
    *(uint64_t*)0x7fff001fed28 = v3938;

    // 0x1405dca9d: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3997;

    // 0x1405dcac2: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v4043;

    // 0x1405dcad6: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x1405dcb0d: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405dcb17: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405dcb47: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405dcb50: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405dcb9d: cmp qword ptr [rbp - 8], rdx
    *(bytes<0>*)<sym> = v3997;

    // 0x1405dcba4: cmp rsi, rdx
    *(bytes<0>*)<sym> = v4061;

    // 0x1405dcbc0: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405dcbfa: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x33;
    *(uint8_t*)0x7fff001fedf6 = 0x3b;
    *(uint8_t*)0x7fff001fedf5 = 0x49;
    *(uint8_t*)0x7fff001fedf4 = 0xf7;
    *(uint8_t*)0x7fff001fedf3 = 0xa2;
    *(uint8_t*)0x7fff001fedf2 = 0x54;
    *(uint8_t*)0x7fff001fedf1 = 0xe9;
    *(uint64_t*)0x7fff001fedf0 = v4558;

    // 0x1405dcc48: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4649;

    // 0x1405dcc7d: lea r11d, [rdi + rcx]
    *(bytes<0>*)<sym> = t392;

    // 0x1405dcca2: and r8d, r13d
    *(bytes<0>*)<sym> = t393;

    // 0x1405dcca5: and r11d, r13d
    *(bytes<0>*)<sym> = t393;

    // 0x1405dccbc: add eax, ebx
    *(bytes<0>*)<sym> = t394;

    // 0x1405dccc1: cmp esi, r8d
    *(bytes<0>*)<sym> = t395;

    // 0x1405dccca: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405dccd1: add eax, r14d
    *(bytes<0>*)<sym> = t396;

    // 0x1405dccd7: and r15d, r13d
    *(bytes<0>*)<sym> = t397;

    // 0x1405dcce1: and r9d, r13d
    *(bytes<0>*)<sym> = t397;

    // 0x1405dcd0a: cmp r12d, r15d
    *(bytes<0>*)<sym> = t398;

    // 0x1405dcd11: add ebx, r14d
    *(bytes<0>*)<sym> = t399;

    // 0x1405dcd17: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = t400;

    // 0x1405dcd21: and r10d, r14d
    *(bytes<0>*)<sym> = t401;

    // 0x1405dcd24: or r10d, r13d
    *(bytes<0>*)<sym> = t402;

    // 0x1405dcd29: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405dcd36: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405dcd49: add r11d, r8d
    *(bytes<0>*)<sym> = t403;

    // 0x1405dcd4c: add r11d, r10d
    *(bytes<0>*)<sym> = t404;

    // 0x1405dcd66: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t405;
    *(uint8_t*)0x7fff001fed36 = t406;
    *(uint8_t*)0x7fff001fed35 = t407;
    *(uint8_t*)0x7fff001fed34 = t408;
    *(uint8_t*)0x7fff001fed33 = t409;
    *(uint8_t*)0x7fff001fed32 = t410;
    *(uint8_t*)0x7fff001fed31 = t411;
    *(uint64_t*)0x7fff001fed30 = v5149;

    // 0x1405dcd77: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t412;
    *(uint8_t*)0x7fff001fed3e = t413;
    *(uint8_t*)0x7fff001fed3d = t414;
    *(uint8_t*)0x7fff001fed3c = t415;
    *(uint8_t*)0x7fff001fed3b = t416;
    *(uint8_t*)0x7fff001fed3a = t417;
    *(uint8_t*)0x7fff001fed39 = t418;
    *(uint64_t*)0x7fff001fed38 = v5171;

    // 0x1405dcd96: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t419;
    *(uint8_t*)0x7fff001fed4e = t420;
    *(uint8_t*)0x7fff001fed4d = t421;
    *(uint8_t*)0x7fff001fed4c = t422;
    *(uint8_t*)0x7fff001fed4b = t423;
    *(uint8_t*)0x7fff001fed4a = t424;
    *(uint8_t*)0x7fff001fed49 = t425;
    *(uint64_t*)0x7fff001fed48 = v5216;

    // 0x1405dcec6: cmp r9, rcx
    *(bytes<0>*)<sym> = t426;

    // 0x1405dced1: and ecx, esi
    *(bytes<0>*)<sym> = t427;

    // 0x1405dced6: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t428;
    *(uint8_t*)0x7fff001fedae = t429;
    *(uint8_t*)0x7fff001fedad = t430;
    *(uint8_t*)0x7fff001fedac = t431;
    *(uint8_t*)0x7fff001fedab = t432;
    *(uint8_t*)0x7fff001fedaa = t433;
    *(uint8_t*)0x7fff001feda9 = t434;
    *(uint64_t*)0x7fff001feda8 = v5581;

    // 0x1405dcfd8: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5874;

    // 0x1405dd007: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5924;

    // 0x1405dd01d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5941;

    // 0x1405dd062: and r9d, r14d
    *(bytes<0>*)<sym> = t435;

    // 0x1405dd068: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t436;
    *(uint8_t*)0x7fff001fee0e = t437;
    *(uint8_t*)0x7fff001fee0d = t438;
    *(uint8_t*)0x7fff001fee0c = t439;
    *(uint8_t*)0x7fff001fee0b = t440;
    *(uint8_t*)0x7fff001fee0a = t441;
    *(uint8_t*)0x7fff001fee09 = t442;
    *(uint64_t*)0x7fff001fee08 = v6005;

    // 0x1405dd076: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t443;
    *(uint8_t*)0x7fff001fedd6 = t444;
    *(uint8_t*)0x7fff001fedd5 = t445;
    *(uint8_t*)0x7fff001fedd4 = t446;
    *(uint8_t*)0x7fff001fedd3 = t447;
    *(uint8_t*)0x7fff001fedd2 = t448;
    *(uint8_t*)0x7fff001fedd1 = t449;
    *(uint64_t*)0x7fff001fedd0 = v6036;

    // 0x1405dd0fe: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6074;

    // 0x1405dd147: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0xe6;
    *(uint8_t*)0x7fff001fed76 = 0x6d;
    *(uint8_t*)0x7fff001fed75 = 0xb7;
    *(uint8_t*)0x7fff001fed74 = 0xfa;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0xdb;
    *(uint8_t*)0x7fff001fed71 = 0xfd;
    *(uint64_t*)0x7fff001fed70 = v6282;

    // 0x1405dd193: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6380;

    // 0x1405dd1ae: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6414;

    // 0x1405dd1e2: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6476;

    // 0x1405dd1f1: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x21;
    *(uint8_t*)0x7fff001fed56 = 0x29;
    *(uint8_t*)0x7fff001fed55 = 0x27;
    *(uint8_t*)0x7fff001fed54 = 0x9d;
    *(uint8_t*)0x7fff001fed53 = 0x9c;
    *(uint8_t*)0x7fff001fed52 = 0x86;
    *(uint8_t*)0x7fff001fed51 = 0xce;
    *(uint64_t*)0x7fff001fed50 = v6505;

    // 0x1405dd2ef: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6789;

    // 0x1405dd33d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdcabd575bf21adcc;

    // 0x1405dd377: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x37;
    *(uint8_t*)0x7fff001fed5e = 0x1b;
    *(uint8_t*)0x7fff001fed5d = 0x4c;
    *(uint8_t*)0x7fff001fed5c = 0x68;
    *(uint8_t*)0x7fff001fed5b = 0xbb;
    *(uint8_t*)0x7fff001fed5a = 0x2f;
    *(uint8_t*)0x7fff001fed59 = 0xac;
    *(uint64_t*)0x7fff001fed58 = v6957;

    // 0x1405dd3b8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t450;
    *(uint8_t*)0x7fff001fee1e = t451;
    *(uint8_t*)0x7fff001fee1d = t452;
    *(uint8_t*)0x7fff001fee1c = t453;
    *(uint8_t*)0x7fff001fee1b = t454;
    *(uint8_t*)0x7fff001fee1a = t455;
    *(uint8_t*)0x7fff001fee19 = t456;
    *(uint64_t*)0x7fff001fee18 = v7049;

    // 0x1405dd3dc: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t457;
    *(uint8_t*)0x7fff001fed7e = t458;
    *(uint8_t*)0x7fff001fed7d = t459;
    *(uint8_t*)0x7fff001fed7c = t460;
    *(uint8_t*)0x7fff001fed7b = t461;
    *(uint8_t*)0x7fff001fed7a = t462;
    *(uint8_t*)0x7fff001fed79 = t463;
    *(uint64_t*)0x7fff001fed78 = v7091;

    // 0x1405dd461: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6939;

    // 0x1405dd47f: cmp qword ptr [rbp - 0xc0], 0
    *(bytes<0>*)<sym> = v6282;

    // 0x1405dd490: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7358;

    // 0x1405dd497: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7376;

    // 0x1405dd4a8: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7408;

    // 0x1405dd4b6: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t464;
    *(uint8_t*)0x7fff001fedb6 = t465;
    *(uint8_t*)0x7fff001fedb5 = t466;
    *(uint8_t*)0x7fff001fedb4 = t467;
    *(uint8_t*)0x7fff001fedb3 = t468;
    *(uint8_t*)0x7fff001fedb2 = t469;
    *(uint8_t*)0x7fff001fedb1 = t470;
    *(uint64_t*)0x7fff001fedb0 = v7432;

    // 0x1405dd4c3: or eax, r15d
    *(bytes<0>*)<sym> = t471;

    // 0x1405dd4c6: lea r14d, [r10 + r15]
    *(bytes<0>*)<sym> = t471;

    // 0x1405dd4d3: mov esi, r15d
    *(bytes<0>*)<sym> = t471;

    // 0x1405dd4db: and esi, eax
    *(bytes<0>*)<sym> = t472;

    // 0x1405dd4dd: and ecx, eax
    *(bytes<0>*)<sym> = t473;

    // 0x1405dd4f6: mov r9d, eax
    *(bytes<0>*)<sym> = t474;

    // 0x1405dd4f9: and r9d, r10d
    *(bytes<0>*)<sym> = t475;

    // 0x1405dd4fc: lea r8d, [rdi + rax]
    *(bytes<0>*)<sym> = t474;

    // 0x1405dd500: or eax, edi
    *(bytes<0>*)<sym> = t474;

    // 0x1405dd505: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405dd50d: cmp r14d, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x1405dd519: and esi, r10d
    *(bytes<0>*)<sym> = t477;

    // 0x1405dd51f: sub r8d, ebx
    *(bytes<0>*)<sym> = t478;

    // 0x1405dd522: and r10d, r8d
    *(bytes<0>*)<sym> = t479;

    // 0x1405dd537: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7650;

    // 0x1405dd53b: or r11d, r8d
    *(bytes<0>*)<sym> = t480;

    // 0x1405dd540: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405dd55e: mov qword ptr [r9 + r15], r12
    *(uint8_t*)0x7fff001ff00f = t481;
    *(uint8_t*)0x7fff001ff00e = t482;
    *(uint8_t*)0x7fff001ff00d = t483;
    *(uint8_t*)0x7fff001ff00c = t484;
    *(uint8_t*)0x7fff001ff00b = t485;
    *(uint8_t*)0x7fff001ff00a = t486;
    *(uint8_t*)0x7fff001ff009 = t487;
    *(uint64_t*)0x7fff001ff008 = v7697;

    // 0x1405dd568: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405dd57a: cmp r10d, esi
    *(bytes<0>*)<sym> = t488;

    // 0x1405dd580: add eax, ebx
    *(bytes<0>*)<sym> = t489;

    // 0x1405dd582: neg eax
    *(bytes<0>*)<sym> = t490;

    // 0x1405dd586: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t491;

    // 0x1405dd58f: and esi, ebx
    *(bytes<0>*)<sym> = t492;

    // 0x1405dd591: or esi, ecx
    *(bytes<0>*)<sym> = t493;

    // 0x1405dd593: add esi, r11d
    *(bytes<0>*)<sym> = t494;

    // 0x1405dd59a: add ecx, r8d
    *(bytes<0>*)<sym> = t480;

    // 0x1405dd5a0: sub ecx, esi
    *(bytes<0>*)<sym> = t495;

    // 0x1405dd5f2: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7924;

    // 0x1405dd608: mov qword ptr [r10], rdi
    *(uint8_t*)0x7fff001fee47 = t496;
    *(uint8_t*)0x7fff001fee46 = t497;
    *(uint8_t*)0x7fff001fee45 = t498;
    *(uint8_t*)0x7fff001fee44 = t499;
    *(uint8_t*)0x7fff001fee43 = t500;
    *(uint8_t*)0x7fff001fee42 = t501;
    *(uint8_t*)0x7fff001fee41 = t502;
    *(uint64_t*)0x7fff001fee40 = v7951;

    // 0x1405dd60b: mov qword ptr [r10 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t503;
    *(uint8_t*)0x7fff001fee4e = t504;
    *(uint8_t*)0x7fff001fee4d = t505;
    *(uint8_t*)0x7fff001fee4c = t506;
    *(uint8_t*)0x7fff001fee4b = t507;
    *(uint8_t*)0x7fff001fee4a = t508;
    *(uint8_t*)0x7fff001fee49 = t509;
    *(uint64_t*)0x7fff001fee48 = v7319;

    // 0x1405dd613: mov qword ptr [r10 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t510;
    *(uint8_t*)0x7fff001fee76 = t511;
    *(uint8_t*)0x7fff001fee75 = t512;
    *(uint8_t*)0x7fff001fee74 = t513;
    *(uint8_t*)0x7fff001fee73 = t514;
    *(uint8_t*)0x7fff001fee72 = t515;
    *(uint8_t*)0x7fff001fee71 = t516;
    *(uint64_t*)0x7fff001fee70 = v7975;

    // 0x1405dd617: mov qword ptr [r10 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t517;
    *(uint8_t*)0x7fff001fee96 = t518;
    *(uint8_t*)0x7fff001fee95 = t519;
    *(uint8_t*)0x7fff001fee94 = t520;
    *(uint8_t*)0x7fff001fee93 = t521;
    *(uint8_t*)0x7fff001fee92 = t522;
    *(uint8_t*)0x7fff001fee91 = t523;
    *(uint64_t*)0x7fff001fee90 = v7900;

    // 0x1405dd634: mov qword ptr [r10 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t524;
    *(uint8_t*)0x7fff001feece = t525;
    *(uint8_t*)0x7fff001feecd = t526;
    *(uint8_t*)0x7fff001feecc = t527;
    *(uint8_t*)0x7fff001feecb = t528;
    *(uint8_t*)0x7fff001feeca = t529;
    *(uint8_t*)0x7fff001feec9 = t530;
    *(uint64_t*)0x7fff001feec8 = v8030;

    // 0x1405dd64c: mov qword ptr [r10 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t531;
    *(uint8_t*)0x7fff001fef2e = t532;
    *(uint8_t*)0x7fff001fef2d = t533;
    *(uint8_t*)0x7fff001fef2c = t534;
    *(uint8_t*)0x7fff001fef2b = t535;
    *(uint8_t*)0x7fff001fef2a = t536;
    *(uint8_t*)0x7fff001fef29 = t537;
    *(uint64_t*)0x7fff001fef28 = v8063;

    // 0x1405dd752: mov qword ptr [r10 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t538;
    *(uint8_t*)0x7fff001fef36 = t539;
    *(uint8_t*)0x7fff001fef35 = t540;
    *(uint8_t*)0x7fff001fef34 = t541;
    *(uint8_t*)0x7fff001fef33 = t542;
    *(uint8_t*)0x7fff001fef32 = t543;
    *(uint8_t*)0x7fff001fef31 = t544;
    *(uint64_t*)0x7fff001fef30 = v8330;

    // 0x1405dd77c: mov qword ptr [r10 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t545;
    *(uint8_t*)0x7fff001fef46 = t546;
    *(uint8_t*)0x7fff001fef45 = t547;
    *(uint8_t*)0x7fff001fef44 = t548;
    *(uint8_t*)0x7fff001fef43 = t549;
    *(uint8_t*)0x7fff001fef42 = t550;
    *(uint8_t*)0x7fff001fef41 = t551;
    *(uint64_t*)0x7fff001fef40 = v8365;

    // 0x1405dd79f: mov qword ptr [r10 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t552;
    *(uint8_t*)0x7fff001fef66 = t553;
    *(uint8_t*)0x7fff001fef65 = t554;
    *(uint8_t*)0x7fff001fef64 = t555;
    *(uint8_t*)0x7fff001fef63 = t556;
    *(uint8_t*)0x7fff001fef62 = t557;
    *(uint8_t*)0x7fff001fef61 = t558;
    *(uint64_t*)0x7fff001fef60 = v8392;

    // 0x1405dd7e4: mov qword ptr [r10 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t559;
    *(uint8_t*)0x7fff001fefb6 = t560;
    *(uint8_t*)0x7fff001fefb5 = t561;
    *(uint8_t*)0x7fff001fefb4 = t562;
    *(uint8_t*)0x7fff001fefb3 = t563;
    *(uint8_t*)0x7fff001fefb2 = t564;
    *(uint8_t*)0x7fff001fefb1 = t565;
    *(uint64_t*)0x7fff001fefb0 = v8470;

    // 0x1405dd854: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t566;
    *(uint8_t*)0x7fff001fefde = t567;
    *(uint8_t*)0x7fff001fefdd = t568;
    *(uint8_t*)0x7fff001fefdc = t569;
    *(uint8_t*)0x7fff001fefdb = t570;
    *(uint8_t*)0x7fff001fefda = t571;
    *(uint8_t*)0x7fff001fefd9 = t572;
    *(uint64_t*)0x7fff001fefd8 = v8587;

    // 0x1403c58e2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x58;
    *(uint64_t*)0x7fff001fee38 = 0x1403c58e7;

    // 0x1403c58ef: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x58;
    *(uint64_t*)0x7fff001feff8 = 0x1403c58f3;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;
```
