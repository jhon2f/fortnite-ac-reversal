# Devirtualized pseudocode — chain driver_1403f920f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f920f` |
| seed | `0xb73794a8a45e91ee` |
| insns_emulated | `1050` |
| expected_insns | `919` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 948 |
| raw mem_writes | 1111 |
| stmts after lifting | 2059 |
| constant-only writes before fold | 1164 |
| constant-only writes after fold  | 1164 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 602 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v4234 ^ v4232)
    t2 = (v4236 * v4232)
    t3 = (v4247 >> 0x3c)
    t4 = (v4256 >> 0x20)
    t5 = (v4258 >> (zext<64>(extract<7:0>(v4249)) & 0x3f))
    t6 = (v4265 ^ v4243)
    t7 = (v4287 * v4232)
    t8 = (v4300 ^ v4298)
    t9 = (v4302 * v4298)
   t10 = (v4313 >> 0x3c)
   t11 = (v4322 >> 0x20)
   t12 = (v4324 >> (zext<64>(extract<7:0>(v4315)) & 0x3f))
   t13 = (v4331 ^ v4309)
   t14 = (v4338 * v4298)
   t15 = (v4294 ^ v4345)
   t16 = (v4358 ^ v4356)
   t17 = (v4360 * v4356)
   t18 = (v4371 >> 0x3c)
   t19 = (v4380 >> 0x20)
   t20 = (v4382 >> (zext<64>(extract<7:0>(v4373)) & 0x3f))
   t21 = (v4396 ^ v4349)
   t22 = (v4389 ^ v4367)
   t23 = (v4405 * v4356)
   t24 = (v4412 ^ v4345)
   t25 = (v4423 ^ v4416)
   t26 = (v4425 | v4398)
   t27 = (v4441 ^ v4439)
   t28 = (v4443 * v4439)
   t29 = (v4454 >> 0x3c)
   t30 = (v4463 >> 0x20)
   t31 = (v4465 >> (zext<64>(extract<7:0>(v4456)) & 0x3f))
   t32 = (v4472 ^ v4450)
   t33 = (v4479 * v4439)
   t34 = (v4486 ^ v4345)
   t35 = (v4497 ^ v4490)
   t36 = (v4499 | v4432)
   t37 = concat(0x0, ((v4545 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4551)
   t39 = (v4103 ^ v4572)
   t40 = (v4574 * v4572)
   t41 = (v4585 >> 0x3c)
   t42 = (v4594 >> 0x20)
   t43 = (v4596 >> (zext<64>(extract<7:0>(v4587)) & 0x3f))
   t44 = (v4603 ^ v4581)
   t45 = (v4610 * v4572)
   t46 = (v4617 ^ v4345)
   t47 = (v4621 - v4628)
   t48 = (v4644 + v4636)
   t49 = (v4646 * v4559)
   t50 = (v4654 + v4628)
   t51 = (v4972 - v4700)
   t52 = (v5091 - v4700)
   t53 = (v5098 - v4995)
   t54 = (v5118 ^ v5114)
   t55 = (v5120 * v5114)
   t56 = (v5131 >> 0x3c)
   t57 = (v5140 >> 0x20)
   t58 = (v5142 >> (zext<64>(extract<7:0>(v5133)) & 0x3f))
   t59 = (v5156 + v5106)
   t60 = (v5149 ^ v5127)
   t61 = (v5166 * v5114)
   t62 = (v5179 ^ v5177)
   t63 = (v5181 * v5177)
   t64 = (v5192 >> 0x3c)
   t65 = (v5201 >> 0x20)
   t66 = (v5203 >> (zext<64>(extract<7:0>(v5194)) & 0x3f))
   t67 = (v5210 ^ v5188)
   t68 = (v5217 * v5177)
   t69 = (v5224 ^ v5173)
   t70 = (v5235 ^ v5228)
   t71 = (v5246 ^ v5244)
   t72 = (v5248 * v5244)
   t73 = (v5259 >> 0x3c)
   t74 = (v5268 >> 0x20)
   t75 = (v5270 >> (zext<64>(extract<7:0>(v5261)) & 0x3f))
   t76 = (v5277 ^ v5255)
   t77 = (v5284 * v5244)
   t78 = (v5291 ^ v5173)
   t79 = (v5302 ^ v5295)
   t80 = (v4995 + v5311)
   t81 = (v5315 + v4700)
   t82 = (v5338 - v5317)
   t83 = (v5317 + v4064)
   t84 = (v5304 | v5237)
   t85 = concat(0x7e1902, ((v5386 == 1) ? 0x1 : 0x0))
   t86 = (v5399 ^ v5397)
   t87 = (v5401 * v5397)
   t88 = (v5412 >> 0x3c)
   t89 = (v5421 >> 0x20)
   t90 = (v5423 >> (zext<64>(extract<7:0>(v5414)) & 0x3f))
   t91 = (v5430 ^ v5408)
   t92 = (v5437 * v5397)
   t93 = (v5444 ^ v5173)
   t94 = concat(0x0, ((v5463 == 1) ? 0x1 : 0x0))
   t95 = (v5116 ^ v5480)
   t96 = (v5482 * v5480)
   t97 = (v5493 >> 0x3c)
   t98 = (v5502 >> 0x20)
   t99 = (v5504 >> (zext<64>(extract<7:0>(v5495)) & 0x3f))
  t100 = (v5511 ^ v5489)
  t101 = (v5518 * v5480)
  t102 = (v5525 ^ v5173)
  t103 = (v5547 - v4700)
  t104 = (v5549 - v4995)
  t105 = (v5557 - v5311)
  t106 = (v5581 + v5573)
  t107 = -(v5672)
  t108 = (v5697 - v5693)
  t109 = (v5672 + v5719)
  t110 = -(v5719)
  t111 = (v5768 - v5775)
  t112 = (v5785 + v5777)
  t113 = (v5799 - v5775)
  t114 = (v5801 - v5795)
  t115 = (v5775 + v5821)
  t116 = -(v5821)
  t117 = zext<?>(v5872)
  t118 = zext<?>(v5880)
  t119 = zext<?>(v5919)
  t120 = (v5934 >> 0x19)
  t121 = zext<?>(v5963)
  t122 = zext<?>(v5966)
  t123 = concat(0x0, (((~(v5983) & ~(v5987)) == 1) ? 0x1 : 0x0))
  t124 = concat(0x0, (((~(v6000) & ~(v6004)) == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v6008)
  t126 = zext<?>(v6019)
  t127 = zext<?>(v6027)
  t128 = zext<?>(v6036)
  t129 = zext<?>(v6045)
  t130 = (v6037 << 0x19)
  t131 = (v6067 >> 0x32)
  t132 = zext<?>(v6087)
  t133 = concat(0x0, (((~(v6104) & ~(v6108)) == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v6112)
  t135 = concat(0x0, ((v6133 == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v6137)
  t137 = zext<?>(v6145)
  t138 = concat(0x0, (((~(v6162) & ~(v6166)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v6170)
  t140 = zext<?>(v6179)
  t141 = concat(0x0, ((v6200 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v6204)
  t143 = zext<?>(v6212)
  t144 = zext<?>(v6220)
  t145 = zext<?>(v6229)
  t146 = zext<?>(v6238)
  t147 = zext<?>(v6247)
  t148 = (v6256 & v6060)
  t149 = (v6248 << 0x32)
  t150 = (v6258 - v4105)
  t151 = (v6272 + v6265)
  t152 = zext<?>(v6296)
  t153 = zext<?>(v6299)
  t154 = zext<?>(v6307)
  t155 = (v6324 >> 0x18)
  t156 = zext<?>(v6333)
  t157 = zext<?>(v6336)
  t158 = zext<?>(v6355)
  t159 = zext<?>(v6358)
  t160 = concat(0x0, (((~(v6392) & ~(v6396)) == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v6412)
  t162 = zext<?>(v6428)
  t163 = zext<?>(v6437)
  t164 = (v6429 << 0x18)
  t165 = (v6294 >> 0x30)
  t166 = zext<?>(v6475)
  t167 = concat(0x0, (((~(v6547) & ~(v6551)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v6555)
  t169 = zext<?>(v6564)
  t170 = concat(0x0, ((v6585 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v6589)
  t172 = zext<?>(v6597)
  t173 = zext<?>(v6605)
  t174 = zext<?>(v6616)
  t175 = zext<?>(v6633)
  t176 = (v6644 & v6452)
  t177 = (v6642 << 0x30)
  t178 = (v6646 - v6660)
  t179 = (v6662 + v6653)
  t180 = (v6670 - v6288)
  t181 = (v6660 + v6692)
  t182 = -(v6692)
  t183 = (v6806 | v6808)
  t184 = (v6810 | v5078)
  t185 = concat(extract<63:8>(v6722), 0x0)
  t186 = (v7059 + v5529)
  t187 = (v7073 - v7081)
  t188 = (v7093 + v7085)
  t189 = (v7194 * v6804)
  t190 = (v7184 - v7202)
  t191 = (v7214 + v7206)
  t192 = (v7206 - v7224)
  t193 = (v7236 + v7228)
  t194 = (v7228 - v7246)
  t195 = (v7258 + v7250)
  t196 = (v7280 + v7272)
  t197 = (v7302 + v7202)
  t198 = (v7310 + v7224)
  t199 = (v7318 + v7246)
  t200 = (v7350 + v7342)
  t201 = (v7352 + v5595)
  t202 = (v7534 * v7532)
  t203 = (v7540 >> 0x20)
  t204 = (v7549 >> 0x3c)
  t205 = (v7542 >> (zext<64>(extract<7:0>(v7551)) & 0x3f))
  t206 = (v7558 ^ v7536)
  t207 = (v7567 * v7532)
  t208 = (v7574 ^ v7528)
  t209 = (v7530 << 0x30)
  t210 = (v7585 | v7424)
  t211 = (v7599 * v7578)
  t212 = -(v7601)
  t213 = (v7617 * v7578)
  t214 = (v7623 ^ v7528)
  t215 = (v7625 ^ v7619)
  t216 = (v7639 * v7578)
  t217 = (v7645 - v7641)
  t218 = (v7711 * v7709)
  t219 = (v7717 >> 0x20)
  t220 = (v7726 >> 0x3c)
  t221 = (v7719 >> (zext<64>(extract<7:0>(v7728)) & 0x3f))
  t222 = (v7735 ^ v7713)
  t223 = (v7742 * v7709)
  t224 = (v7749 ^ v7707)
  t225 = (v7760 * v7753)
  t226 = (v7766 ^ v7762)
  t227 = (v7775 * v7753)
  t228 = (v7781 ^ v7777)
  t229 = (v7790 * v7753)
  t230 = (v7796 ^ v7792)
  t231 = (v7815 * v7705)
  t232 = extract<127:64>((zext<?>(v7815) * zext<?>(v7705)))
  t233 = extract<63:0>(bvudiv(concat(v7818, v7817), 0x0))
  t234 = extract<63:0>(bvurem(concat(v7818, v7817), 0x0))
  t235 = extract<63:56>(v2048)
  t236 = extract<55:48>(v2048)
  t237 = extract<47:40>(v2048)
  t238 = extract<39:32>(v2048)
  t239 = extract<31:24>(v2048)
  t240 = extract<23:16>(v2048)
  t241 = extract<15:8>(v2048)
  t242 = extract<63:56>(v2050)
  t243 = extract<55:48>(v2050)
  t244 = extract<47:40>(v2050)
  t245 = extract<39:32>(v2050)
  t246 = extract<31:24>(v2050)
  t247 = extract<23:16>(v2050)
  t248 = extract<15:8>(v2050)
  t249 = extract<63:56>(v2054)
  t250 = extract<55:48>(v2054)
  t251 = extract<47:40>(v2054)
  t252 = extract<39:32>(v2054)
  t253 = extract<31:24>(v2054)
  t254 = extract<23:16>(v2054)
  t255 = extract<15:8>(v2054)
  t256 = extract<63:56>(v2058)
  t257 = extract<55:48>(v2058)
  t258 = extract<47:40>(v2058)
  t259 = extract<39:32>(v2058)
  t260 = extract<31:24>(v2058)
  t261 = extract<23:16>(v2058)
  t262 = extract<15:8>(v2058)
  t263 = extract<63:56>(v2056)
  t264 = extract<55:48>(v2056)
  t265 = extract<47:40>(v2056)
  t266 = extract<39:32>(v2056)
  t267 = extract<31:24>(v2056)
  t268 = extract<23:16>(v2056)
  t269 = extract<15:8>(v2056)
  t270 = extract<63:56>(v2051)
  t271 = extract<55:48>(v2051)
  t272 = extract<47:40>(v2051)
  t273 = extract<39:32>(v2051)
  t274 = extract<31:24>(v2051)
  t275 = extract<23:16>(v2051)
  t276 = extract<15:8>(v2051)
  t277 = extract<63:56>(v2053)
  t278 = extract<55:48>(v2053)
  t279 = extract<47:40>(v2053)
  t280 = extract<39:32>(v2053)
  t281 = extract<31:24>(v2053)
  t282 = extract<23:16>(v2053)
  t283 = extract<15:8>(v2053)
  t284 = extract<63:56>(v2055)
  t285 = extract<55:48>(v2055)
  t286 = extract<47:40>(v2055)
  t287 = extract<39:32>(v2055)
  t288 = extract<31:24>(v2055)
  t289 = extract<23:16>(v2055)
  t290 = extract<15:8>(v2055)
  t291 = extract<63:56>(v2057)
  t292 = extract<55:48>(v2057)
  t293 = extract<47:40>(v2057)
  t294 = extract<39:32>(v2057)
  t295 = extract<31:24>(v2057)
  t296 = extract<23:16>(v2057)
  t297 = extract<15:8>(v2057)
  t298 = extract<63:56>(v2403)
  t299 = extract<55:48>(v2403)
  t300 = extract<47:40>(v2403)
  t301 = extract<39:32>(v2403)
  t302 = extract<31:24>(v2403)
  t303 = extract<23:16>(v2403)
  t304 = extract<15:8>(v2403)
  t305 = extract<63:56>(v2059)
  t306 = extract<55:48>(v2059)
  t307 = extract<47:40>(v2059)
  t308 = extract<39:32>(v2059)
  t309 = extract<31:24>(v2059)
  t310 = extract<23:16>(v2059)
  t311 = extract<15:8>(v2059)
  t312 = extract<63:56>(v2049)
  t313 = extract<55:48>(v2049)
  t314 = extract<47:40>(v2049)
  t315 = extract<39:32>(v2049)
  t316 = extract<31:24>(v2049)
  t317 = extract<23:16>(v2049)
  t318 = extract<15:8>(v2049)
  t319 = extract<63:56>(v4077)
  t320 = extract<55:48>(v4077)
  t321 = extract<47:40>(v4077)
  t322 = extract<39:32>(v4077)
  t323 = extract<31:24>(v4077)
  t324 = extract<23:16>(v4077)
  t325 = extract<15:8>(v4077)
  t326 = extract<63:56>(v4090)
  t327 = extract<55:48>(v4090)
  t328 = extract<47:40>(v4090)
  t329 = extract<39:32>(v4090)
  t330 = extract<31:24>(v4090)
  t331 = extract<23:16>(v4090)
  t332 = extract<15:8>(v4090)
  t333 = extract<63:56>(v4105)
  t334 = extract<55:48>(v4105)
  t335 = extract<47:40>(v4105)
  t336 = extract<39:32>(v4105)
  t337 = extract<31:24>(v4105)
  t338 = extract<23:16>(v4105)
  t339 = extract<15:8>(v4105)
  t340 = extract<63:56>(v4118)
  t341 = extract<55:48>(v4118)
  t342 = extract<47:40>(v4118)
  t343 = extract<39:32>(v4118)
  t344 = extract<31:24>(v4118)
  t345 = extract<23:16>(v4118)
  t346 = extract<15:8>(v4118)
  t347 = extract<63:56>(v4131)
  t348 = extract<55:48>(v4131)
  t349 = extract<47:40>(v4131)
  t350 = extract<39:32>(v4131)
  t351 = extract<31:24>(v4131)
  t352 = extract<23:16>(v4131)
  t353 = extract<15:8>(v4131)
  t354 = extract<63:56>(v4144)
  t355 = extract<55:48>(v4144)
  t356 = extract<47:40>(v4144)
  t357 = extract<39:32>(v4144)
  t358 = extract<31:24>(v4144)
  t359 = extract<23:16>(v4144)
  t360 = extract<15:8>(v4144)
  t361 = (extract<31:0>(v4549) & 0x1)
  t362 = extract<63:56>(v4552)
  t363 = extract<55:48>(v4552)
  t364 = extract<47:40>(v4552)
  t365 = extract<39:32>(v4552)
  t366 = extract<31:24>(v4551)
  t367 = extract<23:16>(v4551)
  t368 = extract<15:8>(v4551)
  t369 = (v5448 - v5455)
  t370 = extract<63:56>(v5529)
  t371 = extract<55:48>(v5529)
  t372 = extract<47:40>(v5529)
  t373 = extract<39:32>(v5529)
  t374 = extract<31:24>(v5529)
  t375 = extract<23:16>(v5529)
  t376 = extract<15:8>(v5529)
  t377 = extract<63:56>(v5595)
  t378 = extract<55:48>(v5595)
  t379 = extract<47:40>(v5595)
  t380 = extract<39:32>(v5595)
  t381 = extract<31:24>(v5595)
  t382 = extract<23:16>(v5595)
  t383 = extract<15:8>(v5595)
  t384 = extract<63:56>(v5849)
  t385 = extract<55:48>(v5849)
  t386 = extract<47:40>(v5849)
  t387 = extract<39:32>(v5849)
  t388 = extract<31:24>(v5849)
  t389 = extract<23:16>(v5849)
  t390 = extract<15:8>(v5849)
  t391 = extract<31:0>(v5870)
  t392 = (v5880 & 0x1ffffff)
  t393 = extract<31:0>(v5938)
  t394 = -(v5919)
  t395 = (v5963 + extract<31:0>(v5989))
  t396 = (v6008 & 0x1ffffff)
  t397 = (v6008 - v5966)
  t398 = (v6027 - extract<31:0>(v6006))
  t399 = (0x1ffffff & v6036)
  t400 = extract<31:0>(v6069)
  t401 = -(v6019)
  t402 = (extract<31:0>(v5938) + extract<31:0>(v5989))
  t403 = (v6112 & 0x1ffffff)
  t404 = (extract<31:0>(v6135) & extract<31:0>(v5989))
  t405 = (v6137 | extract<31:0>(v6110))
  t406 = (v6045 - v6019)
  t407 = (v5966 + extract<31:0>(v6006))
  t408 = -(v6170)
  t409 = (v6179 & 0x1ffffff)
  t410 = (extract<31:0>(v6202) & extract<31:0>(v6006))
  t411 = (v6204 | extract<31:0>(v6168))
  t412 = (v6212 + v6087)
  t413 = (v6229 + v6145)
  t414 = (v6238 - v6220)
  t415 = extract<31:0>(v6294)
  t416 = (v6296 & 0xffffff)
  t417 = (v5880 & 0xffffff)
  t418 = extract<31:0>(v6326)
  t419 = (v6333 & 0xffffff)
  t420 = -(v6307)
  t421 = (v6355 & 0xffffff)
  t422 = -(extract<31:0>(v6400))
  t423 = (0xffffff & v6428)
  t424 = extract<31:0>(v6466)
  t425 = (v6437 - v6412)
  t426 = (v6358 + extract<31:0>(v6400))
  t427 = -(v6555)
  t428 = (v6564 & 0xffffff)
  t429 = (extract<31:0>(v6587) & extract<31:0>(v6400))
  t430 = (v6589 | extract<31:0>(v6553))
  t431 = (v6597 + v6475)
  t432 = (v6616 - v6605)
  t433 = extract<63:56>(v6943)
  t434 = extract<55:48>(v6943)
  t435 = extract<47:40>(v6943)
  t436 = extract<39:32>(v6943)
  t437 = extract<31:24>(v6943)
  t438 = extract<23:16>(v6943)
  t439 = extract<15:8>(v6943)
  t440 = extract<63:56>(v5758)
  t441 = extract<55:48>(v5758)
  t442 = extract<47:40>(v5758)
  t443 = extract<39:32>(v5758)
  t444 = extract<31:24>(v5758)
  t445 = extract<23:16>(v5758)
  t446 = extract<15:8>(v5758)
  t447 = extract<63:56>(v6967)
  t448 = extract<55:48>(v6967)
  t449 = extract<47:40>(v6967)
  t450 = extract<39:32>(v6967)
  t451 = extract<31:24>(v6967)
  t452 = extract<23:16>(v6967)
  t453 = extract<15:8>(v6967)
  t454 = extract<63:56>(v6722)
  t455 = extract<55:48>(v6722)
  t456 = extract<47:40>(v6722)
  t457 = extract<39:32>(v6722)
  t458 = extract<31:24>(v6722)
  t459 = extract<23:16>(v6722)
  t460 = extract<15:8>(v6722)
  t461 = extract<63:56>(v7406)
  t462 = extract<55:48>(v7406)
  t463 = extract<47:40>(v7406)
  t464 = extract<39:32>(v7406)
  t465 = extract<31:24>(v7406)
  t466 = extract<23:16>(v7406)
  t467 = extract<15:8>(v7406)
  t468 = extract<63:56>(v7414)
  t469 = extract<55:48>(v7414)
  t470 = extract<47:40>(v7414)
  t471 = extract<39:32>(v7414)
  t472 = extract<31:24>(v7414)
  t473 = extract<23:16>(v7414)
  t474 = extract<15:8>(v7414)
  t475 = extract<63:56>(v7446)
  t476 = extract<55:48>(v7446)
  t477 = extract<47:40>(v7446)
  t478 = extract<39:32>(v7446)
  t479 = extract<31:24>(v7446)
  t480 = extract<23:16>(v7446)
  t481 = extract<15:8>(v7446)
  t482 = extract<63:56>(v7444)
  t483 = extract<55:48>(v7444)
  t484 = extract<47:40>(v7444)
  t485 = extract<39:32>(v7444)
  t486 = extract<31:24>(v7444)
  t487 = extract<23:16>(v7444)
  t488 = extract<15:8>(v7444)
  t489 = extract<63:56>(v7528)
  t490 = extract<55:48>(v7528)
  t491 = extract<47:40>(v7528)
  t492 = extract<39:32>(v7528)
  t493 = extract<31:24>(v7528)
  t494 = extract<23:16>(v7528)
  t495 = extract<15:8>(v7528)
  t496 = extract<63:56>(v7578)
  t497 = extract<55:48>(v7578)
  t498 = extract<47:40>(v7578)
  t499 = extract<39:32>(v7578)
  t500 = extract<31:24>(v7578)
  t501 = extract<23:16>(v7578)
  t502 = extract<15:8>(v7578)
  t503 = (v7783 & v7768)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400df9bb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14120502d: mov rbp, rsp
    rbp = v2770;

    // 0x141205037: mov r13, r12
    r13 = v2673;

    // 0x14120503a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141205042: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141205071: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141205084: mov rsi, rcx
    rsi = v2794;

    // 0x141205087: mov rbx, rcx
    rbx = v2794;

    // 0x1412050aa: mov r9, rcx
    r9 = v2886;

    // 0x1412050ad: mov r10, rcx
    r10 = v2886;

    // 0x1412050b0: xor r9, r8
    r9 = v2888;

    // 0x1412050b7: mov rcx, r9
    rcx = v2901;

    // 0x1412050be: mov rdx, r9
    rdx = v2901;

    // 0x1412050e6: mov r8, r10
    r8 = v2892;

    // 0x1412050e9: xor r8, rdi
    r8 = v2951;

    // 0x1412050f0: mov rcx, r8
    rcx = v2962;

    // 0x1412050f7: mov rax, r8
    rax = v2962;

    // 0x141205115: mov r8, r10
    r8 = v2892;

    // 0x14120511c: xor r8, rdi
    r8 = v3009;

    // 0x141205123: mov rcx, r8
    rcx = v3031;

    // 0x14120512a: mov r9, r8
    r9 = v3031;

    // 0x14120516d: mov r11, rdx
    r11 = v3107;

    // 0x141205172: or rdi, rcx
    rdi = v3062;

    // 0x141205189: mov r9, r10
    r9 = v2892;

    // 0x14120518c: xor r9, r8
    r9 = v3157;

    // 0x141205193: mov rcx, r9
    rcx = v3168;

    // 0x14120519a: mov r10, r9
    r10 = v3168;

    // 0x1412051cc: imul r15, rax
    r15 = v2932;

    // 0x1412051d0: mov rdi, rax
    rdi = v3239;

    // 0x1412051d6: mov r9, qword ptr [rbp - 0x18]
    r9 = v2829;

    // 0x1412051da: imul r15, r9
    r15 = v3252;

    // 0x141205212: mov rcx, rbx
    rcx = v2859;

    // 0x14120526a: imul r10, rdi
    r10 = v3396;

    // 0x141205271: imul r10, r9
    r10 = v3436;

    // 0x141205289: mov rax, qword ptr [r13 + 0xa8]
    rax = v2315;

    // 0x141205290: mov rcx, rax
    rcx = v3477;

    // 0x1412052ba: imul r11, rdi
    r11 = v3510;

    // 0x1412052df: imul r11, r9
    r11 = v3522;

    // 0x141205331: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3297;

    // 0x141205339: add r14, r9
    r14 = v3647;

    // 0x141205346: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2842;

    // 0x14120534a: mov rax, rbx
    rax = v3671;

    // 0x14120534d: xor rax, r9
    rax = v3669;

    // 0x141205354: mov rcx, rax
    rcx = v3682;

    // 0x14120535b: mov r12, rax
    r12 = v3682;

    // 0x141205372: mov rax, rbx
    rax = v3671;

    // 0x141205375: xor rax, r13
    rax = v3718;

    // 0x14120537c: mov rcx, rax
    rcx = v3729;

    // 0x141205383: mov rdx, rax
    rdx = v3729;

    // 0x1412053a5: mov rax, rbx
    rax = v3671;

    // 0x1412053a8: xor rax, rsi
    rax = v3780;

    // 0x1412053af: mov rcx, rax
    rcx = v3791;

    // 0x1412053b6: mov r13, rax
    r13 = v3791;

    // 0x1412053f2: mov rsi, rbx
    rsi = v3671;

    // 0x1412053f5: xor rsi, rax
    rsi = v3868;

    // 0x1412053fc: mov rcx, rsi
    rcx = v3879;

    // 0x141205403: mov r13, rsi
    r13 = v3879;

    // 0x141205424: mov rcx, rdi
    rcx = v3655;

    // 0x141205427: mov r8, qword ptr [rbp - 0x28]
    r8 = v3358;

    // 0x141205439: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3458;

    // 0x141205441: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3582;

    // 0x141205461: xor rbx, rax
    rbx = v3992;

    // 0x141205468: mov rcx, rbx
    rcx = v4001;

    // 0x14120546f: mov r12, rbx
    r12 = v4001;

    // 0x141205494: mov rbx, r9
    rbx = v3943;

    // 0x141205497: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2792;

    // 0x14120549e: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x1412054a5: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x1412054b0: mov rax, qword ptr [rdx + 0x30]
    rax = v2050;

    // 0x1412054b8: mov rax, qword ptr [rdx + 0x50]
    rax = v2054;

    // 0x1412054bc: mov rsi, qword ptr [rdx + 0xe8]
    rsi = v2051;

    // 0x1412054c7: mov rsi, qword ptr [rdx + 0x150]
    rsi = v2403;

    // 0x1412054d2: mov rsi, qword ptr [rdx + 0x158]
    rsi = v2059;

    // 0x1412054dd: mov rdx, qword ptr [rdx + 0x170]
    rdx = v2049;

    // 0x14120550d: mov r9, qword ptr [rbp - 0x50]
    r9 = v3822;

    // 0x141205521: mov r12, qword ptr [rbp - 0x60]
    r12 = v2796;

    // 0x141205535: mov rdi, rax
    rdi = v4103;

    // 0x141205538: xor rdi, rsi
    rdi = t1;

    // 0x14120553b: imul rdi, rsi
    rdi = t2;

    // 0x14120553f: mov rcx, rdi
    rcx = v4243;

    // 0x141205542: shr rcx, 0x3c
    rcx = t3;

    // 0x141205546: mov r8, rdi
    r8 = v4243;

    // 0x141205549: shr r8, 0x20
    r8 = t4;

    // 0x14120554d: shr r8, cl
    r8 = t5;

    // 0x141205554: mov r10, qword ptr [rbp - 0x10]
    r10 = v3961;

    // 0x14120555c: xor r8, rdi
    r8 = t6;

    // 0x14120555f: imul r8, rsi
    r8 = t7;

    // 0x14120556d: mov r10, rax
    r10 = v4103;

    // 0x141205570: xor r10, rdi
    r10 = t8;

    // 0x141205573: imul r10, rdi
    r10 = t9;

    // 0x141205577: mov rcx, r10
    rcx = v4309;

    // 0x14120557a: shr rcx, 0x3c
    rcx = t10;

    // 0x14120557e: mov rsi, r10
    rsi = v4309;

    // 0x141205581: shr rsi, 0x20
    rsi = t11;

    // 0x141205585: shr rsi, cl
    rsi = t12;

    // 0x141205588: xor rsi, r10
    rsi = t13;

    // 0x14120558b: imul rsi, rdi
    rsi = t14;

    // 0x14120558f: xor r8, rsi
    r8 = t15;

    // 0x14120559c: mov r10, rax
    r10 = v4103;

    // 0x14120559f: xor r10, rdi
    r10 = t16;

    // 0x1412055a2: imul r10, rdi
    r10 = t17;

    // 0x1412055a6: mov rcx, r10
    rcx = v4367;

    // 0x1412055a9: shr rcx, 0x3c
    rcx = t18;

    // 0x1412055ad: mov r11, r10
    r11 = v4367;

    // 0x1412055b0: shr r11, 0x20
    r11 = t19;

    // 0x1412055b4: shr r11, cl
    r11 = t20;

    // 0x1412055c1: xor rcx, r8
    rcx = t21;

    // 0x1412055c4: xor r11, r10
    r11 = t22;

    // 0x1412055c7: imul r11, rdi
    r11 = t23;

    // 0x1412055cb: xor r11, rsi
    r11 = t24;

    // 0x1412055d8: xor r8, r11
    r8 = t25;

    // 0x1412055db: or r8, rcx
    r8 = t26;

    // 0x1412055e8: mov r10, rax
    r10 = v4103;

    // 0x1412055eb: xor r10, rdi
    r10 = t27;

    // 0x1412055ee: imul r10, rdi
    r10 = t28;

    // 0x1412055f2: mov rcx, r10
    rcx = v4450;

    // 0x1412055f5: shr rcx, 0x3c
    rcx = t29;

    // 0x1412055f9: mov r11, r10
    r11 = v4450;

    // 0x1412055fc: shr r11, 0x20
    r11 = t30;

    // 0x141205600: shr r11, cl
    r11 = t31;

    // 0x141205603: xor r11, r10
    r11 = t32;

    // 0x141205606: imul r11, rdi
    r11 = t33;

    // 0x14120560a: xor r11, rsi
    r11 = t34;

    // 0x141205617: xor rcx, r11
    rcx = t35;

    // 0x14120562e: sub rdi, r9
    rdi = v4526;

    // 0x141205631: imul rdi, r10
    rdi = v4528;

    // 0x141205635: or rcx, r8
    rcx = t36;

    // 0x14120563d: sete cl
    rcx = t37;

    // 0x141205640: and ecx, edx
    rcx = t38;

    // 0x141205642: mov r10, rcx
    r10 = v4552;

    // 0x141205656: xor rax, rdx
    rax = t39;

    // 0x141205659: imul rax, rdx
    rax = t40;

    // 0x14120565d: mov rcx, rax
    rcx = v4581;

    // 0x141205660: shr rcx, 0x3c
    rcx = t41;

    // 0x141205664: mov r8, rax
    r8 = v4581;

    // 0x141205667: shr r8, 0x20
    r8 = t42;

    // 0x14120566b: shr r8, cl
    r8 = t43;

    // 0x14120566e: xor r8, rax
    r8 = t44;

    // 0x141205671: imul r8, rdx
    r8 = t45;

    // 0x141205675: xor r8, rsi
    r8 = t46;

    // 0x141205678: add rdi, r9
    rdi = v4536;

    // 0x14120567b: sub r8, rdi
    r8 = t47;

    // 0x141205688: add rax, r8
    rax = t48;

    // 0x14120568b: imul rax, r10
    rax = t49;

    // 0x141205699: mov r9, qword ptr [rbp - 0x58]
    r9 = v2842;

    // 0x14120569d: mov r8, r9
    r8 = v4660;

    // 0x1412056a0: xor r8, rsi
    r8 = v4658;

    // 0x1412056a7: mov rcx, r8
    rcx = v4671;

    // 0x1412056ae: mov rdx, r8
    rdx = v4671;

    // 0x1412056b8: add rax, rdi
    rax = t50;

    // 0x1412056cc: mov rdi, r9
    rdi = v4660;

    // 0x1412056cf: xor rdi, rsi
    rdi = v4719;

    // 0x1412056d6: mov rcx, rdi
    rcx = v4730;

    // 0x1412056dd: mov r8, rdi
    r8 = v4730;

    // 0x1412056fe: mov r10, rcx
    r10 = v4779;

    // 0x141205712: mov r8, r9
    r8 = v4660;

    // 0x141205715: xor r8, rdi
    r8 = v4799;

    // 0x14120571c: mov rcx, r8
    rcx = v4810;

    // 0x141205723: mov rsi, r8
    rsi = v4810;

    // 0x141205741: mov r8, r9
    r8 = v4660;

    // 0x141205744: xor r8, rdi
    r8 = v4857;

    // 0x14120574b: mov rcx, r8
    rcx = v4868;

    // 0x141205752: mov r9, r8
    r9 = v4868;

    // 0x141205769: mov rsi, rcx
    rsi = v4899;

    // 0x14120578a: mov rdi, rcx
    rdi = v4939;

    // 0x141205794: mov r11, qword ptr [rbp - 0x18]
    r11 = v2829;

    // 0x14120579e: mov r15, r12
    r15 = v4220;

    // 0x1412057ab: sub rdx, rax
    rdx = t51;

    // 0x1412057b8: imul rdx, rcx
    rdx = v4974;

    // 0x1412057bc: mov rcx, rsi
    rcx = v4906;

    // 0x1412057d6: mov r9, qword ptr [rbp - 0x40]
    r9 = v2892;

    // 0x1412057da: xor r9, rdi
    r9 = v5024;

    // 0x1412057e1: mov rcx, r9
    rcx = v5035;

    // 0x1412057e8: mov rsi, r9
    rsi = v5035;

    // 0x1412057fc: mov r13, r8
    r13 = v5071;

    // 0x14120580a: sub rsi, rax
    rsi = t52;

    // 0x14120580d: sub rsi, rdx
    rsi = t53;

    // 0x14120581a: mov r12, qword ptr [rbp - 0x68]
    r12 = v4144;

    // 0x14120581e: mov r8, r12
    r8 = v5116;

    // 0x141205821: xor r8, rdi
    r8 = t54;

    // 0x141205824: imul r8, rdi
    r8 = t55;

    // 0x141205828: mov rcx, r8
    rcx = v5127;

    // 0x14120582b: shr rcx, 0x3c
    rcx = t56;

    // 0x14120582f: mov r10, r8
    r10 = v5127;

    // 0x141205832: shr r10, 0x20
    r10 = t57;

    // 0x141205836: shr r10, cl
    r10 = t58;

    // 0x141205843: add r9, rsi
    r9 = t59;

    // 0x141205846: xor r10, r8
    r10 = t60;

    // 0x141205849: imul r10, rdi
    r10 = t61;

    // 0x141205857: mov rdi, r12
    rdi = v5116;

    // 0x14120585a: xor rdi, rsi
    rdi = t62;

    // 0x14120585d: imul rdi, rsi
    rdi = t63;

    // 0x141205861: mov rcx, rdi
    rcx = v5188;

    // 0x141205864: shr rcx, 0x3c
    rcx = t64;

    // 0x141205868: mov r8, rdi
    r8 = v5188;

    // 0x14120586b: shr r8, 0x20
    r8 = t65;

    // 0x14120586f: shr r8, cl
    r8 = t66;

    // 0x141205872: xor r8, rdi
    r8 = t67;

    // 0x141205875: imul r8, rsi
    r8 = t68;

    // 0x141205879: xor r8, r10
    r8 = t69;

    // 0x141205886: xor rsi, r8
    rsi = t70;

    // 0x141205893: mov r8, r12
    r8 = v5116;

    // 0x141205896: xor r8, rdi
    r8 = t71;

    // 0x141205899: imul r8, rdi
    r8 = t72;

    // 0x14120589d: mov rcx, r8
    rcx = v5255;

    // 0x1412058a0: shr rcx, 0x3c
    rcx = t73;

    // 0x1412058a4: mov r11, r8
    r11 = v5255;

    // 0x1412058a7: shr r11, 0x20
    r11 = t74;

    // 0x1412058ab: shr r11, cl
    r11 = t75;

    // 0x1412058ae: xor r11, r8
    r11 = t76;

    // 0x1412058b1: imul r11, rdi
    r11 = t77;

    // 0x1412058b5: xor r11, r10
    r11 = t78;

    // 0x1412058c2: xor rcx, r11
    rcx = t79;

    // 0x1412058c5: imul r9, r13
    r9 = v5158;

    // 0x1412058c9: lea r14, [rdx + r9]
    r14 = t80;

    // 0x1412058cd: add r14, rax
    r14 = t81;

    // 0x1412058d3: mov r11, r15
    r11 = v4970;

    // 0x1412058d6: mov r8, qword ptr [rbp - 0x20]
    r8 = v3297;

    // 0x1412058e7: sub r15, r14
    r15 = t82;

    // 0x1412058ea: add r14, qword ptr [rbp - 0x30]
    r14 = t83;

    // 0x1412058f9: add r14, r15
    r14 = v5348;

    // 0x1412058fc: or rcx, rsi
    rcx = t84;

    // 0x1412058ff: sete bl
    rbx = t85;

    // 0x14120590f: mov rdi, r12
    rdi = v5116;

    // 0x141205912: xor rdi, rsi
    rdi = t86;

    // 0x141205915: imul rdi, rsi
    rdi = t87;

    // 0x141205919: mov rcx, rdi
    rcx = v5408;

    // 0x14120591c: shr rcx, 0x3c
    rcx = t88;

    // 0x141205920: mov r8, rdi
    r8 = v5408;

    // 0x141205923: shr r8, 0x20
    r8 = t89;

    // 0x141205927: shr r8, cl
    r8 = t90;

    // 0x14120592a: xor r8, rdi
    r8 = t91;

    // 0x14120592d: imul r8, rsi
    r8 = t92;

    // 0x141205931: xor r8, r10
    r8 = t93;

    // 0x141205946: sete sil
    rsi = t94;

    // 0x14120594f: mov r8, rsi
    r8 = v5471;

    // 0x14120595c: xor r12, rsi
    r12 = t95;

    // 0x14120595f: imul r12, rsi
    r12 = t96;

    // 0x141205963: mov rcx, r12
    rcx = v5489;

    // 0x141205966: shr rcx, 0x3c
    rcx = t97;

    // 0x14120596a: mov rbx, r12
    rbx = v5489;

    // 0x14120596d: shr rbx, 0x20
    rbx = t98;

    // 0x141205971: shr rbx, cl
    rbx = t99;

    // 0x141205974: xor rbx, r12
    rbx = t100;

    // 0x141205977: imul rbx, rsi
    rbx = t101;

    // 0x14120597b: xor rbx, r10
    rbx = t102;

    // 0x141205982: mov rcx, rbx
    rcx = v5529;

    // 0x141205985: sub rcx, rax
    rcx = t103;

    // 0x141205988: sub rcx, rdx
    rcx = t104;

    // 0x14120598b: sub rcx, r9
    rcx = t105;

    // 0x14120598e: sub rcx, r15
    rcx = v5565;

    // 0x14120599b: add rax, rcx
    rax = t106;

    // 0x1412059a2: add rax, r14
    rax = v5373;

    // 0x1412059b2: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4157;

    // 0x1412059b6: mov rax, rsi
    rax = v5631;

    // 0x1412059bf: mov rdi, r11
    rdi = v5327;

    // 0x1412059c8: mov r15, rsi
    r15 = v5631;

    // 0x1412059cb: mov rdx, rsi
    rdx = v5631;

    // 0x1412059d1: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4077;

    // 0x1412059d8: sub rax, rcx
    rax = t107;

    // 0x1412059df: imul rax, r13
    rax = v5674;

    // 0x1412059e3: sub r15, rcx
    r15 = t107;

    // 0x1412059e6: sub r15, rax
    r15 = t108;

    // 0x1412059e9: mov r11, qword ptr [rbp - 0x18]
    r11 = v5356;

    // 0x1412059f1: add r15, rax
    r15 = v5693;

    // 0x1412059f4: add rcx, r15
    rcx = t109;

    // 0x1412059f7: neg r15
    r15 = t110;

    // 0x141205a02: add r15, rcx
    r15 = v5727;

    // 0x141205a12: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4090;

    // 0x141205a16: sub rax, rsi
    rax = t111;

    // 0x141205a23: add rcx, rax
    rcx = t112;

    // 0x141205a26: imul rcx, r13
    rcx = v5787;

    // 0x141205a2a: mov rax, qword ptr [rbp - 0x28]
    rax = v4118;

    // 0x141205a2e: sub rax, rsi
    rax = t113;

    // 0x141205a31: sub rax, rcx
    rax = t114;

    // 0x141205a38: add rax, rcx
    rax = v5795;

    // 0x141205a3b: add rsi, rax
    rsi = t115;

    // 0x141205a3e: neg rax
    rax = t116;

    // 0x141205a45: add rax, rsi
    rax = v5829;

    // 0x141205a4e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4131;

    // 0x141205a52: or eax, ecx
    rax = t117;

    // 0x141205a54: lea r13d, [rdx + rcx]
    r13 = t118;

    // 0x141205a58: mov r8, rcx
    r8 = v5870;

    // 0x141205a5b: mov r12d, r13d
    r12 = t118;

    // 0x141205a6b: mov rcx, rdx
    rcx = v5663;

    // 0x141205a71: mov esi, r13d
    rsi = t118;

    // 0x141205a74: and esi, r9d
    rsi = t119;

    // 0x141205a7a: mov rax, r8
    rax = v5883;

    // 0x141205a7d: mov rbx, r8
    rbx = v5883;

    // 0x141205a80: shr rax, 0x19
    rax = t120;

    // 0x141205a84: mov r14, rcx
    r14 = v5908;

    // 0x141205a91: lea r8d, [r14 + rax]
    r8 = t121;

    // 0x141205a95: or r14d, eax
    r14 = t122;

    // 0x141205a9c: seta dil
    rdi = t123;

    // 0x141205aa6: seta r11b
    r11 = t124;

    // 0x141205aaa: add r8d, edi
    r8 = t125;

    // 0x141205aad: mov edx, r8d
    rdx = t125;

    // 0x141205ab0: and edx, r9d
    rdx = t126;

    // 0x141205ab3: sub r8d, r14d
    r8 = t127;

    // 0x141205ab6: sub r8d, r11d
    r8 = t128;

    // 0x141205ab9: and r9d, r8d
    r9 = t129;

    // 0x141205abc: shl r8, 0x19
    r8 = t130;

    // 0x141205ac0: or r12, r8
    r12 = v6053;

    // 0x141205ac3: mov rsi, rbx
    rsi = v5936;

    // 0x141205ac6: shr rsi, 0x32
    rsi = t131;

    // 0x141205aca: mov rbx, rcx
    rbx = v5908;

    // 0x141205ad4: or r8d, esi
    r8 = t132;

    // 0x141205adc: seta cl
    rcx = t133;

    // 0x141205adf: add eax, edi
    rax = t134;

    // 0x141205ae9: sete r10b
    r10 = t135;

    // 0x141205aed: and r10d, edi
    r10 = t136;

    // 0x141205af0: or r10d, ecx
    r10 = t137;

    // 0x141205af8: seta al
    rax = t138;

    // 0x141205afb: add r14d, r11d
    r14 = t139;

    // 0x141205afe: neg r14d
    r14 = t140;

    // 0x141205b0a: sete cl
    rcx = t141;

    // 0x141205b0d: and ecx, r11d
    rcx = t142;

    // 0x141205b10: or ecx, eax
    rcx = t143;

    // 0x141205b12: add ecx, r8d
    rcx = t144;

    // 0x141205b15: add ebx, esi
    rbx = t145;

    // 0x141205b17: add ebx, r10d
    rbx = t146;

    // 0x141205b1a: sub ebx, ecx
    rbx = t147;

    // 0x141205b26: and r9, r12
    r9 = t148;

    // 0x141205b29: shl rbx, 0x32
    rbx = t149;

    // 0x141205b2d: sub r9, qword ptr [rbp - 0x80]
    r9 = t150;

    // 0x141205b31: add r9, rbx
    r9 = t151;

    // 0x141205b34: imul r9, qword ptr [rbp - 0x10]
    r9 = v6280;

    // 0x141205b3f: mov r11, qword ptr [rbp - 0x78]
    r11 = v4131;

    // 0x141205b43: mov eax, r11d
    rax = t152;

    // 0x141205b46: and eax, r14d
    rax = t153;

    // 0x141205b49: and r13d, r14d
    r13 = t154;

    // 0x141205b4c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5887;

    // 0x141205b53: mov r10, r11
    r10 = v6294;

    // 0x141205b56: shr r10, 0x18
    r10 = t155;

    // 0x141205b5a: mov esi, r10d
    rsi = t156;

    // 0x141205b5d: and esi, r14d
    rsi = t157;

    // 0x141205b60: mov r12, qword ptr [rbp - 0x70]
    r12 = v4157;

    // 0x141205b64: mov rcx, r12
    rcx = v6344;

    // 0x141205b6b: lea r8d, [rcx + r10]
    r8 = t158;

    // 0x141205b6f: or r10d, ecx
    r10 = t159;

    // 0x141205b7f: mov r13, rdi
    r13 = v6317;

    // 0x141205b82: seta al
    rax = t160;

    // 0x141205b85: add r8d, edx
    r8 = t158;

    // 0x141205b88: mov edi, r8d
    rdi = t158;

    // 0x141205b8b: and edi, r14d
    rdi = t161;

    // 0x141205b91: sub r8d, eax
    r8 = t162;

    // 0x141205b94: and r14d, r8d
    r14 = t163;

    // 0x141205b97: shl r8, 0x18
    r8 = t164;

    // 0x141205b9b: or r13, r8
    r13 = v6445;

    // 0x141205ba2: shr r11, 0x30
    r11 = t165;

    // 0x141205ba9: or ebx, r11d
    rbx = t166;

    // 0x141205bcd: seta cl
    rcx = t167;

    // 0x141205bd0: add r10d, eax
    r10 = t168;

    // 0x141205bd3: neg r10d
    r10 = t169;

    // 0x141205bdf: sete dl
    rdx = t170;

    // 0x141205be2: and edx, eax
    rdx = t171;

    // 0x141205be4: or edx, ecx
    rdx = t172;

    // 0x141205be6: add edx, ebx
    rdx = t173;

    // 0x141205be8: mov rax, r12
    rax = v6459;

    // 0x141205beb: add eax, r11d
    rax = t174;

    // 0x141205bee: add eax, esi
    rax = t174;

    // 0x141205bf0: sub eax, edx
    rax = t175;

    // 0x141205bf2: mov rcx, rax
    rcx = v6634;

    // 0x141205bff: and rdx, r13
    rdx = t176;

    // 0x141205c02: shl rcx, 0x30
    rcx = t177;

    // 0x141205c06: mov rax, qword ptr [rbp - 0x80]
    rax = v4105;

    // 0x141205c0a: sub rdx, rax
    rdx = t178;

    // 0x141205c0d: add rdx, rcx
    rdx = t179;

    // 0x141205c10: sub rdx, r9
    rdx = t180;

    // 0x141205c13: mov r12, qword ptr [rbp - 0x18]
    r12 = v5356;

    // 0x141205c1b: add rdx, r9
    rdx = v6288;

    // 0x141205c1e: add rax, rdx
    rax = t181;

    // 0x141205c21: neg rdx
    rdx = t182;

    // 0x141205c24: mov r13, qword ptr [rbp - 0x40]
    r13 = v5478;

    // 0x141205c2c: add rdx, rax
    rdx = v6700;

    // 0x141205c3d: mov r9, qword ptr [rbp - 0x58]
    r9 = v2842;

    // 0x141205c45: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4187;

    // 0x141205c4c: mov rsi, r10
    rsi = v6740;

    // 0x141205c5d: mov rax, rsi
    rax = v6744;

    // 0x141205c64: add rax, r8
    rax = v6736;

    // 0x141205c79: add rdi, rsi
    rdi = v6764;

    // 0x141205c7c: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4508;

    // 0x141205c84: add rax, rdi
    rax = v6784;

    // 0x141205c87: sub rsi, rdi
    rsi = v6764;

    // 0x141205c8a: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4552;

    // 0x141205c91: mov rdi, r11
    rdi = v6804;

    // 0x141205c94: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4982;

    // 0x141205c9b: or rdi, r14
    rdi = t183;

    // 0x141205c9e: or rdi, qword ptr [rbp - 0x10]
    rdi = t184;

    // 0x141205ca6: add rcx, rsi
    rcx = v6796;

    // 0x141205cbb: add rdi, rsi
    rdi = v6796;

    // 0x141205cbe: add rax, rcx
    rax = v6836;

    // 0x141205cc1: sub rdi, rcx
    rdi = v6846;

    // 0x141205cc4: mov rcx, r13
    rcx = v6716;

    // 0x141205cc7: or rcx, r12
    rcx = v6686;

    // 0x141205cce: add rdi, rax
    rdi = v6854;

    // 0x141205cd1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4939;

    // 0x141205cdf: mov rax, qword ptr [rbp - 0x60]
    rax = v2796;

    // 0x141205ce8: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4170;

    // 0x141205cef: mov r9, qword ptr [rbp - 0x68]
    r9 = v4144;

    // 0x141205cf3: sub r9, r8
    r9 = v6913;

    // 0x141205d00: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3217;

    // 0x141205d07: or rsi, qword ptr [rbp - 0xf0]
    rsi = v3137;

    // 0x141205d0e: mov r12, qword ptr [rbp - 0x88]
    r12 = v2792;

    // 0x141205d15: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5595;

    // 0x141205d22: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5849;

    // 0x141205d3b: setne dl
    rdx = t185;

    // 0x141205d3e: and dl, cl
    rdx = t185;

    // 0x141205d40: or dl, byte ptr [rbp - 2]
    rdx = t185;

    // 0x141205d43: and dl, al
    rdx = t185;

    // 0x141205d4f: add rax, r8
    rax = v6911;

    // 0x141205d64: imul rax, rbx
    rax = v7057;

    // 0x141205d75: add rax, qword ptr [rbp - 0x48]
    rax = t186;

    // 0x141205d79: imul rcx, r14
    rcx = v7065;

    // 0x141205d7d: sub rax, rcx
    rax = t187;

    // 0x141205d8a: add rdx, rax
    rdx = t188;

    // 0x141205d97: imul rax, rbx
    rax = v7103;

    // 0x141205db3: add rcx, rdx
    rcx = v7127;

    // 0x141205de4: add rax, rdx
    rax = v7170;

    // 0x141205de7: imul rax, rbx
    rax = v7172;

    // 0x141205dfb: imul rsi, r11
    rsi = t189;

    // 0x141205dff: sub rdx, rsi
    rdx = t190;

    // 0x141205e0c: add rdi, rdx
    rdi = t191;

    // 0x141205e0f: imul rdi, r14
    rdi = v7216;

    // 0x141205e13: sub rdx, rdi
    rdx = t192;

    // 0x141205e20: add r8, rdx
    r8 = t193;

    // 0x141205e23: imul r8, qword ptr [rbp - 0x10]
    r8 = v7238;

    // 0x141205e28: sub rdx, r8
    rdx = t194;

    // 0x141205e35: add r9, rdx
    r9 = t195;

    // 0x141205e3d: sub rdx, r9
    rdx = v7250;

    // 0x141205e4a: add r10, rdx
    r10 = t196;

    // 0x141205e51: add rcx, qword ptr [rbp - 0xe0]
    rcx = v2859;

    // 0x141205e5b: add rcx, rsi
    rcx = t197;

    // 0x141205e5e: add rcx, rdi
    rcx = t198;

    // 0x141205e61: add rcx, r8
    rcx = t199;

    // 0x141205e64: add rcx, r9
    rcx = v7326;

    // 0x141205e67: add rcx, r10
    rcx = v7334;

    // 0x141205e74: add rax, rcx
    rax = t200;

    // 0x141205e77: add rax, qword ptr [rbp - 0x20]
    rax = t201;

    // 0x141205e82: pop rbp
    rbp = v2057;

    // 0x14039abd0: mov rsp, r12
    rsp = v6941;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5758;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6967;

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
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6722;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6883;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v7038;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7400;

    // 0x14014ff7b: mov rax, rcx
    rax = v7394;

    // 0x14014ff88: mov r10, rsi
    r10 = v7528;

    // 0x14014ff8b: imul r10, r8
    r10 = t202;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7536;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t203;

    // 0x14014ff96: mov rcx, r10
    rcx = v7536;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t204;

    // 0x14014ff9d: shr rbx, cl
    rbx = t205;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7450;

    // 0x14014ffa3: xor rbx, r10
    rbx = t206;

    // 0x14014ffa6: imul rbx, r8
    rbx = t207;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t208;

    // 0x14014ffad: shl rax, 0x30
    rax = t209;

    // 0x14014ffb1: or rax, r9
    rax = t210;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t211;

    // 0x14014ffc9: neg rcx
    rcx = t212;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t213;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t214;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t215;

    // 0x14014fff8: imul rdx, rbx
    rdx = t216;

    // 0x140150003: sub r9, rdx
    r9 = t217;

    // 0x140150006: mov rdx, rax
    rdx = v7592;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v7655;

    // 0x140097d94: mov rax, rcx
    rax = v7632;

    // 0x140097da1: mov r10, rcx
    r10 = v7632;

    // 0x140097da4: imul r10, rdx
    r10 = t218;

    // 0x140097da8: mov rsi, r10
    rsi = v7713;

    // 0x140097dab: shr rsi, 0x20
    rsi = t219;

    // 0x140097daf: mov rcx, r10
    rcx = v7713;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t220;

    // 0x140097db6: shr rsi, cl
    rsi = t221;

    // 0x140097db9: xor rsi, r10
    rsi = t222;

    // 0x140097dbc: imul rsi, rdx
    rsi = t223;

    // 0x140097dc0: xor rsi, rax
    rsi = t224;

    // 0x140097dcd: imul rax, rsi
    rax = t225;

    // 0x140097ddb: xor rcx, rax
    rcx = t226;

    // 0x140097de8: imul rax, rsi
    rax = t227;

    // 0x140097df6: xor r11, rax
    r11 = t228;

    // 0x140097e03: imul rax, rsi
    rax = t229;

    // 0x140097e11: xor rsi, rax
    rsi = t230;

    // 0x140097e14: mov r10, rcx
    r10 = v7768;

    // 0x140097e1c: mov rax, r10
    rax = v7805;

    // 0x140097e1f: mul r9
    rax = t231;
    rdx = t232;

    // 0x140097e22: div r8
    rax = t233;
    rdx = t234;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t235;
    *(uint8_t*)0x7fff001fee4e = t236;
    *(uint8_t*)0x7fff001fee4d = t237;
    *(uint8_t*)0x7fff001fee4c = t238;
    *(uint8_t*)0x7fff001fee4b = t239;
    *(uint8_t*)0x7fff001fee4a = t240;
    *(uint8_t*)0x7fff001fee49 = t241;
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
    *(uint8_t*)0x7fff001fee77 = t242;
    *(uint8_t*)0x7fff001fee76 = t243;
    *(uint8_t*)0x7fff001fee75 = t244;
    *(uint8_t*)0x7fff001fee74 = t245;
    *(uint8_t*)0x7fff001fee73 = t246;
    *(uint8_t*)0x7fff001fee72 = t247;
    *(uint8_t*)0x7fff001fee71 = t248;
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
    *(uint8_t*)0x7fff001fee97 = t249;
    *(uint8_t*)0x7fff001fee96 = t250;
    *(uint8_t*)0x7fff001fee95 = t251;
    *(uint8_t*)0x7fff001fee94 = t252;
    *(uint8_t*)0x7fff001fee93 = t253;
    *(uint8_t*)0x7fff001fee92 = t254;
    *(uint8_t*)0x7fff001fee91 = t255;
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
    *(uint8_t*)0x7fff001feecf = t256;
    *(uint8_t*)0x7fff001feece = t257;
    *(uint8_t*)0x7fff001feecd = t258;
    *(uint8_t*)0x7fff001feecc = t259;
    *(uint8_t*)0x7fff001feecb = t260;
    *(uint8_t*)0x7fff001feeca = t261;
    *(uint8_t*)0x7fff001feec9 = t262;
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
    *(uint8_t*)0x7fff001fee27 = t263;
    *(uint8_t*)0x7fff001fee26 = t264;
    *(uint8_t*)0x7fff001fee25 = t265;
    *(uint8_t*)0x7fff001fee24 = t266;
    *(uint8_t*)0x7fff001fee23 = t267;
    *(uint8_t*)0x7fff001fee22 = t268;
    *(uint8_t*)0x7fff001fee21 = t269;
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
    *(uint8_t*)0x7fff001fef2f = t270;
    *(uint8_t*)0x7fff001fef2e = t271;
    *(uint8_t*)0x7fff001fef2d = t272;
    *(uint8_t*)0x7fff001fef2c = t273;
    *(uint8_t*)0x7fff001fef2b = t274;
    *(uint8_t*)0x7fff001fef2a = t275;
    *(uint8_t*)0x7fff001fef29 = t276;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t277;
    *(uint8_t*)0x7fff001fef3e = t278;
    *(uint8_t*)0x7fff001fef3d = t279;
    *(uint8_t*)0x7fff001fef3c = t280;
    *(uint8_t*)0x7fff001fef3b = t281;
    *(uint8_t*)0x7fff001fef3a = t282;
    *(uint8_t*)0x7fff001fef39 = t283;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t284;
    *(uint8_t*)0x7fff001fef46 = t285;
    *(uint8_t*)0x7fff001fef45 = t286;
    *(uint8_t*)0x7fff001fef44 = t287;
    *(uint8_t*)0x7fff001fef43 = t288;
    *(uint8_t*)0x7fff001fef42 = t289;
    *(uint8_t*)0x7fff001fef41 = t290;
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
    *(uint8_t*)0x7fff001fef67 = t291;
    *(uint8_t*)0x7fff001fef66 = t292;
    *(uint8_t*)0x7fff001fef65 = t293;
    *(uint8_t*)0x7fff001fef64 = t294;
    *(uint8_t*)0x7fff001fef63 = t295;
    *(uint8_t*)0x7fff001fef62 = t296;
    *(uint8_t*)0x7fff001fef61 = t297;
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
    *(uint8_t*)0x7fff001fef97 = t298;
    *(uint8_t*)0x7fff001fef96 = t299;
    *(uint8_t*)0x7fff001fef95 = t300;
    *(uint8_t*)0x7fff001fef94 = t301;
    *(uint8_t*)0x7fff001fef93 = t302;
    *(uint8_t*)0x7fff001fef92 = t303;
    *(uint8_t*)0x7fff001fef91 = t304;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t305;
    *(uint8_t*)0x7fff001fef9e = t306;
    *(uint8_t*)0x7fff001fef9d = t307;
    *(uint8_t*)0x7fff001fef9c = t308;
    *(uint8_t*)0x7fff001fef9b = t309;
    *(uint8_t*)0x7fff001fef9a = t310;
    *(uint8_t*)0x7fff001fef99 = t311;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t312;
    *(uint8_t*)0x7fff001fefb6 = t313;
    *(uint8_t*)0x7fff001fefb5 = t314;
    *(uint8_t*)0x7fff001fefb4 = t315;
    *(uint8_t*)0x7fff001fefb3 = t316;
    *(uint8_t*)0x7fff001fefb2 = t317;
    *(uint8_t*)0x7fff001fefb1 = t318;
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

    // 0x1403f9226: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400df9cc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400df9dd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14120502c: push rbp
    *(uint8_t*)0x7fff001fee37 = t291;
    *(uint8_t*)0x7fff001fee36 = t292;
    *(uint8_t*)0x7fff001fee35 = t293;
    *(uint8_t*)0x7fff001fee34 = t294;
    *(uint8_t*)0x7fff001fee33 = t295;
    *(uint8_t*)0x7fff001fee32 = t296;
    *(uint8_t*)0x7fff001fee31 = t297;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141205054: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd1def6aa9930431;

    // 0x141205057: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141205067: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd1def6aa9930432;

    // 0x14120506d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2829;

    // 0x141205079: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2842;

    // 0x141205118: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2892;

    // 0x14120514b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2998;

    // 0x141205163: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x141205175: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3137;

    // 0x1412051bb: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3217;

    // 0x1412051e8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xec545977ea509c7b;

    // 0x1412051eb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1412051fb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xec545977ea509c7c;

    // 0x141205201: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3297;

    // 0x141205215: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v2859;

    // 0x141205232: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3358;

    // 0x141205263: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3250;

    // 0x141205285: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3458;

    // 0x1412052cb: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0xb5;
    *(uint8_t*)0x7fff001fedd6 = 0x3b;
    *(uint8_t*)0x7fff001fedd5 = 0x91;
    *(uint8_t*)0x7fff001fedd4 = 0x53;
    *(uint8_t*)0x7fff001fedd3 = 0x7e;
    *(uint8_t*)0x7fff001fedd2 = 0x19;
    *(uint8_t*)0x7fff001fedd1 = 0x2;
    *(uint64_t*)0x7fff001fedd0 = v2796;

    // 0x1412052f3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3582;

    // 0x1412053cd: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3822;

    // 0x141205449: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3961;

    // 0x14120548d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x8afa4a4f3ead7b8b;

    // 0x1412054a1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xc6;
    *(uint8_t*)0x7fff001fee06 = 0x6e;
    *(uint8_t*)0x7fff001fee05 = 0x8f;
    *(uint8_t*)0x7fff001fee04 = 0x4;
    *(uint8_t*)0x7fff001fee03 = 0xb0;
    *(uint8_t*)0x7fff001fee02 = 0x17;
    *(uint8_t*)0x7fff001fee01 = 0xb1;
    *(uint64_t*)0x7fff001fee00 = v4064;

    // 0x1412054a9: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t319;
    *(uint8_t*)0x7fff001fed96 = t320;
    *(uint8_t*)0x7fff001fed95 = t321;
    *(uint8_t*)0x7fff001fed94 = t322;
    *(uint8_t*)0x7fff001fed93 = t323;
    *(uint8_t*)0x7fff001fed92 = t324;
    *(uint8_t*)0x7fff001fed91 = t325;
    *(uint64_t*)0x7fff001fed90 = v4077;

    // 0x1412054b4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t326;
    *(uint8_t*)0x7fff001fedfe = t327;
    *(uint8_t*)0x7fff001fedfd = t328;
    *(uint8_t*)0x7fff001fedfc = t329;
    *(uint8_t*)0x7fff001fedfb = t330;
    *(uint8_t*)0x7fff001fedfa = t331;
    *(uint8_t*)0x7fff001fedf9 = t332;
    *(uint64_t*)0x7fff001fedf8 = v4090;

    // 0x1412054c3: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t333;
    *(uint8_t*)0x7fff001fedb6 = t334;
    *(uint8_t*)0x7fff001fedb5 = t335;
    *(uint8_t*)0x7fff001fedb4 = t336;
    *(uint8_t*)0x7fff001fedb3 = t337;
    *(uint8_t*)0x7fff001fedb2 = t338;
    *(uint8_t*)0x7fff001fedb1 = t339;
    *(uint64_t*)0x7fff001fedb0 = v4105;

    // 0x1412054ce: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t340;
    *(uint8_t*)0x7fff001fee0e = t341;
    *(uint8_t*)0x7fff001fee0d = t342;
    *(uint8_t*)0x7fff001fee0c = t343;
    *(uint8_t*)0x7fff001fee0b = t344;
    *(uint8_t*)0x7fff001fee0a = t345;
    *(uint8_t*)0x7fff001fee09 = t346;
    *(uint64_t*)0x7fff001fee08 = v4118;

    // 0x1412054d9: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t347;
    *(uint8_t*)0x7fff001fedbe = t348;
    *(uint8_t*)0x7fff001fedbd = t349;
    *(uint8_t*)0x7fff001fedbc = t350;
    *(uint8_t*)0x7fff001fedbb = t351;
    *(uint8_t*)0x7fff001fedba = t352;
    *(uint8_t*)0x7fff001fedb9 = t353;
    *(uint64_t*)0x7fff001fedb8 = v4131;

    // 0x1412054e4: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t354;
    *(uint8_t*)0x7fff001fedce = t355;
    *(uint8_t*)0x7fff001fedcd = t356;
    *(uint8_t*)0x7fff001fedcc = t357;
    *(uint8_t*)0x7fff001fedcb = t358;
    *(uint8_t*)0x7fff001fedca = t359;
    *(uint8_t*)0x7fff001fedc9 = t360;
    *(uint64_t*)0x7fff001fedc8 = v4144;

    // 0x1412054ec: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4157;

    // 0x1412054f4: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4170;

    // 0x141205506: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4187;

    // 0x141205525: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6863ab8a9196fa60;

    // 0x141205558: mov qword ptr [r10 + rcx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v3661;

    // 0x141205620: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4508;

    // 0x141205640: and ecx, edx
    *(bytes<0>*)<sym> = t361;

    // 0x141205645: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t362;
    *(uint8_t*)0x7fff001fed6e = t363;
    *(uint8_t*)0x7fff001fed6d = t364;
    *(uint8_t*)0x7fff001fed6c = t365;
    *(uint8_t*)0x7fff001fed6b = t366;
    *(uint8_t*)0x7fff001fed6a = t367;
    *(uint8_t*)0x7fff001fed69 = t368;
    *(uint64_t*)0x7fff001fed68 = v4552;

    // 0x141205701: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x38;
    *(uint8_t*)0x7fff001fed7e = 0x14;
    *(uint8_t*)0x7fff001fed7d = 0xd4;
    *(uint8_t*)0x7fff001fed7c = 0xb5;
    *(uint8_t*)0x7fff001fed7b = 0x98;
    *(uint8_t*)0x7fff001fed7a = 0x3d;
    *(uint8_t*)0x7fff001fed79 = 0xc4;
    *(uint64_t*)0x7fff001fed78 = v4779;

    // 0x14120576c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xaf;
    *(uint8_t*)0x7fff001fed76 = 0xf1;
    *(uint8_t*)0x7fff001fed75 = 0x76;
    *(uint8_t*)0x7fff001fed74 = 0x11;
    *(uint8_t*)0x7fff001fed73 = 0x12;
    *(uint8_t*)0x7fff001fed72 = 0xfb;
    *(uint8_t*)0x7fff001fed71 = 0x52;
    *(uint64_t*)0x7fff001fed70 = v4899;

    // 0x14120578d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x3c;
    *(uint8_t*)0x7fff001fed86 = 0xe1;
    *(uint8_t*)0x7fff001fed85 = 0xfe;
    *(uint8_t*)0x7fff001fed84 = 0xaa;
    *(uint8_t*)0x7fff001fed83 = 0xd1;
    *(uint8_t*)0x7fff001fed82 = 0x51;
    *(uint8_t*)0x7fff001fed81 = 0x99;
    *(uint64_t*)0x7fff001fed80 = v4939;

    // 0x1412057b1: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4982;

    // 0x1412058f1: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5356;

    // 0x14120593e: cmp r8, rcx
    *(bytes<0>*)<sym> = t369;

    // 0x14120597e: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t370;
    *(uint8_t*)0x7fff001fedee = t371;
    *(uint8_t*)0x7fff001feded = t372;
    *(uint8_t*)0x7fff001fedec = t373;
    *(uint8_t*)0x7fff001fedeb = t374;
    *(uint8_t*)0x7fff001fedea = t375;
    *(uint8_t*)0x7fff001fede9 = t376;
    *(uint64_t*)0x7fff001fede8 = v5529;

    // 0x1412059a5: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t377;
    *(uint8_t*)0x7fff001fee16 = t378;
    *(uint8_t*)0x7fff001fee15 = t379;
    *(uint8_t*)0x7fff001fee14 = t380;
    *(uint8_t*)0x7fff001fee13 = t381;
    *(uint8_t*)0x7fff001fee12 = t382;
    *(uint8_t*)0x7fff001fee11 = t383;
    *(uint64_t*)0x7fff001fee10 = v5595;

    // 0x1412059db: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5078;

    // 0x1412059fa: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5478;

    // 0x141205a48: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t384;
    *(uint8_t*)0x7fff001fee0e = t385;
    *(uint8_t*)0x7fff001fee0d = t386;
    *(uint8_t*)0x7fff001fee0c = t387;
    *(uint8_t*)0x7fff001fee0b = t388;
    *(uint8_t*)0x7fff001fee0a = t389;
    *(uint8_t*)0x7fff001fee09 = t390;
    *(uint64_t*)0x7fff001fee08 = v5849;

    // 0x141205a52: or eax, ecx
    *(bytes<0>*)<sym> = t391;

    // 0x141205a54: lea r13d, [rdx + rcx]
    *(bytes<0>*)<sym> = t391;

    // 0x141205a61: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5887;

    // 0x141205a74: and esi, r9d
    *(bytes<0>*)<sym> = t392;

    // 0x141205a91: lea r8d, [r14 + rax]
    *(bytes<0>*)<sym> = t393;

    // 0x141205a95: or r14d, eax
    *(bytes<0>*)<sym> = t393;

    // 0x141205a9a: cmp edx, esi
    *(bytes<0>*)<sym> = t394;

    // 0x141205aa3: cmp r12d, esi
    *(bytes<0>*)<sym> = t394;

    // 0x141205aaa: add r8d, edi
    *(bytes<0>*)<sym> = t395;

    // 0x141205ab0: and edx, r9d
    *(bytes<0>*)<sym> = t396;

    // 0x141205ab3: sub r8d, r14d
    *(bytes<0>*)<sym> = t397;

    // 0x141205ab6: sub r8d, r11d
    *(bytes<0>*)<sym> = t398;

    // 0x141205ab9: and r9d, r8d
    *(bytes<0>*)<sym> = t399;

    // 0x141205ad4: or r8d, esi
    *(bytes<0>*)<sym> = t400;

    // 0x141205ad9: cmp r10d, edx
    *(bytes<0>*)<sym> = t401;

    // 0x141205adf: add eax, edi
    *(bytes<0>*)<sym> = t402;

    // 0x141205ae4: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t403;

    // 0x141205aed: and r10d, edi
    *(bytes<0>*)<sym> = t404;

    // 0x141205af0: or r10d, ecx
    *(bytes<0>*)<sym> = t405;

    // 0x141205af5: cmp r9d, edx
    *(bytes<0>*)<sym> = t406;

    // 0x141205afb: add r14d, r11d
    *(bytes<0>*)<sym> = t407;

    // 0x141205afe: neg r14d
    *(bytes<0>*)<sym> = t408;

    // 0x141205b03: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t409;

    // 0x141205b0d: and ecx, r11d
    *(bytes<0>*)<sym> = t410;

    // 0x141205b10: or ecx, eax
    *(bytes<0>*)<sym> = t411;

    // 0x141205b12: add ecx, r8d
    *(bytes<0>*)<sym> = t412;

    // 0x141205b15: add ebx, esi
    *(bytes<0>*)<sym> = t400;

    // 0x141205b17: add ebx, r10d
    *(bytes<0>*)<sym> = t413;

    // 0x141205b1a: sub ebx, ecx
    *(bytes<0>*)<sym> = t414;

    // 0x141205b43: mov eax, r11d
    *(bytes<0>*)<sym> = t415;

    // 0x141205b46: and eax, r14d
    *(bytes<0>*)<sym> = t416;

    // 0x141205b49: and r13d, r14d
    *(bytes<0>*)<sym> = t417;

    // 0x141205b5a: mov esi, r10d
    *(bytes<0>*)<sym> = t418;

    // 0x141205b5d: and esi, r14d
    *(bytes<0>*)<sym> = t419;

    // 0x141205b6b: lea r8d, [rcx + r10]
    *(bytes<0>*)<sym> = t418;

    // 0x141205b6f: or r10d, ecx
    *(bytes<0>*)<sym> = t418;

    // 0x141205b74: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141205b7c: cmp edi, r13d
    *(bytes<0>*)<sym> = t420;

    // 0x141205b8b: and edi, r14d
    *(bytes<0>*)<sym> = t421;

    // 0x141205b91: sub r8d, eax
    *(bytes<0>*)<sym> = t422;

    // 0x141205b94: and r14d, r8d
    *(bytes<0>*)<sym> = t423;

    // 0x141205ba9: or ebx, r11d
    *(bytes<0>*)<sym> = t424;

    // 0x141205baf: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141205bb9: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141205bca: cmp r14d, edi
    *(bytes<0>*)<sym> = t425;

    // 0x141205bd0: add r10d, eax
    *(bytes<0>*)<sym> = t426;

    // 0x141205bd3: neg r10d
    *(bytes<0>*)<sym> = t427;

    // 0x141205bd8: test r10d, 0xffffff
    *(bytes<0>*)<sym> = t428;

    // 0x141205be2: and edx, eax
    *(bytes<0>*)<sym> = t429;

    // 0x141205be4: or edx, ecx
    *(bytes<0>*)<sym> = t430;

    // 0x141205be6: add edx, ebx
    *(bytes<0>*)<sym> = t431;

    // 0x141205beb: add eax, r11d
    *(bytes<0>*)<sym> = t424;

    // 0x141205bf0: sub eax, edx
    *(bytes<0>*)<sym> = t432;

    // 0x141205d19: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t433;
    *(uint8_t*)0x7fff001fee46 = t434;
    *(uint8_t*)0x7fff001fee45 = t435;
    *(uint8_t*)0x7fff001fee44 = t436;
    *(uint8_t*)0x7fff001fee43 = t437;
    *(uint8_t*)0x7fff001fee42 = t438;
    *(uint8_t*)0x7fff001fee41 = t439;
    *(uint64_t*)0x7fff001fee40 = v6943;

    // 0x141205d1d: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t440;
    *(uint8_t*)0x7fff001fee4e = t441;
    *(uint8_t*)0x7fff001fee4d = t442;
    *(uint8_t*)0x7fff001fee4c = t443;
    *(uint8_t*)0x7fff001fee4b = t444;
    *(uint8_t*)0x7fff001fee4a = t445;
    *(uint8_t*)0x7fff001fee49 = t446;
    *(uint64_t*)0x7fff001fee48 = v5758;

    // 0x141205d26: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t447;
    *(uint8_t*)0x7fff001fee76 = t448;
    *(uint8_t*)0x7fff001fee75 = t449;
    *(uint8_t*)0x7fff001fee74 = t450;
    *(uint8_t*)0x7fff001fee73 = t451;
    *(uint8_t*)0x7fff001fee72 = t452;
    *(uint8_t*)0x7fff001fee71 = t453;
    *(uint64_t*)0x7fff001fee70 = v6967;

    // 0x141205d2b: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t454;
    *(uint8_t*)0x7fff001fef2e = t455;
    *(uint8_t*)0x7fff001fef2d = t456;
    *(uint8_t*)0x7fff001fef2c = t457;
    *(uint8_t*)0x7fff001fef2b = t458;
    *(uint8_t*)0x7fff001fef2a = t459;
    *(uint8_t*)0x7fff001fef29 = t460;
    *(uint64_t*)0x7fff001fef28 = v6722;

    // 0x141205d33: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6883;

    // 0x141205d52: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7038;

    // 0x141205db6: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7139;

    // 0x14039abd3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xab;
    *(uint64_t*)0x7fff001fee38 = 0x14039abd8;

    // 0x14039abe0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xab;
    *(uint64_t*)0x7fff001feff8 = 0x14039abe4;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t461;
    *(uint8_t*)0x7fff001feff6 = t462;
    *(uint8_t*)0x7fff001feff5 = t463;
    *(uint8_t*)0x7fff001feff4 = t464;
    *(uint8_t*)0x7fff001feff3 = t465;
    *(uint8_t*)0x7fff001feff2 = t466;
    *(uint8_t*)0x7fff001feff1 = t467;
    *(uint64_t*)0x7fff001feff0 = v7406;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t468;
    *(uint8_t*)0x7fff001fefee = t469;
    *(uint8_t*)0x7fff001fefed = t470;
    *(uint8_t*)0x7fff001fefec = t471;
    *(uint8_t*)0x7fff001fefeb = t472;
    *(uint8_t*)0x7fff001fefea = t473;
    *(uint8_t*)0x7fff001fefe9 = t474;
    *(uint64_t*)0x7fff001fefe8 = v7414;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t475;
    *(uint8_t*)0x7fff001fefe6 = t476;
    *(uint8_t*)0x7fff001fefe5 = t477;
    *(uint8_t*)0x7fff001fefe4 = t478;
    *(uint8_t*)0x7fff001fefe3 = t479;
    *(uint8_t*)0x7fff001fefe2 = t480;
    *(uint8_t*)0x7fff001fefe1 = t481;
    *(uint64_t*)0x7fff001fefe0 = v7446;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t482;
    *(uint8_t*)0x7fff001fefde = t483;
    *(uint8_t*)0x7fff001fefdd = t484;
    *(uint8_t*)0x7fff001fefdc = t485;
    *(uint8_t*)0x7fff001fefdb = t486;
    *(uint8_t*)0x7fff001fefda = t487;
    *(uint8_t*)0x7fff001fefd9 = t488;
    *(uint64_t*)0x7fff001fefd8 = v7444;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t489;
    *(uint8_t*)0x7fff001fefa6 = t490;
    *(uint8_t*)0x7fff001fefa5 = t491;
    *(uint8_t*)0x7fff001fefa4 = t492;
    *(uint8_t*)0x7fff001fefa3 = t493;
    *(uint8_t*)0x7fff001fefa2 = t494;
    *(uint8_t*)0x7fff001fefa1 = t495;
    *(uint64_t*)0x7fff001fefa0 = v7528;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7565;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t496;
    *(uint8_t*)0x7fff001fef96 = t497;
    *(uint8_t*)0x7fff001fef95 = t498;
    *(uint8_t*)0x7fff001fef94 = t499;
    *(uint8_t*)0x7fff001fef93 = t500;
    *(uint8_t*)0x7fff001fef92 = t501;
    *(uint8_t*)0x7fff001fef91 = t502;
    *(uint64_t*)0x7fff001fef90 = v7578;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t503;
```
