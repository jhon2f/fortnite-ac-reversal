# Devirtualized pseudocode — chain driver_140476210

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140476210` |
| seed | `0xc293da99b88f9573` |
| insns_emulated | `3347` |
| expected_insns | `666` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1476` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 630 |
| raw mem_writes | 6289 |
| stmts after lifting | 1765 |
| constant-only writes before fold | 841 |
| constant-only writes after fold  | 841 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 349 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1478
```

## CSE common sub-expressions

```
    t1 = (v3391 >> 0x20)
    t2 = (v3358 & v3416)
    t3 = (v3345 >> 0x21)
    t4 = zext<?>(v3447)
    t5 = (v3360 & v3416)
    t6 = (v3471 << 0x21)
    t7 = (v3587 | v3456)
    t8 = (v3620 - v3612)
    t9 = (v3630 + v3622)
   t10 = (v3642 + v3650)
   t11 = (v3675 ^ v3673)
   t12 = (v3677 * v3673)
   t13 = (v3688 >> 0x3c)
   t14 = (v3697 >> 0x20)
   t15 = (v3699 >> (zext<64>(extract<7:0>(v3690)) & 0x3f))
   t16 = (v3715 ^ v3713)
   t17 = (v3717 * v3713)
   t18 = (v3728 >> 0x3c)
   t19 = (v3737 >> 0x20)
   t20 = (v3739 >> (zext<64>(extract<7:0>(v3730)) & 0x3f))
   t21 = (v3706 ^ v3684)
   t22 = (v3753 * v3673)
   t23 = (v3746 ^ v3724)
   t24 = (v3764 * v3713)
   t25 = (v3777 ^ v3775)
   t26 = (v3779 * v3775)
   t27 = (v3790 >> 0x3c)
   t28 = (v3799 >> 0x20)
   t29 = (v3801 >> (zext<64>(extract<7:0>(v3792)) & 0x3f))
   t30 = (v3808 ^ v3786)
   t31 = (v3815 * v3775)
   t32 = (v3822 ^ v3760)
   t33 = (v3835 ^ v3833)
   t34 = (v3848 * v3833)
   t35 = (v3859 >> 0x3c)
   t36 = (v3868 >> 0x20)
   t37 = (v3870 >> (zext<64>(extract<7:0>(v3861)) & 0x3f))
   t38 = (v3884 ^ v3826)
   t39 = (v3877 ^ v3855)
   t40 = (v3893 * v3833)
   t41 = (v3900 ^ v3760)
   t42 = (v3911 ^ v3904)
   t43 = (v3771 ^ v3760)
   t44 = (v3938 + v3920)
   t45 = (v3913 | v3886)
   t46 = concat(0x0, ((v3960 == 1) ? 0x1 : 0x0))
   t47 = (v3518 ^ v3964)
   t48 = (v3966 * v3964)
   t49 = (v3977 >> 0x3c)
   t50 = (v3986 >> 0x20)
   t51 = (v3988 >> (zext<64>(extract<7:0>(v3979)) & 0x3f))
   t52 = (v3995 ^ v3973)
   t53 = (v4002 * v3964)
   t54 = (v4009 ^ v3760)
   t55 = concat(0x0, ((v4035 == 1) ? 0x1 : 0x0))
   t56 = (v4045 ^ v4041)
   t57 = (v4047 * v4041)
   t58 = (v4058 >> 0x3c)
   t59 = (v4067 >> 0x20)
   t60 = (v4069 >> (zext<64>(extract<7:0>(v4060)) & 0x3f))
   t61 = zext<?>(v4098)
   t62 = (v4076 ^ v4054)
   t63 = (v4117 * v4041)
   t64 = (v4130 ^ v4128)
   t65 = (v4132 * v4128)
   t66 = (v4143 >> 0x3c)
   t67 = (v4152 >> 0x20)
   t68 = (v4154 >> (zext<64>(extract<7:0>(v4145)) & 0x3f))
   t69 = (v4161 ^ v4139)
   t70 = (v4168 * v4128)
   t71 = (v4175 ^ v4124)
   t72 = (v4188 ^ v4186)
   t73 = (v4190 * v4186)
   t74 = (v4201 >> 0x3c)
   t75 = (v4210 >> 0x20)
   t76 = (v4212 >> (zext<64>(extract<7:0>(v4203)) & 0x3f))
   t77 = (v4226 ^ v4179)
   t78 = (v4219 ^ v4197)
   t79 = (v4248 * v4186)
   t80 = (v4255 ^ v4124)
   t81 = (v4268 ^ v4266)
   t82 = (v4283 * v4266)
   t83 = (v4294 >> 0x3c)
   t84 = (v4303 >> 0x20)
   t85 = (v4305 >> (zext<64>(extract<7:0>(v4296)) & 0x3f))
   t86 = (v4319 ^ v4259)
   t87 = (v4312 ^ v4290)
   t88 = (v4339 * v4266)
   t89 = (v4346 ^ v4124)
   t90 = (v4357 ^ v4350)
   t91 = (v3940 * v4099)
   t92 = (v4394 - v4366)
   t93 = (v4321 | v4235)
   t94 = (v4408 | v4359)
   t95 = concat(0x0, ((v4420 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v4426)
   t97 = (v4449 ^ v4447)
   t98 = (v4451 * v4447)
   t99 = (v4462 >> 0x3c)
  t100 = (v4471 >> 0x20)
  t101 = (v4473 >> (zext<64>(extract<7:0>(v4464)) & 0x3f))
  t102 = (v4480 ^ v4458)
  t103 = (v4487 * v4447)
  t104 = (v4494 ^ v4124)
  t105 = (v4404 + v4366)
  t106 = (v4498 - v4505)
  t107 = (v4521 + v4513)
  t108 = (v4523 * v4434)
  t109 = (v4577 - v4505)
  t110 = (v4579 - v4531)
  t111 = (v4921 - v4505)
  t112 = (v4923 - v4531)
  t113 = (v4931 - v4755)
  t114 = (v4947 + v4939)
  t115 = (v4505 + v3479)
  t116 = (v4957 + v4531)
  t117 = (v4965 + v4755)
  t118 = (v4981 + v4973)
  t119 = (v5027 - v5029)
  t120 = (v5039 | v4376)
  t121 = (v5031 * v5041)
  t122 = (v5065 - v5029)
  t123 = (v5029 + v5048)
  t124 = (v5067 - v5048)
  t125 = (v5124 + v5075)
  t126 = (v5149 - v5151)
  t127 = (v5153 + v5140)
  t128 = (v5169 + v5161)
  t129 = (v5171 * v5052)
  t130 = -(v5151)
  t131 = (v5204 - v5198)
  t132 = (v5220 + v5198)
  t133 = (v5224 + v5151)
  t134 = (v4359 | v4321)
  t135 = (v5270 | v4228)
  t136 = concat(0x63462e34e3fc50, ((v5295 == 0) ? 0x1 : 0x0))
  t137 = concat(0x63462e34e3fc50, (((v5295 == 0) ? 0x1 : 0x0) & 0x8e))
  t138 = zext<?>(v5314)
  t139 = (v5315 | v5117)
  t140 = (v5262 * v5328)
  t141 = (v5335 + v3215)
  t142 = (v5360 + v5362)
  t143 = (v5364 - v5250)
  t144 = (v5372 * v5339)
  t145 = (v5380 + v5025)
  t146 = (v5403 - v5405)
  t147 = (v5415 + v5405)
  t148 = (v5438 * v5440)
  t149 = (v5460 - v5456)
  t150 = (v5500 & v5496)
  t151 = (v5502 + v5502)
  t152 = (v5496 + v5498)
  t153 = (v5517 - v5509)
  t154 = (v5525 & v5535)
  t155 = (v5527 & v5535)
  t156 = (v5551 >> 0x27)
  t157 = (v5498 >> 0x26)
  t158 = zext<?>(v5567)
  t159 = concat(0x0, (((~(v5584) & ~(v5588)) == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v5609)
  t161 = zext<?>(v5712)
  t162 = zext<?>(v5721)
  t163 = zext<?>(v5730)
  t164 = (v5731 << 0x27)
  t165 = (v5739 | v5544)
  t166 = (v5753 - v5746)
  t167 = (v5755 * v5328)
  t168 = (v5763 + v5746)
  t169 = (v5788 - v5795)
  t170 = (v5805 + v5797)
  t171 = (v5817 + v5795)
  t172 = (v5746 - v5840)
  t173 = (v5842 * v5041)
  t174 = -(v5840)
  t175 = (v5840 + v5850)
  t176 = (v5854 - v5850)
  t177 = (v5878 + v5862)
  t178 = (v5901 + v3920)
  t179 = (v5903 * v5911)
  t180 = (v4914 - v5913)
  t181 = (v5925 + v5917)
  t182 = (v5913 + v3479)
  t183 = (v5943 + v5935)
  t184 = (v5978 * v5911)
  t185 = (v5984 * v5911)
  t186 = (v5990 + v5986)
  t187 = (v5986 - v6000)
  t188 = (v6012 + v6004)
  t189 = (v6014 * v4427)
  t190 = (v6004 - v6022)
  t191 = (v6034 + v6026)
  t192 = (v6026 - v6044)
  t193 = (v6056 + v6048)
  t194 = (v5980 + v3522)
  t195 = (v6070 + v6000)
  t196 = (v6078 + v6022)
  t197 = (v6086 + v6044)
  t198 = (v6110 + v6102)
  t199 = (v6112 + v5627)
  t200 = extract<63:56>(v2048)
  t201 = extract<55:48>(v2048)
  t202 = extract<47:40>(v2048)
  t203 = extract<39:32>(v2048)
  t204 = extract<31:24>(v2048)
  t205 = extract<23:16>(v2048)
  t206 = extract<15:8>(v2048)
  t207 = extract<63:56>(v2050)
  t208 = extract<55:48>(v2050)
  t209 = extract<47:40>(v2050)
  t210 = extract<39:32>(v2050)
  t211 = extract<31:24>(v2050)
  t212 = extract<23:16>(v2050)
  t213 = extract<15:8>(v2050)
  t214 = extract<63:56>(v2054)
  t215 = extract<55:48>(v2054)
  t216 = extract<47:40>(v2054)
  t217 = extract<39:32>(v2054)
  t218 = extract<31:24>(v2054)
  t219 = extract<23:16>(v2054)
  t220 = extract<15:8>(v2054)
  t221 = extract<63:56>(v2058)
  t222 = extract<55:48>(v2058)
  t223 = extract<47:40>(v2058)
  t224 = extract<39:32>(v2058)
  t225 = extract<31:24>(v2058)
  t226 = extract<23:16>(v2058)
  t227 = extract<15:8>(v2058)
  t228 = extract<63:56>(v2056)
  t229 = extract<55:48>(v2056)
  t230 = extract<47:40>(v2056)
  t231 = extract<39:32>(v2056)
  t232 = extract<31:24>(v2056)
  t233 = extract<23:16>(v2056)
  t234 = extract<15:8>(v2056)
  t235 = extract<63:56>(v2051)
  t236 = extract<55:48>(v2051)
  t237 = extract<47:40>(v2051)
  t238 = extract<39:32>(v2051)
  t239 = extract<31:24>(v2051)
  t240 = extract<23:16>(v2051)
  t241 = extract<15:8>(v2051)
  t242 = extract<63:56>(v2053)
  t243 = extract<55:48>(v2053)
  t244 = extract<47:40>(v2053)
  t245 = extract<39:32>(v2053)
  t246 = extract<31:24>(v2053)
  t247 = extract<23:16>(v2053)
  t248 = extract<15:8>(v2053)
  t249 = extract<63:56>(v2055)
  t250 = extract<55:48>(v2055)
  t251 = extract<47:40>(v2055)
  t252 = extract<39:32>(v2055)
  t253 = extract<31:24>(v2055)
  t254 = extract<23:16>(v2055)
  t255 = extract<15:8>(v2055)
  t256 = extract<63:56>(v2057)
  t257 = extract<55:48>(v2057)
  t258 = extract<47:40>(v2057)
  t259 = extract<39:32>(v2057)
  t260 = extract<31:24>(v2057)
  t261 = extract<23:16>(v2057)
  t262 = extract<15:8>(v2057)
  t263 = extract<63:56>(v2403)
  t264 = extract<55:48>(v2403)
  t265 = extract<47:40>(v2403)
  t266 = extract<39:32>(v2403)
  t267 = extract<31:24>(v2403)
  t268 = extract<23:16>(v2403)
  t269 = extract<15:8>(v2403)
  t270 = extract<63:56>(v2059)
  t271 = extract<55:48>(v2059)
  t272 = extract<47:40>(v2059)
  t273 = extract<39:32>(v2059)
  t274 = extract<31:24>(v2059)
  t275 = extract<23:16>(v2059)
  t276 = extract<15:8>(v2059)
  t277 = extract<63:56>(v2049)
  t278 = extract<55:48>(v2049)
  t279 = extract<47:40>(v2049)
  t280 = extract<39:32>(v2049)
  t281 = extract<31:24>(v2049)
  t282 = extract<23:16>(v2049)
  t283 = extract<15:8>(v2049)
  t284 = extract<63:56>(v3324)
  t285 = extract<55:48>(v3324)
  t286 = extract<47:40>(v3324)
  t287 = extract<39:32>(v3324)
  t288 = extract<31:24>(v3324)
  t289 = extract<23:16>(v3324)
  t290 = extract<15:8>(v3324)
  t291 = (extract<31:0>(v3432) + zext<?>(v3441))
  t292 = extract<63:56>(v3492)
  t293 = extract<55:48>(v3492)
  t294 = extract<47:40>(v3492)
  t295 = extract<39:32>(v3492)
  t296 = extract<31:24>(v3492)
  t297 = extract<23:16>(v3492)
  t298 = extract<15:8>(v3492)
  t299 = extract<63:56>(v3505)
  t300 = extract<55:48>(v3505)
  t301 = extract<47:40>(v3505)
  t302 = extract<39:32>(v3505)
  t303 = extract<31:24>(v3505)
  t304 = extract<23:16>(v3505)
  t305 = extract<15:8>(v3505)
  t306 = extract<63:56>(v3535)
  t307 = extract<55:48>(v3535)
  t308 = extract<47:40>(v3535)
  t309 = extract<39:32>(v3535)
  t310 = extract<31:24>(v3535)
  t311 = extract<23:16>(v3535)
  t312 = extract<15:8>(v3535)
  t313 = extract<63:56>(v3548)
  t314 = extract<55:48>(v3548)
  t315 = extract<47:40>(v3548)
  t316 = extract<39:32>(v3548)
  t317 = extract<31:24>(v3548)
  t318 = extract<23:16>(v3548)
  t319 = extract<15:8>(v3548)
  t320 = extract<63:56>(v3563)
  t321 = extract<55:48>(v3563)
  t322 = extract<47:40>(v3563)
  t323 = extract<39:32>(v3563)
  t324 = extract<31:24>(v3563)
  t325 = extract<23:16>(v3563)
  t326 = extract<15:8>(v3563)
  t327 = extract<63:56>(v3561)
  t328 = extract<55:48>(v3561)
  t329 = extract<47:40>(v3561)
  t330 = extract<39:32>(v3561)
  t331 = extract<31:24>(v3561)
  t332 = extract<23:16>(v3561)
  t333 = extract<15:8>(v3561)
  t334 = extract<63:56>(v3594)
  t335 = extract<55:48>(v3594)
  t336 = extract<47:40>(v3594)
  t337 = extract<39:32>(v3594)
  t338 = extract<31:24>(v3594)
  t339 = extract<23:16>(v3594)
  t340 = extract<15:8>(v3594)
  t341 = extract<63:56>(v3654)
  t342 = extract<55:48>(v3654)
  t343 = extract<47:40>(v3654)
  t344 = extract<39:32>(v3654)
  t345 = extract<31:24>(v3654)
  t346 = extract<23:16>(v3654)
  t347 = extract<15:8>(v3654)
  t348 = extract<63:56>(v3518)
  t349 = extract<55:48>(v3518)
  t350 = extract<47:40>(v3518)
  t351 = extract<39:32>(v3518)
  t352 = extract<31:24>(v3518)
  t353 = extract<23:16>(v3518)
  t354 = extract<15:8>(v3518)
  t355 = extract<63:56>(v3920)
  t356 = extract<55:48>(v3920)
  t357 = extract<47:40>(v3920)
  t358 = extract<39:32>(v3920)
  t359 = extract<31:24>(v3920)
  t360 = extract<23:16>(v3920)
  t361 = extract<15:8>(v3920)
  t362 = (v4013 - v4020)
  t363 = (extract<31:0>(v4039) & extract<31:0>(v3962))
  t364 = extract<63:56>(v4099)
  t365 = extract<55:48>(v4099)
  t366 = extract<47:40>(v4099)
  t367 = extract<39:32>(v4099)
  t368 = extract<31:24>(v4098)
  t369 = extract<23:16>(v4098)
  t370 = extract<15:8>(v4098)
  t371 = extract<63:56>(v4228)
  t372 = extract<55:48>(v4228)
  t373 = extract<47:40>(v4228)
  t374 = extract<39:32>(v4228)
  t375 = extract<31:24>(v4228)
  t376 = extract<23:16>(v4228)
  t377 = extract<15:8>(v4228)
  t378 = extract<63:56>(v4043)
  t379 = extract<55:48>(v4043)
  t380 = extract<47:40>(v4043)
  t381 = extract<39:32>(v4043)
  t382 = extract<31:24>(v4043)
  t383 = extract<23:16>(v4043)
  t384 = extract<15:8>(v4043)
  t385 = extract<63:56>(v4321)
  t386 = extract<55:48>(v4321)
  t387 = extract<47:40>(v4321)
  t388 = extract<39:32>(v4321)
  t389 = extract<31:24>(v4321)
  t390 = extract<23:16>(v4321)
  t391 = extract<15:8>(v4321)
  t392 = (extract<31:0>(v4424) & 0x1)
  t393 = extract<63:56>(v4427)
  t394 = extract<55:48>(v4427)
  t395 = extract<47:40>(v4427)
  t396 = extract<39:32>(v4427)
  t397 = extract<31:24>(v4426)
  t398 = extract<23:16>(v4426)
  t399 = extract<15:8>(v4426)
  t400 = extract<63:56>(v5006)
  t401 = extract<55:48>(v5006)
  t402 = extract<47:40>(v5006)
  t403 = extract<39:32>(v5006)
  t404 = extract<31:24>(v5006)
  t405 = extract<23:16>(v5006)
  t406 = extract<15:8>(v5006)
  t407 = extract<63:56>(v5041)
  t408 = extract<55:48>(v5041)
  t409 = extract<47:40>(v5041)
  t410 = extract<39:32>(v5041)
  t411 = extract<31:24>(v5041)
  t412 = extract<23:16>(v5041)
  t413 = extract<15:8>(v5041)
  t414 = (((v5295 == 0) ? 0x1 : 0x0) & 0x8e)
  t415 = zext<?>(v5313)
  t416 = extract<63:56>(v5328)
  t417 = extract<55:48>(v5328)
  t418 = extract<47:40>(v5328)
  t419 = extract<39:32>(v5328)
  t420 = extract<31:24>(v5328)
  t421 = extract<23:16>(v5328)
  t422 = extract<15:8>(v5328)
  t423 = extract<63:56>(v5384)
  t424 = extract<55:48>(v5384)
  t425 = extract<47:40>(v5384)
  t426 = extract<39:32>(v5384)
  t427 = extract<31:24>(v5384)
  t428 = extract<23:16>(v5384)
  t429 = extract<15:8>(v5384)
  t430 = extract<63:56>(v5419)
  t431 = extract<55:48>(v5419)
  t432 = extract<47:40>(v5419)
  t433 = extract<39:32>(v5419)
  t434 = extract<31:24>(v5419)
  t435 = extract<23:16>(v5419)
  t436 = extract<15:8>(v5419)
  t437 = (extract<31:0>(v5560) & 0x12fc376)
  t438 = (v5544 - v5537)
  t439 = extract<63:56>(v5596)
  t440 = extract<55:48>(v5596)
  t441 = extract<47:40>(v5596)
  t442 = extract<39:32>(v5596)
  t443 = extract<31:24>(v5596)
  t444 = extract<23:16>(v5596)
  t445 = extract<15:8>(v5596)
  t446 = (extract<31:0>(v5590) | v5567)
  t447 = (v5537 - v5617)
  t448 = extract<63:56>(v5627)
  t449 = extract<55:48>(v5627)
  t450 = extract<47:40>(v5627)
  t451 = extract<39:32>(v5627)
  t452 = extract<31:24>(v5627)
  t453 = extract<23:16>(v5627)
  t454 = extract<15:8>(v5627)
  t455 = extract<63:56>(v5128)
  t456 = extract<55:48>(v5128)
  t457 = extract<47:40>(v5128)
  t458 = extract<39:32>(v5128)
  t459 = extract<31:24>(v5128)
  t460 = extract<23:16>(v5128)
  t461 = extract<15:8>(v5128)
  t462 = extract<63:56>(v5232)
  t463 = extract<55:48>(v5232)
  t464 = extract<47:40>(v5232)
  t465 = extract<39:32>(v5232)
  t466 = extract<31:24>(v5232)
  t467 = extract<23:16>(v5232)
  t468 = extract<15:8>(v5232)
  t469 = extract<63:56>(v5352)
  t470 = extract<55:48>(v5352)
  t471 = extract<47:40>(v5352)
  t472 = extract<39:32>(v5352)
  t473 = extract<31:24>(v5352)
  t474 = extract<23:16>(v5352)
  t475 = extract<15:8>(v5352)
  t476 = extract<63:56>(v5675)
  t477 = extract<55:48>(v5675)
  t478 = extract<47:40>(v5675)
  t479 = extract<39:32>(v5675)
  t480 = extract<31:24>(v5675)
  t481 = extract<23:16>(v5675)
  t482 = extract<15:8>(v5675)
  t483 = extract<63:56>(v5688)
  t484 = extract<55:48>(v5688)
  t485 = extract<47:40>(v5688)
  t486 = extract<39:32>(v5688)
  t487 = extract<31:24>(v5688)
  t488 = extract<23:16>(v5688)
  t489 = extract<15:8>(v5688)
  t490 = extract<63:56>(v5488)
  t491 = extract<55:48>(v5488)
  t492 = extract<47:40>(v5488)
  t493 = extract<39:32>(v5488)
  t494 = extract<31:24>(v5488)
  t495 = extract<23:16>(v5488)
  t496 = extract<15:8>(v5488)
  t497 = (extract<31:0>(v5553) + zext<?>(v5621))
  t498 = (v5712 - v5609)
  t499 = (v5721 + 0x197e1bb)
  t500 = extract<63:56>(v5767)
  t501 = extract<55:48>(v5767)
  t502 = extract<47:40>(v5767)
  t503 = extract<39:32>(v5767)
  t504 = extract<31:24>(v5767)
  t505 = extract<23:16>(v5767)
  t506 = extract<15:8>(v5767)
  t507 = extract<63:56>(v5821)
  t508 = extract<55:48>(v5821)
  t509 = extract<47:40>(v5821)
  t510 = extract<39:32>(v5821)
  t511 = extract<31:24>(v5821)
  t512 = extract<23:16>(v5821)
  t513 = extract<15:8>(v5821)
  t514 = extract<63:56>(v5882)
  t515 = extract<55:48>(v5882)
  t516 = extract<47:40>(v5882)
  t517 = extract<39:32>(v5882)
  t518 = extract<31:24>(v5882)
  t519 = extract<23:16>(v5882)
  t520 = extract<15:8>(v5882)
  t521 = extract<63:56>(v5959)
  t522 = extract<55:48>(v5959)
  t523 = extract<47:40>(v5959)
  t524 = extract<39:32>(v5959)
  t525 = extract<31:24>(v5959)
  t526 = extract<23:16>(v5959)
  t527 = extract<15:8>(v5959)
  t528 = extract<7:0>(v6186)
  t529 = (0x2 * extract<7:0>(v6186))
  t530 = (0x3 * extract<7:0>(v6186))
  t531 = (0x4 * extract<7:0>(v6186))
  t532 = (0x5 * extract<7:0>(v6186))
  t533 = (0x6 * extract<7:0>(v6186))
  t534 = (0x7 * extract<7:0>(v6186))
  t535 = (0x8 * extract<7:0>(v6186))
  t536 = (0x9 * extract<7:0>(v6186))
  t537 = (0xa * extract<7:0>(v6186))
  t538 = (0xb * extract<7:0>(v6186))
  t539 = (0xc * extract<7:0>(v6186))
  t540 = (0xd * extract<7:0>(v6186))
  t541 = (0xe * extract<7:0>(v6186))
  t542 = (0xf * extract<7:0>(v6186))
  t543 = (0x10 * extract<7:0>(v6186))
  t544 = (0x11 * extract<7:0>(v6186))
  t545 = (0x12 * extract<7:0>(v6186))
  t546 = (0x13 * extract<7:0>(v6186))
  t547 = (0x14 * extract<7:0>(v6186))
  t548 = (0x15 * extract<7:0>(v6186))
  t549 = (0x16 * extract<7:0>(v6186))
  t550 = (0x17 * extract<7:0>(v6186))
  t551 = (0x18 * extract<7:0>(v6186))
  t552 = (0x19 * extract<7:0>(v6186))
  t553 = (0x1a * extract<7:0>(v6186))
  t554 = (0x1b * extract<7:0>(v6186))
  t555 = (0x1c * extract<7:0>(v6186))
  t556 = (0x1d * extract<7:0>(v6186))
  t557 = (0x1e * extract<7:0>(v6186))
  t558 = (0x1f * extract<7:0>(v6186))
  t559 = (0x20 * extract<7:0>(v6186))
  t560 = (0x21 * extract<7:0>(v6186))
  t561 = (0x22 * extract<7:0>(v6186))
  t562 = (0x23 * extract<7:0>(v6186))
  t563 = (0x24 * extract<7:0>(v6186))
  t564 = (0x25 * extract<7:0>(v6186))
  t565 = (0x26 * extract<7:0>(v6186))
  t566 = (0x27 * extract<7:0>(v6186))
  t567 = (0x28 * extract<7:0>(v6186))
  t568 = (0x29 * extract<7:0>(v6186))
  t569 = (0x2a * extract<7:0>(v6186))
  t570 = (0x2b * extract<7:0>(v6186))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141523704: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1415f04ae: mov rbp, rsp
    rbp = v2770;

    // 0x1415f04b8: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1415f04c0: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1415f04fc: mov r11, rdi
    r11 = v2841;

    // 0x1415f0520: mov rdi, rcx
    rdi = v2879;

    // 0x1415f0523: mov r8, rcx
    r8 = v2879;

    // 0x1415f0574: imul rcx, rdx
    rcx = v2914;

    // 0x1415f0578: imul rax, rdx
    rax = v2970;

    // 0x1415f0582: mov rax, r10
    rax = v2792;

    // 0x1415f05bc: imul rdi, r11
    rdi = v3044;

    // 0x1415f05da: mov rdx, rax
    rdx = v3102;

    // 0x1415f05dd: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1415f05e9: mov rax, rsi
    rax = v3112;

    // 0x1415f05f9: mov r8, rdi
    r8 = v3134;

    // 0x1415f05fc: mov r11, rdi
    r11 = v3134;

    // 0x1415f060e: add r8, rax
    r8 = v3136;

    // 0x1415f063d: imul rdx, r14
    rdx = v3110;

    // 0x1415f0663: mov rax, rsi
    rax = v3112;

    // 0x1415f066f: mov r9, r8
    r9 = v3166;

    // 0x1415f067a: add r8, rax
    r8 = v3287;

    // 0x1415f0680: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1415f068e: add r10, r10
    r10 = v3328;

    // 0x1415f0691: lea rax, [r8 + rdx]
    rax = v3324;

    // 0x1415f0695: mov r11, rdx
    r11 = v3324;

    // 0x1415f069f: mov rdx, rax
    rdx = v3343;

    // 0x1415f06a2: sub rax, r10
    rax = v3343;

    // 0x1415f06a9: mov r13, r8
    r13 = v3308;

    // 0x1415f06b3: mov r9, r11
    r9 = v3345;

    // 0x1415f06b6: shr r9, 0x20
    r9 = t1;

    // 0x1415f06ba: mov r10, r8
    r10 = v3308;

    // 0x1415f06d1: and rdx, r9
    rdx = t2;

    // 0x1415f06d4: shr r11, 0x21
    r11 = t3;

    // 0x1415f06db: adc r13d, r11d
    r13 = t4;

    // 0x1415f06de: and rax, r9
    rax = t5;

    // 0x1415f06e4: sbb r13d, r8d
    r13 = t4;

    // 0x1415f06e7: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1415f06ef: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1415f06f8: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1415f0704: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1415f0709: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x1415f0711: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1415f0720: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1415f072f: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1415f073b: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1415f0743: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1415f0756: shl r13, 0x21
    r13 = t6;

    // 0x1415f075a: or r13, rax
    r13 = t7;

    // 0x1415f0767: mov rax, r13
    rax = v3594;

    // 0x1415f076a: sub rax, rdi
    rax = t8;

    // 0x1415f0777: add rcx, rax
    rcx = t9;

    // 0x1415f0787: imul rcx, r14
    rcx = v3632;

    // 0x1415f078b: add rax, rcx
    rax = t10;

    // 0x1415f079f: mov rdi, rsi
    rdi = v3518;

    // 0x1415f07a2: xor rdi, rdx
    rdi = t11;

    // 0x1415f07a5: imul rdi, rdx
    rdi = t12;

    // 0x1415f07a9: mov rcx, rdi
    rcx = v3684;

    // 0x1415f07ac: shr rcx, 0x3c
    rcx = t13;

    // 0x1415f07b0: mov rax, rdi
    rax = v3684;

    // 0x1415f07b3: shr rax, 0x20
    rax = t14;

    // 0x1415f07b7: shr rax, cl
    rax = t15;

    // 0x1415f07c4: mov r9, rsi
    r9 = v3518;

    // 0x1415f07c7: xor r9, r8
    r9 = t16;

    // 0x1415f07ca: imul r9, r8
    r9 = t17;

    // 0x1415f07ce: mov rcx, r9
    rcx = v3724;

    // 0x1415f07d1: shr rcx, 0x3c
    rcx = t18;

    // 0x1415f07d5: mov r10, r9
    r10 = v3724;

    // 0x1415f07d8: shr r10, 0x20
    r10 = t19;

    // 0x1415f07dc: shr r10, cl
    r10 = t20;

    // 0x1415f07df: xor rax, rdi
    rax = t21;

    // 0x1415f07e2: imul rax, rdx
    rax = t22;

    // 0x1415f07e6: xor r10, r9
    r10 = t23;

    // 0x1415f07e9: imul r10, r8
    r10 = t24;

    // 0x1415f07f7: mov r8, rsi
    r8 = v3518;

    // 0x1415f07fa: xor r8, rdi
    r8 = t25;

    // 0x1415f07fd: imul r8, rdi
    r8 = t26;

    // 0x1415f0801: mov rcx, r8
    rcx = v3786;

    // 0x1415f0804: shr rcx, 0x3c
    rcx = t27;

    // 0x1415f0808: mov rdx, r8
    rdx = v3786;

    // 0x1415f080b: shr rdx, 0x20
    rdx = t28;

    // 0x1415f080f: shr rdx, cl
    rdx = t29;

    // 0x1415f0812: xor rdx, r8
    rdx = t30;

    // 0x1415f0815: imul rdx, rdi
    rdx = t31;

    // 0x1415f0819: xor rdx, rax
    rdx = t32;

    // 0x1415f0826: mov r8, rsi
    r8 = v3518;

    // 0x1415f082d: xor r8, rdi
    r8 = t33;

    // 0x1415f0830: imul r8, rdi
    r8 = t34;

    // 0x1415f0834: mov rcx, r8
    rcx = v3855;

    // 0x1415f0837: shr rcx, 0x3c
    rcx = t35;

    // 0x1415f083b: mov r9, r8
    r9 = v3855;

    // 0x1415f083e: shr r9, 0x20
    r9 = t36;

    // 0x1415f0842: shr r9, cl
    r9 = t37;

    // 0x1415f084f: xor rcx, rdx
    rcx = t38;

    // 0x1415f0852: xor r9, r8
    r9 = t39;

    // 0x1415f0855: imul r9, rdi
    r9 = t40;

    // 0x1415f0859: xor r9, rax
    r9 = t41;

    // 0x1415f0866: xor rdi, r9
    rdi = t42;

    // 0x1415f0869: xor r10, rax
    r10 = t43;

    // 0x1415f087d: add rbx, r10
    rbx = t44;

    // 0x1415f0883: or rdi, rcx
    rdi = t45;

    // 0x1415f0886: sete r8b
    r8 = t46;

    // 0x1415f0894: xor rsi, rdi
    rsi = t47;

    // 0x1415f0897: imul rsi, rdi
    rsi = t48;

    // 0x1415f089b: mov rcx, rsi
    rcx = v3973;

    // 0x1415f089e: shr rcx, 0x3c
    rcx = t49;

    // 0x1415f08a2: mov r10, rsi
    r10 = v3973;

    // 0x1415f08a5: shr r10, 0x20
    r10 = t50;

    // 0x1415f08a9: shr r10, cl
    r10 = t51;

    // 0x1415f08ac: xor r10, rsi
    r10 = t52;

    // 0x1415f08af: imul r10, rdi
    r10 = t53;

    // 0x1415f08b3: xor r10, rax
    r10 = t54;

    // 0x1415f08c5: sete cl
    rcx = t55;

    // 0x1415f08c8: mov r14, rcx
    r14 = v4037;

    // 0x1415f08d5: mov r10, r11
    r10 = v3520;

    // 0x1415f08d8: mov r9, r11
    r9 = v3520;

    // 0x1415f08db: xor r9, rax
    r9 = t56;

    // 0x1415f08de: imul r9, rax
    r9 = t57;

    // 0x1415f08e2: mov rcx, r9
    rcx = v4054;

    // 0x1415f08e5: shr rcx, 0x3c
    rcx = t58;

    // 0x1415f08e9: mov rdi, r9
    rdi = v4054;

    // 0x1415f08ec: shr rdi, 0x20
    rdi = t59;

    // 0x1415f08f0: shr rdi, cl
    rdi = t60;

    // 0x1415f08fd: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3215;

    // 0x1415f0905: and r14d, r8d
    r14 = t61;

    // 0x1415f090f: xor rdi, r9
    rdi = t62;

    // 0x1415f0912: imul rdi, rax
    rdi = t63;

    // 0x1415f0920: mov r8, r11
    r8 = v3520;

    // 0x1415f0923: xor r8, rax
    r8 = t64;

    // 0x1415f0926: imul r8, rax
    r8 = t65;

    // 0x1415f092a: mov rcx, r8
    rcx = v4139;

    // 0x1415f092d: shr rcx, 0x3c
    rcx = t66;

    // 0x1415f0931: mov rsi, r8
    rsi = v4139;

    // 0x1415f0934: shr rsi, 0x20
    rsi = t67;

    // 0x1415f0938: shr rsi, cl
    rsi = t68;

    // 0x1415f093b: xor rsi, r8
    rsi = t69;

    // 0x1415f093e: imul rsi, rax
    rsi = t70;

    // 0x1415f0942: xor rsi, rdi
    rsi = t71;

    // 0x1415f094f: mov r9, r11
    r9 = v3520;

    // 0x1415f0952: xor r9, r8
    r9 = t72;

    // 0x1415f0955: imul r9, r8
    r9 = t73;

    // 0x1415f0959: mov rcx, r9
    rcx = v4197;

    // 0x1415f095c: shr rcx, 0x3c
    rcx = t74;

    // 0x1415f0960: mov rax, r9
    rax = v4197;

    // 0x1415f0963: shr rax, 0x20
    rax = t75;

    // 0x1415f0967: shr rax, cl
    rax = t76;

    // 0x1415f0974: xor rcx, rsi
    rcx = t77;

    // 0x1415f0977: mov r11, rcx
    r11 = v4228;

    // 0x1415f0981: xor rax, r9
    rax = t78;

    // 0x1415f0984: imul rax, r8
    rax = t79;

    // 0x1415f0988: xor rax, rdi
    rax = t80;

    // 0x1415f0995: mov r8, r10
    r8 = v4043;

    // 0x1415f0998: mov r15, r10
    r15 = v4043;

    // 0x1415f09a2: xor r8, rsi
    r8 = t81;

    // 0x1415f09a5: imul r8, rsi
    r8 = t82;

    // 0x1415f09a9: mov rcx, r8
    rcx = v4290;

    // 0x1415f09ac: shr rcx, 0x3c
    rcx = t83;

    // 0x1415f09b0: mov r9, r8
    r9 = v4290;

    // 0x1415f09b3: shr r9, 0x20
    r9 = t84;

    // 0x1415f09b7: shr r9, cl
    r9 = t85;

    // 0x1415f09c4: xor rdx, rax
    rdx = t86;

    // 0x1415f09ce: xor r9, r8
    r9 = t87;

    // 0x1415f09d1: imul r9, rsi
    r9 = t88;

    // 0x1415f09d5: xor r9, rdi
    r9 = t89;

    // 0x1415f09e2: xor r13, r9
    r13 = t90;

    // 0x1415f09e5: imul rbx, r14
    rbx = t91;

    // 0x1415f09e9: mov r10, qword ptr [rbp - 0x28]
    r10 = v2794;

    // 0x1415f09f0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2841;

    // 0x1415f0a04: sub rax, rbx
    rax = t92;

    // 0x1415f0a07: imul rax, rcx
    rax = v4396;

    // 0x1415f0a0b: or rdx, r11
    rdx = t93;

    // 0x1415f0a0e: or rdx, r13
    rdx = t94;

    // 0x1415f0a16: sete cl
    rcx = t95;

    // 0x1415f0a19: and ecx, esi
    rcx = t96;

    // 0x1415f0a1b: mov r11, rcx
    r11 = v4427;

    // 0x1415f0a2c: mov r8, r15
    r8 = v4270;

    // 0x1415f0a2f: xor r8, rsi
    r8 = t97;

    // 0x1415f0a32: imul r8, rsi
    r8 = t98;

    // 0x1415f0a36: mov rcx, r8
    rcx = v4458;

    // 0x1415f0a39: shr rcx, 0x3c
    rcx = t99;

    // 0x1415f0a3d: mov r9, r8
    r9 = v4458;

    // 0x1415f0a40: shr r9, 0x20
    r9 = t100;

    // 0x1415f0a44: shr r9, cl
    r9 = t101;

    // 0x1415f0a47: xor r9, r8
    r9 = t102;

    // 0x1415f0a4a: imul r9, rsi
    r9 = t103;

    // 0x1415f0a4e: xor r9, rdi
    r9 = t104;

    // 0x1415f0a51: add rax, rbx
    rax = t105;

    // 0x1415f0a54: sub r9, rax
    r9 = t106;

    // 0x1415f0a61: add rdx, r9
    rdx = t107;

    // 0x1415f0a64: imul rdx, r11
    rdx = t108;

    // 0x1415f0a72: mov r14, qword ptr [rbp - 0x40]
    r14 = v3112;

    // 0x1415f0a76: mov r8, r14
    r8 = v4537;

    // 0x1415f0a79: xor r8, rsi
    r8 = v4535;

    // 0x1415f0a80: mov rcx, r8
    rcx = v4548;

    // 0x1415f0a87: mov rdi, r8
    rdi = v4548;

    // 0x1415f0a9b: sub r15, rax
    r15 = t109;

    // 0x1415f0a9e: sub r15, rdx
    r15 = t110;

    // 0x1415f0ab2: mov r9, r14
    r9 = v4537;

    // 0x1415f0ab5: xor r9, r8
    r9 = v4606;

    // 0x1415f0abc: mov rcx, r9
    rcx = v4617;

    // 0x1415f0ac3: mov rsi, r9
    rsi = v4617;

    // 0x1415f0ae1: mov r9, r14
    r9 = v4537;

    // 0x1415f0ae4: mov rbx, r14
    rbx = v4537;

    // 0x1415f0ae7: xor r9, r8
    r9 = v4664;

    // 0x1415f0aee: mov rcx, r9
    rcx = v4677;

    // 0x1415f0af5: mov r11, r9
    r11 = v4677;

    // 0x1415f0b26: mov r14, qword ptr [rbp - 8]
    r14 = v2822;

    // 0x1415f0b31: imul r15, r10
    r15 = v4587;

    // 0x1415f0b46: mov r9, rbx
    r9 = v4668;

    // 0x1415f0b49: xor r9, r8
    r9 = v4768;

    // 0x1415f0b50: mov rcx, r9
    rcx = v4779;

    // 0x1415f0b57: mov r11, r9
    r11 = v4779;

    // 0x1415f0b82: mov r9, r8
    r9 = v4850;

    // 0x1415f0b8f: mov r11, rbx
    r11 = v4668;

    // 0x1415f0b92: xor r11, r8
    r11 = v4854;

    // 0x1415f0b99: mov rcx, r11
    rcx = v4865;

    // 0x1415f0ba0: mov r14, r11
    r14 = v4865;

    // 0x1415f0ba7: shr r14, cl
    r14 = v4880;

    // 0x1415f0bbb: mov rcx, r14
    rcx = v4914;

    // 0x1415f0bbe: sub rcx, rax
    rcx = t111;

    // 0x1415f0bc1: sub rcx, rdx
    rcx = t112;

    // 0x1415f0bc4: sub rcx, r15
    rcx = t113;

    // 0x1415f0bd1: add rsi, rcx
    rsi = t114;

    // 0x1415f0bd4: add rax, qword ptr [rbp - 0x60]
    rax = t115;

    // 0x1415f0bd8: add rax, rdx
    rax = t116;

    // 0x1415f0bdb: add rax, r15
    rax = t117;

    // 0x1415f0be8: add rcx, rax
    rcx = t118;

    // 0x1415f0bf3: add rcx, rsi
    rcx = v4983;

    // 0x1415f0bfa: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2932;

    // 0x1415f0c01: mov rax, rbx
    rax = v5025;

    // 0x1415f0c04: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3492;

    // 0x1415f0c08: sub rax, rcx
    rax = t119;

    // 0x1415f0c0b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4427;

    // 0x1415f0c0f: or rdx, qword ptr [rbp - 0x48]
    rdx = t120;

    // 0x1415f0c13: imul rax, rdx
    rax = t121;

    // 0x1415f0c17: mov rdi, rdx
    rdi = v5041;

    // 0x1415f0c1e: mov r11, qword ptr [rbp - 0x58]
    r11 = v3548;

    // 0x1415f0c22: sub r11, rcx
    r11 = t122;

    // 0x1415f0c25: add rcx, rax
    rcx = t123;

    // 0x1415f0c28: sub r11, rax
    r11 = t124;

    // 0x1415f0c2f: mov rsi, r9
    rsi = v4896;

    // 0x1415f0c32: mov r12, r10
    r12 = v4753;

    // 0x1415f0c39: or rsi, r10
    rsi = v4753;

    // 0x1415f0c3c: imul r11, rsi
    r11 = v5083;

    // 0x1415f0c40: add r11, rcx
    r11 = t125;

    // 0x1415f0c4d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2794;

    // 0x1415f0c54: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2792;

    // 0x1415f0c5b: mov rcx, r9
    rcx = v5147;

    // 0x1415f0c5e: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3505;

    // 0x1415f0c65: sub rcx, r10
    rcx = t126;

    // 0x1415f0c68: add rcx, rax
    rcx = t127;

    // 0x1415f0c75: add rax, rcx
    rax = t128;

    // 0x1415f0c92: imul rax, rdi
    rax = t129;

    // 0x1415f0c96: mov rdi, r8
    rdi = v5190;

    // 0x1415f0c99: sub rdi, r10
    rdi = t130;

    // 0x1415f0c9c: sub rdi, rax
    rdi = t131;

    // 0x1415f0c9f: imul rdi, rsi
    rdi = v5212;

    // 0x1415f0ca3: add rdi, rax
    rdi = t132;

    // 0x1415f0ca6: add rdi, r10
    rdi = t133;

    // 0x1415f0ca9: mov rax, qword ptr [rbp - 0xe0]
    rax = v3134;

    // 0x1415f0cb3: mov r15, r9
    r15 = v5147;

    // 0x1415f0cca: or r13, qword ptr [rbp - 0x88]
    r13 = t134;

    // 0x1415f0cda: or r13, qword ptr [rbp - 0x90]
    r13 = t135;

    // 0x1415f0ce1: setne cl
    rcx = t136;

    // 0x1415f0ce4: or cl, dl
    rcx = t136;

    // 0x1415f0ce6: and cl, al
    rcx = t137;

    // 0x1415f0ce8: movzx eax, cl
    rax = t138;

    // 0x1415f0cef: or rax, rsi
    rax = t139;

    // 0x1415f0cf2: imul r9, rax
    r9 = t140;

    // 0x1415f0cf6: mov rdx, rax
    rdx = v5328;

    // 0x1415f0cfd: add r9, qword ptr [rbp - 0x50]
    r9 = t141;

    // 0x1415f0d01: mov rax, qword ptr [rbp - 0x38]
    rax = v2895;

    // 0x1415f0d05: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3518;

    // 0x1415f0d09: add rax, rcx
    rax = t142;

    // 0x1415f0d0c: sub rax, r15
    rax = t143;

    // 0x1415f0d0f: imul rax, rdx
    rax = t144;

    // 0x1415f0d13: add rax, rbx
    rax = t145;

    // 0x1415f0d1a: mov rax, rcx
    rax = v5362;

    // 0x1415f0d1d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3535;

    // 0x1415f0d24: sub rax, rcx
    rax = t146;

    // 0x1415f0d27: imul rax, rsi
    rax = v5407;

    // 0x1415f0d2b: add rax, rcx
    rax = t147;

    // 0x1415f0d3c: mov r13, qword ptr [rbp - 0x98]
    r13 = v3594;

    // 0x1415f0d43: imul rax, r13
    rax = t148;

    // 0x1415f0d47: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3112;

    // 0x1415f0d4b: sub r13, rcx
    r13 = v5440;

    // 0x1415f0d4e: imul r13, r12
    r13 = v5448;

    // 0x1415f0d52: sub rax, rcx
    rax = v5442;

    // 0x1415f0d55: add rcx, r13
    rcx = v5456;

    // 0x1415f0d58: sub rax, r13
    rax = t149;

    // 0x1415f0d60: add rax, rcx
    rax = v5468;

    // 0x1415f0d6d: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4043;

    // 0x1415f0d74: mov rbx, r10
    rbx = v5498;

    // 0x1415f0d77: and rbx, rdx
    rbx = t150;

    // 0x1415f0d7a: add rbx, rbx
    rbx = t151;

    // 0x1415f0d7d: add rdx, r10
    rdx = t152;

    // 0x1415f0d80: mov rsi, rdx
    rsi = v5517;

    // 0x1415f0d83: sub rdx, rbx
    rdx = t153;

    // 0x1415f0d90: and rsi, rbx
    rsi = t154;

    // 0x1415f0d93: and rdx, rbx
    rdx = t155;

    // 0x1415f0d96: mov rbx, r10
    rbx = v5498;

    // 0x1415f0d99: shr rbx, 0x27
    rbx = t156;

    // 0x1415f0d9d: shr r10, 0x26
    r10 = t157;

    // 0x1415f0da1: and r10d, 0x12fc376
    r10 = t158;

    // 0x1415f0dad: seta cl
    rcx = t159;

    // 0x1415f0db0: mov r13, qword ptr [rbp - 0x110]
    r13 = v3073;

    // 0x1415f0db7: mov r15, qword ptr [rbp - 0x100]
    r15 = v3234;

    // 0x1415f0dbe: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3654;

    // 0x1415f0dc9: or ecx, r10d
    rcx = t160;

    // 0x1415f0dd9: mov r10, qword ptr [rbp - 0x80]
    r10 = v5006;

    // 0x1415f0ddd: mov r12, qword ptr [rbp - 0x18]
    r12 = v2673;

    // 0x1415f0df4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5384;

    // 0x1415f0dfd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5419;

    // 0x1415f0e11: adc ebx, 0
    rbx = t161;

    // 0x1415f0e14: sub ebx, ecx
    rbx = t162;

    // 0x1415f0e16: add ebx, 0x197e1bb
    rbx = t163;

    // 0x1415f0e1c: shl rbx, 0x27
    rbx = t164;

    // 0x1415f0e20: or rbx, rdx
    rbx = t165;

    // 0x1415f0e23: mov rax, qword ptr [rbp - 0x58]
    rax = v3548;

    // 0x1415f0e27: sub rax, rbx
    rax = t166;

    // 0x1415f0e2a: imul rax, qword ptr [rbp - 0x20]
    rax = t167;

    // 0x1415f0e2f: add rax, rbx
    rax = t168;

    // 0x1415f0e48: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3324;

    // 0x1415f0e4f: sub rax, rdx
    rax = t169;

    // 0x1415f0e5c: add rcx, rax
    rcx = t170;

    // 0x1415f0e5f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5117;

    // 0x1415f0e63: imul rcx, rsi
    rcx = v5807;

    // 0x1415f0e67: add rcx, rdx
    rcx = t171;

    // 0x1415f0e72: mov rax, qword ptr [rbp - 0xf0]
    rax = v3563;

    // 0x1415f0e79: sub rbx, rax
    rbx = t172;

    // 0x1415f0e7c: imul rbx, qword ptr [rbp - 0x78]
    rbx = t173;

    // 0x1415f0e81: sub r8, rax
    r8 = t174;

    // 0x1415f0e84: add rax, rbx
    rax = t175;

    // 0x1415f0e87: sub r8, rbx
    r8 = t176;

    // 0x1415f0e8a: imul r8, rsi
    r8 = v5870;

    // 0x1415f0e8e: add r8, rax
    r8 = t177;

    // 0x1415f0ea3: add rax, qword ptr [rbp - 0xc8]
    rax = t178;

    // 0x1415f0eaa: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4099;

    // 0x1415f0eb1: imul rax, rsi
    rax = t179;

    // 0x1415f0eb5: sub r14, rax
    r14 = t180;

    // 0x1415f0ec2: add rcx, r14
    rcx = t181;

    // 0x1415f0ec5: add rax, qword ptr [rbp - 0x60]
    rax = t182;

    // 0x1415f0ed3: add rdx, rax
    rdx = t183;

    // 0x1415f0ed6: mov r9, qword ptr [rbp - 8]
    r9 = v4896;

    // 0x1415f0ede: add rdx, rcx
    rdx = v5945;

    // 0x1415f0ef3: imul rax, rsi
    rax = t184;

    // 0x1415f0f01: imul rdx, rsi
    rdx = t185;

    // 0x1415f0f0f: add rcx, rdx
    rcx = t186;

    // 0x1415f0f12: imul rcx, qword ptr [rbp - 0x48]
    rcx = v5992;

    // 0x1415f0f17: sub rdx, rcx
    rdx = t187;

    // 0x1415f0f24: add rsi, rdx
    rsi = t188;

    // 0x1415f0f27: imul rsi, qword ptr [rbp - 0x10]
    rsi = t189;

    // 0x1415f0f2c: sub rdx, rsi
    rdx = t190;

    // 0x1415f0f39: add rdi, rdx
    rdi = t191;

    // 0x1415f0f3c: imul rdi, qword ptr [rbp - 0x70]
    rdi = v6036;

    // 0x1415f0f41: sub rdx, rdi
    rdx = t192;

    // 0x1415f0f4e: add r8, rdx
    r8 = t193;

    // 0x1415f0f55: add rax, qword ptr [rbp - 0x108]
    rax = t194;

    // 0x1415f0f5c: add rax, rcx
    rax = t195;

    // 0x1415f0f5f: add rax, rsi
    rax = t196;

    // 0x1415f0f62: add rax, rdi
    rax = t197;

    // 0x1415f0f65: add rax, r8
    rax = v6094;

    // 0x1415f0f72: add rcx, rax
    rcx = t198;

    // 0x1415f0f75: add rcx, r10
    rcx = t199;

    // 0x1415f0f7f: pop rbp
    rbp = v2057;

    // 0x140442f49: mov rsp, r12
    rsp = v5629;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5128;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5232;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5352;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5675;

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
    r9 = v5688;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5488;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5767;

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
    rdi = v5821;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5882;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140442f59: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t200;
    *(uint8_t*)0x7fff001fee4e = t201;
    *(uint8_t*)0x7fff001fee4d = t202;
    *(uint8_t*)0x7fff001fee4c = t203;
    *(uint8_t*)0x7fff001fee4b = t204;
    *(uint8_t*)0x7fff001fee4a = t205;
    *(uint8_t*)0x7fff001fee49 = t206;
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
    *(uint8_t*)0x7fff001fee77 = t207;
    *(uint8_t*)0x7fff001fee76 = t208;
    *(uint8_t*)0x7fff001fee75 = t209;
    *(uint8_t*)0x7fff001fee74 = t210;
    *(uint8_t*)0x7fff001fee73 = t211;
    *(uint8_t*)0x7fff001fee72 = t212;
    *(uint8_t*)0x7fff001fee71 = t213;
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
    *(uint8_t*)0x7fff001fee97 = t214;
    *(uint8_t*)0x7fff001fee96 = t215;
    *(uint8_t*)0x7fff001fee95 = t216;
    *(uint8_t*)0x7fff001fee94 = t217;
    *(uint8_t*)0x7fff001fee93 = t218;
    *(uint8_t*)0x7fff001fee92 = t219;
    *(uint8_t*)0x7fff001fee91 = t220;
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
    *(uint8_t*)0x7fff001feecf = t221;
    *(uint8_t*)0x7fff001feece = t222;
    *(uint8_t*)0x7fff001feecd = t223;
    *(uint8_t*)0x7fff001feecc = t224;
    *(uint8_t*)0x7fff001feecb = t225;
    *(uint8_t*)0x7fff001feeca = t226;
    *(uint8_t*)0x7fff001feec9 = t227;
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
    *(uint8_t*)0x7fff001fee27 = t228;
    *(uint8_t*)0x7fff001fee26 = t229;
    *(uint8_t*)0x7fff001fee25 = t230;
    *(uint8_t*)0x7fff001fee24 = t231;
    *(uint8_t*)0x7fff001fee23 = t232;
    *(uint8_t*)0x7fff001fee22 = t233;
    *(uint8_t*)0x7fff001fee21 = t234;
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
    *(uint8_t*)0x7fff001fef2f = t235;
    *(uint8_t*)0x7fff001fef2e = t236;
    *(uint8_t*)0x7fff001fef2d = t237;
    *(uint8_t*)0x7fff001fef2c = t238;
    *(uint8_t*)0x7fff001fef2b = t239;
    *(uint8_t*)0x7fff001fef2a = t240;
    *(uint8_t*)0x7fff001fef29 = t241;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t242;
    *(uint8_t*)0x7fff001fef3e = t243;
    *(uint8_t*)0x7fff001fef3d = t244;
    *(uint8_t*)0x7fff001fef3c = t245;
    *(uint8_t*)0x7fff001fef3b = t246;
    *(uint8_t*)0x7fff001fef3a = t247;
    *(uint8_t*)0x7fff001fef39 = t248;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t249;
    *(uint8_t*)0x7fff001fef46 = t250;
    *(uint8_t*)0x7fff001fef45 = t251;
    *(uint8_t*)0x7fff001fef44 = t252;
    *(uint8_t*)0x7fff001fef43 = t253;
    *(uint8_t*)0x7fff001fef42 = t254;
    *(uint8_t*)0x7fff001fef41 = t255;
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
    *(uint8_t*)0x7fff001fef67 = t256;
    *(uint8_t*)0x7fff001fef66 = t257;
    *(uint8_t*)0x7fff001fef65 = t258;
    *(uint8_t*)0x7fff001fef64 = t259;
    *(uint8_t*)0x7fff001fef63 = t260;
    *(uint8_t*)0x7fff001fef62 = t261;
    *(uint8_t*)0x7fff001fef61 = t262;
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
    *(uint8_t*)0x7fff001fef97 = t263;
    *(uint8_t*)0x7fff001fef96 = t264;
    *(uint8_t*)0x7fff001fef95 = t265;
    *(uint8_t*)0x7fff001fef94 = t266;
    *(uint8_t*)0x7fff001fef93 = t267;
    *(uint8_t*)0x7fff001fef92 = t268;
    *(uint8_t*)0x7fff001fef91 = t269;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t270;
    *(uint8_t*)0x7fff001fef9e = t271;
    *(uint8_t*)0x7fff001fef9d = t272;
    *(uint8_t*)0x7fff001fef9c = t273;
    *(uint8_t*)0x7fff001fef9b = t274;
    *(uint8_t*)0x7fff001fef9a = t275;
    *(uint8_t*)0x7fff001fef99 = t276;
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
    *(uint8_t*)0x7fff001fefb7 = t277;
    *(uint8_t*)0x7fff001fefb6 = t278;
    *(uint8_t*)0x7fff001fefb5 = t279;
    *(uint8_t*)0x7fff001fefb4 = t280;
    *(uint8_t*)0x7fff001fefb3 = t281;
    *(uint8_t*)0x7fff001fefb2 = t282;
    *(uint8_t*)0x7fff001fefb1 = t283;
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

    // 0x140476227: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141523715: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141523726: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1415f04ad: push rbp
    *(uint8_t*)0x7fff001fee37 = t256;
    *(uint8_t*)0x7fff001fee36 = t257;
    *(uint8_t*)0x7fff001fee35 = t258;
    *(uint8_t*)0x7fff001fee34 = t259;
    *(uint8_t*)0x7fff001fee33 = t260;
    *(uint8_t*)0x7fff001fee32 = t261;
    *(uint8_t*)0x7fff001fee31 = t262;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415f04e2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x37648aa6a37cc144;

    // 0x1415f04f5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8141085f82a8de90;

    // 0x1415f04ff: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2841;

    // 0x1415f050d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8141085f82a8de8f;

    // 0x1415f0536: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2895;

    // 0x1415f054d: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x69;
    *(uint8_t*)0x7fff001fed86 = 0x5b;
    *(uint8_t*)0x7fff001fed85 = 0x73;
    *(uint8_t*)0x7fff001fed84 = 0x92;
    *(uint8_t*)0x7fff001fed83 = 0xc4;
    *(uint8_t*)0x7fff001fed82 = 0x9b;
    *(uint8_t*)0x7fff001fed81 = 0xd7;
    *(uint64_t*)0x7fff001fed80 = v2932;

    // 0x1415f0585: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1415f05c3: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x99;
    *(uint8_t*)0x7fff001fed26 = 0xe5;
    *(uint8_t*)0x7fff001fed25 = 0xb3;
    *(uint8_t*)0x7fff001fed24 = 0x8b;
    *(uint8_t*)0x7fff001fed23 = 0x43;
    *(uint8_t*)0x7fff001fed22 = 0x93;
    *(uint8_t*)0x7fff001fed21 = 0xfc;
    *(uint64_t*)0x7fff001fed20 = v3073;

    // 0x1415f05e5: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3112;

    // 0x1415f05ff: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3134;

    // 0x1415f061b: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0xbe;
    *(uint8_t*)0x7fff001fee0e = 0x1a;
    *(uint8_t*)0x7fff001fee0d = 0x8a;
    *(uint8_t*)0x7fff001fee0c = 0xfb;
    *(uint8_t*)0x7fff001fee0b = 0x4a;
    *(uint8_t*)0x7fff001fee0a = 0x30;
    *(uint8_t*)0x7fff001fee09 = 0xd0;
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x1415f0622: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x27;
    *(uint8_t*)0x7fff001fed4e = 0x70;
    *(uint8_t*)0x7fff001fed4d = 0x6f;
    *(uint8_t*)0x7fff001fed4c = 0xe4;
    *(uint8_t*)0x7fff001fed4b = 0xa5;
    *(uint8_t*)0x7fff001fed4a = 0xd7;
    *(uint8_t*)0x7fff001fed49 = 0x87;
    *(uint64_t*)0x7fff001fed48 = v3187;

    // 0x1415f0639: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x48;
    *(uint8_t*)0x7fff001fede6 = 0xdb;
    *(uint8_t*)0x7fff001fede5 = 0x94;
    *(uint8_t*)0x7fff001fede4 = 0x73;
    *(uint8_t*)0x7fff001fede3 = 0x44;
    *(uint8_t*)0x7fff001fede2 = 0x9b;
    *(uint8_t*)0x7fff001fede1 = 0xe0;
    *(uint64_t*)0x7fff001fede0 = v3215;

    // 0x1415f0641: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v2822;

    // 0x1415f0645: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x66;
    *(uint8_t*)0x7fff001fed36 = 0x1a;
    *(uint8_t*)0x7fff001fed35 = 0xcc;
    *(uint8_t*)0x7fff001fed34 = 0x73;
    *(uint8_t*)0x7fff001fed33 = 0xbc;
    *(uint8_t*)0x7fff001fed32 = 0x8b;
    *(uint8_t*)0x7fff001fed31 = 0xf3;
    *(uint64_t*)0x7fff001fed30 = v3234;

    // 0x1415f0698: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t284;
    *(uint8_t*)0x7fff001fed3e = t285;
    *(uint8_t*)0x7fff001fed3d = t286;
    *(uint8_t*)0x7fff001fed3c = t287;
    *(uint8_t*)0x7fff001fed3b = t288;
    *(uint8_t*)0x7fff001fed3a = t289;
    *(uint8_t*)0x7fff001fed39 = t290;
    *(uint64_t*)0x7fff001fed38 = v3324;

    // 0x1415f06d8: cmp rdx, r10
    *(bytes<0>*)<sym> = v3425;

    // 0x1415f06db: adc r13d, r11d
    *(bytes<0>*)<sym> = t291;

    // 0x1415f06e1: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415f06eb: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xfd;
    *(uint8_t*)0x7fff001fedd6 = 0x42;
    *(uint8_t*)0x7fff001fedd5 = 0x1e;
    *(uint8_t*)0x7fff001fedd4 = 0xa5;
    *(uint8_t*)0x7fff001fedd3 = 0xea;
    *(uint8_t*)0x7fff001fedd2 = 0x2d;
    *(uint8_t*)0x7fff001fedd1 = 0x14;
    *(uint64_t*)0x7fff001fedd0 = v3479;

    // 0x1415f06f4: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t292;
    *(uint8_t*)0x7fff001fee1e = t293;
    *(uint8_t*)0x7fff001fee1d = t294;
    *(uint8_t*)0x7fff001fee1c = t295;
    *(uint8_t*)0x7fff001fee1b = t296;
    *(uint8_t*)0x7fff001fee1a = t297;
    *(uint8_t*)0x7fff001fee19 = t298;
    *(uint64_t*)0x7fff001fee18 = v3492;

    // 0x1415f06fd: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t299;
    *(uint8_t*)0x7fff001fed7e = t300;
    *(uint8_t*)0x7fff001fed7d = t301;
    *(uint8_t*)0x7fff001fed7c = t302;
    *(uint8_t*)0x7fff001fed7b = t303;
    *(uint8_t*)0x7fff001fed7a = t304;
    *(uint8_t*)0x7fff001fed79 = t305;
    *(uint64_t*)0x7fff001fed78 = v3505;

    // 0x1415f0719: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3522;

    // 0x1415f0728: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t306;
    *(uint8_t*)0x7fff001fed76 = t307;
    *(uint8_t*)0x7fff001fed75 = t308;
    *(uint8_t*)0x7fff001fed74 = t309;
    *(uint8_t*)0x7fff001fed73 = t310;
    *(uint8_t*)0x7fff001fed72 = t311;
    *(uint8_t*)0x7fff001fed71 = t312;
    *(uint64_t*)0x7fff001fed70 = v3535;

    // 0x1415f0737: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t313;
    *(uint8_t*)0x7fff001fedde = t314;
    *(uint8_t*)0x7fff001feddd = t315;
    *(uint8_t*)0x7fff001feddc = t316;
    *(uint8_t*)0x7fff001feddb = t317;
    *(uint8_t*)0x7fff001fedda = t318;
    *(uint8_t*)0x7fff001fedd9 = t319;
    *(uint64_t*)0x7fff001fedd8 = v3548;

    // 0x1415f074b: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t320;
    *(uint8_t*)0x7fff001fed46 = t321;
    *(uint8_t*)0x7fff001fed45 = t322;
    *(uint8_t*)0x7fff001fed44 = t323;
    *(uint8_t*)0x7fff001fed43 = t324;
    *(uint8_t*)0x7fff001fed42 = t325;
    *(uint8_t*)0x7fff001fed41 = t326;
    *(uint64_t*)0x7fff001fed40 = v3563;

    // 0x1415f0752: mov qword ptr [rcx + rbx], rdx
    *(uint8_t*)0x7fff001fed1f = t327;
    *(uint8_t*)0x7fff001fed1e = t328;
    *(uint8_t*)0x7fff001fed1d = t329;
    *(uint8_t*)0x7fff001fed1c = t330;
    *(uint8_t*)0x7fff001fed1b = t331;
    *(uint8_t*)0x7fff001fed1a = t332;
    *(uint8_t*)0x7fff001fed19 = t333;
    *(uint64_t*)0x7fff001fed18 = v3561;

    // 0x1415f075d: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t334;
    *(uint8_t*)0x7fff001fed9e = t335;
    *(uint8_t*)0x7fff001fed9d = t336;
    *(uint8_t*)0x7fff001fed9c = t337;
    *(uint8_t*)0x7fff001fed9b = t338;
    *(uint8_t*)0x7fff001fed9a = t339;
    *(uint8_t*)0x7fff001fed99 = t340;
    *(uint64_t*)0x7fff001fed98 = v3594;

    // 0x1415f078e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t341;
    *(uint8_t*)0x7fff001fed5e = t342;
    *(uint8_t*)0x7fff001fed5d = t343;
    *(uint8_t*)0x7fff001fed5c = t344;
    *(uint8_t*)0x7fff001fed5b = t345;
    *(uint8_t*)0x7fff001fed5a = t346;
    *(uint8_t*)0x7fff001fed59 = t347;
    *(uint64_t*)0x7fff001fed58 = v3654;

    // 0x1415f0829: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t348;
    *(uint8_t*)0x7fff001fee06 = t349;
    *(uint8_t*)0x7fff001fee05 = t350;
    *(uint8_t*)0x7fff001fee04 = t351;
    *(uint8_t*)0x7fff001fee03 = t352;
    *(uint8_t*)0x7fff001fee02 = t353;
    *(uint8_t*)0x7fff001fee01 = t354;
    *(uint64_t*)0x7fff001fee00 = v3518;

    // 0x1415f086c: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t355;
    *(uint8_t*)0x7fff001fed6e = t356;
    *(uint8_t*)0x7fff001fed6d = t357;
    *(uint8_t*)0x7fff001fed6c = t358;
    *(uint8_t*)0x7fff001fed6b = t359;
    *(uint8_t*)0x7fff001fed6a = t360;
    *(uint8_t*)0x7fff001fed69 = t361;
    *(uint64_t*)0x7fff001fed68 = v3920;

    // 0x1415f08c2: cmp r10, rax
    *(bytes<0>*)<sym> = t362;

    // 0x1415f0901: mov qword ptr [rcx + r15], rsi
    *(uint8_t*)0x7fff001fed1f = 0x48;
    *(uint8_t*)0x7fff001fed1e = 0xdb;
    *(uint8_t*)0x7fff001fed1d = 0x94;
    *(uint8_t*)0x7fff001fed1c = 0x73;
    *(uint8_t*)0x7fff001fed1b = 0x44;
    *(uint8_t*)0x7fff001fed1a = 0x9b;
    *(uint8_t*)0x7fff001fed19 = 0xe0;
    *(uint64_t*)0x7fff001fed18 = v4085;

    // 0x1415f0905: and r14d, r8d
    *(bytes<0>*)<sym> = t363;

    // 0x1415f0908: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t364;
    *(uint8_t*)0x7fff001fed8e = t365;
    *(uint8_t*)0x7fff001fed8d = t366;
    *(uint8_t*)0x7fff001fed8c = t367;
    *(uint8_t*)0x7fff001fed8b = t368;
    *(uint8_t*)0x7fff001fed8a = t369;
    *(uint8_t*)0x7fff001fed89 = t370;
    *(uint64_t*)0x7fff001fed88 = v4099;

    // 0x1415f097a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t371;
    *(uint8_t*)0x7fff001feda6 = t372;
    *(uint8_t*)0x7fff001feda5 = t373;
    *(uint8_t*)0x7fff001feda4 = t374;
    *(uint8_t*)0x7fff001feda3 = t375;
    *(uint8_t*)0x7fff001feda2 = t376;
    *(uint8_t*)0x7fff001feda1 = t377;
    *(uint64_t*)0x7fff001feda0 = v4228;

    // 0x1415f099b: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t378;
    *(uint8_t*)0x7fff001fed96 = t379;
    *(uint8_t*)0x7fff001fed95 = t380;
    *(uint8_t*)0x7fff001fed94 = t381;
    *(uint8_t*)0x7fff001fed93 = t382;
    *(uint8_t*)0x7fff001fed92 = t383;
    *(uint8_t*)0x7fff001fed91 = t384;
    *(uint64_t*)0x7fff001fed90 = v4043;

    // 0x1415f09c7: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t385;
    *(uint8_t*)0x7fff001fedae = t386;
    *(uint8_t*)0x7fff001fedad = t387;
    *(uint8_t*)0x7fff001fedac = t388;
    *(uint8_t*)0x7fff001fedab = t389;
    *(uint8_t*)0x7fff001fedaa = t390;
    *(uint8_t*)0x7fff001feda9 = t391;
    *(uint64_t*)0x7fff001feda8 = v4321;

    // 0x1415f09f6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4376;

    // 0x1415f0a19: and ecx, esi
    *(bytes<0>*)<sym> = t392;

    // 0x1415f0a1e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t393;
    *(uint8_t*)0x7fff001fee26 = t394;
    *(uint8_t*)0x7fff001fee25 = t395;
    *(uint8_t*)0x7fff001fee24 = t396;
    *(uint8_t*)0x7fff001fee23 = t397;
    *(uint8_t*)0x7fff001fee22 = t398;
    *(uint8_t*)0x7fff001fee21 = t399;
    *(uint64_t*)0x7fff001fee20 = v4427;

    // 0x1415f0b7b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x29d6b27430994a58;

    // 0x1415f0bef: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4896;

    // 0x1415f0bf6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t400;
    *(uint8_t*)0x7fff001fedb6 = t401;
    *(uint8_t*)0x7fff001fedb5 = t402;
    *(uint8_t*)0x7fff001fedb4 = t403;
    *(uint8_t*)0x7fff001fedb3 = t404;
    *(uint8_t*)0x7fff001fedb2 = t405;
    *(uint8_t*)0x7fff001fedb1 = t406;
    *(uint64_t*)0x7fff001fedb0 = v5006;

    // 0x1415f0c1a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t407;
    *(uint8_t*)0x7fff001fedbe = t408;
    *(uint8_t*)0x7fff001fedbd = t409;
    *(uint8_t*)0x7fff001fedbc = t410;
    *(uint8_t*)0x7fff001fedbb = t411;
    *(uint8_t*)0x7fff001fedba = t412;
    *(uint8_t*)0x7fff001fedb9 = t413;
    *(uint64_t*)0x7fff001fedb8 = v5041;

    // 0x1415f0c2b: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xee;
    *(uint64_t*)0x7fff001fee18 = v2673;

    // 0x1415f0c35: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4753;

    // 0x1415f0ce8: movzx eax, cl
    *(bytes<0>*)<sym> = t414;
    *(bytes<0>*)<sym> = t415;

    // 0x1415f0ceb: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5117;

    // 0x1415f0cf9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t416;
    *(uint8_t*)0x7fff001fee16 = t417;
    *(uint8_t*)0x7fff001fee15 = t418;
    *(uint8_t*)0x7fff001fee14 = t419;
    *(uint8_t*)0x7fff001fee13 = t420;
    *(uint8_t*)0x7fff001fee12 = t421;
    *(uint8_t*)0x7fff001fee11 = t422;
    *(uint64_t*)0x7fff001fee10 = v5328;

    // 0x1415f0d16: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t423;
    *(uint8_t*)0x7fff001fedfe = t424;
    *(uint8_t*)0x7fff001fedfd = t425;
    *(uint8_t*)0x7fff001fedfc = t426;
    *(uint8_t*)0x7fff001fedfb = t427;
    *(uint8_t*)0x7fff001fedfa = t428;
    *(uint8_t*)0x7fff001fedf9 = t429;
    *(uint64_t*)0x7fff001fedf8 = v5384;

    // 0x1415f0d2e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t430;
    *(uint8_t*)0x7fff001fee06 = t431;
    *(uint8_t*)0x7fff001fee05 = t432;
    *(uint8_t*)0x7fff001fee04 = t433;
    *(uint8_t*)0x7fff001fee03 = t434;
    *(uint8_t*)0x7fff001fee02 = t435;
    *(uint8_t*)0x7fff001fee01 = t436;
    *(uint64_t*)0x7fff001fee00 = v5419;

    // 0x1415f0da1: and r10d, 0x12fc376
    *(bytes<0>*)<sym> = t437;

    // 0x1415f0daa: cmp rdx, rsi
    *(bytes<0>*)<sym> = t438;

    // 0x1415f0dc5: mov qword ptr [r15 + r13], r12
    *(uint8_t*)0x7fff001ff00f = t439;
    *(uint8_t*)0x7fff001ff00e = t440;
    *(uint8_t*)0x7fff001ff00d = t441;
    *(uint8_t*)0x7fff001ff00c = t442;
    *(uint8_t*)0x7fff001ff00b = t443;
    *(uint8_t*)0x7fff001ff00a = t444;
    *(uint8_t*)0x7fff001ff009 = t445;
    *(uint64_t*)0x7fff001ff008 = v5596;

    // 0x1415f0dc9: or ecx, r10d
    *(bytes<0>*)<sym> = t446;

    // 0x1415f0dd6: cmp rsi, r10
    *(bytes<0>*)<sym> = t447;

    // 0x1415f0de1: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t448;
    *(uint8_t*)0x7fff001fee46 = t449;
    *(uint8_t*)0x7fff001fee45 = t450;
    *(uint8_t*)0x7fff001fee44 = t451;
    *(uint8_t*)0x7fff001fee43 = t452;
    *(uint8_t*)0x7fff001fee42 = t453;
    *(uint8_t*)0x7fff001fee41 = t454;
    *(uint64_t*)0x7fff001fee40 = v5627;

    // 0x1415f0de5: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t455;
    *(uint8_t*)0x7fff001fee4e = t456;
    *(uint8_t*)0x7fff001fee4d = t457;
    *(uint8_t*)0x7fff001fee4c = t458;
    *(uint8_t*)0x7fff001fee4b = t459;
    *(uint8_t*)0x7fff001fee4a = t460;
    *(uint8_t*)0x7fff001fee49 = t461;
    *(uint64_t*)0x7fff001fee48 = v5128;

    // 0x1415f0dea: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t462;
    *(uint8_t*)0x7fff001fee76 = t463;
    *(uint8_t*)0x7fff001fee75 = t464;
    *(uint8_t*)0x7fff001fee74 = t465;
    *(uint8_t*)0x7fff001fee73 = t466;
    *(uint8_t*)0x7fff001fee72 = t467;
    *(uint8_t*)0x7fff001fee71 = t468;
    *(uint64_t*)0x7fff001fee70 = v5232;

    // 0x1415f0def: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t469;
    *(uint8_t*)0x7fff001fee8e = t470;
    *(uint8_t*)0x7fff001fee8d = t471;
    *(uint8_t*)0x7fff001fee8c = t472;
    *(uint8_t*)0x7fff001fee8b = t473;
    *(uint8_t*)0x7fff001fee8a = t474;
    *(uint8_t*)0x7fff001fee89 = t475;
    *(uint64_t*)0x7fff001fee88 = v5352;

    // 0x1415f0df8: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t476;
    *(uint8_t*)0x7fff001fee96 = t477;
    *(uint8_t*)0x7fff001fee95 = t478;
    *(uint8_t*)0x7fff001fee94 = t479;
    *(uint8_t*)0x7fff001fee93 = t480;
    *(uint8_t*)0x7fff001fee92 = t481;
    *(uint8_t*)0x7fff001fee91 = t482;
    *(uint64_t*)0x7fff001fee90 = v5675;

    // 0x1415f0e01: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t483;
    *(uint8_t*)0x7fff001fef2e = t484;
    *(uint8_t*)0x7fff001fef2d = t485;
    *(uint8_t*)0x7fff001fef2c = t486;
    *(uint8_t*)0x7fff001fef2b = t487;
    *(uint8_t*)0x7fff001fef2a = t488;
    *(uint8_t*)0x7fff001fef29 = t489;
    *(uint64_t*)0x7fff001fef28 = v5688;

    // 0x1415f0e09: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t490;
    *(uint8_t*)0x7fff001fef36 = t491;
    *(uint8_t*)0x7fff001fef35 = t492;
    *(uint8_t*)0x7fff001fef34 = t493;
    *(uint8_t*)0x7fff001fef33 = t494;
    *(uint8_t*)0x7fff001fef32 = t495;
    *(uint8_t*)0x7fff001fef31 = t496;
    *(uint64_t*)0x7fff001fef30 = v5488;

    // 0x1415f0e11: adc ebx, 0
    *(bytes<0>*)<sym> = t497;

    // 0x1415f0e14: sub ebx, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x1415f0e16: add ebx, 0x197e1bb
    *(bytes<0>*)<sym> = t499;

    // 0x1415f0e32: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t500;
    *(uint8_t*)0x7fff001fef3e = t501;
    *(uint8_t*)0x7fff001fef3d = t502;
    *(uint8_t*)0x7fff001fef3c = t503;
    *(uint8_t*)0x7fff001fef3b = t504;
    *(uint8_t*)0x7fff001fef3a = t505;
    *(uint8_t*)0x7fff001fef39 = t506;
    *(uint64_t*)0x7fff001fef38 = v5767;

    // 0x1415f0e6a: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t507;
    *(uint8_t*)0x7fff001fef9e = t508;
    *(uint8_t*)0x7fff001fef9d = t509;
    *(uint8_t*)0x7fff001fef9c = t510;
    *(uint8_t*)0x7fff001fef9b = t511;
    *(uint8_t*)0x7fff001fef9a = t512;
    *(uint8_t*)0x7fff001fef99 = t513;
    *(uint64_t*)0x7fff001fef98 = v5821;

    // 0x1415f0e91: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t514;
    *(uint8_t*)0x7fff001fefb6 = t515;
    *(uint8_t*)0x7fff001fefb5 = t516;
    *(uint8_t*)0x7fff001fefb4 = t517;
    *(uint8_t*)0x7fff001fefb3 = t518;
    *(uint8_t*)0x7fff001fefb2 = t519;
    *(uint8_t*)0x7fff001fefb1 = t520;
    *(uint64_t*)0x7fff001fefb0 = v5882;

    // 0x1415f0ee1: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t521;
    *(uint8_t*)0x7fff001fefde = t522;
    *(uint8_t*)0x7fff001fefdd = t523;
    *(uint8_t*)0x7fff001fefdc = t524;
    *(uint8_t*)0x7fff001fefdb = t525;
    *(uint8_t*)0x7fff001fefda = t526;
    *(uint8_t*)0x7fff001fefd9 = t527;
    *(uint64_t*)0x7fff001fefd8 = v5959;

    // 0x140442f4c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x2f;
    *(uint64_t*)0x7fff001fee38 = 0x140442f51;

    // 0x140442f59: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x2f;
    *(uint64_t*)0x7fff001feff8 = 0x140442f5d;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;
```
