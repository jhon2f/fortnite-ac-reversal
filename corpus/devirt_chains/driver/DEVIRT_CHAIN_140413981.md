# Devirtualized pseudocode — chain driver_140413981

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140413981` |
| seed | `0x5a537ad26e324fee` |
| insns_emulated | `3513` |
| expected_insns | `843` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x30517eb8e4477d9e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 801 |
| raw mem_writes | 6247 |
| stmts after lifting | 1916 |
| constant-only writes before fold | 952 |
| constant-only writes after fold  | 952 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 443 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x30517eb8e447693e
   rcx = 0x140331f08
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x30517eb8e4477da0
```

## CSE common sub-expressions

```
    t1 = (v4060 ^ v4058)
    t2 = (v4062 * v4058)
    t3 = (v4073 >> 0x3c)
    t4 = (v4082 >> 0x20)
    t5 = (v4084 >> (zext<64>(extract<7:0>(v4075)) & 0x3f))
    t6 = (v4091 ^ v4069)
    t7 = (v4107 ^ v4105)
    t8 = (v4109 * v4105)
    t9 = (v4120 >> 0x3c)
   t10 = (v4129 >> 0x20)
   t11 = (v4131 >> (zext<64>(extract<7:0>(v4122)) & 0x3f))
   t12 = (v4098 * v4058)
   t13 = (v4138 ^ v4116)
   t14 = (v4149 * v4105)
   t15 = (v4145 ^ v4156)
   t16 = (v4169 ^ v4167)
   t17 = (v4171 * v4167)
   t18 = (v4182 >> 0x3c)
   t19 = (v4191 >> 0x20)
   t20 = (v4193 >> (zext<64>(extract<7:0>(v4184)) & 0x3f))
   t21 = (v4207 ^ v4160)
   t22 = (v4200 ^ v4178)
   t23 = (v4229 * v4167)
   t24 = (v4236 ^ v4156)
   t25 = (v4258 ^ v4240)
   t26 = (v4282 ^ v4280)
   t27 = (v4284 * v4280)
   t28 = (v4295 >> 0x3c)
   t29 = (v4304 >> 0x20)
   t30 = (v4306 >> (zext<64>(extract<7:0>(v4297)) & 0x3f))
   t31 = (v4313 ^ v4291)
   t32 = (v4320 * v4280)
   t33 = (v4327 ^ v4156)
   t34 = (v4338 ^ v4331)
   t35 = (v4367 | v4216)
   t36 = (v4369 | v4340)
   t37 = concat(0x0, ((v4388 == 1) ? 0x1 : 0x0))
   t38 = (v4398 ^ v4396)
   t39 = (v4400 * v4396)
   t40 = (v4411 >> 0x3c)
   t41 = (v4420 >> 0x20)
   t42 = (v4422 >> (zext<64>(extract<7:0>(v4413)) & 0x3f))
   t43 = zext<?>(v4436)
   t44 = (v4429 ^ v4407)
   t45 = (v4457 * v4396)
   t46 = (v4470 ^ v4468)
   t47 = (v4472 * v4468)
   t48 = (v4483 >> 0x3c)
   t49 = (v4492 >> 0x20)
   t50 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t51 = (v4501 ^ v4479)
   t52 = (v4508 * v4468)
   t53 = (v4464 ^ v4515)
   t54 = (v4528 ^ v4526)
   t55 = (v4541 * v4526)
   t56 = (v4552 >> 0x3c)
   t57 = (v4561 >> 0x20)
   t58 = (v4563 >> (zext<64>(extract<7:0>(v4554)) & 0x3f))
   t59 = (v4577 ^ v4519)
   t60 = (v4570 ^ v4548)
   t61 = (v4586 * v4526)
   t62 = (v4593 ^ v4515)
   t63 = (v4604 ^ v4597)
   t64 = (v4606 | v4579)
   t65 = concat(extract<63:8>(v4624), ((v4629 == 1) ? 0x1 : 0x0))
   t66 = concat(extract<63:8>(v4624), (((v4629 == 1) ? 0x1 : 0x0) & 0x1))
   t67 = (v4642 ^ v4640)
   t68 = (v4644 * v4640)
   t69 = (v4655 >> 0x3c)
   t70 = (v4664 >> 0x20)
   t71 = (v4666 >> (zext<64>(extract<7:0>(v4657)) & 0x3f))
   t72 = (v4673 ^ v4651)
   t73 = (v4680 * v4640)
   t74 = (v4687 ^ v4515)
   t75 = concat(0x0, ((v4706 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v4713)
   t77 = zext<?>(v4716)
   t78 = (v4748 | v4444)
   t79 = (v4800 | v4818)
   t80 = (v4838 | v4717)
   t81 = (v4858 * v4840)
   t82 = (v4864 + v4860)
   t83 = (v4874 * v4840)
   t84 = (v4880 + v4876)
   t85 = (v4890 * v4840)
   t86 = (v4900 ^ v4896)
   t87 = (v4902 * v4896)
   t88 = (v4913 >> 0x3c)
   t89 = (v4922 >> 0x20)
   t90 = (v4924 >> (zext<64>(extract<7:0>(v4915)) & 0x3f))
   t91 = (v4938 + v4892)
   t92 = (v4931 ^ v4909)
   t93 = (v4948 * v4896)
   t94 = (v4963 ^ v4961)
   t95 = (v4965 * v4961)
   t96 = (v4976 >> 0x3c)
   t97 = (v4985 >> 0x20)
   t98 = (v4987 >> (zext<64>(extract<7:0>(v4978)) & 0x3f))
   t99 = (v5003 ^ v5001)
  t100 = (v5005 * v5001)
  t101 = (v5016 >> 0x3c)
  t102 = (v5025 >> 0x20)
  t103 = (v5027 >> (zext<64>(extract<7:0>(v5018)) & 0x3f))
  t104 = (v4994 ^ v4972)
  t105 = (v5041 * v4961)
  t106 = (v5034 ^ v5012)
  t107 = (v5052 * v5001)
  t108 = (v5059 ^ v5048)
  t109 = (v5070 ^ v5063)
  t110 = (v5081 ^ v5079)
  t111 = (v5083 * v5079)
  t112 = (v5094 >> 0x3c)
  t113 = (v5103 >> 0x20)
  t114 = (v5105 >> (zext<64>(extract<7:0>(v5096)) & 0x3f))
  t115 = (v5112 ^ v5090)
  t116 = (v5119 * v5079)
  t117 = (v5126 ^ v5048)
  t118 = (v5137 ^ v5130)
  t119 = (v4866 * v2050)
  t120 = (v4882 * v2057)
  t121 = (v4940 * v2403)
  t122 = (v4959 ^ v5048)
  t123 = (v5211 + v5193)
  t124 = (v5139 | v5072)
  t125 = concat(0x0, ((v5233 == 1) ? 0x1 : 0x0))
  t126 = (v5239 ^ v5237)
  t127 = (v5254 * v5237)
  t128 = (v5265 >> 0x3c)
  t129 = (v5274 >> 0x20)
  t130 = (v5276 >> (zext<64>(extract<7:0>(v5267)) & 0x3f))
  t131 = (v5283 ^ v5261)
  t132 = (v5290 * v5237)
  t133 = (v5297 ^ v5048)
  t134 = concat(0x0, ((v5323 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v5367)
  t136 = (v5213 * v5368)
  t137 = (v5430 - v5404)
  t138 = (v5440 + v5404)
  t139 = (v5452 - v5444)
  t140 = (v5462 + v5454)
  t141 = (v5500 ^ v5498)
  t142 = (v5502 * v5498)
  t143 = (v5513 >> 0x3c)
  t144 = (v5522 >> 0x20)
  t145 = (v5524 >> (zext<64>(extract<7:0>(v5515)) & 0x3f))
  t146 = (v5531 ^ v5509)
  t147 = (v5538 * v5498)
  t148 = (v5545 ^ v4156)
  t149 = (v5556 - v5490)
  t150 = (v5558 + 0x336e2)
  t151 = (v5578 - v5490)
  t152 = (v5580 - v5574)
  t153 = (v5596 + v5588)
  t154 = (v5610 ^ v5606)
  t155 = (v5612 * v5606)
  t156 = (v5623 >> 0x3c)
  t157 = (v5632 >> 0x20)
  t158 = (v5634 >> (zext<64>(extract<7:0>(v5625)) & 0x3f))
  t159 = (v5641 ^ v5619)
  t160 = (v5648 * v5606)
  t161 = (v5655 ^ v4515)
  t162 = (v5598 * v5666)
  t163 = (v5574 + v5668)
  t164 = (v5672 + v5490)
  t165 = (v5682 - v5490)
  t166 = (v5684 - v5574)
  t167 = (v5692 - v5668)
  t168 = (v5708 - v5674)
  t169 = (v5700 - v5718)
  t170 = (v5730 + v5722)
  t171 = (v5674 + v5742)
  t172 = (v5755 + v5718)
  t173 = (v5732 * v4717)
  t174 = (v5763 + v5775)
  t175 = (v5777 + v5771)
  t176 = zext<?>(v5804)
  t177 = zext<?>(v5807)
  t178 = (v5808 + v5808)
  t179 = (v5608 + v5823)
  t180 = (v5825 - v5815)
  t181 = (v5827 & v5837)
  t182 = (v5846 >> 0x22)
  t183 = (v5608 >> 0x21)
  t184 = zext<?>(v5862)
  t185 = zext<?>(v5878)
  t186 = (v5829 & v5837)
  t187 = zext<?>(v5902)
  t188 = zext<?>(v5932)
  t189 = (v5933 << 0x22)
  t190 = (v5941 | v5887)
  t191 = (v5666 | v4735)
  t192 = (v5975 | v5955)
  t193 = (v5982 | v5368)
  t194 = (v5911 - v5948)
  t195 = (v5996 * v5989)
  t196 = (v6004 + v5948)
  t197 = (v6037 - v6008)
  t198 = (v6027 + v6039)
  t199 = (v6063 - v6008)
  t200 = (v6008 + v6057)
  t201 = (v6067 - v6057)
  t202 = (v6091 + v6083)
  t203 = (v6093 * v6101)
  t204 = (v6103 + v6075)
  t205 = (v6115 | v4260)
  t206 = (v6124 | v6055)
  t207 = concat(extract<63:8>(v5863), 0x0)
  t208 = (v6117 | v4209)
  t209 = concat(extract<63:8>(v6177), ((v6149 == 0) ? 0x1 : 0x0))
  t210 = concat(extract<63:8>(v6177), (((v6149 == 0) ? 0x1 : 0x0) & 0xee))
  t211 = zext<?>(v6207)
  t212 = (v6208 | v6126)
  t213 = (v6217 * v6210)
  t214 = (v6223 + v6219)
  t215 = (v6225 * v4898)
  t216 = (v6248 * v4840)
  t217 = (v6254 + v6250)
  t218 = (v6256 * v4394)
  t219 = (v4831 * v6283)
  t220 = (v6293 * v6289)
  t221 = (v6295 + v6285)
  t222 = (v6289 * v6279)
  t223 = (v6313 + v6309)
  t224 = (v6317 * v6101)
  t225 = (v6325 + v6299)
  t226 = (v6426 * v6101)
  t227 = (v6434 + v6418)
  t228 = (v6496 * v5913)
  t229 = (v6526 * v5913)
  t230 = (v5913 * v6506)
  t231 = (v6536 * v6552)
  t232 = (v6514 + v6554)
  t233 = (v6544 - v6554)
  t234 = (v6566 * v6126)
  t235 = (v6574 + v6558)
  t236 = (v6597 - v6599)
  t237 = (v6611 + v6599)
  t238 = (v6623 - v6615)
  t239 = (v6633 + v6625)
  t240 = (v6649 - v6615)
  t241 = (v5549 - v6615)
  t242 = (v6679 - v6667)
  t243 = (v6695 + v6687)
  t244 = (v6697 * v4437)
  t245 = (v5659 - v6615)
  t246 = (v6717 - v6667)
  t247 = (v6725 - v6705)
  t248 = (v6741 + v6733)
  t249 = (v6615 + v5742)
  t250 = (v6759 + v6667)
  t251 = (v6767 + v6705)
  t252 = (v6783 + v6775)
  t253 = (v6743 * v6793)
  t254 = (v6785 + v6795)
  t255 = (v5368 * v6820)
  t256 = (v6826 + v6822)
  t257 = (v6822 - v6836)
  t258 = (v6850 + v6842)
  t259 = (v6852 + 0x181e4)
  t260 = (v6872 + v6840)
  t261 = (v6880 * v6552)
  t262 = (v6872 - v6882)
  t263 = (v6894 + v6886)
  t264 = (v6818 * v6840)
  t265 = (v6886 - v6904)
  t266 = (v6912 + v6840)
  t267 = (v6920 * v6793)
  t268 = (v6908 + v3594)
  t269 = (v6932 + v6836)
  t270 = (v6948 + v6882)
  t271 = (v6956 + v6904)
  t272 = (v6964 + v6928)
  t273 = (v6980 + v6972)
  t274 = (v6982 + v5785)
  t275 = extract<63:56>(v2048)
  t276 = extract<55:48>(v2048)
  t277 = extract<47:40>(v2048)
  t278 = extract<39:32>(v2048)
  t279 = extract<31:24>(v2048)
  t280 = extract<23:16>(v2048)
  t281 = extract<15:8>(v2048)
  t282 = extract<63:56>(v2050)
  t283 = extract<55:48>(v2050)
  t284 = extract<47:40>(v2050)
  t285 = extract<39:32>(v2050)
  t286 = extract<31:24>(v2050)
  t287 = extract<23:16>(v2050)
  t288 = extract<15:8>(v2050)
  t289 = extract<63:56>(v2054)
  t290 = extract<55:48>(v2054)
  t291 = extract<47:40>(v2054)
  t292 = extract<39:32>(v2054)
  t293 = extract<31:24>(v2054)
  t294 = extract<23:16>(v2054)
  t295 = extract<15:8>(v2054)
  t296 = extract<63:56>(v2058)
  t297 = extract<55:48>(v2058)
  t298 = extract<47:40>(v2058)
  t299 = extract<39:32>(v2058)
  t300 = extract<31:24>(v2058)
  t301 = extract<23:16>(v2058)
  t302 = extract<15:8>(v2058)
  t303 = extract<63:56>(v2056)
  t304 = extract<55:48>(v2056)
  t305 = extract<47:40>(v2056)
  t306 = extract<39:32>(v2056)
  t307 = extract<31:24>(v2056)
  t308 = extract<23:16>(v2056)
  t309 = extract<15:8>(v2056)
  t310 = extract<63:56>(v2051)
  t311 = extract<55:48>(v2051)
  t312 = extract<47:40>(v2051)
  t313 = extract<39:32>(v2051)
  t314 = extract<31:24>(v2051)
  t315 = extract<23:16>(v2051)
  t316 = extract<15:8>(v2051)
  t317 = extract<63:56>(v2053)
  t318 = extract<55:48>(v2053)
  t319 = extract<47:40>(v2053)
  t320 = extract<39:32>(v2053)
  t321 = extract<31:24>(v2053)
  t322 = extract<23:16>(v2053)
  t323 = extract<15:8>(v2053)
  t324 = extract<63:56>(v2055)
  t325 = extract<55:48>(v2055)
  t326 = extract<47:40>(v2055)
  t327 = extract<39:32>(v2055)
  t328 = extract<31:24>(v2055)
  t329 = extract<23:16>(v2055)
  t330 = extract<15:8>(v2055)
  t331 = extract<63:56>(v2057)
  t332 = extract<55:48>(v2057)
  t333 = extract<47:40>(v2057)
  t334 = extract<39:32>(v2057)
  t335 = extract<31:24>(v2057)
  t336 = extract<23:16>(v2057)
  t337 = extract<15:8>(v2057)
  t338 = extract<63:56>(v2403)
  t339 = extract<55:48>(v2403)
  t340 = extract<47:40>(v2403)
  t341 = extract<39:32>(v2403)
  t342 = extract<31:24>(v2403)
  t343 = extract<23:16>(v2403)
  t344 = extract<15:8>(v2403)
  t345 = extract<63:56>(v2059)
  t346 = extract<55:48>(v2059)
  t347 = extract<47:40>(v2059)
  t348 = extract<39:32>(v2059)
  t349 = extract<31:24>(v2059)
  t350 = extract<23:16>(v2059)
  t351 = extract<15:8>(v2059)
  t352 = extract<63:56>(v2049)
  t353 = extract<55:48>(v2049)
  t354 = extract<47:40>(v2049)
  t355 = extract<39:32>(v2049)
  t356 = extract<31:24>(v2049)
  t357 = extract<23:16>(v2049)
  t358 = extract<15:8>(v2049)
  t359 = extract<63:56>(v4209)
  t360 = extract<55:48>(v4209)
  t361 = extract<47:40>(v4209)
  t362 = extract<39:32>(v4209)
  t363 = extract<31:24>(v4209)
  t364 = extract<23:16>(v4209)
  t365 = extract<15:8>(v4209)
  t366 = extract<63:56>(v4156)
  t367 = extract<55:48>(v4156)
  t368 = extract<47:40>(v4156)
  t369 = extract<39:32>(v4156)
  t370 = extract<31:24>(v4156)
  t371 = extract<23:16>(v4156)
  t372 = extract<15:8>(v4156)
  t373 = extract<63:56>(v4260)
  t374 = extract<55:48>(v4260)
  t375 = extract<47:40>(v4260)
  t376 = extract<39:32>(v4260)
  t377 = extract<31:24>(v4260)
  t378 = extract<23:16>(v4260)
  t379 = extract<15:8>(v4260)
  t380 = extract<63:56>(v4340)
  t381 = extract<55:48>(v4340)
  t382 = extract<47:40>(v4340)
  t383 = extract<39:32>(v4340)
  t384 = extract<31:24>(v4340)
  t385 = extract<23:16>(v4340)
  t386 = extract<15:8>(v4340)
  t387 = (extract<31:0>(v4392) & 0x1)
  t388 = extract<63:56>(v4437)
  t389 = extract<55:48>(v4437)
  t390 = extract<47:40>(v4437)
  t391 = extract<39:32>(v4437)
  t392 = extract<31:24>(v4436)
  t393 = extract<23:16>(v4436)
  t394 = extract<15:8>(v4436)
  t395 = extract<63:56>(v4394)
  t396 = extract<55:48>(v4394)
  t397 = extract<47:40>(v4394)
  t398 = extract<39:32>(v4394)
  t399 = extract<31:24>(v4394)
  t400 = extract<23:16>(v4394)
  t401 = extract<15:8>(v4394)
  t402 = (v4691 - v4698)
  t403 = (((v4629 == 1) ? 0x1 : 0x0) & 0x1)
  t404 = zext<?>(v4712)
  t405 = (extract<31:0>(v4710) & v4713)
  t406 = extract<63:56>(v4717)
  t407 = extract<55:48>(v4717)
  t408 = extract<47:40>(v4717)
  t409 = extract<39:32>(v4717)
  t410 = extract<31:24>(v4716)
  t411 = extract<23:16>(v4716)
  t412 = extract<15:8>(v4716)
  t413 = extract<63:56>(v4800)
  t414 = extract<55:48>(v4800)
  t415 = extract<47:40>(v4800)
  t416 = extract<39:32>(v4800)
  t417 = extract<31:24>(v4800)
  t418 = extract<23:16>(v4800)
  t419 = extract<15:8>(v4800)
  t420 = extract<63:56>(v4840)
  t421 = extract<55:48>(v4840)
  t422 = extract<47:40>(v4840)
  t423 = extract<39:32>(v4840)
  t424 = extract<31:24>(v4840)
  t425 = extract<23:16>(v4840)
  t426 = extract<15:8>(v4840)
  t427 = extract<63:56>(v5148)
  t428 = extract<55:48>(v5148)
  t429 = extract<47:40>(v5148)
  t430 = extract<39:32>(v5148)
  t431 = extract<31:24>(v5148)
  t432 = extract<23:16>(v5148)
  t433 = extract<15:8>(v5148)
  t434 = extract<63:56>(v5163)
  t435 = extract<55:48>(v5163)
  t436 = extract<47:40>(v5163)
  t437 = extract<39:32>(v5163)
  t438 = extract<31:24>(v5163)
  t439 = extract<23:16>(v5163)
  t440 = extract<15:8>(v5163)
  t441 = extract<63:56>(v5178)
  t442 = extract<55:48>(v5178)
  t443 = extract<47:40>(v5178)
  t444 = extract<39:32>(v5178)
  t445 = extract<31:24>(v5178)
  t446 = extract<23:16>(v5178)
  t447 = extract<15:8>(v5178)
  t448 = extract<63:56>(v5193)
  t449 = extract<55:48>(v5193)
  t450 = extract<47:40>(v5193)
  t451 = extract<39:32>(v5193)
  t452 = extract<31:24>(v5193)
  t453 = extract<23:16>(v5193)
  t454 = extract<15:8>(v5193)
  t455 = extract<63:56>(v4898)
  t456 = extract<55:48>(v4898)
  t457 = extract<47:40>(v4898)
  t458 = extract<39:32>(v4898)
  t459 = extract<31:24>(v4898)
  t460 = extract<23:16>(v4898)
  t461 = extract<15:8>(v4898)
  t462 = (v5301 - v5308)
  t463 = (extract<31:0>(v5325) & extract<31:0>(v5235))
  t464 = extract<63:56>(v5785)
  t465 = extract<55:48>(v5785)
  t466 = extract<47:40>(v5785)
  t467 = extract<39:32>(v5785)
  t468 = extract<31:24>(v5785)
  t469 = extract<23:16>(v5785)
  t470 = extract<15:8>(v5785)
  t471 = extract<31:0>(v5608)
  t472 = (v5804 & 0xa8ca527a)
  t473 = (extract<31:0>(v5855) & 0x5e9c96d)
  t474 = (v5839 - v5823)
  t475 = (extract<31:0>(v5848) + zext<?>(v5872))
  t476 = (v5839 - v5887)
  t477 = (v5878 - (v5862 + zext<?>(v5896)))
  t478 = (v5902 + 0x22f4e4b6)
  t479 = extract<63:56>(v5955)
  t480 = extract<55:48>(v5955)
  t481 = extract<47:40>(v5955)
  t482 = extract<39:32>(v5955)
  t483 = extract<31:24>(v5955)
  t484 = extract<23:16>(v5955)
  t485 = extract<15:8>(v5955)
  t486 = extract<63:56>(v6153)
  t487 = extract<55:48>(v6153)
  t488 = extract<47:40>(v6153)
  t489 = extract<39:32>(v6153)
  t490 = extract<31:24>(v6153)
  t491 = extract<23:16>(v6153)
  t492 = extract<15:8>(v6153)
  t493 = extract<63:56>(v6107)
  t494 = extract<55:48>(v6107)
  t495 = extract<47:40>(v6107)
  t496 = extract<39:32>(v6107)
  t497 = extract<31:24>(v6107)
  t498 = extract<23:16>(v6107)
  t499 = extract<15:8>(v6107)
  t500 = extract<63:56>(v6177)
  t501 = extract<55:48>(v6177)
  t502 = extract<47:40>(v6177)
  t503 = extract<39:32>(v6177)
  t504 = extract<31:24>(v6177)
  t505 = extract<23:16>(v6177)
  t506 = extract<15:8>(v6177)
  t507 = (((v6149 == 0) ? 0x1 : 0x0) & 0xee)
  t508 = zext<?>(v6206)
  t509 = extract<63:56>(v6233)
  t510 = extract<55:48>(v6233)
  t511 = extract<47:40>(v6233)
  t512 = extract<39:32>(v6233)
  t513 = extract<31:24>(v6233)
  t514 = extract<23:16>(v6233)
  t515 = extract<15:8>(v6233)
  t516 = extract<63:56>(v6264)
  t517 = extract<55:48>(v6264)
  t518 = extract<47:40>(v6264)
  t519 = extract<39:32>(v6264)
  t520 = extract<31:24>(v6264)
  t521 = extract<23:16>(v6264)
  t522 = extract<15:8>(v6264)
  t523 = extract<63:56>(v6329)
  t524 = extract<55:48>(v6329)
  t525 = extract<47:40>(v6329)
  t526 = extract<39:32>(v6329)
  t527 = extract<31:24>(v6329)
  t528 = extract<23:16>(v6329)
  t529 = extract<15:8>(v6329)
  t530 = extract<63:56>(v6438)
  t531 = extract<55:48>(v6438)
  t532 = extract<47:40>(v6438)
  t533 = extract<39:32>(v6438)
  t534 = extract<31:24>(v6438)
  t535 = extract<23:16>(v6438)
  t536 = extract<15:8>(v6438)
  t537 = extract<63:56>(v6459)
  t538 = extract<55:48>(v6459)
  t539 = extract<47:40>(v6459)
  t540 = extract<39:32>(v6459)
  t541 = extract<31:24>(v6459)
  t542 = extract<23:16>(v6459)
  t543 = extract<15:8>(v6459)
  t544 = extract<63:56>(v6472)
  t545 = extract<55:48>(v6472)
  t546 = extract<47:40>(v6472)
  t547 = extract<39:32>(v6472)
  t548 = extract<31:24>(v6472)
  t549 = extract<23:16>(v6472)
  t550 = extract<15:8>(v6472)
  t551 = extract<63:56>(v6578)
  t552 = extract<55:48>(v6578)
  t553 = extract<47:40>(v6578)
  t554 = extract<39:32>(v6578)
  t555 = extract<31:24>(v6578)
  t556 = extract<23:16>(v6578)
  t557 = extract<15:8>(v6578)
  t558 = extract<63:56>(v6799)
  t559 = extract<55:48>(v6799)
  t560 = extract<47:40>(v6799)
  t561 = extract<39:32>(v6799)
  t562 = extract<31:24>(v6799)
  t563 = extract<23:16>(v6799)
  t564 = extract<15:8>(v6799)
  t565 = extract<7:0>(v7056)
  t566 = (0x2 * extract<7:0>(v7056))
  t567 = (0x3 * extract<7:0>(v7056))
  t568 = (0x4 * extract<7:0>(v7056))
  t569 = (0x5 * extract<7:0>(v7056))
  t570 = (0x6 * extract<7:0>(v7056))
  t571 = (0x7 * extract<7:0>(v7056))
  t572 = (0x8 * extract<7:0>(v7056))
  t573 = (0x9 * extract<7:0>(v7056))
  t574 = (0xa * extract<7:0>(v7056))
  t575 = (0xb * extract<7:0>(v7056))
  t576 = (0xc * extract<7:0>(v7056))
  t577 = (0xd * extract<7:0>(v7056))
  t578 = (0xe * extract<7:0>(v7056))
  t579 = (0xf * extract<7:0>(v7056))
  t580 = (0x10 * extract<7:0>(v7056))
  t581 = (0x11 * extract<7:0>(v7056))
  t582 = (0x12 * extract<7:0>(v7056))
  t583 = (0x13 * extract<7:0>(v7056))
  t584 = (0x14 * extract<7:0>(v7056))
  t585 = (0x15 * extract<7:0>(v7056))
  t586 = (0x16 * extract<7:0>(v7056))
  t587 = (0x17 * extract<7:0>(v7056))
  t588 = (0x18 * extract<7:0>(v7056))
  t589 = (0x19 * extract<7:0>(v7056))
  t590 = (0x1a * extract<7:0>(v7056))
  t591 = (0x1b * extract<7:0>(v7056))
  t592 = (0x1c * extract<7:0>(v7056))
  t593 = (0x1d * extract<7:0>(v7056))
  t594 = (0x1e * extract<7:0>(v7056))
  t595 = (0x1f * extract<7:0>(v7056))
  t596 = (0x20 * extract<7:0>(v7056))
  t597 = (0x21 * extract<7:0>(v7056))
  t598 = (0x22 * extract<7:0>(v7056))
  t599 = (0x23 * extract<7:0>(v7056))
  t600 = (0x24 * extract<7:0>(v7056))
  t601 = (0x25 * extract<7:0>(v7056))
  t602 = (0x26 * extract<7:0>(v7056))
  t603 = (0x27 * extract<7:0>(v7056))
  t604 = (0x28 * extract<7:0>(v7056))
  t605 = (0x29 * extract<7:0>(v7056))
  t606 = (0x2a * extract<7:0>(v7056))
  t607 = (0x2b * extract<7:0>(v7056))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14282b22d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c44328: mov rbp, rsp
    rbp = v2770;

    // 0x140c44332: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140c4433a: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140c44342: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140c4437f: mov r10, rcx
    r10 = v2854;

    // 0x140c44390: mov rdi, rdx
    rdi = v2792;

    // 0x140c443aa: imul rcx, r10
    rcx = v2902;

    // 0x140c443c0: mov r10, rdx
    r10 = v2931;

    // 0x140c443eb: imul rdx, r10
    rdx = v2984;

    // 0x140c44412: mov rdi, rsi
    rdi = v2794;

    // 0x140c44419: mov r14, rsi
    r14 = v2794;

    // 0x140c4442d: mov r11, r10
    r11 = v3089;

    // 0x140c4443f: add r11, rax
    r11 = v3102;

    // 0x140c44449: mov rsi, r15
    rsi = v3125;

    // 0x140c44450: add rsi, r11
    rsi = v3117;

    // 0x140c4448e: mov r8, rcx
    r8 = v3155;

    // 0x140c444ec: mov r14, qword ptr [rbp - 0x60]
    r14 = v2794;

    // 0x140c444f0: mov rax, r14
    rax = v3388;

    // 0x140c44503: mov rax, rcx
    rax = v3155;

    // 0x140c4455e: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2673;

    // 0x140c44562: mov rdi, qword ptr [rbx + 0xc0]
    rdi = v2390;

    // 0x140c44592: mov rax, rcx
    rax = v3639;

    // 0x140c445a5: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3677;

    // 0x140c445cb: mov rsi, r14
    rsi = v3388;

    // 0x140c445ce: xor rsi, rdx
    rsi = v3718;

    // 0x140c445d5: mov rcx, rsi
    rcx = v3729;

    // 0x140c445dc: mov rax, rsi
    rax = v3729;

    // 0x140c445f0: mov r8, r14
    r8 = v3388;

    // 0x140c445f3: xor r8, rdi
    r8 = v3758;

    // 0x140c445fa: mov rcx, r8
    rcx = v3769;

    // 0x140c44601: mov r10, r8
    r10 = v3769;

    // 0x140c44633: mov rsi, r14
    rsi = v3388;

    // 0x140c44636: xor rsi, rax
    rsi = v3836;

    // 0x140c4463d: mov rcx, rsi
    rcx = v3847;

    // 0x140c44644: mov rdi, rsi
    rdi = v3847;

    // 0x140c44669: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2796;

    // 0x140c44684: mov rdi, r14
    rdi = v3388;

    // 0x140c44687: xor rdi, rdx
    rdi = v3934;

    // 0x140c4468e: mov rcx, rdi
    rcx = v3945;

    // 0x140c44695: mov r8, rdi
    r8 = v3945;

    // 0x140c446a6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2854;

    // 0x140c446df: mov r13, qword ptr [rbx + 0x50]
    r13 = v2054;

    // 0x140c446e3: mov r14, rbx
    r14 = v3592;

    // 0x140c446f0: mov rdx, r13
    rdx = v4054;

    // 0x140c446f3: xor rdx, r8
    rdx = t1;

    // 0x140c446f6: imul rdx, r8
    rdx = t2;

    // 0x140c446fa: mov rcx, rdx
    rcx = v4069;

    // 0x140c446fd: shr rcx, 0x3c
    rcx = t3;

    // 0x140c44701: mov rdi, rdx
    rdi = v4069;

    // 0x140c44704: shr rdi, 0x20
    rdi = t4;

    // 0x140c44708: shr rdi, cl
    rdi = t5;

    // 0x140c4470b: xor rdi, rdx
    rdi = t6;

    // 0x140c44718: mov r10, r13
    r10 = v4054;

    // 0x140c4471b: xor r10, r9
    r10 = t7;

    // 0x140c4471e: imul r10, r9
    r10 = t8;

    // 0x140c44722: mov rcx, r10
    rcx = v4116;

    // 0x140c44725: shr rcx, 0x3c
    rcx = t9;

    // 0x140c44729: mov rdx, r10
    rdx = v4116;

    // 0x140c4472c: shr rdx, 0x20
    rdx = t10;

    // 0x140c44730: shr rdx, cl
    rdx = t11;

    // 0x140c44733: imul rdi, r8
    rdi = t12;

    // 0x140c44737: xor rdx, r10
    rdx = t13;

    // 0x140c4473a: imul rdx, r9
    rdx = t14;

    // 0x140c4473e: xor rdi, rdx
    rdi = t15;

    // 0x140c4474b: mov r9, r13
    r9 = v4054;

    // 0x140c4474e: xor r9, r8
    r9 = t16;

    // 0x140c44751: imul r9, r8
    r9 = t17;

    // 0x140c44755: mov rcx, r9
    rcx = v4178;

    // 0x140c44758: shr rcx, 0x3c
    rcx = t18;

    // 0x140c4475c: mov r10, r9
    r10 = v4178;

    // 0x140c4475f: shr r10, 0x20
    r10 = t19;

    // 0x140c44763: shr r10, cl
    r10 = t20;

    // 0x140c44770: xor rcx, rdi
    rcx = t21;

    // 0x140c44773: mov r11, rcx
    r11 = v4209;

    // 0x140c4477d: xor r10, r9
    r10 = t22;

    // 0x140c44780: imul r10, r8
    r10 = t23;

    // 0x140c44784: xor r10, rdx
    r10 = t24;

    // 0x140c44795: xor rcx, r10
    rcx = t25;

    // 0x140c44798: mov r10, rcx
    r10 = v4260;

    // 0x140c447ac: mov r8, r13
    r8 = v4054;

    // 0x140c447af: xor r8, rdi
    r8 = t26;

    // 0x140c447b2: imul r8, rdi
    r8 = t27;

    // 0x140c447b6: mov rcx, r8
    rcx = v4291;

    // 0x140c447b9: shr rcx, 0x3c
    rcx = t28;

    // 0x140c447bd: mov r9, r8
    r9 = v4291;

    // 0x140c447c0: shr r9, 0x20
    r9 = t29;

    // 0x140c447c4: shr r9, cl
    r9 = t30;

    // 0x140c447c7: xor r9, r8
    r9 = t31;

    // 0x140c447ca: imul r9, rdi
    r9 = t32;

    // 0x140c447ce: xor r9, rdx
    r9 = t33;

    // 0x140c447db: xor r8, r9
    r8 = t34;

    // 0x140c447e9: mov rcx, r10
    rcx = v4267;

    // 0x140c447ec: or rcx, r11
    rcx = t35;

    // 0x140c447f1: or rcx, r8
    rcx = t36;

    // 0x140c447f4: sete dil
    rdi = t37;

    // 0x140c447f8: mov r10, rdi
    r10 = v4390;

    // 0x140c447fb: mov rdx, qword ptr [r14 + 0x88]
    rdx = v2058;

    // 0x140c4480c: mov r9, rdx
    r9 = v4394;

    // 0x140c4480f: xor r9, r8
    r9 = t38;

    // 0x140c44812: imul r9, r8
    r9 = t39;

    // 0x140c44816: mov rcx, r9
    rcx = v4407;

    // 0x140c44819: shr rcx, 0x3c
    rcx = t40;

    // 0x140c4481d: mov rdi, r9
    rdi = v4407;

    // 0x140c44820: shr rdi, 0x20
    rdi = t41;

    // 0x140c44824: shr rdi, cl
    rdi = t42;

    // 0x140c44827: and r10d, eax
    r10 = t43;

    // 0x140c4482a: mov rax, r10
    rax = v4437;

    // 0x140c44831: xor rdi, r9
    rdi = t44;

    // 0x140c44834: imul rdi, r8
    rdi = t45;

    // 0x140c44842: mov r9, rdx
    r9 = v4394;

    // 0x140c44845: xor r9, r8
    r9 = t46;

    // 0x140c44848: imul r9, r8
    r9 = t47;

    // 0x140c4484c: mov rcx, r9
    rcx = v4479;

    // 0x140c4484f: shr rcx, 0x3c
    rcx = t48;

    // 0x140c44853: mov r15, r9
    r15 = v4479;

    // 0x140c44856: shr r15, 0x20
    r15 = t49;

    // 0x140c4485a: shr r15, cl
    r15 = t50;

    // 0x140c4485d: xor r15, r9
    r15 = t51;

    // 0x140c44860: imul r15, r8
    r15 = t52;

    // 0x140c44864: xor rdi, r15
    rdi = t53;

    // 0x140c44871: mov r9, rdx
    r9 = v4394;

    // 0x140c44878: xor r9, r8
    r9 = t54;

    // 0x140c4487b: imul r9, r8
    r9 = t55;

    // 0x140c4487f: mov rcx, r9
    rcx = v4548;

    // 0x140c44882: shr rcx, 0x3c
    rcx = t56;

    // 0x140c44886: mov r10, r9
    r10 = v4548;

    // 0x140c44889: shr r10, 0x20
    r10 = t57;

    // 0x140c4488d: shr r10, cl
    r10 = t58;

    // 0x140c4489a: xor rcx, rdi
    rcx = t59;

    // 0x140c4489d: xor r10, r9
    r10 = t60;

    // 0x140c448a0: imul r10, r8
    r10 = t61;

    // 0x140c448a4: xor r10, r15
    r10 = t62;

    // 0x140c448b1: xor r8, r10
    r8 = t63;

    // 0x140c448b6: mov r9, qword ptr [rbp - 0x10]
    r9 = v2931;

    // 0x140c448bd: or r8, rcx
    r8 = t64;

    // 0x140c448c0: sete r8b
    r8 = t65;

    // 0x140c448c4: and r8b, r9b
    r8 = t66;

    // 0x140c448d1: mov r10, rdx
    r10 = v4394;

    // 0x140c448d4: xor r10, r9
    r10 = t67;

    // 0x140c448d7: imul r10, r9
    r10 = t68;

    // 0x140c448db: mov rcx, r10
    rcx = v4651;

    // 0x140c448de: shr rcx, 0x3c
    rcx = t69;

    // 0x140c448e2: mov r14, r10
    r14 = v4651;

    // 0x140c448e5: shr r14, 0x20
    r14 = t70;

    // 0x140c448e9: shr r14, cl
    r14 = t71;

    // 0x140c448ec: xor r14, r10
    r14 = t72;

    // 0x140c448ef: imul r14, r9
    r14 = t73;

    // 0x140c448f3: xor r14, r15
    r14 = t74;

    // 0x140c44909: sete r9b
    r9 = t75;

    // 0x140c4490d: movzx ecx, r8b
    rcx = t76;

    // 0x140c44911: and r9d, ecx
    r9 = t77;

    // 0x140c44920: or r14, qword ptr [rbp - 0x80]
    r14 = v4735;

    // 0x140c44932: or rcx, qword ptr [rbp - 0x18]
    rcx = v4017;

    // 0x140c4493d: or r14, rax
    r14 = t78;

    // 0x140c44940: or r14, rcx
    r14 = v4793;

    // 0x140c44952: or r14, rax
    r14 = t79;

    // 0x140c44955: mov rdx, r14
    rdx = v4831;

    // 0x140c44958: or rdx, r9
    rdx = t80;

    // 0x140c4496c: imul rcx, rdx
    rcx = t81;

    // 0x140c4497a: add r10, rcx
    r10 = t82;

    // 0x140c44987: imul rcx, rdx
    rcx = t83;

    // 0x140c44995: add r9, rcx
    r9 = t84;

    // 0x140c449a2: imul rsi, rdx
    rsi = t85;

    // 0x140c449b0: mov rdx, r13
    rdx = v4054;

    // 0x140c449b3: mov rbx, r13
    rbx = v4054;

    // 0x140c449b6: xor rbx, rdi
    rbx = t86;

    // 0x140c449b9: imul rbx, rdi
    rbx = t87;

    // 0x140c449bd: mov rcx, rbx
    rcx = v4909;

    // 0x140c449c0: shr rcx, 0x3c
    rcx = t88;

    // 0x140c449c4: mov rax, rbx
    rax = v4909;

    // 0x140c449c7: shr rax, 0x20
    rax = t89;

    // 0x140c449cb: shr rax, cl
    rax = t90;

    // 0x140c449d8: add r8, rsi
    r8 = t91;

    // 0x140c449db: xor rax, rbx
    rax = t92;

    // 0x140c449de: imul rax, rdi
    rax = t93;

    // 0x140c449e2: mov r11, rax
    r11 = v4955;

    // 0x140c449ef: mov rbx, r13
    rbx = v4054;

    // 0x140c449f2: xor rbx, rdi
    rbx = t94;

    // 0x140c449f5: imul rbx, rdi
    rbx = t95;

    // 0x140c449f9: mov rcx, rbx
    rcx = v4972;

    // 0x140c449fc: shr rcx, 0x3c
    rcx = t96;

    // 0x140c44a00: mov rsi, rbx
    rsi = v4972;

    // 0x140c44a03: shr rsi, 0x20
    rsi = t97;

    // 0x140c44a07: shr rsi, cl
    rsi = t98;

    // 0x140c44a14: mov rax, r13
    rax = v4054;

    // 0x140c44a17: xor rax, r12
    rax = t99;

    // 0x140c44a1a: imul rax, r12
    rax = t100;

    // 0x140c44a1e: mov rcx, rax
    rcx = v5012;

    // 0x140c44a21: shr rcx, 0x3c
    rcx = t101;

    // 0x140c44a25: mov r13, rax
    r13 = v5012;

    // 0x140c44a28: shr r13, 0x20
    r13 = t102;

    // 0x140c44a2c: shr r13, cl
    r13 = t103;

    // 0x140c44a2f: xor rsi, rbx
    rsi = t104;

    // 0x140c44a32: imul rsi, rdi
    rsi = t105;

    // 0x140c44a36: xor r13, rax
    r13 = t106;

    // 0x140c44a39: imul r13, r12
    r13 = t107;

    // 0x140c44a3d: xor r13, rsi
    r13 = t108;

    // 0x140c44a4a: xor rdi, r13
    rdi = t109;

    // 0x140c44a57: mov rbx, rdx
    rbx = v4898;

    // 0x140c44a5a: xor rbx, rax
    rbx = t110;

    // 0x140c44a5d: imul rbx, rax
    rbx = t111;

    // 0x140c44a61: mov rcx, rbx
    rcx = v5090;

    // 0x140c44a64: shr rcx, 0x3c
    rcx = t112;

    // 0x140c44a68: mov r12, rbx
    r12 = v5090;

    // 0x140c44a6b: shr r12, 0x20
    r12 = t113;

    // 0x140c44a6f: shr r12, cl
    r12 = t114;

    // 0x140c44a72: xor r12, rbx
    r12 = t115;

    // 0x140c44a75: imul r12, rax
    r12 = t116;

    // 0x140c44a79: xor r12, rsi
    r12 = t117;

    // 0x140c44a86: xor rax, r12
    rax = t118;

    // 0x140c44a89: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2673;

    // 0x140c44a8d: imul r10, qword ptr [rcx + 0x30]
    r10 = t119;

    // 0x140c44a99: imul r9, qword ptr [rcx + 0x120]
    r9 = t120;

    // 0x140c44aa8: imul r8, qword ptr [rcx + 0x150]
    r8 = t121;

    // 0x140c44ab7: xor r11, rsi
    r11 = t122;

    // 0x140c44acb: add rbx, r11
    rbx = t123;

    // 0x140c44ad1: or rax, rdi
    rax = t124;

    // 0x140c44ad4: sete r12b
    r12 = t125;

    // 0x140c44ae2: mov rdi, rdx
    rdi = v4898;

    // 0x140c44ae5: mov r8, rdx
    r8 = v4898;

    // 0x140c44aef: xor rdi, rax
    rdi = t126;

    // 0x140c44af2: imul rdi, rax
    rdi = t127;

    // 0x140c44af6: mov rcx, rdi
    rcx = v5261;

    // 0x140c44af9: shr rcx, 0x3c
    rcx = t128;

    // 0x140c44afd: mov r13, rdi
    r13 = v5261;

    // 0x140c44b00: shr r13, 0x20
    r13 = t129;

    // 0x140c44b04: shr r13, cl
    r13 = t130;

    // 0x140c44b07: xor r13, rdi
    r13 = t131;

    // 0x140c44b0a: imul r13, rax
    r13 = t132;

    // 0x140c44b0e: xor r13, rsi
    r13 = t133;

    // 0x140c44b21: sete r11b
    r11 = t134;

    // 0x140c44b2f: mov r13, qword ptr [rbp - 0x60]
    r13 = v2794;

    // 0x140c44b33: xor r13, rax
    r13 = v5327;

    // 0x140c44b3a: mov rcx, r13
    rcx = v5338;

    // 0x140c44b41: mov rdx, r13
    rdx = v5338;

    // 0x140c44b4b: and r11d, r12d
    r11 = t135;

    // 0x140c44b60: imul rbx, r11
    rbx = t136;

    // 0x140c44b64: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2854;

    // 0x140c44b68: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2796;

    // 0x140c44b7c: sub rax, rbx
    rax = t137;

    // 0x140c44b7f: imul rax, rcx
    rax = v5432;

    // 0x140c44b83: add rax, rbx
    rax = t138;

    // 0x140c44b86: mov rcx, rdx
    rcx = v5386;

    // 0x140c44b89: sub rcx, rax
    rcx = t139;

    // 0x140c44b96: add rbx, rcx
    rbx = t140;

    // 0x140c44baf: add rbx, rax
    rbx = v5444;

    // 0x140c44bbc: mov r12, r8
    r12 = v5241;

    // 0x140c44bbf: xor r12, rax
    r12 = t141;

    // 0x140c44bc2: imul r12, rax
    r12 = t142;

    // 0x140c44bc6: mov rcx, r12
    rcx = v5509;

    // 0x140c44bc9: shr rcx, 0x3c
    rcx = t143;

    // 0x140c44bcd: mov r10, r12
    r10 = v5509;

    // 0x140c44bd0: shr r10, 0x20
    r10 = t144;

    // 0x140c44bd4: shr r10, cl
    r10 = t145;

    // 0x140c44bd7: xor r10, r12
    r10 = t146;

    // 0x140c44bda: imul r10, rax
    r10 = t147;

    // 0x140c44bde: xor r10, qword ptr [rbp - 0x40]
    r10 = t148;

    // 0x140c44bec: sub r12, rbx
    r12 = t149;

    // 0x140c44bef: add r12, 0x336e2
    r12 = t150;

    // 0x140c44bf6: imul r12, qword ptr [rbp - 0x20]
    r12 = v5566;

    // 0x140c44bfb: mov rax, r10
    rax = v5549;

    // 0x140c44bfe: sub rax, rbx
    rax = t151;

    // 0x140c44c01: sub rax, r12
    rax = t152;

    // 0x140c44c0e: add r13, rax
    r13 = t153;

    // 0x140c44c1b: mov r8, qword ptr [rbp - 0x70]
    r8 = v4394;

    // 0x140c44c1f: mov rdx, r8
    rdx = v5608;

    // 0x140c44c22: xor rdx, rax
    rdx = t154;

    // 0x140c44c25: imul rdx, rax
    rdx = t155;

    // 0x140c44c29: mov rcx, rdx
    rcx = v5619;

    // 0x140c44c2c: shr rcx, 0x3c
    rcx = t156;

    // 0x140c44c30: mov r9, rdx
    r9 = v5619;

    // 0x140c44c33: shr r9, 0x20
    r9 = t157;

    // 0x140c44c37: shr r9, cl
    r9 = t158;

    // 0x140c44c3a: xor r9, rdx
    r9 = t159;

    // 0x140c44c3d: imul r9, rax
    r9 = t160;

    // 0x140c44c41: xor r9, r15
    r9 = t161;

    // 0x140c44c44: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4437;

    // 0x140c44c48: imul r13, rcx
    r13 = t162;

    // 0x140c44c4c: lea rsi, [r12 + r13]
    rsi = t163;

    // 0x140c44c50: add rsi, rbx
    rsi = t164;

    // 0x140c44c53: mov rax, r9
    rax = v5659;

    // 0x140c44c56: sub rax, rbx
    rax = t165;

    // 0x140c44c59: sub rax, r12
    rax = t166;

    // 0x140c44c5c: sub rax, r13
    rax = t167;

    // 0x140c44c69: sub rdx, rsi
    rdx = t168;

    // 0x140c44c6c: imul rdx, qword ptr [rbp - 0x58]
    rdx = v5710;

    // 0x140c44c71: sub rax, rdx
    rax = t169;

    // 0x140c44c7e: add rbx, rax
    rbx = t170;

    // 0x140c44c81: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2673;

    // 0x140c44c85: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x140c44c8c: add rsi, rax
    rsi = t171;

    // 0x140c44c8f: add rsi, rdx
    rsi = t172;

    // 0x140c44c92: imul rbx, qword ptr [rbp - 0x10]
    rbx = t173;

    // 0x140c44ca1: add rsi, rax
    rsi = t174;

    // 0x140c44ca4: add rsi, rbx
    rsi = t175;

    // 0x140c44cab: mov eax, r8d
    rax = t176;

    // 0x140c44cae: and eax, 0xa8ca527a
    rax = t177;

    // 0x140c44cb3: add rax, rax
    rax = t178;

    // 0x140c44cc0: lea rbx, [r8 + rdx]
    rbx = t179;

    // 0x140c44cc4: mov r15, rbx
    r15 = v5825;

    // 0x140c44cc7: sub rbx, rax
    rbx = t180;

    // 0x140c44cd4: and r15, rax
    r15 = t181;

    // 0x140c44cd7: mov r13, r8
    r13 = v5608;

    // 0x140c44cda: shr r13, 0x22
    r13 = t182;

    // 0x140c44cde: shr r8, 0x21
    r8 = t183;

    // 0x140c44ce2: and r8d, 0x5e9c96d
    r8 = t184;

    // 0x140c44cec: adc r13d, 0
    r13 = t185;

    // 0x140c44cf0: and rbx, rax
    rbx = t186;

    // 0x140c44cf6: sbb r13d, r8d
    r13 = t187;

    // 0x140c44cf9: mov r12, qword ptr [rdi + 8]
    r12 = v2048;

    // 0x140c44cfd: mov rsi, qword ptr [rdi + 0x158]
    rsi = v2059;

    // 0x140c44d0e: mov rax, qword ptr [rbp - 0x48]
    rax = v3012;

    // 0x140c44d12: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3699;

    // 0x140c44d1d: add r13d, 0x22f4e4b6
    r13 = t188;

    // 0x140c44d24: shl r13, 0x22
    r13 = t189;

    // 0x140c44d28: or r13, rbx
    r13 = t190;

    // 0x140c44d2b: or rcx, qword ptr [rbp - 0x20]
    rcx = t191;

    // 0x140c44d33: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4017;

    // 0x140c44d37: or rdx, qword ptr [rbp - 0x28]
    rdx = v5412;

    // 0x140c44d3b: or rdx, rcx
    rdx = t192;

    // 0x140c44d3e: or rdx, r11
    rdx = t193;

    // 0x140c44d41: sub r12, r13
    r12 = t194;

    // 0x140c44d44: imul r12, rdx
    r12 = t195;

    // 0x140c44d48: add r12, r13
    r12 = t196;

    // 0x140c44d66: mov rax, qword ptr [rbp - 0x78]
    rax = v3594;

    // 0x140c44d6a: mov rdx, rax
    rdx = v6035;

    // 0x140c44d6d: sub rdx, r12
    rdx = t197;

    // 0x140c44d70: add r15, rdx
    r15 = t198;

    // 0x140c44d73: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4818;

    // 0x140c44d77: imul r15, rbx
    r15 = v6047;

    // 0x140c44d89: sub rdx, r12
    rdx = t199;

    // 0x140c44d8c: add r12, r15
    r12 = t200;

    // 0x140c44d8f: sub rdx, r15
    rdx = t201;

    // 0x140c44d9c: add r15, rdx
    r15 = t202;

    // 0x140c44d9f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4717;

    // 0x140c44da3: imul r15, rdi
    r15 = t203;

    // 0x140c44da7: add r15, r12
    r15 = t204;

    // 0x140c44daa: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4340;

    // 0x140c44db1: or rdx, qword ptr [rbp - 0xe0]
    rdx = t205;

    // 0x140c44db8: mov r13, rdi
    r13 = v6101;

    // 0x140c44dbb: or r13, rbx
    r13 = t206;

    // 0x140c44dbe: mov rax, qword ptr [rbp - 0xc0]
    rax = v4755;

    // 0x140c44dc5: mov r8b, byte ptr [rbp - 1]
    r8 = t207;

    // 0x140c44dcc: or rdx, qword ptr [rbp - 0xe8]
    rdx = t208;

    // 0x140c44dd3: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2673;

    // 0x140c44dd7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5785;

    // 0x140c44de2: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5148;

    // 0x140c44ded: setne dl
    rdx = t209;

    // 0x140c44df0: or dl, r8b
    rdx = t209;

    // 0x140c44df3: and dl, al
    rdx = t210;

    // 0x140c44df5: movzx edx, dl
    rdx = t211;

    // 0x140c44df8: or rdx, r13
    rdx = t212;

    // 0x140c44e05: imul r15, rdx
    r15 = t213;

    // 0x140c44e13: add rdx, r15
    rdx = t214;

    // 0x140c44e16: imul rdx, qword ptr [rbp - 0x88]
    rdx = t215;

    // 0x140c44e2c: imul rdx, qword ptr [rbp - 0xb8]
    rdx = t216;

    // 0x140c44e3e: add r15, rdx
    r15 = t217;

    // 0x140c44e41: imul r15, qword ptr [rbp - 0x70]
    r15 = t218;

    // 0x140c44e5b: mov rax, qword ptr [rbp - 0x100]
    rax = v2792;

    // 0x140c44e66: imul r14, rax
    r14 = t219;

    // 0x140c44e74: imul r12, r14
    r12 = t220;

    // 0x140c44e78: add r12, r15
    r12 = t221;

    // 0x140c44e89: imul r14, rdx
    r14 = t222;

    // 0x140c44e8d: add r14, r15
    r14 = t223;

    // 0x140c44e90: imul r14, rdi
    r14 = t224;

    // 0x140c44e94: add r14, r12
    r14 = t225;

    // 0x140c44eac: mov rax, qword ptr [rbp - 0x60]
    rax = v2794;

    // 0x140c44eb4: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4800;

    // 0x140c44ed2: add r14, r15
    r14 = v6354;

    // 0x140c44edd: add r8, rax
    r8 = v6380;

    // 0x140c44eea: mov rax, qword ptr [rbp - 0xf8]
    rax = v3639;

    // 0x140c44ef5: lea r15, [rax + r8]
    r15 = v6398;

    // 0x140c44ef9: add rdx, r8
    rdx = v6400;

    // 0x140c44efc: imul r15, rbx
    r15 = v6404;

    // 0x140c44f00: add r14, r15
    r14 = v6414;

    // 0x140c44f06: imul rdx, rdi
    rdx = t226;

    // 0x140c44f0a: add rdx, r14
    rdx = t227;

    // 0x140c44f0d: mov r12, rcx
    r12 = v6151;

    // 0x140c44f17: mov rax, qword ptr [rbp - 0xa8]
    rax = v5163;

    // 0x140c44f25: mov rax, qword ptr [rbp - 0xb0]
    rax = v5178;

    // 0x140c44f33: mov rax, qword ptr [rbp - 0xd0]
    rax = v4775;

    // 0x140c44f3a: or rax, qword ptr [rbp - 0x80]
    rax = v2824;

    // 0x140c44f4c: imul r14, rsi
    r14 = t228;

    // 0x140c44f5e: mov r8, rax
    r8 = v6502;

    // 0x140c44f65: add r8, r14
    r8 = v6498;

    // 0x140c44f76: imul rdx, rsi
    rdx = t229;

    // 0x140c44f7a: imul rsi, r15
    rsi = t230;

    // 0x140c44f7e: add rdx, rax
    rdx = v6528;

    // 0x140c44f81: add rsi, rax
    rsi = v6532;

    // 0x140c44f84: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5955;

    // 0x140c44f88: imul rdx, rbx
    rdx = t231;

    // 0x140c44f8c: add r8, rdx
    r8 = t232;

    // 0x140c44f8f: sub rsi, rdx
    rsi = t233;

    // 0x140c44f92: imul rsi, r13
    rsi = t234;

    // 0x140c44f96: add rsi, r8
    rsi = t235;

    // 0x140c44faa: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5193;

    // 0x140c44fb1: sub rax, rcx
    rax = t236;

    // 0x140c44fb4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5412;

    // 0x140c44fb8: imul rax, rsi
    rax = v6601;

    // 0x140c44fbc: add rax, rcx
    rax = t237;

    // 0x140c44fbf: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5386;

    // 0x140c44fc6: sub rcx, rax
    rcx = t238;

    // 0x140c44fd3: add r8, rcx
    r8 = t239;

    // 0x140c44fd6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4017;

    // 0x140c44fe8: sub rdi, rax
    rdi = t240;

    // 0x140c44feb: sub rdi, r8
    rdi = v6651;

    // 0x140c44fee: imul rdi, qword ptr [rbp - 0x20]
    rdi = v6659;

    // 0x140c44ff3: sub r10, rax
    r10 = t241;

    // 0x140c44ff6: sub r10, r8
    r10 = v6671;

    // 0x140c44ff9: sub r10, rdi
    r10 = t242;

    // 0x140c45006: add rdx, r10
    rdx = t243;

    // 0x140c45009: imul rdx, qword ptr [rbp - 0x68]
    rdx = t244;

    // 0x140c4500e: sub r9, rax
    r9 = t245;

    // 0x140c45011: sub r9, r8
    r9 = v6709;

    // 0x140c45014: sub r9, rdi
    r9 = t246;

    // 0x140c45017: sub r9, rdx
    r9 = t247;

    // 0x140c45024: add r10, r9
    r10 = t248;

    // 0x140c45027: add rax, qword ptr [rbp - 0x40]
    rax = t249;

    // 0x140c4502b: add rax, r8
    rax = v6751;

    // 0x140c4502e: add rax, rdi
    rax = t250;

    // 0x140c45031: add rax, rdx
    rax = t251;

    // 0x140c4503e: add rdx, rax
    rdx = t252;

    // 0x140c45041: mov r9, qword ptr [rbp - 0x10]
    r9 = v4717;

    // 0x140c45045: imul r10, r9
    r10 = t253;

    // 0x140c45049: add rdx, r10
    rdx = t254;

    // 0x140c45054: mov rax, r11
    rax = v5368;

    // 0x140c45061: imul r11, rdx
    r11 = t255;

    // 0x140c4506f: add rdx, r11
    rdx = t256;

    // 0x140c45072: imul rdx, rsi
    rdx = v6828;

    // 0x140c45080: sub r11, rdx
    r11 = t257;

    // 0x140c4508d: add rdi, r11
    rdi = t258;

    // 0x140c45090: add rdi, 0x181e4
    rdi = t259;

    // 0x140c4509b: sub r11, rdi
    r11 = v6842;

    // 0x140c4509e: lea r8, [r11 + rsi]
    r8 = t260;

    // 0x140c450a2: imul r8, rbx
    r8 = t261;

    // 0x140c450a6: sub r11, r8
    r11 = t262;

    // 0x140c450b3: add r10, r11
    r10 = t263;

    // 0x140c450b6: imul r10, qword ptr [rbp - 0x58]
    r10 = v6896;

    // 0x140c450bb: imul rax, rsi
    rax = t264;

    // 0x140c450bf: sub r11, r10
    r11 = t265;

    // 0x140c450c2: add r11, rsi
    r11 = t266;

    // 0x140c450c5: imul r11, r9
    r11 = t267;

    // 0x140c450c9: add rax, qword ptr [rbp - 0x78]
    rax = t268;

    // 0x140c450cd: add rax, rdx
    rax = t269;

    // 0x140c450d0: add rax, rdi
    rax = v6940;

    // 0x140c450d3: add rax, r8
    rax = t270;

    // 0x140c450d6: add rax, r10
    rax = t271;

    // 0x140c450d9: add rax, r11
    rax = t272;

    // 0x140c450e6: add rdx, rax
    rdx = t273;

    // 0x140c450e9: add rdx, qword ptr [rbp - 0x30]
    rdx = t274;

    // 0x140c450f4: pop rbp
    rbp = v2057;

    // 0x1403b77b0: mov rsp, r12
    rsp = v6446;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6107;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6177;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6233;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6264;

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
    rax = v6438;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6459;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6472;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6578;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b77c0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t275;
    *(uint8_t*)0x7fff001fee4e = t276;
    *(uint8_t*)0x7fff001fee4d = t277;
    *(uint8_t*)0x7fff001fee4c = t278;
    *(uint8_t*)0x7fff001fee4b = t279;
    *(uint8_t*)0x7fff001fee4a = t280;
    *(uint8_t*)0x7fff001fee49 = t281;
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
    *(uint8_t*)0x7fff001fee77 = t282;
    *(uint8_t*)0x7fff001fee76 = t283;
    *(uint8_t*)0x7fff001fee75 = t284;
    *(uint8_t*)0x7fff001fee74 = t285;
    *(uint8_t*)0x7fff001fee73 = t286;
    *(uint8_t*)0x7fff001fee72 = t287;
    *(uint8_t*)0x7fff001fee71 = t288;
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
    *(uint8_t*)0x7fff001fee97 = t289;
    *(uint8_t*)0x7fff001fee96 = t290;
    *(uint8_t*)0x7fff001fee95 = t291;
    *(uint8_t*)0x7fff001fee94 = t292;
    *(uint8_t*)0x7fff001fee93 = t293;
    *(uint8_t*)0x7fff001fee92 = t294;
    *(uint8_t*)0x7fff001fee91 = t295;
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
    *(uint8_t*)0x7fff001feecf = t296;
    *(uint8_t*)0x7fff001feece = t297;
    *(uint8_t*)0x7fff001feecd = t298;
    *(uint8_t*)0x7fff001feecc = t299;
    *(uint8_t*)0x7fff001feecb = t300;
    *(uint8_t*)0x7fff001feeca = t301;
    *(uint8_t*)0x7fff001feec9 = t302;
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
    *(uint8_t*)0x7fff001fee27 = t303;
    *(uint8_t*)0x7fff001fee26 = t304;
    *(uint8_t*)0x7fff001fee25 = t305;
    *(uint8_t*)0x7fff001fee24 = t306;
    *(uint8_t*)0x7fff001fee23 = t307;
    *(uint8_t*)0x7fff001fee22 = t308;
    *(uint8_t*)0x7fff001fee21 = t309;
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
    *(uint8_t*)0x7fff001fef2f = t310;
    *(uint8_t*)0x7fff001fef2e = t311;
    *(uint8_t*)0x7fff001fef2d = t312;
    *(uint8_t*)0x7fff001fef2c = t313;
    *(uint8_t*)0x7fff001fef2b = t314;
    *(uint8_t*)0x7fff001fef2a = t315;
    *(uint8_t*)0x7fff001fef29 = t316;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t317;
    *(uint8_t*)0x7fff001fef3e = t318;
    *(uint8_t*)0x7fff001fef3d = t319;
    *(uint8_t*)0x7fff001fef3c = t320;
    *(uint8_t*)0x7fff001fef3b = t321;
    *(uint8_t*)0x7fff001fef3a = t322;
    *(uint8_t*)0x7fff001fef39 = t323;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t324;
    *(uint8_t*)0x7fff001fef46 = t325;
    *(uint8_t*)0x7fff001fef45 = t326;
    *(uint8_t*)0x7fff001fef44 = t327;
    *(uint8_t*)0x7fff001fef43 = t328;
    *(uint8_t*)0x7fff001fef42 = t329;
    *(uint8_t*)0x7fff001fef41 = t330;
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
    *(uint8_t*)0x7fff001fef67 = t331;
    *(uint8_t*)0x7fff001fef66 = t332;
    *(uint8_t*)0x7fff001fef65 = t333;
    *(uint8_t*)0x7fff001fef64 = t334;
    *(uint8_t*)0x7fff001fef63 = t335;
    *(uint8_t*)0x7fff001fef62 = t336;
    *(uint8_t*)0x7fff001fef61 = t337;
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
    *(uint8_t*)0x7fff001fef97 = t338;
    *(uint8_t*)0x7fff001fef96 = t339;
    *(uint8_t*)0x7fff001fef95 = t340;
    *(uint8_t*)0x7fff001fef94 = t341;
    *(uint8_t*)0x7fff001fef93 = t342;
    *(uint8_t*)0x7fff001fef92 = t343;
    *(uint8_t*)0x7fff001fef91 = t344;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t345;
    *(uint8_t*)0x7fff001fef9e = t346;
    *(uint8_t*)0x7fff001fef9d = t347;
    *(uint8_t*)0x7fff001fef9c = t348;
    *(uint8_t*)0x7fff001fef9b = t349;
    *(uint8_t*)0x7fff001fef9a = t350;
    *(uint8_t*)0x7fff001fef99 = t351;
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
    *(uint8_t*)0x7fff001fefb7 = t352;
    *(uint8_t*)0x7fff001fefb6 = t353;
    *(uint8_t*)0x7fff001fefb5 = t354;
    *(uint8_t*)0x7fff001fefb4 = t355;
    *(uint8_t*)0x7fff001fefb3 = t356;
    *(uint8_t*)0x7fff001fefb2 = t357;
    *(uint8_t*)0x7fff001fefb1 = t358;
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

    // 0x140413998: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14282b23e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14282b24f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c44327: push rbp
    *(uint8_t*)0x7fff001fee37 = t331;
    *(uint8_t*)0x7fff001fee36 = t332;
    *(uint8_t*)0x7fff001fee35 = t333;
    *(uint8_t*)0x7fff001fee34 = t334;
    *(uint8_t*)0x7fff001fee33 = t335;
    *(uint8_t*)0x7fff001fee32 = t336;
    *(uint8_t*)0x7fff001fee31 = t337;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c44363: cmp r9, rax
    *(bytes<0>*)<sym> = 0x45ee6a4b5c642583;

    // 0x140c44369: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2824;

    // 0x140c44379: cmp r9, rax
    *(bytes<0>*)<sym> = 0x45ee6a4b5c642584;

    // 0x140c44382: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2854;

    // 0x140c44393: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x140c443ba: cmp r9, rax
    *(bytes<0>*)<sym> = 0xda09780501df0c2;

    // 0x140c443c3: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2931;

    // 0x140c443d4: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0xf8;
    *(uint8_t*)0x7fff001fede6 = 0x12;
    *(uint8_t*)0x7fff001fede5 = 0x76;
    *(uint8_t*)0x7fff001fede4 = 0x76;
    *(uint8_t*)0x7fff001fede3 = 0xe0;
    *(uint8_t*)0x7fff001fede2 = 0xba;
    *(uint8_t*)0x7fff001fede1 = 0x77;
    *(uint64_t*)0x7fff001fede0 = v2796;

    // 0x140c443f8: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3012;

    // 0x140c443fc: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x140c44415: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x140c4443b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3102;

    // 0x140c4449b: mov dword ptr [rbp - 0x18], r13d
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x140c444ac: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c444b2: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x47693e;

    // 0x140c4450d: cmp qword ptr [rbp - 0x20], r11
    *(bytes<0>*)<sym> = v3102;

    // 0x140c44515: cmp rcx, r11
    *(bytes<0>*)<sym> = v3155;

    // 0x140c4453a: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c44549: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c44557: cmp r8d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x7d71c8;

    // 0x140c44569: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v3594;

    // 0x140c44588: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x30;
    *(uint8_t*)0x7fff001fed3e = 0x51;
    *(uint8_t*)0x7fff001fed3d = 0x7e;
    *(uint8_t*)0x7fff001fed3c = 0xb8;
    *(uint8_t*)0x7fff001fed3b = 0xe4;
    *(uint8_t*)0x7fff001fed3a = 0x47;
    *(uint8_t*)0x7fff001fed39 = 0x69;
    *(uint64_t*)0x7fff001fed38 = v3639;

    // 0x140c445ba: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x30;
    *(uint8_t*)0x7fff001fed46 = 0x51;
    *(uint8_t*)0x7fff001fed45 = 0x7e;
    *(uint8_t*)0x7fff001fed44 = 0xb8;
    *(uint8_t*)0x7fff001fed43 = 0xe4;
    *(uint8_t*)0x7fff001fed42 = 0x47;
    *(uint8_t*)0x7fff001fed41 = 0x69;
    *(uint64_t*)0x7fff001fed40 = v3699;

    // 0x140c44658: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3816;

    // 0x140c446b9: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1301c5f4a435a689;

    // 0x140c446c9: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4017;

    // 0x140c446d9: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1f52bb2b6ef4a4ec;

    // 0x140c44776: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t359;
    *(uint8_t*)0x7fff001fed4e = t360;
    *(uint8_t*)0x7fff001fed4d = t361;
    *(uint8_t*)0x7fff001fed4c = t362;
    *(uint8_t*)0x7fff001fed4b = t363;
    *(uint8_t*)0x7fff001fed4a = t364;
    *(uint8_t*)0x7fff001fed49 = t365;
    *(uint64_t*)0x7fff001fed48 = v4209;

    // 0x140c44787: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t366;
    *(uint8_t*)0x7fff001fedf6 = t367;
    *(uint8_t*)0x7fff001fedf5 = t368;
    *(uint8_t*)0x7fff001fedf4 = t369;
    *(uint8_t*)0x7fff001fedf3 = t370;
    *(uint8_t*)0x7fff001fedf2 = t371;
    *(uint8_t*)0x7fff001fedf1 = t372;
    *(uint64_t*)0x7fff001fedf0 = v4156;

    // 0x140c4479b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t373;
    *(uint8_t*)0x7fff001fed56 = t374;
    *(uint8_t*)0x7fff001fed55 = t375;
    *(uint8_t*)0x7fff001fed54 = t376;
    *(uint8_t*)0x7fff001fed53 = t377;
    *(uint8_t*)0x7fff001fed52 = t378;
    *(uint8_t*)0x7fff001fed51 = t379;
    *(uint64_t*)0x7fff001fed50 = v4260;

    // 0x140c447de: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t380;
    *(uint8_t*)0x7fff001fed5e = t381;
    *(uint8_t*)0x7fff001fed5d = t382;
    *(uint8_t*)0x7fff001fed5c = t383;
    *(uint8_t*)0x7fff001fed5b = t384;
    *(uint8_t*)0x7fff001fed5a = t385;
    *(uint8_t*)0x7fff001fed59 = t386;
    *(uint64_t*)0x7fff001fed58 = v4340;

    // 0x140c44827: and r10d, eax
    *(bytes<0>*)<sym> = t387;

    // 0x140c4482d: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t388;
    *(uint8_t*)0x7fff001fedce = t389;
    *(uint8_t*)0x7fff001fedcd = t390;
    *(uint8_t*)0x7fff001fedcc = t391;
    *(uint8_t*)0x7fff001fedcb = t392;
    *(uint8_t*)0x7fff001fedca = t393;
    *(uint8_t*)0x7fff001fedc9 = t394;
    *(uint64_t*)0x7fff001fedc8 = v4437;

    // 0x140c44874: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t395;
    *(uint8_t*)0x7fff001fedc6 = t396;
    *(uint8_t*)0x7fff001fedc5 = t397;
    *(uint8_t*)0x7fff001fedc4 = t398;
    *(uint8_t*)0x7fff001fedc3 = t399;
    *(uint8_t*)0x7fff001fedc2 = t400;
    *(uint8_t*)0x7fff001fedc1 = t401;
    *(uint64_t*)0x7fff001fedc0 = v4394;

    // 0x140c44900: cmp r14, rcx
    *(bytes<0>*)<sym> = t402;

    // 0x140c4490d: movzx ecx, r8b
    *(bytes<0>*)<sym> = t403;
    *(bytes<0>*)<sym> = t404;

    // 0x140c44911: and r9d, ecx
    *(bytes<0>*)<sym> = t405;

    // 0x140c44914: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t406;
    *(uint8_t*)0x7fff001fee26 = t407;
    *(uint8_t*)0x7fff001fee25 = t408;
    *(uint8_t*)0x7fff001fee24 = t409;
    *(uint8_t*)0x7fff001fee23 = t410;
    *(uint8_t*)0x7fff001fee22 = t411;
    *(uint8_t*)0x7fff001fee21 = t412;
    *(uint64_t*)0x7fff001fee20 = v4717;

    // 0x140c4491c: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4735;

    // 0x140c44928: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4755;

    // 0x140c44936: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4775;

    // 0x140c44943: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t413;
    *(uint8_t*)0x7fff001fed96 = t414;
    *(uint8_t*)0x7fff001fed95 = t415;
    *(uint8_t*)0x7fff001fed94 = t416;
    *(uint8_t*)0x7fff001fed93 = t417;
    *(uint8_t*)0x7fff001fed92 = t418;
    *(uint8_t*)0x7fff001fed91 = t419;
    *(uint64_t*)0x7fff001fed90 = v4800;

    // 0x140c4494e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4818;

    // 0x140c4495b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t420;
    *(uint8_t*)0x7fff001fed7e = t421;
    *(uint8_t*)0x7fff001fed7d = t422;
    *(uint8_t*)0x7fff001fed7c = t423;
    *(uint8_t*)0x7fff001fed7b = t424;
    *(uint8_t*)0x7fff001fed7a = t425;
    *(uint8_t*)0x7fff001fed79 = t426;
    *(uint64_t*)0x7fff001fed78 = v4840;

    // 0x140c44a92: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t427;
    *(uint8_t*)0x7fff001feda6 = t428;
    *(uint8_t*)0x7fff001feda5 = t429;
    *(uint8_t*)0x7fff001feda4 = t430;
    *(uint8_t*)0x7fff001feda3 = t431;
    *(uint8_t*)0x7fff001feda2 = t432;
    *(uint8_t*)0x7fff001feda1 = t433;
    *(uint64_t*)0x7fff001feda0 = v5148;

    // 0x140c44aa1: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t434;
    *(uint8_t*)0x7fff001fed8e = t435;
    *(uint8_t*)0x7fff001fed8d = t436;
    *(uint8_t*)0x7fff001fed8c = t437;
    *(uint8_t*)0x7fff001fed8b = t438;
    *(uint8_t*)0x7fff001fed8a = t439;
    *(uint8_t*)0x7fff001fed89 = t440;
    *(uint64_t*)0x7fff001fed88 = v5163;

    // 0x140c44ab0: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t441;
    *(uint8_t*)0x7fff001fed86 = t442;
    *(uint8_t*)0x7fff001fed85 = t443;
    *(uint8_t*)0x7fff001fed84 = t444;
    *(uint8_t*)0x7fff001fed83 = t445;
    *(uint8_t*)0x7fff001fed82 = t446;
    *(uint8_t*)0x7fff001fed81 = t447;
    *(uint64_t*)0x7fff001fed80 = v5178;

    // 0x140c44aba: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t448;
    *(uint8_t*)0x7fff001fed6e = t449;
    *(uint8_t*)0x7fff001fed6d = t450;
    *(uint8_t*)0x7fff001fed6c = t451;
    *(uint8_t*)0x7fff001fed6b = t452;
    *(uint8_t*)0x7fff001fed6a = t453;
    *(uint8_t*)0x7fff001fed69 = t454;
    *(uint64_t*)0x7fff001fed68 = v5193;

    // 0x140c44ae8: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t455;
    *(uint8_t*)0x7fff001fedae = t456;
    *(uint8_t*)0x7fff001fedad = t457;
    *(uint8_t*)0x7fff001fedac = t458;
    *(uint8_t*)0x7fff001fedab = t459;
    *(uint8_t*)0x7fff001fedaa = t460;
    *(uint8_t*)0x7fff001feda9 = t461;
    *(uint64_t*)0x7fff001feda8 = v4898;

    // 0x140c44b1e: cmp r13, rax
    *(bytes<0>*)<sym> = t462;

    // 0x140c44b4b: and r11d, r12d
    *(bytes<0>*)<sym> = t463;

    // 0x140c44b59: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x50;
    *(uint8_t*)0x7fff001fed9e = 0x23;
    *(uint8_t*)0x7fff001fed9d = 0xb4;
    *(uint8_t*)0x7fff001fed9c = 0x41;
    *(uint8_t*)0x7fff001fed9b = 0xa4;
    *(uint8_t*)0x7fff001fed9a = 0x30;
    *(uint8_t*)0x7fff001fed99 = 0xef;
    *(uint64_t*)0x7fff001fed98 = v5386;

    // 0x140c44b6e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5412;

    // 0x140c44ba8: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1f52bb2b6ef4a4eb;

    // 0x140c44bab: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140c44c88: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x2;
    *(uint8_t*)0x7fff001fedf6 = 0xbd;
    *(uint8_t*)0x7fff001fedf5 = 0xe7;
    *(uint8_t*)0x7fff001fedf4 = 0x37;
    *(uint8_t*)0x7fff001fedf3 = 0xbd;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x77;
    *(uint64_t*)0x7fff001fedf0 = v5742;

    // 0x140c44ca7: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t464;
    *(uint8_t*)0x7fff001fee06 = t465;
    *(uint8_t*)0x7fff001fee05 = t466;
    *(uint8_t*)0x7fff001fee04 = t467;
    *(uint8_t*)0x7fff001fee03 = t468;
    *(uint8_t*)0x7fff001fee02 = t469;
    *(uint8_t*)0x7fff001fee01 = t470;
    *(uint64_t*)0x7fff001fee00 = v5785;

    // 0x140c44cab: mov eax, r8d
    *(bytes<0>*)<sym> = t471;

    // 0x140c44cae: and eax, 0xa8ca527a
    *(bytes<0>*)<sym> = t472;

    // 0x140c44ce2: and r8d, 0x5e9c96d
    *(bytes<0>*)<sym> = t473;

    // 0x140c44ce9: cmp r15, rdx
    *(bytes<0>*)<sym> = t474;

    // 0x140c44cec: adc r13d, 0
    *(bytes<0>*)<sym> = t475;

    // 0x140c44cf3: cmp r15, rbx
    *(bytes<0>*)<sym> = t476;

    // 0x140c44cf6: sbb r13d, r8d
    *(bytes<0>*)<sym> = t477;

    // 0x140c44d19: mov qword ptr [rdx + rax], r15
    *(uint8_t*)0x7fff001ff00f = 0x30;
    *(uint8_t*)0x7fff001ff00e = 0x51;
    *(uint8_t*)0x7fff001ff00d = 0x7e;
    *(uint8_t*)0x7fff001ff00c = 0xb8;
    *(uint8_t*)0x7fff001ff00b = 0xe4;
    *(uint8_t*)0x7fff001ff00a = 0x47;
    *(uint8_t*)0x7fff001ff009 = 0x69;
    *(uint64_t*)0x7fff001ff008 = v5919;

    // 0x140c44d1d: add r13d, 0x22f4e4b6
    *(bytes<0>*)<sym> = t478;

    // 0x140c44d2f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t479;
    *(uint8_t*)0x7fff001fedee = t480;
    *(uint8_t*)0x7fff001feded = t481;
    *(uint8_t*)0x7fff001fedec = t482;
    *(uint8_t*)0x7fff001fedeb = t483;
    *(uint8_t*)0x7fff001fedea = t484;
    *(uint8_t*)0x7fff001fede9 = t485;
    *(uint64_t*)0x7fff001fede8 = v5955;

    // 0x140c44ddb: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t486;
    *(uint8_t*)0x7fff001fee46 = t487;
    *(uint8_t*)0x7fff001fee45 = t488;
    *(uint8_t*)0x7fff001fee44 = t489;
    *(uint8_t*)0x7fff001fee43 = t490;
    *(uint8_t*)0x7fff001fee42 = t491;
    *(uint8_t*)0x7fff001fee41 = t492;
    *(uint64_t*)0x7fff001fee40 = v6153;

    // 0x140c44dde: mov qword ptr [rcx + 8], r15
    *(uint8_t*)0x7fff001fee4f = t493;
    *(uint8_t*)0x7fff001fee4e = t494;
    *(uint8_t*)0x7fff001fee4d = t495;
    *(uint8_t*)0x7fff001fee4c = t496;
    *(uint8_t*)0x7fff001fee4b = t497;
    *(uint8_t*)0x7fff001fee4a = t498;
    *(uint8_t*)0x7fff001fee49 = t499;
    *(uint64_t*)0x7fff001fee48 = v6107;

    // 0x140c44de9: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t500;
    *(uint8_t*)0x7fff001fee76 = t501;
    *(uint8_t*)0x7fff001fee75 = t502;
    *(uint8_t*)0x7fff001fee74 = t503;
    *(uint8_t*)0x7fff001fee73 = t504;
    *(uint8_t*)0x7fff001fee72 = t505;
    *(uint8_t*)0x7fff001fee71 = t506;
    *(uint64_t*)0x7fff001fee70 = v6177;

    // 0x140c44df5: movzx edx, dl
    *(bytes<0>*)<sym> = t507;
    *(bytes<0>*)<sym> = t508;

    // 0x140c44e1e: mov qword ptr [rcx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t509;
    *(uint8_t*)0x7fff001fee96 = t510;
    *(uint8_t*)0x7fff001fee95 = t511;
    *(uint8_t*)0x7fff001fee94 = t512;
    *(uint8_t*)0x7fff001fee93 = t513;
    *(uint8_t*)0x7fff001fee92 = t514;
    *(uint8_t*)0x7fff001fee91 = t515;
    *(uint64_t*)0x7fff001fee90 = v6233;

    // 0x140c44e46: mov qword ptr [rcx + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t516;
    *(uint8_t*)0x7fff001feece = t517;
    *(uint8_t*)0x7fff001feecd = t518;
    *(uint8_t*)0x7fff001feecc = t519;
    *(uint8_t*)0x7fff001feecb = t520;
    *(uint8_t*)0x7fff001feeca = t521;
    *(uint8_t*)0x7fff001feec9 = t522;
    *(uint64_t*)0x7fff001feec8 = v6264;

    // 0x140c44e97: mov qword ptr [rcx + 0xa8], r14
    *(uint8_t*)0x7fff001feeef = t523;
    *(uint8_t*)0x7fff001feeee = t524;
    *(uint8_t*)0x7fff001feeed = t525;
    *(uint8_t*)0x7fff001feeec = t526;
    *(uint8_t*)0x7fff001feeeb = t527;
    *(uint8_t*)0x7fff001feeea = t528;
    *(uint8_t*)0x7fff001feee9 = t529;
    *(uint64_t*)0x7fff001feee8 = v6329;

    // 0x140c44f10: mov qword ptr [rcx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t530;
    *(uint8_t*)0x7fff001fef36 = t531;
    *(uint8_t*)0x7fff001fef35 = t532;
    *(uint8_t*)0x7fff001fef34 = t533;
    *(uint8_t*)0x7fff001fef33 = t534;
    *(uint8_t*)0x7fff001fef32 = t535;
    *(uint8_t*)0x7fff001fef31 = t536;
    *(uint64_t*)0x7fff001fef30 = v6438;

    // 0x140c44f1e: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t537;
    *(uint8_t*)0x7fff001fef66 = t538;
    *(uint8_t*)0x7fff001fef65 = t539;
    *(uint8_t*)0x7fff001fef64 = t540;
    *(uint8_t*)0x7fff001fef63 = t541;
    *(uint8_t*)0x7fff001fef62 = t542;
    *(uint8_t*)0x7fff001fef61 = t543;
    *(uint64_t*)0x7fff001fef60 = v6459;

    // 0x140c44f2c: mov qword ptr [rcx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t544;
    *(uint8_t*)0x7fff001fef96 = t545;
    *(uint8_t*)0x7fff001fef95 = t546;
    *(uint8_t*)0x7fff001fef94 = t547;
    *(uint8_t*)0x7fff001fef93 = t548;
    *(uint8_t*)0x7fff001fef92 = t549;
    *(uint8_t*)0x7fff001fef91 = t550;
    *(uint64_t*)0x7fff001fef90 = v6472;

    // 0x140c44f99: mov qword ptr [rcx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t551;
    *(uint8_t*)0x7fff001fef9e = t552;
    *(uint8_t*)0x7fff001fef9d = t553;
    *(uint8_t*)0x7fff001fef9c = t554;
    *(uint8_t*)0x7fff001fef9b = t555;
    *(uint8_t*)0x7fff001fef9a = t556;
    *(uint8_t*)0x7fff001fef99 = t557;
    *(uint64_t*)0x7fff001fef98 = v6578;

    // 0x140c4504c: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t558;
    *(uint8_t*)0x7fff001fefde = t559;
    *(uint8_t*)0x7fff001fefdd = t560;
    *(uint8_t*)0x7fff001fefdc = t561;
    *(uint8_t*)0x7fff001fefdb = t562;
    *(uint8_t*)0x7fff001fefda = t563;
    *(uint8_t*)0x7fff001fefd9 = t564;
    *(uint64_t*)0x7fff001fefd8 = v6799;

    // 0x1403b77b3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x77;
    *(uint64_t*)0x7fff001fee38 = 0x1403b77b8;

    // 0x1403b77c0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x77;
    *(uint64_t*)0x7fff001feff8 = 0x1403b77c4;

    // 0x30517eb8e447693e: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t565;
    *(uint8_t*)0x30517eb8e447693e = t565;

    // 0x30517eb8e4476940: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t566;
    *(uint8_t*)0x30517eb8e447693e = t566;

    // 0x30517eb8e4476942: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t567;
    *(uint8_t*)0x30517eb8e447693e = t567;

    // 0x30517eb8e4476944: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t568;
    *(uint8_t*)0x30517eb8e447693e = t568;

    // 0x30517eb8e4476946: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t569;
    *(uint8_t*)0x30517eb8e447693e = t569;

    // 0x30517eb8e4476948: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t570;
    *(uint8_t*)0x30517eb8e447693e = t570;

    // 0x30517eb8e447694a: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t571;
    *(uint8_t*)0x30517eb8e447693e = t571;

    // 0x30517eb8e447694c: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t572;
    *(uint8_t*)0x30517eb8e447693e = t572;

    // 0x30517eb8e447694e: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t573;
    *(uint8_t*)0x30517eb8e447693e = t573;

    // 0x30517eb8e4476950: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t574;
    *(uint8_t*)0x30517eb8e447693e = t574;

    // 0x30517eb8e4476952: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t575;
    *(uint8_t*)0x30517eb8e447693e = t575;

    // 0x30517eb8e4476954: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t576;
    *(uint8_t*)0x30517eb8e447693e = t576;

    // 0x30517eb8e4476956: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t577;
    *(uint8_t*)0x30517eb8e447693e = t577;

    // 0x30517eb8e4476958: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t578;
    *(uint8_t*)0x30517eb8e447693e = t578;

    // 0x30517eb8e447695a: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t579;
    *(uint8_t*)0x30517eb8e447693e = t579;

    // 0x30517eb8e447695c: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t580;
    *(uint8_t*)0x30517eb8e447693e = t580;

    // 0x30517eb8e447695e: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t581;
    *(uint8_t*)0x30517eb8e447693e = t581;

    // 0x30517eb8e4476960: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t582;
    *(uint8_t*)0x30517eb8e447693e = t582;

    // 0x30517eb8e4476962: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t583;
    *(uint8_t*)0x30517eb8e447693e = t583;

    // 0x30517eb8e4476964: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t584;
    *(uint8_t*)0x30517eb8e447693e = t584;

    // 0x30517eb8e4476966: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t585;
    *(uint8_t*)0x30517eb8e447693e = t585;

    // 0x30517eb8e4476968: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t586;
    *(uint8_t*)0x30517eb8e447693e = t586;

    // 0x30517eb8e447696a: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t587;
    *(uint8_t*)0x30517eb8e447693e = t587;

    // 0x30517eb8e447696c: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t588;
    *(uint8_t*)0x30517eb8e447693e = t588;

    // 0x30517eb8e447696e: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t589;
    *(uint8_t*)0x30517eb8e447693e = t589;

    // 0x30517eb8e4476970: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t590;
    *(uint8_t*)0x30517eb8e447693e = t590;

    // 0x30517eb8e4476972: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t591;
    *(uint8_t*)0x30517eb8e447693e = t591;

    // 0x30517eb8e4476974: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t592;
    *(uint8_t*)0x30517eb8e447693e = t592;

    // 0x30517eb8e4476976: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t593;
    *(uint8_t*)0x30517eb8e447693e = t593;

    // 0x30517eb8e4476978: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t594;
    *(uint8_t*)0x30517eb8e447693e = t594;

    // 0x30517eb8e447697a: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t595;
    *(uint8_t*)0x30517eb8e447693e = t595;

    // 0x30517eb8e447697c: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t596;
    *(uint8_t*)0x30517eb8e447693e = t596;

    // 0x30517eb8e447697e: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t597;
    *(uint8_t*)0x30517eb8e447693e = t597;

    // 0x30517eb8e4476980: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t598;
    *(uint8_t*)0x30517eb8e447693e = t598;

    // 0x30517eb8e4476982: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t599;
    *(uint8_t*)0x30517eb8e447693e = t599;

    // 0x30517eb8e4476984: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t600;
    *(uint8_t*)0x30517eb8e447693e = t600;

    // 0x30517eb8e4476986: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t601;
    *(uint8_t*)0x30517eb8e447693e = t601;

    // 0x30517eb8e4476988: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t602;
    *(uint8_t*)0x30517eb8e447693e = t602;

    // 0x30517eb8e447698a: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t603;
    *(uint8_t*)0x30517eb8e447693e = t603;

    // 0x30517eb8e447698c: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t604;
    *(uint8_t*)0x30517eb8e447693e = t604;

    // 0x30517eb8e447698e: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t605;
    *(uint8_t*)0x30517eb8e447693e = t605;

    // 0x30517eb8e4476990: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t606;
    *(uint8_t*)0x30517eb8e447693e = t606;

    // 0x30517eb8e4476992: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = t607;
    *(uint8_t*)0x30517eb8e447693e = t607;
```
