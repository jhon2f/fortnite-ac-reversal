# Devirtualized pseudocode — chain driver_1403f8f9d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f8f9d` |
| seed | `0x68469972b3c8789d` |
| insns_emulated | `3898` |
| expected_insns | `666` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2f4fcb79eebafd1a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 989 |
| raw mem_writes | 8553 |
| stmts after lifting | 4556 |
| constant-only writes before fold | 2848 |
| constant-only writes after fold  | 2848 |
| byte-stores coalesced | 371 |
| stmts killed by DCE | 2001 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x602078deb751f1e2
   rcx = 0xc25a5798d9cf5ab0
   rdx = 0x0
   r12 = 0x7fff001feec4
   r13 = 0x2000000
   rsp = 0x7fff001fedf8
   rip = 0x2f4fcb79eebafd1c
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
   t10 = (v3675 ^ v3673)
   t11 = (v3677 * v3673)
   t12 = (v3688 >> 0x3c)
   t13 = (v3697 >> 0x20)
   t14 = (v3699 >> (zext<64>(extract<7:0>(v3690)) & 0x3f))
   t15 = (v3715 ^ v3713)
   t16 = (v3717 * v3713)
   t17 = (v3728 >> 0x3c)
   t18 = (v3737 >> 0x20)
   t19 = (v3739 >> (zext<64>(extract<7:0>(v3730)) & 0x3f))
   t20 = (v3706 ^ v3684)
   t21 = (v3753 * v3673)
   t22 = (v3746 ^ v3724)
   t23 = (v3764 * v3713)
   t24 = (v3777 ^ v3775)
   t25 = (v3779 * v3775)
   t26 = (v3790 >> 0x3c)
   t27 = (v3799 >> 0x20)
   t28 = (v3801 >> (zext<64>(extract<7:0>(v3792)) & 0x3f))
   t29 = (v3808 ^ v3786)
   t30 = (v3815 * v3775)
   t31 = (v3822 ^ v3760)
   t32 = (v3835 ^ v3833)
   t33 = (v3848 * v3833)
   t34 = (v3859 >> 0x3c)
   t35 = (v3868 >> 0x20)
   t36 = (v3870 >> (zext<64>(extract<7:0>(v3861)) & 0x3f))
   t37 = (v3884 ^ v3826)
   t38 = (v3877 ^ v3855)
   t39 = (v3893 * v3833)
   t40 = (v3900 ^ v3760)
   t41 = (v3911 ^ v3904)
   t42 = (v3771 ^ v3760)
   t43 = (v3938 + v3920)
   t44 = (v3913 | v3886)
   t45 = concat(0x0, ((v3960 == 1) ? 0x1 : 0x0))
   t46 = (v3518 ^ v3964)
   t47 = (v3966 * v3964)
   t48 = (v3977 >> 0x3c)
   t49 = (v3986 >> 0x20)
   t50 = (v3988 >> (zext<64>(extract<7:0>(v3979)) & 0x3f))
   t51 = (v3995 ^ v3973)
   t52 = (v4002 * v3964)
   t53 = (v4009 ^ v3760)
   t54 = concat(0x0, ((v4035 == 1) ? 0x1 : 0x0))
   t55 = (v4045 ^ v4041)
   t56 = (v4047 * v4041)
   t57 = (v4058 >> 0x3c)
   t58 = (v4067 >> 0x20)
   t59 = (v4069 >> (zext<64>(extract<7:0>(v4060)) & 0x3f))
   t60 = zext<?>(v4098)
   t61 = (v4076 ^ v4054)
   t62 = (v4117 * v4041)
   t63 = (v4130 ^ v4128)
   t64 = (v4132 * v4128)
   t65 = (v4143 >> 0x3c)
   t66 = (v4152 >> 0x20)
   t67 = (v4154 >> (zext<64>(extract<7:0>(v4145)) & 0x3f))
   t68 = (v4161 ^ v4139)
   t69 = (v4168 * v4128)
   t70 = (v4175 ^ v4124)
   t71 = (v4188 ^ v4186)
   t72 = (v4190 * v4186)
   t73 = (v4201 >> 0x3c)
   t74 = (v4210 >> 0x20)
   t75 = (v4212 >> (zext<64>(extract<7:0>(v4203)) & 0x3f))
   t76 = (v4226 ^ v4179)
   t77 = (v4219 ^ v4197)
   t78 = (v4248 * v4186)
   t79 = (v4255 ^ v4124)
   t80 = (v4268 ^ v4266)
   t81 = (v4283 * v4266)
   t82 = (v4294 >> 0x3c)
   t83 = (v4303 >> 0x20)
   t84 = (v4305 >> (zext<64>(extract<7:0>(v4296)) & 0x3f))
   t85 = (v4319 ^ v4259)
   t86 = (v4312 ^ v4290)
   t87 = (v4339 * v4266)
   t88 = (v4346 ^ v4124)
   t89 = (v4357 ^ v4350)
   t90 = (v3940 * v4099)
   t91 = (v4394 - v4366)
   t92 = (v4321 | v4235)
   t93 = (v4408 | v4359)
   t94 = concat(0x0, ((v4420 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v4426)
   t96 = (v4449 ^ v4447)
   t97 = (v4451 * v4447)
   t98 = (v4462 >> 0x3c)
   t99 = (v4471 >> 0x20)
  t100 = (v4473 >> (zext<64>(extract<7:0>(v4464)) & 0x3f))
  t101 = (v4480 ^ v4458)
  t102 = (v4487 * v4447)
  t103 = (v4494 ^ v4124)
  t104 = (v4404 + v4366)
  t105 = (v4498 - v4505)
  t106 = (v4521 + v4513)
  t107 = (v4523 * v4434)
  t108 = (v4577 - v4505)
  t109 = (v4579 - v4531)
  t110 = (v4921 - v4505)
  t111 = (v4923 - v4531)
  t112 = (v4947 + v4939)
  t113 = (v4505 + v3479)
  t114 = (v4957 + v4531)
  t115 = (v4981 + v4973)
  t116 = (v5027 - v5029)
  t117 = (v5039 | v4376)
  t118 = (v5031 * v5041)
  t119 = (v5065 - v5029)
  t120 = (v5029 + v5048)
  t121 = (v5067 - v5048)
  t122 = (v5149 - v5151)
  t123 = (v5153 + v5140)
  t124 = (v5169 + v5161)
  t125 = (v5171 * v5052)
  t126 = (v5202 - v5151)
  t127 = (v5204 - v5198)
  t128 = (v5224 + v5151)
  t129 = (v4359 | v4321)
  t130 = (v5270 | v4228)
  t131 = concat(0x9aa31aa027704f, ((v5295 == 0) ? 0x1 : 0x0))
  t132 = concat(0x9aa31aa027704f, (((v5295 == 0) ? 0x1 : 0x0) & 0xc2))
  t133 = zext<?>(v5314)
  t134 = (v5262 * v5328)
  t135 = (v5335 + v3215)
  t136 = (v5360 + v5362)
  t137 = (v5364 - v5250)
  t138 = (v5372 * v5339)
  t139 = (v5380 + v5025)
  t140 = (v5403 - v5405)
  t141 = (v5438 * v5440)
  t142 = (v5500 & v5496)
  t143 = (v5502 + v5502)
  t144 = (v5496 + v5498)
  t145 = (v5517 - v5509)
  t146 = (v5525 & v5535)
  t147 = (v5527 & v5535)
  t148 = (v5551 >> 0x27)
  t149 = (v5498 >> 0x26)
  t150 = zext<?>(v5567)
  t151 = concat(0x0, (((~(v5584) & ~(v5588)) == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v5609)
  t153 = zext<?>(v5712)
  t154 = zext<?>(v5721)
  t155 = zext<?>(v5730)
  t156 = (v5731 << 0x27)
  t157 = (v5739 | v5544)
  t158 = (v5753 - v5746)
  t159 = (v5755 * v5328)
  t160 = (v5763 + v5746)
  t161 = (v5788 - v5795)
  t162 = (v5805 + v5797)
  t163 = (v5746 - v5840)
  t164 = (v5842 * v5041)
  t165 = (v5190 - v5840)
  t166 = (v5840 + v5850)
  t167 = (v5854 - v5850)
  t168 = (v5901 + v3920)
  t169 = (v5903 * v5911)
  t170 = (v4914 - v5913)
  t171 = (v5925 + v5917)
  t172 = (v5913 + v3479)
  t173 = (v5943 + v5935)
  t174 = (v5978 * v5911)
  t175 = (v5984 * v5911)
  t176 = (v5990 + v5986)
  t177 = (v5986 - v6000)
  t178 = (v6012 + v6004)
  t179 = (v6014 * v4427)
  t180 = (v6004 - v6022)
  t181 = (v6034 + v6026)
  t182 = (v6056 + v6048)
  t183 = (v5980 + v3522)
  t184 = (v6070 + v6000)
  t185 = (v6078 + v6022)
  t186 = (v6110 + v6102)
  t187 = (v6112 + v5627)
  t188 = zext<?>(v6934)
  t189 = zext<?>(v7011)
  t190 = zext<?>(v7088)
  t191 = zext<?>(v7241)
  t192 = zext<?>(v7470)
  t193 = zext<?>(v7509)
  t194 = zext<?>(v7586)
  t195 = zext<?>(v7701)
  t196 = zext<?>(v7740)
  t197 = zext<?>(v7779)
  t198 = (v8134 ^ v8120)
  t199 = zext<?>(v9239)
  t200 = zext<?>(v9392)
  t201 = zext<?>(v9621)
  t202 = zext<?>(v9660)
  t203 = zext<?>(v9851)
  t204 = zext<?>(v9928)
  t205 = (v10238 ^ v10086)
  t206 = (v10304 ^ v10086)
  t207 = (v10343 ^ v10086)
  t208 = (v10567 * v10565)
  t209 = (v10573 >> 0x20)
  t210 = (v10582 >> 0x3c)
  t211 = (v10575 >> (zext<64>(extract<7:0>(v10584)) & 0x3f))
  t212 = (v10591 ^ v10569)
  t213 = (v10598 * v10565)
  t214 = (v10605 ^ v10563)
  t215 = (v10616 * v10609)
  t216 = (v10622 ^ v10563)
  t217 = (v10624 ^ v10618)
  t218 = (v10638 * v10609)
  t219 = (v10644 ^ v10640)
  t220 = (v10653 * v10609)
  t221 = (v10659 - v10655)
  t222 = extract<63:56>(v2048)
  t223 = extract<55:48>(v2048)
  t224 = extract<47:40>(v2048)
  t225 = extract<39:32>(v2048)
  t226 = extract<31:24>(v2048)
  t227 = extract<23:16>(v2048)
  t228 = extract<15:8>(v2048)
  t229 = extract<63:56>(v2050)
  t230 = extract<55:48>(v2050)
  t231 = extract<47:40>(v2050)
  t232 = extract<39:32>(v2050)
  t233 = extract<31:24>(v2050)
  t234 = extract<23:16>(v2050)
  t235 = extract<15:8>(v2050)
  t236 = extract<63:56>(v2054)
  t237 = extract<55:48>(v2054)
  t238 = extract<47:40>(v2054)
  t239 = extract<39:32>(v2054)
  t240 = extract<31:24>(v2054)
  t241 = extract<23:16>(v2054)
  t242 = extract<15:8>(v2054)
  t243 = extract<63:56>(v2058)
  t244 = extract<55:48>(v2058)
  t245 = extract<47:40>(v2058)
  t246 = extract<39:32>(v2058)
  t247 = extract<31:24>(v2058)
  t248 = extract<23:16>(v2058)
  t249 = extract<15:8>(v2058)
  t250 = extract<63:56>(v2056)
  t251 = extract<55:48>(v2056)
  t252 = extract<47:40>(v2056)
  t253 = extract<39:32>(v2056)
  t254 = extract<31:24>(v2056)
  t255 = extract<23:16>(v2056)
  t256 = extract<15:8>(v2056)
  t257 = extract<63:56>(v2051)
  t258 = extract<55:48>(v2051)
  t259 = extract<47:40>(v2051)
  t260 = extract<39:32>(v2051)
  t261 = extract<31:24>(v2051)
  t262 = extract<23:16>(v2051)
  t263 = extract<15:8>(v2051)
  t264 = extract<63:56>(v2053)
  t265 = extract<55:48>(v2053)
  t266 = extract<47:40>(v2053)
  t267 = extract<39:32>(v2053)
  t268 = extract<31:24>(v2053)
  t269 = extract<23:16>(v2053)
  t270 = extract<15:8>(v2053)
  t271 = extract<63:56>(v2055)
  t272 = extract<55:48>(v2055)
  t273 = extract<47:40>(v2055)
  t274 = extract<39:32>(v2055)
  t275 = extract<31:24>(v2055)
  t276 = extract<23:16>(v2055)
  t277 = extract<15:8>(v2055)
  t278 = extract<63:56>(v2057)
  t279 = extract<55:48>(v2057)
  t280 = extract<47:40>(v2057)
  t281 = extract<39:32>(v2057)
  t282 = extract<31:24>(v2057)
  t283 = extract<23:16>(v2057)
  t284 = extract<15:8>(v2057)
  t285 = extract<63:56>(v2403)
  t286 = extract<55:48>(v2403)
  t287 = extract<47:40>(v2403)
  t288 = extract<39:32>(v2403)
  t289 = extract<31:24>(v2403)
  t290 = extract<23:16>(v2403)
  t291 = extract<15:8>(v2403)
  t292 = extract<63:56>(v2059)
  t293 = extract<55:48>(v2059)
  t294 = extract<47:40>(v2059)
  t295 = extract<39:32>(v2059)
  t296 = extract<31:24>(v2059)
  t297 = extract<23:16>(v2059)
  t298 = extract<15:8>(v2059)
  t299 = extract<63:56>(v2049)
  t300 = extract<55:48>(v2049)
  t301 = extract<47:40>(v2049)
  t302 = extract<39:32>(v2049)
  t303 = extract<31:24>(v2049)
  t304 = extract<23:16>(v2049)
  t305 = extract<15:8>(v2049)
  t306 = extract<63:56>(v3324)
  t307 = extract<55:48>(v3324)
  t308 = extract<47:40>(v3324)
  t309 = extract<39:32>(v3324)
  t310 = extract<31:24>(v3324)
  t311 = extract<23:16>(v3324)
  t312 = extract<15:8>(v3324)
  t313 = (extract<31:0>(v3432) + zext<?>(v3441))
  t314 = extract<63:56>(v3492)
  t315 = extract<55:48>(v3492)
  t316 = extract<47:40>(v3492)
  t317 = extract<39:32>(v3492)
  t318 = extract<31:24>(v3492)
  t319 = extract<23:16>(v3492)
  t320 = extract<15:8>(v3492)
  t321 = extract<63:56>(v3505)
  t322 = extract<55:48>(v3505)
  t323 = extract<47:40>(v3505)
  t324 = extract<39:32>(v3505)
  t325 = extract<31:24>(v3505)
  t326 = extract<23:16>(v3505)
  t327 = extract<15:8>(v3505)
  t328 = extract<63:56>(v3535)
  t329 = extract<55:48>(v3535)
  t330 = extract<47:40>(v3535)
  t331 = extract<39:32>(v3535)
  t332 = extract<31:24>(v3535)
  t333 = extract<23:16>(v3535)
  t334 = extract<15:8>(v3535)
  t335 = extract<63:56>(v3548)
  t336 = extract<55:48>(v3548)
  t337 = extract<47:40>(v3548)
  t338 = extract<39:32>(v3548)
  t339 = extract<31:24>(v3548)
  t340 = extract<23:16>(v3548)
  t341 = extract<15:8>(v3548)
  t342 = extract<63:56>(v3563)
  t343 = extract<55:48>(v3563)
  t344 = extract<47:40>(v3563)
  t345 = extract<39:32>(v3563)
  t346 = extract<31:24>(v3563)
  t347 = extract<23:16>(v3563)
  t348 = extract<15:8>(v3563)
  t349 = extract<63:56>(v3561)
  t350 = extract<55:48>(v3561)
  t351 = extract<47:40>(v3561)
  t352 = extract<39:32>(v3561)
  t353 = extract<31:24>(v3561)
  t354 = extract<23:16>(v3561)
  t355 = extract<15:8>(v3561)
  t356 = extract<63:56>(v3594)
  t357 = extract<55:48>(v3594)
  t358 = extract<47:40>(v3594)
  t359 = extract<39:32>(v3594)
  t360 = extract<31:24>(v3594)
  t361 = extract<23:16>(v3594)
  t362 = extract<15:8>(v3594)
  t363 = extract<63:56>(v3518)
  t364 = extract<55:48>(v3518)
  t365 = extract<47:40>(v3518)
  t366 = extract<39:32>(v3518)
  t367 = extract<31:24>(v3518)
  t368 = extract<23:16>(v3518)
  t369 = extract<15:8>(v3518)
  t370 = extract<63:56>(v3920)
  t371 = extract<55:48>(v3920)
  t372 = extract<47:40>(v3920)
  t373 = extract<39:32>(v3920)
  t374 = extract<31:24>(v3920)
  t375 = extract<23:16>(v3920)
  t376 = extract<15:8>(v3920)
  t377 = (v4013 - v4020)
  t378 = (extract<31:0>(v4039) & extract<31:0>(v3962))
  t379 = extract<63:56>(v4099)
  t380 = extract<55:48>(v4099)
  t381 = extract<47:40>(v4099)
  t382 = extract<39:32>(v4099)
  t383 = extract<31:24>(v4098)
  t384 = extract<23:16>(v4098)
  t385 = extract<15:8>(v4098)
  t386 = extract<63:56>(v4228)
  t387 = extract<55:48>(v4228)
  t388 = extract<47:40>(v4228)
  t389 = extract<39:32>(v4228)
  t390 = extract<31:24>(v4228)
  t391 = extract<23:16>(v4228)
  t392 = extract<15:8>(v4228)
  t393 = extract<63:56>(v4043)
  t394 = extract<55:48>(v4043)
  t395 = extract<47:40>(v4043)
  t396 = extract<39:32>(v4043)
  t397 = extract<31:24>(v4043)
  t398 = extract<23:16>(v4043)
  t399 = extract<15:8>(v4043)
  t400 = extract<63:56>(v4321)
  t401 = extract<55:48>(v4321)
  t402 = extract<47:40>(v4321)
  t403 = extract<39:32>(v4321)
  t404 = extract<31:24>(v4321)
  t405 = extract<23:16>(v4321)
  t406 = extract<15:8>(v4321)
  t407 = (extract<31:0>(v4424) & 0x1)
  t408 = extract<63:56>(v4427)
  t409 = extract<55:48>(v4427)
  t410 = extract<47:40>(v4427)
  t411 = extract<39:32>(v4427)
  t412 = extract<31:24>(v4426)
  t413 = extract<23:16>(v4426)
  t414 = extract<15:8>(v4426)
  t415 = extract<63:56>(v5006)
  t416 = extract<55:48>(v5006)
  t417 = extract<47:40>(v5006)
  t418 = extract<39:32>(v5006)
  t419 = extract<31:24>(v5006)
  t420 = extract<23:16>(v5006)
  t421 = extract<15:8>(v5006)
  t422 = extract<63:56>(v5041)
  t423 = extract<55:48>(v5041)
  t424 = extract<47:40>(v5041)
  t425 = extract<39:32>(v5041)
  t426 = extract<31:24>(v5041)
  t427 = extract<23:16>(v5041)
  t428 = extract<15:8>(v5041)
  t429 = (((v5295 == 0) ? 0x1 : 0x0) & 0xc2)
  t430 = zext<?>(v5313)
  t431 = extract<63:56>(v5328)
  t432 = extract<55:48>(v5328)
  t433 = extract<47:40>(v5328)
  t434 = extract<39:32>(v5328)
  t435 = extract<31:24>(v5314)
  t436 = extract<23:16>(v5314)
  t437 = extract<15:8>(v5314)
  t438 = extract<63:56>(v5384)
  t439 = extract<55:48>(v5384)
  t440 = extract<47:40>(v5384)
  t441 = extract<39:32>(v5384)
  t442 = extract<31:24>(v5384)
  t443 = extract<23:16>(v5384)
  t444 = extract<15:8>(v5384)
  t445 = extract<63:56>(v5419)
  t446 = extract<55:48>(v5419)
  t447 = extract<47:40>(v5419)
  t448 = extract<39:32>(v5419)
  t449 = extract<31:24>(v5419)
  t450 = extract<23:16>(v5419)
  t451 = extract<15:8>(v5419)
  t452 = (extract<31:0>(v5560) & 0x12fc376)
  t453 = (v5544 - v5537)
  t454 = (extract<31:0>(v5590) | v5567)
  t455 = (v5537 - v5617)
  t456 = extract<63:56>(v5627)
  t457 = extract<55:48>(v5627)
  t458 = extract<47:40>(v5627)
  t459 = extract<39:32>(v5627)
  t460 = extract<31:24>(v5627)
  t461 = extract<23:16>(v5627)
  t462 = extract<15:8>(v5627)
  t463 = extract<63:56>(v5128)
  t464 = extract<55:48>(v5128)
  t465 = extract<47:40>(v5128)
  t466 = extract<39:32>(v5128)
  t467 = extract<31:24>(v5128)
  t468 = extract<23:16>(v5128)
  t469 = extract<15:8>(v5128)
  t470 = extract<63:56>(v5232)
  t471 = extract<55:48>(v5232)
  t472 = extract<47:40>(v5232)
  t473 = extract<39:32>(v5232)
  t474 = extract<31:24>(v5232)
  t475 = extract<23:16>(v5232)
  t476 = extract<15:8>(v5232)
  t477 = extract<63:56>(v5352)
  t478 = extract<55:48>(v5352)
  t479 = extract<47:40>(v5352)
  t480 = extract<39:32>(v5352)
  t481 = extract<31:24>(v5352)
  t482 = extract<23:16>(v5352)
  t483 = extract<15:8>(v5352)
  t484 = extract<63:56>(v5675)
  t485 = extract<55:48>(v5675)
  t486 = extract<47:40>(v5675)
  t487 = extract<39:32>(v5675)
  t488 = extract<31:24>(v5675)
  t489 = extract<23:16>(v5675)
  t490 = extract<15:8>(v5675)
  t491 = extract<63:56>(v5688)
  t492 = extract<55:48>(v5688)
  t493 = extract<47:40>(v5688)
  t494 = extract<39:32>(v5688)
  t495 = extract<31:24>(v5688)
  t496 = extract<23:16>(v5688)
  t497 = extract<15:8>(v5688)
  t498 = (extract<31:0>(v5553) + zext<?>(v5621))
  t499 = (v5712 - v5609)
  t500 = (v5721 + 0x197e1bb)
  t501 = extract<63:56>(v5767)
  t502 = extract<55:48>(v5767)
  t503 = extract<47:40>(v5767)
  t504 = extract<39:32>(v5767)
  t505 = extract<31:24>(v5767)
  t506 = extract<23:16>(v5767)
  t507 = extract<15:8>(v5767)
  t508 = extract<63:56>(v5821)
  t509 = extract<55:48>(v5821)
  t510 = extract<47:40>(v5821)
  t511 = extract<39:32>(v5821)
  t512 = extract<31:24>(v5821)
  t513 = extract<23:16>(v5821)
  t514 = extract<15:8>(v5821)
  t515 = extract<63:56>(v5882)
  t516 = extract<55:48>(v5882)
  t517 = extract<47:40>(v5882)
  t518 = extract<39:32>(v5882)
  t519 = extract<31:24>(v5882)
  t520 = extract<23:16>(v5882)
  t521 = extract<15:8>(v5882)
  t522 = extract<63:56>(v5959)
  t523 = extract<55:48>(v5959)
  t524 = extract<47:40>(v5959)
  t525 = extract<39:32>(v5959)
  t526 = extract<31:24>(v5959)
  t527 = extract<23:16>(v5959)
  t528 = extract<15:8>(v5959)
  t529 = extract<63:56>(v6154)
  t530 = extract<55:48>(v6154)
  t531 = extract<47:40>(v6154)
  t532 = extract<39:32>(v6154)
  t533 = extract<31:24>(v6154)
  t534 = extract<23:16>(v6154)
  t535 = extract<15:8>(v6154)
  t536 = extract<63:56>(v6160)
  t537 = extract<55:48>(v6160)
  t538 = extract<47:40>(v6160)
  t539 = extract<39:32>(v6160)
  t540 = extract<31:24>(v6160)
  t541 = extract<23:16>(v6160)
  t542 = extract<15:8>(v6160)
  t543 = extract<63:56>(v6164)
  t544 = extract<55:48>(v6164)
  t545 = extract<47:40>(v6164)
  t546 = extract<39:32>(v6164)
  t547 = extract<31:24>(v6164)
  t548 = extract<23:16>(v6164)
  t549 = extract<15:8>(v6164)
  t550 = extract<63:56>(v6166)
  t551 = extract<55:48>(v6166)
  t552 = extract<47:40>(v6166)
  t553 = extract<39:32>(v6166)
  t554 = extract<31:24>(v6166)
  t555 = extract<23:16>(v6166)
  t556 = extract<15:8>(v6166)
  t557 = extract<63:56>(v6174)
  t558 = extract<55:48>(v6174)
  t559 = extract<47:40>(v6174)
  t560 = extract<39:32>(v6174)
  t561 = extract<31:24>(v6174)
  t562 = extract<23:16>(v6174)
  t563 = extract<15:8>(v6174)
  t564 = extract<63:56>(v6204)
  t565 = extract<55:48>(v6204)
  t566 = extract<47:40>(v6204)
  t567 = extract<39:32>(v6204)
  t568 = extract<31:24>(v6204)
  t569 = extract<23:16>(v6204)
  t570 = extract<15:8>(v6204)
  t571 = extract<63:56>(v6184)
  t572 = extract<55:48>(v6184)
  t573 = extract<47:40>(v6184)
  t574 = extract<39:32>(v6184)
  t575 = extract<31:24>(v6184)
  t576 = extract<23:16>(v6184)
  t577 = extract<15:8>(v6184)
  t578 = extract<63:56>(v6188)
  t579 = extract<55:48>(v6188)
  t580 = extract<47:40>(v6188)
  t581 = extract<39:32>(v6188)
  t582 = extract<31:24>(v6188)
  t583 = extract<23:16>(v6188)
  t584 = extract<15:8>(v6188)
  t585 = extract<63:56>(v6190)
  t586 = extract<55:48>(v6190)
  t587 = extract<47:40>(v6190)
  t588 = extract<39:32>(v6190)
  t589 = extract<31:24>(v6190)
  t590 = extract<23:16>(v6190)
  t591 = extract<15:8>(v6190)
  t592 = extract<63:56>(v6196)
  t593 = extract<55:48>(v6196)
  t594 = extract<47:40>(v6196)
  t595 = extract<39:32>(v6196)
  t596 = extract<31:24>(v6196)
  t597 = extract<23:16>(v6196)
  t598 = extract<15:8>(v6196)
  t599 = extract<63:56>(v6576)
  t600 = extract<55:48>(v6576)
  t601 = extract<47:40>(v6576)
  t602 = extract<39:32>(v6576)
  t603 = extract<31:24>(v6576)
  t604 = extract<23:16>(v6576)
  t605 = extract<15:8>(v6576)
  t606 = extract<63:56>(v6206)
  t607 = extract<55:48>(v6206)
  t608 = extract<47:40>(v6206)
  t609 = extract<39:32>(v6206)
  t610 = extract<31:24>(v6206)
  t611 = extract<23:16>(v6206)
  t612 = extract<15:8>(v6206)
  t613 = extract<63:56>(v6210)
  t614 = extract<55:48>(v6210)
  t615 = extract<47:40>(v6210)
  t616 = extract<39:32>(v6210)
  t617 = extract<31:24>(v6210)
  t618 = extract<23:16>(v6210)
  t619 = extract<15:8>(v6210)
  t620 = concat(v6267, v6268, v6269, v6270, v6271, v6272, v6273, v6274, v6248, v6249, v6250, v6251, v6252, v6253, v6254, v6255)
  t621 = concat(v6297, v6298, v6299, v6300, v6301, v6302, v6303, v6304, v6278, v6279, v6280, v6281, v6282, v6283, v6284, v6285)
  t622 = concat(v6338, v6339, v6340, v6341, v6342, v6343, v6344, v6345, v6327, v6328, v6329, v6330, v6331, v6332, v6333, v6334)
  t623 = concat(v6444, v6445, v6446, v6447, v6448, v6449, v6450, v6451, v6406, v6407, v6408, v6409, v6410, v6411, v6412, v6413)
  t624 = concat(v6634, v6635, v6636, v6637, v6638, v6639, v6640, v6641, v6623, v6624, v6625, v6626, v6627, v6628, v6629, v6630)
  t625 = concat(v6656, v6657, v6658, v6659, v6660, v6661, v6662, v6663, v6645, v6646, v6647, v6648, v6649, v6650, v6651, v6652)
  t626 = concat(v6697, v6698, v6699, v6700, v6701, v6702, v6703, v6704, v6678, v6679, v6680, v6681, v6682, v6683, v6684, v6685)
  t627 = concat(v6757, v6758, v6759, v6760, v6761, v6762, v6763, v6764, v6738, v6739, v6740, v6741, v6742, v6743, v6744, v6745)
  t628 = concat(v6787, v6788, v6789, v6790, v6791, v6792, v6793, v6794, v6768, v6769, v6770, v6771, v6772, v6773, v6774, v6775)
  t629 = concat(v6798, v6799, v6800, v6801, v6802, v6803, v6804, v6805, v6779, v6780, v6781, v6782, v6783, v6784, v6785, v6786)
  t630 = extract<63:56>(v7923)
  t631 = extract<55:48>(v7923)
  t632 = extract<47:40>(v7923)
  t633 = extract<39:32>(v7923)
  t634 = extract<31:24>(v7923)
  t635 = extract<23:16>(v7923)
  t636 = extract<15:8>(v7923)
  t637 = extract<63:56>(v7915)
  t638 = extract<55:48>(v7915)
  t639 = extract<47:40>(v7915)
  t640 = extract<39:32>(v7915)
  t641 = extract<31:24>(v7915)
  t642 = extract<23:16>(v7915)
  t643 = extract<15:8>(v7915)
  t644 = extract<63:56>(v7917)
  t645 = extract<55:48>(v7917)
  t646 = extract<47:40>(v7917)
  t647 = extract<39:32>(v7917)
  t648 = extract<31:24>(v7917)
  t649 = extract<23:16>(v7917)
  t650 = extract<15:8>(v7917)
  t651 = extract<63:56>(v7927)
  t652 = extract<55:48>(v7927)
  t653 = extract<47:40>(v7927)
  t654 = extract<39:32>(v7927)
  t655 = extract<31:24>(v7927)
  t656 = extract<23:16>(v7927)
  t657 = extract<15:8>(v7927)
  t658 = extract<63:56>(v7925)
  t659 = extract<55:48>(v7925)
  t660 = extract<47:40>(v7925)
  t661 = extract<39:32>(v7925)
  t662 = extract<31:24>(v7925)
  t663 = extract<23:16>(v7925)
  t664 = extract<15:8>(v7925)
  t665 = extract<63:56>(v7913)
  t666 = extract<55:48>(v7913)
  t667 = extract<47:40>(v7913)
  t668 = extract<39:32>(v7913)
  t669 = extract<31:24>(v7913)
  t670 = extract<23:16>(v7913)
  t671 = extract<15:8>(v7913)
  t672 = extract<63:56>(v8177)
  t673 = extract<55:48>(v8177)
  t674 = extract<47:40>(v8177)
  t675 = extract<39:32>(v8177)
  t676 = extract<31:24>(v8177)
  t677 = extract<23:16>(v8177)
  t678 = extract<15:8>(v8177)
  t679 = extract<63:56>(v8183)
  t680 = extract<55:48>(v8183)
  t681 = extract<47:40>(v8183)
  t682 = extract<39:32>(v8183)
  t683 = extract<31:24>(v8183)
  t684 = extract<23:16>(v8183)
  t685 = extract<15:8>(v8183)
  t686 = extract<63:56>(v8266)
  t687 = extract<55:48>(v8266)
  t688 = extract<47:40>(v8266)
  t689 = extract<39:32>(v8266)
  t690 = extract<31:24>(v8266)
  t691 = extract<23:16>(v8266)
  t692 = extract<15:8>(v8266)
  t693 = extract<63:56>(v8317)
  t694 = extract<55:48>(v8317)
  t695 = extract<47:40>(v8317)
  t696 = extract<39:32>(v8317)
  t697 = extract<31:24>(v8317)
  t698 = extract<23:16>(v8317)
  t699 = extract<15:8>(v8317)
  t700 = extract<63:56>(v8319)
  t701 = extract<55:48>(v8319)
  t702 = extract<47:40>(v8319)
  t703 = extract<39:32>(v8319)
  t704 = extract<31:24>(v8319)
  t705 = extract<23:16>(v8319)
  t706 = extract<15:8>(v8319)
  t707 = extract<63:56>(v8327)
  t708 = extract<55:48>(v8327)
  t709 = extract<47:40>(v8327)
  t710 = extract<39:32>(v8327)
  t711 = extract<31:24>(v8327)
  t712 = extract<23:16>(v8327)
  t713 = extract<15:8>(v8327)
  t714 = extract<63:56>(v8357)
  t715 = extract<55:48>(v8357)
  t716 = extract<47:40>(v8357)
  t717 = extract<39:32>(v8357)
  t718 = extract<31:24>(v8357)
  t719 = extract<23:16>(v8357)
  t720 = extract<15:8>(v8357)
  t721 = extract<63:56>(v8337)
  t722 = extract<55:48>(v8337)
  t723 = extract<47:40>(v8337)
  t724 = extract<39:32>(v8337)
  t725 = extract<31:24>(v8337)
  t726 = extract<23:16>(v8337)
  t727 = extract<15:8>(v8337)
  t728 = extract<63:56>(v8341)
  t729 = extract<55:48>(v8341)
  t730 = extract<47:40>(v8341)
  t731 = extract<39:32>(v8341)
  t732 = extract<31:24>(v8341)
  t733 = extract<23:16>(v8341)
  t734 = extract<15:8>(v8341)
  t735 = extract<63:56>(v8343)
  t736 = extract<55:48>(v8343)
  t737 = extract<47:40>(v8343)
  t738 = extract<39:32>(v8343)
  t739 = extract<31:24>(v8343)
  t740 = extract<23:16>(v8343)
  t741 = extract<15:8>(v8343)
  t742 = extract<63:56>(v8729)
  t743 = extract<55:48>(v8729)
  t744 = extract<47:40>(v8729)
  t745 = extract<39:32>(v8729)
  t746 = extract<31:24>(v8729)
  t747 = extract<23:16>(v8729)
  t748 = extract<15:8>(v8729)
  t749 = extract<63:56>(v8363)
  t750 = extract<55:48>(v8363)
  t751 = extract<47:40>(v8363)
  t752 = extract<39:32>(v8363)
  t753 = extract<31:24>(v8363)
  t754 = extract<23:16>(v8363)
  t755 = extract<15:8>(v8363)
  t756 = concat(v8491, v8492, v8493, v8494, v8495, v8496, v8497, v8498, v8480, v8481, v8482, v8483, v8484, v8485, v8486, v8487)
  t757 = concat(v8597, v8598, v8599, v8600, v8601, v8602, v8603, v8604, v8559, v8560, v8561, v8562, v8563, v8564, v8565, v8566)
  t758 = concat(v8787, v8788, v8789, v8790, v8791, v8792, v8793, v8794, v8776, v8777, v8778, v8779, v8780, v8781, v8782, v8783)
  t759 = concat(v8809, v8810, v8811, v8812, v8813, v8814, v8815, v8816, v8798, v8799, v8800, v8801, v8802, v8803, v8804, v8805)
  t760 = concat(v8910, v8911, v8912, v8913, v8914, v8915, v8916, v8917, v8891, v8892, v8893, v8894, v8895, v8896, v8897, v8898)
  t761 = concat(v8951, v8952, v8953, v8954, v8955, v8956, v8957, v8958, v8932, v8933, v8934, v8935, v8936, v8937, v8938, v8939)
  t762 = extract<63:56>(v10078)
  t763 = extract<55:48>(v10078)
  t764 = extract<47:40>(v10078)
  t765 = extract<39:32>(v10078)
  t766 = extract<31:24>(v10078)
  t767 = extract<23:16>(v10078)
  t768 = extract<15:8>(v10078)
  t769 = extract<63:56>(v10068)
  t770 = extract<55:48>(v10068)
  t771 = extract<47:40>(v10068)
  t772 = extract<39:32>(v10068)
  t773 = extract<31:24>(v10068)
  t774 = extract<23:16>(v10068)
  t775 = extract<15:8>(v10068)
  t776 = extract<63:56>(v10076)
  t777 = extract<55:48>(v10076)
  t778 = extract<47:40>(v10076)
  t779 = extract<39:32>(v10076)
  t780 = extract<31:24>(v10076)
  t781 = extract<23:16>(v10076)
  t782 = extract<15:8>(v10076)
  t783 = extract<63:56>(v10066)
  t784 = extract<55:48>(v10066)
  t785 = extract<47:40>(v10066)
  t786 = extract<39:32>(v10066)
  t787 = extract<31:24>(v10066)
  t788 = extract<23:16>(v10066)
  t789 = extract<15:8>(v10066)
  t790 = extract<63:56>(v10070)
  t791 = extract<55:48>(v10070)
  t792 = extract<47:40>(v10070)
  t793 = extract<39:32>(v10070)
  t794 = extract<31:24>(v10070)
  t795 = extract<23:16>(v10070)
  t796 = extract<15:8>(v10070)
  t797 = extract<63:56>(v10082)
  t798 = extract<55:48>(v10082)
  t799 = extract<47:40>(v10082)
  t800 = extract<39:32>(v10082)
  t801 = extract<31:24>(v10082)
  t802 = extract<23:16>(v10082)
  t803 = extract<15:8>(v10082)
  t804 = extract<63:56>(v10240)
  t805 = extract<55:48>(v10240)
  t806 = extract<47:40>(v10240)
  t807 = extract<39:32>(v10240)
  t808 = extract<31:24>(v10240)
  t809 = extract<23:16>(v10240)
  t810 = extract<15:8>(v10240)
  t811 = extract<63:56>(v10306)
  t812 = extract<55:48>(v10306)
  t813 = extract<47:40>(v10306)
  t814 = extract<39:32>(v10306)
  t815 = extract<31:24>(v10306)
  t816 = extract<23:16>(v10306)
  t817 = extract<15:8>(v10306)
  t818 = extract<63:56>(v10345)
  t819 = extract<55:48>(v10345)
  t820 = extract<47:40>(v10345)
  t821 = extract<39:32>(v10345)
  t822 = extract<31:24>(v10345)
  t823 = extract<23:16>(v10345)
  t824 = extract<15:8>(v10345)
  t825 = extract<63:56>(v10379)
  t826 = extract<55:48>(v10379)
  t827 = extract<47:40>(v10379)
  t828 = extract<39:32>(v10379)
  t829 = extract<31:24>(v10379)
  t830 = extract<23:16>(v10379)
  t831 = extract<15:8>(v10379)
  t832 = extract<63:56>(v10489)
  t833 = extract<55:48>(v10489)
  t834 = extract<47:40>(v10489)
  t835 = extract<39:32>(v10489)
  t836 = extract<31:24>(v10489)
  t837 = extract<23:16>(v10489)
  t838 = extract<15:8>(v10489)
  t839 = extract<7:0>(v10655)
  t840 = (0x2 * extract<7:0>(v10655))
  t841 = (0x3 * extract<7:0>(v10655))
  t842 = (0x4 * extract<7:0>(v10655))
  t843 = (0x5 * extract<7:0>(v10655))
  t844 = (0x6 * extract<7:0>(v10655))
  t845 = (0x7 * extract<7:0>(v10655))
  t846 = (0x8 * extract<7:0>(v10655))
  t847 = (0x9 * extract<7:0>(v10655))
  t848 = (0xa * extract<7:0>(v10655))
  t849 = (0xb * extract<7:0>(v10655))
  t850 = (0xc * extract<7:0>(v10655))
  t851 = (0xd * extract<7:0>(v10655))
  t852 = (0xe * extract<7:0>(v10655))
  t853 = (0xf * extract<7:0>(v10655))
  t854 = (0x10 * extract<7:0>(v10655))
  t855 = (0x11 * extract<7:0>(v10655))
  t856 = (0x12 * extract<7:0>(v10655))
  t857 = (0x13 * extract<7:0>(v10655))
  t858 = (0x14 * extract<7:0>(v10655))
  t859 = (0x15 * extract<7:0>(v10655))
  t860 = (0x16 * extract<7:0>(v10655))
  t861 = (0x17 * extract<7:0>(v10655))
  t862 = (0x18 * extract<7:0>(v10655))
  t863 = (0x19 * extract<7:0>(v10655))
  t864 = (0x1a * extract<7:0>(v10655))
  t865 = (0x1b * extract<7:0>(v10655))
  t866 = (0x1c * extract<7:0>(v10655))
  t867 = (0x1d * extract<7:0>(v10655))
  t868 = (0x1e * extract<7:0>(v10655))
  t869 = (0x1f * extract<7:0>(v10655))
  t870 = (0x20 * extract<7:0>(v10655))
  t871 = (0x21 * extract<7:0>(v10655))
  t872 = (0x22 * extract<7:0>(v10655))
  t873 = (0x23 * extract<7:0>(v10655))
  t874 = (0x24 * extract<7:0>(v10655))
  t875 = (0x25 * extract<7:0>(v10655))
  t876 = (0x26 * extract<7:0>(v10655))
  t877 = (0x27 * extract<7:0>(v10655))
  t878 = (0x28 * extract<7:0>(v10655))
  t879 = (0x29 * extract<7:0>(v10655))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141512f3d: mov rax, qword ptr [r12]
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

    // 0x1415f057f: add r15, rax
    r15 = v2988;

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

    // 0x1415f078b: add rax, rcx
    rax = v3642;

    // 0x1415f079f: mov rdi, rsi
    rdi = v3518;

    // 0x1415f07a2: xor rdi, rdx
    rdi = t10;

    // 0x1415f07a5: imul rdi, rdx
    rdi = t11;

    // 0x1415f07a9: mov rcx, rdi
    rcx = v3684;

    // 0x1415f07ac: shr rcx, 0x3c
    rcx = t12;

    // 0x1415f07b0: mov rax, rdi
    rax = v3684;

    // 0x1415f07b3: shr rax, 0x20
    rax = t13;

    // 0x1415f07b7: shr rax, cl
    rax = t14;

    // 0x1415f07c4: mov r9, rsi
    r9 = v3518;

    // 0x1415f07c7: xor r9, r8
    r9 = t15;

    // 0x1415f07ca: imul r9, r8
    r9 = t16;

    // 0x1415f07ce: mov rcx, r9
    rcx = v3724;

    // 0x1415f07d1: shr rcx, 0x3c
    rcx = t17;

    // 0x1415f07d5: mov r10, r9
    r10 = v3724;

    // 0x1415f07d8: shr r10, 0x20
    r10 = t18;

    // 0x1415f07dc: shr r10, cl
    r10 = t19;

    // 0x1415f07df: xor rax, rdi
    rax = t20;

    // 0x1415f07e2: imul rax, rdx
    rax = t21;

    // 0x1415f07e6: xor r10, r9
    r10 = t22;

    // 0x1415f07e9: imul r10, r8
    r10 = t23;

    // 0x1415f07f7: mov r8, rsi
    r8 = v3518;

    // 0x1415f07fa: xor r8, rdi
    r8 = t24;

    // 0x1415f07fd: imul r8, rdi
    r8 = t25;

    // 0x1415f0801: mov rcx, r8
    rcx = v3786;

    // 0x1415f0804: shr rcx, 0x3c
    rcx = t26;

    // 0x1415f0808: mov rdx, r8
    rdx = v3786;

    // 0x1415f080b: shr rdx, 0x20
    rdx = t27;

    // 0x1415f080f: shr rdx, cl
    rdx = t28;

    // 0x1415f0812: xor rdx, r8
    rdx = t29;

    // 0x1415f0815: imul rdx, rdi
    rdx = t30;

    // 0x1415f0819: xor rdx, rax
    rdx = t31;

    // 0x1415f0826: mov r8, rsi
    r8 = v3518;

    // 0x1415f082d: xor r8, rdi
    r8 = t32;

    // 0x1415f0830: imul r8, rdi
    r8 = t33;

    // 0x1415f0834: mov rcx, r8
    rcx = v3855;

    // 0x1415f0837: shr rcx, 0x3c
    rcx = t34;

    // 0x1415f083b: mov r9, r8
    r9 = v3855;

    // 0x1415f083e: shr r9, 0x20
    r9 = t35;

    // 0x1415f0842: shr r9, cl
    r9 = t36;

    // 0x1415f084f: xor rcx, rdx
    rcx = t37;

    // 0x1415f0852: xor r9, r8
    r9 = t38;

    // 0x1415f0855: imul r9, rdi
    r9 = t39;

    // 0x1415f0859: xor r9, rax
    r9 = t40;

    // 0x1415f0866: xor rdi, r9
    rdi = t41;

    // 0x1415f0869: xor r10, rax
    r10 = t42;

    // 0x1415f087d: add rbx, r10
    rbx = t43;

    // 0x1415f0883: or rdi, rcx
    rdi = t44;

    // 0x1415f0886: sete r8b
    r8 = t45;

    // 0x1415f0894: xor rsi, rdi
    rsi = t46;

    // 0x1415f0897: imul rsi, rdi
    rsi = t47;

    // 0x1415f089b: mov rcx, rsi
    rcx = v3973;

    // 0x1415f089e: shr rcx, 0x3c
    rcx = t48;

    // 0x1415f08a2: mov r10, rsi
    r10 = v3973;

    // 0x1415f08a5: shr r10, 0x20
    r10 = t49;

    // 0x1415f08a9: shr r10, cl
    r10 = t50;

    // 0x1415f08ac: xor r10, rsi
    r10 = t51;

    // 0x1415f08af: imul r10, rdi
    r10 = t52;

    // 0x1415f08b3: xor r10, rax
    r10 = t53;

    // 0x1415f08c5: sete cl
    rcx = t54;

    // 0x1415f08c8: mov r14, rcx
    r14 = v4037;

    // 0x1415f08d5: mov r10, r11
    r10 = v3520;

    // 0x1415f08d8: mov r9, r11
    r9 = v3520;

    // 0x1415f08db: xor r9, rax
    r9 = t55;

    // 0x1415f08de: imul r9, rax
    r9 = t56;

    // 0x1415f08e2: mov rcx, r9
    rcx = v4054;

    // 0x1415f08e5: shr rcx, 0x3c
    rcx = t57;

    // 0x1415f08e9: mov rdi, r9
    rdi = v4054;

    // 0x1415f08ec: shr rdi, 0x20
    rdi = t58;

    // 0x1415f08f0: shr rdi, cl
    rdi = t59;

    // 0x1415f08fd: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3215;

    // 0x1415f0905: and r14d, r8d
    r14 = t60;

    // 0x1415f090f: xor rdi, r9
    rdi = t61;

    // 0x1415f0912: imul rdi, rax
    rdi = t62;

    // 0x1415f0920: mov r8, r11
    r8 = v3520;

    // 0x1415f0923: xor r8, rax
    r8 = t63;

    // 0x1415f0926: imul r8, rax
    r8 = t64;

    // 0x1415f092a: mov rcx, r8
    rcx = v4139;

    // 0x1415f092d: shr rcx, 0x3c
    rcx = t65;

    // 0x1415f0931: mov rsi, r8
    rsi = v4139;

    // 0x1415f0934: shr rsi, 0x20
    rsi = t66;

    // 0x1415f0938: shr rsi, cl
    rsi = t67;

    // 0x1415f093b: xor rsi, r8
    rsi = t68;

    // 0x1415f093e: imul rsi, rax
    rsi = t69;

    // 0x1415f0942: xor rsi, rdi
    rsi = t70;

    // 0x1415f094f: mov r9, r11
    r9 = v3520;

    // 0x1415f0952: xor r9, r8
    r9 = t71;

    // 0x1415f0955: imul r9, r8
    r9 = t72;

    // 0x1415f0959: mov rcx, r9
    rcx = v4197;

    // 0x1415f095c: shr rcx, 0x3c
    rcx = t73;

    // 0x1415f0960: mov rax, r9
    rax = v4197;

    // 0x1415f0963: shr rax, 0x20
    rax = t74;

    // 0x1415f0967: shr rax, cl
    rax = t75;

    // 0x1415f0974: xor rcx, rsi
    rcx = t76;

    // 0x1415f0977: mov r11, rcx
    r11 = v4228;

    // 0x1415f0981: xor rax, r9
    rax = t77;

    // 0x1415f0984: imul rax, r8
    rax = t78;

    // 0x1415f0988: xor rax, rdi
    rax = t79;

    // 0x1415f0995: mov r8, r10
    r8 = v4043;

    // 0x1415f0998: mov r15, r10
    r15 = v4043;

    // 0x1415f09a2: xor r8, rsi
    r8 = t80;

    // 0x1415f09a5: imul r8, rsi
    r8 = t81;

    // 0x1415f09a9: mov rcx, r8
    rcx = v4290;

    // 0x1415f09ac: shr rcx, 0x3c
    rcx = t82;

    // 0x1415f09b0: mov r9, r8
    r9 = v4290;

    // 0x1415f09b3: shr r9, 0x20
    r9 = t83;

    // 0x1415f09b7: shr r9, cl
    r9 = t84;

    // 0x1415f09c4: xor rdx, rax
    rdx = t85;

    // 0x1415f09ce: xor r9, r8
    r9 = t86;

    // 0x1415f09d1: imul r9, rsi
    r9 = t87;

    // 0x1415f09d5: xor r9, rdi
    r9 = t88;

    // 0x1415f09e2: xor r13, r9
    r13 = t89;

    // 0x1415f09e5: imul rbx, r14
    rbx = t90;

    // 0x1415f09e9: mov r10, qword ptr [rbp - 0x28]
    r10 = v2794;

    // 0x1415f09f0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2841;

    // 0x1415f0a04: sub rax, rbx
    rax = t91;

    // 0x1415f0a07: imul rax, rcx
    rax = v4396;

    // 0x1415f0a0b: or rdx, r11
    rdx = t92;

    // 0x1415f0a0e: or rdx, r13
    rdx = t93;

    // 0x1415f0a16: sete cl
    rcx = t94;

    // 0x1415f0a19: and ecx, esi
    rcx = t95;

    // 0x1415f0a1b: mov r11, rcx
    r11 = v4427;

    // 0x1415f0a2c: mov r8, r15
    r8 = v4270;

    // 0x1415f0a2f: xor r8, rsi
    r8 = t96;

    // 0x1415f0a32: imul r8, rsi
    r8 = t97;

    // 0x1415f0a36: mov rcx, r8
    rcx = v4458;

    // 0x1415f0a39: shr rcx, 0x3c
    rcx = t98;

    // 0x1415f0a3d: mov r9, r8
    r9 = v4458;

    // 0x1415f0a40: shr r9, 0x20
    r9 = t99;

    // 0x1415f0a44: shr r9, cl
    r9 = t100;

    // 0x1415f0a47: xor r9, r8
    r9 = t101;

    // 0x1415f0a4a: imul r9, rsi
    r9 = t102;

    // 0x1415f0a4e: xor r9, rdi
    r9 = t103;

    // 0x1415f0a51: add rax, rbx
    rax = t104;

    // 0x1415f0a54: sub r9, rax
    r9 = t105;

    // 0x1415f0a61: add rdx, r9
    rdx = t106;

    // 0x1415f0a64: imul rdx, r11
    rdx = t107;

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
    r15 = t108;

    // 0x1415f0a9e: sub r15, rdx
    r15 = t109;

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
    rcx = t110;

    // 0x1415f0bc1: sub rcx, rdx
    rcx = t111;

    // 0x1415f0bc4: sub rcx, r15
    rcx = v4931;

    // 0x1415f0bd1: add rsi, rcx
    rsi = t112;

    // 0x1415f0bd4: add rax, qword ptr [rbp - 0x60]
    rax = t113;

    // 0x1415f0bd8: add rax, rdx
    rax = t114;

    // 0x1415f0bdb: add rax, r15
    rax = v4965;

    // 0x1415f0be8: add rcx, rax
    rcx = t115;

    // 0x1415f0bf3: add rcx, rsi
    rcx = v4983;

    // 0x1415f0bfa: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2932;

    // 0x1415f0c01: mov rax, rbx
    rax = v5025;

    // 0x1415f0c04: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3492;

    // 0x1415f0c08: sub rax, rcx
    rax = t116;

    // 0x1415f0c0b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4427;

    // 0x1415f0c0f: or rdx, qword ptr [rbp - 0x48]
    rdx = t117;

    // 0x1415f0c13: imul rax, rdx
    rax = t118;

    // 0x1415f0c17: mov rdi, rdx
    rdi = v5041;

    // 0x1415f0c1e: mov r11, qword ptr [rbp - 0x58]
    r11 = v3548;

    // 0x1415f0c22: sub r11, rcx
    r11 = t119;

    // 0x1415f0c25: add rcx, rax
    rcx = t120;

    // 0x1415f0c28: sub r11, rax
    r11 = t121;

    // 0x1415f0c2f: mov rsi, r9
    rsi = v4896;

    // 0x1415f0c32: mov r12, r10
    r12 = v4753;

    // 0x1415f0c39: or rsi, r10
    rsi = v4753;

    // 0x1415f0c40: add r11, rcx
    r11 = v5075;

    // 0x1415f0c4d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2794;

    // 0x1415f0c54: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2792;

    // 0x1415f0c5b: mov rcx, r9
    rcx = v5147;

    // 0x1415f0c5e: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3505;

    // 0x1415f0c65: sub rcx, r10
    rcx = t122;

    // 0x1415f0c68: add rcx, rax
    rcx = t123;

    // 0x1415f0c75: add rax, rcx
    rax = t124;

    // 0x1415f0c92: imul rax, rdi
    rax = t125;

    // 0x1415f0c96: mov rdi, r8
    rdi = v5190;

    // 0x1415f0c99: sub rdi, r10
    rdi = t126;

    // 0x1415f0c9c: sub rdi, rax
    rdi = t127;

    // 0x1415f0ca3: add rdi, rax
    rdi = v5198;

    // 0x1415f0ca6: add rdi, r10
    rdi = t128;

    // 0x1415f0ca9: mov rax, qword ptr [rbp - 0xe0]
    rax = v3134;

    // 0x1415f0cb3: mov r15, r9
    r15 = v5147;

    // 0x1415f0cca: or r13, qword ptr [rbp - 0x88]
    r13 = t129;

    // 0x1415f0cda: or r13, qword ptr [rbp - 0x90]
    r13 = t130;

    // 0x1415f0ce1: setne cl
    rcx = t131;

    // 0x1415f0ce4: or cl, dl
    rcx = t131;

    // 0x1415f0ce6: and cl, al
    rcx = t132;

    // 0x1415f0ce8: movzx eax, cl
    rax = t133;

    // 0x1415f0cef: or rax, rsi
    rax = v5315;

    // 0x1415f0cf2: imul r9, rax
    r9 = t134;

    // 0x1415f0cf6: mov rdx, rax
    rdx = v5328;

    // 0x1415f0cfd: add r9, qword ptr [rbp - 0x50]
    r9 = t135;

    // 0x1415f0d01: mov rax, qword ptr [rbp - 0x38]
    rax = v2895;

    // 0x1415f0d05: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3518;

    // 0x1415f0d09: add rax, rcx
    rax = t136;

    // 0x1415f0d0c: sub rax, r15
    rax = t137;

    // 0x1415f0d0f: imul rax, rdx
    rax = t138;

    // 0x1415f0d13: add rax, rbx
    rax = t139;

    // 0x1415f0d1a: mov rax, rcx
    rax = v5362;

    // 0x1415f0d1d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3535;

    // 0x1415f0d24: sub rax, rcx
    rax = t140;

    // 0x1415f0d2b: add rax, rcx
    rax = v5405;

    // 0x1415f0d3c: mov r13, qword ptr [rbp - 0x98]
    r13 = v3594;

    // 0x1415f0d43: imul rax, r13
    rax = t141;

    // 0x1415f0d47: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3112;

    // 0x1415f0d4b: sub r13, rcx
    r13 = v5440;

    // 0x1415f0d52: sub rax, rcx
    rax = v5442;

    // 0x1415f0d55: add rcx, r13
    rcx = v5456;

    // 0x1415f0d58: sub rax, r13
    rax = v5460;

    // 0x1415f0d60: add rax, rcx
    rax = v5468;

    // 0x1415f0d6d: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4043;

    // 0x1415f0d74: mov rbx, r10
    rbx = v5498;

    // 0x1415f0d77: and rbx, rdx
    rbx = t142;

    // 0x1415f0d7a: add rbx, rbx
    rbx = t143;

    // 0x1415f0d7d: add rdx, r10
    rdx = t144;

    // 0x1415f0d80: mov rsi, rdx
    rsi = v5517;

    // 0x1415f0d83: sub rdx, rbx
    rdx = t145;

    // 0x1415f0d90: and rsi, rbx
    rsi = t146;

    // 0x1415f0d93: and rdx, rbx
    rdx = t147;

    // 0x1415f0d96: mov rbx, r10
    rbx = v5498;

    // 0x1415f0d99: shr rbx, 0x27
    rbx = t148;

    // 0x1415f0d9d: shr r10, 0x26
    r10 = t149;

    // 0x1415f0da1: and r10d, 0x12fc376
    r10 = t150;

    // 0x1415f0dad: seta cl
    rcx = t151;

    // 0x1415f0db0: mov r13, qword ptr [rbp - 0x110]
    r13 = v3073;

    // 0x1415f0db7: mov r15, qword ptr [rbp - 0x100]
    r15 = v3234;

    // 0x1415f0dbe: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3654;

    // 0x1415f0dc9: or ecx, r10d
    rcx = t152;

    // 0x1415f0dd9: mov r10, qword ptr [rbp - 0x80]
    r10 = v5006;

    // 0x1415f0ddd: mov r12, qword ptr [rbp - 0x18]
    r12 = v2673;

    // 0x1415f0df4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5384;

    // 0x1415f0dfd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5419;

    // 0x1415f0e11: adc ebx, 0
    rbx = t153;

    // 0x1415f0e14: sub ebx, ecx
    rbx = t154;

    // 0x1415f0e16: add ebx, 0x197e1bb
    rbx = t155;

    // 0x1415f0e1c: shl rbx, 0x27
    rbx = t156;

    // 0x1415f0e20: or rbx, rdx
    rbx = t157;

    // 0x1415f0e23: mov rax, qword ptr [rbp - 0x58]
    rax = v3548;

    // 0x1415f0e27: sub rax, rbx
    rax = t158;

    // 0x1415f0e2a: imul rax, qword ptr [rbp - 0x20]
    rax = t159;

    // 0x1415f0e2f: add rax, rbx
    rax = t160;

    // 0x1415f0e48: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3324;

    // 0x1415f0e4f: sub rax, rdx
    rax = t161;

    // 0x1415f0e5c: add rcx, rax
    rcx = t162;

    // 0x1415f0e5f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5117;

    // 0x1415f0e67: add rcx, rdx
    rcx = v5795;

    // 0x1415f0e72: mov rax, qword ptr [rbp - 0xf0]
    rax = v3563;

    // 0x1415f0e79: sub rbx, rax
    rbx = t163;

    // 0x1415f0e7c: imul rbx, qword ptr [rbp - 0x78]
    rbx = t164;

    // 0x1415f0e81: sub r8, rax
    r8 = t165;

    // 0x1415f0e84: add rax, rbx
    rax = t166;

    // 0x1415f0e87: sub r8, rbx
    r8 = t167;

    // 0x1415f0e8e: add r8, rax
    r8 = v5862;

    // 0x1415f0ea3: add rax, qword ptr [rbp - 0xc8]
    rax = t168;

    // 0x1415f0eaa: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4099;

    // 0x1415f0eb1: imul rax, rsi
    rax = t169;

    // 0x1415f0eb5: sub r14, rax
    r14 = t170;

    // 0x1415f0ec2: add rcx, r14
    rcx = t171;

    // 0x1415f0ec5: add rax, qword ptr [rbp - 0x60]
    rax = t172;

    // 0x1415f0ed3: add rdx, rax
    rdx = t173;

    // 0x1415f0ed6: mov r9, qword ptr [rbp - 8]
    r9 = v4896;

    // 0x1415f0ede: add rdx, rcx
    rdx = v5945;

    // 0x1415f0ef3: imul rax, rsi
    rax = t174;

    // 0x1415f0f01: imul rdx, rsi
    rdx = t175;

    // 0x1415f0f0f: add rcx, rdx
    rcx = t176;

    // 0x1415f0f12: imul rcx, qword ptr [rbp - 0x48]
    rcx = v5992;

    // 0x1415f0f17: sub rdx, rcx
    rdx = t177;

    // 0x1415f0f24: add rsi, rdx
    rsi = t178;

    // 0x1415f0f27: imul rsi, qword ptr [rbp - 0x10]
    rsi = t179;

    // 0x1415f0f2c: sub rdx, rsi
    rdx = t180;

    // 0x1415f0f39: add rdi, rdx
    rdi = t181;

    // 0x1415f0f41: sub rdx, rdi
    rdx = v6026;

    // 0x1415f0f4e: add r8, rdx
    r8 = t182;

    // 0x1415f0f55: add rax, qword ptr [rbp - 0x108]
    rax = t183;

    // 0x1415f0f5c: add rax, rcx
    rax = t184;

    // 0x1415f0f5f: add rax, rsi
    rax = t185;

    // 0x1415f0f62: add rax, rdi
    rax = v6086;

    // 0x1415f0f65: add rax, r8
    rax = v6094;

    // 0x1415f0f72: add rcx, rax
    rcx = t186;

    // 0x1415f0f75: add rcx, r10
    rcx = t187;

    // 0x1415f0f7f: pop rbp
    rbp = v2057;

    // 0x140401cb1: mov rsp, r12
    rsp = v5629;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5128;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5232;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5352;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5675;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5688;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5488;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5767;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5821;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5882;

    // 0x14038d2f8: pop rax
    rax = v6186;

    // 0x14038d313: pop rax
    rax = v6454;

    // 0x14038d3d5: pop rbx
    rbx = v6204;

    // 0x14038d3d6: pop rax
    rax = v6501;

    // 0x14021fee5: mov rax, qword ptr [r12 + 0xb8]
    rax = v6563;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v6879;

    // 0x14038efcd: mov rsp, r12
    rsp = v6846;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t188;
    zmm0 = t189;
    zmm0 = t190;
    zmm0 = t191;
    zmm0 = t192;
    zmm0 = t193;
    zmm0 = t194;
    zmm0 = t195;
    zmm0 = t196;
    zmm0 = t197;

    // 0x14038f004: mov r12, rsp
    r12 = v6919;

    // 0x140ed4edd: mov rcx, qword ptr [r12]
    rcx = v6154;

    // 0x140ed4ee1: mov rdx, qword ptr [r12 + 0x48]
    rdx = v6166;

    // 0x140ed4ee6: mov rsi, qword ptr [r12 + 0x80]
    rsi = v6174;

    // 0x140ed4efe: mov r8, qword ptr [r12 + 0x118]
    r8 = v6196;

    // 0x140ed4f06: mov r9, qword ptr [r12 + 0x148]
    r9 = v6576;

    // 0x140ed4f0e: mov r10, qword ptr [r12 + 0x150]
    r10 = v6206;

    // 0x14042d442: mov rbp, qword ptr [r12 + 0x190]
    rbp = v8051;

    // 0x140080a06: mov rbp, rsp
    rbp = v8090;

    // 0x140080a0a: mov r8, qword ptr [r12 + 0xa0]
    r8 = v8021;

    // 0x140080a1a: mov rcx, qword ptr [r12 + 0x168]
    rcx = v6210;

    // 0x140080a22: mov rdx, qword ptr [r12 + 0x190]
    rdx = v8075;

    // 0x140080a3f: xor rsi, rcx
    rsi = t198;

    // 0x140080a59: cmove r11, r8
    r11 = v8124;

    // 0x140080a5d: cmovne r10, qword ptr [r12]
    r10 = v8153;

    // 0x140080a62: mov r8, qword ptr [r12 + 0x28]
    r8 = v6160;

    // 0x140080a67: mov rbx, qword ptr [r12 + 0x80]
    rbx = v6174;

    // 0x140080a6f: cmove rbx, r8
    rbx = v8173;

    // 0x140080a73: cmovne rdx, qword ptr [r12 + 0xe8]
    rdx = v8122;

    // 0x140080a7c: mov r14, qword ptr [r12 + 0x148]
    r14 = v6576;

    // 0x140080a84: cmove r14, rcx
    r14 = v8120;

    // 0x140080a91: cmovne r9, r8
    r9 = v8196;

    // 0x140080ac2: cmovne rsi, rcx
    rsi = v8136;

    // 0x140080ace: cmovne rax, rdi
    rax = v8145;

    // 0x140080ad6: pop rbp
    rbp = v8073;

    // 0x1403fe230: mov rsp, r12
    rsp = v7894;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v8171;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v8198;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v6164;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v6166;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v8177;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v6184;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v8179;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v6188;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v6190;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v7984;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v8183;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v8266;

    // 0x14038d2f8: pop rax
    rax = v8339;

    // 0x14038d313: pop rax
    rax = v8607;

    // 0x14038d3d5: pop rbx
    rbx = v8357;

    // 0x14038d3d6: pop rax
    rax = v8654;

    // 0x14189ddb2: mov rax, qword ptr [r12 + 0xb8]
    rax = v8716;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9032;

    // 0x14038efcd: mov rsp, r12
    rsp = v8999;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t199;
    zmm0 = t200;
    zmm0 = t201;
    zmm0 = t202;
    zmm0 = t203;
    zmm0 = t204;

    // 0x14038f004: mov r12, rsp
    r12 = v9072;

    // 0x141d0f858: mov r8, qword ptr [r12 + 0x40]
    r8 = v8317;

    // 0x141d0f85d: mov r9, qword ptr [r12 + 0x48]
    r9 = v8319;

    // 0x141d0f862: mov r10, qword ptr [r12 + 0x80]
    r10 = v8327;

    // 0x141d0f87a: mov r11, qword ptr [r12 + 0xf0]
    r11 = v8341;

    // 0x141d0f882: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v8343;

    // 0x141d0f892: mov r15, qword ptr [r12 + 0x148]
    r15 = v8729;

    // 0x141d0f8a2: mov rdx, qword ptr [r12 + 0x168]
    rdx = v8363;

    // 0x141d0f8fe: xor rsi, rdx
    rsi = t205;

    // 0x141d0f943: xor rsi, rdx
    rsi = t206;

    // 0x141d0f964: xor rcx, rdx
    rcx = t207;

    // 0x14130e962: mov rax, qword ptr [r12 + 0xa0]
    rax = v10269;

    // 0x14130e97a: mov rsi, qword ptr [r12 + 0x148]
    rsi = v10345;

    // 0x14045d391: mov rsp, r12
    rsp = v10043;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v10379;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v10225;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v10240;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v8337;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = 0x2000000;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v10306;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v10324;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v10345;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10377;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v10495;

    // 0x1401b0888: mov rdi, rcx
    rdi = v10439;

    // 0x1401b0895: mov rdx, rcx
    rdx = v10439;

    // 0x1401b0898: imul rdx, rax
    rdx = t208;

    // 0x1401b089c: mov rbx, rdx
    rbx = v10569;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t209;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v10569;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t210;

    // 0x1401b08aa: shr rbx, cl
    rbx = t211;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t212;

    // 0x1401b08b0: imul rbx, rax
    rbx = t213;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t214;

    // 0x1401b08c1: imul rax, rbx
    rax = t215;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t216;

    // 0x1401b08d2: xor rcx, rax
    rcx = t217;

    // 0x1401b08df: imul rax, rbx
    rax = t218;

    // 0x1401b08ed: xor r8, rax
    r8 = t219;

    // 0x1401b08fa: imul rax, rbx
    rax = t220;

    // 0x1401b0905: sub r9, rax
    r9 = t221;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fedf8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t222;
    *(uint8_t*)0x7fff001fee4e = t223;
    *(uint8_t*)0x7fff001fee4d = t224;
    *(uint8_t*)0x7fff001fee4c = t225;
    *(uint8_t*)0x7fff001fee4b = t226;
    *(uint8_t*)0x7fff001fee4a = t227;
    *(uint8_t*)0x7fff001fee49 = t228;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t229;
    *(uint8_t*)0x7fff001fee76 = t230;
    *(uint8_t*)0x7fff001fee75 = t231;
    *(uint8_t*)0x7fff001fee74 = t232;
    *(uint8_t*)0x7fff001fee73 = t233;
    *(uint8_t*)0x7fff001fee72 = t234;
    *(uint8_t*)0x7fff001fee71 = t235;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t236;
    *(uint8_t*)0x7fff001fee96 = t237;
    *(uint8_t*)0x7fff001fee95 = t238;
    *(uint8_t*)0x7fff001fee94 = t239;
    *(uint8_t*)0x7fff001fee93 = t240;
    *(uint8_t*)0x7fff001fee92 = t241;
    *(uint8_t*)0x7fff001fee91 = t242;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t243;
    *(uint8_t*)0x7fff001feece = t244;
    *(uint8_t*)0x7fff001feecd = t245;
    *(uint8_t*)0x7fff001feecc = t246;
    *(uint8_t*)0x7fff001feecb = t247;
    *(uint8_t*)0x7fff001feeca = t248;
    *(uint8_t*)0x7fff001feec9 = t249;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t250;
    *(uint8_t*)0x7fff001fee26 = t251;
    *(uint8_t*)0x7fff001fee25 = t252;
    *(uint8_t*)0x7fff001fee24 = t253;
    *(uint8_t*)0x7fff001fee23 = t254;
    *(uint8_t*)0x7fff001fee22 = t255;
    *(uint8_t*)0x7fff001fee21 = t256;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t257;
    *(uint8_t*)0x7fff001fef2e = t258;
    *(uint8_t*)0x7fff001fef2d = t259;
    *(uint8_t*)0x7fff001fef2c = t260;
    *(uint8_t*)0x7fff001fef2b = t261;
    *(uint8_t*)0x7fff001fef2a = t262;
    *(uint8_t*)0x7fff001fef29 = t263;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t264;
    *(uint8_t*)0x7fff001fef3e = t265;
    *(uint8_t*)0x7fff001fef3d = t266;
    *(uint8_t*)0x7fff001fef3c = t267;
    *(uint8_t*)0x7fff001fef3b = t268;
    *(uint8_t*)0x7fff001fef3a = t269;
    *(uint8_t*)0x7fff001fef39 = t270;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t271;
    *(uint8_t*)0x7fff001fef46 = t272;
    *(uint8_t*)0x7fff001fef45 = t273;
    *(uint8_t*)0x7fff001fef44 = t274;
    *(uint8_t*)0x7fff001fef43 = t275;
    *(uint8_t*)0x7fff001fef42 = t276;
    *(uint8_t*)0x7fff001fef41 = t277;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t278;
    *(uint8_t*)0x7fff001fef66 = t279;
    *(uint8_t*)0x7fff001fef65 = t280;
    *(uint8_t*)0x7fff001fef64 = t281;
    *(uint8_t*)0x7fff001fef63 = t282;
    *(uint8_t*)0x7fff001fef62 = t283;
    *(uint8_t*)0x7fff001fef61 = t284;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t285;
    *(uint8_t*)0x7fff001fef96 = t286;
    *(uint8_t*)0x7fff001fef95 = t287;
    *(uint8_t*)0x7fff001fef94 = t288;
    *(uint8_t*)0x7fff001fef93 = t289;
    *(uint8_t*)0x7fff001fef92 = t290;
    *(uint8_t*)0x7fff001fef91 = t291;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t292;
    *(uint8_t*)0x7fff001fef9e = t293;
    *(uint8_t*)0x7fff001fef9d = t294;
    *(uint8_t*)0x7fff001fef9c = t295;
    *(uint8_t*)0x7fff001fef9b = t296;
    *(uint8_t*)0x7fff001fef9a = t297;
    *(uint8_t*)0x7fff001fef99 = t298;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t299;
    *(uint8_t*)0x7fff001fefb6 = t300;
    *(uint8_t*)0x7fff001fefb5 = t301;
    *(uint8_t*)0x7fff001fefb4 = t302;
    *(uint8_t*)0x7fff001fefb3 = t303;
    *(uint8_t*)0x7fff001fefb2 = t304;
    *(uint8_t*)0x7fff001fefb1 = t305;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403f8fb4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141512f4e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141512f5f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1415f04ad: push rbp
    *(uint8_t*)0x7fff001fee37 = t278;
    *(uint8_t*)0x7fff001fee36 = t279;
    *(uint8_t*)0x7fff001fee35 = t280;
    *(uint8_t*)0x7fff001fee34 = t281;
    *(uint8_t*)0x7fff001fee33 = t282;
    *(uint8_t*)0x7fff001fee32 = t283;
    *(uint8_t*)0x7fff001fee31 = t284;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415f04e2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc149be1ae808c010;

    // 0x1415f04f5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb263bd3c734dd5c;

    // 0x1415f04ff: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2841;

    // 0x1415f050d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb263bd3c734dd5b;

    // 0x1415f0536: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2895;

    // 0x1415f054d: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v2932;

    // 0x1415f0585: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1415f05c3: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v3073;

    // 0x1415f05e5: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3112;

    // 0x1415f05ff: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v3134;

    // 0x1415f061b: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x1415f0622: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v3187;

    // 0x1415f0639: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3215;

    // 0x1415f0641: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v2822;

    // 0x1415f0645: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v3234;

    // 0x1415f0698: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t306;
    *(uint8_t*)0x7fff001fed3e = t307;
    *(uint8_t*)0x7fff001fed3d = t308;
    *(uint8_t*)0x7fff001fed3c = t309;
    *(uint8_t*)0x7fff001fed3b = t310;
    *(uint8_t*)0x7fff001fed3a = t311;
    *(uint8_t*)0x7fff001fed39 = t312;
    *(uint64_t*)0x7fff001fed38 = v3324;

    // 0x1415f06d8: cmp rdx, r10
    *(bytes<0>*)<sym> = v3425;

    // 0x1415f06db: adc r13d, r11d
    *(bytes<0>*)<sym> = t313;

    // 0x1415f06e1: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415f06eb: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3479;

    // 0x1415f06f4: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t314;
    *(uint8_t*)0x7fff001fee1e = t315;
    *(uint8_t*)0x7fff001fee1d = t316;
    *(uint8_t*)0x7fff001fee1c = t317;
    *(uint8_t*)0x7fff001fee1b = t318;
    *(uint8_t*)0x7fff001fee1a = t319;
    *(uint8_t*)0x7fff001fee19 = t320;
    *(uint64_t*)0x7fff001fee18 = v3492;

    // 0x1415f06fd: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t321;
    *(uint8_t*)0x7fff001fed7e = t322;
    *(uint8_t*)0x7fff001fed7d = t323;
    *(uint8_t*)0x7fff001fed7c = t324;
    *(uint8_t*)0x7fff001fed7b = t325;
    *(uint8_t*)0x7fff001fed7a = t326;
    *(uint8_t*)0x7fff001fed79 = t327;
    *(uint64_t*)0x7fff001fed78 = v3505;

    // 0x1415f0719: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v3522;

    // 0x1415f0728: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t328;
    *(uint8_t*)0x7fff001fed76 = t329;
    *(uint8_t*)0x7fff001fed75 = t330;
    *(uint8_t*)0x7fff001fed74 = t331;
    *(uint8_t*)0x7fff001fed73 = t332;
    *(uint8_t*)0x7fff001fed72 = t333;
    *(uint8_t*)0x7fff001fed71 = t334;
    *(uint64_t*)0x7fff001fed70 = v3535;

    // 0x1415f0737: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t335;
    *(uint8_t*)0x7fff001fedde = t336;
    *(uint8_t*)0x7fff001feddd = t337;
    *(uint8_t*)0x7fff001feddc = t338;
    *(uint8_t*)0x7fff001feddb = t339;
    *(uint8_t*)0x7fff001fedda = t340;
    *(uint8_t*)0x7fff001fedd9 = t341;
    *(uint64_t*)0x7fff001fedd8 = v3548;

    // 0x1415f074b: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t342;
    *(uint8_t*)0x7fff001fed46 = t343;
    *(uint8_t*)0x7fff001fed45 = t344;
    *(uint8_t*)0x7fff001fed44 = t345;
    *(uint8_t*)0x7fff001fed43 = t346;
    *(uint8_t*)0x7fff001fed42 = t347;
    *(uint8_t*)0x7fff001fed41 = t348;
    *(uint64_t*)0x7fff001fed40 = v3563;

    // 0x1415f0752: mov qword ptr [rcx + rbx], rdx
    *(uint8_t*)0x7fff001ff067 = t349;
    *(uint8_t*)0x7fff001ff066 = t350;
    *(uint8_t*)0x7fff001ff065 = t351;
    *(uint8_t*)0x7fff001ff064 = t352;
    *(uint8_t*)0x7fff001ff063 = t353;
    *(uint8_t*)0x7fff001ff062 = t354;
    *(uint8_t*)0x7fff001ff061 = t355;
    *(uint64_t*)0x7fff001ff060 = v3561;

    // 0x1415f075d: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t356;
    *(uint8_t*)0x7fff001fed9e = t357;
    *(uint8_t*)0x7fff001fed9d = t358;
    *(uint8_t*)0x7fff001fed9c = t359;
    *(uint8_t*)0x7fff001fed9b = t360;
    *(uint8_t*)0x7fff001fed9a = t361;
    *(uint8_t*)0x7fff001fed99 = t362;
    *(uint64_t*)0x7fff001fed98 = v3594;

    // 0x1415f078e: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3654;

    // 0x1415f0829: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t363;
    *(uint8_t*)0x7fff001fee06 = t364;
    *(uint8_t*)0x7fff001fee05 = t365;
    *(uint8_t*)0x7fff001fee04 = t366;
    *(uint8_t*)0x7fff001fee03 = t367;
    *(uint8_t*)0x7fff001fee02 = t368;
    *(uint8_t*)0x7fff001fee01 = t369;
    *(uint64_t*)0x7fff001fee00 = v3518;

    // 0x1415f086c: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t370;
    *(uint8_t*)0x7fff001fed6e = t371;
    *(uint8_t*)0x7fff001fed6d = t372;
    *(uint8_t*)0x7fff001fed6c = t373;
    *(uint8_t*)0x7fff001fed6b = t374;
    *(uint8_t*)0x7fff001fed6a = t375;
    *(uint8_t*)0x7fff001fed69 = t376;
    *(uint64_t*)0x7fff001fed68 = v3920;

    // 0x1415f08c2: cmp r10, rax
    *(bytes<0>*)<sym> = t377;

    // 0x1415f0901: mov qword ptr [rcx + r15], rsi
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x7f;
    *(uint8_t*)0x7fff001ff06c = 0xff;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x1f;
    *(uint8_t*)0x7fff001ff069 = 0xf1;
    *(uint64_t*)0x7fff001ff068 = v4085;

    // 0x1415f0905: and r14d, r8d
    *(bytes<0>*)<sym> = t378;

    // 0x1415f0908: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t379;
    *(uint8_t*)0x7fff001fed8e = t380;
    *(uint8_t*)0x7fff001fed8d = t381;
    *(uint8_t*)0x7fff001fed8c = t382;
    *(uint8_t*)0x7fff001fed8b = t383;
    *(uint8_t*)0x7fff001fed8a = t384;
    *(uint8_t*)0x7fff001fed89 = t385;
    *(uint64_t*)0x7fff001fed88 = v4099;

    // 0x1415f097a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t386;
    *(uint8_t*)0x7fff001feda6 = t387;
    *(uint8_t*)0x7fff001feda5 = t388;
    *(uint8_t*)0x7fff001feda4 = t389;
    *(uint8_t*)0x7fff001feda3 = t390;
    *(uint8_t*)0x7fff001feda2 = t391;
    *(uint8_t*)0x7fff001feda1 = t392;
    *(uint64_t*)0x7fff001feda0 = v4228;

    // 0x1415f099b: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t393;
    *(uint8_t*)0x7fff001fed96 = t394;
    *(uint8_t*)0x7fff001fed95 = t395;
    *(uint8_t*)0x7fff001fed94 = t396;
    *(uint8_t*)0x7fff001fed93 = t397;
    *(uint8_t*)0x7fff001fed92 = t398;
    *(uint8_t*)0x7fff001fed91 = t399;
    *(uint64_t*)0x7fff001fed90 = v4043;

    // 0x1415f09c7: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t400;
    *(uint8_t*)0x7fff001fedae = t401;
    *(uint8_t*)0x7fff001fedad = t402;
    *(uint8_t*)0x7fff001fedac = t403;
    *(uint8_t*)0x7fff001fedab = t404;
    *(uint8_t*)0x7fff001fedaa = t405;
    *(uint8_t*)0x7fff001feda9 = t406;
    *(uint64_t*)0x7fff001feda8 = v4321;

    // 0x1415f09f6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4376;

    // 0x1415f0a19: and ecx, esi
    *(bytes<0>*)<sym> = t407;

    // 0x1415f0a1e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t408;
    *(uint8_t*)0x7fff001fee26 = t409;
    *(uint8_t*)0x7fff001fee25 = t410;
    *(uint8_t*)0x7fff001fee24 = t411;
    *(uint8_t*)0x7fff001fee23 = t412;
    *(uint8_t*)0x7fff001fee22 = t413;
    *(uint8_t*)0x7fff001fee21 = t414;
    *(uint64_t*)0x7fff001fee20 = v4427;

    // 0x1415f0b7b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x29d6b27430994a58;

    // 0x1415f0bef: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v4896;

    // 0x1415f0bf6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t415;
    *(uint8_t*)0x7fff001fedb6 = t416;
    *(uint8_t*)0x7fff001fedb5 = t417;
    *(uint8_t*)0x7fff001fedb4 = t418;
    *(uint8_t*)0x7fff001fedb3 = t419;
    *(uint8_t*)0x7fff001fedb2 = t420;
    *(uint8_t*)0x7fff001fedb1 = t421;
    *(uint64_t*)0x7fff001fedb0 = v5006;

    // 0x1415f0c1a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t422;
    *(uint8_t*)0x7fff001fedbe = t423;
    *(uint8_t*)0x7fff001fedbd = t424;
    *(uint8_t*)0x7fff001fedbc = t425;
    *(uint8_t*)0x7fff001fedbb = t426;
    *(uint8_t*)0x7fff001fedba = t427;
    *(uint8_t*)0x7fff001fedb9 = t428;
    *(uint64_t*)0x7fff001fedb8 = v5041;

    // 0x1415f0c2b: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v2673;

    // 0x1415f0c35: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v4753;

    // 0x1415f0ce8: movzx eax, cl
    *(bytes<0>*)<sym> = t429;
    *(bytes<0>*)<sym> = t430;

    // 0x1415f0ceb: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5117;

    // 0x1415f0cf9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t431;
    *(uint8_t*)0x7fff001fee16 = t432;
    *(uint8_t*)0x7fff001fee15 = t433;
    *(uint8_t*)0x7fff001fee14 = t434;
    *(uint8_t*)0x7fff001fee13 = t435;
    *(uint8_t*)0x7fff001fee12 = t436;
    *(uint8_t*)0x7fff001fee11 = t437;
    *(uint64_t*)0x7fff001fee10 = v5328;

    // 0x1415f0d16: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t438;
    *(uint8_t*)0x7fff001fedfe = t439;
    *(uint8_t*)0x7fff001fedfd = t440;
    *(uint8_t*)0x7fff001fedfc = t441;
    *(uint8_t*)0x7fff001fedfb = t442;
    *(uint8_t*)0x7fff001fedfa = t443;
    *(uint8_t*)0x7fff001fedf9 = t444;
    *(uint64_t*)0x7fff001fedf8 = v5384;

    // 0x1415f0d2e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t445;
    *(uint8_t*)0x7fff001fee06 = t446;
    *(uint8_t*)0x7fff001fee05 = t447;
    *(uint8_t*)0x7fff001fee04 = t448;
    *(uint8_t*)0x7fff001fee03 = t449;
    *(uint8_t*)0x7fff001fee02 = t450;
    *(uint8_t*)0x7fff001fee01 = t451;
    *(uint64_t*)0x7fff001fee00 = v5419;

    // 0x1415f0da1: and r10d, 0x12fc376
    *(bytes<0>*)<sym> = t452;

    // 0x1415f0daa: cmp rdx, rsi
    *(bytes<0>*)<sym> = t453;

    // 0x1415f0dc5: mov qword ptr [r15 + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x22;
    *(uint8_t*)0x7fff001ff009 = 0x94;
    *(uint64_t*)0x7fff001ff008 = v5596;

    // 0x1415f0dc9: or ecx, r10d
    *(bytes<0>*)<sym> = t454;

    // 0x1415f0dd6: cmp rsi, r10
    *(bytes<0>*)<sym> = t455;

    // 0x1415f0de1: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t456;
    *(uint8_t*)0x7fff001fee46 = t457;
    *(uint8_t*)0x7fff001fee45 = t458;
    *(uint8_t*)0x7fff001fee44 = t459;
    *(uint8_t*)0x7fff001fee43 = t460;
    *(uint8_t*)0x7fff001fee42 = t461;
    *(uint8_t*)0x7fff001fee41 = t462;
    *(uint64_t*)0x7fff001fee40 = v5627;

    // 0x1415f0de5: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t463;
    *(uint8_t*)0x7fff001fee4e = t464;
    *(uint8_t*)0x7fff001fee4d = t465;
    *(uint8_t*)0x7fff001fee4c = t466;
    *(uint8_t*)0x7fff001fee4b = t467;
    *(uint8_t*)0x7fff001fee4a = t468;
    *(uint8_t*)0x7fff001fee49 = t469;
    *(uint64_t*)0x7fff001fee48 = v5128;

    // 0x1415f0dea: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t470;
    *(uint8_t*)0x7fff001fee76 = t471;
    *(uint8_t*)0x7fff001fee75 = t472;
    *(uint8_t*)0x7fff001fee74 = t473;
    *(uint8_t*)0x7fff001fee73 = t474;
    *(uint8_t*)0x7fff001fee72 = t475;
    *(uint8_t*)0x7fff001fee71 = t476;
    *(uint64_t*)0x7fff001fee70 = v5232;

    // 0x1415f0def: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t477;
    *(uint8_t*)0x7fff001fee8e = t478;
    *(uint8_t*)0x7fff001fee8d = t479;
    *(uint8_t*)0x7fff001fee8c = t480;
    *(uint8_t*)0x7fff001fee8b = t481;
    *(uint8_t*)0x7fff001fee8a = t482;
    *(uint8_t*)0x7fff001fee89 = t483;
    *(uint64_t*)0x7fff001fee88 = v5352;

    // 0x1415f0df8: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t484;
    *(uint8_t*)0x7fff001fee96 = t485;
    *(uint8_t*)0x7fff001fee95 = t486;
    *(uint8_t*)0x7fff001fee94 = t487;
    *(uint8_t*)0x7fff001fee93 = t488;
    *(uint8_t*)0x7fff001fee92 = t489;
    *(uint8_t*)0x7fff001fee91 = t490;
    *(uint64_t*)0x7fff001fee90 = v5675;

    // 0x1415f0e01: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t491;
    *(uint8_t*)0x7fff001fef2e = t492;
    *(uint8_t*)0x7fff001fef2d = t493;
    *(uint8_t*)0x7fff001fef2c = t494;
    *(uint8_t*)0x7fff001fef2b = t495;
    *(uint8_t*)0x7fff001fef2a = t496;
    *(uint8_t*)0x7fff001fef29 = t497;
    *(uint64_t*)0x7fff001fef28 = v5688;

    // 0x1415f0e09: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v5488;

    // 0x1415f0e11: adc ebx, 0
    *(bytes<0>*)<sym> = t498;

    // 0x1415f0e14: sub ebx, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x1415f0e16: add ebx, 0x197e1bb
    *(bytes<0>*)<sym> = t500;

    // 0x1415f0e32: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t501;
    *(uint8_t*)0x7fff001fef3e = t502;
    *(uint8_t*)0x7fff001fef3d = t503;
    *(uint8_t*)0x7fff001fef3c = t504;
    *(uint8_t*)0x7fff001fef3b = t505;
    *(uint8_t*)0x7fff001fef3a = t506;
    *(uint8_t*)0x7fff001fef39 = t507;
    *(uint64_t*)0x7fff001fef38 = v5767;

    // 0x1415f0e6a: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t508;
    *(uint8_t*)0x7fff001fef9e = t509;
    *(uint8_t*)0x7fff001fef9d = t510;
    *(uint8_t*)0x7fff001fef9c = t511;
    *(uint8_t*)0x7fff001fef9b = t512;
    *(uint8_t*)0x7fff001fef9a = t513;
    *(uint8_t*)0x7fff001fef99 = t514;
    *(uint64_t*)0x7fff001fef98 = v5821;

    // 0x1415f0e91: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t515;
    *(uint8_t*)0x7fff001fefb6 = t516;
    *(uint8_t*)0x7fff001fefb5 = t517;
    *(uint8_t*)0x7fff001fefb4 = t518;
    *(uint8_t*)0x7fff001fefb3 = t519;
    *(uint8_t*)0x7fff001fefb2 = t520;
    *(uint8_t*)0x7fff001fefb1 = t521;
    *(uint64_t*)0x7fff001fefb0 = v5882;

    // 0x1415f0ee1: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t522;
    *(uint8_t*)0x7fff001fefde = t523;
    *(uint8_t*)0x7fff001fefdd = t524;
    *(uint8_t*)0x7fff001fefdc = t525;
    *(uint8_t*)0x7fff001fefdb = t526;
    *(uint8_t*)0x7fff001fefda = t527;
    *(uint8_t*)0x7fff001fefd9 = t528;
    *(uint64_t*)0x7fff001fefd8 = v5959;

    // 0x140401cc1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x1c;
    *(uint64_t*)0x7fff001feff8 = 0x140401cc5;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t529;
    *(uint8_t*)0x7fff001fee3e = t530;
    *(uint8_t*)0x7fff001fee3d = t531;
    *(uint8_t*)0x7fff001fee3c = t532;
    *(uint8_t*)0x7fff001fee3b = t533;
    *(uint8_t*)0x7fff001fee3a = t534;
    *(uint8_t*)0x7fff001fee39 = t535;
    *(uint64_t*)0x7fff001fee38 = v6154;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t536;
    *(uint8_t*)0x7fff001fee66 = t537;
    *(uint8_t*)0x7fff001fee65 = t538;
    *(uint8_t*)0x7fff001fee64 = t539;
    *(uint8_t*)0x7fff001fee63 = t540;
    *(uint8_t*)0x7fff001fee62 = t541;
    *(uint8_t*)0x7fff001fee61 = t542;
    *(uint64_t*)0x7fff001fee60 = v6160;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fee7f = t543;
    *(uint8_t*)0x7fff001fee7e = t544;
    *(uint8_t*)0x7fff001fee7d = t545;
    *(uint8_t*)0x7fff001fee7c = t546;
    *(uint8_t*)0x7fff001fee7b = t547;
    *(uint8_t*)0x7fff001fee7a = t548;
    *(uint8_t*)0x7fff001fee79 = t549;
    *(uint64_t*)0x7fff001fee78 = v6164;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t550;
    *(uint8_t*)0x7fff001fee86 = t551;
    *(uint8_t*)0x7fff001fee85 = t552;
    *(uint8_t*)0x7fff001fee84 = t553;
    *(uint8_t*)0x7fff001fee83 = t554;
    *(uint8_t*)0x7fff001fee82 = t555;
    *(uint8_t*)0x7fff001fee81 = t556;
    *(uint64_t*)0x7fff001fee80 = v6166;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t557;
    *(uint8_t*)0x7fff001feebe = t558;
    *(uint8_t*)0x7fff001feebd = t559;
    *(uint8_t*)0x7fff001feebc = t560;
    *(uint8_t*)0x7fff001feebb = t561;
    *(uint8_t*)0x7fff001feeba = t562;
    *(uint8_t*)0x7fff001feeb9 = t563;
    *(uint64_t*)0x7fff001feeb8 = v6174;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v6186;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v6440;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v6454;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v6488;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v6501;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t564;
    *(uint8_t*)0x7fff001fee1e = t565;
    *(uint8_t*)0x7fff001fee1d = t566;
    *(uint8_t*)0x7fff001fee1c = t567;
    *(uint8_t*)0x7fff001fee1b = t568;
    *(uint8_t*)0x7fff001fee1a = t569;
    *(uint8_t*)0x7fff001fee19 = t570;
    *(uint64_t*)0x7fff001fee18 = v6204;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v6563;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t571;
    *(uint8_t*)0x7fff001fef1e = t572;
    *(uint8_t*)0x7fff001fef1d = t573;
    *(uint8_t*)0x7fff001fef1c = t574;
    *(uint8_t*)0x7fff001fef1b = t575;
    *(uint8_t*)0x7fff001fef1a = t576;
    *(uint8_t*)0x7fff001fef19 = t577;
    *(uint64_t*)0x7fff001fef18 = v6184;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v6579;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t578;
    *(uint8_t*)0x7fff001fef2e = t579;
    *(uint8_t*)0x7fff001fef2d = t580;
    *(uint8_t*)0x7fff001fef2c = t581;
    *(uint8_t*)0x7fff001fef2b = t582;
    *(uint8_t*)0x7fff001fef2a = t583;
    *(uint8_t*)0x7fff001fef29 = t584;
    *(uint64_t*)0x7fff001fef28 = v6188;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t585;
    *(uint8_t*)0x7fff001fef36 = t586;
    *(uint8_t*)0x7fff001fef35 = t587;
    *(uint8_t*)0x7fff001fef34 = t588;
    *(uint8_t*)0x7fff001fef33 = t589;
    *(uint8_t*)0x7fff001fef32 = t590;
    *(uint8_t*)0x7fff001fef31 = t591;
    *(uint64_t*)0x7fff001fef30 = v6190;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v6192;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t592;
    *(uint8_t*)0x7fff001fef56 = t593;
    *(uint8_t*)0x7fff001fef55 = t594;
    *(uint8_t*)0x7fff001fef54 = t595;
    *(uint8_t*)0x7fff001fef53 = t596;
    *(uint8_t*)0x7fff001fef52 = t597;
    *(uint8_t*)0x7fff001fef51 = t598;
    *(uint64_t*)0x7fff001fef50 = v6196;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v6198;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t599;
    *(uint8_t*)0x7fff001fef86 = t600;
    *(uint8_t*)0x7fff001fef85 = t601;
    *(uint8_t*)0x7fff001fef84 = t602;
    *(uint8_t*)0x7fff001fef83 = t603;
    *(uint8_t*)0x7fff001fef82 = t604;
    *(uint8_t*)0x7fff001fef81 = t605;
    *(uint64_t*)0x7fff001fef80 = v6576;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t606;
    *(uint8_t*)0x7fff001fef8e = t607;
    *(uint8_t*)0x7fff001fef8d = t608;
    *(uint8_t*)0x7fff001fef8c = t609;
    *(uint8_t*)0x7fff001fef8b = t610;
    *(uint8_t*)0x7fff001fef8a = t611;
    *(uint8_t*)0x7fff001fef89 = t612;
    *(uint64_t*)0x7fff001fef88 = v6206;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t613;
    *(uint8_t*)0x7fff001fefa6 = t614;
    *(uint8_t*)0x7fff001fefa5 = t615;
    *(uint8_t*)0x7fff001fefa4 = t616;
    *(uint8_t*)0x7fff001fefa3 = t617;
    *(uint8_t*)0x7fff001fefa2 = t618;
    *(uint8_t*)0x7fff001fefa1 = t619;
    *(uint64_t*)0x7fff001fefa0 = v6210;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x14021feed: mov qword ptr [r12 + 0x190], 0xffffffffffffff18
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff18;

    // 0x14021ff00: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v6879;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v6901;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t620;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v6267;
    *(uint8_t*)0x7fff001fed5e = v6268;
    *(uint8_t*)0x7fff001fed5d = v6269;
    *(uint8_t*)0x7fff001fed5c = v6270;
    *(uint8_t*)0x7fff001fed5b = v6271;
    *(uint8_t*)0x7fff001fed5a = v6272;
    *(uint8_t*)0x7fff001fed59 = v6273;
    *(uint8_t*)0x7fff001fed57 = v6248;
    *(uint8_t*)0x7fff001fed56 = v6249;
    *(uint8_t*)0x7fff001fed55 = v6250;
    *(uint8_t*)0x7fff001fed54 = v6251;
    *(uint8_t*)0x7fff001fed53 = v6252;
    *(uint8_t*)0x7fff001fed52 = v6253;
    *(uint8_t*)0x7fff001fed51 = v6254;
    *(uint128_t*)0x7fff001fed50 = v6934;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t621;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v6297;
    *(uint8_t*)0x7fff001fed7e = v6298;
    *(uint8_t*)0x7fff001fed7d = v6299;
    *(uint8_t*)0x7fff001fed7c = v6300;
    *(uint8_t*)0x7fff001fed7b = v6301;
    *(uint8_t*)0x7fff001fed7a = v6302;
    *(uint8_t*)0x7fff001fed79 = v6303;
    *(uint8_t*)0x7fff001fed77 = v6278;
    *(uint8_t*)0x7fff001fed76 = v6279;
    *(uint8_t*)0x7fff001fed75 = v6280;
    *(uint8_t*)0x7fff001fed74 = v6281;
    *(uint8_t*)0x7fff001fed73 = v6282;
    *(uint8_t*)0x7fff001fed72 = v6283;
    *(uint8_t*)0x7fff001fed71 = v6284;
    *(uint128_t*)0x7fff001fed70 = v7011;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t622;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v6338;
    *(uint8_t*)0x7fff001fed9e = v6339;
    *(uint8_t*)0x7fff001fed9d = v6340;
    *(uint8_t*)0x7fff001fed9c = v6341;
    *(uint8_t*)0x7fff001fed9b = v6342;
    *(uint8_t*)0x7fff001fed9a = v6343;
    *(uint8_t*)0x7fff001fed99 = v6344;
    *(uint8_t*)0x7fff001fed97 = v6327;
    *(uint8_t*)0x7fff001fed96 = v6328;
    *(uint8_t*)0x7fff001fed95 = v6329;
    *(uint8_t*)0x7fff001fed94 = v6330;
    *(uint8_t*)0x7fff001fed93 = v6331;
    *(uint8_t*)0x7fff001fed92 = v6332;
    *(uint8_t*)0x7fff001fed91 = v6333;
    *(uint128_t*)0x7fff001fed90 = v7088;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t623;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v6444;
    *(uint8_t*)0x7fff001fedde = v6445;
    *(uint8_t*)0x7fff001feddd = v6446;
    *(uint8_t*)0x7fff001feddc = v6447;
    *(uint8_t*)0x7fff001feddb = v6448;
    *(uint8_t*)0x7fff001fedda = v6449;
    *(uint8_t*)0x7fff001fedd9 = v6450;
    *(uint8_t*)0x7fff001fedd7 = v6406;
    *(uint8_t*)0x7fff001fedd6 = v6407;
    *(uint8_t*)0x7fff001fedd5 = v6408;
    *(uint8_t*)0x7fff001fedd4 = v6409;
    *(uint8_t*)0x7fff001fedd3 = v6410;
    *(uint8_t*)0x7fff001fedd2 = v6411;
    *(uint8_t*)0x7fff001fedd1 = v6412;
    *(uint128_t*)0x7fff001fedd0 = v7241;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t624;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v6634;
    *(uint8_t*)0x7fff001fee3e = v6635;
    *(uint8_t*)0x7fff001fee3d = v6636;
    *(uint8_t*)0x7fff001fee3c = v6637;
    *(uint8_t*)0x7fff001fee3b = v6638;
    *(uint8_t*)0x7fff001fee3a = v6639;
    *(uint8_t*)0x7fff001fee39 = v6640;
    *(uint8_t*)0x7fff001fee37 = v6623;
    *(uint8_t*)0x7fff001fee36 = v6624;
    *(uint8_t*)0x7fff001fee35 = v6625;
    *(uint8_t*)0x7fff001fee34 = v6626;
    *(uint8_t*)0x7fff001fee33 = v6627;
    *(uint8_t*)0x7fff001fee32 = v6628;
    *(uint8_t*)0x7fff001fee31 = v6629;
    *(uint128_t*)0x7fff001fee30 = v7470;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t625;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v6656;
    *(uint8_t*)0x7fff001fee4e = v6657;
    *(uint8_t*)0x7fff001fee4d = v6658;
    *(uint8_t*)0x7fff001fee4c = v6659;
    *(uint8_t*)0x7fff001fee4b = v6660;
    *(uint8_t*)0x7fff001fee4a = v6661;
    *(uint8_t*)0x7fff001fee49 = v6662;
    *(uint8_t*)0x7fff001fee47 = v6645;
    *(uint8_t*)0x7fff001fee46 = v6646;
    *(uint8_t*)0x7fff001fee45 = v6647;
    *(uint8_t*)0x7fff001fee44 = v6648;
    *(uint8_t*)0x7fff001fee43 = v6649;
    *(uint8_t*)0x7fff001fee42 = v6650;
    *(uint8_t*)0x7fff001fee41 = v6651;
    *(uint128_t*)0x7fff001fee40 = v7509;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t626;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v6697;
    *(uint8_t*)0x7fff001fee6e = v6698;
    *(uint8_t*)0x7fff001fee6d = v6699;
    *(uint8_t*)0x7fff001fee6c = v6700;
    *(uint8_t*)0x7fff001fee6b = v6701;
    *(uint8_t*)0x7fff001fee6a = v6702;
    *(uint8_t*)0x7fff001fee69 = v6703;
    *(uint8_t*)0x7fff001fee67 = v6678;
    *(uint8_t*)0x7fff001fee66 = v6679;
    *(uint8_t*)0x7fff001fee65 = v6680;
    *(uint8_t*)0x7fff001fee64 = v6681;
    *(uint8_t*)0x7fff001fee63 = v6682;
    *(uint8_t*)0x7fff001fee62 = v6683;
    *(uint8_t*)0x7fff001fee61 = v6684;
    *(uint128_t*)0x7fff001fee60 = v7586;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t627;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v6757;
    *(uint8_t*)0x7fff001fee9e = v6758;
    *(uint8_t*)0x7fff001fee9d = v6759;
    *(uint8_t*)0x7fff001fee9c = v6760;
    *(uint8_t*)0x7fff001fee9b = v6761;
    *(uint8_t*)0x7fff001fee9a = v6762;
    *(uint8_t*)0x7fff001fee99 = v6763;
    *(uint8_t*)0x7fff001fee97 = v6738;
    *(uint8_t*)0x7fff001fee96 = v6739;
    *(uint8_t*)0x7fff001fee95 = v6740;
    *(uint8_t*)0x7fff001fee94 = v6741;
    *(uint8_t*)0x7fff001fee93 = v6742;
    *(uint8_t*)0x7fff001fee92 = v6743;
    *(uint8_t*)0x7fff001fee91 = v6744;
    *(uint128_t*)0x7fff001fee90 = v7701;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t628;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v6787;
    *(uint8_t*)0x7fff001feeae = v6788;
    *(uint8_t*)0x7fff001feead = v6789;
    *(uint8_t*)0x7fff001feeac = v6790;
    *(uint8_t*)0x7fff001feeab = v6791;
    *(uint8_t*)0x7fff001feeaa = v6792;
    *(uint8_t*)0x7fff001feea9 = v6793;
    *(uint8_t*)0x7fff001feea7 = v6768;
    *(uint8_t*)0x7fff001feea6 = v6769;
    *(uint8_t*)0x7fff001feea5 = v6770;
    *(uint8_t*)0x7fff001feea4 = v6771;
    *(uint8_t*)0x7fff001feea3 = v6772;
    *(uint8_t*)0x7fff001feea2 = v6773;
    *(uint8_t*)0x7fff001feea1 = v6774;
    *(uint128_t*)0x7fff001feea0 = v7740;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t629;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v6798;
    *(uint8_t*)0x7fff001feebe = v6799;
    *(uint8_t*)0x7fff001feebd = v6800;
    *(uint8_t*)0x7fff001feebc = v6801;
    *(uint8_t*)0x7fff001feebb = v6802;
    *(uint8_t*)0x7fff001feeba = v6803;
    *(uint8_t*)0x7fff001feeb9 = v6804;
    *(uint8_t*)0x7fff001feeb7 = v6779;
    *(uint8_t*)0x7fff001feeb6 = v6780;
    *(uint8_t*)0x7fff001feeb5 = v6781;
    *(uint8_t*)0x7fff001feeb4 = v6782;
    *(uint8_t*)0x7fff001feeb3 = v6783;
    *(uint8_t*)0x7fff001feeb2 = v6784;
    *(uint8_t*)0x7fff001feeb1 = v6785;
    *(uint128_t*)0x7fff001feeb0 = v7779;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed4f16: mov qword ptr [rdi - 8], r8
    *(uint8_t*)0x7fff001feff7 = t630;
    *(uint8_t*)0x7fff001feff6 = t631;
    *(uint8_t*)0x7fff001feff5 = t632;
    *(uint8_t*)0x7fff001feff4 = t633;
    *(uint8_t*)0x7fff001feff3 = t634;
    *(uint8_t*)0x7fff001feff2 = t635;
    *(uint8_t*)0x7fff001feff1 = t636;
    *(uint64_t*)0x7fff001feff0 = v7923;

    // 0x140ed4f1a: mov qword ptr [rdi - 0x10], rdx
    *(uint8_t*)0x7fff001fefef = t637;
    *(uint8_t*)0x7fff001fefee = t638;
    *(uint8_t*)0x7fff001fefed = t639;
    *(uint8_t*)0x7fff001fefec = t640;
    *(uint8_t*)0x7fff001fefeb = t641;
    *(uint8_t*)0x7fff001fefea = t642;
    *(uint8_t*)0x7fff001fefe9 = t643;
    *(uint64_t*)0x7fff001fefe8 = v7915;

    // 0x140ed4f1e: mov qword ptr [rdi - 0x18], rsi
    *(uint8_t*)0x7fff001fefe7 = t644;
    *(uint8_t*)0x7fff001fefe6 = t645;
    *(uint8_t*)0x7fff001fefe5 = t646;
    *(uint8_t*)0x7fff001fefe4 = t647;
    *(uint8_t*)0x7fff001fefe3 = t648;
    *(uint8_t*)0x7fff001fefe2 = t649;
    *(uint8_t*)0x7fff001fefe1 = t650;
    *(uint64_t*)0x7fff001fefe0 = v7917;

    // 0x140ed4f22: mov qword ptr [rdi - 0x20], r10
    *(uint8_t*)0x7fff001fefdf = t651;
    *(uint8_t*)0x7fff001fefde = t652;
    *(uint8_t*)0x7fff001fefdd = t653;
    *(uint8_t*)0x7fff001fefdc = t654;
    *(uint8_t*)0x7fff001fefdb = t655;
    *(uint8_t*)0x7fff001fefda = t656;
    *(uint8_t*)0x7fff001fefd9 = t657;
    *(uint64_t*)0x7fff001fefd8 = v7927;

    // 0x140ed4f26: mov qword ptr [rdi - 0x28], r9
    *(uint8_t*)0x7fff001fefd7 = t658;
    *(uint8_t*)0x7fff001fefd6 = t659;
    *(uint8_t*)0x7fff001fefd5 = t660;
    *(uint8_t*)0x7fff001fefd4 = t661;
    *(uint8_t*)0x7fff001fefd3 = t662;
    *(uint8_t*)0x7fff001fefd2 = t663;
    *(uint8_t*)0x7fff001fefd1 = t664;
    *(uint64_t*)0x7fff001fefd0 = v7925;

    // 0x140ed4f2e: mov qword ptr [rdi - 0x68], rcx
    *(uint8_t*)0x7fff001fef97 = t665;
    *(uint8_t*)0x7fff001fef96 = t666;
    *(uint8_t*)0x7fff001fef95 = t667;
    *(uint8_t*)0x7fff001fef94 = t668;
    *(uint8_t*)0x7fff001fef93 = t669;
    *(uint8_t*)0x7fff001fef92 = t670;
    *(uint8_t*)0x7fff001fef91 = t671;
    *(uint64_t*)0x7fff001fef90 = v7913;

    // 0x140ed4f36: mov qword ptr [rdi - 0x70], 0xeacc227
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0xe;
    *(uint8_t*)0x7fff001fef8a = 0xac;
    *(uint8_t*)0x7fff001fef89 = 0xc2;
    *(uint64_t*)0x7fff001fef88 = 0xeacc227;

    // 0x140ed4f3e: mov qword ptr [rax + 0x373f55], rcx
    *(uint64_t*)0x140377d18 = v7997;

    // 0x140ed4f4c: mov qword ptr [r12 + 0xa0], rdi
    *(uint64_t*)0x7fff001fedf0 = v8021;

    // 0x140ed4f54: mov qword ptr [r12 + 0x118], rdx
    *(uint64_t*)0x7fff001fee68 = v7984;

    // 0x140ed4f63: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001feee0 = v8051;

    // 0x14042d44e: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001feee0 = v8075;

    // 0x140080a05: push rbp
    *(uint64_t*)0x7fff001fed40 = v8073;

    // 0x140080a09: push rax
    *(uint64_t*)0x7fff001fed38 = v8075;

    // 0x140080a52: test dl, 0xfe
    *(bytes<0>*)<sym> = 0x0;

    // 0x140080a88: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0xf7;
    *(uint64_t*)0x7fff001fef18 = v8132;

    // 0x140080a95: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fed50 = v8171;

    // 0x140080a99: mov qword ptr [r12 + 0x28], r9
    *(uint64_t*)0x7fff001fed78 = v8198;

    // 0x140080a9e: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001fedd7 = t672;
    *(uint8_t*)0x7fff001fedd6 = t673;
    *(uint8_t*)0x7fff001fedd5 = t674;
    *(uint8_t*)0x7fff001fedd4 = t675;
    *(uint8_t*)0x7fff001fedd3 = t676;
    *(uint8_t*)0x7fff001fedd2 = t677;
    *(uint8_t*)0x7fff001fedd1 = t678;
    *(uint64_t*)0x7fff001fedd0 = v8177;

    // 0x140080aa6: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee38 = v8179;

    // 0x140080aae: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fee9f = t679;
    *(uint8_t*)0x7fff001fee9e = t680;
    *(uint8_t*)0x7fff001fee9d = t681;
    *(uint8_t*)0x7fff001fee9c = t682;
    *(uint8_t*)0x7fff001fee9b = t683;
    *(uint8_t*)0x7fff001fee9a = t684;
    *(uint8_t*)0x7fff001fee99 = t685;
    *(uint64_t*)0x7fff001fee98 = v8183;

    // 0x140080ac6: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001feebf = t686;
    *(uint8_t*)0x7fff001feebe = t687;
    *(uint8_t*)0x7fff001feebd = t688;
    *(uint8_t*)0x7fff001feebc = t689;
    *(uint8_t*)0x7fff001feebb = t690;
    *(uint8_t*)0x7fff001feeba = t691;
    *(uint8_t*)0x7fff001feeb9 = t692;
    *(uint64_t*)0x7fff001feeb8 = v8266;

    // 0x1403fe240: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x3f;
    *(uint8_t*)0x7fff001fef09 = 0xe2;
    *(uint64_t*)0x7fff001fef08 = 0x1403fe244;

    // 0x14042044d: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed40 = 0x140420452;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed48 = v8307;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fed70 = v8313;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fed8f = t693;
    *(uint8_t*)0x7fff001fed8e = t694;
    *(uint8_t*)0x7fff001fed8d = t695;
    *(uint8_t*)0x7fff001fed8c = t696;
    *(uint8_t*)0x7fff001fed8b = t697;
    *(uint8_t*)0x7fff001fed8a = t698;
    *(uint8_t*)0x7fff001fed89 = t699;
    *(uint64_t*)0x7fff001fed88 = v8317;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fed97 = t700;
    *(uint8_t*)0x7fff001fed96 = t701;
    *(uint8_t*)0x7fff001fed95 = t702;
    *(uint8_t*)0x7fff001fed94 = t703;
    *(uint8_t*)0x7fff001fed93 = t704;
    *(uint8_t*)0x7fff001fed92 = t705;
    *(uint8_t*)0x7fff001fed91 = t706;
    *(uint64_t*)0x7fff001fed90 = v8319;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fed98 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fedb8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fedcf = t707;
    *(uint8_t*)0x7fff001fedce = t708;
    *(uint8_t*)0x7fff001fedcd = t709;
    *(uint8_t*)0x7fff001fedcc = t710;
    *(uint8_t*)0x7fff001fedcb = t711;
    *(uint8_t*)0x7fff001fedca = t712;
    *(uint8_t*)0x7fff001fedc9 = t713;
    *(uint64_t*)0x7fff001fedc8 = v8327;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed38 = v8339;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fedd0 = v8593;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed38 = v8607;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fede8 = v8641;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fed38 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed30 = v8654;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed2f = t714;
    *(uint8_t*)0x7fff001fed2e = t715;
    *(uint8_t*)0x7fff001fed2d = t716;
    *(uint8_t*)0x7fff001fed2c = t717;
    *(uint8_t*)0x7fff001fed2b = t718;
    *(uint8_t*)0x7fff001fed2a = t719;
    *(uint8_t*)0x7fff001fed29 = t720;
    *(uint64_t*)0x7fff001fed28 = v8357;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee00 = v8716;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee08 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fee2f = t721;
    *(uint8_t*)0x7fff001fee2e = t722;
    *(uint8_t*)0x7fff001fee2d = t723;
    *(uint8_t*)0x7fff001fee2c = t724;
    *(uint8_t*)0x7fff001fee2b = t725;
    *(uint8_t*)0x7fff001fee2a = t726;
    *(uint8_t*)0x7fff001fee29 = t727;
    *(uint64_t*)0x7fff001fee28 = v8337;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee30 = v8732;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee3f = t728;
    *(uint8_t*)0x7fff001fee3e = t729;
    *(uint8_t*)0x7fff001fee3d = t730;
    *(uint8_t*)0x7fff001fee3c = t731;
    *(uint8_t*)0x7fff001fee3b = t732;
    *(uint8_t*)0x7fff001fee3a = t733;
    *(uint8_t*)0x7fff001fee39 = t734;
    *(uint64_t*)0x7fff001fee38 = v8341;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee47 = t735;
    *(uint8_t*)0x7fff001fee46 = t736;
    *(uint8_t*)0x7fff001fee45 = t737;
    *(uint8_t*)0x7fff001fee44 = t738;
    *(uint8_t*)0x7fff001fee43 = t739;
    *(uint8_t*)0x7fff001fee42 = t740;
    *(uint8_t*)0x7fff001fee41 = t741;
    *(uint64_t*)0x7fff001fee40 = v8343;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee48 = v8345;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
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

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xef;
    *(uint64_t*)0x7fff001fee60 = v8349;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v8351;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fee97 = t742;
    *(uint8_t*)0x7fff001fee96 = t743;
    *(uint8_t*)0x7fff001fee95 = t744;
    *(uint8_t*)0x7fff001fee94 = t745;
    *(uint8_t*)0x7fff001fee93 = t746;
    *(uint8_t*)0x7fff001fee92 = t747;
    *(uint8_t*)0x7fff001fee91 = t748;
    *(uint64_t*)0x7fff001fee90 = v8729;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001fee98 = v8359;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001feeb7 = t749;
    *(uint8_t*)0x7fff001feeb6 = t750;
    *(uint8_t*)0x7fff001feeb5 = t751;
    *(uint8_t*)0x7fff001feeb4 = t752;
    *(uint8_t*)0x7fff001feeb3 = t753;
    *(uint8_t*)0x7fff001feeb2 = t754;
    *(uint8_t*)0x7fff001feeb1 = t755;
    *(uint64_t*)0x7fff001feeb0 = v8363;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14189ddcd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001feee0 = v9032;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9054;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0xb;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0xb0000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t756;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = v8491;
    *(uint8_t*)0x7fff001fecce = v8492;
    *(uint8_t*)0x7fff001feccd = v8493;
    *(uint8_t*)0x7fff001feccc = v8494;
    *(uint8_t*)0x7fff001feccb = v8495;
    *(uint8_t*)0x7fff001fecca = v8496;
    *(uint8_t*)0x7fff001fecc9 = v8497;
    *(uint8_t*)0x7fff001fecc7 = v8480;
    *(uint8_t*)0x7fff001fecc6 = v8481;
    *(uint8_t*)0x7fff001fecc5 = v8482;
    *(uint8_t*)0x7fff001fecc4 = v8483;
    *(uint8_t*)0x7fff001fecc3 = v8484;
    *(uint8_t*)0x7fff001fecc2 = v8485;
    *(uint8_t*)0x7fff001fecc1 = v8486;
    *(uint128_t*)0x7fff001fecc0 = v9239;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t757;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = v8597;
    *(uint8_t*)0x7fff001fed0e = v8598;
    *(uint8_t*)0x7fff001fed0d = v8599;
    *(uint8_t*)0x7fff001fed0c = v8600;
    *(uint8_t*)0x7fff001fed0b = v8601;
    *(uint8_t*)0x7fff001fed0a = v8602;
    *(uint8_t*)0x7fff001fed09 = v8603;
    *(uint8_t*)0x7fff001fed08 = v8604;
    *(uint8_t*)0x7fff001fed07 = v8559;
    *(uint8_t*)0x7fff001fed06 = v8560;
    *(uint8_t*)0x7fff001fed05 = v8561;
    *(uint8_t*)0x7fff001fed04 = v8562;
    *(uint8_t*)0x7fff001fed03 = v8563;
    *(uint8_t*)0x7fff001fed02 = v8564;
    *(uint8_t*)0x7fff001fed01 = v8565;
    *(uint128_t*)0x7fff001fed00 = v9392;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x7fff001fef08;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t758;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = v8787;
    *(uint8_t*)0x7fff001fed6e = v8788;
    *(uint8_t*)0x7fff001fed6d = v8789;
    *(uint8_t*)0x7fff001fed6c = v8790;
    *(uint8_t*)0x7fff001fed6b = v8791;
    *(uint8_t*)0x7fff001fed6a = v8792;
    *(uint8_t*)0x7fff001fed69 = v8793;
    *(uint8_t*)0x7fff001fed67 = v8776;
    *(uint8_t*)0x7fff001fed66 = v8777;
    *(uint8_t*)0x7fff001fed65 = v8778;
    *(uint8_t*)0x7fff001fed64 = v8779;
    *(uint8_t*)0x7fff001fed63 = v8780;
    *(uint8_t*)0x7fff001fed62 = v8781;
    *(uint8_t*)0x7fff001fed61 = v8782;
    *(uint128_t*)0x7fff001fed60 = v9621;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t759;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v8809;
    *(uint8_t*)0x7fff001fed7e = v8810;
    *(uint8_t*)0x7fff001fed7d = v8811;
    *(uint8_t*)0x7fff001fed7c = v8812;
    *(uint8_t*)0x7fff001fed7b = v8813;
    *(uint8_t*)0x7fff001fed7a = v8814;
    *(uint8_t*)0x7fff001fed79 = v8815;
    *(uint8_t*)0x7fff001fed77 = v8798;
    *(uint8_t*)0x7fff001fed76 = v8799;
    *(uint8_t*)0x7fff001fed75 = v8800;
    *(uint8_t*)0x7fff001fed74 = v8801;
    *(uint8_t*)0x7fff001fed73 = v8802;
    *(uint8_t*)0x7fff001fed72 = v8803;
    *(uint8_t*)0x7fff001fed71 = v8804;
    *(uint128_t*)0x7fff001fed70 = v9660;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x7fff001fef900000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t760;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v8910;
    *(uint8_t*)0x7fff001fedce = v8911;
    *(uint8_t*)0x7fff001fedcd = v8912;
    *(uint8_t*)0x7fff001fedcc = v8913;
    *(uint8_t*)0x7fff001fedcb = v8914;
    *(uint8_t*)0x7fff001fedca = v8915;
    *(uint8_t*)0x7fff001fedc9 = v8916;
    *(uint8_t*)0x7fff001fedc7 = v8891;
    *(uint8_t*)0x7fff001fedc6 = v8892;
    *(uint8_t*)0x7fff001fedc5 = v8893;
    *(uint8_t*)0x7fff001fedc4 = v8894;
    *(uint8_t*)0x7fff001fedc3 = v8895;
    *(uint8_t*)0x7fff001fedc2 = v8896;
    *(uint8_t*)0x7fff001fedc1 = v8897;
    *(uint128_t*)0x7fff001fedc0 = v9851;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t761;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v8951;
    *(uint8_t*)0x7fff001fedee = v8952;
    *(uint8_t*)0x7fff001feded = v8953;
    *(uint8_t*)0x7fff001fedec = v8954;
    *(uint8_t*)0x7fff001fedeb = v8955;
    *(uint8_t*)0x7fff001fedea = v8956;
    *(uint8_t*)0x7fff001fede9 = v8957;
    *(uint8_t*)0x7fff001fede7 = v8932;
    *(uint8_t*)0x7fff001fede6 = v8933;
    *(uint8_t*)0x7fff001fede5 = v8934;
    *(uint8_t*)0x7fff001fede4 = v8935;
    *(uint8_t*)0x7fff001fede3 = v8936;
    *(uint8_t*)0x7fff001fede2 = v8937;
    *(uint8_t*)0x7fff001fede1 = v8938;
    *(uint128_t*)0x7fff001fede0 = v9928;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d0f8aa: mov qword ptr [rcx - 8], r14
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xef;
    *(uint64_t*)0x7fff001fef00 = v10080;

    // 0x141d0f8ae: mov qword ptr [rcx - 0x10], rbx
    *(uint8_t*)0x7fff001feeff = t762;
    *(uint8_t*)0x7fff001feefe = t763;
    *(uint8_t*)0x7fff001feefd = t764;
    *(uint8_t*)0x7fff001feefc = t765;
    *(uint8_t*)0x7fff001feefb = t766;
    *(uint8_t*)0x7fff001feefa = t767;
    *(uint8_t*)0x7fff001feef9 = t768;
    *(uint64_t*)0x7fff001feef8 = v10078;

    // 0x141d0f8b2: mov qword ptr [rcx - 0x18], r9
    *(uint8_t*)0x7fff001feef7 = t769;
    *(uint8_t*)0x7fff001feef6 = t770;
    *(uint8_t*)0x7fff001feef5 = t771;
    *(uint8_t*)0x7fff001feef4 = t772;
    *(uint8_t*)0x7fff001feef3 = t773;
    *(uint8_t*)0x7fff001feef2 = t774;
    *(uint8_t*)0x7fff001feef1 = t775;
    *(uint64_t*)0x7fff001feef0 = v10068;

    // 0x141d0f8b6: mov qword ptr [rcx - 0x20], r11
    *(uint8_t*)0x7fff001feeef = t776;
    *(uint8_t*)0x7fff001feeee = t777;
    *(uint8_t*)0x7fff001feeed = t778;
    *(uint8_t*)0x7fff001feeec = t779;
    *(uint8_t*)0x7fff001feeeb = t780;
    *(uint8_t*)0x7fff001feeea = t781;
    *(uint8_t*)0x7fff001feee9 = t782;
    *(uint64_t*)0x7fff001feee8 = v10076;

    // 0x141d0f8ba: mov qword ptr [rcx - 0x28], r8
    *(uint8_t*)0x7fff001feee7 = t783;
    *(uint8_t*)0x7fff001feee6 = t784;
    *(uint8_t*)0x7fff001feee5 = t785;
    *(uint8_t*)0x7fff001feee4 = t786;
    *(uint8_t*)0x7fff001feee3 = t787;
    *(uint8_t*)0x7fff001feee2 = t788;
    *(uint8_t*)0x7fff001feee1 = t789;
    *(uint64_t*)0x7fff001feee0 = v10066;

    // 0x141d0f8be: mov qword ptr [rcx - 0x30], r10
    *(uint8_t*)0x7fff001feedf = t790;
    *(uint8_t*)0x7fff001feede = t791;
    *(uint8_t*)0x7fff001feedd = t792;
    *(uint8_t*)0x7fff001feedc = t793;
    *(uint8_t*)0x7fff001feedb = t794;
    *(uint8_t*)0x7fff001feeda = t795;
    *(uint8_t*)0x7fff001feed9 = t796;
    *(uint64_t*)0x7fff001feed8 = v10070;

    // 0x141d0f8c2: mov qword ptr [rcx - 0x38], r13
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v10084;

    // 0x141d0f8c6: mov qword ptr [rcx - 0x40], r15
    *(uint8_t*)0x7fff001feecf = t797;
    *(uint8_t*)0x7fff001feece = t798;
    *(uint8_t*)0x7fff001feecd = t799;
    *(uint8_t*)0x7fff001feecc = t800;
    *(uint8_t*)0x7fff001feecb = t801;
    *(uint8_t*)0x7fff001feeca = t802;
    *(uint8_t*)0x7fff001feec9 = t803;
    *(uint64_t*)0x7fff001feec8 = v10082;

    // 0x141d0f8ca: mov qword ptr [rcx - 0x68], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v10062;

    // 0x141d0f8ce: mov dword ptr [rcx - 0x60], edi
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint32_t*)0x7fff001feea8 = 0xb;

    // 0x141d0f8d5: mov qword ptr [rcx - 0x70], 0xeacde35
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0xe;
    *(uint8_t*)0x7fff001fee9a = 0xac;
    *(uint8_t*)0x7fff001fee99 = 0xde;
    *(uint64_t*)0x7fff001fee98 = 0xeacde35;

    // 0x141d0f8dd: mov qword ptr [rax + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v10194;

    // 0x141d0f8e4: mov dword ptr [rcx - 0x4c], 0x1000
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x10;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint32_t*)0x7fff001feebc = 0x1000;

    // 0x141d0f8ef: mov qword ptr [r12 + 0x40], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v10225;

    // 0x141d0f901: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001feccf = t804;
    *(uint8_t*)0x7fff001fecce = t805;
    *(uint8_t*)0x7fff001feccd = t806;
    *(uint8_t*)0x7fff001feccc = t807;
    *(uint8_t*)0x7fff001feccb = t808;
    *(uint8_t*)0x7fff001fecca = t809;
    *(uint8_t*)0x7fff001fecc9 = t810;
    *(uint64_t*)0x7fff001fecc8 = v10240;

    // 0x141d0f906: mov qword ptr [r12 + 0x80], 0
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = 0x0;

    // 0x141d0f919: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v10269;

    // 0x141d0f921: mov qword ptr [r12 + 0xe8], 0x1000
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x10;
    *(uint64_t*)0x7fff001fed68 = 0x1000;

    // 0x141d0f92d: mov qword ptr [r12 + 0xf0], 0x2000000
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x2;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = 0x2000000;

    // 0x141d0f946: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fed7f = t811;
    *(uint8_t*)0x7fff001fed7e = t812;
    *(uint8_t*)0x7fff001fed7d = t813;
    *(uint8_t*)0x7fff001fed7c = t814;
    *(uint8_t*)0x7fff001fed7b = t815;
    *(uint8_t*)0x7fff001fed7a = t816;
    *(uint8_t*)0x7fff001fed79 = t817;
    *(uint64_t*)0x7fff001fed78 = v10306;

    // 0x141d0f952: mov qword ptr [r12 + 0x118], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v10324;

    // 0x141d0f967: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001fedcf = t818;
    *(uint8_t*)0x7fff001fedce = t819;
    *(uint8_t*)0x7fff001fedcd = t820;
    *(uint8_t*)0x7fff001fedcc = t821;
    *(uint8_t*)0x7fff001fedcb = t822;
    *(uint8_t*)0x7fff001fedca = t823;
    *(uint8_t*)0x7fff001fedc9 = t824;
    *(uint64_t*)0x7fff001fedc8 = v10345;

    // 0x14130e989: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x1b;
    *(uint8_t*)0x7fff001fee49 = 0x8;
    *(uint64_t*)0x7fff001fee48 = v10381;

    // 0x14130e98d: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fec87 = t825;
    *(uint8_t*)0x7fff001fec86 = t826;
    *(uint8_t*)0x7fff001fec85 = t827;
    *(uint8_t*)0x7fff001fec84 = t828;
    *(uint8_t*)0x7fff001fec83 = t829;
    *(uint8_t*)0x7fff001fec82 = t830;
    *(uint8_t*)0x7fff001fec81 = t831;
    *(uint64_t*)0x7fff001fec80 = v10379;

    // 0x14130e991: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x10;
    *(uint64_t*)0x7fff001fede8 = v10377;

    // 0x14045d394: call 0x14038d3d8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x45;
    *(uint8_t*)0x7fff001fec79 = 0xd3;
    *(uint64_t*)0x7fff001fec78 = 0x14045d399;

    // 0x14045d3a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xd3;
    *(uint64_t*)0x7fff001fee38 = 0x14045d3a5;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v10459;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10491;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fee27 = t832;
    *(uint8_t*)0x7fff001fee26 = t833;
    *(uint8_t*)0x7fff001fee25 = t834;
    *(uint8_t*)0x7fff001fee24 = t835;
    *(uint8_t*)0x7fff001fee23 = t836;
    *(uint8_t*)0x7fff001fee22 = t837;
    *(uint8_t*)0x7fff001fee21 = t838;
    *(uint64_t*)0x7fff001fee20 = v10489;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x1b;
    *(uint8_t*)0x7fff001fedf9 = 0x9;
    *(uint64_t*)0x7fff001fedf8 = 0x1401b090d;

    // 0x2f4fcb79eebae950: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t839;
    *(uint8_t*)0x602078deb751f1e2 = t839;

    // 0x2f4fcb79eebae952: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t840;
    *(uint8_t*)0x602078deb751f1e2 = t840;

    // 0x2f4fcb79eebae954: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t841;
    *(uint8_t*)0x602078deb751f1e2 = t841;

    // 0x2f4fcb79eebae956: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t842;
    *(uint8_t*)0x602078deb751f1e2 = t842;

    // 0x2f4fcb79eebae958: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t843;
    *(uint8_t*)0x602078deb751f1e2 = t843;

    // 0x2f4fcb79eebae95a: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t844;
    *(uint8_t*)0x602078deb751f1e2 = t844;

    // 0x2f4fcb79eebae95c: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t845;
    *(uint8_t*)0x602078deb751f1e2 = t845;

    // 0x2f4fcb79eebae95e: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t846;
    *(uint8_t*)0x602078deb751f1e2 = t846;

    // 0x2f4fcb79eebae960: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t847;
    *(uint8_t*)0x602078deb751f1e2 = t847;

    // 0x2f4fcb79eebae962: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t848;
    *(uint8_t*)0x602078deb751f1e2 = t848;

    // 0x2f4fcb79eebae964: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t849;
    *(uint8_t*)0x602078deb751f1e2 = t849;

    // 0x2f4fcb79eebae966: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t850;
    *(uint8_t*)0x602078deb751f1e2 = t850;

    // 0x2f4fcb79eebae968: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t851;
    *(uint8_t*)0x602078deb751f1e2 = t851;

    // 0x2f4fcb79eebae96a: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t852;
    *(uint8_t*)0x602078deb751f1e2 = t852;

    // 0x2f4fcb79eebae96c: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t853;
    *(uint8_t*)0x602078deb751f1e2 = t853;

    // 0x2f4fcb79eebae96e: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t854;
    *(uint8_t*)0x602078deb751f1e2 = t854;

    // 0x2f4fcb79eebae970: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t855;
    *(uint8_t*)0x602078deb751f1e2 = t855;

    // 0x2f4fcb79eebae972: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t856;
    *(uint8_t*)0x602078deb751f1e2 = t856;

    // 0x2f4fcb79eebae974: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t857;
    *(uint8_t*)0x602078deb751f1e2 = t857;

    // 0x2f4fcb79eebae976: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t858;
    *(uint8_t*)0x602078deb751f1e2 = t858;

    // 0x2f4fcb79eebae978: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t859;
    *(uint8_t*)0x602078deb751f1e2 = t859;

    // 0x2f4fcb79eebae97a: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t860;
    *(uint8_t*)0x602078deb751f1e2 = t860;

    // 0x2f4fcb79eebae97c: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t861;
    *(uint8_t*)0x602078deb751f1e2 = t861;

    // 0x2f4fcb79eebae97e: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t862;
    *(uint8_t*)0x602078deb751f1e2 = t862;

    // 0x2f4fcb79eebae980: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t863;
    *(uint8_t*)0x602078deb751f1e2 = t863;

    // 0x2f4fcb79eebae982: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t864;
    *(uint8_t*)0x602078deb751f1e2 = t864;

    // 0x2f4fcb79eebae984: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t865;
    *(uint8_t*)0x602078deb751f1e2 = t865;

    // 0x2f4fcb79eebae986: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t866;
    *(uint8_t*)0x602078deb751f1e2 = t866;

    // 0x2f4fcb79eebae988: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t867;
    *(uint8_t*)0x602078deb751f1e2 = t867;

    // 0x2f4fcb79eebae98a: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t868;
    *(uint8_t*)0x602078deb751f1e2 = t868;

    // 0x2f4fcb79eebae98c: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t869;
    *(uint8_t*)0x602078deb751f1e2 = t869;

    // 0x2f4fcb79eebae98e: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t870;
    *(uint8_t*)0x602078deb751f1e2 = t870;

    // 0x2f4fcb79eebae990: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t871;
    *(uint8_t*)0x602078deb751f1e2 = t871;

    // 0x2f4fcb79eebae992: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t872;
    *(uint8_t*)0x602078deb751f1e2 = t872;

    // 0x2f4fcb79eebae994: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t873;
    *(uint8_t*)0x602078deb751f1e2 = t873;

    // 0x2f4fcb79eebae996: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t874;
    *(uint8_t*)0x602078deb751f1e2 = t874;

    // 0x2f4fcb79eebae998: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t875;
    *(uint8_t*)0x602078deb751f1e2 = t875;

    // 0x2f4fcb79eebae99a: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t876;
    *(uint8_t*)0x602078deb751f1e2 = t876;

    // 0x2f4fcb79eebae99c: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t877;
    *(uint8_t*)0x602078deb751f1e2 = t877;

    // 0x2f4fcb79eebae99e: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t878;
    *(uint8_t*)0x602078deb751f1e2 = t878;

    // 0x2f4fcb79eebae9a0: add byte ptr [rax], al
    *(uint8_t*)0x602078deb751f1e2 = t879;
    *(uint8_t*)0x602078deb751f1e2 = t879;
```
