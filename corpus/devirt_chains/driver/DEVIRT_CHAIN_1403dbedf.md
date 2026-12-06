# Devirtualized pseudocode — chain driver_1403dbedf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dbedf` |
| seed | `0x58fb914711dc5789` |
| insns_emulated | `3501` |
| expected_insns | `901` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8ce67` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 854 |
| raw mem_writes | 6184 |
| stmts after lifting | 2046 |
| constant-only writes before fold | 1121 |
| constant-only writes after fold  | 1121 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 565 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.81 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8ce69
```

## CSE common sub-expressions

```
    t1 = (v3990 ^ v3988)
    t2 = (v3992 * v3988)
    t3 = (v4003 >> 0x3c)
    t4 = (v4012 >> 0x20)
    t5 = (v4014 >> (zext<64>(extract<7:0>(v4005)) & 0x3f))
    t6 = (v4021 ^ v3999)
    t7 = (v4047 * v3988)
    t8 = (v4060 ^ v4058)
    t9 = (v4062 * v4058)
   t10 = (v4073 >> 0x3c)
   t11 = (v4082 >> 0x20)
   t12 = (v4084 >> (zext<64>(extract<7:0>(v4075)) & 0x3f))
   t13 = (v4091 ^ v4069)
   t14 = (v4098 * v4058)
   t15 = (v4054 ^ v4105)
   t16 = (v4116 + v4109)
   t17 = (v4128 ^ v4126)
   t18 = (v4130 * v4126)
   t19 = (v4141 >> 0x3c)
   t20 = (v4150 >> 0x20)
   t21 = (v4152 >> (zext<64>(extract<7:0>(v4143)) & 0x3f))
   t22 = (v4159 ^ v4137)
   t23 = (v4166 * v4126)
   t24 = (v4173 ^ v4105)
   t25 = (v4186 ^ v4184)
   t26 = (v4188 * v4184)
   t27 = (v4199 >> 0x3c)
   t28 = (v4208 >> 0x20)
   t29 = (v4210 >> (zext<64>(extract<7:0>(v4201)) & 0x3f))
   t30 = (v4224 ^ v4177)
   t31 = (v4217 ^ v4195)
   t32 = (v4233 * v4184)
   t33 = (v4240 ^ v4105)
   t34 = (v4251 ^ v4244)
   t35 = (v4253 | v4226)
   t36 = concat(0x0, ((v4355 == 1) ? 0x1 : 0x0))
   t37 = (v4361 ^ v4359)
   t38 = (v4363 * v4359)
   t39 = (v4374 >> 0x3c)
   t40 = (v4383 >> 0x20)
   t41 = (v4385 >> (zext<64>(extract<7:0>(v4376)) & 0x3f))
   t42 = (v4392 ^ v4370)
   t43 = (v4399 * v4359)
   t44 = (v4406 ^ v4105)
   t45 = concat(0x0, ((v4432 == 1) ? 0x1 : 0x0))
   t46 = (v4440 ^ v4438)
   t47 = (v4442 * v4438)
   t48 = (v4453 >> 0x3c)
   t49 = (v4462 >> 0x20)
   t50 = (v4464 >> (zext<64>(extract<7:0>(v4455)) & 0x3f))
   t51 = zext<?>(v4597)
   t52 = (v4471 ^ v4449)
   t53 = (v4618 * v4438)
   t54 = (v4633 ^ v4629)
   t55 = (v4635 * v4629)
   t56 = (v4646 >> 0x3c)
   t57 = (v4655 >> 0x20)
   t58 = (v4657 >> (zext<64>(extract<7:0>(v4648)) & 0x3f))
   t59 = (v4664 ^ v4642)
   t60 = (v4671 * v4629)
   t61 = (v4625 ^ v4678)
   t62 = (v4691 ^ v4689)
   t63 = (v4693 * v4689)
   t64 = (v4704 >> 0x3c)
   t65 = (v4713 >> 0x20)
   t66 = (v4715 >> (zext<64>(extract<7:0>(v4706)) & 0x3f))
   t67 = (v4729 ^ v4682)
   t68 = (v4722 ^ v4700)
   t69 = (v4738 * v4689)
   t70 = (v4745 ^ v4678)
   t71 = (v4756 ^ v4749)
   t72 = (v4758 | v4731)
   t73 = (v4774 ^ v4772)
   t74 = (v4787 * v4772)
   t75 = (v4798 >> 0x3c)
   t76 = (v4807 >> 0x20)
   t77 = (v4809 >> (zext<64>(extract<7:0>(v4800)) & 0x3f))
   t78 = (v4816 ^ v4794)
   t79 = (v4823 * v4772)
   t80 = (v4830 ^ v4678)
   t81 = (v4841 ^ v4834)
   t82 = (v4118 * v4605)
   t83 = (v4878 - v4850)
   t84 = (v4843 | v4765)
   t85 = concat(0x0, ((v4904 == 1) ? 0x1 : 0x0))
   t86 = (v4631 ^ v4959)
   t87 = (v4961 * v4959)
   t88 = (v4972 >> 0x3c)
   t89 = (v4981 >> 0x20)
   t90 = (v4983 >> (zext<64>(extract<7:0>(v4974)) & 0x3f))
   t91 = (v4990 ^ v4968)
   t92 = (v5015 * v4959)
   t93 = (v5022 ^ v4678)
   t94 = (v5052 - v5044)
   t95 = (v5062 + v5054)
   t96 = (v5090 ^ v5086)
   t97 = (v5092 * v5086)
   t98 = (v5103 >> 0x3c)
   t99 = (v5112 >> 0x20)
  t100 = (v5114 >> (zext<64>(extract<7:0>(v5105)) & 0x3f))
  t101 = (v5121 ^ v5099)
  t102 = (v5137 ^ v5135)
  t103 = (v5139 * v5135)
  t104 = (v5150 >> 0x3c)
  t105 = (v5159 >> 0x20)
  t106 = (v5161 >> (zext<64>(extract<7:0>(v5152)) & 0x3f))
  t107 = (v5128 * v5086)
  t108 = (v5168 ^ v5146)
  t109 = (v5179 * v5135)
  t110 = (v5175 ^ v5186)
  t111 = (v5199 ^ v5197)
  t112 = (v5203 * v5197)
  t113 = (v5214 >> 0x3c)
  t114 = (v5223 >> 0x20)
  t115 = (v5225 >> (zext<64>(extract<7:0>(v5216)) & 0x3f))
  t116 = (v5239 ^ v5190)
  t117 = (v5232 ^ v5210)
  t118 = (v5261 * v5197)
  t119 = (v5268 ^ v5186)
  t120 = (v5279 ^ v5272)
  t121 = (v5312 - v5084)
  t122 = (v5339 | v5281)
  t123 = concat(extract<63:8>(v5248), ((v5346 == 1) ? 0x1 : 0x0))
  t124 = (v5352 ^ v5350)
  t125 = (v5354 * v5350)
  t126 = (v5365 >> 0x3c)
  t127 = (v5374 >> 0x20)
  t128 = (v5376 >> (zext<64>(extract<7:0>(v5367)) & 0x3f))
  t129 = concat(extract<63:8>(v5248), 0x0)
  t130 = (v5383 ^ v5361)
  t131 = (v5414 * v5350)
  t132 = (v5421 ^ v5186)
  t133 = (v5432 ^ v5425)
  t134 = concat(0x0, ((v5439 == 1) ? 0x1 : 0x0))
  t135 = (v5480 ^ v5478)
  t136 = (v5482 * v5478)
  t137 = (v5493 >> 0x3c)
  t138 = (v5502 >> 0x20)
  t139 = (v5504 >> (zext<64>(extract<7:0>(v5495)) & 0x3f))
  t140 = (v5511 ^ v5489)
  t141 = (v5518 * v5478)
  t142 = (v5525 ^ v5186)
  t143 = (v5547 - v5084)
  t144 = (v5578 + v5570)
  t145 = (v5809 - v5801)
  t146 = (v5996 - v5084)
  t147 = (v6030 + v6022)
  t148 = (v5801 + v4480)
  t149 = (v6048 + v6060)
  t150 = (v6062 + v6070)
  t151 = (v6088 * v6090)
  t152 = (v6096 * v6090)
  t153 = (v6090 - v6102)
  t154 = (v6112 * v6104)
  t155 = (v6114 + v6102)
  t156 = (v6092 - v6138)
  t157 = (v6098 - v6138)
  t158 = -(v6138)
  t159 = (v6104 - v6212)
  t160 = (v6310 | v5281)
  t161 = (v6321 - v6319)
  t162 = concat(extract<63:8>(v6282), 0x1)
  t163 = concat(extract<63:8>(v6282), 0x89)
  t164 = (v6356 + v6319)
  t165 = concat(extract<63:8>(v6319), 0x1)
  t166 = (v6312 | v5241)
  t167 = concat(extract<63:8>(v6302), ((v6399 == 0) ? 0x1 : 0x0))
  t168 = concat(extract<63:8>(v6302), (((v6399 == 0) ? 0x1 : 0x0) | 0x1))
  t169 = concat(extract<63:8>(v6302), ((((v6399 == 0) ? 0x1 : 0x0) | 0x1) & 0x89))
  t170 = zext<?>(v6453)
  t171 = (v6463 * v6456)
  t172 = (v6582 & v6592)
  t173 = (v6571 >> 0x22)
  t174 = zext<?>(v6626)
  t175 = zext<?>(v6642)
  t176 = zext<?>(v6666)
  t177 = (v6667 << 0x22)
  t178 = (v6689 - v6682)
  t179 = (v6699 + v6682)
  t180 = (v6746 * v6738)
  t181 = (v6736 + v6748)
  t182 = -(v6752)
  t183 = (v6738 - v6798)
  t184 = (v6863 * v6456)
  t185 = (v6898 * v6456)
  t186 = (v6964 + v5026)
  t187 = (v7115 + v5529)
  t188 = (v7284 + v6080)
  t189 = extract<63:56>(v2048)
  t190 = extract<55:48>(v2048)
  t191 = extract<47:40>(v2048)
  t192 = extract<39:32>(v2048)
  t193 = extract<31:24>(v2048)
  t194 = extract<23:16>(v2048)
  t195 = extract<15:8>(v2048)
  t196 = extract<63:56>(v2050)
  t197 = extract<55:48>(v2050)
  t198 = extract<47:40>(v2050)
  t199 = extract<39:32>(v2050)
  t200 = extract<31:24>(v2050)
  t201 = extract<23:16>(v2050)
  t202 = extract<15:8>(v2050)
  t203 = extract<63:56>(v2054)
  t204 = extract<55:48>(v2054)
  t205 = extract<47:40>(v2054)
  t206 = extract<39:32>(v2054)
  t207 = extract<31:24>(v2054)
  t208 = extract<23:16>(v2054)
  t209 = extract<15:8>(v2054)
  t210 = extract<63:56>(v2058)
  t211 = extract<55:48>(v2058)
  t212 = extract<47:40>(v2058)
  t213 = extract<39:32>(v2058)
  t214 = extract<31:24>(v2058)
  t215 = extract<23:16>(v2058)
  t216 = extract<15:8>(v2058)
  t217 = extract<63:56>(v2056)
  t218 = extract<55:48>(v2056)
  t219 = extract<47:40>(v2056)
  t220 = extract<39:32>(v2056)
  t221 = extract<31:24>(v2056)
  t222 = extract<23:16>(v2056)
  t223 = extract<15:8>(v2056)
  t224 = extract<63:56>(v2051)
  t225 = extract<55:48>(v2051)
  t226 = extract<47:40>(v2051)
  t227 = extract<39:32>(v2051)
  t228 = extract<31:24>(v2051)
  t229 = extract<23:16>(v2051)
  t230 = extract<15:8>(v2051)
  t231 = extract<63:56>(v2053)
  t232 = extract<55:48>(v2053)
  t233 = extract<47:40>(v2053)
  t234 = extract<39:32>(v2053)
  t235 = extract<31:24>(v2053)
  t236 = extract<23:16>(v2053)
  t237 = extract<15:8>(v2053)
  t238 = extract<63:56>(v2055)
  t239 = extract<55:48>(v2055)
  t240 = extract<47:40>(v2055)
  t241 = extract<39:32>(v2055)
  t242 = extract<31:24>(v2055)
  t243 = extract<23:16>(v2055)
  t244 = extract<15:8>(v2055)
  t245 = extract<63:56>(v2057)
  t246 = extract<55:48>(v2057)
  t247 = extract<47:40>(v2057)
  t248 = extract<39:32>(v2057)
  t249 = extract<31:24>(v2057)
  t250 = extract<23:16>(v2057)
  t251 = extract<15:8>(v2057)
  t252 = extract<63:56>(v2403)
  t253 = extract<55:48>(v2403)
  t254 = extract<47:40>(v2403)
  t255 = extract<39:32>(v2403)
  t256 = extract<31:24>(v2403)
  t257 = extract<23:16>(v2403)
  t258 = extract<15:8>(v2403)
  t259 = extract<63:56>(v2059)
  t260 = extract<55:48>(v2059)
  t261 = extract<47:40>(v2059)
  t262 = extract<39:32>(v2059)
  t263 = extract<31:24>(v2059)
  t264 = extract<23:16>(v2059)
  t265 = extract<15:8>(v2059)
  t266 = extract<63:56>(v2049)
  t267 = extract<55:48>(v2049)
  t268 = extract<47:40>(v2049)
  t269 = extract<39:32>(v2049)
  t270 = extract<31:24>(v2049)
  t271 = extract<23:16>(v2049)
  t272 = extract<15:8>(v2049)
  t273 = (v4410 - v4417)
  t274 = extract<63:56>(v4493)
  t275 = extract<55:48>(v4493)
  t276 = extract<47:40>(v4493)
  t277 = extract<39:32>(v4493)
  t278 = extract<31:24>(v4493)
  t279 = extract<23:16>(v4493)
  t280 = extract<15:8>(v4493)
  t281 = extract<63:56>(v4506)
  t282 = extract<55:48>(v4506)
  t283 = extract<47:40>(v4506)
  t284 = extract<39:32>(v4506)
  t285 = extract<31:24>(v4506)
  t286 = extract<23:16>(v4506)
  t287 = extract<15:8>(v4506)
  t288 = extract<63:56>(v4519)
  t289 = extract<55:48>(v4519)
  t290 = extract<47:40>(v4519)
  t291 = extract<39:32>(v4519)
  t292 = extract<31:24>(v4519)
  t293 = extract<23:16>(v4519)
  t294 = extract<15:8>(v4519)
  t295 = extract<63:56>(v4532)
  t296 = extract<55:48>(v4532)
  t297 = extract<47:40>(v4532)
  t298 = extract<39:32>(v4532)
  t299 = extract<31:24>(v4532)
  t300 = extract<23:16>(v4532)
  t301 = extract<15:8>(v4532)
  t302 = extract<63:56>(v4545)
  t303 = extract<55:48>(v4545)
  t304 = extract<47:40>(v4545)
  t305 = extract<39:32>(v4545)
  t306 = extract<31:24>(v4545)
  t307 = extract<23:16>(v4545)
  t308 = extract<15:8>(v4545)
  t309 = extract<63:56>(v4558)
  t310 = extract<55:48>(v4558)
  t311 = extract<47:40>(v4558)
  t312 = extract<39:32>(v4558)
  t313 = extract<31:24>(v4558)
  t314 = extract<23:16>(v4558)
  t315 = extract<15:8>(v4558)
  t316 = extract<63:56>(v4571)
  t317 = extract<55:48>(v4571)
  t318 = extract<47:40>(v4571)
  t319 = extract<39:32>(v4571)
  t320 = extract<31:24>(v4571)
  t321 = extract<23:16>(v4571)
  t322 = extract<15:8>(v4571)
  t323 = (extract<31:0>(v4436) & extract<31:0>(v4357))
  t324 = extract<63:56>(v4598)
  t325 = extract<55:48>(v4598)
  t326 = extract<47:40>(v4598)
  t327 = extract<39:32>(v4598)
  t328 = extract<31:24>(v4597)
  t329 = extract<23:16>(v4597)
  t330 = extract<15:8>(v4597)
  t331 = extract<63:56>(v3986)
  t332 = extract<55:48>(v3986)
  t333 = extract<47:40>(v3986)
  t334 = extract<39:32>(v3986)
  t335 = extract<31:24>(v3986)
  t336 = extract<23:16>(v3986)
  t337 = extract<15:8>(v3986)
  t338 = extract<63:56>(v5026)
  t339 = extract<55:48>(v5026)
  t340 = extract<47:40>(v5026)
  t341 = extract<39:32>(v5026)
  t342 = extract<31:24>(v5026)
  t343 = extract<23:16>(v5026)
  t344 = extract<15:8>(v5026)
  t345 = extract<63:56>(v5241)
  t346 = extract<55:48>(v5241)
  t347 = extract<47:40>(v5241)
  t348 = extract<39:32>(v5241)
  t349 = extract<31:24>(v5241)
  t350 = extract<23:16>(v5241)
  t351 = extract<15:8>(v5241)
  t352 = extract<63:56>(v5281)
  t353 = extract<55:48>(v5281)
  t354 = extract<47:40>(v5281)
  t355 = extract<39:32>(v5281)
  t356 = extract<31:24>(v5281)
  t357 = extract<23:16>(v5281)
  t358 = extract<15:8>(v5281)
  t359 = extract<63:56>(v5434)
  t360 = extract<55:48>(v5434)
  t361 = extract<47:40>(v5434)
  t362 = extract<39:32>(v5434)
  t363 = extract<31:24>(v5434)
  t364 = extract<23:16>(v5434)
  t365 = extract<15:8>(v5434)
  t366 = extract<63:56>(v5529)
  t367 = extract<55:48>(v5529)
  t368 = extract<47:40>(v5529)
  t369 = extract<39:32>(v5529)
  t370 = extract<31:24>(v5529)
  t371 = extract<23:16>(v5529)
  t372 = extract<15:8>(v5529)
  t373 = extract<63:56>(v5084)
  t374 = extract<55:48>(v5084)
  t375 = extract<47:40>(v5084)
  t376 = extract<39:32>(v5084)
  t377 = extract<31:24>(v5084)
  t378 = extract<23:16>(v5084)
  t379 = extract<15:8>(v5084)
  t380 = extract<63:56>(v6080)
  t381 = extract<55:48>(v6080)
  t382 = extract<47:40>(v6080)
  t383 = extract<39:32>(v6080)
  t384 = extract<31:24>(v6080)
  t385 = extract<23:16>(v6080)
  t386 = extract<15:8>(v6080)
  t387 = extract<63:56>(v6302)
  t388 = extract<55:48>(v6302)
  t389 = extract<47:40>(v6302)
  t390 = extract<39:32>(v6302)
  t391 = extract<31:24>(v6302)
  t392 = extract<23:16>(v6302)
  t393 = extract<15:8>(v6302)
  t394 = extract<63:56>(v6360)
  t395 = extract<55:48>(v6360)
  t396 = extract<47:40>(v6360)
  t397 = extract<39:32>(v6360)
  t398 = extract<31:24>(v6360)
  t399 = extract<23:16>(v6360)
  t400 = extract<15:8>(v6360)
  t401 = ((((v6399 == 0) ? 0x1 : 0x0) | 0x1) & 0x89)
  t402 = zext<?>(v6452)
  t403 = extract<63:56>(v6469)
  t404 = extract<55:48>(v6469)
  t405 = extract<47:40>(v6469)
  t406 = extract<39:32>(v6469)
  t407 = extract<31:24>(v6469)
  t408 = extract<23:16>(v6469)
  t409 = extract<15:8>(v6469)
  t410 = extract<31:0>(v6617)
  t411 = (extract<31:0>(v6617) + zext<?>(v6636))
  t412 = (v6642 - (v6626 + zext<?>(v6660)))
  t413 = extract<63:56>(v6703)
  t414 = extract<55:48>(v6703)
  t415 = extract<47:40>(v6703)
  t416 = extract<39:32>(v6703)
  t417 = extract<31:24>(v6703)
  t418 = extract<23:16>(v6703)
  t419 = extract<15:8>(v6703)
  t420 = extract<63:56>(v6840)
  t421 = extract<55:48>(v6840)
  t422 = extract<47:40>(v6840)
  t423 = extract<39:32>(v6840)
  t424 = extract<31:24>(v6840)
  t425 = extract<23:16>(v6840)
  t426 = extract<15:8>(v6840)
  t427 = extract<63:56>(v6875)
  t428 = extract<55:48>(v6875)
  t429 = extract<47:40>(v6875)
  t430 = extract<39:32>(v6875)
  t431 = extract<31:24>(v6875)
  t432 = extract<23:16>(v6875)
  t433 = extract<15:8>(v6875)
  t434 = extract<63:56>(v6910)
  t435 = extract<55:48>(v6910)
  t436 = extract<47:40>(v6910)
  t437 = extract<39:32>(v6910)
  t438 = extract<31:24>(v6910)
  t439 = extract<23:16>(v6910)
  t440 = extract<15:8>(v6910)
  t441 = extract<63:56>(v6945)
  t442 = extract<55:48>(v6945)
  t443 = extract<47:40>(v6945)
  t444 = extract<39:32>(v6945)
  t445 = extract<31:24>(v6945)
  t446 = extract<23:16>(v6945)
  t447 = extract<15:8>(v6945)
  t448 = extract<7:0>(v7360)
  t449 = (0x2 * extract<7:0>(v7360))
  t450 = (0x3 * extract<7:0>(v7360))
  t451 = (0x4 * extract<7:0>(v7360))
  t452 = (0x5 * extract<7:0>(v7360))
  t453 = (0x6 * extract<7:0>(v7360))
  t454 = (0x7 * extract<7:0>(v7360))
  t455 = (0x8 * extract<7:0>(v7360))
  t456 = (0x9 * extract<7:0>(v7360))
  t457 = (0xa * extract<7:0>(v7360))
  t458 = (0xb * extract<7:0>(v7360))
  t459 = (0xc * extract<7:0>(v7360))
  t460 = (0xd * extract<7:0>(v7360))
  t461 = (0xe * extract<7:0>(v7360))
  t462 = (0xf * extract<7:0>(v7360))
  t463 = (0x10 * extract<7:0>(v7360))
  t464 = (0x11 * extract<7:0>(v7360))
  t465 = (0x12 * extract<7:0>(v7360))
  t466 = (0x13 * extract<7:0>(v7360))
  t467 = (0x14 * extract<7:0>(v7360))
  t468 = (0x15 * extract<7:0>(v7360))
  t469 = (0x16 * extract<7:0>(v7360))
  t470 = (0x17 * extract<7:0>(v7360))
  t471 = (0x18 * extract<7:0>(v7360))
  t472 = (0x19 * extract<7:0>(v7360))
  t473 = (0x1a * extract<7:0>(v7360))
  t474 = (0x1b * extract<7:0>(v7360))
  t475 = (0x1c * extract<7:0>(v7360))
  t476 = (0x1d * extract<7:0>(v7360))
  t477 = (0x1e * extract<7:0>(v7360))
  t478 = (0x1f * extract<7:0>(v7360))
  t479 = (0x20 * extract<7:0>(v7360))
  t480 = (0x21 * extract<7:0>(v7360))
  t481 = (0x22 * extract<7:0>(v7360))
  t482 = (0x23 * extract<7:0>(v7360))
  t483 = (0x24 * extract<7:0>(v7360))
  t484 = (0x25 * extract<7:0>(v7360))
  t485 = (0x26 * extract<7:0>(v7360))
  t486 = (0x27 * extract<7:0>(v7360))
  t487 = (0x28 * extract<7:0>(v7360))
  t488 = (0x29 * extract<7:0>(v7360))
  t489 = (0x2a * extract<7:0>(v7360))
  t490 = (0x2b * extract<7:0>(v7360))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fd594b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414cc84d: mov rbp, rsp
    rbp = v2770;

    // 0x1414cc857: mov rax, r12
    rax = v2673;

    // 0x1414cc85a: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x1414cc862: mov rdi, qword ptr [rax + 0x198]
    rdi = v2731;

    // 0x1414cc869: mov r9, rax
    r9 = v2792;

    // 0x1414cc8ae: mov rcx, rax
    rcx = v2881;

    // 0x1414cc8d9: mov r8, rsi
    r8 = v2926;

    // 0x1414cc8f7: mov rsi, r12
    rsi = v2794;

    // 0x1414cc90b: sub rdx, rcx
    rdx = v2977;

    // 0x1414cc944: sub rax, rcx
    rax = v2881;

    // 0x1414cc94a: add r10, rcx
    r10 = v3048;

    // 0x1414cc94d: sub rax, rsi
    rax = v3040;

    // 0x1414cc950: add r10, rsi
    r10 = v3056;

    // 0x1414cc953: mov rsi, qword ptr [r9 + 0xf0]
    rsi = v2406;

    // 0x1414cc95e: mov r13, r8
    r13 = v3038;

    // 0x1414cc965: add r10, rax
    r10 = v3072;

    // 0x1414cc98a: mov rax, rsi
    rax = v3127;

    // 0x1414cc990: mov rdi, rax
    rdi = v3138;

    // 0x1414cc993: mov r8, rdx
    r8 = v3139;

    // 0x1414cc9a7: mov rax, rcx
    rax = v3120;

    // 0x1414cc9b0: add rax, rdi
    rax = v3143;

    // 0x1414cc9e2: mov rcx, rax
    rcx = v3173;

    // 0x1414cc9ed: mov r8, rax
    r8 = v3173;

    // 0x1414cca20: mov r15, rax
    r15 = v3173;

    // 0x1414cca94: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2796;

    // 0x1414ccacd: mov rcx, rax
    rcx = v3585;

    // 0x1414ccaf7: imul rdx, rcx
    rdx = v3605;

    // 0x1414ccb22: imul rdx, rcx
    rdx = v3696;

    // 0x1414ccb36: mov rdx, rdi
    rdx = v3541;

    // 0x1414ccb4f: mov r11, qword ptr [rbp - 0x20]
    r11 = v2926;

    // 0x1414ccb57: mov r15, qword ptr [rbp - 0x60]
    r15 = v2792;

    // 0x1414ccb5b: mov rcx, qword ptr [r15 + 0xc0]
    rcx = v2390;

    // 0x1414ccb62: mov rax, rcx
    rax = v3769;

    // 0x1414ccb65: mov rsi, rcx
    rsi = v3769;

    // 0x1414ccb82: sub rcx, rdi
    rcx = v3803;

    // 0x1414ccbc7: sub rcx, rbx
    rcx = v3876;

    // 0x1414ccc1d: mov rdx, rcx
    rdx = v3976;

    // 0x1414ccc20: mov rsi, qword ptr [r15 + 0x88]
    rsi = v2058;

    // 0x1414ccc31: mov r12, rsi
    r12 = v3986;

    // 0x1414ccc34: xor r12, r15
    r12 = t1;

    // 0x1414ccc37: imul r12, r15
    r12 = t2;

    // 0x1414ccc3b: mov rcx, r12
    rcx = v3999;

    // 0x1414ccc3e: shr rcx, 0x3c
    rcx = t3;

    // 0x1414ccc42: mov r11, r12
    r11 = v3999;

    // 0x1414ccc45: shr r11, 0x20
    r11 = t4;

    // 0x1414ccc49: shr r11, cl
    r11 = t5;

    // 0x1414ccc53: xor r11, r12
    r11 = t6;

    // 0x1414ccc56: imul r11, r15
    r11 = t7;

    // 0x1414ccc64: mov r12, rsi
    r12 = v3986;

    // 0x1414ccc67: xor r12, rax
    r12 = t8;

    // 0x1414ccc6a: imul r12, rax
    r12 = t9;

    // 0x1414ccc6e: mov rcx, r12
    rcx = v4069;

    // 0x1414ccc71: shr rcx, 0x3c
    rcx = t10;

    // 0x1414ccc75: mov r15, r12
    r15 = v4069;

    // 0x1414ccc78: shr r15, 0x20
    r15 = t11;

    // 0x1414ccc7c: shr r15, cl
    r15 = t12;

    // 0x1414ccc7f: xor r15, r12
    r15 = t13;

    // 0x1414ccc82: imul r15, rax
    r15 = t14;

    // 0x1414ccc86: xor r11, r15
    r11 = t15;

    // 0x1414ccc93: add r8, r11
    r8 = t16;

    // 0x1414ccca0: mov r14, rsi
    r14 = v3986;

    // 0x1414ccca3: xor r14, r12
    r14 = t17;

    // 0x1414ccca6: imul r14, r12
    r14 = t18;

    // 0x1414cccaa: mov rcx, r14
    rcx = v4137;

    // 0x1414cccad: shr rcx, 0x3c
    rcx = t19;

    // 0x1414cccb1: mov r11, r14
    r11 = v4137;

    // 0x1414cccb4: shr r11, 0x20
    r11 = t20;

    // 0x1414cccb8: shr r11, cl
    r11 = t21;

    // 0x1414cccbb: xor r11, r14
    r11 = t22;

    // 0x1414cccbe: imul r11, r12
    r11 = t23;

    // 0x1414cccc2: xor r11, r15
    r11 = t24;

    // 0x1414ccccf: mov rax, rsi
    rax = v3986;

    // 0x1414cccd2: xor rax, r14
    rax = t25;

    // 0x1414cccd5: imul rax, r14
    rax = t26;

    // 0x1414cccd9: mov rcx, rax
    rcx = v4195;

    // 0x1414cccdc: shr rcx, 0x3c
    rcx = t27;

    // 0x1414ccce0: mov r12, rax
    r12 = v4195;

    // 0x1414ccce3: shr r12, 0x20
    r12 = t28;

    // 0x1414ccce7: shr r12, cl
    r12 = t29;

    // 0x1414cccf4: xor rcx, r11
    rcx = t30;

    // 0x1414cccf7: xor r12, rax
    r12 = t31;

    // 0x1414cccfa: imul r12, r14
    r12 = t32;

    // 0x1414cccfe: xor r12, r15
    r12 = t33;

    // 0x1414ccd0b: xor rax, r12
    rax = t34;

    // 0x1414ccd13: add r9, qword ptr [rbp - 0x98]
    r9 = v3521;

    // 0x1414ccd1e: add rdi, r14
    rdi = v4272;

    // 0x1414ccd21: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3038;

    // 0x1414ccd25: mov r11, qword ptr [rbp - 0x10]
    r11 = v3821;

    // 0x1414ccd31: add rbx, r14
    rbx = v4272;

    // 0x1414ccd34: mov r11, qword ptr [rbp - 0x18]
    r11 = v3898;

    // 0x1414ccd40: mov r11, qword ptr [rbp - 0x28]
    r11 = v3946;

    // 0x1414ccd4f: or rax, rcx
    rax = t35;

    // 0x1414ccd52: sete r12b
    r12 = t36;

    // 0x1414ccd60: mov r11, rsi
    r11 = v3986;

    // 0x1414ccd63: xor r11, rax
    r11 = t37;

    // 0x1414ccd66: imul r11, rax
    r11 = t38;

    // 0x1414ccd6a: mov rcx, r11
    rcx = v4370;

    // 0x1414ccd6d: shr rcx, 0x3c
    rcx = t39;

    // 0x1414ccd71: mov r14, r11
    r14 = v4370;

    // 0x1414ccd74: shr r14, 0x20
    r14 = t40;

    // 0x1414ccd78: shr r14, cl
    r14 = t41;

    // 0x1414ccd7b: xor r14, r11
    r14 = t42;

    // 0x1414ccd7e: imul r14, rax
    r14 = t43;

    // 0x1414ccd82: xor r14, r15
    r14 = t44;

    // 0x1414ccd94: sete cl
    rcx = t45;

    // 0x1414ccd97: mov rax, rcx
    rax = v4434;

    // 0x1414ccda4: mov r11, rsi
    r11 = v3986;

    // 0x1414ccda7: xor r11, rdx
    r11 = t46;

    // 0x1414ccdaa: imul r11, rdx
    r11 = t47;

    // 0x1414ccdae: mov rcx, r11
    rcx = v4449;

    // 0x1414ccdb1: shr rcx, 0x3c
    rcx = t48;

    // 0x1414ccdb5: mov r15, r11
    r15 = v4449;

    // 0x1414ccdb8: shr r15, 0x20
    r15 = t49;

    // 0x1414ccdbc: shr r15, cl
    r15 = t50;

    // 0x1414ccdbf: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2792;

    // 0x1414ccdc3: mov r14, qword ptr [rcx]
    r14 = v2710;

    // 0x1414ccdcd: mov r14, qword ptr [rcx + 8]
    r14 = v2048;

    // 0x1414ccdd8: mov r14, qword ptr [rcx + 0x30]
    r14 = v2050;

    // 0x1414ccde3: mov r14, qword ptr [rcx + 0x50]
    r14 = v2054;

    // 0x1414ccdee: mov r14, qword ptr [rcx + 0xe8]
    r14 = v2051;

    // 0x1414ccdf9: mov r14, qword ptr [rcx + 0x150]
    r14 = v2403;

    // 0x1414cce07: mov r14, qword ptr [rcx + 0x158]
    r14 = v2059;

    // 0x1414cce12: mov r14, qword ptr [rcx + 0x170]
    r14 = v2049;

    // 0x1414cce2e: and eax, r12d
    rax = t51;

    // 0x1414cce31: mov r12, rax
    r12 = v4598;

    // 0x1414cce38: xor r15, r11
    r15 = t52;

    // 0x1414cce3b: imul r15, rdx
    r15 = t53;

    // 0x1414cce49: mov rdx, rsi
    rdx = v3986;

    // 0x1414cce4c: mov r10, rsi
    r10 = v3986;

    // 0x1414cce4f: xor r10, rax
    r10 = t54;

    // 0x1414cce52: imul r10, rax
    r10 = t55;

    // 0x1414cce56: mov rcx, r10
    rcx = v4642;

    // 0x1414cce59: shr rcx, 0x3c
    rcx = t56;

    // 0x1414cce5d: mov r9, r10
    r9 = v4642;

    // 0x1414cce60: shr r9, 0x20
    r9 = t57;

    // 0x1414cce64: shr r9, cl
    r9 = t58;

    // 0x1414cce67: xor r9, r10
    r9 = t59;

    // 0x1414cce6a: imul r9, rax
    r9 = t60;

    // 0x1414cce6e: xor r15, r9
    r15 = t61;

    // 0x1414cce7b: mov r10, rsi
    r10 = v3986;

    // 0x1414cce7e: xor r10, rax
    r10 = t62;

    // 0x1414cce81: imul r10, rax
    r10 = t63;

    // 0x1414cce85: mov rcx, r10
    rcx = v4700;

    // 0x1414cce88: shr rcx, 0x3c
    rcx = t64;

    // 0x1414cce8c: mov r14, r10
    r14 = v4700;

    // 0x1414cce8f: shr r14, 0x20
    r14 = t65;

    // 0x1414cce93: shr r14, cl
    r14 = t66;

    // 0x1414ccea0: xor rcx, r15
    rcx = t67;

    // 0x1414ccea3: xor r14, r10
    r14 = t68;

    // 0x1414ccea6: imul r14, rax
    r14 = t69;

    // 0x1414cceaa: xor r14, r9
    r14 = t70;

    // 0x1414cceb7: xor r11, r14
    r11 = t71;

    // 0x1414cceba: or r11, rcx
    r11 = t72;

    // 0x1414ccec7: mov r10, rsi
    r10 = v3986;

    // 0x1414cced1: xor r10, rax
    r10 = t73;

    // 0x1414cced4: imul r10, rax
    r10 = t74;

    // 0x1414cced8: mov rcx, r10
    rcx = v4794;

    // 0x1414ccedb: shr rcx, 0x3c
    rcx = t75;

    // 0x1414ccedf: mov r14, r10
    r14 = v4794;

    // 0x1414ccee2: shr r14, 0x20
    r14 = t76;

    // 0x1414ccee6: shr r14, cl
    r14 = t77;

    // 0x1414ccee9: xor r14, r10
    r14 = t78;

    // 0x1414cceec: imul r14, rax
    r14 = t79;

    // 0x1414ccef0: xor r14, r9
    r14 = t80;

    // 0x1414ccefd: xor rax, r14
    rax = t81;

    // 0x1414ccf00: imul r8, r12
    r8 = t82;

    // 0x1414ccf04: mov r12, qword ptr [rbp - 0x38]
    r12 = v2796;

    // 0x1414ccf0b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2848;

    // 0x1414ccf1f: sub r10, r8
    r10 = t83;

    // 0x1414ccf29: or rax, r11
    rax = t84;

    // 0x1414ccf36: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3658;

    // 0x1414ccf5a: mov rax, qword ptr [rbp - 0x10]
    rax = v4286;

    // 0x1414ccf62: mov rax, qword ptr [rbp - 0x18]
    rax = v4311;

    // 0x1414ccf6e: sete r14b
    r14 = t85;

    // 0x1414ccf7c: xor rdx, rax
    rdx = t86;

    // 0x1414ccf7f: imul rdx, rax
    rdx = t87;

    // 0x1414ccf83: mov rcx, rdx
    rcx = v4968;

    // 0x1414ccf86: shr rcx, 0x3c
    rcx = t88;

    // 0x1414ccf8a: mov rdi, rdx
    rdi = v4968;

    // 0x1414ccf8d: shr rdi, 0x20
    rdi = t89;

    // 0x1414ccf91: shr rdi, cl
    rdi = t90;

    // 0x1414ccf9b: xor rdi, rdx
    rdi = t91;

    // 0x1414ccf9e: imul rdi, rax
    rdi = t92;

    // 0x1414ccfa2: xor rdi, r9
    rdi = t93;

    // 0x1414ccfa9: add r10, r8
    r10 = v4850;

    // 0x1414ccfac: mov rax, rdi
    rax = v5026;

    // 0x1414ccfaf: sub rax, r10
    rax = t94;

    // 0x1414ccfbc: add rcx, rax
    rcx = t95;

    // 0x1414ccfc3: add rcx, r10
    rcx = v5044;

    // 0x1414ccfc6: mov r8, rcx
    r8 = v5076;

    // 0x1414ccfd3: mov r10, qword ptr [rbp - 0x68]
    r10 = v4532;

    // 0x1414ccfd7: mov rax, r10
    rax = v5088;

    // 0x1414ccfda: xor rax, rsi
    rax = t96;

    // 0x1414ccfdd: imul rax, rsi
    rax = t97;

    // 0x1414ccfe1: mov rcx, rax
    rcx = v5099;

    // 0x1414ccfe4: shr rcx, 0x3c
    rcx = t98;

    // 0x1414ccfe8: mov rdx, rax
    rdx = v5099;

    // 0x1414ccfeb: shr rdx, 0x20
    rdx = t99;

    // 0x1414ccfef: shr rdx, cl
    rdx = t100;

    // 0x1414ccff2: xor rdx, rax
    rdx = t101;

    // 0x1414ccfff: mov r9, r10
    r9 = v5088;

    // 0x1414cd002: xor r9, rdi
    r9 = t102;

    // 0x1414cd005: imul r9, rdi
    r9 = t103;

    // 0x1414cd009: mov rcx, r9
    rcx = v5146;

    // 0x1414cd00c: shr rcx, 0x3c
    rcx = t104;

    // 0x1414cd010: mov rax, r9
    rax = v5146;

    // 0x1414cd013: shr rax, 0x20
    rax = t105;

    // 0x1414cd017: shr rax, cl
    rax = t106;

    // 0x1414cd01a: imul rdx, rsi
    rdx = t107;

    // 0x1414cd01e: xor rax, r9
    rax = t108;

    // 0x1414cd021: imul rax, rdi
    rax = t109;

    // 0x1414cd025: xor rdx, rax
    rdx = t110;

    // 0x1414cd032: mov rdi, r10
    rdi = v5088;

    // 0x1414cd035: mov rbx, r10
    rbx = v5088;

    // 0x1414cd038: xor rdi, rsi
    rdi = t111;

    // 0x1414cd03b: imul rdi, rsi
    rdi = t112;

    // 0x1414cd03f: mov rcx, rdi
    rcx = v5210;

    // 0x1414cd042: shr rcx, 0x3c
    rcx = t113;

    // 0x1414cd046: mov r9, rdi
    r9 = v5210;

    // 0x1414cd049: shr r9, 0x20
    r9 = t114;

    // 0x1414cd04d: shr r9, cl
    r9 = t115;

    // 0x1414cd05a: xor rcx, rdx
    rcx = t116;

    // 0x1414cd05d: mov rdx, rcx
    rdx = v5241;

    // 0x1414cd067: xor r9, rdi
    r9 = t117;

    // 0x1414cd06a: imul r9, rsi
    r9 = t118;

    // 0x1414cd06e: xor r9, rax
    r9 = t119;

    // 0x1414cd07b: xor rsi, r9
    rsi = t120;

    // 0x1414cd088: mov r13, r12
    r13 = v4854;

    // 0x1414cd08b: mov r14, qword ptr [rbp - 0x20]
    r14 = v2926;

    // 0x1414cd09c: sub r10, r8
    r10 = t121;

    // 0x1414cd0aa: mov rcx, rdx
    rcx = v5248;

    // 0x1414cd0ad: or rcx, rsi
    rcx = t122;

    // 0x1414cd0b0: sete dl
    rdx = t123;

    // 0x1414cd0bd: mov rdi, rbx
    rdi = v5201;

    // 0x1414cd0c0: xor rdi, rsi
    rdi = t124;

    // 0x1414cd0c3: imul rdi, rsi
    rdi = t125;

    // 0x1414cd0c7: mov rcx, rdi
    rcx = v5361;

    // 0x1414cd0ca: shr rcx, 0x3c
    rcx = t126;

    // 0x1414cd0ce: mov r9, rdi
    r9 = v5361;

    // 0x1414cd0d1: shr r9, 0x20
    r9 = t127;

    // 0x1414cd0d5: shr r9, cl
    r9 = t128;

    // 0x1414cd0d8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4328;

    // 0x1414cd0dc: mov r15, qword ptr [rbp - 0x48]
    r15 = v4028;

    // 0x1414cd0e8: and dl, r14b
    rdx = t129;

    // 0x1414cd0eb: xor r9, rdi
    r9 = t130;

    // 0x1414cd0ee: imul r9, rsi
    r9 = t131;

    // 0x1414cd0f2: xor r9, rax
    r9 = t132;

    // 0x1414cd0ff: xor rcx, r9
    rcx = t133;

    // 0x1414cd10e: sete sil
    rsi = t134;

    // 0x1414cd117: mov r15, rsi
    r15 = v5458;

    // 0x1414cd128: mov rsi, rbx
    rsi = v5201;

    // 0x1414cd12b: xor rsi, rdx
    rsi = t135;

    // 0x1414cd12e: imul rsi, rdx
    rsi = t136;

    // 0x1414cd132: mov rcx, rsi
    rcx = v5489;

    // 0x1414cd135: shr rcx, 0x3c
    rcx = t137;

    // 0x1414cd139: mov rdi, rsi
    rdi = v5489;

    // 0x1414cd13c: shr rdi, 0x20
    rdi = t138;

    // 0x1414cd140: shr rdi, cl
    rdi = t139;

    // 0x1414cd143: xor rdi, rsi
    rdi = t140;

    // 0x1414cd146: imul rdi, rdx
    rdi = t141;

    // 0x1414cd14a: xor rdi, rax
    rdi = t142;

    // 0x1414cd151: mov rax, rdi
    rax = v5529;

    // 0x1414cd154: mov rsi, r8
    rsi = v5084;

    // 0x1414cd15e: sub rax, r8
    rax = t143;

    // 0x1414cd161: sub rax, r10
    rax = v5562;

    // 0x1414cd16e: add r8, rax
    r8 = t144;

    // 0x1414cd17b: mov r14, qword ptr [rbp - 0x90]
    r14 = v3080;

    // 0x1414cd182: mov rdi, r14
    rdi = v5590;

    // 0x1414cd185: xor rdi, rdx
    rdi = v5588;

    // 0x1414cd18c: mov rcx, rdi
    rcx = v5601;

    // 0x1414cd193: mov rax, rdi
    rax = v5601;

    // 0x1414cd1aa: mov rbx, r14
    rbx = v5590;

    // 0x1414cd1ad: xor rbx, r9
    rbx = v5637;

    // 0x1414cd1b4: mov rcx, rbx
    rcx = v5648;

    // 0x1414cd1bb: mov rdi, rbx
    rdi = v5648;

    // 0x1414cd1dd: mov r9, r14
    r9 = v5590;

    // 0x1414cd1e0: xor r9, rdx
    r9 = v5699;

    // 0x1414cd1e7: mov rcx, r9
    rcx = v5710;

    // 0x1414cd1ee: mov rbx, r9
    rbx = v5710;

    // 0x1414cd220: mov rdi, r13
    rdi = v5301;

    // 0x1414cd22a: mov r9, qword ptr [rbp - 0x70]
    r9 = v3038;

    // 0x1414cd235: add rbx, rsi
    rbx = v5549;

    // 0x1414cd242: sub r13, rbx
    r13 = t145;

    // 0x1414cd261: mov r15, r14
    r15 = v5590;

    // 0x1414cd264: mov rsi, r14
    rsi = v5590;

    // 0x1414cd267: xor r15, rdi
    r15 = v5845;

    // 0x1414cd26e: mov rcx, r15
    rcx = v5858;

    // 0x1414cd275: mov r14, r15
    r14 = v5858;

    // 0x1414cd2aa: xor rsi, r14
    rsi = v5931;

    // 0x1414cd2b1: mov rcx, rsi
    rcx = v5940;

    // 0x1414cd2b8: mov r9, rsi
    r9 = v5940;

    // 0x1414cd2d2: mov rax, r9
    rax = v5989;

    // 0x1414cd2d5: sub rax, qword ptr [rbp - 0xa0]
    rax = t146;

    // 0x1414cd2dc: sub rax, r10
    rax = v5998;

    // 0x1414cd2df: sub rax, r8
    rax = v6006;

    // 0x1414cd2e2: sub rax, r13
    rax = v6014;

    // 0x1414cd2ef: add rcx, rax
    rcx = t147;

    // 0x1414cd2f2: add rbx, qword ptr [rbp - 0x88]
    rbx = t148;

    // 0x1414cd2f9: add rbx, r13
    rbx = v6040;

    // 0x1414cd30a: add rbx, rax
    rbx = t149;

    // 0x1414cd312: add rbx, rax
    rbx = t150;

    // 0x1414cd315: add rbx, rcx
    rbx = v6072;

    // 0x1414cd322: mov rax, qword ptr [rbp - 0xc8]
    rax = v4493;

    // 0x1414cd329: imul rsi, rax
    rsi = t151;

    // 0x1414cd337: imul r8, rax
    r8 = t152;

    // 0x1414cd33b: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3986;

    // 0x1414cd342: sub rax, r14
    rax = t153;

    // 0x1414cd345: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4598;

    // 0x1414cd349: imul rdx, rax
    rdx = t154;

    // 0x1414cd34d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4860;

    // 0x1414cd351: or rcx, qword ptr [rbp - 0x18]
    rcx = v4997;

    // 0x1414cd359: lea rdi, [rdx + r14]
    rdi = t155;

    // 0x1414cd35d: sub rsi, rdi
    rsi = t156;

    // 0x1414cd364: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2796;

    // 0x1414cd36e: mov r10, r11
    r10 = v4940;

    // 0x1414cd374: sub r8, rdi
    r8 = t157;

    // 0x1414cd377: sub r10, rdi
    r10 = t158;

    // 0x1414cd37a: lea rcx, [rdi + rsi]
    rcx = v6138;

    // 0x1414cd37e: sub r8, rsi
    r8 = v6178;

    // 0x1414cd381: sub r10, rsi
    r10 = v6186;

    // 0x1414cd384: add rsi, rdx
    rsi = v6114;

    // 0x1414cd387: sub rax, rsi
    rax = t159;

    // 0x1414cd38a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5322;

    // 0x1414cd38e: or rdx, qword ptr [rbp - 0x28]
    rdx = v5458;

    // 0x1414cd39a: add rcx, r8
    rcx = v6194;

    // 0x1414cd39d: sub r10, r8
    r10 = v6204;

    // 0x1414cd3a0: sub rax, r8
    rax = v6220;

    // 0x1414cd3a3: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5819;

    // 0x1414cd3ab: add rcx, r10
    rcx = v6252;

    // 0x1414cd3ae: sub rax, r10
    rax = v6268;

    // 0x1414cd3b5: add rax, rcx
    rax = v6282;

    // 0x1414cd3b8: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5434;

    // 0x1414cd3bf: or r10, qword ptr [rbp - 0xb0]
    r10 = t160;

    // 0x1414cd3c6: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4558;

    // 0x1414cd3ca: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4506;

    // 0x1414cd3d1: sub rsi, rdx
    rsi = t161;

    // 0x1414cd3d4: mov cl, byte ptr [rbp - 2]
    rcx = t162;

    // 0x1414cd3d7: or cl, r12b
    rcx = t163;

    // 0x1414cd3e0: or rcx, r15
    rcx = v6342;

    // 0x1414cd3e3: imul rsi, rcx
    rsi = v6323;

    // 0x1414cd3e7: add rsi, rdx
    rsi = t164;

    // 0x1414cd3ea: sub r14, r11
    r14 = v6102;

    // 0x1414cd3ed: mov r8, r15
    r8 = v5971;

    // 0x1414cd3f0: or r8, rdi
    r8 = v6276;

    // 0x1414cd3f3: mov dl, byte ptr [rbp - 1]
    rdx = t165;

    // 0x1414cd3f9: or r10, qword ptr [rbp - 0xb8]
    r10 = t166;

    // 0x1414cd400: mov r13, qword ptr [rbp - 0x60]
    r13 = v2792;

    // 0x1414cd410: setne al
    rax = t167;

    // 0x1414cd413: or al, dl
    rax = t168;

    // 0x1414cd415: and al, r12b
    rax = t169;

    // 0x1414cd418: movzx eax, al
    rax = t170;

    // 0x1414cd41b: or rax, r8
    rax = v6454;

    // 0x1414cd41e: mov rdx, r14
    rdx = v6368;

    // 0x1414cd421: imul rdx, rax
    rdx = t171;

    // 0x1414cd425: add rdx, r11
    rdx = v6465;

    // 0x1414cd42f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6120;

    // 0x1414cd433: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2794;

    // 0x1414cd44c: add rsi, rdi
    rsi = v6490;

    // 0x1414cd45d: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2954;

    // 0x1414cd464: add rdx, rdi
    rdx = v6516;

    // 0x1414cd46c: add rsi, rdx
    rsi = v6502;

    // 0x1414cd46f: sub rdi, rdx
    rdi = v6512;

    // 0x1414cd476: add rdi, rsi
    rdi = v6530;

    // 0x1414cd480: mov rdx, r11
    rdx = v4940;

    // 0x1414cd483: mov r12, qword ptr [rbp - 0xe8]
    r12 = v4519;

    // 0x1414cd48a: or rdx, r12
    rdx = v6571;

    // 0x1414cd48d: lea rsi, [r11 + r12]
    rsi = v6571;

    // 0x1414cd491: mov rdi, rsi
    rdi = v6580;

    // 0x1414cd4a1: mov r10, r11
    r10 = v4940;

    // 0x1414cd4a7: and rdi, rdx
    rdi = t172;

    // 0x1414cd4ae: shr r12, 0x22
    r12 = t173;

    // 0x1414cd4b5: or r14d, r12d
    r14 = t174;

    // 0x1414cd4bb: adc r11d, r12d
    r11 = t175;

    // 0x1414cd4c4: sbb r11d, r14d
    r11 = t176;

    // 0x1414cd4c7: shl r11, 0x22
    r11 = t177;

    // 0x1414cd4cb: or r11, rsi
    r11 = v6675;

    // 0x1414cd4ce: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4532;

    // 0x1414cd4d2: sub rdx, r11
    rdx = t178;

    // 0x1414cd4d5: imul rdx, rcx
    rdx = v6691;

    // 0x1414cd4d9: add rdx, r11
    rdx = t179;

    // 0x1414cd4ed: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3080;

    // 0x1414cd506: mov r10, qword ptr [rbp - 0x98]
    r10 = v3521;

    // 0x1414cd510: mov r11, qword ptr [rbp - 0x80]
    r11 = v4598;

    // 0x1414cd514: imul r11, rdi
    r11 = t180;

    // 0x1414cd518: add r10, r11
    r10 = t181;

    // 0x1414cd51b: sub rdx, r10
    rdx = t182;

    // 0x1414cd51e: mov r14, qword ptr [rbp - 0x30]
    r14 = v6120;

    // 0x1414cd526: sub rsi, r10
    rsi = t182;

    // 0x1414cd529: add r10, rdx
    r10 = v6752;

    // 0x1414cd52c: sub rsi, rdx
    rsi = v6774;

    // 0x1414cd52f: add rdx, r11
    rdx = v6748;

    // 0x1414cd532: sub rdi, rdx
    rdi = t183;

    // 0x1414cd535: mov r11, qword ptr [rbp - 0x10]
    r11 = v6230;

    // 0x1414cd53d: add r10, rsi
    r10 = v6782;

    // 0x1414cd540: sub rdi, rsi
    rdi = v6806;

    // 0x1414cd547: add rdi, r10
    rdi = v6820;

    // 0x1414cd551: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4545;

    // 0x1414cd558: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4910;

    // 0x1414cd55f: sub rdx, rsi
    rdx = v6859;

    // 0x1414cd562: imul rdx, rax
    rdx = t184;

    // 0x1414cd566: add rdx, rsi
    rdx = v6871;

    // 0x1414cd570: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4558;

    // 0x1414cd574: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4925;

    // 0x1414cd57b: sub rdx, rsi
    rdx = v6894;

    // 0x1414cd57e: imul rdx, rax
    rdx = t185;

    // 0x1414cd582: add rdx, rsi
    rdx = v6906;

    // 0x1414cd58c: mov rax, qword ptr [rbp - 0xf8]
    rax = v4571;

    // 0x1414cd593: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4944;

    // 0x1414cd597: sub rax, rdx
    rax = v6929;

    // 0x1414cd59a: imul rax, rcx
    rax = v6933;

    // 0x1414cd59e: add rax, rdx
    rax = v6941;

    // 0x1414cd5b2: add rax, qword ptr [rbp - 0x50]
    rax = t186;

    // 0x1414cd5bb: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4480;

    // 0x1414cd5c5: sub rdx, rax
    rdx = v6980;

    // 0x1414cd5d9: sub r9, rax
    r9 = v5989;

    // 0x1414cd5dc: sub r9, rcx
    r9 = v7010;

    // 0x1414cd5ec: add rax, rdi
    rax = v6978;

    // 0x1414cd5ef: add rax, rcx
    rax = v7036;

    // 0x1414cd603: add rcx, rdx
    rcx = v7054;

    // 0x1414cd639: add rax, qword ptr [rbp - 0x48]
    rax = t187;

    // 0x1414cd642: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3769;

    // 0x1414cd649: mov rdx, rdi
    rdx = v6978;

    // 0x1414cd65c: add rcx, rax
    rcx = v7143;

    // 0x1414cd678: mov rdx, r14
    rdx = v6768;

    // 0x1414cd689: add rax, rdi
    rax = v7188;

    // 0x1414cd690: sub rdi, rax
    rdi = v7184;

    // 0x1414cd69d: add rcx, rdi
    rcx = v7210;

    // 0x1414cd6b3: sub rdi, rcx
    rdi = v7202;

    // 0x1414cd6b6: add rdi, r8
    rdi = v7224;

    // 0x1414cd6bd: add rdx, rsi
    rdx = v7129;

    // 0x1414cd6c0: add rdx, rax
    rdx = v7250;

    // 0x1414cd6c3: add rdx, rcx
    rdx = v7258;

    // 0x1414cd6c6: add rdx, rdi
    rdx = v7266;

    // 0x1414cd6d6: add rax, rbx
    rax = t188;

    // 0x1414cd6d9: mov r12, r13
    r12 = v6401;

    // 0x1414cd6e3: pop rbp
    rbp = v2057;

    // 0x140441131: mov rsp, r12
    rsp = v7300;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6302;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6360;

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
    rsi = v6469;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6703;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6840;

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
    rbx = v6875;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6910;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6945;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140441141: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t189;
    *(uint8_t*)0x7fff001fee4e = t190;
    *(uint8_t*)0x7fff001fee4d = t191;
    *(uint8_t*)0x7fff001fee4c = t192;
    *(uint8_t*)0x7fff001fee4b = t193;
    *(uint8_t*)0x7fff001fee4a = t194;
    *(uint8_t*)0x7fff001fee49 = t195;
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
    *(uint8_t*)0x7fff001fee77 = t196;
    *(uint8_t*)0x7fff001fee76 = t197;
    *(uint8_t*)0x7fff001fee75 = t198;
    *(uint8_t*)0x7fff001fee74 = t199;
    *(uint8_t*)0x7fff001fee73 = t200;
    *(uint8_t*)0x7fff001fee72 = t201;
    *(uint8_t*)0x7fff001fee71 = t202;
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
    *(uint8_t*)0x7fff001fee97 = t203;
    *(uint8_t*)0x7fff001fee96 = t204;
    *(uint8_t*)0x7fff001fee95 = t205;
    *(uint8_t*)0x7fff001fee94 = t206;
    *(uint8_t*)0x7fff001fee93 = t207;
    *(uint8_t*)0x7fff001fee92 = t208;
    *(uint8_t*)0x7fff001fee91 = t209;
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
    *(uint8_t*)0x7fff001feecf = t210;
    *(uint8_t*)0x7fff001feece = t211;
    *(uint8_t*)0x7fff001feecd = t212;
    *(uint8_t*)0x7fff001feecc = t213;
    *(uint8_t*)0x7fff001feecb = t214;
    *(uint8_t*)0x7fff001feeca = t215;
    *(uint8_t*)0x7fff001feec9 = t216;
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
    *(uint8_t*)0x7fff001fee27 = t217;
    *(uint8_t*)0x7fff001fee26 = t218;
    *(uint8_t*)0x7fff001fee25 = t219;
    *(uint8_t*)0x7fff001fee24 = t220;
    *(uint8_t*)0x7fff001fee23 = t221;
    *(uint8_t*)0x7fff001fee22 = t222;
    *(uint8_t*)0x7fff001fee21 = t223;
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
    *(uint8_t*)0x7fff001fef2f = t224;
    *(uint8_t*)0x7fff001fef2e = t225;
    *(uint8_t*)0x7fff001fef2d = t226;
    *(uint8_t*)0x7fff001fef2c = t227;
    *(uint8_t*)0x7fff001fef2b = t228;
    *(uint8_t*)0x7fff001fef2a = t229;
    *(uint8_t*)0x7fff001fef29 = t230;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t231;
    *(uint8_t*)0x7fff001fef3e = t232;
    *(uint8_t*)0x7fff001fef3d = t233;
    *(uint8_t*)0x7fff001fef3c = t234;
    *(uint8_t*)0x7fff001fef3b = t235;
    *(uint8_t*)0x7fff001fef3a = t236;
    *(uint8_t*)0x7fff001fef39 = t237;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t238;
    *(uint8_t*)0x7fff001fef46 = t239;
    *(uint8_t*)0x7fff001fef45 = t240;
    *(uint8_t*)0x7fff001fef44 = t241;
    *(uint8_t*)0x7fff001fef43 = t242;
    *(uint8_t*)0x7fff001fef42 = t243;
    *(uint8_t*)0x7fff001fef41 = t244;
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
    *(uint8_t*)0x7fff001fef67 = t245;
    *(uint8_t*)0x7fff001fef66 = t246;
    *(uint8_t*)0x7fff001fef65 = t247;
    *(uint8_t*)0x7fff001fef64 = t248;
    *(uint8_t*)0x7fff001fef63 = t249;
    *(uint8_t*)0x7fff001fef62 = t250;
    *(uint8_t*)0x7fff001fef61 = t251;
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
    *(uint8_t*)0x7fff001fef97 = t252;
    *(uint8_t*)0x7fff001fef96 = t253;
    *(uint8_t*)0x7fff001fef95 = t254;
    *(uint8_t*)0x7fff001fef94 = t255;
    *(uint8_t*)0x7fff001fef93 = t256;
    *(uint8_t*)0x7fff001fef92 = t257;
    *(uint8_t*)0x7fff001fef91 = t258;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t259;
    *(uint8_t*)0x7fff001fef9e = t260;
    *(uint8_t*)0x7fff001fef9d = t261;
    *(uint8_t*)0x7fff001fef9c = t262;
    *(uint8_t*)0x7fff001fef9b = t263;
    *(uint8_t*)0x7fff001fef9a = t264;
    *(uint8_t*)0x7fff001fef99 = t265;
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
    *(uint8_t*)0x7fff001fefb7 = t266;
    *(uint8_t*)0x7fff001fefb6 = t267;
    *(uint8_t*)0x7fff001fefb5 = t268;
    *(uint8_t*)0x7fff001fefb4 = t269;
    *(uint8_t*)0x7fff001fefb3 = t270;
    *(uint8_t*)0x7fff001fefb2 = t271;
    *(uint8_t*)0x7fff001fefb1 = t272;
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

    // 0x1403dbef6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fd595c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fd596d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414cc84c: push rbp
    *(uint8_t*)0x7fff001fee37 = t245;
    *(uint8_t*)0x7fff001fee36 = t246;
    *(uint8_t*)0x7fff001fee35 = t247;
    *(uint8_t*)0x7fff001fee34 = t248;
    *(uint8_t*)0x7fff001fee33 = t249;
    *(uint8_t*)0x7fff001fee32 = t250;
    *(uint8_t*)0x7fff001fee31 = t251;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414cc86c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x1414cc889: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe4b12c6f0086ba66;

    // 0x1414cc88c: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x40;
    *(uint8_t*)0x7fff001fedfe = 0x54;
    *(uint8_t*)0x7fff001fedfd = 0x4b;
    *(uint8_t*)0x7fff001fedfc = 0xbb;
    *(uint8_t*)0x7fff001fedfb = 0xfe;
    *(uint8_t*)0x7fff001fedfa = 0x7e;
    *(uint8_t*)0x7fff001fedf9 = 0xc6;
    *(uint64_t*)0x7fff001fedf8 = v2796;

    // 0x1414cc893: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2848;

    // 0x1414cc8bf: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xdf6fd533a6723d5f;

    // 0x1414cc8c2: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1414cc8d2: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xdf6fd533a6723d60;

    // 0x1414cc8dc: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2926;

    // 0x1414cc8fe: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xd5;
    *(uint8_t*)0x7fff001fed26 = 0xdf;
    *(uint8_t*)0x7fff001fed25 = 0x95;
    *(uint8_t*)0x7fff001fed24 = 0x2b;
    *(uint8_t*)0x7fff001fed23 = 0xbb;
    *(uint8_t*)0x7fff001fed22 = 0xb7;
    *(uint8_t*)0x7fff001fed21 = 0xc0;
    *(uint64_t*)0x7fff001fed20 = v2954;

    // 0x1414cc929: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x9b097fdb034ddfc7;

    // 0x1414cc92c: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1414cc93d: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x9b097fdb034ddfc8;

    // 0x1414cc961: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3038;

    // 0x1414cc972: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3080;

    // 0x1414cc9fe: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414cca05: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x3c8ba93;

    // 0x1414cca43: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414cca53: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414cca60: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xfb9eb1;

    // 0x1414cca83: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xb4;
    *(uint8_t*)0x7fff001fed9e = 0x73;
    *(uint8_t*)0x7fff001fed9d = 0xee;
    *(uint8_t*)0x7fff001fed9c = 0x7a;
    *(uint8_t*)0x7fff001fed9b = 0xc7;
    *(uint8_t*)0x7fff001fed9a = 0xc8;
    *(uint8_t*)0x7fff001fed99 = 0xba;
    *(uint64_t*)0x7fff001fed98 = v3521;

    // 0x1414ccae7: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2794;

    // 0x1414ccb01: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3658;

    // 0x1414ccb68: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3769;

    // 0x1414ccb92: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3821;

    // 0x1414ccbd7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3898;

    // 0x1414ccbff: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3946;

    // 0x1414ccc4f: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4028;

    // 0x1414ccd2d: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4286;

    // 0x1414ccd3c: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v4311;

    // 0x1414ccd48: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v4328;

    // 0x1414ccd91: cmp r14, rax
    *(bytes<0>*)<sym> = t273;

    // 0x1414ccdc6: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0xdb;
    *(uint8_t*)0x7fff001fedae = 0x33;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0xab;
    *(uint8_t*)0x7fff001fedab = 0x5b;
    *(uint8_t*)0x7fff001fedaa = 0xc0;
    *(uint8_t*)0x7fff001feda9 = 0xaf;
    *(uint64_t*)0x7fff001feda8 = v4480;

    // 0x1414ccdd1: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t274;
    *(uint8_t*)0x7fff001fed6e = t275;
    *(uint8_t*)0x7fff001fed6d = t276;
    *(uint8_t*)0x7fff001fed6c = t277;
    *(uint8_t*)0x7fff001fed6b = t278;
    *(uint8_t*)0x7fff001fed6a = t279;
    *(uint8_t*)0x7fff001fed69 = t280;
    *(uint64_t*)0x7fff001fed68 = v4493;

    // 0x1414ccddc: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t281;
    *(uint8_t*)0x7fff001fed66 = t282;
    *(uint8_t*)0x7fff001fed65 = t283;
    *(uint8_t*)0x7fff001fed64 = t284;
    *(uint8_t*)0x7fff001fed63 = t285;
    *(uint8_t*)0x7fff001fed62 = t286;
    *(uint8_t*)0x7fff001fed61 = t287;
    *(uint64_t*)0x7fff001fed60 = v4506;

    // 0x1414ccde7: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t288;
    *(uint8_t*)0x7fff001fed4e = t289;
    *(uint8_t*)0x7fff001fed4d = t290;
    *(uint8_t*)0x7fff001fed4c = t291;
    *(uint8_t*)0x7fff001fed4b = t292;
    *(uint8_t*)0x7fff001fed4a = t293;
    *(uint8_t*)0x7fff001fed49 = t294;
    *(uint64_t*)0x7fff001fed48 = v4519;

    // 0x1414ccdf5: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t295;
    *(uint8_t*)0x7fff001fedce = t296;
    *(uint8_t*)0x7fff001fedcd = t297;
    *(uint8_t*)0x7fff001fedcc = t298;
    *(uint8_t*)0x7fff001fedcb = t299;
    *(uint8_t*)0x7fff001fedca = t300;
    *(uint8_t*)0x7fff001fedc9 = t301;
    *(uint64_t*)0x7fff001fedc8 = v4532;

    // 0x1414cce00: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t302;
    *(uint8_t*)0x7fff001fed46 = t303;
    *(uint8_t*)0x7fff001fed45 = t304;
    *(uint8_t*)0x7fff001fed44 = t305;
    *(uint8_t*)0x7fff001fed43 = t306;
    *(uint8_t*)0x7fff001fed42 = t307;
    *(uint8_t*)0x7fff001fed41 = t308;
    *(uint64_t*)0x7fff001fed40 = v4545;

    // 0x1414cce0e: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t309;
    *(uint8_t*)0x7fff001fedbe = t310;
    *(uint8_t*)0x7fff001fedbd = t311;
    *(uint8_t*)0x7fff001fedbc = t312;
    *(uint8_t*)0x7fff001fedbb = t313;
    *(uint8_t*)0x7fff001fedba = t314;
    *(uint8_t*)0x7fff001fedb9 = t315;
    *(uint64_t*)0x7fff001fedb8 = v4558;

    // 0x1414cce19: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t316;
    *(uint8_t*)0x7fff001fed3e = t317;
    *(uint8_t*)0x7fff001fed3d = t318;
    *(uint8_t*)0x7fff001fed3c = t319;
    *(uint8_t*)0x7fff001fed3b = t320;
    *(uint8_t*)0x7fff001fed3a = t321;
    *(uint8_t*)0x7fff001fed39 = t322;
    *(uint64_t*)0x7fff001fed38 = v4571;

    // 0x1414cce2a: mov qword ptr [rcx + r10], r9
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v4264;

    // 0x1414cce2e: and eax, r12d
    *(bytes<0>*)<sym> = t323;

    // 0x1414cce34: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t324;
    *(uint8_t*)0x7fff001fedb6 = t325;
    *(uint8_t*)0x7fff001fedb5 = t326;
    *(uint8_t*)0x7fff001fedb4 = t327;
    *(uint8_t*)0x7fff001fedb3 = t328;
    *(uint8_t*)0x7fff001fedb2 = t329;
    *(uint8_t*)0x7fff001fedb1 = t330;
    *(uint64_t*)0x7fff001fedb0 = v4598;

    // 0x1414cceca: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t331;
    *(uint8_t*)0x7fff001fed76 = t332;
    *(uint8_t*)0x7fff001fed75 = t333;
    *(uint8_t*)0x7fff001fed74 = t334;
    *(uint8_t*)0x7fff001fed73 = t335;
    *(uint8_t*)0x7fff001fed72 = t336;
    *(uint8_t*)0x7fff001fed71 = t337;
    *(uint64_t*)0x7fff001fed70 = v3986;

    // 0x1414ccf11: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4860;

    // 0x1414ccf3e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4910;

    // 0x1414ccf53: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4925;

    // 0x1414ccf6a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4944;

    // 0x1414ccf97: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4997;

    // 0x1414ccfa5: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t338;
    *(uint8_t*)0x7fff001fede6 = t339;
    *(uint8_t*)0x7fff001fede5 = t340;
    *(uint8_t*)0x7fff001fede4 = t341;
    *(uint8_t*)0x7fff001fede3 = t342;
    *(uint8_t*)0x7fff001fede2 = t343;
    *(uint8_t*)0x7fff001fede1 = t344;
    *(uint64_t*)0x7fff001fede0 = v5026;

    // 0x1414cd060: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t345;
    *(uint8_t*)0x7fff001fed7e = t346;
    *(uint8_t*)0x7fff001fed7d = t347;
    *(uint8_t*)0x7fff001fed7c = t348;
    *(uint8_t*)0x7fff001fed7b = t349;
    *(uint8_t*)0x7fff001fed7a = t350;
    *(uint8_t*)0x7fff001fed79 = t351;
    *(uint64_t*)0x7fff001fed78 = v5241;

    // 0x1414cd07e: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t352;
    *(uint8_t*)0x7fff001fed86 = t353;
    *(uint8_t*)0x7fff001fed85 = t354;
    *(uint8_t*)0x7fff001fed84 = t355;
    *(uint8_t*)0x7fff001fed83 = t356;
    *(uint8_t*)0x7fff001fed82 = t357;
    *(uint8_t*)0x7fff001fed81 = t358;
    *(uint64_t*)0x7fff001fed80 = v5281;

    // 0x1414cd0a2: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5322;

    // 0x1414cd0e4: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001fedf7 = 0xa0;
    *(uint8_t*)0x7fff001fedf6 = 0x46;
    *(uint8_t*)0x7fff001fedf5 = 0xab;
    *(uint8_t*)0x7fff001fedf4 = 0x2a;
    *(uint8_t*)0x7fff001fedf3 = 0x80;
    *(uint8_t*)0x7fff001fedf2 = 0x12;
    *(uint8_t*)0x7fff001fedf1 = 0x8f;
    *(uint64_t*)0x7fff001fedf0 = v5392;

    // 0x1414cd102: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t359;
    *(uint8_t*)0x7fff001fed8e = t360;
    *(uint8_t*)0x7fff001fed8d = t361;
    *(uint8_t*)0x7fff001fed8c = t362;
    *(uint8_t*)0x7fff001fed8b = t363;
    *(uint8_t*)0x7fff001fed8a = t364;
    *(uint8_t*)0x7fff001fed89 = t365;
    *(uint64_t*)0x7fff001fed88 = v5434;

    // 0x1414cd11a: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5458;

    // 0x1414cd14d: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t366;
    *(uint8_t*)0x7fff001fedee = t367;
    *(uint8_t*)0x7fff001feded = t368;
    *(uint8_t*)0x7fff001fedec = t369;
    *(uint8_t*)0x7fff001fedeb = t370;
    *(uint8_t*)0x7fff001fedea = t371;
    *(uint8_t*)0x7fff001fede9 = t372;
    *(uint64_t*)0x7fff001fede8 = v5529;

    // 0x1414cd157: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t373;
    *(uint8_t*)0x7fff001fed96 = t374;
    *(uint8_t*)0x7fff001fed95 = t375;
    *(uint8_t*)0x7fff001fed94 = t376;
    *(uint8_t*)0x7fff001fed93 = t377;
    *(uint8_t*)0x7fff001fed92 = t378;
    *(uint8_t*)0x7fff001fed91 = t379;
    *(uint64_t*)0x7fff001fed90 = v5084;

    // 0x1414cd249: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5819;

    // 0x1414cd299: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7eb385eec3afece9;

    // 0x1414cd355: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6120;

    // 0x1414cd392: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6230;

    // 0x1414cd404: mov qword ptr [r13], rbx
    *(uint8_t*)0x7fff001fee47 = t380;
    *(uint8_t*)0x7fff001fee46 = t381;
    *(uint8_t*)0x7fff001fee45 = t382;
    *(uint8_t*)0x7fff001fee44 = t383;
    *(uint8_t*)0x7fff001fee43 = t384;
    *(uint8_t*)0x7fff001fee42 = t385;
    *(uint8_t*)0x7fff001fee41 = t386;
    *(uint64_t*)0x7fff001fee40 = v6080;

    // 0x1414cd408: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t387;
    *(uint8_t*)0x7fff001fee4e = t388;
    *(uint8_t*)0x7fff001fee4d = t389;
    *(uint8_t*)0x7fff001fee4c = t390;
    *(uint8_t*)0x7fff001fee4b = t391;
    *(uint8_t*)0x7fff001fee4a = t392;
    *(uint8_t*)0x7fff001fee49 = t393;
    *(uint64_t*)0x7fff001fee48 = v6302;

    // 0x1414cd40c: mov qword ptr [r13 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t394;
    *(uint8_t*)0x7fff001fee76 = t395;
    *(uint8_t*)0x7fff001fee75 = t396;
    *(uint8_t*)0x7fff001fee74 = t397;
    *(uint8_t*)0x7fff001fee73 = t398;
    *(uint8_t*)0x7fff001fee72 = t399;
    *(uint8_t*)0x7fff001fee71 = t400;
    *(uint64_t*)0x7fff001fee70 = v6360;

    // 0x1414cd418: movzx eax, al
    *(bytes<0>*)<sym> = t401;
    *(bytes<0>*)<sym> = t402;

    // 0x1414cd428: mov qword ptr [r13 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t403;
    *(uint8_t*)0x7fff001feece = t404;
    *(uint8_t*)0x7fff001feecd = t405;
    *(uint8_t*)0x7fff001feecc = t406;
    *(uint8_t*)0x7fff001feecb = t407;
    *(uint8_t*)0x7fff001feeca = t408;
    *(uint8_t*)0x7fff001feec9 = t409;
    *(uint64_t*)0x7fff001feec8 = v6469;

    // 0x1414cd479: mov qword ptr [r13 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6550;

    // 0x1414cd4b5: or r14d, r12d
    *(bytes<0>*)<sym> = t410;

    // 0x1414cd4b8: cmp rdi, r10
    *(bytes<0>*)<sym> = v6603;

    // 0x1414cd4bb: adc r11d, r12d
    *(bytes<0>*)<sym> = t411;

    // 0x1414cd4c1: cmp rdi, rsi
    *(bytes<0>*)<sym> = v6603;

    // 0x1414cd4c4: sbb r11d, r14d
    *(bytes<0>*)<sym> = t412;

    // 0x1414cd4dc: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t413;
    *(uint8_t*)0x7fff001fef2e = t414;
    *(uint8_t*)0x7fff001fef2d = t415;
    *(uint8_t*)0x7fff001fef2c = t416;
    *(uint8_t*)0x7fff001fef2b = t417;
    *(uint8_t*)0x7fff001fef2a = t418;
    *(uint8_t*)0x7fff001fef29 = t419;
    *(uint64_t*)0x7fff001fef28 = v6703;

    // 0x1414cd54a: mov qword ptr [r13 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t420;
    *(uint8_t*)0x7fff001fef36 = t421;
    *(uint8_t*)0x7fff001fef35 = t422;
    *(uint8_t*)0x7fff001fef34 = t423;
    *(uint8_t*)0x7fff001fef33 = t424;
    *(uint8_t*)0x7fff001fef32 = t425;
    *(uint8_t*)0x7fff001fef31 = t426;
    *(uint64_t*)0x7fff001fef30 = v6840;

    // 0x1414cd569: mov qword ptr [r13 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t427;
    *(uint8_t*)0x7fff001fef96 = t428;
    *(uint8_t*)0x7fff001fef95 = t429;
    *(uint8_t*)0x7fff001fef94 = t430;
    *(uint8_t*)0x7fff001fef93 = t431;
    *(uint8_t*)0x7fff001fef92 = t432;
    *(uint8_t*)0x7fff001fef91 = t433;
    *(uint64_t*)0x7fff001fef90 = v6875;

    // 0x1414cd585: mov qword ptr [r13 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t434;
    *(uint8_t*)0x7fff001fef9e = t435;
    *(uint8_t*)0x7fff001fef9d = t436;
    *(uint8_t*)0x7fff001fef9c = t437;
    *(uint8_t*)0x7fff001fef9b = t438;
    *(uint8_t*)0x7fff001fef9a = t439;
    *(uint8_t*)0x7fff001fef99 = t440;
    *(uint64_t*)0x7fff001fef98 = v6910;

    // 0x1414cd5a1: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t441;
    *(uint8_t*)0x7fff001fefb6 = t442;
    *(uint8_t*)0x7fff001fefb5 = t443;
    *(uint8_t*)0x7fff001fefb4 = t444;
    *(uint8_t*)0x7fff001fefb3 = t445;
    *(uint8_t*)0x7fff001fefb2 = t446;
    *(uint8_t*)0x7fff001fefb1 = t447;
    *(uint64_t*)0x7fff001fefb0 = v6945;

    // 0x1414cd606: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x7b;
    *(uint8_t*)0x7fff001fefde = 0x88;
    *(uint8_t*)0x7fff001fefdd = 0xa0;
    *(uint8_t*)0x7fff001fefdc = 0x83;
    *(uint8_t*)0x7fff001fefdb = 0xed;
    *(uint8_t*)0x7fff001fefda = 0xf8;
    *(uint8_t*)0x7fff001fefd9 = 0xd7;
    *(uint64_t*)0x7fff001fefd8 = v7066;

    // 0x1414cd628: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xc8;
    *(uint8_t*)0x7fff001fefe6 = 0x43;
    *(uint8_t*)0x7fff001fefe5 = 0x5b;
    *(uint8_t*)0x7fff001fefe4 = 0x37;
    *(uint8_t*)0x7fff001fefe3 = 0xef;
    *(uint8_t*)0x7fff001fefe2 = 0x81;
    *(uint8_t*)0x7fff001fefe1 = 0xef;
    *(uint64_t*)0x7fff001fefe0 = v7096;

    // 0x1414cd65f: mov qword ptr [r13 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3e;
    *(uint8_t*)0x7fff001fefe9 = 0xe4;
    *(uint64_t*)0x7fff001fefe8 = v7151;

    // 0x140441134: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x11;
    *(uint64_t*)0x7fff001fee38 = 0x140441139;

    // 0x140441141: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x11;
    *(uint64_t*)0x7fff001feff8 = 0x140441145;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t448;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t448;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t449;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t449;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t450;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t450;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t451;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t451;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t452;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t452;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t453;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t453;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t454;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t454;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t455;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t455;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t456;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t456;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t457;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t457;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t458;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t458;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t459;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t459;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t460;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t460;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t461;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t461;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t462;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t462;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t463;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t463;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t464;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t464;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t465;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t465;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t466;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t466;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t467;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t467;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t468;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t468;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t469;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t469;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t470;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t470;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t471;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t471;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t472;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t472;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t473;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t473;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t474;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t474;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t475;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t475;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t476;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t476;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t477;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t477;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t478;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t478;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t479;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t479;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t480;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t480;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t481;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t481;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t482;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t482;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t483;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t483;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t484;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t484;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t485;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t485;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t486;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t486;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t487;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t487;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t488;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t488;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t489;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t489;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t490;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t490;
```
