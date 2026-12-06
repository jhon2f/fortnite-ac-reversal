# Devirtualized pseudocode — chain driver_1403feefd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403feefd` |
| seed | `0xb14cc600c4981e6b` |
| insns_emulated | `3466` |
| expected_insns | `1006` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6f9b967ccf4f3c6c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 953 |
| raw mem_writes | 5873 |
| stmts after lifting | 2114 |
| constant-only writes before fold | 1124 |
| constant-only writes after fold  | 1124 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 590 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x6f9b967ccf4f29b0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x6f9b967ccf4f3c6e
```

## CSE common sub-expressions

```
    t1 = (v4171 ^ v4169)
    t2 = (v4175 * v4169)
    t3 = (v4186 >> 0x3c)
    t4 = (v4195 >> 0x20)
    t5 = (v4197 >> (zext<64>(extract<7:0>(v4188)) & 0x3f))
    t6 = (v4213 ^ v4211)
    t7 = (v4215 * v4211)
    t8 = (v4226 >> 0x3c)
    t9 = (v4235 >> 0x20)
   t10 = (v4237 >> (zext<64>(extract<7:0>(v4228)) & 0x3f))
   t11 = (v4204 ^ v4182)
   t12 = (v4251 * v4169)
   t13 = (v4244 ^ v4222)
   t14 = (v4262 * v4211)
   t15 = (v4275 ^ v4273)
   t16 = (v4277 * v4273)
   t17 = (v4288 >> 0x3c)
   t18 = (v4297 >> 0x20)
   t19 = (v4299 >> (zext<64>(extract<7:0>(v4290)) & 0x3f))
   t20 = (v4306 ^ v4284)
   t21 = (v4313 * v4273)
   t22 = (v4320 ^ v4258)
   t23 = (v4333 ^ v4331)
   t24 = (v4346 * v4331)
   t25 = (v4357 >> 0x3c)
   t26 = (v4366 >> 0x20)
   t27 = (v4368 >> (zext<64>(extract<7:0>(v4359)) & 0x3f))
   t28 = (v4382 ^ v4324)
   t29 = (v4375 ^ v4353)
   t30 = (v4391 * v4331)
   t31 = (v4398 ^ v4258)
   t32 = (v4409 ^ v4402)
   t33 = (v4269 ^ v4258)
   t34 = (v4436 + v4418)
   t35 = (v4411 | v4384)
   t36 = concat(0x0, ((v4458 == 1) ? 0x1 : 0x0))
   t37 = (v4464 ^ v4462)
   t38 = (v4466 * v4462)
   t39 = (v4477 >> 0x3c)
   t40 = (v4486 >> 0x20)
   t41 = (v4488 >> (zext<64>(extract<7:0>(v4479)) & 0x3f))
   t42 = (v4495 ^ v4473)
   t43 = (v4502 * v4462)
   t44 = (v4509 ^ v4258)
   t45 = concat(0x0, ((v4528 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4534)
   t47 = (v4438 * v4542)
   t48 = (v4785 - v4770)
   t49 = concat(extract<63:8>(v4542), 0x0)
   t50 = (v4808 + v4770)
   t51 = (v5009 - v5001)
   t52 = (v5019 + v5011)
   t53 = (v5033 ^ v5031)
   t54 = (v5035 * v5031)
   t55 = (v5046 >> 0x3c)
   t56 = (v5055 >> 0x20)
   t57 = (v5057 >> (zext<64>(extract<7:0>(v5048)) & 0x3f))
   t58 = (v5064 ^ v5042)
   t59 = (v5085 * v5031)
   t60 = (v5098 ^ v5096)
   t61 = (v5100 * v5096)
   t62 = (v5111 >> 0x3c)
   t63 = (v5120 >> 0x20)
   t64 = (v5122 >> (zext<64>(extract<7:0>(v5113)) & 0x3f))
   t65 = (v5129 ^ v5107)
   t66 = (v5136 * v5096)
   t67 = (v5143 ^ v5092)
   t68 = (v5156 ^ v5154)
   t69 = (v5158 * v5154)
   t70 = (v5169 >> 0x3c)
   t71 = (v5178 >> 0x20)
   t72 = (v5180 >> (zext<64>(extract<7:0>(v5171)) & 0x3f))
   t73 = (v5194 ^ v5147)
   t74 = (v5187 ^ v5165)
   t75 = (v5203 * v5154)
   t76 = (v5210 ^ v5092)
   t77 = (v5221 ^ v5214)
   t78 = (v5254 - v5083)
   t79 = (v5223 | v5196)
   t80 = concat(extract<63:8>(v5283), ((v5288 == 1) ? 0x1 : 0x0))
   t81 = (v5305 ^ v5292)
   t82 = (v5307 * v5292)
   t83 = (v5318 >> 0x3c)
   t84 = (v5327 >> 0x20)
   t85 = (v5329 >> (zext<64>(extract<7:0>(v5320)) & 0x3f))
   t86 = concat(extract<63:8>(v5283), (((v5288 == 1) ? 0x1 : 0x0) & 0x1))
   t87 = (v5336 ^ v5314)
   t88 = (v5350 * v5292)
   t89 = (v5357 ^ v5092)
   t90 = concat(0x0, ((v5383 == 1) ? 0x1 : 0x0))
   t91 = (v5389 ^ v5387)
   t92 = (v5391 * v5387)
   t93 = (v5402 >> 0x3c)
   t94 = (v5411 >> 0x20)
   t95 = (v5413 >> (zext<64>(extract<7:0>(v5404)) & 0x3f))
   t96 = zext<?>(v5428)
   t97 = zext<?>(v5431)
   t98 = (v5420 ^ v5398)
   t99 = (v5450 * v5387)
  t100 = (v5457 ^ v5092)
  t101 = (v5479 - v5083)
  t102 = (v5481 - v5281)
  t103 = (v5565 + v5502)
  t104 = (v5720 * v5432)
  t105 = (v5510 + v5722)
  t106 = (v5748 + v5489)
  t107 = (v5758 - v5750)
  t108 = (v6067 - v5083)
  t109 = (v6069 - v5281)
  t110 = (v6077 - v5722)
  t111 = (v6101 + v6093)
  t112 = (v5750 + v5794)
  t113 = (v6127 + v6119)
  t114 = (v6196 * v4535)
  t115 = -(v6202)
  t116 = (v6198 + v6246)
  t117 = (v6188 - v6250)
  t118 = (v6274 - v6202)
  t119 = (v6276 - v6246)
  t120 = (v6202 + v6246)
  t121 = (v6306 + v6308)
  t122 = (v6258 - v6308)
  t123 = (v6352 - v6246)
  t124 = (v6368 - v6302)
  t125 = (v6384 * v6386)
  t126 = (v6310 + v6388)
  t127 = (v6376 - v6388)
  t128 = (v6344 - v6388)
  t129 = (v6473 * v6471)
  t130 = (v6475 + v6465)
  t131 = (v6487 - v6465)
  t132 = (v6467 * v6497)
  t133 = (v6489 + v6499)
  t134 = (v6511 | v6300)
  t135 = (v6503 * v6520)
  t136 = (v6479 + v6538)
  t137 = (v6499 - v6538)
  t138 = concat(extract<63:8>(v6623), 0x1)
  t139 = concat(extract<63:8>(v6623), 0x0)
  t140 = (v6665 | v6386)
  t141 = (v6692 * v6497)
  t142 = (v6699 + v6471)
  t143 = (v6703 + 0x1)
  t144 = (v6705 * v6465)
  t145 = (v6729 - v6720)
  t146 = (v6750 & v6739)
  t147 = (v6759 >> 0x26)
  t148 = zext<?>(v6779)
  t149 = zext<?>(v6795)
  t150 = (v6739 & v6731)
  t151 = zext<?>(v6819)
  t152 = (v6820 << 0x26)
  t153 = (v6828 | v6804)
  t154 = (v6853 & v6842)
  t155 = (v6871 >> 0x23)
  t156 = zext<?>(v6882)
  t157 = zext<?>(v6898)
  t158 = (v6842 & v6731)
  t159 = zext<?>(v6922)
  t160 = (v6923 << 0x23)
  t161 = (v6942 | v6907)
  t162 = (v6949 - v6835)
  t163 = (v6966 + v6835)
  t164 = (v6978 - v6970)
  t165 = (v6980 * v6520)
  t166 = (v6996 & v6992)
  t167 = (v6727 & v6992)
  t168 = (v6994 >> 0x25)
  t169 = zext<?>(v7028)
  t170 = zext<?>(v7044)
  t171 = (v6731 & v6992)
  t172 = zext<?>(v7068)
  t173 = (v7069 << 0x25)
  t174 = (v7088 | v7053)
  t175 = (v7102 - v6970)
  t176 = (v7104 - v6988)
  t177 = (v7124 + v6988)
  t178 = (v7193 * v7195)
  t179 = (v7201 + v7197)
  t180 = (v7197 - v7211)
  t181 = (v7217 + v7225)
  t182 = (v7095 - v7339)
  t183 = (v7331 * v7357)
  t184 = (v7364 + v7323)
  t185 = (v7182 | v7355)
  t186 = (v7396 * v7389)
  t187 = (v7402 + v7398)
  t188 = (v7404 * v5835)
  t189 = zext<?>(v7450)
  t190 = zext<?>(v7462)
  t191 = concat(extract<63:8>(v7451), 0x64)
  t192 = concat(extract<63:8>(v7451), 0x65)
  t193 = zext<?>(v7481)
  t194 = zext<?>(v7501)
  t195 = (v7511 * v7493)
  t196 = (v7541 + v7543)
  t197 = (v7563 + v7561)
  t198 = (v7565 * v7355)
  t199 = (v7585 + v7577)
  t200 = -(v7577)
  t201 = (v7628 - v7626)
  t202 = (v7638 + v7630)
  t203 = (v7626 + v7543)
  t204 = (v7658 + v7656)
  t205 = (v7699 + v7691)
  t206 = (v7691 - v7709)
  t207 = (v7225 + v7713)
  t208 = (v7721 * v7355)
  t209 = (v7713 - v7729)
  t210 = (v7741 + v7733)
  t211 = (v7458 * v7755)
  t212 = (v7761 + v7755)
  t213 = (v7757 + v2900)
  t214 = (v7781 + v7211)
  t215 = (v7797 + v7709)
  t216 = (v7805 + v7729)
  t217 = (v7837 + v7829)
  t218 = (v7839 + v6141)
  t219 = extract<63:56>(v2048)
  t220 = extract<55:48>(v2048)
  t221 = extract<47:40>(v2048)
  t222 = extract<39:32>(v2048)
  t223 = extract<31:24>(v2048)
  t224 = extract<23:16>(v2048)
  t225 = extract<15:8>(v2048)
  t226 = extract<63:56>(v2050)
  t227 = extract<55:48>(v2050)
  t228 = extract<47:40>(v2050)
  t229 = extract<39:32>(v2050)
  t230 = extract<31:24>(v2050)
  t231 = extract<23:16>(v2050)
  t232 = extract<15:8>(v2050)
  t233 = extract<63:56>(v2054)
  t234 = extract<55:48>(v2054)
  t235 = extract<47:40>(v2054)
  t236 = extract<39:32>(v2054)
  t237 = extract<31:24>(v2054)
  t238 = extract<23:16>(v2054)
  t239 = extract<15:8>(v2054)
  t240 = extract<63:56>(v2058)
  t241 = extract<55:48>(v2058)
  t242 = extract<47:40>(v2058)
  t243 = extract<39:32>(v2058)
  t244 = extract<31:24>(v2058)
  t245 = extract<23:16>(v2058)
  t246 = extract<15:8>(v2058)
  t247 = extract<63:56>(v2056)
  t248 = extract<55:48>(v2056)
  t249 = extract<47:40>(v2056)
  t250 = extract<39:32>(v2056)
  t251 = extract<31:24>(v2056)
  t252 = extract<23:16>(v2056)
  t253 = extract<15:8>(v2056)
  t254 = extract<63:56>(v2051)
  t255 = extract<55:48>(v2051)
  t256 = extract<47:40>(v2051)
  t257 = extract<39:32>(v2051)
  t258 = extract<31:24>(v2051)
  t259 = extract<23:16>(v2051)
  t260 = extract<15:8>(v2051)
  t261 = extract<63:56>(v2053)
  t262 = extract<55:48>(v2053)
  t263 = extract<47:40>(v2053)
  t264 = extract<39:32>(v2053)
  t265 = extract<31:24>(v2053)
  t266 = extract<23:16>(v2053)
  t267 = extract<15:8>(v2053)
  t268 = extract<63:56>(v2055)
  t269 = extract<55:48>(v2055)
  t270 = extract<47:40>(v2055)
  t271 = extract<39:32>(v2055)
  t272 = extract<31:24>(v2055)
  t273 = extract<23:16>(v2055)
  t274 = extract<15:8>(v2055)
  t275 = extract<63:56>(v2057)
  t276 = extract<55:48>(v2057)
  t277 = extract<47:40>(v2057)
  t278 = extract<39:32>(v2057)
  t279 = extract<31:24>(v2057)
  t280 = extract<23:16>(v2057)
  t281 = extract<15:8>(v2057)
  t282 = extract<63:56>(v2403)
  t283 = extract<55:48>(v2403)
  t284 = extract<47:40>(v2403)
  t285 = extract<39:32>(v2403)
  t286 = extract<31:24>(v2403)
  t287 = extract<23:16>(v2403)
  t288 = extract<15:8>(v2403)
  t289 = extract<63:56>(v2059)
  t290 = extract<55:48>(v2059)
  t291 = extract<47:40>(v2059)
  t292 = extract<39:32>(v2059)
  t293 = extract<31:24>(v2059)
  t294 = extract<23:16>(v2059)
  t295 = extract<15:8>(v2059)
  t296 = extract<63:56>(v2049)
  t297 = extract<55:48>(v2049)
  t298 = extract<47:40>(v2049)
  t299 = extract<39:32>(v2049)
  t300 = extract<31:24>(v2049)
  t301 = extract<23:16>(v2049)
  t302 = extract<15:8>(v2049)
  t303 = extract<63:56>(v4173)
  t304 = extract<55:48>(v4173)
  t305 = extract<47:40>(v4173)
  t306 = extract<39:32>(v4173)
  t307 = extract<31:24>(v4173)
  t308 = extract<23:16>(v4173)
  t309 = extract<15:8>(v4173)
  t310 = extract<63:56>(v4418)
  t311 = extract<55:48>(v4418)
  t312 = extract<47:40>(v4418)
  t313 = extract<39:32>(v4418)
  t314 = extract<31:24>(v4418)
  t315 = extract<23:16>(v4418)
  t316 = extract<15:8>(v4418)
  t317 = (v4513 - v4520)
  t318 = (extract<31:0>(v4532) & extract<31:0>(v4460))
  t319 = extract<63:56>(v4535)
  t320 = extract<55:48>(v4535)
  t321 = extract<47:40>(v4535)
  t322 = extract<39:32>(v4535)
  t323 = extract<31:24>(v4534)
  t324 = extract<23:16>(v4534)
  t325 = extract<15:8>(v4534)
  t326 = extract<63:56>(v5029)
  t327 = extract<55:48>(v5029)
  t328 = extract<47:40>(v5029)
  t329 = extract<39:32>(v5029)
  t330 = extract<31:24>(v5029)
  t331 = extract<23:16>(v5029)
  t332 = extract<15:8>(v5029)
  t333 = (v5361 - v5368)
  t334 = (((v5288 == 1) ? 0x1 : 0x0) & 0x1)
  t335 = zext<?>(v5427)
  t336 = (extract<31:0>(v5385) & v5428)
  t337 = extract<63:56>(v5432)
  t338 = extract<55:48>(v5432)
  t339 = extract<47:40>(v5432)
  t340 = extract<39:32>(v5432)
  t341 = extract<31:24>(v5431)
  t342 = extract<23:16>(v5431)
  t343 = extract<15:8>(v5431)
  t344 = extract<63:56>(v5461)
  t345 = extract<55:48>(v5461)
  t346 = extract<47:40>(v5461)
  t347 = extract<39:32>(v5461)
  t348 = extract<31:24>(v5461)
  t349 = extract<23:16>(v5461)
  t350 = extract<15:8>(v5461)
  t351 = extract<63:56>(v5083)
  t352 = extract<55:48>(v5083)
  t353 = extract<47:40>(v5083)
  t354 = extract<39:32>(v5083)
  t355 = extract<31:24>(v5083)
  t356 = extract<23:16>(v5083)
  t357 = extract<15:8>(v5083)
  t358 = extract<63:56>(v5281)
  t359 = extract<55:48>(v5281)
  t360 = extract<47:40>(v5281)
  t361 = extract<39:32>(v5281)
  t362 = extract<31:24>(v5281)
  t363 = extract<23:16>(v5281)
  t364 = extract<15:8>(v5281)
  t365 = extract<63:56>(v5722)
  t366 = extract<55:48>(v5722)
  t367 = extract<47:40>(v5722)
  t368 = extract<39:32>(v5722)
  t369 = extract<31:24>(v5722)
  t370 = extract<23:16>(v5722)
  t371 = extract<15:8>(v5722)
  t372 = extract<63:56>(v5809)
  t373 = extract<55:48>(v5809)
  t374 = extract<47:40>(v5809)
  t375 = extract<39:32>(v5809)
  t376 = extract<31:24>(v5809)
  t377 = extract<23:16>(v5809)
  t378 = extract<15:8>(v5809)
  t379 = extract<63:56>(v5822)
  t380 = extract<55:48>(v5822)
  t381 = extract<47:40>(v5822)
  t382 = extract<39:32>(v5822)
  t383 = extract<31:24>(v5822)
  t384 = extract<23:16>(v5822)
  t385 = extract<15:8>(v5822)
  t386 = extract<63:56>(v5835)
  t387 = extract<55:48>(v5835)
  t388 = extract<47:40>(v5835)
  t389 = extract<39:32>(v5835)
  t390 = extract<31:24>(v5835)
  t391 = extract<23:16>(v5835)
  t392 = extract<15:8>(v5835)
  t393 = extract<63:56>(v5848)
  t394 = extract<55:48>(v5848)
  t395 = extract<47:40>(v5848)
  t396 = extract<39:32>(v5848)
  t397 = extract<31:24>(v5848)
  t398 = extract<23:16>(v5848)
  t399 = extract<15:8>(v5848)
  t400 = extract<63:56>(v6141)
  t401 = extract<55:48>(v6141)
  t402 = extract<47:40>(v6141)
  t403 = extract<39:32>(v6141)
  t404 = extract<31:24>(v6141)
  t405 = extract<23:16>(v6141)
  t406 = extract<15:8>(v6141)
  t407 = extract<63:56>(v6520)
  t408 = extract<55:48>(v6520)
  t409 = extract<47:40>(v6520)
  t410 = extract<39:32>(v6520)
  t411 = extract<31:24>(v6520)
  t412 = extract<23:16>(v6520)
  t413 = extract<15:8>(v6520)
  t414 = extract<63:56>(v6623)
  t415 = extract<55:48>(v6623)
  t416 = extract<47:40>(v6623)
  t417 = extract<39:32>(v6623)
  t418 = extract<31:24>(v6623)
  t419 = extract<23:16>(v6623)
  t420 = extract<15:8>(v6623)
  t421 = extract<63:56>(v6455)
  t422 = extract<55:48>(v6455)
  t423 = extract<47:40>(v6455)
  t424 = extract<39:32>(v6455)
  t425 = extract<31:24>(v6455)
  t426 = extract<23:16>(v6455)
  t427 = extract<15:8>(v6455)
  t428 = extract<31:0>(v6761)
  t429 = (extract<31:0>(v6761) + zext<?>(v6789))
  t430 = (v6752 - v6804)
  t431 = (v6795 - (v6779 + zext<?>(v6813)))
  t432 = extract<31:0>(v6873)
  t433 = (extract<31:0>(v6873) + zext<?>(v6892))
  t434 = (v6855 - v6907)
  t435 = (v6898 - (v6882 + zext<?>(v6916)))
  t436 = extract<63:56>(v6582)
  t437 = extract<55:48>(v6582)
  t438 = extract<47:40>(v6582)
  t439 = extract<39:32>(v6582)
  t440 = extract<31:24>(v6582)
  t441 = extract<23:16>(v6582)
  t442 = extract<15:8>(v6582)
  t443 = extract<31:0>(v7019)
  t444 = (v7005 - v7053)
  t445 = (v7044 - (v7028 + zext<?>(v7062)))
  t446 = extract<63:56>(v6712)
  t447 = extract<55:48>(v6712)
  t448 = extract<47:40>(v6712)
  t449 = extract<39:32>(v6712)
  t450 = extract<31:24>(v6712)
  t451 = extract<23:16>(v6712)
  t452 = extract<15:8>(v6712)
  t453 = extract<63:56>(v7132)
  t454 = extract<55:48>(v7132)
  t455 = extract<47:40>(v7132)
  t456 = extract<39:32>(v7132)
  t457 = extract<31:24>(v7132)
  t458 = extract<23:16>(v7132)
  t459 = extract<15:8>(v7132)
  t460 = extract<63:56>(v7368)
  t461 = extract<55:48>(v7368)
  t462 = extract<47:40>(v7368)
  t463 = extract<39:32>(v7368)
  t464 = extract<31:24>(v7368)
  t465 = extract<23:16>(v7368)
  t466 = extract<15:8>(v7368)
  t467 = extract<63:56>(v7412)
  t468 = extract<55:48>(v7412)
  t469 = extract<47:40>(v7412)
  t470 = extract<39:32>(v7412)
  t471 = extract<31:24>(v7412)
  t472 = extract<23:16>(v7412)
  t473 = extract<15:8>(v7412)
  t474 = extract<63:56>(v7427)
  t475 = extract<55:48>(v7427)
  t476 = extract<47:40>(v7427)
  t477 = extract<39:32>(v7427)
  t478 = extract<31:24>(v7427)
  t479 = extract<23:16>(v7427)
  t480 = extract<15:8>(v7427)
  t481 = (0x64 & v4534)
  t482 = (extract<31:0>(v7460) | v7450)
  t483 = (0x65 & v7462)
  t484 = (v7481 & 0x1)
  t485 = extract<63:56>(v7522)
  t486 = extract<55:48>(v7522)
  t487 = extract<47:40>(v7522)
  t488 = extract<39:32>(v7522)
  t489 = extract<31:24>(v7522)
  t490 = extract<23:16>(v7522)
  t491 = extract<15:8>(v7522)
  t492 = extract<63:56>(v7607)
  t493 = extract<55:48>(v7607)
  t494 = extract<47:40>(v7607)
  t495 = extract<39:32>(v7607)
  t496 = extract<31:24>(v7607)
  t497 = extract<23:16>(v7607)
  t498 = extract<15:8>(v7607)
  t499 = extract<63:56>(v7672)
  t500 = extract<55:48>(v7672)
  t501 = extract<47:40>(v7672)
  t502 = extract<39:32>(v7672)
  t503 = extract<31:24>(v7672)
  t504 = extract<23:16>(v7672)
  t505 = extract<15:8>(v7672)
  t506 = extract<7:0>(v7915)
  t507 = (0x2 * extract<7:0>(v7915))
  t508 = (0x3 * extract<7:0>(v7915))
  t509 = (0x4 * extract<7:0>(v7915))
  t510 = (0x5 * extract<7:0>(v7915))
  t511 = (0x6 * extract<7:0>(v7915))
  t512 = (0x7 * extract<7:0>(v7915))
  t513 = (0x8 * extract<7:0>(v7915))
  t514 = (0x9 * extract<7:0>(v7915))
  t515 = (0xa * extract<7:0>(v7915))
  t516 = (0xb * extract<7:0>(v7915))
  t517 = (0xc * extract<7:0>(v7915))
  t518 = (0xd * extract<7:0>(v7915))
  t519 = (0xe * extract<7:0>(v7915))
  t520 = (0xf * extract<7:0>(v7915))
  t521 = (0x10 * extract<7:0>(v7915))
  t522 = (0x11 * extract<7:0>(v7915))
  t523 = (0x12 * extract<7:0>(v7915))
  t524 = (0x13 * extract<7:0>(v7915))
  t525 = (0x14 * extract<7:0>(v7915))
  t526 = (0x15 * extract<7:0>(v7915))
  t527 = (0x16 * extract<7:0>(v7915))
  t528 = (0x17 * extract<7:0>(v7915))
  t529 = (0x18 * extract<7:0>(v7915))
  t530 = (0x19 * extract<7:0>(v7915))
  t531 = (0x1a * extract<7:0>(v7915))
  t532 = (0x1b * extract<7:0>(v7915))
  t533 = (0x1c * extract<7:0>(v7915))
  t534 = (0x1d * extract<7:0>(v7915))
  t535 = (0x1e * extract<7:0>(v7915))
  t536 = (0x1f * extract<7:0>(v7915))
  t537 = (0x20 * extract<7:0>(v7915))
  t538 = (0x21 * extract<7:0>(v7915))
  t539 = (0x22 * extract<7:0>(v7915))
  t540 = (0x23 * extract<7:0>(v7915))
  t541 = (0x24 * extract<7:0>(v7915))
  t542 = (0x25 * extract<7:0>(v7915))
  t543 = (0x26 * extract<7:0>(v7915))
  t544 = (0x27 * extract<7:0>(v7915))
  t545 = (0x28 * extract<7:0>(v7915))
  t546 = (0x29 * extract<7:0>(v7915))
  t547 = (0x2a * extract<7:0>(v7915))
  t548 = (0x2b * extract<7:0>(v7915))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425dc85f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410fbf07: mov rbp, rsp
    rbp = v2770;

    // 0x1410fbf11: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1410fbf19: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1410fbf6f: imul r8, rdi
    r8 = v2857;

    // 0x1410fbf73: mov rbx, rdi
    rbx = v2836;

    // 0x1410fbf93: mov rdi, rdx
    rdi = v2792;

    // 0x1410fbf99: mov rdx, rax
    rdx = v2892;

    // 0x1410fbfac: imul rcx, rsi
    rcx = v2922;

    // 0x1410fbfb0: mov r10, rsi
    r10 = v2888;

    // 0x1410fbfd7: mov r9, rsi
    r9 = v2967;

    // 0x1410fc00b: add r8, rsi
    r8 = v3029;

    // 0x1410fc03c: imul rcx, rbx
    rcx = v3084;

    // 0x1410fc06d: imul r8, rbx
    r8 = v3132;

    // 0x1410fc08c: imul rdx, r10
    rdx = v3173;

    // 0x1410fc0b0: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1410fc0c9: add r8, rsi
    r8 = v3264;

    // 0x1410fc0ed: imul rsi, r10
    rsi = v3310;

    // 0x1410fc118: add rsi, rcx
    rsi = v3361;

    // 0x1410fc11f: mov rcx, r12
    rcx = v2673;

    // 0x1410fc154: mov r14, qword ptr [rcx + 0xf0]
    r14 = v2406;

    // 0x1410fc160: mov r15, r14
    r15 = v3448;

    // 0x1410fc166: mov rax, r14
    rax = v3448;

    // 0x1410fc170: imul r10, rbx
    r10 = v3440;

    // 0x1410fc17b: mov rsi, r9
    rsi = v3481;

    // 0x1410fc189: add rsi, r13
    rsi = v3494;

    // 0x1410fc193: mov rdx, rcx
    rdx = v3506;

    // 0x1410fc19a: add rdx, rsi
    rdx = v3498;

    // 0x1410fc1ff: mov rax, r14
    rax = v3448;

    // 0x1410fc218: mov r15, r11
    r15 = v3536;

    // 0x1410fc2e0: mov rax, qword ptr [rbp - 0xa8]
    rax = v2900;

    // 0x1410fc304: mov r15, qword ptr [rbp - 0x10]
    r15 = v2794;

    // 0x1410fc30e: mov r13, qword ptr [rbp - 0x30]
    r13 = v2934;

    // 0x1410fc312: imul rdx, r13
    rdx = v4073;

    // 0x1410fc33b: add rax, rsi
    rax = v4134;

    // 0x1410fc342: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x1410fc346: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1410fc358: mov rsi, rax
    rsi = v4167;

    // 0x1410fc35b: mov r10, rax
    r10 = v4167;

    // 0x1410fc35e: xor rsi, rdx
    rsi = t1;

    // 0x1410fc361: imul rsi, rdx
    rsi = t2;

    // 0x1410fc365: mov rcx, rsi
    rcx = v4182;

    // 0x1410fc368: shr rcx, 0x3c
    rcx = t3;

    // 0x1410fc36c: mov rax, rsi
    rax = v4182;

    // 0x1410fc36f: shr rax, 0x20
    rax = t4;

    // 0x1410fc373: shr rax, cl
    rax = t5;

    // 0x1410fc380: mov r8, r10
    r8 = v4173;

    // 0x1410fc383: xor r8, rdi
    r8 = t6;

    // 0x1410fc386: imul r8, rdi
    r8 = t7;

    // 0x1410fc38a: mov rcx, r8
    rcx = v4222;

    // 0x1410fc38d: shr rcx, 0x3c
    rcx = t8;

    // 0x1410fc391: mov r9, r8
    r9 = v4222;

    // 0x1410fc394: shr r9, 0x20
    r9 = t9;

    // 0x1410fc398: shr r9, cl
    r9 = t10;

    // 0x1410fc39b: xor rax, rsi
    rax = t11;

    // 0x1410fc39e: imul rax, rdx
    rax = t12;

    // 0x1410fc3a2: xor r9, r8
    r9 = t13;

    // 0x1410fc3a5: imul r9, rdi
    r9 = t14;

    // 0x1410fc3b3: mov rdi, r10
    rdi = v4173;

    // 0x1410fc3b6: xor rdi, rsi
    rdi = t15;

    // 0x1410fc3b9: imul rdi, rsi
    rdi = t16;

    // 0x1410fc3bd: mov rcx, rdi
    rcx = v4284;

    // 0x1410fc3c0: shr rcx, 0x3c
    rcx = t17;

    // 0x1410fc3c4: mov rdx, rdi
    rdx = v4284;

    // 0x1410fc3c7: shr rdx, 0x20
    rdx = t18;

    // 0x1410fc3cb: shr rdx, cl
    rdx = t19;

    // 0x1410fc3ce: xor rdx, rdi
    rdx = t20;

    // 0x1410fc3d1: imul rdx, rsi
    rdx = t21;

    // 0x1410fc3d5: xor rdx, rax
    rdx = t22;

    // 0x1410fc3e2: mov rdi, r10
    rdi = v4173;

    // 0x1410fc3ec: xor rdi, rsi
    rdi = t23;

    // 0x1410fc3ef: imul rdi, rsi
    rdi = t24;

    // 0x1410fc3f3: mov rcx, rdi
    rcx = v4353;

    // 0x1410fc3f6: shr rcx, 0x3c
    rcx = t25;

    // 0x1410fc3fa: mov r8, rdi
    r8 = v4353;

    // 0x1410fc3fd: shr r8, 0x20
    r8 = t26;

    // 0x1410fc401: shr r8, cl
    r8 = t27;

    // 0x1410fc40e: xor rcx, rdx
    rcx = t28;

    // 0x1410fc411: xor r8, rdi
    r8 = t29;

    // 0x1410fc414: imul r8, rsi
    r8 = t30;

    // 0x1410fc418: xor r8, rax
    r8 = t31;

    // 0x1410fc425: xor rdi, r8
    rdi = t32;

    // 0x1410fc428: xor r9, rax
    r9 = t33;

    // 0x1410fc43c: add rdx, r9
    rdx = t34;

    // 0x1410fc441: or rdi, rcx
    rdi = t35;

    // 0x1410fc444: sete sil
    rsi = t36;

    // 0x1410fc452: mov r8, r10
    r8 = v4173;

    // 0x1410fc455: xor r8, rdi
    r8 = t37;

    // 0x1410fc458: imul r8, rdi
    r8 = t38;

    // 0x1410fc45c: mov rcx, r8
    rcx = v4473;

    // 0x1410fc45f: shr rcx, 0x3c
    rcx = t39;

    // 0x1410fc463: mov r9, r8
    r9 = v4473;

    // 0x1410fc466: shr r9, 0x20
    r9 = t40;

    // 0x1410fc46a: shr r9, cl
    r9 = t41;

    // 0x1410fc46d: xor r9, r8
    r9 = t42;

    // 0x1410fc470: imul r9, rdi
    r9 = t43;

    // 0x1410fc474: xor r9, rax
    r9 = t44;

    // 0x1410fc489: sete al
    rax = t45;

    // 0x1410fc48c: and eax, esi
    rax = t46;

    // 0x1410fc48e: mov rbx, rax
    rbx = v4535;

    // 0x1410fc4b0: mov rsi, r10
    rsi = v4557;

    // 0x1410fc4b3: xor rsi, rax
    rsi = v4561;

    // 0x1410fc4ba: mov rcx, rsi
    rcx = v4572;

    // 0x1410fc4c1: mov r11, rsi
    r11 = v4572;

    // 0x1410fc4d5: mov r8, r10
    r8 = v4557;

    // 0x1410fc4d8: xor r8, rdi
    r8 = v4601;

    // 0x1410fc4df: mov rcx, r8
    rcx = v4612;

    // 0x1410fc4e6: mov r9, r8
    r9 = v4612;

    // 0x1410fc50e: mov r8, rax
    r8 = v4672;

    // 0x1410fc522: mov rsi, r10
    rsi = v4557;

    // 0x1410fc525: xor rsi, rax
    rsi = v4692;

    // 0x1410fc52c: mov rcx, rsi
    rcx = v4703;

    // 0x1410fc533: mov rdi, rsi
    rdi = v4703;

    // 0x1410fc558: imul rdx, rbx
    rdx = t47;

    // 0x1410fc55c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2869;

    // 0x1410fc56f: sub rax, rdx
    rax = t48;

    // 0x1410fc57c: imul rax, rcx
    rax = v4787;

    // 0x1410fc580: mov rcx, r8
    rcx = v4679;

    // 0x1410fc586: sete bl
    rbx = t49;

    // 0x1410fc589: and bl, sil
    rbx = t49;

    // 0x1410fc596: mov rdi, r10
    rdi = v4557;

    // 0x1410fc599: xor rdi, rsi
    rdi = v4830;

    // 0x1410fc5a0: mov rcx, rdi
    rcx = v4841;

    // 0x1410fc5a7: mov r8, rdi
    r8 = v4841;

    // 0x1410fc5dd: mov r8, rsi
    r8 = v4914;

    // 0x1410fc5ee: xor r10, rsi
    r10 = v4934;

    // 0x1410fc5f5: mov rcx, r10
    rcx = v4943;

    // 0x1410fc5fc: mov rdi, r10
    rdi = v4943;

    // 0x1410fc617: add rax, rdx
    rax = t50;

    // 0x1410fc61a: mov rcx, rdi
    rcx = v4983;

    // 0x1410fc61d: sub rcx, rax
    rcx = t51;

    // 0x1410fc62a: add r9, rcx
    r9 = t52;

    // 0x1410fc62d: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x1410fc63f: mov rdi, r10
    rdi = v5029;

    // 0x1410fc642: xor rdi, rsi
    rdi = t53;

    // 0x1410fc645: imul rdi, rsi
    rdi = t54;

    // 0x1410fc649: mov rcx, rdi
    rcx = v5042;

    // 0x1410fc64c: shr rcx, 0x3c
    rcx = t55;

    // 0x1410fc650: mov rdx, rdi
    rdx = v5042;

    // 0x1410fc653: shr rdx, 0x20
    rdx = t56;

    // 0x1410fc657: shr rdx, cl
    rdx = t57;

    // 0x1410fc65e: add r9, rax
    r9 = v5001;

    // 0x1410fc661: mov r11, r9
    r11 = v5075;

    // 0x1410fc664: xor rdx, rdi
    rdx = t58;

    // 0x1410fc667: imul rdx, rsi
    rdx = t59;

    // 0x1410fc675: mov rdi, r10
    rdi = v5029;

    // 0x1410fc678: xor rdi, rsi
    rdi = t60;

    // 0x1410fc67b: imul rdi, rsi
    rdi = t61;

    // 0x1410fc67f: mov rcx, rdi
    rcx = v5107;

    // 0x1410fc682: shr rcx, 0x3c
    rcx = t62;

    // 0x1410fc686: mov rax, rdi
    rax = v5107;

    // 0x1410fc689: shr rax, 0x20
    rax = t63;

    // 0x1410fc68d: shr rax, cl
    rax = t64;

    // 0x1410fc690: xor rax, rdi
    rax = t65;

    // 0x1410fc693: imul rax, rsi
    rax = t66;

    // 0x1410fc697: xor rax, rdx
    rax = t67;

    // 0x1410fc6a4: mov rdi, r10
    rdi = v5029;

    // 0x1410fc6a7: xor rdi, rsi
    rdi = t68;

    // 0x1410fc6aa: imul rdi, rsi
    rdi = t69;

    // 0x1410fc6ae: mov rcx, rdi
    rcx = v5165;

    // 0x1410fc6b1: shr rcx, 0x3c
    rcx = t70;

    // 0x1410fc6b5: mov r8, rdi
    r8 = v5165;

    // 0x1410fc6b8: shr r8, 0x20
    r8 = t71;

    // 0x1410fc6bc: shr r8, cl
    r8 = t72;

    // 0x1410fc6c9: xor rcx, rax
    rcx = t73;

    // 0x1410fc6cc: xor r8, rdi
    r8 = t74;

    // 0x1410fc6cf: imul r8, rsi
    r8 = t75;

    // 0x1410fc6d3: xor r8, rdx
    r8 = t76;

    // 0x1410fc6e0: xor rax, r8
    rax = t77;

    // 0x1410fc6ef: mov r9, r13
    r9 = v4100;

    // 0x1410fc6ff: sub rdi, r11
    rdi = t78;

    // 0x1410fc709: imul rdi, rsi
    rdi = v5256;

    // 0x1410fc70d: mov rbx, rdi
    rbx = v5277;

    // 0x1410fc710: or rax, rcx
    rax = t79;

    // 0x1410fc713: sete al
    rax = t80;

    // 0x1410fc724: mov rdi, r10
    rdi = v5029;

    // 0x1410fc727: xor rdi, rsi
    rdi = t81;

    // 0x1410fc72a: imul rdi, rsi
    rdi = t82;

    // 0x1410fc72e: mov rcx, rdi
    rcx = v5314;

    // 0x1410fc731: shr rcx, 0x3c
    rcx = t83;

    // 0x1410fc735: mov r8, rdi
    r8 = v5314;

    // 0x1410fc738: shr r8, 0x20
    r8 = t84;

    // 0x1410fc73c: shr r8, cl
    r8 = t85;

    // 0x1410fc73f: and al, r9b
    rax = t86;

    // 0x1410fc742: xor r8, rdi
    r8 = t87;

    // 0x1410fc745: imul r8, rsi
    r8 = t88;

    // 0x1410fc749: xor r8, rdx
    r8 = t89;

    // 0x1410fc75c: sete r14b
    r14 = t90;

    // 0x1410fc76a: mov rdi, r10
    rdi = v5029;

    // 0x1410fc76d: xor rdi, rsi
    rdi = t91;

    // 0x1410fc770: imul rdi, rsi
    rdi = t92;

    // 0x1410fc774: mov rcx, rdi
    rcx = v5398;

    // 0x1410fc777: shr rcx, 0x3c
    rcx = t93;

    // 0x1410fc77b: mov r8, rdi
    r8 = v5398;

    // 0x1410fc77e: shr r8, 0x20
    r8 = t94;

    // 0x1410fc782: shr r8, cl
    r8 = t95;

    // 0x1410fc785: movzx eax, al
    rax = t96;

    // 0x1410fc788: and r14d, eax
    r14 = t97;

    // 0x1410fc78f: xor r8, rdi
    r8 = t98;

    // 0x1410fc792: imul r8, rsi
    r8 = t99;

    // 0x1410fc796: xor r8, rdx
    r8 = t100;

    // 0x1410fc7a0: mov rax, r8
    rax = v5461;

    // 0x1410fc7a3: sub rax, r11
    rax = t101;

    // 0x1410fc7a6: mov r13, r11
    r13 = v5083;

    // 0x1410fc7b0: sub rax, rbx
    rax = t102;

    // 0x1410fc7b3: mov r10, rbx
    r10 = v5281;

    // 0x1410fc7c7: mov r12, qword ptr [rbp - 0x98]
    r12 = v3448;

    // 0x1410fc7ce: mov r8, r12
    r8 = v5525;

    // 0x1410fc7d1: xor r8, rsi
    r8 = v5523;

    // 0x1410fc7d8: mov rcx, r8
    rcx = v5536;

    // 0x1410fc7df: mov rdx, r8
    rdx = v5536;

    // 0x1410fc7f3: add r11, rax
    r11 = t103;

    // 0x1410fc807: mov r8, r12
    r8 = v5525;

    // 0x1410fc80a: xor r8, rax
    r8 = v5586;

    // 0x1410fc811: mov rcx, r8
    rcx = v5597;

    // 0x1410fc818: mov rsi, r8
    rsi = v5597;

    // 0x1410fc836: mov r8, r12
    r8 = v5525;

    // 0x1410fc839: xor r8, rax
    r8 = v5644;

    // 0x1410fc840: mov rcx, r8
    rcx = v5655;

    // 0x1410fc847: mov r9, r8
    r9 = v5655;

    // 0x1410fc875: mov rax, r11
    rax = v5567;

    // 0x1410fc878: imul rax, r14
    rax = t104;

    // 0x1410fc886: mov r11, qword ptr [rbp - 0x18]
    r11 = v2969;

    // 0x1410fc88d: lea rdi, [r10 + rax]
    rdi = t105;

    // 0x1410fc891: add rdi, r13
    rdi = t106;

    // 0x1410fc89e: sub r10, rdi
    r10 = t107;

    // 0x1410fc8b2: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x1410fc8b6: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1410fc8bd: mov r15, qword ptr [rax + 8]
    r15 = v2048;

    // 0x1410fc8c1: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x1410fc8cc: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1410fc8da: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1410fc8e5: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1410fc8fd: mov rax, qword ptr [rbp - 0x28]
    rax = v3037;

    // 0x1410fc90f: mov rax, qword ptr [rbp - 0x58]
    rax = v3272;

    // 0x1410fc929: mov rdx, r12
    rdx = v5525;

    // 0x1410fc92c: mov r8, r12
    r8 = v5525;

    // 0x1410fc92f: xor rdx, r14
    rdx = v5886;

    // 0x1410fc936: mov rcx, rdx
    rcx = v5899;

    // 0x1410fc93d: mov rax, rdx
    rax = v5899;

    // 0x1410fc951: mov r12, qword ptr [rbp - 0x50]
    r12 = v3369;

    // 0x1410fc955: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4146;

    // 0x1410fc98c: mov rdx, r8
    rdx = v5890;

    // 0x1410fc98f: xor rdx, rax
    rdx = v5998;

    // 0x1410fc996: mov rcx, rdx
    rcx = v6009;

    // 0x1410fc99d: mov r8, rdx
    r8 = v6009;

    // 0x1410fc9b5: mov rax, r8
    rax = v6049;

    // 0x1410fc9b8: sub rax, qword ptr [rbp - 0xb0]
    rax = t108;

    // 0x1410fc9bf: sub rax, qword ptr [rbp - 0xb8]
    rax = t109;

    // 0x1410fc9c6: sub rax, qword ptr [rbp - 0xc0]
    rax = t110;

    // 0x1410fc9cd: sub rax, r10
    rax = v6085;

    // 0x1410fc9da: add rcx, rax
    rcx = t111;

    // 0x1410fc9dd: add rdi, qword ptr [rbp - 0x20]
    rdi = t112;

    // 0x1410fc9e1: add rdi, r10
    rdi = v6111;

    // 0x1410fc9ee: add rax, rdi
    rax = t113;

    // 0x1410fc9f5: add rax, rcx
    rax = v6129;

    // 0x1410fc9fc: mov r14, qword ptr [rbp - 0x10]
    r14 = v2794;

    // 0x1410fca09: mov rax, r13
    rax = v5865;

    // 0x1410fca0f: sub r15, rax
    r15 = v5807;

    // 0x1410fca12: mov rdx, r15
    rdx = v6188;

    // 0x1410fca15: imul rdx, qword ptr [rbp - 0xa0]
    rdx = t114;

    // 0x1410fca1d: add rax, rdx
    rax = v6198;

    // 0x1410fca29: mov rsi, r13
    rsi = v5865;

    // 0x1410fca2f: sub rsi, rax
    rsi = t115;

    // 0x1410fca32: mov r8, qword ptr [rbp - 0x90]
    r8 = v4795;

    // 0x1410fca39: imul rsi, r8
    rsi = v6236;

    // 0x1410fca3d: add rdx, rsi
    rdx = t116;

    // 0x1410fca40: sub r15, rdx
    r15 = t117;

    // 0x1410fca43: mov rdi, r15
    rdi = v6258;

    // 0x1410fca46: mov r12, qword ptr [rbp - 0x78]
    r12 = v4914;

    // 0x1410fca4e: mov r9, qword ptr [rbp - 0x30]
    r9 = v5835;

    // 0x1410fca52: sub r9, rax
    r9 = t118;

    // 0x1410fca55: sub r9, rsi
    r9 = t119;

    // 0x1410fca58: sub r9, rdi
    r9 = v6284;

    // 0x1410fca5b: mov r11, qword ptr [rbp - 0x68]
    r11 = v5264;

    // 0x1410fca5f: imul r9, r11
    r9 = v6292;

    // 0x1410fca63: lea rdx, [rax + rsi]
    rdx = t120;

    // 0x1410fca67: lea r10, [rdi + r9]
    r10 = v6302;

    // 0x1410fca6b: add rdx, r10
    rdx = t121;

    // 0x1410fca6e: mov rcx, r14
    rcx = v6160;

    // 0x1410fca77: mov r14, r13
    r14 = v5865;

    // 0x1410fca7d: sub r15, r10
    r15 = t122;

    // 0x1410fca80: sub r14, rax
    r14 = t115;

    // 0x1410fca83: sub r14, rsi
    r14 = t123;

    // 0x1410fca86: sub r14, rdi
    r14 = v6360;

    // 0x1410fca89: sub r14, r9
    r14 = t124;

    // 0x1410fca8c: mov rax, r15
    rax = v6344;

    // 0x1410fca8f: mov r10, qword ptr [rbp - 0x70]
    r10 = v5432;

    // 0x1410fca93: imul rax, r10
    rax = t125;

    // 0x1410fca97: add rdx, rax
    rdx = t126;

    // 0x1410fca9a: sub r14, rax
    r14 = t127;

    // 0x1410fca9d: sub r15, rax
    r15 = t128;

    // 0x1410fcaa0: mov rax, qword ptr [rbp - 0x88]
    rax = v5768;

    // 0x1410fcaab: add rdx, r14
    rdx = v6392;

    // 0x1410fcaae: sub r15, r14
    r15 = v6408;

    // 0x1410fcab1: mov r14, rbx
    r14 = v5991;

    // 0x1410fcabc: add r15, rdx
    r15 = v6422;

    // 0x1410fcabf: mov rdi, r8
    rdi = v6244;

    // 0x1410fcac2: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4173;

    // 0x1410fcac9: imul rdi, rcx
    rdi = v6465;

    // 0x1410fcad7: mov rdx, rdi
    rdx = v6467;

    // 0x1410fcada: imul rdx, rsi
    rdx = t129;

    // 0x1410fcade: add rdx, rcx
    rdx = t130;

    // 0x1410fcae1: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5809;

    // 0x1410fcae8: sub rbx, rcx
    rbx = t131;

    // 0x1410fcaf5: imul rdi, r9
    rdi = t132;

    // 0x1410fcaf9: add rbx, rdi
    rbx = t133;

    // 0x1410fcafc: mov r8, r10
    r8 = v6386;

    // 0x1410fcaff: or r8, r11
    r8 = t134;

    // 0x1410fcb02: or r8, r12
    r8 = v6513;

    // 0x1410fcb09: imul rbx, r8
    rbx = t135;

    // 0x1410fcb0d: add rdx, rbx
    rdx = t136;

    // 0x1410fcb10: sub rdi, rbx
    rdi = t137;

    // 0x1410fcb13: or r14, rax
    r14 = v6416;

    // 0x1410fcb1a: mov r12, r14
    r12 = v6558;

    // 0x1410fcb21: add rdi, rdx
    rdi = v6542;

    // 0x1410fcb24: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4890;

    // 0x1410fcb44: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2673;

    // 0x1410fcb48: mov r8, qword ptr [rbp - 0x18]
    r8 = v6141;

    // 0x1410fcb53: setne r8b
    r8 = t138;

    // 0x1410fcb57: or r8b, al
    r8 = t138;

    // 0x1410fcb5a: and r8b, r14b
    r8 = t139;

    // 0x1410fcb5d: mov r14, r12
    r14 = v6569;

    // 0x1410fcb60: or r14, r11
    r14 = v6300;

    // 0x1410fcb67: or r14, r10
    r14 = t140;

    // 0x1410fcb6e: or r14, r8
    r14 = v6683;

    // 0x1410fcb71: imul r14, r9
    r14 = t141;

    // 0x1410fcb75: lea r8, [r14 + rsi]
    r8 = t142;

    // 0x1410fcb79: inc r8
    r8 = t143;

    // 0x1410fcb7c: imul r8, rcx
    r8 = t144;

    // 0x1410fcb80: mov r9, r13
    r9 = v5865;

    // 0x1410fcb83: mov r10, qword ptr [rbp - 0x80]
    r10 = v5029;

    // 0x1410fcb87: or r9, r10
    r9 = v6718;

    // 0x1410fcb8a: lea rdx, [r10 + r13]
    rdx = v6718;

    // 0x1410fcb8e: mov r14, rdx
    r14 = v6727;

    // 0x1410fcb91: sub r14, r9
    r14 = t145;

    // 0x1410fcb9e: mov r11, r13
    r11 = v5865;

    // 0x1410fcba4: mov rsi, rdx
    rsi = v6727;

    // 0x1410fcba7: and rsi, r15
    rsi = t146;

    // 0x1410fcbaa: mov rax, r10
    rax = v6718;

    // 0x1410fcbad: shr rax, 0x26
    rax = t147;

    // 0x1410fcbb1: mov r9, r13
    r9 = v5865;

    // 0x1410fcbbb: or ecx, eax
    rcx = t148;

    // 0x1410fcbc0: adc r9d, eax
    r9 = t149;

    // 0x1410fcbc3: and r15, r14
    r15 = t150;

    // 0x1410fcbc9: sbb r9d, ecx
    r9 = t151;

    // 0x1410fcbcc: shl r9, 0x26
    r9 = t152;

    // 0x1410fcbd0: or r9, r15
    r9 = t153;

    // 0x1410fcbdd: mov r12, r13
    r12 = v5865;

    // 0x1410fcbe3: mov rsi, rdx
    rsi = v6727;

    // 0x1410fcbe6: and rsi, rax
    rsi = t154;

    // 0x1410fcbe9: mov r15, r13
    r15 = v5865;

    // 0x1410fcbf0: mov r11, r10
    r11 = v6718;

    // 0x1410fcbf3: shr r11, 0x23
    r11 = t155;

    // 0x1410fcbfa: or ecx, r11d
    rcx = t156;

    // 0x1410fcc00: adc r15d, r11d
    r15 = t157;

    // 0x1410fcc03: and rax, r14
    rax = t158;

    // 0x1410fcc09: sbb r15d, ecx
    r15 = t159;

    // 0x1410fcc10: shl r15, 0x23
    r15 = t160;

    // 0x1410fcc14: or r15, rax
    r15 = t161;

    // 0x1410fcc17: sub r15, r9
    r15 = t162;

    // 0x1410fcc1a: mov r11, qword ptr [rbp - 0x90]
    r11 = v4795;

    // 0x1410fcc21: imul r15, r11
    r15 = v6956;

    // 0x1410fcc25: add r15, r9
    r15 = t163;

    // 0x1410fcc28: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5822;

    // 0x1410fcc2f: sub r9, r15
    r9 = t164;

    // 0x1410fcc32: imul r9, qword ptr [rbp - 0x10]
    r9 = t165;

    // 0x1410fcc41: mov rsi, r10
    rsi = v6718;

    // 0x1410fcc44: mov rcx, r10
    rcx = v6718;

    // 0x1410fcc47: and rcx, rax
    rcx = t166;

    // 0x1410fcc4a: and rdx, rax
    rdx = t167;

    // 0x1410fcc51: shr rsi, 0x25
    rsi = t168;

    // 0x1410fcc58: or edi, esi
    rdi = t169;

    // 0x1410fcc5d: adc r13d, esi
    r13 = t170;

    // 0x1410fcc60: and r14, rax
    r14 = t171;

    // 0x1410fcc66: sbb r13d, edi
    r13 = t172;

    // 0x1410fcc70: shl r13, 0x25
    r13 = t173;

    // 0x1410fcc74: or r13, r14
    r13 = t174;

    // 0x1410fcc77: mov rax, r13
    rax = v7095;

    // 0x1410fcc7a: sub rax, r15
    rax = t175;

    // 0x1410fcc7d: sub rax, r9
    rax = t176;

    // 0x1410fcc85: add rax, r15
    rax = v6970;

    // 0x1410fcc88: add rax, r9
    rax = t177;

    // 0x1410fcca7: mov rax, r11
    rax = v6964;

    // 0x1410fccaa: mov r10, qword ptr [rbp - 0x60]
    r10 = v6665;

    // 0x1410fccb1: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4914;

    // 0x1410fccb5: or r10, rdx
    r10 = v7173;

    // 0x1410fccc6: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4535;

    // 0x1410fcccd: imul rdi, r11
    rdi = t178;

    // 0x1410fccdb: add r14, rdi
    r14 = t179;

    // 0x1410fccde: imul r14, rax
    r14 = v7203;

    // 0x1410fcce2: mov rcx, rax
    rcx = v7169;

    // 0x1410fcce5: sub rdi, r14
    rdi = t180;

    // 0x1410fccf2: lea r15, [rdi + r8]
    r15 = t181;

    // 0x1410fccfa: mov rax, rdx
    rax = v7180;

    // 0x1410fccfd: or rax, rcx
    rax = v7215;

    // 0x1410fcd0a: mov r9, qword ptr [rbp - 0x98]
    r9 = v3448;

    // 0x1410fcd27: add rdx, rcx
    rdx = v7246;

    // 0x1410fcd42: mov rsi, r9
    rsi = v7244;

    // 0x1410fcd49: add rsi, rcx
    rsi = v7270;

    // 0x1410fcd4c: add rsi, qword ptr [rbp - 0x110]
    rsi = v4027;

    // 0x1410fcd5a: add rax, rcx
    rax = v7270;

    // 0x1410fcd5d: mov r12, qword ptr [rbp - 0x68]
    r12 = v5264;

    // 0x1410fcd61: imul rsi, r12
    rsi = v7290;

    // 0x1410fcd65: add rdx, rsi
    rdx = v7319;

    // 0x1410fcd6b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5029;

    // 0x1410fcd6f: sub r13, rsi
    r13 = t182;

    // 0x1410fcd72: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6558;

    // 0x1410fcd7a: mov r9, qword ptr [rbp - 0x70]
    r9 = v5432;

    // 0x1410fcd7e: or rcx, r9
    rcx = v7355;

    // 0x1410fcd81: imul rax, rcx
    rax = t183;

    // 0x1410fcd85: add rax, rdx
    rax = t184;

    // 0x1410fcd88: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2673;

    // 0x1410fcd93: or r10, r9
    r10 = t185;

    // 0x1410fcda0: imul rax, r10
    rax = t186;

    // 0x1410fcdae: add rcx, rax
    rcx = t187;

    // 0x1410fcdb1: imul rcx, qword ptr [rbp - 0x30]
    rcx = t188;

    // 0x1410fcdbd: add r13, rsi
    r13 = v7339;

    // 0x1410fcdc7: mov r13, rdx
    r13 = v7376;

    // 0x1410fcdce: and eax, r11d
    rax = t189;

    // 0x1410fcdd1: mov rsi, r11
    rsi = v7195;

    // 0x1410fcdd4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6520;

    // 0x1410fcdd8: or ecx, eax
    rcx = t190;

    // 0x1410fcdda: mov al, byte ptr [rbp - 1]
    rax = t191;

    // 0x1410fcddd: or al, byte ptr [rbp - 2]
    rax = t192;

    // 0x1410fcde3: and eax, ecx
    rax = t193;

    // 0x1410fcde5: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5848;

    // 0x1410fcdec: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5871;

    // 0x1410fcdf0: sub rcx, rdx
    rcx = v7489;

    // 0x1410fcdf3: and eax, 1
    rax = t194;

    // 0x1410fcdf6: mov r10, qword ptr [rbp - 0x48]
    r10 = v5991;

    // 0x1410fcdfa: or eax, r10d
    rax = t194;

    // 0x1410fcdfd: imul rax, rcx
    rax = t195;

    // 0x1410fce01: add rax, rdx
    rax = v7518;

    // 0x1410fce0b: mov rax, qword ptr [rbp - 0xf8]
    rax = v5461;

    // 0x1410fce12: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5794;

    // 0x1410fce16: add rax, rdx
    rax = t196;

    // 0x1410fce19: sub rax, rbx
    rax = v7545;

    // 0x1410fce1c: mov rcx, rax
    rcx = v7553;

    // 0x1410fce29: add rax, rcx
    rax = t197;

    // 0x1410fce2c: imul rax, r9
    rax = t198;

    // 0x1410fce30: add rax, rbx
    rax = v7573;

    // 0x1410fce3d: add rcx, rax
    rcx = t199;

    // 0x1410fce40: neg rax
    rax = t200;

    // 0x1410fce47: add rcx, rax
    rcx = v7587;

    // 0x1410fce51: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4418;

    // 0x1410fce58: mov r11, qword ptr [rbp - 0x50]
    r11 = v6049;

    // 0x1410fce5c: sub r11, rcx
    r11 = t201;

    // 0x1410fce69: add rax, r11
    rax = t202;

    // 0x1410fce6c: add rcx, rdx
    rcx = t203;

    // 0x1410fce6f: mov rdx, rcx
    rdx = v7648;

    // 0x1410fce7c: add rcx, rdx
    rcx = t204;

    // 0x1410fce83: add rcx, rax
    rcx = v7660;

    // 0x1410fce8d: sub rdi, r15
    rdi = v7217;

    // 0x1410fce9a: add rax, rdi
    rax = t205;

    // 0x1410fce9d: imul rax, r12
    rax = v7701;

    // 0x1410fcea1: sub rdi, rax
    rdi = t206;

    // 0x1410fcea4: add r8, rdi
    r8 = t207;

    // 0x1410fcea7: imul r8, r9
    r8 = t208;

    // 0x1410fceab: sub rdi, r8
    rdi = t209;

    // 0x1410fceb8: add rcx, rdi
    rcx = t210;

    // 0x1410fcecd: imul rsi, rdx
    rsi = t211;

    // 0x1410fced1: sub rdi, rcx
    rdi = v7733;

    // 0x1410fced4: add rdi, rdx
    rdi = t212;

    // 0x1410fcedb: add rsi, qword ptr [rbp - 0xa8]
    rsi = t213;

    // 0x1410fcee2: add rsi, r14
    rsi = t214;

    // 0x1410fcee5: add rsi, r15
    rsi = v7789;

    // 0x1410fcee8: add rsi, rax
    rsi = t215;

    // 0x1410fceeb: add rsi, r8
    rsi = t216;

    // 0x1410fceee: add rsi, rcx
    rsi = v7813;

    // 0x1410fcef1: add rsi, rdi
    rsi = v7821;

    // 0x1410fcefe: add rax, rsi
    rax = t217;

    // 0x1410fcf01: add rax, qword ptr [rbp - 0x18]
    rax = t218;

    // 0x1410fcf05: mov r12, r13
    r12 = v7446;

    // 0x1410fcf0f: pop rbp
    rbp = v2057;

    // 0x140467497: mov rsp, r12
    rsp = v7855;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6455;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6582;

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
    rsi = v6712;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7132;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7368;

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
    rbx = v7412;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7427;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7522;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404674a7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t219;
    *(uint8_t*)0x7fff001fee4e = t220;
    *(uint8_t*)0x7fff001fee4d = t221;
    *(uint8_t*)0x7fff001fee4c = t222;
    *(uint8_t*)0x7fff001fee4b = t223;
    *(uint8_t*)0x7fff001fee4a = t224;
    *(uint8_t*)0x7fff001fee49 = t225;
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
    *(uint8_t*)0x7fff001fee77 = t226;
    *(uint8_t*)0x7fff001fee76 = t227;
    *(uint8_t*)0x7fff001fee75 = t228;
    *(uint8_t*)0x7fff001fee74 = t229;
    *(uint8_t*)0x7fff001fee73 = t230;
    *(uint8_t*)0x7fff001fee72 = t231;
    *(uint8_t*)0x7fff001fee71 = t232;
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
    *(uint8_t*)0x7fff001fee97 = t233;
    *(uint8_t*)0x7fff001fee96 = t234;
    *(uint8_t*)0x7fff001fee95 = t235;
    *(uint8_t*)0x7fff001fee94 = t236;
    *(uint8_t*)0x7fff001fee93 = t237;
    *(uint8_t*)0x7fff001fee92 = t238;
    *(uint8_t*)0x7fff001fee91 = t239;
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
    *(uint8_t*)0x7fff001feecf = t240;
    *(uint8_t*)0x7fff001feece = t241;
    *(uint8_t*)0x7fff001feecd = t242;
    *(uint8_t*)0x7fff001feecc = t243;
    *(uint8_t*)0x7fff001feecb = t244;
    *(uint8_t*)0x7fff001feeca = t245;
    *(uint8_t*)0x7fff001feec9 = t246;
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
    *(uint8_t*)0x7fff001fee27 = t247;
    *(uint8_t*)0x7fff001fee26 = t248;
    *(uint8_t*)0x7fff001fee25 = t249;
    *(uint8_t*)0x7fff001fee24 = t250;
    *(uint8_t*)0x7fff001fee23 = t251;
    *(uint8_t*)0x7fff001fee22 = t252;
    *(uint8_t*)0x7fff001fee21 = t253;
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
    *(uint8_t*)0x7fff001fef2f = t254;
    *(uint8_t*)0x7fff001fef2e = t255;
    *(uint8_t*)0x7fff001fef2d = t256;
    *(uint8_t*)0x7fff001fef2c = t257;
    *(uint8_t*)0x7fff001fef2b = t258;
    *(uint8_t*)0x7fff001fef2a = t259;
    *(uint8_t*)0x7fff001fef29 = t260;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t261;
    *(uint8_t*)0x7fff001fef3e = t262;
    *(uint8_t*)0x7fff001fef3d = t263;
    *(uint8_t*)0x7fff001fef3c = t264;
    *(uint8_t*)0x7fff001fef3b = t265;
    *(uint8_t*)0x7fff001fef3a = t266;
    *(uint8_t*)0x7fff001fef39 = t267;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t268;
    *(uint8_t*)0x7fff001fef46 = t269;
    *(uint8_t*)0x7fff001fef45 = t270;
    *(uint8_t*)0x7fff001fef44 = t271;
    *(uint8_t*)0x7fff001fef43 = t272;
    *(uint8_t*)0x7fff001fef42 = t273;
    *(uint8_t*)0x7fff001fef41 = t274;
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
    *(uint8_t*)0x7fff001fef67 = t275;
    *(uint8_t*)0x7fff001fef66 = t276;
    *(uint8_t*)0x7fff001fef65 = t277;
    *(uint8_t*)0x7fff001fef64 = t278;
    *(uint8_t*)0x7fff001fef63 = t279;
    *(uint8_t*)0x7fff001fef62 = t280;
    *(uint8_t*)0x7fff001fef61 = t281;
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
    *(uint8_t*)0x7fff001fef97 = t282;
    *(uint8_t*)0x7fff001fef96 = t283;
    *(uint8_t*)0x7fff001fef95 = t284;
    *(uint8_t*)0x7fff001fef94 = t285;
    *(uint8_t*)0x7fff001fef93 = t286;
    *(uint8_t*)0x7fff001fef92 = t287;
    *(uint8_t*)0x7fff001fef91 = t288;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t289;
    *(uint8_t*)0x7fff001fef9e = t290;
    *(uint8_t*)0x7fff001fef9d = t291;
    *(uint8_t*)0x7fff001fef9c = t292;
    *(uint8_t*)0x7fff001fef9b = t293;
    *(uint8_t*)0x7fff001fef9a = t294;
    *(uint8_t*)0x7fff001fef99 = t295;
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
    *(uint8_t*)0x7fff001fefb7 = t296;
    *(uint8_t*)0x7fff001fefb6 = t297;
    *(uint8_t*)0x7fff001fefb5 = t298;
    *(uint8_t*)0x7fff001fefb4 = t299;
    *(uint8_t*)0x7fff001fefb3 = t300;
    *(uint8_t*)0x7fff001fefb2 = t301;
    *(uint8_t*)0x7fff001fefb1 = t302;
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

    // 0x1403fef14: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425dc870: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425dc881: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410fbf06: push rbp
    *(uint8_t*)0x7fff001fee37 = t275;
    *(uint8_t*)0x7fff001fee36 = t276;
    *(uint8_t*)0x7fff001fee35 = t277;
    *(uint8_t*)0x7fff001fee34 = t278;
    *(uint8_t*)0x7fff001fee33 = t279;
    *(uint8_t*)0x7fff001fee32 = t280;
    *(uint8_t*)0x7fff001fee31 = t281;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410fbf38: cmp r11, rax
    *(bytes<0>*)<sym> = 0x37806bdc12f062b9;

    // 0x1410fbf4b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x37806bdc12f062ba;

    // 0x1410fbf82: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7432b5d5ed5a8a4;

    // 0x1410fbfbd: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xcdf4ab6a2f4c7aa1;

    // 0x1410fbfc0: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1410fbfd0: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xcdf4ab6a2f4c7aa2;

    // 0x1410fc001: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2900;

    // 0x1410fc00e: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3037;

    // 0x1410fc071: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2869;

    // 0x1410fc088: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2934;

    // 0x1410fc0bb: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2969;

    // 0x1410fc0cc: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3272;

    // 0x1410fc11b: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3369;

    // 0x1410fc122: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x1410fc130: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x1410fc1d7: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410fc1de: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410fc202: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3448;

    // 0x1410fc222: cmp r13, rsi
    *(bytes<0>*)<sym> = v3494;

    // 0x1410fc229: cmp r11, rsi
    *(bytes<0>*)<sym> = v3536;

    // 0x1410fc280: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410fc292: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410fc29c: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410fc2a9: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410fc2d6: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x6f;
    *(uint8_t*)0x7fff001fed26 = 0x9b;
    *(uint8_t*)0x7fff001fed25 = 0x96;
    *(uint8_t*)0x7fff001fed24 = 0x7c;
    *(uint8_t*)0x7fff001fed23 = 0xcf;
    *(uint8_t*)0x7fff001fed22 = 0x4f;
    *(uint8_t*)0x7fff001fed21 = 0x29;
    *(uint64_t*)0x7fff001fed20 = v4027;

    // 0x1410fc33e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4146;

    // 0x1410fc3e5: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t303;
    *(uint8_t*)0x7fff001fed46 = t304;
    *(uint8_t*)0x7fff001fed45 = t305;
    *(uint8_t*)0x7fff001fed44 = t306;
    *(uint8_t*)0x7fff001fed43 = t307;
    *(uint8_t*)0x7fff001fed42 = t308;
    *(uint8_t*)0x7fff001fed41 = t309;
    *(uint64_t*)0x7fff001fed40 = v4173;

    // 0x1410fc42b: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t310;
    *(uint8_t*)0x7fff001fed2e = t311;
    *(uint8_t*)0x7fff001fed2d = t312;
    *(uint8_t*)0x7fff001fed2c = t313;
    *(uint8_t*)0x7fff001fed2b = t314;
    *(uint8_t*)0x7fff001fed2a = t315;
    *(uint8_t*)0x7fff001fed29 = t316;
    *(uint64_t*)0x7fff001fed28 = v4418;

    // 0x1410fc481: cmp r9, rax
    *(bytes<0>*)<sym> = t317;

    // 0x1410fc48c: and eax, esi
    *(bytes<0>*)<sym> = t318;

    // 0x1410fc491: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t319;
    *(uint8_t*)0x7fff001fed96 = t320;
    *(uint8_t*)0x7fff001fed95 = t321;
    *(uint8_t*)0x7fff001fed94 = t322;
    *(uint8_t*)0x7fff001fed93 = t323;
    *(uint8_t*)0x7fff001fed92 = t324;
    *(uint8_t*)0x7fff001fed91 = t325;
    *(uint64_t*)0x7fff001fed90 = v4535;

    // 0x1410fc511: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xea;
    *(uint8_t*)0x7fff001fed56 = 0x1;
    *(uint8_t*)0x7fff001fed55 = 0xab;
    *(uint8_t*)0x7fff001fed54 = 0xfd;
    *(uint8_t*)0x7fff001fed53 = 0x28;
    *(uint8_t*)0x7fff001fed52 = 0x10;
    *(uint8_t*)0x7fff001fed51 = 0xe8;
    *(uint64_t*)0x7fff001fed50 = v4672;

    // 0x1410fc554: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x83;
    *(uint8_t*)0x7fff001fedf6 = 0x88;
    *(uint8_t*)0x7fff001fedf5 = 0x67;
    *(uint8_t*)0x7fff001fedf4 = 0xfa;
    *(uint8_t*)0x7fff001fedf3 = 0x57;
    *(uint8_t*)0x7fff001fedf2 = 0x46;
    *(uint8_t*)0x7fff001fedf1 = 0xde;
    *(uint64_t*)0x7fff001fedf0 = v4752;

    // 0x1410fc575: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4795;

    // 0x1410fc5c8: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x78;
    *(uint8_t*)0x7fff001fed5e = 0x85;
    *(uint8_t*)0x7fff001fed5d = 0x8a;
    *(uint8_t*)0x7fff001fed5c = 0xa9;
    *(uint8_t*)0x7fff001fed5b = 0xcd;
    *(uint8_t*)0x7fff001fed5a = 0xf1;
    *(uint8_t*)0x7fff001fed59 = 0x37;
    *(uint64_t*)0x7fff001fed58 = v4890;

    // 0x1410fc5e0: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4914;

    // 0x1410fc610: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x40;
    *(uint8_t*)0x7fff001fed36 = 0x2;
    *(uint8_t*)0x7fff001fed35 = 0x92;
    *(uint8_t*)0x7fff001fed34 = 0xb4;
    *(uint8_t*)0x7fff001fed33 = 0xc;
    *(uint8_t*)0x7fff001fed32 = 0xc2;
    *(uint8_t*)0x7fff001fed31 = 0xfa;
    *(uint64_t*)0x7fff001fed30 = v4983;

    // 0x1410fc6e9: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x64;

    // 0x1410fc705: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5264;

    // 0x1410fc720: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t326;
    *(uint8_t*)0x7fff001fedb6 = t327;
    *(uint8_t*)0x7fff001fedb5 = t328;
    *(uint8_t*)0x7fff001fedb4 = t329;
    *(uint8_t*)0x7fff001fedb3 = t330;
    *(uint8_t*)0x7fff001fedb2 = t331;
    *(uint8_t*)0x7fff001fedb1 = t332;
    *(uint64_t*)0x7fff001fedb0 = v5029;

    // 0x1410fc759: cmp r8, rcx
    *(bytes<0>*)<sym> = t333;

    // 0x1410fc785: movzx eax, al
    *(bytes<0>*)<sym> = t334;
    *(bytes<0>*)<sym> = t335;

    // 0x1410fc788: and r14d, eax
    *(bytes<0>*)<sym> = t336;

    // 0x1410fc78b: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t337;
    *(uint8_t*)0x7fff001fedc6 = t338;
    *(uint8_t*)0x7fff001fedc5 = t339;
    *(uint8_t*)0x7fff001fedc4 = t340;
    *(uint8_t*)0x7fff001fedc3 = t341;
    *(uint8_t*)0x7fff001fedc2 = t342;
    *(uint8_t*)0x7fff001fedc1 = t343;
    *(uint64_t*)0x7fff001fedc0 = v5432;

    // 0x1410fc799: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t344;
    *(uint8_t*)0x7fff001fed3e = t345;
    *(uint8_t*)0x7fff001fed3d = t346;
    *(uint8_t*)0x7fff001fed3c = t347;
    *(uint8_t*)0x7fff001fed3b = t348;
    *(uint8_t*)0x7fff001fed3a = t349;
    *(uint8_t*)0x7fff001fed39 = t350;
    *(uint64_t*)0x7fff001fed38 = v5461;

    // 0x1410fc7a9: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t351;
    *(uint8_t*)0x7fff001fed86 = t352;
    *(uint8_t*)0x7fff001fed85 = t353;
    *(uint8_t*)0x7fff001fed84 = t354;
    *(uint8_t*)0x7fff001fed83 = t355;
    *(uint8_t*)0x7fff001fed82 = t356;
    *(uint8_t*)0x7fff001fed81 = t357;
    *(uint64_t*)0x7fff001fed80 = v5083;

    // 0x1410fc7b6: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t358;
    *(uint8_t*)0x7fff001fed7e = t359;
    *(uint8_t*)0x7fff001fed7d = t360;
    *(uint8_t*)0x7fff001fed7c = t361;
    *(uint8_t*)0x7fff001fed7b = t362;
    *(uint8_t*)0x7fff001fed7a = t363;
    *(uint8_t*)0x7fff001fed79 = t364;
    *(uint64_t*)0x7fff001fed78 = v5281;

    // 0x1410fc87c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t365;
    *(uint8_t*)0x7fff001fed76 = t366;
    *(uint8_t*)0x7fff001fed75 = t367;
    *(uint8_t*)0x7fff001fed74 = t368;
    *(uint8_t*)0x7fff001fed73 = t369;
    *(uint8_t*)0x7fff001fed72 = t370;
    *(uint8_t*)0x7fff001fed71 = t371;
    *(uint64_t*)0x7fff001fed70 = v5722;

    // 0x1410fc8a4: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5768;

    // 0x1410fc8b9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xfd;
    *(uint8_t*)0x7fff001fee16 = 0x1;
    *(uint8_t*)0x7fff001fee15 = 0xee;
    *(uint8_t*)0x7fff001fee14 = 0xea;
    *(uint8_t*)0x7fff001fee13 = 0x8d;
    *(uint8_t*)0x7fff001fee12 = 0x41;
    *(uint8_t*)0x7fff001fee11 = 0x93;
    *(uint64_t*)0x7fff001fee10 = v5794;

    // 0x1410fc8c5: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t372;
    *(uint8_t*)0x7fff001fed6e = t373;
    *(uint8_t*)0x7fff001fed6d = t374;
    *(uint8_t*)0x7fff001fed6c = t375;
    *(uint8_t*)0x7fff001fed6b = t376;
    *(uint8_t*)0x7fff001fed6a = t377;
    *(uint8_t*)0x7fff001fed69 = t378;
    *(uint64_t*)0x7fff001fed68 = v5809;

    // 0x1410fc8d3: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t379;
    *(uint8_t*)0x7fff001fed66 = t380;
    *(uint8_t*)0x7fff001fed65 = t381;
    *(uint8_t*)0x7fff001fed64 = t382;
    *(uint8_t*)0x7fff001fed63 = t383;
    *(uint8_t*)0x7fff001fed62 = t384;
    *(uint8_t*)0x7fff001fed61 = t385;
    *(uint64_t*)0x7fff001fed60 = v5822;

    // 0x1410fc8e1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t386;
    *(uint8_t*)0x7fff001fee06 = t387;
    *(uint8_t*)0x7fff001fee05 = t388;
    *(uint8_t*)0x7fff001fee04 = t389;
    *(uint8_t*)0x7fff001fee03 = t390;
    *(uint8_t*)0x7fff001fee02 = t391;
    *(uint8_t*)0x7fff001fee01 = t392;
    *(uint64_t*)0x7fff001fee00 = v5835;

    // 0x1410fc8ec: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t393;
    *(uint8_t*)0x7fff001fed4e = t394;
    *(uint8_t*)0x7fff001fed4d = t395;
    *(uint8_t*)0x7fff001fed4c = t396;
    *(uint8_t*)0x7fff001fed4b = t397;
    *(uint8_t*)0x7fff001fed4a = t398;
    *(uint8_t*)0x7fff001fed49 = t399;
    *(uint64_t*)0x7fff001fed48 = v5848;

    // 0x1410fc917: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5871;

    // 0x1410fc959: mov qword ptr [rcx + r12], rbx
    *(uint8_t*)0x7fff001ff00f = 0x6f;
    *(uint8_t*)0x7fff001ff00e = 0x9b;
    *(uint8_t*)0x7fff001ff00d = 0x96;
    *(uint8_t*)0x7fff001ff00c = 0x7c;
    *(uint8_t*)0x7fff001ff00b = 0xcf;
    *(uint8_t*)0x7fff001ff00a = 0x4f;
    *(uint8_t*)0x7fff001ff009 = 0x29;
    *(uint64_t*)0x7fff001ff008 = v5932;

    // 0x1410fc976: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x3fc7a77c7822ade6;

    // 0x1410fc9b1: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0xb5;
    *(uint8_t*)0x7fff001fede6 = 0xe8;
    *(uint8_t*)0x7fff001fede5 = 0x3;
    *(uint8_t*)0x7fff001fede4 = 0x14;
    *(uint8_t*)0x7fff001fede3 = 0xf6;
    *(uint8_t*)0x7fff001fede2 = 0x19;
    *(uint8_t*)0x7fff001fede1 = 0x8e;
    *(uint64_t*)0x7fff001fede0 = v6049;

    // 0x1410fc9f8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t400;
    *(uint8_t*)0x7fff001fee1e = t401;
    *(uint8_t*)0x7fff001fee1d = t402;
    *(uint8_t*)0x7fff001fee1c = t403;
    *(uint8_t*)0x7fff001fee1b = t404;
    *(uint8_t*)0x7fff001fee1a = t405;
    *(uint8_t*)0x7fff001fee19 = t406;
    *(uint64_t*)0x7fff001fee18 = v6141;

    // 0x1410fcab4: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5991;

    // 0x1410fcb05: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t407;
    *(uint8_t*)0x7fff001fee26 = t408;
    *(uint8_t*)0x7fff001fee25 = t409;
    *(uint8_t*)0x7fff001fee24 = t410;
    *(uint8_t*)0x7fff001fee23 = t411;
    *(uint8_t*)0x7fff001fee22 = t412;
    *(uint8_t*)0x7fff001fee21 = t413;
    *(uint64_t*)0x7fff001fee20 = v6520;

    // 0x1410fcb1d: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6558;

    // 0x1410fcb4c: mov qword ptr [rbx], r8
    *(uint8_t*)0x7fff001fee47 = t414;
    *(uint8_t*)0x7fff001fee46 = t415;
    *(uint8_t*)0x7fff001fee45 = t416;
    *(uint8_t*)0x7fff001fee44 = t417;
    *(uint8_t*)0x7fff001fee43 = t418;
    *(uint8_t*)0x7fff001fee42 = t419;
    *(uint8_t*)0x7fff001fee41 = t420;
    *(uint64_t*)0x7fff001fee40 = v6623;

    // 0x1410fcb4f: mov qword ptr [rbx + 8], r15
    *(uint8_t*)0x7fff001fee4f = t421;
    *(uint8_t*)0x7fff001fee4e = t422;
    *(uint8_t*)0x7fff001fee4d = t423;
    *(uint8_t*)0x7fff001fee4c = t424;
    *(uint8_t*)0x7fff001fee4b = t425;
    *(uint8_t*)0x7fff001fee4a = t426;
    *(uint8_t*)0x7fff001fee49 = t427;
    *(uint64_t*)0x7fff001fee48 = v6455;

    // 0x1410fcb63: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6665;

    // 0x1410fcbbb: or ecx, eax
    *(bytes<0>*)<sym> = t428;

    // 0x1410fcbbd: cmp rsi, r11
    *(bytes<0>*)<sym> = v6752;

    // 0x1410fcbc0: adc r9d, eax
    *(bytes<0>*)<sym> = t429;

    // 0x1410fcbc6: cmp rsi, r15
    *(bytes<0>*)<sym> = t430;

    // 0x1410fcbc9: sbb r9d, ecx
    *(bytes<0>*)<sym> = t431;

    // 0x1410fcbfa: or ecx, r11d
    *(bytes<0>*)<sym> = t432;

    // 0x1410fcbfd: cmp rsi, r12
    *(bytes<0>*)<sym> = v6855;

    // 0x1410fcc00: adc r15d, r11d
    *(bytes<0>*)<sym> = t433;

    // 0x1410fcc06: cmp rsi, rax
    *(bytes<0>*)<sym> = t434;

    // 0x1410fcc09: sbb r15d, ecx
    *(bytes<0>*)<sym> = t435;

    // 0x1410fcc0c: mov qword ptr [rbx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t436;
    *(uint8_t*)0x7fff001fee76 = t437;
    *(uint8_t*)0x7fff001fee75 = t438;
    *(uint8_t*)0x7fff001fee74 = t439;
    *(uint8_t*)0x7fff001fee73 = t440;
    *(uint8_t*)0x7fff001fee72 = t441;
    *(uint8_t*)0x7fff001fee71 = t442;
    *(uint64_t*)0x7fff001fee70 = v6582;

    // 0x1410fcc58: or edi, esi
    *(bytes<0>*)<sym> = t443;

    // 0x1410fcc5a: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410fcc5d: adc r13d, esi
    *(bytes<0>*)<sym> = t443;

    // 0x1410fcc63: cmp rdx, r14
    *(bytes<0>*)<sym> = t444;

    // 0x1410fcc66: sbb r13d, edi
    *(bytes<0>*)<sym> = t445;

    // 0x1410fcc69: mov qword ptr [rbx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t446;
    *(uint8_t*)0x7fff001feece = t447;
    *(uint8_t*)0x7fff001feecd = t448;
    *(uint8_t*)0x7fff001feecc = t449;
    *(uint8_t*)0x7fff001feecb = t450;
    *(uint8_t*)0x7fff001feeca = t451;
    *(uint8_t*)0x7fff001feec9 = t452;
    *(uint64_t*)0x7fff001feec8 = v6712;

    // 0x1410fcc8b: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t453;
    *(uint8_t*)0x7fff001fef2e = t454;
    *(uint8_t*)0x7fff001fef2d = t455;
    *(uint8_t*)0x7fff001fef2c = t456;
    *(uint8_t*)0x7fff001fef2b = t457;
    *(uint8_t*)0x7fff001fef2a = t458;
    *(uint8_t*)0x7fff001fef29 = t459;
    *(uint64_t*)0x7fff001fef28 = v7132;

    // 0x1410fcd8c: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t460;
    *(uint8_t*)0x7fff001fef36 = t461;
    *(uint8_t*)0x7fff001fef35 = t462;
    *(uint8_t*)0x7fff001fef34 = t463;
    *(uint8_t*)0x7fff001fef33 = t464;
    *(uint8_t*)0x7fff001fef32 = t465;
    *(uint8_t*)0x7fff001fef31 = t466;
    *(uint64_t*)0x7fff001fef30 = v7368;

    // 0x1410fcdb6: mov qword ptr [rdx + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t467;
    *(uint8_t*)0x7fff001fef96 = t468;
    *(uint8_t*)0x7fff001fef95 = t469;
    *(uint8_t*)0x7fff001fef94 = t470;
    *(uint8_t*)0x7fff001fef93 = t471;
    *(uint8_t*)0x7fff001fef92 = t472;
    *(uint8_t*)0x7fff001fef91 = t473;
    *(uint64_t*)0x7fff001fef90 = v7412;

    // 0x1410fcdc0: mov qword ptr [rdx + 0x158], r13
    *(uint8_t*)0x7fff001fef9f = t474;
    *(uint8_t*)0x7fff001fef9e = t475;
    *(uint8_t*)0x7fff001fef9d = t476;
    *(uint8_t*)0x7fff001fef9c = t477;
    *(uint8_t*)0x7fff001fef9b = t478;
    *(uint8_t*)0x7fff001fef9a = t479;
    *(uint8_t*)0x7fff001fef99 = t480;
    *(uint64_t*)0x7fff001fef98 = v7427;

    // 0x1410fcdce: and eax, r11d
    *(bytes<0>*)<sym> = t481;

    // 0x1410fcdd8: or ecx, eax
    *(bytes<0>*)<sym> = t482;

    // 0x1410fcde3: and eax, ecx
    *(bytes<0>*)<sym> = t483;

    // 0x1410fcdf3: and eax, 1
    *(bytes<0>*)<sym> = t484;

    // 0x1410fce04: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t485;
    *(uint8_t*)0x7fff001fefb6 = t486;
    *(uint8_t*)0x7fff001fefb5 = t487;
    *(uint8_t*)0x7fff001fefb4 = t488;
    *(uint8_t*)0x7fff001fefb3 = t489;
    *(uint8_t*)0x7fff001fefb2 = t490;
    *(uint8_t*)0x7fff001fefb1 = t491;
    *(uint64_t*)0x7fff001fefb0 = v7522;

    // 0x1410fce4a: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t492;
    *(uint8_t*)0x7fff001fefde = t493;
    *(uint8_t*)0x7fff001fefdd = t494;
    *(uint8_t*)0x7fff001fefdc = t495;
    *(uint8_t*)0x7fff001fefdb = t496;
    *(uint8_t*)0x7fff001fefda = t497;
    *(uint8_t*)0x7fff001fefd9 = t498;
    *(uint64_t*)0x7fff001fefd8 = v7607;

    // 0x1410fce86: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t499;
    *(uint8_t*)0x7fff001fefe6 = t500;
    *(uint8_t*)0x7fff001fefe5 = t501;
    *(uint8_t*)0x7fff001fefe4 = t502;
    *(uint8_t*)0x7fff001fefe3 = t503;
    *(uint8_t*)0x7fff001fefe2 = t504;
    *(uint8_t*)0x7fff001fefe1 = t505;
    *(uint64_t*)0x7fff001fefe0 = v7672;

    // 0x14046749a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x74;
    *(uint64_t*)0x7fff001fee38 = 0x14046749f;

    // 0x1404674a7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x74;
    *(uint64_t*)0x7fff001feff8 = 0x1404674ab;

    // 0x6f9b967ccf4f29b0: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t506;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t506;

    // 0x6f9b967ccf4f29b2: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t507;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t507;

    // 0x6f9b967ccf4f29b4: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t508;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t508;

    // 0x6f9b967ccf4f29b6: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t509;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t509;

    // 0x6f9b967ccf4f29b8: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t510;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t510;

    // 0x6f9b967ccf4f29ba: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t511;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t511;

    // 0x6f9b967ccf4f29bc: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t512;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t512;

    // 0x6f9b967ccf4f29be: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t513;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t513;

    // 0x6f9b967ccf4f29c0: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t514;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t514;

    // 0x6f9b967ccf4f29c2: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t515;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t515;

    // 0x6f9b967ccf4f29c4: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t516;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t516;

    // 0x6f9b967ccf4f29c6: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t517;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t517;

    // 0x6f9b967ccf4f29c8: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t518;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t518;

    // 0x6f9b967ccf4f29ca: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t519;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t519;

    // 0x6f9b967ccf4f29cc: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t520;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t520;

    // 0x6f9b967ccf4f29ce: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t521;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t521;

    // 0x6f9b967ccf4f29d0: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t522;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t522;

    // 0x6f9b967ccf4f29d2: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t523;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t523;

    // 0x6f9b967ccf4f29d4: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t524;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t524;

    // 0x6f9b967ccf4f29d6: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t525;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t525;

    // 0x6f9b967ccf4f29d8: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t526;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t526;

    // 0x6f9b967ccf4f29da: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t527;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t527;

    // 0x6f9b967ccf4f29dc: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t528;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t528;

    // 0x6f9b967ccf4f29de: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t529;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t529;

    // 0x6f9b967ccf4f29e0: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t530;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t530;

    // 0x6f9b967ccf4f29e2: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t531;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t531;

    // 0x6f9b967ccf4f29e4: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t532;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t532;

    // 0x6f9b967ccf4f29e6: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t533;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t533;

    // 0x6f9b967ccf4f29e8: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t534;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t534;

    // 0x6f9b967ccf4f29ea: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t535;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t535;

    // 0x6f9b967ccf4f29ec: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t536;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t536;

    // 0x6f9b967ccf4f29ee: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t537;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t537;

    // 0x6f9b967ccf4f29f0: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t538;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t538;

    // 0x6f9b967ccf4f29f2: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t539;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t539;

    // 0x6f9b967ccf4f29f4: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t540;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t540;

    // 0x6f9b967ccf4f29f6: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t541;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t541;

    // 0x6f9b967ccf4f29f8: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t542;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t542;

    // 0x6f9b967ccf4f29fa: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t543;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t543;

    // 0x6f9b967ccf4f29fc: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t544;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t544;

    // 0x6f9b967ccf4f29fe: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t545;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t545;

    // 0x6f9b967ccf4f2a00: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t546;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t546;

    // 0x6f9b967ccf4f2a02: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t547;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t547;

    // 0x6f9b967ccf4f2a04: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t548;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t548;
```
