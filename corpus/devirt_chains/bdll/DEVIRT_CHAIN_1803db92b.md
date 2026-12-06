# Devirtualized pseudocode — chain bdll_1803db92b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803db92b` |
| seed | `0x38fa0f2ea2606cfb` |
| insns_emulated | `4000` |
| expected_insns | `1461` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180dd906e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3569 |
| raw mem_writes | 3781 |
| stmts after lifting | 7349 |
| constant-only writes before fold | 4716 |
| constant-only writes after fold  | 4716 |
| byte-stores coalesced | 383 |
| stmts killed by DCE | 3795 |
| CSE duplicate RHS avoided | 44 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x8419897f3a403728
   rdx = 0x803b8e6bbb0b94f9
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fec20
   rip = 0x180dd9078
```

## CSE common sub-expressions

```
    t1 = (v2796 - v2792)
    t2 = concat(extract<63:8>(v2806), 0x0)
    t3 = (v2957 - v3213)
    t4 = (v3228 + v3220)
    t5 = (v3213 + v2792)
    t6 = (v3409 + v3390)
    t7 = (v4258 - v4249)
    t8 = (v4268 + v4260)
    t9 = (v4249 + v4282)
   t10 = (v4324 - v4282)
   t11 = (v4326 + v4317)
   t12 = (v4342 + v4334)
   t13 = zext<?>(v4393)
   t14 = zext<?>(v4402)
   t15 = zext<?>(v4415)
   t16 = (v5422 * v3489)
   t17 = zext<?>(v5428)
   t18 = zext<?>(v5431)
   t19 = zext<?>(v5439)
   t20 = zext<?>(v5442)
   t21 = zext<?>(v5450)
   t22 = (v5458 >> 0x7)
   t23 = zext<?>(v5467)
   t24 = zext<?>(v5470)
   t25 = zext<?>(v5478)
   t26 = zext<?>(v5481)
   t27 = (v5489 >> 0xd)
   t28 = (v5498 >> 0x14)
   t29 = zext<?>(v5509)
   t30 = zext<?>(v5512)
   t31 = zext<?>(v5520)
   t32 = zext<?>(v5523)
   t33 = zext<?>(v5531)
   t34 = zext<?>(v5539)
   t35 = zext<?>(v5547)
   t36 = zext<?>(v5555)
   t37 = zext<?>(v5563)
   t38 = zext<?>(v5568)
   t39 = zext<?>(v5576)
   t40 = zext<?>(v5584)
   t41 = (v5500 >> 0x1d)
   t42 = zext<?>(v5599)
   t43 = zext<?>(v5604)
   t44 = (v5566 >> 0x16)
   t45 = zext<?>(v5619)
   t46 = concat(extract<63:8>(v5620), (extract<7:0>(v5612) ^ extract<7:0>(v5604)))
   t47 = zext<?>(v5629)
   t48 = zext<?>(v5637)
   t49 = zext<?>(v5645)
   t50 = zext<?>(v5653)
   t51 = zext<?>(v5661)
   t52 = zext<?>(v5669)
   t53 = zext<?>(v5672)
   t54 = zext<?>(v5675)
   t55 = zext<?>(v5683)
   t56 = zext<?>(v5691)
   t57 = zext<?>(v5699)
   t58 = zext<?>(v5707)
   t59 = zext<?>(v5715)
   t60 = zext<?>(v5724)
   t61 = zext<?>(v5727)
   t62 = zext<?>(v5735)
   t63 = zext<?>(v5743)
   t64 = zext<?>(v5748)
   t65 = zext<?>(v5757)
   t66 = zext<?>(v5767)
   t67 = zext<?>(v5778)
   t68 = zext<?>(v5787)
   t69 = zext<?>(v5790)
   t70 = zext<?>(v5798)
   t71 = zext<?>(v5806)
   t72 = zext<?>(v5809)
   t73 = zext<?>(v5817)
   t74 = zext<?>(v5825)
   t75 = zext<?>(v5833)
   t76 = zext<?>(v5841)
   t77 = zext<?>(v5849)
   t78 = zext<?>(v5857)
   t79 = zext<?>(v5865)
   t80 = zext<?>(v5868)
   t81 = zext<?>(v5876)
   t82 = zext<?>(v5884)
   t83 = zext<?>(v5887)
   t84 = zext<?>(v5895)
   t85 = zext<?>(v5903)
   t86 = zext<?>(v5917)
   t87 = zext<?>(v5925)
   t88 = zext<?>(v5933)
   t89 = zext<?>(v5941)
   t90 = zext<?>(v5949)
   t91 = zext<?>(v5952)
   t92 = zext<?>(v5960)
   t93 = zext<?>(v5968)
   t94 = zext<?>(v5976)
   t95 = zext<?>(v5993)
   t96 = zext<?>(v6012)
   t97 = zext<?>(v6020)
   t98 = concat(extract<63:16>(v5994), (extract<15:0>(v5993) + zext<?>(v6078)))
   t99 = concat(extract<63:16>(v5858), ((extract<15:0>(v5857) + 0x2e41) + zext<?>(v6094)))
  t100 = zext<?>(v6108)
  t101 = zext<?>(v6117)
  t102 = zext<?>(v6125)
  t103 = zext<?>(v6134)
  t104 = zext<?>(v6137)
  t105 = zext<?>(v8213)
  t106 = zext<?>(v8216)
  t107 = zext<?>(v8224)
  t108 = zext<?>(v8251)
  t109 = zext<?>(v8267)
  t110 = zext<?>(v8306)
  t111 = zext<?>(v8322)
  t112 = zext<?>(v8332)
  t113 = zext<?>(v8357)
  t114 = zext<?>(v8365)
  t115 = (v8373 * v8366)
  t116 = (v8407 - v8314)
  t117 = (v8375 - v8314)
  t118 = (v8437 - v8314)
  t119 = (v8562 & v8576)
  t120 = (v8592 >> 0x23)
  t121 = zext<?>(v8614)
  t122 = zext<?>(v8630)
  t123 = zext<?>(v8654)
  t124 = zext<?>(v8832)
  t125 = zext<?>(v8835)
  t126 = (v8663 << 0x23)
  t127 = zext<?>(v8857)
  t128 = (v8865 & v8594)
  t129 = zext<?>(v8893)
  t130 = (v8867 - v8850)
  t131 = zext<?>(v8913)
  t132 = zext<?>(v8942)
  t133 = zext<?>(v8950)
  t134 = zext<?>(v8960)
  t135 = (v8909 + v8850)
  t136 = (v8961 + v8973)
  t137 = zext<?>(v8977)
  t138 = (v8978 + v8978)
  t139 = (v8995 - v8987)
  t140 = (v9005 - v8965)
  t141 = concat(0x0, (((~(v9032) & ~(v9036)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v9048)
  t143 = (v8997 & v9057)
  t144 = (v9049 << 0x24)
  t145 = (v9059 - v8965)
  t146 = (v9073 + v9066)
  t147 = (v9126 - v9124)
  t148 = (v9170 - v9168)
  t149 = (v9247 * v9249)
  t150 = (v9671 - v8965)
  t151 = (v9685 - v8965)
  t152 = (v9697 + v9705)
  t153 = (v10580 * v10578)
  t154 = (v10586 >> 0x20)
  t155 = (v10595 >> 0x3c)
  t156 = (v10588 >> (zext<64>(extract<7:0>(v10597)) & 0x3f))
  t157 = (v10604 ^ v10582)
  t158 = (v10613 * v10578)
  t159 = (v10620 ^ v10414)
  t160 = (v10642 | v10402)
  t161 = (v10611 * v10635)
  t162 = (v10714 ^ v10576)
  t163 = zext<?>(v10738)
  t164 = zext<?>(v10743)
  t165 = (v11726 ^ v11724)
  t166 = (v11728 * v11724)
  t167 = (v11739 >> 0x3c)
  t168 = (v11748 >> 0x20)
  t169 = (v11750 >> (zext<64>(extract<7:0>(v11741)) & 0x3f))
  t170 = (v11766 ^ v11764)
  t171 = (v11770 * v11764)
  t172 = (v11781 >> 0x3c)
  t173 = (v11790 >> 0x20)
  t174 = (v11792 >> (zext<64>(extract<7:0>(v11783)) & 0x3f))
  t175 = (v11757 ^ v11735)
  t176 = (v11806 * v11724)
  t177 = (v11799 ^ v11777)
  t178 = (v11817 * v11764)
  t179 = (v11824 ^ v11813)
  t180 = (v11835 ^ v11828)
  t181 = (v11857 ^ v11844)
  t182 = (v11859 * v11844)
  t183 = (v11870 >> 0x3c)
  t184 = (v11879 >> 0x20)
  t185 = (v11881 >> (zext<64>(extract<7:0>(v11872)) & 0x3f))
  t186 = (v11888 ^ v11866)
  t187 = (v11895 * v11844)
  t188 = (v11902 ^ v11813)
  t189 = (v11924 ^ v11906)
  t190 = (v11926 | v11837)
  t191 = concat(0x0, ((v11945 == 1) ? 0x1 : 0x0))
  t192 = (v11951 ^ v11949)
  t193 = (v11953 * v11949)
  t194 = (v11964 >> 0x3c)
  t195 = (v11973 >> 0x20)
  t196 = (v11975 >> (zext<64>(extract<7:0>(v11966)) & 0x3f))
  t197 = (v11982 ^ v11960)
  t198 = (v11989 * v11949)
  t199 = (v11996 ^ v11813)
  t200 = concat(0x0, ((v12015 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v12034)
  t202 = (v12053 * v12035)
  t203 = (v12055 + v11025)
  t204 = (v15119 ^ v15117)
  t205 = (v15121 * v15117)
  t206 = (v15132 >> 0x3c)
  t207 = (v15141 >> 0x20)
  t208 = (v15143 >> (zext<64>(extract<7:0>(v15134)) & 0x3f))
  t209 = (v15150 ^ v15128)
  t210 = (v15157 * v15117)
  t211 = (v15164 ^ v11813)
  t212 = (v15175 + v15168)
  t213 = (v15177 * v15185)
  t214 = (v15191 - v15187)
  t215 = (v15243 + v15187)
  t216 = (v15417 - v15247)
  t217 = (v15647 - v15247)
  t218 = (v15649 - v15440)
  t219 = (v15665 + v15657)
  t220 = (v15247 + v15440)
  t221 = (v15415 - v15710)
  t222 = (v15710 + v15726)
  t223 = (v15738 - v15730)
  t224 = (v15247 + v12017)
  t225 = (v15748 + v15440)
  t226 = (v15764 + v15726)
  t227 = (v15780 + v15772)
  t228 = (v15782 + v15803)
  t229 = (v16701 ^ v12158)
  t230 = (v16727 - v16720)
  t231 = (v17040 - v16720)
  t232 = (v17072 - v16739)
  t233 = (v17080 + v17065)
  t234 = (v16720 + v16739)
  t235 = (v16729 - v16739)
  t236 = (v17096 + v17110)
  t237 = (v17098 - v17110)
  t238 = (v17088 - v17110)
  t239 = (v17146 + v17172)
  t240 = (v17162 - v17172)
  t241 = (v17194 + v17176)
  t242 = (v17310 * v17318)
  t243 = (v17320 + v17234)
  t244 = (v17332 * v17334)
  t245 = (v17334 - v17324)
  t246 = (v17360 - v17324)
  t247 = (v17386 - v17352)
  t248 = (v17402 + v17394)
  t249 = (v17336 - v17324)
  t250 = (v17416 - v17352)
  t251 = (v17424 - v17412)
  t252 = (v17440 - v17324)
  t253 = (v17442 - v17352)
  t254 = (v17450 - v17412)
  t255 = (v17412 + v17352)
  t256 = (v17340 - v17466)
  t257 = (v17466 + v17324)
  t258 = (v17504 - v17520)
  t259 = (v17512 + v17520)
  t260 = (v17532 + v17568)
  t261 = (v17884 * v17318)
  t262 = -(v17896)
  t263 = (v17928 + v17920)
  t264 = (v17911 + v17920)
  t265 = (v17946 * v12035)
  t266 = (v17952 + v17948)
  t267 = (v17938 - v17968)
  t268 = (v17991 + v17983)
  t269 = -(v18012)
  t270 = (v17993 - v18012)
  t271 = (v17948 - v17962)
  t272 = (v18071 + v18079)
  t273 = (v18071 - v18083)
  t274 = (v18106 + v18098)
  t275 = (v18079 + v18120)
  t276 = (v18315 + v17968)
  t277 = (v18323 + v18012)
  t278 = (v18341 - v18067)
  t279 = (v18349 + v18067)
  t280 = (v18365 + v18375)
  t281 = -(v18398)
  t282 = (v18410 + v18398)
  t283 = (v18120 - v18138)
  t284 = (v18508 + v18500)
  t285 = (v17962 + v12059)
  t286 = (v18522 + v18083)
  t287 = (v18538 + v18138)
  t288 = (v18546 + v18518)
  t289 = (v18554 + v15807)
  t290 = (v18570 + v18562)
  t291 = (v18715 ^ v18713)
  t292 = (v18719 * v18713)
  t293 = (v18730 >> 0x3c)
  t294 = (v18739 >> 0x20)
  t295 = (v18741 >> (zext<64>(extract<7:0>(v18732)) & 0x3f))
  t296 = (v18748 ^ v18726)
  t297 = (v18764 * v18713)
  t298 = (v18777 ^ v18775)
  t299 = (v18781 * v18775)
  t300 = (v18792 >> 0x3c)
  t301 = (v18801 >> 0x20)
  t302 = (v18803 >> (zext<64>(extract<7:0>(v18794)) & 0x3f))
  t303 = (v18810 ^ v18788)
  t304 = (v18819 * v18775)
  t305 = (v18771 ^ v18836)
  t306 = (v18859 ^ v18850)
  t307 = concat(0x0, ((v18873 == 0) ? 0x1 : 0x0))
  t308 = (v18890 ^ v18888)
  t309 = (v18894 * v18888)
  t310 = (v18905 >> 0x3c)
  t311 = (v18914 >> 0x20)
  t312 = (v18916 >> (zext<64>(extract<7:0>(v18907)) & 0x3f))
  t313 = (v18923 ^ v18901)
  t314 = (v18930 * v18888)
  t315 = (v18937 ^ v18857)
  t316 = (v18959 ^ v18941)
  t317 = concat(0x0, ((v18973 == 0) ? 0x1 : 0x0))
  t318 = (v18968 | v18868)
  t319 = concat(0x0, ((v19000 == 1) ? 0x1 : 0x0))
  t320 = (v19006 ^ v19004)
  t321 = (v19019 * v19004)
  t322 = (v19030 >> 0x3c)
  t323 = (v19039 >> 0x20)
  t324 = (v19041 >> (zext<64>(extract<7:0>(v19032)) & 0x3f))
  t325 = (v19048 ^ v19026)
  t326 = (v19055 * v19004)
  t327 = (v19062 ^ v18857)
  t328 = concat(0x0, ((v19088 == 0) ? 0x1 : 0x0))
  t329 = concat(0x0, ((v19088 == 1) ? 0x1 : 0x0))
  t330 = zext<?>(v19107)
  t331 = (v19117 * v19108)
  t332 = (v19139 - v19119)
  t333 = (v19155 + v19119)
  t334 = (v19163 + v19182)
  t335 = (v19425 * v19123)
  t336 = (v19448 - v19433)
  t337 = (v19464 + v19433)
  t338 = (v19472 + v19480)
  t339 = (v19503 ^ v19376)
  t340 = (v19550 * v19123)
  t341 = (v19571 - v19554)
  t342 = (v19602 + v19554)
  t343 = (v19610 + v19587)
  t344 = (v19637 ^ v19376)
  t345 = (v19736 * v19558)
  t346 = (v19765 + v19773)
  t347 = (v19835 ^ v19376)
  t348 = (v19376 - v19854)
  t349 = (v19933 ^ v19931)
  t350 = (v19935 * v19931)
  t351 = (v19946 >> 0x3c)
  t352 = (v19955 >> 0x20)
  t353 = (v19957 >> (zext<64>(extract<7:0>(v19948)) & 0x3f))
  t354 = (v19984 ^ v19982)
  t355 = (v19986 * v19982)
  t356 = (v19997 >> 0x3c)
  t357 = (v20006 >> 0x20)
  t358 = (v20008 >> (zext<64>(extract<7:0>(v19999)) & 0x3f))
  t359 = (v19964 ^ v19942)
  t360 = (v20022 * v19931)
  t361 = (v20015 ^ v19993)
  t362 = (v20033 * v19982)
  t363 = (v20040 ^ v20029)
  t364 = concat(0x0, ((v20138 == 1) ? 0x1 : 0x0))
  t365 = zext<?>(v20142)
  t366 = (v20165 ^ v20152)
  t367 = (v20167 * v20152)
  t368 = (v20178 >> 0x3c)
  t369 = (v20187 >> 0x20)
  t370 = (v20189 >> (zext<64>(extract<7:0>(v20180)) & 0x3f))
  t371 = (v20196 ^ v20174)
  t372 = (v20214 * v20152)
  t373 = (v20221 ^ v20029)
  t374 = concat(0x0, ((v20258 == 1) ? 0x1 : 0x0))
  t375 = zext<?>(v20262)
  t376 = (v19929 ^ v20272)
  t377 = (v20274 * v20272)
  t378 = (v20285 >> 0x3c)
  t379 = (v20294 >> 0x20)
  t380 = (v20296 >> (zext<64>(extract<7:0>(v20287)) & 0x3f))
  t381 = (v20303 ^ v20281)
  t382 = (v20310 * v20272)
  t383 = zext<?>(v20323)
  t384 = (v20317 ^ v20029)
  t385 = concat(0x0, ((v20353 == 1) ? 0x1 : 0x0))
  t386 = zext<?>(v20388)
  t387 = (v20396 * v20389)
  t388 = (v20380 + v20398)
  t389 = (v20500 * v20389)
  t390 = (v20518 + v20526)
  t391 = (v20582 * v20389)
  t392 = (v20600 + v20608)
  t393 = (v20664 * v20389)
  t394 = (v20682 + v20690)
  t395 = (v20746 * v20772)
  t396 = (v20764 + v20774)
  t397 = (v20807 * v20389)
  t398 = (v20839 + v20847)
  t399 = (v20872 ^ v20910)
  t400 = (v20919 - v20912)
  t401 = (v20987 * v20772)
  t402 = (v21014 + v21022)
  t403 = (v21055 * v20389)
  t404 = (v21085 + v21093)
  t405 = (v21157 ^ v20910)
  t406 = (v21174 - v21167)
  t407 = (v21189 + v21181)
  t408 = (v21310 * v20772)
  t409 = (v21337 + v21345)
  t410 = (v21378 * v20389)
  t411 = (v21408 + v21416)
  t412 = (v22299 - v22297)
  t413 = (v22301 + v22290)
  t414 = (v22317 + v22309)
  t415 = (v22319 * v19123)
  t416 = (v22372 + v21988)
  t417 = (v22376 - v22368)
  t418 = extract<63:56>(v2059)
  t419 = extract<55:48>(v2059)
  t420 = extract<47:40>(v2059)
  t421 = extract<39:32>(v2059)
  t422 = extract<31:24>(v2059)
  t423 = extract<23:16>(v2059)
  t424 = extract<15:8>(v2059)
  t425 = extract<63:56>(v2050)
  t426 = extract<55:48>(v2050)
  t427 = extract<47:40>(v2050)
  t428 = extract<39:32>(v2050)
  t429 = extract<31:24>(v2050)
  t430 = extract<23:16>(v2050)
  t431 = extract<15:8>(v2050)
  t432 = extract<63:56>(v2056)
  t433 = extract<55:48>(v2056)
  t434 = extract<47:40>(v2056)
  t435 = extract<39:32>(v2056)
  t436 = extract<31:24>(v2056)
  t437 = extract<23:16>(v2056)
  t438 = extract<15:8>(v2056)
  t439 = extract<63:56>(v2048)
  t440 = extract<55:48>(v2048)
  t441 = extract<47:40>(v2048)
  t442 = extract<39:32>(v2048)
  t443 = extract<31:24>(v2048)
  t444 = extract<23:16>(v2048)
  t445 = extract<15:8>(v2048)
  t446 = extract<63:56>(v2049)
  t447 = extract<55:48>(v2049)
  t448 = extract<47:40>(v2049)
  t449 = extract<39:32>(v2049)
  t450 = extract<31:24>(v2049)
  t451 = extract<23:16>(v2049)
  t452 = extract<15:8>(v2049)
  t453 = extract<63:56>(v2055)
  t454 = extract<55:48>(v2055)
  t455 = extract<47:40>(v2055)
  t456 = extract<39:32>(v2055)
  t457 = extract<31:24>(v2055)
  t458 = extract<23:16>(v2055)
  t459 = extract<15:8>(v2055)
  t460 = extract<63:56>(v2054)
  t461 = extract<55:48>(v2054)
  t462 = extract<47:40>(v2054)
  t463 = extract<39:32>(v2054)
  t464 = extract<31:24>(v2054)
  t465 = extract<23:16>(v2054)
  t466 = extract<15:8>(v2054)
  t467 = extract<63:56>(v2051)
  t468 = extract<55:48>(v2051)
  t469 = extract<47:40>(v2051)
  t470 = extract<39:32>(v2051)
  t471 = extract<31:24>(v2051)
  t472 = extract<23:16>(v2051)
  t473 = extract<15:8>(v2051)
  t474 = extract<63:56>(v2247)
  t475 = extract<55:48>(v2247)
  t476 = extract<47:40>(v2247)
  t477 = extract<39:32>(v2247)
  t478 = extract<31:24>(v2247)
  t479 = extract<23:16>(v2247)
  t480 = extract<15:8>(v2247)
  t481 = extract<63:56>(v2058)
  t482 = extract<55:48>(v2058)
  t483 = extract<47:40>(v2058)
  t484 = extract<39:32>(v2058)
  t485 = extract<31:24>(v2058)
  t486 = extract<23:16>(v2058)
  t487 = extract<15:8>(v2058)
  t488 = extract<63:56>(v2053)
  t489 = extract<55:48>(v2053)
  t490 = extract<47:40>(v2053)
  t491 = extract<39:32>(v2053)
  t492 = extract<31:24>(v2053)
  t493 = extract<23:16>(v2053)
  t494 = extract<15:8>(v2053)
  t495 = extract<63:56>(v2057)
  t496 = extract<55:48>(v2057)
  t497 = extract<47:40>(v2057)
  t498 = extract<39:32>(v2057)
  t499 = extract<31:24>(v2057)
  t500 = extract<23:16>(v2057)
  t501 = extract<15:8>(v2057)
  t502 = extract<63:56>(v2806)
  t503 = extract<55:48>(v2806)
  t504 = extract<47:40>(v2806)
  t505 = extract<39:32>(v2806)
  t506 = extract<31:24>(v2806)
  t507 = extract<23:16>(v2806)
  t508 = extract<15:8>(v2806)
  t509 = extract<63:56>(v2792)
  t510 = extract<55:48>(v2792)
  t511 = extract<47:40>(v2792)
  t512 = extract<39:32>(v2792)
  t513 = extract<31:24>(v2792)
  t514 = extract<23:16>(v2792)
  t515 = extract<15:8>(v2792)
  t516 = extract<63:56>(v3263)
  t517 = extract<55:48>(v3263)
  t518 = extract<47:40>(v3263)
  t519 = extract<39:32>(v3263)
  t520 = extract<31:24>(v3263)
  t521 = extract<23:16>(v3263)
  t522 = extract<15:8>(v3263)
  t523 = extract<63:56>(v3411)
  t524 = extract<55:48>(v3411)
  t525 = extract<47:40>(v3411)
  t526 = extract<39:32>(v3411)
  t527 = extract<31:24>(v3411)
  t528 = extract<23:16>(v3411)
  t529 = extract<15:8>(v3411)
  t530 = extract<63:56>(v3489)
  t531 = extract<55:48>(v3489)
  t532 = extract<47:40>(v3489)
  t533 = extract<39:32>(v3489)
  t534 = extract<31:24>(v3489)
  t535 = extract<23:16>(v3489)
  t536 = extract<15:8>(v3489)
  t537 = extract<63:56>(v3502)
  t538 = extract<55:48>(v3502)
  t539 = extract<47:40>(v3502)
  t540 = extract<39:32>(v3502)
  t541 = extract<31:24>(v3502)
  t542 = extract<23:16>(v3502)
  t543 = extract<15:8>(v3502)
  t544 = extract<63:56>(v3515)
  t545 = extract<55:48>(v3515)
  t546 = extract<47:40>(v3515)
  t547 = extract<39:32>(v3515)
  t548 = extract<31:24>(v3515)
  t549 = extract<23:16>(v3515)
  t550 = extract<15:8>(v3515)
  t551 = extract<63:56>(v3528)
  t552 = extract<55:48>(v3528)
  t553 = extract<47:40>(v3528)
  t554 = extract<39:32>(v3528)
  t555 = extract<31:24>(v3528)
  t556 = extract<23:16>(v3528)
  t557 = extract<15:8>(v3528)
  t558 = extract<63:56>(v3541)
  t559 = extract<55:48>(v3541)
  t560 = extract<47:40>(v3541)
  t561 = extract<39:32>(v3541)
  t562 = extract<31:24>(v3541)
  t563 = extract<23:16>(v3541)
  t564 = extract<15:8>(v3541)
  t565 = extract<63:56>(v3554)
  t566 = extract<55:48>(v3554)
  t567 = extract<47:40>(v3554)
  t568 = extract<39:32>(v3554)
  t569 = extract<31:24>(v3554)
  t570 = extract<23:16>(v3554)
  t571 = extract<15:8>(v3554)
  t572 = extract<63:56>(v3593)
  t573 = extract<55:48>(v3593)
  t574 = extract<47:40>(v3593)
  t575 = extract<39:32>(v3593)
  t576 = extract<31:24>(v3593)
  t577 = extract<23:16>(v3593)
  t578 = extract<15:8>(v3593)
  t579 = extract<63:56>(v4230)
  t580 = extract<55:48>(v4230)
  t581 = extract<47:40>(v4230)
  t582 = extract<39:32>(v4230)
  t583 = extract<31:24>(v4230)
  t584 = extract<23:16>(v4230)
  t585 = extract<15:8>(v4230)
  t586 = extract<63:56>(v4302)
  t587 = extract<55:48>(v4302)
  t588 = extract<47:40>(v4302)
  t589 = extract<39:32>(v4302)
  t590 = extract<31:24>(v4302)
  t591 = extract<23:16>(v4302)
  t592 = extract<15:8>(v4302)
  t593 = (0xe2efea57 - extract<31:0>(v4391))
  t594 = (v4393 + 0x386b)
  t595 = extract<31:0>(v4391)
  t596 = extract<15:8>(v4391)
  t597 = extract<7:0>(v4391)
  t598 = extract<15:0>(v4391)
  t599 = extract<31:0>(v5424)
  t600 = (v5428 >> 0xe)
  t601 = (v5439 >> 0x10)
  t602 = (v5442 ^ v5431)
  t603 = (v5467 >> 0xb)
  t604 = (v5478 >> 0x4)
  t605 = extract<31:0>(v5502)
  t606 = (v5509 & 0xfff)
  t607 = extract<31:0>(v5491)
  t608 = (v5520 ^ v5512)
  t609 = (v5512 ^ v5470)
  t610 = (v5470 ^ v5481)
  t611 = (v5481 ^ extract<31:0>(v5460))
  t612 = (v5450 ^ extract<31:0>(v5460))
  t613 = extract<31:0>(v5460)
  t614 = (v5563 ^ extract<31:0>(v5566))
  t615 = (v5539 ^ v5568)
  t616 = (v5523 ^ v5576)
  t617 = extract<31:0>(v5566)
  t618 = (v5599 >> 0x1f)
  t619 = extract<31:0>(v5612)
  t620 = (v5604 ^ extract<31:0>(v5592))
  t621 = (v5629 ^ extract<31:0>(v5612))
  t622 = (v5637 & 0x1)
  t623 = (v5568 << 0x9)
  t624 = (v5584 ^ v5653)
  t625 = extract<31:0>((v5646 + (v5662 * 0x2)))
  t626 = extract<31:0>(v5602)
  t627 = (v5672 >> 0xf)
  t628 = (v5675 ^ extract<31:0>(v5491))
  t629 = (extract<31:0>(v5491) ^ extract<31:0>(v5602))
  t630 = (v5547 ^ v5691)
  t631 = (v5531 ^ v5699)
  t632 = (v5707 ^ v5653)
  t633 = (extract<7:0>(v5612) ^ extract<7:0>(v5604))
  t634 = zext<?>(v5723)
  t635 = (v5724 ^ extract<31:0>(v5592))
  t636 = (v5727 & 0x1)
  t637 = extract<31:0>((v5736 + (v5716 * 0x2)))
  t638 = (v5669 + 0x5c832d3e)
  t639 = (v5743 & 0x5c832d3e)
  t640 = (v5757 + v5757)
  t641 = (v5748 - v5767)
  t642 = (v5787 >> 0x1b)
  t643 = (v5790 & 0x7)
  t644 = (v5806 >> 0x17)
  t645 = (v5809 ^ v5798)
  t646 = (v5817 ^ v5555)
  t647 = (extract<31:0>(v5592) & 0x7)
  t648 = (extract<31:0>(v5502) & 0x7)
  t649 = (v5841 ^ v5833)
  t650 = (v5849 ^ v5825)
  t651 = (v5865 >> 0x6)
  t652 = (v5868 ^ v5683)
  t653 = (v5884 >> 0x13)
  t654 = (v5887 & 0xf)
  t655 = extract<63:56>(v5602)
  t656 = extract<55:48>(v5602)
  t657 = extract<47:40>(v5602)
  t658 = extract<39:32>(v5602)
  t659 = extract<31:24>(v5602)
  t660 = extract<23:16>(v5602)
  t661 = extract<15:8>(v5602)
  t662 = (v5903 >> 0x1a)
  t663 = (v5917 & 0xf)
  t664 = (v5925 ^ v5895)
  t665 = (v5933 ^ v5876)
  t666 = (v5949 >> 0x1c)
  t667 = (extract<31:0>(v5612) & 0x3ff)
  t668 = (v5960 ^ v5952)
  t669 = (v5968 ^ v5941)
  t670 = (v5976 & 0x5c83)
  t671 = (v5748 & 0x1ffff)
  t672 = (v5778 & 0x1ffff)
  t673 = (v6012 - v6020)
  t674 = (v6012 - 0x12d3e)
  t675 = (extract<31:0>(v6100) - extract<31:0>(v6084))
  t676 = (v6108 << 0x11)
  t677 = (v6020 - 0x818c564c)
  t678 = extract<31:0>((v6126 + v6118))
  t679 = (v6134 + 0xe5117b8e)
  t680 = extract<31:0>(v8211)
  t681 = (v8213 >> 0x1b)
  t682 = (v8216 ^ extract<31:0>(v8211))
  t683 = (v8224 << 0x1d)
  t684 = (v8251 ^ v8224)
  t685 = (v8267 >> 0x19)
  t686 = (v8306 ^ v8267)
  t687 = (v8322 >> 0x1f)
  t688 = (v8322 << 0x1d)
  t689 = (v8357 | v8332)
  t690 = extract<31:0>(v8596)
  t691 = (extract<31:0>(v8596) + zext<?>(v8624))
  t692 = (v8630 - (v8614 + zext<?>(v8648)))
  t693 = (v8832 >> 0x19)
  t694 = (v8835 ^ extract<31:0>(v8211))
  t695 = (v8857 << 0x1f)
  t696 = (v8893 ^ v8857)
  t697 = (v8913 >> 0x7)
  t698 = (v8942 ^ v8913)
  t699 = (v8960 & 0x5c832d3e)
  t700 = (v8985 - v8975)
  t701 = (v8975 - v8997)
  t702 = (extract<31:0>(v9038) - zext<?>(v9042))
  t703 = extract<63:56>(v9105)
  t704 = extract<55:48>(v9105)
  t705 = extract<47:40>(v9105)
  t706 = extract<39:32>(v9105)
  t707 = extract<31:24>(v9105)
  t708 = extract<23:16>(v9105)
  t709 = extract<15:8>(v9105)
  t710 = extract<63:56>(v9149)
  t711 = extract<55:48>(v9149)
  t712 = extract<47:40>(v9149)
  t713 = extract<39:32>(v9149)
  t714 = extract<31:24>(v9149)
  t715 = extract<23:16>(v9149)
  t716 = extract<15:8>(v9149)
  t717 = extract<63:56>(v9184)
  t718 = extract<55:48>(v9184)
  t719 = extract<47:40>(v9184)
  t720 = extract<39:32>(v9184)
  t721 = extract<31:24>(v9184)
  t722 = extract<23:16>(v9184)
  t723 = extract<15:8>(v9184)
  t724 = extract<63:56>(v9259)
  t725 = extract<55:48>(v9259)
  t726 = extract<47:40>(v9259)
  t727 = extract<39:32>(v9259)
  t728 = extract<31:24>(v9259)
  t729 = extract<23:16>(v9259)
  t730 = extract<15:8>(v9259)
  t731 = extract<63:56>(v9719)
  t732 = extract<55:48>(v9719)
  t733 = extract<47:40>(v9719)
  t734 = extract<39:32>(v9719)
  t735 = extract<31:24>(v9719)
  t736 = extract<23:16>(v9719)
  t737 = extract<15:8>(v9719)
  t738 = extract<63:56>(v9958)
  t739 = extract<55:48>(v9958)
  t740 = extract<47:40>(v9958)
  t741 = extract<39:32>(v9958)
  t742 = extract<31:24>(v9958)
  t743 = extract<23:16>(v9958)
  t744 = extract<15:8>(v9958)
  t745 = extract<63:56>(v10408)
  t746 = extract<55:48>(v10408)
  t747 = extract<47:40>(v10408)
  t748 = extract<39:32>(v10408)
  t749 = extract<31:24>(v10408)
  t750 = extract<23:16>(v10408)
  t751 = extract<15:8>(v10408)
  t752 = extract<63:56>(v10412)
  t753 = extract<55:48>(v10412)
  t754 = extract<47:40>(v10412)
  t755 = extract<39:32>(v10412)
  t756 = extract<31:24>(v10412)
  t757 = extract<23:16>(v10412)
  t758 = extract<15:8>(v10412)
  t759 = extract<63:56>(v10432)
  t760 = extract<55:48>(v10432)
  t761 = extract<47:40>(v10432)
  t762 = extract<39:32>(v10432)
  t763 = extract<31:24>(v10432)
  t764 = extract<23:16>(v10432)
  t765 = extract<15:8>(v10432)
  t766 = extract<63:56>(v10386)
  t767 = extract<55:48>(v10386)
  t768 = extract<47:40>(v10386)
  t769 = extract<39:32>(v10386)
  t770 = extract<31:24>(v10386)
  t771 = extract<23:16>(v10386)
  t772 = extract<15:8>(v10386)
  t773 = extract<63:56>(v10442)
  t774 = extract<55:48>(v10442)
  t775 = extract<47:40>(v10442)
  t776 = extract<39:32>(v10442)
  t777 = extract<31:24>(v10442)
  t778 = extract<23:16>(v10442)
  t779 = extract<15:8>(v10442)
  t780 = extract<63:56>(v10420)
  t781 = extract<55:48>(v10420)
  t782 = extract<47:40>(v10420)
  t783 = extract<39:32>(v10420)
  t784 = extract<31:24>(v10420)
  t785 = extract<23:16>(v10420)
  t786 = extract<15:8>(v10420)
  t787 = extract<63:56>(v10414)
  t788 = extract<55:48>(v10414)
  t789 = extract<47:40>(v10414)
  t790 = extract<39:32>(v10414)
  t791 = extract<31:24>(v10414)
  t792 = extract<23:16>(v10414)
  t793 = extract<15:8>(v10414)
  t794 = -(v10718)
  t795 = (extract<31:0>(v10635) * 0xe34d7424)
  t796 = (0x254e151d ^ v10738)
  t797 = extract<63:56>(v10831)
  t798 = extract<55:48>(v10831)
  t799 = extract<47:40>(v10831)
  t800 = extract<39:32>(v10831)
  t801 = extract<31:24>(v10831)
  t802 = extract<23:16>(v10831)
  t803 = extract<15:8>(v10831)
  t804 = extract<63:56>(v10825)
  t805 = extract<55:48>(v10825)
  t806 = extract<47:40>(v10825)
  t807 = extract<39:32>(v10825)
  t808 = extract<31:24>(v10825)
  t809 = extract<23:16>(v10825)
  t810 = extract<15:8>(v10825)
  t811 = extract<63:56>(v10762)
  t812 = extract<55:48>(v10762)
  t813 = extract<47:40>(v10762)
  t814 = extract<39:32>(v10762)
  t815 = extract<31:24>(v10762)
  t816 = extract<23:16>(v10762)
  t817 = extract<15:8>(v10762)
  t818 = extract<63:56>(v10846)
  t819 = extract<55:48>(v10846)
  t820 = extract<47:40>(v10846)
  t821 = extract<39:32>(v10846)
  t822 = extract<31:24>(v10846)
  t823 = extract<23:16>(v10846)
  t824 = extract<15:8>(v10846)
  t825 = extract<63:56>(v10843)
  t826 = extract<55:48>(v10843)
  t827 = extract<47:40>(v10843)
  t828 = extract<39:32>(v10843)
  t829 = extract<31:24>(v10843)
  t830 = extract<23:16>(v10843)
  t831 = extract<15:8>(v10843)
  t832 = extract<63:56>(v11038)
  t833 = extract<55:48>(v11038)
  t834 = extract<47:40>(v11038)
  t835 = extract<39:32>(v11038)
  t836 = extract<31:24>(v11038)
  t837 = extract<23:16>(v11038)
  t838 = extract<15:8>(v11038)
  t839 = extract<63:56>(v10840)
  t840 = extract<55:48>(v10840)
  t841 = extract<47:40>(v10840)
  t842 = extract<39:32>(v10840)
  t843 = extract<31:24>(v10840)
  t844 = extract<23:16>(v10840)
  t845 = extract<15:8>(v10840)
  t846 = extract<63:56>(v10828)
  t847 = extract<55:48>(v10828)
  t848 = extract<47:40>(v10828)
  t849 = extract<39:32>(v10828)
  t850 = extract<31:24>(v10828)
  t851 = extract<23:16>(v10828)
  t852 = extract<15:8>(v10828)
  t853 = extract<63:56>(v11768)
  t854 = extract<55:48>(v11768)
  t855 = extract<47:40>(v11768)
  t856 = extract<39:32>(v11768)
  t857 = extract<31:24>(v11768)
  t858 = extract<23:16>(v11768)
  t859 = extract<15:8>(v11768)
  t860 = extract<63:56>(v11813)
  t861 = extract<55:48>(v11813)
  t862 = extract<47:40>(v11813)
  t863 = extract<39:32>(v11813)
  t864 = extract<31:24>(v11813)
  t865 = extract<23:16>(v11813)
  t866 = extract<15:8>(v11813)
  t867 = (v12000 - v12007)
  t868 = (extract<31:0>(v12032) & extract<31:0>(v11947))
  t869 = extract<63:56>(v12035)
  t870 = extract<55:48>(v12035)
  t871 = extract<47:40>(v12035)
  t872 = extract<39:32>(v12035)
  t873 = extract<31:24>(v12034)
  t874 = extract<23:16>(v12034)
  t875 = extract<15:8>(v12034)
  t876 = extract<63:56>(v12059)
  t877 = extract<55:48>(v12059)
  t878 = extract<47:40>(v12059)
  t879 = extract<39:32>(v12059)
  t880 = extract<31:24>(v12059)
  t881 = extract<23:16>(v12059)
  t882 = extract<15:8>(v12059)
  t883 = extract<63:56>(v12104)
  t884 = extract<55:48>(v12104)
  t885 = extract<47:40>(v12104)
  t886 = extract<39:32>(v12104)
  t887 = extract<31:24>(v12104)
  t888 = extract<23:16>(v12104)
  t889 = extract<15:8>(v12104)
  t890 = extract<63:56>(v12130)
  t891 = extract<55:48>(v12130)
  t892 = extract<47:40>(v12130)
  t893 = extract<39:32>(v12130)
  t894 = extract<31:24>(v12130)
  t895 = extract<23:16>(v12130)
  t896 = extract<15:8>(v12130)
  t897 = extract<63:56>(v12158)
  t898 = extract<55:48>(v12158)
  t899 = extract<47:40>(v12158)
  t900 = extract<39:32>(v12158)
  t901 = extract<31:24>(v12158)
  t902 = extract<23:16>(v12158)
  t903 = extract<15:8>(v12158)
  t904 = extract<63:56>(v15807)
  t905 = extract<55:48>(v15807)
  t906 = extract<47:40>(v15807)
  t907 = extract<39:32>(v15807)
  t908 = extract<31:24>(v15807)
  t909 = extract<23:16>(v15807)
  t910 = extract<15:8>(v15807)
  t911 = extract<63:56>(v16031)
  t912 = extract<55:48>(v16031)
  t913 = extract<47:40>(v16031)
  t914 = extract<39:32>(v16031)
  t915 = extract<63:56>(v17198)
  t916 = extract<55:48>(v17198)
  t917 = extract<47:40>(v17198)
  t918 = extract<39:32>(v17198)
  t919 = extract<31:24>(v17198)
  t920 = extract<23:16>(v17198)
  t921 = extract<15:8>(v17198)
  t922 = extract<63:56>(v17819)
  t923 = extract<55:48>(v17819)
  t924 = extract<47:40>(v17819)
  t925 = extract<39:32>(v17819)
  t926 = extract<31:24>(v17819)
  t927 = extract<23:16>(v17819)
  t928 = extract<15:8>(v17819)
  t929 = extract<63:56>(v17845)
  t930 = extract<55:48>(v17845)
  t931 = extract<47:40>(v17845)
  t932 = extract<39:32>(v17845)
  t933 = extract<31:24>(v17845)
  t934 = extract<23:16>(v17845)
  t935 = extract<15:8>(v17845)
  t936 = extract<63:56>(v17572)
  t937 = extract<55:48>(v17572)
  t938 = extract<47:40>(v17572)
  t939 = extract<39:32>(v17572)
  t940 = extract<31:24>(v17572)
  t941 = extract<23:16>(v17572)
  t942 = extract<15:8>(v17572)
  t943 = extract<63:56>(v17892)
  t944 = extract<55:48>(v17892)
  t945 = extract<47:40>(v17892)
  t946 = extract<39:32>(v17892)
  t947 = extract<31:24>(v17892)
  t948 = extract<23:16>(v17892)
  t949 = extract<15:8>(v17892)
  t950 = extract<63:56>(v17968)
  t951 = extract<55:48>(v17968)
  t952 = extract<47:40>(v17968)
  t953 = extract<39:32>(v17968)
  t954 = extract<31:24>(v17968)
  t955 = extract<23:16>(v17968)
  t956 = extract<15:8>(v17968)
  t957 = extract<63:56>(v18024)
  t958 = extract<55:48>(v18024)
  t959 = extract<47:40>(v18024)
  t960 = extract<39:32>(v18024)
  t961 = extract<31:24>(v18024)
  t962 = extract<23:16>(v18024)
  t963 = extract<15:8>(v18024)
  t964 = extract<63:56>(v18083)
  t965 = extract<55:48>(v18083)
  t966 = extract<47:40>(v18083)
  t967 = extract<39:32>(v18083)
  t968 = extract<31:24>(v18083)
  t969 = extract<23:16>(v18083)
  t970 = extract<15:8>(v18083)
  t971 = extract<63:56>(v18176)
  t972 = extract<55:48>(v18176)
  t973 = extract<47:40>(v18176)
  t974 = extract<39:32>(v18176)
  t975 = extract<31:24>(v18176)
  t976 = extract<23:16>(v18176)
  t977 = extract<15:8>(v18176)
  t978 = extract<63:56>(v18379)
  t979 = extract<55:48>(v18379)
  t980 = extract<47:40>(v18379)
  t981 = extract<39:32>(v18379)
  t982 = extract<31:24>(v18379)
  t983 = extract<23:16>(v18379)
  t984 = extract<15:8>(v18379)
  t985 = extract<63:56>(v18414)
  t986 = extract<55:48>(v18414)
  t987 = extract<47:40>(v18414)
  t988 = extract<39:32>(v18414)
  t989 = extract<31:24>(v18414)
  t990 = extract<23:16>(v18414)
  t991 = extract<15:8>(v18414)
  t992 = extract<63:56>(v18588)
  t993 = extract<55:48>(v18588)
  t994 = extract<47:40>(v18588)
  t995 = extract<39:32>(v18588)
  t996 = extract<31:24>(v18588)
  t997 = extract<23:16>(v18588)
  t998 = extract<15:8>(v18588)
  t999 = extract<63:56>(v18857)
  t1000 = extract<55:48>(v18857)
  t1001 = extract<47:40>(v18857)
  t1002 = extract<39:32>(v18857)
  t1003 = extract<31:24>(v18857)
  t1004 = extract<23:16>(v18857)
  t1005 = extract<15:8>(v18857)
  t1006 = extract<63:56>(v18892)
  t1007 = extract<55:48>(v18892)
  t1008 = extract<47:40>(v18892)
  t1009 = extract<39:32>(v18892)
  t1010 = extract<31:24>(v18892)
  t1011 = extract<23:16>(v18892)
  t1012 = extract<15:8>(v18892)
  t1013 = (v19066 - v19073)
  t1014 = (extract<31:0>(v19105) & extract<31:0>(v19002))
  t1015 = extract<63:56>(v19194)
  t1016 = extract<55:48>(v19194)
  t1017 = extract<47:40>(v19194)
  t1018 = extract<39:32>(v19194)
  t1019 = extract<31:24>(v19194)
  t1020 = extract<23:16>(v19194)
  t1021 = extract<15:8>(v19194)
  t1022 = extract<63:56>(v19207)
  t1023 = extract<55:48>(v19207)
  t1024 = extract<47:40>(v19207)
  t1025 = extract<39:32>(v19207)
  t1026 = extract<31:24>(v19207)
  t1027 = extract<23:16>(v19207)
  t1028 = extract<15:8>(v19207)
  t1029 = extract<63:56>(v19246)
  t1030 = extract<55:48>(v19246)
  t1031 = extract<47:40>(v19246)
  t1032 = extract<39:32>(v19246)
  t1033 = extract<31:24>(v19246)
  t1034 = extract<23:16>(v19246)
  t1035 = extract<15:8>(v19246)
  t1036 = extract<63:56>(v19259)
  t1037 = extract<55:48>(v19259)
  t1038 = extract<47:40>(v19259)
  t1039 = extract<39:32>(v19259)
  t1040 = extract<31:24>(v19259)
  t1041 = extract<23:16>(v19259)
  t1042 = extract<15:8>(v19259)
  t1043 = extract<63:56>(v19272)
  t1044 = extract<55:48>(v19272)
  t1045 = extract<47:40>(v19272)
  t1046 = extract<39:32>(v19272)
  t1047 = extract<31:24>(v19272)
  t1048 = extract<23:16>(v19272)
  t1049 = extract<15:8>(v19272)
  t1050 = extract<63:56>(v19285)
  t1051 = extract<55:48>(v19285)
  t1052 = extract<47:40>(v19285)
  t1053 = extract<39:32>(v19285)
  t1054 = extract<31:24>(v19285)
  t1055 = extract<23:16>(v19285)
  t1056 = extract<15:8>(v19285)
  t1057 = extract<63:56>(v19337)
  t1058 = extract<55:48>(v19337)
  t1059 = extract<47:40>(v19337)
  t1060 = extract<39:32>(v19337)
  t1061 = extract<31:24>(v19337)
  t1062 = extract<23:16>(v19337)
  t1063 = extract<15:8>(v19337)
  t1064 = extract<63:56>(v19378)
  t1065 = extract<55:48>(v19378)
  t1066 = extract<47:40>(v19378)
  t1067 = extract<39:32>(v19378)
  t1068 = extract<31:24>(v19378)
  t1069 = extract<23:16>(v19378)
  t1070 = extract<15:8>(v19378)
  t1071 = extract<63:56>(v19511)
  t1072 = extract<55:48>(v19511)
  t1073 = extract<47:40>(v19511)
  t1074 = extract<39:32>(v19511)
  t1075 = extract<31:24>(v19511)
  t1076 = extract<23:16>(v19511)
  t1077 = extract<15:8>(v19511)
  t1078 = extract<63:56>(v19123)
  t1079 = extract<55:48>(v19123)
  t1080 = extract<47:40>(v19123)
  t1081 = extract<39:32>(v19123)
  t1082 = extract<31:24>(v19107)
  t1083 = extract<23:16>(v19107)
  t1084 = extract<15:8>(v19107)
  t1085 = extract<63:56>(v19645)
  t1086 = extract<55:48>(v19645)
  t1087 = extract<47:40>(v19645)
  t1088 = extract<39:32>(v19645)
  t1089 = extract<31:24>(v19645)
  t1090 = extract<23:16>(v19645)
  t1091 = extract<15:8>(v19645)
  t1092 = extract<63:56>(v19376)
  t1093 = extract<55:48>(v19376)
  t1094 = extract<47:40>(v19376)
  t1095 = extract<39:32>(v19376)
  t1096 = extract<31:24>(v19376)
  t1097 = extract<23:16>(v19376)
  t1098 = extract<15:8>(v19376)
  t1099 = extract<63:56>((v19378 + v20066))
  t1100 = extract<55:48>((v19378 + v20066))
  t1101 = extract<47:40>((v19378 + v20066))
  t1102 = extract<39:32>((v19378 + v20066))
  t1103 = extract<31:24>((v19378 + v20066))
  t1104 = extract<23:16>((v19378 + v20066))
  t1105 = extract<15:8>((v19378 + v20066))
  t1106 = (v19378 + v20066)
  t1107 = (v20116 - v20123)
  t1108 = extract<31:0>(v20140)
  t1109 = extract<63:56>(v19929)
  t1110 = extract<55:48>(v19929)
  t1111 = extract<47:40>(v19929)
  t1112 = extract<39:32>(v19929)
  t1113 = extract<31:24>(v19929)
  t1114 = extract<23:16>(v19929)
  t1115 = extract<15:8>(v19929)
  t1116 = extract<63:56>(v19875)
  t1117 = extract<55:48>(v19875)
  t1118 = extract<47:40>(v19875)
  t1119 = extract<39:32>(v19875)
  t1120 = extract<31:24>(v19875)
  t1121 = extract<23:16>(v19875)
  t1122 = extract<15:8>(v19875)
  t1123 = extract<63:56>(v20029)
  t1124 = extract<55:48>(v20029)
  t1125 = extract<47:40>(v20029)
  t1126 = extract<39:32>(v20029)
  t1127 = extract<31:24>(v20029)
  t1128 = extract<23:16>(v20029)
  t1129 = extract<15:8>(v20029)
  t1130 = (v20236 - v20243)
  t1131 = extract<31:0>(v20260)
  t1132 = (v20262 & v20142)
  t1133 = (v20331 - v20338)
  t1134 = (v20323 & extract<31:0>(v20355))
  t1135 = extract<63:56>(v20933)
  t1136 = extract<55:48>(v20933)
  t1137 = extract<47:40>(v20933)
  t1138 = extract<39:32>(v20933)
  t1139 = extract<31:24>(v20933)
  t1140 = extract<23:16>(v20933)
  t1141 = extract<15:8>(v20933)
  t1142 = extract<63:56>(v20389)
  t1143 = extract<55:48>(v20389)
  t1144 = extract<47:40>(v20389)
  t1145 = extract<39:32>(v20389)
  t1146 = extract<31:24>(v20388)
  t1147 = extract<23:16>(v20388)
  t1148 = extract<15:8>(v20388)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812833e8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180cfa0e9: mov rbp, rsp
    rbp = v2770;

    // 0x180cfa0f3: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2247;

    // 0x180cfa0fb: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180cfa10a: sub rdx, r15
    rdx = t1;

    // 0x180cfa10d: mov r10, rdx
    r10 = v2798;

    // 0x180cfa110: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180cfa13b: mov r11, rdx
    r11 = v2841;

    // 0x180cfa148: mov rsi, rax
    rsi = v2794;

    // 0x180cfa14b: xor rsi, rdx
    rsi = v2845;

    // 0x180cfa152: mov rcx, rsi
    rcx = v2856;

    // 0x180cfa159: mov rdi, rsi
    rdi = v2856;

    // 0x180cfa16a: mov r9, rdi
    r9 = v2892;

    // 0x180cfa177: mov rdi, rax
    rdi = v2794;

    // 0x180cfa17a: xor rdi, rdx
    rdi = v2898;

    // 0x180cfa181: mov rcx, rdi
    rcx = v2909;

    // 0x180cfa188: mov r8, rdi
    r8 = v2909;

    // 0x180cfa192: mov rbx, r11
    rbx = v2843;

    // 0x180cfa195: mov r14, r11
    r14 = v2843;

    // 0x180cfa1a0: mov rsi, r10
    rsi = v2806;

    // 0x180cfa1b1: mov r11, r9
    r11 = v2896;

    // 0x180cfa1c1: sete r10b
    r10 = t2;

    // 0x180cfa1d3: mov rdi, rax
    rdi = v2794;

    // 0x180cfa1d6: mov r9, rax
    r9 = v2794;

    // 0x180cfa1e0: xor rdi, rdx
    rdi = v3006;

    // 0x180cfa1e7: mov rcx, rdi
    rcx = v3030;

    // 0x180cfa1ee: mov r8, rdi
    r8 = v3030;

    // 0x180cfa229: mov rdi, r9
    rdi = v3010;

    // 0x180cfa22c: xor rdi, rdx
    rdi = v3118;

    // 0x180cfa233: mov rcx, rdi
    rcx = v3129;

    // 0x180cfa23a: mov r9, rdi
    r9 = v3129;

    // 0x180cfa279: sub rsi, rcx
    rsi = t3;

    // 0x180cfa286: add rdi, rsi
    rdi = t4;

    // 0x180cfa28d: mov rsi, r15
    rsi = v2792;

    // 0x180cfa297: add rcx, r15
    rcx = t5;

    // 0x180cfa29a: add rcx, rdi
    rcx = v3255;

    // 0x180cfa29d: mov r14, rcx
    r14 = v3263;

    // 0x180cfa2b1: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180cfa2c3: mov r10, rdx
    r10 = v3297;

    // 0x180cfa2c6: mov r15, rdx
    r15 = v3297;

    // 0x180cfa2fb: mov rdx, rcx
    rdx = v3293;

    // 0x180cfa319: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180cfa31e: add rax, rcx
    rax = t6;

    // 0x180cfa336: add rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180cfa354: mov rcx, rax
    rcx = v3472;

    // 0x180cfa357: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180cfa362: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180cfa36e: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180cfa37d: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180cfa38c: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180cfa39b: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180cfa3aa: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180cfa3d7: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180cfa415: imul rsi, r9
    rsi = v3330;

    // 0x180cfa419: mov rax, rdx
    rax = v3375;

    // 0x180cfa474: mov r9, r15
    r9 = v3307;

    // 0x180cfa4be: mov rax, qword ptr [rbp - 0x40]
    rax = v2843;

    // 0x180cfa4c6: mov r14, rsi
    r14 = v3766;

    // 0x180cfa4c9: sub r14, r10
    r14 = v3821;

    // 0x180cfa4d0: add r10, r9
    r10 = v3795;

    // 0x180cfa4df: mov r8, rdx
    r8 = v3700;

    // 0x180cfa4e2: sub r8, rcx
    r8 = v3856;

    // 0x180cfa4f1: mov rbx, r11
    rbx = v3710;

    // 0x180cfa4f4: sbb rbx, r15
    rbx = v3879;

    // 0x180cfa4ff: mov rsi, rax
    rsi = v3815;

    // 0x180cfa502: add r8, rcx
    r8 = v3843;

    // 0x180cfa52c: mov r8, r13
    r8 = v2808;

    // 0x180cfa542: mov rcx, rax
    rcx = v3944;

    // 0x180cfa55f: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3297;

    // 0x180cfa563: mov rdi, rbx
    rdi = v3997;

    // 0x180cfa581: mov r12, rdi
    r12 = v4011;

    // 0x180cfa584: sub r12, r15
    r12 = v4041;

    // 0x180cfa596: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3375;

    // 0x180cfa5a7: add r15, rax
    r15 = v4067;

    // 0x180cfa5af: mov rax, rdx
    rax = v3700;

    // 0x180cfa5b2: sub rax, rcx
    rax = v4096;

    // 0x180cfa5cf: sbb r11, rdx
    r11 = v3710;

    // 0x180cfa5e5: add rax, rcx
    rax = v4094;

    // 0x180cfa605: mov r12, qword ptr [rbp - 0x108]
    r12 = v3541;

    // 0x180cfa616: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3263;

    // 0x180cfa62b: mov r15, qword ptr [rbp - 0x28]
    r15 = v2806;

    // 0x180cfa62f: mov rcx, r15
    rcx = v4256;

    // 0x180cfa632: sub rcx, rax
    rcx = t7;

    // 0x180cfa63f: add r10, rcx
    r10 = t8;

    // 0x180cfa646: mov r11, qword ptr [rbp - 0x110]
    r11 = v2792;

    // 0x180cfa64d: add rax, r11
    rax = t9;

    // 0x180cfa650: add rax, r10
    rax = v4284;

    // 0x180cfa65d: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3554;

    // 0x180cfa675: mov rcx, rdi
    rcx = v4057;

    // 0x180cfa678: sub rcx, r11
    rcx = t10;

    // 0x180cfa67b: add rcx, rax
    rcx = t11;

    // 0x180cfa688: add rax, rcx
    rax = t12;

    // 0x180cfa68f: mov rcx, r15
    rcx = v4256;

    // 0x180cfa692: sub rcx, rax
    rcx = v4356;

    // 0x180cfa695: add rax, r11
    rax = v4282;

    // 0x180cfa698: mov r10, qword ptr [rbp - 0x30]
    r10 = v3474;

    // 0x180cfa6a0: mov r11, rcx
    r11 = v4376;

    // 0x180cfa6ac: mov rdx, r12
    rdx = v4230;

    // 0x180cfa6af: sub ecx, edx
    rcx = t13;

    // 0x180cfa6b1: add ecx, 0x386b
    rcx = t14;

    // 0x180cfa6ba: add ecx, edx
    rcx = t15;

    // 0x180cfa6c1: mov rdx, rsi
    rdx = v3897;

    // 0x180cfa6c4: mov rax, qword ptr [rbp - 0x20]
    rax = v3766;

    // 0x180cfa705: sub rcx, rsi
    rcx = v4490;

    // 0x180cfa718: add rax, rsi
    rax = v4516;

    // 0x180cfa71f: mov rdx, r10
    rdx = v4374;

    // 0x180cfa722: add rax, r9
    rax = v4524;

    // 0x180cfa752: mov rsi, rcx
    rsi = v4558;

    // 0x180cfa76a: mov rcx, rax
    rcx = v4548;

    // 0x180cfa771: mov r9, r12
    r9 = v4552;

    // 0x180cfa78c: add r10, rcx
    r10 = v4632;

    // 0x180cfa7a3: mov r15, rax
    r15 = v4548;

    // 0x180cfa7a6: xor r15, rsi
    r15 = v4658;

    // 0x180cfa7ad: mov rcx, r15
    rcx = v4669;

    // 0x180cfa7b4: mov r14, r15
    r14 = v4669;

    // 0x180cfa7e0: mov r15, rax
    r15 = v4548;

    // 0x180cfa7e3: xor r15, rsi
    r15 = v4727;

    // 0x180cfa7ea: mov rcx, r15
    rcx = v4738;

    // 0x180cfa7f1: mov rbx, r15
    rbx = v4738;

    // 0x180cfa80f: mov r15, rax
    r15 = v4548;

    // 0x180cfa812: xor r15, rsi
    r15 = v4785;

    // 0x180cfa819: mov rcx, r15
    rcx = v4796;

    // 0x180cfa820: mov r13, r15
    r13 = v4796;

    // 0x180cfa85b: mov r15, rax
    r15 = v4548;

    // 0x180cfa85e: xor r15, r14
    r15 = v4868;

    // 0x180cfa865: mov rcx, r15
    rcx = v4879;

    // 0x180cfa86c: mov r13, r15
    r13 = v4879;

    // 0x180cfa897: mov rsi, rax
    rsi = v4548;

    // 0x180cfa89e: mov rbx, rax
    rbx = v4548;

    // 0x180cfa8b7: sub r14, rax
    r14 = v4976;

    // 0x180cfa90e: imul r11, rax
    r11 = v4708;

    // 0x180cfa912: mov rax, qword ptr [rbp - 0x68]
    rax = v4011;

    // 0x180cfa919: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2843;

    // 0x180cfa924: sub rsi, rax
    rsi = v5159;

    // 0x180cfa93b: add r11, rax
    r11 = v5185;

    // 0x180cfa965: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3297;

    // 0x180cfa97d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3375;

    // 0x180cfa984: add r10, rcx
    r10 = v5257;

    // 0x180cfa998: mov r10, r8
    r10 = v3942;

    // 0x180cfa9b2: add rcx, rax
    rcx = v5201;

    // 0x180cfa9b5: mov rdx, rcx
    rdx = v5325;

    // 0x180cfa9bc: mov rcx, r11
    rcx = v5220;

    // 0x180cfa9c6: add r12, r11
    r12 = v5220;

    // 0x180cfa9e8: add r12, rcx
    r12 = v5406;

    // 0x180cfa9f5: imul rsi, qword ptr [rbp - 0x100]
    rsi = t16;

    // 0x180cfa9fd: mov eax, esi
    rax = t17;

    // 0x180cfa9ff: shr eax, 0xe
    rax = t18;

    // 0x180cfaa02: mov ebx, esi
    rbx = t19;

    // 0x180cfaa04: shr ebx, 0x10
    rbx = t20;

    // 0x180cfaa07: xor ebx, eax
    rbx = t21;

    // 0x180cfaa09: mov rcx, rsi
    rcx = v5424;

    // 0x180cfaa0c: shr rcx, 7
    rcx = t22;

    // 0x180cfaa10: mov edx, esi
    rdx = t23;

    // 0x180cfaa12: shr edx, 0xb
    rdx = t24;

    // 0x180cfaa15: mov r14d, esi
    r14 = t25;

    // 0x180cfaa18: shr r14d, 4
    r14 = t26;

    // 0x180cfaa1c: mov r13, rsi
    r13 = v5424;

    // 0x180cfaa1f: shr r13, 0xd
    r13 = t27;

    // 0x180cfaa23: mov rax, rsi
    rax = v5424;

    // 0x180cfaa26: mov rdi, rsi
    rdi = v5424;

    // 0x180cfaa29: shr rax, 0x14
    rax = t28;

    // 0x180cfaa2d: mov r15d, eax
    r15 = t29;

    // 0x180cfaa30: and r15d, 0xfff
    r15 = t30;

    // 0x180cfaa37: mov r9d, r13d
    r9 = t31;

    // 0x180cfaa3a: xor r9d, r15d
    r9 = t32;

    // 0x180cfaa3d: xor r15d, edx
    r15 = t33;

    // 0x180cfaa40: xor edx, r14d
    rdx = t34;

    // 0x180cfaa43: xor r14d, ecx
    r14 = t35;

    // 0x180cfaa46: xor ebx, ecx
    rbx = t36;

    // 0x180cfaa48: mov esi, ecx
    rsi = t37;

    // 0x180cfaa4a: mov rcx, rdi
    rcx = v5500;

    // 0x180cfaa4d: xor esi, ecx
    rsi = t38;

    // 0x180cfaa4f: xor edx, esi
    rdx = t39;

    // 0x180cfaa51: xor r9d, edx
    r9 = t40;

    // 0x180cfaa54: shr rdi, 0x1d
    rdi = t41;

    // 0x180cfaa58: mov edx, ecx
    rdx = t42;

    // 0x180cfaa5a: mov r11, rcx
    r11 = v5566;

    // 0x180cfaa5d: shr edx, 0x1f
    rdx = t43;

    // 0x180cfaa60: shr rcx, 0x16
    rcx = t44;

    // 0x180cfaa64: mov r8d, ecx
    r8 = t45;

    // 0x180cfaa67: xor r8b, dl
    r8 = t46;

    // 0x180cfaa6a: xor edx, edi
    rdx = t47;

    // 0x180cfaa6c: xor edx, ecx
    rdx = t48;

    // 0x180cfaa6e: and edx, 1
    rdx = t49;

    // 0x180cfaa71: shl esi, 9
    rsi = t50;

    // 0x180cfaa74: xor r9d, esi
    r9 = t51;

    // 0x180cfaa77: lea r9d, [rdx + r9*2]
    r9 = t52;

    // 0x180cfaa7b: mov edx, r11d
    rdx = t53;

    // 0x180cfaa7e: shr edx, 0xf
    rdx = t54;

    // 0x180cfaa81: xor edx, r13d
    rdx = t55;

    // 0x180cfaa84: xor r13d, r11d
    r13 = t56;

    // 0x180cfaa87: xor r14d, r13d
    r14 = t57;

    // 0x180cfaa8a: xor r15d, r14d
    r15 = t58;

    // 0x180cfaa8d: xor r15d, esi
    r15 = t59;

    // 0x180cfaa90: movzx esi, r8b
    rsi = t60;

    // 0x180cfaa94: xor esi, edi
    rsi = t61;

    // 0x180cfaa96: and esi, 1
    rsi = t62;

    // 0x180cfaa99: lea esi, [rsi + r15*2]
    rsi = t63;

    // 0x180cfaa9d: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5203;

    // 0x180cfaaa4: add r9d, r8d
    r9 = t64;

    // 0x180cfaaa7: and esi, r8d
    rsi = t65;

    // 0x180cfaaaa: mov r15, r8
    r15 = v5746;

    // 0x180cfaaad: add esi, esi
    rsi = t66;

    // 0x180cfaaaf: mov r14d, r9d
    r14 = t64;

    // 0x180cfaab2: sub r9d, esi
    r9 = t67;

    // 0x180cfaab5: mov esi, r11d
    rsi = t68;

    // 0x180cfaab8: shr esi, 0x1b
    rsi = t69;

    // 0x180cfaabb: and esi, 7
    rsi = t70;

    // 0x180cfaabe: mov r8d, r11d
    r8 = t71;

    // 0x180cfaac1: shr r8d, 0x17
    r8 = t72;

    // 0x180cfaac5: xor r8d, esi
    r8 = t73;

    // 0x180cfaac8: xor r8d, ebx
    r8 = t74;

    // 0x180cfaacb: and edi, 7
    rdi = t75;

    // 0x180cfaace: and eax, 7
    rax = t76;

    // 0x180cfaad1: xor eax, edi
    rax = t77;

    // 0x180cfaad3: xor eax, r8d
    rax = t78;

    // 0x180cfaad6: mov esi, r11d
    rsi = t79;

    // 0x180cfaad9: shr esi, 6
    rsi = t80;

    // 0x180cfaadc: xor esi, edx
    rsi = t81;

    // 0x180cfaade: mov edx, r11d
    rdx = t82;

    // 0x180cfaae1: shr edx, 0x13
    rdx = t83;

    // 0x180cfaae4: and edx, 0xf
    rdx = t84;

    // 0x180cfaae7: mov edi, r11d
    rdi = t85;

    // 0x180cfaaf1: shr edi, 0x1a
    rdi = t86;

    // 0x180cfaaf4: and edi, 0xf
    rdi = t87;

    // 0x180cfaaf7: xor edi, edx
    rdi = t88;

    // 0x180cfaaf9: xor edi, esi
    rdi = t89;

    // 0x180cfaafb: mov edx, r11d
    rdx = t90;

    // 0x180cfaafe: shr edx, 0x1c
    rdx = t91;

    // 0x180cfab01: and ecx, 0x3ff
    rcx = t92;

    // 0x180cfab07: xor ecx, edx
    rcx = t93;

    // 0x180cfab09: xor ecx, edi
    rcx = t94;

    // 0x180cfab11: and ecx, edx
    rcx = t95;

    // 0x180cfab1d: and r14d, edx
    r14 = t96;

    // 0x180cfab20: and r9d, edx
    r9 = t97;

    // 0x180cfab23: mov r13, qword ptr [rbp - 0x30]
    r13 = v3474;

    // 0x180cfab38: mov rdi, rdx
    rdi = v6047;

    // 0x180cfab48: adc cx, 0
    rcx = t98;

    // 0x180cfab4f: adc ax, dx
    rax = t99;

    // 0x180cfab52: sub eax, ecx
    rax = t100;

    // 0x180cfab54: shl eax, 0x11
    rax = t101;

    // 0x180cfab57: sub r9d, edi
    r9 = t102;

    // 0x180cfab5a: lea r14d, [r9 + rax]
    r14 = t103;

    // 0x180cfab5e: add r14d, 0xe5117b8e
    r14 = t104;

    // 0x180cfab7c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3375;

    // 0x180cfab83: mov r8, rcx
    r8 = v6159;

    // 0x180cfab90: mov r9, qword ptr [rbp - 0x90]
    r9 = v2794;

    // 0x180cfaba5: mov rdi, rcx
    rdi = v6173;

    // 0x180cfaba8: mov r11, rcx
    r11 = v6173;

    // 0x180cfabab: xor rdi, rsi
    rdi = v6177;

    // 0x180cfabb2: mov rcx, rdi
    rcx = v6190;

    // 0x180cfabb9: mov rdx, rdi
    rdx = v6190;

    // 0x180cfabc6: mov r15, r8
    r15 = v6219;

    // 0x180cfabe1: mov r8, r11
    r8 = v6181;

    // 0x180cfabe4: mov rsi, r11
    rsi = v6181;

    // 0x180cfabe7: xor rsi, rax
    rsi = v6251;

    // 0x180cfabee: mov rcx, rsi
    rcx = v6264;

    // 0x180cfabf5: mov rdi, rsi
    rdi = v6264;

    // 0x180cfac06: mov r11, rdi
    r11 = v6300;

    // 0x180cfac09: mov rdi, r13
    rdi = v6028;

    // 0x180cfac1b: mov rax, rsi
    rax = v6323;

    // 0x180cfac28: mov r12, r15
    r12 = v6227;

    // 0x180cfac2e: mov r14, rsi
    r14 = v6323;

    // 0x180cfac34: mov r15, r11
    r15 = v6304;

    // 0x180cfac57: mov rsi, r8
    rsi = v6253;

    // 0x180cfac5a: mov r11, r8
    r11 = v6253;

    // 0x180cfac61: xor rsi, rdx
    rsi = v6379;

    // 0x180cfac68: mov rcx, rsi
    rcx = v6403;

    // 0x180cfac6f: mov r8, rsi
    r8 = v6403;

    // 0x180cfacad: mov rsi, r11
    rsi = v6383;

    // 0x180cfacb0: xor rsi, rdx
    rsi = v6494;

    // 0x180cfacb7: mov rcx, rsi
    rcx = v6505;

    // 0x180cfacbe: mov r8, rsi
    r8 = v6505;

    // 0x180cfacc5: shr r8, cl
    r8 = v6520;

    // 0x180cfacf6: mov rsi, rdx
    rsi = v6575;

    // 0x180cfacfd: add r12, rax
    r12 = v6329;

    // 0x180cfad0b: mov r15, rdi
    r15 = v6306;

    // 0x180cfad39: mov rcx, rbx
    rcx = v6157;

    // 0x180cfad4c: mov r11, r10
    r11 = v5293;

    // 0x180cfad6a: add r13, rax
    r13 = v6329;

    // 0x180cfad77: mov rax, r9
    rax = v6171;

    // 0x180cfad7a: xor rax, rdx
    rax = v6737;

    // 0x180cfad81: mov rcx, rax
    rcx = v6748;

    // 0x180cfad88: mov rsi, rax
    rsi = v6748;

    // 0x180cfad95: mov rdi, rsi
    rdi = v6777;

    // 0x180cfada2: mov r8, r9
    r8 = v6171;

    // 0x180cfada5: xor r8, rsi
    r8 = v6786;

    // 0x180cfadac: mov rcx, r8
    rcx = v6797;

    // 0x180cfadb3: mov rax, r8
    rax = v6797;

    // 0x180cfaddd: mov r8, r9
    r8 = v6171;

    // 0x180cfade0: mov r10, r9
    r10 = v6171;

    // 0x180cfade3: xor r8, rsi
    r8 = v6859;

    // 0x180cfadea: mov rcx, r8
    rcx = v6872;

    // 0x180cfadf1: mov rdx, r8
    rdx = v6872;

    // 0x180cfae1e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2843;

    // 0x180cfae32: sub r9, rsi
    r9 = v6952;

    // 0x180cfae61: mov r8, r10
    r8 = v6863;

    // 0x180cfae64: xor r8, rax
    r8 = v7003;

    // 0x180cfae6b: mov rcx, r8
    rcx = v7014;

    // 0x180cfae72: mov rbx, r8
    rbx = v7014;

    // 0x180cfaea3: mov r8, r10
    r8 = v6863;

    // 0x180cfaea6: mov r14, r10
    r14 = v6863;

    // 0x180cfaea9: xor r8, r11
    r8 = v7077;

    // 0x180cfaeb0: mov rcx, r8
    rcx = v7090;

    // 0x180cfaeb7: mov rbx, r8
    rbx = v7090;

    // 0x180cfaecb: mov r10, qword ptr [rbp - 0x78]
    r10 = v4437;

    // 0x180cfaecf: mov r12, qword ptr [rbp - 0x20]
    r12 = v5265;

    // 0x180cfaf0f: mov rbx, r14
    rbx = v7081;

    // 0x180cfaf12: xor rbx, rax
    rbx = v7198;

    // 0x180cfaf19: mov rcx, rbx
    rcx = v7209;

    // 0x180cfaf20: mov r8, rbx
    r8 = v7209;

    // 0x180cfaf2a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6047;

    // 0x180cfaf2e: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6308;

    // 0x180cfaf3a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5325;

    // 0x180cfaf3e: mov r14, qword ptr [rbp - 0x60]
    r14 = v6030;

    // 0x180cfaf50: add r9, rsi
    r9 = v6926;

    // 0x180cfaf53: sub r8, r9
    r8 = v7280;

    // 0x180cfaf7c: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4548;

    // 0x180cfaf83: mov rsi, r10
    rsi = v7339;

    // 0x180cfaf86: xor rsi, rax
    rsi = v7337;

    // 0x180cfaf8d: mov rcx, rsi
    rcx = v7350;

    // 0x180cfaf94: mov rdx, rsi
    rdx = v7350;

    // 0x180cfaf9b: shr rdx, cl
    rdx = v7365;

    // 0x180cfaf9e: add rdi, r9
    rdi = v7287;

    // 0x180cfafb2: mov r8, r10
    r8 = v7339;

    // 0x180cfafb5: mov r9, r10
    r9 = v7339;

    // 0x180cfafb8: xor r8, rsi
    r8 = v7398;

    // 0x180cfafbf: mov rcx, r8
    rcx = v7411;

    // 0x180cfafc6: mov rax, r8
    rax = v7411;

    // 0x180cfafd7: mov r14, qword ptr [rbp - 0xd8]
    r14 = v5293;

    // 0x180cfafe1: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3474;

    // 0x180cfaff1: sub rsi, rdi
    rsi = v7464;

    // 0x180cfb027: mov r8, r9
    r8 = v7402;

    // 0x180cfb02a: mov r12, r9
    r12 = v7402;

    // 0x180cfb02d: xor r8, rdx
    r8 = v7526;

    // 0x180cfb034: mov rcx, r8
    rcx = v7539;

    // 0x180cfb03b: mov r9, r8
    r9 = v7539;

    // 0x180cfb051: mov r15, rbx
    r15 = v7455;

    // 0x180cfb086: mov r9, r12
    r9 = v7530;

    // 0x180cfb089: xor r9, r8
    r9 = v7629;

    // 0x180cfb090: mov rcx, r9
    rcx = v7640;

    // 0x180cfb097: mov r10, r9
    r10 = v7640;

    // 0x180cfb0a8: mov r11, qword ptr [rbp - 0x88]
    r11 = v6607;

    // 0x180cfb0e9: mov r9, rcx
    r9 = v7759;

    // 0x180cfb0f6: mov r8, r12
    r8 = v7530;

    // 0x180cfb0f9: xor r8, rdx
    r8 = v7768;

    // 0x180cfb100: mov rcx, r8
    rcx = v7779;

    // 0x180cfb107: mov r10, r8
    r10 = v7779;

    // 0x180cfb122: mov rcx, r10
    rcx = v7819;

    // 0x180cfb125: sub rcx, rdi
    rcx = v7837;

    // 0x180cfb128: sub rcx, rsi
    rcx = v7839;

    // 0x180cfb142: mov r8, qword ptr [rbp - 0x38]
    r8 = v6253;

    // 0x180cfb146: xor r8, rdx
    r8 = v7865;

    // 0x180cfb14d: mov rcx, r8
    rcx = v7876;

    // 0x180cfb154: mov r10, r8
    r10 = v7876;

    // 0x180cfb16d: sub r10, rdi
    r10 = v7916;

    // 0x180cfb170: sub r10, rsi
    r10 = v7927;

    // 0x180cfb173: sub r10, rax
    r10 = v7935;

    // 0x180cfb183: add rdi, qword ptr [rbp - 0x130]
    rdi = v3476;

    // 0x180cfb18a: add rdi, rsi
    rdi = v7961;

    // 0x180cfb18d: add rdi, rax
    rdi = v7969;

    // 0x180cfb190: mov r11, qword ptr [rbp - 0x10]
    r11 = v6575;

    // 0x180cfb1a8: add rdi, rcx
    rdi = v8000;

    // 0x180cfb1af: mov rax, qword ptr [rbp - 0xa0]
    rax = v3340;

    // 0x180cfb1b6: or rax, qword ptr [rbp - 0x48]
    rax = v6934;

    // 0x180cfb1ba: or rax, qword ptr [rbp - 0x60]
    rax = v7315;

    // 0x180cfb1be: mov rcx, rax
    rcx = v8036;

    // 0x180cfb1c1: mov r13, rax
    r13 = v8036;

    // 0x180cfb1cb: mov r12, qword ptr [rbp - 0x20]
    r12 = v7474;

    // 0x180cfb1cf: or rcx, r12
    rcx = v8058;

    // 0x180cfb1d2: or rcx, r9
    rcx = v7766;

    // 0x180cfb1d9: mov r15, r9
    r15 = v7766;

    // 0x180cfb1e0: mov rax, qword ptr [rbp - 0x168]
    rax = v3411;

    // 0x180cfb1eb: mov r9, qword ptr [rbp - 0x170]
    r9 = v3390;

    // 0x180cfb1f2: mov rbx, qword ptr [rbp - 0x150]
    rbx = v5220;

    // 0x180cfb1f9: add r9, rbx
    r9 = v8104;

    // 0x180cfb1fc: sub r9, rax
    r9 = v8108;

    // 0x180cfb1ff: add rax, qword ptr [rbp - 0x178]
    rax = v3367;

    // 0x180cfb206: mov rdx, rax
    rdx = v8124;

    // 0x180cfb212: mov rsi, rbx
    rsi = v8106;

    // 0x180cfb22d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4067;

    // 0x180cfb240: mov r10, qword ptr [rbp - 0x140]
    r10 = v5602;

    // 0x180cfb247: mov edi, r10d
    rdi = t105;

    // 0x180cfb24a: shr edi, cl
    rdi = t106;

    // 0x180cfb24c: xor edi, r10d
    rdi = t107;

    // 0x180cfb258: mov r8d, edi
    r8 = t107;

    // 0x180cfb25b: shl r8d, cl
    r8 = t108;

    // 0x180cfb25e: add rax, r9
    rax = v8162;

    // 0x180cfb261: xor r8d, edi
    r8 = t109;

    // 0x180cfb264: sub rdx, rsi
    rdx = v8187;

    // 0x180cfb267: imul rdx, qword ptr [rbp - 0xf0]
    rdx = v8275;

    // 0x180cfb278: mov edi, r8d
    rdi = t109;

    // 0x180cfb27b: shr edi, cl
    rdi = t110;

    // 0x180cfb27d: add rdx, rsi
    rdx = v8283;

    // 0x180cfb280: xor edi, r8d
    rdi = t111;

    // 0x180cfb283: mov esi, edi
    rsi = t111;

    // 0x180cfb285: shr esi, 0x1f
    rsi = t112;

    // 0x180cfb291: shl edi, cl
    rdi = t113;

    // 0x180cfb293: or edi, esi
    rdi = t114;

    // 0x180cfb29f: imul rcx, rdi
    rcx = t115;

    // 0x180cfb2b8: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3489;

    // 0x180cfb2bf: sub rdi, rdx
    rdi = t116;

    // 0x180cfb2c6: sub rcx, rdx
    rcx = t117;

    // 0x180cfb2c9: sub rcx, rdi
    rcx = v8421;

    // 0x180cfb2cc: mov rsi, r10
    rsi = v8211;

    // 0x180cfb2cf: sub rsi, rdx
    rsi = t118;

    // 0x180cfb2d2: sub rsi, rdi
    rsi = v8439;

    // 0x180cfb2d8: sub r8, rdi
    r8 = v8455;

    // 0x180cfb2db: add rdi, rdx
    rdi = v8314;

    // 0x180cfb2e2: sub rsi, rcx
    rsi = v8447;

    // 0x180cfb2e5: sub r8, rcx
    r8 = v8463;

    // 0x180cfb2e8: add rdi, rcx
    rdi = v8471;

    // 0x180cfb2ef: sub r8, rsi
    r8 = v8491;

    // 0x180cfb2f2: add rdi, rsi
    rdi = v8499;

    // 0x180cfb306: add rdi, r8
    rdi = v8519;

    // 0x180cfb309: mov rcx, rbx
    rcx = v8106;

    // 0x180cfb30c: mov r9, qword ptr [rbp - 0x118]
    r9 = v3593;

    // 0x180cfb313: or rcx, r9
    rcx = v8551;

    // 0x180cfb316: lea rdx, [rbx + r9]
    rdx = v8551;

    // 0x180cfb31a: mov rsi, rdx
    rsi = v8560;

    // 0x180cfb320: mov rcx, rbx
    rcx = v8106;

    // 0x180cfb323: mov r12, rbx
    r12 = v8106;

    // 0x180cfb333: and rsi, rbx
    rsi = t119;

    // 0x180cfb336: mov r8, r9
    r8 = v8551;

    // 0x180cfb339: mov r11, r9
    r11 = v8551;

    // 0x180cfb33c: shr r8, 0x23
    r8 = t120;

    // 0x180cfb340: mov r9, r12
    r9 = v8574;

    // 0x180cfb34a: or r12d, r8d
    r12 = t121;

    // 0x180cfb350: adc r9d, r8d
    r9 = t122;

    // 0x180cfb359: sbb r9d, r12d
    r9 = t123;

    // 0x180cfb35c: mov r12, r9
    r12 = v8655;

    // 0x180cfb35f: mov r15, qword ptr [rbp - 0xf8]
    r15 = v2673;

    // 0x180cfb366: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8008;

    // 0x180cfb377: mov r9, qword ptr [rbp - 0x38]
    r9 = v6253;

    // 0x180cfb37b: mov r8, r9
    r8 = v8682;

    // 0x180cfb37e: xor r8, rsi
    r8 = v8680;

    // 0x180cfb385: mov rcx, r8
    rcx = v8693;

    // 0x180cfb38c: mov r13, r8
    r13 = v8693;

    // 0x180cfb3af: mov r8, r9
    r8 = v8682;

    // 0x180cfb3b2: xor r8, rax
    r8 = v8755;

    // 0x180cfb3b9: mov rcx, r8
    rcx = v8766;

    // 0x180cfb3c0: mov r14, r8
    r14 = v8766;

    // 0x180cfb3df: mov r8d, r10d
    r8 = t124;

    // 0x180cfb3e2: shr r8d, cl
    r8 = t125;

    // 0x180cfb3e5: shl r12, 0x23
    r12 = t126;

    // 0x180cfb3e9: or r12, rdx
    r12 = v8843;

    // 0x180cfb3ec: xor r8d, r10d
    r8 = t127;

    // 0x180cfb3ef: mov r9, qword ptr [rbp - 0x98]
    r9 = v4067;

    // 0x180cfb3f6: and r9, r11
    r9 = t128;

    // 0x180cfb401: mov r11d, r8d
    r11 = t127;

    // 0x180cfb404: shl r11d, cl
    r11 = t129;

    // 0x180cfb407: sub r9, r12
    r9 = t130;

    // 0x180cfb40a: imul r9, qword ptr [rbp - 0xf0]
    r9 = v8901;

    // 0x180cfb412: xor r11d, r8d
    r11 = t131;

    // 0x180cfb41c: mov r8d, r11d
    r8 = t131;

    // 0x180cfb421: shr r8d, cl
    r8 = t132;

    // 0x180cfb424: xor r8d, r11d
    r8 = t133;

    // 0x180cfb429: rol r8d, cl
    r8 = t134;

    // 0x180cfb42c: add r9, r12
    r9 = t135;

    // 0x180cfb42f: mov rax, qword ptr [rbp - 0xe8]
    rax = v5203;

    // 0x180cfb436: lea rcx, [r8 + rax]
    rcx = t136;

    // 0x180cfb43a: and r8d, eax
    r8 = t137;

    // 0x180cfb43d: mov r10, rax
    r10 = v8973;

    // 0x180cfb440: add r8, r8
    r8 = t138;

    // 0x180cfb443: mov rax, rcx
    rax = v8975;

    // 0x180cfb446: sub rax, r8
    rax = t139;

    // 0x180cfb449: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3502;

    // 0x180cfb450: sub rdx, r9
    rdx = t140;

    // 0x180cfb453: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8067;

    // 0x180cfb45b: mov rdi, rdx
    rdi = v9017;

    // 0x180cfb463: seta dl
    rdx = t141;

    // 0x180cfb469: sbb edx, 0
    rdx = t142;

    // 0x180cfb476: and rax, rcx
    rax = t143;

    // 0x180cfb479: shl rdx, 0x24
    rdx = t144;

    // 0x180cfb47d: sub rax, r9
    rax = t145;

    // 0x180cfb480: add rax, rdx
    rax = t146;

    // 0x180cfb483: sub rax, rdi
    rax = v9081;

    // 0x180cfb486: lea rcx, [rdi + r9]
    rcx = v8965;

    // 0x180cfb48a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7987;

    // 0x180cfb492: add rax, rcx
    rax = v9097;

    // 0x180cfb49c: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3515;

    // 0x180cfb4a3: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3528;

    // 0x180cfb4aa: sub rdx, rcx
    rdx = t147;

    // 0x180cfb4ad: mov rax, rsi
    rax = v9015;

    // 0x180cfb4b0: or rax, rdi
    rax = v9099;

    // 0x180cfb4b7: add rdx, rcx
    rdx = v9124;

    // 0x180cfb4c1: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2792;

    // 0x180cfb4c8: mov rdx, qword ptr [rbp - 0x158]
    rdx = v6219;

    // 0x180cfb4cf: sub rdx, rcx
    rdx = t148;

    // 0x180cfb4d6: add rdx, rcx
    rdx = v9168;

    // 0x180cfb4e0: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3541;

    // 0x180cfb4e7: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4548;

    // 0x180cfb4ee: sub rcx, rdx
    rcx = v9203;

    // 0x180cfb4f5: add rcx, rdx
    rcx = v9205;

    // 0x180cfb4ff: mov rax, qword ptr [rbp - 0x28]
    rax = v7766;

    // 0x180cfb503: or rax, rdi
    rax = v9099;

    // 0x180cfb510: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3554;

    // 0x180cfb517: imul rcx, rdx
    rcx = t149;

    // 0x180cfb51f: add rcx, rdx
    rcx = v9249;

    // 0x180cfb529: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v3580;

    // 0x180cfb530: mov rbx, qword ptr [rbp - 0x188]
    rbx = v3843;

    // 0x180cfb537: sub r8, rbx
    r8 = v9278;

    // 0x180cfb53a: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v3567;

    // 0x180cfb541: mov r10, qword ptr [rbp - 0x180]
    r10 = v3866;

    // 0x180cfb548: sbb rdi, r10
    rdi = v9290;

    // 0x180cfb54b: mov rax, qword ptr [rbp - 0x30]
    rax = v3474;

    // 0x180cfb572: mov r12, qword ptr [rbp - 0x1d0]
    r12 = v3105;

    // 0x180cfb58b: mov r11, qword ptr [rbp - 0x148]
    r11 = v6990;

    // 0x180cfb5a7: mov rsi, rax
    rsi = v9394;

    // 0x180cfb5bb: mov rax, qword ptr [rbp - 0x48]
    rax = v6934;

    // 0x180cfb5bf: or rax, r12
    rax = v9342;

    // 0x180cfb5c2: or rax, r11
    rax = v9376;

    // 0x180cfb5c5: or rax, rcx
    rax = v9416;

    // 0x180cfb5c8: or rax, rsi
    rax = v9401;

    // 0x180cfb5cb: mov rcx, rdi
    rcx = v9294;

    // 0x180cfb5d5: add rdx, rcx
    rdx = v9466;

    // 0x180cfb5d8: add rax, rbx
    rax = v9280;

    // 0x180cfb5ec: mov rax, qword ptr [rbp - 0x90]
    rax = v2794;

    // 0x180cfb5f3: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4437;

    // 0x180cfb5f7: sub rax, rcx
    rax = v9521;

    // 0x180cfb5fa: mov rdx, qword ptr [rbp - 0x138]
    rdx = v8036;

    // 0x180cfb605: sub rax, rdx
    rax = v9525;

    // 0x180cfb608: mov rsi, rdx
    rsi = v9535;

    // 0x180cfb60b: mov rdx, rax
    rdx = v9539;

    // 0x180cfb618: add rax, rdx
    rax = v9551;

    // 0x180cfb61b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6253;

    // 0x180cfb61f: sub rdi, rcx
    rdi = v9561;

    // 0x180cfb626: sub rdi, rsi
    rdi = v9563;

    // 0x180cfb62e: add rdx, rax
    rdx = v9581;

    // 0x180cfb631: sub rdi, rax
    rdi = v9573;

    // 0x180cfb644: mov rax, qword ptr [rbp - 0x28]
    rax = v7766;

    // 0x180cfb64c: add r8, rdi
    r8 = v9610;

    // 0x180cfb64f: add rdx, rax
    rdx = v9619;

    // 0x180cfb652: sub r8, rax
    r8 = v9623;

    // 0x180cfb662: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7987;

    // 0x180cfb66a: add rdi, rdx
    rdi = v9631;

    // 0x180cfb66d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3593;

    // 0x180cfb674: sub rcx, r9
    rcx = t150;

    // 0x180cfb67c: mov rax, qword ptr [rbp - 0x18]
    rax = v8388;

    // 0x180cfb680: sub rax, r9
    rax = t151;

    // 0x180cfb683: lea rdx, [rcx + r9]
    rdx = v8965;

    // 0x180cfb687: sub rax, rcx
    rax = v9687;

    // 0x180cfb694: add rax, rcx
    rax = t152;

    // 0x180cfb69b: add rax, rdx
    rax = v9695;

    // 0x180cfb6a2: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v3619;

    // 0x180cfb6a9: mov rbx, qword ptr [rbp - 0x1b8]
    rbx = v4094;

    // 0x180cfb6b0: sub rcx, rbx
    rcx = v9738;

    // 0x180cfb6b3: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v3606;

    // 0x180cfb6ba: mov rax, qword ptr [rbp - 0x128]
    rax = v4128;

    // 0x180cfb6c1: sbb rdx, rax
    rdx = v9750;

    // 0x180cfb6c4: mov r14, r12
    r14 = v9342;

    // 0x180cfb6c7: mov r8, r12
    r8 = v9342;

    // 0x180cfb6ce: mov r12, rdx
    r12 = v9754;

    // 0x180cfb6d5: mov rdx, r14
    rdx = v9772;

    // 0x180cfb6d8: add rdx, rbx
    rdx = v9740;

    // 0x180cfb6db: mov rsi, r8
    rsi = v9766;

    // 0x180cfb6e1: mov r10, r14
    r10 = v9772;

    // 0x180cfb6ed: sbb r15, r8
    r15 = v9806;

    // 0x180cfb6f0: mov r13, qword ptr [rbp - 0x1c0]
    r13 = v4098;

    // 0x180cfb6f7: sub r13, r14
    r13 = v9816;

    // 0x180cfb6fa: mov rax, qword ptr [rbp - 0x1c8]
    rax = v4141;

    // 0x180cfb701: sbb rax, r8
    rax = v9826;

    // 0x180cfb704: mov r9, qword ptr [rbp - 0x48]
    r9 = v6934;

    // 0x180cfb710: add rdx, r13
    rdx = v9842;

    // 0x180cfb716: or r11, qword ptr [rbp - 0x40]
    r11 = v9394;

    // 0x180cfb71a: sub r10, r13
    r10 = v9798;

    // 0x180cfb71d: sbb r15, rax
    r15 = v9808;

    // 0x180cfb720: add r10, rcx
    r10 = v9742;

    // 0x180cfb72e: add rdx, r10
    rdx = v9905;

    // 0x180cfb734: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x180cfb743: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6635;

    // 0x180cfb747: sub rcx, rbx
    rcx = v9938;

    // 0x180cfb74a: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6656;

    // 0x180cfb74e: sbb rdi, qword ptr [rbp - 0x128]
    rdi = v9948;

    // 0x180cfb755: mov r11, qword ptr [rbp - 0x18]
    r11 = v9719;

    // 0x180cfb761: sub rcx, r14
    rcx = v9940;

    // 0x180cfb764: sbb rdi, r8
    rdi = v9950;

    // 0x180cfb767: sub rcx, r13
    rcx = v9971;

    // 0x180cfb76a: sbb rdi, rax
    rdi = v9979;

    // 0x180cfb76d: sub rcx, r10
    rcx = v9987;

    // 0x180cfb770: sbb rdi, r15
    rdi = v9995;

    // 0x180cfb773: mov rax, qword ptr [rbp - 0x30]
    rax = v9416;

    // 0x180cfb77f: add rcx, rdx
    rcx = v9909;

    // 0x180cfb79f: mov rcx, qword ptr [rbp - 0x160]
    rcx = v6830;

    // 0x180cfb7ad: add rax, rcx
    rax = v10069;

    // 0x180cfb7bd: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7474;

    // 0x180cfb7c5: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7819;

    // 0x180cfb7cf: sub rsi, rcx
    rsi = v10109;

    // 0x180cfb7e6: add rax, rcx
    rax = v10135;

    // 0x180cfb7f6: mov r8, qword ptr [rbp - 0x28]
    r8 = v7766;

    // 0x180cfb7fe: add rcx, rdx
    rcx = v10153;

    // 0x180cfb825: add rax, rcx
    rax = v10192;

    // 0x180cfb82c: sub rcx, rax
    rcx = v10188;

    // 0x180cfb839: add rdx, rcx
    rdx = v10214;

    // 0x180cfb841: sub rcx, rdx
    rcx = v10206;

    // 0x180cfb84e: add rsi, rcx
    rsi = v10236;

    // 0x180cfb85c: sub rcx, rsi
    rcx = v10228;

    // 0x180cfb869: add rdi, rcx
    rdi = v10266;

    // 0x180cfb870: sub rcx, rdi
    rcx = v10258;

    // 0x180cfb87d: add r8, rcx
    r8 = v10288;

    // 0x180cfb885: add rax, qword ptr [rbp - 0x1e8]
    rax = v3436;

    // 0x180cfb88c: add rax, rdx
    rax = v10302;

    // 0x180cfb88f: add rax, rsi
    rax = v10310;

    // 0x180cfb892: add rax, rdi
    rax = v10318;

    // 0x180cfb895: add rax, r8
    rax = v10326;

    // 0x180cfb8b0: pop rbp
    rbp = v2057;

    // 0x1803b5cc8: mov rsp, r12
    rsp = v9925;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8259;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8541;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9105;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9149;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9184;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9219;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9259;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9663;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9958;

    // 0x180011a82: mov r14, rcx
    r14 = v10400;

    // 0x180011a85: mov rbx, qword ptr [rsp + 0xb0]
    rbx = v7121;

    // 0x180011ab5: mov r10, r9
    r10 = v10414;

    // 0x180011ab8: imul r10, rsi
    r10 = t153;

    // 0x180011abc: mov r12, r10
    r12 = v10582;

    // 0x180011abf: shr r12, 0x20
    r12 = t154;

    // 0x180011ac3: mov rcx, r10
    rcx = v10582;

    // 0x180011ac6: shr rcx, 0x3c
    rcx = t155;

    // 0x180011aca: shr r12, cl
    r12 = t156;

    // 0x180011ad7: xor r12, r10
    r12 = t157;

    // 0x180011ada: imul r12, rsi
    r12 = t158;

    // 0x180011ae3: xor r12, r9
    r12 = t159;

    // 0x180011aea: or r14, rdx
    r14 = t160;

    // 0x180011af5: mov rcx, rbp
    rcx = v10658;

    // 0x180011af8: sub rcx, r13
    rcx = v10660;

    // 0x180011c81: imul rdi, r12
    rdi = t161;

    // 0x180011c85: xor rdi, r11
    rdi = t162;

    // 0x180011c88: mov rsi, r8
    rsi = v10392;

    // 0x180011c98: lea rdx, [rsi + r13*2]
    rdx = v10725;

    // 0x180011c9c: imul r12d, r15d
    r12 = t163;

    // 0x180011ca0: xor eax, r12d
    rax = t164;

    // 0x180011ca3: mov ecx, eax
    rcx = t164;

    // 0x180011ca8: mov rcx, rdx
    rcx = v10736;

    // 0x180011cab: mov rdx, r14
    rdx = v10649;

    // 0x180011cae: mov r8, rbx
    r8 = v10753;

    // 0x180291f30: mov rax, rcx
    rax = v10760;

    // 0x180011cb6: mov rax, qword ptr [rsp + 0x28]
    rax = v10670;

    // 0x180011cc1: mov rsi, qword ptr [rsp + 0x30]
    rsi = v10392;

    // 0x180011d5b: mov rax, rsi
    rax = v10812;

    // 0x180011d62: pop rbx
    rbx = v10420;

    // 0x180011d63: pop rbp
    rbp = v10442;

    // 0x180011d64: pop rdi
    rdi = v10386;

    // 0x180011d65: pop rsi
    rsi = v10428;

    // 0x180011d66: pop r12
    r12 = v10422;

    // 0x180011d68: pop r13
    r13 = v10432;

    // 0x180011d6a: pop r14
    r14 = v10412;

    // 0x180011d6c: pop r15
    r15 = v10408;

    // 0x180390143: pop rax
    rax = v10815;

    // 0x18039025e: pop rbx
    rbx = v10825;

    // 0x18039025f: pop rax
    rax = v10914;

    // 0x1803901b4: pop rax
    rax = v11041;

    // 0x180f24d0f: mov rax, qword ptr [r12]
    rax = v11468;

    // 0x18074a73f: mov rbp, rsp
    rbp = v11561;

    // 0x18074a749: mov rbx, qword ptr [r12 + 0xb8]
    rbx = v10843;

    // 0x18074a751: mov r8, qword ptr [r12 + 0xc0]
    r8 = v11189;

    // 0x18074a759: mov r14, qword ptr [r12 + 0x198]
    r14 = v11522;

    // 0x18074a792: mov rax, rdi
    rax = v11629;

    // 0x18074a7a7: mov rcx, rdx
    rcx = v11657;

    // 0x18074a7ba: imul rdi, rax
    rdi = v11677;

    // 0x18074a7e8: mov r9, rbx
    r9 = v11583;

    // 0x18074a7eb: xor r9, r8
    r9 = t165;

    // 0x18074a7ee: imul r9, r8
    r9 = t166;

    // 0x18074a7f2: mov rcx, r9
    rcx = v11735;

    // 0x18074a7f5: shr rcx, 0x3c
    rcx = t167;

    // 0x18074a7f9: mov rax, r9
    rax = v11735;

    // 0x18074a7fc: shr rax, 0x20
    rax = t168;

    // 0x18074a800: shr rax, cl
    rax = t169;

    // 0x18074a80d: mov r11, rbx
    r11 = v11583;

    // 0x18074a810: mov r13, rbx
    r13 = v11583;

    // 0x18074a813: xor r11, r10
    r11 = t170;

    // 0x18074a816: imul r11, r10
    r11 = t171;

    // 0x18074a81a: mov rcx, r11
    rcx = v11777;

    // 0x18074a81d: shr rcx, 0x3c
    rcx = t172;

    // 0x18074a821: mov rbx, r11
    rbx = v11777;

    // 0x18074a824: shr rbx, 0x20
    rbx = t173;

    // 0x18074a828: shr rbx, cl
    rbx = t174;

    // 0x18074a82b: xor rax, r9
    rax = t175;

    // 0x18074a82e: imul rax, r8
    rax = t176;

    // 0x18074a832: xor rbx, r11
    rbx = t177;

    // 0x18074a835: imul rbx, r10
    rbx = t178;

    // 0x18074a839: xor rbx, rax
    rbx = t179;

    // 0x18074a846: xor r8, rbx
    r8 = t180;

    // 0x18074a857: mov r10, r13
    r10 = v11768;

    // 0x18074a85a: xor r10, r9
    r10 = t181;

    // 0x18074a85d: imul r10, r9
    r10 = t182;

    // 0x18074a861: mov rcx, r10
    rcx = v11866;

    // 0x18074a864: shr rcx, 0x3c
    rcx = t183;

    // 0x18074a868: mov r11, r10
    r11 = v11866;

    // 0x18074a86b: shr r11, 0x20
    r11 = t184;

    // 0x18074a86f: shr r11, cl
    r11 = t185;

    // 0x18074a872: xor r11, r10
    r11 = t186;

    // 0x18074a875: imul r11, r9
    r11 = t187;

    // 0x18074a879: xor r11, rax
    r11 = t188;

    // 0x18074a88a: xor rcx, r11
    rcx = t189;

    // 0x18074a88f: or rcx, r8
    rcx = t190;

    // 0x18074a892: sete bl
    rbx = t191;

    // 0x18074a89f: mov r9, r13
    r9 = v11768;

    // 0x18074a8a2: xor r9, r8
    r9 = t192;

    // 0x18074a8a5: imul r9, r8
    r9 = t193;

    // 0x18074a8a9: mov rcx, r9
    rcx = v11960;

    // 0x18074a8ac: shr rcx, 0x3c
    rcx = t194;

    // 0x18074a8b0: mov r10, r9
    r10 = v11960;

    // 0x18074a8b3: shr r10, 0x20
    r10 = t195;

    // 0x18074a8b7: shr r10, cl
    r10 = t196;

    // 0x18074a8ba: xor r10, r9
    r10 = t197;

    // 0x18074a8bd: imul r10, r8
    r10 = t198;

    // 0x18074a8c1: xor r10, rax
    r10 = t199;

    // 0x18074a8d1: mov rcx, qword ptr [r12]
    rcx = v11501;

    // 0x18074a8e1: sete al
    rax = t200;

    // 0x18074a8e4: and eax, ebx
    rax = t201;

    // 0x18074a8f7: imul rcx, rax
    rcx = t202;

    // 0x18074a8fb: add rcx, qword ptr [r12 + 0x50]
    rcx = t203;

    // 0x18074a907: mov rcx, qword ptr [r12 + 0x38]
    rcx = v10764;

    // 0x18074a910: mov rcx, qword ptr [r12 + 0x78]
    rcx = v10760;

    // 0x18074a919: mov rcx, qword ptr [r12 + 0x80]
    rcx = v10762;

    // 0x18074a928: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v10794;

    // 0x18074a937: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v11038;

    // 0x18074a946: mov r15, qword ptr [r12 + 0x120]
    r15 = v10834;

    // 0x18074a94e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v11202;

    // 0x18074a95d: mov rcx, qword ptr [r12 + 0x178]
    rcx = v10828;

    // 0x18074a984: mov rax, r14
    rax = v11587;

    // 0x18074a98a: mov rsi, rdx
    rsi = v11657;

    // 0x18074a99d: mov r14, qword ptr [rbp - 0x20]
    r14 = v11629;

    // 0x18074a9a1: imul rdi, r14
    rdi = v12207;

    // 0x18074a9a5: mov r8, qword ptr [rbp - 0x18]
    r8 = v11585;

    // 0x18074a9e4: mov rdi, rax
    rdi = v12186;

    // 0x18074a9f7: imul rsi, r14
    rsi = v12292;

    // 0x18074aa23: mov rdx, rdi
    rdx = v12280;

    // 0x18074aa46: imul rsi, r14
    rsi = v12372;

    // 0x18074aa79: mov rax, r10
    rax = v12426;

    // 0x18074aa96: mov r9, r14
    r9 = v12402;

    // 0x18074aa99: xor r9, r8
    r9 = v12454;

    // 0x18074aaa0: mov rcx, r9
    rcx = v12465;

    // 0x18074aaa7: mov rax, r9
    rax = v12465;

    // 0x18074aabe: mov rbx, r14
    rbx = v12402;

    // 0x18074aac1: xor rbx, r11
    rbx = v12501;

    // 0x18074aac8: mov rcx, rbx
    rcx = v12512;

    // 0x18074aacf: mov r9, rbx
    r9 = v12512;

    // 0x18074aaf1: mov r11, r14
    r11 = v12402;

    // 0x18074aaf4: xor r11, r8
    r11 = v12563;

    // 0x18074aafb: mov rcx, r11
    rcx = v12574;

    // 0x18074ab02: mov rbx, r11
    rbx = v12574;

    // 0x18074ab3d: mov r11, r14
    r11 = v12402;

    // 0x18074ab40: xor r11, r9
    r11 = v12646;

    // 0x18074ab47: mov rcx, r11
    rcx = v12657;

    // 0x18074ab4e: mov rbx, r11
    rbx = v12657;

    // 0x18074ab76: mov rcx, r14
    rcx = v12402;

    // 0x18074ab7d: mov r8, r14
    r8 = v12402;

    // 0x18074ab9d: sub r9, r14
    r9 = v12763;

    // 0x18074abbd: mov r9, r14
    r9 = v12402;

    // 0x18074ac23: mov rsi, r15
    rsi = v12143;

    // 0x18074ac2a: add r14, r10
    r14 = v12938;

    // 0x18074ac31: mov r10, r15
    r10 = v12143;

    // 0x18074ac49: mov r12, r15
    r12 = v12143;

    // 0x18074ac4c: xor r12, r13
    r12 = v12976;

    // 0x18074ac53: mov rcx, r12
    rcx = v12998;

    // 0x18074ac5a: mov rdx, r12
    rdx = v12998;

    // 0x18074ac7e: mov r13, rsi
    r13 = v12946;

    // 0x18074ac81: xor r13, r12
    r13 = v13054;

    // 0x18074ac88: mov rcx, r13
    rcx = v13065;

    // 0x18074ac8f: mov r14, r13
    r14 = v13065;

    // 0x18074acad: mov rax, rsi
    rax = v12946;

    // 0x18074acb7: xor rax, r12
    rax = v13112;

    // 0x18074acbe: mov rcx, rax
    rcx = v13134;

    // 0x18074acc5: mov r13, rax
    r13 = v13134;

    // 0x18074ad00: xor rsi, rax
    rsi = v13206;

    // 0x18074ad07: mov rcx, rsi
    rcx = v13215;

    // 0x18074ad0e: mov r13, rsi
    r13 = v13215;

    // 0x18074ad43: imul rdi, rcx
    rdi = v12446;

    // 0x18074ad62: imul r11, rax
    r11 = v12900;

    // 0x18074ad66: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12406;

    // 0x18074ad8c: add rcx, rax
    rcx = v13414;

    // 0x18074ada4: mov rax, rsi
    rax = v13436;

    // 0x18074adbe: add rcx, rsi
    rcx = v13460;

    // 0x18074adc4: mov rdx, rsi
    rdx = v13436;

    // 0x18074add8: mov rdi, rdx
    rdi = v13509;

    // 0x18074ade9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v12402;

    // 0x18074adf0: mov rcx, r13
    rcx = v13533;

    // 0x18074ae04: mov rdx, r10
    rdx = v13551;

    // 0x18074ae07: mov r8, rcx
    r8 = v13542;

    // 0x18074ae0e: sub r10, rcx
    r10 = v13551;

    // 0x18074ae11: sub r10, rcx
    r10 = v13573;

    // 0x18074ae1c: mov r14, rcx
    r14 = v13591;

    // 0x18074ae23: mov r11, r14
    r11 = v13600;

    // 0x18074ae26: sub r14, rcx
    r14 = v13600;

    // 0x18074ae29: sub r14, rcx
    r14 = v13609;

    // 0x18074ae3a: sub rdx, r8
    rdx = v13558;

    // 0x18074ae3d: sub r11, rcx
    r11 = v13607;

    // 0x18074ae40: mov r12, rdx
    r12 = v13646;

    // 0x18074ae47: mov r9, rsi
    r9 = v13531;

    // 0x18074ae55: mov rax, r10
    rax = v13581;

    // 0x18074ae5c: mov rdi, r11
    rdi = v13654;

    // 0x18074ae67: add r10, r14
    r10 = v13617;

    // 0x18074ae74: mov rbx, r10
    rbx = v13712;

    // 0x18074ae8b: mov r14, r11
    r14 = v13654;

    // 0x18074ae92: add r14, r10
    r14 = v13712;

    // 0x18074ae95: add r11, rdx
    r11 = v13646;

    // 0x18074ae98: add r11, r8
    r11 = v13731;

    // 0x18074ae9b: add r11, r12
    r11 = v13664;

    // 0x18074ae9e: add rdi, rax
    rdi = v13689;

    // 0x18074aea1: add rdi, r11
    rdi = v13785;

    // 0x18074aea4: mov rdx, rsi
    rdx = v13531;

    // 0x18074aeb1: sub rdi, rdx
    rdi = v13801;

    // 0x18074aeb8: sub rdi, rax
    rdi = v13825;

    // 0x18074aed5: or rdi, r14
    rdi = v13845;

    // 0x18074aee5: mov rax, rdi
    rax = v13877;

    // 0x18074aef1: lea rsi, [rdi + r14]
    rsi = v13902;

    // 0x18074af0c: mov r13, qword ptr [rbp - 0x28]
    r13 = v13542;

    // 0x18074af14: or r13, rcx
    r13 = v13945;

    // 0x18074af47: add rdx, r13
    rdx = v13969;

    // 0x18074af89: mov r10, rdi
    r10 = v13877;

    // 0x18074af8c: xor r10, rsi
    r10 = v14168;

    // 0x18074af93: mov rcx, r10
    rcx = v14179;

    // 0x18074af9a: mov r9, r10
    r9 = v14179;

    // 0x18074afae: mov rbx, rdi
    rbx = v13877;

    // 0x18074afb1: xor rbx, r11
    rbx = v14208;

    // 0x18074afb8: mov rcx, rbx
    rcx = v14219;

    // 0x18074afbf: mov r8, rbx
    r8 = v14219;

    // 0x18074aff1: mov r10, rdi
    r10 = v13877;

    // 0x18074aff4: xor r10, r9
    r10 = v14286;

    // 0x18074affb: mov rcx, r10
    rcx = v14297;

    // 0x18074b002: mov r11, r10
    r11 = v14297;

    // 0x18074b030: xor rdi, rsi
    rdi = v14360;

    // 0x18074b037: mov rcx, rdi
    rcx = v14369;

    // 0x18074b03e: mov r10, rdi
    r10 = v14369;

    // 0x18074b073: mov rax, qword ptr [rbp - 0x10]
    rax = v13299;

    // 0x18074b07d: imul rdi, qword ptr [rbp - 0x60]
    rdi = v13627;

    // 0x18074b088: mov rax, qword ptr [rbp - 0x88]
    rax = v13436;

    // 0x18074b09d: mov rcx, rax
    rcx = v14481;

    // 0x18074b0a0: mov r9, rax
    r9 = v14481;

    // 0x18074b0a9: mov rax, rcx
    rax = v14505;

    // 0x18074b0d2: mov rsi, r9
    rsi = v14503;

    // 0x18074b107: mov r12, qword ptr [rbp - 0x90]
    r12 = v12344;

    // 0x18074b11e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v12946;

    // 0x18074b129: sub r14, rax
    r14 = v13902;

    // 0x18074b133: mov rsi, r13
    rsi = v14665;

    // 0x18074b13e: add r13, rsi
    r13 = v14665;

    // 0x18074b15c: mov rbx, rax
    rbx = v14685;

    // 0x18074b15f: xor rbx, r9
    rbx = v14752;

    // 0x18074b166: mov rcx, rbx
    rcx = v14763;

    // 0x18074b16d: mov r10, rbx
    r10 = v14763;

    // 0x18074b18b: mov r9, rax
    r9 = v14685;

    // 0x18074b18e: xor r9, r8
    r9 = v14810;

    // 0x18074b195: mov rcx, r9
    rcx = v14821;

    // 0x18074b19c: mov rbx, r9
    rbx = v14821;

    // 0x18074b1c7: mov r8, rax
    r8 = v14685;

    // 0x18074b1ca: xor r8, r9
    r8 = v14877;

    // 0x18074b1d1: mov rcx, r8
    rcx = v14888;

    // 0x18074b1d8: mov rbx, r8
    rbx = v14888;

    // 0x18074b203: xor rax, r8
    rax = v14944;

    // 0x18074b20a: mov rcx, rax
    rcx = v14953;

    // 0x18074b211: mov rbx, rax
    rbx = v14953;

    // 0x18074b23f: mov r8, qword ptr [rbp - 0x58]
    r8 = v13509;

    // 0x18074b263: imul r15, rcx
    r15 = v15018;

    // 0x18074b267: add r15, rdx
    r15 = v15084;

    // 0x18074b27f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11768;

    // 0x18074b283: xor rdx, rax
    rdx = t204;

    // 0x18074b286: imul rdx, rax
    rdx = t205;

    // 0x18074b28a: mov rcx, rdx
    rcx = v15128;

    // 0x18074b28d: shr rcx, 0x3c
    rcx = t206;

    // 0x18074b291: mov rsi, rdx
    rsi = v15128;

    // 0x18074b294: shr rsi, 0x20
    rsi = t207;

    // 0x18074b298: shr rsi, cl
    rsi = t208;

    // 0x18074b29b: xor rsi, rdx
    rsi = t209;

    // 0x18074b29e: imul rsi, rax
    rsi = t210;

    // 0x18074b2a2: xor rsi, qword ptr [rbp - 0x38]
    rsi = t211;

    // 0x18074b2b0: add rdx, rsi
    rdx = t212;

    // 0x18074b2b3: mov rax, qword ptr [rbp - 0x98]
    rax = v12035;

    // 0x18074b2ba: imul rdx, rax
    rdx = t213;

    // 0x18074b2c8: sub rdi, rdx
    rdi = t214;

    // 0x18074b2d5: mov r11, qword ptr [rbp - 0x50]
    r11 = v12402;

    // 0x18074b2d9: mov r8, r11
    r8 = v15203;

    // 0x18074b2dc: xor r8, rsi
    r8 = v15201;

    // 0x18074b2e3: mov rcx, r8
    rcx = v15214;

    // 0x18074b2ea: mov rax, r8
    rax = v15214;

    // 0x18074b2f4: imul rdi, qword ptr [rbp - 0x10]
    rdi = v15193;

    // 0x18074b2f9: add rdi, rdx
    rdi = t215;

    // 0x18074b30d: mov r8, r11
    r8 = v15203;

    // 0x18074b310: xor r8, rsi
    r8 = v15266;

    // 0x18074b317: mov rcx, r8
    rcx = v15277;

    // 0x18074b31e: mov rdx, r8
    rdx = v15277;

    // 0x18074b33c: mov r8, r11
    r8 = v15203;

    // 0x18074b33f: xor r8, rsi
    r8 = v15324;

    // 0x18074b346: mov rcx, r8
    rcx = v15335;

    // 0x18074b34d: mov r10, r8
    r10 = v15335;

    // 0x18074b37b: mov r9, qword ptr [rbp - 0x20]
    r9 = v11629;

    // 0x18074b393: mov rdx, rsi
    rdx = v15415;

    // 0x18074b396: sub rdx, rdi
    rdx = t216;

    // 0x18074b3a1: imul rdx, r8
    rdx = v15419;

    // 0x18074b3bd: mov rbx, r11
    rbx = v15203;

    // 0x18074b3c0: xor rbx, r8
    rbx = v15464;

    // 0x18074b3c7: mov rcx, rbx
    rcx = v15475;

    // 0x18074b3ce: mov r14, rbx
    r14 = v15475;

    // 0x18074b3fe: mov r12, rcx
    r12 = v15556;

    // 0x18074b40b: xor r11, r8
    r11 = v15560;

    // 0x18074b412: mov rcx, r11
    rcx = v15569;

    // 0x18074b419: mov r14, r11
    r14 = v15569;

    // 0x18074b43f: mov rcx, r14
    rcx = v15629;

    // 0x18074b442: sub rcx, rdi
    rcx = t217;

    // 0x18074b445: sub rcx, rdx
    rcx = t218;

    // 0x18074b452: add rax, rcx
    rax = t219;

    // 0x18074b458: mov r10, qword ptr [rbp - 0x30]
    r10 = v13353;

    // 0x18074b46b: lea rcx, [rdi + rdx]
    rcx = t220;

    // 0x18074b46f: add rcx, rax
    rcx = v15708;

    // 0x18074b472: sub rsi, rcx
    rsi = t221;

    // 0x18074b475: imul rsi, r8
    rsi = v15718;

    // 0x18074b479: add rcx, rsi
    rcx = t222;

    // 0x18074b486: sub r8, rcx
    r8 = t223;

    // 0x18074b489: add rdi, qword ptr [rbp - 0xc0]
    rdi = t224;

    // 0x18074b490: add rdi, rdx
    rdi = t225;

    // 0x18074b493: add rdi, rax
    rdi = v15756;

    // 0x18074b496: add rdi, rsi
    rdi = t226;

    // 0x18074b4a3: add rax, rdi
    rax = t227;

    // 0x18074b4ae: imul r8, rcx
    r8 = v15740;

    // 0x18074b4b2: add rax, r8
    rax = t228;

    // 0x18074b4b9: mov r14, qword ptr [rbp - 0x88]
    r14 = v13436;

    // 0x18074b4c8: mov rdx, rcx
    rdx = v15828;

    // 0x18074b4cb: or rdx, rax
    rdx = v15830;

    // 0x18074b4d1: lea rsi, [rcx + rax]
    rsi = v15830;

    // 0x18074b4de: lea r10, [rcx + rdx]
    r10 = v15841;

    // 0x18074b4ef: mov rcx, qword ptr [rbp - 0x70]
    rcx = v15096;

    // 0x18074b508: or r10, rdi
    r10 = v15898;

    // 0x18074b50e: mov rdx, rcx
    rdx = v15921;

    // 0x18074b511: or rdx, rax
    rdx = v15830;

    // 0x18074b517: lea rsi, [rcx + rdx]
    rsi = v15932;

    // 0x18074b522: add rcx, rax
    rcx = v15830;

    // 0x18074b53a: or rsi, rdx
    rsi = v15991;

    // 0x18074b53d: sub rsi, r10
    rsi = v16005;

    // 0x18074b548: or rax, qword ptr [rbp - 0x98]
    rax = v12035;

    // 0x18074b55b: mov rbx, qword ptr [rbp - 0x80]
    rbx = v12078;

    // 0x18074b55f: sub rbx, r12
    rbx = v16055;

    // 0x18074b562: mov r13, rbx
    r13 = v16057;

    // 0x18074b56a: mov rdx, r8
    rdx = v15896;

    // 0x18074b580: mov r9, rdx
    r9 = v16071;

    // 0x18074b598: mov r15, r9
    r15 = v16088;

    // 0x18074b5b4: mov r9, rdx
    r9 = v16186;

    // 0x18074b5bb: or rdi, r9
    rdi = v16196;

    // 0x18074b5f7: sub rdi, r12
    rdi = v16298;

    // 0x18074b5fa: add rdi, rax
    rdi = v16289;

    // 0x18074b5fd: sub rdi, r13
    rdi = v16313;

    // 0x18074b605: sub rbx, r13
    rbx = v16057;

    // 0x18074b608: sub rbx, rdi
    rbx = v16333;

    // 0x18074b60b: mov r8, rbx
    r8 = v16341;

    // 0x18074b649: mov r15, r11
    r15 = v16442;

    // 0x18074b650: or rax, r15
    rax = v16452;

    // 0x18074b653: mov rdx, qword ptr [rbp - 0x78]
    rdx = v14505;

    // 0x18074b68b: sub rax, r12
    rax = v16538;

    // 0x18074b695: add rax, rcx
    rax = v16555;

    // 0x18074b698: sub rax, r13
    rax = v16562;

    // 0x18074b69b: add r13, r10
    r13 = v15914;

    // 0x18074b69e: add r13, rsi
    r13 = v16049;

    // 0x18074b6a1: sub rax, r8
    rax = v16570;

    // 0x18074b6a4: sub rax, rdi
    rax = v16594;

    // 0x18074b6a7: add r13, rdi
    r13 = v16329;

    // 0x18074b6aa: mov rcx, rbx
    rcx = v16341;

    // 0x18074b6ad: sub rcx, r8
    rcx = v16618;

    // 0x18074b6b0: add r13, r8
    r13 = v16351;

    // 0x18074b6b8: sub rcx, rax
    rcx = v16620;

    // 0x18074b6bb: add r13, rax
    r13 = v16636;

    // 0x18074b6c3: add r13, rcx
    r13 = v16656;

    // 0x18074b6f3: xor r12, qword ptr [rbp - 0xb8]
    r12 = t229;

    // 0x18074b6fa: mov rbx, qword ptr [rbp - 0x48]
    rbx = v12091;

    // 0x18074b6fe: sub rbx, r12
    rbx = t230;

    // 0x18074b701: mov r13, qword ptr [rbp - 0x10]
    r13 = v13299;

    // 0x18074b705: imul r13, rbx
    r13 = v16729;

    // 0x18074b70e: mov r15, qword ptr [rbp - 0x50]
    r15 = v12402;

    // 0x18074b739: mov rsi, r15
    rsi = v16745;

    // 0x18074b740: mov rdx, r15
    rdx = v16745;

    // 0x18074b780: mov r8, r15
    r8 = v16745;

    // 0x18074b7de: sub rcx, r12
    rcx = t231;

    // 0x18074b7e1: sub rcx, r13
    rcx = t232;

    // 0x18074b7e4: add rcx, rax
    rcx = t233;

    // 0x18074b7e7: lea rax, [r12 + r13]
    rax = t234;

    // 0x18074b7eb: sub rbx, r13
    rbx = t235;

    // 0x18074b7ee: mov rdx, rcx
    rdx = v17088;

    // 0x18074b7f1: mov r15, qword ptr [rbp - 0x40]
    r15 = v15427;

    // 0x18074b7f5: imul rdx, r15
    rdx = v17106;

    // 0x18074b7f9: add rax, rdx
    rax = t236;

    // 0x18074b7fc: sub rbx, rdx
    rbx = t237;

    // 0x18074b7ff: sub rcx, rdx
    rcx = t238;

    // 0x18074b802: mov rdx, rbx
    rdx = v17122;

    // 0x18074b805: mov rdi, qword ptr [rbp - 0x38]
    rdi = v15600;

    // 0x18074b80d: add rax, rdx
    rax = v17114;

    // 0x18074b810: sub rcx, rdx
    rcx = v17130;

    // 0x18074b813: sub rbx, rdx
    rbx = v17122;

    // 0x18074b816: mov r10, qword ptr [rbp - 0x20]
    r10 = v15695;

    // 0x18074b81a: imul rcx, r10
    rcx = v17154;

    // 0x18074b81e: add rax, rcx
    rax = t239;

    // 0x18074b821: sub rbx, rcx
    rbx = t240;

    // 0x18074b824: mov r11, qword ptr [rbp - 0x30]
    r11 = v15790;

    // 0x18074b828: imul rbx, r11
    rbx = v17184;

    // 0x18074b82c: add rbx, rax
    rbx = t241;

    // 0x18074b833: mov rax, qword ptr [rbp - 0xf8]
    rax = v14117;

    // 0x18074b83e: add rax, qword ptr [rbp - 0x100]
    rax = v14073;

    // 0x18074b845: mov rdx, rax
    rdx = v17226;

    // 0x18074b848: mov rax, qword ptr [rbp - 0x110]
    rax = v14019;

    // 0x18074b84f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v13969;

    // 0x18074b853: add rax, rcx
    rax = v17238;

    // 0x18074b86e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v14091;

    // 0x18074b879: or rcx, rax
    rcx = v17258;

    // 0x18074b880: mov rax, rcx
    rax = v17290;

    // 0x18074b886: mov r12, qword ptr [rbp - 0x68]
    r12 = v16031;

    // 0x18074b88a: imul rax, r12
    rax = t242;

    // 0x18074b88e: add rax, rdx
    rax = t243;

    // 0x18074b89b: mov rdx, qword ptr [rbp - 0x118]
    rdx = v12104;

    // 0x18074b8a2: imul rcx, rdx
    rcx = t244;

    // 0x18074b8a6: sub rdx, rax
    rdx = t245;

    // 0x18074b8a9: mov rsi, rdx
    rsi = v17340;

    // 0x18074b8ac: mov rbx, qword ptr [rbp - 0x10]
    rbx = v13299;

    // 0x18074b8b0: imul rsi, rbx
    rsi = v17348;

    // 0x18074b8be: mov r14, qword ptr [rbp - 0x90]
    r14 = v12344;

    // 0x18074b8cc: sub r9, rax
    r9 = t246;

    // 0x18074b8cf: add r9, qword ptr [rbp - 0x60]
    r9 = v17378;

    // 0x18074b8d3: sub r9, rsi
    r9 = t247;

    // 0x18074b8e0: add r8, r9
    r8 = t248;

    // 0x18074b8e3: imul r8, r15
    r8 = v17404;

    // 0x18074b8e7: sub rcx, rax
    rcx = t249;

    // 0x18074b8ea: sub rcx, rsi
    rcx = t250;

    // 0x18074b8ed: sub rcx, r8
    rcx = t251;

    // 0x18074b8f0: mov r9, qword ptr [rbp - 0xe8]
    r9 = v14717;

    // 0x18074b8f7: sub r9, rax
    r9 = t252;

    // 0x18074b8fa: sub r9, rsi
    r9 = t253;

    // 0x18074b8fd: sub r9, r8
    r9 = t254;

    // 0x18074b900: add r8, rsi
    r8 = t255;

    // 0x18074b903: sub rdx, r8
    rdx = t256;

    // 0x18074b906: add r8, rax
    r8 = t257;

    // 0x18074b90d: mov r15, rdi
    r15 = v17140;

    // 0x18074b910: sub r9, rcx
    r9 = v17458;

    // 0x18074b913: sub rdx, rcx
    rdx = v17474;

    // 0x18074b916: add r8, rcx
    r8 = v17482;

    // 0x18074b919: imul r9, r10
    r9 = v17496;

    // 0x18074b91d: sub rdx, r9
    rdx = t258;

    // 0x18074b920: add r8, r9
    r8 = t259;

    // 0x18074b92c: mov r10, qword ptr [rbp - 0x88]
    r10 = v13436;

    // 0x18074b933: mov rdi, r10
    rdi = v17557;

    // 0x18074b939: imul rdx, r11
    rdx = v17524;

    // 0x18074b93d: add r8, rdx
    r8 = t260;

    // 0x18074b940: mov r13, qword ptr [rbp - 0x70]
    r13 = v16088;

    // 0x18074b944: mov rdx, r13
    rdx = v17580;

    // 0x18074b94a: sub rdx, rdi
    rdx = v17584;

    // 0x18074b955: mov r9, qword ptr [rbp - 0x128]
    r9 = v12117;

    // 0x18074b95c: sub r9, rsi
    r9 = v17605;

    // 0x18074b95f: mov rax, rbx
    rax = v17350;

    // 0x18074b962: imul rax, r9
    rax = v17607;

    // 0x18074b972: sub r13, rsi
    r13 = v17638;

    // 0x18074b978: imul r13, qword ptr [rbp - 0x40]
    r13 = v17653;

    // 0x18074b986: sub r10, rsi
    r10 = v17665;

    // 0x18074b98c: add rax, rdi
    rax = v17617;

    // 0x18074b98f: add rax, rdx
    rax = v17704;

    // 0x18074b992: mov rdx, r9
    rdx = v17680;

    // 0x18074b995: mov rcx, r9
    rcx = v17680;

    // 0x18074b99c: mov rdi, r15
    rdi = v17494;

    // 0x18074b99f: sub r10, rcx
    r10 = v17696;

    // 0x18074b9a8: sub rdx, rcx
    rdx = v17720;

    // 0x18074b9ab: add rax, rcx
    rax = v17724;

    // 0x18074b9ae: mov rcx, r10
    rcx = v17738;

    // 0x18074b9b1: mov r10, qword ptr [rbp - 0x20]
    r10 = v15695;

    // 0x18074b9b9: sub rdx, rcx
    rdx = v17754;

    // 0x18074b9bc: add rax, rcx
    rax = v17774;

    // 0x18074b9bf: imul rdx, r11
    rdx = v17778;

    // 0x18074b9c3: mov r13, r11
    r13 = v17192;

    // 0x18074b9c6: add rax, rdx
    rax = v17794;

    // 0x18074b9c9: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v15538;

    // 0x18074b9d7: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v11464;

    // 0x18074b9de: mov rdx, qword ptr [rbp - 0x58]
    rdx = v15807;

    // 0x18074b9e5: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v16660;

    // 0x18074b9f0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v17198;

    // 0x18074ba09: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17290;

    // 0x18074ba0d: sub rcx, qword ptr [rbp - 0x50]
    rcx = v17882;

    // 0x18074ba11: imul rcx, r12
    rcx = t261;

    // 0x18074ba15: mov rdx, rcx
    rdx = v17892;

    // 0x18074ba29: mov rcx, qword ptr [rbp - 0x120]
    rcx = v12735;

    // 0x18074ba30: sub rcx, rdx
    rcx = t262;

    // 0x18074ba33: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v12145;

    // 0x18074ba3a: add rsi, rcx
    rsi = t263;

    // 0x18074ba3d: add r8, rcx
    r8 = t264;

    // 0x18074ba4a: imul rdx, qword ptr [rbp - 0x98]
    rdx = t265;

    // 0x18074ba5c: add rcx, rdx
    rcx = t266;

    // 0x18074ba5f: imul rcx, rbx
    rcx = v17954;

    // 0x18074ba63: mov r15, rsi
    r15 = v17930;

    // 0x18074ba66: imul rbx, rsi
    rbx = v17930;

    // 0x18074ba6e: sub r8, rbx
    r8 = t267;

    // 0x18074ba7b: add r11, r8
    r11 = t268;

    // 0x18074ba81: mov r14, r11
    r14 = v17993;

    // 0x18074ba84: mov r8, qword ptr [rbp - 0x40]
    r8 = v15427;

    // 0x18074ba88: imul r14, r8
    r14 = v18008;

    // 0x18074ba8f: sub r15, r14
    r15 = t269;

    // 0x18074ba99: mov rsi, rdi
    rsi = v17728;

    // 0x18074baa0: sub r11, r14
    r11 = t270;

    // 0x18074baa3: sub r11, r15
    r11 = v18049;

    // 0x18074baa6: mov rdi, r10
    rdi = v17772;

    // 0x18074baa9: imul r11, r10
    r11 = v18057;

    // 0x18074baad: sub rdx, rcx
    rdx = t271;

    // 0x18074baba: lea r10, [rdx + rbx]
    r10 = t272;

    // 0x18074babe: imul r10, r8
    r10 = v18081;

    // 0x18074bac6: sub rdx, r10
    rdx = t273;

    // 0x18074bad3: add r10, rdx
    r10 = t274;

    // 0x18074bada: sub rdx, r10
    rdx = v18098;

    // 0x18074badd: add rbx, rdx
    rbx = t275;

    // 0x18074bae0: mov rsi, rdi
    rsi = v18065;

    // 0x18074bae3: imul rbx, rdi
    rbx = v18128;

    // 0x18074baed: mov r12, rsi
    r12 = v18142;

    // 0x18074bafd: imul r13, r12
    r13 = v18160;

    // 0x18074bb0e: imul r12, qword ptr [rbp - 0x130]
    r12 = v12130;

    // 0x18074bb16: mov r9, qword ptr [rbp - 0xb0]
    r9 = v11464;

    // 0x18074bb24: mov rdi, qword ptr [rbp - 0x28]
    rdi = v17360;

    // 0x18074bb28: add rdi, qword ptr [rbp - 0x60]
    rdi = v18193;

    // 0x18074bb2c: mov r13, qword ptr [rbp - 0x78]
    r13 = v16681;

    // 0x18074bb40: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v12946;

    // 0x18074bb4a: imul r12, r8
    r12 = v18215;

    // 0x18074bb51: mov r13, rdi
    r13 = v18237;

    // 0x18074bb64: or rax, rsi
    rax = v18257;

    // 0x18074bb67: or rsi, qword ptr [rbp - 0x38]
    rsi = v18142;

    // 0x18074bb6b: imul rsi, rdi
    rsi = v18249;

    // 0x18074bb76: mov r13, r9
    r13 = v18180;

    // 0x18074bb80: mov rdi, qword ptr [rbp - 0x18]
    rdi = v17892;

    // 0x18074bb84: mov r12, qword ptr [rbp - 0x50]
    r12 = v12402;

    // 0x18074bb88: add rdi, r12
    rdi = v18311;

    // 0x18074bb8b: add rdi, qword ptr [rbp - 0x48]
    rdi = t276;

    // 0x18074bb8f: add rdi, r14
    rdi = t277;

    // 0x18074bb92: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v18024;

    // 0x18074bb99: sub rsi, r15
    rsi = v18339;

    // 0x18074bb9c: add rdi, r15
    rdi = v18331;

    // 0x18074bb9f: sub rsi, r11
    rsi = t278;

    // 0x18074bba2: add rdi, r11
    rdi = t279;

    // 0x18074bba5: mov r9, qword ptr [rbp - 0x30]
    r9 = v15790;

    // 0x18074bba9: imul rsi, r9
    rsi = v18357;

    // 0x18074bbad: add rdi, rsi
    rdi = t280;

    // 0x18074bbb7: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v12158;

    // 0x18074bbbe: mov rdi, r12
    rdi = v18313;

    // 0x18074bbc1: sub rdi, rsi
    rdi = t281;

    // 0x18074bbc4: imul rax, rdi
    rax = v18402;

    // 0x18074bbc8: add rax, rsi
    rax = t282;

    // 0x18074bbd2: mov r12, r13
    r12 = v18298;

    // 0x18074bbf5: sub rsi, rax
    rsi = v18449;

    // 0x18074bbf8: add rax, qword ptr [rbp - 0xc0]
    rax = v12017;

    // 0x18074bc0c: imul rsi, r9
    rsi = v18451;

    // 0x18074bc1a: sub rdx, rbx
    rdx = t283;

    // 0x18074bc27: add rax, rdx
    rax = t284;

    // 0x18074bc2a: imul rax, r9
    rax = v18510;

    // 0x18074bc2e: add rcx, qword ptr [rbp - 0x138]
    rcx = t285;

    // 0x18074bc35: add rcx, qword ptr [rbp - 0x10]
    rcx = t286;

    // 0x18074bc39: add rcx, r10
    rcx = v18530;

    // 0x18074bc3c: add rcx, rbx
    rcx = t287;

    // 0x18074bc3f: add rcx, rax
    rcx = t288;

    // 0x18074bc42: add rcx, qword ptr [rbp - 0x58]
    rcx = t289;

    // 0x18074bc50: add rax, rcx
    rax = t290;

    // 0x18074bc5a: pop rbp
    rbp = v10828;

    // 0x180dd7ec8: mov rbp, rsp
    rbp = v18593;

    // 0x180dd7ecb: sub rsp, 0x210
    rsp = 0x7fff001fec20;

    // 0x180dd7ed2: mov r11, qword ptr [r12 + 0xc0]
    r11 = v11189;

    // 0x180dd7eda: mov rsi, qword ptr [r12 + 0x170]
    rsi = v18379;

    // 0x180dd7ee2: mov r13, qword ptr [r12 + 0x198]
    r13 = v18481;

    // 0x180dd7f12: mov rbx, rdx
    rbx = v18668;

    // 0x180dd7f3c: mov rdx, rsi
    rdx = v18617;

    // 0x180dd7f3f: mov r8, rsi
    r8 = v18617;

    // 0x180dd7f42: xor rdx, rax
    rdx = t291;

    // 0x180dd7f45: imul rdx, rax
    rdx = t292;

    // 0x180dd7f49: mov rcx, rdx
    rcx = v18726;

    // 0x180dd7f4c: shr rcx, 0x3c
    rcx = t293;

    // 0x180dd7f50: mov rsi, rdx
    rsi = v18726;

    // 0x180dd7f53: shr rsi, 0x20
    rsi = t294;

    // 0x180dd7f57: shr rsi, cl
    rsi = t295;

    // 0x180dd7f67: xor rsi, rdx
    rsi = t296;

    // 0x180dd7f6a: imul rsi, rax
    rsi = t297;

    // 0x180dd7f78: mov rdx, r8
    rdx = v18717;

    // 0x180dd7f7b: mov r10, r8
    r10 = v18717;

    // 0x180dd7f7e: xor rdx, rax
    rdx = t298;

    // 0x180dd7f81: imul rdx, rax
    rdx = t299;

    // 0x180dd7f85: mov rcx, rdx
    rcx = v18788;

    // 0x180dd7f88: shr rcx, 0x3c
    rcx = t300;

    // 0x180dd7f8c: mov r8, rdx
    r8 = v18788;

    // 0x180dd7f8f: shr r8, 0x20
    r8 = t301;

    // 0x180dd7f93: shr r8, cl
    r8 = t302;

    // 0x180dd7f9d: xor r8, rdx
    r8 = t303;

    // 0x180dd7fa3: mov rdx, rcx
    rdx = v18826;

    // 0x180dd7fa6: imul r8, rax
    r8 = t304;

    // 0x180dd7fb7: xor rsi, r8
    rsi = t305;

    // 0x180dd7fba: mov r14, r8
    r14 = v18836;

    // 0x180dd7fc9: xor r8, rsi
    r8 = t306;

    // 0x180dd7fcc: setne cl
    rcx = t307;

    // 0x180dd7fe0: mov r9, r10
    r9 = v18779;

    // 0x180dd7fe3: mov r15, r10
    r15 = v18779;

    // 0x180dd7fe6: xor r9, rsi
    r9 = t308;

    // 0x180dd7fe9: imul r9, rsi
    r9 = t309;

    // 0x180dd7fed: mov rcx, r9
    rcx = v18901;

    // 0x180dd7ff0: shr rcx, 0x3c
    rcx = t310;

    // 0x180dd7ff4: mov r10, r9
    r10 = v18901;

    // 0x180dd7ff7: shr r10, 0x20
    r10 = t311;

    // 0x180dd7ffb: shr r10, cl
    r10 = t312;

    // 0x180dd7ffe: xor r10, r9
    r10 = t313;

    // 0x180dd8001: imul r10, rsi
    r10 = t314;

    // 0x180dd8005: xor r10, r14
    r10 = t315;

    // 0x180dd801b: xor rcx, r10
    rcx = t316;

    // 0x180dd801e: setne sil
    rsi = t317;

    // 0x180dd802b: or rcx, r8
    rcx = t318;

    // 0x180dd802e: sete sil
    rsi = t319;

    // 0x180dd803c: mov r9, r15
    r9 = v18892;

    // 0x180dd8046: xor r9, r8
    r9 = t320;

    // 0x180dd8049: imul r9, r8
    r9 = t321;

    // 0x180dd804d: mov rcx, r9
    rcx = v19026;

    // 0x180dd8050: shr rcx, 0x3c
    rcx = t322;

    // 0x180dd8054: mov r10, r9
    r10 = v19026;

    // 0x180dd8057: shr r10, 0x20
    r10 = t323;

    // 0x180dd805b: shr r10, cl
    r10 = t324;

    // 0x180dd805e: xor r10, r9
    r10 = t325;

    // 0x180dd8061: imul r10, r8
    r10 = t326;

    // 0x180dd8065: xor r10, r14
    r10 = t327;

    // 0x180dd8078: setne r8b
    r8 = t328;

    // 0x180dd8089: sete r8b
    r8 = t329;

    // 0x180dd808d: and r8d, esi
    r8 = t330;

    // 0x180dd8090: mov r9, rdx
    r9 = v18834;

    // 0x180dd8097: imul rcx, r8
    rcx = t331;

    // 0x180dd809b: mov r10, r8
    r10 = v19108;

    // 0x180dd80a5: mov rdx, r8
    rdx = v19125;

    // 0x180dd80a8: mov rsi, r8
    rsi = v19125;

    // 0x180dd80b1: sub rax, rcx
    rax = t332;

    // 0x180dd80b7: add rdi, rcx
    rdi = t333;

    // 0x180dd80ba: mov rcx, rbx
    rcx = v18670;

    // 0x180dd80bd: mov r14, qword ptr [rbp - 0x28]
    r14 = v18700;

    // 0x180dd80c1: or rcx, r14
    rcx = v19171;

    // 0x180dd80c4: imul rax, rcx
    rax = v19147;

    // 0x180dd80c8: add rdi, rax
    rdi = t334;

    // 0x180dd80cb: mov rax, qword ptr [r12]
    rax = v17819;

    // 0x180dd80d6: mov rax, qword ptr [r12 + 8]
    rax = v10831;

    // 0x180dd80e2: mov rax, qword ptr [r12 + 0x38]
    rax = v17832;

    // 0x180dd80ee: mov rax, qword ptr [r12 + 0x50]
    rax = v11025;

    // 0x180dd80fa: mov rax, qword ptr [r12 + 0x78]
    rax = v17845;

    // 0x180dd8106: mov rax, qword ptr [r12 + 0x80]
    rax = v17572;

    // 0x180dd8115: mov rax, qword ptr [r12 + 0xa0]
    rax = v10846;

    // 0x180dd8124: mov rax, qword ptr [r12 + 0xb8]
    rax = v10843;

    // 0x180dd8130: mov rax, qword ptr [r12 + 0xc8]
    rax = v17800;

    // 0x180dd813f: mov rax, qword ptr [r12 + 0xf8]
    rax = v10837;

    // 0x180dd814e: mov rax, qword ptr [r12 + 0x120]
    rax = v18290;

    // 0x180dd815d: mov rax, qword ptr [r12 + 0x138]
    rax = v10840;

    // 0x180dd818a: mov rbx, qword ptr [r12 + 0x178]
    rbx = v18414;

    // 0x180dd8192: mov rax, qword ptr [r12 + 0xf0]
    rax = v18176;

    // 0x180dd81c9: mov rax, r9
    rax = v19115;

    // 0x180dd81cf: imul r9, r10
    r9 = t335;

    // 0x180dd81da: sub r8, r9
    r8 = t336;

    // 0x180dd81e0: add rdi, r9
    rdi = t337;

    // 0x180dd81e3: imul r8, rcx
    r8 = v19456;

    // 0x180dd81e7: add rdi, r8
    rdi = t338;

    // 0x180dd8204: xor r9, rbx
    r9 = t339;

    // 0x180dd8233: mov r15, rax
    r15 = v19423;

    // 0x180dd8236: imul r9, r10
    r9 = t340;

    // 0x180dd823a: mov rax, r10
    rax = v19123;

    // 0x180dd8244: sub r8, r9
    r8 = t341;

    // 0x180dd8247: imul r8, rcx
    r8 = v19579;

    // 0x180dd8252: add rdi, r9
    rdi = t342;

    // 0x180dd8255: add rdi, r8
    rdi = t343;

    // 0x180dd8272: xor r8, rbx
    r8 = t344;

    // 0x180dd8290: mov r8, r13
    r8 = v18619;

    // 0x180dd8299: mov rdx, r11
    rdx = v19676;

    // 0x180dd82b6: mov r9, r15
    r9 = v19552;

    // 0x180dd82e1: imul r11, rax
    r11 = t345;

    // 0x180dd82e5: add r10, r11
    r10 = t346;

    // 0x180dd82fd: sub rdi, r10
    rdi = v19798;

    // 0x180dd832e: xor r9, rbx
    r9 = t347;

    // 0x180dd8331: sub rbx, r9
    rbx = t348;

    // 0x180dd8334: mov rsi, r14
    rsi = v19173;

    // 0x180dd833b: add rbx, r9
    rbx = v19854;

    // 0x180dd834b: mov r14, r15
    r14 = v19552;

    // 0x180dd836d: mov r9, qword ptr [rcx + rax]
    r9 = v19645;

    // 0x180dd837b: mov r15, r9
    r15 = v19929;

    // 0x180dd837e: xor r15, r14
    r15 = t349;

    // 0x180dd8381: imul r15, r14
    r15 = t350;

    // 0x180dd8385: mov rcx, r15
    rcx = v19942;

    // 0x180dd8388: shr rcx, 0x3c
    rcx = t351;

    // 0x180dd838c: mov rdx, r15
    rdx = v19942;

    // 0x180dd838f: shr rdx, 0x20
    rdx = t352;

    // 0x180dd8393: shr rdx, cl
    rdx = t353;

    // 0x180dd83a7: mov rax, r9
    rax = v19929;

    // 0x180dd83aa: xor rax, r12
    rax = t354;

    // 0x180dd83ad: imul rax, r12
    rax = t355;

    // 0x180dd83b1: mov rcx, rax
    rcx = v19993;

    // 0x180dd83b4: shr rcx, 0x3c
    rcx = t356;

    // 0x180dd83b8: mov r13, rax
    r13 = v19993;

    // 0x180dd83bb: shr r13, 0x20
    r13 = t357;

    // 0x180dd83bf: shr r13, cl
    r13 = t358;

    // 0x180dd83c2: xor rdx, r15
    rdx = t359;

    // 0x180dd83c5: imul rdx, r14
    rdx = t360;

    // 0x180dd83c9: xor r13, rax
    r13 = t361;

    // 0x180dd83cc: imul r13, r12
    r13 = t362;

    // 0x180dd8406: add r10, rax
    r10 = v20102;

    // 0x180dd840d: xor r13, rdx
    r13 = t363;

    // 0x180dd841f: sete cl
    rcx = t364;

    // 0x180dd8422: mov r12d, ecx
    r12 = t365;

    // 0x180dd843c: mov r14, r9
    r14 = v19929;

    // 0x180dd843f: xor r14, rax
    r14 = t366;

    // 0x180dd8442: imul r14, rax
    r14 = t367;

    // 0x180dd8446: mov rcx, r14
    rcx = v20174;

    // 0x180dd8449: shr rcx, 0x3c
    rcx = t368;

    // 0x180dd844d: mov r15, r14
    r15 = v20174;

    // 0x180dd8450: shr r15, 0x20
    r15 = t369;

    // 0x180dd8454: shr r15, cl
    r15 = t370;

    // 0x180dd845b: xor r15, r14
    r15 = t371;

    // 0x180dd845e: imul r15, rax
    r15 = t372;

    // 0x180dd8469: xor r15, rdx
    r15 = t373;

    // 0x180dd847b: sete cl
    rcx = t374;

    // 0x180dd847e: mov ebx, ecx
    rbx = t375;

    // 0x180dd8490: xor r9, rax
    r9 = t376;

    // 0x180dd8493: imul r9, rax
    r9 = t377;

    // 0x180dd8497: mov rcx, r9
    rcx = v20281;

    // 0x180dd849a: shr rcx, 0x3c
    rcx = t378;

    // 0x180dd849e: mov r11, r9
    r11 = v20281;

    // 0x180dd84a1: shr r11, 0x20
    r11 = t379;

    // 0x180dd84a5: shr r11, cl
    r11 = t380;

    // 0x180dd84a8: xor r11, r9
    r11 = t381;

    // 0x180dd84ab: imul r11, rax
    r11 = t382;

    // 0x180dd84af: mov esi, ebx
    rsi = t375;

    // 0x180dd84b1: and esi, r12d
    rsi = t383;

    // 0x180dd84b4: xor r11, rdx
    r11 = t384;

    // 0x180dd84c6: sete cl
    rcx = t385;

    // 0x180dd84d0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v19692;

    // 0x180dd84e4: and esi, ecx
    rsi = t386;

    // 0x180dd84e6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v19904;

    // 0x180dd84ea: imul rcx, rsi
    rcx = t387;

    // 0x180dd84ee: add rax, rcx
    rax = t388;

    // 0x180dd84f1: mov r15, qword ptr [rbp - 0x28]
    r15 = v18700;

    // 0x180dd851e: movq xmm1, rdi
    zmm1 = 0x0;

    // 0x180dd8523: punpcklqdq xmm0, xmm1
    zmm0 = 0x9a8ceca46d7a05b4;

    // 0x180dd8541: mov r12, qword ptr [rbp - 0x20]
    r12 = v19552;

    // 0x180dd8545: mov rcx, r12
    rcx = v20486;

    // 0x180dd8568: imul rdi, rsi
    rdi = t389;

    // 0x180dd856c: add rcx, rdi
    rcx = t390;

    // 0x180dd8586: mov rcx, r12
    rcx = v20486;

    // 0x180dd85a9: imul rdi, rsi
    rdi = t391;

    // 0x180dd85ad: add rcx, rdi
    rcx = t392;

    // 0x180dd85c7: mov rcx, r12
    rcx = v20486;

    // 0x180dd85ea: imul rdi, rsi
    rdi = t393;

    // 0x180dd85ee: add rcx, rdi
    rcx = t394;

    // 0x180dd8608: mov rcx, r12
    rcx = v20486;

    // 0x180dd862b: mov r10, qword ptr [rbp - 0x40]
    r10 = v19123;

    // 0x180dd862f: imul rdi, r10
    rdi = t395;

    // 0x180dd8633: add rcx, rdi
    rcx = t396;

    // 0x180dd8643: mov rdi, r12
    rdi = v20486;

    // 0x180dd8659: mov r14, qword ptr [rbp - 0x38]
    r14 = v18638;

    // 0x180dd8661: sub rax, rcx
    rax = v20815;

    // 0x180dd8671: imul r9, rsi
    r9 = t397;

    // 0x180dd8675: add rdi, r9
    rdi = t398;

    // 0x180dd8682: mov rbx, r8
    rbx = v19674;

    // 0x180dd86b6: mov rdx, qword ptr [rbp - 0x168]
    rdx = v19376;

    // 0x180dd86bd: xor r8, rdx
    r8 = t399;

    // 0x180dd86c0: mov rax, r9
    rax = v20891;

    // 0x180dd86c3: sub rax, r8
    rax = t400;

    // 0x180dd86ca: add rax, r8
    rax = v20912;

    // 0x180dd86cd: add rcx, r11
    rcx = v20456;

    // 0x180dd86d4: mov r11, r15
    r11 = v20410;

    // 0x180dd86e8: mov rcx, r12
    rcx = v20486;

    // 0x180dd8718: imul r8, r10
    r8 = t401;

    // 0x180dd871c: add rdi, r8
    rdi = t402;

    // 0x180dd872c: mov r8, r12
    r8 = v20486;

    // 0x180dd8746: sub rax, rdi
    rax = v21067;

    // 0x180dd8756: imul r9, rsi
    r9 = t403;

    // 0x180dd8761: add r8, r9
    r8 = t404;

    // 0x180dd8764: mov r15, qword ptr [rbp - 0x80]
    r15 = v18615;

    // 0x180dd876b: add rcx, rdi
    rcx = v21118;

    // 0x180dd8772: add rcx, r8
    rcx = v21126;

    // 0x180dd879c: xor rdi, rdx
    rdi = t405;

    // 0x180dd879f: sub rdi, rax
    rdi = t406;

    // 0x180dd87ac: add r8, rdi
    r8 = t407;

    // 0x180dd87ca: sub rdi, r8
    rdi = v21220;

    // 0x180dd87da: add r8, rax
    r8 = v21167;

    // 0x180dd87ee: add rax, r9
    rax = v21264;

    // 0x180dd880c: mov rcx, r12
    rcx = v20486;

    // 0x180dd883c: imul r8, r10
    r8 = t408;

    // 0x180dd8840: add rdi, r8
    rdi = t409;

    // 0x180dd8850: mov r8, r12
    r8 = v20486;

    // 0x180dd886a: sub rax, rdi
    rax = v21390;

    // 0x180dd887a: imul r9, rsi
    r9 = t410;

    // 0x180dd887e: add r8, r9
    r8 = t411;

    // 0x180dd8884: add rcx, rdi
    rcx = v21428;

    // 0x180dd888b: add rcx, r8
    rcx = v21436;

    // 0x180dd88a8: mov r10, rbx
    r10 = v20861;

    // 0x180dd88bf: mov rdi, qword ptr [rbp - 0x180]
    rdi = v19311;

    // 0x180dd88c9: sub rdi, r8
    rdi = v21500;

    // 0x180dd88d9: add r8, rax
    r8 = v21458;

    // 0x180dd88ed: add rax, r9
    rax = v21536;

    // 0x180dd890b: mov r9, qword ptr [rbp - 8]
    r9 = v19131;

    // 0x180dd890f: mov rcx, r9
    rcx = v21578;

    // 0x180dd8929: add rax, rdi
    rax = v21604;

    // 0x180dd8956: mov rcx, r9
    rcx = v21578;

    // 0x180dd8970: add rax, rdi
    rax = v21677;

    // 0x180dd898b: mov r9, r14
    r9 = v21695;

    // 0x180dd898e: xor r9, r8
    r9 = v21697;

    // 0x180dd8995: mov rcx, r9
    rcx = v21708;

    // 0x180dd899c: mov rdi, r9
    rdi = v21708;

    // 0x180dd89b0: mov r10, r14
    r10 = v21695;

    // 0x180dd89b3: xor r10, rax
    r10 = v21737;

    // 0x180dd89ba: mov rcx, r10
    rcx = v21748;

    // 0x180dd89c1: mov r11, r10
    r11 = v21748;

    // 0x180dd89f3: mov r9, r14
    r9 = v21695;

    // 0x180dd89f6: xor r9, rax
    r9 = v21815;

    // 0x180dd89fd: mov rcx, r9
    rcx = v21826;

    // 0x180dd8a04: mov r10, r9
    r10 = v21826;

    // 0x180dd8a2f: mov r10, r14
    r10 = v21695;

    // 0x180dd8a32: xor r10, rax
    r10 = v21882;

    // 0x180dd8a39: mov rcx, r10
    rcx = v21893;

    // 0x180dd8a40: mov r11, r10
    r11 = v21893;

    // 0x180dd8a6e: mov rdi, rbx
    rdi = v20861;

    // 0x180dd8a91: mov rdx, r14
    rdx = v21695;

    // 0x180dd8a9c: mov r15, r14
    r15 = v21695;

    // 0x180dd8b23: mov r9, r14
    r9 = v21695;

    // 0x180dd8b47: mov rsi, qword ptr [rbp - 0x48]
    rsi = v19285;

    // 0x180dd8b4b: sub rsi, r11
    rsi = t412;

    // 0x180dd8b4e: add rsi, rax
    rsi = t413;

    // 0x180dd8b5b: add r8, rsi
    r8 = t414;

    // 0x180dd8b73: imul rax, r12
    rax = v21988;

    // 0x180dd8b77: imul r8, qword ptr [rbp - 0x40]
    r8 = t415;

    // 0x180dd8b7c: add r8, r12
    r8 = t416;

    // 0x180dd8b7f: sub r8, rax
    r8 = t417;

    // 0x180dd8b87: mov rsi, qword ptr [rbp - 8]
    rsi = v19131;

    // 0x180dd8b91: sub rsi, r8
    rsi = v22406;

    // 0x180dd8ba8: add rcx, r8
    rcx = v22440;

    // 0x180dd8bb0: add rcx, rsi
    rcx = v22448;

    // 0x180dd8bd7: mov rdx, rax
    rdx = v22470;

    // 0x180dd8bda: mov r8, rax
    r8 = v22470;

    // 0x180dd8c0b: mov rdx, r8
    rdx = v22503;

    // 0x180dd8c69: mov rax, qword ptr [rbp - 0x10]
    rax = v22058;

    // 0x180dd8c70: mov rsi, rax
    rsi = v22766;

    // 0x180dd8c7e: mov rax, r11
    rax = v22297;

    // 0x180dd8ca2: mov rdi, r14
    rdi = v22835;

    // 0x180dd8cda: sub r13d, ecx
    r13 = 0x0;

    // 0x180dd8d33: mov rbx, rax
    rbx = v23094;

    // 0x180dd8db7: mov rax, qword ptr [rbp - 8]
    rax = v22701;

    // 0x180dd8e1f: mov r12d, dword ptr [rbp - 0x58]
    r12 = 0x0;

    // 0x180dd8e2b: and r11d, eax
    r11 = 0x0;

    // 0x180dd8e44: mov r14, qword ptr [rbp - 8]
    r14 = v23305;

    // 0x180dd8e6d: mov r14, qword ptr [rbp - 0x18]
    r14 = v22007;

    // 0x180dd8e7a: and r14d, 0x1e000
    r14 = 0x0;

    // 0x180dd8ead: mov rcx, qword ptr [rbp - 0x78]
    rcx = v22719;

    // 0x180dd8eb4: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v22874;

    // 0x180dd8ec4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v22058;

    // 0x180dd8ecb: mov rax, qword ptr [rbp - 0x70]
    rax = v22766;

    // 0x180dd8ed2: mov r8, qword ptr [rbp - 0x88]
    r8 = v22835;

    // 0x180dd8edd: mov r9, rax
    r9 = v23732;

    // 0x180dd8f39: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v22038;

    // 0x180dd8f43: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v23253;

    // 0x180dd8f70: shr ebx, 0xf
    rbx = 0x0;

    // 0x180dd8f77: xor al, cl
    rax = 0x0;

    // 0x180dd8f79: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v23195;

    // 0x180dd8f84: or r15, rcx
    r15 = v24015;

    // 0x180dd8f98: or r15, r10
    r15 = v24029;

    // 0x180dd8fa5: mov r8, r15
    r8 = v24045;

    // 0x180dd8fa8: xor r8, rdi
    r8 = v24052;

    // 0x180dd8faf: mov rcx, r8
    rcx = v24063;

    // 0x180dd8fb6: mov rsi, r8
    rsi = v24063;

    // 0x180dd8fca: mov r10, r15
    r10 = v24045;

    // 0x180dd8fcd: xor r10, r9
    r10 = v24092;

    // 0x180dd8fd0: imul r10, r9
    r10 = 0x681bce03a0b8ed1;

    // 0x180dd8fd4: mov rcx, r10
    rcx = v24103;

    // 0x180dd8fdb: mov rdx, r10
    rdx = v24103;

    // 0x180dd8fe2: shr rdx, cl
    rdx = v24118;

    // 0x180dd8fef: imul rdx, r9
    rdx = 0x803b8e6bbb0b94f9;

    // 0x180dd900d: mov r8, r15
    r8 = v24045;

    // 0x180dd9010: xor r8, rsi
    r8 = v24170;

    // 0x180dd9017: mov rcx, r8
    rcx = v24181;

    // 0x180dd901e: mov r9, r8
    r9 = v24181;

    // 0x180dd902f: xor r9, rdx
    r9 = 0x92a54bd518a3c1b7;

    // 0x180dd903f: or rsi, rdi
    rsi = 0xf97bccff8fbd775b;

    // 0x180dd9042: movabs rdi, 0xc4c5aea75ce9b395
    rdi = 0xc4c5aea75ce9b395;

    // 0x180dd904c: xor r15, rdi
    r15 = v24244;

    // 0x180dd904f: imul r15, rdi
    r15 = 0x9611a6d17b33b4b9;

    // 0x180dd9053: mov rcx, r15
    rcx = v24253;

    // 0x180dd905a: mov r8, r15
    r8 = v24253;

    // 0x180dd906b: xor r8, rdx
    r8 = 0xe63c56a6676534b;

    // 0x180dd906e: movabs rcx, 0x8419897f3a403728
    rcx = 0x8419897f3a403728;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t418;
    *(uint8_t*)0x7fff001fee4e = t419;
    *(uint8_t*)0x7fff001fee4d = t420;
    *(uint8_t*)0x7fff001fee4c = t421;
    *(uint8_t*)0x7fff001fee4b = t422;
    *(uint8_t*)0x7fff001fee4a = t423;
    *(uint8_t*)0x7fff001fee49 = t424;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t425;
    *(uint8_t*)0x7fff001fee7e = t426;
    *(uint8_t*)0x7fff001fee7d = t427;
    *(uint8_t*)0x7fff001fee7c = t428;
    *(uint8_t*)0x7fff001fee7b = t429;
    *(uint8_t*)0x7fff001fee7a = t430;
    *(uint8_t*)0x7fff001fee79 = t431;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t432;
    *(uint8_t*)0x7fff001fee26 = t433;
    *(uint8_t*)0x7fff001fee25 = t434;
    *(uint8_t*)0x7fff001fee24 = t435;
    *(uint8_t*)0x7fff001fee23 = t436;
    *(uint8_t*)0x7fff001fee22 = t437;
    *(uint8_t*)0x7fff001fee21 = t438;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t439;
    *(uint8_t*)0x7fff001feebe = t440;
    *(uint8_t*)0x7fff001feebd = t441;
    *(uint8_t*)0x7fff001feebc = t442;
    *(uint8_t*)0x7fff001feebb = t443;
    *(uint8_t*)0x7fff001feeba = t444;
    *(uint8_t*)0x7fff001feeb9 = t445;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t446;
    *(uint8_t*)0x7fff001feec6 = t447;
    *(uint8_t*)0x7fff001feec5 = t448;
    *(uint8_t*)0x7fff001feec4 = t449;
    *(uint8_t*)0x7fff001feec3 = t450;
    *(uint8_t*)0x7fff001feec2 = t451;
    *(uint8_t*)0x7fff001feec1 = t452;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t453;
    *(uint8_t*)0x7fff001feee6 = t454;
    *(uint8_t*)0x7fff001feee5 = t455;
    *(uint8_t*)0x7fff001feee4 = t456;
    *(uint8_t*)0x7fff001feee3 = t457;
    *(uint8_t*)0x7fff001feee2 = t458;
    *(uint8_t*)0x7fff001feee1 = t459;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t460;
    *(uint8_t*)0x7fff001feefe = t461;
    *(uint8_t*)0x7fff001feefd = t462;
    *(uint8_t*)0x7fff001feefc = t463;
    *(uint8_t*)0x7fff001feefb = t464;
    *(uint8_t*)0x7fff001feefa = t465;
    *(uint8_t*)0x7fff001feef9 = t466;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t467;
    *(uint8_t*)0x7fff001fef0e = t468;
    *(uint8_t*)0x7fff001fef0d = t469;
    *(uint8_t*)0x7fff001fef0c = t470;
    *(uint8_t*)0x7fff001fef0b = t471;
    *(uint8_t*)0x7fff001fef0a = t472;
    *(uint8_t*)0x7fff001fef09 = t473;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t474;
    *(uint8_t*)0x7fff001fef36 = t475;
    *(uint8_t*)0x7fff001fef35 = t476;
    *(uint8_t*)0x7fff001fef34 = t477;
    *(uint8_t*)0x7fff001fef33 = t478;
    *(uint8_t*)0x7fff001fef32 = t479;
    *(uint8_t*)0x7fff001fef31 = t480;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t481;
    *(uint8_t*)0x7fff001fef66 = t482;
    *(uint8_t*)0x7fff001fef65 = t483;
    *(uint8_t*)0x7fff001fef64 = t484;
    *(uint8_t*)0x7fff001fef63 = t485;
    *(uint8_t*)0x7fff001fef62 = t486;
    *(uint8_t*)0x7fff001fef61 = t487;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t488;
    *(uint8_t*)0x7fff001fef7e = t489;
    *(uint8_t*)0x7fff001fef7d = t490;
    *(uint8_t*)0x7fff001fef7c = t491;
    *(uint8_t*)0x7fff001fef7b = t492;
    *(uint8_t*)0x7fff001fef7a = t493;
    *(uint8_t*)0x7fff001fef79 = t494;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t495;
    *(uint8_t*)0x7fff001fefbe = t496;
    *(uint8_t*)0x7fff001fefbd = t497;
    *(uint8_t*)0x7fff001fefbc = t498;
    *(uint8_t*)0x7fff001fefbb = t499;
    *(uint8_t*)0x7fff001fefba = t500;
    *(uint8_t*)0x7fff001fefb9 = t501;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803db942: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812833f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18128340a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180cfa0e8: push rbp
    *(uint8_t*)0x7fff001fee37 = t495;
    *(uint8_t*)0x7fff001fee36 = t496;
    *(uint8_t*)0x7fff001fee35 = t497;
    *(uint8_t*)0x7fff001fee34 = t498;
    *(uint8_t*)0x7fff001fee33 = t499;
    *(uint8_t*)0x7fff001fee32 = t500;
    *(uint8_t*)0x7fff001fee31 = t501;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180cfa122: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf7ecf7b34ff3699f;

    // 0x180cfa135: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf7ecf7b34ff369a0;

    // 0x180cfa198: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2843;

    // 0x180cfa1a3: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t502;
    *(uint8_t*)0x7fff001fee0e = t503;
    *(uint8_t*)0x7fff001fee0d = t504;
    *(uint8_t*)0x7fff001fee0c = t505;
    *(uint8_t*)0x7fff001fee0b = t506;
    *(uint8_t*)0x7fff001fee0a = t507;
    *(uint8_t*)0x7fff001fee09 = t508;
    *(uint64_t*)0x7fff001fee08 = v2806;

    // 0x180cfa1be: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe3e44af035252d31;

    // 0x180cfa1d9: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x180cfa202: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2988;

    // 0x180cfa212: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa4fda874e89d79ce;

    // 0x180cfa218: mov qword ptr [rbp - 0x1d0], rax
    *(uint64_t*)0x7fff001fec60 = v3105;

    // 0x180cfa260: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf954596908c5f536;

    // 0x180cfa266: mov dword ptr [rbp - 0xb8], eax
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180cfa290: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t509;
    *(uint8_t*)0x7fff001fed26 = t510;
    *(uint8_t*)0x7fff001fed25 = t511;
    *(uint8_t*)0x7fff001fed24 = t512;
    *(uint8_t*)0x7fff001fed23 = t513;
    *(uint8_t*)0x7fff001fed22 = t514;
    *(uint8_t*)0x7fff001fed21 = t515;
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x180cfa2a0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t516;
    *(uint8_t*)0x7fff001fedbe = t517;
    *(uint8_t*)0x7fff001fedbd = t518;
    *(uint8_t*)0x7fff001fedbc = t519;
    *(uint8_t*)0x7fff001fedbb = t520;
    *(uint8_t*)0x7fff001fedba = t521;
    *(uint8_t*)0x7fff001fedb9 = t522;
    *(uint64_t*)0x7fff001fedb8 = v3263;

    // 0x180cfa2c9: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3297;

    // 0x180cfa2e4: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v3340;

    // 0x180cfa2fe: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v3367;

    // 0x180cfa312: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v3390;

    // 0x180cfa321: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t523;
    *(uint8_t*)0x7fff001fecce = t524;
    *(uint8_t*)0x7fff001feccd = t525;
    *(uint8_t*)0x7fff001feccc = t526;
    *(uint8_t*)0x7fff001feccb = t527;
    *(uint8_t*)0x7fff001fecca = t528;
    *(uint8_t*)0x7fff001fecc9 = t529;
    *(uint64_t*)0x7fff001fecc8 = v3411;

    // 0x180cfa33b: mov qword ptr [rbp - 0x1e8], rax
    *(uint64_t*)0x7fff001fec48 = v3436;

    // 0x180cfa34e: cmp r13, r8
    *(bytes<0>*)<sym> = 0x8fff5eecab25ef84;

    // 0x180cfa35b: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v3476;

    // 0x180cfa367: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t530;
    *(uint8_t*)0x7fff001fed36 = t531;
    *(uint8_t*)0x7fff001fed35 = t532;
    *(uint8_t*)0x7fff001fed34 = t533;
    *(uint8_t*)0x7fff001fed33 = t534;
    *(uint8_t*)0x7fff001fed32 = t535;
    *(uint8_t*)0x7fff001fed31 = t536;
    *(uint64_t*)0x7fff001fed30 = v3489;

    // 0x180cfa376: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t537;
    *(uint8_t*)0x7fff001feca6 = t538;
    *(uint8_t*)0x7fff001feca5 = t539;
    *(uint8_t*)0x7fff001feca4 = t540;
    *(uint8_t*)0x7fff001feca3 = t541;
    *(uint8_t*)0x7fff001feca2 = t542;
    *(uint8_t*)0x7fff001feca1 = t543;
    *(uint64_t*)0x7fff001feca0 = v3502;

    // 0x180cfa385: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t544;
    *(uint8_t*)0x7fff001fec96 = t545;
    *(uint8_t*)0x7fff001fec95 = t546;
    *(uint8_t*)0x7fff001fec94 = t547;
    *(uint8_t*)0x7fff001fec93 = t548;
    *(uint8_t*)0x7fff001fec92 = t549;
    *(uint8_t*)0x7fff001fec91 = t550;
    *(uint64_t*)0x7fff001fec90 = v3515;

    // 0x180cfa394: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t551;
    *(uint8_t*)0x7fff001fec9e = t552;
    *(uint8_t*)0x7fff001fec9d = t553;
    *(uint8_t*)0x7fff001fec9c = t554;
    *(uint8_t*)0x7fff001fec9b = t555;
    *(uint8_t*)0x7fff001fec9a = t556;
    *(uint8_t*)0x7fff001fec99 = t557;
    *(uint64_t*)0x7fff001fec98 = v3528;

    // 0x180cfa3a3: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t558;
    *(uint8_t*)0x7fff001fed2e = t559;
    *(uint8_t*)0x7fff001fed2d = t560;
    *(uint8_t*)0x7fff001fed2c = t561;
    *(uint8_t*)0x7fff001fed2b = t562;
    *(uint8_t*)0x7fff001fed2a = t563;
    *(uint8_t*)0x7fff001fed29 = t564;
    *(uint64_t*)0x7fff001fed28 = v3541;

    // 0x180cfa3b2: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t565;
    *(uint8_t*)0x7fff001fed16 = t566;
    *(uint8_t*)0x7fff001fed15 = t567;
    *(uint8_t*)0x7fff001fed14 = t568;
    *(uint8_t*)0x7fff001fed13 = t569;
    *(uint8_t*)0x7fff001fed12 = t570;
    *(uint8_t*)0x7fff001fed11 = t571;
    *(uint64_t*)0x7fff001fed10 = v3554;

    // 0x180cfa3c1: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v3567;

    // 0x180cfa3d0: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v3580;

    // 0x180cfa3df: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t572;
    *(uint8_t*)0x7fff001fed1e = t573;
    *(uint8_t*)0x7fff001fed1d = t574;
    *(uint8_t*)0x7fff001fed1c = t575;
    *(uint8_t*)0x7fff001fed1b = t576;
    *(uint8_t*)0x7fff001fed1a = t577;
    *(uint8_t*)0x7fff001fed19 = t578;
    *(uint64_t*)0x7fff001fed18 = v3593;

    // 0x180cfa3ee: mov qword ptr [rbp - 0x1e0], rax
    *(uint64_t*)0x7fff001fec50 = v3606;

    // 0x180cfa3fd: mov qword ptr [rbp - 0x1d8], rax
    *(uint64_t*)0x7fff001fec58 = v3619;

    // 0x180cfa40e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3474;

    // 0x180cfa41c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3375;

    // 0x180cfa487: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3766;

    // 0x180cfa4d8: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v3843;

    // 0x180cfa4ea: mov qword ptr [rbp - 0x180], r15
    *(uint64_t*)0x7fff001fecb0 = v3866;

    // 0x180cfa545: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3944;

    // 0x180cfa576: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4011;

    // 0x180cfa57a: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x180cfa5a0: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4067;

    // 0x180cfa5b5: mov qword ptr [rbp - 0x1b8], rcx
    *(uint64_t*)0x7fff001fec78 = v4094;

    // 0x180cfa5bc: mov qword ptr [rbp - 0x1c0], rax
    *(uint64_t*)0x7fff001fec70 = v4098;

    // 0x180cfa5c8: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v4128;

    // 0x180cfa5d2: mov qword ptr [rbp - 0x1c8], r11
    *(uint64_t*)0x7fff001fec68 = v4141;

    // 0x180cfa5eb: movdqu xmmword ptr [r14 + r10], xmm1
    *(uint128_t*)0x7fff001ff080 = 0x0;

    // 0x180cfa5ff: movdqu xmmword ptr [r12 + r15], xmm1
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint128_t*)0x7fff001ff070 = 0x0;

    // 0x180cfa61a: mov qword ptr [rax + rcx], r12
    *(uint8_t*)0x17 = t579;
    *(uint8_t*)0x16 = t580;
    *(uint8_t*)0x15 = t581;
    *(uint8_t*)0x14 = t582;
    *(uint8_t*)0x13 = t583;
    *(uint8_t*)0x12 = t584;
    *(uint8_t*)0x11 = t585;
    *(uint64_t*)0x10 = v4230;

    // 0x180cfa664: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x1f = t586;
    *(uint8_t*)0x1e = t587;
    *(uint8_t*)0x1d = t588;
    *(uint8_t*)0x1c = t589;
    *(uint8_t*)0x1b = t590;
    *(uint8_t*)0x1a = t591;
    *(uint8_t*)0x19 = t592;
    *(uint64_t*)0x18 = v4302;

    // 0x180cfa6af: sub ecx, edx
    *(bytes<0>*)<sym> = t593;

    // 0x180cfa6b1: add ecx, 0x386b
    *(bytes<0>*)<sym> = t594;

    // 0x180cfa6ba: add ecx, edx
    *(bytes<0>*)<sym> = t595;

    // 0x180cfa6bc: mov word ptr [r11 + rax], cx
    *(uint8_t*)0x1 = t596;
    *(uint8_t*)0x0 = t597;
    *(uint16_t*)0x0 = t598;

    // 0x180cfa6d0: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4437;

    // 0x180cfa755: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4558;

    // 0x180cfa778: cmp r10, rsi
    *(bytes<0>*)<sym> = v4582;

    // 0x180cfa8ba: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4548;

    // 0x180cfa8c4: cmp rbx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180cfa8cb: cmp r14, rbx
    *(bytes<0>*)<sym> = v4997;

    // 0x180cfa907: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v5126;

    // 0x180cfa949: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v5203;

    // 0x180cfa987: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5265;

    // 0x180cfa9b8: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5325;

    // 0x180cfa9bf: mov qword ptr [rbp - 0x150], r11
    *(uint64_t*)0x7fff001fece0 = v5220;

    // 0x180cfa9da: cmp r12, qword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = v5369;

    // 0x180cfa9fd: mov eax, esi
    *(bytes<0>*)<sym> = t599;

    // 0x180cfa9ff: shr eax, 0xe
    *(bytes<0>*)<sym> = t600;

    // 0x180cfaa02: mov ebx, esi
    *(bytes<0>*)<sym> = t599;

    // 0x180cfaa04: shr ebx, 0x10
    *(bytes<0>*)<sym> = t601;

    // 0x180cfaa07: xor ebx, eax
    *(bytes<0>*)<sym> = t602;

    // 0x180cfaa10: mov edx, esi
    *(bytes<0>*)<sym> = t599;

    // 0x180cfaa12: shr edx, 0xb
    *(bytes<0>*)<sym> = t603;

    // 0x180cfaa15: mov r14d, esi
    *(bytes<0>*)<sym> = t599;

    // 0x180cfaa18: shr r14d, 4
    *(bytes<0>*)<sym> = t604;

    // 0x180cfaa2d: mov r15d, eax
    *(bytes<0>*)<sym> = t605;

    // 0x180cfaa30: and r15d, 0xfff
    *(bytes<0>*)<sym> = t606;

    // 0x180cfaa37: mov r9d, r13d
    *(bytes<0>*)<sym> = t607;

    // 0x180cfaa3a: xor r9d, r15d
    *(bytes<0>*)<sym> = t608;

    // 0x180cfaa3d: xor r15d, edx
    *(bytes<0>*)<sym> = t609;

    // 0x180cfaa40: xor edx, r14d
    *(bytes<0>*)<sym> = t610;

    // 0x180cfaa43: xor r14d, ecx
    *(bytes<0>*)<sym> = t611;

    // 0x180cfaa46: xor ebx, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x180cfaa48: mov esi, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x180cfaa4d: xor esi, ecx
    *(bytes<0>*)<sym> = t614;

    // 0x180cfaa4f: xor edx, esi
    *(bytes<0>*)<sym> = t615;

    // 0x180cfaa51: xor r9d, edx
    *(bytes<0>*)<sym> = t616;

    // 0x180cfaa58: mov edx, ecx
    *(bytes<0>*)<sym> = t617;

    // 0x180cfaa5d: shr edx, 0x1f
    *(bytes<0>*)<sym> = t618;

    // 0x180cfaa64: mov r8d, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x180cfaa6a: xor edx, edi
    *(bytes<0>*)<sym> = t620;

    // 0x180cfaa6c: xor edx, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x180cfaa6e: and edx, 1
    *(bytes<0>*)<sym> = t622;

    // 0x180cfaa71: shl esi, 9
    *(bytes<0>*)<sym> = t623;

    // 0x180cfaa74: xor r9d, esi
    *(bytes<0>*)<sym> = t624;

    // 0x180cfaa77: lea r9d, [rdx + r9*2]
    *(bytes<0>*)<sym> = t625;

    // 0x180cfaa7b: mov edx, r11d
    *(bytes<0>*)<sym> = t626;

    // 0x180cfaa7e: shr edx, 0xf
    *(bytes<0>*)<sym> = t627;

    // 0x180cfaa81: xor edx, r13d
    *(bytes<0>*)<sym> = t628;

    // 0x180cfaa84: xor r13d, r11d
    *(bytes<0>*)<sym> = t629;

    // 0x180cfaa87: xor r14d, r13d
    *(bytes<0>*)<sym> = t630;

    // 0x180cfaa8a: xor r15d, r14d
    *(bytes<0>*)<sym> = t631;

    // 0x180cfaa8d: xor r15d, esi
    *(bytes<0>*)<sym> = t632;

    // 0x180cfaa90: movzx esi, r8b
    *(bytes<0>*)<sym> = t633;
    *(bytes<0>*)<sym> = t634;

    // 0x180cfaa94: xor esi, edi
    *(bytes<0>*)<sym> = t635;

    // 0x180cfaa96: and esi, 1
    *(bytes<0>*)<sym> = t636;

    // 0x180cfaa99: lea esi, [rsi + r15*2]
    *(bytes<0>*)<sym> = t637;

    // 0x180cfaaa4: add r9d, r8d
    *(bytes<0>*)<sym> = t638;

    // 0x180cfaaa7: and esi, r8d
    *(bytes<0>*)<sym> = t639;

    // 0x180cfaaad: add esi, esi
    *(bytes<0>*)<sym> = t640;

    // 0x180cfaab2: sub r9d, esi
    *(bytes<0>*)<sym> = t641;

    // 0x180cfaab5: mov esi, r11d
    *(bytes<0>*)<sym> = t626;

    // 0x180cfaab8: shr esi, 0x1b
    *(bytes<0>*)<sym> = t642;

    // 0x180cfaabb: and esi, 7
    *(bytes<0>*)<sym> = t643;

    // 0x180cfaabe: mov r8d, r11d
    *(bytes<0>*)<sym> = t626;

    // 0x180cfaac1: shr r8d, 0x17
    *(bytes<0>*)<sym> = t644;

    // 0x180cfaac5: xor r8d, esi
    *(bytes<0>*)<sym> = t645;

    // 0x180cfaac8: xor r8d, ebx
    *(bytes<0>*)<sym> = t646;

    // 0x180cfaacb: and edi, 7
    *(bytes<0>*)<sym> = t647;

    // 0x180cfaace: and eax, 7
    *(bytes<0>*)<sym> = t648;

    // 0x180cfaad1: xor eax, edi
    *(bytes<0>*)<sym> = t649;

    // 0x180cfaad3: xor eax, r8d
    *(bytes<0>*)<sym> = t650;

    // 0x180cfaad6: mov esi, r11d
    *(bytes<0>*)<sym> = t626;

    // 0x180cfaad9: shr esi, 6
    *(bytes<0>*)<sym> = t651;

    // 0x180cfaadc: xor esi, edx
    *(bytes<0>*)<sym> = t652;

    // 0x180cfaade: mov edx, r11d
    *(bytes<0>*)<sym> = t626;

    // 0x180cfaae1: shr edx, 0x13
    *(bytes<0>*)<sym> = t653;

    // 0x180cfaae4: and edx, 0xf
    *(bytes<0>*)<sym> = t654;

    // 0x180cfaae7: mov edi, r11d
    *(bytes<0>*)<sym> = t626;

    // 0x180cfaaea: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = t655;
    *(uint8_t*)0x7fff001fecf6 = t656;
    *(uint8_t*)0x7fff001fecf5 = t657;
    *(uint8_t*)0x7fff001fecf4 = t658;
    *(uint8_t*)0x7fff001fecf3 = t659;
    *(uint8_t*)0x7fff001fecf2 = t660;
    *(uint8_t*)0x7fff001fecf1 = t661;
    *(uint64_t*)0x7fff001fecf0 = v5602;

    // 0x180cfaaf1: shr edi, 0x1a
    *(bytes<0>*)<sym> = t662;

    // 0x180cfaaf4: and edi, 0xf
    *(bytes<0>*)<sym> = t663;

    // 0x180cfaaf7: xor edi, edx
    *(bytes<0>*)<sym> = t664;

    // 0x180cfaaf9: xor edi, esi
    *(bytes<0>*)<sym> = t665;

    // 0x180cfaafb: mov edx, r11d
    *(bytes<0>*)<sym> = t626;

    // 0x180cfaafe: shr edx, 0x1c
    *(bytes<0>*)<sym> = t666;

    // 0x180cfab01: and ecx, 0x3ff
    *(bytes<0>*)<sym> = t667;

    // 0x180cfab07: xor ecx, edx
    *(bytes<0>*)<sym> = t668;

    // 0x180cfab09: xor ecx, edi
    *(bytes<0>*)<sym> = t669;

    // 0x180cfab11: and ecx, edx
    *(bytes<0>*)<sym> = t670;

    // 0x180cfab1d: and r14d, edx
    *(bytes<0>*)<sym> = t671;

    // 0x180cfab20: and r9d, edx
    *(bytes<0>*)<sym> = t672;

    // 0x180cfab2b: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v6030;

    // 0x180cfab3b: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v6047;

    // 0x180cfab45: cmp r14d, r9d
    *(bytes<0>*)<sym> = t673;

    // 0x180cfab4c: cmp r14d, esi
    *(bytes<0>*)<sym> = t674;

    // 0x180cfab52: sub eax, ecx
    *(bytes<0>*)<sym> = t675;

    // 0x180cfab54: shl eax, 0x11
    *(bytes<0>*)<sym> = t676;

    // 0x180cfab57: sub r9d, edi
    *(bytes<0>*)<sym> = t677;

    // 0x180cfab5a: lea r14d, [r9 + rax]
    *(bytes<0>*)<sym> = t678;

    // 0x180cfab5e: add r14d, 0xe5117b8e
    *(bytes<0>*)<sym> = t679;

    // 0x180cfabc9: mov qword ptr [rbp - 0x158], r8
    *(uint64_t*)0x7fff001fecd8 = v6219;

    // 0x180cfac10: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v6308;

    // 0x180cfac43: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x562377b90810478f;

    // 0x180cfac5d: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v6253;

    // 0x180cfac83: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v6356;

    // 0x180cfac93: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x50e76be2cad3d90b;

    // 0x180cfac9c: mov dword ptr [rbp - 0xb4], r13d
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x180cfacdc: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x4ab4ca832cfabdf5;

    // 0x180cface7: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x180cfacf9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6575;

    // 0x180cfad04: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v6607;

    // 0x180cfad28: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v6635;

    // 0x180cfad35: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6656;

    // 0x180cfad4f: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v5293;

    // 0x180cfadc5: mov qword ptr [rbp - 0x160], rdi
    *(uint64_t*)0x7fff001fecd0 = v6830;

    // 0x180cfae24: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6934;

    // 0x180cfae49: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x803d03e34f757fdd;

    // 0x180cfae50: mov qword ptr [rbp - 0x148], r15
    *(uint64_t*)0x7fff001fece8 = v6990;

    // 0x180cfae90: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd5c52f3a4c7494af;

    // 0x180cfaed3: mov qword ptr [rcx + r12], r10
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v7121;

    // 0x180cfaef6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x3c57693d67331d24;

    // 0x180cfaeff: mov dword ptr [rbp - 0xac], ecx
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x180cfaf42: mov dword ptr [r14 + rdi], ecx
    *(uint32_t*)0x7fff001fed60 = 0x9c7adabe;

    // 0x180cfaf6a: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7315;

    // 0x180cfaff7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7474;

    // 0x180cfb00f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x51ffea5bcb547c18;

    // 0x180cfb019: mov dword ptr [rbp - 0x80], r8d
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180cfb063: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf4799b62da723e7b;

    // 0x180cfb076: mov dword ptr [rbp - 0xa4], ebx
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x180cfb0b4: movups xmmword ptr [r13 + rcx], xmm0
    *(uint128_t*)0x7fff001fed60 = 0x8d9cf8b117588104;

    // 0x180cfb0ce: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6acb539ef345863f;

    // 0x180cfb0db: mov dword ptr [rbp - 0xa8], r8d
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180cfb11b: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v7819;

    // 0x180cfb1ab: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v8008;

    // 0x180cfb1c4: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v8036;

    // 0x180cfb1d5: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v8067;

    // 0x180cfb1dc: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v7766;

    // 0x180cfb229: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v7987;

    // 0x180cfb247: mov edi, r10d
    *(bytes<0>*)<sym> = t680;

    // 0x180cfb24a: shr edi, cl
    *(bytes<0>*)<sym> = t681;

    // 0x180cfb24c: xor edi, r10d
    *(bytes<0>*)<sym> = t682;

    // 0x180cfb25b: shl r8d, cl
    *(bytes<0>*)<sym> = t683;

    // 0x180cfb261: xor r8d, edi
    *(bytes<0>*)<sym> = t684;

    // 0x180cfb27b: shr edi, cl
    *(bytes<0>*)<sym> = t685;

    // 0x180cfb280: xor edi, r8d
    *(bytes<0>*)<sym> = t686;

    // 0x180cfb285: shr esi, 0x1f
    *(bytes<0>*)<sym> = t687;

    // 0x180cfb291: shl edi, cl
    *(bytes<0>*)<sym> = t688;

    // 0x180cfb293: or edi, esi
    *(bytes<0>*)<sym> = t689;

    // 0x180cfb2b4: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v8388;

    // 0x180cfb34a: or r12d, r8d
    *(bytes<0>*)<sym> = t690;

    // 0x180cfb34d: cmp rsi, rcx
    *(bytes<0>*)<sym> = v8585;

    // 0x180cfb350: adc r9d, r8d
    *(bytes<0>*)<sym> = t691;

    // 0x180cfb356: cmp rsi, rdx
    *(bytes<0>*)<sym> = v8585;

    // 0x180cfb359: sbb r9d, r12d
    *(bytes<0>*)<sym> = t692;

    // 0x180cfb36a: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fee40 = v8667;

    // 0x180cfb396: mov qword ptr [r15 + 0x38], rax
    *(uint64_t*)0x7fff001fee78 = v8259;

    // 0x180cfb39a: mov qword ptr [r15 + 0x78], rdi
    *(uint64_t*)0x7fff001feeb8 = v8541;

    // 0x180cfb3df: mov r8d, r10d
    *(bytes<0>*)<sym> = t680;

    // 0x180cfb3e2: shr r8d, cl
    *(bytes<0>*)<sym> = t693;

    // 0x180cfb3ec: xor r8d, r10d
    *(bytes<0>*)<sym> = t694;

    // 0x180cfb404: shl r11d, cl
    *(bytes<0>*)<sym> = t695;

    // 0x180cfb412: xor r11d, r8d
    *(bytes<0>*)<sym> = t696;

    // 0x180cfb421: shr r8d, cl
    *(bytes<0>*)<sym> = t697;

    // 0x180cfb424: xor r8d, r11d
    *(bytes<0>*)<sym> = t698;

    // 0x180cfb43a: and r8d, eax
    *(bytes<0>*)<sym> = t699;

    // 0x180cfb460: cmp r10, rcx
    *(bytes<0>*)<sym> = t700;

    // 0x180cfb466: cmp rcx, rax
    *(bytes<0>*)<sym> = t701;

    // 0x180cfb469: sbb edx, 0
    *(bytes<0>*)<sym> = t702;

    // 0x180cfb495: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t703;
    *(uint8_t*)0x7fff001feec6 = t704;
    *(uint8_t*)0x7fff001feec5 = t705;
    *(uint8_t*)0x7fff001feec4 = t706;
    *(uint8_t*)0x7fff001feec3 = t707;
    *(uint8_t*)0x7fff001feec2 = t708;
    *(uint8_t*)0x7fff001feec1 = t709;
    *(uint64_t*)0x7fff001feec0 = v9105;

    // 0x180cfb4ba: mov qword ptr [r15 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t710;
    *(uint8_t*)0x7fff001fef0e = t711;
    *(uint8_t*)0x7fff001fef0d = t712;
    *(uint8_t*)0x7fff001fef0c = t713;
    *(uint8_t*)0x7fff001fef0b = t714;
    *(uint8_t*)0x7fff001fef0a = t715;
    *(uint8_t*)0x7fff001fef09 = t716;
    *(uint64_t*)0x7fff001fef08 = v9149;

    // 0x180cfb4d9: mov qword ptr [r15 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t717;
    *(uint8_t*)0x7fff001fef36 = t718;
    *(uint8_t*)0x7fff001fef35 = t719;
    *(uint8_t*)0x7fff001fef34 = t720;
    *(uint8_t*)0x7fff001fef33 = t721;
    *(uint8_t*)0x7fff001fef32 = t722;
    *(uint8_t*)0x7fff001fef31 = t723;
    *(uint64_t*)0x7fff001fef30 = v9184;

    // 0x180cfb4f8: mov qword ptr [r15 + 0x120], rcx
    *(uint64_t*)0x7fff001fef60 = v9219;

    // 0x180cfb522: mov qword ptr [r15 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t724;
    *(uint8_t*)0x7fff001fef7e = t725;
    *(uint8_t*)0x7fff001fef7d = t726;
    *(uint8_t*)0x7fff001fef7c = t727;
    *(uint8_t*)0x7fff001fef7b = t728;
    *(uint8_t*)0x7fff001fef7a = t729;
    *(uint8_t*)0x7fff001fef79 = t730;
    *(uint64_t*)0x7fff001fef78 = v9259;

    // 0x180cfb5aa: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9394;

    // 0x180cfb5b7: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9416;

    // 0x180cfb5de: mov qword ptr [r15 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v9491;

    // 0x180cfb5e5: mov qword ptr [r15 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v9483;

    // 0x180cfb69e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t731;
    *(uint8_t*)0x7fff001fee1e = t732;
    *(uint8_t*)0x7fff001fee1d = t733;
    *(uint8_t*)0x7fff001fee1c = t734;
    *(uint8_t*)0x7fff001fee1b = t735;
    *(uint8_t*)0x7fff001fee1a = t736;
    *(uint8_t*)0x7fff001fee19 = t737;
    *(uint64_t*)0x7fff001fee18 = v9719;

    // 0x180cfb73b: mov qword ptr [r12 + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v9663;

    // 0x180cfb759: mov qword ptr [r12 + 0x178], r11
    *(uint8_t*)0x7fff001fefbf = t738;
    *(uint8_t*)0x7fff001fefbe = t739;
    *(uint8_t*)0x7fff001fefbd = t740;
    *(uint8_t*)0x7fff001fefbc = t741;
    *(uint8_t*)0x7fff001fefbb = t742;
    *(uint8_t*)0x7fff001fefba = t743;
    *(uint8_t*)0x7fff001fefb9 = t744;
    *(uint64_t*)0x7fff001fefb8 = v9958;

    // 0x180cfb785: mov qword ptr [r12 + 0x188], rdi
    *(uint64_t*)0x7fff001fefc8 = v10037;

    // 0x180cfb78d: mov qword ptr [r12 + 0x180], rcx
    *(uint64_t*)0x7fff001fefc0 = v10029;

    // 0x180cfb801: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10167;

    // 0x1803b5cd8: call 0x180011a72
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x5c;
    *(uint64_t*)0x7fff001feff8 = 0x1803b5cdd;

    // 0x180011a72: push r15
    *(uint8_t*)0x7fff001feff7 = t745;
    *(uint8_t*)0x7fff001feff6 = t746;
    *(uint8_t*)0x7fff001feff5 = t747;
    *(uint8_t*)0x7fff001feff4 = t748;
    *(uint8_t*)0x7fff001feff3 = t749;
    *(uint8_t*)0x7fff001feff2 = t750;
    *(uint8_t*)0x7fff001feff1 = t751;
    *(uint64_t*)0x7fff001feff0 = v10408;

    // 0x180011a74: push r14
    *(uint8_t*)0x7fff001fefef = t752;
    *(uint8_t*)0x7fff001fefee = t753;
    *(uint8_t*)0x7fff001fefed = t754;
    *(uint8_t*)0x7fff001fefec = t755;
    *(uint8_t*)0x7fff001fefeb = t756;
    *(uint8_t*)0x7fff001fefea = t757;
    *(uint8_t*)0x7fff001fefe9 = t758;
    *(uint64_t*)0x7fff001fefe8 = v10412;

    // 0x180011a76: push r13
    *(uint8_t*)0x7fff001fefe7 = t759;
    *(uint8_t*)0x7fff001fefe6 = t760;
    *(uint8_t*)0x7fff001fefe5 = t761;
    *(uint8_t*)0x7fff001fefe4 = t762;
    *(uint8_t*)0x7fff001fefe3 = t763;
    *(uint8_t*)0x7fff001fefe2 = t764;
    *(uint8_t*)0x7fff001fefe1 = t765;
    *(uint64_t*)0x7fff001fefe0 = v10432;

    // 0x180011a78: push r12
    *(uint64_t*)0x7fff001fefd8 = v10422;

    // 0x180011a7a: push rsi
    *(uint64_t*)0x7fff001fefd0 = v10428;

    // 0x180011a7b: push rdi
    *(uint8_t*)0x7fff001fefcf = t766;
    *(uint8_t*)0x7fff001fefce = t767;
    *(uint8_t*)0x7fff001fefcd = t768;
    *(uint8_t*)0x7fff001fefcc = t769;
    *(uint8_t*)0x7fff001fefcb = t770;
    *(uint8_t*)0x7fff001fefca = t771;
    *(uint8_t*)0x7fff001fefc9 = t772;
    *(uint64_t*)0x7fff001fefc8 = v10386;

    // 0x180011a7c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t773;
    *(uint8_t*)0x7fff001fefc6 = t774;
    *(uint8_t*)0x7fff001fefc5 = t775;
    *(uint8_t*)0x7fff001fefc4 = t776;
    *(uint8_t*)0x7fff001fefc3 = t777;
    *(uint8_t*)0x7fff001fefc2 = t778;
    *(uint8_t*)0x7fff001fefc1 = t779;
    *(uint64_t*)0x7fff001fefc0 = v10442;

    // 0x180011a7d: push rbx
    *(uint8_t*)0x7fff001fefbf = t780;
    *(uint8_t*)0x7fff001fefbe = t781;
    *(uint8_t*)0x7fff001fefbd = t782;
    *(uint8_t*)0x7fff001fefbc = t783;
    *(uint8_t*)0x7fff001fefbb = t784;
    *(uint8_t*)0x7fff001fefba = t785;
    *(uint8_t*)0x7fff001fefb9 = t786;
    *(uint64_t*)0x7fff001fefb8 = v10420;

    // 0x180011ade: mov qword ptr [rsp + 0x40], r9
    *(uint8_t*)0x7fff001fefb7 = t787;
    *(uint8_t*)0x7fff001fefb6 = t788;
    *(uint8_t*)0x7fff001fefb5 = t789;
    *(uint8_t*)0x7fff001fefb4 = t790;
    *(uint8_t*)0x7fff001fefb3 = t791;
    *(uint8_t*)0x7fff001fefb2 = t792;
    *(uint8_t*)0x7fff001fefb1 = t793;
    *(uint64_t*)0x7fff001fefb0 = v10414;

    // 0x180011aff: cmp rbx, rcx
    *(bytes<0>*)<sym> = v10570;

    // 0x180011b02: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fefa0 = v10392;

    // 0x180011b07: mov qword ptr [rsp + 0x28], rdx
    *(uint64_t*)0x7fff001fef98 = v10670;

    // 0x180011c7d: mov qword ptr [r8 + 0x10], rdx
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint64_t*)0x7fff001ff190 = v10670;

    // 0x180011c8b: cmp rbp, rdi
    *(bytes<0>*)<sym> = t794;

    // 0x180011c9c: imul r12d, r15d
    *(bytes<0>*)<sym> = t795;

    // 0x180011ca0: xor eax, r12d
    *(bytes<0>*)<sym> = t796;

    // 0x180011cb1: call 0x180291f30
    *(uint64_t*)0x7fff001fef68 = 0x180011cb6;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x180011cbb: mov word ptr [rsi + rax*2], 0
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint8_t*)0x7fff001ff180 = 0x0;
    *(uint16_t*)0x7fff001ff180 = 0x0;

    // 0x1803b5ce5: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x5c;
    *(uint64_t*)0x7fff001fee38 = 0x1803b5cea;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t797;
    *(uint8_t*)0x7fff001fee4e = t798;
    *(uint8_t*)0x7fff001fee4d = t799;
    *(uint8_t*)0x7fff001fee4c = t800;
    *(uint8_t*)0x7fff001fee4b = t801;
    *(uint8_t*)0x7fff001fee4a = t802;
    *(uint8_t*)0x7fff001fee49 = t803;
    *(uint64_t*)0x7fff001fee48 = v10831;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v10815;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v10900;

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
    *(uint64_t*)0x7fff001fee78 = v10764;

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
    *(uint64_t*)0x7fff001fee28 = v10914;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t804;
    *(uint8_t*)0x7fff001fee26 = t805;
    *(uint8_t*)0x7fff001fee25 = t806;
    *(uint8_t*)0x7fff001fee24 = t807;
    *(uint8_t*)0x7fff001fee23 = t808;
    *(uint8_t*)0x7fff001fee22 = t809;
    *(uint8_t*)0x7fff001fee21 = t810;
    *(uint64_t*)0x7fff001fee20 = v10825;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v11025;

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
    *(uint64_t*)0x7fff001feeb8 = v10760;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t811;
    *(uint8_t*)0x7fff001feec6 = t812;
    *(uint8_t*)0x7fff001feec5 = t813;
    *(uint8_t*)0x7fff001feec4 = t814;
    *(uint8_t*)0x7fff001feec3 = t815;
    *(uint8_t*)0x7fff001feec2 = t816;
    *(uint8_t*)0x7fff001feec1 = t817;
    *(uint64_t*)0x7fff001feec0 = v10762;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0xcd;
    *(uint8_t*)0x7fff001feece = 0x44;
    *(uint8_t*)0x7fff001feecd = 0x19;
    *(uint8_t*)0x7fff001feecc = 0xf4;
    *(uint8_t*)0x7fff001feecb = 0x91;
    *(uint8_t*)0x7fff001feeca = 0x5f;
    *(uint8_t*)0x7fff001feec9 = 0x21;
    *(uint64_t*)0x7fff001feec8 = v10576;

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
    *(uint8_t*)0x7fff001feee7 = t818;
    *(uint8_t*)0x7fff001feee6 = t819;
    *(uint8_t*)0x7fff001feee5 = t820;
    *(uint8_t*)0x7fff001feee4 = t821;
    *(uint8_t*)0x7fff001feee3 = t822;
    *(uint8_t*)0x7fff001feee2 = t823;
    *(uint8_t*)0x7fff001feee1 = t824;
    *(uint64_t*)0x7fff001feee0 = v10846;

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
    *(uint8_t*)0x7fff001feeff = t825;
    *(uint8_t*)0x7fff001feefe = t826;
    *(uint8_t*)0x7fff001feefd = t827;
    *(uint8_t*)0x7fff001feefc = t828;
    *(uint8_t*)0x7fff001feefb = t829;
    *(uint8_t*)0x7fff001feefa = t830;
    *(uint8_t*)0x7fff001feef9 = t831;
    *(uint64_t*)0x7fff001feef8 = v10843;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v11041;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v11189;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v10794;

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
    *(uint8_t*)0x7fff001fef37 = t832;
    *(uint8_t*)0x7fff001fef36 = t833;
    *(uint8_t*)0x7fff001fef35 = t834;
    *(uint8_t*)0x7fff001fef34 = t835;
    *(uint8_t*)0x7fff001fef33 = t836;
    *(uint8_t*)0x7fff001fef32 = t837;
    *(uint8_t*)0x7fff001fef31 = t838;
    *(uint64_t*)0x7fff001fef30 = v11038;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v10837;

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
    *(uint64_t*)0x7fff001fef60 = v10834;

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
    *(uint8_t*)0x7fff001fef7f = t839;
    *(uint8_t*)0x7fff001fef7e = t840;
    *(uint8_t*)0x7fff001fef7d = t841;
    *(uint8_t*)0x7fff001fef7c = t842;
    *(uint8_t*)0x7fff001fef7b = t843;
    *(uint8_t*)0x7fff001fef7a = t844;
    *(uint8_t*)0x7fff001fef79 = t845;
    *(uint64_t*)0x7fff001fef78 = v10840;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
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
    *(uint64_t*)0x7fff001fefb0 = v11202;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t846;
    *(uint8_t*)0x7fff001fefbe = t847;
    *(uint8_t*)0x7fff001fefbd = t848;
    *(uint8_t*)0x7fff001fefbc = t849;
    *(uint8_t*)0x7fff001fefbb = t850;
    *(uint8_t*)0x7fff001fefba = t851;
    *(uint8_t*)0x7fff001fefb9 = t852;
    *(uint64_t*)0x7fff001fefb8 = v10828;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x80;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v10780;

    // 0x1803b5cf4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v11468;

    // 0x180f24d20: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v11501;

    // 0x180f24d31: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11522;

    // 0x18074a73e: push rbp
    *(uint8_t*)0x7fff001fee37 = t846;
    *(uint8_t*)0x7fff001fee36 = t847;
    *(uint8_t*)0x7fff001fee35 = t848;
    *(uint8_t*)0x7fff001fee34 = t849;
    *(uint8_t*)0x7fff001fee33 = t850;
    *(uint8_t*)0x7fff001fee32 = t851;
    *(uint8_t*)0x7fff001fee31 = t852;
    *(uint64_t*)0x7fff001fee30 = v10828;

    // 0x18074a778: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4358a5ff5d0eb759;

    // 0x18074a78b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4358a5ff5d0eb75a;

    // 0x18074a795: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v11629;

    // 0x18074a7a0: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v11585;

    // 0x18074a853: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t853;
    *(uint8_t*)0x7fff001fedf6 = t854;
    *(uint8_t*)0x7fff001fedf5 = t855;
    *(uint8_t*)0x7fff001fedf4 = t856;
    *(uint8_t*)0x7fff001fedf3 = t857;
    *(uint8_t*)0x7fff001fedf2 = t858;
    *(uint8_t*)0x7fff001fedf1 = t859;
    *(uint64_t*)0x7fff001fedf0 = v11768;

    // 0x18074a87c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t860;
    *(uint8_t*)0x7fff001fedfe = t861;
    *(uint8_t*)0x7fff001fedfd = t862;
    *(uint8_t*)0x7fff001fedfc = t863;
    *(uint8_t*)0x7fff001fedfb = t864;
    *(uint8_t*)0x7fff001fedfa = t865;
    *(uint8_t*)0x7fff001fedf9 = t866;
    *(uint64_t*)0x7fff001fedf8 = v11813;

    // 0x18074a8ce: cmp r10, rcx
    *(bytes<0>*)<sym> = t867;

    // 0x18074a8d5: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v12017;

    // 0x18074a8e4: and eax, ebx
    *(bytes<0>*)<sym> = t868;

    // 0x18074a8e6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t869;
    *(uint8_t*)0x7fff001fed9e = t870;
    *(uint8_t*)0x7fff001fed9d = t871;
    *(uint8_t*)0x7fff001fed9c = t872;
    *(uint8_t*)0x7fff001fed9b = t873;
    *(uint8_t*)0x7fff001fed9a = t874;
    *(uint8_t*)0x7fff001fed99 = t875;
    *(uint64_t*)0x7fff001fed98 = v12035;

    // 0x18074a900: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t876;
    *(uint8_t*)0x7fff001fecfe = t877;
    *(uint8_t*)0x7fff001fecfd = t878;
    *(uint8_t*)0x7fff001fecfc = t879;
    *(uint8_t*)0x7fff001fecfb = t880;
    *(uint8_t*)0x7fff001fecfa = t881;
    *(uint8_t*)0x7fff001fecf9 = t882;
    *(uint64_t*)0x7fff001fecf8 = v12059;

    // 0x18074a90c: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v12078;

    // 0x18074a915: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v12091;

    // 0x18074a921: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t883;
    *(uint8_t*)0x7fff001fed1e = t884;
    *(uint8_t*)0x7fff001fed1d = t885;
    *(uint8_t*)0x7fff001fed1c = t886;
    *(uint8_t*)0x7fff001fed1b = t887;
    *(uint8_t*)0x7fff001fed1a = t888;
    *(uint8_t*)0x7fff001fed19 = t889;
    *(uint64_t*)0x7fff001fed18 = v12104;

    // 0x18074a930: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint64_t*)0x7fff001fed08 = v12117;

    // 0x18074a93f: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t890;
    *(uint8_t*)0x7fff001fed06 = t891;
    *(uint8_t*)0x7fff001fed05 = t892;
    *(uint8_t*)0x7fff001fed04 = t893;
    *(uint8_t*)0x7fff001fed03 = t894;
    *(uint8_t*)0x7fff001fed02 = t895;
    *(uint8_t*)0x7fff001fed01 = t896;
    *(uint64_t*)0x7fff001fed00 = v12130;

    // 0x18074a956: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v12145;

    // 0x18074a965: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t897;
    *(uint8_t*)0x7fff001fed7e = t898;
    *(uint8_t*)0x7fff001fed7d = t899;
    *(uint8_t*)0x7fff001fed7c = t900;
    *(uint8_t*)0x7fff001fed7b = t901;
    *(uint8_t*)0x7fff001fed7a = t902;
    *(uint8_t*)0x7fff001fed79 = t903;
    *(uint64_t*)0x7fff001fed78 = v12158;

    // 0x18074a976: mov qword ptr [rcx + rsi], rdi
    *(uint64_t*)0x7fff001fecf0 = v11716;

    // 0x18074a9d3: mov qword ptr [rsi + rcx], rdi
    *(uint64_t*)0x7fff001fecf0 = v12250;

    // 0x18074aa15: mov word ptr [rsi + rcx], ax
    *(uint16_t*)0x7fff001fecf0 = 0x7466;

    // 0x18074aa6b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v12406;

    // 0x18074ab83: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v12735;

    // 0x18074aba0: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v12402;

    // 0x18074aba7: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18074abae: cmp r9, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074abd5: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xa1;
    *(uint8_t*)0x7fff001feda6 = 0x6b;
    *(uint8_t*)0x7fff001feda5 = 0x43;
    *(uint8_t*)0x7fff001feda4 = 0x1a;
    *(uint64_t*)0x7fff001feda0 = v12344;

    // 0x18074ac42: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v11464;

    // 0x18074acb0: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v12946;

    // 0x18074ad3f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v13299;

    // 0x18074ad5e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v13353;

    // 0x18074ad9d: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v13436;

    // 0x18074adcb: cmp rcx, rax
    *(bytes<0>*)<sym> = v13470;

    // 0x18074addb: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v13509;

    // 0x18074ae0a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v13542;

    // 0x18074ae36: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v13627;

    // 0x18074ae84: cmp r14, rbx
    *(bytes<0>*)<sym> = v13617;

    // 0x18074aec8: cmp r14, rbx
    *(bytes<0>*)<sym> = v13845;

    // 0x18074aef8: cmp rsi, rax
    *(bytes<0>*)<sym> = v13906;

    // 0x18074af1a: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v13969;

    // 0x18074af26: cmp r13, rcx
    *(bytes<0>*)<sym> = v13969;

    // 0x18074af32: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v14019;

    // 0x18074af40: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v14039;

    // 0x18074af51: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v14073;

    // 0x18074af5a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v14091;

    // 0x18074af5e: cmp rdx, rcx
    *(bytes<0>*)<sym> = v14073;

    // 0x18074af64: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v14117;

    // 0x18074b0ac: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v14505;

    // 0x18074b0b5: cmp esi, edx
    *(bytes<0>*)<sym> = 0xe0000008;

    // 0x18074b0d9: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x18074b13a: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14702;

    // 0x18074b141: mov qword ptr [rbp - 0xe8], r13
    *(uint64_t*)0x7fff001fed48 = v14717;

    // 0x18074b26e: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v15096;

    // 0x18074b39d: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v15427;

    // 0x18074b3a8: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v15444;

    // 0x18074b3f4: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v15538;

    // 0x18074b42a: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v15600;

    // 0x18074b438: mov qword ptr [rbp - 0xf0], r14
    *(uint64_t*)0x7fff001fed40 = v15629;

    // 0x18074b467: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v15695;

    // 0x18074b4aa: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v15790;

    // 0x18074b4b5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t904;
    *(uint8_t*)0x7fff001fedde = t905;
    *(uint8_t*)0x7fff001feddd = t906;
    *(uint8_t*)0x7fff001feddc = t907;
    *(uint8_t*)0x7fff001feddb = t908;
    *(uint8_t*)0x7fff001fedda = t909;
    *(uint8_t*)0x7fff001fedd9 = t910;
    *(uint64_t*)0x7fff001fedd8 = v15807;

    // 0x18074b4d7: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x18074b4e9: cmp rsi, r10
    *(bytes<0>*)<sym> = v15849;

    // 0x18074b527: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074b52d: cmp rcx, rsi
    *(bytes<0>*)<sym> = v15950;

    // 0x18074b54f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t911;
    *(uint8_t*)0x7fff001fedce = t912;
    *(uint8_t*)0x7fff001fedcd = t913;
    *(uint8_t*)0x7fff001fedcc = t914;
    *(uint8_t*)0x7fff001fedcb = t873;
    *(uint8_t*)0x7fff001fedca = t874;
    *(uint8_t*)0x7fff001fedc9 = t875;
    *(uint64_t*)0x7fff001fedc8 = v16031;

    // 0x18074b59b: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v16088;

    // 0x18074b5a4: cmp eax, edx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18074b5ab: cmp edi, edx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18074b5c8: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074b5dc: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074b633: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074b63c: cmp eax, r15d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18074b667: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074b6c6: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v16660;

    // 0x18074b6de: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v16681;

    // 0x18074b6ef: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v16701;

    // 0x18074b74f: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074b758: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074b78f: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074b796: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074b7ab: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074b7b7: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074b82f: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t915;
    *(uint8_t*)0x7fff001fedee = t916;
    *(uint8_t*)0x7fff001feded = t917;
    *(uint8_t*)0x7fff001fedec = t918;
    *(uint8_t*)0x7fff001fedeb = t919;
    *(uint8_t*)0x7fff001fedea = t920;
    *(uint8_t*)0x7fff001fede9 = t921;
    *(uint64_t*)0x7fff001fede8 = v17198;

    // 0x18074b867: cmp rax, qword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = v17258;

    // 0x18074b87c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v17290;

    // 0x18074b8c8: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v17360;

    // 0x18074b9e2: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t922;
    *(uint8_t*)0x7fff001fee46 = t923;
    *(uint8_t*)0x7fff001fee45 = t924;
    *(uint8_t*)0x7fff001fee44 = t925;
    *(uint8_t*)0x7fff001fee43 = t926;
    *(uint8_t*)0x7fff001fee42 = t927;
    *(uint8_t*)0x7fff001fee41 = t928;
    *(uint64_t*)0x7fff001fee40 = v17819;

    // 0x18074b9ec: mov qword ptr [rcx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v17832;

    // 0x18074b9f4: mov qword ptr [rcx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t929;
    *(uint8_t*)0x7fff001feebe = t930;
    *(uint8_t*)0x7fff001feebd = t931;
    *(uint8_t*)0x7fff001feebc = t932;
    *(uint8_t*)0x7fff001feebb = t933;
    *(uint8_t*)0x7fff001feeba = t934;
    *(uint8_t*)0x7fff001feeb9 = t935;
    *(uint64_t*)0x7fff001feeb8 = v17845;

    // 0x18074b9f8: mov qword ptr [rcx + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t936;
    *(uint8_t*)0x7fff001feec6 = t937;
    *(uint8_t*)0x7fff001feec5 = t938;
    *(uint8_t*)0x7fff001feec4 = t939;
    *(uint8_t*)0x7fff001feec3 = t940;
    *(uint8_t*)0x7fff001feec2 = t941;
    *(uint8_t*)0x7fff001feec1 = t942;
    *(uint64_t*)0x7fff001feec0 = v17572;

    // 0x18074b9ff: mov qword ptr [rcx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x29;
    *(uint8_t*)0x7fff001fef09 = 0x1f;
    *(uint64_t*)0x7fff001fef08 = v17800;

    // 0x18074ba18: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t943;
    *(uint8_t*)0x7fff001fee1e = t944;
    *(uint8_t*)0x7fff001fee1d = t945;
    *(uint8_t*)0x7fff001fee1c = t946;
    *(uint8_t*)0x7fff001fee1b = t947;
    *(uint8_t*)0x7fff001fee1a = t948;
    *(uint8_t*)0x7fff001fee19 = t949;
    *(uint64_t*)0x7fff001fee18 = v17892;

    // 0x18074ba6a: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t950;
    *(uint8_t*)0x7fff001fedee = t951;
    *(uint8_t*)0x7fff001feded = t952;
    *(uint8_t*)0x7fff001fedec = t953;
    *(uint8_t*)0x7fff001fedeb = t954;
    *(uint8_t*)0x7fff001fedea = t955;
    *(uint8_t*)0x7fff001fede9 = t956;
    *(uint64_t*)0x7fff001fede8 = v17968;

    // 0x18074ba92: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t957;
    *(uint8_t*)0x7fff001fed96 = t958;
    *(uint8_t*)0x7fff001fed95 = t959;
    *(uint8_t*)0x7fff001fed94 = t960;
    *(uint8_t*)0x7fff001fed93 = t961;
    *(uint8_t*)0x7fff001fed92 = t962;
    *(uint8_t*)0x7fff001fed91 = t963;
    *(uint64_t*)0x7fff001fed90 = v18024;

    // 0x18074bac2: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t964;
    *(uint8_t*)0x7fff001fee26 = t965;
    *(uint8_t*)0x7fff001fee25 = t966;
    *(uint8_t*)0x7fff001fee24 = t967;
    *(uint8_t*)0x7fff001fee23 = t968;
    *(uint8_t*)0x7fff001fee22 = t969;
    *(uint8_t*)0x7fff001fee21 = t970;
    *(uint64_t*)0x7fff001fee20 = v18083;

    // 0x18074bb1d: mov qword ptr [r9 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t971;
    *(uint8_t*)0x7fff001fef36 = t972;
    *(uint8_t*)0x7fff001fef35 = t973;
    *(uint8_t*)0x7fff001fef34 = t974;
    *(uint8_t*)0x7fff001fef33 = t975;
    *(uint8_t*)0x7fff001fef32 = t976;
    *(uint8_t*)0x7fff001fef31 = t977;
    *(uint64_t*)0x7fff001fef30 = v18176;

    // 0x18074bb79: mov qword ptr [r9 + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v18290;

    // 0x18074bbb0: mov qword ptr [r13 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t978;
    *(uint8_t*)0x7fff001fefb6 = t979;
    *(uint8_t*)0x7fff001fefb5 = t980;
    *(uint8_t*)0x7fff001fefb4 = t981;
    *(uint8_t*)0x7fff001fefb3 = t982;
    *(uint8_t*)0x7fff001fefb2 = t983;
    *(uint8_t*)0x7fff001fefb1 = t984;
    *(uint64_t*)0x7fff001fefb0 = v18379;

    // 0x18074bbcb: mov qword ptr [r13 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t985;
    *(uint8_t*)0x7fff001fefbe = t986;
    *(uint8_t*)0x7fff001fefbd = t987;
    *(uint8_t*)0x7fff001fefbc = t988;
    *(uint8_t*)0x7fff001fefbb = t989;
    *(uint8_t*)0x7fff001fefba = t990;
    *(uint8_t*)0x7fff001fefb9 = t991;
    *(uint64_t*)0x7fff001fefb8 = v18414;

    // 0x18074bc13: mov qword ptr [r13 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0x79;
    *(uint8_t*)0x7fff001fefde = 0x51;
    *(uint8_t*)0x7fff001fefdd = 0xf3;
    *(uint8_t*)0x7fff001fefdc = 0x12;
    *(uint8_t*)0x7fff001fefdb = 0x63;
    *(uint8_t*)0x7fff001fefda = 0x3;
    *(uint8_t*)0x7fff001fefd9 = 0x24;
    *(uint64_t*)0x7fff001fefd8 = v18481;

    // 0x180dd7ec7: push rbp
    *(uint8_t*)0x7fff001fee37 = t992;
    *(uint8_t*)0x7fff001fee36 = t993;
    *(uint8_t*)0x7fff001fee35 = t994;
    *(uint8_t*)0x7fff001fee34 = t995;
    *(uint8_t*)0x7fff001fee33 = t996;
    *(uint8_t*)0x7fff001fee32 = t997;
    *(uint8_t*)0x7fff001fee31 = t998;
    *(uint64_t*)0x7fff001fee30 = v18588;

    // 0x180dd7ef6: cmp r13, rax
    *(bytes<0>*)<sym> = 0xef18295f0a346504;

    // 0x180dd7efc: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v18638;

    // 0x180dd7f0c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xef18295f0a346503;

    // 0x180dd7f15: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v18668;

    // 0x180dd7f28: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc7bf16486d0c5bd8;

    // 0x180dd7f2e: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v18700;

    // 0x180dd7fcf: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v18875;

    // 0x180dd8008: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t999;
    *(uint8_t*)0x7fff001fed46 = t1000;
    *(uint8_t*)0x7fff001fed45 = t1001;
    *(uint8_t*)0x7fff001fed44 = t1002;
    *(uint8_t*)0x7fff001fed43 = t1003;
    *(uint8_t*)0x7fff001fed42 = t1004;
    *(uint8_t*)0x7fff001fed41 = t1005;
    *(uint64_t*)0x7fff001fed40 = v18857;

    // 0x180dd8022: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v18975;

    // 0x180dd803f: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t1006;
    *(uint8_t*)0x7fff001fed96 = t1007;
    *(uint8_t*)0x7fff001fed95 = t1008;
    *(uint8_t*)0x7fff001fed94 = t1009;
    *(uint8_t*)0x7fff001fed93 = t1010;
    *(uint8_t*)0x7fff001fed92 = t1011;
    *(uint8_t*)0x7fff001fed91 = t1012;
    *(uint64_t*)0x7fff001fed90 = v18892;

    // 0x180dd8075: cmp r10, rcx
    *(bytes<0>*)<sym> = t1013;

    // 0x180dd807c: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v19090;

    // 0x180dd808d: and r8d, esi
    *(bytes<0>*)<sym> = t1014;

    // 0x180dd80cf: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t1015;
    *(uint8_t*)0x7fff001fec96 = t1016;
    *(uint8_t*)0x7fff001fec95 = t1017;
    *(uint8_t*)0x7fff001fec94 = t1018;
    *(uint8_t*)0x7fff001fec93 = t1019;
    *(uint8_t*)0x7fff001fec92 = t1020;
    *(uint8_t*)0x7fff001fec91 = t1021;
    *(uint64_t*)0x7fff001fec90 = v19194;

    // 0x180dd80db: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = t1022;
    *(uint8_t*)0x7fff001fec3e = t1023;
    *(uint8_t*)0x7fff001fec3d = t1024;
    *(uint8_t*)0x7fff001fec3c = t1025;
    *(uint8_t*)0x7fff001fec3b = t1026;
    *(uint8_t*)0x7fff001fec3a = t1027;
    *(uint8_t*)0x7fff001fec39 = t1028;
    *(uint64_t*)0x7fff001fec38 = v19207;

    // 0x180dd80e7: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v19220;

    // 0x180dd80f3: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x7f;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xb6;
    *(uint64_t*)0x7fff001fec98 = v19233;

    // 0x180dd80ff: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t1029;
    *(uint8_t*)0x7fff001fed26 = t1030;
    *(uint8_t*)0x7fff001fed25 = t1031;
    *(uint8_t*)0x7fff001fed24 = t1032;
    *(uint8_t*)0x7fff001fed23 = t1033;
    *(uint8_t*)0x7fff001fed22 = t1034;
    *(uint8_t*)0x7fff001fed21 = t1035;
    *(uint64_t*)0x7fff001fed20 = v19246;

    // 0x180dd810e: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t1036;
    *(uint8_t*)0x7fff001fecf6 = t1037;
    *(uint8_t*)0x7fff001fecf5 = t1038;
    *(uint8_t*)0x7fff001fecf4 = t1039;
    *(uint8_t*)0x7fff001fecf3 = t1040;
    *(uint8_t*)0x7fff001fecf2 = t1041;
    *(uint8_t*)0x7fff001fecf1 = t1042;
    *(uint64_t*)0x7fff001fecf0 = v19259;

    // 0x180dd811d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t1043;
    *(uint8_t*)0x7fff001fed6e = t1044;
    *(uint8_t*)0x7fff001fed6d = t1045;
    *(uint8_t*)0x7fff001fed6c = t1046;
    *(uint8_t*)0x7fff001fed6b = t1047;
    *(uint8_t*)0x7fff001fed6a = t1048;
    *(uint8_t*)0x7fff001fed69 = t1049;
    *(uint64_t*)0x7fff001fed68 = v19272;

    // 0x180dd812c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1050;
    *(uint8_t*)0x7fff001fedee = t1051;
    *(uint8_t*)0x7fff001feded = t1052;
    *(uint8_t*)0x7fff001fedec = t1053;
    *(uint8_t*)0x7fff001fedeb = t1054;
    *(uint8_t*)0x7fff001fedea = t1055;
    *(uint8_t*)0x7fff001fede9 = t1056;
    *(uint64_t*)0x7fff001fede8 = v19285;

    // 0x180dd8138: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x80;
    *(uint8_t*)0x7fff001fecba = 0x29;
    *(uint8_t*)0x7fff001fecb9 = 0x1f;
    *(uint64_t*)0x7fff001fecb8 = v19298;

    // 0x180dd8147: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x60;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x4;
    *(uint64_t*)0x7fff001fecb0 = v19311;

    // 0x180dd8156: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v19324;

    // 0x180dd8165: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t1057;
    *(uint8_t*)0x7fff001fed76 = t1058;
    *(uint8_t*)0x7fff001fed75 = t1059;
    *(uint8_t*)0x7fff001fed74 = t1060;
    *(uint8_t*)0x7fff001fed73 = t1061;
    *(uint8_t*)0x7fff001fed72 = t1062;
    *(uint8_t*)0x7fff001fed71 = t1063;
    *(uint64_t*)0x7fff001fed70 = v19337;

    // 0x180dd8174: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v19350;

    // 0x180dd8183: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v19363;

    // 0x180dd819a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t1064;
    *(uint8_t*)0x7fff001fed8e = t1065;
    *(uint8_t*)0x7fff001fed8d = t1066;
    *(uint8_t*)0x7fff001fed8c = t1067;
    *(uint8_t*)0x7fff001fed8b = t1068;
    *(uint8_t*)0x7fff001fed8a = t1069;
    *(uint8_t*)0x7fff001fed89 = t1070;
    *(uint64_t*)0x7fff001fed88 = v19378;

    // 0x180dd81ab: mov qword ptr [r8 + rdi], r15
    *(uint8_t*)0x7fff001fec87 = t1006;
    *(uint8_t*)0x7fff001fec86 = t1007;
    *(uint8_t*)0x7fff001fec85 = t1008;
    *(uint8_t*)0x7fff001fec84 = t1009;
    *(uint8_t*)0x7fff001fec83 = t1010;
    *(uint8_t*)0x7fff001fec82 = t1011;
    *(uint8_t*)0x7fff001fec81 = t1012;
    *(uint64_t*)0x7fff001fec80 = v18892;

    // 0x180dd81d3: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v19131;

    // 0x180dd8211: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001fec87 = t1071;
    *(uint8_t*)0x7fff001fec86 = t1072;
    *(uint8_t*)0x7fff001fec85 = t1073;
    *(uint8_t*)0x7fff001fec84 = t1074;
    *(uint8_t*)0x7fff001fec83 = t1075;
    *(uint8_t*)0x7fff001fec82 = t1076;
    *(uint8_t*)0x7fff001fec81 = t1077;
    *(uint64_t*)0x7fff001fec80 = v19511;

    // 0x180dd823d: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t1078;
    *(uint8_t*)0x7fff001fedf6 = t1079;
    *(uint8_t*)0x7fff001fedf5 = t1080;
    *(uint8_t*)0x7fff001fedf4 = t1081;
    *(uint8_t*)0x7fff001fedf3 = t1082;
    *(uint8_t*)0x7fff001fedf2 = t1083;
    *(uint8_t*)0x7fff001fedf1 = t1084;
    *(uint64_t*)0x7fff001fedf0 = v19123;

    // 0x180dd824b: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v18615;

    // 0x180dd827f: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001fec87 = t1085;
    *(uint8_t*)0x7fff001fec86 = t1086;
    *(uint8_t*)0x7fff001fec85 = t1087;
    *(uint8_t*)0x7fff001fec84 = t1088;
    *(uint8_t*)0x7fff001fec83 = t1089;
    *(uint8_t*)0x7fff001fec82 = t1090;
    *(uint8_t*)0x7fff001fec81 = t1091;
    *(uint64_t*)0x7fff001fec80 = v19645;

    // 0x180dd82b9: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v19552;

    // 0x180dd82cd: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v19692;

    // 0x180dd8327: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = t1092;
    *(uint8_t*)0x7fff001fecce = t1093;
    *(uint8_t*)0x7fff001feccd = t1094;
    *(uint8_t*)0x7fff001feccc = t1095;
    *(uint8_t*)0x7fff001feccb = t1096;
    *(uint8_t*)0x7fff001fecca = t1097;
    *(uint8_t*)0x7fff001fecc9 = t1098;
    *(uint64_t*)0x7fff001fecc8 = v19376;

    // 0x180dd835e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v19904;

    // 0x180dd8396: mov qword ptr [rbp - 0x200], r12
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x7f;
    *(uint8_t*)0x7fff001fec34 = 0xff;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x1f;
    *(uint8_t*)0x7fff001fec31 = 0xee;
    *(uint64_t*)0x7fff001fec30 = v18433;

    // 0x180dd83dd: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x6a;
    *(uint8_t*)0x7fff001fecfe = 0xb5;
    *(uint8_t*)0x7fff001fecfd = 0xb7;
    *(uint8_t*)0x7fff001fecfc = 0x40;
    *(uint8_t*)0x7fff001fecfb = 0xc6;
    *(uint8_t*)0x7fff001fecfa = 0x5f;
    *(uint8_t*)0x7fff001fecf9 = 0x19;
    *(uint64_t*)0x7fff001fecf8 = v20046;

    // 0x180dd83f1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x4a;
    *(uint8_t*)0x7fff001fed06 = 0x37;
    *(uint8_t*)0x7fff001fed05 = 0xa7;
    *(uint8_t*)0x7fff001fed04 = 0xab;
    *(uint8_t*)0x7fff001fed03 = 0xfc;
    *(uint8_t*)0x7fff001fed02 = 0x38;
    *(uint8_t*)0x7fff001fed01 = 0x79;
    *(uint64_t*)0x7fff001fed00 = v20066;

    // 0x180dd83f8: add qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t1099;
    *(uint8_t*)0x7fff001fed8e = t1100;
    *(uint8_t*)0x7fff001fed8d = t1101;
    *(uint8_t*)0x7fff001fed8c = t1102;
    *(uint8_t*)0x7fff001fed8b = t1103;
    *(uint8_t*)0x7fff001fed8a = t1104;
    *(uint8_t*)0x7fff001fed89 = t1105;
    *(uint64_t*)0x7fff001fed88 = t1106;

    // 0x180dd841c: cmp r13, rax
    *(bytes<0>*)<sym> = t1107;

    // 0x180dd8422: mov r12d, ecx
    *(bytes<0>*)<sym> = t1108;

    // 0x180dd8425: mov dword ptr [rbp - 0x120], ecx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = t1108;

    // 0x180dd8435: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec4f = t1109;
    *(uint8_t*)0x7fff001fec4e = t1110;
    *(uint8_t*)0x7fff001fec4d = t1111;
    *(uint8_t*)0x7fff001fec4c = t1112;
    *(uint8_t*)0x7fff001fec4b = t1113;
    *(uint8_t*)0x7fff001fec4a = t1114;
    *(uint8_t*)0x7fff001fec49 = t1115;
    *(uint64_t*)0x7fff001fec48 = v19929;

    // 0x180dd8457: mov qword ptr [r11 + r10], rbx
    *(uint8_t*)0x7fff001fec87 = t1116;
    *(uint8_t*)0x7fff001fec86 = t1117;
    *(uint8_t*)0x7fff001fec85 = t1118;
    *(uint8_t*)0x7fff001fec84 = t1119;
    *(uint8_t*)0x7fff001fec83 = t1120;
    *(uint8_t*)0x7fff001fec82 = t1121;
    *(uint8_t*)0x7fff001fec81 = t1122;
    *(uint64_t*)0x7fff001fec80 = v19875;

    // 0x180dd8462: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t1123;
    *(uint8_t*)0x7fff001fec56 = t1124;
    *(uint8_t*)0x7fff001fec55 = t1125;
    *(uint8_t*)0x7fff001fec54 = t1126;
    *(uint8_t*)0x7fff001fec53 = t1127;
    *(uint8_t*)0x7fff001fec52 = t1128;
    *(uint8_t*)0x7fff001fec51 = t1129;
    *(uint64_t*)0x7fff001fec50 = v20029;

    // 0x180dd8478: cmp r15, rax
    *(bytes<0>*)<sym> = t1130;

    // 0x180dd847e: mov ebx, ecx
    *(bytes<0>*)<sym> = t1131;

    // 0x180dd8480: mov dword ptr [rbp - 0x128], ecx
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = t1131;

    // 0x180dd84b1: and esi, r12d
    *(bytes<0>*)<sym> = t1132;

    // 0x180dd84c3: cmp r11, rax
    *(bytes<0>*)<sym> = t1133;

    // 0x180dd84c9: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v20355;

    // 0x180dd84e4: and esi, ecx
    *(bytes<0>*)<sym> = t1134;

    // 0x180dd85f5: movdqu xmmword ptr [rcx + r11], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x9a8ceca46d7a05b4;

    // 0x180dd86af: mov qword ptr [rbp - 0x1f0], r9
    *(uint8_t*)0x7fff001fec47 = 0xb5;
    *(uint8_t*)0x7fff001fec46 = 0x65;
    *(uint8_t*)0x7fff001fec45 = 0x14;
    *(uint8_t*)0x7fff001fec44 = 0x99;
    *(uint8_t*)0x7fff001fec43 = 0x74;
    *(uint8_t*)0x7fff001fec42 = 0x95;
    *(uint8_t*)0x7fff001fec41 = 0xe8;
    *(uint64_t*)0x7fff001fec40 = v20891;

    // 0x180dd86d7: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x7fff001fec87 = t1135;
    *(uint8_t*)0x7fff001fec86 = t1136;
    *(uint8_t*)0x7fff001fec85 = t1137;
    *(uint8_t*)0x7fff001fec84 = t1138;
    *(uint8_t*)0x7fff001fec83 = t1139;
    *(uint8_t*)0x7fff001fec82 = t1140;
    *(uint8_t*)0x7fff001fec81 = t1141;
    *(uint64_t*)0x7fff001fec80 = v20933;

    // 0x180dd875a: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t1142;
    *(uint8_t*)0x7fff001fed7e = t1143;
    *(uint8_t*)0x7fff001fed7d = t1144;
    *(uint8_t*)0x7fff001fed7c = t1145;
    *(uint8_t*)0x7fff001fed7b = t1146;
    *(uint8_t*)0x7fff001fed7a = t1147;
    *(uint8_t*)0x7fff001fed79 = t1148;
    *(uint64_t*)0x7fff001fed78 = v20389;

    // 0x180dd87fb: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint64_t*)0x7fff001ff080 = v21268;

    // 0x180dd88fa: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint64_t*)0x7fff001ff088 = v21548;

    // 0x180dd8945: mov word ptr [rdi + rax], cx
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint16_t*)0x7fff001ff070 = 0x0;

    // 0x180dd8a71: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x79;
    *(uint8_t*)0x7fff001fed9e = 0x51;
    *(uint8_t*)0x7fff001fed9d = 0xf3;
    *(uint8_t*)0x7fff001fed9c = 0x12;
    *(uint8_t*)0x7fff001fed9b = 0x63;
    *(uint8_t*)0x7fff001fed9a = 0x3;
    *(uint8_t*)0x7fff001fed99 = 0x24;
    *(uint64_t*)0x7fff001fed98 = v20861;

    // 0x180dd8a98: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22007;

    // 0x180dd8aae: mov qword ptr [rbp - 0xe8], r13
    *(uint64_t*)0x7fff001fed48 = v22038;

    // 0x180dd8aba: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v22058;

    // 0x180dd8ad4: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8ae7: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x180dd8af9: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8b0c: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8b6f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v22355;

    // 0x180dd8bcc: mov dword ptr [rbp - 0x190], edx
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x180dd8bdd: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22470;

    // 0x180dd8be7: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v22516;

    // 0x180dd8bf7: cmp esi, edi
    *(bytes<0>*)<sym> = 0xff000008;

    // 0x180dd8c12: cmp eax, esi
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x180dd8c34: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0xff;
    *(uint8_t*)0x7fff001fee06 = 0xff;
    *(uint8_t*)0x7fff001fee05 = 0xff;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0xff;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0xff;
    *(uint64_t*)0x7fff001fee00 = v22659;

    // 0x180dd8c3d: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v21695;

    // 0x180dd8c4f: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v22701;

    // 0x180dd8c57: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v22719;

    // 0x180dd8c73: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v22766;

    // 0x180dd8c84: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xec;
    *(uint64_t*)0x7fff001fed50 = v22806;

    // 0x180dd8ca5: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v22835;

    // 0x180dd8cbb: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v22874;

    // 0x180dd8cc8: mov dword ptr [rbp - 0x60], r9d
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180dd8ce3: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x180dd8cf9: mov dword ptr [rbp - 0x188], r9d
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x180dd8d03: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x180dd8d18: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8d1e: mov dword ptr [rbp - 0x90], edi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180dd8d2d: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8d3a: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v23098;

    // 0x180dd8d45: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v22938;

    // 0x180dd8d6f: mov qword ptr [rbp - 0x1c0], rbx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v23096;

    // 0x180dd8d79: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v23195;

    // 0x180dd8d89: mov dword ptr [rbp - 0x18c], edx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x180dd8d98: cmp esi, r15d
    *(bytes<0>*)<sym> = 0xffe;

    // 0x180dd8da5: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v23253;

    // 0x180dd8dbe: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v23305;

    // 0x180dd8dcc: shr dword ptr [rbp - 0x68], 0xc
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180dd8dd6: mov dword ptr [rbp - 0x184], eax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x180dd8df9: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8e0d: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8e37: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8e8c: cmp ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8e92: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8e9e: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8ea4: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8ee0: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v23732;

    // 0x180dd8ef6: cmp esi, dword ptr [rbp - 0x4c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8f07: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v23809;

    // 0x180dd8f0d: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v23791;

    // 0x180dd8f1a: cmp r9d, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8f26: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v23866;

    // 0x180dd8f2c: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8f53: cmp dword ptr [rbp - 0x50], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8f59: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd8f5d: mov dword ptr [rbp - 0x50], ebx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180dd8f62: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v23962;
```
