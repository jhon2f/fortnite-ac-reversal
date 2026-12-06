# Devirtualized pseudocode — chain driver_1403956be

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403956be` |
| seed | `0x76c7ffed928defb9` |
| insns_emulated | `3255` |
| expected_insns | `793` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12c0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 764 |
| raw mem_writes | 5752 |
| stmts after lifting | 1800 |
| constant-only writes before fold | 922 |
| constant-only writes after fold  | 922 |
| byte-stores coalesced | 88 |
| stmts killed by DCE | 440 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x12c2
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3315)
    t2 = (v3345 >> 0x18)
    t3 = zext<?>(v3381)
    t4 = zext<?>(v3389)
    t5 = (v3397 >> 0x19)
    t6 = zext<?>(v3424)
    t7 = concat(0x0, (((~(v3442) & ~(v3446)) == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v3467)
    t9 = zext<?>(v3480)
   t10 = zext<?>(v3504)
   t11 = (v3496 << 0x19)
   t12 = (v3390 | v3512)
   t13 = (v3313 >> 0x31)
   t14 = (v3549 >> 0x32)
   t15 = concat(0x0, (((~(v3588) & ~(v3592)) == 1) ? 0x1 : 0x0))
   t16 = zext<?>(v3596)
   t17 = concat(0x0, ((v3617 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3621)
   t19 = zext<?>(v3629)
   t20 = zext<?>(v3708)
   t21 = zext<?>(v3741)
   t22 = (v3750 << 0x32)
   t23 = (v3765 & v3519)
   t24 = (v3767 | v3758)
   t25 = (v3801 - v3774)
   t26 = (v3817 + v3809)
   t27 = (v3864 & v3838)
   t28 = (v3851 >> 0x1f)
   t29 = (v3873 & v3838)
   t30 = (v4095 >> 0x3e)
   t31 = (v4275 - v4293)
   t32 = (v4340 ^ v4338)
   t33 = (v4342 * v4338)
   t34 = (v4353 >> 0x3c)
   t35 = (v4362 >> 0x20)
   t36 = (v4364 >> (zext<64>(extract<7:0>(v4355)) & 0x3f))
   t37 = (v4371 ^ v4349)
   t38 = (v4390 * v4338)
   t39 = (v4403 ^ v4401)
   t40 = (v4405 * v4401)
   t41 = (v4416 >> 0x3c)
   t42 = (v4425 >> 0x20)
   t43 = (v4427 >> (zext<64>(extract<7:0>(v4418)) & 0x3f))
   t44 = (v4434 ^ v4412)
   t45 = (v4441 * v4401)
   t46 = (v4397 ^ v4448)
   t47 = (v4461 ^ v4459)
   t48 = (v4463 * v4459)
   t49 = (v4474 >> 0x3c)
   t50 = (v4483 >> 0x20)
   t51 = (v4485 >> (zext<64>(extract<7:0>(v4476)) & 0x3f))
   t52 = (v4499 + v4452)
   t53 = (v4492 ^ v4470)
   t54 = (v4509 * v4459)
   t55 = (v4516 ^ v4448)
   t56 = (v4529 ^ v4527)
   t57 = (v4531 * v4527)
   t58 = (v4542 >> 0x3c)
   t59 = (v4551 >> 0x20)
   t60 = (v4553 >> (zext<64>(extract<7:0>(v4544)) & 0x3f))
   t61 = (v4567 ^ v4520)
   t62 = (v4560 ^ v4538)
   t63 = (v4576 * v4527)
   t64 = (v4583 ^ v4448)
   t65 = (v4594 ^ v4587)
   t66 = (v4596 | v4569)
   t67 = concat(0x0, ((v4679 == 1) ? 0x1 : 0x0))
   t68 = (v4336 ^ v4683)
   t69 = (v4685 * v4683)
   t70 = (v4696 >> 0x3c)
   t71 = (v4705 >> 0x20)
   t72 = (v4707 >> (zext<64>(extract<7:0>(v4698)) & 0x3f))
   t73 = (v4714 ^ v4692)
   t74 = (v4721 * v4683)
   t75 = (v4728 ^ v4448)
   t76 = concat(0x0, ((v4754 == 1) ? 0x1 : 0x0))
   t77 = (v4764 ^ v4762)
   t78 = (v4768 * v4762)
   t79 = (v4779 >> 0x3c)
   t80 = (v4788 >> 0x20)
   t81 = (v4790 >> (zext<64>(extract<7:0>(v4781)) & 0x3f))
   t82 = zext<?>(v4851)
   t83 = (v4797 ^ v4775)
   t84 = (v4870 * v4762)
   t85 = (v4883 ^ v4881)
   t86 = (v4885 * v4881)
   t87 = (v4896 >> 0x3c)
   t88 = (v4905 >> 0x20)
   t89 = (v4907 >> (zext<64>(extract<7:0>(v4898)) & 0x3f))
   t90 = (v4914 ^ v4892)
   t91 = (v4921 * v4881)
   t92 = (v4877 ^ v4928)
   t93 = (v4941 ^ v4939)
   t94 = (v4945 * v4939)
   t95 = (v4956 >> 0x3c)
   t96 = (v4965 >> 0x20)
   t97 = (v4967 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
   t98 = (v4981 ^ v4932)
   t99 = (v4974 ^ v4952)
  t100 = (v4990 * v4939)
  t101 = (v4997 ^ v4928)
  t102 = (v5008 ^ v5001)
  t103 = (v5010 | v4983)
  t104 = (v5026 ^ v5024)
  t105 = (v5039 * v5024)
  t106 = (v5050 >> 0x3c)
  t107 = (v5059 >> 0x20)
  t108 = (v5061 >> (zext<64>(extract<7:0>(v5052)) & 0x3f))
  t109 = (v5068 ^ v5046)
  t110 = (v5075 * v5024)
  t111 = (v5082 ^ v4928)
  t112 = (v5093 ^ v5086)
  t113 = (v4501 * v4852)
  t114 = (v5130 - v5102)
  t115 = (v5095 | v5017)
  t116 = concat(0x0, ((v5149 == 1) ? 0x1 : 0x0))
  t117 = (v5177 ^ v5175)
  t118 = (v5179 * v5175)
  t119 = (v5190 >> 0x3c)
  t120 = (v5199 >> 0x20)
  t121 = (v5201 >> (zext<64>(extract<7:0>(v5192)) & 0x3f))
  t122 = (v5208 ^ v5186)
  t123 = (v5215 * v5175)
  t124 = (v5222 ^ v4928)
  t125 = (v5252 - v5244)
  t126 = (v5262 + v5254)
  t127 = (v5278 ^ v5276)
  t128 = (v5280 * v5276)
  t129 = (v5291 >> 0x3c)
  t130 = (v5300 >> 0x20)
  t131 = (v5302 >> (zext<64>(extract<7:0>(v5293)) & 0x3f))
  t132 = (v5309 ^ v5287)
  t133 = (v5324 * v5276)
  t134 = (v5337 ^ v5335)
  t135 = (v5339 * v5335)
  t136 = (v5350 >> 0x3c)
  t137 = (v5359 >> 0x20)
  t138 = (v5361 >> (zext<64>(extract<7:0>(v5352)) & 0x3f))
  t139 = (v5368 ^ v5346)
  t140 = (v5375 * v5335)
  t141 = (v5382 ^ v5331)
  t142 = (v5393 ^ v5386)
  t143 = (v5404 ^ v5402)
  t144 = (v5406 * v5402)
  t145 = (v5417 >> 0x3c)
  t146 = (v5426 >> 0x20)
  t147 = (v5428 >> (zext<64>(extract<7:0>(v5419)) & 0x3f))
  t148 = (v5435 ^ v5413)
  t149 = (v5442 * v5402)
  t150 = (v5449 ^ v5331)
  t151 = (v5462 ^ v5460)
  t152 = (v5475 * v5460)
  t153 = (v5486 >> 0x3c)
  t154 = (v5495 >> 0x20)
  t155 = (v5497 >> (zext<64>(extract<7:0>(v5488)) & 0x3f))
  t156 = (v5511 ^ v5453)
  t157 = (v5513 | v5395)
  t158 = (v5504 ^ v5482)
  t159 = (v5527 * v5460)
  t160 = (v5534 ^ v5331)
  t161 = (v5545 ^ v5538)
  t162 = (v5565 - v5316)
  t163 = (v5547 | v5520)
  t164 = concat(0x0, ((v5604 == 1) ? 0x1 : 0x0))
  t165 = (v5610 ^ v5608)
  t166 = (v5612 * v5608)
  t167 = (v5623 >> 0x3c)
  t168 = (v5632 >> 0x20)
  t169 = (v5634 >> (zext<64>(extract<7:0>(v5625)) & 0x3f))
  t170 = (v5641 ^ v5619)
  t171 = (v5655 * v5608)
  t172 = (v5662 ^ v5331)
  t173 = (v5666 - v5316)
  t174 = (v5689 + v5681)
  t175 = (v5701 ^ v5699)
  t176 = (v5703 * v5699)
  t177 = (v5714 >> 0x3c)
  t178 = (v5723 >> 0x20)
  t179 = (v5725 >> (zext<64>(extract<7:0>(v5716)) & 0x3f))
  t180 = (v5741 ^ v5739)
  t181 = (v5743 * v5739)
  t182 = (v5754 >> 0x3c)
  t183 = (v5763 >> 0x20)
  t184 = (v5765 >> (zext<64>(extract<7:0>(v5756)) & 0x3f))
  t185 = (v5732 ^ v5710)
  t186 = (v5779 * v5699)
  t187 = (v5772 ^ v5750)
  t188 = (v5790 * v5739)
  t189 = (v5786 ^ v5797)
  t190 = (v5808 ^ v5801)
  t191 = (v5819 ^ v5817)
  t192 = (v5821 * v5817)
  t193 = (v5832 >> 0x3c)
  t194 = (v5841 >> 0x20)
  t195 = (v5843 >> (zext<64>(extract<7:0>(v5834)) & 0x3f))
  t196 = (v5850 ^ v5828)
  t197 = (v5857 * v5817)
  t198 = (v5864 ^ v5797)
  t199 = (v5875 ^ v5868)
  t200 = (v5909 - v5901)
  t201 = (v5877 | v5810)
  t202 = concat(extract<63:8>(v5810), ((v5941 == 1) ? 0x1 : 0x0))
  t203 = concat(extract<63:8>(v5810), 0x0)
  t204 = (v5954 ^ v5952)
  t205 = (v5956 * v5952)
  t206 = (v5967 >> 0x3c)
  t207 = (v5976 >> 0x20)
  t208 = (v5978 >> (zext<64>(extract<7:0>(v5969)) & 0x3f))
  t209 = (v5985 ^ v5963)
  t210 = (v5992 * v5952)
  t211 = (v5999 ^ v5797)
  t212 = concat(0x0, ((v6025 == 1) ? 0x1 : 0x0))
  t213 = (v4834 ^ v6076)
  t214 = (v6078 * v6076)
  t215 = (v6089 >> 0x3c)
  t216 = (v6098 >> 0x20)
  t217 = (v6100 >> (zext<64>(extract<7:0>(v6091)) & 0x3f))
  t218 = (v6107 ^ v6085)
  t219 = (v6114 * v6076)
  t220 = (v6121 ^ v5797)
  t221 = (v6166 + v6125)
  t222 = (v6125 - v5316)
  t223 = (v6214 + v6206)
  t224 = (v5901 + v6152)
  t225 = (v6240 + v6232)
  t226 = -(v6394)
  t227 = (v6396 * v6385)
  t228 = (v6408 - v6404)
  t229 = (v6264 - v6394)
  t230 = (v6422 - v6404)
  t231 = (v6477 * v6385)
  t232 = (v6483 - v6479)
  t233 = (v6544 - v6546)
  t234 = (v6548 * v6537)
  t235 = (v6556 + v6546)
  t236 = (v6438 + v6394)
  t237 = (v6537 * v4648)
  t238 = (v6668 + v5226)
  t239 = (v6763 + v6254)
  t240 = extract<63:56>(v2048)
  t241 = extract<55:48>(v2048)
  t242 = extract<47:40>(v2048)
  t243 = extract<39:32>(v2048)
  t244 = extract<31:24>(v2048)
  t245 = extract<23:16>(v2048)
  t246 = extract<15:8>(v2048)
  t247 = extract<63:56>(v2050)
  t248 = extract<55:48>(v2050)
  t249 = extract<47:40>(v2050)
  t250 = extract<39:32>(v2050)
  t251 = extract<31:24>(v2050)
  t252 = extract<23:16>(v2050)
  t253 = extract<15:8>(v2050)
  t254 = extract<63:56>(v2054)
  t255 = extract<55:48>(v2054)
  t256 = extract<47:40>(v2054)
  t257 = extract<39:32>(v2054)
  t258 = extract<31:24>(v2054)
  t259 = extract<23:16>(v2054)
  t260 = extract<15:8>(v2054)
  t261 = extract<63:56>(v2058)
  t262 = extract<55:48>(v2058)
  t263 = extract<47:40>(v2058)
  t264 = extract<39:32>(v2058)
  t265 = extract<31:24>(v2058)
  t266 = extract<23:16>(v2058)
  t267 = extract<15:8>(v2058)
  t268 = extract<63:56>(v2056)
  t269 = extract<55:48>(v2056)
  t270 = extract<47:40>(v2056)
  t271 = extract<39:32>(v2056)
  t272 = extract<31:24>(v2056)
  t273 = extract<23:16>(v2056)
  t274 = extract<15:8>(v2056)
  t275 = extract<63:56>(v2051)
  t276 = extract<55:48>(v2051)
  t277 = extract<47:40>(v2051)
  t278 = extract<39:32>(v2051)
  t279 = extract<31:24>(v2051)
  t280 = extract<23:16>(v2051)
  t281 = extract<15:8>(v2051)
  t282 = extract<63:56>(v2053)
  t283 = extract<55:48>(v2053)
  t284 = extract<47:40>(v2053)
  t285 = extract<39:32>(v2053)
  t286 = extract<31:24>(v2053)
  t287 = extract<23:16>(v2053)
  t288 = extract<15:8>(v2053)
  t289 = extract<63:56>(v2055)
  t290 = extract<55:48>(v2055)
  t291 = extract<47:40>(v2055)
  t292 = extract<39:32>(v2055)
  t293 = extract<31:24>(v2055)
  t294 = extract<23:16>(v2055)
  t295 = extract<15:8>(v2055)
  t296 = extract<63:56>(v2057)
  t297 = extract<55:48>(v2057)
  t298 = extract<47:40>(v2057)
  t299 = extract<39:32>(v2057)
  t300 = extract<31:24>(v2057)
  t301 = extract<23:16>(v2057)
  t302 = extract<15:8>(v2057)
  t303 = extract<63:56>(v2403)
  t304 = extract<55:48>(v2403)
  t305 = extract<47:40>(v2403)
  t306 = extract<39:32>(v2403)
  t307 = extract<31:24>(v2403)
  t308 = extract<23:16>(v2403)
  t309 = extract<15:8>(v2403)
  t310 = extract<63:56>(v2059)
  t311 = extract<55:48>(v2059)
  t312 = extract<47:40>(v2059)
  t313 = extract<39:32>(v2059)
  t314 = extract<31:24>(v2059)
  t315 = extract<23:16>(v2059)
  t316 = extract<15:8>(v2059)
  t317 = extract<63:56>(v2049)
  t318 = extract<55:48>(v2049)
  t319 = extract<47:40>(v2049)
  t320 = extract<39:32>(v2049)
  t321 = extract<31:24>(v2049)
  t322 = extract<23:16>(v2049)
  t323 = extract<15:8>(v2049)
  t324 = extract<31:0>(v3313)
  t325 = (v3315 & 0x1ffffff)
  t326 = extract<31:0>(v3399)
  t327 = -(v3381)
  t328 = (v3424 + extract<31:0>(v3448))
  t329 = (v3467 & 0x1ffffff)
  t330 = (0x1ffffff & v3467)
  t331 = -(v3480)
  t332 = (extract<31:0>(v3399) + extract<31:0>(v3448))
  t333 = (v3596 & 0x1ffffff)
  t334 = (extract<31:0>(v3619) & extract<31:0>(v3448))
  t335 = (v3621 | extract<31:0>(v3594))
  t336 = extract<31:0>(v3572)
  t337 = (v3708 + v3629)
  t338 = extract<63:56>(v3774)
  t339 = extract<55:48>(v3774)
  t340 = extract<47:40>(v3774)
  t341 = extract<39:32>(v3774)
  t342 = extract<31:24>(v3774)
  t343 = extract<23:16>(v3774)
  t344 = extract<15:8>(v3774)
  t345 = extract<63:56>(v3819)
  t346 = extract<55:48>(v3819)
  t347 = extract<47:40>(v3819)
  t348 = extract<39:32>(v3819)
  t349 = extract<31:24>(v3819)
  t350 = extract<23:16>(v3819)
  t351 = extract<15:8>(v3819)
  t352 = extract<63:56>(v3851)
  t353 = extract<55:48>(v3851)
  t354 = extract<47:40>(v3851)
  t355 = extract<39:32>(v3851)
  t356 = extract<31:24>(v3851)
  t357 = extract<23:16>(v3851)
  t358 = extract<15:8>(v3851)
  t359 = extract<63:56>(v4295)
  t360 = extract<55:48>(v4295)
  t361 = extract<47:40>(v4295)
  t362 = extract<39:32>(v4295)
  t363 = extract<31:24>(v4295)
  t364 = extract<23:16>(v4295)
  t365 = extract<15:8>(v4295)
  t366 = extract<63:56>(v4648)
  t367 = extract<55:48>(v4648)
  t368 = extract<47:40>(v4648)
  t369 = extract<39:32>(v4648)
  t370 = extract<31:24>(v4648)
  t371 = extract<23:16>(v4648)
  t372 = extract<15:8>(v4648)
  t373 = (v4732 - v4739)
  t374 = extract<63:56>(v4821)
  t375 = extract<55:48>(v4821)
  t376 = extract<47:40>(v4821)
  t377 = extract<39:32>(v4821)
  t378 = extract<31:24>(v4821)
  t379 = extract<23:16>(v4821)
  t380 = extract<15:8>(v4821)
  t381 = extract<63:56>(v4382)
  t382 = extract<55:48>(v4382)
  t383 = extract<47:40>(v4382)
  t384 = extract<39:32>(v4382)
  t385 = extract<31:24>(v4382)
  t386 = extract<23:16>(v4382)
  t387 = extract<15:8>(v4382)
  t388 = (extract<31:0>(v4758) & extract<31:0>(v4681))
  t389 = extract<63:56>(v4852)
  t390 = extract<55:48>(v4852)
  t391 = extract<47:40>(v4852)
  t392 = extract<39:32>(v4852)
  t393 = extract<31:24>(v4851)
  t394 = extract<23:16>(v4851)
  t395 = extract<15:8>(v4851)
  t396 = extract<63:56>(v4943)
  t397 = extract<55:48>(v4943)
  t398 = extract<47:40>(v4943)
  t399 = extract<39:32>(v4943)
  t400 = extract<31:24>(v4943)
  t401 = extract<23:16>(v4943)
  t402 = extract<15:8>(v4943)
  t403 = extract<63:56>(v5226)
  t404 = extract<55:48>(v5226)
  t405 = extract<47:40>(v5226)
  t406 = extract<39:32>(v5226)
  t407 = extract<31:24>(v5226)
  t408 = extract<23:16>(v5226)
  t409 = extract<15:8>(v5226)
  t410 = extract<63:56>(v4819)
  t411 = extract<55:48>(v4819)
  t412 = extract<47:40>(v4819)
  t413 = extract<39:32>(v4819)
  t414 = extract<31:24>(v4819)
  t415 = extract<23:16>(v4819)
  t416 = extract<15:8>(v4819)
  t417 = (v6003 - v6010)
  t418 = extract<63:56>(v6057)
  t419 = extract<55:48>(v6057)
  t420 = extract<47:40>(v6057)
  t421 = extract<39:32>(v6057)
  t422 = extract<31:24>(v6057)
  t423 = extract<23:16>(v6057)
  t424 = extract<15:8>(v6057)
  t425 = extract<63:56>(v6254)
  t426 = extract<55:48>(v6254)
  t427 = extract<47:40>(v6254)
  t428 = extract<39:32>(v6254)
  t429 = extract<31:24>(v6254)
  t430 = extract<23:16>(v6254)
  t431 = extract<15:8>(v6254)
  t432 = extract<63:56>(v6505)
  t433 = extract<55:48>(v6505)
  t434 = extract<47:40>(v6505)
  t435 = extract<39:32>(v6505)
  t436 = extract<31:24>(v6505)
  t437 = extract<23:16>(v6505)
  t438 = extract<15:8>(v6505)
  t439 = extract<63:56>(v6560)
  t440 = extract<55:48>(v6560)
  t441 = extract<47:40>(v6560)
  t442 = extract<39:32>(v6560)
  t443 = extract<31:24>(v6560)
  t444 = extract<23:16>(v6560)
  t445 = extract<15:8>(v6560)
  t446 = extract<63:56>(v6595)
  t447 = extract<55:48>(v6595)
  t448 = extract<47:40>(v6595)
  t449 = extract<39:32>(v6595)
  t450 = extract<31:24>(v6595)
  t451 = extract<23:16>(v6595)
  t452 = extract<15:8>(v6595)
  t453 = extract<63:56>(v6618)
  t454 = extract<55:48>(v6618)
  t455 = extract<47:40>(v6618)
  t456 = extract<39:32>(v6618)
  t457 = extract<31:24>(v6618)
  t458 = extract<23:16>(v6618)
  t459 = extract<15:8>(v6618)
  t460 = extract<7:0>(v6837)
  t461 = (0x2 * extract<7:0>(v6837))
  t462 = (0x3 * extract<7:0>(v6837))
  t463 = (0x4 * extract<7:0>(v6837))
  t464 = (0x5 * extract<7:0>(v6837))
  t465 = (0x6 * extract<7:0>(v6837))
  t466 = (0x7 * extract<7:0>(v6837))
  t467 = (0x8 * extract<7:0>(v6837))
  t468 = (0x9 * extract<7:0>(v6837))
  t469 = (0xa * extract<7:0>(v6837))
  t470 = (0xb * extract<7:0>(v6837))
  t471 = (0xc * extract<7:0>(v6837))
  t472 = (0xd * extract<7:0>(v6837))
  t473 = (0xe * extract<7:0>(v6837))
  t474 = (0xf * extract<7:0>(v6837))
  t475 = (0x10 * extract<7:0>(v6837))
  t476 = (0x11 * extract<7:0>(v6837))
  t477 = (0x12 * extract<7:0>(v6837))
  t478 = (0x13 * extract<7:0>(v6837))
  t479 = (0x14 * extract<7:0>(v6837))
  t480 = (0x15 * extract<7:0>(v6837))
  t481 = (0x16 * extract<7:0>(v6837))
  t482 = (0x17 * extract<7:0>(v6837))
  t483 = (0x18 * extract<7:0>(v6837))
  t484 = (0x19 * extract<7:0>(v6837))
  t485 = (0x1a * extract<7:0>(v6837))
  t486 = (0x1b * extract<7:0>(v6837))
  t487 = (0x1c * extract<7:0>(v6837))
  t488 = (0x1d * extract<7:0>(v6837))
  t489 = (0x1e * extract<7:0>(v6837))
  t490 = (0x1f * extract<7:0>(v6837))
  t491 = (0x20 * extract<7:0>(v6837))
  t492 = (0x21 * extract<7:0>(v6837))
  t493 = (0x22 * extract<7:0>(v6837))
  t494 = (0x23 * extract<7:0>(v6837))
  t495 = (0x24 * extract<7:0>(v6837))
  t496 = (0x25 * extract<7:0>(v6837))
  t497 = (0x26 * extract<7:0>(v6837))
  t498 = (0x27 * extract<7:0>(v6837))
  t499 = (0x28 * extract<7:0>(v6837))
  t500 = (0x29 * extract<7:0>(v6837))
  t501 = (0x2a * extract<7:0>(v6837))
  t502 = (0x2b * extract<7:0>(v6837))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14232c081: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1401bfb3b: mov rbp, rsp
    rbp = v2770;

    // 0x1401bfb45: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1401bfb71: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1401bfb97: mov r14, rdi
    r14 = v2863;

    // 0x1401bfbad: mov r11, rdi
    r11 = v2886;

    // 0x1401bfbc2: mov r8, rax
    r8 = v2833;

    // 0x1401bfbe4: mov r8, rax
    r8 = v2833;

    // 0x1401bfc0b: add r8, rdi
    r8 = v3021;

    // 0x1401bfc11: sub r8, r14
    r8 = v3037;

    // 0x1401bfc2f: mov rbx, rsi
    rbx = v3085;

    // 0x1401bfc36: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1401bfc4b: add r14, rcx
    r14 = v2796;

    // 0x1401bfc51: sub rdx, r8
    rdx = v3119;

    // 0x1401bfc72: mov rax, rsi
    rax = v3100;

    // 0x1401bfc7e: mov rdi, rax
    rdi = v3182;

    // 0x1401bfc81: mov rcx, rdx
    rcx = v3183;

    // 0x1401bfc84: add r14, r8
    r14 = v3145;

    // 0x1401bfc87: mov rdx, r15
    rdx = v2947;

    // 0x1401bfc92: mov rax, rsi
    rax = v3100;

    // 0x1401bfc98: mov r8, rax
    r8 = v3221;

    // 0x1401bfc9b: mov r9, rdx
    r9 = v3222;

    // 0x1401bfca6: mov rax, rsi
    rax = v3234;

    // 0x1401bfcac: add r14, r11
    r14 = v3191;

    // 0x1401bfcb3: add rax, r8
    rax = v3226;

    // 0x1401bfcc2: add rax, rdi
    rax = v3187;

    // 0x1401bfcc8: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x1401bfcd0: lea ecx, [rax + rdi]
    rcx = t1;

    // 0x1401bfcd9: mov r11d, ecx
    r11 = t1;

    // 0x1401bfcdc: sub ecx, esi
    rcx = t1;

    // 0x1401bfcde: mov rsi, rdi
    rsi = v3313;

    // 0x1401bfce1: shr rsi, 0x18
    rsi = t2;

    // 0x1401bfce5: mov r8, rax
    r8 = v3297;

    // 0x1401bfcfa: and r11d, ebx
    r11 = t3;

    // 0x1401bfcfd: and ecx, ebx
    rcx = t4;

    // 0x1401bfcff: mov r14, rdi
    r14 = v3313;

    // 0x1401bfd02: shr r14, 0x19
    r14 = t5;

    // 0x1401bfd06: mov rsi, rax
    rsi = v3297;

    // 0x1401bfd13: add esi, r14d
    rsi = t6;

    // 0x1401bfd1c: seta r15b
    r15 = t7;

    // 0x1401bfd2a: add esi, r15d
    rsi = t8;

    // 0x1401bfd2d: mov r10, r12
    r10 = v2673;

    // 0x1401bfd30: mov r12d, esi
    r12 = t8;

    // 0x1401bfd33: and r12d, ebx
    r12 = t9;

    // 0x1401bfd36: sub esi, r8d
    rsi = t8;

    // 0x1401bfd39: sub esi, r9d
    rsi = t8;

    // 0x1401bfd3c: and ebx, esi
    rbx = t10;

    // 0x1401bfd3e: shl rsi, 0x19
    rsi = t11;

    // 0x1401bfd42: or rcx, rsi
    rcx = t12;

    // 0x1401bfd48: mov r11, rax
    r11 = v3297;

    // 0x1401bfd52: mov rdx, rdi
    rdx = v3313;

    // 0x1401bfd55: shr rdi, 0x31
    rdi = t13;

    // 0x1401bfd5f: shr rdx, 0x32
    rdx = t14;

    // 0x1401bfd68: seta sil
    rsi = t15;

    // 0x1401bfd6c: add r14d, r15d
    r14 = t16;

    // 0x1401bfd78: sete al
    rax = t17;

    // 0x1401bfd7b: and eax, r15d
    rax = t18;

    // 0x1401bfd7e: or eax, esi
    rax = t19;

    // 0x1401bfda2: add r11d, edx
    r11 = t20;

    // 0x1401bfda9: mov rdx, qword ptr [r10 + 0xc0]
    rdx = v2390;

    // 0x1401bfdb7: add r11d, eax
    r11 = t21;

    // 0x1401bfdba: sub r11d, ebx
    r11 = t21;

    // 0x1401bfdbd: shl r11, 0x32
    r11 = t22;

    // 0x1401bfdcb: and rdi, rcx
    rdi = t23;

    // 0x1401bfdce: or rdi, r11
    rdi = t24;

    // 0x1401bfde6: sub rax, rdi
    rax = t25;

    // 0x1401bfdf3: add rcx, rax
    rcx = t26;

    // 0x1401bfdff: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3100;

    // 0x1401bfe03: mov rsi, rdx
    rsi = v3840;

    // 0x1401bfe09: mov r14, qword ptr [r10 + 0x100]
    r14 = v2055;

    // 0x1401bfe14: mov r9, r14
    r9 = v3851;

    // 0x1401bfe17: and r9, rax
    r9 = t27;

    // 0x1401bfe1a: shr r14, 0x1f
    r14 = t28;

    // 0x1401bfe1e: and r14, rax
    r14 = t29;

    // 0x1401bfe21: mov r8, rdx
    r8 = v3840;

    // 0x1401bfe24: mov r12, rdx
    r12 = v3840;

    // 0x1401bfe36: mov r15, r9
    r15 = v3866;

    // 0x1401bfe39: mov rdx, r9
    rdx = v3866;

    // 0x1401bfe44: mov rax, rsi
    rax = v3924;

    // 0x1401bfe4f: mov r13, r15
    r13 = v3937;

    // 0x1401bfe56: add r13, rdx
    r13 = v3920;

    // 0x1401bfe59: mov rdi, r13
    rdi = v3950;

    // 0x1401bfe5c: add r13, rax
    r13 = v3930;

    // 0x1401bfe6f: mov rcx, r13
    rcx = v3960;

    // 0x1401bfe72: mov r10, qword ptr [rbp - 0x28]
    r10 = v2947;

    // 0x1401bfe76: lea r9, [r10 + r13]
    r9 = v3986;

    // 0x1401bfe7d: add r13, r13
    r13 = v3990;

    // 0x1401bfe80: mov rbx, r9
    rbx = v3988;

    // 0x1401bfe83: sub r9, r13
    r9 = v3988;

    // 0x1401bfe8a: mov rax, qword ptr [rbp - 8]
    rax = v3819;

    // 0x1401bfeab: mov r13, r10
    r13 = v3986;

    // 0x1401bfeb2: mov r8, r11
    r8 = v3977;

    // 0x1401bfec1: mov rax, qword ptr [rbp - 0x18]
    rax = v3851;

    // 0x1401bfec5: shr rax, 0x3e
    rax = t30;

    // 0x1401bfecd: mov rcx, rax
    rcx = v4104;

    // 0x1401bff2b: mov rax, qword ptr [rbp - 0x60]
    rax = v3774;

    // 0x1401bff2f: sub r8, rax
    r8 = t31;

    // 0x1401bff36: mov rdx, r8
    rdx = v4295;

    // 0x1401bff39: mov rcx, qword ptr [rbp - 8]
    rcx = v4021;

    // 0x1401bff3d: sub rdx, rcx
    rdx = v4314;

    // 0x1401bff40: add rax, rcx
    rax = v4293;

    // 0x1401bff43: mov r14, qword ptr [rbp - 0x58]
    r14 = v3476;

    // 0x1401bff47: mov rdi, qword ptr [r14 + 0x88]
    rdi = v2058;

    // 0x1401bff58: mov r8, rdi
    r8 = v4336;

    // 0x1401bff5b: xor r8, rsi
    r8 = t32;

    // 0x1401bff5e: imul r8, rsi
    r8 = t33;

    // 0x1401bff62: mov rcx, r8
    rcx = v4349;

    // 0x1401bff65: shr rcx, 0x3c
    rcx = t34;

    // 0x1401bff69: mov r9, r8
    r9 = v4349;

    // 0x1401bff6c: shr r9, 0x20
    r9 = t35;

    // 0x1401bff70: shr r9, cl
    r9 = t36;

    // 0x1401bff78: add rdx, rax
    rdx = v4326;

    // 0x1401bff7b: xor r9, r8
    r9 = t37;

    // 0x1401bff7e: imul r9, rsi
    r9 = t38;

    // 0x1401bff8c: mov rsi, rdi
    rsi = v4336;

    // 0x1401bff8f: xor rsi, rax
    rsi = t39;

    // 0x1401bff92: imul rsi, rax
    rsi = t40;

    // 0x1401bff96: mov rcx, rsi
    rcx = v4412;

    // 0x1401bff99: shr rcx, 0x3c
    rcx = t41;

    // 0x1401bff9d: mov r8, rsi
    r8 = v4412;

    // 0x1401bffa0: shr r8, 0x20
    r8 = t42;

    // 0x1401bffa4: shr r8, cl
    r8 = t43;

    // 0x1401bffa7: xor r8, rsi
    r8 = t44;

    // 0x1401bffaa: imul r8, rax
    r8 = t45;

    // 0x1401bffae: xor r9, r8
    r9 = t46;

    // 0x1401bffbb: mov r11, rdi
    r11 = v4336;

    // 0x1401bffbe: xor r11, r10
    r11 = t47;

    // 0x1401bffc1: imul r11, r10
    r11 = t48;

    // 0x1401bffc5: mov rcx, r11
    rcx = v4470;

    // 0x1401bffc8: shr rcx, 0x3c
    rcx = t49;

    // 0x1401bffcc: mov rsi, r11
    rsi = v4470;

    // 0x1401bffcf: shr rsi, 0x20
    rsi = t50;

    // 0x1401bffd3: shr rsi, cl
    rsi = t51;

    // 0x1401bffe0: add rax, r9
    rax = t52;

    // 0x1401bffe3: xor rsi, r11
    rsi = t53;

    // 0x1401bffe6: imul rsi, r10
    rsi = t54;

    // 0x1401bffea: xor rsi, r8
    rsi = t55;

    // 0x1401bfff7: mov r10, rdi
    r10 = v4336;

    // 0x1401bfffa: xor r10, r9
    r10 = t56;

    // 0x1401bfffd: imul r10, r9
    r10 = t57;

    // 0x1401c0001: mov rcx, r10
    rcx = v4538;

    // 0x1401c0004: shr rcx, 0x3c
    rcx = t58;

    // 0x1401c0008: mov r11, r10
    r11 = v4538;

    // 0x1401c000b: shr r11, 0x20
    r11 = t59;

    // 0x1401c000f: shr r11, cl
    r11 = t60;

    // 0x1401c001c: xor rcx, rsi
    rcx = t61;

    // 0x1401c001f: xor r11, r10
    r11 = t62;

    // 0x1401c0022: imul r11, r9
    r11 = t63;

    // 0x1401c0026: xor r11, r8
    r11 = t64;

    // 0x1401c0033: xor rsi, r11
    rsi = t65;

    // 0x1401c0040: mov r10, qword ptr [rbp - 0x50]
    r10 = v2792;

    // 0x1401c005f: mov r9, qword ptr [r14 + 0x170]
    r9 = v2049;

    // 0x1401c0066: add r9, r11
    r9 = v4646;

    // 0x1401c0072: or rsi, rcx
    rsi = t66;

    // 0x1401c0075: sete bl
    rbx = t67;

    // 0x1401c0082: xor rdi, rsi
    rdi = t68;

    // 0x1401c0085: imul rdi, rsi
    rdi = t69;

    // 0x1401c0089: mov rcx, rdi
    rcx = v4692;

    // 0x1401c008c: shr rcx, 0x3c
    rcx = t70;

    // 0x1401c0090: mov r9, rdi
    r9 = v4692;

    // 0x1401c0093: shr r9, 0x20
    r9 = t71;

    // 0x1401c0097: shr r9, cl
    r9 = t72;

    // 0x1401c009a: xor r9, rdi
    r9 = t73;

    // 0x1401c009d: imul r9, rsi
    r9 = t74;

    // 0x1401c00a1: xor r9, r8
    r9 = t75;

    // 0x1401c00b3: sete sil
    rsi = t76;

    // 0x1401c00b7: mov r15, rsi
    r15 = v4756;

    // 0x1401c00ba: mov rcx, qword ptr [r14 + 8]
    rcx = v2048;

    // 0x1401c00c8: mov r8, rcx
    r8 = v4760;

    // 0x1401c00cb: mov r9, rcx
    r9 = v4760;

    // 0x1401c00ce: xor r8, rsi
    r8 = t77;

    // 0x1401c00d1: imul r8, rsi
    r8 = t78;

    // 0x1401c00d5: mov rcx, r8
    rcx = v4775;

    // 0x1401c00d8: shr rcx, 0x3c
    rcx = t79;

    // 0x1401c00dc: mov rdi, r8
    rdi = v4775;

    // 0x1401c00df: shr rdi, 0x20
    rdi = t80;

    // 0x1401c00e3: shr rdi, cl
    rdi = t81;

    // 0x1401c00e6: mov rcx, r14
    rcx = v4334;

    // 0x1401c00e9: mov r11, qword ptr [r14]
    r11 = v2710;

    // 0x1401c00f0: mov r11, qword ptr [r14 + 0x30]
    r11 = v2050;

    // 0x1401c00f4: mov r14, qword ptr [r14 + 0x150]
    r14 = v2403;

    // 0x1401c0102: mov r12, qword ptr [rcx + 0x158]
    r12 = v2059;

    // 0x1401c0113: mov r14, qword ptr [rbp - 0x10]
    r14 = v3248;

    // 0x1401c011b: and r15d, ebx
    r15 = t82;

    // 0x1401c0122: xor rdi, r8
    rdi = t83;

    // 0x1401c0125: imul rdi, rsi
    rdi = t84;

    // 0x1401c0133: mov r8, r9
    r8 = v4766;

    // 0x1401c0136: xor r8, rsi
    r8 = t85;

    // 0x1401c0139: imul r8, rsi
    r8 = t86;

    // 0x1401c013d: mov rcx, r8
    rcx = v4892;

    // 0x1401c0140: shr rcx, 0x3c
    rcx = t87;

    // 0x1401c0144: mov rdx, r8
    rdx = v4892;

    // 0x1401c0147: shr rdx, 0x20
    rdx = t88;

    // 0x1401c014b: shr rdx, cl
    rdx = t89;

    // 0x1401c014e: xor rdx, r8
    rdx = t90;

    // 0x1401c0151: imul rdx, rsi
    rdx = t91;

    // 0x1401c0155: xor rdi, rdx
    rdi = t92;

    // 0x1401c0162: mov r8, r9
    r8 = v4766;

    // 0x1401c0165: mov rbx, r9
    rbx = v4766;

    // 0x1401c0168: xor r8, rsi
    r8 = t93;

    // 0x1401c016b: imul r8, rsi
    r8 = t94;

    // 0x1401c016f: mov rcx, r8
    rcx = v4952;

    // 0x1401c0172: shr rcx, 0x3c
    rcx = t95;

    // 0x1401c0176: mov r9, r8
    r9 = v4952;

    // 0x1401c0179: shr r9, 0x20
    r9 = t96;

    // 0x1401c017d: shr r9, cl
    r9 = t97;

    // 0x1401c018a: xor rcx, rdi
    rcx = t98;

    // 0x1401c018d: xor r9, r8
    r9 = t99;

    // 0x1401c0190: imul r9, rsi
    r9 = t100;

    // 0x1401c0194: xor r9, rdx
    r9 = t101;

    // 0x1401c01a1: xor rdi, r9
    rdi = t102;

    // 0x1401c01a4: or rdi, rcx
    rdi = t103;

    // 0x1401c01b1: mov r8, rbx
    r8 = v4943;

    // 0x1401c01b8: xor r8, rsi
    r8 = t104;

    // 0x1401c01bb: imul r8, rsi
    r8 = t105;

    // 0x1401c01bf: mov rcx, r8
    rcx = v5046;

    // 0x1401c01c2: shr rcx, 0x3c
    rcx = t106;

    // 0x1401c01c6: mov r9, r8
    r9 = v5046;

    // 0x1401c01c9: shr r9, 0x20
    r9 = t107;

    // 0x1401c01cd: shr r9, cl
    r9 = t108;

    // 0x1401c01d0: xor r9, r8
    r9 = t109;

    // 0x1401c01d3: imul r9, rsi
    r9 = t110;

    // 0x1401c01d7: xor r9, rdx
    r9 = t111;

    // 0x1401c01e4: xor rcx, r9
    rcx = t112;

    // 0x1401c01e7: imul rax, r15
    rax = t113;

    // 0x1401c01ee: mov r15, r10
    r15 = v4605;

    // 0x1401c01f1: mov r8, qword ptr [rbp - 0x20]
    r8 = v2820;

    // 0x1401c0206: sub rsi, rax
    rsi = t114;

    // 0x1401c020d: or rcx, rdi
    rcx = t115;

    // 0x1401c0215: sete cl
    rcx = t116;

    // 0x1401c021b: mov r9, rcx
    r9 = v5155;

    // 0x1401c022c: mov r8, rbx
    r8 = v4943;

    // 0x1401c022f: xor r8, rdi
    r8 = t117;

    // 0x1401c0232: imul r8, rdi
    r8 = t118;

    // 0x1401c0236: mov rcx, r8
    rcx = v5186;

    // 0x1401c0239: shr rcx, 0x3c
    rcx = t119;

    // 0x1401c023d: mov r10, r8
    r10 = v5186;

    // 0x1401c0240: shr r10, 0x20
    r10 = t120;

    // 0x1401c0244: shr r10, cl
    r10 = t121;

    // 0x1401c0247: xor r10, r8
    r10 = t122;

    // 0x1401c024a: imul r10, rdi
    r10 = t123;

    // 0x1401c024e: xor r10, rdx
    r10 = t124;

    // 0x1401c0255: add rsi, rax
    rsi = v5102;

    // 0x1401c0258: mov rax, r10
    rax = v5226;

    // 0x1401c025b: sub rax, rsi
    rax = t125;

    // 0x1401c0268: add r14, rax
    r14 = t126;

    // 0x1401c0279: mov rdi, r11
    rdi = v4819;

    // 0x1401c027c: xor rdi, rdx
    rdi = t127;

    // 0x1401c027f: imul rdi, rdx
    rdi = t128;

    // 0x1401c0283: mov rcx, rdi
    rcx = v5287;

    // 0x1401c0286: shr rcx, 0x3c
    rcx = t129;

    // 0x1401c028a: mov rax, rdi
    rax = v5287;

    // 0x1401c028d: shr rax, 0x20
    rax = t130;

    // 0x1401c0291: shr rax, cl
    rax = t131;

    // 0x1401c0294: add r14, rsi
    r14 = v5244;

    // 0x1401c0297: xor rax, rdi
    rax = t132;

    // 0x1401c029a: imul rax, rdx
    rax = t133;

    // 0x1401c02a8: mov rsi, r11
    rsi = v4819;

    // 0x1401c02ab: xor rsi, rdx
    rsi = t134;

    // 0x1401c02ae: imul rsi, rdx
    rsi = t135;

    // 0x1401c02b2: mov rcx, rsi
    rcx = v5346;

    // 0x1401c02b5: shr rcx, 0x3c
    rcx = t136;

    // 0x1401c02b9: mov rdi, rsi
    rdi = v5346;

    // 0x1401c02bc: shr rdi, 0x20
    rdi = t137;

    // 0x1401c02c0: shr rdi, cl
    rdi = t138;

    // 0x1401c02c3: xor rdi, rsi
    rdi = t139;

    // 0x1401c02c6: imul rdi, rdx
    rdi = t140;

    // 0x1401c02ca: xor rdi, rax
    rdi = t141;

    // 0x1401c02d7: xor rdx, rdi
    rdx = t142;

    // 0x1401c02e4: mov r9, r11
    r9 = v4819;

    // 0x1401c02e7: xor r9, rdi
    r9 = t143;

    // 0x1401c02ea: imul r9, rdi
    r9 = t144;

    // 0x1401c02ee: mov rcx, r9
    rcx = v5413;

    // 0x1401c02f1: shr rcx, 0x3c
    rcx = t145;

    // 0x1401c02f5: mov rsi, r9
    rsi = v5413;

    // 0x1401c02f8: shr rsi, 0x20
    rsi = t146;

    // 0x1401c02fc: shr rsi, cl
    rsi = t147;

    // 0x1401c02ff: xor rsi, r9
    rsi = t148;

    // 0x1401c0302: imul rsi, rdi
    rsi = t149;

    // 0x1401c0306: xor rsi, rax
    rsi = t150;

    // 0x1401c0313: mov r9, r11
    r9 = v4819;

    // 0x1401c031a: xor r9, rdi
    r9 = t151;

    // 0x1401c031d: imul r9, rdi
    r9 = t152;

    // 0x1401c0321: mov rcx, r9
    rcx = v5482;

    // 0x1401c0324: shr rcx, 0x3c
    rcx = t153;

    // 0x1401c0328: mov r10, r9
    r10 = v5482;

    // 0x1401c032b: shr r10, 0x20
    r10 = t154;

    // 0x1401c032f: shr r10, cl
    r10 = t155;

    // 0x1401c033c: xor rcx, rsi
    rcx = t156;

    // 0x1401c033f: or rcx, rdx
    rcx = t157;

    // 0x1401c0342: xor r10, r9
    r10 = t158;

    // 0x1401c0345: imul r10, rdi
    r10 = t159;

    // 0x1401c0349: xor r10, rax
    r10 = t160;

    // 0x1401c0356: xor rdx, r10
    rdx = t161;

    // 0x1401c0359: mov r8, qword ptr [rbp - 0x30]
    r8 = v2886;

    // 0x1401c036d: sub r9, r14
    r9 = t162;

    // 0x1401c037e: or rdx, rcx
    rdx = t163;

    // 0x1401c0381: sete r10b
    r10 = t164;

    // 0x1401c038f: mov rsi, r11
    rsi = v4819;

    // 0x1401c0392: xor rsi, rdx
    rsi = t165;

    // 0x1401c0395: imul rsi, rdx
    rsi = t166;

    // 0x1401c0399: mov rcx, rsi
    rcx = v5619;

    // 0x1401c039c: shr rcx, 0x3c
    rcx = t167;

    // 0x1401c03a0: mov rdi, rsi
    rdi = v5619;

    // 0x1401c03a3: shr rdi, 0x20
    rdi = t168;

    // 0x1401c03a7: shr rdi, cl
    rdi = t169;

    // 0x1401c03ad: xor rdi, rsi
    rdi = t170;

    // 0x1401c03b0: imul rdi, rdx
    rdi = t171;

    // 0x1401c03b4: xor rdi, rax
    rdi = t172;

    // 0x1401c03b7: sub rdi, r14
    rdi = t173;

    // 0x1401c03ba: sub rdi, r9
    rdi = v5673;

    // 0x1401c03c7: add rbx, rdi
    rbx = t174;

    // 0x1401c03d4: mov rdi, r12
    rdi = v4834;

    // 0x1401c03d7: xor rdi, rax
    rdi = t175;

    // 0x1401c03da: imul rdi, rax
    rdi = t176;

    // 0x1401c03de: mov rcx, rdi
    rcx = v5710;

    // 0x1401c03e1: shr rcx, 0x3c
    rcx = t177;

    // 0x1401c03e5: mov rsi, rdi
    rsi = v5710;

    // 0x1401c03e8: shr rsi, 0x20
    rsi = t178;

    // 0x1401c03ec: shr rsi, cl
    rsi = t179;

    // 0x1401c03f9: mov rdx, r12
    rdx = v4834;

    // 0x1401c03fc: xor rdx, r13
    rdx = t180;

    // 0x1401c03ff: imul rdx, r13
    rdx = t181;

    // 0x1401c0403: mov rcx, rdx
    rcx = v5750;

    // 0x1401c0406: shr rcx, 0x3c
    rcx = t182;

    // 0x1401c040a: mov r8, rdx
    r8 = v5750;

    // 0x1401c040d: shr r8, 0x20
    r8 = t183;

    // 0x1401c0411: shr r8, cl
    r8 = t184;

    // 0x1401c0414: xor rsi, rdi
    rsi = t185;

    // 0x1401c0417: imul rsi, rax
    rsi = t186;

    // 0x1401c041b: xor r8, rdx
    r8 = t187;

    // 0x1401c041e: imul r8, r13
    r8 = t188;

    // 0x1401c0422: xor rsi, r8
    rsi = t189;

    // 0x1401c042f: xor rax, rsi
    rax = t190;

    // 0x1401c043c: mov rsi, r12
    rsi = v4834;

    // 0x1401c043f: xor rsi, rdx
    rsi = t191;

    // 0x1401c0442: imul rsi, rdx
    rsi = t192;

    // 0x1401c0446: mov rcx, rsi
    rcx = v5828;

    // 0x1401c0449: shr rcx, 0x3c
    rcx = t193;

    // 0x1401c044d: mov rdi, rsi
    rdi = v5828;

    // 0x1401c0450: shr rdi, 0x20
    rdi = t194;

    // 0x1401c0454: shr rdi, cl
    rdi = t195;

    // 0x1401c0457: xor rdi, rsi
    rdi = t196;

    // 0x1401c045a: imul rdi, rdx
    rdi = t197;

    // 0x1401c045e: xor rdi, r8
    rdi = t198;

    // 0x1401c046b: xor rcx, rdi
    rcx = t199;

    // 0x1401c0472: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3085;

    // 0x1401c047f: add r13, r14
    r13 = v5316;

    // 0x1401c048c: sub rsi, r13
    rsi = t200;

    // 0x1401c049a: or rcx, rax
    rcx = t201;

    // 0x1401c049d: sete al
    rax = t202;

    // 0x1401c04a0: and al, dil
    rax = t203;

    // 0x1401c04ad: mov r11, r12
    r11 = v4834;

    // 0x1401c04b0: xor r11, rdx
    r11 = t204;

    // 0x1401c04b3: imul r11, rdx
    r11 = t205;

    // 0x1401c04b7: mov rcx, r11
    rcx = v5963;

    // 0x1401c04ba: shr rcx, 0x3c
    rcx = t206;

    // 0x1401c04be: mov rdi, r11
    rdi = v5963;

    // 0x1401c04c1: shr rdi, 0x20
    rdi = t207;

    // 0x1401c04c5: shr rdi, cl
    rdi = t208;

    // 0x1401c04c8: xor rdi, r11
    rdi = t209;

    // 0x1401c04cb: imul rdi, rdx
    rdi = t210;

    // 0x1401c04cf: xor rdi, r8
    rdi = t211;

    // 0x1401c04e2: sete r11b
    r11 = t212;

    // 0x1401c04ec: mov rax, qword ptr [rbp - 8]
    rax = v4627;

    // 0x1401c04f4: add rax, r12
    rax = v4834;

    // 0x1401c0505: xor r12, rdi
    r12 = t213;

    // 0x1401c0508: imul r12, rdi
    r12 = t214;

    // 0x1401c050c: mov rcx, r12
    rcx = v6085;

    // 0x1401c050f: shr rcx, 0x3c
    rcx = t215;

    // 0x1401c0513: mov rax, r12
    rax = v6085;

    // 0x1401c0516: shr rax, 0x20
    rax = t216;

    // 0x1401c051a: shr rax, cl
    rax = t217;

    // 0x1401c051d: xor rax, r12
    rax = t218;

    // 0x1401c0520: imul rax, rdi
    rax = t219;

    // 0x1401c0524: xor rax, r8
    rax = t220;

    // 0x1401c0538: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4806;

    // 0x1401c053c: mov rdi, rcx
    rdi = v6152;

    // 0x1401c054f: add rdx, rax
    rdx = t221;

    // 0x1401c0552: sub rax, r14
    rax = t222;

    // 0x1401c0555: sub rax, r9
    rax = v6182;

    // 0x1401c0558: sub rax, rbx
    rax = v6190;

    // 0x1401c055b: sub rax, rsi
    rax = v6198;

    // 0x1401c0568: add rdi, rax
    rdi = t223;

    // 0x1401c056b: add r13, rcx
    r13 = t224;

    // 0x1401c056e: add r13, rsi
    r13 = v6224;

    // 0x1401c057b: add r15, r13
    r15 = t225;

    // 0x1401c0582: add r15, rdi
    r15 = v6242;

    // 0x1401c0597: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4852;

    // 0x1401c059b: mov rax, qword ptr [rbp - 0x70]
    rax = v5575;

    // 0x1401c059f: or rcx, rax
    rcx = v6268;

    // 0x1401c05a2: or rcx, r10
    rcx = v6272;

    // 0x1401c05a5: or r10, rax
    r10 = v6270;

    // 0x1401c05a8: mov rax, qword ptr [rbp - 0x10]
    rax = v5112;

    // 0x1401c05ac: or rax, qword ptr [rbp - 0x20]
    rax = v5155;

    // 0x1401c05c5: mov rbx, rax
    rbx = v6295;

    // 0x1401c05d6: add r9, rdi
    r9 = v6329;

    // 0x1401c05dd: sub rdi, r9
    rdi = v6312;

    // 0x1401c05ea: add rsi, rdi
    rsi = v6351;

    // 0x1401c05ed: mov rax, qword ptr [rbp - 0x30]
    rax = v5919;

    // 0x1401c05f5: sub rdi, rsi
    rdi = v6343;

    // 0x1401c0602: add r10, rdi
    r10 = v6375;

    // 0x1401c0605: or rcx, rbx
    rcx = v6279;

    // 0x1401c0608: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3100;

    // 0x1401c060c: mov r12, qword ptr [rbp - 0x60]
    r12 = v3774;

    // 0x1401c0610: sub rdi, r12
    rdi = t226;

    // 0x1401c0613: imul rdi, rcx
    rdi = t227;

    // 0x1401c0617: mov r14, qword ptr [rbp - 0x40]
    r14 = v4295;

    // 0x1401c061b: sub r14, rdi
    r14 = t228;

    // 0x1401c0622: sub r8, r12
    r8 = t229;

    // 0x1401c0625: sub r8, rdi
    r8 = t230;

    // 0x1401c0628: mov rbx, rdi
    rbx = v6404;

    // 0x1401c062b: sub r8, r14
    r8 = v6430;

    // 0x1401c063a: or r11, rax
    r11 = v6361;

    // 0x1401c064e: mov rax, qword ptr [rbp - 0x18]
    rax = v4943;

    // 0x1401c0652: imul rax, rcx
    rax = t231;

    // 0x1401c0656: mov r13, qword ptr [rbp - 8]
    r13 = v6057;

    // 0x1401c065a: sub r13, rax
    r13 = t232;

    // 0x1401c0661: add rax, rdi
    rax = v6479;

    // 0x1401c0664: add rax, r13
    rax = v6497;

    // 0x1401c0667: mov r13, qword ptr [rbp - 0x58]
    r13 = v3476;

    // 0x1401c0673: or r11, rcx
    r11 = v6385;

    // 0x1401c0676: mov rax, qword ptr [rbp - 0x78]
    rax = v4819;

    // 0x1401c067a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4821;

    // 0x1401c0681: sub rax, rcx
    rax = t233;

    // 0x1401c0684: imul rax, r11
    rax = t234;

    // 0x1401c0688: add rax, rcx
    rax = t235;

    // 0x1401c068f: add rbx, r12
    rbx = t236;

    // 0x1401c0692: add rbx, r14
    rbx = v6579;

    // 0x1401c0695: add r8, rbx
    r8 = v6587;

    // 0x1401c069f: imul r11, qword ptr [rbp - 0x98]
    r11 = t237;

    // 0x1401c06a7: add r11, rdi
    r11 = v6614;

    // 0x1401c06bf: add rdi, rdx
    rdi = v6639;

    // 0x1401c06c9: mov r12, r13
    r12 = v6513;

    // 0x1401c06d6: add rcx, qword ptr [rbp - 0x80]
    rcx = t238;

    // 0x1401c06df: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3728;

    // 0x1401c06e6: mov rax, qword ptr [rbp - 0x28]
    rax = v4806;

    // 0x1401c06fa: add rdx, rcx
    rdx = v6696;

    // 0x1401c0713: add rcx, rdi
    rcx = v6682;

    // 0x1401c0716: add rcx, r9
    rcx = v6729;

    // 0x1401c0719: add rcx, rsi
    rcx = v6737;

    // 0x1401c071c: add rcx, r10
    rcx = v6745;

    // 0x1401c072c: add rax, r15
    rax = t239;

    // 0x1401c0736: pop rbp
    rbp = v2057;

    // 0x1403ecc10: mov rsp, r12
    rsp = v6666;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6505;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6560;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6595;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6618;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ecc20: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t240;
    *(uint8_t*)0x7fff001fee4e = t241;
    *(uint8_t*)0x7fff001fee4d = t242;
    *(uint8_t*)0x7fff001fee4c = t243;
    *(uint8_t*)0x7fff001fee4b = t244;
    *(uint8_t*)0x7fff001fee4a = t245;
    *(uint8_t*)0x7fff001fee49 = t246;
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
    *(uint8_t*)0x7fff001fee77 = t247;
    *(uint8_t*)0x7fff001fee76 = t248;
    *(uint8_t*)0x7fff001fee75 = t249;
    *(uint8_t*)0x7fff001fee74 = t250;
    *(uint8_t*)0x7fff001fee73 = t251;
    *(uint8_t*)0x7fff001fee72 = t252;
    *(uint8_t*)0x7fff001fee71 = t253;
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
    *(uint8_t*)0x7fff001fee97 = t254;
    *(uint8_t*)0x7fff001fee96 = t255;
    *(uint8_t*)0x7fff001fee95 = t256;
    *(uint8_t*)0x7fff001fee94 = t257;
    *(uint8_t*)0x7fff001fee93 = t258;
    *(uint8_t*)0x7fff001fee92 = t259;
    *(uint8_t*)0x7fff001fee91 = t260;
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
    *(uint8_t*)0x7fff001feecf = t261;
    *(uint8_t*)0x7fff001feece = t262;
    *(uint8_t*)0x7fff001feecd = t263;
    *(uint8_t*)0x7fff001feecc = t264;
    *(uint8_t*)0x7fff001feecb = t265;
    *(uint8_t*)0x7fff001feeca = t266;
    *(uint8_t*)0x7fff001feec9 = t267;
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
    *(uint8_t*)0x7fff001fee27 = t268;
    *(uint8_t*)0x7fff001fee26 = t269;
    *(uint8_t*)0x7fff001fee25 = t270;
    *(uint8_t*)0x7fff001fee24 = t271;
    *(uint8_t*)0x7fff001fee23 = t272;
    *(uint8_t*)0x7fff001fee22 = t273;
    *(uint8_t*)0x7fff001fee21 = t274;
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
    *(uint8_t*)0x7fff001fef2f = t275;
    *(uint8_t*)0x7fff001fef2e = t276;
    *(uint8_t*)0x7fff001fef2d = t277;
    *(uint8_t*)0x7fff001fef2c = t278;
    *(uint8_t*)0x7fff001fef2b = t279;
    *(uint8_t*)0x7fff001fef2a = t280;
    *(uint8_t*)0x7fff001fef29 = t281;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t282;
    *(uint8_t*)0x7fff001fef3e = t283;
    *(uint8_t*)0x7fff001fef3d = t284;
    *(uint8_t*)0x7fff001fef3c = t285;
    *(uint8_t*)0x7fff001fef3b = t286;
    *(uint8_t*)0x7fff001fef3a = t287;
    *(uint8_t*)0x7fff001fef39 = t288;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t289;
    *(uint8_t*)0x7fff001fef46 = t290;
    *(uint8_t*)0x7fff001fef45 = t291;
    *(uint8_t*)0x7fff001fef44 = t292;
    *(uint8_t*)0x7fff001fef43 = t293;
    *(uint8_t*)0x7fff001fef42 = t294;
    *(uint8_t*)0x7fff001fef41 = t295;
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
    *(uint8_t*)0x7fff001fef67 = t296;
    *(uint8_t*)0x7fff001fef66 = t297;
    *(uint8_t*)0x7fff001fef65 = t298;
    *(uint8_t*)0x7fff001fef64 = t299;
    *(uint8_t*)0x7fff001fef63 = t300;
    *(uint8_t*)0x7fff001fef62 = t301;
    *(uint8_t*)0x7fff001fef61 = t302;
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
    *(uint8_t*)0x7fff001fef97 = t303;
    *(uint8_t*)0x7fff001fef96 = t304;
    *(uint8_t*)0x7fff001fef95 = t305;
    *(uint8_t*)0x7fff001fef94 = t306;
    *(uint8_t*)0x7fff001fef93 = t307;
    *(uint8_t*)0x7fff001fef92 = t308;
    *(uint8_t*)0x7fff001fef91 = t309;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t310;
    *(uint8_t*)0x7fff001fef9e = t311;
    *(uint8_t*)0x7fff001fef9d = t312;
    *(uint8_t*)0x7fff001fef9c = t313;
    *(uint8_t*)0x7fff001fef9b = t314;
    *(uint8_t*)0x7fff001fef9a = t315;
    *(uint8_t*)0x7fff001fef99 = t316;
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
    *(uint8_t*)0x7fff001fefb7 = t317;
    *(uint8_t*)0x7fff001fefb6 = t318;
    *(uint8_t*)0x7fff001fefb5 = t319;
    *(uint8_t*)0x7fff001fefb4 = t320;
    *(uint8_t*)0x7fff001fefb3 = t321;
    *(uint8_t*)0x7fff001fefb2 = t322;
    *(uint8_t*)0x7fff001fefb1 = t323;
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

    // 0x1403956d5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14232c092: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14232c0a3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1401bfb3a: push rbp
    *(uint8_t*)0x7fff001fee37 = t296;
    *(uint8_t*)0x7fff001fee36 = t297;
    *(uint8_t*)0x7fff001fee35 = t298;
    *(uint8_t*)0x7fff001fee34 = t299;
    *(uint8_t*)0x7fff001fee33 = t300;
    *(uint8_t*)0x7fff001fee32 = t301;
    *(uint8_t*)0x7fff001fee31 = t302;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1401bfb66: cmp r10, rax
    *(bytes<0>*)<sym> = 0xea7ab331027f41a4;

    // 0x1401bfb6d: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2820;

    // 0x1401bfba6: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xda76ef33f9475ba8;

    // 0x1401bfbb0: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2886;

    // 0x1401bfbcf: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x1401bfbeb: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401bfc24: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x3c;
    *(uint8_t*)0x7fff001fede6 = 0xbd;
    *(uint8_t*)0x7fff001fede5 = 0x2b;
    *(uint8_t*)0x7fff001fede4 = 0xf2;
    *(uint8_t*)0x7fff001fede3 = 0x9f;
    *(uint8_t*)0x7fff001fede2 = 0x23;
    *(uint8_t*)0x7fff001fede1 = 0xa2;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1401bfc28: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xab392f7bd928c6c4;

    // 0x1401bfc32: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3085;

    // 0x1401bfc6e: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3100;

    // 0x1401bfc8a: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2947;

    // 0x1401bfcaf: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3248;

    // 0x1401bfcd0: lea ecx, [rax + rdi]
    *(bytes<0>*)<sym> = t324;

    // 0x1401bfcfa: and r11d, ebx
    *(bytes<0>*)<sym> = t325;

    // 0x1401bfcfd: and ecx, ebx
    *(bytes<0>*)<sym> = t325;

    // 0x1401bfd13: add esi, r14d
    *(bytes<0>*)<sym> = t326;

    // 0x1401bfd19: cmp r9d, r11d
    *(bytes<0>*)<sym> = t327;

    // 0x1401bfd23: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401bfd2a: add esi, r15d
    *(bytes<0>*)<sym> = t328;

    // 0x1401bfd33: and r12d, ebx
    *(bytes<0>*)<sym> = t329;

    // 0x1401bfd3c: and ebx, esi
    *(bytes<0>*)<sym> = t330;

    // 0x1401bfd65: cmp r13d, r12d
    *(bytes<0>*)<sym> = t331;

    // 0x1401bfd6c: add r14d, r15d
    *(bytes<0>*)<sym> = t332;

    // 0x1401bfd71: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t333;

    // 0x1401bfd7b: and eax, r15d
    *(bytes<0>*)<sym> = t334;

    // 0x1401bfd7e: or eax, esi
    *(bytes<0>*)<sym> = t335;

    // 0x1401bfd82: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401bfd91: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401bfda2: add r11d, edx
    *(bytes<0>*)<sym> = t336;

    // 0x1401bfda5: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v3476;

    // 0x1401bfdb0: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3728;

    // 0x1401bfdb7: add r11d, eax
    *(bytes<0>*)<sym> = t337;

    // 0x1401bfdd1: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t338;
    *(uint8_t*)0x7fff001fedd6 = t339;
    *(uint8_t*)0x7fff001fedd5 = t340;
    *(uint8_t*)0x7fff001fedd4 = t341;
    *(uint8_t*)0x7fff001fedd3 = t342;
    *(uint8_t*)0x7fff001fedd2 = t343;
    *(uint8_t*)0x7fff001fedd1 = t344;
    *(uint64_t*)0x7fff001fedd0 = v3774;

    // 0x1401bfdf6: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t345;
    *(uint8_t*)0x7fff001fee2e = t346;
    *(uint8_t*)0x7fff001fee2d = t347;
    *(uint8_t*)0x7fff001fee2c = t348;
    *(uint8_t*)0x7fff001fee2b = t349;
    *(uint8_t*)0x7fff001fee2a = t350;
    *(uint8_t*)0x7fff001fee29 = t351;
    *(uint64_t*)0x7fff001fee28 = v3819;

    // 0x1401bfe10: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t352;
    *(uint8_t*)0x7fff001fee1e = t353;
    *(uint8_t*)0x7fff001fee1d = t354;
    *(uint8_t*)0x7fff001fee1c = t355;
    *(uint8_t*)0x7fff001fee1b = t356;
    *(uint8_t*)0x7fff001fee1a = t357;
    *(uint8_t*)0x7fff001fee19 = t358;
    *(uint64_t*)0x7fff001fee18 = v3851;

    // 0x1401bfe93: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4021;

    // 0x1401bfea4: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4038;

    // 0x1401bfed2: cmp rdx, rdi
    *(bytes<0>*)<sym> = v3920;

    // 0x1401bfee4: cmp r11, rdi
    *(bytes<0>*)<sym> = v3977;

    // 0x1401bff00: cmp rbx, qword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = v4056;

    // 0x1401bff17: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401bff24: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v4275;

    // 0x1401bff32: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t359;
    *(uint8_t*)0x7fff001fedf6 = t360;
    *(uint8_t*)0x7fff001fedf5 = t361;
    *(uint8_t*)0x7fff001fedf4 = t362;
    *(uint8_t*)0x7fff001fedf3 = t363;
    *(uint8_t*)0x7fff001fedf2 = t364;
    *(uint8_t*)0x7fff001fedf1 = t365;
    *(uint64_t*)0x7fff001fedf0 = v4295;

    // 0x1401c0047: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xb1;
    *(uint8_t*)0x7fff001feda6 = 0x7f;
    *(uint8_t*)0x7fff001feda5 = 0x89;
    *(uint8_t*)0x7fff001feda4 = 0x6a;
    *(uint8_t*)0x7fff001feda3 = 0x66;
    *(uint8_t*)0x7fff001feda2 = 0x4;
    *(uint8_t*)0x7fff001feda1 = 0xf7;
    *(uint64_t*)0x7fff001feda0 = v4607;

    // 0x1401c005b: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v4627;

    // 0x1401c0069: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t366;
    *(uint8_t*)0x7fff001fed9e = t367;
    *(uint8_t*)0x7fff001fed9d = t368;
    *(uint8_t*)0x7fff001fed9c = t369;
    *(uint8_t*)0x7fff001fed9b = t370;
    *(uint8_t*)0x7fff001fed9a = t371;
    *(uint8_t*)0x7fff001fed99 = t372;
    *(uint64_t*)0x7fff001fed98 = v4648;

    // 0x1401c00b0: cmp r9, rcx
    *(bytes<0>*)<sym> = t373;

    // 0x1401c00ec: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0xbc;
    *(uint8_t*)0x7fff001fee0e = 0x6a;
    *(uint8_t*)0x7fff001fee0d = 0xe8;
    *(uint8_t*)0x7fff001fee0c = 0x9a;
    *(uint8_t*)0x7fff001fee0b = 0x1;
    *(uint8_t*)0x7fff001fee0a = 0x8;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4806;

    // 0x1401c00fb: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t374;
    *(uint8_t*)0x7fff001fedae = t375;
    *(uint8_t*)0x7fff001fedad = t376;
    *(uint8_t*)0x7fff001fedac = t377;
    *(uint8_t*)0x7fff001fedab = t378;
    *(uint8_t*)0x7fff001fedaa = t379;
    *(uint8_t*)0x7fff001feda9 = t380;
    *(uint64_t*)0x7fff001feda8 = v4821;

    // 0x1401c0117: mov qword ptr [rcx + r14], rdx
    *(uint8_t*)0x7fff001ff00f = t381;
    *(uint8_t*)0x7fff001ff00e = t382;
    *(uint8_t*)0x7fff001ff00d = t383;
    *(uint8_t*)0x7fff001ff00c = t384;
    *(uint8_t*)0x7fff001ff00b = t385;
    *(uint8_t*)0x7fff001ff00a = t386;
    *(uint8_t*)0x7fff001ff009 = t387;
    *(uint64_t*)0x7fff001ff008 = v4382;

    // 0x1401c011b: and r15d, ebx
    *(bytes<0>*)<sym> = t388;

    // 0x1401c011e: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t389;
    *(uint8_t*)0x7fff001fedce = t390;
    *(uint8_t*)0x7fff001fedcd = t391;
    *(uint8_t*)0x7fff001fedcc = t392;
    *(uint8_t*)0x7fff001fedcb = t393;
    *(uint8_t*)0x7fff001fedca = t394;
    *(uint8_t*)0x7fff001fedc9 = t395;
    *(uint64_t*)0x7fff001fedc8 = v4852;

    // 0x1401c01b4: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t396;
    *(uint8_t*)0x7fff001fee1e = t397;
    *(uint8_t*)0x7fff001fee1d = t398;
    *(uint8_t*)0x7fff001fee1c = t399;
    *(uint8_t*)0x7fff001fee1b = t400;
    *(uint8_t*)0x7fff001fee1a = t401;
    *(uint8_t*)0x7fff001fee19 = t402;
    *(uint64_t*)0x7fff001fee18 = v4943;

    // 0x1401c01f8: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5112;

    // 0x1401c021e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5155;

    // 0x1401c0251: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t403;
    *(uint8_t*)0x7fff001fedb6 = t404;
    *(uint8_t*)0x7fff001fedb5 = t405;
    *(uint8_t*)0x7fff001fedb4 = t406;
    *(uint8_t*)0x7fff001fedb3 = t407;
    *(uint8_t*)0x7fff001fedb2 = t408;
    *(uint8_t*)0x7fff001fedb1 = t409;
    *(uint64_t*)0x7fff001fedb0 = v5226;

    // 0x1401c0316: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t410;
    *(uint8_t*)0x7fff001fedbe = t411;
    *(uint8_t*)0x7fff001fedbd = t412;
    *(uint8_t*)0x7fff001fedbc = t413;
    *(uint8_t*)0x7fff001fedbb = t414;
    *(uint8_t*)0x7fff001fedba = t415;
    *(uint8_t*)0x7fff001fedb9 = t416;
    *(uint64_t*)0x7fff001fedb8 = v4819;

    // 0x1401c0373: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5575;

    // 0x1401c0492: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5919;

    // 0x1401c04df: cmp rdi, rcx
    *(bytes<0>*)<sym> = t417;

    // 0x1401c04f0: add qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t396;
    *(uint8_t*)0x7fff001fee1e = t397;
    *(uint8_t*)0x7fff001fee1d = t398;
    *(uint8_t*)0x7fff001fee1c = t399;
    *(uint8_t*)0x7fff001fee1b = t400;
    *(uint8_t*)0x7fff001fee1a = t401;
    *(uint8_t*)0x7fff001fee19 = t402;
    *(uint64_t*)0x7fff001fee18 = v4943;

    // 0x1401c04f7: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t418;
    *(uint8_t*)0x7fff001fee2e = t419;
    *(uint8_t*)0x7fff001fee2d = t420;
    *(uint8_t*)0x7fff001fee2c = t421;
    *(uint8_t*)0x7fff001fee2b = t422;
    *(uint8_t*)0x7fff001fee2a = t423;
    *(uint8_t*)0x7fff001fee29 = t424;
    *(uint64_t*)0x7fff001fee28 = v6057;

    // 0x1401c0534: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x11;
    *(uint8_t*)0x7fff001fedfe = 0x27;
    *(uint8_t*)0x7fff001fedfd = 0x3d;
    *(uint8_t*)0x7fff001fedfc = 0xa1;
    *(uint8_t*)0x7fff001fedfb = 0x3e;
    *(uint8_t*)0x7fff001fedfa = 0x89;
    *(uint8_t*)0x7fff001fedf9 = 0x9c;
    *(uint64_t*)0x7fff001fedf8 = v6134;

    // 0x1401c05c8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6295;

    // 0x1401c066b: mov qword ptr [r13], r15
    *(uint8_t*)0x7fff001fee47 = t425;
    *(uint8_t*)0x7fff001fee46 = t426;
    *(uint8_t*)0x7fff001fee45 = t427;
    *(uint8_t*)0x7fff001fee44 = t428;
    *(uint8_t*)0x7fff001fee43 = t429;
    *(uint8_t*)0x7fff001fee42 = t430;
    *(uint8_t*)0x7fff001fee41 = t431;
    *(uint64_t*)0x7fff001fee40 = v6254;

    // 0x1401c066f: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t432;
    *(uint8_t*)0x7fff001fee4e = t433;
    *(uint8_t*)0x7fff001fee4d = t434;
    *(uint8_t*)0x7fff001fee4c = t435;
    *(uint8_t*)0x7fff001fee4b = t436;
    *(uint8_t*)0x7fff001fee4a = t437;
    *(uint8_t*)0x7fff001fee49 = t438;
    *(uint64_t*)0x7fff001fee48 = v6505;

    // 0x1401c068b: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t439;
    *(uint8_t*)0x7fff001fee76 = t440;
    *(uint8_t*)0x7fff001fee75 = t441;
    *(uint8_t*)0x7fff001fee74 = t442;
    *(uint8_t*)0x7fff001fee73 = t443;
    *(uint8_t*)0x7fff001fee72 = t444;
    *(uint8_t*)0x7fff001fee71 = t445;
    *(uint64_t*)0x7fff001fee70 = v6560;

    // 0x1401c0698: mov qword ptr [r13 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t446;
    *(uint8_t*)0x7fff001fef36 = t447;
    *(uint8_t*)0x7fff001fef35 = t448;
    *(uint8_t*)0x7fff001fef34 = t449;
    *(uint8_t*)0x7fff001fef33 = t450;
    *(uint8_t*)0x7fff001fef32 = t451;
    *(uint8_t*)0x7fff001fef31 = t452;
    *(uint64_t*)0x7fff001fef30 = v6595;

    // 0x1401c06aa: mov qword ptr [r13 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t453;
    *(uint8_t*)0x7fff001fefb6 = t454;
    *(uint8_t*)0x7fff001fefb5 = t455;
    *(uint8_t*)0x7fff001fefb4 = t456;
    *(uint8_t*)0x7fff001fefb3 = t457;
    *(uint8_t*)0x7fff001fefb2 = t458;
    *(uint8_t*)0x7fff001fefb1 = t459;
    *(uint64_t*)0x7fff001fefb0 = v6618;

    // 0x1401c06c2: mov qword ptr [r13 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0x9b;
    *(uint8_t*)0x7fff001fefde = 0xa;
    *(uint8_t*)0x7fff001fefdd = 0xec;
    *(uint8_t*)0x7fff001fefdc = 0x2e;
    *(uint8_t*)0x7fff001fefdb = 0x83;
    *(uint8_t*)0x7fff001fefda = 0xac;
    *(uint8_t*)0x7fff001fefd9 = 0x4b;
    *(uint64_t*)0x7fff001fefd8 = v6647;

    // 0x1401c06fd: mov qword ptr [r13 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3f;
    *(uint8_t*)0x7fff001fefe1 = 0xa3;
    *(uint64_t*)0x7fff001fefe0 = v6704;

    // 0x1403ecc13: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xcc;
    *(uint64_t*)0x7fff001fee38 = 0x1403ecc18;

    // 0x1403ecc20: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xcc;
    *(uint64_t*)0x7fff001feff8 = 0x1403ecc24;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;
```
