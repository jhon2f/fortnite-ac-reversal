# Devirtualized pseudocode — chain driver_140458a94

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140458a94` |
| seed | `0x33ba7acabef32c55` |
| insns_emulated | `3634` |
| expected_insns | `957` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaf80689b3eafe18b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 905 |
| raw mem_writes | 6323 |
| stmts after lifting | 2082 |
| constant-only writes before fold | 1111 |
| constant-only writes after fold  | 1111 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 593 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0xaf80689b3eafcd1d
   rcx = 0xaf80689b3eafffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xaf80689b3eafe18d
```

## CSE common sub-expressions

```
    t1 = (v3132 * v3145)
    t2 = (v3147 + v2050)
    t3 = (v5007 ^ v5005)
    t4 = (v5009 * v5005)
    t5 = (v5020 >> 0x3c)
    t6 = (v5029 >> 0x20)
    t7 = (v5031 >> (zext<64>(extract<7:0>(v5022)) & 0x3f))
    t8 = (v5047 ^ v5045)
    t9 = (v5049 * v5045)
   t10 = (v5060 >> 0x3c)
   t11 = (v5069 >> 0x20)
   t12 = (v5071 >> (zext<64>(extract<7:0>(v5062)) & 0x3f))
   t13 = (v5038 ^ v5016)
   t14 = (v5085 * v5005)
   t15 = (v5078 ^ v5056)
   t16 = (v5096 * v5045)
   t17 = (v5092 ^ v5103)
   t18 = (v5114 ^ v5107)
   t19 = (v5125 ^ v5123)
   t20 = (v5127 * v5123)
   t21 = (v5138 >> 0x3c)
   t22 = (v5147 >> 0x20)
   t23 = (v5149 >> (zext<64>(extract<7:0>(v5140)) & 0x3f))
   t24 = (v5156 ^ v5134)
   t25 = (v5163 * v5123)
   t26 = (v5170 ^ v5103)
   t27 = (v5181 ^ v5174)
   t28 = (v5183 | v5116)
   t29 = concat(0x0, ((v5231 == 1) ? 0x1 : 0x0))
   t30 = (v5237 ^ v5235)
   t31 = (v5239 * v5235)
   t32 = (v5250 >> 0x3c)
   t33 = (v5259 >> 0x20)
   t34 = (v5261 >> (zext<64>(extract<7:0>(v5252)) & 0x3f))
   t35 = concat(0x0, (((v5231 == 1) ? 0x1 : 0x0) & 0x1))
   t36 = (v5268 ^ v5246)
   t37 = (v5282 * v5235)
   t38 = (v5289 ^ v5103)
   t39 = concat(0x0, ((v5315 == 1) ? 0x1 : 0x0))
   t40 = (v5323 ^ v5321)
   t41 = (v5325 * v5321)
   t42 = (v5336 >> 0x3c)
   t43 = (v5345 >> 0x20)
   t44 = (v5347 >> (zext<64>(extract<7:0>(v5338)) & 0x3f))
   t45 = zext<?>(v5362)
   t46 = zext<?>(v5365)
   t47 = (v5354 ^ v5332)
   t48 = (v5386 * v5321)
   t49 = (v5393 ^ v5103)
   t50 = (v5415 - v4997)
   t51 = (v5417 - v5222)
   t52 = (v5437 ^ v5433)
   t53 = (v5439 * v5433)
   t54 = (v5450 >> 0x3c)
   t55 = (v5459 >> 0x20)
   t56 = (v5461 >> (zext<64>(extract<7:0>(v5452)) & 0x3f))
   t57 = (v5475 + v5425)
   t58 = (v5468 ^ v5446)
   t59 = (v5485 * v5433)
   t60 = (v5498 ^ v5496)
   t61 = (v5500 * v5496)
   t62 = (v5511 >> 0x3c)
   t63 = (v5520 >> 0x20)
   t64 = (v5522 >> (zext<64>(extract<7:0>(v5513)) & 0x3f))
   t65 = (v5529 ^ v5507)
   t66 = (v5536 * v5496)
   t67 = (v5492 ^ v5543)
   t68 = (v5556 ^ v5554)
   t69 = (v5558 * v5554)
   t70 = (v5569 >> 0x3c)
   t71 = (v5578 >> 0x20)
   t72 = (v5580 >> (zext<64>(extract<7:0>(v5571)) & 0x3f))
   t73 = (v5594 ^ v5547)
   t74 = (v5587 ^ v5565)
   t75 = (v5603 * v5554)
   t76 = (v5610 ^ v5543)
   t77 = (v5621 ^ v5614)
   t78 = (v5623 | v5596)
   t79 = (v5639 ^ v5637)
   t80 = (v5641 * v5637)
   t81 = (v5652 >> 0x3c)
   t82 = (v5661 >> 0x20)
   t83 = (v5663 >> (zext<64>(extract<7:0>(v5654)) & 0x3f))
   t84 = (v5670 ^ v5648)
   t85 = (v5677 * v5637)
   t86 = (v5684 ^ v5543)
   t87 = (v5695 ^ v5688)
   t88 = (v5477 * v5373)
   t89 = (v5222 + v5704)
   t90 = (v5719 + v4997)
   t91 = (v5729 - v5721)
   t92 = (v5697 | v5630)
   t93 = concat(0x0, ((v5768 == 1) ? 0x1 : 0x0))
   t94 = (v5435 ^ v5772)
   t95 = (v5774 * v5772)
   t96 = (v5785 >> 0x3c)
   t97 = (v5794 >> 0x20)
   t98 = (v5796 >> (zext<64>(extract<7:0>(v5787)) & 0x3f))
   t99 = (v5803 ^ v5781)
  t100 = (v5817 * v5772)
  t101 = (v5824 ^ v5543)
  t102 = (v5846 - v4997)
  t103 = (v5848 - v5222)
  t104 = (v5856 - v5704)
  t105 = (v5880 + v5872)
  t106 = (v5721 + v4405)
  t107 = (v5898 + v5910)
  t108 = zext<?>(v5943)
  t109 = zext<?>(v5946)
  t110 = zext<?>(v5954)
  t111 = zext<?>(v5963)
  t112 = zext<?>(v5968)
  t113 = zext<?>(v5976)
  t114 = zext<?>(v5985)
  t115 = zext<?>(v5988)
  t116 = zext<?>(v5997)
  t117 = (v6007 >> 0x17)
  t118 = (v6016 >> 0x16)
  t119 = zext<?>(v6025)
  t120 = concat(0x0, ((v6042 == 1) ? 0x1 : 0x0))
  t121 = concat(0x0, (((~(v6059) & ~(v6063)) == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v6067)
  t123 = zext<?>(v6078)
  t124 = zext<?>(v6083)
  t125 = zext<?>(v6091)
  t126 = zext<?>(v6100)
  t127 = zext<?>(v6109)
  t128 = (v6101 << 0x17)
  t129 = (v5998 | v6117)
  t130 = (v6131 >> 0x2e)
  t131 = (v4496 >> 0x2d)
  t132 = zext<?>(v6147)
  t133 = concat(0x0, ((v6167 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v6171)
  t135 = concat(0x0, ((v6188 == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v6196)
  t137 = concat(0x0, (((~(v6213) & ~(v6217)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v6255)
  t139 = zext<?>(v6263)
  t140 = concat(0x0, ((v6284 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v6288)
  t142 = zext<?>(v6296)
  t143 = zext<?>(v6304)
  t144 = zext<?>(v6312)
  t145 = zext<?>(v6321)
  t146 = (v6124 & v6330)
  t147 = zext<?>(v6339)
  t148 = (v6340 << 0x2e)
  t149 = (v6332 | v6348)
  t150 = (v6362 - v6355)
  t151 = -(v6378)
  t152 = (v6364 - v6426)
  t153 = (v6444 - v6378)
  t154 = (v6378 + v6422)
  t155 = (v6451 - v6422)
  t156 = (v6491 + v6483)
  t157 = (v6519 | v6521)
  t158 = (v6493 * v6523)
  t159 = (v6501 + v6530)
  t160 = (v6509 - v6530)
  t161 = (v6623 * v3132)
  t162 = (v6667 | v6517)
  t163 = (v6690 * v6683)
  t164 = (v6692 + v6625)
  t165 = (v6715 * v6683)
  t166 = (v6721 + v6717)
  t167 = (v6723 * v4444)
  t168 = (v6651 | v6674)
  t169 = (v6770 * v6750)
  t170 = (v6776 * v6772)
  t171 = (v6778 + v6752)
  t172 = (v6772 * v6746)
  t173 = (v6796 + v6792)
  t174 = (v6860 & v6858)
  t175 = (v6848 & v6858)
  t176 = (v6837 >> 0x21)
  t177 = zext<?>(v6892)
  t178 = zext<?>(v6908)
  t179 = zext<?>(v6932)
  t180 = (v6933 << 0x21)
  t181 = (v6955 - v6948)
  t182 = (v6957 * v6683)
  t183 = (v6965 + v6948)
  t184 = (v7045 * v6523)
  t185 = -(v7053)
  t186 = (v7108 * v6683)
  t187 = (v7114 + v7110)
  t188 = (v7116 * v4470)
  t189 = (v7141 * v7143)
  t190 = (v7149 * v7151)
  t191 = (v7159 * v6763)
  t192 = (v6763 * v7143)
  t193 = (v7175 * v7171)
  t194 = (v7177 + v7145)
  t195 = (v7189 * v7143)
  t196 = (v7171 * v7139)
  t197 = (v7195 + v7191)
  t198 = (v7232 * v3132)
  t199 = (v7239 * v6683)
  t200 = (v7243 + v6625)
  t201 = (v7266 - v7167)
  t202 = (v7311 - v7309)
  t203 = (v7321 + v7313)
  t204 = (v7323 * v7331)
  t205 = (v7333 + v7309)
  t206 = (v7345 - v7337)
  t207 = (v7359 - v7337)
  t208 = (v7377 + v7369)
  t209 = (v7337 + v4405)
  t210 = (v7407 + v7399)
  t211 = (v7520 * v7331)
  t212 = (v7510 - v7528)
  t213 = (v7540 + v7532)
  t214 = (v7578 + v7528)
  t215 = (v7602 + v7594)
  t216 = (v7604 + v5920)
  t217 = extract<63:56>(v2048)
  t218 = extract<55:48>(v2048)
  t219 = extract<47:40>(v2048)
  t220 = extract<39:32>(v2048)
  t221 = extract<31:24>(v2048)
  t222 = extract<23:16>(v2048)
  t223 = extract<15:8>(v2048)
  t224 = extract<63:56>(v2050)
  t225 = extract<55:48>(v2050)
  t226 = extract<47:40>(v2050)
  t227 = extract<39:32>(v2050)
  t228 = extract<31:24>(v2050)
  t229 = extract<23:16>(v2050)
  t230 = extract<15:8>(v2050)
  t231 = extract<63:56>(v2054)
  t232 = extract<55:48>(v2054)
  t233 = extract<47:40>(v2054)
  t234 = extract<39:32>(v2054)
  t235 = extract<31:24>(v2054)
  t236 = extract<23:16>(v2054)
  t237 = extract<15:8>(v2054)
  t238 = extract<63:56>(v2058)
  t239 = extract<55:48>(v2058)
  t240 = extract<47:40>(v2058)
  t241 = extract<39:32>(v2058)
  t242 = extract<31:24>(v2058)
  t243 = extract<23:16>(v2058)
  t244 = extract<15:8>(v2058)
  t245 = extract<63:56>(v2056)
  t246 = extract<55:48>(v2056)
  t247 = extract<47:40>(v2056)
  t248 = extract<39:32>(v2056)
  t249 = extract<31:24>(v2056)
  t250 = extract<23:16>(v2056)
  t251 = extract<15:8>(v2056)
  t252 = extract<63:56>(v2051)
  t253 = extract<55:48>(v2051)
  t254 = extract<47:40>(v2051)
  t255 = extract<39:32>(v2051)
  t256 = extract<31:24>(v2051)
  t257 = extract<23:16>(v2051)
  t258 = extract<15:8>(v2051)
  t259 = extract<63:56>(v2053)
  t260 = extract<55:48>(v2053)
  t261 = extract<47:40>(v2053)
  t262 = extract<39:32>(v2053)
  t263 = extract<31:24>(v2053)
  t264 = extract<23:16>(v2053)
  t265 = extract<15:8>(v2053)
  t266 = extract<63:56>(v2055)
  t267 = extract<55:48>(v2055)
  t268 = extract<47:40>(v2055)
  t269 = extract<39:32>(v2055)
  t270 = extract<31:24>(v2055)
  t271 = extract<23:16>(v2055)
  t272 = extract<15:8>(v2055)
  t273 = extract<63:56>(v2057)
  t274 = extract<55:48>(v2057)
  t275 = extract<47:40>(v2057)
  t276 = extract<39:32>(v2057)
  t277 = extract<31:24>(v2057)
  t278 = extract<23:16>(v2057)
  t279 = extract<15:8>(v2057)
  t280 = extract<63:56>(v2403)
  t281 = extract<55:48>(v2403)
  t282 = extract<47:40>(v2403)
  t283 = extract<39:32>(v2403)
  t284 = extract<31:24>(v2403)
  t285 = extract<23:16>(v2403)
  t286 = extract<15:8>(v2403)
  t287 = extract<63:56>(v2059)
  t288 = extract<55:48>(v2059)
  t289 = extract<47:40>(v2059)
  t290 = extract<39:32>(v2059)
  t291 = extract<31:24>(v2059)
  t292 = extract<23:16>(v2059)
  t293 = extract<15:8>(v2059)
  t294 = extract<63:56>(v2049)
  t295 = extract<55:48>(v2049)
  t296 = extract<47:40>(v2049)
  t297 = extract<39:32>(v2049)
  t298 = extract<31:24>(v2049)
  t299 = extract<23:16>(v2049)
  t300 = extract<15:8>(v2049)
  t301 = extract<63:56>(v3132)
  t302 = extract<55:48>(v3132)
  t303 = extract<47:40>(v3132)
  t304 = extract<39:32>(v3132)
  t305 = extract<31:24>(v3132)
  t306 = extract<23:16>(v3132)
  t307 = extract<15:8>(v3132)
  t308 = extract<63:56>(v3151)
  t309 = extract<55:48>(v3151)
  t310 = extract<47:40>(v3151)
  t311 = extract<39:32>(v3151)
  t312 = extract<31:24>(v3151)
  t313 = extract<23:16>(v3151)
  t314 = extract<15:8>(v3151)
  t315 = extract<63:56>(v4418)
  t316 = extract<55:48>(v4418)
  t317 = extract<47:40>(v4418)
  t318 = extract<39:32>(v4418)
  t319 = extract<31:24>(v4418)
  t320 = extract<23:16>(v4418)
  t321 = extract<15:8>(v4418)
  t322 = extract<63:56>(v4431)
  t323 = extract<55:48>(v4431)
  t324 = extract<47:40>(v4431)
  t325 = extract<39:32>(v4431)
  t326 = extract<31:24>(v4431)
  t327 = extract<23:16>(v4431)
  t328 = extract<15:8>(v4431)
  t329 = extract<63:56>(v4444)
  t330 = extract<55:48>(v4444)
  t331 = extract<47:40>(v4444)
  t332 = extract<39:32>(v4444)
  t333 = extract<31:24>(v4444)
  t334 = extract<23:16>(v4444)
  t335 = extract<15:8>(v4444)
  t336 = extract<63:56>(v4457)
  t337 = extract<55:48>(v4457)
  t338 = extract<47:40>(v4457)
  t339 = extract<39:32>(v4457)
  t340 = extract<31:24>(v4457)
  t341 = extract<23:16>(v4457)
  t342 = extract<15:8>(v4457)
  t343 = extract<63:56>(v4470)
  t344 = extract<55:48>(v4470)
  t345 = extract<47:40>(v4470)
  t346 = extract<39:32>(v4470)
  t347 = extract<31:24>(v4470)
  t348 = extract<23:16>(v4470)
  t349 = extract<15:8>(v4470)
  t350 = extract<63:56>(v4483)
  t351 = extract<55:48>(v4483)
  t352 = extract<47:40>(v4483)
  t353 = extract<39:32>(v4483)
  t354 = extract<31:24>(v4483)
  t355 = extract<23:16>(v4483)
  t356 = extract<15:8>(v4483)
  t357 = extract<63:56>(v4498)
  t358 = extract<55:48>(v4498)
  t359 = extract<47:40>(v4498)
  t360 = extract<39:32>(v4498)
  t361 = extract<31:24>(v4498)
  t362 = extract<23:16>(v4498)
  t363 = extract<15:8>(v4498)
  t364 = (v5293 - v5300)
  t365 = (((v5231 == 1) ? 0x1 : 0x0) & 0x1)
  t366 = zext<?>(v5361)
  t367 = (extract<31:0>(v5319) & v5362)
  t368 = extract<63:56>(v5366)
  t369 = extract<55:48>(v5366)
  t370 = extract<47:40>(v5366)
  t371 = extract<39:32>(v5366)
  t372 = extract<31:24>(v5365)
  t373 = extract<23:16>(v5365)
  t374 = extract<15:8>(v5365)
  t375 = extract<63:56>(v5397)
  t376 = extract<55:48>(v5397)
  t377 = extract<47:40>(v5397)
  t378 = extract<39:32>(v5397)
  t379 = extract<31:24>(v5397)
  t380 = extract<23:16>(v5397)
  t381 = extract<15:8>(v5397)
  t382 = extract<63:56>(v5828)
  t383 = extract<55:48>(v5828)
  t384 = extract<47:40>(v5828)
  t385 = extract<39:32>(v5828)
  t386 = extract<31:24>(v5828)
  t387 = extract<23:16>(v5828)
  t388 = extract<15:8>(v5828)
  t389 = extract<63:56>(v5920)
  t390 = extract<55:48>(v5920)
  t391 = extract<47:40>(v5920)
  t392 = extract<39:32>(v5920)
  t393 = extract<31:24>(v5920)
  t394 = extract<23:16>(v5920)
  t395 = extract<15:8>(v5920)
  t396 = extract<31:0>(v4496)
  t397 = (v5943 & 0x3b5d38)
  t398 = (v5946 + v5946)
  t399 = extract<31:0>((v4496 + v5941))
  t400 = (v5963 & 0x7fffff)
  t401 = -(v5954)
  t402 = extract<31:0>((v4496 + v5977))
  t403 = (v5985 + 0x3b5d38)
  t404 = (v5988 & 0x7fffff)
  t405 = (extract<31:0>(v6018) & 0x2c6d98)
  t406 = (v5968 - 0x3b5d38)
  t407 = (v5997 - v5968)
  t408 = (extract<31:0>(v6009) + extract<31:0>(v6048))
  t409 = extract<31:0>((v6068 + v6076))
  t410 = (v6078 & 0x7fffff)
  t411 = (v6078 - v6025)
  t412 = (v6091 - extract<31:0>(v6065))
  t413 = (0x7fffff & v6100)
  t414 = (extract<31:0>(v6140) & 0x1c4be)
  t415 = (v6067 & 0x7fffff)
  t416 = (extract<31:0>(v6169) & extract<31:0>(v6048))
  t417 = (v6083 - 0x1636cc)
  t418 = (extract<31:0>(v6194) | v6171)
  t419 = (v6109 - v6083)
  t420 = (v6025 | extract<31:0>(v6065))
  t421 = -(v6255)
  t422 = (v6263 & 0x7fffff)
  t423 = (extract<31:0>(v6286) & extract<31:0>(v6065))
  t424 = (v6288 | extract<31:0>(v6236))
  t425 = (v6296 | v6147)
  t426 = (v6196 + extract<31:0>(v6133))
  t427 = (v6312 - v6304)
  t428 = (v6321 + 0x2e25f)
  t429 = extract<63:56>(v5928)
  t430 = extract<55:48>(v5928)
  t431 = extract<47:40>(v5928)
  t432 = extract<39:32>(v5928)
  t433 = extract<31:24>(v5928)
  t434 = extract<23:16>(v5928)
  t435 = extract<15:8>(v5928)
  t436 = extract<63:56>(v6578)
  t437 = extract<55:48>(v6578)
  t438 = extract<47:40>(v6578)
  t439 = extract<39:32>(v6578)
  t440 = extract<31:24>(v6578)
  t441 = extract<23:16>(v6578)
  t442 = extract<15:8>(v6578)
  t443 = extract<63:56>(v6625)
  t444 = extract<55:48>(v6625)
  t445 = extract<47:40>(v6625)
  t446 = extract<39:32>(v6625)
  t447 = extract<31:24>(v6625)
  t448 = extract<23:16>(v6625)
  t449 = extract<15:8>(v6625)
  t450 = extract<63:56>(v6696)
  t451 = extract<55:48>(v6696)
  t452 = extract<47:40>(v6696)
  t453 = extract<39:32>(v6696)
  t454 = extract<31:24>(v6696)
  t455 = extract<23:16>(v6696)
  t456 = extract<15:8>(v6696)
  t457 = extract<63:56>(v6731)
  t458 = extract<55:48>(v6731)
  t459 = extract<47:40>(v6731)
  t460 = extract<39:32>(v6731)
  t461 = extract<31:24>(v6731)
  t462 = extract<23:16>(v6731)
  t463 = extract<15:8>(v6731)
  t464 = extract<63:56>(v6814)
  t465 = extract<55:48>(v6814)
  t466 = extract<47:40>(v6814)
  t467 = extract<39:32>(v6814)
  t468 = extract<31:24>(v6814)
  t469 = extract<23:16>(v6814)
  t470 = extract<15:8>(v6814)
  t471 = extract<31:0>(v6876)
  t472 = (v6869 - v6862)
  t473 = (extract<31:0>(v6876) + zext<?>(v6902))
  t474 = (v6908 - (v6892 + zext<?>(v6926)))
  t475 = extract<63:56>(v6969)
  t476 = extract<55:48>(v6969)
  t477 = extract<47:40>(v6969)
  t478 = extract<39:32>(v6969)
  t479 = extract<31:24>(v6969)
  t480 = extract<23:16>(v6969)
  t481 = extract<15:8>(v6969)
  t482 = extract<63:56>(v7089)
  t483 = extract<55:48>(v7089)
  t484 = extract<47:40>(v7089)
  t485 = extract<39:32>(v7089)
  t486 = extract<31:24>(v7089)
  t487 = extract<23:16>(v7089)
  t488 = extract<15:8>(v7089)
  t489 = extract<63:56>(v7124)
  t490 = extract<55:48>(v7124)
  t491 = extract<47:40>(v7124)
  t492 = extract<39:32>(v7124)
  t493 = extract<31:24>(v7124)
  t494 = extract<23:16>(v7124)
  t495 = extract<15:8>(v7124)
  t496 = extract<63:56>(v7211)
  t497 = extract<55:48>(v7211)
  t498 = extract<47:40>(v7211)
  t499 = extract<39:32>(v7211)
  t500 = extract<31:24>(v7211)
  t501 = extract<23:16>(v7211)
  t502 = extract<15:8>(v7211)
  t503 = extract<63:56>(v7247)
  t504 = extract<55:48>(v7247)
  t505 = extract<47:40>(v7247)
  t506 = extract<39:32>(v7247)
  t507 = extract<31:24>(v7247)
  t508 = extract<23:16>(v7247)
  t509 = extract<15:8>(v7247)
  t510 = extract<63:56>(v7290)
  t511 = extract<55:48>(v7290)
  t512 = extract<47:40>(v7290)
  t513 = extract<39:32>(v7290)
  t514 = extract<31:24>(v7290)
  t515 = extract<23:16>(v7290)
  t516 = extract<15:8>(v7290)
  t517 = extract<63:56>(v7417)
  t518 = extract<55:48>(v7417)
  t519 = extract<47:40>(v7417)
  t520 = extract<39:32>(v7417)
  t521 = extract<31:24>(v7417)
  t522 = extract<23:16>(v7417)
  t523 = extract<15:8>(v7417)
  t524 = extract<7:0>(v7680)
  t525 = (0x2 * extract<7:0>(v7680))
  t526 = (0x3 * extract<7:0>(v7680))
  t527 = (0x4 * extract<7:0>(v7680))
  t528 = (0x5 * extract<7:0>(v7680))
  t529 = (0x6 * extract<7:0>(v7680))
  t530 = (0x7 * extract<7:0>(v7680))
  t531 = (0x8 * extract<7:0>(v7680))
  t532 = (0x9 * extract<7:0>(v7680))
  t533 = (0xa * extract<7:0>(v7680))
  t534 = (0xb * extract<7:0>(v7680))
  t535 = (0xc * extract<7:0>(v7680))
  t536 = (0xd * extract<7:0>(v7680))
  t537 = (0xe * extract<7:0>(v7680))
  t538 = (0xf * extract<7:0>(v7680))
  t539 = (0x10 * extract<7:0>(v7680))
  t540 = (0x11 * extract<7:0>(v7680))
  t541 = (0x12 * extract<7:0>(v7680))
  t542 = (0x13 * extract<7:0>(v7680))
  t543 = (0x14 * extract<7:0>(v7680))
  t544 = (0x15 * extract<7:0>(v7680))
  t545 = (0x16 * extract<7:0>(v7680))
  t546 = (0x17 * extract<7:0>(v7680))
  t547 = (0x18 * extract<7:0>(v7680))
  t548 = (0x19 * extract<7:0>(v7680))
  t549 = (0x1a * extract<7:0>(v7680))
  t550 = (0x1b * extract<7:0>(v7680))
  t551 = (0x1c * extract<7:0>(v7680))
  t552 = (0x1d * extract<7:0>(v7680))
  t553 = (0x1e * extract<7:0>(v7680))
  t554 = (0x1f * extract<7:0>(v7680))
  t555 = (0x20 * extract<7:0>(v7680))
  t556 = (0x21 * extract<7:0>(v7680))
  t557 = (0x22 * extract<7:0>(v7680))
  t558 = (0x23 * extract<7:0>(v7680))
  t559 = (0x24 * extract<7:0>(v7680))
  t560 = (0x25 * extract<7:0>(v7680))
  t561 = (0x26 * extract<7:0>(v7680))
  t562 = (0x27 * extract<7:0>(v7680))
  t563 = (0x28 * extract<7:0>(v7680))
  t564 = (0x29 * extract<7:0>(v7680))
  t565 = (0x2a * extract<7:0>(v7680))
  t566 = (0x2b * extract<7:0>(v7680))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f76ec5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142bb92fd: mov rbp, rsp
    rbp = v2770;

    // 0x142bb9307: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x142bb930f: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x142bb9317: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x142bb9351: mov rbx, rsi
    rbx = v2843;

    // 0x142bb9369: mov r11, rdx
    r11 = v2824;

    // 0x142bb937a: mov rdx, rax
    rdx = v2885;

    // 0x142bb9380: mov rsi, rdx
    rsi = v2889;

    // 0x142bb9393: imul rdi, rcx
    rdi = v2909;

    // 0x142bb93c2: imul rsi, rcx
    rsi = v2978;

    // 0x142bb93ee: mov rdx, r9
    rdx = v2792;

    // 0x142bb9419: imul rsi, rbx
    rsi = v3072;

    // 0x142bb9430: mov rdi, rsi
    rdi = v3095;

    // 0x142bb9440: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x142bb9456: imul rdx, rsi
    rdx = t1;

    // 0x142bb945a: add rdx, qword ptr [r12 + 0x30]
    rdx = t2;

    // 0x142bb9466: imul rcx, r11
    rcx = v3124;

    // 0x142bb94a1: add rdi, rdx
    rdi = v3246;

    // 0x142bb94ab: mov rcx, r12
    rcx = v2673;

    // 0x142bb94e0: mov rcx, qword ptr [rcx + 0xf0]
    rcx = v2406;

    // 0x142bb94ec: mov r13, rcx
    r13 = v3337;

    // 0x142bb94ef: mov r14, rcx
    r14 = v3337;

    // 0x142bb9500: imul rdx, rbx
    rdx = v3329;

    // 0x142bb950f: mov r15, r10
    r15 = v3392;

    // 0x142bb9521: add r15, rax
    r15 = v3405;

    // 0x142bb952b: mov r9, rdi
    r9 = v3428;

    // 0x142bb9532: add r9, r15
    r9 = v3420;

    // 0x142bb9570: mov rcx, r9
    rcx = v3441;

    // 0x142bb95e9: mov r14, qword ptr [rbp - 0x70]
    r14 = v3337;

    // 0x142bb95ed: mov rax, r14
    rax = v3735;

    // 0x142bb9605: mov r10, r8
    r10 = v3469;

    // 0x142bb960e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3451;

    // 0x142bb96a7: mov r12, qword ptr [rbp - 0x10]
    r12 = v2824;

    // 0x142bb96ab: imul rcx, r12
    rcx = v4023;

    // 0x142bb96c3: mov rdi, r14
    rdi = v3735;

    // 0x142bb96c6: xor rdi, rdx
    rdi = v4066;

    // 0x142bb96cd: mov rcx, rdi
    rcx = v4077;

    // 0x142bb96d4: mov rsi, rdi
    rsi = v4077;

    // 0x142bb96e8: mov r9, r14
    r9 = v3735;

    // 0x142bb96eb: xor r9, r8
    r9 = v4106;

    // 0x142bb96f2: mov rcx, r9
    rcx = v4117;

    // 0x142bb96f9: mov rax, r9
    rax = v4117;

    // 0x142bb972b: mov rdi, r14
    rdi = v3735;

    // 0x142bb972e: xor rdi, rsi
    rdi = v4185;

    // 0x142bb9735: mov rcx, rdi
    rcx = v4196;

    // 0x142bb973c: mov r8, rdi
    r8 = v4196;

    // 0x142bb9767: mov r8, r14
    r8 = v3735;

    // 0x142bb976a: xor r8, rsi
    r8 = v4252;

    // 0x142bb9771: mov rcx, r8
    rcx = v4263;

    // 0x142bb9778: mov r9, r8
    r9 = v4263;

    // 0x142bb97ac: mov r8, r14
    r8 = v3735;

    // 0x142bb97af: xor r8, rdi
    r8 = v4335;

    // 0x142bb97b6: mov rcx, r8
    rcx = v4346;

    // 0x142bb97bd: mov r9, r8
    r9 = v4346;

    // 0x142bb97de: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x142bb97e2: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x142bb97e9: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x142bb97f4: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x142bb97fc: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x142bb980a: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x142bb9818: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x142bb9826: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x142bb9834: mov r14, qword ptr [rax + 0x158]
    r14 = v2059;

    // 0x142bb983b: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x142bb9853: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2940;

    // 0x142bb9865: mov rbx, rax
    rbx = v4521;

    // 0x142bb9876: mov rdi, r9
    rdi = v4515;

    // 0x142bb9879: xor rdi, rax
    rdi = v4541;

    // 0x142bb9880: mov rcx, rdi
    rcx = v4552;

    // 0x142bb9887: mov rsi, rdi
    rsi = v4552;

    // 0x142bb989e: mov r11, r9
    r11 = v4515;

    // 0x142bb98a1: xor r11, r8
    r11 = v4588;

    // 0x142bb98a8: mov rcx, r11
    rcx = v4599;

    // 0x142bb98af: mov rdi, r11
    rdi = v4599;

    // 0x142bb98b6: shr rdi, cl
    rdi = v4614;

    // 0x142bb98d1: mov r8, r9
    r8 = v4515;

    // 0x142bb98d4: xor r8, rax
    r8 = v4650;

    // 0x142bb98db: mov rcx, r8
    rcx = v4661;

    // 0x142bb98e2: mov r11, r8
    r11 = v4661;

    // 0x142bb9914: mov r15, qword ptr [rbp - 0x20]
    r15 = v2845;

    // 0x142bb991b: mov r13, qword ptr [rbp - 0x28]
    r13 = v2796;

    // 0x142bb992c: sub rax, rdx
    rax = v4743;

    // 0x142bb9937: imul rax, r8
    rax = v4745;

    // 0x142bb994b: mov r8, r9
    r8 = v4515;

    // 0x142bb9952: xor r8, rdi
    r8 = v4779;

    // 0x142bb9959: mov rcx, r8
    rcx = v4801;

    // 0x142bb9960: mov r11, r8
    r11 = v4801;

    // 0x142bb998a: mov r11, rdi
    r11 = v4872;

    // 0x142bb9997: mov r8, r9
    r8 = v4515;

    // 0x142bb999a: xor r8, rdi
    r8 = v4876;

    // 0x142bb99a1: mov rcx, r8
    rcx = v4887;

    // 0x142bb99a8: mov r15, r8
    r15 = v4887;

    // 0x142bb99d0: add rax, rdx
    rax = v4766;

    // 0x142bb99d3: mov rcx, r15
    rcx = v4947;

    // 0x142bb99ea: add r9, rax
    r9 = v4965;

    // 0x142bb99f7: mov r8, r14
    r8 = v4496;

    // 0x142bb99fa: xor r8, rdi
    r8 = t3;

    // 0x142bb99fd: imul r8, rdi
    r8 = t4;

    // 0x142bb9a01: mov rcx, r8
    rcx = v5016;

    // 0x142bb9a04: shr rcx, 0x3c
    rcx = t5;

    // 0x142bb9a08: mov rdx, r8
    rdx = v5016;

    // 0x142bb9a0b: shr rdx, 0x20
    rdx = t6;

    // 0x142bb9a0f: shr rdx, cl
    rdx = t7;

    // 0x142bb9a1c: mov rbx, r14
    rbx = v4496;

    // 0x142bb9a1f: xor rbx, r11
    rbx = t8;

    // 0x142bb9a22: imul rbx, r11
    rbx = t9;

    // 0x142bb9a26: mov rcx, rbx
    rcx = v5056;

    // 0x142bb9a29: shr rcx, 0x3c
    rcx = t10;

    // 0x142bb9a2d: mov rax, rbx
    rax = v5056;

    // 0x142bb9a30: shr rax, 0x20
    rax = t11;

    // 0x142bb9a34: shr rax, cl
    rax = t12;

    // 0x142bb9a37: xor rdx, r8
    rdx = t13;

    // 0x142bb9a3a: imul rdx, rdi
    rdx = t14;

    // 0x142bb9a3e: xor rax, rbx
    rax = t15;

    // 0x142bb9a41: imul rax, r11
    rax = t16;

    // 0x142bb9a45: xor rdx, rax
    rdx = t17;

    // 0x142bb9a52: xor r8, rdx
    r8 = t18;

    // 0x142bb9a5f: mov rdi, r14
    rdi = v4496;

    // 0x142bb9a62: xor rdi, rdx
    rdi = t19;

    // 0x142bb9a65: imul rdi, rdx
    rdi = t20;

    // 0x142bb9a69: mov rcx, rdi
    rcx = v5134;

    // 0x142bb9a6c: shr rcx, 0x3c
    rcx = t21;

    // 0x142bb9a70: mov r11, rdi
    r11 = v5134;

    // 0x142bb9a73: shr r11, 0x20
    r11 = t22;

    // 0x142bb9a77: shr r11, cl
    r11 = t23;

    // 0x142bb9a7a: xor r11, rdi
    r11 = t24;

    // 0x142bb9a7d: imul r11, rdx
    r11 = t25;

    // 0x142bb9a81: xor r11, rax
    r11 = t26;

    // 0x142bb9a8e: xor rcx, r11
    rcx = t27;

    // 0x142bb9aab: imul r10, rdx
    r10 = v5201;

    // 0x142bb9aaf: or rcx, r8
    rcx = t28;

    // 0x142bb9ab2: sete dl
    rdx = t29;

    // 0x142bb9abf: mov r11, r14
    r11 = v4496;

    // 0x142bb9ac2: xor r11, r8
    r11 = t30;

    // 0x142bb9ac5: imul r11, r8
    r11 = t31;

    // 0x142bb9ac9: mov rcx, r11
    rcx = v5246;

    // 0x142bb9acc: shr rcx, 0x3c
    rcx = t32;

    // 0x142bb9ad0: mov rbx, r11
    rbx = v5246;

    // 0x142bb9ad3: shr rbx, 0x20
    rbx = t33;

    // 0x142bb9ad7: shr rbx, cl
    rbx = t34;

    // 0x142bb9ada: and dl, r12b
    rdx = t35;

    // 0x142bb9add: xor rbx, r11
    rbx = t36;

    // 0x142bb9ae0: imul rbx, r8
    rbx = t37;

    // 0x142bb9ae4: xor rbx, rax
    rbx = t38;

    // 0x142bb9af7: sete r8b
    r8 = t39;

    // 0x142bb9afb: mov rsi, r8
    rsi = v5317;

    // 0x142bb9b08: mov r11, r14
    r11 = v4496;

    // 0x142bb9b0b: xor r11, r8
    r11 = t40;

    // 0x142bb9b0e: imul r11, r8
    r11 = t41;

    // 0x142bb9b12: mov rcx, r11
    rcx = v5332;

    // 0x142bb9b15: shr rcx, 0x3c
    rcx = t42;

    // 0x142bb9b19: mov rbx, r11
    rbx = v5332;

    // 0x142bb9b1c: shr rbx, 0x20
    rbx = t43;

    // 0x142bb9b20: shr rbx, cl
    rbx = t44;

    // 0x142bb9b23: movzx ecx, dl
    rcx = t45;

    // 0x142bb9b26: and esi, ecx
    rsi = t46;

    // 0x142bb9b28: mov rdx, rsi
    rdx = v5366;

    // 0x142bb9b2f: xor rbx, r11
    rbx = t47;

    // 0x142bb9b32: imul rbx, r8
    rbx = t48;

    // 0x142bb9b36: xor rbx, rax
    rbx = t49;

    // 0x142bb9b40: mov rax, rbx
    rax = v5397;

    // 0x142bb9b43: sub rax, r9
    rax = t50;

    // 0x142bb9b46: sub rax, r10
    rax = t51;

    // 0x142bb9b53: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4431;

    // 0x142bb9b57: mov r15, rdi
    r15 = v5435;

    // 0x142bb9b5a: xor r15, r11
    r15 = t52;

    // 0x142bb9b5d: imul r15, r11
    r15 = t53;

    // 0x142bb9b61: mov rcx, r15
    rcx = v5446;

    // 0x142bb9b64: shr rcx, 0x3c
    rcx = t54;

    // 0x142bb9b68: mov r8, r15
    r8 = v5446;

    // 0x142bb9b6b: shr r8, 0x20
    r8 = t55;

    // 0x142bb9b6f: shr r8, cl
    r8 = t56;

    // 0x142bb9b7c: add rsi, rax
    rsi = t57;

    // 0x142bb9b7f: xor r8, r15
    r8 = t58;

    // 0x142bb9b82: imul r8, r11
    r8 = t59;

    // 0x142bb9b90: mov r15, rdi
    r15 = v5435;

    // 0x142bb9b93: xor r15, r11
    r15 = t60;

    // 0x142bb9b96: imul r15, r11
    r15 = t61;

    // 0x142bb9b9a: mov rcx, r15
    rcx = v5507;

    // 0x142bb9b9d: shr rcx, 0x3c
    rcx = t62;

    // 0x142bb9ba1: mov rax, r15
    rax = v5507;

    // 0x142bb9ba4: shr rax, 0x20
    rax = t63;

    // 0x142bb9ba8: shr rax, cl
    rax = t64;

    // 0x142bb9bab: xor rax, r15
    rax = t65;

    // 0x142bb9bae: imul rax, r11
    rax = t66;

    // 0x142bb9bb2: xor r8, rax
    r8 = t67;

    // 0x142bb9bbf: mov r15, rdi
    r15 = v5435;

    // 0x142bb9bc2: xor r15, r11
    r15 = t68;

    // 0x142bb9bc5: imul r15, r11
    r15 = t69;

    // 0x142bb9bc9: mov rcx, r15
    rcx = v5565;

    // 0x142bb9bcc: shr rcx, 0x3c
    rcx = t70;

    // 0x142bb9bd0: mov r12, r15
    r12 = v5565;

    // 0x142bb9bd3: shr r12, 0x20
    r12 = t71;

    // 0x142bb9bd7: shr r12, cl
    r12 = t72;

    // 0x142bb9be4: xor rcx, r8
    rcx = t73;

    // 0x142bb9be7: xor r12, r15
    r12 = t74;

    // 0x142bb9bea: imul r12, r11
    r12 = t75;

    // 0x142bb9bee: xor r12, rax
    r12 = t76;

    // 0x142bb9bfb: xor r8, r12
    r8 = t77;

    // 0x142bb9bfe: or r8, rcx
    r8 = t78;

    // 0x142bb9c0b: mov r15, rdi
    r15 = v5435;

    // 0x142bb9c0e: xor r15, r11
    r15 = t79;

    // 0x142bb9c11: imul r15, r11
    r15 = t80;

    // 0x142bb9c15: mov rcx, r15
    rcx = v5648;

    // 0x142bb9c18: shr rcx, 0x3c
    rcx = t81;

    // 0x142bb9c1c: mov r12, r15
    r12 = v5648;

    // 0x142bb9c1f: shr r12, 0x20
    r12 = t82;

    // 0x142bb9c23: shr r12, cl
    r12 = t83;

    // 0x142bb9c26: xor r12, r15
    r12 = t84;

    // 0x142bb9c29: imul r12, r11
    r12 = t85;

    // 0x142bb9c2d: xor r12, rax
    r12 = t86;

    // 0x142bb9c3a: xor rcx, r12
    rcx = t87;

    // 0x142bb9c3d: imul rsi, rdx
    rsi = t88;

    // 0x142bb9c41: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3191;

    // 0x142bb9c4b: lea rdx, [r10 + rsi]
    rdx = t89;

    // 0x142bb9c4f: add rdx, r9
    rdx = t90;

    // 0x142bb9c5c: sub r15, rdx
    r15 = t91;

    // 0x142bb9c6e: or rcx, r8
    rcx = t92;

    // 0x142bb9c71: sete r13b
    r13 = t93;

    // 0x142bb9c7f: xor rdi, r11
    rdi = t94;

    // 0x142bb9c82: imul rdi, r11
    rdi = t95;

    // 0x142bb9c86: mov rcx, rdi
    rcx = v5781;

    // 0x142bb9c89: shr rcx, 0x3c
    rcx = t96;

    // 0x142bb9c8d: mov r8, rdi
    r8 = v5781;

    // 0x142bb9c90: shr r8, 0x20
    r8 = t97;

    // 0x142bb9c94: shr r8, cl
    r8 = t98;

    // 0x142bb9c9a: xor r8, rdi
    r8 = t99;

    // 0x142bb9c9d: imul r8, r11
    r8 = t100;

    // 0x142bb9ca1: xor r8, rax
    r8 = t101;

    // 0x142bb9ca8: mov rax, r8
    rax = v5828;

    // 0x142bb9cab: sub rax, r9
    rax = t102;

    // 0x142bb9cae: sub rax, r10
    rax = t103;

    // 0x142bb9cb1: sub rax, rsi
    rax = t104;

    // 0x142bb9cb4: sub rax, r15
    rax = v5864;

    // 0x142bb9cc1: add rcx, rax
    rcx = t105;

    // 0x142bb9cc4: add rdx, qword ptr [rbp - 0x48]
    rdx = t106;

    // 0x142bb9cc8: add rdx, r15
    rdx = v5890;

    // 0x142bb9cd9: add rdx, rax
    rdx = t107;

    // 0x142bb9cdc: add rdx, rcx
    rdx = v5912;

    // 0x142bb9cdf: mov r9, rdx
    r9 = v5920;

    // 0x142bb9cef: mov eax, r14d
    rax = t108;

    // 0x142bb9cf2: and eax, r11d
    rax = t109;

    // 0x142bb9cf5: add eax, eax
    rax = t110;

    // 0x142bb9cf7: lea esi, [r14 + r11]
    rsi = t111;

    // 0x142bb9d00: and esi, ecx
    rsi = t112;

    // 0x142bb9d02: neg eax
    rax = t113;

    // 0x142bb9d04: lea edx, [r14 + rax]
    rdx = t114;

    // 0x142bb9d08: add edx, 0x3b5d38
    rdx = t115;

    // 0x142bb9d0e: and edx, ecx
    rdx = t116;

    // 0x142bb9d16: mov rdi, r14
    rdi = v4496;

    // 0x142bb9d19: shr rdi, 0x17
    rdi = t117;

    // 0x142bb9d1d: mov rcx, r14
    rcx = v4496;

    // 0x142bb9d20: shr rcx, 0x16
    rcx = t118;

    // 0x142bb9d24: and ecx, 0x2c6d98
    rcx = t119;

    // 0x142bb9d30: setb r15b
    r15 = t120;

    // 0x142bb9d38: seta bl
    rbx = t121;

    // 0x142bb9d3b: add edi, r15d
    rdi = t122;

    // 0x142bb9d44: lea esi, [rdi + r11]
    rsi = t123;

    // 0x142bb9d48: mov r12d, esi
    r12 = t123;

    // 0x142bb9d4b: and r12d, r8d
    r12 = t124;

    // 0x142bb9d4e: sub esi, ecx
    rsi = t125;

    // 0x142bb9d50: sub esi, ebx
    rsi = t126;

    // 0x142bb9d52: and r8d, esi
    r8 = t127;

    // 0x142bb9d55: shl rsi, 0x17
    rsi = t128;

    // 0x142bb9d59: or rdx, rsi
    rdx = t129;

    // 0x142bb9d5c: mov rsi, r14
    rsi = v4496;

    // 0x142bb9d5f: shr rsi, 0x2e
    rsi = t130;

    // 0x142bb9d63: shr r14, 0x2d
    r14 = t131;

    // 0x142bb9d67: and r14d, 0x1c4be
    r14 = t132;

    // 0x142bb9d76: sete al
    rax = t133;

    // 0x142bb9d79: and eax, r15d
    rax = t134;

    // 0x142bb9d81: setb dil
    rdi = t135;

    // 0x142bb9d85: or edi, eax
    rdi = t136;

    // 0x142bb9d96: mov r15, qword ptr [rbp - 0x58]
    r15 = v2998;

    // 0x142bb9da2: seta al
    rax = t137;

    // 0x142bb9daf: mov r15, qword ptr [rbp - 0xe8]
    r15 = v3258;

    // 0x142bb9db6: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4047;

    // 0x142bb9dc1: or ecx, ebx
    rcx = t138;

    // 0x142bb9dc3: neg ecx
    rcx = t139;

    // 0x142bb9dce: sete r11b
    r11 = t140;

    // 0x142bb9dd2: and r11d, ebx
    r11 = t141;

    // 0x142bb9dd5: or r11d, eax
    r11 = t142;

    // 0x142bb9dd8: or r11d, r14d
    r11 = t143;

    // 0x142bb9ddb: add edi, esi
    rdi = t144;

    // 0x142bb9ddd: sub edi, r11d
    rdi = t145;

    // 0x142bb9dea: and rdx, rax
    rdx = t146;

    // 0x142bb9ded: add edi, 0x2e25f
    rdi = t147;

    // 0x142bb9df3: shl rdi, 0x2e
    rdi = t148;

    // 0x142bb9df7: or rdx, rdi
    rdx = t149;

    // 0x142bb9dfa: mov r14, qword ptr [rbp - 0x98]
    r14 = v4418;

    // 0x142bb9e01: sub r14, rdx
    r14 = t150;

    // 0x142bb9e04: mov rax, r14
    rax = v6364;

    // 0x142bb9e0c: add rdx, rax
    rdx = v6355;

    // 0x142bb9e0f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2796;

    // 0x142bb9e1b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4515;

    // 0x142bb9e22: sub rsi, rdx
    rsi = t151;

    // 0x142bb9e25: imul rsi, qword ptr [rbp - 0x40]
    rsi = v6414;

    // 0x142bb9e2a: add rax, rsi
    rax = v6422;

    // 0x142bb9e2d: sub r14, rax
    r14 = t152;

    // 0x142bb9e3d: sub rax, rdx
    rax = t153;

    // 0x142bb9e40: add rdx, rsi
    rdx = t154;

    // 0x142bb9e43: sub rax, rsi
    rax = t155;

    // 0x142bb9e46: mov rcx, r14
    rcx = v6434;

    // 0x142bb9e49: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4918;

    // 0x142bb9e54: sub rax, rcx
    rax = v6467;

    // 0x142bb9e61: add rsi, rax
    rsi = t156;

    // 0x142bb9e64: add rdx, rcx
    rdx = v6459;

    // 0x142bb9e67: sub r14, rcx
    r14 = v6434;

    // 0x142bb9e6a: mov r15, qword ptr [rbp - 0x10]
    r15 = v5366;

    // 0x142bb9e6e: mov rcx, r15
    rcx = v6517;

    // 0x142bb9e71: mov rax, qword ptr [rbp - 0x20]
    rax = v5209;

    // 0x142bb9e75: or rcx, rax
    rcx = t157;

    // 0x142bb9e78: imul rsi, rcx
    rsi = t158;

    // 0x142bb9e7c: add rdx, rsi
    rdx = t159;

    // 0x142bb9e7f: sub r14, rsi
    r14 = t160;

    // 0x142bb9e82: mov r11, r13
    r11 = v5810;

    // 0x142bb9e8c: mov r10, r13
    r10 = v5810;

    // 0x142bb9e8f: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5739;

    // 0x142bb9e93: or r10, rbx
    r10 = v6565;

    // 0x142bb9e9a: add r14, rdx
    r14 = v6534;

    // 0x142bb9e9d: mov r13, qword ptr [rbp - 0x68]
    r13 = v2673;

    // 0x142bb9ea9: mov rdx, rdi
    rdx = v6386;

    // 0x142bb9eb1: mov rsi, rdx
    rsi = v6614;

    // 0x142bb9ebe: imul rdx, qword ptr [rbp - 0x78]
    rdx = t161;

    // 0x142bb9ecf: mov rdi, r14
    rdi = v6642;

    // 0x142bb9ed2: or rdi, rax
    rdi = v6521;

    // 0x142bb9ed5: mov rsi, rdi
    rsi = v6651;

    // 0x142bb9ed8: or rsi, rbx
    rsi = v6658;

    // 0x142bb9edb: or rsi, r11
    rsi = v6660;

    // 0x142bb9ede: mov rax, r15
    rax = v6517;

    // 0x142bb9ee1: or rsi, r15
    rsi = t162;

    // 0x142bb9ee4: or rsi, r8
    rsi = v6676;

    // 0x142bb9ee7: mov r9, qword ptr [rbp - 0x100]
    r9 = v3151;

    // 0x142bb9eee: imul r9, rsi
    r9 = t163;

    // 0x142bb9ef2: add r9, rdx
    r9 = t164;

    // 0x142bb9f03: imul r9, rsi
    r9 = t165;

    // 0x142bb9f11: add r11, r9
    r11 = t166;

    // 0x142bb9f14: imul r11, qword ptr [rbp - 0xb8]
    r11 = t167;

    // 0x142bb9f32: mov r15, qword ptr [rbp - 0xf8]
    r15 = v2792;

    // 0x142bb9f3d: or rdi, rax
    rdi = t168;

    // 0x142bb9f40: or rdi, r8
    rdi = v6756;

    // 0x142bb9f43: mov r11, rdi
    r11 = v6763;

    // 0x142bb9f46: imul r11, r15
    r11 = t169;

    // 0x142bb9f54: imul rbx, r11
    rbx = t170;

    // 0x142bb9f58: add rbx, r9
    rbx = t171;

    // 0x142bb9f69: imul r11, r12
    r11 = t172;

    // 0x142bb9f6d: add r11, r9
    r11 = t173;

    // 0x142bb9f70: mov rdx, r10
    rdx = v6567;

    // 0x142bb9f77: add r11, rbx
    r11 = v6782;

    // 0x142bb9f81: mov r10, qword ptr [rbp - 0x30]
    r10 = v4515;

    // 0x142bb9f85: mov r9, r10
    r9 = v6833;

    // 0x142bb9f88: mov rax, qword ptr [rbp - 0x18]
    rax = v4431;

    // 0x142bb9f8c: or r9, rax
    r9 = v6837;

    // 0x142bb9f8f: lea r11, [r10 + rax]
    r11 = v6837;

    // 0x142bb9f93: mov rbx, r11
    rbx = v6846;

    // 0x142bb9fa3: mov r15, rax
    r15 = v6837;

    // 0x142bb9fa6: and r15, r9
    r15 = t174;

    // 0x142bb9fa9: and rbx, r9
    rbx = t175;

    // 0x142bb9fac: shr rax, 0x21
    rax = t176;

    // 0x142bb9fb7: or r12d, eax
    r12 = t177;

    // 0x142bb9fbd: adc r10d, eax
    r10 = t178;

    // 0x142bb9fc6: sbb r10d, r12d
    r10 = t179;

    // 0x142bb9fc9: shl r10, 0x21
    r10 = t180;

    // 0x142bb9fcd: or r10, r11
    r10 = v6941;

    // 0x142bb9fd0: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4457;

    // 0x142bb9fd7: sub r9, r10
    r9 = t181;

    // 0x142bb9fda: imul r9, rsi
    r9 = t182;

    // 0x142bb9fde: add r9, r10
    r9 = t183;

    // 0x142bb9ff6: mov r15, qword ptr [rbp - 0x70]
    r15 = v3337;

    // 0x142bb9ffe: or r14, r8
    r14 = v6477;

    // 0x142bba00f: mov r9, r14
    r9 = v7005;

    // 0x142bba016: add r9, r11
    r9 = v6994;

    // 0x142bba021: mov r11, r15
    r11 = v6992;

    // 0x142bba028: add r10, qword ptr [rbp - 0xf0]
    r10 = v3979;

    // 0x142bba02f: add r10, r14
    r10 = v7037;

    // 0x142bba032: imul r10, rcx
    r10 = t184;

    // 0x142bba03a: add r11, r14
    r11 = v7025;

    // 0x142bba03d: add r9, r10
    r9 = v7053;

    // 0x142bba040: sub r11, r10
    r11 = t185;

    // 0x142bba047: add r11, r9
    r11 = v7069;

    // 0x142bba05b: imul rax, rsi
    rax = t186;

    // 0x142bba069: add r9, rax
    r9 = t187;

    // 0x142bba06c: imul r9, qword ptr [rbp - 0xd0]
    r9 = t188;

    // 0x142bba089: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4483;

    // 0x142bba090: imul r9, r14
    r9 = t189;

    // 0x142bba09e: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4498;

    // 0x142bba0a5: imul r10, r11
    r10 = t190;

    // 0x142bba0a9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6223;

    // 0x142bba0ad: sub r11, rcx
    r11 = v7151;

    // 0x142bba0b0: imul r11, rdi
    r11 = t191;

    // 0x142bba0b4: imul rdi, r14
    rdi = t192;

    // 0x142bba0c2: imul rbx, rdi
    rbx = t193;

    // 0x142bba0c6: add rbx, r9
    rbx = t194;

    // 0x142bba0d3: imul r9, r14
    r9 = t195;

    // 0x142bba0d7: imul rdi, rax
    rdi = t196;

    // 0x142bba0db: add rdi, r9
    rdi = t197;

    // 0x142bba0e2: add rdi, rbx
    rdi = v7181;

    // 0x142bba0f9: imul rax, qword ptr [rbp - 0x78]
    rax = t198;

    // 0x142bba0fe: imul rax, rsi
    rax = t199;

    // 0x142bba102: add rax, qword ptr [rbp - 0x28]
    rax = t200;

    // 0x142bba10d: sub r10, rcx
    r10 = v7153;

    // 0x142bba110: lea rax, [r11 + rcx]
    rax = v7167;

    // 0x142bba114: sub r10, r11
    r10 = t201;

    // 0x142bba11b: mov r11, rdx
    r11 = v6808;

    // 0x142bba11e: add r10, rax
    r10 = v7274;

    // 0x142bba128: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4947;

    // 0x142bba12f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5397;

    // 0x142bba136: sub rdx, rcx
    rdx = t202;

    // 0x142bba143: add rax, rdx
    rax = t203;

    // 0x142bba146: mov r10, qword ptr [rbp - 0x10]
    r10 = v5366;

    // 0x142bba14a: imul rax, r10
    rax = t204;

    // 0x142bba14e: add rax, rcx
    rax = t205;

    // 0x142bba15b: sub rdx, rax
    rdx = t206;

    // 0x142bba163: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5828;

    // 0x142bba167: sub rcx, rax
    rcx = t207;

    // 0x142bba16a: sub rcx, rdx
    rcx = v7361;

    // 0x142bba177: add rsi, rcx
    rsi = t208;

    // 0x142bba182: add rax, qword ptr [rbp - 0x48]
    rax = t209;

    // 0x142bba186: add rax, rdx
    rax = v7391;

    // 0x142bba193: add rdx, rax
    rdx = t210;

    // 0x142bba196: add rdx, rsi
    rdx = v7409;

    // 0x142bba1aa: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4521;

    // 0x142bba1ca: add rdx, rsi
    rdx = v7450;

    // 0x142bba1cd: imul rdx, qword ptr [rbp - 0x40]
    rdx = v7452;

    // 0x142bba1ee: sub rsi, rdi
    rsi = v7464;

    // 0x142bba1fe: imul r8, qword ptr [rbp - 0x20]
    r8 = v7498;

    // 0x142bba213: imul r9, r10
    r9 = t211;

    // 0x142bba217: sub rsi, r9
    rsi = t212;

    // 0x142bba224: add r10, rsi
    r10 = t213;

    // 0x142bba22b: add rax, qword ptr [rbp - 0x80]
    rax = v2794;

    // 0x142bba232: add rax, rdi
    rax = v7562;

    // 0x142bba238: add rax, r9
    rax = t214;

    // 0x142bba23b: add rax, r10
    rax = v7586;

    // 0x142bba248: add rcx, rax
    rcx = t215;

    // 0x142bba24b: add rcx, qword ptr [rbp - 0x90]
    rcx = t216;

    // 0x142bba252: mov r12, r13
    r12 = v6586;

    // 0x142bba25c: pop rbp
    rbp = v2057;

    // 0x140472de1: mov rsp, r12
    rsp = v7620;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6578;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6696;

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
    rsi = v6731;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6969;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7089;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7124;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7211;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7247;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7290;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140472df1: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t217;
    *(uint8_t*)0x7fff001fee4e = t218;
    *(uint8_t*)0x7fff001fee4d = t219;
    *(uint8_t*)0x7fff001fee4c = t220;
    *(uint8_t*)0x7fff001fee4b = t221;
    *(uint8_t*)0x7fff001fee4a = t222;
    *(uint8_t*)0x7fff001fee49 = t223;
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
    *(uint8_t*)0x7fff001fee77 = t224;
    *(uint8_t*)0x7fff001fee76 = t225;
    *(uint8_t*)0x7fff001fee75 = t226;
    *(uint8_t*)0x7fff001fee74 = t227;
    *(uint8_t*)0x7fff001fee73 = t228;
    *(uint8_t*)0x7fff001fee72 = t229;
    *(uint8_t*)0x7fff001fee71 = t230;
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
    *(uint8_t*)0x7fff001fee97 = t231;
    *(uint8_t*)0x7fff001fee96 = t232;
    *(uint8_t*)0x7fff001fee95 = t233;
    *(uint8_t*)0x7fff001fee94 = t234;
    *(uint8_t*)0x7fff001fee93 = t235;
    *(uint8_t*)0x7fff001fee92 = t236;
    *(uint8_t*)0x7fff001fee91 = t237;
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
    *(uint8_t*)0x7fff001feecf = t238;
    *(uint8_t*)0x7fff001feece = t239;
    *(uint8_t*)0x7fff001feecd = t240;
    *(uint8_t*)0x7fff001feecc = t241;
    *(uint8_t*)0x7fff001feecb = t242;
    *(uint8_t*)0x7fff001feeca = t243;
    *(uint8_t*)0x7fff001feec9 = t244;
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
    *(uint8_t*)0x7fff001fee27 = t245;
    *(uint8_t*)0x7fff001fee26 = t246;
    *(uint8_t*)0x7fff001fee25 = t247;
    *(uint8_t*)0x7fff001fee24 = t248;
    *(uint8_t*)0x7fff001fee23 = t249;
    *(uint8_t*)0x7fff001fee22 = t250;
    *(uint8_t*)0x7fff001fee21 = t251;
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
    *(uint8_t*)0x7fff001fef2f = t252;
    *(uint8_t*)0x7fff001fef2e = t253;
    *(uint8_t*)0x7fff001fef2d = t254;
    *(uint8_t*)0x7fff001fef2c = t255;
    *(uint8_t*)0x7fff001fef2b = t256;
    *(uint8_t*)0x7fff001fef2a = t257;
    *(uint8_t*)0x7fff001fef29 = t258;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t259;
    *(uint8_t*)0x7fff001fef3e = t260;
    *(uint8_t*)0x7fff001fef3d = t261;
    *(uint8_t*)0x7fff001fef3c = t262;
    *(uint8_t*)0x7fff001fef3b = t263;
    *(uint8_t*)0x7fff001fef3a = t264;
    *(uint8_t*)0x7fff001fef39 = t265;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t266;
    *(uint8_t*)0x7fff001fef46 = t267;
    *(uint8_t*)0x7fff001fef45 = t268;
    *(uint8_t*)0x7fff001fef44 = t269;
    *(uint8_t*)0x7fff001fef43 = t270;
    *(uint8_t*)0x7fff001fef42 = t271;
    *(uint8_t*)0x7fff001fef41 = t272;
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
    *(uint8_t*)0x7fff001fef67 = t273;
    *(uint8_t*)0x7fff001fef66 = t274;
    *(uint8_t*)0x7fff001fef65 = t275;
    *(uint8_t*)0x7fff001fef64 = t276;
    *(uint8_t*)0x7fff001fef63 = t277;
    *(uint8_t*)0x7fff001fef62 = t278;
    *(uint8_t*)0x7fff001fef61 = t279;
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
    *(uint8_t*)0x7fff001fef97 = t280;
    *(uint8_t*)0x7fff001fef96 = t281;
    *(uint8_t*)0x7fff001fef95 = t282;
    *(uint8_t*)0x7fff001fef94 = t283;
    *(uint8_t*)0x7fff001fef93 = t284;
    *(uint8_t*)0x7fff001fef92 = t285;
    *(uint8_t*)0x7fff001fef91 = t286;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t287;
    *(uint8_t*)0x7fff001fef9e = t288;
    *(uint8_t*)0x7fff001fef9d = t289;
    *(uint8_t*)0x7fff001fef9c = t290;
    *(uint8_t*)0x7fff001fef9b = t291;
    *(uint8_t*)0x7fff001fef9a = t292;
    *(uint8_t*)0x7fff001fef99 = t293;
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
    *(uint8_t*)0x7fff001fefb7 = t294;
    *(uint8_t*)0x7fff001fefb6 = t295;
    *(uint8_t*)0x7fff001fefb5 = t296;
    *(uint8_t*)0x7fff001fefb4 = t297;
    *(uint8_t*)0x7fff001fefb3 = t298;
    *(uint8_t*)0x7fff001fefb2 = t299;
    *(uint8_t*)0x7fff001fefb1 = t300;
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

    // 0x140458aab: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f76ed6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f76ee7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142bb92fc: push rbp
    *(uint8_t*)0x7fff001fee37 = t273;
    *(uint8_t*)0x7fff001fee36 = t274;
    *(uint8_t*)0x7fff001fee35 = t275;
    *(uint8_t*)0x7fff001fee34 = t276;
    *(uint8_t*)0x7fff001fee33 = t277;
    *(uint8_t*)0x7fff001fee32 = t278;
    *(uint8_t*)0x7fff001fee31 = t279;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142bb9338: cmp r10, rax
    *(bytes<0>*)<sym> = 0x94243c67de15c38;

    // 0x142bb934a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x49a16579c84e22f8;

    // 0x142bb935e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x49a16579c84e22f7;

    // 0x142bb9364: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142bb936c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2824;

    // 0x142bb939a: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2794;

    // 0x142bb93a1: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v2940;

    // 0x142bb93cc: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2998;

    // 0x142bb93e7: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x142bb9415: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2845;

    // 0x142bb9448: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t301;
    *(uint8_t*)0x7fff001fedbe = t302;
    *(uint8_t*)0x7fff001fedbd = t303;
    *(uint8_t*)0x7fff001fedbc = t304;
    *(uint8_t*)0x7fff001fedbb = t305;
    *(uint8_t*)0x7fff001fedba = t306;
    *(uint8_t*)0x7fff001fedb9 = t307;
    *(uint64_t*)0x7fff001fedb8 = v3132;

    // 0x142bb945f: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t308;
    *(uint8_t*)0x7fff001fed36 = t309;
    *(uint8_t*)0x7fff001fed35 = t310;
    *(uint8_t*)0x7fff001fed34 = t311;
    *(uint8_t*)0x7fff001fed33 = t312;
    *(uint8_t*)0x7fff001fed32 = t313;
    *(uint8_t*)0x7fff001fed31 = t314;
    *(uint64_t*)0x7fff001fed30 = v3151;

    // 0x142bb9476: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xa608f6eb88e87788;

    // 0x142bb947d: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3191;

    // 0x142bb94a4: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x99;
    *(uint8_t*)0x7fff001fed4e = 0x95;
    *(uint8_t*)0x7fff001fed4d = 0xbc;
    *(uint8_t*)0x7fff001fed4c = 0x2e;
    *(uint8_t*)0x7fff001fed4b = 0x1d;
    *(uint8_t*)0x7fff001fed4a = 0x2c;
    *(uint8_t*)0x7fff001fed49 = 0xaf;
    *(uint64_t*)0x7fff001fed48 = v3258;

    // 0x142bb94ae: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x142bb94bc: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2796;

    // 0x142bb94f2: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3337;

    // 0x142bb9504: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3377;

    // 0x142bb951d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3405;

    // 0x142bb9542: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3451;

    // 0x142bb9584: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bb958d: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bb95b7: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0x51367d;

    // 0x142bb95c1: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bb95c8: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bb9612: cmp qword ptr [rbp - 0x38], rcx
    *(bytes<0>*)<sym> = v3405;

    // 0x142bb9619: cmp r8, rcx
    *(bytes<0>*)<sym> = v3469;

    // 0x142bb963c: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bb964b: cmp dword ptr [rbp - 0x18], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bb967b: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0xaf;
    *(uint8_t*)0x7fff001fed46 = 0x80;
    *(uint8_t*)0x7fff001fed45 = 0x68;
    *(uint8_t*)0x7fff001fed44 = 0x9b;
    *(uint8_t*)0x7fff001fed43 = 0x3e;
    *(uint8_t*)0x7fff001fed42 = 0xaf;
    *(uint8_t*)0x7fff001fed41 = 0xcd;
    *(uint64_t*)0x7fff001fed40 = v3979;

    // 0x142bb96b2: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xaf;
    *(uint8_t*)0x7fff001fed86 = 0x80;
    *(uint8_t*)0x7fff001fed85 = 0x68;
    *(uint8_t*)0x7fff001fed84 = 0x9b;
    *(uint8_t*)0x7fff001fed83 = 0x3e;
    *(uint8_t*)0x7fff001fed82 = 0xaf;
    *(uint8_t*)0x7fff001fed81 = 0xcd;
    *(uint64_t*)0x7fff001fed80 = v4047;

    // 0x142bb97db: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf45f1440ec401ebb;

    // 0x142bb97e5: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xa3;
    *(uint8_t*)0x7fff001fedee = 0x9e;
    *(uint8_t*)0x7fff001feded = 0x7a;
    *(uint8_t*)0x7fff001fedec = 0xd7;
    *(uint8_t*)0x7fff001fedeb = 0xb1;
    *(uint8_t*)0x7fff001fedea = 0x4e;
    *(uint8_t*)0x7fff001fede9 = 0xf;
    *(uint64_t*)0x7fff001fede8 = v4405;

    // 0x142bb97ed: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t315;
    *(uint8_t*)0x7fff001fed9e = t316;
    *(uint8_t*)0x7fff001fed9d = t317;
    *(uint8_t*)0x7fff001fed9c = t318;
    *(uint8_t*)0x7fff001fed9b = t319;
    *(uint8_t*)0x7fff001fed9a = t320;
    *(uint8_t*)0x7fff001fed99 = t321;
    *(uint64_t*)0x7fff001fed98 = v4418;

    // 0x142bb97f8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t322;
    *(uint8_t*)0x7fff001fee1e = t323;
    *(uint8_t*)0x7fff001fee1d = t324;
    *(uint8_t*)0x7fff001fee1c = t325;
    *(uint8_t*)0x7fff001fee1b = t326;
    *(uint8_t*)0x7fff001fee1a = t327;
    *(uint8_t*)0x7fff001fee19 = t328;
    *(uint64_t*)0x7fff001fee18 = v4431;

    // 0x142bb9803: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t329;
    *(uint8_t*)0x7fff001fed7e = t330;
    *(uint8_t*)0x7fff001fed7d = t331;
    *(uint8_t*)0x7fff001fed7c = t332;
    *(uint8_t*)0x7fff001fed7b = t333;
    *(uint8_t*)0x7fff001fed7a = t334;
    *(uint8_t*)0x7fff001fed79 = t335;
    *(uint64_t*)0x7fff001fed78 = v4444;

    // 0x142bb9811: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t336;
    *(uint8_t*)0x7fff001fed6e = t337;
    *(uint8_t*)0x7fff001fed6d = t338;
    *(uint8_t*)0x7fff001fed6c = t339;
    *(uint8_t*)0x7fff001fed6b = t340;
    *(uint8_t*)0x7fff001fed6a = t341;
    *(uint8_t*)0x7fff001fed69 = t342;
    *(uint64_t*)0x7fff001fed68 = v4457;

    // 0x142bb981f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t343;
    *(uint8_t*)0x7fff001fed66 = t344;
    *(uint8_t*)0x7fff001fed65 = t345;
    *(uint8_t*)0x7fff001fed64 = t346;
    *(uint8_t*)0x7fff001fed63 = t347;
    *(uint8_t*)0x7fff001fed62 = t348;
    *(uint8_t*)0x7fff001fed61 = t349;
    *(uint64_t*)0x7fff001fed60 = v4470;

    // 0x142bb982d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t350;
    *(uint8_t*)0x7fff001fed5e = t351;
    *(uint8_t*)0x7fff001fed5d = t352;
    *(uint8_t*)0x7fff001fed5c = t353;
    *(uint8_t*)0x7fff001fed5b = t354;
    *(uint8_t*)0x7fff001fed5a = t355;
    *(uint8_t*)0x7fff001fed59 = t356;
    *(uint64_t*)0x7fff001fed58 = v4483;

    // 0x142bb9842: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t357;
    *(uint8_t*)0x7fff001fed56 = t358;
    *(uint8_t*)0x7fff001fed55 = t359;
    *(uint8_t*)0x7fff001fed54 = t360;
    *(uint8_t*)0x7fff001fed53 = t361;
    *(uint8_t*)0x7fff001fed52 = t362;
    *(uint8_t*)0x7fff001fed51 = t363;
    *(uint64_t*)0x7fff001fed50 = v4498;

    // 0x142bb9868: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4521;

    // 0x142bb9933: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4753;

    // 0x142bb994e: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4515;

    // 0x142bb9983: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x34aa0bfe3d9e0bf0;

    // 0x142bb99b8: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4918;

    // 0x142bb99c9: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0xab;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0xfd;
    *(uint8_t*)0x7fff001fed73 = 0x1c;
    *(uint8_t*)0x7fff001fed72 = 0xa4;
    *(uint8_t*)0x7fff001fed71 = 0xd7;
    *(uint64_t*)0x7fff001fed70 = v4947;

    // 0x142bb9aa7: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5209;

    // 0x142bb9af4: cmp rbx, rcx
    *(bytes<0>*)<sym> = t364;

    // 0x142bb9b23: movzx ecx, dl
    *(bytes<0>*)<sym> = t365;
    *(bytes<0>*)<sym> = t366;

    // 0x142bb9b26: and esi, ecx
    *(bytes<0>*)<sym> = t367;

    // 0x142bb9b2b: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t368;
    *(uint8_t*)0x7fff001fee26 = t369;
    *(uint8_t*)0x7fff001fee25 = t370;
    *(uint8_t*)0x7fff001fee24 = t371;
    *(uint8_t*)0x7fff001fee23 = t372;
    *(uint8_t*)0x7fff001fee22 = t373;
    *(uint8_t*)0x7fff001fee21 = t374;
    *(uint64_t*)0x7fff001fee20 = v5366;

    // 0x142bb9b39: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t375;
    *(uint8_t*)0x7fff001fed8e = t376;
    *(uint8_t*)0x7fff001fed8d = t377;
    *(uint8_t*)0x7fff001fed8c = t378;
    *(uint8_t*)0x7fff001fed8b = t379;
    *(uint8_t*)0x7fff001fed8a = t380;
    *(uint8_t*)0x7fff001fed89 = t381;
    *(uint64_t*)0x7fff001fed88 = v5397;

    // 0x142bb9c63: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5739;

    // 0x142bb9ca4: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t382;
    *(uint8_t*)0x7fff001fede6 = t383;
    *(uint8_t*)0x7fff001fede5 = t384;
    *(uint8_t*)0x7fff001fede4 = t385;
    *(uint8_t*)0x7fff001fede3 = t386;
    *(uint8_t*)0x7fff001fede2 = t387;
    *(uint8_t*)0x7fff001fede1 = t388;
    *(uint64_t*)0x7fff001fede0 = v5828;

    // 0x142bb9ce2: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t389;
    *(uint8_t*)0x7fff001feda6 = t390;
    *(uint8_t*)0x7fff001feda5 = t391;
    *(uint8_t*)0x7fff001feda4 = t392;
    *(uint8_t*)0x7fff001feda3 = t393;
    *(uint8_t*)0x7fff001feda2 = t394;
    *(uint8_t*)0x7fff001feda1 = t395;
    *(uint64_t*)0x7fff001feda0 = v5920;

    // 0x142bb9cef: mov eax, r14d
    *(bytes<0>*)<sym> = t396;

    // 0x142bb9cf2: and eax, r11d
    *(bytes<0>*)<sym> = t397;

    // 0x142bb9cf5: add eax, eax
    *(bytes<0>*)<sym> = t398;

    // 0x142bb9cf7: lea esi, [r14 + r11]
    *(bytes<0>*)<sym> = t399;

    // 0x142bb9d00: and esi, ecx
    *(bytes<0>*)<sym> = t400;

    // 0x142bb9d02: neg eax
    *(bytes<0>*)<sym> = t401;

    // 0x142bb9d04: lea edx, [r14 + rax]
    *(bytes<0>*)<sym> = t402;

    // 0x142bb9d08: add edx, 0x3b5d38
    *(bytes<0>*)<sym> = t403;

    // 0x142bb9d0e: and edx, ecx
    *(bytes<0>*)<sym> = t404;

    // 0x142bb9d24: and ecx, 0x2c6d98
    *(bytes<0>*)<sym> = t405;

    // 0x142bb9d2d: cmp esi, r11d
    *(bytes<0>*)<sym> = t406;

    // 0x142bb9d36: cmp edx, esi
    *(bytes<0>*)<sym> = t407;

    // 0x142bb9d3b: add edi, r15d
    *(bytes<0>*)<sym> = t408;

    // 0x142bb9d44: lea esi, [rdi + r11]
    *(bytes<0>*)<sym> = t409;

    // 0x142bb9d4b: and r12d, r8d
    *(bytes<0>*)<sym> = t410;

    // 0x142bb9d4e: sub esi, ecx
    *(bytes<0>*)<sym> = t411;

    // 0x142bb9d50: sub esi, ebx
    *(bytes<0>*)<sym> = t412;

    // 0x142bb9d52: and r8d, esi
    *(bytes<0>*)<sym> = t413;

    // 0x142bb9d67: and r14d, 0x1c4be
    *(bytes<0>*)<sym> = t414;

    // 0x142bb9d70: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t415;

    // 0x142bb9d79: and eax, r15d
    *(bytes<0>*)<sym> = t416;

    // 0x142bb9d7e: cmp r12d, r11d
    *(bytes<0>*)<sym> = t417;

    // 0x142bb9d85: or edi, eax
    *(bytes<0>*)<sym> = t418;

    // 0x142bb9d89: cmp r8d, r12d
    *(bytes<0>*)<sym> = t419;

    // 0x142bb9d9e: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6223;

    // 0x142bb9dbd: mov qword ptr [r11 + r15], r8
    *(uint8_t*)0x7fff001ff00f = 0xaf;
    *(uint8_t*)0x7fff001ff00e = 0x80;
    *(uint8_t*)0x7fff001ff00d = 0x68;
    *(uint8_t*)0x7fff001ff00c = 0x9b;
    *(uint8_t*)0x7fff001ff00b = 0x3e;
    *(uint8_t*)0x7fff001ff00a = 0xaf;
    *(uint8_t*)0x7fff001ff009 = 0xcd;
    *(uint64_t*)0x7fff001ff008 = v6242;

    // 0x142bb9dc1: or ecx, ebx
    *(bytes<0>*)<sym> = t420;

    // 0x142bb9dc3: neg ecx
    *(bytes<0>*)<sym> = t421;

    // 0x142bb9dc8: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t422;

    // 0x142bb9dd2: and r11d, ebx
    *(bytes<0>*)<sym> = t423;

    // 0x142bb9dd5: or r11d, eax
    *(bytes<0>*)<sym> = t424;

    // 0x142bb9dd8: or r11d, r14d
    *(bytes<0>*)<sym> = t425;

    // 0x142bb9ddb: add edi, esi
    *(bytes<0>*)<sym> = t426;

    // 0x142bb9ddd: sub edi, r11d
    *(bytes<0>*)<sym> = t427;

    // 0x142bb9ded: add edi, 0x2e25f
    *(bytes<0>*)<sym> = t428;

    // 0x142bb9e85: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5810;

    // 0x142bb9ea1: mov qword ptr [r13], r9
    *(uint8_t*)0x7fff001fee47 = t429;
    *(uint8_t*)0x7fff001fee46 = t430;
    *(uint8_t*)0x7fff001fee45 = t431;
    *(uint8_t*)0x7fff001fee44 = t432;
    *(uint8_t*)0x7fff001fee43 = t433;
    *(uint8_t*)0x7fff001fee42 = t434;
    *(uint8_t*)0x7fff001fee41 = t435;
    *(uint64_t*)0x7fff001fee40 = v5928;

    // 0x142bb9ea5: mov qword ptr [r13 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t436;
    *(uint8_t*)0x7fff001fee4e = t437;
    *(uint8_t*)0x7fff001fee4d = t438;
    *(uint8_t*)0x7fff001fee4c = t439;
    *(uint8_t*)0x7fff001fee4b = t440;
    *(uint8_t*)0x7fff001fee4a = t441;
    *(uint8_t*)0x7fff001fee49 = t442;
    *(uint64_t*)0x7fff001fee48 = v6578;

    // 0x142bb9ec3: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t443;
    *(uint8_t*)0x7fff001fee0e = t444;
    *(uint8_t*)0x7fff001fee0d = t445;
    *(uint8_t*)0x7fff001fee0c = t446;
    *(uint8_t*)0x7fff001fee0b = t447;
    *(uint8_t*)0x7fff001fee0a = t448;
    *(uint8_t*)0x7fff001fee09 = t449;
    *(uint64_t*)0x7fff001fee08 = v6625;

    // 0x142bb9ef5: mov qword ptr [r13 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t450;
    *(uint8_t*)0x7fff001fee76 = t451;
    *(uint8_t*)0x7fff001fee75 = t452;
    *(uint8_t*)0x7fff001fee74 = t453;
    *(uint8_t*)0x7fff001fee73 = t454;
    *(uint8_t*)0x7fff001fee72 = t455;
    *(uint8_t*)0x7fff001fee71 = t456;
    *(uint64_t*)0x7fff001fee70 = v6696;

    // 0x142bb9f1c: mov qword ptr [r13 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t457;
    *(uint8_t*)0x7fff001feece = t458;
    *(uint8_t*)0x7fff001feecd = t459;
    *(uint8_t*)0x7fff001feecc = t460;
    *(uint8_t*)0x7fff001feecb = t461;
    *(uint8_t*)0x7fff001feeca = t462;
    *(uint8_t*)0x7fff001feec9 = t463;
    *(uint64_t*)0x7fff001feec8 = v6731;

    // 0x142bb9f7a: mov qword ptr [r13 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = t464;
    *(uint8_t*)0x7fff001feeee = t465;
    *(uint8_t*)0x7fff001feeed = t466;
    *(uint8_t*)0x7fff001feeec = t467;
    *(uint8_t*)0x7fff001feeeb = t468;
    *(uint8_t*)0x7fff001feeea = t469;
    *(uint8_t*)0x7fff001feee9 = t470;
    *(uint64_t*)0x7fff001feee8 = v6814;

    // 0x142bb9fb7: or r12d, eax
    *(bytes<0>*)<sym> = t471;

    // 0x142bb9fba: cmp rbx, r15
    *(bytes<0>*)<sym> = t472;

    // 0x142bb9fbd: adc r10d, eax
    *(bytes<0>*)<sym> = t473;

    // 0x142bb9fc3: cmp rbx, r11
    *(bytes<0>*)<sym> = v6869;

    // 0x142bb9fc6: sbb r10d, r12d
    *(bytes<0>*)<sym> = t474;

    // 0x142bb9fe1: mov qword ptr [r13 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t475;
    *(uint8_t*)0x7fff001fef2e = t476;
    *(uint8_t*)0x7fff001fef2d = t477;
    *(uint8_t*)0x7fff001fef2c = t478;
    *(uint8_t*)0x7fff001fef2b = t479;
    *(uint8_t*)0x7fff001fef2a = t480;
    *(uint8_t*)0x7fff001fef29 = t481;
    *(uint64_t*)0x7fff001fef28 = v6969;

    // 0x142bba04a: mov qword ptr [r13 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t482;
    *(uint8_t*)0x7fff001fef36 = t483;
    *(uint8_t*)0x7fff001fef35 = t484;
    *(uint8_t*)0x7fff001fef34 = t485;
    *(uint8_t*)0x7fff001fef33 = t486;
    *(uint8_t*)0x7fff001fef32 = t487;
    *(uint8_t*)0x7fff001fef31 = t488;
    *(uint64_t*)0x7fff001fef30 = v7089;

    // 0x142bba074: mov qword ptr [r13 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t489;
    *(uint8_t*)0x7fff001fef46 = t490;
    *(uint8_t*)0x7fff001fef45 = t491;
    *(uint8_t*)0x7fff001fef44 = t492;
    *(uint8_t*)0x7fff001fef43 = t493;
    *(uint8_t*)0x7fff001fef42 = t494;
    *(uint8_t*)0x7fff001fef41 = t495;
    *(uint64_t*)0x7fff001fef40 = v7124;

    // 0x142bba0e5: mov qword ptr [r13 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t496;
    *(uint8_t*)0x7fff001fef66 = t497;
    *(uint8_t*)0x7fff001fef65 = t498;
    *(uint8_t*)0x7fff001fef64 = t499;
    *(uint8_t*)0x7fff001fef63 = t500;
    *(uint8_t*)0x7fff001fef62 = t501;
    *(uint8_t*)0x7fff001fef61 = t502;
    *(uint64_t*)0x7fff001fef60 = v7211;

    // 0x142bba106: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t503;
    *(uint8_t*)0x7fff001fef96 = t504;
    *(uint8_t*)0x7fff001fef95 = t505;
    *(uint8_t*)0x7fff001fef94 = t506;
    *(uint8_t*)0x7fff001fef93 = t507;
    *(uint8_t*)0x7fff001fef92 = t508;
    *(uint8_t*)0x7fff001fef91 = t509;
    *(uint64_t*)0x7fff001fef90 = v7247;

    // 0x142bba121: mov qword ptr [r13 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t510;
    *(uint8_t*)0x7fff001fefb6 = t511;
    *(uint8_t*)0x7fff001fefb5 = t512;
    *(uint8_t*)0x7fff001fefb4 = t513;
    *(uint8_t*)0x7fff001fefb3 = t514;
    *(uint8_t*)0x7fff001fefb2 = t515;
    *(uint8_t*)0x7fff001fefb1 = t516;
    *(uint64_t*)0x7fff001fefb0 = v7290;

    // 0x142bba199: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t517;
    *(uint8_t*)0x7fff001fefde = t518;
    *(uint8_t*)0x7fff001fefdd = t519;
    *(uint8_t*)0x7fff001fefdc = t520;
    *(uint8_t*)0x7fff001fefdb = t521;
    *(uint8_t*)0x7fff001fefda = t522;
    *(uint8_t*)0x7fff001fefd9 = t523;
    *(uint64_t*)0x7fff001fefd8 = v7417;

    // 0x140472de4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x2d;
    *(uint64_t*)0x7fff001fee38 = 0x140472de9;

    // 0x140472df1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x2d;
    *(uint64_t*)0x7fff001feff8 = 0x140472df5;

    // 0xaf80689b3eafcd1d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t524;
    *(uint8_t*)0xaf80689b3eafcd1d = t524;

    // 0xaf80689b3eafcd1f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t525;
    *(uint8_t*)0xaf80689b3eafcd1d = t525;

    // 0xaf80689b3eafcd21: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t526;
    *(uint8_t*)0xaf80689b3eafcd1d = t526;

    // 0xaf80689b3eafcd23: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t527;
    *(uint8_t*)0xaf80689b3eafcd1d = t527;

    // 0xaf80689b3eafcd25: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t528;
    *(uint8_t*)0xaf80689b3eafcd1d = t528;

    // 0xaf80689b3eafcd27: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t529;
    *(uint8_t*)0xaf80689b3eafcd1d = t529;

    // 0xaf80689b3eafcd29: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t530;
    *(uint8_t*)0xaf80689b3eafcd1d = t530;

    // 0xaf80689b3eafcd2b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t531;
    *(uint8_t*)0xaf80689b3eafcd1d = t531;

    // 0xaf80689b3eafcd2d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t532;
    *(uint8_t*)0xaf80689b3eafcd1d = t532;

    // 0xaf80689b3eafcd2f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t533;
    *(uint8_t*)0xaf80689b3eafcd1d = t533;

    // 0xaf80689b3eafcd31: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t534;
    *(uint8_t*)0xaf80689b3eafcd1d = t534;

    // 0xaf80689b3eafcd33: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t535;
    *(uint8_t*)0xaf80689b3eafcd1d = t535;

    // 0xaf80689b3eafcd35: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t536;
    *(uint8_t*)0xaf80689b3eafcd1d = t536;

    // 0xaf80689b3eafcd37: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t537;
    *(uint8_t*)0xaf80689b3eafcd1d = t537;

    // 0xaf80689b3eafcd39: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t538;
    *(uint8_t*)0xaf80689b3eafcd1d = t538;

    // 0xaf80689b3eafcd3b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t539;
    *(uint8_t*)0xaf80689b3eafcd1d = t539;

    // 0xaf80689b3eafcd3d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t540;
    *(uint8_t*)0xaf80689b3eafcd1d = t540;

    // 0xaf80689b3eafcd3f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t541;
    *(uint8_t*)0xaf80689b3eafcd1d = t541;

    // 0xaf80689b3eafcd41: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t542;
    *(uint8_t*)0xaf80689b3eafcd1d = t542;

    // 0xaf80689b3eafcd43: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t543;
    *(uint8_t*)0xaf80689b3eafcd1d = t543;

    // 0xaf80689b3eafcd45: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t544;
    *(uint8_t*)0xaf80689b3eafcd1d = t544;

    // 0xaf80689b3eafcd47: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t545;
    *(uint8_t*)0xaf80689b3eafcd1d = t545;

    // 0xaf80689b3eafcd49: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t546;
    *(uint8_t*)0xaf80689b3eafcd1d = t546;

    // 0xaf80689b3eafcd4b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t547;
    *(uint8_t*)0xaf80689b3eafcd1d = t547;

    // 0xaf80689b3eafcd4d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t548;
    *(uint8_t*)0xaf80689b3eafcd1d = t548;

    // 0xaf80689b3eafcd4f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t549;
    *(uint8_t*)0xaf80689b3eafcd1d = t549;

    // 0xaf80689b3eafcd51: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t550;
    *(uint8_t*)0xaf80689b3eafcd1d = t550;

    // 0xaf80689b3eafcd53: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t551;
    *(uint8_t*)0xaf80689b3eafcd1d = t551;

    // 0xaf80689b3eafcd55: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t552;
    *(uint8_t*)0xaf80689b3eafcd1d = t552;

    // 0xaf80689b3eafcd57: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t553;
    *(uint8_t*)0xaf80689b3eafcd1d = t553;

    // 0xaf80689b3eafcd59: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t554;
    *(uint8_t*)0xaf80689b3eafcd1d = t554;

    // 0xaf80689b3eafcd5b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t555;
    *(uint8_t*)0xaf80689b3eafcd1d = t555;

    // 0xaf80689b3eafcd5d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t556;
    *(uint8_t*)0xaf80689b3eafcd1d = t556;

    // 0xaf80689b3eafcd5f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t557;
    *(uint8_t*)0xaf80689b3eafcd1d = t557;

    // 0xaf80689b3eafcd61: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t558;
    *(uint8_t*)0xaf80689b3eafcd1d = t558;

    // 0xaf80689b3eafcd63: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t559;
    *(uint8_t*)0xaf80689b3eafcd1d = t559;

    // 0xaf80689b3eafcd65: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t560;
    *(uint8_t*)0xaf80689b3eafcd1d = t560;

    // 0xaf80689b3eafcd67: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t561;
    *(uint8_t*)0xaf80689b3eafcd1d = t561;

    // 0xaf80689b3eafcd69: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t562;
    *(uint8_t*)0xaf80689b3eafcd1d = t562;

    // 0xaf80689b3eafcd6b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t563;
    *(uint8_t*)0xaf80689b3eafcd1d = t563;

    // 0xaf80689b3eafcd6d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t564;
    *(uint8_t*)0xaf80689b3eafcd1d = t564;

    // 0xaf80689b3eafcd6f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t565;
    *(uint8_t*)0xaf80689b3eafcd1d = t565;

    // 0xaf80689b3eafcd71: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t566;
    *(uint8_t*)0xaf80689b3eafcd1d = t566;
```
