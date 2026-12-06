# Devirtualized pseudocode — chain driver_140410e55

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140410e55` |
| seed | `0xfa6d8c7b7e5816ff` |
| insns_emulated | `3645` |
| expected_insns | `975` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe19d4d24663fe14e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 913 |
| raw mem_writes | 6367 |
| stmts after lifting | 2148 |
| constant-only writes before fold | 1238 |
| constant-only writes after fold  | 1238 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 615 |
| CSE duplicate RHS avoided | 78 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0xe19d4d24663fccee
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe19d4d24663fe150
```

## CSE common sub-expressions

```
    t1 = (v3805 - v3807)
    t2 = (v3819 + v3809)
    t3 = (v3834 + v3826)
    t4 = (v3846 + v3809)
    t5 = (v3863 + v3855)
    t6 = (v3875 ^ v3873)
    t7 = (v3877 * v3873)
    t8 = (v3888 >> 0x3c)
    t9 = (v3914 >> 0x20)
   t10 = zext<?>(v3925)
   t11 = (v3918 >> (zext<64>(extract<7:0>(v3890)) & 0x3f))
   t12 = (v3928 ^ v3884)
   t13 = (v3944 ^ v3942)
   t14 = (v3946 * v3942)
   t15 = (v3957 >> 0x3c)
   t16 = (v3966 >> 0x20)
   t17 = zext<?>(v3977)
   t18 = (v3970 >> (zext<64>(extract<7:0>(v3959)) & 0x3f))
   t19 = (v3935 * v3873)
   t20 = (v3993 ^ v3991)
   t21 = (v3995 * v3991)
   t22 = (v4006 >> 0x3c)
   t23 = (v4015 >> 0x20)
   t24 = zext<?>(v4026)
   t25 = (v4019 >> (zext<64>(extract<7:0>(v4008)) & 0x3f))
   t26 = (v3980 ^ v3953)
   t27 = (v4036 * v3942)
   t28 = (v4029 ^ v4002)
   t29 = (v4047 * v3991)
   t30 = (v4054 ^ v4043)
   t31 = (v4067 ^ v4065)
   t32 = (v4069 * v4065)
   t33 = (v4080 >> 0x3c)
   t34 = (v4089 >> 0x20)
   t35 = zext<?>(v4100)
   t36 = (v4093 >> (zext<64>(extract<7:0>(v4082)) & 0x3f))
   t37 = (v4110 ^ v4058)
   t38 = (v4103 ^ v4076)
   t39 = (v4119 * v4065)
   t40 = (v4126 ^ v4043)
   t41 = (v4137 ^ v4130)
   t42 = (v3987 ^ v4043)
   t43 = (v4202 + v4184)
   t44 = (v4139 | v4112)
   t45 = concat(0x0, ((v4224 == 1) ? 0x1 : 0x0))
   t46 = (v3663 ^ v4228)
   t47 = (v4230 * v4228)
   t48 = (v4241 >> 0x3c)
   t49 = (v4250 >> 0x20)
   t50 = zext<?>(v4261)
   t51 = (v4254 >> (zext<64>(extract<7:0>(v4243)) & 0x3f))
   t52 = (v4264 ^ v4237)
   t53 = (v4287 * v4228)
   t54 = (v4294 ^ v4043)
   t55 = concat(0x0, ((v4313 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v4319)
   t57 = (v4344 ^ v4340)
   t58 = (v4346 * v4340)
   t59 = (v4357 >> 0x3c)
   t60 = (v4383 >> 0xe)
   t61 = zext<?>(v4394)
   t62 = (v4387 >> (zext<64>(extract<7:0>(v4359)) & 0x3f))
   t63 = (v4397 ^ v4353)
   t64 = (v4413 ^ v4411)
   t65 = (v4415 * v4411)
   t66 = (v4426 >> 0x3c)
   t67 = (v4435 >> 0xe)
   t68 = zext<?>(v4446)
   t69 = (v4439 >> (zext<64>(extract<7:0>(v4428)) & 0x3f))
   t70 = (v4404 * v4340)
   t71 = (v4449 ^ v4422)
   t72 = (v4460 * v4411)
   t73 = (v4204 * v4327)
   t74 = (v4512 - v4471)
   t75 = (v4456 ^ v4467)
   t76 = (v4533 ^ v4526)
   t77 = concat(0x0, ((v4547 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v4562)
   t79 = (v4574 ^ v4572)
   t80 = (v4576 * v4572)
   t81 = (v4587 >> 0x3c)
   t82 = (v4596 >> 0xe)
   t83 = zext<?>(v4607)
   t84 = (v4600 >> (zext<64>(extract<7:0>(v4589)) & 0x3f))
   t85 = (v4610 ^ v4583)
   t86 = (v4617 * v4572)
   t87 = (v4624 ^ v4467)
   t88 = (v4644 ^ v4637)
   t89 = concat(0x0, ((v4658 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4673)
   t91 = (v4685 ^ v4683)
   t92 = (v4687 * v4683)
   t93 = (v4698 >> 0x3c)
   t94 = (v4707 >> 0xe)
   t95 = zext<?>(v4718)
   t96 = (v4711 >> (zext<64>(extract<7:0>(v4700)) & 0x3f))
   t97 = (v4721 ^ v4694)
   t98 = (v4728 * v4683)
   t99 = (v4735 ^ v4467)
  t100 = (v4746 ^ v4739)
  t101 = concat(0x0, ((v4753 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v4779)
  t103 = (v4809 ^ v4807)
  t104 = (v4811 * v4807)
  t105 = (v4822 >> 0x3c)
  t106 = (v4831 >> 0xe)
  t107 = zext<?>(v4844)
  t108 = (v4837 >> (zext<64>(extract<7:0>(v4824)) & 0x3f))
  t109 = (v4847 ^ v4833)
  t110 = (v4854 * v4807)
  t111 = (v4861 ^ v4467)
  t112 = (v4891 - v4883)
  t113 = (v4901 + v4893)
  t114 = (v5063 - v4915)
  t115 = (v5409 - v4915)
  t116 = (v5440 + v5432)
  t117 = (v5602 - v5594)
  t118 = (v5937 - v4915)
  t119 = (v5971 + v5963)
  t120 = (v5594 + v3479)
  t121 = (v5997 + v5989)
  t122 = (v6041 - v4925)
  t123 = (v6043 + v6055)
  t124 = (v6070 - v4925)
  t125 = (v6082 * v6072)
  t126 = (v6062 - v6084)
  t127 = (v6096 + v6088)
  t128 = (v6084 + v4925)
  t129 = (v6072 - v6084)
  t130 = (v6184 | v4653)
  t131 = (v6193 - v6195)
  t132 = (v6186 | v4542)
  t133 = concat(0x7fff001fee, ((v6252 == 0) ? 0x1 : 0x0))
  t134 = concat(0x7fff001fee, (((v6252 == 0) ? 0x1 : 0x0) | 0x1))
  t135 = concat(0x0, (0x7d & (((v6252 == 0) ? 0x1 : 0x0) | 0x1)))
  t136 = zext<?>(v6299)
  t137 = (v6309 * v6302)
  t138 = (v6311 + v6195)
  t139 = (v6343 - v6336)
  t140 = (v6353 + v6345)
  t141 = (v6355 * v6302)
  t142 = (v6369 + v6363)
  t143 = (v6398 * v6429)
  t144 = (v6427 + v6437)
  t145 = -(v6441)
  t146 = (v6429 - v6463)
  t147 = (v6608 * v6405)
  t148 = (v6614 + v6610)
  t149 = (v6656 + v6648)
  t150 = (v6689 + v6681)
  t151 = (v6722 + v6714)
  t152 = (v6757 + v6749)
  t153 = (v6779 + v6771)
  t154 = (v6829 - v6827)
  t155 = (v6839 + v6827)
  t156 = (v6827 - v6847)
  t157 = (v6870 + v6862)
  t158 = (v6886 + v6880)
  t159 = (v6928 + v4184)
  t160 = zext<?>(v6944)
  t161 = zext<?>(v6954)
  t162 = zext<?>(v6957)
  t163 = (v6983 + v4865)
  t164 = zext<?>(v7126)
  t165 = zext<?>(v7129)
  t166 = zext<?>(v7142)
  t167 = zext<?>(v7153)
  t168 = zext<?>(v7168)
  t169 = zext<?>(v7189)
  t170 = zext<?>(v7200)
  t171 = (v6936 >> 0x20)
  t172 = (v6991 >> 0x20)
  t173 = zext<?>(v7328)
  t174 = zext<?>(v7341)
  t175 = zext<?>(v7352)
  t176 = zext<?>(v7372)
  t177 = zext<?>(v7400)
  t178 = zext<?>(v7436)
  t179 = (v7547 * v4320)
  t180 = (v7549 + v3500)
  t181 = (v7609 + v7601)
  t182 = (v7611 + v6022)
  t183 = extract<63:56>(v2048)
  t184 = extract<55:48>(v2048)
  t185 = extract<47:40>(v2048)
  t186 = extract<39:32>(v2048)
  t187 = extract<31:24>(v2048)
  t188 = extract<23:16>(v2048)
  t189 = extract<15:8>(v2048)
  t190 = extract<63:56>(v2050)
  t191 = extract<55:48>(v2050)
  t192 = extract<47:40>(v2050)
  t193 = extract<39:32>(v2050)
  t194 = extract<31:24>(v2050)
  t195 = extract<23:16>(v2050)
  t196 = extract<15:8>(v2050)
  t197 = extract<63:56>(v2054)
  t198 = extract<55:48>(v2054)
  t199 = extract<47:40>(v2054)
  t200 = extract<39:32>(v2054)
  t201 = extract<31:24>(v2054)
  t202 = extract<23:16>(v2054)
  t203 = extract<15:8>(v2054)
  t204 = extract<63:56>(v2058)
  t205 = extract<55:48>(v2058)
  t206 = extract<47:40>(v2058)
  t207 = extract<39:32>(v2058)
  t208 = extract<31:24>(v2058)
  t209 = extract<23:16>(v2058)
  t210 = extract<15:8>(v2058)
  t211 = extract<63:56>(v2056)
  t212 = extract<55:48>(v2056)
  t213 = extract<47:40>(v2056)
  t214 = extract<39:32>(v2056)
  t215 = extract<31:24>(v2056)
  t216 = extract<23:16>(v2056)
  t217 = extract<15:8>(v2056)
  t218 = extract<63:56>(v2051)
  t219 = extract<55:48>(v2051)
  t220 = extract<47:40>(v2051)
  t221 = extract<39:32>(v2051)
  t222 = extract<31:24>(v2051)
  t223 = extract<23:16>(v2051)
  t224 = extract<15:8>(v2051)
  t225 = extract<63:56>(v2053)
  t226 = extract<55:48>(v2053)
  t227 = extract<47:40>(v2053)
  t228 = extract<39:32>(v2053)
  t229 = extract<31:24>(v2053)
  t230 = extract<23:16>(v2053)
  t231 = extract<15:8>(v2053)
  t232 = extract<63:56>(v2055)
  t233 = extract<55:48>(v2055)
  t234 = extract<47:40>(v2055)
  t235 = extract<39:32>(v2055)
  t236 = extract<31:24>(v2055)
  t237 = extract<23:16>(v2055)
  t238 = extract<15:8>(v2055)
  t239 = extract<63:56>(v2057)
  t240 = extract<55:48>(v2057)
  t241 = extract<47:40>(v2057)
  t242 = extract<39:32>(v2057)
  t243 = extract<31:24>(v2057)
  t244 = extract<23:16>(v2057)
  t245 = extract<15:8>(v2057)
  t246 = extract<63:56>(v2403)
  t247 = extract<55:48>(v2403)
  t248 = extract<47:40>(v2403)
  t249 = extract<39:32>(v2403)
  t250 = extract<31:24>(v2403)
  t251 = extract<23:16>(v2403)
  t252 = extract<15:8>(v2403)
  t253 = extract<63:56>(v2059)
  t254 = extract<55:48>(v2059)
  t255 = extract<47:40>(v2059)
  t256 = extract<39:32>(v2059)
  t257 = extract<31:24>(v2059)
  t258 = extract<23:16>(v2059)
  t259 = extract<15:8>(v2059)
  t260 = extract<63:56>(v2049)
  t261 = extract<55:48>(v2049)
  t262 = extract<47:40>(v2049)
  t263 = extract<39:32>(v2049)
  t264 = extract<31:24>(v2049)
  t265 = extract<23:16>(v2049)
  t266 = extract<15:8>(v2049)
  t267 = extract<63:56>(v3610)
  t268 = extract<55:48>(v3610)
  t269 = extract<47:40>(v3610)
  t270 = extract<39:32>(v3610)
  t271 = extract<31:24>(v3610)
  t272 = extract<23:16>(v3610)
  t273 = extract<15:8>(v3610)
  t274 = extract<63:56>(v3637)
  t275 = extract<55:48>(v3637)
  t276 = extract<47:40>(v3637)
  t277 = extract<39:32>(v3637)
  t278 = extract<31:24>(v3637)
  t279 = extract<23:16>(v3637)
  t280 = extract<15:8>(v3637)
  t281 = extract<63:56>(v3665)
  t282 = extract<55:48>(v3665)
  t283 = extract<47:40>(v3665)
  t284 = extract<39:32>(v3665)
  t285 = extract<31:24>(v3665)
  t286 = extract<23:16>(v3665)
  t287 = extract<15:8>(v3665)
  t288 = extract<63:56>(v3678)
  t289 = extract<55:48>(v3678)
  t290 = extract<47:40>(v3678)
  t291 = extract<39:32>(v3678)
  t292 = extract<31:24>(v3678)
  t293 = extract<23:16>(v3678)
  t294 = extract<15:8>(v3678)
  t295 = extract<63:56>(v3691)
  t296 = extract<55:48>(v3691)
  t297 = extract<47:40>(v3691)
  t298 = extract<39:32>(v3691)
  t299 = extract<31:24>(v3691)
  t300 = extract<23:16>(v3691)
  t301 = extract<15:8>(v3691)
  t302 = extract<63:56>(v3704)
  t303 = extract<55:48>(v3704)
  t304 = extract<47:40>(v3704)
  t305 = extract<39:32>(v3704)
  t306 = extract<31:24>(v3704)
  t307 = extract<23:16>(v3704)
  t308 = extract<15:8>(v3704)
  t309 = extract<63:56>(v3717)
  t310 = extract<55:48>(v3717)
  t311 = extract<47:40>(v3717)
  t312 = extract<39:32>(v3717)
  t313 = extract<31:24>(v3717)
  t314 = extract<23:16>(v3717)
  t315 = extract<15:8>(v3717)
  t316 = extract<63:56>(v3730)
  t317 = extract<55:48>(v3730)
  t318 = extract<47:40>(v3730)
  t319 = extract<39:32>(v3730)
  t320 = extract<31:24>(v3730)
  t321 = extract<23:16>(v3730)
  t322 = extract<15:8>(v3730)
  t323 = extract<31:0>(v3890)
  t324 = extract<31:0>(v3959)
  t325 = extract<31:0>(v4008)
  t326 = extract<31:0>(v4082)
  t327 = extract<63:56>(v4184)
  t328 = extract<55:48>(v4184)
  t329 = extract<47:40>(v4184)
  t330 = extract<39:32>(v4184)
  t331 = extract<31:24>(v4184)
  t332 = extract<23:16>(v4184)
  t333 = extract<15:8>(v4184)
  t334 = extract<31:0>(v4243)
  t335 = (v4298 - v4305)
  t336 = (extract<31:0>(v4317) & extract<31:0>(v4226))
  t337 = extract<63:56>(v4320)
  t338 = extract<55:48>(v4320)
  t339 = extract<47:40>(v4320)
  t340 = extract<39:32>(v4320)
  t341 = extract<31:24>(v4319)
  t342 = extract<23:16>(v4319)
  t343 = extract<15:8>(v4319)
  t344 = extract<31:0>(v4359)
  t345 = extract<31:0>(v4428)
  t346 = extract<63:56>(v4542)
  t347 = extract<55:48>(v4542)
  t348 = extract<47:40>(v4542)
  t349 = extract<39:32>(v4542)
  t350 = extract<31:24>(v4542)
  t351 = extract<23:16>(v4542)
  t352 = extract<15:8>(v4542)
  t353 = extract<31:0>(v4560)
  t354 = ((v4547 == 1) ? 0x1 : 0x0)
  t355 = extract<31:0>(v4589)
  t356 = extract<63:56>(v4653)
  t357 = extract<55:48>(v4653)
  t358 = extract<47:40>(v4653)
  t359 = extract<39:32>(v4653)
  t360 = extract<31:24>(v4653)
  t361 = extract<23:16>(v4653)
  t362 = extract<15:8>(v4653)
  t363 = extract<31:0>(v4671)
  t364 = ((v4658 == 1) ? 0x1 : 0x0)
  t365 = extract<31:0>(v4700)
  t366 = extract<63:56>(v4748)
  t367 = extract<55:48>(v4748)
  t368 = extract<47:40>(v4748)
  t369 = extract<39:32>(v4748)
  t370 = extract<31:24>(v4748)
  t371 = extract<23:16>(v4748)
  t372 = extract<15:8>(v4748)
  t373 = ((v4753 == 1) ? 0x1 : 0x0)
  t374 = extract<31:0>(v4768)
  t375 = (v4673 & extract<31:0>(v4768))
  t376 = extract<31:0>(v4824)
  t377 = extract<63:56>(v4865)
  t378 = extract<55:48>(v4865)
  t379 = extract<47:40>(v4865)
  t380 = extract<39:32>(v4865)
  t381 = extract<31:24>(v4865)
  t382 = extract<23:16>(v4865)
  t383 = extract<15:8>(v4865)
  t384 = extract<63:56>(v6022)
  t385 = extract<55:48>(v6022)
  t386 = extract<47:40>(v6022)
  t387 = extract<39:32>(v6022)
  t388 = extract<31:24>(v6022)
  t389 = extract<23:16>(v6022)
  t390 = extract<15:8>(v6022)
  t391 = extract<63:56>(v6256)
  t392 = extract<55:48>(v6256)
  t393 = extract<47:40>(v6256)
  t394 = extract<39:32>(v6256)
  t395 = extract<31:24>(v6256)
  t396 = extract<23:16>(v6256)
  t397 = extract<15:8>(v6256)
  t398 = extract<63:56>(v6176)
  t399 = extract<55:48>(v6176)
  t400 = extract<47:40>(v6176)
  t401 = extract<39:32>(v6176)
  t402 = extract<31:24>(v6176)
  t403 = extract<23:16>(v6176)
  t404 = extract<15:8>(v6176)
  t405 = (0x7d & (((v6252 == 0) ? 0x1 : 0x0) | 0x1))
  t406 = zext<?>(v6298)
  t407 = extract<63:56>(v6315)
  t408 = extract<55:48>(v6315)
  t409 = extract<47:40>(v6315)
  t410 = extract<39:32>(v6315)
  t411 = extract<31:24>(v6315)
  t412 = extract<23:16>(v6315)
  t413 = extract<15:8>(v6315)
  t414 = extract<63:56>(v6377)
  t415 = extract<55:48>(v6377)
  t416 = extract<47:40>(v6377)
  t417 = extract<39:32>(v6377)
  t418 = extract<31:24>(v6377)
  t419 = extract<23:16>(v6377)
  t420 = extract<15:8>(v6377)
  t421 = extract<63:56>(v6571)
  t422 = extract<55:48>(v6571)
  t423 = extract<47:40>(v6571)
  t424 = extract<39:32>(v6571)
  t425 = extract<31:24>(v6571)
  t426 = extract<23:16>(v6571)
  t427 = extract<15:8>(v6571)
  t428 = extract<63:56>(v6894)
  t429 = extract<55:48>(v6894)
  t430 = extract<47:40>(v6894)
  t431 = extract<39:32>(v6894)
  t432 = extract<31:24>(v6894)
  t433 = extract<23:16>(v6894)
  t434 = extract<15:8>(v6894)
  t435 = extract<63:56>(v6854)
  t436 = extract<55:48>(v6854)
  t437 = extract<47:40>(v6854)
  t438 = extract<39:32>(v6854)
  t439 = extract<31:24>(v6854)
  t440 = extract<23:16>(v6854)
  t441 = extract<15:8>(v6854)
  t442 = (v6954 & extract<31:0>(v4560))
  t443 = extract<31:0>(v6991)
  t444 = (v7126 - extract<31:0>(v6936))
  t445 = extract<31:0>(v6936)
  t446 = (0x72b55087 - v7142)
  t447 = (0xc4ee0940 - v7142)
  t448 = (0x318332b5 - v7142)
  t449 = (0x6027a144 - v7142)
  t450 = extract<31:24>(v6936)
  t451 = extract<23:16>(v6936)
  t452 = extract<15:8>(v6936)
  t453 = (extract<31:0>(v7321) - extract<31:0>(v7314))
  t454 = extract<31:0>(v7314)
  t455 = (0x921c9937 - v7341)
  t456 = (0x7886aab7 - v7341)
  t457 = (0x53fb6b19 - v7341)
  t458 = (0x5620ef15 - v7341)
  t459 = extract<31:24>(v7314)
  t460 = extract<23:16>(v7314)
  t461 = extract<15:8>(v7314)
  t462 = extract<7:0>(v7314)
  t463 = extract<7:0>(v7685)
  t464 = (0x2 * extract<7:0>(v7685))
  t465 = (0x3 * extract<7:0>(v7685))
  t466 = (0x4 * extract<7:0>(v7685))
  t467 = (0x5 * extract<7:0>(v7685))
  t468 = (0x6 * extract<7:0>(v7685))
  t469 = (0x7 * extract<7:0>(v7685))
  t470 = (0x8 * extract<7:0>(v7685))
  t471 = (0x9 * extract<7:0>(v7685))
  t472 = (0xa * extract<7:0>(v7685))
  t473 = (0xb * extract<7:0>(v7685))
  t474 = (0xc * extract<7:0>(v7685))
  t475 = (0xd * extract<7:0>(v7685))
  t476 = (0xe * extract<7:0>(v7685))
  t477 = (0xf * extract<7:0>(v7685))
  t478 = (0x10 * extract<7:0>(v7685))
  t479 = (0x11 * extract<7:0>(v7685))
  t480 = (0x12 * extract<7:0>(v7685))
  t481 = (0x13 * extract<7:0>(v7685))
  t482 = (0x14 * extract<7:0>(v7685))
  t483 = (0x15 * extract<7:0>(v7685))
  t484 = (0x16 * extract<7:0>(v7685))
  t485 = (0x17 * extract<7:0>(v7685))
  t486 = (0x18 * extract<7:0>(v7685))
  t487 = (0x19 * extract<7:0>(v7685))
  t488 = (0x1a * extract<7:0>(v7685))
  t489 = (0x1b * extract<7:0>(v7685))
  t490 = (0x1c * extract<7:0>(v7685))
  t491 = (0x1d * extract<7:0>(v7685))
  t492 = (0x1e * extract<7:0>(v7685))
  t493 = (0x1f * extract<7:0>(v7685))
  t494 = (0x20 * extract<7:0>(v7685))
  t495 = (0x21 * extract<7:0>(v7685))
  t496 = (0x22 * extract<7:0>(v7685))
  t497 = (0x23 * extract<7:0>(v7685))
  t498 = (0x24 * extract<7:0>(v7685))
  t499 = (0x25 * extract<7:0>(v7685))
  t500 = (0x26 * extract<7:0>(v7685))
  t501 = (0x27 * extract<7:0>(v7685))
  t502 = (0x28 * extract<7:0>(v7685))
  t503 = (0x29 * extract<7:0>(v7685))
  t504 = (0x2a * extract<7:0>(v7685))
  t505 = (0x2b * extract<7:0>(v7685))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14019eec0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407959e7: mov rbp, rsp
    rbp = v2770;

    // 0x1407959f5: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1407959fd: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140795a05: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x140795a7a: mov r8, rsi
    r8 = v2921;

    // 0x140795a8e: sub rsi, rdx
    rsi = v2938;

    // 0x140795aa8: add rdi, rdx
    rdi = v2976;

    // 0x140795aab: add rdi, rax
    rdi = v2984;

    // 0x140795ab3: mov r13, r9
    r13 = v2805;

    // 0x140795ac7: mov rax, r9
    rax = v2805;

    // 0x140795aca: mov r12, r9
    r12 = v2805;

    // 0x140795ad8: mov r11, r10
    r11 = v3015;

    // 0x140795adf: add r11, r8
    r11 = v3011;

    // 0x140795ae9: mov rsi, r9
    rsi = v3065;

    // 0x140795af0: add rsi, r11
    rsi = v3057;

    // 0x140795b48: mov r13, r12
    r13 = v3021;

    // 0x140795b63: mov rax, rdx
    rax = v3095;

    // 0x140795bdb: mov r10, qword ptr [rbp - 0x60]
    r10 = v2673;

    // 0x140795bdf: mov rdx, qword ptr [r10]
    rdx = v2710;

    // 0x140795bec: mov rdx, qword ptr [r10 + 0xc0]
    rdx = v2390;

    // 0x140795c29: mov r9, qword ptr [rbp - 0x40]
    r9 = v2807;

    // 0x140795c43: mov rax, qword ptr [r10 + 8]
    rax = v2048;

    // 0x140795c53: add rcx, rsi
    rcx = v3555;

    // 0x140795c56: mov rsi, r10
    rsi = v3477;

    // 0x140795c59: mov rax, qword ptr [r10 + 0x30]
    rax = v2050;

    // 0x140795c6c: mov r10, qword ptr [r10 + 0x50]
    r10 = v2054;

    // 0x140795c70: mov rax, qword ptr [rsi + 0x88]
    rax = v2058;

    // 0x140795c7b: mov rax, qword ptr [rsi + 0xe8]
    rax = v2051;

    // 0x140795c89: mov rdx, qword ptr [rsi + 0x120]
    rdx = v2057;

    // 0x140795c97: mov rax, qword ptr [rsi + 0x150]
    rax = v2403;

    // 0x140795ca5: mov rax, qword ptr [rsi + 0x158]
    rax = v2059;

    // 0x140795cb3: mov rax, qword ptr [rsi + 0x170]
    rax = v2049;

    // 0x140795cfc: mov rax, rdx
    rax = v3691;

    // 0x140795d06: sub rax, rcx
    rax = t1;

    // 0x140795d16: add rcx, rax
    rcx = t2;

    // 0x140795d23: add r11, rcx
    r11 = t3;

    // 0x140795d33: mov rdi, r9
    rdi = v3575;

    // 0x140795d36: add rcx, rax
    rcx = t4;

    // 0x140795d43: add rbx, rcx
    rbx = t5;

    // 0x140795d50: mov rsi, r10
    rsi = v3663;

    // 0x140795d53: xor rsi, r9
    rsi = t6;

    // 0x140795d56: imul rsi, r9
    rsi = t7;

    // 0x140795d5a: mov rdx, rsi
    rdx = v3884;

    // 0x140795d5d: shr rdx, 0x3c
    rdx = t8;

    // 0x140795d67: mov r8, rsi
    r8 = v3884;

    // 0x140795d6c: shr r8, cl
    r8 = t9;

    // 0x140795d6f: mov ecx, edx
    rcx = t10;

    // 0x140795d71: shr r8, cl
    r8 = t11;

    // 0x140795d74: xor r8, rsi
    r8 = t12;

    // 0x140795d81: mov r14, r10
    r14 = v3663;

    // 0x140795d84: xor r14, rdi
    r14 = t13;

    // 0x140795d87: imul r14, rdi
    r14 = t14;

    // 0x140795d8b: mov rdx, r14
    rdx = v3953;

    // 0x140795d8e: shr rdx, 0x3c
    rdx = t15;

    // 0x140795d92: mov rsi, r14
    rsi = v3953;

    // 0x140795d97: shr rsi, cl
    rsi = t16;

    // 0x140795d9a: mov ecx, edx
    rcx = t17;

    // 0x140795d9c: shr rsi, cl
    rsi = t18;

    // 0x140795d9f: imul r8, r9
    r8 = t19;

    // 0x140795dad: mov r13, r10
    r13 = v3663;

    // 0x140795db0: xor r13, r15
    r13 = t20;

    // 0x140795db3: imul r13, r15
    r13 = t21;

    // 0x140795db7: mov rdx, r13
    rdx = v4002;

    // 0x140795dba: shr rdx, 0x3c
    rdx = t22;

    // 0x140795dbe: mov r9, r13
    r9 = v4002;

    // 0x140795dc3: shr r9, cl
    r9 = t23;

    // 0x140795dc6: mov ecx, edx
    rcx = t24;

    // 0x140795dc8: shr r9, cl
    r9 = t25;

    // 0x140795dcb: xor rsi, r14
    rsi = t26;

    // 0x140795dce: imul rsi, rdi
    rsi = t27;

    // 0x140795dd2: xor r9, r13
    r9 = t28;

    // 0x140795dd5: imul r9, r15
    r9 = t29;

    // 0x140795dd9: xor r9, rsi
    r9 = t30;

    // 0x140795de6: mov r14, r10
    r14 = v3663;

    // 0x140795de9: xor r14, rdi
    r14 = t31;

    // 0x140795dec: imul r14, rdi
    r14 = t32;

    // 0x140795df0: mov rdx, r14
    rdx = v4076;

    // 0x140795df3: shr rdx, 0x3c
    rdx = t33;

    // 0x140795df7: mov r15, r14
    r15 = v4076;

    // 0x140795dfc: shr r15, cl
    r15 = t34;

    // 0x140795dff: mov ecx, edx
    rcx = t35;

    // 0x140795e01: shr r15, cl
    r15 = t36;

    // 0x140795e0e: xor rcx, r9
    rcx = t37;

    // 0x140795e11: xor r15, r14
    r15 = t38;

    // 0x140795e14: imul r15, rdi
    r15 = t39;

    // 0x140795e18: xor r15, rsi
    r15 = t40;

    // 0x140795e25: xor rdx, r15
    rdx = t41;

    // 0x140795e33: mov r9, qword ptr [rbp - 0x40]
    r9 = v2807;

    // 0x140795e4c: xor r8, rsi
    r8 = t42;

    // 0x140795e60: add r12, r8
    r12 = t43;

    // 0x140795e65: or rdx, rcx
    rdx = t44;

    // 0x140795e68: sete dil
    rdi = t45;

    // 0x140795e76: xor r10, r15
    r10 = t46;

    // 0x140795e79: imul r10, r15
    r10 = t47;

    // 0x140795e7d: mov rdx, r10
    rdx = v4237;

    // 0x140795e80: shr rdx, 0x3c
    rdx = t48;

    // 0x140795e84: mov r13, r10
    r13 = v4237;

    // 0x140795e89: shr r13, cl
    r13 = t49;

    // 0x140795e8c: mov ecx, edx
    rcx = t50;

    // 0x140795e8e: shr r13, cl
    r13 = t51;

    // 0x140795ea0: xor r13, r10
    r13 = t52;

    // 0x140795ea3: imul r13, r15
    r13 = t53;

    // 0x140795ea7: xor r13, rsi
    r13 = t54;

    // 0x140795ebc: sete al
    rax = t55;

    // 0x140795ebf: and eax, edi
    rax = t56;

    // 0x140795ec1: mov r8, rax
    r8 = v4320;

    // 0x140795ed5: mov r15, qword ptr [rbp - 0x18]
    r15 = v3665;

    // 0x140795ed9: mov rdi, r15
    rdi = v4342;

    // 0x140795edc: xor rdi, r10
    rdi = t57;

    // 0x140795edf: imul rdi, r10
    rdi = t58;

    // 0x140795ee3: mov rdx, rdi
    rdx = v4353;

    // 0x140795ee6: shr rdx, 0x3c
    rdx = t59;

    // 0x140795ef1: mov rsi, rdi
    rsi = v4353;

    // 0x140795ef6: shr rsi, cl
    rsi = t60;

    // 0x140795ef9: mov ecx, edx
    rcx = t61;

    // 0x140795efb: shr rsi, cl
    rsi = t62;

    // 0x140795efe: xor rsi, rdi
    rsi = t63;

    // 0x140795f0b: mov rbx, r15
    rbx = v4342;

    // 0x140795f0e: xor rbx, r11
    rbx = t64;

    // 0x140795f11: imul rbx, r11
    rbx = t65;

    // 0x140795f15: mov rdx, rbx
    rdx = v4422;

    // 0x140795f18: shr rdx, 0x3c
    rdx = t66;

    // 0x140795f1c: mov rdi, rbx
    rdi = v4422;

    // 0x140795f21: shr rdi, cl
    rdi = t67;

    // 0x140795f24: mov ecx, edx
    rcx = t68;

    // 0x140795f26: shr rdi, cl
    rdi = t69;

    // 0x140795f29: imul rsi, r10
    rsi = t70;

    // 0x140795f2d: xor rdi, rbx
    rdi = t71;

    // 0x140795f30: imul rdi, r11
    rdi = t72;

    // 0x140795f34: imul r12, r8
    r12 = t73;

    // 0x140795f44: mov r13, r9
    r13 = v4161;

    // 0x140795f47: mov r14, qword ptr [rbp - 0x68]
    r14 = v2849;

    // 0x140795f5c: sub r10, r12
    r10 = t74;

    // 0x140795f63: xor rsi, rdi
    rsi = t75;

    // 0x140795f72: xor rdx, rsi
    rdx = t76;

    // 0x140795f7c: sete cl
    rcx = t77;

    // 0x140795f7f: mov r8d, ecx
    r8 = t78;

    // 0x140795f8f: mov r11, r15
    r11 = v4342;

    // 0x140795f92: xor r11, rsi
    r11 = t79;

    // 0x140795f95: imul r11, rsi
    r11 = t80;

    // 0x140795f99: mov rdx, r11
    rdx = v4583;

    // 0x140795f9c: shr rdx, 0x3c
    rdx = t81;

    // 0x140795fa0: mov rbx, r11
    rbx = v4583;

    // 0x140795fa5: shr rbx, cl
    rbx = t82;

    // 0x140795fa8: mov ecx, edx
    rcx = t83;

    // 0x140795faa: shr rbx, cl
    rbx = t84;

    // 0x140795fad: xor rbx, r11
    rbx = t85;

    // 0x140795fb0: imul rbx, rsi
    rbx = t86;

    // 0x140795fb4: mov esi, r8d
    rsi = t78;

    // 0x140795fba: xor rbx, rdi
    rbx = t87;

    // 0x140795fc9: xor rdx, rbx
    rdx = t88;

    // 0x140795fd3: sete cl
    rcx = t89;

    // 0x140795fd6: mov r8d, ecx
    r8 = t90;

    // 0x140795fe6: mov rbx, r15
    rbx = v4342;

    // 0x140795fe9: xor rbx, r11
    rbx = t91;

    // 0x140795fec: imul rbx, r11
    rbx = t92;

    // 0x140795ff0: mov rdx, rbx
    rdx = v4694;

    // 0x140795ff3: shr rdx, 0x3c
    rdx = t93;

    // 0x140795ff7: mov r14, rbx
    r14 = v4694;

    // 0x140795ffc: shr r14, cl
    r14 = t94;

    // 0x140795fff: mov ecx, edx
    rcx = t95;

    // 0x140796001: shr r14, cl
    r14 = t96;

    // 0x140796004: xor r14, rbx
    r14 = t97;

    // 0x140796007: imul r14, r11
    r14 = t98;

    // 0x14079600b: xor r14, rdi
    r14 = t99;

    // 0x140796018: xor rcx, r14
    rcx = t100;

    // 0x140796027: sete cl
    rcx = t101;

    // 0x14079602d: mov edx, r8d
    rdx = t90;

    // 0x140796030: and edx, ecx
    rdx = t102;

    // 0x140796034: mov r11, rdx
    r11 = v4787;

    // 0x140796045: mov rcx, r15
    rcx = v4342;

    // 0x140796048: xor rcx, rsi
    rcx = t103;

    // 0x14079604b: imul rcx, rsi
    rcx = t104;

    // 0x14079604f: mov rdx, rcx
    rdx = v4818;

    // 0x140796052: shr rdx, 0x3c
    rdx = t105;

    // 0x140796056: mov r8, rcx
    r8 = v4818;

    // 0x140796059: mov rbx, rcx
    rbx = v4818;

    // 0x14079605e: shr r8, cl
    r8 = t106;

    // 0x140796061: mov ecx, edx
    rcx = t107;

    // 0x140796063: shr r8, cl
    r8 = t108;

    // 0x140796066: xor r8, rbx
    r8 = t109;

    // 0x140796069: imul r8, rsi
    r8 = t110;

    // 0x14079606d: xor r8, rdi
    r8 = t111;

    // 0x140796077: add r10, r12
    r10 = v4471;

    // 0x14079607a: mov rax, r8
    rax = v4865;

    // 0x14079607d: sub rax, r10
    rax = t112;

    // 0x14079608a: add r15, rax
    r15 = t113;

    // 0x140796091: add r15, r10
    r15 = v4883;

    // 0x14079609e: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3650;

    // 0x1407960a5: mov r8, r12
    r8 = v4925;

    // 0x1407960af: mov rdx, r8
    rdx = v4936;

    // 0x1407960bd: mov rdi, r8
    rdi = v4936;

    // 0x1407960db: mov r9, r12
    r9 = v4925;

    // 0x1407960e5: mov rdx, r9
    rdx = v5008;

    // 0x1407960ec: mov r8, r9
    r8 = v5008;

    // 0x140796100: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2921;

    // 0x140796116: sub rdx, r15
    rdx = t114;

    // 0x140796127: mov r11, rdx
    r11 = v5086;

    // 0x14079614e: mov r9, r12
    r9 = v4925;

    // 0x140796158: mov rdx, r9
    rdx = v5138;

    // 0x14079615f: mov r10, r9
    r10 = v5138;

    // 0x140796169: shr r10, cl
    r10 = v5155;

    // 0x140796199: mov r9, r12
    r9 = v4925;

    // 0x1407961a3: mov rdx, r9
    rdx = v5235;

    // 0x1407961aa: mov r10, r9
    r10 = v5235;

    // 0x1407961dd: mov rdi, rdx
    rdi = v5309;

    // 0x1407961ea: mov r10, r12
    r10 = v4925;

    // 0x1407961f4: mov rdx, r10
    rdx = v5329;

    // 0x1407961fb: mov rsi, r10
    rsi = v5329;

    // 0x140796222: mov rax, rsi
    rax = v5391;

    // 0x140796225: sub rax, r15
    rax = t115;

    // 0x140796228: mov rsi, r11
    rsi = v5090;

    // 0x14079622f: sub rax, r11
    rax = v5411;

    // 0x14079623c: add r11, rax
    r11 = t116;

    // 0x140796249: mov r10, r12
    r10 = v4925;

    // 0x140796253: mov rdx, r10
    rdx = v5461;

    // 0x140796261: mov r9, r10
    r9 = v5461;

    // 0x14079627f: mov rbx, r12
    rbx = v4925;

    // 0x140796289: mov rdx, rbx
    rdx = v5533;

    // 0x140796290: mov r10, rbx
    r10 = v5533;

    // 0x1407962a8: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3803;

    // 0x1407962b8: add r14, r15
    r14 = v4915;

    // 0x1407962c5: sub r13, r14
    r13 = t117;

    // 0x1407962f8: mov rdx, r12
    rdx = v4925;

    // 0x140796302: mov r9, rdx
    r9 = v5675;

    // 0x140796309: mov rbx, rdx
    rbx = v5675;

    // 0x140796349: mov rdx, r12
    rdx = v4925;

    // 0x140796353: mov rsi, rdx
    rsi = v5774;

    // 0x14079635a: mov rbx, rdx
    rbx = v5774;

    // 0x140796364: shr rbx, cl
    rbx = v5791;

    // 0x140796391: mov r9, rdx
    r9 = v5855;

    // 0x14079639e: mov rdi, r12
    rdi = v4925;

    // 0x1407963a8: mov rdx, rdi
    rdx = v5875;

    // 0x1407963af: mov r8, rdi
    r8 = v5875;

    // 0x1407963cd: mov rax, r8
    rax = v5919;

    // 0x1407963d0: sub rax, r15
    rax = t118;

    // 0x1407963d3: sub rax, qword ptr [rbp - 0x28]
    rax = v5939;

    // 0x1407963d7: sub rax, r11
    rax = v5947;

    // 0x1407963da: sub rax, r13
    rax = v5955;

    // 0x1407963e7: add rcx, rax
    rcx = t119;

    // 0x1407963ea: add r14, qword ptr [rbp - 0xa8]
    r14 = t120;

    // 0x1407963f1: add r14, r13
    r14 = v5981;

    // 0x1407963fe: add rax, r14
    rax = t121;

    // 0x14079640c: add rax, rcx
    rax = v5999;

    // 0x140796413: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3691;

    // 0x14079641a: sub rdi, r12
    rdi = t122;

    // 0x140796427: mov r11, qword ptr [rbp - 0x40]
    r11 = v2807;

    // 0x14079642e: add rdi, rax
    rdi = t123;

    // 0x140796431: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3610;

    // 0x140796438: sub rdx, r12
    rdx = t124;

    // 0x14079643b: mov r14, qword ptr [rbp - 0x90]
    r14 = v4320;

    // 0x140796442: mov rax, r14
    rax = v6080;

    // 0x140796445: imul rax, rdx
    rax = t125;

    // 0x140796449: sub rdi, rax
    rdi = t126;

    // 0x140796456: add rcx, rdi
    rcx = t127;

    // 0x140796459: lea rsi, [rax + r12]
    rsi = t128;

    // 0x14079645d: sub rdx, rax
    rdx = t129;

    // 0x140796460: mov r10, qword ptr [rbp - 0x38]
    r10 = v4787;

    // 0x140796464: or r10, qword ptr [rbp - 0x30]
    r10 = v4494;

    // 0x14079646c: add rsi, rcx
    rsi = v6106;

    // 0x14079646f: sub rdx, rcx
    rdx = v6108;

    // 0x140796472: mov r12, qword ptr [rbp - 0x20]
    r12 = v5612;

    // 0x140796476: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5073;

    // 0x14079647d: or r12, rbx
    r12 = v6147;

    // 0x140796480: mov rax, r9
    rax = v5862;

    // 0x140796483: or rax, r12
    rax = v6149;

    // 0x140796486: or rax, qword ptr [rbp - 0x88]
    rax = v5362;

    // 0x140796491: add rdx, rsi
    rdx = v6129;

    // 0x140796494: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4748;

    // 0x14079649b: or rdi, qword ptr [rbp - 0xd8]
    rdi = t130;

    // 0x1407964a2: mov r13, qword ptr [rbp - 0x48]
    r13 = v3637;

    // 0x1407964a6: mov r9, qword ptr [rbp - 0x108]
    r9 = v3704;

    // 0x1407964ad: sub r13, r9
    r13 = t131;

    // 0x1407964ce: or rdi, qword ptr [rbp - 0xe8]
    rdi = t132;

    // 0x1407964d5: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2673;

    // 0x1407964d9: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6022;

    // 0x1407964e4: mov rcx, rdi
    rcx = v6254;

    // 0x1407964e7: setne dil
    rdi = t133;

    // 0x1407964eb: or dil, r8b
    rdi = t134;

    // 0x1407964ee: and sil, dil
    rsi = t135;

    // 0x1407964f1: movzx esi, sil
    rsi = t136;

    // 0x1407964f5: or rsi, rax
    rsi = v6300;

    // 0x1407964f8: mov rax, r13
    rax = v6197;

    // 0x1407964fb: imul rax, rsi
    rax = t137;

    // 0x1407964ff: add rax, r9
    rax = t138;

    // 0x140796513: mov r8, qword ptr [rbp - 0x110]
    r8 = v3678;

    // 0x14079651a: sub r8, rax
    r8 = t139;

    // 0x140796527: add rdi, r8
    rdi = t140;

    // 0x14079652a: imul rdi, rsi
    rdi = t141;

    // 0x14079653b: add rsi, rdi
    rsi = t142;

    // 0x140796545: mov r11, rcx
    r11 = v6280;

    // 0x140796548: or r10, r14
    r10 = v6080;

    // 0x14079654b: mov rdx, r14
    rdx = v6080;

    // 0x140796558: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2805;

    // 0x14079657c: mov r8, qword ptr [rbp - 0x120]
    r8 = v3555;

    // 0x140796586: imul r10, rdi
    r10 = t143;

    // 0x14079658a: add r8, r10
    r8 = t144;

    // 0x14079658d: sub rax, r8
    rax = t145;

    // 0x140796594: mov r9, rbx
    r9 = v6147;

    // 0x140796597: add r10, rax
    r10 = v6437;

    // 0x14079659a: sub rdi, r10
    rdi = t146;

    // 0x14079659d: sub rsi, r8
    rsi = t145;

    // 0x1407965a0: sub r14, r8
    r14 = t145;

    // 0x1407965a3: lea r10, [r8 + rax]
    r10 = v6441;

    // 0x1407965a7: sub rsi, rax
    rsi = v6479;

    // 0x1407965aa: sub r14, rax
    r14 = v6487;

    // 0x1407965ad: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5362;

    // 0x1407965b8: add r10, rdi
    r10 = v6495;

    // 0x1407965bb: sub rsi, rdi
    rsi = v6497;

    // 0x1407965be: sub r14, rdi
    r14 = v6505;

    // 0x1407965c1: mov r8, qword ptr [rbp - 0x20]
    r8 = v5612;

    // 0x1407965c9: add r10, rsi
    r10 = v6519;

    // 0x1407965cc: sub r14, rsi
    r14 = v6535;

    // 0x1407965cf: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5862;

    // 0x1407965da: add r14, r10
    r14 = v6549;

    // 0x1407965e4: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3773;

    // 0x1407965eb: or rsi, r15
    rsi = v6590;

    // 0x1407965ee: mov r10, qword ptr [rbp - 0x48]
    r10 = v6229;

    // 0x1407965f2: or r10, r12
    r10 = v6599;

    // 0x1407965ff: imul rax, rdx
    rax = t147;

    // 0x14079660d: add rdi, rax
    rdi = t148;

    // 0x140796619: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4787;

    // 0x14079661d: or r10, rdx
    r10 = v6601;

    // 0x140796620: sub rax, rdi
    rax = v6610;

    // 0x14079662d: add rdi, rax
    rdi = t149;

    // 0x140796638: sub rax, rdi
    rax = v6648;

    // 0x140796645: add rdx, rax
    rdx = t150;

    // 0x140796650: sub rax, rdx
    rax = v6681;

    // 0x14079665d: add rdx, rax
    rdx = t151;

    // 0x140796660: mov rdi, rcx
    rdi = v6513;

    // 0x14079666b: sub rax, rdx
    rax = v6714;

    // 0x140796678: add r13, rax
    r13 = t152;

    // 0x14079667f: sub rax, r13
    rax = v6749;

    // 0x14079668c: add rcx, rax
    rcx = t153;

    // 0x14079668f: mov rdx, rsi
    rdx = v6592;

    // 0x140796692: or rdx, rbx
    rdx = v6789;

    // 0x14079669d: or rbx, rdi
    rbx = v6732;

    // 0x1407966a0: or rbx, r10
    rbx = v6641;

    // 0x1407966a3: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3717;

    // 0x1407966aa: mov rax, qword ptr [rbp - 0x138]
    rax = v3730;

    // 0x1407966b1: sub rax, rcx
    rax = t154;

    // 0x1407966b4: imul rbx, rax
    rbx = v6831;

    // 0x1407966c2: mov r14, qword ptr [rbp - 0x40]
    r14 = v2807;

    // 0x1407966c9: add rbx, rcx
    rbx = t155;

    // 0x1407966cc: sub rcx, rax
    rcx = t156;

    // 0x1407966d9: add rsi, rcx
    rsi = t157;

    // 0x1407966dc: imul rdx, rsi
    rdx = v6872;

    // 0x1407966ed: add rcx, rdx
    rcx = t158;

    // 0x140796708: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3479;

    // 0x140796712: add rbx, qword ptr [rbp - 0x130]
    rbx = t159;

    // 0x140796719: mov ecx, dword ptr [rbp - 0x7c]
    rcx = t160;

    // 0x14079671f: mov eax, dword ptr [rbp - 0xc]
    rax = t161;

    // 0x140796722: and eax, dword ptr [rbp - 0x80]
    rax = t162;

    // 0x140796739: add r8, qword ptr [rbp - 0x118]
    r8 = t163;

    // 0x140796747: mov rax, qword ptr [rbp - 0xa0]
    rax = v2921;

    // 0x140796775: mov rax, qword ptr [rbp - 0x98]
    rax = v3803;

    // 0x1407967a3: mov r12d, r8d
    r12 = t164;

    // 0x1407967a6: sub r12d, ebx
    r12 = t165;

    // 0x1407967ad: add r12d, ebx
    r12 = t166;

    // 0x1407967b5: sub esi, r12d
    rsi = t167;

    // 0x1407967bf: sub edx, r12d
    rdx = t168;

    // 0x1407967d2: sub ecx, r12d
    rcx = t169;

    // 0x1407967d7: sub eax, r12d
    rax = t170;

    // 0x1407967da: add r12d, esi
    r12 = t166;

    // 0x1407967dd: sub edx, esi
    rdx = t168;

    // 0x1407967df: sub ecx, esi
    rcx = t169;

    // 0x1407967e1: sub eax, esi
    rax = t170;

    // 0x1407967e9: add r12d, edx
    r12 = t166;

    // 0x1407967ec: sub ecx, edx
    rcx = t169;

    // 0x1407967ee: sub eax, edx
    rax = t170;

    // 0x1407967f4: add r12d, ecx
    r12 = t166;

    // 0x1407967f7: sub eax, ecx
    rax = t170;

    // 0x1407967ff: add eax, r12d
    rax = t166;

    // 0x140796802: mov r12, qword ptr [rbp - 0x60]
    r12 = v2673;

    // 0x14079680e: shr rbx, 0x20
    rbx = t171;

    // 0x140796812: shr r8, 0x20
    r8 = t172;

    // 0x140796816: sub r8d, ebx
    r8 = t173;

    // 0x14079681e: add r8d, ebx
    r8 = t174;

    // 0x140796826: sub eax, r8d
    rax = t175;

    // 0x140796831: sub r10d, r8d
    r10 = t176;

    // 0x140796834: sub r10d, eax
    r10 = t176;

    // 0x14079683f: sub r9d, r8d
    r9 = t177;

    // 0x140796842: sub r9d, eax
    r9 = t177;

    // 0x140796845: sub r9d, r10d
    r9 = t177;

    // 0x140796850: sub edi, r8d
    rdi = t178;

    // 0x140796853: lea ecx, [r8 + rax]
    rcx = t174;

    // 0x140796857: sub edi, eax
    rdi = t178;

    // 0x140796859: add ecx, r10d
    rcx = t174;

    // 0x14079685c: sub edi, r10d
    rdi = t178;

    // 0x14079685f: add ecx, r9d
    rcx = t174;

    // 0x140796862: sub edi, r9d
    rdi = t178;

    // 0x140796868: add edi, ecx
    rdi = t174;

    // 0x1407968af: imul rax, qword ptr [rbp - 0x90]
    rax = t179;

    // 0x1407968b7: add rax, qword ptr [rbp - 0x148]
    rax = t180;

    // 0x1407968be: add rax, qword ptr [rbp - 0x30]
    rax = v7553;

    // 0x1407968c2: add rax, qword ptr [rbp - 0x38]
    rax = v7561;

    // 0x1407968c6: add rax, qword ptr [rbp - 0x58]
    rax = v7569;

    // 0x1407968ca: add rax, qword ptr [rbp - 0x50]
    rax = v7577;

    // 0x1407968ce: add rax, r13
    rax = v7585;

    // 0x1407968d1: add rax, qword ptr [rbp - 0x20]
    rax = v7593;

    // 0x1407968df: add rcx, rax
    rcx = t181;

    // 0x1407968e2: add rcx, qword ptr [rbp - 0x28]
    rcx = t182;

    // 0x1407968ed: pop rbp
    rbp = v2057;

    // 0x1403a8763: mov rsp, r12
    rsp = v7305;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6176;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6315;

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
    r9 = v6377;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6571;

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
    rdi = v6894;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6854;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a8773: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t183;
    *(uint8_t*)0x7fff001fee4e = t184;
    *(uint8_t*)0x7fff001fee4d = t185;
    *(uint8_t*)0x7fff001fee4c = t186;
    *(uint8_t*)0x7fff001fee4b = t187;
    *(uint8_t*)0x7fff001fee4a = t188;
    *(uint8_t*)0x7fff001fee49 = t189;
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
    *(uint8_t*)0x7fff001fee77 = t190;
    *(uint8_t*)0x7fff001fee76 = t191;
    *(uint8_t*)0x7fff001fee75 = t192;
    *(uint8_t*)0x7fff001fee74 = t193;
    *(uint8_t*)0x7fff001fee73 = t194;
    *(uint8_t*)0x7fff001fee72 = t195;
    *(uint8_t*)0x7fff001fee71 = t196;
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
    *(uint8_t*)0x7fff001fee97 = t197;
    *(uint8_t*)0x7fff001fee96 = t198;
    *(uint8_t*)0x7fff001fee95 = t199;
    *(uint8_t*)0x7fff001fee94 = t200;
    *(uint8_t*)0x7fff001fee93 = t201;
    *(uint8_t*)0x7fff001fee92 = t202;
    *(uint8_t*)0x7fff001fee91 = t203;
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
    *(uint8_t*)0x7fff001feecf = t204;
    *(uint8_t*)0x7fff001feece = t205;
    *(uint8_t*)0x7fff001feecd = t206;
    *(uint8_t*)0x7fff001feecc = t207;
    *(uint8_t*)0x7fff001feecb = t208;
    *(uint8_t*)0x7fff001feeca = t209;
    *(uint8_t*)0x7fff001feec9 = t210;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t211;
    *(uint8_t*)0x7fff001fee26 = t212;
    *(uint8_t*)0x7fff001fee25 = t213;
    *(uint8_t*)0x7fff001fee24 = t214;
    *(uint8_t*)0x7fff001fee23 = t215;
    *(uint8_t*)0x7fff001fee22 = t216;
    *(uint8_t*)0x7fff001fee21 = t217;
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
    *(uint8_t*)0x7fff001fef2f = t218;
    *(uint8_t*)0x7fff001fef2e = t219;
    *(uint8_t*)0x7fff001fef2d = t220;
    *(uint8_t*)0x7fff001fef2c = t221;
    *(uint8_t*)0x7fff001fef2b = t222;
    *(uint8_t*)0x7fff001fef2a = t223;
    *(uint8_t*)0x7fff001fef29 = t224;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t225;
    *(uint8_t*)0x7fff001fef3e = t226;
    *(uint8_t*)0x7fff001fef3d = t227;
    *(uint8_t*)0x7fff001fef3c = t228;
    *(uint8_t*)0x7fff001fef3b = t229;
    *(uint8_t*)0x7fff001fef3a = t230;
    *(uint8_t*)0x7fff001fef39 = t231;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t232;
    *(uint8_t*)0x7fff001fef46 = t233;
    *(uint8_t*)0x7fff001fef45 = t234;
    *(uint8_t*)0x7fff001fef44 = t235;
    *(uint8_t*)0x7fff001fef43 = t236;
    *(uint8_t*)0x7fff001fef42 = t237;
    *(uint8_t*)0x7fff001fef41 = t238;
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
    *(uint8_t*)0x7fff001fef67 = t239;
    *(uint8_t*)0x7fff001fef66 = t240;
    *(uint8_t*)0x7fff001fef65 = t241;
    *(uint8_t*)0x7fff001fef64 = t242;
    *(uint8_t*)0x7fff001fef63 = t243;
    *(uint8_t*)0x7fff001fef62 = t244;
    *(uint8_t*)0x7fff001fef61 = t245;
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
    *(uint8_t*)0x7fff001fef97 = t246;
    *(uint8_t*)0x7fff001fef96 = t247;
    *(uint8_t*)0x7fff001fef95 = t248;
    *(uint8_t*)0x7fff001fef94 = t249;
    *(uint8_t*)0x7fff001fef93 = t250;
    *(uint8_t*)0x7fff001fef92 = t251;
    *(uint8_t*)0x7fff001fef91 = t252;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t253;
    *(uint8_t*)0x7fff001fef9e = t254;
    *(uint8_t*)0x7fff001fef9d = t255;
    *(uint8_t*)0x7fff001fef9c = t256;
    *(uint8_t*)0x7fff001fef9b = t257;
    *(uint8_t*)0x7fff001fef9a = t258;
    *(uint8_t*)0x7fff001fef99 = t259;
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
    *(uint8_t*)0x7fff001fefb7 = t260;
    *(uint8_t*)0x7fff001fefb6 = t261;
    *(uint8_t*)0x7fff001fefb5 = t262;
    *(uint8_t*)0x7fff001fefb4 = t263;
    *(uint8_t*)0x7fff001fefb3 = t264;
    *(uint8_t*)0x7fff001fefb2 = t265;
    *(uint8_t*)0x7fff001fefb1 = t266;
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

    // 0x140410e6c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14019eed1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14019eee2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407959e6: push rbp
    *(uint8_t*)0x7fff001fee37 = t239;
    *(uint8_t*)0x7fff001fee36 = t240;
    *(uint8_t*)0x7fff001fee35 = t241;
    *(uint8_t*)0x7fff001fee34 = t242;
    *(uint8_t*)0x7fff001fee33 = t243;
    *(uint8_t*)0x7fff001fee32 = t244;
    *(uint8_t*)0x7fff001fee31 = t245;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407959f1: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x140795a24: cmp r8, rax
    *(bytes<0>*)<sym> = 0xce6aad39189453fb;

    // 0x140795a37: cmp r8, rax
    *(bytes<0>*)<sym> = 0xce6aad39189453fc;

    // 0x140795a3e: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2849;

    // 0x140795a4f: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x32;
    *(uint8_t*)0x7fff001fedf6 = 0x8c;
    *(uint8_t*)0x7fff001fedf5 = 0xc;
    *(uint8_t*)0x7fff001fedf4 = 0x4f;
    *(uint8_t*)0x7fff001fedf3 = 0x67;
    *(uint8_t*)0x7fff001fedf2 = 0x80;
    *(uint8_t*)0x7fff001fedf1 = 0x85;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x140795a73: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5823ade3353e98c8;

    // 0x140795a7d: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2921;

    // 0x140795acd: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x140795b30: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140795b6d: cmp r8, r11
    *(bytes<0>*)<sym> = v3011;

    // 0x140795b74: cmp rdx, r11
    *(bytes<0>*)<sym> = v3095;

    // 0x140795b9e: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x263fccee;

    // 0x140795bc7: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140795be2: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x38;
    *(uint8_t*)0x7fff001fed8e = 0x60;
    *(uint8_t*)0x7fff001fed8d = 0x73;
    *(uint8_t*)0x7fff001fed8c = 0x6f;
    *(uint8_t*)0x7fff001fed8b = 0x77;
    *(uint8_t*)0x7fff001fed8a = 0xb9;
    *(uint8_t*)0x7fff001fed89 = 0x9c;
    *(uint64_t*)0x7fff001fed88 = v3479;

    // 0x140795be9: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x6753491;

    // 0x140795bf3: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v3500;

    // 0x140795c18: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xe1;
    *(uint8_t*)0x7fff001fed16 = 0x9d;
    *(uint8_t*)0x7fff001fed15 = 0x4d;
    *(uint8_t*)0x7fff001fed14 = 0x24;
    *(uint8_t*)0x7fff001fed13 = 0x66;
    *(uint8_t*)0x7fff001fed12 = 0x3f;
    *(uint8_t*)0x7fff001fed11 = 0xcc;
    *(uint64_t*)0x7fff001fed10 = v3555;

    // 0x140795c47: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t267;
    *(uint8_t*)0x7fff001fed36 = t268;
    *(uint8_t*)0x7fff001fed35 = t269;
    *(uint8_t*)0x7fff001fed34 = t270;
    *(uint8_t*)0x7fff001fed33 = t271;
    *(uint8_t*)0x7fff001fed32 = t272;
    *(uint8_t*)0x7fff001fed31 = t273;
    *(uint64_t*)0x7fff001fed30 = v3610;

    // 0x140795c5d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t274;
    *(uint8_t*)0x7fff001fedee = t275;
    *(uint8_t*)0x7fff001feded = t276;
    *(uint8_t*)0x7fff001fedec = t277;
    *(uint8_t*)0x7fff001fedeb = t278;
    *(uint8_t*)0x7fff001fedea = t279;
    *(uint8_t*)0x7fff001fede9 = t280;
    *(uint64_t*)0x7fff001fede8 = v3637;

    // 0x140795c65: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v3650;

    // 0x140795c77: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t281;
    *(uint8_t*)0x7fff001fee1e = t282;
    *(uint8_t*)0x7fff001fee1d = t283;
    *(uint8_t*)0x7fff001fee1c = t284;
    *(uint8_t*)0x7fff001fee1b = t285;
    *(uint8_t*)0x7fff001fee1a = t286;
    *(uint8_t*)0x7fff001fee19 = t287;
    *(uint64_t*)0x7fff001fee18 = v3665;

    // 0x140795c82: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t288;
    *(uint8_t*)0x7fff001fed26 = t289;
    *(uint8_t*)0x7fff001fed25 = t290;
    *(uint8_t*)0x7fff001fed24 = t291;
    *(uint8_t*)0x7fff001fed23 = t292;
    *(uint8_t*)0x7fff001fed22 = t293;
    *(uint8_t*)0x7fff001fed21 = t294;
    *(uint64_t*)0x7fff001fed20 = v3678;

    // 0x140795c90: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t295;
    *(uint8_t*)0x7fff001fed3e = t296;
    *(uint8_t*)0x7fff001fed3d = t297;
    *(uint8_t*)0x7fff001fed3c = t298;
    *(uint8_t*)0x7fff001fed3b = t299;
    *(uint8_t*)0x7fff001fed3a = t300;
    *(uint8_t*)0x7fff001fed39 = t301;
    *(uint64_t*)0x7fff001fed38 = v3691;

    // 0x140795c9e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t302;
    *(uint8_t*)0x7fff001fed2e = t303;
    *(uint8_t*)0x7fff001fed2d = t304;
    *(uint8_t*)0x7fff001fed2c = t305;
    *(uint8_t*)0x7fff001fed2b = t306;
    *(uint8_t*)0x7fff001fed2a = t307;
    *(uint8_t*)0x7fff001fed29 = t308;
    *(uint64_t*)0x7fff001fed28 = v3704;

    // 0x140795cac: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t309;
    *(uint8_t*)0x7fff001fecf6 = t310;
    *(uint8_t*)0x7fff001fecf5 = t311;
    *(uint8_t*)0x7fff001fecf4 = t312;
    *(uint8_t*)0x7fff001fecf3 = t313;
    *(uint8_t*)0x7fff001fecf2 = t314;
    *(uint8_t*)0x7fff001fecf1 = t315;
    *(uint64_t*)0x7fff001fecf0 = v3717;

    // 0x140795cba: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t316;
    *(uint8_t*)0x7fff001fecfe = t317;
    *(uint8_t*)0x7fff001fecfd = t318;
    *(uint8_t*)0x7fff001fecfc = t319;
    *(uint8_t*)0x7fff001fecfb = t320;
    *(uint8_t*)0x7fff001fecfa = t321;
    *(uint8_t*)0x7fff001fecf9 = t322;
    *(uint64_t*)0x7fff001fecf8 = v3730;

    // 0x140795ccb: mov qword ptr [rax + rdi], rcx
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v3627;

    // 0x140795cdb: cmp r9, rax
    *(bytes<0>*)<sym> = 0x412c283e55ee34ef;

    // 0x140795ce1: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3773;

    // 0x140795cf5: cmp r9, rax
    *(bytes<0>*)<sym> = 0x412c283e55ee34f0;

    // 0x140795d6f: mov ecx, edx
    *(bytes<0>*)<sym> = t323;

    // 0x140795d9a: mov ecx, edx
    *(bytes<0>*)<sym> = t324;

    // 0x140795dc6: mov ecx, edx
    *(bytes<0>*)<sym> = t325;

    // 0x140795dff: mov ecx, edx
    *(bytes<0>*)<sym> = t326;

    // 0x140795e28: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3803;

    // 0x140795e4f: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t327;
    *(uint8_t*)0x7fff001fed06 = t328;
    *(uint8_t*)0x7fff001fed05 = t329;
    *(uint8_t*)0x7fff001fed04 = t330;
    *(uint8_t*)0x7fff001fed03 = t331;
    *(uint8_t*)0x7fff001fed02 = t332;
    *(uint8_t*)0x7fff001fed01 = t333;
    *(uint64_t*)0x7fff001fed00 = v4184;

    // 0x140795e8c: mov ecx, edx
    *(bytes<0>*)<sym> = t334;

    // 0x140795e9c: mov dword ptr [rbx + rax], r14d
    *(uint8_t*)0x7fff001fed83 = 0x41;
    *(uint8_t*)0x7fff001fed82 = 0x4c;
    *(uint8_t*)0x7fff001fed81 = 0x4a;
    *(uint8_t*)0x7fff001fed80 = 0xd6;
    *(uint32_t*)0x7fff001fed80 = 0x414c4ad6;

    // 0x140795eb4: cmp r13, rax
    *(bytes<0>*)<sym> = t335;

    // 0x140795ebf: and eax, edi
    *(bytes<0>*)<sym> = t336;

    // 0x140795ec4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t337;
    *(uint8_t*)0x7fff001feda6 = t338;
    *(uint8_t*)0x7fff001feda5 = t339;
    *(uint8_t*)0x7fff001feda4 = t340;
    *(uint8_t*)0x7fff001feda3 = t341;
    *(uint8_t*)0x7fff001feda2 = t342;
    *(uint8_t*)0x7fff001feda1 = t343;
    *(uint64_t*)0x7fff001feda0 = v4320;

    // 0x140795ef9: mov ecx, edx
    *(bytes<0>*)<sym> = t344;

    // 0x140795f24: mov ecx, edx
    *(bytes<0>*)<sym> = t345;

    // 0x140795f3e: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x7c;

    // 0x140795f4e: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4494;

    // 0x140795f75: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t346;
    *(uint8_t*)0x7fff001fed4e = t347;
    *(uint8_t*)0x7fff001fed4d = t348;
    *(uint8_t*)0x7fff001fed4c = t349;
    *(uint8_t*)0x7fff001fed4b = t350;
    *(uint8_t*)0x7fff001fed4a = t351;
    *(uint8_t*)0x7fff001fed49 = t352;
    *(uint64_t*)0x7fff001fed48 = v4542;

    // 0x140795f7f: mov r8d, ecx
    *(bytes<0>*)<sym> = t353;

    // 0x140795f82: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = t354;
    *(uint32_t*)0x7fff001fedb0 = t353;

    // 0x140795fa8: mov ecx, edx
    *(bytes<0>*)<sym> = t355;

    // 0x140795fcc: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t356;
    *(uint8_t*)0x7fff001fed5e = t357;
    *(uint8_t*)0x7fff001fed5d = t358;
    *(uint8_t*)0x7fff001fed5c = t359;
    *(uint8_t*)0x7fff001fed5b = t360;
    *(uint8_t*)0x7fff001fed5a = t361;
    *(uint8_t*)0x7fff001fed59 = t362;
    *(uint64_t*)0x7fff001fed58 = v4653;

    // 0x140795fd6: mov r8d, ecx
    *(bytes<0>*)<sym> = t363;

    // 0x140795fd9: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = t364;
    *(uint32_t*)0x7fff001fedb4 = t363;

    // 0x140795fff: mov ecx, edx
    *(bytes<0>*)<sym> = t365;

    // 0x14079601b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t366;
    *(uint8_t*)0x7fff001fed66 = t367;
    *(uint8_t*)0x7fff001fed65 = t368;
    *(uint8_t*)0x7fff001fed64 = t369;
    *(uint8_t*)0x7fff001fed63 = t370;
    *(uint8_t*)0x7fff001fed62 = t371;
    *(uint8_t*)0x7fff001fed61 = t372;
    *(uint64_t*)0x7fff001fed60 = v4748;

    // 0x14079602a: mov dword ptr [rbp - 0xc], ecx
    *(uint8_t*)0x7fff001fee24 = t373;
    *(uint32_t*)0x7fff001fee24 = t374;

    // 0x140796030: and edx, ecx
    *(bytes<0>*)<sym> = t375;

    // 0x140796037: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4787;

    // 0x140796061: mov ecx, edx
    *(bytes<0>*)<sym> = t376;

    // 0x140796070: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t377;
    *(uint8_t*)0x7fff001fed1e = t378;
    *(uint8_t*)0x7fff001fed1d = t379;
    *(uint8_t*)0x7fff001fed1c = t380;
    *(uint8_t*)0x7fff001fed1b = t381;
    *(uint8_t*)0x7fff001fed1a = t382;
    *(uint8_t*)0x7fff001fed19 = t383;
    *(uint64_t*)0x7fff001fed18 = v4865;

    // 0x14079611c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5073;

    // 0x140796139: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xee9104284aa0e5f9;

    // 0x140796141: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x140796184: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd2a4ba0c98f94a5b;

    // 0x14079618c: mov dword ptr [rbp - 0x74], edx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x1407961cb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb27f4b4dee0503a7;

    // 0x14079620a: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5362;

    // 0x14079621b: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xb3;
    *(uint8_t*)0x7fff001fed46 = 0x55;
    *(uint8_t*)0x7fff001fed45 = 0x19;
    *(uint8_t*)0x7fff001fed44 = 0x5;
    *(uint8_t*)0x7fff001fed43 = 0x9c;
    *(uint8_t*)0x7fff001fed42 = 0x6b;
    *(uint8_t*)0x7fff001fed41 = 0xf7;
    *(uint64_t*)0x7fff001fed40 = v5391;

    // 0x14079622b: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v5090;

    // 0x1407962cb: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5612;

    // 0x1407962e2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x960ae9779b4c00a6;

    // 0x140796333: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xcd44cb1df95975d5;

    // 0x14079633c: mov dword ptr [rbp - 0x6c], edx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x14079637b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xbe7795d9e9031e09;

    // 0x140796386: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1407963c6: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0xd8;
    *(uint8_t*)0x7fff001fed56 = 0x33;
    *(uint8_t*)0x7fff001fed55 = 0x24;
    *(uint8_t*)0x7fff001fed54 = 0xb;
    *(uint8_t*)0x7fff001fed53 = 0x1c;
    *(uint8_t*)0x7fff001fed52 = 0x4a;
    *(uint8_t*)0x7fff001fed51 = 0x57;
    *(uint64_t*)0x7fff001fed50 = v5919;

    // 0x140796401: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5862;

    // 0x14079640f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t384;
    *(uint8_t*)0x7fff001fee0e = t385;
    *(uint8_t*)0x7fff001fee0d = t386;
    *(uint8_t*)0x7fff001fee0c = t387;
    *(uint8_t*)0x7fff001fee0b = t388;
    *(uint8_t*)0x7fff001fee0a = t389;
    *(uint8_t*)0x7fff001fee09 = t390;
    *(uint64_t*)0x7fff001fee08 = v6022;

    // 0x1407964ca: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6229;

    // 0x1407964dd: mov qword ptr [rdi], rcx
    *(uint8_t*)0x7fff001fee47 = t391;
    *(uint8_t*)0x7fff001fee46 = t392;
    *(uint8_t*)0x7fff001fee45 = t393;
    *(uint8_t*)0x7fff001fee44 = t394;
    *(uint8_t*)0x7fff001fee43 = t395;
    *(uint8_t*)0x7fff001fee42 = t396;
    *(uint8_t*)0x7fff001fee41 = t397;
    *(uint64_t*)0x7fff001fee40 = v6256;

    // 0x1407964e0: mov qword ptr [rdi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t398;
    *(uint8_t*)0x7fff001fee4e = t399;
    *(uint8_t*)0x7fff001fee4d = t400;
    *(uint8_t*)0x7fff001fee4c = t401;
    *(uint8_t*)0x7fff001fee4b = t402;
    *(uint8_t*)0x7fff001fee4a = t403;
    *(uint8_t*)0x7fff001fee49 = t404;
    *(uint64_t*)0x7fff001fee48 = v6176;

    // 0x1407964f1: movzx esi, sil
    *(bytes<0>*)<sym> = t405;
    *(bytes<0>*)<sym> = t406;

    // 0x140796502: mov qword ptr [rcx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t407;
    *(uint8_t*)0x7fff001fee76 = t408;
    *(uint8_t*)0x7fff001fee75 = t409;
    *(uint8_t*)0x7fff001fee74 = t410;
    *(uint8_t*)0x7fff001fee73 = t411;
    *(uint8_t*)0x7fff001fee72 = t412;
    *(uint8_t*)0x7fff001fee71 = t413;
    *(uint64_t*)0x7fff001fee70 = v6315;

    // 0x14079653e: mov qword ptr [rcx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t414;
    *(uint8_t*)0x7fff001fef2e = t415;
    *(uint8_t*)0x7fff001fef2d = t416;
    *(uint8_t*)0x7fff001fef2c = t417;
    *(uint8_t*)0x7fff001fef2b = t418;
    *(uint8_t*)0x7fff001fef2a = t419;
    *(uint8_t*)0x7fff001fef29 = t420;
    *(uint64_t*)0x7fff001fef28 = v6377;

    // 0x1407965dd: mov qword ptr [r11 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t421;
    *(uint8_t*)0x7fff001fef36 = t422;
    *(uint8_t*)0x7fff001fef35 = t423;
    *(uint8_t*)0x7fff001fef34 = t424;
    *(uint8_t*)0x7fff001fef33 = t425;
    *(uint8_t*)0x7fff001fef32 = t426;
    *(uint8_t*)0x7fff001fef31 = t427;
    *(uint64_t*)0x7fff001fef30 = v6571;

    // 0x140796615: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6624;

    // 0x140796634: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6666;

    // 0x14079664c: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6699;

    // 0x140796667: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6734;

    // 0x140796699: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6798;

    // 0x1407966f0: mov qword ptr [r11 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t428;
    *(uint8_t*)0x7fff001fef9e = t429;
    *(uint8_t*)0x7fff001fef9d = t430;
    *(uint8_t*)0x7fff001fef9c = t431;
    *(uint8_t*)0x7fff001fef9b = t432;
    *(uint8_t*)0x7fff001fef9a = t433;
    *(uint8_t*)0x7fff001fef99 = t434;
    *(uint64_t*)0x7fff001fef98 = v6894;

    // 0x1407966f7: mov qword ptr [r11 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t435;
    *(uint8_t*)0x7fff001fefb6 = t436;
    *(uint8_t*)0x7fff001fefb5 = t437;
    *(uint8_t*)0x7fff001fefb4 = t438;
    *(uint8_t*)0x7fff001fefb3 = t439;
    *(uint8_t*)0x7fff001fefb2 = t440;
    *(uint8_t*)0x7fff001fefb1 = t441;
    *(uint64_t*)0x7fff001fefb0 = v6854;

    // 0x140796719: mov ecx, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = t363;

    // 0x14079671f: mov eax, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t374;

    // 0x140796722: and eax, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t442;

    // 0x140796729: mov dword ptr [rbp - 0xc], eax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x14079675e: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14079678c: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1407967a3: mov r12d, r8d
    *(bytes<0>*)<sym> = t443;

    // 0x1407967a6: sub r12d, ebx
    *(bytes<0>*)<sym> = t444;

    // 0x1407967ad: add r12d, ebx
    *(bytes<0>*)<sym> = t445;

    // 0x1407967b5: sub esi, r12d
    *(bytes<0>*)<sym> = t446;

    // 0x1407967bf: sub edx, r12d
    *(bytes<0>*)<sym> = t447;

    // 0x1407967d2: sub ecx, r12d
    *(bytes<0>*)<sym> = t448;

    // 0x1407967d7: sub eax, r12d
    *(bytes<0>*)<sym> = t449;

    // 0x140796806: mov dword ptr [r12 + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = t450;
    *(uint8_t*)0x7fff001fefda = t451;
    *(uint8_t*)0x7fff001fefd9 = t452;
    *(uint32_t*)0x7fff001fefd8 = v7142;

    // 0x140796816: sub r8d, ebx
    *(bytes<0>*)<sym> = t453;

    // 0x14079681e: add r8d, ebx
    *(bytes<0>*)<sym> = t454;

    // 0x140796826: sub eax, r8d
    *(bytes<0>*)<sym> = t455;

    // 0x140796831: sub r10d, r8d
    *(bytes<0>*)<sym> = t456;

    // 0x14079683f: sub r9d, r8d
    *(bytes<0>*)<sym> = t457;

    // 0x140796850: sub edi, r8d
    *(bytes<0>*)<sym> = t458;

    // 0x14079686a: mov dword ptr [r12 + 0x19c], edi
    *(uint8_t*)0x7fff001fefdf = t459;
    *(uint8_t*)0x7fff001fefde = t460;
    *(uint8_t*)0x7fff001fefdd = t461;
    *(uint8_t*)0x7fff001fefdc = t462;
    *(uint32_t*)0x7fff001fefdc = v7341;

    // 0x140796872: mov dword ptr [r12 + 0x1a0], 0x4ed57412
    *(uint8_t*)0x7fff001fefe3 = 0x4e;
    *(uint8_t*)0x7fff001fefe2 = 0xd5;
    *(uint8_t*)0x7fff001fefe1 = 0x74;
    *(uint8_t*)0x7fff001fefe0 = 0x12;
    *(uint32_t*)0x7fff001fefe0 = 0x4ed57412;

    // 0x140796888: mov qword ptr [r12 + 0x1a4], rax
    *(uint8_t*)0x7fff001fefeb = 0x27;
    *(uint8_t*)0x7fff001fefea = 0x9b;
    *(uint8_t*)0x7fff001fefe9 = 0xa3;
    *(uint8_t*)0x7fff001fefe8 = 0x46;
    *(uint8_t*)0x7fff001fefe7 = 0xfb;
    *(uint8_t*)0x7fff001fefe6 = 0xae;
    *(uint8_t*)0x7fff001fefe5 = 0x12;
    *(uint64_t*)0x7fff001fefe4 = v7513;

    // 0x14079689d: mov qword ptr [r12 + 0x1ac], rax
    *(uint8_t*)0x7fff001feff3 = 0xbd;
    *(uint8_t*)0x7fff001feff2 = 0xb1;
    *(uint8_t*)0x7fff001feff1 = 0xad;
    *(uint8_t*)0x7fff001feff0 = 0x3f;
    *(uint8_t*)0x7fff001fefef = 0x17;
    *(uint8_t*)0x7fff001fefee = 0x32;
    *(uint8_t*)0x7fff001fefed = 0xf6;
    *(uint64_t*)0x7fff001fefec = v7528;

    // 0x1403a8766: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x87;
    *(uint64_t*)0x7fff001fee38 = 0x1403a876b;

    // 0x1403a8773: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x87;
    *(uint64_t*)0x7fff001feff8 = 0x1403a8777;

    // 0xe19d4d24663fccee: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t463;
    *(uint8_t*)0xe19d4d24663fccee = t463;

    // 0xe19d4d24663fccf0: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t464;
    *(uint8_t*)0xe19d4d24663fccee = t464;

    // 0xe19d4d24663fccf2: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t465;
    *(uint8_t*)0xe19d4d24663fccee = t465;

    // 0xe19d4d24663fccf4: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t466;
    *(uint8_t*)0xe19d4d24663fccee = t466;

    // 0xe19d4d24663fccf6: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t467;
    *(uint8_t*)0xe19d4d24663fccee = t467;

    // 0xe19d4d24663fccf8: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t468;
    *(uint8_t*)0xe19d4d24663fccee = t468;

    // 0xe19d4d24663fccfa: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t469;
    *(uint8_t*)0xe19d4d24663fccee = t469;

    // 0xe19d4d24663fccfc: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t470;
    *(uint8_t*)0xe19d4d24663fccee = t470;

    // 0xe19d4d24663fccfe: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t471;
    *(uint8_t*)0xe19d4d24663fccee = t471;

    // 0xe19d4d24663fcd00: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t472;
    *(uint8_t*)0xe19d4d24663fccee = t472;

    // 0xe19d4d24663fcd02: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t473;
    *(uint8_t*)0xe19d4d24663fccee = t473;

    // 0xe19d4d24663fcd04: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t474;
    *(uint8_t*)0xe19d4d24663fccee = t474;

    // 0xe19d4d24663fcd06: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t475;
    *(uint8_t*)0xe19d4d24663fccee = t475;

    // 0xe19d4d24663fcd08: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t476;
    *(uint8_t*)0xe19d4d24663fccee = t476;

    // 0xe19d4d24663fcd0a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t477;
    *(uint8_t*)0xe19d4d24663fccee = t477;

    // 0xe19d4d24663fcd0c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t478;
    *(uint8_t*)0xe19d4d24663fccee = t478;

    // 0xe19d4d24663fcd0e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t479;
    *(uint8_t*)0xe19d4d24663fccee = t479;

    // 0xe19d4d24663fcd10: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t480;
    *(uint8_t*)0xe19d4d24663fccee = t480;

    // 0xe19d4d24663fcd12: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t481;
    *(uint8_t*)0xe19d4d24663fccee = t481;

    // 0xe19d4d24663fcd14: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t482;
    *(uint8_t*)0xe19d4d24663fccee = t482;

    // 0xe19d4d24663fcd16: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t483;
    *(uint8_t*)0xe19d4d24663fccee = t483;

    // 0xe19d4d24663fcd18: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t484;
    *(uint8_t*)0xe19d4d24663fccee = t484;

    // 0xe19d4d24663fcd1a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t485;
    *(uint8_t*)0xe19d4d24663fccee = t485;

    // 0xe19d4d24663fcd1c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t486;
    *(uint8_t*)0xe19d4d24663fccee = t486;

    // 0xe19d4d24663fcd1e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t487;
    *(uint8_t*)0xe19d4d24663fccee = t487;

    // 0xe19d4d24663fcd20: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t488;
    *(uint8_t*)0xe19d4d24663fccee = t488;

    // 0xe19d4d24663fcd22: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t489;
    *(uint8_t*)0xe19d4d24663fccee = t489;

    // 0xe19d4d24663fcd24: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t490;
    *(uint8_t*)0xe19d4d24663fccee = t490;

    // 0xe19d4d24663fcd26: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t491;
    *(uint8_t*)0xe19d4d24663fccee = t491;

    // 0xe19d4d24663fcd28: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t492;
    *(uint8_t*)0xe19d4d24663fccee = t492;

    // 0xe19d4d24663fcd2a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t493;
    *(uint8_t*)0xe19d4d24663fccee = t493;

    // 0xe19d4d24663fcd2c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t494;
    *(uint8_t*)0xe19d4d24663fccee = t494;

    // 0xe19d4d24663fcd2e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t495;
    *(uint8_t*)0xe19d4d24663fccee = t495;

    // 0xe19d4d24663fcd30: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t496;
    *(uint8_t*)0xe19d4d24663fccee = t496;

    // 0xe19d4d24663fcd32: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t497;
    *(uint8_t*)0xe19d4d24663fccee = t497;

    // 0xe19d4d24663fcd34: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t498;
    *(uint8_t*)0xe19d4d24663fccee = t498;

    // 0xe19d4d24663fcd36: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t499;
    *(uint8_t*)0xe19d4d24663fccee = t499;

    // 0xe19d4d24663fcd38: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t500;
    *(uint8_t*)0xe19d4d24663fccee = t500;

    // 0xe19d4d24663fcd3a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t501;
    *(uint8_t*)0xe19d4d24663fccee = t501;

    // 0xe19d4d24663fcd3c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t502;
    *(uint8_t*)0xe19d4d24663fccee = t502;

    // 0xe19d4d24663fcd3e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t503;
    *(uint8_t*)0xe19d4d24663fccee = t503;

    // 0xe19d4d24663fcd40: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t504;
    *(uint8_t*)0xe19d4d24663fccee = t504;

    // 0xe19d4d24663fcd42: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t505;
    *(uint8_t*)0xe19d4d24663fccee = t505;
```
