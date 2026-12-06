# Devirtualized pseudocode — chain bdll_18039f1fa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039f1fa` |
| seed | `0x274f36463b766d23` |
| insns_emulated | `3972` |
| expected_insns | `1653` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x76578f2b55159808` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1593 |
| raw mem_writes | 5931 |
| stmts after lifting | 3160 |
| constant-only writes before fold | 1798 |
| constant-only writes after fold  | 1798 |
| byte-stores coalesced | 149 |
| stmts killed by DCE | 1225 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0x726eab5364146263
   rcx = 0x187fad964c624513
   rdx = 0x1d8
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x76578f2b5515980a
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
   t48 = (v4880 - v4436)
   t49 = (v4906 + v4898)
   t50 = (v5003 * v5005)
   t51 = (v5017 * v5015)
   t52 = (v5019 + v5007)
   t53 = (v5011 * v5001)
   t54 = (v5135 * v5005)
   t55 = (v5137 + v5131)
   t56 = (v5149 + v5141)
   t57 = (v5151 + v5170)
   t58 = (v5185 * v5015)
   t59 = (v5187 + v5131)
   t60 = (v5301 & v5303)
   t61 = (v5305 + v5305)
   t62 = (v5293 + v5303)
   t63 = (v5320 - v5312)
   t64 = (v5332 >> 0x27)
   t65 = zext<?>(v5350)
   t66 = (v5303 >> 0x26)
   t67 = zext<?>(v5375)
   t68 = zext<?>(v5383)
   t69 = (v5359 & v5407)
   t70 = (v5322 & v5407)
   t71 = zext<?>(v5444)
   t72 = (v5464 & v5407)
   t73 = concat(0x0, (((~(v5482) & ~(v5486)) == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v5531)
   t75 = (v5540 << 0x27)
   t76 = (v5542 | v5466)
   t77 = (v5549 >> 0xe)
   t78 = (v5565 - v5558)
   t79 = (v5575 + v5558)
   t80 = (v5324 + v5598)
   t81 = (v5324 | v5598)
   t82 = (v5606 - v5608)
   t83 = (v5636 - v5629)
   t84 = (v5638 + v5646)
   t85 = (v5615 & v5662)
   t86 = zext<?>(v5678)
   t87 = zext<?>(v5694)
   t88 = zext<?>(v5703)
   t89 = (v5617 & v5662)
   t90 = zext<?>(v5727)
   t91 = (v5629 + v5658)
   t92 = (v5712 - v5749)
   t93 = (v5757 + v5646)
   t94 = (v5728 << 0x27)
   t95 = (v5765 + v5773)
   t96 = (v5648 - v5658)
   t97 = (v5818 + v5810)
   t98 = (v5992 ^ v5984)
   t99 = -(v5994)
  t100 = (v6122 + v6025)
  t101 = (v6289 + v6275)
  t102 = (v6309 + v6307)
  t103 = (v6540 ^ v6538)
  t104 = (v6544 * v6538)
  t105 = (v6555 >> 0x3c)
  t106 = (v6564 >> 0x20)
  t107 = (v6566 >> (zext<64>(extract<7:0>(v6557)) & 0x3f))
  t108 = (v6573 ^ v6551)
  t109 = (v6599 ^ v6597)
  t110 = (v6603 * v6597)
  t111 = (v6614 >> 0x3c)
  t112 = (v6623 >> 0x20)
  t113 = (v6625 >> (zext<64>(extract<7:0>(v6616)) & 0x3f))
  t114 = (v6590 * v6538)
  t115 = (v6634 ^ v6610)
  t116 = (v6653 * v6597)
  t117 = (v6649 ^ v6660)
  t118 = (v6671 ^ v6664)
  t119 = (v6682 ^ v6680)
  t120 = (v6695 * v6680)
  t121 = (v6706 >> 0x3c)
  t122 = (v6715 >> 0x20)
  t123 = (v6717 >> (zext<64>(extract<7:0>(v6708)) & 0x3f))
  t124 = (v6724 ^ v6702)
  t125 = (v6731 * v6680)
  t126 = (v6738 ^ v6660)
  t127 = (v6749 ^ v6742)
  t128 = (v6751 | v6673)
  t129 = concat(0x0, ((v6770 == 1) ? 0x1 : 0x0))
  t130 = (v6776 ^ v6774)
  t131 = (v6778 * v6774)
  t132 = (v6789 >> 0x3c)
  t133 = (v6798 >> 0x20)
  t134 = (v6800 >> (zext<64>(extract<7:0>(v6791)) & 0x3f))
  t135 = (v6807 ^ v6785)
  t136 = (v6814 * v6774)
  t137 = (v6821 ^ v6660)
  t138 = concat(0x0, ((v6840 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v6846)
  t140 = (v6641 * v6847)
  t141 = (v6927 - v6865)
  t142 = (v6935 + v6865)
  t143 = (v6968 + v6964)
  t144 = (v7063 + v7044)
  t145 = (v7123 + v7104)
  t146 = (v7736 ^ v7734)
  t147 = (v7738 * v7734)
  t148 = (v7749 >> 0x3c)
  t149 = (v7758 >> 0x20)
  t150 = (v7760 >> (zext<64>(extract<7:0>(v7751)) & 0x3f))
  t151 = (v7767 ^ v7745)
  t152 = (v7786 * v7734)
  t153 = (v7793 ^ v6660)
  t154 = (v8039 + v7837)
  t155 = (v8041 * v6847)
  t156 = (v8066 - v8049)
  t157 = (v8089 + v8049)
  t158 = (v8278 - v8270)
  t159 = (v8288 + v8280)
  t160 = (v8662 - v8669)
  t161 = (v8685 + v8677)
  t162 = (v8669 + v8766)
  t163 = (v8805 - v8803)
  t164 = (v8832 - v8669)
  t165 = (v8834 - v8766)
  t166 = (v8898 + v8850)
  t167 = (v9289 - v8669)
  t168 = (v9291 - v8766)
  t169 = (v9323 + v9315)
  t170 = (v8803 + v7208)
  t171 = (v9510 & v9512)
  t172 = (v9514 + v9514)
  t173 = (v9502 + v9512)
  t174 = (v9529 - v9521)
  t175 = (v9554 + v9552)
  t176 = (v9586 & v9588)
  t177 = (v9531 & v9588)
  t178 = (v9604 >> 0x2a)
  t179 = (v9512 >> 0x29)
  t180 = zext<?>(v9636)
  t181 = zext<?>(v9652)
  t182 = (v9533 & v9588)
  t183 = zext<?>(v9676)
  t184 = (v9677 << 0x2a)
  t185 = (v9685 + v9661)
  t186 = (v9692 + v9702)
  t187 = (v9710 + v9552)
  t188 = (v9726 - v9756)
  t189 = (v9746 + v9756)
  t190 = (v9776 + v9768)
  t191 = (v9846 + v9844)
  t192 = (v9954 - v9980)
  t193 = (v10026 & v10022)
  t194 = (v10028 + v10028)
  t195 = (v10024 + v10022)
  t196 = (v10043 - v10035)
  t197 = (v10051 & v10061)
  t198 = (v10053 & v10061)
  t199 = zext<?>(v10077)
  t200 = concat(0x0, (((~(v10094) & ~(v10098)) == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v10102)
  t202 = (0x8a2a + (v10118 + v10120))
  t203 = zext<?>(v10159)
  t204 = zext<?>(v10179)
  t205 = zext<?>(v10188)
  t206 = (v10189 << 0x2a)
  t207 = (v10197 | v10070)
  t208 = (v10226 & 0xffffffffffffff00)
  t209 = (v10230 - v10204)
  t210 = (v10239 + v10237)
  t211 = (v10228 - v10204)
  t212 = (v10267 + v10285)
  t213 = (v10277 - v10285)
  t214 = (v10332 - v10330)
  t215 = (v10342 * v10344)
  t216 = (v10350 + v10346)
  t217 = (v10360 | v10344)
  t218 = (v10391 | v9754)
  t219 = (v10398 * v10334)
  t220 = (v10405 + v10330)
  t221 = (v10443 * v10344)
  t222 = (v10451 + v10434)
  t223 = (v10472 - v10455)
  t224 = (v10465 - v10455)
  t225 = (v10546 + v10496)
  t226 = (v10627 - v10455)
  t227 = (v10664 + v10656)
  t228 = (v10506 - v10455)
  t229 = (v10712 + v10704)
  t230 = (v10746 + v10738)
  t231 = (v10785 - v10783)
  t232 = (v10795 + v10787)
  t233 = (v10797 * v10805)
  t234 = (v10811 - v10807)
  t235 = (v10821 + v10813)
  t236 = (v10823 + v8252)
  t237 = (v10851 - v10843)
  t238 = (v10865 - v10843)
  t239 = (v10883 + v10875)
  t240 = (v10897 - v10843)
  t241 = (v10899 - v10783)
  t242 = (v10931 + v10923)
  t243 = (v10943 + v10843)
  t244 = (v10975 + v10967)
  t245 = (v11008 * v10805)
  t246 = (v10346 - v10362)
  t247 = (v11014 + v11022)
  t248 = (v11038 + v11030)
  t249 = (v11030 - v11048)
  t250 = (v11060 + v11052)
  t251 = (v11074 + v11022)
  t252 = (v11010 + v10783)
  t253 = (v11094 + v10362)
  t254 = (v11110 + v11048)
  t255 = (v11144 + v11142)
  t256 = (v11146 + v10122)
  t257 = zext<?>(v11374)
  t258 = (v11381 * v11379)
  t259 = (v11387 >> 0x20)
  t260 = (v11396 >> 0x3c)
  t261 = (v11389 >> (zext<64>(extract<7:0>(v11398)) & 0x3f))
  t262 = (v11405 ^ v11383)
  t263 = (v11412 * v11379)
  t264 = (v11419 ^ v11196)
  t265 = (v11432 * v11423)
  t266 = (v11438 ^ v11196)
  t267 = (v11440 ^ v11434)
  t268 = (v11454 * v11423)
  t269 = (v11460 - v11456)
  t270 = extract<63:56>(v2059)
  t271 = extract<55:48>(v2059)
  t272 = extract<47:40>(v2059)
  t273 = extract<39:32>(v2059)
  t274 = extract<31:24>(v2059)
  t275 = extract<23:16>(v2059)
  t276 = extract<15:8>(v2059)
  t277 = extract<63:56>(v2050)
  t278 = extract<55:48>(v2050)
  t279 = extract<47:40>(v2050)
  t280 = extract<39:32>(v2050)
  t281 = extract<31:24>(v2050)
  t282 = extract<23:16>(v2050)
  t283 = extract<15:8>(v2050)
  t284 = extract<63:56>(v2056)
  t285 = extract<55:48>(v2056)
  t286 = extract<47:40>(v2056)
  t287 = extract<39:32>(v2056)
  t288 = extract<31:24>(v2056)
  t289 = extract<23:16>(v2056)
  t290 = extract<15:8>(v2056)
  t291 = extract<63:56>(v2048)
  t292 = extract<55:48>(v2048)
  t293 = extract<47:40>(v2048)
  t294 = extract<39:32>(v2048)
  t295 = extract<31:24>(v2048)
  t296 = extract<23:16>(v2048)
  t297 = extract<15:8>(v2048)
  t298 = extract<63:56>(v2049)
  t299 = extract<55:48>(v2049)
  t300 = extract<47:40>(v2049)
  t301 = extract<39:32>(v2049)
  t302 = extract<31:24>(v2049)
  t303 = extract<23:16>(v2049)
  t304 = extract<15:8>(v2049)
  t305 = extract<63:56>(v2055)
  t306 = extract<55:48>(v2055)
  t307 = extract<47:40>(v2055)
  t308 = extract<39:32>(v2055)
  t309 = extract<31:24>(v2055)
  t310 = extract<23:16>(v2055)
  t311 = extract<15:8>(v2055)
  t312 = extract<63:56>(v2054)
  t313 = extract<55:48>(v2054)
  t314 = extract<47:40>(v2054)
  t315 = extract<39:32>(v2054)
  t316 = extract<31:24>(v2054)
  t317 = extract<23:16>(v2054)
  t318 = extract<15:8>(v2054)
  t319 = extract<63:56>(v2051)
  t320 = extract<55:48>(v2051)
  t321 = extract<47:40>(v2051)
  t322 = extract<39:32>(v2051)
  t323 = extract<31:24>(v2051)
  t324 = extract<23:16>(v2051)
  t325 = extract<15:8>(v2051)
  t326 = extract<63:56>(v2247)
  t327 = extract<55:48>(v2247)
  t328 = extract<47:40>(v2247)
  t329 = extract<39:32>(v2247)
  t330 = extract<31:24>(v2247)
  t331 = extract<23:16>(v2247)
  t332 = extract<15:8>(v2247)
  t333 = extract<63:56>(v2058)
  t334 = extract<55:48>(v2058)
  t335 = extract<47:40>(v2058)
  t336 = extract<39:32>(v2058)
  t337 = extract<31:24>(v2058)
  t338 = extract<23:16>(v2058)
  t339 = extract<15:8>(v2058)
  t340 = extract<63:56>(v2053)
  t341 = extract<55:48>(v2053)
  t342 = extract<47:40>(v2053)
  t343 = extract<39:32>(v2053)
  t344 = extract<31:24>(v2053)
  t345 = extract<23:16>(v2053)
  t346 = extract<15:8>(v2053)
  t347 = extract<63:56>(v2057)
  t348 = extract<55:48>(v2057)
  t349 = extract<47:40>(v2057)
  t350 = extract<39:32>(v2057)
  t351 = extract<31:24>(v2057)
  t352 = extract<23:16>(v2057)
  t353 = extract<15:8>(v2057)
  t354 = (0x942324d9 * extract<31:0>(v2247))
  t355 = extract<63:56>(v3175)
  t356 = extract<55:48>(v3175)
  t357 = extract<47:40>(v3175)
  t358 = extract<39:32>(v3175)
  t359 = extract<31:24>(v3174)
  t360 = extract<23:16>(v3174)
  t361 = extract<15:8>(v3174)
  t362 = extract<63:56>(v3460)
  t363 = extract<55:48>(v3460)
  t364 = extract<47:40>(v3460)
  t365 = extract<39:32>(v3460)
  t366 = extract<31:24>(v3460)
  t367 = extract<23:16>(v3460)
  t368 = extract<15:8>(v3460)
  t369 = extract<63:56>(v3473)
  t370 = extract<55:48>(v3473)
  t371 = extract<47:40>(v3473)
  t372 = extract<39:32>(v3473)
  t373 = extract<31:24>(v3473)
  t374 = extract<23:16>(v3473)
  t375 = extract<15:8>(v3473)
  t376 = extract<63:56>(v3499)
  t377 = extract<55:48>(v3499)
  t378 = extract<47:40>(v3499)
  t379 = extract<39:32>(v3499)
  t380 = extract<31:24>(v3499)
  t381 = extract<23:16>(v3499)
  t382 = extract<15:8>(v3499)
  t383 = extract<63:56>(v3512)
  t384 = extract<55:48>(v3512)
  t385 = extract<47:40>(v3512)
  t386 = extract<39:32>(v3512)
  t387 = extract<31:24>(v3512)
  t388 = extract<23:16>(v3512)
  t389 = extract<15:8>(v3512)
  t390 = (v4762 - v4769)
  t391 = extract<63:56>(v4862)
  t392 = extract<55:48>(v4862)
  t393 = extract<47:40>(v4862)
  t394 = extract<39:32>(v4862)
  t395 = extract<31:24>(v4862)
  t396 = extract<23:16>(v4862)
  t397 = extract<15:8>(v4862)
  t398 = (0x4a1da2 + extract<31:0>(v5334))
  t399 = (extract<31:0>(v5361) & 0x943b44)
  t400 = (v5350 - v5375)
  t401 = (v5416 - v5409)
  t402 = (v5383 + zext<?>(v5425))
  t403 = extract<63:56>(v5267)
  t404 = extract<55:48>(v5267)
  t405 = extract<47:40>(v5267)
  t406 = extract<39:32>(v5267)
  t407 = extract<31:24>(v5267)
  t408 = extract<23:16>(v5267)
  t409 = extract<15:8>(v5267)
  t410 = (v5466 - v5416)
  t411 = (v5444 - extract<31:0>(v5488))
  t412 = (v5531 | 0x9d86e9)
  t413 = (v5664 - v5466)
  t414 = ((v5444 + 0x9d86e9) + zext<?>(v5688))
  t415 = (v5694 - extract<31:0>(v5488))
  t416 = (v5664 - v5712)
  t417 = (v5703 - (v5678 + zext<?>(v5721)))
  t418 = extract<63:56>(v5579)
  t419 = extract<55:48>(v5579)
  t420 = extract<47:40>(v5579)
  t421 = extract<39:32>(v5579)
  t422 = extract<31:24>(v5579)
  t423 = extract<23:16>(v5579)
  t424 = extract<15:8>(v5579)
  t425 = extract<63:56>(v5834)
  t426 = extract<55:48>(v5834)
  t427 = extract<47:40>(v5834)
  t428 = extract<39:32>(v5834)
  t429 = extract<31:24>(v5834)
  t430 = extract<23:16>(v5834)
  t431 = extract<15:8>(v5834)
  t432 = extract<63:56>(v6126)
  t433 = extract<55:48>(v6126)
  t434 = extract<47:40>(v6126)
  t435 = extract<39:32>(v6126)
  t436 = extract<31:24>(v6126)
  t437 = extract<23:16>(v6126)
  t438 = extract<15:8>(v6126)
  t439 = extract<63:56>(v6494)
  t440 = extract<55:48>(v6494)
  t441 = extract<47:40>(v6494)
  t442 = extract<39:32>(v6494)
  t443 = extract<31:24>(v6494)
  t444 = extract<23:16>(v6494)
  t445 = extract<15:8>(v6494)
  t446 = extract<63:56>(v6601)
  t447 = extract<55:48>(v6601)
  t448 = extract<47:40>(v6601)
  t449 = extract<39:32>(v6601)
  t450 = extract<31:24>(v6601)
  t451 = extract<23:16>(v6601)
  t452 = extract<15:8>(v6601)
  t453 = (v6825 - v6832)
  t454 = (extract<31:0>(v6844) & extract<31:0>(v6772))
  t455 = extract<63:56>(v6847)
  t456 = extract<55:48>(v6847)
  t457 = extract<47:40>(v6847)
  t458 = extract<39:32>(v6847)
  t459 = extract<31:24>(v6846)
  t460 = extract<23:16>(v6846)
  t461 = extract<15:8>(v6846)
  t462 = extract<63:56>(v7065)
  t463 = extract<55:48>(v7065)
  t464 = extract<47:40>(v7065)
  t465 = extract<39:32>(v7065)
  t466 = extract<31:24>(v7065)
  t467 = extract<23:16>(v7065)
  t468 = extract<15:8>(v7065)
  t469 = extract<63:56>(v7125)
  t470 = extract<55:48>(v7125)
  t471 = extract<47:40>(v7125)
  t472 = extract<39:32>(v7125)
  t473 = extract<31:24>(v7125)
  t474 = extract<23:16>(v7125)
  t475 = extract<15:8>(v7125)
  t476 = extract<63:56>(v7221)
  t477 = extract<55:48>(v7221)
  t478 = extract<47:40>(v7221)
  t479 = extract<39:32>(v7221)
  t480 = extract<31:24>(v7221)
  t481 = extract<23:16>(v7221)
  t482 = extract<15:8>(v7221)
  t483 = extract<63:56>(v7234)
  t484 = extract<55:48>(v7234)
  t485 = extract<47:40>(v7234)
  t486 = extract<39:32>(v7234)
  t487 = extract<31:24>(v7234)
  t488 = extract<23:16>(v7234)
  t489 = extract<15:8>(v7234)
  t490 = extract<63:56>(v7247)
  t491 = extract<55:48>(v7247)
  t492 = extract<47:40>(v7247)
  t493 = extract<39:32>(v7247)
  t494 = extract<31:24>(v7247)
  t495 = extract<23:16>(v7247)
  t496 = extract<15:8>(v7247)
  t497 = extract<63:56>(v7837)
  t498 = extract<55:48>(v7837)
  t499 = extract<47:40>(v7837)
  t500 = extract<39:32>(v7837)
  t501 = extract<31:24>(v7837)
  t502 = extract<23:16>(v7837)
  t503 = extract<15:8>(v7837)
  t504 = extract<63:56>(v8669)
  t505 = extract<55:48>(v8669)
  t506 = extract<47:40>(v8669)
  t507 = extract<39:32>(v8669)
  t508 = extract<31:24>(v8669)
  t509 = extract<23:16>(v8669)
  t510 = extract<15:8>(v8669)
  t511 = extract<63:56>(v9403)
  t512 = extract<55:48>(v9403)
  t513 = extract<47:40>(v9403)
  t514 = extract<39:32>(v9403)
  t515 = extract<31:24>(v9403)
  t516 = extract<23:16>(v9403)
  t517 = extract<15:8>(v9403)
  t518 = (0x7188a6 & extract<31:0>(v9622))
  t519 = (v9597 - v9590)
  t520 = ((0x38c453 + extract<31:0>(v9606)) + zext<?>(v9646))
  t521 = (v9597 - v9661)
  t522 = (v9652 - (v9636 + zext<?>(v9670)))
  t523 = (extract<31:0>(v9622) & 0x49ef0)
  t524 = (v10070 - v10063)
  t525 = (extract<31:0>(v10100) | v10077)
  t526 = (v10063 - v10022)
  t527 = extract<63:56>(v10122)
  t528 = extract<55:48>(v10122)
  t529 = extract<47:40>(v10122)
  t530 = extract<39:32>(v10122)
  t531 = extract<31:24>(v10122)
  t532 = extract<23:16>(v10122)
  t533 = extract<15:8>(v10122)
  t534 = extract<63:56>(v9817)
  t535 = extract<55:48>(v9817)
  t536 = extract<47:40>(v9817)
  t537 = extract<39:32>(v9817)
  t538 = extract<31:24>(v9817)
  t539 = extract<23:16>(v9817)
  t540 = extract<15:8>(v9817)
  t541 = (extract<31:0>(v9606) + zext<?>(v10112))
  t542 = (v10159 - v10102)
  t543 = (v10179 + 0x24f78)
  t544 = extract<63:56>(v10309)
  t545 = extract<55:48>(v10309)
  t546 = extract<47:40>(v10309)
  t547 = extract<39:32>(v10309)
  t548 = extract<31:24>(v10309)
  t549 = extract<23:16>(v10309)
  t550 = extract<15:8>(v10309)
  t551 = extract<63:56>(v10409)
  t552 = extract<55:48>(v10409)
  t553 = extract<47:40>(v10409)
  t554 = extract<39:32>(v10409)
  t555 = extract<31:24>(v10409)
  t556 = extract<23:16>(v10409)
  t557 = extract<15:8>(v10409)
  t558 = extract<63:56>(v10762)
  t559 = extract<55:48>(v10762)
  t560 = extract<47:40>(v10762)
  t561 = extract<39:32>(v10762)
  t562 = extract<31:24>(v10762)
  t563 = extract<23:16>(v10762)
  t564 = extract<15:8>(v10762)
  t565 = extract<63:56>(v10989)
  t566 = extract<55:48>(v10989)
  t567 = extract<47:40>(v10989)
  t568 = extract<39:32>(v10989)
  t569 = extract<31:24>(v10989)
  t570 = extract<23:16>(v10989)
  t571 = extract<15:8>(v10989)
  t572 = extract<63:56>(v11212)
  t573 = extract<55:48>(v11212)
  t574 = extract<47:40>(v11212)
  t575 = extract<39:32>(v11212)
  t576 = extract<31:24>(v11212)
  t577 = extract<23:16>(v11212)
  t578 = extract<15:8>(v11212)
  t579 = extract<63:56>(v11216)
  t580 = extract<55:48>(v11216)
  t581 = extract<47:40>(v11216)
  t582 = extract<39:32>(v11216)
  t583 = extract<31:24>(v11216)
  t584 = extract<23:16>(v11216)
  t585 = extract<15:8>(v11216)
  t586 = extract<63:56>(v11236)
  t587 = extract<55:48>(v11236)
  t588 = extract<47:40>(v11236)
  t589 = extract<39:32>(v11236)
  t590 = extract<31:24>(v11236)
  t591 = extract<23:16>(v11236)
  t592 = extract<15:8>(v11236)
  t593 = extract<63:56>(v11232)
  t594 = extract<55:48>(v11232)
  t595 = extract<47:40>(v11232)
  t596 = extract<39:32>(v11232)
  t597 = extract<31:24>(v11232)
  t598 = extract<23:16>(v11232)
  t599 = extract<15:8>(v11232)
  t600 = extract<63:56>(v11190)
  t601 = extract<55:48>(v11190)
  t602 = extract<47:40>(v11190)
  t603 = extract<39:32>(v11190)
  t604 = extract<31:24>(v11190)
  t605 = extract<23:16>(v11190)
  t606 = extract<15:8>(v11190)
  t607 = extract<63:56>(v11246)
  t608 = extract<55:48>(v11246)
  t609 = extract<47:40>(v11246)
  t610 = extract<39:32>(v11246)
  t611 = extract<31:24>(v11246)
  t612 = extract<23:16>(v11246)
  t613 = extract<15:8>(v11246)
  t614 = extract<63:56>(v11224)
  t615 = extract<55:48>(v11224)
  t616 = extract<47:40>(v11224)
  t617 = extract<39:32>(v11224)
  t618 = extract<31:24>(v11224)
  t619 = extract<23:16>(v11224)
  t620 = extract<15:8>(v11224)
  t621 = extract<31:0>(v11206)
  t622 = extract<7:0>(v11456)
  t623 = (0x2 * extract<7:0>(v11456))
  t624 = (0x3 * extract<7:0>(v11456))
  t625 = (0x4 * extract<7:0>(v11456))
  t626 = (0x5 * extract<7:0>(v11456))
  t627 = (0x6 * extract<7:0>(v11456))
  t628 = (0x7 * extract<7:0>(v11456))
  t629 = (0x8 * extract<7:0>(v11456))
  t630 = (0x9 * extract<7:0>(v11456))
  t631 = (0xa * extract<7:0>(v11456))
  t632 = (0xb * extract<7:0>(v11456))
  t633 = (0xc * extract<7:0>(v11456))
  t634 = (0xd * extract<7:0>(v11456))
  t635 = (0xe * extract<7:0>(v11456))
  t636 = (0xf * extract<7:0>(v11456))
  t637 = (0x10 * extract<7:0>(v11456))
  t638 = (0x11 * extract<7:0>(v11456))
  t639 = (0x12 * extract<7:0>(v11456))
  t640 = (0x13 * extract<7:0>(v11456))
  t641 = (0x14 * extract<7:0>(v11456))
  t642 = (0x15 * extract<7:0>(v11456))
  t643 = (0x16 * extract<7:0>(v11456))
  t644 = (0x17 * extract<7:0>(v11456))
  t645 = (0x18 * extract<7:0>(v11456))
  t646 = (0x19 * extract<7:0>(v11456))
  t647 = (0x1a * extract<7:0>(v11456))
  t648 = (0x1b * extract<7:0>(v11456))
  t649 = (0x1c * extract<7:0>(v11456))
  t650 = (0x1d * extract<7:0>(v11456))
  t651 = (0x1e * extract<7:0>(v11456))
  t652 = (0x1f * extract<7:0>(v11456))
  t653 = (0x20 * extract<7:0>(v11456))
  t654 = (0x21 * extract<7:0>(v11456))
  t655 = (0x22 * extract<7:0>(v11456))
  t656 = (0x23 * extract<7:0>(v11456))
  t657 = (0x24 * extract<7:0>(v11456))
  t658 = (0x25 * extract<7:0>(v11456))
  t659 = (0x26 * extract<7:0>(v11456))
  t660 = (0x27 * extract<7:0>(v11456))
  t661 = (0x28 * extract<7:0>(v11456))
  t662 = (0x29 * extract<7:0>(v11456))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180021feb: mov rax, qword ptr [r12]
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

    // 0x1810abc22: add rsi, r8
    rsi = v2919;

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

    // 0x1810abc71: add r10, rdi
    r10 = v2974;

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

    // 0x1810abeb7: imul r15, rax
    r15 = v3711;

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
    r15 = v3719;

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

    // 0x1810ac1bc: lea r9, [r8 + r15]
    r9 = v4436;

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
    rax = t48;

    // 0x1810ac27f: sub rax, r15
    rax = v4882;

    // 0x1810ac282: sub rax, rsi
    rax = v4890;

    // 0x1810ac28f: add rcx, rax
    rcx = t49;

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

    // 0x1810ac2d8: mov r8, qword ptr [rbp - 0x98]
    r8 = v3473;

    // 0x1810ac2df: imul rdi, r8
    rdi = t50;

    // 0x1810ac2e3: imul r14, r8
    r14 = v5005;

    // 0x1810ac2f1: mov rbx, r14
    rbx = v5011;

    // 0x1810ac2f4: imul rbx, r12
    rbx = t51;

    // 0x1810ac302: mov rax, r10
    rax = v3553;

    // 0x1810ac305: xor rax, r13
    rax = v5023;

    // 0x1810ac30c: mov rcx, rax
    rcx = v5034;

    // 0x1810ac313: mov rdx, rax
    rdx = v5034;

    // 0x1810ac31d: add rbx, rdi
    rbx = t52;

    // 0x1810ac32a: xor r10, rdi
    r10 = v5071;

    // 0x1810ac331: mov rcx, r10
    rcx = v5080;

    // 0x1810ac338: mov r15, r10
    r15 = v5080;

    // 0x1810ac350: imul r14, rsi
    r14 = t53;

    // 0x1810ac359: imul rax, r8
    rax = t54;

    // 0x1810ac35d: add rax, r14
    rax = t55;

    // 0x1810ac36a: add rcx, rax
    rcx = t56;

    // 0x1810ac36d: mov rsi, r15
    rsi = v5127;

    // 0x1810ac380: add rcx, rax
    rcx = t57;

    // 0x1810ac383: mov r10, r8
    r10 = v5005;

    // 0x1810ac386: imul r10, r12
    r10 = t58;

    // 0x1810ac38a: add r10, r14
    r10 = t59;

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
    rdi = t60;

    // 0x1810ac3e6: add rdi, rdi
    rdi = t61;

    // 0x1810ac3e9: lea rbx, [rax + r9]
    rbx = t62;

    // 0x1810ac3ed: mov rcx, rbx
    rcx = v5320;

    // 0x1810ac3f0: sub rbx, rdi
    rbx = t63;

    // 0x1810ac3f3: mov rdi, r9
    rdi = v5303;

    // 0x1810ac3f6: shr rdi, 0x27
    rdi = t64;

    // 0x1810ac3fa: mov r15, rax
    r15 = v5293;

    // 0x1810ac401: add r15d, edi
    r15 = t65;

    // 0x1810ac404: mov r8, r9
    r8 = v5303;

    // 0x1810ac407: shr r9, 0x26
    r9 = t66;

    // 0x1810ac40f: and r9d, eax
    r9 = t67;

    // 0x1810ac412: sub r15d, r9d
    r15 = t68;

    // 0x1810ac425: and r8, rdi
    r8 = t69;

    // 0x1810ac428: and rcx, rdi
    rcx = t70;

    // 0x1810ac42e: mov rax, qword ptr [rbp - 0x10]
    rax = v4959;

    // 0x1810ac435: adc r15d, 0
    r15 = t71;

    // 0x1810ac43d: mov r14, rbx
    r14 = v5324;

    // 0x1810ac440: and r14, rdi
    r14 = t72;

    // 0x1810ac449: seta r9b
    r9 = t73;

    // 0x1810ac44d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3833;

    // 0x1810ac455: mov rax, qword ptr [rbp - 0x80]
    rax = v2863;

    // 0x1810ac459: or rax, r12
    rax = v5228;

    // 0x1810ac45c: or rax, r11
    rax = v5250;

    // 0x1810ac45f: or rax, qword ptr [rbp - 0x60]
    rax = v3944;

    // 0x1810ac466: mov r8d, r15d
    r8 = t71;

    // 0x1810ac469: sub r8d, r9d
    r8 = t74;

    // 0x1810ac46c: mov r10, r8
    r10 = v5532;

    // 0x1810ac46f: shl r10, 0x27
    r10 = t75;

    // 0x1810ac473: or r10, r14
    r10 = t76;

    // 0x1810ac478: shr r10, cl
    r10 = t77;

    // 0x1810ac47b: mov r13, qword ptr [rbp - 0x40]
    r13 = v3499;

    // 0x1810ac47f: sub r13, r10
    r13 = t78;

    // 0x1810ac482: imul r13, rax
    r13 = v5567;

    // 0x1810ac486: add r13, r10
    r13 = t79;

    // 0x1810ac4a3: lea rax, [rbx + r10]
    rax = t80;

    // 0x1810ac4a7: or rbx, r10
    rbx = t81;

    // 0x1810ac4aa: mov rdx, rax
    rdx = v5606;

    // 0x1810ac4ad: sub rax, rbx
    rax = t82;

    // 0x1810ac4ba: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2796;

    // 0x1810ac4c1: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3512;

    // 0x1810ac4c8: sub rsi, rcx
    rsi = t83;

    // 0x1810ac4d5: add rsi, r12
    rsi = t84;

    // 0x1810ac4d8: mov rdi, rsi
    rdi = v5648;

    // 0x1810ac4db: imul rdi, qword ptr [rbp - 0x38]
    rdi = v5656;

    // 0x1810ac4ea: and rdx, r11
    rdx = t85;

    // 0x1810ac4f1: or r8d, r10d
    r8 = t86;

    // 0x1810ac4f7: adc r15d, r10d
    r15 = t87;

    // 0x1810ac4fa: sub r15d, r9d
    r15 = t88;

    // 0x1810ac4fd: and rax, r11
    rax = t89;

    // 0x1810ac503: sbb r15d, r8d
    r15 = t90;

    // 0x1810ac506: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2792;

    // 0x1810ac50e: add rcx, rdi
    rcx = t91;

    // 0x1810ac511: sub rax, rcx
    rax = t92;

    // 0x1810ac514: add rax, r12
    rax = t93;

    // 0x1810ac517: shl r15, 0x27
    r15 = t94;

    // 0x1810ac51b: add rax, r15
    rax = t95;

    // 0x1810ac51e: sub rsi, rdi
    rsi = t96;

    // 0x1810ac521: mov r12, qword ptr [rbp - 0x48]
    r12 = v4003;

    // 0x1810ac529: sub rsi, rax
    rsi = v5788;

    // 0x1810ac52c: add rax, rcx
    rax = v5749;

    // 0x1810ac539: add rcx, rax
    rcx = t97;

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
    rdx = v5828;

    // 0x1810ac5a3: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3525;

    // 0x1810ac5aa: mov r8, qword ptr [rbp - 0x28]
    r8 = v4783;

    // 0x1810ac5ae: sub rdi, r8
    rdi = v5947;

    // 0x1810ac5b5: add rdx, r8
    rdx = v5949;

    // 0x1810ac5cc: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3175;

    // 0x1810ac5d3: xor r10, rdx
    r10 = t98;

    // 0x1810ac5e0: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3561;

    // 0x1810ac60b: add r9, r10
    r9 = v5994;

    // 0x1810ac60e: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2849;

    // 0x1810ac615: sub r8, r10
    r8 = t99;

    // 0x1810ac626: add r10, r8
    r10 = v6035;

    // 0x1810ac629: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3190;

    // 0x1810ac630: mov r13, qword ptr [rbp - 0x78]
    r13 = v3447;

    // 0x1810ac644: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3691;

    // 0x1810ac648: imul rdx, rbx
    rdx = v6071;

    // 0x1810ac656: add r11, rdi
    r11 = v6085;

    // 0x1810ac659: imul r11, rbx
    r11 = v6087;

    // 0x1810ac65d: or rbx, qword ptr [rbp - 8]
    rbx = v6079;

    // 0x1810ac661: mov r8, qword ptr [rbp - 0x30]
    r8 = v5219;

    // 0x1810ac665: or rbx, r8
    rbx = v6099;

    // 0x1810ac668: or rbx, r12
    rbx = v6108;

    // 0x1810ac66b: imul r10, rbx
    r10 = v6049;

    // 0x1810ac66f: add r10, r9
    r10 = t100;

    // 0x1810ac679: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3538;

    // 0x1810ac680: mov rax, qword ptr [rbp - 0x18]
    rax = v5875;

    // 0x1810ac694: imul r9, rbx
    r9 = v6159;

    // 0x1810ac6a8: mov r9, rcx
    r9 = v5853;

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
    rcx = t101;

    // 0x1810ac70c: sub rcx, rax
    rcx = v6291;

    // 0x1810ac70f: mov rdx, rcx
    rdx = v6299;

    // 0x1810ac71c: add rcx, rdx
    rcx = t102;

    // 0x1810ac727: add rax, r13
    rax = v6059;

    // 0x1810ac737: add rdx, rcx
    rdx = v6333;

    // 0x1810ac755: sub rdi, rax
    rdi = v6360;

    // 0x1810ac76a: sub rdi, rcx
    rdi = v6382;

    // 0x1810ac77e: add rsi, r9
    rsi = v6275;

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

    // 0x18090f154: mov rbp, rsp
    rbp = v6499;

    // 0x18090f15e: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18090f166: mov rcx, qword ptr [r12 + 0x170]
    rcx = v6126;

    // 0x18090f16e: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v6341;

    // 0x18090f197: mov rdi, rcx
    rdi = v6523;

    // 0x18090f19a: mov r8, rcx
    r8 = v6523;

    // 0x18090f19d: xor rdi, r10
    rdi = t103;

    // 0x18090f1a0: imul rdi, r10
    rdi = t104;

    // 0x18090f1a4: mov rcx, rdi
    rcx = v6551;

    // 0x18090f1a7: shr rcx, 0x3c
    rcx = t105;

    // 0x18090f1ab: mov r9, rdi
    r9 = v6551;

    // 0x18090f1ae: shr r9, 0x20
    r9 = t106;

    // 0x18090f1b2: shr r9, cl
    r9 = t107;

    // 0x18090f1bf: xor r9, rdi
    r9 = t108;

    // 0x18090f1cc: mov rbx, r8
    rbx = v6542;

    // 0x18090f1cf: mov r15, r8
    r15 = v6542;

    // 0x18090f1d2: xor rbx, r11
    rbx = t109;

    // 0x18090f1d5: imul rbx, r11
    rbx = t110;

    // 0x18090f1d9: mov rcx, rbx
    rcx = v6610;

    // 0x18090f1dc: shr rcx, 0x3c
    rcx = t111;

    // 0x18090f1e0: mov rdi, rbx
    rdi = v6610;

    // 0x18090f1e3: shr rdi, 0x20
    rdi = t112;

    // 0x18090f1eb: shr rdi, cl
    rdi = t113;

    // 0x18090f1f1: imul r9, r10
    r9 = t114;

    // 0x18090f1f5: xor rdi, rbx
    rdi = t115;

    // 0x18090f1f8: imul rdi, r11
    rdi = t116;

    // 0x18090f1fc: xor r9, rdi
    r9 = t117;

    // 0x18090f209: xor r10, r9
    r10 = t118;

    // 0x18090f216: mov r11, r15
    r11 = v6601;

    // 0x18090f21d: xor r11, r9
    r11 = t119;

    // 0x18090f220: imul r11, r9
    r11 = t120;

    // 0x18090f224: mov rcx, r11
    rcx = v6702;

    // 0x18090f227: shr rcx, 0x3c
    rcx = t121;

    // 0x18090f22b: mov rbx, r11
    rbx = v6702;

    // 0x18090f22e: shr rbx, 0x20
    rbx = t122;

    // 0x18090f232: shr rbx, cl
    rbx = t123;

    // 0x18090f235: xor rbx, r11
    rbx = t124;

    // 0x18090f238: imul rbx, r9
    rbx = t125;

    // 0x18090f23c: xor rbx, rdi
    rbx = t126;

    // 0x18090f249: xor rcx, rbx
    rcx = t127;

    // 0x18090f24e: or rcx, r10
    rcx = t128;

    // 0x18090f251: sete bl
    rbx = t129;

    // 0x18090f25e: mov r10, r15
    r10 = v6601;

    // 0x18090f261: xor r10, r9
    r10 = t130;

    // 0x18090f264: imul r10, r9
    r10 = t131;

    // 0x18090f268: mov rcx, r10
    rcx = v6785;

    // 0x18090f26b: shr rcx, 0x3c
    rcx = t132;

    // 0x18090f26f: mov r11, r10
    r11 = v6785;

    // 0x18090f272: shr r11, 0x20
    r11 = t133;

    // 0x18090f276: shr r11, cl
    r11 = t134;

    // 0x18090f279: xor r11, r10
    r11 = t135;

    // 0x18090f27c: imul r11, r9
    r11 = t136;

    // 0x18090f280: xor r11, rdi
    r11 = t137;

    // 0x18090f295: sete cl
    rcx = t138;

    // 0x18090f298: and ecx, ebx
    rcx = t139;

    // 0x18090f29e: imul r8, rcx
    r8 = t140;

    // 0x18090f2c5: mov r15, r14
    r15 = v6525;

    // 0x18090f2dd: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x18090f2e6: sub rsi, r8
    rsi = t141;

    // 0x18090f2e9: imul rsi, r9
    rsi = v6956;

    // 0x18090f2ed: add rax, r8
    rax = t142;

    // 0x18090f2f0: add rax, rsi
    rax = t143;

    // 0x18090f316: mov rsi, rdx
    rsi = v6943;

    // 0x18090f31c: mov rdx, rsi
    rdx = v7023;

    // 0x18090f330: mov r8, qword ptr [r12 + 0x38]
    r8 = v5267;

    // 0x18090f335: add r8, rdx
    r8 = t144;

    // 0x18090f35d: mov rdx, qword ptr [r12 + 0x78]
    rdx = v5579;

    // 0x18090f362: add rdx, rsi
    rdx = t145;

    // 0x18090f36c: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v5963;

    // 0x18090f37b: mov r9, rsi
    r9 = v7144;

    // 0x18090f38e: lea r8, [rsi + rdx]
    r8 = v7177;

    // 0x18090f3a8: mov rdx, qword ptr [r12]
    rdx = v5431;

    // 0x18090f3b3: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x18090f3bc: mov rdx, qword ptr [r12 + 0x80]
    rdx = v5834;

    // 0x18090f3cb: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x18090f3e1: mov r9, qword ptr [r12 + 0x198]
    r9 = v6252;

    // 0x18090f3fb: or rsi, r8
    rsi = v7183;

    // 0x18090f418: mov r8, r10
    r8 = v6917;

    // 0x18090f42f: mov rcx, r9
    rcx = v7271;

    // 0x18090f43c: mov rax, r9
    rax = v7271;

    // 0x18090f453: mov rbx, r9
    rbx = v7271;

    // 0x18090f456: mov r14, r9
    r14 = v7271;

    // 0x18090f460: mov rcx, rbx
    rcx = v7407;

    // 0x18090f467: mov r9, rbx
    r9 = v7407;

    // 0x18090f489: mov rbx, r14
    rbx = v7398;

    // 0x18090f493: mov rcx, rbx
    rcx = v7472;

    // 0x18090f49a: mov r12, rbx
    r12 = v7472;

    // 0x18090f4b8: mov rbx, r14
    rbx = v7398;

    // 0x18090f4bb: mov rdx, r14
    rdx = v7398;

    // 0x18090f4c9: mov rcx, rbx
    rcx = v7543;

    // 0x18090f4d0: mov r14, rbx
    r14 = v7543;

    // 0x18090f516: mov r11, rdx
    r11 = v7523;

    // 0x18090f520: mov rcx, r11
    rcx = v7651;

    // 0x18090f527: mov r14, r11
    r14 = v7651;

    // 0x18090f556: mov r10, rcx
    r10 = v7714;

    // 0x18090f567: mov r8, qword ptr [rbp - 0x80]
    r8 = v6601;

    // 0x18090f56b: xor r8, rsi
    r8 = t146;

    // 0x18090f56e: imul r8, rsi
    r8 = t147;

    // 0x18090f572: mov rcx, r8
    rcx = v7745;

    // 0x18090f575: shr rcx, 0x3c
    rcx = t148;

    // 0x18090f579: mov r9, r8
    r9 = v7745;

    // 0x18090f57c: shr r9, 0x20
    r9 = t149;

    // 0x18090f580: shr r9, cl
    r9 = t150;

    // 0x18090f587: add r13, rax
    r13 = v7616;

    // 0x18090f58a: xor r9, r8
    r9 = t151;

    // 0x18090f58d: imul r9, rsi
    r9 = t152;

    // 0x18090f59b: mov r8, rdx
    r8 = v7708;

    // 0x18090f59e: xor r8, rax
    r8 = v7797;

    // 0x18090f5a5: mov rcx, r8
    rcx = v7808;

    // 0x18090f5ac: mov rsi, r8
    rsi = v7808;

    // 0x18090f5b6: xor r9, rdi
    r9 = t153;

    // 0x18090f5d1: mov r8, rdx
    r8 = v7708;

    // 0x18090f5d4: xor r8, rdi
    r8 = v7866;

    // 0x18090f5db: mov rcx, r8
    rcx = v7877;

    // 0x18090f5e2: mov rax, r8
    rax = v7877;

    // 0x18090f60d: mov rdi, rdx
    rdi = v7708;

    // 0x18090f610: xor rdi, rsi
    rdi = v7933;

    // 0x18090f617: mov rcx, rdi
    rcx = v7944;

    // 0x18090f61e: mov r11, rdi
    r11 = v7944;

    // 0x18090f664: add rsi, r9
    rsi = t154;

    // 0x18090f667: imul rsi, qword ptr [rbp - 0x50]
    rsi = t155;

    // 0x18090f66c: mov r10, qword ptr [rbp - 0x18]
    r10 = v6904;

    // 0x18090f676: mov r13, r15
    r13 = v6902;

    // 0x18090f683: sub rdi, rsi
    rdi = t156;

    // 0x18090f691: imul rdi, r9
    rdi = v8068;

    // 0x18090f6a5: mov r11, rdx
    r11 = v7708;

    // 0x18090f6a8: xor r11, r8
    r11 = v8102;

    // 0x18090f6af: mov rcx, r11
    rcx = v8113;

    // 0x18090f6b6: mov r14, r11
    r14 = v8113;

    // 0x18090f6f8: mov r11, rdx
    r11 = v7708;

    // 0x18090f6fb: xor r11, r8
    r11 = v8201;

    // 0x18090f702: mov rcx, r11
    rcx = v8212;

    // 0x18090f709: mov r9, r11
    r9 = v8212;

    // 0x18090f724: add rdi, rsi
    rdi = t157;

    // 0x18090f727: mov rax, r9
    rax = v8252;

    // 0x18090f72a: sub rax, rdi
    rax = t158;

    // 0x18090f737: add r9, rax
    r9 = t159;

    // 0x18090f744: mov r11, rdx
    r11 = v7708;

    // 0x18090f747: xor r11, rsi
    r11 = v8298;

    // 0x18090f74e: mov rcx, r11
    rcx = v8309;

    // 0x18090f755: mov rax, r11
    rax = v8309;

    // 0x18090f769: mov r14, rdx
    r14 = v7708;

    // 0x18090f76c: xor r14, rbx
    r14 = v8338;

    // 0x18090f773: mov rcx, r14
    rcx = v8349;

    // 0x18090f77a: mov r15, r14
    r15 = v8349;

    // 0x18090f7ac: mov rbx, rdx
    rbx = v7708;

    // 0x18090f7af: xor rbx, r11
    rbx = v8416;

    // 0x18090f7b6: mov rcx, rbx
    rcx = v8427;

    // 0x18090f7bd: mov r14, rbx
    r14 = v8427;

    // 0x18090f7e2: or rcx, rsi
    rcx = v8409;

    // 0x18090f7f5: mov r10, rdx
    r10 = v7708;

    // 0x18090f7ff: xor r10, rsi
    r10 = v8503;

    // 0x18090f806: mov rcx, r10
    rcx = v8525;

    // 0x18090f80d: mov r11, r10
    r11 = v8525;

    // 0x18090f834: mov r8, rsi
    r8 = v8589;

    // 0x18090f841: xor rdx, rsi
    rdx = v8593;

    // 0x18090f848: mov rcx, rdx
    rcx = v8602;

    // 0x18090f84f: mov r11, rdx
    r11 = v8602;

    // 0x18090f86d: add r9, rdi
    r9 = v8270;

    // 0x18090f870: sub r11, r9
    r11 = t160;

    // 0x18090f87d: add r14, r11
    r14 = t161;

    // 0x18090f88a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7398;

    // 0x18090f88e: mov rsi, rdx
    rsi = v8697;

    // 0x18090f898: mov rcx, rsi
    rcx = v8708;

    // 0x18090f89f: mov rdi, rsi
    rdi = v8708;

    // 0x18090f8ba: imul r14, r8
    r14 = v8687;

    // 0x18090f8be: mov rax, r13
    rax = v8064;

    // 0x18090f8c5: mov r10, qword ptr [rbp - 0x10]
    r10 = v7311;

    // 0x18090f8d0: lea r11, [r9 + r14]
    r11 = t162;

    // 0x18090f8de: sub r8, r11
    r8 = t163;

    // 0x18090f8ec: mov rax, rdi
    rax = v8748;

    // 0x18090f8ef: sub rax, r9
    rax = t164;

    // 0x18090f8f2: sub rax, r14
    rax = t165;

    // 0x18090f8f5: sub rax, r8
    rax = v8842;

    // 0x18090f902: mov rbx, rdx
    rbx = v8697;

    // 0x18090f90c: mov rcx, rbx
    rcx = v8869;

    // 0x18090f913: mov r12, rbx
    r12 = v8869;

    // 0x18090f927: add rsi, rax
    rsi = t166;

    // 0x18090f93b: mov rax, rdx
    rax = v8697;

    // 0x18090f93e: mov rbx, rdx
    rbx = v8697;

    // 0x18090f948: mov rcx, rbx
    rcx = v8932;

    // 0x18090f94f: mov rdx, rbx
    rdx = v8932;

    // 0x18090f960: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7714;

    // 0x18090f967: mov r9, r10
    r9 = v8783;

    // 0x18090f991: mov r15, rax
    r15 = v8921;

    // 0x18090f994: mov r10, rax
    r10 = v8921;

    // 0x18090f99e: mov rcx, r15
    rcx = v9037;

    // 0x18090f9a5: mov r12, r15
    r12 = v9037;

    // 0x18090f9e0: mov rcx, rax
    rcx = v9119;

    // 0x18090f9e7: mov r12, rax
    r12 = v9119;

    // 0x18090f9f5: mov r9, qword ptr [rbp - 0x20]
    r9 = v8000;

    // 0x18090fa24: mov r9, rax
    r9 = v9200;

    // 0x18090fa35: mov rdi, r10
    rdi = v9028;

    // 0x18090fa3f: mov rcx, rdi
    rcx = v9231;

    // 0x18090fa46: mov r10, rdi
    r10 = v9231;

    // 0x18090fa5e: mov rcx, r10
    rcx = v9271;

    // 0x18090fa61: sub rcx, qword ptr [rbp - 0x38]
    rcx = t167;

    // 0x18090fa65: sub rcx, r14
    rcx = t168;

    // 0x18090fa68: sub rcx, r8
    rcx = v9299;

    // 0x18090fa6b: sub rcx, rsi
    rcx = v9307;

    // 0x18090fa78: add rax, rcx
    rax = t169;

    // 0x18090fa7b: add r11, qword ptr [rbp - 0x88]
    r11 = t170;

    // 0x18090fa82: add r11, r8
    r11 = v9333;

    // 0x18090fa85: add r11, rsi
    r11 = v9341;

    // 0x18090fa92: mov r8, qword ptr [rbp - 0x90]
    r8 = v7708;

    // 0x18090fa99: mov rdi, r8
    rdi = v9359;

    // 0x18090fa9c: xor rdi, rdx
    rdi = v9357;

    // 0x18090faa3: mov rcx, rdi
    rcx = v9370;

    // 0x18090faaa: mov rsi, rdi
    rsi = v9370;

    // 0x18090fab8: add r11, rax
    r11 = v9349;

    // 0x18090fad0: mov rdi, r8
    rdi = v9359;

    // 0x18090fad3: xor rdi, rax
    rdi = v9433;

    // 0x18090fada: mov rcx, rdi
    rcx = v9444;

    // 0x18090fae1: mov rdx, rdi
    rdx = v9444;

    // 0x18090fb0f: mov rsi, r9
    rsi = v9502;

    // 0x18090fb12: mov r12, qword ptr [rbp - 0x28]
    r12 = v7221;

    // 0x18090fb16: and rsi, r12
    rsi = t171;

    // 0x18090fb19: add rsi, rsi
    rsi = t172;

    // 0x18090fb1c: lea rax, [r9 + r12]
    rax = t173;

    // 0x18090fb20: mov rcx, rax
    rcx = v9529;

    // 0x18090fb23: sub rax, rsi
    rax = t174;

    // 0x18090fb26: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8064;

    // 0x18090fb3b: mov r15, qword ptr [rbp - 0xa8]
    r15 = v7065;

    // 0x18090fb42: add r15, r10
    r15 = t175;

    // 0x18090fb4c: or rdi, qword ptr [rbp - 0x48]
    rdi = v8183;

    // 0x18090fb50: mov rsi, rdi
    rsi = v9573;

    // 0x18090fb57: mov r13, r12
    r13 = v9512;

    // 0x18090fb64: and r13, r11
    r13 = t176;

    // 0x18090fb67: and rcx, r11
    rcx = t177;

    // 0x18090fb6a: mov r14, r12
    r14 = v9512;

    // 0x18090fb6d: shr r14, 0x2a
    r14 = t178;

    // 0x18090fb71: mov r8, r9
    r8 = v9502;

    // 0x18090fb78: shr r12, 0x29
    r12 = t179;

    // 0x18090fb80: and r9d, r12d
    r9 = t180;

    // 0x18090fb86: adc r8d, r14d
    r8 = t181;

    // 0x18090fb89: and rax, r11
    rax = t182;

    // 0x18090fb8f: sbb r8d, r9d
    r8 = t183;

    // 0x18090fb92: shl r8, 0x2a
    r8 = t184;

    // 0x18090fb96: add r8, rax
    r8 = t185;

    // 0x18090fb99: mov rax, qword ptr [rbp - 0xb0]
    rax = v7044;

    // 0x18090fba0: sub rax, rsi
    rax = v9700;

    // 0x18090fba3: add r8, rax
    r8 = t186;

    // 0x18090fba6: add r8, r10
    r8 = t187;

    // 0x18090fba9: sub r15, rsi
    r15 = v9556;

    // 0x18090fbac: mov r11, qword ptr [rbp - 0x78]
    r11 = v6943;

    // 0x18090fbb0: mov rax, qword ptr [rbp - 0xb8]
    rax = v7003;

    // 0x18090fbba: add rax, rsi
    rax = v9738;

    // 0x18090fbbd: mov rbx, qword ptr [rbp - 0x60]
    rbx = v8633;

    // 0x18090fbc1: imul r8, rbx
    r8 = v9718;

    // 0x18090fbc5: sub r15, r8
    r15 = t188;

    // 0x18090fbc8: add rax, r8
    rax = t189;

    // 0x18090fbd5: add r8, rax
    r8 = t190;

    // 0x18090fbd8: mov r10, qword ptr [rbp - 0x30]
    r10 = v8974;

    // 0x18090fbdc: or r10, qword ptr [rbp - 0x18]
    r10 = v8815;

    // 0x18090fbe4: or r10, qword ptr [rbp - 0x20]
    r10 = v9200;

    // 0x18090fbec: add r8, r15
    r8 = v9778;

    // 0x18090fc13: mov r13, qword ptr [rbp - 0xd0]
    r13 = v7125;

    // 0x18090fc1a: add r13, rax
    r13 = t191;

    // 0x18090fc1d: mov rcx, rdi
    rcx = v9573;

    // 0x18090fc24: mov r15, r9
    r15 = v9836;

    // 0x18090fc34: mov rax, qword ptr [rbp - 0xc0]
    rax = v7144;

    // 0x18090fc3b: add rax, r9
    rax = v9836;

    // 0x18090fc64: add r9, rsi
    r9 = v9928;

    // 0x18090fc67: sub rax, rcx
    rax = v9913;

    // 0x18090fc6d: sub r13, rcx
    r13 = v9848;

    // 0x18090fc70: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v7086;

    // 0x18090fc7a: add rsi, rcx
    rsi = v9964;

    // 0x18090fc7d: imul r9, rbx
    r9 = v9946;

    // 0x18090fc81: sub r13, r9
    r13 = t192;

    // 0x18090fc98: add rcx, r13
    rcx = v10002;

    // 0x18090fca5: mov r11, qword ptr [rbp - 0x28]
    r11 = v7221;

    // 0x18090fca9: mov r9, r11
    r9 = v10024;

    // 0x18090fcac: and r9, rsi
    r9 = t193;

    // 0x18090fcaf: add r9, r9
    r9 = t194;

    // 0x18090fcb2: add r11, rsi
    r11 = t195;

    // 0x18090fcb5: mov r15, r11
    r15 = v10043;

    // 0x18090fcb8: sub r11, r9
    r11 = t196;

    // 0x18090fcc5: and r15, rax
    r15 = t197;

    // 0x18090fcc8: and r11, rax
    r11 = t198;

    // 0x18090fccb: and r12d, 0x49ef0
    r12 = t199;

    // 0x18090fcd8: seta r13b
    r13 = t200;

    // 0x18090fcdc: or r13d, r12d
    r13 = t201;

    // 0x18090fcec: mov rax, qword ptr [rbp - 0x38]
    rax = v9403;

    // 0x18090fcf0: lea rsi, [rsi + rax + 0x8a2a]
    rsi = t202;

    // 0x18090fcfc: mov rax, qword ptr [rbp - 0x98]
    rax = v6484;

    // 0x18090fd0a: adc r14d, 0
    r14 = t203;

    // 0x18090fd12: sub r14d, r13d
    r14 = t204;

    // 0x18090fd15: add r14d, 0x24f78
    r14 = t205;

    // 0x18090fd1c: shl r14, 0x2a
    r14 = t206;

    // 0x18090fd20: or r14, r11
    r14 = t207;

    // 0x18090fd29: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v7234;

    // 0x18090fd30: mov rcx, rsi
    rcx = v10226;

    // 0x18090fd33: and rsi, 0xffffffffffffff00
    rsi = t208;

    // 0x18090fd3d: sub rsi, r14
    rsi = t209;

    // 0x18090fd40: add rsi, rdx
    rsi = t210;

    // 0x18090fd43: sub rcx, r14
    rcx = t211;

    // 0x18090fd4a: lea rdx, [rdi + r14]
    rdx = v10204;

    // 0x18090fd4e: sub rsi, rdi
    rsi = v10247;

    // 0x18090fd51: sub rcx, rdi
    rcx = v10255;

    // 0x18090fd54: imul rsi, rbx
    rsi = v10269;

    // 0x18090fd58: add rdx, rsi
    rdx = t212;

    // 0x18090fd5b: sub rcx, rsi
    rcx = t213;

    // 0x18090fd62: add rcx, rdx
    rcx = v10289;

    // 0x18090fd6c: mov r10, rax
    r10 = v10135;

    // 0x18090fd6f: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6601;

    // 0x18090fd73: mov rax, qword ptr [rbp - 0x108]
    rax = v7247;

    // 0x18090fd7a: sub rax, rsi
    rax = t214;

    // 0x18090fd87: mov r8, qword ptr [rbp - 0x50]
    r8 = v6847;

    // 0x18090fd8b: imul rdx, r8
    rdx = t215;

    // 0x18090fd99: add r12, rdx
    r12 = t216;

    // 0x18090fd9c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8076;

    // 0x18090fda3: imul r12, rcx
    r12 = v10352;

    // 0x18090fda7: or rcx, r8
    rcx = t217;

    // 0x18090fdaa: mov r11, qword ptr [rbp - 0x20]
    r11 = v9200;

    // 0x18090fdae: or rcx, r11
    rcx = v10366;

    // 0x18090fdb1: or rcx, qword ptr [rbp - 0x10]
    rcx = v10375;

    // 0x18090fdb5: mov r14, qword ptr [rbp - 0x48]
    r14 = v8183;

    // 0x18090fdb9: or rcx, r14
    rcx = v10382;

    // 0x18090fdbc: or rcx, rbx
    rcx = t218;

    // 0x18090fdbf: imul rcx, rax
    rcx = t219;

    // 0x18090fdc3: add rcx, rsi
    rcx = t220;

    // 0x18090fdcd: mov r9, r10
    r9 = v10328;

    // 0x18090fdda: mov rax, qword ptr [rbp - 0x68]
    rax = v8064;

    // 0x18090fdee: imul rdi, r8
    rdi = t221;

    // 0x18090fdf2: add rdi, rcx
    rdi = t222;

    // 0x18090fe0c: sub r8, rdi
    r8 = t223;

    // 0x18090fe13: mov rbx, r14
    rbx = v10389;

    // 0x18090fe16: sub r10, rdi
    r10 = t224;

    // 0x18090fe19: sub r10, r8
    r10 = v10488;

    // 0x18090fe26: mov rax, qword ptr [rbp - 0x70]
    rax = v7398;

    // 0x18090fe2a: mov r15, rax
    r15 = v10506;

    // 0x18090fe34: mov rcx, r15
    rcx = v10517;

    // 0x18090fe3b: mov r13, r15
    r13 = v10517;

    // 0x18090fe4f: add rsi, r10
    rsi = t225;

    // 0x18090fe63: mov r14, rax
    r14 = v10506;

    // 0x18090fe6d: mov rcx, r14
    rcx = v10578;

    // 0x18090fe74: mov r15, r14
    r15 = v10578;

    // 0x18090fe95: mov r15, qword ptr [rbp - 0x18]
    r15 = v8815;

    // 0x18090fe9d: sub rcx, rdi
    rcx = t226;

    // 0x18090fea0: sub rcx, r8
    rcx = v10640;

    // 0x18090fea3: sub rcx, rsi
    rcx = v10648;

    // 0x18090feb0: add r10, rcx
    r10 = t227;

    // 0x18090feb3: mov r13, qword ptr [rbp - 0x30]
    r13 = v8974;

    // 0x18090febb: sub rax, rdi
    rax = t228;

    // 0x18090febe: sub rax, r8
    rax = v10680;

    // 0x18090fec1: sub rax, rsi
    rax = v10688;

    // 0x18090fec4: sub rax, r10
    rax = v10696;

    // 0x18090fed1: add rcx, rax
    rcx = t229;

    // 0x18090fed4: add r8, rdi
    r8 = v10455;

    // 0x18090fed7: add r8, rsi
    r8 = v10722;

    // 0x18090feda: add r8, r10
    r8 = v10730;

    // 0x18090fee7: add rsi, r8
    rsi = t230;

    // 0x18090feea: mov r14, r11
    r14 = v10373;

    // 0x18090fef1: add rsi, rcx
    rsi = v10748;

    // 0x18090fef4: mov r11, r9
    r11 = v10428;

    // 0x18090fefe: mov r10, qword ptr [rbp - 0x78]
    r10 = v6943;

    // 0x18090ff02: mov rax, qword ptr [rbp - 0x100]
    rax = v7837;

    // 0x18090ff09: sub rax, r10
    rax = t231;

    // 0x18090ff16: add rcx, rax
    rcx = t232;

    // 0x18090ff19: mov r9, qword ptr [rbp - 0x50]
    r9 = v6847;

    // 0x18090ff1d: imul rcx, r9
    rcx = t233;

    // 0x18090ff21: mov rdi, qword ptr [rbp - 0x110]
    rdi = v7023;

    // 0x18090ff28: sub rdi, rcx
    rdi = t234;

    // 0x18090ff35: add rsi, rdi
    rsi = t235;

    // 0x18090ff38: add rsi, qword ptr [rbp - 0xf0]
    rsi = t236;

    // 0x18090ff43: add rsi, rcx
    rsi = v10807;

    // 0x18090ff4d: sub rcx, rsi
    rcx = t237;

    // 0x18090ff54: mov rax, qword ptr [rbp - 0xa0]
    rax = v8748;

    // 0x18090ff5b: sub rax, rsi
    rax = t238;

    // 0x18090ff5e: sub rax, rcx
    rax = v10867;

    // 0x18090ff6b: add rdi, rax
    rdi = t239;

    // 0x18090ff72: mov rax, qword ptr [rbp - 0x40]
    rax = v9271;

    // 0x18090ff76: sub rax, rsi
    rax = t240;

    // 0x18090ff79: sub rax, r10
    rax = t241;

    // 0x18090ff7c: sub rax, rcx
    rax = v10907;

    // 0x18090ff7f: sub rax, rdi
    rax = v10915;

    // 0x18090ff8c: add r8, rax
    r8 = t242;

    // 0x18090ff8f: mov rbx, qword ptr [rbp - 0x88]
    rbx = v7208;

    // 0x18090ff99: add rbx, rsi
    rbx = t243;

    // 0x18090ff9c: add rbx, rcx
    rbx = v10951;

    // 0x18090ff9f: add rbx, rdi
    rbx = v10959;

    // 0x18090ffac: add rcx, rbx
    rcx = t244;

    // 0x18090ffb3: add rcx, r8
    rcx = v10977;

    // 0x18090ffc7: imul rax, r9
    rax = t245;

    // 0x18090ffcb: sub rdx, r12
    rdx = t246;

    // 0x18090ffd8: lea rsi, [rdx + rcx]
    rsi = t247;

    // 0x18090ffe1: sub rdx, rsi
    rdx = v11014;

    // 0x18090ffee: add rdi, rdx
    rdi = t248;

    // 0x18090fff1: imul rdi, qword ptr [rbp - 0x60]
    rdi = v11040;

    // 0x18090fff6: sub rdx, rdi
    rdx = t249;

    // 0x180910003: add r8, rdx
    r8 = t250;

    // 0x18091000b: sub rdx, r8
    rdx = v11052;

    // 0x18091000e: add rdx, rcx
    rdx = t251;

    // 0x180910015: add rax, r10
    rax = t252;

    // 0x180910018: add rax, r12
    rax = t253;

    // 0x18091001b: add rax, rsi
    rax = v11102;

    // 0x18091001e: add rax, rdi
    rax = t254;

    // 0x180910021: add rax, r8
    rax = v11118;

    // 0x180910024: add rax, rdx
    rax = v11126;

    // 0x180910027: mov rcx, rax
    rcx = v11134;

    // 0x180910034: add rax, rcx
    rax = t255;

    // 0x180910037: add rax, qword ptr [rbp - 0x28]
    rax = t256;

    // 0x18091003b: mov r12, r11
    r12 = v10770;

    // 0x180910045: pop rbp
    rbp = v6494;

    // 0x1803d5565: mov rsp, r12
    rsp = v11162;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9817;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10014;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10309;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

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
    rbx = v10409;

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

    // 0x180043fc2: mov rsi, r8
    rsi = v11196;

    // 0x180043fc5: mov ebp, edx
    rbp = t257;

    // 0x180043fc7: mov rbx, rcx
    rbx = v11204;

    // 0x180043fd4: mov rdx, r8
    rdx = v11196;

    // 0x180043fd7: imul rdx, rax
    rdx = t258;

    // 0x180043fdb: mov r15, rdx
    r15 = v11383;

    // 0x180043fde: shr r15, 0x20
    r15 = t259;

    // 0x180043fe2: mov rcx, rdx
    rcx = v11383;

    // 0x180043fe5: shr rcx, 0x3c
    rcx = t260;

    // 0x180043fe9: shr r15, cl
    r15 = t261;

    // 0x180043fec: xor r15, rdx
    r15 = t262;

    // 0x180043fef: imul r15, rax
    r15 = t263;

    // 0x180043ff3: xor r15, r8
    r15 = t264;

    // 0x180043ff6: lea rdi, [rbx + 0x28]
    rdi = 0x1d8;

    // 0x180044004: imul rax, r15
    rax = t265;

    // 0x180044012: xor rcx, r8
    rcx = t266;

    // 0x180044015: xor rcx, rax
    rcx = t267;

    // 0x180044022: imul rax, r15
    rax = t268;

    // 0x18004402d: sub r8, rax
    r8 = t269;

    // 0x180044030: mov rdx, rdi
    rdx = v11430;

    // 0x180044033: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t270;
    *(uint8_t*)0x7fff001fee4e = t271;
    *(uint8_t*)0x7fff001fee4d = t272;
    *(uint8_t*)0x7fff001fee4c = t273;
    *(uint8_t*)0x7fff001fee4b = t274;
    *(uint8_t*)0x7fff001fee4a = t275;
    *(uint8_t*)0x7fff001fee49 = t276;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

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
    *(uint8_t*)0x7fff001fee7f = t277;
    *(uint8_t*)0x7fff001fee7e = t278;
    *(uint8_t*)0x7fff001fee7d = t279;
    *(uint8_t*)0x7fff001fee7c = t280;
    *(uint8_t*)0x7fff001fee7b = t281;
    *(uint8_t*)0x7fff001fee7a = t282;
    *(uint8_t*)0x7fff001fee79 = t283;
    *(uint64_t*)0x7fff001fee78 = v2050;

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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t284;
    *(uint8_t*)0x7fff001fee26 = t285;
    *(uint8_t*)0x7fff001fee25 = t286;
    *(uint8_t*)0x7fff001fee24 = t287;
    *(uint8_t*)0x7fff001fee23 = t288;
    *(uint8_t*)0x7fff001fee22 = t289;
    *(uint8_t*)0x7fff001fee21 = t290;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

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
    *(uint8_t*)0x7fff001feebf = t291;
    *(uint8_t*)0x7fff001feebe = t292;
    *(uint8_t*)0x7fff001feebd = t293;
    *(uint8_t*)0x7fff001feebc = t294;
    *(uint8_t*)0x7fff001feebb = t295;
    *(uint8_t*)0x7fff001feeba = t296;
    *(uint8_t*)0x7fff001feeb9 = t297;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t298;
    *(uint8_t*)0x7fff001feec6 = t299;
    *(uint8_t*)0x7fff001feec5 = t300;
    *(uint8_t*)0x7fff001feec4 = t301;
    *(uint8_t*)0x7fff001feec3 = t302;
    *(uint8_t*)0x7fff001feec2 = t303;
    *(uint8_t*)0x7fff001feec1 = t304;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t305;
    *(uint8_t*)0x7fff001feee6 = t306;
    *(uint8_t*)0x7fff001feee5 = t307;
    *(uint8_t*)0x7fff001feee4 = t308;
    *(uint8_t*)0x7fff001feee3 = t309;
    *(uint8_t*)0x7fff001feee2 = t310;
    *(uint8_t*)0x7fff001feee1 = t311;
    *(uint64_t*)0x7fff001feee0 = v2055;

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
    *(uint8_t*)0x7fff001feeff = t312;
    *(uint8_t*)0x7fff001feefe = t313;
    *(uint8_t*)0x7fff001feefd = t314;
    *(uint8_t*)0x7fff001feefc = t315;
    *(uint8_t*)0x7fff001feefb = t316;
    *(uint8_t*)0x7fff001feefa = t317;
    *(uint8_t*)0x7fff001feef9 = t318;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t319;
    *(uint8_t*)0x7fff001fef0e = t320;
    *(uint8_t*)0x7fff001fef0d = t321;
    *(uint8_t*)0x7fff001fef0c = t322;
    *(uint8_t*)0x7fff001fef0b = t323;
    *(uint8_t*)0x7fff001fef0a = t324;
    *(uint8_t*)0x7fff001fef09 = t325;
    *(uint64_t*)0x7fff001fef08 = v2051;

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
    *(uint8_t*)0x7fff001fef37 = t326;
    *(uint8_t*)0x7fff001fef36 = t327;
    *(uint8_t*)0x7fff001fef35 = t328;
    *(uint8_t*)0x7fff001fef34 = t329;
    *(uint8_t*)0x7fff001fef33 = t330;
    *(uint8_t*)0x7fff001fef32 = t331;
    *(uint8_t*)0x7fff001fef31 = t332;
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
    *(uint8_t*)0x7fff001fef67 = t333;
    *(uint8_t*)0x7fff001fef66 = t334;
    *(uint8_t*)0x7fff001fef65 = t335;
    *(uint8_t*)0x7fff001fef64 = t336;
    *(uint8_t*)0x7fff001fef63 = t337;
    *(uint8_t*)0x7fff001fef62 = t338;
    *(uint8_t*)0x7fff001fef61 = t339;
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
    *(uint8_t*)0x7fff001fef7f = t340;
    *(uint8_t*)0x7fff001fef7e = t341;
    *(uint8_t*)0x7fff001fef7d = t342;
    *(uint8_t*)0x7fff001fef7c = t343;
    *(uint8_t*)0x7fff001fef7b = t344;
    *(uint8_t*)0x7fff001fef7a = t345;
    *(uint8_t*)0x7fff001fef79 = t346;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t347;
    *(uint8_t*)0x7fff001fefbe = t348;
    *(uint8_t*)0x7fff001fefbd = t349;
    *(uint8_t*)0x7fff001fefbc = t350;
    *(uint8_t*)0x7fff001fefbb = t351;
    *(uint8_t*)0x7fff001fefba = t352;
    *(uint8_t*)0x7fff001fefb9 = t353;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039f211: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180021ffc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18002200d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810abb85: push rbp
    *(uint8_t*)0x7fff001fee37 = t347;
    *(uint8_t*)0x7fff001fee36 = t348;
    *(uint8_t*)0x7fff001fee35 = t349;
    *(uint8_t*)0x7fff001fee34 = t350;
    *(uint8_t*)0x7fff001fee33 = t351;
    *(uint8_t*)0x7fff001fee32 = t352;
    *(uint8_t*)0x7fff001fee31 = t353;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810abbba: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb7c8f35a7ca6c0d6;

    // 0x1810abbcf: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x39748120155bcf82;

    // 0x1810abbd6: mov dword ptr [rbp - 8], edi
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x1810abbea: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x39748120155bcf81;

    // 0x1810abbf5: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v2863;

    // 0x1810abc74: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3016;

    // 0x1810abcd9: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v2796;

    // 0x1810abce9: imul ecx, dword ptr [r15 + 0xf0]
    *(bytes<0>*)<sym> = t354;

    // 0x1810abcf1: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t355;
    *(uint8_t*)0x7fff001fed6e = t356;
    *(uint8_t*)0x7fff001fed6d = t357;
    *(uint8_t*)0x7fff001fed6c = t358;
    *(uint8_t*)0x7fff001fed6b = t359;
    *(uint8_t*)0x7fff001fed6a = t360;
    *(uint8_t*)0x7fff001fed69 = t361;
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
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1810abdc1: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3447;

    // 0x1810abdc9: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t362;
    *(uint8_t*)0x7fff001fed96 = t363;
    *(uint8_t*)0x7fff001fed95 = t364;
    *(uint8_t*)0x7fff001fed94 = t365;
    *(uint8_t*)0x7fff001fed93 = t366;
    *(uint8_t*)0x7fff001fed92 = t367;
    *(uint8_t*)0x7fff001fed91 = t368;
    *(uint64_t*)0x7fff001fed90 = v3460;

    // 0x1810abdd4: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t369;
    *(uint8_t*)0x7fff001fed9e = t370;
    *(uint8_t*)0x7fff001fed9d = t371;
    *(uint8_t*)0x7fff001fed9c = t372;
    *(uint8_t*)0x7fff001fed9b = t373;
    *(uint8_t*)0x7fff001fed9a = t374;
    *(uint8_t*)0x7fff001fed99 = t375;
    *(uint64_t*)0x7fff001fed98 = v3473;

    // 0x1810abddf: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3486;

    // 0x1810abdea: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t376;
    *(uint8_t*)0x7fff001fedf6 = t377;
    *(uint8_t*)0x7fff001fedf5 = t378;
    *(uint8_t*)0x7fff001fedf4 = t379;
    *(uint8_t*)0x7fff001fedf3 = t380;
    *(uint8_t*)0x7fff001fedf2 = t381;
    *(uint8_t*)0x7fff001fedf1 = t382;
    *(uint64_t*)0x7fff001fedf0 = v3499;

    // 0x1810abdf5: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t383;
    *(uint8_t*)0x7fff001fed86 = t384;
    *(uint8_t*)0x7fff001fed85 = t385;
    *(uint8_t*)0x7fff001fed84 = t386;
    *(uint8_t*)0x7fff001fed83 = t387;
    *(uint8_t*)0x7fff001fed82 = t388;
    *(uint8_t*)0x7fff001fed81 = t389;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4400;

    // 0x1810ac1d0: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4678;

    // 0x1810ac21a: cmp rbx, rax
    *(bytes<0>*)<sym> = t390;

    // 0x1810ac22f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4783;

    // 0x1810ac272: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t391;
    *(uint8_t*)0x7fff001feda6 = t392;
    *(uint8_t*)0x7fff001feda5 = t393;
    *(uint8_t*)0x7fff001feda4 = t394;
    *(uint8_t*)0x7fff001feda3 = t395;
    *(uint8_t*)0x7fff001feda2 = t396;
    *(uint8_t*)0x7fff001feda1 = t397;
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
    *(bytes<0>*)<sym> = t398;

    // 0x1810ac40f: and r9d, eax
    *(bytes<0>*)<sym> = t399;

    // 0x1810ac412: sub r15d, r9d
    *(bytes<0>*)<sym> = t400;

    // 0x1810ac42b: cmp rcx, r8
    *(bytes<0>*)<sym> = t401;

    // 0x1810ac432: mov qword ptr [r14], rax
    *(uint64_t*)0x7fff001fee40 = v5431;

    // 0x1810ac435: adc r15d, 0
    *(bytes<0>*)<sym> = t402;

    // 0x1810ac439: mov qword ptr [r14 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t403;
    *(uint8_t*)0x7fff001fee7e = t404;
    *(uint8_t*)0x7fff001fee7d = t405;
    *(uint8_t*)0x7fff001fee7c = t406;
    *(uint8_t*)0x7fff001fee7b = t407;
    *(uint8_t*)0x7fff001fee7a = t408;
    *(uint8_t*)0x7fff001fee79 = t409;
    *(uint64_t*)0x7fff001fee78 = v5267;

    // 0x1810ac446: cmp r14, rcx
    *(bytes<0>*)<sym> = t410;

    // 0x1810ac469: sub r8d, r9d
    *(bytes<0>*)<sym> = t411;

    // 0x1810ac4f1: or r8d, r10d
    *(bytes<0>*)<sym> = t412;

    // 0x1810ac4f4: cmp rdx, r14
    *(bytes<0>*)<sym> = t413;

    // 0x1810ac4f7: adc r15d, r10d
    *(bytes<0>*)<sym> = t414;

    // 0x1810ac4fa: sub r15d, r9d
    *(bytes<0>*)<sym> = t415;

    // 0x1810ac500: cmp rdx, rax
    *(bytes<0>*)<sym> = t416;

    // 0x1810ac503: sbb r15d, r8d
    *(bytes<0>*)<sym> = t417;

    // 0x1810ac50a: mov qword ptr [rdx + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t418;
    *(uint8_t*)0x7fff001feebe = t419;
    *(uint8_t*)0x7fff001feebd = t420;
    *(uint8_t*)0x7fff001feebc = t421;
    *(uint8_t*)0x7fff001feebb = t422;
    *(uint8_t*)0x7fff001feeba = t423;
    *(uint8_t*)0x7fff001feeb9 = t424;
    *(uint64_t*)0x7fff001feeb8 = v5579;

    // 0x1810ac547: mov qword ptr [rdx + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t425;
    *(uint8_t*)0x7fff001feec6 = t426;
    *(uint8_t*)0x7fff001feec5 = t427;
    *(uint8_t*)0x7fff001feec4 = t428;
    *(uint8_t*)0x7fff001feec3 = t429;
    *(uint8_t*)0x7fff001feec2 = t430;
    *(uint8_t*)0x7fff001feec1 = t431;
    *(uint64_t*)0x7fff001feec0 = v5834;

    // 0x1810ac573: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5875;

    // 0x1810ac5b8: mov qword ptr [rcx + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v5963;

    // 0x1810ac672: mov qword ptr [rcx + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t432;
    *(uint8_t*)0x7fff001fefb6 = t433;
    *(uint8_t*)0x7fff001fefb5 = t434;
    *(uint8_t*)0x7fff001fefb4 = t435;
    *(uint8_t*)0x7fff001fefb3 = t436;
    *(uint8_t*)0x7fff001fefb2 = t437;
    *(uint8_t*)0x7fff001fefb1 = t438;
    *(uint64_t*)0x7fff001fefb0 = v6126;

    // 0x1810ac6ab: mov qword ptr [rcx + 0x190], r10
    *(uint64_t*)0x7fff001fefd0 = v6181;

    // 0x1810ac6df: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6252;

    // 0x1810ac73a: mov qword ptr [r8 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v6341;

    // 0x18090f153: push rbp
    *(uint8_t*)0x7fff001fee37 = t439;
    *(uint8_t*)0x7fff001fee36 = t440;
    *(uint8_t*)0x7fff001fee35 = t441;
    *(uint8_t*)0x7fff001fee34 = t442;
    *(uint8_t*)0x7fff001fee33 = t443;
    *(uint8_t*)0x7fff001fee32 = t444;
    *(uint8_t*)0x7fff001fee31 = t445;
    *(uint64_t*)0x7fff001fee30 = v6494;

    // 0x18090f219: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t446;
    *(uint8_t*)0x7fff001fedb6 = t447;
    *(uint8_t*)0x7fff001fedb5 = t448;
    *(uint8_t*)0x7fff001fedb4 = t449;
    *(uint8_t*)0x7fff001fedb3 = t450;
    *(uint8_t*)0x7fff001fedb2 = t451;
    *(uint8_t*)0x7fff001fedb1 = t452;
    *(uint64_t*)0x7fff001fedb0 = v6601;

    // 0x18090f28d: cmp r11, rcx
    *(bytes<0>*)<sym> = t453;

    // 0x18090f298: and ecx, ebx
    *(bytes<0>*)<sym> = t454;

    // 0x18090f29a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t455;
    *(uint8_t*)0x7fff001fede6 = t456;
    *(uint8_t*)0x7fff001fede5 = t457;
    *(uint8_t*)0x7fff001fede4 = t458;
    *(uint8_t*)0x7fff001fede3 = t459;
    *(uint8_t*)0x7fff001fede2 = t460;
    *(uint8_t*)0x7fff001fede1 = t461;
    *(uint64_t*)0x7fff001fede0 = v6847;

    // 0x18090f2ac: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x65ae0a1b08d7913b;

    // 0x18090f2b2: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18090f2c2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x65ae0a1b08d7913c;

    // 0x18090f2cc: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6904;

    // 0x18090f2e2: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v6943;

    // 0x18090f30f: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xfc;
    *(uint8_t*)0x7fff001fed7e = 0x93;
    *(uint8_t*)0x7fff001fed7d = 0xf0;
    *(uint8_t*)0x7fff001fed7c = 0x70;
    *(uint8_t*)0x7fff001fed7b = 0xef;
    *(uint8_t*)0x7fff001fed7a = 0xf6;
    *(uint8_t*)0x7fff001fed79 = 0x21;
    *(uint64_t*)0x7fff001fed78 = v7003;

    // 0x18090f31f: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xff;
    *(uint8_t*)0x7fff001fed26 = 0xff;
    *(uint8_t*)0x7fff001fed25 = 0xff;
    *(uint8_t*)0x7fff001fed24 = 0xfe;
    *(uint8_t*)0x7fff001fed23 = 0x80;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x49;
    *(uint64_t*)0x7fff001fed20 = v7023;

    // 0x18090f329: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x3;
    *(uint8_t*)0x7fff001fed86 = 0x6c;
    *(uint8_t*)0x7fff001fed85 = 0xf;
    *(uint8_t*)0x7fff001fed84 = 0x8d;
    *(uint8_t*)0x7fff001fed83 = 0x90;
    *(uint8_t*)0x7fff001fed82 = 0xa;
    *(uint8_t*)0x7fff001fed81 = 0x27;
    *(uint64_t*)0x7fff001fed80 = v7044;

    // 0x18090f338: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t462;
    *(uint8_t*)0x7fff001fed8e = t463;
    *(uint8_t*)0x7fff001fed8d = t464;
    *(uint8_t*)0x7fff001fed8c = t465;
    *(uint8_t*)0x7fff001fed8b = t466;
    *(uint8_t*)0x7fff001fed8a = t467;
    *(uint8_t*)0x7fff001fed89 = t468;
    *(uint64_t*)0x7fff001fed88 = v7065;

    // 0x18090f34c: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xcd;
    *(uint8_t*)0x7fff001fed4e = 0x83;
    *(uint8_t*)0x7fff001fed4d = 0x29;
    *(uint8_t*)0x7fff001fed4c = 0x78;
    *(uint8_t*)0x7fff001fed4b = 0xff;
    *(uint8_t*)0x7fff001fed4a = 0xa9;
    *(uint8_t*)0x7fff001fed49 = 0x7;
    *(uint64_t*)0x7fff001fed48 = v7086;

    // 0x18090f356: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x32;
    *(uint8_t*)0x7fff001fed5e = 0x7c;
    *(uint8_t*)0x7fff001fed5d = 0xd6;
    *(uint8_t*)0x7fff001fed5c = 0x85;
    *(uint8_t*)0x7fff001fed5b = 0x80;
    *(uint8_t*)0x7fff001fed5a = 0x57;
    *(uint8_t*)0x7fff001fed59 = 0x42;
    *(uint64_t*)0x7fff001fed58 = v7104;

    // 0x18090f365: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t469;
    *(uint8_t*)0x7fff001fed66 = t470;
    *(uint8_t*)0x7fff001fed65 = t471;
    *(uint8_t*)0x7fff001fed64 = t472;
    *(uint8_t*)0x7fff001fed63 = t473;
    *(uint8_t*)0x7fff001fed62 = t474;
    *(uint8_t*)0x7fff001fed61 = t475;
    *(uint64_t*)0x7fff001fed60 = v7125;

    // 0x18090f374: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7144;

    // 0x18090f382: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7159;

    // 0x18090f39f: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090f3ac: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x2f;
    *(uint8_t*)0x7fff001fedae = 0x8d;
    *(uint8_t*)0x7fff001fedad = 0xb4;
    *(uint8_t*)0x7fff001fedac = 0xc;
    *(uint8_t*)0x7fff001fedab = 0xfb;
    *(uint8_t*)0x7fff001fedaa = 0xd6;
    *(uint8_t*)0x7fff001feda9 = 0x4f;
    *(uint64_t*)0x7fff001feda8 = v7208;

    // 0x18090f3b8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t476;
    *(uint8_t*)0x7fff001fee0e = t477;
    *(uint8_t*)0x7fff001fee0d = t478;
    *(uint8_t*)0x7fff001fee0c = t479;
    *(uint8_t*)0x7fff001fee0b = t480;
    *(uint8_t*)0x7fff001fee0a = t481;
    *(uint8_t*)0x7fff001fee09 = t482;
    *(uint64_t*)0x7fff001fee08 = v7221;

    // 0x18090f3c4: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t483;
    *(uint8_t*)0x7fff001fed3e = t484;
    *(uint8_t*)0x7fff001fed3d = t485;
    *(uint8_t*)0x7fff001fed3c = t486;
    *(uint8_t*)0x7fff001fed3b = t487;
    *(uint8_t*)0x7fff001fed3a = t488;
    *(uint8_t*)0x7fff001fed39 = t489;
    *(uint64_t*)0x7fff001fed38 = v7234;

    // 0x18090f3d3: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v6484;

    // 0x18090f3da: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t490;
    *(uint8_t*)0x7fff001fed2e = t491;
    *(uint8_t*)0x7fff001fed2d = t492;
    *(uint8_t*)0x7fff001fed2c = t493;
    *(uint8_t*)0x7fff001fed2b = t494;
    *(uint8_t*)0x7fff001fed2a = t495;
    *(uint8_t*)0x7fff001fed29 = t496;
    *(uint64_t*)0x7fff001fed28 = v7247;

    // 0x18090f3f3: mov word ptr [rdx + rax], cx
    *(uint16_t*)0x7fff001feddc = 0x2e1e;

    // 0x18090f40a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf9a9a6c783db9564;

    // 0x18090f410: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7311;

    // 0x18090f443: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x68;

    // 0x18090f4be: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x51;
    *(uint8_t*)0x7fff001fedc6 = 0xf2;
    *(uint8_t*)0x7fff001fedc5 = 0x43;
    *(uint8_t*)0x7fff001fedc4 = 0x94;
    *(uint8_t*)0x7fff001fedc3 = 0x9;
    *(uint8_t*)0x7fff001fedc2 = 0xa6;
    *(uint8_t*)0x7fff001fedc1 = 0x1d;
    *(uint64_t*)0x7fff001fedc0 = v7398;

    // 0x18090f545: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x35030f40250e480;

    // 0x18090f559: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7714;

    // 0x18090f5b9: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t497;
    *(uint8_t*)0x7fff001fed36 = t498;
    *(uint8_t*)0x7fff001fed35 = t499;
    *(uint8_t*)0x7fff001fed34 = t500;
    *(uint8_t*)0x7fff001fed33 = t501;
    *(uint8_t*)0x7fff001fed32 = t502;
    *(uint8_t*)0x7fff001fed31 = t503;
    *(uint64_t*)0x7fff001fed30 = v7837;

    // 0x18090f644: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v8000;

    // 0x18090f657: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0x6073063a;

    // 0x18090f68a: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8076;

    // 0x18090f6d7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xeb7610683adf7aaf;

    // 0x18090f6ea: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8183;

    // 0x18090f71d: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x10;
    *(uint8_t*)0x7fff001fed46 = 0xfa;
    *(uint8_t*)0x7fff001fed45 = 0x9a;
    *(uint8_t*)0x7fff001fed44 = 0xf;
    *(uint8_t*)0x7fff001fed43 = 0xdb;
    *(uint8_t*)0x7fff001fed42 = 0xe5;
    *(uint8_t*)0x7fff001fed41 = 0x2b;
    *(uint64_t*)0x7fff001fed40 = v8252;

    // 0x18090f7f8: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7708;

    // 0x18090f82d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090f85f: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8633;

    // 0x18090f8b3: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x48;
    *(uint8_t*)0x7fff001fed96 = 0xd5;
    *(uint8_t*)0x7fff001fed95 = 0x2a;
    *(uint8_t*)0x7fff001fed94 = 0x78;
    *(uint8_t*)0x7fff001fed93 = 0x83;
    *(uint8_t*)0x7fff001fed92 = 0xd7;
    *(uint8_t*)0x7fff001fed91 = 0xc9;
    *(uint64_t*)0x7fff001fed90 = v8748;

    // 0x18090f8c1: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0xce;
    *(uint8_t*)0x7fff001fedce = 0x60;
    *(uint8_t*)0x7fff001fedcd = 0x7c;
    *(uint8_t*)0x7fff001fedcc = 0x42;
    *(uint8_t*)0x7fff001fedcb = 0x2c;
    *(uint8_t*)0x7fff001fedca = 0x1c;
    *(uint8_t*)0x7fff001fedc9 = 0x65;
    *(uint64_t*)0x7fff001fedc8 = v8064;

    // 0x18090f8cc: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t504;
    *(uint8_t*)0x7fff001fedfe = t505;
    *(uint8_t*)0x7fff001fedfd = t506;
    *(uint8_t*)0x7fff001fedfc = t507;
    *(uint8_t*)0x7fff001fedfb = t508;
    *(uint8_t*)0x7fff001fedfa = t509;
    *(uint8_t*)0x7fff001fedf9 = t510;
    *(uint64_t*)0x7fff001fedf8 = v8669;

    // 0x18090f8e4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8815;

    // 0x18090f96a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8974;

    // 0x18090f981: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb55837d90fb6e623;

    // 0x18090f9c8: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc602015c5c8e554e;

    // 0x18090f9fd: mov dword ptr [r9 + rcx], r13d
    *(uint8_t*)0x7fff001feddf = 0x60;
    *(uint8_t*)0x7fff001fedde = 0x73;
    *(uint8_t*)0x7fff001feddd = 0x6;
    *(uint8_t*)0x7fff001feddc = 0x3a;
    *(uint32_t*)0x7fff001feddc = 0x6073063a;

    // 0x18090fa15: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe870d7c3243f9909;

    // 0x18090fa27: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9200;

    // 0x18090fa5a: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0xe8;
    *(uint8_t*)0x7fff001fedf6 = 0x19;
    *(uint8_t*)0x7fff001fedf5 = 0xb7;
    *(uint8_t*)0x7fff001fedf4 = 0x76;
    *(uint8_t*)0x7fff001fedf3 = 0x70;
    *(uint8_t*)0x7fff001fedf2 = 0xb;
    *(uint8_t*)0x7fff001fedf1 = 0x5f;
    *(uint64_t*)0x7fff001fedf0 = v9271;

    // 0x18090fabb: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t511;
    *(uint8_t*)0x7fff001fedfe = t512;
    *(uint8_t*)0x7fff001fedfd = t513;
    *(uint8_t*)0x7fff001fedfc = t514;
    *(uint8_t*)0x7fff001fedfb = t515;
    *(uint8_t*)0x7fff001fedfa = t516;
    *(uint8_t*)0x7fff001fedf9 = t517;
    *(uint64_t*)0x7fff001fedf8 = v9403;

    // 0x18090fb80: and r9d, r12d
    *(bytes<0>*)<sym> = t518;

    // 0x18090fb83: cmp rcx, r13
    *(bytes<0>*)<sym> = t519;

    // 0x18090fb86: adc r8d, r14d
    *(bytes<0>*)<sym> = t520;

    // 0x18090fb8c: cmp rcx, rax
    *(bytes<0>*)<sym> = t521;

    // 0x18090fb8f: sbb r8d, r9d
    *(bytes<0>*)<sym> = t522;

    // 0x18090fbe0: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9788;

    // 0x18090fc45: cmp rax, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090fccb: and r12d, 0x49ef0
    *(bytes<0>*)<sym> = t523;

    // 0x18090fcd5: cmp r11, r15
    *(bytes<0>*)<sym> = t524;

    // 0x18090fcdc: or r13d, r12d
    *(bytes<0>*)<sym> = t525;

    // 0x18090fcdf: cmp r15, rsi
    *(bytes<0>*)<sym> = t526;

    // 0x18090fcf8: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t527;
    *(uint8_t*)0x7fff001fee0e = t528;
    *(uint8_t*)0x7fff001fee0d = t529;
    *(uint8_t*)0x7fff001fee0c = t530;
    *(uint8_t*)0x7fff001fee0b = t531;
    *(uint8_t*)0x7fff001fee0a = t532;
    *(uint8_t*)0x7fff001fee09 = t533;
    *(uint64_t*)0x7fff001fee08 = v10122;

    // 0x18090fd03: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = t527;
    *(uint8_t*)0x7fff001fee46 = t528;
    *(uint8_t*)0x7fff001fee45 = t529;
    *(uint8_t*)0x7fff001fee44 = t530;
    *(uint8_t*)0x7fff001fee43 = t531;
    *(uint8_t*)0x7fff001fee42 = t532;
    *(uint8_t*)0x7fff001fee41 = t533;
    *(uint64_t*)0x7fff001fee40 = v10122;

    // 0x18090fd06: mov qword ptr [rax + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t534;
    *(uint8_t*)0x7fff001fee7e = t535;
    *(uint8_t*)0x7fff001fee7d = t536;
    *(uint8_t*)0x7fff001fee7c = t537;
    *(uint8_t*)0x7fff001fee7b = t538;
    *(uint8_t*)0x7fff001fee7a = t539;
    *(uint8_t*)0x7fff001fee79 = t540;
    *(uint64_t*)0x7fff001fee78 = v9817;

    // 0x18090fd0a: adc r14d, 0
    *(bytes<0>*)<sym> = t541;

    // 0x18090fd0e: mov qword ptr [rax + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x1;
    *(uint64_t*)0x7fff001feeb8 = v10014;

    // 0x18090fd12: sub r14d, r13d
    *(bytes<0>*)<sym> = t542;

    // 0x18090fd15: add r14d, 0x24f78
    *(bytes<0>*)<sym> = t543;

    // 0x18090fd65: mov qword ptr [rax + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t544;
    *(uint8_t*)0x7fff001feec6 = t545;
    *(uint8_t*)0x7fff001feec5 = t546;
    *(uint8_t*)0x7fff001feec4 = t547;
    *(uint8_t*)0x7fff001feec3 = t548;
    *(uint8_t*)0x7fff001feec2 = t549;
    *(uint8_t*)0x7fff001feec1 = t550;
    *(uint64_t*)0x7fff001feec0 = v10309;

    // 0x18090fdc6: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t551;
    *(uint8_t*)0x7fff001fef36 = t552;
    *(uint8_t*)0x7fff001fef35 = t553;
    *(uint8_t*)0x7fff001fef34 = t554;
    *(uint8_t*)0x7fff001fef33 = t555;
    *(uint8_t*)0x7fff001fef32 = t556;
    *(uint8_t*)0x7fff001fef31 = t557;
    *(uint64_t*)0x7fff001fef30 = v10409;

    // 0x18090fef7: mov qword ptr [r9 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t558;
    *(uint8_t*)0x7fff001fefde = t559;
    *(uint8_t*)0x7fff001fefdd = t560;
    *(uint8_t*)0x7fff001fefdc = t561;
    *(uint8_t*)0x7fff001fefdb = t562;
    *(uint8_t*)0x7fff001fefda = t563;
    *(uint8_t*)0x7fff001fefd9 = t564;
    *(uint64_t*)0x7fff001fefd8 = v10762;

    // 0x18090ffb6: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t565;
    *(uint8_t*)0x7fff001fefe6 = t566;
    *(uint8_t*)0x7fff001fefe5 = t567;
    *(uint8_t*)0x7fff001fefe4 = t568;
    *(uint8_t*)0x7fff001fefe3 = t569;
    *(uint8_t*)0x7fff001fefe2 = t570;
    *(uint8_t*)0x7fff001fefe1 = t571;
    *(uint64_t*)0x7fff001fefe0 = v10989;

    // 0x1803d5568: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x55;
    *(uint64_t*)0x7fff001fee38 = 0x1803d556d;

    // 0x1803d5575: call 0x180043fb2
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x55;
    *(uint64_t*)0x7fff001feff8 = 0x1803d557a;

    // 0x180043fb2: push r15
    *(uint8_t*)0x7fff001feff7 = t572;
    *(uint8_t*)0x7fff001feff6 = t573;
    *(uint8_t*)0x7fff001feff5 = t574;
    *(uint8_t*)0x7fff001feff4 = t575;
    *(uint8_t*)0x7fff001feff3 = t576;
    *(uint8_t*)0x7fff001feff2 = t577;
    *(uint8_t*)0x7fff001feff1 = t578;
    *(uint64_t*)0x7fff001feff0 = v11212;

    // 0x180043fb4: push r14
    *(uint8_t*)0x7fff001fefef = t579;
    *(uint8_t*)0x7fff001fefee = t580;
    *(uint8_t*)0x7fff001fefed = t581;
    *(uint8_t*)0x7fff001fefec = t582;
    *(uint8_t*)0x7fff001fefeb = t583;
    *(uint8_t*)0x7fff001fefea = t584;
    *(uint8_t*)0x7fff001fefe9 = t585;
    *(uint64_t*)0x7fff001fefe8 = v11216;

    // 0x180043fb6: push r13
    *(uint8_t*)0x7fff001fefe7 = t586;
    *(uint8_t*)0x7fff001fefe6 = t587;
    *(uint8_t*)0x7fff001fefe5 = t588;
    *(uint8_t*)0x7fff001fefe4 = t589;
    *(uint8_t*)0x7fff001fefe3 = t590;
    *(uint8_t*)0x7fff001fefe2 = t591;
    *(uint8_t*)0x7fff001fefe1 = t592;
    *(uint64_t*)0x7fff001fefe0 = v11236;

    // 0x180043fb8: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v11226;

    // 0x180043fba: push rsi
    *(uint8_t*)0x7fff001fefd7 = t593;
    *(uint8_t*)0x7fff001fefd6 = t594;
    *(uint8_t*)0x7fff001fefd5 = t595;
    *(uint8_t*)0x7fff001fefd4 = t596;
    *(uint8_t*)0x7fff001fefd3 = t597;
    *(uint8_t*)0x7fff001fefd2 = t598;
    *(uint8_t*)0x7fff001fefd1 = t599;
    *(uint64_t*)0x7fff001fefd0 = v11232;

    // 0x180043fbb: push rdi
    *(uint8_t*)0x7fff001fefcf = t600;
    *(uint8_t*)0x7fff001fefce = t601;
    *(uint8_t*)0x7fff001fefcd = t602;
    *(uint8_t*)0x7fff001fefcc = t603;
    *(uint8_t*)0x7fff001fefcb = t604;
    *(uint8_t*)0x7fff001fefca = t605;
    *(uint8_t*)0x7fff001fefc9 = t606;
    *(uint64_t*)0x7fff001fefc8 = v11190;

    // 0x180043fbc: push rbp
    *(uint8_t*)0x7fff001fefc7 = t607;
    *(uint8_t*)0x7fff001fefc6 = t608;
    *(uint8_t*)0x7fff001fefc5 = t609;
    *(uint8_t*)0x7fff001fefc4 = t610;
    *(uint8_t*)0x7fff001fefc3 = t611;
    *(uint8_t*)0x7fff001fefc2 = t612;
    *(uint8_t*)0x7fff001fefc1 = t613;
    *(uint64_t*)0x7fff001fefc0 = v11246;

    // 0x180043fbd: push rbx
    *(uint8_t*)0x7fff001fefbf = t614;
    *(uint8_t*)0x7fff001fefbe = t615;
    *(uint8_t*)0x7fff001fefbd = t616;
    *(uint8_t*)0x7fff001fefbc = t617;
    *(uint8_t*)0x7fff001fefbb = t618;
    *(uint8_t*)0x7fff001fefba = t619;
    *(uint8_t*)0x7fff001fefb9 = t620;
    *(uint64_t*)0x7fff001fefb8 = v11224;

    // 0x180043fc5: mov ebp, edx
    *(bytes<0>*)<sym> = t621;

    // 0x180044033: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x4;
    *(uint8_t*)0x7fff001fef89 = 0x40;
    *(uint64_t*)0x7fff001fef88 = 0x180044036;

    // 0x76578f2b551586ac: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t622;
    *(uint8_t*)0x726eab5364146263 = t622;

    // 0x76578f2b551586ae: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t623;
    *(uint8_t*)0x726eab5364146263 = t623;

    // 0x76578f2b551586b0: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t624;
    *(uint8_t*)0x726eab5364146263 = t624;

    // 0x76578f2b551586b2: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t625;
    *(uint8_t*)0x726eab5364146263 = t625;

    // 0x76578f2b551586b4: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t626;
    *(uint8_t*)0x726eab5364146263 = t626;

    // 0x76578f2b551586b6: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t627;
    *(uint8_t*)0x726eab5364146263 = t627;

    // 0x76578f2b551586b8: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t628;
    *(uint8_t*)0x726eab5364146263 = t628;

    // 0x76578f2b551586ba: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t629;
    *(uint8_t*)0x726eab5364146263 = t629;

    // 0x76578f2b551586bc: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t630;
    *(uint8_t*)0x726eab5364146263 = t630;

    // 0x76578f2b551586be: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t631;
    *(uint8_t*)0x726eab5364146263 = t631;

    // 0x76578f2b551586c0: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t632;
    *(uint8_t*)0x726eab5364146263 = t632;

    // 0x76578f2b551586c2: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t633;
    *(uint8_t*)0x726eab5364146263 = t633;

    // 0x76578f2b551586c4: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t634;
    *(uint8_t*)0x726eab5364146263 = t634;

    // 0x76578f2b551586c6: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t635;
    *(uint8_t*)0x726eab5364146263 = t635;

    // 0x76578f2b551586c8: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t636;
    *(uint8_t*)0x726eab5364146263 = t636;

    // 0x76578f2b551586ca: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t637;
    *(uint8_t*)0x726eab5364146263 = t637;

    // 0x76578f2b551586cc: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t638;
    *(uint8_t*)0x726eab5364146263 = t638;

    // 0x76578f2b551586ce: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t639;
    *(uint8_t*)0x726eab5364146263 = t639;

    // 0x76578f2b551586d0: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t640;
    *(uint8_t*)0x726eab5364146263 = t640;

    // 0x76578f2b551586d2: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t641;
    *(uint8_t*)0x726eab5364146263 = t641;

    // 0x76578f2b551586d4: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t642;
    *(uint8_t*)0x726eab5364146263 = t642;

    // 0x76578f2b551586d6: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t643;
    *(uint8_t*)0x726eab5364146263 = t643;

    // 0x76578f2b551586d8: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t644;
    *(uint8_t*)0x726eab5364146263 = t644;

    // 0x76578f2b551586da: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t645;
    *(uint8_t*)0x726eab5364146263 = t645;

    // 0x76578f2b551586dc: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t646;
    *(uint8_t*)0x726eab5364146263 = t646;

    // 0x76578f2b551586de: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t647;
    *(uint8_t*)0x726eab5364146263 = t647;

    // 0x76578f2b551586e0: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t648;
    *(uint8_t*)0x726eab5364146263 = t648;

    // 0x76578f2b551586e2: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t649;
    *(uint8_t*)0x726eab5364146263 = t649;

    // 0x76578f2b551586e4: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t650;
    *(uint8_t*)0x726eab5364146263 = t650;

    // 0x76578f2b551586e6: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t651;
    *(uint8_t*)0x726eab5364146263 = t651;

    // 0x76578f2b551586e8: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t652;
    *(uint8_t*)0x726eab5364146263 = t652;

    // 0x76578f2b551586ea: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t653;
    *(uint8_t*)0x726eab5364146263 = t653;

    // 0x76578f2b551586ec: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t654;
    *(uint8_t*)0x726eab5364146263 = t654;

    // 0x76578f2b551586ee: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t655;
    *(uint8_t*)0x726eab5364146263 = t655;

    // 0x76578f2b551586f0: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t656;
    *(uint8_t*)0x726eab5364146263 = t656;

    // 0x76578f2b551586f2: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t657;
    *(uint8_t*)0x726eab5364146263 = t657;

    // 0x76578f2b551586f4: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t658;
    *(uint8_t*)0x726eab5364146263 = t658;

    // 0x76578f2b551586f6: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t659;
    *(uint8_t*)0x726eab5364146263 = t659;

    // 0x76578f2b551586f8: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t660;
    *(uint8_t*)0x726eab5364146263 = t660;

    // 0x76578f2b551586fa: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t661;
    *(uint8_t*)0x726eab5364146263 = t661;

    // 0x76578f2b551586fc: add byte ptr [rax], al
    *(uint8_t*)0x726eab5364146263 = t662;
    *(uint8_t*)0x726eab5364146263 = t662;
```
