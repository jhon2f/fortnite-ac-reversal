# Devirtualized pseudocode — chain driver_140402f4f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140402f4f` |
| seed | `0x2842f0f95edb0803` |
| insns_emulated | `4000` |
| expected_insns | `2002` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd254e8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1864 |
| raw mem_writes | 5761 |
| stmts after lifting | 3907 |
| constant-only writes before fold | 2268 |
| constant-only writes after fold  | 2268 |
| byte-stores coalesced | 206 |
| stmts killed by DCE | 1499 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.59 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd254ea
```

## CSE common sub-expressions

```
    t1 = (v2904 & v2902)
    t2 = (v2922 >> 0x1a)
    t3 = (v2924 & v2902)
    t4 = (v2809 >> 0x34)
    t5 = (v3089 & v3179)
    t6 = (v3197 >> 0x24)
    t7 = (v3059 >> 0x23)
    t8 = zext<?>(v3300)
    t9 = (v3091 & v3179)
   t10 = (v3332 << 0x24)
   t11 = (v3340 | v3317)
   t12 = (v4219 ^ v4217)
   t13 = (v4223 * v4217)
   t14 = (v4234 >> 0x3c)
   t15 = (v4243 >> 0x20)
   t16 = (v4245 >> (zext<64>(extract<7:0>(v4236)) & 0x3f))
   t17 = (v4252 ^ v4230)
   t18 = (v4267 * v4217)
   t19 = (v4280 ^ v4278)
   t20 = (v4284 * v4278)
   t21 = (v4295 >> 0x3c)
   t22 = (v4304 >> 0x20)
   t23 = (v4306 >> (zext<64>(extract<7:0>(v4297)) & 0x3f))
   t24 = (v4313 ^ v4291)
   t25 = (v4320 * v4278)
   t26 = (v4274 ^ v4327)
   t27 = (v4338 ^ v4331)
   t28 = (v4221 ^ v4347)
   t29 = (v4349 * v4347)
   t30 = (v4360 >> 0x3c)
   t31 = (v4369 >> 0x20)
   t32 = (v4371 >> (zext<64>(extract<7:0>(v4362)) & 0x3f))
   t33 = (v4378 ^ v4356)
   t34 = (v4385 * v4347)
   t35 = (v4392 ^ v4327)
   t36 = (v4405 ^ v4403)
   t37 = (v4420 * v4403)
   t38 = (v4431 >> 0x3c)
   t39 = (v4440 >> 0x20)
   t40 = (v4442 >> (zext<64>(extract<7:0>(v4433)) & 0x3f))
   t41 = (v4456 ^ v4396)
   t42 = (v4458 | v4340)
   t43 = (v4449 ^ v4427)
   t44 = (v4472 * v4403)
   t45 = (v4479 ^ v4327)
   t46 = (v4490 ^ v4483)
   t47 = (v4492 | v4465)
   t48 = concat(0x0, ((v4553 == 1) ? 0x1 : 0x0))
   t49 = (v4559 ^ v4557)
   t50 = (v4561 * v4557)
   t51 = (v4572 >> 0x3c)
   t52 = (v4581 >> 0x20)
   t53 = (v4583 >> (zext<64>(extract<7:0>(v4574)) & 0x3f))
   t54 = (v4590 ^ v4568)
   t55 = (v4615 * v4557)
   t56 = (v4622 ^ v4327)
   t57 = (v4633 - v4512)
   t58 = (v4717 + v4656)
   t59 = (v5012 - v5318)
   t60 = (v5366 - v5373)
   t61 = (v5383 + v5375)
   t62 = (v5431 - v5429)
   t63 = (v5486 + v5429)
   t64 = (v5511 - v5518)
   t65 = (v5528 + v5520)
   t66 = (v5643 + v4626)
   t67 = zext<?>(v7581)
   t68 = zext<?>(v7584)
   t69 = zext<?>(v7592)
   t70 = zext<?>(v7595)
   t71 = (v7603 >> 0x1f)
   t72 = zext<?>(v7623)
   t73 = zext<?>(v7626)
   t74 = zext<?>(v7642)
   t75 = (v7643 << 0x1f)
   t76 = (v7596 | v7653)
   t77 = zext<?>(v7667)
   t78 = (v7675 >> 0x3e)
   t79 = concat(extract<63:8>(v7677), (extract<7:0>(v7677) + zext<?>(v7686)))
   t80 = zext<?>(v7701)
   t81 = (v7702 << 0x3e)
   t82 = (v7660 & v7711)
   t83 = (v7713 | v7704)
   t84 = concat(extract<63:8>(v7704), 0x0)
   t85 = (v7747 - v7720)
   t86 = (v8528 & v8526)
   t87 = (v8618 >> 0x23)
   t88 = (v8574 & v8526)
   t89 = (v8648 >> 0x24)
   t90 = zext<?>(v8665)
   t91 = (v8576 & v8526)
   t92 = (v8868 << 0x24)
   t93 = (v8870 | v8674)
   t94 = (v8877 - v8895)
   t95 = (v8911 + v8903)
   t96 = (v8956 ^ v8954)
   t97 = (v8958 * v8954)
   t98 = (v8969 >> 0x3c)
   t99 = (v8978 >> 0x20)
  t100 = (v8980 >> (zext<64>(extract<7:0>(v8971)) & 0x3f))
  t101 = (v8996 ^ v8994)
  t102 = (v9000 * v8994)
  t103 = (v9011 >> 0x3c)
  t104 = (v9020 >> 0x20)
  t105 = (v9022 >> (zext<64>(extract<7:0>(v9013)) & 0x3f))
  t106 = (v8987 ^ v8965)
  t107 = (v9036 * v8954)
  t108 = (v9029 ^ v9007)
  t109 = (v9047 * v8994)
  t110 = (v9043 ^ v9054)
  t111 = (v9065 + v9058)
  t112 = (v9077 ^ v9075)
  t113 = (v9079 * v9075)
  t114 = (v9090 >> 0x3c)
  t115 = (v9099 >> 0x20)
  t116 = (v9101 >> (zext<64>(extract<7:0>(v9092)) & 0x3f))
  t117 = (v9108 ^ v9086)
  t118 = (v9115 * v9075)
  t119 = (v9122 ^ v9054)
  t120 = (v9133 ^ v9126)
  t121 = (v9144 ^ v9142)
  t122 = (v9157 * v9142)
  t123 = (v9168 >> 0x3c)
  t124 = (v9177 >> 0x20)
  t125 = (v9179 >> (zext<64>(extract<7:0>(v9170)) & 0x3f))
  t126 = (v9186 ^ v9164)
  t127 = (v9193 * v9142)
  t128 = (v9200 ^ v9054)
  t129 = (v9211 ^ v9204)
  t130 = (v9213 | v9135)
  t131 = concat(0x0, ((v9232 == 1) ? 0x1 : 0x0))
  t132 = (v9238 ^ v9236)
  t133 = (v9240 * v9236)
  t134 = (v9251 >> 0x3c)
  t135 = (v9260 >> 0x20)
  t136 = (v9262 >> (zext<64>(extract<7:0>(v9253)) & 0x3f))
  t137 = (v9269 ^ v9247)
  t138 = (v9293 * v9236)
  t139 = (v9300 ^ v9054)
  t140 = concat(0x0, ((v9326 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v9442)
  t142 = (v9067 * v9443)
  t143 = (v9538 - v9523)
  t144 = (v9561 + v9523)
  t145 = (v9904 - v9896)
  t146 = (v9914 + v9906)
  t147 = -(v10051)
  t148 = (v10061 - v9928)
  t149 = (v10400 - v10084)
  t150 = (v10410 + v10402)
  t151 = (v10412 + v10382)
  t152 = (v10053 - v10084)
  t153 = (v10472 ^ v10468)
  t154 = (v10474 * v10468)
  t155 = (v10485 >> 0x3c)
  t156 = (v10494 >> 0x20)
  t157 = (v10496 >> (zext<64>(extract<7:0>(v10487)) & 0x3f))
  t158 = (v10510 + v10460)
  t159 = (v10503 ^ v10481)
  t160 = (v10520 * v10468)
  t161 = (v10533 ^ v10531)
  t162 = (v10535 * v10531)
  t163 = (v10546 >> 0x3c)
  t164 = (v10555 >> 0x20)
  t165 = (v10557 >> (zext<64>(extract<7:0>(v10548)) & 0x3f))
  t166 = (v10564 ^ v10542)
  t167 = (v10571 * v10531)
  t168 = (v10578 ^ v10527)
  t169 = (v10589 ^ v10582)
  t170 = (v10600 ^ v10598)
  t171 = (v10602 * v10598)
  t172 = (v10613 >> 0x3c)
  t173 = (v10622 >> 0x20)
  t174 = (v10624 >> (zext<64>(extract<7:0>(v10615)) & 0x3f))
  t175 = (v10631 ^ v10609)
  t176 = (v10638 * v10598)
  t177 = (v10645 ^ v10527)
  t178 = (v10656 ^ v10649)
  t179 = (v10658 | v10591)
  t180 = concat(extract<63:8>(v10591), ((v10698 == 1) ? 0x1 : 0x0))
  t181 = (v10704 ^ v10702)
  t182 = (v10706 * v10702)
  t183 = (v10717 >> 0x3c)
  t184 = (v10726 >> 0x20)
  t185 = (v10728 >> (zext<64>(extract<7:0>(v10719)) & 0x3f))
  t186 = (v10735 ^ v10713)
  t187 = (v10742 * v10702)
  t188 = concat(extract<63:8>(v10591), 0x0)
  t189 = (v10749 ^ v10527)
  t190 = concat(0x0, ((v10782 == 1) ? 0x1 : 0x0))
  t191 = (v10470 ^ v10788)
  t192 = (v10790 * v10788)
  t193 = (v10801 >> 0x3c)
  t194 = (v10810 >> 0x20)
  t195 = (v10812 >> (zext<64>(extract<7:0>(v10803)) & 0x3f))
  t196 = (v10819 ^ v10797)
  t197 = (v10826 * v10788)
  t198 = (v10833 ^ v10527)
  t199 = (v10855 - v9928)
  t200 = (v10857 - v10084)
  t201 = (v10889 + v10881)
  t202 = (v9928 + v8697)
  t203 = (v10908 + v10084)
  t204 = (v10940 + v10932)
  t205 = (v10999 * v10995)
  t206 = (v11005 * v10995)
  t207 = (v11001 + v10993)
  t208 = (v11021 - v11011)
  t209 = (v11013 + v11082)
  t210 = (v11023 + v11107)
  t211 = (v11109 - v11082)
  t212 = (v11007 - v11082)
  t213 = (v11180 - v11178)
  t214 = (v11198 - v11178)
  t215 = (v11205 - v11190)
  t216 = (v11221 + v11213)
  t217 = (v11178 + v11235)
  t218 = -(v11235)
  t219 = concat(extract<63:8>(v11213), 0x1)
  t220 = concat(extract<63:8>(v11243), 0x1)
  t221 = concat(extract<63:8>(v11190), 0x0)
  t222 = concat(extract<63:8>(v11243), 0x0)
  t223 = (v11418 - v11420)
  t224 = (v11430 + v11420)
  t225 = zext<?>(v11488)
  t226 = zext<?>(v11496)
  t227 = zext<?>(v11542)
  t228 = (v11559 >> 0x1f)
  t229 = zext<?>(v11586)
  t230 = zext<?>(v11589)
  t231 = concat(0x0, (((~(v11606) & ~(v11610)) == 1) ? 0x1 : 0x0))
  t232 = concat(0x0, (((~(v11623) & ~(v11627)) == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v11631)
  t234 = zext<?>(v11642)
  t235 = zext<?>(v11650)
  t236 = zext<?>(v11659)
  t237 = zext<?>(v11668)
  t238 = (v11660 << 0x1f)
  t239 = (v11486 >> 0x3e)
  t240 = concat(0x0, extract<7:0>(v11697))
  t241 = concat(0x0, (((~(v11715) & ~(v11719)) == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v11723)
  t243 = concat(extract<63:8>(v11724), ((v11737 == 1) ? 0x1 : 0x0))
  t244 = concat(0x0, ((((~(v11606) & ~(v11610)) == 1) ? 0x1 : 0x0) & ((v11737 == 1) ? 0x1 : 0x0)))
  t245 = concat(0x0, (((((~(v11606) & ~(v11610)) == 1) ? 0x1 : 0x0) & ((v11737 == 1) ? 0x1 : 0x0)) | (((~(v11715) & ~(v11719)) == 1) ? 0x1 : 0x0)))
  t246 = concat(0x0, (((~(v11757) & ~(v11761)) == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v11799)
  t248 = zext<?>(v11808)
  t249 = concat(0x7fff001ff0, ((v11822 == 1) ? 0x1 : 0x0))
  t250 = concat(0x0, (extract<7:0>(v11697) + (((((~(v11606) & ~(v11610)) == 1) ? 0x1 : 0x0) & ((v11737 == 1) ? 0x1 : 0x0)) | (((~(v11715) & ~(v11719)) == 1) ? 0x1 : 0x0))))
  t251 = concat(0x0, ((((~(v11623) & ~(v11627)) == 1) ? 0x1 : 0x0) & ((v11822 == 1) ? 0x1 : 0x0)))
  t252 = concat(0x0, (((((~(v11623) & ~(v11627)) == 1) ? 0x1 : 0x0) & ((v11822 == 1) ? 0x1 : 0x0)) | (((~(v11757) & ~(v11761)) == 1) ? 0x1 : 0x0)))
  t253 = concat(0x0, ((((((~(v11623) & ~(v11627)) == 1) ? 0x1 : 0x0) & ((v11822 == 1) ? 0x1 : 0x0)) | (((~(v11757) & ~(v11761)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11697)))
  t254 = concat(0x0, ((extract<7:0>(v11697) + (((((~(v11606) & ~(v11610)) == 1) ? 0x1 : 0x0) & ((v11737 == 1) ? 0x1 : 0x0)) | (((~(v11715) & ~(v11719)) == 1) ? 0x1 : 0x0))) - ((((((~(v11623) & ~(v11627)) == 1) ? 0x1 : 0x0) & ((v11822 == 1) ? 0x1 : 0x0)) | (((~(v11757) & ~(v11761)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11697))))
  t255 = (v11683 & v11872)
  t256 = zext<?>(v11882)
  t257 = (v11883 << 0x3e)
  t258 = (v11874 | v11885)
  t259 = (v12040 - v11892)
  t260 = (v12073 * v12075)
  t261 = -(v12097)
  t262 = (v12147 - v12097)
  t263 = (v12097 + v12143)
  t264 = (v12149 - v12143)
  t265 = (v12143 + v12093)
  t266 = -(v12195)
  t267 = (v12247 - v12249)
  t268 = (v12259 + v12249)
  t269 = (v12282 - v12284)
  t270 = (v12294 + v12284)
  t271 = (v12317 - v12319)
  t272 = (v12329 + v12319)
  t273 = (v12562 * v12558)
  t274 = (v12568 * v12558)
  t275 = (v12564 + v12556)
  t276 = (v12582 - v12556)
  t277 = (v12602 + v12584)
  t278 = (v12611 - v12596)
  t279 = (v12627 + v12619)
  t280 = (v12574 + v12596)
  t281 = (v12570 - v12596)
  t282 = (v12750 + v12748)
  t283 = (v12752 - v12718)
  t284 = (v12778 + v12776)
  t285 = (v12920 * v12922)
  t286 = (v12928 * v12922)
  t287 = (v12934 + v12930)
  t288 = (v12930 - v12944)
  t289 = (v12956 + v12948)
  t290 = (v12948 - v12966)
  t291 = (v12978 + v12970)
  t292 = (v13000 + v12992)
  t293 = (v13022 + v13014)
  t294 = (v12924 + v12748)
  t295 = (v13036 + v12944)
  t296 = (v13044 + v12966)
  t297 = (v13084 + v13076)
  t298 = (v13086 + v11928)
  t299 = (v13270 * v13268)
  t300 = (v13276 >> 0x20)
  t301 = (v13285 >> 0x3c)
  t302 = (v13278 >> (zext<64>(extract<7:0>(v13287)) & 0x3f))
  t303 = (v13294 ^ v13272)
  t304 = (v13303 * v13268)
  t305 = (v13310 ^ v13264)
  t306 = (v13266 << 0x30)
  t307 = (v13321 | v13160)
  t308 = (v13335 * v13314)
  t309 = -(v13337)
  t310 = (v13353 * v13314)
  t311 = (v13359 ^ v13264)
  t312 = (v13361 ^ v13355)
  t313 = (v13375 * v13314)
  t314 = (v13381 - v13377)
  t315 = extract<63:56>(v2048)
  t316 = extract<55:48>(v2048)
  t317 = extract<47:40>(v2048)
  t318 = extract<39:32>(v2048)
  t319 = extract<31:24>(v2048)
  t320 = extract<23:16>(v2048)
  t321 = extract<15:8>(v2048)
  t322 = extract<63:56>(v2050)
  t323 = extract<55:48>(v2050)
  t324 = extract<47:40>(v2050)
  t325 = extract<39:32>(v2050)
  t326 = extract<31:24>(v2050)
  t327 = extract<23:16>(v2050)
  t328 = extract<15:8>(v2050)
  t329 = extract<63:56>(v2054)
  t330 = extract<55:48>(v2054)
  t331 = extract<47:40>(v2054)
  t332 = extract<39:32>(v2054)
  t333 = extract<31:24>(v2054)
  t334 = extract<23:16>(v2054)
  t335 = extract<15:8>(v2054)
  t336 = extract<63:56>(v2058)
  t337 = extract<55:48>(v2058)
  t338 = extract<47:40>(v2058)
  t339 = extract<39:32>(v2058)
  t340 = extract<31:24>(v2058)
  t341 = extract<23:16>(v2058)
  t342 = extract<15:8>(v2058)
  t343 = extract<63:56>(v2056)
  t344 = extract<55:48>(v2056)
  t345 = extract<47:40>(v2056)
  t346 = extract<39:32>(v2056)
  t347 = extract<31:24>(v2056)
  t348 = extract<23:16>(v2056)
  t349 = extract<15:8>(v2056)
  t350 = extract<63:56>(v2051)
  t351 = extract<55:48>(v2051)
  t352 = extract<47:40>(v2051)
  t353 = extract<39:32>(v2051)
  t354 = extract<31:24>(v2051)
  t355 = extract<23:16>(v2051)
  t356 = extract<15:8>(v2051)
  t357 = extract<63:56>(v2053)
  t358 = extract<55:48>(v2053)
  t359 = extract<47:40>(v2053)
  t360 = extract<39:32>(v2053)
  t361 = extract<31:24>(v2053)
  t362 = extract<23:16>(v2053)
  t363 = extract<15:8>(v2053)
  t364 = extract<63:56>(v2055)
  t365 = extract<55:48>(v2055)
  t366 = extract<47:40>(v2055)
  t367 = extract<39:32>(v2055)
  t368 = extract<31:24>(v2055)
  t369 = extract<23:16>(v2055)
  t370 = extract<15:8>(v2055)
  t371 = extract<63:56>(v2057)
  t372 = extract<55:48>(v2057)
  t373 = extract<47:40>(v2057)
  t374 = extract<39:32>(v2057)
  t375 = extract<31:24>(v2057)
  t376 = extract<23:16>(v2057)
  t377 = extract<15:8>(v2057)
  t378 = extract<63:56>(v2403)
  t379 = extract<55:48>(v2403)
  t380 = extract<47:40>(v2403)
  t381 = extract<39:32>(v2403)
  t382 = extract<31:24>(v2403)
  t383 = extract<23:16>(v2403)
  t384 = extract<15:8>(v2403)
  t385 = extract<63:56>(v2059)
  t386 = extract<55:48>(v2059)
  t387 = extract<47:40>(v2059)
  t388 = extract<39:32>(v2059)
  t389 = extract<31:24>(v2059)
  t390 = extract<23:16>(v2059)
  t391 = extract<15:8>(v2059)
  t392 = extract<63:56>(v2049)
  t393 = extract<55:48>(v2049)
  t394 = extract<47:40>(v2049)
  t395 = extract<39:32>(v2049)
  t396 = extract<31:24>(v2049)
  t397 = extract<23:16>(v2049)
  t398 = extract<15:8>(v2049)
  t399 = (extract<31:0>(v3199) + zext<?>(v3294))
  t400 = extract<63:56>(v3347)
  t401 = extract<55:48>(v3347)
  t402 = extract<47:40>(v3347)
  t403 = extract<39:32>(v3347)
  t404 = extract<31:24>(v3347)
  t405 = extract<23:16>(v3347)
  t406 = extract<15:8>(v3347)
  t407 = extract<63:56>(v4282)
  t408 = extract<55:48>(v4282)
  t409 = extract<47:40>(v4282)
  t410 = extract<39:32>(v4282)
  t411 = extract<31:24>(v4282)
  t412 = extract<23:16>(v4282)
  t413 = extract<15:8>(v4282)
  t414 = extract<63:56>(v4999)
  t415 = extract<55:48>(v4999)
  t416 = extract<47:40>(v4999)
  t417 = extract<39:32>(v4999)
  t418 = extract<31:24>(v4999)
  t419 = extract<23:16>(v4999)
  t420 = extract<15:8>(v4999)
  t421 = extract<63:56>(v5027)
  t422 = extract<55:48>(v5027)
  t423 = extract<47:40>(v5027)
  t424 = extract<39:32>(v5027)
  t425 = extract<31:24>(v5027)
  t426 = extract<23:16>(v5027)
  t427 = extract<15:8>(v5027)
  t428 = extract<63:56>(v5040)
  t429 = extract<55:48>(v5040)
  t430 = extract<47:40>(v5040)
  t431 = extract<39:32>(v5040)
  t432 = extract<31:24>(v5040)
  t433 = extract<23:16>(v5040)
  t434 = extract<15:8>(v5040)
  t435 = extract<63:56>(v5070)
  t436 = extract<55:48>(v5070)
  t437 = extract<47:40>(v5070)
  t438 = extract<39:32>(v5070)
  t439 = extract<31:24>(v5070)
  t440 = extract<23:16>(v5070)
  t441 = extract<15:8>(v5070)
  t442 = extract<63:56>(v5332)
  t443 = extract<55:48>(v5332)
  t444 = extract<47:40>(v5332)
  t445 = extract<39:32>(v5332)
  t446 = extract<31:24>(v5332)
  t447 = extract<23:16>(v5332)
  t448 = extract<15:8>(v5332)
  t449 = extract<63:56>(v5397)
  t450 = extract<55:48>(v5397)
  t451 = extract<47:40>(v5397)
  t452 = extract<39:32>(v5397)
  t453 = extract<31:24>(v5397)
  t454 = extract<23:16>(v5397)
  t455 = extract<15:8>(v5397)
  t456 = extract<63:56>(v5490)
  t457 = extract<55:48>(v5490)
  t458 = extract<47:40>(v5490)
  t459 = extract<39:32>(v5490)
  t460 = extract<31:24>(v5490)
  t461 = extract<23:16>(v5490)
  t462 = extract<15:8>(v5490)
  t463 = extract<63:56>(v5542)
  t464 = extract<55:48>(v5542)
  t465 = extract<47:40>(v5542)
  t466 = extract<39:32>(v5542)
  t467 = extract<31:24>(v5542)
  t468 = extract<23:16>(v5542)
  t469 = extract<15:8>(v5542)
  t470 = extract<63:56>(v5858)
  t471 = extract<55:48>(v5858)
  t472 = extract<47:40>(v5858)
  t473 = extract<39:32>(v5858)
  t474 = extract<31:24>(v5858)
  t475 = extract<23:16>(v5858)
  t476 = extract<15:8>(v5858)
  t477 = extract<31:0>(v7577)
  t478 = (v7581 & 0x7fffffff)
  t479 = extract<31:0>((0x58 + v7577))
  t480 = (v7592 & 0x7fffffff)
  t481 = extract<63:56>(v7577)
  t482 = extract<55:48>(v7577)
  t483 = extract<47:40>(v7577)
  t484 = extract<39:32>(v7577)
  t485 = extract<31:24>(v7577)
  t486 = extract<23:16>(v7577)
  t487 = extract<15:8>(v7577)
  t488 = extract<31:0>(v7616)
  t489 = (v7623 & 0x7fffffff)
  t490 = (v7595 - v7584)
  t491 = (extract<31:0>(v7616) + zext<?>(v7636))
  t492 = (v7642 & 0x7fffffff)
  t493 = (v7667 - v7626)
  t494 = (extract<7:0>(v7677) + zext<?>(v7686))
  t495 = zext<?>(v7700)
  t496 = extract<63:56>(v7720)
  t497 = extract<55:48>(v7720)
  t498 = extract<47:40>(v7720)
  t499 = extract<39:32>(v7720)
  t500 = extract<31:24>(v7720)
  t501 = extract<23:16>(v7720)
  t502 = extract<15:8>(v7720)
  t503 = extract<63:56>(v8572)
  t504 = extract<55:48>(v8572)
  t505 = extract<47:40>(v8572)
  t506 = extract<39:32>(v8572)
  t507 = extract<31:24>(v8572)
  t508 = extract<23:16>(v8572)
  t509 = extract<15:8>(v8572)
  t510 = (v8641 - v8530)
  t511 = (extract<31:0>(v8650) + zext<?>(v8659))
  t512 = extract<63:56>(v8710)
  t513 = extract<55:48>(v8710)
  t514 = extract<47:40>(v8710)
  t515 = extract<39:32>(v8710)
  t516 = extract<31:24>(v8710)
  t517 = extract<23:16>(v8710)
  t518 = extract<15:8>(v8710)
  t519 = extract<63:56>(v8723)
  t520 = extract<55:48>(v8723)
  t521 = extract<47:40>(v8723)
  t522 = extract<39:32>(v8723)
  t523 = extract<31:24>(v8723)
  t524 = extract<23:16>(v8723)
  t525 = extract<15:8>(v8723)
  t526 = extract<63:56>(v8751)
  t527 = extract<55:48>(v8751)
  t528 = extract<47:40>(v8751)
  t529 = extract<39:32>(v8751)
  t530 = extract<31:24>(v8751)
  t531 = extract<23:16>(v8751)
  t532 = extract<15:8>(v8751)
  t533 = extract<63:56>(v8764)
  t534 = extract<55:48>(v8764)
  t535 = extract<47:40>(v8764)
  t536 = extract<39:32>(v8764)
  t537 = extract<31:24>(v8764)
  t538 = extract<23:16>(v8764)
  t539 = extract<15:8>(v8764)
  t540 = extract<63:56>(v8777)
  t541 = extract<55:48>(v8777)
  t542 = extract<47:40>(v8777)
  t543 = extract<39:32>(v8777)
  t544 = extract<31:24>(v8777)
  t545 = extract<23:16>(v8777)
  t546 = extract<15:8>(v8777)
  t547 = extract<63:56>(v8790)
  t548 = extract<55:48>(v8790)
  t549 = extract<47:40>(v8790)
  t550 = extract<39:32>(v8790)
  t551 = extract<31:24>(v8790)
  t552 = extract<23:16>(v8790)
  t553 = extract<15:8>(v8790)
  t554 = extract<63:56>(v8803)
  t555 = extract<55:48>(v8803)
  t556 = extract<47:40>(v8803)
  t557 = extract<39:32>(v8803)
  t558 = extract<31:24>(v8803)
  t559 = extract<23:16>(v8803)
  t560 = extract<15:8>(v8803)
  t561 = extract<63:56>(v8842)
  t562 = extract<55:48>(v8842)
  t563 = extract<47:40>(v8842)
  t564 = extract<39:32>(v8842)
  t565 = extract<31:24>(v8842)
  t566 = extract<23:16>(v8842)
  t567 = extract<15:8>(v8842)
  t568 = extract<31:24>(v8857)
  t569 = extract<23:16>(v8857)
  t570 = extract<15:8>(v8857)
  t571 = extract<31:0>(v8857)
  t572 = extract<63:56>(v8877)
  t573 = extract<55:48>(v8877)
  t574 = extract<47:40>(v8877)
  t575 = extract<39:32>(v8877)
  t576 = extract<31:24>(v8877)
  t577 = extract<23:16>(v8877)
  t578 = extract<15:8>(v8877)
  t579 = extract<63:56>(v8998)
  t580 = extract<55:48>(v8998)
  t581 = extract<47:40>(v8998)
  t582 = extract<39:32>(v8998)
  t583 = extract<31:24>(v8998)
  t584 = extract<23:16>(v8998)
  t585 = extract<15:8>(v8998)
  t586 = (v9304 - v9311)
  t587 = (extract<31:0>(v9398) & extract<31:0>(v9234))
  t588 = extract<63:56>(v9443)
  t589 = extract<55:48>(v9443)
  t590 = extract<47:40>(v9443)
  t591 = extract<39:32>(v9443)
  t592 = extract<31:24>(v9442)
  t593 = extract<23:16>(v9442)
  t594 = extract<15:8>(v9442)
  t595 = (v10760 - v10767)
  t596 = extract<63:56>(v10837)
  t597 = extract<55:48>(v10837)
  t598 = extract<47:40>(v10837)
  t599 = extract<39:32>(v10837)
  t600 = extract<31:24>(v10837)
  t601 = extract<23:16>(v10837)
  t602 = extract<15:8>(v10837)
  t603 = extract<63:56>(v10954)
  t604 = extract<55:48>(v10954)
  t605 = extract<47:40>(v10954)
  t606 = extract<39:32>(v10954)
  t607 = extract<31:24>(v10954)
  t608 = extract<23:16>(v10954)
  t609 = extract<15:8>(v10954)
  t610 = extract<63:56>(v11159)
  t611 = extract<55:48>(v11159)
  t612 = extract<47:40>(v11159)
  t613 = extract<39:32>(v11159)
  t614 = extract<31:24>(v11159)
  t615 = extract<23:16>(v11159)
  t616 = extract<15:8>(v11159)
  t617 = extract<63:56>(v11434)
  t618 = extract<55:48>(v11434)
  t619 = extract<47:40>(v11434)
  t620 = extract<39:32>(v11434)
  t621 = extract<31:24>(v11434)
  t622 = extract<23:16>(v11434)
  t623 = extract<15:8>(v11434)
  t624 = extract<31:0>(v11486)
  t625 = (v11496 & 0x7fffffff)
  t626 = extract<31:0>(v11561)
  t627 = -(v11542)
  t628 = (v11586 + extract<31:0>(v11612))
  t629 = (v11631 & 0x7fffffff)
  t630 = (v11631 - v11589)
  t631 = (v11650 - extract<31:0>(v11629))
  t632 = (0x7fffffff & v11659)
  t633 = -(v11642)
  t634 = (extract<31:0>(v11561) + extract<31:0>(v11612))
  t635 = (v11723 & 0x7fffffff)
  t636 = (v11668 - v11642)
  t637 = (v11589 + extract<31:0>(v11629))
  t638 = -(v11799)
  t639 = (v11808 & 0x7fffffff)
  t640 = ((extract<7:0>(v11697) + (((((~(v11606) & ~(v11610)) == 1) ? 0x1 : 0x0) & ((v11737 == 1) ? 0x1 : 0x0)) | (((~(v11715) & ~(v11719)) == 1) ? 0x1 : 0x0))) - ((((((~(v11623) & ~(v11627)) == 1) ? 0x1 : 0x0) & ((v11822 == 1) ? 0x1 : 0x0)) | (((~(v11757) & ~(v11761)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11697)))
  t641 = zext<?>(v11881)
  t642 = extract<63:56>(v11928)
  t643 = extract<55:48>(v11928)
  t644 = extract<47:40>(v11928)
  t645 = extract<39:32>(v11928)
  t646 = extract<31:24>(v11928)
  t647 = extract<23:16>(v11928)
  t648 = extract<15:8>(v11928)
  t649 = extract<63:56>(v11941)
  t650 = extract<55:48>(v11941)
  t651 = extract<47:40>(v11941)
  t652 = extract<39:32>(v11941)
  t653 = extract<31:24>(v11941)
  t654 = extract<23:16>(v11941)
  t655 = extract<15:8>(v11941)
  t656 = extract<63:56>(v11274)
  t657 = extract<55:48>(v11274)
  t658 = extract<47:40>(v11274)
  t659 = extract<39:32>(v11274)
  t660 = extract<31:24>(v11274)
  t661 = extract<23:16>(v11274)
  t662 = extract<15:8>(v11274)
  t663 = extract<63:56>(v11523)
  t664 = extract<55:48>(v11523)
  t665 = extract<47:40>(v11523)
  t666 = extract<39:32>(v11523)
  t667 = extract<31:24>(v11523)
  t668 = extract<23:16>(v11523)
  t669 = extract<15:8>(v11523)
  t670 = extract<63:56>(v11989)
  t671 = extract<55:48>(v11989)
  t672 = extract<47:40>(v11989)
  t673 = extract<39:32>(v11989)
  t674 = extract<31:24>(v11989)
  t675 = extract<23:16>(v11989)
  t676 = extract<15:8>(v11989)
  t677 = extract<63:56>(v12054)
  t678 = extract<55:48>(v12054)
  t679 = extract<47:40>(v12054)
  t680 = extract<39:32>(v12054)
  t681 = extract<31:24>(v12054)
  t682 = extract<23:16>(v12054)
  t683 = extract<15:8>(v12054)
  t684 = extract<63:56>(v12217)
  t685 = extract<55:48>(v12217)
  t686 = extract<47:40>(v12217)
  t687 = extract<39:32>(v12217)
  t688 = extract<31:24>(v12217)
  t689 = extract<23:16>(v12217)
  t690 = extract<15:8>(v12217)
  t691 = extract<63:56>(v12129)
  t692 = extract<55:48>(v12129)
  t693 = extract<47:40>(v12129)
  t694 = extract<39:32>(v12129)
  t695 = extract<31:24>(v12129)
  t696 = extract<23:16>(v12129)
  t697 = extract<15:8>(v12129)
  t698 = extract<63:56>(v12263)
  t699 = extract<55:48>(v12263)
  t700 = extract<47:40>(v12263)
  t701 = extract<39:32>(v12263)
  t702 = extract<31:24>(v12263)
  t703 = extract<23:16>(v12263)
  t704 = extract<15:8>(v12263)
  t705 = extract<63:56>(v12298)
  t706 = extract<55:48>(v12298)
  t707 = extract<47:40>(v12298)
  t708 = extract<39:32>(v12298)
  t709 = extract<31:24>(v12298)
  t710 = extract<23:16>(v12298)
  t711 = extract<15:8>(v12298)
  t712 = extract<63:56>(v12333)
  t713 = extract<55:48>(v12333)
  t714 = extract<47:40>(v12333)
  t715 = extract<39:32>(v12333)
  t716 = extract<31:24>(v12333)
  t717 = extract<23:16>(v12333)
  t718 = extract<15:8>(v12333)
  t719 = extract<63:56>(v12677)
  t720 = extract<55:48>(v12677)
  t721 = extract<47:40>(v12677)
  t722 = extract<39:32>(v12677)
  t723 = extract<31:24>(v12677)
  t724 = extract<23:16>(v12677)
  t725 = extract<15:8>(v12677)
  t726 = extract<63:56>(v13142)
  t727 = extract<55:48>(v13142)
  t728 = extract<47:40>(v13142)
  t729 = extract<39:32>(v13142)
  t730 = extract<31:24>(v13142)
  t731 = extract<23:16>(v13142)
  t732 = extract<15:8>(v13142)
  t733 = extract<63:56>(v13150)
  t734 = extract<55:48>(v13150)
  t735 = extract<47:40>(v13150)
  t736 = extract<39:32>(v13150)
  t737 = extract<31:24>(v13150)
  t738 = extract<23:16>(v13150)
  t739 = extract<15:8>(v13150)
  t740 = extract<63:56>(v13182)
  t741 = extract<55:48>(v13182)
  t742 = extract<47:40>(v13182)
  t743 = extract<39:32>(v13182)
  t744 = extract<31:24>(v13182)
  t745 = extract<23:16>(v13182)
  t746 = extract<15:8>(v13182)
  t747 = extract<63:56>(v13180)
  t748 = extract<55:48>(v13180)
  t749 = extract<47:40>(v13180)
  t750 = extract<39:32>(v13180)
  t751 = extract<31:24>(v13180)
  t752 = extract<23:16>(v13180)
  t753 = extract<15:8>(v13180)
  t754 = extract<7:0>(v13328)
  t755 = (0x2 * extract<7:0>(v13328))
  t756 = (0x3 * extract<7:0>(v13328))
  t757 = (0x4 * extract<7:0>(v13328))
  t758 = (0x5 * extract<7:0>(v13328))
  t759 = (0x6 * extract<7:0>(v13328))
  t760 = (0x7 * extract<7:0>(v13328))
  t761 = (0x8 * extract<7:0>(v13328))
  t762 = (0x9 * extract<7:0>(v13328))
  t763 = (0xa * extract<7:0>(v13328))
  t764 = (0xb * extract<7:0>(v13328))
  t765 = (0xc * extract<7:0>(v13328))
  t766 = (0xd * extract<7:0>(v13328))
  t767 = (0xe * extract<7:0>(v13328))
  t768 = (0xf * extract<7:0>(v13328))
  t769 = (0x10 * extract<7:0>(v13328))
  t770 = (0x11 * extract<7:0>(v13328))
  t771 = (0x12 * extract<7:0>(v13328))
  t772 = (0x13 * extract<7:0>(v13328))
  t773 = (0x14 * extract<7:0>(v13328))
  t774 = (0x15 * extract<7:0>(v13328))
  t775 = (0x16 * extract<7:0>(v13328))
  t776 = (0x17 * extract<7:0>(v13328))
  t777 = (0x18 * extract<7:0>(v13328))
  t778 = (0x19 * extract<7:0>(v13328))
  t779 = (0x1a * extract<7:0>(v13328))
  t780 = (0x1b * extract<7:0>(v13328))
  t781 = (0x1c * extract<7:0>(v13328))
  t782 = (0x1d * extract<7:0>(v13328))
  t783 = (0x1e * extract<7:0>(v13328))
  t784 = (0x1f * extract<7:0>(v13328))
  t785 = (0x20 * extract<7:0>(v13328))
  t786 = (0x21 * extract<7:0>(v13328))
  t787 = (0x22 * extract<7:0>(v13328))
  t788 = (0x23 * extract<7:0>(v13328))
  t789 = (0x24 * extract<7:0>(v13328))
  t790 = (0x25 * extract<7:0>(v13328))
  t791 = (0x26 * extract<7:0>(v13328))
  t792 = (0x27 * extract<7:0>(v13328))
  t793 = (0x28 * extract<7:0>(v13328))
  t794 = (0x29 * extract<7:0>(v13328))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e165d6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e366df: mov rbp, rsp
    rbp = v2783;

    // 0x140e366e9: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140e366f1: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140e366f9: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140e36701: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x140e36754: mov rdi, rax
    rdi = v2809;

    // 0x140e36757: and rdi, rsi
    rdi = t1;

    // 0x140e3675a: mov rcx, r8
    rcx = v2807;

    // 0x140e36760: mov rdx, rax
    rdx = v2809;

    // 0x140e36763: shr rdx, 0x1a
    rdx = t2;

    // 0x140e36767: and rdx, rsi
    rdx = t3;

    // 0x140e3676a: mov r10, r8
    r10 = v2807;

    // 0x140e3676d: mov r13, r8
    r13 = v2807;

    // 0x140e3677b: mov rsi, rdi
    rsi = v2906;

    // 0x140e36786: mov r15, rdi
    r15 = v2906;

    // 0x140e3678d: mov rbx, rdx
    rbx = v2931;

    // 0x140e36794: mov r8, r12
    r8 = v2673;

    // 0x140e3679b: mov r12, rbx
    r12 = v2988;

    // 0x140e367a2: add r12, r15
    r12 = v2982;

    // 0x140e367a9: mov r11, rsi
    r11 = v3022;

    // 0x140e367b0: add r11, r12
    r11 = v3014;

    // 0x140e367c3: mov r14, qword ptr [r8 + 0x88]
    r14 = v2058;

    // 0x140e367ce: lea r8, [r11 + r14]
    r8 = v3059;

    // 0x140e367d5: add r11, r11
    r11 = v3074;

    // 0x140e367d8: mov r9, r8
    r9 = v3072;

    // 0x140e367db: sub r8, r11
    r8 = v3072;

    // 0x140e367ec: shr rax, 0x34
    rax = t4;

    // 0x140e367fb: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2883;

    // 0x140e367ff: mov r13, qword ptr [rbp - 0x40]
    r13 = v2841;

    // 0x140e36815: mov r11, qword ptr [rbp - 8]
    r11 = v3035;

    // 0x140e3681c: and r9, rcx
    r9 = t5;

    // 0x140e3681f: mov rdx, r14
    rdx = v3059;

    // 0x140e36822: shr rdx, 0x24
    rdx = t6;

    // 0x140e36826: mov r10, rdi
    r10 = v3052;

    // 0x140e36846: shr r14, 0x23
    r14 = t7;

    // 0x140e36853: adc r10d, edx
    r10 = t8;

    // 0x140e36856: add r10d, eax
    r10 = t8;

    // 0x140e36859: and r8, rcx
    r8 = t9;

    // 0x140e3685f: sbb r10d, edi
    r10 = t8;

    // 0x140e36862: shl r10, 0x24
    r10 = t10;

    // 0x140e36866: or r10, r8
    r10 = t11;

    // 0x140e36877: mov rax, qword ptr [rbp - 0x20]
    rax = v2807;

    // 0x140e3687b: mov rdi, rax
    rdi = v3367;

    // 0x140e3687e: xor rdi, rdx
    rdi = v3365;

    // 0x140e36885: mov rcx, rdi
    rcx = v3378;

    // 0x140e3688c: mov rsi, rdi
    rsi = v3378;

    // 0x140e368a0: mov r9, rax
    r9 = v3367;

    // 0x140e368a3: mov r15, rax
    r15 = v3367;

    // 0x140e368a6: xor r9, r8
    r9 = v3407;

    // 0x140e368ad: mov rcx, r9
    rcx = v3420;

    // 0x140e368b4: mov rax, r9
    rax = v3420;

    // 0x140e368e6: mov rdi, r15
    rdi = v3411;

    // 0x140e368e9: xor rdi, rsi
    rdi = v3488;

    // 0x140e368f0: mov rcx, rdi
    rcx = v3499;

    // 0x140e368f7: mov r8, rdi
    r8 = v3499;

    // 0x140e36922: mov r8, r15
    r8 = v3411;

    // 0x140e36925: xor r8, rsi
    r8 = v3555;

    // 0x140e3692c: mov rcx, r8
    rcx = v3566;

    // 0x140e36933: mov r9, r8
    r9 = v3566;

    // 0x140e36967: mov r8, r15
    r8 = v3411;

    // 0x140e3696a: xor r8, rdi
    r8 = v3638;

    // 0x140e36971: mov rcx, r8
    rcx = v3649;

    // 0x140e36978: mov r9, r8
    r9 = v3649;

    // 0x140e369b0: mov r12, qword ptr [rbp - 0x28]
    r12 = v2811;

    // 0x140e369c4: mov r8, r15
    r8 = v3411;

    // 0x140e369c7: xor r8, rsi
    r8 = v3747;

    // 0x140e369ce: mov rcx, r8
    rcx = v3758;

    // 0x140e369d5: mov rdi, r8
    rdi = v3758;

    // 0x140e369f0: mov r9, r15
    r9 = v3411;

    // 0x140e369f3: xor r9, r8
    r9 = v3798;

    // 0x140e369fa: mov rcx, r9
    rcx = v3809;

    // 0x140e36a01: mov rsi, r9
    rsi = v3809;

    // 0x140e36a1f: mov r9, r15
    r9 = v3411;

    // 0x140e36a22: xor r9, r8
    r9 = v3856;

    // 0x140e36a29: mov rcx, r9
    rcx = v3867;

    // 0x140e36a30: mov r10, r9
    r10 = v3867;

    // 0x140e36a37: shr r10, cl
    r10 = v3882;

    // 0x140e36a75: sub rdi, rax
    rdi = v3952;

    // 0x140e36a7f: imul rdi, r9
    rdi = v3962;

    // 0x140e36a94: mov r10, r15
    r10 = v3411;

    // 0x140e36a97: xor r10, r9
    r10 = v3983;

    // 0x140e36a9e: mov rcx, r10
    rcx = v3994;

    // 0x140e36aa5: mov r14, r10
    r14 = v3994;

    // 0x140e36ad0: mov r10, r8
    r10 = v4065;

    // 0x140e36ae0: mov r9, r15
    r9 = v3411;

    // 0x140e36ae3: xor r9, r8
    r9 = v4071;

    // 0x140e36aea: mov rcx, r9
    rcx = v4082;

    // 0x140e36af1: mov rbx, r9
    rbx = v4082;

    // 0x140e36b16: add rdi, rax
    rdi = v3970;

    // 0x140e36b19: mov rax, rbx
    rax = v4140;

    // 0x140e36b30: mov rbx, rcx
    rbx = v4186;

    // 0x140e36b45: mov r10, rcx
    r10 = v4209;

    // 0x140e36b48: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x140e36b4c: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x140e36b5a: mov rdx, rcx
    rdx = v4215;

    // 0x140e36b5d: mov r8, rcx
    r8 = v4215;

    // 0x140e36b60: xor rdx, rax
    rdx = t12;

    // 0x140e36b63: imul rdx, rax
    rdx = t13;

    // 0x140e36b67: mov rcx, rdx
    rcx = v4230;

    // 0x140e36b6a: shr rcx, 0x3c
    rcx = t14;

    // 0x140e36b6e: mov rsi, rdx
    rsi = v4230;

    // 0x140e36b71: shr rsi, 0x20
    rsi = t15;

    // 0x140e36b75: shr rsi, cl
    rsi = t16;

    // 0x140e36b78: add rbx, rdi
    rbx = v4158;

    // 0x140e36b7b: xor rsi, rdx
    rsi = t17;

    // 0x140e36b7e: imul rsi, rax
    rsi = t18;

    // 0x140e36b8c: mov rdi, r8
    rdi = v4221;

    // 0x140e36b8f: mov r9, r8
    r9 = v4221;

    // 0x140e36b92: xor rdi, rdx
    rdi = t19;

    // 0x140e36b95: imul rdi, rdx
    rdi = t20;

    // 0x140e36b99: mov rcx, rdi
    rcx = v4291;

    // 0x140e36b9c: shr rcx, 0x3c
    rcx = t21;

    // 0x140e36ba0: mov rax, rdi
    rax = v4291;

    // 0x140e36ba3: shr rax, 0x20
    rax = t22;

    // 0x140e36ba7: shr rax, cl
    rax = t23;

    // 0x140e36baa: xor rax, rdi
    rax = t24;

    // 0x140e36bad: imul rax, rdx
    rax = t25;

    // 0x140e36bb1: xor rsi, rax
    rsi = t26;

    // 0x140e36bbe: xor rdx, rsi
    rdx = t27;

    // 0x140e36bcb: xor r8, rdi
    r8 = t28;

    // 0x140e36bce: imul r8, rdi
    r8 = t29;

    // 0x140e36bd2: mov rcx, r8
    rcx = v4356;

    // 0x140e36bd5: shr rcx, 0x3c
    rcx = t30;

    // 0x140e36bd9: mov rsi, r8
    rsi = v4356;

    // 0x140e36bdc: shr rsi, 0x20
    rsi = t31;

    // 0x140e36be0: shr rsi, cl
    rsi = t32;

    // 0x140e36be3: xor rsi, r8
    rsi = t33;

    // 0x140e36be6: imul rsi, rdi
    rsi = t34;

    // 0x140e36bea: xor rsi, rax
    rsi = t35;

    // 0x140e36bf7: mov r8, r9
    r8 = v4282;

    // 0x140e36bfa: mov r14, r9
    r14 = v4282;

    // 0x140e36c04: xor r8, rdi
    r8 = t36;

    // 0x140e36c07: imul r8, rdi
    r8 = t37;

    // 0x140e36c0b: mov rcx, r8
    rcx = v4427;

    // 0x140e36c0e: shr rcx, 0x3c
    rcx = t38;

    // 0x140e36c12: mov r9, r8
    r9 = v4427;

    // 0x140e36c15: shr r9, 0x20
    r9 = t39;

    // 0x140e36c19: shr r9, cl
    r9 = t40;

    // 0x140e36c26: xor rcx, rsi
    rcx = t41;

    // 0x140e36c29: or rcx, rdx
    rcx = t42;

    // 0x140e36c2c: xor r9, r8
    r9 = t43;

    // 0x140e36c2f: imul r9, rdi
    r9 = t44;

    // 0x140e36c33: xor r9, rax
    r9 = t45;

    // 0x140e36c40: xor rdx, r9
    rdx = t46;

    // 0x140e36c46: mov r11, r10
    r11 = v4211;

    // 0x140e36c56: mov rdi, rbx
    rdi = v4259;

    // 0x140e36c6b: mov r9, r8
    r9 = v4535;

    // 0x140e36c70: or rdx, rcx
    rdx = t47;

    // 0x140e36c73: sete sil
    rsi = t48;

    // 0x140e36c81: mov r8, r14
    r8 = v4407;

    // 0x140e36c84: xor r8, rdx
    r8 = t49;

    // 0x140e36c87: imul r8, rdx
    r8 = t50;

    // 0x140e36c8b: mov rcx, r8
    rcx = v4568;

    // 0x140e36c8e: shr rcx, 0x3c
    rcx = t51;

    // 0x140e36c92: mov rbx, r8
    rbx = v4568;

    // 0x140e36c95: shr rbx, 0x20
    rbx = t52;

    // 0x140e36c99: shr rbx, cl
    rbx = t53;

    // 0x140e36ca3: xor rbx, r8
    rbx = t54;

    // 0x140e36ca6: imul rbx, rdx
    rbx = t55;

    // 0x140e36caa: xor rbx, rax
    rbx = t56;

    // 0x140e36cad: mov rdx, rbx
    rdx = v4626;

    // 0x140e36cb0: sub rdx, rdi
    rdx = t57;

    // 0x140e36cb3: mov r10, rdi
    r10 = v4512;

    // 0x140e36cba: sub rdx, r9
    rdx = v4635;

    // 0x140e36cbd: mov r14, r9
    r14 = v4539;

    // 0x140e36cce: mov r8, r15
    r8 = v3411;

    // 0x140e36cd1: xor r8, rsi
    r8 = v4677;

    // 0x140e36cd8: mov rcx, r8
    rcx = v4688;

    // 0x140e36cdf: mov rdi, r8
    rdi = v4688;

    // 0x140e36cf3: add rax, rdx
    rax = t58;

    // 0x140e36d07: mov rsi, r15
    rsi = v3411;

    // 0x140e36d0a: xor rsi, rdx
    rsi = v4738;

    // 0x140e36d11: mov rcx, rsi
    rcx = v4749;

    // 0x140e36d18: mov r8, rsi
    r8 = v4749;

    // 0x140e36d43: mov r8, r15
    r8 = v3411;

    // 0x140e36d46: xor r8, rsi
    r8 = v4805;

    // 0x140e36d4d: mov rcx, r8
    rcx = v4816;

    // 0x140e36d54: mov r9, r8
    r9 = v4816;

    // 0x140e36d80: mov rsi, r13
    rsi = v3162;

    // 0x140e36d8a: add r13, r10
    r13 = v4643;

    // 0x140e36db7: mov rdx, r15
    rdx = v3411;

    // 0x140e36dba: xor rdx, r11
    rdx = v4944;

    // 0x140e36dc1: mov rcx, rdx
    rcx = v4955;

    // 0x140e36dc8: mov rax, rdx
    rax = v4955;

    // 0x140e36dd2: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x140e36dd6: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140e36dde: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140e36dec: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140e36dfb: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140e36e07: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140e36e13: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x140e36e26: mov r15, qword ptr [rbp - 0x18]
    r15 = v3164;

    // 0x140e36e2a: mov r14, qword ptr [rbp - 8]
    r14 = v3347;

    // 0x140e36e5a: mov r8, r14
    r8 = v5129;

    // 0x140e36e5d: or r8, qword ptr [rbp - 0x10]
    r8 = v4918;

    // 0x140e36e61: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2807;

    // 0x140e36e65: mov rax, qword ptr [rbp - 8]
    rax = v3347;

    // 0x140e36e69: sub rax, rdx
    rax = v5147;

    // 0x140e36e70: add rax, rdx
    rax = v5145;

    // 0x140e36e81: xor rdx, rsi
    rdx = v5180;

    // 0x140e36e88: mov rcx, rdx
    rcx = v5189;

    // 0x140e36e8f: mov rax, rdx
    rax = v5189;

    // 0x140e36ea7: sub rax, qword ptr [rbp - 0x68]
    rax = v5236;

    // 0x140e36eab: sub rax, qword ptr [rbp - 0x70]
    rax = v5244;

    // 0x140e36eaf: sub rax, r10
    rax = v5252;

    // 0x140e36ebf: mov r15, qword ptr [rbp - 0x38]
    r15 = v4986;

    // 0x140e36ec6: add r13, r10
    r13 = v5280;

    // 0x140e36eda: add r11, rcx
    r11 = v5298;

    // 0x140e36edd: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4282;

    // 0x140e36ee4: sub r9, rcx
    r9 = t59;

    // 0x140e36eeb: add r9, rcx
    r9 = v5318;

    // 0x140e36f01: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2811;

    // 0x140e36f08: mov rax, qword ptr [rbp - 0x48]
    rax = v4999;

    // 0x140e36f0c: sub rcx, rax
    rcx = t60;

    // 0x140e36f19: add rdx, rcx
    rdx = t61;

    // 0x140e36f20: add rdx, rax
    rdx = v5373;

    // 0x140e36f28: mov rax, qword ptr [rbp - 8]
    rax = v5161;

    // 0x140e36f34: mov rax, qword ptr [rbp - 0x50]
    rax = v5053;

    // 0x140e36f38: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5027;

    // 0x140e36f3c: sub rdx, rax
    rdx = t62;

    // 0x140e36f3f: mov r10, qword ptr [rbp - 0x98]
    r10 = v4522;

    // 0x140e36f46: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4597;

    // 0x140e36f4a: or r10, rdi
    r10 = v5443;

    // 0x140e36f4d: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3934;

    // 0x140e36f54: mov rcx, r13
    rcx = v5452;

    // 0x140e36f57: or rcx, qword ptr [rbp - 0x10]
    rcx = v5454;

    // 0x140e36f5b: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4111;

    // 0x140e36f62: or rcx, r9
    rcx = v5456;

    // 0x140e36f65: or rcx, r10
    rcx = v5465;

    // 0x140e36f68: or rcx, r14
    rcx = v5472;

    // 0x140e36f6b: imul rcx, rdx
    rcx = v5433;

    // 0x140e36f6f: add rcx, rax
    rcx = t63;

    // 0x140e36f87: mov rax, qword ptr [rbp - 0x78]
    rax = v5040;

    // 0x140e36f8b: sub rcx, rax
    rcx = t64;

    // 0x140e36f98: add rdx, rcx
    rdx = t65;

    // 0x140e36f9f: add rdx, rax
    rdx = v5518;

    // 0x140e36fcc: add rcx, r15
    rcx = v5278;

    // 0x140e36ff0: add rdx, rsi
    rdx = v5612;

    // 0x140e37005: add rcx, rbx
    rcx = t66;

    // 0x140e3700c: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5014;

    // 0x140e37023: add rdx, rcx
    rdx = v5669;

    // 0x140e37038: mov r8, r13
    r8 = v5452;

    // 0x140e3703b: imul rcx, r13
    rcx = v5696;

    // 0x140e37049: imul r8, rdx
    r8 = v5704;

    // 0x140e3705e: sub r8, rdx
    r8 = v5706;

    // 0x140e37072: sub r8, rsi
    r8 = v5724;

    // 0x140e37087: sub r8, rdi
    r8 = v5746;

    // 0x140e3708a: mov r9, r8
    r9 = v5768;

    // 0x140e370a1: add rcx, rdx
    rcx = v5792;

    // 0x140e370a4: add rcx, rsi
    rcx = v5800;

    // 0x140e370a7: add rcx, rdi
    rcx = v5808;

    // 0x140e370aa: add rcx, r8
    rcx = v5816;

    // 0x140e370c4: pop rbp
    rbp = v2057;

    // 0x141339711: mov rbp, rsp
    rbp = v5863;

    // 0x14133971b: mov r9, qword ptr [r12 + 0x198]
    r9 = v5624;

    // 0x141339763: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141339786: imul rdi, rsi
    rdi = v5986;

    // 0x1413397b4: mov r14, rax
    r14 = v6019;

    // 0x1413397cf: mov rdx, r8
    rdx = v6087;

    // 0x1413397d9: mov r13, rax
    r13 = v6019;

    // 0x141339810: mov r15, rax
    r15 = v6019;

    // 0x141339813: mov rdx, rax
    rdx = v6019;

    // 0x141339897: mov rax, r11
    rax = v6355;

    // 0x1413398a0: imul rax, rcx
    rax = v6359;

    // 0x1413398a4: mov rdi, rcx
    rdi = v6367;

    // 0x1413398b1: mov r15, rdx
    r15 = v6188;

    // 0x141339904: mov r9, qword ptr [rbp - 0x38]
    r9 = v6190;

    // 0x14133991f: mov rcx, r11
    rcx = v6355;

    // 0x141339925: imul rcx, rdi
    rcx = v6557;

    // 0x141339974: mov r12, r9
    r12 = v6516;

    // 0x141339991: mov r10, r11
    r10 = v6355;

    // 0x141339994: mov rcx, r11
    rcx = v6355;

    // 0x14133999a: imul rcx, rdi
    rcx = v6733;

    // 0x1413399af: mov rdx, r15
    rdx = v6388;

    // 0x1413399c2: mov r11, r9
    r11 = v6786;

    // 0x141339a04: mov r11, r12
    r11 = v6690;

    // 0x141339a21: mov rcx, r10
    rcx = v6729;

    // 0x141339a27: imul rcx, rdi
    rcx = v6922;

    // 0x141339a2b: mov r10, rdi
    r10 = v6373;

    // 0x141339a7f: mov rcx, r11
    rcx = v6881;

    // 0x141339a8a: mov r11, rax
    r11 = v7035;

    // 0x141339aa3: imul rax, r10
    rax = v7104;

    // 0x141339af3: mov r15, rcx
    r15 = v7068;

    // 0x141339b14: imul rcx, r10
    rcx = v7289;

    // 0x141339b80: imul rdi, qword ptr [rbp - 0x28]
    rdi = v7451;

    // 0x141339b8f: mov rax, qword ptr [rbp - 0x80]
    rax = v5885;

    // 0x141339ba9: imul rcx, qword ptr [rbp - 0x88]
    rcx = v7492;

    // 0x141339be5: mov r8, qword ptr [rbp - 0x118]
    r8 = v4984;

    // 0x141339bec: mov rax, qword ptr [r8 + 0x150]
    rax = v2403;

    // 0x141339bf8: mov edi, eax
    rdi = t67;

    // 0x141339bfa: and edi, ecx
    rdi = t68;

    // 0x141339bfc: lea edx, [rax + 0x58]
    rdx = t69;

    // 0x141339bff: and edx, ecx
    rdx = t70;

    // 0x141339c01: mov r11, rax
    r11 = v7577;

    // 0x141339c0b: shr r11, 0x1f
    r11 = t71;

    // 0x141339c0f: mov r12d, r11d
    r12 = t72;

    // 0x141339c12: and r12d, ecx
    r12 = t73;

    // 0x141339c17: adc r11d, 0
    r11 = t74;

    // 0x141339c1b: mov edi, r11d
    rdi = t74;

    // 0x141339c1e: shl r11, 0x1f
    r11 = t75;

    // 0x141339c22: or rdx, r11
    rdx = t76;

    // 0x141339c25: and edi, ecx
    rdi = t77;

    // 0x141339c27: mov r11, rax
    r11 = v7577;

    // 0x141339c2a: shr r11, 0x3e
    r11 = t78;

    // 0x141339c31: adc r11b, 0
    r11 = t79;

    // 0x141339c35: movzx edi, r11b
    rdi = t80;

    // 0x141339c39: shl rdi, 0x3e
    rdi = t81;

    // 0x141339c47: and rdx, rax
    rdx = t82;

    // 0x141339c4a: or rdx, rdi
    rdx = t83;

    // 0x141339c54: mov dil, byte ptr [rbp - 2]
    rdi = t84;

    // 0x141339c58: or dil, r15b
    rdi = t84;

    // 0x141339c5b: mov rax, r10
    rax = v7441;

    // 0x141339c5e: sub rax, rdx
    rax = t85;

    // 0x141339c76: mov r9, qword ptr [rbp - 0x40]
    r9 = v6760;

    // 0x141339c8e: mov r11, rax
    r11 = v7804;

    // 0x141339ccc: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6190;

    // 0x141339ce6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5940;

    // 0x141339cea: imul r12, rdx
    r12 = v7928;

    // 0x141339cee: mov r11, qword ptr [r8 + 0xc0]
    r11 = v2390;

    // 0x141339cff: mov rdi, r10
    rdi = v7441;

    // 0x141339d0c: mov r10, qword ptr [rbp - 0x80]
    r10 = v5885;

    // 0x141339d26: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6303;

    // 0x141339d2d: imul r8, rcx
    r8 = v7994;

    // 0x141339db1: mov rsi, r10
    rsi = v7967;

    // 0x141339dba: imul r12, rdx
    r12 = v8191;

    // 0x141339dce: imul r8, rcx
    r8 = v8232;

    // 0x141339dd2: mov r10, rcx
    r10 = v8002;

    // 0x141339de5: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5953;

    // 0x141339e09: mov r12, rsi
    r12 = v8201;

    // 0x141339e0f: imul rdx, r10
    rdx = v8283;

    // 0x141339e20: mov rbx, qword ptr [rbp - 0x118]
    rbx = v4984;

    // 0x141339e27: mov r14, qword ptr [rbx + 0xf0]
    r14 = v5416;

    // 0x141339e2e: mov rsi, r14
    rsi = v8343;

    // 0x141339e3f: mov rax, rsi
    rax = v8347;

    // 0x141339e45: mov rdi, rax
    rdi = v8358;

    // 0x141339e55: mov r11, rax
    r11 = v8367;

    // 0x141339e8c: mov rcx, rax
    rcx = v8428;

    // 0x141339ecd: mov r14, r12
    r14 = v8300;

    // 0x141339ed0: mov r8, qword ptr [rbx + 0x88]
    r8 = v2058;

    // 0x141339ee1: mov r12, r8
    r12 = v8524;

    // 0x141339ee4: and r12, r11
    r12 = t86;

    // 0x141339ee7: add rcx, rdi
    rcx = v8363;

    // 0x141339eed: mov rax, rcx
    rax = v8537;

    // 0x141339ef3: add rax, rax
    rax = v8555;

    // 0x141339ef6: lea r13, [rcx + r8]
    r13 = v8524;

    // 0x141339efa: mov r9, r8
    r9 = v8524;

    // 0x141339efd: mov rdi, r13
    rdi = v8570;

    // 0x141339f00: sub r13, rax
    r13 = v8570;

    // 0x141339f06: mov r8, rcx
    r8 = v8537;

    // 0x141339f14: mov rax, r9
    rax = v8572;

    // 0x141339f17: shr rax, 0x23
    rax = t87;

    // 0x141339f21: and rdi, r11
    rdi = t88;

    // 0x141339f24: mov rax, r9
    rax = v8572;

    // 0x141339f27: shr rax, 0x24
    rax = t89;

    // 0x141339f2e: adc r8d, eax
    r8 = t90;

    // 0x141339f31: and r13, r11
    r13 = t91;

    // 0x141339f37: sbb r8d, ecx
    r8 = t90;

    // 0x141339f3a: mov rcx, qword ptr [rbx]
    rcx = v5310;

    // 0x141339f41: mov rcx, qword ptr [rbx + 8]
    rcx = v5332;

    // 0x141339f4c: mov rcx, qword ptr [rbx + 0x30]
    rcx = v5397;

    // 0x141339f5f: mov rdx, qword ptr [rbx + 0x50]
    rdx = v2054;

    // 0x141339f63: mov rcx, qword ptr [rbx + 0xe8]
    rcx = v2051;

    // 0x141339f71: mov rcx, qword ptr [rbx + 0xf8]
    rcx = v2053;

    // 0x141339f7f: mov rcx, qword ptr [rbx + 0x100]
    rcx = v5490;

    // 0x141339f8d: mov rcx, qword ptr [rbx + 0x120]
    rcx = v2057;

    // 0x141339f9b: mov rcx, qword ptr [rbx + 0x158]
    rcx = v2059;

    // 0x141339fc5: mov rcx, qword ptr [rbx + 0x170]
    rcx = v5542;

    // 0x141339fdd: mov rcx, qword ptr [rbp - 0x130]
    rcx = v7577;

    // 0x141339fe4: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5998;

    // 0x141339feb: mov rax, r8
    rax = v8689;

    // 0x141339fee: shl rax, 0x24
    rax = t92;

    // 0x141339ff2: or rax, r13
    rax = t93;

    // 0x14133a003: sub rax, rsi
    rax = t94;

    // 0x14133a010: add rcx, rax
    rcx = t95;

    // 0x14133a024: add rax, rcx
    rax = v8923;

    // 0x14133a038: mov r11, rdx
    r11 = v8749;

    // 0x14133a03b: xor r11, rax
    r11 = t96;

    // 0x14133a03e: imul r11, rax
    r11 = t97;

    // 0x14133a042: mov rcx, r11
    rcx = v8965;

    // 0x14133a045: shr rcx, 0x3c
    rcx = t98;

    // 0x14133a049: mov rsi, r11
    rsi = v8965;

    // 0x14133a04c: shr rsi, 0x20
    rsi = t99;

    // 0x14133a050: shr rsi, cl
    rsi = t100;

    // 0x14133a05d: mov r12, rdx
    r12 = v8749;

    // 0x14133a060: mov r8, rdx
    r8 = v8749;

    // 0x14133a063: xor r12, rdi
    r12 = t101;

    // 0x14133a066: imul r12, rdi
    r12 = t102;

    // 0x14133a06a: mov rcx, r12
    rcx = v9007;

    // 0x14133a06d: shr rcx, 0x3c
    rcx = t103;

    // 0x14133a071: mov rdx, r12
    rdx = v9007;

    // 0x14133a074: shr rdx, 0x20
    rdx = t104;

    // 0x14133a078: shr rdx, cl
    rdx = t105;

    // 0x14133a07b: xor rsi, r11
    rsi = t106;

    // 0x14133a07e: imul rsi, rax
    rsi = t107;

    // 0x14133a082: xor rdx, r12
    rdx = t108;

    // 0x14133a085: imul rdx, rdi
    rdx = t109;

    // 0x14133a089: xor rsi, rdx
    rsi = t110;

    // 0x14133a096: add rax, rsi
    rax = t111;

    // 0x14133a0a3: mov rdi, r8
    rdi = v8998;

    // 0x14133a0a6: xor rdi, rsi
    rdi = t112;

    // 0x14133a0a9: imul rdi, rsi
    rdi = t113;

    // 0x14133a0ad: mov rcx, rdi
    rcx = v9086;

    // 0x14133a0b0: shr rcx, 0x3c
    rcx = t114;

    // 0x14133a0b4: mov r11, rdi
    r11 = v9086;

    // 0x14133a0b7: shr r11, 0x20
    r11 = t115;

    // 0x14133a0bb: shr r11, cl
    r11 = t116;

    // 0x14133a0be: xor r11, rdi
    r11 = t117;

    // 0x14133a0c1: imul r11, rsi
    r11 = t118;

    // 0x14133a0c5: xor r11, rdx
    r11 = t119;

    // 0x14133a0d2: xor rdi, r11
    rdi = t120;

    // 0x14133a0df: mov r11, r8
    r11 = v8998;

    // 0x14133a0e9: xor r11, rsi
    r11 = t121;

    // 0x14133a0ec: imul r11, rsi
    r11 = t122;

    // 0x14133a0f0: mov rcx, r11
    rcx = v9164;

    // 0x14133a0f3: shr rcx, 0x3c
    rcx = t123;

    // 0x14133a0f7: mov r12, r11
    r12 = v9164;

    // 0x14133a0fa: shr r12, 0x20
    r12 = t124;

    // 0x14133a0fe: shr r12, cl
    r12 = t125;

    // 0x14133a101: xor r12, r11
    r12 = t126;

    // 0x14133a104: imul r12, rsi
    r12 = t127;

    // 0x14133a108: xor r12, rdx
    r12 = t128;

    // 0x14133a115: xor rcx, r12
    rcx = t129;

    // 0x14133a11a: or rcx, rdi
    rcx = t130;

    // 0x14133a11d: sete sil
    rsi = t131;

    // 0x14133a12b: mov r11, r8
    r11 = v8998;

    // 0x14133a12e: xor r11, rdi
    r11 = t132;

    // 0x14133a131: imul r11, rdi
    r11 = t133;

    // 0x14133a135: mov rcx, r11
    rcx = v9247;

    // 0x14133a138: shr rcx, 0x3c
    rcx = t134;

    // 0x14133a13c: mov r12, r11
    r12 = v9247;

    // 0x14133a13f: shr r12, 0x20
    r12 = t135;

    // 0x14133a143: shr r12, cl
    r12 = t136;

    // 0x14133a146: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6327;

    // 0x14133a14a: mov r8, qword ptr [rbp - 0x68]
    r8 = v6243;

    // 0x14133a14e: mov r9, qword ptr [rbp - 0x60]
    r9 = v6369;

    // 0x14133a156: xor r12, r11
    r12 = t137;

    // 0x14133a159: imul r12, rdi
    r12 = t138;

    // 0x14133a15d: xor r12, rdx
    r12 = t139;

    // 0x14133a16f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6537;

    // 0x14133a173: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6565;

    // 0x14133a177: mov rcx, qword ptr [rdi + rcx]
    rcx = v9276;

    // 0x14133a182: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6711;

    // 0x14133a189: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6741;

    // 0x14133a190: mov rcx, qword ptr [rdi + rcx]
    rcx = v9276;

    // 0x14133a19b: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6902;

    // 0x14133a1a2: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v6930;

    // 0x14133a1a9: mov rcx, qword ptr [rdi + rcx]
    rcx = v9276;

    // 0x14133a1b4: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7112;

    // 0x14133a1bb: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7084;

    // 0x14133a1c2: mov rcx, qword ptr [rcx + rdi]
    rcx = v9276;

    // 0x14133a1cd: sete dl
    rdx = t140;

    // 0x14133a1d0: mov r9, rdx
    r9 = v9396;

    // 0x14133a1dd: mov r13, qword ptr [rbp - 0x40]
    r13 = v6760;

    // 0x14133a1e1: mov r8, r13
    r8 = v9402;

    // 0x14133a1eb: mov rcx, r8
    rcx = v9413;

    // 0x14133a1f2: mov rdx, r8
    rdx = v9413;

    // 0x14133a1fc: and r9d, esi
    r9 = t141;

    // 0x14133a217: mov rdi, r13
    rdi = v9402;

    // 0x14133a221: mov rcx, rdi
    rcx = v9483;

    // 0x14133a228: mov r11, rdi
    r11 = v9483;

    // 0x14133a22f: shr r11, cl
    r11 = v9498;

    // 0x14133a239: imul rax, r9
    rax = t142;

    // 0x14133a23d: mov r12, qword ptr [rbp - 0x28]
    r12 = v5940;

    // 0x14133a251: sub rsi, rax
    rsi = t143;

    // 0x14133a25b: imul rsi, rcx
    rsi = v9540;

    // 0x14133a27d: mov r11, r13
    r11 = v9402;

    // 0x14133a287: mov rcx, r11
    rcx = v9596;

    // 0x14133a28e: mov r14, r11
    r14 = v9596;

    // 0x14133a295: shr r14, cl
    r14 = v9611;

    // 0x14133a298: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7269;

    // 0x14133a29f: mov r9, qword ptr [rbp - 0xd8]
    r9 = v7297;

    // 0x14133a2a6: mov rcx, qword ptr [r9 + rcx]
    rcx = v9276;

    // 0x14133a2b1: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7533;

    // 0x14133a2b8: mov r9, qword ptr [rbp - 0x90]
    r9 = v7560;

    // 0x14133a2ef: mov r10, r13
    r10 = v9402;

    // 0x14133a2f2: mov r11, r13
    r11 = v9402;

    // 0x14133a2fc: mov rcx, r11
    rcx = v9703;

    // 0x14133a303: mov rbx, r11
    rbx = v9703;

    // 0x14133a30d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7720;

    // 0x14133a314: mov r14, qword ptr [rbp - 0xb0]
    r14 = v7759;

    // 0x14133a342: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8018;

    // 0x14133a349: mov r8, qword ptr [rbp - 0x98]
    r8 = v8045;

    // 0x14133a358: mov r9, rdi
    r9 = v9805;

    // 0x14133a365: mov r8, r10
    r8 = v9692;

    // 0x14133a36f: mov rcx, r8
    rcx = v9820;

    // 0x14133a376: mov r10, r8
    r10 = v9820;

    // 0x14133a398: add rsi, rax
    rsi = t144;

    // 0x14133a39b: mov rax, r10
    rax = v9878;

    // 0x14133a39e: sub rax, rsi
    rax = t145;

    // 0x14133a3ab: add rdi, rax
    rdi = t146;

    // 0x14133a3b2: add rdi, rsi
    rdi = v9896;

    // 0x14133a3bf: mov rdx, r13
    rdx = v9803;

    // 0x14133a3c2: xor rdx, rax
    rdx = v9936;

    // 0x14133a3c9: mov rcx, rdx
    rcx = v9947;

    // 0x14133a3d0: mov r8, rdx
    r8 = v9947;

    // 0x14133a3e7: mov r9, r13
    r9 = v9803;

    // 0x14133a3ea: xor r9, rsi
    r9 = v9983;

    // 0x14133a3f1: mov rcx, r9
    rcx = v9994;

    // 0x14133a3f8: mov rdx, r9
    rdx = v9994;

    // 0x14133a40d: mov r11, qword ptr [rbp - 0x88]
    r11 = v6303;

    // 0x14133a417: mov r12, qword ptr [rbp - 0x80]
    r12 = v5885;

    // 0x14133a41e: mov rsi, rdi
    rsi = v9928;

    // 0x14133a421: neg rsi
    rsi = t147;

    // 0x14133a42e: sub r15, rdi
    r15 = t148;

    // 0x14133a438: imul r15, rax
    r15 = v10063;

    // 0x14133a458: mov rbx, rcx
    rbx = v10122;

    // 0x14133a46c: mov r9, r13
    r9 = v9803;

    // 0x14133a46f: xor r9, r8
    r9 = v10137;

    // 0x14133a476: mov rcx, r9
    rcx = v10148;

    // 0x14133a47d: mov r10, r9
    r10 = v10148;

    // 0x14133a4ba: mov r9, r13
    r9 = v9803;

    // 0x14133a4bd: xor r9, r8
    r9 = v10221;

    // 0x14133a4c4: mov rcx, r9
    rcx = v10232;

    // 0x14133a4cb: mov r10, r9
    r10 = v10232;

    // 0x14133a511: mov r9, r13
    r9 = v9803;

    // 0x14133a514: xor r9, r8
    r9 = v10331;

    // 0x14133a51b: mov rcx, r9
    rcx = v10342;

    // 0x14133a522: mov r10, r9
    r10 = v10342;

    // 0x14133a53d: mov rcx, rsi
    rcx = v10053;

    // 0x14133a540: sub rcx, r15
    rcx = t149;

    // 0x14133a54d: add rdx, rcx
    rdx = t150;

    // 0x14133a55a: add rdx, r10
    rdx = t151;

    // 0x14133a561: sub rsi, r15
    rsi = t152;

    // 0x14133a564: sub rsi, rdx
    rsi = v10452;

    // 0x14133a571: mov rax, qword ptr [rbp - 0x120]
    rax = v8803;

    // 0x14133a578: mov r10, rax
    r10 = v10470;

    // 0x14133a57b: xor r10, r8
    r10 = t153;

    // 0x14133a57e: imul r10, r8
    r10 = t154;

    // 0x14133a582: mov rcx, r10
    rcx = v10481;

    // 0x14133a585: shr rcx, 0x3c
    rcx = t155;

    // 0x14133a589: mov rbx, r10
    rbx = v10481;

    // 0x14133a58c: shr rbx, 0x20
    rbx = t156;

    // 0x14133a590: shr rbx, cl
    rbx = t157;

    // 0x14133a59d: add r9, rsi
    r9 = t158;

    // 0x14133a5a0: xor rbx, r10
    rbx = t159;

    // 0x14133a5a3: imul rbx, r8
    rbx = t160;

    // 0x14133a5b1: mov r8, rax
    r8 = v10470;

    // 0x14133a5b4: xor r8, rsi
    r8 = t161;

    // 0x14133a5b7: imul r8, rsi
    r8 = t162;

    // 0x14133a5bb: mov rcx, r8
    rcx = v10542;

    // 0x14133a5be: shr rcx, 0x3c
    rcx = t163;

    // 0x14133a5c2: mov r10, r8
    r10 = v10542;

    // 0x14133a5c5: shr r10, 0x20
    r10 = t164;

    // 0x14133a5c9: shr r10, cl
    r10 = t165;

    // 0x14133a5cc: xor r10, r8
    r10 = t166;

    // 0x14133a5cf: imul r10, rsi
    r10 = t167;

    // 0x14133a5d3: xor r10, rbx
    r10 = t168;

    // 0x14133a5e0: xor rsi, r10
    rsi = t169;

    // 0x14133a5ed: mov r10, rax
    r10 = v10470;

    // 0x14133a5f0: xor r10, r8
    r10 = t170;

    // 0x14133a5f3: imul r10, r8
    r10 = t171;

    // 0x14133a5f7: mov rcx, r10
    rcx = v10609;

    // 0x14133a5fa: shr rcx, 0x3c
    rcx = t172;

    // 0x14133a5fe: mov r11, r10
    r11 = v10609;

    // 0x14133a601: shr r11, 0x20
    r11 = t173;

    // 0x14133a605: shr r11, cl
    r11 = t174;

    // 0x14133a608: xor r11, r10
    r11 = t175;

    // 0x14133a60b: imul r11, r8
    r11 = t176;

    // 0x14133a60f: xor r11, rbx
    r11 = t177;

    // 0x14133a61c: xor rcx, r11
    rcx = t178;

    // 0x14133a61f: mov r14, qword ptr [rbp - 0x128]
    r14 = v7529;

    // 0x14133a638: or rcx, rsi
    rcx = t179;

    // 0x14133a63b: sete sil
    rsi = t180;

    // 0x14133a649: mov r10, rax
    r10 = v10470;

    // 0x14133a64c: xor r10, r8
    r10 = t181;

    // 0x14133a64f: imul r10, r8
    r10 = t182;

    // 0x14133a653: mov rcx, r10
    rcx = v10713;

    // 0x14133a656: shr rcx, 0x3c
    rcx = t183;

    // 0x14133a65a: mov r11, r10
    r11 = v10713;

    // 0x14133a65d: shr r11, 0x20
    r11 = t184;

    // 0x14133a661: shr r11, cl
    r11 = t185;

    // 0x14133a664: xor r11, r10
    r11 = t186;

    // 0x14133a667: imul r11, r8
    r11 = t187;

    // 0x14133a66b: and sil, r14b
    rsi = t188;

    // 0x14133a66e: xor r11, rbx
    r11 = t189;

    // 0x14133a681: sete r8b
    r8 = t190;

    // 0x14133a685: mov r11, r8
    r11 = v10784;

    // 0x14133a692: xor rax, r8
    rax = t191;

    // 0x14133a695: imul rax, r8
    rax = t192;

    // 0x14133a699: mov rcx, rax
    rcx = v10797;

    // 0x14133a69c: shr rcx, 0x3c
    rcx = t193;

    // 0x14133a6a0: mov r14, rax
    r14 = v10797;

    // 0x14133a6a3: shr r14, 0x20
    r14 = t194;

    // 0x14133a6a7: shr r14, cl
    r14 = t195;

    // 0x14133a6aa: xor r14, rax
    r14 = t196;

    // 0x14133a6ad: imul r14, r8
    r14 = t197;

    // 0x14133a6b1: xor r14, rbx
    r14 = t198;

    // 0x14133a6bb: mov rcx, r14
    rcx = v10837;

    // 0x14133a6be: sub rcx, rdi
    rcx = t199;

    // 0x14133a6c1: sub rcx, r15
    rcx = t200;

    // 0x14133a6c4: sub rcx, r9
    rcx = v10865;

    // 0x14133a6c7: sub rcx, rdx
    rcx = v10873;

    // 0x14133a6d4: add r8, rcx
    r8 = t201;

    // 0x14133a6de: add rdi, qword ptr [rbp - 0x38]
    rdi = t202;

    // 0x14133a6e2: add rdi, r15
    rdi = t203;

    // 0x14133a6e5: add rdi, rdx
    rdi = v10916;

    // 0x14133a6e8: add rdi, r9
    rdi = v10924;

    // 0x14133a6f5: add rax, rdi
    rax = t204;

    // 0x14133a6fc: add rax, r8
    rax = v10942;

    // 0x14133a706: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9548;

    // 0x14133a70a: or rcx, qword ptr [rbp - 0x28]
    rcx = v10973;

    // 0x14133a712: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v8710;

    // 0x14133a719: imul rcx, rdx
    rcx = v10993;

    // 0x14133a727: imul rax, rcx
    rax = t205;

    // 0x14133a735: imul r14, rcx
    r14 = t206;

    // 0x14133a739: mov rcx, rdx
    rcx = v10993;

    // 0x14133a73c: add rax, rdx
    rax = t207;

    // 0x14133a73f: mov rdx, r14
    rdx = v11007;

    // 0x14133a742: sub rdx, rcx
    rdx = t208;

    // 0x14133a745: mov r9, qword ptr [rbp - 0x50]
    r9 = v10422;

    // 0x14133a749: mov rcx, r9
    rcx = v11031;

    // 0x14133a74c: mov rdi, qword ptr [rbp - 0x58]
    rdi = v10071;

    // 0x14133a750: or rcx, rdi
    rcx = v11035;

    // 0x14133a753: mov r10, rcx
    r10 = v11037;

    // 0x14133a756: mov r8, r12
    r8 = v10042;

    // 0x14133a762: mov rsi, r13
    rsi = v9803;

    // 0x14133a768: add rsi, rdx
    rsi = v11023;

    // 0x14133a76b: imul rsi, r10
    rsi = v11074;

    // 0x14133a76f: mov rbx, r10
    rbx = v11044;

    // 0x14133a779: add rax, rsi
    rax = t209;

    // 0x14133a77c: mov r10, qword ptr [rbp - 0x30]
    r10 = v8736;

    // 0x14133a780: add rdx, r10
    rdx = t210;

    // 0x14133a783: sub rdx, rsi
    rdx = t211;

    // 0x14133a786: sub r14, rsi
    r14 = t212;

    // 0x14133a789: mov r12, qword ptr [rbp - 0x48]
    r12 = v10676;

    // 0x14133a791: add rax, rdx
    rax = v11099;

    // 0x14133a794: sub r14, rdx
    r14 = v11125;

    // 0x14133a79b: add r14, rax
    r14 = v11139;

    // 0x14133a7a5: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8723;

    // 0x14133a7ac: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8777;

    // 0x14133a7b3: sub rdx, rcx
    rdx = t213;

    // 0x14133a7b6: imul rdx, rbx
    rdx = v11182;

    // 0x14133a7c4: mov rsi, r8
    rsi = v11046;

    // 0x14133a7ca: sub rax, rcx
    rax = t214;

    // 0x14133a7cd: sub rax, rdx
    rax = t215;

    // 0x14133a7da: add r15, rax
    r15 = t216;

    // 0x14133a7e1: add r15, rdx
    r15 = v11190;

    // 0x14133a7e4: add rcx, r15
    rcx = t217;

    // 0x14133a7e7: neg r15
    r15 = t218;

    // 0x14133a7f5: add r15, rcx
    r15 = v11243;

    // 0x14133a7f8: mov al, byte ptr [rbp - 0x70]
    rax = t219;

    // 0x14133a7fb: or al, byte ptr [rbp - 0x60]
    rax = t219;

    // 0x14133a7fe: mov cl, byte ptr [rbp - 0x68]
    rcx = t220;

    // 0x14133a801: mov dl, byte ptr [rbp - 1]
    rdx = t221;

    // 0x14133a804: or cl, dl
    rcx = t220;

    // 0x14133a806: or cl, al
    rcx = t220;

    // 0x14133a817: and cl, al
    rcx = t222;

    // 0x14133a819: or r11, r12
    r11 = v11133;

    // 0x14133a823: mov r12, r11
    r12 = v11340;

    // 0x14133a826: or r12, rdi
    r12 = v11035;

    // 0x14133a82c: or r12, rax
    r12 = v11360;

    // 0x14133a82f: mov rax, r10
    rax = v11107;

    // 0x14133a832: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9629;

    // 0x14133a83c: or r12, r9
    r12 = v11369;

    // 0x14133a83f: imul rax, r12
    rax = v11380;

    // 0x14133a84a: mov rax, qword ptr [rbp - 0x10]
    rax = v8572;

    // 0x14133a84e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9383;

    // 0x14133a855: sub rax, rcx
    rax = t223;

    // 0x14133a858: imul rax, r12
    rax = v11422;

    // 0x14133a85c: add rax, rcx
    rax = t224;

    // 0x14133a872: imul rax, r12
    rax = v11455;

    // 0x14133a87e: mov rsi, r13
    rsi = v9803;

    // 0x14133a883: mov r14, qword ptr [rbp - 0x158]
    r14 = v8998;

    // 0x14133a88a: or eax, r14d
    rax = t225;

    // 0x14133a88d: lea r9d, [r14 + r13]
    r9 = t226;

    // 0x14133a891: mov edi, r9d
    rdi = t226;

    // 0x14133a897: mov r13, r14
    r13 = v11486;

    // 0x14133a89a: sub r13, rsi
    r13 = v11509;

    // 0x14133a89d: imul r13, r12
    r13 = v11511;

    // 0x14133a8a1: add r13, rsi
    r13 = v11519;

    // 0x14133a8ad: and edi, ecx
    rdi = t227;

    // 0x14133a8b8: mov rdx, r14
    rdx = v11486;

    // 0x14133a8bb: shr rdx, 0x1f
    rdx = t228;

    // 0x14133a8bf: mov r10, rsi
    r10 = v11482;

    // 0x14133a8cc: lea ebx, [r10 + rdx]
    rbx = t229;

    // 0x14133a8d0: or r10d, edx
    r10 = t230;

    // 0x14133a8d7: seta cl
    rcx = t231;

    // 0x14133a8df: seta al
    rax = t232;

    // 0x14133a8e2: add ebx, ecx
    rbx = t233;

    // 0x14133a8e4: mov edi, ebx
    rdi = t233;

    // 0x14133a8e6: and edi, r8d
    rdi = t234;

    // 0x14133a8e9: sub ebx, r10d
    rbx = t235;

    // 0x14133a8ec: sub ebx, eax
    rbx = t236;

    // 0x14133a8ee: and r8d, ebx
    r8 = t237;

    // 0x14133a8f1: shl rbx, 0x1f
    rbx = t238;

    // 0x14133a8f5: or r9, rbx
    r9 = v11676;

    // 0x14133a8fc: shr r14, 0x3e
    r14 = t239;

    // 0x14133a902: or bl, r14b
    rbx = t240;

    // 0x14133a908: seta r11b
    r11 = t241;

    // 0x14133a90c: add edx, ecx
    rdx = t242;

    // 0x14133a914: sete dl
    rdx = t243;

    // 0x14133a917: and cl, dl
    rcx = t244;

    // 0x14133a919: or cl, r11b
    rcx = t245;

    // 0x14133a91f: mov rdx, qword ptr [rbp - 0x190]
    rdx = v8445;

    // 0x14133a926: mov rdi, qword ptr [rbp - 0x178]
    rdi = v8472;

    // 0x14133a935: seta dl
    rdx = t246;

    // 0x14133a938: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v8314;

    // 0x14133a93f: mov r8, qword ptr [rbp - 0x188]
    r8 = v8487;

    // 0x14133a946: mov r11, qword ptr [rbp - 0x160]
    r11 = v8935;

    // 0x14133a951: add r10d, eax
    r10 = t247;

    // 0x14133a954: neg r10d
    r10 = t248;

    // 0x14133a95e: sete dil
    rdi = t249;

    // 0x14133a962: add sil, r14b
    rsi = t240;

    // 0x14133a965: add sil, cl
    rsi = t250;

    // 0x14133a968: and al, dil
    rax = t251;

    // 0x14133a96b: or al, dl
    rax = t252;

    // 0x14133a96d: add al, bl
    rax = t253;

    // 0x14133a96f: sub sil, al
    rsi = t254;

    // 0x14133a97c: and r9, rax
    r9 = t255;

    // 0x14133a97f: movzx eax, sil
    rax = t256;

    // 0x14133a983: shl rax, 0x3e
    rax = t257;

    // 0x14133a987: or r9, rax
    r9 = t258;

    // 0x14133a98a: mov rax, qword ptr [rbp - 0x90]
    rax = v10302;

    // 0x14133a9a9: mov r11, qword ptr [rbp - 0x118]
    r11 = v4984;

    // 0x14133a9b0: mov rbx, qword ptr [rbp - 0x150]
    rbx = v10954;

    // 0x14133a9ba: mov rdx, qword ptr [rbp - 0x140]
    rdx = v11159;

    // 0x14133a9c9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11399;

    // 0x14133a9d5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11434;

    // 0x14133a9e0: mov rdx, qword ptr [rbp - 0x78]
    rdx = v11463;

    // 0x14133a9f6: or rax, qword ptr [rbp - 0xe8]
    rax = v11340;

    // 0x14133a9fd: mov rcx, qword ptr [rbp - 0x180]
    rcx = v8751;

    // 0x14133aa04: sub rcx, r9
    rcx = t259;

    // 0x14133aa0b: add rcx, r9
    rcx = v11892;

    // 0x14133aa1f: mov rdx, qword ptr [rbp - 0x130]
    rdx = v7577;

    // 0x14133aa26: imul rax, rdx
    rax = t260;

    // 0x14133aa2a: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v8343;

    // 0x14133aa31: sub rax, rsi
    rax = v12077;

    // 0x14133aa34: mov r10, qword ptr [rbp - 0x20]
    r10 = v10975;

    // 0x14133aa38: imul rax, r10
    rax = v12083;

    // 0x14133aa3c: add rsi, rax
    rsi = v12093;

    // 0x14133aa3f: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v8764;

    // 0x14133aa46: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v9646;

    // 0x14133aa4d: sub rcx, rdi
    rcx = v12105;

    // 0x14133aa50: imul rcx, r12
    rcx = v12109;

    // 0x14133aa54: add rcx, rdi
    rcx = v12117;

    // 0x14133aa57: mov r8, rcx
    r8 = v12121;

    // 0x14133aa5a: mov rcx, rdi
    rcx = v12107;

    // 0x14133aa5d: sub rcx, rsi
    rcx = t261;

    // 0x14133aa60: mov r13, qword ptr [rbp - 0xd0]
    r13 = v11044;

    // 0x14133aa67: imul rcx, r13
    rcx = v12133;

    // 0x14133aa6b: mov rdi, qword ptr [rbp - 0x198]
    rdi = v8877;

    // 0x14133aa72: sub rdi, rsi
    rdi = t262;

    // 0x14133aa75: add rsi, rcx
    rsi = t263;

    // 0x14133aa78: sub rdi, rcx
    rdi = t264;

    // 0x14133aa7b: add rcx, rax
    rcx = t265;

    // 0x14133aa7e: mov r9, qword ptr [rbp - 0x48]
    r9 = v10676;

    // 0x14133aa86: add rsi, rdi
    rsi = v12157;

    // 0x14133aa89: add rcx, rdi
    rcx = v12173;

    // 0x14133aa8c: neg rcx
    rcx = t266;

    // 0x14133aa8f: mov r14, qword ptr [rbp - 0x148]
    r14 = v10901;

    // 0x14133aa9a: add rcx, rsi
    rcx = v12187;

    // 0x14133aaab: mov rax, qword ptr [rbp - 0x1b0]
    rax = v8790;

    // 0x14133aab2: mov rcx, qword ptr [rbp - 0x168]
    rcx = v9349;

    // 0x14133aab9: sub rax, rcx
    rax = t267;

    // 0x14133aabc: imul rax, r12
    rax = v12251;

    // 0x14133aac0: add rax, rcx
    rax = t268;

    // 0x14133aaca: mov rax, rdx
    rax = v12075;

    // 0x14133aacd: mov rcx, qword ptr [rbp - 0x170]
    rcx = v9332;

    // 0x14133aad4: sub rax, rcx
    rax = t269;

    // 0x14133aad7: imul rax, r12
    rax = v12286;

    // 0x14133aadb: add rax, rcx
    rax = t270;

    // 0x14133aae5: mov rax, qword ptr [rbp - 0x120]
    rax = v8803;

    // 0x14133aaec: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9366;

    // 0x14133aaf3: sub rax, rcx
    rax = t271;

    // 0x14133aaf6: imul rax, r12
    rax = v12321;

    // 0x14133aafa: add rax, rcx
    rax = t272;

    // 0x14133ab10: mov rax, qword ptr [rbp - 0x88]
    rax = v6303;

    // 0x14133ab17: mov rsi, qword ptr [rbp - 0x128]
    rsi = v7529;

    // 0x14133ab26: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v10122;

    // 0x14133ab47: mov r15, qword ptr [rbp - 0x80]
    r15 = v5885;

    // 0x14133ab4e: or rax, r14
    rax = v12426;

    // 0x14133ab54: or rax, rcx
    rax = v12433;

    // 0x14133ab57: or rax, rdx
    rax = v12442;

    // 0x14133ab64: imul rcx, rax
    rcx = v12456;

    // 0x14133ab72: mul rdx
    rax = v12462;

    // 0x14133ab75: add rdx, rcx
    rdx = v12458;

    // 0x14133ab92: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v8829;

    // 0x14133ab9d: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v8816;

    // 0x14133abab: add rdx, rsi
    rdx = v12505;

    // 0x14133abae: add rdx, rcx
    rdx = v12499;

    // 0x14133abbf: mov r8, r10
    r8 = v12091;

    // 0x14133abc2: mov rdx, r10
    rdx = v12091;

    // 0x14133abc5: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v8842;

    // 0x14133abcc: imul rdx, rsi
    rdx = v12556;

    // 0x14133abda: imul rax, rdx
    rax = t273;

    // 0x14133abe8: imul rcx, rdx
    rcx = t274;

    // 0x14133abec: add rax, rsi
    rax = t275;

    // 0x14133abef: mov rdx, rcx
    rdx = v12570;

    // 0x14133abf2: sub rdx, rsi
    rdx = t276;

    // 0x14133abf5: mov r10, qword ptr [rbp - 0x40]
    r10 = v11767;

    // 0x14133abf9: lea rsi, [rdx + r10]
    rsi = v12584;

    // 0x14133abfd: imul rsi, r13
    rsi = v12594;

    // 0x14133ac0e: mov r12, r15
    r12 = v12424;

    // 0x14133ac11: add rdi, rdx
    rdi = t277;

    // 0x14133ac14: sub rdi, rsi
    rdi = t278;

    // 0x14133ac21: add rdx, rdi
    rdx = t279;

    // 0x14133ac24: add rax, rsi
    rax = t280;

    // 0x14133ac27: sub rcx, rsi
    rcx = t281;

    // 0x14133ac2e: add rax, rdx
    rax = v12637;

    // 0x14133ac31: sub rcx, rdx
    rcx = v12645;

    // 0x14133ac38: add rcx, rax
    rcx = v12657;

    // 0x14133ac42: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8697;

    // 0x14133ac46: mov rcx, r10
    rcx = v12592;

    // 0x14133ac59: imul rax, r8
    rax = v12710;

    // 0x14133ac5d: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v10382;

    // 0x14133ac74: mov r15, qword ptr [rbp - 0x50]
    r15 = v10422;

    // 0x14133ac7c: mov r10, qword ptr [rbp - 0x138]
    r10 = v7942;

    // 0x14133ac83: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10837;

    // 0x14133ac8a: add rdx, r10
    rdx = t282;

    // 0x14133ac8d: sub rdx, rax
    rdx = t283;

    // 0x14133ac90: sub rdx, rcx
    rdx = v12760;

    // 0x14133ac93: mov rdi, rdx
    rdi = v12768;

    // 0x14133aca0: add rdx, rdi
    rdx = t284;

    // 0x14133aca6: add rax, rcx
    rax = v12788;

    // 0x14133acba: add rcx, rdx
    rcx = v12814;

    // 0x14133acfb: mov rdx, rsi
    rdx = v12696;

    // 0x14133ad0e: add rcx, rax
    rcx = v12893;

    // 0x14133ad22: mov rcx, qword ptr [rbp - 0x110]
    rcx = v9443;

    // 0x14133ad29: imul rax, rcx
    rax = t285;

    // 0x14133ad37: imul rdx, rcx
    rdx = t286;

    // 0x14133ad45: add rcx, rdx
    rcx = t287;

    // 0x14133ad48: imul rcx, r8
    rcx = v12936;

    // 0x14133ad4c: sub rdx, rcx
    rdx = t288;

    // 0x14133ad59: add rsi, rdx
    rsi = t289;

    // 0x14133ad5c: imul rsi, qword ptr [rbp - 0x58]
    rsi = v12958;

    // 0x14133ad61: sub rdx, rsi
    rdx = t290;

    // 0x14133ad6e: add rdi, rdx
    rdi = t291;

    // 0x14133ad75: sub rdx, rdi
    rdx = v12970;

    // 0x14133ad82: add r8, rdx
    r8 = t292;

    // 0x14133ad89: sub rdx, r8
    rdx = v12992;

    // 0x14133ad96: add r9, rdx
    r9 = t293;

    // 0x14133ad9d: add rax, r10
    rax = t294;

    // 0x14133ada0: add rax, rcx
    rax = t295;

    // 0x14133ada3: add rax, rsi
    rax = t296;

    // 0x14133ada6: add rax, rdi
    rax = v13052;

    // 0x14133ada9: add rax, r8
    rax = v13060;

    // 0x14133adac: add rax, r9
    rax = v13068;

    // 0x14133adb9: add rcx, rax
    rcx = t297;

    // 0x14133adbc: add rcx, rbx
    rcx = t298;

    // 0x14133adbf: mov r12, r11
    r12 = v11926;

    // 0x14133adc9: pop rbp
    rbp = v5858;

    // 0x14040fad4: mov rsp, r12
    rsp = v13102;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11941;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11274;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11965;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11523;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11989;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12054;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12217;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12129;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5490;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12263;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12298;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12333;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12677;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13136;

    // 0x14014ff7b: mov rax, rcx
    rax = v13130;

    // 0x14014ff88: mov r10, rsi
    r10 = v13264;

    // 0x14014ff8b: imul r10, r8
    r10 = t299;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13272;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t300;

    // 0x14014ff96: mov rcx, r10
    rcx = v13272;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t301;

    // 0x14014ff9d: shr rbx, cl
    rbx = t302;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13186;

    // 0x14014ffa3: xor rbx, r10
    rbx = t303;

    // 0x14014ffa6: imul rbx, r8
    rbx = t304;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t305;

    // 0x14014ffad: shl rax, 0x30
    rax = t306;

    // 0x14014ffb1: or rax, r9
    rax = t307;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t308;

    // 0x14014ffc9: neg rcx
    rcx = t309;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t310;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t311;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t312;

    // 0x14014fff8: imul rdx, rbx
    rdx = t313;

    // 0x140150003: sub r9, rdx
    r9 = t314;

    // 0x140150006: mov rdx, rax
    rdx = v13328;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t315;
    *(uint8_t*)0x7fff001fee4e = t316;
    *(uint8_t*)0x7fff001fee4d = t317;
    *(uint8_t*)0x7fff001fee4c = t318;
    *(uint8_t*)0x7fff001fee4b = t319;
    *(uint8_t*)0x7fff001fee4a = t320;
    *(uint8_t*)0x7fff001fee49 = t321;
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
    *(uint8_t*)0x7fff001fee77 = t322;
    *(uint8_t*)0x7fff001fee76 = t323;
    *(uint8_t*)0x7fff001fee75 = t324;
    *(uint8_t*)0x7fff001fee74 = t325;
    *(uint8_t*)0x7fff001fee73 = t326;
    *(uint8_t*)0x7fff001fee72 = t327;
    *(uint8_t*)0x7fff001fee71 = t328;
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
    *(uint8_t*)0x7fff001fee97 = t329;
    *(uint8_t*)0x7fff001fee96 = t330;
    *(uint8_t*)0x7fff001fee95 = t331;
    *(uint8_t*)0x7fff001fee94 = t332;
    *(uint8_t*)0x7fff001fee93 = t333;
    *(uint8_t*)0x7fff001fee92 = t334;
    *(uint8_t*)0x7fff001fee91 = t335;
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
    *(uint8_t*)0x7fff001feecf = t336;
    *(uint8_t*)0x7fff001feece = t337;
    *(uint8_t*)0x7fff001feecd = t338;
    *(uint8_t*)0x7fff001feecc = t339;
    *(uint8_t*)0x7fff001feecb = t340;
    *(uint8_t*)0x7fff001feeca = t341;
    *(uint8_t*)0x7fff001feec9 = t342;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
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
    *(uint8_t*)0x7fff001fef2f = t350;
    *(uint8_t*)0x7fff001fef2e = t351;
    *(uint8_t*)0x7fff001fef2d = t352;
    *(uint8_t*)0x7fff001fef2c = t353;
    *(uint8_t*)0x7fff001fef2b = t354;
    *(uint8_t*)0x7fff001fef2a = t355;
    *(uint8_t*)0x7fff001fef29 = t356;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t357;
    *(uint8_t*)0x7fff001fef3e = t358;
    *(uint8_t*)0x7fff001fef3d = t359;
    *(uint8_t*)0x7fff001fef3c = t360;
    *(uint8_t*)0x7fff001fef3b = t361;
    *(uint8_t*)0x7fff001fef3a = t362;
    *(uint8_t*)0x7fff001fef39 = t363;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t364;
    *(uint8_t*)0x7fff001fef46 = t365;
    *(uint8_t*)0x7fff001fef45 = t366;
    *(uint8_t*)0x7fff001fef44 = t367;
    *(uint8_t*)0x7fff001fef43 = t368;
    *(uint8_t*)0x7fff001fef42 = t369;
    *(uint8_t*)0x7fff001fef41 = t370;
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
    *(uint8_t*)0x7fff001fef67 = t371;
    *(uint8_t*)0x7fff001fef66 = t372;
    *(uint8_t*)0x7fff001fef65 = t373;
    *(uint8_t*)0x7fff001fef64 = t374;
    *(uint8_t*)0x7fff001fef63 = t375;
    *(uint8_t*)0x7fff001fef62 = t376;
    *(uint8_t*)0x7fff001fef61 = t377;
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
    *(uint8_t*)0x7fff001fef97 = t378;
    *(uint8_t*)0x7fff001fef96 = t379;
    *(uint8_t*)0x7fff001fef95 = t380;
    *(uint8_t*)0x7fff001fef94 = t381;
    *(uint8_t*)0x7fff001fef93 = t382;
    *(uint8_t*)0x7fff001fef92 = t383;
    *(uint8_t*)0x7fff001fef91 = t384;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t385;
    *(uint8_t*)0x7fff001fef9e = t386;
    *(uint8_t*)0x7fff001fef9d = t387;
    *(uint8_t*)0x7fff001fef9c = t388;
    *(uint8_t*)0x7fff001fef9b = t389;
    *(uint8_t*)0x7fff001fef9a = t390;
    *(uint8_t*)0x7fff001fef99 = t391;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t392;
    *(uint8_t*)0x7fff001fefb6 = t393;
    *(uint8_t*)0x7fff001fefb5 = t394;
    *(uint8_t*)0x7fff001fefb4 = t395;
    *(uint8_t*)0x7fff001fefb3 = t396;
    *(uint8_t*)0x7fff001fefb2 = t397;
    *(uint8_t*)0x7fff001fefb1 = t398;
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

    // 0x140402f66: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e165e7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e165f5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141e1660a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140e366de: push rbp
    *(uint8_t*)0x7fff001fee37 = t371;
    *(uint8_t*)0x7fff001fee36 = t372;
    *(uint8_t*)0x7fff001fee35 = t373;
    *(uint8_t*)0x7fff001fee34 = t374;
    *(uint8_t*)0x7fff001fee33 = t375;
    *(uint8_t*)0x7fff001fee32 = t376;
    *(uint8_t*)0x7fff001fee31 = t377;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e36709: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2811;

    // 0x140e36719: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xabf519fc779b5c1c;

    // 0x140e36720: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2841;

    // 0x140e3674b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2883;

    // 0x140e36770: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x140e36797: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x140e367ca: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3035;

    // 0x140e36807: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3164;

    // 0x140e3682f: cmp r15, r12
    *(bytes<0>*)<sym> = v2982;

    // 0x140e36836: cmp rdi, r12
    *(bytes<0>*)<sym> = v3052;

    // 0x140e36850: cmp r9, r11
    *(bytes<0>*)<sym> = v3190;

    // 0x140e36853: adc r10d, edx
    *(bytes<0>*)<sym> = t399;

    // 0x140e3685c: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e36869: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t400;
    *(uint8_t*)0x7fff001fee2e = t401;
    *(uint8_t*)0x7fff001fee2d = t402;
    *(uint8_t*)0x7fff001fee2c = t403;
    *(uint8_t*)0x7fff001fee2b = t404;
    *(uint8_t*)0x7fff001fee2a = t405;
    *(uint8_t*)0x7fff001fee29 = t406;
    *(uint64_t*)0x7fff001fee28 = v3347;

    // 0x140e36998: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x31c42e69fb269543;

    // 0x140e369b4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x62c94bc679440f06;

    // 0x140e36a64: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v3934;

    // 0x140e36ac9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfed0e3f1a7a72dca;

    // 0x140e36afe: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v4111;

    // 0x140e36b0f: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v4140;

    // 0x140e36b3f: cmp r12, rax
    *(bytes<0>*)<sym> = 0xdeceedc54f52af2a;

    // 0x140e36bfd: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t407;
    *(uint8_t*)0x7fff001feda6 = t408;
    *(uint8_t*)0x7fff001feda5 = t409;
    *(uint8_t*)0x7fff001feda4 = t410;
    *(uint8_t*)0x7fff001feda3 = t411;
    *(uint8_t*)0x7fff001feda2 = t412;
    *(uint8_t*)0x7fff001feda1 = t413;
    *(uint64_t*)0x7fff001feda0 = v4282;

    // 0x140e36c60: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4522;

    // 0x140e36c9f: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v4597;

    // 0x140e36cb6: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4512;

    // 0x140e36cc0: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4539;

    // 0x140e36d79: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4872;

    // 0x140e36d9e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4918;

    // 0x140e36dda: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4986;

    // 0x140e36de3: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t414;
    *(uint8_t*)0x7fff001fedee = t415;
    *(uint8_t*)0x7fff001feded = t416;
    *(uint8_t*)0x7fff001fedec = t417;
    *(uint8_t*)0x7fff001fedeb = t418;
    *(uint8_t*)0x7fff001fedea = t419;
    *(uint8_t*)0x7fff001fede9 = t420;
    *(uint64_t*)0x7fff001fede8 = v4999;

    // 0x140e36df4: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5014;

    // 0x140e36e03: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t421;
    *(uint8_t*)0x7fff001fedd6 = t422;
    *(uint8_t*)0x7fff001fedd5 = t423;
    *(uint8_t*)0x7fff001fedd4 = t424;
    *(uint8_t*)0x7fff001fedd3 = t425;
    *(uint8_t*)0x7fff001fedd2 = t426;
    *(uint8_t*)0x7fff001fedd1 = t427;
    *(uint64_t*)0x7fff001fedd0 = v5027;

    // 0x140e36e0f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t428;
    *(uint8_t*)0x7fff001fedbe = t429;
    *(uint8_t*)0x7fff001fedbd = t430;
    *(uint8_t*)0x7fff001fedbc = t431;
    *(uint8_t*)0x7fff001fedbb = t432;
    *(uint8_t*)0x7fff001fedba = t433;
    *(uint8_t*)0x7fff001fedb9 = t434;
    *(uint64_t*)0x7fff001fedb8 = v5040;

    // 0x140e36e1b: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5053;

    // 0x140e36e2e: mov qword ptr [r15 + rcx], r14
    *(uint8_t*)0x7fff001fed7f = t435;
    *(uint8_t*)0x7fff001fed7e = t436;
    *(uint8_t*)0x7fff001fed7d = t437;
    *(uint8_t*)0x7fff001fed7c = t438;
    *(uint8_t*)0x7fff001fed7b = t439;
    *(uint8_t*)0x7fff001fed7a = t440;
    *(uint8_t*)0x7fff001fed79 = t441;
    *(uint64_t*)0x7fff001fed78 = v5070;

    // 0x140e36e4c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x4bc052da9281183e;

    // 0x140e36e73: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5161;

    // 0x140e36eee: mov qword ptr [r12], r11
    *(uint64_t*)0x7fff001fee40 = v5310;

    // 0x140e36ef2: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t442;
    *(uint8_t*)0x7fff001fee4e = t443;
    *(uint8_t*)0x7fff001fee4d = t444;
    *(uint8_t*)0x7fff001fee4c = t445;
    *(uint8_t*)0x7fff001fee4b = t446;
    *(uint8_t*)0x7fff001fee4a = t447;
    *(uint8_t*)0x7fff001fee49 = t448;
    *(uint64_t*)0x7fff001fee48 = v5332;

    // 0x140e36f23: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t449;
    *(uint8_t*)0x7fff001fee76 = t450;
    *(uint8_t*)0x7fff001fee75 = t451;
    *(uint8_t*)0x7fff001fee74 = t452;
    *(uint8_t*)0x7fff001fee73 = t453;
    *(uint8_t*)0x7fff001fee72 = t454;
    *(uint8_t*)0x7fff001fee71 = t455;
    *(uint64_t*)0x7fff001fee70 = v5397;

    // 0x140e36f2c: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v5416;

    // 0x140e36f72: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t456;
    *(uint8_t*)0x7fff001fef46 = t457;
    *(uint8_t*)0x7fff001fef45 = t458;
    *(uint8_t*)0x7fff001fef44 = t459;
    *(uint8_t*)0x7fff001fef43 = t460;
    *(uint8_t*)0x7fff001fef42 = t461;
    *(uint8_t*)0x7fff001fef41 = t462;
    *(uint64_t*)0x7fff001fef40 = v5490;

    // 0x140e36fa2: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t463;
    *(uint8_t*)0x7fff001fefb6 = t464;
    *(uint8_t*)0x7fff001fefb5 = t465;
    *(uint8_t*)0x7fff001fefb4 = t466;
    *(uint8_t*)0x7fff001fefb3 = t467;
    *(uint8_t*)0x7fff001fefb2 = t468;
    *(uint8_t*)0x7fff001fefb1 = t469;
    *(uint64_t*)0x7fff001fefb0 = v5542;

    // 0x140e36ff3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v5624;

    // 0x140e37026: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v5677;

    // 0x141339710: push rbp
    *(uint8_t*)0x7fff001fee37 = t470;
    *(uint8_t*)0x7fff001fee36 = t471;
    *(uint8_t*)0x7fff001fee35 = t472;
    *(uint8_t*)0x7fff001fee34 = t473;
    *(uint8_t*)0x7fff001fee33 = t474;
    *(uint8_t*)0x7fff001fee32 = t475;
    *(uint8_t*)0x7fff001fee31 = t476;
    *(uint64_t*)0x7fff001fee30 = v5858;

    // 0x141339723: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v4984;

    // 0x141339741: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x83be6f68b2173ed9;

    // 0x141339748: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141339758: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x83be6f68b2173eda;

    // 0x14133975f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5940;

    // 0x14133976e: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5953;

    // 0x14133978d: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v5998;

    // 0x1413397c0: mov dword ptr [rbp - 0x10], edi
    *(uint32_t*)0x7fff001fee20 = 0x782f5;

    // 0x1413397c5: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x1e3000;

    // 0x1413397ea: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x782f5;

    // 0x14133981a: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v6190;

    // 0x14133981e: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x7d6ff;

    // 0x14133983e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x9b;
    *(uint8_t*)0x7fff001fedce = 0x5b;
    *(uint8_t*)0x7fff001fedcd = 0xa8;
    *(uint8_t*)0x7fff001fedcc = 0xf0;
    *(uint8_t*)0x7fff001fedcb = 0x5e;
    *(uint8_t*)0x7fff001fedca = 0xbe;
    *(uint8_t*)0x7fff001fedc9 = 0x30;
    *(uint64_t*)0x7fff001fedc8 = v6243;

    // 0x14133984c: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x5758a320bf1de83;

    // 0x14133984f: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14133985f: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x5758a320bf1de84;

    // 0x141339862: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0xac;
    *(uint8_t*)0x7fff001fedb6 = 0x21;
    *(uint8_t*)0x7fff001fedb5 = 0x68;
    *(uint8_t*)0x7fff001fedb4 = 0xd3;
    *(uint8_t*)0x7fff001fedb3 = 0x60;
    *(uint8_t*)0x7fff001fedb2 = 0x92;
    *(uint8_t*)0x7fff001fedb1 = 0x76;
    *(uint64_t*)0x7fff001fedb0 = v5885;

    // 0x141339869: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6303;

    // 0x14133988a: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x85;
    *(uint8_t*)0x7fff001fedc6 = 0x9f;
    *(uint8_t*)0x7fff001fedc5 = 0xfd;
    *(uint8_t*)0x7fff001fedc4 = 0xe3;
    *(uint8_t*)0x7fff001fedc3 = 0x8a;
    *(uint8_t*)0x7fff001fedc2 = 0x74;
    *(uint8_t*)0x7fff001fedc1 = 0x16;
    *(uint64_t*)0x7fff001fedc0 = v6327;

    // 0x1413398a7: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x64;
    *(uint8_t*)0x7fff001fedd6 = 0xa4;
    *(uint8_t*)0x7fff001fedd5 = 0xd7;
    *(uint8_t*)0x7fff001fedd4 = 0xe;
    *(uint8_t*)0x7fff001fedd3 = 0xa1;
    *(uint8_t*)0x7fff001fedd2 = 0x61;
    *(uint8_t*)0x7fff001fedd1 = 0xbd;
    *(uint64_t*)0x7fff001fedd0 = v6369;

    // 0x1413398b9: mov dword ptr [rbp - 0x20], r12d
    *(uint32_t*)0x7fff001fee10 = 0x1e3000;

    // 0x1413398bd: cmp eax, r12d
    *(bytes<0>*)<sym> = 0xa8;

    // 0x1413398d7: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413398fa: mov dword ptr [rbp - 0x30], r10d
    *(uint32_t*)0x7fff001fee00 = 0x6d6ea;

    // 0x1413398fe: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133991b: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6537;

    // 0x141339929: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6565;

    // 0x141339936: cmp eax, edx
    *(bytes<0>*)<sym> = 0xb0;

    // 0x14133994b: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133996e: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133998a: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v6711;

    // 0x14133999e: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v6741;

    // 0x1413399b7: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x1e3000;

    // 0x1413399cf: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x782f5;

    // 0x1413399f7: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x7d6ff;

    // 0x141339a1a: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v6902;

    // 0x141339a2e: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v6930;

    // 0x141339a41: cmp eax, r12d
    *(bytes<0>*)<sym> = 0xc0;

    // 0x141339a5a: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141339a76: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141339a95: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v7084;

    // 0x141339aa7: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v7112;

    // 0x141339ab4: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6760;

    // 0x141339aba: cmp eax, r12d
    *(bytes<0>*)<sym> = 0xc8;

    // 0x141339ad3: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141339aeb: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141339b06: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v7269;

    // 0x141339b18: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v7297;

    // 0x141339b27: cmp edi, r12d
    *(bytes<0>*)<sym> = 0xd0;

    // 0x141339b3d: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141339b60: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141339bc1: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xf29dbcab5d51163e;

    // 0x141339bd0: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0xf7;
    *(uint8_t*)0x7fff001fed74 = 0x80;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3;
    *(uint64_t*)0x7fff001fed70 = v7533;

    // 0x141339bde: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v7560;

    // 0x141339bf8: mov edi, eax
    *(bytes<0>*)<sym> = t477;

    // 0x141339bfa: and edi, ecx
    *(bytes<0>*)<sym> = t478;

    // 0x141339bfc: lea edx, [rax + 0x58]
    *(bytes<0>*)<sym> = t479;

    // 0x141339bff: and edx, ecx
    *(bytes<0>*)<sym> = t480;

    // 0x141339c04: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t481;
    *(uint8_t*)0x7fff001fed06 = t482;
    *(uint8_t*)0x7fff001fed05 = t483;
    *(uint8_t*)0x7fff001fed04 = t484;
    *(uint8_t*)0x7fff001fed03 = t485;
    *(uint8_t*)0x7fff001fed02 = t486;
    *(uint8_t*)0x7fff001fed01 = t487;
    *(uint64_t*)0x7fff001fed00 = v7577;

    // 0x141339c0f: mov r12d, r11d
    *(bytes<0>*)<sym> = t488;

    // 0x141339c12: and r12d, ecx
    *(bytes<0>*)<sym> = t489;

    // 0x141339c15: cmp edx, edi
    *(bytes<0>*)<sym> = t490;

    // 0x141339c17: adc r11d, 0
    *(bytes<0>*)<sym> = t491;

    // 0x141339c25: and edi, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x141339c2e: cmp edi, r12d
    *(bytes<0>*)<sym> = t493;

    // 0x141339c35: movzx edi, r11b
    *(bytes<0>*)<sym> = t494;
    *(bytes<0>*)<sym> = t495;

    // 0x141339c4d: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t496;
    *(uint8_t*)0x7fff001fed7e = t497;
    *(uint8_t*)0x7fff001fed7d = t498;
    *(uint8_t*)0x7fff001fed7c = t499;
    *(uint8_t*)0x7fff001fed7b = t500;
    *(uint8_t*)0x7fff001fed7a = t501;
    *(uint8_t*)0x7fff001fed79 = t502;
    *(uint64_t*)0x7fff001fed78 = v7720;

    // 0x141339c69: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v7759;

    // 0x141339c83: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0x1e3000;

    // 0x141339c9b: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x782f5;

    // 0x141339cc1: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x7d6ff;

    // 0x141339cf5: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v7942;

    // 0x141339d3c: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v8018;

    // 0x141339d4a: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v8045;

    // 0x141339d5b: cmp r12d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0xe0;

    // 0x141339d6f: cmp eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141339d8d: cmp dword ptr [rbp - 0x30], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141339e16: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x1f;
    *(uint8_t*)0x7fff001fec89 = 0xf0;
    *(uint64_t*)0x7fff001fec88 = v8314;

    // 0x141339e6c: mov qword ptr [rbp - 0x1b8], r14
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v8343;

    // 0x141339e99: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x40;
    *(uint8_t*)0x7fff001feca2 = 0x33;
    *(uint8_t*)0x7fff001feca1 = 0x7c;
    *(uint64_t*)0x7fff001feca0 = v8445;

    // 0x141339ea7: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v8472;

    // 0x141339eb2: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v8487;

    // 0x141339eb9: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7529;

    // 0x141339f10: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t503;
    *(uint8_t*)0x7fff001fee26 = t504;
    *(uint8_t*)0x7fff001fee25 = t505;
    *(uint8_t*)0x7fff001fee24 = t506;
    *(uint8_t*)0x7fff001fee23 = t507;
    *(uint8_t*)0x7fff001fee22 = t508;
    *(uint8_t*)0x7fff001fee21 = t509;
    *(uint64_t*)0x7fff001fee20 = v8572;

    // 0x141339f2b: cmp rdi, r12
    *(bytes<0>*)<sym> = t510;

    // 0x141339f2e: adc r8d, eax
    *(bytes<0>*)<sym> = t511;

    // 0x141339f34: cmp rdi, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x141339f3d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xfa;
    *(uint8_t*)0x7fff001fedfe = 0x56;
    *(uint8_t*)0x7fff001fedfd = 0xb9;
    *(uint8_t*)0x7fff001fedfc = 0x5e;
    *(uint8_t*)0x7fff001fedfb = 0x8e;
    *(uint8_t*)0x7fff001fedfa = 0xbd;
    *(uint8_t*)0x7fff001fedf9 = 0x20;
    *(uint64_t*)0x7fff001fedf8 = v8697;

    // 0x141339f45: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t512;
    *(uint8_t*)0x7fff001fed66 = t513;
    *(uint8_t*)0x7fff001fed65 = t514;
    *(uint8_t*)0x7fff001fed64 = t515;
    *(uint8_t*)0x7fff001fed63 = t516;
    *(uint8_t*)0x7fff001fed62 = t517;
    *(uint8_t*)0x7fff001fed61 = t518;
    *(uint64_t*)0x7fff001fed60 = v8710;

    // 0x141339f50: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t519;
    *(uint8_t*)0x7fff001fed46 = t520;
    *(uint8_t*)0x7fff001fed45 = t521;
    *(uint8_t*)0x7fff001fed44 = t522;
    *(uint8_t*)0x7fff001fed43 = t523;
    *(uint8_t*)0x7fff001fed42 = t524;
    *(uint8_t*)0x7fff001fed41 = t525;
    *(uint64_t*)0x7fff001fed40 = v8723;

    // 0x141339f5b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8736;

    // 0x141339f6a: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t526;
    *(uint8_t*)0x7fff001fecb6 = t527;
    *(uint8_t*)0x7fff001fecb5 = t528;
    *(uint8_t*)0x7fff001fecb4 = t529;
    *(uint8_t*)0x7fff001fecb3 = t530;
    *(uint8_t*)0x7fff001fecb2 = t531;
    *(uint8_t*)0x7fff001fecb1 = t532;
    *(uint64_t*)0x7fff001fecb0 = v8751;

    // 0x141339f78: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t533;
    *(uint8_t*)0x7fff001fec96 = t534;
    *(uint8_t*)0x7fff001fec95 = t535;
    *(uint8_t*)0x7fff001fec94 = t536;
    *(uint8_t*)0x7fff001fec93 = t537;
    *(uint8_t*)0x7fff001fec92 = t538;
    *(uint8_t*)0x7fff001fec91 = t539;
    *(uint64_t*)0x7fff001fec90 = v8764;

    // 0x141339f86: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t540;
    *(uint8_t*)0x7fff001fed4e = t541;
    *(uint8_t*)0x7fff001fed4d = t542;
    *(uint8_t*)0x7fff001fed4c = t543;
    *(uint8_t*)0x7fff001fed4b = t544;
    *(uint8_t*)0x7fff001fed4a = t545;
    *(uint8_t*)0x7fff001fed49 = t546;
    *(uint64_t*)0x7fff001fed48 = v8777;

    // 0x141339f94: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t547;
    *(uint8_t*)0x7fff001fec86 = t548;
    *(uint8_t*)0x7fff001fec85 = t549;
    *(uint8_t*)0x7fff001fec84 = t550;
    *(uint8_t*)0x7fff001fec83 = t551;
    *(uint8_t*)0x7fff001fec82 = t552;
    *(uint8_t*)0x7fff001fec81 = t553;
    *(uint64_t*)0x7fff001fec80 = v8790;

    // 0x141339fa2: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t554;
    *(uint8_t*)0x7fff001fed16 = t555;
    *(uint8_t*)0x7fff001fed15 = t556;
    *(uint8_t*)0x7fff001fed14 = t557;
    *(uint8_t*)0x7fff001fed13 = t558;
    *(uint8_t*)0x7fff001fed12 = t559;
    *(uint8_t*)0x7fff001fed11 = t560;
    *(uint64_t*)0x7fff001fed10 = v8803;

    // 0x141339fb0: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v8816;

    // 0x141339fbe: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v8829;

    // 0x141339fcc: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t561;
    *(uint8_t*)0x7fff001fec66 = t562;
    *(uint8_t*)0x7fff001fec65 = t563;
    *(uint8_t*)0x7fff001fec64 = t564;
    *(uint8_t*)0x7fff001fec63 = t565;
    *(uint8_t*)0x7fff001fec62 = t566;
    *(uint8_t*)0x7fff001fec61 = t567;
    *(uint64_t*)0x7fff001fec60 = v8842;

    // 0x141339fe8: mov dword ptr [rax + rdi], ecx
    *(uint8_t*)0x7fff001fee1b = t568;
    *(uint8_t*)0x7fff001fee1a = t569;
    *(uint8_t*)0x7fff001fee19 = t570;
    *(uint32_t*)0x7fff001fee18 = t571;

    // 0x141339ff5: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t572;
    *(uint8_t*)0x7fff001fec9e = t573;
    *(uint8_t*)0x7fff001fec9d = t574;
    *(uint8_t*)0x7fff001fec9c = t575;
    *(uint8_t*)0x7fff001fec9b = t576;
    *(uint8_t*)0x7fff001fec9a = t577;
    *(uint8_t*)0x7fff001fec99 = t578;
    *(uint64_t*)0x7fff001fec98 = v8877;

    // 0x14133a027: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x14;
    *(uint8_t*)0x7fff001fecd1 = 0xff;
    *(uint64_t*)0x7fff001fecd0 = v8935;

    // 0x14133a0e2: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t579;
    *(uint8_t*)0x7fff001fecde = t580;
    *(uint8_t*)0x7fff001fecdd = t581;
    *(uint8_t*)0x7fff001fecdc = t582;
    *(uint8_t*)0x7fff001fecdb = t583;
    *(uint8_t*)0x7fff001fecda = t584;
    *(uint8_t*)0x7fff001fecd9 = t585;
    *(uint64_t*)0x7fff001fecd8 = v8998;

    // 0x14133a152: mov qword ptr [r9 + r8], rcx
    *(uint8_t*)0x7fff001fee1f = 0x85;
    *(uint8_t*)0x7fff001fee1e = 0x9f;
    *(uint8_t*)0x7fff001fee1d = 0xfd;
    *(uint8_t*)0x7fff001fee1c = 0xe3;
    *(uint8_t*)0x7fff001fee1b = 0x8a;
    *(uint8_t*)0x7fff001fee1a = 0x74;
    *(uint8_t*)0x7fff001fee19 = 0x16;
    *(uint64_t*)0x7fff001fee18 = v9276;

    // 0x14133a16c: cmp r12, rcx
    *(bytes<0>*)<sym> = t586;

    // 0x14133a17b: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x85;
    *(uint8_t*)0x7fff001fecc6 = 0x9f;
    *(uint8_t*)0x7fff001fecc5 = 0xfd;
    *(uint8_t*)0x7fff001fecc4 = 0xe3;
    *(uint8_t*)0x7fff001fecc3 = 0x8a;
    *(uint8_t*)0x7fff001fecc2 = 0x74;
    *(uint8_t*)0x7fff001fecc1 = 0x16;
    *(uint64_t*)0x7fff001fecc0 = v9332;

    // 0x14133a194: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x85;
    *(uint8_t*)0x7fff001fecce = 0x9f;
    *(uint8_t*)0x7fff001feccd = 0xfd;
    *(uint8_t*)0x7fff001feccc = 0xe3;
    *(uint8_t*)0x7fff001feccb = 0x8a;
    *(uint8_t*)0x7fff001fecca = 0x74;
    *(uint8_t*)0x7fff001fecc9 = 0x16;
    *(uint64_t*)0x7fff001fecc8 = v9349;

    // 0x14133a1ad: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x85;
    *(uint8_t*)0x7fff001fed36 = 0x9f;
    *(uint8_t*)0x7fff001fed35 = 0xfd;
    *(uint8_t*)0x7fff001fed34 = 0xe3;
    *(uint8_t*)0x7fff001fed33 = 0x8a;
    *(uint8_t*)0x7fff001fed32 = 0x74;
    *(uint8_t*)0x7fff001fed31 = 0x16;
    *(uint64_t*)0x7fff001fed30 = v9366;

    // 0x14133a1c6: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x85;
    *(uint8_t*)0x7fff001fed6e = 0x9f;
    *(uint8_t*)0x7fff001fed6d = 0xfd;
    *(uint8_t*)0x7fff001fed6c = 0xe3;
    *(uint8_t*)0x7fff001fed6b = 0x8a;
    *(uint8_t*)0x7fff001fed6a = 0x74;
    *(uint8_t*)0x7fff001fed69 = 0x16;
    *(uint64_t*)0x7fff001fed68 = v9383;

    // 0x14133a1fc: and r9d, esi
    *(bytes<0>*)<sym> = t587;

    // 0x14133a1ff: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t588;
    *(uint8_t*)0x7fff001fed26 = t589;
    *(uint8_t*)0x7fff001fed25 = t590;
    *(uint8_t*)0x7fff001fed24 = t591;
    *(uint8_t*)0x7fff001fed23 = t592;
    *(uint8_t*)0x7fff001fed22 = t593;
    *(uint8_t*)0x7fff001fed21 = t594;
    *(uint64_t*)0x7fff001fed20 = v9443;

    // 0x14133a257: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v9548;

    // 0x14133a2aa: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x85;
    *(uint8_t*)0x7fff001fed96 = 0x9f;
    *(uint8_t*)0x7fff001fed95 = 0xfd;
    *(uint8_t*)0x7fff001fed94 = 0xe3;
    *(uint8_t*)0x7fff001fed93 = 0x8a;
    *(uint8_t*)0x7fff001fed92 = 0x74;
    *(uint8_t*)0x7fff001fed91 = 0x16;
    *(uint64_t*)0x7fff001fed90 = v9629;

    // 0x14133a2c3: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9646;

    // 0x14133a31b: mov qword ptr [r14 + rcx], r15
    *(uint8_t*)0x5f = 0x0;
    *(uint8_t*)0x5e = 0x0;
    *(uint8_t*)0x5d = 0x0;
    *(uint8_t*)0x5c = 0x0;
    *(uint8_t*)0x5b = 0x0;
    *(uint8_t*)0x5a = 0x0;
    *(uint8_t*)0x59 = 0x0;
    *(uint64_t*)0x58 = v9646;

    // 0x14133a383: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9849;

    // 0x14133a391: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x2c;
    *(uint8_t*)0x7fff001fed2e = 0x25;
    *(uint8_t*)0x7fff001fed2d = 0x73;
    *(uint8_t*)0x7fff001fed2c = 0x6f;
    *(uint8_t*)0x7fff001fed2b = 0x6c;
    *(uint8_t*)0x7fff001fed2a = 0xdd;
    *(uint8_t*)0x7fff001fed29 = 0xd2;
    *(uint64_t*)0x7fff001fed28 = v9878;

    // 0x14133a434: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10071;

    // 0x14133a44e: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xa6;
    *(uint8_t*)0x7fff001fed8e = 0xfb;
    *(uint8_t*)0x7fff001fed8d = 0xc;
    *(uint8_t*)0x7fff001fed8c = 0xd0;
    *(uint8_t*)0x7fff001fed8b = 0xce;
    *(uint8_t*)0x7fff001fed8a = 0x77;
    *(uint8_t*)0x7fff001fed89 = 0x67;
    *(uint64_t*)0x7fff001fed88 = v10104;

    // 0x14133a45b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10122;

    // 0x14133a49e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x9b;
    *(uint8_t*)0x7fff001fed9e = 0x40;
    *(uint8_t*)0x7fff001fed9d = 0xa2;
    *(uint8_t*)0x7fff001fed9c = 0xd2;
    *(uint8_t*)0x7fff001fed9b = 0x57;
    *(uint8_t*)0x7fff001fed9a = 0xf3;
    *(uint8_t*)0x7fff001fed99 = 0xcf;
    *(uint64_t*)0x7fff001fed98 = v10197;

    // 0x14133a4f4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x4e;
    *(uint8_t*)0x7fff001feda6 = 0x1e;
    *(uint8_t*)0x7fff001feda5 = 0xe6;
    *(uint8_t*)0x7fff001feda4 = 0xf3;
    *(uint8_t*)0x7fff001feda3 = 0x3b;
    *(uint8_t*)0x7fff001feda2 = 0x29;
    *(uint8_t*)0x7fff001feda1 = 0x75;
    *(uint64_t*)0x7fff001feda0 = v10302;

    // 0x14133a501: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x14133a536: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x4f;
    *(uint8_t*)0x7fff001fed56 = 0xc6;
    *(uint8_t*)0x7fff001fed55 = 0x43;
    *(uint8_t*)0x7fff001fed54 = 0x32;
    *(uint8_t*)0x7fff001fed53 = 0x63;
    *(uint8_t*)0x7fff001fed52 = 0x9f;
    *(uint8_t*)0x7fff001fed51 = 0x43;
    *(uint64_t*)0x7fff001fed50 = v10382;

    // 0x14133a556: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10422;

    // 0x14133a630: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10676;

    // 0x14133a67e: cmp r11, rcx
    *(bytes<0>*)<sym> = t595;

    // 0x14133a6b4: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t596;
    *(uint8_t*)0x7fff001fed86 = t597;
    *(uint8_t*)0x7fff001fed85 = t598;
    *(uint8_t*)0x7fff001fed84 = t599;
    *(uint8_t*)0x7fff001fed83 = t600;
    *(uint8_t*)0x7fff001fed82 = t601;
    *(uint8_t*)0x7fff001fed81 = t602;
    *(uint64_t*)0x7fff001fed80 = v10837;

    // 0x14133a6ff: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t603;
    *(uint8_t*)0x7fff001fece6 = t604;
    *(uint8_t*)0x7fff001fece5 = t605;
    *(uint8_t*)0x7fff001fece4 = t606;
    *(uint8_t*)0x7fff001fece3 = t607;
    *(uint8_t*)0x7fff001fece2 = t608;
    *(uint8_t*)0x7fff001fece1 = t609;
    *(uint64_t*)0x7fff001fece0 = v10954;

    // 0x14133a70e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10975;

    // 0x14133a772: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11044;

    // 0x14133a79e: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = t610;
    *(uint8_t*)0x7fff001fecf6 = t611;
    *(uint8_t*)0x7fff001fecf5 = t612;
    *(uint8_t*)0x7fff001fecf4 = t613;
    *(uint8_t*)0x7fff001fecf3 = t614;
    *(uint8_t*)0x7fff001fecf2 = t615;
    *(uint8_t*)0x7fff001fecf1 = t616;
    *(uint64_t*)0x7fff001fecf0 = v11159;

    // 0x14133a7ea: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v10901;

    // 0x14133a80c: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x16;

    // 0x14133a81c: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11340;

    // 0x14133a846: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x60;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint64_t*)0x7fff001fee00 = v11399;

    // 0x14133a85f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t617;
    *(uint8_t*)0x7fff001fee26 = t618;
    *(uint8_t*)0x7fff001fee25 = t619;
    *(uint8_t*)0x7fff001fee24 = t620;
    *(uint8_t*)0x7fff001fee23 = t621;
    *(uint8_t*)0x7fff001fee22 = t622;
    *(uint8_t*)0x7fff001fee21 = t623;
    *(uint64_t*)0x7fff001fee20 = v11434;

    // 0x14133a87a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v11463;

    // 0x14133a88a: or eax, r14d
    *(bytes<0>*)<sym> = t624;

    // 0x14133a88d: lea r9d, [r14 + r13]
    *(bytes<0>*)<sym> = t624;

    // 0x14133a8ad: and edi, ecx
    *(bytes<0>*)<sym> = t625;

    // 0x14133a8cc: lea ebx, [r10 + rdx]
    *(bytes<0>*)<sym> = t626;

    // 0x14133a8d0: or r10d, edx
    *(bytes<0>*)<sym> = t626;

    // 0x14133a8d5: cmp eax, edi
    *(bytes<0>*)<sym> = t627;

    // 0x14133a8dc: cmp r9d, edi
    *(bytes<0>*)<sym> = t627;

    // 0x14133a8e2: add ebx, ecx
    *(bytes<0>*)<sym> = t628;

    // 0x14133a8e6: and edi, r8d
    *(bytes<0>*)<sym> = t629;

    // 0x14133a8e9: sub ebx, r10d
    *(bytes<0>*)<sym> = t630;

    // 0x14133a8ec: sub ebx, eax
    *(bytes<0>*)<sym> = t631;

    // 0x14133a8ee: and r8d, ebx
    *(bytes<0>*)<sym> = t632;

    // 0x14133a905: cmp r11d, edi
    *(bytes<0>*)<sym> = t633;

    // 0x14133a90c: add edx, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x14133a90e: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t635;

    // 0x14133a91c: cmp r8d, edi
    *(bytes<0>*)<sym> = t636;

    // 0x14133a931: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11767;

    // 0x14133a94d: mov qword ptr [r8 + rdi], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11786;

    // 0x14133a951: add r10d, eax
    *(bytes<0>*)<sym> = t637;

    // 0x14133a954: neg r10d
    *(bytes<0>*)<sym> = t638;

    // 0x14133a957: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t639;

    // 0x14133a97f: movzx eax, sil
    *(bytes<0>*)<sym> = t640;
    *(bytes<0>*)<sym> = t641;

    // 0x14133a9b7: mov qword ptr [r11], rbx
    *(uint8_t*)0x7fff001fee47 = t642;
    *(uint8_t*)0x7fff001fee46 = t643;
    *(uint8_t*)0x7fff001fee45 = t644;
    *(uint8_t*)0x7fff001fee44 = t645;
    *(uint8_t*)0x7fff001fee43 = t646;
    *(uint8_t*)0x7fff001fee42 = t647;
    *(uint8_t*)0x7fff001fee41 = t648;
    *(uint64_t*)0x7fff001fee40 = v11928;

    // 0x14133a9c1: mov qword ptr [r11 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t649;
    *(uint8_t*)0x7fff001fee4e = t650;
    *(uint8_t*)0x7fff001fee4d = t651;
    *(uint8_t*)0x7fff001fee4c = t652;
    *(uint8_t*)0x7fff001fee4b = t653;
    *(uint8_t*)0x7fff001fee4a = t654;
    *(uint8_t*)0x7fff001fee49 = t655;
    *(uint64_t*)0x7fff001fee48 = v11941;

    // 0x14133a9c5: mov qword ptr [r11 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t656;
    *(uint8_t*)0x7fff001fee76 = t657;
    *(uint8_t*)0x7fff001fee75 = t658;
    *(uint8_t*)0x7fff001fee74 = t659;
    *(uint8_t*)0x7fff001fee73 = t660;
    *(uint8_t*)0x7fff001fee72 = t661;
    *(uint8_t*)0x7fff001fee71 = t662;
    *(uint64_t*)0x7fff001fee70 = v11274;

    // 0x14133a9cd: mov qword ptr [r11 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v11965;

    // 0x14133a9d1: mov qword ptr [r11 + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t663;
    *(uint8_t*)0x7fff001fee96 = t664;
    *(uint8_t*)0x7fff001fee95 = t665;
    *(uint8_t*)0x7fff001fee94 = t666;
    *(uint8_t*)0x7fff001fee93 = t667;
    *(uint8_t*)0x7fff001fee92 = t668;
    *(uint8_t*)0x7fff001fee91 = t669;
    *(uint64_t*)0x7fff001fee90 = v11523;

    // 0x14133a9d9: mov qword ptr [r11 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t670;
    *(uint8_t*)0x7fff001feece = t671;
    *(uint8_t*)0x7fff001feecd = t672;
    *(uint8_t*)0x7fff001feecc = t673;
    *(uint8_t*)0x7fff001feecb = t674;
    *(uint8_t*)0x7fff001feeca = t675;
    *(uint8_t*)0x7fff001feec9 = t676;
    *(uint64_t*)0x7fff001feec8 = v11989;

    // 0x14133a9e4: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v12002;

    // 0x14133aa0e: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t677;
    *(uint8_t*)0x7fff001fef2e = t678;
    *(uint8_t*)0x7fff001fef2d = t679;
    *(uint8_t*)0x7fff001fef2c = t680;
    *(uint8_t*)0x7fff001fef2b = t681;
    *(uint8_t*)0x7fff001fef2a = t682;
    *(uint8_t*)0x7fff001fef29 = t683;
    *(uint64_t*)0x7fff001fef28 = v12054;

    // 0x14133aa9d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t684;
    *(uint8_t*)0x7fff001fef36 = t685;
    *(uint8_t*)0x7fff001fef35 = t686;
    *(uint8_t*)0x7fff001fef34 = t687;
    *(uint8_t*)0x7fff001fef33 = t688;
    *(uint8_t*)0x7fff001fef32 = t689;
    *(uint8_t*)0x7fff001fef31 = t690;
    *(uint64_t*)0x7fff001fef30 = v12217;

    // 0x14133aaa4: mov qword ptr [r11 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t691;
    *(uint8_t*)0x7fff001fef3e = t692;
    *(uint8_t*)0x7fff001fef3d = t693;
    *(uint8_t*)0x7fff001fef3c = t694;
    *(uint8_t*)0x7fff001fef3b = t695;
    *(uint8_t*)0x7fff001fef3a = t696;
    *(uint8_t*)0x7fff001fef39 = t697;
    *(uint64_t*)0x7fff001fef38 = v12129;

    // 0x14133aac3: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t698;
    *(uint8_t*)0x7fff001fef66 = t699;
    *(uint8_t*)0x7fff001fef65 = t700;
    *(uint8_t*)0x7fff001fef64 = t701;
    *(uint8_t*)0x7fff001fef63 = t702;
    *(uint8_t*)0x7fff001fef62 = t703;
    *(uint8_t*)0x7fff001fef61 = t704;
    *(uint64_t*)0x7fff001fef60 = v12263;

    // 0x14133aade: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t705;
    *(uint8_t*)0x7fff001fef96 = t706;
    *(uint8_t*)0x7fff001fef95 = t707;
    *(uint8_t*)0x7fff001fef94 = t708;
    *(uint8_t*)0x7fff001fef93 = t709;
    *(uint8_t*)0x7fff001fef92 = t710;
    *(uint8_t*)0x7fff001fef91 = t711;
    *(uint64_t*)0x7fff001fef90 = v12298;

    // 0x14133aafd: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t712;
    *(uint8_t*)0x7fff001fef9e = t713;
    *(uint8_t*)0x7fff001fef9d = t714;
    *(uint8_t*)0x7fff001fef9c = t715;
    *(uint8_t*)0x7fff001fef9b = t716;
    *(uint8_t*)0x7fff001fef9a = t717;
    *(uint8_t*)0x7fff001fef99 = t718;
    *(uint64_t*)0x7fff001fef98 = v12333;

    // 0x14133abb1: mov qword ptr [r11 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v12509;

    // 0x14133abb8: mov qword ptr [r11 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v12522;

    // 0x14133ac3b: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t719;
    *(uint8_t*)0x7fff001fefb6 = t720;
    *(uint8_t*)0x7fff001fefb5 = t721;
    *(uint8_t*)0x7fff001fefb4 = t722;
    *(uint8_t*)0x7fff001fefb3 = t723;
    *(uint8_t*)0x7fff001fefb2 = t724;
    *(uint8_t*)0x7fff001fefb1 = t725;
    *(uint64_t*)0x7fff001fefb0 = v12677;

    // 0x14133acbd: mov qword ptr [r11 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12818;

    // 0x14133acde: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v12848;

    // 0x14133ad11: mov qword ptr [r11 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v12901;

    // 0x14040fad7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xfa;
    *(uint64_t*)0x7fff001fee38 = 0x14040fadc;

    // 0x14040fae4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xfa;
    *(uint64_t*)0x7fff001feff8 = 0x14040fae8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t726;
    *(uint8_t*)0x7fff001feff6 = t727;
    *(uint8_t*)0x7fff001feff5 = t728;
    *(uint8_t*)0x7fff001feff4 = t729;
    *(uint8_t*)0x7fff001feff3 = t730;
    *(uint8_t*)0x7fff001feff2 = t731;
    *(uint8_t*)0x7fff001feff1 = t732;
    *(uint64_t*)0x7fff001feff0 = v13142;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t733;
    *(uint8_t*)0x7fff001fefee = t734;
    *(uint8_t*)0x7fff001fefed = t735;
    *(uint8_t*)0x7fff001fefec = t736;
    *(uint8_t*)0x7fff001fefeb = t737;
    *(uint8_t*)0x7fff001fefea = t738;
    *(uint8_t*)0x7fff001fefe9 = t739;
    *(uint64_t*)0x7fff001fefe8 = v13150;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t740;
    *(uint8_t*)0x7fff001fefe6 = t741;
    *(uint8_t*)0x7fff001fefe5 = t742;
    *(uint8_t*)0x7fff001fefe4 = t743;
    *(uint8_t*)0x7fff001fefe3 = t744;
    *(uint8_t*)0x7fff001fefe2 = t745;
    *(uint8_t*)0x7fff001fefe1 = t746;
    *(uint64_t*)0x7fff001fefe0 = v13182;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t747;
    *(uint8_t*)0x7fff001fefde = t748;
    *(uint8_t*)0x7fff001fefdd = t749;
    *(uint8_t*)0x7fff001fefdc = t750;
    *(uint8_t*)0x7fff001fefdb = t751;
    *(uint8_t*)0x7fff001fefda = t752;
    *(uint8_t*)0x7fff001fefd9 = t753;
    *(uint64_t*)0x7fff001fefd8 = v13180;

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
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;
```
