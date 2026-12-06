# Devirtualized pseudocode — chain driver_1403c3f85

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c3f85` |
| seed | `0xf1c0cc01ba23ed6e` |
| insns_emulated | `3369` |
| expected_insns | `884` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2ed822d5d1cf45fa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 839 |
| raw mem_writes | 5902 |
| stmts after lifting | 1979 |
| constant-only writes before fold | 1060 |
| constant-only writes after fold  | 1060 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 503 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.89 |

## Final register state (meta.final_regs)

```
   rax = 0x2ed822d5d1cf330c
   rcx = 0x0
   rdx = 0x7fff001ff020
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2ed822d5d1cf45fc
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v4113 ^ v4111)
    t3 = (v4115 * v4111)
    t4 = (v4126 >> 0x3c)
    t5 = (v4135 >> 0x20)
    t6 = (v4137 >> (zext<64>(extract<7:0>(v4128)) & 0x3f))
    t7 = (v4144 ^ v4122)
    t8 = (v4160 ^ v4158)
    t9 = (v4164 * v4158)
   t10 = (v4175 >> 0x3c)
   t11 = (v4184 >> 0x20)
   t12 = (v4186 >> (zext<64>(extract<7:0>(v4177)) & 0x3f))
   t13 = (v4151 * v4111)
   t14 = (v4193 ^ v4171)
   t15 = (v4204 * v4158)
   t16 = (v4200 ^ v4211)
   t17 = (v4224 ^ v4222)
   t18 = (v4226 * v4222)
   t19 = (v4237 >> 0x3c)
   t20 = (v4246 >> 0x20)
   t21 = (v4248 >> (zext<64>(extract<7:0>(v4239)) & 0x3f))
   t22 = (v4262 + v4215)
   t23 = (v4255 ^ v4233)
   t24 = (v4272 * v4222)
   t25 = (v4279 ^ v4211)
   t26 = (v4290 ^ v4283)
   t27 = (v4301 ^ v4299)
   t28 = (v4303 * v4299)
   t29 = (v4314 >> 0x3c)
   t30 = (v4323 >> 0x20)
   t31 = (v4325 >> (zext<64>(extract<7:0>(v4316)) & 0x3f))
   t32 = (v4332 ^ v4310)
   t33 = (v4339 * v4299)
   t34 = (v4346 ^ v4211)
   t35 = (v4357 ^ v4350)
   t36 = (v4359 | v4292)
   t37 = concat(0x0, ((v4378 == 1) ? 0x1 : 0x0))
   t38 = (v4384 ^ v4382)
   t39 = (v4386 * v4382)
   t40 = (v4397 >> 0x3c)
   t41 = (v4406 >> 0x20)
   t42 = (v4408 >> (zext<64>(extract<7:0>(v4399)) & 0x3f))
   t43 = (v4415 ^ v4393)
   t44 = (v4422 * v4382)
   t45 = (v4429 ^ v4211)
   t46 = concat(0x0, ((v4448 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4473)
   t48 = (v4264 * v4481)
   t49 = (v4731 - v4703)
   t50 = (v4741 + v4703)
   t51 = (v4962 - v4954)
   t52 = (v4972 + v4964)
   t53 = (v4996 ^ v4994)
   t54 = (v4998 * v4994)
   t55 = (v5009 >> 0x3c)
   t56 = (v5018 >> 0x20)
   t57 = (v5020 >> (zext<64>(extract<7:0>(v5011)) & 0x3f))
   t58 = (v5036 ^ v5034)
   t59 = (v5038 * v5034)
   t60 = (v5049 >> 0x3c)
   t61 = (v5058 >> 0x20)
   t62 = (v5060 >> (zext<64>(extract<7:0>(v5051)) & 0x3f))
   t63 = (v5027 ^ v5005)
   t64 = (v5074 * v4994)
   t65 = (v5067 ^ v5045)
   t66 = (v5085 * v5034)
   t67 = (v5081 ^ v5092)
   t68 = (v5103 ^ v5096)
   t69 = (v5129 ^ v5125)
   t70 = (v5131 * v5125)
   t71 = (v5142 >> 0x3c)
   t72 = (v5151 >> 0x20)
   t73 = (v5153 >> (zext<64>(extract<7:0>(v5144)) & 0x3f))
   t74 = (v5160 ^ v5138)
   t75 = (v5167 * v5125)
   t76 = (v5174 ^ v5092)
   t77 = (v5185 ^ v5178)
   t78 = concat(extract<63:8>(v5178), 0x1)
   t79 = (v5231 - v4986)
   t80 = (v5247 | v5187)
   t81 = concat(0xfb080638b77543, ((v5254 == 1) ? 0x1 : 0x0))
   t82 = (v5260 ^ v5258)
   t83 = (v5275 * v5258)
   t84 = (v5286 >> 0x3c)
   t85 = (v5295 >> 0x20)
   t86 = (v5297 >> (zext<64>(extract<7:0>(v5288)) & 0x3f))
   t87 = (v5304 ^ v5282)
   t88 = (v5311 * v5258)
   t89 = concat(0xfb080638b77543, (((v5254 == 1) ? 0x1 : 0x0) & 0x1))
   t90 = (v5318 ^ v5092)
   t91 = (v5336 ^ v5329)
   t92 = concat(0x0, ((v5350 == 1) ? 0x1 : 0x0))
   t93 = (v5367 ^ v5365)
   t94 = (v5369 * v5365)
   t95 = (v5380 >> 0x3c)
   t96 = (v5389 >> 0x20)
   t97 = (v5391 >> (zext<64>(extract<7:0>(v5382)) & 0x3f))
   t98 = zext<?>(v5406)
   t99 = zext<?>(v5409)
  t100 = (v5398 ^ v5376)
  t101 = (v5417 * v5365)
  t102 = (v5424 ^ v5092)
  t103 = (v5428 - v4986)
  t104 = (v5435 - v5243)
  t105 = (v5451 + v5443)
  t106 = (v5465 ^ v5461)
  t107 = (v5467 * v5461)
  t108 = (v5478 >> 0x3c)
  t109 = (v5487 >> 0x20)
  t110 = (v5489 >> (zext<64>(extract<7:0>(v5480)) & 0x3f))
  t111 = (v5505 ^ v5503)
  t112 = (v5507 * v5503)
  t113 = (v5518 >> 0x3c)
  t114 = (v5527 >> 0x20)
  t115 = (v5529 >> (zext<64>(extract<7:0>(v5520)) & 0x3f))
  t116 = (v5496 ^ v5474)
  t117 = (v5543 * v5461)
  t118 = (v5536 ^ v5514)
  t119 = (v5554 * v5503)
  t120 = (v5550 ^ v5561)
  t121 = (v5572 ^ v5565)
  t122 = (v5583 ^ v5581)
  t123 = (v5585 * v5581)
  t124 = (v5596 >> 0x3c)
  t125 = (v5605 >> 0x20)
  t126 = (v5607 >> (zext<64>(extract<7:0>(v5598)) & 0x3f))
  t127 = (v5614 ^ v5592)
  t128 = (v5621 * v5581)
  t129 = (v5628 ^ v5561)
  t130 = (v5639 ^ v5632)
  t131 = (v5650 ^ v5648)
  t132 = (v5652 * v5648)
  t133 = (v5663 >> 0x3c)
  t134 = (v5672 >> 0x20)
  t135 = (v5674 >> (zext<64>(extract<7:0>(v5665)) & 0x3f))
  t136 = (v5641 | v5574)
  t137 = (v5681 ^ v5659)
  t138 = (v5695 * v5648)
  t139 = (v5702 ^ v5561)
  t140 = (v5713 ^ v5706)
  t141 = (v5453 * v5410)
  t142 = (v5243 + v5722)
  t143 = (v5748 + v4986)
  t144 = (v5758 - v5750)
  t145 = (v5715 | v5688)
  t146 = concat(0x0, ((v5790 == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v5796)
  t148 = (v5463 ^ v5806)
  t149 = (v5808 * v5806)
  t150 = (v5819 >> 0x3c)
  t151 = (v5828 >> 0x20)
  t152 = (v5830 >> (zext<64>(extract<7:0>(v5821)) & 0x3f))
  t153 = (v5837 ^ v5815)
  t154 = (v5844 * v5806)
  t155 = (v5851 ^ v5561)
  t156 = (v5862 - v4986)
  t157 = (v5864 - v5243)
  t158 = (v5872 - v5722)
  t159 = (v5880 - v5781)
  t160 = (v5896 + v5888)
  t161 = (v5750 + v3770)
  t162 = (v5906 + v5781)
  t163 = (v5898 * v5804)
  t164 = (v5914 + v5922)
  t165 = (v5945 * v5947)
  t166 = (v5410 | v5241)
  t167 = concat(extract<63:8>(v5888), 0x0)
  t168 = zext<?>(v5975)
  t169 = concat(extract<63:8>(v5976), 0xf0)
  t170 = (v6030 * v5947)
  t171 = (v6038 * v6032)
  t172 = (v6040 + v5949)
  t173 = (v5947 * v6036)
  t174 = (v6032 * v5943)
  t175 = (v6056 + v6052)
  t176 = (v6068 * v6070)
  t177 = (v6072 + v6060)
  t178 = (v6060 + v6070)
  t179 = (v6076 - v6088)
  t180 = (v6088 + v6044)
  t181 = (v6092 * v5804)
  t182 = (v6100 + v6121)
  t183 = (v6133 | v5105)
  t184 = (v6070 - v6142)
  t185 = (v6108 | v6086)
  t186 = (v6135 | v5187)
  t187 = (0x85bb7 + (v6200 + v5926))
  t188 = concat(extract<63:8>(v6125), ((v6175 == 0) ? 0x1 : 0x0))
  t189 = concat(extract<63:8>(v6125), (((v6175 == 0) ? 0x1 : 0x0) & 0xf0))
  t190 = zext<?>(v6256)
  t191 = (v6257 | v6152)
  t192 = (v6259 * v6144)
  t193 = (v6266 + v6142)
  t194 = (v6289 | v5410)
  t195 = (v6320 | v6322)
  t196 = (v6312 * v6324)
  t197 = (v6303 * v6354)
  t198 = (v6360 * v6356)
  t199 = (v6362 + v2827)
  t200 = (v6356 * v6376)
  t201 = (v6378 + v6384)
  t202 = (v6388 * v6322)
  t203 = (v6396 + v6374)
  t204 = (v6499 * v6322)
  t205 = (v6507 + v6491)
  t206 = (v6534 * v6324)
  t207 = (v6569 * v6324)
  t208 = (v6602 * v6604)
  t209 = (v6023 * v6604)
  t210 = (v6616 * v6610)
  t211 = (v6618 + v6606)
  t212 = (v6604 * v6614)
  t213 = (v6610 * v6600)
  t214 = (v6634 + v6630)
  t215 = (v6667 + v6638)
  t216 = (v6677 + v6638)
  t217 = (v6689 - v6697)
  t218 = (v6709 + v6701)
  t219 = (v6697 + v6622)
  t220 = (v6711 * v6400)
  t221 = (v6719 + v6727)
  t222 = (v6797 * v6400)
  t223 = (v5855 + v6750)
  t224 = (v6847 - v6840)
  t225 = (v6863 + v6855)
  t226 = (v6865 * v6400)
  t227 = (v6875 + v6883)
  t228 = (v6959 * v6961)
  t229 = (v6967 * v6961)
  t230 = (v6973 + v6969)
  t231 = (v6969 - v6983)
  t232 = (v6995 + v6987)
  t233 = (v6997 * v5953)
  t234 = (v6987 - v7005)
  t235 = (v7017 + v7009)
  t236 = (v7009 - v7027)
  t237 = (v7031 + v7039)
  t238 = (v7041 * v6400)
  t239 = (v6963 + v6920)
  t240 = (v7053 + v6983)
  t241 = (v7061 + v7005)
  t242 = (v7069 + v7027)
  t243 = (v7077 + v7049)
  t244 = (v7093 + v7085)
  t245 = (v7095 + v6202)
  t246 = extract<63:56>(v2048)
  t247 = extract<55:48>(v2048)
  t248 = extract<47:40>(v2048)
  t249 = extract<39:32>(v2048)
  t250 = extract<31:24>(v2048)
  t251 = extract<23:16>(v2048)
  t252 = extract<15:8>(v2048)
  t253 = extract<63:56>(v2050)
  t254 = extract<55:48>(v2050)
  t255 = extract<47:40>(v2050)
  t256 = extract<39:32>(v2050)
  t257 = extract<31:24>(v2050)
  t258 = extract<23:16>(v2050)
  t259 = extract<15:8>(v2050)
  t260 = extract<63:56>(v2054)
  t261 = extract<55:48>(v2054)
  t262 = extract<47:40>(v2054)
  t263 = extract<39:32>(v2054)
  t264 = extract<31:24>(v2054)
  t265 = extract<23:16>(v2054)
  t266 = extract<15:8>(v2054)
  t267 = extract<63:56>(v2058)
  t268 = extract<55:48>(v2058)
  t269 = extract<47:40>(v2058)
  t270 = extract<39:32>(v2058)
  t271 = extract<31:24>(v2058)
  t272 = extract<23:16>(v2058)
  t273 = extract<15:8>(v2058)
  t274 = extract<63:56>(v2056)
  t275 = extract<55:48>(v2056)
  t276 = extract<47:40>(v2056)
  t277 = extract<39:32>(v2056)
  t278 = extract<31:24>(v2056)
  t279 = extract<23:16>(v2056)
  t280 = extract<15:8>(v2056)
  t281 = extract<63:56>(v2051)
  t282 = extract<55:48>(v2051)
  t283 = extract<47:40>(v2051)
  t284 = extract<39:32>(v2051)
  t285 = extract<31:24>(v2051)
  t286 = extract<23:16>(v2051)
  t287 = extract<15:8>(v2051)
  t288 = extract<63:56>(v2053)
  t289 = extract<55:48>(v2053)
  t290 = extract<47:40>(v2053)
  t291 = extract<39:32>(v2053)
  t292 = extract<31:24>(v2053)
  t293 = extract<23:16>(v2053)
  t294 = extract<15:8>(v2053)
  t295 = extract<63:56>(v2055)
  t296 = extract<55:48>(v2055)
  t297 = extract<47:40>(v2055)
  t298 = extract<39:32>(v2055)
  t299 = extract<31:24>(v2055)
  t300 = extract<23:16>(v2055)
  t301 = extract<15:8>(v2055)
  t302 = extract<63:56>(v2057)
  t303 = extract<55:48>(v2057)
  t304 = extract<47:40>(v2057)
  t305 = extract<39:32>(v2057)
  t306 = extract<31:24>(v2057)
  t307 = extract<23:16>(v2057)
  t308 = extract<15:8>(v2057)
  t309 = extract<63:56>(v2403)
  t310 = extract<55:48>(v2403)
  t311 = extract<47:40>(v2403)
  t312 = extract<39:32>(v2403)
  t313 = extract<31:24>(v2403)
  t314 = extract<23:16>(v2403)
  t315 = extract<15:8>(v2403)
  t316 = extract<63:56>(v2059)
  t317 = extract<55:48>(v2059)
  t318 = extract<47:40>(v2059)
  t319 = extract<39:32>(v2059)
  t320 = extract<31:24>(v2059)
  t321 = extract<23:16>(v2059)
  t322 = extract<15:8>(v2059)
  t323 = extract<63:56>(v2049)
  t324 = extract<55:48>(v2049)
  t325 = extract<47:40>(v2049)
  t326 = extract<39:32>(v2049)
  t327 = extract<31:24>(v2049)
  t328 = extract<23:16>(v2049)
  t329 = extract<15:8>(v2049)
  t330 = extract<63:56>(v3783)
  t331 = extract<55:48>(v3783)
  t332 = extract<47:40>(v3783)
  t333 = extract<39:32>(v3783)
  t334 = extract<31:24>(v3783)
  t335 = extract<23:16>(v3783)
  t336 = extract<15:8>(v3783)
  t337 = extract<63:56>(v3796)
  t338 = extract<55:48>(v3796)
  t339 = extract<47:40>(v3796)
  t340 = extract<39:32>(v3796)
  t341 = extract<31:24>(v3796)
  t342 = extract<23:16>(v3796)
  t343 = extract<15:8>(v3796)
  t344 = extract<63:56>(v3809)
  t345 = extract<55:48>(v3809)
  t346 = extract<47:40>(v3809)
  t347 = extract<39:32>(v3809)
  t348 = extract<31:24>(v3809)
  t349 = extract<23:16>(v3809)
  t350 = extract<15:8>(v3809)
  t351 = extract<63:56>(v3835)
  t352 = extract<55:48>(v3835)
  t353 = extract<47:40>(v3835)
  t354 = extract<39:32>(v3835)
  t355 = extract<31:24>(v3835)
  t356 = extract<23:16>(v3835)
  t357 = extract<15:8>(v3835)
  t358 = extract<63:56>(v3850)
  t359 = extract<55:48>(v3850)
  t360 = extract<47:40>(v3850)
  t361 = extract<39:32>(v3850)
  t362 = extract<31:24>(v3850)
  t363 = extract<23:16>(v3850)
  t364 = extract<15:8>(v3850)
  t365 = (v4433 - v4440)
  t366 = (extract<31:0>(v4471) & extract<31:0>(v4380))
  t367 = extract<63:56>(v4474)
  t368 = extract<55:48>(v4474)
  t369 = extract<47:40>(v4474)
  t370 = extract<39:32>(v4474)
  t371 = extract<31:24>(v4473)
  t372 = extract<23:16>(v4473)
  t373 = extract<15:8>(v4473)
  t374 = extract<63:56>(v5105)
  t375 = extract<55:48>(v5105)
  t376 = extract<47:40>(v5105)
  t377 = extract<39:32>(v5105)
  t378 = extract<31:24>(v5105)
  t379 = extract<23:16>(v5105)
  t380 = extract<15:8>(v5105)
  t381 = extract<63:56>(v5187)
  t382 = extract<55:48>(v5187)
  t383 = extract<47:40>(v5187)
  t384 = extract<39:32>(v5187)
  t385 = extract<31:24>(v5187)
  t386 = extract<23:16>(v5187)
  t387 = extract<15:8>(v5187)
  t388 = extract<63:56>(v5127)
  t389 = extract<55:48>(v5127)
  t390 = extract<47:40>(v5127)
  t391 = extract<39:32>(v5127)
  t392 = extract<31:24>(v5127)
  t393 = extract<23:16>(v5127)
  t394 = extract<15:8>(v5127)
  t395 = extract<63:56>(v5345)
  t396 = extract<55:48>(v5345)
  t397 = extract<47:40>(v5345)
  t398 = extract<39:32>(v5345)
  t399 = extract<31:24>(v5345)
  t400 = extract<23:16>(v5345)
  t401 = extract<15:8>(v5345)
  t402 = (((v5254 == 1) ? 0x1 : 0x0) & 0x1)
  t403 = zext<?>(v5405)
  t404 = (extract<31:0>(v5363) & v5406)
  t405 = extract<63:56>(v5410)
  t406 = extract<55:48>(v5410)
  t407 = extract<47:40>(v5410)
  t408 = extract<39:32>(v5410)
  t409 = extract<31:24>(v5409)
  t410 = extract<23:16>(v5409)
  t411 = extract<15:8>(v5409)
  t412 = (extract<31:0>(v5794) & 0x1)
  t413 = extract<63:56>(v5953)
  t414 = extract<55:48>(v5953)
  t415 = extract<47:40>(v5953)
  t416 = extract<39:32>(v5953)
  t417 = extract<31:24>(v5953)
  t418 = extract<23:16>(v5953)
  t419 = extract<15:8>(v5953)
  t420 = extract<31:0>(v5973)
  t421 = extract<63:56>(v5804)
  t422 = extract<55:48>(v5804)
  t423 = extract<47:40>(v5804)
  t424 = extract<39:32>(v5804)
  t425 = extract<31:24>(v5796)
  t426 = extract<23:16>(v5796)
  t427 = extract<15:8>(v5796)
  t428 = extract<63:56>(v6202)
  t429 = extract<55:48>(v6202)
  t430 = extract<47:40>(v6202)
  t431 = extract<39:32>(v6202)
  t432 = extract<31:24>(v6202)
  t433 = extract<23:16>(v6202)
  t434 = extract<15:8>(v6202)
  t435 = extract<63:56>(v6125)
  t436 = extract<55:48>(v6125)
  t437 = extract<47:40>(v6125)
  t438 = extract<39:32>(v6125)
  t439 = extract<31:24>(v6125)
  t440 = extract<23:16>(v6125)
  t441 = extract<15:8>(v6125)
  t442 = (((v6175 == 0) ? 0x1 : 0x0) & 0xf0)
  t443 = zext<?>(v6255)
  t444 = extract<63:56>(v6270)
  t445 = extract<55:48>(v6270)
  t446 = extract<47:40>(v6270)
  t447 = extract<39:32>(v6270)
  t448 = extract<31:24>(v6270)
  t449 = extract<23:16>(v6270)
  t450 = extract<15:8>(v6270)
  t451 = extract<63:56>(v6335)
  t452 = extract<55:48>(v6335)
  t453 = extract<47:40>(v6335)
  t454 = extract<39:32>(v6335)
  t455 = extract<31:24>(v6335)
  t456 = extract<23:16>(v6335)
  t457 = extract<15:8>(v6335)
  t458 = extract<63:56>(v6402)
  t459 = extract<55:48>(v6402)
  t460 = extract<47:40>(v6402)
  t461 = extract<39:32>(v6402)
  t462 = extract<31:24>(v6402)
  t463 = extract<23:16>(v6402)
  t464 = extract<15:8>(v6402)
  t465 = extract<63:56>(v6511)
  t466 = extract<55:48>(v6511)
  t467 = extract<47:40>(v6511)
  t468 = extract<39:32>(v6511)
  t469 = extract<31:24>(v6511)
  t470 = extract<23:16>(v6511)
  t471 = extract<15:8>(v6511)
  t472 = extract<63:56>(v6546)
  t473 = extract<55:48>(v6546)
  t474 = extract<47:40>(v6546)
  t475 = extract<39:32>(v6546)
  t476 = extract<31:24>(v6546)
  t477 = extract<23:16>(v6546)
  t478 = extract<15:8>(v6546)
  t479 = extract<63:56>(v6581)
  t480 = extract<55:48>(v6581)
  t481 = extract<47:40>(v6581)
  t482 = extract<39:32>(v6581)
  t483 = extract<31:24>(v6581)
  t484 = extract<23:16>(v6581)
  t485 = extract<15:8>(v6581)
  t486 = extract<63:56>(v6731)
  t487 = extract<55:48>(v6731)
  t488 = extract<47:40>(v6731)
  t489 = extract<39:32>(v6731)
  t490 = extract<31:24>(v6731)
  t491 = extract<23:16>(v6731)
  t492 = extract<15:8>(v6731)
  t493 = extract<63:56>(v6819)
  t494 = extract<55:48>(v6819)
  t495 = extract<47:40>(v6819)
  t496 = extract<39:32>(v6819)
  t497 = extract<31:24>(v6819)
  t498 = extract<23:16>(v6819)
  t499 = extract<15:8>(v6819)
  t500 = extract<63:56>(v6887)
  t501 = extract<55:48>(v6887)
  t502 = extract<47:40>(v6887)
  t503 = extract<39:32>(v6887)
  t504 = extract<31:24>(v6887)
  t505 = extract<23:16>(v6887)
  t506 = extract<15:8>(v6887)
  t507 = extract<7:0>(v7171)
  t508 = (0x2 * extract<7:0>(v7171))
  t509 = (0x3 * extract<7:0>(v7171))
  t510 = (0x4 * extract<7:0>(v7171))
  t511 = (0x5 * extract<7:0>(v7171))
  t512 = (0x6 * extract<7:0>(v7171))
  t513 = (0x7 * extract<7:0>(v7171))
  t514 = (0x8 * extract<7:0>(v7171))
  t515 = (0x9 * extract<7:0>(v7171))
  t516 = (0xa * extract<7:0>(v7171))
  t517 = (0xb * extract<7:0>(v7171))
  t518 = (0xc * extract<7:0>(v7171))
  t519 = (0xd * extract<7:0>(v7171))
  t520 = (0xe * extract<7:0>(v7171))
  t521 = (0xf * extract<7:0>(v7171))
  t522 = (0x10 * extract<7:0>(v7171))
  t523 = (0x11 * extract<7:0>(v7171))
  t524 = (0x12 * extract<7:0>(v7171))
  t525 = (0x13 * extract<7:0>(v7171))
  t526 = (0x14 * extract<7:0>(v7171))
  t527 = (0x15 * extract<7:0>(v7171))
  t528 = (0x16 * extract<7:0>(v7171))
  t529 = (0x17 * extract<7:0>(v7171))
  t530 = (0x18 * extract<7:0>(v7171))
  t531 = (0x19 * extract<7:0>(v7171))
  t532 = (0x1a * extract<7:0>(v7171))
  t533 = (0x1b * extract<7:0>(v7171))
  t534 = (0x1c * extract<7:0>(v7171))
  t535 = (0x1d * extract<7:0>(v7171))
  t536 = (0x1e * extract<7:0>(v7171))
  t537 = (0x1f * extract<7:0>(v7171))
  t538 = (0x20 * extract<7:0>(v7171))
  t539 = (0x21 * extract<7:0>(v7171))
  t540 = (0x22 * extract<7:0>(v7171))
  t541 = (0x23 * extract<7:0>(v7171))
  t542 = (0x24 * extract<7:0>(v7171))
  t543 = (0x25 * extract<7:0>(v7171))
  t544 = (0x26 * extract<7:0>(v7171))
  t545 = (0x27 * extract<7:0>(v7171))
  t546 = (0x28 * extract<7:0>(v7171))
  t547 = (0x29 * extract<7:0>(v7171))
  t548 = (0x2a * extract<7:0>(v7171))
  t549 = (0x2b * extract<7:0>(v7171))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414db2ca: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14098ed6d: mov rbp, rsp
    rbp = v2783;

    // 0x14098ed77: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14098ed7f: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2744;

    // 0x14098eda5: mov r9, rcx
    r9 = v2827;

    // 0x14098edcf: mov rcx, r15
    rcx = v2865;

    // 0x14098ee00: seta bl
    rbx = t1;

    // 0x14098ee38: imul rax, rcx
    rax = v2885;

    // 0x14098ee84: imul rcx, rdi
    rcx = v3069;

    // 0x14098ee8b: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14098ee9c: mov rcx, rax
    rcx = v3105;

    // 0x14098eeb0: mov rsi, r11
    rsi = v3143;

    // 0x14098eebe: mov r9, r14
    r9 = v3156;

    // 0x14098eed0: add r9, r12
    r9 = v3180;

    // 0x14098eed3: mov r13, r9
    r13 = v3184;

    // 0x14098eed6: add r9, rsi
    r9 = v3149;

    // 0x14098ef43: mov rax, qword ptr [rbp - 0x70]
    rax = v3105;

    // 0x14098ef5b: mov rax, r8
    rax = v3220;

    // 0x14098f022: mov rax, rcx
    rax = v3708;

    // 0x14098f042: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3738;

    // 0x14098f04a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2673;

    // 0x14098f04e: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x14098f055: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x14098f060: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x14098f068: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x14098f073: mov rdx, qword ptr [rcx + 0xc0]
    rdx = v2390;

    // 0x14098f081: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x14098f08f: mov r11, qword ptr [rcx + 0x158]
    r11 = v2059;

    // 0x14098f096: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x14098f0a4: mov rcx, qword ptr [rcx + 0x198]
    rcx = v2729;

    // 0x14098f0ca: mov r12, qword ptr [rbp - 0x48]
    r12 = v2807;

    // 0x14098f0d1: mov rax, r15
    rax = v2865;

    // 0x14098f0e4: mov r9, qword ptr [rbp - 0x30]
    r9 = v2972;

    // 0x14098f0e8: imul rcx, r9
    rcx = v3912;

    // 0x14098f0ec: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2827;

    // 0x14098f103: mov rax, r15
    rax = v2865;

    // 0x14098f116: imul rcx, r9
    rcx = v3965;

    // 0x14098f12d: mov rax, r15
    rax = v2865;

    // 0x14098f140: imul rcx, r9
    rcx = v4014;

    // 0x14098f16e: imul rax, r9
    rax = v4072;

    // 0x14098f189: mov rdi, r11
    rdi = v3848;

    // 0x14098f18c: xor rdi, rax
    rdi = t2;

    // 0x14098f18f: imul rdi, rax
    rdi = t3;

    // 0x14098f193: mov rcx, rdi
    rcx = v4122;

    // 0x14098f196: shr rcx, 0x3c
    rcx = t4;

    // 0x14098f19a: mov r8, rdi
    r8 = v4122;

    // 0x14098f19d: shr r8, 0x20
    r8 = t5;

    // 0x14098f1a1: shr r8, cl
    r8 = t6;

    // 0x14098f1a4: xor r8, rdi
    r8 = t7;

    // 0x14098f1b1: mov r10, r11
    r10 = v3848;

    // 0x14098f1b4: mov r14, r11
    r14 = v3848;

    // 0x14098f1b7: xor r10, r9
    r10 = t8;

    // 0x14098f1ba: imul r10, r9
    r10 = t9;

    // 0x14098f1be: mov rcx, r10
    rcx = v4171;

    // 0x14098f1c1: shr rcx, 0x3c
    rcx = t10;

    // 0x14098f1c5: mov rdi, r10
    rdi = v4171;

    // 0x14098f1c8: shr rdi, 0x20
    rdi = t11;

    // 0x14098f1cc: shr rdi, cl
    rdi = t12;

    // 0x14098f1cf: imul r8, rax
    r8 = t13;

    // 0x14098f1d3: xor rdi, r10
    rdi = t14;

    // 0x14098f1d6: imul rdi, r9
    rdi = t15;

    // 0x14098f1da: xor r8, rdi
    r8 = t16;

    // 0x14098f1e7: mov r10, r11
    r10 = v3848;

    // 0x14098f1ea: xor r10, r9
    r10 = t17;

    // 0x14098f1ed: imul r10, r9
    r10 = t18;

    // 0x14098f1f1: mov rcx, r10
    rcx = v4233;

    // 0x14098f1f4: shr rcx, 0x3c
    rcx = t19;

    // 0x14098f1f8: mov r11, r10
    r11 = v4233;

    // 0x14098f1fb: shr r11, 0x20
    r11 = t20;

    // 0x14098f1ff: shr r11, cl
    r11 = t21;

    // 0x14098f20c: add rax, r8
    rax = t22;

    // 0x14098f20f: xor r11, r10
    r11 = t23;

    // 0x14098f212: imul r11, r9
    r11 = t24;

    // 0x14098f216: xor r11, rdi
    r11 = t25;

    // 0x14098f223: xor r8, r11
    r8 = t26;

    // 0x14098f230: mov r10, r14
    r10 = v4162;

    // 0x14098f233: xor r10, r9
    r10 = t27;

    // 0x14098f236: imul r10, r9
    r10 = t28;

    // 0x14098f23a: mov rcx, r10
    rcx = v4310;

    // 0x14098f23d: shr rcx, 0x3c
    rcx = t29;

    // 0x14098f241: mov r11, r10
    r11 = v4310;

    // 0x14098f244: shr r11, 0x20
    r11 = t30;

    // 0x14098f248: shr r11, cl
    r11 = t31;

    // 0x14098f24b: xor r11, r10
    r11 = t32;

    // 0x14098f24e: imul r11, r9
    r11 = t33;

    // 0x14098f252: xor r11, rdi
    r11 = t34;

    // 0x14098f25f: xor rcx, r11
    rcx = t35;

    // 0x14098f264: or rcx, r8
    rcx = t36;

    // 0x14098f267: sete bl
    rbx = t37;

    // 0x14098f274: mov r9, r14
    r9 = v4162;

    // 0x14098f277: xor r9, r8
    r9 = t38;

    // 0x14098f27a: imul r9, r8
    r9 = t39;

    // 0x14098f27e: mov rcx, r9
    rcx = v4393;

    // 0x14098f281: shr rcx, 0x3c
    rcx = t40;

    // 0x14098f285: mov r10, r9
    r10 = v4393;

    // 0x14098f288: shr r10, 0x20
    r10 = t41;

    // 0x14098f28c: shr r10, cl
    r10 = t42;

    // 0x14098f28f: xor r10, r9
    r10 = t43;

    // 0x14098f292: imul r10, r8
    r10 = t44;

    // 0x14098f296: xor r10, rdi
    r10 = t45;

    // 0x14098f2ce: sete cl
    rcx = t46;

    // 0x14098f2d1: and ecx, ebx
    rcx = t47;

    // 0x14098f2d3: mov r10, rcx
    r10 = v4474;

    // 0x14098f2e4: mov rdx, r11
    rdx = v4467;

    // 0x14098f2e7: xor rdx, rdi
    rdx = v4494;

    // 0x14098f2ee: mov rcx, rdx
    rcx = v4505;

    // 0x14098f2f5: mov rsi, rdx
    rsi = v4505;

    // 0x14098f30c: mov r9, r11
    r9 = v4467;

    // 0x14098f30f: xor r9, r8
    r9 = v4541;

    // 0x14098f316: mov rcx, r9
    rcx = v4552;

    // 0x14098f31d: mov rdx, r9
    rdx = v4552;

    // 0x14098f33f: mov r8, r11
    r8 = v4467;

    // 0x14098f342: xor r8, rdi
    r8 = v4603;

    // 0x14098f349: mov rcx, r8
    rcx = v4614;

    // 0x14098f350: mov r9, r8
    r9 = v4614;

    // 0x14098f357: shr r9, cl
    r9 = v4629;

    // 0x14098f367: mov rbx, rcx
    rbx = v4645;

    // 0x14098f38c: imul rax, r10
    rax = t48;

    // 0x14098f390: mov r15, r12
    r15 = v3891;

    // 0x14098f3ae: sub rsi, rax
    rsi = t49;

    // 0x14098f3b1: imul rsi, rcx
    rsi = v4733;

    // 0x14098f3b5: mov rcx, rbx
    rcx = v4652;

    // 0x14098f3c8: mov r8, r11
    r8 = v4467;

    // 0x14098f3d2: xor r8, rdi
    r8 = v4756;

    // 0x14098f3d9: mov rcx, r8
    rcx = v4778;

    // 0x14098f3e0: mov r9, r8
    r9 = v4778;

    // 0x14098f413: mov r9, rcx
    r9 = v4861;

    // 0x14098f420: mov r8, r11
    r8 = v4467;

    // 0x14098f423: xor r8, rdi
    r8 = v4865;

    // 0x14098f42a: mov rcx, r8
    rcx = v4876;

    // 0x14098f431: mov r10, r8
    r10 = v4876;

    // 0x14098f456: add rsi, rax
    rsi = t50;

    // 0x14098f459: mov rax, r10
    rax = v4936;

    // 0x14098f45c: sub rax, rsi
    rax = t51;

    // 0x14098f469: add r12, rax
    r12 = t52;

    // 0x14098f470: add r12, rsi
    r12 = v4954;

    // 0x14098f47d: mov rdi, r14
    rdi = v4162;

    // 0x14098f480: xor rdi, rsi
    rdi = t53;

    // 0x14098f483: imul rdi, rsi
    rdi = t54;

    // 0x14098f487: mov rcx, rdi
    rcx = v5005;

    // 0x14098f48a: shr rcx, 0x3c
    rcx = t55;

    // 0x14098f48e: mov rdx, rdi
    rdx = v5005;

    // 0x14098f491: shr rdx, 0x20
    rdx = t56;

    // 0x14098f495: shr rdx, cl
    rdx = t57;

    // 0x14098f4a2: mov r9, r14
    r9 = v4162;

    // 0x14098f4a5: xor r9, r8
    r9 = t58;

    // 0x14098f4a8: imul r9, r8
    r9 = t59;

    // 0x14098f4ac: mov rcx, r9
    rcx = v5045;

    // 0x14098f4af: shr rcx, 0x3c
    rcx = t60;

    // 0x14098f4b3: mov rax, r9
    rax = v5045;

    // 0x14098f4b6: shr rax, 0x20
    rax = t61;

    // 0x14098f4ba: shr rax, cl
    rax = t62;

    // 0x14098f4bd: xor rdx, rdi
    rdx = t63;

    // 0x14098f4c0: imul rdx, rsi
    rdx = t64;

    // 0x14098f4c4: xor rax, r9
    rax = t65;

    // 0x14098f4c7: imul rax, r8
    rax = t66;

    // 0x14098f4cb: xor rdx, rax
    rdx = t67;

    // 0x14098f4d8: xor rcx, rdx
    rcx = t68;

    // 0x14098f4db: mov r8, rcx
    r8 = v5105;

    // 0x14098f4ef: mov r9, r14
    r9 = v4162;

    // 0x14098f4f2: mov rsi, r14
    rsi = v4162;

    // 0x14098f4f5: xor rsi, rdx
    rsi = t69;

    // 0x14098f4f8: imul rsi, rdx
    rsi = t70;

    // 0x14098f4fc: mov rcx, rsi
    rcx = v5138;

    // 0x14098f4ff: shr rcx, 0x3c
    rcx = t71;

    // 0x14098f503: mov rdi, rsi
    rdi = v5138;

    // 0x14098f506: shr rdi, 0x20
    rdi = t72;

    // 0x14098f50a: shr rdi, cl
    rdi = t73;

    // 0x14098f50d: xor rdi, rsi
    rdi = t74;

    // 0x14098f510: imul rdi, rdx
    rdi = t75;

    // 0x14098f514: xor rdi, rax
    rdi = t76;

    // 0x14098f521: xor rsi, rdi
    rsi = t77;

    // 0x14098f52b: mov rdx, r15
    rdx = v4707;

    // 0x14098f538: mov dil, byte ptr [rbp - 0x28]
    rdi = t78;

    // 0x14098f549: sub r14, r12
    r14 = t79;

    // 0x14098f550: imul r14, r11
    r14 = v5233;

    // 0x14098f554: mov rcx, r8
    rcx = v5112;

    // 0x14098f557: or rcx, rsi
    rcx = t80;

    // 0x14098f55a: sete dl
    rdx = t81;

    // 0x14098f567: mov r8, r9
    r8 = v5127;

    // 0x14098f56a: mov r10, r9
    r10 = v5127;

    // 0x14098f574: xor r8, rsi
    r8 = t82;

    // 0x14098f577: imul r8, rsi
    r8 = t83;

    // 0x14098f57b: mov rcx, r8
    rcx = v5282;

    // 0x14098f57e: shr rcx, 0x3c
    rcx = t84;

    // 0x14098f582: mov r9, r8
    r9 = v5282;

    // 0x14098f585: shr r9, 0x20
    r9 = t85;

    // 0x14098f589: shr r9, cl
    r9 = t86;

    // 0x14098f58c: xor r9, r8
    r9 = t87;

    // 0x14098f58f: imul r9, rsi
    r9 = t88;

    // 0x14098f593: and dl, dil
    rdx = t89;

    // 0x14098f596: xor r9, rax
    r9 = t90;

    // 0x14098f5a6: xor rsi, r9
    rsi = t91;

    // 0x14098f5ad: sete r13b
    r13 = t92;

    // 0x14098f5bb: mov r8, r10
    r8 = v5262;

    // 0x14098f5be: xor r8, rsi
    r8 = t93;

    // 0x14098f5c1: imul r8, rsi
    r8 = t94;

    // 0x14098f5c5: mov rcx, r8
    rcx = v5376;

    // 0x14098f5c8: shr rcx, 0x3c
    rcx = t95;

    // 0x14098f5cc: mov r15, r8
    r15 = v5376;

    // 0x14098f5cf: shr r15, 0x20
    r15 = t96;

    // 0x14098f5d3: shr r15, cl
    r15 = t97;

    // 0x14098f5d6: movzx ecx, dl
    rcx = t98;

    // 0x14098f5d9: and r13d, ecx
    r13 = t99;

    // 0x14098f5dc: xor r15, r8
    r15 = t100;

    // 0x14098f5df: imul r15, rsi
    r15 = t101;

    // 0x14098f5e3: xor r15, rax
    r15 = t102;

    // 0x14098f5e6: sub r15, r12
    r15 = t103;

    // 0x14098f5e9: sub r15, r14
    r15 = t104;

    // 0x14098f5f6: add rbx, r15
    rbx = t105;

    // 0x14098f603: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3809;

    // 0x14098f607: mov r8, rdi
    r8 = v5463;

    // 0x14098f60a: xor r8, r10
    r8 = t106;

    // 0x14098f60d: imul r8, r10
    r8 = t107;

    // 0x14098f611: mov rcx, r8
    rcx = v5474;

    // 0x14098f614: shr rcx, 0x3c
    rcx = t108;

    // 0x14098f618: mov rsi, r8
    rsi = v5474;

    // 0x14098f61b: shr rsi, 0x20
    rsi = t109;

    // 0x14098f61f: shr rsi, cl
    rsi = t110;

    // 0x14098f62c: mov rax, rdi
    rax = v5463;

    // 0x14098f62f: xor rax, r15
    rax = t111;

    // 0x14098f632: imul rax, r15
    rax = t112;

    // 0x14098f636: mov rcx, rax
    rcx = v5514;

    // 0x14098f639: shr rcx, 0x3c
    rcx = t113;

    // 0x14098f63d: mov rdx, rax
    rdx = v5514;

    // 0x14098f640: shr rdx, 0x20
    rdx = t114;

    // 0x14098f644: shr rdx, cl
    rdx = t115;

    // 0x14098f647: xor rsi, r8
    rsi = t116;

    // 0x14098f64a: imul rsi, r10
    rsi = t117;

    // 0x14098f64e: xor rdx, rax
    rdx = t118;

    // 0x14098f651: imul rdx, r15
    rdx = t119;

    // 0x14098f655: xor rsi, rdx
    rsi = t120;

    // 0x14098f662: xor rax, rsi
    rax = t121;

    // 0x14098f66f: mov r8, rdi
    r8 = v5463;

    // 0x14098f672: xor r8, rsi
    r8 = t122;

    // 0x14098f675: imul r8, rsi
    r8 = t123;

    // 0x14098f679: mov rcx, r8
    rcx = v5592;

    // 0x14098f67c: shr rcx, 0x3c
    rcx = t124;

    // 0x14098f680: mov r10, r8
    r10 = v5592;

    // 0x14098f683: shr r10, 0x20
    r10 = t125;

    // 0x14098f687: shr r10, cl
    r10 = t126;

    // 0x14098f68a: xor r10, r8
    r10 = t127;

    // 0x14098f68d: imul r10, rsi
    r10 = t128;

    // 0x14098f691: xor r10, rdx
    r10 = t129;

    // 0x14098f69e: xor r8, r10
    r8 = t130;

    // 0x14098f6ab: mov r10, rdi
    r10 = v5463;

    // 0x14098f6ae: xor r10, rsi
    r10 = t131;

    // 0x14098f6b1: imul r10, rsi
    r10 = t132;

    // 0x14098f6b5: mov rcx, r10
    rcx = v5659;

    // 0x14098f6b8: shr rcx, 0x3c
    rcx = t133;

    // 0x14098f6bc: mov r15, r10
    r15 = v5659;

    // 0x14098f6bf: shr r15, 0x20
    r15 = t134;

    // 0x14098f6c3: shr r15, cl
    r15 = t135;

    // 0x14098f6c6: or r8, rax
    r8 = t136;

    // 0x14098f6c9: xor r15, r10
    r15 = t137;

    // 0x14098f6cc: imul r15, rsi
    r15 = t138;

    // 0x14098f6d0: xor r15, rdx
    r15 = t139;

    // 0x14098f6dd: xor rcx, r15
    rcx = t140;

    // 0x14098f6e0: imul rbx, r13
    rbx = t141;

    // 0x14098f6e8: mov r9, qword ptr [rbp - 0x10]
    r9 = v3006;

    // 0x14098f6f3: lea rsi, [r14 + rbx]
    rsi = t142;

    // 0x14098f6f7: add rsi, r12
    rsi = t143;

    // 0x14098f704: sub rax, rsi
    rax = t144;

    // 0x14098f712: imul rax, r10
    rax = v5760;

    // 0x14098f716: or rcx, r8
    rcx = t145;

    // 0x14098f71e: sete cl
    rcx = t146;

    // 0x14098f721: and ecx, r9d
    rcx = t147;

    // 0x14098f724: mov r9, rcx
    r9 = v5797;

    // 0x14098f731: xor rdi, r10
    rdi = t148;

    // 0x14098f734: imul rdi, r10
    rdi = t149;

    // 0x14098f738: mov rcx, rdi
    rcx = v5815;

    // 0x14098f73b: shr rcx, 0x3c
    rcx = t150;

    // 0x14098f73f: mov r15, rdi
    r15 = v5815;

    // 0x14098f742: shr r15, 0x20
    r15 = t151;

    // 0x14098f746: shr r15, cl
    r15 = t152;

    // 0x14098f749: xor r15, rdi
    r15 = t153;

    // 0x14098f74c: imul r15, r10
    r15 = t154;

    // 0x14098f750: xor r15, rdx
    r15 = t155;

    // 0x14098f753: mov rcx, r15
    rcx = v5855;

    // 0x14098f756: sub rcx, r12
    rcx = t156;

    // 0x14098f759: sub rcx, r14
    rcx = t157;

    // 0x14098f75c: sub rcx, rbx
    rcx = t158;

    // 0x14098f75f: sub rcx, rax
    rcx = t159;

    // 0x14098f76c: add rdx, rcx
    rdx = t160;

    // 0x14098f76f: add rsi, qword ptr [rbp - 0x68]
    rsi = t161;

    // 0x14098f773: add rsi, rax
    rsi = t162;

    // 0x14098f776: imul rdx, r9
    rdx = t163;

    // 0x14098f77a: add rsi, rdx
    rsi = t164;

    // 0x14098f77d: mov r8, qword ptr [rbp - 0x90]
    r8 = v4843;

    // 0x14098f799: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3783;

    // 0x14098f7a0: imul rdx, rdi
    rdx = t165;

    // 0x14098f7a4: or r13, r11
    r13 = t166;

    // 0x14098f7a7: mov r14, r13
    r14 = v5953;

    // 0x14098f7ae: mov cl, byte ptr [rbp - 0x40]
    rcx = t167;

    // 0x14098f7b1: mov ebx, ecx
    rbx = t168;

    // 0x14098f7b7: or bl, r10b
    rbx = t169;

    // 0x14098f7d0: or r13, r14
    r13 = v5960;

    // 0x14098f7d3: mov r8, r13
    r8 = v6023;

    // 0x14098f7d6: imul r8, rdi
    r8 = t170;

    // 0x14098f7e8: imul rbx, r8
    rbx = t171;

    // 0x14098f7ec: add rbx, rdx
    rbx = t172;

    // 0x14098f7ef: imul rdi, rcx
    rdi = t173;

    // 0x14098f7f3: imul r8, rax
    r8 = t174;

    // 0x14098f7f7: add r8, rdi
    r8 = t175;

    // 0x14098f804: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3796;

    // 0x14098f808: imul rax, rdi
    rax = t176;

    // 0x14098f80c: add rax, r8
    rax = t177;

    // 0x14098f80f: lea rdx, [r8 + rdi]
    rdx = t178;

    // 0x14098f813: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5768;

    // 0x14098f81a: imul rdx, rcx
    rdx = v6084;

    // 0x14098f81e: sub rax, rdx
    rax = t179;

    // 0x14098f821: add rdx, rbx
    rdx = t180;

    // 0x14098f824: mov r14, r9
    r14 = v5804;

    // 0x14098f82b: imul rax, r9
    rax = t181;

    // 0x14098f82f: add rdx, rax
    rdx = t182;

    // 0x14098f832: mov rax, qword ptr [rbp - 0x28]
    rax = v5345;

    // 0x14098f836: or rax, qword ptr [rbp - 0x98]
    rax = t183;

    // 0x14098f83d: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3863;

    // 0x14098f844: sub rdi, r9
    rdi = t184;

    // 0x14098f847: or r14, rcx
    r14 = t185;

    // 0x14098f84a: mov rbx, rcx
    rbx = v6086;

    // 0x14098f853: or rax, qword ptr [rbp - 0xa0]
    rax = t186;

    // 0x14098f864: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4034;

    // 0x14098f879: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4092;

    // 0x14098f892: lea rax, [rax + rsi + 0x85bb7]
    rax = t187;

    // 0x14098f89e: mov r8, qword ptr [rbp - 0x60]
    r8 = v2673;

    // 0x14098f8a9: setne dl
    rdx = t188;

    // 0x14098f8ac: or dl, cl
    rdx = t188;

    // 0x14098f8ae: and dl, r10b
    rdx = t189;

    // 0x14098f8b1: movzx edx, dl
    rdx = t190;

    // 0x14098f8b4: or rdx, r14
    rdx = t191;

    // 0x14098f8b7: imul rdx, rdi
    rdx = t192;

    // 0x14098f8bb: add rdx, r9
    rdx = t193;

    // 0x14098f8c5: or r11, qword ptr [rbp - 0x80]
    r11 = t194;

    // 0x14098f8c9: or r11, qword ptr [rbp - 0x18]
    r11 = v6296;

    // 0x14098f8cd: mov rax, qword ptr [rbp - 0x50]
    rax = v3809;

    // 0x14098f8d1: sub rax, r12
    rax = v6310;

    // 0x14098f8d4: mov rdx, r11
    rdx = v6303;

    // 0x14098f8d7: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5804;

    // 0x14098f8db: or rdx, rcx
    rdx = t195;

    // 0x14098f8de: imul rax, rdx
    rax = t196;

    // 0x14098f8e2: add rax, r12
    rax = v6331;

    // 0x14098f8ec: mov r9, qword ptr [rbp - 0x118]
    r9 = v2805;

    // 0x14098f8f3: imul r11, r9
    r11 = t197;

    // 0x14098f901: imul rsi, r11
    rsi = t198;

    // 0x14098f905: add rsi, qword ptr [rbp - 0x58]
    rsi = t199;

    // 0x14098f909: mov r10, rsi
    r10 = v6366;

    // 0x14098f916: imul r11, rsi
    r11 = t200;

    // 0x14098f928: add r11, rsi
    r11 = t201;

    // 0x14098f92b: imul r11, rcx
    r11 = t202;

    // 0x14098f92f: mov r12, rcx
    r12 = v6322;

    // 0x14098f932: add r11, r10
    r11 = t203;

    // 0x14098f94a: mov rax, qword ptr [rbp - 0x70]
    rax = v3105;

    // 0x14098f952: mov r11, r13
    r11 = v6023;

    // 0x14098f96b: add rsi, r10
    rsi = v6427;

    // 0x14098f976: add r11, rax
    r11 = v6453;

    // 0x14098f983: mov rax, qword ptr [rbp - 0x100]
    rax = v3708;

    // 0x14098f98e: lea r10, [rax + r11]
    r10 = v6471;

    // 0x14098f992: add rdi, r11
    rdi = v6473;

    // 0x14098f995: imul r10, rbx
    r10 = v6477;

    // 0x14098f999: add rsi, r10
    rsi = v6487;

    // 0x14098f99f: imul rdi, rcx
    rdi = t204;

    // 0x14098f9a3: add rdi, rsi
    rdi = t205;

    // 0x14098f9ad: mov rax, qword ptr [rbp - 0xf8]
    rax = v3835;

    // 0x14098f9b4: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4452;

    // 0x14098f9bb: sub rax, rcx
    rax = v6530;

    // 0x14098f9be: imul rax, rdx
    rax = t206;

    // 0x14098f9c2: add rax, rcx
    rax = v6542;

    // 0x14098f9cc: mov rax, qword ptr [rbp - 0xa8]
    rax = v5127;

    // 0x14098f9d3: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4467;

    // 0x14098f9da: sub rax, rcx
    rax = v6565;

    // 0x14098f9dd: imul rax, rdx
    rax = t207;

    // 0x14098f9e1: add rax, rcx
    rax = v6577;

    // 0x14098f9f9: mov rax, qword ptr [rbp - 0x108]
    rax = v3850;

    // 0x14098fa00: imul rdi, rax
    rdi = t208;

    // 0x14098fa04: imul r13, rax
    r13 = t209;

    // 0x14098fa16: imul rdx, r13
    rdx = t210;

    // 0x14098fa1a: add rdx, rdi
    rdx = t211;

    // 0x14098fa1d: imul rax, r10
    rax = t212;

    // 0x14098fa21: imul r13, rsi
    r13 = t213;

    // 0x14098fa25: add r13, rax
    r13 = t214;

    // 0x14098fa32: mov r11, qword ptr [rbp - 0x48]
    r11 = v2807;

    // 0x14098fa57: add rdi, r13
    rdi = t215;

    // 0x14098fa5a: add rsi, r13
    rsi = t216;

    // 0x14098fa5d: imul rdi, rbx
    rdi = v6681;

    // 0x14098fa61: sub rsi, rdi
    rsi = t217;

    // 0x14098fa6e: add r10, rsi
    r10 = t218;

    // 0x14098fa71: add rdi, rdx
    rdi = t219;

    // 0x14098fa74: imul r10, r12
    r10 = t220;

    // 0x14098fa78: add rdi, r10
    rdi = t221;

    // 0x14098fa82: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3770;

    // 0x14098fa86: mov rax, qword ptr [rbp - 0x38]
    rax = v6187;

    // 0x14098fa9a: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4713;

    // 0x14098faa1: mov rax, qword ptr [rbp - 0xc0]
    rax = v4907;

    // 0x14098faa8: or r9, rax
    r9 = v6772;

    // 0x14098faab: imul rdx, r9
    rdx = v6764;

    // 0x14098facc: imul rsi, r12
    rsi = t222;

    // 0x14098fad0: add rdi, rsi
    rdi = v6815;

    // 0x14098fae7: add r15, rcx
    r15 = t223;

    // 0x14098faea: sub r15, rdx
    r15 = t224;

    // 0x14098faf7: add rsi, r15
    rsi = t225;

    // 0x14098fb07: imul rsi, r12
    rsi = t226;

    // 0x14098fb0b: add rdi, rsi
    rdi = t227;

    // 0x14098fb27: mov rax, qword ptr [rbp - 0x110]
    rax = v3822;

    // 0x14098fb3e: add rsi, rdx
    rsi = v6932;

    // 0x14098fb52: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4474;

    // 0x14098fb56: imul rdx, rcx
    rdx = t228;

    // 0x14098fb64: imul rsi, rcx
    rsi = t229;

    // 0x14098fb72: add rdi, rsi
    rdi = t230;

    // 0x14098fb75: imul rdi, r9
    rdi = v6975;

    // 0x14098fb79: sub rsi, rdi
    rsi = t231;

    // 0x14098fb86: add r9, rsi
    r9 = t232;

    // 0x14098fb89: imul r9, qword ptr [rbp - 0x10]
    r9 = t233;

    // 0x14098fb8e: sub rsi, r9
    rsi = t234;

    // 0x14098fb9b: add rcx, rsi
    rcx = t235;

    // 0x14098fb9e: imul rcx, rbx
    rcx = v7019;

    // 0x14098fba2: sub rsi, rcx
    rsi = t236;

    // 0x14098fbaf: add rsi, r11
    rsi = t237;

    // 0x14098fbb2: imul rsi, r12
    rsi = t238;

    // 0x14098fbb6: add rdx, rax
    rdx = t239;

    // 0x14098fbb9: add rdx, rdi
    rdx = t240;

    // 0x14098fbbc: add rdx, r9
    rdx = t241;

    // 0x14098fbbf: add rdx, rcx
    rdx = t242;

    // 0x14098fbc2: add rdx, rsi
    rdx = t243;

    // 0x14098fbcf: add rcx, rdx
    rcx = t244;

    // 0x14098fbd2: add rcx, qword ptr [rbp - 0x40]
    rcx = t245;

    // 0x14098fbd6: mov r12, r8
    r12 = v6215;

    // 0x14098fbe0: pop rbp
    rbp = v2057;

    // 0x14048ed9f: mov rsp, r12
    rsp = v7111;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6125;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6270;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6335;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6511;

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
    rbx = v6546;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6581;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6731;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048edaf: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t246;
    *(uint8_t*)0x7fff001fee4e = t247;
    *(uint8_t*)0x7fff001fee4d = t248;
    *(uint8_t*)0x7fff001fee4c = t249;
    *(uint8_t*)0x7fff001fee4b = t250;
    *(uint8_t*)0x7fff001fee4a = t251;
    *(uint8_t*)0x7fff001fee49 = t252;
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
    *(uint8_t*)0x7fff001fee77 = t253;
    *(uint8_t*)0x7fff001fee76 = t254;
    *(uint8_t*)0x7fff001fee75 = t255;
    *(uint8_t*)0x7fff001fee74 = t256;
    *(uint8_t*)0x7fff001fee73 = t257;
    *(uint8_t*)0x7fff001fee72 = t258;
    *(uint8_t*)0x7fff001fee71 = t259;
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
    *(uint8_t*)0x7fff001fee97 = t260;
    *(uint8_t*)0x7fff001fee96 = t261;
    *(uint8_t*)0x7fff001fee95 = t262;
    *(uint8_t*)0x7fff001fee94 = t263;
    *(uint8_t*)0x7fff001fee93 = t264;
    *(uint8_t*)0x7fff001fee92 = t265;
    *(uint8_t*)0x7fff001fee91 = t266;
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
    *(uint8_t*)0x7fff001feecf = t267;
    *(uint8_t*)0x7fff001feece = t268;
    *(uint8_t*)0x7fff001feecd = t269;
    *(uint8_t*)0x7fff001feecc = t270;
    *(uint8_t*)0x7fff001feecb = t271;
    *(uint8_t*)0x7fff001feeca = t272;
    *(uint8_t*)0x7fff001feec9 = t273;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t274;
    *(uint8_t*)0x7fff001fee26 = t275;
    *(uint8_t*)0x7fff001fee25 = t276;
    *(uint8_t*)0x7fff001fee24 = t277;
    *(uint8_t*)0x7fff001fee23 = t278;
    *(uint8_t*)0x7fff001fee22 = t279;
    *(uint8_t*)0x7fff001fee21 = t280;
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
    *(uint8_t*)0x7fff001fef2f = t281;
    *(uint8_t*)0x7fff001fef2e = t282;
    *(uint8_t*)0x7fff001fef2d = t283;
    *(uint8_t*)0x7fff001fef2c = t284;
    *(uint8_t*)0x7fff001fef2b = t285;
    *(uint8_t*)0x7fff001fef2a = t286;
    *(uint8_t*)0x7fff001fef29 = t287;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t288;
    *(uint8_t*)0x7fff001fef3e = t289;
    *(uint8_t*)0x7fff001fef3d = t290;
    *(uint8_t*)0x7fff001fef3c = t291;
    *(uint8_t*)0x7fff001fef3b = t292;
    *(uint8_t*)0x7fff001fef3a = t293;
    *(uint8_t*)0x7fff001fef39 = t294;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t295;
    *(uint8_t*)0x7fff001fef46 = t296;
    *(uint8_t*)0x7fff001fef45 = t297;
    *(uint8_t*)0x7fff001fef44 = t298;
    *(uint8_t*)0x7fff001fef43 = t299;
    *(uint8_t*)0x7fff001fef42 = t300;
    *(uint8_t*)0x7fff001fef41 = t301;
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
    *(uint8_t*)0x7fff001fef67 = t302;
    *(uint8_t*)0x7fff001fef66 = t303;
    *(uint8_t*)0x7fff001fef65 = t304;
    *(uint8_t*)0x7fff001fef64 = t305;
    *(uint8_t*)0x7fff001fef63 = t306;
    *(uint8_t*)0x7fff001fef62 = t307;
    *(uint8_t*)0x7fff001fef61 = t308;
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
    *(uint8_t*)0x7fff001fef97 = t309;
    *(uint8_t*)0x7fff001fef96 = t310;
    *(uint8_t*)0x7fff001fef95 = t311;
    *(uint8_t*)0x7fff001fef94 = t312;
    *(uint8_t*)0x7fff001fef93 = t313;
    *(uint8_t*)0x7fff001fef92 = t314;
    *(uint8_t*)0x7fff001fef91 = t315;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t316;
    *(uint8_t*)0x7fff001fef9e = t317;
    *(uint8_t*)0x7fff001fef9d = t318;
    *(uint8_t*)0x7fff001fef9c = t319;
    *(uint8_t*)0x7fff001fef9b = t320;
    *(uint8_t*)0x7fff001fef9a = t321;
    *(uint8_t*)0x7fff001fef99 = t322;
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
    *(uint8_t*)0x7fff001fefb7 = t323;
    *(uint8_t*)0x7fff001fefb6 = t324;
    *(uint8_t*)0x7fff001fefb5 = t325;
    *(uint8_t*)0x7fff001fefb4 = t326;
    *(uint8_t*)0x7fff001fefb3 = t327;
    *(uint8_t*)0x7fff001fefb2 = t328;
    *(uint8_t*)0x7fff001fefb1 = t329;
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

    // 0x1403c3f9c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414db2db: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414db2e9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1414db2fe: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14098ed6c: push rbp
    *(uint8_t*)0x7fff001fee37 = t302;
    *(uint8_t*)0x7fff001fee36 = t303;
    *(uint8_t*)0x7fff001fee35 = t304;
    *(uint8_t*)0x7fff001fee34 = t305;
    *(uint8_t*)0x7fff001fee33 = t306;
    *(uint8_t*)0x7fff001fee32 = t307;
    *(uint8_t*)0x7fff001fee31 = t308;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14098eda8: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x77;
    *(uint8_t*)0x7fff001fedde = 0x1b;
    *(uint8_t*)0x7fff001feddd = 0x81;
    *(uint8_t*)0x7fff001feddc = 0xba;
    *(uint8_t*)0x7fff001feddb = 0xd8;
    *(uint8_t*)0x7fff001fedda = 0x2a;
    *(uint8_t*)0x7fff001fedd9 = 0x70;
    *(uint64_t*)0x7fff001fedd8 = v2827;

    // 0x14098edbe: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v2805;

    // 0x14098edec: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa922ac6e45e32c31;

    // 0x14098edef: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14098edfd: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa922ac6e45e32c32;

    // 0x14098ee12: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xdd15043402a19ed0;

    // 0x14098ee19: mov dword ptr [rbp - 0x20], edi
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x14098ee26: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xdd15043402a19ecf;

    // 0x14098ee34: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2972;

    // 0x14098ee48: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5885eaf598100eca;

    // 0x14098ee4f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3006;

    // 0x14098ee60: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0xfb;
    *(uint8_t*)0x7fff001fedee = 0x8;
    *(uint8_t*)0x7fff001feded = 0x6;
    *(uint8_t*)0x7fff001fedec = 0x38;
    *(uint8_t*)0x7fff001fedeb = 0xb7;
    *(uint8_t*)0x7fff001fedea = 0x75;
    *(uint8_t*)0x7fff001fede9 = 0x43;
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x14098ee93: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3105;

    // 0x14098eec5: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x14098ef20: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14098ef28: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14098ef65: cmp r12, r13
    *(bytes<0>*)<sym> = v3180;

    // 0x14098ef6c: cmp r8, r13
    *(bytes<0>*)<sym> = v3220;

    // 0x14098efd1: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14098efd8: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14098efe5: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14098efeb: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14098f01b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x2e;
    *(uint8_t*)0x7fff001fed36 = 0xd8;
    *(uint8_t*)0x7fff001fed35 = 0x22;
    *(uint8_t*)0x7fff001fed34 = 0xd5;
    *(uint8_t*)0x7fff001fed33 = 0xd1;
    *(uint8_t*)0x7fff001fed32 = 0xcf;
    *(uint8_t*)0x7fff001fed31 = 0x33;
    *(uint64_t*)0x7fff001fed30 = v3708;

    // 0x14098f051: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0xc6;
    *(uint8_t*)0x7fff001fedce = 0xe4;
    *(uint8_t*)0x7fff001fedcd = 0x64;
    *(uint8_t*)0x7fff001fedcc = 0x3;
    *(uint8_t*)0x7fff001fedcb = 0xa2;
    *(uint8_t*)0x7fff001fedca = 0x67;
    *(uint8_t*)0x7fff001fedc9 = 0x1d;
    *(uint64_t*)0x7fff001fedc8 = v3770;

    // 0x14098f059: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t330;
    *(uint8_t*)0x7fff001fed5e = t331;
    *(uint8_t*)0x7fff001fed5d = t332;
    *(uint8_t*)0x7fff001fed5c = t333;
    *(uint8_t*)0x7fff001fed5b = t334;
    *(uint8_t*)0x7fff001fed5a = t335;
    *(uint8_t*)0x7fff001fed59 = t336;
    *(uint64_t*)0x7fff001fed58 = v3783;

    // 0x14098f064: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t337;
    *(uint8_t*)0x7fff001fedfe = t338;
    *(uint8_t*)0x7fff001fedfd = t339;
    *(uint8_t*)0x7fff001fedfc = t340;
    *(uint8_t*)0x7fff001fedfb = t341;
    *(uint8_t*)0x7fff001fedfa = t342;
    *(uint8_t*)0x7fff001fedf9 = t343;
    *(uint64_t*)0x7fff001fedf8 = v3796;

    // 0x14098f06f: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t344;
    *(uint8_t*)0x7fff001fede6 = t345;
    *(uint8_t*)0x7fff001fede5 = t346;
    *(uint8_t*)0x7fff001fede4 = t347;
    *(uint8_t*)0x7fff001fede3 = t348;
    *(uint8_t*)0x7fff001fede2 = t349;
    *(uint8_t*)0x7fff001fede1 = t350;
    *(uint64_t*)0x7fff001fede0 = v3809;

    // 0x14098f07a: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v3822;

    // 0x14098f088: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t351;
    *(uint8_t*)0x7fff001fed3e = t352;
    *(uint8_t*)0x7fff001fed3d = t353;
    *(uint8_t*)0x7fff001fed3c = t354;
    *(uint8_t*)0x7fff001fed3b = t355;
    *(uint8_t*)0x7fff001fed3a = t356;
    *(uint8_t*)0x7fff001fed39 = t357;
    *(uint64_t*)0x7fff001fed38 = v3835;

    // 0x14098f09d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t358;
    *(uint8_t*)0x7fff001fed2e = t359;
    *(uint8_t*)0x7fff001fed2d = t360;
    *(uint8_t*)0x7fff001fed2c = t361;
    *(uint8_t*)0x7fff001fed2b = t362;
    *(uint8_t*)0x7fff001fed2a = t363;
    *(uint8_t*)0x7fff001fed29 = t364;
    *(uint64_t*)0x7fff001fed28 = v3850;

    // 0x14098f0ab: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x11;
    *(uint8_t*)0x7fff001fed46 = 0xc9;
    *(uint8_t*)0x7fff001fed45 = 0x8a;
    *(uint8_t*)0x7fff001fed44 = 0x59;
    *(uint8_t*)0x7fff001fed43 = 0x45;
    *(uint8_t*)0x7fff001fed42 = 0x8b;
    *(uint8_t*)0x7fff001fed41 = 0x72;
    *(uint64_t*)0x7fff001fed40 = v3863;

    // 0x14098f0bc: mov qword ptr [rcx + r10], rax
    *(uint8_t*)0x7fff001ff00f = 0x2e;
    *(uint8_t*)0x7fff001ff00e = 0xd8;
    *(uint8_t*)0x7fff001ff00d = 0x22;
    *(uint8_t*)0x7fff001ff00c = 0xd5;
    *(uint8_t*)0x7fff001ff00b = 0xd1;
    *(uint8_t*)0x7fff001ff00a = 0xcf;
    *(uint8_t*)0x7fff001ff009 = 0x33;
    *(uint64_t*)0x7fff001ff008 = v3760;

    // 0x14098f14a: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0xdd;
    *(uint8_t*)0x7fff001fed4e = 0x88;
    *(uint8_t*)0x7fff001fed4d = 0x82;
    *(uint8_t*)0x7fff001fed4c = 0xe6;
    *(uint8_t*)0x7fff001fed4b = 0xd6;
    *(uint8_t*)0x7fff001fed4a = 0x6e;
    *(uint8_t*)0x7fff001fed49 = 0x3c;
    *(uint64_t*)0x7fff001fed48 = v4034;

    // 0x14098f178: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x36;
    *(uint8_t*)0x7fff001fed56 = 0xed;
    *(uint8_t*)0x7fff001fed55 = 0x81;
    *(uint8_t*)0x7fff001fed54 = 0xc4;
    *(uint8_t*)0x7fff001fed53 = 0x8;
    *(uint8_t*)0x7fff001fed52 = 0x8d;
    *(uint8_t*)0x7fff001fed51 = 0x8b;
    *(uint64_t*)0x7fff001fed50 = v4092;

    // 0x14098f2a3: cmp r10, rcx
    *(bytes<0>*)<sym> = t365;

    // 0x14098f2b4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4452;

    // 0x14098f2d1: and ecx, ebx
    *(bytes<0>*)<sym> = t366;

    // 0x14098f2d6: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t367;
    *(uint8_t*)0x7fff001fee06 = t368;
    *(uint8_t*)0x7fff001fee05 = t369;
    *(uint8_t*)0x7fff001fee04 = t370;
    *(uint8_t*)0x7fff001fee03 = t371;
    *(uint8_t*)0x7fff001fee02 = t372;
    *(uint8_t*)0x7fff001fee01 = t373;
    *(uint64_t*)0x7fff001fee00 = v4474;

    // 0x14098f36a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4645;

    // 0x14098f385: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x2;
    *(uint8_t*)0x7fff001fed86 = 0x8f;
    *(uint8_t*)0x7fff001fed85 = 0x9d;
    *(uint8_t*)0x7fff001fed84 = 0x3a;
    *(uint8_t*)0x7fff001fed83 = 0x7;
    *(uint8_t*)0x7fff001fed82 = 0xe;
    *(uint8_t*)0x7fff001fed81 = 0xfb;
    *(uint64_t*)0x7fff001fed80 = v4685;

    // 0x14098f39d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4713;

    // 0x14098f3cb: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4467;

    // 0x14098f409: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x9e;
    *(uint8_t*)0x7fff001feda6 = 0x4e;
    *(uint8_t*)0x7fff001feda5 = 0x7a;
    *(uint8_t*)0x7fff001feda4 = 0xd2;
    *(uint8_t*)0x7fff001feda3 = 0x68;
    *(uint8_t*)0x7fff001feda2 = 0x24;
    *(uint8_t*)0x7fff001feda1 = 0x82;
    *(uint64_t*)0x7fff001feda0 = v4843;

    // 0x14098f441: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4907;

    // 0x14098f452: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0xd4;
    *(uint8_t*)0x7fff001fee16 = 0x83;
    *(uint8_t*)0x7fff001fee15 = 0x53;
    *(uint8_t*)0x7fff001fee14 = 0x9f;
    *(uint8_t*)0x7fff001fee13 = 0x9b;
    *(uint8_t*)0x7fff001fee12 = 0x1e;
    *(uint8_t*)0x7fff001fee11 = 0xcf;
    *(uint64_t*)0x7fff001fee10 = v4936;

    // 0x14098f4de: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t374;
    *(uint8_t*)0x7fff001fed9e = t375;
    *(uint8_t*)0x7fff001fed9d = t376;
    *(uint8_t*)0x7fff001fed9c = t377;
    *(uint8_t*)0x7fff001fed9b = t378;
    *(uint8_t*)0x7fff001fed9a = t379;
    *(uint8_t*)0x7fff001fed99 = t380;
    *(uint64_t*)0x7fff001fed98 = v5105;

    // 0x14098f524: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t381;
    *(uint8_t*)0x7fff001fed96 = t382;
    *(uint8_t*)0x7fff001fed95 = t383;
    *(uint8_t*)0x7fff001fed94 = t384;
    *(uint8_t*)0x7fff001fed93 = t385;
    *(uint8_t*)0x7fff001fed92 = t386;
    *(uint8_t*)0x7fff001fed91 = t387;
    *(uint64_t*)0x7fff001fed90 = v5187;

    // 0x14098f533: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xf0;

    // 0x14098f56d: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t388;
    *(uint8_t*)0x7fff001fed8e = t389;
    *(uint8_t*)0x7fff001fed8d = t390;
    *(uint8_t*)0x7fff001fed8c = t391;
    *(uint8_t*)0x7fff001fed8b = t392;
    *(uint8_t*)0x7fff001fed8a = t393;
    *(uint8_t*)0x7fff001fed89 = t394;
    *(uint64_t*)0x7fff001fed88 = v5127;

    // 0x14098f5a9: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t395;
    *(uint8_t*)0x7fff001fee0e = t396;
    *(uint8_t*)0x7fff001fee0d = t397;
    *(uint8_t*)0x7fff001fee0c = t398;
    *(uint8_t*)0x7fff001fee0b = t399;
    *(uint8_t*)0x7fff001fee0a = t400;
    *(uint8_t*)0x7fff001fee09 = t401;
    *(uint64_t*)0x7fff001fee08 = v5345;

    // 0x14098f5d6: movzx ecx, dl
    *(bytes<0>*)<sym> = t402;
    *(bytes<0>*)<sym> = t403;

    // 0x14098f5d9: and r13d, ecx
    *(bytes<0>*)<sym> = t404;

    // 0x14098f6e4: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t405;
    *(uint8_t*)0x7fff001fedb6 = t406;
    *(uint8_t*)0x7fff001fedb5 = t407;
    *(uint8_t*)0x7fff001fedb4 = t408;
    *(uint8_t*)0x7fff001fedb3 = t409;
    *(uint8_t*)0x7fff001fedb2 = t410;
    *(uint8_t*)0x7fff001fedb1 = t411;
    *(uint64_t*)0x7fff001fedb0 = v5410;

    // 0x14098f70b: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5768;

    // 0x14098f721: and ecx, r9d
    *(bytes<0>*)<sym> = t412;

    // 0x14098f7aa: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t413;
    *(uint8_t*)0x7fff001fee26 = t414;
    *(uint8_t*)0x7fff001fee25 = t415;
    *(uint8_t*)0x7fff001fee24 = t416;
    *(uint8_t*)0x7fff001fee23 = t417;
    *(uint8_t*)0x7fff001fee22 = t418;
    *(uint8_t*)0x7fff001fee21 = t419;
    *(uint64_t*)0x7fff001fee20 = v5953;

    // 0x14098f7b1: mov ebx, ecx
    *(bytes<0>*)<sym> = t420;

    // 0x14098f7cc: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6010;

    // 0x14098f827: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t421;
    *(uint8_t*)0x7fff001fedbe = t422;
    *(uint8_t*)0x7fff001fedbd = t423;
    *(uint8_t*)0x7fff001fedbc = t424;
    *(uint8_t*)0x7fff001fedbb = t425;
    *(uint8_t*)0x7fff001fedba = t426;
    *(uint8_t*)0x7fff001fedb9 = t427;
    *(uint64_t*)0x7fff001fedb8 = v5804;

    // 0x14098f884: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6187;

    // 0x14098f89a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t428;
    *(uint8_t*)0x7fff001fedf6 = t429;
    *(uint8_t*)0x7fff001fedf5 = t430;
    *(uint8_t*)0x7fff001fedf4 = t431;
    *(uint8_t*)0x7fff001fedf3 = t432;
    *(uint8_t*)0x7fff001fedf2 = t433;
    *(uint8_t*)0x7fff001fedf1 = t434;
    *(uint64_t*)0x7fff001fedf0 = v6202;

    // 0x14098f8a2: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = t428;
    *(uint8_t*)0x7fff001fee46 = t429;
    *(uint8_t*)0x7fff001fee45 = t430;
    *(uint8_t*)0x7fff001fee44 = t431;
    *(uint8_t*)0x7fff001fee43 = t432;
    *(uint8_t*)0x7fff001fee42 = t433;
    *(uint8_t*)0x7fff001fee41 = t434;
    *(uint64_t*)0x7fff001fee40 = v6202;

    // 0x14098f8a5: mov qword ptr [r8 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t435;
    *(uint8_t*)0x7fff001fee4e = t436;
    *(uint8_t*)0x7fff001fee4d = t437;
    *(uint8_t*)0x7fff001fee4c = t438;
    *(uint8_t*)0x7fff001fee4b = t439;
    *(uint8_t*)0x7fff001fee4a = t440;
    *(uint8_t*)0x7fff001fee49 = t441;
    *(uint64_t*)0x7fff001fee48 = v6125;

    // 0x14098f8b1: movzx edx, dl
    *(bytes<0>*)<sym> = t442;
    *(bytes<0>*)<sym> = t443;

    // 0x14098f8be: mov qword ptr [r8 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t444;
    *(uint8_t*)0x7fff001fee96 = t445;
    *(uint8_t*)0x7fff001fee95 = t446;
    *(uint8_t*)0x7fff001fee94 = t447;
    *(uint8_t*)0x7fff001fee93 = t448;
    *(uint8_t*)0x7fff001fee92 = t449;
    *(uint8_t*)0x7fff001fee91 = t450;
    *(uint64_t*)0x7fff001fee90 = v6270;

    // 0x14098f8e5: mov qword ptr [r8 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t451;
    *(uint8_t*)0x7fff001feece = t452;
    *(uint8_t*)0x7fff001feecd = t453;
    *(uint8_t*)0x7fff001feecc = t454;
    *(uint8_t*)0x7fff001feecb = t455;
    *(uint8_t*)0x7fff001feeca = t456;
    *(uint8_t*)0x7fff001feec9 = t457;
    *(uint64_t*)0x7fff001feec8 = v6335;

    // 0x14098f935: mov qword ptr [r8 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = t458;
    *(uint8_t*)0x7fff001feeee = t459;
    *(uint8_t*)0x7fff001feeed = t460;
    *(uint8_t*)0x7fff001feeec = t461;
    *(uint8_t*)0x7fff001feeeb = t462;
    *(uint8_t*)0x7fff001feeea = t463;
    *(uint8_t*)0x7fff001feee9 = t464;
    *(uint64_t*)0x7fff001feee8 = v6402;

    // 0x14098f9a6: mov qword ptr [r8 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t465;
    *(uint8_t*)0x7fff001fef36 = t466;
    *(uint8_t*)0x7fff001fef35 = t467;
    *(uint8_t*)0x7fff001fef34 = t468;
    *(uint8_t*)0x7fff001fef33 = t469;
    *(uint8_t*)0x7fff001fef32 = t470;
    *(uint8_t*)0x7fff001fef31 = t471;
    *(uint64_t*)0x7fff001fef30 = v6511;

    // 0x14098f9c5: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t472;
    *(uint8_t*)0x7fff001fef96 = t473;
    *(uint8_t*)0x7fff001fef95 = t474;
    *(uint8_t*)0x7fff001fef94 = t475;
    *(uint8_t*)0x7fff001fef93 = t476;
    *(uint8_t*)0x7fff001fef92 = t477;
    *(uint8_t*)0x7fff001fef91 = t478;
    *(uint64_t*)0x7fff001fef90 = v6546;

    // 0x14098f9e4: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t479;
    *(uint8_t*)0x7fff001fef9e = t480;
    *(uint8_t*)0x7fff001fef9d = t481;
    *(uint8_t*)0x7fff001fef9c = t482;
    *(uint8_t*)0x7fff001fef9b = t483;
    *(uint8_t*)0x7fff001fef9a = t484;
    *(uint8_t*)0x7fff001fef99 = t485;
    *(uint64_t*)0x7fff001fef98 = v6581;

    // 0x14098fa7b: mov qword ptr [r8 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t486;
    *(uint8_t*)0x7fff001fefb6 = t487;
    *(uint8_t*)0x7fff001fefb5 = t488;
    *(uint8_t*)0x7fff001fefb4 = t489;
    *(uint8_t*)0x7fff001fefb3 = t490;
    *(uint8_t*)0x7fff001fefb2 = t491;
    *(uint8_t*)0x7fff001fefb1 = t492;
    *(uint64_t*)0x7fff001fefb0 = v6731;

    // 0x14098fad3: mov qword ptr [r8 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t493;
    *(uint8_t*)0x7fff001fefde = t494;
    *(uint8_t*)0x7fff001fefdd = t495;
    *(uint8_t*)0x7fff001fefdc = t496;
    *(uint8_t*)0x7fff001fefdb = t497;
    *(uint8_t*)0x7fff001fefda = t498;
    *(uint8_t*)0x7fff001fefd9 = t499;
    *(uint64_t*)0x7fff001fefd8 = v6819;

    // 0x14098fb0e: mov qword ptr [r8 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t500;
    *(uint8_t*)0x7fff001fefe6 = t501;
    *(uint8_t*)0x7fff001fefe5 = t502;
    *(uint8_t*)0x7fff001fefe4 = t503;
    *(uint8_t*)0x7fff001fefe3 = t504;
    *(uint8_t*)0x7fff001fefe2 = t505;
    *(uint8_t*)0x7fff001fefe1 = t506;
    *(uint64_t*)0x7fff001fefe0 = v6887;

    // 0x14098fb41: mov qword ptr [r8 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x45;
    *(uint8_t*)0x7fff001fefe9 = 0x27;
    *(uint64_t*)0x7fff001fefe8 = v6940;

    // 0x14048eda2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xed;
    *(uint64_t*)0x7fff001fee38 = 0x14048eda7;

    // 0x14048edaf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xed;
    *(uint64_t*)0x7fff001feff8 = 0x14048edb3;

    // 0x2ed822d5d1cf330c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t507;
    *(uint8_t*)0x2ed822d5d1cf330c = t507;

    // 0x2ed822d5d1cf330e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t508;
    *(uint8_t*)0x2ed822d5d1cf330c = t508;

    // 0x2ed822d5d1cf3310: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t509;
    *(uint8_t*)0x2ed822d5d1cf330c = t509;

    // 0x2ed822d5d1cf3312: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t510;
    *(uint8_t*)0x2ed822d5d1cf330c = t510;

    // 0x2ed822d5d1cf3314: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t511;
    *(uint8_t*)0x2ed822d5d1cf330c = t511;

    // 0x2ed822d5d1cf3316: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t512;
    *(uint8_t*)0x2ed822d5d1cf330c = t512;

    // 0x2ed822d5d1cf3318: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t513;
    *(uint8_t*)0x2ed822d5d1cf330c = t513;

    // 0x2ed822d5d1cf331a: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t514;
    *(uint8_t*)0x2ed822d5d1cf330c = t514;

    // 0x2ed822d5d1cf331c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t515;
    *(uint8_t*)0x2ed822d5d1cf330c = t515;

    // 0x2ed822d5d1cf331e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t516;
    *(uint8_t*)0x2ed822d5d1cf330c = t516;

    // 0x2ed822d5d1cf3320: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t517;
    *(uint8_t*)0x2ed822d5d1cf330c = t517;

    // 0x2ed822d5d1cf3322: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t518;
    *(uint8_t*)0x2ed822d5d1cf330c = t518;

    // 0x2ed822d5d1cf3324: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t519;
    *(uint8_t*)0x2ed822d5d1cf330c = t519;

    // 0x2ed822d5d1cf3326: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t520;
    *(uint8_t*)0x2ed822d5d1cf330c = t520;

    // 0x2ed822d5d1cf3328: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t521;
    *(uint8_t*)0x2ed822d5d1cf330c = t521;

    // 0x2ed822d5d1cf332a: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t522;
    *(uint8_t*)0x2ed822d5d1cf330c = t522;

    // 0x2ed822d5d1cf332c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t523;
    *(uint8_t*)0x2ed822d5d1cf330c = t523;

    // 0x2ed822d5d1cf332e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t524;
    *(uint8_t*)0x2ed822d5d1cf330c = t524;

    // 0x2ed822d5d1cf3330: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t525;
    *(uint8_t*)0x2ed822d5d1cf330c = t525;

    // 0x2ed822d5d1cf3332: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t526;
    *(uint8_t*)0x2ed822d5d1cf330c = t526;

    // 0x2ed822d5d1cf3334: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t527;
    *(uint8_t*)0x2ed822d5d1cf330c = t527;

    // 0x2ed822d5d1cf3336: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t528;
    *(uint8_t*)0x2ed822d5d1cf330c = t528;

    // 0x2ed822d5d1cf3338: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t529;
    *(uint8_t*)0x2ed822d5d1cf330c = t529;

    // 0x2ed822d5d1cf333a: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t530;
    *(uint8_t*)0x2ed822d5d1cf330c = t530;

    // 0x2ed822d5d1cf333c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t531;
    *(uint8_t*)0x2ed822d5d1cf330c = t531;

    // 0x2ed822d5d1cf333e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t532;
    *(uint8_t*)0x2ed822d5d1cf330c = t532;

    // 0x2ed822d5d1cf3340: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t533;
    *(uint8_t*)0x2ed822d5d1cf330c = t533;

    // 0x2ed822d5d1cf3342: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t534;
    *(uint8_t*)0x2ed822d5d1cf330c = t534;

    // 0x2ed822d5d1cf3344: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t535;
    *(uint8_t*)0x2ed822d5d1cf330c = t535;

    // 0x2ed822d5d1cf3346: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t536;
    *(uint8_t*)0x2ed822d5d1cf330c = t536;

    // 0x2ed822d5d1cf3348: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t537;
    *(uint8_t*)0x2ed822d5d1cf330c = t537;

    // 0x2ed822d5d1cf334a: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t538;
    *(uint8_t*)0x2ed822d5d1cf330c = t538;

    // 0x2ed822d5d1cf334c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t539;
    *(uint8_t*)0x2ed822d5d1cf330c = t539;

    // 0x2ed822d5d1cf334e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t540;
    *(uint8_t*)0x2ed822d5d1cf330c = t540;

    // 0x2ed822d5d1cf3350: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t541;
    *(uint8_t*)0x2ed822d5d1cf330c = t541;

    // 0x2ed822d5d1cf3352: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t542;
    *(uint8_t*)0x2ed822d5d1cf330c = t542;

    // 0x2ed822d5d1cf3354: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t543;
    *(uint8_t*)0x2ed822d5d1cf330c = t543;

    // 0x2ed822d5d1cf3356: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t544;
    *(uint8_t*)0x2ed822d5d1cf330c = t544;

    // 0x2ed822d5d1cf3358: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t545;
    *(uint8_t*)0x2ed822d5d1cf330c = t545;

    // 0x2ed822d5d1cf335a: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t546;
    *(uint8_t*)0x2ed822d5d1cf330c = t546;

    // 0x2ed822d5d1cf335c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t547;
    *(uint8_t*)0x2ed822d5d1cf330c = t547;

    // 0x2ed822d5d1cf335e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t548;
    *(uint8_t*)0x2ed822d5d1cf330c = t548;

    // 0x2ed822d5d1cf3360: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t549;
    *(uint8_t*)0x2ed822d5d1cf330c = t549;
```
