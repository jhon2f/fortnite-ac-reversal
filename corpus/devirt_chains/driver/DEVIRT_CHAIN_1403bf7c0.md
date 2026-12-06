# Devirtualized pseudocode — chain driver_1403bf7c0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bf7c0` |
| seed | `0x1e6e0c221a78f06` |
| insns_emulated | `3172` |
| expected_insns | `756` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x843e059925cd92c8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 719 |
| raw mem_writes | 5718 |
| stmts after lifting | 1813 |
| constant-only writes before fold | 942 |
| constant-only writes after fold  | 942 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 426 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.74 |

## Final register state (meta.final_regs)

```
   rax = 0x843e059925cd8064
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x843e059925cd92ca
```

## CSE common sub-expressions

```
    t1 = (v3502 ^ v3500)
    t2 = (v3504 * v3500)
    t3 = (v3515 >> 0x3c)
    t4 = (v3524 >> 0x20)
    t5 = (v3526 >> (zext<64>(extract<7:0>(v3517)) & 0x3f))
    t6 = (v3533 ^ v3511)
    t7 = (v3550 * v3500)
    t8 = (v3563 ^ v3561)
    t9 = (v3565 * v3561)
   t10 = (v3576 >> 0x3c)
   t11 = (v3585 >> 0x20)
   t12 = (v3587 >> (zext<64>(extract<7:0>(v3578)) & 0x3f))
   t13 = (v3411 ^ v3601)
   t14 = (v3605 * v3601)
   t15 = (v3616 >> 0x3c)
   t16 = (v3625 >> 0x20)
   t17 = (v3627 >> (zext<64>(extract<7:0>(v3618)) & 0x3f))
   t18 = (v3594 ^ v3572)
   t19 = (v3641 * v3561)
   t20 = (v3634 ^ v3612)
   t21 = (v3652 * v3601)
   t22 = (v3659 ^ v3557)
   t23 = (v3670 ^ v3663)
   t24 = (v3681 ^ v3679)
   t25 = (v3694 * v3679)
   t26 = (v3705 >> 0x3c)
   t27 = (v3714 >> 0x20)
   t28 = (v3716 >> (zext<64>(extract<7:0>(v3707)) & 0x3f))
   t29 = (v3723 ^ v3701)
   t30 = (v3730 * v3679)
   t31 = (v3737 ^ v3557)
   t32 = (v3748 ^ v3741)
   t33 = (v3648 ^ v3557)
   t34 = (v3883 + v3865)
   t35 = (v3750 | v3672)
   t36 = concat(0x0, ((v3905 == 1) ? 0x1 : 0x0))
   t37 = (v3911 ^ v3909)
   t38 = (v3913 * v3909)
   t39 = (v3924 >> 0x3c)
   t40 = (v3933 >> 0x20)
   t41 = (v3935 >> (zext<64>(extract<7:0>(v3926)) & 0x3f))
   t42 = (v3942 ^ v3920)
   t43 = (v3949 * v3909)
   t44 = (v3956 ^ v3557)
   t45 = concat(0x0, ((v3982 == 1) ? 0x1 : 0x0))
   t46 = (v3992 ^ v3990)
   t47 = (v3996 * v3990)
   t48 = (v4007 >> 0x3c)
   t49 = (v4016 >> 0x20)
   t50 = (v4018 >> (zext<64>(extract<7:0>(v4009)) & 0x3f))
   t51 = zext<?>(v4032)
   t52 = (v4025 ^ v4003)
   t53 = (v4051 * v3990)
   t54 = (v4064 ^ v4062)
   t55 = (v4066 * v4062)
   t56 = (v4077 >> 0x3c)
   t57 = (v4086 >> 0x20)
   t58 = (v4088 >> (zext<64>(extract<7:0>(v4079)) & 0x3f))
   t59 = (v4095 ^ v4073)
   t60 = (v4102 * v4062)
   t61 = (v3885 * v4033)
   t62 = (v4139 - v4113)
   t63 = (v4109 ^ v4058)
   t64 = (v4160 ^ v4153)
   t65 = concat(0x0, ((v4174 == 0) ? 0x1 : 0x0))
   t66 = (v4191 ^ v4189)
   t67 = (v4193 * v4189)
   t68 = (v4204 >> 0x3c)
   t69 = (v4213 >> 0x20)
   t70 = (v4215 >> (zext<64>(extract<7:0>(v4206)) & 0x3f))
   t71 = (v4222 ^ v4200)
   t72 = (v4229 * v4189)
   t73 = (v4236 ^ v4058)
   t74 = (v4247 ^ v4240)
   t75 = concat(0x0, ((v4261 == 0) ? 0x1 : 0x0))
   t76 = (v4278 ^ v4276)
   t77 = (v4291 * v4276)
   t78 = (v4302 >> 0x3c)
   t79 = (v4311 >> 0x20)
   t80 = (v4313 >> (zext<64>(extract<7:0>(v4304)) & 0x3f))
   t81 = (v4320 ^ v4298)
   t82 = (v4327 * v4276)
   t83 = (v4334 ^ v4058)
   t84 = (v4345 ^ v4338)
   t85 = concat(0x0, ((v4359 == 0) ? 0x1 : 0x0))
   t86 = (v4256 | v4169)
   t87 = (v4374 | v4354)
   t88 = concat(0x0, ((v4393 == 1) ? 0x1 : 0x0))
   t89 = (v4401 ^ v4399)
   t90 = (v4403 * v4399)
   t91 = (v4414 >> 0x3c)
   t92 = (v4423 >> 0x20)
   t93 = (v4425 >> (zext<64>(extract<7:0>(v4416)) & 0x3f))
   t94 = (v4432 ^ v4410)
   t95 = (v4457 * v4399)
   t96 = (v4464 ^ v4058)
   t97 = (v4494 - v4486)
   t98 = (v4504 + v4496)
   t99 = (v4726 - v4518)
  t100 = (v4970 - v4518)
  t101 = (v4995 + v4987)
  t102 = (v5050 ^ v5046)
  t103 = (v5052 * v5046)
  t104 = (v5063 >> 0x3c)
  t105 = (v5072 >> 0x20)
  t106 = (v5074 >> (zext<64>(extract<7:0>(v5065)) & 0x3f))
  t107 = (v5090 ^ v5088)
  t108 = (v5094 * v5088)
  t109 = (v5105 >> 0x3c)
  t110 = (v5114 >> 0x20)
  t111 = (v5116 >> (zext<64>(extract<7:0>(v5107)) & 0x3f))
  t112 = (v5081 ^ v5059)
  t113 = (v5130 * v5046)
  t114 = (v5123 ^ v5101)
  t115 = (v5141 * v5088)
  t116 = (v5137 ^ v5148)
  t117 = (v5159 ^ v5152)
  t118 = (v5170 ^ v5168)
  t119 = (v5172 * v5168)
  t120 = (v5183 >> 0x3c)
  t121 = (v5192 >> 0x20)
  t122 = (v5194 >> (zext<64>(extract<7:0>(v5185)) & 0x3f))
  t123 = (v5201 ^ v5179)
  t124 = (v5208 * v5168)
  t125 = (v5215 ^ v5148)
  t126 = (v5226 ^ v5219)
  t127 = (v5228 | v5161)
  t128 = (v5242 ^ v5244)
  t129 = (v5246 * v5244)
  t130 = (v5257 >> 0x3c)
  t131 = (v5266 >> 0x20)
  t132 = (v5268 >> (zext<64>(extract<7:0>(v5259)) & 0x3f))
  t133 = (v5275 ^ v5253)
  t134 = (v5282 * v5244)
  t135 = (v5289 ^ v5148)
  t136 = (v5300 ^ v5293)
  t137 = (v5343 - v5335)
  t138 = (v5302 | v5235)
  t139 = concat(0x0, ((v5369 == 1) ? 0x1 : 0x0))
  t140 = (v5375 ^ v5373)
  t141 = (v5377 * v5373)
  t142 = (v5388 >> 0x3c)
  t143 = (v5397 >> 0x20)
  t144 = (v5399 >> (zext<64>(extract<7:0>(v5390)) & 0x3f))
  t145 = (v5406 ^ v5384)
  t146 = (v5431 * v5373)
  t147 = (v5438 ^ v5148)
  t148 = (v5460 - v4518)
  t149 = (v5494 + v5486)
  t150 = (v5335 + v4806)
  t151 = (v5520 + v5512)
  t152 = (v5555 & v5553)
  t153 = (v5557 + v5557)
  t154 = (v5553 + v4832)
  t155 = (v5572 - v5564)
  t156 = (v5592 & v5590)
  t157 = (v5580 & v5590)
  t158 = (v5582 & v5590)
  t159 = (v5617 * v3814)
  t160 = (v5634 >> 0x2a)
  t161 = (v4832 >> 0x29)
  t162 = zext<?>(v5650)
  t163 = concat(0x0, (((~(v5667) & ~(v5671)) == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v5675)
  t165 = zext<?>(v5691)
  t166 = zext<?>(v5700)
  t167 = zext<?>(v5717)
  t168 = (v5718 << 0x2a)
  t169 = (v5709 + v5726)
  t170 = (v5741 | v4263)
  t171 = (v5750 | v5743)
  t172 = (v5752 | v2824)
  t173 = (v5779 - v5777)
  t174 = (v5789 + v5781)
  t175 = (v5799 * v5615)
  t176 = (v5805 + v5801)
  t177 = (v5838 + v5830)
  t178 = (v5862 + v5854)
  t179 = (v5886 + v5878)
  t180 = (v5962 + v4806)
  t181 = (v6002 - v5983)
  t182 = (v5733 - v6047)
  t183 = (v6063 - v6047)
  t184 = (v6151 - v6153)
  t185 = (v6155 * v6144)
  t186 = (v6163 + v6153)
  t187 = (v6186 * v6188)
  t188 = (v6194 + v6190)
  t189 = (v6196 * v3994)
  t190 = (v6223 * v6144)
  t191 = (v6231 + v6221)
  t192 = (v6254 * v6188)
  t193 = (v6260 + v6256)
  t194 = (v6262 * v3603)
  t195 = (v6144 * v3846)
  t196 = (v6328 + v6312)
  t197 = (v6346 + v6338)
  t198 = (v6371 - v5964)
  t199 = (v6402 + v6394)
  t200 = (v6420 + v6412)
  t201 = (v6490 * v4033)
  t202 = (v6504 + v6496)
  t203 = (v6492 + v6312)
  t204 = (v6566 + v6558)
  t205 = (v6568 + v6113)
  t206 = extract<63:56>(v2048)
  t207 = extract<55:48>(v2048)
  t208 = extract<47:40>(v2048)
  t209 = extract<39:32>(v2048)
  t210 = extract<31:24>(v2048)
  t211 = extract<23:16>(v2048)
  t212 = extract<15:8>(v2048)
  t213 = extract<63:56>(v2050)
  t214 = extract<55:48>(v2050)
  t215 = extract<47:40>(v2050)
  t216 = extract<39:32>(v2050)
  t217 = extract<31:24>(v2050)
  t218 = extract<23:16>(v2050)
  t219 = extract<15:8>(v2050)
  t220 = extract<63:56>(v2054)
  t221 = extract<55:48>(v2054)
  t222 = extract<47:40>(v2054)
  t223 = extract<39:32>(v2054)
  t224 = extract<31:24>(v2054)
  t225 = extract<23:16>(v2054)
  t226 = extract<15:8>(v2054)
  t227 = extract<63:56>(v2058)
  t228 = extract<55:48>(v2058)
  t229 = extract<47:40>(v2058)
  t230 = extract<39:32>(v2058)
  t231 = extract<31:24>(v2058)
  t232 = extract<23:16>(v2058)
  t233 = extract<15:8>(v2058)
  t234 = extract<63:56>(v2056)
  t235 = extract<55:48>(v2056)
  t236 = extract<47:40>(v2056)
  t237 = extract<39:32>(v2056)
  t238 = extract<31:24>(v2056)
  t239 = extract<23:16>(v2056)
  t240 = extract<15:8>(v2056)
  t241 = extract<63:56>(v2051)
  t242 = extract<55:48>(v2051)
  t243 = extract<47:40>(v2051)
  t244 = extract<39:32>(v2051)
  t245 = extract<31:24>(v2051)
  t246 = extract<23:16>(v2051)
  t247 = extract<15:8>(v2051)
  t248 = extract<63:56>(v2053)
  t249 = extract<55:48>(v2053)
  t250 = extract<47:40>(v2053)
  t251 = extract<39:32>(v2053)
  t252 = extract<31:24>(v2053)
  t253 = extract<23:16>(v2053)
  t254 = extract<15:8>(v2053)
  t255 = extract<63:56>(v2055)
  t256 = extract<55:48>(v2055)
  t257 = extract<47:40>(v2055)
  t258 = extract<39:32>(v2055)
  t259 = extract<31:24>(v2055)
  t260 = extract<23:16>(v2055)
  t261 = extract<15:8>(v2055)
  t262 = extract<63:56>(v2057)
  t263 = extract<55:48>(v2057)
  t264 = extract<47:40>(v2057)
  t265 = extract<39:32>(v2057)
  t266 = extract<31:24>(v2057)
  t267 = extract<23:16>(v2057)
  t268 = extract<15:8>(v2057)
  t269 = extract<63:56>(v2403)
  t270 = extract<55:48>(v2403)
  t271 = extract<47:40>(v2403)
  t272 = extract<39:32>(v2403)
  t273 = extract<31:24>(v2403)
  t274 = extract<23:16>(v2403)
  t275 = extract<15:8>(v2403)
  t276 = extract<63:56>(v2059)
  t277 = extract<55:48>(v2059)
  t278 = extract<47:40>(v2059)
  t279 = extract<39:32>(v2059)
  t280 = extract<31:24>(v2059)
  t281 = extract<23:16>(v2059)
  t282 = extract<15:8>(v2059)
  t283 = extract<63:56>(v2049)
  t284 = extract<55:48>(v2049)
  t285 = extract<47:40>(v2049)
  t286 = extract<39:32>(v2049)
  t287 = extract<31:24>(v2049)
  t288 = extract<23:16>(v2049)
  t289 = extract<15:8>(v2049)
  t290 = extract<63:56>(v3603)
  t291 = extract<55:48>(v3603)
  t292 = extract<47:40>(v3603)
  t293 = extract<39:32>(v3603)
  t294 = extract<31:24>(v3603)
  t295 = extract<23:16>(v3603)
  t296 = extract<15:8>(v3603)
  t297 = extract<63:56>(v3814)
  t298 = extract<55:48>(v3814)
  t299 = extract<47:40>(v3814)
  t300 = extract<39:32>(v3814)
  t301 = extract<31:24>(v3814)
  t302 = extract<23:16>(v3814)
  t303 = extract<15:8>(v3814)
  t304 = extract<63:56>(v3846)
  t305 = extract<55:48>(v3846)
  t306 = extract<47:40>(v3846)
  t307 = extract<39:32>(v3846)
  t308 = extract<31:24>(v3846)
  t309 = extract<23:16>(v3846)
  t310 = extract<15:8>(v3846)
  t311 = extract<63:56>(v3865)
  t312 = extract<55:48>(v3865)
  t313 = extract<47:40>(v3865)
  t314 = extract<39:32>(v3865)
  t315 = extract<31:24>(v3865)
  t316 = extract<23:16>(v3865)
  t317 = extract<15:8>(v3865)
  t318 = (v3960 - v3967)
  t319 = (extract<31:0>(v3986) & extract<31:0>(v3907))
  t320 = extract<63:56>(v4033)
  t321 = extract<55:48>(v4033)
  t322 = extract<47:40>(v4033)
  t323 = extract<39:32>(v4033)
  t324 = extract<31:24>(v4032)
  t325 = extract<23:16>(v4032)
  t326 = extract<15:8>(v4032)
  t327 = extract<63:56>(v3994)
  t328 = extract<55:48>(v3994)
  t329 = extract<47:40>(v3994)
  t330 = extract<39:32>(v3994)
  t331 = extract<31:24>(v3994)
  t332 = extract<23:16>(v3994)
  t333 = extract<15:8>(v3994)
  t334 = extract<63:56>(v4468)
  t335 = extract<55:48>(v4468)
  t336 = extract<47:40>(v4468)
  t337 = extract<39:32>(v4468)
  t338 = extract<31:24>(v4468)
  t339 = extract<23:16>(v4468)
  t340 = extract<15:8>(v4468)
  t341 = extract<63:56>(v4819)
  t342 = extract<55:48>(v4819)
  t343 = extract<47:40>(v4819)
  t344 = extract<39:32>(v4819)
  t345 = extract<31:24>(v4819)
  t346 = extract<23:16>(v4819)
  t347 = extract<15:8>(v4819)
  t348 = extract<63:56>(v4834)
  t349 = extract<55:48>(v4834)
  t350 = extract<47:40>(v4834)
  t351 = extract<39:32>(v4834)
  t352 = extract<31:24>(v4834)
  t353 = extract<23:16>(v4834)
  t354 = extract<15:8>(v4834)
  t355 = extract<63:56>(v5442)
  t356 = extract<55:48>(v5442)
  t357 = extract<47:40>(v5442)
  t358 = extract<39:32>(v5442)
  t359 = extract<31:24>(v5442)
  t360 = extract<23:16>(v5442)
  t361 = extract<15:8>(v5442)
  t362 = extract<63:56>(v5534)
  t363 = extract<55:48>(v5534)
  t364 = extract<47:40>(v5534)
  t365 = extract<39:32>(v5534)
  t366 = extract<31:24>(v5534)
  t367 = extract<23:16>(v5534)
  t368 = extract<15:8>(v5534)
  t369 = extract<63:56>(v5619)
  t370 = extract<55:48>(v5619)
  t371 = extract<47:40>(v5619)
  t372 = extract<39:32>(v5619)
  t373 = extract<31:24>(v5619)
  t374 = extract<23:16>(v5619)
  t375 = extract<15:8>(v5619)
  t376 = (extract<31:0>(v5643) & 0x360b38)
  t377 = (v5608 - v5601)
  t378 = (extract<31:0>(v5673) | v5650)
  t379 = (v5601 - v5594)
  t380 = (extract<31:0>(v5636) + zext<?>(v5685))
  t381 = (v5691 - v5675)
  t382 = (v5700 + 0x1b059c)
  t383 = extract<63:56>(v5759)
  t384 = extract<55:48>(v5759)
  t385 = extract<47:40>(v5759)
  t386 = extract<39:32>(v5759)
  t387 = extract<31:24>(v5759)
  t388 = extract<23:16>(v5759)
  t389 = extract<15:8>(v5759)
  t390 = extract<63:56>(v5927)
  t391 = extract<55:48>(v5927)
  t392 = extract<47:40>(v5927)
  t393 = extract<39:32>(v5927)
  t394 = extract<31:24>(v5927)
  t395 = extract<23:16>(v5927)
  t396 = extract<15:8>(v5927)
  t397 = extract<63:56>(v5964)
  t398 = extract<55:48>(v5964)
  t399 = extract<47:40>(v5964)
  t400 = extract<39:32>(v5964)
  t401 = extract<31:24>(v5964)
  t402 = extract<23:16>(v5964)
  t403 = extract<15:8>(v5964)
  t404 = extract<63:56>(v5983)
  t405 = extract<55:48>(v5983)
  t406 = extract<47:40>(v5983)
  t407 = extract<39:32>(v5983)
  t408 = extract<31:24>(v5983)
  t409 = extract<23:16>(v5983)
  t410 = extract<15:8>(v5983)
  t411 = extract<63:56>(v6113)
  t412 = extract<55:48>(v6113)
  t413 = extract<47:40>(v6113)
  t414 = extract<39:32>(v6113)
  t415 = extract<31:24>(v6113)
  t416 = extract<23:16>(v6113)
  t417 = extract<15:8>(v6113)
  t418 = extract<63:56>(v6109)
  t419 = extract<55:48>(v6109)
  t420 = extract<47:40>(v6109)
  t421 = extract<39:32>(v6109)
  t422 = extract<31:24>(v6109)
  t423 = extract<23:16>(v6109)
  t424 = extract<15:8>(v6109)
  t425 = extract<63:56>(v6167)
  t426 = extract<55:48>(v6167)
  t427 = extract<47:40>(v6167)
  t428 = extract<39:32>(v6167)
  t429 = extract<31:24>(v6167)
  t430 = extract<23:16>(v6167)
  t431 = extract<15:8>(v6167)
  t432 = extract<63:56>(v6204)
  t433 = extract<55:48>(v6204)
  t434 = extract<47:40>(v6204)
  t435 = extract<39:32>(v6204)
  t436 = extract<31:24>(v6204)
  t437 = extract<23:16>(v6204)
  t438 = extract<15:8>(v6204)
  t439 = extract<63:56>(v6235)
  t440 = extract<55:48>(v6235)
  t441 = extract<47:40>(v6235)
  t442 = extract<39:32>(v6235)
  t443 = extract<31:24>(v6235)
  t444 = extract<23:16>(v6235)
  t445 = extract<15:8>(v6235)
  t446 = extract<63:56>(v6270)
  t447 = extract<55:48>(v6270)
  t448 = extract<47:40>(v6270)
  t449 = extract<39:32>(v6270)
  t450 = extract<31:24>(v6270)
  t451 = extract<23:16>(v6270)
  t452 = extract<15:8>(v6270)
  t453 = extract<63:56>(v6289)
  t454 = extract<55:48>(v6289)
  t455 = extract<47:40>(v6289)
  t456 = extract<39:32>(v6289)
  t457 = extract<31:24>(v6289)
  t458 = extract<23:16>(v6289)
  t459 = extract<15:8>(v6289)
  t460 = extract<63:56>(v6434)
  t461 = extract<55:48>(v6434)
  t462 = extract<47:40>(v6434)
  t463 = extract<39:32>(v6434)
  t464 = extract<31:24>(v6434)
  t465 = extract<23:16>(v6434)
  t466 = extract<15:8>(v6434)
  t467 = extract<7:0>(v6642)
  t468 = (0x2 * extract<7:0>(v6642))
  t469 = (0x3 * extract<7:0>(v6642))
  t470 = (0x4 * extract<7:0>(v6642))
  t471 = (0x5 * extract<7:0>(v6642))
  t472 = (0x6 * extract<7:0>(v6642))
  t473 = (0x7 * extract<7:0>(v6642))
  t474 = (0x8 * extract<7:0>(v6642))
  t475 = (0x9 * extract<7:0>(v6642))
  t476 = (0xa * extract<7:0>(v6642))
  t477 = (0xb * extract<7:0>(v6642))
  t478 = (0xc * extract<7:0>(v6642))
  t479 = (0xd * extract<7:0>(v6642))
  t480 = (0xe * extract<7:0>(v6642))
  t481 = (0xf * extract<7:0>(v6642))
  t482 = (0x10 * extract<7:0>(v6642))
  t483 = (0x11 * extract<7:0>(v6642))
  t484 = (0x12 * extract<7:0>(v6642))
  t485 = (0x13 * extract<7:0>(v6642))
  t486 = (0x14 * extract<7:0>(v6642))
  t487 = (0x15 * extract<7:0>(v6642))
  t488 = (0x16 * extract<7:0>(v6642))
  t489 = (0x17 * extract<7:0>(v6642))
  t490 = (0x18 * extract<7:0>(v6642))
  t491 = (0x19 * extract<7:0>(v6642))
  t492 = (0x1a * extract<7:0>(v6642))
  t493 = (0x1b * extract<7:0>(v6642))
  t494 = (0x1c * extract<7:0>(v6642))
  t495 = (0x1d * extract<7:0>(v6642))
  t496 = (0x1e * extract<7:0>(v6642))
  t497 = (0x1f * extract<7:0>(v6642))
  t498 = (0x20 * extract<7:0>(v6642))
  t499 = (0x21 * extract<7:0>(v6642))
  t500 = (0x22 * extract<7:0>(v6642))
  t501 = (0x23 * extract<7:0>(v6642))
  t502 = (0x24 * extract<7:0>(v6642))
  t503 = (0x25 * extract<7:0>(v6642))
  t504 = (0x26 * extract<7:0>(v6642))
  t505 = (0x27 * extract<7:0>(v6642))
  t506 = (0x28 * extract<7:0>(v6642))
  t507 = (0x29 * extract<7:0>(v6642))
  t508 = (0x2a * extract<7:0>(v6642))
  t509 = (0x2b * extract<7:0>(v6642))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401bcfed: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14096c343: mov rbp, rsp
    rbp = v2770;

    // 0x14096c34d: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14096c355: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x14096c35d: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14096c3df: sub rdi, rsi
    rdi = v2919;

    // 0x14096c3f9: add r8, rsi
    r8 = v2957;

    // 0x14096c3fc: add r8, rcx
    r8 = v2965;

    // 0x14096c403: mov rsi, r11
    rsi = v2794;

    // 0x14096c41f: mov r10, r9
    r10 = v2796;

    // 0x14096c439: add r8, rax
    r8 = v3041;

    // 0x14096c43c: add rsi, r8
    rsi = v3063;

    // 0x14096c463: mov r8, rsi
    r8 = v3071;

    // 0x14096c46a: mov rdi, rsi
    rdi = v3071;

    // 0x14096c4ac: mov r14, rsi
    r14 = v3071;

    // 0x14096c4bd: mov rdx, r12
    rdx = v2673;

    // 0x14096c4fe: mov rcx, qword ptr [rdx + 0xc0]
    rcx = v2390;

    // 0x14096c50e: mov r9, qword ptr [rdx + 0x158]
    r9 = v2059;

    // 0x14096c540: mov rbx, r10
    rbx = v3017;

    // 0x14096c54c: mov r14, rsi
    r14 = v3453;

    // 0x14096c560: mov r8, r9
    r8 = v3411;

    // 0x14096c563: xor r8, rsi
    r8 = t1;

    // 0x14096c566: imul r8, rsi
    r8 = t2;

    // 0x14096c56a: mov rcx, r8
    rcx = v3511;

    // 0x14096c56d: shr rcx, 0x3c
    rcx = t3;

    // 0x14096c571: mov rdi, r8
    rdi = v3511;

    // 0x14096c574: shr rdi, 0x20
    rdi = t4;

    // 0x14096c578: shr rdi, cl
    rdi = t5;

    // 0x14096c588: xor rdi, r8
    rdi = t6;

    // 0x14096c58b: imul rdi, rsi
    rdi = t7;

    // 0x14096c599: mov rsi, r9
    rsi = v3411;

    // 0x14096c59c: xor rsi, rax
    rsi = t8;

    // 0x14096c59f: imul rsi, rax
    rsi = t9;

    // 0x14096c5a3: mov rcx, rsi
    rcx = v3572;

    // 0x14096c5a6: shr rcx, 0x3c
    rcx = t10;

    // 0x14096c5aa: mov r15, rsi
    r15 = v3572;

    // 0x14096c5ad: shr r15, 0x20
    r15 = t11;

    // 0x14096c5b1: shr r15, cl
    r15 = t12;

    // 0x14096c5be: mov r12, r9
    r12 = v3411;

    // 0x14096c5c1: xor r9, r8
    r9 = t13;

    // 0x14096c5c4: imul r9, r8
    r9 = t14;

    // 0x14096c5c8: mov rcx, r9
    rcx = v3612;

    // 0x14096c5cb: shr rcx, 0x3c
    rcx = t15;

    // 0x14096c5cf: mov r11, r9
    r11 = v3612;

    // 0x14096c5d2: shr r11, 0x20
    r11 = t16;

    // 0x14096c5d6: shr r11, cl
    r11 = t17;

    // 0x14096c5d9: xor r15, rsi
    r15 = t18;

    // 0x14096c5dc: imul r15, rax
    r15 = t19;

    // 0x14096c5e0: xor r11, r9
    r11 = t20;

    // 0x14096c5e3: imul r11, r8
    r11 = t21;

    // 0x14096c5e7: xor r11, rdi
    r11 = t22;

    // 0x14096c5f4: xor r8, r11
    r8 = t23;

    // 0x14096c601: mov rsi, r12
    rsi = v3603;

    // 0x14096c60b: xor rsi, rax
    rsi = t24;

    // 0x14096c60e: imul rsi, rax
    rsi = t25;

    // 0x14096c612: mov rcx, rsi
    rcx = v3701;

    // 0x14096c615: shr rcx, 0x3c
    rcx = t26;

    // 0x14096c619: mov r9, rsi
    r9 = v3701;

    // 0x14096c61c: shr r9, 0x20
    r9 = t27;

    // 0x14096c620: shr r9, cl
    r9 = t28;

    // 0x14096c623: xor r9, rsi
    r9 = t29;

    // 0x14096c626: imul r9, rax
    r9 = t30;

    // 0x14096c62a: xor r9, rdi
    r9 = t31;

    // 0x14096c637: xor rcx, r9
    rcx = t32;

    // 0x14096c63e: add r10, r14
    r10 = v3487;

    // 0x14096c655: mov r14, rbx
    r14 = v3462;

    // 0x14096c669: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x14096c66d: add rax, rsi
    rax = v3812;

    // 0x14096c674: mov rax, qword ptr [rdx + 0x170]
    rax = v2049;

    // 0x14096c67f: add rax, rsi
    rax = v3833;

    // 0x14096c689: xor r15, rdi
    r15 = t33;

    // 0x14096c69a: add rsi, r15
    rsi = t34;

    // 0x14096c69f: or rcx, r8
    rcx = t35;

    // 0x14096c6a2: sete al
    rax = t36;

    // 0x14096c6af: mov r9, r12
    r9 = v3603;

    // 0x14096c6b2: xor r9, r8
    r9 = t37;

    // 0x14096c6b5: imul r9, r8
    r9 = t38;

    // 0x14096c6b9: mov rcx, r9
    rcx = v3920;

    // 0x14096c6bc: shr rcx, 0x3c
    rcx = t39;

    // 0x14096c6c0: mov r11, r9
    r11 = v3920;

    // 0x14096c6c3: shr r11, 0x20
    r11 = t40;

    // 0x14096c6c7: shr r11, cl
    r11 = t41;

    // 0x14096c6ca: xor r11, r9
    r11 = t42;

    // 0x14096c6cd: imul r11, r8
    r11 = t43;

    // 0x14096c6d1: xor r11, rdi
    r11 = t44;

    // 0x14096c6e3: sete dil
    rdi = t45;

    // 0x14096c6e7: mov r11, rdi
    r11 = v3984;

    // 0x14096c6ea: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2054;

    // 0x14096c6f8: mov r9, rcx
    r9 = v3988;

    // 0x14096c6fb: mov rbx, rcx
    rbx = v3988;

    // 0x14096c6fe: xor r9, r8
    r9 = t46;

    // 0x14096c701: imul r9, r8
    r9 = t47;

    // 0x14096c705: mov rcx, r9
    rcx = v4003;

    // 0x14096c708: shr rcx, 0x3c
    rcx = t48;

    // 0x14096c70c: mov rdi, r9
    rdi = v4003;

    // 0x14096c70f: shr rdi, 0x20
    rdi = t49;

    // 0x14096c713: shr rdi, cl
    rdi = t50;

    // 0x14096c716: and r11d, eax
    r11 = t51;

    // 0x14096c71d: xor rdi, r9
    rdi = t52;

    // 0x14096c720: imul rdi, r8
    rdi = t53;

    // 0x14096c72e: mov r8, rbx
    r8 = v3994;

    // 0x14096c731: xor r8, rax
    r8 = t54;

    // 0x14096c734: imul r8, rax
    r8 = t55;

    // 0x14096c738: mov rcx, r8
    rcx = v4073;

    // 0x14096c73b: shr rcx, 0x3c
    rcx = t56;

    // 0x14096c73f: mov r9, r8
    r9 = v4073;

    // 0x14096c742: shr r9, 0x20
    r9 = t57;

    // 0x14096c746: shr r9, cl
    r9 = t58;

    // 0x14096c749: xor r9, r8
    r9 = t59;

    // 0x14096c74c: imul r9, rax
    r9 = t60;

    // 0x14096c750: imul rsi, r11
    rsi = t61;

    // 0x14096c757: mov r12, r14
    r12 = v3789;

    // 0x14096c76b: sub rax, rsi
    rax = t62;

    // 0x14096c772: xor r9, rdi
    r9 = t63;

    // 0x14096c781: xor r8, r9
    r8 = t64;

    // 0x14096c784: setne cl
    rcx = t65;

    // 0x14096c795: mov r11, rbx
    r11 = v3994;

    // 0x14096c798: xor r11, r9
    r11 = t66;

    // 0x14096c79b: imul r11, r9
    r11 = t67;

    // 0x14096c79f: mov rcx, r11
    rcx = v4200;

    // 0x14096c7a2: shr rcx, 0x3c
    rcx = t68;

    // 0x14096c7a6: mov r14, r11
    r14 = v4200;

    // 0x14096c7a9: shr r14, 0x20
    r14 = t69;

    // 0x14096c7ad: shr r14, cl
    r14 = t70;

    // 0x14096c7b0: xor r14, r11
    r14 = t71;

    // 0x14096c7b3: imul r14, r9
    r14 = t72;

    // 0x14096c7b7: xor r14, rdi
    r14 = t73;

    // 0x14096c7c6: xor r11, r14
    r11 = t74;

    // 0x14096c7c9: setne cl
    rcx = t75;

    // 0x14096c7da: mov r14, rbx
    r14 = v3994;

    // 0x14096c7e4: xor r14, rdx
    r14 = t76;

    // 0x14096c7e7: imul r14, rdx
    r14 = t77;

    // 0x14096c7eb: mov rcx, r14
    rcx = v4298;

    // 0x14096c7ee: shr rcx, 0x3c
    rcx = t78;

    // 0x14096c7f2: mov r15, r14
    r15 = v4298;

    // 0x14096c7f5: shr r15, 0x20
    r15 = t79;

    // 0x14096c7f9: shr r15, cl
    r15 = t80;

    // 0x14096c7fc: xor r15, r14
    r15 = t81;

    // 0x14096c7ff: imul r15, rdx
    r15 = t82;

    // 0x14096c803: xor r15, rdi
    r15 = t83;

    // 0x14096c813: xor rcx, r15
    rcx = t84;

    // 0x14096c816: setne r9b
    r9 = t85;

    // 0x14096c821: or r11, r8
    r11 = t86;

    // 0x14096c827: or r11, rcx
    r11 = t87;

    // 0x14096c82a: sete r8b
    r8 = t88;

    // 0x14096c82e: mov r14, r8
    r14 = v4395;

    // 0x14096c83b: mov r11, rbx
    r11 = v3994;

    // 0x14096c83e: xor r11, r8
    r11 = t89;

    // 0x14096c841: imul r11, r8
    r11 = t90;

    // 0x14096c845: mov rcx, r11
    rcx = v4410;

    // 0x14096c848: shr rcx, 0x3c
    rcx = t91;

    // 0x14096c84c: mov r9, r11
    r9 = v4410;

    // 0x14096c84f: shr r9, 0x20
    r9 = t92;

    // 0x14096c853: shr r9, cl
    r9 = t93;

    // 0x14096c860: xor r9, r11
    r9 = t94;

    // 0x14096c863: imul r9, r8
    r9 = t95;

    // 0x14096c867: xor r9, rdi
    r9 = t96;

    // 0x14096c871: add rax, rsi
    rax = v4113;

    // 0x14096c874: mov rcx, r9
    rcx = v4468;

    // 0x14096c877: sub rcx, rax
    rcx = t97;

    // 0x14096c884: add rbx, rcx
    rbx = t98;

    // 0x14096c88b: add rbx, rax
    rbx = v4486;

    // 0x14096c898: mov r13, qword ptr [rbp - 0x58]
    r13 = v2794;

    // 0x14096c89c: mov rsi, r13
    rsi = v4528;

    // 0x14096c89f: xor rsi, rax
    rsi = v4526;

    // 0x14096c8a6: mov rcx, rsi
    rcx = v4539;

    // 0x14096c8ad: mov rdx, rsi
    rdx = v4539;

    // 0x14096c8c4: mov r11, r13
    r11 = v4528;

    // 0x14096c8c7: xor r11, r8
    r11 = v4575;

    // 0x14096c8ce: mov rcx, r11
    rcx = v4586;

    // 0x14096c8d5: mov rsi, r11
    rsi = v4586;

    // 0x14096c8f7: mov r8, r13
    r8 = v4528;

    // 0x14096c8fa: xor r8, rax
    r8 = v4637;

    // 0x14096c901: mov rcx, r8
    rcx = v4648;

    // 0x14096c908: mov r11, r8
    r11 = v4648;

    // 0x14096c936: mov r14, qword ptr [rbp - 0x18]
    r14 = v2904;

    // 0x14096c93d: mov r8, r12
    r8 = v4119;

    // 0x14096c94d: sub r9, rbx
    r9 = t99;

    // 0x14096c970: mov r12, r13
    r12 = v4528;

    // 0x14096c973: mov rdi, r13
    rdi = v4528;

    // 0x14096c976: xor r12, r11
    r12 = v4762;

    // 0x14096c97d: mov rcx, r12
    rcx = v4775;

    // 0x14096c984: mov r13, r12
    r13 = v4775;

    // 0x14096c98e: mov rax, qword ptr [rbp - 0x60]
    rax = v3280;

    // 0x14096c992: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14096c999: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14096c9a1: mov r15, qword ptr [rax + 0x88]
    r15 = v2058;

    // 0x14096c9a8: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x14096c9c0: mov rax, qword ptr [rbp - 8]
    rax = v2973;

    // 0x14096ca01: xor rdi, rsi
    rdi = v4921;

    // 0x14096ca08: mov rcx, rdi
    rcx = v4930;

    // 0x14096ca0f: mov r11, rdi
    r11 = v4930;

    // 0x14096ca23: sub r11, rbx
    r11 = t100;

    // 0x14096ca26: mov r14, r9
    r14 = v4749;

    // 0x14096ca29: sub r11, r9
    r11 = v4977;

    // 0x14096ca36: add rdx, r11
    rdx = t101;

    // 0x14096ca63: mov rax, qword ptr [rbp - 0x48]
    rax = v4819;

    // 0x14096ca67: mov r12, rax
    r12 = v5048;

    // 0x14096ca6a: xor r12, r11
    r12 = t102;

    // 0x14096ca6d: imul r12, r11
    r12 = t103;

    // 0x14096ca71: mov rcx, r12
    rcx = v5059;

    // 0x14096ca74: shr rcx, 0x3c
    rcx = t104;

    // 0x14096ca78: mov rsi, r12
    rsi = v5059;

    // 0x14096ca7b: shr rsi, 0x20
    rsi = t105;

    // 0x14096ca7f: shr rsi, cl
    rsi = t106;

    // 0x14096ca8c: mov r10, rax
    r10 = v5048;

    // 0x14096ca8f: mov rdi, rax
    rdi = v5048;

    // 0x14096ca92: xor r10, r13
    r10 = t107;

    // 0x14096ca95: imul r10, r13
    r10 = t108;

    // 0x14096ca99: mov rcx, r10
    rcx = v5101;

    // 0x14096ca9c: shr rcx, 0x3c
    rcx = t109;

    // 0x14096caa0: mov rax, r10
    rax = v5101;

    // 0x14096caa3: shr rax, 0x20
    rax = t110;

    // 0x14096caa7: shr rax, cl
    rax = t111;

    // 0x14096caaa: xor rsi, r12
    rsi = t112;

    // 0x14096caad: imul rsi, r11
    rsi = t113;

    // 0x14096cab1: xor rax, r10
    rax = t114;

    // 0x14096cab4: imul rax, r13
    rax = t115;

    // 0x14096cab8: xor rsi, rax
    rsi = t116;

    // 0x14096cac5: xor r10, rsi
    r10 = t117;

    // 0x14096cad2: mov r11, rdi
    r11 = v5092;

    // 0x14096cad5: xor r11, rsi
    r11 = t118;

    // 0x14096cad8: imul r11, rsi
    r11 = t119;

    // 0x14096cadc: mov rcx, r11
    rcx = v5179;

    // 0x14096cadf: shr rcx, 0x3c
    rcx = t120;

    // 0x14096cae3: mov r12, r11
    r12 = v5179;

    // 0x14096cae6: shr r12, 0x20
    r12 = t121;

    // 0x14096caea: shr r12, cl
    r12 = t122;

    // 0x14096caed: xor r12, r11
    r12 = t123;

    // 0x14096caf0: imul r12, rsi
    r12 = t124;

    // 0x14096caf4: xor r12, rax
    r12 = t125;

    // 0x14096cb01: xor rsi, r12
    rsi = t126;

    // 0x14096cb04: or rsi, r10
    rsi = t127;

    // 0x14096cb07: mov r10, rdi
    r10 = v5092;

    // 0x14096cb14: xor r10, r9
    r10 = t128;

    // 0x14096cb17: imul r10, r9
    r10 = t129;

    // 0x14096cb1b: mov rcx, r10
    rcx = v5253;

    // 0x14096cb1e: shr rcx, 0x3c
    rcx = t130;

    // 0x14096cb22: mov r11, r10
    r11 = v5253;

    // 0x14096cb25: shr r11, 0x20
    r11 = t131;

    // 0x14096cb29: shr r11, cl
    r11 = t132;

    // 0x14096cb2c: xor r11, r10
    r11 = t133;

    // 0x14096cb2f: imul r11, r9
    r11 = t134;

    // 0x14096cb33: xor r11, rax
    r11 = t135;

    // 0x14096cb40: xor rcx, r11
    rcx = t136;

    // 0x14096cb59: add r9, rbx
    r9 = v4518;

    // 0x14096cb66: sub r13, r9
    r13 = t137;

    // 0x14096cb70: or rcx, rsi
    rcx = t138;

    // 0x14096cb73: sete r8b
    r8 = t139;

    // 0x14096cb81: mov r10, rdi
    r10 = v5092;

    // 0x14096cb84: xor r10, rsi
    r10 = t140;

    // 0x14096cb87: imul r10, rsi
    r10 = t141;

    // 0x14096cb8b: mov rcx, r10
    rcx = v5384;

    // 0x14096cb8e: shr rcx, 0x3c
    rcx = t142;

    // 0x14096cb92: mov rdi, r10
    rdi = v5384;

    // 0x14096cb95: shr rdi, 0x20
    rdi = t143;

    // 0x14096cb99: shr rdi, cl
    rdi = t144;

    // 0x14096cba3: xor rdi, r10
    rdi = t145;

    // 0x14096cba6: imul rdi, rsi
    rdi = t146;

    // 0x14096cbaa: xor rdi, rax
    rdi = t147;

    // 0x14096cbb4: mov rax, rdi
    rax = v5442;

    // 0x14096cbb7: sub rax, rbx
    rax = t148;

    // 0x14096cbba: sub rax, r14
    rax = v5462;

    // 0x14096cbbd: sub rax, rdx
    rax = v5470;

    // 0x14096cbc0: sub rax, r13
    rax = v5478;

    // 0x14096cbcd: add rcx, rax
    rcx = t149;

    // 0x14096cbd0: add r9, qword ptr [rbp - 0x38]
    r9 = t150;

    // 0x14096cbd4: add r9, r13
    r9 = v5504;

    // 0x14096cbe1: add rax, r9
    rax = t151;

    // 0x14096cbe8: add rax, rcx
    rax = v5522;

    // 0x14096cbf9: mov rax, r15
    rax = v4832;

    // 0x14096cbfc: and rax, rdi
    rax = t152;

    // 0x14096cbff: add rax, rax
    rax = t153;

    // 0x14096cc02: add rdi, r15
    rdi = t154;

    // 0x14096cc05: mov rcx, rdi
    rcx = v5572;

    // 0x14096cc08: sub rdi, rax
    rdi = t155;

    // 0x14096cc15: mov rsi, r15
    rsi = v4832;

    // 0x14096cc18: and rsi, rax
    rsi = t156;

    // 0x14096cc1b: and rcx, rax
    rcx = t157;

    // 0x14096cc1e: and rdi, rax
    rdi = t158;

    // 0x14096cc21: mov r12, qword ptr [rbp - 0x50]
    r12 = v4033;

    // 0x14096cc25: mov rax, r12
    rax = v5615;

    // 0x14096cc28: imul rax, qword ptr [rbp - 0x70]
    rax = t159;

    // 0x14096cc31: mov rax, r15
    rax = v4832;

    // 0x14096cc34: shr rax, 0x2a
    rax = t160;

    // 0x14096cc38: shr r15, 0x29
    r15 = t161;

    // 0x14096cc3c: and r15d, 0x360b38
    r15 = t162;

    // 0x14096cc48: seta bl
    rbx = t163;

    // 0x14096cc4b: or ebx, r15d
    rbx = t164;

    // 0x14096cc51: adc eax, 0
    rax = t165;

    // 0x14096cc54: sub eax, ebx
    rax = t166;

    // 0x14096cc56: add rdi, qword ptr [rbp - 0x28]
    rdi = v5608;

    // 0x14096cc5a: add eax, 0x1b059c
    rax = t167;

    // 0x14096cc5f: shl rax, 0x2a
    rax = t168;

    // 0x14096cc63: add rdi, rax
    rdi = t169;

    // 0x14096cc66: mov rax, qword ptr [rbp - 0xa0]
    rax = v4361;

    // 0x14096cc6d: or rax, qword ptr [rbp - 0x20]
    rax = t170;

    // 0x14096cc71: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4176;

    // 0x14096cc75: or rcx, rax
    rcx = t171;

    // 0x14096cc78: or rcx, qword ptr [rbp - 0x30]
    rcx = t172;

    // 0x14096cc80: mov r15, qword ptr [rbp - 0x40]
    r15 = v3865;

    // 0x14096cc84: mov rax, qword ptr [rbp - 0xb0]
    rax = v4468;

    // 0x14096cc8b: sub rax, r15
    rax = t173;

    // 0x14096cc98: add rsi, rax
    rsi = t174;

    // 0x14096cca5: imul r8, r12
    r8 = t175;

    // 0x14096ccb3: add rax, r8
    rax = t176;

    // 0x14096ccbf: sub r8, rax
    r8 = v5801;

    // 0x14096cccc: add r14, r8
    r14 = t177;

    // 0x14096cccf: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4439;

    // 0x14096ccda: sub r8, r14
    r8 = v5830;

    // 0x14096cce7: add rbx, r8
    rbx = t178;

    // 0x14096ccea: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4736;

    // 0x14096ccf5: sub r8, rbx
    r8 = v5854;

    // 0x14096cd02: add r11, r8
    r11 = t179;

    // 0x14096cd05: mov rax, qword ptr [rbp - 0x98]
    rax = v4903;

    // 0x14096cd10: or rax, qword ptr [rbp - 8]
    rax = v5413;

    // 0x14096cd14: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5320;

    // 0x14096cd18: mov r9, qword ptr [rbp - 0x10]
    r9 = v5759;

    // 0x14096cd1c: or r9, rcx
    r9 = v5911;

    // 0x14096cd1f: or r9, rax
    r9 = v5913;

    // 0x14096cd22: or r9, rdx
    r9 = v5920;

    // 0x14096cd29: mov r9, rdx
    r9 = v5872;

    // 0x14096cd34: mov rdx, r15
    rdx = v5777;

    // 0x14096cd37: add rdx, qword ptr [rbp - 0x38]
    rdx = t180;

    // 0x14096cd3f: add rdx, rsi
    rdx = v5964;

    // 0x14096cd50: sub r13, rdx
    r13 = t181;

    // 0x14096cd57: or r9, rcx
    r9 = v5909;

    // 0x14096cd5a: or r9, r10
    r9 = v5848;

    // 0x14096cd5d: or r9, rax
    r9 = v5902;

    // 0x14096cd71: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5619;

    // 0x14096cd75: sub rdi, rsi
    rdi = t182;

    // 0x14096cd78: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4121;

    // 0x14096cd80: mov rax, qword ptr [rbp - 0x70]
    rax = v3814;

    // 0x14096cd84: sub rax, rsi
    rax = t183;

    // 0x14096cd87: sub rax, rdi
    rax = v6065;

    // 0x14096cd8a: add rsi, rcx
    rsi = v6047;

    // 0x14096cd8d: add rsi, rdi
    rsi = v6081;

    // 0x14096cd94: add rsi, rax
    rsi = v6089;

    // 0x14096cd97: mov rdi, rsi
    rdi = v6101;

    // 0x14096cd9a: mov rax, qword ptr [rbp - 0x60]
    rax = v3280;

    // 0x14096cd9e: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5534;

    // 0x14096cda9: or rdx, r12
    rdx = v5615;

    // 0x14096cdac: or rdx, r9
    rdx = v6137;

    // 0x14096cdaf: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4819;

    // 0x14096cdb3: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4834;

    // 0x14096cdba: sub rdi, r9
    rdi = t184;

    // 0x14096cdbd: imul rdi, rdx
    rdi = t185;

    // 0x14096cdc1: add rdi, r9
    rdi = t186;

    // 0x14096cdd2: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5927;

    // 0x14096cdd6: imul r9, rdi
    r9 = t187;

    // 0x14096cde4: add r15, r9
    r15 = t188;

    // 0x14096cde7: imul r15, qword ptr [rbp - 0xc8]
    r15 = t189;

    // 0x14096cdf3: mov r9, qword ptr [rbp - 0x58]
    r9 = v2794;

    // 0x14096cdf7: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3453;

    // 0x14096ce01: imul r9, rdx
    r9 = t190;

    // 0x14096ce05: add r9, r15
    r9 = t191;

    // 0x14096ce19: imul r9, rdi
    r9 = t192;

    // 0x14096ce27: add r15, r9
    r15 = t193;

    // 0x14096ce2a: imul r15, qword ptr [rbp - 0xd8]
    r15 = t194;

    // 0x14096ce39: imul rdx, qword ptr [rbp - 0xe8]
    rdx = t195;

    // 0x14096ce41: add rdx, rcx
    rdx = v6285;

    // 0x14096ce4b: mov r12, rax
    r12 = v6111;

    // 0x14096ce58: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3391;

    // 0x14096ce62: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5320;

    // 0x14096ce6a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5442;

    // 0x14096ce71: add rcx, r15
    rcx = t196;

    // 0x14096ce74: sub rcx, rax
    rcx = v6330;

    // 0x14096ce81: add rdx, rcx
    rdx = t197;

    // 0x14096ce84: mov rcx, qword ptr [rbp - 8]
    rcx = v5413;

    // 0x14096ce8c: or rcx, rdi
    rcx = v6322;

    // 0x14096cea0: sub r9, qword ptr [rbp - 0x40]
    r9 = t198;

    // 0x14096cea4: sub r9, qword ptr [rbp - 0x20]
    r9 = v6378;

    // 0x14096cea8: sub r9, r13
    r9 = v6386;

    // 0x14096ceb5: add r10, r9
    r10 = t199;

    // 0x14096ceb8: add r13, qword ptr [rbp - 0x28]
    r13 = v5983;

    // 0x14096cec6: add r9, r13
    r9 = t200;

    // 0x14096cecd: add r9, r10
    r9 = v6422;

    // 0x14096ced8: add rax, qword ptr [rbp - 0x38]
    rax = v4806;

    // 0x14096cee9: add r9, rdx
    r9 = v6463;

    // 0x14096cefe: imul rax, qword ptr [rbp - 0x50]
    rax = t201;

    // 0x14096cf03: sub r8, r11
    r8 = v5878;

    // 0x14096cf10: add rdx, r8
    rdx = t202;

    // 0x14096cf17: add rax, r15
    rax = t203;

    // 0x14096cf1a: add rax, qword ptr [rbp - 0x30]
    rax = v6518;

    // 0x14096cf1e: add rax, r14
    rax = v6526;

    // 0x14096cf21: add rax, rbx
    rax = v6534;

    // 0x14096cf24: add rax, r11
    rax = v6542;

    // 0x14096cf27: add rax, rdx
    rax = v6550;

    // 0x14096cf34: add rcx, rax
    rcx = t204;

    // 0x14096cf37: add rcx, rsi
    rcx = t205;

    // 0x14096cf41: pop rbp
    rbp = v2057;

    // 0x14046bc33: mov rsp, r12
    rsp = v6308;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6109;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6167;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6204;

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
    rax = v6235;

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
    rdi = v6270;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6289;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046bc43: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t206;
    *(uint8_t*)0x7fff001fee4e = t207;
    *(uint8_t*)0x7fff001fee4d = t208;
    *(uint8_t*)0x7fff001fee4c = t209;
    *(uint8_t*)0x7fff001fee4b = t210;
    *(uint8_t*)0x7fff001fee4a = t211;
    *(uint8_t*)0x7fff001fee49 = t212;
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
    *(uint8_t*)0x7fff001fee77 = t213;
    *(uint8_t*)0x7fff001fee76 = t214;
    *(uint8_t*)0x7fff001fee75 = t215;
    *(uint8_t*)0x7fff001fee74 = t216;
    *(uint8_t*)0x7fff001fee73 = t217;
    *(uint8_t*)0x7fff001fee72 = t218;
    *(uint8_t*)0x7fff001fee71 = t219;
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
    *(uint8_t*)0x7fff001fee97 = t220;
    *(uint8_t*)0x7fff001fee96 = t221;
    *(uint8_t*)0x7fff001fee95 = t222;
    *(uint8_t*)0x7fff001fee94 = t223;
    *(uint8_t*)0x7fff001fee93 = t224;
    *(uint8_t*)0x7fff001fee92 = t225;
    *(uint8_t*)0x7fff001fee91 = t226;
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
    *(uint8_t*)0x7fff001feecf = t227;
    *(uint8_t*)0x7fff001feece = t228;
    *(uint8_t*)0x7fff001feecd = t229;
    *(uint8_t*)0x7fff001feecc = t230;
    *(uint8_t*)0x7fff001feecb = t231;
    *(uint8_t*)0x7fff001feeca = t232;
    *(uint8_t*)0x7fff001feec9 = t233;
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
    *(uint8_t*)0x7fff001fee27 = t234;
    *(uint8_t*)0x7fff001fee26 = t235;
    *(uint8_t*)0x7fff001fee25 = t236;
    *(uint8_t*)0x7fff001fee24 = t237;
    *(uint8_t*)0x7fff001fee23 = t238;
    *(uint8_t*)0x7fff001fee22 = t239;
    *(uint8_t*)0x7fff001fee21 = t240;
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
    *(uint8_t*)0x7fff001fef2f = t241;
    *(uint8_t*)0x7fff001fef2e = t242;
    *(uint8_t*)0x7fff001fef2d = t243;
    *(uint8_t*)0x7fff001fef2c = t244;
    *(uint8_t*)0x7fff001fef2b = t245;
    *(uint8_t*)0x7fff001fef2a = t246;
    *(uint8_t*)0x7fff001fef29 = t247;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t248;
    *(uint8_t*)0x7fff001fef3e = t249;
    *(uint8_t*)0x7fff001fef3d = t250;
    *(uint8_t*)0x7fff001fef3c = t251;
    *(uint8_t*)0x7fff001fef3b = t252;
    *(uint8_t*)0x7fff001fef3a = t253;
    *(uint8_t*)0x7fff001fef39 = t254;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t255;
    *(uint8_t*)0x7fff001fef46 = t256;
    *(uint8_t*)0x7fff001fef45 = t257;
    *(uint8_t*)0x7fff001fef44 = t258;
    *(uint8_t*)0x7fff001fef43 = t259;
    *(uint8_t*)0x7fff001fef42 = t260;
    *(uint8_t*)0x7fff001fef41 = t261;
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
    *(uint8_t*)0x7fff001fef67 = t262;
    *(uint8_t*)0x7fff001fef66 = t263;
    *(uint8_t*)0x7fff001fef65 = t264;
    *(uint8_t*)0x7fff001fef64 = t265;
    *(uint8_t*)0x7fff001fef63 = t266;
    *(uint8_t*)0x7fff001fef62 = t267;
    *(uint8_t*)0x7fff001fef61 = t268;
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
    *(uint8_t*)0x7fff001fef97 = t269;
    *(uint8_t*)0x7fff001fef96 = t270;
    *(uint8_t*)0x7fff001fef95 = t271;
    *(uint8_t*)0x7fff001fef94 = t272;
    *(uint8_t*)0x7fff001fef93 = t273;
    *(uint8_t*)0x7fff001fef92 = t274;
    *(uint8_t*)0x7fff001fef91 = t275;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t276;
    *(uint8_t*)0x7fff001fef9e = t277;
    *(uint8_t*)0x7fff001fef9d = t278;
    *(uint8_t*)0x7fff001fef9c = t279;
    *(uint8_t*)0x7fff001fef9b = t280;
    *(uint8_t*)0x7fff001fef9a = t281;
    *(uint8_t*)0x7fff001fef99 = t282;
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
    *(uint8_t*)0x7fff001fefb7 = t283;
    *(uint8_t*)0x7fff001fefb6 = t284;
    *(uint8_t*)0x7fff001fefb5 = t285;
    *(uint8_t*)0x7fff001fefb4 = t286;
    *(uint8_t*)0x7fff001fefb3 = t287;
    *(uint8_t*)0x7fff001fefb2 = t288;
    *(uint8_t*)0x7fff001fefb1 = t289;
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

    // 0x1403bf7d7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401bcffe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401bd00f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14096c342: push rbp
    *(uint8_t*)0x7fff001fee37 = t262;
    *(uint8_t*)0x7fff001fee36 = t263;
    *(uint8_t*)0x7fff001fee35 = t264;
    *(uint8_t*)0x7fff001fee34 = t265;
    *(uint8_t*)0x7fff001fee33 = t266;
    *(uint8_t*)0x7fff001fee32 = t267;
    *(uint8_t*)0x7fff001fee31 = t268;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14096c37e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd53d09860d74c1bf;

    // 0x14096c384: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2824;

    // 0x14096c395: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd53d09860d74c1c0;

    // 0x14096c3ca: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc6736e3694bde4c8;

    // 0x14096c3d1: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2904;

    // 0x14096c3ff: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2973;

    // 0x14096c406: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2794;

    // 0x14096c47a: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14096c483: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14096c4c3: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14096c4cd: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14096c4e5: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14096c4f4: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14096c505: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3391;

    // 0x14096c54f: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x84;
    *(uint8_t*)0x7fff001fed56 = 0x3e;
    *(uint8_t*)0x7fff001fed55 = 0x5;
    *(uint8_t*)0x7fff001fed54 = 0x99;
    *(uint8_t*)0x7fff001fed53 = 0x25;
    *(uint8_t*)0x7fff001fed52 = 0xcd;
    *(uint8_t*)0x7fff001fed51 = 0x80;
    *(uint64_t*)0x7fff001fed50 = v3453;

    // 0x14096c604: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = t290;
    *(uint8_t*)0x7fff001fed5e = t291;
    *(uint8_t*)0x7fff001fed5d = t292;
    *(uint8_t*)0x7fff001fed5c = t293;
    *(uint8_t*)0x7fff001fed5b = t294;
    *(uint8_t*)0x7fff001fed5a = t295;
    *(uint8_t*)0x7fff001fed59 = t296;
    *(uint64_t*)0x7fff001fed58 = v3603;

    // 0x14096c64e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x14;
    *(uint8_t*)0x7fff001fed66 = 0xf6;
    *(uint8_t*)0x7fff001fed65 = 0x6a;
    *(uint8_t*)0x7fff001fed64 = 0x25;
    *(uint8_t*)0x7fff001fed63 = 0x8c;
    *(uint8_t*)0x7fff001fed62 = 0x53;
    *(uint8_t*)0x7fff001fed61 = 0x44;
    *(uint64_t*)0x7fff001fed60 = v3771;

    // 0x14096c665: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3793;

    // 0x14096c670: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t297;
    *(uint8_t*)0x7fff001fedc6 = t298;
    *(uint8_t*)0x7fff001fedc5 = t299;
    *(uint8_t*)0x7fff001fedc4 = t300;
    *(uint8_t*)0x7fff001fedc3 = t301;
    *(uint8_t*)0x7fff001fedc2 = t302;
    *(uint8_t*)0x7fff001fedc1 = t303;
    *(uint64_t*)0x7fff001fedc0 = v3814;

    // 0x14096c67b: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v3280;

    // 0x14096c682: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t304;
    *(uint8_t*)0x7fff001fed4e = t305;
    *(uint8_t*)0x7fff001fed4d = t306;
    *(uint8_t*)0x7fff001fed4c = t307;
    *(uint8_t*)0x7fff001fed4b = t308;
    *(uint8_t*)0x7fff001fed4a = t309;
    *(uint8_t*)0x7fff001fed49 = t310;
    *(uint64_t*)0x7fff001fed48 = v3846;

    // 0x14096c68c: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t311;
    *(uint8_t*)0x7fff001fedf6 = t312;
    *(uint8_t*)0x7fff001fedf5 = t313;
    *(uint8_t*)0x7fff001fedf4 = t314;
    *(uint8_t*)0x7fff001fedf3 = t315;
    *(uint8_t*)0x7fff001fedf2 = t316;
    *(uint8_t*)0x7fff001fedf1 = t317;
    *(uint64_t*)0x7fff001fedf0 = v3865;

    // 0x14096c6e0: cmp r11, rcx
    *(bytes<0>*)<sym> = t318;

    // 0x14096c716: and r11d, eax
    *(bytes<0>*)<sym> = t319;

    // 0x14096c719: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t320;
    *(uint8_t*)0x7fff001fede6 = t321;
    *(uint8_t*)0x7fff001fede5 = t322;
    *(uint8_t*)0x7fff001fede4 = t323;
    *(uint8_t*)0x7fff001fede3 = t324;
    *(uint8_t*)0x7fff001fede2 = t325;
    *(uint8_t*)0x7fff001fede1 = t326;
    *(uint64_t*)0x7fff001fede0 = v4033;

    // 0x14096c75d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4121;

    // 0x14096c787: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4176;

    // 0x14096c7cc: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4263;

    // 0x14096c7dd: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t327;
    *(uint8_t*)0x7fff001fed6e = t328;
    *(uint8_t*)0x7fff001fed6d = t329;
    *(uint8_t*)0x7fff001fed6c = t330;
    *(uint8_t*)0x7fff001fed6b = t331;
    *(uint8_t*)0x7fff001fed6a = t332;
    *(uint8_t*)0x7fff001fed69 = t333;
    *(uint64_t*)0x7fff001fed68 = v3994;

    // 0x14096c81a: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4361;

    // 0x14096c859: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4439;

    // 0x14096c86a: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t334;
    *(uint8_t*)0x7fff001fed86 = t335;
    *(uint8_t*)0x7fff001fed85 = t336;
    *(uint8_t*)0x7fff001fed84 = t337;
    *(uint8_t*)0x7fff001fed83 = t338;
    *(uint8_t*)0x7fff001fed82 = t339;
    *(uint8_t*)0x7fff001fed81 = t340;
    *(uint64_t*)0x7fff001fed80 = v4468;

    // 0x14096c954: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4736;

    // 0x14096c995: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xaa;
    *(uint8_t*)0x7fff001fedfe = 0x90;
    *(uint8_t*)0x7fff001fedfd = 0xb7;
    *(uint8_t*)0x7fff001fedfc = 0x56;
    *(uint8_t*)0x7fff001fedfb = 0xb1;
    *(uint8_t*)0x7fff001fedfa = 0x26;
    *(uint8_t*)0x7fff001fedf9 = 0xb3;
    *(uint64_t*)0x7fff001fedf8 = v4806;

    // 0x14096c99d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t341;
    *(uint8_t*)0x7fff001fedee = t342;
    *(uint8_t*)0x7fff001feded = t343;
    *(uint8_t*)0x7fff001fedec = t344;
    *(uint8_t*)0x7fff001fedeb = t345;
    *(uint8_t*)0x7fff001fedea = t346;
    *(uint8_t*)0x7fff001fede9 = t347;
    *(uint64_t*)0x7fff001fede8 = v4819;

    // 0x14096c9af: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t348;
    *(uint8_t*)0x7fff001fed7e = t349;
    *(uint8_t*)0x7fff001fed7d = t350;
    *(uint8_t*)0x7fff001fed7c = t351;
    *(uint8_t*)0x7fff001fed7b = t352;
    *(uint8_t*)0x7fff001fed7a = t353;
    *(uint8_t*)0x7fff001fed79 = t354;
    *(uint64_t*)0x7fff001fed78 = v4834;

    // 0x14096c9c4: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001ff00f = 0x84;
    *(uint8_t*)0x7fff001ff00e = 0x3e;
    *(uint8_t*)0x7fff001ff00d = 0x5;
    *(uint8_t*)0x7fff001ff00c = 0x99;
    *(uint8_t*)0x7fff001ff00b = 0x25;
    *(uint8_t*)0x7fff001ff00a = 0xcd;
    *(uint8_t*)0x7fff001ff009 = 0x80;
    *(uint64_t*)0x7fff001ff008 = v3761;

    // 0x14096c9df: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xba93d4a13eb069a7;

    // 0x14096c9f0: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4903;

    // 0x14096ca49: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb5f71acc9d4bbcf0;

    // 0x14096ca4c: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x2;
    *(uint8_t*)0x7fff001feda6 = 0xcf;
    *(uint8_t*)0x7fff001feda5 = 0xcb;
    *(uint8_t*)0x7fff001feda4 = 0x36;
    *(uint8_t*)0x7fff001feda3 = 0x54;
    *(uint8_t*)0x7fff001feda2 = 0x53;
    *(uint8_t*)0x7fff001feda1 = 0x16;
    *(uint64_t*)0x7fff001feda0 = v4717;

    // 0x14096ca56: mov dword ptr [rbp - 8], eax
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x14096cb51: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5320;

    // 0x14096cb9f: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5413;

    // 0x14096cbad: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t355;
    *(uint8_t*)0x7fff001fedae = t356;
    *(uint8_t*)0x7fff001fedad = t357;
    *(uint8_t*)0x7fff001fedac = t358;
    *(uint8_t*)0x7fff001fedab = t359;
    *(uint8_t*)0x7fff001fedaa = t360;
    *(uint8_t*)0x7fff001feda9 = t361;
    *(uint64_t*)0x7fff001feda8 = v5442;

    // 0x14096cbeb: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t362;
    *(uint8_t*)0x7fff001fedb6 = t363;
    *(uint8_t*)0x7fff001fedb5 = t364;
    *(uint8_t*)0x7fff001fedb4 = t365;
    *(uint8_t*)0x7fff001fedb3 = t366;
    *(uint8_t*)0x7fff001fedb2 = t367;
    *(uint8_t*)0x7fff001fedb1 = t368;
    *(uint64_t*)0x7fff001fedb0 = v5534;

    // 0x14096cc2d: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t369;
    *(uint8_t*)0x7fff001fedbe = t370;
    *(uint8_t*)0x7fff001fedbd = t371;
    *(uint8_t*)0x7fff001fedbc = t372;
    *(uint8_t*)0x7fff001fedbb = t373;
    *(uint8_t*)0x7fff001fedba = t374;
    *(uint8_t*)0x7fff001fedb9 = t375;
    *(uint64_t*)0x7fff001fedb8 = v5619;

    // 0x14096cc3c: and r15d, 0x360b38
    *(bytes<0>*)<sym> = t376;

    // 0x14096cc45: cmp rdi, rcx
    *(bytes<0>*)<sym> = t377;

    // 0x14096cc4b: or ebx, r15d
    *(bytes<0>*)<sym> = t378;

    // 0x14096cc4e: cmp rcx, rsi
    *(bytes<0>*)<sym> = t379;

    // 0x14096cc51: adc eax, 0
    *(bytes<0>*)<sym> = t380;

    // 0x14096cc54: sub eax, ebx
    *(bytes<0>*)<sym> = t381;

    // 0x14096cc5a: add eax, 0x1b059c
    *(bytes<0>*)<sym> = t382;

    // 0x14096cc7c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t383;
    *(uint8_t*)0x7fff001fee26 = t384;
    *(uint8_t*)0x7fff001fee25 = t385;
    *(uint8_t*)0x7fff001fee24 = t386;
    *(uint8_t*)0x7fff001fee23 = t387;
    *(uint8_t*)0x7fff001fee22 = t388;
    *(uint8_t*)0x7fff001fee21 = t389;
    *(uint64_t*)0x7fff001fee20 = v5759;

    // 0x14096ccbb: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5815;

    // 0x14096cd25: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t390;
    *(uint8_t*)0x7fff001fee26 = t391;
    *(uint8_t*)0x7fff001fee25 = t392;
    *(uint8_t*)0x7fff001fee24 = t393;
    *(uint8_t*)0x7fff001fee23 = t394;
    *(uint8_t*)0x7fff001fee22 = t395;
    *(uint8_t*)0x7fff001fee21 = t396;
    *(uint64_t*)0x7fff001fee20 = v5927;

    // 0x14096cd30: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5947;

    // 0x14096cd3b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t397;
    *(uint8_t*)0x7fff001fedf6 = t398;
    *(uint8_t*)0x7fff001fedf5 = t399;
    *(uint8_t*)0x7fff001fedf4 = t400;
    *(uint8_t*)0x7fff001fedf3 = t401;
    *(uint8_t*)0x7fff001fedf2 = t402;
    *(uint8_t*)0x7fff001fedf1 = t403;
    *(uint64_t*)0x7fff001fedf0 = v5964;

    // 0x14096cd42: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t404;
    *(uint8_t*)0x7fff001fee0e = t405;
    *(uint8_t*)0x7fff001fee0d = t406;
    *(uint8_t*)0x7fff001fee0c = t407;
    *(uint8_t*)0x7fff001fee0b = t408;
    *(uint8_t*)0x7fff001fee0a = t409;
    *(uint8_t*)0x7fff001fee09 = t410;
    *(uint64_t*)0x7fff001fee08 = v5983;

    // 0x14096cda2: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = t411;
    *(uint8_t*)0x7fff001fee46 = t412;
    *(uint8_t*)0x7fff001fee45 = t413;
    *(uint8_t*)0x7fff001fee44 = t414;
    *(uint8_t*)0x7fff001fee43 = t415;
    *(uint8_t*)0x7fff001fee42 = t416;
    *(uint8_t*)0x7fff001fee41 = t417;
    *(uint64_t*)0x7fff001fee40 = v6113;

    // 0x14096cda5: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t418;
    *(uint8_t*)0x7fff001fee4e = t419;
    *(uint8_t*)0x7fff001fee4d = t420;
    *(uint8_t*)0x7fff001fee4c = t421;
    *(uint8_t*)0x7fff001fee4b = t422;
    *(uint8_t*)0x7fff001fee4a = t423;
    *(uint8_t*)0x7fff001fee49 = t424;
    *(uint64_t*)0x7fff001fee48 = v6109;

    // 0x14096cdc4: mov qword ptr [rax + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t425;
    *(uint8_t*)0x7fff001fee76 = t426;
    *(uint8_t*)0x7fff001fee75 = t427;
    *(uint8_t*)0x7fff001fee74 = t428;
    *(uint8_t*)0x7fff001fee73 = t429;
    *(uint8_t*)0x7fff001fee72 = t430;
    *(uint8_t*)0x7fff001fee71 = t431;
    *(uint64_t*)0x7fff001fee70 = v6167;

    // 0x14096cdef: mov qword ptr [rax + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t432;
    *(uint8_t*)0x7fff001fee96 = t433;
    *(uint8_t*)0x7fff001fee95 = t434;
    *(uint8_t*)0x7fff001fee94 = t435;
    *(uint8_t*)0x7fff001fee93 = t436;
    *(uint8_t*)0x7fff001fee92 = t437;
    *(uint8_t*)0x7fff001fee91 = t438;
    *(uint64_t*)0x7fff001fee90 = v6204;

    // 0x14096ce08: mov qword ptr [rax + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t439;
    *(uint8_t*)0x7fff001fef36 = t440;
    *(uint8_t*)0x7fff001fef35 = t441;
    *(uint8_t*)0x7fff001fef34 = t442;
    *(uint8_t*)0x7fff001fef33 = t443;
    *(uint8_t*)0x7fff001fef32 = t444;
    *(uint8_t*)0x7fff001fef31 = t445;
    *(uint64_t*)0x7fff001fef30 = v6235;

    // 0x14096ce32: mov qword ptr [rax + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t446;
    *(uint8_t*)0x7fff001fef9e = t447;
    *(uint8_t*)0x7fff001fef9d = t448;
    *(uint8_t*)0x7fff001fef9c = t449;
    *(uint8_t*)0x7fff001fef9b = t450;
    *(uint8_t*)0x7fff001fef9a = t451;
    *(uint8_t*)0x7fff001fef99 = t452;
    *(uint64_t*)0x7fff001fef98 = v6270;

    // 0x14096ce44: mov qword ptr [rax + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t453;
    *(uint8_t*)0x7fff001fefb6 = t454;
    *(uint8_t*)0x7fff001fefb5 = t455;
    *(uint8_t*)0x7fff001fefb4 = t456;
    *(uint8_t*)0x7fff001fefb3 = t457;
    *(uint8_t*)0x7fff001fefb2 = t458;
    *(uint8_t*)0x7fff001fefb1 = t459;
    *(uint64_t*)0x7fff001fefb0 = v6289;

    // 0x14096ced0: mov qword ptr [r12 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t460;
    *(uint8_t*)0x7fff001fefde = t461;
    *(uint8_t*)0x7fff001fefdd = t462;
    *(uint8_t*)0x7fff001fefdc = t463;
    *(uint8_t*)0x7fff001fefdb = t464;
    *(uint8_t*)0x7fff001fefda = t465;
    *(uint8_t*)0x7fff001fefd9 = t466;
    *(uint64_t*)0x7fff001fefd8 = v6434;

    // 0x14096ceec: mov qword ptr [r12 + 0x1a0], r9
    *(uint8_t*)0x7fff001fefe7 = 0xfd;
    *(uint8_t*)0x7fff001fefe6 = 0x5f;
    *(uint8_t*)0x7fff001fefe5 = 0xc0;
    *(uint8_t*)0x7fff001fefe4 = 0x7b;
    *(uint8_t*)0x7fff001fefe3 = 0x91;
    *(uint8_t*)0x7fff001fefe2 = 0xc8;
    *(uint8_t*)0x7fff001fefe1 = 0x2;
    *(uint64_t*)0x7fff001fefe0 = v6471;

    // 0x14046bc36: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xbc;
    *(uint64_t*)0x7fff001fee38 = 0x14046bc3b;

    // 0x14046bc43: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xbc;
    *(uint64_t*)0x7fff001feff8 = 0x14046bc47;

    // 0x843e059925cd8064: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t467;
    *(uint8_t*)0x843e059925cd8064 = t467;

    // 0x843e059925cd8066: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t468;
    *(uint8_t*)0x843e059925cd8064 = t468;

    // 0x843e059925cd8068: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t469;
    *(uint8_t*)0x843e059925cd8064 = t469;

    // 0x843e059925cd806a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t470;
    *(uint8_t*)0x843e059925cd8064 = t470;

    // 0x843e059925cd806c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t471;
    *(uint8_t*)0x843e059925cd8064 = t471;

    // 0x843e059925cd806e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t472;
    *(uint8_t*)0x843e059925cd8064 = t472;

    // 0x843e059925cd8070: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t473;
    *(uint8_t*)0x843e059925cd8064 = t473;

    // 0x843e059925cd8072: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t474;
    *(uint8_t*)0x843e059925cd8064 = t474;

    // 0x843e059925cd8074: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t475;
    *(uint8_t*)0x843e059925cd8064 = t475;

    // 0x843e059925cd8076: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t476;
    *(uint8_t*)0x843e059925cd8064 = t476;

    // 0x843e059925cd8078: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t477;
    *(uint8_t*)0x843e059925cd8064 = t477;

    // 0x843e059925cd807a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t478;
    *(uint8_t*)0x843e059925cd8064 = t478;

    // 0x843e059925cd807c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t479;
    *(uint8_t*)0x843e059925cd8064 = t479;

    // 0x843e059925cd807e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t480;
    *(uint8_t*)0x843e059925cd8064 = t480;

    // 0x843e059925cd8080: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t481;
    *(uint8_t*)0x843e059925cd8064 = t481;

    // 0x843e059925cd8082: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t482;
    *(uint8_t*)0x843e059925cd8064 = t482;

    // 0x843e059925cd8084: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t483;
    *(uint8_t*)0x843e059925cd8064 = t483;

    // 0x843e059925cd8086: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t484;
    *(uint8_t*)0x843e059925cd8064 = t484;

    // 0x843e059925cd8088: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t485;
    *(uint8_t*)0x843e059925cd8064 = t485;

    // 0x843e059925cd808a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t486;
    *(uint8_t*)0x843e059925cd8064 = t486;

    // 0x843e059925cd808c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t487;
    *(uint8_t*)0x843e059925cd8064 = t487;

    // 0x843e059925cd808e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t488;
    *(uint8_t*)0x843e059925cd8064 = t488;

    // 0x843e059925cd8090: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t489;
    *(uint8_t*)0x843e059925cd8064 = t489;

    // 0x843e059925cd8092: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t490;
    *(uint8_t*)0x843e059925cd8064 = t490;

    // 0x843e059925cd8094: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t491;
    *(uint8_t*)0x843e059925cd8064 = t491;

    // 0x843e059925cd8096: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t492;
    *(uint8_t*)0x843e059925cd8064 = t492;

    // 0x843e059925cd8098: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t493;
    *(uint8_t*)0x843e059925cd8064 = t493;

    // 0x843e059925cd809a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t494;
    *(uint8_t*)0x843e059925cd8064 = t494;

    // 0x843e059925cd809c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t495;
    *(uint8_t*)0x843e059925cd8064 = t495;

    // 0x843e059925cd809e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t496;
    *(uint8_t*)0x843e059925cd8064 = t496;

    // 0x843e059925cd80a0: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t497;
    *(uint8_t*)0x843e059925cd8064 = t497;

    // 0x843e059925cd80a2: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t498;
    *(uint8_t*)0x843e059925cd8064 = t498;

    // 0x843e059925cd80a4: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t499;
    *(uint8_t*)0x843e059925cd8064 = t499;

    // 0x843e059925cd80a6: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t500;
    *(uint8_t*)0x843e059925cd8064 = t500;

    // 0x843e059925cd80a8: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t501;
    *(uint8_t*)0x843e059925cd8064 = t501;

    // 0x843e059925cd80aa: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t502;
    *(uint8_t*)0x843e059925cd8064 = t502;

    // 0x843e059925cd80ac: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t503;
    *(uint8_t*)0x843e059925cd8064 = t503;

    // 0x843e059925cd80ae: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t504;
    *(uint8_t*)0x843e059925cd8064 = t504;

    // 0x843e059925cd80b0: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t505;
    *(uint8_t*)0x843e059925cd8064 = t505;

    // 0x843e059925cd80b2: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t506;
    *(uint8_t*)0x843e059925cd8064 = t506;

    // 0x843e059925cd80b4: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t507;
    *(uint8_t*)0x843e059925cd8064 = t507;

    // 0x843e059925cd80b6: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t508;
    *(uint8_t*)0x843e059925cd8064 = t508;

    // 0x843e059925cd80b8: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t509;
    *(uint8_t*)0x843e059925cd8064 = t509;
```
