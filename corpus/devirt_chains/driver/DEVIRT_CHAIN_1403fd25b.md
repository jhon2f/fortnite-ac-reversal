# Devirtualized pseudocode — chain driver_1403fd25b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fd25b` |
| seed | `0x844614624436ea2b` |
| insns_emulated | `4000` |
| expected_insns | `1420` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18641a7b6c146bf7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1349 |
| raw mem_writes | 6421 |
| stmts after lifting | 7770 |
| constant-only writes before fold | 6637 |
| constant-only writes after fold  | 6637 |
| byte-stores coalesced | 141 |
| stmts killed by DCE | 5917 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xadbc0fa3cdf2123f
   rdx = 0x18641a7b6c145881
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x18641a7b6c146bf9
```

## CSE common sub-expressions

```
    t1 = (v3695 ^ v3693)
    t2 = (v3697 * v3693)
    t3 = (v3708 >> 0x3c)
    t4 = (v3717 >> 0x20)
    t5 = (v3719 >> (zext<64>(extract<7:0>(v3710)) & 0x3f))
    t6 = (v3735 ^ v3733)
    t7 = (v3737 * v3733)
    t8 = (v3748 >> 0x3c)
    t9 = (v3757 >> 0x20)
   t10 = (v3759 >> (zext<64>(extract<7:0>(v3750)) & 0x3f))
   t11 = (v3726 ^ v3704)
   t12 = (v3773 * v3693)
   t13 = (v3766 ^ v3744)
   t14 = (v3784 * v3733)
   t15 = (v3791 ^ v3780)
   t16 = (v3802 ^ v3795)
   t17 = (v3824 ^ v3811)
   t18 = (v3826 * v3811)
   t19 = (v3837 >> 0x3c)
   t20 = (v3846 >> 0x20)
   t21 = (v3848 >> (zext<64>(extract<7:0>(v3839)) & 0x3f))
   t22 = (v3855 ^ v3833)
   t23 = (v3862 * v3811)
   t24 = (v3869 ^ v3780)
   t25 = (v3891 ^ v3873)
   t26 = (v3691 ^ v3900)
   t27 = (v3902 * v3900)
   t28 = (v3913 >> 0x3c)
   t29 = (v3922 >> 0x20)
   t30 = (v3924 >> (zext<64>(extract<7:0>(v3915)) & 0x3f))
   t31 = (v3893 | v3804)
   t32 = (v3931 ^ v3909)
   t33 = (v3945 * v3900)
   t34 = (v3952 ^ v3780)
   t35 = (v3963 ^ v3956)
   t36 = (v3965 | v3938)
   t37 = concat(0x0, ((v4019 == 1) ? 0x1 : 0x0))
   t38 = (v4937 & v4933)
   t39 = (v4939 + v4939)
   t40 = (v4935 + v4954)
   t41 = (v4956 - v4946)
   t42 = (v4976 & v4974)
   t43 = (v4958 & v4974)
   t44 = (v5005 >> 0x26)
   t45 = (v5014 >> 0x25)
   t46 = zext<?>(v5034)
   t47 = zext<?>(v5050)
   t48 = zext<?>(v5064)
   t49 = (v4960 & v5003)
   t50 = zext<?>(v5088)
   t51 = zext<?>(v5097)
   t52 = (v5098 << 0x26)
   t53 = (v5106 | v5073)
   t54 = (v5194 & v5192)
   t55 = (v5196 + v5196)
   t56 = (v5192 + v4935)
   t57 = (v5211 - v5203)
   t58 = (v5221 & v5237)
   t59 = zext<?>(v5248)
   t60 = zext<?>(v5251)
   t61 = (v5223 & v5237)
   t62 = concat(0x0, (((~(v5275) & ~(v5279)) == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v5283)
   t64 = zext<?>(v5301)
   t65 = zext<?>(v5304)
   t66 = zext<?>(v5313)
   t67 = zext<?>(v5322)
   t68 = (v5323 << 0x26)
   t69 = (v5331 | v5259)
   t70 = (v5423 & v5219)
   t71 = (v5425 + v5425)
   t72 = (v5440 + v5219)
   t73 = (v5442 - v5432)
   t74 = (v5450 & v5464)
   t75 = zext<?>(v5473)
   t76 = zext<?>(v5476)
   t77 = zext<?>(v5494)
   t78 = zext<?>(v5497)
   t79 = (v5452 & v5464)
   t80 = zext<?>(v5521)
   t81 = zext<?>(v5530)
   t82 = (v5531 << 0x26)
   t83 = (v5539 | v5506)
   t84 = (v5631 & v5219)
   t85 = (v5633 + v5633)
   t86 = (v5219 + v5648)
   t87 = (v5650 - v5640)
   t88 = (v5652 & v5464)
   t89 = zext<?>(v5686)
   t90 = zext<?>(v5689)
   t91 = (v5654 & v5464)
   t92 = concat(0x0, (((~(v5713) & ~(v5717)) == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v5721)
   t94 = zext<?>(v5737)
   t95 = zext<?>(v5740)
   t96 = zext<?>(v5749)
   t97 = zext<?>(v5758)
   t98 = (v5759 << 0x26)
   t99 = (v5767 | v5697)
  t100 = (v5848 & v5219)
  t101 = (v5856 + v5856)
  t102 = (v5219 + v5873)
  t103 = (v5883 + 0x11def3ff)
  t104 = (v5885 - v5871)
  t105 = (v5893 & v5918)
  t106 = zext<?>(v5929)
  t107 = zext<?>(v5932)
  t108 = zext<?>(v5950)
  t109 = zext<?>(v5953)
  t110 = (v5895 & v5918)
  t111 = zext<?>(v5977)
  t112 = zext<?>(v5986)
  t113 = (v5987 << 0x26)
  t114 = (v5995 | v5962)
  t115 = (v5629 & v6083)
  t116 = (v6085 + v6085)
  t117 = (v6083 + v6100)
  t118 = (v6102 - v6092)
  t119 = (v6104 & v5918)
  t120 = zext<?>(v6136)
  t121 = zext<?>(v6139)
  t122 = zext<?>(v6155)
  t123 = zext<?>(v6158)
  t124 = (v6106 & v5918)
  t125 = zext<?>(v6182)
  t126 = zext<?>(v6191)
  t127 = (v6192 << 0x26)
  t128 = (v6200 | v6167)
  t129 = (v6330 & v6332)
  t130 = (v6334 + v6334)
  t131 = (v6349 + v6332)
  t132 = (v6351 - v6341)
  t133 = (v6359 & v5918)
  t134 = zext<?>(v6399)
  t135 = zext<?>(v6415)
  t136 = (v6361 & v5918)
  t137 = zext<?>(v6439)
  t138 = zext<?>(v6463)
  t139 = (v6464 << 0x26)
  t140 = (v6472 | v6424)
  t141 = (v8029 ^ v8027)
  t142 = (v8031 * v8027)
  t143 = (v8042 >> 0x3c)
  t144 = (v8051 >> 0x20)
  t145 = (v8053 >> (zext<64>(extract<7:0>(v8044)) & 0x3f))
  t146 = (v8060 ^ v8038)
  t147 = (v8077 * v8027)
  t148 = (v8084 ^ v3780)
  t149 = (v8139 + v8131)
  t150 = (v8210 * v8212)
  t151 = (v8212 - v8218)
  t152 = (v8214 - v8218)
  t153 = (v8393 - v8395)
  t154 = -(v8395)
  t155 = (v8420 - v8414)
  t156 = (v8397 - v8414)
  t157 = (v8414 + v8395)
  t158 = (v8506 - v8499)
  t159 = (v8516 + v8508)
  t160 = (v8552 - v8528)
  t161 = (v8568 + v8560)
  t162 = (v8518 - v8528)
  t163 = (v8528 + v8499)
  t164 = (v8614 + v8606)
  t165 = concat(extract<63:8>(v8821), 0x0)
  t166 = zext<?>(v8850)
  t167 = (v9026 - v9028)
  t168 = -(v9042)
  t169 = (v9143 - v9092)
  t170 = (v9226 - v9228)
  t171 = (v9244 - v9228)
  t172 = (v9248 - v9238)
  t173 = (v9264 + v9256)
  t174 = (v9238 + v9228)
  t175 = (v9230 - v9238)
  t176 = (v9411 - v9409)
  t177 = (v9461 + v9413)
  t178 = (v9551 - v9409)
  t179 = (v9579 + v9571)
  t180 = extract<63:56>(v2048)
  t181 = extract<55:48>(v2048)
  t182 = extract<47:40>(v2048)
  t183 = extract<39:32>(v2048)
  t184 = extract<31:24>(v2048)
  t185 = extract<23:16>(v2048)
  t186 = extract<15:8>(v2048)
  t187 = extract<63:56>(v2050)
  t188 = extract<55:48>(v2050)
  t189 = extract<47:40>(v2050)
  t190 = extract<39:32>(v2050)
  t191 = extract<31:24>(v2050)
  t192 = extract<23:16>(v2050)
  t193 = extract<15:8>(v2050)
  t194 = extract<63:56>(v2054)
  t195 = extract<55:48>(v2054)
  t196 = extract<47:40>(v2054)
  t197 = extract<39:32>(v2054)
  t198 = extract<31:24>(v2054)
  t199 = extract<23:16>(v2054)
  t200 = extract<15:8>(v2054)
  t201 = extract<63:56>(v2058)
  t202 = extract<55:48>(v2058)
  t203 = extract<47:40>(v2058)
  t204 = extract<39:32>(v2058)
  t205 = extract<31:24>(v2058)
  t206 = extract<23:16>(v2058)
  t207 = extract<15:8>(v2058)
  t208 = extract<63:56>(v2056)
  t209 = extract<55:48>(v2056)
  t210 = extract<47:40>(v2056)
  t211 = extract<39:32>(v2056)
  t212 = extract<31:24>(v2056)
  t213 = extract<23:16>(v2056)
  t214 = extract<15:8>(v2056)
  t215 = extract<63:56>(v2051)
  t216 = extract<55:48>(v2051)
  t217 = extract<47:40>(v2051)
  t218 = extract<39:32>(v2051)
  t219 = extract<31:24>(v2051)
  t220 = extract<23:16>(v2051)
  t221 = extract<15:8>(v2051)
  t222 = extract<63:56>(v2053)
  t223 = extract<55:48>(v2053)
  t224 = extract<47:40>(v2053)
  t225 = extract<39:32>(v2053)
  t226 = extract<31:24>(v2053)
  t227 = extract<23:16>(v2053)
  t228 = extract<15:8>(v2053)
  t229 = extract<63:56>(v2055)
  t230 = extract<55:48>(v2055)
  t231 = extract<47:40>(v2055)
  t232 = extract<39:32>(v2055)
  t233 = extract<31:24>(v2055)
  t234 = extract<23:16>(v2055)
  t235 = extract<15:8>(v2055)
  t236 = extract<63:56>(v2057)
  t237 = extract<55:48>(v2057)
  t238 = extract<47:40>(v2057)
  t239 = extract<39:32>(v2057)
  t240 = extract<31:24>(v2057)
  t241 = extract<23:16>(v2057)
  t242 = extract<15:8>(v2057)
  t243 = extract<63:56>(v2403)
  t244 = extract<55:48>(v2403)
  t245 = extract<47:40>(v2403)
  t246 = extract<39:32>(v2403)
  t247 = extract<31:24>(v2403)
  t248 = extract<23:16>(v2403)
  t249 = extract<15:8>(v2403)
  t250 = extract<63:56>(v2059)
  t251 = extract<55:48>(v2059)
  t252 = extract<47:40>(v2059)
  t253 = extract<39:32>(v2059)
  t254 = extract<31:24>(v2059)
  t255 = extract<23:16>(v2059)
  t256 = extract<15:8>(v2059)
  t257 = extract<63:56>(v2049)
  t258 = extract<55:48>(v2049)
  t259 = extract<47:40>(v2049)
  t260 = extract<39:32>(v2049)
  t261 = extract<31:24>(v2049)
  t262 = extract<23:16>(v2049)
  t263 = extract<15:8>(v2049)
  t264 = extract<63:56>(v3691)
  t265 = extract<55:48>(v3691)
  t266 = extract<47:40>(v3691)
  t267 = extract<39:32>(v3691)
  t268 = extract<31:24>(v3691)
  t269 = extract<23:16>(v3691)
  t270 = extract<15:8>(v3691)
  t271 = extract<63:56>(v3780)
  t272 = extract<55:48>(v3780)
  t273 = extract<47:40>(v3780)
  t274 = extract<39:32>(v3780)
  t275 = extract<31:24>(v3780)
  t276 = extract<23:16>(v3780)
  t277 = extract<15:8>(v3780)
  t278 = extract<63:56>(v4140)
  t279 = extract<55:48>(v4140)
  t280 = extract<47:40>(v4140)
  t281 = extract<39:32>(v4140)
  t282 = extract<31:24>(v4140)
  t283 = extract<23:16>(v4140)
  t284 = extract<15:8>(v4140)
  t285 = extract<63:56>(v4170)
  t286 = extract<55:48>(v4170)
  t287 = extract<47:40>(v4170)
  t288 = extract<39:32>(v4170)
  t289 = extract<31:24>(v4170)
  t290 = extract<23:16>(v4170)
  t291 = extract<15:8>(v4170)
  t292 = extract<63:56>(v4183)
  t293 = extract<55:48>(v4183)
  t294 = extract<47:40>(v4183)
  t295 = extract<39:32>(v4183)
  t296 = extract<31:24>(v4183)
  t297 = extract<23:16>(v4183)
  t298 = extract<15:8>(v4183)
  t299 = extract<63:56>(v4235)
  t300 = extract<55:48>(v4235)
  t301 = extract<47:40>(v4235)
  t302 = extract<39:32>(v4235)
  t303 = extract<31:24>(v4235)
  t304 = extract<23:16>(v4235)
  t305 = extract<15:8>(v4235)
  t306 = extract<63:56>(v4248)
  t307 = extract<55:48>(v4248)
  t308 = extract<47:40>(v4248)
  t309 = extract<39:32>(v4248)
  t310 = extract<31:24>(v4248)
  t311 = extract<23:16>(v4248)
  t312 = extract<15:8>(v4248)
  t313 = extract<63:56>(v4261)
  t314 = extract<55:48>(v4261)
  t315 = extract<47:40>(v4261)
  t316 = extract<39:32>(v4261)
  t317 = extract<31:24>(v4261)
  t318 = extract<23:16>(v4261)
  t319 = extract<15:8>(v4261)
  t320 = extract<63:56>(v4274)
  t321 = extract<55:48>(v4274)
  t322 = extract<47:40>(v4274)
  t323 = extract<39:32>(v4274)
  t324 = extract<31:24>(v4274)
  t325 = extract<23:16>(v4274)
  t326 = extract<15:8>(v4274)
  t327 = extract<63:56>(v4287)
  t328 = extract<55:48>(v4287)
  t329 = extract<47:40>(v4287)
  t330 = extract<39:32>(v4287)
  t331 = extract<31:24>(v4287)
  t332 = extract<23:16>(v4287)
  t333 = extract<15:8>(v4287)
  t334 = extract<63:56>(v4300)
  t335 = extract<55:48>(v4300)
  t336 = extract<47:40>(v4300)
  t337 = extract<39:32>(v4300)
  t338 = extract<31:24>(v4300)
  t339 = extract<23:16>(v4300)
  t340 = extract<15:8>(v4300)
  t341 = extract<63:56>(v4978)
  t342 = extract<55:48>(v4978)
  t343 = extract<47:40>(v4978)
  t344 = extract<39:32>(v4978)
  t345 = extract<31:24>(v4978)
  t346 = extract<23:16>(v4978)
  t347 = extract<15:8>(v4978)
  t348 = extract<63:56>(v5016)
  t349 = extract<55:48>(v5016)
  t350 = extract<47:40>(v5016)
  t351 = extract<39:32>(v5016)
  t352 = extract<31:24>(v5016)
  t353 = extract<23:16>(v5016)
  t354 = extract<15:8>(v5016)
  t355 = (extract<31:0>(v5016) & 0x34c04c7)
  t356 = (v4996 - v4954)
  t357 = extract<31:0>(v5007)
  t358 = extract<63:56>(v5007)
  t359 = extract<55:48>(v5007)
  t360 = extract<47:40>(v5007)
  t361 = extract<39:32>(v5007)
  t362 = extract<31:24>(v5007)
  t363 = extract<23:16>(v5007)
  t364 = extract<15:8>(v5007)
  t365 = (v5050 + zext<?>(v5044))
  t366 = (v4996 - v5073)
  t367 = (v5064 - (v5034 + zext<?>(v5082)))
  t368 = (v5088 + 0x1a60263)
  t369 = extract<63:56>(v5113)
  t370 = extract<55:48>(v5113)
  t371 = extract<47:40>(v5113)
  t372 = extract<39:32>(v5113)
  t373 = extract<31:24>(v5113)
  t374 = extract<23:16>(v5113)
  t375 = extract<15:8>(v5113)
  t376 = extract<31:0>(v5246)
  t377 = (v5248 & 0x34f1ad8)
  t378 = (v5259 - v5239)
  t379 = (extract<31:0>(v5281) | v5251)
  t380 = (v5239 - v5291)
  t381 = (v5301 + zext<?>(v5295))
  t382 = (v5304 - v5283)
  t383 = (v5313 + 0x3a78d6c)
  t384 = extract<63:56>(v5338)
  t385 = extract<55:48>(v5338)
  t386 = extract<47:40>(v5338)
  t387 = extract<39:32>(v5338)
  t388 = extract<31:24>(v5338)
  t389 = extract<23:16>(v5338)
  t390 = extract<15:8>(v5338)
  t391 = (v5473 & 0x2c4efe5)
  t392 = (v5466 - v5291)
  t393 = extract<31:0>(v5492)
  t394 = (v5494 + zext<?>(v5486))
  t395 = (v5466 - v5506)
  t396 = (v5497 - (v5476 + zext<?>(v5515)))
  t397 = (v5521 + 0x36277f2)
  t398 = extract<63:56>(v5546)
  t399 = extract<55:48>(v5546)
  t400 = extract<47:40>(v5546)
  t401 = extract<39:32>(v5546)
  t402 = extract<31:24>(v5546)
  t403 = extract<23:16>(v5546)
  t404 = extract<15:8>(v5546)
  t405 = (v5686 & 0x27522e6)
  t406 = (v5697 - v5679)
  t407 = (extract<31:0>(v5719) | v5689)
  t408 = (v5679 - v5648)
  t409 = (v5737 + zext<?>(v5731))
  t410 = (v5740 - v5721)
  t411 = (v5749 + 0x13a9173)
  t412 = extract<31:0>(v5927)
  t413 = (v5929 & 0x1f627b1)
  t414 = (v5920 - v5875)
  t415 = extract<31:0>(v5948)
  t416 = (v5950 + zext<?>(v5942))
  t417 = (v5920 - v5962)
  t418 = (v5953 - (v5932 + zext<?>(v5971)))
  t419 = (v5977 + 0x2fb13d8)
  t420 = extract<63:56>(v6002)
  t421 = extract<55:48>(v6002)
  t422 = extract<47:40>(v6002)
  t423 = extract<39:32>(v6002)
  t424 = extract<31:24>(v6002)
  t425 = extract<23:16>(v6002)
  t426 = extract<15:8>(v6002)
  t427 = (v6136 & 0x142e8f1)
  t428 = (v6129 - v6100)
  t429 = (v6155 + zext<?>(v6149))
  t430 = (v6129 - v6167)
  t431 = (v6158 - (v6139 + zext<?>(v6176)))
  t432 = (v6182 + 0xa17478)
  t433 = (extract<31:0>(v6397) & 0xe54d65)
  t434 = (v6390 - v4978)
  t435 = (extract<31:0>(v5948) + zext<?>(v6409))
  t436 = (v6390 - v6424)
  t437 = (v6415 - (v6399 + zext<?>(v6433)))
  t438 = extract<63:56>(v5774)
  t439 = extract<55:48>(v5774)
  t440 = extract<47:40>(v5774)
  t441 = extract<39:32>(v5774)
  t442 = extract<31:24>(v5774)
  t443 = extract<23:16>(v5774)
  t444 = extract<15:8>(v5774)
  t445 = (v6439 + 0x72a6b2)
  t446 = extract<63:56>(v6479)
  t447 = extract<55:48>(v6479)
  t448 = extract<47:40>(v6479)
  t449 = extract<39:32>(v6479)
  t450 = extract<31:24>(v6479)
  t451 = extract<23:16>(v6479)
  t452 = extract<15:8>(v6479)
  t453 = extract<63:56>(v7123)
  t454 = extract<55:48>(v7123)
  t455 = extract<47:40>(v7123)
  t456 = extract<39:32>(v7123)
  t457 = extract<31:24>(v7123)
  t458 = extract<23:16>(v7123)
  t459 = extract<15:8>(v7123)
  t460 = extract<63:56>(v6207)
  t461 = extract<55:48>(v6207)
  t462 = extract<47:40>(v6207)
  t463 = extract<39:32>(v6207)
  t464 = extract<31:24>(v6207)
  t465 = extract<23:16>(v6207)
  t466 = extract<15:8>(v6207)
  t467 = extract<63:56>(v7673)
  t468 = extract<55:48>(v7673)
  t469 = extract<47:40>(v7673)
  t470 = extract<39:32>(v7673)
  t471 = extract<31:24>(v7673)
  t472 = extract<23:16>(v7673)
  t473 = extract<15:8>(v7673)
  t474 = extract<63:56>(v7688)
  t475 = extract<55:48>(v7688)
  t476 = extract<47:40>(v7688)
  t477 = extract<39:32>(v7688)
  t478 = extract<31:24>(v7688)
  t479 = extract<23:16>(v7688)
  t480 = extract<15:8>(v7688)
  t481 = extract<63:56>(v8334)
  t482 = extract<55:48>(v8334)
  t483 = extract<47:40>(v8334)
  t484 = extract<39:32>(v8334)
  t485 = extract<31:24>(v8334)
  t486 = extract<23:16>(v8334)
  t487 = extract<15:8>(v8334)
  t488 = extract<63:56>(v8476)
  t489 = extract<55:48>(v8476)
  t490 = extract<47:40>(v8476)
  t491 = extract<39:32>(v8476)
  t492 = extract<31:24>(v8476)
  t493 = extract<23:16>(v8476)
  t494 = extract<15:8>(v8476)
  t495 = extract<63:56>(v8628)
  t496 = extract<55:48>(v8628)
  t497 = extract<47:40>(v8628)
  t498 = extract<39:32>(v8628)
  t499 = extract<31:24>(v8628)
  t500 = extract<23:16>(v8628)
  t501 = extract<15:8>(v8628)
  t502 = extract<63:56>(v8821)
  t503 = extract<55:48>(v8821)
  t504 = extract<47:40>(v8821)
  t505 = extract<39:32>(v8821)
  t506 = extract<31:24>(v8821)
  t507 = extract<23:16>(v8821)
  t508 = extract<15:8>(v8821)
  t509 = extract<31:0>(v8843)
  t510 = extract<63:56>(v9207)
  t511 = extract<55:48>(v9207)
  t512 = extract<47:40>(v9207)
  t513 = extract<39:32>(v9207)
  t514 = extract<31:24>(v9207)
  t515 = extract<23:16>(v9207)
  t516 = extract<15:8>(v9207)
  t517 = extract<63:56>(v9308)
  t518 = extract<55:48>(v9308)
  t519 = extract<47:40>(v9308)
  t520 = extract<39:32>(v9308)
  t521 = extract<31:24>(v9308)
  t522 = extract<23:16>(v9308)
  t523 = extract<15:8>(v9308)
  t524 = extract<63:56>(v9625)
  t525 = extract<55:48>(v9625)
  t526 = extract<47:40>(v9625)
  t527 = extract<39:32>(v9625)
  t528 = extract<31:24>(v9625)
  t529 = extract<23:16>(v9625)
  t530 = extract<15:8>(v9625)
  t531 = extract<63:56>(v10085)
  t532 = extract<55:48>(v10085)
  t533 = extract<47:40>(v10085)
  t534 = extract<39:32>(v10085)
  t535 = extract<31:24>(v10085)
  t536 = extract<23:16>(v10085)
  t537 = extract<15:8>(v10085)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400be3a7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ff7b25: mov rbp, rsp
    rbp = v2770;

    // 0x141ff7b2f: mov r13, r12
    r13 = v2673;

    // 0x141ff7b32: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141ff7b3a: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141ff7b42: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141ff7b99: mov rsi, rdx
    rsi = v2891;

    // 0x141ff7bbb: mov rax, r15
    rax = v2928;

    // 0x141ff7bd5: add rdx, rcx
    rdx = v2960;

    // 0x141ff7be6: mov rsi, rdi
    rsi = v2796;

    // 0x141ff7be9: xor rsi, rax
    rsi = v2987;

    // 0x141ff7bf0: mov rcx, rsi
    rcx = v2998;

    // 0x141ff7bf7: mov r9, rsi
    r9 = v2998;

    // 0x141ff7c04: mov r11, r9
    r11 = v3027;

    // 0x141ff7c11: mov r9, rdi
    r9 = v2796;

    // 0x141ff7c14: xor r9, rsi
    r9 = v3036;

    // 0x141ff7c1b: mov rcx, r9
    rcx = v3047;

    // 0x141ff7c22: mov r10, r9
    r10 = v3047;

    // 0x141ff7c65: mov rsi, rdi
    rsi = v2796;

    // 0x141ff7c68: xor rsi, rax
    rsi = v3126;

    // 0x141ff7c6f: mov rcx, rsi
    rcx = v3148;

    // 0x141ff7c76: mov r9, rsi
    r9 = v3148;

    // 0x141ff7cb6: mov rsi, rdi
    rsi = v2796;

    // 0x141ff7cb9: xor rsi, rax
    rsi = v3234;

    // 0x141ff7cc0: mov rcx, rsi
    rcx = v3245;

    // 0x141ff7cc7: mov r9, rsi
    r9 = v3245;

    // 0x141ff7cdd: mov rbx, rax
    rbx = v3287;

    // 0x141ff7d0c: mov rsi, rcx
    rsi = v3331;

    // 0x141ff7d0f: mov rdx, rcx
    rdx = v3331;

    // 0x141ff7d19: mov rcx, rsi
    rcx = v3346;

    // 0x141ff7d20: mov r9, rsi
    r9 = v3346;

    // 0x141ff7d31: mov r10, r9
    r10 = v3382;

    // 0x141ff7d3e: mov rsi, rdx
    rsi = v3337;

    // 0x141ff7d48: mov rcx, rsi
    rcx = v3399;

    // 0x141ff7d4f: mov r9, rsi
    r9 = v3399;

    // 0x141ff7d69: mov rax, r10
    rax = v3386;

    // 0x141ff7d90: mov r9, rdx
    r9 = v3337;

    // 0x141ff7da1: mov rcx, r9
    rcx = v3517;

    // 0x141ff7da8: mov r10, r9
    r10 = v3517;

    // 0x141ff7de7: mov r10, rdx
    r10 = v3337;

    // 0x141ff7df1: mov rcx, r10
    rcx = v3615;

    // 0x141ff7df8: mov r11, r10
    r11 = v3615;

    // 0x141ff7e27: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141ff7e36: mov r11, rdx
    r11 = v3691;

    // 0x141ff7e39: xor r11, r10
    r11 = t1;

    // 0x141ff7e3c: imul r11, r10
    r11 = t2;

    // 0x141ff7e40: mov rcx, r11
    rcx = v3704;

    // 0x141ff7e43: shr rcx, 0x3c
    rcx = t3;

    // 0x141ff7e47: mov rax, r11
    rax = v3704;

    // 0x141ff7e4a: shr rax, 0x20
    rax = t4;

    // 0x141ff7e4e: shr rax, cl
    rax = t5;

    // 0x141ff7e5b: mov r14, rdx
    r14 = v3691;

    // 0x141ff7e5e: xor r14, rbx
    r14 = t6;

    // 0x141ff7e61: imul r14, rbx
    r14 = t7;

    // 0x141ff7e65: mov rcx, r14
    rcx = v3744;

    // 0x141ff7e68: shr rcx, 0x3c
    rcx = t8;

    // 0x141ff7e6c: mov r12, r14
    r12 = v3744;

    // 0x141ff7e6f: shr r12, 0x20
    r12 = t9;

    // 0x141ff7e73: shr r12, cl
    r12 = t10;

    // 0x141ff7e76: xor rax, r11
    rax = t11;

    // 0x141ff7e79: imul rax, r10
    rax = t12;

    // 0x141ff7e7d: xor r12, r14
    r12 = t13;

    // 0x141ff7e80: imul r12, rbx
    r12 = t14;

    // 0x141ff7e84: xor r12, rax
    r12 = t15;

    // 0x141ff7e91: xor r10, r12
    r10 = t16;

    // 0x141ff7ea5: mov rbx, rdx
    rbx = v3691;

    // 0x141ff7ea8: xor rbx, r11
    rbx = t17;

    // 0x141ff7eab: imul rbx, r11
    rbx = t18;

    // 0x141ff7eaf: mov rcx, rbx
    rcx = v3833;

    // 0x141ff7eb2: shr rcx, 0x3c
    rcx = t19;

    // 0x141ff7eb6: mov r14, rbx
    r14 = v3833;

    // 0x141ff7eb9: shr r14, 0x20
    r14 = t20;

    // 0x141ff7ebd: shr r14, cl
    r14 = t21;

    // 0x141ff7ec0: xor r14, rbx
    r14 = t22;

    // 0x141ff7ec3: imul r14, r11
    r14 = t23;

    // 0x141ff7ec7: xor r14, rax
    r14 = t24;

    // 0x141ff7edb: xor r11, r14
    r11 = t25;

    // 0x141ff7ee8: xor rdx, rbx
    rdx = t26;

    // 0x141ff7eeb: imul rdx, rbx
    rdx = t27;

    // 0x141ff7eef: mov rcx, rdx
    rcx = v3909;

    // 0x141ff7ef2: shr rcx, 0x3c
    rcx = t28;

    // 0x141ff7ef6: mov r12, rdx
    r12 = v3909;

    // 0x141ff7ef9: shr r12, 0x20
    r12 = t29;

    // 0x141ff7efd: shr r12, cl
    r12 = t30;

    // 0x141ff7f00: or r11, r10
    r11 = t31;

    // 0x141ff7f03: xor r12, rdx
    r12 = t32;

    // 0x141ff7f06: imul r12, rbx
    r12 = t33;

    // 0x141ff7f0a: xor r12, rax
    r12 = t34;

    // 0x141ff7f17: xor r10, r12
    r10 = t35;

    // 0x141ff7f1d: mov rax, qword ptr [rbp - 0x60]
    rax = v2861;

    // 0x141ff7f23: mov r12, qword ptr [rbp - 0x18]
    r12 = v3439;

    // 0x141ff7f2c: mov r14, rbx
    r14 = v3987;

    // 0x141ff7f38: or r10, r11
    r10 = t36;

    // 0x141ff7f3b: sete bl
    rbx = t37;

    // 0x141ff7f3e: or rsi, rdi
    rsi = v3602;

    // 0x141ff7f46: mov r11, rax
    r11 = v3974;

    // 0x141ff7f50: mov rdx, rbx
    rdx = v4037;

    // 0x141ff7f53: or rdx, r14
    rdx = v3994;

    // 0x141ff7f5d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2831;

    // 0x141ff7f6e: or r9, rax
    r9 = v4079;

    // 0x141ff7f71: or r9, rdx
    r9 = v4099;

    // 0x141ff7f7e: imul rax, r9
    rax = v4113;

    // 0x141ff7f96: imul rcx, qword ptr [r13 + 0xe8]
    rcx = v2051;

    // 0x141ff7fad: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x141ff7fb8: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x141ff7fc3: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x141ff7fce: mov rsi, qword ptr [r13 + 0xc0]
    rsi = v2390;

    // 0x141ff7ff8: mov rax, qword ptr [r13 + 0xf8]
    rax = v2053;

    // 0x141ff8006: mov rax, qword ptr [r13 + 0x100]
    rax = v2055;

    // 0x141ff8014: mov rax, qword ptr [r13 + 0x120]
    rax = v2057;

    // 0x141ff8022: mov rax, qword ptr [r13 + 0x150]
    rax = v2403;

    // 0x141ff8030: mov rax, qword ptr [r13 + 0x158]
    rax = v2059;

    // 0x141ff803e: mov rax, qword ptr [r13 + 0x170]
    rax = v2049;

    // 0x141ff8056: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2968;

    // 0x141ff806c: mov r13, r8
    r13 = v2798;

    // 0x141ff8072: mov rcx, r15
    rcx = v2928;

    // 0x141ff8085: mov r10, qword ptr [rbp - 0x28]
    r10 = v2891;

    // 0x141ff808d: mov r9, qword ptr [rbp - 0x10]
    r9 = v2794;

    // 0x141ff8094: add rax, r8
    rax = v4369;

    // 0x141ff80df: mov rdx, rdi
    rdx = v4077;

    // 0x141ff80e2: or rdx, r11
    rdx = v4452;

    // 0x141ff80e5: imul rdx, rcx
    rdx = v4444;

    // 0x141ff80e9: mov rdi, r9
    rdi = v4367;

    // 0x141ff8146: imul r8, r12
    r8 = v4544;

    // 0x141ff816a: mov r8, rax
    r8 = v4578;

    // 0x141ff8179: sub rax, rdx
    rax = v4578;

    // 0x141ff817c: add rdx, rcx
    rdx = v4552;

    // 0x141ff8183: mov rcx, r11
    rcx = v4044;

    // 0x141ff820b: mov rsi, rcx
    rsi = v4645;

    // 0x141ff8229: mov r11, r13
    r11 = v4332;

    // 0x141ff8233: mov r15, qword ptr [rbp - 0x20]
    r15 = v4515;

    // 0x141ff8237: mov rax, r15
    rax = v4868;

    // 0x141ff825e: mov r9, qword ptr [rbp - 0x18]
    r9 = v3439;

    // 0x141ff8262: imul r8, r9
    r8 = v4882;

    // 0x141ff8273: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4183;

    // 0x141ff8277: mov rdx, rcx
    rdx = v4935;

    // 0x141ff827a: and rdx, r8
    rdx = t38;

    // 0x141ff827d: add rdx, rdx
    rdx = t39;

    // 0x141ff828a: lea r10, [rcx + r8]
    r10 = t40;

    // 0x141ff828e: mov rbx, r10
    rbx = v4956;

    // 0x141ff8291: sub r10, rdx
    r10 = t41;

    // 0x141ff8298: mov r13, rsi
    r13 = v4823;

    // 0x141ff82a5: mov rsi, rcx
    rsi = v4935;

    // 0x141ff82a8: and rsi, rdx
    rsi = t42;

    // 0x141ff82af: and rbx, rdx
    rbx = t43;

    // 0x141ff82b2: mov rsi, rdx
    rsi = v4974;

    // 0x141ff82b5: mov rdx, rcx
    rdx = v4935;

    // 0x141ff82b8: shr rdx, 0x26
    rdx = t44;

    // 0x141ff82bc: mov r14, rcx
    r14 = v4935;

    // 0x141ff82bf: shr r14, 0x25
    r14 = t45;

    // 0x141ff82c7: and r14d, 0x34c04c7
    r14 = t46;

    // 0x141ff82d1: mov r12d, edx
    r12 = t47;

    // 0x141ff82d8: adc r12d, 0
    r12 = t48;

    // 0x141ff82dc: and r10, rsi
    r10 = t49;

    // 0x141ff82e2: sbb r12d, r14d
    r12 = t50;

    // 0x141ff82e5: add r12d, 0x1a60263
    r12 = t51;

    // 0x141ff82ec: shl r12, 0x26
    r12 = t52;

    // 0x141ff82f0: or r12, r10
    r12 = t53;

    // 0x141ff830b: mov rax, r15
    rax = v4868;

    // 0x141ff832e: imul rbx, r9
    rbx = v5154;

    // 0x141ff833f: mov rbx, rcx
    rbx = v4935;

    // 0x141ff8342: and rbx, r10
    rbx = t54;

    // 0x141ff8345: add rbx, rbx
    rbx = t55;

    // 0x141ff8348: add r10, rcx
    r10 = t56;

    // 0x141ff834b: mov rsi, rcx
    rsi = v4935;

    // 0x141ff834e: mov r14, r10
    r14 = v5211;

    // 0x141ff8351: sub r10, rbx
    r10 = t57;

    // 0x141ff8354: mov r8, r13
    r8 = v4972;

    // 0x141ff8365: and r14, rcx
    r14 = t58;

    // 0x141ff8368: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5016;

    // 0x141ff836c: mov ebx, edi
    rbx = t59;

    // 0x141ff836e: and ebx, 0x34f1ad8
    rbx = t60;

    // 0x141ff8374: and r10, rcx
    r10 = t61;

    // 0x141ff837d: seta r12b
    r12 = t62;

    // 0x141ff8381: or r12d, ebx
    r12 = t63;

    // 0x141ff8384: mov r11, qword ptr [rbp - 0x38]
    r11 = v4978;

    // 0x141ff838b: mov ebx, edx
    rbx = t64;

    // 0x141ff838d: adc ebx, 0
    rbx = t65;

    // 0x141ff8390: sub ebx, r12d
    rbx = t66;

    // 0x141ff8393: add ebx, 0x3a78d6c
    rbx = t67;

    // 0x141ff8399: shl rbx, 0x26
    rbx = t68;

    // 0x141ff839d: or rbx, r10
    rbx = t69;

    // 0x141ff83b5: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4332;

    // 0x141ff83bc: mov rax, r15
    rax = v4868;

    // 0x141ff83cf: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4554;

    // 0x141ff83e3: mov r13, r9
    r13 = v4919;

    // 0x141ff83e6: imul rbx, r9
    rbx = v5381;

    // 0x141ff83f7: and r10, rsi
    r10 = t70;

    // 0x141ff83fa: add r10, r10
    r10 = t71;

    // 0x141ff8407: add rbx, rsi
    rbx = t72;

    // 0x141ff840a: mov r14, rbx
    r14 = v5442;

    // 0x141ff840d: sub rbx, r10
    rbx = t73;

    // 0x141ff841e: and r14, r9
    r14 = t74;

    // 0x141ff8421: mov r10d, edi
    r10 = t75;

    // 0x141ff8424: and r10d, 0x2c4efe5
    r10 = t76;

    // 0x141ff842e: mov r8, qword ptr [rbp - 0x10]
    r8 = v5007;

    // 0x141ff8432: mov r12d, r8d
    r12 = t77;

    // 0x141ff8435: adc r12d, 0
    r12 = t78;

    // 0x141ff8439: and rbx, r9
    rbx = t79;

    // 0x141ff843f: sbb r12d, r10d
    r12 = t80;

    // 0x141ff8442: add r12d, 0x36277f2
    r12 = t81;

    // 0x141ff8449: shl r12, 0x26
    r12 = t82;

    // 0x141ff844d: or r12, rbx
    r12 = t83;

    // 0x141ff8468: mov r14, rcx
    r14 = v5360;

    // 0x141ff846b: mov rax, r15
    rax = v4868;

    // 0x141ff847e: mov rcx, rdx
    rcx = v5389;

    // 0x141ff8491: imul rbx, r13
    rbx = v5589;

    // 0x141ff84aa: and r10, rsi
    r10 = t84;

    // 0x141ff84ad: add r10, r10
    r10 = t85;

    // 0x141ff84ba: lea rbx, [rsi + rdx]
    rbx = t86;

    // 0x141ff84be: mov r13, rbx
    r13 = v5650;

    // 0x141ff84c1: sub rbx, r10
    rbx = t87;

    // 0x141ff84c4: mov r11, qword ptr [rbp - 0x60]
    r11 = v2861;

    // 0x141ff84d0: and r13, r9
    r13 = t88;

    // 0x141ff84d3: mov r10d, edi
    r10 = t89;

    // 0x141ff84d6: and r10d, 0x27522e6
    r10 = t90;

    // 0x141ff84dd: and rbx, r9
    rbx = t91;

    // 0x141ff84e5: seta al
    rax = t92;

    // 0x141ff84e8: or eax, r10d
    rax = t93;

    // 0x141ff84ee: mov r10d, r8d
    r10 = t94;

    // 0x141ff84f1: adc r10d, 0
    r10 = t95;

    // 0x141ff84f5: sub r10d, eax
    r10 = t96;

    // 0x141ff84f8: add r10d, 0x13a9173
    r10 = t97;

    // 0x141ff84ff: shl r10, 0x26
    r10 = t98;

    // 0x141ff8503: or r10, rbx
    r10 = t99;

    // 0x141ff8513: mov rbx, r15
    rbx = v4868;

    // 0x141ff8526: mov rbx, rcx
    rbx = v5597;

    // 0x141ff8539: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3439;

    // 0x141ff853d: imul r14, rdi
    r14 = v5802;

    // 0x141ff8556: and rcx, rsi
    rcx = t100;

    // 0x141ff8559: add rcx, rcx
    rcx = t101;

    // 0x141ff855c: mov r8, rcx
    r8 = v5863;

    // 0x141ff856c: lea r14, [rsi + rcx]
    r14 = t102;

    // 0x141ff8570: add r14, 0x11def3ff
    r14 = t103;

    // 0x141ff8577: mov r13, r14
    r13 = v5885;

    // 0x141ff857a: sub r14, r8
    r14 = t104;

    // 0x141ff858f: and r13, rcx
    r13 = t105;

    // 0x141ff8592: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5016;

    // 0x141ff8596: mov r8d, edx
    r8 = t106;

    // 0x141ff8599: and r8d, 0x1f627b1
    r8 = t107;

    // 0x141ff85a3: mov r9, qword ptr [rbp - 0x10]
    r9 = v5007;

    // 0x141ff85a7: mov eax, r9d
    rax = t108;

    // 0x141ff85aa: adc eax, 0
    rax = t109;

    // 0x141ff85ad: and r14, rcx
    r14 = t110;

    // 0x141ff85b3: sbb eax, r8d
    rax = t111;

    // 0x141ff85b6: add eax, 0x2fb13d8
    rax = t112;

    // 0x141ff85bb: shl rax, 0x26
    rax = t113;

    // 0x141ff85bf: or rax, r14
    rax = t114;

    // 0x141ff85d0: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4332;

    // 0x141ff85d7: mov r8, r15
    r8 = v4868;

    // 0x141ff85fa: imul r13, rdi
    r13 = v6043;

    // 0x141ff8601: mov r14, r8
    r14 = v6073;

    // 0x141ff8604: mov rax, qword ptr [rbp - 0x50]
    rax = v4183;

    // 0x141ff8608: and r12, rax
    r12 = t115;

    // 0x141ff860b: add r12, r12
    r12 = t116;

    // 0x141ff8618: lea r13, [rax + r8]
    r13 = t117;

    // 0x141ff861c: mov rax, r13
    rax = v6102;

    // 0x141ff861f: sub r13, r12
    r13 = t118;

    // 0x141ff862d: and rax, rcx
    rax = t119;

    // 0x141ff8630: mov r12d, edx
    r12 = t120;

    // 0x141ff8633: and r12d, 0x142e8f1
    r12 = t121;

    // 0x141ff863d: mov r14d, r9d
    r14 = t122;

    // 0x141ff8640: adc r14d, 0
    r14 = t123;

    // 0x141ff8644: and r13, rcx
    r13 = t124;

    // 0x141ff864a: sbb r14d, r12d
    r14 = t125;

    // 0x141ff864d: add r14d, 0xa17478
    r14 = t126;

    // 0x141ff8654: shl r14, 0x26
    r14 = t127;

    // 0x141ff8658: or r14, r13
    r14 = t128;

    // 0x141ff8668: mov r12, r15
    r12 = v4868;

    // 0x141ff868b: imul r13, rdi
    r13 = v6235;

    // 0x141ff86af: imul r13, rdi
    r13 = v6292;

    // 0x141ff86d0: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4183;

    // 0x141ff86d4: and rax, rbx
    rax = t129;

    // 0x141ff86d7: add rax, rax
    rax = t130;

    // 0x141ff86e4: add r15, rbx
    r15 = t131;

    // 0x141ff86e7: mov r13, r15
    r13 = v6351;

    // 0x141ff86ea: sub r15, rax
    r15 = t132;

    // 0x141ff86ed: mov rax, qword ptr [rbp - 0x60]
    rax = v2861;

    // 0x141ff86fd: and r13, rcx
    r13 = t133;

    // 0x141ff8700: mov rsi, rdx
    rsi = v5927;

    // 0x141ff8703: and esi, 0xe54d65
    rsi = t134;

    // 0x141ff870d: adc r9d, 0
    r9 = t135;

    // 0x141ff8711: and r15, rcx
    r15 = t136;

    // 0x141ff8717: sbb r9d, esi
    r9 = t137;

    // 0x141ff8721: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5664;

    // 0x141ff8729: add r9d, 0x72a6b2
    r9 = t138;

    // 0x141ff8730: shl r9, 0x26
    r9 = t139;

    // 0x141ff8734: or r9, r15
    r9 = t140;

    // 0x141ff8745: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4317;

    // 0x141ff8749: mov r10, rdi
    r10 = v6499;

    // 0x141ff874c: xor r10, rsi
    r10 = v6497;

    // 0x141ff8753: mov rcx, r10
    rcx = v6510;

    // 0x141ff875a: mov rdx, r10
    rdx = v6510;

    // 0x141ff876e: mov rax, rdi
    rax = v6499;

    // 0x141ff8771: xor rax, r15
    rax = v6539;

    // 0x141ff8778: mov rcx, rax
    rcx = v6550;

    // 0x141ff877f: mov r13, rax
    r13 = v6550;

    // 0x141ff87b1: mov rsi, rdi
    rsi = v6499;

    // 0x141ff87b4: xor rsi, rax
    rsi = v6618;

    // 0x141ff87bb: mov rcx, rsi
    rcx = v6629;

    // 0x141ff87c2: mov r10, rsi
    r10 = v6629;

    // 0x141ff87ed: mov r10, rdi
    r10 = v6499;

    // 0x141ff87f0: xor r10, rsi
    r10 = v6685;

    // 0x141ff87f7: mov rcx, r10
    rcx = v6696;

    // 0x141ff87fe: mov r13, r10
    r13 = v6696;

    // 0x141ff8833: mov rsi, rdi
    rsi = v6499;

    // 0x141ff8836: xor rsi, rax
    rsi = v6768;

    // 0x141ff883d: mov rcx, rsi
    rcx = v6779;

    // 0x141ff8844: mov r13, rsi
    r13 = v6779;

    // 0x141ff8878: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4332;

    // 0x141ff888f: sub rcx, r15
    rcx = v6884;

    // 0x141ff8896: add rcx, r15
    rcx = v6858;

    // 0x141ff88b0: mov r15, rax
    r15 = v6917;

    // 0x141ff88b3: mov rbx, rax
    rbx = v6917;

    // 0x141ff88b6: xor r15, r10
    r15 = v6919;

    // 0x141ff88bd: mov rcx, r15
    rcx = v6932;

    // 0x141ff88c4: mov rdx, r15
    rdx = v6932;

    // 0x141ff88d8: xor rax, rsi
    rax = v6961;

    // 0x141ff88df: mov rcx, rax
    rcx = v6970;

    // 0x141ff88e6: mov r13, rax
    r13 = v6970;

    // 0x141ff8905: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3337;

    // 0x141ff8939: mov rsi, rbx
    rsi = v6923;

    // 0x141ff893c: xor rsi, rax
    rsi = v7068;

    // 0x141ff8943: mov rcx, rsi
    rcx = v7090;

    // 0x141ff894a: mov r10, rsi
    r10 = v7090;

    // 0x141ff895b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5903;

    // 0x141ff895f: mov r9, qword ptr [rbp - 0x70]
    r9 = v6002;

    // 0x141ff8990: mov rsi, rbx
    rsi = v6923;

    // 0x141ff8993: xor rsi, rax
    rsi = v7170;

    // 0x141ff899a: mov rcx, rsi
    rcx = v7181;

    // 0x141ff89a1: mov r9, rsi
    r9 = v7181;

    // 0x141ff89d0: mov r10, r8
    r10 = v7034;

    // 0x141ff89ee: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6114;

    // 0x141ff8a0b: mov rbx, rdx
    rbx = v7348;

    // 0x141ff8a0e: xor rbx, r9
    rbx = v7350;

    // 0x141ff8a15: mov rcx, rbx
    rcx = v7361;

    // 0x141ff8a1c: mov rdi, rbx
    rdi = v7361;

    // 0x141ff8a30: mov rsi, rdx
    rsi = v7348;

    // 0x141ff8a33: xor rsi, rax
    rsi = v7390;

    // 0x141ff8a3a: mov rcx, rsi
    rcx = v7401;

    // 0x141ff8a41: mov r8, rsi
    r8 = v7401;

    // 0x141ff8a60: mov rax, rdi
    rax = v7452;

    // 0x141ff8a63: mov r11, qword ptr [rbp - 0x120]
    r11 = v6898;

    // 0x141ff8a6a: sub rax, r11
    rax = v7470;

    // 0x141ff8a77: mov r14, rdx
    r14 = v7348;

    // 0x141ff8a7a: xor r14, rsi
    r14 = v7482;

    // 0x141ff8a81: mov rcx, r14
    rcx = v7493;

    // 0x141ff8a88: mov r9, r14
    r9 = v7493;

    // 0x141ff8ab3: mov rsi, rdx
    rsi = v7348;

    // 0x141ff8ab6: xor rsi, rax
    rsi = v7550;

    // 0x141ff8abd: mov rcx, rsi
    rcx = v7561;

    // 0x141ff8ac4: mov r14, rsi
    r14 = v7561;

    // 0x141ff8af2: or rax, rcx
    rax = v7592;

    // 0x141ff8b02: xor rdx, rsi
    rdx = v7635;

    // 0x141ff8b09: mov rcx, rdx
    rcx = v7644;

    // 0x141ff8b10: mov r9, rdx
    r9 = v7644;

    // 0x141ff8b1a: mov r15, qword ptr [rbp - 0x50]
    r15 = v4183;

    // 0x141ff8b1e: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6371;

    // 0x141ff8b26: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6479;

    // 0x141ff8b38: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2891;

    // 0x141ff8b5f: mov rax, qword ptr [rbp - 0x150]
    rax = v3584;

    // 0x141ff8b94: mov rcx, r10
    rcx = v7804;

    // 0x141ff8b9b: mov rdx, r10
    rdx = v7804;

    // 0x141ff8bba: mov rax, rdx
    rax = v7844;

    // 0x141ff8bbd: mov r13, r11
    r13 = v7472;

    // 0x141ff8bc0: sub rax, r11
    rax = v7862;

    // 0x141ff8bc3: sub rax, rbx
    rax = v7866;

    // 0x141ff8bdd: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2796;

    // 0x141ff8be4: mov rsi, r8
    rsi = v7894;

    // 0x141ff8be7: xor rsi, rax
    rsi = v7892;

    // 0x141ff8bee: mov rcx, rsi
    rcx = v7905;

    // 0x141ff8bf5: mov rdx, rsi
    rdx = v7905;

    // 0x141ff8c0d: mov rax, rdx
    rax = v7945;

    // 0x141ff8c1f: add r14, r13
    r14 = v7864;

    // 0x141ff8c2c: sub r12, r14
    r12 = v7979;

    // 0x141ff8c2f: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4086;

    // 0x141ff8c3a: sub rax, r13
    rax = v7952;

    // 0x141ff8c3d: sub rax, rbx
    rax = v7995;

    // 0x141ff8c40: sub rax, r11
    rax = v8003;

    // 0x141ff8c43: sub rax, r12
    rax = v8011;

    // 0x141ff8c50: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3691;

    // 0x141ff8c57: xor rdx, rsi
    rdx = t141;

    // 0x141ff8c5a: imul rdx, rsi
    rdx = t142;

    // 0x141ff8c5e: mov rcx, rdx
    rcx = v8038;

    // 0x141ff8c61: shr rcx, 0x3c
    rcx = t143;

    // 0x141ff8c65: mov r9, rdx
    r9 = v8038;

    // 0x141ff8c68: shr r9, 0x20
    r9 = t144;

    // 0x141ff8c6c: shr r9, cl
    r9 = t145;

    // 0x141ff8c7c: xor r9, rdx
    r9 = t146;

    // 0x141ff8c7f: imul r9, rsi
    r9 = t147;

    // 0x141ff8c83: xor r9, qword ptr [rbp - 0x148]
    r9 = t148;

    // 0x141ff8c8a: sub r9, r13
    r9 = v8088;

    // 0x141ff8c8d: sub r9, rbx
    r9 = v8095;

    // 0x141ff8c90: sub r9, r11
    r9 = v8103;

    // 0x141ff8c9b: sub r9, r12
    r9 = v8111;

    // 0x141ff8c9e: sub r9, rcx
    r9 = v8123;

    // 0x141ff8cab: add rax, r9
    rax = t149;

    // 0x141ff8cae: add r14, qword ptr [rbp - 0x108]
    r14 = v4157;

    // 0x141ff8cb5: add r14, r12
    r14 = v8149;

    // 0x141ff8cb8: add r14, rcx
    r14 = v8157;

    // 0x141ff8cc8: mov r13, qword ptr [rbp - 0xe8]
    r13 = v4037;

    // 0x141ff8cd3: add rcx, rax
    rcx = v8175;

    // 0x141ff8cd6: mov r11, rcx
    r11 = v8189;

    // 0x141ff8cea: mov rax, qword ptr [rbp - 0x130]
    rax = v4170;

    // 0x141ff8cf1: imul rcx, rax
    rcx = t150;

    // 0x141ff8cf5: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4248;

    // 0x141ff8cfc: sub rax, rdx
    rax = t151;

    // 0x141ff8cff: mov r14, qword ptr [rbp - 0x20]
    r14 = v7746;

    // 0x141ff8d03: mov rsi, r14
    rsi = v8228;

    // 0x141ff8d06: or rsi, qword ptr [rbp - 0x18]
    rsi = v6866;

    // 0x141ff8d0e: sub rcx, rdx
    rcx = t152;

    // 0x141ff8d11: sub rcx, rsi
    rcx = v8243;

    // 0x141ff8d14: sub rax, rsi
    rax = v8220;

    // 0x141ff8d17: add rsi, rdx
    rsi = v8218;

    // 0x141ff8d22: add rsi, rcx
    rsi = v8267;

    // 0x141ff8d25: sub rax, rcx
    rax = v8259;

    // 0x141ff8d28: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4059;

    // 0x141ff8d2f: mov rdx, rcx
    rdx = v8306;

    // 0x141ff8d32: mov r9, r10
    r9 = v7989;

    // 0x141ff8d35: or rdx, r10
    rdx = v7989;

    // 0x141ff8d40: add rax, rsi
    rax = v8290;

    // 0x141ff8d43: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2792;

    // 0x141ff8d5c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2831;

    // 0x141ff8d60: or rdx, rdi
    rdx = v8377;

    // 0x141ff8d63: or rdx, rax
    rdx = v8379;

    // 0x141ff8d66: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3337;

    // 0x141ff8d6d: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4261;

    // 0x141ff8d74: sub rdi, rbx
    rdi = t153;

    // 0x141ff8d77: or rdx, r14
    rdx = v8386;

    // 0x141ff8d7a: mov rax, rdx
    rax = v8405;

    // 0x141ff8d7d: imul rax, rdi
    rax = v8397;

    // 0x141ff8d81: mov rsi, r8
    rsi = v7894;

    // 0x141ff8d84: sub rsi, rbx
    rsi = t154;

    // 0x141ff8d87: sub rsi, rax
    rsi = t155;

    // 0x141ff8d8a: sub rdi, rax
    rdi = t156;

    // 0x141ff8d8d: add rax, rbx
    rax = t157;

    // 0x141ff8d94: add rax, rsi
    rax = v8444;

    // 0x141ff8d97: sub rdi, rsi
    rdi = v8436;

    // 0x141ff8d9e: add rdi, rax
    rdi = v8456;

    // 0x141ff8daf: mov r8, qword ptr [rbp - 0x58]
    r8 = v4332;

    // 0x141ff8db6: mov rsi, r15
    rsi = v7673;

    // 0x141ff8db9: sub rsi, rax
    rsi = t158;

    // 0x141ff8dc6: add r14, rsi
    r14 = t159;

    // 0x141ff8dc9: mov rsi, rdx
    rsi = v8405;

    // 0x141ff8dcc: imul rsi, r14
    rsi = v8518;

    // 0x141ff8de4: sub rdi, rsi
    rdi = t160;

    // 0x141ff8df1: add rbx, rdi
    rbx = t161;

    // 0x141ff8df4: sub r14, rsi
    r14 = t162;

    // 0x141ff8df7: add rsi, rax
    rsi = t163;

    // 0x141ff8dfe: sub r14, rbx
    r14 = v8578;

    // 0x141ff8e01: add rsi, rbx
    rsi = v8586;

    // 0x141ff8e0e: add rbx, rsi
    rbx = t164;

    // 0x141ff8e15: add rbx, r14
    rbx = v8616;

    // 0x141ff8e25: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4209;

    // 0x141ff8e39: mov r8, qword ptr [rbp - 0x160]
    r8 = v4222;

    // 0x141ff8e7b: or rsi, rdi
    rsi = v8721;

    // 0x141ff8e7e: or rsi, r13
    rsi = v8728;

    // 0x141ff8e81: imul r8, rsi
    r8 = v8677;

    // 0x141ff8e85: imul rsi, rax
    rsi = v8669;

    // 0x141ff8e8f: mov r9, r10
    r9 = v8342;

    // 0x141ff8ec1: mov rax, qword ptr [rbp - 0x168]
    rax = v4140;

    // 0x141ff8ecf: mov al, byte ptr [rbp - 0x68]
    rax = t165;

    // 0x141ff8ed2: or al, byte ptr [rbp - 0x70]
    rax = t165;

    // 0x141ff8ed5: or al, byte ptr [rbp - 0x78]
    rax = t165;

    // 0x141ff8ed8: mov ecx, eax
    rcx = t166;

    // 0x141ff8eda: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2796;

    // 0x141ff8ee1: mov rax, r12
    rax = v8853;

    // 0x141ff8eed: or rsi, rax
    rsi = v8857;

    // 0x141ff8f0c: sub r10, r12
    r10 = v8875;

    // 0x141ff8f0f: mov r14, qword ptr [rbp - 0x18]
    r14 = v6866;

    // 0x141ff8f17: sub r11, r12
    r11 = v8881;

    // 0x141ff8f1a: sub r11, r10
    r11 = v8899;

    // 0x141ff8f1d: mov r13, qword ptr [rbp - 0x20]
    r13 = v7746;

    // 0x141ff8f29: add r10, r11
    r10 = v8917;

    // 0x141ff8f2c: add r11, rax
    r11 = v8921;

    // 0x141ff8f3d: sub rax, r10
    rax = v8941;

    // 0x141ff8f40: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7788;

    // 0x141ff8f48: add r10, rax
    r10 = v8955;

    // 0x141ff8f4b: add r11, rax
    r11 = v8955;

    // 0x141ff8f56: add r11, r10
    r11 = v8983;

    // 0x141ff8f60: mov rsi, r12
    rsi = v8853;

    // 0x141ff8f78: mov r8, r15
    r8 = v7673;

    // 0x141ff8f7b: mov rbx, qword ptr [rbp - 0x170]
    rbx = v4235;

    // 0x141ff8f82: sub r8, rbx
    r8 = t167;

    // 0x141ff8f89: add rbx, r8
    rbx = v9028;

    // 0x141ff8f9b: sub r11, rbx
    r11 = t168;

    // 0x141ff8fa2: add r8, r11
    r8 = v9064;

    // 0x141ff8fa8: mov rax, r8
    rax = v9076;

    // 0x141ff8faf: lea r10, [rbx + r11]
    r10 = v9042;

    // 0x141ff8fb3: mov r14, rbx
    r14 = v9042;

    // 0x141ff8fb6: add r10, rax
    r10 = v9090;

    // 0x141ff8fb9: mov rbx, r12
    rbx = v8853;

    // 0x141ff8fca: or rbx, rdi
    rbx = v9019;

    // 0x141ff8fdb: sub rsi, r14
    rsi = t169;

    // 0x141ff8fde: sub rsi, r11
    rsi = v9147;

    // 0x141ff8fe1: sub rsi, rax
    rsi = v9155;

    // 0x141ff8fe4: sub r8, rax
    r8 = v9076;

    // 0x141ff8fe7: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4086;

    // 0x141ff8ff2: add r10, rsi
    r10 = v9094;

    // 0x141ff8ff5: sub r8, rsi
    r8 = v9171;

    // 0x141ff8ff8: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4059;

    // 0x141ff9003: add r8, r10
    r8 = v9185;

    // 0x141ff900d: mov r8, qword ptr [rbp - 0x100]
    r8 = v4261;

    // 0x141ff9014: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4248;

    // 0x141ff901b: sub r8, rcx
    r8 = t170;

    // 0x141ff901e: imul rdx, r8
    rdx = v9230;

    // 0x141ff9034: sub rax, rcx
    rax = t171;

    // 0x141ff9037: sub rax, rdx
    rax = t172;

    // 0x141ff9044: add rsi, rax
    rsi = t173;

    // 0x141ff9047: lea rax, [rdx + rcx]
    rax = t174;

    // 0x141ff904b: sub r8, rdx
    r8 = t175;

    // 0x141ff9052: add rax, rsi
    rax = v9274;

    // 0x141ff9055: sub r8, rsi
    r8 = v9276;

    // 0x141ff905c: add r8, rax
    r8 = v9288;

    // 0x141ff907f: add r15, r10
    r15 = v9333;

    // 0x141ff9082: mov r11, qword ptr [rbp - 0x18]
    r11 = v6866;

    // 0x141ff908a: mov r8, qword ptr [rbp - 0x28]
    r8 = v7788;

    // 0x141ff908e: or r11, r8
    r11 = v9349;

    // 0x141ff9091: or r11, qword ptr [rbp - 0x10]
    r11 = v8312;

    // 0x141ff9095: mov rax, qword ptr [rbp - 0x178]
    rax = v4274;

    // 0x141ff909c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6923;

    // 0x141ff90a0: sub rax, rcx
    rax = v9365;

    // 0x141ff90a3: mov rsi, r13
    rsi = v8915;

    // 0x141ff90a6: or r11, r13
    r11 = v8915;

    // 0x141ff90ad: add rax, rcx
    rax = v9367;

    // 0x141ff90b7: mov rdx, qword ptr [rbp - 0x180]
    rdx = v4287;

    // 0x141ff90be: mov rax, qword ptr [rbp - 0x48]
    rax = v8534;

    // 0x141ff90c2: sub rax, rdx
    rax = t176;

    // 0x141ff90cf: mov rdi, r12
    rdi = v8853;

    // 0x141ff90d2: xor rdi, r13
    rdi = v9421;

    // 0x141ff90d9: mov rcx, rdi
    rcx = v9432;

    // 0x141ff90e0: mov rbx, rdi
    rbx = v9432;

    // 0x141ff90f4: add r14, rax
    r14 = t177;

    // 0x141ff9101: mov rax, r12
    rax = v8853;

    // 0x141ff9104: xor rax, r9
    rax = v9471;

    // 0x141ff910b: mov rcx, rax
    rcx = v9482;

    // 0x141ff9112: mov r12, rax
    r12 = v9482;

    // 0x141ff9148: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4086;

    // 0x141ff9153: mov rdi, rdx
    rdi = v9409;

    // 0x141ff9156: sub rcx, rdx
    rcx = t178;

    // 0x141ff9159: sub rcx, r14
    rcx = v9563;

    // 0x141ff9166: add rax, rcx
    rax = t179;

    // 0x141ff9169: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3987;

    // 0x141ff9174: add rax, r14
    rax = v9557;

    // 0x141ff9177: add rdi, rax
    rdi = v9561;

    // 0x141ff917d: mov r13, qword ptr [rbp - 0xe8]
    r13 = v4037;

    // 0x141ff9188: add rax, rdi
    rax = v9603;

    // 0x141ff918b: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2792;

    // 0x141ff9199: mov rax, qword ptr [rbp - 0x188]
    rax = v4300;

    // 0x141ff91a0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4317;

    // 0x141ff91a4: sub rax, rcx
    rax = v9646;

    // 0x141ff91ab: add rax, rcx
    rax = v9648;

    // 0x141ff91b5: mov r11, rdi
    r11 = v9633;

    // 0x141ff91ca: mov r14, qword ptr [rbp - 0x108]
    r14 = v4157;

    // 0x141ff91d1: lea rcx, [r14 + rax]
    rcx = v9697;

    // 0x141ff91e6: mov rbx, r8
    rbx = v9349;

    // 0x141ff91e9: add rax, rdi
    rax = v9711;

    // 0x141ff91f6: sub r9, rax
    r9 = v9725;

    // 0x141ff91f9: mov r8, qword ptr [rbp - 0x98]
    r8 = v7945;

    // 0x141ff9200: sub r8, rax
    r8 = v9735;

    // 0x141ff9207: sub r8, r9
    r8 = v9737;

    // 0x141ff9217: add rdi, rcx
    rdi = v9699;

    // 0x141ff921a: add rdi, r9
    rdi = v9767;

    // 0x141ff922e: mov r9, rdx
    r9 = v9589;

    // 0x141ff9231: add rcx, rax
    rcx = v9785;

    // 0x141ff9265: sub r10, r15
    r10 = v9329;

    // 0x141ff9272: add rcx, r10
    rcx = v9861;

    // 0x141ff9279: sub r10, rcx
    r10 = v9853;

    // 0x141ff9286: add rdx, r10
    rdx = v9883;

    // 0x141ff928d: sub r10, rdx
    r10 = v9875;

    // 0x141ff929a: add rdi, r10
    rdi = v9905;

    // 0x141ff92a1: sub r10, rdi
    r10 = v9897;

    // 0x141ff92ae: add r8, r10
    r8 = v9927;

    // 0x141ff92b5: sub r10, r8
    r10 = v9919;

    // 0x141ff92c2: add r9, r10
    r9 = v9949;

    // 0x141ff92c9: add rax, qword ptr [rbp - 0x118]
    rax = v4196;

    // 0x141ff92d0: add rax, r15
    rax = v9963;

    // 0x141ff92d3: add rax, rcx
    rax = v9971;

    // 0x141ff92d6: add rax, rdx
    rax = v9979;

    // 0x141ff92d9: add rax, rdi
    rax = v9987;

    // 0x141ff92dc: add rax, r8
    rax = v9995;

    // 0x141ff92df: add rax, r9
    rax = v10003;

    // 0x141ff92f6: mov r12, r11
    r12 = v9681;

    // 0x141ff9300: pop rbp
    rbp = v2057;

    // 0x1403a2381: mov rsp, r12
    rsp = v10037;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8334;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8476;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8628;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8821;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8987;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9207;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9308;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9390;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9625;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9662;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14003ef1c: mov rax, rcx
    rax = v10065;

    // 0x14003ef1f: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14003ef29: mov r9, rdx
    r9 = v10121;

    // 0x14003ef2c: imul r9, r8
    r9 = 0x0;

    // 0x14003ef30: mov r10, r9
    r10 = v10181;

    // 0x14003ef37: mov rcx, r9
    rcx = v10181;

    // 0x14003ef41: xor r10, r9
    r10 = v10203;

    // 0x14003ef48: xor r10, rdx
    r10 = v10217;

    // 0x14003ef4b: mov bl, byte ptr [rax + 8]
    rbx = 0x0;

    // 0x14003ef4e: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14003ef6f: xor rcx, rdx
    rcx = v10238;

    // 0x14003ef72: xor rcx, rax
    rcx = v10240;

    // 0x14003ef7f: imul rax, r10
    rax = 0x0;

    // 0x14003ef8a: sub rdx, rax
    rdx = v10260;

    // 0x14003ef8d: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t180;
    *(uint8_t*)0x7fff001fee4e = t181;
    *(uint8_t*)0x7fff001fee4d = t182;
    *(uint8_t*)0x7fff001fee4c = t183;
    *(uint8_t*)0x7fff001fee4b = t184;
    *(uint8_t*)0x7fff001fee4a = t185;
    *(uint8_t*)0x7fff001fee49 = t186;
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
    *(uint8_t*)0x7fff001fee77 = t187;
    *(uint8_t*)0x7fff001fee76 = t188;
    *(uint8_t*)0x7fff001fee75 = t189;
    *(uint8_t*)0x7fff001fee74 = t190;
    *(uint8_t*)0x7fff001fee73 = t191;
    *(uint8_t*)0x7fff001fee72 = t192;
    *(uint8_t*)0x7fff001fee71 = t193;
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
    *(uint8_t*)0x7fff001fee97 = t194;
    *(uint8_t*)0x7fff001fee96 = t195;
    *(uint8_t*)0x7fff001fee95 = t196;
    *(uint8_t*)0x7fff001fee94 = t197;
    *(uint8_t*)0x7fff001fee93 = t198;
    *(uint8_t*)0x7fff001fee92 = t199;
    *(uint8_t*)0x7fff001fee91 = t200;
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
    *(uint8_t*)0x7fff001feecf = t201;
    *(uint8_t*)0x7fff001feece = t202;
    *(uint8_t*)0x7fff001feecd = t203;
    *(uint8_t*)0x7fff001feecc = t204;
    *(uint8_t*)0x7fff001feecb = t205;
    *(uint8_t*)0x7fff001feeca = t206;
    *(uint8_t*)0x7fff001feec9 = t207;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t208;
    *(uint8_t*)0x7fff001fee26 = t209;
    *(uint8_t*)0x7fff001fee25 = t210;
    *(uint8_t*)0x7fff001fee24 = t211;
    *(uint8_t*)0x7fff001fee23 = t212;
    *(uint8_t*)0x7fff001fee22 = t213;
    *(uint8_t*)0x7fff001fee21 = t214;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t215;
    *(uint8_t*)0x7fff001fef2e = t216;
    *(uint8_t*)0x7fff001fef2d = t217;
    *(uint8_t*)0x7fff001fef2c = t218;
    *(uint8_t*)0x7fff001fef2b = t219;
    *(uint8_t*)0x7fff001fef2a = t220;
    *(uint8_t*)0x7fff001fef29 = t221;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t222;
    *(uint8_t*)0x7fff001fef3e = t223;
    *(uint8_t*)0x7fff001fef3d = t224;
    *(uint8_t*)0x7fff001fef3c = t225;
    *(uint8_t*)0x7fff001fef3b = t226;
    *(uint8_t*)0x7fff001fef3a = t227;
    *(uint8_t*)0x7fff001fef39 = t228;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t229;
    *(uint8_t*)0x7fff001fef46 = t230;
    *(uint8_t*)0x7fff001fef45 = t231;
    *(uint8_t*)0x7fff001fef44 = t232;
    *(uint8_t*)0x7fff001fef43 = t233;
    *(uint8_t*)0x7fff001fef42 = t234;
    *(uint8_t*)0x7fff001fef41 = t235;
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
    *(uint8_t*)0x7fff001fef67 = t236;
    *(uint8_t*)0x7fff001fef66 = t237;
    *(uint8_t*)0x7fff001fef65 = t238;
    *(uint8_t*)0x7fff001fef64 = t239;
    *(uint8_t*)0x7fff001fef63 = t240;
    *(uint8_t*)0x7fff001fef62 = t241;
    *(uint8_t*)0x7fff001fef61 = t242;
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
    *(uint8_t*)0x7fff001fef97 = t243;
    *(uint8_t*)0x7fff001fef96 = t244;
    *(uint8_t*)0x7fff001fef95 = t245;
    *(uint8_t*)0x7fff001fef94 = t246;
    *(uint8_t*)0x7fff001fef93 = t247;
    *(uint8_t*)0x7fff001fef92 = t248;
    *(uint8_t*)0x7fff001fef91 = t249;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t250;
    *(uint8_t*)0x7fff001fef9e = t251;
    *(uint8_t*)0x7fff001fef9d = t252;
    *(uint8_t*)0x7fff001fef9c = t253;
    *(uint8_t*)0x7fff001fef9b = t254;
    *(uint8_t*)0x7fff001fef9a = t255;
    *(uint8_t*)0x7fff001fef99 = t256;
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
    *(uint8_t*)0x7fff001fefb7 = t257;
    *(uint8_t*)0x7fff001fefb6 = t258;
    *(uint8_t*)0x7fff001fefb5 = t259;
    *(uint8_t*)0x7fff001fefb4 = t260;
    *(uint8_t*)0x7fff001fefb3 = t261;
    *(uint8_t*)0x7fff001fefb2 = t262;
    *(uint8_t*)0x7fff001fefb1 = t263;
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

    // 0x1403fd272: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400be3b8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400be3c9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ff7b24: push rbp
    *(uint8_t*)0x7fff001fee37 = t236;
    *(uint8_t*)0x7fff001fee36 = t237;
    *(uint8_t*)0x7fff001fee35 = t238;
    *(uint8_t*)0x7fff001fee34 = t239;
    *(uint8_t*)0x7fff001fee33 = t240;
    *(uint8_t*)0x7fff001fee32 = t241;
    *(uint8_t*)0x7fff001fee31 = t242;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ff7b54: cmp r8, rax
    *(bytes<0>*)<sym> = 0x788d9ff3dd866af3;

    // 0x141ff7b57: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141ff7b67: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd1e9c2cec7803e73;

    // 0x141ff7b6d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x141ff7b7d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x788d9ff3dd866af4;

    // 0x141ff7b83: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2861;

    // 0x141ff7b93: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd1e9c2cec7803e74;

    // 0x141ff7b9c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2891;

    // 0x141ff7bb4: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x141ff7bd8: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2968;

    // 0x141ff7c46: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ff7c4e: mov dword ptr [rbp - 0xb4], ecx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint32_t*)0x7fff001fed7c = 0x1;

    // 0x141ff7c5e: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2796;

    // 0x141ff7c8a: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v3076;

    // 0x141ff7c9d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ff7ca6: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x1;
    *(uint32_t*)0x7fff001fed80 = 0x1;

    // 0x141ff7cef: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ff7cf7: mov dword ptr [rbp - 0xac], ecx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x141ff7d62: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3439;

    // 0x141ff7d7b: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3475;

    // 0x141ff7d93: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v3337;

    // 0x141ff7dbc: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3464;

    // 0x141ff7dd2: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x18;
    *(uint8_t*)0x7fff001fece6 = 0x9;
    *(uint8_t*)0x7fff001fece5 = 0x6a;
    *(uint8_t*)0x7fff001fece4 = 0xef;
    *(uint8_t*)0x7fff001fece3 = 0x4f;
    *(uint8_t*)0x7fff001fece2 = 0x35;
    *(uint8_t*)0x7fff001fece1 = 0xd7;
    *(uint64_t*)0x7fff001fece0 = v3584;

    // 0x141ff7e1c: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x8c;
    *(uint8_t*)0x7fff001fecfe = 0x2;
    *(uint8_t*)0x7fff001fecfd = 0x82;
    *(uint8_t*)0x7fff001fecfc = 0xc6;
    *(uint8_t*)0x7fff001fecfb = 0x2a;
    *(uint8_t*)0x7fff001fecfa = 0x18;
    *(uint8_t*)0x7fff001fecf9 = 0x73;
    *(uint64_t*)0x7fff001fecf8 = v3671;

    // 0x141ff7e9e: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t264;
    *(uint8_t*)0x7fff001fecf6 = t265;
    *(uint8_t*)0x7fff001fecf5 = t266;
    *(uint8_t*)0x7fff001fecf4 = t267;
    *(uint8_t*)0x7fff001fecf3 = t268;
    *(uint8_t*)0x7fff001fecf2 = t269;
    *(uint8_t*)0x7fff001fecf1 = t270;
    *(uint64_t*)0x7fff001fecf0 = v3691;

    // 0x141ff7eca: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t271;
    *(uint8_t*)0x7fff001fecee = t272;
    *(uint8_t*)0x7fff001feced = t273;
    *(uint8_t*)0x7fff001fecec = t274;
    *(uint8_t*)0x7fff001feceb = t275;
    *(uint8_t*)0x7fff001fecea = t276;
    *(uint8_t*)0x7fff001fece9 = t277;
    *(uint64_t*)0x7fff001fece8 = v3780;

    // 0x141ff7f2f: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3987;

    // 0x141ff7f49: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4037;

    // 0x141ff7f56: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4059;

    // 0x141ff7f67: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4086;

    // 0x141ff7f8f: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x141ff7f9e: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t278;
    *(uint8_t*)0x7fff001fecce = t279;
    *(uint8_t*)0x7fff001feccd = t280;
    *(uint8_t*)0x7fff001feccc = t281;
    *(uint8_t*)0x7fff001feccb = t282;
    *(uint8_t*)0x7fff001fecca = t283;
    *(uint8_t*)0x7fff001fecc9 = t284;
    *(uint64_t*)0x7fff001fecc8 = v4140;

    // 0x141ff7fb1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xe0;
    *(uint8_t*)0x7fff001fed2e = 0xce;
    *(uint8_t*)0x7fff001fed2d = 0xf9;
    *(uint8_t*)0x7fff001fed2c = 0x1e;
    *(uint8_t*)0x7fff001fed2b = 0xa0;
    *(uint8_t*)0x7fff001fed2a = 0x63;
    *(uint8_t*)0x7fff001fed29 = 0x53;
    *(uint64_t*)0x7fff001fed28 = v4157;

    // 0x141ff7fbc: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t285;
    *(uint8_t*)0x7fff001fed06 = t286;
    *(uint8_t*)0x7fff001fed05 = t287;
    *(uint8_t*)0x7fff001fed04 = t288;
    *(uint8_t*)0x7fff001fed03 = t289;
    *(uint8_t*)0x7fff001fed02 = t290;
    *(uint8_t*)0x7fff001fed01 = t291;
    *(uint64_t*)0x7fff001fed00 = v4170;

    // 0x141ff7fca: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t292;
    *(uint8_t*)0x7fff001fede6 = t293;
    *(uint8_t*)0x7fff001fede5 = t294;
    *(uint8_t*)0x7fff001fede4 = t295;
    *(uint8_t*)0x7fff001fede3 = t296;
    *(uint8_t*)0x7fff001fede2 = t297;
    *(uint8_t*)0x7fff001fede1 = t298;
    *(uint64_t*)0x7fff001fede0 = v4183;

    // 0x141ff7fd5: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v4196;

    // 0x141ff7fe3: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4209;

    // 0x141ff7ff1: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4222;

    // 0x141ff7fff: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t299;
    *(uint8_t*)0x7fff001fecc6 = t300;
    *(uint8_t*)0x7fff001fecc5 = t301;
    *(uint8_t*)0x7fff001fecc4 = t302;
    *(uint8_t*)0x7fff001fecc3 = t303;
    *(uint8_t*)0x7fff001fecc2 = t304;
    *(uint8_t*)0x7fff001fecc1 = t305;
    *(uint64_t*)0x7fff001fecc0 = v4235;

    // 0x141ff800d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t306;
    *(uint8_t*)0x7fff001fed56 = t307;
    *(uint8_t*)0x7fff001fed55 = t308;
    *(uint8_t*)0x7fff001fed54 = t309;
    *(uint8_t*)0x7fff001fed53 = t310;
    *(uint8_t*)0x7fff001fed52 = t311;
    *(uint8_t*)0x7fff001fed51 = t312;
    *(uint64_t*)0x7fff001fed50 = v4248;

    // 0x141ff801b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t313;
    *(uint8_t*)0x7fff001fed36 = t314;
    *(uint8_t*)0x7fff001fed35 = t315;
    *(uint8_t*)0x7fff001fed34 = t316;
    *(uint8_t*)0x7fff001fed33 = t317;
    *(uint8_t*)0x7fff001fed32 = t318;
    *(uint8_t*)0x7fff001fed31 = t319;
    *(uint64_t*)0x7fff001fed30 = v4261;

    // 0x141ff8029: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t320;
    *(uint8_t*)0x7fff001fecbe = t321;
    *(uint8_t*)0x7fff001fecbd = t322;
    *(uint8_t*)0x7fff001fecbc = t323;
    *(uint8_t*)0x7fff001fecbb = t324;
    *(uint8_t*)0x7fff001fecba = t325;
    *(uint8_t*)0x7fff001fecb9 = t326;
    *(uint64_t*)0x7fff001fecb8 = v4274;

    // 0x141ff8037: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t327;
    *(uint8_t*)0x7fff001fecb6 = t328;
    *(uint8_t*)0x7fff001fecb5 = t329;
    *(uint8_t*)0x7fff001fecb4 = t330;
    *(uint8_t*)0x7fff001fecb3 = t331;
    *(uint8_t*)0x7fff001fecb2 = t332;
    *(uint8_t*)0x7fff001fecb1 = t333;
    *(uint64_t*)0x7fff001fecb0 = v4287;

    // 0x141ff8045: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t334;
    *(uint8_t*)0x7fff001fecae = t335;
    *(uint8_t*)0x7fff001fecad = t336;
    *(uint8_t*)0x7fff001fecac = t337;
    *(uint8_t*)0x7fff001fecab = t338;
    *(uint8_t*)0x7fff001fecaa = t339;
    *(uint8_t*)0x7fff001feca9 = t340;
    *(uint64_t*)0x7fff001feca8 = v4300;

    // 0x141ff805e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4317;

    // 0x141ff80be: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x3;
    *(uint8_t*)0x7fff001ff009 = 0xef;
    *(uint64_t*)0x7fff001ff008 = v4404;

    // 0x141ff80fc: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x141ff8117: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4515;

    // 0x141ff81a9: test r12d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ff81d0: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ff81de: test r11d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ff821c: mov dword ptr [rax + rdx], ebx
    *(uint32_t*)0x7fff001fed60 = 0x2ad870ce;

    // 0x141ff822c: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x47;
    *(uint8_t*)0x7fff001fedde = 0xa9;
    *(uint8_t*)0x7fff001feddd = 0x93;
    *(uint8_t*)0x7fff001feddc = 0xb4;
    *(uint8_t*)0x7fff001feddb = 0x49;
    *(uint8_t*)0x7fff001fedda = 0xa1;
    *(uint8_t*)0x7fff001fedd9 = 0xa6;
    *(uint64_t*)0x7fff001fedd8 = v4332;

    // 0x141ff824a: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x2;
    *(uint64_t*)0x7fff001fedc8 = v4554;

    // 0x141ff82ab: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t341;
    *(uint8_t*)0x7fff001fedfe = t342;
    *(uint8_t*)0x7fff001fedfd = t343;
    *(uint8_t*)0x7fff001fedfc = t344;
    *(uint8_t*)0x7fff001fedfb = t345;
    *(uint8_t*)0x7fff001fedfa = t346;
    *(uint8_t*)0x7fff001fedf9 = t347;
    *(uint64_t*)0x7fff001fedf8 = v4978;

    // 0x141ff82c3: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t348;
    *(uint8_t*)0x7fff001fee06 = t349;
    *(uint8_t*)0x7fff001fee05 = t350;
    *(uint8_t*)0x7fff001fee04 = t351;
    *(uint8_t*)0x7fff001fee03 = t352;
    *(uint8_t*)0x7fff001fee02 = t353;
    *(uint8_t*)0x7fff001fee01 = t354;
    *(uint64_t*)0x7fff001fee00 = v5016;

    // 0x141ff82c7: and r14d, 0x34c04c7
    *(bytes<0>*)<sym> = t355;

    // 0x141ff82ce: cmp rbx, r8
    *(bytes<0>*)<sym> = t356;

    // 0x141ff82d1: mov r12d, edx
    *(bytes<0>*)<sym> = t357;

    // 0x141ff82d4: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t358;
    *(uint8_t*)0x7fff001fee26 = t359;
    *(uint8_t*)0x7fff001fee25 = t360;
    *(uint8_t*)0x7fff001fee24 = t361;
    *(uint8_t*)0x7fff001fee23 = t362;
    *(uint8_t*)0x7fff001fee22 = t363;
    *(uint8_t*)0x7fff001fee21 = t364;
    *(uint64_t*)0x7fff001fee20 = v5007;

    // 0x141ff82d8: adc r12d, 0
    *(bytes<0>*)<sym> = t365;

    // 0x141ff82df: cmp rbx, r10
    *(bytes<0>*)<sym> = t366;

    // 0x141ff82e2: sbb r12d, r14d
    *(bytes<0>*)<sym> = t367;

    // 0x141ff82e5: add r12d, 0x1a60263
    *(bytes<0>*)<sym> = t368;

    // 0x141ff82fa: mov qword ptr [rax + r8], r12
    *(uint8_t*)0x7fff001fed67 = t369;
    *(uint8_t*)0x7fff001fed66 = t370;
    *(uint8_t*)0x7fff001fed65 = t371;
    *(uint8_t*)0x7fff001fed64 = t372;
    *(uint8_t*)0x7fff001fed63 = t373;
    *(uint8_t*)0x7fff001fed62 = t374;
    *(uint8_t*)0x7fff001fed61 = t375;
    *(uint64_t*)0x7fff001fed60 = v5113;

    // 0x141ff836c: mov ebx, edi
    *(bytes<0>*)<sym> = t376;

    // 0x141ff836e: and ebx, 0x34f1ad8
    *(bytes<0>*)<sym> = t377;

    // 0x141ff837a: cmp r10, r14
    *(bytes<0>*)<sym> = t378;

    // 0x141ff8381: or r12d, ebx
    *(bytes<0>*)<sym> = t379;

    // 0x141ff8388: cmp r14, r11
    *(bytes<0>*)<sym> = t380;

    // 0x141ff838b: mov ebx, edx
    *(bytes<0>*)<sym> = t357;

    // 0x141ff838d: adc ebx, 0
    *(bytes<0>*)<sym> = t381;

    // 0x141ff8390: sub ebx, r12d
    *(bytes<0>*)<sym> = t382;

    // 0x141ff8393: add ebx, 0x3a78d6c
    *(bytes<0>*)<sym> = t383;

    // 0x141ff83a7: mov qword ptr [rax + rdx], rbx
    *(uint8_t*)0x7fff001fed67 = t384;
    *(uint8_t*)0x7fff001fed66 = t385;
    *(uint8_t*)0x7fff001fed65 = t386;
    *(uint8_t*)0x7fff001fed64 = t387;
    *(uint8_t*)0x7fff001fed63 = t388;
    *(uint8_t*)0x7fff001fed62 = t389;
    *(uint8_t*)0x7fff001fed61 = t390;
    *(uint64_t*)0x7fff001fed60 = v5338;

    // 0x141ff8421: mov r10d, edi
    *(bytes<0>*)<sym> = t376;

    // 0x141ff8424: and r10d, 0x2c4efe5
    *(bytes<0>*)<sym> = t391;

    // 0x141ff842b: cmp r14, r11
    *(bytes<0>*)<sym> = t392;

    // 0x141ff8432: mov r12d, r8d
    *(bytes<0>*)<sym> = t393;

    // 0x141ff8435: adc r12d, 0
    *(bytes<0>*)<sym> = t394;

    // 0x141ff843c: cmp r14, rbx
    *(bytes<0>*)<sym> = t395;

    // 0x141ff843f: sbb r12d, r10d
    *(bytes<0>*)<sym> = t396;

    // 0x141ff8442: add r12d, 0x36277f2
    *(bytes<0>*)<sym> = t397;

    // 0x141ff8457: mov qword ptr [rax + r10], r12
    *(uint8_t*)0x7fff001fed67 = t398;
    *(uint8_t*)0x7fff001fed66 = t399;
    *(uint8_t*)0x7fff001fed65 = t400;
    *(uint8_t*)0x7fff001fed64 = t401;
    *(uint8_t*)0x7fff001fed63 = t402;
    *(uint8_t*)0x7fff001fed62 = t403;
    *(uint8_t*)0x7fff001fed61 = t404;
    *(uint64_t*)0x7fff001fed60 = v5546;

    // 0x141ff84cc: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5664;

    // 0x141ff84d3: mov r10d, edi
    *(bytes<0>*)<sym> = t376;

    // 0x141ff84d6: and r10d, 0x27522e6
    *(bytes<0>*)<sym> = t405;

    // 0x141ff84e2: cmp rbx, r13
    *(bytes<0>*)<sym> = t406;

    // 0x141ff84e8: or eax, r10d
    *(bytes<0>*)<sym> = t407;

    // 0x141ff84eb: cmp r13, rdx
    *(bytes<0>*)<sym> = t408;

    // 0x141ff84ee: mov r10d, r8d
    *(bytes<0>*)<sym> = t393;

    // 0x141ff84f1: adc r10d, 0
    *(bytes<0>*)<sym> = t409;

    // 0x141ff84f5: sub r10d, eax
    *(bytes<0>*)<sym> = t410;

    // 0x141ff84f8: add r10d, 0x13a9173
    *(bytes<0>*)<sym> = t411;

    // 0x141ff8581: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v5903;

    // 0x141ff8596: mov r8d, edx
    *(bytes<0>*)<sym> = t412;

    // 0x141ff8599: and r8d, 0x1f627b1
    *(bytes<0>*)<sym> = t413;

    // 0x141ff85a0: cmp r13, rax
    *(bytes<0>*)<sym> = t414;

    // 0x141ff85a7: mov eax, r9d
    *(bytes<0>*)<sym> = t415;

    // 0x141ff85aa: adc eax, 0
    *(bytes<0>*)<sym> = t416;

    // 0x141ff85b0: cmp r13, r14
    *(bytes<0>*)<sym> = t417;

    // 0x141ff85b3: sbb eax, r8d
    *(bytes<0>*)<sym> = t418;

    // 0x141ff85b6: add eax, 0x2fb13d8
    *(bytes<0>*)<sym> = t419;

    // 0x141ff85c2: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t420;
    *(uint8_t*)0x7fff001fedc6 = t421;
    *(uint8_t*)0x7fff001fedc5 = t422;
    *(uint8_t*)0x7fff001fedc4 = t423;
    *(uint8_t*)0x7fff001fedc3 = t424;
    *(uint8_t*)0x7fff001fedc2 = t425;
    *(uint8_t*)0x7fff001fedc1 = t426;
    *(uint64_t*)0x7fff001fedc0 = v6002;

    // 0x141ff8626: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6114;

    // 0x141ff8630: mov r12d, edx
    *(bytes<0>*)<sym> = t412;

    // 0x141ff8633: and r12d, 0x142e8f1
    *(bytes<0>*)<sym> = t427;

    // 0x141ff863a: cmp rax, r8
    *(bytes<0>*)<sym> = t428;

    // 0x141ff863d: mov r14d, r9d
    *(bytes<0>*)<sym> = t415;

    // 0x141ff8640: adc r14d, 0
    *(bytes<0>*)<sym> = t429;

    // 0x141ff8647: cmp rax, r13
    *(bytes<0>*)<sym> = t430;

    // 0x141ff864a: sbb r14d, r12d
    *(bytes<0>*)<sym> = t431;

    // 0x141ff864d: add r14d, 0xa17478
    *(bytes<0>*)<sym> = t432;

    // 0x141ff86f5: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v6371;

    // 0x141ff8703: and esi, 0xe54d65
    *(bytes<0>*)<sym> = t433;

    // 0x141ff8709: cmp r13, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t434;

    // 0x141ff870d: adc r9d, 0
    *(bytes<0>*)<sym> = t435;

    // 0x141ff8714: cmp r13, r15
    *(bytes<0>*)<sym> = t436;

    // 0x141ff8717: sbb r9d, esi
    *(bytes<0>*)<sym> = t437;

    // 0x141ff8725: mov qword ptr [rdx + rax], r10
    *(uint8_t*)0x7fff001fed67 = t438;
    *(uint8_t*)0x7fff001fed66 = t439;
    *(uint8_t*)0x7fff001fed65 = t440;
    *(uint8_t*)0x7fff001fed64 = t441;
    *(uint8_t*)0x7fff001fed63 = t442;
    *(uint8_t*)0x7fff001fed62 = t443;
    *(uint8_t*)0x7fff001fed61 = t444;
    *(uint64_t*)0x7fff001fed60 = v5774;

    // 0x141ff8729: add r9d, 0x72a6b2
    *(bytes<0>*)<sym> = t445;

    // 0x141ff8737: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t446;
    *(uint8_t*)0x7fff001fee26 = t447;
    *(uint8_t*)0x7fff001fee25 = t448;
    *(uint8_t*)0x7fff001fee24 = t449;
    *(uint8_t*)0x7fff001fee23 = t450;
    *(uint8_t*)0x7fff001fee22 = t451;
    *(uint8_t*)0x7fff001fee21 = t452;
    *(uint64_t*)0x7fff001fee20 = v6479;

    // 0x141ff8862: cmp r13, rax
    *(bytes<0>*)<sym> = 0xeedcc48e3520f3bc;

    // 0x141ff8870: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6840;

    // 0x141ff8881: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6866;

    // 0x141ff8899: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6898;

    // 0x141ff8902: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x2c;

    // 0x141ff8920: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ff8935: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6923;

    // 0x141ff8963: mov qword ptr [rcx + r13], r9
    *(uint8_t*)0x7fff001fed67 = t453;
    *(uint8_t*)0x7fff001fed66 = t454;
    *(uint8_t*)0x7fff001fed65 = t455;
    *(uint8_t*)0x7fff001fed64 = t456;
    *(uint8_t*)0x7fff001fed63 = t457;
    *(uint8_t*)0x7fff001fed62 = t458;
    *(uint8_t*)0x7fff001fed61 = t459;
    *(uint64_t*)0x7fff001fed60 = v7123;

    // 0x141ff897b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ff89c5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ff89e1: cmp r15b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ff89ea: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ff89f5: mov qword ptr [rdx + r13], r14
    *(uint8_t*)0x7fff001fed67 = t460;
    *(uint8_t*)0x7fff001fed66 = t461;
    *(uint8_t*)0x7fff001fed65 = t462;
    *(uint8_t*)0x7fff001fed64 = t463;
    *(uint8_t*)0x7fff001fed63 = t464;
    *(uint8_t*)0x7fff001fed62 = t465;
    *(uint8_t*)0x7fff001fed61 = t466;
    *(uint64_t*)0x7fff001fed60 = v6207;

    // 0x141ff8a5c: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x49;
    *(uint8_t*)0x7fff001fedb6 = 0x56;
    *(uint8_t*)0x7fff001fedb5 = 0x77;
    *(uint8_t*)0x7fff001fedb4 = 0xab;
    *(uint8_t*)0x7fff001fedb3 = 0xe5;
    *(uint8_t*)0x7fff001fedb2 = 0x6f;
    *(uint8_t*)0x7fff001fedb1 = 0xaf;
    *(uint64_t*)0x7fff001fedb0 = v7452;

    // 0x141ff8b22: mov qword ptr [rdi + r13], r15
    *(uint8_t*)0x7fff001fed67 = t467;
    *(uint8_t*)0x7fff001fed66 = t468;
    *(uint8_t*)0x7fff001fed65 = t469;
    *(uint8_t*)0x7fff001fed64 = t470;
    *(uint8_t*)0x7fff001fed63 = t471;
    *(uint8_t*)0x7fff001fed62 = t472;
    *(uint8_t*)0x7fff001fed61 = t473;
    *(uint64_t*)0x7fff001fed60 = v7673;

    // 0x141ff8b2a: mov qword ptr [r12 + r13], rdi
    *(uint8_t*)0x7fff001fed67 = t474;
    *(uint8_t*)0x7fff001fed66 = t475;
    *(uint8_t*)0x7fff001fed65 = t476;
    *(uint8_t*)0x7fff001fed64 = t477;
    *(uint8_t*)0x7fff001fed63 = t478;
    *(uint8_t*)0x7fff001fed62 = t479;
    *(uint8_t*)0x7fff001fed61 = t480;
    *(uint64_t*)0x7fff001fed60 = v7688;

    // 0x141ff8b4a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ff8b5b: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7746;

    // 0x141ff8bb3: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x96;
    *(uint8_t*)0x7fff001feda6 = 0x71;
    *(uint8_t*)0x7fff001feda5 = 0x36;
    *(uint8_t*)0x7fff001feda4 = 0x8e;
    *(uint8_t*)0x7fff001feda3 = 0xac;
    *(uint8_t*)0x7fff001feda2 = 0x9e;
    *(uint8_t*)0x7fff001feda1 = 0xb9;
    *(uint64_t*)0x7fff001feda0 = v7844;

    // 0x141ff8c10: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x42;
    *(uint8_t*)0x7fff001fed9e = 0x99;
    *(uint8_t*)0x7fff001fed9d = 0x6a;
    *(uint8_t*)0x7fff001fed9c = 0x6e;
    *(uint8_t*)0x7fff001fed9b = 0xfa;
    *(uint8_t*)0x7fff001fed9a = 0x34;
    *(uint8_t*)0x7fff001fed99 = 0xaf;
    *(uint64_t*)0x7fff001fed98 = v7945;

    // 0x141ff8cd9: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x57;
    *(uint8_t*)0x7fff001fedae = 0x7a;
    *(uint8_t*)0x7fff001fedad = 0x93;
    *(uint8_t*)0x7fff001fedac = 0x81;
    *(uint8_t*)0x7fff001fedab = 0x8;
    *(uint8_t*)0x7fff001fedaa = 0xe;
    *(uint8_t*)0x7fff001feda9 = 0x18;
    *(uint64_t*)0x7fff001feda8 = v8189;

    // 0x141ff8d1a: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7788;

    // 0x141ff8d38: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8312;

    // 0x141ff8d4a: mov qword ptr [r10], r11
    *(uint8_t*)0x7fff001fee47 = 0x57;
    *(uint8_t*)0x7fff001fee46 = 0x7a;
    *(uint8_t*)0x7fff001fee45 = 0x93;
    *(uint8_t*)0x7fff001fee44 = 0x81;
    *(uint8_t*)0x7fff001fee43 = 0x8;
    *(uint8_t*)0x7fff001fee42 = 0xe;
    *(uint8_t*)0x7fff001fee41 = 0x18;
    *(uint64_t*)0x7fff001fee40 = v8197;

    // 0x141ff8d4d: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t481;
    *(uint8_t*)0x7fff001fee4e = t482;
    *(uint8_t*)0x7fff001fee4d = t483;
    *(uint8_t*)0x7fff001fee4c = t484;
    *(uint8_t*)0x7fff001fee4b = t485;
    *(uint8_t*)0x7fff001fee4a = t486;
    *(uint8_t*)0x7fff001fee49 = t487;
    *(uint64_t*)0x7fff001fee48 = v8334;

    // 0x141ff8da1: mov qword ptr [r10 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t488;
    *(uint8_t*)0x7fff001fee8e = t489;
    *(uint8_t*)0x7fff001fee8d = t490;
    *(uint8_t*)0x7fff001fee8c = t491;
    *(uint8_t*)0x7fff001fee8b = t492;
    *(uint8_t*)0x7fff001fee8a = t493;
    *(uint8_t*)0x7fff001fee89 = t494;
    *(uint64_t*)0x7fff001fee88 = v8476;

    // 0x141ff8ddd: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x52;
    *(uint8_t*)0x7fff001fedee = 0x69;
    *(uint8_t*)0x7fff001feded = 0x6a;
    *(uint8_t*)0x7fff001fedec = 0x8a;
    *(uint8_t*)0x7fff001fedeb = 0x2a;
    *(uint8_t*)0x7fff001fedea = 0xae;
    *(uint8_t*)0x7fff001fede9 = 0x35;
    *(uint64_t*)0x7fff001fede8 = v8534;

    // 0x141ff8e92: mov qword ptr [r10 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t495;
    *(uint8_t*)0x7fff001feece = t496;
    *(uint8_t*)0x7fff001feecd = t497;
    *(uint8_t*)0x7fff001feecc = t498;
    *(uint8_t*)0x7fff001feecb = t499;
    *(uint8_t*)0x7fff001feeca = t500;
    *(uint8_t*)0x7fff001feec9 = t501;
    *(uint64_t*)0x7fff001feec8 = v8628;

    // 0x141ff8eb3: mov qword ptr [r10 + 0xe0], rsi
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v8791;

    // 0x141ff8eba: mov qword ptr [r10 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8781;

    // 0x141ff8ec8: mov qword ptr [r10 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t502;
    *(uint8_t*)0x7fff001fef2e = t503;
    *(uint8_t*)0x7fff001fef2d = t504;
    *(uint8_t*)0x7fff001fef2c = t505;
    *(uint8_t*)0x7fff001fef2b = t506;
    *(uint8_t*)0x7fff001fef2a = t507;
    *(uint8_t*)0x7fff001fef29 = t508;
    *(uint64_t*)0x7fff001fef28 = v8821;

    // 0x141ff8ed8: mov ecx, eax
    *(bytes<0>*)<sym> = t509;

    // 0x141ff8f59: mov qword ptr [r9 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8987;

    // 0x141ff8fc0: cmp rdi, rsi
    *(bytes<0>*)<sym> = v9019;

    // 0x141ff9006: mov qword ptr [r9 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t510;
    *(uint8_t*)0x7fff001fef3e = t511;
    *(uint8_t*)0x7fff001fef3d = t512;
    *(uint8_t*)0x7fff001fef3c = t513;
    *(uint8_t*)0x7fff001fef3b = t514;
    *(uint8_t*)0x7fff001fef3a = t515;
    *(uint8_t*)0x7fff001fef39 = t516;
    *(uint64_t*)0x7fff001fef38 = v9207;

    // 0x141ff905f: mov qword ptr [r9 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t517;
    *(uint8_t*)0x7fff001fef66 = t518;
    *(uint8_t*)0x7fff001fef65 = t519;
    *(uint8_t*)0x7fff001fef64 = t520;
    *(uint8_t*)0x7fff001fef63 = t521;
    *(uint8_t*)0x7fff001fef62 = t522;
    *(uint8_t*)0x7fff001fef61 = t523;
    *(uint64_t*)0x7fff001fef60 = v9308;

    // 0x141ff90b0: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v9390;

    // 0x141ff9192: mov qword ptr [rdi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t524;
    *(uint8_t*)0x7fff001fef9e = t525;
    *(uint8_t*)0x7fff001fef9d = t526;
    *(uint8_t*)0x7fff001fef9c = t527;
    *(uint8_t*)0x7fff001fef9b = t528;
    *(uint8_t*)0x7fff001fef9a = t529;
    *(uint8_t*)0x7fff001fef99 = t530;
    *(uint64_t*)0x7fff001fef98 = v9625;

    // 0x141ff91ae: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9662;

    // 0x141ff9234: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x6d;
    *(uint8_t*)0x7fff001fefde = 0x33;
    *(uint8_t*)0x7fff001fefdd = 0xfb;
    *(uint8_t*)0x7fff001fefdc = 0x2d;
    *(uint8_t*)0x7fff001fefdb = 0x2c;
    *(uint8_t*)0x7fff001fefda = 0x22;
    *(uint8_t*)0x7fff001fefd9 = 0xdd;
    *(uint64_t*)0x7fff001fefd8 = v9799;

    // 0x141ff924f: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xd6;
    *(uint8_t*)0x7fff001fefe6 = 0xe7;
    *(uint8_t*)0x7fff001fefe5 = 0xb1;
    *(uint8_t*)0x7fff001fefe4 = 0x99;
    *(uint8_t*)0x7fff001fefe3 = 0x23;
    *(uint8_t*)0x7fff001fefe2 = 0x7d;
    *(uint8_t*)0x7fff001fefe1 = 0x8d;
    *(uint64_t*)0x7fff001fefe0 = v9828;

    // 0x1403a2384: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x23;
    *(uint64_t*)0x7fff001fee38 = 0x1403a2389;

    // 0x1403a2391: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x23;
    *(uint64_t*)0x7fff001feff8 = 0x1403a2395;

    // 0x14003ef16: push rsi
    *(uint8_t*)0x7fff001feff7 = t531;
    *(uint8_t*)0x7fff001feff6 = t532;
    *(uint8_t*)0x7fff001feff5 = t533;
    *(uint8_t*)0x7fff001feff4 = t534;
    *(uint8_t*)0x7fff001feff3 = t535;
    *(uint8_t*)0x7fff001feff2 = t536;
    *(uint8_t*)0x7fff001feff1 = t537;
    *(uint64_t*)0x7fff001feff0 = v10085;

    // 0x14003ef17: push rbx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v10115;

    // 0x14003ef8d: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x3;
    *(uint8_t*)0x7fff001fefb9 = 0xef;
    *(uint64_t*)0x7fff001fefb8 = 0x14003ef8f;

    // 0x18641a7b6c146bf7: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
