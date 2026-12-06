# Devirtualized pseudocode — chain driver_1403c007a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c007a` |
| seed | `0x7a18f249ade074dd` |
| insns_emulated | `4000` |
| expected_insns | `816` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd257bc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1531 |
| raw mem_writes | 6850 |
| stmts after lifting | 3939 |
| constant-only writes before fold | 2084 |
| constant-only writes after fold  | 2084 |
| byte-stores coalesced | 227 |
| stmts killed by DCE | 1529 |
| CSE duplicate RHS avoided | 129 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd257be
```

## CSE common sub-expressions

```
    t1 = (v4584 ^ v4580)
    t2 = (v4586 * v4580)
    t3 = (v4597 >> 0x3c)
    t4 = (v4606 >> 0x20)
    t5 = (v4608 >> (zext<64>(extract<7:0>(v4599)) & 0x3f))
    t6 = (v4615 ^ v4593)
    t7 = (v4640 * v4580)
    t8 = (v4653 ^ v4651)
    t9 = (v4655 * v4651)
   t10 = (v4666 >> 0x3c)
   t11 = (v4675 >> 0x20)
   t12 = (v4677 >> (zext<64>(extract<7:0>(v4668)) & 0x3f))
   t13 = (v4684 ^ v4662)
   t14 = (v4691 * v4651)
   t15 = (v4698 ^ v4647)
   t16 = (v4711 ^ v4709)
   t17 = (v4713 * v4709)
   t18 = (v4724 >> 0x3c)
   t19 = (v4733 >> 0x20)
   t20 = (v4735 >> (zext<64>(extract<7:0>(v4726)) & 0x3f))
   t21 = (v4749 ^ v4702)
   t22 = (v4742 ^ v4720)
   t23 = (v4758 * v4709)
   t24 = (v4765 ^ v4647)
   t25 = (v4776 ^ v4769)
   t26 = (v4778 | v4751)
   t27 = (v4794 ^ v4792)
   t28 = (v4796 * v4792)
   t29 = (v4807 >> 0x3c)
   t30 = (v4816 >> 0x20)
   t31 = (v4818 >> (zext<64>(extract<7:0>(v4809)) & 0x3f))
   t32 = (v4825 ^ v4803)
   t33 = (v4832 * v4792)
   t34 = (v4839 ^ v4647)
   t35 = (v4850 ^ v4843)
   t36 = (v4852 | v4785)
   t37 = concat(0x0, ((v4883 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4889)
   t39 = (v4901 ^ v4899)
   t40 = (v4903 * v4899)
   t41 = (v4914 >> 0x3c)
   t42 = (v4923 >> 0x20)
   t43 = (v4925 >> (zext<64>(extract<7:0>(v4916)) & 0x3f))
   t44 = (v4932 ^ v4910)
   t45 = (v4939 * v4899)
   t46 = (v4946 ^ v4647)
   t47 = (v4957 - v4576)
   t48 = (v4981 + v4973)
   t49 = (v4993 ^ v4991)
   t50 = (v4995 * v4991)
   t51 = (v5006 >> 0x3c)
   t52 = (v5015 >> 0x20)
   t53 = (v5017 >> (zext<64>(extract<7:0>(v5008)) & 0x3f))
   t54 = (v5024 ^ v5002)
   t55 = (v5040 ^ v5038)
   t56 = (v5042 * v5038)
   t57 = (v5053 >> 0x3c)
   t58 = (v5062 >> 0x20)
   t59 = (v5064 >> (zext<64>(extract<7:0>(v5055)) & 0x3f))
   t60 = (v5031 * v4991)
   t61 = (v5071 ^ v5049)
   t62 = (v5082 * v5038)
   t63 = (v5078 ^ v5089)
   t64 = (v5102 ^ v5100)
   t65 = (v5104 * v5100)
   t66 = (v5115 >> 0x3c)
   t67 = (v5124 >> 0x20)
   t68 = (v5126 >> (zext<64>(extract<7:0>(v5117)) & 0x3f))
   t69 = (v5140 ^ v5093)
   t70 = (v5133 ^ v5111)
   t71 = (v5149 * v5100)
   t72 = (v5156 ^ v5089)
   t73 = (v5167 ^ v5160)
   t74 = (v5169 | v5142)
   t75 = (v5185 ^ v5183)
   t76 = (v5187 * v5183)
   t77 = (v5198 >> 0x3c)
   t78 = (v5207 >> 0x20)
   t79 = (v5209 >> (zext<64>(extract<7:0>(v5200)) & 0x3f))
   t80 = (v5216 ^ v5194)
   t81 = (v5223 * v5183)
   t82 = (v5230 ^ v5089)
   t83 = (v5241 ^ v5234)
   t84 = (v4983 * v4897)
   t85 = (v5278 - v5263)
   t86 = (v5243 | v5176)
   t87 = concat(0x0, ((v5316 == 1) ? 0x1 : 0x0))
   t88 = (v5333 ^ v5331)
   t89 = (v5335 * v5331)
   t90 = (v5346 >> 0x3c)
   t91 = (v5355 >> 0x20)
   t92 = (v5357 >> (zext<64>(extract<7:0>(v5348)) & 0x3f))
   t93 = (v5364 ^ v5342)
   t94 = (v5371 * v5331)
   t95 = (v5378 ^ v5089)
   t96 = (v5391 - v4576)
   t97 = (v5407 - v5263)
   t98 = (v5431 + v5423)
   t99 = (v5457 + v5263)
  t100 = (v5619 - v5629)
  t101 = (v5641 * v5674)
  t102 = (v5681 + v5633)
  t103 = (v5717 & v4582)
  t104 = (v5719 + v5719)
  t105 = (v5734 + v4582)
  t106 = (v5736 - v5726)
  t107 = (v5754 + v5526)
  t108 = (v5756 + 0x13249)
  t109 = (v5526 + v5754)
  t110 = (v5796 - v5798)
  t111 = (v5816 & v5814)
  t112 = (v5744 & v5814)
  t113 = (v5832 >> 0x27)
  t114 = (v4582 >> 0x26)
  t115 = zext<?>(v5848)
  t116 = zext<?>(v5864)
  t117 = (v5746 & v5814)
  t118 = zext<?>(v5888)
  t119 = zext<?>(v5897)
  t120 = (v5898 << 0x27)
  t121 = (v5873 - v5798)
  t122 = (v5913 + v5906)
  t123 = (v5929 + v5949)
  t124 = (v5941 - v5949)
  t125 = (v5961 * v5685)
  t126 = (v5969 + v5953)
  t127 = zext<?>(v5998)
  t128 = zext<?>(v6006)
  t129 = zext<?>(v6019)
  t130 = zext<?>(v6024)
  t131 = zext<?>(v6032)
  t132 = (v6058 >> 0x1a)
  t133 = zext<?>(v6067)
  t134 = zext<?>(v6070)
  t135 = zext<?>(v6078)
  t136 = zext<?>(v6081)
  t137 = concat(0x0, (((~(v6115) & ~(v6119)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v6150)
  t139 = zext<?>(v6166)
  t140 = zext<?>(v6175)
  t141 = (v6167 << 0x1a)
  t142 = (v5996 >> 0x34)
  t143 = zext<?>(v6213)
  t144 = concat(0x0, (((~(v6285) & ~(v6289)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v6334)
  t146 = zext<?>(v6343)
  t147 = concat(0x0, ((v6364 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v6368)
  t149 = zext<?>(v6376)
  t150 = zext<?>(v6384)
  t151 = zext<?>(v6393)
  t152 = zext<?>(v6410)
  t153 = (v6419 & v6190)
  t154 = (v6411 << 0x34)
  t155 = (v6421 | v6428)
  t156 = (v6462 - v6435)
  t157 = (v6479 | v6488)
  t158 = (v6464 * v6508)
  t159 = (v6515 + v6435)
  t160 = (v6542 * v6508)
  t161 = (v6573 - v6435)
  t162 = (v6575 * v6508)
  t163 = (v6583 + v6435)
  t164 = (v6481 * v6610)
  t165 = (v5382 + v6643)
  t166 = (v6673 + v6665)
  t167 = (v6813 * v4897)
  t168 = (v6803 - v6821)
  t169 = (v6832 + v6795)
  t170 = (v6852 + v6854)
  t171 = (v6856 + 0x13249)
  t172 = (v6888 + v6821)
  t173 = (v6912 + v6904)
  t174 = (v6914 + v6864)
  t175 = (v7134 * v7132)
  t176 = (v7140 >> 0x20)
  t177 = (v7149 >> 0x3c)
  t178 = (v7142 >> (zext<64>(extract<7:0>(v7151)) & 0x3f))
  t179 = concat(extract<63:8>(v7151), ((v7170 == 1) ? 0x1 : 0x0))
  t180 = concat(extract<63:8>(v6962), ((v7179 == 1) ? 0x1 : 0x0))
  t181 = concat(extract<63:8>(v6962), (((v7179 == 1) ? 0x1 : 0x0) | ((v7170 == 1) ? 0x1 : 0x0)))
  t182 = (v9506 ^ v9502)
  t183 = (v9508 * v9502)
  t184 = (v9519 >> 0x3c)
  t185 = (v9528 >> 0x20)
  t186 = (v9530 >> (zext<64>(extract<7:0>(v9521)) & 0x3f))
  t187 = (v9546 ^ v9544)
  t188 = (v9548 * v9544)
  t189 = (v9559 >> 0x3c)
  t190 = (v9568 >> 0x20)
  t191 = (v9570 >> (zext<64>(extract<7:0>(v9561)) & 0x3f))
  t192 = (v9537 ^ v9515)
  t193 = (v9584 * v9502)
  t194 = (v9577 ^ v9555)
  t195 = (v9597 * v9544)
  t196 = (v9610 ^ v9608)
  t197 = (v9612 * v9608)
  t198 = (v9623 >> 0x3c)
  t199 = (v9632 >> 0x20)
  t200 = (v9634 >> (zext<64>(extract<7:0>(v9625)) & 0x3f))
  t201 = (v9641 ^ v9619)
  t202 = (v9648 * v9608)
  t203 = (v9595 ^ v9604)
  t204 = (v9771 + v9753)
  t205 = (v9655 ^ v9604)
  t206 = concat(0x0, ((v9796 == 1) ? 0x1 : 0x0))
  t207 = (v9806 ^ v9804)
  t208 = (v9808 * v9804)
  t209 = (v9819 >> 0x3c)
  t210 = (v9828 >> 0x20)
  t211 = (v9830 >> (zext<64>(extract<7:0>(v9821)) & 0x3f))
  t212 = (v9837 ^ v9815)
  t213 = (v9844 * v9804)
  t214 = (v9851 ^ v9604)
  t215 = concat(0x0, ((v9877 == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v9881)
  t217 = (v9504 ^ v9891)
  t218 = (v9893 * v9891)
  t219 = (v9904 >> 0x3c)
  t220 = (v9913 >> 0x20)
  t221 = (v9915 >> (zext<64>(extract<7:0>(v9906)) & 0x3f))
  t222 = (v9922 ^ v9900)
  t223 = (v9929 * v9891)
  t224 = (v9936 ^ v9604)
  t225 = concat(extract<63:8>(v9947), (((v9877 == 1) ? 0x1 : 0x0) & ((v9796 == 1) ? 0x1 : 0x0)))
  t226 = concat(0x0, ((v9971 == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v9975)
  t228 = (v9989 ^ v9985)
  t229 = (v9991 * v9985)
  t230 = (v10002 >> 0x3c)
  t231 = (v10011 >> 0x20)
  t232 = (v10013 >> (zext<64>(extract<7:0>(v10004)) & 0x3f))
  t233 = (v10020 ^ v9998)
  t234 = (v10042 * v9985)
  t235 = (v10055 ^ v10053)
  t236 = (v10059 * v10053)
  t237 = (v10070 >> 0x3c)
  t238 = (v10079 >> 0x20)
  t239 = (v10081 >> (zext<64>(extract<7:0>(v10072)) & 0x3f))
  t240 = (v10088 ^ v10066)
  t241 = (v10095 * v10053)
  t242 = zext<?>(v10107)
  t243 = zext<?>(v10110)
  t244 = (v9773 * v10111)
  t245 = (v10155 - v10129)
  t246 = (v10049 ^ v10102)
  t247 = concat(0x0, ((v10204 == 1) ? 0x1 : 0x0))
  t248 = (v10221 ^ v10219)
  t249 = (v10225 * v10219)
  t250 = (v10236 >> 0x3c)
  t251 = (v10245 >> 0x20)
  t252 = (v10247 >> (zext<64>(extract<7:0>(v10238)) & 0x3f))
  t253 = (v10254 ^ v10232)
  t254 = (v10278 * v10219)
  t255 = (v10285 ^ v10102)
  t256 = concat(extract<63:8>(v10289), ((v10304 == 1) ? 0x1 : 0x0))
  t257 = (v10348 ^ v10346)
  t258 = (v10352 * v10346)
  t259 = (v10363 >> 0x3c)
  t260 = (v10372 >> 0x20)
  t261 = (v10374 >> (zext<64>(extract<7:0>(v10365)) & 0x3f))
  t262 = (v10381 ^ v10359)
  t263 = (v10405 * v10346)
  t264 = zext<?>(v10416)
  t265 = concat(extract<63:8>(v10417), (((v10204 == 1) ? 0x1 : 0x0) & ((v10304 == 1) ? 0x1 : 0x0)))
  t266 = concat(extract<63:8>(v10417), ((((v10204 == 1) ? 0x1 : 0x0) & ((v10304 == 1) ? 0x1 : 0x0)) & 0x1))
  t267 = (v10412 ^ v10102)
  t268 = concat(0x0, ((v10455 == 1) ? 0x1 : 0x0))
  t269 = (v10350 ^ v10459)
  t270 = (v10461 * v10459)
  t271 = (v10472 >> 0x3c)
  t272 = (v10481 >> 0x20)
  t273 = (v10483 >> (zext<64>(extract<7:0>(v10474)) & 0x3f))
  t274 = (v10490 ^ v10468)
  t275 = (v10497 * v10459)
  t276 = (v10504 ^ v10102)
  t277 = (v10508 - v10129)
  t278 = (v10515 - v10178)
  t279 = (v10531 + v10523)
  t280 = (v10129 + v7963)
  t281 = (v10541 + v10178)
  t282 = (v10557 + v10549)
  t283 = zext<?>(v10570)
  t284 = zext<?>(v10573)
  t285 = (v10533 * v10574)
  t286 = (v10613 + v10609)
  t287 = (v10636 + v10634)
  t288 = (v10642 * v10638)
  t289 = -(v10644)
  t290 = (v10648 + v10634)
  t291 = (v10638 - v10644)
  t292 = (v10670 - v10666)
  t293 = (v10666 + v10644)
  t294 = (v10694 + v10686)
  t295 = (v10678 * v10574)
  t296 = (v10696 + v10704)
  t297 = (v10751 - v10753)
  t298 = (v10779 * v10772)
  t299 = (v10781 + v10753)
  t300 = (v10808 * v10772)
  t301 = (v10839 - v10636)
  t302 = (v10849 | v10640)
  t303 = (v10851 | v10574)
  t304 = (v10841 * v10858)
  t305 = (v10865 + v10636)
  t306 = (v10898 * v10858)
  t307 = (v10914 + v10922)
  t308 = (v10970 & v10968)
  t309 = (v10958 & v10968)
  t310 = (v10947 >> 0x27)
  t311 = zext<?>(v11002)
  t312 = zext<?>(v11018)
  t313 = zext<?>(v11042)
  t314 = (v11043 << 0x27)
  t315 = (v11065 - v11058)
  t316 = (v11067 * v10772)
  t317 = (v11075 + v11058)
  t318 = (v11120 * v10858)
  t319 = (v11134 + v11128)
  t320 = (v11165 * v10772)
  t321 = zext<?>(v11225)
  t322 = concat(extract<63:8>(v11226), (((v9971 == 1) ? 0x1 : 0x0) & ((v9796 == 1) ? 0x1 : 0x0)))
  t323 = zext<?>(v11236)
  t324 = zext<?>(v11239)
  t325 = zext<?>(v11242)
  t326 = zext<?>(v11261)
  t327 = concat(0x0, (((v10455 == 1) ? 0x1 : 0x0) & ((v10304 == 1) ? 0x1 : 0x0)))
  t328 = concat(0x0, ((((v10455 == 1) ? 0x1 : 0x0) & ((v10304 == 1) ? 0x1 : 0x0)) & 0x1))
  t329 = zext<?>(v11284)
  t330 = zext<?>(v11289)
  t331 = zext<?>(v11297)
  t332 = (v11298 * v11209)
  t333 = extract<127:64>((zext<?>(v11298) * 0xb3c619307e3ed828))
  t334 = (v11309 + v9021)
  t335 = ((v11314 + v9040) + zext<?>(v11323))
  t336 = (v11372 - v11374)
  t337 = (v11376 + v11384)
  t338 = (v11394 * v11396)
  t339 = (v11374 + v11398)
  t340 = -(v11402)
  t341 = (v11412 + v11384)
  t342 = (v11386 - v11398)
  t343 = (v11398 + v9692)
  t344 = (v11428 - v11446)
  t345 = (v11436 + v11446)
  t346 = (v11450 * v10574)
  t347 = (v11458 + v11466)
  t348 = (v11489 + v9753)
  t349 = (v11491 * v11396)
  t350 = (v11501 + v11509)
  t351 = (v11532 * v11396)
  t352 = (v11538 * v11396)
  t353 = (v11544 + v11540)
  t354 = (v11540 - v11554)
  t355 = (v11566 + v11558)
  t356 = (v11568 * v10574)
  t357 = (v11534 + v8143)
  t358 = (v11580 + v11554)
  t359 = (v11588 + v11576)
  t360 = (v11596 + v10615)
  t361 = (v11612 + v11604)
  t362 = zext<?>(v11702)
  t363 = (v11789 * v11787)
  t364 = (v11795 >> 0x20)
  t365 = (v11804 >> 0x3c)
  t366 = (v11797 >> (zext<64>(extract<7:0>(v11806)) & 0x3f))
  t367 = (v11813 ^ v11791)
  t368 = (v11822 * v11787)
  t369 = (v11829 ^ v11783)
  t370 = (v11785 << 0x30)
  t371 = (v11840 | v11678)
  t372 = (v11854 * v11833)
  t373 = -(v11856)
  t374 = (v11872 * v11833)
  t375 = (v11878 ^ v11783)
  t376 = (v11880 ^ v11874)
  t377 = (v11894 * v11833)
  t378 = (v11900 - v11896)
  t379 = extract<63:56>(v2048)
  t380 = extract<55:48>(v2048)
  t381 = extract<47:40>(v2048)
  t382 = extract<39:32>(v2048)
  t383 = extract<31:24>(v2048)
  t384 = extract<23:16>(v2048)
  t385 = extract<15:8>(v2048)
  t386 = extract<63:56>(v2050)
  t387 = extract<55:48>(v2050)
  t388 = extract<47:40>(v2050)
  t389 = extract<39:32>(v2050)
  t390 = extract<31:24>(v2050)
  t391 = extract<23:16>(v2050)
  t392 = extract<15:8>(v2050)
  t393 = extract<63:56>(v2054)
  t394 = extract<55:48>(v2054)
  t395 = extract<47:40>(v2054)
  t396 = extract<39:32>(v2054)
  t397 = extract<31:24>(v2054)
  t398 = extract<23:16>(v2054)
  t399 = extract<15:8>(v2054)
  t400 = extract<63:56>(v2058)
  t401 = extract<55:48>(v2058)
  t402 = extract<47:40>(v2058)
  t403 = extract<39:32>(v2058)
  t404 = extract<31:24>(v2058)
  t405 = extract<23:16>(v2058)
  t406 = extract<15:8>(v2058)
  t407 = extract<63:56>(v2056)
  t408 = extract<55:48>(v2056)
  t409 = extract<47:40>(v2056)
  t410 = extract<39:32>(v2056)
  t411 = extract<31:24>(v2056)
  t412 = extract<23:16>(v2056)
  t413 = extract<15:8>(v2056)
  t414 = extract<63:56>(v2051)
  t415 = extract<55:48>(v2051)
  t416 = extract<47:40>(v2051)
  t417 = extract<39:32>(v2051)
  t418 = extract<31:24>(v2051)
  t419 = extract<23:16>(v2051)
  t420 = extract<15:8>(v2051)
  t421 = extract<63:56>(v2053)
  t422 = extract<55:48>(v2053)
  t423 = extract<47:40>(v2053)
  t424 = extract<39:32>(v2053)
  t425 = extract<31:24>(v2053)
  t426 = extract<23:16>(v2053)
  t427 = extract<15:8>(v2053)
  t428 = extract<63:56>(v2055)
  t429 = extract<55:48>(v2055)
  t430 = extract<47:40>(v2055)
  t431 = extract<39:32>(v2055)
  t432 = extract<31:24>(v2055)
  t433 = extract<23:16>(v2055)
  t434 = extract<15:8>(v2055)
  t435 = extract<63:56>(v2057)
  t436 = extract<55:48>(v2057)
  t437 = extract<47:40>(v2057)
  t438 = extract<39:32>(v2057)
  t439 = extract<31:24>(v2057)
  t440 = extract<23:16>(v2057)
  t441 = extract<15:8>(v2057)
  t442 = extract<63:56>(v2403)
  t443 = extract<55:48>(v2403)
  t444 = extract<47:40>(v2403)
  t445 = extract<39:32>(v2403)
  t446 = extract<31:24>(v2403)
  t447 = extract<23:16>(v2403)
  t448 = extract<15:8>(v2403)
  t449 = extract<63:56>(v2059)
  t450 = extract<55:48>(v2059)
  t451 = extract<47:40>(v2059)
  t452 = extract<39:32>(v2059)
  t453 = extract<31:24>(v2059)
  t454 = extract<23:16>(v2059)
  t455 = extract<15:8>(v2059)
  t456 = extract<63:56>(v2049)
  t457 = extract<55:48>(v2049)
  t458 = extract<47:40>(v2049)
  t459 = extract<39:32>(v2049)
  t460 = extract<31:24>(v2049)
  t461 = extract<23:16>(v2049)
  t462 = extract<15:8>(v2049)
  t463 = extract<63:56>(v2805)
  t464 = extract<55:48>(v2805)
  t465 = extract<47:40>(v2805)
  t466 = extract<39:32>(v2805)
  t467 = extract<31:24>(v2805)
  t468 = extract<23:16>(v2805)
  t469 = extract<15:8>(v2805)
  t470 = extract<63:56>(v2818)
  t471 = extract<55:48>(v2818)
  t472 = extract<47:40>(v2818)
  t473 = extract<39:32>(v2818)
  t474 = extract<31:24>(v2818)
  t475 = extract<23:16>(v2818)
  t476 = extract<15:8>(v2818)
  t477 = extract<63:56>(v2933)
  t478 = extract<55:48>(v2933)
  t479 = extract<47:40>(v2933)
  t480 = extract<39:32>(v2933)
  t481 = extract<31:24>(v2933)
  t482 = extract<23:16>(v2933)
  t483 = extract<15:8>(v2933)
  t484 = extract<63:56>(v2968)
  t485 = extract<55:48>(v2968)
  t486 = extract<47:40>(v2968)
  t487 = extract<39:32>(v2968)
  t488 = extract<31:24>(v2968)
  t489 = extract<23:16>(v2968)
  t490 = extract<15:8>(v2968)
  t491 = extract<63:56>(v2994)
  t492 = extract<55:48>(v2994)
  t493 = extract<47:40>(v2994)
  t494 = extract<39:32>(v2994)
  t495 = extract<31:24>(v2994)
  t496 = extract<23:16>(v2994)
  t497 = extract<15:8>(v2994)
  t498 = extract<63:56>(v3007)
  t499 = extract<55:48>(v3007)
  t500 = extract<47:40>(v3007)
  t501 = extract<39:32>(v3007)
  t502 = extract<31:24>(v3007)
  t503 = extract<23:16>(v3007)
  t504 = extract<15:8>(v3007)
  t505 = extract<63:56>(v3020)
  t506 = extract<55:48>(v3020)
  t507 = extract<47:40>(v3020)
  t508 = extract<39:32>(v3020)
  t509 = extract<31:24>(v3020)
  t510 = extract<23:16>(v3020)
  t511 = extract<15:8>(v3020)
  t512 = extract<63:56>(v3033)
  t513 = extract<55:48>(v3033)
  t514 = extract<47:40>(v3033)
  t515 = extract<39:32>(v3033)
  t516 = extract<31:24>(v3033)
  t517 = extract<23:16>(v3033)
  t518 = extract<15:8>(v3033)
  t519 = (extract<31:0>(v4887) & 0x1)
  t520 = extract<63:56>(v4897)
  t521 = extract<55:48>(v4897)
  t522 = extract<47:40>(v4897)
  t523 = extract<39:32>(v4897)
  t524 = extract<31:24>(v4889)
  t525 = extract<23:16>(v4889)
  t526 = extract<15:8>(v4889)
  t527 = extract<63:56>(v5674)
  t528 = extract<55:48>(v5674)
  t529 = extract<47:40>(v5674)
  t530 = extract<39:32>(v5674)
  t531 = extract<63:56>(v5698)
  t532 = extract<55:48>(v5698)
  t533 = extract<47:40>(v5698)
  t534 = extract<39:32>(v5698)
  t535 = extract<31:24>(v5698)
  t536 = extract<23:16>(v5698)
  t537 = extract<15:8>(v5698)
  t538 = extract<63:56>(v5758)
  t539 = extract<55:48>(v5758)
  t540 = extract<47:40>(v5758)
  t541 = extract<39:32>(v5758)
  t542 = extract<31:24>(v5758)
  t543 = extract<23:16>(v5758)
  t544 = extract<15:8>(v5758)
  t545 = extract<63:56>(v5777)
  t546 = extract<55:48>(v5777)
  t547 = extract<47:40>(v5777)
  t548 = extract<39:32>(v5777)
  t549 = extract<31:24>(v5777)
  t550 = extract<23:16>(v5777)
  t551 = extract<15:8>(v5777)
  t552 = (extract<31:0>(v5841) & 0x117a25b)
  t553 = (v5825 - v5818)
  t554 = (extract<31:0>(v5834) + zext<?>(v5858))
  t555 = (v5825 - v5873)
  t556 = (v5864 - (v5848 + zext<?>(v5882)))
  t557 = (v5888 + 0x18bd12d)
  t558 = extract<63:56>(v5973)
  t559 = extract<55:48>(v5973)
  t560 = extract<47:40>(v5973)
  t561 = extract<39:32>(v5973)
  t562 = extract<31:24>(v5973)
  t563 = extract<23:16>(v5973)
  t564 = extract<15:8>(v5973)
  t565 = extract<31:0>(v5996)
  t566 = (v6019 & 0x3ffffff)
  t567 = (v6006 & 0x3ffffff)
  t568 = extract<31:0>(v6060)
  t569 = (v6067 & 0x3ffffff)
  t570 = -(v6032)
  t571 = (v6078 & 0x3ffffff)
  t572 = -(extract<31:0>(v6121))
  t573 = (0x3ffffff & v6166)
  t574 = extract<31:0>(v6197)
  t575 = (v6175 - v6150)
  t576 = extract<63:56>(v6293)
  t577 = extract<55:48>(v6293)
  t578 = extract<47:40>(v6293)
  t579 = extract<39:32>(v6293)
  t580 = extract<31:24>(v6293)
  t581 = extract<23:16>(v6293)
  t582 = extract<15:8>(v6293)
  t583 = extract<63:56>(v6306)
  t584 = extract<55:48>(v6306)
  t585 = extract<47:40>(v6306)
  t586 = extract<39:32>(v6306)
  t587 = extract<31:24>(v6306)
  t588 = extract<23:16>(v6306)
  t589 = extract<15:8>(v6306)
  t590 = extract<63:56>(v6319)
  t591 = extract<55:48>(v6319)
  t592 = extract<47:40>(v6319)
  t593 = extract<39:32>(v6319)
  t594 = extract<31:24>(v6319)
  t595 = extract<23:16>(v6319)
  t596 = extract<15:8>(v6319)
  t597 = (v6081 + extract<31:0>(v6121))
  t598 = -(v6334)
  t599 = (v6343 & 0x3ffffff)
  t600 = (extract<31:0>(v6366) & extract<31:0>(v6121))
  t601 = (v6368 | extract<31:0>(v6332))
  t602 = (v6376 + v6213)
  t603 = (v6393 - v6384)
  t604 = extract<63:56>(v6519)
  t605 = extract<55:48>(v6519)
  t606 = extract<47:40>(v6519)
  t607 = extract<39:32>(v6519)
  t608 = extract<31:24>(v6519)
  t609 = extract<23:16>(v6519)
  t610 = extract<15:8>(v6519)
  t611 = extract<63:56>(v6554)
  t612 = extract<55:48>(v6554)
  t613 = extract<47:40>(v6554)
  t614 = extract<39:32>(v6554)
  t615 = extract<31:24>(v6554)
  t616 = extract<23:16>(v6554)
  t617 = extract<15:8>(v6554)
  t618 = extract<63:56>(v6587)
  t619 = extract<55:48>(v6587)
  t620 = extract<47:40>(v6587)
  t621 = extract<39:32>(v6587)
  t622 = extract<31:24>(v6587)
  t623 = extract<23:16>(v6587)
  t624 = extract<15:8>(v6587)
  t625 = extract<63:56>(v6622)
  t626 = extract<55:48>(v6622)
  t627 = extract<47:40>(v6622)
  t628 = extract<39:32>(v6622)
  t629 = extract<31:24>(v6622)
  t630 = extract<23:16>(v6622)
  t631 = extract<15:8>(v6622)
  t632 = extract<63:56>(v6992)
  t633 = extract<55:48>(v6992)
  t634 = extract<47:40>(v6992)
  t635 = extract<39:32>(v6992)
  t636 = extract<31:24>(v6992)
  t637 = extract<23:16>(v6992)
  t638 = extract<15:8>(v6992)
  t639 = extract<63:56>(v6968)
  t640 = extract<55:48>(v6968)
  t641 = extract<47:40>(v6968)
  t642 = extract<39:32>(v6968)
  t643 = extract<31:24>(v6968)
  t644 = extract<23:16>(v6968)
  t645 = extract<15:8>(v6968)
  t646 = extract<63:56>(v6990)
  t647 = extract<55:48>(v6990)
  t648 = extract<47:40>(v6990)
  t649 = extract<39:32>(v6990)
  t650 = extract<31:24>(v6990)
  t651 = extract<23:16>(v6990)
  t652 = extract<15:8>(v6990)
  t653 = extract<63:56>(v6976)
  t654 = extract<55:48>(v6976)
  t655 = extract<47:40>(v6976)
  t656 = extract<39:32>(v6976)
  t657 = extract<31:24>(v6976)
  t658 = extract<23:16>(v6976)
  t659 = extract<15:8>(v6976)
  t660 = extract<63:56>(v7008)
  t661 = extract<55:48>(v7008)
  t662 = extract<47:40>(v7008)
  t663 = extract<39:32>(v7008)
  t664 = extract<31:24>(v7008)
  t665 = extract<23:16>(v7008)
  t666 = extract<15:8>(v7008)
  t667 = extract<63:56>(v7006)
  t668 = extract<55:48>(v7006)
  t669 = extract<47:40>(v7006)
  t670 = extract<39:32>(v7006)
  t671 = extract<31:24>(v7006)
  t672 = extract<23:16>(v7006)
  t673 = extract<15:8>(v7006)
  t674 = extract<63:56>(v7151)
  t675 = extract<55:48>(v7151)
  t676 = extract<47:40>(v7151)
  t677 = extract<39:32>(v7151)
  t678 = extract<31:24>(v7151)
  t679 = extract<23:16>(v7151)
  t680 = extract<15:8>(v7151)
  t681 = extract<63:56>(v6962)
  t682 = extract<55:48>(v6962)
  t683 = extract<47:40>(v6962)
  t684 = extract<39:32>(v6962)
  t685 = extract<31:24>(v6962)
  t686 = extract<23:16>(v6962)
  t687 = extract<15:8>(v6962)
  t688 = extract<63:56>(v7223)
  t689 = extract<55:48>(v7223)
  t690 = extract<47:40>(v7223)
  t691 = extract<39:32>(v7223)
  t692 = extract<31:24>(v7223)
  t693 = extract<23:16>(v7223)
  t694 = extract<15:8>(v7223)
  t695 = extract<63:56>(v7214)
  t696 = extract<55:48>(v7214)
  t697 = extract<47:40>(v7214)
  t698 = extract<39:32>(v7214)
  t699 = extract<31:24>(v7214)
  t700 = extract<23:16>(v7214)
  t701 = extract<15:8>(v7214)
  t702 = extract<63:56>(v7208)
  t703 = extract<55:48>(v7208)
  t704 = extract<47:40>(v7208)
  t705 = extract<39:32>(v7208)
  t706 = extract<31:24>(v7208)
  t707 = extract<23:16>(v7208)
  t708 = extract<15:8>(v7208)
  t709 = extract<63:56>(v6986)
  t710 = extract<55:48>(v6986)
  t711 = extract<47:40>(v6986)
  t712 = extract<39:32>(v6986)
  t713 = extract<31:24>(v6986)
  t714 = extract<23:16>(v6986)
  t715 = extract<15:8>(v6986)
  t716 = extract<63:56>(v7220)
  t717 = extract<55:48>(v7220)
  t718 = extract<47:40>(v7220)
  t719 = extract<39:32>(v7220)
  t720 = extract<31:24>(v7220)
  t721 = extract<23:16>(v7220)
  t722 = extract<15:8>(v7220)
  t723 = extract<63:56>(v7226)
  t724 = extract<55:48>(v7226)
  t725 = extract<47:40>(v7226)
  t726 = extract<39:32>(v7226)
  t727 = extract<31:24>(v7226)
  t728 = extract<23:16>(v7226)
  t729 = extract<15:8>(v7226)
  t730 = extract<63:56>(v6998)
  t731 = extract<55:48>(v6998)
  t732 = extract<47:40>(v6998)
  t733 = extract<39:32>(v6998)
  t734 = extract<31:24>(v6998)
  t735 = extract<23:16>(v6998)
  t736 = extract<15:8>(v6998)
  t737 = extract<63:56>(v7574)
  t738 = extract<55:48>(v7574)
  t739 = extract<47:40>(v7574)
  t740 = extract<39:32>(v7574)
  t741 = extract<31:24>(v7574)
  t742 = extract<23:16>(v7574)
  t743 = extract<15:8>(v7574)
  t744 = extract<63:56>(v7211)
  t745 = extract<55:48>(v7211)
  t746 = extract<47:40>(v7211)
  t747 = extract<39:32>(v7211)
  t748 = extract<31:24>(v7211)
  t749 = extract<23:16>(v7211)
  t750 = extract<15:8>(v7211)
  t751 = extract<63:56>(v7158)
  t752 = extract<55:48>(v7158)
  t753 = extract<47:40>(v7158)
  t754 = extract<39:32>(v7158)
  t755 = extract<31:24>(v7158)
  t756 = extract<23:16>(v7158)
  t757 = extract<15:8>(v7158)
  t758 = extract<63:56>(v8115)
  t759 = extract<55:48>(v8115)
  t760 = extract<47:40>(v8115)
  t761 = extract<39:32>(v8115)
  t762 = extract<31:24>(v8115)
  t763 = extract<23:16>(v8115)
  t764 = extract<15:8>(v8115)
  t765 = extract<63:56>(v8130)
  t766 = extract<55:48>(v8130)
  t767 = extract<47:40>(v8130)
  t768 = extract<39:32>(v8130)
  t769 = extract<31:24>(v8130)
  t770 = extract<23:16>(v8130)
  t771 = extract<15:8>(v8130)
  t772 = extract<63:56>(v8156)
  t773 = extract<55:48>(v8156)
  t774 = extract<47:40>(v8156)
  t775 = extract<39:32>(v8156)
  t776 = extract<31:24>(v8156)
  t777 = extract<23:16>(v8156)
  t778 = extract<15:8>(v8156)
  t779 = extract<63:56>(v8184)
  t780 = extract<55:48>(v8184)
  t781 = extract<47:40>(v8184)
  t782 = extract<39:32>(v8184)
  t783 = extract<31:24>(v8184)
  t784 = extract<23:16>(v8184)
  t785 = extract<15:8>(v8184)
  t786 = extract<63:56>(v8197)
  t787 = extract<55:48>(v8197)
  t788 = extract<47:40>(v8197)
  t789 = extract<39:32>(v8197)
  t790 = extract<31:24>(v8197)
  t791 = extract<23:16>(v8197)
  t792 = extract<15:8>(v8197)
  t793 = extract<63:56>(v8210)
  t794 = extract<55:48>(v8210)
  t795 = extract<47:40>(v8210)
  t796 = extract<39:32>(v8210)
  t797 = extract<31:24>(v8210)
  t798 = extract<23:16>(v8210)
  t799 = extract<15:8>(v8210)
  t800 = extract<63:56>(v8223)
  t801 = extract<55:48>(v8223)
  t802 = extract<47:40>(v8223)
  t803 = extract<39:32>(v8223)
  t804 = extract<31:24>(v8223)
  t805 = extract<23:16>(v8223)
  t806 = extract<15:8>(v8223)
  t807 = extract<63:56>(v8262)
  t808 = extract<55:48>(v8262)
  t809 = extract<47:40>(v8262)
  t810 = extract<39:32>(v8262)
  t811 = extract<31:24>(v8262)
  t812 = extract<23:16>(v8262)
  t813 = extract<15:8>(v8262)
  t814 = extract<63:56>(v8182)
  t815 = extract<55:48>(v8182)
  t816 = extract<47:40>(v8182)
  t817 = extract<39:32>(v8182)
  t818 = extract<31:24>(v8182)
  t819 = extract<23:16>(v8182)
  t820 = extract<15:8>(v8182)
  t821 = extract<63:56>(v8649)
  t822 = extract<55:48>(v8649)
  t823 = extract<47:40>(v8649)
  t824 = extract<39:32>(v8649)
  t825 = extract<31:24>(v8649)
  t826 = extract<23:16>(v8649)
  t827 = extract<15:8>(v8649)
  t828 = extract<63:56>(v9753)
  t829 = extract<55:48>(v9753)
  t830 = extract<47:40>(v9753)
  t831 = extract<39:32>(v9753)
  t832 = extract<31:24>(v9753)
  t833 = extract<23:16>(v9753)
  t834 = extract<15:8>(v9753)
  t835 = (v9781 - v9788)
  t836 = ((v9796 == 1) ? 0x1 : 0x0)
  t837 = (v9855 - v9862)
  t838 = extract<31:0>(v9879)
  t839 = (v9940 - v9956)
  t840 = extract<31:0>(v9973)
  t841 = ((v9971 == 1) ? 0x1 : 0x0)
  t842 = (((v9877 == 1) ? 0x1 : 0x0) & ((v9796 == 1) ? 0x1 : 0x0))
  t843 = zext<?>(v10106)
  t844 = (v10107 & v9975)
  t845 = extract<63:56>(v10111)
  t846 = extract<55:48>(v10111)
  t847 = extract<47:40>(v10111)
  t848 = extract<39:32>(v10111)
  t849 = extract<31:24>(v10110)
  t850 = extract<23:16>(v10110)
  t851 = extract<15:8>(v10110)
  t852 = (v10182 - v10189)
  t853 = (v10289 - v10296)
  t854 = extract<31:0>(v10206)
  t855 = (v10433 - v10440)
  t856 = ((((v10204 == 1) ? 0x1 : 0x0) & ((v10304 == 1) ? 0x1 : 0x0)) & 0x1)
  t857 = zext<?>(v10569)
  t858 = (v10570 & extract<31:0>(v10457))
  t859 = extract<63:56>(v10615)
  t860 = extract<55:48>(v10615)
  t861 = extract<47:40>(v10615)
  t862 = extract<39:32>(v10615)
  t863 = extract<31:24>(v10615)
  t864 = extract<23:16>(v10615)
  t865 = extract<15:8>(v10615)
  t866 = extract<63:56>(v10708)
  t867 = extract<55:48>(v10708)
  t868 = extract<47:40>(v10708)
  t869 = extract<39:32>(v10708)
  t870 = extract<31:24>(v10708)
  t871 = extract<23:16>(v10708)
  t872 = extract<15:8>(v10708)
  t873 = extract<63:56>(v10785)
  t874 = extract<55:48>(v10785)
  t875 = extract<47:40>(v10785)
  t876 = extract<39:32>(v10785)
  t877 = extract<31:24>(v10785)
  t878 = extract<23:16>(v10785)
  t879 = extract<15:8>(v10785)
  t880 = extract<63:56>(v10820)
  t881 = extract<55:48>(v10820)
  t882 = extract<47:40>(v10820)
  t883 = extract<39:32>(v10820)
  t884 = extract<31:24>(v10820)
  t885 = extract<23:16>(v10820)
  t886 = extract<15:8>(v10820)
  t887 = extract<63:56>(v10869)
  t888 = extract<55:48>(v10869)
  t889 = extract<47:40>(v10869)
  t890 = extract<39:32>(v10869)
  t891 = extract<31:24>(v10869)
  t892 = extract<23:16>(v10869)
  t893 = extract<15:8>(v10869)
  t894 = extract<63:56>(v10926)
  t895 = extract<55:48>(v10926)
  t896 = extract<47:40>(v10926)
  t897 = extract<39:32>(v10926)
  t898 = extract<31:24>(v10926)
  t899 = extract<23:16>(v10926)
  t900 = extract<15:8>(v10926)
  t901 = extract<31:0>(v10993)
  t902 = (v10979 - v10972)
  t903 = (extract<31:0>(v10993) + zext<?>(v11012))
  t904 = (v11018 - (v11002 + zext<?>(v11036)))
  t905 = extract<63:56>(v11079)
  t906 = extract<55:48>(v11079)
  t907 = extract<47:40>(v11079)
  t908 = extract<39:32>(v11079)
  t909 = extract<31:24>(v11079)
  t910 = extract<23:16>(v11079)
  t911 = extract<15:8>(v11079)
  t912 = extract<63:56>(v11142)
  t913 = extract<55:48>(v11142)
  t914 = extract<47:40>(v11142)
  t915 = extract<39:32>(v11142)
  t916 = extract<31:24>(v11142)
  t917 = extract<23:16>(v11142)
  t918 = extract<15:8>(v11142)
  t919 = (((v9971 == 1) ? 0x1 : 0x0) & ((v9796 == 1) ? 0x1 : 0x0))
  t920 = zext<?>(v11235)
  t921 = (v11239 & v11236)
  t922 = (v11242 | 0x1)
  t923 = ((((v10455 == 1) ? 0x1 : 0x0) & ((v10304 == 1) ? 0x1 : 0x0)) & 0x1)
  t924 = zext<?>(v11283)
  t925 = (extract<31:0>(v11287) & v11284)
  t926 = (v11289 | v11261)
  t927 = extract<63:56>(v11177)
  t928 = extract<55:48>(v11177)
  t929 = extract<47:40>(v11177)
  t930 = extract<39:32>(v11177)
  t931 = extract<31:24>(v11177)
  t932 = extract<23:16>(v11177)
  t933 = extract<15:8>(v11177)
  t934 = extract<63:56>(v11329)
  t935 = extract<55:48>(v11329)
  t936 = extract<47:40>(v11329)
  t937 = extract<39:32>(v11329)
  t938 = extract<31:24>(v11329)
  t939 = extract<23:16>(v11329)
  t940 = extract<15:8>(v11329)
  t941 = extract<63:56>(v11321)
  t942 = extract<55:48>(v11321)
  t943 = extract<47:40>(v11321)
  t944 = extract<39:32>(v11321)
  t945 = extract<31:24>(v11321)
  t946 = extract<23:16>(v11321)
  t947 = extract<15:8>(v11321)
  t948 = extract<63:56>(v11470)
  t949 = extract<55:48>(v11470)
  t950 = extract<47:40>(v11470)
  t951 = extract<39:32>(v11470)
  t952 = extract<31:24>(v11470)
  t953 = extract<23:16>(v11470)
  t954 = extract<15:8>(v11470)
  t955 = extract<63:56>(v11513)
  t956 = extract<55:48>(v11513)
  t957 = extract<47:40>(v11513)
  t958 = extract<39:32>(v11513)
  t959 = extract<31:24>(v11513)
  t960 = extract<23:16>(v11513)
  t961 = extract<15:8>(v11513)
  t962 = concat(v11351, v11352, v11353, v11354, v11355, v11356, v11357, v11358, v11362, v11363, v11364, v11365, v11366, v11367, v11368, v11369)
  t963 = extract<63:56>(v11660)
  t964 = extract<55:48>(v11660)
  t965 = extract<47:40>(v11660)
  t966 = extract<39:32>(v11660)
  t967 = extract<31:24>(v11660)
  t968 = extract<23:16>(v11660)
  t969 = extract<15:8>(v11660)
  t970 = extract<63:56>(v11668)
  t971 = extract<55:48>(v11668)
  t972 = extract<47:40>(v11668)
  t973 = extract<39:32>(v11668)
  t974 = extract<31:24>(v11668)
  t975 = extract<23:16>(v11668)
  t976 = extract<15:8>(v11668)
  t977 = extract<63:56>(v11700)
  t978 = extract<55:48>(v11700)
  t979 = extract<47:40>(v11700)
  t980 = extract<39:32>(v11700)
  t981 = extract<31:24>(v11700)
  t982 = extract<23:16>(v11700)
  t983 = extract<15:8>(v11700)
  t984 = extract<63:56>(v11698)
  t985 = extract<55:48>(v11698)
  t986 = extract<47:40>(v11698)
  t987 = extract<39:32>(v11698)
  t988 = extract<31:24>(v11698)
  t989 = extract<23:16>(v11698)
  t990 = extract<15:8>(v11698)
  t991 = extract<7:0>(v11847)
  t992 = (0x2 * extract<7:0>(v11847))
  t993 = (0x3 * extract<7:0>(v11847))
  t994 = (0x4 * extract<7:0>(v11847))
  t995 = (0x5 * extract<7:0>(v11847))
  t996 = (0x6 * extract<7:0>(v11847))
  t997 = (0x7 * extract<7:0>(v11847))
  t998 = (0x8 * extract<7:0>(v11847))
  t999 = (0x9 * extract<7:0>(v11847))
  t1000 = (0xa * extract<7:0>(v11847))
  t1001 = (0xb * extract<7:0>(v11847))
  t1002 = (0xc * extract<7:0>(v11847))
  t1003 = (0xd * extract<7:0>(v11847))
  t1004 = (0xe * extract<7:0>(v11847))
  t1005 = (0xf * extract<7:0>(v11847))
  t1006 = (0x10 * extract<7:0>(v11847))
  t1007 = (0x11 * extract<7:0>(v11847))
  t1008 = (0x12 * extract<7:0>(v11847))
  t1009 = (0x13 * extract<7:0>(v11847))
  t1010 = (0x14 * extract<7:0>(v11847))
  t1011 = (0x15 * extract<7:0>(v11847))
  t1012 = (0x16 * extract<7:0>(v11847))
  t1013 = (0x17 * extract<7:0>(v11847))
  t1014 = (0x18 * extract<7:0>(v11847))
  t1015 = (0x19 * extract<7:0>(v11847))
  t1016 = (0x1a * extract<7:0>(v11847))
  t1017 = (0x1b * extract<7:0>(v11847))
  t1018 = (0x1c * extract<7:0>(v11847))
  t1019 = (0x1d * extract<7:0>(v11847))
  t1020 = (0x1e * extract<7:0>(v11847))
  t1021 = (0x1f * extract<7:0>(v11847))
  t1022 = (0x20 * extract<7:0>(v11847))
  t1023 = (0x21 * extract<7:0>(v11847))
  t1024 = (0x22 * extract<7:0>(v11847))
  t1025 = (0x23 * extract<7:0>(v11847))
  t1026 = (0x24 * extract<7:0>(v11847))
  t1027 = (0x25 * extract<7:0>(v11847))
  t1028 = (0x26 * extract<7:0>(v11847))
  t1029 = (0x27 * extract<7:0>(v11847))
  t1030 = (0x28 * extract<7:0>(v11847))
  t1031 = (0x29 * extract<7:0>(v11847))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d1f13f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b308d5: mov rbp, rsp
    rbp = v2770;

    // 0x140b308df: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140b308e7: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140b308f0: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140b308f9: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140b30901: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x140b30942: mov rax, rsi
    rax = v2877;

    // 0x140b30945: mov rdx, rdi
    rdx = v2831;

    // 0x140b30953: mov rdi, rax
    rdi = v2894;

    // 0x140b30966: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140b30975: imul r10, r9
    r10 = v2925;

    // 0x140b3097f: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x140b30987: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140b309a2: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140b309b1: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140b309c0: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140b309cc: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140b309f3: mov rbx, rax
    rbx = v3048;

    // 0x140b309f6: xor rbx, r10
    rbx = v3050;

    // 0x140b309fd: mov rcx, rbx
    rcx = v3061;

    // 0x140b30a04: mov r11, rbx
    r11 = v3061;

    // 0x140b30a1f: mov r12, rax
    r12 = v3048;

    // 0x140b30a22: xor r12, r15
    r12 = v3090;

    // 0x140b30a29: mov rcx, r12
    rcx = v3112;

    // 0x140b30a30: mov rdi, r12
    rdi = v3112;

    // 0x140b30a62: mov rbx, rax
    rbx = v3048;

    // 0x140b30a65: xor rbx, r11
    rbx = v3179;

    // 0x140b30a6c: mov rcx, rbx
    rcx = v3190;

    // 0x140b30a73: mov r15, rbx
    r15 = v3190;

    // 0x140b30a7a: shr r15, cl
    r15 = v3205;

    // 0x140b30a9e: mov r15, rax
    r15 = v3048;

    // 0x140b30aa1: xor r15, r11
    r15 = v3246;

    // 0x140b30aa8: mov rcx, r15
    rcx = v3257;

    // 0x140b30aaf: mov r12, r15
    r12 = v3257;

    // 0x140b30ab6: shr r12, cl
    r12 = v3272;

    // 0x140b30ae7: mov rdi, rdx
    rdi = v3329;

    // 0x140b30b00: mov rcx, rax
    rcx = v3048;

    // 0x140b30b03: mov r15, rax
    r15 = v3048;

    // 0x140b30b0a: mov r12, rax
    r12 = v3048;

    // 0x140b30b7d: mov rcx, rbx
    rcx = v3546;

    // 0x140b30b86: sub r11, rax
    r11 = v3564;

    // 0x140b30b8c: add r10, rax
    r10 = v3580;

    // 0x140b30b8f: imul r11, r9
    r11 = v3572;

    // 0x140b30bb5: mov r12, qword ptr [rbp - 0x10]
    r12 = v2831;

    // 0x140b30bbc: mov rax, rdx
    rax = v3634;

    // 0x140b30bf3: sub r12, rdi
    r12 = v3693;

    // 0x140b30bf6: mov r13, qword ptr [rbp - 0x18]
    r13 = v2981;

    // 0x140b30c02: add r15, rbx
    r15 = v3625;

    // 0x140b30c18: imul rax, r9
    rax = v3748;

    // 0x140b30c34: sub r11, rdi
    r11 = v3787;

    // 0x140b30c3e: add r10, rdi
    r10 = v3803;

    // 0x140b30c48: mov r15, rbx
    r15 = v3777;

    // 0x140b30c4f: add r10, r11
    r10 = v3830;

    // 0x140b30c9f: mov rbx, rcx
    rbx = v3554;

    // 0x140b30ca9: sub rax, rdi
    rax = v3932;

    // 0x140b30cba: add rcx, r10
    rcx = v3952;

    // 0x140b30cc8: imul rcx, r9
    rcx = v3962;

    // 0x140b30ccf: sub rsi, rdi
    rsi = v3990;

    // 0x140b30cd2: add r12, rdi
    r12 = v3978;

    // 0x140b30cdc: add r12, rsi
    r12 = v4014;

    // 0x140b30d00: mov r15, r8
    r15 = v2833;

    // 0x140b30d23: imul rsi, r9
    rsi = v4075;

    // 0x140b30d3b: mov rdx, r11
    rdx = v3865;

    // 0x140b30d3e: mov rdi, r11
    rdi = v3865;

    // 0x140b30d41: xor rdi, rsi
    rdi = v4124;

    // 0x140b30d48: mov rcx, rdi
    rcx = v4137;

    // 0x140b30d4f: mov rax, rdi
    rax = v4137;

    // 0x140b30d66: mov r10, r11
    r10 = v3865;

    // 0x140b30d69: xor r10, rdi
    r10 = v4173;

    // 0x140b30d70: mov rcx, r10
    rcx = v4184;

    // 0x140b30d77: mov r8, r10
    r8 = v4184;

    // 0x140b30d99: mov r10, r11
    r10 = v3865;

    // 0x140b30d9c: xor r10, rsi
    r10 = v4235;

    // 0x140b30da3: mov rcx, r10
    rcx = v4246;

    // 0x140b30daa: mov r11, r10
    r11 = v4246;

    // 0x140b30db1: shr r11, cl
    r11 = v4261;

    // 0x140b30de2: mov r10, rdx
    r10 = v4126;

    // 0x140b30dec: xor r10, rsi
    r10 = v4312;

    // 0x140b30df3: mov rcx, r10
    rcx = v4334;

    // 0x140b30dfa: mov r11, r10
    r11 = v4334;

    // 0x140b30e2e: mov r10, rdx
    r10 = v4126;

    // 0x140b30e31: xor r10, r8
    r10 = v4406;

    // 0x140b30e38: mov rcx, r10
    rcx = v4417;

    // 0x140b30e3f: mov r11, r10
    r11 = v4417;

    // 0x140b30e7c: sub r8, rdi
    r8 = v4500;

    // 0x140b30e83: add r8, rdi
    r8 = v4496;

    // 0x140b30e8f: mov r12, r15
    r12 = v4063;

    // 0x140b30e9d: mov rdx, r9
    rdx = v2875;

    // 0x140b30eaa: sub r9, r8
    r9 = v4566;

    // 0x140b30ead: imul r9, rax
    r9 = v4568;

    // 0x140b30ebb: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2933;

    // 0x140b30ec2: mov r10, rbx
    r10 = v4582;

    // 0x140b30ec5: xor r10, rsi
    r10 = t1;

    // 0x140b30ec8: imul r10, rsi
    r10 = t2;

    // 0x140b30ecc: mov rcx, r10
    rcx = v4593;

    // 0x140b30ecf: shr rcx, 0x3c
    rcx = t3;

    // 0x140b30ed3: mov rax, r10
    rax = v4593;

    // 0x140b30ed6: shr rax, 0x20
    rax = t4;

    // 0x140b30eda: shr rax, cl
    rax = t5;

    // 0x140b30ee7: sub r14, r8
    r14 = v4622;

    // 0x140b30eed: xor rax, r10
    rax = t6;

    // 0x140b30ef0: imul rax, rsi
    rax = t7;

    // 0x140b30efe: mov r11, rbx
    r11 = v4582;

    // 0x140b30f01: xor r11, r10
    r11 = t8;

    // 0x140b30f04: imul r11, r10
    r11 = t9;

    // 0x140b30f08: mov rcx, r11
    rcx = v4662;

    // 0x140b30f0b: shr rcx, 0x3c
    rcx = t10;

    // 0x140b30f0f: mov rsi, r11
    rsi = v4662;

    // 0x140b30f12: shr rsi, 0x20
    rsi = t11;

    // 0x140b30f16: shr rsi, cl
    rsi = t12;

    // 0x140b30f19: xor rsi, r11
    rsi = t13;

    // 0x140b30f1c: imul rsi, r10
    rsi = t14;

    // 0x140b30f20: xor rsi, rax
    rsi = t15;

    // 0x140b30f2d: mov r11, rbx
    r11 = v4582;

    // 0x140b30f30: xor r11, r10
    r11 = t16;

    // 0x140b30f33: imul r11, r10
    r11 = t17;

    // 0x140b30f37: mov rcx, r11
    rcx = v4720;

    // 0x140b30f3a: shr rcx, 0x3c
    rcx = t18;

    // 0x140b30f3e: mov r13, r11
    r13 = v4720;

    // 0x140b30f41: shr r13, 0x20
    r13 = t19;

    // 0x140b30f45: shr r13, cl
    r13 = t20;

    // 0x140b30f52: xor rcx, rsi
    rcx = t21;

    // 0x140b30f55: xor r13, r11
    r13 = t22;

    // 0x140b30f58: imul r13, r10
    r13 = t23;

    // 0x140b30f5c: xor r13, rax
    r13 = t24;

    // 0x140b30f69: xor rsi, r13
    rsi = t25;

    // 0x140b30f6c: or rsi, rcx
    rsi = t26;

    // 0x140b30f79: mov r11, rbx
    r11 = v4582;

    // 0x140b30f7c: xor r11, r10
    r11 = t27;

    // 0x140b30f7f: imul r11, r10
    r11 = t28;

    // 0x140b30f83: mov rcx, r11
    rcx = v4803;

    // 0x140b30f86: shr rcx, 0x3c
    rcx = t29;

    // 0x140b30f8a: mov r13, r11
    r13 = v4803;

    // 0x140b30f8d: shr r13, 0x20
    r13 = t30;

    // 0x140b30f91: shr r13, cl
    r13 = t31;

    // 0x140b30f94: xor r13, r11
    r13 = t32;

    // 0x140b30f97: imul r13, r10
    r13 = t33;

    // 0x140b30f9b: xor r13, rax
    r13 = t34;

    // 0x140b30fa8: xor rcx, r13
    rcx = t35;

    // 0x140b30fb3: mov rdi, r14
    rdi = v4632;

    // 0x140b30fba: or rcx, rsi
    rcx = t36;

    // 0x140b30fc2: sete cl
    rcx = t37;

    // 0x140b30fc5: and ecx, edx
    rcx = t38;

    // 0x140b30fc7: mov r15, rcx
    r15 = v4890;

    // 0x140b30fd4: mov rsi, rbx
    rsi = v4582;

    // 0x140b30fd7: xor rsi, rdx
    rsi = t39;

    // 0x140b30fda: imul rsi, rdx
    rsi = t40;

    // 0x140b30fde: mov rcx, rsi
    rcx = v4910;

    // 0x140b30fe1: shr rcx, 0x3c
    rcx = t41;

    // 0x140b30fe5: mov r10, rsi
    r10 = v4910;

    // 0x140b30fe8: shr r10, 0x20
    r10 = t42;

    // 0x140b30fec: shr r10, cl
    r10 = t43;

    // 0x140b30fef: xor r10, rsi
    r10 = t44;

    // 0x140b30ff2: imul r10, rdx
    r10 = t45;

    // 0x140b30ff6: xor r10, rax
    r10 = t46;

    // 0x140b30ff9: sub r10, r8
    r10 = v4950;

    // 0x140b30ffc: sub r10, r9
    r10 = t47;

    // 0x140b30fff: sub r10, rdi
    r10 = v4965;

    // 0x140b3100c: add rdx, r10
    rdx = t48;

    // 0x140b31019: mov rax, rbx
    rax = v4582;

    // 0x140b3101c: xor rax, rsi
    rax = t49;

    // 0x140b3101f: imul rax, rsi
    rax = t50;

    // 0x140b31023: mov rcx, rax
    rcx = v5002;

    // 0x140b31026: shr rcx, 0x3c
    rcx = t51;

    // 0x140b3102a: mov r10, rax
    r10 = v5002;

    // 0x140b3102d: shr r10, 0x20
    r10 = t52;

    // 0x140b31031: shr r10, cl
    r10 = t53;

    // 0x140b31034: xor r10, rax
    r10 = t54;

    // 0x140b31041: mov r13, rbx
    r13 = v4582;

    // 0x140b31044: xor r13, r11
    r13 = t55;

    // 0x140b31047: imul r13, r11
    r13 = t56;

    // 0x140b3104b: mov rcx, r13
    rcx = v5049;

    // 0x140b3104e: shr rcx, 0x3c
    rcx = t57;

    // 0x140b31052: mov rax, r13
    rax = v5049;

    // 0x140b31055: shr rax, 0x20
    rax = t58;

    // 0x140b31059: shr rax, cl
    rax = t59;

    // 0x140b3105c: imul r10, rsi
    r10 = t60;

    // 0x140b31060: xor rax, r13
    rax = t61;

    // 0x140b31063: imul rax, r11
    rax = t62;

    // 0x140b31067: xor r10, rax
    r10 = t63;

    // 0x140b31074: mov r11, rbx
    r11 = v4582;

    // 0x140b31077: xor r11, rsi
    r11 = t64;

    // 0x140b3107a: imul r11, rsi
    r11 = t65;

    // 0x140b3107e: mov rcx, r11
    rcx = v5111;

    // 0x140b31081: shr rcx, 0x3c
    rcx = t66;

    // 0x140b31085: mov r13, r11
    r13 = v5111;

    // 0x140b31088: shr r13, 0x20
    r13 = t67;

    // 0x140b3108c: shr r13, cl
    r13 = t68;

    // 0x140b31099: xor rcx, r10
    rcx = t69;

    // 0x140b3109c: xor r13, r11
    r13 = t70;

    // 0x140b3109f: imul r13, rsi
    r13 = t71;

    // 0x140b310a3: xor r13, rax
    r13 = t72;

    // 0x140b310b0: xor rsi, r13
    rsi = t73;

    // 0x140b310b3: or rsi, rcx
    rsi = t74;

    // 0x140b310c0: mov r11, rbx
    r11 = v4582;

    // 0x140b310c3: xor r11, r10
    r11 = t75;

    // 0x140b310c6: imul r11, r10
    r11 = t76;

    // 0x140b310ca: mov rcx, r11
    rcx = v5194;

    // 0x140b310cd: shr rcx, 0x3c
    rcx = t77;

    // 0x140b310d1: mov r13, r11
    r13 = v5194;

    // 0x140b310d4: shr r13, 0x20
    r13 = t78;

    // 0x140b310d8: shr r13, cl
    r13 = t79;

    // 0x140b310db: xor r13, r11
    r13 = t80;

    // 0x140b310de: imul r13, r10
    r13 = t81;

    // 0x140b310e2: xor r13, rax
    r13 = t82;

    // 0x140b310ef: xor rcx, r13
    rcx = t83;

    // 0x140b310f2: mov r13, r15
    r13 = v4897;

    // 0x140b310fc: imul rdx, r15
    rdx = t84;

    // 0x140b31100: mov r11, qword ptr [rbp - 0x28]
    r11 = v3777;

    // 0x140b3110a: sub r14, rdi
    r14 = v4632;

    // 0x140b3110d: sub r14, rdx
    r14 = t85;

    // 0x140b3111f: or rcx, rsi
    rcx = t86;

    // 0x140b31127: sete cl
    rcx = t87;

    // 0x140b3112d: mov r10, rcx
    r10 = v5322;

    // 0x140b3113a: mov r11, rbx
    r11 = v4582;

    // 0x140b3113d: xor r11, rsi
    r11 = t88;

    // 0x140b31140: imul r11, rsi
    r11 = t89;

    // 0x140b31144: mov rcx, r11
    rcx = v5342;

    // 0x140b31147: shr rcx, 0x3c
    rcx = t90;

    // 0x140b3114b: mov r15, r11
    r15 = v5342;

    // 0x140b3114e: shr r15, 0x20
    r15 = t91;

    // 0x140b31152: shr r15, cl
    r15 = t92;

    // 0x140b31155: xor r15, r11
    r15 = t93;

    // 0x140b31158: imul r15, rsi
    r15 = t94;

    // 0x140b3115c: xor r15, rax
    r15 = t95;

    // 0x140b3115f: mov rcx, r15
    rcx = v5382;

    // 0x140b31162: sub rcx, r8
    rcx = v5389;

    // 0x140b31165: sub rcx, r9
    rcx = t96;

    // 0x140b31168: sub rcx, rdi
    rcx = v5399;

    // 0x140b3116b: sub rcx, rdx
    rcx = t97;

    // 0x140b3116e: sub rcx, r14
    rcx = v5415;

    // 0x140b3117b: add rax, rcx
    rax = t98;

    // 0x140b3117e: add r8, qword ptr [rbp - 0x68]
    r8 = v2792;

    // 0x140b31185: add r8, rdi
    r8 = v5449;

    // 0x140b31188: add r8, rdx
    r8 = t99;

    // 0x140b3118b: add r8, r14
    r8 = v5465;

    // 0x140b3118e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4063;

    // 0x140b3119a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3610;

    // 0x140b311a1: mov r9, r10
    r9 = v5329;

    // 0x140b311af: add r8, rax
    r8 = v5473;

    // 0x140b311b2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2805;

    // 0x140b311b6: sub rdi, rdx
    rdi = v5534;

    // 0x140b311b9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3554;

    // 0x140b311bd: or rcx, qword ptr [rbp - 0x10]
    rcx = v4478;

    // 0x140b311c1: mov rax, rcx
    rax = v5546;

    // 0x140b311c4: mov r11, rcx
    r11 = v5546;

    // 0x140b311e0: sub rcx, rdx
    rcx = v5581;

    // 0x140b311e3: sub rcx, rax
    rcx = v5589;

    // 0x140b311f7: mov rdx, rdi
    rdx = v5536;

    // 0x140b311fa: sub rdx, rax
    rdx = v5617;

    // 0x140b311fd: mov r10, qword ptr [rbp - 0x18]
    r10 = v4546;

    // 0x140b31201: imul rsi, r10
    rsi = v5607;

    // 0x140b31205: add rcx, rsi
    rcx = v5629;

    // 0x140b31208: sub rdx, rsi
    rdx = t100;

    // 0x140b3120b: or r12, qword ptr [rbp - 0x20]
    r12 = v4859;

    // 0x140b31216: or r13, r12
    r13 = v5250;

    // 0x140b31219: or r13, r9
    r13 = v5667;

    // 0x140b3121c: imul rdx, r13
    rdx = t101;

    // 0x140b31220: mov r14, r13
    r14 = v5674;

    // 0x140b31227: add rdx, rcx
    rdx = t102;

    // 0x140b31238: and rcx, rbx
    rcx = t103;

    // 0x140b3123b: add rcx, rcx
    rcx = t104;

    // 0x140b31248: add rax, rbx
    rax = t105;

    // 0x140b3124b: mov rdx, rax
    rdx = v5736;

    // 0x140b3124e: sub rax, rcx
    rax = t106;

    // 0x140b3125b: lea rsi, [rcx + r8]
    rsi = t107;

    // 0x140b3125f: add rsi, 0x13249
    rsi = t108;

    // 0x140b3126a: add r8, rcx
    r8 = t109;

    // 0x140b31271: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2818;

    // 0x140b31275: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3007;

    // 0x140b3127c: sub rdi, r13
    rdi = t110;

    // 0x140b3127f: mov rcx, r11
    rcx = v5555;

    // 0x140b31290: mov r8, rbx
    r8 = v4582;

    // 0x140b31293: and r8, rsi
    r8 = t111;

    // 0x140b31296: and rdx, rsi
    rdx = t112;

    // 0x140b31299: mov r11, rbx
    r11 = v4582;

    // 0x140b3129c: shr r11, 0x27
    r11 = t113;

    // 0x140b312a0: shr rbx, 0x26
    rbx = t114;

    // 0x140b312a4: and ebx, 0x117a25b
    rbx = t115;

    // 0x140b312ad: adc r11d, 0
    r11 = t116;

    // 0x140b312b1: and rax, rsi
    rax = t117;

    // 0x140b312b7: sbb r11d, ebx
    r11 = t118;

    // 0x140b312ba: add r11d, 0x18bd12d
    r11 = t119;

    // 0x140b312c1: shl r11, 0x27
    r11 = t120;

    // 0x140b312c5: sub rax, r13
    rax = t121;

    // 0x140b312c8: add rax, r11
    rax = t122;

    // 0x140b312cb: lea rdx, [rcx + r13]
    rdx = v5798;

    // 0x140b312cf: sub rax, rcx
    rax = v5921;

    // 0x140b312d2: mov rsi, rdi
    rsi = v5800;

    // 0x140b312d5: sub rsi, rcx
    rsi = v5939;

    // 0x140b312d8: imul rax, r10
    rax = v5931;

    // 0x140b312dc: add rdx, rax
    rdx = t123;

    // 0x140b312df: sub rsi, rax
    rsi = t124;

    // 0x140b312e2: imul rsi, r14
    rsi = t125;

    // 0x140b312e6: add rsi, rdx
    rsi = t126;

    // 0x140b312ed: mov r10, qword ptr [rbp - 0x48]
    r10 = v3610;

    // 0x140b312f4: mov r14, qword ptr [rbp - 0x60]
    r14 = v3020;

    // 0x140b312f8: or eax, r14d
    rax = t127;

    // 0x140b312fb: lea r9d, [r10 + r14]
    r9 = t128;

    // 0x140b312ff: mov ecx, r9d
    rcx = t128;

    // 0x140b31305: mov eax, r14d
    rax = t129;

    // 0x140b3130d: and eax, edx
    rax = t130;

    // 0x140b3130f: and ecx, edx
    rcx = t131;

    // 0x140b31319: mov r11, r10
    r11 = v5992;

    // 0x140b31320: mov r8, r14
    r8 = v5996;

    // 0x140b31323: shr r8, 0x1a
    r8 = t132;

    // 0x140b31327: mov esi, r8d
    rsi = t133;

    // 0x140b3132a: and esi, ebx
    rsi = t134;

    // 0x140b3132c: lea edx, [r11 + r8]
    rdx = t135;

    // 0x140b31330: or r8d, r11d
    r8 = t136;

    // 0x140b31341: seta dil
    rdi = t137;

    // 0x140b3134f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4105;

    // 0x140b31356: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4026;

    // 0x140b31361: add edx, r13d
    rdx = t135;

    // 0x140b31364: mov eax, edx
    rax = t135;

    // 0x140b31366: and eax, ebx
    rax = t138;

    // 0x140b3136b: sub edx, edi
    rdx = t139;

    // 0x140b3136d: and ebx, edx
    rbx = t140;

    // 0x140b3136f: shl rdx, 0x1a
    rdx = t141;

    // 0x140b31373: or r9, rdx
    r9 = v6183;

    // 0x140b31376: shr r14, 0x34
    r14 = t142;

    // 0x140b31381: or edx, r14d
    rdx = t143;

    // 0x140b313a4: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x140b313ab: mov rax, qword ptr [rbp - 0x70]
    rax = v5758;

    // 0x140b313b3: mov rax, qword ptr [rbp - 0x30]
    rax = v5698;

    // 0x140b313bc: mov rax, qword ptr [rbp - 0x38]
    rax = v5973;

    // 0x140b313c5: seta cl
    rcx = t144;

    // 0x140b313c8: add r8d, edi
    r8 = t145;

    // 0x140b313cb: neg r8d
    r8 = t146;

    // 0x140b313d7: sete al
    rax = t147;

    // 0x140b313da: and eax, edi
    rax = t148;

    // 0x140b313dc: or eax, ecx
    rax = t149;

    // 0x140b313de: add eax, edx
    rax = t150;

    // 0x140b313e0: add r10d, r14d
    r10 = t151;

    // 0x140b313e3: add r10d, esi
    r10 = t151;

    // 0x140b313e6: sub r10d, eax
    r10 = t152;

    // 0x140b313f3: and rax, r9
    rax = t153;

    // 0x140b313f6: shl r10, 0x34
    r10 = t154;

    // 0x140b313fa: or rax, r10
    rax = t155;

    // 0x140b313fd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4063;

    // 0x140b3140c: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2968;

    // 0x140b31413: sub rdx, rax
    rdx = t156;

    // 0x140b31419: mov r14, qword ptr [rbp - 0x78]
    r14 = v5674;

    // 0x140b3141d: or rcx, r14
    rcx = v6479;

    // 0x140b31420: mov r9, qword ptr [rbp - 0x18]
    r9 = v4546;

    // 0x140b31424: or r14, r9
    r14 = t157;

    // 0x140b31427: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3554;

    // 0x140b3142b: or r14, rdi
    r14 = v6490;

    // 0x140b3142e: mov r8, qword ptr [rbp - 0x10]
    r8 = v4478;

    // 0x140b31432: or r14, r8
    r14 = v6499;

    // 0x140b31435: imul rdx, r14
    rdx = t158;

    // 0x140b31439: add rdx, rax
    rdx = t159;

    // 0x140b31444: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2994;

    // 0x140b3144b: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3048;

    // 0x140b31452: sub rdx, rsi
    rdx = v6538;

    // 0x140b31455: imul rdx, r14
    rdx = t160;

    // 0x140b31459: add rdx, rsi
    rdx = v6550;

    // 0x140b31464: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3020;

    // 0x140b31468: sub rdx, rax
    rdx = t161;

    // 0x140b3146b: imul rdx, r14
    rdx = t162;

    // 0x140b3146f: add rdx, rax
    rdx = t163;

    // 0x140b3147a: mov rax, qword ptr [rbp - 0xf0]
    rax = v3033;

    // 0x140b31481: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4126;

    // 0x140b31488: sub rax, rdx
    rax = v6606;

    // 0x140b3148b: imul rcx, rax
    rcx = t164;

    // 0x140b3148f: add rcx, rdx
    rcx = v6618;

    // 0x140b314a4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2792;

    // 0x140b314b3: add r15, rsi
    r15 = t165;

    // 0x140b314b6: sub r15, rax
    r15 = v6657;

    // 0x140b314c3: add rcx, r15
    rcx = t166;

    // 0x140b314d0: add rdx, rax
    rdx = v6683;

    // 0x140b314d3: mov r10, qword ptr [rbp - 0x90]
    r10 = v5329;

    // 0x140b314de: add rdx, rcx
    rdx = v6685;

    // 0x140b31524: add rax, rcx
    rax = v6751;

    // 0x140b3152b: sub rcx, rax
    rcx = v6747;

    // 0x140b31538: add rsi, rcx
    rsi = v6773;

    // 0x140b3153b: imul rsi, r9
    rsi = v6775;

    // 0x140b31555: sub rcx, rdi
    rcx = v6787;

    // 0x140b31565: imul r8, qword ptr [rbp - 0x98]
    r8 = t167;

    // 0x140b3156d: or r10, qword ptr [rbp - 0xa0]
    r10 = v5294;

    // 0x140b31574: sub rcx, r8
    rcx = t168;

    // 0x140b31577: add rcx, r9
    rcx = t169;

    // 0x140b3157e: mov r9, qword ptr [rbp - 0x58]
    r9 = v2966;

    // 0x140b31582: mov r10, qword ptr [rbp - 0x28]
    r10 = v5777;

    // 0x140b31586: add r9, r10
    r9 = t170;

    // 0x140b31589: add r9, 0x13249
    r9 = t171;

    // 0x140b31590: add rax, rdx
    rax = v6741;

    // 0x140b31593: add rax, rsi
    rax = v6783;

    // 0x140b31596: add rax, rdi
    rax = v6880;

    // 0x140b31599: add rax, r8
    rax = t172;

    // 0x140b3159c: add rax, rcx
    rax = v6896;

    // 0x140b315a9: add rcx, rax
    rcx = t173;

    // 0x140b315ac: add rcx, r9
    rcx = t174;

    // 0x140b315b6: pop rbp
    rbp = v2057;

    // 0x1403b2700: mov rsp, r12
    rsp = v6291;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6306;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6319;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6519;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6554;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6587;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6622;

    // 0x1400cd209: mov rdi, r8
    rdi = v6962;

    // 0x1400cd20c: mov r15, rdx
    r15 = v7012;

    // 0x1400cd20f: mov rbx, rcx
    rbx = v6956;

    // 0x1400cd21c: mov r12, r8
    r12 = v6962;

    // 0x1400cd21f: imul r12, rax
    r12 = t175;

    // 0x1400cd223: mov rdx, r12
    rdx = v7136;

    // 0x1400cd226: shr rdx, 0x20
    rdx = t176;

    // 0x1400cd22a: mov rcx, r12
    rcx = v7136;

    // 0x1400cd22d: shr rcx, 0x3c
    rcx = t177;

    // 0x1400cd231: shr rdx, cl
    rdx = t178;

    // 0x1400cd237: sete cl
    rcx = t179;

    // 0x1400cd23d: sete r8b
    r8 = t180;

    // 0x1400cd241: or r8b, cl
    r8 = t181;

    // 0x1400cd423: pop rbx
    rbx = v7006;

    // 0x1400cd424: pop rdi
    rdi = v7008;

    // 0x1400cd425: pop rsi
    rsi = v6976;

    // 0x1400cd426: pop r12
    r12 = v6966;

    // 0x1400cd428: pop r13
    r13 = v6990;

    // 0x1400cd42a: pop r14
    r14 = v6968;

    // 0x1400cd42c: pop r15
    r15 = v6992;

    // 0x14038d0ae: pop rax
    rax = v7198;

    // 0x14038d0c9: pop rax
    rax = v7452;

    // 0x14038d18b: pop rbx
    rbx = v7208;

    // 0x14038d18c: pop rax
    rax = v7499;

    // 0x14008b49f: mov rax, qword ptr [r12]
    rax = v7848;

    // 0x142aac885: mov rbp, rsp
    rbp = v7941;

    // 0x142aac88f: mov rax, qword ptr [r12]
    rax = v7881;

    // 0x142aac897: mov rax, qword ptr [r12 + 8]
    rax = v7172;

    // 0x142aac8a0: mov rax, qword ptr [r12 + 0x30]
    rax = v7183;

    // 0x142aac8ac: mov r9, r12
    r9 = v7844;

    // 0x142aac8af: mov r12, qword ptr [r12 + 0x198]
    r12 = v7902;

    // 0x142aac8e9: mov rbx, qword ptr [r9 + 0xa8]
    rbx = v7486;

    // 0x142aac8fa: mov rcx, rax
    rcx = v8052;

    // 0x142aac90d: mov rdx, qword ptr [r9 + 0x48]
    rdx = v7217;

    // 0x142aac911: imul rdi, r8
    rdi = v8072;

    // 0x142aac91b: mov r14, r9
    r14 = v8002;

    // 0x142aac922: mov r15, qword ptr [r9 + 0x50]
    r15 = v7223;

    // 0x142aac935: mov r11, qword ptr [r9 + 0x88]
    r11 = v7214;

    // 0x142aac943: mov rcx, qword ptr [r9 + 0xc0]
    rcx = v7561;

    // 0x142aac94e: mov rcx, qword ptr [r9 + 0xe8]
    rcx = v6986;

    // 0x142aac95c: mov rcx, qword ptr [r9 + 0xf0]
    rcx = v7577;

    // 0x142aac967: mov rdi, qword ptr [r9 + 0xf8]
    rdi = v7220;

    // 0x142aac96e: mov r10, qword ptr [r9 + 0x100]
    r10 = v7226;

    // 0x142aac97c: mov rcx, qword ptr [r9 + 0x120]
    rcx = v6998;

    // 0x142aac987: mov r13, qword ptr [r9 + 0x150]
    r13 = v7574;

    // 0x142aac995: mov rcx, qword ptr [r9 + 0x158]
    rcx = v7211;

    // 0x142aac9bc: mov r9, qword ptr [r14 + 0x170]
    r9 = v7158;

    // 0x142aac9e5: mov r9, rax
    r9 = v8052;

    // 0x142aac9f8: imul r10, r8
    r10 = v8309;

    // 0x142aaca1d: mov r9, rax
    r9 = v8052;

    // 0x142aaca30: imul r10, r8
    r10 = v8371;

    // 0x142aaca55: mov rdi, rax
    rdi = v8052;

    // 0x142aaca68: imul r9, r8
    r9 = v8433;

    // 0x142aaca8d: mov rsi, rax
    rsi = v8052;

    // 0x142aacaa0: imul rdi, r8
    rdi = v8495;

    // 0x142aacac5: mov rsi, rax
    rsi = v8052;

    // 0x142aacad8: imul rdi, r8
    rdi = v8557;

    // 0x142aacafd: mov rsi, rax
    rsi = v8052;

    // 0x142aacb10: imul rdi, r8
    rdi = v8619;

    // 0x142aacb24: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8197;

    // 0x142aacb39: mov rdx, rax
    rdx = v8052;

    // 0x142aacb4c: imul rsi, r8
    rsi = v8683;

    // 0x142aacb71: mov rdx, rax
    rdx = v8052;

    // 0x142aacb84: imul rsi, r8
    rsi = v8745;

    // 0x142aacba9: mov rdx, rax
    rdx = v8052;

    // 0x142aacbe6: imul rsi, r8
    rsi = v8815;

    // 0x142aacbfb: mov r10, qword ptr [rbp - 0x60]
    r10 = v8143;

    // 0x142aacc09: mov rsi, r13
    rsi = v8894;

    // 0x142aacc1c: imul rdi, r8
    rdi = v8908;

    // 0x142aacc3e: mov rdx, rax
    rdx = v8052;

    // 0x142aacc51: imul rsi, r8
    rsi = v8962;

    // 0x142aaccbb: mov rdx, rax
    rdx = v8052;

    // 0x142aaccce: imul rsi, r8
    rsi = v9105;

    // 0x142aaccf5: imul rdx, r8
    rdx = v9152;

    // 0x142aacd31: mov rdx, rbx
    rdx = v8048;

    // 0x142aacd4b: mov rax, r10
    rax = v8884;

    // 0x142aacd4e: mov rsi, r10
    rsi = v8884;

    // 0x142aacd92: mov r10, rax
    r10 = v9346;

    // 0x142aacdbf: imul rdx, r8
    rdx = v9384;

    // 0x142aacde4: mov rdx, rsi
    rdx = v9279;

    // 0x142aacdfd: imul rax, r8
    rax = v9471;

    // 0x142aace15: mov r13, qword ptr [rbp - 0x50]
    r13 = v7976;

    // 0x142aace19: mov rsi, r13
    rsi = v9504;

    // 0x142aace1c: xor rsi, r9
    rsi = t182;

    // 0x142aace1f: imul rsi, r9
    rsi = t183;

    // 0x142aace23: mov rcx, rsi
    rcx = v9515;

    // 0x142aace26: shr rcx, 0x3c
    rcx = t184;

    // 0x142aace2a: mov rax, rsi
    rax = v9515;

    // 0x142aace2d: shr rax, 0x20
    rax = t185;

    // 0x142aace31: shr rax, cl
    rax = t186;

    // 0x142aace3e: mov r11, r13
    r11 = v9504;

    // 0x142aace41: xor r11, rdi
    r11 = t187;

    // 0x142aace44: imul r11, rdi
    r11 = t188;

    // 0x142aace48: mov rcx, r11
    rcx = v9555;

    // 0x142aace4b: shr rcx, 0x3c
    rcx = t189;

    // 0x142aace4f: mov rdx, r11
    rdx = v9555;

    // 0x142aace52: shr rdx, 0x20
    rdx = t190;

    // 0x142aace56: shr rdx, cl
    rdx = t191;

    // 0x142aace59: xor rax, rsi
    rax = t192;

    // 0x142aace5c: imul rax, r9
    rax = t193;

    // 0x142aace60: mov r9, rax
    r9 = v9591;

    // 0x142aace63: xor rdx, r11
    rdx = t194;

    // 0x142aace66: imul rdx, rdi
    rdx = t195;

    // 0x142aace74: mov rsi, r13
    rsi = v9504;

    // 0x142aace77: xor rsi, rax
    rsi = t196;

    // 0x142aace7a: imul rsi, rax
    rsi = t197;

    // 0x142aace7e: mov rcx, rsi
    rcx = v9619;

    // 0x142aace81: shr rcx, 0x3c
    rcx = t198;

    // 0x142aace85: mov r11, rsi
    r11 = v9619;

    // 0x142aace88: shr r11, 0x20
    r11 = t199;

    // 0x142aace8c: shr r11, cl
    r11 = t200;

    // 0x142aace8f: xor r11, rsi
    r11 = t201;

    // 0x142aace92: imul r11, rax
    r11 = t202;

    // 0x142aacebf: mov rax, qword ptr [rbp - 0x10]
    rax = v9258;

    // 0x142aacec3: imul rax, r8
    rax = v9711;

    // 0x142aacecb: mov rax, qword ptr [rbp - 0x18]
    rax = v9308;

    // 0x142aacecf: imul rax, r8
    rax = v9728;

    // 0x142aaced7: mov rbx, r10
    rbx = v9354;

    // 0x142aaceda: imul rbx, r8
    rbx = v9745;

    // 0x142aacede: mov r14, r8
    r14 = v8046;

    // 0x142aacee1: xor r9, rdx
    r9 = t203;

    // 0x142aacef5: add rdi, r9
    rdi = t204;

    // 0x142aacef8: xor r11, rdx
    r11 = t205;

    // 0x142aacf08: sete r8b
    r8 = t206;

    // 0x142aacf1a: mov rsi, r13
    rsi = v9504;

    // 0x142aacf1d: xor rsi, rax
    rsi = t207;

    // 0x142aacf20: imul rsi, rax
    rsi = t208;

    // 0x142aacf24: mov rcx, rsi
    rcx = v9815;

    // 0x142aacf27: shr rcx, 0x3c
    rcx = t209;

    // 0x142aacf2b: mov r11, rsi
    r11 = v9815;

    // 0x142aacf2e: shr r11, 0x20
    r11 = t210;

    // 0x142aacf32: shr r11, cl
    r11 = t211;

    // 0x142aacf35: xor r11, rsi
    r11 = t212;

    // 0x142aacf38: imul r11, rax
    r11 = t213;

    // 0x142aacf3c: xor r11, rdx
    r11 = t214;

    // 0x142aacf4e: sete al
    rax = t215;

    // 0x142aacf51: mov r9d, eax
    r9 = t216;

    // 0x142aacf61: xor r13, rax
    r13 = t217;

    // 0x142aacf64: imul r13, rax
    r13 = t218;

    // 0x142aacf68: mov rcx, r13
    rcx = v9900;

    // 0x142aacf6b: shr rcx, 0x3c
    rcx = t219;

    // 0x142aacf6f: mov r11, r13
    r11 = v9900;

    // 0x142aacf72: shr r11, 0x20
    r11 = t220;

    // 0x142aacf76: shr r11, cl
    r11 = t221;

    // 0x142aacf79: xor r11, r13
    r11 = t222;

    // 0x142aacf7c: imul r11, rax
    r11 = t223;

    // 0x142aacf80: xor r11, rdx
    r11 = t224;

    // 0x142aacf83: mov esi, r9d
    rsi = t216;

    // 0x142aacf86: and sil, r8b
    rsi = t225;

    // 0x142aacf98: sete cl
    rcx = t226;

    // 0x142aacf9b: mov r9d, ecx
    r9 = t227;

    // 0x142aacfab: mov r8, qword ptr [rbp - 0x48]
    r8 = v8223;

    // 0x142aacfaf: mov r11, r8
    r11 = v9987;

    // 0x142aacfb2: xor r11, rdx
    r11 = t228;

    // 0x142aacfb5: imul r11, rdx
    r11 = t229;

    // 0x142aacfb9: mov rcx, r11
    rcx = v9998;

    // 0x142aacfbc: shr rcx, 0x3c
    rcx = t230;

    // 0x142aacfc0: mov rax, r11
    rax = v9998;

    // 0x142aacfc3: shr rax, 0x20
    rax = t231;

    // 0x142aacfc7: shr rax, cl
    rax = t232;

    // 0x142aacfd4: mov r13, qword ptr [rbp - 0x58]
    r13 = v9692;

    // 0x142aacfdc: xor rax, r11
    rax = t233;

    // 0x142aacfdf: imul rax, rdx
    rax = t234;

    // 0x142aacfed: mov r15, r8
    r15 = v9987;

    // 0x142aacff0: mov r10, r8
    r10 = v9987;

    // 0x142aacff3: xor r15, r11
    r15 = t235;

    // 0x142aacff6: imul r15, r11
    r15 = t236;

    // 0x142aacffa: mov rcx, r15
    rcx = v10066;

    // 0x142aacffd: shr rcx, 0x3c
    rcx = t237;

    // 0x142aad001: mov rdx, r15
    rdx = v10066;

    // 0x142aad004: shr rdx, 0x20
    rdx = t238;

    // 0x142aad008: shr rdx, cl
    rdx = t239;

    // 0x142aad00b: xor rdx, r15
    rdx = t240;

    // 0x142aad00e: imul rdx, r11
    rdx = t241;

    // 0x142aad012: movzx ecx, sil
    rcx = t242;

    // 0x142aad016: and ecx, r9d
    rcx = t243;

    // 0x142aad01d: imul rdi, rcx
    rdi = t244;

    // 0x142aad021: mov r11, r14
    r11 = v9751;

    // 0x142aad03b: sub rsi, rdi
    rsi = t245;

    // 0x142aad045: imul rsi, rcx
    rsi = v10157;

    // 0x142aad049: xor rax, rdx
    rax = t246;

    // 0x142aad05c: sete r12b
    r12 = t247;

    // 0x142aad071: mov rax, r10
    rax = v10057;

    // 0x142aad074: mov r14, r10
    r14 = v10057;

    // 0x142aad077: xor rax, r8
    rax = t248;

    // 0x142aad07a: imul rax, r8
    rax = t249;

    // 0x142aad07e: mov rcx, rax
    rcx = v10232;

    // 0x142aad081: shr rcx, 0x3c
    rcx = t250;

    // 0x142aad085: mov r15, rax
    r15 = v10232;

    // 0x142aad088: shr r15, 0x20
    r15 = t251;

    // 0x142aad08c: shr r15, cl
    r15 = t252;

    // 0x142aad099: mov r13, qword ptr [rbp - 0x28]
    r13 = v9210;

    // 0x142aad09d: mov r10, qword ptr [rbp - 0x20]
    r10 = v9172;

    // 0x142aad0a5: xor r15, rax
    r15 = t253;

    // 0x142aad0a8: imul r15, r8
    r15 = t254;

    // 0x142aad0ac: xor r15, rdx
    r15 = t255;

    // 0x142aad0c3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9713;

    // 0x142aad0cf: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9730;

    // 0x142aad0df: sete r15b
    r15 = t256;

    // 0x142aad0f1: mov r13, r14
    r13 = v10223;

    // 0x142aad0f4: mov rax, r14
    rax = v10223;

    // 0x142aad0f7: xor r13, r9
    r13 = t257;

    // 0x142aad0fa: imul r13, r9
    r13 = t258;

    // 0x142aad0fe: mov rcx, r13
    rcx = v10359;

    // 0x142aad101: shr rcx, 0x3c
    rcx = t259;

    // 0x142aad105: mov r8, r13
    r8 = v10359;

    // 0x142aad108: shr r8, 0x20
    r8 = t260;

    // 0x142aad10c: shr r8, cl
    r8 = t261;

    // 0x142aad119: mov rbx, qword ptr [rbp - 0x98]
    rbx = v9415;

    // 0x142aad120: mov r14, qword ptr [rbp - 0x88]
    r14 = v9483;

    // 0x142aad12b: xor r8, r13
    r8 = t262;

    // 0x142aad12e: imul r8, r9
    r8 = t263;

    // 0x142aad132: mov ebx, r12d
    rbx = t264;

    // 0x142aad135: and bl, r15b
    rbx = t265;

    // 0x142aad138: and bl, r11b
    rbx = t266;

    // 0x142aad13b: xor r8, rdx
    r8 = t267;

    // 0x142aad14e: sete r13b
    r13 = t268;

    // 0x142aad15c: xor rax, r11
    rax = t269;

    // 0x142aad15f: imul rax, r11
    rax = t270;

    // 0x142aad163: mov rcx, rax
    rcx = v10468;

    // 0x142aad166: shr rcx, 0x3c
    rcx = t271;

    // 0x142aad16a: mov r9, rax
    r9 = v10468;

    // 0x142aad16d: shr r9, 0x20
    r9 = t272;

    // 0x142aad171: shr r9, cl
    r9 = t273;

    // 0x142aad174: xor r9, rax
    r9 = t274;

    // 0x142aad177: imul r9, r11
    r9 = t275;

    // 0x142aad17b: xor r9, rdx
    r9 = t276;

    // 0x142aad17e: sub r9, rdi
    r9 = t277;

    // 0x142aad181: sub r9, rsi
    r9 = t278;

    // 0x142aad18e: add rax, r9
    rax = t279;

    // 0x142aad191: add rdi, qword ptr [rbp - 0x70]
    rdi = t280;

    // 0x142aad195: add rdi, rsi
    rdi = t281;

    // 0x142aad1a2: add rcx, rdi
    rcx = t282;

    // 0x142aad1a5: mov rsi, rcx
    rsi = v10559;

    // 0x142aad1a8: movzx r15d, bl
    r15 = t283;

    // 0x142aad1ac: and r15d, r13d
    r15 = t284;

    // 0x142aad1af: mov r12, qword ptr [rbp - 0x78]
    r12 = v8004;

    // 0x142aad1bc: mov rdx, r10
    rdx = v10325;

    // 0x142aad1c2: imul rax, r15
    rax = t285;

    // 0x142aad1c6: mov r11, rsi
    r11 = v10567;

    // 0x142aad1c9: add r11, rax
    r11 = t286;

    // 0x142aad1da: mov r9, qword ptr [rbp - 0x50]
    r9 = v7976;

    // 0x142aad1de: lea rcx, [r9 + rax]
    rcx = t287;

    // 0x142aad1e2: mov r8, qword ptr [rbp - 0x38]
    r8 = v10111;

    // 0x142aad1e6: mov rdi, r8
    rdi = v10640;

    // 0x142aad1e9: imul rdi, rcx
    rdi = t288;

    // 0x142aad1ed: sub rdx, rdi
    rdx = t289;

    // 0x142aad1f0: add rdx, rax
    rdx = t290;

    // 0x142aad1f3: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10165;

    // 0x142aad1f7: imul rdx, rsi
    rdx = v10656;

    // 0x142aad1fb: sub rcx, rdi
    rcx = t291;

    // 0x142aad1fe: sub rcx, rdx
    rcx = t292;

    // 0x142aad201: add rdx, rdi
    rdx = t293;

    // 0x142aad20e: add rax, rdx
    rax = t294;

    // 0x142aad211: imul rcx, r15
    rcx = t295;

    // 0x142aad215: add rax, rcx
    rax = t296;

    // 0x142aad218: mov r14, qword ptr [rbp - 0x80]
    r14 = v8002;

    // 0x142aad22b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v7989;

    // 0x142aad232: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8210;

    // 0x142aad239: sub rcx, rdx
    rcx = t297;

    // 0x142aad244: or r11, r15
    r11 = v10574;

    // 0x142aad247: mov rax, rcx
    rax = v10755;

    // 0x142aad24a: imul rax, r11
    rax = t298;

    // 0x142aad24e: add rax, rdx
    rax = t299;

    // 0x142aad258: mov rax, qword ptr [rbp - 0xe8]
    rax = v8115;

    // 0x142aad25f: sub rax, rcx
    rax = v10806;

    // 0x142aad262: imul rax, r11
    rax = t300;

    // 0x142aad266: add rax, rcx
    rax = v10816;

    // 0x142aad26d: mov rax, qword ptr [rbp - 0xd0]
    rax = v8130;

    // 0x142aad274: sub rax, r9
    rax = t301;

    // 0x142aad277: mov rcx, rsi
    rcx = v10664;

    // 0x142aad27a: or rcx, r8
    rcx = t302;

    // 0x142aad27d: or rcx, r15
    rcx = t303;

    // 0x142aad280: imul rax, rcx
    rax = t304;

    // 0x142aad284: add rax, r9
    rax = t305;

    // 0x142aad298: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8048;

    // 0x142aad2cb: imul rdi, rcx
    rdi = t306;

    // 0x142aad2cf: add r8, rdi
    r8 = t307;

    // 0x142aad2d9: mov rdx, r10
    rdx = v10325;

    // 0x142aad2dc: mov rax, qword ptr [rbp - 0x48]
    rax = v8223;

    // 0x142aad2e0: or rdx, rax
    rdx = v10947;

    // 0x142aad2e3: lea rdi, [r10 + rax]
    rdi = v10947;

    // 0x142aad2e7: mov r8, rdi
    r8 = v10956;

    // 0x142aad2f7: mov r9, rax
    r9 = v10947;

    // 0x142aad2fa: and r9, rdx
    r9 = t308;

    // 0x142aad2fd: and r8, rdx
    r8 = t309;

    // 0x142aad304: shr rax, 0x27
    rax = t310;

    // 0x142aad30b: or ebx, eax
    rbx = t311;

    // 0x142aad310: adc r10d, eax
    r10 = t312;

    // 0x142aad319: sbb r10d, ebx
    r10 = t313;

    // 0x142aad31c: shl r10, 0x27
    r10 = t314;

    // 0x142aad320: or r10, rdi
    r10 = v11051;

    // 0x142aad323: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v8156;

    // 0x142aad32a: sub rdx, r10
    rdx = t315;

    // 0x142aad32d: imul rdx, r11
    rdx = t316;

    // 0x142aad331: add rdx, r10
    rdx = t317;

    // 0x142aad361: add r8, qword ptr [rbp - 0x68]
    r8 = v11110;

    // 0x142aad368: imul r8, rcx
    r8 = t318;

    // 0x142aad379: add rcx, r8
    rcx = t319;

    // 0x142aad383: mov rdi, qword ptr [rbp - 0x100]
    rdi = v8184;

    // 0x142aad38a: mov rax, qword ptr [rbp - 0x20]
    rax = v10310;

    // 0x142aad38e: sub rdi, rax
    rdi = v11161;

    // 0x142aad391: imul rdi, r11
    rdi = t320;

    // 0x142aad395: add rdi, rax
    rdi = v11173;

    // 0x142aad398: mov rdx, qword ptr [rbp - 0x108]
    rdx = v8249;

    // 0x142aad3b0: mov r8, qword ptr [rbp - 0x110]
    r8 = v8236;

    // 0x142aad3ca: mov eax, dword ptr [rbp - 0x2c]
    rax = t321;

    // 0x142aad3cd: and al, byte ptr [rbp - 1]
    rax = t322;

    // 0x142aad3d0: movzx eax, al
    rax = t323;

    // 0x142aad3d3: mov edx, dword ptr [rbp - 0x30]
    rdx = t324;

    // 0x142aad3d6: and edx, eax
    rdx = t325;

    // 0x142aad3d8: mov rax, qword ptr [rbp - 0x90]
    rax = v9751;

    // 0x142aad3df: mov rsi, r12
    rsi = v10581;

    // 0x142aad3e4: or edx, esi
    rdx = t326;

    // 0x142aad3e6: and r13b, byte ptr [rbp - 0x28]
    r13 = t327;

    // 0x142aad3ea: and r13b, al
    r13 = t328;

    // 0x142aad3ed: movzx esi, r13b
    rsi = t329;

    // 0x142aad3f1: mov rax, qword ptr [rbp - 0xa0]
    rax = v10206;

    // 0x142aad3f8: and eax, esi
    rax = t330;

    // 0x142aad3fa: or eax, edx
    rax = t331;

    // 0x142aad400: mul rcx
    rax = t332;
    rdx = t333;

    // 0x142aad403: or rdx, r8
    rdx = v11310;

    // 0x142aad406: add rax, qword ptr [rbp - 0xd8]
    rax = t334;

    // 0x142aad40d: adc rdx, qword ptr [rbp - 0xe0]
    rdx = t335;

    // 0x142aad414: mov r12, r14
    r12 = v10716;

    // 0x142aad42c: mov rdx, qword ptr [rbp - 0x118]
    rdx = v8262;

    // 0x142aad433: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v9661;

    // 0x142aad43a: sub rdx, rsi
    rdx = t336;

    // 0x142aad447: add rdx, rax
    rdx = t337;

    // 0x142aad44a: mov rcx, rdx
    rcx = v11386;

    // 0x142aad44d: mov rdi, qword ptr [rbp - 0x38]
    rdi = v10111;

    // 0x142aad451: imul rcx, rdi
    rcx = t338;

    // 0x142aad455: add rsi, rcx
    rsi = t339;

    // 0x142aad458: mov r8, qword ptr [rbp - 0x10]
    r8 = v10327;

    // 0x142aad45c: sub r8, rsi
    r8 = t340;

    // 0x142aad45f: add r8, rax
    r8 = t341;

    // 0x142aad462: sub rdx, rcx
    rdx = t342;

    // 0x142aad465: add rcx, qword ptr [rbp - 0x58]
    rcx = t343;

    // 0x142aad469: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10165;

    // 0x142aad46d: imul r8, rsi
    r8 = v11420;

    // 0x142aad471: sub rdx, r8
    rdx = t344;

    // 0x142aad474: add rcx, r8
    rcx = t345;

    // 0x142aad477: imul rdx, r15
    rdx = t346;

    // 0x142aad47b: add rcx, rdx
    rcx = t347;

    // 0x142aad48f: add rax, qword ptr [rbp - 0xb8]
    rax = t348;

    // 0x142aad4a4: imul rax, rdi
    rax = t349;

    // 0x142aad4a8: add rcx, rax
    rcx = t350;

    // 0x142aad4bc: imul rax, rdi
    rax = t351;

    // 0x142aad4ca: imul rcx, rdi
    rcx = t352;

    // 0x142aad4d8: add rdx, rcx
    rdx = t353;

    // 0x142aad4db: imul rdx, rsi
    rdx = v11546;

    // 0x142aad4df: sub rcx, rdx
    rcx = t354;

    // 0x142aad4ec: add rdi, rcx
    rdi = t355;

    // 0x142aad4ef: imul rdi, r15
    rdi = t356;

    // 0x142aad4f3: add rax, qword ptr [rbp - 0x60]
    rax = t357;

    // 0x142aad4f7: add rax, rdx
    rax = t358;

    // 0x142aad4fa: add rax, rdi
    rax = t359;

    // 0x142aad4fd: add rax, qword ptr [rbp - 0x18]
    rax = t360;

    // 0x142aad50b: add rcx, rax
    rcx = t361;

    // 0x142aad515: pop rbp
    rbp = v6998;

    // 0x140436b70: mov rsp, r12
    rsp = v11337;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10708;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10785;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7217;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10820;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10869;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11079;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11142;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7220;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11177;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6994;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6998;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7000;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7574;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7211;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t362;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11470;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11654;

    // 0x14014ff7b: mov rax, rcx
    rax = v11648;

    // 0x14014ff88: mov r10, rsi
    r10 = v11783;

    // 0x14014ff8b: imul r10, r8
    r10 = t363;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11791;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t364;

    // 0x14014ff96: mov rcx, r10
    rcx = v11791;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t365;

    // 0x14014ff9d: shr rbx, cl
    rbx = t366;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11705;

    // 0x14014ffa3: xor rbx, r10
    rbx = t367;

    // 0x14014ffa6: imul rbx, r8
    rbx = t368;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t369;

    // 0x14014ffad: shl rax, 0x30
    rax = t370;

    // 0x14014ffb1: or rax, r9
    rax = t371;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t372;

    // 0x14014ffc9: neg rcx
    rcx = t373;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t374;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t375;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t376;

    // 0x14014fff8: imul rdx, rbx
    rdx = t377;

    // 0x140150003: sub r9, rdx
    r9 = t378;

    // 0x140150006: mov rdx, rax
    rdx = v11847;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t379;
    *(uint8_t*)0x7fff001fee4e = t380;
    *(uint8_t*)0x7fff001fee4d = t381;
    *(uint8_t*)0x7fff001fee4c = t382;
    *(uint8_t*)0x7fff001fee4b = t383;
    *(uint8_t*)0x7fff001fee4a = t384;
    *(uint8_t*)0x7fff001fee49 = t385;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t386;
    *(uint8_t*)0x7fff001fee76 = t387;
    *(uint8_t*)0x7fff001fee75 = t388;
    *(uint8_t*)0x7fff001fee74 = t389;
    *(uint8_t*)0x7fff001fee73 = t390;
    *(uint8_t*)0x7fff001fee72 = t391;
    *(uint8_t*)0x7fff001fee71 = t392;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t393;
    *(uint8_t*)0x7fff001fee96 = t394;
    *(uint8_t*)0x7fff001fee95 = t395;
    *(uint8_t*)0x7fff001fee94 = t396;
    *(uint8_t*)0x7fff001fee93 = t397;
    *(uint8_t*)0x7fff001fee92 = t398;
    *(uint8_t*)0x7fff001fee91 = t399;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t400;
    *(uint8_t*)0x7fff001feece = t401;
    *(uint8_t*)0x7fff001feecd = t402;
    *(uint8_t*)0x7fff001feecc = t403;
    *(uint8_t*)0x7fff001feecb = t404;
    *(uint8_t*)0x7fff001feeca = t405;
    *(uint8_t*)0x7fff001feec9 = t406;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t407;
    *(uint8_t*)0x7fff001fee26 = t408;
    *(uint8_t*)0x7fff001fee25 = t409;
    *(uint8_t*)0x7fff001fee24 = t410;
    *(uint8_t*)0x7fff001fee23 = t411;
    *(uint8_t*)0x7fff001fee22 = t412;
    *(uint8_t*)0x7fff001fee21 = t413;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t414;
    *(uint8_t*)0x7fff001fef2e = t415;
    *(uint8_t*)0x7fff001fef2d = t416;
    *(uint8_t*)0x7fff001fef2c = t417;
    *(uint8_t*)0x7fff001fef2b = t418;
    *(uint8_t*)0x7fff001fef2a = t419;
    *(uint8_t*)0x7fff001fef29 = t420;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t421;
    *(uint8_t*)0x7fff001fef3e = t422;
    *(uint8_t*)0x7fff001fef3d = t423;
    *(uint8_t*)0x7fff001fef3c = t424;
    *(uint8_t*)0x7fff001fef3b = t425;
    *(uint8_t*)0x7fff001fef3a = t426;
    *(uint8_t*)0x7fff001fef39 = t427;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t428;
    *(uint8_t*)0x7fff001fef46 = t429;
    *(uint8_t*)0x7fff001fef45 = t430;
    *(uint8_t*)0x7fff001fef44 = t431;
    *(uint8_t*)0x7fff001fef43 = t432;
    *(uint8_t*)0x7fff001fef42 = t433;
    *(uint8_t*)0x7fff001fef41 = t434;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t435;
    *(uint8_t*)0x7fff001fef66 = t436;
    *(uint8_t*)0x7fff001fef65 = t437;
    *(uint8_t*)0x7fff001fef64 = t438;
    *(uint8_t*)0x7fff001fef63 = t439;
    *(uint8_t*)0x7fff001fef62 = t440;
    *(uint8_t*)0x7fff001fef61 = t441;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t442;
    *(uint8_t*)0x7fff001fef96 = t443;
    *(uint8_t*)0x7fff001fef95 = t444;
    *(uint8_t*)0x7fff001fef94 = t445;
    *(uint8_t*)0x7fff001fef93 = t446;
    *(uint8_t*)0x7fff001fef92 = t447;
    *(uint8_t*)0x7fff001fef91 = t448;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t449;
    *(uint8_t*)0x7fff001fef9e = t450;
    *(uint8_t*)0x7fff001fef9d = t451;
    *(uint8_t*)0x7fff001fef9c = t452;
    *(uint8_t*)0x7fff001fef9b = t453;
    *(uint8_t*)0x7fff001fef9a = t454;
    *(uint8_t*)0x7fff001fef99 = t455;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t456;
    *(uint8_t*)0x7fff001fefb6 = t457;
    *(uint8_t*)0x7fff001fefb5 = t458;
    *(uint8_t*)0x7fff001fefb4 = t459;
    *(uint8_t*)0x7fff001fefb3 = t460;
    *(uint8_t*)0x7fff001fefb2 = t461;
    *(uint8_t*)0x7fff001fefb1 = t462;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403c0091: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d1f150: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d1f161: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b308d4: push rbp
    *(uint8_t*)0x7fff001fee37 = t435;
    *(uint8_t*)0x7fff001fee36 = t436;
    *(uint8_t*)0x7fff001fee35 = t437;
    *(uint8_t*)0x7fff001fee34 = t438;
    *(uint8_t*)0x7fff001fee33 = t439;
    *(uint8_t*)0x7fff001fee32 = t440;
    *(uint8_t*)0x7fff001fee31 = t441;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b308e3: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x140b308ec: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t463;
    *(uint8_t*)0x7fff001fee06 = t464;
    *(uint8_t*)0x7fff001fee05 = t465;
    *(uint8_t*)0x7fff001fee04 = t466;
    *(uint8_t*)0x7fff001fee03 = t467;
    *(uint8_t*)0x7fff001fee02 = t468;
    *(uint8_t*)0x7fff001fee01 = t469;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x140b308f5: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t470;
    *(uint8_t*)0x7fff001fedfe = t471;
    *(uint8_t*)0x7fff001fedfd = t472;
    *(uint8_t*)0x7fff001fedfc = t473;
    *(uint8_t*)0x7fff001fedfb = t474;
    *(uint8_t*)0x7fff001fedfa = t475;
    *(uint8_t*)0x7fff001fedf9 = t476;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x140b30920: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x228b05a8afb3bec7;

    // 0x140b30934: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x228b05a8afb3bec8;

    // 0x140b30948: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x140b3094f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2894;

    // 0x140b3096e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t477;
    *(uint8_t*)0x7fff001fed86 = t478;
    *(uint8_t*)0x7fff001fed85 = t479;
    *(uint8_t*)0x7fff001fed84 = t480;
    *(uint8_t*)0x7fff001fed83 = t481;
    *(uint8_t*)0x7fff001fed82 = t482;
    *(uint8_t*)0x7fff001fed81 = t483;
    *(uint64_t*)0x7fff001fed80 = v2933;

    // 0x140b3098f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t484;
    *(uint8_t*)0x7fff001fed56 = t485;
    *(uint8_t*)0x7fff001fed55 = t486;
    *(uint8_t*)0x7fff001fed54 = t487;
    *(uint8_t*)0x7fff001fed53 = t488;
    *(uint8_t*)0x7fff001fed52 = t489;
    *(uint8_t*)0x7fff001fed51 = t490;
    *(uint64_t*)0x7fff001fed50 = v2968;

    // 0x140b3099e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2981;

    // 0x140b309aa: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t491;
    *(uint8_t*)0x7fff001fed4e = t492;
    *(uint8_t*)0x7fff001fed4d = t493;
    *(uint8_t*)0x7fff001fed4c = t494;
    *(uint8_t*)0x7fff001fed4b = t495;
    *(uint8_t*)0x7fff001fed4a = t496;
    *(uint8_t*)0x7fff001fed49 = t497;
    *(uint64_t*)0x7fff001fed48 = v2994;

    // 0x140b309b9: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t498;
    *(uint8_t*)0x7fff001fed6e = t499;
    *(uint8_t*)0x7fff001fed6d = t500;
    *(uint8_t*)0x7fff001fed6c = t501;
    *(uint8_t*)0x7fff001fed6b = t502;
    *(uint8_t*)0x7fff001fed6a = t503;
    *(uint8_t*)0x7fff001fed69 = t504;
    *(uint64_t*)0x7fff001fed68 = v3007;

    // 0x140b309c8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t505;
    *(uint8_t*)0x7fff001fedd6 = t506;
    *(uint8_t*)0x7fff001fedd5 = t507;
    *(uint8_t*)0x7fff001fedd4 = t508;
    *(uint8_t*)0x7fff001fedd3 = t509;
    *(uint8_t*)0x7fff001fedd2 = t510;
    *(uint8_t*)0x7fff001fedd1 = t511;
    *(uint64_t*)0x7fff001fedd0 = v3020;

    // 0x140b309d4: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t512;
    *(uint8_t*)0x7fff001fed46 = t513;
    *(uint8_t*)0x7fff001fed45 = t514;
    *(uint8_t*)0x7fff001fed44 = t515;
    *(uint8_t*)0x7fff001fed43 = t516;
    *(uint8_t*)0x7fff001fed42 = t517;
    *(uint8_t*)0x7fff001fed41 = t518;
    *(uint64_t*)0x7fff001fed40 = v3033;

    // 0x140b30a18: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x140b30b15: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3048;

    // 0x140b30b26: cmp r13d, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b30b33: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b30ba4: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3610;

    // 0x140b30c28: cmp r8, r15
    *(bytes<0>*)<sym> = 0xad3ffba22d3a0664;

    // 0x140b30c3a: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v2966;

    // 0x140b30c4b: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3777;

    // 0x140b30ca2: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3554;

    // 0x140b30cdf: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v4026;

    // 0x140b30d2a: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4105;

    // 0x140b30de5: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v4126;

    // 0x140b30e5d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x95500a8022fff9b;

    // 0x140b30e6a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4478;

    // 0x140b30e92: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v4063;

    // 0x140b30e99: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4546;

    // 0x140b30faf: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4859;

    // 0x140b30fc5: and ecx, edx
    *(bytes<0>*)<sym> = t519;

    // 0x140b310f5: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t520;
    *(uint8_t*)0x7fff001fed9e = t521;
    *(uint8_t*)0x7fff001fed9d = t522;
    *(uint8_t*)0x7fff001fed9c = t523;
    *(uint8_t*)0x7fff001fed9b = t524;
    *(uint8_t*)0x7fff001fed9a = t525;
    *(uint8_t*)0x7fff001fed99 = t526;
    *(uint64_t*)0x7fff001fed98 = v4897;

    // 0x140b31118: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v5294;

    // 0x140b311a4: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v5329;

    // 0x140b311c7: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5546;

    // 0x140b3120f: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v5649;

    // 0x140b31223: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t527;
    *(uint8_t*)0x7fff001fedbe = t528;
    *(uint8_t*)0x7fff001fedbd = t529;
    *(uint8_t*)0x7fff001fedbc = t530;
    *(uint8_t*)0x7fff001fedbb = t524;
    *(uint8_t*)0x7fff001fedba = t525;
    *(uint8_t*)0x7fff001fedb9 = t526;
    *(uint64_t*)0x7fff001fedb8 = v5674;

    // 0x140b3122a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t531;
    *(uint8_t*)0x7fff001fee06 = t532;
    *(uint8_t*)0x7fff001fee05 = t533;
    *(uint8_t*)0x7fff001fee04 = t534;
    *(uint8_t*)0x7fff001fee03 = t535;
    *(uint8_t*)0x7fff001fee02 = t536;
    *(uint8_t*)0x7fff001fee01 = t537;
    *(uint64_t*)0x7fff001fee00 = v5698;

    // 0x140b31266: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t538;
    *(uint8_t*)0x7fff001fedc6 = t539;
    *(uint8_t*)0x7fff001fedc5 = t540;
    *(uint8_t*)0x7fff001fedc4 = t541;
    *(uint8_t*)0x7fff001fedc3 = t542;
    *(uint8_t*)0x7fff001fedc2 = t543;
    *(uint8_t*)0x7fff001fedc1 = t544;
    *(uint64_t*)0x7fff001fedc0 = v5758;

    // 0x140b3126d: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t545;
    *(uint8_t*)0x7fff001fee0e = t546;
    *(uint8_t*)0x7fff001fee0d = t547;
    *(uint8_t*)0x7fff001fee0c = t548;
    *(uint8_t*)0x7fff001fee0b = t549;
    *(uint8_t*)0x7fff001fee0a = t550;
    *(uint8_t*)0x7fff001fee09 = t551;
    *(uint64_t*)0x7fff001fee08 = v5777;

    // 0x140b312a4: and ebx, 0x117a25b
    *(bytes<0>*)<sym> = t552;

    // 0x140b312aa: cmp rdx, r8
    *(bytes<0>*)<sym> = t553;

    // 0x140b312ad: adc r11d, 0
    *(bytes<0>*)<sym> = t554;

    // 0x140b312b4: cmp rdx, rax
    *(bytes<0>*)<sym> = t555;

    // 0x140b312b7: sbb r11d, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x140b312ba: add r11d, 0x18bd12d
    *(bytes<0>*)<sym> = t557;

    // 0x140b312e9: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t558;
    *(uint8_t*)0x7fff001fedfe = t559;
    *(uint8_t*)0x7fff001fedfd = t560;
    *(uint8_t*)0x7fff001fedfc = t561;
    *(uint8_t*)0x7fff001fedfb = t562;
    *(uint8_t*)0x7fff001fedfa = t563;
    *(uint8_t*)0x7fff001fedf9 = t564;
    *(uint64_t*)0x7fff001fedf8 = v5973;

    // 0x140b312f8: or eax, r14d
    *(bytes<0>*)<sym> = t565;

    // 0x140b312fb: lea r9d, [r10 + r14]
    *(bytes<0>*)<sym> = t565;

    // 0x140b31305: mov eax, r14d
    *(bytes<0>*)<sym> = t565;

    // 0x140b3130d: and eax, edx
    *(bytes<0>*)<sym> = t566;

    // 0x140b3130f: and ecx, edx
    *(bytes<0>*)<sym> = t567;

    // 0x140b31327: mov esi, r8d
    *(bytes<0>*)<sym> = t568;

    // 0x140b3132a: and esi, ebx
    *(bytes<0>*)<sym> = t569;

    // 0x140b3132c: lea edx, [r11 + r8]
    *(bytes<0>*)<sym> = t568;

    // 0x140b31330: or r8d, r11d
    *(bytes<0>*)<sym> = t568;

    // 0x140b31336: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b3133e: cmp r9d, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x140b3135d: mov qword ptr [rax + r12], rcx
    *(uint64_t*)0x7fff001ff008 = v6125;

    // 0x140b31366: and eax, ebx
    *(bytes<0>*)<sym> = t571;

    // 0x140b3136b: sub edx, edi
    *(bytes<0>*)<sym> = t572;

    // 0x140b3136d: and ebx, edx
    *(bytes<0>*)<sym> = t573;

    // 0x140b31381: or edx, r14d
    *(bytes<0>*)<sym> = t574;

    // 0x140b31386: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b31390: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b313a2: cmp ebx, eax
    *(bytes<0>*)<sym> = t575;

    // 0x140b313af: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t576;
    *(uint8_t*)0x7fff001fee46 = t577;
    *(uint8_t*)0x7fff001fee45 = t578;
    *(uint8_t*)0x7fff001fee44 = t579;
    *(uint8_t*)0x7fff001fee43 = t580;
    *(uint8_t*)0x7fff001fee42 = t581;
    *(uint8_t*)0x7fff001fee41 = t582;
    *(uint64_t*)0x7fff001fee40 = v6293;

    // 0x140b313b7: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t583;
    *(uint8_t*)0x7fff001fee4e = t584;
    *(uint8_t*)0x7fff001fee4d = t585;
    *(uint8_t*)0x7fff001fee4c = t586;
    *(uint8_t*)0x7fff001fee4b = t587;
    *(uint8_t*)0x7fff001fee4a = t588;
    *(uint8_t*)0x7fff001fee49 = t589;
    *(uint64_t*)0x7fff001fee48 = v6306;

    // 0x140b313c0: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t590;
    *(uint8_t*)0x7fff001fee76 = t591;
    *(uint8_t*)0x7fff001fee75 = t592;
    *(uint8_t*)0x7fff001fee74 = t593;
    *(uint8_t*)0x7fff001fee73 = t594;
    *(uint8_t*)0x7fff001fee72 = t595;
    *(uint8_t*)0x7fff001fee71 = t596;
    *(uint64_t*)0x7fff001fee70 = v6319;

    // 0x140b313c8: add r8d, edi
    *(bytes<0>*)<sym> = t597;

    // 0x140b313cb: neg r8d
    *(bytes<0>*)<sym> = t598;

    // 0x140b313d0: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t599;

    // 0x140b313da: and eax, edi
    *(bytes<0>*)<sym> = t600;

    // 0x140b313dc: or eax, ecx
    *(bytes<0>*)<sym> = t601;

    // 0x140b313de: add eax, edx
    *(bytes<0>*)<sym> = t602;

    // 0x140b313e0: add r10d, r14d
    *(bytes<0>*)<sym> = t574;

    // 0x140b313e6: sub r10d, eax
    *(bytes<0>*)<sym> = t603;

    // 0x140b3143c: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t604;
    *(uint8_t*)0x7fff001fef2e = t605;
    *(uint8_t*)0x7fff001fef2d = t606;
    *(uint8_t*)0x7fff001fef2c = t607;
    *(uint8_t*)0x7fff001fef2b = t608;
    *(uint8_t*)0x7fff001fef2a = t609;
    *(uint8_t*)0x7fff001fef29 = t610;
    *(uint64_t*)0x7fff001fef28 = v6519;

    // 0x140b3145c: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t611;
    *(uint8_t*)0x7fff001fef46 = t612;
    *(uint8_t*)0x7fff001fef45 = t613;
    *(uint8_t*)0x7fff001fef44 = t614;
    *(uint8_t*)0x7fff001fef43 = t615;
    *(uint8_t*)0x7fff001fef42 = t616;
    *(uint8_t*)0x7fff001fef41 = t617;
    *(uint64_t*)0x7fff001fef40 = v6554;

    // 0x140b31472: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t618;
    *(uint8_t*)0x7fff001fef9e = t619;
    *(uint8_t*)0x7fff001fef9d = t620;
    *(uint8_t*)0x7fff001fef9c = t621;
    *(uint8_t*)0x7fff001fef9b = t622;
    *(uint8_t*)0x7fff001fef9a = t623;
    *(uint8_t*)0x7fff001fef99 = t624;
    *(uint64_t*)0x7fff001fef98 = v6587;

    // 0x140b31492: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t625;
    *(uint8_t*)0x7fff001fefb6 = t626;
    *(uint8_t*)0x7fff001fefb5 = t627;
    *(uint8_t*)0x7fff001fefb4 = t628;
    *(uint8_t*)0x7fff001fefb3 = t629;
    *(uint8_t*)0x7fff001fefb2 = t630;
    *(uint8_t*)0x7fff001fefb1 = t631;
    *(uint64_t*)0x7fff001fefb0 = v6622;

    // 0x140b314e1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6699;

    // 0x140b314f6: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6720;

    // 0x1400cd1fa: push r15
    *(uint8_t*)0x7fff001feff7 = t632;
    *(uint8_t*)0x7fff001feff6 = t633;
    *(uint8_t*)0x7fff001feff5 = t634;
    *(uint8_t*)0x7fff001feff4 = t635;
    *(uint8_t*)0x7fff001feff3 = t636;
    *(uint8_t*)0x7fff001feff2 = t637;
    *(uint8_t*)0x7fff001feff1 = t638;
    *(uint64_t*)0x7fff001feff0 = v6992;

    // 0x1400cd1fc: push r14
    *(uint8_t*)0x7fff001fefef = t639;
    *(uint8_t*)0x7fff001fefee = t640;
    *(uint8_t*)0x7fff001fefed = t641;
    *(uint8_t*)0x7fff001fefec = t642;
    *(uint8_t*)0x7fff001fefeb = t643;
    *(uint8_t*)0x7fff001fefea = t644;
    *(uint8_t*)0x7fff001fefe9 = t645;
    *(uint64_t*)0x7fff001fefe8 = v6968;

    // 0x1400cd1fe: push r13
    *(uint8_t*)0x7fff001fefe7 = t646;
    *(uint8_t*)0x7fff001fefe6 = t647;
    *(uint8_t*)0x7fff001fefe5 = t648;
    *(uint8_t*)0x7fff001fefe4 = t649;
    *(uint8_t*)0x7fff001fefe3 = t650;
    *(uint8_t*)0x7fff001fefe2 = t651;
    *(uint8_t*)0x7fff001fefe1 = t652;
    *(uint64_t*)0x7fff001fefe0 = v6990;

    // 0x1400cd200: push r12
    *(uint64_t*)0x7fff001fefd8 = v6966;

    // 0x1400cd202: push rsi
    *(uint8_t*)0x7fff001fefd7 = t653;
    *(uint8_t*)0x7fff001fefd6 = t654;
    *(uint8_t*)0x7fff001fefd5 = t655;
    *(uint8_t*)0x7fff001fefd4 = t656;
    *(uint8_t*)0x7fff001fefd3 = t657;
    *(uint8_t*)0x7fff001fefd2 = t658;
    *(uint8_t*)0x7fff001fefd1 = t659;
    *(uint64_t*)0x7fff001fefd0 = v6976;

    // 0x1400cd203: push rdi
    *(uint8_t*)0x7fff001fefcf = t660;
    *(uint8_t*)0x7fff001fefce = t661;
    *(uint8_t*)0x7fff001fefcd = t662;
    *(uint8_t*)0x7fff001fefcc = t663;
    *(uint8_t*)0x7fff001fefcb = t664;
    *(uint8_t*)0x7fff001fefca = t665;
    *(uint8_t*)0x7fff001fefc9 = t666;
    *(uint64_t*)0x7fff001fefc8 = v7008;

    // 0x1400cd204: push rbx
    *(uint8_t*)0x7fff001fefc7 = t667;
    *(uint8_t*)0x7fff001fefc6 = t668;
    *(uint8_t*)0x7fff001fefc5 = t669;
    *(uint8_t*)0x7fff001fefc4 = t670;
    *(uint8_t*)0x7fff001fefc3 = t671;
    *(uint8_t*)0x7fff001fefc2 = t672;
    *(uint8_t*)0x7fff001fefc1 = t673;
    *(uint64_t*)0x7fff001fefc0 = v7006;

    // 0x1400cd234: test r15, r15
    *(bytes<0>*)<sym> = v7128;

    // 0x1400cd23a: test rbx, rbx
    *(bytes<0>*)<sym> = v7130;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t674;
    *(uint8_t*)0x7fff001fee4e = t675;
    *(uint8_t*)0x7fff001fee4d = t676;
    *(uint8_t*)0x7fff001fee4c = t677;
    *(uint8_t*)0x7fff001fee4b = t678;
    *(uint8_t*)0x7fff001fee4a = t679;
    *(uint8_t*)0x7fff001fee49 = t680;
    *(uint64_t*)0x7fff001fee48 = v7172;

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
    *(uint8_t*)0x7fff001fee77 = t681;
    *(uint8_t*)0x7fff001fee76 = t682;
    *(uint8_t*)0x7fff001fee75 = t683;
    *(uint8_t*)0x7fff001fee74 = t684;
    *(uint8_t*)0x7fff001fee73 = t685;
    *(uint8_t*)0x7fff001fee72 = t686;
    *(uint8_t*)0x7fff001fee71 = t687;
    *(uint64_t*)0x7fff001fee70 = v7183;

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
    *(uint64_t*)0x7fff001fee88 = v7217;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t688;
    *(uint8_t*)0x7fff001fee96 = t689;
    *(uint8_t*)0x7fff001fee95 = t690;
    *(uint8_t*)0x7fff001fee94 = t691;
    *(uint8_t*)0x7fff001fee93 = t692;
    *(uint8_t*)0x7fff001fee92 = t693;
    *(uint8_t*)0x7fff001fee91 = t694;
    *(uint64_t*)0x7fff001fee90 = v7223;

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
    *(uint8_t*)0x7fff001feecf = t695;
    *(uint8_t*)0x7fff001feece = t696;
    *(uint8_t*)0x7fff001feecd = t697;
    *(uint8_t*)0x7fff001feecc = t698;
    *(uint8_t*)0x7fff001feecb = t699;
    *(uint8_t*)0x7fff001feeca = t700;
    *(uint8_t*)0x7fff001feec9 = t701;
    *(uint64_t*)0x7fff001feec8 = v7214;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v7198;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v7438;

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
    *(uint64_t*)0x7fff001fee30 = v7452;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v7486;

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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7499;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t702;
    *(uint8_t*)0x7fff001fee26 = t703;
    *(uint8_t*)0x7fff001fee25 = t704;
    *(uint8_t*)0x7fff001fee24 = t705;
    *(uint8_t*)0x7fff001fee23 = t706;
    *(uint8_t*)0x7fff001fee22 = t707;
    *(uint8_t*)0x7fff001fee21 = t708;
    *(uint64_t*)0x7fff001fee20 = v7208;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v7561;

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
    *(uint8_t*)0x7fff001fef2f = t709;
    *(uint8_t*)0x7fff001fef2e = t710;
    *(uint8_t*)0x7fff001fef2d = t711;
    *(uint8_t*)0x7fff001fef2c = t712;
    *(uint8_t*)0x7fff001fef2b = t713;
    *(uint8_t*)0x7fff001fef2a = t714;
    *(uint8_t*)0x7fff001fef29 = t715;
    *(uint64_t*)0x7fff001fef28 = v6986;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v7577;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t716;
    *(uint8_t*)0x7fff001fef3e = t717;
    *(uint8_t*)0x7fff001fef3d = t718;
    *(uint8_t*)0x7fff001fef3c = t719;
    *(uint8_t*)0x7fff001fef3b = t720;
    *(uint8_t*)0x7fff001fef3a = t721;
    *(uint8_t*)0x7fff001fef39 = t722;
    *(uint64_t*)0x7fff001fef38 = v7220;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t723;
    *(uint8_t*)0x7fff001fef46 = t724;
    *(uint8_t*)0x7fff001fef45 = t725;
    *(uint8_t*)0x7fff001fef44 = t726;
    *(uint8_t*)0x7fff001fef43 = t727;
    *(uint8_t*)0x7fff001fef42 = t728;
    *(uint8_t*)0x7fff001fef41 = t729;
    *(uint64_t*)0x7fff001fef40 = v7226;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6994;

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
    *(uint8_t*)0x7fff001fef67 = t730;
    *(uint8_t*)0x7fff001fef66 = t731;
    *(uint8_t*)0x7fff001fef65 = t732;
    *(uint8_t*)0x7fff001fef64 = t733;
    *(uint8_t*)0x7fff001fef63 = t734;
    *(uint8_t*)0x7fff001fef62 = t735;
    *(uint8_t*)0x7fff001fef61 = t736;
    *(uint64_t*)0x7fff001fef60 = v6998;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7000;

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
    *(uint8_t*)0x7fff001fef97 = t737;
    *(uint8_t*)0x7fff001fef96 = t738;
    *(uint8_t*)0x7fff001fef95 = t739;
    *(uint8_t*)0x7fff001fef94 = t740;
    *(uint8_t*)0x7fff001fef93 = t741;
    *(uint8_t*)0x7fff001fef92 = t742;
    *(uint8_t*)0x7fff001fef91 = t743;
    *(uint64_t*)0x7fff001fef90 = v7574;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t744;
    *(uint8_t*)0x7fff001fef9e = t745;
    *(uint8_t*)0x7fff001fef9d = t746;
    *(uint8_t*)0x7fff001fef9c = t747;
    *(uint8_t*)0x7fff001fef9b = t748;
    *(uint8_t*)0x7fff001fef9a = t749;
    *(uint8_t*)0x7fff001fef99 = t750;
    *(uint64_t*)0x7fff001fef98 = v7211;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t751;
    *(uint8_t*)0x7fff001fefb6 = t752;
    *(uint8_t*)0x7fff001fefb5 = t753;
    *(uint8_t*)0x7fff001fefb4 = t754;
    *(uint8_t*)0x7fff001fefb3 = t755;
    *(uint8_t*)0x7fff001fefb2 = t756;
    *(uint8_t*)0x7fff001fefb1 = t757;
    *(uint64_t*)0x7fff001fefb0 = v7158;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403b272b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7848;

    // 0x14008b4b0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7881;

    // 0x14008b4c1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7902;

    // 0x142aac884: push rbp
    *(uint8_t*)0x7fff001fee37 = t730;
    *(uint8_t*)0x7fff001fee36 = t731;
    *(uint8_t*)0x7fff001fee35 = t732;
    *(uint8_t*)0x7fff001fee34 = t733;
    *(uint8_t*)0x7fff001fee33 = t734;
    *(uint8_t*)0x7fff001fee32 = t735;
    *(uint8_t*)0x7fff001fee31 = t736;
    *(uint64_t*)0x7fff001fee30 = v6998;

    // 0x142aac893: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xa;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x93;
    *(uint8_t*)0x7fff001fedc4 = 0x98;
    *(uint8_t*)0x7fff001fedc3 = 0x5d;
    *(uint8_t*)0x7fff001fedc2 = 0x42;
    *(uint8_t*)0x7fff001fedc1 = 0x6;
    *(uint64_t*)0x7fff001fedc0 = v7963;

    // 0x142aac89c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t674;
    *(uint8_t*)0x7fff001fede6 = t675;
    *(uint8_t*)0x7fff001fede5 = t676;
    *(uint8_t*)0x7fff001fede4 = t677;
    *(uint8_t*)0x7fff001fede3 = t678;
    *(uint8_t*)0x7fff001fede2 = t679;
    *(uint8_t*)0x7fff001fede1 = t680;
    *(uint64_t*)0x7fff001fede0 = v7976;

    // 0x142aac8a5: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t681;
    *(uint8_t*)0x7fff001fed46 = t682;
    *(uint8_t*)0x7fff001fed45 = t683;
    *(uint8_t*)0x7fff001fed44 = t684;
    *(uint8_t*)0x7fff001fed43 = t685;
    *(uint8_t*)0x7fff001fed42 = t686;
    *(uint8_t*)0x7fff001fed41 = t687;
    *(uint64_t*)0x7fff001fed40 = v7989;

    // 0x142aac8ce: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4b3dd44c92b12aeb;

    // 0x142aac8d1: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142aac8e2: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4b3dd44c92b12aec;

    // 0x142aac91e: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v8002;

    // 0x142aac926: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t758;
    *(uint8_t*)0x7fff001fed4e = t759;
    *(uint8_t*)0x7fff001fed4d = t760;
    *(uint8_t*)0x7fff001fed4c = t761;
    *(uint8_t*)0x7fff001fed4b = t762;
    *(uint8_t*)0x7fff001fed4a = t763;
    *(uint8_t*)0x7fff001fed49 = t764;
    *(uint64_t*)0x7fff001fed48 = v8115;

    // 0x142aac93c: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t765;
    *(uint8_t*)0x7fff001fed66 = t766;
    *(uint8_t*)0x7fff001fed65 = t767;
    *(uint8_t*)0x7fff001fed64 = t768;
    *(uint8_t*)0x7fff001fed63 = t769;
    *(uint8_t*)0x7fff001fed62 = t770;
    *(uint8_t*)0x7fff001fed61 = t771;
    *(uint64_t*)0x7fff001fed60 = v8130;

    // 0x142aac94a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v8143;

    // 0x142aac955: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t772;
    *(uint8_t*)0x7fff001fed3e = t773;
    *(uint8_t*)0x7fff001fed3d = t774;
    *(uint8_t*)0x7fff001fed3c = t775;
    *(uint8_t*)0x7fff001fed3b = t776;
    *(uint8_t*)0x7fff001fed3a = t777;
    *(uint8_t*)0x7fff001fed39 = t778;
    *(uint64_t*)0x7fff001fed38 = v8156;

    // 0x142aac963: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8169;

    // 0x142aac975: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t779;
    *(uint8_t*)0x7fff001fed36 = t780;
    *(uint8_t*)0x7fff001fed35 = t781;
    *(uint8_t*)0x7fff001fed34 = t782;
    *(uint8_t*)0x7fff001fed33 = t783;
    *(uint8_t*)0x7fff001fed32 = t784;
    *(uint8_t*)0x7fff001fed31 = t785;
    *(uint64_t*)0x7fff001fed30 = v8184;

    // 0x142aac983: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t786;
    *(uint8_t*)0x7fff001fee26 = t787;
    *(uint8_t*)0x7fff001fee25 = t788;
    *(uint8_t*)0x7fff001fee24 = t789;
    *(uint8_t*)0x7fff001fee23 = t790;
    *(uint8_t*)0x7fff001fee22 = t791;
    *(uint8_t*)0x7fff001fee21 = t792;
    *(uint64_t*)0x7fff001fee20 = v8197;

    // 0x142aac98e: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t793;
    *(uint8_t*)0x7fff001fed76 = t794;
    *(uint8_t*)0x7fff001fed75 = t795;
    *(uint8_t*)0x7fff001fed74 = t796;
    *(uint8_t*)0x7fff001fed73 = t797;
    *(uint8_t*)0x7fff001fed72 = t798;
    *(uint8_t*)0x7fff001fed71 = t799;
    *(uint64_t*)0x7fff001fed70 = v8210;

    // 0x142aac99c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t800;
    *(uint8_t*)0x7fff001fedee = t801;
    *(uint8_t*)0x7fff001feded = t802;
    *(uint8_t*)0x7fff001fedec = t803;
    *(uint8_t*)0x7fff001fedeb = t804;
    *(uint8_t*)0x7fff001fedea = t805;
    *(uint8_t*)0x7fff001fede9 = t806;
    *(uint64_t*)0x7fff001fede8 = v8223;

    // 0x142aac9a7: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8236;

    // 0x142aac9b5: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8249;

    // 0x142aac9c3: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t807;
    *(uint8_t*)0x7fff001fed1e = t808;
    *(uint8_t*)0x7fff001fed1d = t809;
    *(uint8_t*)0x7fff001fed1c = t810;
    *(uint8_t*)0x7fff001fed1b = t811;
    *(uint8_t*)0x7fff001fed1a = t812;
    *(uint8_t*)0x7fff001fed19 = t813;
    *(uint64_t*)0x7fff001fed18 = v8262;

    // 0x142aac9d4: mov qword ptr [r9 + rsi], r10
    *(uint8_t*)0x7fff001fed07 = t779;
    *(uint8_t*)0x7fff001fed06 = t780;
    *(uint8_t*)0x7fff001fed05 = t781;
    *(uint8_t*)0x7fff001fed04 = t782;
    *(uint8_t*)0x7fff001fed03 = t783;
    *(uint8_t*)0x7fff001fed02 = t784;
    *(uint8_t*)0x7fff001fed01 = t785;
    *(uint64_t*)0x7fff001fed00 = v8184;

    // 0x142aaca0c: mov qword ptr [r9 + rsi], r15
    *(uint8_t*)0x7fff001fed07 = t758;
    *(uint8_t*)0x7fff001fed06 = t759;
    *(uint8_t*)0x7fff001fed05 = t760;
    *(uint8_t*)0x7fff001fed04 = t761;
    *(uint8_t*)0x7fff001fed03 = t762;
    *(uint8_t*)0x7fff001fed02 = t763;
    *(uint8_t*)0x7fff001fed01 = t764;
    *(uint64_t*)0x7fff001fed00 = v8115;

    // 0x142aaca44: mov qword ptr [r9 + rsi], rdi
    *(uint8_t*)0x7fff001fed07 = t814;
    *(uint8_t*)0x7fff001fed06 = t815;
    *(uint8_t*)0x7fff001fed05 = t816;
    *(uint8_t*)0x7fff001fed04 = t817;
    *(uint8_t*)0x7fff001fed03 = t818;
    *(uint8_t*)0x7fff001fed02 = t819;
    *(uint8_t*)0x7fff001fed01 = t820;
    *(uint64_t*)0x7fff001fed00 = v8182;

    // 0x142aaca7c: mov qword ptr [rdi + rsi], rdx
    *(uint64_t*)0x7fff001fed00 = v8080;

    // 0x142aacab4: mov qword ptr [rsi + rdx], r11
    *(uint8_t*)0x7fff001fed07 = t765;
    *(uint8_t*)0x7fff001fed06 = t766;
    *(uint8_t*)0x7fff001fed05 = t767;
    *(uint8_t*)0x7fff001fed04 = t768;
    *(uint8_t*)0x7fff001fed03 = t769;
    *(uint8_t*)0x7fff001fed02 = t770;
    *(uint8_t*)0x7fff001fed01 = t771;
    *(uint64_t*)0x7fff001fed00 = v8130;

    // 0x142aacaec: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fed07 = t800;
    *(uint8_t*)0x7fff001fed06 = t801;
    *(uint8_t*)0x7fff001fed05 = t802;
    *(uint8_t*)0x7fff001fed04 = t803;
    *(uint8_t*)0x7fff001fed03 = t804;
    *(uint8_t*)0x7fff001fed02 = t805;
    *(uint8_t*)0x7fff001fed01 = t806;
    *(uint64_t*)0x7fff001fed00 = v8223;

    // 0x142aacb28: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fed07 = t821;
    *(uint8_t*)0x7fff001fed06 = t822;
    *(uint8_t*)0x7fff001fed05 = t823;
    *(uint8_t*)0x7fff001fed04 = t824;
    *(uint8_t*)0x7fff001fed03 = t825;
    *(uint8_t*)0x7fff001fed02 = t826;
    *(uint8_t*)0x7fff001fed01 = t827;
    *(uint64_t*)0x7fff001fed00 = v8649;

    // 0x142aacb60: mov qword ptr [rdx + rcx], r13
    *(uint8_t*)0x7fff001fed07 = t793;
    *(uint8_t*)0x7fff001fed06 = t794;
    *(uint8_t*)0x7fff001fed05 = t795;
    *(uint8_t*)0x7fff001fed04 = t796;
    *(uint8_t*)0x7fff001fed03 = t797;
    *(uint8_t*)0x7fff001fed02 = t798;
    *(uint8_t*)0x7fff001fed01 = t799;
    *(uint64_t*)0x7fff001fed00 = v8210;

    // 0x142aacbea: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fed00 = v8852;

    // 0x142aacc2d: mov qword ptr [rcx + rdi], rdx
    *(uint64_t*)0x7fff001fed00 = v8833;

    // 0x142aacc72: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x31;
    *(uint8_t*)0x7fff001fed6e = 0x3f;
    *(uint8_t*)0x7fff001fed6d = 0xe6;
    *(uint8_t*)0x7fff001fed6c = 0x7d;
    *(uint8_t*)0x7fff001fed6b = 0xc;
    *(uint8_t*)0x7fff001fed6a = 0x97;
    *(uint8_t*)0x7fff001fed69 = 0xbf;
    *(uint64_t*)0x7fff001fed68 = v8994;

    // 0x142aacc88: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x4c;
    *(uint8_t*)0x7fff001fed5e = 0x39;
    *(uint8_t*)0x7fff001fed5d = 0xe6;
    *(uint8_t*)0x7fff001fed5c = 0xcf;
    *(uint8_t*)0x7fff001fed5b = 0x81;
    *(uint8_t*)0x7fff001fed5a = 0xc1;
    *(uint8_t*)0x7fff001fed59 = 0x27;
    *(uint64_t*)0x7fff001fed58 = v9021;

    // 0x142aacc93: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xff;
    *(uint8_t*)0x7fff001fed56 = 0xff;
    *(uint8_t*)0x7fff001fed55 = 0xff;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v9040;

    // 0x142aacca8: movdqu xmmword ptr [rsi + r11], xmm0
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0xff;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint8_t*)0x7fff001fed08 = 0xff;
    *(uint128_t*)0x7fff001fed00 = 0xffffffffffffffff4c39e6cf81c127d8;

    // 0x142aaccff: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v9172;

    // 0x142aacd20: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xac;
    *(uint8_t*)0x7fff001fee0e = 0x5;
    *(uint8_t*)0x7fff001fee0d = 0xe9;
    *(uint8_t*)0x7fff001fee0c = 0xb0;
    *(uint8_t*)0x7fff001fee0b = 0xc5;
    *(uint8_t*)0x7fff001fee0a = 0xee;
    *(uint8_t*)0x7fff001fee09 = 0xe8;
    *(uint64_t*)0x7fff001fee08 = v9210;

    // 0x142aacd47: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9258;

    // 0x142aacd71: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v9308;

    // 0x142aacdc3: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v8048;

    // 0x142aacdd0: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0xc3;
    *(uint8_t*)0x7fff001fed9e = 0xc0;
    *(uint8_t*)0x7fff001fed9d = 0xdb;
    *(uint8_t*)0x7fff001fed9c = 0xd0;
    *(uint8_t*)0x7fff001fed9b = 0xaf;
    *(uint8_t*)0x7fff001fed9a = 0x2d;
    *(uint8_t*)0x7fff001fed99 = 0x67;
    *(uint64_t*)0x7fff001fed98 = v9415;

    // 0x142aace04: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x14;
    *(uint8_t*)0x7fff001feda9 = 0xff;
    *(uint64_t*)0x7fff001feda8 = v9483;

    // 0x142aacea3: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x91;
    *(uint8_t*)0x7fff001fedbe = 0x14;
    *(uint8_t*)0x7fff001fedbd = 0x93;
    *(uint8_t*)0x7fff001fedbc = 0x32;
    *(uint8_t*)0x7fff001fedbb = 0x15;
    *(uint8_t*)0x7fff001fedba = 0xdb;
    *(uint8_t*)0x7fff001fedb9 = 0x1e;
    *(uint64_t*)0x7fff001fedb8 = v8004;

    // 0x142aacea7: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xe5;
    *(uint8_t*)0x7fff001fed86 = 0xcd;
    *(uint8_t*)0x7fff001fed85 = 0x31;
    *(uint8_t*)0x7fff001fed84 = 0x86;
    *(uint8_t*)0x7fff001fed83 = 0x33;
    *(uint8_t*)0x7fff001fed82 = 0x43;
    *(uint8_t*)0x7fff001fed81 = 0x93;
    *(uint64_t*)0x7fff001fed80 = v9661;

    // 0x142aacebb: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xb3;
    *(uint8_t*)0x7fff001fedde = 0xd6;
    *(uint8_t*)0x7fff001feddd = 0x9;
    *(uint8_t*)0x7fff001feddc = 0x2f;
    *(uint8_t*)0x7fff001feddb = 0x7e;
    *(uint8_t*)0x7fff001fedda = 0x40;
    *(uint8_t*)0x7fff001fedd9 = 0xd7;
    *(uint64_t*)0x7fff001fedd8 = v9692;

    // 0x142aacec7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9713;

    // 0x142aaced3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9730;

    // 0x142aacee4: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t828;
    *(uint8_t*)0x7fff001fed7e = t829;
    *(uint8_t*)0x7fff001fed7d = t830;
    *(uint8_t*)0x7fff001fed7c = t831;
    *(uint8_t*)0x7fff001fed7b = t832;
    *(uint8_t*)0x7fff001fed7a = t833;
    *(uint8_t*)0x7fff001fed79 = t834;
    *(uint64_t*)0x7fff001fed78 = v9753;

    // 0x142aacf05: cmp r11, rcx
    *(bytes<0>*)<sym> = t835;

    // 0x142aacf0c: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = t836;
    *(uint8_t*)0x7fff001fee2f = t836;

    // 0x142aacf4b: cmp r11, rcx
    *(bytes<0>*)<sym> = t837;

    // 0x142aacf51: mov r9d, eax
    *(bytes<0>*)<sym> = t838;

    // 0x142aacf54: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = t838;

    // 0x142aacf95: cmp r11, rax
    *(bytes<0>*)<sym> = t839;

    // 0x142aacf9b: mov r9d, ecx
    *(bytes<0>*)<sym> = t840;

    // 0x142aacf9e: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = t841;
    *(uint32_t*)0x7fff001fee04 = t840;

    // 0x142aacfd8: mov qword ptr [rcx + r15], r13
    *(uint64_t*)0x7fff001fed00 = v10029;

    // 0x142aad012: movzx ecx, sil
    *(bytes<0>*)<sym> = t842;
    *(bytes<0>*)<sym> = t843;

    // 0x142aad016: and ecx, r9d
    *(bytes<0>*)<sym> = t844;

    // 0x142aad019: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t845;
    *(uint8_t*)0x7fff001fedfe = t846;
    *(uint8_t*)0x7fff001fedfd = t847;
    *(uint8_t*)0x7fff001fedfc = t848;
    *(uint8_t*)0x7fff001fedfb = t849;
    *(uint8_t*)0x7fff001fedfa = t850;
    *(uint8_t*)0x7fff001fedf9 = t851;
    *(uint64_t*)0x7fff001fedf8 = v10111;

    // 0x142aad024: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9751;

    // 0x142aad041: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10165;

    // 0x142aad059: cmp rax, rcx
    *(bytes<0>*)<sym> = t852;

    // 0x142aad060: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10206;

    // 0x142aad0a1: mov qword ptr [rcx + r10], r13
    *(uint8_t*)0x7fff001fed07 = 0xac;
    *(uint8_t*)0x7fff001fed06 = 0x5;
    *(uint8_t*)0x7fff001fed05 = 0xe9;
    *(uint8_t*)0x7fff001fed04 = 0xb0;
    *(uint8_t*)0x7fff001fed03 = 0xc5;
    *(uint8_t*)0x7fff001fed02 = 0xee;
    *(uint8_t*)0x7fff001fed01 = 0xe8;
    *(uint64_t*)0x7fff001fed00 = v10263;

    // 0x142aad0b9: cmp r15, rax
    *(bytes<0>*)<sym> = t853;

    // 0x142aad0cb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10310;

    // 0x142aad0db: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10327;

    // 0x142aad127: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10392;

    // 0x142aad132: mov ebx, r12d
    *(bytes<0>*)<sym> = t854;

    // 0x142aad14b: cmp r8, rcx
    *(bytes<0>*)<sym> = t855;

    // 0x142aad1a8: movzx r15d, bl
    *(bytes<0>*)<sym> = t856;
    *(bytes<0>*)<sym> = t857;

    // 0x142aad1ac: and r15d, r13d
    *(bytes<0>*)<sym> = t858;

    // 0x142aad1cc: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t859;
    *(uint8_t*)0x7fff001fee1e = t860;
    *(uint8_t*)0x7fff001fee1d = t861;
    *(uint8_t*)0x7fff001fee1c = t862;
    *(uint8_t*)0x7fff001fee1b = t863;
    *(uint8_t*)0x7fff001fee1a = t864;
    *(uint8_t*)0x7fff001fee19 = t865;
    *(uint64_t*)0x7fff001fee18 = v10615;

    // 0x142aad21c: mov qword ptr [r14], r11
    *(uint8_t*)0x7fff001fee47 = t859;
    *(uint8_t*)0x7fff001fee46 = t860;
    *(uint8_t*)0x7fff001fee45 = t861;
    *(uint8_t*)0x7fff001fee44 = t862;
    *(uint8_t*)0x7fff001fee43 = t863;
    *(uint8_t*)0x7fff001fee42 = t864;
    *(uint8_t*)0x7fff001fee41 = t865;
    *(uint64_t*)0x7fff001fee40 = v10615;

    // 0x142aad21f: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t866;
    *(uint8_t*)0x7fff001fee4e = t867;
    *(uint8_t*)0x7fff001fee4d = t868;
    *(uint8_t*)0x7fff001fee4c = t869;
    *(uint8_t*)0x7fff001fee4b = t870;
    *(uint8_t*)0x7fff001fee4a = t871;
    *(uint8_t*)0x7fff001fee49 = t872;
    *(uint64_t*)0x7fff001fee48 = v10708;

    // 0x142aad251: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t873;
    *(uint8_t*)0x7fff001fee76 = t874;
    *(uint8_t*)0x7fff001fee75 = t875;
    *(uint8_t*)0x7fff001fee74 = t876;
    *(uint8_t*)0x7fff001fee73 = t877;
    *(uint8_t*)0x7fff001fee72 = t878;
    *(uint8_t*)0x7fff001fee71 = t879;
    *(uint64_t*)0x7fff001fee70 = v10785;

    // 0x142aad269: mov qword ptr [r14 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t880;
    *(uint8_t*)0x7fff001fee96 = t881;
    *(uint8_t*)0x7fff001fee95 = t882;
    *(uint8_t*)0x7fff001fee94 = t883;
    *(uint8_t*)0x7fff001fee93 = t884;
    *(uint8_t*)0x7fff001fee92 = t885;
    *(uint8_t*)0x7fff001fee91 = t886;
    *(uint64_t*)0x7fff001fee90 = v10820;

    // 0x142aad287: mov qword ptr [r14 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t887;
    *(uint8_t*)0x7fff001feece = t888;
    *(uint8_t*)0x7fff001feecd = t889;
    *(uint8_t*)0x7fff001feecc = t890;
    *(uint8_t*)0x7fff001feecb = t891;
    *(uint8_t*)0x7fff001feeca = t892;
    *(uint8_t*)0x7fff001feec9 = t893;
    *(uint64_t*)0x7fff001feec8 = v10869;

    // 0x142aad2d2: mov qword ptr [r14 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t894;
    *(uint8_t*)0x7fff001feeee = t895;
    *(uint8_t*)0x7fff001feeed = t896;
    *(uint8_t*)0x7fff001feeec = t897;
    *(uint8_t*)0x7fff001feeeb = t898;
    *(uint8_t*)0x7fff001feeea = t899;
    *(uint8_t*)0x7fff001feee9 = t900;
    *(uint64_t*)0x7fff001feee8 = v10926;

    // 0x142aad30b: or ebx, eax
    *(bytes<0>*)<sym> = t901;

    // 0x142aad30d: cmp r8, r9
    *(bytes<0>*)<sym> = t902;

    // 0x142aad310: adc r10d, eax
    *(bytes<0>*)<sym> = t903;

    // 0x142aad316: cmp r8, rdi
    *(bytes<0>*)<sym> = v10979;

    // 0x142aad319: sbb r10d, ebx
    *(bytes<0>*)<sym> = t904;

    // 0x142aad334: mov qword ptr [r14 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t905;
    *(uint8_t*)0x7fff001fef2e = t906;
    *(uint8_t*)0x7fff001fef2d = t907;
    *(uint8_t*)0x7fff001fef2c = t908;
    *(uint8_t*)0x7fff001fef2b = t909;
    *(uint8_t*)0x7fff001fef2a = t910;
    *(uint8_t*)0x7fff001fef29 = t911;
    *(uint64_t*)0x7fff001fef28 = v11079;

    // 0x142aad37c: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t912;
    *(uint8_t*)0x7fff001fef36 = t913;
    *(uint8_t*)0x7fff001fef35 = t914;
    *(uint8_t*)0x7fff001fef34 = t915;
    *(uint8_t*)0x7fff001fef33 = t916;
    *(uint8_t*)0x7fff001fef32 = t917;
    *(uint8_t*)0x7fff001fef31 = t918;
    *(uint64_t*)0x7fff001fef30 = v11142;

    // 0x142aad3ca: mov eax, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = t840;

    // 0x142aad3d0: movzx eax, al
    *(bytes<0>*)<sym> = t919;
    *(bytes<0>*)<sym> = t920;

    // 0x142aad3d3: mov edx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t838;

    // 0x142aad3d6: and edx, eax
    *(bytes<0>*)<sym> = t921;

    // 0x142aad3e4: or edx, esi
    *(bytes<0>*)<sym> = t922;

    // 0x142aad3ed: movzx esi, r13b
    *(bytes<0>*)<sym> = t923;
    *(bytes<0>*)<sym> = t924;

    // 0x142aad3f8: and eax, esi
    *(bytes<0>*)<sym> = t925;

    // 0x142aad3fa: or eax, edx
    *(bytes<0>*)<sym> = t926;

    // 0x142aad417: mov qword ptr [r14 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t927;
    *(uint8_t*)0x7fff001fef46 = t928;
    *(uint8_t*)0x7fff001fef45 = t929;
    *(uint8_t*)0x7fff001fef44 = t930;
    *(uint8_t*)0x7fff001fef43 = t931;
    *(uint8_t*)0x7fff001fef42 = t932;
    *(uint8_t*)0x7fff001fef41 = t933;
    *(uint64_t*)0x7fff001fef40 = v11177;

    // 0x142aad41e: mov qword ptr [r14 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t934;
    *(uint8_t*)0x7fff001fefae = t935;
    *(uint8_t*)0x7fff001fefad = t936;
    *(uint8_t*)0x7fff001fefac = t937;
    *(uint8_t*)0x7fff001fefab = t938;
    *(uint8_t*)0x7fff001fefaa = t939;
    *(uint8_t*)0x7fff001fefa9 = t940;
    *(uint64_t*)0x7fff001fefa8 = v11329;

    // 0x142aad425: mov qword ptr [r14 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t941;
    *(uint8_t*)0x7fff001fefa6 = t942;
    *(uint8_t*)0x7fff001fefa5 = t943;
    *(uint8_t*)0x7fff001fefa4 = t944;
    *(uint8_t*)0x7fff001fefa3 = t945;
    *(uint8_t*)0x7fff001fefa2 = t946;
    *(uint8_t*)0x7fff001fefa1 = t947;
    *(uint64_t*)0x7fff001fefa0 = v11321;

    // 0x142aad47e: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t948;
    *(uint8_t*)0x7fff001fefb6 = t949;
    *(uint8_t*)0x7fff001fefb5 = t950;
    *(uint8_t*)0x7fff001fefb4 = t951;
    *(uint8_t*)0x7fff001fefb3 = t952;
    *(uint8_t*)0x7fff001fefb2 = t953;
    *(uint8_t*)0x7fff001fefb1 = t954;
    *(uint64_t*)0x7fff001fefb0 = v11470;

    // 0x142aad4ab: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t955;
    *(uint8_t*)0x7fff001fefde = t956;
    *(uint8_t*)0x7fff001fefdd = t957;
    *(uint8_t*)0x7fff001fefdc = t958;
    *(uint8_t*)0x7fff001fefdb = t959;
    *(uint8_t*)0x7fff001fefda = t960;
    *(uint8_t*)0x7fff001fefd9 = t961;
    *(uint64_t*)0x7fff001fefd8 = v11513;

    // 0x140436b73: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x6b;
    *(uint64_t*)0x7fff001fee38 = 0x140436b78;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t962;

    // 0x140436b80: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x6b;
    *(uint64_t*)0x7fff001feff8 = 0x140436b84;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t963;
    *(uint8_t*)0x7fff001feff6 = t964;
    *(uint8_t*)0x7fff001feff5 = t965;
    *(uint8_t*)0x7fff001feff4 = t966;
    *(uint8_t*)0x7fff001feff3 = t967;
    *(uint8_t*)0x7fff001feff2 = t968;
    *(uint8_t*)0x7fff001feff1 = t969;
    *(uint64_t*)0x7fff001feff0 = v11660;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t970;
    *(uint8_t*)0x7fff001fefee = t971;
    *(uint8_t*)0x7fff001fefed = t972;
    *(uint8_t*)0x7fff001fefec = t973;
    *(uint8_t*)0x7fff001fefeb = t974;
    *(uint8_t*)0x7fff001fefea = t975;
    *(uint8_t*)0x7fff001fefe9 = t976;
    *(uint64_t*)0x7fff001fefe8 = v11668;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t977;
    *(uint8_t*)0x7fff001fefe6 = t978;
    *(uint8_t*)0x7fff001fefe5 = t979;
    *(uint8_t*)0x7fff001fefe4 = t980;
    *(uint8_t*)0x7fff001fefe3 = t981;
    *(uint8_t*)0x7fff001fefe2 = t982;
    *(uint8_t*)0x7fff001fefe1 = t983;
    *(uint64_t*)0x7fff001fefe0 = v11700;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t984;
    *(uint8_t*)0x7fff001fefde = t985;
    *(uint8_t*)0x7fff001fefdd = t986;
    *(uint8_t*)0x7fff001fefdc = t987;
    *(uint8_t*)0x7fff001fefdb = t988;
    *(uint8_t*)0x7fff001fefda = t989;
    *(uint8_t*)0x7fff001fefd9 = t990;
    *(uint64_t*)0x7fff001fefd8 = v11698;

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
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;
```
