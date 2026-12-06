# Devirtualized pseudocode — chain adll_18221c45f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221c45f` |
| seed | `0x931584907b39eba4` |
| insns_emulated | `1010` |
| expected_insns | `919` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 897 |
| raw mem_writes | 1153 |
| stmts after lifting | 2050 |
| constant-only writes before fold | 1056 |
| constant-only writes after fold  | 1056 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 497 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xcea0800e6ad3a2f8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2796 - v2792)
    t2 = concat(extract<63:8>(v2665), 0x0)
    t3 = (v3426 * v3375)
    t4 = (v3403 + v3454)
    t5 = (v3716 - v3780)
    t6 = (v3796 & v3794)
    t7 = (0x8 + v3780)
    t8 = (v3805 & v3794)
    t9 = (v3814 >> 0x26)
   t10 = zext<?>(v3831)
   t11 = (v3832 << 0x26)
   t12 = (v3851 | v3807)
   t13 = (v3401 - v3858)
   t14 = (v3924 + v3932)
   t15 = (v3954 + v3932)
   t16 = (v3961 - v3948)
   t17 = (v3977 + v3969)
   t18 = (v3989 + v3932)
   t19 = (v3858 + v3948)
   t20 = (v3996 - v3948)
   t21 = (v4004 + v4022)
   t22 = (v4012 - v4022)
   t23 = (v4042 + v4034)
   t24 = (v4122 - v4124)
   t25 = (v4199 - v4184)
   t26 = (v4201 + v3680)
   t27 = (v4237 - v4140)
   t28 = (v4239 + v4230)
   t29 = (v4247 - v4268)
   t30 = (v4280 + v4272)
   t31 = -(v4308)
   t32 = (v4298 + v4308)
   t33 = (v4366 + v4353)
   t34 = (v4368 & v4357)
   t35 = (v4377 + 0x18)
   t36 = (v4379 & v4357)
   t37 = (v4366 >> 0x26)
   t38 = zext<?>(v4410)
   t39 = concat(0x0, (((~(v4428) & ~(v4432)) == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4444)
   t41 = (v4445 << 0x26)
   t42 = (v4453 | v4387)
   t43 = (v4486 - v4460)
   t44 = (v4478 + v4488)
   t45 = (v4506 + v4488)
   t46 = (v4460 + v4521)
   t47 = (v4533 - v4525)
   t48 = (v4513 - v4543)
   t49 = (v4547 - v4521)
   t50 = (v4563 + v4555)
   t51 = (v4543 + v4525)
   t52 = (v4667 ^ v4663)
   t53 = (v4669 * v4663)
   t54 = (v4680 >> 0x3c)
   t55 = (v4689 >> 0x20)
   t56 = (v4691 >> (zext<64>(extract<7:0>(v4682)) & 0x3f))
   t57 = (v4698 ^ v4676)
   t58 = (v4714 ^ v4712)
   t59 = (v4716 * v4712)
   t60 = (v4727 >> 0x3c)
   t61 = (v4736 >> 0x20)
   t62 = (v4738 >> (zext<64>(extract<7:0>(v4729)) & 0x3f))
   t63 = (v4705 * v4663)
   t64 = (v4745 ^ v4723)
   t65 = (v4756 * v4712)
   t66 = (v4752 ^ v4763)
   t67 = (v4776 ^ v4774)
   t68 = (v4778 * v4774)
   t69 = (v4789 >> 0x3c)
   t70 = (v4798 >> 0x20)
   t71 = (v4800 >> (zext<64>(extract<7:0>(v4791)) & 0x3f))
   t72 = (v4814 ^ v4767)
   t73 = (v4807 ^ v4785)
   t74 = (v4823 * v4774)
   t75 = (v4830 ^ v4763)
   t76 = (v4841 ^ v4834)
   t77 = (v4843 | v4816)
   t78 = concat(0x0, ((v4898 == 1) ? 0x1 : 0x0))
   t79 = (v4904 ^ v4902)
   t80 = (v4906 * v4902)
   t81 = (v4917 >> 0x3c)
   t82 = (v4926 >> 0x20)
   t83 = (v4928 >> (zext<64>(extract<7:0>(v4919)) & 0x3f))
   t84 = concat(0x0, (((v4898 == 1) ? 0x1 : 0x0) & v4265))
   t85 = (v4935 ^ v4913)
   t86 = (v4949 * v4902)
   t87 = (v4956 ^ v4763)
   t88 = concat(0x0, ((v4975 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v4982)
   t90 = zext<?>(v4985)
   t91 = (v5008 ^ v5006)
   t92 = (v5010 * v5006)
   t93 = (v5021 >> 0x3c)
   t94 = (v5041 >> 0x20)
   t95 = (v5043 >> (zext<64>(extract<7:0>(v5023)) & 0x3f))
   t96 = (v5050 ^ v5017)
   t97 = (v5057 * v5006)
   t98 = (v5064 ^ v4763)
   t99 = (v5094 - v5086)
  t100 = (v5104 + v5096)
  t101 = (v5106 * v4993)
  t102 = (v5120 ^ v5118)
  t103 = (v5122 * v5118)
  t104 = (v5133 >> 0x3c)
  t105 = (v5142 >> 0x20)
  t106 = (v5144 >> (zext<64>(extract<7:0>(v5135)) & 0x3f))
  t107 = (v5114 + v5086)
  t108 = (v5151 ^ v5129)
  t109 = (v5166 * v5118)
  t110 = (v5179 ^ v5177)
  t111 = (v5181 * v5177)
  t112 = (v5192 >> 0x3c)
  t113 = (v5201 >> 0x20)
  t114 = (v5203 >> (zext<64>(extract<7:0>(v5194)) & 0x3f))
  t115 = (v5210 ^ v5188)
  t116 = (v5217 * v5177)
  t117 = (v5173 ^ v5224)
  t118 = (v5235 ^ v5228)
  t119 = (v5246 ^ v5244)
  t120 = (v5248 * v5244)
  t121 = (v5259 >> 0x3c)
  t122 = (v5268 >> 0x20)
  t123 = (v5270 >> (zext<64>(extract<7:0>(v5261)) & 0x3f))
  t124 = (v5277 ^ v5255)
  t125 = (v5284 * v5244)
  t126 = (v5291 ^ v5224)
  t127 = (v5302 ^ v5295)
  t128 = (v5342 - v5158)
  t129 = (v5304 | v5237)
  t130 = concat(extract<63:8>(v5237), ((v5374 == 1) ? 0x1 : 0x0))
  t131 = concat(extract<63:8>(v5237), (((v5374 == 1) ? 0x1 : 0x0) & 0x1))
  t132 = (v5387 ^ v5385)
  t133 = (v5389 * v5385)
  t134 = (v5400 >> 0x3c)
  t135 = (v5409 >> 0x20)
  t136 = (v5411 >> (zext<64>(extract<7:0>(v5402)) & 0x3f))
  t137 = (v5418 ^ v5396)
  t138 = (v5425 * v5385)
  t139 = (v5432 ^ v5224)
  t140 = concat(0x0, ((v5451 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v5458)
  t142 = zext<?>(v5461)
  t143 = (v5473 ^ v5471)
  t144 = (v5475 * v5471)
  t145 = (v5486 >> 0x3c)
  t146 = (v5495 >> 0x20)
  t147 = (v5497 >> (zext<64>(extract<7:0>(v5488)) & 0x3f))
  t148 = (v5504 ^ v5482)
  t149 = (v5511 * v5471)
  t150 = (v5518 ^ v5224)
  t151 = (v5540 - v5158)
  t152 = (v5542 - v5365)
  t153 = (v5569 + v5550)
  t154 = (v5571 * v5469)
  t155 = (v5365 + v5851)
  t156 = (v5866 + v5158)
  t157 = (v5876 - v5868)
  t158 = zext<?>(v5977)
  t159 = zext<?>(v5985)
  t160 = zext<?>(v5995)
  t161 = (v6003 - v5581)
  t162 = zext<?>(v6013)
  t163 = (v6023 * v6005)
  t164 = (v6030 + v5581)
  t165 = (v6132 - v5158)
  t166 = (v6134 - v5365)
  t167 = (v6142 - v5851)
  t168 = (v6166 + v6158)
  t169 = (v5868 + v3245)
  t170 = (v6192 + v6184)
  t171 = (v6295 | v6284)
  t172 = (v6302 | v4986)
  t173 = (v6324 * v6332)
  t174 = (v6373 - v6375)
  t175 = (v6387 * v6377)
  t176 = -(v6375)
  t177 = (v6393 - v6389)
  t178 = (v6409 + v6389)
  t179 = (v6375 + v6413)
  t180 = (v6377 - v6413)
  t181 = (v6437 * v6293)
  t182 = (v6421 + v6439)
  t183 = (v6413 + v6439)
  t184 = (v6429 - v6439)
  t185 = -(v6451)
  t186 = -(v6535)
  t187 = (v6537 * v6332)
  t188 = (v6545 + v6535)
  t189 = (v6385 * v6572)
  t190 = (v6586 - v6580)
  t191 = (v6602 + v6580)
  t192 = (v6572 - v6606)
  t193 = (v6622 * v6293)
  t194 = (v6628 + v6624)
  t195 = (v6606 + v6624)
  t196 = (v6614 - v6624)
  t197 = -(v6638)
  t198 = (v6709 * v6716)
  t199 = (v6716 * v6726)
  t200 = -(v6746)
  t201 = (v6748 + v6740)
  t202 = (v6788 + v6780)
  t203 = (v6732 + v6746)
  t204 = (v6264 | v6806)
  t205 = (v6790 * v6806)
  t206 = (v6829 * v6806)
  t207 = (v6806 * v6756)
  t208 = (v6845 - v6841)
  t209 = (v6841 + v6855)
  t210 = (v6798 + v6859)
  t211 = (v6756 - v6859)
  t212 = (v6841 + v6746)
  t213 = (v6885 - v6877)
  t214 = (v6887 - v6855)
  t215 = (v6903 * v6905)
  t216 = (v6861 + v6907)
  t217 = (v6895 - v6907)
  t218 = (v6869 - v6907)
  t219 = (v7060 - v7052)
  t220 = (v7070 + v7062)
  t221 = (v7072 * v6905)
  t222 = (v7086 - v7052)
  t223 = (v7088 - v7080)
  t224 = (v7104 + v7096)
  t225 = (v6819 - v6837)
  t226 = (v7128 + v7120)
  t227 = (v7120 - v7138)
  t228 = (v7150 + v7142)
  t229 = (v7152 * v6905)
  t230 = (v7142 - v7160)
  t231 = (v7172 + v7164)
  t232 = (v7194 + v7186)
  t233 = (v7254 * v7221)
  t234 = (v7262 + v7246)
  t235 = (v7052 + v3245)
  t236 = (v7287 + v7080)
  t237 = (v7303 + v7295)
  t238 = (v7346 + v6837)
  t239 = (v7354 + v7138)
  t240 = (v7362 + v7160)
  t241 = (v7394 + v7386)
  t242 = (v7396 + v6208)
  t243 = (v7556 * v7554)
  t244 = (v7562 >> 0x20)
  t245 = (v7571 >> 0x3c)
  t246 = (v7564 >> (zext<64>(extract<7:0>(v7573)) & 0x3f))
  t247 = (v7580 ^ v7558)
  t248 = (v7587 * v7554)
  t249 = (v7594 ^ v7446)
  t250 = (v7605 * v7598)
  t251 = (v7611 ^ v7607)
  t252 = (v7598 * v7628)
  t253 = (v7634 ^ v7630)
  t254 = (v7653 * v7552)
  t255 = extract<127:64>((zext<?>(v7653) * zext<?>(v7552)))
  t256 = extract<63:0>(bvudiv(concat(v7656, v7655), zext<?>(v7456)))
  t257 = extract<63:0>(bvurem(concat(v7656, v7655), zext<?>(v7456)))
  t258 = extract<63:56>(v2056)
  t259 = extract<55:48>(v2056)
  t260 = extract<47:40>(v2056)
  t261 = extract<39:32>(v2056)
  t262 = extract<31:24>(v2056)
  t263 = extract<23:16>(v2056)
  t264 = extract<15:8>(v2056)
  t265 = extract<63:56>(v2055)
  t266 = extract<55:48>(v2055)
  t267 = extract<47:40>(v2055)
  t268 = extract<39:32>(v2055)
  t269 = extract<31:24>(v2055)
  t270 = extract<23:16>(v2055)
  t271 = extract<15:8>(v2055)
  t272 = extract<63:56>(v2049)
  t273 = extract<55:48>(v2049)
  t274 = extract<47:40>(v2049)
  t275 = extract<39:32>(v2049)
  t276 = extract<31:24>(v2049)
  t277 = extract<23:16>(v2049)
  t278 = extract<15:8>(v2049)
  t279 = extract<63:56>(v2053)
  t280 = extract<55:48>(v2053)
  t281 = extract<47:40>(v2053)
  t282 = extract<39:32>(v2053)
  t283 = extract<31:24>(v2053)
  t284 = extract<23:16>(v2053)
  t285 = extract<15:8>(v2053)
  t286 = extract<63:56>(v2054)
  t287 = extract<55:48>(v2054)
  t288 = extract<47:40>(v2054)
  t289 = extract<39:32>(v2054)
  t290 = extract<31:24>(v2054)
  t291 = extract<23:16>(v2054)
  t292 = extract<15:8>(v2054)
  t293 = extract<63:56>(v2050)
  t294 = extract<55:48>(v2050)
  t295 = extract<47:40>(v2050)
  t296 = extract<39:32>(v2050)
  t297 = extract<31:24>(v2050)
  t298 = extract<23:16>(v2050)
  t299 = extract<15:8>(v2050)
  t300 = extract<63:56>(v2059)
  t301 = extract<55:48>(v2059)
  t302 = extract<47:40>(v2059)
  t303 = extract<39:32>(v2059)
  t304 = extract<31:24>(v2059)
  t305 = extract<23:16>(v2059)
  t306 = extract<15:8>(v2059)
  t307 = extract<63:56>(v2058)
  t308 = extract<55:48>(v2058)
  t309 = extract<47:40>(v2058)
  t310 = extract<39:32>(v2058)
  t311 = extract<31:24>(v2058)
  t312 = extract<23:16>(v2058)
  t313 = extract<15:8>(v2058)
  t314 = extract<63:56>(v2057)
  t315 = extract<55:48>(v2057)
  t316 = extract<47:40>(v2057)
  t317 = extract<39:32>(v2057)
  t318 = extract<31:24>(v2057)
  t319 = extract<23:16>(v2057)
  t320 = extract<15:8>(v2057)
  t321 = extract<63:56>(v2048)
  t322 = extract<55:48>(v2048)
  t323 = extract<47:40>(v2048)
  t324 = extract<39:32>(v2048)
  t325 = extract<31:24>(v2048)
  t326 = extract<23:16>(v2048)
  t327 = extract<15:8>(v2048)
  t328 = extract<63:56>(v2051)
  t329 = extract<55:48>(v2051)
  t330 = extract<47:40>(v2051)
  t331 = extract<39:32>(v2051)
  t332 = extract<31:24>(v2051)
  t333 = extract<23:16>(v2051)
  t334 = extract<15:8>(v2051)
  t335 = extract<63:56>(v3258)
  t336 = extract<55:48>(v3258)
  t337 = extract<47:40>(v3258)
  t338 = extract<39:32>(v3258)
  t339 = extract<31:24>(v3258)
  t340 = extract<23:16>(v3258)
  t341 = extract<15:8>(v3258)
  t342 = extract<63:56>(v3271)
  t343 = extract<55:48>(v3271)
  t344 = extract<47:40>(v3271)
  t345 = extract<39:32>(v3271)
  t346 = extract<31:24>(v3271)
  t347 = extract<23:16>(v3271)
  t348 = extract<15:8>(v3271)
  t349 = extract<63:56>(v3284)
  t350 = extract<55:48>(v3284)
  t351 = extract<47:40>(v3284)
  t352 = extract<39:32>(v3284)
  t353 = extract<31:24>(v3284)
  t354 = extract<23:16>(v3284)
  t355 = extract<15:8>(v3284)
  t356 = extract<63:56>(v3297)
  t357 = extract<55:48>(v3297)
  t358 = extract<47:40>(v3297)
  t359 = extract<39:32>(v3297)
  t360 = extract<31:24>(v3297)
  t361 = extract<23:16>(v3297)
  t362 = extract<15:8>(v3297)
  t363 = extract<63:56>(v3310)
  t364 = extract<55:48>(v3310)
  t365 = extract<47:40>(v3310)
  t366 = extract<39:32>(v3310)
  t367 = extract<31:24>(v3310)
  t368 = extract<23:16>(v3310)
  t369 = extract<15:8>(v3310)
  t370 = extract<63:56>(v3336)
  t371 = extract<55:48>(v3336)
  t372 = extract<47:40>(v3336)
  t373 = extract<39:32>(v3336)
  t374 = extract<31:24>(v3336)
  t375 = extract<23:16>(v3336)
  t376 = extract<15:8>(v3336)
  t377 = extract<63:56>(v3349)
  t378 = extract<55:48>(v3349)
  t379 = extract<47:40>(v3349)
  t380 = extract<39:32>(v3349)
  t381 = extract<31:24>(v3349)
  t382 = extract<23:16>(v3349)
  t383 = extract<15:8>(v3349)
  t384 = extract<63:56>(v3362)
  t385 = extract<55:48>(v3362)
  t386 = extract<47:40>(v3362)
  t387 = extract<39:32>(v3362)
  t388 = extract<31:24>(v3362)
  t389 = extract<23:16>(v3362)
  t390 = extract<15:8>(v3362)
  t391 = extract<63:56>(v3375)
  t392 = extract<55:48>(v3375)
  t393 = extract<47:40>(v3375)
  t394 = extract<39:32>(v3375)
  t395 = extract<31:24>(v3375)
  t396 = extract<23:16>(v3375)
  t397 = extract<15:8>(v3375)
  t398 = extract<63:56>(v3454)
  t399 = extract<55:48>(v3454)
  t400 = extract<47:40>(v3454)
  t401 = extract<39:32>(v3454)
  t402 = extract<31:24>(v3454)
  t403 = extract<23:16>(v3454)
  t404 = extract<15:8>(v3454)
  t405 = extract<63:56>(v3473)
  t406 = extract<55:48>(v3473)
  t407 = extract<47:40>(v3473)
  t408 = extract<39:32>(v3473)
  t409 = extract<31:24>(v3473)
  t410 = extract<23:16>(v3473)
  t411 = extract<15:8>(v3473)
  t412 = (v3807 - v3798)
  t413 = (extract<31:0>(v3816) + zext<?>(v3825))
  t414 = extract<63:56>(v4184)
  t415 = extract<55:48>(v4184)
  t416 = extract<47:40>(v4184)
  t417 = extract<39:32>(v4184)
  t418 = extract<31:24>(v4184)
  t419 = extract<23:16>(v4184)
  t420 = extract<15:8>(v4184)
  t421 = extract<63:56>(v4209)
  t422 = extract<55:48>(v4209)
  t423 = extract<47:40>(v4209)
  t424 = extract<39:32>(v4209)
  t425 = extract<31:24>(v4209)
  t426 = extract<23:16>(v4209)
  t427 = extract<15:8>(v4209)
  t428 = extract<63:56>(v4334)
  t429 = extract<55:48>(v4334)
  t430 = extract<47:40>(v4334)
  t431 = extract<39:32>(v4334)
  t432 = extract<31:24>(v4334)
  t433 = extract<23:16>(v4334)
  t434 = extract<15:8>(v4334)
  t435 = (extract<31:0>(v4403) + 0x180)
  t436 = (v4359 - v4370)
  t437 = (v4387 - v4370)
  t438 = ((extract<31:0>(v4434) + v4410) + zext<?>(v4438))
  t439 = extract<63:56>(v4573)
  t440 = extract<55:48>(v4573)
  t441 = extract<47:40>(v4573)
  t442 = extract<39:32>(v4573)
  t443 = extract<31:24>(v4573)
  t444 = extract<23:16>(v4573)
  t445 = extract<15:8>(v4573)
  t446 = (v4960 - v4967)
  t447 = (((v4898 == 1) ? 0x1 : 0x0) & v4265)
  t448 = zext<?>(v4981)
  t449 = (extract<31:0>(v4979) & v4982)
  t450 = extract<63:56>(v4986)
  t451 = extract<55:48>(v4986)
  t452 = extract<47:40>(v4986)
  t453 = extract<39:32>(v4986)
  t454 = extract<31:24>(v4985)
  t455 = extract<23:16>(v4985)
  t456 = extract<15:8>(v4985)
  t457 = extract<63:56>(v5068)
  t458 = extract<55:48>(v5068)
  t459 = extract<47:40>(v5068)
  t460 = extract<39:32>(v5068)
  t461 = extract<31:24>(v5068)
  t462 = extract<23:16>(v5068)
  t463 = extract<15:8>(v5068)
  t464 = (v5436 - v5443)
  t465 = (((v5374 == 1) ? 0x1 : 0x0) & 0x1)
  t466 = zext<?>(v5457)
  t467 = (extract<31:0>(v5455) & v5458)
  t468 = extract<63:56>(v5522)
  t469 = extract<55:48>(v5522)
  t470 = extract<47:40>(v5522)
  t471 = extract<39:32>(v5522)
  t472 = extract<31:24>(v5522)
  t473 = extract<23:16>(v5522)
  t474 = extract<15:8>(v5522)
  t475 = extract<63:56>(v5365)
  t476 = extract<55:48>(v5365)
  t477 = extract<47:40>(v5365)
  t478 = extract<39:32>(v5365)
  t479 = extract<31:24>(v5365)
  t480 = extract<23:16>(v5365)
  t481 = extract<15:8>(v5365)
  t482 = extract<63:56>(v5469)
  t483 = extract<55:48>(v5469)
  t484 = extract<47:40>(v5469)
  t485 = extract<39:32>(v5469)
  t486 = extract<31:24>(v5461)
  t487 = extract<23:16>(v5461)
  t488 = extract<15:8>(v5461)
  t489 = extract<63:56>(v5957)
  t490 = extract<55:48>(v5957)
  t491 = extract<47:40>(v5957)
  t492 = extract<39:32>(v5957)
  t493 = (0xf0 & v4985)
  t494 = (v5977 | v5461)
  t495 = (0xf1 & v5985)
  t496 = (v5995 & 0x1)
  t497 = extract<63:56>(v6208)
  t498 = extract<55:48>(v6208)
  t499 = extract<47:40>(v6208)
  t500 = extract<39:32>(v6208)
  t501 = extract<31:24>(v6208)
  t502 = extract<23:16>(v6208)
  t503 = extract<15:8>(v6208)
  t504 = extract<63:56>(v6216)
  t505 = extract<55:48>(v6216)
  t506 = extract<47:40>(v6216)
  t507 = extract<39:32>(v6216)
  t508 = extract<31:24>(v6216)
  t509 = extract<23:16>(v6216)
  t510 = extract<15:8>(v6216)
  t511 = extract<63:56>(v6343)
  t512 = extract<55:48>(v6343)
  t513 = extract<47:40>(v6343)
  t514 = extract<39:32>(v6343)
  t515 = extract<31:24>(v6343)
  t516 = extract<23:16>(v6343)
  t517 = extract<15:8>(v6343)
  t518 = extract<63:56>(v6034)
  t519 = extract<55:48>(v6034)
  t520 = extract<47:40>(v6034)
  t521 = extract<39:32>(v6034)
  t522 = extract<31:24>(v6034)
  t523 = extract<23:16>(v6034)
  t524 = extract<15:8>(v6034)
  t525 = extract<63:56>(v6514)
  t526 = extract<55:48>(v6514)
  t527 = extract<47:40>(v6514)
  t528 = extract<39:32>(v6514)
  t529 = extract<31:24>(v6514)
  t530 = extract<23:16>(v6514)
  t531 = extract<15:8>(v6514)
  t532 = extract<63:56>(v6549)
  t533 = extract<55:48>(v6549)
  t534 = extract<47:40>(v6549)
  t535 = extract<39:32>(v6549)
  t536 = extract<31:24>(v6549)
  t537 = extract<23:16>(v6549)
  t538 = extract<15:8>(v6549)
  t539 = extract<63:56>(v6686)
  t540 = extract<55:48>(v6686)
  t541 = extract<47:40>(v6686)
  t542 = extract<39:32>(v6686)
  t543 = extract<31:24>(v6686)
  t544 = extract<23:16>(v6686)
  t545 = extract<15:8>(v6686)
  t546 = extract<63:56>(v6961)
  t547 = extract<55:48>(v6961)
  t548 = extract<47:40>(v6961)
  t549 = extract<39:32>(v6961)
  t550 = extract<31:24>(v6961)
  t551 = extract<23:16>(v6961)
  t552 = extract<15:8>(v6961)
  t553 = extract<63:56>(v7266)
  t554 = extract<55:48>(v7266)
  t555 = extract<47:40>(v7266)
  t556 = extract<39:32>(v7266)
  t557 = extract<31:24>(v7266)
  t558 = extract<23:16>(v7266)
  t559 = extract<15:8>(v7266)
  t560 = extract<63:56>(v7313)
  t561 = extract<55:48>(v7313)
  t562 = extract<47:40>(v7313)
  t563 = extract<39:32>(v7313)
  t564 = extract<31:24>(v7313)
  t565 = extract<23:16>(v7313)
  t566 = extract<15:8>(v7313)
  t567 = extract<63:56>(v7482)
  t568 = extract<55:48>(v7482)
  t569 = extract<47:40>(v7482)
  t570 = extract<39:32>(v7482)
  t571 = extract<31:24>(v7482)
  t572 = extract<23:16>(v7482)
  t573 = extract<15:8>(v7482)
  t574 = extract<63:56>(v7472)
  t575 = extract<55:48>(v7472)
  t576 = extract<47:40>(v7472)
  t577 = extract<39:32>(v7472)
  t578 = extract<31:24>(v7472)
  t579 = extract<23:16>(v7472)
  t580 = extract<15:8>(v7472)
  t581 = extract<63:56>(v7438)
  t582 = extract<55:48>(v7438)
  t583 = extract<47:40>(v7438)
  t584 = extract<39:32>(v7438)
  t585 = extract<31:24>(v7438)
  t586 = extract<23:16>(v7438)
  t587 = extract<15:8>(v7438)
  t588 = (v7494 & v7613)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822cfb94: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x182273cb1: mov rbp, rsp
    rbp = v2770;

    // 0x182273cbb: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x182273cc0: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x182273ccf: sub r8, rax
    r8 = t1;

    // 0x182273cf5: mov r15, rdx
    r15 = v2837;

    // 0x182273d24: setb bl
    rbx = t2;

    // 0x182273d34: mov rdi, rdx
    rdi = v2882;

    // 0x182273d3e: mov rcx, rdi
    rcx = v2911;

    // 0x182273d45: mov r13, rdi
    r13 = v2911;

    // 0x182273d59: mov r10, rdx
    r10 = v2882;

    // 0x182273d63: mov rcx, r10
    rcx = v2951;

    // 0x182273d6a: mov r11, r10
    r11 = v2951;

    // 0x182273da3: mov rdi, rdx
    rdi = v2882;

    // 0x182273dad: mov rcx, rdi
    rcx = v3040;

    // 0x182273db4: mov r10, rdi
    r10 = v3040;

    // 0x182273dd5: or bl, r15b
    rbx = t2;

    // 0x182273e0a: mov r10, rdx
    r10 = v2882;

    // 0x182273e14: mov rcx, r10
    rcx = v3164;

    // 0x182273e1b: mov r11, r10
    r11 = v3164;

    // 0x182273e46: mov rdx, rcx
    rdx = v3225;

    // 0x182273e4d: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x182273e58: mov rcx, qword ptr [r12 + 8]
    rcx = v2056;

    // 0x182273e64: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2049;

    // 0x182273e6d: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2053;

    // 0x182273e76: mov rcx, qword ptr [r12 + 0x68]
    rcx = v2050;

    // 0x182273e82: mov rcx, qword ptr [r12 + 0xd8]
    rcx = v2059;

    // 0x182273e9d: mov rcx, qword ptr [r12 + 0x118]
    rcx = v2058;

    // 0x182273eac: mov rcx, qword ptr [r12 + 0x130]
    rcx = v2057;

    // 0x182273eb8: mov rcx, qword ptr [r12 + 0x160]
    rcx = v2048;

    // 0x182273ec7: mov r10, qword ptr [r12 + 0x168]
    r10 = v2051;

    // 0x182273ed6: mov r9, qword ptr [r12 + 0x188]
    r9 = v2598;

    // 0x182273ee5: mov rsi, qword ptr [r12 + 0x190]
    rsi = v2652;

    // 0x182273eed: mov r9, qword ptr [r12 + 0x28]
    r9 = v2055;

    // 0x182273ef6: mov r8, r10
    r8 = v3375;

    // 0x182273f11: imul rcx, r10
    rcx = t3;

    // 0x182273f2a: add rcx, r8
    rcx = v3433;

    // 0x182273f31: add r9, rcx
    r9 = t4;

    // 0x182273f4d: mov r10, rax
    r10 = v3405;

    // 0x182273f68: or r8, r10
    r8 = v3505;

    // 0x182273f8a: or r9, rax
    r9 = v3592;

    // 0x182273fb1: mov rax, rbx
    rax = v3642;

    // 0x182273ff0: mov r11, rbx
    r11 = v3642;

    // 0x182273ff3: mov r9, rbx
    r9 = v3642;

    // 0x18227400a: add r10, r8
    r10 = v3697;

    // 0x18227402e: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3258;

    // 0x182274035: sub r11, rbx
    r11 = t5;

    // 0x182274046: mov rax, rbx
    rax = v3780;

    // 0x182274049: and rax, r8
    rax = t6;

    // 0x18227404c: lea r15, [rbx + 8]
    r15 = t7;

    // 0x182274050: and r15, r8
    r15 = t8;

    // 0x182274053: mov r9, rbx
    r9 = v3780;

    // 0x182274056: shr r9, 0x26
    r9 = t9;

    // 0x18227405d: adc r9d, 0
    r9 = t10;

    // 0x182274065: shl r9, 0x26
    r9 = t11;

    // 0x182274069: or r9, r15
    r9 = t12;

    // 0x18227408f: mov rcx, rax
    rcx = v3896;

    // 0x1822740ba: sub rsi, r9
    rsi = t13;

    // 0x1822740bd: add r10, rsi
    r10 = t14;

    // 0x1822740c0: imul r10, rax
    r10 = v3940;

    // 0x1822740d1: add rbx, rsi
    rbx = t15;

    // 0x1822740d4: sub rbx, r10
    rbx = t16;

    // 0x1822740e1: add r15, rbx
    r15 = t17;

    // 0x1822740f1: add rbx, rsi
    rbx = t18;

    // 0x1822740f4: add r9, r10
    r9 = t19;

    // 0x1822740f7: sub rbx, r10
    rbx = t20;

    // 0x1822740fa: mov r8, qword ptr [rbp - 0x10]
    r8 = v2869;

    // 0x1822740fe: imul r15, r8
    r15 = v3979;

    // 0x182274102: add r9, r15
    r9 = t21;

    // 0x182274105: sub rbx, r15
    rbx = t22;

    // 0x182274112: add r10, rbx
    r10 = t23;

    // 0x182274122: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3388;

    // 0x18227414a: add rbx, r15
    rbx = v4083;

    // 0x18227414d: mov r11, qword ptr [rbp - 8]
    r11 = v2837;

    // 0x182274160: mov r9, rax
    r9 = v4120;

    // 0x182274163: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3284;

    // 0x182274167: sub r9, rdx
    r9 = t24;

    // 0x18227416e: mov r10, rax
    r10 = v4120;

    // 0x182274171: mov r15, qword ptr [rbp - 0x18]
    r15 = v3118;

    // 0x182274185: mov r10, rcx
    r10 = v3898;

    // 0x182274195: imul rsi, qword ptr [rbp - 0x98]
    rsi = v3473;

    // 0x1822741a4: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3454;

    // 0x1822741a8: sub rcx, rsi
    rcx = t25;

    // 0x1822741ab: add rcx, qword ptr [r9 + rdx]
    rcx = t26;

    // 0x1822741c0: mov rcx, rdx
    rcx = v4124;

    // 0x1822741c3: sub rcx, r15
    rcx = t27;

    // 0x1822741c6: add rcx, r9
    rcx = t28;

    // 0x1822741c9: mov rsi, r10
    rsi = v4160;

    // 0x1822741d0: imul rsi, rdi
    rsi = v4152;

    // 0x1822741d4: sub rcx, rsi
    rcx = t29;

    // 0x1822741e1: add r9, rcx
    r9 = t30;

    // 0x1822741ea: mov r15, r8
    r15 = v4020;

    // 0x1822741ed: imul r9, r8
    r9 = v4282;

    // 0x1822741f1: sub rdi, r9
    rdi = t31;

    // 0x1822741f4: add rsi, r9
    rsi = t32;

    // 0x1822741fb: mov rbx, r11
    rbx = v4103;

    // 0x1822741fe: add rsi, rdi
    rsi = v4320;

    // 0x182274208: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2882;

    // 0x18227420f: mov rsi, r11
    rsi = v4353;

    // 0x18227421f: mov r8, qword ptr [rbp - 0x80]
    r8 = v3310;

    // 0x182274223: lea rdi, [r8 + r11]
    rdi = t33;

    // 0x182274227: and rdi, rcx
    rdi = t34;

    // 0x18227422a: lea r9, [r8 + r11]
    r9 = t33;

    // 0x18227422e: add r9, 0x18
    r9 = t35;

    // 0x182274232: and r9, rcx
    r9 = t36;

    // 0x182274235: mov rcx, r11
    rcx = v4353;

    // 0x18227423c: shr r8, 0x26
    r8 = t37;

    // 0x182274240: add r8d, ecx
    r8 = t38;

    // 0x182274248: seta cl
    rcx = t39;

    // 0x18227424e: adc ecx, r8d
    rcx = t40;

    // 0x182274251: shl rcx, 0x26
    rcx = t41;

    // 0x182274255: or rcx, r9
    rcx = t42;

    // 0x182274272: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3401;

    // 0x182274279: sub rsi, rcx
    rsi = t43;

    // 0x18227427c: add rdi, rsi
    rdi = t44;

    // 0x18227428c: add r8, rsi
    r8 = t45;

    // 0x18227428f: imul rdi, r10
    rdi = v4496;

    // 0x182274293: add rcx, rdi
    rcx = t46;

    // 0x182274296: mov rdx, rax
    rdx = v4120;

    // 0x182274299: sub rdx, rcx
    rdx = t47;

    // 0x18227429c: imul rdx, r15
    rdx = v4535;

    // 0x1822742a0: sub r8, rdx
    r8 = t48;

    // 0x1822742a3: sub r8, rdi
    r8 = t49;

    // 0x1822742b0: add rax, r8
    rax = t50;

    // 0x1822742b3: add rdx, rcx
    rdx = t51;

    // 0x1822742c7: mov rdi, r11
    rdi = v4353;

    // 0x1822742d1: mov rcx, rdi
    rcx = v4603;

    // 0x1822742d8: mov rdx, rdi
    rdx = v4603;

    // 0x1822742ec: mov r10, rdx
    r10 = v4643;

    // 0x182274300: mov r13, qword ptr [rbp - 0x28]
    r13 = v3349;

    // 0x182274304: mov rdx, r13
    rdx = v4665;

    // 0x182274307: xor rdx, rdi
    rdx = t52;

    // 0x18227430a: imul rdx, rdi
    rdx = t53;

    // 0x18227430e: mov rcx, rdx
    rcx = v4676;

    // 0x182274311: shr rcx, 0x3c
    rcx = t54;

    // 0x182274315: mov rsi, rdx
    rsi = v4676;

    // 0x182274318: shr rsi, 0x20
    rsi = t55;

    // 0x18227431c: shr rsi, cl
    rsi = t56;

    // 0x18227431f: xor rsi, rdx
    rsi = t57;

    // 0x18227432c: mov r9, r13
    r9 = v4665;

    // 0x18227432f: xor r9, r8
    r9 = t58;

    // 0x182274332: imul r9, r8
    r9 = t59;

    // 0x182274336: mov rcx, r9
    rcx = v4723;

    // 0x182274339: shr rcx, 0x3c
    rcx = t60;

    // 0x18227433d: mov rdx, r9
    rdx = v4723;

    // 0x182274340: shr rdx, 0x20
    rdx = t61;

    // 0x182274344: shr rdx, cl
    rdx = t62;

    // 0x182274347: imul rsi, rdi
    rsi = t63;

    // 0x18227434b: xor rdx, r9
    rdx = t64;

    // 0x18227434e: imul rdx, r8
    rdx = t65;

    // 0x182274352: xor rsi, rdx
    rsi = t66;

    // 0x18227435f: mov r8, r13
    r8 = v4665;

    // 0x182274362: xor r8, rdi
    r8 = t67;

    // 0x182274365: imul r8, rdi
    r8 = t68;

    // 0x182274369: mov rcx, r8
    rcx = v4785;

    // 0x18227436c: shr rcx, 0x3c
    rcx = t69;

    // 0x182274370: mov r9, r8
    r9 = v4785;

    // 0x182274373: shr r9, 0x20
    r9 = t70;

    // 0x182274377: shr r9, cl
    r9 = t71;

    // 0x182274384: xor rcx, rsi
    rcx = t72;

    // 0x182274387: xor r9, r8
    r9 = t73;

    // 0x18227438a: imul r9, rdi
    r9 = t74;

    // 0x18227438e: xor r9, rdx
    r9 = t75;

    // 0x18227439b: xor r8, r9
    r8 = t76;

    // 0x1822743c5: sub rsi, rdi
    rsi = v4879;

    // 0x1822743c8: imul rsi, qword ptr [rbp - 0x78]
    rsi = v4881;

    // 0x1822743cd: or r8, rcx
    r8 = t77;

    // 0x1822743d0: sete bl
    rbx = t78;

    // 0x1822743dd: mov r9, r13
    r9 = v4665;

    // 0x1822743e0: xor r9, r8
    r9 = t79;

    // 0x1822743e3: imul r9, r8
    r9 = t80;

    // 0x1822743e7: mov rcx, r9
    rcx = v4913;

    // 0x1822743ea: shr rcx, 0x3c
    rcx = t81;

    // 0x1822743ee: mov r10, r9
    r10 = v4913;

    // 0x1822743f1: shr r10, 0x20
    r10 = t82;

    // 0x1822743f5: shr r10, cl
    r10 = t83;

    // 0x1822743f8: and bl, byte ptr [rbp - 0x30]
    rbx = t84;

    // 0x1822743fb: xor r10, r9
    r10 = t85;

    // 0x1822743fe: imul r10, r8
    r10 = t86;

    // 0x182274402: xor r10, rdx
    r10 = t87;

    // 0x182274417: sete cl
    rcx = t88;

    // 0x18227441a: movzx eax, bl
    rax = t89;

    // 0x18227441d: and ecx, eax
    rcx = t90;

    // 0x18227441f: mov r9, rcx
    r9 = v4986;

    // 0x182274430: mov r8, r13
    r8 = v4665;

    // 0x182274433: xor r8, rax
    r8 = t91;

    // 0x182274436: imul r8, rax
    r8 = t92;

    // 0x18227443a: mov rcx, r8
    rcx = v5017;

    // 0x18227443d: shr rcx, 0x3c
    rcx = t93;

    // 0x182274445: mov r10, r8
    r10 = v5017;

    // 0x182274448: shr r10, 0x20
    r10 = t94;

    // 0x18227444c: shr r10, cl
    r10 = t95;

    // 0x18227444f: xor r10, r8
    r10 = t96;

    // 0x182274452: imul r10, rax
    r10 = t97;

    // 0x182274456: xor r10, rdx
    r10 = t98;

    // 0x182274460: add rsi, rdi
    rsi = v4889;

    // 0x182274463: mov rax, r10
    rax = v5068;

    // 0x182274466: sub rax, rsi
    rax = t99;

    // 0x182274473: add r15, rax
    r15 = t100;

    // 0x182274476: imul r15, r9
    r15 = t101;

    // 0x182274484: mov rdx, r13
    rdx = v4665;

    // 0x182274487: xor rdx, rax
    rdx = t102;

    // 0x18227448a: imul rdx, rax
    rdx = t103;

    // 0x18227448e: mov rcx, rdx
    rcx = v5129;

    // 0x182274491: shr rcx, 0x3c
    rcx = t104;

    // 0x182274495: mov rdi, rdx
    rdi = v5129;

    // 0x182274498: shr rdi, 0x20
    rdi = t105;

    // 0x18227449c: shr rdi, cl
    rdi = t106;

    // 0x18227449f: add r15, rsi
    r15 = t107;

    // 0x1822744a2: xor rdi, rdx
    rdi = t108;

    // 0x1822744a5: imul rdi, rax
    rdi = t109;

    // 0x1822744b3: mov rsi, r13
    rsi = v4665;

    // 0x1822744b6: xor rsi, rdx
    rsi = t110;

    // 0x1822744b9: imul rsi, rdx
    rsi = t111;

    // 0x1822744bd: mov rcx, rsi
    rcx = v5188;

    // 0x1822744c0: shr rcx, 0x3c
    rcx = t112;

    // 0x1822744c4: mov rax, rsi
    rax = v5188;

    // 0x1822744c7: shr rax, 0x20
    rax = t113;

    // 0x1822744cb: shr rax, cl
    rax = t114;

    // 0x1822744ce: xor rax, rsi
    rax = t115;

    // 0x1822744d1: imul rax, rdx
    rax = t116;

    // 0x1822744d5: xor rdi, rax
    rdi = t117;

    // 0x1822744e2: xor rdx, rdi
    rdx = t118;

    // 0x1822744ef: mov rdi, r13
    rdi = v4665;

    // 0x1822744f2: xor rdi, rsi
    rdi = t119;

    // 0x1822744f5: imul rdi, rsi
    rdi = t120;

    // 0x1822744f9: mov rcx, rdi
    rcx = v5255;

    // 0x1822744fc: shr rcx, 0x3c
    rcx = t121;

    // 0x182274500: mov r9, rdi
    r9 = v5255;

    // 0x182274503: shr r9, 0x20
    r9 = t122;

    // 0x182274507: shr r9, cl
    r9 = t123;

    // 0x18227450a: xor r9, rdi
    r9 = t124;

    // 0x18227450d: imul r9, rsi
    r9 = t125;

    // 0x182274511: xor r9, rax
    r9 = t126;

    // 0x18227451e: xor rcx, r9
    rcx = t127;

    // 0x18227452e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2869;

    // 0x18227453f: sub r8, r15
    r8 = t128;

    // 0x18227454a: imul r8, rsi
    r8 = v5344;

    // 0x18227454e: or rcx, rdx
    rcx = t129;

    // 0x182274551: sete dl
    rdx = t130;

    // 0x182274554: and dl, dil
    rdx = t131;

    // 0x182274561: mov r9, r13
    r9 = v4665;

    // 0x182274564: xor r9, rsi
    r9 = t132;

    // 0x182274567: imul r9, rsi
    r9 = t133;

    // 0x18227456b: mov rcx, r9
    rcx = v5396;

    // 0x18227456e: shr rcx, 0x3c
    rcx = t134;

    // 0x182274572: mov r10, r9
    r10 = v5396;

    // 0x182274575: shr r10, 0x20
    r10 = t135;

    // 0x182274579: shr r10, cl
    r10 = t136;

    // 0x18227457c: xor r10, r9
    r10 = t137;

    // 0x18227457f: imul r10, rsi
    r10 = t138;

    // 0x182274583: xor r10, rax
    r10 = t139;

    // 0x182274598: sete sil
    rsi = t140;

    // 0x18227459c: movzx ecx, dl
    rcx = t141;

    // 0x18227459f: and esi, ecx
    rsi = t142;

    // 0x1822745a1: mov r12, rsi
    r12 = v5462;

    // 0x1822745ae: mov rsi, r13
    rsi = v4665;

    // 0x1822745b1: xor rsi, rdx
    rsi = t143;

    // 0x1822745b4: imul rsi, rdx
    rsi = t144;

    // 0x1822745b8: mov rcx, rsi
    rcx = v5482;

    // 0x1822745bb: shr rcx, 0x3c
    rcx = t145;

    // 0x1822745bf: mov rdi, rsi
    rdi = v5482;

    // 0x1822745c2: shr rdi, 0x20
    rdi = t146;

    // 0x1822745c6: shr rdi, cl
    rdi = t147;

    // 0x1822745c9: xor rdi, rsi
    rdi = t148;

    // 0x1822745cc: imul rdi, rdx
    rdi = t149;

    // 0x1822745d0: xor rdi, rax
    rdi = t150;

    // 0x1822745da: mov rax, rdi
    rax = v5522;

    // 0x1822745dd: sub rax, r15
    rax = t151;

    // 0x1822745e0: sub rax, r8
    rax = t152;

    // 0x1822745f4: add r10, rax
    r10 = t153;

    // 0x182274601: mov r14, r11
    r14 = v4353;

    // 0x182274604: mov rsi, r11
    rsi = v4353;

    // 0x18227460e: mov rcx, rsi
    rcx = v5592;

    // 0x182274615: mov rax, rsi
    rax = v5592;

    // 0x182274630: mov rcx, r11
    rcx = v5630;

    // 0x182274637: mov r13, r11
    r13 = v5630;

    // 0x182274669: mov r9, r14
    r9 = v5581;

    // 0x182274673: mov rcx, r9
    rcx = v5708;

    // 0x18227467a: mov r11, r9
    r11 = v5708;

    // 0x1822746a5: mov r11, r14
    r11 = v5581;

    // 0x1822746af: mov rcx, r11
    rcx = v5775;

    // 0x1822746b6: mov r13, r11
    r13 = v5775;

    // 0x1822746da: mov rdx, r12
    rdx = v5469;

    // 0x1822746e1: imul r10, r12
    r10 = t154;

    // 0x1822746e5: mov rsi, qword ptr [rbp - 8]
    rsi = v2837;

    // 0x1822746f0: lea rdi, [r8 + r10]
    rdi = t155;

    // 0x1822746f4: add rdi, r15
    rdi = t156;

    // 0x182274701: sub r8, rdi
    r8 = t157;

    // 0x18227471d: mov r11, rcx
    r11 = v5914;

    // 0x182274737: or r9, qword ptr [rbp - 0x18]
    r9 = v4986;

    // 0x182274742: and ecx, r9d
    rcx = t158;

    // 0x182274745: or ecx, edx
    rcx = t159;

    // 0x18227474b: and r9d, ecx
    r9 = t160;

    // 0x18227474e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3271;

    // 0x182274752: sub rcx, r14
    rcx = t161;

    // 0x182274755: and r9d, 1
    r9 = t162;

    // 0x182274759: mov rdx, r11
    rdx = v5921;

    // 0x18227475c: or r9d, edx
    r9 = t162;

    // 0x18227475f: imul r9, rcx
    r9 = t163;

    // 0x182274763: add r9, r14
    r9 = t164;

    // 0x182274777: mov rcx, r14
    rcx = v6051;

    // 0x18227477e: mov rbx, r14
    rbx = v6051;

    // 0x182274792: mov r13, qword ptr [rbp - 0xe8]
    r13 = v4334;

    // 0x18227479d: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4573;

    // 0x1822747a4: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4850;

    // 0x1822747c1: mov rax, rbx
    rax = v6114;

    // 0x1822747c4: sub rax, r15
    rax = t165;

    // 0x1822747c7: sub rax, qword ptr [rbp - 0xb8]
    rax = t166;

    // 0x1822747ce: sub rax, r10
    rax = t167;

    // 0x1822747d1: sub rax, r8
    rax = v6150;

    // 0x1822747de: add rsi, rax
    rsi = t168;

    // 0x1822747e1: add rdi, qword ptr [rbp - 0xa8]
    rdi = t169;

    // 0x1822747e8: add rdi, r8
    rdi = v6176;

    // 0x1822747f5: add rax, rdi
    rax = t170;

    // 0x1822747fc: mov rcx, rdx
    rcx = v6021;

    // 0x1822747ff: add rax, rsi
    rax = v6194;

    // 0x182274802: mov rdi, rax
    rdi = v6208;

    // 0x182274813: mov rax, qword ptr [rbp - 0x40]
    rax = v3225;

    // 0x182274825: add rdx, r10
    rdx = v6237;

    // 0x182274828: mov r12, qword ptr [rbp - 0x78]
    r12 = v4171;

    // 0x18227482c: imul rdx, r12
    rdx = v6239;

    // 0x182274834: or r12, rax
    r12 = v6247;

    // 0x182274837: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5886;

    // 0x18227483b: mov rsi, rbx
    rsi = v6271;

    // 0x18227483e: mov r13, qword ptr [rbp - 0x38]
    r13 = v5352;

    // 0x182274842: or rsi, r13
    rsi = v6275;

    // 0x182274845: or rsi, r12
    rsi = v6277;

    // 0x182274848: mov rax, rcx
    rax = v6206;

    // 0x18227484b: mov r8, qword ptr [rbp - 0x30]
    r8 = v5469;

    // 0x18227484f: or rax, r8
    rax = v6293;

    // 0x182274852: or rax, rsi
    rax = t171;

    // 0x182274855: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2673;

    // 0x18227485c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3258;

    // 0x182274863: sub rsi, r11
    rsi = v6322;

    // 0x182274866: or rax, qword ptr [rbp - 0x18]
    rax = t172;

    // 0x18227486a: imul rsi, rax
    rsi = t173;

    // 0x18227486e: add rsi, r11
    rsi = v6339;

    // 0x182274879: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3297;

    // 0x182274880: mov r9, qword ptr [rbp - 0x108]
    r9 = v3336;

    // 0x182274887: sub rdi, r9
    rdi = t174;

    // 0x18227488a: mov r15, qword ptr [rbp - 0x48]
    r15 = v5957;

    // 0x18227488e: mov rsi, r15
    rsi = v6385;

    // 0x182274891: imul rsi, rdi
    rsi = t175;

    // 0x182274895: sub r11, r9
    r11 = t176;

    // 0x182274898: sub r11, rsi
    r11 = t177;

    // 0x18227489b: imul r11, r13
    r11 = v6401;

    // 0x18227489f: add r11, rsi
    r11 = t178;

    // 0x1822748a2: add r9, r11
    r9 = t179;

    // 0x1822748a5: sub rdi, r11
    rdi = t180;

    // 0x1822748a8: mov rsi, rdi
    rsi = v6429;

    // 0x1822748ab: imul rsi, r8
    rsi = t181;

    // 0x1822748af: add r9, rsi
    r9 = t182;

    // 0x1822748b2: add r11, rsi
    r11 = t183;

    // 0x1822748b5: sub rdi, rsi
    rdi = t184;

    // 0x1822748b8: neg r11
    r11 = t185;

    // 0x1822748bb: mov r14, rbx
    r14 = v6271;

    // 0x1822748c2: add r9, r11
    r9 = v6443;

    // 0x1822748c5: sub rdi, r11
    rdi = v6459;

    // 0x1822748cc: mov rbx, rcx
    rbx = v6206;

    // 0x1822748d3: add rdi, r9
    rdi = v6481;

    // 0x1822748da: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3323;

    // 0x1822748e1: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3310;

    // 0x1822748e5: sub rcx, rsi
    rcx = t186;

    // 0x1822748e8: imul rcx, rax
    rcx = t187;

    // 0x1822748ec: add rcx, rsi
    rcx = t188;

    // 0x1822748f6: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3362;

    // 0x1822748fd: mov r11, qword ptr [rbp - 0x58]
    r11 = v6090;

    // 0x182274901: sub rsi, r11
    rsi = v6568;

    // 0x182274904: imul r15, rsi
    r15 = t189;

    // 0x182274908: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3761;

    // 0x18227490f: sub rdi, r11
    rdi = v6584;

    // 0x182274912: sub rdi, r15
    rdi = t190;

    // 0x182274915: imul rdi, r13
    rdi = v6594;

    // 0x182274919: add rdi, r15
    rdi = t191;

    // 0x18227491c: sub rsi, rdi
    rsi = t192;

    // 0x18227491f: mov rax, rsi
    rax = v6614;

    // 0x182274922: imul rax, r8
    rax = t193;

    // 0x182274926: lea rcx, [rdi + r11]
    rcx = v6606;

    // 0x18227492a: add rcx, rax
    rcx = t194;

    // 0x18227492d: add rdi, rax
    rdi = t195;

    // 0x182274930: sub rsi, rax
    rsi = t196;

    // 0x182274933: neg rdi
    rdi = t197;

    // 0x18227493a: add rcx, rdi
    rcx = v6630;

    // 0x18227493d: sub rsi, rdi
    rsi = v6646;

    // 0x182274944: add rsi, rcx
    rsi = v6666;

    // 0x18227494e: mov r8, rdx
    r8 = v6309;

    // 0x18227495e: mov rax, qword ptr [rbp - 0x128]
    rax = v3375;

    // 0x182274965: imul rcx, rax
    rcx = t198;

    // 0x182274969: mov rsi, rcx
    rsi = v6718;

    // 0x18227496c: mov r9, qword ptr [rbp - 0x118]
    r9 = v3409;

    // 0x182274981: add r9, rsi
    r9 = v6722;

    // 0x182274984: imul rax, rcx
    rax = t199;

    // 0x182274988: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3439;

    // 0x18227498f: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4184;

    // 0x182274996: sub rbx, rcx
    rbx = t200;

    // 0x182274999: add rbx, rax
    rbx = t201;

    // 0x1822749b2: mov rax, qword ptr [rbp - 0xc8]
    rax = v5068;

    // 0x1822749b9: sub rax, r14
    rax = v6778;

    // 0x1822749c6: add rsi, rax
    rsi = t202;

    // 0x1822749c9: add r9, rcx
    r9 = t203;

    // 0x1822749cc: mov rax, qword ptr [rbp - 0x18]
    rax = v4986;

    // 0x1822749d0: or r12, rax
    r12 = t204;

    // 0x1822749d3: imul rsi, rax
    rsi = t205;

    // 0x1822749e8: imul rdx, rax
    rdx = t206;

    // 0x1822749ec: imul rax, rbx
    rax = t207;

    // 0x1822749f0: mov r15, qword ptr [rbp - 0x20]
    r15 = v4209;

    // 0x1822749f4: sub r15, rax
    r15 = t208;

    // 0x1822749f7: imul r15, r13
    r15 = v6847;

    // 0x1822749fb: lea rdi, [rax + r15]
    rdi = t209;

    // 0x1822749ff: add r9, rdi
    r9 = t210;

    // 0x182274a02: sub rbx, rdi
    rbx = t211;

    // 0x182274a05: add rax, rcx
    rax = t212;

    // 0x182274a08: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3473;

    // 0x182274a0f: sub rdi, rax
    rdi = t213;

    // 0x182274a12: sub rdi, r15
    rdi = t214;

    // 0x182274a15: mov rax, rbx
    rax = v6869;

    // 0x182274a18: mov r13, qword ptr [rbp - 0x30]
    r13 = v5469;

    // 0x182274a1c: imul rax, r13
    rax = t215;

    // 0x182274a20: add r9, rax
    r9 = t216;

    // 0x182274a23: sub rdi, rax
    rdi = t217;

    // 0x182274a26: sub rbx, rax
    rbx = t218;

    // 0x182274a29: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5886;

    // 0x182274a31: add r9, rdi
    r9 = v6911;

    // 0x182274a34: sub rbx, rdi
    rbx = v6927;

    // 0x182274a3c: add rbx, r9
    rbx = v6941;

    // 0x182274a70: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3388;

    // 0x182274a77: add r9, rax
    r9 = v6988;

    // 0x182274a7a: add rbx, rax
    rbx = v6994;

    // 0x182274a85: sub rbx, r12
    rbx = v7011;

    // 0x182274a95: add rsi, r14
    rsi = v6815;

    // 0x182274a98: mov rax, qword ptr [rbp - 0xe0]
    rax = v5522;

    // 0x182274a9f: sub rax, rsi
    rax = t219;

    // 0x182274aac: add rbx, rax
    rbx = t220;

    // 0x182274aaf: imul rbx, r13
    rbx = t221;

    // 0x182274ab3: mov r8, r13
    r8 = v6905;

    // 0x182274ab6: mov rax, qword ptr [rbp - 0x60]
    rax = v6114;

    // 0x182274aba: sub rax, rsi
    rax = t222;

    // 0x182274abd: sub rax, rbx
    rax = t223;

    // 0x182274aca: add r15, rax
    r15 = t224;

    // 0x182274acd: mov rax, qword ptr [rbp - 0x38]
    rax = v5352;

    // 0x182274ad1: imul r12, rax
    r12 = v7044;

    // 0x182274ad5: sub r10, rdx
    r10 = t225;

    // 0x182274ae2: add r11, r10
    r11 = t226;

    // 0x182274ae5: imul r11, rax
    r11 = v7130;

    // 0x182274ae9: sub r10, r11
    r10 = t227;

    // 0x182274af6: add r14, r10
    r14 = t228;

    // 0x182274af9: imul r14, r13
    r14 = t229;

    // 0x182274afd: sub r10, r14
    r10 = t230;

    // 0x182274b0a: add r13, r10
    r13 = t231;

    // 0x182274b11: sub r10, r13
    r10 = v7164;

    // 0x182274b1e: add rax, r10
    rax = t232;

    // 0x182274b21: mov r10, qword ptr [rbp - 0x28]
    r10 = v6206;

    // 0x182274b2d: or r10, rcx
    r10 = v6935;

    // 0x182274b30: or r10, r8
    r10 = v7084;

    // 0x182274b33: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7019;

    // 0x182274b37: add rdi, rcx
    rdi = v7228;

    // 0x182274b3a: sub r9, rcx
    r9 = v7003;

    // 0x182274b3d: add rdi, r12
    rdi = v7116;

    // 0x182274b43: imul r9, r10
    r9 = t233;

    // 0x182274b47: add r9, rdi
    r9 = t234;

    // 0x182274b4a: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x182274b56: add rsi, qword ptr [rbp - 0xa8]
    rsi = t235;

    // 0x182274b5d: add rsi, rbx
    rsi = t236;

    // 0x182274b6a: add rdi, rsi
    rdi = t237;

    // 0x182274b6d: add rdi, r15
    rdi = v7305;

    // 0x182274b87: add rsi, qword ptr [rbp - 0x88]
    rsi = v3401;

    // 0x182274b92: add rsi, rdx
    rsi = t238;

    // 0x182274b95: add rsi, r11
    rsi = t239;

    // 0x182274b98: add rsi, r14
    rsi = t240;

    // 0x182274b9b: add rsi, r13
    rsi = v7370;

    // 0x182274b9e: add rsi, rax
    rsi = v7378;

    // 0x182274bab: add rax, rsi
    rax = t241;

    // 0x182274bae: add rax, qword ptr [rbp - 0x50]
    rax = t242;

    // 0x182274bb9: pop rbp
    rbp = v2057;

    // 0x18221c6ac: mov rsp, r12
    rsp = v7274;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6343;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6034;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6514;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a29b: mov r11, qword ptr [rsp + 0x118]
    r11 = v6549;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v6686;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6961;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7266;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7492;

    // 0x18005c632: mov rsi, rdx
    rsi = v7446;

    // 0x18005c635: imul rsi, r11
    rsi = t243;

    // 0x18005c639: mov rax, rsi
    rax = v7558;

    // 0x18005c63c: shr rax, 0x20
    rax = t244;

    // 0x18005c640: mov rcx, rsi
    rcx = v7558;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t245;

    // 0x18005c647: shr rax, cl
    rax = t246;

    // 0x18005c64a: xor rax, rsi
    rax = t247;

    // 0x18005c64d: imul rax, r11
    rax = t248;

    // 0x18005c651: xor rax, rdx
    rax = t249;

    // 0x18005c65e: imul rdx, rax
    rdx = t250;

    // 0x18005c66c: xor rcx, rdx
    rcx = t251;

    // 0x18005c67e: imul rax, rdx
    rax = t252;

    // 0x18005c68c: xor rsi, rax
    rsi = t253;

    // 0x18005c68f: mov r11, rcx
    r11 = v7613;

    // 0x18005c697: mov rax, r11
    rax = v7643;

    // 0x18005c69a: mul r10
    rax = t254;
    rdx = t255;

    // 0x18005c69d: div r8
    rax = t256;
    rdx = t257;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t258;
    *(uint8_t*)0x7fff001fee4e = t259;
    *(uint8_t*)0x7fff001fee4d = t260;
    *(uint8_t*)0x7fff001fee4c = t261;
    *(uint8_t*)0x7fff001fee4b = t262;
    *(uint8_t*)0x7fff001fee4a = t263;
    *(uint8_t*)0x7fff001fee49 = t264;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t265;
    *(uint8_t*)0x7fff001fee6e = t266;
    *(uint8_t*)0x7fff001fee6d = t267;
    *(uint8_t*)0x7fff001fee6c = t268;
    *(uint8_t*)0x7fff001fee6b = t269;
    *(uint8_t*)0x7fff001fee6a = t270;
    *(uint8_t*)0x7fff001fee69 = t271;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t272;
    *(uint8_t*)0x7fff001fee76 = t273;
    *(uint8_t*)0x7fff001fee75 = t274;
    *(uint8_t*)0x7fff001fee74 = t275;
    *(uint8_t*)0x7fff001fee73 = t276;
    *(uint8_t*)0x7fff001fee72 = t277;
    *(uint8_t*)0x7fff001fee71 = t278;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t279;
    *(uint8_t*)0x7fff001fee7e = t280;
    *(uint8_t*)0x7fff001fee7d = t281;
    *(uint8_t*)0x7fff001fee7c = t282;
    *(uint8_t*)0x7fff001fee7b = t283;
    *(uint8_t*)0x7fff001fee7a = t284;
    *(uint8_t*)0x7fff001fee79 = t285;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t286;
    *(uint8_t*)0x7fff001fee96 = t287;
    *(uint8_t*)0x7fff001fee95 = t288;
    *(uint8_t*)0x7fff001fee94 = t289;
    *(uint8_t*)0x7fff001fee93 = t290;
    *(uint8_t*)0x7fff001fee92 = t291;
    *(uint8_t*)0x7fff001fee91 = t292;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t293;
    *(uint8_t*)0x7fff001feeae = t294;
    *(uint8_t*)0x7fff001feead = t295;
    *(uint8_t*)0x7fff001feeac = t296;
    *(uint8_t*)0x7fff001feeab = t297;
    *(uint8_t*)0x7fff001feeaa = t298;
    *(uint8_t*)0x7fff001feea9 = t299;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t300;
    *(uint8_t*)0x7fff001fef1e = t301;
    *(uint8_t*)0x7fff001fef1d = t302;
    *(uint8_t*)0x7fff001fef1c = t303;
    *(uint8_t*)0x7fff001fef1b = t304;
    *(uint8_t*)0x7fff001fef1a = t305;
    *(uint8_t*)0x7fff001fef19 = t306;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t307;
    *(uint8_t*)0x7fff001fef5e = t308;
    *(uint8_t*)0x7fff001fef5d = t309;
    *(uint8_t*)0x7fff001fef5c = t310;
    *(uint8_t*)0x7fff001fef5b = t311;
    *(uint8_t*)0x7fff001fef5a = t312;
    *(uint8_t*)0x7fff001fef59 = t313;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t314;
    *(uint8_t*)0x7fff001fef76 = t315;
    *(uint8_t*)0x7fff001fef75 = t316;
    *(uint8_t*)0x7fff001fef74 = t317;
    *(uint8_t*)0x7fff001fef73 = t318;
    *(uint8_t*)0x7fff001fef72 = t319;
    *(uint8_t*)0x7fff001fef71 = t320;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t321;
    *(uint8_t*)0x7fff001fefa6 = t322;
    *(uint8_t*)0x7fff001fefa5 = t323;
    *(uint8_t*)0x7fff001fefa4 = t324;
    *(uint8_t*)0x7fff001fefa3 = t325;
    *(uint8_t*)0x7fff001fefa2 = t326;
    *(uint8_t*)0x7fff001fefa1 = t327;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t328;
    *(uint8_t*)0x7fff001fefae = t329;
    *(uint8_t*)0x7fff001fefad = t330;
    *(uint8_t*)0x7fff001fefac = t331;
    *(uint8_t*)0x7fff001fefab = t332;
    *(uint8_t*)0x7fff001fefaa = t333;
    *(uint8_t*)0x7fff001fefa9 = t334;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t258;
    *(uint8_t*)0x7fff001fee26 = t259;
    *(uint8_t*)0x7fff001fee25 = t260;
    *(uint8_t*)0x7fff001fee24 = t261;
    *(uint8_t*)0x7fff001fee23 = t262;
    *(uint8_t*)0x7fff001fee22 = t263;
    *(uint8_t*)0x7fff001fee21 = t264;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221c476: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822cfba5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822cfbb6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x182273cb0: push rbp
    *(uint8_t*)0x7fff001fee37 = t314;
    *(uint8_t*)0x7fff001fee36 = t315;
    *(uint8_t*)0x7fff001fee35 = t316;
    *(uint8_t*)0x7fff001fee34 = t317;
    *(uint8_t*)0x7fff001fee33 = t318;
    *(uint8_t*)0x7fff001fee32 = t319;
    *(uint8_t*)0x7fff001fee31 = t320;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x182273cdc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc888b105d77145dd;

    // 0x182273cef: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc888b105d77145de;

    // 0x182273cf8: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2837;

    // 0x182273d08: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3e6e64dffa244a76;

    // 0x182273d0e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2869;

    // 0x182273d21: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3e6e64dffa244a75;

    // 0x182273d9c: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v2882;

    // 0x182273df4: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3118;

    // 0x182273e39: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4139055f4e0f6243;

    // 0x182273e49: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3225;

    // 0x182273e51: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x7;
    *(uint8_t*)0x7fff001fed8e = 0x94;
    *(uint8_t*)0x7fff001fed8d = 0x8d;
    *(uint8_t*)0x7fff001fed8c = 0x37;
    *(uint8_t*)0x7fff001fed8b = 0x73;
    *(uint8_t*)0x7fff001fed8a = 0x1c;
    *(uint8_t*)0x7fff001fed89 = 0x2f;
    *(uint64_t*)0x7fff001fed88 = v3245;

    // 0x182273e5d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t335;
    *(uint8_t*)0x7fff001feda6 = t336;
    *(uint8_t*)0x7fff001feda5 = t337;
    *(uint8_t*)0x7fff001feda4 = t338;
    *(uint8_t*)0x7fff001feda3 = t339;
    *(uint8_t*)0x7fff001feda2 = t340;
    *(uint8_t*)0x7fff001feda1 = t341;
    *(uint64_t*)0x7fff001feda0 = v3258;

    // 0x182273e69: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t342;
    *(uint8_t*)0x7fff001fede6 = t343;
    *(uint8_t*)0x7fff001fede5 = t344;
    *(uint8_t*)0x7fff001fede4 = t345;
    *(uint8_t*)0x7fff001fede3 = t346;
    *(uint8_t*)0x7fff001fede2 = t347;
    *(uint8_t*)0x7fff001fede1 = t348;
    *(uint64_t*)0x7fff001fede0 = v3271;

    // 0x182273e72: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t349;
    *(uint8_t*)0x7fff001fedfe = t350;
    *(uint8_t*)0x7fff001fedfd = t351;
    *(uint8_t*)0x7fff001fedfc = t352;
    *(uint8_t*)0x7fff001fedfb = t353;
    *(uint8_t*)0x7fff001fedfa = t354;
    *(uint8_t*)0x7fff001fedf9 = t355;
    *(uint64_t*)0x7fff001fedf8 = v3284;

    // 0x182273e7b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t356;
    *(uint8_t*)0x7fff001fed26 = t357;
    *(uint8_t*)0x7fff001fed25 = t358;
    *(uint8_t*)0x7fff001fed24 = t359;
    *(uint8_t*)0x7fff001fed23 = t360;
    *(uint8_t*)0x7fff001fed22 = t361;
    *(uint8_t*)0x7fff001fed21 = t362;
    *(uint64_t*)0x7fff001fed20 = v3297;

    // 0x182273e8a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t363;
    *(uint8_t*)0x7fff001fedb6 = t364;
    *(uint8_t*)0x7fff001fedb5 = t365;
    *(uint8_t*)0x7fff001fedb4 = t366;
    *(uint8_t*)0x7fff001fedb3 = t367;
    *(uint8_t*)0x7fff001fedb2 = t368;
    *(uint8_t*)0x7fff001fedb1 = t369;
    *(uint64_t*)0x7fff001fedb0 = v3310;

    // 0x182273e96: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3323;

    // 0x182273ea5: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t370;
    *(uint8_t*)0x7fff001fed2e = t371;
    *(uint8_t*)0x7fff001fed2d = t372;
    *(uint8_t*)0x7fff001fed2c = t373;
    *(uint8_t*)0x7fff001fed2b = t374;
    *(uint8_t*)0x7fff001fed2a = t375;
    *(uint8_t*)0x7fff001fed29 = t376;
    *(uint64_t*)0x7fff001fed28 = v3336;

    // 0x182273eb4: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t377;
    *(uint8_t*)0x7fff001fee0e = t378;
    *(uint8_t*)0x7fff001fee0d = t379;
    *(uint8_t*)0x7fff001fee0c = t380;
    *(uint8_t*)0x7fff001fee0b = t381;
    *(uint8_t*)0x7fff001fee0a = t382;
    *(uint8_t*)0x7fff001fee09 = t383;
    *(uint64_t*)0x7fff001fee08 = v3349;

    // 0x182273ec0: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t384;
    *(uint8_t*)0x7fff001fecfe = t385;
    *(uint8_t*)0x7fff001fecfd = t386;
    *(uint8_t*)0x7fff001fecfc = t387;
    *(uint8_t*)0x7fff001fecfb = t388;
    *(uint8_t*)0x7fff001fecfa = t389;
    *(uint8_t*)0x7fff001fecf9 = t390;
    *(uint64_t*)0x7fff001fecf8 = v3362;

    // 0x182273ecf: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t391;
    *(uint8_t*)0x7fff001fed0e = t392;
    *(uint8_t*)0x7fff001fed0d = t393;
    *(uint8_t*)0x7fff001fed0c = t394;
    *(uint8_t*)0x7fff001fed0b = t395;
    *(uint8_t*)0x7fff001fed0a = t396;
    *(uint8_t*)0x7fff001fed09 = t397;
    *(uint64_t*)0x7fff001fed08 = v3375;

    // 0x182273ede: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3388;

    // 0x182273efd: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3409;

    // 0x182273f23: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3439;

    // 0x182273f2d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t398;
    *(uint8_t*)0x7fff001fee16 = t399;
    *(uint8_t*)0x7fff001fee15 = t400;
    *(uint8_t*)0x7fff001fee14 = t401;
    *(uint8_t*)0x7fff001fee13 = t402;
    *(uint8_t*)0x7fff001fee12 = t403;
    *(uint8_t*)0x7fff001fee11 = t404;
    *(uint64_t*)0x7fff001fee10 = v3454;

    // 0x182273f34: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t405;
    *(uint8_t*)0x7fff001fed9e = t406;
    *(uint8_t*)0x7fff001fed9d = t407;
    *(uint8_t*)0x7fff001fed9c = t408;
    *(uint8_t*)0x7fff001fed9b = t409;
    *(uint8_t*)0x7fff001fed9a = t410;
    *(uint8_t*)0x7fff001fed99 = t411;
    *(uint64_t*)0x7fff001fed98 = v3473;

    // 0x182273f5a: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x18;

    // 0x182273f6f: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x182273fbb: mov qword ptr [rax + r9], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3a;
    *(uint64_t*)0x18 = v3634;

    // 0x182273fe9: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xbd;
    *(uint64_t*)0x7fff001feda8 = v3401;

    // 0x182274027: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x91;
    *(uint8_t*)0x7fff001fed32 = 0x6a;
    *(uint8_t*)0x7fff001fed31 = 0x96;
    *(uint64_t*)0x7fff001fed30 = v3761;

    // 0x18227405a: cmp r15, rax
    *(bytes<0>*)<sym> = t412;

    // 0x18227405d: adc r9d, 0
    *(bytes<0>*)<sym> = t413;

    // 0x182274061: mov qword ptr [r11 + rbx], rcx
    *(uint8_t*)0x7 = 0x12;
    *(uint8_t*)0x6 = 0x72;
    *(uint8_t*)0x5 = 0xe;
    *(uint8_t*)0x4 = 0x65;
    *(uint8_t*)0x3 = 0x40;
    *(uint8_t*)0x2 = 0x5;
    *(uint8_t*)0x1 = 0x68;
    *(uint64_t*)0x0 = v3680;

    // 0x182274076: cmp r14, rax
    *(bytes<0>*)<sym> = 0x7a55d50ede4fb9f9;

    // 0x182274089: cmp r14, r11
    *(bytes<0>*)<sym> = 0x7a55d50ede4fb9fa;

    // 0x18227409c: mov qword ptr [r11 + r10], rdx
    *(uint8_t*)0x1821d3aa7 = 0x0;
    *(uint8_t*)0x1821d3aa6 = 0x0;
    *(uint8_t*)0x1821d3aa5 = 0x0;
    *(uint8_t*)0x1821d3aa4 = 0x0;
    *(uint8_t*)0x1821d3aa3 = 0x91;
    *(uint8_t*)0x1821d3aa2 = 0x6a;
    *(uint8_t*)0x1821d3aa1 = 0x96;
    *(uint64_t*)0x1821d3aa0 = v3761;

    // 0x182274155: mov qword ptr [r10 + r9], rbx
    *(uint8_t*)0x1821d3aaf = 0x0;
    *(uint8_t*)0x1821d3aae = 0x0;
    *(uint8_t*)0x1821d3aad = 0x0;
    *(uint8_t*)0x1821d3aac = 0x0;
    *(uint8_t*)0x1821d3aab = 0x56;
    *(uint8_t*)0x1821d3aaa = 0x92;
    *(uint8_t*)0x1821d3aa9 = 0x44;
    *(uint64_t*)0x1821d3aa8 = v4095;

    // 0x182274191: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4171;

    // 0x18227419d: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t414;
    *(uint8_t*)0x7fff001fed3e = t415;
    *(uint8_t*)0x7fff001fed3d = t416;
    *(uint8_t*)0x7fff001fed3c = t417;
    *(uint8_t*)0x7fff001fed3b = t418;
    *(uint8_t*)0x7fff001fed3a = t419;
    *(uint8_t*)0x7fff001fed39 = t420;
    *(uint64_t*)0x7fff001fed38 = v4184;

    // 0x1822741af: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t421;
    *(uint8_t*)0x7fff001fee16 = t422;
    *(uint8_t*)0x7fff001fee15 = t423;
    *(uint8_t*)0x7fff001fee14 = t424;
    *(uint8_t*)0x7fff001fee13 = t425;
    *(uint8_t*)0x7fff001fee12 = t426;
    *(uint8_t*)0x7fff001fee11 = t427;
    *(uint64_t*)0x7fff001fee10 = v4209;

    // 0x1822741cc: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4160;

    // 0x182274201: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t428;
    *(uint8_t*)0x7fff001fed4e = t429;
    *(uint8_t*)0x7fff001fed4d = t430;
    *(uint8_t*)0x7fff001fed4c = t431;
    *(uint8_t*)0x7fff001fed4b = t432;
    *(uint8_t*)0x7fff001fed4a = t433;
    *(uint8_t*)0x7fff001fed49 = t434;
    *(uint64_t*)0x7fff001fed48 = v4334;

    // 0x182274240: add r8d, ecx
    *(bytes<0>*)<sym> = t435;

    // 0x182274245: cmp rsi, rdi
    *(bytes<0>*)<sym> = t436;

    // 0x18227424b: cmp r9, rdi
    *(bytes<0>*)<sym> = t437;

    // 0x18227424e: adc ecx, r8d
    *(bytes<0>*)<sym> = t438;

    // 0x1822742b6: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t439;
    *(uint8_t*)0x7fff001fed5e = t440;
    *(uint8_t*)0x7fff001fed5d = t441;
    *(uint8_t*)0x7fff001fed5c = t442;
    *(uint8_t*)0x7fff001fed5b = t443;
    *(uint8_t*)0x7fff001fed5a = t444;
    *(uint8_t*)0x7fff001fed59 = t445;
    *(uint64_t*)0x7fff001fed58 = v4573;

    // 0x1822742ef: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xb1;
    *(uint8_t*)0x7fff001fed46 = 0xca;
    *(uint8_t*)0x7fff001fed45 = 0x6f;
    *(uint8_t*)0x7fff001fed44 = 0xbe;
    *(uint8_t*)0x7fff001fed43 = 0x11;
    *(uint8_t*)0x7fff001fed42 = 0x2;
    *(uint8_t*)0x7fff001fed41 = 0x1b;
    *(uint64_t*)0x7fff001fed40 = v4643;

    // 0x1822743a2: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4850;

    // 0x18227440f: cmp r10, rax
    *(bytes<0>*)<sym> = t446;

    // 0x18227441a: movzx eax, bl
    *(bytes<0>*)<sym> = t447;
    *(bytes<0>*)<sym> = t448;

    // 0x18227441d: and ecx, eax
    *(bytes<0>*)<sym> = t449;

    // 0x182274422: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t450;
    *(uint8_t*)0x7fff001fee1e = t451;
    *(uint8_t*)0x7fff001fee1d = t452;
    *(uint8_t*)0x7fff001fee1c = t453;
    *(uint8_t*)0x7fff001fee1b = t454;
    *(uint8_t*)0x7fff001fee1a = t455;
    *(uint8_t*)0x7fff001fee19 = t456;
    *(uint64_t*)0x7fff001fee18 = v4986;

    // 0x182274441: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x182274459: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t457;
    *(uint8_t*)0x7fff001fed6e = t458;
    *(uint8_t*)0x7fff001fed6d = t459;
    *(uint8_t*)0x7fff001fed6c = t460;
    *(uint8_t*)0x7fff001fed6b = t461;
    *(uint8_t*)0x7fff001fed6a = t462;
    *(uint8_t*)0x7fff001fed69 = t463;
    *(uint64_t*)0x7fff001fed68 = v5068;

    // 0x182274521: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0xc0;
    *(uint8_t*)0x7fff001fedce = 0xfb;
    *(uint8_t*)0x7fff001fedcd = 0xb3;
    *(uint8_t*)0x7fff001fedcc = 0xd2;
    *(uint8_t*)0x7fff001fedcb = 0x8b;
    *(uint8_t*)0x7fff001fedca = 0x30;
    *(uint8_t*)0x7fff001fedc9 = 0xe7;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x182274546: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5352;

    // 0x182274590: cmp r10, rcx
    *(bytes<0>*)<sym> = t464;

    // 0x18227459c: movzx ecx, dl
    *(bytes<0>*)<sym> = t465;
    *(bytes<0>*)<sym> = t466;

    // 0x18227459f: and esi, ecx
    *(bytes<0>*)<sym> = t467;

    // 0x1822745d3: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t468;
    *(uint8_t*)0x7fff001fed56 = t469;
    *(uint8_t*)0x7fff001fed55 = t470;
    *(uint8_t*)0x7fff001fed54 = t471;
    *(uint8_t*)0x7fff001fed53 = t472;
    *(uint8_t*)0x7fff001fed52 = t473;
    *(uint8_t*)0x7fff001fed51 = t474;
    *(uint64_t*)0x7fff001fed50 = v5522;

    // 0x1822745e3: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t475;
    *(uint8_t*)0x7fff001fed7e = t476;
    *(uint8_t*)0x7fff001fed7d = t477;
    *(uint8_t*)0x7fff001fed7c = t478;
    *(uint8_t*)0x7fff001fed7b = t479;
    *(uint8_t*)0x7fff001fed7a = t480;
    *(uint8_t*)0x7fff001fed79 = t481;
    *(uint64_t*)0x7fff001fed78 = v5365;

    // 0x1822746dd: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t482;
    *(uint8_t*)0x7fff001fee06 = t483;
    *(uint8_t*)0x7fff001fee05 = t484;
    *(uint8_t*)0x7fff001fee04 = t485;
    *(uint8_t*)0x7fff001fee03 = t486;
    *(uint8_t*)0x7fff001fee02 = t487;
    *(uint8_t*)0x7fff001fee01 = t488;
    *(uint64_t*)0x7fff001fee00 = v5469;

    // 0x182274708: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5886;

    // 0x18227473b: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t489;
    *(uint8_t*)0x7fff001fedee = t490;
    *(uint8_t*)0x7fff001feded = t491;
    *(uint8_t*)0x7fff001fedec = t492;
    *(uint8_t*)0x7fff001fedeb = t454;
    *(uint8_t*)0x7fff001fedea = t455;
    *(uint8_t*)0x7fff001fede9 = t456;
    *(uint64_t*)0x7fff001fede8 = v5957;

    // 0x182274742: and ecx, r9d
    *(bytes<0>*)<sym> = t493;

    // 0x182274745: or ecx, edx
    *(bytes<0>*)<sym> = t494;

    // 0x18227474b: and r9d, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x182274755: and r9d, 1
    *(bytes<0>*)<sym> = t496;

    // 0x1822747af: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6090;

    // 0x1822747bd: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0xa4;
    *(uint8_t*)0x7fff001fedd6 = 0x46;
    *(uint8_t*)0x7fff001fedd5 = 0x2c;
    *(uint8_t*)0x7fff001fedd4 = 0x57;
    *(uint8_t*)0x7fff001fedd3 = 0x45;
    *(uint8_t*)0x7fff001fedd2 = 0x73;
    *(uint8_t*)0x7fff001fedd1 = 0x20;
    *(uint64_t*)0x7fff001fedd0 = v6114;

    // 0x182274805: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t497;
    *(uint8_t*)0x7fff001fede6 = t498;
    *(uint8_t*)0x7fff001fede5 = t499;
    *(uint8_t*)0x7fff001fede4 = t500;
    *(uint8_t*)0x7fff001fede3 = t501;
    *(uint8_t*)0x7fff001fede2 = t502;
    *(uint8_t*)0x7fff001fede1 = t503;
    *(uint64_t*)0x7fff001fede0 = v6208;

    // 0x182274830: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0xb8;
    *(uint8_t*)0x7fff001fee2e = 0xd1;
    *(uint8_t*)0x7fff001fee2d = 0xaa;
    *(uint8_t*)0x7fff001fee2c = 0x70;
    *(uint8_t*)0x7fff001fee2b = 0x8b;
    *(uint8_t*)0x7fff001fee2a = 0xe5;
    *(uint8_t*)0x7fff001fee29 = 0xf5;
    *(uint64_t*)0x7fff001fee28 = v6249;

    // 0x182274859: mov qword ptr [rdx], rdi
    *(uint8_t*)0x7fff001fee47 = t504;
    *(uint8_t*)0x7fff001fee46 = t505;
    *(uint8_t*)0x7fff001fee45 = t506;
    *(uint8_t*)0x7fff001fee44 = t507;
    *(uint8_t*)0x7fff001fee43 = t508;
    *(uint8_t*)0x7fff001fee42 = t509;
    *(uint8_t*)0x7fff001fee41 = t510;
    *(uint64_t*)0x7fff001fee40 = v6216;

    // 0x182274871: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t511;
    *(uint8_t*)0x7fff001fee4e = t512;
    *(uint8_t*)0x7fff001fee4d = t513;
    *(uint8_t*)0x7fff001fee4c = t514;
    *(uint8_t*)0x7fff001fee4b = t515;
    *(uint8_t*)0x7fff001fee4a = t516;
    *(uint8_t*)0x7fff001fee49 = t517;
    *(uint64_t*)0x7fff001fee48 = v6343;

    // 0x182274875: mov qword ptr [rdx + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t518;
    *(uint8_t*)0x7fff001fee76 = t519;
    *(uint8_t*)0x7fff001fee75 = t520;
    *(uint8_t*)0x7fff001fee74 = t521;
    *(uint8_t*)0x7fff001fee73 = t522;
    *(uint8_t*)0x7fff001fee72 = t523;
    *(uint8_t*)0x7fff001fee71 = t524;
    *(uint64_t*)0x7fff001fee70 = v6034;

    // 0x1822748cf: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6206;

    // 0x1822748d6: mov qword ptr [rdx + 0x68], rdi
    *(uint8_t*)0x7fff001feeaf = t525;
    *(uint8_t*)0x7fff001feeae = t526;
    *(uint8_t*)0x7fff001feead = t527;
    *(uint8_t*)0x7fff001feeac = t528;
    *(uint8_t*)0x7fff001feeab = t529;
    *(uint8_t*)0x7fff001feeaa = t530;
    *(uint8_t*)0x7fff001feea9 = t531;
    *(uint64_t*)0x7fff001feea8 = v6514;

    // 0x1822748ef: mov qword ptr [rdx + 0x110], rcx
    *(uint8_t*)0x7fff001fef57 = t532;
    *(uint8_t*)0x7fff001fef56 = t533;
    *(uint8_t*)0x7fff001fef55 = t534;
    *(uint8_t*)0x7fff001fef54 = t535;
    *(uint8_t*)0x7fff001fef53 = t536;
    *(uint8_t*)0x7fff001fef52 = t537;
    *(uint8_t*)0x7fff001fef51 = t538;
    *(uint64_t*)0x7fff001fef50 = v6549;

    // 0x182274947: mov qword ptr [rdx + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = t539;
    *(uint8_t*)0x7fff001fefa6 = t540;
    *(uint8_t*)0x7fff001fefa5 = t541;
    *(uint8_t*)0x7fff001fefa4 = t542;
    *(uint8_t*)0x7fff001fefa3 = t543;
    *(uint8_t*)0x7fff001fefa2 = t544;
    *(uint8_t*)0x7fff001fefa1 = t545;
    *(uint64_t*)0x7fff001fefa0 = v6686;

    // 0x182274a3f: mov qword ptr [r8 + 0x168], rbx
    *(uint8_t*)0x7fff001fefaf = t546;
    *(uint8_t*)0x7fff001fefae = t547;
    *(uint8_t*)0x7fff001fefad = t548;
    *(uint8_t*)0x7fff001fefac = t549;
    *(uint8_t*)0x7fff001fefab = t550;
    *(uint8_t*)0x7fff001fefaa = t551;
    *(uint8_t*)0x7fff001fefa9 = t552;
    *(uint64_t*)0x7fff001fefa8 = v6961;

    // 0x182274a81: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7019;

    // 0x182274b4e: mov qword ptr [r12 + 0x188], r9
    *(uint8_t*)0x7fff001fefcf = t553;
    *(uint8_t*)0x7fff001fefce = t554;
    *(uint8_t*)0x7fff001fefcd = t555;
    *(uint8_t*)0x7fff001fefcc = t556;
    *(uint8_t*)0x7fff001fefcb = t557;
    *(uint8_t*)0x7fff001fefca = t558;
    *(uint8_t*)0x7fff001fefc9 = t559;
    *(uint64_t*)0x7fff001fefc8 = v7266;

    // 0x182274b70: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t560;
    *(uint8_t*)0x7fff001fefde = t561;
    *(uint8_t*)0x7fff001fefdd = t562;
    *(uint8_t*)0x7fff001fefdc = t563;
    *(uint8_t*)0x7fff001fefdb = t564;
    *(uint8_t*)0x7fff001fefda = t565;
    *(uint8_t*)0x7fff001fefd9 = t566;
    *(uint64_t*)0x7fff001fefd8 = v7313;

    // 0x18221c6af: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xc6;
    *(uint64_t*)0x7fff001fee38 = 0x18221c6b4;

    // 0x18221c6bc: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xc6;
    *(uint64_t*)0x7fff001feff8 = 0x18221c6c1;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t567;
    *(uint8_t*)0x7fff001feff6 = t568;
    *(uint8_t*)0x7fff001feff5 = t569;
    *(uint8_t*)0x7fff001feff4 = t570;
    *(uint8_t*)0x7fff001feff3 = t571;
    *(uint8_t*)0x7fff001feff2 = t572;
    *(uint8_t*)0x7fff001feff1 = t573;
    *(uint64_t*)0x7fff001feff0 = v7482;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t574;
    *(uint8_t*)0x7fff001fefee = t575;
    *(uint8_t*)0x7fff001fefed = t576;
    *(uint8_t*)0x7fff001fefec = t577;
    *(uint8_t*)0x7fff001fefeb = t578;
    *(uint8_t*)0x7fff001fefea = t579;
    *(uint8_t*)0x7fff001fefe9 = t580;
    *(uint64_t*)0x7fff001fefe8 = v7472;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t581;
    *(uint8_t*)0x7fff001fefe6 = t582;
    *(uint8_t*)0x7fff001fefe5 = t583;
    *(uint8_t*)0x7fff001fefe4 = t584;
    *(uint8_t*)0x7fff001fefe3 = t585;
    *(uint8_t*)0x7fff001fefe2 = t586;
    *(uint8_t*)0x7fff001fefe1 = t587;
    *(uint64_t*)0x7fff001fefe0 = v7438;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7494;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t588;
```
