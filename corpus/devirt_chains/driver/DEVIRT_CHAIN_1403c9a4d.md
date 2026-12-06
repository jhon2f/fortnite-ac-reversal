# Devirtualized pseudocode — chain driver_1403c9a4d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c9a4d` |
| seed | `0xd4baec148a8a352f` |
| insns_emulated | `3548` |
| expected_insns | `1017` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc232019a3b853127` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 991 |
| raw mem_writes | 6038 |
| stmts after lifting | 2229 |
| constant-only writes before fold | 1060 |
| constant-only writes after fold  | 1060 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 529 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0xf1b073622115a552
   rcx = 0x5832e8ea22acb755
   rdx = 0xc232019a3b851e13
   r12 = 0x92c5f60aee5bd26c
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xc232019a3b853129
```

## CSE common sub-expressions

```
    t1 = (v3914 ^ v3912)
    t2 = (v3918 * v3912)
    t3 = (v3929 >> 0x3c)
    t4 = (v3938 >> 0x20)
    t5 = (v3940 >> (zext<64>(extract<7:0>(v3931)) & 0x3f))
    t6 = (v3947 ^ v3925)
    t7 = (v3972 * v3912)
    t8 = (v3985 ^ v3983)
    t9 = (v3987 * v3983)
   t10 = (v3998 >> 0x3c)
   t11 = (v4007 >> 0x20)
   t12 = (v4009 >> (zext<64>(extract<7:0>(v4000)) & 0x3f))
   t13 = (v4016 ^ v3994)
   t14 = (v4023 * v3983)
   t15 = (v4030 ^ v3979)
   t16 = (v4043 ^ v4041)
   t17 = (v4045 * v4041)
   t18 = (v4056 >> 0x3c)
   t19 = (v4065 >> 0x20)
   t20 = (v4067 >> (zext<64>(extract<7:0>(v4058)) & 0x3f))
   t21 = (v4081 ^ v4034)
   t22 = (v4074 ^ v4052)
   t23 = (v4103 * v4041)
   t24 = (v4110 ^ v3979)
   t25 = (v4123 ^ v4121)
   t26 = (v4138 * v4121)
   t27 = (v4149 >> 0x3c)
   t28 = (v4158 >> 0x20)
   t29 = (v4160 >> (zext<64>(extract<7:0>(v4151)) & 0x3f))
   t30 = (v4174 ^ v4114)
   t31 = (v4167 ^ v4145)
   t32 = (v4196 * v4121)
   t33 = (v4203 ^ v3979)
   t34 = (v4214 ^ v4207)
   t35 = (v4298 | v4090)
   t36 = (v4300 | v4223)
   t37 = concat(0x0, ((v4319 == 1) ? 0x1 : 0x0))
   t38 = (v4327 ^ v4325)
   t39 = (v4329 * v4325)
   t40 = (v4340 >> 0x3c)
   t41 = (v4349 >> 0x20)
   t42 = (v4351 >> (zext<64>(extract<7:0>(v4342)) & 0x3f))
   t43 = zext<?>(v4365)
   t44 = (v4358 ^ v4336)
   t45 = (v4384 * v4325)
   t46 = (v4391 ^ v3979)
   t47 = (v4421 - v4413)
   t48 = (v4431 + v4423)
   t49 = (v4433 * v4366)
   t50 = (v4449 ^ v4447)
   t51 = (v4451 * v4447)
   t52 = (v4462 >> 0x3c)
   t53 = (v4471 >> 0x20)
   t54 = (v4473 >> (zext<64>(extract<7:0>(v4464)) & 0x3f))
   t55 = (v4441 + v4413)
   t56 = (v4480 ^ v4458)
   t57 = (v4495 * v4447)
   t58 = (v4508 ^ v4506)
   t59 = (v4510 * v4506)
   t60 = (v4521 >> 0x3c)
   t61 = (v4530 >> 0x20)
   t62 = (v4532 >> (zext<64>(extract<7:0>(v4523)) & 0x3f))
   t63 = (v4539 ^ v4517)
   t64 = (v4546 * v4506)
   t65 = (v4502 ^ v4553)
   t66 = (v4564 ^ v4557)
   t67 = (v4575 ^ v4573)
   t68 = (v4577 * v4573)
   t69 = (v4588 >> 0x3c)
   t70 = (v4597 >> 0x20)
   t71 = (v4599 >> (zext<64>(extract<7:0>(v4590)) & 0x3f))
   t72 = (v4606 ^ v4584)
   t73 = (v4613 * v4573)
   t74 = (v4620 ^ v4553)
   t75 = (v4633 ^ v4631)
   t76 = (v4635 * v4631)
   t77 = (v4646 >> 0x3c)
   t78 = (v4655 >> 0x20)
   t79 = (v4657 >> (zext<64>(extract<7:0>(v4648)) & 0x3f))
   t80 = (v4671 ^ v4624)
   t81 = (v4673 | v4566)
   t82 = (v4664 ^ v4642)
   t83 = (v4687 * v4631)
   t84 = (v4694 ^ v4553)
   t85 = (v4705 ^ v4698)
   t86 = (v4727 - v4487)
   t87 = (v4707 | v4680)
   t88 = concat(0x0, ((v4766 == 1) ? 0x1 : 0x0))
   t89 = (v4772 ^ v4770)
   t90 = (v4774 * v4770)
   t91 = (v4785 >> 0x3c)
   t92 = (v4794 >> 0x20)
   t93 = (v4796 >> (zext<64>(extract<7:0>(v4787)) & 0x3f))
   t94 = zext<?>(v4810)
   t95 = (v4803 ^ v4781)
   t96 = (v4818 * v4770)
   t97 = (v4825 ^ v4553)
   t98 = (v4829 - v4487)
   t99 = (v4836 - v4750)
  t100 = (v4854 ^ v4852)
  t101 = (v4856 * v4852)
  t102 = (v4867 >> 0x3c)
  t103 = (v4876 >> 0x20)
  t104 = (v4878 >> (zext<64>(extract<7:0>(v4869)) & 0x3f))
  t105 = (v4892 + v4844)
  t106 = (v4885 ^ v4863)
  t107 = (v4902 * v4852)
  t108 = (v4915 ^ v4913)
  t109 = (v4917 * v4913)
  t110 = (v4928 >> 0x3c)
  t111 = (v4937 >> 0x20)
  t112 = (v4939 >> (zext<64>(extract<7:0>(v4930)) & 0x3f))
  t113 = (v4946 ^ v4924)
  t114 = (v4953 * v4913)
  t115 = (v4909 ^ v4960)
  t116 = (v4971 ^ v4964)
  t117 = (v4982 ^ v4980)
  t118 = (v4984 * v4980)
  t119 = (v4995 >> 0x3c)
  t120 = (v5004 >> 0x20)
  t121 = (v5006 >> (zext<64>(extract<7:0>(v4997)) & 0x3f))
  t122 = (v5013 ^ v4991)
  t123 = (v5020 * v4980)
  t124 = (v5027 ^ v4960)
  t125 = (v5040 ^ v5038)
  t126 = (v5042 * v5038)
  t127 = (v5053 >> 0x3c)
  t128 = (v5062 >> 0x20)
  t129 = (v5064 >> (zext<64>(extract<7:0>(v5055)) & 0x3f))
  t130 = (v5078 ^ v5031)
  t131 = (v5080 | v4973)
  t132 = (v5071 ^ v5049)
  t133 = (v5094 * v5038)
  t134 = (v5101 ^ v4960)
  t135 = (v5112 ^ v5105)
  t136 = (v4894 * v4811)
  t137 = (v4750 + v5121)
  t138 = (v5147 + v4487)
  t139 = (v5157 - v5149)
  t140 = (v5114 | v5087)
  t141 = concat(0x0, ((v5189 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v5195)
  t143 = (v5207 ^ v5205)
  t144 = (v5209 * v5205)
  t145 = (v5220 >> 0x3c)
  t146 = (v5229 >> 0x20)
  t147 = (v5231 >> (zext<64>(extract<7:0>(v5222)) & 0x3f))
  t148 = (v5238 ^ v5216)
  t149 = (v5245 * v5205)
  t150 = (v5252 ^ v4960)
  t151 = (v5256 - v4487)
  t152 = (v5263 - v4750)
  t153 = (v5271 - v5121)
  t154 = (v5279 - v5180)
  t155 = (v5295 + v5287)
  t156 = (v5149 + v5307)
  t157 = (v5320 + v5180)
  t158 = (v5336 + v5328)
  t159 = (v5297 * v5203)
  t160 = (v5338 + v5346)
  t161 = (v5382 - v5388)
  t162 = (v5390 + v5398)
  t163 = (v5464 | v4266)
  t164 = (v5456 * v5466)
  t165 = (v5516 - v5484)
  t166 = (v5532 + v5524)
  t167 = (v5542 - v5386)
  t168 = (v5544 - v5436)
  t169 = (v5563 - v5484)
  t170 = (v4811 | v4737)
  t171 = (v5534 * v5587)
  t172 = (v5571 - v5594)
  t173 = (v5400 - v5579)
  t174 = (v5619 - v5594)
  t175 = (v5617 + v5637)
  t176 = (v5656 + v5594)
  t177 = (v5609 + v5672)
  t178 = (v5627 - v5684)
  t179 = (v5664 + v5684)
  t180 = (v5688 * v5350)
  t181 = (v5696 + v5715)
  t182 = (v5753 & v5738)
  t183 = (v5755 + v5755)
  t184 = (v4445 + v5738)
  t185 = (v5770 - v5762)
  t186 = (v5782 - v5784)
  t187 = (v5772 & v5800)
  t188 = (v5809 >> 0x22)
  t189 = (v5740 >> 0x21)
  t190 = zext<?>(v5825)
  t191 = (v5774 & v5800)
  t192 = concat(0x0, (((~(v5849) & ~(v5853)) == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v5857)
  t194 = zext<?>(v5873)
  t195 = zext<?>(v5882)
  t196 = zext<?>(v5891)
  t197 = (v5892 << 0x22)
  t198 = (v5900 | v5833)
  t199 = (v5925 - v5784)
  t200 = (v5946 * v5466)
  t201 = (v5962 + v5970)
  t202 = (v5954 - v5970)
  t203 = (v5350 | v5682)
  t204 = (v6008 | v5587)
  t205 = (v5982 * v6010)
  t206 = (v6028 + v5974)
  t207 = (v6085 & v6081)
  t208 = (v6083 >> 0x1b)
  t209 = (v6105 & v6081)
  t210 = (v6304 ^ v6291)
  t211 = (v6324 - v6306)
  t212 = concat(extract<63:8>(v6291), 0x0)
  t213 = concat(extract<63:8>(v6291), 0xaa)
  t214 = (v6326 * v6352)
  t215 = (v6359 + v6306)
  t216 = (v6403 >> 0x36)
  t217 = (v6656 - v6649)
  t218 = (v6703 * v5466)
  t219 = (v6721 + v6729)
  t220 = (v6713 - v6729)
  t221 = (v6741 * v6010)
  t222 = (v6749 + v6733)
  t223 = (v6778 * v6352)
  t224 = (v7193 * v7211)
  t225 = (v7195 - v7213)
  t226 = (v7217 * v5587)
  t227 = (v7203 - v7213)
  t228 = (v7229 - v7225)
  t229 = (v7237 * v5990)
  t230 = (v7213 + v7177)
  t231 = (v7249 + v7225)
  t232 = (v7265 + v7257)
  t233 = (v7267 + v7245)
  t234 = (v7285 - v7283)
  t235 = (v7295 + v7287)
  t236 = (v7305 | v4083)
  t237 = (v7307 | v4176)
  t238 = concat(extract<63:8>(v7275), ((v7330 == 0) ? 0x1 : 0x0))
  t239 = concat(extract<63:8>(v7275), (((v7330 == 0) ? 0x1 : 0x0) & 0xaa))
  t240 = zext<?>(v7456)
  t241 = (v7457 | v7459)
  t242 = (v7297 * v7461)
  t243 = (v7433 + v7468)
  t244 = (v7493 - v7495)
  t245 = (v7497 * v7461)
  t246 = (v7505 + v7495)
  t247 = (v7530 - v7528)
  t248 = (v7540 - v7528)
  t249 = (v7532 + v7550)
  t250 = (v7562 - v6649)
  t251 = (v7596 + v7604)
  t252 = (v7606 * v7211)
  t253 = (v7618 - v7614)
  t254 = (v7626 * v7459)
  t255 = (v7638 + v7614)
  t256 = (v7646 + v7634)
  t257 = (v7693 - v7673)
  t258 = (v7703 * v5587)
  t259 = (v7715 - v7673)
  t260 = (v7725 + v7711)
  t261 = (v7727 - v7711)
  t262 = (v7743 - v7711)
  t263 = (v7751 + v7777)
  t264 = (v7767 - v7777)
  t265 = (v7789 * v7797)
  t266 = (v7799 + v7781)
  t267 = (v7824 + v4395)
  t268 = (v7875 * v4366)
  t269 = (v7865 - v7883)
  t270 = (v7895 + v7887)
  t271 = (v7887 - v7905)
  t272 = (v7917 + v7909)
  t273 = (v7919 * v4811)
  t274 = (v7909 - v7927)
  t275 = (v7939 + v7931)
  t276 = (v7931 - v7949)
  t277 = (v7961 + v7953)
  t278 = (v7963 * v7797)
  t279 = (v7983 + v7883)
  t280 = (v7991 + v7905)
  t281 = (v7999 + v7927)
  t282 = (v8007 + v7949)
  t283 = (v8015 + v7971)
  t284 = (v8031 + v8023)
  t285 = (v8033 + v5352)
  t286 = (v8189 * v8187)
  t287 = (v8195 >> 0x20)
  t288 = (v8204 >> 0x3c)
  t289 = (v8197 >> (zext<64>(extract<7:0>(v8206)) & 0x3f))
  t290 = (v8213 ^ v8191)
  t291 = (v8220 * v8187)
  t292 = (v8227 ^ v8131)
  t293 = concat(extract<63:8>(v8125), 0x0)
  t294 = (v8242 * v8231)
  t295 = (v8248 ^ v8131)
  t296 = (v8250 ^ v8244)
  t297 = (v8264 * v8231)
  t298 = (v8270 - v8266)
  t299 = extract<63:56>(v2048)
  t300 = extract<55:48>(v2048)
  t301 = extract<47:40>(v2048)
  t302 = extract<39:32>(v2048)
  t303 = extract<31:24>(v2048)
  t304 = extract<23:16>(v2048)
  t305 = extract<15:8>(v2048)
  t306 = extract<63:56>(v2050)
  t307 = extract<55:48>(v2050)
  t308 = extract<47:40>(v2050)
  t309 = extract<39:32>(v2050)
  t310 = extract<31:24>(v2050)
  t311 = extract<23:16>(v2050)
  t312 = extract<15:8>(v2050)
  t313 = extract<63:56>(v2054)
  t314 = extract<55:48>(v2054)
  t315 = extract<47:40>(v2054)
  t316 = extract<39:32>(v2054)
  t317 = extract<31:24>(v2054)
  t318 = extract<23:16>(v2054)
  t319 = extract<15:8>(v2054)
  t320 = extract<63:56>(v2058)
  t321 = extract<55:48>(v2058)
  t322 = extract<47:40>(v2058)
  t323 = extract<39:32>(v2058)
  t324 = extract<31:24>(v2058)
  t325 = extract<23:16>(v2058)
  t326 = extract<15:8>(v2058)
  t327 = extract<63:56>(v2056)
  t328 = extract<55:48>(v2056)
  t329 = extract<47:40>(v2056)
  t330 = extract<39:32>(v2056)
  t331 = extract<31:24>(v2056)
  t332 = extract<23:16>(v2056)
  t333 = extract<15:8>(v2056)
  t334 = extract<63:56>(v2051)
  t335 = extract<55:48>(v2051)
  t336 = extract<47:40>(v2051)
  t337 = extract<39:32>(v2051)
  t338 = extract<31:24>(v2051)
  t339 = extract<23:16>(v2051)
  t340 = extract<15:8>(v2051)
  t341 = extract<63:56>(v2053)
  t342 = extract<55:48>(v2053)
  t343 = extract<47:40>(v2053)
  t344 = extract<39:32>(v2053)
  t345 = extract<31:24>(v2053)
  t346 = extract<23:16>(v2053)
  t347 = extract<15:8>(v2053)
  t348 = extract<63:56>(v2055)
  t349 = extract<55:48>(v2055)
  t350 = extract<47:40>(v2055)
  t351 = extract<39:32>(v2055)
  t352 = extract<31:24>(v2055)
  t353 = extract<23:16>(v2055)
  t354 = extract<15:8>(v2055)
  t355 = extract<63:56>(v2057)
  t356 = extract<55:48>(v2057)
  t357 = extract<47:40>(v2057)
  t358 = extract<39:32>(v2057)
  t359 = extract<31:24>(v2057)
  t360 = extract<23:16>(v2057)
  t361 = extract<15:8>(v2057)
  t362 = extract<63:56>(v2403)
  t363 = extract<55:48>(v2403)
  t364 = extract<47:40>(v2403)
  t365 = extract<39:32>(v2403)
  t366 = extract<31:24>(v2403)
  t367 = extract<23:16>(v2403)
  t368 = extract<15:8>(v2403)
  t369 = extract<63:56>(v2059)
  t370 = extract<55:48>(v2059)
  t371 = extract<47:40>(v2059)
  t372 = extract<39:32>(v2059)
  t373 = extract<31:24>(v2059)
  t374 = extract<23:16>(v2059)
  t375 = extract<15:8>(v2059)
  t376 = extract<63:56>(v2049)
  t377 = extract<55:48>(v2049)
  t378 = extract<47:40>(v2049)
  t379 = extract<39:32>(v2049)
  t380 = extract<31:24>(v2049)
  t381 = extract<23:16>(v2049)
  t382 = extract<15:8>(v2049)
  t383 = extract<63:56>(v4083)
  t384 = extract<55:48>(v4083)
  t385 = extract<47:40>(v4083)
  t386 = extract<39:32>(v4083)
  t387 = extract<31:24>(v4083)
  t388 = extract<23:16>(v4083)
  t389 = extract<15:8>(v4083)
  t390 = extract<63:56>(v3916)
  t391 = extract<55:48>(v3916)
  t392 = extract<47:40>(v3916)
  t393 = extract<39:32>(v3916)
  t394 = extract<31:24>(v3916)
  t395 = extract<23:16>(v3916)
  t396 = extract<15:8>(v3916)
  t397 = extract<63:56>(v4176)
  t398 = extract<55:48>(v4176)
  t399 = extract<47:40>(v4176)
  t400 = extract<39:32>(v4176)
  t401 = extract<31:24>(v4176)
  t402 = extract<23:16>(v4176)
  t403 = extract<15:8>(v4176)
  t404 = extract<63:56>(v4216)
  t405 = extract<55:48>(v4216)
  t406 = extract<47:40>(v4216)
  t407 = extract<39:32>(v4216)
  t408 = extract<31:24>(v4216)
  t409 = extract<23:16>(v4216)
  t410 = extract<15:8>(v4216)
  t411 = (extract<31:0>(v4323) & 0x1)
  t412 = extract<63:56>(v4366)
  t413 = extract<55:48>(v4366)
  t414 = extract<47:40>(v4366)
  t415 = extract<39:32>(v4366)
  t416 = extract<31:24>(v4365)
  t417 = extract<23:16>(v4365)
  t418 = extract<15:8>(v4365)
  t419 = extract<63:56>(v4395)
  t420 = extract<55:48>(v4395)
  t421 = extract<47:40>(v4395)
  t422 = extract<39:32>(v4395)
  t423 = extract<31:24>(v4395)
  t424 = extract<23:16>(v4395)
  t425 = extract<15:8>(v4395)
  t426 = (extract<31:0>(v4768) & 0x1)
  t427 = extract<63:56>(v4811)
  t428 = extract<55:48>(v4811)
  t429 = extract<47:40>(v4811)
  t430 = extract<39:32>(v4811)
  t431 = extract<31:24>(v4810)
  t432 = extract<23:16>(v4810)
  t433 = extract<15:8>(v4810)
  t434 = (extract<31:0>(v5193) & 0x1)
  t435 = extract<63:56>(v5352)
  t436 = extract<55:48>(v5352)
  t437 = extract<47:40>(v5352)
  t438 = extract<39:32>(v5352)
  t439 = extract<31:24>(v5352)
  t440 = extract<23:16>(v5352)
  t441 = extract<15:8>(v5352)
  t442 = extract<63:56>(v5466)
  t443 = extract<55:48>(v5466)
  t444 = extract<47:40>(v5466)
  t445 = extract<39:32>(v5466)
  t446 = extract<31:24>(v5466)
  t447 = extract<23:16>(v5466)
  t448 = extract<15:8>(v5466)
  t449 = extract<63:56>(v5544)
  t450 = extract<55:48>(v5544)
  t451 = extract<47:40>(v5544)
  t452 = extract<39:32>(v5544)
  t453 = extract<31:24>(v5544)
  t454 = extract<23:16>(v5544)
  t455 = extract<15:8>(v5544)
  t456 = extract<63:56>(v5587)
  t457 = extract<55:48>(v5587)
  t458 = extract<47:40>(v5587)
  t459 = extract<39:32>(v5587)
  t460 = extract<31:24>(v5587)
  t461 = extract<23:16>(v5587)
  t462 = extract<15:8>(v5587)
  t463 = extract<63:56>(v5350)
  t464 = extract<55:48>(v5350)
  t465 = extract<47:40>(v5350)
  t466 = extract<39:32>(v5350)
  t467 = extract<31:24>(v5195)
  t468 = extract<23:16>(v5195)
  t469 = extract<15:8>(v5195)
  t470 = extract<63:56>(v5719)
  t471 = extract<55:48>(v5719)
  t472 = extract<47:40>(v5719)
  t473 = extract<39:32>(v5719)
  t474 = extract<31:24>(v5719)
  t475 = extract<23:16>(v5719)
  t476 = extract<15:8>(v5719)
  t477 = extract<63:56>(v4445)
  t478 = extract<55:48>(v4445)
  t479 = extract<47:40>(v4445)
  t480 = extract<39:32>(v4445)
  t481 = extract<31:24>(v4445)
  t482 = extract<23:16>(v4445)
  t483 = extract<15:8>(v4445)
  t484 = (extract<31:0>(v5818) & 0x661bbca)
  t485 = (v5833 - v5802)
  t486 = (extract<31:0>(v5855) | v5825)
  t487 = (v5802 - v5738)
  t488 = (extract<31:0>(v5811) + zext<?>(v5867))
  t489 = (v5873 - v5857)
  t490 = (v5882 + 0x2330dde5)
  t491 = extract<63:56>(v5907)
  t492 = extract<55:48>(v5907)
  t493 = extract<47:40>(v5907)
  t494 = extract<39:32>(v5907)
  t495 = extract<31:24>(v5907)
  t496 = extract<23:16>(v5907)
  t497 = extract<15:8>(v5907)
  t498 = extract<63:56>(v5784)
  t499 = extract<55:48>(v5784)
  t500 = extract<47:40>(v5784)
  t501 = extract<39:32>(v5784)
  t502 = extract<31:24>(v5784)
  t503 = extract<23:16>(v5784)
  t504 = extract<15:8>(v5784)
  t505 = extract<63:56>(v5990)
  t506 = extract<55:48>(v5990)
  t507 = extract<47:40>(v5990)
  t508 = extract<39:32>(v5990)
  t509 = extract<31:24>(v5990)
  t510 = extract<23:16>(v5990)
  t511 = extract<15:8>(v5990)
  t512 = extract<63:56>(v6010)
  t513 = extract<55:48>(v6010)
  t514 = extract<47:40>(v6010)
  t515 = extract<39:32>(v6010)
  t516 = extract<31:24>(v6010)
  t517 = extract<23:16>(v6010)
  t518 = extract<15:8>(v6010)
  t519 = extract<63:56>(v6032)
  t520 = extract<55:48>(v6032)
  t521 = extract<47:40>(v6032)
  t522 = extract<39:32>(v6032)
  t523 = extract<31:24>(v6032)
  t524 = extract<23:16>(v6032)
  t525 = extract<15:8>(v6032)
  t526 = extract<63:56>(v6291)
  t527 = extract<55:48>(v6291)
  t528 = extract<47:40>(v6291)
  t529 = extract<39:32>(v6291)
  t530 = extract<31:24>(v6291)
  t531 = extract<23:16>(v6291)
  t532 = extract<15:8>(v6291)
  t533 = extract<63:56>(v6306)
  t534 = extract<55:48>(v6306)
  t535 = extract<47:40>(v6306)
  t536 = extract<39:32>(v6306)
  t537 = extract<31:24>(v6306)
  t538 = extract<23:16>(v6306)
  t539 = extract<15:8>(v6306)
  t540 = extract<63:56>(v6363)
  t541 = extract<55:48>(v6363)
  t542 = extract<47:40>(v6363)
  t543 = extract<39:32>(v6363)
  t544 = extract<31:24>(v6363)
  t545 = extract<23:16>(v6363)
  t546 = extract<15:8>(v6363)
  t547 = extract<63:56>(v6519)
  t548 = extract<55:48>(v6519)
  t549 = extract<47:40>(v6519)
  t550 = extract<39:32>(v6519)
  t551 = extract<31:24>(v6519)
  t552 = extract<23:16>(v6519)
  t553 = extract<15:8>(v6519)
  t554 = extract<63:56>(v6536)
  t555 = extract<55:48>(v6536)
  t556 = extract<47:40>(v6536)
  t557 = extract<39:32>(v6536)
  t558 = extract<31:24>(v6536)
  t559 = extract<23:16>(v6536)
  t560 = extract<15:8>(v6536)
  t561 = extract<63:56>(v6753)
  t562 = extract<55:48>(v6753)
  t563 = extract<47:40>(v6753)
  t564 = extract<39:32>(v6753)
  t565 = extract<31:24>(v6753)
  t566 = extract<23:16>(v6753)
  t567 = extract<15:8>(v6753)
  t568 = extract<63:56>(v7334)
  t569 = extract<55:48>(v7334)
  t570 = extract<47:40>(v7334)
  t571 = extract<39:32>(v7334)
  t572 = extract<31:24>(v7334)
  t573 = extract<23:16>(v7334)
  t574 = extract<15:8>(v7334)
  t575 = extract<63:56>(v7347)
  t576 = extract<55:48>(v7347)
  t577 = extract<47:40>(v7347)
  t578 = extract<39:32>(v7347)
  t579 = extract<31:24>(v7347)
  t580 = extract<23:16>(v7347)
  t581 = extract<15:8>(v7347)
  t582 = extract<63:56>(v7360)
  t583 = extract<55:48>(v7360)
  t584 = extract<47:40>(v7360)
  t585 = extract<39:32>(v7360)
  t586 = extract<31:24>(v7360)
  t587 = extract<23:16>(v7360)
  t588 = extract<15:8>(v7360)
  t589 = extract<63:56>(v7373)
  t590 = extract<55:48>(v7373)
  t591 = extract<47:40>(v7373)
  t592 = extract<39:32>(v7373)
  t593 = extract<31:24>(v7373)
  t594 = extract<23:16>(v7373)
  t595 = extract<15:8>(v7373)
  t596 = extract<63:56>(v7386)
  t597 = extract<55:48>(v7386)
  t598 = extract<47:40>(v7386)
  t599 = extract<39:32>(v7386)
  t600 = extract<31:24>(v7386)
  t601 = extract<23:16>(v7386)
  t602 = extract<15:8>(v7386)
  t603 = extract<63:56>(v6790)
  t604 = extract<55:48>(v6790)
  t605 = extract<47:40>(v6790)
  t606 = extract<39:32>(v6790)
  t607 = extract<31:24>(v6790)
  t608 = extract<23:16>(v6790)
  t609 = extract<15:8>(v6790)
  t610 = extract<63:56>(v7275)
  t611 = extract<55:48>(v7275)
  t612 = extract<47:40>(v7275)
  t613 = extract<39:32>(v7275)
  t614 = extract<31:24>(v7275)
  t615 = extract<23:16>(v7275)
  t616 = extract<15:8>(v7275)
  t617 = (((v7330 == 0) ? 0x1 : 0x0) & 0xaa)
  t618 = zext<?>(v7455)
  t619 = extract<63:56>(v7472)
  t620 = extract<55:48>(v7472)
  t621 = extract<47:40>(v7472)
  t622 = extract<39:32>(v7472)
  t623 = extract<31:24>(v7472)
  t624 = extract<23:16>(v7472)
  t625 = extract<15:8>(v7472)
  t626 = extract<63:56>(v7509)
  t627 = extract<55:48>(v7509)
  t628 = extract<47:40>(v7509)
  t629 = extract<39:32>(v7509)
  t630 = extract<31:24>(v7509)
  t631 = extract<23:16>(v7509)
  t632 = extract<15:8>(v7509)
  t633 = extract<63:56>(v7654)
  t634 = extract<55:48>(v7654)
  t635 = extract<47:40>(v7654)
  t636 = extract<39:32>(v7654)
  t637 = extract<31:24>(v7654)
  t638 = extract<23:16>(v7654)
  t639 = extract<15:8>(v7654)
  t640 = extract<63:56>(v7803)
  t641 = extract<55:48>(v7803)
  t642 = extract<47:40>(v7803)
  t643 = extract<39:32>(v7803)
  t644 = extract<31:24>(v7803)
  t645 = extract<23:16>(v7803)
  t646 = extract<15:8>(v7803)
  t647 = extract<63:56>(v7832)
  t648 = extract<55:48>(v7832)
  t649 = extract<47:40>(v7832)
  t650 = extract<39:32>(v7832)
  t651 = extract<31:24>(v7832)
  t652 = extract<23:16>(v7832)
  t653 = extract<15:8>(v7832)
  t654 = extract<63:56>(v8095)
  t655 = extract<55:48>(v8095)
  t656 = extract<47:40>(v8095)
  t657 = extract<39:32>(v8095)
  t658 = extract<31:24>(v8095)
  t659 = extract<23:16>(v8095)
  t660 = extract<15:8>(v8095)
  t661 = extract<63:56>(v8125)
  t662 = extract<55:48>(v8125)
  t663 = extract<47:40>(v8125)
  t664 = extract<39:32>(v8125)
  t665 = extract<31:24>(v8125)
  t666 = extract<23:16>(v8125)
  t667 = extract<15:8>(v8125)
  t668 = extract<7:0>(v8266)
  t669 = (0x2 * extract<7:0>(v8266))
  t670 = (0x3 * extract<7:0>(v8266))
  t671 = (0x4 * extract<7:0>(v8266))
  t672 = (0x5 * extract<7:0>(v8266))
  t673 = (0x6 * extract<7:0>(v8266))
  t674 = (0x7 * extract<7:0>(v8266))
  t675 = (0x8 * extract<7:0>(v8266))
  t676 = (0x9 * extract<7:0>(v8266))
  t677 = (0xa * extract<7:0>(v8266))
  t678 = (0xb * extract<7:0>(v8266))
  t679 = (0xc * extract<7:0>(v8266))
  t680 = (0xd * extract<7:0>(v8266))
  t681 = (0xe * extract<7:0>(v8266))
  t682 = (0xf * extract<7:0>(v8266))
  t683 = (0x10 * extract<7:0>(v8266))
  t684 = (0x11 * extract<7:0>(v8266))
  t685 = (0x12 * extract<7:0>(v8266))
  t686 = (0x13 * extract<7:0>(v8266))
  t687 = (0x14 * extract<7:0>(v8266))
  t688 = (0x15 * extract<7:0>(v8266))
  t689 = (0x16 * extract<7:0>(v8266))
  t690 = (0x17 * extract<7:0>(v8266))
  t691 = (0x18 * extract<7:0>(v8266))
  t692 = (0x19 * extract<7:0>(v8266))
  t693 = (0x1a * extract<7:0>(v8266))
  t694 = (0x1b * extract<7:0>(v8266))
  t695 = (0x1c * extract<7:0>(v8266))
  t696 = (0x1d * extract<7:0>(v8266))
  t697 = (0x1e * extract<7:0>(v8266))
  t698 = (0x1f * extract<7:0>(v8266))
  t699 = (0x20 * extract<7:0>(v8266))
  t700 = (0x21 * extract<7:0>(v8266))
  t701 = (0x22 * extract<7:0>(v8266))
  t702 = (0x23 * extract<7:0>(v8266))
  t703 = (0x24 * extract<7:0>(v8266))
  t704 = (0x25 * extract<7:0>(v8266))
  t705 = (0x26 * extract<7:0>(v8266))
  t706 = (0x27 * extract<7:0>(v8266))
  t707 = (0x28 * extract<7:0>(v8266))
  t708 = (0x29 * extract<7:0>(v8266))
  t709 = (0x2a * extract<7:0>(v8266))
  t710 = (0x2b * extract<7:0>(v8266))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140140838: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406b61a0: mov rbp, rsp
    rbp = v2770;

    // 0x1406b61aa: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1406b61d5: mov r8, rcx
    r8 = v2825;

    // 0x1406b61d8: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1406b61f4: mov rcx, rdx
    rcx = v2829;

    // 0x1406b61f7: mov rdi, rdx
    rdi = v2829;

    // 0x1406b6214: imul rax, r8
    rax = v2875;

    // 0x1406b626e: imul rsi, r13
    rsi = v2959;

    // 0x1406b62a4: imul rax, rdx
    rax = v3017;

    // 0x1406b62a8: mov r9, rdx
    r9 = v2988;

    // 0x1406b62cf: imul rdx, r8
    rdx = v3069;

    // 0x1406b6311: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1406b6319: mov rcx, rax
    rcx = v3163;

    // 0x1406b631c: mov r14, rax
    r14 = v3163;

    // 0x1406b632d: mov rax, rcx
    rax = v3169;

    // 0x1406b6333: mov rsi, rax
    rsi = v3180;

    // 0x1406b6336: mov rdi, rdx
    rdi = v3181;

    // 0x1406b6342: imul r11, r13
    r11 = v3155;

    // 0x1406b6360: add rax, rsi
    rax = v3185;

    // 0x1406b636f: add rcx, rax
    rcx = v3237;

    // 0x1406b637f: add rsi, rsi
    rsi = v3249;

    // 0x1406b6382: mov rdi, rcx
    rdi = v3239;

    // 0x1406b6385: sub rcx, rsi
    rcx = v3239;

    // 0x1406b638b: mov r15, rax
    r15 = v3221;

    // 0x1406b639f: mov rsi, rax
    rsi = v3221;

    // 0x1406b63d6: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1406b63e9: mov rdx, r15
    rdx = v3383;

    // 0x1406b640f: imul rcx, r9
    rcx = v3436;

    // 0x1406b6439: imul rax, r8
    rax = v3475;

    // 0x1406b6451: mov rsi, r14
    rsi = v3167;

    // 0x1406b6454: xor rsi, rax
    rsi = v3540;

    // 0x1406b645b: mov rcx, rsi
    rcx = v3551;

    // 0x1406b6462: mov rdx, rsi
    rdx = v3551;

    // 0x1406b6476: mov r10, r14
    r10 = v3167;

    // 0x1406b6479: xor r10, rdi
    r10 = v3580;

    // 0x1406b6480: mov rcx, r10
    rcx = v3591;

    // 0x1406b6487: mov r11, r10
    r11 = v3591;

    // 0x1406b64b9: mov rdi, r14
    rdi = v3167;

    // 0x1406b64bc: xor rdi, rsi
    rdi = v3659;

    // 0x1406b64c3: mov rcx, rdi
    rcx = v3670;

    // 0x1406b64ca: mov r10, rdi
    r10 = v3670;

    // 0x1406b64f5: mov r10, r14
    r10 = v3167;

    // 0x1406b64fc: xor r10, rsi
    r10 = v3726;

    // 0x1406b6503: mov rcx, r10
    rcx = v3748;

    // 0x1406b650a: mov r11, r10
    r11 = v3748;

    // 0x1406b653e: mov r10, r14
    r10 = v3167;

    // 0x1406b6541: xor r10, rdi
    r10 = v3820;

    // 0x1406b6548: mov rcx, r10
    rcx = v3831;

    // 0x1406b654f: mov r11, r10
    r11 = v3831;

    // 0x1406b6575: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1406b657a: mov r9, r12
    r9 = v2673;

    // 0x1406b658b: mov r10, rcx
    r10 = v3897;

    // 0x1406b658e: mov r14, rcx
    r14 = v3897;

    // 0x1406b6591: xor r10, rdi
    r10 = t1;

    // 0x1406b6594: imul r10, rdi
    r10 = t2;

    // 0x1406b6598: mov rcx, r10
    rcx = v3925;

    // 0x1406b659b: shr rcx, 0x3c
    rcx = t3;

    // 0x1406b659f: mov rdx, r10
    rdx = v3925;

    // 0x1406b65a2: shr rdx, 0x20
    rdx = t4;

    // 0x1406b65a6: shr rdx, cl
    rdx = t5;

    // 0x1406b65af: xor rdx, r10
    rdx = t6;

    // 0x1406b65b2: imul rdx, rdi
    rdx = t7;

    // 0x1406b65c0: mov r10, r14
    r10 = v3916;

    // 0x1406b65c3: xor r10, rsi
    r10 = t8;

    // 0x1406b65c6: imul r10, rsi
    r10 = t9;

    // 0x1406b65ca: mov rcx, r10
    rcx = v3994;

    // 0x1406b65cd: shr rcx, 0x3c
    rcx = t10;

    // 0x1406b65d1: mov rdi, r10
    rdi = v3994;

    // 0x1406b65d4: shr rdi, 0x20
    rdi = t11;

    // 0x1406b65d8: shr rdi, cl
    rdi = t12;

    // 0x1406b65db: xor rdi, r10
    rdi = t13;

    // 0x1406b65de: imul rdi, rsi
    rdi = t14;

    // 0x1406b65e2: xor rdi, rdx
    rdi = t15;

    // 0x1406b65ef: mov r11, r14
    r11 = v3916;

    // 0x1406b65f2: xor r11, r10
    r11 = t16;

    // 0x1406b65f5: imul r11, r10
    r11 = t17;

    // 0x1406b65f9: mov rcx, r11
    rcx = v4052;

    // 0x1406b65fc: shr rcx, 0x3c
    rcx = t18;

    // 0x1406b6600: mov rsi, r11
    rsi = v4052;

    // 0x1406b6603: shr rsi, 0x20
    rsi = t19;

    // 0x1406b6607: shr rsi, cl
    rsi = t20;

    // 0x1406b6614: xor rcx, rdi
    rcx = t21;

    // 0x1406b6617: mov r15, rcx
    r15 = v4083;

    // 0x1406b6621: xor rsi, r11
    rsi = t22;

    // 0x1406b6624: imul rsi, r10
    rsi = t23;

    // 0x1406b6628: xor rsi, rdx
    rsi = t24;

    // 0x1406b6635: mov r10, r14
    r10 = v3916;

    // 0x1406b6638: mov r12, r14
    r12 = v3916;

    // 0x1406b663f: xor r10, rdi
    r10 = t25;

    // 0x1406b6642: imul r10, rdi
    r10 = t26;

    // 0x1406b6646: mov rcx, r10
    rcx = v4145;

    // 0x1406b6649: shr rcx, 0x3c
    rcx = t27;

    // 0x1406b664d: mov r11, r10
    r11 = v4145;

    // 0x1406b6650: shr r11, 0x20
    r11 = t28;

    // 0x1406b6654: shr r11, cl
    r11 = t29;

    // 0x1406b6661: xor rcx, rsi
    rcx = t30;

    // 0x1406b6664: mov r14, rcx
    r14 = v4176;

    // 0x1406b666e: xor r11, r10
    r11 = t31;

    // 0x1406b6671: imul r11, rdi
    r11 = t32;

    // 0x1406b6675: xor r11, rdx
    r11 = t33;

    // 0x1406b6682: xor rcx, r11
    rcx = t34;

    // 0x1406b6685: mov r10, rcx
    r10 = v4216;

    // 0x1406b66b5: sub rsi, r8
    rsi = v4284;

    // 0x1406b66b8: imul rsi, rcx
    rsi = v4286;

    // 0x1406b66bc: mov rcx, r14
    rcx = v4183;

    // 0x1406b66bf: or rcx, r15
    rcx = t35;

    // 0x1406b66c4: or rcx, r10
    rcx = t36;

    // 0x1406b66c7: sete dil
    rdi = t37;

    // 0x1406b66cb: mov r11, rdi
    r11 = v4321;

    // 0x1406b66d8: mov r10, r12
    r10 = v4125;

    // 0x1406b66db: xor r10, rdi
    r10 = t38;

    // 0x1406b66de: imul r10, rdi
    r10 = t39;

    // 0x1406b66e2: mov rcx, r10
    rcx = v4336;

    // 0x1406b66e5: shr rcx, 0x3c
    rcx = t40;

    // 0x1406b66e9: mov rbx, r10
    rbx = v4336;

    // 0x1406b66ec: shr rbx, 0x20
    rbx = t41;

    // 0x1406b66f0: shr rbx, cl
    rbx = t42;

    // 0x1406b66f3: and r11d, r13d
    r11 = t43;

    // 0x1406b66fd: xor rbx, r10
    rbx = t44;

    // 0x1406b6700: imul rbx, rdi
    rbx = t45;

    // 0x1406b6704: xor rbx, rdx
    rbx = t46;

    // 0x1406b670e: add rsi, r8
    rsi = v4294;

    // 0x1406b6711: mov rcx, rbx
    rcx = v4395;

    // 0x1406b6714: sub rcx, rsi
    rcx = t47;

    // 0x1406b6721: add rax, rcx
    rax = t48;

    // 0x1406b6724: imul rax, r11
    rax = t49;

    // 0x1406b6728: mov r15, qword ptr [r9 + 0x88]
    r15 = v2058;

    // 0x1406b6739: mov r9, r15
    r9 = v4445;

    // 0x1406b673c: xor r9, rdx
    r9 = t50;

    // 0x1406b673f: imul r9, rdx
    r9 = t51;

    // 0x1406b6743: mov rcx, r9
    rcx = v4458;

    // 0x1406b6746: shr rcx, 0x3c
    rcx = t52;

    // 0x1406b674a: mov rdi, r9
    rdi = v4458;

    // 0x1406b674d: shr rdi, 0x20
    rdi = t53;

    // 0x1406b6751: shr rdi, cl
    rdi = t54;

    // 0x1406b6754: add rax, rsi
    rax = t55;

    // 0x1406b6757: xor rdi, r9
    rdi = t56;

    // 0x1406b675a: imul rdi, rdx
    rdi = t57;

    // 0x1406b6768: mov r9, r15
    r9 = v4445;

    // 0x1406b676b: xor r9, rdx
    r9 = t58;

    // 0x1406b676e: imul r9, rdx
    r9 = t59;

    // 0x1406b6772: mov rcx, r9
    rcx = v4517;

    // 0x1406b6775: shr rcx, 0x3c
    rcx = t60;

    // 0x1406b6779: mov rsi, r9
    rsi = v4517;

    // 0x1406b677c: shr rsi, 0x20
    rsi = t61;

    // 0x1406b6780: shr rsi, cl
    rsi = t62;

    // 0x1406b6783: xor rsi, r9
    rsi = t63;

    // 0x1406b6786: imul rsi, rdx
    rsi = t64;

    // 0x1406b678a: xor rdi, rsi
    rdi = t65;

    // 0x1406b6797: xor rdx, rdi
    rdx = t66;

    // 0x1406b67a4: mov r10, r15
    r10 = v4445;

    // 0x1406b67a7: xor r10, r9
    r10 = t67;

    // 0x1406b67aa: imul r10, r9
    r10 = t68;

    // 0x1406b67ae: mov rcx, r10
    rcx = v4584;

    // 0x1406b67b1: shr rcx, 0x3c
    rcx = t69;

    // 0x1406b67b5: mov rdi, r10
    rdi = v4584;

    // 0x1406b67b8: shr rdi, 0x20
    rdi = t70;

    // 0x1406b67bc: shr rdi, cl
    rdi = t71;

    // 0x1406b67bf: xor rdi, r10
    rdi = t72;

    // 0x1406b67c2: imul rdi, r9
    rdi = t73;

    // 0x1406b67c6: xor rdi, rsi
    rdi = t74;

    // 0x1406b67d3: mov r10, r15
    r10 = v4445;

    // 0x1406b67d6: xor r10, r9
    r10 = t75;

    // 0x1406b67d9: imul r10, r9
    r10 = t76;

    // 0x1406b67dd: mov rcx, r10
    rcx = v4642;

    // 0x1406b67e0: shr rcx, 0x3c
    rcx = t77;

    // 0x1406b67e4: mov r11, r10
    r11 = v4642;

    // 0x1406b67e7: shr r11, 0x20
    r11 = t78;

    // 0x1406b67eb: shr r11, cl
    r11 = t79;

    // 0x1406b67f8: xor rcx, rdi
    rcx = t80;

    // 0x1406b67fb: or rcx, rdx
    rcx = t81;

    // 0x1406b67fe: xor r11, r10
    r11 = t82;

    // 0x1406b6801: imul r11, r9
    r11 = t83;

    // 0x1406b6805: xor r11, rsi
    r11 = t84;

    // 0x1406b6812: xor rdi, r11
    rdi = t85;

    // 0x1406b6815: mov r8, qword ptr [rbp - 0x10]
    r8 = v2988;

    // 0x1406b681c: mov r13, qword ptr [rbp - 0x48]
    r13 = v2792;

    // 0x1406b682d: sub rdx, rax
    rdx = t86;

    // 0x1406b683b: imul rdx, r9
    rdx = v4729;

    // 0x1406b6842: or rdi, rcx
    rdi = t87;

    // 0x1406b6845: sete r12b
    r12 = t88;

    // 0x1406b6853: mov r10, r15
    r10 = v4445;

    // 0x1406b6856: xor r10, r9
    r10 = t89;

    // 0x1406b6859: imul r10, r9
    r10 = t90;

    // 0x1406b685d: mov rcx, r10
    rcx = v4781;

    // 0x1406b6860: shr rcx, 0x3c
    rcx = t91;

    // 0x1406b6864: mov rdi, r10
    rdi = v4781;

    // 0x1406b6867: shr rdi, 0x20
    rdi = t92;

    // 0x1406b686b: shr rdi, cl
    rdi = t93;

    // 0x1406b686e: and r12d, r8d
    r12 = t94;

    // 0x1406b6871: xor rdi, r10
    rdi = t95;

    // 0x1406b6874: imul rdi, r9
    rdi = t96;

    // 0x1406b6878: xor rdi, rsi
    rdi = t97;

    // 0x1406b687b: sub rdi, rax
    rdi = t98;

    // 0x1406b687e: sub rdi, rdx
    rdi = t99;

    // 0x1406b688b: mov r10, r15
    r10 = v4445;

    // 0x1406b688e: xor r10, r8
    r10 = t100;

    // 0x1406b6891: imul r10, r8
    r10 = t101;

    // 0x1406b6895: mov rcx, r10
    rcx = v4863;

    // 0x1406b6898: shr rcx, 0x3c
    rcx = t102;

    // 0x1406b689c: mov r9, r10
    r9 = v4863;

    // 0x1406b689f: shr r9, 0x20
    r9 = t103;

    // 0x1406b68a3: shr r9, cl
    r9 = t104;

    // 0x1406b68b0: add rsi, rdi
    rsi = t105;

    // 0x1406b68b3: xor r9, r10
    r9 = t106;

    // 0x1406b68b6: imul r9, r8
    r9 = t107;

    // 0x1406b68c4: mov r10, r15
    r10 = v4445;

    // 0x1406b68c7: xor r10, r8
    r10 = t108;

    // 0x1406b68ca: imul r10, r8
    r10 = t109;

    // 0x1406b68ce: mov rcx, r10
    rcx = v4924;

    // 0x1406b68d1: shr rcx, 0x3c
    rcx = t110;

    // 0x1406b68d5: mov rdi, r10
    rdi = v4924;

    // 0x1406b68d8: shr rdi, 0x20
    rdi = t111;

    // 0x1406b68dc: shr rdi, cl
    rdi = t112;

    // 0x1406b68df: xor rdi, r10
    rdi = t113;

    // 0x1406b68e2: imul rdi, r8
    rdi = t114;

    // 0x1406b68e6: xor r9, rdi
    r9 = t115;

    // 0x1406b68f3: xor r8, r9
    r8 = t116;

    // 0x1406b6900: mov r11, r15
    r11 = v4445;

    // 0x1406b6903: xor r11, r10
    r11 = t117;

    // 0x1406b6906: imul r11, r10
    r11 = t118;

    // 0x1406b690a: mov rcx, r11
    rcx = v4991;

    // 0x1406b690d: shr rcx, 0x3c
    rcx = t119;

    // 0x1406b6911: mov r9, r11
    r9 = v4991;

    // 0x1406b6914: shr r9, 0x20
    r9 = t120;

    // 0x1406b6918: shr r9, cl
    r9 = t121;

    // 0x1406b691b: xor r9, r11
    r9 = t122;

    // 0x1406b691e: imul r9, r10
    r9 = t123;

    // 0x1406b6922: xor r9, rdi
    r9 = t124;

    // 0x1406b692f: mov r11, r15
    r11 = v4445;

    // 0x1406b6932: xor r11, r10
    r11 = t125;

    // 0x1406b6935: imul r11, r10
    r11 = t126;

    // 0x1406b6939: mov rcx, r11
    rcx = v5049;

    // 0x1406b693c: shr rcx, 0x3c
    rcx = t127;

    // 0x1406b6940: mov rbx, r11
    rbx = v5049;

    // 0x1406b6943: shr rbx, 0x20
    rbx = t128;

    // 0x1406b6947: shr rbx, cl
    rbx = t129;

    // 0x1406b6954: xor rcx, r9
    rcx = t130;

    // 0x1406b6957: or rcx, r8
    rcx = t131;

    // 0x1406b695a: xor rbx, r11
    rbx = t132;

    // 0x1406b695d: imul rbx, r10
    rbx = t133;

    // 0x1406b6961: xor rbx, rdi
    rbx = t134;

    // 0x1406b696e: xor r10, rbx
    r10 = t135;

    // 0x1406b6971: imul rsi, r12
    rsi = t136;

    // 0x1406b697c: mov r14, qword ptr [rbp - 0x18]
    r14 = v2827;

    // 0x1406b6986: lea r8, [rdx + rsi]
    r8 = t137;

    // 0x1406b698a: add r8, rax
    r8 = t138;

    // 0x1406b6997: sub r9, r8
    r9 = t139;

    // 0x1406b69a2: imul r9, r11
    r9 = v5159;

    // 0x1406b69a6: or r10, rcx
    r10 = t140;

    // 0x1406b69ae: sete cl
    rcx = t141;

    // 0x1406b69b1: and ecx, r14d
    rcx = t142;

    // 0x1406b69b4: mov r14, rcx
    r14 = v5196;

    // 0x1406b69c1: mov r11, r15
    r11 = v4445;

    // 0x1406b69c4: xor r11, r10
    r11 = t143;

    // 0x1406b69c7: imul r11, r10
    r11 = t144;

    // 0x1406b69cb: mov rcx, r11
    rcx = v5216;

    // 0x1406b69ce: shr rcx, 0x3c
    rcx = t145;

    // 0x1406b69d2: mov rbx, r11
    rbx = v5216;

    // 0x1406b69d5: shr rbx, 0x20
    rbx = t146;

    // 0x1406b69d9: shr rbx, cl
    rbx = t147;

    // 0x1406b69dc: xor rbx, r11
    rbx = t148;

    // 0x1406b69df: imul rbx, r10
    rbx = t149;

    // 0x1406b69e3: xor rbx, rdi
    rbx = t150;

    // 0x1406b69e6: sub rbx, rax
    rbx = t151;

    // 0x1406b69e9: sub rbx, rdx
    rbx = t152;

    // 0x1406b69ec: sub rbx, rsi
    rbx = t153;

    // 0x1406b69ef: sub rbx, r9
    rbx = t154;

    // 0x1406b69fc: add rax, rbx
    rax = t155;

    // 0x1406b69ff: mov r10, qword ptr [rbp - 0x40]
    r10 = v2673;

    // 0x1406b6a03: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x1406b6a0d: add r8, rcx
    r8 = t156;

    // 0x1406b6a10: add r8, r9
    r8 = t157;

    // 0x1406b6a1d: add rcx, r8
    rcx = t158;

    // 0x1406b6a20: imul rax, r14
    rax = t159;

    // 0x1406b6a24: mov r11, r14
    r11 = v5203;

    // 0x1406b6a27: add rcx, rax
    rcx = t160;

    // 0x1406b6a38: mov rsi, r13
    rsi = v4718;

    // 0x1406b6a3e: mov rdx, qword ptr [r10 + 8]
    rdx = v2048;

    // 0x1406b6a42: mov r13, r10
    r13 = v5305;

    // 0x1406b6a45: mov r14, qword ptr [rbp - 0x88]
    r14 = v2829;

    // 0x1406b6a50: sub rdx, rbx
    rdx = t161;

    // 0x1406b6a5d: add rdx, rax
    rdx = t162;

    // 0x1406b6a60: mov r9, qword ptr [rbp - 0x20]
    r9 = v3954;

    // 0x1406b6a7c: mov r10, rsi
    r10 = v5373;

    // 0x1406b6a7f: add r8, r9
    r8 = v5375;

    // 0x1406b6a82: mov rsi, rax
    rsi = v5416;

    // 0x1406b6a95: mov rax, qword ptr [rbp - 0x98]
    rax = v4366;

    // 0x1406b6a9c: or rax, qword ptr [rbp - 0xa0]
    rax = t163;

    // 0x1406b6aa7: imul rcx, rax
    rcx = t164;

    // 0x1406b6ac2: sub rdi, r9
    rdi = v5497;

    // 0x1406b6ac5: sub rdi, rcx
    rdi = t165;

    // 0x1406b6ad2: add rsi, rdi
    rsi = t166;

    // 0x1406b6ad5: mov rdi, qword ptr [r13 + 0xf8]
    rdi = v2053;

    // 0x1406b6adc: sub rdi, r14
    rdi = t167;

    // 0x1406b6ae6: sub rdi, r8
    rdi = t168;

    // 0x1406b6ae9: sub rdi, rcx
    rdi = t169;

    // 0x1406b6aec: add rcx, r9
    rcx = v5484;

    // 0x1406b6aef: or r12, qword ptr [rbp - 0x90]
    r12 = t170;

    // 0x1406b6af6: imul rsi, r12
    rsi = t171;

    // 0x1406b6afe: sub rdi, rsi
    rdi = t172;

    // 0x1406b6b01: mov rax, rcx
    rax = v5579;

    // 0x1406b6b04: sub rdx, rcx
    rdx = t173;

    // 0x1406b6b07: sub rdx, rsi
    rdx = t174;

    // 0x1406b6b1e: add rax, rcx
    rax = t175;

    // 0x1406b6b21: add rax, rsi
    rax = t176;

    // 0x1406b6b2e: add rdi, rcx
    rdi = t177;

    // 0x1406b6b31: mov r9, qword ptr [rbp - 0x70]
    r9 = v5167;

    // 0x1406b6b35: imul rdi, r9
    rdi = v5674;

    // 0x1406b6b39: sub rdx, rdi
    rdx = t178;

    // 0x1406b6b3c: add rax, rdi
    rax = t179;

    // 0x1406b6b43: imul rdx, r11
    rdx = t180;

    // 0x1406b6b47: add rax, rdx
    rax = t181;

    // 0x1406b6b5b: mov rdi, r15
    rdi = v4445;

    // 0x1406b6b62: mov rax, r15
    rax = v4445;

    // 0x1406b6b65: and rax, rdx
    rax = t182;

    // 0x1406b6b68: add rax, rax
    rax = t183;

    // 0x1406b6b6b: lea rcx, [r15 + rdx]
    rcx = t184;

    // 0x1406b6b6f: mov rsi, rcx
    rsi = v5770;

    // 0x1406b6b72: sub rcx, rax
    rcx = t185;

    // 0x1406b6b75: mov r15, qword ptr [r13 + 0x30]
    r15 = v2050;

    // 0x1406b6b79: mov r10, qword ptr [r13 + 0x100]
    r10 = v2055;

    // 0x1406b6b80: sub r15, r10
    r15 = t186;

    // 0x1406b6b83: mov rax, qword ptr [rbp - 0x20]
    rax = v3954;

    // 0x1406b6b95: and rsi, rbx
    rsi = t187;

    // 0x1406b6b98: mov r8, rdi
    r8 = v5740;

    // 0x1406b6b9b: shr r8, 0x22
    r8 = t188;

    // 0x1406b6b9f: shr rdi, 0x21
    rdi = t189;

    // 0x1406b6ba3: and edi, 0x661bbca
    rdi = t190;

    // 0x1406b6ba9: and rcx, rbx
    rcx = t191;

    // 0x1406b6bb1: seta bl
    rbx = t192;

    // 0x1406b6bb4: or ebx, edi
    rbx = t193;

    // 0x1406b6bb9: adc r8d, 0
    r8 = t194;

    // 0x1406b6bbd: sub r8d, ebx
    r8 = t195;

    // 0x1406b6bc0: add r8d, 0x2330dde5
    r8 = t196;

    // 0x1406b6bc7: shl r8, 0x22
    r8 = t197;

    // 0x1406b6bcb: or r8, rcx
    r8 = t198;

    // 0x1406b6bd5: mov rcx, r8
    rcx = v5907;

    // 0x1406b6bdf: sub rcx, r10
    rcx = t199;

    // 0x1406b6be2: sub rcx, rax
    rcx = v5938;

    // 0x1406b6be5: sub r15, rax
    r15 = v5786;

    // 0x1406b6be8: add rax, r10
    rax = v5784;

    // 0x1406b6beb: imul rcx, qword ptr [rbp - 0x18]
    rcx = t200;

    // 0x1406b6bf0: add rax, rcx
    rax = t201;

    // 0x1406b6bf3: sub r15, rcx
    r15 = t202;

    // 0x1406b6bf6: or r11, r9
    r11 = t203;

    // 0x1406b6c00: mov rcx, r11
    rcx = v5990;

    // 0x1406b6c03: or rcx, r12
    rcx = t204;

    // 0x1406b6c0a: imul r15, rcx
    r15 = t205;

    // 0x1406b6c0e: add r15, rax
    r15 = t206;

    // 0x1406b6c3c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3916;

    // 0x1406b6c40: mov r8, rbx
    r8 = v6083;

    // 0x1406b6c43: and r8, rax
    r8 = t207;

    // 0x1406b6c46: mov r9, qword ptr [rbp - 0x30]
    r9 = v3167;

    // 0x1406b6c4a: mov r11, r9
    r11 = v6094;

    // 0x1406b6c50: shr rbx, 0x1b
    rbx = t208;

    // 0x1406b6c54: and rbx, rax
    rbx = t209;

    // 0x1406b6c5e: mov rax, r11
    rax = v6098;

    // 0x1406b6c65: mov rcx, rax
    rcx = v6135;

    // 0x1406b6c6f: mov rdx, r11
    rdx = v6098;

    // 0x1406b6c76: mov rax, rdx
    rax = v6154;

    // 0x1406b6c7d: mov rsi, r9
    rsi = v6126;

    // 0x1406b6c84: mov r10, rsi
    r10 = v6169;

    // 0x1406b6c8b: add r10, rcx
    r10 = v6139;

    // 0x1406b6c8e: mov r12, r10
    r12 = v6182;

    // 0x1406b6c91: add r10, rax
    r10 = v6160;

    // 0x1406b6cae: mov r15, r10
    r15 = v6192;

    // 0x1406b6cb4: add r15, r15
    r15 = v6220;

    // 0x1406b6cb7: mov rax, r10
    rax = v6192;

    // 0x1406b6cba: add r10, rcx
    r10 = v6216;

    // 0x1406b6cbd: mov rcx, r13
    rcx = v5384;

    // 0x1406b6cc0: mov r13, r10
    r13 = v6237;

    // 0x1406b6cc3: sub r10, r15
    r10 = v6237;

    // 0x1406b6ce0: mov rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x1406b6ceb: mov r15, qword ptr [rbp - 0x10]
    r15 = v6062;

    // 0x1406b6cef: xor r15, rax
    r15 = t210;

    // 0x1406b6cfa: sub rcx, r15
    rcx = t211;

    // 0x1406b6cfd: mov al, byte ptr [rbp - 0x38]
    rax = t212;

    // 0x1406b6d00: or al, byte ptr [rbp - 1]
    rax = t213;

    // 0x1406b6d0b: or r14, qword ptr [rbp - 0x78]
    r14 = v5350;

    // 0x1406b6d0f: imul rcx, r14
    rcx = t214;

    // 0x1406b6d13: add rcx, r15
    rcx = t215;

    // 0x1406b6d2b: mov rax, qword ptr [rbp - 0x28]
    rax = v3916;

    // 0x1406b6d2f: shr rax, 0x36
    rax = t216;

    // 0x1406b6d37: mov r11, qword ptr [rbp - 0x30]
    r11 = v3167;

    // 0x1406b6d43: mov rbx, rdi
    rbx = v6209;

    // 0x1406b6d70: mov rax, qword ptr [rbp - 0x40]
    rax = v2673;

    // 0x1406b6d74: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x1406b6d86: mov rcx, qword ptr [rbp - 0x148]
    rcx = v2883;

    // 0x1406b6d8d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6291;

    // 0x1406b6dc2: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3108;

    // 0x1406b6dc9: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3521;

    // 0x1406b6de3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3916;

    // 0x1406b6de7: sub rcx, rbx
    rcx = t217;

    // 0x1406b6dea: mov rax, rcx
    rax = v6658;

    // 0x1406b6ded: mov rdx, rcx
    rdx = v6658;

    // 0x1406b6dff: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2792;

    // 0x1406b6e09: sub rcx, rax
    rcx = v6685;

    // 0x1406b6e19: mov rcx, rdx
    rcx = v6668;

    // 0x1406b6e1c: sub rcx, rax
    rcx = v6711;

    // 0x1406b6e1f: add rax, rbx
    rax = v6649;

    // 0x1406b6e22: imul rsi, qword ptr [rbp - 0x18]
    rsi = t218;

    // 0x1406b6e27: add rax, rsi
    rax = t219;

    // 0x1406b6e2a: sub rcx, rsi
    rcx = t220;

    // 0x1406b6e2d: imul rcx, qword ptr [rbp - 0x60]
    rcx = t221;

    // 0x1406b6e32: add rcx, rax
    rcx = t222;

    // 0x1406b6e39: mov r9, qword ptr [rbp - 0x30]
    r9 = v3167;

    // 0x1406b6e40: mov r10, qword ptr [rbp - 0x68]
    r10 = v4445;

    // 0x1406b6e44: sub r10, rax
    r10 = v6776;

    // 0x1406b6e47: imul r10, r14
    r10 = t223;

    // 0x1406b6e4b: add r10, rax
    r10 = v6786;

    // 0x1406b6e60: mov rax, r9
    rax = v6772;

    // 0x1406b6e74: mov r12, r8
    r12 = v6832;

    // 0x1406b6e82: add r12, rdi
    r12 = v6845;

    // 0x1406b6e8c: mov rcx, r14
    rcx = v6857;

    // 0x1406b6e93: add rcx, r12
    rcx = v6849;

    // 0x1406b6eb3: add r15, r15
    r15 = v6896;

    // 0x1406b6ec0: add rcx, rdx
    rcx = v6911;

    // 0x1406b6ec3: mov r11, rcx
    r11 = v6913;

    // 0x1406b6ec6: sub rcx, r15
    rcx = v6913;

    // 0x1406b6ed0: mov rax, qword ptr [rbp - 0x30]
    rax = v3167;

    // 0x1406b6ed4: mov rdx, rax
    rdx = v6935;

    // 0x1406b6f0c: mov r14, qword ptr [rbp - 0x20]
    r14 = v3954;

    // 0x1406b6f21: mov r15, rsi
    r15 = v6887;

    // 0x1406b6f7b: add r13, r14
    r13 = v6800;

    // 0x1406b6f8c: sub rdx, r14
    rdx = v7010;

    // 0x1406b6f8f: mov r8, qword ptr [rbp - 0x18]
    r8 = v5466;

    // 0x1406b6f93: imul rax, r8
    rax = t224;

    // 0x1406b6f97: sub r9, rax
    r9 = t225;

    // 0x1406b6f9a: imul r9, qword ptr [rbp - 0x58]
    r9 = t226;

    // 0x1406b6f9f: sub rdx, rax
    rdx = t227;

    // 0x1406b6fa2: sub rdx, r9
    rdx = t228;

    // 0x1406b6fa5: imul rdx, qword ptr [rbp - 0xc0]
    rdx = t229;

    // 0x1406b6fad: add rax, r13
    rax = t230;

    // 0x1406b6fb0: add rax, r9
    rax = t231;

    // 0x1406b6fbd: add rcx, rax
    rcx = t232;

    // 0x1406b6fc0: add rcx, rdx
    rcx = t233;

    // 0x1406b6fc3: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5416;

    // 0x1406b6fca: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5544;

    // 0x1406b6fd1: sub rdx, r9
    rdx = t234;

    // 0x1406b6fde: add rax, rdx
    rax = t235;

    // 0x1406b6fe1: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4216;

    // 0x1406b6fe8: or rdx, qword ptr [rbp - 0x120]
    rdx = t236;

    // 0x1406b6ffa: or rdx, qword ptr [rbp - 0x128]
    rdx = t237;

    // 0x1406b7001: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x1406b7005: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5352;

    // 0x1406b700d: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5719;

    // 0x1406b7019: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6032;

    // 0x1406b7025: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6363;

    // 0x1406b7031: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6753;

    // 0x1406b704a: setne cl
    rcx = t238;

    // 0x1406b7061: or cl, sil
    rcx = t238;

    // 0x1406b7064: and cl, dil
    rcx = t239;

    // 0x1406b7067: movzx ecx, cl
    rcx = t240;

    // 0x1406b706a: mov r13, qword ptr [rbp - 0x60]
    r13 = v6010;

    // 0x1406b706e: or rcx, r13
    rcx = t241;

    // 0x1406b7071: imul rax, rcx
    rax = t242;

    // 0x1406b7075: add rdx, rax
    rdx = t243;

    // 0x1406b7080: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5784;

    // 0x1406b7087: mov rax, r10
    rax = v7491;

    // 0x1406b708a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5907;

    // 0x1406b7091: sub rax, rdx
    rax = t244;

    // 0x1406b7094: imul rax, rcx
    rax = t245;

    // 0x1406b7098: add rax, rdx
    rax = t246;

    // 0x1406b70a3: mov rax, qword ptr [rbp - 0xf0]
    rax = v5388;

    // 0x1406b70aa: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6291;

    // 0x1406b70ae: sub rcx, rax
    rcx = t247;

    // 0x1406b70b1: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4445;

    // 0x1406b70b5: sub rdi, rax
    rdi = t248;

    // 0x1406b70c2: add rcx, rax
    rcx = t249;

    // 0x1406b70c5: mov rax, rcx
    rax = v7552;

    // 0x1406b70c8: mov r11, qword ptr [rbp - 0x38]
    r11 = v6519;

    // 0x1406b70cc: sub r11, rbx
    r11 = t250;

    // 0x1406b70cf: mov r9, r11
    r9 = v7564;

    // 0x1406b70d2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3954;

    // 0x1406b70fa: sub rdi, rdx
    rdi = v7542;

    // 0x1406b7107: add rdi, r14
    rdi = t251;

    // 0x1406b710a: imul rdi, r8
    rdi = t252;

    // 0x1406b710e: sub rax, rdx
    rax = v7560;

    // 0x1406b7111: sub rax, rdi
    rax = t253;

    // 0x1406b7114: imul rax, r13
    rax = t254;

    // 0x1406b7118: add rdx, qword ptr [rbp - 0x100]
    rdx = v5637;

    // 0x1406b711f: add rdx, rdi
    rdx = t255;

    // 0x1406b7122: add rdx, rax
    rdx = t256;

    // 0x1406b712d: add rbx, r9
    rbx = v6649;

    // 0x1406b7137: mov rdi, r10
    rdi = v7491;

    // 0x1406b713a: sub rdi, rbx
    rdi = t257;

    // 0x1406b713d: sub rdi, r15
    rdi = v7695;

    // 0x1406b7140: imul rdi, qword ptr [rbp - 0x58]
    rdi = t258;

    // 0x1406b7145: mov r8, qword ptr [rbp - 0x10]
    r8 = v6306;

    // 0x1406b7149: sub r8, rbx
    r8 = t259;

    // 0x1406b714c: lea rdx, [rbx + r15]
    rdx = v7673;

    // 0x1406b7150: sub r8, r15
    r8 = v7717;

    // 0x1406b7153: add r15, r9
    r15 = v7576;

    // 0x1406b7156: sub r11, r15
    r11 = v7564;

    // 0x1406b7159: add rdx, rdi
    rdx = t260;

    // 0x1406b715c: sub r8, rdi
    r8 = t261;

    // 0x1406b715f: sub r11, rdi
    r11 = t262;

    // 0x1406b7162: mov r10, qword ptr [rbp - 0x70]
    r10 = v5167;

    // 0x1406b7166: imul r8, r10
    r8 = v7759;

    // 0x1406b716a: add rdx, r8
    rdx = t263;

    // 0x1406b716d: sub r11, r8
    r11 = t264;

    // 0x1406b7170: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5350;

    // 0x1406b7174: imul r11, rbx
    r11 = t265;

    // 0x1406b7178: add r11, rdx
    r11 = t266;

    // 0x1406b7194: add rdx, qword ptr [rbp - 0x138]
    rdx = t267;

    // 0x1406b71ad: add rdx, rcx
    rdx = v7851;

    // 0x1406b71b0: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v7853;

    // 0x1406b71c8: imul rax, qword ptr [rbp - 0x98]
    rax = t268;

    // 0x1406b71d0: sub rcx, rax
    rcx = t269;

    // 0x1406b71dd: add rdi, rcx
    rdi = t270;

    // 0x1406b71e0: imul rdi, qword ptr [rbp - 0x90]
    rdi = v7897;

    // 0x1406b71e8: sub rcx, rdi
    rcx = t271;

    // 0x1406b71f5: add r8, rcx
    r8 = t272;

    // 0x1406b71f8: imul r8, qword ptr [rbp - 0x108]
    r8 = t273;

    // 0x1406b7200: sub rcx, r8
    rcx = t274;

    // 0x1406b720d: add r9, rcx
    r9 = t275;

    // 0x1406b7210: imul r9, r10
    r9 = v7941;

    // 0x1406b7214: sub rcx, r9
    rcx = t276;

    // 0x1406b7221: add r10, rcx
    r10 = t277;

    // 0x1406b7224: imul r10, rbx
    r10 = t278;

    // 0x1406b7228: add rsi, qword ptr [rbp - 0x158]
    rsi = v3401;

    // 0x1406b7232: add rsi, rax
    rsi = t279;

    // 0x1406b7235: add rsi, rdi
    rsi = t280;

    // 0x1406b7238: add rsi, r8
    rsi = t281;

    // 0x1406b723b: add rsi, r9
    rsi = t282;

    // 0x1406b723e: add rsi, r10
    rsi = t283;

    // 0x1406b724b: add rcx, rsi
    rcx = t284;

    // 0x1406b724e: add rcx, qword ptr [rbp - 0x80]
    rcx = t285;

    // 0x1406b7259: pop rbp
    rbp = v2057;

    // 0x1403a0f81: mov rsp, r12
    rsp = v7332;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7347;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7360;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7373;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7386;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6790;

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
    rax = v7275;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7472;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7509;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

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
    rdi = v7654;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7803;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fc4a: mov rax, rcx
    rax = v8075;

    // 0x14000fc4d: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000fc57: mov r9, rdx
    r9 = v8131;

    // 0x14000fc5a: imul r9, r8
    r9 = t286;

    // 0x14000fc5e: mov r10, r9
    r10 = v8191;

    // 0x14000fc61: shr r10, 0x20
    r10 = t287;

    // 0x14000fc65: mov rcx, r9
    rcx = v8191;

    // 0x14000fc68: shr rcx, 0x3c
    rcx = t288;

    // 0x14000fc6c: shr r10, cl
    r10 = t289;

    // 0x14000fc6f: xor r10, r9
    r10 = t290;

    // 0x14000fc72: imul r10, r8
    r10 = t291;

    // 0x14000fc76: xor r10, rdx
    r10 = t292;

    // 0x14000fc79: mov bl, byte ptr [rax + 8]
    rbx = t293;

    // 0x14000fc7c: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000fc8f: imul rax, r10
    rax = t294;

    // 0x14000fc9d: xor rcx, rdx
    rcx = t295;

    // 0x14000fca0: xor rcx, rax
    rcx = t296;

    // 0x14000fcad: imul rax, r10
    rax = t297;

    // 0x14000fcb8: sub rdx, rax
    rdx = t298;

    // 0x14000fcbb: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t299;
    *(uint8_t*)0x7fff001fee4e = t300;
    *(uint8_t*)0x7fff001fee4d = t301;
    *(uint8_t*)0x7fff001fee4c = t302;
    *(uint8_t*)0x7fff001fee4b = t303;
    *(uint8_t*)0x7fff001fee4a = t304;
    *(uint8_t*)0x7fff001fee49 = t305;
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
    *(uint8_t*)0x7fff001fee77 = t306;
    *(uint8_t*)0x7fff001fee76 = t307;
    *(uint8_t*)0x7fff001fee75 = t308;
    *(uint8_t*)0x7fff001fee74 = t309;
    *(uint8_t*)0x7fff001fee73 = t310;
    *(uint8_t*)0x7fff001fee72 = t311;
    *(uint8_t*)0x7fff001fee71 = t312;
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
    *(uint8_t*)0x7fff001fee97 = t313;
    *(uint8_t*)0x7fff001fee96 = t314;
    *(uint8_t*)0x7fff001fee95 = t315;
    *(uint8_t*)0x7fff001fee94 = t316;
    *(uint8_t*)0x7fff001fee93 = t317;
    *(uint8_t*)0x7fff001fee92 = t318;
    *(uint8_t*)0x7fff001fee91 = t319;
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
    *(uint8_t*)0x7fff001feecf = t320;
    *(uint8_t*)0x7fff001feece = t321;
    *(uint8_t*)0x7fff001feecd = t322;
    *(uint8_t*)0x7fff001feecc = t323;
    *(uint8_t*)0x7fff001feecb = t324;
    *(uint8_t*)0x7fff001feeca = t325;
    *(uint8_t*)0x7fff001feec9 = t326;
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
    *(uint8_t*)0x7fff001fee27 = t327;
    *(uint8_t*)0x7fff001fee26 = t328;
    *(uint8_t*)0x7fff001fee25 = t329;
    *(uint8_t*)0x7fff001fee24 = t330;
    *(uint8_t*)0x7fff001fee23 = t331;
    *(uint8_t*)0x7fff001fee22 = t332;
    *(uint8_t*)0x7fff001fee21 = t333;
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
    *(uint8_t*)0x7fff001fef2f = t334;
    *(uint8_t*)0x7fff001fef2e = t335;
    *(uint8_t*)0x7fff001fef2d = t336;
    *(uint8_t*)0x7fff001fef2c = t337;
    *(uint8_t*)0x7fff001fef2b = t338;
    *(uint8_t*)0x7fff001fef2a = t339;
    *(uint8_t*)0x7fff001fef29 = t340;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t341;
    *(uint8_t*)0x7fff001fef3e = t342;
    *(uint8_t*)0x7fff001fef3d = t343;
    *(uint8_t*)0x7fff001fef3c = t344;
    *(uint8_t*)0x7fff001fef3b = t345;
    *(uint8_t*)0x7fff001fef3a = t346;
    *(uint8_t*)0x7fff001fef39 = t347;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t348;
    *(uint8_t*)0x7fff001fef46 = t349;
    *(uint8_t*)0x7fff001fef45 = t350;
    *(uint8_t*)0x7fff001fef44 = t351;
    *(uint8_t*)0x7fff001fef43 = t352;
    *(uint8_t*)0x7fff001fef42 = t353;
    *(uint8_t*)0x7fff001fef41 = t354;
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
    *(uint8_t*)0x7fff001fef67 = t355;
    *(uint8_t*)0x7fff001fef66 = t356;
    *(uint8_t*)0x7fff001fef65 = t357;
    *(uint8_t*)0x7fff001fef64 = t358;
    *(uint8_t*)0x7fff001fef63 = t359;
    *(uint8_t*)0x7fff001fef62 = t360;
    *(uint8_t*)0x7fff001fef61 = t361;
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
    *(uint8_t*)0x7fff001fef97 = t362;
    *(uint8_t*)0x7fff001fef96 = t363;
    *(uint8_t*)0x7fff001fef95 = t364;
    *(uint8_t*)0x7fff001fef94 = t365;
    *(uint8_t*)0x7fff001fef93 = t366;
    *(uint8_t*)0x7fff001fef92 = t367;
    *(uint8_t*)0x7fff001fef91 = t368;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t369;
    *(uint8_t*)0x7fff001fef9e = t370;
    *(uint8_t*)0x7fff001fef9d = t371;
    *(uint8_t*)0x7fff001fef9c = t372;
    *(uint8_t*)0x7fff001fef9b = t373;
    *(uint8_t*)0x7fff001fef9a = t374;
    *(uint8_t*)0x7fff001fef99 = t375;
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
    *(uint8_t*)0x7fff001fefb7 = t376;
    *(uint8_t*)0x7fff001fefb6 = t377;
    *(uint8_t*)0x7fff001fefb5 = t378;
    *(uint8_t*)0x7fff001fefb4 = t379;
    *(uint8_t*)0x7fff001fefb3 = t380;
    *(uint8_t*)0x7fff001fefb2 = t381;
    *(uint8_t*)0x7fff001fefb1 = t382;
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

    // 0x1403c9a64: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140140849: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14014085a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1406b619f: push rbp
    *(uint8_t*)0x7fff001fee37 = t355;
    *(uint8_t*)0x7fff001fee36 = t356;
    *(uint8_t*)0x7fff001fee35 = t357;
    *(uint8_t*)0x7fff001fee34 = t358;
    *(uint8_t*)0x7fff001fee33 = t359;
    *(uint8_t*)0x7fff001fee32 = t360;
    *(uint8_t*)0x7fff001fee31 = t361;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406b61bc: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x12c663a3f24b1e55;

    // 0x1406b61cf: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x12c663a3f24b1e56;

    // 0x1406b61fa: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2829;

    // 0x1406b6218: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3;
    *(uint64_t*)0x7fff001fece8 = v2883;

    // 0x1406b6236: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x951905bd07d10981;

    // 0x1406b6239: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1406b624a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x951905bd07d10982;

    // 0x1406b627e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x35dc3bded29b2034;

    // 0x1406b62ab: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2988;

    // 0x1406b62d3: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2827;

    // 0x1406b62e0: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x59;
    *(uint8_t*)0x7fff001fecf6 = 0xe0;
    *(uint8_t*)0x7fff001fecf5 = 0x34;
    *(uint8_t*)0x7fff001fecf4 = 0xb8;
    *(uint8_t*)0x7fff001fecf3 = 0x1f;
    *(uint8_t*)0x7fff001fecf2 = 0x84;
    *(uint8_t*)0x7fff001fecf1 = 0xd8;
    *(uint64_t*)0x7fff001fecf0 = v3108;

    // 0x1406b63b1: cmp rdi, rsi
    *(bytes<0>*)<sym> = v3308;

    // 0x1406b63bb: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406b63cf: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0xcd;
    *(uint8_t*)0x7fff001fece6 = 0xd3;
    *(uint8_t*)0x7fff001fece5 = 0x37;
    *(uint8_t*)0x7fff001fece4 = 0xc2;
    *(uint8_t*)0x7fff001fece3 = 0x31;
    *(uint8_t*)0x7fff001fece2 = 0x54;
    *(uint8_t*)0x7fff001fece1 = 0xb6;
    *(uint64_t*)0x7fff001fece0 = v3383;

    // 0x1406b63e2: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x3d;
    *(uint64_t*)0x7fff001fecd8 = v3401;

    // 0x1406b6440: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0xfc;
    *(uint64_t*)0x7fff001fed00 = v3521;

    // 0x1406b64f8: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3167;

    // 0x1406b656f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb7ea735a4ada5198;

    // 0x1406b657d: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x1406b65ab: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3954;

    // 0x1406b661a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t383;
    *(uint8_t*)0x7fff001fed16 = t384;
    *(uint8_t*)0x7fff001fed15 = t385;
    *(uint8_t*)0x7fff001fed14 = t386;
    *(uint8_t*)0x7fff001fed13 = t387;
    *(uint8_t*)0x7fff001fed12 = t388;
    *(uint8_t*)0x7fff001fed11 = t389;
    *(uint64_t*)0x7fff001fed10 = v4083;

    // 0x1406b663b: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t390;
    *(uint8_t*)0x7fff001fee0e = t391;
    *(uint8_t*)0x7fff001fee0d = t392;
    *(uint8_t*)0x7fff001fee0c = t393;
    *(uint8_t*)0x7fff001fee0b = t394;
    *(uint8_t*)0x7fff001fee0a = t395;
    *(uint8_t*)0x7fff001fee09 = t396;
    *(uint64_t*)0x7fff001fee08 = v3916;

    // 0x1406b6667: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t397;
    *(uint8_t*)0x7fff001fed0e = t398;
    *(uint8_t*)0x7fff001fed0d = t399;
    *(uint8_t*)0x7fff001fed0c = t400;
    *(uint8_t*)0x7fff001fed0b = t401;
    *(uint8_t*)0x7fff001fed0a = t402;
    *(uint8_t*)0x7fff001fed09 = t403;
    *(uint64_t*)0x7fff001fed08 = v4176;

    // 0x1406b6688: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t404;
    *(uint8_t*)0x7fff001fed1e = t405;
    *(uint8_t*)0x7fff001fed1d = t406;
    *(uint8_t*)0x7fff001fed1c = t407;
    *(uint8_t*)0x7fff001fed1b = t408;
    *(uint8_t*)0x7fff001fed1a = t409;
    *(uint8_t*)0x7fff001fed19 = t410;
    *(uint64_t*)0x7fff001fed18 = v4216;

    // 0x1406b6693: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0xbd;
    *(uint8_t*)0x7fff001fedee = 0xa7;
    *(uint8_t*)0x7fff001feded = 0x28;
    *(uint8_t*)0x7fff001fedec = 0xfa;
    *(uint8_t*)0x7fff001fedeb = 0xea;
    *(uint8_t*)0x7fff001fedea = 0x33;
    *(uint8_t*)0x7fff001fede9 = 0xa1;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x1406b669c: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xaa;

    // 0x1406b66a4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4266;

    // 0x1406b66f3: and r11d, r13d
    *(bytes<0>*)<sym> = t411;

    // 0x1406b66f6: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t412;
    *(uint8_t*)0x7fff001fed9e = t413;
    *(uint8_t*)0x7fff001fed9d = t414;
    *(uint8_t*)0x7fff001fed9c = t415;
    *(uint8_t*)0x7fff001fed9b = t416;
    *(uint8_t*)0x7fff001fed9a = t417;
    *(uint8_t*)0x7fff001fed99 = t418;
    *(uint64_t*)0x7fff001fed98 = v4366;

    // 0x1406b6707: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = t419;
    *(uint8_t*)0x7fff001fecfe = t420;
    *(uint8_t*)0x7fff001fecfd = t421;
    *(uint8_t*)0x7fff001fecfc = t422;
    *(uint8_t*)0x7fff001fecfb = t423;
    *(uint8_t*)0x7fff001fecfa = t424;
    *(uint8_t*)0x7fff001fecf9 = t425;
    *(uint64_t*)0x7fff001fecf8 = v4395;

    // 0x1406b6834: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4737;

    // 0x1406b686e: and r12d, r8d
    *(bytes<0>*)<sym> = t426;

    // 0x1406b6975: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t427;
    *(uint8_t*)0x7fff001fed2e = t428;
    *(uint8_t*)0x7fff001fed2d = t429;
    *(uint8_t*)0x7fff001fed2c = t430;
    *(uint8_t*)0x7fff001fed2b = t431;
    *(uint8_t*)0x7fff001fed2a = t432;
    *(uint8_t*)0x7fff001fed29 = t433;
    *(uint64_t*)0x7fff001fed28 = v4811;

    // 0x1406b699e: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5167;

    // 0x1406b69b1: and ecx, r14d
    *(bytes<0>*)<sym> = t434;

    // 0x1406b6a06: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x6e;
    *(uint8_t*)0x7fff001fed26 = 0xbc;
    *(uint8_t*)0x7fff001fed25 = 0xc5;
    *(uint8_t*)0x7fff001fed24 = 0x1b;
    *(uint8_t*)0x7fff001fed23 = 0xd2;
    *(uint8_t*)0x7fff001fed22 = 0xfe;
    *(uint8_t*)0x7fff001fed21 = 0x2;
    *(uint64_t*)0x7fff001fed20 = v5307;

    // 0x1406b6a2a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t435;
    *(uint8_t*)0x7fff001fedb6 = t436;
    *(uint8_t*)0x7fff001fedb5 = t437;
    *(uint8_t*)0x7fff001fedb4 = t438;
    *(uint8_t*)0x7fff001fedb3 = t439;
    *(uint8_t*)0x7fff001fedb2 = t440;
    *(uint8_t*)0x7fff001fedb1 = t441;
    *(uint64_t*)0x7fff001fedb0 = v5352;

    // 0x1406b6a75: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x69;
    *(uint8_t*)0x7fff001fed3e = 0xdd;
    *(uint8_t*)0x7fff001fed3d = 0x28;
    *(uint8_t*)0x7fff001fed3c = 0xc6;
    *(uint8_t*)0x7fff001fed3b = 0x96;
    *(uint8_t*)0x7fff001fed3a = 0x84;
    *(uint8_t*)0x7fff001fed39 = 0x9d;
    *(uint64_t*)0x7fff001fed38 = v5416;

    // 0x1406b6aa3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t442;
    *(uint8_t*)0x7fff001fee1e = t443;
    *(uint8_t*)0x7fff001fee1d = t444;
    *(uint8_t*)0x7fff001fee1c = t445;
    *(uint8_t*)0x7fff001fee1b = t446;
    *(uint8_t*)0x7fff001fee1a = t447;
    *(uint8_t*)0x7fff001fee19 = t448;
    *(uint64_t*)0x7fff001fee18 = v5466;

    // 0x1406b6abb: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x73;
    *(uint8_t*)0x7fff001fed46 = 0x92;
    *(uint8_t*)0x7fff001fed45 = 0x8a;
    *(uint8_t*)0x7fff001fed44 = 0x6b;
    *(uint8_t*)0x7fff001fed43 = 0xdd;
    *(uint8_t*)0x7fff001fed42 = 0xd2;
    *(uint8_t*)0x7fff001fed41 = 0x9d;
    *(uint64_t*)0x7fff001fed40 = v5388;

    // 0x1406b6adf: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t449;
    *(uint8_t*)0x7fff001fed4e = t450;
    *(uint8_t*)0x7fff001fed4d = t451;
    *(uint8_t*)0x7fff001fed4c = t452;
    *(uint8_t*)0x7fff001fed4b = t453;
    *(uint8_t*)0x7fff001fed4a = t454;
    *(uint8_t*)0x7fff001fed49 = t455;
    *(uint64_t*)0x7fff001fed48 = v5544;

    // 0x1406b6afa: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t456;
    *(uint8_t*)0x7fff001fedde = t457;
    *(uint8_t*)0x7fff001feddd = t458;
    *(uint8_t*)0x7fff001feddc = t459;
    *(uint8_t*)0x7fff001feddb = t460;
    *(uint8_t*)0x7fff001fedda = t461;
    *(uint8_t*)0x7fff001fedd9 = t462;
    *(uint64_t*)0x7fff001fedd8 = v5587;

    // 0x1406b6b17: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x99;
    *(uint8_t*)0x7fff001fed36 = 0x85;
    *(uint8_t*)0x7fff001fed35 = 0xe8;
    *(uint8_t*)0x7fff001fed34 = 0x19;
    *(uint8_t*)0x7fff001fed33 = 0x51;
    *(uint8_t*)0x7fff001fed32 = 0x2c;
    *(uint8_t*)0x7fff001fed31 = 0xec;
    *(uint64_t*)0x7fff001fed30 = v5637;

    // 0x1406b6b3f: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t463;
    *(uint8_t*)0x7fff001fedbe = t464;
    *(uint8_t*)0x7fff001fedbd = t465;
    *(uint8_t*)0x7fff001fedbc = t466;
    *(uint8_t*)0x7fff001fedbb = t467;
    *(uint8_t*)0x7fff001fedba = t468;
    *(uint8_t*)0x7fff001fedb9 = t469;
    *(uint64_t*)0x7fff001fedb8 = v5350;

    // 0x1406b6b4a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t470;
    *(uint8_t*)0x7fff001fed56 = t471;
    *(uint8_t*)0x7fff001fed55 = t472;
    *(uint8_t*)0x7fff001fed54 = t473;
    *(uint8_t*)0x7fff001fed53 = t474;
    *(uint8_t*)0x7fff001fed52 = t475;
    *(uint8_t*)0x7fff001fed51 = t476;
    *(uint64_t*)0x7fff001fed50 = v5719;

    // 0x1406b6b5e: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t477;
    *(uint8_t*)0x7fff001fedce = t478;
    *(uint8_t*)0x7fff001fedcd = t479;
    *(uint8_t*)0x7fff001fedcc = t480;
    *(uint8_t*)0x7fff001fedcb = t481;
    *(uint8_t*)0x7fff001fedca = t482;
    *(uint8_t*)0x7fff001fedc9 = t483;
    *(uint64_t*)0x7fff001fedc8 = v4445;

    // 0x1406b6ba3: and edi, 0x661bbca
    *(bytes<0>*)<sym> = t484;

    // 0x1406b6bae: cmp rcx, rsi
    *(bytes<0>*)<sym> = t485;

    // 0x1406b6bb4: or ebx, edi
    *(bytes<0>*)<sym> = t486;

    // 0x1406b6bb6: cmp rsi, rdx
    *(bytes<0>*)<sym> = t487;

    // 0x1406b6bb9: adc r8d, 0
    *(bytes<0>*)<sym> = t488;

    // 0x1406b6bbd: sub r8d, ebx
    *(bytes<0>*)<sym> = t489;

    // 0x1406b6bc0: add r8d, 0x2330dde5
    *(bytes<0>*)<sym> = t490;

    // 0x1406b6bce: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t491;
    *(uint8_t*)0x7fff001fed5e = t492;
    *(uint8_t*)0x7fff001fed5d = t493;
    *(uint8_t*)0x7fff001fed5c = t494;
    *(uint8_t*)0x7fff001fed5b = t495;
    *(uint8_t*)0x7fff001fed5a = t496;
    *(uint8_t*)0x7fff001fed59 = t497;
    *(uint64_t*)0x7fff001fed58 = v5907;

    // 0x1406b6bd8: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t498;
    *(uint8_t*)0x7fff001fed66 = t499;
    *(uint8_t*)0x7fff001fed65 = t500;
    *(uint8_t*)0x7fff001fed64 = t501;
    *(uint8_t*)0x7fff001fed63 = t502;
    *(uint8_t*)0x7fff001fed62 = t503;
    *(uint8_t*)0x7fff001fed61 = t504;
    *(uint64_t*)0x7fff001fed60 = v5784;

    // 0x1406b6bf9: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t505;
    *(uint8_t*)0x7fff001fed76 = t506;
    *(uint8_t*)0x7fff001fed75 = t507;
    *(uint8_t*)0x7fff001fed74 = t508;
    *(uint8_t*)0x7fff001fed73 = t509;
    *(uint8_t*)0x7fff001fed72 = t510;
    *(uint8_t*)0x7fff001fed71 = t511;
    *(uint64_t*)0x7fff001fed70 = v5990;

    // 0x1406b6c06: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t512;
    *(uint8_t*)0x7fff001fedd6 = t513;
    *(uint8_t*)0x7fff001fedd5 = t514;
    *(uint8_t*)0x7fff001fedd4 = t515;
    *(uint8_t*)0x7fff001fedd3 = t516;
    *(uint8_t*)0x7fff001fedd2 = t517;
    *(uint8_t*)0x7fff001fedd1 = t518;
    *(uint64_t*)0x7fff001fedd0 = v6010;

    // 0x1406b6c11: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t519;
    *(uint8_t*)0x7fff001fed6e = t520;
    *(uint8_t*)0x7fff001fed6d = t521;
    *(uint8_t*)0x7fff001fed6c = t522;
    *(uint8_t*)0x7fff001fed6b = t523;
    *(uint8_t*)0x7fff001fed6a = t524;
    *(uint8_t*)0x7fff001fed69 = t525;
    *(uint64_t*)0x7fff001fed68 = v6032;

    // 0x1406b6c33: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6062;

    // 0x1406b6c68: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6135;

    // 0x1406b6cd3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6259;

    // 0x1406b6ce7: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t526;
    *(uint8_t*)0x7fff001fede6 = t527;
    *(uint8_t*)0x7fff001fede5 = t528;
    *(uint8_t*)0x7fff001fede4 = t529;
    *(uint8_t*)0x7fff001fede3 = t530;
    *(uint8_t*)0x7fff001fede2 = t531;
    *(uint8_t*)0x7fff001fede1 = t532;
    *(uint64_t*)0x7fff001fede0 = v6291;

    // 0x1406b6cf2: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t533;
    *(uint8_t*)0x7fff001fee26 = t534;
    *(uint8_t*)0x7fff001fee25 = t535;
    *(uint8_t*)0x7fff001fee24 = t536;
    *(uint8_t*)0x7fff001fee23 = t537;
    *(uint8_t*)0x7fff001fee22 = t538;
    *(uint8_t*)0x7fff001fee21 = t539;
    *(uint64_t*)0x7fff001fee20 = v6306;

    // 0x1406b6d16: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t540;
    *(uint8_t*)0x7fff001fed7e = t541;
    *(uint8_t*)0x7fff001fed7d = t542;
    *(uint8_t*)0x7fff001fed7c = t543;
    *(uint8_t*)0x7fff001fed7b = t544;
    *(uint8_t*)0x7fff001fed7a = t545;
    *(uint8_t*)0x7fff001fed79 = t546;
    *(uint64_t*)0x7fff001fed78 = v6363;

    // 0x1406b6d20: cmp r10, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406b6d55: cmp qword ptr [rbp - 0xa8], r12
    *(bytes<0>*)<sym> = v6135;

    // 0x1406b6d6a: cmp rdi, r12
    *(bytes<0>*)<sym> = v6209;

    // 0x1406b6d7b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t547;
    *(uint8_t*)0x7fff001fedfe = t548;
    *(uint8_t*)0x7fff001fedfd = t549;
    *(uint8_t*)0x7fff001fedfc = t550;
    *(uint8_t*)0x7fff001fedfb = t551;
    *(uint8_t*)0x7fff001fedfa = t552;
    *(uint8_t*)0x7fff001fedf9 = t553;
    *(uint64_t*)0x7fff001fedf8 = v6519;

    // 0x1406b6d91: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff03f = t554;
    *(uint8_t*)0x7fff001ff03e = t555;
    *(uint8_t*)0x7fff001ff03d = t556;
    *(uint8_t*)0x7fff001ff03c = t557;
    *(uint8_t*)0x7fff001ff03b = t558;
    *(uint8_t*)0x7fff001ff03a = t559;
    *(uint8_t*)0x7fff001ff039 = t560;
    *(uint64_t*)0x7fff001ff038 = v6536;

    // 0x1406b6daf: cmp r13, qword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = v6277;

    // 0x1406b6dd0: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfc;
    *(uint64_t*)0x7fff001ff008 = v6613;

    // 0x1406b6e35: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t561;
    *(uint8_t*)0x7fff001fee0e = t562;
    *(uint8_t*)0x7fff001fee0d = t563;
    *(uint8_t*)0x7fff001fee0c = t564;
    *(uint8_t*)0x7fff001fee0b = t565;
    *(uint8_t*)0x7fff001fee0a = t566;
    *(uint8_t*)0x7fff001fee09 = t567;
    *(uint64_t*)0x7fff001fee08 = v6753;

    // 0x1406b6f2a: cmp rdi, r12
    *(bytes<0>*)<sym> = v6845;

    // 0x1406b6f30: cmp rsi, r12
    *(bytes<0>*)<sym> = v6887;

    // 0x1406b6f54: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406b6f67: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406b7009: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t568;
    *(uint8_t*)0x7fff001fee46 = t569;
    *(uint8_t*)0x7fff001fee45 = t570;
    *(uint8_t*)0x7fff001fee44 = t571;
    *(uint8_t*)0x7fff001fee43 = t572;
    *(uint8_t*)0x7fff001fee42 = t573;
    *(uint8_t*)0x7fff001fee41 = t574;
    *(uint64_t*)0x7fff001fee40 = v7334;

    // 0x1406b7014: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t575;
    *(uint8_t*)0x7fff001fee4e = t576;
    *(uint8_t*)0x7fff001fee4d = t577;
    *(uint8_t*)0x7fff001fee4c = t578;
    *(uint8_t*)0x7fff001fee4b = t579;
    *(uint8_t*)0x7fff001fee4a = t580;
    *(uint8_t*)0x7fff001fee49 = t581;
    *(uint64_t*)0x7fff001fee48 = v7347;

    // 0x1406b7020: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t582;
    *(uint8_t*)0x7fff001fee76 = t583;
    *(uint8_t*)0x7fff001fee75 = t584;
    *(uint8_t*)0x7fff001fee74 = t585;
    *(uint8_t*)0x7fff001fee73 = t586;
    *(uint8_t*)0x7fff001fee72 = t587;
    *(uint8_t*)0x7fff001fee71 = t588;
    *(uint64_t*)0x7fff001fee70 = v7360;

    // 0x1406b702c: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t589;
    *(uint8_t*)0x7fff001fee8e = t590;
    *(uint8_t*)0x7fff001fee8d = t591;
    *(uint8_t*)0x7fff001fee8c = t592;
    *(uint8_t*)0x7fff001fee8b = t593;
    *(uint8_t*)0x7fff001fee8a = t594;
    *(uint8_t*)0x7fff001fee89 = t595;
    *(uint64_t*)0x7fff001fee88 = v7373;

    // 0x1406b7035: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t596;
    *(uint8_t*)0x7fff001fee96 = t597;
    *(uint8_t*)0x7fff001fee95 = t598;
    *(uint8_t*)0x7fff001fee94 = t599;
    *(uint8_t*)0x7fff001fee93 = t600;
    *(uint8_t*)0x7fff001fee92 = t601;
    *(uint8_t*)0x7fff001fee91 = t602;
    *(uint64_t*)0x7fff001fee90 = v7386;

    // 0x1406b703a: mov qword ptr [r12 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t603;
    *(uint8_t*)0x7fff001feece = t604;
    *(uint8_t*)0x7fff001feecd = t605;
    *(uint8_t*)0x7fff001feecc = t606;
    *(uint8_t*)0x7fff001feecb = t607;
    *(uint8_t*)0x7fff001feeca = t608;
    *(uint8_t*)0x7fff001feec9 = t609;
    *(uint64_t*)0x7fff001feec8 = v6790;

    // 0x1406b7042: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t610;
    *(uint8_t*)0x7fff001fef36 = t611;
    *(uint8_t*)0x7fff001fef35 = t612;
    *(uint8_t*)0x7fff001fef34 = t613;
    *(uint8_t*)0x7fff001fef33 = t614;
    *(uint8_t*)0x7fff001fef32 = t615;
    *(uint8_t*)0x7fff001fef31 = t616;
    *(uint64_t*)0x7fff001fef30 = v7275;

    // 0x1406b7067: movzx ecx, cl
    *(bytes<0>*)<sym> = t617;
    *(bytes<0>*)<sym> = t618;

    // 0x1406b7078: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t619;
    *(uint8_t*)0x7fff001fef3e = t620;
    *(uint8_t*)0x7fff001fef3d = t621;
    *(uint8_t*)0x7fff001fef3c = t622;
    *(uint8_t*)0x7fff001fef3b = t623;
    *(uint8_t*)0x7fff001fef3a = t624;
    *(uint8_t*)0x7fff001fef39 = t625;
    *(uint64_t*)0x7fff001fef38 = v7472;

    // 0x1406b709b: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t626;
    *(uint8_t*)0x7fff001fef46 = t627;
    *(uint8_t*)0x7fff001fef45 = t628;
    *(uint8_t*)0x7fff001fef44 = t629;
    *(uint8_t*)0x7fff001fef43 = t630;
    *(uint8_t*)0x7fff001fef42 = t631;
    *(uint8_t*)0x7fff001fef41 = t632;
    *(uint64_t*)0x7fff001fef40 = v7509;

    // 0x1406b7125: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t633;
    *(uint8_t*)0x7fff001fef9e = t634;
    *(uint8_t*)0x7fff001fef9d = t635;
    *(uint8_t*)0x7fff001fef9c = t636;
    *(uint8_t*)0x7fff001fef9b = t637;
    *(uint8_t*)0x7fff001fef9a = t638;
    *(uint8_t*)0x7fff001fef99 = t639;
    *(uint64_t*)0x7fff001fef98 = v7654;

    // 0x1406b717b: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t640;
    *(uint8_t*)0x7fff001fefb6 = t641;
    *(uint8_t*)0x7fff001fefb5 = t642;
    *(uint8_t*)0x7fff001fefb4 = t643;
    *(uint8_t*)0x7fff001fefb3 = t644;
    *(uint8_t*)0x7fff001fefb2 = t645;
    *(uint8_t*)0x7fff001fefb1 = t646;
    *(uint64_t*)0x7fff001fefb0 = v7803;

    // 0x1406b719b: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t647;
    *(uint8_t*)0x7fff001fefde = t648;
    *(uint8_t*)0x7fff001fefdd = t649;
    *(uint8_t*)0x7fff001fefdc = t650;
    *(uint8_t*)0x7fff001fefdb = t651;
    *(uint8_t*)0x7fff001fefda = t652;
    *(uint8_t*)0x7fff001fefd9 = t653;
    *(uint64_t*)0x7fff001fefd8 = v7832;

    // 0x1403a0f84: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf;
    *(uint64_t*)0x7fff001fee38 = 0x1403a0f89;

    // 0x1403a0f91: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf;
    *(uint64_t*)0x7fff001feff8 = 0x1403a0f95;

    // 0x14000fc44: push rsi
    *(uint8_t*)0x7fff001feff7 = t654;
    *(uint8_t*)0x7fff001feff6 = t655;
    *(uint8_t*)0x7fff001feff5 = t656;
    *(uint8_t*)0x7fff001feff4 = t657;
    *(uint8_t*)0x7fff001feff3 = t658;
    *(uint8_t*)0x7fff001feff2 = t659;
    *(uint8_t*)0x7fff001feff1 = t660;
    *(uint64_t*)0x7fff001feff0 = v8095;

    // 0x14000fc45: push rbx
    *(uint8_t*)0x7fff001fefef = t661;
    *(uint8_t*)0x7fff001fefee = t662;
    *(uint8_t*)0x7fff001fefed = t663;
    *(uint8_t*)0x7fff001fefec = t664;
    *(uint8_t*)0x7fff001fefeb = t665;
    *(uint8_t*)0x7fff001fefea = t666;
    *(uint8_t*)0x7fff001fefe9 = t667;
    *(uint64_t*)0x7fff001fefe8 = v8125;

    // 0x14000fcbb: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xfc;
    *(uint64_t*)0x7fff001fefb8 = 0x14000fcbd;

    // 0xc232019a3b851e13: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t668;
    *(uint8_t*)0xf1b073622115a552 = t668;

    // 0xc232019a3b851e15: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t669;
    *(uint8_t*)0xf1b073622115a552 = t669;

    // 0xc232019a3b851e17: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t670;
    *(uint8_t*)0xf1b073622115a552 = t670;

    // 0xc232019a3b851e19: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t671;
    *(uint8_t*)0xf1b073622115a552 = t671;

    // 0xc232019a3b851e1b: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t672;
    *(uint8_t*)0xf1b073622115a552 = t672;

    // 0xc232019a3b851e1d: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t673;
    *(uint8_t*)0xf1b073622115a552 = t673;

    // 0xc232019a3b851e1f: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t674;
    *(uint8_t*)0xf1b073622115a552 = t674;

    // 0xc232019a3b851e21: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t675;
    *(uint8_t*)0xf1b073622115a552 = t675;

    // 0xc232019a3b851e23: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t676;
    *(uint8_t*)0xf1b073622115a552 = t676;

    // 0xc232019a3b851e25: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t677;
    *(uint8_t*)0xf1b073622115a552 = t677;

    // 0xc232019a3b851e27: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t678;
    *(uint8_t*)0xf1b073622115a552 = t678;

    // 0xc232019a3b851e29: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t679;
    *(uint8_t*)0xf1b073622115a552 = t679;

    // 0xc232019a3b851e2b: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t680;
    *(uint8_t*)0xf1b073622115a552 = t680;

    // 0xc232019a3b851e2d: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t681;
    *(uint8_t*)0xf1b073622115a552 = t681;

    // 0xc232019a3b851e2f: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t682;
    *(uint8_t*)0xf1b073622115a552 = t682;

    // 0xc232019a3b851e31: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t683;
    *(uint8_t*)0xf1b073622115a552 = t683;

    // 0xc232019a3b851e33: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t684;
    *(uint8_t*)0xf1b073622115a552 = t684;

    // 0xc232019a3b851e35: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t685;
    *(uint8_t*)0xf1b073622115a552 = t685;

    // 0xc232019a3b851e37: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t686;
    *(uint8_t*)0xf1b073622115a552 = t686;

    // 0xc232019a3b851e39: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t687;
    *(uint8_t*)0xf1b073622115a552 = t687;

    // 0xc232019a3b851e3b: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t688;
    *(uint8_t*)0xf1b073622115a552 = t688;

    // 0xc232019a3b851e3d: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t689;
    *(uint8_t*)0xf1b073622115a552 = t689;

    // 0xc232019a3b851e3f: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t690;
    *(uint8_t*)0xf1b073622115a552 = t690;

    // 0xc232019a3b851e41: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t691;
    *(uint8_t*)0xf1b073622115a552 = t691;

    // 0xc232019a3b851e43: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t692;
    *(uint8_t*)0xf1b073622115a552 = t692;

    // 0xc232019a3b851e45: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t693;
    *(uint8_t*)0xf1b073622115a552 = t693;

    // 0xc232019a3b851e47: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t694;
    *(uint8_t*)0xf1b073622115a552 = t694;

    // 0xc232019a3b851e49: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t695;
    *(uint8_t*)0xf1b073622115a552 = t695;

    // 0xc232019a3b851e4b: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t696;
    *(uint8_t*)0xf1b073622115a552 = t696;

    // 0xc232019a3b851e4d: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t697;
    *(uint8_t*)0xf1b073622115a552 = t697;

    // 0xc232019a3b851e4f: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t698;
    *(uint8_t*)0xf1b073622115a552 = t698;

    // 0xc232019a3b851e51: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t699;
    *(uint8_t*)0xf1b073622115a552 = t699;

    // 0xc232019a3b851e53: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t700;
    *(uint8_t*)0xf1b073622115a552 = t700;

    // 0xc232019a3b851e55: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t701;
    *(uint8_t*)0xf1b073622115a552 = t701;

    // 0xc232019a3b851e57: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t702;
    *(uint8_t*)0xf1b073622115a552 = t702;

    // 0xc232019a3b851e59: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t703;
    *(uint8_t*)0xf1b073622115a552 = t703;

    // 0xc232019a3b851e5b: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t704;
    *(uint8_t*)0xf1b073622115a552 = t704;

    // 0xc232019a3b851e5d: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t705;
    *(uint8_t*)0xf1b073622115a552 = t705;

    // 0xc232019a3b851e5f: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t706;
    *(uint8_t*)0xf1b073622115a552 = t706;

    // 0xc232019a3b851e61: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t707;
    *(uint8_t*)0xf1b073622115a552 = t707;

    // 0xc232019a3b851e63: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t708;
    *(uint8_t*)0xf1b073622115a552 = t708;

    // 0xc232019a3b851e65: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t709;
    *(uint8_t*)0xf1b073622115a552 = t709;

    // 0xc232019a3b851e67: add byte ptr [rax], al
    *(uint8_t*)0xf1b073622115a552 = t710;
    *(uint8_t*)0xf1b073622115a552 = t710;
```
