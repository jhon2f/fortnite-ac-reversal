# Devirtualized pseudocode — chain driver_14045c125

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045c125` |
| seed | `0x2414fc05f535c58b` |
| insns_emulated | `4000` |
| expected_insns | `853` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12e77a03e007cd3a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 848 |
| raw mem_writes | 7194 |
| stmts after lifting | 8042 |
| constant-only writes before fold | 7183 |
| constant-only writes after fold  | 7183 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 6604 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x18f277c4f902b6a5
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x12e77a03e007cd3c
```

## CSE common sub-expressions

```
    t1 = (v3139 & v3137)
    t2 = (v3141 + v3141)
    t3 = (v3156 - v3148)
    t4 = (v3158 + v3187)
    t5 = (v3189 & v3202)
    t6 = (v3137 >> 0x26)
    t7 = (v3222 >> 0x25)
    t8 = zext<?>(v3242)
    t9 = (v3211 + v3187)
   t10 = (v3250 & v3202)
   t11 = zext<?>(v3273)
   t12 = zext<?>(v3290)
   t13 = zext<?>(v3496)
   t14 = (v3497 << 0x26)
   t15 = (v3505 | v3204)
   t16 = (v3512 >> 0x1d)
   t17 = (v3594 | v3189)
   t18 = (v3603 + v3158)
   t19 = (v3605 - v3596)
   t20 = (v3613 & v3629)
   t21 = concat(0x0, (((~(v3647) & ~(v3651)) == 1) ? 0x1 : 0x0))
   t22 = (v3615 & v3629)
   t23 = zext<?>(v3670)
   t24 = (v3671 << 0x26)
   t25 = (v3679 | v3655)
   t26 = (v3902 ^ v3900)
   t27 = (v3904 * v3900)
   t28 = (v3915 >> 0x3c)
   t29 = (v3924 >> 0x20)
   t30 = (v3926 >> (zext<64>(extract<7:0>(v3917)) & 0x3f))
   t31 = (v3942 ^ v3940)
   t32 = (v3944 * v3940)
   t33 = (v3955 >> 0x3c)
   t34 = (v3964 >> 0x20)
   t35 = (v3966 >> (zext<64>(extract<7:0>(v3957)) & 0x3f))
   t36 = (v3933 ^ v3911)
   t37 = (v3980 * v3900)
   t38 = (v3973 ^ v3951)
   t39 = (v3991 * v3940)
   t40 = (v3987 ^ v3998)
   t41 = (v4009 + v4002)
   t42 = (v4021 ^ v4019)
   t43 = (v4023 * v4019)
   t44 = (v4034 >> 0x3c)
   t45 = (v4043 >> 0x20)
   t46 = (v4045 >> (zext<64>(extract<7:0>(v4036)) & 0x3f))
   t47 = (v4052 ^ v4030)
   t48 = (v4059 * v4019)
   t49 = (v4066 ^ v3998)
   t50 = (v4077 ^ v4070)
   t51 = (v4088 ^ v4086)
   t52 = (v4101 * v4086)
   t53 = (v4112 >> 0x3c)
   t54 = (v4121 >> 0x20)
   t55 = (v4123 >> (zext<64>(extract<7:0>(v4114)) & 0x3f))
   t56 = (v4130 ^ v4108)
   t57 = (v4137 * v4086)
   t58 = (v4144 ^ v3998)
   t59 = (v4155 ^ v4148)
   t60 = (v4157 | v4079)
   t61 = concat(0x0, ((v4176 == 1) ? 0x1 : 0x0))
   t62 = (v3403 ^ v4180)
   t63 = (v4182 * v4180)
   t64 = (v4193 >> 0x3c)
   t65 = (v4202 >> 0x20)
   t66 = (v4204 >> (zext<64>(extract<7:0>(v4195)) & 0x3f))
   t67 = (v4211 ^ v4189)
   t68 = (v4218 * v4180)
   t69 = (v4225 ^ v3998)
   t70 = concat(0x0, ((v4251 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v4255)
   t72 = (v4256 * v4011)
   t73 = (v4584 - v4263)
   t74 = (v4586 + 0xd56fa)
   t75 = (v4602 + v4263)
   t76 = (v4704 - v4711)
   t77 = (v4727 + v4719)
   t78 = (v4739 ^ v4737)
   t79 = (v4741 * v4737)
   t80 = (v4752 >> 0x3c)
   t81 = (v4761 >> 0x20)
   t82 = (v4763 >> (zext<64>(extract<7:0>(v4754)) & 0x3f))
   t83 = (v4779 ^ v4777)
   t84 = (v4781 * v4777)
   t85 = (v4792 >> 0x3c)
   t86 = (v4801 >> 0x20)
   t87 = (v4803 >> (zext<64>(extract<7:0>(v4794)) & 0x3f))
   t88 = (v4770 ^ v4748)
   t89 = (v4817 * v4737)
   t90 = (v4810 ^ v4788)
   t91 = (v4828 * v4777)
   t92 = (v4835 ^ v4824)
   t93 = (v4846 ^ v4839)
   t94 = (v4857 ^ v4855)
   t95 = (v4859 * v4855)
   t96 = (v4870 >> 0x3c)
   t97 = (v4879 >> 0x20)
   t98 = (v4881 >> (zext<64>(extract<7:0>(v4872)) & 0x3f))
   t99 = (v4888 ^ v4866)
  t100 = (v4895 * v4855)
  t101 = (v4902 ^ v4824)
  t102 = (v4913 ^ v4906)
  t103 = (v4915 | v4848)
  t104 = (v3388 ^ v4929)
  t105 = (v4931 * v4929)
  t106 = (v4942 >> 0x3c)
  t107 = (v4951 >> 0x20)
  t108 = (v4953 >> (zext<64>(extract<7:0>(v4944)) & 0x3f))
  t109 = (v4960 ^ v4938)
  t110 = (v4967 * v4929)
  t111 = (v4974 ^ v4824)
  t112 = (v4985 ^ v4978)
  t113 = (v4987 | v4922)
  t114 = concat(0x0, ((v5003 == 0) ? 0x1 : 0x0))
  t115 = (v5037 - v5009)
  t116 = (v5082 - v5080)
  t117 = (v5104 - v5096)
  t118 = (v5118 ^ v5114)
  t119 = (v5120 * v5114)
  t120 = (v5131 >> 0x3c)
  t121 = (v5140 >> 0x20)
  t122 = (v5142 >> (zext<64>(extract<7:0>(v5133)) & 0x3f))
  t123 = (v5158 ^ v5156)
  t124 = (v5160 * v5156)
  t125 = (v5171 >> 0x3c)
  t126 = (v5180 >> 0x20)
  t127 = (v5182 >> (zext<64>(extract<7:0>(v5173)) & 0x3f))
  t128 = (v5149 ^ v5127)
  t129 = (v5196 * v5114)
  t130 = (v5189 ^ v5167)
  t131 = (v5207 * v5156)
  t132 = (v5203 ^ v5214)
  t133 = (v5225 ^ v5218)
  t134 = (v5236 ^ v5234)
  t135 = (v5238 * v5234)
  t136 = (v5249 >> 0x3c)
  t137 = (v5258 >> 0x20)
  t138 = (v5260 >> (zext<64>(extract<7:0>(v5251)) & 0x3f))
  t139 = (v5267 ^ v5245)
  t140 = (v5274 * v5234)
  t141 = (v5281 ^ v5214)
  t142 = (v5292 ^ v5285)
  t143 = (v5303 ^ v5301)
  t144 = (v5305 * v5301)
  t145 = (v5316 >> 0x3c)
  t146 = (v5325 >> 0x20)
  t147 = (v5327 >> (zext<64>(extract<7:0>(v5318)) & 0x3f))
  t148 = (v5294 | v5227)
  t149 = (v5334 ^ v5312)
  t150 = (v5348 * v5301)
  t151 = (v5355 ^ v5214)
  t152 = (v5366 ^ v5359)
  t153 = (v5368 | v5341)
  t154 = concat(0x0, ((v5437 == 1) ? 0x1 : 0x0))
  t155 = (v5443 ^ v5441)
  t156 = (v5445 * v5441)
  t157 = (v5456 >> 0x3c)
  t158 = (v5465 >> 0x20)
  t159 = (v5467 >> (zext<64>(extract<7:0>(v5458)) & 0x3f))
  t160 = (v5474 ^ v5452)
  t161 = (v5505 * v5441)
  t162 = (v5512 ^ v5214)
  t163 = (v5523 - v5009)
  t164 = (v5557 + v5549)
  t165 = (v5009 + v3310)
  t166 = (v5599 + v5591)
  t167 = (v5799 & v5795)
  t168 = (v5801 + v5801)
  t169 = (v5795 + v5797)
  t170 = (v5816 - v5808)
  t171 = (v5845 & v5843)
  t172 = (v5824 & v5843)
  t173 = (v5861 >> 0x2a)
  t174 = (v5797 >> 0x29)
  t175 = zext<?>(v5877)
  t176 = (v5826 & v5843)
  t177 = concat(0x0, (((~(v5901) & ~(v5905)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v5909)
  t179 = zext<?>(v5938)
  t180 = zext<?>(v5958)
  t181 = zext<?>(v5967)
  t182 = (v5968 << 0x2a)
  t183 = (v5885 - v5983)
  t184 = (v5985 + v5976)
  t185 = (v6016 + v6001)
  t186 = (v6009 - v6018)
  t187 = (v6036 + v6026)
  t188 = (v6060 - v6034)
  t189 = -(v6052)
  t190 = (v6258 + v3349)
  t191 = (v6270 + v6260)
  t192 = (v6303 + v6295)
  t193 = (v6471 * v6473)
  t194 = (v6473 - v6342)
  t195 = -(v6489)
  t196 = (v6475 - v6342)
  t197 = (v6510 + v6342)
  t198 = (v6514 - v6510)
  t199 = (v6479 - v6510)
  t200 = (v6499 + v6489)
  t201 = (v6583 - v6587)
  t202 = (v6597 + v6587)
  t203 = (v6611 * v6609)
  t204 = (v6639 * v6260)
  t205 = (v6647 + v6621)
  t206 = (v6659 - v6585)
  t207 = (v6661 + v6651)
  t208 = (v6613 - v6585)
  t209 = -(v6699)
  t210 = (v6745 + v6737)
  t211 = (v6800 + v5516)
  t212 = (v7033 + v5624)
  t213 = (v7215 * v7213)
  t214 = (v7221 >> 0x20)
  t215 = (v7230 >> 0x3c)
  t216 = (v7223 >> (zext<64>(extract<7:0>(v7232)) & 0x3f))
  t217 = (v7239 ^ v7217)
  t218 = (v7248 * v7213)
  t219 = (v7255 ^ v7209)
  t220 = (v7280 * v7259)
  t221 = -(v7282)
  t222 = (v7298 * v7259)
  t223 = (v7304 ^ v7209)
  t224 = (v7306 ^ v7300)
  t225 = (v7320 * v7259)
  t226 = (v7326 - v7322)
  t227 = extract<63:56>(v2048)
  t228 = extract<55:48>(v2048)
  t229 = extract<47:40>(v2048)
  t230 = extract<39:32>(v2048)
  t231 = extract<31:24>(v2048)
  t232 = extract<23:16>(v2048)
  t233 = extract<15:8>(v2048)
  t234 = extract<63:56>(v2050)
  t235 = extract<55:48>(v2050)
  t236 = extract<47:40>(v2050)
  t237 = extract<39:32>(v2050)
  t238 = extract<31:24>(v2050)
  t239 = extract<23:16>(v2050)
  t240 = extract<15:8>(v2050)
  t241 = extract<63:56>(v2054)
  t242 = extract<55:48>(v2054)
  t243 = extract<47:40>(v2054)
  t244 = extract<39:32>(v2054)
  t245 = extract<31:24>(v2054)
  t246 = extract<23:16>(v2054)
  t247 = extract<15:8>(v2054)
  t248 = extract<63:56>(v2058)
  t249 = extract<55:48>(v2058)
  t250 = extract<47:40>(v2058)
  t251 = extract<39:32>(v2058)
  t252 = extract<31:24>(v2058)
  t253 = extract<23:16>(v2058)
  t254 = extract<15:8>(v2058)
  t255 = extract<63:56>(v2056)
  t256 = extract<55:48>(v2056)
  t257 = extract<47:40>(v2056)
  t258 = extract<39:32>(v2056)
  t259 = extract<31:24>(v2056)
  t260 = extract<23:16>(v2056)
  t261 = extract<15:8>(v2056)
  t262 = extract<63:56>(v2051)
  t263 = extract<55:48>(v2051)
  t264 = extract<47:40>(v2051)
  t265 = extract<39:32>(v2051)
  t266 = extract<31:24>(v2051)
  t267 = extract<23:16>(v2051)
  t268 = extract<15:8>(v2051)
  t269 = extract<63:56>(v2053)
  t270 = extract<55:48>(v2053)
  t271 = extract<47:40>(v2053)
  t272 = extract<39:32>(v2053)
  t273 = extract<31:24>(v2053)
  t274 = extract<23:16>(v2053)
  t275 = extract<15:8>(v2053)
  t276 = extract<63:56>(v2055)
  t277 = extract<55:48>(v2055)
  t278 = extract<47:40>(v2055)
  t279 = extract<39:32>(v2055)
  t280 = extract<31:24>(v2055)
  t281 = extract<23:16>(v2055)
  t282 = extract<15:8>(v2055)
  t283 = extract<63:56>(v2057)
  t284 = extract<55:48>(v2057)
  t285 = extract<47:40>(v2057)
  t286 = extract<39:32>(v2057)
  t287 = extract<31:24>(v2057)
  t288 = extract<23:16>(v2057)
  t289 = extract<15:8>(v2057)
  t290 = extract<63:56>(v2403)
  t291 = extract<55:48>(v2403)
  t292 = extract<47:40>(v2403)
  t293 = extract<39:32>(v2403)
  t294 = extract<31:24>(v2403)
  t295 = extract<23:16>(v2403)
  t296 = extract<15:8>(v2403)
  t297 = extract<63:56>(v2059)
  t298 = extract<55:48>(v2059)
  t299 = extract<47:40>(v2059)
  t300 = extract<39:32>(v2059)
  t301 = extract<31:24>(v2059)
  t302 = extract<23:16>(v2059)
  t303 = extract<15:8>(v2059)
  t304 = extract<63:56>(v2049)
  t305 = extract<55:48>(v2049)
  t306 = extract<47:40>(v2049)
  t307 = extract<39:32>(v2049)
  t308 = extract<31:24>(v2049)
  t309 = extract<23:16>(v2049)
  t310 = extract<15:8>(v2049)
  t311 = extract<63:56>(v3189)
  t312 = extract<55:48>(v3189)
  t313 = extract<47:40>(v3189)
  t314 = extract<39:32>(v3189)
  t315 = extract<31:24>(v3189)
  t316 = extract<23:16>(v3189)
  t317 = extract<15:8>(v3189)
  t318 = extract<63:56>(v3211)
  t319 = extract<55:48>(v3211)
  t320 = extract<47:40>(v3211)
  t321 = extract<39:32>(v3211)
  t322 = extract<31:24>(v3211)
  t323 = extract<23:16>(v3211)
  t324 = extract<15:8>(v3211)
  t325 = (extract<31:0>(v3235) & 0x291b549)
  t326 = (v3258 - v3187)
  t327 = (extract<31:0>(v3213) + zext<?>(v3267))
  t328 = (v3258 - v3204)
  t329 = (v3273 - (v3242 + zext<?>(v3284)))
  t330 = extract<63:56>(v3323)
  t331 = extract<55:48>(v3323)
  t332 = extract<47:40>(v3323)
  t333 = extract<39:32>(v3323)
  t334 = extract<31:24>(v3323)
  t335 = extract<23:16>(v3323)
  t336 = extract<15:8>(v3323)
  t337 = extract<63:56>(v3336)
  t338 = extract<55:48>(v3336)
  t339 = extract<47:40>(v3336)
  t340 = extract<39:32>(v3336)
  t341 = extract<31:24>(v3336)
  t342 = extract<23:16>(v3336)
  t343 = extract<15:8>(v3336)
  t344 = extract<63:56>(v3362)
  t345 = extract<55:48>(v3362)
  t346 = extract<47:40>(v3362)
  t347 = extract<39:32>(v3362)
  t348 = extract<31:24>(v3362)
  t349 = extract<23:16>(v3362)
  t350 = extract<15:8>(v3362)
  t351 = extract<63:56>(v3390)
  t352 = extract<55:48>(v3390)
  t353 = extract<47:40>(v3390)
  t354 = extract<39:32>(v3390)
  t355 = extract<31:24>(v3390)
  t356 = extract<23:16>(v3390)
  t357 = extract<15:8>(v3390)
  t358 = extract<63:56>(v3405)
  t359 = extract<55:48>(v3405)
  t360 = extract<47:40>(v3405)
  t361 = extract<39:32>(v3405)
  t362 = extract<31:24>(v3405)
  t363 = extract<23:16>(v3405)
  t364 = extract<15:8>(v3405)
  t365 = extract<63:56>(v3418)
  t366 = extract<55:48>(v3418)
  t367 = extract<47:40>(v3418)
  t368 = extract<39:32>(v3418)
  t369 = extract<31:24>(v3418)
  t370 = extract<23:16>(v3418)
  t371 = extract<15:8>(v3418)
  t372 = extract<63:56>(v3431)
  t373 = extract<55:48>(v3431)
  t374 = extract<47:40>(v3431)
  t375 = extract<39:32>(v3431)
  t376 = extract<31:24>(v3431)
  t377 = extract<23:16>(v3431)
  t378 = extract<15:8>(v3431)
  t379 = (v3290 + 0x348daa4)
  t380 = extract<63:56>(v3521)
  t381 = extract<55:48>(v3521)
  t382 = extract<47:40>(v3521)
  t383 = extract<39:32>(v3521)
  t384 = extract<31:24>(v3521)
  t385 = extract<23:16>(v3521)
  t386 = extract<15:8>(v3521)
  t387 = (v3204 - v3631)
  t388 = (v3631 - v3655)
  t389 = (extract<31:0>(v3653) - zext<?>(v3664))
  t390 = extract<63:56>(v3686)
  t391 = extract<55:48>(v3686)
  t392 = extract<47:40>(v3686)
  t393 = extract<39:32>(v3686)
  t394 = extract<31:24>(v3686)
  t395 = extract<23:16>(v3686)
  t396 = extract<15:8>(v3686)
  t397 = extract<63:56>(v3403)
  t398 = extract<55:48>(v3403)
  t399 = extract<47:40>(v3403)
  t400 = extract<39:32>(v3403)
  t401 = extract<31:24>(v3403)
  t402 = extract<23:16>(v3403)
  t403 = extract<15:8>(v3403)
  t404 = (v4229 - v4236)
  t405 = (extract<31:0>(v4253) & extract<31:0>(v4178))
  t406 = extract<63:56>(v5624)
  t407 = extract<55:48>(v5624)
  t408 = extract<47:40>(v5624)
  t409 = extract<39:32>(v5624)
  t410 = extract<31:24>(v5624)
  t411 = extract<23:16>(v5624)
  t412 = extract<15:8>(v5624)
  t413 = (extract<31:0>(v5870) & 0x22edfa)
  t414 = (v5885 - v5854)
  t415 = (extract<31:0>(v5907) | v5877)
  t416 = (v5854 - v5847)
  t417 = extract<63:56>(v5632)
  t418 = extract<55:48>(v5632)
  t419 = extract<47:40>(v5632)
  t420 = extract<39:32>(v5632)
  t421 = extract<31:24>(v5632)
  t422 = extract<23:16>(v5632)
  t423 = extract<15:8>(v5632)
  t424 = (extract<31:0>(v5863) + zext<?>(v5919))
  t425 = (v5938 - v5909)
  t426 = (v5958 + 0x1176fd)
  t427 = extract<63:56>(v6120)
  t428 = extract<55:48>(v6120)
  t429 = extract<47:40>(v6120)
  t430 = extract<39:32>(v6120)
  t431 = extract<31:24>(v6120)
  t432 = extract<23:16>(v6120)
  t433 = extract<15:8>(v6120)
  t434 = extract<63:56>(v6564)
  t435 = extract<55:48>(v6564)
  t436 = extract<47:40>(v6564)
  t437 = extract<39:32>(v6564)
  t438 = extract<31:24>(v6564)
  t439 = extract<23:16>(v6564)
  t440 = extract<15:8>(v6564)
  t441 = extract<63:56>(v6759)
  t442 = extract<55:48>(v6759)
  t443 = extract<47:40>(v6759)
  t444 = extract<39:32>(v6759)
  t445 = extract<31:24>(v6759)
  t446 = extract<23:16>(v6759)
  t447 = extract<15:8>(v6759)
  t448 = extract<63:56>(v7087)
  t449 = extract<55:48>(v7087)
  t450 = extract<47:40>(v7087)
  t451 = extract<39:32>(v7087)
  t452 = extract<31:24>(v7087)
  t453 = extract<23:16>(v7087)
  t454 = extract<15:8>(v7087)
  t455 = extract<63:56>(v7095)
  t456 = extract<55:48>(v7095)
  t457 = extract<47:40>(v7095)
  t458 = extract<39:32>(v7095)
  t459 = extract<31:24>(v7095)
  t460 = extract<23:16>(v7095)
  t461 = extract<15:8>(v7095)
  t462 = extract<63:56>(v7127)
  t463 = extract<55:48>(v7127)
  t464 = extract<47:40>(v7127)
  t465 = extract<39:32>(v7127)
  t466 = extract<31:24>(v7127)
  t467 = extract<23:16>(v7127)
  t468 = extract<15:8>(v7127)
  t469 = extract<63:56>(v7125)
  t470 = extract<55:48>(v7125)
  t471 = extract<47:40>(v7125)
  t472 = extract<39:32>(v7125)
  t473 = extract<31:24>(v7125)
  t474 = extract<23:16>(v7125)
  t475 = extract<15:8>(v7125)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142405283: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410680d9: mov rbp, rsp
    rbp = v2809;

    // 0x1410680e3: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1410680ef: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1410680fb: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v2770;

    // 0x14106815a: mov rax, r10
    rax = v2945;

    // 0x141068160: mov rcx, rax
    rcx = v2949;

    // 0x141068177: mov rbx, rsi
    rbx = v2943;

    // 0x141068181: add r11, rdx
    r11 = v2994;

    // 0x1410681a8: add rsi, rcx
    rsi = v3041;

    // 0x1410681bd: mov rdx, rcx
    rdx = v3074;

    // 0x1410681d1: mov rdi, r9
    rdi = v2857;

    // 0x1410681eb: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1410681fd: and rax, rcx
    rax = t1;

    // 0x141068200: add rax, rax
    rax = t2;

    // 0x141068203: mov r15, rcx
    r15 = v3137;

    // 0x141068206: sub r15, rax
    r15 = t3;

    // 0x14106821f: lea r8, [r15 + r14]
    r8 = t4;

    // 0x141068231: and r8, rdx
    r8 = t5;

    // 0x141068234: mov rax, rcx
    rax = v3137;

    // 0x141068237: shr rcx, 0x26
    rcx = t6;

    // 0x14106823b: mov rdi, r12
    rdi = v2673;

    // 0x14106823e: mov r12, rax
    r12 = v3211;

    // 0x141068245: shr r12, 0x25
    r12 = t7;

    // 0x141068249: and r12d, 0x291b549
    r12 = t8;

    // 0x141068250: add rax, r14
    rax = t9;

    // 0x141068253: and rax, rdx
    rax = t10;

    // 0x141068259: adc ecx, 0
    rcx = t11;

    // 0x14106825f: sbb ecx, r12d
    rcx = t12;

    // 0x141068269: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x141068270: mov rax, qword ptr [rdi + 8]
    rax = v2048;

    // 0x14106827b: mov rax, qword ptr [rdi + 0x30]
    rax = v2050;

    // 0x14106828e: mov rax, qword ptr [rdi + 0xe8]
    rax = v2051;

    // 0x14106829c: mov rax, qword ptr [rdi + 0xf0]
    rax = v2406;

    // 0x1410682aa: mov r14, qword ptr [rdi + 0xf8]
    r14 = v2053;

    // 0x1410682b1: mov rax, qword ptr [rdi + 0x100]
    rax = v2055;

    // 0x1410682bc: mov r12, qword ptr [rdi + 0x120]
    r12 = v2057;

    // 0x1410682c3: mov rax, qword ptr [rdi + 0x150]
    rax = v2403;

    // 0x1410682d1: mov rax, qword ptr [rdi + 0x158]
    rax = v2059;

    // 0x1410682df: mov rax, qword ptr [rdi + 0x170]
    rax = v2049;

    // 0x1410682ed: mov rax, qword ptr [rdi + 0x198]
    rax = v2729;

    // 0x1410682fb: mov rax, qword ptr [rdi + 0x1a0]
    rax = v2742;

    // 0x141068324: mov rdi, rcx
    rdi = v3291;

    // 0x141068327: add edi, 0x348daa4
    rdi = t13;

    // 0x14106832d: shl rdi, 0x26
    rdi = t14;

    // 0x141068331: or rdi, r8
    rdi = t15;

    // 0x141068336: shr rdi, cl
    rdi = t16;

    // 0x141068363: mov r11, qword ptr [rbp - 0x48]
    r11 = v2857;

    // 0x141068384: or rax, qword ptr [rbp - 0x10]
    rax = t17;

    // 0x141068392: add rdx, r15
    rdx = t18;

    // 0x141068395: mov rdi, rdx
    rdi = v3605;

    // 0x141068398: sub rdx, rax
    rdx = t19;

    // 0x14106839b: mov r9, qword ptr [rbp - 0x38]
    r9 = v3074;

    // 0x1410683ad: and rdi, rsi
    rdi = t20;

    // 0x1410683b5: seta al
    rax = t21;

    // 0x1410683b8: and rdx, rsi
    rdx = t22;

    // 0x1410683be: sbb eax, 0
    rax = t23;

    // 0x1410683c1: shl rax, 0x26
    rax = t24;

    // 0x1410683c5: or rax, rdx
    rax = t25;

    // 0x1410683d6: mov r13, r11
    r13 = v3567;

    // 0x1410683dc: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2831;

    // 0x141068408: sub rcx, rax
    rcx = v3756;

    // 0x141068418: mov rcx, rsi
    rcx = v3708;

    // 0x14106841e: add rcx, rax
    rcx = v3784;

    // 0x141068425: add rcx, rdx
    rcx = v3792;

    // 0x14106846b: add rcx, rdx
    rcx = v3869;

    // 0x14106847f: mov rdi, r12
    rdi = v3403;

    // 0x141068482: xor rdi, rsi
    rdi = t26;

    // 0x141068485: imul rdi, rsi
    rdi = t27;

    // 0x141068489: mov rcx, rdi
    rcx = v3911;

    // 0x14106848c: shr rcx, 0x3c
    rcx = t28;

    // 0x141068490: mov rax, rdi
    rax = v3911;

    // 0x141068493: shr rax, 0x20
    rax = t29;

    // 0x141068497: shr rax, cl
    rax = t30;

    // 0x1410684a4: mov r10, r12
    r10 = v3403;

    // 0x1410684a7: xor r10, r9
    r10 = t31;

    // 0x1410684aa: imul r10, r9
    r10 = t32;

    // 0x1410684ae: mov rcx, r10
    rcx = v3951;

    // 0x1410684b1: shr rcx, 0x3c
    rcx = t33;

    // 0x1410684b5: mov rdx, r10
    rdx = v3951;

    // 0x1410684b8: shr rdx, 0x20
    rdx = t34;

    // 0x1410684bc: shr rdx, cl
    rdx = t35;

    // 0x1410684bf: xor rax, rdi
    rax = t36;

    // 0x1410684c2: imul rax, rsi
    rax = t37;

    // 0x1410684c6: xor rdx, r10
    rdx = t38;

    // 0x1410684c9: imul rdx, r9
    rdx = t39;

    // 0x1410684cd: xor rax, rdx
    rax = t40;

    // 0x1410684da: add rsi, rax
    rsi = t41;

    // 0x1410684e7: mov rdi, r12
    rdi = v3403;

    // 0x1410684ea: xor rdi, rax
    rdi = t42;

    // 0x1410684ed: imul rdi, rax
    rdi = t43;

    // 0x1410684f1: mov rcx, rdi
    rcx = v4030;

    // 0x1410684f4: shr rcx, 0x3c
    rcx = t44;

    // 0x1410684f8: mov r9, rdi
    r9 = v4030;

    // 0x1410684fb: shr r9, 0x20
    r9 = t45;

    // 0x1410684ff: shr r9, cl
    r9 = t46;

    // 0x141068502: xor r9, rdi
    r9 = t47;

    // 0x141068505: imul r9, rax
    r9 = t48;

    // 0x141068509: xor r9, rdx
    r9 = t49;

    // 0x141068516: xor rdi, r9
    rdi = t50;

    // 0x141068523: mov r9, r12
    r9 = v3403;

    // 0x14106852d: xor r9, rax
    r9 = t51;

    // 0x141068530: imul r9, rax
    r9 = t52;

    // 0x141068534: mov rcx, r9
    rcx = v4108;

    // 0x141068537: shr rcx, 0x3c
    rcx = t53;

    // 0x14106853b: mov r10, r9
    r10 = v4108;

    // 0x14106853e: shr r10, 0x20
    r10 = t54;

    // 0x141068542: shr r10, cl
    r10 = t55;

    // 0x141068545: xor r10, r9
    r10 = t56;

    // 0x141068548: imul r10, rax
    r10 = t57;

    // 0x14106854c: xor r10, rdx
    r10 = t58;

    // 0x141068559: xor rcx, r10
    rcx = t59;

    // 0x14106855e: or rcx, rdi
    rcx = t60;

    // 0x141068561: sete al
    rax = t61;

    // 0x14106856e: xor r12, rdi
    r12 = t62;

    // 0x141068571: imul r12, rdi
    r12 = t63;

    // 0x141068575: mov rcx, r12
    rcx = v4189;

    // 0x141068578: shr rcx, 0x3c
    rcx = t64;

    // 0x14106857c: mov r10, r12
    r10 = v4189;

    // 0x14106857f: shr r10, 0x20
    r10 = t65;

    // 0x141068583: shr r10, cl
    r10 = t66;

    // 0x141068586: xor r10, r12
    r10 = t67;

    // 0x141068589: imul r10, rdi
    r10 = t68;

    // 0x14106858d: xor r10, rdx
    r10 = t69;

    // 0x14106859f: sete dl
    rdx = t70;

    // 0x1410685a2: and edx, eax
    rdx = t71;

    // 0x1410685a4: imul rdx, rsi
    rdx = t72;

    // 0x1410685b2: mov r8, qword ptr [rbp - 0x50]
    r8 = v3349;

    // 0x1410685b6: mov rdi, r8
    rdi = v4269;

    // 0x1410685c0: mov rcx, rdi
    rcx = v4280;

    // 0x1410685c7: mov rax, rdi
    rax = v4280;

    // 0x1410685de: mov r10, r8
    r10 = v4269;

    // 0x1410685e8: mov rcx, r10
    rcx = v4327;

    // 0x1410685ef: mov r9, r10
    r9 = v4327;

    // 0x141068611: mov rdi, r8
    rdi = v4269;

    // 0x14106861b: mov rcx, rdi
    rcx = v4389;

    // 0x141068622: mov r10, rdi
    r10 = v4389;

    // 0x141068639: mov r15, rcx
    r15 = v4420;

    // 0x14106865a: mov r11, rax
    r11 = v4460;

    // 0x14106866e: mov rsi, r8
    rsi = v4269;

    // 0x141068671: mov r10, r8
    r10 = v4269;

    // 0x14106867b: mov rcx, rsi
    rcx = v4493;

    // 0x141068682: mov rdi, rsi
    rdi = v4493;

    // 0x1410686a3: mov rdi, rax
    rdi = v4542;

    // 0x1410686c3: sub rsi, rdx
    rsi = t73;

    // 0x1410686c6: add rsi, 0xd56fa
    rsi = t74;

    // 0x1410686cd: imul rsi, rax
    rsi = v4594;

    // 0x1410686d1: mov rax, r11
    rax = v4467;

    // 0x1410686df: mov r8, rcx
    r8 = v4629;

    // 0x1410686ec: mov rdi, r10
    rdi = v4484;

    // 0x1410686f6: mov rcx, rdi
    rcx = v4644;

    // 0x1410686fd: mov r15, rdi
    r15 = v4644;

    // 0x14106870a: mov r10, r8
    r10 = v4673;

    // 0x14106871b: add rsi, rdx
    rsi = t75;

    // 0x14106871e: sub r15, rsi
    r15 = t76;

    // 0x14106872b: add r8, r15
    r8 = t77;

    // 0x141068738: mov r9, r14
    r9 = v3388;

    // 0x14106873b: xor r9, rdi
    r9 = t78;

    // 0x14106873e: imul r9, rdi
    r9 = t79;

    // 0x141068742: mov rcx, r9
    rcx = v4748;

    // 0x141068745: shr rcx, 0x3c
    rcx = t80;

    // 0x141068749: mov rax, r9
    rax = v4748;

    // 0x14106874c: shr rax, 0x20
    rax = t81;

    // 0x141068750: shr rax, cl
    rax = t82;

    // 0x14106875d: mov r12, r14
    r12 = v3388;

    // 0x141068760: xor r12, r15
    r12 = t83;

    // 0x141068763: imul r12, r15
    r12 = t84;

    // 0x141068767: mov rcx, r12
    rcx = v4788;

    // 0x14106876a: shr rcx, 0x3c
    rcx = t85;

    // 0x14106876e: mov r13, r12
    r13 = v4788;

    // 0x141068771: shr r13, 0x20
    r13 = t86;

    // 0x141068775: shr r13, cl
    r13 = t87;

    // 0x141068778: xor rax, r9
    rax = t88;

    // 0x14106877b: imul rax, rdi
    rax = t89;

    // 0x14106877f: xor r13, r12
    r13 = t90;

    // 0x141068782: imul r13, r15
    r13 = t91;

    // 0x141068786: xor r13, rax
    r13 = t92;

    // 0x141068793: xor r9, r13
    r9 = t93;

    // 0x1410687a0: mov r15, r14
    r15 = v3388;

    // 0x1410687a3: xor r15, rdi
    r15 = t94;

    // 0x1410687a6: imul r15, rdi
    r15 = t95;

    // 0x1410687aa: mov rcx, r15
    rcx = v4866;

    // 0x1410687ad: shr rcx, 0x3c
    rcx = t96;

    // 0x1410687b1: mov r12, r15
    r12 = v4866;

    // 0x1410687b4: shr r12, 0x20
    r12 = t97;

    // 0x1410687b8: shr r12, cl
    r12 = t98;

    // 0x1410687bb: xor r12, r15
    r12 = t99;

    // 0x1410687be: imul r12, rdi
    r12 = t100;

    // 0x1410687c2: xor r12, rax
    r12 = t101;

    // 0x1410687cf: xor rdi, r12
    rdi = t102;

    // 0x1410687d2: or rdi, r9
    rdi = t103;

    // 0x1410687df: xor r14, r9
    r14 = t104;

    // 0x1410687e2: imul r14, r9
    r14 = t105;

    // 0x1410687e6: mov rcx, r14
    rcx = v4938;

    // 0x1410687e9: shr rcx, 0x3c
    rcx = t106;

    // 0x1410687ed: mov r15, r14
    r15 = v4938;

    // 0x1410687f0: shr r15, 0x20
    r15 = t107;

    // 0x1410687f4: shr r15, cl
    r15 = t108;

    // 0x1410687f7: xor r15, r14
    r15 = t109;

    // 0x1410687fa: imul r15, r9
    r15 = t110;

    // 0x1410687fe: xor r15, rax
    r15 = t111;

    // 0x14106880b: xor rax, r15
    rax = t112;

    // 0x141068812: or rax, rdi
    rax = t113;

    // 0x14106881a: setne cl
    rcx = t114;

    // 0x14106881d: add r8, rsi
    r8 = v4711;

    // 0x141068833: sub r11, r8
    r11 = t115;

    // 0x14106884c: lea rax, [r8 + r11]
    rax = v5009;

    // 0x14106885a: sub rdi, rax
    rdi = t116;

    // 0x141068861: add rax, rdi
    rax = v5080;

    // 0x14106886e: sub r10, rax
    r10 = t117;

    // 0x14106887b: mov r13, qword ptr [rbp - 0x58]
    r13 = v3211;

    // 0x14106887f: mov r12, r13
    r12 = v5116;

    // 0x141068882: xor r12, r9
    r12 = t118;

    // 0x141068885: imul r12, r9
    r12 = t119;

    // 0x141068889: mov rcx, r12
    rcx = v5127;

    // 0x14106888c: shr rcx, 0x3c
    rcx = t120;

    // 0x141068890: mov r15, r12
    r15 = v5127;

    // 0x141068893: shr r15, 0x20
    r15 = t121;

    // 0x141068897: shr r15, cl
    r15 = t122;

    // 0x1410688a4: mov rax, r13
    rax = v5116;

    // 0x1410688a7: xor rax, rsi
    rax = t123;

    // 0x1410688aa: imul rax, rsi
    rax = t124;

    // 0x1410688ae: mov rcx, rax
    rcx = v5167;

    // 0x1410688b1: shr rcx, 0x3c
    rcx = t125;

    // 0x1410688b5: mov rdx, rax
    rdx = v5167;

    // 0x1410688b8: shr rdx, 0x20
    rdx = t126;

    // 0x1410688bc: shr rdx, cl
    rdx = t127;

    // 0x1410688bf: xor r15, r12
    r15 = t128;

    // 0x1410688c2: imul r15, r9
    r15 = t129;

    // 0x1410688c6: xor rdx, rax
    rdx = t130;

    // 0x1410688c9: imul rdx, rsi
    rdx = t131;

    // 0x1410688cd: xor r15, rdx
    r15 = t132;

    // 0x1410688da: xor r9, r15
    r9 = t133;

    // 0x1410688e7: mov rsi, r13
    rsi = v5116;

    // 0x1410688ea: xor rsi, rax
    rsi = t134;

    // 0x1410688ed: imul rsi, rax
    rsi = t135;

    // 0x1410688f1: mov rcx, rsi
    rcx = v5245;

    // 0x1410688f4: shr rcx, 0x3c
    rcx = t136;

    // 0x1410688f8: mov r12, rsi
    r12 = v5245;

    // 0x1410688fb: shr r12, 0x20
    r12 = t137;

    // 0x1410688ff: shr r12, cl
    r12 = t138;

    // 0x141068902: xor r12, rsi
    r12 = t139;

    // 0x141068905: imul r12, rax
    r12 = t140;

    // 0x141068909: xor r12, rdx
    r12 = t141;

    // 0x141068916: xor r15, r12
    r15 = t142;

    // 0x141068923: mov rsi, r13
    rsi = v5116;

    // 0x141068926: xor rsi, rax
    rsi = t143;

    // 0x141068929: imul rsi, rax
    rsi = t144;

    // 0x14106892d: mov rcx, rsi
    rcx = v5312;

    // 0x141068930: shr rcx, 0x3c
    rcx = t145;

    // 0x141068934: mov r12, rsi
    r12 = v5312;

    // 0x141068937: shr r12, 0x20
    r12 = t146;

    // 0x14106893b: shr r12, cl
    r12 = t147;

    // 0x14106893e: or r15, r9
    r15 = t148;

    // 0x141068941: xor r12, rsi
    r12 = t149;

    // 0x141068944: imul r12, rax
    r12 = t150;

    // 0x141068948: xor r12, rdx
    r12 = t151;

    // 0x141068955: xor rax, r12
    rax = t152;

    // 0x141068962: mov r12, qword ptr [rbp - 0x38]
    r12 = v3074;

    // 0x141068969: mov r14, qword ptr [rbp - 0x48]
    r14 = v2857;

    // 0x14106897d: or rax, r15
    rax = t153;

    // 0x141068980: sete bl
    rbx = t154;

    // 0x14106898d: mov rsi, r13
    rsi = v5116;

    // 0x141068990: xor rsi, rax
    rsi = t155;

    // 0x141068993: imul rsi, rax
    rsi = t156;

    // 0x141068997: mov rcx, rsi
    rcx = v5452;

    // 0x14106899a: shr rcx, 0x3c
    rcx = t157;

    // 0x14106899e: mov r9, rsi
    r9 = v5452;

    // 0x1410689a1: shr r9, 0x20
    r9 = t158;

    // 0x1410689a5: shr r9, cl
    r9 = t159;

    // 0x1410689b2: mov r15, qword ptr [rbp - 0x10]
    r15 = v3804;

    // 0x1410689b6: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3881;

    // 0x1410689c4: xor r9, rsi
    r9 = t160;

    // 0x1410689c7: imul r9, rax
    r9 = t161;

    // 0x1410689cb: xor r9, rdx
    r9 = t162;

    // 0x1410689ce: mov rax, r9
    rax = v5516;

    // 0x1410689d1: sub rax, r8
    rax = t163;

    // 0x1410689d4: sub rax, r11
    rax = v5525;

    // 0x1410689d7: sub rax, rdi
    rax = v5533;

    // 0x1410689da: sub rax, r10
    rax = v5541;

    // 0x1410689e7: add rcx, rax
    rcx = t164;

    // 0x1410689ea: add r8, qword ptr [rbp - 0x70]
    r8 = t165;

    // 0x1410689ee: add r8, r11
    r8 = v5567;

    // 0x1410689f1: add r8, rdi
    r8 = v5575;

    // 0x1410689f4: add r8, r10
    r8 = v5583;

    // 0x141068a01: add rax, r8
    rax = t166;

    // 0x141068a0c: add rax, rcx
    rax = v5601;

    // 0x141068a0f: mov r13, rax
    r13 = v5624;

    // 0x141068a16: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4542;

    // 0x141068a24: mov rcx, r14
    rcx = v5399;

    // 0x141068a31: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3481;

    // 0x141068a38: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3323;

    // 0x141068a3f: sub r8, rdx
    r8 = v5684;

    // 0x141068a42: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5019;

    // 0x141068a46: or rcx, qword ptr [rbp - 0x20]
    rcx = v5067;

    // 0x141068a66: or rsi, rcx
    rsi = v5696;

    // 0x141068a69: mov rcx, r8
    rcx = v5686;

    // 0x141068a70: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3405;

    // 0x141068a77: sub r14, rdx
    r14 = v5750;

    // 0x141068a7a: sub r14, rcx
    r14 = v5752;

    // 0x141068a7d: or rbx, qword ptr [rbp - 0x28]
    rbx = v5408;

    // 0x141068a85: add r14, rcx
    r14 = v5746;

    // 0x141068a88: add r14, rdx
    r14 = v5677;

    // 0x141068a95: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3211;

    // 0x141068a99: mov rax, rdi
    rax = v5797;

    // 0x141068a9c: and rax, r8
    rax = t167;

    // 0x141068a9f: add rax, rax
    rax = t168;

    // 0x141068aa2: add r8, rdi
    r8 = t169;

    // 0x141068aa5: mov r10, r8
    r10 = v5816;

    // 0x141068aa8: sub r8, rax
    r8 = t170;

    // 0x141068aab: mov rax, qword ptr [rbp - 0x40]
    rax = v4673;

    // 0x141068aaf: or rax, qword ptr [rbp - 0x30]
    rax = v4566;

    // 0x141068abd: mov r15, rdi
    r15 = v5797;

    // 0x141068ac0: and r15, rdx
    r15 = t171;

    // 0x141068ac3: and r10, rdx
    r10 = t172;

    // 0x141068ac6: mov r11, rdi
    r11 = v5797;

    // 0x141068ac9: shr r11, 0x2a
    r11 = t173;

    // 0x141068acd: shr rdi, 0x29
    rdi = t174;

    // 0x141068ad1: and edi, 0x22edfa
    rdi = t175;

    // 0x141068ad7: and r8, rdx
    r8 = t176;

    // 0x141068ae0: seta r12b
    r12 = t177;

    // 0x141068ae4: or r12d, edi
    r12 = t178;

    // 0x141068aea: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3220;

    // 0x141068af4: adc r11d, 0
    r11 = t179;

    // 0x141068afc: sub r11d, r12d
    r11 = t180;

    // 0x141068aff: add r11d, 0x1176fd
    r11 = t181;

    // 0x141068b06: shl r11, 0x2a
    r11 = t182;

    // 0x141068b0a: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3336;

    // 0x141068b11: sub r8, r14
    r8 = t183;

    // 0x141068b14: add r8, r11
    r8 = t184;

    // 0x141068b17: imul r8, rax
    r8 = v5993;

    // 0x141068b25: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2857;

    // 0x141068b2c: mov r11, r14
    r11 = v5983;

    // 0x141068b2f: add r11, r8
    r11 = t185;

    // 0x141068b32: sub r10, r11
    r10 = t186;

    // 0x141068b35: mov r15, r11
    r15 = v6018;

    // 0x141068b42: add r11, r10
    r11 = t187;

    // 0x141068b45: mov r14, qword ptr [rbp - 0x18]
    r14 = v5019;

    // 0x141068b4d: add r8, r11
    r8 = v6001;

    // 0x141068b50: mov r10, qword ptr [rbp - 0x60]
    r10 = v3390;

    // 0x141068b54: sub r10, r15
    r10 = t188;

    // 0x141068b57: sub r10, r11
    r10 = v6062;

    // 0x141068b5a: add r11, r15
    r11 = v6034;

    // 0x141068b5d: neg r8
    r8 = t189;

    // 0x141068b60: mov r13, qword ptr [rbp - 0x20]
    r13 = v5067;

    // 0x141068b68: sub r10, r8
    r10 = v6070;

    // 0x141068b6b: add r11, r8
    r11 = v6078;

    // 0x141068b72: add r11, r10
    r11 = v6108;

    // 0x141068b79: mov r8, qword ptr [rbp - 0x68]
    r8 = v3481;

    // 0x141068b7d: mov r10, r8
    r10 = v6139;

    // 0x141068b8f: mov r12, r8
    r12 = v6139;

    // 0x141068b92: and r15, rdx
    r15 = v5843;

    // 0x141068ba2: mov r10, r12
    r10 = v6161;

    // 0x141068bb6: or r8, r10
    r8 = v6197;

    // 0x141068bb9: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3362;

    // 0x141068bc0: sub rdx, r8
    rdx = v6242;

    // 0x141068bc7: mov r10, rdx
    r10 = v6252;

    // 0x141068bca: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3403;

    // 0x141068bd1: add r11, qword ptr [rbp - 0x50]
    r11 = t190;

    // 0x141068be2: add rdx, r11
    rdx = t191;

    // 0x141068be5: sub rdx, r8
    rdx = v6277;

    // 0x141068bec: sub rdx, r10
    rdx = v6285;

    // 0x141068bf9: add r8, rdx
    r8 = t192;

    // 0x141068c00: add r8, rsi
    r8 = v6293;

    // 0x141068c03: mov r15, rdi
    r15 = v5925;

    // 0x141068c0d: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3375;

    // 0x141068c14: mov rdx, r8
    rdx = v6338;

    // 0x141068c17: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3444;

    // 0x141068c21: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5377;

    // 0x141068c25: imul rdx, rdi
    rdx = v6344;

    // 0x141068c3a: sub rsi, r8
    rsi = v6368;

    // 0x141068c4f: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3521;

    // 0x141068c56: sub r10, r8
    r10 = v6390;

    // 0x141068c59: add r8, rsi
    r8 = v6380;

    // 0x141068c5c: sub rdx, rsi
    rdx = v6386;

    // 0x141068c5f: sub r10, rsi
    r10 = v6392;

    // 0x141068c62: mov r12, r13
    r12 = v6094;

    // 0x141068c69: add r8, rdx
    r8 = v6426;

    // 0x141068c6c: sub r10, rdx
    r10 = v6416;

    // 0x141068c73: add r10, r8
    r10 = v6430;

    // 0x141068c7d: mov r13, r15
    r13 = v6325;

    // 0x141068c8a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3390;

    // 0x141068c8e: imul rdx, rsi
    rdx = t193;

    // 0x141068c92: sub rsi, rcx
    rsi = t194;

    // 0x141068c95: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3541;

    // 0x141068c9c: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3431;

    // 0x141068ca3: sub r15, r10
    r15 = t195;

    // 0x141068ca6: imul r15, rax
    r15 = v6491;

    // 0x141068caa: or rax, r14
    rax = v5836;

    // 0x141068cad: imul rax, rsi
    rax = v6479;

    // 0x141068cb1: sub rdx, rcx
    rdx = t196;

    // 0x141068cb4: lea r8, [rax + rcx]
    r8 = t197;

    // 0x141068cb8: sub rdx, rax
    rdx = t198;

    // 0x141068cbb: sub rsi, rax
    rsi = t199;

    // 0x141068cc2: add r8, rdx
    r8 = v6522;

    // 0x141068cc5: sub rsi, rdx
    rsi = v6532;

    // 0x141068ccc: add rsi, r8
    rsi = v6544;

    // 0x141068cd6: mov rdx, r10
    rdx = v6489;

    // 0x141068cd9: lea rax, [r15 + r10]
    rax = t200;

    // 0x141068cdd: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3457;

    // 0x141068ce4: sub rdx, rsi
    rdx = t201;

    // 0x141068ce7: imul rdx, rdi
    rdx = v6589;

    // 0x141068ceb: add rdx, rsi
    rdx = t202;

    // 0x141068cee: mov rsi, rdx
    rsi = v6601;

    // 0x141068cfb: imul rdx, rsi
    rdx = t203;

    // 0x141068d09: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2857;

    // 0x141068d2a: imul r10, r11
    r10 = t204;

    // 0x141068d2e: add r10, rsi
    r10 = t205;

    // 0x141068d31: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3418;

    // 0x141068d38: sub rsi, rax
    rsi = t206;

    // 0x141068d3b: add rsi, r10
    rsi = t207;

    // 0x141068d3e: sub rdx, rax
    rdx = t208;

    // 0x141068d45: add rax, rdx
    rax = v6585;

    // 0x141068d48: mov r8, r15
    r8 = v6499;

    // 0x141068d4b: add r8, rdx
    r8 = v6697;

    // 0x141068d4e: sub rsi, rdx
    rsi = v6669;

    // 0x141068d51: neg r8
    r8 = t209;

    // 0x141068d54: mov r10, r12
    r10 = v6424;

    // 0x141068d5b: add rax, r8
    rax = v6689;

    // 0x141068d5e: sub rsi, r8
    rsi = v6707;

    // 0x141068d6b: add rdx, rsi
    rdx = t210;

    // 0x141068d72: add rdx, rax
    rdx = v6729;

    // 0x141068d75: mov r12, r13
    r12 = v6469;

    // 0x141068d89: mov r8, r10
    r8 = v6723;

    // 0x141068d90: mov r10, qword ptr [rbp - 0x78]
    r10 = v2844;

    // 0x141068d94: add rax, r10
    rax = v6788;

    // 0x141068da4: add rcx, r9
    rcx = t211;

    // 0x141068db5: add rax, qword ptr [rbp - 0x70]
    rax = v3310;

    // 0x141068dc6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5498;

    // 0x141068dce: add rdx, rcx
    rdx = v6832;

    // 0x141068de2: mov r9, qword ptr [rbp - 0x30]
    r9 = v4566;

    // 0x141068de6: imul rax, r9
    rax = v6865;

    // 0x141068df4: imul r9, rcx
    r9 = v6873;

    // 0x141068e0a: sub r9, rcx
    r9 = v6875;

    // 0x141068e1e: sub r9, rdx
    r9 = v6893;

    // 0x141068e32: sub r9, rsi
    r9 = v6915;

    // 0x141068e47: sub r9, r8
    r9 = v6937;

    // 0x141068e4a: mov r11, r9
    r11 = v6959;

    // 0x141068e61: add rax, rcx
    rax = v6983;

    // 0x141068e64: add rax, rdx
    rax = v6991;

    // 0x141068e67: add rax, rsi
    rax = v6999;

    // 0x141068e6a: add rax, r8
    rax = v7007;

    // 0x141068e6d: add rax, r9
    rax = v7015;

    // 0x141068e7d: add rcx, qword ptr [rbp - 0x38]
    rcx = t212;

    // 0x141068e88: pop rbp
    rbp = v2057;

    // 0x140479449: mov rsp, r12
    rsp = v6767;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5787;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6120;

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
    r9 = v6317;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6450;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6564;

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
    rdx = v6759;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7081;

    // 0x14014ff7b: mov rax, rcx
    rax = v7075;

    // 0x14014ff88: mov r10, rsi
    r10 = v7209;

    // 0x14014ff8b: imul r10, r8
    r10 = t213;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7217;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t214;

    // 0x14014ff96: mov rcx, r10
    rcx = v7217;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t215;

    // 0x14014ff9d: shr rbx, cl
    rbx = t216;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7131;

    // 0x14014ffa3: xor rbx, r10
    rbx = t217;

    // 0x14014ffa6: imul rbx, r8
    rbx = t218;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t219;

    // 0x14014ffb1: or rax, r9
    rax = v7105;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t220;

    // 0x14014ffc9: neg rcx
    rcx = t221;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t222;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t223;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t224;

    // 0x14014fff8: imul rdx, rbx
    rdx = t225;

    // 0x140150003: sub r9, rdx
    r9 = t226;

    // 0x140150006: mov rdx, rax
    rdx = v7273;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t227;
    *(uint8_t*)0x7fff001fee4e = t228;
    *(uint8_t*)0x7fff001fee4d = t229;
    *(uint8_t*)0x7fff001fee4c = t230;
    *(uint8_t*)0x7fff001fee4b = t231;
    *(uint8_t*)0x7fff001fee4a = t232;
    *(uint8_t*)0x7fff001fee49 = t233;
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
    *(uint8_t*)0x7fff001fee77 = t234;
    *(uint8_t*)0x7fff001fee76 = t235;
    *(uint8_t*)0x7fff001fee75 = t236;
    *(uint8_t*)0x7fff001fee74 = t237;
    *(uint8_t*)0x7fff001fee73 = t238;
    *(uint8_t*)0x7fff001fee72 = t239;
    *(uint8_t*)0x7fff001fee71 = t240;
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
    *(uint8_t*)0x7fff001fee97 = t241;
    *(uint8_t*)0x7fff001fee96 = t242;
    *(uint8_t*)0x7fff001fee95 = t243;
    *(uint8_t*)0x7fff001fee94 = t244;
    *(uint8_t*)0x7fff001fee93 = t245;
    *(uint8_t*)0x7fff001fee92 = t246;
    *(uint8_t*)0x7fff001fee91 = t247;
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
    *(uint8_t*)0x7fff001feecf = t248;
    *(uint8_t*)0x7fff001feece = t249;
    *(uint8_t*)0x7fff001feecd = t250;
    *(uint8_t*)0x7fff001feecc = t251;
    *(uint8_t*)0x7fff001feecb = t252;
    *(uint8_t*)0x7fff001feeca = t253;
    *(uint8_t*)0x7fff001feec9 = t254;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t255;
    *(uint8_t*)0x7fff001fee26 = t256;
    *(uint8_t*)0x7fff001fee25 = t257;
    *(uint8_t*)0x7fff001fee24 = t258;
    *(uint8_t*)0x7fff001fee23 = t259;
    *(uint8_t*)0x7fff001fee22 = t260;
    *(uint8_t*)0x7fff001fee21 = t261;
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
    *(uint8_t*)0x7fff001fef2f = t262;
    *(uint8_t*)0x7fff001fef2e = t263;
    *(uint8_t*)0x7fff001fef2d = t264;
    *(uint8_t*)0x7fff001fef2c = t265;
    *(uint8_t*)0x7fff001fef2b = t266;
    *(uint8_t*)0x7fff001fef2a = t267;
    *(uint8_t*)0x7fff001fef29 = t268;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t269;
    *(uint8_t*)0x7fff001fef3e = t270;
    *(uint8_t*)0x7fff001fef3d = t271;
    *(uint8_t*)0x7fff001fef3c = t272;
    *(uint8_t*)0x7fff001fef3b = t273;
    *(uint8_t*)0x7fff001fef3a = t274;
    *(uint8_t*)0x7fff001fef39 = t275;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t276;
    *(uint8_t*)0x7fff001fef46 = t277;
    *(uint8_t*)0x7fff001fef45 = t278;
    *(uint8_t*)0x7fff001fef44 = t279;
    *(uint8_t*)0x7fff001fef43 = t280;
    *(uint8_t*)0x7fff001fef42 = t281;
    *(uint8_t*)0x7fff001fef41 = t282;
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
    *(uint8_t*)0x7fff001fef67 = t283;
    *(uint8_t*)0x7fff001fef66 = t284;
    *(uint8_t*)0x7fff001fef65 = t285;
    *(uint8_t*)0x7fff001fef64 = t286;
    *(uint8_t*)0x7fff001fef63 = t287;
    *(uint8_t*)0x7fff001fef62 = t288;
    *(uint8_t*)0x7fff001fef61 = t289;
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
    *(uint8_t*)0x7fff001fef97 = t290;
    *(uint8_t*)0x7fff001fef96 = t291;
    *(uint8_t*)0x7fff001fef95 = t292;
    *(uint8_t*)0x7fff001fef94 = t293;
    *(uint8_t*)0x7fff001fef93 = t294;
    *(uint8_t*)0x7fff001fef92 = t295;
    *(uint8_t*)0x7fff001fef91 = t296;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t297;
    *(uint8_t*)0x7fff001fef9e = t298;
    *(uint8_t*)0x7fff001fef9d = t299;
    *(uint8_t*)0x7fff001fef9c = t300;
    *(uint8_t*)0x7fff001fef9b = t301;
    *(uint8_t*)0x7fff001fef9a = t302;
    *(uint8_t*)0x7fff001fef99 = t303;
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
    *(uint8_t*)0x7fff001fefb7 = t304;
    *(uint8_t*)0x7fff001fefb6 = t305;
    *(uint8_t*)0x7fff001fefb5 = t306;
    *(uint8_t*)0x7fff001fefb4 = t307;
    *(uint8_t*)0x7fff001fefb3 = t308;
    *(uint8_t*)0x7fff001fefb2 = t309;
    *(uint8_t*)0x7fff001fefb1 = t310;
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

    // 0x14045c13c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142405294: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424052a2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1424052b4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1424052c6: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1424052db: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1410680d8: push rbp
    *(uint8_t*)0x7fff001fee37 = t283;
    *(uint8_t*)0x7fff001fee36 = t284;
    *(uint8_t*)0x7fff001fee35 = t285;
    *(uint8_t*)0x7fff001fee34 = t286;
    *(uint8_t*)0x7fff001fee33 = t287;
    *(uint8_t*)0x7fff001fee32 = t288;
    *(uint8_t*)0x7fff001fee31 = t289;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410680eb: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2831;

    // 0x1410680f7: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2844;

    // 0x14106811c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfd447728e517b8cc;

    // 0x141068122: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x141068131: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9ad56297c8f8590;

    // 0x141068138: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x141068145: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9ad56297c8f858f;

    // 0x14106814b: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14106817a: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2943;

    // 0x1410681b7: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8b51c034a41fe706;

    // 0x1410681c0: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3074;

    // 0x1410681d4: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x53;
    *(uint8_t*)0x7fff001fedee = 0x73;
    *(uint8_t*)0x7fff001feded = 0xe5;
    *(uint8_t*)0x7fff001fedec = 0x72;
    *(uint8_t*)0x7fff001fedeb = 0x4d;
    *(uint8_t*)0x7fff001fedea = 0x4d;
    *(uint8_t*)0x7fff001fede9 = 0x10;
    *(uint64_t*)0x7fff001fede8 = v2857;

    // 0x141068223: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t311;
    *(uint8_t*)0x7fff001fee26 = t312;
    *(uint8_t*)0x7fff001fee25 = t313;
    *(uint8_t*)0x7fff001fee24 = t314;
    *(uint8_t*)0x7fff001fee23 = t315;
    *(uint8_t*)0x7fff001fee22 = t316;
    *(uint8_t*)0x7fff001fee21 = t317;
    *(uint64_t*)0x7fff001fee20 = v3189;

    // 0x141068241: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t318;
    *(uint8_t*)0x7fff001fedde = t319;
    *(uint8_t*)0x7fff001feddd = t320;
    *(uint8_t*)0x7fff001feddc = t321;
    *(uint8_t*)0x7fff001feddb = t322;
    *(uint8_t*)0x7fff001fedda = t323;
    *(uint8_t*)0x7fff001fedd9 = t324;
    *(uint64_t*)0x7fff001fedd8 = v3211;

    // 0x141068249: and r12d, 0x291b549
    *(bytes<0>*)<sym> = t325;

    // 0x141068256: cmp rax, r14
    *(bytes<0>*)<sym> = t326;

    // 0x141068259: adc ecx, 0
    *(bytes<0>*)<sym> = t327;

    // 0x14106825c: cmp rax, r8
    *(bytes<0>*)<sym> = t328;

    // 0x14106825f: sbb ecx, r12d
    *(bytes<0>*)<sym> = t329;

    // 0x141068262: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v3220;

    // 0x14106826c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xb1;
    *(uint8_t*)0x7fff001fedc6 = 0x2f;
    *(uint8_t*)0x7fff001fedc5 = 0xb;
    *(uint8_t*)0x7fff001fedc4 = 0xe4;
    *(uint8_t*)0x7fff001fedc3 = 0x52;
    *(uint8_t*)0x7fff001fedc2 = 0x80;
    *(uint8_t*)0x7fff001fedc1 = 0x9c;
    *(uint64_t*)0x7fff001fedc0 = v3310;

    // 0x141068274: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t330;
    *(uint8_t*)0x7fff001fed86 = t331;
    *(uint8_t*)0x7fff001fed85 = t332;
    *(uint8_t*)0x7fff001fed84 = t333;
    *(uint8_t*)0x7fff001fed83 = t334;
    *(uint8_t*)0x7fff001fed82 = t335;
    *(uint8_t*)0x7fff001fed81 = t336;
    *(uint64_t*)0x7fff001fed80 = v3323;

    // 0x14106827f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t337;
    *(uint8_t*)0x7fff001fed6e = t338;
    *(uint8_t*)0x7fff001fed6d = t339;
    *(uint8_t*)0x7fff001fed6c = t340;
    *(uint8_t*)0x7fff001fed6b = t341;
    *(uint8_t*)0x7fff001fed6a = t342;
    *(uint8_t*)0x7fff001fed69 = t343;
    *(uint64_t*)0x7fff001fed68 = v3336;

    // 0x14106828a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v3349;

    // 0x141068295: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t344;
    *(uint8_t*)0x7fff001fed66 = t345;
    *(uint8_t*)0x7fff001fed65 = t346;
    *(uint8_t*)0x7fff001fed64 = t347;
    *(uint8_t*)0x7fff001fed63 = t348;
    *(uint8_t*)0x7fff001fed62 = t349;
    *(uint8_t*)0x7fff001fed61 = t350;
    *(uint64_t*)0x7fff001fed60 = v3362;

    // 0x1410682a3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3375;

    // 0x1410682b8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t351;
    *(uint8_t*)0x7fff001fedd6 = t352;
    *(uint8_t*)0x7fff001fedd5 = t353;
    *(uint8_t*)0x7fff001fedd4 = t354;
    *(uint8_t*)0x7fff001fedd3 = t355;
    *(uint8_t*)0x7fff001fedd2 = t356;
    *(uint8_t*)0x7fff001fedd1 = t357;
    *(uint64_t*)0x7fff001fedd0 = v3390;

    // 0x1410682ca: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t358;
    *(uint8_t*)0x7fff001fed7e = t359;
    *(uint8_t*)0x7fff001fed7d = t360;
    *(uint8_t*)0x7fff001fed7c = t361;
    *(uint8_t*)0x7fff001fed7b = t362;
    *(uint8_t*)0x7fff001fed7a = t363;
    *(uint8_t*)0x7fff001fed79 = t364;
    *(uint64_t*)0x7fff001fed78 = v3405;

    // 0x1410682d8: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t365;
    *(uint8_t*)0x7fff001fed2e = t366;
    *(uint8_t*)0x7fff001fed2d = t367;
    *(uint8_t*)0x7fff001fed2c = t368;
    *(uint8_t*)0x7fff001fed2b = t369;
    *(uint8_t*)0x7fff001fed2a = t370;
    *(uint8_t*)0x7fff001fed29 = t371;
    *(uint64_t*)0x7fff001fed28 = v3418;

    // 0x1410682e6: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t372;
    *(uint8_t*)0x7fff001fed3e = t373;
    *(uint8_t*)0x7fff001fed3d = t374;
    *(uint8_t*)0x7fff001fed3c = t375;
    *(uint8_t*)0x7fff001fed3b = t376;
    *(uint8_t*)0x7fff001fed3a = t377;
    *(uint8_t*)0x7fff001fed39 = t378;
    *(uint64_t*)0x7fff001fed38 = v3431;

    // 0x1410682f4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xe;
    *(uint8_t*)0x7fff001fed5e = 0x42;
    *(uint8_t*)0x7fff001fed5d = 0x22;
    *(uint8_t*)0x7fff001fed5c = 0x63;
    *(uint8_t*)0x7fff001fed5b = 0xd5;
    *(uint8_t*)0x7fff001fed5a = 0xa5;
    *(uint8_t*)0x7fff001fed59 = 0xb2;
    *(uint64_t*)0x7fff001fed58 = v3444;

    // 0x141068302: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x92;
    *(uint8_t*)0x7fff001fed36 = 0xa4;
    *(uint8_t*)0x7fff001fed35 = 0x68;
    *(uint8_t*)0x7fff001fed34 = 0x3f;
    *(uint8_t*)0x7fff001fed33 = 0x10;
    *(uint8_t*)0x7fff001fed32 = 0xb4;
    *(uint8_t*)0x7fff001fed31 = 0x60;
    *(uint64_t*)0x7fff001fed30 = v3457;

    // 0x14106830f: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0xe31c2be7;

    // 0x141068320: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3481;

    // 0x141068327: add edi, 0x348daa4
    *(bytes<0>*)<sym> = t379;

    // 0x141068339: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t380;
    *(uint8_t*)0x7fff001fed56 = t381;
    *(uint8_t*)0x7fff001fed55 = t382;
    *(uint8_t*)0x7fff001fed54 = t383;
    *(uint8_t*)0x7fff001fed53 = t384;
    *(uint8_t*)0x7fff001fed52 = t385;
    *(uint8_t*)0x7fff001fed51 = t386;
    *(uint64_t*)0x7fff001fed50 = v3521;

    // 0x14106834e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3541;

    // 0x141068355: mov qword ptr [r9 + r10], rdi
    *(uint8_t*)0x7fff001fed27 = t380;
    *(uint8_t*)0x7fff001fed26 = t381;
    *(uint8_t*)0x7fff001fed25 = t382;
    *(uint8_t*)0x7fff001fed24 = t383;
    *(uint8_t*)0x7fff001fed23 = t384;
    *(uint8_t*)0x7fff001fed22 = t385;
    *(uint8_t*)0x7fff001fed21 = t386;
    *(uint64_t*)0x7fff001fed20 = v3521;

    // 0x1410683b2: cmp r8, rdi
    *(bytes<0>*)<sym> = t387;

    // 0x1410683bb: cmp rdi, rdx
    *(bytes<0>*)<sym> = t388;

    // 0x1410683be: sbb eax, 0
    *(bytes<0>*)<sym> = t389;

    // 0x1410683c8: mov qword ptr [rcx + r10], rax
    *(uint8_t*)0x7fff001fed27 = t390;
    *(uint8_t*)0x7fff001fed26 = t391;
    *(uint8_t*)0x7fff001fed25 = t392;
    *(uint8_t*)0x7fff001fed24 = t393;
    *(uint8_t*)0x7fff001fed23 = t394;
    *(uint8_t*)0x7fff001fed22 = t395;
    *(uint8_t*)0x7fff001fed21 = t396;
    *(uint64_t*)0x7fff001fed20 = v3686;

    // 0x141068428: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3804;

    // 0x14106846e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x14;
    *(uint8_t*)0x7fff001fed91 = 0xff;
    *(uint64_t*)0x7fff001fed90 = v3881;

    // 0x141068526: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t397;
    *(uint8_t*)0x7fff001fed8e = t398;
    *(uint8_t*)0x7fff001fed8d = t399;
    *(uint8_t*)0x7fff001fed8c = t400;
    *(uint8_t*)0x7fff001fed8b = t401;
    *(uint8_t*)0x7fff001fed8a = t402;
    *(uint8_t*)0x7fff001fed89 = t403;
    *(uint64_t*)0x7fff001fed88 = v3403;

    // 0x14106859c: cmp r10, rcx
    *(bytes<0>*)<sym> = t404;

    // 0x1410685a2: and edx, eax
    *(bytes<0>*)<sym> = t405;

    // 0x14106863c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xd4;
    *(uint8_t*)0x7fff001feda6 = 0xdb;
    *(uint8_t*)0x7fff001feda5 = 0x8f;
    *(uint8_t*)0x7fff001feda4 = 0x6f;
    *(uint8_t*)0x7fff001feda3 = 0xe9;
    *(uint8_t*)0x7fff001feda2 = 0xca;
    *(uint8_t*)0x7fff001feda1 = 0xc6;
    *(uint64_t*)0x7fff001feda0 = v4420;

    // 0x14106865d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x4e;
    *(uint8_t*)0x7fff001fed9e = 0x26;
    *(uint8_t*)0x7fff001fed9d = 0x54;
    *(uint8_t*)0x7fff001fed9c = 0x31;
    *(uint8_t*)0x7fff001fed9b = 0x6c;
    *(uint8_t*)0x7fff001fed9a = 0x4;
    *(uint8_t*)0x7fff001fed99 = 0x3f;
    *(uint64_t*)0x7fff001fed98 = v4460;

    // 0x1410686a6: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xae;
    *(uint8_t*)0x7fff001fedae = 0x17;
    *(uint8_t*)0x7fff001fedad = 0x97;
    *(uint8_t*)0x7fff001fedac = 0xad;
    *(uint8_t*)0x7fff001fedab = 0xb8;
    *(uint8_t*)0x7fff001fedaa = 0x29;
    *(uint8_t*)0x7fff001feda9 = 0xbf;
    *(uint64_t*)0x7fff001feda8 = v4542;

    // 0x1410686b5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4566;

    // 0x14106870d: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4673;

    // 0x141068825: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5019;

    // 0x141068848: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5067;

    // 0x14106895e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5377;

    // 0x141068973: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5408;

    // 0x1410689bd: mov qword ptr [rcx + r15], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5485;

    // 0x141068a08: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5498;

    // 0x141068a12: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t406;
    *(uint8_t*)0x7fff001fedfe = t407;
    *(uint8_t*)0x7fff001fedfd = t408;
    *(uint8_t*)0x7fff001fedfc = t409;
    *(uint8_t*)0x7fff001fedfb = t410;
    *(uint8_t*)0x7fff001fedfa = t411;
    *(uint8_t*)0x7fff001fedf9 = t412;
    *(uint64_t*)0x7fff001fedf8 = v5624;

    // 0x141068ad1: and edi, 0x22edfa
    *(bytes<0>*)<sym> = t413;

    // 0x141068add: cmp r8, r10
    *(bytes<0>*)<sym> = t414;

    // 0x141068ae4: or r12d, edi
    *(bytes<0>*)<sym> = t415;

    // 0x141068ae7: cmp r10, r15
    *(bytes<0>*)<sym> = t416;

    // 0x141068af1: mov qword ptr [rdi], r13
    *(uint8_t*)0x7fff001fee47 = t417;
    *(uint8_t*)0x7fff001fee46 = t418;
    *(uint8_t*)0x7fff001fee45 = t419;
    *(uint8_t*)0x7fff001fee44 = t420;
    *(uint8_t*)0x7fff001fee43 = t421;
    *(uint8_t*)0x7fff001fee42 = t422;
    *(uint8_t*)0x7fff001fee41 = t423;
    *(uint64_t*)0x7fff001fee40 = v5632;

    // 0x141068af4: adc r11d, 0
    *(bytes<0>*)<sym> = t424;

    // 0x141068af8: mov qword ptr [rdi + 8], r14
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5787;

    // 0x141068afc: sub r11d, r12d
    *(bytes<0>*)<sym> = t425;

    // 0x141068aff: add r11d, 0x1176fd
    *(bytes<0>*)<sym> = t426;

    // 0x141068b75: mov qword ptr [rdi + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t427;
    *(uint8_t*)0x7fff001fee76 = t428;
    *(uint8_t*)0x7fff001fee75 = t429;
    *(uint8_t*)0x7fff001fee74 = t430;
    *(uint8_t*)0x7fff001fee73 = t431;
    *(uint8_t*)0x7fff001fee72 = t432;
    *(uint8_t*)0x7fff001fee71 = t433;
    *(uint64_t*)0x7fff001fee70 = v6120;

    // 0x141068b98: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141068ba8: cmp r15, r10
    *(bytes<0>*)<sym> = v6163;

    // 0x141068c06: mov qword ptr [rdi + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v6317;

    // 0x141068c76: mov qword ptr [r15 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6450;

    // 0x141068ccf: mov qword ptr [r13 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t434;
    *(uint8_t*)0x7fff001fef46 = t435;
    *(uint8_t*)0x7fff001fef45 = t436;
    *(uint8_t*)0x7fff001fef44 = t437;
    *(uint8_t*)0x7fff001fef43 = t438;
    *(uint8_t*)0x7fff001fef42 = t439;
    *(uint8_t*)0x7fff001fef41 = t440;
    *(uint64_t*)0x7fff001fef40 = v6564;

    // 0x141068d78: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t441;
    *(uint8_t*)0x7fff001fefb6 = t442;
    *(uint8_t*)0x7fff001fefb5 = t443;
    *(uint8_t*)0x7fff001fefb4 = t444;
    *(uint8_t*)0x7fff001fefb3 = t445;
    *(uint8_t*)0x7fff001fefb2 = t446;
    *(uint8_t*)0x7fff001fefb1 = t447;
    *(uint64_t*)0x7fff001fefb0 = v6759;

    // 0x141068dd1: mov qword ptr [r13 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6846;

    // 0x14047944c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x94;
    *(uint64_t*)0x7fff001fee38 = 0x140479451;

    // 0x140479459: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x94;
    *(uint64_t*)0x7fff001feff8 = 0x14047945d;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t448;
    *(uint8_t*)0x7fff001feff6 = t449;
    *(uint8_t*)0x7fff001feff5 = t450;
    *(uint8_t*)0x7fff001feff4 = t451;
    *(uint8_t*)0x7fff001feff3 = t452;
    *(uint8_t*)0x7fff001feff2 = t453;
    *(uint8_t*)0x7fff001feff1 = t454;
    *(uint64_t*)0x7fff001feff0 = v7087;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t455;
    *(uint8_t*)0x7fff001fefee = t456;
    *(uint8_t*)0x7fff001fefed = t457;
    *(uint8_t*)0x7fff001fefec = t458;
    *(uint8_t*)0x7fff001fefeb = t459;
    *(uint8_t*)0x7fff001fefea = t460;
    *(uint8_t*)0x7fff001fefe9 = t461;
    *(uint64_t*)0x7fff001fefe8 = v7095;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t462;
    *(uint8_t*)0x7fff001fefe6 = t463;
    *(uint8_t*)0x7fff001fefe5 = t464;
    *(uint8_t*)0x7fff001fefe4 = t465;
    *(uint8_t*)0x7fff001fefe3 = t466;
    *(uint8_t*)0x7fff001fefe2 = t467;
    *(uint8_t*)0x7fff001fefe1 = t468;
    *(uint64_t*)0x7fff001fefe0 = v7127;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t469;
    *(uint8_t*)0x7fff001fefde = t470;
    *(uint8_t*)0x7fff001fefdd = t471;
    *(uint8_t*)0x7fff001fefdc = t472;
    *(uint8_t*)0x7fff001fefdb = t473;
    *(uint8_t*)0x7fff001fefda = t474;
    *(uint8_t*)0x7fff001fefd9 = t475;
    *(uint64_t*)0x7fff001fefd8 = v7125;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x12e77a03e007cd3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
