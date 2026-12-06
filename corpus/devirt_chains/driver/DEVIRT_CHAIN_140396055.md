# Devirtualized pseudocode — chain driver_140396055

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140396055` |
| seed | `0xd2e149a0d9a7424` |
| insns_emulated | `3296` |
| expected_insns | `841` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x54111c656281826f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 787 |
| raw mem_writes | 5981 |
| stmts after lifting | 2066 |
| constant-only writes before fold | 1077 |
| constant-only writes after fold  | 1077 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 563 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x54111c6562816fbd
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x54111c6562818271
```

## CSE common sub-expressions

```
    t1 = (v2792 + v2805)
    t2 = (v2792 >> 0x23)
    t3 = (v2816 & v2807)
    t4 = zext<?>(v2833)
    t5 = (v2834 << 0x23)
    t6 = (v2844 | v2818)
    t7 = (v2905 - v2851)
    t8 = (v3900 ^ v3898)
    t9 = (v3904 * v3898)
   t10 = (v3915 >> 0x3c)
   t11 = (v3924 >> 0x20)
   t12 = (v3926 >> (zext<64>(extract<7:0>(v3917)) & 0x3f))
   t13 = (v3933 ^ v3911)
   t14 = (v3949 ^ v3947)
   t15 = (v3951 * v3947)
   t16 = (v3962 >> 0x3c)
   t17 = (v3971 >> 0x20)
   t18 = (v3973 >> (zext<64>(extract<7:0>(v3964)) & 0x3f))
   t19 = (v3940 * v3898)
   t20 = (v3980 ^ v3958)
   t21 = (v3991 * v3947)
   t22 = (v4006 ^ v4004)
   t23 = (v4008 * v4004)
   t24 = (v4019 >> 0x3c)
   t25 = (v4028 >> 0x20)
   t26 = (v4030 >> (zext<64>(extract<7:0>(v4021)) & 0x3f))
   t27 = (v4037 ^ v4015)
   t28 = (v4044 * v4004)
   t29 = (v4051 ^ v3987)
   t30 = (v4062 ^ v4055)
   t31 = (v4073 ^ v4071)
   t32 = (v4075 * v4071)
   t33 = (v4086 >> 0x3c)
   t34 = (v4095 >> 0x20)
   t35 = (v4097 >> (zext<64>(extract<7:0>(v4088)) & 0x3f))
   t36 = (v4104 ^ v4082)
   t37 = (v4111 * v4071)
   t38 = (v4118 ^ v3987)
   t39 = (v4129 ^ v4122)
   t40 = (v4002 ^ v3987)
   t41 = (v4246 + v4228)
   t42 = (v4131 | v4064)
   t43 = concat(0x0, ((v4268 == 1) ? 0x1 : 0x0))
   t44 = (v4274 ^ v4272)
   t45 = (v4276 * v4272)
   t46 = (v4287 >> 0x3c)
   t47 = (v4296 >> 0x20)
   t48 = (v4298 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
   t49 = (v4305 ^ v4283)
   t50 = (v4312 * v4272)
   t51 = (v4319 ^ v3987)
   t52 = concat(0x0, ((v4345 == 1) ? 0x1 : 0x0))
   t53 = (v4437 ^ v4435)
   t54 = (v4439 * v4435)
   t55 = (v4450 >> 0x3c)
   t56 = (v4459 >> 0x20)
   t57 = (v4461 >> (zext<64>(extract<7:0>(v4452)) & 0x3f))
   t58 = zext<?>(v4488)
   t59 = (v4468 ^ v4446)
   t60 = (v4507 * v4435)
   t61 = (v4520 ^ v4518)
   t62 = (v4524 * v4518)
   t63 = (v4535 >> 0x3c)
   t64 = (v4544 >> 0x20)
   t65 = (v4546 >> (zext<64>(extract<7:0>(v4537)) & 0x3f))
   t66 = (v4553 ^ v4531)
   t67 = (v4560 * v4518)
   t68 = (v4567 ^ v4514)
   t69 = (v4580 ^ v4578)
   t70 = (v4582 * v4578)
   t71 = (v4593 >> 0x3c)
   t72 = (v4602 >> 0x20)
   t73 = (v4604 >> (zext<64>(extract<7:0>(v4595)) & 0x3f))
   t74 = (v4618 ^ v4571)
   t75 = (v4611 ^ v4589)
   t76 = (v4627 * v4578)
   t77 = (v4634 ^ v4514)
   t78 = (v4645 ^ v4638)
   t79 = (v4248 * v4489)
   t80 = (v4671 - v4654)
   t81 = (v4647 | v4620)
   t82 = concat(extract<63:8>(v4698), ((v4703 == 1) ? 0x1 : 0x0))
   t83 = concat(extract<63:8>(v4698), (((v4703 == 1) ? 0x1 : 0x0) & 0x1))
   t84 = (v4727 ^ v4714)
   t85 = (v4729 * v4714)
   t86 = (v4740 >> 0x3c)
   t87 = (v4749 >> 0x20)
   t88 = (v4751 >> (zext<64>(extract<7:0>(v4742)) & 0x3f))
   t89 = (v4758 ^ v4736)
   t90 = (v4765 * v4714)
   t91 = (v4772 ^ v4514)
   t92 = concat(0x0, ((v4798 == 1) ? 0x1 : 0x0))
   t93 = (v4806 ^ v4804)
   t94 = (v4808 * v4804)
   t95 = (v4819 >> 0x3c)
   t96 = (v4828 >> 0x20)
   t97 = (v4830 >> (zext<64>(extract<7:0>(v4821)) & 0x3f))
   t98 = zext<?>(v4845)
   t99 = zext<?>(v4848)
  t100 = (v4837 ^ v4815)
  t101 = (v4867 * v4804)
  t102 = (v4874 ^ v4514)
  t103 = (v4694 + v4654)
  t104 = (v4893 - v4885)
  t105 = (v4903 + v4895)
  t106 = (v4905 * v4849)
  t107 = (v4913 + v4885)
  t108 = (v4929 ^ v4925)
  t109 = (v4931 * v4925)
  t110 = (v4942 >> 0x3c)
  t111 = (v4951 >> 0x20)
  t112 = (v4953 >> (zext<64>(extract<7:0>(v4944)) & 0x3f))
  t113 = (v4960 ^ v4938)
  t114 = (v4976 ^ v4974)
  t115 = (v4978 * v4974)
  t116 = (v4989 >> 0x3c)
  t117 = (v4998 >> 0x20)
  t118 = (v5000 >> (zext<64>(extract<7:0>(v4991)) & 0x3f))
  t119 = (v4967 * v4925)
  t120 = (v5007 ^ v4985)
  t121 = (v5018 * v4974)
  t122 = (v5025 ^ v5014)
  t123 = (v5038 ^ v5036)
  t124 = (v5040 * v5036)
  t125 = (v5051 >> 0x3c)
  t126 = (v5060 >> 0x20)
  t127 = (v5062 >> (zext<64>(extract<7:0>(v5053)) & 0x3f))
  t128 = (v5076 ^ v5029)
  t129 = (v5069 ^ v5047)
  t130 = (v5085 * v5036)
  t131 = (v5092 ^ v5014)
  t132 = (v5103 ^ v5096)
  t133 = (v5123 - v4917)
  t134 = (v5105 | v5078)
  t135 = concat(extract<63:8>(v5150), ((v5155 == 1) ? 0x1 : 0x0))
  t136 = concat(extract<63:8>(v5150), (((v5155 == 1) ? 0x1 : 0x0) & 0x1))
  t137 = (v5168 ^ v5166)
  t138 = (v5170 * v5166)
  t139 = (v5181 >> 0x3c)
  t140 = (v5190 >> 0x20)
  t141 = (v5192 >> (zext<64>(extract<7:0>(v5183)) & 0x3f))
  t142 = (v5199 ^ v5177)
  t143 = (v5206 * v5166)
  t144 = (v5213 ^ v5014)
  t145 = concat(0x0, ((v5239 == 1) ? 0x1 : 0x0))
  t146 = (v5245 ^ v5243)
  t147 = (v5247 * v5243)
  t148 = (v5258 >> 0x3c)
  t149 = (v5267 >> 0x20)
  t150 = (v5269 >> (zext<64>(extract<7:0>(v5260)) & 0x3f))
  t151 = zext<?>(v5284)
  t152 = zext<?>(v5287)
  t153 = (v5276 ^ v5254)
  t154 = (v5306 * v5243)
  t155 = (v5313 ^ v5014)
  t156 = (v5324 - v4917)
  t157 = (v5326 - v5146)
  t158 = (v5342 + v5334)
  t159 = (v5344 * v5288)
  t160 = (v5146 + v5558)
  t161 = (v5584 + v4917)
  t162 = (v5594 - v5586)
  t163 = (v5830 - v4917)
  t164 = (v5858 - v5146)
  t165 = (v5866 - v5558)
  t166 = (v5890 + v5882)
  t167 = (v5586 + v4349)
  t168 = (v5950 - v5952)
  t169 = (v5964 + v5952)
  t170 = (v4878 - v5968)
  t171 = (v5984 + v5976)
  t172 = (v5986 * v5994)
  t173 = (v5994 | v5962)
  t174 = (v6029 - v6011)
  t175 = (v6031 + v6039)
  t176 = (v6060 * v6041)
  t177 = -(v6062)
  t178 = (v6068 - v6011)
  t179 = (v6076 + v6039)
  t180 = (v6112 | v6119)
  t181 = (v6121 | v6002)
  t182 = (v6146 * v4489)
  t183 = (v6148 + v6152)
  t184 = (v6154 * v6002)
  t185 = (v5317 - v5968)
  t186 = (v6240 - v6000)
  t187 = (v6267 + v6259)
  t188 = (v6269 * v6119)
  t189 = -(v5968)
  t190 = (v6285 - v6000)
  t191 = (v6293 - v6279)
  t192 = (v6303 - v6301)
  t193 = (v6319 + v6311)
  t194 = (v6148 - v6156)
  t195 = (v6371 + v6363)
  t196 = (v6398 + v6396)
  t197 = (v6400 + 0xfffffffffff8f419)
  t198 = (v6363 - v6381)
  t199 = (v6396 + v6427)
  t200 = (v6435 * v6277)
  t201 = (v6427 - v6443)
  t202 = (v6466 + v6458)
  t203 = -(v4375)
  t204 = -(v2792)
  t205 = (v6504 * v6277)
  t206 = (v6516 - v6512)
  t207 = -(v4388)
  t208 = -(v4522)
  t209 = (v6603 - v6605)
  t210 = (v6607 - v6062)
  t211 = (v6615 * v6596)
  t212 = (v6062 + v6011)
  t213 = (v6629 + v6605)
  t214 = (v6645 + v6637)
  t215 = (v6647 + v6627)
  t216 = (v6747 + v6512)
  t217 = (v6836 * v6824)
  t218 = (v5968 + v6866)
  t219 = (v6868 + v6000)
  t220 = (v6876 + v6279)
  t221 = (v6892 + v6884)
  t222 = (v6998 * v4489)
  t223 = (v7000 + v6957)
  t224 = (v7004 + v6156)
  t225 = (v7012 + v6381)
  t226 = (v7020 + v6443)
  t227 = (v7044 + v7036)
  t228 = (v7046 + v6665)
  t229 = extract<63:56>(v2048)
  t230 = extract<55:48>(v2048)
  t231 = extract<47:40>(v2048)
  t232 = extract<39:32>(v2048)
  t233 = extract<31:24>(v2048)
  t234 = extract<23:16>(v2048)
  t235 = extract<15:8>(v2048)
  t236 = extract<63:56>(v2050)
  t237 = extract<55:48>(v2050)
  t238 = extract<47:40>(v2050)
  t239 = extract<39:32>(v2050)
  t240 = extract<31:24>(v2050)
  t241 = extract<23:16>(v2050)
  t242 = extract<15:8>(v2050)
  t243 = extract<63:56>(v2054)
  t244 = extract<55:48>(v2054)
  t245 = extract<47:40>(v2054)
  t246 = extract<39:32>(v2054)
  t247 = extract<31:24>(v2054)
  t248 = extract<23:16>(v2054)
  t249 = extract<15:8>(v2054)
  t250 = extract<63:56>(v2058)
  t251 = extract<55:48>(v2058)
  t252 = extract<47:40>(v2058)
  t253 = extract<39:32>(v2058)
  t254 = extract<31:24>(v2058)
  t255 = extract<23:16>(v2058)
  t256 = extract<15:8>(v2058)
  t257 = extract<63:56>(v2056)
  t258 = extract<55:48>(v2056)
  t259 = extract<47:40>(v2056)
  t260 = extract<39:32>(v2056)
  t261 = extract<31:24>(v2056)
  t262 = extract<23:16>(v2056)
  t263 = extract<15:8>(v2056)
  t264 = extract<63:56>(v2051)
  t265 = extract<55:48>(v2051)
  t266 = extract<47:40>(v2051)
  t267 = extract<39:32>(v2051)
  t268 = extract<31:24>(v2051)
  t269 = extract<23:16>(v2051)
  t270 = extract<15:8>(v2051)
  t271 = extract<63:56>(v2053)
  t272 = extract<55:48>(v2053)
  t273 = extract<47:40>(v2053)
  t274 = extract<39:32>(v2053)
  t275 = extract<31:24>(v2053)
  t276 = extract<23:16>(v2053)
  t277 = extract<15:8>(v2053)
  t278 = extract<63:56>(v2055)
  t279 = extract<55:48>(v2055)
  t280 = extract<47:40>(v2055)
  t281 = extract<39:32>(v2055)
  t282 = extract<31:24>(v2055)
  t283 = extract<23:16>(v2055)
  t284 = extract<15:8>(v2055)
  t285 = extract<63:56>(v2057)
  t286 = extract<55:48>(v2057)
  t287 = extract<47:40>(v2057)
  t288 = extract<39:32>(v2057)
  t289 = extract<31:24>(v2057)
  t290 = extract<23:16>(v2057)
  t291 = extract<15:8>(v2057)
  t292 = extract<63:56>(v2403)
  t293 = extract<55:48>(v2403)
  t294 = extract<47:40>(v2403)
  t295 = extract<39:32>(v2403)
  t296 = extract<31:24>(v2403)
  t297 = extract<23:16>(v2403)
  t298 = extract<15:8>(v2403)
  t299 = extract<63:56>(v2059)
  t300 = extract<55:48>(v2059)
  t301 = extract<47:40>(v2059)
  t302 = extract<39:32>(v2059)
  t303 = extract<31:24>(v2059)
  t304 = extract<23:16>(v2059)
  t305 = extract<15:8>(v2059)
  t306 = extract<63:56>(v2049)
  t307 = extract<55:48>(v2049)
  t308 = extract<47:40>(v2049)
  t309 = extract<39:32>(v2049)
  t310 = extract<31:24>(v2049)
  t311 = extract<23:16>(v2049)
  t312 = extract<15:8>(v2049)
  t313 = extract<63:56>(v2792)
  t314 = extract<55:48>(v2792)
  t315 = extract<47:40>(v2792)
  t316 = extract<39:32>(v2792)
  t317 = extract<31:24>(v2792)
  t318 = extract<23:16>(v2792)
  t319 = extract<15:8>(v2792)
  t320 = (v2818 - v2805)
  t321 = (extract<31:0>(v2809) + zext<?>(v2827))
  t322 = extract<63:56>(v2851)
  t323 = extract<55:48>(v2851)
  t324 = extract<47:40>(v2851)
  t325 = extract<39:32>(v2851)
  t326 = extract<31:24>(v2851)
  t327 = extract<23:16>(v2851)
  t328 = extract<15:8>(v2851)
  t329 = extract<63:56>(v2915)
  t330 = extract<55:48>(v2915)
  t331 = extract<47:40>(v2915)
  t332 = extract<39:32>(v2915)
  t333 = extract<31:24>(v2915)
  t334 = extract<23:16>(v2915)
  t335 = extract<15:8>(v2915)
  t336 = extract<63:56>(v4228)
  t337 = extract<55:48>(v4228)
  t338 = extract<47:40>(v4228)
  t339 = extract<39:32>(v4228)
  t340 = extract<31:24>(v4228)
  t341 = extract<23:16>(v4228)
  t342 = extract<15:8>(v4228)
  t343 = (v4323 - v4330)
  t344 = extract<63:56>(v4362)
  t345 = extract<55:48>(v4362)
  t346 = extract<47:40>(v4362)
  t347 = extract<39:32>(v4362)
  t348 = extract<31:24>(v4362)
  t349 = extract<23:16>(v4362)
  t350 = extract<15:8>(v4362)
  t351 = extract<63:56>(v4375)
  t352 = extract<55:48>(v4375)
  t353 = extract<47:40>(v4375)
  t354 = extract<39:32>(v4375)
  t355 = extract<31:24>(v4375)
  t356 = extract<23:16>(v4375)
  t357 = extract<15:8>(v4375)
  t358 = extract<63:56>(v4388)
  t359 = extract<55:48>(v4388)
  t360 = extract<47:40>(v4388)
  t361 = extract<39:32>(v4388)
  t362 = extract<31:24>(v4388)
  t363 = extract<23:16>(v4388)
  t364 = extract<15:8>(v4388)
  t365 = extract<63:56>(v4401)
  t366 = extract<55:48>(v4401)
  t367 = extract<47:40>(v4401)
  t368 = extract<39:32>(v4401)
  t369 = extract<31:24>(v4401)
  t370 = extract<23:16>(v4401)
  t371 = extract<15:8>(v4401)
  t372 = (extract<31:0>(v4433) & extract<31:0>(v4270))
  t373 = extract<63:56>(v4489)
  t374 = extract<55:48>(v4489)
  t375 = extract<47:40>(v4489)
  t376 = extract<39:32>(v4489)
  t377 = extract<31:24>(v4488)
  t378 = extract<23:16>(v4488)
  t379 = extract<15:8>(v4488)
  t380 = extract<63:56>(v4522)
  t381 = extract<55:48>(v4522)
  t382 = extract<47:40>(v4522)
  t383 = extract<39:32>(v4522)
  t384 = extract<31:24>(v4522)
  t385 = extract<23:16>(v4522)
  t386 = extract<15:8>(v4522)
  t387 = (v4776 - v4783)
  t388 = (((v4703 == 1) ? 0x1 : 0x0) & 0x1)
  t389 = zext<?>(v4844)
  t390 = (extract<31:0>(v4802) & v4845)
  t391 = extract<63:56>(v4849)
  t392 = extract<55:48>(v4849)
  t393 = extract<47:40>(v4849)
  t394 = extract<39:32>(v4849)
  t395 = extract<31:24>(v4848)
  t396 = extract<23:16>(v4848)
  t397 = extract<15:8>(v4848)
  t398 = (v5217 - v5224)
  t399 = (((v5155 == 1) ? 0x1 : 0x0) & 0x1)
  t400 = zext<?>(v5283)
  t401 = (extract<31:0>(v5241) & v5284)
  t402 = extract<63:56>(v5288)
  t403 = extract<55:48>(v5288)
  t404 = extract<47:40>(v5288)
  t405 = extract<39:32>(v5288)
  t406 = extract<31:24>(v5287)
  t407 = extract<23:16>(v5287)
  t408 = extract<15:8>(v5287)
  t409 = extract<63:56>(v5558)
  t410 = extract<55:48>(v5558)
  t411 = extract<47:40>(v5558)
  t412 = extract<39:32>(v5558)
  t413 = extract<31:24>(v5558)
  t414 = extract<23:16>(v5558)
  t415 = extract<15:8>(v5558)
  t416 = extract<63:56>(v5931)
  t417 = extract<55:48>(v5931)
  t418 = extract<47:40>(v5931)
  t419 = extract<39:32>(v5931)
  t420 = extract<31:24>(v5931)
  t421 = extract<23:16>(v5931)
  t422 = extract<15:8>(v5931)
  t423 = extract<63:56>(v6041)
  t424 = extract<55:48>(v6041)
  t425 = extract<47:40>(v6041)
  t426 = extract<39:32>(v6041)
  t427 = extract<31:24>(v6041)
  t428 = extract<23:16>(v6041)
  t429 = extract<15:8>(v6041)
  t430 = extract<63:56>(v6084)
  t431 = extract<55:48>(v6084)
  t432 = extract<47:40>(v6084)
  t433 = extract<39:32>(v6084)
  t434 = extract<31:24>(v6084)
  t435 = extract<23:16>(v6084)
  t436 = extract<15:8>(v6084)
  t437 = extract<63:56>(v6128)
  t438 = extract<55:48>(v6128)
  t439 = extract<47:40>(v6128)
  t440 = extract<39:32>(v6128)
  t441 = extract<31:24>(v6128)
  t442 = extract<23:16>(v6128)
  t443 = extract<15:8>(v6128)
  t444 = extract<63:56>(v6156)
  t445 = extract<55:48>(v6156)
  t446 = extract<47:40>(v6156)
  t447 = extract<39:32>(v6156)
  t448 = extract<31:24>(v6156)
  t449 = extract<23:16>(v6156)
  t450 = extract<15:8>(v6156)
  t451 = extract<63:56>(v6000)
  t452 = extract<55:48>(v6000)
  t453 = extract<47:40>(v6000)
  t454 = extract<39:32>(v6000)
  t455 = extract<31:24>(v6000)
  t456 = extract<23:16>(v6000)
  t457 = extract<15:8>(v6000)
  t458 = extract<63:56>(v6321)
  t459 = extract<55:48>(v6321)
  t460 = extract<47:40>(v6321)
  t461 = extract<39:32>(v6321)
  t462 = extract<31:24>(v6321)
  t463 = extract<23:16>(v6321)
  t464 = extract<15:8>(v6321)
  t465 = extract<63:56>(v6344)
  t466 = extract<55:48>(v6344)
  t467 = extract<47:40>(v6344)
  t468 = extract<39:32>(v6344)
  t469 = extract<31:24>(v6344)
  t470 = extract<23:16>(v6344)
  t471 = extract<15:8>(v6344)
  t472 = extract<63:56>(v6381)
  t473 = extract<55:48>(v6381)
  t474 = extract<47:40>(v6381)
  t475 = extract<39:32>(v6381)
  t476 = extract<31:24>(v6381)
  t477 = extract<23:16>(v6381)
  t478 = extract<15:8>(v6381)
  t479 = extract<63:56>(v6408)
  t480 = extract<55:48>(v6408)
  t481 = extract<47:40>(v6408)
  t482 = extract<39:32>(v6408)
  t483 = extract<31:24>(v6408)
  t484 = extract<23:16>(v6408)
  t485 = extract<15:8>(v6408)
  t486 = extract<63:56>(v6443)
  t487 = extract<55:48>(v6443)
  t488 = extract<47:40>(v6443)
  t489 = extract<39:32>(v6443)
  t490 = extract<31:24>(v6443)
  t491 = extract<23:16>(v6443)
  t492 = extract<15:8>(v6443)
  t493 = extract<63:56>(v6665)
  t494 = extract<55:48>(v6665)
  t495 = extract<47:40>(v6665)
  t496 = extract<39:32>(v6665)
  t497 = extract<31:24>(v6665)
  t498 = extract<23:16>(v6665)
  t499 = extract<15:8>(v6665)
  t500 = extract<63:56>(v6655)
  t501 = extract<55:48>(v6655)
  t502 = extract<47:40>(v6655)
  t503 = extract<39:32>(v6655)
  t504 = extract<31:24>(v6655)
  t505 = extract<23:16>(v6655)
  t506 = extract<15:8>(v6655)
  t507 = extract<63:56>(v6689)
  t508 = extract<55:48>(v6689)
  t509 = extract<47:40>(v6689)
  t510 = extract<39:32>(v6689)
  t511 = extract<31:24>(v6689)
  t512 = extract<23:16>(v6689)
  t513 = extract<15:8>(v6689)
  t514 = extract<63:56>(v6708)
  t515 = extract<55:48>(v6708)
  t516 = extract<47:40>(v6708)
  t517 = extract<39:32>(v6708)
  t518 = extract<31:24>(v6708)
  t519 = extract<23:16>(v6708)
  t520 = extract<15:8>(v6708)
  t521 = extract<63:56>(v6763)
  t522 = extract<55:48>(v6763)
  t523 = extract<47:40>(v6763)
  t524 = extract<39:32>(v6763)
  t525 = extract<31:24>(v6763)
  t526 = extract<23:16>(v6763)
  t527 = extract<15:8>(v6763)
  t528 = extract<63:56>(v6782)
  t529 = extract<55:48>(v6782)
  t530 = extract<47:40>(v6782)
  t531 = extract<39:32>(v6782)
  t532 = extract<31:24>(v6782)
  t533 = extract<23:16>(v6782)
  t534 = extract<15:8>(v6782)
  t535 = extract<63:56>(v6801)
  t536 = extract<55:48>(v6801)
  t537 = extract<47:40>(v6801)
  t538 = extract<39:32>(v6801)
  t539 = extract<31:24>(v6801)
  t540 = extract<23:16>(v6801)
  t541 = extract<15:8>(v6801)
  t542 = extract<63:56>(v6847)
  t543 = extract<55:48>(v6847)
  t544 = extract<47:40>(v6847)
  t545 = extract<39:32>(v6847)
  t546 = extract<31:24>(v6847)
  t547 = extract<23:16>(v6847)
  t548 = extract<15:8>(v6847)
  t549 = extract<63:56>(v6902)
  t550 = extract<55:48>(v6902)
  t551 = extract<47:40>(v6902)
  t552 = extract<39:32>(v6902)
  t553 = extract<31:24>(v6902)
  t554 = extract<23:16>(v6902)
  t555 = extract<15:8>(v6902)
  t556 = extract<7:0>(v7122)
  t557 = (0x2 * extract<7:0>(v7122))
  t558 = (0x3 * extract<7:0>(v7122))
  t559 = (0x4 * extract<7:0>(v7122))
  t560 = (0x5 * extract<7:0>(v7122))
  t561 = (0x6 * extract<7:0>(v7122))
  t562 = (0x7 * extract<7:0>(v7122))
  t563 = (0x8 * extract<7:0>(v7122))
  t564 = (0x9 * extract<7:0>(v7122))
  t565 = (0xa * extract<7:0>(v7122))
  t566 = (0xb * extract<7:0>(v7122))
  t567 = (0xc * extract<7:0>(v7122))
  t568 = (0xd * extract<7:0>(v7122))
  t569 = (0xe * extract<7:0>(v7122))
  t570 = (0xf * extract<7:0>(v7122))
  t571 = (0x10 * extract<7:0>(v7122))
  t572 = (0x11 * extract<7:0>(v7122))
  t573 = (0x12 * extract<7:0>(v7122))
  t574 = (0x13 * extract<7:0>(v7122))
  t575 = (0x14 * extract<7:0>(v7122))
  t576 = (0x15 * extract<7:0>(v7122))
  t577 = (0x16 * extract<7:0>(v7122))
  t578 = (0x17 * extract<7:0>(v7122))
  t579 = (0x18 * extract<7:0>(v7122))
  t580 = (0x19 * extract<7:0>(v7122))
  t581 = (0x1a * extract<7:0>(v7122))
  t582 = (0x1b * extract<7:0>(v7122))
  t583 = (0x1c * extract<7:0>(v7122))
  t584 = (0x1d * extract<7:0>(v7122))
  t585 = (0x1e * extract<7:0>(v7122))
  t586 = (0x1f * extract<7:0>(v7122))
  t587 = (0x20 * extract<7:0>(v7122))
  t588 = (0x21 * extract<7:0>(v7122))
  t589 = (0x22 * extract<7:0>(v7122))
  t590 = (0x23 * extract<7:0>(v7122))
  t591 = (0x24 * extract<7:0>(v7122))
  t592 = (0x25 * extract<7:0>(v7122))
  t593 = (0x26 * extract<7:0>(v7122))
  t594 = (0x27 * extract<7:0>(v7122))
  t595 = (0x28 * extract<7:0>(v7122))
  t596 = (0x29 * extract<7:0>(v7122))
  t597 = (0x2a * extract<7:0>(v7122))
  t598 = (0x2b * extract<7:0>(v7122))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f59bb1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1415358ad: mov rbp, rsp
    rbp = v2770;

    // 0x1415358b7: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1415358cb: lea rcx, [rsi + rax]
    rcx = t1;

    // 0x1415358cf: shr rsi, 0x23
    rsi = t2;

    // 0x1415358dd: and rdx, rcx
    rdx = t3;

    // 0x1415358e3: adc esi, 0
    rsi = t4;

    // 0x1415358e6: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1415358ee: shl rsi, 0x23
    rsi = t5;

    // 0x1415358f2: or rsi, rdx
    rsi = t6;

    // 0x14153590b: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14153591a: mov rdi, r12
    rdi = v2673;

    // 0x141535924: mov rax, rcx
    rax = v2890;

    // 0x141535927: sub rax, rsi
    rax = t7;

    // 0x14153592a: imul rax, rdx
    rax = v2907;

    // 0x14153595d: imul r14, rdx
    r14 = v2979;

    // 0x141535997: imul rax, rdx
    rax = v3048;

    // 0x1415359d5: mov rax, qword ptr [rdi + 0xf0]
    rax = v2406;

    // 0x1415359e0: add r14, rdx
    r14 = v3122;

    // 0x1415359e3: mov rcx, rax
    rcx = v3130;

    // 0x1415359e6: mov rsi, rax
    rsi = v3130;

    // 0x1415359fe: mov rax, rcx
    rax = v3159;

    // 0x141535a04: mov r8, rax
    r8 = v3170;

    // 0x141535a33: mov rdi, rax
    rdi = v3209;

    // 0x141535a36: add rdi, r8
    rdi = v3175;

    // 0x141535a65: mov rcx, rdi
    rcx = v3216;

    // 0x141535a71: mov r15, rdi
    r15 = v3216;

    // 0x141535aa8: mov rsi, rdi
    rsi = v3216;

    // 0x141535b10: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2673;

    // 0x141535b17: mov rax, qword ptr [rsi + 0xc0]
    rax = v2390;

    // 0x141535b28: mov rax, rcx
    rax = v3582;

    // 0x141535b3b: imul rcx, qword ptr [rbp - 0x20]
    rcx = v3635;

    // 0x141535b74: add r15, rdx
    r15 = v3692;

    // 0x141535b81: mov r8, r10
    r8 = v2842;

    // 0x141535b92: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2888;

    // 0x141535beb: mov r13, rdx
    r13 = v3832;

    // 0x141535c28: mov rcx, qword ptr [rsi + 0x158]
    rcx = v2059;

    // 0x141535c39: mov rdi, rcx
    rdi = v3896;

    // 0x141535c3c: mov rbx, rcx
    rbx = v3896;

    // 0x141535c3f: xor rdi, rdx
    rdi = t8;

    // 0x141535c42: imul rdi, rdx
    rdi = t9;

    // 0x141535c46: mov rcx, rdi
    rcx = v3911;

    // 0x141535c49: shr rcx, 0x3c
    rcx = t10;

    // 0x141535c4d: mov rsi, rdi
    rsi = v3911;

    // 0x141535c50: shr rsi, 0x20
    rsi = t11;

    // 0x141535c54: shr rsi, cl
    rsi = t12;

    // 0x141535c57: xor rsi, rdi
    rsi = t13;

    // 0x141535c64: mov r8, rbx
    r8 = v3902;

    // 0x141535c67: xor r8, rdi
    r8 = t14;

    // 0x141535c6a: imul r8, rdi
    r8 = t15;

    // 0x141535c6e: mov rcx, r8
    rcx = v3958;

    // 0x141535c71: shr rcx, 0x3c
    rcx = t16;

    // 0x141535c75: mov r9, r8
    r9 = v3958;

    // 0x141535c78: shr r9, 0x20
    r9 = t17;

    // 0x141535c7c: shr r9, cl
    r9 = t18;

    // 0x141535c7f: imul rsi, rdx
    rsi = t19;

    // 0x141535c83: xor r9, r8
    r9 = t20;

    // 0x141535c86: imul r9, rdi
    r9 = t21;

    // 0x141535c8a: mov r11, r9
    r11 = v3998;

    // 0x141535c97: mov rdi, rbx
    rdi = v3902;

    // 0x141535c9a: xor rdi, rdx
    rdi = t22;

    // 0x141535c9d: imul rdi, rdx
    rdi = t23;

    // 0x141535ca1: mov rcx, rdi
    rcx = v4015;

    // 0x141535ca4: shr rcx, 0x3c
    rcx = t24;

    // 0x141535ca8: mov r9, rdi
    r9 = v4015;

    // 0x141535cab: shr r9, 0x20
    r9 = t25;

    // 0x141535caf: shr r9, cl
    r9 = t26;

    // 0x141535cb2: xor r9, rdi
    r9 = t27;

    // 0x141535cb5: imul r9, rdx
    r9 = t28;

    // 0x141535cb9: xor r9, rsi
    r9 = t29;

    // 0x141535cc6: xor r8, r9
    r8 = t30;

    // 0x141535cd3: mov rdi, rbx
    rdi = v3902;

    // 0x141535cd6: xor rdi, rdx
    rdi = t31;

    // 0x141535cd9: imul rdi, rdx
    rdi = t32;

    // 0x141535cdd: mov rcx, rdi
    rcx = v4082;

    // 0x141535ce0: shr rcx, 0x3c
    rcx = t33;

    // 0x141535ce4: mov r9, rdi
    r9 = v4082;

    // 0x141535ce7: shr r9, 0x20
    r9 = t34;

    // 0x141535ceb: shr r9, cl
    r9 = t35;

    // 0x141535cee: xor r9, rdi
    r9 = t36;

    // 0x141535cf1: imul r9, rdx
    r9 = t37;

    // 0x141535cf5: xor r9, rsi
    r9 = t38;

    // 0x141535d02: xor rcx, r9
    rcx = t39;

    // 0x141535d09: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3756;

    // 0x141535d15: mov rdx, qword ptr [rbp - 8]
    rdx = v3794;

    // 0x141535d39: xor r11, rsi
    r11 = t40;

    // 0x141535d4a: add rdx, r11
    rdx = t41;

    // 0x141535d4f: or rcx, r8
    rcx = t42;

    // 0x141535d52: sete dil
    rdi = t43;

    // 0x141535d60: mov r9, rbx
    r9 = v3902;

    // 0x141535d63: xor r9, r8
    r9 = t44;

    // 0x141535d66: imul r9, r8
    r9 = t45;

    // 0x141535d6a: mov rcx, r9
    rcx = v4283;

    // 0x141535d6d: shr rcx, 0x3c
    rcx = t46;

    // 0x141535d71: mov r11, r9
    r11 = v4283;

    // 0x141535d74: shr r11, 0x20
    r11 = t47;

    // 0x141535d78: shr r11, cl
    r11 = t48;

    // 0x141535d7b: xor r11, r9
    r11 = t49;

    // 0x141535d7e: imul r11, r8
    r11 = t50;

    // 0x141535d82: xor r11, rsi
    r11 = t51;

    // 0x141535d94: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x141535d9b: mov r8, qword ptr [rcx]
    r8 = v2710;

    // 0x141535da5: mov r8, qword ptr [rcx + 8]
    r8 = v2048;

    // 0x141535dad: mov r8, qword ptr [rcx + 0x50]
    r8 = v2054;

    // 0x141535db8: mov r8, qword ptr [rcx + 0x150]
    r8 = v2403;

    // 0x141535dc6: mov r8, qword ptr [rcx + 0x170]
    r8 = v2049;

    // 0x141535dd4: mov rax, qword ptr [rbp - 0x40]
    rax = v2851;

    // 0x141535dd8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2915;

    // 0x141535dea: sete sil
    rsi = t52;

    // 0x141535dee: mov r11, rsi
    r11 = v4431;

    // 0x141535dfb: mov r9, rbx
    r9 = v3902;

    // 0x141535dfe: xor r9, r8
    r9 = t53;

    // 0x141535e01: imul r9, r8
    r9 = t54;

    // 0x141535e05: mov rcx, r9
    rcx = v4446;

    // 0x141535e08: shr rcx, 0x3c
    rcx = t55;

    // 0x141535e0c: mov rsi, r9
    rsi = v4446;

    // 0x141535e0f: shr rsi, 0x20
    rsi = t56;

    // 0x141535e13: shr rsi, cl
    rsi = t57;

    // 0x141535e24: and r11d, edi
    r11 = t58;

    // 0x141535e2b: xor rsi, r9
    rsi = t59;

    // 0x141535e2e: imul rsi, r8
    rsi = t60;

    // 0x141535e3c: mov rdi, rbx
    rdi = v3902;

    // 0x141535e3f: mov r14, rbx
    r14 = v3902;

    // 0x141535e42: xor rdi, r8
    rdi = t61;

    // 0x141535e45: imul rdi, r8
    rdi = t62;

    // 0x141535e49: mov rcx, rdi
    rcx = v4531;

    // 0x141535e4c: shr rcx, 0x3c
    rcx = t63;

    // 0x141535e50: mov rax, rdi
    rax = v4531;

    // 0x141535e53: shr rax, 0x20
    rax = t64;

    // 0x141535e57: shr rax, cl
    rax = t65;

    // 0x141535e5a: xor rax, rdi
    rax = t66;

    // 0x141535e5d: imul rax, r8
    rax = t67;

    // 0x141535e61: xor rax, rsi
    rax = t68;

    // 0x141535e6e: mov r8, rbx
    r8 = v3902;

    // 0x141535e71: xor r8, rdi
    r8 = t69;

    // 0x141535e74: imul r8, rdi
    r8 = t70;

    // 0x141535e78: mov rcx, r8
    rcx = v4589;

    // 0x141535e7b: shr rcx, 0x3c
    rcx = t71;

    // 0x141535e7f: mov r9, r8
    r9 = v4589;

    // 0x141535e82: shr r9, 0x20
    r9 = t72;

    // 0x141535e86: shr r9, cl
    r9 = t73;

    // 0x141535e93: xor rcx, rax
    rcx = t74;

    // 0x141535e96: xor r9, r8
    r9 = t75;

    // 0x141535e99: imul r9, rdi
    r9 = t76;

    // 0x141535e9d: xor r9, rsi
    r9 = t77;

    // 0x141535eaa: xor rdi, r9
    rdi = t78;

    // 0x141535ead: imul rdx, r11
    rdx = t79;

    // 0x141535eb1: mov r9, qword ptr [rbp - 0x18]
    r9 = v2886;

    // 0x141535eb8: mov r11, qword ptr [rbp - 0x48]
    r11 = v2842;

    // 0x141535ec9: sub rax, rdx
    rax = t80;

    // 0x141535ed4: imul rax, r8
    rax = v4673;

    // 0x141535ed8: or rdi, rcx
    rdi = t81;

    // 0x141535edb: sete dil
    rdi = t82;

    // 0x141535edf: and dil, r9b
    rdi = t83;

    // 0x141535ef3: mov r9, r14
    r9 = v4522;

    // 0x141535ef6: xor r9, r8
    r9 = t84;

    // 0x141535ef9: imul r9, r8
    r9 = t85;

    // 0x141535efd: mov rcx, r9
    rcx = v4736;

    // 0x141535f00: shr rcx, 0x3c
    rcx = t86;

    // 0x141535f04: mov r10, r9
    r10 = v4736;

    // 0x141535f07: shr r10, 0x20
    r10 = t87;

    // 0x141535f0b: shr r10, cl
    r10 = t88;

    // 0x141535f0e: xor r10, r9
    r10 = t89;

    // 0x141535f11: imul r10, r8
    r10 = t90;

    // 0x141535f15: xor r10, rsi
    r10 = t91;

    // 0x141535f28: sete r8b
    r8 = t92;

    // 0x141535f2c: mov r10, r8
    r10 = v4800;

    // 0x141535f39: mov r9, r14
    r9 = v4522;

    // 0x141535f3c: xor r9, r8
    r9 = t93;

    // 0x141535f3f: imul r9, r8
    r9 = t94;

    // 0x141535f43: mov rcx, r9
    rcx = v4815;

    // 0x141535f46: shr rcx, 0x3c
    rcx = t95;

    // 0x141535f4a: mov r12, r9
    r12 = v4815;

    // 0x141535f4d: shr r12, 0x20
    r12 = t96;

    // 0x141535f51: shr r12, cl
    r12 = t97;

    // 0x141535f54: movzx ecx, dil
    rcx = t98;

    // 0x141535f58: and r10d, ecx
    r10 = t99;

    // 0x141535f5f: xor r12, r9
    r12 = t100;

    // 0x141535f62: imul r12, r8
    r12 = t101;

    // 0x141535f66: xor r12, rsi
    r12 = t102;

    // 0x141535f69: add rax, rdx
    rax = t103;

    // 0x141535f6c: mov rcx, r12
    rcx = v4878;

    // 0x141535f6f: sub rcx, rax
    rcx = t104;

    // 0x141535f7c: add r13, rcx
    r13 = t105;

    // 0x141535f7f: imul r13, r10
    r13 = t106;

    // 0x141535f83: add r13, rax
    r13 = t107;

    // 0x141535f90: mov r9, qword ptr [rbp - 0x98]
    r9 = v2792;

    // 0x141535f97: mov rsi, r9
    rsi = v4927;

    // 0x141535f9a: xor rsi, rdx
    rsi = t108;

    // 0x141535f9d: imul rsi, rdx
    rsi = t109;

    // 0x141535fa1: mov rcx, rsi
    rcx = v4938;

    // 0x141535fa4: shr rcx, 0x3c
    rcx = t110;

    // 0x141535fa8: mov rax, rsi
    rax = v4938;

    // 0x141535fab: shr rax, 0x20
    rax = t111;

    // 0x141535faf: shr rax, cl
    rax = t112;

    // 0x141535fb2: xor rax, rsi
    rax = t113;

    // 0x141535fbf: mov r8, r9
    r8 = v4927;

    // 0x141535fc2: xor r8, rdi
    r8 = t114;

    // 0x141535fc5: imul r8, rdi
    r8 = t115;

    // 0x141535fc9: mov rcx, r8
    rcx = v4985;

    // 0x141535fcc: shr rcx, 0x3c
    rcx = t116;

    // 0x141535fd0: mov rsi, r8
    rsi = v4985;

    // 0x141535fd3: shr rsi, 0x20
    rsi = t117;

    // 0x141535fd7: shr rsi, cl
    rsi = t118;

    // 0x141535fda: imul rax, rdx
    rax = t119;

    // 0x141535fde: xor rsi, r8
    rsi = t120;

    // 0x141535fe1: imul rsi, rdi
    rsi = t121;

    // 0x141535fe5: xor rsi, rax
    rsi = t122;

    // 0x141535ff2: mov rdi, r9
    rdi = v4927;

    // 0x141535ff5: xor rdi, rdx
    rdi = t123;

    // 0x141535ff8: imul rdi, rdx
    rdi = t124;

    // 0x141535ffc: mov rcx, rdi
    rcx = v5047;

    // 0x141535fff: shr rcx, 0x3c
    rcx = t125;

    // 0x141536003: mov r8, rdi
    r8 = v5047;

    // 0x141536006: shr r8, 0x20
    r8 = t126;

    // 0x14153600a: shr r8, cl
    r8 = t127;

    // 0x141536017: xor rcx, rsi
    rcx = t128;

    // 0x14153601a: xor r8, rdi
    r8 = t129;

    // 0x14153601d: imul r8, rdx
    r8 = t130;

    // 0x141536021: xor r8, rax
    r8 = t131;

    // 0x14153602e: xor rdx, r8
    rdx = t132;

    // 0x141536031: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3008;

    // 0x141536044: sub r15, r13
    r15 = t133;

    // 0x14153604e: imul r15, rdi
    r15 = v5125;

    // 0x141536052: or rdx, rcx
    rdx = t134;

    // 0x141536055: sete dl
    rdx = t135;

    // 0x141536058: and dl, sil
    rdx = t136;

    // 0x141536065: mov rdi, r9
    rdi = v4927;

    // 0x141536068: xor rdi, rsi
    rdi = t137;

    // 0x14153606b: imul rdi, rsi
    rdi = t138;

    // 0x14153606f: mov rcx, rdi
    rcx = v5177;

    // 0x141536072: shr rcx, 0x3c
    rcx = t139;

    // 0x141536076: mov r8, rdi
    r8 = v5177;

    // 0x141536079: shr r8, 0x20
    r8 = t140;

    // 0x14153607d: shr r8, cl
    r8 = t141;

    // 0x141536080: xor r8, rdi
    r8 = t142;

    // 0x141536083: imul r8, rsi
    r8 = t143;

    // 0x141536087: xor r8, rax
    r8 = t144;

    // 0x14153609a: sete r11b
    r11 = t145;

    // 0x1415360a8: mov rdi, r9
    rdi = v4927;

    // 0x1415360ab: xor rdi, rsi
    rdi = t146;

    // 0x1415360ae: imul rdi, rsi
    rdi = t147;

    // 0x1415360b2: mov rcx, rdi
    rcx = v5254;

    // 0x1415360b5: shr rcx, 0x3c
    rcx = t148;

    // 0x1415360b9: mov r14, rdi
    r14 = v5254;

    // 0x1415360bc: shr r14, 0x20
    r14 = t149;

    // 0x1415360c0: shr r14, cl
    r14 = t150;

    // 0x1415360c3: movzx ecx, dl
    rcx = t151;

    // 0x1415360c6: and r11d, ecx
    r11 = t152;

    // 0x1415360d0: xor r14, rdi
    r14 = t153;

    // 0x1415360d3: imul r14, rsi
    r14 = t154;

    // 0x1415360d7: xor r14, rax
    r14 = t155;

    // 0x1415360da: mov rax, r14
    rax = v5317;

    // 0x1415360dd: sub rax, r13
    rax = t156;

    // 0x1415360e0: sub rax, r15
    rax = t157;

    // 0x1415360ed: add r10, rax
    r10 = t158;

    // 0x1415360f7: mov rax, qword ptr [rbp - 0x10]
    rax = v4151;

    // 0x141536103: mov rax, qword ptr [rbp - 8]
    rax = v4168;

    // 0x141536115: mov rsi, r9
    rsi = v5371;

    // 0x141536118: xor rsi, rdx
    rsi = v5373;

    // 0x14153611f: mov rcx, rsi
    rcx = v5384;

    // 0x141536126: mov rax, rsi
    rax = v5384;

    // 0x14153613d: mov r8, r9
    r8 = v5371;

    // 0x141536140: xor r8, rdi
    r8 = v5420;

    // 0x141536147: mov rcx, r8
    rcx = v5431;

    // 0x14153614e: mov rsi, r8
    rsi = v5431;

    // 0x141536170: mov rdi, r9
    rdi = v5371;

    // 0x141536173: xor rdi, rdx
    rdi = v5482;

    // 0x14153617a: mov rcx, rdi
    rcx = v5493;

    // 0x141536181: mov r8, rdi
    r8 = v5493;

    // 0x1415361af: imul r10, r11
    r10 = t159;

    // 0x1415361b7: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3077;

    // 0x1415361c0: lea r11, [r15 + r10]
    r11 = t160;

    // 0x1415361c4: add r11, r13
    r11 = t161;

    // 0x1415361d1: sub rdi, r11
    rdi = t162;

    // 0x1415361fa: mov rsi, r9
    rsi = v5371;

    // 0x1415361fd: xor rsi, rdx
    rsi = v5637;

    // 0x141536204: mov rcx, rsi
    rcx = v5659;

    // 0x14153620b: mov r8, rsi
    r8 = v5659;

    // 0x14153622f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4183;

    // 0x141536242: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4198;

    // 0x14153624e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4213;

    // 0x141536268: xor r9, r8
    r9 = v5772;

    // 0x14153626f: mov rcx, r9
    rcx = v5781;

    // 0x141536276: mov rdx, r9
    rdx = v5781;

    // 0x14153627d: shr rdx, cl
    rdx = v5796;

    // 0x1415362a1: sub rdx, r13
    rdx = t163;

    // 0x1415362a4: sub rdx, r15
    rdx = t164;

    // 0x1415362a7: sub rdx, qword ptr [rbp - 0x28]
    rdx = t165;

    // 0x1415362ab: sub rdx, rdi
    rdx = v5874;

    // 0x1415362b8: add rax, rdx
    rax = t166;

    // 0x1415362bb: add r11, qword ptr [rbp - 0xa0]
    r11 = t167;

    // 0x1415362c2: add r11, rdi
    r11 = v5900;

    // 0x1415362cd: add r11, rax
    r11 = v5908;

    // 0x1415362de: mov rax, qword ptr [rbp - 0x80]
    rax = v4228;

    // 0x1415362e2: sub rsi, rax
    rsi = t168;

    // 0x1415362e5: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4681;

    // 0x1415362e9: imul rsi, rcx
    rsi = v5954;

    // 0x1415362ed: add rsi, rax
    rsi = t169;

    // 0x1415362f0: sub r12, rsi
    r12 = t170;

    // 0x1415362fd: add rax, r12
    rax = t171;

    // 0x141536300: mov r13, qword ptr [rbp - 0x50]
    r13 = v4849;

    // 0x141536304: imul rax, r13
    rax = t172;

    // 0x141536308: mov r15, rax
    r15 = v5996;

    // 0x14153630b: or r13, rcx
    r13 = t173;

    // 0x141536320: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4362;

    // 0x141536324: sub rcx, rdx
    rcx = t174;

    // 0x141536331: add rcx, rax
    rcx = t175;

    // 0x141536338: mov rbx, r13
    rbx = v6002;

    // 0x14153633b: imul rbx, rcx
    rbx = t176;

    // 0x14153633f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3216;

    // 0x141536343: sub rcx, rbx
    rcx = t177;

    // 0x141536346: sub rcx, rdx
    rcx = t178;

    // 0x141536349: add rcx, rax
    rcx = t179;

    // 0x141536350: mov rax, qword ptr [rbp - 0x10]
    rax = v5604;

    // 0x141536354: or r10, rax
    r10 = v6103;

    // 0x141536357: or rax, qword ptr [rbp - 0x18]
    rax = v5133;

    // 0x14153635b: mov r11, qword ptr [rbp - 0xe0]
    r11 = v5288;

    // 0x141536362: or rax, r11
    rax = t180;

    // 0x141536365: or rax, r13
    rax = t181;

    // 0x141536376: imul rax, qword ptr [rbp - 0x40]
    rax = t182;

    // 0x141536385: lea rdi, [rax + rcx]
    rdi = t183;

    // 0x141536389: imul rdi, r13
    rdi = t184;

    // 0x141536391: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3130;

    // 0x1415363bc: add rcx, r8
    rcx = v6196;

    // 0x1415363c9: mov r9, qword ptr [rbp - 0x90]
    r9 = v3582;

    // 0x1415363d4: lea r13, [r9 + rcx]
    r13 = v6210;

    // 0x1415363d8: add rdx, rcx
    rdx = v6212;

    // 0x1415363e9: add rcx, r8
    rcx = v6196;

    // 0x1415363ec: sub r14, rsi
    r14 = t185;

    // 0x1415363f6: sub r14, r15
    r14 = t186;

    // 0x141536403: add r12, r14
    r12 = t187;

    // 0x141536406: mov r14, r11
    r14 = v6119;

    // 0x141536409: imul r12, r11
    r12 = t188;

    // 0x14153640d: mov r8, qword ptr [rbp - 8]
    r8 = v5757;

    // 0x141536411: sub r8, rsi
    r8 = t189;

    // 0x141536414: sub r8, r15
    r8 = t190;

    // 0x141536417: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4349;

    // 0x14153641e: sub r8, r12
    r8 = t191;

    // 0x141536421: sub r8, r9
    r8 = t192;

    // 0x14153642e: add r9, r8
    r9 = t193;

    // 0x141536435: mov r11, qword ptr [rbp - 0x18]
    r11 = v5133;

    // 0x141536439: mov r8, qword ptr [rbp - 0x38]
    r8 = v6084;

    // 0x14153643d: imul r8, r11
    r8 = v6342;

    // 0x141536445: imul r13, r11
    r13 = v6216;

    // 0x141536449: sub rax, rdi
    rax = t194;

    // 0x141536456: add rdi, rax
    rdi = t195;

    // 0x141536459: imul rdi, r11
    rdi = v6373;

    // 0x14153646e: mov r9, qword ptr [rbp - 0x28]
    r9 = v5931;

    // 0x141536472: add r9, r8
    r9 = t196;

    // 0x141536475: add r9, -0x70be7
    r9 = t197;

    // 0x141536480: sub rax, rdi
    rax = t198;

    // 0x141536483: add r8, rax
    r8 = t199;

    // 0x141536486: imul r8, r14
    r8 = t200;

    // 0x14153648e: sub rax, r8
    rax = t201;

    // 0x14153649b: add rdi, rax
    rdi = t202;

    // 0x14153649e: mov r15, qword ptr [rbp - 0x60]
    r15 = v5742;

    // 0x1415364a2: sub r15, qword ptr [rbp - 0xc0]
    r15 = t203;

    // 0x1415364ad: mov r11, qword ptr [rbp - 0x68]
    r11 = v5727;

    // 0x1415364b1: sub r11, qword ptr [rbp - 0x98]
    r11 = t204;

    // 0x1415364bf: imul rdx, r14
    rdx = t205;

    // 0x1415364c6: sub rcx, rdx
    rcx = t206;

    // 0x1415364cd: mov r9, qword ptr [rbp - 0x20]
    r9 = v5356;

    // 0x1415364d1: sub r9, qword ptr [rbp - 0xc8]
    r9 = t207;

    // 0x1415364dc: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5371;

    // 0x1415364e3: sub r8, qword ptr [rbp - 0xb8]
    r8 = t208;

    // 0x1415364ee: mov rax, qword ptr [rbp - 8]
    rax = v6321;

    // 0x141536502: or r10, r14
    r10 = v6277;

    // 0x141536505: mov rax, qword ptr [rbp - 0x30]
    rax = v6041;

    // 0x141536509: mov r14, qword ptr [rbp - 0x38]
    r14 = v6344;

    // 0x14153650d: sub rax, r14
    rax = t209;

    // 0x141536510: sub rax, rbx
    rax = t210;

    // 0x141536513: imul rax, r10
    rax = t211;

    // 0x141536517: mov r10, rax
    r10 = v6623;

    // 0x14153651a: add rbx, qword ptr [rbp - 0x80]
    rbx = t212;

    // 0x14153651e: add rbx, r14
    rbx = t213;

    // 0x14153652b: add rax, rbx
    rax = t214;

    // 0x14153652e: add rax, r10
    rax = t215;

    // 0x141536531: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2673;

    // 0x141536538: mov r14, qword ptr [rbp - 0x28]
    r14 = v6408;

    // 0x141536543: add r15, qword ptr [rbp - 0xc0]
    r15 = v4375;

    // 0x14153654e: add r11, qword ptr [rbp - 0x98]
    r11 = v2792;

    // 0x14153657d: add rdi, rax
    rdi = v6729;

    // 0x141536580: add rdi, r13
    rdi = v6359;

    // 0x141536583: add rdi, rdx
    rdi = t216;

    // 0x141536586: add rcx, rdi
    rcx = v6755;

    // 0x141536590: add r9, qword ptr [rbp - 0xc8]
    r9 = v4388;

    // 0x14153659e: add r8, qword ptr [rbp - 0xb8]
    r8 = v4522;

    // 0x1415365ac: mov rax, qword ptr [rbp - 0x88]
    rax = v4418;

    // 0x1415365b3: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4401;

    // 0x1415365ba: sub rcx, rax
    rcx = v6822;

    // 0x1415365bd: mov r9, qword ptr [rbp - 0x58]
    r9 = v5812;

    // 0x1415365c1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6128;

    // 0x1415365c5: or rdx, r9
    rdx = v6834;

    // 0x1415365c8: imul rdx, rcx
    rdx = t217;

    // 0x1415365cc: add rdx, rax
    rdx = v6843;

    // 0x1415365d6: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4349;

    // 0x1415365dd: add rsi, rdi
    rsi = t218;

    // 0x1415365e0: add rsi, qword ptr [rbp - 0xd8]
    rsi = t219;

    // 0x1415365e7: add rsi, r12
    rsi = t220;

    // 0x1415365f4: add rax, rsi
    rax = t221;

    // 0x1415365f7: add rax, qword ptr [rbp - 8]
    rax = v6894;

    // 0x141536624: mov r8, qword ptr [rbp - 0x70]
    r8 = v5839;

    // 0x14153662c: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3602;

    // 0x141536633: mov rsi, rdi
    rsi = v6866;

    // 0x141536646: add rax, r8
    rax = v6971;

    // 0x14153665a: imul rax, qword ptr [rbp - 0x40]
    rax = t222;

    // 0x14153665f: add rax, rcx
    rax = t223;

    // 0x141536662: add rax, qword ptr [rbp - 0x78]
    rax = t224;

    // 0x141536666: add rax, qword ptr [rbp - 0x90]
    rax = t225;

    // 0x14153666d: add rax, qword ptr [rbp - 0x18]
    rax = t226;

    // 0x141536671: add rax, qword ptr [rbp - 0x20]
    rax = v7028;

    // 0x14153667f: add rcx, rax
    rcx = t227;

    // 0x141536682: add rcx, r14
    rcx = t228;

    // 0x141536685: mov r12, r10
    r12 = v6663;

    // 0x14153668f: pop rbp
    rbp = v2057;

    // 0x1403e4c0e: mov rsp, r12
    rsp = v7062;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6655;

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
    r14 = v6689;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6708;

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
    rax = v6763;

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
    rbx = v6782;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6801;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6847;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e4c1e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t229;
    *(uint8_t*)0x7fff001fee4e = t230;
    *(uint8_t*)0x7fff001fee4d = t231;
    *(uint8_t*)0x7fff001fee4c = t232;
    *(uint8_t*)0x7fff001fee4b = t233;
    *(uint8_t*)0x7fff001fee4a = t234;
    *(uint8_t*)0x7fff001fee49 = t235;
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
    *(uint8_t*)0x7fff001fee77 = t236;
    *(uint8_t*)0x7fff001fee76 = t237;
    *(uint8_t*)0x7fff001fee75 = t238;
    *(uint8_t*)0x7fff001fee74 = t239;
    *(uint8_t*)0x7fff001fee73 = t240;
    *(uint8_t*)0x7fff001fee72 = t241;
    *(uint8_t*)0x7fff001fee71 = t242;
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
    *(uint8_t*)0x7fff001fee97 = t243;
    *(uint8_t*)0x7fff001fee96 = t244;
    *(uint8_t*)0x7fff001fee95 = t245;
    *(uint8_t*)0x7fff001fee94 = t246;
    *(uint8_t*)0x7fff001fee93 = t247;
    *(uint8_t*)0x7fff001fee92 = t248;
    *(uint8_t*)0x7fff001fee91 = t249;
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
    *(uint8_t*)0x7fff001feecf = t250;
    *(uint8_t*)0x7fff001feece = t251;
    *(uint8_t*)0x7fff001feecd = t252;
    *(uint8_t*)0x7fff001feecc = t253;
    *(uint8_t*)0x7fff001feecb = t254;
    *(uint8_t*)0x7fff001feeca = t255;
    *(uint8_t*)0x7fff001feec9 = t256;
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
    *(uint8_t*)0x7fff001fee27 = t257;
    *(uint8_t*)0x7fff001fee26 = t258;
    *(uint8_t*)0x7fff001fee25 = t259;
    *(uint8_t*)0x7fff001fee24 = t260;
    *(uint8_t*)0x7fff001fee23 = t261;
    *(uint8_t*)0x7fff001fee22 = t262;
    *(uint8_t*)0x7fff001fee21 = t263;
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
    *(uint8_t*)0x7fff001fef2f = t264;
    *(uint8_t*)0x7fff001fef2e = t265;
    *(uint8_t*)0x7fff001fef2d = t266;
    *(uint8_t*)0x7fff001fef2c = t267;
    *(uint8_t*)0x7fff001fef2b = t268;
    *(uint8_t*)0x7fff001fef2a = t269;
    *(uint8_t*)0x7fff001fef29 = t270;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t271;
    *(uint8_t*)0x7fff001fef3e = t272;
    *(uint8_t*)0x7fff001fef3d = t273;
    *(uint8_t*)0x7fff001fef3c = t274;
    *(uint8_t*)0x7fff001fef3b = t275;
    *(uint8_t*)0x7fff001fef3a = t276;
    *(uint8_t*)0x7fff001fef39 = t277;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t278;
    *(uint8_t*)0x7fff001fef46 = t279;
    *(uint8_t*)0x7fff001fef45 = t280;
    *(uint8_t*)0x7fff001fef44 = t281;
    *(uint8_t*)0x7fff001fef43 = t282;
    *(uint8_t*)0x7fff001fef42 = t283;
    *(uint8_t*)0x7fff001fef41 = t284;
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
    *(uint8_t*)0x7fff001fef67 = t285;
    *(uint8_t*)0x7fff001fef66 = t286;
    *(uint8_t*)0x7fff001fef65 = t287;
    *(uint8_t*)0x7fff001fef64 = t288;
    *(uint8_t*)0x7fff001fef63 = t289;
    *(uint8_t*)0x7fff001fef62 = t290;
    *(uint8_t*)0x7fff001fef61 = t291;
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
    *(uint8_t*)0x7fff001fef97 = t292;
    *(uint8_t*)0x7fff001fef96 = t293;
    *(uint8_t*)0x7fff001fef95 = t294;
    *(uint8_t*)0x7fff001fef94 = t295;
    *(uint8_t*)0x7fff001fef93 = t296;
    *(uint8_t*)0x7fff001fef92 = t297;
    *(uint8_t*)0x7fff001fef91 = t298;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t299;
    *(uint8_t*)0x7fff001fef9e = t300;
    *(uint8_t*)0x7fff001fef9d = t301;
    *(uint8_t*)0x7fff001fef9c = t302;
    *(uint8_t*)0x7fff001fef9b = t303;
    *(uint8_t*)0x7fff001fef9a = t304;
    *(uint8_t*)0x7fff001fef99 = t305;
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
    *(uint8_t*)0x7fff001fefb7 = t306;
    *(uint8_t*)0x7fff001fefb6 = t307;
    *(uint8_t*)0x7fff001fefb5 = t308;
    *(uint8_t*)0x7fff001fefb4 = t309;
    *(uint8_t*)0x7fff001fefb3 = t310;
    *(uint8_t*)0x7fff001fefb2 = t311;
    *(uint8_t*)0x7fff001fefb1 = t312;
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

    // 0x14039606c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f59bc2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f59bd3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1415358ac: push rbp
    *(uint8_t*)0x7fff001fee37 = t285;
    *(uint8_t*)0x7fff001fee36 = t286;
    *(uint8_t*)0x7fff001fee35 = t287;
    *(uint8_t*)0x7fff001fee34 = t288;
    *(uint8_t*)0x7fff001fee33 = t289;
    *(uint8_t*)0x7fff001fee32 = t290;
    *(uint8_t*)0x7fff001fee31 = t291;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415358bf: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t313;
    *(uint8_t*)0x7fff001fed9e = t314;
    *(uint8_t*)0x7fff001fed9d = t315;
    *(uint8_t*)0x7fff001fed9c = t316;
    *(uint8_t*)0x7fff001fed9b = t317;
    *(uint8_t*)0x7fff001fed9a = t318;
    *(uint8_t*)0x7fff001fed99 = t319;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1415358e0: cmp rdx, rax
    *(bytes<0>*)<sym> = t320;

    // 0x1415358e3: adc esi, 0
    *(bytes<0>*)<sym> = t321;

    // 0x1415358f5: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t322;
    *(uint8_t*)0x7fff001fedf6 = t323;
    *(uint8_t*)0x7fff001fedf5 = t324;
    *(uint8_t*)0x7fff001fedf4 = t325;
    *(uint8_t*)0x7fff001fedf3 = t326;
    *(uint8_t*)0x7fff001fedf2 = t327;
    *(uint8_t*)0x7fff001fedf1 = t328;
    *(uint64_t*)0x7fff001fedf0 = v2851;

    // 0x141535905: cmp r10, rax
    *(bytes<0>*)<sym> = 0x53195d9c997d5cd8;

    // 0x14153591d: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x14153592e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t329;
    *(uint8_t*)0x7fff001fedae = t330;
    *(uint8_t*)0x7fff001fedad = t331;
    *(uint8_t*)0x7fff001fedac = t332;
    *(uint8_t*)0x7fff001fedab = t333;
    *(uint8_t*)0x7fff001fedaa = t334;
    *(uint8_t*)0x7fff001feda9 = t335;
    *(uint64_t*)0x7fff001feda8 = v2915;

    // 0x141535935: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2886;

    // 0x141535949: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2888;

    // 0x14153596d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2bb82c1d6da24e7c;

    // 0x141535973: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3008;

    // 0x1415359a8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfe45c0a31c5498a6;

    // 0x1415359e9: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3130;

    // 0x141535a74: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3216;

    // 0x141535a86: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141535a8c: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x816fbd;

    // 0x141535ac7: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141535ad5: test r15d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141535ae7: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x8e32b1;

    // 0x141535b09: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3582;

    // 0x141535b1e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3602;

    // 0x141535b84: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0xa6;
    *(uint8_t*)0x7fff001fedee = 0x56;
    *(uint8_t*)0x7fff001feded = 0x80;
    *(uint8_t*)0x7fff001fedec = 0xaf;
    *(uint8_t*)0x7fff001fedeb = 0xba;
    *(uint8_t*)0x7fff001fedea = 0xef;
    *(uint8_t*)0x7fff001fede9 = 0xc1;
    *(uint64_t*)0x7fff001fede8 = v2842;

    // 0x141535ba9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3756;

    // 0x141535bca: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3794;

    // 0x141535d05: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v3077;

    // 0x141535d11: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4151;

    // 0x141535d1d: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v4168;

    // 0x141535d25: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v4183;

    // 0x141535d2d: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v4198;

    // 0x141535d35: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4213;

    // 0x141535d3c: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t336;
    *(uint8_t*)0x7fff001fedb6 = t337;
    *(uint8_t*)0x7fff001fedb5 = t338;
    *(uint8_t*)0x7fff001fedb4 = t339;
    *(uint8_t*)0x7fff001fedb3 = t340;
    *(uint8_t*)0x7fff001fedb2 = t341;
    *(uint8_t*)0x7fff001fedb1 = t342;
    *(uint64_t*)0x7fff001fedb0 = v4228;

    // 0x141535d91: cmp r11, rcx
    *(bytes<0>*)<sym> = t343;

    // 0x141535d9e: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x57;
    *(uint8_t*)0x7fff001fed96 = 0x10;
    *(uint8_t*)0x7fff001fed95 = 0x64;
    *(uint8_t*)0x7fff001fed94 = 0xd9;
    *(uint8_t*)0x7fff001fed93 = 0x11;
    *(uint8_t*)0x7fff001fed92 = 0xe1;
    *(uint8_t*)0x7fff001fed91 = 0x53;
    *(uint64_t*)0x7fff001fed90 = v4349;

    // 0x141535da9: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t344;
    *(uint8_t*)0x7fff001fee06 = t345;
    *(uint8_t*)0x7fff001fee05 = t346;
    *(uint8_t*)0x7fff001fee04 = t347;
    *(uint8_t*)0x7fff001fee03 = t348;
    *(uint8_t*)0x7fff001fee02 = t349;
    *(uint8_t*)0x7fff001fee01 = t350;
    *(uint64_t*)0x7fff001fee00 = v4362;

    // 0x141535db1: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t351;
    *(uint8_t*)0x7fff001fed76 = t352;
    *(uint8_t*)0x7fff001fed75 = t353;
    *(uint8_t*)0x7fff001fed74 = t354;
    *(uint8_t*)0x7fff001fed73 = t355;
    *(uint8_t*)0x7fff001fed72 = t356;
    *(uint8_t*)0x7fff001fed71 = t357;
    *(uint64_t*)0x7fff001fed70 = v4375;

    // 0x141535dbf: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t358;
    *(uint8_t*)0x7fff001fed6e = t359;
    *(uint8_t*)0x7fff001fed6d = t360;
    *(uint8_t*)0x7fff001fed6c = t361;
    *(uint8_t*)0x7fff001fed6b = t362;
    *(uint8_t*)0x7fff001fed6a = t363;
    *(uint8_t*)0x7fff001fed69 = t364;
    *(uint64_t*)0x7fff001fed68 = v4388;

    // 0x141535dcd: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t365;
    *(uint8_t*)0x7fff001fed46 = t366;
    *(uint8_t*)0x7fff001fed45 = t367;
    *(uint8_t*)0x7fff001fed44 = t368;
    *(uint8_t*)0x7fff001fed43 = t369;
    *(uint8_t*)0x7fff001fed42 = t370;
    *(uint8_t*)0x7fff001fed41 = t371;
    *(uint64_t*)0x7fff001fed40 = v4401;

    // 0x141535de3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4418;

    // 0x141535e20: mov qword ptr [rcx + r14], r15
    *(uint8_t*)0x7fff001ff00f = 0x54;
    *(uint8_t*)0x7fff001ff00e = 0x11;
    *(uint8_t*)0x7fff001ff00d = 0x1c;
    *(uint8_t*)0x7fff001ff00c = 0x65;
    *(uint8_t*)0x7fff001ff00b = 0x62;
    *(uint8_t*)0x7fff001ff00a = 0x81;
    *(uint8_t*)0x7fff001ff009 = 0x6f;
    *(uint64_t*)0x7fff001ff008 = v3704;

    // 0x141535e24: and r11d, edi
    *(bytes<0>*)<sym> = t372;

    // 0x141535e27: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t373;
    *(uint8_t*)0x7fff001fedf6 = t374;
    *(uint8_t*)0x7fff001fedf5 = t375;
    *(uint8_t*)0x7fff001fedf4 = t376;
    *(uint8_t*)0x7fff001fedf3 = t377;
    *(uint8_t*)0x7fff001fedf2 = t378;
    *(uint8_t*)0x7fff001fedf1 = t379;
    *(uint64_t*)0x7fff001fedf0 = v4489;

    // 0x141535ed0: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4681;

    // 0x141535eec: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t380;
    *(uint8_t*)0x7fff001fed7e = t381;
    *(uint8_t*)0x7fff001fed7d = t382;
    *(uint8_t*)0x7fff001fed7c = t383;
    *(uint8_t*)0x7fff001fed7b = t384;
    *(uint8_t*)0x7fff001fed7a = t385;
    *(uint8_t*)0x7fff001fed79 = t386;
    *(uint64_t*)0x7fff001fed78 = v4522;

    // 0x141535f25: cmp r10, rcx
    *(bytes<0>*)<sym> = t387;

    // 0x141535f54: movzx ecx, dil
    *(bytes<0>*)<sym> = t388;
    *(bytes<0>*)<sym> = t389;

    // 0x141535f58: and r10d, ecx
    *(bytes<0>*)<sym> = t390;

    // 0x141535f5b: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t391;
    *(uint8_t*)0x7fff001fede6 = t392;
    *(uint8_t*)0x7fff001fede5 = t393;
    *(uint8_t*)0x7fff001fede4 = t394;
    *(uint8_t*)0x7fff001fede3 = t395;
    *(uint8_t*)0x7fff001fede2 = t396;
    *(uint8_t*)0x7fff001fede1 = t397;
    *(uint64_t*)0x7fff001fede0 = v4849;

    // 0x14153604a: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5133;

    // 0x141536097: cmp r8, rcx
    *(bytes<0>*)<sym> = t398;

    // 0x1415360c3: movzx ecx, dl
    *(bytes<0>*)<sym> = t399;
    *(bytes<0>*)<sym> = t400;

    // 0x1415360c6: and r11d, ecx
    *(bytes<0>*)<sym> = t401;

    // 0x1415360c9: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t402;
    *(uint8_t*)0x7fff001fed56 = t403;
    *(uint8_t*)0x7fff001fed55 = t404;
    *(uint8_t*)0x7fff001fed54 = t405;
    *(uint8_t*)0x7fff001fed53 = t406;
    *(uint8_t*)0x7fff001fed52 = t407;
    *(uint8_t*)0x7fff001fed51 = t408;
    *(uint64_t*)0x7fff001fed50 = v5288;

    // 0x1415360ff: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5356;

    // 0x1415361b3: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t409;
    *(uint8_t*)0x7fff001fee0e = t410;
    *(uint8_t*)0x7fff001fee0d = t411;
    *(uint8_t*)0x7fff001fee0c = t412;
    *(uint8_t*)0x7fff001fee0b = t413;
    *(uint8_t*)0x7fff001fee0a = t414;
    *(uint8_t*)0x7fff001fee09 = t415;
    *(uint64_t*)0x7fff001fee08 = v5558;

    // 0x1415361d8: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5604;

    // 0x1415361f3: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5371;

    // 0x14153622c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x44b4d2bc18aaedd8;

    // 0x14153623e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5727;

    // 0x14153624a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5742;

    // 0x141536256: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5757;

    // 0x14153629d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x18;
    *(uint8_t*)0x7fff001fedc6 = 0x19;
    *(uint8_t*)0x7fff001fedc5 = 0xb0;
    *(uint8_t*)0x7fff001fedc4 = 0xb8;
    *(uint8_t*)0x7fff001fedc3 = 0x23;
    *(uint8_t*)0x7fff001fedc2 = 0xc1;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v5839;

    // 0x1415362c5: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5812;

    // 0x1415362d0: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t416;
    *(uint8_t*)0x7fff001fee0e = t417;
    *(uint8_t*)0x7fff001fee0d = t418;
    *(uint8_t*)0x7fff001fee0c = t419;
    *(uint8_t*)0x7fff001fee0b = t420;
    *(uint8_t*)0x7fff001fee0a = t421;
    *(uint8_t*)0x7fff001fee09 = t422;
    *(uint64_t*)0x7fff001fee08 = v5931;

    // 0x14153631c: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x5f;
    *(uint8_t*)0x7fff001fedb6 = 0x40;
    *(uint8_t*)0x7fff001fedb5 = 0x91;
    *(uint8_t*)0x7fff001fedb4 = 0xad;
    *(uint8_t*)0x7fff001fedb3 = 0x5c;
    *(uint8_t*)0x7fff001fedb2 = 0x6e;
    *(uint8_t*)0x7fff001fedb1 = 0xdc;
    *(uint64_t*)0x7fff001fedb0 = v6011;

    // 0x141536334: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t423;
    *(uint8_t*)0x7fff001fee06 = t424;
    *(uint8_t*)0x7fff001fee05 = t425;
    *(uint8_t*)0x7fff001fee04 = t426;
    *(uint8_t*)0x7fff001fee03 = t427;
    *(uint8_t*)0x7fff001fee02 = t428;
    *(uint8_t*)0x7fff001fee01 = t429;
    *(uint64_t*)0x7fff001fee00 = v6041;

    // 0x14153634c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t430;
    *(uint8_t*)0x7fff001fedfe = t431;
    *(uint8_t*)0x7fff001fedfd = t432;
    *(uint8_t*)0x7fff001fedfc = t433;
    *(uint8_t*)0x7fff001fedfb = t434;
    *(uint8_t*)0x7fff001fedfa = t435;
    *(uint8_t*)0x7fff001fedf9 = t436;
    *(uint64_t*)0x7fff001fedf8 = v6084;

    // 0x141536368: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t437;
    *(uint8_t*)0x7fff001fee26 = t438;
    *(uint8_t*)0x7fff001fee25 = t439;
    *(uint8_t*)0x7fff001fee24 = t440;
    *(uint8_t*)0x7fff001fee23 = t441;
    *(uint8_t*)0x7fff001fee22 = t442;
    *(uint8_t*)0x7fff001fee21 = t443;
    *(uint64_t*)0x7fff001fee20 = v6128;

    // 0x14153638d: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t444;
    *(uint8_t*)0x7fff001fedbe = t445;
    *(uint8_t*)0x7fff001fedbd = t446;
    *(uint8_t*)0x7fff001fedbc = t447;
    *(uint8_t*)0x7fff001fedbb = t448;
    *(uint8_t*)0x7fff001fedba = t449;
    *(uint8_t*)0x7fff001fedb9 = t450;
    *(uint64_t*)0x7fff001fedb8 = v6156;

    // 0x14153639c: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6173;

    // 0x1415363ef: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t451;
    *(uint8_t*)0x7fff001fed5e = t452;
    *(uint8_t*)0x7fff001fed5d = t453;
    *(uint8_t*)0x7fff001fed5c = t454;
    *(uint8_t*)0x7fff001fed5b = t455;
    *(uint8_t*)0x7fff001fed5a = t456;
    *(uint8_t*)0x7fff001fed59 = t457;
    *(uint64_t*)0x7fff001fed58 = v6000;

    // 0x141536431: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t458;
    *(uint8_t*)0x7fff001fee2e = t459;
    *(uint8_t*)0x7fff001fee2d = t460;
    *(uint8_t*)0x7fff001fee2c = t461;
    *(uint8_t*)0x7fff001fee2b = t462;
    *(uint8_t*)0x7fff001fee2a = t463;
    *(uint8_t*)0x7fff001fee29 = t464;
    *(uint64_t*)0x7fff001fee28 = v6321;

    // 0x141536441: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t465;
    *(uint8_t*)0x7fff001fedfe = t466;
    *(uint8_t*)0x7fff001fedfd = t467;
    *(uint8_t*)0x7fff001fedfc = t468;
    *(uint8_t*)0x7fff001fedfb = t469;
    *(uint8_t*)0x7fff001fedfa = t470;
    *(uint8_t*)0x7fff001fedf9 = t471;
    *(uint64_t*)0x7fff001fedf8 = v6344;

    // 0x14153645d: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t472;
    *(uint8_t*)0x7fff001feda6 = t473;
    *(uint8_t*)0x7fff001feda5 = t474;
    *(uint8_t*)0x7fff001feda4 = t475;
    *(uint8_t*)0x7fff001feda3 = t476;
    *(uint8_t*)0x7fff001feda2 = t477;
    *(uint8_t*)0x7fff001feda1 = t478;
    *(uint64_t*)0x7fff001feda0 = v6381;

    // 0x14153647c: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t479;
    *(uint8_t*)0x7fff001fee0e = t480;
    *(uint8_t*)0x7fff001fee0d = t481;
    *(uint8_t*)0x7fff001fee0c = t482;
    *(uint8_t*)0x7fff001fee0b = t483;
    *(uint8_t*)0x7fff001fee0a = t484;
    *(uint8_t*)0x7fff001fee09 = t485;
    *(uint64_t*)0x7fff001fee08 = v6408;

    // 0x14153648a: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t486;
    *(uint8_t*)0x7fff001fee1e = t487;
    *(uint8_t*)0x7fff001fee1d = t488;
    *(uint8_t*)0x7fff001fee1c = t489;
    *(uint8_t*)0x7fff001fee1b = t490;
    *(uint8_t*)0x7fff001fee1a = t491;
    *(uint8_t*)0x7fff001fee19 = t492;
    *(uint64_t*)0x7fff001fee18 = v6443;

    // 0x1415364f6: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6566;

    // 0x1415364fe: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6581;

    // 0x14153653c: mov qword ptr [r10], r14
    *(uint8_t*)0x7fff001fee47 = t493;
    *(uint8_t*)0x7fff001fee46 = t494;
    *(uint8_t*)0x7fff001fee45 = t495;
    *(uint8_t*)0x7fff001fee44 = t496;
    *(uint8_t*)0x7fff001fee43 = t497;
    *(uint8_t*)0x7fff001fee42 = t498;
    *(uint8_t*)0x7fff001fee41 = t499;
    *(uint64_t*)0x7fff001fee40 = v6665;

    // 0x14153653f: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t500;
    *(uint8_t*)0x7fff001fee4e = t501;
    *(uint8_t*)0x7fff001fee4d = t502;
    *(uint8_t*)0x7fff001fee4c = t503;
    *(uint8_t*)0x7fff001fee4b = t504;
    *(uint8_t*)0x7fff001fee4a = t505;
    *(uint8_t*)0x7fff001fee49 = t506;
    *(uint64_t*)0x7fff001fee48 = v6655;

    // 0x14153654a: mov qword ptr [r10 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t507;
    *(uint8_t*)0x7fff001fee96 = t508;
    *(uint8_t*)0x7fff001fee95 = t509;
    *(uint8_t*)0x7fff001fee94 = t510;
    *(uint8_t*)0x7fff001fee93 = t511;
    *(uint8_t*)0x7fff001fee92 = t512;
    *(uint8_t*)0x7fff001fee91 = t513;
    *(uint64_t*)0x7fff001fee90 = v6689;

    // 0x141536555: mov qword ptr [r10 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t514;
    *(uint8_t*)0x7fff001feece = t515;
    *(uint8_t*)0x7fff001feecd = t516;
    *(uint8_t*)0x7fff001feecc = t517;
    *(uint8_t*)0x7fff001feecb = t518;
    *(uint8_t*)0x7fff001feeca = t519;
    *(uint8_t*)0x7fff001feec9 = t520;
    *(uint64_t*)0x7fff001feec8 = v6708;

    // 0x141536589: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t521;
    *(uint8_t*)0x7fff001fef36 = t522;
    *(uint8_t*)0x7fff001fef35 = t523;
    *(uint8_t*)0x7fff001fef34 = t524;
    *(uint8_t*)0x7fff001fef33 = t525;
    *(uint8_t*)0x7fff001fef32 = t526;
    *(uint8_t*)0x7fff001fef31 = t527;
    *(uint64_t*)0x7fff001fef30 = v6763;

    // 0x141536597: mov qword ptr [r10 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t528;
    *(uint8_t*)0x7fff001fef96 = t529;
    *(uint8_t*)0x7fff001fef95 = t530;
    *(uint8_t*)0x7fff001fef94 = t531;
    *(uint8_t*)0x7fff001fef93 = t532;
    *(uint8_t*)0x7fff001fef92 = t533;
    *(uint8_t*)0x7fff001fef91 = t534;
    *(uint64_t*)0x7fff001fef90 = v6782;

    // 0x1415365a5: mov qword ptr [r10 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t535;
    *(uint8_t*)0x7fff001fef9e = t536;
    *(uint8_t*)0x7fff001fef9d = t537;
    *(uint8_t*)0x7fff001fef9c = t538;
    *(uint8_t*)0x7fff001fef9b = t539;
    *(uint8_t*)0x7fff001fef9a = t540;
    *(uint8_t*)0x7fff001fef99 = t541;
    *(uint64_t*)0x7fff001fef98 = v6801;

    // 0x1415365cf: mov qword ptr [r10 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t542;
    *(uint8_t*)0x7fff001fefb6 = t543;
    *(uint8_t*)0x7fff001fefb5 = t544;
    *(uint8_t*)0x7fff001fefb4 = t545;
    *(uint8_t*)0x7fff001fefb3 = t546;
    *(uint8_t*)0x7fff001fefb2 = t547;
    *(uint8_t*)0x7fff001fefb1 = t548;
    *(uint64_t*)0x7fff001fefb0 = v6847;

    // 0x1415365fb: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t549;
    *(uint8_t*)0x7fff001fefde = t550;
    *(uint8_t*)0x7fff001fefdd = t551;
    *(uint8_t*)0x7fff001fefdc = t552;
    *(uint8_t*)0x7fff001fefdb = t553;
    *(uint8_t*)0x7fff001fefda = t554;
    *(uint8_t*)0x7fff001fefd9 = t555;
    *(uint64_t*)0x7fff001fefd8 = v6902;

    // 0x14153661d: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x2b;
    *(uint8_t*)0x7fff001fefe6 = 0x93;
    *(uint8_t*)0x7fff001fefe5 = 0x75;
    *(uint8_t*)0x7fff001fefe4 = 0x3;
    *(uint8_t*)0x7fff001fefe3 = 0xc9;
    *(uint8_t*)0x7fff001fefe2 = 0xc0;
    *(uint8_t*)0x7fff001fefe1 = 0x32;
    *(uint64_t*)0x7fff001fefe0 = v6932;

    // 0x141536649: mov qword ptr [r10 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x40;
    *(uint8_t*)0x7fff001fefe9 = 0x97;
    *(uint64_t*)0x7fff001fefe8 = v6979;

    // 0x1403e4c11: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x4c;
    *(uint64_t*)0x7fff001fee38 = 0x1403e4c16;

    // 0x1403e4c1e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x4c;
    *(uint64_t*)0x7fff001feff8 = 0x1403e4c22;

    // 0x54111c6562816fbd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t556;
    *(uint8_t*)0x54111c6562816fbd = t556;

    // 0x54111c6562816fbf: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t557;
    *(uint8_t*)0x54111c6562816fbd = t557;

    // 0x54111c6562816fc1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t558;
    *(uint8_t*)0x54111c6562816fbd = t558;

    // 0x54111c6562816fc3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t559;
    *(uint8_t*)0x54111c6562816fbd = t559;

    // 0x54111c6562816fc5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t560;
    *(uint8_t*)0x54111c6562816fbd = t560;

    // 0x54111c6562816fc7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t561;
    *(uint8_t*)0x54111c6562816fbd = t561;

    // 0x54111c6562816fc9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t562;
    *(uint8_t*)0x54111c6562816fbd = t562;

    // 0x54111c6562816fcb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t563;
    *(uint8_t*)0x54111c6562816fbd = t563;

    // 0x54111c6562816fcd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t564;
    *(uint8_t*)0x54111c6562816fbd = t564;

    // 0x54111c6562816fcf: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t565;
    *(uint8_t*)0x54111c6562816fbd = t565;

    // 0x54111c6562816fd1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t566;
    *(uint8_t*)0x54111c6562816fbd = t566;

    // 0x54111c6562816fd3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t567;
    *(uint8_t*)0x54111c6562816fbd = t567;

    // 0x54111c6562816fd5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t568;
    *(uint8_t*)0x54111c6562816fbd = t568;

    // 0x54111c6562816fd7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t569;
    *(uint8_t*)0x54111c6562816fbd = t569;

    // 0x54111c6562816fd9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t570;
    *(uint8_t*)0x54111c6562816fbd = t570;

    // 0x54111c6562816fdb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t571;
    *(uint8_t*)0x54111c6562816fbd = t571;

    // 0x54111c6562816fdd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t572;
    *(uint8_t*)0x54111c6562816fbd = t572;

    // 0x54111c6562816fdf: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t573;
    *(uint8_t*)0x54111c6562816fbd = t573;

    // 0x54111c6562816fe1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t574;
    *(uint8_t*)0x54111c6562816fbd = t574;

    // 0x54111c6562816fe3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t575;
    *(uint8_t*)0x54111c6562816fbd = t575;

    // 0x54111c6562816fe5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t576;
    *(uint8_t*)0x54111c6562816fbd = t576;

    // 0x54111c6562816fe7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t577;
    *(uint8_t*)0x54111c6562816fbd = t577;

    // 0x54111c6562816fe9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t578;
    *(uint8_t*)0x54111c6562816fbd = t578;

    // 0x54111c6562816feb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t579;
    *(uint8_t*)0x54111c6562816fbd = t579;

    // 0x54111c6562816fed: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t580;
    *(uint8_t*)0x54111c6562816fbd = t580;

    // 0x54111c6562816fef: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t581;
    *(uint8_t*)0x54111c6562816fbd = t581;

    // 0x54111c6562816ff1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t582;
    *(uint8_t*)0x54111c6562816fbd = t582;

    // 0x54111c6562816ff3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t583;
    *(uint8_t*)0x54111c6562816fbd = t583;

    // 0x54111c6562816ff5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t584;
    *(uint8_t*)0x54111c6562816fbd = t584;

    // 0x54111c6562816ff7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t585;
    *(uint8_t*)0x54111c6562816fbd = t585;

    // 0x54111c6562816ff9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t586;
    *(uint8_t*)0x54111c6562816fbd = t586;

    // 0x54111c6562816ffb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t587;
    *(uint8_t*)0x54111c6562816fbd = t587;

    // 0x54111c6562816ffd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t588;
    *(uint8_t*)0x54111c6562816fbd = t588;

    // 0x54111c6562816fff: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t589;
    *(uint8_t*)0x54111c6562816fbd = t589;

    // 0x54111c6562817001: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t590;
    *(uint8_t*)0x54111c6562816fbd = t590;

    // 0x54111c6562817003: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t591;
    *(uint8_t*)0x54111c6562816fbd = t591;

    // 0x54111c6562817005: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t592;
    *(uint8_t*)0x54111c6562816fbd = t592;

    // 0x54111c6562817007: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t593;
    *(uint8_t*)0x54111c6562816fbd = t593;

    // 0x54111c6562817009: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t594;
    *(uint8_t*)0x54111c6562816fbd = t594;

    // 0x54111c656281700b: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t595;
    *(uint8_t*)0x54111c6562816fbd = t595;

    // 0x54111c656281700d: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t596;
    *(uint8_t*)0x54111c6562816fbd = t596;

    // 0x54111c656281700f: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t597;
    *(uint8_t*)0x54111c6562816fbd = t597;

    // 0x54111c6562817011: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t598;
    *(uint8_t*)0x54111c6562816fbd = t598;
```
