# Devirtualized pseudocode — chain driver_1404552e6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404552e6` |
| seed | `0x90a96c08c959e478` |
| insns_emulated | `3611` |
| expected_insns | `921` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2befd7f430365380` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 902 |
| raw mem_writes | 6358 |
| stmts after lifting | 2152 |
| constant-only writes before fold | 1174 |
| constant-only writes after fold  | 1174 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 566 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x2befd7f430363f38
   rcx = 0xc1294278294ecb3a
   rdx = 0x797da76b4d36112c
   r12 = 0x7fff001ff038
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x2befd7f430365382
```

## CSE common sub-expressions

```
    t1 = (v3513 + v3494)
    t2 = (v4169 ^ v4167)
    t3 = (v4171 * v4167)
    t4 = (v4182 >> 0x3c)
    t5 = (v4191 >> 0x20)
    t6 = (v4193 >> (zext<64>(extract<7:0>(v4184)) & 0x3f))
    t7 = (v4200 ^ v4178)
    t8 = (v4216 ^ v4214)
    t9 = (v4218 * v4214)
   t10 = (v4229 >> 0x3c)
   t11 = (v4238 >> 0x20)
   t12 = (v4240 >> (zext<64>(extract<7:0>(v4231)) & 0x3f))
   t13 = (v4207 * v4167)
   t14 = (v4247 ^ v4225)
   t15 = (v4258 * v4214)
   t16 = (v4254 ^ v4265)
   t17 = (v4278 ^ v4276)
   t18 = (v4280 * v4276)
   t19 = (v4291 >> 0x3c)
   t20 = (v4300 >> 0x20)
   t21 = (v4302 >> (zext<64>(extract<7:0>(v4293)) & 0x3f))
   t22 = (v4316 ^ v4269)
   t23 = (v4309 ^ v4287)
   t24 = (v4325 * v4276)
   t25 = (v4332 ^ v4265)
   t26 = (v4343 ^ v4336)
   t27 = (v4345 | v4318)
   t28 = (v4361 ^ v4359)
   t29 = (v4363 * v4359)
   t30 = (v4374 >> 0x3c)
   t31 = (v4383 >> 0x20)
   t32 = (v4385 >> (zext<64>(extract<7:0>(v4376)) & 0x3f))
   t33 = (v4392 ^ v4370)
   t34 = (v4399 * v4359)
   t35 = (v4406 ^ v4265)
   t36 = (v4417 ^ v4410)
   t37 = (v4419 | v4352)
   t38 = concat(0x0, ((v4501 == 1) ? 0x1 : 0x0))
   t39 = (v4507 ^ v4505)
   t40 = (v4509 * v4505)
   t41 = (v4520 >> 0x3c)
   t42 = (v4529 >> 0x20)
   t43 = (v4531 >> (zext<64>(extract<7:0>(v4522)) & 0x3f))
   t44 = (v4538 ^ v4516)
   t45 = (v4658 * v4505)
   t46 = (v4665 ^ v4265)
   t47 = (v4687 - v4454)
   t48 = (v4705 + v4697)
   t49 = (v4741 ^ v4739)
   t50 = (v4743 * v4739)
   t51 = (v4754 >> 0x3c)
   t52 = (v4763 >> 0x20)
   t53 = (v4765 >> (zext<64>(extract<7:0>(v4756)) & 0x3f))
   t54 = (v4772 ^ v4750)
   t55 = (v4799 ^ v4797)
   t56 = (v4801 * v4797)
   t57 = (v4812 >> 0x3c)
   t58 = (v4821 >> 0x20)
   t59 = (v4823 >> (zext<64>(extract<7:0>(v4814)) & 0x3f))
   t60 = (v4779 * v4739)
   t61 = (v4830 ^ v4808)
   t62 = (v4841 * v4797)
   t63 = (v4837 ^ v4848)
   t64 = (v4861 ^ v4859)
   t65 = (v4863 * v4859)
   t66 = (v4874 >> 0x3c)
   t67 = (v4883 >> 0x20)
   t68 = (v4885 >> (zext<64>(extract<7:0>(v4876)) & 0x3f))
   t69 = (v4899 ^ v4852)
   t70 = (v4892 ^ v4870)
   t71 = (v4908 * v4859)
   t72 = (v4915 ^ v4848)
   t73 = (v4926 ^ v4919)
   t74 = (v4928 | v4901)
   t75 = (v4944 ^ v4942)
   t76 = (v4946 * v4942)
   t77 = (v4957 >> 0x3c)
   t78 = (v4966 >> 0x20)
   t79 = (v4968 >> (zext<64>(extract<7:0>(v4959)) & 0x3f))
   t80 = (v4975 ^ v4953)
   t81 = (v4982 * v4942)
   t82 = (v4989 ^ v4848)
   t83 = (v5000 ^ v4993)
   t84 = (v5002 | v4935)
   t85 = concat(0x0, ((v5033 == 1) ? 0x1 : 0x0))
   t86 = (v4165 ^ v5048)
   t87 = (v5050 * v5048)
   t88 = (v5061 >> 0x3c)
   t89 = (v5070 >> 0x20)
   t90 = (v5072 >> (zext<64>(extract<7:0>(v5063)) & 0x3f))
   t91 = (v5079 ^ v5057)
   t92 = (v5086 * v5048)
   t93 = (v5093 ^ v4848)
   t94 = (v5115 - v4454)
   t95 = (v5149 + v5141)
   t96 = (v5226 & v5228)
   t97 = (v5230 + v5230)
   t98 = (v5245 + v5228)
   t99 = (v5247 - v5237)
  t100 = (v5291 & v5289)
  t101 = (v5255 & v5289)
  t102 = (v5307 >> 0x2a)
  t103 = (v5316 >> 0x29)
  t104 = zext<?>(v5325)
  t105 = zext<?>(v5341)
  t106 = (v5265 & v5289)
  t107 = zext<?>(v5376)
  t108 = zext<?>(v5385)
  t109 = zext<?>(v5399)
  t110 = zext<?>(v5407)
  t111 = zext<?>(v5416)
  t112 = zext<?>(v5425)
  t113 = (v5426 << 0x2a)
  t114 = (v5441 - v5443)
  t115 = (v5445 + v5434)
  t116 = zext<?>(v5461)
  t117 = zext<?>(v5464)
  t118 = (v5465 + v5465)
  t119 = (v5480 + v5228)
  t120 = (v5482 - v5472)
  t121 = (v5443 + v5502)
  t122 = (v5525 - v5515)
  t123 = (v5541 & v5539)
  t124 = (v5492 & v5539)
  t125 = (v5557 >> 0x21)
  t126 = (v5490 >> 0x20)
  t127 = zext<?>(v5573)
  t128 = zext<?>(v5589)
  t129 = (v5494 & v5539)
  t130 = zext<?>(v5613)
  t131 = zext<?>(v5622)
  t132 = (v5623 << 0x21)
  t133 = (v5598 - v5515)
  t134 = (v5638 + v5631)
  t135 = -(v5695)
  t136 = (v5775 - v5768)
  t137 = concat(extract<63:8>(v5543), 0x0)
  t138 = (v6290 - v6283)
  t139 = (v6371 * v6373)
  t140 = (v6375 + v6381)
  t141 = (v6381 + v6373)
  t142 = (v6440 + v6426)
  t143 = -(v6474)
  t144 = (v6474 * v6466)
  t145 = (v6560 << 0x2a)
  t146 = (v6562 + v5350)
  t147 = (v6569 >> 0x2c)
  t148 = (v6594 - v6613)
  t149 = zext<?>(v6642)
  t150 = zext<?>(v6645)
  t151 = zext<?>(v6655)
  t152 = zext<?>(v6658)
  t153 = zext<?>(v6666)
  t154 = zext<?>(v6675)
  t155 = zext<?>(v6684)
  t156 = zext<?>(v6692)
  t157 = zext<?>(v6701)
  t158 = zext<?>(v6704)
  t159 = zext<?>(v6713)
  t160 = (v6721 >> 0x1b)
  t161 = zext<?>(v6730)
  t162 = zext<?>(v6733)
  t163 = (v6741 >> 0x1a)
  t164 = zext<?>(v6750)
  t165 = concat(0x0, (((~(v6767) & ~(v6771)) == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v6783)
  t167 = zext<?>(v6794)
  t168 = zext<?>(v6803)
  t169 = (v6804 << 0x1b)
  t170 = (v6714 | v6814)
  t171 = zext<?>(v6828)
  t172 = zext<?>(v6836)
  t173 = (v6844 >> 0x36)
  t174 = (v6640 >> 0x35)
  t175 = zext<?>(v6860)
  t176 = zext<?>(v6868)
  t177 = zext<?>(v6876)
  t178 = concat(0x0, ((v6897 == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v6901)
  t180 = concat(0x0, (((~(v6918) & ~(v6922)) == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v6926)
  t182 = zext<?>(v6934)
  t183 = concat(extract<63:16>(v6846), (extract<15:0>(v6846) + zext<?>(v6944)))
  t184 = zext<?>(v7058)
  t185 = (v7067 & v6821)
  t186 = zext<?>(v7076)
  t187 = (v7077 << 0x36)
  t188 = (v7069 | v7085)
  t189 = (v7099 * v6613)
  t190 = (v7107 + v6613)
  t191 = (v7101 * v7092)
  t192 = (v7092 - v7109)
  t193 = (v7111 - v7109)
  t194 = (v7137 - v7109)
  t195 = (v7103 - v7171)
  t196 = (v7268 + v4669)
  t197 = (v7284 + v7266)
  t198 = (v7306 + v7298)
  t199 = (v7634 << 0x2c)
  t200 = (v7716 | v7578)
  t201 = (v7732 * v7730)
  t202 = (v7738 >> 0x20)
  t203 = (v7747 >> 0x3c)
  t204 = (v7740 >> (zext<64>(extract<7:0>(v7749)) & 0x3f))
  t205 = (v7756 ^ v7734)
  t206 = (v7763 * v7730)
  t207 = (v7770 ^ v7723)
  t208 = (v7794 * v7774)
  t209 = (v7800 ^ v7723)
  t210 = (v7802 ^ v7796)
  t211 = (v7774 * v7714)
  t212 = (v7820 - v7816)
  t213 = extract<63:56>(v2048)
  t214 = extract<55:48>(v2048)
  t215 = extract<47:40>(v2048)
  t216 = extract<39:32>(v2048)
  t217 = extract<31:24>(v2048)
  t218 = extract<23:16>(v2048)
  t219 = extract<15:8>(v2048)
  t220 = extract<63:56>(v2050)
  t221 = extract<55:48>(v2050)
  t222 = extract<47:40>(v2050)
  t223 = extract<39:32>(v2050)
  t224 = extract<31:24>(v2050)
  t225 = extract<23:16>(v2050)
  t226 = extract<15:8>(v2050)
  t227 = extract<63:56>(v2054)
  t228 = extract<55:48>(v2054)
  t229 = extract<47:40>(v2054)
  t230 = extract<39:32>(v2054)
  t231 = extract<31:24>(v2054)
  t232 = extract<23:16>(v2054)
  t233 = extract<15:8>(v2054)
  t234 = extract<63:56>(v2058)
  t235 = extract<55:48>(v2058)
  t236 = extract<47:40>(v2058)
  t237 = extract<39:32>(v2058)
  t238 = extract<31:24>(v2058)
  t239 = extract<23:16>(v2058)
  t240 = extract<15:8>(v2058)
  t241 = extract<63:56>(v2056)
  t242 = extract<55:48>(v2056)
  t243 = extract<47:40>(v2056)
  t244 = extract<39:32>(v2056)
  t245 = extract<31:24>(v2056)
  t246 = extract<23:16>(v2056)
  t247 = extract<15:8>(v2056)
  t248 = extract<63:56>(v2051)
  t249 = extract<55:48>(v2051)
  t250 = extract<47:40>(v2051)
  t251 = extract<39:32>(v2051)
  t252 = extract<31:24>(v2051)
  t253 = extract<23:16>(v2051)
  t254 = extract<15:8>(v2051)
  t255 = extract<63:56>(v2053)
  t256 = extract<55:48>(v2053)
  t257 = extract<47:40>(v2053)
  t258 = extract<39:32>(v2053)
  t259 = extract<31:24>(v2053)
  t260 = extract<23:16>(v2053)
  t261 = extract<15:8>(v2053)
  t262 = extract<63:56>(v2055)
  t263 = extract<55:48>(v2055)
  t264 = extract<47:40>(v2055)
  t265 = extract<39:32>(v2055)
  t266 = extract<31:24>(v2055)
  t267 = extract<23:16>(v2055)
  t268 = extract<15:8>(v2055)
  t269 = extract<63:56>(v2057)
  t270 = extract<55:48>(v2057)
  t271 = extract<47:40>(v2057)
  t272 = extract<39:32>(v2057)
  t273 = extract<31:24>(v2057)
  t274 = extract<23:16>(v2057)
  t275 = extract<15:8>(v2057)
  t276 = extract<63:56>(v2403)
  t277 = extract<55:48>(v2403)
  t278 = extract<47:40>(v2403)
  t279 = extract<39:32>(v2403)
  t280 = extract<31:24>(v2403)
  t281 = extract<23:16>(v2403)
  t282 = extract<15:8>(v2403)
  t283 = extract<63:56>(v2059)
  t284 = extract<55:48>(v2059)
  t285 = extract<47:40>(v2059)
  t286 = extract<39:32>(v2059)
  t287 = extract<31:24>(v2059)
  t288 = extract<23:16>(v2059)
  t289 = extract<15:8>(v2059)
  t290 = extract<63:56>(v2049)
  t291 = extract<55:48>(v2049)
  t292 = extract<47:40>(v2049)
  t293 = extract<39:32>(v2049)
  t294 = extract<31:24>(v2049)
  t295 = extract<23:16>(v2049)
  t296 = extract<15:8>(v2049)
  t297 = extract<63:56>(v3515)
  t298 = extract<55:48>(v3515)
  t299 = extract<47:40>(v3515)
  t300 = extract<39:32>(v3515)
  t301 = extract<31:24>(v3515)
  t302 = extract<23:16>(v3515)
  t303 = extract<15:8>(v3515)
  t304 = extract<63:56>(v4545)
  t305 = extract<55:48>(v4545)
  t306 = extract<47:40>(v4545)
  t307 = extract<39:32>(v4545)
  t308 = extract<31:24>(v4545)
  t309 = extract<23:16>(v4545)
  t310 = extract<15:8>(v4545)
  t311 = extract<63:56>(v4558)
  t312 = extract<55:48>(v4558)
  t313 = extract<47:40>(v4558)
  t314 = extract<39:32>(v4558)
  t315 = extract<31:24>(v4558)
  t316 = extract<23:16>(v4558)
  t317 = extract<15:8>(v4558)
  t318 = extract<63:56>(v4571)
  t319 = extract<55:48>(v4571)
  t320 = extract<47:40>(v4571)
  t321 = extract<39:32>(v4571)
  t322 = extract<31:24>(v4571)
  t323 = extract<23:16>(v4571)
  t324 = extract<15:8>(v4571)
  t325 = extract<63:56>(v4584)
  t326 = extract<55:48>(v4584)
  t327 = extract<47:40>(v4584)
  t328 = extract<39:32>(v4584)
  t329 = extract<31:24>(v4584)
  t330 = extract<23:16>(v4584)
  t331 = extract<15:8>(v4584)
  t332 = extract<63:56>(v4597)
  t333 = extract<55:48>(v4597)
  t334 = extract<47:40>(v4597)
  t335 = extract<39:32>(v4597)
  t336 = extract<31:24>(v4597)
  t337 = extract<23:16>(v4597)
  t338 = extract<15:8>(v4597)
  t339 = extract<63:56>(v4610)
  t340 = extract<55:48>(v4610)
  t341 = extract<47:40>(v4610)
  t342 = extract<39:32>(v4610)
  t343 = extract<31:24>(v4610)
  t344 = extract<23:16>(v4610)
  t345 = extract<15:8>(v4610)
  t346 = extract<63:56>(v4669)
  t347 = extract<55:48>(v4669)
  t348 = extract<47:40>(v4669)
  t349 = extract<39:32>(v4669)
  t350 = extract<31:24>(v4669)
  t351 = extract<23:16>(v4669)
  t352 = extract<15:8>(v4669)
  t353 = extract<63:56>(v5097)
  t354 = extract<55:48>(v5097)
  t355 = extract<47:40>(v5097)
  t356 = extract<39:32>(v5097)
  t357 = extract<31:24>(v5097)
  t358 = extract<23:16>(v5097)
  t359 = extract<15:8>(v5097)
  t360 = (extract<31:0>(v5318) & 0x3cbed3)
  t361 = (v5300 - v5293)
  t362 = (extract<31:0>(v5309) + zext<?>(v5335))
  t363 = (v5300 - v5350)
  t364 = extract<63:56>(v5350)
  t365 = extract<55:48>(v5350)
  t366 = extract<47:40>(v5350)
  t367 = extract<39:32>(v5350)
  t368 = extract<31:24>(v5350)
  t369 = extract<23:16>(v5350)
  t370 = extract<15:8>(v5350)
  t371 = (v5341 - (v5325 + zext<?>(v5359)))
  t372 = extract<31:0>((0x1e5f69 + v5377))
  t373 = extract<63:56>(v5386)
  t374 = extract<55:48>(v5386)
  t375 = extract<47:40>(v5386)
  t376 = extract<39:32>(v5386)
  t377 = extract<31:24>((0x1e5f69 + v5377))
  t378 = extract<23:16>((0x1e5f69 + v5377))
  t379 = extract<15:8>((0x1e5f69 + v5377))
  t380 = (v5385 | 0x3)
  t381 = -(v5399)
  t382 = (v5407 + v5376)
  t383 = (v5416 + 0x1e5f6c)
  t384 = extract<31:0>(v5228)
  t385 = (v5461 & 0xca60f3af)
  t386 = (extract<31:0>(v5566) & 0x3ba87cb7)
  t387 = (v5550 - v5543)
  t388 = (extract<31:0>(v5559) + zext<?>(v5583))
  t389 = (v5550 - v5598)
  t390 = (v5589 - (v5573 + zext<?>(v5607)))
  t391 = (v5613 + 0x5dd43e5b)
  t392 = extract<63:56>(v5736)
  t393 = extract<55:48>(v5736)
  t394 = extract<47:40>(v5736)
  t395 = extract<39:32>(v5736)
  t396 = extract<31:24>(v5736)
  t397 = extract<23:16>(v5736)
  t398 = extract<15:8>(v5736)
  t399 = extract<63:56>(v6623)
  t400 = extract<55:48>(v6623)
  t401 = extract<47:40>(v6623)
  t402 = extract<39:32>(v6623)
  t403 = extract<31:24>(v6623)
  t404 = extract<23:16>(v6623)
  t405 = extract<15:8>(v6623)
  t406 = extract<31:0>(v6640)
  t407 = (v6642 & 0x7ffffff)
  t408 = (v6655 & 0x36c63a0)
  t409 = (v6658 + v6658)
  t410 = (0x36c63a0 + extract<31:0>(v6640))
  t411 = (v6675 & 0x7ffffff)
  t412 = -(v6666)
  t413 = extract<31:0>((v6640 + v6693))
  t414 = (v6701 + 0x36c63a0)
  t415 = (v6704 & 0x7ffffff)
  t416 = extract<31:0>(v6723)
  t417 = (v6730 & 0x7ffffff)
  t418 = (extract<31:0>(v6743) & 0x59c931a)
  t419 = (v6713 - v6684)
  t420 = (v6684 - v6645)
  t421 = ((extract<31:0>(v6723) + 0x2ce498d) + zext<?>(v6777))
  t422 = (v6783 - v6750)
  t423 = (v6794 - extract<31:0>(v6773))
  t424 = (v6803 & 0x7ffffff)
  t425 = (v6783 & 0x7ffffff)
  t426 = (extract<31:0>(v6853) & 0x3ce)
  t427 = (v6750 | extract<31:0>(v6773))
  t428 = -(v6868)
  t429 = (v6876 & 0x7ffffff)
  t430 = (extract<31:0>(v6899) & extract<31:0>(v6773))
  t431 = (v6828 - v6836)
  t432 = (extract<31:0>(v6924) | v6901)
  t433 = (v6926 | v6860)
  t434 = (v6836 - v6733)
  t435 = extract<63:56>(v6965)
  t436 = extract<55:48>(v6965)
  t437 = extract<47:40>(v6965)
  t438 = extract<39:32>(v6965)
  t439 = extract<31:24>(v6965)
  t440 = extract<23:16>(v6965)
  t441 = extract<15:8>(v6965)
  t442 = extract<63:56>(v6448)
  t443 = extract<55:48>(v6448)
  t444 = extract<47:40>(v6448)
  t445 = extract<39:32>(v6448)
  t446 = extract<31:24>(v6448)
  t447 = extract<23:16>(v6448)
  t448 = extract<15:8>(v6448)
  t449 = extract<63:56>(v6605)
  t450 = extract<55:48>(v6605)
  t451 = extract<47:40>(v6605)
  t452 = extract<39:32>(v6605)
  t453 = extract<31:24>(v6605)
  t454 = extract<23:16>(v6605)
  t455 = extract<15:8>(v6605)
  t456 = (extract<31:0>(v7039) - v6934)
  t457 = (v7058 + 0x1e7)
  t458 = extract<63:56>(v7245)
  t459 = extract<55:48>(v7245)
  t460 = extract<47:40>(v7245)
  t461 = extract<39:32>(v7245)
  t462 = extract<31:24>(v7245)
  t463 = extract<23:16>(v7245)
  t464 = extract<15:8>(v7245)
  t465 = extract<63:56>(v7590)
  t466 = extract<55:48>(v7590)
  t467 = extract<47:40>(v7590)
  t468 = extract<39:32>(v7590)
  t469 = extract<31:24>(v7590)
  t470 = extract<23:16>(v7590)
  t471 = extract<15:8>(v7590)
  t472 = extract<63:56>(v7598)
  t473 = extract<55:48>(v7598)
  t474 = extract<47:40>(v7598)
  t475 = extract<39:32>(v7598)
  t476 = extract<31:24>(v7598)
  t477 = extract<23:16>(v7598)
  t478 = extract<15:8>(v7598)
  t479 = extract<63:56>(v7630)
  t480 = extract<55:48>(v7630)
  t481 = extract<47:40>(v7630)
  t482 = extract<39:32>(v7630)
  t483 = extract<31:24>(v7630)
  t484 = extract<23:16>(v7630)
  t485 = extract<15:8>(v7630)
  t486 = extract<63:56>(v7628)
  t487 = extract<55:48>(v7628)
  t488 = extract<47:40>(v7628)
  t489 = extract<39:32>(v7628)
  t490 = extract<31:24>(v7628)
  t491 = extract<23:16>(v7628)
  t492 = extract<15:8>(v7628)
  t493 = extract<7:0>(v7822)
  t494 = (0x2 * extract<7:0>(v7822))
  t495 = (0x3 * extract<7:0>(v7822))
  t496 = (0x4 * extract<7:0>(v7822))
  t497 = (0x5 * extract<7:0>(v7822))
  t498 = (0x6 * extract<7:0>(v7822))
  t499 = (0x7 * extract<7:0>(v7822))
  t500 = (0x8 * extract<7:0>(v7822))
  t501 = (0x9 * extract<7:0>(v7822))
  t502 = (0xa * extract<7:0>(v7822))
  t503 = (0xb * extract<7:0>(v7822))
  t504 = (0xc * extract<7:0>(v7822))
  t505 = (0xd * extract<7:0>(v7822))
  t506 = (0xe * extract<7:0>(v7822))
  t507 = (0xf * extract<7:0>(v7822))
  t508 = (0x10 * extract<7:0>(v7822))
  t509 = (0x11 * extract<7:0>(v7822))
  t510 = (0x12 * extract<7:0>(v7822))
  t511 = (0x13 * extract<7:0>(v7822))
  t512 = (0x14 * extract<7:0>(v7822))
  t513 = (0x15 * extract<7:0>(v7822))
  t514 = (0x16 * extract<7:0>(v7822))
  t515 = (0x17 * extract<7:0>(v7822))
  t516 = (0x18 * extract<7:0>(v7822))
  t517 = (0x19 * extract<7:0>(v7822))
  t518 = (0x1a * extract<7:0>(v7822))
  t519 = (0x1b * extract<7:0>(v7822))
  t520 = (0x1c * extract<7:0>(v7822))
  t521 = (0x1d * extract<7:0>(v7822))
  t522 = (0x1e * extract<7:0>(v7822))
  t523 = (0x1f * extract<7:0>(v7822))
  t524 = (0x20 * extract<7:0>(v7822))
  t525 = (0x21 * extract<7:0>(v7822))
  t526 = (0x22 * extract<7:0>(v7822))
  t527 = (0x23 * extract<7:0>(v7822))
  t528 = (0x24 * extract<7:0>(v7822))
  t529 = (0x25 * extract<7:0>(v7822))
  t530 = (0x26 * extract<7:0>(v7822))
  t531 = (0x27 * extract<7:0>(v7822))
  t532 = (0x28 * extract<7:0>(v7822))
  t533 = (0x29 * extract<7:0>(v7822))
  t534 = (0x2a * extract<7:0>(v7822))
  t535 = (0x2b * extract<7:0>(v7822))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14001dfb5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d0ab44: mov rbp, rsp
    rbp = v2770;

    // 0x141d0ab4e: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141d0ab56: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141d0ab89: mov rcx, rdx
    rcx = v2792;

    // 0x141d0ab8c: mov r14, rdx
    r14 = v2792;

    // 0x141d0abb6: imul rdi, rsi
    rdi = v2873;

    // 0x141d0abf5: mov r9, r8
    r9 = v2910;

    // 0x141d0abfc: add rax, rdi
    rax = v2885;

    // 0x141d0ac28: mov r10, r8
    r10 = v3014;

    // 0x141d0ac3b: sub rdx, rdi
    rdx = v3027;

    // 0x141d0ac4b: mov r13, rax
    r13 = v3045;

    // 0x141d0ac89: mov r9, r11
    r9 = v2794;

    // 0x141d0ac8f: sub rdx, rdi
    rdx = v3106;

    // 0x141d0ac9f: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141d0acb1: add rcx, rdi
    rcx = v3145;

    // 0x141d0acca: mov rax, r10
    rax = v3016;

    // 0x141d0acd1: add rdx, r8
    rdx = v3163;

    // 0x141d0ace2: mov rdx, rcx
    rdx = v3171;

    // 0x141d0ace5: mov rbx, rcx
    rbx = v3171;

    // 0x141d0acef: mov rcx, rdx
    rcx = v3222;

    // 0x141d0acf6: mov rdi, rdx
    rdi = v3222;

    // 0x141d0ad0d: mov r11, rbx
    r11 = v3213;

    // 0x141d0ad17: mov rcx, r11
    rcx = v3269;

    // 0x141d0ad1e: mov rdx, r11
    rdx = v3269;

    // 0x141d0ad40: mov r11, rbx
    r11 = v3213;

    // 0x141d0ad43: mov r8, rbx
    r8 = v3213;

    // 0x141d0ad4d: mov rcx, r11
    rcx = v3333;

    // 0x141d0ad54: mov rbx, r11
    rbx = v3333;

    // 0x141d0ad5b: shr rbx, cl
    rbx = v3348;

    // 0x141d0ad8c: mov r11, r8
    r11 = v3324;

    // 0x141d0ad9a: mov rcx, r11
    rcx = v3421;

    // 0x141d0ada1: mov rbx, r11
    rbx = v3421;

    // 0x141d0addb: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x141d0ade0: add rdi, r11
    rdi = t1;

    // 0x141d0adfa: mov r11, r8
    r11 = v3324;

    // 0x141d0ae04: mov rcx, r11
    rcx = v3561;

    // 0x141d0ae0b: mov rbx, r11
    rbx = v3561;

    // 0x141d0ae31: mov r8, rdx
    r8 = v3625;

    // 0x141d0ae34: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141d0ae46: mov r11, rcx
    r11 = v3629;

    // 0x141d0ae49: mov rbx, rcx
    rbx = v3629;

    // 0x141d0ae4c: xor r11, r10
    r11 = v3631;

    // 0x141d0ae53: mov rcx, r11
    rcx = v3644;

    // 0x141d0ae5a: mov rdx, r11
    rdx = v3644;

    // 0x141d0ae7f: mov r10, rbx
    r10 = v3635;

    // 0x141d0ae82: xor r10, rdi
    r10 = v3702;

    // 0x141d0ae89: mov rcx, r10
    rcx = v3713;

    // 0x141d0ae90: mov r11, r10
    r11 = v3713;

    // 0x141d0ae97: shr r11, cl
    r11 = v3728;

    // 0x141d0aec2: mov r10, rbx
    r10 = v3635;

    // 0x141d0aec5: mov r13, rbx
    r13 = v3635;

    // 0x141d0aec8: xor r10, rdi
    r10 = v3780;

    // 0x141d0aecf: mov rcx, r10
    rcx = v3793;

    // 0x141d0aed6: mov r11, r10
    r11 = v3793;

    // 0x141d0aef7: mov rdi, rcx
    rdi = v3842;

    // 0x141d0af1f: sub r14, r15
    r14 = v3897;

    // 0x141d0af22: imul r14, rcx
    r14 = v3899;

    // 0x141d0af36: mov r10, r13
    r10 = v3784;

    // 0x141d0af40: xor r10, rdi
    r10 = v3920;

    // 0x141d0af47: mov rcx, r10
    rcx = v3942;

    // 0x141d0af4e: mov r11, r10
    r11 = v3942;

    // 0x141d0af7e: mov r8, rcx
    r8 = v4023;

    // 0x141d0af8f: mov r10, r13
    r10 = v3784;

    // 0x141d0af92: xor r10, rdi
    r10 = v4029;

    // 0x141d0af99: mov rcx, r10
    rcx = v4040;

    // 0x141d0afa0: mov rbx, r10
    rbx = v4040;

    // 0x141d0afbb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141d0afc6: mov r11, r15
    r11 = v3862;

    // 0x141d0afc9: add rax, r15
    rax = v4105;

    // 0x141d0afd3: add r11, r14
    r11 = v3907;

    // 0x141d0afe6: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x141d0aff5: mov rax, r13
    rax = v4165;

    // 0x141d0aff8: xor rax, rdi
    rax = t2;

    // 0x141d0affb: imul rax, rdi
    rax = t3;

    // 0x141d0afff: mov rcx, rax
    rcx = v4178;

    // 0x141d0b002: shr rcx, 0x3c
    rcx = t4;

    // 0x141d0b006: mov rdx, rax
    rdx = v4178;

    // 0x141d0b009: shr rdx, 0x20
    rdx = t5;

    // 0x141d0b00d: shr rdx, cl
    rdx = t6;

    // 0x141d0b010: xor rdx, rax
    rdx = t7;

    // 0x141d0b01d: mov rbx, r13
    rbx = v4165;

    // 0x141d0b020: xor rbx, r10
    rbx = t8;

    // 0x141d0b023: imul rbx, r10
    rbx = t9;

    // 0x141d0b027: mov rcx, rbx
    rcx = v4225;

    // 0x141d0b02a: shr rcx, 0x3c
    rcx = t10;

    // 0x141d0b02e: mov rax, rbx
    rax = v4225;

    // 0x141d0b031: shr rax, 0x20
    rax = t11;

    // 0x141d0b035: shr rax, cl
    rax = t12;

    // 0x141d0b038: imul rdx, rdi
    rdx = t13;

    // 0x141d0b03c: xor rax, rbx
    rax = t14;

    // 0x141d0b03f: imul rax, r10
    rax = t15;

    // 0x141d0b043: xor rdx, rax
    rdx = t16;

    // 0x141d0b050: mov r10, r13
    r10 = v4165;

    // 0x141d0b053: xor r10, rdi
    r10 = t17;

    // 0x141d0b056: imul r10, rdi
    r10 = t18;

    // 0x141d0b05a: mov rcx, r10
    rcx = v4287;

    // 0x141d0b05d: shr rcx, 0x3c
    rcx = t19;

    // 0x141d0b061: mov rbx, r10
    rbx = v4287;

    // 0x141d0b064: shr rbx, 0x20
    rbx = t20;

    // 0x141d0b068: shr rbx, cl
    rbx = t21;

    // 0x141d0b075: xor rcx, rdx
    rcx = t22;

    // 0x141d0b078: xor rbx, r10
    rbx = t23;

    // 0x141d0b07b: imul rbx, rdi
    rbx = t24;

    // 0x141d0b07f: xor rbx, rax
    rbx = t25;

    // 0x141d0b08c: xor rdx, rbx
    rdx = t26;

    // 0x141d0b08f: or rdx, rcx
    rdx = t27;

    // 0x141d0b09c: mov r10, r13
    r10 = v4165;

    // 0x141d0b09f: xor r10, rdi
    r10 = t28;

    // 0x141d0b0a2: imul r10, rdi
    r10 = t29;

    // 0x141d0b0a6: mov rcx, r10
    rcx = v4370;

    // 0x141d0b0a9: shr rcx, 0x3c
    rcx = t30;

    // 0x141d0b0ad: mov rbx, r10
    rbx = v4370;

    // 0x141d0b0b0: shr rbx, 0x20
    rbx = t31;

    // 0x141d0b0b4: shr rbx, cl
    rbx = t32;

    // 0x141d0b0b7: xor rbx, r10
    rbx = t33;

    // 0x141d0b0ba: imul rbx, rdi
    rbx = t34;

    // 0x141d0b0be: xor rbx, rax
    rbx = t35;

    // 0x141d0b0cb: xor rcx, rbx
    rcx = t36;

    // 0x141d0b0ce: mov rdi, rsi
    rdi = v4157;

    // 0x141d0b0d9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2910;

    // 0x141d0b0e2: add r11, rdi
    r11 = v4139;

    // 0x141d0b0ff: or rcx, rdx
    rcx = t37;

    // 0x141d0b102: sete dil
    rdi = t38;

    // 0x141d0b110: mov r10, r13
    r10 = v4165;

    // 0x141d0b113: xor r10, rdx
    r10 = t39;

    // 0x141d0b116: imul r10, rdx
    r10 = t40;

    // 0x141d0b11a: mov rcx, r10
    rcx = v4516;

    // 0x141d0b11d: shr rcx, 0x3c
    rcx = t41;

    // 0x141d0b121: mov rbx, r10
    rbx = v4516;

    // 0x141d0b124: shr rbx, 0x20
    rbx = t42;

    // 0x141d0b128: shr rbx, cl
    rbx = t43;

    // 0x141d0b12b: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141d0b134: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141d0b140: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141d0b14c: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141d0b15b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141d0b16a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141d0b179: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2964;

    // 0x141d0b17d: mov r9, qword ptr [rbp - 0x30]
    r9 = v3190;

    // 0x141d0b181: mov r15, qword ptr [rbp - 0x20]
    r15 = v3477;

    // 0x141d0b18f: xor rbx, r10
    rbx = t44;

    // 0x141d0b192: imul rbx, rdx
    rbx = t45;

    // 0x141d0b196: xor rbx, rax
    rbx = t46;

    // 0x141d0b1a0: mov rax, rbx
    rax = v4669;

    // 0x141d0b1a3: sub rax, r11
    rax = t47;

    // 0x141d0b1a6: sub rax, r8
    rax = v4689;

    // 0x141d0b1b3: add rsi, rax
    rsi = t48;

    // 0x141d0b1cb: sub rdi, r10
    rdi = v4723;

    // 0x141d0b1d8: mov rax, r13
    rax = v4165;

    // 0x141d0b1db: xor rax, rbx
    rax = t49;

    // 0x141d0b1de: imul rax, rbx
    rax = t50;

    // 0x141d0b1e2: mov rcx, rax
    rcx = v4750;

    // 0x141d0b1e5: shr rcx, 0x3c
    rcx = t51;

    // 0x141d0b1e9: mov r9, rax
    r9 = v4750;

    // 0x141d0b1ec: shr r9, 0x20
    r9 = t52;

    // 0x141d0b1f0: shr r9, cl
    r9 = t53;

    // 0x141d0b1f3: xor r9, rax
    r9 = t54;

    // 0x141d0b207: mov rax, r13
    rax = v4165;

    // 0x141d0b20a: xor rax, r12
    rax = t55;

    // 0x141d0b20d: imul rax, r12
    rax = t56;

    // 0x141d0b211: mov rcx, rax
    rcx = v4808;

    // 0x141d0b214: shr rcx, 0x3c
    rcx = t57;

    // 0x141d0b218: mov rdx, rax
    rdx = v4808;

    // 0x141d0b21b: shr rdx, 0x20
    rdx = t58;

    // 0x141d0b21f: shr rdx, cl
    rdx = t59;

    // 0x141d0b222: imul r9, rbx
    r9 = t60;

    // 0x141d0b226: xor rdx, rax
    rdx = t61;

    // 0x141d0b229: imul rdx, r12
    rdx = t62;

    // 0x141d0b22d: xor r9, rdx
    r9 = t63;

    // 0x141d0b23a: mov rbx, r13
    rbx = v4165;

    // 0x141d0b23d: xor rbx, rax
    rbx = t64;

    // 0x141d0b240: imul rbx, rax
    rbx = t65;

    // 0x141d0b244: mov rcx, rbx
    rcx = v4870;

    // 0x141d0b247: shr rcx, 0x3c
    rcx = t66;

    // 0x141d0b24b: mov r12, rbx
    r12 = v4870;

    // 0x141d0b24e: shr r12, 0x20
    r12 = t67;

    // 0x141d0b252: shr r12, cl
    r12 = t68;

    // 0x141d0b25f: xor rcx, r9
    rcx = t69;

    // 0x141d0b262: xor r12, rbx
    r12 = t70;

    // 0x141d0b265: imul r12, rax
    r12 = t71;

    // 0x141d0b269: xor r12, rdx
    r12 = t72;

    // 0x141d0b276: xor r9, r12
    r9 = t73;

    // 0x141d0b279: or r9, rcx
    r9 = t74;

    // 0x141d0b286: mov rbx, r13
    rbx = v4165;

    // 0x141d0b289: xor rbx, rax
    rbx = t75;

    // 0x141d0b28c: imul rbx, rax
    rbx = t76;

    // 0x141d0b290: mov rcx, rbx
    rcx = v4953;

    // 0x141d0b293: shr rcx, 0x3c
    rcx = t77;

    // 0x141d0b297: mov r12, rbx
    r12 = v4953;

    // 0x141d0b29a: shr r12, 0x20
    r12 = t78;

    // 0x141d0b29e: shr r12, cl
    r12 = t79;

    // 0x141d0b2a1: xor r12, rbx
    r12 = t80;

    // 0x141d0b2a4: imul r12, rax
    r12 = t81;

    // 0x141d0b2a8: xor r12, rdx
    r12 = t82;

    // 0x141d0b2b5: xor rax, r12
    rax = t83;

    // 0x141d0b2b8: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3016;

    // 0x141d0b2c8: mov r15, rcx
    r15 = v5020;

    // 0x141d0b2cb: or rax, r9
    rax = t84;

    // 0x141d0b2d3: sete al
    rax = t85;

    // 0x141d0b2d8: mov rbx, rax
    rbx = v5039;

    // 0x141d0b2e5: xor r13, rax
    r13 = t86;

    // 0x141d0b2e8: imul r13, rax
    r13 = t87;

    // 0x141d0b2ec: mov rcx, r13
    rcx = v5057;

    // 0x141d0b2ef: shr rcx, 0x3c
    rcx = t88;

    // 0x141d0b2f3: mov r9, r13
    r9 = v5057;

    // 0x141d0b2f6: shr r9, 0x20
    r9 = t89;

    // 0x141d0b2fa: shr r9, cl
    r9 = t90;

    // 0x141d0b2fd: xor r9, r13
    r9 = t91;

    // 0x141d0b300: imul r9, rax
    r9 = t92;

    // 0x141d0b304: xor r9, rdx
    r9 = t93;

    // 0x141d0b30e: mov rax, r9
    rax = v5097;

    // 0x141d0b311: sub rax, r11
    rax = t94;

    // 0x141d0b314: sub rax, r8
    rax = v5117;

    // 0x141d0b317: sub rax, rsi
    rax = v5125;

    // 0x141d0b31a: sub rax, rdi
    rax = v5133;

    // 0x141d0b327: add rcx, rax
    rcx = t95;

    // 0x141d0b331: add r14, qword ptr [rbp - 0x40]
    r14 = v5159;

    // 0x141d0b335: add r14, r10
    r14 = v5167;

    // 0x141d0b338: add r14, rdi
    r14 = v5175;

    // 0x141d0b34c: mov r14, rbx
    r14 = v5046;

    // 0x141d0b34f: add rax, rcx
    rax = v5193;

    // 0x141d0b360: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4558;

    // 0x141d0b364: and rax, rdi
    rax = t96;

    // 0x141d0b367: add rax, rax
    rax = t97;

    // 0x141d0b374: add rdx, rdi
    rdx = t98;

    // 0x141d0b377: mov rcx, rdx
    rcx = v5247;

    // 0x141d0b37a: sub rdx, rax
    rdx = t99;

    // 0x141d0b37d: mov r9, rdx
    r9 = v5257;

    // 0x141d0b380: mov rax, qword ptr [rbp - 0x80]
    rax = v4069;

    // 0x141d0b384: or rax, qword ptr [rbp - 0x90]
    rax = v3879;

    // 0x141d0b38b: mov r8, rax
    r8 = v5269;

    // 0x141d0b39f: mov rax, rdi
    rax = v5228;

    // 0x141d0b3a2: and rax, r10
    rax = t100;

    // 0x141d0b3a5: and rcx, r10
    rcx = t101;

    // 0x141d0b3a8: mov rdx, rdi
    rdx = v5228;

    // 0x141d0b3ab: shr rdx, 0x2a
    rdx = t102;

    // 0x141d0b3af: mov rsi, rdi
    rsi = v5228;

    // 0x141d0b3b2: shr rsi, 0x29
    rsi = t103;

    // 0x141d0b3b6: and esi, 0x3cbed3
    rsi = t104;

    // 0x141d0b3bf: adc edx, 0
    rdx = t105;

    // 0x141d0b3c2: and r9, r10
    r9 = t106;

    // 0x141d0b3cc: sbb edx, esi
    rdx = t107;

    // 0x141d0b3ce: lea eax, [rdx + 0x1e5f69]
    rax = t108;

    // 0x141d0b3d8: or eax, 3
    rax = t109;

    // 0x141d0b3db: neg eax
    rax = t110;

    // 0x141d0b3dd: add eax, edx
    rax = t111;

    // 0x141d0b3df: add eax, 0x1e5f6c
    rax = t112;

    // 0x141d0b3e4: shl rax, 0x2a
    rax = t113;

    // 0x141d0b3e8: mov rsi, r9
    rsi = v5350;

    // 0x141d0b3eb: mov r11, qword ptr [rbp - 0x38]
    r11 = v4545;

    // 0x141d0b3ef: sub rsi, r11
    rsi = t114;

    // 0x141d0b3f2: add rsi, rax
    rsi = t115;

    // 0x141d0b3f5: mov ecx, edi
    rcx = t116;

    // 0x141d0b3f7: and ecx, 0xca60f3af
    rcx = t117;

    // 0x141d0b3fd: add rcx, rcx
    rcx = t118;

    // 0x141d0b40a: add rax, rdi
    rax = t119;

    // 0x141d0b40d: mov r10, rdi
    r10 = v5228;

    // 0x141d0b410: mov rdi, rax
    rdi = v5482;

    // 0x141d0b413: sub rax, rcx
    rax = t120;

    // 0x141d0b416: imul rsi, r8
    rsi = v5453;

    // 0x141d0b41a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4640;

    // 0x141d0b41e: or rdx, qword ptr [rbp - 0x58]
    rdx = v4472;

    // 0x141d0b422: add r11, rsi
    r11 = t121;

    // 0x141d0b425: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3324;

    // 0x141d0b429: mov r12, rbx
    r12 = v5523;

    // 0x141d0b42c: sub r12, r11
    r12 = t122;

    // 0x141d0b43d: mov r8, r10
    r8 = v5490;

    // 0x141d0b440: and r8, rcx
    r8 = t123;

    // 0x141d0b443: and rdi, rcx
    rdi = t124;

    // 0x141d0b446: mov r9, r10
    r9 = v5490;

    // 0x141d0b449: shr r9, 0x21
    r9 = t125;

    // 0x141d0b44d: shr r10, 0x20
    r10 = t126;

    // 0x141d0b451: and r10d, 0x3ba87cb7
    r10 = t127;

    // 0x141d0b45b: adc r9d, 0
    r9 = t128;

    // 0x141d0b45f: and rax, rcx
    rax = t129;

    // 0x141d0b465: sbb r9d, r10d
    r9 = t130;

    // 0x141d0b468: add r9d, 0x5dd43e5b
    r9 = t131;

    // 0x141d0b46f: shl r9, 0x21
    r9 = t132;

    // 0x141d0b473: sub rax, r11
    rax = t133;

    // 0x141d0b476: add rax, r9
    rax = t134;

    // 0x141d0b479: sub rax, r12
    rax = v5646;

    // 0x141d0b47c: add rsi, r12
    rsi = v5502;

    // 0x141d0b47f: add r12, r11
    r12 = v5515;

    // 0x141d0b482: mov r11, r15
    r11 = v5026;

    // 0x141d0b48d: add rsi, rax
    rsi = v5662;

    // 0x141d0b490: add r12, rax
    r12 = v5670;

    // 0x141d0b493: neg rsi
    rsi = t135;

    // 0x141d0b496: mov rdi, r14
    rdi = v5205;

    // 0x141d0b4a1: add r12, rsi
    r12 = v5703;

    // 0x141d0b4a8: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4005;

    // 0x141d0b4c0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3104;

    // 0x141d0b4c7: mov r9, qword ptr [rbp - 0x60]
    r9 = v3515;

    // 0x141d0b4cb: sub r9, rax
    r9 = t136;

    // 0x141d0b4d8: mov r8b, byte ptr [rbp - 1]
    r8 = t137;

    // 0x141d0b4ea: mov r14, r11
    r14 = v5678;

    // 0x141d0b4ed: or r14, rdi
    r14 = v5719;

    // 0x141d0b4f0: or r14, rdx
    r14 = v5508;

    // 0x141d0b507: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3494;

    // 0x141d0b51b: or rbx, r14
    rbx = v5823;

    // 0x141d0b51e: mov rax, r9
    rax = v5777;

    // 0x141d0b525: add rax, rdx
    rax = v5840;

    // 0x141d0b530: add rdi, rdx
    rdi = v5840;

    // 0x141d0b53c: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3784;

    // 0x141d0b543: mov r8, r11
    r8 = v5939;

    // 0x141d0b549: mov rsi, r11
    rsi = v5939;

    // 0x141d0b55a: mov r13, r9
    r13 = v5966;

    // 0x141d0b568: add r13, r12
    r13 = v5979;

    // 0x141d0b572: mov rdx, rcx
    rdx = v5991;

    // 0x141d0b579: add rdx, r13
    rdx = v5983;

    // 0x141d0b589: add rax, rax
    rax = v6014;

    // 0x141d0b596: add rdi, rdx
    rdi = v6029;

    // 0x141d0b599: mov r10, rdi
    r10 = v6031;

    // 0x141d0b59c: sub rdi, rax
    rdi = v6031;

    // 0x141d0b5a6: mov r8, r11
    r8 = v5939;

    // 0x141d0b5ee: mov rax, rcx
    rax = v6125;

    // 0x141d0b63e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4571;

    // 0x141d0b642: sub rcx, rax
    rcx = t138;

    // 0x141d0b649: add rcx, rax
    rcx = v6283;

    // 0x141d0b658: mov r8, qword ptr [rbp - 0x18]
    r8 = v4640;

    // 0x141d0b65f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5205;

    // 0x141d0b681: mov r10, qword ptr [rbp - 0x48]
    r10 = v3104;

    // 0x141d0b692: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4584;

    // 0x141d0b699: imul rcx, rsi
    rcx = t139;

    // 0x141d0b6aa: add rcx, rdx
    rcx = t140;

    // 0x141d0b6b5: add rdx, rsi
    rdx = t141;

    // 0x141d0b6b8: mov r9, qword ptr [rbp - 0x98]
    r9 = v5269;

    // 0x141d0b6bf: or r14, r9
    r14 = v6409;

    // 0x141d0b6c2: sub rdx, rcx
    rdx = v6401;

    // 0x141d0b6c5: imul rdx, r14
    rdx = v6418;

    // 0x141d0b6c9: add rcx, rax
    rcx = v6364;

    // 0x141d0b6d9: add r15, rdx
    r15 = t142;

    // 0x141d0b6dc: add r13, r11
    r13 = v5939;

    // 0x141d0b6f4: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4597;

    // 0x141d0b6fb: sub rax, rsi
    rax = t143;

    // 0x141d0b703: sub rdx, rsi
    rdx = t143;

    // 0x141d0b706: sub rdx, rax
    rdx = v6488;

    // 0x141d0b70d: add rdx, rax
    rdx = v6484;

    // 0x141d0b710: lea rax, [rdx + rsi]
    rax = v6474;

    // 0x141d0b714: imul rsi, rcx
    rsi = t144;

    // 0x141d0b718: sub rsi, rdx
    rsi = v6518;

    // 0x141d0b723: add rax, rdx
    rax = v6516;

    // 0x141d0b726: sub rsi, rdx
    rsi = v6522;

    // 0x141d0b729: mov r8, rsi
    r8 = v6550;

    // 0x141d0b72c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5386;

    // 0x141d0b730: shl rdx, 0x2a
    rdx = t145;

    // 0x141d0b734: add rdx, qword ptr [rbp - 0x40]
    rdx = t146;

    // 0x141d0b738: mov rcx, r10
    rcx = v6362;

    // 0x141d0b741: shr rdx, cl
    rdx = t147;

    // 0x141d0b748: add r8, rax
    r8 = v6542;

    // 0x141d0b74b: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4610;

    // 0x141d0b752: sub rdx, r14
    rdx = t148;

    // 0x141d0b755: imul rdx, r9
    rdx = v6615;

    // 0x141d0b762: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4558;

    // 0x141d0b766: mov r10d, esi
    r10 = t149;

    // 0x141d0b769: and r10d, edi
    r10 = t150;

    // 0x141d0b772: mov eax, esi
    rax = t151;

    // 0x141d0b774: and eax, r11d
    rax = t152;

    // 0x141d0b777: add eax, eax
    rax = t153;

    // 0x141d0b779: add r11d, esi
    r11 = t154;

    // 0x141d0b77c: and r11d, edi
    r11 = t155;

    // 0x141d0b77f: neg eax
    rax = t156;

    // 0x141d0b781: lea ecx, [rsi + rax]
    rcx = t157;

    // 0x141d0b784: add ecx, 0x36c63a0
    rcx = t158;

    // 0x141d0b78a: and ecx, edi
    rcx = t159;

    // 0x141d0b78c: mov rax, rsi
    rax = v6640;

    // 0x141d0b78f: shr rax, 0x1b
    rax = t160;

    // 0x141d0b793: mov edx, eax
    rdx = t161;

    // 0x141d0b795: and edx, edi
    rdx = t162;

    // 0x141d0b797: mov r9, rsi
    r9 = v6640;

    // 0x141d0b79a: shr r9, 0x1a
    r9 = t163;

    // 0x141d0b79e: and r9d, 0x59c931a
    r9 = t164;

    // 0x141d0b7aa: seta bl
    rbx = t165;

    // 0x141d0b7b0: adc eax, 0x2ce498d
    rax = t166;

    // 0x141d0b7b5: mov r11d, eax
    r11 = t166;

    // 0x141d0b7b8: sub r11d, r9d
    r11 = t167;

    // 0x141d0b7bb: sub r11d, ebx
    r11 = t168;

    // 0x141d0b7be: mov r10d, r11d
    r10 = t168;

    // 0x141d0b7c1: shl r11, 0x1b
    r11 = t169;

    // 0x141d0b7c5: or rcx, r11
    rcx = t170;

    // 0x141d0b7c8: and r10d, edi
    r10 = t171;

    // 0x141d0b7cb: and eax, edi
    rax = t172;

    // 0x141d0b7cd: mov rdi, rsi
    rdi = v6640;

    // 0x141d0b7d0: shr rdi, 0x36
    rdi = t173;

    // 0x141d0b7d4: shr rsi, 0x35
    rsi = t174;

    // 0x141d0b7d8: and esi, 0x3ce
    rsi = t175;

    // 0x141d0b7de: or r9d, ebx
    r9 = t176;

    // 0x141d0b7e1: neg r9d
    r9 = t177;

    // 0x141d0b7ee: sete r11b
    r11 = t178;

    // 0x141d0b7f2: and r11d, ebx
    r11 = t179;

    // 0x141d0b7fa: seta bl
    rbx = t180;

    // 0x141d0b7fd: or ebx, r11d
    rbx = t181;

    // 0x141d0b800: or ebx, esi
    rbx = t182;

    // 0x141d0b804: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x141d0b80b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5207;

    // 0x141d0b813: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5736;

    // 0x141d0b81c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5895;

    // 0x141d0b825: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5918;

    // 0x141d0b82e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6304;

    // 0x141d0b84a: adc di, 0
    rdi = t183;

    // 0x141d0b856: sub edi, ebx
    rdi = t184;

    // 0x141d0b862: and rdx, rcx
    rdx = t185;

    // 0x141d0b865: add edi, 0x1e7
    rdi = t186;

    // 0x141d0b86b: shl rdi, 0x36
    rdi = t187;

    // 0x141d0b86f: or rdx, rdi
    rdx = t188;

    // 0x141d0b880: imul rax, r14
    rax = t189;

    // 0x141d0b884: mov r9, qword ptr [rbp - 0x10]
    r9 = v6623;

    // 0x141d0b888: lea rsi, [r9 + r14]
    rsi = t190;

    // 0x141d0b88c: imul rcx, rdx
    rcx = t191;

    // 0x141d0b890: sub rdx, rsi
    rdx = t192;

    // 0x141d0b893: mov r8, qword ptr [rbp - 0x58]
    r8 = v4472;

    // 0x141d0b89b: sub rcx, rsi
    rcx = t193;

    // 0x141d0b89e: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3324;

    // 0x141d0b8a2: sub rdi, rsi
    rdi = t194;

    // 0x141d0b8a5: add rsi, rdx
    rsi = v7109;

    // 0x141d0b8a8: sub rcx, rdx
    rcx = v7129;

    // 0x141d0b8ab: sub rdi, rdx
    rdi = v7139;

    // 0x141d0b8ae: add rdx, r9
    rdx = v7107;

    // 0x141d0b8b1: sub rax, rdx
    rax = t195;

    // 0x141d0b8b4: mov r10, qword ptr [rbp - 0x18]
    r10 = v4640;

    // 0x141d0b8bc: add rsi, rcx
    rsi = v7147;

    // 0x141d0b8bf: sub rdi, rcx
    rdi = v7163;

    // 0x141d0b8c2: sub rax, rcx
    rax = v7179;

    // 0x141d0b8c5: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5026;

    // 0x141d0b8cd: add rsi, rdi
    rsi = v7193;

    // 0x141d0b8d0: sub rax, rdi
    rax = v7209;

    // 0x141d0b8d3: mov r11, qword ptr [rbp - 0x20]
    r11 = v5205;

    // 0x141d0b8db: add rax, rsi
    rax = v7223;

    // 0x141d0b8f0: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4105;

    // 0x141d0b8fa: add rax, qword ptr [rbp - 0xf8]
    rax = t196;

    // 0x141d0b901: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5097;

    // 0x141d0b908: add rdx, rcx
    rdx = t197;

    // 0x141d0b90f: sub rdx, rax
    rdx = v7286;

    // 0x141d0b91c: add rcx, rdx
    rcx = t198;

    // 0x141d0b929: add rdx, rax
    rdx = v7316;

    // 0x141d0b930: add rdx, rcx
    rdx = v7318;

    // 0x141d0b95e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3879;

    // 0x141d0b965: imul rax, rcx
    rax = v7370;

    // 0x141d0b97a: imul r9, rcx
    r9 = v7380;

    // 0x141d0b990: sub r9, rcx
    r9 = v7388;

    // 0x141d0b9a4: sub r9, rdx
    r9 = v7406;

    // 0x141d0b9b9: sub r9, rdi
    r9 = v7428;

    // 0x141d0b9cd: sub r9, r8
    r9 = v7444;

    // 0x141d0b9de: add rax, rcx
    rax = v7486;

    // 0x141d0b9e1: add rax, rdx
    rax = v7494;

    // 0x141d0b9e4: add rax, rdi
    rax = v7502;

    // 0x141d0b9e7: add rax, r8
    rax = v7510;

    // 0x141d0b9ea: add rax, r9
    rax = v7518;

    // 0x141d0ba05: pop rbp
    rbp = v2057;

    // 0x1404158bd: mov rsp, r12
    rsp = v6950;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6965;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6978;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6991;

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
    r9 = v7004;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6456;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6448;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6605;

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
    rdx = v7245;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401be613: mov rsi, r8
    rsi = v7584;

    // 0x1401be620: shl rdx, 0x2c
    rdx = t199;

    // 0x1401be624: or rdx, rcx
    rdx = t200;

    // 0x1401be627: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x1401be631: mov r10, rdx
    r10 = v7723;

    // 0x1401be634: imul r10, r8
    r10 = t201;

    // 0x1401be638: mov rbx, r10
    rbx = v7734;

    // 0x1401be63b: shr rbx, 0x20
    rbx = t202;

    // 0x1401be63f: mov rcx, r10
    rcx = v7734;

    // 0x1401be642: shr rcx, 0x3c
    rcx = t203;

    // 0x1401be646: shr rbx, cl
    rbx = t204;

    // 0x1401be649: xor rbx, r10
    rbx = t205;

    // 0x1401be64c: imul rbx, r8
    rbx = t206;

    // 0x1401be650: xor rbx, rdx
    rbx = t207;

    // 0x1401be656: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1401be669: imul rcx, rbx
    rcx = t208;

    // 0x1401be677: xor rdi, rdx
    rdi = t209;

    // 0x1401be67a: xor rdi, rcx
    rdi = t210;

    // 0x1401be67d: imul rbx, rax
    rbx = t211;

    // 0x1401be688: sub rax, rbx
    rax = t212;

    // 0x1401be68b: mov rcx, rdi
    rcx = v7809;

    // 0x1401be68e: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t213;
    *(uint8_t*)0x7fff001fee4e = t214;
    *(uint8_t*)0x7fff001fee4d = t215;
    *(uint8_t*)0x7fff001fee4c = t216;
    *(uint8_t*)0x7fff001fee4b = t217;
    *(uint8_t*)0x7fff001fee4a = t218;
    *(uint8_t*)0x7fff001fee49 = t219;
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
    *(uint8_t*)0x7fff001fee77 = t220;
    *(uint8_t*)0x7fff001fee76 = t221;
    *(uint8_t*)0x7fff001fee75 = t222;
    *(uint8_t*)0x7fff001fee74 = t223;
    *(uint8_t*)0x7fff001fee73 = t224;
    *(uint8_t*)0x7fff001fee72 = t225;
    *(uint8_t*)0x7fff001fee71 = t226;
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
    *(uint8_t*)0x7fff001fee97 = t227;
    *(uint8_t*)0x7fff001fee96 = t228;
    *(uint8_t*)0x7fff001fee95 = t229;
    *(uint8_t*)0x7fff001fee94 = t230;
    *(uint8_t*)0x7fff001fee93 = t231;
    *(uint8_t*)0x7fff001fee92 = t232;
    *(uint8_t*)0x7fff001fee91 = t233;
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
    *(uint8_t*)0x7fff001feecf = t234;
    *(uint8_t*)0x7fff001feece = t235;
    *(uint8_t*)0x7fff001feecd = t236;
    *(uint8_t*)0x7fff001feecc = t237;
    *(uint8_t*)0x7fff001feecb = t238;
    *(uint8_t*)0x7fff001feeca = t239;
    *(uint8_t*)0x7fff001feec9 = t240;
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
    *(uint8_t*)0x7fff001fee27 = t241;
    *(uint8_t*)0x7fff001fee26 = t242;
    *(uint8_t*)0x7fff001fee25 = t243;
    *(uint8_t*)0x7fff001fee24 = t244;
    *(uint8_t*)0x7fff001fee23 = t245;
    *(uint8_t*)0x7fff001fee22 = t246;
    *(uint8_t*)0x7fff001fee21 = t247;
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
    *(uint8_t*)0x7fff001fef2f = t248;
    *(uint8_t*)0x7fff001fef2e = t249;
    *(uint8_t*)0x7fff001fef2d = t250;
    *(uint8_t*)0x7fff001fef2c = t251;
    *(uint8_t*)0x7fff001fef2b = t252;
    *(uint8_t*)0x7fff001fef2a = t253;
    *(uint8_t*)0x7fff001fef29 = t254;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t255;
    *(uint8_t*)0x7fff001fef3e = t256;
    *(uint8_t*)0x7fff001fef3d = t257;
    *(uint8_t*)0x7fff001fef3c = t258;
    *(uint8_t*)0x7fff001fef3b = t259;
    *(uint8_t*)0x7fff001fef3a = t260;
    *(uint8_t*)0x7fff001fef39 = t261;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t262;
    *(uint8_t*)0x7fff001fef46 = t263;
    *(uint8_t*)0x7fff001fef45 = t264;
    *(uint8_t*)0x7fff001fef44 = t265;
    *(uint8_t*)0x7fff001fef43 = t266;
    *(uint8_t*)0x7fff001fef42 = t267;
    *(uint8_t*)0x7fff001fef41 = t268;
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
    *(uint8_t*)0x7fff001fef67 = t269;
    *(uint8_t*)0x7fff001fef66 = t270;
    *(uint8_t*)0x7fff001fef65 = t271;
    *(uint8_t*)0x7fff001fef64 = t272;
    *(uint8_t*)0x7fff001fef63 = t273;
    *(uint8_t*)0x7fff001fef62 = t274;
    *(uint8_t*)0x7fff001fef61 = t275;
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
    *(uint8_t*)0x7fff001fef97 = t276;
    *(uint8_t*)0x7fff001fef96 = t277;
    *(uint8_t*)0x7fff001fef95 = t278;
    *(uint8_t*)0x7fff001fef94 = t279;
    *(uint8_t*)0x7fff001fef93 = t280;
    *(uint8_t*)0x7fff001fef92 = t281;
    *(uint8_t*)0x7fff001fef91 = t282;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t283;
    *(uint8_t*)0x7fff001fef9e = t284;
    *(uint8_t*)0x7fff001fef9d = t285;
    *(uint8_t*)0x7fff001fef9c = t286;
    *(uint8_t*)0x7fff001fef9b = t287;
    *(uint8_t*)0x7fff001fef9a = t288;
    *(uint8_t*)0x7fff001fef99 = t289;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t290;
    *(uint8_t*)0x7fff001fefb6 = t291;
    *(uint8_t*)0x7fff001fefb5 = t292;
    *(uint8_t*)0x7fff001fefb4 = t293;
    *(uint8_t*)0x7fff001fefb3 = t294;
    *(uint8_t*)0x7fff001fefb2 = t295;
    *(uint8_t*)0x7fff001fefb1 = t296;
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

    // 0x1404552fd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14001dfc6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14001dfd7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d0ab43: push rbp
    *(uint8_t*)0x7fff001fee37 = t269;
    *(uint8_t*)0x7fff001fee36 = t270;
    *(uint8_t*)0x7fff001fee35 = t271;
    *(uint8_t*)0x7fff001fee34 = t272;
    *(uint8_t*)0x7fff001fee33 = t273;
    *(uint8_t*)0x7fff001fee32 = t274;
    *(uint8_t*)0x7fff001fee31 = t275;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d0ab68: cmp r11, rax
    *(bytes<0>*)<sym> = 0x51ffe15fffe74c5;

    // 0x141d0ab6b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141d0ab7b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x51ffe15fffe74c6;

    // 0x141d0ab8f: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x141d0abca: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xe5ae25c0414b1ae4;

    // 0x141d0abf8: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2910;

    // 0x141d0abff: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2964;

    // 0x141d0ac0d: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x78c37a70cec8bae1;

    // 0x141d0ac10: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141d0ac21: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x78c37a70cec8bae2;

    // 0x141d0aca7: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3132;

    // 0x141d0accd: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3016;

    // 0x141d0acd4: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3190;

    // 0x141d0ad8f: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v3324;

    // 0x141d0adc6: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3477;

    // 0x141d0add7: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3494;

    // 0x141d0ade3: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t297;
    *(uint8_t*)0x7fff001fedd6 = t298;
    *(uint8_t*)0x7fff001fedd5 = t299;
    *(uint8_t*)0x7fff001fedd4 = t300;
    *(uint8_t*)0x7fff001fedd3 = t301;
    *(uint8_t*)0x7fff001fedd2 = t302;
    *(uint8_t*)0x7fff001fedd1 = t303;
    *(uint64_t*)0x7fff001fedd0 = v3515;

    // 0x141d0ae2b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe98ea73183952a7a;

    // 0x141d0ae67: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3673;

    // 0x141d0aeb1: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xf;
    *(uint8_t*)0x7fff001fed86 = 0xde;
    *(uint8_t*)0x7fff001fed85 = 0xa9;
    *(uint8_t*)0x7fff001fed84 = 0x7d;
    *(uint8_t*)0x7fff001fed83 = 0x2e;
    *(uint8_t*)0x7fff001fed82 = 0xc4;
    *(uint8_t*)0x7fff001fed81 = 0xb8;
    *(uint64_t*)0x7fff001fed80 = v3762;

    // 0x141d0aefa: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x99;
    *(uint8_t*)0x7fff001fed7e = 0x8c;
    *(uint8_t*)0x7fff001fed7d = 0xf6;
    *(uint8_t*)0x7fff001fed7c = 0x88;
    *(uint8_t*)0x7fff001fed7b = 0x5b;
    *(uint8_t*)0x7fff001fed7a = 0x2d;
    *(uint8_t*)0x7fff001fed79 = 0xff;
    *(uint64_t*)0x7fff001fed78 = v3842;

    // 0x141d0af05: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x4b;
    *(uint8_t*)0x7fff001fedee = 0xf3;
    *(uint8_t*)0x7fff001feded = 0xb5;
    *(uint8_t*)0x7fff001fedec = 0x7d;
    *(uint8_t*)0x7fff001fedeb = 0x3d;
    *(uint8_t*)0x7fff001fedea = 0xbe;
    *(uint8_t*)0x7fff001fede9 = 0xd3;
    *(uint64_t*)0x7fff001fede8 = v3104;

    // 0x141d0af0e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3879;

    // 0x141d0af39: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3784;

    // 0x141d0af74: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xa0;
    *(uint8_t*)0x7fff001fed96 = 0xce;
    *(uint8_t*)0x7fff001fed95 = 0xb9;
    *(uint8_t*)0x7fff001fed94 = 0x85;
    *(uint8_t*)0x7fff001fed93 = 0x37;
    *(uint8_t*)0x7fff001fed92 = 0xfc;
    *(uint8_t*)0x7fff001fed91 = 0x89;
    *(uint64_t*)0x7fff001fed90 = v4005;

    // 0x141d0afad: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4069;

    // 0x141d0afbf: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x41;
    *(uint8_t*)0x7fff001fed36 = 0x10;
    *(uint8_t*)0x7fff001fed35 = 0xaa;
    *(uint8_t*)0x7fff001fed34 = 0xa4;
    *(uint8_t*)0x7fff001fed33 = 0x58;
    *(uint8_t*)0x7fff001fed32 = 0x1c;
    *(uint8_t*)0x7fff001fed31 = 0x59;
    *(uint64_t*)0x7fff001fed30 = v4105;

    // 0x141d0afcc: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x41;
    *(uint8_t*)0x7fff001fedae = 0x10;
    *(uint8_t*)0x7fff001fedad = 0xaa;
    *(uint8_t*)0x7fff001fedac = 0xa4;
    *(uint8_t*)0x7fff001fedab = 0x58;
    *(uint8_t*)0x7fff001fedaa = 0x1c;
    *(uint8_t*)0x7fff001feda9 = 0x59;
    *(uint64_t*)0x7fff001feda8 = v4120;

    // 0x141d0b0d5: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4428;

    // 0x141d0b0f5: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4472;

    // 0x141d0b130: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t304;
    *(uint8_t*)0x7fff001fedfe = t305;
    *(uint8_t*)0x7fff001fedfd = t306;
    *(uint8_t*)0x7fff001fedfc = t307;
    *(uint8_t*)0x7fff001fedfb = t308;
    *(uint8_t*)0x7fff001fedfa = t309;
    *(uint8_t*)0x7fff001fedf9 = t310;
    *(uint64_t*)0x7fff001fedf8 = v4545;

    // 0x141d0b13c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t311;
    *(uint8_t*)0x7fff001fedc6 = t312;
    *(uint8_t*)0x7fff001fedc5 = t313;
    *(uint8_t*)0x7fff001fedc4 = t314;
    *(uint8_t*)0x7fff001fedc3 = t315;
    *(uint8_t*)0x7fff001fedc2 = t316;
    *(uint8_t*)0x7fff001fedc1 = t317;
    *(uint64_t*)0x7fff001fedc0 = v4558;

    // 0x141d0b148: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t318;
    *(uint8_t*)0x7fff001fede6 = t319;
    *(uint8_t*)0x7fff001fede5 = t320;
    *(uint8_t*)0x7fff001fede4 = t321;
    *(uint8_t*)0x7fff001fede3 = t322;
    *(uint8_t*)0x7fff001fede2 = t323;
    *(uint8_t*)0x7fff001fede1 = t324;
    *(uint64_t*)0x7fff001fede0 = v4571;

    // 0x141d0b154: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t325;
    *(uint8_t*)0x7fff001fed8e = t326;
    *(uint8_t*)0x7fff001fed8d = t327;
    *(uint8_t*)0x7fff001fed8c = t328;
    *(uint8_t*)0x7fff001fed8b = t329;
    *(uint8_t*)0x7fff001fed8a = t330;
    *(uint8_t*)0x7fff001fed89 = t331;
    *(uint64_t*)0x7fff001fed88 = v4584;

    // 0x141d0b163: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t332;
    *(uint8_t*)0x7fff001fed6e = t333;
    *(uint8_t*)0x7fff001fed6d = t334;
    *(uint8_t*)0x7fff001fed6c = t335;
    *(uint8_t*)0x7fff001fed6b = t336;
    *(uint8_t*)0x7fff001fed6a = t337;
    *(uint8_t*)0x7fff001fed69 = t338;
    *(uint64_t*)0x7fff001fed68 = v4597;

    // 0x141d0b172: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t339;
    *(uint8_t*)0x7fff001fed66 = t340;
    *(uint8_t*)0x7fff001fed65 = t341;
    *(uint8_t*)0x7fff001fed64 = t342;
    *(uint8_t*)0x7fff001fed63 = t343;
    *(uint8_t*)0x7fff001fed62 = t344;
    *(uint8_t*)0x7fff001fed61 = t345;
    *(uint64_t*)0x7fff001fed60 = v4610;

    // 0x141d0b185: mov qword ptr [r15 + rcx], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xe6;
    *(uint64_t*)0x7fff001ff008 = v4625;

    // 0x141d0b18b: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4640;

    // 0x141d0b199: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t346;
    *(uint8_t*)0x7fff001fed3e = t347;
    *(uint8_t*)0x7fff001fed3d = t348;
    *(uint8_t*)0x7fff001fed3c = t349;
    *(uint8_t*)0x7fff001fed3b = t350;
    *(uint8_t*)0x7fff001fed3a = t351;
    *(uint8_t*)0x7fff001fed39 = t352;
    *(uint64_t*)0x7fff001fed38 = v4669;

    // 0x141d0b1f6: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x141d0b307: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t353;
    *(uint8_t*)0x7fff001fed5e = t354;
    *(uint8_t*)0x7fff001fed5d = t355;
    *(uint8_t*)0x7fff001fed5c = t356;
    *(uint8_t*)0x7fff001fed5b = t357;
    *(uint8_t*)0x7fff001fed5a = t358;
    *(uint8_t*)0x7fff001fed59 = t359;
    *(uint64_t*)0x7fff001fed58 = v5097;

    // 0x141d0b352: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xe9;
    *(uint8_t*)0x7fff001fee06 = 0xf5;
    *(uint8_t*)0x7fff001fee05 = 0x9f;
    *(uint8_t*)0x7fff001fee04 = 0x7a;
    *(uint8_t*)0x7fff001fee03 = 0x87;
    *(uint8_t*)0x7fff001fee02 = 0xd0;
    *(uint8_t*)0x7fff001fee01 = 0x22;
    *(uint64_t*)0x7fff001fee00 = v5207;

    // 0x141d0b38e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5269;

    // 0x141d0b3b6: and esi, 0x3cbed3
    *(bytes<0>*)<sym> = t360;

    // 0x141d0b3bc: cmp rcx, rax
    *(bytes<0>*)<sym> = t361;

    // 0x141d0b3bf: adc edx, 0
    *(bytes<0>*)<sym> = t362;

    // 0x141d0b3c5: cmp rcx, r9
    *(bytes<0>*)<sym> = t363;

    // 0x141d0b3c8: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t364;
    *(uint8_t*)0x7fff001fedf6 = t365;
    *(uint8_t*)0x7fff001fedf5 = t366;
    *(uint8_t*)0x7fff001fedf4 = t367;
    *(uint8_t*)0x7fff001fedf3 = t368;
    *(uint8_t*)0x7fff001fedf2 = t369;
    *(uint8_t*)0x7fff001fedf1 = t370;
    *(uint64_t*)0x7fff001fedf0 = v5350;

    // 0x141d0b3cc: sbb edx, esi
    *(bytes<0>*)<sym> = t371;

    // 0x141d0b3ce: lea eax, [rdx + 0x1e5f69]
    *(bytes<0>*)<sym> = t372;

    // 0x141d0b3d4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t373;
    *(uint8_t*)0x7fff001fee26 = t374;
    *(uint8_t*)0x7fff001fee25 = t375;
    *(uint8_t*)0x7fff001fee24 = t376;
    *(uint8_t*)0x7fff001fee23 = t377;
    *(uint8_t*)0x7fff001fee22 = t378;
    *(uint8_t*)0x7fff001fee21 = t379;
    *(uint64_t*)0x7fff001fee20 = v5386;

    // 0x141d0b3d8: or eax, 3
    *(bytes<0>*)<sym> = t380;

    // 0x141d0b3db: neg eax
    *(bytes<0>*)<sym> = t381;

    // 0x141d0b3dd: add eax, edx
    *(bytes<0>*)<sym> = t382;

    // 0x141d0b3df: add eax, 0x1e5f6c
    *(bytes<0>*)<sym> = t383;

    // 0x141d0b3f5: mov ecx, edi
    *(bytes<0>*)<sym> = t384;

    // 0x141d0b3f7: and ecx, 0xca60f3af
    *(bytes<0>*)<sym> = t385;

    // 0x141d0b451: and r10d, 0x3ba87cb7
    *(bytes<0>*)<sym> = t386;

    // 0x141d0b458: cmp rdi, r8
    *(bytes<0>*)<sym> = t387;

    // 0x141d0b45b: adc r9d, 0
    *(bytes<0>*)<sym> = t388;

    // 0x141d0b462: cmp rdi, rax
    *(bytes<0>*)<sym> = t389;

    // 0x141d0b465: sbb r9d, r10d
    *(bytes<0>*)<sym> = t390;

    // 0x141d0b468: add r9d, 0x5dd43e5b
    *(bytes<0>*)<sym> = t391;

    // 0x141d0b485: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5026;

    // 0x141d0b499: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5205;

    // 0x141d0b4a4: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t392;
    *(uint8_t*)0x7fff001fedfe = t393;
    *(uint8_t*)0x7fff001fedfd = t394;
    *(uint8_t*)0x7fff001fedfc = t395;
    *(uint8_t*)0x7fff001fedfb = t396;
    *(uint8_t*)0x7fff001fedfa = t397;
    *(uint8_t*)0x7fff001fedf9 = t398;
    *(uint64_t*)0x7fff001fedf8 = v5736;

    // 0x141d0b528: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v5895;

    // 0x141d0b533: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v5918;

    // 0x141d0b5f7: cmp r12, r13
    *(bytes<0>*)<sym> = v5979;

    // 0x141d0b5fe: cmp rcx, r13
    *(bytes<0>*)<sym> = v6125;

    // 0x141d0b61a: cmp r10, rdx
    *(bytes<0>*)<sym> = v6141;

    // 0x141d0b62d: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d0b64c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xfe;
    *(uint8_t*)0x7fff001fede6 = 0x5e;
    *(uint8_t*)0x7fff001fede5 = 0x53;
    *(uint8_t*)0x7fff001fede4 = 0xe2;
    *(uint8_t*)0x7fff001fede3 = 0x26;
    *(uint8_t*)0x7fff001fede2 = 0x8;
    *(uint8_t*)0x7fff001fede1 = 0x3;
    *(uint64_t*)0x7fff001fede0 = v6304;

    // 0x141d0b759: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t399;
    *(uint8_t*)0x7fff001fee26 = t400;
    *(uint8_t*)0x7fff001fee25 = t401;
    *(uint8_t*)0x7fff001fee24 = t402;
    *(uint8_t*)0x7fff001fee23 = t403;
    *(uint8_t*)0x7fff001fee22 = t404;
    *(uint8_t*)0x7fff001fee21 = t405;
    *(uint64_t*)0x7fff001fee20 = v6623;

    // 0x141d0b766: mov r10d, esi
    *(bytes<0>*)<sym> = t406;

    // 0x141d0b769: and r10d, edi
    *(bytes<0>*)<sym> = t407;

    // 0x141d0b772: mov eax, esi
    *(bytes<0>*)<sym> = t406;

    // 0x141d0b774: and eax, r11d
    *(bytes<0>*)<sym> = t408;

    // 0x141d0b777: add eax, eax
    *(bytes<0>*)<sym> = t409;

    // 0x141d0b779: add r11d, esi
    *(bytes<0>*)<sym> = t410;

    // 0x141d0b77c: and r11d, edi
    *(bytes<0>*)<sym> = t411;

    // 0x141d0b77f: neg eax
    *(bytes<0>*)<sym> = t412;

    // 0x141d0b781: lea ecx, [rsi + rax]
    *(bytes<0>*)<sym> = t413;

    // 0x141d0b784: add ecx, 0x36c63a0
    *(bytes<0>*)<sym> = t414;

    // 0x141d0b78a: and ecx, edi
    *(bytes<0>*)<sym> = t415;

    // 0x141d0b793: mov edx, eax
    *(bytes<0>*)<sym> = t416;

    // 0x141d0b795: and edx, edi
    *(bytes<0>*)<sym> = t417;

    // 0x141d0b79e: and r9d, 0x59c931a
    *(bytes<0>*)<sym> = t418;

    // 0x141d0b7a7: cmp ecx, r11d
    *(bytes<0>*)<sym> = t419;

    // 0x141d0b7ad: cmp r11d, r10d
    *(bytes<0>*)<sym> = t420;

    // 0x141d0b7b0: adc eax, 0x2ce498d
    *(bytes<0>*)<sym> = t421;

    // 0x141d0b7b8: sub r11d, r9d
    *(bytes<0>*)<sym> = t422;

    // 0x141d0b7bb: sub r11d, ebx
    *(bytes<0>*)<sym> = t423;

    // 0x141d0b7c8: and r10d, edi
    *(bytes<0>*)<sym> = t424;

    // 0x141d0b7cb: and eax, edi
    *(bytes<0>*)<sym> = t425;

    // 0x141d0b7d8: and esi, 0x3ce
    *(bytes<0>*)<sym> = t426;

    // 0x141d0b7de: or r9d, ebx
    *(bytes<0>*)<sym> = t427;

    // 0x141d0b7e1: neg r9d
    *(bytes<0>*)<sym> = t428;

    // 0x141d0b7e7: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = t429;

    // 0x141d0b7f2: and r11d, ebx
    *(bytes<0>*)<sym> = t430;

    // 0x141d0b7f7: cmp r10d, eax
    *(bytes<0>*)<sym> = t431;

    // 0x141d0b7fd: or ebx, r11d
    *(bytes<0>*)<sym> = t432;

    // 0x141d0b800: or ebx, esi
    *(bytes<0>*)<sym> = t433;

    // 0x141d0b802: cmp eax, edx
    *(bytes<0>*)<sym> = t434;

    // 0x141d0b80f: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0xe9;
    *(uint8_t*)0x7fff001fee46 = 0xf5;
    *(uint8_t*)0x7fff001fee45 = 0x9f;
    *(uint8_t*)0x7fff001fee44 = 0x7a;
    *(uint8_t*)0x7fff001fee43 = 0x87;
    *(uint8_t*)0x7fff001fee42 = 0xd0;
    *(uint8_t*)0x7fff001fee41 = 0x22;
    *(uint64_t*)0x7fff001fee40 = v6952;

    // 0x141d0b817: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t435;
    *(uint8_t*)0x7fff001fee4e = t436;
    *(uint8_t*)0x7fff001fee4d = t437;
    *(uint8_t*)0x7fff001fee4c = t438;
    *(uint8_t*)0x7fff001fee4b = t439;
    *(uint8_t*)0x7fff001fee4a = t440;
    *(uint8_t*)0x7fff001fee49 = t441;
    *(uint64_t*)0x7fff001fee48 = v6965;

    // 0x141d0b820: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v6978;

    // 0x141d0b829: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xf0;
    *(uint64_t*)0x7fff001fee88 = v6991;

    // 0x141d0b832: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0xfe;
    *(uint8_t*)0x7fff001fef2e = 0x5e;
    *(uint8_t*)0x7fff001fef2d = 0x53;
    *(uint8_t*)0x7fff001fef2c = 0xe2;
    *(uint8_t*)0x7fff001fef2b = 0x26;
    *(uint8_t*)0x7fff001fef2a = 0x8;
    *(uint8_t*)0x7fff001fef29 = 0x3;
    *(uint64_t*)0x7fff001fef28 = v7004;

    // 0x141d0b83a: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6456;

    // 0x141d0b842: mov qword ptr [r12 + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t442;
    *(uint8_t*)0x7fff001fef46 = t443;
    *(uint8_t*)0x7fff001fef45 = t444;
    *(uint8_t*)0x7fff001fef44 = t445;
    *(uint8_t*)0x7fff001fef43 = t446;
    *(uint8_t*)0x7fff001fef42 = t447;
    *(uint8_t*)0x7fff001fef41 = t448;
    *(uint64_t*)0x7fff001fef40 = v6448;

    // 0x141d0b84e: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t449;
    *(uint8_t*)0x7fff001fef66 = t450;
    *(uint8_t*)0x7fff001fef65 = t451;
    *(uint8_t*)0x7fff001fef64 = t452;
    *(uint8_t*)0x7fff001fef63 = t453;
    *(uint8_t*)0x7fff001fef62 = t454;
    *(uint8_t*)0x7fff001fef61 = t455;
    *(uint64_t*)0x7fff001fef60 = v6605;

    // 0x141d0b856: sub edi, ebx
    *(bytes<0>*)<sym> = t456;

    // 0x141d0b865: add edi, 0x1e7
    *(bytes<0>*)<sym> = t457;

    // 0x141d0b8de: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t458;
    *(uint8_t*)0x7fff001fefb6 = t459;
    *(uint8_t*)0x7fff001fefb5 = t460;
    *(uint8_t*)0x7fff001fefb4 = t461;
    *(uint8_t*)0x7fff001fefb3 = t462;
    *(uint8_t*)0x7fff001fefb2 = t463;
    *(uint8_t*)0x7fff001fefb1 = t464;
    *(uint64_t*)0x7fff001fefb0 = v7245;

    // 0x141d0b933: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7330;

    // 0x141d0b94c: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7351;

    // 0x1404158c0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x58;
    *(uint64_t*)0x7fff001fee38 = 0x1404158c5;

    // 0x1404158cd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x58;
    *(uint64_t*)0x7fff001feff8 = 0x1404158d1;

    // 0x1401be60a: push r14
    *(uint8_t*)0x7fff001feff7 = t465;
    *(uint8_t*)0x7fff001feff6 = t466;
    *(uint8_t*)0x7fff001feff5 = t467;
    *(uint8_t*)0x7fff001feff4 = t468;
    *(uint8_t*)0x7fff001feff3 = t469;
    *(uint8_t*)0x7fff001feff2 = t470;
    *(uint8_t*)0x7fff001feff1 = t471;
    *(uint64_t*)0x7fff001feff0 = v7590;

    // 0x1401be60c: push rsi
    *(uint8_t*)0x7fff001fefef = t472;
    *(uint8_t*)0x7fff001fefee = t473;
    *(uint8_t*)0x7fff001fefed = t474;
    *(uint8_t*)0x7fff001fefec = t475;
    *(uint8_t*)0x7fff001fefeb = t476;
    *(uint8_t*)0x7fff001fefea = t477;
    *(uint8_t*)0x7fff001fefe9 = t478;
    *(uint64_t*)0x7fff001fefe8 = v7598;

    // 0x1401be60d: push rdi
    *(uint8_t*)0x7fff001fefe7 = t479;
    *(uint8_t*)0x7fff001fefe6 = t480;
    *(uint8_t*)0x7fff001fefe5 = t481;
    *(uint8_t*)0x7fff001fefe4 = t482;
    *(uint8_t*)0x7fff001fefe3 = t483;
    *(uint8_t*)0x7fff001fefe2 = t484;
    *(uint8_t*)0x7fff001fefe1 = t485;
    *(uint64_t*)0x7fff001fefe0 = v7630;

    // 0x1401be60e: push rbx
    *(uint8_t*)0x7fff001fefdf = t486;
    *(uint8_t*)0x7fff001fefde = t487;
    *(uint8_t*)0x7fff001fefdd = t488;
    *(uint8_t*)0x7fff001fefdc = t489;
    *(uint8_t*)0x7fff001fefdb = t490;
    *(uint8_t*)0x7fff001fefda = t491;
    *(uint8_t*)0x7fff001fefd9 = t492;
    *(uint64_t*)0x7fff001fefd8 = v7628;

    // 0x1401be653: mov qword ptr [rsi], r9
    *(uint8_t*)0x7fff001ff03f = 0xfe;
    *(uint8_t*)0x7fff001ff03e = 0x5e;
    *(uint8_t*)0x7fff001ff03d = 0x53;
    *(uint8_t*)0x7fff001ff03c = 0xe2;
    *(uint8_t*)0x7fff001ff03b = 0x26;
    *(uint8_t*)0x7fff001ff03a = 0x8;
    *(uint8_t*)0x7fff001ff039 = 0x3;
    *(uint64_t*)0x7fff001ff038 = v7608;

    // 0x1401be68e: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xe6;
    *(uint64_t*)0x7fff001fefa8 = 0x1401be690;

    // 0x2befd7f430363f38: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t493;
    *(uint8_t*)0x2befd7f430363f38 = t493;

    // 0x2befd7f430363f3a: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t494;
    *(uint8_t*)0x2befd7f430363f38 = t494;

    // 0x2befd7f430363f3c: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t495;
    *(uint8_t*)0x2befd7f430363f38 = t495;

    // 0x2befd7f430363f3e: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t496;
    *(uint8_t*)0x2befd7f430363f38 = t496;

    // 0x2befd7f430363f40: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t497;
    *(uint8_t*)0x2befd7f430363f38 = t497;

    // 0x2befd7f430363f42: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t498;
    *(uint8_t*)0x2befd7f430363f38 = t498;

    // 0x2befd7f430363f44: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t499;
    *(uint8_t*)0x2befd7f430363f38 = t499;

    // 0x2befd7f430363f46: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t500;
    *(uint8_t*)0x2befd7f430363f38 = t500;

    // 0x2befd7f430363f48: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t501;
    *(uint8_t*)0x2befd7f430363f38 = t501;

    // 0x2befd7f430363f4a: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t502;
    *(uint8_t*)0x2befd7f430363f38 = t502;

    // 0x2befd7f430363f4c: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t503;
    *(uint8_t*)0x2befd7f430363f38 = t503;

    // 0x2befd7f430363f4e: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t504;
    *(uint8_t*)0x2befd7f430363f38 = t504;

    // 0x2befd7f430363f50: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t505;
    *(uint8_t*)0x2befd7f430363f38 = t505;

    // 0x2befd7f430363f52: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t506;
    *(uint8_t*)0x2befd7f430363f38 = t506;

    // 0x2befd7f430363f54: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t507;
    *(uint8_t*)0x2befd7f430363f38 = t507;

    // 0x2befd7f430363f56: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t508;
    *(uint8_t*)0x2befd7f430363f38 = t508;

    // 0x2befd7f430363f58: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t509;
    *(uint8_t*)0x2befd7f430363f38 = t509;

    // 0x2befd7f430363f5a: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t510;
    *(uint8_t*)0x2befd7f430363f38 = t510;

    // 0x2befd7f430363f5c: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t511;
    *(uint8_t*)0x2befd7f430363f38 = t511;

    // 0x2befd7f430363f5e: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t512;
    *(uint8_t*)0x2befd7f430363f38 = t512;

    // 0x2befd7f430363f60: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t513;
    *(uint8_t*)0x2befd7f430363f38 = t513;

    // 0x2befd7f430363f62: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t514;
    *(uint8_t*)0x2befd7f430363f38 = t514;

    // 0x2befd7f430363f64: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t515;
    *(uint8_t*)0x2befd7f430363f38 = t515;

    // 0x2befd7f430363f66: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t516;
    *(uint8_t*)0x2befd7f430363f38 = t516;

    // 0x2befd7f430363f68: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t517;
    *(uint8_t*)0x2befd7f430363f38 = t517;

    // 0x2befd7f430363f6a: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t518;
    *(uint8_t*)0x2befd7f430363f38 = t518;

    // 0x2befd7f430363f6c: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t519;
    *(uint8_t*)0x2befd7f430363f38 = t519;

    // 0x2befd7f430363f6e: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t520;
    *(uint8_t*)0x2befd7f430363f38 = t520;

    // 0x2befd7f430363f70: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t521;
    *(uint8_t*)0x2befd7f430363f38 = t521;

    // 0x2befd7f430363f72: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t522;
    *(uint8_t*)0x2befd7f430363f38 = t522;

    // 0x2befd7f430363f74: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t523;
    *(uint8_t*)0x2befd7f430363f38 = t523;

    // 0x2befd7f430363f76: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t524;
    *(uint8_t*)0x2befd7f430363f38 = t524;

    // 0x2befd7f430363f78: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t525;
    *(uint8_t*)0x2befd7f430363f38 = t525;

    // 0x2befd7f430363f7a: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t526;
    *(uint8_t*)0x2befd7f430363f38 = t526;

    // 0x2befd7f430363f7c: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t527;
    *(uint8_t*)0x2befd7f430363f38 = t527;

    // 0x2befd7f430363f7e: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t528;
    *(uint8_t*)0x2befd7f430363f38 = t528;

    // 0x2befd7f430363f80: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t529;
    *(uint8_t*)0x2befd7f430363f38 = t529;

    // 0x2befd7f430363f82: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t530;
    *(uint8_t*)0x2befd7f430363f38 = t530;

    // 0x2befd7f430363f84: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t531;
    *(uint8_t*)0x2befd7f430363f38 = t531;

    // 0x2befd7f430363f86: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t532;
    *(uint8_t*)0x2befd7f430363f38 = t532;

    // 0x2befd7f430363f88: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t533;
    *(uint8_t*)0x2befd7f430363f38 = t533;

    // 0x2befd7f430363f8a: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t534;
    *(uint8_t*)0x2befd7f430363f38 = t534;

    // 0x2befd7f430363f8c: add byte ptr [rax], al
    *(uint8_t*)0x2befd7f430363f38 = t535;
    *(uint8_t*)0x2befd7f430363f38 = t535;
```
