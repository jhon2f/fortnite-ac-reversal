# Devirtualized pseudocode — chain bdll_1803cbeae

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cbeae` |
| seed | `0xb4dfbc0486254101` |
| insns_emulated | `4000` |
| expected_insns | `1661` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8d302f593a2b3643` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1581 |
| raw mem_writes | 5926 |
| stmts after lifting | 7507 |
| constant-only writes before fold | 6337 |
| constant-only writes after fold  | 6337 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 5650 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8d302f593a2b3645
```

## CSE common sub-expressions

```
    t1 = (v2984 - v2792)
    t2 = (v3086 + v3058)
    t3 = (v3403 - v2792)
    t4 = (v3086 + v3416)
    t5 = (v2859 + v2792)
    t6 = (v3459 + v3467)
    t7 = (v3505 * v3490)
    t8 = (v3933 ^ v3931)
    t9 = (v3935 * v3931)
   t10 = (v3946 >> 0x3c)
   t11 = (v3955 >> 0x20)
   t12 = (v3957 >> (zext<64>(extract<7:0>(v3948)) & 0x3f))
   t13 = (v3973 ^ v3971)
   t14 = (v3975 * v3971)
   t15 = (v3986 >> 0x3c)
   t16 = (v3995 >> 0x20)
   t17 = (v3997 >> (zext<64>(extract<7:0>(v3988)) & 0x3f))
   t18 = (v3964 ^ v3942)
   t19 = (v4011 * v3931)
   t20 = (v4004 ^ v3982)
   t21 = (v4022 * v3971)
   t22 = (v4018 ^ v4029)
   t23 = (v4040 ^ v4033)
   t24 = (v4062 ^ v4049)
   t25 = (v4064 * v4049)
   t26 = (v4075 >> 0x3c)
   t27 = (v4084 >> 0x20)
   t28 = (v4086 >> (zext<64>(extract<7:0>(v4077)) & 0x3f))
   t29 = (v4093 ^ v4071)
   t30 = (v4100 * v4049)
   t31 = (v4107 ^ v4029)
   t32 = (v4118 ^ v4111)
   t33 = (v4120 | v4042)
   t34 = concat(0x0, ((v4139 == 1) ? 0x1 : 0x0))
   t35 = (v4145 ^ v4143)
   t36 = (v4147 * v4143)
   t37 = (v4158 >> 0x3c)
   t38 = (v4167 >> 0x20)
   t39 = (v4169 >> (zext<64>(extract<7:0>(v4160)) & 0x3f))
   t40 = (v4176 ^ v4154)
   t41 = (v4183 * v4143)
   t42 = (v4190 ^ v4029)
   t43 = concat(0x0, ((v4209 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v4215)
   t45 = (v4227 ^ v4225)
   t46 = (v4231 * v4225)
   t47 = (v4242 >> 0x3c)
   t48 = (v4251 >> 0x20)
   t49 = (v4253 >> (zext<64>(extract<7:0>(v4244)) & 0x3f))
   t50 = (v4269 ^ v4267)
   t51 = (v4271 * v4267)
   t52 = (v4282 >> 0x3c)
   t53 = (v4291 >> 0x20)
   t54 = (v4293 >> (zext<64>(extract<7:0>(v4284)) & 0x3f))
   t55 = (v4260 ^ v4238)
   t56 = (v4307 * v4225)
   t57 = (v4300 ^ v4278)
   t58 = (v4318 * v4267)
   t59 = (v4325 ^ v4314)
   t60 = (v4336 ^ v4329)
   t61 = (v4358 ^ v4345)
   t62 = (v4360 * v4345)
   t63 = (v4371 >> 0x3c)
   t64 = (v4380 >> 0x20)
   t65 = (v4382 >> (zext<64>(extract<7:0>(v4373)) & 0x3f))
   t66 = (v4389 ^ v4367)
   t67 = (v4396 * v4345)
   t68 = (v4403 ^ v4314)
   t69 = (v4425 ^ v4418)
   t70 = (v4427 | v4338)
   t71 = concat(0x0, ((v4453 == 1) ? 0x1 : 0x0))
   t72 = (v4459 ^ v4457)
   t73 = (v4461 * v4457)
   t74 = (v4472 >> 0x3c)
   t75 = (v4481 >> 0x20)
   t76 = (v4483 >> (zext<64>(extract<7:0>(v4474)) & 0x3f))
   t77 = (v4490 ^ v4468)
   t78 = (v4497 * v4457)
   t79 = (v4504 ^ v4314)
   t80 = concat(0x0, ((v4523 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v4529)
   t82 = (v3503 * v5186)
   t83 = (v5188 + v5192)
   t84 = (v5194 * v4434)
   t85 = (v5217 * v5186)
   t86 = (v5219 - v5213)
   t87 = (v5231 + v5223)
   t88 = (v5347 * v4530)
   t89 = (v5372 * v4434)
   t90 = (v5380 + v2234)
   t91 = (v5349 + v5213)
   t92 = (v5192 - v5411)
   t93 = (v5623 - v5186)
   t94 = (v5539 + v5642)
   t95 = (v8226 * v3490)
   t96 = (v8232 + v8228)
   t97 = (v8234 + v2782)
   t98 = (v8253 + 0xffffffffffffff60)
   t99 = (v8263 + 0xfffffffffffffef8)
  t100 = (v8255 - v8279)
  t101 = (v8281 - v8246)
  t102 = (v8271 - v8279)
  t103 = (v8297 - v8246)
  t104 = (v8313 + v3511)
  t105 = (v8343 + v8353)
  t106 = (v8429 & v8425)
  t107 = (0x50 + v8427)
  t108 = (v8438 & v8425)
  t109 = (v8427 >> 0x28)
  t110 = zext<?>(v8484)
  t111 = (v8485 << 0x28)
  t112 = (v8497 | v8451)
  t113 = (v8504 >> 0x2c)
  t114 = (v8576 - v8569)
  t115 = (v8586 + v8578)
  t116 = (v8639 + v8588)
  t117 = (v8670 - v8668)
  t118 = (v8672 + v8661)
  t119 = (v8680 - v8569)
  t120 = (v8710 - v8698)
  t121 = (v8730 + v8726)
  t122 = (v8569 + v8668)
  t123 = (v8758 + v8728)
  t124 = zext<?>(v9227)
  t125 = zext<?>(v9232)
  t126 = zext<?>(v9240)
  t127 = zext<?>(v9249)
  t128 = zext<?>(v9254)
  t129 = zext<?>(v9265)
  t130 = zext<?>(v9273)
  t131 = zext<?>(v9285)
  t132 = concat(0x0, (((~(v9302) & ~(v9306)) == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v9310)
  t134 = zext<?>(v9321)
  t135 = concat(extract<63:16>(v9311), (extract<15:0>(v9310) - zext<?>(v9331)))
  t136 = zext<?>(v9345)
  t137 = zext<?>(v9348)
  t138 = zext<?>(v9356)
  t139 = zext<?>(v9364)
  t140 = zext<?>(v9372)
  t141 = concat(extract<63:8>(v9274), ((v9385 == 1) ? 0x1 : 0x0))
  t142 = concat(0x0, ((((~(v9302) & ~(v9306)) == 1) ? 0x1 : 0x0) & ((v9385 == 1) ? 0x1 : 0x0)))
  t143 = concat(0x0, (((((~(v9302) & ~(v9306)) == 1) ? 0x1 : 0x0) & ((v9385 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9372)))
  t144 = concat(0x0, ((((((~(v9302) & ~(v9306)) == 1) ? 0x1 : 0x0) & ((v9385 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9372)) - zext<?>(v9406)))
  t145 = zext<?>(v9421)
  t146 = zext<?>(v9424)
  t147 = zext<?>(v9434)
  t148 = zext<?>(v9442)
  t149 = (v9478 + v9470)
  t150 = (v9470 + v3416)
  t151 = (v9461 + v2792)
  t152 = (v9516 + v9524)
  t153 = zext<?>(v9540)
  t154 = zext<?>(v9545)
  t155 = zext<?>(v9555)
  t156 = concat(extract<63:16>(v9556), (extract<15:0>(v9555) + zext<?>(v9565)))
  t157 = zext<?>(v9579)
  t158 = zext<?>(v9587)
  t159 = zext<?>(v9595)
  t160 = zext<?>(v9603)
  t161 = zext<?>(v9611)
  t162 = concat(extract<63:8>(v9612), (extract<7:0>(v9611) + zext<?>(v9621)))
  t163 = zext<?>(v9635)
  t164 = zext<?>(v9644)
  t165 = zext<?>(v9647)
  t166 = zext<?>(v9655)
  t167 = (v9672 ^ v9670)
  t168 = (v9674 * v9670)
  t169 = (v9685 >> 0x3c)
  t170 = (v9694 >> 0x20)
  t171 = (v9696 >> (zext<64>(extract<7:0>(v9687)) & 0x3f))
  t172 = (v9703 ^ v9681)
  t173 = (v9710 * v9670)
  t174 = (v9717 ^ v4314)
  t175 = (v9752 * v9760)
  t176 = (v9762 + v5435)
  t177 = (v9774 * v9760)
  t178 = (v9780 + v9728)
  t179 = (v9782 + v9776)
  t180 = (v9790 * v4530)
  t181 = (v9766 + v9798)
  t182 = (v9776 - v9798)
  t183 = (v9889 + v9850)
  t184 = (v9869 + v9850)
  t185 = (v9903 - v9899)
  t186 = (v9959 + v9911)
  t187 = (v9850 + v9980)
  t188 = (v9991 - v9899)
  t189 = (v9993 - v9987)
  t190 = (v10009 + v10001)
  t191 = (v9899 + v9987)
  t192 = (v9842 + v10019)
  t193 = (v10029 - v10019)
  t194 = (v10093 + v10045)
  t195 = (v10132 + v10114)
  t196 = (v10134 - v9899)
  t197 = (v10142 - v9987)
  t198 = (v10196 + v10188)
  t199 = zext<?>(v10233)
  t200 = (v10243 | 0x3f)
  t201 = -(v10245)
  t202 = (v10252 + v10234)
  t203 = (v10260 + 0x3f)
  t204 = (v10234 + 0x3f)
  t205 = concat(0x0, ((v10293 == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v10309)
  t207 = (v10268 & v10318)
  t208 = (v10310 << 0x28)
  t209 = (v10320 - v10334)
  t210 = (v10336 + v10327)
  t211 = (v10493 + v3490)
  t212 = (v10511 - v10507)
  t213 = (v10503 - v10507)
  t214 = (v10485 - v10507)
  t215 = (v10495 + v10507)
  t216 = (v10521 - v10545)
  t217 = (v10557 - v10545)
  t218 = (v10537 + v10545)
  t219 = (v10597 + v10589)
  t220 = (v10696 * v9656)
  t221 = (v10712 | v10674)
  t222 = (v10714 * v10704)
  t223 = (v10698 - v10721)
  t224 = (v10755 - v10751)
  t225 = (v10818 - v10816)
  t226 = (v10851 * v9656)
  t227 = (v10853 + v10721)
  t228 = (v10733 + v8511)
  t229 = (v10857 + v10751)
  t230 = (v10865 - v10751)
  t231 = (v10873 + v10773)
  t232 = (v10881 - v10773)
  t233 = (v11064 + v9721)
  t234 = (v11074 * v10630)
  t235 = (v11066 + v11078)
  t236 = (v11082 * v10985)
  t237 = (v11078 - v11090)
  t238 = (v11102 + v11094)
  t239 = (v9980 + v11094)
  t240 = (v11118 - v11114)
  t241 = (v11134 + v11126)
  t242 = (v11094 + v10114)
  t243 = (v11144 - v11114)
  t244 = (v11174 + v11166)
  t245 = (v11184 * v11076)
  t246 = (v11186 + v5435)
  t247 = (v11190 + v11090)
  t248 = (v11198 + v11114)
  t249 = (v11222 + v11214)
  t250 = (v11257 * v11259)
  t251 = (v11265 + v11261)
  t252 = (v11267 * v10985)
  t253 = (v11261 - v11275)
  t254 = (v11287 + v11279)
  t255 = (v11279 - v11297)
  t256 = (v11309 + v11301)
  t257 = (v11301 - v11319)
  t258 = (v11331 + v11323)
  t259 = (v11355 + v11353)
  t260 = (v11377 + v11369)
  t261 = (v11275 + v5384)
  t262 = (v11391 + v11297)
  t263 = (v11399 + v11319)
  t264 = (v11431 + v10212)
  t265 = (v11447 + v11439)
  t266 = extract<63:56>(v2059)
  t267 = extract<55:48>(v2059)
  t268 = extract<47:40>(v2059)
  t269 = extract<39:32>(v2059)
  t270 = extract<31:24>(v2059)
  t271 = extract<23:16>(v2059)
  t272 = extract<15:8>(v2059)
  t273 = extract<63:56>(v2050)
  t274 = extract<55:48>(v2050)
  t275 = extract<47:40>(v2050)
  t276 = extract<39:32>(v2050)
  t277 = extract<31:24>(v2050)
  t278 = extract<23:16>(v2050)
  t279 = extract<15:8>(v2050)
  t280 = extract<63:56>(v2056)
  t281 = extract<55:48>(v2056)
  t282 = extract<47:40>(v2056)
  t283 = extract<39:32>(v2056)
  t284 = extract<31:24>(v2056)
  t285 = extract<23:16>(v2056)
  t286 = extract<15:8>(v2056)
  t287 = extract<63:56>(v2048)
  t288 = extract<55:48>(v2048)
  t289 = extract<47:40>(v2048)
  t290 = extract<39:32>(v2048)
  t291 = extract<31:24>(v2048)
  t292 = extract<23:16>(v2048)
  t293 = extract<15:8>(v2048)
  t294 = extract<63:56>(v2049)
  t295 = extract<55:48>(v2049)
  t296 = extract<47:40>(v2049)
  t297 = extract<39:32>(v2049)
  t298 = extract<31:24>(v2049)
  t299 = extract<23:16>(v2049)
  t300 = extract<15:8>(v2049)
  t301 = extract<63:56>(v2055)
  t302 = extract<55:48>(v2055)
  t303 = extract<47:40>(v2055)
  t304 = extract<39:32>(v2055)
  t305 = extract<31:24>(v2055)
  t306 = extract<23:16>(v2055)
  t307 = extract<15:8>(v2055)
  t308 = extract<63:56>(v2054)
  t309 = extract<55:48>(v2054)
  t310 = extract<47:40>(v2054)
  t311 = extract<39:32>(v2054)
  t312 = extract<31:24>(v2054)
  t313 = extract<23:16>(v2054)
  t314 = extract<15:8>(v2054)
  t315 = extract<63:56>(v2051)
  t316 = extract<55:48>(v2051)
  t317 = extract<47:40>(v2051)
  t318 = extract<39:32>(v2051)
  t319 = extract<31:24>(v2051)
  t320 = extract<23:16>(v2051)
  t321 = extract<15:8>(v2051)
  t322 = extract<63:56>(v2247)
  t323 = extract<55:48>(v2247)
  t324 = extract<47:40>(v2247)
  t325 = extract<39:32>(v2247)
  t326 = extract<31:24>(v2247)
  t327 = extract<23:16>(v2247)
  t328 = extract<15:8>(v2247)
  t329 = extract<63:56>(v2058)
  t330 = extract<55:48>(v2058)
  t331 = extract<47:40>(v2058)
  t332 = extract<39:32>(v2058)
  t333 = extract<31:24>(v2058)
  t334 = extract<23:16>(v2058)
  t335 = extract<15:8>(v2058)
  t336 = extract<63:56>(v2053)
  t337 = extract<55:48>(v2053)
  t338 = extract<47:40>(v2053)
  t339 = extract<39:32>(v2053)
  t340 = extract<31:24>(v2053)
  t341 = extract<23:16>(v2053)
  t342 = extract<15:8>(v2053)
  t343 = extract<63:56>(v2057)
  t344 = extract<55:48>(v2057)
  t345 = extract<47:40>(v2057)
  t346 = extract<39:32>(v2057)
  t347 = extract<31:24>(v2057)
  t348 = extract<23:16>(v2057)
  t349 = extract<15:8>(v2057)
  t350 = extract<63:56>(v3058)
  t351 = extract<55:48>(v3058)
  t352 = extract<47:40>(v3058)
  t353 = extract<39:32>(v3058)
  t354 = extract<31:24>(v3058)
  t355 = extract<23:16>(v3058)
  t356 = extract<15:8>(v3058)
  t357 = extract<63:56>(v2792)
  t358 = extract<55:48>(v2792)
  t359 = extract<47:40>(v2792)
  t360 = extract<39:32>(v2792)
  t361 = extract<31:24>(v2792)
  t362 = extract<23:16>(v2792)
  t363 = extract<15:8>(v2792)
  t364 = extract<63:56>(v3416)
  t365 = extract<55:48>(v3416)
  t366 = extract<47:40>(v3416)
  t367 = extract<39:32>(v3416)
  t368 = extract<31:24>(v3416)
  t369 = extract<23:16>(v3416)
  t370 = extract<15:8>(v3416)
  t371 = extract<63:56>(v3471)
  t372 = extract<55:48>(v3471)
  t373 = extract<47:40>(v3471)
  t374 = extract<39:32>(v3471)
  t375 = extract<31:24>(v3471)
  t376 = extract<23:16>(v3471)
  t377 = extract<15:8>(v3471)
  t378 = extract<63:56>(v3490)
  t379 = extract<55:48>(v3490)
  t380 = extract<47:40>(v3490)
  t381 = extract<39:32>(v3490)
  t382 = extract<31:24>(v3490)
  t383 = extract<23:16>(v3490)
  t384 = extract<15:8>(v3490)
  t385 = extract<63:56>(v3511)
  t386 = extract<55:48>(v3511)
  t387 = extract<47:40>(v3511)
  t388 = extract<39:32>(v3511)
  t389 = extract<31:24>(v3511)
  t390 = extract<23:16>(v3511)
  t391 = extract<15:8>(v3511)
  t392 = (v4194 - v4201)
  t393 = (extract<31:0>(v4213) & extract<31:0>(v4141))
  t394 = extract<63:56>(v4229)
  t395 = extract<55:48>(v4229)
  t396 = extract<47:40>(v4229)
  t397 = extract<39:32>(v4229)
  t398 = extract<31:24>(v4229)
  t399 = extract<23:16>(v4229)
  t400 = extract<15:8>(v4229)
  t401 = extract<63:56>(v4314)
  t402 = extract<55:48>(v4314)
  t403 = extract<47:40>(v4314)
  t404 = extract<39:32>(v4314)
  t405 = extract<31:24>(v4314)
  t406 = extract<23:16>(v4314)
  t407 = extract<15:8>(v4314)
  t408 = (v4508 - v4515)
  t409 = (extract<31:0>(v4527) & extract<31:0>(v4455))
  t410 = extract<63:56>(v4530)
  t411 = extract<55:48>(v4530)
  t412 = extract<47:40>(v4530)
  t413 = extract<39:32>(v4530)
  t414 = extract<31:24>(v4529)
  t415 = extract<23:16>(v4529)
  t416 = extract<15:8>(v4529)
  t417 = extract<63:56>(v4434)
  t418 = extract<55:48>(v4434)
  t419 = extract<47:40>(v4434)
  t420 = extract<39:32>(v4434)
  t421 = extract<31:24>(v4215)
  t422 = extract<23:16>(v4215)
  t423 = extract<15:8>(v4215)
  t424 = extract<63:56>(v5353)
  t425 = extract<55:48>(v5353)
  t426 = extract<47:40>(v5353)
  t427 = extract<39:32>(v5353)
  t428 = extract<31:24>(v5353)
  t429 = extract<23:16>(v5353)
  t430 = extract<15:8>(v5353)
  t431 = extract<63:56>(v5384)
  t432 = extract<55:48>(v5384)
  t433 = extract<47:40>(v5384)
  t434 = extract<39:32>(v5384)
  t435 = extract<31:24>(v5384)
  t436 = extract<23:16>(v5384)
  t437 = extract<15:8>(v5384)
  t438 = extract<63:56>(v5403)
  t439 = extract<55:48>(v5403)
  t440 = extract<47:40>(v5403)
  t441 = extract<39:32>(v5403)
  t442 = extract<31:24>(v5403)
  t443 = extract<23:16>(v5403)
  t444 = extract<15:8>(v5403)
  t445 = extract<63:56>(v5448)
  t446 = extract<55:48>(v5448)
  t447 = extract<47:40>(v5448)
  t448 = extract<39:32>(v5448)
  t449 = extract<31:24>(v5448)
  t450 = extract<23:16>(v5448)
  t451 = extract<15:8>(v5448)
  t452 = extract<63:56>(v5461)
  t453 = extract<55:48>(v5461)
  t454 = extract<47:40>(v5461)
  t455 = extract<39:32>(v5461)
  t456 = extract<31:24>(v5461)
  t457 = extract<23:16>(v5461)
  t458 = extract<15:8>(v5461)
  t459 = extract<63:56>(v5474)
  t460 = extract<55:48>(v5474)
  t461 = extract<47:40>(v5474)
  t462 = extract<39:32>(v5474)
  t463 = extract<31:24>(v5474)
  t464 = extract<23:16>(v5474)
  t465 = extract<15:8>(v5474)
  t466 = extract<63:56>(v5500)
  t467 = extract<55:48>(v5500)
  t468 = extract<47:40>(v5500)
  t469 = extract<39:32>(v5500)
  t470 = extract<31:24>(v5500)
  t471 = extract<23:16>(v5500)
  t472 = extract<15:8>(v5500)
  t473 = extract<63:56>(v5623)
  t474 = extract<55:48>(v5623)
  t475 = extract<47:40>(v5623)
  t476 = extract<39:32>(v5623)
  t477 = extract<31:24>(v5623)
  t478 = extract<23:16>(v5623)
  t479 = extract<15:8>(v5623)
  t480 = extract<63:56>(v5642)
  t481 = extract<55:48>(v5642)
  t482 = extract<47:40>(v5642)
  t483 = extract<39:32>(v5642)
  t484 = extract<31:24>(v5642)
  t485 = extract<23:16>(v5642)
  t486 = extract<15:8>(v5642)
  t487 = extract<63:56>(v5661)
  t488 = extract<55:48>(v5661)
  t489 = extract<47:40>(v5661)
  t490 = extract<39:32>(v5661)
  t491 = extract<31:24>(v5661)
  t492 = extract<23:16>(v5661)
  t493 = extract<15:8>(v5661)
  t494 = extract<63:56>(v8438)
  t495 = extract<55:48>(v8438)
  t496 = extract<47:40>(v8438)
  t497 = extract<39:32>(v8438)
  t498 = extract<31:24>(v8438)
  t499 = extract<23:16>(v8438)
  t500 = extract<15:8>(v8438)
  t501 = (v8451 - v8431)
  t502 = (extract<31:0>(v8458) + zext<?>(v8467))
  t503 = extract<63:56>(v8511)
  t504 = extract<55:48>(v8511)
  t505 = extract<47:40>(v8511)
  t506 = extract<39:32>(v8511)
  t507 = extract<31:24>(v8511)
  t508 = extract<23:16>(v8511)
  t509 = extract<15:8>(v8511)
  t510 = concat(v8534, v8535, v8536, v9220)
  t511 = (0xf3 & v9227)
  t512 = (v9232 + v9232)
  t513 = extract<31:0>((v9228 + v8495))
  t514 = (v9249 - v9240)
  t515 = (v9249 & 0x1fff)
  t516 = (v9254 & 0x1fff)
  t517 = (v9227 >> 0xd)
  t518 = (0xf3 - extract<15:0>(v9265))
  t519 = (v9285 + extract<31:0>(v9308))
  t520 = (v9310 & 0x1fff)
  t521 = (extract<15:0>(v9265) - extract<15:0>(v9273))
  t522 = extract<31:0>(v9337)
  t523 = (extract<31:0>(v9337) << 0xd)
  t524 = (v9348 | v9273)
  t525 = (v9345 & 0x1fff)
  t526 = (v9227 >> 0x1a)
  t527 = (extract<15:0>(v9321) - extract<15:0>(v9364))
  t528 = ((((((~(v9302) & ~(v9306)) == 1) ? 0x1 : 0x0) & ((v9385 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9372)) - zext<?>(v9406))
  t529 = zext<?>(v9420)
  t530 = (v9421 << 0x1a)
  t531 = (v9356 & 0x3ffffff)
  t532 = (v9434 | v9424)
  t533 = extract<31:24>(v9442)
  t534 = extract<23:16>(v9442)
  t535 = extract<15:8>(v9442)
  t536 = extract<31:0>((0x1 + v9538))
  t537 = (v9540 & 0x1fff)
  t538 = (v9442 >> 0xd)
  t539 = (extract<15:0>(v9545) - 0x1)
  t540 = (v9540 | extract<31:0>(v9571))
  t541 = (extract<31:0>(v9571) << 0xd)
  t542 = (v9587 | v9545)
  t543 = (v9579 & 0x1fff)
  t544 = (v9442 >> 0x1a)
  t545 = (extract<15:0>(v9603) - 0x1)
  t546 = (v9595 & 0x3ffffff)
  t547 = (extract<7:0>(v9611) + zext<?>(v9621))
  t548 = zext<?>(v9643)
  t549 = (v9644 << 0x1a)
  t550 = (v9635 | v9647)
  t551 = extract<31:24>(v9655)
  t552 = extract<23:16>(v9655)
  t553 = extract<15:8>(v9655)
  t554 = extract<63:56>(v9721)
  t555 = extract<55:48>(v9721)
  t556 = extract<47:40>(v9721)
  t557 = extract<39:32>(v9721)
  t558 = extract<31:24>(v9721)
  t559 = extract<23:16>(v9721)
  t560 = extract<15:8>(v9721)
  t561 = extract<63:56>(v10212)
  t562 = extract<55:48>(v10212)
  t563 = extract<47:40>(v10212)
  t564 = extract<39:32>(v10212)
  t565 = extract<31:24>(v10212)
  t566 = extract<23:16>(v10212)
  t567 = extract<15:8>(v10212)
  t568 = extract<31:0>(v8438)
  t569 = (v10276 - 0x3f)
  t570 = (v10276 - v10268)
  t571 = (extract<31:0>(v10299) - zext<?>(v10303))
  t572 = extract<63:56>(v10220)
  t573 = extract<55:48>(v10220)
  t574 = extract<47:40>(v10220)
  t575 = extract<39:32>(v10220)
  t576 = extract<31:24>(v10220)
  t577 = extract<23:16>(v10220)
  t578 = extract<15:8>(v10220)
  t579 = extract<63:56>(v10356)
  t580 = extract<55:48>(v10356)
  t581 = extract<47:40>(v10356)
  t582 = extract<39:32>(v10356)
  t583 = extract<31:24>(v10356)
  t584 = extract<23:16>(v10356)
  t585 = extract<15:8>(v10356)
  t586 = extract<63:56>(v10611)
  t587 = extract<55:48>(v10611)
  t588 = extract<47:40>(v10611)
  t589 = extract<39:32>(v10611)
  t590 = extract<31:24>(v10611)
  t591 = extract<23:16>(v10611)
  t592 = extract<15:8>(v10611)
  t593 = extract<63:56>(v10832)
  t594 = extract<55:48>(v10832)
  t595 = extract<47:40>(v10832)
  t596 = extract<39:32>(v10832)
  t597 = extract<31:24>(v10832)
  t598 = extract<23:16>(v10832)
  t599 = extract<15:8>(v10832)
  t600 = extract<63:56>(v10909)
  t601 = extract<55:48>(v10909)
  t602 = extract<47:40>(v10909)
  t603 = extract<39:32>(v10909)
  t604 = extract<31:24>(v10909)
  t605 = extract<23:16>(v10909)
  t606 = extract<15:8>(v10909)
  t607 = extract<63:56>(v10928)
  t608 = extract<55:48>(v10928)
  t609 = extract<47:40>(v10928)
  t610 = extract<39:32>(v10928)
  t611 = extract<31:24>(v10928)
  t612 = extract<23:16>(v10928)
  t613 = extract<15:8>(v10928)
  t614 = extract<63:56>(v11238)
  t615 = extract<55:48>(v11238)
  t616 = extract<47:40>(v11238)
  t617 = extract<39:32>(v11238)
  t618 = extract<31:24>(v11238)
  t619 = extract<23:16>(v11238)
  t620 = extract<15:8>(v11238)
  t621 = extract<63:56>(v11505)
  t622 = extract<55:48>(v11505)
  t623 = extract<47:40>(v11505)
  t624 = extract<39:32>(v11505)
  t625 = extract<31:24>(v11505)
  t626 = extract<23:16>(v11505)
  t627 = extract<15:8>(v11505)
  t628 = extract<63:56>(v11509)
  t629 = extract<55:48>(v11509)
  t630 = extract<47:40>(v11509)
  t631 = extract<39:32>(v11509)
  t632 = extract<31:24>(v11509)
  t633 = extract<23:16>(v11509)
  t634 = extract<15:8>(v11509)
  t635 = extract<63:56>(v11525)
  t636 = extract<55:48>(v11525)
  t637 = extract<47:40>(v11525)
  t638 = extract<39:32>(v11525)
  t639 = extract<31:24>(v11525)
  t640 = extract<23:16>(v11525)
  t641 = extract<15:8>(v11525)
  t642 = extract<63:56>(v11483)
  t643 = extract<55:48>(v11483)
  t644 = extract<47:40>(v11483)
  t645 = extract<39:32>(v11483)
  t646 = extract<31:24>(v11483)
  t647 = extract<23:16>(v11483)
  t648 = extract<15:8>(v11483)
  t649 = extract<63:56>(v11517)
  t650 = extract<55:48>(v11517)
  t651 = extract<47:40>(v11517)
  t652 = extract<39:32>(v11517)
  t653 = extract<31:24>(v11517)
  t654 = extract<23:16>(v11517)
  t655 = extract<15:8>(v11517)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18155e236: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180203588: mov rbp, rsp
    rbp = v2770;

    // 0x180203592: mov r15, qword ptr [r12 + 0x120]
    r15 = v2058;

    // 0x18020359a: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1802035a9: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1802035cb: mov rdi, rax
    rdi = v2815;

    // 0x1802035ce: xor rdi, rsi
    rdi = v2817;

    // 0x1802035d5: mov rcx, rdi
    rcx = v2828;

    // 0x1802035dc: mov rdx, rdi
    rdx = v2828;

    // 0x180203604: mov r8, rax
    r8 = v2815;

    // 0x180203607: xor r8, rdi
    r8 = v2877;

    // 0x18020360e: mov rcx, r8
    rcx = v2888;

    // 0x180203615: mov rsi, r8
    rsi = v2888;

    // 0x180203633: mov r8, rax
    r8 = v2815;

    // 0x180203636: xor r8, rdi
    r8 = v2935;

    // 0x18020363d: mov rcx, r8
    rcx = v2946;

    // 0x180203644: mov r9, r8
    r9 = v2946;

    // 0x180203686: xor rax, rdi
    rax = v3020;

    // 0x18020368d: mov rcx, rax
    rcx = v3029;

    // 0x180203694: mov r8, rax
    r8 = v3029;

    // 0x18020369e: sub r11, r15
    r11 = t1;

    // 0x1802036d2: mov r9, rbx
    r9 = v2811;

    // 0x180203729: lea rdx, [rax + r11]
    rdx = t2;

    // 0x180203752: mov rdi, r14
    rdi = v2807;

    // 0x18020378c: sub rcx, r15
    rcx = t3;

    // 0x180203796: add rax, rcx
    rax = t4;

    // 0x180203799: sub rax, rdx
    rax = v3435;

    // 0x18020379c: add r13, r15
    r13 = t5;

    // 0x18020379f: add r13, rdx
    r13 = v3451;

    // 0x1802037a2: imul rax, rsi
    rax = v3443;

    // 0x1802037a6: add r13, rax
    r13 = t6;

    // 0x1802037ad: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1802037ca: imul rax, rcx
    rax = t7;

    // 0x1802037ce: mov r15, rax
    r15 = v3507;

    // 0x1802037e7: mov r13, qword ptr [rbp - 0x98]
    r13 = v2794;

    // 0x1802037fc: mov rdi, rcx
    rdi = v3545;

    // 0x1802037ff: mov r9, rcx
    r9 = v3545;

    // 0x180203802: xor rdi, rsi
    rdi = v3547;

    // 0x180203809: mov rcx, rdi
    rcx = v3560;

    // 0x180203810: mov rdx, rdi
    rdx = v3560;

    // 0x180203827: mov r8, r9
    r8 = v3551;

    // 0x18020382a: mov r10, r9
    r10 = v3551;

    // 0x18020382d: xor r8, rdi
    r8 = v3596;

    // 0x180203834: mov rcx, r8
    rcx = v3609;

    // 0x18020383b: mov r9, r8
    r9 = v3609;

    // 0x180203850: mov r11, r9
    r11 = v3649;

    // 0x18020385d: mov r8, r10
    r8 = v3600;

    // 0x180203860: mov r9, r10
    r9 = v3600;

    // 0x18020386a: xor r8, rdi
    r8 = v3655;

    // 0x180203871: mov rcx, r8
    rcx = v3679;

    // 0x180203878: mov rsi, r8
    rsi = v3679;

    // 0x18020388f: xor r9, r8
    r9 = v3715;

    // 0x180203896: mov rcx, r9
    rcx = v3724;

    // 0x18020389d: mov r10, r9
    r10 = v3724;

    // 0x180203917: or rsi, rcx
    rsi = v3848;

    // 0x180203930: mov r8, r15
    r8 = v3511;

    // 0x180203933: xor r8, rdi
    r8 = t8;

    // 0x180203936: imul r8, rdi
    r8 = t9;

    // 0x18020393a: mov rcx, r8
    rcx = v3942;

    // 0x18020393d: shr rcx, 0x3c
    rcx = t10;

    // 0x180203941: mov rsi, r8
    rsi = v3942;

    // 0x180203944: shr rsi, 0x20
    rsi = t11;

    // 0x180203948: shr rsi, cl
    rsi = t12;

    // 0x180203955: mov r10, r15
    r10 = v3511;

    // 0x180203958: xor r10, r9
    r10 = t13;

    // 0x18020395b: imul r10, r9
    r10 = t14;

    // 0x18020395f: mov rcx, r10
    rcx = v3982;

    // 0x180203962: shr rcx, 0x3c
    rcx = t15;

    // 0x180203966: mov rdx, r10
    rdx = v3982;

    // 0x180203969: shr rdx, 0x20
    rdx = t16;

    // 0x18020396d: shr rdx, cl
    rdx = t17;

    // 0x180203970: xor rsi, r8
    rsi = t18;

    // 0x180203973: imul rsi, rdi
    rsi = t19;

    // 0x180203977: xor rdx, r10
    rdx = t20;

    // 0x18020397a: imul rdx, r9
    rdx = t21;

    // 0x18020397e: xor rsi, rdx
    rsi = t22;

    // 0x18020398b: xor rdi, rsi
    rdi = t23;

    // 0x18020399f: mov r8, r15
    r8 = v3511;

    // 0x1802039a2: xor r8, rsi
    r8 = t24;

    // 0x1802039a5: imul r8, rsi
    r8 = t25;

    // 0x1802039a9: mov rcx, r8
    rcx = v4071;

    // 0x1802039ac: shr rcx, 0x3c
    rcx = t26;

    // 0x1802039b0: mov r9, r8
    r9 = v4071;

    // 0x1802039b3: shr r9, 0x20
    r9 = t27;

    // 0x1802039b7: shr r9, cl
    r9 = t28;

    // 0x1802039ba: xor r9, r8
    r9 = t29;

    // 0x1802039bd: imul r9, rsi
    r9 = t30;

    // 0x1802039c1: xor r9, rdx
    r9 = t31;

    // 0x1802039ce: xor rcx, r9
    rcx = t32;

    // 0x1802039d3: or rcx, rdi
    rcx = t33;

    // 0x1802039d6: sete sil
    rsi = t34;

    // 0x1802039e4: mov r8, r15
    r8 = v3511;

    // 0x1802039e7: xor r8, rdi
    r8 = t35;

    // 0x1802039ea: imul r8, rdi
    r8 = t36;

    // 0x1802039ee: mov rcx, r8
    rcx = v4154;

    // 0x1802039f1: shr rcx, 0x3c
    rcx = t37;

    // 0x1802039f5: mov r9, r8
    r9 = v4154;

    // 0x1802039f8: shr r9, 0x20
    r9 = t38;

    // 0x1802039fc: shr r9, cl
    r9 = t39;

    // 0x1802039ff: xor r9, r8
    r9 = t40;

    // 0x180203a02: imul r9, rdi
    r9 = t41;

    // 0x180203a06: xor r9, rdx
    r9 = t42;

    // 0x180203a1c: sete r11b
    r11 = t43;

    // 0x180203a20: and r11d, esi
    r11 = t44;

    // 0x180203a23: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180203a35: mov rsi, rax
    rsi = v4223;

    // 0x180203a38: mov r10, rax
    r10 = v4223;

    // 0x180203a3b: xor rsi, rdx
    rsi = t45;

    // 0x180203a3e: imul rsi, rdx
    rsi = t46;

    // 0x180203a42: mov rcx, rsi
    rcx = v4238;

    // 0x180203a45: shr rcx, 0x3c
    rcx = t47;

    // 0x180203a49: mov rax, rsi
    rax = v4238;

    // 0x180203a4c: shr rax, 0x20
    rax = t48;

    // 0x180203a50: shr rax, cl
    rax = t49;

    // 0x180203a5d: mov r8, r10
    r8 = v4229;

    // 0x180203a60: xor r8, rdi
    r8 = t50;

    // 0x180203a63: imul r8, rdi
    r8 = t51;

    // 0x180203a67: mov rcx, r8
    rcx = v4278;

    // 0x180203a6a: shr rcx, 0x3c
    rcx = t52;

    // 0x180203a6e: mov r9, r8
    r9 = v4278;

    // 0x180203a71: shr r9, 0x20
    r9 = t53;

    // 0x180203a75: shr r9, cl
    r9 = t54;

    // 0x180203a78: xor rax, rsi
    rax = t55;

    // 0x180203a7b: imul rax, rdx
    rax = t56;

    // 0x180203a7f: xor r9, r8
    r9 = t57;

    // 0x180203a82: imul r9, rdi
    r9 = t58;

    // 0x180203a86: xor r9, rax
    r9 = t59;

    // 0x180203a93: xor rsi, r9
    rsi = t60;

    // 0x180203aa7: mov rdi, r10
    rdi = v4229;

    // 0x180203aaa: xor rdi, rdx
    rdi = t61;

    // 0x180203aad: imul rdi, rdx
    rdi = t62;

    // 0x180203ab1: mov rcx, rdi
    rcx = v4367;

    // 0x180203ab4: shr rcx, 0x3c
    rcx = t63;

    // 0x180203ab8: mov r8, rdi
    r8 = v4367;

    // 0x180203abb: shr r8, 0x20
    r8 = t64;

    // 0x180203abf: shr r8, cl
    r8 = t65;

    // 0x180203ac2: xor r8, rdi
    r8 = t66;

    // 0x180203ac5: imul r8, rdx
    r8 = t67;

    // 0x180203ad0: xor r8, rax
    r8 = t68;

    // 0x180203add: xor rcx, r8
    rcx = t69;

    // 0x180203ae0: or r11, qword ptr [rbp - 0x10]
    r11 = v4216;

    // 0x180203ae6: or rcx, rsi
    rcx = t70;

    // 0x180203ae9: sete dl
    rdx = t71;

    // 0x180203af6: mov rdi, r10
    rdi = v4229;

    // 0x180203af9: xor rdi, rsi
    rdi = t72;

    // 0x180203afc: imul rdi, rsi
    rdi = t73;

    // 0x180203b00: mov rcx, rdi
    rcx = v4468;

    // 0x180203b03: shr rcx, 0x3c
    rcx = t74;

    // 0x180203b07: mov r8, rdi
    r8 = v4468;

    // 0x180203b0a: shr r8, 0x20
    r8 = t75;

    // 0x180203b0e: shr r8, cl
    r8 = t76;

    // 0x180203b11: xor r8, rdi
    r8 = t77;

    // 0x180203b14: imul r8, rsi
    r8 = t78;

    // 0x180203b18: xor r8, rax
    r8 = t79;

    // 0x180203b2d: sete al
    rax = t80;

    // 0x180203b30: and eax, edx
    rax = t81;

    // 0x180203b40: mov rdi, r13
    rdi = v3543;

    // 0x180203b43: xor rdi, rsi
    rdi = v4548;

    // 0x180203b4a: mov rcx, rdi
    rcx = v4559;

    // 0x180203b51: mov rdx, rdi
    rdx = v4559;

    // 0x180203b65: mov r9, r13
    r9 = v3543;

    // 0x180203b68: xor r9, r8
    r9 = v4588;

    // 0x180203b6f: mov rcx, r9
    rcx = v4599;

    // 0x180203b76: mov rax, r9
    rax = v4599;

    // 0x180203ba8: mov rdi, r13
    rdi = v3543;

    // 0x180203bab: xor rdi, rdx
    rdi = v4666;

    // 0x180203bb2: mov rcx, rdi
    rcx = v4677;

    // 0x180203bb9: mov r8, rdi
    r8 = v4677;

    // 0x180203be4: mov r9, qword ptr [rbp - 0x50]
    r9 = v3390;

    // 0x180203c02: xor r13, rsi
    r13 = v4775;

    // 0x180203c09: mov rcx, r13
    rcx = v4784;

    // 0x180203c10: mov r8, r13
    r8 = v4784;

    // 0x180203c5d: mov rdi, rcx
    rdi = v4872;

    // 0x180203c60: mov r10, rcx
    r10 = v4872;

    // 0x180203c63: xor rdi, rsi
    rdi = v4874;

    // 0x180203c6a: mov rcx, rdi
    rcx = v4887;

    // 0x180203c71: mov rdx, rdi
    rdx = v4887;

    // 0x180203c88: mov r8, r10
    r8 = v4878;

    // 0x180203c8b: xor r8, rdi
    r8 = v4923;

    // 0x180203c92: mov rcx, r8
    rcx = v4934;

    // 0x180203c99: mov rbx, r8
    rbx = v4934;

    // 0x180203cbb: mov rdi, r10
    rdi = v4878;

    // 0x180203cc5: xor rdi, rsi
    rdi = v4985;

    // 0x180203ccc: mov rcx, rdi
    rcx = v5007;

    // 0x180203cd3: mov r8, rdi
    r8 = v5007;

    // 0x180203d15: mov rdi, r10
    rdi = v4878;

    // 0x180203d18: xor rdi, rsi
    rdi = v5090;

    // 0x180203d1f: mov rcx, rdi
    rcx = v5101;

    // 0x180203d26: mov r8, rdi
    r8 = v5101;

    // 0x180203d47: mov r10, qword ptr [rbp - 0x48]
    r10 = v3530;

    // 0x180203d4e: mov rax, qword ptr [rbp - 0x40]
    rax = v2807;

    // 0x180203d5d: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3490;

    // 0x180203d64: imul r14, rbx
    r14 = t82;

    // 0x180203d72: add r14, r8
    r14 = t83;

    // 0x180203d7c: imul r14, r11
    r14 = t84;

    // 0x180203d8a: imul rdx, rbx
    rdx = t85;

    // 0x180203d8e: sub rdx, r14
    rdx = t86;

    // 0x180203d9b: add rsi, rdx
    rsi = t87;

    // 0x180203dac: or r15, r9
    r15 = v4748;

    // 0x180203dbc: or rdx, qword ptr [rbp - 0xf0]
    rdx = v3349;

    // 0x180203dcd: or rdx, rax
    rdx = v5297;

    // 0x180203dd0: or rdx, rdi
    rdx = v5245;

    // 0x180203dd3: or rdx, r15
    rdx = v5263;

    // 0x180203de0: imul rcx, rdx
    rcx = v5331;

    // 0x180203df1: mov rdi, rsi
    rdi = v5233;

    // 0x180203df4: imul rdi, qword ptr [rbp - 0x60]
    rdi = t88;

    // 0x180203df9: imul rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180203e1b: imul rcx, r11
    rcx = t89;

    // 0x180203e1f: add rcx, qword ptr [r12 + 0x50]
    rcx = t90;

    // 0x180203e2b: add rdi, r14
    rdi = t91;

    // 0x180203e2e: mov rsi, rdi
    rsi = v5403;

    // 0x180203e3f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180203e4a: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180203e53: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180203e5f: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180203e6b: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180203e7a: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180203ea7: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2247;

    // 0x180203eb9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3471;

    // 0x180203ecf: mov rcx, rax
    rcx = v5545;

    // 0x180203ed7: mov r11, rcx
    r11 = v5575;

    // 0x180203ee6: sub r8, rsi
    r8 = t92;

    // 0x180203ef0: sub r8, rbx
    r8 = t93;

    // 0x180203efa: add r9, r8
    r9 = t94;

    // 0x18020403e: mov r9, qword ptr [rbp - 0x30]
    r9 = v5592;

    // 0x180204049: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5577;

    // 0x18020405b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5727;

    // 0x1802040bf: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6019;

    // 0x1802040c3: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6038;

    // 0x1802040e2: mov r10, qword ptr [rbp - 0x78]
    r10 = v5992;

    // 0x1802040f4: mov r11, r10
    r11 = v6438;

    // 0x180204384: mov rax, qword ptr [rbp - 0x30]
    rax = v7015;

    // 0x18020447f: mov rax, qword ptr [rbp - 0x70]
    rax = v7215;

    // 0x180204497: mov rdi, rax
    rdi = v7967;

    // 0x18020453a: imul rax, qword ptr [rbp - 0x90]
    rax = t95;

    // 0x18020454c: add rcx, rax
    rcx = t96;

    // 0x180204559: mov r14, qword ptr [rbp - 0x40]
    r14 = v2807;

    // 0x180204560: lea rsi, [rcx + rbp]
    rsi = t97;

    // 0x180204564: add rsi, -0xa0
    rsi = t98;

    // 0x18020456b: add rcx, rbp
    rcx = t97;

    // 0x18020456e: add rcx, -0x108
    rcx = t99;

    // 0x180204575: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5487;

    // 0x18020457c: sub rsi, rdi
    rsi = t100;

    // 0x18020457f: sub rsi, rax
    rsi = t101;

    // 0x180204582: sub rcx, rdi
    rcx = t102;

    // 0x180204585: sub rcx, rax
    rcx = t103;

    // 0x18020458b: add rax, qword ptr [rbp - 0x118]
    rax = t104;

    // 0x180204592: mov r10, qword ptr [rbp - 0x10]
    r10 = v3313;

    // 0x18020459a: sub rcx, rsi
    rcx = v8305;

    // 0x18020459d: add rax, rsi
    rax = v8321;

    // 0x1802045a0: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3390;

    // 0x1802045a4: imul rcx, rdx
    rcx = v8335;

    // 0x1802045a8: add rax, rcx
    rax = t105;

    // 0x1802045da: mov r13, r14
    r13 = v8244;

    // 0x1802045ed: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5448;

    // 0x1802045f1: mov rsi, rbx
    rsi = v8427;

    // 0x1802045f4: and rsi, r14
    rsi = t106;

    // 0x1802045f7: lea r9, [rbx + 0x50]
    r9 = t107;

    // 0x1802045ff: and r9, r14
    r9 = t108;

    // 0x180204602: shr rbx, 0x28
    rbx = t109;

    // 0x180204613: mov r15, qword ptr [rbp - 0x58]
    r15 = v3471;

    // 0x18020461b: adc ebx, 0
    rbx = t110;

    // 0x18020462d: shl rbx, 0x28
    rbx = t111;

    // 0x180204631: or rbx, r9
    rbx = t112;

    // 0x180204634: shr rbx, cl
    rbx = t113;

    // 0x180204669: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3058;

    // 0x180204670: sub rdi, rcx
    rdi = t114;

    // 0x18020467d: add r8, rdi
    r8 = t115;

    // 0x18020468d: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5487;

    // 0x180204694: mov r9, rbx
    r9 = v8605;

    // 0x1802046b1: mov r9, qword ptr [rbp - 0x110]
    r9 = v3913;

    // 0x1802046b8: imul r9, rdi
    r9 = v8629;

    // 0x1802046bc: mov rdi, r10
    rdi = v8329;

    // 0x1802046bf: mov r15, r10
    r15 = v8329;

    // 0x1802046c6: add r9, r8
    r9 = t116;

    // 0x1802046d6: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2792;

    // 0x1802046dd: mov r10, rbx
    r10 = v8605;

    // 0x1802046e0: sub r10, rsi
    r10 = t117;

    // 0x1802046e3: add r10, r8
    r10 = t118;

    // 0x1802046e6: mov r8, r9
    r8 = v8651;

    // 0x1802046e9: sub r8, rdi
    r8 = v8688;

    // 0x1802046ec: imul r8, rdx
    r8 = v8690;

    // 0x1802046f0: sub r10, rcx
    r10 = t119;

    // 0x1802046f3: sub r10, rdi
    r10 = v8702;

    // 0x1802046f6: sub r10, r8
    r10 = t120;

    // 0x1802046f9: mov r9, r10
    r9 = v8718;

    // 0x1802046fc: mov r10, r8
    r10 = v8698;

    // 0x180204709: add r8, r9
    r8 = t121;

    // 0x18020470c: mov r9, qword ptr [rbp - 0x48]
    r9 = v3530;

    // 0x180204718: add rcx, rsi
    rcx = t122;

    // 0x18020471b: add rcx, rdi
    rcx = v8750;

    // 0x18020471e: add rcx, r10
    rcx = t123;

    // 0x180204721: add rcx, r8
    rcx = v8766;

    // 0x180204724: mov r13, r11
    r13 = v8374;

    // 0x180204727: mov r9, qword ptr [rax + r11]
    r9 = v8511;

    // 0x180204744: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3123;

    // 0x180204751: mov r10, rsi
    r10 = v8788;

    // 0x180204754: mov r8, rsi
    r8 = v8788;

    // 0x18020476d: mov rsi, rcx
    rsi = v8801;

    // 0x180204788: or rax, r10
    rax = v8896;

    // 0x18020478b: mov rdi, r8
    rdi = v8814;

    // 0x1802047bb: or rdi, rbx
    rdi = v8983;

    // 0x1802047c5: sub rax, rdi
    rax = v8997;

    // 0x1802047cc: mov r15, r13
    r15 = v8782;

    // 0x1802047cf: sub r15, rdi
    r15 = v9011;

    // 0x1802047d2: sub r15, rax
    r15 = v9013;

    // 0x1802047d5: mov r8, rax
    r8 = v9007;

    // 0x1802047d8: mov r13, qword ptr [rbp - 0x50]
    r13 = v3390;

    // 0x1802047dc: imul r15, r13
    r15 = v9021;

    // 0x180204852: mov r8, qword ptr [rbp - 0x58]
    r8 = v3471;

    // 0x180204860: mov eax, dword ptr [r10 + r8]
    rax = t124;

    // 0x180204867: and ecx, eax
    rcx = t125;

    // 0x180204869: add ecx, ecx
    rcx = t126;

    // 0x18020486b: lea edi, [rax + r14]
    rdi = t127;

    // 0x18020486f: mov ebx, edi
    rbx = t127;

    // 0x180204871: sub edi, ecx
    rdi = t128;

    // 0x180204878: and ebx, ecx
    rbx = t129;

    // 0x18020487a: and edi, ecx
    rdi = t130;

    // 0x180204882: mov ecx, eax
    rcx = t124;

    // 0x180204884: shr ecx, 0xd
    rcx = t131;

    // 0x18020488d: seta dl
    rdx = t132;

    // 0x180204890: add ecx, edx
    rcx = t133;

    // 0x180204892: mov esi, ecx
    rsi = t133;

    // 0x180204894: and esi, r11d
    rsi = t134;

    // 0x18020489a: sbb cx, 0
    rcx = t135;

    // 0x18020489e: mov ebx, ecx
    rbx = t136;

    // 0x1802048a0: shl ecx, 0xd
    rcx = t137;

    // 0x1802048a3: or ecx, edi
    rcx = t138;

    // 0x1802048a5: and ebx, r11d
    rbx = t139;

    // 0x1802048a8: shr eax, 0x1a
    rax = t140;

    // 0x1802048ad: sete dil
    rdi = t141;

    // 0x1802048b1: and dl, dil
    rdx = t142;

    // 0x1802048b4: add dl, al
    rdx = t143;

    // 0x1802048b9: sbb dl, 0
    rdx = t144;

    // 0x1802048bc: movzx eax, dl
    rax = t145;

    // 0x1802048bf: shl eax, 0x1a
    rax = t146;

    // 0x1802048c8: and ecx, r14d
    rcx = t147;

    // 0x1802048cb: or ecx, eax
    rcx = t148;

    // 0x1802048db: mov r10, qword ptr [rbp - 0x40]
    r10 = v2807;

    // 0x1802048ef: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3058;

    // 0x1802048f6: add rdx, rcx
    rdx = t149;

    // 0x1802048fe: add rcx, qword ptr [rbp - 0x1a8]
    rcx = t150;

    // 0x180204905: add rax, qword ptr [rbp - 0xd8]
    rax = t151;

    // 0x18020490c: sub rcx, rdx
    rcx = v9492;

    // 0x18020490f: add rax, rdx
    rax = v9500;

    // 0x180204912: imul rcx, r13
    rcx = v9508;

    // 0x180204916: add rax, rcx
    rax = t152;

    // 0x180204923: mov esi, dword ptr [rcx + rax]
    rsi = t148;

    // 0x180204926: lea edi, [rsi + 1]
    rdi = t153;

    // 0x180204929: mov ebx, edi
    rbx = t153;

    // 0x18020492b: and ebx, r11d
    rbx = t154;

    // 0x18020492e: mov r15d, esi
    r15 = t148;

    // 0x180204931: shr r15d, 0xd
    r15 = t155;

    // 0x180204939: adc r15w, 0
    r15 = t156;

    // 0x18020493e: or edi, r15d
    rdi = t157;

    // 0x180204941: shl r15d, 0xd
    r15 = t158;

    // 0x180204945: or r15d, ebx
    r15 = t159;

    // 0x180204948: and edi, r11d
    rdi = t160;

    // 0x18020494b: shr esi, 0x1a
    rsi = t161;

    // 0x180204952: adc sil, 0
    rsi = t162;

    // 0x180204956: and r15d, r14d
    r15 = t163;

    // 0x180204959: movzx esi, sil
    rsi = t164;

    // 0x18020495d: shl esi, 0x1a
    rsi = t165;

    // 0x180204960: or r15d, esi
    r15 = t166;

    // 0x180204971: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4229;

    // 0x180204978: xor rsi, rax
    rsi = t167;

    // 0x18020497b: imul rsi, rax
    rsi = t168;

    // 0x18020497f: mov rcx, rsi
    rcx = v9681;

    // 0x180204982: shr rcx, 0x3c
    rcx = t169;

    // 0x180204986: mov rdx, rsi
    rdx = v9681;

    // 0x180204989: shr rdx, 0x20
    rdx = t170;

    // 0x18020498d: shr rdx, cl
    rdx = t171;

    // 0x180204990: xor rdx, rsi
    rdx = t172;

    // 0x180204993: imul rdx, rax
    rdx = t173;

    // 0x180204997: xor rdx, qword ptr [rbp - 0x168]
    rdx = t174;

    // 0x18020499e: mov rcx, rdx
    rcx = v9721;

    // 0x1802049ba: mov rax, qword ptr [rbp - 0xb8]
    rax = v4434;

    // 0x1802049c1: imul rdx, rax
    rdx = t175;

    // 0x1802049c5: add rdx, qword ptr [rbp - 0xf8]
    rdx = t176;

    // 0x1802049d6: imul rdi, rax
    rdi = t177;

    // 0x1802049e4: add rax, rcx
    rax = t178;

    // 0x1802049e7: add rax, rdi
    rax = t179;

    // 0x1802049ea: imul rax, qword ptr [rbp - 0x60]
    rax = t180;

    // 0x1802049f9: mov r11, qword ptr [rbp - 0x1b8]
    r11 = v3600;

    // 0x180204a00: xor r11, r10
    r11 = v9802;

    // 0x180204a07: mov rcx, r11
    rcx = v9813;

    // 0x180204a0e: mov rsi, r11
    rsi = v9813;

    // 0x180204a18: add rdx, rax
    rdx = t181;

    // 0x180204a1b: sub rdi, rax
    rdi = t182;

    // 0x180204a3e: add r10, rdi
    r10 = t183;

    // 0x180204a41: imul r10, rax
    r10 = v9891;

    // 0x180204a45: add rsi, rdi
    rsi = t184;

    // 0x180204a48: sub rsi, r10
    rsi = t185;

    // 0x180204a55: mov r12, qword ptr [rbp - 0x98]
    r12 = v2794;

    // 0x180204a5c: xor r12, r14
    r12 = v9919;

    // 0x180204a63: mov rcx, r12
    rcx = v9930;

    // 0x180204a6a: mov rbx, r12
    rbx = v9930;

    // 0x180204a7e: add r11, rsi
    r11 = t186;

    // 0x180204a8f: imul r11, qword ptr [rbp - 0x88]
    r11 = v9961;

    // 0x180204a97: lea rcx, [rdi + rbx]
    rcx = t187;

    // 0x180204a9b: sub rcx, r10
    rcx = t188;

    // 0x180204a9e: sub rcx, r11
    rcx = t189;

    // 0x180204aab: add r14, rcx
    r14 = t190;

    // 0x180204aae: lea rcx, [r10 + r11]
    rcx = t191;

    // 0x180204ab2: add rdx, rcx
    rdx = t192;

    // 0x180204ab5: mov r12, rdi
    r12 = v9850;

    // 0x180204ab8: sub r12, rcx
    r12 = t193;

    // 0x180204abb: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4854;

    // 0x180204ac6: sub r12, r14
    r12 = v10031;

    // 0x180204ad3: mov rax, qword ptr [rbp - 0xe8]
    rax = v4878;

    // 0x180204ada: xor rax, r13
    rax = v10053;

    // 0x180204ae1: mov rcx, rax
    rcx = v10064;

    // 0x180204ae8: mov rsi, rax
    rsi = v10064;

    // 0x180204afc: add rcx, r12
    rcx = t194;

    // 0x180204b11: mov rax, rdi
    rax = v9850;

    // 0x180204b14: add rax, rsi
    rax = t195;

    // 0x180204b17: sub rax, r10
    rax = t196;

    // 0x180204b1a: sub rax, r11
    rax = t197;

    // 0x180204b1d: add rdx, r14
    rdx = v10021;

    // 0x180204b20: sub rax, r14
    rax = v10150;

    // 0x180204b23: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5297;

    // 0x180204b2e: add rdx, rcx
    rdx = v10158;

    // 0x180204b31: sub rax, rcx
    rax = v10166;

    // 0x180204b3e: add rcx, rax
    rcx = t198;

    // 0x180204b41: mov r11, qword ptr [rbp - 0xd0]
    r11 = v5245;

    // 0x180204b4c: add rcx, rdx
    rcx = v10180;

    // 0x180204b4f: mov rdx, rcx
    rdx = v10212;

    // 0x180204b56: mov esi, dword ptr [rbp - 0x20]
    rsi = t199;

    // 0x180204b59: or r11, rdi
    r11 = v10174;

    // 0x180204b5c: mov r10, rsi
    r10 = v10234;

    // 0x180204b5f: or r10, 0x3f
    r10 = t200;

    // 0x180204b63: neg r10
    r10 = t201;

    // 0x180204b66: add r10, rsi
    r10 = t202;

    // 0x180204b69: add r10, 0x3f
    r10 = t203;

    // 0x180204b6d: add rsi, 0x3f
    rsi = t204;

    // 0x180204b78: setb r14b
    r14 = t205;

    // 0x180204b7f: sbb r14d, 0
    r14 = t206;

    // 0x180204b8d: and r10, rax
    r10 = t207;

    // 0x180204b90: shl r14, 0x28
    r14 = t208;

    // 0x180204b94: mov rax, qword ptr [rbp - 0x128]
    rax = v5461;

    // 0x180204b9b: sub r10, rax
    r10 = t209;

    // 0x180204b9e: add r10, r14
    r10 = t210;

    // 0x180204ba5: add r10, rax
    r10 = v10334;

    // 0x180204ba8: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2673;

    // 0x180204bb6: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3855;

    // 0x180204bbd: or rax, qword ptr [rbp - 0xf0]
    rax = v3349;

    // 0x180204bc4: or rax, qword ptr [rbp - 0x1d0]
    rax = v3824;

    // 0x180204bcb: mov rdi, r8
    rdi = v10039;

    // 0x180204bce: or rax, r8
    rax = v10039;

    // 0x180204bd1: or rax, qword ptr [rbp - 0x1c8]
    rax = v3884;

    // 0x180204bd8: mov rsi, qword ptr [rbp - 0x138]
    rsi = v5474;

    // 0x180204bdf: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8788;

    // 0x180204be3: sub rsi, rdx
    rsi = v10420;

    // 0x180204bea: sub r9, rdx
    r9 = v8784;

    // 0x180204bed: sub r9, rax
    r9 = v10436;

    // 0x180204bf0: add rax, rdx
    rax = v10422;

    // 0x180204bf7: add r9, rax
    r9 = v10452;

    // 0x180204bfe: mov r8, qword ptr [rbp - 0x130]
    r8 = v5642;

    // 0x180204c05: add r8, rdx
    r8 = v10483;

    // 0x180204c08: mov r9, qword ptr [rbp - 0x148]
    r9 = v5403;

    // 0x180204c0f: add r9, qword ptr [rbp - 0x90]
    r9 = t211;

    // 0x180204c16: mov rax, qword ptr [rbp - 0x150]
    rax = v5623;

    // 0x180204c1d: mov rsi, rax
    rsi = v10503;

    // 0x180204c20: imul rsi, qword ptr [rbp - 0x10]
    rsi = v10505;

    // 0x180204c25: mov r14, qword ptr [rbp - 0x140]
    r14 = v5661;

    // 0x180204c2c: sub r14, rsi
    r14 = t212;

    // 0x180204c2f: sub rax, rsi
    rax = t213;

    // 0x180204c32: sub r8, rsi
    r8 = t214;

    // 0x180204c35: add r9, rsi
    r9 = t215;

    // 0x180204c38: imul r14, qword ptr [rbp - 0x88]
    r14 = v10513;

    // 0x180204c40: sub rax, r14
    rax = t216;

    // 0x180204c43: mov rsi, r8
    rsi = v10529;

    // 0x180204c46: sub rsi, r14
    rsi = t217;

    // 0x180204c49: add r9, r14
    r9 = t218;

    // 0x180204c50: sub rsi, rax
    rsi = v10559;

    // 0x180204c53: mov r8, rsi
    r8 = v10579;

    // 0x180204c56: add r9, rax
    r9 = v10567;

    // 0x180204c63: add rsi, r9
    rsi = t219;

    // 0x180204c6a: add rsi, r8
    rsi = v10599;

    // 0x180204c74: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4434;

    // 0x180204c7b: mov rsi, rdi
    rsi = v10630;

    // 0x180204c7e: mov rax, qword ptr [rbp - 0xe8]
    rax = v4878;

    // 0x180204c97: add r8, rax
    r8 = v10634;

    // 0x180204cb6: add r9, r10
    r9 = v10662;

    // 0x180204cb9: mov rax, qword ptr [rbp - 0x60]
    rax = v4530;

    // 0x180204cc1: add r8, r9
    r8 = v10676;

    // 0x180204cc4: sub r10, r9
    r10 = v10662;

    // 0x180204cd1: imul r14, r15
    r14 = t220;

    // 0x180204cd5: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3123;

    // 0x180204cdc: add rdx, r14
    rdx = v10698;

    // 0x180204cdf: mov r13, rdi
    r13 = v10630;

    // 0x180204ce2: or r13, rax
    r13 = t221;

    // 0x180204ce5: imul r13, rdx
    r13 = t222;

    // 0x180204cf3: mov rax, qword ptr [rbp - 0x98]
    rax = v2794;

    // 0x180204cfe: sub r14, r13
    r14 = t223;

    // 0x180204d01: add r12, r14
    r12 = v10733;

    // 0x180204d04: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9876;

    // 0x180204d08: imul r12, rdx
    r12 = v10741;

    // 0x180204d0c: add rax, r14
    rax = v10733;

    // 0x180204d0f: sub rax, r12
    rax = t224;

    // 0x180204d12: mov r9, qword ptr [rbp - 0x188]
    r9 = v5263;

    // 0x180204d19: imul rax, r9
    rax = v10763;

    // 0x180204d20: mov rsi, r9
    rsi = v10777;

    // 0x180204d23: or rsi, r11
    rsi = v10784;

    // 0x180204d2a: add r10, r8
    r10 = v10680;

    // 0x180204d34: mov rsi, qword ptr [rbp - 0x180]
    rsi = v5500;

    // 0x180204d3b: mov r8, qword ptr [rbp - 0x178]
    r8 = v5513;

    // 0x180204d42: sub r8, rsi
    r8 = t225;

    // 0x180204d49: add r8, rsi
    r8 = v10816;

    // 0x180204d5d: imul rsi, r15
    rsi = t226;

    // 0x180204d61: add rsi, r13
    rsi = t227;

    // 0x180204d64: add r14, qword ptr [rbp - 0x80]
    r14 = t228;

    // 0x180204d68: add rsi, r12
    rsi = t229;

    // 0x180204d6b: sub r14, r12
    r14 = t230;

    // 0x180204d6e: add rsi, rax
    rsi = t231;

    // 0x180204d71: sub r14, rax
    r14 = t232;

    // 0x180204d78: add r14, rsi
    r14 = v10889;

    // 0x180204d82: mov rax, qword ptr [rbp - 0x198]
    rax = v5353;

    // 0x180204d90: mov r12, rcx
    r12 = v10364;

    // 0x180204d93: mov rsi, rdi
    rsi = v10630;

    // 0x180204d96: mov rax, qword ptr [rbp - 0x190]
    rax = v5526;

    // 0x180204dbd: add rdx, rax
    rdx = v10945;

    // 0x180204dce: add rsi, r8
    rsi = v10959;

    // 0x180204dd1: mov r10, qword ptr [rbp - 0x60]
    r10 = v4530;

    // 0x180204dd9: add rdx, rsi
    rdx = v10987;

    // 0x180204ddc: sub r8, rsi
    r8 = v10959;

    // 0x180204df1: add rsi, r8
    rsi = v10999;

    // 0x180204df4: add rdx, r9
    rdx = v11013;

    // 0x180204df7: sub rsi, r9
    rsi = v11017;

    // 0x180204dfe: add rsi, rdx
    rsi = v11025;

    // 0x180204e12: add rdx, qword ptr [rbp - 0x58]
    rdx = t233;

    // 0x180204e20: mov rcx, rdi
    rcx = v10630;

    // 0x180204e23: imul r8, rdi
    r8 = t234;

    // 0x180204e27: add rdx, r8
    rdx = t235;

    // 0x180204e2a: imul rdx, r10
    rdx = t236;

    // 0x180204e2e: sub r8, rdx
    r8 = t237;

    // 0x180204e3b: add rdi, r8
    rdi = t238;

    // 0x180204e3e: mov r14, qword ptr [rbp - 0x10]
    r14 = v9876;

    // 0x180204e42: imul rdi, r14
    rdi = v11104;

    // 0x180204e46: add rbx, r8
    rbx = t239;

    // 0x180204e49: sub rbx, rdi
    rbx = t240;

    // 0x180204e56: add rsi, rbx
    rsi = t241;

    // 0x180204e59: add r8, qword ptr [rbp - 0x40]
    r8 = t242;

    // 0x180204e5d: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4854;

    // 0x180204e68: sub r8, rdi
    r8 = t243;

    // 0x180204e6b: sub r8, rsi
    r8 = v11158;

    // 0x180204e78: add rax, r8
    rax = t244;

    // 0x180204e85: imul r8, rcx
    r8 = t245;

    // 0x180204e89: add r8, qword ptr [rbp - 0xf8]
    r8 = t246;

    // 0x180204e90: add r8, rdx
    r8 = t247;

    // 0x180204e93: add r8, rdi
    r8 = t248;

    // 0x180204e96: add r8, rsi
    r8 = v11206;

    // 0x180204ea3: add rdx, r8
    rdx = t249;

    // 0x180204ea6: mov r11, qword ptr [rbp - 0xd0]
    r11 = v5245;

    // 0x180204eb1: add rdx, rax
    rdx = v11224;

    // 0x180204ebc: mov r8, rcx
    r8 = v11076;

    // 0x180204ec9: imul r8, rax
    r8 = t250;

    // 0x180204ed7: add rax, r8
    rax = t251;

    // 0x180204eda: imul rax, r10
    rax = t252;

    // 0x180204ede: sub r8, rax
    r8 = t253;

    // 0x180204eeb: add rdx, r8
    rdx = t254;

    // 0x180204eee: imul rdx, r14
    rdx = v11289;

    // 0x180204ef2: sub r8, rdx
    r8 = t255;

    // 0x180204eff: add rsi, r8
    rsi = t256;

    // 0x180204f02: imul rsi, qword ptr [rbp - 0x88]
    rsi = v11311;

    // 0x180204f0a: sub r8, rsi
    r8 = t257;

    // 0x180204f17: add rdi, r8
    rdi = t258;

    // 0x180204f1e: sub r8, rdi
    r8 = v11323;

    // 0x180204f21: mov r10, r8
    r10 = v11345;

    // 0x180204f2e: add r8, r10
    r8 = t259;

    // 0x180204f39: sub r10, r8
    r10 = v11353;

    // 0x180204f46: add r9, r10
    r9 = t260;

    // 0x180204f4d: add rax, qword ptr [rbp - 0x1a0]
    rax = t261;

    // 0x180204f54: add rax, rdx
    rax = t262;

    // 0x180204f57: add rax, rsi
    rax = t263;

    // 0x180204f5a: add rax, rdi
    rax = v11407;

    // 0x180204f5d: add rax, r8
    rax = v11415;

    // 0x180204f60: add rax, r9
    rax = v11423;

    // 0x180204f63: add rax, qword ptr [rbp - 0x50]
    rax = t264;

    // 0x180204f71: add rcx, rax
    rcx = t265;

    // 0x180204f7b: pop rbp
    rbp = v2057;

    // 0x1803d0a1d: mov rsp, r12
    rsp = v10941;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10356;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10464;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10611;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v10797;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10832;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    rax = v10909;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10928;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v11045;

    // 0x1801987f6: mov rdi, rcx
    rdi = v11497;

    // 0x180198803: mov r8, rcx
    r8 = v11497;

    // 0x18019880a: mov r14, r8
    r14 = v11635;

    // 0x180198811: mov rcx, r8
    rcx = v11635;

    // 0x18019881b: mov rsi, rdx
    rsi = v11499;

    // 0x18019881e: xor r14, r8
    r14 = v11657;

    // 0x180198825: xor r14, rdi
    r14 = v11673;

    // 0x180198840: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x180198878: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180198894: xor r8, rdi
    r8 = v11744;

    // 0x180198897: xor r8, rax
    r8 = v11746;

    // 0x1801988a4: imul rax, r14
    rax = 0x0;

    // 0x1801988af: sub r9, rax
    r9 = v11766;

    // 0x1801988b2: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t266;
    *(uint8_t*)0x7fff001fee4e = t267;
    *(uint8_t*)0x7fff001fee4d = t268;
    *(uint8_t*)0x7fff001fee4c = t269;
    *(uint8_t*)0x7fff001fee4b = t270;
    *(uint8_t*)0x7fff001fee4a = t271;
    *(uint8_t*)0x7fff001fee49 = t272;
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
    *(uint8_t*)0x7fff001fee7f = t273;
    *(uint8_t*)0x7fff001fee7e = t274;
    *(uint8_t*)0x7fff001fee7d = t275;
    *(uint8_t*)0x7fff001fee7c = t276;
    *(uint8_t*)0x7fff001fee7b = t277;
    *(uint8_t*)0x7fff001fee7a = t278;
    *(uint8_t*)0x7fff001fee79 = t279;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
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
    *(uint8_t*)0x7fff001feebf = t287;
    *(uint8_t*)0x7fff001feebe = t288;
    *(uint8_t*)0x7fff001feebd = t289;
    *(uint8_t*)0x7fff001feebc = t290;
    *(uint8_t*)0x7fff001feebb = t291;
    *(uint8_t*)0x7fff001feeba = t292;
    *(uint8_t*)0x7fff001feeb9 = t293;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t294;
    *(uint8_t*)0x7fff001feec6 = t295;
    *(uint8_t*)0x7fff001feec5 = t296;
    *(uint8_t*)0x7fff001feec4 = t297;
    *(uint8_t*)0x7fff001feec3 = t298;
    *(uint8_t*)0x7fff001feec2 = t299;
    *(uint8_t*)0x7fff001feec1 = t300;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t301;
    *(uint8_t*)0x7fff001feee6 = t302;
    *(uint8_t*)0x7fff001feee5 = t303;
    *(uint8_t*)0x7fff001feee4 = t304;
    *(uint8_t*)0x7fff001feee3 = t305;
    *(uint8_t*)0x7fff001feee2 = t306;
    *(uint8_t*)0x7fff001feee1 = t307;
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
    *(uint8_t*)0x7fff001feeff = t308;
    *(uint8_t*)0x7fff001feefe = t309;
    *(uint8_t*)0x7fff001feefd = t310;
    *(uint8_t*)0x7fff001feefc = t311;
    *(uint8_t*)0x7fff001feefb = t312;
    *(uint8_t*)0x7fff001feefa = t313;
    *(uint8_t*)0x7fff001feef9 = t314;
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
    *(uint8_t*)0x7fff001fef0f = t315;
    *(uint8_t*)0x7fff001fef0e = t316;
    *(uint8_t*)0x7fff001fef0d = t317;
    *(uint8_t*)0x7fff001fef0c = t318;
    *(uint8_t*)0x7fff001fef0b = t319;
    *(uint8_t*)0x7fff001fef0a = t320;
    *(uint8_t*)0x7fff001fef09 = t321;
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
    *(uint8_t*)0x7fff001fef37 = t322;
    *(uint8_t*)0x7fff001fef36 = t323;
    *(uint8_t*)0x7fff001fef35 = t324;
    *(uint8_t*)0x7fff001fef34 = t325;
    *(uint8_t*)0x7fff001fef33 = t326;
    *(uint8_t*)0x7fff001fef32 = t327;
    *(uint8_t*)0x7fff001fef31 = t328;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t329;
    *(uint8_t*)0x7fff001fef66 = t330;
    *(uint8_t*)0x7fff001fef65 = t331;
    *(uint8_t*)0x7fff001fef64 = t332;
    *(uint8_t*)0x7fff001fef63 = t333;
    *(uint8_t*)0x7fff001fef62 = t334;
    *(uint8_t*)0x7fff001fef61 = t335;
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
    *(uint8_t*)0x7fff001fef7f = t336;
    *(uint8_t*)0x7fff001fef7e = t337;
    *(uint8_t*)0x7fff001fef7d = t338;
    *(uint8_t*)0x7fff001fef7c = t339;
    *(uint8_t*)0x7fff001fef7b = t340;
    *(uint8_t*)0x7fff001fef7a = t341;
    *(uint8_t*)0x7fff001fef79 = t342;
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
    *(uint8_t*)0x7fff001fefbf = t343;
    *(uint8_t*)0x7fff001fefbe = t344;
    *(uint8_t*)0x7fff001fefbd = t345;
    *(uint8_t*)0x7fff001fefbc = t346;
    *(uint8_t*)0x7fff001fefbb = t347;
    *(uint8_t*)0x7fff001fefba = t348;
    *(uint8_t*)0x7fff001fefb9 = t349;
    *(uint64_t*)0x7fff001fefb8 = v2057;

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

    // 0x1803cbec5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18155e247: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18155e258: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180203587: push rbp
    *(uint8_t*)0x7fff001fee37 = t343;
    *(uint8_t*)0x7fff001fee36 = t344;
    *(uint8_t*)0x7fff001fee35 = t345;
    *(uint8_t*)0x7fff001fee34 = t346;
    *(uint8_t*)0x7fff001fee33 = t347;
    *(uint8_t*)0x7fff001fee32 = t348;
    *(uint8_t*)0x7fff001fee31 = t349;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1802035a2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x1802036a1: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t350;
    *(uint8_t*)0x7fff001fed36 = t351;
    *(uint8_t*)0x7fff001fed35 = t352;
    *(uint8_t*)0x7fff001fed34 = t353;
    *(uint8_t*)0x7fff001fed33 = t354;
    *(uint8_t*)0x7fff001fed32 = t355;
    *(uint8_t*)0x7fff001fed31 = t356;
    *(uint64_t*)0x7fff001fed30 = v3058;

    // 0x1802036f3: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3123;

    // 0x1802036fd: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x1;

    // 0x18020370e: cmp si, di
    *(bytes<0>*)<sym> = 0x1ffc;

    // 0x18020373e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3313;

    // 0x180203755: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x12242d42e49d518f;

    // 0x18020375c: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3349;

    // 0x18020376f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x12242d42e49d5190;

    // 0x180203772: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x18020377a: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3390;

    // 0x180203785: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t357;
    *(uint8_t*)0x7fff001fed5e = t358;
    *(uint8_t*)0x7fff001fed5d = t359;
    *(uint8_t*)0x7fff001fed5c = t360;
    *(uint8_t*)0x7fff001fed5b = t361;
    *(uint8_t*)0x7fff001fed5a = t362;
    *(uint8_t*)0x7fff001fed59 = t363;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x18020378f: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t364;
    *(uint8_t*)0x7fff001fec8e = t365;
    *(uint8_t*)0x7fff001fec8d = t366;
    *(uint8_t*)0x7fff001fec8c = t367;
    *(uint8_t*)0x7fff001fec8b = t368;
    *(uint8_t*)0x7fff001fec8a = t369;
    *(uint8_t*)0x7fff001fec89 = t370;
    *(uint64_t*)0x7fff001fec88 = v3416;

    // 0x1802037a9: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t371;
    *(uint8_t*)0x7fff001fedde = t372;
    *(uint8_t*)0x7fff001feddd = t373;
    *(uint8_t*)0x7fff001feddc = t374;
    *(uint8_t*)0x7fff001feddb = t375;
    *(uint8_t*)0x7fff001fedda = t376;
    *(uint8_t*)0x7fff001fedd9 = t377;
    *(uint64_t*)0x7fff001fedd8 = v3471;

    // 0x1802037b5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t378;
    *(uint8_t*)0x7fff001feda6 = t379;
    *(uint8_t*)0x7fff001feda5 = t380;
    *(uint8_t*)0x7fff001feda4 = t381;
    *(uint8_t*)0x7fff001feda3 = t382;
    *(uint8_t*)0x7fff001feda2 = t383;
    *(uint8_t*)0x7fff001feda1 = t384;
    *(uint64_t*)0x7fff001feda0 = v3490;

    // 0x1802037dd: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xea7123f6fb801d40;

    // 0x1802037e3: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3530;

    // 0x180203863: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3600;

    // 0x1802038b2: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0xdc;
    *(uint8_t*)0x7fff001fec86 = 0x4;
    *(uint8_t*)0x7fff001fec85 = 0x48;
    *(uint8_t*)0x7fff001fec84 = 0x27;
    *(uint8_t*)0x7fff001fec83 = 0x4b;
    *(uint8_t*)0x7fff001fec82 = 0xc8;
    *(uint8_t*)0x7fff001fec81 = 0x11;
    *(uint64_t*)0x7fff001fec80 = v3653;

    // 0x1802038d0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802038d7: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3824;

    // 0x1802038f4: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3855;

    // 0x18020390e: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3884;

    // 0x18020391f: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3913;

    // 0x180203998: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t385;
    *(uint8_t*)0x7fff001fed1e = t386;
    *(uint8_t*)0x7fff001fed1d = t387;
    *(uint8_t*)0x7fff001fed1c = t388;
    *(uint8_t*)0x7fff001fed1b = t389;
    *(uint8_t*)0x7fff001fed1a = t390;
    *(uint8_t*)0x7fff001fed19 = t391;
    *(uint64_t*)0x7fff001fed18 = v3511;

    // 0x180203a13: cmp r9, rcx
    *(bytes<0>*)<sym> = t392;

    // 0x180203a20: and r11d, esi
    *(bytes<0>*)<sym> = t393;

    // 0x180203aa0: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = t394;
    *(uint8_t*)0x7fff001fecc6 = t395;
    *(uint8_t*)0x7fff001fecc5 = t396;
    *(uint8_t*)0x7fff001fecc4 = t397;
    *(uint8_t*)0x7fff001fecc3 = t398;
    *(uint8_t*)0x7fff001fecc2 = t399;
    *(uint8_t*)0x7fff001fecc1 = t400;
    *(uint64_t*)0x7fff001fecc0 = v4229;

    // 0x180203ac9: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t401;
    *(uint8_t*)0x7fff001fecce = t402;
    *(uint8_t*)0x7fff001feccd = t403;
    *(uint8_t*)0x7fff001feccc = t404;
    *(uint8_t*)0x7fff001feccb = t405;
    *(uint8_t*)0x7fff001fecca = t406;
    *(uint8_t*)0x7fff001fecc9 = t407;
    *(uint64_t*)0x7fff001fecc8 = v4314;

    // 0x180203b25: cmp r8, rcx
    *(bytes<0>*)<sym> = t408;

    // 0x180203b30: and eax, edx
    *(bytes<0>*)<sym> = t409;

    // 0x180203b32: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t410;
    *(uint8_t*)0x7fff001fedd6 = t411;
    *(uint8_t*)0x7fff001fedd5 = t412;
    *(uint8_t*)0x7fff001fedd4 = t413;
    *(uint8_t*)0x7fff001fedd3 = t414;
    *(uint8_t*)0x7fff001fedd2 = t415;
    *(uint8_t*)0x7fff001fedd1 = t416;
    *(uint64_t*)0x7fff001fedd0 = v4530;

    // 0x180203bcd: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x24;
    *(uint8_t*)0x7fff001fecd6 = 0x29;
    *(uint8_t*)0x7fff001fecd5 = 0xcb;
    *(uint8_t*)0x7fff001fecd4 = 0x89;
    *(uint8_t*)0x7fff001fecd3 = 0x39;
    *(uint8_t*)0x7fff001fecd2 = 0xc0;
    *(uint8_t*)0x7fff001fecd1 = 0x27;
    *(uint64_t*)0x7fff001fecd0 = v4646;

    // 0x180203beb: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4748;

    // 0x180203c31: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfeff72cab5e77f7e;

    // 0x180203c44: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4854;

    // 0x180203cbe: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4878;

    // 0x180203cf4: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = 0x8f;
    *(uint8_t*)0x7fff001fecde = 0x19;
    *(uint8_t*)0x7fff001fecdd = 0xbe;
    *(uint8_t*)0x7fff001fecdc = 0x12;
    *(uint8_t*)0x7fff001fecdb = 0x6;
    *(uint8_t*)0x7fff001fecda = 0x12;
    *(uint8_t*)0x7fff001fecd9 = 0xfe;
    *(uint64_t*)0x7fff001fecd8 = v4974;

    // 0x180203d75: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t417;
    *(uint8_t*)0x7fff001fed7e = t418;
    *(uint8_t*)0x7fff001fed7d = t419;
    *(uint8_t*)0x7fff001fed7c = t420;
    *(uint8_t*)0x7fff001fed7b = t421;
    *(uint8_t*)0x7fff001fed7a = t422;
    *(uint8_t*)0x7fff001fed79 = t423;
    *(uint64_t*)0x7fff001fed78 = v4434;

    // 0x180203da5: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5245;

    // 0x180203daf: mov qword ptr [rbp - 0x188], r15
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5263;

    // 0x180203dc6: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5297;

    // 0x180203e02: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t424;
    *(uint8_t*)0x7fff001fec9e = t425;
    *(uint8_t*)0x7fff001fec9d = t426;
    *(uint8_t*)0x7fff001fec9c = t427;
    *(uint8_t*)0x7fff001fec9b = t428;
    *(uint8_t*)0x7fff001fec9a = t429;
    *(uint8_t*)0x7fff001fec99 = t430;
    *(uint64_t*)0x7fff001fec98 = v5353;

    // 0x180203e24: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t431;
    *(uint8_t*)0x7fff001fec96 = t432;
    *(uint8_t*)0x7fff001fec95 = t433;
    *(uint8_t*)0x7fff001fec94 = t434;
    *(uint8_t*)0x7fff001fec93 = t435;
    *(uint8_t*)0x7fff001fec92 = t436;
    *(uint8_t*)0x7fff001fec91 = t437;
    *(uint64_t*)0x7fff001fec90 = v5384;

    // 0x180203e31: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t438;
    *(uint8_t*)0x7fff001fecee = t439;
    *(uint8_t*)0x7fff001feced = t440;
    *(uint8_t*)0x7fff001fecec = t441;
    *(uint8_t*)0x7fff001feceb = t442;
    *(uint8_t*)0x7fff001fecea = t443;
    *(uint8_t*)0x7fff001fece9 = t444;
    *(uint64_t*)0x7fff001fece8 = v5403;

    // 0x180203e38: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x180203e43: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x33;
    *(uint8_t*)0x7fff001fed3e = 0x86;
    *(uint8_t*)0x7fff001fed3d = 0xa3;
    *(uint8_t*)0x7fff001fed3c = 0x1f;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0x4;
    *(uint8_t*)0x7fff001fed39 = 0xdb;
    *(uint64_t*)0x7fff001fed38 = v5435;

    // 0x180203e4f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t445;
    *(uint8_t*)0x7fff001fedb6 = t446;
    *(uint8_t*)0x7fff001fedb5 = t447;
    *(uint8_t*)0x7fff001fedb4 = t448;
    *(uint8_t*)0x7fff001fedb3 = t449;
    *(uint8_t*)0x7fff001fedb2 = t450;
    *(uint8_t*)0x7fff001fedb1 = t451;
    *(uint64_t*)0x7fff001fedb0 = v5448;

    // 0x180203e58: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t452;
    *(uint8_t*)0x7fff001fed0e = t453;
    *(uint8_t*)0x7fff001fed0d = t454;
    *(uint8_t*)0x7fff001fed0c = t455;
    *(uint8_t*)0x7fff001fed0b = t456;
    *(uint8_t*)0x7fff001fed0a = t457;
    *(uint8_t*)0x7fff001fed09 = t458;
    *(uint64_t*)0x7fff001fed08 = v5461;

    // 0x180203e64: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t459;
    *(uint8_t*)0x7fff001fecfe = t460;
    *(uint8_t*)0x7fff001fecfd = t461;
    *(uint8_t*)0x7fff001fecfc = t462;
    *(uint8_t*)0x7fff001fecfb = t463;
    *(uint8_t*)0x7fff001fecfa = t464;
    *(uint8_t*)0x7fff001fecf9 = t465;
    *(uint64_t*)0x7fff001fecf8 = v5474;

    // 0x180203e73: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v5487;

    // 0x180203e82: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t466;
    *(uint8_t*)0x7fff001fecb6 = t467;
    *(uint8_t*)0x7fff001fecb5 = t468;
    *(uint8_t*)0x7fff001fecb4 = t469;
    *(uint8_t*)0x7fff001fecb3 = t470;
    *(uint8_t*)0x7fff001fecb2 = t471;
    *(uint8_t*)0x7fff001fecb1 = t472;
    *(uint64_t*)0x7fff001fecb0 = v5500;

    // 0x180203e91: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x60;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x4;
    *(uint64_t*)0x7fff001fecb8 = v5513;

    // 0x180203ea0: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5526;

    // 0x180203edc: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5577;

    // 0x180203ee9: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t473;
    *(uint8_t*)0x7fff001fece6 = t474;
    *(uint8_t*)0x7fff001fece5 = t475;
    *(uint8_t*)0x7fff001fece4 = t476;
    *(uint8_t*)0x7fff001fece3 = t477;
    *(uint8_t*)0x7fff001fece2 = t478;
    *(uint8_t*)0x7fff001fece1 = t479;
    *(uint64_t*)0x7fff001fece0 = v5623;

    // 0x180203ef3: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t480;
    *(uint8_t*)0x7fff001fed06 = t481;
    *(uint8_t*)0x7fff001fed05 = t482;
    *(uint8_t*)0x7fff001fed04 = t483;
    *(uint8_t*)0x7fff001fed03 = t484;
    *(uint8_t*)0x7fff001fed02 = t485;
    *(uint8_t*)0x7fff001fed01 = t486;
    *(uint64_t*)0x7fff001fed00 = v5642;

    // 0x180203efd: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t487;
    *(uint8_t*)0x7fff001fecf6 = t488;
    *(uint8_t*)0x7fff001fecf5 = t489;
    *(uint8_t*)0x7fff001fecf4 = t490;
    *(uint8_t*)0x7fff001fecf3 = t491;
    *(uint8_t*)0x7fff001fecf2 = t492;
    *(uint8_t*)0x7fff001fecf1 = t493;
    *(uint64_t*)0x7fff001fecf0 = v5661;

    // 0x180203f04: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v5592;

    // 0x180203f24: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v5727;

    // 0x180203f2f: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v5747;

    // 0x180203f3d: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180203f46: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180203f6e: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x180203fd4: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5992;

    // 0x180203fdf: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v6019;

    // 0x180203fe8: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6038;

    // 0x180203ff3: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180203ff9: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180204025: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18020402b: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180204053: cmp word ptr [rbp - 0x38], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180204062: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180204072: cmp r10w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18020407f: test r14d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802040db: cmp di, dx
    *(bytes<0>*)<sym> = 0xb80;

    // 0x180204153: test r13d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180204167: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180204194: cmp dx, cx
    *(bytes<0>*)<sym> = 0xf5f7;

    // 0x18020419a: cmp dx, bx
    *(bytes<0>*)<sym> = 0x328;

    // 0x1802041a0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6709;

    // 0x18020422b: cmp r9w, ax
    *(bytes<0>*)<sym> = 0xa09;

    // 0x180204236: cmp bx, ax
    *(bytes<0>*)<sym> = 0x1e74;

    // 0x180204241: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6982;

    // 0x180204254: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7015;

    // 0x180204276: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0xc63;

    // 0x18020428b: cmp r11w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802042bd: cmp bx, si
    *(bytes<0>*)<sym> = 0x19e0;

    // 0x1802042c4: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7215;

    // 0x1802042ca: cmp r11w, si
    *(bytes<0>*)<sym> = 0x13c0;

    // 0x1802042d1: mov dword ptr [rbp - 0x78], ebx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x1802042d9: mov dword ptr [rbp - 0x14], edx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x4;
    *(uint8_t*)0x7fff001fee1c = 0x7f;
    *(uint32_t*)0x7fff001fee1c = 0x47f;

    // 0x1802042e4: cmp ax, r13w
    *(bytes<0>*)<sym> = 0xffe2;

    // 0x1802042ec: cmp ax, di
    *(bytes<0>*)<sym> = 0x800;

    // 0x180204305: cmp r15d, 0x66c
    *(bytes<0>*)<sym> = 0xc64;

    // 0x18020431e: cmp word ptr [rbp - 0x68], r9w
    *(bytes<0>*)<sym> = 0xf39c;

    // 0x18020432e: cmp dx, r9w
    *(bytes<0>*)<sym> = 0xffff;

    // 0x1802043b6: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x39;
    *(uint32_t*)0x7fff001fee2c = 0x39;

    // 0x1802043d9: mov dword ptr [rbp - 0x28], edi
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x7f;
    *(uint8_t*)0x7fff001fee09 = 0x3f;
    *(uint32_t*)0x7fff001fee08 = 0x7f3f99;

    // 0x1802043ec: mov dword ptr [rbp - 0x30], r8d
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x1c;

    // 0x180204409: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xf99;

    // 0x18020440f: mov dword ptr [rbp - 0x38], r8d
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x18020443a: cmp dword ptr [rbp - 0x28], r13d
    *(bytes<0>*)<sym> = 0xffefc000;

    // 0x180204442: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x1000;

    // 0x180204477: cmp r8w, dx
    *(bytes<0>*)<sym> = 0xf380;

    // 0x180204486: test r15d, 0x1fff
    *(bytes<0>*)<sym> = 0xc80;

    // 0x18020449a: cmp r13w, dx
    *(bytes<0>*)<sym> = 0xe739;

    // 0x1802044ab: test r10d, 0x1fff
    *(bytes<0>*)<sym> = 0x739;

    // 0x180204505: test r11d, 0x1fff
    *(bytes<0>*)<sym> = 0x47c;

    // 0x180204513: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x47c;

    // 0x1802045fb: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t494;
    *(uint8_t*)0x7fff001fee16 = t495;
    *(uint8_t*)0x7fff001fee15 = t496;
    *(uint8_t*)0x7fff001fee14 = t497;
    *(uint8_t*)0x7fff001fee13 = t498;
    *(uint8_t*)0x7fff001fee12 = t499;
    *(uint8_t*)0x7fff001fee11 = t500;
    *(uint64_t*)0x7fff001fee10 = v8438;

    // 0x180204606: cmp r9, rsi
    *(bytes<0>*)<sym> = t501;

    // 0x18020461b: adc ebx, 0
    *(bytes<0>*)<sym> = t502;

    // 0x180204637: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t503;
    *(uint8_t*)0x7fff001fedb6 = t504;
    *(uint8_t*)0x7fff001fedb5 = t505;
    *(uint8_t*)0x7fff001fedb4 = t506;
    *(uint8_t*)0x7fff001fedb3 = t507;
    *(uint8_t*)0x7fff001fedb2 = t508;
    *(uint8_t*)0x7fff001fedb1 = t509;
    *(uint64_t*)0x7fff001fedb0 = v8511;

    // 0x18020463b: mov qword ptr [r8 + r11], rbx
    *(uint8_t*)0x7fff001fed2f = t503;
    *(uint8_t*)0x7fff001fed2e = t504;
    *(uint8_t*)0x7fff001fed2d = t505;
    *(uint8_t*)0x7fff001fed2c = t506;
    *(uint8_t*)0x7fff001fed2b = t507;
    *(uint8_t*)0x7fff001fed2a = t508;
    *(uint8_t*)0x7fff001fed29 = t509;
    *(uint64_t*)0x7fff001fed28 = v8511;

    // 0x180204757: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8788;

    // 0x180204776: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180204795: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18020479d: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802047f4: cmp bl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802047fe: cmp bl, r10b
    *(bytes<0>*)<sym> = 0x1f;

    // 0x180204838: cmp r10b, al
    *(bytes<0>*)<sym> = 0xf3;

    // 0x180204841: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x6;

    // 0x180204860: mov eax, dword ptr [r10 + r8]
    *(bytes<0>*)<sym> = t510;

    // 0x180204867: and ecx, eax
    *(bytes<0>*)<sym> = t511;

    // 0x180204869: add ecx, ecx
    *(bytes<0>*)<sym> = t512;

    // 0x18020486b: lea edi, [rax + r14]
    *(bytes<0>*)<sym> = t513;

    // 0x180204871: sub edi, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x180204878: and ebx, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x18020487a: and edi, ecx
    *(bytes<0>*)<sym> = t516;

    // 0x180204884: shr ecx, 0xd
    *(bytes<0>*)<sym> = t517;

    // 0x180204889: cmp r14w, bx
    *(bytes<0>*)<sym> = t518;

    // 0x180204890: add ecx, edx
    *(bytes<0>*)<sym> = t519;

    // 0x180204894: and esi, r11d
    *(bytes<0>*)<sym> = t520;

    // 0x180204897: cmp bx, di
    *(bytes<0>*)<sym> = t521;

    // 0x18020489e: mov ebx, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x1802048a0: shl ecx, 0xd
    *(bytes<0>*)<sym> = t523;

    // 0x1802048a3: or ecx, edi
    *(bytes<0>*)<sym> = t524;

    // 0x1802048a5: and ebx, r11d
    *(bytes<0>*)<sym> = t525;

    // 0x1802048a8: shr eax, 0x1a
    *(bytes<0>*)<sym> = t526;

    // 0x1802048ab: test esi, esi
    *(bytes<0>*)<sym> = v9321;

    // 0x1802048b6: cmp si, bx
    *(bytes<0>*)<sym> = t527;

    // 0x1802048bc: movzx eax, dl
    *(bytes<0>*)<sym> = t528;
    *(bytes<0>*)<sym> = t529;

    // 0x1802048bf: shl eax, 0x1a
    *(bytes<0>*)<sym> = t530;

    // 0x1802048c8: and ecx, r14d
    *(bytes<0>*)<sym> = t531;

    // 0x1802048cb: or ecx, eax
    *(bytes<0>*)<sym> = t532;

    // 0x1802048cd: mov dword ptr [r10 + r8], ecx
    *(uint8_t*)0x7fff001fed2b = t533;
    *(uint8_t*)0x7fff001fed2a = t534;
    *(uint8_t*)0x7fff001fed29 = t535;
    *(uint32_t*)0x7fff001fed28 = v9442;

    // 0x180204926: lea edi, [rsi + 1]
    *(bytes<0>*)<sym> = t536;

    // 0x18020492b: and ebx, r11d
    *(bytes<0>*)<sym> = t537;

    // 0x180204931: shr r15d, 0xd
    *(bytes<0>*)<sym> = t538;

    // 0x180204935: cmp bx, 1
    *(bytes<0>*)<sym> = t539;

    // 0x18020493e: or edi, r15d
    *(bytes<0>*)<sym> = t540;

    // 0x180204941: shl r15d, 0xd
    *(bytes<0>*)<sym> = t541;

    // 0x180204945: or r15d, ebx
    *(bytes<0>*)<sym> = t542;

    // 0x180204948: and edi, r11d
    *(bytes<0>*)<sym> = t543;

    // 0x18020494b: shr esi, 0x1a
    *(bytes<0>*)<sym> = t544;

    // 0x18020494e: cmp di, 1
    *(bytes<0>*)<sym> = t545;

    // 0x180204956: and r15d, r14d
    *(bytes<0>*)<sym> = t546;

    // 0x180204959: movzx esi, sil
    *(bytes<0>*)<sym> = t547;
    *(bytes<0>*)<sym> = t548;

    // 0x18020495d: shl esi, 0x1a
    *(bytes<0>*)<sym> = t549;

    // 0x180204960: or r15d, esi
    *(bytes<0>*)<sym> = t550;

    // 0x180204963: mov dword ptr [rcx + rax], r15d
    *(uint8_t*)0x7fff001fed2b = t551;
    *(uint8_t*)0x7fff001fed2a = t552;
    *(uint8_t*)0x7fff001fed29 = t553;
    *(uint32_t*)0x7fff001fed28 = v9655;

    // 0x1802049a1: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t554;
    *(uint8_t*)0x7fff001fedde = t555;
    *(uint8_t*)0x7fff001feddd = t556;
    *(uint8_t*)0x7fff001feddc = t557;
    *(uint8_t*)0x7fff001feddb = t558;
    *(uint8_t*)0x7fff001fedda = t559;
    *(uint8_t*)0x7fff001fedd9 = t560;
    *(uint64_t*)0x7fff001fedd8 = v9721;

    // 0x180204a30: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9876;

    // 0x180204b0d: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x73;
    *(uint8_t*)0x7fff001fedf6 = 0x31;
    *(uint8_t*)0x7fff001fedf5 = 0xcc;
    *(uint8_t*)0x7fff001fedf4 = 0xa4;
    *(uint8_t*)0x7fff001fedf3 = 0x3;
    *(uint8_t*)0x7fff001fedf2 = 0x54;
    *(uint8_t*)0x7fff001fedf1 = 0x1e;
    *(uint64_t*)0x7fff001fedf0 = v10114;

    // 0x180204b52: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t561;
    *(uint8_t*)0x7fff001fede6 = t562;
    *(uint8_t*)0x7fff001fede5 = t563;
    *(uint8_t*)0x7fff001fede4 = t564;
    *(uint8_t*)0x7fff001fede3 = t565;
    *(uint8_t*)0x7fff001fede2 = t566;
    *(uint8_t*)0x7fff001fede1 = t567;
    *(uint64_t*)0x7fff001fede0 = v10212;

    // 0x180204b56: mov esi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t568;

    // 0x180204b74: cmp rsi, 0x3f
    *(bytes<0>*)<sym> = t569;

    // 0x180204b7c: cmp rsi, r10
    *(bytes<0>*)<sym> = t570;

    // 0x180204b7f: sbb r14d, 0
    *(bytes<0>*)<sym> = t571;

    // 0x180204baf: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t572;
    *(uint8_t*)0x7fff001fee46 = t573;
    *(uint8_t*)0x7fff001fee45 = t574;
    *(uint8_t*)0x7fff001fee44 = t575;
    *(uint8_t*)0x7fff001fee43 = t576;
    *(uint8_t*)0x7fff001fee42 = t577;
    *(uint8_t*)0x7fff001fee41 = t578;
    *(uint64_t*)0x7fff001fee40 = v10220;

    // 0x180204bb2: mov qword ptr [rcx + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t579;
    *(uint8_t*)0x7fff001fee7e = t580;
    *(uint8_t*)0x7fff001fee7d = t581;
    *(uint8_t*)0x7fff001fee7c = t582;
    *(uint8_t*)0x7fff001fee7b = t583;
    *(uint8_t*)0x7fff001fee7a = t584;
    *(uint8_t*)0x7fff001fee79 = t585;
    *(uint64_t*)0x7fff001fee78 = v10356;

    // 0x180204bfa: mov qword ptr [rcx + 0x78], r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v10464;

    // 0x180204c6d: mov qword ptr [rcx + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t586;
    *(uint8_t*)0x7fff001feec6 = t587;
    *(uint8_t*)0x7fff001feec5 = t588;
    *(uint8_t*)0x7fff001feec4 = t589;
    *(uint8_t*)0x7fff001feec3 = t590;
    *(uint8_t*)0x7fff001feec2 = t591;
    *(uint8_t*)0x7fff001feec1 = t592;
    *(uint64_t*)0x7fff001feec0 = v10611;

    // 0x180204d2d: mov qword ptr [rcx + 0x88], r10
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v10797;

    // 0x180204d4c: mov qword ptr [rcx + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t593;
    *(uint8_t*)0x7fff001fef0e = t594;
    *(uint8_t*)0x7fff001fef0d = t595;
    *(uint8_t*)0x7fff001fef0c = t596;
    *(uint8_t*)0x7fff001fef0b = t597;
    *(uint8_t*)0x7fff001fef0a = t598;
    *(uint8_t*)0x7fff001fef09 = t599;
    *(uint64_t*)0x7fff001fef08 = v10832;

    // 0x180204d7b: mov qword ptr [rcx + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t600;
    *(uint8_t*)0x7fff001fefb6 = t601;
    *(uint8_t*)0x7fff001fefb5 = t602;
    *(uint8_t*)0x7fff001fefb4 = t603;
    *(uint8_t*)0x7fff001fefb3 = t604;
    *(uint8_t*)0x7fff001fefb2 = t605;
    *(uint8_t*)0x7fff001fefb1 = t606;
    *(uint64_t*)0x7fff001fefb0 = v10909;

    // 0x180204d89: mov qword ptr [rcx + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t607;
    *(uint8_t*)0x7fff001fefbe = t608;
    *(uint8_t*)0x7fff001fefbd = t609;
    *(uint8_t*)0x7fff001fefbc = t610;
    *(uint8_t*)0x7fff001fefbb = t611;
    *(uint8_t*)0x7fff001fefba = t612;
    *(uint8_t*)0x7fff001fefb9 = t613;
    *(uint64_t*)0x7fff001fefb8 = v10928;

    // 0x180204e01: mov qword ptr [rcx + 0x190], rsi
    *(uint64_t*)0x7fff001fefd0 = v11045;

    // 0x180204eb4: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t614;
    *(uint8_t*)0x7fff001fefde = t615;
    *(uint8_t*)0x7fff001fefdd = t616;
    *(uint8_t*)0x7fff001fefdc = t617;
    *(uint8_t*)0x7fff001fefdb = t618;
    *(uint8_t*)0x7fff001fefda = t619;
    *(uint8_t*)0x7fff001fefd9 = t620;
    *(uint64_t*)0x7fff001fefd8 = v11238;

    // 0x1803d0a20: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xa;
    *(uint64_t*)0x7fff001fee38 = 0x1803d0a25;

    // 0x1803d0a2d: call 0x1801987eb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xa;
    *(uint64_t*)0x7fff001feff8 = 0x1803d0a32;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001feff7 = t621;
    *(uint8_t*)0x7fff001feff6 = t622;
    *(uint8_t*)0x7fff001feff5 = t623;
    *(uint8_t*)0x7fff001feff4 = t624;
    *(uint8_t*)0x7fff001feff3 = t625;
    *(uint8_t*)0x7fff001feff2 = t626;
    *(uint8_t*)0x7fff001feff1 = t627;
    *(uint64_t*)0x7fff001feff0 = v11505;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fefef = t628;
    *(uint8_t*)0x7fff001fefee = t629;
    *(uint8_t*)0x7fff001fefed = t630;
    *(uint8_t*)0x7fff001fefec = t631;
    *(uint8_t*)0x7fff001fefeb = t632;
    *(uint8_t*)0x7fff001fefea = t633;
    *(uint8_t*)0x7fff001fefe9 = t634;
    *(uint64_t*)0x7fff001fefe8 = v11509;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fefe7 = t635;
    *(uint8_t*)0x7fff001fefe6 = t636;
    *(uint8_t*)0x7fff001fefe5 = t637;
    *(uint8_t*)0x7fff001fefe4 = t638;
    *(uint8_t*)0x7fff001fefe3 = t639;
    *(uint8_t*)0x7fff001fefe2 = t640;
    *(uint8_t*)0x7fff001fefe1 = t641;
    *(uint64_t*)0x7fff001fefe0 = v11525;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fefdf = t642;
    *(uint8_t*)0x7fff001fefde = t643;
    *(uint8_t*)0x7fff001fefdd = t644;
    *(uint8_t*)0x7fff001fefdc = t645;
    *(uint8_t*)0x7fff001fefdb = t646;
    *(uint8_t*)0x7fff001fefda = t647;
    *(uint8_t*)0x7fff001fefd9 = t648;
    *(uint64_t*)0x7fff001fefd8 = v11483;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t649;
    *(uint8_t*)0x7fff001fefd6 = t650;
    *(uint8_t*)0x7fff001fefd5 = t651;
    *(uint8_t*)0x7fff001fefd4 = t652;
    *(uint8_t*)0x7fff001fefd3 = t653;
    *(uint8_t*)0x7fff001fefd2 = t654;
    *(uint8_t*)0x7fff001fefd1 = t655;
    *(uint64_t*)0x7fff001fefd0 = v11517;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = 0x1801988b5;

    // 0x8d302f593a2b3643: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
