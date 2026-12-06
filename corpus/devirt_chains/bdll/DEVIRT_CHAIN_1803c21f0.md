# Devirtualized pseudocode — chain bdll_1803c21f0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c21f0` |
| seed | `0x851e8b46f5419006` |
| insns_emulated | `1530` |
| expected_insns | `764` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x18040c029)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18040c029` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1349 |
| raw mem_writes | 1920 |
| stmts after lifting | 3269 |
| constant-only writes before fold | 1949 |
| constant-only writes after fold  | 1949 |
| byte-stores coalesced | 182 |
| stmts killed by DCE | 1415 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xeac
   rcx = 0x0
   rdx = 0x13371d967119ebf3
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x18040c029
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = zext<?>(v3174)
    t3 = (v4456 ^ v4452)
    t4 = (v4458 * v4452)
    t5 = (v4469 >> 0x3c)
    t6 = (v4478 >> 0x20)
    t7 = (v4480 >> (zext<64>(extract<7:0>(v4471)) & 0x3f))
    t8 = (v4487 ^ v4465)
    t9 = (v4504 * v4452)
   t10 = (v4517 ^ v4515)
   t11 = (v4519 * v4515)
   t12 = (v4530 >> 0x3c)
   t13 = (v4539 >> 0x20)
   t14 = (v4541 >> (zext<64>(extract<7:0>(v4532)) & 0x3f))
   t15 = (v4548 ^ v4526)
   t16 = (v4555 * v4515)
   t17 = (v4511 ^ v4562)
   t18 = (v4573 ^ v4566)
   t19 = (v4584 ^ v4582)
   t20 = (v4586 * v4582)
   t21 = (v4597 >> 0x3c)
   t22 = (v4606 >> 0x20)
   t23 = (v4608 >> (zext<64>(extract<7:0>(v4599)) & 0x3f))
   t24 = (v4615 ^ v4593)
   t25 = (v4622 * v4582)
   t26 = (v4629 ^ v4562)
   t27 = (v4640 ^ v4633)
   t28 = (v4642 | v4575)
   t29 = concat(extract<63:8>(v4575), ((v4700 == 1) ? 0x1 : 0x0))
   t30 = (v4706 ^ v4704)
   t31 = (v4708 * v4704)
   t32 = (v4719 >> 0x3c)
   t33 = (v4728 >> 0x20)
   t34 = (v4730 >> (zext<64>(extract<7:0>(v4721)) & 0x3f))
   t35 = (v4737 ^ v4715)
   t36 = (v4744 * v4704)
   t37 = concat(extract<63:8>(v4575), 0x0)
   t38 = (v4751 ^ v4562)
   t39 = concat(0x0, ((v4777 == 1) ? 0x1 : 0x0))
   t40 = (v4813 ^ v4811)
   t41 = (v4815 * v4811)
   t42 = (v4826 >> 0x3c)
   t43 = (v4835 >> 0x20)
   t44 = (v4837 >> (zext<64>(extract<7:0>(v4828)) & 0x3f))
   t45 = (v4844 ^ v4822)
   t46 = (v4851 * v4811)
   t47 = (v4858 ^ v4562)
   t48 = (v4906 + v4898)
   t49 = (v5003 * v5005)
   t50 = (v5017 * v5015)
   t51 = (v5019 + v5007)
   t52 = (v5011 * v5001)
   t53 = (v5135 * v5005)
   t54 = (v5137 + v5131)
   t55 = (v5149 + v5141)
   t56 = (v5151 + v5170)
   t57 = (v5185 * v5015)
   t58 = (v5187 + v5131)
   t59 = (v5301 & v5303)
   t60 = (v5305 + v5305)
   t61 = (v5293 + v5303)
   t62 = (v5320 - v5312)
   t63 = (v5332 >> 0x27)
   t64 = zext<?>(v5350)
   t65 = (v5303 >> 0x26)
   t66 = zext<?>(v5375)
   t67 = zext<?>(v5383)
   t68 = (v5359 & v5407)
   t69 = (v5322 & v5407)
   t70 = zext<?>(v5444)
   t71 = (v5464 & v5407)
   t72 = concat(0x0, (((~(v5482) & ~(v5486)) == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v5531)
   t74 = (v5540 << 0x27)
   t75 = (v5542 | v5466)
   t76 = (v5549 >> 0xe)
   t77 = (v5565 - v5558)
   t78 = (v5575 + v5558)
   t79 = (v5324 + v5598)
   t80 = (v5324 | v5598)
   t81 = (v5606 - v5608)
   t82 = (v5636 - v5629)
   t83 = (v5638 + v5646)
   t84 = (v5615 & v5662)
   t85 = zext<?>(v5678)
   t86 = zext<?>(v5694)
   t87 = zext<?>(v5703)
   t88 = (v5617 & v5662)
   t89 = zext<?>(v5727)
   t90 = (v5712 - v5749)
   t91 = (v5757 + v5646)
   t92 = (v5728 << 0x27)
   t93 = (v5765 + v5773)
   t94 = (v5992 ^ v5984)
   t95 = -(v5994)
   t96 = (v6289 + v6275)
   t97 = (v6309 + v6307)
   t98 = (v7326 - v7370)
   t99 = (v8160 ^ v8158)
  t100 = (v8164 * v8158)
  t101 = (v8175 >> 0x3c)
  t102 = (v8184 >> 0x20)
  t103 = (v8186 >> (zext<64>(extract<7:0>(v8177)) & 0x3f))
  t104 = (v8193 ^ v8171)
  t105 = (v8209 ^ v8207)
  t106 = (v8211 * v8207)
  t107 = (v8222 >> 0x3c)
  t108 = (v8231 >> 0x20)
  t109 = (v8233 >> (zext<64>(extract<7:0>(v8224)) & 0x3f))
  t110 = (v8200 * v8158)
  t111 = (v8240 ^ v8218)
  t112 = (v8251 * v8207)
  t113 = (v8247 ^ v8258)
  t114 = (v8271 ^ v8269)
  t115 = (v8273 * v8269)
  t116 = (v8284 >> 0x3c)
  t117 = (v8293 >> 0x20)
  t118 = (v8295 >> (zext<64>(extract<7:0>(v8286)) & 0x3f))
  t119 = (v8309 ^ v8262)
  t120 = (v8302 ^ v8280)
  t121 = (v8318 * v8269)
  t122 = (v8325 ^ v8258)
  t123 = (v8336 ^ v8329)
  t124 = (v8338 | v8311)
  t125 = concat(0x73a98, ((v8396 == 1) ? 0x1 : 0x0))
  t126 = (v8402 ^ v8400)
  t127 = (v8415 * v8400)
  t128 = (v8426 >> 0x3c)
  t129 = (v8435 >> 0x20)
  t130 = (v8437 >> (zext<64>(extract<7:0>(v8428)) & 0x3f))
  t131 = (v8444 ^ v8422)
  t132 = (v8451 * v8400)
  t133 = concat(0x73a98, (((v8396 == 1) ? 0x1 : 0x0) & 0x1))
  t134 = (v8458 ^ v8258)
  t135 = concat(0x0, ((v8484 == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v8491)
  t137 = zext<?>(v8494)
  t138 = (v8517 ^ v8515)
  t139 = (v8519 * v8515)
  t140 = (v8530 >> 0x3c)
  t141 = (v8539 >> 0x20)
  t142 = (v8541 >> (zext<64>(extract<7:0>(v8532)) & 0x3f))
  t143 = (v8548 ^ v8526)
  t144 = (v8555 * v8515)
  t145 = (v8562 ^ v8258)
  t146 = (v8354 + v8566)
  t147 = (v8584 - v8389)
  t148 = (v8605 + v8597)
  t149 = (v8607 * v8502)
  t150 = (v8615 + v8389)
  t151 = (v8643 - v8630)
  t152 = (v8659 ^ v8657)
  t153 = (v8661 * v8657)
  t154 = (v8672 >> 0x3c)
  t155 = (v8681 >> 0x20)
  t156 = (v8683 >> (zext<64>(extract<7:0>(v8674)) & 0x3f))
  t157 = (v8697 + v8645)
  t158 = (v8690 ^ v8668)
  t159 = (v8707 * v8657)
  t160 = (v8720 ^ v8718)
  t161 = (v8722 * v8718)
  t162 = (v8733 >> 0x3c)
  t163 = (v8742 >> 0x20)
  t164 = (v8744 >> (zext<64>(extract<7:0>(v8735)) & 0x3f))
  t165 = (v8751 ^ v8729)
  t166 = (v8758 * v8718)
  t167 = (v8765 ^ v8714)
  t168 = (v8778 ^ v8776)
  t169 = (v8782 * v8776)
  t170 = (v8793 >> 0x3c)
  t171 = (v8802 >> 0x20)
  t172 = (v8804 >> (zext<64>(extract<7:0>(v8795)) & 0x3f))
  t173 = (v8818 ^ v8769)
  t174 = (v8811 ^ v8789)
  t175 = (v8827 * v8776)
  t176 = (v8834 ^ v8714)
  t177 = (v8845 ^ v8838)
  t178 = (v8847 | v8820)
  t179 = concat(0x73a98, ((v8887 == 1) ? 0x1 : 0x0))
  t180 = (v8893 ^ v8891)
  t181 = (v8908 * v8891)
  t182 = (v8919 >> 0x3c)
  t183 = (v8928 >> 0x20)
  t184 = (v8930 >> (zext<64>(extract<7:0>(v8921)) & 0x3f))
  t185 = (v8937 ^ v8915)
  t186 = (v8951 * v8891)
  t187 = (v8958 ^ v8714)
  t188 = concat(0x0, ((v8984 == 1) ? 0x1 : 0x0))
  t189 = (v8895 ^ v9097)
  t190 = (v9099 * v9097)
  t191 = (v9110 >> 0x3c)
  t192 = (v9119 >> 0x20)
  t193 = (v9121 >> (zext<64>(extract<7:0>(v9112)) & 0x3f))
  t194 = (v9128 ^ v9106)
  t195 = (v9144 * v9097)
  t196 = (v9151 ^ v8714)
  t197 = (v8354 + v9155)
  t198 = (v9173 - v8389)
  t199 = (v9181 - v8615)
  t200 = (v9205 + v9197)
  t201 = (v9233 + v8630)
  t202 = (v9259 + v9257)
  t203 = (v9305 | v9307)
  t204 = (v9309 * v9018)
  t205 = (v9331 * v9327)
  t206 = (v9337 * v9327)
  t207 = (v9333 + v9018)
  t208 = (v9355 - v9018)
  t209 = (v9370 + v9362)
  t210 = (v9372 + v9339)
  t211 = (v9420 - v9033)
  t212 = (v9583 * v8495)
  t213 = (v9549 + v9591)
  t214 = (v9565 - v9591)
  t215 = (v9573 - v9591)
  t216 = (v9655 - v9035)
  t217 = (v9679 - v9669)
  t218 = (v9669 + v9689)
  t219 = (v9715 & v9711)
  t220 = (v9717 + v9717)
  t221 = (v9713 + v9711)
  t222 = (v9732 - v9724)
  t223 = (v9734 & v9744)
  t224 = (v9736 & v9744)
  t225 = -(v9703)
  t226 = (v9760 * v9309)
  t227 = (v9774 >> 0x24)
  t228 = (v9772 >> 0x23)
  t229 = zext<?>(v9790)
  t230 = concat(0x0, (((~(v9809) & ~(v9813)) == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v9817)
  t232 = zext<?>(v9833)
  t233 = zext<?>(v9842)
  t234 = zext<?>(v9851)
  t235 = (v9852 << 0x24)
  t236 = (v9860 | v9753)
  t237 = (v9874 * v9867)
  t238 = (v9867 - v9695)
  t239 = (v9876 - v9695)
  t240 = (v9695 + v9768)
  t241 = (v9880 - v9768)
  t242 = (v9888 - v9768)
  t243 = zext<?>(v9965)
  t244 = (v9968 - v9966)
  t245 = concat(extract<63:8>(v9818), 0x1)
  t246 = (v10044 * v9963)
  t247 = concat(extract<63:8>(v9818), 0x0)
  t248 = (v10046 - v10084)
  t249 = (v10106 * v10114)
  t250 = (v10136 * v9970)
  t251 = (v10143 + v9966)
  t252 = (v10168 - v10084)
  t253 = (v10170 - v10084)
  t254 = (v10084 + v10116)
  t255 = (v10174 - v10116)
  t256 = (v10182 - v10116)
  t257 = (v10269 - v10265)
  t258 = (v10279 + v10271)
  t259 = (v10281 * v10289)
  t260 = (v10297 + v10291)
  t261 = (v10313 - v10305)
  t262 = (v10323 + v10305)
  t263 = (v10358 + v9155)
  t264 = (v10453 * v10445)
  t265 = (v10445 - v10455)
  t266 = (v10469 + v10459)
  t267 = (v10493 + v10491)
  t268 = (v10523 + v10467)
  t269 = (v10555 + v10547)
  t270 = (v10557 + v9286)
  t271 = extract<63:56>(v2059)
  t272 = extract<55:48>(v2059)
  t273 = extract<47:40>(v2059)
  t274 = extract<39:32>(v2059)
  t275 = extract<31:24>(v2059)
  t276 = extract<23:16>(v2059)
  t277 = extract<15:8>(v2059)
  t278 = extract<63:56>(v2050)
  t279 = extract<55:48>(v2050)
  t280 = extract<47:40>(v2050)
  t281 = extract<39:32>(v2050)
  t282 = extract<31:24>(v2050)
  t283 = extract<23:16>(v2050)
  t284 = extract<15:8>(v2050)
  t285 = extract<63:56>(v2056)
  t286 = extract<55:48>(v2056)
  t287 = extract<47:40>(v2056)
  t288 = extract<39:32>(v2056)
  t289 = extract<31:24>(v2056)
  t290 = extract<23:16>(v2056)
  t291 = extract<15:8>(v2056)
  t292 = extract<63:56>(v2048)
  t293 = extract<55:48>(v2048)
  t294 = extract<47:40>(v2048)
  t295 = extract<39:32>(v2048)
  t296 = extract<31:24>(v2048)
  t297 = extract<23:16>(v2048)
  t298 = extract<15:8>(v2048)
  t299 = extract<63:56>(v2049)
  t300 = extract<55:48>(v2049)
  t301 = extract<47:40>(v2049)
  t302 = extract<39:32>(v2049)
  t303 = extract<31:24>(v2049)
  t304 = extract<23:16>(v2049)
  t305 = extract<15:8>(v2049)
  t306 = extract<63:56>(v2055)
  t307 = extract<55:48>(v2055)
  t308 = extract<47:40>(v2055)
  t309 = extract<39:32>(v2055)
  t310 = extract<31:24>(v2055)
  t311 = extract<23:16>(v2055)
  t312 = extract<15:8>(v2055)
  t313 = extract<63:56>(v2054)
  t314 = extract<55:48>(v2054)
  t315 = extract<47:40>(v2054)
  t316 = extract<39:32>(v2054)
  t317 = extract<31:24>(v2054)
  t318 = extract<23:16>(v2054)
  t319 = extract<15:8>(v2054)
  t320 = extract<63:56>(v2051)
  t321 = extract<55:48>(v2051)
  t322 = extract<47:40>(v2051)
  t323 = extract<39:32>(v2051)
  t324 = extract<31:24>(v2051)
  t325 = extract<23:16>(v2051)
  t326 = extract<15:8>(v2051)
  t327 = extract<63:56>(v2247)
  t328 = extract<55:48>(v2247)
  t329 = extract<47:40>(v2247)
  t330 = extract<39:32>(v2247)
  t331 = extract<31:24>(v2247)
  t332 = extract<23:16>(v2247)
  t333 = extract<15:8>(v2247)
  t334 = extract<63:56>(v2058)
  t335 = extract<55:48>(v2058)
  t336 = extract<47:40>(v2058)
  t337 = extract<39:32>(v2058)
  t338 = extract<31:24>(v2058)
  t339 = extract<23:16>(v2058)
  t340 = extract<15:8>(v2058)
  t341 = extract<63:56>(v2053)
  t342 = extract<55:48>(v2053)
  t343 = extract<47:40>(v2053)
  t344 = extract<39:32>(v2053)
  t345 = extract<31:24>(v2053)
  t346 = extract<23:16>(v2053)
  t347 = extract<15:8>(v2053)
  t348 = extract<63:56>(v2057)
  t349 = extract<55:48>(v2057)
  t350 = extract<47:40>(v2057)
  t351 = extract<39:32>(v2057)
  t352 = extract<31:24>(v2057)
  t353 = extract<23:16>(v2057)
  t354 = extract<15:8>(v2057)
  t355 = (0xe5037757 * extract<31:0>(v2247))
  t356 = extract<63:56>(v3175)
  t357 = extract<55:48>(v3175)
  t358 = extract<47:40>(v3175)
  t359 = extract<39:32>(v3175)
  t360 = extract<31:24>(v3174)
  t361 = extract<23:16>(v3174)
  t362 = extract<15:8>(v3174)
  t363 = extract<63:56>(v3460)
  t364 = extract<55:48>(v3460)
  t365 = extract<47:40>(v3460)
  t366 = extract<39:32>(v3460)
  t367 = extract<31:24>(v3460)
  t368 = extract<23:16>(v3460)
  t369 = extract<15:8>(v3460)
  t370 = extract<63:56>(v3473)
  t371 = extract<55:48>(v3473)
  t372 = extract<47:40>(v3473)
  t373 = extract<39:32>(v3473)
  t374 = extract<31:24>(v3473)
  t375 = extract<23:16>(v3473)
  t376 = extract<15:8>(v3473)
  t377 = extract<63:56>(v3499)
  t378 = extract<55:48>(v3499)
  t379 = extract<47:40>(v3499)
  t380 = extract<39:32>(v3499)
  t381 = extract<31:24>(v3499)
  t382 = extract<23:16>(v3499)
  t383 = extract<15:8>(v3499)
  t384 = extract<63:56>(v3512)
  t385 = extract<55:48>(v3512)
  t386 = extract<47:40>(v3512)
  t387 = extract<39:32>(v3512)
  t388 = extract<31:24>(v3512)
  t389 = extract<23:16>(v3512)
  t390 = extract<15:8>(v3512)
  t391 = (v4762 - v4769)
  t392 = extract<63:56>(v4862)
  t393 = extract<55:48>(v4862)
  t394 = extract<47:40>(v4862)
  t395 = extract<39:32>(v4862)
  t396 = extract<31:24>(v4862)
  t397 = extract<23:16>(v4862)
  t398 = extract<15:8>(v4862)
  t399 = (0x4a1da2 + extract<31:0>(v5334))
  t400 = (extract<31:0>(v5361) & 0x943b44)
  t401 = (v5350 - v5375)
  t402 = (v5416 - v5409)
  t403 = (v5383 + zext<?>(v5425))
  t404 = extract<63:56>(v5267)
  t405 = extract<55:48>(v5267)
  t406 = extract<47:40>(v5267)
  t407 = extract<39:32>(v5267)
  t408 = extract<31:24>(v5267)
  t409 = extract<23:16>(v5267)
  t410 = extract<15:8>(v5267)
  t411 = (v5466 - v5416)
  t412 = (v5444 - extract<31:0>(v5488))
  t413 = (v5531 | 0x9d86e9)
  t414 = (v5664 - v5466)
  t415 = ((v5444 + 0x9d86e9) + zext<?>(v5688))
  t416 = (v5694 - extract<31:0>(v5488))
  t417 = (v5664 - v5712)
  t418 = (v5703 - (v5678 + zext<?>(v5721)))
  t419 = extract<63:56>(v5579)
  t420 = extract<55:48>(v5579)
  t421 = extract<47:40>(v5579)
  t422 = extract<39:32>(v5579)
  t423 = extract<31:24>(v5579)
  t424 = extract<23:16>(v5579)
  t425 = extract<15:8>(v5579)
  t426 = extract<63:56>(v6126)
  t427 = extract<55:48>(v6126)
  t428 = extract<47:40>(v6126)
  t429 = extract<39:32>(v6126)
  t430 = extract<31:24>(v6126)
  t431 = extract<23:16>(v6126)
  t432 = extract<15:8>(v6126)
  t433 = extract<63:56>(v6512)
  t434 = extract<55:48>(v6512)
  t435 = extract<47:40>(v6512)
  t436 = extract<39:32>(v6512)
  t437 = extract<31:24>(v6512)
  t438 = extract<23:16>(v6512)
  t439 = extract<15:8>(v6512)
  t440 = extract<63:56>(v6566)
  t441 = extract<55:48>(v6566)
  t442 = extract<47:40>(v6566)
  t443 = extract<39:32>(v6566)
  t444 = extract<31:24>(v6566)
  t445 = extract<23:16>(v6566)
  t446 = extract<15:8>(v6566)
  t447 = extract<63:56>(v6518)
  t448 = extract<55:48>(v6518)
  t449 = extract<47:40>(v6518)
  t450 = extract<39:32>(v6518)
  t451 = extract<31:24>(v6518)
  t452 = extract<23:16>(v6518)
  t453 = extract<15:8>(v6518)
  t454 = extract<63:56>(v6644)
  t455 = extract<55:48>(v6644)
  t456 = extract<47:40>(v6644)
  t457 = extract<39:32>(v6644)
  t458 = extract<31:24>(v6644)
  t459 = extract<23:16>(v6644)
  t460 = extract<15:8>(v6644)
  t461 = extract<63:56>(v6546)
  t462 = extract<55:48>(v6546)
  t463 = extract<47:40>(v6546)
  t464 = extract<39:32>(v6546)
  t465 = extract<31:24>(v6546)
  t466 = extract<23:16>(v6546)
  t467 = extract<15:8>(v6546)
  t468 = extract<63:56>(v6534)
  t469 = extract<55:48>(v6534)
  t470 = extract<47:40>(v6534)
  t471 = extract<39:32>(v6534)
  t472 = extract<31:24>(v6534)
  t473 = extract<23:16>(v6534)
  t474 = extract<15:8>(v6534)
  t475 = extract<63:56>(v6538)
  t476 = extract<55:48>(v6538)
  t477 = extract<47:40>(v6538)
  t478 = extract<39:32>(v6538)
  t479 = extract<31:24>(v6538)
  t480 = extract<23:16>(v6538)
  t481 = extract<15:8>(v6538)
  t482 = extract<63:56>(v6771)
  t483 = extract<55:48>(v6771)
  t484 = extract<47:40>(v6771)
  t485 = extract<39:32>(v6771)
  t486 = extract<31:24>(v6771)
  t487 = extract<23:16>(v6771)
  t488 = extract<15:8>(v6771)
  t489 = extract<63:56>(v6540)
  t490 = extract<55:48>(v6540)
  t491 = extract<47:40>(v6540)
  t492 = extract<39:32>(v6540)
  t493 = extract<31:24>(v6540)
  t494 = extract<23:16>(v6540)
  t495 = extract<15:8>(v6540)
  t496 = extract<63:56>(v6768)
  t497 = extract<55:48>(v6768)
  t498 = extract<47:40>(v6768)
  t499 = extract<39:32>(v6768)
  t500 = extract<31:24>(v6768)
  t501 = extract<23:16>(v6768)
  t502 = extract<15:8>(v6768)
  t503 = extract<63:56>(v6554)
  t504 = extract<55:48>(v6554)
  t505 = extract<47:40>(v6554)
  t506 = extract<39:32>(v6554)
  t507 = extract<31:24>(v6554)
  t508 = extract<23:16>(v6554)
  t509 = extract<15:8>(v6554)
  t510 = extract<63:56>(v6558)
  t511 = extract<55:48>(v6558)
  t512 = extract<47:40>(v6558)
  t513 = extract<39:32>(v6558)
  t514 = extract<31:24>(v6558)
  t515 = extract<23:16>(v6558)
  t516 = extract<15:8>(v6558)
  t517 = extract<63:56>(v6932)
  t518 = extract<55:48>(v6932)
  t519 = extract<47:40>(v6932)
  t520 = extract<39:32>(v6932)
  t521 = extract<31:24>(v6932)
  t522 = extract<23:16>(v6932)
  t523 = extract<15:8>(v6932)
  t524 = extract<63:56>(v6568)
  t525 = extract<55:48>(v6568)
  t526 = extract<47:40>(v6568)
  t527 = extract<39:32>(v6568)
  t528 = extract<31:24>(v6568)
  t529 = extract<23:16>(v6568)
  t530 = extract<15:8>(v6568)
  t531 = extract<63:56>(v7326)
  t532 = extract<55:48>(v7326)
  t533 = extract<47:40>(v7326)
  t534 = extract<39:32>(v7326)
  t535 = extract<31:24>(v7326)
  t536 = extract<23:16>(v7326)
  t537 = extract<15:8>(v7326)
  t538 = extract<63:56>(v8162)
  t539 = extract<55:48>(v8162)
  t540 = extract<47:40>(v8162)
  t541 = extract<39:32>(v8162)
  t542 = extract<31:24>(v8162)
  t543 = extract<23:16>(v8162)
  t544 = extract<15:8>(v8162)
  t545 = (v8469 - v8476)
  t546 = (((v8396 == 1) ? 0x1 : 0x0) & 0x1)
  t547 = zext<?>(v8490)
  t548 = (extract<31:0>(v8488) & v8491)
  t549 = extract<63:56>(v8495)
  t550 = extract<55:48>(v8495)
  t551 = extract<47:40>(v8495)
  t552 = extract<39:32>(v8495)
  t553 = extract<31:24>(v8494)
  t554 = extract<23:16>(v8494)
  t555 = extract<15:8>(v8494)
  t556 = extract<63:56>(v8566)
  t557 = extract<55:48>(v8566)
  t558 = extract<47:40>(v8566)
  t559 = extract<39:32>(v8566)
  t560 = extract<31:24>(v8566)
  t561 = extract<23:16>(v8566)
  t562 = extract<15:8>(v8566)
  t563 = extract<63:56>(v8615)
  t564 = extract<55:48>(v8615)
  t565 = extract<47:40>(v8615)
  t566 = extract<39:32>(v8615)
  t567 = extract<31:24>(v8615)
  t568 = extract<23:16>(v8615)
  t569 = extract<15:8>(v8615)
  t570 = extract<63:56>(v8630)
  t571 = extract<55:48>(v8630)
  t572 = extract<47:40>(v8630)
  t573 = extract<39:32>(v8630)
  t574 = extract<31:24>(v8630)
  t575 = extract<23:16>(v8630)
  t576 = extract<15:8>(v8630)
  t577 = extract<63:56>(v8780)
  t578 = extract<55:48>(v8780)
  t579 = extract<47:40>(v8780)
  t580 = extract<39:32>(v8780)
  t581 = extract<31:24>(v8780)
  t582 = extract<23:16>(v8780)
  t583 = extract<15:8>(v8780)
  t584 = (v8962 - v8969)
  t585 = extract<63:56>(v9005)
  t586 = extract<55:48>(v9005)
  t587 = extract<47:40>(v9005)
  t588 = extract<39:32>(v9005)
  t589 = extract<31:24>(v9005)
  t590 = extract<23:16>(v9005)
  t591 = extract<15:8>(v9005)
  t592 = extract<63:56>(v9037)
  t593 = extract<55:48>(v9037)
  t594 = extract<47:40>(v9037)
  t595 = extract<39:32>(v9037)
  t596 = extract<31:24>(v9037)
  t597 = extract<23:16>(v9037)
  t598 = extract<15:8>(v9037)
  t599 = extract<63:56>(v9050)
  t600 = extract<55:48>(v9050)
  t601 = extract<47:40>(v9050)
  t602 = extract<39:32>(v9050)
  t603 = extract<31:24>(v9050)
  t604 = extract<23:16>(v9050)
  t605 = extract<15:8>(v9050)
  t606 = extract<63:56>(v9155)
  t607 = extract<55:48>(v9155)
  t608 = extract<47:40>(v9155)
  t609 = extract<39:32>(v9155)
  t610 = extract<31:24>(v9155)
  t611 = extract<23:16>(v9155)
  t612 = extract<15:8>(v9155)
  t613 = extract<63:56>(v9286)
  t614 = extract<55:48>(v9286)
  t615 = extract<47:40>(v9286)
  t616 = extract<39:32>(v9286)
  t617 = extract<31:24>(v9286)
  t618 = extract<23:16>(v9286)
  t619 = extract<15:8>(v9286)
  t620 = extract<63:56>(v9309)
  t621 = extract<55:48>(v9309)
  t622 = extract<47:40>(v9309)
  t623 = extract<39:32>(v9309)
  t624 = extract<31:24>(v9309)
  t625 = extract<23:16>(v9309)
  t626 = extract<15:8>(v9309)
  t627 = (extract<31:0>(v9783) & 0x9ca044c)
  t628 = (v9753 - v9746)
  t629 = (extract<31:0>(v9815) | v9790)
  t630 = (v9746 - v9711)
  t631 = (extract<31:0>(v9776) + zext<?>(v9827))
  t632 = (v9833 - v9817)
  t633 = (v9842 + 0xce50226)
  t634 = extract<31:0>(v9963)
  t635 = extract<63:56>(v9996)
  t636 = extract<55:48>(v9996)
  t637 = extract<47:40>(v9996)
  t638 = extract<39:32>(v9996)
  t639 = extract<31:24>(v9996)
  t640 = extract<23:16>(v9996)
  t641 = extract<15:8>(v9996)
  t642 = extract<63:56>(v9403)
  t643 = extract<55:48>(v9403)
  t644 = extract<47:40>(v9403)
  t645 = extract<39:32>(v9403)
  t646 = extract<31:24>(v9403)
  t647 = extract<23:16>(v9403)
  t648 = extract<15:8>(v9403)
  t649 = extract<63:56>(v9647)
  t650 = extract<55:48>(v9647)
  t651 = extract<47:40>(v9647)
  t652 = extract<39:32>(v9647)
  t653 = extract<31:24>(v9647)
  t654 = extract<23:16>(v9647)
  t655 = extract<15:8>(v9647)
  t656 = extract<63:56>(v9940)
  t657 = extract<55:48>(v9940)
  t658 = extract<47:40>(v9940)
  t659 = extract<39:32>(v9940)
  t660 = extract<31:24>(v9940)
  t661 = extract<23:16>(v9940)
  t662 = extract<15:8>(v9940)
  t663 = extract<63:56>(v10147)
  t664 = extract<55:48>(v10147)
  t665 = extract<47:40>(v10147)
  t666 = extract<39:32>(v10147)
  t667 = extract<31:24>(v10147)
  t668 = extract<23:16>(v10147)
  t669 = extract<15:8>(v10147)
  t670 = extract<63:56>(v10232)
  t671 = extract<55:48>(v10232)
  t672 = extract<47:40>(v10232)
  t673 = extract<39:32>(v10232)
  t674 = extract<31:24>(v10232)
  t675 = extract<23:16>(v10232)
  t676 = extract<15:8>(v10232)
  t677 = extract<63:56>(v10337)
  t678 = extract<55:48>(v10337)
  t679 = extract<47:40>(v10337)
  t680 = extract<39:32>(v10337)
  t681 = extract<31:24>(v10337)
  t682 = extract<23:16>(v10337)
  t683 = extract<15:8>(v10337)
  t684 = extract<63:56>(v10366)
  t685 = extract<55:48>(v10366)
  t686 = extract<47:40>(v10366)
  t687 = extract<39:32>(v10366)
  t688 = extract<31:24>(v10366)
  t689 = extract<23:16>(v10366)
  t690 = extract<15:8>(v10366)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18009dca0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810abb86: mov rbp, rsp
    rbp = v2770;

    // 0x1810abb90: mov r15, r12
    r15 = v2673;

    // 0x1810abb93: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1810abb9b: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1810abbbd: seta bl
    rbx = t1;

    // 0x1810abbd9: mov r13, qword ptr [r15 + 0x170]
    r13 = v2411;

    // 0x1810abc08: mov rdi, rdx
    rdi = v2887;

    // 0x1810abc1b: imul r8, rcx
    r8 = v2907;

    // 0x1810abc42: imul rdi, rcx
    rdi = v2954;

    // 0x1810abc49: mov r10, r8
    r10 = v2966;

    // 0x1810abc56: mov rdx, r13
    rdx = v2849;

    // 0x1810abc59: xor rdx, rax
    rdx = v2976;

    // 0x1810abc60: mov rcx, rdx
    rcx = v2987;

    // 0x1810abc67: mov r9, rdx
    r9 = v2987;

    // 0x1810abc7f: mov r10, r9
    r10 = v3042;

    // 0x1810abc8c: mov rdi, r13
    rdi = v2849;

    // 0x1810abc8f: xor rdi, rdx
    rdi = v3048;

    // 0x1810abc96: mov rcx, rdi
    rcx = v3059;

    // 0x1810abc9d: mov rax, rdi
    rax = v3059;

    // 0x1810abcb4: mov r8, r13
    r8 = v2849;

    // 0x1810abcb7: xor r8, rdi
    r8 = v3095;

    // 0x1810abcbe: mov rcx, r8
    rcx = v3106;

    // 0x1810abcc5: mov r9, r8
    r9 = v3106;

    // 0x1810abce9: imul ecx, dword ptr [r15 + 0xf0]
    rcx = t2;

    // 0x1810abd36: mov r9, r13
    r9 = v2849;

    // 0x1810abd39: xor r9, r8
    r9 = v3258;

    // 0x1810abd40: mov rcx, r9
    rcx = v3269;

    // 0x1810abd47: mov r10, r9
    r10 = v3269;

    // 0x1810abd85: mov r8, r13
    r8 = v2849;

    // 0x1810abd88: xor r8, rdi
    r8 = v3361;

    // 0x1810abd8f: mov rcx, r8
    rcx = v3372;

    // 0x1810abd96: mov r10, r8
    r10 = v3372;

    // 0x1810abdbe: mov rax, qword ptr [r15]
    rax = v2710;

    // 0x1810abdc5: mov rax, qword ptr [r15 + 8]
    rax = v2059;

    // 0x1810abdd0: mov rax, qword ptr [r15 + 0x38]
    rax = v2050;

    // 0x1810abddb: mov rax, qword ptr [r15 + 0x50]
    rax = v2234;

    // 0x1810abde6: mov rax, qword ptr [r15 + 0x78]
    rax = v2048;

    // 0x1810abdee: mov rax, qword ptr [r15 + 0x80]
    rax = v2049;

    // 0x1810abe36: mov rdi, rax
    rdi = v3561;

    // 0x1810abe4a: mov r11, r10
    r11 = v3553;

    // 0x1810abe4d: xor r11, r9
    r11 = v3581;

    // 0x1810abe54: mov rcx, r11
    rcx = v3592;

    // 0x1810abe5b: mov rsi, r11
    rsi = v3592;

    // 0x1810abe6f: mov rax, r10
    rax = v3553;

    // 0x1810abe72: xor rax, r15
    rax = v3621;

    // 0x1810abe79: mov rcx, rax
    rcx = v3632;

    // 0x1810abe80: mov rdx, rax
    rdx = v3632;

    // 0x1810abeb4: sub r15, rbx
    r15 = v3709;

    // 0x1810abede: mov rsi, r10
    rsi = v3553;

    // 0x1810abee1: xor rsi, rax
    rsi = v3759;

    // 0x1810abee8: mov rcx, rsi
    rcx = v3770;

    // 0x1810abeef: mov r11, rsi
    r11 = v3770;

    // 0x1810abf2a: mov r9, r10
    r9 = v3553;

    // 0x1810abf2d: xor r9, rax
    r9 = v3855;

    // 0x1810abf34: mov rcx, r9
    rcx = v3866;

    // 0x1810abf3b: mov r11, r9
    r11 = v3866;

    // 0x1810abf6e: mov rdi, rcx
    rdi = v3957;

    // 0x1810abf7b: mov r11, r10
    r11 = v3553;

    // 0x1810abf7e: xor r11, rax
    r11 = v3961;

    // 0x1810abf85: mov rcx, r11
    rcx = v3972;

    // 0x1810abf8c: mov r9, r11
    r9 = v3972;

    // 0x1810abfaa: add r15, rbx
    r15 = v3683;

    // 0x1810abfad: sub r9, r15
    r9 = v4032;

    // 0x1810abfba: mov r11, r13
    r11 = v2849;

    // 0x1810abfbd: xor r11, rdx
    r11 = v4055;

    // 0x1810abfc4: mov rcx, r11
    rcx = v4066;

    // 0x1810abfcb: mov rax, r11
    rax = v4066;

    // 0x1810abff3: mov r11, r13
    r11 = v2849;

    // 0x1810abff6: xor r11, r9
    r11 = v4116;

    // 0x1810abffd: mov rcx, r11
    rcx = v4127;

    // 0x1810ac004: mov rdx, r11
    rdx = v4127;

    // 0x1810ac02f: mov r11, r13
    r11 = v2849;

    // 0x1810ac032: xor r11, rax
    r11 = v4183;

    // 0x1810ac039: mov rcx, r11
    rcx = v4194;

    // 0x1810ac040: mov rbx, r11
    rbx = v4194;

    // 0x1810ac076: mov r11, r13
    r11 = v2849;

    // 0x1810ac080: xor r11, rax
    r11 = v4263;

    // 0x1810ac087: mov rcx, r11
    rcx = v4285;

    // 0x1810ac08e: mov rbx, r11
    rbx = v4285;

    // 0x1810ac0b7: mov rsi, rcx
    rsi = v4356;

    // 0x1810ac0c4: xor r13, r11
    r13 = v4360;

    // 0x1810ac0cb: mov rcx, r13
    rcx = v4369;

    // 0x1810ac0d2: mov rax, r13
    rax = v4369;

    // 0x1810ac0f0: add r8, r15
    r8 = v4039;

    // 0x1810ac0f3: sub rax, r8
    rax = v4429;

    // 0x1810ac100: mov r12, qword ptr [rbp - 0x40]
    r12 = v3499;

    // 0x1810ac104: mov r11, r12
    r11 = v4454;

    // 0x1810ac107: xor r11, rdx
    r11 = t3;

    // 0x1810ac10a: imul r11, rdx
    r11 = t4;

    // 0x1810ac10e: mov rcx, r11
    rcx = v4465;

    // 0x1810ac111: shr rcx, 0x3c
    rcx = t5;

    // 0x1810ac115: mov r9, r11
    r9 = v4465;

    // 0x1810ac118: shr r9, 0x20
    r9 = t6;

    // 0x1810ac11c: shr r9, cl
    r9 = t7;

    // 0x1810ac12c: xor r9, r11
    r9 = t8;

    // 0x1810ac12f: imul r9, rdx
    r9 = t9;

    // 0x1810ac13d: mov rdx, r12
    rdx = v4454;

    // 0x1810ac140: xor rdx, rax
    rdx = t10;

    // 0x1810ac143: imul rdx, rax
    rdx = t11;

    // 0x1810ac147: mov rcx, rdx
    rcx = v4526;

    // 0x1810ac14a: shr rcx, 0x3c
    rcx = t12;

    // 0x1810ac14e: mov r13, rdx
    r13 = v4526;

    // 0x1810ac151: shr r13, 0x20
    r13 = t13;

    // 0x1810ac155: shr r13, cl
    r13 = t14;

    // 0x1810ac158: xor r13, rdx
    r13 = t15;

    // 0x1810ac15b: imul r13, rax
    r13 = t16;

    // 0x1810ac15f: xor r9, r13
    r9 = t17;

    // 0x1810ac16c: xor rdx, r9
    rdx = t18;

    // 0x1810ac179: mov r9, r12
    r9 = v4454;

    // 0x1810ac17c: xor r9, rax
    r9 = t19;

    // 0x1810ac17f: imul r9, rax
    r9 = t20;

    // 0x1810ac183: mov rcx, r9
    rcx = v4593;

    // 0x1810ac186: shr rcx, 0x3c
    rcx = t21;

    // 0x1810ac18a: mov r11, r9
    r11 = v4593;

    // 0x1810ac18d: shr r11, 0x20
    r11 = t22;

    // 0x1810ac191: shr r11, cl
    r11 = t23;

    // 0x1810ac194: xor r11, r9
    r11 = t24;

    // 0x1810ac197: imul r11, rax
    r11 = t25;

    // 0x1810ac19b: xor r11, r13
    r11 = t26;

    // 0x1810ac1a8: xor rcx, r11
    rcx = t27;

    // 0x1810ac1af: mov rax, qword ptr [rbp - 0x68]
    rax = v2796;

    // 0x1810ac1ca: sub rsi, r9
    rsi = v4668;

    // 0x1810ac1d8: or rcx, rdx
    rcx = t28;

    // 0x1810ac1db: sete dl
    rdx = t29;

    // 0x1810ac1e8: mov rax, r12
    rax = v4454;

    // 0x1810ac1eb: xor rax, r11
    rax = t30;

    // 0x1810ac1ee: imul rax, r11
    rax = t31;

    // 0x1810ac1f2: mov rcx, rax
    rcx = v4715;

    // 0x1810ac1f5: shr rcx, 0x3c
    rcx = t32;

    // 0x1810ac1f9: mov rbx, rax
    rbx = v4715;

    // 0x1810ac1fc: shr rbx, 0x20
    rbx = t33;

    // 0x1810ac200: shr rbx, cl
    rbx = t34;

    // 0x1810ac203: xor rbx, rax
    rbx = t35;

    // 0x1810ac206: imul rbx, r11
    rbx = t36;

    // 0x1810ac20a: and dl, dil
    rdx = t37;

    // 0x1810ac20d: xor rbx, r13
    rbx = t38;

    // 0x1810ac227: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3016;

    // 0x1810ac238: sete cl
    rcx = t39;

    // 0x1810ac240: mov rdi, rcx
    rdi = v4802;

    // 0x1810ac24d: mov rdx, r12
    rdx = v4454;

    // 0x1810ac250: xor rdx, rax
    rdx = t40;

    // 0x1810ac253: imul rdx, rax
    rdx = t41;

    // 0x1810ac257: mov rcx, rdx
    rcx = v4822;

    // 0x1810ac25a: shr rcx, 0x3c
    rcx = t42;

    // 0x1810ac25e: mov r11, rdx
    r11 = v4822;

    // 0x1810ac261: shr r11, 0x20
    r11 = t43;

    // 0x1810ac265: shr r11, cl
    r11 = t44;

    // 0x1810ac268: xor r11, rdx
    r11 = t45;

    // 0x1810ac26b: imul r11, rax
    r11 = t46;

    // 0x1810ac26f: xor r11, r13
    r11 = t47;

    // 0x1810ac279: mov rax, r11
    rax = v4862;

    // 0x1810ac27c: sub rax, r8
    rax = v4880;

    // 0x1810ac27f: sub rax, r15
    rax = v4882;

    // 0x1810ac282: sub rax, rsi
    rax = v4890;

    // 0x1810ac28f: add rcx, rax
    rcx = t48;

    // 0x1810ac292: add r9, qword ptr [rbp - 0x78]
    r9 = v3447;

    // 0x1810ac296: add r9, rsi
    r9 = v4916;

    // 0x1810ac2aa: mov r9, rdi
    r9 = v4809;

    // 0x1810ac2b4: add rax, rcx
    rax = v4934;

    // 0x1810ac2bb: or r14, qword ptr [rbp - 0x20]
    r14 = v3555;

    // 0x1810ac2bf: mov rax, qword ptr [rbp - 0x30]
    rax = v3245;

    // 0x1810ac2c3: or rax, qword ptr [rbp - 0x38]
    rax = v4985;

    // 0x1810ac2d8: mov r8, qword ptr [rbp - 0x98]
    r8 = v3473;

    // 0x1810ac2df: imul rdi, r8
    rdi = t49;

    // 0x1810ac2e3: imul r14, r8
    r14 = v5005;

    // 0x1810ac2f1: mov rbx, r14
    rbx = v5011;

    // 0x1810ac2f4: imul rbx, r12
    rbx = t50;

    // 0x1810ac302: mov rax, r10
    rax = v3553;

    // 0x1810ac305: xor rax, r13
    rax = v5023;

    // 0x1810ac30c: mov rcx, rax
    rcx = v5034;

    // 0x1810ac313: mov rdx, rax
    rdx = v5034;

    // 0x1810ac31d: add rbx, rdi
    rbx = t51;

    // 0x1810ac32a: xor r10, rdi
    r10 = v5071;

    // 0x1810ac331: mov rcx, r10
    rcx = v5080;

    // 0x1810ac338: mov r15, r10
    r15 = v5080;

    // 0x1810ac350: imul r14, rsi
    r14 = t52;

    // 0x1810ac359: imul rax, r8
    rax = t53;

    // 0x1810ac35d: add rax, r14
    rax = t54;

    // 0x1810ac36a: add rcx, rax
    rcx = t55;

    // 0x1810ac36d: mov rsi, r15
    rsi = v5127;

    // 0x1810ac380: add rcx, rax
    rcx = t56;

    // 0x1810ac383: mov r10, r8
    r10 = v5005;

    // 0x1810ac386: imul r10, r12
    r10 = t57;

    // 0x1810ac38a: add r10, r14
    r10 = t58;

    // 0x1810ac392: add rbx, rcx
    rbx = v5063;

    // 0x1810ac395: sub r10, rcx
    r10 = v5191;

    // 0x1810ac398: or r9, qword ptr [rbp - 0x50]
    r9 = v4678;

    // 0x1810ac39c: mov r14, qword ptr [rbp - 0x58]
    r14 = v2792;

    // 0x1810ac3a0: mov r12, qword ptr [rbp - 8]
    r12 = v4400;

    // 0x1810ac3a4: mov rcx, r12
    rcx = v5228;

    // 0x1810ac3a7: or rcx, r9
    rcx = v5219;

    // 0x1810ac3ae: mov r11, r9
    r11 = v5219;

    // 0x1810ac3b9: add r10, rbx
    r10 = v5203;

    // 0x1810ac3d9: mov rdi, rax
    rdi = v5293;

    // 0x1810ac3dc: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3460;

    // 0x1810ac3e3: and rdi, r9
    rdi = t59;

    // 0x1810ac3e6: add rdi, rdi
    rdi = t60;

    // 0x1810ac3e9: lea rbx, [rax + r9]
    rbx = t61;

    // 0x1810ac3ed: mov rcx, rbx
    rcx = v5320;

    // 0x1810ac3f0: sub rbx, rdi
    rbx = t62;

    // 0x1810ac3f3: mov rdi, r9
    rdi = v5303;

    // 0x1810ac3f6: shr rdi, 0x27
    rdi = t63;

    // 0x1810ac3fa: mov r15, rax
    r15 = v5293;

    // 0x1810ac401: add r15d, edi
    r15 = t64;

    // 0x1810ac404: mov r8, r9
    r8 = v5303;

    // 0x1810ac407: shr r9, 0x26
    r9 = t65;

    // 0x1810ac40f: and r9d, eax
    r9 = t66;

    // 0x1810ac412: sub r15d, r9d
    r15 = t67;

    // 0x1810ac425: and r8, rdi
    r8 = t68;

    // 0x1810ac428: and rcx, rdi
    rcx = t69;

    // 0x1810ac42e: mov rax, qword ptr [rbp - 0x10]
    rax = v4959;

    // 0x1810ac435: adc r15d, 0
    r15 = t70;

    // 0x1810ac43d: mov r14, rbx
    r14 = v5324;

    // 0x1810ac440: and r14, rdi
    r14 = t71;

    // 0x1810ac449: seta r9b
    r9 = t72;

    // 0x1810ac44d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3833;

    // 0x1810ac455: mov rax, qword ptr [rbp - 0x80]
    rax = v2863;

    // 0x1810ac459: or rax, r12
    rax = v5499;

    // 0x1810ac45c: or rax, r11
    rax = v5501;

    // 0x1810ac463: or rax, rcx
    rax = v5515;

    // 0x1810ac466: mov r8d, r15d
    r8 = t70;

    // 0x1810ac469: sub r8d, r9d
    r8 = t73;

    // 0x1810ac46c: mov r10, r8
    r10 = v5532;

    // 0x1810ac46f: shl r10, 0x27
    r10 = t74;

    // 0x1810ac473: or r10, r14
    r10 = t75;

    // 0x1810ac478: shr r10, cl
    r10 = t76;

    // 0x1810ac47b: mov r13, qword ptr [rbp - 0x40]
    r13 = v3499;

    // 0x1810ac47f: sub r13, r10
    r13 = t77;

    // 0x1810ac482: imul r13, rax
    r13 = v5567;

    // 0x1810ac486: add r13, r10
    r13 = t78;

    // 0x1810ac4a3: lea rax, [rbx + r10]
    rax = t79;

    // 0x1810ac4a7: or rbx, r10
    rbx = t80;

    // 0x1810ac4aa: mov rdx, rax
    rdx = v5606;

    // 0x1810ac4ad: sub rax, rbx
    rax = t81;

    // 0x1810ac4ba: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2796;

    // 0x1810ac4c1: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3512;

    // 0x1810ac4c8: sub rsi, rcx
    rsi = t82;

    // 0x1810ac4d5: add rsi, r12
    rsi = t83;

    // 0x1810ac4d8: mov rdi, rsi
    rdi = v5648;

    // 0x1810ac4ea: and rdx, r11
    rdx = t84;

    // 0x1810ac4f1: or r8d, r10d
    r8 = t85;

    // 0x1810ac4f7: adc r15d, r10d
    r15 = t86;

    // 0x1810ac4fa: sub r15d, r9d
    r15 = t87;

    // 0x1810ac4fd: and rax, r11
    rax = t88;

    // 0x1810ac503: sbb r15d, r8d
    r15 = t89;

    // 0x1810ac506: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2792;

    // 0x1810ac50e: add rcx, rdi
    rcx = v5629;

    // 0x1810ac511: sub rax, rcx
    rax = t90;

    // 0x1810ac514: add rax, r12
    rax = t91;

    // 0x1810ac517: shl r15, 0x27
    r15 = t92;

    // 0x1810ac51b: add rax, r15
    rax = t93;

    // 0x1810ac51e: sub rsi, rdi
    rsi = v5648;

    // 0x1810ac521: mov r12, qword ptr [rbp - 0x48]
    r12 = v4003;

    // 0x1810ac529: sub rsi, rax
    rsi = v5788;

    // 0x1810ac52c: add rax, rcx
    rax = v5749;

    // 0x1810ac53c: mov r10, qword ptr [rbp - 0x20]
    r10 = v5232;

    // 0x1810ac544: add rcx, rsi
    rcx = v5820;

    // 0x1810ac54e: mov rcx, rdx
    rcx = v5736;

    // 0x1810ac551: mov r8, qword ptr [rbp - 0x18]
    r8 = v3746;

    // 0x1810ac588: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2863;

    // 0x1810ac58f: mov r9, qword ptr [rbp - 0x70]
    r9 = v3833;

    // 0x1810ac5a0: or rdx, r10
    rdx = v5938;

    // 0x1810ac5a3: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3525;

    // 0x1810ac5aa: mov r8, qword ptr [rbp - 0x28]
    r8 = v4783;

    // 0x1810ac5ae: sub rdi, r8
    rdi = v5947;

    // 0x1810ac5b1: imul rdx, rdi
    rdx = v5951;

    // 0x1810ac5b5: add rdx, r8
    rdx = v5959;

    // 0x1810ac5cc: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3175;

    // 0x1810ac5d3: xor r10, rdx
    r10 = t94;

    // 0x1810ac5e0: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3561;

    // 0x1810ac60b: add r9, r10
    r9 = v5994;

    // 0x1810ac60e: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2849;

    // 0x1810ac615: sub r8, r10
    r8 = t95;

    // 0x1810ac626: add r10, r8
    r10 = v6035;

    // 0x1810ac629: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3190;

    // 0x1810ac630: mov r13, qword ptr [rbp - 0x78]
    r13 = v3447;

    // 0x1810ac644: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3691;

    // 0x1810ac656: add r11, rdi
    r11 = v6085;

    // 0x1810ac65d: or rbx, qword ptr [rbp - 8]
    rbx = v4400;

    // 0x1810ac661: mov r8, qword ptr [rbp - 0x30]
    r8 = v5219;

    // 0x1810ac665: or rbx, r8
    rbx = v6106;

    // 0x1810ac668: or rbx, r12
    rbx = v5796;

    // 0x1810ac66f: add r10, r9
    r10 = v6025;

    // 0x1810ac679: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3538;

    // 0x1810ac680: mov rax, qword ptr [rbp - 0x18]
    rax = v5875;

    // 0x1810ac6a5: add r10, r9
    r10 = v6173;

    // 0x1810ac6a8: mov r9, rcx
    r9 = v5853;

    // 0x1810ac6b5: sub r14, rdx
    r14 = v6202;

    // 0x1810ac6c5: add rdx, r15
    rdx = v6061;

    // 0x1810ac6d9: mov r10, r8
    r10 = v6106;

    // 0x1810ac6dc: add rcx, rax
    rcx = v6238;

    // 0x1810ac6e6: mov r8, r9
    r8 = v6189;

    // 0x1810ac6f3: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3486;

    // 0x1810ac702: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4862;

    // 0x1810ac709: add rcx, r9
    rcx = t96;

    // 0x1810ac70c: sub rcx, rax
    rcx = v6291;

    // 0x1810ac70f: mov rdx, rcx
    rdx = v6299;

    // 0x1810ac71c: add rcx, rdx
    rcx = t97;

    // 0x1810ac727: add rax, r13
    rax = v6059;

    // 0x1810ac737: add rdx, rcx
    rdx = v6333;

    // 0x1810ac741: sub rdi, r11
    rdi = v6011;

    // 0x1810ac74e: add rax, rdi
    rax = v6368;

    // 0x1810ac755: sub rdi, rax
    rdi = v6360;

    // 0x1810ac762: add rcx, rdi
    rcx = v6390;

    // 0x1810ac76a: sub rdi, rcx
    rdi = v6382;

    // 0x1810ac777: add rdx, rdi
    rdx = v6412;

    // 0x1810ac77e: add rsi, r9
    rsi = v6275;

    // 0x1810ac781: add rsi, r11
    rsi = v6426;

    // 0x1810ac784: add rsi, rax
    rsi = v6434;

    // 0x1810ac787: add rsi, rcx
    rsi = v6442;

    // 0x1810ac78a: add rsi, rdx
    rsi = v6450;

    // 0x1810ac79e: mov r12, r8
    r12 = v6271;

    // 0x1810ac7a8: pop rbp
    rbp = v2057;

    // 0x1803b9d67: mov rsp, r12
    rsp = v6484;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5267;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5579;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5834;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5963;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v6126;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6181;

    // 0x180390143: pop rax
    rax = v6566;

    // 0x18039025e: pop rbx
    rbx = v6546;

    // 0x18039025f: pop rax
    rax = v6644;

    // 0x1803901b4: pop rax
    rax = v6771;

    // 0x180ffa7c6: mov rax, qword ptr [r12]
    rax = v7198;

    // 0x180a7c908: mov rbp, rsp
    rbp = v7304;

    // 0x180a7c912: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v6538;

    // 0x180a7c921: mov rax, qword ptr [r12 + 0x198]
    rax = v7250;

    // 0x180a7c929: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v7265;

    // 0x180a7c933: mov rsi, rax
    rsi = v7339;

    // 0x180a7c948: sub rdx, r8
    rdx = t98;

    // 0x180a7c94f: mov r9, rdx
    r9 = v7380;

    // 0x180a7c956: mov rdx, rax
    rdx = v7363;

    // 0x180a7c983: mov r11, rcx
    r11 = v7432;

    // 0x180a7c986: mov r10, rcx
    r10 = v7432;

    // 0x180a7c98c: sub r11, r9
    r11 = v7438;

    // 0x180a7c98f: imul r11, rax
    r11 = v7446;

    // 0x180a7c9ba: mov rcx, rsi
    rcx = v7345;

    // 0x180a7c9e3: mov r15, rdi
    r15 = v7572;

    // 0x180a7c9e6: mov r8, qword ptr [r12 + 0xf8]
    r8 = v6548;

    // 0x180a7c9f8: mov r9, r8
    r9 = v7582;

    // 0x180a7ca02: mov rcx, r9
    rcx = v7595;

    // 0x180a7ca09: mov rdi, r9
    rdi = v7595;

    // 0x180a7ca1d: mov r11, r8
    r11 = v7582;

    // 0x180a7ca20: mov rbx, r8
    rbx = v7582;

    // 0x180a7ca2a: mov rcx, r11
    rcx = v7637;

    // 0x180a7ca31: mov r8, r11
    r8 = v7637;

    // 0x180a7ca72: add r9, r12
    r9 = v7720;

    // 0x180a7ca81: imul r9, rcx
    r9 = v7722;

    // 0x180a7ca9c: mov r10, rbx
    r10 = v7628;

    // 0x180a7caa6: mov rcx, r10
    rcx = v7791;

    // 0x180a7caad: mov r11, r10
    r11 = v7791;

    // 0x180a7cac7: mov rsi, rcx
    rsi = v7830;

    // 0x180a7cae1: mov r11, rcx
    r11 = v7860;

    // 0x180a7caf5: mov r9, rbx
    r9 = v7628;

    // 0x180a7caf8: mov r13, rbx
    r13 = v7628;

    // 0x180a7cb09: mov rcx, r9
    rcx = v7904;

    // 0x180a7cb10: mov r10, r9
    r10 = v7904;

    // 0x180a7cb55: mov rcx, r11
    rcx = v7867;

    // 0x180a7cb68: mov r9, r13
    r9 = v7884;

    // 0x180a7cb72: mov rcx, r9
    rcx = v8025;

    // 0x180a7cb79: mov r11, r9
    r11 = v8025;

    // 0x180a7cbb7: mov r9, rsi
    r9 = v7838;

    // 0x180a7cbcf: mov r10, qword ptr [rbp - 0x30]
    r10 = v7341;

    // 0x180a7cbd9: mov r15, qword ptr [rbp - 0x50]
    r15 = v7194;

    // 0x180a7cbdd: mov rcx, qword ptr [r15 + 0xa0]
    rcx = v6534;

    // 0x180a7cbee: mov rdi, rcx
    rdi = v8156;

    // 0x180a7cbf1: mov rsi, rcx
    rsi = v8156;

    // 0x180a7cbf4: xor rdi, r11
    rdi = t99;

    // 0x180a7cbf7: imul rdi, r11
    rdi = t100;

    // 0x180a7cbfb: mov rcx, rdi
    rcx = v8171;

    // 0x180a7cbfe: shr rcx, 0x3c
    rcx = t101;

    // 0x180a7cc02: mov r8, rdi
    r8 = v8171;

    // 0x180a7cc05: shr r8, 0x20
    r8 = t102;

    // 0x180a7cc09: shr r8, cl
    r8 = t103;

    // 0x180a7cc0c: xor r8, rdi
    r8 = t104;

    // 0x180a7cc19: mov r14, rsi
    r14 = v8162;

    // 0x180a7cc1c: xor r14, rbx
    r14 = t105;

    // 0x180a7cc1f: imul r14, rbx
    r14 = t106;

    // 0x180a7cc23: mov rcx, r14
    rcx = v8218;

    // 0x180a7cc26: shr rcx, 0x3c
    rcx = t107;

    // 0x180a7cc2a: mov rdi, r14
    rdi = v8218;

    // 0x180a7cc2d: shr rdi, 0x20
    rdi = t108;

    // 0x180a7cc31: shr rdi, cl
    rdi = t109;

    // 0x180a7cc34: imul r8, r11
    r8 = t110;

    // 0x180a7cc38: xor rdi, r14
    rdi = t111;

    // 0x180a7cc3b: imul rdi, rbx
    rdi = t112;

    // 0x180a7cc3f: xor r8, rdi
    r8 = t113;

    // 0x180a7cc4c: mov rbx, rsi
    rbx = v8162;

    // 0x180a7cc4f: xor rbx, r11
    rbx = t114;

    // 0x180a7cc52: imul rbx, r11
    rbx = t115;

    // 0x180a7cc56: mov rcx, rbx
    rcx = v8280;

    // 0x180a7cc59: shr rcx, 0x3c
    rcx = t116;

    // 0x180a7cc5d: mov r14, rbx
    r14 = v8280;

    // 0x180a7cc60: shr r14, 0x20
    r14 = t117;

    // 0x180a7cc64: shr r14, cl
    r14 = t118;

    // 0x180a7cc71: xor rcx, r8
    rcx = t119;

    // 0x180a7cc74: xor r14, rbx
    r14 = t120;

    // 0x180a7cc77: imul r14, r11
    r14 = t121;

    // 0x180a7cc7b: xor r14, rdi
    r14 = t122;

    // 0x180a7cc88: xor r8, r14
    r8 = t123;

    // 0x180a7cc90: sub r12, r9
    r12 = v7772;

    // 0x180a7cca7: imul r9, rdx
    r9 = v8364;

    // 0x180a7ccab: mov r13, r9
    r13 = v8385;

    // 0x180a7ccae: or r8, rcx
    r8 = t124;

    // 0x180a7ccb1: sete bl
    rbx = t125;

    // 0x180a7ccbe: mov r11, rsi
    r11 = v8162;

    // 0x180a7ccc8: xor r11, r8
    r11 = t126;

    // 0x180a7cccb: imul r11, r8
    r11 = t127;

    // 0x180a7cccf: mov rcx, r11
    rcx = v8422;

    // 0x180a7ccd2: shr rcx, 0x3c
    rcx = t128;

    // 0x180a7ccd6: mov r14, r11
    r14 = v8422;

    // 0x180a7ccd9: shr r14, 0x20
    r14 = t129;

    // 0x180a7ccdd: shr r14, cl
    r14 = t130;

    // 0x180a7cce0: xor r14, r11
    r14 = t131;

    // 0x180a7cce3: imul r14, r8
    r14 = t132;

    // 0x180a7cce7: and bl, al
    rbx = t133;

    // 0x180a7cce9: xor r14, rdi
    r14 = t134;

    // 0x180a7ccfe: sete cl
    rcx = t135;

    // 0x180a7cd01: movzx eax, bl
    rax = t136;

    // 0x180a7cd04: and ecx, eax
    rcx = t137;

    // 0x180a7cd06: mov rdx, rcx
    rdx = v8495;

    // 0x180a7cd17: mov r8, rsi
    r8 = v8162;

    // 0x180a7cd1a: xor r8, rax
    r8 = t138;

    // 0x180a7cd1d: imul r8, rax
    r8 = t139;

    // 0x180a7cd21: mov rcx, r8
    rcx = v8526;

    // 0x180a7cd24: shr rcx, 0x3c
    rcx = t140;

    // 0x180a7cd28: mov r9, r8
    r9 = v8526;

    // 0x180a7cd2b: shr r9, 0x20
    r9 = t141;

    // 0x180a7cd2f: shr r9, cl
    r9 = t142;

    // 0x180a7cd32: xor r9, r8
    r9 = t143;

    // 0x180a7cd35: imul r9, rax
    r9 = t144;

    // 0x180a7cd39: xor r9, rdi
    r9 = t145;

    // 0x180a7cd43: lea rax, [r12 + r9]
    rax = t146;

    // 0x180a7cd4b: sub rax, r13
    rax = t147;

    // 0x180a7cd58: add rcx, rax
    rcx = t148;

    // 0x180a7cd5b: imul rcx, rdx
    rcx = t149;

    // 0x180a7cd63: lea rax, [rcx + r13]
    rax = t150;

    // 0x180a7cd6e: mov r11, r12
    r11 = v8354;

    // 0x180a7cd71: sub r11, rax
    r11 = t151;

    // 0x180a7cd74: mov r8, r15
    r8 = v8154;

    // 0x180a7cd77: mov rax, qword ptr [r15 + 0x170]
    rax = v6932;

    // 0x180a7cd88: mov r14, rax
    r14 = v8655;

    // 0x180a7cd8b: xor r14, rbx
    r14 = t152;

    // 0x180a7cd8e: imul r14, rbx
    r14 = t153;

    // 0x180a7cd92: mov rcx, r14
    rcx = v8668;

    // 0x180a7cd95: shr rcx, 0x3c
    rcx = t154;

    // 0x180a7cd99: mov rsi, r14
    rsi = v8668;

    // 0x180a7cd9c: shr rsi, 0x20
    rsi = t155;

    // 0x180a7cda0: shr rsi, cl
    rsi = t156;

    // 0x180a7cdad: add r13, r11
    r13 = t157;

    // 0x180a7cdb0: xor rsi, r14
    rsi = t158;

    // 0x180a7cdb3: imul rsi, rbx
    rsi = t159;

    // 0x180a7cdc1: mov r14, rax
    r14 = v8655;

    // 0x180a7cdc4: xor r14, rbx
    r14 = t160;

    // 0x180a7cdc7: imul r14, rbx
    r14 = t161;

    // 0x180a7cdcb: mov rcx, r14
    rcx = v8729;

    // 0x180a7cdce: shr rcx, 0x3c
    rcx = t162;

    // 0x180a7cdd2: mov r11, r14
    r11 = v8729;

    // 0x180a7cdd5: shr r11, 0x20
    r11 = t163;

    // 0x180a7cdd9: shr r11, cl
    r11 = t164;

    // 0x180a7cddc: xor r11, r14
    r11 = t165;

    // 0x180a7cddf: imul r11, rbx
    r11 = t166;

    // 0x180a7cde3: xor r11, rsi
    r11 = t167;

    // 0x180a7cdf0: mov r14, rax
    r14 = v8655;

    // 0x180a7cdf3: mov rdx, rax
    rdx = v8655;

    // 0x180a7cdf6: xor r14, rbx
    r14 = t168;

    // 0x180a7cdf9: imul r14, rbx
    r14 = t169;

    // 0x180a7cdfd: mov rcx, r14
    rcx = v8789;

    // 0x180a7ce00: shr rcx, 0x3c
    rcx = t170;

    // 0x180a7ce04: mov r15, r14
    r15 = v8789;

    // 0x180a7ce07: shr r15, 0x20
    r15 = t171;

    // 0x180a7ce0b: shr r15, cl
    r15 = t172;

    // 0x180a7ce18: xor rcx, r11
    rcx = t173;

    // 0x180a7ce1b: xor r15, r14
    r15 = t174;

    // 0x180a7ce1e: imul r15, rbx
    r15 = t175;

    // 0x180a7ce22: xor r15, rsi
    r15 = t176;

    // 0x180a7ce2f: xor r11, r15
    r11 = t177;

    // 0x180a7ce35: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7497;

    // 0x180a7ce47: or r11, rcx
    r11 = t178;

    // 0x180a7ce4a: sete bl
    rbx = t179;

    // 0x180a7ce57: mov r14, rdx
    r14 = v8780;

    // 0x180a7ce5a: mov r10, rdx
    r10 = v8780;

    // 0x180a7ce64: xor r14, r11
    r14 = t180;

    // 0x180a7ce67: imul r14, r11
    r14 = t181;

    // 0x180a7ce6b: mov rcx, r14
    rcx = v8915;

    // 0x180a7ce6e: shr rcx, 0x3c
    rcx = t182;

    // 0x180a7ce72: mov r15, r14
    r15 = v8915;

    // 0x180a7ce75: shr r15, 0x20
    r15 = t183;

    // 0x180a7ce79: shr r15, cl
    r15 = t184;

    // 0x180a7ce7f: xor r15, r14
    r15 = t185;

    // 0x180a7ce82: imul r15, r11
    r15 = t186;

    // 0x180a7ce86: xor r15, rsi
    r15 = t187;

    // 0x180a7ce9f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7380;

    // 0x180a7cea3: lea rcx, [rcx + rax]
    rcx = v8986;

    // 0x180a7cea7: mov r11, qword ptr [r8]
    r11 = v7231;

    // 0x180a7ceb1: mov rdx, qword ptr [r8 + 8]
    rdx = v6512;

    // 0x180a7cebc: mov r14, qword ptr [r8 + 0x38]
    r14 = v6518;

    // 0x180a7cec0: mov rdx, qword ptr [r8 + 0x50]
    rdx = v6755;

    // 0x180a7cec8: mov r9, qword ptr [r8 + 0x78]
    r9 = v6578;

    // 0x180a7cecc: mov r15, qword ptr [r8 + 0x80]
    r15 = v6528;

    // 0x180a7ced3: mov rdx, qword ptr [r8 + 0xf0]
    rdx = v6768;

    // 0x180a7cee1: mov rax, qword ptr [r8 + 0x120]
    rax = v6554;

    // 0x180a7ceef: mov rax, qword ptr [rbp - 0x18]
    rax = v7454;

    // 0x180a7cf05: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7971;

    // 0x180a7cf10: sete dil
    rdi = t188;

    // 0x180a7cf1e: xor r10, r8
    r10 = t189;

    // 0x180a7cf21: imul r10, r8
    r10 = t190;

    // 0x180a7cf25: mov rcx, r10
    rcx = v9106;

    // 0x180a7cf28: shr rcx, 0x3c
    rcx = t191;

    // 0x180a7cf2c: mov rdx, r10
    rdx = v9106;

    // 0x180a7cf2f: shr rdx, 0x20
    rdx = t192;

    // 0x180a7cf33: shr rdx, cl
    rdx = t193;

    // 0x180a7cf3b: xor rdx, r10
    rdx = t194;

    // 0x180a7cf3e: imul rdx, r8
    rdx = t195;

    // 0x180a7cf42: xor rdx, rsi
    rdx = t196;

    // 0x180a7cf49: add r12, rdx
    r12 = t197;

    // 0x180a7cf4c: sub r12, qword ptr [rbp - 0x78]
    r12 = t198;

    // 0x180a7cf50: sub r12, qword ptr [rbp - 0x80]
    r12 = t199;

    // 0x180a7cf54: sub r12, r13
    r12 = v9189;

    // 0x180a7cf61: add rax, r12
    rax = t200;

    // 0x180a7cf64: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7988;

    // 0x180a7cf6b: add rcx, r11
    rcx = v8992;

    // 0x180a7cf75: add rcx, qword ptr [rbp - 0xa0]
    rcx = v9225;

    // 0x180a7cf7c: add rcx, qword ptr [rbp - 0x88]
    rcx = t201;

    // 0x180a7cf83: add rcx, r13
    rcx = v9241;

    // 0x180a7cf86: mov rdx, rcx
    rdx = v9249;

    // 0x180a7cf93: add rcx, rdx
    rcx = t202;

    // 0x180a7cf96: mov rsi, rdi
    rsi = v9137;

    // 0x180a7cfa1: add rcx, rax
    rcx = v9261;

    // 0x180a7cfa8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8495;

    // 0x180a7cfac: mov rax, qword ptr [rbp - 0x48]
    rax = v8372;

    // 0x180a7cfb0: or rdx, rax
    rdx = t203;

    // 0x180a7cfb7: imul rdx, r14
    rdx = t204;

    // 0x180a7cfc5: imul rdi, rdx
    rdi = t205;

    // 0x180a7cfd3: imul r8, rdx
    r8 = t206;

    // 0x180a7cfd7: add rdi, r14
    rdi = t207;

    // 0x180a7cfe4: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7341;

    // 0x180a7cfeb: sub rdx, r14
    rdx = t208;

    // 0x180a7cff8: add rcx, rdx
    rcx = t209;

    // 0x180a7cffb: add rcx, r8
    rcx = t210;

    // 0x180a7cffe: mov rdx, rsi
    rdx = v9269;

    // 0x180a7d001: mov r13, qword ptr [rbp - 0x68]
    r13 = v8865;

    // 0x180a7d005: or rdx, r13
    rdx = v9390;

    // 0x180a7d00c: add rcx, rdi
    rcx = v9343;

    // 0x180a7d00f: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8105;

    // 0x180a7d016: or rdx, qword ptr [rbp - 0xf0]
    rdx = v7732;

    // 0x180a7d01d: mov r10, qword ptr [rbp - 0x110]
    r10 = v7326;

    // 0x180a7d024: sub r10, r9
    r10 = t211;

    // 0x180a7d027: mov r12, qword ptr [rbp - 0x58]
    r12 = v7397;

    // 0x180a7d02f: add r9, r10
    r9 = v9033;

    // 0x180a7d032: mov r11, qword ptr [rbp - 0xe0]
    r11 = v7628;

    // 0x180a7d03c: imul r11, rdx
    r11 = v9446;

    // 0x180a7d040: mov r14, rdx
    r14 = v9413;

    // 0x180a7d06d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9082;

    // 0x180a7d07f: add r10, r11
    r10 = v9454;

    // 0x180a7d088: imul r8, rax
    r8 = v9487;

    // 0x180a7d098: mov r8, r10
    r8 = v9557;

    // 0x180a7d09e: imul r8, qword ptr [rbp - 0x38]
    r8 = t212;

    // 0x180a7d0a3: add rsi, r8
    rsi = t213;

    // 0x180a7d0a6: sub rdx, r8
    rdx = t214;

    // 0x180a7d0a9: sub rdi, r8
    rdi = t215;

    // 0x180a7d0b0: mov rbx, r13
    rbx = v9390;

    // 0x180a7d0b3: add rsi, rdx
    rsi = v9595;

    // 0x180a7d0b6: sub rdi, rdx
    rdi = v9611;

    // 0x180a7d0b9: mov r13, qword ptr [rbp - 0x60]
    r13 = v9137;

    // 0x180a7d0c1: add rdi, rsi
    rdi = v9625;

    // 0x180a7d0c4: mov rax, qword ptr [rbp - 0x90]
    rax = v9037;

    // 0x180a7d0cb: sub rax, r15
    rax = t216;

    // 0x180a7d0d2: add r15, rax
    r15 = v9035;

    // 0x180a7d0d5: mov rdx, rax
    rdx = v9665;

    // 0x180a7d0d8: mov rax, qword ptr [rbp - 0xc0]
    rax = v8162;

    // 0x180a7d0df: sub rax, r15
    rax = t217;

    // 0x180a7d0e2: imul rax, r14
    rax = v9681;

    // 0x180a7d0e6: mov r12, r14
    r12 = v9458;

    // 0x180a7d0e9: add r15, rax
    r15 = t218;

    // 0x180a7d0ec: add rax, rdx
    rax = v9689;

    // 0x180a7d0f9: mov r9, qword ptr [rbp - 0x98]
    r9 = v9005;

    // 0x180a7d100: mov rsi, r9
    rsi = v9713;

    // 0x180a7d103: and rsi, r8
    rsi = t219;

    // 0x180a7d106: add rsi, rsi
    rsi = t220;

    // 0x180a7d109: lea rdx, [r9 + r8]
    rdx = t221;

    // 0x180a7d10d: mov r11, rdx
    r11 = v9732;

    // 0x180a7d110: sub rdx, rsi
    rdx = t222;

    // 0x180a7d11d: and r11, rsi
    r11 = t223;

    // 0x180a7d120: and rdx, rsi
    rdx = t224;

    // 0x180a7d123: neg rax
    rax = t225;

    // 0x180a7d126: imul rax, qword ptr [rbp - 0x10]
    rax = t226;

    // 0x180a7d12b: mov rsi, r9
    rsi = v9713;

    // 0x180a7d12e: mov r10, r9
    r10 = v9713;

    // 0x180a7d131: shr r10, 0x24
    r10 = t227;

    // 0x180a7d135: shr rsi, 0x23
    rsi = t228;

    // 0x180a7d139: and esi, 0x9ca044c
    rsi = t229;

    // 0x180a7d13f: mov r9, rsi
    r9 = v9791;

    // 0x180a7d147: seta sil
    rsi = t230;

    // 0x180a7d14b: or esi, r9d
    rsi = t231;

    // 0x180a7d151: adc r10d, 0
    r10 = t232;

    // 0x180a7d155: sub r10d, esi
    r10 = t233;

    // 0x180a7d158: add r10d, 0xce50226
    r10 = t234;

    // 0x180a7d15f: shl r10, 0x24
    r10 = t235;

    // 0x180a7d163: or r10, rdx
    r10 = t236;

    // 0x180a7d170: imul r8, r10
    r8 = t237;

    // 0x180a7d174: sub r10, r15
    r10 = t238;

    // 0x180a7d177: sub r8, r15
    r8 = t239;

    // 0x180a7d17a: lea rdx, [r15 + rax]
    rdx = t240;

    // 0x180a7d17e: sub r10, rax
    r10 = t241;

    // 0x180a7d181: sub r8, rax
    r8 = t242;

    // 0x180a7d184: mov r11, rbx
    r11 = v9623;

    // 0x180a7d18b: add rdx, r10
    rdx = v9896;

    // 0x180a7d18e: sub r8, r10
    r8 = v9906;

    // 0x180a7d195: add r8, rdx
    r8 = v9920;

    // 0x180a7d198: mov rax, qword ptr [rbp - 0x100]
    rax = v8081;

    // 0x180a7d1a6: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7341;

    // 0x180a7d1ae: mov r9, qword ptr [rbp - 0xa8]
    r9 = v8780;

    // 0x180a7d1b5: mov edx, r9d
    rdx = t243;

    // 0x180a7d1b8: mov r15, qword ptr [rbp - 0xb0]
    r15 = v9050;

    // 0x180a7d1bf: sub r15, rdx
    r15 = t244;

    // 0x180a7d1d0: mov r14, qword ptr [rbp - 0x50]
    r14 = v7194;

    // 0x180a7d1d4: mov rax, qword ptr [rbp - 0x18]
    rax = v9286;

    // 0x180a7d1ea: setne sil
    rsi = t245;

    // 0x180a7d1f8: imul rdi, r9
    rdi = t246;

    // 0x180a7d1fc: mov rax, qword ptr [rbp - 0xb8]
    rax = v9065;

    // 0x180a7d203: sub r9, rax
    r9 = v9963;

    // 0x180a7d218: imul r8, r9
    r8 = v10052;

    // 0x180a7d21c: add r8, rax
    r8 = v10080;

    // 0x180a7d21f: or sil, r10b
    rsi = t245;

    // 0x180a7d222: and sil, bl
    rsi = t247;

    // 0x180a7d225: sub rdi, r8
    rdi = t248;

    // 0x180a7d228: mov rax, qword ptr [rbp - 0x10]
    rax = v9309;

    // 0x180a7d22c: imul rdi, rax
    rdi = t249;

    // 0x180a7d230: or rax, r11
    rax = v10114;

    // 0x180a7d237: or rsi, r13
    rsi = v9641;

    // 0x180a7d23a: or rsi, rax
    rsi = v10120;

    // 0x180a7d23d: imul rsi, r15
    rsi = t250;

    // 0x180a7d241: add rsi, rdx
    rsi = t251;

    // 0x180a7d255: mov rdx, qword ptr [rbp - 0x120]
    rdx = v7345;

    // 0x180a7d260: sub rdx, r8
    rdx = t252;

    // 0x180a7d263: sub rax, r8
    rax = t253;

    // 0x180a7d266: lea rsi, [r8 + rdi]
    rsi = t254;

    // 0x180a7d26a: sub rdx, rdi
    rdx = t255;

    // 0x180a7d26d: sub rax, rdi
    rax = t256;

    // 0x180a7d274: add rsi, rdx
    rsi = v10190;

    // 0x180a7d277: sub rax, rdx
    rax = v10200;

    // 0x180a7d27e: add rax, rsi
    rax = v10212;

    // 0x180a7d292: mov rbx, qword ptr [rbp - 0x28]
    rbx = v9020;

    // 0x180a7d299: mov r9, qword ptr [rbp - 0x48]
    r9 = v8372;

    // 0x180a7d29d: imul rax, r9
    rax = v10255;

    // 0x180a7d2a1: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v8566;

    // 0x180a7d2a8: sub rcx, rax
    rcx = t257;

    // 0x180a7d2b5: add rdx, rcx
    rdx = t258;

    // 0x180a7d2b8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8495;

    // 0x180a7d2bc: imul rdx, rcx
    rdx = t259;

    // 0x180a7d2c0: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v8992;

    // 0x180a7d2ca: add rax, rdx
    rax = t260;

    // 0x180a7d2d7: sub rdx, rax
    rdx = t261;

    // 0x180a7d2e4: add rsi, rax
    rsi = t262;

    // 0x180a7d2eb: add rsi, rdx
    rsi = v10325;

    // 0x180a7d302: add rax, qword ptr [rbp - 0x20]
    rax = t263;

    // 0x180a7d31f: mov rax, qword ptr [rbp - 0x58]
    rax = v7397;

    // 0x180a7d33f: add rax, rdi
    rax = v10409;

    // 0x180a7d342: imul rax, r12
    rax = v10411;

    // 0x180a7d356: imul rdx, r9
    rdx = v10433;

    // 0x180a7d35d: mov rsi, rcx
    rsi = v10289;

    // 0x180a7d360: imul rsi, rdi
    rsi = t264;

    // 0x180a7d364: sub rdi, rsi
    rdi = t265;

    // 0x180a7d367: mov r10, rsi
    r10 = v10455;

    // 0x180a7d374: add rsi, rdi
    rsi = t266;

    // 0x180a7d377: imul rsi, r11
    rsi = 0x0;

    // 0x180a7d37b: sub rdi, rsi
    rdi = v10459;

    // 0x180a7d37e: mov r9, rdi
    r9 = v10483;

    // 0x180a7d38b: add rdi, r9
    rdi = t267;

    // 0x180a7d38e: imul rdi, r13
    rdi = 0x0;

    // 0x180a7d392: add r8, rbx
    r8 = v10253;

    // 0x180a7d39b: add r8, r10
    r8 = t268;

    // 0x180a7d39e: add r8, rsi
    r8 = v10531;

    // 0x180a7d3a1: add r8, rdi
    r8 = v10539;

    // 0x180a7d3ae: add rax, r8
    rax = t269;

    // 0x180a7d3b1: add rax, qword ptr [rbp - 0x18]
    rax = t270;

    // 0x180a7d3b5: mov r12, r14
    r12 = v9994;

    // 0x180a7d3bf: pop rbp
    rbp = v6568;
    rsp = 0x7fff001fee38;

    // 0x18040c01c: mov rbp, qword ptr [r12 + 0x198]
    rbp = v10337;

    // 0x18040c024: mov rax, qword ptr [r12 + 0x78]
    rax = v9647;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t271;
    *(uint8_t*)0x7fff001fee4e = t272;
    *(uint8_t*)0x7fff001fee4d = t273;
    *(uint8_t*)0x7fff001fee4c = t274;
    *(uint8_t*)0x7fff001fee4b = t275;
    *(uint8_t*)0x7fff001fee4a = t276;
    *(uint8_t*)0x7fff001fee49 = t277;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t278;
    *(uint8_t*)0x7fff001fee7e = t279;
    *(uint8_t*)0x7fff001fee7d = t280;
    *(uint8_t*)0x7fff001fee7c = t281;
    *(uint8_t*)0x7fff001fee7b = t282;
    *(uint8_t*)0x7fff001fee7a = t283;
    *(uint8_t*)0x7fff001fee79 = t284;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t285;
    *(uint8_t*)0x7fff001fee26 = t286;
    *(uint8_t*)0x7fff001fee25 = t287;
    *(uint8_t*)0x7fff001fee24 = t288;
    *(uint8_t*)0x7fff001fee23 = t289;
    *(uint8_t*)0x7fff001fee22 = t290;
    *(uint8_t*)0x7fff001fee21 = t291;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t292;
    *(uint8_t*)0x7fff001feebe = t293;
    *(uint8_t*)0x7fff001feebd = t294;
    *(uint8_t*)0x7fff001feebc = t295;
    *(uint8_t*)0x7fff001feebb = t296;
    *(uint8_t*)0x7fff001feeba = t297;
    *(uint8_t*)0x7fff001feeb9 = t298;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t299;
    *(uint8_t*)0x7fff001feec6 = t300;
    *(uint8_t*)0x7fff001feec5 = t301;
    *(uint8_t*)0x7fff001feec4 = t302;
    *(uint8_t*)0x7fff001feec3 = t303;
    *(uint8_t*)0x7fff001feec2 = t304;
    *(uint8_t*)0x7fff001feec1 = t305;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t306;
    *(uint8_t*)0x7fff001feee6 = t307;
    *(uint8_t*)0x7fff001feee5 = t308;
    *(uint8_t*)0x7fff001feee4 = t309;
    *(uint8_t*)0x7fff001feee3 = t310;
    *(uint8_t*)0x7fff001feee2 = t311;
    *(uint8_t*)0x7fff001feee1 = t312;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t313;
    *(uint8_t*)0x7fff001feefe = t314;
    *(uint8_t*)0x7fff001feefd = t315;
    *(uint8_t*)0x7fff001feefc = t316;
    *(uint8_t*)0x7fff001feefb = t317;
    *(uint8_t*)0x7fff001feefa = t318;
    *(uint8_t*)0x7fff001feef9 = t319;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t320;
    *(uint8_t*)0x7fff001fef0e = t321;
    *(uint8_t*)0x7fff001fef0d = t322;
    *(uint8_t*)0x7fff001fef0c = t323;
    *(uint8_t*)0x7fff001fef0b = t324;
    *(uint8_t*)0x7fff001fef0a = t325;
    *(uint8_t*)0x7fff001fef09 = t326;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t327;
    *(uint8_t*)0x7fff001fef36 = t328;
    *(uint8_t*)0x7fff001fef35 = t329;
    *(uint8_t*)0x7fff001fef34 = t330;
    *(uint8_t*)0x7fff001fef33 = t331;
    *(uint8_t*)0x7fff001fef32 = t332;
    *(uint8_t*)0x7fff001fef31 = t333;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t334;
    *(uint8_t*)0x7fff001fef66 = t335;
    *(uint8_t*)0x7fff001fef65 = t336;
    *(uint8_t*)0x7fff001fef64 = t337;
    *(uint8_t*)0x7fff001fef63 = t338;
    *(uint8_t*)0x7fff001fef62 = t339;
    *(uint8_t*)0x7fff001fef61 = t340;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t341;
    *(uint8_t*)0x7fff001fef7e = t342;
    *(uint8_t*)0x7fff001fef7d = t343;
    *(uint8_t*)0x7fff001fef7c = t344;
    *(uint8_t*)0x7fff001fef7b = t345;
    *(uint8_t*)0x7fff001fef7a = t346;
    *(uint8_t*)0x7fff001fef79 = t347;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t348;
    *(uint8_t*)0x7fff001fefbe = t349;
    *(uint8_t*)0x7fff001fefbd = t350;
    *(uint8_t*)0x7fff001fefbc = t351;
    *(uint8_t*)0x7fff001fefbb = t352;
    *(uint8_t*)0x7fff001fefba = t353;
    *(uint8_t*)0x7fff001fefb9 = t354;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803c2207: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18009dcb1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18009dcc2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810abb85: push rbp
    *(uint8_t*)0x7fff001fee37 = t348;
    *(uint8_t*)0x7fff001fee36 = t349;
    *(uint8_t*)0x7fff001fee35 = t350;
    *(uint8_t*)0x7fff001fee34 = t351;
    *(uint8_t*)0x7fff001fee33 = t352;
    *(uint8_t*)0x7fff001fee32 = t353;
    *(uint8_t*)0x7fff001fee31 = t354;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810abbba: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x714e8a00a8876fe8;

    // 0x1810abbcf: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf2fa17c6413c7e94;

    // 0x1810abbd6: mov dword ptr [rbp - 8], edi
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1810abbea: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf2fa17c6413c7e93;

    // 0x1810abbf5: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v2863;

    // 0x1810abc74: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3016;

    // 0x1810abcd9: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v2796;

    // 0x1810abce9: imul ecx, dword ptr [r15 + 0xf0]
    *(bytes<0>*)<sym> = t355;

    // 0x1810abcf1: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t356;
    *(uint8_t*)0x7fff001fed6e = t357;
    *(uint8_t*)0x7fff001fed6d = t358;
    *(uint8_t*)0x7fff001fed6c = t359;
    *(uint8_t*)0x7fff001fed6b = t360;
    *(uint8_t*)0x7fff001fed6a = t361;
    *(uint8_t*)0x7fff001fed69 = t362;
    *(uint64_t*)0x7fff001fed68 = v3175;

    // 0x1810abcfb: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v3190;

    // 0x1810abd28: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3245;

    // 0x1810abd6d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3332;

    // 0x1810abdb7: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf8af630dd8c40b95;

    // 0x1810abdba: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1810abdc1: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3447;

    // 0x1810abdc9: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t363;
    *(uint8_t*)0x7fff001fed96 = t364;
    *(uint8_t*)0x7fff001fed95 = t365;
    *(uint8_t*)0x7fff001fed94 = t366;
    *(uint8_t*)0x7fff001fed93 = t367;
    *(uint8_t*)0x7fff001fed92 = t368;
    *(uint8_t*)0x7fff001fed91 = t369;
    *(uint64_t*)0x7fff001fed90 = v3460;

    // 0x1810abdd4: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t370;
    *(uint8_t*)0x7fff001fed9e = t371;
    *(uint8_t*)0x7fff001fed9d = t372;
    *(uint8_t*)0x7fff001fed9c = t373;
    *(uint8_t*)0x7fff001fed9b = t374;
    *(uint8_t*)0x7fff001fed9a = t375;
    *(uint8_t*)0x7fff001fed99 = t376;
    *(uint64_t*)0x7fff001fed98 = v3473;

    // 0x1810abddf: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3486;

    // 0x1810abdea: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t377;
    *(uint8_t*)0x7fff001fedf6 = t378;
    *(uint8_t*)0x7fff001fedf5 = t379;
    *(uint8_t*)0x7fff001fedf4 = t380;
    *(uint8_t*)0x7fff001fedf3 = t381;
    *(uint8_t*)0x7fff001fedf2 = t382;
    *(uint8_t*)0x7fff001fedf1 = t383;
    *(uint64_t*)0x7fff001fedf0 = v3499;

    // 0x1810abdf5: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t384;
    *(uint8_t*)0x7fff001fed86 = t385;
    *(uint8_t*)0x7fff001fed85 = t386;
    *(uint8_t*)0x7fff001fed84 = t387;
    *(uint8_t*)0x7fff001fed83 = t388;
    *(uint8_t*)0x7fff001fed82 = t389;
    *(uint8_t*)0x7fff001fed81 = t390;
    *(uint64_t*)0x7fff001fed80 = v3512;

    // 0x1810abe03: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3525;

    // 0x1810abe11: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3538;

    // 0x1810abe39: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3561;

    // 0x1810abea6: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3691;

    // 0x1810abed0: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3746;

    // 0x1810abf15: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3833;

    // 0x1810abf60: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc6fcc8f8add3b580;

    // 0x1810abf67: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3944;

    // 0x1810abf9c: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4003;

    // 0x1810ac079: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v2849;

    // 0x1810ac0b1: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x46eb432ed84bc081;

    // 0x1810ac0e2: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4400;

    // 0x1810ac1d0: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4678;

    // 0x1810ac21a: cmp rbx, rax
    *(bytes<0>*)<sym> = t391;

    // 0x1810ac22f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4783;

    // 0x1810ac272: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t392;
    *(uint8_t*)0x7fff001feda6 = t393;
    *(uint8_t*)0x7fff001feda5 = t394;
    *(uint8_t*)0x7fff001feda4 = t395;
    *(uint8_t*)0x7fff001feda3 = t396;
    *(uint8_t*)0x7fff001feda2 = t397;
    *(uint8_t*)0x7fff001feda1 = t398;
    *(uint64_t*)0x7fff001feda0 = v4862;

    // 0x1810ac2ad: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v4809;

    // 0x1810ac2b7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4959;

    // 0x1810ac3aa: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5232;

    // 0x1810ac3b1: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v5219;

    // 0x1810ac401: add r15d, edi
    *(bytes<0>*)<sym> = t399;

    // 0x1810ac40f: and r9d, eax
    *(bytes<0>*)<sym> = t400;

    // 0x1810ac412: sub r15d, r9d
    *(bytes<0>*)<sym> = t401;

    // 0x1810ac42b: cmp rcx, r8
    *(bytes<0>*)<sym> = t402;

    // 0x1810ac432: mov qword ptr [r14], rax
    *(uint64_t*)0x7fff001fee40 = v5431;

    // 0x1810ac435: adc r15d, 0
    *(bytes<0>*)<sym> = t403;

    // 0x1810ac439: mov qword ptr [r14 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t404;
    *(uint8_t*)0x7fff001fee7e = t405;
    *(uint8_t*)0x7fff001fee7d = t406;
    *(uint8_t*)0x7fff001fee7c = t407;
    *(uint8_t*)0x7fff001fee7b = t408;
    *(uint8_t*)0x7fff001fee7a = t409;
    *(uint8_t*)0x7fff001fee79 = t410;
    *(uint64_t*)0x7fff001fee78 = v5267;

    // 0x1810ac446: cmp r14, rcx
    *(bytes<0>*)<sym> = t411;

    // 0x1810ac469: sub r8d, r9d
    *(bytes<0>*)<sym> = t412;

    // 0x1810ac4f1: or r8d, r10d
    *(bytes<0>*)<sym> = t413;

    // 0x1810ac4f4: cmp rdx, r14
    *(bytes<0>*)<sym> = t414;

    // 0x1810ac4f7: adc r15d, r10d
    *(bytes<0>*)<sym> = t415;

    // 0x1810ac4fa: sub r15d, r9d
    *(bytes<0>*)<sym> = t416;

    // 0x1810ac500: cmp rdx, rax
    *(bytes<0>*)<sym> = t417;

    // 0x1810ac503: sbb r15d, r8d
    *(bytes<0>*)<sym> = t418;

    // 0x1810ac50a: mov qword ptr [rdx + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t419;
    *(uint8_t*)0x7fff001feebe = t420;
    *(uint8_t*)0x7fff001feebd = t421;
    *(uint8_t*)0x7fff001feebc = t422;
    *(uint8_t*)0x7fff001feebb = t423;
    *(uint8_t*)0x7fff001feeba = t424;
    *(uint8_t*)0x7fff001feeb9 = t425;
    *(uint64_t*)0x7fff001feeb8 = v5579;

    // 0x1810ac547: mov qword ptr [rdx + 0x80], rcx
    *(uint64_t*)0x7fff001feec0 = v5834;

    // 0x1810ac573: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5875;

    // 0x1810ac5b8: mov qword ptr [rcx + 0xf8], rdx
    *(uint64_t*)0x7fff001fef38 = v5963;

    // 0x1810ac672: mov qword ptr [rcx + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t426;
    *(uint8_t*)0x7fff001fefb6 = t427;
    *(uint8_t*)0x7fff001fefb5 = t428;
    *(uint8_t*)0x7fff001fefb4 = t429;
    *(uint8_t*)0x7fff001fefb3 = t430;
    *(uint8_t*)0x7fff001fefb2 = t431;
    *(uint8_t*)0x7fff001fefb1 = t432;
    *(uint64_t*)0x7fff001fefb0 = v6126;

    // 0x1810ac6ab: mov qword ptr [rcx + 0x190], r10
    *(uint64_t*)0x7fff001fefd0 = v6181;

    // 0x1810ac6df: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6252;

    // 0x1810ac73a: mov qword ptr [r8 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v6341;

    // 0x1803b9d81: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x9d;
    *(uint64_t*)0x7fff001fee38 = 0x1803b9d86;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t433;
    *(uint8_t*)0x7fff001fee4e = t434;
    *(uint8_t*)0x7fff001fee4d = t435;
    *(uint8_t*)0x7fff001fee4c = t436;
    *(uint8_t*)0x7fff001fee4b = t437;
    *(uint8_t*)0x7fff001fee4a = t438;
    *(uint8_t*)0x7fff001fee49 = t439;
    *(uint64_t*)0x7fff001fee48 = v6512;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t440;
    *(uint8_t*)0x7fff001fee36 = t441;
    *(uint8_t*)0x7fff001fee35 = t442;
    *(uint8_t*)0x7fff001fee34 = t443;
    *(uint8_t*)0x7fff001fee33 = t444;
    *(uint8_t*)0x7fff001fee32 = t445;
    *(uint8_t*)0x7fff001fee31 = t446;
    *(uint64_t*)0x7fff001fee30 = v6566;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6630;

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
    *(uint8_t*)0x7fff001fee7f = t447;
    *(uint8_t*)0x7fff001fee7e = t448;
    *(uint8_t*)0x7fff001fee7d = t449;
    *(uint8_t*)0x7fff001fee7c = t450;
    *(uint8_t*)0x7fff001fee7b = t451;
    *(uint8_t*)0x7fff001fee7a = t452;
    *(uint8_t*)0x7fff001fee79 = t453;
    *(uint64_t*)0x7fff001fee78 = v6518;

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
    *(uint8_t*)0x7fff001fee2f = t454;
    *(uint8_t*)0x7fff001fee2e = t455;
    *(uint8_t*)0x7fff001fee2d = t456;
    *(uint8_t*)0x7fff001fee2c = t457;
    *(uint8_t*)0x7fff001fee2b = t458;
    *(uint8_t*)0x7fff001fee2a = t459;
    *(uint8_t*)0x7fff001fee29 = t460;
    *(uint64_t*)0x7fff001fee28 = v6644;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t461;
    *(uint8_t*)0x7fff001fee26 = t462;
    *(uint8_t*)0x7fff001fee25 = t463;
    *(uint8_t*)0x7fff001fee24 = t464;
    *(uint8_t*)0x7fff001fee23 = t465;
    *(uint8_t*)0x7fff001fee22 = t466;
    *(uint8_t*)0x7fff001fee21 = t467;
    *(uint64_t*)0x7fff001fee20 = v6546;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6755;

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
    *(uint64_t*)0x7fff001feeb8 = v6578;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v6528;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6579;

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
    *(uint8_t*)0x7fff001feee7 = t468;
    *(uint8_t*)0x7fff001feee6 = t469;
    *(uint8_t*)0x7fff001feee5 = t470;
    *(uint8_t*)0x7fff001feee4 = t471;
    *(uint8_t*)0x7fff001feee3 = t472;
    *(uint8_t*)0x7fff001feee2 = t473;
    *(uint8_t*)0x7fff001feee1 = t474;
    *(uint64_t*)0x7fff001feee0 = v6534;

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
    *(uint8_t*)0x7fff001feeff = t475;
    *(uint8_t*)0x7fff001feefe = t476;
    *(uint8_t*)0x7fff001feefd = t477;
    *(uint8_t*)0x7fff001feefc = t478;
    *(uint8_t*)0x7fff001feefb = t479;
    *(uint8_t*)0x7fff001feefa = t480;
    *(uint8_t*)0x7fff001feef9 = t481;
    *(uint64_t*)0x7fff001feef8 = v6538;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t482;
    *(uint8_t*)0x7fff001fee36 = t483;
    *(uint8_t*)0x7fff001fee35 = t484;
    *(uint8_t*)0x7fff001fee34 = t485;
    *(uint8_t*)0x7fff001fee33 = t486;
    *(uint8_t*)0x7fff001fee32 = t487;
    *(uint8_t*)0x7fff001fee31 = t488;
    *(uint64_t*)0x7fff001fee30 = v6771;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6919;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t489;
    *(uint8_t*)0x7fff001fef0e = t490;
    *(uint8_t*)0x7fff001fef0d = t491;
    *(uint8_t*)0x7fff001fef0c = t492;
    *(uint8_t*)0x7fff001fef0b = t493;
    *(uint8_t*)0x7fff001fef0a = t494;
    *(uint8_t*)0x7fff001fef09 = t495;
    *(uint64_t*)0x7fff001fef08 = v6540;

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
    *(uint8_t*)0x7fff001fef37 = t496;
    *(uint8_t*)0x7fff001fef36 = t497;
    *(uint8_t*)0x7fff001fef35 = t498;
    *(uint8_t*)0x7fff001fef34 = t499;
    *(uint8_t*)0x7fff001fef33 = t500;
    *(uint8_t*)0x7fff001fef32 = t501;
    *(uint8_t*)0x7fff001fef31 = t502;
    *(uint64_t*)0x7fff001fef30 = v6768;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6548;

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
    *(uint8_t*)0x7fff001fef67 = t503;
    *(uint8_t*)0x7fff001fef66 = t504;
    *(uint8_t*)0x7fff001fef65 = t505;
    *(uint8_t*)0x7fff001fef64 = t506;
    *(uint8_t*)0x7fff001fef63 = t507;
    *(uint8_t*)0x7fff001fef62 = t508;
    *(uint8_t*)0x7fff001fef61 = t509;
    *(uint64_t*)0x7fff001fef60 = v6554;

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
    *(uint8_t*)0x7fff001fef7f = t510;
    *(uint8_t*)0x7fff001fef7e = t511;
    *(uint8_t*)0x7fff001fef7d = t512;
    *(uint8_t*)0x7fff001fef7c = t513;
    *(uint8_t*)0x7fff001fef7b = t514;
    *(uint8_t*)0x7fff001fef7a = t515;
    *(uint8_t*)0x7fff001fef79 = t516;
    *(uint64_t*)0x7fff001fef78 = v6558;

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
    *(uint8_t*)0x7fff001fefb7 = t517;
    *(uint8_t*)0x7fff001fefb6 = t518;
    *(uint8_t*)0x7fff001fefb5 = t519;
    *(uint8_t*)0x7fff001fefb4 = t520;
    *(uint8_t*)0x7fff001fefb3 = t521;
    *(uint8_t*)0x7fff001fefb2 = t522;
    *(uint8_t*)0x7fff001fefb1 = t523;
    *(uint64_t*)0x7fff001fefb0 = v6932;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t524;
    *(uint8_t*)0x7fff001fefbe = t525;
    *(uint8_t*)0x7fff001fefbd = t526;
    *(uint8_t*)0x7fff001fefbc = t527;
    *(uint8_t*)0x7fff001fefbb = t528;
    *(uint8_t*)0x7fff001fefba = t529;
    *(uint8_t*)0x7fff001fefb9 = t530;
    *(uint64_t*)0x7fff001fefb8 = v6568;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0xff;
    *(uint8_t*)0x7fff001fefd6 = 0xff;
    *(uint8_t*)0x7fff001fefd5 = 0xff;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0xff;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xff;
    *(uint64_t*)0x7fff001fefd0 = v6572;

    // 0x1803b9d90: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7198;

    // 0x180ffa7d7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7231;

    // 0x180ffa7e5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7250;

    // 0x180ffa7fa: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7265;

    // 0x180a7c907: push rbp
    *(uint8_t*)0x7fff001fee37 = t524;
    *(uint8_t*)0x7fff001fee36 = t525;
    *(uint8_t*)0x7fff001fee35 = t526;
    *(uint8_t*)0x7fff001fee34 = t527;
    *(uint8_t*)0x7fff001fee33 = t528;
    *(uint8_t*)0x7fff001fee32 = t529;
    *(uint8_t*)0x7fff001fee31 = t530;
    *(uint64_t*)0x7fff001fee30 = v6568;

    // 0x180a7c91a: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t531;
    *(uint8_t*)0x7fff001fed26 = t532;
    *(uint8_t*)0x7fff001fed25 = t533;
    *(uint8_t*)0x7fff001fed24 = t534;
    *(uint8_t*)0x7fff001fed23 = t535;
    *(uint8_t*)0x7fff001fed22 = t536;
    *(uint8_t*)0x7fff001fed21 = t537;
    *(uint64_t*)0x7fff001fed20 = v7326;

    // 0x180a7c939: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x1;
    *(uint8_t*)0x7fff001fedf6 = 0xc0;
    *(uint8_t*)0x7fff001fedf5 = 0xf1;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x1c0f100;

    // 0x180a7c952: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7380;

    // 0x180a7c963: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2a06436c8b6ea435;

    // 0x180a7c966: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180a7c976: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2a06436c8b6ea436;

    // 0x180a7c993: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v7454;

    // 0x180a7c9a4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf56aca3b2e72f1ae;

    // 0x180a7c9a7: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0xb9;
    *(uint8_t*)0x7fff001fee06 = 0x54;
    *(uint8_t*)0x7fff001fee05 = 0x7e;
    *(uint8_t*)0x7fff001fee04 = 0x11;
    *(uint8_t*)0x7fff001fee03 = 0x7;
    *(uint8_t*)0x7fff001fee02 = 0x3a;
    *(uint8_t*)0x7fff001fee01 = 0x98;
    *(uint64_t*)0x7fff001fee00 = v7341;

    // 0x180a7c9af: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v7497;

    // 0x180a7c9b3: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x25;
    *(uint8_t*)0x7fff001fed16 = 0x3d;
    *(uint8_t*)0x7fff001fed15 = 0xfa;
    *(uint8_t*)0x7fff001fed14 = 0xc9;
    *(uint8_t*)0x7fff001fed13 = 0x70;
    *(uint8_t*)0x7fff001fed12 = 0x3c;
    *(uint8_t*)0x7fff001fed11 = 0x40;
    *(uint64_t*)0x7fff001fed10 = v7345;

    // 0x180a7c9d2: cmp rdi, 0x40
    *(bytes<0>*)<sym> = 0x9703c402b;

    // 0x180a7ca58: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v7194;

    // 0x180a7ca60: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7397;

    // 0x180a7ca7a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7732;

    // 0x180a7ca85: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x9;
    *(uint8_t*)0x7fff001fed4e = 0x25;
    *(uint8_t*)0x7fff001fed4d = 0x29;
    *(uint8_t*)0x7fff001fed4c = 0x97;
    *(uint8_t*)0x7fff001fed4b = 0x79;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0x59;
    *(uint64_t*)0x7fff001fed48 = v7750;

    // 0x180a7cae4: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x43;
    *(uint8_t*)0x7fff001fed1e = 0x4d;
    *(uint8_t*)0x7fff001fed1d = 0x51;
    *(uint8_t*)0x7fff001fed1c = 0x40;
    *(uint8_t*)0x7fff001fed1b = 0xa7;
    *(uint8_t*)0x7fff001fed1a = 0x38;
    *(uint8_t*)0x7fff001fed19 = 0x2c;
    *(uint64_t*)0x7fff001fed18 = v7860;

    // 0x180a7cafb: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v7628;

    // 0x180a7cb31: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x47;
    *(uint8_t*)0x7fff001fed2e = 0xf3;
    *(uint8_t*)0x7fff001fed2d = 0x44;
    *(uint8_t*)0x7fff001fed2c = 0xca;
    *(uint8_t*)0x7fff001fed2b = 0xba;
    *(uint8_t*)0x7fff001fed2a = 0x67;
    *(uint8_t*)0x7fff001fed29 = 0xb3;
    *(uint64_t*)0x7fff001fed28 = v7953;

    // 0x180a7cb3c: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v7971;

    // 0x180a7cb4e: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7988;

    // 0x180a7cb9c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xe5;
    *(uint8_t*)0x7fff001fed36 = 0xed;
    *(uint8_t*)0x7fff001fed35 = 0xbb;
    *(uint8_t*)0x7fff001fed34 = 0x6f;
    *(uint8_t*)0x7fff001fed33 = 0x4a;
    *(uint8_t*)0x7fff001fed32 = 0xb6;
    *(uint8_t*)0x7fff001fed31 = 0xc3;
    *(uint64_t*)0x7fff001fed30 = v8081;

    // 0x180a7cbb0: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8105;

    // 0x180a7cbbe: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8125;

    // 0x180a7cbd3: cmp r10, rax
    *(bytes<0>*)<sym> = 0x70d1c0ef22472a0;

    // 0x180a7cca3: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8372;

    // 0x180a7ccc1: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t538;
    *(uint8_t*)0x7fff001fed76 = t539;
    *(uint8_t*)0x7fff001fed75 = t540;
    *(uint8_t*)0x7fff001fed74 = t541;
    *(uint8_t*)0x7fff001fed73 = t542;
    *(uint8_t*)0x7fff001fed72 = t543;
    *(uint8_t*)0x7fff001fed71 = t544;
    *(uint64_t*)0x7fff001fed70 = v8162;

    // 0x180a7ccf6: cmp r14, rax
    *(bytes<0>*)<sym> = t545;

    // 0x180a7cd01: movzx eax, bl
    *(bytes<0>*)<sym> = t546;
    *(bytes<0>*)<sym> = t547;

    // 0x180a7cd04: and ecx, eax
    *(bytes<0>*)<sym> = t548;

    // 0x180a7cd09: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t549;
    *(uint8_t*)0x7fff001fedfe = t550;
    *(uint8_t*)0x7fff001fedfd = t551;
    *(uint8_t*)0x7fff001fedfc = t552;
    *(uint8_t*)0x7fff001fedfb = t553;
    *(uint8_t*)0x7fff001fedfa = t554;
    *(uint8_t*)0x7fff001fedf9 = t555;
    *(uint64_t*)0x7fff001fedf8 = v8495;

    // 0x180a7cd3c: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t556;
    *(uint8_t*)0x7fff001fed3e = t557;
    *(uint8_t*)0x7fff001fed3d = t558;
    *(uint8_t*)0x7fff001fed3c = t559;
    *(uint8_t*)0x7fff001fed3b = t560;
    *(uint8_t*)0x7fff001fed3a = t561;
    *(uint8_t*)0x7fff001fed39 = t562;
    *(uint64_t*)0x7fff001fed38 = v8566;

    // 0x180a7cd47: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0xec;
    *(uint8_t*)0x7fff001fedbe = 0xc8;
    *(uint8_t*)0x7fff001fedbd = 0xe2;
    *(uint8_t*)0x7fff001fedbc = 0x69;
    *(uint8_t*)0x7fff001fedbb = 0x8e;
    *(uint8_t*)0x7fff001fedba = 0xe9;
    *(uint8_t*)0x7fff001fedb9 = 0x2c;
    *(uint64_t*)0x7fff001fedb8 = v8389;

    // 0x180a7cd5f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t563;
    *(uint8_t*)0x7fff001fedb6 = t564;
    *(uint8_t*)0x7fff001fedb5 = t565;
    *(uint8_t*)0x7fff001fedb4 = t566;
    *(uint8_t*)0x7fff001fedb3 = t567;
    *(uint8_t*)0x7fff001fedb2 = t568;
    *(uint8_t*)0x7fff001fedb1 = t569;
    *(uint64_t*)0x7fff001fedb0 = v8615;

    // 0x180a7cd67: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t570;
    *(uint8_t*)0x7fff001fedae = t571;
    *(uint8_t*)0x7fff001fedad = t572;
    *(uint8_t*)0x7fff001fedac = t573;
    *(uint8_t*)0x7fff001fedab = t574;
    *(uint8_t*)0x7fff001fedaa = t575;
    *(uint8_t*)0x7fff001feda9 = t576;
    *(uint64_t*)0x7fff001feda8 = v8630;

    // 0x180a7ce3f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8865;

    // 0x180a7ce5d: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t577;
    *(uint8_t*)0x7fff001fed8e = t578;
    *(uint8_t*)0x7fff001fed8d = t579;
    *(uint8_t*)0x7fff001fed8c = t580;
    *(uint8_t*)0x7fff001fed8b = t581;
    *(uint8_t*)0x7fff001fed8a = t582;
    *(uint8_t*)0x7fff001fed89 = t583;
    *(uint64_t*)0x7fff001fed88 = v8780;

    // 0x180a7ce95: cmp r15, rcx
    *(bytes<0>*)<sym> = t584;

    // 0x180a7ceaa: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x62;
    *(uint8_t*)0x7fff001fed6e = 0xca;
    *(uint8_t*)0x7fff001fed6d = 0xaf;
    *(uint8_t*)0x7fff001fed6c = 0x91;
    *(uint8_t*)0x7fff001fed6b = 0x16;
    *(uint8_t*)0x7fff001fed6a = 0xf2;
    *(uint8_t*)0x7fff001fed69 = 0x9f;
    *(uint64_t*)0x7fff001fed68 = v8992;

    // 0x180a7ceb5: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t585;
    *(uint8_t*)0x7fff001fed9e = t586;
    *(uint8_t*)0x7fff001fed9d = t587;
    *(uint8_t*)0x7fff001fed9c = t588;
    *(uint8_t*)0x7fff001fed9b = t589;
    *(uint8_t*)0x7fff001fed9a = t590;
    *(uint8_t*)0x7fff001fed99 = t591;
    *(uint64_t*)0x7fff001fed98 = v9005;

    // 0x180a7cec4: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xb6;
    *(uint64_t*)0x7fff001fee08 = v9020;

    // 0x180a7ceda: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t592;
    *(uint8_t*)0x7fff001feda6 = t593;
    *(uint8_t*)0x7fff001feda5 = t594;
    *(uint8_t*)0x7fff001feda4 = t595;
    *(uint8_t*)0x7fff001feda3 = t596;
    *(uint8_t*)0x7fff001feda2 = t597;
    *(uint8_t*)0x7fff001feda1 = t598;
    *(uint64_t*)0x7fff001feda0 = v9037;

    // 0x180a7cee8: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t599;
    *(uint8_t*)0x7fff001fed86 = t600;
    *(uint8_t*)0x7fff001fed85 = t601;
    *(uint8_t*)0x7fff001fed84 = t602;
    *(uint8_t*)0x7fff001fed83 = t603;
    *(uint8_t*)0x7fff001fed82 = t604;
    *(uint8_t*)0x7fff001fed81 = t605;
    *(uint64_t*)0x7fff001fed80 = v9050;

    // 0x180a7cef7: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9065;

    // 0x180a7cf0c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9082;

    // 0x180a7cf45: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t606;
    *(uint8_t*)0x7fff001fee16 = t607;
    *(uint8_t*)0x7fff001fee15 = t608;
    *(uint8_t*)0x7fff001fee14 = t609;
    *(uint8_t*)0x7fff001fee13 = t610;
    *(uint8_t*)0x7fff001fee12 = t611;
    *(uint8_t*)0x7fff001fee11 = t612;
    *(uint64_t*)0x7fff001fee10 = v9155;

    // 0x180a7cf99: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9137;

    // 0x180a7cfa4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t613;
    *(uint8_t*)0x7fff001fee1e = t614;
    *(uint8_t*)0x7fff001fee1d = t615;
    *(uint8_t*)0x7fff001fee1c = t616;
    *(uint8_t*)0x7fff001fee1b = t617;
    *(uint8_t*)0x7fff001fee1a = t618;
    *(uint8_t*)0x7fff001fee19 = t619;
    *(uint64_t*)0x7fff001fee18 = v9286;

    // 0x180a7cfb3: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t620;
    *(uint8_t*)0x7fff001fee26 = t621;
    *(uint8_t*)0x7fff001fee25 = t622;
    *(uint8_t*)0x7fff001fee24 = t623;
    *(uint8_t*)0x7fff001fee23 = t624;
    *(uint8_t*)0x7fff001fee22 = t625;
    *(uint8_t*)0x7fff001fee21 = t626;
    *(uint64_t*)0x7fff001fee20 = v9309;

    // 0x180a7d139: and esi, 0x9ca044c
    *(bytes<0>*)<sym> = t627;

    // 0x180a7d144: cmp rdx, r11
    *(bytes<0>*)<sym> = t628;

    // 0x180a7d14b: or esi, r9d
    *(bytes<0>*)<sym> = t629;

    // 0x180a7d14e: cmp r11, r8
    *(bytes<0>*)<sym> = t630;

    // 0x180a7d151: adc r10d, 0
    *(bytes<0>*)<sym> = t631;

    // 0x180a7d155: sub r10d, esi
    *(bytes<0>*)<sym> = t632;

    // 0x180a7d158: add r10d, 0xce50226
    *(bytes<0>*)<sym> = t633;

    // 0x180a7d1b5: mov edx, r9d
    *(bytes<0>*)<sym> = t634;

    // 0x180a7d1d8: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t635;
    *(uint8_t*)0x7fff001fee46 = t636;
    *(uint8_t*)0x7fff001fee45 = t637;
    *(uint8_t*)0x7fff001fee44 = t638;
    *(uint8_t*)0x7fff001fee43 = t639;
    *(uint8_t*)0x7fff001fee42 = t640;
    *(uint8_t*)0x7fff001fee41 = t641;
    *(uint64_t*)0x7fff001fee40 = v9996;

    // 0x180a7d1db: mov qword ptr [r14 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t642;
    *(uint8_t*)0x7fff001fee7e = t643;
    *(uint8_t*)0x7fff001fee7d = t644;
    *(uint8_t*)0x7fff001fee7c = t645;
    *(uint8_t*)0x7fff001fee7b = t646;
    *(uint8_t*)0x7fff001fee7a = t647;
    *(uint8_t*)0x7fff001fee79 = t648;
    *(uint64_t*)0x7fff001fee78 = v9403;

    // 0x180a7d1df: mov qword ptr [r14 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t649;
    *(uint8_t*)0x7fff001feebe = t650;
    *(uint8_t*)0x7fff001feebd = t651;
    *(uint8_t*)0x7fff001feebc = t652;
    *(uint8_t*)0x7fff001feebb = t653;
    *(uint8_t*)0x7fff001feeba = t654;
    *(uint8_t*)0x7fff001feeb9 = t655;
    *(uint64_t*)0x7fff001feeb8 = v9647;

    // 0x180a7d1e3: mov qword ptr [r14 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t656;
    *(uint8_t*)0x7fff001feec6 = t657;
    *(uint8_t*)0x7fff001feec5 = t658;
    *(uint8_t*)0x7fff001feec4 = t659;
    *(uint8_t*)0x7fff001feec3 = t660;
    *(uint8_t*)0x7fff001feec2 = t661;
    *(uint8_t*)0x7fff001feec1 = t662;
    *(uint64_t*)0x7fff001feec0 = v9940;

    // 0x180a7d244: mov qword ptr [r14 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t663;
    *(uint8_t*)0x7fff001fef66 = t664;
    *(uint8_t*)0x7fff001fef65 = t665;
    *(uint8_t*)0x7fff001fef64 = t666;
    *(uint8_t*)0x7fff001fef63 = t667;
    *(uint8_t*)0x7fff001fef62 = t668;
    *(uint8_t*)0x7fff001fef61 = t669;
    *(uint64_t*)0x7fff001fef60 = v10147;

    // 0x180a7d281: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t670;
    *(uint8_t*)0x7fff001fefb6 = t671;
    *(uint8_t*)0x7fff001fefb5 = t672;
    *(uint8_t*)0x7fff001fefb4 = t673;
    *(uint8_t*)0x7fff001fefb3 = t674;
    *(uint8_t*)0x7fff001fefb2 = t675;
    *(uint8_t*)0x7fff001fefb1 = t676;
    *(uint64_t*)0x7fff001fefb0 = v10232;

    // 0x180a7d2ee: mov qword ptr [r14 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t677;
    *(uint8_t*)0x7fff001fefde = t678;
    *(uint8_t*)0x7fff001fefdd = t679;
    *(uint8_t*)0x7fff001fefdc = t680;
    *(uint8_t*)0x7fff001fefdb = t681;
    *(uint8_t*)0x7fff001fefda = t682;
    *(uint8_t*)0x7fff001fefd9 = t683;
    *(uint64_t*)0x7fff001fefd8 = v10337;

    // 0x180a7d306: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t684;
    *(uint8_t*)0x7fff001fefe6 = t685;
    *(uint8_t*)0x7fff001fefe5 = t686;
    *(uint8_t*)0x7fff001fefe4 = t687;
    *(uint8_t*)0x7fff001fefe3 = t688;
    *(uint8_t*)0x7fff001fefe2 = t689;
    *(uint8_t*)0x7fff001fefe1 = t690;
    *(uint64_t*)0x7fff001fefe0 = v10366;
```
