# Devirtualized pseudocode — chain driver_1403a1604

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a1604` |
| seed | `0xa4a9637595c11750` |
| insns_emulated | `3601` |
| expected_insns | `1228` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1df3ced7ad02b213` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1124 |
| raw mem_writes | 6019 |
| stmts after lifting | 2605 |
| constant-only writes before fold | 1430 |
| constant-only writes after fold  | 1430 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 824 |
| CSE duplicate RHS avoided | 87 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.44 |

## Final register state (meta.final_regs)

```
   rax = 0x1df3ced7ad02a005
   rcx = 0x140247780
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1df3ced7ad02b215
```

## CSE common sub-expressions

```
    t1 = (v3561 ^ v3559)
    t2 = (v3563 * v3559)
    t3 = (v3574 >> 0x3c)
    t4 = (v3583 >> 0x20)
    t5 = (v3585 >> (zext<64>(extract<7:0>(v3576)) & 0x3f))
    t6 = (v3601 ^ v3599)
    t7 = (v3603 * v3599)
    t8 = (v3614 >> 0x3c)
    t9 = (v3623 >> 0x20)
   t10 = (v3625 >> (zext<64>(extract<7:0>(v3616)) & 0x3f))
   t11 = (v3592 ^ v3570)
   t12 = (v3639 * v3559)
   t13 = (v3632 ^ v3610)
   t14 = (v3650 * v3599)
   t15 = (v3657 ^ v3646)
   t16 = concat(0x0, ((v3705 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3709)
   t18 = (v3721 ^ v3719)
   t19 = (v3723 * v3719)
   t20 = (v3734 >> 0x3c)
   t21 = (v3743 >> 0x20)
   t22 = (v3745 >> (zext<64>(extract<7:0>(v3736)) & 0x3f))
   t23 = (v3752 ^ v3730)
   t24 = (v3759 * v3719)
   t25 = zext<?>(v3772)
   t26 = (v3766 ^ v3646)
   t27 = concat(0x0, ((v3813 == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v3817)
   t29 = (v3829 ^ v3827)
   t30 = (v3831 * v3827)
   t31 = (v3842 >> 0x3c)
   t32 = (v3851 >> 0x20)
   t33 = (v3853 >> (zext<64>(extract<7:0>(v3844)) & 0x3f))
   t34 = (v3860 ^ v3838)
   t35 = (v3867 * v3827)
   t36 = (v3874 ^ v3646)
   t37 = concat(0x0, ((v3893 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3908)
   t39 = zext<?>(v3916)
   t40 = (v4331 ^ v4329)
   t41 = (v4333 * v4329)
   t42 = (v4344 >> 0x3c)
   t43 = (v4353 >> 0x20)
   t44 = (v4355 >> (zext<64>(extract<7:0>(v4346)) & 0x3f))
   t45 = (v4362 ^ v4340)
   t46 = (v4369 * v4329)
   t47 = (v4382 ^ v4380)
   t48 = (v4384 * v4380)
   t49 = (v4395 >> 0x3c)
   t50 = (v4404 >> 0x20)
   t51 = (v4406 >> (zext<64>(extract<7:0>(v4397)) & 0x3f))
   t52 = (v4413 ^ v4391)
   t53 = (v4420 * v4380)
   t54 = (v4376 ^ v4427)
   t55 = concat(0x0, ((v4471 == 1) ? 0x1 : 0x0))
   t56 = (v4490 ^ v4475)
   t57 = (v4492 * v4475)
   t58 = (v4503 >> 0x3c)
   t59 = (v4512 >> 0x20)
   t60 = (v4514 >> (zext<64>(extract<7:0>(v4505)) & 0x3f))
   t61 = (v4521 ^ v4499)
   t62 = (v4528 * v4475)
   t63 = (v4535 ^ v4454)
   t64 = concat(0x0, ((v4579 == 1) ? 0x1 : 0x0))
   t65 = (v4585 ^ v4583)
   t66 = (v4587 * v4583)
   t67 = (v4598 >> 0x3c)
   t68 = (v4607 >> 0x20)
   t69 = (v4609 >> (zext<64>(extract<7:0>(v4600)) & 0x3f))
   t70 = (v4616 ^ v4594)
   t71 = (v4623 * v4583)
   t72 = (v4630 ^ v4454)
   t73 = concat(0x0, ((v4649 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v4655)
   t75 = (v4759 | v3663)
   t76 = (v4779 * v4761)
   t77 = (v4785 + v4781)
   t78 = (v4787 * v2051)
   t79 = (v5200 ^ v5198)
   t80 = (v5202 * v5198)
   t81 = (v5213 >> 0x3c)
   t82 = (v5222 >> 0x20)
   t83 = (v5224 >> (zext<64>(extract<7:0>(v5215)) & 0x3f))
   t84 = (v5231 ^ v5209)
   t85 = (v5267 * v5198)
   t86 = (v5280 ^ v5278)
   t87 = (v5282 * v5278)
   t88 = (v5293 >> 0x3c)
   t89 = (v5302 >> 0x20)
   t90 = (v5304 >> (zext<64>(extract<7:0>(v5295)) & 0x3f))
   t91 = (v5311 ^ v5289)
   t92 = (v5318 * v5278)
   t93 = (v5274 ^ v5325)
   t94 = (v5338 ^ v5336)
   t95 = (v5340 * v5336)
   t96 = (v5351 >> 0x3c)
   t97 = (v5360 >> 0x20)
   t98 = (v5362 >> (zext<64>(extract<7:0>(v5353)) & 0x3f))
   t99 = (v5376 + v5329)
  t100 = (v5369 ^ v5347)
  t101 = (v5386 * v5336)
  t102 = (v5393 ^ v5325)
  t103 = (v5406 ^ v5404)
  t104 = (v5419 * v5404)
  t105 = (v5430 >> 0x3c)
  t106 = (v5439 >> 0x20)
  t107 = (v5441 >> (zext<64>(extract<7:0>(v5432)) & 0x3f))
  t108 = (v5455 ^ v5397)
  t109 = (v5448 ^ v5426)
  t110 = (v5464 * v5404)
  t111 = (v5471 ^ v5325)
  t112 = (v5482 ^ v5475)
  t113 = (v5484 | v5457)
  t114 = concat(0x0, ((v5528 == 1) ? 0x1 : 0x0))
  t115 = (v5534 ^ v5532)
  t116 = (v5536 * v5532)
  t117 = (v5547 >> 0x3c)
  t118 = (v5556 >> 0x20)
  t119 = (v5558 >> (zext<64>(extract<7:0>(v5549)) & 0x3f))
  t120 = (v5565 ^ v5543)
  t121 = (v5692 * v5532)
  t122 = (v5699 ^ v5325)
  t123 = concat(0x0, ((v5725 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v5784)
  t125 = (v5785 * v5378)
  t126 = (v5800 ^ v5796)
  t127 = (v5802 * v5796)
  t128 = (v5813 >> 0x3c)
  t129 = (v5822 >> 0x20)
  t130 = (v5824 >> (zext<64>(extract<7:0>(v5815)) & 0x3f))
  t131 = (v5831 ^ v5809)
  t132 = (v5838 * v5796)
  t133 = (v5845 ^ v3646)
  t134 = (v5869 - v5792)
  t135 = (v5882 + 0x3966)
  t136 = (v5900 + v5792)
  t137 = (v5856 - v5904)
  t138 = (v5920 + v5912)
  t139 = (v5922 * v5972)
  t140 = (v5974 + v5904)
  t141 = (v6015 - v5978)
  t142 = (v6031 - v5978)
  t143 = (v6051 ^ v6049)
  t144 = (v6053 * v6049)
  t145 = (v6064 >> 0x3c)
  t146 = (v6073 >> 0x20)
  t147 = (v6075 >> (zext<64>(extract<7:0>(v6066)) & 0x3f))
  t148 = (v6089 + v6041)
  t149 = (v6082 ^ v6060)
  t150 = (v6099 * v6049)
  t151 = (v6106 ^ v4454)
  t152 = (v6144 - v5978)
  t153 = (v6170 - v6136)
  t154 = (v6194 + v6186)
  t155 = (v6136 + v5586)
  t156 = (v6220 + v6212)
  t157 = (v6288 * v6284)
  t158 = (v6276 + v6290)
  t159 = (v6302 * v6286)
  t160 = (v6308 * v6286)
  t161 = (v6304 + v6321)
  t162 = (v6315 - v6321)
  t163 = (v6333 * v4741)
  t164 = (v6341 + v6325)
  t165 = (v6384 | v4716)
  t166 = (v6393 * v6372)
  t167 = (v6436 - v6400)
  t168 = (v6368 - v6444)
  t169 = (v6507 * v6515)
  t170 = (v6544 * v6515)
  t171 = (v6577 * v6515)
  t172 = (v6581 + v2796)
  t173 = (v6604 | v6391)
  t174 = (v6634 * v6606)
  t175 = -(v6642)
  t176 = -(v8000)
  t177 = (v8002 + v7318)
  t178 = (v8093 * v8101)
  t179 = (v8130 * v8101)
  t180 = (v8172 - v8165)
  t181 = (v8182 + v8174)
  t182 = (v8233 * v8184)
  t183 = (v8277 + v5849)
  t184 = zext<?>(v8293)
  t185 = zext<?>(v8296)
  t186 = zext<?>(v8304)
  t187 = zext<?>(v8307)
  t188 = zext<?>(v8315)
  t189 = (v8427 + v6110)
  t190 = zext<?>(v8454)
  t191 = zext<?>(v8467)
  t192 = zext<?>(v8504)
  t193 = zext<?>(v8521)
  t194 = zext<?>(v8537)
  t195 = zext<?>(v8546)
  t196 = zext<?>(v8549)
  t197 = zext<?>(v8620)
  t198 = (v8285 >> 0x20)
  t199 = zext<?>(v8688)
  t200 = zext<?>(v8697)
  t201 = zext<?>(v8717)
  t202 = zext<?>(v8737)
  t203 = zext<?>(v8774)
  t204 = (v8435 >> 0x20)
  t205 = zext<?>(v8790)
  t206 = (v8944 + v8760)
  t207 = (v8981 * v3917)
  t208 = (v8975 - v8983)
  t209 = (v8995 + v8987)
  t210 = (v8979 + v9009)
  t211 = (v9037 + v9029)
  t212 = (v9061 + v9059)
  t213 = (v9075 + v8983)
  t214 = (v9123 + v9115)
  t215 = (v9125 + v6236)
  t216 = extract<63:56>(v2048)
  t217 = extract<55:48>(v2048)
  t218 = extract<47:40>(v2048)
  t219 = extract<39:32>(v2048)
  t220 = extract<31:24>(v2048)
  t221 = extract<23:16>(v2048)
  t222 = extract<15:8>(v2048)
  t223 = extract<63:56>(v2050)
  t224 = extract<55:48>(v2050)
  t225 = extract<47:40>(v2050)
  t226 = extract<39:32>(v2050)
  t227 = extract<31:24>(v2050)
  t228 = extract<23:16>(v2050)
  t229 = extract<15:8>(v2050)
  t230 = extract<63:56>(v2054)
  t231 = extract<55:48>(v2054)
  t232 = extract<47:40>(v2054)
  t233 = extract<39:32>(v2054)
  t234 = extract<31:24>(v2054)
  t235 = extract<23:16>(v2054)
  t236 = extract<15:8>(v2054)
  t237 = extract<63:56>(v2058)
  t238 = extract<55:48>(v2058)
  t239 = extract<47:40>(v2058)
  t240 = extract<39:32>(v2058)
  t241 = extract<31:24>(v2058)
  t242 = extract<23:16>(v2058)
  t243 = extract<15:8>(v2058)
  t244 = extract<63:56>(v2056)
  t245 = extract<55:48>(v2056)
  t246 = extract<47:40>(v2056)
  t247 = extract<39:32>(v2056)
  t248 = extract<31:24>(v2056)
  t249 = extract<23:16>(v2056)
  t250 = extract<15:8>(v2056)
  t251 = extract<63:56>(v2051)
  t252 = extract<55:48>(v2051)
  t253 = extract<47:40>(v2051)
  t254 = extract<39:32>(v2051)
  t255 = extract<31:24>(v2051)
  t256 = extract<23:16>(v2051)
  t257 = extract<15:8>(v2051)
  t258 = extract<63:56>(v2053)
  t259 = extract<55:48>(v2053)
  t260 = extract<47:40>(v2053)
  t261 = extract<39:32>(v2053)
  t262 = extract<31:24>(v2053)
  t263 = extract<23:16>(v2053)
  t264 = extract<15:8>(v2053)
  t265 = extract<63:56>(v2055)
  t266 = extract<55:48>(v2055)
  t267 = extract<47:40>(v2055)
  t268 = extract<39:32>(v2055)
  t269 = extract<31:24>(v2055)
  t270 = extract<23:16>(v2055)
  t271 = extract<15:8>(v2055)
  t272 = extract<63:56>(v2057)
  t273 = extract<55:48>(v2057)
  t274 = extract<47:40>(v2057)
  t275 = extract<39:32>(v2057)
  t276 = extract<31:24>(v2057)
  t277 = extract<23:16>(v2057)
  t278 = extract<15:8>(v2057)
  t279 = extract<63:56>(v2403)
  t280 = extract<55:48>(v2403)
  t281 = extract<47:40>(v2403)
  t282 = extract<39:32>(v2403)
  t283 = extract<31:24>(v2403)
  t284 = extract<23:16>(v2403)
  t285 = extract<15:8>(v2403)
  t286 = extract<63:56>(v2059)
  t287 = extract<55:48>(v2059)
  t288 = extract<47:40>(v2059)
  t289 = extract<39:32>(v2059)
  t290 = extract<31:24>(v2059)
  t291 = extract<23:16>(v2059)
  t292 = extract<15:8>(v2059)
  t293 = extract<63:56>(v2049)
  t294 = extract<55:48>(v2049)
  t295 = extract<47:40>(v2049)
  t296 = extract<39:32>(v2049)
  t297 = extract<31:24>(v2049)
  t298 = extract<23:16>(v2049)
  t299 = extract<15:8>(v2049)
  t300 = (v3683 - v3690)
  t301 = extract<31:0>(v3707)
  t302 = ((v3705 == 1) ? 0x1 : 0x0)
  t303 = (v3709 & 0x1)
  t304 = extract<63:56>(v3646)
  t305 = extract<55:48>(v3646)
  t306 = extract<47:40>(v3646)
  t307 = extract<39:32>(v3646)
  t308 = extract<31:24>(v3646)
  t309 = extract<23:16>(v3646)
  t310 = extract<15:8>(v3646)
  t311 = (v3791 - v3798)
  t312 = extract<31:0>(v3815)
  t313 = ((v3813 == 1) ? 0x1 : 0x0)
  t314 = (v3878 - v3885)
  t315 = extract<31:0>(v3897)
  t316 = (v3817 & extract<31:0>(v3897))
  t317 = (v3908 & v3772)
  t318 = extract<63:56>(v3917)
  t319 = extract<55:48>(v3917)
  t320 = extract<47:40>(v3917)
  t321 = extract<39:32>(v3917)
  t322 = extract<31:24>(v3916)
  t323 = extract<23:16>(v3916)
  t324 = extract<15:8>(v3916)
  t325 = (v4447 - v4456)
  t326 = extract<63:56>(v3557)
  t327 = extract<55:48>(v3557)
  t328 = extract<47:40>(v3557)
  t329 = extract<39:32>(v3557)
  t330 = extract<31:24>(v3557)
  t331 = extract<23:16>(v3557)
  t332 = extract<15:8>(v3557)
  t333 = extract<63:56>(v4454)
  t334 = extract<55:48>(v4454)
  t335 = extract<47:40>(v4454)
  t336 = extract<39:32>(v4454)
  t337 = extract<31:24>(v4454)
  t338 = extract<23:16>(v4454)
  t339 = extract<15:8>(v4454)
  t340 = (v4557 - v4564)
  t341 = (v4634 - v4641)
  t342 = (extract<31:0>(v4653) & extract<31:0>(v4581))
  t343 = extract<63:56>(v4716)
  t344 = extract<55:48>(v4716)
  t345 = extract<47:40>(v4716)
  t346 = extract<39:32>(v4716)
  t347 = extract<63:56>(v4741)
  t348 = extract<55:48>(v4741)
  t349 = extract<47:40>(v4741)
  t350 = extract<39:32>(v4741)
  t351 = extract<63:56>(v4761)
  t352 = extract<55:48>(v4761)
  t353 = extract<47:40>(v4761)
  t354 = extract<39:32>(v4761)
  t355 = extract<31:24>(v4761)
  t356 = extract<23:16>(v4761)
  t357 = extract<15:8>(v4761)
  t358 = extract<63:56>(v4797)
  t359 = extract<55:48>(v4797)
  t360 = extract<47:40>(v4797)
  t361 = extract<39:32>(v4797)
  t362 = extract<31:24>(v4797)
  t363 = extract<23:16>(v4797)
  t364 = extract<15:8>(v4797)
  t365 = extract<63:56>(v5196)
  t366 = extract<55:48>(v5196)
  t367 = extract<47:40>(v5196)
  t368 = extract<39:32>(v5196)
  t369 = extract<31:24>(v5196)
  t370 = extract<23:16>(v5196)
  t371 = extract<15:8>(v5196)
  t372 = extract<63:56>(v5599)
  t373 = extract<55:48>(v5599)
  t374 = extract<47:40>(v5599)
  t375 = extract<39:32>(v5599)
  t376 = extract<31:24>(v5599)
  t377 = extract<23:16>(v5599)
  t378 = extract<15:8>(v5599)
  t379 = extract<63:56>(v5625)
  t380 = extract<55:48>(v5625)
  t381 = extract<47:40>(v5625)
  t382 = extract<39:32>(v5625)
  t383 = extract<31:24>(v5625)
  t384 = extract<23:16>(v5625)
  t385 = extract<15:8>(v5625)
  t386 = extract<63:56>(v5651)
  t387 = extract<55:48>(v5651)
  t388 = extract<47:40>(v5651)
  t389 = extract<39:32>(v5651)
  t390 = extract<31:24>(v5651)
  t391 = extract<23:16>(v5651)
  t392 = extract<15:8>(v5651)
  t393 = extract<63:56>(v5664)
  t394 = extract<55:48>(v5664)
  t395 = extract<47:40>(v5664)
  t396 = extract<39:32>(v5664)
  t397 = extract<31:24>(v5664)
  t398 = extract<23:16>(v5664)
  t399 = extract<15:8>(v5664)
  t400 = (v5703 - v5710)
  t401 = (extract<31:0>(v5782) & extract<31:0>(v5530))
  t402 = extract<63:56>(v5849)
  t403 = extract<55:48>(v5849)
  t404 = extract<47:40>(v5849)
  t405 = extract<39:32>(v5849)
  t406 = extract<31:24>(v5849)
  t407 = extract<23:16>(v5849)
  t408 = extract<15:8>(v5849)
  t409 = extract<63:56>(v5792)
  t410 = extract<55:48>(v5792)
  t411 = extract<47:40>(v5792)
  t412 = extract<39:32>(v5792)
  t413 = extract<31:24>(v5792)
  t414 = extract<23:16>(v5792)
  t415 = extract<15:8>(v5792)
  t416 = extract<63:56>(v6110)
  t417 = extract<55:48>(v6110)
  t418 = extract<47:40>(v6110)
  t419 = extract<39:32>(v6110)
  t420 = extract<31:24>(v6110)
  t421 = extract<23:16>(v6110)
  t422 = extract<15:8>(v6110)
  t423 = extract<63:56>(v6236)
  t424 = extract<55:48>(v6236)
  t425 = extract<47:40>(v6236)
  t426 = extract<39:32>(v6236)
  t427 = extract<31:24>(v6236)
  t428 = extract<23:16>(v6236)
  t429 = extract<15:8>(v6236)
  t430 = extract<63:56>(v6345)
  t431 = extract<55:48>(v6345)
  t432 = extract<47:40>(v6345)
  t433 = extract<39:32>(v6345)
  t434 = extract<31:24>(v6345)
  t435 = extract<23:16>(v6345)
  t436 = extract<15:8>(v6345)
  t437 = extract<63:56>(v6486)
  t438 = extract<55:48>(v6486)
  t439 = extract<47:40>(v6486)
  t440 = extract<39:32>(v6486)
  t441 = extract<31:24>(v6486)
  t442 = extract<23:16>(v6486)
  t443 = extract<15:8>(v6486)
  t444 = extract<63:56>(v6521)
  t445 = extract<55:48>(v6521)
  t446 = extract<47:40>(v6521)
  t447 = extract<39:32>(v6521)
  t448 = extract<31:24>(v6521)
  t449 = extract<23:16>(v6521)
  t450 = extract<15:8>(v6521)
  t451 = extract<63:56>(v6556)
  t452 = extract<55:48>(v6556)
  t453 = extract<47:40>(v6556)
  t454 = extract<39:32>(v6556)
  t455 = extract<31:24>(v6556)
  t456 = extract<23:16>(v6556)
  t457 = extract<15:8>(v6556)
  t458 = extract<63:56>(v6585)
  t459 = extract<55:48>(v6585)
  t460 = extract<47:40>(v6585)
  t461 = extract<39:32>(v6585)
  t462 = extract<31:24>(v6585)
  t463 = extract<23:16>(v6585)
  t464 = extract<15:8>(v6585)
  t465 = extract<63:56>(v6678)
  t466 = extract<55:48>(v6678)
  t467 = extract<47:40>(v6678)
  t468 = extract<39:32>(v6678)
  t469 = extract<31:24>(v6678)
  t470 = extract<23:16>(v6678)
  t471 = extract<15:8>(v6678)
  t472 = extract<63:56>(v6793)
  t473 = extract<55:48>(v6793)
  t474 = extract<47:40>(v6793)
  t475 = extract<39:32>(v6793)
  t476 = extract<31:24>(v6793)
  t477 = extract<23:16>(v6793)
  t478 = extract<15:8>(v6793)
  t479 = extract<63:56>(v7894)
  t480 = extract<55:48>(v7894)
  t481 = extract<47:40>(v7894)
  t482 = extract<39:32>(v7894)
  t483 = extract<31:24>(v7894)
  t484 = extract<23:16>(v7894)
  t485 = extract<15:8>(v7894)
  t486 = extract<63:56>(v7907)
  t487 = extract<55:48>(v7907)
  t488 = extract<47:40>(v7907)
  t489 = extract<39:32>(v7907)
  t490 = extract<31:24>(v7907)
  t491 = extract<23:16>(v7907)
  t492 = extract<15:8>(v7907)
  t493 = extract<63:56>(v7920)
  t494 = extract<55:48>(v7920)
  t495 = extract<47:40>(v7920)
  t496 = extract<39:32>(v7920)
  t497 = extract<31:24>(v7920)
  t498 = extract<23:16>(v7920)
  t499 = extract<15:8>(v7920)
  t500 = extract<63:56>(v7933)
  t501 = extract<55:48>(v7933)
  t502 = extract<47:40>(v7933)
  t503 = extract<39:32>(v7933)
  t504 = extract<31:24>(v7933)
  t505 = extract<23:16>(v7933)
  t506 = extract<15:8>(v7933)
  t507 = extract<63:56>(v7946)
  t508 = extract<55:48>(v7946)
  t509 = extract<47:40>(v7946)
  t510 = extract<39:32>(v7946)
  t511 = extract<31:24>(v7946)
  t512 = extract<23:16>(v7946)
  t513 = extract<15:8>(v7946)
  t514 = extract<63:56>(v7959)
  t515 = extract<55:48>(v7959)
  t516 = extract<47:40>(v7959)
  t517 = extract<39:32>(v7959)
  t518 = extract<31:24>(v7959)
  t519 = extract<23:16>(v7959)
  t520 = extract<15:8>(v7959)
  t521 = extract<63:56>(v7972)
  t522 = extract<55:48>(v7972)
  t523 = extract<47:40>(v7972)
  t524 = extract<39:32>(v7972)
  t525 = extract<31:24>(v7972)
  t526 = extract<23:16>(v7972)
  t527 = extract<15:8>(v7972)
  t528 = extract<63:56>(v8070)
  t529 = extract<55:48>(v8070)
  t530 = extract<47:40>(v8070)
  t531 = extract<39:32>(v8070)
  t532 = extract<31:24>(v8070)
  t533 = extract<23:16>(v8070)
  t534 = extract<15:8>(v8070)
  t535 = extract<63:56>(v8107)
  t536 = extract<55:48>(v8107)
  t537 = extract<47:40>(v8107)
  t538 = extract<39:32>(v8107)
  t539 = extract<31:24>(v8107)
  t540 = extract<23:16>(v8107)
  t541 = extract<15:8>(v8107)
  t542 = extract<63:56>(v8142)
  t543 = extract<55:48>(v8142)
  t544 = extract<47:40>(v8142)
  t545 = extract<39:32>(v8142)
  t546 = extract<31:24>(v8142)
  t547 = extract<23:16>(v8142)
  t548 = extract<15:8>(v8142)
  t549 = extract<63:56>(v8254)
  t550 = extract<55:48>(v8254)
  t551 = extract<47:40>(v8254)
  t552 = extract<39:32>(v8254)
  t553 = extract<31:24>(v8254)
  t554 = extract<23:16>(v8254)
  t555 = extract<15:8>(v8254)
  t556 = (v8293 & 0x1)
  t557 = (v8304 & extract<31:0>(v3707))
  t558 = (v8307 & v8296)
  t559 = extract<31:24>(v8315)
  t560 = extract<23:16>(v8315)
  t561 = extract<15:8>(v8315)
  t562 = extract<31:0>(v8285)
  t563 = (v8454 * v8315)
  t564 = (0x4048aea0 - v8467)
  t565 = (0x32977fc6 - v8467)
  t566 = (0x70737fcd - v8467)
  t567 = extract<31:0>(v8435)
  t568 = (v8546 - v8467)
  t569 = (v8537 + 0x4c9f4059)
  t570 = extract<31:24>(v8467)
  t571 = extract<23:16>(v8467)
  t572 = extract<15:8>(v8467)
  t573 = extract<31:0>(v8681)
  t574 = (v8688 * v8315)
  t575 = (0x1 - v8697)
  t576 = (0x253f7992 - v8697)
  t577 = (0x4043f3b5 - v8697)
  t578 = (extract<31:0>(v8783) - v8697)
  t579 = extract<31:24>(v8697)
  t580 = extract<23:16>(v8697)
  t581 = extract<15:8>(v8697)
  t582 = extract<7:0>(v8697)
  t583 = extract<63:56>(v8946)
  t584 = extract<55:48>(v8946)
  t585 = extract<47:40>(v8946)
  t586 = extract<39:32>(v8946)
  t587 = extract<31:24>(v8946)
  t588 = extract<23:16>(v8946)
  t589 = extract<15:8>(v8946)
  t590 = extract<7:0>(v9199)
  t591 = (0x2 * extract<7:0>(v9199))
  t592 = (0x3 * extract<7:0>(v9199))
  t593 = (0x4 * extract<7:0>(v9199))
  t594 = (0x5 * extract<7:0>(v9199))
  t595 = (0x6 * extract<7:0>(v9199))
  t596 = (0x7 * extract<7:0>(v9199))
  t597 = (0x8 * extract<7:0>(v9199))
  t598 = (0x9 * extract<7:0>(v9199))
  t599 = (0xa * extract<7:0>(v9199))
  t600 = (0xb * extract<7:0>(v9199))
  t601 = (0xc * extract<7:0>(v9199))
  t602 = (0xd * extract<7:0>(v9199))
  t603 = (0xe * extract<7:0>(v9199))
  t604 = (0xf * extract<7:0>(v9199))
  t605 = (0x10 * extract<7:0>(v9199))
  t606 = (0x11 * extract<7:0>(v9199))
  t607 = (0x12 * extract<7:0>(v9199))
  t608 = (0x13 * extract<7:0>(v9199))
  t609 = (0x14 * extract<7:0>(v9199))
  t610 = (0x15 * extract<7:0>(v9199))
  t611 = (0x16 * extract<7:0>(v9199))
  t612 = (0x17 * extract<7:0>(v9199))
  t613 = (0x18 * extract<7:0>(v9199))
  t614 = (0x19 * extract<7:0>(v9199))
  t615 = (0x1a * extract<7:0>(v9199))
  t616 = (0x1b * extract<7:0>(v9199))
  t617 = (0x1c * extract<7:0>(v9199))
  t618 = (0x1d * extract<7:0>(v9199))
  t619 = (0x1e * extract<7:0>(v9199))
  t620 = (0x1f * extract<7:0>(v9199))
  t621 = (0x20 * extract<7:0>(v9199))
  t622 = (0x21 * extract<7:0>(v9199))
  t623 = (0x22 * extract<7:0>(v9199))
  t624 = (0x23 * extract<7:0>(v9199))
  t625 = (0x24 * extract<7:0>(v9199))
  t626 = (0x25 * extract<7:0>(v9199))
  t627 = (0x26 * extract<7:0>(v9199))
  t628 = (0x27 * extract<7:0>(v9199))
  t629 = (0x28 * extract<7:0>(v9199))
  t630 = (0x29 * extract<7:0>(v9199))
  t631 = (0x2a * extract<7:0>(v9199))
  t632 = (0x2b * extract<7:0>(v9199))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1415d6ae4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b35e89: mov rbp, rsp
    rbp = v2770;

    // 0x142b35e93: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x142b35ebe: mov rdi, rcx
    rdi = v2796;

    // 0x142b35edd: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x142b35ee5: mov r8, r12
    r8 = v2673;

    // 0x142b35ef3: mov rdi, rcx
    rdi = v2909;

    // 0x142b35f3f: mov r12, rdi
    r12 = v2916;

    // 0x142b35f53: imul r15, rcx
    r15 = v3029;

    // 0x142b35f6f: mov rcx, qword ptr [r8 + 0xf0]
    rcx = v2406;

    // 0x142b35f7b: mov r9, rcx
    r9 = v3071;

    // 0x142b35f81: mov r11, rcx
    r11 = v3071;

    // 0x142b35f96: mov rdi, r10
    rdi = v3111;

    // 0x142b35fa4: add rdi, r14
    rdi = v3124;

    // 0x142b35fae: mov r8, rdx
    r8 = v3136;

    // 0x142b35fb5: add r8, rdi
    r8 = v3128;

    // 0x142b35fc5: add rbx, rbx
    rbx = v3159;

    // 0x142b35fd2: add rax, r8
    rax = v3174;

    // 0x142b35fd5: mov rsi, rax
    rsi = v3176;

    // 0x142b35fd8: sub rax, rbx
    rax = v3176;

    // 0x142b35ff0: mov r11, rcx
    r11 = v3071;

    // 0x142b36017: mov r15, r13
    r15 = v3069;

    // 0x142b3602c: mov r12, qword ptr [rbp - 0x60]
    r12 = v2887;

    // 0x142b36033: mov r10, rdi
    r10 = v3128;

    // 0x142b36046: mov r11, r8
    r11 = v3149;

    // 0x142b36059: mov rcx, rdi
    rcx = v3324;

    // 0x142b360a2: mov rax, rcx
    rax = v3482;

    // 0x142b360c2: mov r11, qword ptr [rbp - 0x128]
    r11 = v2965;

    // 0x142b360c9: imul rcx, r11
    rcx = v3512;

    // 0x142b360d7: mov rax, qword ptr [rbp - 0x48]
    rax = v2673;

    // 0x142b360db: mov r9, qword ptr [rax + 0x158]
    r9 = v2059;

    // 0x142b360ec: mov rdx, r9
    rdx = v3557;

    // 0x142b360ef: xor rdx, rax
    rdx = t1;

    // 0x142b360f2: imul rdx, rax
    rdx = t2;

    // 0x142b360f6: mov rcx, rdx
    rcx = v3570;

    // 0x142b360f9: shr rcx, 0x3c
    rcx = t3;

    // 0x142b360fd: mov r10, rdx
    r10 = v3570;

    // 0x142b36100: shr r10, 0x20
    r10 = t4;

    // 0x142b36104: shr r10, cl
    r10 = t5;

    // 0x142b36111: mov rdi, r9
    rdi = v3557;

    // 0x142b36114: xor rdi, rsi
    rdi = t6;

    // 0x142b36117: imul rdi, rsi
    rdi = t7;

    // 0x142b3611b: mov rcx, rdi
    rcx = v3610;

    // 0x142b3611e: shr rcx, 0x3c
    rcx = t8;

    // 0x142b36122: mov r8, rdi
    r8 = v3610;

    // 0x142b36125: shr r8, 0x20
    r8 = t9;

    // 0x142b36129: shr r8, cl
    r8 = t10;

    // 0x142b3612c: xor r10, rdx
    r10 = t11;

    // 0x142b3612f: imul r10, rax
    r10 = t12;

    // 0x142b36133: xor r8, rdi
    r8 = t13;

    // 0x142b36136: imul r8, rsi
    r8 = t14;

    // 0x142b36147: mov r13, r11
    r13 = v3530;

    // 0x142b3614a: xor r8, r10
    r8 = t15;

    // 0x142b3615c: sete cl
    rcx = t16;

    // 0x142b3615f: mov edi, ecx
    rdi = t17;

    // 0x142b36171: mov rdx, r9
    rdx = v3557;

    // 0x142b36174: xor rdx, rax
    rdx = t18;

    // 0x142b36177: imul rdx, rax
    rdx = t19;

    // 0x142b3617b: mov rcx, rdx
    rcx = v3730;

    // 0x142b3617e: shr rcx, 0x3c
    rcx = t20;

    // 0x142b36182: mov rsi, rdx
    rsi = v3730;

    // 0x142b36185: shr rsi, 0x20
    rsi = t21;

    // 0x142b36189: shr rsi, cl
    rsi = t22;

    // 0x142b3618c: xor rsi, rdx
    rsi = t23;

    // 0x142b3618f: imul rsi, rax
    rsi = t24;

    // 0x142b36193: mov eax, edi
    rax = t17;

    // 0x142b36195: and eax, r13d
    rax = t25;

    // 0x142b3619f: xor rsi, r10
    rsi = t26;

    // 0x142b361b1: sete dl
    rdx = t27;

    // 0x142b361b4: mov ebx, edx
    rbx = t28;

    // 0x142b361c6: mov rsi, r9
    rsi = v3557;

    // 0x142b361c9: xor rsi, rdx
    rsi = t29;

    // 0x142b361cc: imul rsi, rdx
    rsi = t30;

    // 0x142b361d0: mov rcx, rsi
    rcx = v3838;

    // 0x142b361d3: shr rcx, 0x3c
    rcx = t31;

    // 0x142b361d7: mov rdi, rsi
    rdi = v3838;

    // 0x142b361da: shr rdi, 0x20
    rdi = t32;

    // 0x142b361de: shr rdi, cl
    rdi = t33;

    // 0x142b361e1: xor rdi, rsi
    rdi = t34;

    // 0x142b361e4: imul rdi, rdx
    rdi = t35;

    // 0x142b361e8: xor rdi, r10
    rdi = t36;

    // 0x142b361fd: sete dl
    rdx = t37;

    // 0x142b36203: mov r11d, ebx
    r11 = t28;

    // 0x142b36206: and r11d, edx
    r11 = t38;

    // 0x142b36209: and r11d, eax
    r11 = t39;

    // 0x142b3621d: mov r14, qword ptr [rbp - 0x10]
    r14 = v3071;

    // 0x142b36221: mov rdx, r14
    rdx = v3937;

    // 0x142b36224: xor rdx, rax
    rdx = v3935;

    // 0x142b3622b: mov rcx, rdx
    rcx = v3948;

    // 0x142b36232: mov r10, rdx
    r10 = v3948;

    // 0x142b36246: mov rdi, r14
    rdi = v3937;

    // 0x142b36249: xor rdi, rsi
    rdi = v3977;

    // 0x142b36250: mov rcx, rdi
    rcx = v3988;

    // 0x142b36257: mov r8, rdi
    r8 = v3988;

    // 0x142b362a0: mov rsi, r14
    rsi = v3937;

    // 0x142b362a3: xor rsi, rdx
    rsi = v4094;

    // 0x142b362aa: mov rcx, rsi
    rcx = v4105;

    // 0x142b362b1: mov rdi, rsi
    rdi = v4105;

    // 0x142b362f6: mov rdi, r14
    rdi = v3937;

    // 0x142b362f9: xor rdi, rsi
    rdi = v4200;

    // 0x142b36300: mov rcx, rdi
    rcx = v4211;

    // 0x142b36307: mov r8, rdi
    r8 = v4211;

    // 0x142b3633d: mov r14, rcx
    r14 = v4288;

    // 0x142b36365: mov rsi, r9
    rsi = v3557;

    // 0x142b36368: xor rsi, rdx
    rsi = t40;

    // 0x142b3636b: imul rsi, rdx
    rsi = t41;

    // 0x142b3636f: mov rcx, rsi
    rcx = v4340;

    // 0x142b36372: shr rcx, 0x3c
    rcx = t42;

    // 0x142b36376: mov rdi, rsi
    rdi = v4340;

    // 0x142b36379: shr rdi, 0x20
    rdi = t43;

    // 0x142b3637d: shr rdi, cl
    rdi = t44;

    // 0x142b36380: xor rdi, rsi
    rdi = t45;

    // 0x142b36383: imul rdi, rdx
    rdi = t46;

    // 0x142b36391: mov rsi, r9
    rsi = v3557;

    // 0x142b36394: xor rsi, rdx
    rsi = t47;

    // 0x142b36397: imul rsi, rdx
    rsi = t48;

    // 0x142b3639b: mov rcx, rsi
    rcx = v4391;

    // 0x142b3639e: shr rcx, 0x3c
    rcx = t49;

    // 0x142b363a2: mov r10, rsi
    r10 = v4391;

    // 0x142b363a5: shr r10, 0x20
    r10 = t50;

    // 0x142b363a9: shr r10, cl
    r10 = t51;

    // 0x142b363ac: xor r10, rsi
    r10 = t52;

    // 0x142b363af: imul r10, rdx
    r10 = t53;

    // 0x142b363be: xor rdi, r10
    rdi = t54;

    // 0x142b363c1: mov r15, r10
    r15 = v4427;

    // 0x142b363d3: sete sil
    rsi = t55;

    // 0x142b363e1: mov r10, r9
    r10 = v3557;

    // 0x142b363eb: mov r8, r9
    r8 = v3557;

    // 0x142b363ee: xor r8, rdi
    r8 = t56;

    // 0x142b363f1: imul r8, rdi
    r8 = t57;

    // 0x142b363f5: mov rcx, r8
    rcx = v4499;

    // 0x142b363f8: shr rcx, 0x3c
    rcx = t58;

    // 0x142b363fc: mov r9, r8
    r9 = v4499;

    // 0x142b363ff: shr r9, 0x20
    r9 = t59;

    // 0x142b36403: shr r9, cl
    r9 = t60;

    // 0x142b36406: xor r9, r8
    r9 = t61;

    // 0x142b36409: imul r9, rdi
    r9 = t62;

    // 0x142b36413: xor r9, r15
    r9 = t63;

    // 0x142b36425: sete dil
    rdi = t64;

    // 0x142b36433: mov r9, r10
    r9 = v4477;

    // 0x142b36436: xor r9, r8
    r9 = t65;

    // 0x142b36439: imul r9, r8
    r9 = t66;

    // 0x142b3643d: mov rcx, r9
    rcx = v4594;

    // 0x142b36440: shr rcx, 0x3c
    rcx = t67;

    // 0x142b36444: mov r10, r9
    r10 = v4594;

    // 0x142b36447: shr r10, 0x20
    r10 = t68;

    // 0x142b3644b: shr r10, cl
    r10 = t69;

    // 0x142b3644e: xor r10, r9
    r10 = t70;

    // 0x142b36451: imul r10, r8
    r10 = t71;

    // 0x142b36455: xor r10, r15
    r10 = t72;

    // 0x142b3646a: sete cl
    rcx = t73;

    // 0x142b3646d: and ecx, edi
    rcx = t74;

    // 0x142b3648c: mov rdx, rsi
    rdx = v4681;

    // 0x142b3648f: or rdx, rax
    rdx = v4694;

    // 0x142b36492: or r11, r14
    r11 = v3917;

    // 0x142b3649c: or rdx, rcx
    rdx = v4663;

    // 0x142b3649f: or rdx, r11
    rdx = v4716;

    // 0x142b364a9: mov rcx, rdx
    rcx = v4741;

    // 0x142b364ac: or rcx, qword ptr [rbp - 0xd8]
    rcx = t75;

    // 0x142b364c4: imul rax, rcx
    rax = t76;

    // 0x142b364d2: add rcx, rax
    rcx = t77;

    // 0x142b364d5: mov r9, qword ptr [rbp - 0x48]
    r9 = v2673;

    // 0x142b364d9: imul rcx, qword ptr [r9 + 0xe8]
    rcx = t78;

    // 0x142b364e8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2796;

    // 0x142b364fd: mov r10, qword ptr [rbp - 0x30]
    r10 = v2826;

    // 0x142b36504: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2853;

    // 0x142b36522: mov rax, r8
    rax = v4872;

    // 0x142b36528: imul rax, r13
    rax = v4876;

    // 0x142b3654c: mov rax, r8
    rax = v4872;

    // 0x142b3654f: mov r11, r8
    r11 = v4872;

    // 0x142b36555: imul rax, r13
    rax = v4944;

    // 0x142b36561: mov r8, rdx
    r8 = v4812;

    // 0x142b36567: mov rdx, r10
    rdx = v4825;

    // 0x142b3657b: mov rax, r11
    rax = v4942;

    // 0x142b36581: imul rax, r13
    rax = v5014;

    // 0x142b365a1: mov rax, r11
    rax = v4942;

    // 0x142b365a7: imul rax, r13
    rax = v5080;

    // 0x142b365d1: mov rsi, r11
    rsi = v4942;

    // 0x142b365d7: imul rsi, r13
    rsi = v5155;

    // 0x142b365e2: mov rbx, r13
    rbx = v3681;

    // 0x142b365eb: mov r8, qword ptr [r9 + 0x88]
    r8 = v2058;

    // 0x142b365fc: mov r11, r8
    r11 = v5196;

    // 0x142b365ff: xor r11, rdx
    r11 = t79;

    // 0x142b36602: imul r11, rdx
    r11 = t80;

    // 0x142b36606: mov rcx, r11
    rcx = v5209;

    // 0x142b36609: shr rcx, 0x3c
    rcx = t81;

    // 0x142b3660d: mov rsi, r11
    rsi = v5209;

    // 0x142b36610: shr rsi, 0x20
    rsi = t82;

    // 0x142b36614: shr rsi, cl
    rsi = t83;

    // 0x142b36617: mov rcx, rdi
    rcx = v5188;

    // 0x142b36621: mov r13, rcx
    r13 = v5247;

    // 0x142b36628: xor rsi, r11
    rsi = t84;

    // 0x142b3662b: imul rsi, rdx
    rsi = t85;

    // 0x142b36639: mov r11, r8
    r11 = v5196;

    // 0x142b3663c: xor r11, rax
    r11 = t86;

    // 0x142b3663f: imul r11, rax
    r11 = t87;

    // 0x142b36643: mov rcx, r11
    rcx = v5289;

    // 0x142b36646: shr rcx, 0x3c
    rcx = t88;

    // 0x142b3664a: mov rdi, r11
    rdi = v5289;

    // 0x142b3664d: shr rdi, 0x20
    rdi = t89;

    // 0x142b36651: shr rdi, cl
    rdi = t90;

    // 0x142b36654: xor rdi, r11
    rdi = t91;

    // 0x142b36657: imul rdi, rax
    rdi = t92;

    // 0x142b3665b: xor rsi, rdi
    rsi = t93;

    // 0x142b36668: mov rdx, r8
    rdx = v5196;

    // 0x142b3666b: xor rdx, r9
    rdx = t94;

    // 0x142b3666e: imul rdx, r9
    rdx = t95;

    // 0x142b36672: mov rcx, rdx
    rcx = v5347;

    // 0x142b36675: shr rcx, 0x3c
    rcx = t96;

    // 0x142b36679: mov rax, rdx
    rax = v5347;

    // 0x142b3667c: shr rax, 0x20
    rax = t97;

    // 0x142b36680: shr rax, cl
    rax = t98;

    // 0x142b3668d: add r11, rsi
    r11 = t99;

    // 0x142b36690: xor rax, rdx
    rax = t100;

    // 0x142b36693: imul rax, r9
    rax = t101;

    // 0x142b36697: xor rax, rdi
    rax = t102;

    // 0x142b366a4: mov rsi, r8
    rsi = v5196;

    // 0x142b366ab: xor rsi, rdx
    rsi = t103;

    // 0x142b366ae: imul rsi, rdx
    rsi = t104;

    // 0x142b366b2: mov rcx, rsi
    rcx = v5426;

    // 0x142b366b5: shr rcx, 0x3c
    rcx = t105;

    // 0x142b366b9: mov r9, rsi
    r9 = v5426;

    // 0x142b366bc: shr r9, 0x20
    r9 = t106;

    // 0x142b366c0: shr r9, cl
    r9 = t107;

    // 0x142b366cd: xor rcx, rax
    rcx = t108;

    // 0x142b366d0: xor r9, rsi
    r9 = t109;

    // 0x142b366d3: imul r9, rdx
    r9 = t110;

    // 0x142b366d7: xor r9, rdi
    r9 = t111;

    // 0x142b366e4: xor rdx, r9
    rdx = t112;

    // 0x142b366f1: imul rax, rbx
    rax = v5493;

    // 0x142b366fe: or rdx, rcx
    rdx = t113;

    // 0x142b36701: sete bl
    rbx = t114;

    // 0x142b3670e: mov rsi, r8
    rsi = v5196;

    // 0x142b36711: xor rsi, rdx
    rsi = t115;

    // 0x142b36714: imul rsi, rdx
    rsi = t116;

    // 0x142b36718: mov rcx, rsi
    rcx = v5543;

    // 0x142b3671b: shr rcx, 0x3c
    rcx = t117;

    // 0x142b3671f: mov r9, rsi
    r9 = v5543;

    // 0x142b36722: shr r9, 0x20
    r9 = t118;

    // 0x142b36726: shr r9, cl
    r9 = t119;

    // 0x142b36729: mov rax, qword ptr [rbp - 0x18]
    rax = v2916;

    // 0x142b3672d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3037;

    // 0x142b36734: mov rax, qword ptr [rbp - 0x48]
    rax = v2673;

    // 0x142b36738: mov r13, qword ptr [rax]
    r13 = v2710;

    // 0x142b36742: mov r8, qword ptr [rax + 8]
    r8 = v2048;

    // 0x142b36752: mov r8, qword ptr [rax + 0x50]
    r8 = v2054;

    // 0x142b3675a: mov r13, qword ptr [rax + 0xc0]
    r13 = v2390;

    // 0x142b36765: mov r13, qword ptr [rax + 0x150]
    r13 = v2403;

    // 0x142b36773: mov r13, qword ptr [rax + 0x170]
    r13 = v2049;

    // 0x142b36781: mov rax, qword ptr [rbp - 0x58]
    rax = v3287;

    // 0x142b36785: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3536;

    // 0x142b36790: xor r9, rsi
    r9 = t120;

    // 0x142b36793: imul r9, rdx
    r9 = t121;

    // 0x142b36797: xor r9, rdi
    r9 = t122;

    // 0x142b367a9: mov rax, qword ptr [rbp - 0xa8]
    rax = v4854;

    // 0x142b367b0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4884;

    // 0x142b367c2: mov rax, qword ptr [rbp - 0x28]
    rax = v4952;

    // 0x142b367d1: mov rax, qword ptr [rbp - 0x70]
    rax = v5022;

    // 0x142b367dd: mov rax, qword ptr [rbp - 0x68]
    rax = v5088;

    // 0x142b367e5: mov rax, qword ptr [rbp - 0x140]
    rax = v5163;

    // 0x142b367f0: sete sil
    rsi = t123;

    // 0x142b367f4: and esi, ebx
    rsi = t124;

    // 0x142b367f6: imul rsi, r11
    rsi = t125;

    // 0x142b36804: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3557;

    // 0x142b3680b: mov rdx, rbx
    rdx = v5798;

    // 0x142b3680e: xor rdx, rax
    rdx = t126;

    // 0x142b36811: imul rdx, rax
    rdx = t127;

    // 0x142b36815: mov rcx, rdx
    rcx = v5809;

    // 0x142b36818: shr rcx, 0x3c
    rcx = t128;

    // 0x142b3681c: mov rdi, rdx
    rdi = v5809;

    // 0x142b3681f: shr rdi, 0x20
    rdi = t129;

    // 0x142b36823: shr rdi, cl
    rdi = t130;

    // 0x142b36826: xor rdi, rdx
    rdi = t131;

    // 0x142b36829: imul rdi, rax
    rdi = t132;

    // 0x142b3682d: xor rdi, qword ptr [rbp - 0xa0]
    rdi = t133;

    // 0x142b36834: mov rcx, rdi
    rcx = v5849;

    // 0x142b3684f: sub rax, rsi
    rax = t134;

    // 0x142b36852: add rax, 0x3966
    rax = t135;

    // 0x142b36858: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3663;

    // 0x142b3685f: imul rax, r15
    rax = v5890;

    // 0x142b36863: add rax, rsi
    rax = t136;

    // 0x142b36866: sub rcx, rax
    rcx = t137;

    // 0x142b36873: add rdx, rcx
    rdx = t138;

    // 0x142b36880: mov r12, qword ptr [rbp - 0x10]
    r12 = v3071;

    // 0x142b36884: mov rdi, r12
    rdi = v5932;

    // 0x142b36887: xor rdi, rsi
    rdi = v5930;

    // 0x142b3688e: mov rcx, rdi
    rcx = v5943;

    // 0x142b36895: mov r10, rdi
    r10 = v5943;

    // 0x142b3689f: mov r11, qword ptr [rbp - 0x110]
    r11 = v3917;

    // 0x142b368a6: imul rdx, r11
    rdx = t139;

    // 0x142b368aa: add rdx, rax
    rdx = t140;

    // 0x142b368cc: sub rsi, rdx
    rsi = t141;

    // 0x142b368cf: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4681;

    // 0x142b368da: mov rax, r10
    rax = v5997;

    // 0x142b368dd: sub rax, rdx
    rax = t142;

    // 0x142b368e0: sub rax, rsi
    rax = v6033;

    // 0x142b368ed: mov r10, rbx
    r10 = v5798;

    // 0x142b368f0: xor r10, rdi
    r10 = t143;

    // 0x142b368f3: imul r10, rdi
    r10 = t144;

    // 0x142b368f7: mov rcx, r10
    rcx = v6060;

    // 0x142b368fa: shr rcx, 0x3c
    rcx = t145;

    // 0x142b368fe: mov rbx, r10
    rbx = v6060;

    // 0x142b36901: shr rbx, 0x20
    rbx = t146;

    // 0x142b36905: shr rbx, cl
    rbx = t147;

    // 0x142b36912: add rcx, rax
    rcx = t148;

    // 0x142b36915: xor rbx, r10
    rbx = t149;

    // 0x142b36918: imul rbx, rdi
    rbx = t150;

    // 0x142b3691c: xor rbx, qword ptr [rbp - 0x80]
    rbx = t151;

    // 0x142b36927: mov r10, qword ptr [rbp - 0x118]
    r10 = v4288;

    // 0x142b36936: add rax, rdx
    rax = v5978;

    // 0x142b36939: mov rdi, rbx
    rdi = v6110;

    // 0x142b3693c: sub rdi, rdx
    rdi = t152;

    // 0x142b3693f: sub rdi, rsi
    rdi = v6146;

    // 0x142b36942: sub rdi, rcx
    rdi = v6154;

    // 0x142b3694f: sub rcx, rax
    rcx = t153;

    // 0x142b36952: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4694;

    // 0x142b3695d: sub rdi, rcx
    rdi = v6162;

    // 0x142b3696a: add rdx, rdi
    rdx = t154;

    // 0x142b3696d: add rax, qword ptr [rbp - 0x120]
    rax = t155;

    // 0x142b36974: add rax, rcx
    rax = v6204;

    // 0x142b36981: add rcx, rax
    rcx = t156;

    // 0x142b36984: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4663;

    // 0x142b3698f: add rcx, rdx
    rcx = v6222;

    // 0x142b369a0: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2887;

    // 0x142b369c2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5599;

    // 0x142b369c6: mov rax, rdx
    rax = v6286;

    // 0x142b369c9: imul rax, rsi
    rax = t157;

    // 0x142b369cd: add rcx, rax
    rcx = t158;

    // 0x142b369da: imul rax, rdx
    rax = t159;

    // 0x142b369e1: imul rsi, rdx
    rsi = t160;

    // 0x142b369e5: mov rdx, r15
    rdx = v5898;

    // 0x142b369e8: imul rcx, r15
    rcx = v6294;

    // 0x142b369ec: add rax, rcx
    rax = t161;

    // 0x142b369ef: sub rsi, rcx
    rsi = t162;

    // 0x142b369f2: imul rsi, qword ptr [rbp - 0x88]
    rsi = t163;

    // 0x142b369fa: add rsi, rax
    rsi = t164;

    // 0x142b36a0e: mov rax, qword ptr [rbp - 0x78]
    rax = v5612;

    // 0x142b36a16: sub rax, r9
    rax = v6366;

    // 0x142b36a19: mov rsi, r13
    rsi = v6025;

    // 0x142b36a1c: mov rcx, r13
    rcx = v6025;

    // 0x142b36a1f: or rcx, rdx
    rcx = v6319;

    // 0x142b36a22: mov r13, rdx
    r13 = v6319;

    // 0x142b36a25: or rcx, qword ptr [rbp - 0x130]
    rcx = t165;

    // 0x142b36a2c: imul rcx, rax
    rcx = t166;

    // 0x142b36a4e: mov rax, rdx
    rax = v6415;

    // 0x142b36a51: sub rax, r9
    rax = v6434;

    // 0x142b36a54: lea rdx, [rcx + r9]
    rdx = v6400;

    // 0x142b36a58: sub rax, rcx
    rax = t167;

    // 0x142b36a5f: sub r15, rdx
    r15 = t168;

    // 0x142b36a62: add rdx, rax
    rdx = v6444;

    // 0x142b36a65: sub r15, rax
    r15 = v6458;

    // 0x142b36a6c: add r15, rdx
    r15 = v6466;

    // 0x142b36a73: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5625;

    // 0x142b36a77: sub rcx, r8
    rcx = v6505;

    // 0x142b36a7a: mov rax, qword ptr [rbp - 0x100]
    rax = v4761;

    // 0x142b36a81: imul rcx, rax
    rcx = t169;

    // 0x142b36a85: add rcx, r8
    rcx = v6517;

    // 0x142b36a8c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5196;

    // 0x142b36a90: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5761;

    // 0x142b36a94: sub rcx, rdx
    rcx = v6540;

    // 0x142b36a97: imul rcx, rax
    rcx = t170;

    // 0x142b36a9b: add rcx, rdx
    rcx = v6552;

    // 0x142b36ab4: imul rcx, rax
    rcx = t171;

    // 0x142b36ab8: add rcx, qword ptr [rbp - 0x50]
    rcx = t172;

    // 0x142b36ac3: mov rax, r11
    rax = v5972;

    // 0x142b36ac6: or rax, r13
    rax = t173;

    // 0x142b36ad3: mov r8, r12
    r8 = v5932;

    // 0x142b36ade: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3482;

    // 0x142b36ae5: add rdx, r8
    rdx = v6632;

    // 0x142b36ae8: imul rdx, rax
    rdx = t174;

    // 0x142b36aec: mov rax, r10
    rax = v6128;

    // 0x142b36aef: or rax, rsi
    rax = v6380;

    // 0x142b36af9: sub rdi, rdx
    rdi = t175;

    // 0x142b36b00: add rdi, rdx
    rdi = v6642;

    // 0x142b36b03: mov rsi, rdi
    rsi = v6678;

    // 0x142b36b0f: mov r8, r12
    r8 = v5932;

    // 0x142b36b15: mov rdi, r12
    rdi = v5932;

    // 0x142b36b18: mov rdx, r12
    rdx = v5932;

    // 0x142b36b29: mov rcx, r9
    rcx = v6728;

    // 0x142b36b37: mov r11, rbx
    r11 = v6741;

    // 0x142b36b49: add r11, rax
    r11 = v6754;

    // 0x142b36b4c: mov r12, r11
    r12 = v6769;

    // 0x142b36b4f: add r11, rcx
    r11 = v6734;

    // 0x142b36b60: add rax, rsi
    rax = v6686;

    // 0x142b36bac: mov r13, r11
    r13 = v6779;

    // 0x142b36c12: mov rax, qword ptr [rbp - 0x10]
    rax = v3071;

    // 0x142b36c32: mov r8, rcx
    r8 = v6821;

    // 0x142b36c5f: mov r12, qword ptr [rbp - 0x68]
    r12 = v6978;

    // 0x142b36cc8: mov r14, qword ptr [rbp - 0x78]
    r14 = v6415;

    // 0x142b36ce1: mov r9, rsi
    r9 = v7365;

    // 0x142b36d66: mov rdi, rdx
    rdi = v7605;

    // 0x142b36d70: mov rcx, rdi
    rcx = v7623;

    // 0x142b36d77: mov rax, rdi
    rax = v7623;

    // 0x142b36d92: mov r8, rdx
    r8 = v7605;

    // 0x142b36d9c: mov rcx, r8
    rcx = v7674;

    // 0x142b36da3: mov rsi, r8
    rsi = v7674;

    // 0x142b36dc1: mov r8, rdx
    r8 = v7605;

    // 0x142b36dcb: mov rcx, r8
    rcx = v7732;

    // 0x142b36dd2: mov r9, r8
    r9 = v7732;

    // 0x142b36e1a: mov rcx, rdx
    rcx = v7822;

    // 0x142b36e21: mov r8, rdx
    r8 = v7822;

    // 0x142b36e44: mov rax, qword ptr [rbp - 0x40]
    rax = v5247;

    // 0x142b36e48: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5501;

    // 0x142b36e53: mov r8, qword ptr [rbp - 0x48]
    r8 = v2673;

    // 0x142b36e57: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6236;

    // 0x142b36e5e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6345;

    // 0x142b36e69: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6486;

    // 0x142b36e71: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6521;

    // 0x142b36e79: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6556;

    // 0x142b36e84: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6585;

    // 0x142b36e92: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4797;

    // 0x142b36ea9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6617;

    // 0x142b36ead: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6678;

    // 0x142b36eb1: sub rsi, rcx
    rsi = t176;

    // 0x142b36eb4: add rsi, qword ptr [rbp - 0x20]
    rsi = t177;

    // 0x142b36eb8: add rsi, rdx
    rsi = v8010;

    // 0x142b36eca: sub rax, rcx
    rax = t176;

    // 0x142b36ecd: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4694;

    // 0x142b36ed8: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6793;

    // 0x142b36edf: add rdx, rsi
    rdx = v8046;

    // 0x142b36ee2: sub rax, rsi
    rax = v8032;

    // 0x142b36ee5: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4663;

    // 0x142b36ef0: add rax, rdx
    rax = v8048;

    // 0x142b36efa: mov rax, qword ptr [rbp - 0x158]
    rax = v5651;

    // 0x142b36f01: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5731;

    // 0x142b36f08: sub rax, rdx
    rax = v8089;

    // 0x142b36f0b: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4761;

    // 0x142b36f12: imul rax, rsi
    rax = t178;

    // 0x142b36f16: add rax, rdx
    rax = v8103;

    // 0x142b36f20: mov rax, qword ptr [rbp - 0x108]
    rax = v3557;

    // 0x142b36f27: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5746;

    // 0x142b36f2e: sub rax, rdx
    rax = v8126;

    // 0x142b36f31: imul rax, rsi
    rax = t179;

    // 0x142b36f35: add rax, rdx
    rax = v8138;

    // 0x142b36f49: mov r10, qword ptr [rbp - 0x60]
    r10 = v2887;

    // 0x142b36f50: mov rsi, qword ptr [rbp - 0x160]
    rsi = v5664;

    // 0x142b36f57: sub rsi, rax
    rsi = t180;

    // 0x142b36f64: add rdx, rsi
    rdx = t181;

    // 0x142b36f72: or rsi, qword ptr [rbp - 0x178]
    rsi = v2935;

    // 0x142b36f79: or rsi, rcx
    rsi = v8040;

    // 0x142b36f7c: or rsi, qword ptr [rbp - 0xe0]
    rsi = v4681;

    // 0x142b36f83: or rsi, rdi
    rsi = v8064;

    // 0x142b36f86: or rsi, qword ptr [rbp - 0x130]
    rsi = v4716;

    // 0x142b36f8d: imul rsi, rdx
    rsi = t182;

    // 0x142b36f9e: add rdx, rsi
    rdx = v8240;

    // 0x142b36fb2: mov r11, qword ptr [rbp - 0x120]
    r11 = v5586;

    // 0x142b36fbc: add rdx, qword ptr [rbp - 0x98]
    rdx = t183;

    // 0x142b36fc3: mov ecx, dword ptr [rbp - 0xf0]
    rcx = t184;

    // 0x142b36fc9: and ecx, dword ptr [rbp - 0x128]
    rcx = t185;

    // 0x142b36fcf: mov eax, dword ptr [rbp - 8]
    rax = t186;

    // 0x142b36fd2: and eax, dword ptr [rbp - 0xf4]
    rax = t187;

    // 0x142b36fd8: and eax, ecx
    rax = t188;

    // 0x142b36fda: mov esi, eax
    rsi = t188;

    // 0x142b36fe9: mov rax, qword ptr [rbp - 0x170]
    rax = v3285;

    // 0x142b37035: add r8, qword ptr [rbp - 0x90]
    r8 = t189;

    // 0x142b3704c: mov r15d, edx
    r15 = t190;

    // 0x142b3704f: mov rbx, r13
    rbx = v7890;

    // 0x142b37052: sub r15d, ebx
    r15 = t190;

    // 0x142b37055: imul r15d, esi
    r15 = t191;

    // 0x142b37059: add r15d, ebx
    r15 = t191;

    // 0x142b3705c: mov rax, qword ptr [rbp - 0x18]
    rax = v5638;

    // 0x142b3707b: sub r12d, r15d
    r12 = t192;

    // 0x142b37088: sub r13d, r15d
    r13 = t193;

    // 0x142b37092: sub r14d, r15d
    r14 = t194;

    // 0x142b37095: mov eax, r8d
    rax = t195;

    // 0x142b37098: sub eax, r15d
    rax = t196;

    // 0x142b3709b: add r15d, r12d
    r15 = t191;

    // 0x142b3709e: sub r13d, r12d
    r13 = t193;

    // 0x142b370a1: sub r14d, r12d
    r14 = t194;

    // 0x142b370a4: sub eax, r12d
    rax = t196;

    // 0x142b370ae: add r15d, r13d
    r15 = t191;

    // 0x142b370b1: sub r14d, r13d
    r14 = t194;

    // 0x142b370b4: sub eax, r13d
    rax = t196;

    // 0x142b370b7: add r14d, 0x4c9f4059
    r14 = t197;

    // 0x142b370c6: add r15d, r14d
    r15 = t191;

    // 0x142b370c9: sub eax, r14d
    rax = t196;

    // 0x142b370cc: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4663;

    // 0x142b370d7: add eax, r15d
    rax = t191;

    // 0x142b370da: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x142b370ea: shr rdx, 0x20
    rdx = t198;

    // 0x142b370ee: sub edx, ebx
    rdx = t199;

    // 0x142b370f0: imul edx, dword ptr [rbp - 8]
    rdx = t200;

    // 0x142b370f4: add edx, ebx
    rdx = t200;

    // 0x142b370fa: sub r10d, edx
    r10 = t201;

    // 0x142b37105: sub edi, edx
    rdi = t202;

    // 0x142b37107: sub edi, r10d
    rdi = t202;

    // 0x142b37128: sub ebx, edx
    rbx = t203;

    // 0x142b3712a: shr r8, 0x20
    r8 = t204;

    // 0x142b3712e: sub r8d, edx
    r8 = t205;

    // 0x142b37131: add edx, r10d
    rdx = t200;

    // 0x142b37134: sub ebx, r10d
    rbx = t203;

    // 0x142b37137: sub r8d, r10d
    r8 = t205;

    // 0x142b3713a: add edx, edi
    rdx = t200;

    // 0x142b3713c: sub ebx, edi
    rbx = t203;

    // 0x142b3713e: sub r8d, edi
    r8 = t205;

    // 0x142b37145: add edx, ebx
    rdx = t200;

    // 0x142b37147: sub r8d, ebx
    r8 = t205;

    // 0x142b3714e: add r8d, edx
    r8 = t200;

    // 0x142b37186: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5792;

    // 0x142b3718d: add rcx, rax
    rcx = t206;

    // 0x142b371a2: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3663;

    // 0x142b371a9: imul rax, r8
    rax = v8965;

    // 0x142b371b7: imul r8, rcx
    r8 = v8973;

    // 0x142b371c9: imul rdx, qword ptr [rbp - 0x110]
    rdx = t207;

    // 0x142b371d1: sub r8, rdx
    r8 = t208;

    // 0x142b371de: add rsi, r8
    rsi = t209;

    // 0x142b371e9: sub r8, rsi
    r8 = v8987;

    // 0x142b371ec: add rcx, r8
    rcx = t210;

    // 0x142b371f7: sub r8, rcx
    r8 = v9009;

    // 0x142b37204: add rdi, r8
    rdi = t211;

    // 0x142b3720f: sub r8, rdi
    r8 = v9029;

    // 0x142b37212: mov r9, r8
    r9 = v9051;

    // 0x142b3721f: add r8, r9
    r8 = t212;

    // 0x142b3722a: add rax, rdx
    rax = t213;

    // 0x142b3722d: add rax, rsi
    rax = v9083;

    // 0x142b37230: add rax, rcx
    rax = v9091;

    // 0x142b37233: add rax, rdi
    rax = v9099;

    // 0x142b37236: add rax, r8
    rax = v9107;

    // 0x142b37243: add rcx, rax
    rcx = t214;

    // 0x142b37246: add rcx, qword ptr [rbp - 0x58]
    rcx = t215;

    // 0x142b37251: pop rbp
    rbp = v2057;

    // 0x140390fa9: mov rsp, r12
    rsp = v8665;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7907;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7920;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7933;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7946;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7972;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8070;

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
    rbx = v8107;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8142;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8254;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140390fb9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t216;
    *(uint8_t*)0x7fff001fee4e = t217;
    *(uint8_t*)0x7fff001fee4d = t218;
    *(uint8_t*)0x7fff001fee4c = t219;
    *(uint8_t*)0x7fff001fee4b = t220;
    *(uint8_t*)0x7fff001fee4a = t221;
    *(uint8_t*)0x7fff001fee49 = t222;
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
    *(uint8_t*)0x7fff001fee77 = t223;
    *(uint8_t*)0x7fff001fee76 = t224;
    *(uint8_t*)0x7fff001fee75 = t225;
    *(uint8_t*)0x7fff001fee74 = t226;
    *(uint8_t*)0x7fff001fee73 = t227;
    *(uint8_t*)0x7fff001fee72 = t228;
    *(uint8_t*)0x7fff001fee71 = t229;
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
    *(uint8_t*)0x7fff001fee97 = t230;
    *(uint8_t*)0x7fff001fee96 = t231;
    *(uint8_t*)0x7fff001fee95 = t232;
    *(uint8_t*)0x7fff001fee94 = t233;
    *(uint8_t*)0x7fff001fee93 = t234;
    *(uint8_t*)0x7fff001fee92 = t235;
    *(uint8_t*)0x7fff001fee91 = t236;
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
    *(uint8_t*)0x7fff001feecf = t237;
    *(uint8_t*)0x7fff001feece = t238;
    *(uint8_t*)0x7fff001feecd = t239;
    *(uint8_t*)0x7fff001feecc = t240;
    *(uint8_t*)0x7fff001feecb = t241;
    *(uint8_t*)0x7fff001feeca = t242;
    *(uint8_t*)0x7fff001feec9 = t243;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t244;
    *(uint8_t*)0x7fff001fee26 = t245;
    *(uint8_t*)0x7fff001fee25 = t246;
    *(uint8_t*)0x7fff001fee24 = t247;
    *(uint8_t*)0x7fff001fee23 = t248;
    *(uint8_t*)0x7fff001fee22 = t249;
    *(uint8_t*)0x7fff001fee21 = t250;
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
    *(uint8_t*)0x7fff001fef2f = t251;
    *(uint8_t*)0x7fff001fef2e = t252;
    *(uint8_t*)0x7fff001fef2d = t253;
    *(uint8_t*)0x7fff001fef2c = t254;
    *(uint8_t*)0x7fff001fef2b = t255;
    *(uint8_t*)0x7fff001fef2a = t256;
    *(uint8_t*)0x7fff001fef29 = t257;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t258;
    *(uint8_t*)0x7fff001fef3e = t259;
    *(uint8_t*)0x7fff001fef3d = t260;
    *(uint8_t*)0x7fff001fef3c = t261;
    *(uint8_t*)0x7fff001fef3b = t262;
    *(uint8_t*)0x7fff001fef3a = t263;
    *(uint8_t*)0x7fff001fef39 = t264;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t265;
    *(uint8_t*)0x7fff001fef46 = t266;
    *(uint8_t*)0x7fff001fef45 = t267;
    *(uint8_t*)0x7fff001fef44 = t268;
    *(uint8_t*)0x7fff001fef43 = t269;
    *(uint8_t*)0x7fff001fef42 = t270;
    *(uint8_t*)0x7fff001fef41 = t271;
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
    *(uint8_t*)0x7fff001fef67 = t272;
    *(uint8_t*)0x7fff001fef66 = t273;
    *(uint8_t*)0x7fff001fef65 = t274;
    *(uint8_t*)0x7fff001fef64 = t275;
    *(uint8_t*)0x7fff001fef63 = t276;
    *(uint8_t*)0x7fff001fef62 = t277;
    *(uint8_t*)0x7fff001fef61 = t278;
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
    *(uint8_t*)0x7fff001fef97 = t279;
    *(uint8_t*)0x7fff001fef96 = t280;
    *(uint8_t*)0x7fff001fef95 = t281;
    *(uint8_t*)0x7fff001fef94 = t282;
    *(uint8_t*)0x7fff001fef93 = t283;
    *(uint8_t*)0x7fff001fef92 = t284;
    *(uint8_t*)0x7fff001fef91 = t285;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t286;
    *(uint8_t*)0x7fff001fef9e = t287;
    *(uint8_t*)0x7fff001fef9d = t288;
    *(uint8_t*)0x7fff001fef9c = t289;
    *(uint8_t*)0x7fff001fef9b = t290;
    *(uint8_t*)0x7fff001fef9a = t291;
    *(uint8_t*)0x7fff001fef99 = t292;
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
    *(uint8_t*)0x7fff001fefb7 = t293;
    *(uint8_t*)0x7fff001fefb6 = t294;
    *(uint8_t*)0x7fff001fefb5 = t295;
    *(uint8_t*)0x7fff001fefb4 = t296;
    *(uint8_t*)0x7fff001fefb3 = t297;
    *(uint8_t*)0x7fff001fefb2 = t298;
    *(uint8_t*)0x7fff001fefb1 = t299;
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

    // 0x1403a161b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1415d6af5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1415d6b06: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b35e88: push rbp
    *(uint8_t*)0x7fff001fee37 = t272;
    *(uint8_t*)0x7fff001fee36 = t273;
    *(uint8_t*)0x7fff001fee35 = t274;
    *(uint8_t*)0x7fff001fee34 = t275;
    *(uint8_t*)0x7fff001fee33 = t276;
    *(uint8_t*)0x7fff001fee32 = t277;
    *(uint8_t*)0x7fff001fee31 = t278;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b35ea9: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2796;

    // 0x142b35ead: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x142b35ec4: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2826;

    // 0x142b35ed3: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2853;

    // 0x142b35ed7: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x50;

    // 0x142b35ee8: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x142b35f02: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd21cef6360d8077;

    // 0x142b35f08: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2935;

    // 0x142b35f1b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd21cef6360d8078;

    // 0x142b35f21: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2965;

    // 0x142b35f35: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x5a;
    *(uint8_t*)0x7fff001fedd6 = 0xc8;
    *(uint8_t*)0x7fff001fedd5 = 0x38;
    *(uint8_t*)0x7fff001fedd4 = 0x5;
    *(uint8_t*)0x7fff001fedd3 = 0x99;
    *(uint8_t*)0x7fff001fedd2 = 0xf;
    *(uint8_t*)0x7fff001fedd1 = 0x89;
    *(uint64_t*)0x7fff001fedd0 = v2887;

    // 0x142b35f42: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2916;

    // 0x142b35f57: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3037;

    // 0x142b35f68: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc1bea1c288a7cf48;

    // 0x142b35f84: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v3071;

    // 0x142b3601e: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3287;

    // 0x142b36062: cmp r14, r10
    *(bytes<0>*)<sym> = v3124;

    // 0x142b36068: cmp rdi, r10
    *(bytes<0>*)<sym> = v3324;

    // 0x142b36081: cmp rsi, r11
    *(bytes<0>*)<sym> = v3342;

    // 0x142b36089: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b3609b: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3482;

    // 0x142b360d0: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3536;

    // 0x142b36140: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3663;

    // 0x142b36159: cmp r8, rax
    *(bytes<0>*)<sym> = t300;

    // 0x142b3615f: mov edi, ecx
    *(bytes<0>*)<sym> = t301;

    // 0x142b36161: mov dword ptr [rbp - 0xf4], ecx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = t302;
    *(uint32_t*)0x7fff001fed3c = t301;

    // 0x142b36195: and eax, r13d
    *(bytes<0>*)<sym> = t303;

    // 0x142b36198: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t304;
    *(uint8_t*)0x7fff001fed96 = t305;
    *(uint8_t*)0x7fff001fed95 = t306;
    *(uint8_t*)0x7fff001fed94 = t307;
    *(uint8_t*)0x7fff001fed93 = t308;
    *(uint8_t*)0x7fff001fed92 = t309;
    *(uint8_t*)0x7fff001fed91 = t310;
    *(uint64_t*)0x7fff001fed90 = v3646;

    // 0x142b361ae: cmp rsi, rcx
    *(bytes<0>*)<sym> = t311;

    // 0x142b361b4: mov ebx, edx
    *(bytes<0>*)<sym> = t312;

    // 0x142b361b6: mov dword ptr [rbp - 0xf0], edx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = t313;
    *(uint32_t*)0x7fff001fed40 = t312;

    // 0x142b361f5: cmp rdi, rcx
    *(bytes<0>*)<sym> = t314;

    // 0x142b36200: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fee28 = t315;

    // 0x142b36206: and r11d, edx
    *(bytes<0>*)<sym> = t316;

    // 0x142b36209: and r11d, eax
    *(bytes<0>*)<sym> = t317;

    // 0x142b3620c: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t318;
    *(uint8_t*)0x7fff001fed26 = t319;
    *(uint8_t*)0x7fff001fed25 = t320;
    *(uint8_t*)0x7fff001fed24 = t321;
    *(uint8_t*)0x7fff001fed23 = t322;
    *(uint8_t*)0x7fff001fed22 = t323;
    *(uint8_t*)0x7fff001fed21 = t324;
    *(uint64_t*)0x7fff001fed20 = v3917;

    // 0x142b3626f: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3285;

    // 0x142b3628b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc0ec74f9721404d1;

    // 0x142b362c7: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v4024;

    // 0x142b362dd: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x58cfa5b643d7082c;

    // 0x142b362e6: mov dword ptr [rbp - 0xec], esi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x142b36325: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfaf3f66fa8d3387c;

    // 0x142b36331: mov dword ptr [rbp - 0xe8], esi
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x142b36340: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4288;

    // 0x142b36353: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xaa1f02b5ef34398e;

    // 0x142b363b6: mov dword ptr [rbp - 0xe4], ebx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x142b363d0: cmp rdi, rcx
    *(bytes<0>*)<sym> = t325;

    // 0x142b363e4: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t326;
    *(uint8_t*)0x7fff001fed2e = t327;
    *(uint8_t*)0x7fff001fed2d = t328;
    *(uint8_t*)0x7fff001fed2c = t329;
    *(uint8_t*)0x7fff001fed2b = t330;
    *(uint8_t*)0x7fff001fed2a = t331;
    *(uint8_t*)0x7fff001fed29 = t332;
    *(uint64_t*)0x7fff001fed28 = v3557;

    // 0x142b3640f: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t333;
    *(uint8_t*)0x7fff001fedb6 = t334;
    *(uint8_t*)0x7fff001fedb5 = t335;
    *(uint8_t*)0x7fff001fedb4 = t336;
    *(uint8_t*)0x7fff001fedb3 = t337;
    *(uint8_t*)0x7fff001fedb2 = t338;
    *(uint8_t*)0x7fff001fedb1 = t339;
    *(uint64_t*)0x7fff001fedb0 = v4454;

    // 0x142b36422: cmp r9, rcx
    *(bytes<0>*)<sym> = t340;

    // 0x142b36462: cmp r10, rcx
    *(bytes<0>*)<sym> = t341;

    // 0x142b3646d: and ecx, edi
    *(bytes<0>*)<sym> = t342;

    // 0x142b36471: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4663;

    // 0x142b3647b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4681;

    // 0x142b36485: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4694;

    // 0x142b36495: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t343;
    *(uint8_t*)0x7fff001fed06 = t344;
    *(uint8_t*)0x7fff001fed05 = t345;
    *(uint8_t*)0x7fff001fed04 = t346;
    *(uint8_t*)0x7fff001fed03 = t322;
    *(uint8_t*)0x7fff001fed02 = t323;
    *(uint8_t*)0x7fff001fed01 = t324;
    *(uint64_t*)0x7fff001fed00 = v4716;

    // 0x142b364a2: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t347;
    *(uint8_t*)0x7fff001fedae = t348;
    *(uint8_t*)0x7fff001fedad = t349;
    *(uint8_t*)0x7fff001fedac = t350;
    *(uint8_t*)0x7fff001fedab = t322;
    *(uint8_t*)0x7fff001fedaa = t323;
    *(uint8_t*)0x7fff001feda9 = t324;
    *(uint64_t*)0x7fff001feda8 = v4741;

    // 0x142b364b3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t351;
    *(uint8_t*)0x7fff001fed36 = t352;
    *(uint8_t*)0x7fff001fed35 = t353;
    *(uint8_t*)0x7fff001fed34 = t354;
    *(uint8_t*)0x7fff001fed33 = t355;
    *(uint8_t*)0x7fff001fed32 = t356;
    *(uint8_t*)0x7fff001fed31 = t357;
    *(uint64_t*)0x7fff001fed30 = v4761;

    // 0x142b364e1: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t358;
    *(uint8_t*)0x7fff001fecce = t359;
    *(uint8_t*)0x7fff001feccd = t360;
    *(uint8_t*)0x7fff001feccc = t361;
    *(uint8_t*)0x7fff001feccb = t362;
    *(uint8_t*)0x7fff001fecca = t363;
    *(uint8_t*)0x7fff001fecc9 = t364;
    *(uint64_t*)0x7fff001fecc8 = v4797;

    // 0x142b36501: cmp rax, r10
    *(bytes<0>*)<sym> = 0x58;

    // 0x142b36514: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4854;

    // 0x142b3652c: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4884;

    // 0x142b3653a: cmp rax, 0x60
    *(bytes<0>*)<sym> = 0x2c3a7f000;

    // 0x142b36559: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4952;

    // 0x142b3656a: cmp rax, r10
    *(bytes<0>*)<sym> = 0x68;

    // 0x142b36585: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5022;

    // 0x142b36590: cmp rax, r10
    *(bytes<0>*)<sym> = 0x70;

    // 0x142b365ab: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5088;

    // 0x142b365b6: cmp rax, r10
    *(bytes<0>*)<sym> = 0x78;

    // 0x142b365db: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0xe1;
    *(uint8_t*)0x7fff001fecf6 = 0xe7;
    *(uint8_t*)0x7fff001fecf5 = 0x74;
    *(uint8_t*)0x7fff001fecf4 = 0x7c;
    *(uint8_t*)0x7fff001fecf3 = 0x3c;
    *(uint8_t*)0x7fff001fecf2 = 0x77;
    *(uint8_t*)0x7fff001fecf1 = 0xfc;
    *(uint64_t*)0x7fff001fecf0 = v5163;

    // 0x142b365e5: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x80;

    // 0x142b36624: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x1e;
    *(uint8_t*)0x7fff001fedf6 = 0x19;
    *(uint8_t*)0x7fff001fedf5 = 0xb;
    *(uint8_t*)0x7fff001fedf4 = 0x82;
    *(uint64_t*)0x7fff001fedf0 = v5247;

    // 0x142b366a7: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t365;
    *(uint8_t*)0x7fff001fee06 = t366;
    *(uint8_t*)0x7fff001fee05 = t367;
    *(uint8_t*)0x7fff001fee04 = t368;
    *(uint8_t*)0x7fff001fee03 = t369;
    *(uint8_t*)0x7fff001fee02 = t370;
    *(uint8_t*)0x7fff001fee01 = t371;
    *(uint64_t*)0x7fff001fee00 = v5196;

    // 0x142b366f5: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xe1;
    *(uint8_t*)0x7fff001fecee = 0xe7;
    *(uint8_t*)0x7fff001feced = 0x74;
    *(uint8_t*)0x7fff001fecec = 0x7c;
    *(uint8_t*)0x7fff001feceb = 0x3c;
    *(uint8_t*)0x7fff001fecea = 0x77;
    *(uint8_t*)0x7fff001fece9 = 0xfc;
    *(uint64_t*)0x7fff001fece8 = v5501;

    // 0x142b3673b: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x2d;
    *(uint8_t*)0x7fff001fed16 = 0x67;
    *(uint8_t*)0x7fff001fed15 = 0x96;
    *(uint8_t*)0x7fff001fed14 = 0xb3;
    *(uint8_t*)0x7fff001fed13 = 0xe5;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xe;
    *(uint64_t*)0x7fff001fed10 = v5586;

    // 0x142b36746: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t372;
    *(uint8_t*)0x7fff001fee16 = t373;
    *(uint8_t*)0x7fff001fee15 = t374;
    *(uint8_t*)0x7fff001fee14 = t375;
    *(uint8_t*)0x7fff001fee13 = t376;
    *(uint8_t*)0x7fff001fee12 = t377;
    *(uint8_t*)0x7fff001fee11 = t378;
    *(uint64_t*)0x7fff001fee10 = v5599;

    // 0x142b3674e: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v5612;

    // 0x142b36756: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t379;
    *(uint8_t*)0x7fff001fedfe = t380;
    *(uint8_t*)0x7fff001fedfd = t381;
    *(uint8_t*)0x7fff001fedfc = t382;
    *(uint8_t*)0x7fff001fedfb = t383;
    *(uint8_t*)0x7fff001fedfa = t384;
    *(uint8_t*)0x7fff001fedf9 = t385;
    *(uint64_t*)0x7fff001fedf8 = v5625;

    // 0x142b36761: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x3d;
    *(uint64_t*)0x7fff001fee18 = v5638;

    // 0x142b3676c: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = t386;
    *(uint8_t*)0x7fff001fecde = t387;
    *(uint8_t*)0x7fff001fecdd = t388;
    *(uint8_t*)0x7fff001fecdc = t389;
    *(uint8_t*)0x7fff001fecdb = t390;
    *(uint8_t*)0x7fff001fecda = t391;
    *(uint8_t*)0x7fff001fecd9 = t392;
    *(uint64_t*)0x7fff001fecd8 = v5651;

    // 0x142b3677a: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = t393;
    *(uint8_t*)0x7fff001fecd6 = t394;
    *(uint8_t*)0x7fff001fecd5 = t395;
    *(uint8_t*)0x7fff001fecd4 = t396;
    *(uint8_t*)0x7fff001fecd3 = t397;
    *(uint8_t*)0x7fff001fecd2 = t398;
    *(uint8_t*)0x7fff001fecd1 = t399;
    *(uint64_t*)0x7fff001fecd0 = v5664;

    // 0x142b3678c: mov qword ptr [rax + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0x1d;
    *(uint8_t*)0x7fff001ff00e = 0xf3;
    *(uint8_t*)0x7fff001ff00d = 0xce;
    *(uint8_t*)0x7fff001ff00c = 0xd7;
    *(uint8_t*)0x7fff001ff00b = 0xad;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0xa0;
    *(uint64_t*)0x7fff001ff008 = v5679;

    // 0x142b367a6: cmp r9, rcx
    *(bytes<0>*)<sym> = t400;

    // 0x142b367bb: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5731;

    // 0x142b367ca: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5746;

    // 0x142b367d9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5761;

    // 0x142b367f4: and esi, ebx
    *(bytes<0>*)<sym> = t401;

    // 0x142b36837: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t402;
    *(uint8_t*)0x7fff001fed9e = t403;
    *(uint8_t*)0x7fff001fed9d = t404;
    *(uint8_t*)0x7fff001fed9c = t405;
    *(uint8_t*)0x7fff001fed9b = t406;
    *(uint8_t*)0x7fff001fed9a = t407;
    *(uint8_t*)0x7fff001fed99 = t408;
    *(uint64_t*)0x7fff001fed98 = v5849;

    // 0x142b36848: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t409;
    *(uint8_t*)0x7fff001fed7e = t410;
    *(uint8_t*)0x7fff001fed7d = t411;
    *(uint8_t*)0x7fff001fed7c = t412;
    *(uint8_t*)0x7fff001fed7b = t413;
    *(uint8_t*)0x7fff001fed7a = t414;
    *(uint8_t*)0x7fff001fed79 = t415;
    *(uint64_t*)0x7fff001fed78 = v5792;

    // 0x142b368bb: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x82;
    *(uint8_t*)0x7fff001fed96 = 0x85;
    *(uint8_t*)0x7fff001fed95 = 0x4f;
    *(uint8_t*)0x7fff001fed94 = 0xfc;
    *(uint8_t*)0x7fff001fed93 = 0xbf;
    *(uint8_t*)0x7fff001fed92 = 0xb6;
    *(uint8_t*)0x7fff001fed91 = 0x20;
    *(uint64_t*)0x7fff001fed90 = v5997;

    // 0x142b36920: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t416;
    *(uint8_t*)0x7fff001feda6 = t417;
    *(uint8_t*)0x7fff001feda5 = t418;
    *(uint8_t*)0x7fff001feda4 = t419;
    *(uint8_t*)0x7fff001feda3 = t420;
    *(uint8_t*)0x7fff001feda2 = t421;
    *(uint8_t*)0x7fff001feda1 = t422;
    *(uint64_t*)0x7fff001feda0 = v6110;

    // 0x142b36992: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t423;
    *(uint8_t*)0x7fff001fedde = t424;
    *(uint8_t*)0x7fff001feddd = t425;
    *(uint8_t*)0x7fff001feddc = t426;
    *(uint8_t*)0x7fff001feddb = t427;
    *(uint8_t*)0x7fff001fedda = t428;
    *(uint8_t*)0x7fff001fedd9 = t429;
    *(uint64_t*)0x7fff001fedd8 = v6236;

    // 0x142b369fd: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t430;
    *(uint8_t*)0x7fff001fedae = t431;
    *(uint8_t*)0x7fff001fedad = t432;
    *(uint8_t*)0x7fff001fedac = t433;
    *(uint8_t*)0x7fff001fedab = t434;
    *(uint8_t*)0x7fff001fedaa = t435;
    *(uint8_t*)0x7fff001feda9 = t436;
    *(uint64_t*)0x7fff001feda8 = v6345;

    // 0x142b36a4a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x65;
    *(uint8_t*)0x7fff001fedbe = 0x60;
    *(uint8_t*)0x7fff001fedbd = 0xfb;
    *(uint8_t*)0x7fff001fedbc = 0x71;
    *(uint8_t*)0x7fff001fedbb = 0x3f;
    *(uint8_t*)0x7fff001fedba = 0x11;
    *(uint8_t*)0x7fff001fedb9 = 0x3f;
    *(uint64_t*)0x7fff001fedb8 = v6415;

    // 0x142b36a6f: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t437;
    *(uint8_t*)0x7fff001fedb6 = t438;
    *(uint8_t*)0x7fff001fedb5 = t439;
    *(uint8_t*)0x7fff001fedb4 = t440;
    *(uint8_t*)0x7fff001fedb3 = t441;
    *(uint8_t*)0x7fff001fedb2 = t442;
    *(uint8_t*)0x7fff001fedb1 = t443;
    *(uint64_t*)0x7fff001fedb0 = v6486;

    // 0x142b36a88: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t444;
    *(uint8_t*)0x7fff001fedfe = t445;
    *(uint8_t*)0x7fff001fedfd = t446;
    *(uint8_t*)0x7fff001fedfc = t447;
    *(uint8_t*)0x7fff001fedfb = t448;
    *(uint8_t*)0x7fff001fedfa = t449;
    *(uint8_t*)0x7fff001fedf9 = t450;
    *(uint64_t*)0x7fff001fedf8 = v6521;

    // 0x142b36a9e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t451;
    *(uint8_t*)0x7fff001fee06 = t452;
    *(uint8_t*)0x7fff001fee05 = t453;
    *(uint8_t*)0x7fff001fee04 = t454;
    *(uint8_t*)0x7fff001fee03 = t455;
    *(uint8_t*)0x7fff001fee02 = t456;
    *(uint8_t*)0x7fff001fee01 = t457;
    *(uint64_t*)0x7fff001fee00 = v6556;

    // 0x142b36abc: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t458;
    *(uint8_t*)0x7fff001fed76 = t459;
    *(uint8_t*)0x7fff001fed75 = t460;
    *(uint8_t*)0x7fff001fed74 = t461;
    *(uint8_t*)0x7fff001fed73 = t462;
    *(uint8_t*)0x7fff001fed72 = t463;
    *(uint8_t*)0x7fff001fed71 = t464;
    *(uint64_t*)0x7fff001fed70 = v6585;

    // 0x142b36ada: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6617;

    // 0x142b36b06: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t465;
    *(uint8_t*)0x7fff001fee0e = t466;
    *(uint8_t*)0x7fff001fee0d = t467;
    *(uint8_t*)0x7fff001fee0c = t468;
    *(uint8_t*)0x7fff001fee0b = t469;
    *(uint8_t*)0x7fff001fee0a = t470;
    *(uint8_t*)0x7fff001fee09 = t471;
    *(uint64_t*)0x7fff001fee08 = v6678;

    // 0x142b36b45: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6754;

    // 0x142b36b63: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t472;
    *(uint8_t*)0x7fff001fed86 = t473;
    *(uint8_t*)0x7fff001fed85 = t474;
    *(uint8_t*)0x7fff001fed84 = t475;
    *(uint8_t*)0x7fff001fed83 = t476;
    *(uint8_t*)0x7fff001fed82 = t477;
    *(uint8_t*)0x7fff001fed81 = t478;
    *(uint64_t*)0x7fff001fed80 = v6793;

    // 0x142b36bb9: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x142b36bc7: cmp r14d, esi
    *(bytes<0>*)<sym> = 0xeb06e8;

    // 0x142b36bd6: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b36bdc: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6978;

    // 0x142b36c3b: cmp qword ptr [rbp - 0x70], r12
    *(bytes<0>*)<sym> = v6754;

    // 0x142b36c43: cmp rcx, r12
    *(bytes<0>*)<sym> = v6821;

    // 0x142b36c6b: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b36c78: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b36c81: cmp esi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x1bc88f4;

    // 0x142b36ca9: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x50;
    *(uint8_t*)0x7fff001fee16 = 0xaf;
    *(uint8_t*)0x7fff001fee15 = 0x79;
    *(uint8_t*)0x7fff001fee14 = 0x11;
    *(uint8_t*)0x7fff001fee13 = 0xe8;
    *(uint8_t*)0x7fff001fee12 = 0xeb;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint64_t*)0x7fff001fee10 = v7318;

    // 0x142b36cfb: cmp eax, edx
    *(bytes<0>*)<sym> = 0x114f918;

    // 0x142b36d1d: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x43770b;

    // 0x142b36d2b: cmp r15d, 0x43770c
    *(bytes<0>*)<sym> = 0xffbc88f5;

    // 0x142b36e41: cmp r8, rax
    *(bytes<0>*)<sym> = 0x155075853f815ebc;

    // 0x142b36e5b: mov qword ptr [r8], rcx
    *(uint8_t*)0x7fff001fee47 = t479;
    *(uint8_t*)0x7fff001fee46 = t480;
    *(uint8_t*)0x7fff001fee45 = t481;
    *(uint8_t*)0x7fff001fee44 = t482;
    *(uint8_t*)0x7fff001fee43 = t483;
    *(uint8_t*)0x7fff001fee42 = t484;
    *(uint8_t*)0x7fff001fee41 = t485;
    *(uint64_t*)0x7fff001fee40 = v7894;

    // 0x142b36e65: mov qword ptr [r8 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t486;
    *(uint8_t*)0x7fff001fee4e = t487;
    *(uint8_t*)0x7fff001fee4d = t488;
    *(uint8_t*)0x7fff001fee4c = t489;
    *(uint8_t*)0x7fff001fee4b = t490;
    *(uint8_t*)0x7fff001fee4a = t491;
    *(uint8_t*)0x7fff001fee49 = t492;
    *(uint64_t*)0x7fff001fee48 = v7907;

    // 0x142b36e6d: mov qword ptr [r8 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t493;
    *(uint8_t*)0x7fff001fee8e = t494;
    *(uint8_t*)0x7fff001fee8d = t495;
    *(uint8_t*)0x7fff001fee8c = t496;
    *(uint8_t*)0x7fff001fee8b = t497;
    *(uint8_t*)0x7fff001fee8a = t498;
    *(uint8_t*)0x7fff001fee89 = t499;
    *(uint64_t*)0x7fff001fee88 = v7920;

    // 0x142b36e75: mov qword ptr [r8 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t500;
    *(uint8_t*)0x7fff001fee96 = t501;
    *(uint8_t*)0x7fff001fee95 = t502;
    *(uint8_t*)0x7fff001fee94 = t503;
    *(uint8_t*)0x7fff001fee93 = t504;
    *(uint8_t*)0x7fff001fee92 = t505;
    *(uint8_t*)0x7fff001fee91 = t506;
    *(uint64_t*)0x7fff001fee90 = v7933;

    // 0x142b36e7d: mov qword ptr [r8 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t507;
    *(uint8_t*)0x7fff001feece = t508;
    *(uint8_t*)0x7fff001feecd = t509;
    *(uint8_t*)0x7fff001feecc = t510;
    *(uint8_t*)0x7fff001feecb = t511;
    *(uint8_t*)0x7fff001feeca = t512;
    *(uint8_t*)0x7fff001feec9 = t513;
    *(uint64_t*)0x7fff001feec8 = v7946;

    // 0x142b36e8b: mov qword ptr [r8 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t514;
    *(uint8_t*)0x7fff001feeee = t515;
    *(uint8_t*)0x7fff001feeed = t516;
    *(uint8_t*)0x7fff001feeec = t517;
    *(uint8_t*)0x7fff001feeeb = t518;
    *(uint8_t*)0x7fff001feeea = t519;
    *(uint8_t*)0x7fff001feee9 = t520;
    *(uint64_t*)0x7fff001feee8 = v7959;

    // 0x142b36e99: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t521;
    *(uint8_t*)0x7fff001fef2e = t522;
    *(uint8_t*)0x7fff001fef2d = t523;
    *(uint8_t*)0x7fff001fef2c = t524;
    *(uint8_t*)0x7fff001fef2b = t525;
    *(uint8_t*)0x7fff001fef2a = t526;
    *(uint8_t*)0x7fff001fef29 = t527;
    *(uint64_t*)0x7fff001fef28 = v7972;

    // 0x142b36ef3: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t528;
    *(uint8_t*)0x7fff001fef36 = t529;
    *(uint8_t*)0x7fff001fef35 = t530;
    *(uint8_t*)0x7fff001fef34 = t531;
    *(uint8_t*)0x7fff001fef33 = t532;
    *(uint8_t*)0x7fff001fef32 = t533;
    *(uint8_t*)0x7fff001fef31 = t534;
    *(uint64_t*)0x7fff001fef30 = v8070;

    // 0x142b36f19: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t535;
    *(uint8_t*)0x7fff001fef96 = t536;
    *(uint8_t*)0x7fff001fef95 = t537;
    *(uint8_t*)0x7fff001fef94 = t538;
    *(uint8_t*)0x7fff001fef93 = t539;
    *(uint8_t*)0x7fff001fef92 = t540;
    *(uint8_t*)0x7fff001fef91 = t541;
    *(uint64_t*)0x7fff001fef90 = v8107;

    // 0x142b36f38: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t542;
    *(uint8_t*)0x7fff001fef9e = t543;
    *(uint8_t*)0x7fff001fef9d = t544;
    *(uint8_t*)0x7fff001fef9c = t545;
    *(uint8_t*)0x7fff001fef9b = t546;
    *(uint8_t*)0x7fff001fef9a = t547;
    *(uint8_t*)0x7fff001fef99 = t548;
    *(uint64_t*)0x7fff001fef98 = v8142;

    // 0x142b36fa1: mov qword ptr [r8 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t549;
    *(uint8_t*)0x7fff001fefb6 = t550;
    *(uint8_t*)0x7fff001fefb5 = t551;
    *(uint8_t*)0x7fff001fefb4 = t552;
    *(uint8_t*)0x7fff001fefb3 = t553;
    *(uint8_t*)0x7fff001fefb2 = t554;
    *(uint8_t*)0x7fff001fefb1 = t555;
    *(uint64_t*)0x7fff001fefb0 = v8254;

    // 0x142b36fc3: mov ecx, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t312;

    // 0x142b36fc9: and ecx, dword ptr [rbp - 0x128]
    *(bytes<0>*)<sym> = t556;

    // 0x142b36fcf: mov eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t315;

    // 0x142b36fd2: and eax, dword ptr [rbp - 0xf4]
    *(bytes<0>*)<sym> = t557;

    // 0x142b36fd8: and eax, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x142b36fdc: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = t559;
    *(uint8_t*)0x7fff001fee2a = t560;
    *(uint8_t*)0x7fff001fee29 = t561;
    *(uint32_t*)0x7fff001fee28 = v8315;

    // 0x142b36ff2: mov dword ptr [rbp - 0x10], edi
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x142b37008: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x142b37025: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x142b3704c: mov r15d, edx
    *(bytes<0>*)<sym> = t562;

    // 0x142b37055: imul r15d, esi
    *(bytes<0>*)<sym> = t563;

    // 0x142b3707b: sub r12d, r15d
    *(bytes<0>*)<sym> = t564;

    // 0x142b37088: sub r13d, r15d
    *(bytes<0>*)<sym> = t565;

    // 0x142b37092: sub r14d, r15d
    *(bytes<0>*)<sym> = t566;

    // 0x142b37095: mov eax, r8d
    *(bytes<0>*)<sym> = t567;

    // 0x142b37098: sub eax, r15d
    *(bytes<0>*)<sym> = t568;

    // 0x142b370b7: add r14d, 0x4c9f4059
    *(bytes<0>*)<sym> = t569;

    // 0x142b370de: mov dword ptr [r12 + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = t570;
    *(uint8_t*)0x7fff001fefda = t571;
    *(uint8_t*)0x7fff001fefd9 = t572;
    *(uint32_t*)0x7fff001fefd8 = v8467;

    // 0x142b370ee: sub edx, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x142b370f0: imul edx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t574;

    // 0x142b370fa: sub r10d, edx
    *(bytes<0>*)<sym> = t575;

    // 0x142b37105: sub edi, edx
    *(bytes<0>*)<sym> = t576;

    // 0x142b37128: sub ebx, edx
    *(bytes<0>*)<sym> = t577;

    // 0x142b3712e: sub r8d, edx
    *(bytes<0>*)<sym> = t578;

    // 0x142b37151: mov dword ptr [r12 + 0x19c], r8d
    *(uint8_t*)0x7fff001fefdf = t579;
    *(uint8_t*)0x7fff001fefde = t580;
    *(uint8_t*)0x7fff001fefdd = t581;
    *(uint8_t*)0x7fff001fefdc = t582;
    *(uint32_t*)0x7fff001fefdc = v8697;

    // 0x142b37172: mov dword ptr [r12 + 0x1a0], esi
    *(uint8_t*)0x7fff001fefe3 = 0x43;
    *(uint8_t*)0x7fff001fefe2 = 0x21;
    *(uint8_t*)0x7fff001fefe1 = 0x4e;
    *(uint8_t*)0x7fff001fefe0 = 0xc2;
    *(uint32_t*)0x7fff001fefe0 = 0x43214ec2;

    // 0x142b3717e: mov dword ptr [r12 + 0x1a4], edx
    *(uint8_t*)0x7fff001fefe7 = 0xef;
    *(uint8_t*)0x7fff001fefe6 = 0x42;
    *(uint8_t*)0x7fff001fefe5 = 0x9;
    *(uint8_t*)0x7fff001fefe4 = 0x48;
    *(uint32_t*)0x7fff001fefe4 = 0xef420948;

    // 0x142b37190: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t583;
    *(uint8_t*)0x7fff001fefee = t584;
    *(uint8_t*)0x7fff001fefed = t585;
    *(uint8_t*)0x7fff001fefec = t586;
    *(uint8_t*)0x7fff001fefeb = t587;
    *(uint8_t*)0x7fff001fefea = t588;
    *(uint8_t*)0x7fff001fefe9 = t589;
    *(uint64_t*)0x7fff001fefe8 = v8946;

    // 0x140390fac: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf;
    *(uint64_t*)0x7fff001fee38 = 0x140390fb1;

    // 0x140390fb9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf;
    *(uint64_t*)0x7fff001feff8 = 0x140390fbd;

    // 0x1df3ced7ad02a005: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t590;
    *(uint8_t*)0x1df3ced7ad02a005 = t590;

    // 0x1df3ced7ad02a007: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t591;
    *(uint8_t*)0x1df3ced7ad02a005 = t591;

    // 0x1df3ced7ad02a009: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t592;
    *(uint8_t*)0x1df3ced7ad02a005 = t592;

    // 0x1df3ced7ad02a00b: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t593;
    *(uint8_t*)0x1df3ced7ad02a005 = t593;

    // 0x1df3ced7ad02a00d: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t594;
    *(uint8_t*)0x1df3ced7ad02a005 = t594;

    // 0x1df3ced7ad02a00f: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t595;
    *(uint8_t*)0x1df3ced7ad02a005 = t595;

    // 0x1df3ced7ad02a011: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t596;
    *(uint8_t*)0x1df3ced7ad02a005 = t596;

    // 0x1df3ced7ad02a013: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t597;
    *(uint8_t*)0x1df3ced7ad02a005 = t597;

    // 0x1df3ced7ad02a015: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t598;
    *(uint8_t*)0x1df3ced7ad02a005 = t598;

    // 0x1df3ced7ad02a017: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t599;
    *(uint8_t*)0x1df3ced7ad02a005 = t599;

    // 0x1df3ced7ad02a019: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t600;
    *(uint8_t*)0x1df3ced7ad02a005 = t600;

    // 0x1df3ced7ad02a01b: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t601;
    *(uint8_t*)0x1df3ced7ad02a005 = t601;

    // 0x1df3ced7ad02a01d: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t602;
    *(uint8_t*)0x1df3ced7ad02a005 = t602;

    // 0x1df3ced7ad02a01f: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t603;
    *(uint8_t*)0x1df3ced7ad02a005 = t603;

    // 0x1df3ced7ad02a021: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t604;
    *(uint8_t*)0x1df3ced7ad02a005 = t604;

    // 0x1df3ced7ad02a023: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t605;
    *(uint8_t*)0x1df3ced7ad02a005 = t605;

    // 0x1df3ced7ad02a025: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t606;
    *(uint8_t*)0x1df3ced7ad02a005 = t606;

    // 0x1df3ced7ad02a027: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t607;
    *(uint8_t*)0x1df3ced7ad02a005 = t607;

    // 0x1df3ced7ad02a029: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t608;
    *(uint8_t*)0x1df3ced7ad02a005 = t608;

    // 0x1df3ced7ad02a02b: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t609;
    *(uint8_t*)0x1df3ced7ad02a005 = t609;

    // 0x1df3ced7ad02a02d: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t610;
    *(uint8_t*)0x1df3ced7ad02a005 = t610;

    // 0x1df3ced7ad02a02f: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t611;
    *(uint8_t*)0x1df3ced7ad02a005 = t611;

    // 0x1df3ced7ad02a031: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t612;
    *(uint8_t*)0x1df3ced7ad02a005 = t612;

    // 0x1df3ced7ad02a033: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t613;
    *(uint8_t*)0x1df3ced7ad02a005 = t613;

    // 0x1df3ced7ad02a035: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t614;
    *(uint8_t*)0x1df3ced7ad02a005 = t614;

    // 0x1df3ced7ad02a037: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t615;
    *(uint8_t*)0x1df3ced7ad02a005 = t615;

    // 0x1df3ced7ad02a039: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t616;
    *(uint8_t*)0x1df3ced7ad02a005 = t616;

    // 0x1df3ced7ad02a03b: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t617;
    *(uint8_t*)0x1df3ced7ad02a005 = t617;

    // 0x1df3ced7ad02a03d: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t618;
    *(uint8_t*)0x1df3ced7ad02a005 = t618;

    // 0x1df3ced7ad02a03f: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t619;
    *(uint8_t*)0x1df3ced7ad02a005 = t619;

    // 0x1df3ced7ad02a041: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t620;
    *(uint8_t*)0x1df3ced7ad02a005 = t620;

    // 0x1df3ced7ad02a043: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t621;
    *(uint8_t*)0x1df3ced7ad02a005 = t621;

    // 0x1df3ced7ad02a045: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t622;
    *(uint8_t*)0x1df3ced7ad02a005 = t622;

    // 0x1df3ced7ad02a047: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t623;
    *(uint8_t*)0x1df3ced7ad02a005 = t623;

    // 0x1df3ced7ad02a049: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t624;
    *(uint8_t*)0x1df3ced7ad02a005 = t624;

    // 0x1df3ced7ad02a04b: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t625;
    *(uint8_t*)0x1df3ced7ad02a005 = t625;

    // 0x1df3ced7ad02a04d: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t626;
    *(uint8_t*)0x1df3ced7ad02a005 = t626;

    // 0x1df3ced7ad02a04f: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t627;
    *(uint8_t*)0x1df3ced7ad02a005 = t627;

    // 0x1df3ced7ad02a051: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t628;
    *(uint8_t*)0x1df3ced7ad02a005 = t628;

    // 0x1df3ced7ad02a053: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t629;
    *(uint8_t*)0x1df3ced7ad02a005 = t629;

    // 0x1df3ced7ad02a055: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t630;
    *(uint8_t*)0x1df3ced7ad02a005 = t630;

    // 0x1df3ced7ad02a057: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t631;
    *(uint8_t*)0x1df3ced7ad02a005 = t631;

    // 0x1df3ced7ad02a059: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t632;
    *(uint8_t*)0x1df3ced7ad02a005 = t632;
```
