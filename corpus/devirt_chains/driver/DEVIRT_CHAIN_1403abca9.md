# Devirtualized pseudocode — chain driver_1403abca9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403abca9` |
| seed | `0xb90d19177ddcde8c` |
| insns_emulated | `3253` |
| expected_insns | `735` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258f8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 737 |
| raw mem_writes | 5926 |
| stmts after lifting | 1909 |
| constant-only writes before fold | 953 |
| constant-only writes after fold  | 953 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 452 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.76 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258fa
```

## CSE common sub-expressions

```
    t1 = (v2858 - v2856)
    t2 = (v2879 - v2792)
    t3 = (v2889 - v2870)
    t4 = (v2899 + v2891)
    t5 = (v2909 + v2860)
    t6 = (v2911 + v2870)
    t7 = zext<?>(v2940)
    t8 = (v2901 * v2941)
    t9 = (v2919 + v2948)
   t10 = (v2881 - v2962)
   t11 = (v2977 + v2969)
   t12 = (v2962 + v2860)
   t13 = (v2995 + v2987)
   t14 = (v2979 * v2941)
   t15 = (v2997 + v3005)
   t16 = zext<?>(v3116)
   t17 = (v3217 * v2941)
   t18 = (v3233 + v3225)
   t19 = (v3356 * v2941)
   t20 = (v3384 + v3392)
   t21 = (v3423 * v2941)
   t22 = (v3441 + v3449)
   t23 = (v3540 - v3542)
   t24 = (v3544 - v3473)
   t25 = (v3560 + v3552)
   t26 = (v3589 * v2941)
   t27 = (v3601 + v3597)
   t28 = (v3609 - v3617)
   t29 = (v3629 + v3621)
   t30 = (v3473 + v3542)
   t31 = (v3639 + v3617)
   t32 = (v3647 + v3655)
   t33 = (v3799 * v2941)
   t34 = (v3825 + v3844)
   t35 = (v3896 * v2941)
   t36 = (v3914 + v3922)
   t37 = (v4329 ^ v4327)
   t38 = (v4331 * v4327)
   t39 = (v4342 >> 0x3c)
   t40 = (v4351 >> 0x20)
   t41 = (v4353 >> (zext<64>(extract<7:0>(v4344)) & 0x3f))
   t42 = (v4360 ^ v4338)
   t43 = (v4385 * v4327)
   t44 = (v4398 ^ v4396)
   t45 = (v4400 * v4396)
   t46 = (v4411 >> 0x3c)
   t47 = (v4420 >> 0x20)
   t48 = (v4422 >> (zext<64>(extract<7:0>(v4413)) & 0x3f))
   t49 = (v4429 ^ v4407)
   t50 = (v4436 * v4396)
   t51 = (v4392 ^ v4443)
   t52 = (v4454 ^ v4447)
   t53 = (v4465 ^ v4463)
   t54 = (v4467 * v4463)
   t55 = (v4478 >> 0x3c)
   t56 = (v4487 >> 0x20)
   t57 = (v4489 >> (zext<64>(extract<7:0>(v4480)) & 0x3f))
   t58 = (v4496 ^ v4474)
   t59 = (v4503 * v4463)
   t60 = (v4510 ^ v4443)
   t61 = (v4523 ^ v4521)
   t62 = (v4525 * v4521)
   t63 = (v4536 >> 0x3c)
   t64 = (v4545 >> 0x20)
   t65 = (v4547 >> (zext<64>(extract<7:0>(v4538)) & 0x3f))
   t66 = (v4561 ^ v4514)
   t67 = (v4563 | v4456)
   t68 = (v4554 ^ v4532)
   t69 = (v4577 * v4521)
   t70 = (v4584 ^ v4443)
   t71 = (v4595 ^ v4588)
   t72 = (v4597 | v4570)
   t73 = concat(0x0, ((v4667 == 1) ? 0x1 : 0x0))
   t74 = (v4675 ^ v4673)
   t75 = (v4677 * v4673)
   t76 = (v4688 >> 0x3c)
   t77 = (v4697 >> 0x20)
   t78 = (v4699 >> (zext<64>(extract<7:0>(v4690)) & 0x3f))
   t79 = (v4706 ^ v4684)
   t80 = (v4713 * v4673)
   t81 = (v4720 ^ v4443)
   t82 = (v4739 - v4724)
   t83 = (v4749 + v4741)
   t84 = zext<?>(v4759)
   t85 = zext<?>(v4780)
   t86 = concat(0x0, (0x1 & extract<7:0>(v4780)))
   t87 = (v4797 ^ v4795)
   t88 = (v4799 * v4795)
   t89 = (v4810 >> 0x3c)
   t90 = (v4819 >> 0x20)
   t91 = (v4821 >> (zext<64>(extract<7:0>(v4812)) & 0x3f))
   t92 = (v4751 * v4760)
   t93 = (v4835 + v4724)
   t94 = (v4828 ^ v4806)
   t95 = (v4847 * v4795)
   t96 = (v4854 ^ v4443)
   t97 = (v4865 ^ v4858)
   t98 = (v4876 ^ v4874)
   t99 = (v4878 * v4874)
  t100 = (v4889 >> 0x3c)
  t101 = (v4898 >> 0x20)
  t102 = (v4900 >> (zext<64>(extract<7:0>(v4891)) & 0x3f))
  t103 = (v4907 ^ v4885)
  t104 = (v4914 * v4874)
  t105 = (v4921 ^ v4443)
  t106 = (v4932 ^ v4925)
  t107 = (v4943 ^ v4941)
  t108 = (v4945 * v4941)
  t109 = (v4956 >> 0x3c)
  t110 = (v4965 >> 0x20)
  t111 = (v4967 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
  t112 = (v4934 | v4867)
  t113 = (v4974 ^ v4952)
  t114 = (v4988 * v4941)
  t115 = (v4995 ^ v4443)
  t116 = (v5006 ^ v4999)
  t117 = zext<?>(v5016)
  t118 = -(v5030)
  t119 = (v5040 * v5017)
  t120 = (v5032 - v5042)
  t121 = (v5065 + v5057)
  t122 = (v5008 | v4981)
  t123 = concat(0x0, ((v5104 == 1) ? 0x1 : 0x0))
  t124 = (v3073 ^ v5108)
  t125 = (v5110 * v5108)
  t126 = (v5121 >> 0x3c)
  t127 = (v5130 >> 0x20)
  t128 = (v5132 >> (zext<64>(extract<7:0>(v5123)) & 0x3f))
  t129 = (v5139 ^ v5117)
  t130 = (v5163 * v5108)
  t131 = (v5170 ^ v4443)
  t132 = (v5181 - v4839)
  t133 = (v5183 - v5042)
  t134 = (v5191 - v5088)
  t135 = (v5207 + v5199)
  t136 = zext<?>(v5219)
  t137 = concat(extract<63:8>(v5238), (extract<7:0>(v2940) & 0x1))
  t138 = (v5209 * v5220)
  t139 = (v5057 - v5088)
  t140 = (v5251 - v5247)
  t141 = (v5267 + v5259)
  t142 = (v4839 + v5277)
  t143 = (v5279 + v5042)
  t144 = (v5287 + v5088)
  t145 = (v5295 + v5247)
  t146 = (v5311 + v5303)
  t147 = zext<?>(v5322)
  t148 = (v5269 * v5323)
  t149 = (v5313 + v5325)
  t150 = (v4732 - v5454)
  t151 = (v5470 + v5462)
  t152 = (v5472 * v5480)
  t153 = (v5480 | v5497)
  t154 = (v5454 + v5482)
  t155 = (v5514 - v5506)
  t156 = (v5516 * v5497)
  t157 = (v5506 + v5524)
  t158 = (v5174 - v5539)
  t159 = (v5555 + v5547)
  t160 = (v5623 | v5630)
  t161 = (v5632 | v5639)
  t162 = (v5641 | v5499)
  t163 = (v5682 | v5499)
  t164 = (v5565 * v5639)
  t165 = (v5499 * v5727)
  t166 = (v5727 - v5735)
  t167 = (v5758 + v5750)
  t168 = (v5750 - v5768)
  t169 = (v5780 + v5772)
  t170 = (v5782 * v5639)
  t171 = (v5711 | v5323)
  t172 = (v5613 * v5803)
  t173 = (v5852 * v5803)
  t174 = (v5883 * v5648)
  t175 = (v5889 + v5885)
  t176 = (v5891 * v3060)
  t177 = (v5985 * v5803)
  t178 = (v6101 - v6103)
  t179 = (v6113 + v6105)
  t180 = (v6115 * v5803)
  t181 = (v6125 + v6133)
  t182 = (v6160 * v5803)
  t183 = -(v5539)
  t184 = (v6191 - v6199)
  t185 = (v6209 + v6201)
  t186 = (v6219 + v5482)
  t187 = (v6227 + v5524)
  t188 = (v6235 + v6199)
  t189 = (v6251 + v6243)
  t190 = (v6211 * v6261)
  t191 = (v6253 + v6263)
  t192 = (v5772 - v5790)
  t193 = (v6405 + v6397)
  t194 = (v6407 * v6261)
  t195 = (v6427 + v5735)
  t196 = (v6435 + v5768)
  t197 = (v6443 + v5790)
  t198 = (v6451 + v6415)
  t199 = (v6467 + v6459)
  t200 = (v6469 + v5342)
  t201 = (v6653 * v6651)
  t202 = (v6659 >> 0x20)
  t203 = (v6668 >> 0x3c)
  t204 = (v6661 >> (zext<64>(extract<7:0>(v6670)) & 0x3f))
  t205 = (v6677 ^ v6655)
  t206 = (v6686 * v6651)
  t207 = (v6693 ^ v6647)
  t208 = (v6649 << 0x30)
  t209 = (v6704 | v6543)
  t210 = (v6718 * v6697)
  t211 = -(v6720)
  t212 = (v6736 * v6697)
  t213 = (v6742 ^ v6647)
  t214 = (v6744 ^ v6738)
  t215 = (v6758 * v6697)
  t216 = (v6764 - v6760)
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
  t301 = extract<63:56>(v2792)
  t302 = extract<55:48>(v2792)
  t303 = extract<47:40>(v2792)
  t304 = extract<39:32>(v2792)
  t305 = extract<31:24>(v2792)
  t306 = extract<23:16>(v2792)
  t307 = extract<15:8>(v2792)
  t308 = extract<63:56>(v2927)
  t309 = extract<55:48>(v2927)
  t310 = extract<47:40>(v2927)
  t311 = extract<39:32>(v2927)
  t312 = extract<31:24>(v2927)
  t313 = extract<23:16>(v2927)
  t314 = extract<15:8>(v2927)
  t315 = (extract<31:0>(v2927) >> 0x1f)
  t316 = extract<63:56>(v3034)
  t317 = extract<55:48>(v3034)
  t318 = extract<47:40>(v3034)
  t319 = extract<39:32>(v3034)
  t320 = extract<31:24>(v3034)
  t321 = extract<23:16>(v3034)
  t322 = extract<15:8>(v3034)
  t323 = extract<63:56>(v3047)
  t324 = extract<55:48>(v3047)
  t325 = extract<47:40>(v3047)
  t326 = extract<39:32>(v3047)
  t327 = extract<31:24>(v3047)
  t328 = extract<23:16>(v3047)
  t329 = extract<15:8>(v3047)
  t330 = extract<63:56>(v3090)
  t331 = extract<55:48>(v3090)
  t332 = extract<47:40>(v3090)
  t333 = extract<39:32>(v3090)
  t334 = extract<31:24>(v3090)
  t335 = extract<23:16>(v3090)
  t336 = extract<15:8>(v3090)
  t337 = extract<31:0>(v2059)
  t338 = extract<63:56>(v3126)
  t339 = extract<55:48>(v3126)
  t340 = extract<47:40>(v3126)
  t341 = extract<39:32>(v3126)
  t342 = extract<31:24>(v3126)
  t343 = extract<23:16>(v3126)
  t344 = extract<15:8>(v3126)
  t345 = extract<63:56>(v2941)
  t346 = extract<55:48>(v2941)
  t347 = extract<47:40>(v2941)
  t348 = extract<39:32>(v2941)
  t349 = extract<31:24>(v2940)
  t350 = extract<23:16>(v2940)
  t351 = extract<15:8>(v2940)
  t352 = extract<63:56>(v3926)
  t353 = extract<55:48>(v3926)
  t354 = extract<47:40>(v3926)
  t355 = extract<39:32>(v3926)
  t356 = extract<31:24>(v3926)
  t357 = extract<23:16>(v3926)
  t358 = extract<15:8>(v3926)
  t359 = extract<63:56>(v4187)
  t360 = extract<55:48>(v4187)
  t361 = extract<47:40>(v4187)
  t362 = extract<39:32>(v4187)
  t363 = extract<31:24>(v4187)
  t364 = extract<23:16>(v4187)
  t365 = extract<15:8>(v4187)
  t366 = (extract<31:0>(v4671) & 0x1)
  t367 = extract<63:56>(v4760)
  t368 = extract<55:48>(v4760)
  t369 = extract<47:40>(v4760)
  t370 = extract<39:32>(v4760)
  t371 = extract<31:24>(v4759)
  t372 = extract<23:16>(v4759)
  t373 = extract<15:8>(v4759)
  t374 = (v3116 >> 0x1f)
  t375 = (0x1 & extract<7:0>(v4780))
  t376 = zext<?>(v5015)
  t377 = extract<63:56>(v5017)
  t378 = extract<55:48>(v5017)
  t379 = extract<47:40>(v5017)
  t380 = extract<39:32>(v5017)
  t381 = extract<31:24>(v5016)
  t382 = extract<23:16>(v5016)
  t383 = extract<15:8>(v5016)
  t384 = extract<63:56>(v5148)
  t385 = extract<55:48>(v5148)
  t386 = extract<47:40>(v5148)
  t387 = extract<39:32>(v5148)
  t388 = extract<31:24>(v5148)
  t389 = extract<23:16>(v5148)
  t390 = extract<15:8>(v5148)
  t391 = (extract<31:0>(v5106) & 0x1)
  t392 = extract<63:56>(v5220)
  t393 = extract<55:48>(v5220)
  t394 = extract<47:40>(v5220)
  t395 = extract<39:32>(v5220)
  t396 = extract<31:24>(v5219)
  t397 = extract<23:16>(v5219)
  t398 = extract<15:8>(v5219)
  t399 = (extract<7:0>(v2940) & 0x1)
  t400 = zext<?>(v5321)
  t401 = extract<63:56>(v5323)
  t402 = extract<55:48>(v5323)
  t403 = extract<47:40>(v5323)
  t404 = extract<39:32>(v5323)
  t405 = extract<31:24>(v5322)
  t406 = extract<23:16>(v5322)
  t407 = extract<15:8>(v5322)
  t408 = extract<63:56>(v5342)
  t409 = extract<55:48>(v5342)
  t410 = extract<47:40>(v5342)
  t411 = extract<39:32>(v5342)
  t412 = extract<31:24>(v5342)
  t413 = extract<23:16>(v5342)
  t414 = extract<15:8>(v5342)
  t415 = extract<63:56>(v5482)
  t416 = extract<55:48>(v5482)
  t417 = extract<47:40>(v5482)
  t418 = extract<39:32>(v5482)
  t419 = extract<31:24>(v5482)
  t420 = extract<23:16>(v5482)
  t421 = extract<15:8>(v5482)
  t422 = extract<63:56>(v5524)
  t423 = extract<55:48>(v5524)
  t424 = extract<47:40>(v5524)
  t425 = extract<39:32>(v5524)
  t426 = extract<31:24>(v5524)
  t427 = extract<23:16>(v5524)
  t428 = extract<15:8>(v5524)
  t429 = extract<63:56>(v5648)
  t430 = extract<55:48>(v5648)
  t431 = extract<47:40>(v5648)
  t432 = extract<39:32>(v5648)
  t433 = extract<31:24>(v5648)
  t434 = extract<23:16>(v5648)
  t435 = extract<15:8>(v5648)
  t436 = extract<63:56>(v5696)
  t437 = extract<55:48>(v5696)
  t438 = extract<47:40>(v5696)
  t439 = extract<39:32>(v5696)
  t440 = extract<31:24>(v5696)
  t441 = extract<23:16>(v5696)
  t442 = extract<15:8>(v5696)
  t443 = extract<63:56>(v5735)
  t444 = extract<55:48>(v5735)
  t445 = extract<47:40>(v5735)
  t446 = extract<39:32>(v5735)
  t447 = extract<31:24>(v5735)
  t448 = extract<23:16>(v5735)
  t449 = extract<15:8>(v5735)
  t450 = extract<63:56>(v5824)
  t451 = extract<55:48>(v5824)
  t452 = extract<47:40>(v5824)
  t453 = extract<39:32>(v5824)
  t454 = extract<31:24>(v5824)
  t455 = extract<23:16>(v5824)
  t456 = extract<15:8>(v5824)
  t457 = extract<63:56>(v5814)
  t458 = extract<55:48>(v5814)
  t459 = extract<47:40>(v5814)
  t460 = extract<39:32>(v5814)
  t461 = extract<31:24>(v5814)
  t462 = extract<23:16>(v5814)
  t463 = extract<15:8>(v5814)
  t464 = extract<63:56>(v5864)
  t465 = extract<55:48>(v5864)
  t466 = extract<47:40>(v5864)
  t467 = extract<39:32>(v5864)
  t468 = extract<31:24>(v5864)
  t469 = extract<23:16>(v5864)
  t470 = extract<15:8>(v5864)
  t471 = extract<63:56>(v5899)
  t472 = extract<55:48>(v5899)
  t473 = extract<47:40>(v5899)
  t474 = extract<39:32>(v5899)
  t475 = extract<31:24>(v5899)
  t476 = extract<23:16>(v5899)
  t477 = extract<15:8>(v5899)
  t478 = extract<63:56>(v5997)
  t479 = extract<55:48>(v5997)
  t480 = extract<47:40>(v5997)
  t481 = extract<39:32>(v5997)
  t482 = extract<31:24>(v5997)
  t483 = extract<23:16>(v5997)
  t484 = extract<15:8>(v5997)
  t485 = extract<63:56>(v6137)
  t486 = extract<55:48>(v6137)
  t487 = extract<47:40>(v6137)
  t488 = extract<39:32>(v6137)
  t489 = extract<31:24>(v6137)
  t490 = extract<23:16>(v6137)
  t491 = extract<15:8>(v6137)
  t492 = extract<63:56>(v6172)
  t493 = extract<55:48>(v6172)
  t494 = extract<47:40>(v6172)
  t495 = extract<39:32>(v6172)
  t496 = extract<31:24>(v6172)
  t497 = extract<23:16>(v6172)
  t498 = extract<15:8>(v6172)
  t499 = extract<63:56>(v6267)
  t500 = extract<55:48>(v6267)
  t501 = extract<47:40>(v6267)
  t502 = extract<39:32>(v6267)
  t503 = extract<31:24>(v6267)
  t504 = extract<23:16>(v6267)
  t505 = extract<15:8>(v6267)
  t506 = extract<63:56>(v6525)
  t507 = extract<55:48>(v6525)
  t508 = extract<47:40>(v6525)
  t509 = extract<39:32>(v6525)
  t510 = extract<31:24>(v6525)
  t511 = extract<23:16>(v6525)
  t512 = extract<15:8>(v6525)
  t513 = extract<63:56>(v6533)
  t514 = extract<55:48>(v6533)
  t515 = extract<47:40>(v6533)
  t516 = extract<39:32>(v6533)
  t517 = extract<31:24>(v6533)
  t518 = extract<23:16>(v6533)
  t519 = extract<15:8>(v6533)
  t520 = extract<63:56>(v6565)
  t521 = extract<55:48>(v6565)
  t522 = extract<47:40>(v6565)
  t523 = extract<39:32>(v6565)
  t524 = extract<31:24>(v6565)
  t525 = extract<23:16>(v6565)
  t526 = extract<15:8>(v6565)
  t527 = extract<63:56>(v6563)
  t528 = extract<55:48>(v6563)
  t529 = extract<47:40>(v6563)
  t530 = extract<39:32>(v6563)
  t531 = extract<31:24>(v6563)
  t532 = extract<23:16>(v6563)
  t533 = extract<15:8>(v6563)
  t534 = extract<7:0>(v6711)
  t535 = (0x2 * extract<7:0>(v6711))
  t536 = (0x3 * extract<7:0>(v6711))
  t537 = (0x4 * extract<7:0>(v6711))
  t538 = (0x5 * extract<7:0>(v6711))
  t539 = (0x6 * extract<7:0>(v6711))
  t540 = (0x7 * extract<7:0>(v6711))
  t541 = (0x8 * extract<7:0>(v6711))
  t542 = (0x9 * extract<7:0>(v6711))
  t543 = (0xa * extract<7:0>(v6711))
  t544 = (0xb * extract<7:0>(v6711))
  t545 = (0xc * extract<7:0>(v6711))
  t546 = (0xd * extract<7:0>(v6711))
  t547 = (0xe * extract<7:0>(v6711))
  t548 = (0xf * extract<7:0>(v6711))
  t549 = (0x10 * extract<7:0>(v6711))
  t550 = (0x11 * extract<7:0>(v6711))
  t551 = (0x12 * extract<7:0>(v6711))
  t552 = (0x13 * extract<7:0>(v6711))
  t553 = (0x14 * extract<7:0>(v6711))
  t554 = (0x15 * extract<7:0>(v6711))
  t555 = (0x16 * extract<7:0>(v6711))
  t556 = (0x17 * extract<7:0>(v6711))
  t557 = (0x18 * extract<7:0>(v6711))
  t558 = (0x19 * extract<7:0>(v6711))
  t559 = (0x1a * extract<7:0>(v6711))
  t560 = (0x1b * extract<7:0>(v6711))
  t561 = (0x1c * extract<7:0>(v6711))
  t562 = (0x1d * extract<7:0>(v6711))
  t563 = (0x1e * extract<7:0>(v6711))
  t564 = (0x1f * extract<7:0>(v6711))
  t565 = (0x20 * extract<7:0>(v6711))
  t566 = (0x21 * extract<7:0>(v6711))
  t567 = (0x22 * extract<7:0>(v6711))
  t568 = (0x23 * extract<7:0>(v6711))
  t569 = (0x24 * extract<7:0>(v6711))
  t570 = (0x25 * extract<7:0>(v6711))
  t571 = (0x26 * extract<7:0>(v6711))
  t572 = (0x27 * extract<7:0>(v6711))
  t573 = (0x28 * extract<7:0>(v6711))
  t574 = (0x29 * extract<7:0>(v6711))
  t575 = (0x2a * extract<7:0>(v6711))
  t576 = (0x2b * extract<7:0>(v6711))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1402183f7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14005c461: mov rbp, rsp
    rbp = v2770;

    // 0x14005c46b: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14005c477: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14005c4b3: mov rcx, rax
    rcx = v2792;

    // 0x14005c4b6: sub rcx, r11
    rcx = t1;

    // 0x14005c4cd: mov rdi, rsi
    rdi = v2877;

    // 0x14005c4d0: sub rdi, rax
    rdi = t2;

    // 0x14005c4d3: mov r8, rdi
    r8 = v2881;

    // 0x14005c4d6: sub r8, rdx
    r8 = t3;

    // 0x14005c4e3: add r9, r8
    r9 = t4;

    // 0x14005c4f0: add r8, rcx
    r8 = t5;

    // 0x14005c4f3: add r8, rdx
    r8 = t6;

    // 0x14005c4f6: mov r15, qword ptr [r12 + 0x100]
    r15 = v2055;

    // 0x14005c505: shr r15d, 0x1f
    r15 = t7;

    // 0x14005c509: imul r9, r15
    r9 = t8;

    // 0x14005c50d: add r8, r9
    r8 = t9;

    // 0x14005c51d: sub rdi, r9
    rdi = t10;

    // 0x14005c52a: add r10, rdi
    r10 = t11;

    // 0x14005c52d: add r9, rcx
    r9 = t12;

    // 0x14005c53a: add rdi, r9
    rdi = t13;

    // 0x14005c53d: imul r10, r15
    r10 = t14;

    // 0x14005c541: add rdi, r10
    rdi = t15;

    // 0x14005c544: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14005c54c: imul r8, r13
    r8 = v2952;

    // 0x14005c550: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14005c559: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14005c56e: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x14005c576: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14005c57e: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14005c58a: mov r10, qword ptr [r12 + 0xe8]
    r10 = v2051;

    // 0x14005c599: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14005c5a8: mov eax, dword ptr [r12 + 0x158]
    rax = t16;

    // 0x14005c5b3: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x14005c5c2: mov rcx, r11
    rcx = v2856;

    // 0x14005c5d0: imul rdi, r13
    rdi = v3009;

    // 0x14005c5de: mov r8, r11
    r8 = v3141;

    // 0x14005c5fa: or r11, r10
    r11 = v3171;

    // 0x14005c5fd: mov r8, rsi
    r8 = v2877;

    // 0x14005c606: imul r8, r15
    r8 = t17;

    // 0x14005c60a: add r8, r11
    r8 = t18;

    // 0x14005c611: imul r8, r13
    r8 = v3237;

    // 0x14005c615: mov r10, rdi
    r10 = v3245;

    // 0x14005c625: add r11, rdi
    r11 = v3260;

    // 0x14005c650: mov r11, qword ptr [rbp - 0x58]
    r11 = v3077;

    // 0x14005c657: mov rdi, rsi
    rdi = v3336;

    // 0x14005c66d: mov rax, rcx
    rax = v3139;

    // 0x14005c680: imul r10, r15
    r10 = t19;

    // 0x14005c684: add rdi, r10
    rdi = t20;

    // 0x14005c6b4: imul r10, r15
    r10 = t21;

    // 0x14005c6b8: add rsi, r10
    rsi = t22;

    // 0x14005c6bb: mov rcx, r13
    rcx = v2854;

    // 0x14005c6be: imul rdi, r13
    rdi = v3396;

    // 0x14005c6c2: imul rsi, r13
    rsi = v3453;

    // 0x14005c706: mov r12, rax
    r12 = v3372;

    // 0x14005c709: mov rax, qword ptr [rbp - 0x18]
    rax = v2792;

    // 0x14005c70d: sub r12, rax
    r12 = t23;

    // 0x14005c710: sub r12, r8
    r12 = t24;

    // 0x14005c71d: add r10, r12
    r10 = t25;

    // 0x14005c73d: imul r13, r15
    r13 = t26;

    // 0x14005c744: add r12, r13
    r12 = t27;

    // 0x14005c747: imul r10, r11
    r10 = v3562;

    // 0x14005c74b: sub r12, r10
    r12 = t28;

    // 0x14005c758: add rdx, r12
    rdx = t29;

    // 0x14005c75b: add r8, rax
    r8 = t30;

    // 0x14005c75e: add r8, r10
    r8 = t31;

    // 0x14005c761: imul rdx, rcx
    rdx = v3631;

    // 0x14005c765: mov r13, rcx
    r13 = v3461;

    // 0x14005c768: add r8, rdx
    r8 = t32;

    // 0x14005c7a4: mov rdx, r8
    rdx = v3699;

    // 0x14005c7bb: mov rdi, r8
    rdi = v3699;

    // 0x14005c7df: add rdx, rdi
    rdx = v3784;

    // 0x14005c7f9: imul rdx, r15
    rdx = t33;

    // 0x14005c7fd: add rax, rdx
    rax = t34;

    // 0x14005c800: mov r10, rax
    r10 = v3848;

    // 0x14005c81d: mov r9, qword ptr [rbp - 0x58]
    r9 = v3077;

    // 0x14005c844: imul rdx, r15
    rdx = t35;

    // 0x14005c848: add rcx, rdx
    rcx = t36;

    // 0x14005c859: mov r8, qword ptr [rbp - 0x70]
    r8 = v3060;

    // 0x14005c85d: mov rsi, r8
    rsi = v3947;

    // 0x14005c867: mov rcx, rsi
    rcx = v3958;

    // 0x14005c86e: mov rdx, rsi
    rdx = v3958;

    // 0x14005c885: mov rdi, r8
    rdi = v3947;

    // 0x14005c888: mov r12, r8
    r12 = v3947;

    // 0x14005c892: mov rcx, rdi
    rcx = v4007;

    // 0x14005c899: mov r8, rdi
    r8 = v4007;

    // 0x14005c8ae: mov r9, r8
    r9 = v4047;

    // 0x14005c8bb: mov rsi, r12
    rsi = v3998;

    // 0x14005c8c5: mov rcx, rsi
    rcx = v4064;

    // 0x14005c8cc: mov r8, rsi
    r8 = v4064;

    // 0x14005c8f7: mov rsi, r12
    rsi = v3998;

    // 0x14005c901: mov rcx, rsi
    rcx = v4131;

    // 0x14005c908: mov r8, rsi
    r8 = v4131;

    // 0x14005c929: imul r10, r13
    r10 = v3856;

    // 0x14005c931: mov r15, r13
    r15 = v3659;

    // 0x14005c95e: mov r8, r12
    r8 = v3998;

    // 0x14005c968: mov rcx, r8
    rcx = v4259;

    // 0x14005c96f: mov r12, r8
    r12 = v4259;

    // 0x14005c995: mov r9, rdx
    r9 = v4323;

    // 0x14005c9a2: mov rdi, rbx
    rdi = v3073;

    // 0x14005c9a5: xor rdi, rdx
    rdi = t37;

    // 0x14005c9a8: imul rdi, rdx
    rdi = t38;

    // 0x14005c9ac: mov rcx, rdi
    rcx = v4338;

    // 0x14005c9af: shr rcx, 0x3c
    rcx = t39;

    // 0x14005c9b3: mov r8, rdi
    r8 = v4338;

    // 0x14005c9b6: shr r8, 0x20
    r8 = t40;

    // 0x14005c9ba: shr r8, cl
    r8 = t41;

    // 0x14005c9c4: xor r8, rdi
    r8 = t42;

    // 0x14005c9c7: imul r8, rdx
    r8 = t43;

    // 0x14005c9d5: mov rsi, rbx
    rsi = v3073;

    // 0x14005c9d8: xor rsi, rdx
    rsi = t44;

    // 0x14005c9db: imul rsi, rdx
    rsi = t45;

    // 0x14005c9df: mov rcx, rsi
    rcx = v4407;

    // 0x14005c9e2: shr rcx, 0x3c
    rcx = t46;

    // 0x14005c9e6: mov rdi, rsi
    rdi = v4407;

    // 0x14005c9e9: shr rdi, 0x20
    rdi = t47;

    // 0x14005c9ed: shr rdi, cl
    rdi = t48;

    // 0x14005c9f0: xor rdi, rsi
    rdi = t49;

    // 0x14005c9f3: imul rdi, rdx
    rdi = t50;

    // 0x14005c9f7: xor r8, rdi
    r8 = t51;

    // 0x14005ca04: xor rdx, r8
    rdx = t52;

    // 0x14005ca11: mov r12, rbx
    r12 = v3073;

    // 0x14005ca14: xor r12, r8
    r12 = t53;

    // 0x14005ca17: imul r12, r8
    r12 = t54;

    // 0x14005ca1b: mov rcx, r12
    rcx = v4474;

    // 0x14005ca1e: shr rcx, 0x3c
    rcx = t55;

    // 0x14005ca22: mov rsi, r12
    rsi = v4474;

    // 0x14005ca25: shr rsi, 0x20
    rsi = t56;

    // 0x14005ca29: shr rsi, cl
    rsi = t57;

    // 0x14005ca2c: xor rsi, r12
    rsi = t58;

    // 0x14005ca2f: imul rsi, r8
    rsi = t59;

    // 0x14005ca33: xor rsi, rdi
    rsi = t60;

    // 0x14005ca40: mov r12, rbx
    r12 = v3073;

    // 0x14005ca43: xor r12, r8
    r12 = t61;

    // 0x14005ca46: imul r12, r8
    r12 = t62;

    // 0x14005ca4a: mov rcx, r12
    rcx = v4532;

    // 0x14005ca4d: shr rcx, 0x3c
    rcx = t63;

    // 0x14005ca51: mov r13, r12
    r13 = v4532;

    // 0x14005ca54: shr r13, 0x20
    r13 = t64;

    // 0x14005ca58: shr r13, cl
    r13 = t65;

    // 0x14005ca65: xor rcx, rsi
    rcx = t66;

    // 0x14005ca68: or rcx, rdx
    rcx = t67;

    // 0x14005ca6b: xor r13, r12
    r13 = t68;

    // 0x14005ca6e: imul r13, r8
    r13 = t69;

    // 0x14005ca72: xor r13, rdi
    r13 = t70;

    // 0x14005ca7f: xor rdx, r13
    rdx = t71;

    // 0x14005ca86: mov r10, r14
    r10 = v2805;

    // 0x14005caa4: sub rsi, rax
    rsi = v4641;

    // 0x14005caa7: imul rsi, r8
    rsi = v4643;

    // 0x14005caae: or rdx, rcx
    rdx = t72;

    // 0x14005cab1: sete r8b
    r8 = t73;

    // 0x14005cab5: mov r9, r8
    r9 = v4669;

    // 0x14005cac2: mov r12, rbx
    r12 = v3073;

    // 0x14005cac5: xor r12, rdx
    r12 = t74;

    // 0x14005cac8: imul r12, rdx
    r12 = t75;

    // 0x14005cacc: mov rcx, r12
    rcx = v4684;

    // 0x14005cacf: shr rcx, 0x3c
    rcx = t76;

    // 0x14005cad3: mov r14, r12
    r14 = v4684;

    // 0x14005cad6: shr r14, 0x20
    r14 = t77;

    // 0x14005cada: shr r14, cl
    r14 = t78;

    // 0x14005cadd: xor r14, r12
    r14 = t79;

    // 0x14005cae0: imul r14, rdx
    r14 = t80;

    // 0x14005cae4: add rsi, rax
    rsi = v4651;

    // 0x14005cae7: xor r14, rdi
    r14 = t81;

    // 0x14005caea: mov rax, r14
    rax = v4732;

    // 0x14005caed: sub rax, rsi
    rax = t82;

    // 0x14005cafa: add rdx, rax
    rdx = t83;

    // 0x14005cafd: and r9d, r11d
    r9 = t84;

    // 0x14005cb04: mov eax, dword ptr [rbp - 0x10]
    rax = t16;

    // 0x14005cb07: shr eax, 0x1f
    rax = t85;

    // 0x14005cb0a: and r11b, al
    r11 = t86;

    // 0x14005cb17: mov r12, rbx
    r12 = v3073;

    // 0x14005cb1a: xor r12, rax
    r12 = t87;

    // 0x14005cb1d: imul r12, rax
    r12 = t88;

    // 0x14005cb21: mov rcx, r12
    rcx = v4806;

    // 0x14005cb24: shr rcx, 0x3c
    rcx = t89;

    // 0x14005cb28: mov r13, r12
    r13 = v4806;

    // 0x14005cb2b: shr r13, 0x20
    r13 = t90;

    // 0x14005cb2f: shr r13, cl
    r13 = t91;

    // 0x14005cb32: imul rdx, r9
    rdx = t92;

    // 0x14005cb36: add rdx, rsi
    rdx = t93;

    // 0x14005cb39: xor r13, r12
    r13 = t94;

    // 0x14005cb3c: imul r13, rax
    r13 = t95;

    // 0x14005cb40: xor r13, rdi
    r13 = t96;

    // 0x14005cb4d: xor rax, r13
    rax = t97;

    // 0x14005cb5a: mov r12, rbx
    r12 = v3073;

    // 0x14005cb5d: xor r12, rsi
    r12 = t98;

    // 0x14005cb60: imul r12, rsi
    r12 = t99;

    // 0x14005cb64: mov rcx, r12
    rcx = v4885;

    // 0x14005cb67: shr rcx, 0x3c
    rcx = t100;

    // 0x14005cb6b: mov r13, r12
    r13 = v4885;

    // 0x14005cb6e: shr r13, 0x20
    r13 = t101;

    // 0x14005cb72: shr r13, cl
    r13 = t102;

    // 0x14005cb75: xor r13, r12
    r13 = t103;

    // 0x14005cb78: imul r13, rsi
    r13 = t104;

    // 0x14005cb7c: xor r13, rdi
    r13 = t105;

    // 0x14005cb89: xor rsi, r13
    rsi = t106;

    // 0x14005cb96: mov r9, rbx
    r9 = v3073;

    // 0x14005cb99: xor r9, r12
    r9 = t107;

    // 0x14005cb9c: imul r9, r12
    r9 = t108;

    // 0x14005cba0: mov rcx, r9
    rcx = v4952;

    // 0x14005cba3: shr rcx, 0x3c
    rcx = t109;

    // 0x14005cba7: mov r13, r9
    r13 = v4952;

    // 0x14005cbaa: shr r13, 0x20
    r13 = t110;

    // 0x14005cbae: shr r13, cl
    r13 = t111;

    // 0x14005cbb1: or rsi, rax
    rsi = t112;

    // 0x14005cbb4: xor r13, r9
    r13 = t113;

    // 0x14005cbb7: imul r13, r12
    r13 = t114;

    // 0x14005cbbb: xor r13, rdi
    r13 = t115;

    // 0x14005cbc8: xor rcx, r13
    rcx = t116;

    // 0x14005cbcb: movzx r8d, r11b
    r8 = t117;

    // 0x14005cbd3: mov rax, rdx
    rax = v4839;

    // 0x14005cbd6: neg rax
    rax = t118;

    // 0x14005cbd9: mov r11, rax
    r11 = v5032;

    // 0x14005cbdc: imul r11, r8
    r11 = t119;

    // 0x14005cbe3: mov r12, r15
    r12 = v4202;

    // 0x14005cbe9: sub rax, r11
    rax = t120;

    // 0x14005cbf6: add r13, rax
    r13 = t121;

    // 0x14005cc01: imul r13, r8
    r13 = v5067;

    // 0x14005cc08: or rcx, rsi
    rcx = t122;

    // 0x14005cc0b: sete r8b
    r8 = t123;

    // 0x14005cc19: xor rbx, r9
    rbx = t124;

    // 0x14005cc1c: imul rbx, r9
    rbx = t125;

    // 0x14005cc20: mov rcx, rbx
    rcx = v5117;

    // 0x14005cc23: shr rcx, 0x3c
    rcx = t126;

    // 0x14005cc27: mov rsi, rbx
    rsi = v5117;

    // 0x14005cc2a: shr rsi, 0x20
    rsi = t127;

    // 0x14005cc2e: shr rsi, cl
    rsi = t128;

    // 0x14005cc38: mov r10, qword ptr [rbp - 8]
    r10 = v3926;

    // 0x14005cc3c: mov r15, qword ptr [rbp - 0x38]
    r15 = v4187;

    // 0x14005cc44: xor rsi, rbx
    rsi = t129;

    // 0x14005cc47: imul rsi, r9
    rsi = t130;

    // 0x14005cc4b: xor rsi, rdi
    rsi = t131;

    // 0x14005cc4e: mov rcx, rsi
    rcx = v5174;

    // 0x14005cc51: sub rcx, rdx
    rcx = t132;

    // 0x14005cc54: sub rcx, r11
    rcx = t133;

    // 0x14005cc57: sub rcx, r13
    rcx = t134;

    // 0x14005cc64: add rdi, rcx
    rdi = t135;

    // 0x14005cc67: mov rcx, r12
    rcx = v5048;

    // 0x14005cc6a: and r8d, ecx
    r8 = t136;

    // 0x14005cc71: mov r10, qword ptr [rbp - 0x30]
    r10 = v2941;

    // 0x14005cc75: and r10b, cl
    r10 = t137;

    // 0x14005cc78: imul rdi, r8
    rdi = t138;

    // 0x14005cc7c: sub rax, r13
    rax = t139;

    // 0x14005cc7f: sub rax, rdi
    rax = t140;

    // 0x14005cc8c: add rcx, rax
    rcx = t141;

    // 0x14005cc8f: mov r9, qword ptr [rbp - 0x78]
    r9 = v3017;

    // 0x14005cc93: add rdx, r9
    rdx = t142;

    // 0x14005cc96: add rdx, r11
    rdx = t143;

    // 0x14005cc99: add rdx, r13
    rdx = t144;

    // 0x14005cc9c: add rdx, rdi
    rdx = t145;

    // 0x14005cca9: add rax, rdx
    rax = t146;

    // 0x14005ccac: movzx edx, r10b
    rdx = t147;

    // 0x14005ccb0: imul rcx, rdx
    rcx = t148;

    // 0x14005ccb4: mov r8, rdx
    r8 = v5323;

    // 0x14005ccbb: add rax, rcx
    rax = t149;

    // 0x14005ccc2: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2805;

    // 0x14005ccda: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3497;

    // 0x14005ccde: or rdx, rax
    rdx = v5369;

    // 0x14005cceb: mov rax, r9
    rax = v5277;

    // 0x14005ccf1: mov r9, qword ptr [rbp - 0x40]
    r9 = v4367;

    // 0x14005ccf9: add rax, rbx
    rax = v5403;

    // 0x14005cd0d: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4623;

    // 0x14005cd11: imul r15, rdi
    r15 = v5440;

    // 0x14005cd15: add rbx, r15
    rbx = v5450;

    // 0x14005cd18: sub r14, rbx
    r14 = t150;

    // 0x14005cd25: add r11, r14
    r11 = t151;

    // 0x14005cd28: mov r10, qword ptr [rbp - 0x28]
    r10 = v4760;

    // 0x14005cd2c: imul r11, r10
    r11 = t152;

    // 0x14005cd37: mov rax, qword ptr [rbp - 0x20]
    rax = v5017;

    // 0x14005cd3b: or r10, rax
    r10 = t153;

    // 0x14005cd3e: add rbx, r11
    rbx = t154;

    // 0x14005cd4b: sub r11, rbx
    r11 = t155;

    // 0x14005cd4e: imul r11, rax
    r11 = t156;

    // 0x14005cd56: add rbx, r11
    rbx = t157;

    // 0x14005cd59: sub rsi, rbx
    rsi = t158;

    // 0x14005cd66: add rax, rsi
    rax = t159;

    // 0x14005cd69: mov r11, rax
    r11 = v5557;

    // 0x14005cd83: mov r13, qword ptr [rbp - 0x18]
    r13 = v3671;

    // 0x14005cd8a: mov r12, qword ptr [rbp - 0x48]
    r12 = v3034;

    // 0x14005cd8e: sub r12, r13
    r12 = v5611;

    // 0x14005cd91: mov rax, rdx
    rax = v5394;

    // 0x14005cd94: or rax, r8
    rax = v5329;

    // 0x14005cd97: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5075;

    // 0x14005cd9b: or rax, rsi
    rax = t160;

    // 0x14005cd9e: mov r8, qword ptr [rbp - 0x38]
    r8 = v5220;

    // 0x14005cda2: or rax, r8
    rax = t161;

    // 0x14005cda5: or rax, r10
    rax = t162;

    // 0x14005cdb6: mov rax, r9
    rax = v5413;

    // 0x14005cdcb: mov rdx, rdi
    rdx = v5448;

    // 0x14005cdce: or rax, rdi
    rax = v5448;

    // 0x14005cdd1: or rax, r10
    rax = t163;

    // 0x14005cdd4: imul r11, r8
    r11 = t164;

    // 0x14005cddc: mov rdi, r8
    rdi = v5639;

    // 0x14005cde9: add r11, r14
    r11 = v5713;

    // 0x14005cdec: imul r11, rdx
    r11 = v5715;

    // 0x14005cdf3: imul r10, r14
    r10 = t165;

    // 0x14005cdfb: sub r14, r10
    r14 = t166;

    // 0x14005ce08: add r10, r14
    r10 = t167;

    // 0x14005ce0b: imul r10, rsi
    r10 = v5760;

    // 0x14005ce0f: sub r14, r10
    r14 = t168;

    // 0x14005ce1c: add r9, r14
    r9 = t169;

    // 0x14005ce1f: imul r9, r8
    r9 = t170;

    // 0x14005ce23: or rdi, qword ptr [rbp - 8]
    rdi = t171;

    // 0x14005ce27: mov r8, qword ptr [rbp - 0x88]
    r8 = v5369;

    // 0x14005ce2e: or r8, rdi
    r8 = v5794;

    // 0x14005ce31: imul r12, r8
    r12 = t172;

    // 0x14005ce35: add r12, r13
    r12 = v5810;

    // 0x14005ce38: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2673;

    // 0x14005ce3f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5342;

    // 0x14005ce4a: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3047;

    // 0x14005ce51: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3699;

    // 0x14005ce55: sub r12, rdx
    r12 = v5848;

    // 0x14005ce58: imul r12, r8
    r12 = t173;

    // 0x14005ce5c: add r12, rdx
    r12 = v5860;

    // 0x14005ce6d: imul r13, qword ptr [rbp - 0x50]
    r13 = t174;

    // 0x14005ce7c: add r12, r13
    r12 = t175;

    // 0x14005ce7f: imul r12, qword ptr [rbp - 0x70]
    r12 = t176;

    // 0x14005ce88: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3671;

    // 0x14005ce8c: mov r12, rdx
    r12 = v5914;

    // 0x14005cea4: mov r13, rdx
    r13 = v5914;

    // 0x14005ceb8: or r13, r12
    r13 = v5969;

    // 0x14005cebb: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3090;

    // 0x14005cec2: sub r12, r13
    r12 = v5983;

    // 0x14005cec5: imul r12, r8
    r12 = t177;

    // 0x14005cec9: add r12, r13
    r12 = v5993;

    // 0x14005ced3: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3103;

    // 0x14005ceda: mov r13, qword ptr [rbp - 0x80]
    r13 = v3699;

    // 0x14005cede: sub r12, r13
    r12 = v6016;

    // 0x14005cee5: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3141;

    // 0x14005ceec: sub r12, r13
    r12 = v6032;

    // 0x14005ceef: sub r12, rax
    r12 = v6034;

    // 0x14005cef7: add r12, rax
    r12 = v6028;

    // 0x14005cefa: add r13, r12
    r13 = v6054;

    // 0x14005cf04: add r12, r13
    r12 = v6062;

    // 0x14005cf0e: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2927;

    // 0x14005cf15: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5569;

    // 0x14005cf19: sub rdx, rdi
    rdx = t178;

    // 0x14005cf26: add rax, rdx
    rax = t179;

    // 0x14005cf36: imul rax, r8
    rax = t180;

    // 0x14005cf3a: add rdx, rax
    rdx = t181;

    // 0x14005cf44: mov rax, qword ptr [rbp - 0xe0]
    rax = v3126;

    // 0x14005cf4b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3684;

    // 0x14005cf52: sub rax, rdx
    rax = v6156;

    // 0x14005cf55: imul rax, r8
    rax = t182;

    // 0x14005cf59: add rax, rdx
    rax = v6168;

    // 0x14005cf63: neg rbx
    rbx = t183;

    // 0x14005cf66: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5696;

    // 0x14005cf6a: sub rbx, rdx
    rbx = t184;

    // 0x14005cf77: add rax, rbx
    rax = t185;

    // 0x14005cf7e: add r15, qword ptr [rbp - 0xa0]
    r15 = t186;

    // 0x14005cf85: add r15, qword ptr [rbp - 0x28]
    r15 = t187;

    // 0x14005cf89: add r15, rdx
    r15 = t188;

    // 0x14005cf96: add rdx, r15
    rdx = t189;

    // 0x14005cf99: mov r8, qword ptr [rbp - 8]
    r8 = v5323;

    // 0x14005cf9d: imul rax, r8
    rax = t190;

    // 0x14005cfa1: add rdx, rax
    rdx = t191;

    // 0x14005cfb5: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4623;

    // 0x14005cfb9: imul rax, rdi
    rax = v6286;

    // 0x14005cfdb: imul rax, rdi
    rax = v6315;

    // 0x14005cffd: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4204;

    // 0x14005d007: imul rax, rdi
    rax = v6346;

    // 0x14005d00f: mov rdi, rdx
    rdi = v6358;

    // 0x14005d029: sub r14, r9
    r14 = t192;

    // 0x14005d036: add rax, r14
    rax = t193;

    // 0x14005d039: imul rax, r8
    rax = t194;

    // 0x14005d03d: add rcx, qword ptr [rbp - 0x58]
    rcx = v3077;

    // 0x14005d044: add rcx, qword ptr [rbp - 0x48]
    rcx = t195;

    // 0x14005d048: add rcx, r10
    rcx = t196;

    // 0x14005d04b: add rcx, r9
    rcx = t197;

    // 0x14005d04e: add rcx, rax
    rcx = t198;

    // 0x14005d05b: add rax, rcx
    rax = t199;

    // 0x14005d05e: add rax, qword ptr [rbp - 0x10]
    rax = t200;

    // 0x14005d062: mov r12, rsi
    r12 = v5822;

    // 0x14005d06c: pop rbp
    rbp = v2057;

    // 0x1404665bf: mov rsp, r12
    rsp = v6485;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5814;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5864;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5899;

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
    r9 = v5997;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6082;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6137;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6172;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v6519;

    // 0x14014ff7b: mov rax, rcx
    rax = v6513;

    // 0x14014ff88: mov r10, rsi
    r10 = v6647;

    // 0x14014ff8b: imul r10, r8
    r10 = t201;

    // 0x14014ff8f: mov rbx, r10
    rbx = v6655;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t202;

    // 0x14014ff96: mov rcx, r10
    rcx = v6655;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t203;

    // 0x14014ff9d: shr rbx, cl
    rbx = t204;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6569;

    // 0x14014ffa3: xor rbx, r10
    rbx = t205;

    // 0x14014ffa6: imul rbx, r8
    rbx = t206;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t207;

    // 0x14014ffad: shl rax, 0x30
    rax = t208;

    // 0x14014ffb1: or rax, r9
    rax = t209;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t210;

    // 0x14014ffc9: neg rcx
    rcx = t211;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t212;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t213;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t214;

    // 0x14014fff8: imul rdx, rbx
    rdx = t215;

    // 0x140150003: sub r9, rdx
    r9 = t216;

    // 0x140150006: mov rdx, rax
    rdx = v6711;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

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

    // 0x1403abcc0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140218408: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140218419: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14005c460: push rbp
    *(uint8_t*)0x7fff001fee37 = t273;
    *(uint8_t*)0x7fff001fee36 = t274;
    *(uint8_t*)0x7fff001fee35 = t275;
    *(uint8_t*)0x7fff001fee34 = t276;
    *(uint8_t*)0x7fff001fee33 = t277;
    *(uint8_t*)0x7fff001fee32 = t278;
    *(uint8_t*)0x7fff001fee31 = t279;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14005c473: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t301;
    *(uint8_t*)0x7fff001fee1e = t302;
    *(uint8_t*)0x7fff001fee1d = t303;
    *(uint8_t*)0x7fff001fee1c = t304;
    *(uint8_t*)0x7fff001fee1b = t305;
    *(uint8_t*)0x7fff001fee1a = t306;
    *(uint8_t*)0x7fff001fee19 = t307;
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x14005c48b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1391fefbd76db4d9;

    // 0x14005c491: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v2824;

    // 0x14005c4a5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1391fefbd76db4da;

    // 0x14005c4fe: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t308;
    *(uint8_t*)0x7fff001fed4e = t309;
    *(uint8_t*)0x7fff001fed4d = t310;
    *(uint8_t*)0x7fff001fed4c = t311;
    *(uint8_t*)0x7fff001fed4b = t312;
    *(uint8_t*)0x7fff001fed4a = t313;
    *(uint8_t*)0x7fff001fed49 = t314;
    *(uint64_t*)0x7fff001fed48 = v2927;

    // 0x14005c505: shr r15d, 0x1f
    *(bytes<0>*)<sym> = t315;

    // 0x14005c548: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x6a;
    *(uint8_t*)0x7fff001fedbe = 0x8d;
    *(uint8_t*)0x7fff001fedbd = 0x44;
    *(uint8_t*)0x7fff001fedbc = 0x1a;
    *(uint8_t*)0x7fff001fedbb = 0xe0;
    *(uint8_t*)0x7fff001fedba = 0xf9;
    *(uint8_t*)0x7fff001fedb9 = 0x7b;
    *(uint64_t*)0x7fff001fedb8 = v3017;

    // 0x14005c555: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t316;
    *(uint8_t*)0x7fff001fedee = t317;
    *(uint8_t*)0x7fff001feded = t318;
    *(uint8_t*)0x7fff001fedec = t319;
    *(uint8_t*)0x7fff001fedeb = t320;
    *(uint8_t*)0x7fff001fedea = t321;
    *(uint8_t*)0x7fff001fede9 = t322;
    *(uint64_t*)0x7fff001fede8 = v3034;

    // 0x14005c55e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t323;
    *(uint8_t*)0x7fff001fed76 = t324;
    *(uint8_t*)0x7fff001fed75 = t325;
    *(uint8_t*)0x7fff001fed74 = t326;
    *(uint8_t*)0x7fff001fed73 = t327;
    *(uint8_t*)0x7fff001fed72 = t328;
    *(uint8_t*)0x7fff001fed71 = t329;
    *(uint64_t*)0x7fff001fed70 = v3047;

    // 0x14005c56a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v3060;

    // 0x14005c586: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v3077;

    // 0x14005c592: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t330;
    *(uint8_t*)0x7fff001fed66 = t331;
    *(uint8_t*)0x7fff001fed65 = t332;
    *(uint8_t*)0x7fff001fed64 = t333;
    *(uint8_t*)0x7fff001fed63 = t334;
    *(uint8_t*)0x7fff001fed62 = t335;
    *(uint8_t*)0x7fff001fed61 = t336;
    *(uint64_t*)0x7fff001fed60 = v3090;

    // 0x14005c5a1: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3103;

    // 0x14005c5a8: mov eax, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t337;

    // 0x14005c5b0: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t291;
    *(uint8_t*)0x7fff001fee22 = t292;
    *(uint8_t*)0x7fff001fee21 = t293;
    *(uint32_t*)0x7fff001fee20 = v3116;

    // 0x14005c5bb: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t338;
    *(uint8_t*)0x7fff001fed56 = t339;
    *(uint8_t*)0x7fff001fed55 = t340;
    *(uint8_t*)0x7fff001fed54 = t341;
    *(uint8_t*)0x7fff001fed53 = t342;
    *(uint8_t*)0x7fff001fed52 = t343;
    *(uint8_t*)0x7fff001fed51 = t344;
    *(uint64_t*)0x7fff001fed50 = v3126;

    // 0x14005c5c9: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3141;

    // 0x14005c5ef: cmp r10, r8
    *(bytes<0>*)<sym> = v3171;

    // 0x14005c62f: cmp r11, r10
    *(bytes<0>*)<sym> = v3270;

    // 0x14005c63f: mov qword ptr [r8 + rcx], rdi
    *(uint8_t*)0x17 = 0xb1;
    *(uint8_t*)0x16 = 0xcc;
    *(uint8_t*)0x15 = 0x3b;
    *(uint8_t*)0x14 = 0xcc;
    *(uint8_t*)0x13 = 0x58;
    *(uint8_t*)0x12 = 0xc4;
    *(uint8_t*)0x11 = 0x12;
    *(uint64_t*)0x10 = v3307;

    // 0x14005c6e0: cmp r14, r10
    *(bytes<0>*)<sym> = 0x4bfb386bd22b5337;

    // 0x14005c6e7: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3497;

    // 0x14005c6f8: cmp r14, r10
    *(bytes<0>*)<sym> = 0x4bfb386bd22b5338;

    // 0x14005c6ff: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x14005c776: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3671;

    // 0x14005c77e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3684;

    // 0x14005c793: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3699;

    // 0x14005c7c2: cmp rsi, rdx
    *(bytes<0>*)<sym> = v3734;

    // 0x14005c7f5: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t345;
    *(uint8_t*)0x7fff001fee06 = t346;
    *(uint8_t*)0x7fff001fee05 = t347;
    *(uint8_t*)0x7fff001fee04 = t348;
    *(uint8_t*)0x7fff001fee03 = t349;
    *(uint8_t*)0x7fff001fee02 = t350;
    *(uint8_t*)0x7fff001fee01 = t351;
    *(uint64_t*)0x7fff001fee00 = v2941;

    // 0x14005c84b: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t352;
    *(uint8_t*)0x7fff001fee2e = t353;
    *(uint8_t*)0x7fff001fee2d = t354;
    *(uint8_t*)0x7fff001fee2c = t355;
    *(uint8_t*)0x7fff001fee2b = t356;
    *(uint8_t*)0x7fff001fee2a = t357;
    *(uint8_t*)0x7fff001fee29 = t358;
    *(uint64_t*)0x7fff001fee28 = v3926;

    // 0x14005c92d: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t359;
    *(uint8_t*)0x7fff001fedfe = t360;
    *(uint8_t*)0x7fff001fedfd = t361;
    *(uint8_t*)0x7fff001fedfc = t362;
    *(uint8_t*)0x7fff001fedfb = t363;
    *(uint8_t*)0x7fff001fedfa = t364;
    *(uint8_t*)0x7fff001fedf9 = t365;
    *(uint64_t*)0x7fff001fedf8 = v4187;

    // 0x14005c937: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x2f;
    *(uint8_t*)0x7fff001fed8e = 0xff;
    *(uint8_t*)0x7fff001fed8d = 0x26;
    *(uint8_t*)0x7fff001fed8c = 0x5;
    *(uint8_t*)0x7fff001fed8b = 0x2a;
    *(uint8_t*)0x7fff001fed8a = 0xa;
    *(uint8_t*)0x7fff001fed89 = 0xf3;
    *(uint64_t*)0x7fff001fed88 = v4204;

    // 0x14005c98f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x342969bab86fe226;

    // 0x14005c9c0: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4367;

    // 0x14005ca89: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0xc1;
    *(uint8_t*)0x7fff001fed9e = 0xa;
    *(uint8_t*)0x7fff001fed9d = 0x59;
    *(uint8_t*)0x7fff001fed9c = 0x78;
    *(uint8_t*)0x7fff001fed9b = 0xb8;
    *(uint8_t*)0x7fff001fed9a = 0xac;
    *(uint8_t*)0x7fff001fed99 = 0x34;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x14005ca96: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4623;

    // 0x14005cafd: and r9d, r11d
    *(bytes<0>*)<sym> = t366;

    // 0x14005cb00: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t367;
    *(uint8_t*)0x7fff001fee0e = t368;
    *(uint8_t*)0x7fff001fee0d = t369;
    *(uint8_t*)0x7fff001fee0c = t370;
    *(uint8_t*)0x7fff001fee0b = t371;
    *(uint8_t*)0x7fff001fee0a = t372;
    *(uint8_t*)0x7fff001fee09 = t373;
    *(uint64_t*)0x7fff001fee08 = v4760;

    // 0x14005cb07: shr eax, 0x1f
    *(bytes<0>*)<sym> = t374;

    // 0x14005cbcb: movzx r8d, r11b
    *(bytes<0>*)<sym> = t375;
    *(bytes<0>*)<sym> = t376;

    // 0x14005cbcf: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t377;
    *(uint8_t*)0x7fff001fee16 = t378;
    *(uint8_t*)0x7fff001fee15 = t379;
    *(uint8_t*)0x7fff001fee14 = t380;
    *(uint8_t*)0x7fff001fee13 = t381;
    *(uint8_t*)0x7fff001fee12 = t382;
    *(uint8_t*)0x7fff001fee11 = t383;
    *(uint64_t*)0x7fff001fee10 = v5017;

    // 0x14005cbfd: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5075;

    // 0x14005cc40: mov qword ptr [r15 + rcx], r10
    *(uint8_t*)0x7fff001ff00f = t384;
    *(uint8_t*)0x7fff001ff00e = t385;
    *(uint8_t*)0x7fff001ff00d = t386;
    *(uint8_t*)0x7fff001ff00c = t387;
    *(uint8_t*)0x7fff001ff00b = t388;
    *(uint8_t*)0x7fff001ff00a = t389;
    *(uint8_t*)0x7fff001ff009 = t390;
    *(uint64_t*)0x7fff001ff008 = v5148;

    // 0x14005cc6a: and r8d, ecx
    *(bytes<0>*)<sym> = t391;

    // 0x14005cc6d: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t392;
    *(uint8_t*)0x7fff001fedfe = t393;
    *(uint8_t*)0x7fff001fedfd = t394;
    *(uint8_t*)0x7fff001fedfc = t395;
    *(uint8_t*)0x7fff001fedfb = t396;
    *(uint8_t*)0x7fff001fedfa = t397;
    *(uint8_t*)0x7fff001fedf9 = t398;
    *(uint64_t*)0x7fff001fedf8 = v5220;

    // 0x14005ccac: movzx edx, r10b
    *(bytes<0>*)<sym> = t399;
    *(bytes<0>*)<sym> = t400;

    // 0x14005ccb7: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t401;
    *(uint8_t*)0x7fff001fee2e = t402;
    *(uint8_t*)0x7fff001fee2d = t403;
    *(uint8_t*)0x7fff001fee2c = t404;
    *(uint8_t*)0x7fff001fee2b = t405;
    *(uint8_t*)0x7fff001fee2a = t406;
    *(uint8_t*)0x7fff001fee29 = t407;
    *(uint64_t*)0x7fff001fee28 = v5323;

    // 0x14005ccbe: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t408;
    *(uint8_t*)0x7fff001fee26 = t409;
    *(uint8_t*)0x7fff001fee25 = t410;
    *(uint8_t*)0x7fff001fee24 = t411;
    *(uint8_t*)0x7fff001fee23 = t412;
    *(uint8_t*)0x7fff001fee22 = t413;
    *(uint8_t*)0x7fff001fee21 = t414;
    *(uint64_t*)0x7fff001fee20 = v5342;

    // 0x14005ccd3: or qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5369;

    // 0x14005ccfc: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x6a;
    *(uint8_t*)0x7fff001fee06 = 0x8d;
    *(uint8_t*)0x7fff001fee05 = 0x44;
    *(uint8_t*)0x7fff001fee04 = 0x1a;
    *(uint8_t*)0x7fff001fee03 = 0xe0;
    *(uint8_t*)0x7fff001fee02 = 0xf9;
    *(uint8_t*)0x7fff001fee01 = 0x7b;
    *(uint64_t*)0x7fff001fee00 = v5419;

    // 0x14005cd30: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t415;
    *(uint8_t*)0x7fff001fed96 = t416;
    *(uint8_t*)0x7fff001fed95 = t417;
    *(uint8_t*)0x7fff001fed94 = t418;
    *(uint8_t*)0x7fff001fed93 = t419;
    *(uint8_t*)0x7fff001fed92 = t420;
    *(uint8_t*)0x7fff001fed91 = t421;
    *(uint64_t*)0x7fff001fed90 = v5482;

    // 0x14005cd52: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t422;
    *(uint8_t*)0x7fff001fee0e = t423;
    *(uint8_t*)0x7fff001fee0d = t424;
    *(uint8_t*)0x7fff001fee0c = t425;
    *(uint8_t*)0x7fff001fee0b = t426;
    *(uint8_t*)0x7fff001fee0a = t427;
    *(uint8_t*)0x7fff001fee09 = t428;
    *(uint64_t*)0x7fff001fee08 = v5524;

    // 0x14005cd79: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x27;
    *(uint8_t*)0x7fff001fee16 = 0x93;
    *(uint8_t*)0x7fff001fee15 = 0x26;
    *(uint8_t*)0x7fff001fee14 = 0xc7;
    *(uint8_t*)0x7fff001fee13 = 0x34;
    *(uint8_t*)0x7fff001fee12 = 0xa2;
    *(uint8_t*)0x7fff001fee11 = 0x90;
    *(uint64_t*)0x7fff001fee10 = v5569;

    // 0x14005cda8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t429;
    *(uint8_t*)0x7fff001fede6 = t430;
    *(uint8_t*)0x7fff001fede5 = t431;
    *(uint8_t*)0x7fff001fede4 = t432;
    *(uint8_t*)0x7fff001fede3 = t433;
    *(uint8_t*)0x7fff001fede2 = t434;
    *(uint8_t*)0x7fff001fede1 = t435;
    *(uint64_t*)0x7fff001fede0 = v5648;

    // 0x14005cdd8: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t436;
    *(uint8_t*)0x7fff001fedf6 = t437;
    *(uint8_t*)0x7fff001fedf5 = t438;
    *(uint8_t*)0x7fff001fedf4 = t439;
    *(uint8_t*)0x7fff001fedf3 = t440;
    *(uint8_t*)0x7fff001fedf2 = t441;
    *(uint8_t*)0x7fff001fedf1 = t442;
    *(uint64_t*)0x7fff001fedf0 = v5696;

    // 0x14005cdf7: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t443;
    *(uint8_t*)0x7fff001fedee = t444;
    *(uint8_t*)0x7fff001feded = t445;
    *(uint8_t*)0x7fff001fedec = t446;
    *(uint8_t*)0x7fff001fedeb = t447;
    *(uint8_t*)0x7fff001fedea = t448;
    *(uint8_t*)0x7fff001fede9 = t449;
    *(uint64_t*)0x7fff001fede8 = v5735;

    // 0x14005ce43: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001fee47 = t450;
    *(uint8_t*)0x7fff001fee46 = t451;
    *(uint8_t*)0x7fff001fee45 = t452;
    *(uint8_t*)0x7fff001fee44 = t453;
    *(uint8_t*)0x7fff001fee43 = t454;
    *(uint8_t*)0x7fff001fee42 = t455;
    *(uint8_t*)0x7fff001fee41 = t456;
    *(uint64_t*)0x7fff001fee40 = v5824;

    // 0x14005ce46: mov qword ptr [rsi + 8], r12
    *(uint8_t*)0x7fff001fee4f = t457;
    *(uint8_t*)0x7fff001fee4e = t458;
    *(uint8_t*)0x7fff001fee4d = t459;
    *(uint8_t*)0x7fff001fee4c = t460;
    *(uint8_t*)0x7fff001fee4b = t461;
    *(uint8_t*)0x7fff001fee4a = t462;
    *(uint8_t*)0x7fff001fee49 = t463;
    *(uint64_t*)0x7fff001fee48 = v5814;

    // 0x14005ce5f: mov qword ptr [rsi + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t464;
    *(uint8_t*)0x7fff001fee76 = t465;
    *(uint8_t*)0x7fff001fee75 = t466;
    *(uint8_t*)0x7fff001fee74 = t467;
    *(uint8_t*)0x7fff001fee73 = t468;
    *(uint8_t*)0x7fff001fee72 = t469;
    *(uint8_t*)0x7fff001fee71 = t470;
    *(uint64_t*)0x7fff001fee70 = v5864;

    // 0x14005ce84: mov qword ptr [rsi + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = t471;
    *(uint8_t*)0x7fff001fee8e = t472;
    *(uint8_t*)0x7fff001fee8d = t473;
    *(uint8_t*)0x7fff001fee8c = t474;
    *(uint8_t*)0x7fff001fee8b = t475;
    *(uint8_t*)0x7fff001fee8a = t476;
    *(uint8_t*)0x7fff001fee89 = t477;
    *(uint64_t*)0x7fff001fee88 = v5899;

    // 0x14005cecc: mov qword ptr [rsi + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t478;
    *(uint8_t*)0x7fff001fef2e = t479;
    *(uint8_t*)0x7fff001fef2d = t480;
    *(uint8_t*)0x7fff001fef2c = t481;
    *(uint8_t*)0x7fff001fef2b = t482;
    *(uint8_t*)0x7fff001fef2a = t483;
    *(uint8_t*)0x7fff001fef29 = t484;
    *(uint64_t*)0x7fff001fef28 = v5997;

    // 0x14005cf07: mov qword ptr [rsi + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6082;

    // 0x14005cf3d: mov qword ptr [rsi + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t485;
    *(uint8_t*)0x7fff001fef46 = t486;
    *(uint8_t*)0x7fff001fef45 = t487;
    *(uint8_t*)0x7fff001fef44 = t488;
    *(uint8_t*)0x7fff001fef43 = t489;
    *(uint8_t*)0x7fff001fef42 = t490;
    *(uint8_t*)0x7fff001fef41 = t491;
    *(uint64_t*)0x7fff001fef40 = v6137;

    // 0x14005cf5c: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t492;
    *(uint8_t*)0x7fff001fefb6 = t493;
    *(uint8_t*)0x7fff001fefb5 = t494;
    *(uint8_t*)0x7fff001fefb4 = t495;
    *(uint8_t*)0x7fff001fefb3 = t496;
    *(uint8_t*)0x7fff001fefb2 = t497;
    *(uint8_t*)0x7fff001fefb1 = t498;
    *(uint64_t*)0x7fff001fefb0 = v6172;

    // 0x14005cfa4: mov qword ptr [rsi + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t499;
    *(uint8_t*)0x7fff001fefde = t500;
    *(uint8_t*)0x7fff001fefdd = t501;
    *(uint8_t*)0x7fff001fefdc = t502;
    *(uint8_t*)0x7fff001fefdb = t503;
    *(uint8_t*)0x7fff001fefda = t504;
    *(uint8_t*)0x7fff001fefd9 = t505;
    *(uint64_t*)0x7fff001fefd8 = v6267;

    // 0x14005cfca: mov qword ptr [rsi + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v6296;

    // 0x14005cfec: mov qword ptr [rsi + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v6323;

    // 0x14005d022: mov qword ptr [rsi + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v6378;

    // 0x1404665c2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x65;
    *(uint64_t*)0x7fff001fee38 = 0x1404665c7;

    // 0x1404665cf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x65;
    *(uint64_t*)0x7fff001feff8 = 0x1404665d3;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t506;
    *(uint8_t*)0x7fff001feff6 = t507;
    *(uint8_t*)0x7fff001feff5 = t508;
    *(uint8_t*)0x7fff001feff4 = t509;
    *(uint8_t*)0x7fff001feff3 = t510;
    *(uint8_t*)0x7fff001feff2 = t511;
    *(uint8_t*)0x7fff001feff1 = t512;
    *(uint64_t*)0x7fff001feff0 = v6525;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t513;
    *(uint8_t*)0x7fff001fefee = t514;
    *(uint8_t*)0x7fff001fefed = t515;
    *(uint8_t*)0x7fff001fefec = t516;
    *(uint8_t*)0x7fff001fefeb = t517;
    *(uint8_t*)0x7fff001fefea = t518;
    *(uint8_t*)0x7fff001fefe9 = t519;
    *(uint64_t*)0x7fff001fefe8 = v6533;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t520;
    *(uint8_t*)0x7fff001fefe6 = t521;
    *(uint8_t*)0x7fff001fefe5 = t522;
    *(uint8_t*)0x7fff001fefe4 = t523;
    *(uint8_t*)0x7fff001fefe3 = t524;
    *(uint8_t*)0x7fff001fefe2 = t525;
    *(uint8_t*)0x7fff001fefe1 = t526;
    *(uint64_t*)0x7fff001fefe0 = v6565;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t527;
    *(uint8_t*)0x7fff001fefde = t528;
    *(uint8_t*)0x7fff001fefdd = t529;
    *(uint8_t*)0x7fff001fefdc = t530;
    *(uint8_t*)0x7fff001fefdb = t531;
    *(uint8_t*)0x7fff001fefda = t532;
    *(uint8_t*)0x7fff001fefd9 = t533;
    *(uint64_t*)0x7fff001fefd8 = v6563;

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
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;
```
