# Devirtualized pseudocode — chain driver_14047e230

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047e230` |
| seed | `0x33951776bd287461` |
| insns_emulated | `3406` |
| expected_insns | `742` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc776ea9533c5d7a3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 710 |
| raw mem_writes | 6178 |
| stmts after lifting | 1768 |
| constant-only writes before fold | 900 |
| constant-only writes after fold  | 900 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 393 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0xc776ea9533c5c34f
   rcx = 0x0
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc776ea9533c5d7a5
```

## CSE common sub-expressions

```
    t1 = (v3692 ^ v3690)
    t2 = (v3694 * v3690)
    t3 = (v3705 >> 0x3c)
    t4 = (v3714 >> 0x20)
    t5 = (v3716 >> (zext<64>(extract<7:0>(v3707)) & 0x3f))
    t6 = (v3732 ^ v3730)
    t7 = (v3734 * v3730)
    t8 = (v3745 >> 0x3c)
    t9 = (v3754 >> 0x20)
   t10 = (v3756 >> (zext<64>(extract<7:0>(v3747)) & 0x3f))
   t11 = (v3723 ^ v3701)
   t12 = (v3770 * v3690)
   t13 = (v3763 ^ v3741)
   t14 = (v3781 * v3730)
   t15 = (v3788 ^ v3777)
   t16 = (v3799 + v3792)
   t17 = (v3811 ^ v3809)
   t18 = (v3813 * v3809)
   t19 = (v3824 >> 0x3c)
   t20 = (v3833 >> 0x20)
   t21 = (v3835 >> (zext<64>(extract<7:0>(v3826)) & 0x3f))
   t22 = (v3842 ^ v3820)
   t23 = (v3849 * v3809)
   t24 = (v3856 ^ v3777)
   t25 = (v3867 ^ v3860)
   t26 = (v3878 ^ v3876)
   t27 = (v3880 * v3876)
   t28 = (v3891 >> 0x3c)
   t29 = (v3900 >> 0x20)
   t30 = (v3902 >> (zext<64>(extract<7:0>(v3893)) & 0x3f))
   t31 = (v3909 ^ v3887)
   t32 = (v3916 * v3876)
   t33 = (v3923 ^ v3777)
   t34 = (v3934 ^ v3927)
   t35 = (v3936 | v3869)
   t36 = concat(0x0, ((v3955 == 1) ? 0x1 : 0x0))
   t37 = (v3688 ^ v3959)
   t38 = (v3961 * v3959)
   t39 = (v3972 >> 0x3c)
   t40 = (v3981 >> 0x20)
   t41 = (v3983 >> (zext<64>(extract<7:0>(v3974)) & 0x3f))
   t42 = (v3990 ^ v3968)
   t43 = (v3997 * v3959)
   t44 = (v4004 ^ v3777)
   t45 = concat(0x0, ((v4030 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4034)
   t47 = (v4046 ^ v4044)
   t48 = (v4048 * v4044)
   t49 = (v4059 >> 0x3c)
   t50 = (v4068 >> 0x20)
   t51 = (v4070 >> (zext<64>(extract<7:0>(v4061)) & 0x3f))
   t52 = (v4035 * v3801)
   t53 = (v4077 ^ v4055)
   t54 = (v4088 * v4044)
   t55 = (v4101 ^ v4099)
   t56 = (v4103 * v4099)
   t57 = (v4114 >> 0x3c)
   t58 = (v4123 >> 0x20)
   t59 = (v4125 >> (zext<64>(extract<7:0>(v4116)) & 0x3f))
   t60 = (v4132 ^ v4110)
   t61 = (v4139 * v4099)
   t62 = (v4095 ^ v4146)
   t63 = (v4157 ^ v4150)
   t64 = (v4181 ^ v4179)
   t65 = (v4183 * v4179)
   t66 = (v4194 >> 0x3c)
   t67 = (v4203 >> 0x20)
   t68 = (v4205 >> (zext<64>(extract<7:0>(v4196)) & 0x3f))
   t69 = (v4212 ^ v4190)
   t70 = (v4219 * v4179)
   t71 = (v4226 ^ v4146)
   t72 = (v4237 ^ v4230)
   t73 = (v4296 - v4084)
   t74 = (v4310 | v4246)
   t75 = concat(extract<63:8>(v4312), ((v4317 == 1) ? 0x1 : 0x0))
   t76 = (v4323 ^ v4321)
   t77 = (v4325 * v4321)
   t78 = (v4336 >> 0x3c)
   t79 = (v4345 >> 0x20)
   t80 = (v4347 >> (zext<64>(extract<7:0>(v4338)) & 0x3f))
   t81 = (v4354 ^ v4332)
   t82 = (v4445 * v4321)
   t83 = concat(0x0, (0x1 & ((v4317 == 1) ? 0x1 : 0x0)))
   t84 = (v4452 ^ v4146)
   t85 = (v4470 ^ v4463)
   t86 = concat(0x0, ((v4477 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v4495)
   t88 = zext<?>(v4498)
   t89 = (v4042 ^ v4519)
   t90 = (v4521 * v4519)
   t91 = (v4532 >> 0x3c)
   t92 = (v4552 >> 0x20)
   t93 = (v4554 >> (zext<64>(extract<7:0>(v4534)) & 0x3f))
   t94 = (v4561 ^ v4528)
   t95 = (v4568 * v4519)
   t96 = (v4575 ^ v4146)
   t97 = (v4306 + v4084)
   t98 = (v4605 - v4597)
   t99 = (v4615 + v4607)
  t100 = (v4617 * v4506)
  t101 = (v4631 ^ v4629)
  t102 = (v4633 * v4629)
  t103 = (v4644 >> 0x3c)
  t104 = (v4653 >> 0x20)
  t105 = (v4655 >> (zext<64>(extract<7:0>(v4646)) & 0x3f))
  t106 = (v4625 + v4597)
  t107 = (v4662 ^ v4640)
  t108 = (v4677 * v4629)
  t109 = (v4690 ^ v4688)
  t110 = (v4692 * v4688)
  t111 = (v4703 >> 0x3c)
  t112 = (v4712 >> 0x20)
  t113 = (v4714 >> (zext<64>(extract<7:0>(v4705)) & 0x3f))
  t114 = (v4721 ^ v4699)
  t115 = (v4728 * v4688)
  t116 = (v4735 ^ v4684)
  t117 = (v4746 ^ v4739)
  t118 = (v4757 ^ v4755)
  t119 = (v4759 * v4755)
  t120 = (v4770 >> 0x3c)
  t121 = (v4779 >> 0x20)
  t122 = (v4781 >> (zext<64>(extract<7:0>(v4772)) & 0x3f))
  t123 = (v4788 ^ v4766)
  t124 = (v4795 * v4755)
  t125 = (v4802 ^ v4684)
  t126 = (v4815 ^ v4813)
  t127 = (v4830 * v4813)
  t128 = (v4841 >> 0x3c)
  t129 = (v4850 >> 0x20)
  t130 = (v4852 >> (zext<64>(extract<7:0>(v4843)) & 0x3f))
  t131 = (v4866 ^ v4806)
  t132 = (v4868 | v4748)
  t133 = (v4859 ^ v4837)
  t134 = (v4882 * v4813)
  t135 = (v4889 ^ v4684)
  t136 = (v4900 ^ v4893)
  t137 = (v4922 - v4669)
  t138 = (v4902 | v4875)
  t139 = concat(0x0, ((v4961 == 1) ? 0x1 : 0x0))
  t140 = (v4967 ^ v4965)
  t141 = (v4969 * v4965)
  t142 = (v4980 >> 0x3c)
  t143 = (v4989 >> 0x20)
  t144 = (v4991 >> (zext<64>(extract<7:0>(v4982)) & 0x3f))
  t145 = (v4998 ^ v4976)
  t146 = (v5025 * v4965)
  t147 = (v5032 ^ v4684)
  t148 = (v5054 - v4669)
  t149 = (v5072 + v5064)
  t150 = (v5111 ^ v5107)
  t151 = (v5113 * v5107)
  t152 = (v5124 >> 0x3c)
  t153 = (v5133 >> 0x20)
  t154 = (v5135 >> (zext<64>(extract<7:0>(v5126)) & 0x3f))
  t155 = (v5142 ^ v5120)
  t156 = (v5166 * v5107)
  t157 = (v5179 ^ v5177)
  t158 = (v5181 * v5177)
  t159 = (v5192 >> 0x3c)
  t160 = (v5201 >> 0x20)
  t161 = (v5203 >> (zext<64>(extract<7:0>(v5194)) & 0x3f))
  t162 = (v5210 ^ v5188)
  t163 = (v5217 * v5177)
  t164 = (v5173 ^ v5224)
  t165 = (v5235 ^ v5228)
  t166 = (v5246 ^ v5244)
  t167 = (v5248 * v5244)
  t168 = (v5259 >> 0x3c)
  t169 = (v5268 >> 0x20)
  t170 = (v5270 >> (zext<64>(extract<7:0>(v5261)) & 0x3f))
  t171 = (v5277 ^ v5255)
  t172 = (v5284 * v5244)
  t173 = (v5291 ^ v5224)
  t174 = (v5304 ^ v5302)
  t175 = (v5306 * v5302)
  t176 = (v5317 >> 0x3c)
  t177 = (v5326 >> 0x20)
  t178 = (v5328 >> (zext<64>(extract<7:0>(v5319)) & 0x3f))
  t179 = (v5342 ^ v5295)
  t180 = (v5344 | v5237)
  t181 = (v5335 ^ v5313)
  t182 = (v5358 * v5302)
  t183 = (v5365 ^ v5224)
  t184 = (v5376 ^ v5369)
  t185 = (v5406 - v5398)
  t186 = (v5378 | v5351)
  t187 = concat(0x0, ((v5445 == 1) ? 0x1 : 0x0))
  t188 = (v5458 ^ v5456)
  t189 = (v5460 * v5456)
  t190 = (v5471 >> 0x3c)
  t191 = (v5480 >> 0x20)
  t192 = (v5482 >> (zext<64>(extract<7:0>(v5473)) & 0x3f))
  t193 = (v5489 ^ v5467)
  t194 = (v5496 * v5456)
  t195 = (v5503 ^ v5224)
  t196 = (v5525 - v4669)
  t197 = (v5559 + v5551)
  t198 = (v5398 + v5569)
  t199 = (v5587 + v5579)
  t200 = (v5633 * v5635)
  t201 = (v5635 - v5109)
  t202 = (v5689 * v5643)
  t203 = (v5637 - v5641)
  t204 = (v5709 - v5696)
  t205 = (v5696 + v5641)
  t206 = (v5758 | v4239)
  t207 = (v5760 | v4159)
  t208 = concat(0x0, ((v5779 == 0) ? 0x1 : 0x0))
  t209 = concat(0x0, (((v5779 == 0) ? 0x1 : 0x0) & 0x88))
  t210 = (v5832 - v4579)
  t211 = (v5848 + v5840)
  t212 = (v5860 | v5680)
  t213 = (v5889 * v5680)
  t214 = (v5876 - v5897)
  t215 = (v5931 + v5912)
  t216 = zext<?>(v5953)
  t217 = (v5963 * v5956)
  t218 = (v5992 * v5994)
  t219 = (v5994 - v6000)
  t220 = (v5901 * v6002)
  t221 = (v6010 + v6000)
  t222 = (v6026 - v6014)
  t223 = (v6041 + v6033)
  t224 = (v5996 - v6014)
  t225 = (v6106 * v5956)
  t226 = (v6135 * v5956)
  t227 = (v6143 + v6133)
  t228 = (v6177 - v6170)
  t229 = (v6187 + v6179)
  t230 = (v6189 * v5956)
  t231 = (v6203 + v6197)
  t232 = (v6238 - v6230)
  t233 = (v6252 - v6230)
  t234 = (v6270 + v6262)
  t235 = (v6230 + v6284)
  t236 = (v6302 + v6294)
  t237 = (v6331 + v5036)
  t238 = (v6394 + v6386)
  t239 = (v6408 + v5897)
  t240 = (v6440 + v6432)
  t241 = (v6442 + v5612)
  t242 = extract<63:56>(v2048)
  t243 = extract<55:48>(v2048)
  t244 = extract<47:40>(v2048)
  t245 = extract<39:32>(v2048)
  t246 = extract<31:24>(v2048)
  t247 = extract<23:16>(v2048)
  t248 = extract<15:8>(v2048)
  t249 = extract<63:56>(v2050)
  t250 = extract<55:48>(v2050)
  t251 = extract<47:40>(v2050)
  t252 = extract<39:32>(v2050)
  t253 = extract<31:24>(v2050)
  t254 = extract<23:16>(v2050)
  t255 = extract<15:8>(v2050)
  t256 = extract<63:56>(v2054)
  t257 = extract<55:48>(v2054)
  t258 = extract<47:40>(v2054)
  t259 = extract<39:32>(v2054)
  t260 = extract<31:24>(v2054)
  t261 = extract<23:16>(v2054)
  t262 = extract<15:8>(v2054)
  t263 = extract<63:56>(v2058)
  t264 = extract<55:48>(v2058)
  t265 = extract<47:40>(v2058)
  t266 = extract<39:32>(v2058)
  t267 = extract<31:24>(v2058)
  t268 = extract<23:16>(v2058)
  t269 = extract<15:8>(v2058)
  t270 = extract<63:56>(v2056)
  t271 = extract<55:48>(v2056)
  t272 = extract<47:40>(v2056)
  t273 = extract<39:32>(v2056)
  t274 = extract<31:24>(v2056)
  t275 = extract<23:16>(v2056)
  t276 = extract<15:8>(v2056)
  t277 = extract<63:56>(v2051)
  t278 = extract<55:48>(v2051)
  t279 = extract<47:40>(v2051)
  t280 = extract<39:32>(v2051)
  t281 = extract<31:24>(v2051)
  t282 = extract<23:16>(v2051)
  t283 = extract<15:8>(v2051)
  t284 = extract<63:56>(v2053)
  t285 = extract<55:48>(v2053)
  t286 = extract<47:40>(v2053)
  t287 = extract<39:32>(v2053)
  t288 = extract<31:24>(v2053)
  t289 = extract<23:16>(v2053)
  t290 = extract<15:8>(v2053)
  t291 = extract<63:56>(v2055)
  t292 = extract<55:48>(v2055)
  t293 = extract<47:40>(v2055)
  t294 = extract<39:32>(v2055)
  t295 = extract<31:24>(v2055)
  t296 = extract<23:16>(v2055)
  t297 = extract<15:8>(v2055)
  t298 = extract<63:56>(v2057)
  t299 = extract<55:48>(v2057)
  t300 = extract<47:40>(v2057)
  t301 = extract<39:32>(v2057)
  t302 = extract<31:24>(v2057)
  t303 = extract<23:16>(v2057)
  t304 = extract<15:8>(v2057)
  t305 = extract<63:56>(v2403)
  t306 = extract<55:48>(v2403)
  t307 = extract<47:40>(v2403)
  t308 = extract<39:32>(v2403)
  t309 = extract<31:24>(v2403)
  t310 = extract<23:16>(v2403)
  t311 = extract<15:8>(v2403)
  t312 = extract<63:56>(v2059)
  t313 = extract<55:48>(v2059)
  t314 = extract<47:40>(v2059)
  t315 = extract<39:32>(v2059)
  t316 = extract<31:24>(v2059)
  t317 = extract<23:16>(v2059)
  t318 = extract<15:8>(v2059)
  t319 = extract<63:56>(v2049)
  t320 = extract<55:48>(v2049)
  t321 = extract<47:40>(v2049)
  t322 = extract<39:32>(v2049)
  t323 = extract<31:24>(v2049)
  t324 = extract<23:16>(v2049)
  t325 = extract<15:8>(v2049)
  t326 = extract<63:56>(v3129)
  t327 = extract<55:48>(v3129)
  t328 = extract<47:40>(v3129)
  t329 = extract<39:32>(v3129)
  t330 = extract<31:24>(v3129)
  t331 = extract<23:16>(v3129)
  t332 = extract<15:8>(v3129)
  t333 = extract<63:56>(v3148)
  t334 = extract<55:48>(v3148)
  t335 = extract<47:40>(v3148)
  t336 = extract<39:32>(v3148)
  t337 = extract<31:24>(v3148)
  t338 = extract<23:16>(v3148)
  t339 = extract<15:8>(v3148)
  t340 = (v4008 - v4015)
  t341 = (extract<31:0>(v4032) & extract<31:0>(v3957))
  t342 = extract<63:56>(v4159)
  t343 = extract<55:48>(v4159)
  t344 = extract<47:40>(v4159)
  t345 = extract<39:32>(v4159)
  t346 = extract<31:24>(v4159)
  t347 = extract<23:16>(v4159)
  t348 = extract<15:8>(v4159)
  t349 = extract<63:56>(v4239)
  t350 = extract<55:48>(v4239)
  t351 = extract<47:40>(v4239)
  t352 = extract<39:32>(v4239)
  t353 = extract<31:24>(v4239)
  t354 = extract<23:16>(v4239)
  t355 = extract<15:8>(v4239)
  t356 = extract<63:56>(v4376)
  t357 = extract<55:48>(v4376)
  t358 = extract<47:40>(v4376)
  t359 = extract<39:32>(v4376)
  t360 = extract<31:24>(v4376)
  t361 = extract<23:16>(v4376)
  t362 = extract<15:8>(v4376)
  t363 = extract<63:56>(v4402)
  t364 = extract<55:48>(v4402)
  t365 = extract<47:40>(v4402)
  t366 = extract<39:32>(v4402)
  t367 = extract<31:24>(v4402)
  t368 = extract<23:16>(v4402)
  t369 = extract<15:8>(v4402)
  t370 = extract<63:56>(v4472)
  t371 = extract<55:48>(v4472)
  t372 = extract<47:40>(v4472)
  t373 = extract<39:32>(v4472)
  t374 = extract<31:24>(v4472)
  t375 = extract<23:16>(v4472)
  t376 = extract<15:8>(v4472)
  t377 = (0x1 & ((v4317 == 1) ? 0x1 : 0x0))
  t378 = zext<?>(v4494)
  t379 = (extract<31:0>(v4492) & v4495)
  t380 = extract<63:56>(v4499)
  t381 = extract<55:48>(v4499)
  t382 = extract<47:40>(v4499)
  t383 = extract<39:32>(v4499)
  t384 = extract<31:24>(v4498)
  t385 = extract<23:16>(v4498)
  t386 = extract<15:8>(v4498)
  t387 = extract<63:56>(v4579)
  t388 = extract<55:48>(v4579)
  t389 = extract<47:40>(v4579)
  t390 = extract<39:32>(v4579)
  t391 = extract<31:24>(v4579)
  t392 = extract<23:16>(v4579)
  t393 = extract<15:8>(v4579)
  t394 = extract<63:56>(v4374)
  t395 = extract<55:48>(v4374)
  t396 = extract<47:40>(v4374)
  t397 = extract<39:32>(v4374)
  t398 = extract<31:24>(v4374)
  t399 = extract<23:16>(v4374)
  t400 = extract<15:8>(v4374)
  t401 = extract<63:56>(v5036)
  t402 = extract<55:48>(v5036)
  t403 = extract<47:40>(v5036)
  t404 = extract<39:32>(v5036)
  t405 = extract<31:24>(v5036)
  t406 = extract<23:16>(v5036)
  t407 = extract<15:8>(v5036)
  t408 = extract<63:56>(v5507)
  t409 = extract<55:48>(v5507)
  t410 = extract<47:40>(v5507)
  t411 = extract<39:32>(v5507)
  t412 = extract<31:24>(v5507)
  t413 = extract<23:16>(v5507)
  t414 = extract<15:8>(v5507)
  t415 = extract<63:56>(v5612)
  t416 = extract<55:48>(v5612)
  t417 = extract<47:40>(v5612)
  t418 = extract<39:32>(v5612)
  t419 = extract<31:24>(v5612)
  t420 = extract<23:16>(v5612)
  t421 = extract<15:8>(v5612)
  t422 = extract<63:56>(v5620)
  t423 = extract<55:48>(v5620)
  t424 = extract<47:40>(v5620)
  t425 = extract<39:32>(v5620)
  t426 = extract<31:24>(v5620)
  t427 = extract<23:16>(v5620)
  t428 = extract<15:8>(v5620)
  t429 = extract<63:56>(v5750)
  t430 = extract<55:48>(v5750)
  t431 = extract<47:40>(v5750)
  t432 = extract<39:32>(v5750)
  t433 = extract<31:24>(v5750)
  t434 = extract<23:16>(v5750)
  t435 = extract<15:8>(v5750)
  t436 = extract<63:56>(v5912)
  t437 = extract<55:48>(v5912)
  t438 = extract<47:40>(v5912)
  t439 = extract<39:32>(v5912)
  t440 = extract<31:24>(v5912)
  t441 = extract<23:16>(v5912)
  t442 = extract<15:8>(v5912)
  t443 = (((v5779 == 0) ? 0x1 : 0x0) & 0x88)
  t444 = zext<?>(v5952)
  t445 = extract<63:56>(v5971)
  t446 = extract<55:48>(v5971)
  t447 = extract<47:40>(v5971)
  t448 = extract<39:32>(v5971)
  t449 = extract<31:24>(v5971)
  t450 = extract<23:16>(v5971)
  t451 = extract<15:8>(v5971)
  t452 = extract<63:56>(v6087)
  t453 = extract<55:48>(v6087)
  t454 = extract<47:40>(v6087)
  t455 = extract<39:32>(v6087)
  t456 = extract<31:24>(v6087)
  t457 = extract<23:16>(v6087)
  t458 = extract<15:8>(v6087)
  t459 = extract<63:56>(v6112)
  t460 = extract<55:48>(v6112)
  t461 = extract<47:40>(v6112)
  t462 = extract<39:32>(v6112)
  t463 = extract<31:24>(v6112)
  t464 = extract<23:16>(v6112)
  t465 = extract<15:8>(v6112)
  t466 = extract<63:56>(v6147)
  t467 = extract<55:48>(v6147)
  t468 = extract<47:40>(v6147)
  t469 = extract<39:32>(v6147)
  t470 = extract<31:24>(v6147)
  t471 = extract<23:16>(v6147)
  t472 = extract<15:8>(v6147)
  t473 = extract<63:56>(v6211)
  t474 = extract<55:48>(v6211)
  t475 = extract<47:40>(v6211)
  t476 = extract<39:32>(v6211)
  t477 = extract<31:24>(v6211)
  t478 = extract<23:16>(v6211)
  t479 = extract<15:8>(v6211)
  t480 = extract<63:56>(v6312)
  t481 = extract<55:48>(v6312)
  t482 = extract<47:40>(v6312)
  t483 = extract<39:32>(v6312)
  t484 = extract<31:24>(v6312)
  t485 = extract<23:16>(v6312)
  t486 = extract<15:8>(v6312)
  t487 = extract<7:0>(v6518)
  t488 = (0x2 * extract<7:0>(v6518))
  t489 = (0x3 * extract<7:0>(v6518))
  t490 = (0x4 * extract<7:0>(v6518))
  t491 = (0x5 * extract<7:0>(v6518))
  t492 = (0x6 * extract<7:0>(v6518))
  t493 = (0x7 * extract<7:0>(v6518))
  t494 = (0x8 * extract<7:0>(v6518))
  t495 = (0x9 * extract<7:0>(v6518))
  t496 = (0xa * extract<7:0>(v6518))
  t497 = (0xb * extract<7:0>(v6518))
  t498 = (0xc * extract<7:0>(v6518))
  t499 = (0xd * extract<7:0>(v6518))
  t500 = (0xe * extract<7:0>(v6518))
  t501 = (0xf * extract<7:0>(v6518))
  t502 = (0x10 * extract<7:0>(v6518))
  t503 = (0x11 * extract<7:0>(v6518))
  t504 = (0x12 * extract<7:0>(v6518))
  t505 = (0x13 * extract<7:0>(v6518))
  t506 = (0x14 * extract<7:0>(v6518))
  t507 = (0x15 * extract<7:0>(v6518))
  t508 = (0x16 * extract<7:0>(v6518))
  t509 = (0x17 * extract<7:0>(v6518))
  t510 = (0x18 * extract<7:0>(v6518))
  t511 = (0x19 * extract<7:0>(v6518))
  t512 = (0x1a * extract<7:0>(v6518))
  t513 = (0x1b * extract<7:0>(v6518))
  t514 = (0x1c * extract<7:0>(v6518))
  t515 = (0x1d * extract<7:0>(v6518))
  t516 = (0x1e * extract<7:0>(v6518))
  t517 = (0x1f * extract<7:0>(v6518))
  t518 = (0x20 * extract<7:0>(v6518))
  t519 = (0x21 * extract<7:0>(v6518))
  t520 = (0x22 * extract<7:0>(v6518))
  t521 = (0x23 * extract<7:0>(v6518))
  t522 = (0x24 * extract<7:0>(v6518))
  t523 = (0x25 * extract<7:0>(v6518))
  t524 = (0x26 * extract<7:0>(v6518))
  t525 = (0x27 * extract<7:0>(v6518))
  t526 = (0x28 * extract<7:0>(v6518))
  t527 = (0x29 * extract<7:0>(v6518))
  t528 = (0x2a * extract<7:0>(v6518))
  t529 = (0x2b * extract<7:0>(v6518))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423de1b1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e93e55: mov rbp, rsp
    rbp = v2783;

    // 0x141e93e5f: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141e93e67: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x141e93e86: mov rax, rdx
    rax = v2820;

    // 0x141e93eed: add r9, rsi
    r9 = v2949;

    // 0x141e93f40: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141e93f4f: add rdi, rsi
    rdi = v3060;

    // 0x141e93f5b: mov rdi, rdx
    rdi = v3054;

    // 0x141e93f5e: mov r9, rdx
    r9 = v3054;

    // 0x141e93f64: mov rax, rdx
    rax = v3054;

    // 0x141e93f75: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141e93f7a: add rcx, r8
    rcx = v3127;

    // 0x141e93f84: add r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x141e93f9a: mov rcx, r8
    rcx = v3167;

    // 0x141e93fa8: mov rsi, r13
    rsi = v3180;

    // 0x141e93fb6: add rsi, r10
    rsi = v3193;

    // 0x141e93fb9: mov r11, rsi
    r11 = v3197;

    // 0x141e93fbc: add rsi, rcx
    rsi = v3173;

    // 0x141e9402f: mov r13, rdx
    r13 = v3224;

    // 0x141e940db: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141e940ed: mov r8, rdx
    r8 = v3688;

    // 0x141e940f0: xor r8, rax
    r8 = t1;

    // 0x141e940f3: imul r8, rax
    r8 = t2;

    // 0x141e940f7: mov rcx, r8
    rcx = v3701;

    // 0x141e940fa: shr rcx, 0x3c
    rcx = t3;

    // 0x141e940fe: mov rsi, r8
    rsi = v3701;

    // 0x141e94101: shr rsi, 0x20
    rsi = t4;

    // 0x141e94105: shr rsi, cl
    rsi = t5;

    // 0x141e94112: mov r10, rdx
    r10 = v3688;

    // 0x141e94115: xor r10, r9
    r10 = t6;

    // 0x141e94118: imul r10, r9
    r10 = t7;

    // 0x141e9411c: mov rcx, r10
    rcx = v3741;

    // 0x141e9411f: shr rcx, 0x3c
    rcx = t8;

    // 0x141e94123: mov r11, r10
    r11 = v3741;

    // 0x141e94126: shr r11, 0x20
    r11 = t9;

    // 0x141e9412a: shr r11, cl
    r11 = t10;

    // 0x141e9412d: xor rsi, r8
    rsi = t11;

    // 0x141e94130: imul rsi, rax
    rsi = t12;

    // 0x141e94134: xor r11, r10
    r11 = t13;

    // 0x141e94137: imul r11, r9
    r11 = t14;

    // 0x141e9413b: xor r11, rsi
    r11 = t15;

    // 0x141e94148: add r8, r11
    r8 = t16;

    // 0x141e94155: mov r9, rdx
    r9 = v3688;

    // 0x141e94158: xor r9, rax
    r9 = t17;

    // 0x141e9415b: imul r9, rax
    r9 = t18;

    // 0x141e9415f: mov rcx, r9
    rcx = v3820;

    // 0x141e94162: shr rcx, 0x3c
    rcx = t19;

    // 0x141e94166: mov r10, r9
    r10 = v3820;

    // 0x141e94169: shr r10, 0x20
    r10 = t20;

    // 0x141e9416d: shr r10, cl
    r10 = t21;

    // 0x141e94170: xor r10, r9
    r10 = t22;

    // 0x141e94173: imul r10, rax
    r10 = t23;

    // 0x141e94177: xor r10, rsi
    r10 = t24;

    // 0x141e94184: xor r9, r10
    r9 = t25;

    // 0x141e94191: mov r10, rdx
    r10 = v3688;

    // 0x141e94194: xor r10, rax
    r10 = t26;

    // 0x141e94197: imul r10, rax
    r10 = t27;

    // 0x141e9419b: mov rcx, r10
    rcx = v3887;

    // 0x141e9419e: shr rcx, 0x3c
    rcx = t28;

    // 0x141e941a2: mov r11, r10
    r11 = v3887;

    // 0x141e941a5: shr r11, 0x20
    r11 = t29;

    // 0x141e941a9: shr r11, cl
    r11 = t30;

    // 0x141e941ac: xor r11, r10
    r11 = t31;

    // 0x141e941af: imul r11, rax
    r11 = t32;

    // 0x141e941b3: xor r11, rsi
    r11 = t33;

    // 0x141e941c0: xor rcx, r11
    rcx = t34;

    // 0x141e941c5: or rcx, r9
    rcx = t35;

    // 0x141e941c8: sete al
    rax = t36;

    // 0x141e941d5: xor rdx, r9
    rdx = t37;

    // 0x141e941d8: imul rdx, r9
    rdx = t38;

    // 0x141e941dc: mov rcx, rdx
    rcx = v3968;

    // 0x141e941df: shr rcx, 0x3c
    rcx = t39;

    // 0x141e941e3: mov r10, rdx
    r10 = v3968;

    // 0x141e941e6: shr r10, 0x20
    r10 = t40;

    // 0x141e941ea: shr r10, cl
    r10 = t41;

    // 0x141e941ed: xor r10, rdx
    r10 = t42;

    // 0x141e941f0: imul r10, r9
    r10 = t43;

    // 0x141e941f4: xor r10, rsi
    r10 = t44;

    // 0x141e94206: sete dl
    rdx = t45;

    // 0x141e94209: and edx, eax
    rdx = t46;

    // 0x141e9420b: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141e9421d: mov r10, rsi
    r10 = v4042;

    // 0x141e94220: xor r10, r9
    r10 = t47;

    // 0x141e94223: imul r10, r9
    r10 = t48;

    // 0x141e94227: mov rcx, r10
    rcx = v4055;

    // 0x141e9422a: shr rcx, 0x3c
    rcx = t49;

    // 0x141e9422e: mov rax, r10
    rax = v4055;

    // 0x141e94231: shr rax, 0x20
    rax = t50;

    // 0x141e94235: shr rax, cl
    rax = t51;

    // 0x141e94238: imul rdx, r8
    rdx = t52;

    // 0x141e9423c: xor rax, r10
    rax = t53;

    // 0x141e9423f: imul rax, r9
    rax = t54;

    // 0x141e9424d: mov r10, rsi
    r10 = v4042;

    // 0x141e94250: xor r10, r9
    r10 = t55;

    // 0x141e94253: imul r10, r9
    r10 = t56;

    // 0x141e94257: mov rcx, r10
    rcx = v4110;

    // 0x141e9425a: shr rcx, 0x3c
    rcx = t57;

    // 0x141e9425e: mov r8, r10
    r8 = v4110;

    // 0x141e94261: shr r8, 0x20
    r8 = t58;

    // 0x141e94265: shr r8, cl
    r8 = t59;

    // 0x141e94268: xor r8, r10
    r8 = t60;

    // 0x141e9426b: imul r8, r9
    r8 = t61;

    // 0x141e9426f: xor rax, r8
    rax = t62;

    // 0x141e9427c: xor rcx, rax
    rcx = t63;

    // 0x141e9427f: mov rdi, rcx
    rdi = v4159;

    // 0x141e94293: mov r9, rsi
    r9 = v4042;

    // 0x141e94296: xor r9, rax
    r9 = t64;

    // 0x141e94299: imul r9, rax
    r9 = t65;

    // 0x141e9429d: mov rcx, r9
    rcx = v4190;

    // 0x141e942a0: shr rcx, 0x3c
    rcx = t66;

    // 0x141e942a4: mov r10, r9
    r10 = v4190;

    // 0x141e942a7: shr r10, 0x20
    r10 = t67;

    // 0x141e942ab: shr r10, cl
    r10 = t68;

    // 0x141e942ae: xor r10, r9
    r10 = t69;

    // 0x141e942b1: imul r10, rax
    r10 = t70;

    // 0x141e942b5: xor r10, r8
    r10 = t71;

    // 0x141e942c2: xor rax, r10
    rax = t72;

    // 0x141e942c5: mov r11, rax
    r11 = v4239;

    // 0x141e942cf: mov rax, qword ptr [rbp - 0x38]
    rax = v2807;

    // 0x141e942f5: sub r9, rdx
    r9 = t73;

    // 0x141e942f8: imul r9, rcx
    r9 = v4298;

    // 0x141e942fc: mov rax, rdi
    rax = v4166;

    // 0x141e942ff: or rax, r11
    rax = t74;

    // 0x141e94302: sete al
    rax = t75;

    // 0x141e9430f: mov r11, rsi
    r11 = v4042;

    // 0x141e94312: xor r11, rdi
    r11 = t76;

    // 0x141e94315: imul r11, rdi
    r11 = t77;

    // 0x141e94319: mov rcx, r11
    rcx = v4332;

    // 0x141e9431c: shr rcx, 0x3c
    rcx = t78;

    // 0x141e94320: mov r14, r11
    r14 = v4332;

    // 0x141e94323: shr r14, 0x20
    r14 = t79;

    // 0x141e94327: shr r14, cl
    r14 = t80;

    // 0x141e9432a: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141e94332: mov rbx, qword ptr [r12 + 8]
    rbx = v2048;

    // 0x141e94337: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141e94340: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141e9434f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141e9435e: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x141e94377: mov r15, qword ptr [rbp - 0x60]
    r15 = v2998;

    // 0x141e9437b: mov r13, qword ptr [rbp - 8]
    r13 = v2957;

    // 0x141e94383: xor r14, r11
    r14 = t81;

    // 0x141e94386: imul r14, rdi
    r14 = t82;

    // 0x141e9438a: and r10b, al
    r10 = t83;

    // 0x141e9438d: xor r14, r8
    r14 = t84;

    // 0x141e9439a: xor rax, r14
    rax = t85;

    // 0x141e943a6: sete cl
    rcx = t86;

    // 0x141e943a9: movzx eax, r10b
    rax = t87;

    // 0x141e943ad: and ecx, eax
    rcx = t88;

    // 0x141e943af: mov rdi, rcx
    rdi = v4499;

    // 0x141e943c3: xor rsi, rax
    rsi = t89;

    // 0x141e943c6: imul rsi, rax
    rsi = t90;

    // 0x141e943ca: mov rcx, rsi
    rcx = v4528;

    // 0x141e943cd: shr rcx, 0x3c
    rcx = t91;

    // 0x141e943d5: mov r10, rsi
    r10 = v4528;

    // 0x141e943d8: shr r10, 0x20
    r10 = t92;

    // 0x141e943dc: shr r10, cl
    r10 = t93;

    // 0x141e943df: xor r10, rsi
    r10 = t94;

    // 0x141e943e2: imul r10, rax
    r10 = t95;

    // 0x141e943e6: xor r10, r8
    r10 = t96;

    // 0x141e943ed: add r9, rdx
    r9 = t97;

    // 0x141e943f0: mov rax, r10
    rax = v4579;

    // 0x141e943f3: sub rax, r9
    rax = t98;

    // 0x141e94400: add r14, rax
    r14 = t99;

    // 0x141e94403: imul r14, rdi
    r14 = t100;

    // 0x141e94411: mov rsi, rbx
    rsi = v4374;

    // 0x141e94414: xor rsi, rdx
    rsi = t101;

    // 0x141e94417: imul rsi, rdx
    rsi = t102;

    // 0x141e9441b: mov rcx, rsi
    rcx = v4640;

    // 0x141e9441e: shr rcx, 0x3c
    rcx = t103;

    // 0x141e94422: mov rax, rsi
    rax = v4640;

    // 0x141e94425: shr rax, 0x20
    rax = t104;

    // 0x141e94429: shr rax, cl
    rax = t105;

    // 0x141e9442c: add r14, r9
    r14 = t106;

    // 0x141e9442f: xor rax, rsi
    rax = t107;

    // 0x141e94432: imul rax, rdx
    rax = t108;

    // 0x141e94440: mov rsi, rbx
    rsi = v4374;

    // 0x141e94443: xor rsi, rdx
    rsi = t109;

    // 0x141e94446: imul rsi, rdx
    rsi = t110;

    // 0x141e9444a: mov rcx, rsi
    rcx = v4699;

    // 0x141e9444d: shr rcx, 0x3c
    rcx = t111;

    // 0x141e94451: mov rdi, rsi
    rdi = v4699;

    // 0x141e94454: shr rdi, 0x20
    rdi = t112;

    // 0x141e94458: shr rdi, cl
    rdi = t113;

    // 0x141e9445b: xor rdi, rsi
    rdi = t114;

    // 0x141e9445e: imul rdi, rdx
    rdi = t115;

    // 0x141e94462: xor rdi, rax
    rdi = t116;

    // 0x141e9446f: xor rdx, rdi
    rdx = t117;

    // 0x141e9447c: mov r8, rbx
    r8 = v4374;

    // 0x141e9447f: xor r8, rdi
    r8 = t118;

    // 0x141e94482: imul r8, rdi
    r8 = t119;

    // 0x141e94486: mov rcx, r8
    rcx = v4766;

    // 0x141e94489: shr rcx, 0x3c
    rcx = t120;

    // 0x141e9448d: mov rsi, r8
    rsi = v4766;

    // 0x141e94490: shr rsi, 0x20
    rsi = t121;

    // 0x141e94494: shr rsi, cl
    rsi = t122;

    // 0x141e94497: xor rsi, r8
    rsi = t123;

    // 0x141e9449a: imul rsi, rdi
    rsi = t124;

    // 0x141e9449e: xor rsi, rax
    rsi = t125;

    // 0x141e944ab: mov r8, rbx
    r8 = v4374;

    // 0x141e944ae: mov r10, rbx
    r10 = v4374;

    // 0x141e944b5: xor r8, rdi
    r8 = t126;

    // 0x141e944b8: imul r8, rdi
    r8 = t127;

    // 0x141e944bc: mov rcx, r8
    rcx = v4837;

    // 0x141e944bf: shr rcx, 0x3c
    rcx = t128;

    // 0x141e944c3: mov r9, r8
    r9 = v4837;

    // 0x141e944c6: shr r9, 0x20
    r9 = t129;

    // 0x141e944ca: shr r9, cl
    r9 = t130;

    // 0x141e944d7: xor rcx, rsi
    rcx = t131;

    // 0x141e944da: or rcx, rdx
    rcx = t132;

    // 0x141e944dd: xor r9, r8
    r9 = t133;

    // 0x141e944e0: imul r9, rdi
    r9 = t134;

    // 0x141e944e4: xor r9, rax
    r9 = t135;

    // 0x141e944f1: xor rdx, r9
    rdx = t136;

    // 0x141e944f4: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2807;

    // 0x141e944fa: mov r9, qword ptr [rbp - 0x10]
    r9 = v2865;

    // 0x141e9450b: sub r11, r14
    r11 = t137;

    // 0x141e9451f: or rdx, rcx
    rdx = t138;

    // 0x141e94522: sete sil
    rsi = t139;

    // 0x141e94530: mov r8, r10
    r8 = v4817;

    // 0x141e94533: xor r8, rdx
    r8 = t140;

    // 0x141e94536: imul r8, rdx
    r8 = t141;

    // 0x141e9453a: mov rcx, r8
    rcx = v4976;

    // 0x141e9453d: shr rcx, 0x3c
    rcx = t142;

    // 0x141e94541: mov r10, r8
    r10 = v4976;

    // 0x141e94544: shr r10, 0x20
    r10 = t143;

    // 0x141e94548: shr r10, cl
    r10 = t144;

    // 0x141e9454b: mov rcx, r9
    rcx = v4913;

    // 0x141e94554: xor r10, r8
    r10 = t145;

    // 0x141e94557: imul r10, rdx
    r10 = t146;

    // 0x141e9455b: xor r10, rax
    r10 = t147;

    // 0x141e94565: mov rax, r10
    rax = v5036;

    // 0x141e94568: sub rax, r14
    rax = t148;

    // 0x141e9456b: sub rax, r11
    rax = v5056;

    // 0x141e94578: add r10, rax
    r10 = t149;

    // 0x141e94591: mov r12, rcx
    r12 = v5103;

    // 0x141e9459e: mov r13, qword ptr [rbp - 0x40]
    r13 = v4376;

    // 0x141e945a2: mov rdx, r13
    rdx = v5109;

    // 0x141e945a5: xor rdx, rax
    rdx = t150;

    // 0x141e945a8: imul rdx, rax
    rdx = t151;

    // 0x141e945ac: mov rcx, rdx
    rcx = v5120;

    // 0x141e945af: shr rcx, 0x3c
    rcx = t152;

    // 0x141e945b3: mov r8, rdx
    r8 = v5120;

    // 0x141e945b6: shr r8, 0x20
    r8 = t153;

    // 0x141e945ba: shr r8, cl
    r8 = t154;

    // 0x141e945c7: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3670;

    // 0x141e945cb: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3068;

    // 0x141e945d3: xor r8, rdx
    r8 = t155;

    // 0x141e945d6: imul r8, rax
    r8 = t156;

    // 0x141e945e4: mov r9, r13
    r9 = v5109;

    // 0x141e945e7: xor r9, rax
    r9 = t157;

    // 0x141e945ea: imul r9, rax
    r9 = t158;

    // 0x141e945ee: mov rcx, r9
    rcx = v5188;

    // 0x141e945f1: shr rcx, 0x3c
    rcx = t159;

    // 0x141e945f5: mov rdx, r9
    rdx = v5188;

    // 0x141e945f8: shr rdx, 0x20
    rdx = t160;

    // 0x141e945fc: shr rdx, cl
    rdx = t161;

    // 0x141e945ff: xor rdx, r9
    rdx = t162;

    // 0x141e94602: imul rdx, rax
    rdx = t163;

    // 0x141e94606: xor r8, rdx
    r8 = t164;

    // 0x141e94613: xor rsi, r8
    rsi = t165;

    // 0x141e94620: mov rax, r13
    rax = v5109;

    // 0x141e94623: xor rax, r9
    rax = t166;

    // 0x141e94626: imul rax, r9
    rax = t167;

    // 0x141e9462a: mov rcx, rax
    rcx = v5255;

    // 0x141e9462d: shr rcx, 0x3c
    rcx = t168;

    // 0x141e94631: mov r8, rax
    r8 = v5255;

    // 0x141e94634: shr r8, 0x20
    r8 = t169;

    // 0x141e94638: shr r8, cl
    r8 = t170;

    // 0x141e9463b: xor r8, rax
    r8 = t171;

    // 0x141e9463e: imul r8, r9
    r8 = t172;

    // 0x141e94642: xor r8, rdx
    r8 = t173;

    // 0x141e9464f: mov rax, r13
    rax = v5109;

    // 0x141e94652: xor rax, rdi
    rax = t174;

    // 0x141e94655: imul rax, rdi
    rax = t175;

    // 0x141e94659: mov rcx, rax
    rcx = v5313;

    // 0x141e9465c: shr rcx, 0x3c
    rcx = t176;

    // 0x141e94660: mov r9, rax
    r9 = v5313;

    // 0x141e94663: shr r9, 0x20
    r9 = t177;

    // 0x141e94667: shr r9, cl
    r9 = t178;

    // 0x141e94674: xor rcx, r8
    rcx = t179;

    // 0x141e94677: or rcx, rsi
    rcx = t180;

    // 0x141e9467a: xor r9, rax
    r9 = t181;

    // 0x141e9467d: imul r9, rdi
    r9 = t182;

    // 0x141e94681: xor r9, rdx
    r9 = t183;

    // 0x141e9468e: xor rsi, r9
    rsi = t184;

    // 0x141e94693: mov r9, r12
    r9 = v5105;

    // 0x141e9469d: add r8, r14
    r8 = v4669;

    // 0x141e946aa: sub rax, r8
    rax = t185;

    // 0x141e946bb: or rsi, rcx
    rsi = t186;

    // 0x141e946be: sete dil
    rdi = t187;

    // 0x141e946cf: mov rdi, r13
    rdi = v5109;

    // 0x141e946d2: xor rdi, rsi
    rdi = t188;

    // 0x141e946d5: imul rdi, rsi
    rdi = t189;

    // 0x141e946d9: mov rcx, rdi
    rcx = v5467;

    // 0x141e946dc: shr rcx, 0x3c
    rcx = t190;

    // 0x141e946e0: mov rbx, rdi
    rbx = v5467;

    // 0x141e946e3: shr rbx, 0x20
    rbx = t191;

    // 0x141e946e7: shr rbx, cl
    rbx = t192;

    // 0x141e946ea: xor rbx, rdi
    rbx = t193;

    // 0x141e946ed: imul rbx, rsi
    rbx = t194;

    // 0x141e946f1: xor rbx, rdx
    rbx = t195;

    // 0x141e946f8: mov rcx, rbx
    rcx = v5507;

    // 0x141e946fb: sub rcx, r14
    rcx = t196;

    // 0x141e946fe: sub rcx, r11
    rcx = v5527;

    // 0x141e94701: sub rcx, r10
    rcx = v5535;

    // 0x141e94704: sub rcx, rax
    rcx = v5543;

    // 0x141e94711: add rdx, rcx
    rdx = t197;

    // 0x141e94714: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4361;

    // 0x141e94718: add r8, rdi
    r8 = t198;

    // 0x141e9471b: add r8, rax
    r8 = v5571;

    // 0x141e94728: add rax, r8
    rax = t199;

    // 0x141e94733: add rax, rdx
    rax = v5589;

    // 0x141e94736: mov r10, rax
    r10 = v5612;

    // 0x141e94747: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4374;

    // 0x141e9474b: imul rdx, rbx
    rdx = t200;

    // 0x141e9474f: mov r11, r13
    r11 = v5109;

    // 0x141e94752: sub rbx, r13
    rbx = t201;

    // 0x141e9475e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2921;

    // 0x141e94762: or rsi, rcx
    rsi = v5662;

    // 0x141e94765: mov r13, qword ptr [rbp - 0x88]
    r13 = v4932;

    // 0x141e9476c: or r13, qword ptr [rbp - 0x10]
    r13 = v5007;

    // 0x141e94770: mov r8, qword ptr [rbp - 0x98]
    r8 = v4499;

    // 0x141e94777: or rsi, r8
    rsi = v5680;

    // 0x141e9477a: or rsi, r13
    rsi = v5682;

    // 0x141e9477d: imul rsi, rbx
    rsi = t202;

    // 0x141e94781: mov rbx, r9
    rbx = v5449;

    // 0x141e94784: or rbx, r15
    rbx = v5416;

    // 0x141e94787: sub rdx, r11
    rdx = t203;

    // 0x141e9478a: sub rdx, rsi
    rdx = t204;

    // 0x141e9478d: add rsi, r11
    rsi = t205;

    // 0x141e94794: mov r11, rbx
    r11 = v5702;

    // 0x141e9479b: add rdx, rsi
    rdx = v5725;

    // 0x141e9479e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4472;

    // 0x141e947a2: or rsi, qword ptr [rbp - 0xa0]
    rsi = t206;

    // 0x141e947ab: or rsi, qword ptr [rbp - 0xa8]
    rsi = t207;

    // 0x141e947b2: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2673;

    // 0x141e947bd: setne bl
    rbx = t208;

    // 0x141e947c0: or bl, cl
    rbx = t208;

    // 0x141e947c2: and bl, al
    rbx = t209;

    // 0x141e947ce: mov r9, qword ptr [rbp - 0x38]
    r9 = v2807;

    // 0x141e947d8: sub rax, qword ptr [rbp - 8]
    rax = t210;

    // 0x141e947e6: add rsi, rax
    rsi = t211;

    // 0x141e947f3: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4278;

    // 0x141e947fa: imul rdi, rdx
    rdi = v5858;

    // 0x141e9480f: imul rcx, rdx
    rcx = v5868;

    // 0x141e94813: or rdx, r8
    rdx = t212;

    // 0x141e94823: imul r12, r8
    r12 = t213;

    // 0x141e94827: or rdx, r13
    rdx = v5880;

    // 0x141e9482e: sub rcx, r12
    rcx = t214;

    // 0x141e9483f: add r15, rcx
    r15 = t215;

    // 0x141e94846: or r13, r11
    r13 = v5737;

    // 0x141e94849: movzx r10d, bl
    r10 = t216;

    // 0x141e9484d: or r13, r10
    r13 = v5954;

    // 0x141e94850: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3129;

    // 0x141e94857: imul r10, r13
    r10 = t217;

    // 0x141e9485b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2998;

    // 0x141e9485f: add r10, rcx
    r10 = v5965;

    // 0x141e94862: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x141e94874: mov r11, qword ptr [rbp - 0x40]
    r11 = v4376;

    // 0x141e94878: imul r10, r11
    r10 = t218;

    // 0x141e9487c: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4415;

    // 0x141e94883: sub r11, rbx
    r11 = t219;

    // 0x141e94886: imul rdx, r11
    rdx = t220;

    // 0x141e9488a: add rdx, rbx
    rdx = t221;

    // 0x141e94897: mov r8, r9
    r8 = v5823;

    // 0x141e9489d: sub r11, rdx
    r11 = t222;

    // 0x141e948aa: add rbx, r11
    rbx = t223;

    // 0x141e948ad: mov r9, qword ptr [rbp - 0x70]
    r9 = v5416;

    // 0x141e948b5: sub r10, rdx
    r10 = t224;

    // 0x141e948b8: sub r10, rbx
    r10 = v6057;

    // 0x141e948bb: add rbx, rdx
    rbx = v6014;

    // 0x141e948be: mov r14, qword ptr [rbp - 0x78]
    r14 = v5449;

    // 0x141e948c6: add rbx, r10
    rbx = v6073;

    // 0x141e948cd: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3148;

    // 0x141e948d4: imul rdx, r13
    rdx = t225;

    // 0x141e948d8: add rdx, rcx
    rdx = v6108;

    // 0x141e948e2: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3054;

    // 0x141e948e9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3670;

    // 0x141e948f0: imul rcx, r13
    rcx = t226;

    // 0x141e948f4: add rcx, rdx
    rcx = t227;

    // 0x141e948fe: mov rbx, rax
    rbx = v5979;

    // 0x141e9490e: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4402;

    // 0x141e94915: sub rcx, rdx
    rcx = t228;

    // 0x141e94922: add r10, rcx
    r10 = t229;

    // 0x141e94925: imul r10, r13
    r10 = t230;

    // 0x141e94936: add r11, r10
    r11 = t231;

    // 0x141e94940: add rsi, qword ptr [rbp - 8]
    rsi = v4579;

    // 0x141e9494e: sub rdx, rsi
    rdx = t232;

    // 0x141e94955: mov rax, qword ptr [rbp - 0x68]
    rax = v5507;

    // 0x141e94959: sub rax, rsi
    rax = t233;

    // 0x141e9495c: sub rax, rdx
    rax = v6254;

    // 0x141e94969: add r10, rax
    r10 = t234;

    // 0x141e94970: mov r9, qword ptr [rbp - 0x48]
    r9 = v4361;

    // 0x141e94974: add rsi, r9
    rsi = t235;

    // 0x141e94977: add rsi, rdx
    rsi = v6286;

    // 0x141e94984: add rdx, rsi
    rdx = t236;

    // 0x141e94987: add rdx, r10
    rdx = v6304;

    // 0x141e9499b: add rdx, qword ptr [rbp - 0x90]
    rdx = t237;

    // 0x141e949a7: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4389;

    // 0x141e949be: add rsi, rdx
    rsi = v6357;

    // 0x141e949c8: mov rax, qword ptr [rbp - 0x30]
    rax = v5912;

    // 0x141e949cc: sub rax, r15
    rax = v6384;

    // 0x141e949d9: add rdx, rax
    rdx = t238;

    // 0x141e949e4: add rdi, r12
    rdi = t239;

    // 0x141e949e7: add rdi, r15
    rdi = v6416;

    // 0x141e949ea: add rdi, rdx
    rdi = v6424;

    // 0x141e949f7: add rax, rdi
    rax = t240;

    // 0x141e949fa: add rax, qword ptr [rbp - 0x28]
    rax = t241;

    // 0x141e949fe: mov r12, rbx
    r12 = v6166;

    // 0x141e94a08: pop rbp
    rbp = v2057;

    // 0x14039a58a: mov rsp, r12
    rsp = v6458;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5750;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5971;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6087;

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
    r9 = v6112;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6147;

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
    rdx = v6211;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039a59a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t242;
    *(uint8_t*)0x7fff001fee4e = t243;
    *(uint8_t*)0x7fff001fee4d = t244;
    *(uint8_t*)0x7fff001fee4c = t245;
    *(uint8_t*)0x7fff001fee4b = t246;
    *(uint8_t*)0x7fff001fee4a = t247;
    *(uint8_t*)0x7fff001fee49 = t248;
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
    *(uint8_t*)0x7fff001fee77 = t249;
    *(uint8_t*)0x7fff001fee76 = t250;
    *(uint8_t*)0x7fff001fee75 = t251;
    *(uint8_t*)0x7fff001fee74 = t252;
    *(uint8_t*)0x7fff001fee73 = t253;
    *(uint8_t*)0x7fff001fee72 = t254;
    *(uint8_t*)0x7fff001fee71 = t255;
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
    *(uint8_t*)0x7fff001fee97 = t256;
    *(uint8_t*)0x7fff001fee96 = t257;
    *(uint8_t*)0x7fff001fee95 = t258;
    *(uint8_t*)0x7fff001fee94 = t259;
    *(uint8_t*)0x7fff001fee93 = t260;
    *(uint8_t*)0x7fff001fee92 = t261;
    *(uint8_t*)0x7fff001fee91 = t262;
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
    *(uint8_t*)0x7fff001feecf = t263;
    *(uint8_t*)0x7fff001feece = t264;
    *(uint8_t*)0x7fff001feecd = t265;
    *(uint8_t*)0x7fff001feecc = t266;
    *(uint8_t*)0x7fff001feecb = t267;
    *(uint8_t*)0x7fff001feeca = t268;
    *(uint8_t*)0x7fff001feec9 = t269;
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
    *(uint8_t*)0x7fff001fee27 = t270;
    *(uint8_t*)0x7fff001fee26 = t271;
    *(uint8_t*)0x7fff001fee25 = t272;
    *(uint8_t*)0x7fff001fee24 = t273;
    *(uint8_t*)0x7fff001fee23 = t274;
    *(uint8_t*)0x7fff001fee22 = t275;
    *(uint8_t*)0x7fff001fee21 = t276;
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
    *(uint8_t*)0x7fff001fef2f = t277;
    *(uint8_t*)0x7fff001fef2e = t278;
    *(uint8_t*)0x7fff001fef2d = t279;
    *(uint8_t*)0x7fff001fef2c = t280;
    *(uint8_t*)0x7fff001fef2b = t281;
    *(uint8_t*)0x7fff001fef2a = t282;
    *(uint8_t*)0x7fff001fef29 = t283;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t284;
    *(uint8_t*)0x7fff001fef3e = t285;
    *(uint8_t*)0x7fff001fef3d = t286;
    *(uint8_t*)0x7fff001fef3c = t287;
    *(uint8_t*)0x7fff001fef3b = t288;
    *(uint8_t*)0x7fff001fef3a = t289;
    *(uint8_t*)0x7fff001fef39 = t290;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t291;
    *(uint8_t*)0x7fff001fef46 = t292;
    *(uint8_t*)0x7fff001fef45 = t293;
    *(uint8_t*)0x7fff001fef44 = t294;
    *(uint8_t*)0x7fff001fef43 = t295;
    *(uint8_t*)0x7fff001fef42 = t296;
    *(uint8_t*)0x7fff001fef41 = t297;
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
    *(uint8_t*)0x7fff001fef67 = t298;
    *(uint8_t*)0x7fff001fef66 = t299;
    *(uint8_t*)0x7fff001fef65 = t300;
    *(uint8_t*)0x7fff001fef64 = t301;
    *(uint8_t*)0x7fff001fef63 = t302;
    *(uint8_t*)0x7fff001fef62 = t303;
    *(uint8_t*)0x7fff001fef61 = t304;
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
    *(uint8_t*)0x7fff001fef97 = t305;
    *(uint8_t*)0x7fff001fef96 = t306;
    *(uint8_t*)0x7fff001fef95 = t307;
    *(uint8_t*)0x7fff001fef94 = t308;
    *(uint8_t*)0x7fff001fef93 = t309;
    *(uint8_t*)0x7fff001fef92 = t310;
    *(uint8_t*)0x7fff001fef91 = t311;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t312;
    *(uint8_t*)0x7fff001fef9e = t313;
    *(uint8_t*)0x7fff001fef9d = t314;
    *(uint8_t*)0x7fff001fef9c = t315;
    *(uint8_t*)0x7fff001fef9b = t316;
    *(uint8_t*)0x7fff001fef9a = t317;
    *(uint8_t*)0x7fff001fef99 = t318;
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
    *(uint8_t*)0x7fff001fefb7 = t319;
    *(uint8_t*)0x7fff001fefb6 = t320;
    *(uint8_t*)0x7fff001fefb5 = t321;
    *(uint8_t*)0x7fff001fefb4 = t322;
    *(uint8_t*)0x7fff001fefb3 = t323;
    *(uint8_t*)0x7fff001fefb2 = t324;
    *(uint8_t*)0x7fff001fefb1 = t325;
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

    // 0x14047e247: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423de1c2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423de1d0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1423de1e5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141e93e54: push rbp
    *(uint8_t*)0x7fff001fee37 = t298;
    *(uint8_t*)0x7fff001fee36 = t299;
    *(uint8_t*)0x7fff001fee35 = t300;
    *(uint8_t*)0x7fff001fee34 = t301;
    *(uint8_t*)0x7fff001fee33 = t302;
    *(uint8_t*)0x7fff001fee32 = t303;
    *(uint8_t*)0x7fff001fee31 = t304;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e93ea6: cmp r10, rax
    *(bytes<0>*)<sym> = 0xed44e1ed59f153d0;

    // 0x141e93ead: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2865;

    // 0x141e93ebd: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2c16d93377f535d6;

    // 0x141e93ec4: mov dword ptr [rbp - 0x20], edi
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x141e93ed3: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2c16d93377f535d5;

    // 0x141e93eda: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2921;

    // 0x141e93ef0: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2957;

    // 0x141e93efe: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x88;
    *(uint8_t*)0x7fff001fedfe = 0xd4;
    *(uint8_t*)0x7fff001fedfd = 0x14;
    *(uint8_t*)0x7fff001fedfc = 0x1f;
    *(uint8_t*)0x7fff001fedfb = 0x5b;
    *(uint8_t*)0x7fff001fedfa = 0x95;
    *(uint8_t*)0x7fff001fedf9 = 0xb3;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x141e93f12: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2998;

    // 0x141e93f52: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3068;

    // 0x141e93f67: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3054;

    // 0x141e93f7d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t326;
    *(uint8_t*)0x7fff001fed5e = t327;
    *(uint8_t*)0x7fff001fed5d = t328;
    *(uint8_t*)0x7fff001fed5c = t329;
    *(uint8_t*)0x7fff001fed5b = t330;
    *(uint8_t*)0x7fff001fed5a = t331;
    *(uint8_t*)0x7fff001fed59 = t332;
    *(uint64_t*)0x7fff001fed58 = v3129;

    // 0x141e93f8c: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t333;
    *(uint8_t*)0x7fff001fed56 = t334;
    *(uint8_t*)0x7fff001fed55 = t335;
    *(uint8_t*)0x7fff001fed54 = t336;
    *(uint8_t*)0x7fff001fed53 = t337;
    *(uint8_t*)0x7fff001fed52 = t338;
    *(uint8_t*)0x7fff001fed51 = t339;
    *(uint64_t*)0x7fff001fed50 = v3148;

    // 0x141e93ffc: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e94039: cmp r10, r11
    *(bytes<0>*)<sym> = v3193;

    // 0x141e94040: cmp rdx, r11
    *(bytes<0>*)<sym> = v3224;

    // 0x141e94066: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x13c5c34f;

    // 0x141e94095: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e9409f: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e940b1: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x1bb754a9;

    // 0x141e940d7: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xc7;
    *(uint8_t*)0x7fff001fedde = 0x76;
    *(uint8_t*)0x7fff001feddd = 0xea;
    *(uint8_t*)0x7fff001feddc = 0x95;
    *(uint8_t*)0x7fff001feddb = 0x33;
    *(uint8_t*)0x7fff001fedda = 0xc5;
    *(uint8_t*)0x7fff001fedd9 = 0xc3;
    *(uint64_t*)0x7fff001fedd8 = v3670;

    // 0x141e94203: cmp r10, rcx
    *(bytes<0>*)<sym> = t340;

    // 0x141e94209: and edx, eax
    *(bytes<0>*)<sym> = t341;

    // 0x141e94282: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t342;
    *(uint8_t*)0x7fff001fed8e = t343;
    *(uint8_t*)0x7fff001fed8d = t344;
    *(uint8_t*)0x7fff001fed8c = t345;
    *(uint8_t*)0x7fff001fed8b = t346;
    *(uint8_t*)0x7fff001fed8a = t347;
    *(uint8_t*)0x7fff001fed89 = t348;
    *(uint64_t*)0x7fff001fed88 = v4159;

    // 0x141e942c8: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t349;
    *(uint8_t*)0x7fff001fed96 = t350;
    *(uint8_t*)0x7fff001fed95 = t351;
    *(uint8_t*)0x7fff001fed94 = t352;
    *(uint8_t*)0x7fff001fed93 = t353;
    *(uint8_t*)0x7fff001fed92 = t354;
    *(uint8_t*)0x7fff001fed91 = t355;
    *(uint64_t*)0x7fff001fed90 = v4239;

    // 0x141e942e4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4278;

    // 0x141e9432e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x44;
    *(uint8_t*)0x7fff001fedee = 0xd0;
    *(uint8_t*)0x7fff001feded = 0x7d;
    *(uint8_t*)0x7fff001fedec = 0x77;
    *(uint8_t*)0x7fff001fedeb = 0x83;
    *(uint8_t*)0x7fff001fedea = 0x6c;
    *(uint8_t*)0x7fff001fede9 = 0x6a;
    *(uint64_t*)0x7fff001fede8 = v4361;

    // 0x141e9433c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t356;
    *(uint8_t*)0x7fff001fedf6 = t357;
    *(uint8_t*)0x7fff001fedf5 = t358;
    *(uint8_t*)0x7fff001fedf4 = t359;
    *(uint8_t*)0x7fff001fedf3 = t360;
    *(uint8_t*)0x7fff001fedf2 = t361;
    *(uint8_t*)0x7fff001fedf1 = t362;
    *(uint64_t*)0x7fff001fedf0 = v4376;

    // 0x141e94348: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v4389;

    // 0x141e94357: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t363;
    *(uint8_t*)0x7fff001fed76 = t364;
    *(uint8_t*)0x7fff001fed75 = t365;
    *(uint8_t*)0x7fff001fed74 = t366;
    *(uint8_t*)0x7fff001fed73 = t367;
    *(uint8_t*)0x7fff001fed72 = t368;
    *(uint8_t*)0x7fff001fed71 = t369;
    *(uint64_t*)0x7fff001fed70 = v4402;

    // 0x141e94366: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xfc;
    *(uint8_t*)0x7fff001fed7e = 0x18;
    *(uint8_t*)0x7fff001fed7d = 0xe7;
    *(uint8_t*)0x7fff001fed7c = 0x63;
    *(uint8_t*)0x7fff001fed7b = 0x4c;
    *(uint8_t*)0x7fff001fed7a = 0x7d;
    *(uint8_t*)0x7fff001fed79 = 0xa3;
    *(uint64_t*)0x7fff001fed78 = v4415;

    // 0x141e9437f: mov qword ptr [rcx + r13], r15
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4430;

    // 0x141e9439d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t370;
    *(uint8_t*)0x7fff001fee16 = t371;
    *(uint8_t*)0x7fff001fee15 = t372;
    *(uint8_t*)0x7fff001fee14 = t373;
    *(uint8_t*)0x7fff001fee13 = t374;
    *(uint8_t*)0x7fff001fee12 = t375;
    *(uint8_t*)0x7fff001fee11 = t376;
    *(uint64_t*)0x7fff001fee10 = v4472;

    // 0x141e943a9: movzx eax, r10b
    *(bytes<0>*)<sym> = t377;
    *(bytes<0>*)<sym> = t378;

    // 0x141e943ad: and ecx, eax
    *(bytes<0>*)<sym> = t379;

    // 0x141e943b2: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t380;
    *(uint8_t*)0x7fff001fed9e = t381;
    *(uint8_t*)0x7fff001fed9d = t382;
    *(uint8_t*)0x7fff001fed9c = t383;
    *(uint8_t*)0x7fff001fed9b = t384;
    *(uint8_t*)0x7fff001fed9a = t385;
    *(uint8_t*)0x7fff001fed99 = t386;
    *(uint64_t*)0x7fff001fed98 = v4499;

    // 0x141e943d1: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x141e943e9: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t387;
    *(uint8_t*)0x7fff001fee2e = t388;
    *(uint8_t*)0x7fff001fee2d = t389;
    *(uint8_t*)0x7fff001fee2c = t390;
    *(uint8_t*)0x7fff001fee2b = t391;
    *(uint8_t*)0x7fff001fee2a = t392;
    *(uint8_t*)0x7fff001fee29 = t393;
    *(uint64_t*)0x7fff001fee28 = v4579;

    // 0x141e944b1: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t394;
    *(uint8_t*)0x7fff001fedb6 = t395;
    *(uint8_t*)0x7fff001fedb5 = t396;
    *(uint8_t*)0x7fff001fedb4 = t397;
    *(uint8_t*)0x7fff001fedb3 = t398;
    *(uint8_t*)0x7fff001fedb2 = t399;
    *(uint8_t*)0x7fff001fedb1 = t400;
    *(uint64_t*)0x7fff001fedb0 = v4374;

    // 0x141e94512: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4932;

    // 0x141e94550: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5007;

    // 0x141e9455e: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t401;
    *(uint8_t*)0x7fff001feda6 = t402;
    *(uint8_t*)0x7fff001feda5 = t403;
    *(uint8_t*)0x7fff001feda4 = t404;
    *(uint8_t*)0x7fff001feda3 = t405;
    *(uint8_t*)0x7fff001feda2 = t406;
    *(uint8_t*)0x7fff001feda1 = t407;
    *(uint64_t*)0x7fff001feda0 = v5036;

    // 0x141e9458b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xc1078d883b571586;

    // 0x141e945cf: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0xc7;
    *(uint8_t*)0x7fff001ff00e = 0x76;
    *(uint8_t*)0x7fff001ff00d = 0xea;
    *(uint8_t*)0x7fff001ff00c = 0x95;
    *(uint8_t*)0x7fff001ff00b = 0x33;
    *(uint8_t*)0x7fff001ff00a = 0xc5;
    *(uint8_t*)0x7fff001ff009 = 0xc3;
    *(uint64_t*)0x7fff001ff008 = v5151;

    // 0x141e946b5: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5416;

    // 0x141e946f4: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t408;
    *(uint8_t*)0x7fff001fedce = t409;
    *(uint8_t*)0x7fff001fedcd = t410;
    *(uint8_t*)0x7fff001fedcc = t411;
    *(uint8_t*)0x7fff001fedcb = t412;
    *(uint8_t*)0x7fff001fedca = t413;
    *(uint8_t*)0x7fff001fedc9 = t414;
    *(uint64_t*)0x7fff001fedc8 = v5507;

    // 0x141e9472b: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5449;

    // 0x141e94739: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t415;
    *(uint8_t*)0x7fff001fee0e = t416;
    *(uint8_t*)0x7fff001fee0d = t417;
    *(uint8_t*)0x7fff001fee0c = t418;
    *(uint8_t*)0x7fff001fee0b = t419;
    *(uint8_t*)0x7fff001fee0a = t420;
    *(uint8_t*)0x7fff001fee09 = t421;
    *(uint64_t*)0x7fff001fee08 = v5612;

    // 0x141e94797: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5702;

    // 0x141e947b6: mov qword ptr [rsi], r10
    *(uint8_t*)0x7fff001fee47 = t422;
    *(uint8_t*)0x7fff001fee46 = t423;
    *(uint8_t*)0x7fff001fee45 = t424;
    *(uint8_t*)0x7fff001fee44 = t425;
    *(uint8_t*)0x7fff001fee43 = t426;
    *(uint8_t*)0x7fff001fee42 = t427;
    *(uint8_t*)0x7fff001fee41 = t428;
    *(uint64_t*)0x7fff001fee40 = v5620;

    // 0x141e947b9: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t429;
    *(uint8_t*)0x7fff001fee4e = t430;
    *(uint8_t*)0x7fff001fee4d = t431;
    *(uint8_t*)0x7fff001fee4c = t432;
    *(uint8_t*)0x7fff001fee4b = t433;
    *(uint8_t*)0x7fff001fee4a = t434;
    *(uint8_t*)0x7fff001fee49 = t435;
    *(uint64_t*)0x7fff001fee48 = v5750;

    // 0x141e94831: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t436;
    *(uint8_t*)0x7fff001fee06 = t437;
    *(uint8_t*)0x7fff001fee05 = t438;
    *(uint8_t*)0x7fff001fee04 = t439;
    *(uint8_t*)0x7fff001fee03 = t440;
    *(uint8_t*)0x7fff001fee02 = t441;
    *(uint8_t*)0x7fff001fee01 = t442;
    *(uint64_t*)0x7fff001fee00 = v5912;

    // 0x141e94849: movzx r10d, bl
    *(bytes<0>*)<sym> = t443;
    *(bytes<0>*)<sym> = t444;

    // 0x141e94866: mov qword ptr [rax + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t445;
    *(uint8_t*)0x7fff001fee76 = t446;
    *(uint8_t*)0x7fff001fee75 = t447;
    *(uint8_t*)0x7fff001fee74 = t448;
    *(uint8_t*)0x7fff001fee73 = t449;
    *(uint8_t*)0x7fff001fee72 = t450;
    *(uint8_t*)0x7fff001fee71 = t451;
    *(uint64_t*)0x7fff001fee70 = v5971;

    // 0x141e948c9: mov qword ptr [rax + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t452;
    *(uint8_t*)0x7fff001fee96 = t453;
    *(uint8_t*)0x7fff001fee95 = t454;
    *(uint8_t*)0x7fff001fee94 = t455;
    *(uint8_t*)0x7fff001fee93 = t456;
    *(uint8_t*)0x7fff001fee92 = t457;
    *(uint8_t*)0x7fff001fee91 = t458;
    *(uint64_t*)0x7fff001fee90 = v6087;

    // 0x141e948db: mov qword ptr [rax + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t459;
    *(uint8_t*)0x7fff001fef2e = t460;
    *(uint8_t*)0x7fff001fef2d = t461;
    *(uint8_t*)0x7fff001fef2c = t462;
    *(uint8_t*)0x7fff001fef2b = t463;
    *(uint8_t*)0x7fff001fef2a = t464;
    *(uint8_t*)0x7fff001fef29 = t465;
    *(uint64_t*)0x7fff001fef28 = v6112;

    // 0x141e948f7: mov qword ptr [rax + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t466;
    *(uint8_t*)0x7fff001fef36 = t467;
    *(uint8_t*)0x7fff001fef35 = t468;
    *(uint8_t*)0x7fff001fef34 = t469;
    *(uint8_t*)0x7fff001fef33 = t470;
    *(uint8_t*)0x7fff001fef32 = t471;
    *(uint8_t*)0x7fff001fef31 = t472;
    *(uint64_t*)0x7fff001fef30 = v6147;

    // 0x141e94939: mov qword ptr [rax + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t473;
    *(uint8_t*)0x7fff001fefb6 = t474;
    *(uint8_t*)0x7fff001fefb5 = t475;
    *(uint8_t*)0x7fff001fefb4 = t476;
    *(uint8_t*)0x7fff001fefb3 = t477;
    *(uint8_t*)0x7fff001fefb2 = t478;
    *(uint8_t*)0x7fff001fefb1 = t479;
    *(uint64_t*)0x7fff001fefb0 = v6211;

    // 0x141e9498a: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t480;
    *(uint8_t*)0x7fff001fefde = t481;
    *(uint8_t*)0x7fff001fefdd = t482;
    *(uint8_t*)0x7fff001fefdc = t483;
    *(uint8_t*)0x7fff001fefdb = t484;
    *(uint8_t*)0x7fff001fefda = t485;
    *(uint8_t*)0x7fff001fefd9 = t486;
    *(uint64_t*)0x7fff001fefd8 = v6312;

    // 0x141e949c1: mov qword ptr [rbx + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x43;
    *(uint8_t*)0x7fff001fefe1 = 0x47;
    *(uint64_t*)0x7fff001fefe0 = v6365;

    // 0x14039a58d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xa5;
    *(uint64_t*)0x7fff001fee38 = 0x14039a592;

    // 0x14039a59a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xa5;
    *(uint64_t*)0x7fff001feff8 = 0x14039a59e;

    // 0xc776ea9533c5c34f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t487;
    *(uint8_t*)0xc776ea9533c5c34f = t487;

    // 0xc776ea9533c5c351: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t488;
    *(uint8_t*)0xc776ea9533c5c34f = t488;

    // 0xc776ea9533c5c353: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t489;
    *(uint8_t*)0xc776ea9533c5c34f = t489;

    // 0xc776ea9533c5c355: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t490;
    *(uint8_t*)0xc776ea9533c5c34f = t490;

    // 0xc776ea9533c5c357: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t491;
    *(uint8_t*)0xc776ea9533c5c34f = t491;

    // 0xc776ea9533c5c359: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t492;
    *(uint8_t*)0xc776ea9533c5c34f = t492;

    // 0xc776ea9533c5c35b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t493;
    *(uint8_t*)0xc776ea9533c5c34f = t493;

    // 0xc776ea9533c5c35d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t494;
    *(uint8_t*)0xc776ea9533c5c34f = t494;

    // 0xc776ea9533c5c35f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t495;
    *(uint8_t*)0xc776ea9533c5c34f = t495;

    // 0xc776ea9533c5c361: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t496;
    *(uint8_t*)0xc776ea9533c5c34f = t496;

    // 0xc776ea9533c5c363: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t497;
    *(uint8_t*)0xc776ea9533c5c34f = t497;

    // 0xc776ea9533c5c365: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t498;
    *(uint8_t*)0xc776ea9533c5c34f = t498;

    // 0xc776ea9533c5c367: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t499;
    *(uint8_t*)0xc776ea9533c5c34f = t499;

    // 0xc776ea9533c5c369: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t500;
    *(uint8_t*)0xc776ea9533c5c34f = t500;

    // 0xc776ea9533c5c36b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t501;
    *(uint8_t*)0xc776ea9533c5c34f = t501;

    // 0xc776ea9533c5c36d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t502;
    *(uint8_t*)0xc776ea9533c5c34f = t502;

    // 0xc776ea9533c5c36f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t503;
    *(uint8_t*)0xc776ea9533c5c34f = t503;

    // 0xc776ea9533c5c371: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t504;
    *(uint8_t*)0xc776ea9533c5c34f = t504;

    // 0xc776ea9533c5c373: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t505;
    *(uint8_t*)0xc776ea9533c5c34f = t505;

    // 0xc776ea9533c5c375: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t506;
    *(uint8_t*)0xc776ea9533c5c34f = t506;

    // 0xc776ea9533c5c377: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t507;
    *(uint8_t*)0xc776ea9533c5c34f = t507;

    // 0xc776ea9533c5c379: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t508;
    *(uint8_t*)0xc776ea9533c5c34f = t508;

    // 0xc776ea9533c5c37b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t509;
    *(uint8_t*)0xc776ea9533c5c34f = t509;

    // 0xc776ea9533c5c37d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t510;
    *(uint8_t*)0xc776ea9533c5c34f = t510;

    // 0xc776ea9533c5c37f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t511;
    *(uint8_t*)0xc776ea9533c5c34f = t511;

    // 0xc776ea9533c5c381: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t512;
    *(uint8_t*)0xc776ea9533c5c34f = t512;

    // 0xc776ea9533c5c383: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t513;
    *(uint8_t*)0xc776ea9533c5c34f = t513;

    // 0xc776ea9533c5c385: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t514;
    *(uint8_t*)0xc776ea9533c5c34f = t514;

    // 0xc776ea9533c5c387: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t515;
    *(uint8_t*)0xc776ea9533c5c34f = t515;

    // 0xc776ea9533c5c389: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t516;
    *(uint8_t*)0xc776ea9533c5c34f = t516;

    // 0xc776ea9533c5c38b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t517;
    *(uint8_t*)0xc776ea9533c5c34f = t517;

    // 0xc776ea9533c5c38d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t518;
    *(uint8_t*)0xc776ea9533c5c34f = t518;

    // 0xc776ea9533c5c38f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t519;
    *(uint8_t*)0xc776ea9533c5c34f = t519;

    // 0xc776ea9533c5c391: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t520;
    *(uint8_t*)0xc776ea9533c5c34f = t520;

    // 0xc776ea9533c5c393: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t521;
    *(uint8_t*)0xc776ea9533c5c34f = t521;

    // 0xc776ea9533c5c395: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t522;
    *(uint8_t*)0xc776ea9533c5c34f = t522;

    // 0xc776ea9533c5c397: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t523;
    *(uint8_t*)0xc776ea9533c5c34f = t523;

    // 0xc776ea9533c5c399: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t524;
    *(uint8_t*)0xc776ea9533c5c34f = t524;

    // 0xc776ea9533c5c39b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t525;
    *(uint8_t*)0xc776ea9533c5c34f = t525;

    // 0xc776ea9533c5c39d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t526;
    *(uint8_t*)0xc776ea9533c5c34f = t526;

    // 0xc776ea9533c5c39f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t527;
    *(uint8_t*)0xc776ea9533c5c34f = t527;

    // 0xc776ea9533c5c3a1: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t528;
    *(uint8_t*)0xc776ea9533c5c34f = t528;

    // 0xc776ea9533c5c3a3: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t529;
    *(uint8_t*)0xc776ea9533c5c34f = t529;
```
