# Devirtualized pseudocode — chain bdll_1803e653e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e653e` |
| seed | `0x9ed0f6f97990c7ec` |
| insns_emulated | `4000` |
| expected_insns | `1146` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1800efd23` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2926 |
| raw mem_writes | 2121 |
| stmts after lifting | 5047 |
| constant-only writes before fold | 2528 |
| constant-only writes after fold  | 2528 |
| byte-stores coalesced | 162 |
| stmts killed by DCE | 1384 |
| CSE duplicate RHS avoided | 312 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x2a14b2941b1efc82
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef60
   rip = 0x1800efd28
```

## CSE common sub-expressions

```
    t1 = (v3394 * v3381)
    t2 = (v3421 ^ v3419)
    t3 = (v3425 * v3419)
    t4 = (v3436 >> 0x38)
    t5 = (v3447 >> 0x20)
    t6 = zext<?>(v3456)
    t7 = (v3449 >> (zext<64>(extract<7:0>(v3440)) & 0x3f))
    t8 = (v3468 ^ v3466)
    t9 = (v3470 * v3466)
   t10 = (v3481 >> 0x38)
   t11 = (v3459 ^ v3432)
   t12 = (v3492 * v3419)
   t13 = (v3503 >> 0x20)
   t14 = zext<?>(v3512)
   t15 = (v3505 >> (zext<64>(extract<7:0>(v3485)) & 0x3f))
   t16 = (v3515 ^ v3477)
   t17 = (v3522 * v3466)
   t18 = (v3529 ^ v3499)
   t19 = (v3540 ^ v3533)
   t20 = concat(0x0, ((v3554 == 0) ? 0x1 : 0x0))
   t21 = (v3571 ^ v3569)
   t22 = (v3584 * v3569)
   t23 = (v3595 >> 0x38)
   t24 = (v3610 >> 0x20)
   t25 = zext<?>(v3619)
   t26 = (v3612 >> (zext<64>(extract<7:0>(v3603)) & 0x3f))
   t27 = (v3622 ^ v3591)
   t28 = (v3629 * v3569)
   t29 = (v3636 ^ v3499)
   t30 = (v3658 ^ v3651)
   t31 = concat(0x0, ((v3672 == 0) ? 0x1 : 0x0))
   t32 = (v3667 | v3549)
   t33 = concat(0x0, ((v3699 == 1) ? 0x1 : 0x0))
   t34 = (v3705 ^ v3703)
   t35 = (v3707 * v3703)
   t36 = (v3718 >> 0x38)
   t37 = (v3729 >> 0x20)
   t38 = zext<?>(v3738)
   t39 = (v3731 >> (zext<64>(extract<7:0>(v3722)) & 0x3f))
   t40 = (v3741 ^ v3714)
   t41 = (v3748 * v3703)
   t42 = (v3755 ^ v3499)
   t43 = concat(0x0, ((v3788 == 0) ? 0x1 : 0x0))
   t44 = concat(0x0, ((v3788 == 1) ? 0x1 : 0x0))
   t45 = (v3809 ^ v3807)
   t46 = (v3813 * v3807)
   t47 = (v3841 >> 0x3a)
   t48 = (v3852 >> 0x20)
   t49 = zext<?>(v3861)
   t50 = (v3854 >> (zext<64>(extract<7:0>(v3845)) & 0x3f))
   t51 = zext<?>(v3871)
   t52 = (v3864 ^ v3820)
   t53 = (v3899 ^ v3897)
   t54 = (v3901 * v3897)
   t55 = (v3912 >> 0x3a)
   t56 = (v3890 * v3807)
   t57 = (v3927 >> 0x20)
   t58 = zext<?>(v3936)
   t59 = (v3929 >> (zext<64>(extract<7:0>(v3916)) & 0x3f))
   t60 = (v3939 ^ v3908)
   t61 = (v3946 * v3897)
   t62 = (v3953 ^ v3923)
   t63 = concat(0xc5eaf6, ((v4007 == 1) ? 0x1 : 0x0))
   t64 = (v4017 ^ v4015)
   t65 = (v4030 * v4015)
   t66 = (v4041 >> 0x3a)
   t67 = (v4058 >> 0x20)
   t68 = zext<?>(v4067)
   t69 = (v4060 >> (zext<64>(extract<7:0>(v4051)) & 0x3f))
   t70 = (v4070 ^ v4037)
   t71 = (v4077 * v4015)
   t72 = (v4084 ^ v3923)
   t73 = concat(0x0, ((v4121 == 1) ? 0x1 : 0x0))
   t74 = (v4127 ^ v4125)
   t75 = (v4129 * v4125)
   t76 = (v4140 >> 0x3a)
   t77 = (v4151 >> 0x20)
   t78 = zext<?>(v4160)
   t79 = (v4153 >> (zext<64>(extract<7:0>(v4144)) & 0x3f))
   t80 = (v4163 ^ v4136)
   t81 = (v4170 * v4125)
   t82 = zext<?>(v4194)
   t83 = concat(extract<63:8>(v4195), (((v4007 == 1) ? 0x1 : 0x0) & ((v4121 == 1) ? 0x1 : 0x0)))
   t84 = concat(extract<63:8>(v4195), ((((v4007 == 1) ? 0x1 : 0x0) & ((v4121 == 1) ? 0x1 : 0x0)) & 0x1))
   t85 = (v4177 ^ v3923)
   t86 = concat(0x0, ((v4233 == 1) ? 0x1 : 0x0))
   t87 = (v4241 ^ v4239)
   t88 = (v4243 * v4239)
   t89 = (v4273 >> 0x3c)
   t90 = (v4284 >> 0x20)
   t91 = zext<?>(v4293)
   t92 = (v4286 >> (zext<64>(extract<7:0>(v4277)) & 0x3f))
   t93 = (v4305 ^ v4303)
   t94 = (v4307 * v4303)
   t95 = (v4318 >> 0x3c)
   t96 = (v4296 ^ v4250)
   t97 = (v4329 * v4239)
   t98 = (v4340 >> 0x20)
   t99 = zext<?>(v4349)
  t100 = (v4342 >> (zext<64>(extract<7:0>(v4322)) & 0x3f))
  t101 = (v4352 ^ v4314)
  t102 = (v4359 * v4303)
  t103 = (v4366 ^ v4336)
  t104 = (v4381 ^ v4379)
  t105 = (v4396 * v4379)
  t106 = (v4407 >> 0x3c)
  t107 = (v4424 ^ v4370)
  t108 = (v4433 >> 0x20)
  t109 = zext<?>(v4442)
  t110 = (v4435 >> (zext<64>(extract<7:0>(v4417)) & 0x3f))
  t111 = (v4445 ^ v4403)
  t112 = (v4452 * v4379)
  t113 = (v4459 ^ v4377)
  t114 = (v4481 ^ v4463)
  t115 = zext<?>(v4491)
  t116 = zext<?>(v4494)
  t117 = (v4483 | v4426)
  t118 = concat(extract<63:8>(v4403), ((v4531 == 1) ? 0x1 : 0x0))
  t119 = (v4383 ^ v4535)
  t120 = (v4537 * v4535)
  t121 = (v4548 >> 0x3c)
  t122 = (v4559 >> 0x20)
  t123 = zext<?>(v4568)
  t124 = (v4561 >> (zext<64>(extract<7:0>(v4552)) & 0x3f))
  t125 = (v4571 ^ v4544)
  t126 = (v4578 * v4535)
  t127 = concat(extract<63:8>(v4403), (((v4531 == 1) ? 0x1 : 0x0) & 0x1))
  t128 = (v4585 ^ v4377)
  t129 = concat(0x0, ((v4611 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v4618)
  t131 = zext<?>(v4621)
  t132 = (v4653 | v4660)
  t133 = (v4671 | v4673)
  t134 = (v4675 | v4662)
  t135 = concat(0x0, (((v4233 == 1) ? 0x1 : 0x0) & 0x1))
  t136 = concat(0x0, ((((v4233 == 1) ? 0x1 : 0x0) & 0x1) & ((v4007 == 1) ? 0x1 : 0x0)))
  t137 = zext<?>(v4704)
  t138 = zext<?>(v4707)
  t139 = (v4708 | v4629)
  t140 = (v4760 | v4682)
  t141 = (v4774 * v4767)
  t142 = (v4780 * v4782)
  t143 = extract<127:64>((zext<?>(v4780) * 0x99749a16291d6e18))
  t144 = (v4785 + v4776)
  t145 = (v4836 + v2059)
  t146 = (v4861 | v4495)
  t147 = (v4914 | v4863)
  t148 = (v4784 + v4939)
  t149 = ((v4962 + v4789) + zext<?>(v4943))
  t150 = (v4660 | v4673)
  t151 = (v4983 | v4669)
  t152 = (v4990 | v4921)
  t153 = (v5011 * v5004)
  t154 = (v5017 + v5013)
  t155 = (v5019 * v2057)
  t156 = (v5042 * v3872)
  t157 = (v5044 + v2234)
  t158 = (v5921 * v5080)
  t159 = (v5950 ^ v5948)
  t160 = (v5952 * v5948)
  t161 = (v5963 >> 0x38)
  t162 = (v5974 >> 0x20)
  t163 = zext<?>(v5985)
  t164 = (v5978 >> (zext<64>(extract<7:0>(v5967)) & 0x3f))
  t165 = (v6040 | v4863)
  t166 = (v6054 * v6047)
  t167 = (v6060 + v6056)
  t168 = (v6062 * v6070)
  t169 = (v6070 ^ v6087)
  t170 = (v6089 * v6087)
  t171 = concat(extract<63:8>(v6056), 0xba)
  t172 = (v6100 >> 0x3a)
  t173 = (v5988 ^ v5976)
  t174 = (v6111 * v5948)
  t175 = (v6122 >> 0x20)
  t176 = zext<?>(v6131)
  t177 = (v6124 >> (zext<64>(extract<7:0>(v6104)) & 0x3f))
  t178 = (v6118 ^ v3499)
  t179 = (v6134 ^ v6096)
  t180 = (v6148 * v6087)
  t181 = (v6155 ^ v3923)
  t182 = (v6166 + v6141)
  t183 = (v6168 * v6176)
  t184 = (v6182 - v6178)
  t185 = (v6192 + v6178)
  t186 = (v6204 - v6196)
  t187 = (v6214 * v6216)
  t188 = (v6233 * v6216)
  t189 = (v6250 * v6216)
  t190 = (v6216 ^ v6267)
  t191 = (v6269 * v6267)
  t192 = concat(extract<63:8>(v6252), 0x3c)
  t193 = (v6280 >> 0x3c)
  t194 = (v6291 + v6206)
  t195 = (v6301 >> 0x20)
  t196 = zext<?>(v6310)
  t197 = (v6303 >> (zext<64>(extract<7:0>(v6284)) & 0x3f))
  t198 = (v6293 * v4495)
  t199 = (v6320 + v6196)
  t200 = (v6313 ^ v6276)
  t201 = (v6332 * v6267)
  t202 = (v6339 ^ v4377)
  t203 = (v6350 - v6324)
  t204 = (v6364 - v6324)
  t205 = (v6366 - v6360)
  t206 = concat(extract<63:8>(v6311), 0xc2)
  t207 = (v6408 + v6374)
  t208 = (v6410 * v6454)
  t209 = (v6360 + v6456)
  t210 = (v6460 + v6324)
  t211 = (v6447 - v6324)
  t212 = (v6501 - v6360)
  t213 = (v6509 - v6456)
  t214 = (v6525 - v6462)
  t215 = (v6547 + v6539)
  t216 = (v6462 + v6472)
  t217 = (v6573 + v6565)
  t218 = (v6608 + v4842)
  t219 = (v6610 * v6047)
  t220 = (v6630 + v6618)
  t221 = (v6670 * v6672)
  t222 = (v6680 * v6672)
  t223 = (v6686 * v6682)
  t224 = (v6688 + v6674)
  t225 = (v6700 * v6682)
  t226 = (v6706 + v6141)
  t227 = (v6708 * v6678)
  t228 = (v6722 - v6716)
  t229 = (v6716 + v6734)
  t230 = (v6159 - v6749)
  t231 = (v6759 + v6751)
  t232 = (v6761 * v6769)
  t233 = (v6343 - v6749)
  t234 = (v6786 - v6771)
  t235 = (v6802 + v6794)
  t236 = (v6812 * v6720)
  t237 = (v6804 * v6454)
  t238 = (v6835 + v6814)
  t239 = (v6814 - v6845)
  t240 = (v6859 + v6851)
  t241 = (v6861 * v6769)
  t242 = (v6851 - v6869)
  t243 = (v6892 + v6884)
  t244 = (v6884 - v6904)
  t245 = (v6927 + v6919)
  t246 = (v6929 * v6818)
  t247 = (v6818 | v6902)
  t248 = (v6972 * v6672)
  t249 = (v6974 * v6970)
  t250 = (v6976 + v6702)
  t251 = (v6980 + v6702)
  t252 = (v7002 | v6849)
  t253 = (v7013 * v7006)
  t254 = (v7030 + v7000)
  t255 = (v7038 - v7015)
  t256 = (v7054 + v7046)
  t257 = (v7056 * v6952)
  t258 = (v7015 + v7064)
  t259 = (v6692 + v7068)
  t260 = (v6984 - v7068)
  t261 = (v7092 - v7015)
  t262 = (v7100 - v7064)
  t263 = (v7172 * v7174)
  t264 = (v7163 * v7174)
  t265 = (v7184 * v7186)
  t266 = (v7188 + v7176)
  t267 = (v7180 * v7170)
  t268 = (v7217 | v3872)
  t269 = (v6749 + v7365)
  t270 = (v7367 + v6771)
  t271 = (v7375 + v6820)
  t272 = (v7391 - v7383)
  t273 = (v7426 - v7418)
  t274 = (v6919 - v6937)
  t275 = (v7446 + v7438)
  t276 = (v7479 + v7471)
  t277 = (v7579 * v7581)
  t278 = (v7587 + v7589)
  t279 = (v7583 + v7589)
  t280 = (v7591 * v7607)
  t281 = (v7192 + v7609)
  t282 = (v7599 - v7609)
  t283 = (v7654 * v7656)
  t284 = (v7668 * v7664)
  t285 = (v7670 + v7658)
  t286 = (v7682 * v7664)
  t287 = (v7690 * v7656)
  t288 = (v7656 * v7688)
  t289 = (v7711 + v7696)
  t290 = (v7692 + v7684)
  t291 = (v7719 + v7684)
  t292 = (v7743 * v7727)
  t293 = (v7735 - v7745)
  t294 = (v7757 + v7749)
  t295 = (v7674 + v7745)
  t296 = (v7727 - v7745)
  t297 = (v7759 * v7607)
  t298 = (v7767 + v7783)
  t299 = (v7775 - v7783)
  t300 = (v7006 | v7883)
  t301 = (v7894 * v7896)
  t302 = (v7885 * v7896)
  t303 = (v7908 * v7906)
  t304 = (v7910 + v7898)
  t305 = (v7902 * v7892)
  t306 = (v7943 * v7896)
  t307 = (v7935 + v7945)
  t308 = (v7957 + v7949)
  t309 = (v7959 + v7931)
  t310 = (v7967 * v7607)
  t311 = (v7979 * v7906)
  t312 = (v7981 + v7931)
  t313 = (v7914 + v7975)
  t314 = (v7985 - v7975)
  t315 = (v8032 * v8034)
  t316 = (v8036 + v6218)
  t317 = (v8048 * v8034)
  t318 = (v8050 + v6252)
  t319 = (v8054 * v8062)
  t320 = (v8064 + v8040)
  t321 = (v6716 + v8251)
  t322 = (v8253 + v6734)
  t323 = (v8261 + v6771)
  t324 = (v8269 + v6820)
  t325 = (v8293 + v8285)
  t326 = (v6845 + v5048)
  t327 = (v8364 + v6869)
  t328 = (v8372 + v6904)
  t329 = (v8380 + v6937)
  t330 = (v8412 + v8404)
  t331 = (v8414 + v6587)
  t332 = (v8659 * v8657)
  t333 = (v8665 >> 0x20)
  t334 = (v8674 >> 0x3c)
  t335 = (v8667 >> (zext<64>(extract<7:0>(v8676)) & 0x3f))
  t336 = (v8683 ^ v8661)
  t337 = (v8690 * v8657)
  t338 = (v8697 ^ v8655)
  t339 = concat(extract<63:8>(v8504), 0x1)
  t340 = (v8725 * v8701)
  t341 = (v8731 ^ v8727)
  t342 = concat(extract<63:8>(v8504), 0x0)
  t343 = extract<63:56>(v2059)
  t344 = extract<55:48>(v2059)
  t345 = extract<47:40>(v2059)
  t346 = extract<39:32>(v2059)
  t347 = extract<31:24>(v2059)
  t348 = extract<23:16>(v2059)
  t349 = extract<15:8>(v2059)
  t350 = extract<63:56>(v2050)
  t351 = extract<55:48>(v2050)
  t352 = extract<47:40>(v2050)
  t353 = extract<39:32>(v2050)
  t354 = extract<31:24>(v2050)
  t355 = extract<23:16>(v2050)
  t356 = extract<15:8>(v2050)
  t357 = extract<63:56>(v2056)
  t358 = extract<55:48>(v2056)
  t359 = extract<47:40>(v2056)
  t360 = extract<39:32>(v2056)
  t361 = extract<31:24>(v2056)
  t362 = extract<23:16>(v2056)
  t363 = extract<15:8>(v2056)
  t364 = extract<63:56>(v2048)
  t365 = extract<55:48>(v2048)
  t366 = extract<47:40>(v2048)
  t367 = extract<39:32>(v2048)
  t368 = extract<31:24>(v2048)
  t369 = extract<23:16>(v2048)
  t370 = extract<15:8>(v2048)
  t371 = extract<63:56>(v2049)
  t372 = extract<55:48>(v2049)
  t373 = extract<47:40>(v2049)
  t374 = extract<39:32>(v2049)
  t375 = extract<31:24>(v2049)
  t376 = extract<23:16>(v2049)
  t377 = extract<15:8>(v2049)
  t378 = extract<63:56>(v2055)
  t379 = extract<55:48>(v2055)
  t380 = extract<47:40>(v2055)
  t381 = extract<39:32>(v2055)
  t382 = extract<31:24>(v2055)
  t383 = extract<23:16>(v2055)
  t384 = extract<15:8>(v2055)
  t385 = extract<63:56>(v2054)
  t386 = extract<55:48>(v2054)
  t387 = extract<47:40>(v2054)
  t388 = extract<39:32>(v2054)
  t389 = extract<31:24>(v2054)
  t390 = extract<23:16>(v2054)
  t391 = extract<15:8>(v2054)
  t392 = extract<63:56>(v2051)
  t393 = extract<55:48>(v2051)
  t394 = extract<47:40>(v2051)
  t395 = extract<39:32>(v2051)
  t396 = extract<31:24>(v2051)
  t397 = extract<23:16>(v2051)
  t398 = extract<15:8>(v2051)
  t399 = extract<63:56>(v2247)
  t400 = extract<55:48>(v2247)
  t401 = extract<47:40>(v2247)
  t402 = extract<39:32>(v2247)
  t403 = extract<31:24>(v2247)
  t404 = extract<23:16>(v2247)
  t405 = extract<15:8>(v2247)
  t406 = extract<63:56>(v2058)
  t407 = extract<55:48>(v2058)
  t408 = extract<47:40>(v2058)
  t409 = extract<39:32>(v2058)
  t410 = extract<31:24>(v2058)
  t411 = extract<23:16>(v2058)
  t412 = extract<15:8>(v2058)
  t413 = extract<63:56>(v2053)
  t414 = extract<55:48>(v2053)
  t415 = extract<47:40>(v2053)
  t416 = extract<39:32>(v2053)
  t417 = extract<31:24>(v2053)
  t418 = extract<23:16>(v2053)
  t419 = extract<15:8>(v2053)
  t420 = extract<63:56>(v2057)
  t421 = extract<55:48>(v2057)
  t422 = extract<47:40>(v2057)
  t423 = extract<39:32>(v2057)
  t424 = extract<31:24>(v2057)
  t425 = extract<23:16>(v2057)
  t426 = extract<15:8>(v2057)
  t427 = extract<63:56>(v3381)
  t428 = extract<55:48>(v3381)
  t429 = extract<47:40>(v3381)
  t430 = extract<39:32>(v3381)
  t431 = extract<31:24>(v3381)
  t432 = extract<23:16>(v3381)
  t433 = extract<15:8>(v3381)
  t434 = extract<31:0>(v3440)
  t435 = extract<31:0>(v3485)
  t436 = extract<63:56>(v3423)
  t437 = extract<55:48>(v3423)
  t438 = extract<47:40>(v3423)
  t439 = extract<39:32>(v3423)
  t440 = extract<31:24>(v3423)
  t441 = extract<23:16>(v3423)
  t442 = extract<15:8>(v3423)
  t443 = extract<31:0>(v3603)
  t444 = extract<63:56>(v3499)
  t445 = extract<55:48>(v3499)
  t446 = extract<47:40>(v3499)
  t447 = extract<39:32>(v3499)
  t448 = extract<31:24>(v3499)
  t449 = extract<23:16>(v3499)
  t450 = extract<15:8>(v3499)
  t451 = extract<31:0>(v3722)
  t452 = (v3759 - v3766)
  t453 = extract<31:0>(v3845)
  t454 = (extract<31:0>(v3803) & extract<31:0>(v3701))
  t455 = extract<63:56>(v3872)
  t456 = extract<55:48>(v3872)
  t457 = extract<47:40>(v3872)
  t458 = extract<39:32>(v3872)
  t459 = extract<31:24>(v3871)
  t460 = extract<23:16>(v3871)
  t461 = extract<15:8>(v3871)
  t462 = extract<31:0>(v3916)
  t463 = (v3992 - v3999)
  t464 = extract<63:56>(v3811)
  t465 = extract<55:48>(v3811)
  t466 = extract<47:40>(v3811)
  t467 = extract<39:32>(v3811)
  t468 = extract<31:24>(v3811)
  t469 = extract<23:16>(v3811)
  t470 = extract<15:8>(v3811)
  t471 = extract<31:0>(v4051)
  t472 = extract<63:56>(v3923)
  t473 = extract<55:48>(v3923)
  t474 = extract<47:40>(v3923)
  t475 = extract<39:32>(v3923)
  t476 = extract<31:24>(v3923)
  t477 = extract<23:16>(v3923)
  t478 = extract<15:8>(v3923)
  t479 = (v4088 - v4106)
  t480 = extract<31:0>(v4144)
  t481 = extract<31:0>(v4009)
  t482 = (v4211 - v4218)
  t483 = extract<31:0>(v4277)
  t484 = extract<31:0>(v4322)
  t485 = extract<63:56>(v4237)
  t486 = extract<55:48>(v4237)
  t487 = extract<47:40>(v4237)
  t488 = extract<39:32>(v4237)
  t489 = extract<31:24>(v4237)
  t490 = extract<23:16>(v4237)
  t491 = extract<15:8>(v4237)
  t492 = extract<31:0>(v4417)
  t493 = extract<63:56>(v4377)
  t494 = extract<55:48>(v4377)
  t495 = extract<47:40>(v4377)
  t496 = extract<39:32>(v4377)
  t497 = extract<31:24>(v4377)
  t498 = extract<23:16>(v4377)
  t499 = extract<15:8>(v4377)
  t500 = ((((v4007 == 1) ? 0x1 : 0x0) & ((v4121 == 1) ? 0x1 : 0x0)) & 0x1)
  t501 = zext<?>(v4490)
  t502 = (v4491 & extract<31:0>(v4235))
  t503 = extract<63:56>(v4495)
  t504 = extract<55:48>(v4495)
  t505 = extract<47:40>(v4495)
  t506 = extract<39:32>(v4495)
  t507 = extract<31:24>(v4494)
  t508 = extract<23:16>(v4494)
  t509 = extract<15:8>(v4494)
  t510 = extract<31:0>(v4552)
  t511 = (v4596 - v4603)
  t512 = (((v4531 == 1) ? 0x1 : 0x0) & 0x1)
  t513 = zext<?>(v4617)
  t514 = (extract<31:0>(v4615) & v4618)
  t515 = ((((v4233 == 1) ? 0x1 : 0x0) & 0x1) & ((v4007 == 1) ? 0x1 : 0x0))
  t516 = zext<?>(v4703)
  t517 = (extract<31:0>(v4123) & v4704)
  t518 = extract<63:56>(v4629)
  t519 = extract<55:48>(v4629)
  t520 = extract<47:40>(v4629)
  t521 = extract<39:32>(v4629)
  t522 = extract<31:24>(v4621)
  t523 = extract<23:16>(v4621)
  t524 = extract<15:8>(v4621)
  t525 = extract<63:56>(v4842)
  t526 = extract<55:48>(v4842)
  t527 = extract<47:40>(v4842)
  t528 = extract<39:32>(v4842)
  t529 = extract<31:24>(v4842)
  t530 = extract<23:16>(v4842)
  t531 = extract<15:8>(v4842)
  t532 = extract<63:56>(v4863)
  t533 = extract<55:48>(v4863)
  t534 = extract<47:40>(v4863)
  t535 = extract<39:32>(v4863)
  t536 = extract<31:24>(v4863)
  t537 = extract<23:16>(v4863)
  t538 = extract<15:8>(v4863)
  t539 = extract<63:56>(v4921)
  t540 = extract<55:48>(v4921)
  t541 = extract<47:40>(v4921)
  t542 = extract<39:32>(v4921)
  t543 = extract<31:24>(v4921)
  t544 = extract<23:16>(v4921)
  t545 = extract<15:8>(v4921)
  t546 = extract<63:56>(v4941)
  t547 = extract<55:48>(v4941)
  t548 = extract<47:40>(v4941)
  t549 = extract<39:32>(v4941)
  t550 = extract<31:24>(v4941)
  t551 = extract<23:16>(v4941)
  t552 = extract<15:8>(v4941)
  t553 = extract<63:56>(v4964)
  t554 = extract<55:48>(v4964)
  t555 = extract<47:40>(v4964)
  t556 = extract<39:32>(v4964)
  t557 = extract<31:24>(v4964)
  t558 = extract<23:16>(v4964)
  t559 = extract<15:8>(v4964)
  t560 = extract<63:56>(v5027)
  t561 = extract<55:48>(v5027)
  t562 = extract<47:40>(v5027)
  t563 = extract<39:32>(v5027)
  t564 = extract<31:24>(v5027)
  t565 = extract<23:16>(v5027)
  t566 = extract<15:8>(v5027)
  t567 = extract<63:56>(v5048)
  t568 = extract<55:48>(v5048)
  t569 = extract<47:40>(v5048)
  t570 = extract<39:32>(v5048)
  t571 = extract<31:24>(v5048)
  t572 = extract<23:16>(v5048)
  t573 = extract<15:8>(v5048)
  t574 = extract<63:56>(v5080)
  t575 = extract<55:48>(v5080)
  t576 = extract<47:40>(v5080)
  t577 = extract<39:32>(v5080)
  t578 = extract<31:24>(v5080)
  t579 = extract<23:16>(v5080)
  t580 = extract<15:8>(v5080)
  t581 = extract<63:56>(v5093)
  t582 = extract<55:48>(v5093)
  t583 = extract<47:40>(v5093)
  t584 = extract<39:32>(v5093)
  t585 = extract<31:24>(v5093)
  t586 = extract<23:16>(v5093)
  t587 = extract<15:8>(v5093)
  t588 = extract<63:56>(v5119)
  t589 = extract<55:48>(v5119)
  t590 = extract<47:40>(v5119)
  t591 = extract<39:32>(v5119)
  t592 = extract<31:24>(v5119)
  t593 = extract<23:16>(v5119)
  t594 = extract<15:8>(v5119)
  t595 = extract<63:56>(v5929)
  t596 = extract<55:48>(v5929)
  t597 = extract<47:40>(v5929)
  t598 = extract<39:32>(v5929)
  t599 = extract<31:24>(v5929)
  t600 = extract<23:16>(v5929)
  t601 = extract<15:8>(v5929)
  t602 = extract<31:0>(v5967)
  t603 = extract<63:56>(v6072)
  t604 = extract<55:48>(v6072)
  t605 = extract<47:40>(v6072)
  t606 = extract<39:32>(v6072)
  t607 = extract<31:24>(v6072)
  t608 = extract<23:16>(v6072)
  t609 = extract<15:8>(v6072)
  t610 = extract<31:0>(v6104)
  t611 = extract<63:56>(v6218)
  t612 = extract<55:48>(v6218)
  t613 = extract<47:40>(v6218)
  t614 = extract<39:32>(v6218)
  t615 = extract<31:24>(v6218)
  t616 = extract<23:16>(v6218)
  t617 = extract<15:8>(v6218)
  t618 = extract<63:56>(v6235)
  t619 = extract<55:48>(v6235)
  t620 = extract<47:40>(v6235)
  t621 = extract<39:32>(v6235)
  t622 = extract<31:24>(v6235)
  t623 = extract<23:16>(v6235)
  t624 = extract<15:8>(v6235)
  t625 = extract<63:56>(v6252)
  t626 = extract<55:48>(v6252)
  t627 = extract<47:40>(v6252)
  t628 = extract<39:32>(v6252)
  t629 = extract<31:24>(v6252)
  t630 = extract<23:16>(v6252)
  t631 = extract<15:8>(v6252)
  t632 = extract<31:0>(v6284)
  t633 = extract<63:56>(v6587)
  t634 = extract<55:48>(v6587)
  t635 = extract<47:40>(v6587)
  t636 = extract<39:32>(v6587)
  t637 = extract<31:24>(v6587)
  t638 = extract<23:16>(v6587)
  t639 = extract<15:8>(v6587)
  t640 = extract<63:56>(v6595)
  t641 = extract<55:48>(v6595)
  t642 = extract<47:40>(v6595)
  t643 = extract<39:32>(v6595)
  t644 = extract<31:24>(v6595)
  t645 = extract<23:16>(v6595)
  t646 = extract<15:8>(v6595)
  t647 = extract<63:56>(v6638)
  t648 = extract<55:48>(v6638)
  t649 = extract<47:40>(v6638)
  t650 = extract<39:32>(v6638)
  t651 = extract<31:24>(v6638)
  t652 = extract<23:16>(v6638)
  t653 = extract<15:8>(v6638)
  t654 = extract<63:56>(v6734)
  t655 = extract<55:48>(v6734)
  t656 = extract<47:40>(v6734)
  t657 = extract<39:32>(v6734)
  t658 = extract<31:24>(v6734)
  t659 = extract<23:16>(v6734)
  t660 = extract<15:8>(v6734)
  t661 = extract<63:56>(v6771)
  t662 = extract<55:48>(v6771)
  t663 = extract<47:40>(v6771)
  t664 = extract<39:32>(v6771)
  t665 = extract<31:24>(v6771)
  t666 = extract<23:16>(v6771)
  t667 = extract<15:8>(v6771)
  t668 = extract<63:56>(v6820)
  t669 = extract<55:48>(v6820)
  t670 = extract<47:40>(v6820)
  t671 = extract<39:32>(v6820)
  t672 = extract<31:24>(v6820)
  t673 = extract<23:16>(v6820)
  t674 = extract<15:8>(v6820)
  t675 = extract<63:56>(v6869)
  t676 = extract<55:48>(v6869)
  t677 = extract<47:40>(v6869)
  t678 = extract<39:32>(v6869)
  t679 = extract<31:24>(v6869)
  t680 = extract<23:16>(v6869)
  t681 = extract<15:8>(v6869)
  t682 = extract<63:56>(v6904)
  t683 = extract<55:48>(v6904)
  t684 = extract<47:40>(v6904)
  t685 = extract<39:32>(v6904)
  t686 = extract<31:24>(v6904)
  t687 = extract<23:16>(v6904)
  t688 = extract<15:8>(v6904)
  t689 = extract<63:56>(v6937)
  t690 = extract<55:48>(v6937)
  t691 = extract<47:40>(v6937)
  t692 = extract<39:32>(v6937)
  t693 = extract<31:24>(v6937)
  t694 = extract<23:16>(v6937)
  t695 = extract<15:8>(v6937)
  t696 = extract<63:56>(v6952)
  t697 = extract<55:48>(v6952)
  t698 = extract<47:40>(v6952)
  t699 = extract<39:32>(v6952)
  t700 = extract<31:24>(v6952)
  t701 = extract<23:16>(v6952)
  t702 = extract<15:8>(v6952)
  t703 = extract<63:56>(v7140)
  t704 = extract<55:48>(v7140)
  t705 = extract<47:40>(v7140)
  t706 = extract<39:32>(v7140)
  t707 = extract<31:24>(v7140)
  t708 = extract<23:16>(v7140)
  t709 = extract<15:8>(v7140)
  t710 = extract<63:56>(v7200)
  t711 = extract<55:48>(v7200)
  t712 = extract<47:40>(v7200)
  t713 = extract<39:32>(v7200)
  t714 = extract<31:24>(v7200)
  t715 = extract<23:16>(v7200)
  t716 = extract<15:8>(v7200)
  t717 = extract<63:56>(v7495)
  t718 = extract<55:48>(v7495)
  t719 = extract<47:40>(v7495)
  t720 = extract<39:32>(v7495)
  t721 = extract<31:24>(v7495)
  t722 = extract<23:16>(v7495)
  t723 = extract<15:8>(v7495)
  t724 = extract<63:56>(v7633)
  t725 = extract<55:48>(v7633)
  t726 = extract<47:40>(v7633)
  t727 = extract<39:32>(v7633)
  t728 = extract<31:24>(v7633)
  t729 = extract<23:16>(v7633)
  t730 = extract<15:8>(v7633)
  t731 = extract<63:56>(v7807)
  t732 = extract<55:48>(v7807)
  t733 = extract<47:40>(v7807)
  t734 = extract<39:32>(v7807)
  t735 = extract<31:24>(v7807)
  t736 = extract<23:16>(v7807)
  t737 = extract<15:8>(v7807)
  t738 = extract<63:56>(v7870)
  t739 = extract<55:48>(v7870)
  t740 = extract<47:40>(v7870)
  t741 = extract<39:32>(v7870)
  t742 = extract<31:24>(v7870)
  t743 = extract<23:16>(v7870)
  t744 = extract<15:8>(v7870)
  t745 = extract<63:56>(v8013)
  t746 = extract<55:48>(v8013)
  t747 = extract<47:40>(v8013)
  t748 = extract<39:32>(v8013)
  t749 = extract<31:24>(v8013)
  t750 = extract<23:16>(v8013)
  t751 = extract<15:8>(v8013)
  t752 = extract<63:56>(v8068)
  t753 = extract<55:48>(v8068)
  t754 = extract<47:40>(v8068)
  t755 = extract<39:32>(v8068)
  t756 = extract<31:24>(v8068)
  t757 = extract<23:16>(v8068)
  t758 = extract<15:8>(v8068)
  t759 = extract<63:56>(v8169)
  t760 = extract<55:48>(v8169)
  t761 = extract<47:40>(v8169)
  t762 = extract<39:32>(v8169)
  t763 = extract<31:24>(v8169)
  t764 = extract<23:16>(v8169)
  t765 = extract<15:8>(v8169)
  t766 = extract<63:56>(v8303)
  t767 = extract<55:48>(v8303)
  t768 = extract<47:40>(v8303)
  t769 = extract<39:32>(v8303)
  t770 = extract<31:24>(v8303)
  t771 = extract<23:16>(v8303)
  t772 = extract<15:8>(v8303)
  t773 = extract<63:56>(v8480)
  t774 = extract<55:48>(v8480)
  t775 = extract<47:40>(v8480)
  t776 = extract<39:32>(v8480)
  t777 = extract<31:24>(v8480)
  t778 = extract<23:16>(v8480)
  t779 = extract<15:8>(v8480)
  t780 = extract<63:56>(v8484)
  t781 = extract<55:48>(v8484)
  t782 = extract<47:40>(v8484)
  t783 = extract<39:32>(v8484)
  t784 = extract<31:24>(v8484)
  t785 = extract<23:16>(v8484)
  t786 = extract<15:8>(v8484)
  t787 = extract<63:56>(v8504)
  t788 = extract<55:48>(v8504)
  t789 = extract<47:40>(v8504)
  t790 = extract<39:32>(v8504)
  t791 = extract<31:24>(v8504)
  t792 = extract<23:16>(v8504)
  t793 = extract<15:8>(v8504)
  t794 = extract<63:56>(v8500)
  t795 = extract<55:48>(v8500)
  t796 = extract<47:40>(v8500)
  t797 = extract<39:32>(v8500)
  t798 = extract<31:24>(v8500)
  t799 = extract<23:16>(v8500)
  t800 = extract<15:8>(v8500)
  t801 = extract<63:56>(v8458)
  t802 = extract<55:48>(v8458)
  t803 = extract<47:40>(v8458)
  t804 = extract<39:32>(v8458)
  t805 = extract<31:24>(v8458)
  t806 = extract<23:16>(v8458)
  t807 = extract<15:8>(v8458)
  t808 = extract<63:56>(v8514)
  t809 = extract<55:48>(v8514)
  t810 = extract<47:40>(v8514)
  t811 = extract<39:32>(v8514)
  t812 = extract<31:24>(v8514)
  t813 = extract<23:16>(v8514)
  t814 = extract<15:8>(v8514)
  t815 = extract<63:56>(v8492)
  t816 = extract<55:48>(v8492)
  t817 = extract<47:40>(v8492)
  t818 = extract<39:32>(v8492)
  t819 = extract<31:24>(v8492)
  t820 = extract<23:16>(v8492)
  t821 = extract<15:8>(v8492)
  t822 = extract<63:56>(v8474)
  t823 = extract<55:48>(v8474)
  t824 = extract<47:40>(v8474)
  t825 = extract<39:32>(v8474)
  t826 = extract<31:24>(v8474)
  t827 = extract<23:16>(v8474)
  t828 = extract<15:8>(v8474)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801f40b8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180fe67d7: mov rbp, rsp
    rbp = v2770;

    // 0x180fe67e1: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180fe67ed: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180fe682c: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x180fe6855: imul rcx, rsi
    rcx = v2898;

    // 0x180fe6859: mov r13, rsi
    r13 = v2863;

    // 0x180fe6889: mov rdi, r11
    rdi = v2865;

    // 0x180fe688c: xor rdi, rsi
    rdi = v2969;

    // 0x180fe689c: mov rax, rdi
    rax = v2980;

    // 0x180fe68a4: mov rdx, rdi
    rdx = v2980;

    // 0x180fe68ba: mov r9, r11
    r9 = v2865;

    // 0x180fe68bd: xor r9, r8
    r9 = v3030;

    // 0x180fe68c4: mov rax, r9
    rax = v3041;

    // 0x180fe68cc: xor rdx, rdi
    rdx = v2980;

    // 0x180fe68d3: mov rsi, r9
    rsi = v3041;

    // 0x180fe68df: xor rsi, r9
    rsi = v3041;

    // 0x180fe68e9: mov r8, rsi
    r8 = v3092;

    // 0x180fe6912: mov rsi, r11
    rsi = v2865;

    // 0x180fe6915: xor rsi, rdx
    rsi = v3133;

    // 0x180fe691c: mov rax, rsi
    rax = v3155;

    // 0x180fe692a: mov rdi, rsi
    rdi = v3155;

    // 0x180fe693d: mov rax, r8
    rax = v3103;

    // 0x180fe695c: mov r14, rdx
    r14 = v3240;

    // 0x180fe696d: mov rdi, r11
    rdi = v2865;

    // 0x180fe6970: xor rdi, rsi
    rdi = v3255;

    // 0x180fe6977: mov rdx, rdi
    rdx = v3266;

    // 0x180fe697f: mov r8, rdi
    r8 = v3266;

    // 0x180fe6998: mov rdx, rcx
    rdx = v3312;

    // 0x180fe69cd: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180fe69e3: imul rcx, rax
    rcx = t1;

    // 0x180fe69ea: mov r15, r10
    r15 = v2805;

    // 0x180fe69fd: mov rdi, rcx
    rdi = v3396;

    // 0x180fe6a00: mov r9, rcx
    r9 = v3396;

    // 0x180fe6a03: xor rdi, rsi
    rdi = t2;

    // 0x180fe6a06: imul rdi, rsi
    rdi = t3;

    // 0x180fe6a0a: mov rdx, rdi
    rdx = v3432;

    // 0x180fe6a0f: shr rdx, cl
    rdx = t4;

    // 0x180fe6a12: mov rax, rdi
    rax = v3432;

    // 0x180fe6a15: shr rax, 0x20
    rax = t5;

    // 0x180fe6a19: mov ecx, edx
    rcx = t6;

    // 0x180fe6a1b: shr rax, cl
    rax = t7;

    // 0x180fe6a28: mov r10, r9
    r10 = v3423;

    // 0x180fe6a2b: xor r10, r8
    r10 = t8;

    // 0x180fe6a2e: imul r10, r8
    r10 = t9;

    // 0x180fe6a32: mov rdx, r10
    rdx = v3477;

    // 0x180fe6a37: shr rdx, cl
    rdx = t10;

    // 0x180fe6a3a: xor rax, rdi
    rax = t11;

    // 0x180fe6a3d: imul rax, rsi
    rax = t12;

    // 0x180fe6a41: mov rdi, r10
    rdi = v3477;

    // 0x180fe6a44: shr rdi, 0x20
    rdi = t13;

    // 0x180fe6a48: mov ecx, edx
    rcx = t14;

    // 0x180fe6a4a: shr rdi, cl
    rdi = t15;

    // 0x180fe6a4d: xor rdi, r10
    rdi = t16;

    // 0x180fe6a50: imul rdi, r8
    rdi = t17;

    // 0x180fe6a54: xor rdi, rax
    rdi = t18;

    // 0x180fe6a63: xor rsi, rdi
    rsi = t19;

    // 0x180fe6a66: setne cl
    rcx = t20;

    // 0x180fe6a77: mov r8, r9
    r8 = v3423;

    // 0x180fe6a81: xor r8, rdi
    r8 = t21;

    // 0x180fe6a84: imul r8, rdi
    r8 = t22;

    // 0x180fe6a88: mov rdx, r8
    rdx = v3591;

    // 0x180fe6a93: shr rdx, cl
    rdx = t23;

    // 0x180fe6a96: mov r10, r8
    r10 = v3591;

    // 0x180fe6a99: shr r10, 0x20
    r10 = t24;

    // 0x180fe6a9d: mov ecx, edx
    rcx = t25;

    // 0x180fe6a9f: shr r10, cl
    r10 = t26;

    // 0x180fe6aa2: xor r10, r8
    r10 = t27;

    // 0x180fe6aa5: imul r10, rdi
    r10 = t28;

    // 0x180fe6ab0: xor r10, rax
    r10 = t29;

    // 0x180fe6abf: xor rcx, r10
    rcx = t30;

    // 0x180fe6ac2: setne dl
    rdx = t31;

    // 0x180fe6acc: or rcx, rsi
    rcx = t32;

    // 0x180fe6acf: sete r10b
    r10 = t33;

    // 0x180fe6add: mov rdi, r9
    rdi = v3423;

    // 0x180fe6ae0: xor rdi, rsi
    rdi = t34;

    // 0x180fe6ae3: imul rdi, rsi
    rdi = t35;

    // 0x180fe6ae7: mov rdx, rdi
    rdx = v3714;

    // 0x180fe6aec: shr rdx, cl
    rdx = t36;

    // 0x180fe6aef: mov r14, rdi
    r14 = v3714;

    // 0x180fe6af2: shr r14, 0x20
    r14 = t37;

    // 0x180fe6af6: mov ecx, edx
    rcx = t38;

    // 0x180fe6af8: shr r14, cl
    r14 = t39;

    // 0x180fe6afb: xor r14, rdi
    r14 = t40;

    // 0x180fe6afe: imul r14, rsi
    r14 = t41;

    // 0x180fe6b02: xor r14, rax
    r14 = t42;

    // 0x180fe6b16: setne dl
    rdx = t43;

    // 0x180fe6b20: sete al
    rax = t44;

    // 0x180fe6b23: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180fe6b35: mov rdi, rcx
    rdi = v3805;

    // 0x180fe6b38: mov r11, rcx
    r11 = v3805;

    // 0x180fe6b3b: xor rdi, rsi
    rdi = t45;

    // 0x180fe6b3e: imul rdi, rsi
    rdi = t46;

    // 0x180fe6b4d: mov rdx, rdi
    rdx = v3820;

    // 0x180fe6b53: shr rdx, cl
    rdx = t47;

    // 0x180fe6b56: mov r8, rdi
    r8 = v3820;

    // 0x180fe6b59: shr r8, 0x20
    r8 = t48;

    // 0x180fe6b5d: mov ecx, edx
    rcx = t49;

    // 0x180fe6b5f: shr r8, cl
    r8 = t50;

    // 0x180fe6b62: and eax, r10d
    rax = t51;

    // 0x180fe6b69: xor r8, rdi
    r8 = t52;

    // 0x180fe6b76: mov r10, r11
    r10 = v3811;

    // 0x180fe6b79: xor r10, rdi
    r10 = t53;

    // 0x180fe6b7c: imul r10, rdi
    r10 = t54;

    // 0x180fe6b80: mov rdx, r10
    rdx = v3908;

    // 0x180fe6b86: shr rdx, cl
    rdx = t55;

    // 0x180fe6b89: imul r8, rsi
    r8 = t56;

    // 0x180fe6b8d: mov rsi, r10
    rsi = v3908;

    // 0x180fe6b90: shr rsi, 0x20
    rsi = t57;

    // 0x180fe6b94: mov ecx, edx
    rcx = t58;

    // 0x180fe6b96: shr rsi, cl
    rsi = t59;

    // 0x180fe6b99: xor rsi, r10
    rsi = t60;

    // 0x180fe6b9c: imul rsi, rdi
    rsi = t61;

    // 0x180fe6ba3: mov r10, r15
    r10 = v3402;

    // 0x180fe6ba6: mov r9, r13
    r9 = v2910;

    // 0x180fe6bb7: xor rsi, r8
    rsi = t62;

    // 0x180fe6bc7: sete bl
    rbx = t63;

    // 0x180fe6bd7: mov rdi, r11
    rdi = v3811;

    // 0x180fe6be1: xor rdi, rsi
    rdi = t64;

    // 0x180fe6be4: imul rdi, rsi
    rdi = t65;

    // 0x180fe6be8: mov rdx, rdi
    rdx = v4037;

    // 0x180fe6bf8: shr rdx, cl
    rdx = t66;

    // 0x180fe6bfb: mov r14, rdi
    r14 = v4037;

    // 0x180fe6bfe: shr r14, 0x20
    r14 = t67;

    // 0x180fe6c02: mov ecx, edx
    rcx = t68;

    // 0x180fe6c04: shr r14, cl
    r14 = t69;

    // 0x180fe6c07: xor r14, rdi
    r14 = t70;

    // 0x180fe6c0a: imul r14, rsi
    r14 = t71;

    // 0x180fe6c0e: xor r14, r8
    r14 = t72;

    // 0x180fe6c28: sete r13b
    r13 = t73;

    // 0x180fe6c36: mov rdi, r11
    rdi = v3811;

    // 0x180fe6c39: xor rdi, rsi
    rdi = t74;

    // 0x180fe6c3c: imul rdi, rsi
    rdi = t75;

    // 0x180fe6c40: mov rdx, rdi
    rdx = v4136;

    // 0x180fe6c45: shr rdx, cl
    rdx = t76;

    // 0x180fe6c48: mov r14, rdi
    r14 = v4136;

    // 0x180fe6c4b: shr r14, 0x20
    r14 = t77;

    // 0x180fe6c4f: mov ecx, edx
    rcx = t78;

    // 0x180fe6c51: shr r14, cl
    r14 = t79;

    // 0x180fe6c54: xor r14, rdi
    r14 = t80;

    // 0x180fe6c57: imul r14, rsi
    r14 = t81;

    // 0x180fe6c5b: mov rax, r12
    rax = v2673;

    // 0x180fe6c62: mov r12d, ebx
    r12 = t82;

    // 0x180fe6c65: and r12b, r13b
    r12 = t83;

    // 0x180fe6c68: and r12b, r9b
    r12 = t84;

    // 0x180fe6c6b: xor r14, r8
    r14 = t85;

    // 0x180fe6c7e: sete r15b
    r15 = t86;

    // 0x180fe6c82: mov r8, qword ptr [rax + 0x120]
    r8 = v2058;

    // 0x180fe6c93: mov rdi, r8
    rdi = v4237;

    // 0x180fe6c96: xor rdi, r9
    rdi = t87;

    // 0x180fe6c99: imul rdi, r9
    rdi = t88;

    // 0x180fe6c9d: mov rbx, r10
    rbx = v3959;

    // 0x180fe6cab: mov rdx, rdi
    rdx = v4250;

    // 0x180fe6cb1: shr rdx, cl
    rdx = t89;

    // 0x180fe6cb4: mov r10, rdi
    r10 = v4250;

    // 0x180fe6cb7: shr r10, 0x20
    r10 = t90;

    // 0x180fe6cbb: mov ecx, edx
    rcx = t91;

    // 0x180fe6cbd: shr r10, cl
    r10 = t92;

    // 0x180fe6cca: mov rdx, r8
    rdx = v4237;

    // 0x180fe6ccd: xor rdx, rsi
    rdx = t93;

    // 0x180fe6cd0: imul rdx, rsi
    rdx = t94;

    // 0x180fe6cd4: mov rax, rdx
    rax = v4314;

    // 0x180fe6cda: shr rax, cl
    rax = t95;

    // 0x180fe6cdd: xor r10, rdi
    r10 = t96;

    // 0x180fe6ce0: imul r10, r9
    r10 = t97;

    // 0x180fe6ce4: mov rdi, rdx
    rdi = v4314;

    // 0x180fe6ce7: shr rdi, 0x20
    rdi = t98;

    // 0x180fe6ceb: mov ecx, eax
    rcx = t99;

    // 0x180fe6ced: shr rdi, cl
    rdi = t100;

    // 0x180fe6cf0: xor rdi, rdx
    rdi = t101;

    // 0x180fe6cf3: imul rdi, rsi
    rdi = t102;

    // 0x180fe6cf7: xor rdi, r10
    rdi = t103;

    // 0x180fe6cfa: mov r14, r10
    r14 = v4336;

    // 0x180fe6d07: mov rsi, r8
    rsi = v4237;

    // 0x180fe6d0a: mov r10, r8
    r10 = v4237;

    // 0x180fe6d14: xor rsi, rax
    rsi = t104;

    // 0x180fe6d17: imul rsi, rax
    rsi = t105;

    // 0x180fe6d1b: mov rdx, rsi
    rdx = v4403;

    // 0x180fe6d2b: shr rdx, cl
    rdx = t106;

    // 0x180fe6d38: xor r8, rdi
    r8 = t107;

    // 0x180fe6d3b: mov rdi, rsi
    rdi = v4403;

    // 0x180fe6d3e: shr rdi, 0x20
    rdi = t108;

    // 0x180fe6d42: mov ecx, edx
    rcx = t109;

    // 0x180fe6d44: shr rdi, cl
    rdi = t110;

    // 0x180fe6d47: xor rdi, rsi
    rdi = t111;

    // 0x180fe6d4a: imul rdi, rax
    rdi = t112;

    // 0x180fe6d4e: xor rdi, r14
    rdi = t113;

    // 0x180fe6d62: xor rax, rdi
    rax = t114;

    // 0x180fe6d65: movzx ecx, r12b
    rcx = t115;

    // 0x180fe6d69: and ecx, r15d
    rcx = t116;

    // 0x180fe6d73: mov r11, rbx
    r11 = v4254;

    // 0x180fe6d7c: or rax, r8
    rax = t117;

    // 0x180fe6d7f: sete sil
    rsi = t118;

    // 0x180fe6d8d: xor r10, rax
    r10 = t119;

    // 0x180fe6d90: imul r10, rax
    r10 = t120;

    // 0x180fe6d94: mov rdx, r10
    rdx = v4544;

    // 0x180fe6d9a: shr rdx, cl
    rdx = t121;

    // 0x180fe6d9d: mov r8, r10
    r8 = v4544;

    // 0x180fe6da0: shr r8, 0x20
    r8 = t122;

    // 0x180fe6da4: mov ecx, edx
    rcx = t123;

    // 0x180fe6da6: shr r8, cl
    r8 = t124;

    // 0x180fe6da9: xor r8, r10
    r8 = t125;

    // 0x180fe6dac: imul r8, rax
    r8 = t126;

    // 0x180fe6db0: and sil, bl
    rsi = t127;

    // 0x180fe6db3: xor r8, r14
    r8 = t128;

    // 0x180fe6dc8: sete cl
    rcx = t129;

    // 0x180fe6dcb: movzx eax, sil
    rax = t130;

    // 0x180fe6dcf: and ecx, eax
    rcx = t131;

    // 0x180fe6dd1: mov rdx, rcx
    rdx = v4622;

    // 0x180fe6dd4: mov r9, qword ptr [rbp - 0x30]
    r9 = v2910;

    // 0x180fe6ddb: mov r8, qword ptr [rbp - 0x38]
    r8 = v2956;

    // 0x180fe6de5: mov rsi, r11
    rsi = v4515;

    // 0x180fe6dea: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3556;

    // 0x180fe6dee: or rax, rbx
    rax = t132;

    // 0x180fe6df1: mov r14, qword ptr [rbp - 0x70]
    r14 = v3674;

    // 0x180fe6df5: mov rcx, r14
    rcx = v4669;

    // 0x180fe6df8: mov r11, qword ptr [rbp - 0x108]
    r11 = v3790;

    // 0x180fe6dff: or rcx, r11
    rcx = t133;

    // 0x180fe6e02: or rcx, rax
    rcx = t134;

    // 0x180fe6e05: and r15b, r9b
    r15 = t135;

    // 0x180fe6e08: and r15b, byte ptr [rbp - 0x10]
    r15 = t136;

    // 0x180fe6e0c: movzx eax, r15b
    rax = t137;

    // 0x180fe6e10: and r13d, eax
    r13 = t138;

    // 0x180fe6e13: mov r9, qword ptr [rbp - 0x18]
    r9 = v3240;

    // 0x180fe6e24: mov rdi, rdx
    rdi = v4629;

    // 0x180fe6e2e: or r13, rdx
    r13 = t139;

    // 0x180fe6e31: or r9, r13
    r9 = v4753;

    // 0x180fe6e34: or r9, rcx
    r9 = t140;

    // 0x180fe6e41: imul rcx, r9
    rcx = t141;

    // 0x180fe6e45: mov rax, r9
    rax = v4767;

    // 0x180fe6e52: mul rdx
    rax = t142;
    rdx = t143;

    // 0x180fe6e55: add rdx, rcx
    rdx = t144;

    // 0x180fe6e5a: mov r15, rsi
    r15 = v4651;

    // 0x180fe6e60: mov rsi, qword ptr [rbp - 8]
    rsi = v3349;

    // 0x180fe6e67: mov r13, r8
    r13 = v4640;

    // 0x180fe6e6a: mov r9, rsi
    r9 = v4810;

    // 0x180fe6e7b: mov r10, qword ptr [rbp - 0x28]
    r10 = v2792;

    // 0x180fe6e83: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2673;

    // 0x180fe6e87: add r8, qword ptr [rsi + 8]
    r8 = t145;

    // 0x180fe6e92: mov r8, rdi
    r8 = v4740;

    // 0x180fe6e95: or r8, qword ptr [rbp - 0x80]
    r8 = t146;

    // 0x180fe6eaf: or rcx, rdi
    rcx = v4881;

    // 0x180fe6eb9: or rcx, r8
    rcx = t147;

    // 0x180fe6eca: add rax, rdi
    rax = t148;

    // 0x180fe6ecd: mov r8, rax
    r8 = v4941;

    // 0x180fe6ee1: adc rax, rdx
    rax = t149;

    // 0x180fe6eeb: or rbx, r11
    rbx = t150;

    // 0x180fe6eee: or rbx, r14
    rbx = t151;

    // 0x180fe6ef1: or rbx, rcx
    rbx = t152;

    // 0x180fe6ef4: or rbx, r9
    rbx = v4997;

    // 0x180fe6f01: imul rax, rbx
    rax = t153;

    // 0x180fe6f0f: add rcx, rax
    rcx = t154;

    // 0x180fe6f12: imul rcx, qword ptr [rsi + 0x178]
    rcx = t155;

    // 0x180fe6f2b: imul rax, qword ptr [rbp - 0x60]
    rax = t156;

    // 0x180fe6f30: add rax, qword ptr [rsi + 0x50]
    rax = t157;

    // 0x180fe6f3b: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x180fe6f42: mov rax, qword ptr [rsi + 0x78]
    rax = v2048;

    // 0x180fe6f4a: mov rax, qword ptr [rsi + 0x80]
    rax = v2049;

    // 0x180fe6f63: mov rax, qword ptr [rsi + 0xc8]
    rax = v2051;

    // 0x180fe6f9e: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2920;

    // 0x180fe6fb6: mov rcx, r10
    rcx = v4834;

    // 0x180fe6fd7: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2865;

    // 0x180fe6ff3: mov rdx, rsi
    rdx = v5209;

    // 0x180fe7004: mov r8, rdx
    r8 = v5272;

    // 0x180fe700b: or r8, rcx
    r8 = v5239;

    // 0x180fe700e: mov rcx, rsi
    rcx = v5209;

    // 0x180fe7036: or rsi, rax
    rsi = v5331;

    // 0x180fe7039: mov r8, r9
    r8 = v5177;

    // 0x180fe703f: imul r8, qword ptr [rbp - 0x30]
    r8 = v5356;

    // 0x180fe707d: add rcx, rax
    rcx = v5428;

    // 0x180fe717b: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4799;

    // 0x180fe7185: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2869;

    // 0x180fe71ba: add rcx, rdx
    rcx = v5903;

    // 0x180fe71cb: imul rdx, qword ptr [rbp - 0x50]
    rdx = t158;

    // 0x180fe71da: add rdx, qword ptr [rax + rcx]
    rdx = v5923;

    // 0x180fe71ef: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3423;

    // 0x180fe71f6: xor rsi, rax
    rsi = t159;

    // 0x180fe71f9: imul rsi, rax
    rsi = t160;

    // 0x180fe71fd: mov rdx, rsi
    rdx = v5959;

    // 0x180fe7206: shr rdx, cl
    rdx = t161;

    // 0x180fe7209: mov rbx, rsi
    rbx = v5959;

    // 0x180fe720c: mov r9, rsi
    r9 = v5959;

    // 0x180fe720f: shr rbx, 0x20
    rbx = t162;

    // 0x180fe7213: mov ecx, edx
    rcx = t163;

    // 0x180fe7215: shr rbx, cl
    rbx = t164;

    // 0x180fe7218: mov rcx, qword ptr [rbp - 8]
    rcx = v5461;

    // 0x180fe721f: mov r8, qword ptr [rbp - 0x68]
    r8 = v2833;

    // 0x180fe7223: or r8, rcx
    r8 = v5997;

    // 0x180fe722a: mov r11, qword ptr [rbp - 0x10]
    r11 = v4881;

    // 0x180fe722e: or r8, r11
    r8 = v6024;

    // 0x180fe7231: or r8, qword ptr [rbp - 0x20]
    r8 = v6026;

    // 0x180fe7235: or r8, qword ptr [rbp - 0x18]
    r8 = v6033;

    // 0x180fe7239: or r8, qword ptr [rbp - 0x90]
    r8 = t165;

    // 0x180fe724a: imul rcx, r8
    rcx = t166;

    // 0x180fe7258: add rdx, rcx
    rdx = t167;

    // 0x180fe725b: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3811;

    // 0x180fe7262: imul rdx, rsi
    rdx = t168;

    // 0x180fe7277: xor rsi, rdi
    rsi = t169;

    // 0x180fe727a: imul rsi, rdi
    rsi = t170;

    // 0x180fe727e: mov rdx, rsi
    rdx = v6096;

    // 0x180fe7281: mov cl, byte ptr [rbp - 0xe8]
    rcx = t171;

    // 0x180fe7287: shr rdx, cl
    rdx = t172;

    // 0x180fe728a: xor rbx, r9
    rbx = t173;

    // 0x180fe728d: imul rbx, rax
    rbx = t174;

    // 0x180fe7291: mov r13, rsi
    r13 = v6096;

    // 0x180fe7294: shr r13, 0x20
    r13 = t175;

    // 0x180fe7298: mov ecx, edx
    rcx = t176;

    // 0x180fe729a: shr r13, cl
    r13 = t177;

    // 0x180fe729d: xor rbx, qword ptr [rbp - 0xf8]
    rbx = t178;

    // 0x180fe72a4: xor r13, rsi
    r13 = t179;

    // 0x180fe72a7: imul r13, rdi
    r13 = t180;

    // 0x180fe72ab: xor r13, qword ptr [rbp - 0xd8]
    r13 = t181;

    // 0x180fe72bc: add rcx, rbx
    rcx = t182;

    // 0x180fe72bf: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3872;

    // 0x180fe72c3: imul rcx, rdx
    rcx = t183;

    // 0x180fe72d1: sub rax, rcx
    rax = t184;

    // 0x180fe72d4: imul rax, qword ptr [rbp - 0x88]
    rax = v6184;

    // 0x180fe72dc: add rax, rcx
    rax = t185;

    // 0x180fe72df: mov rdi, r13
    rdi = v6159;

    // 0x180fe72e2: sub rdi, rax
    rdi = t186;

    // 0x180fe72ef: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4237;

    // 0x180fe72f6: imul rcx, r9
    rcx = t187;

    // 0x180fe7301: mov rcx, rdx
    rcx = v6176;

    // 0x180fe7304: imul rcx, r9
    rcx = t188;

    // 0x180fe7319: imul rcx, r9
    rcx = t189;

    // 0x180fe732e: xor r9, r10
    r9 = t190;

    // 0x180fe7331: imul r9, r10
    r9 = t191;

    // 0x180fe7335: mov rdx, r9
    rdx = v6276;

    // 0x180fe7338: mov cl, byte ptr [rbp - 0xd0]
    rcx = t192;

    // 0x180fe733e: shr rdx, cl
    rdx = t193;

    // 0x180fe734b: add rsi, rdi
    rsi = t194;

    // 0x180fe734e: mov rdi, r9
    rdi = v6276;

    // 0x180fe7351: shr rdi, 0x20
    rdi = t195;

    // 0x180fe7355: mov ecx, edx
    rcx = t196;

    // 0x180fe7357: shr rdi, cl
    rdi = t197;

    // 0x180fe735a: imul rsi, qword ptr [rbp - 0x80]
    rsi = t198;

    // 0x180fe735f: add rsi, rax
    rsi = t199;

    // 0x180fe7362: xor rdi, r9
    rdi = t200;

    // 0x180fe7365: imul rdi, r10
    rdi = t201;

    // 0x180fe7369: xor rdi, qword ptr [rbp - 0xc8]
    rdi = t202;

    // 0x180fe737a: sub r9, rsi
    r9 = t203;

    // 0x180fe737d: imul r9, r11
    r9 = v6352;

    // 0x180fe7381: mov rax, rdi
    rax = v6343;

    // 0x180fe7384: sub rax, rsi
    rax = t204;

    // 0x180fe7387: sub rax, r9
    rax = t205;

    // 0x180fe7394: mov r12, qword ptr [rbp - 0x48]
    r12 = v2865;

    // 0x180fe7398: xor r12, r14
    r12 = v6382;

    // 0x180fe739f: mov rdx, r12
    rdx = v6393;

    // 0x180fe73a2: mov cl, byte ptr [rbp - 0x118]
    rcx = t206;

    // 0x180fe73b5: add r10, rax
    r10 = t207;

    // 0x180fe73b8: mov r11, r12
    r11 = v6393;

    // 0x180fe73c4: xor r11, r12
    r11 = v6393;

    // 0x180fe73d2: mov r15, qword ptr [rbp - 0x98]
    r15 = v4629;

    // 0x180fe73d9: imul r10, r15
    r10 = t208;

    // 0x180fe73dd: lea rcx, [r9 + r10]
    rcx = t209;

    // 0x180fe73e1: add rcx, rsi
    rcx = t210;

    // 0x180fe73ee: mov r14, qword ptr [rbp - 0x40]
    r14 = v5067;

    // 0x180fe73ff: sub r11, rsi
    r11 = t211;

    // 0x180fe7402: sub r11, r9
    r11 = t212;

    // 0x180fe7405: sub r11, r10
    r11 = t213;

    // 0x180fe7412: sub rax, rcx
    rax = t214;

    // 0x180fe741a: sub r11, rax
    r11 = v6517;

    // 0x180fe7427: add rdx, r11
    rdx = t215;

    // 0x180fe742a: add rcx, r14
    rcx = t216;

    // 0x180fe742d: add rcx, rax
    rcx = v6557;

    // 0x180fe743a: add rax, rcx
    rax = t217;

    // 0x180fe7442: add rax, rdx
    rax = v6575;

    // 0x180fe7445: mov rsi, rax
    rsi = v6587;

    // 0x180fe7459: add rax, qword ptr [rbp - 0xf0]
    rax = t218;

    // 0x180fe7460: imul rax, r8
    rax = t219;

    // 0x180fe7480: add rdx, rax
    rdx = t220;

    // 0x180fe7483: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x180fe7498: mov r14, qword ptr [rbp - 0x120]
    r14 = v3381;

    // 0x180fe749f: imul rcx, r14
    rcx = t221;

    // 0x180fe74a3: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3872;

    // 0x180fe74a7: mov rdx, rsi
    rdx = v6678;

    // 0x180fe74aa: imul rdx, r14
    rdx = t222;

    // 0x180fe74b8: imul rax, rdx
    rax = t223;

    // 0x180fe74bc: add rax, rcx
    rax = t224;

    // 0x180fe74c9: imul rcx, rdx
    rcx = t225;

    // 0x180fe74d7: add r12, rbx
    r12 = t226;

    // 0x180fe74da: imul r12, rsi
    r12 = t227;

    // 0x180fe74de: mov r8, rsi
    r8 = v6678;

    // 0x180fe74eb: sub rsi, r12
    rsi = t228;

    // 0x180fe74ee: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3974;

    // 0x180fe74f5: imul rsi, rdx
    rsi = v6724;

    // 0x180fe7500: lea r9, [r12 + rsi]
    r9 = t229;

    // 0x180fe7504: sub r13, r9
    r13 = t230;

    // 0x180fe7511: add r10, r13
    r10 = t231;

    // 0x180fe7514: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4495;

    // 0x180fe7518: imul r10, rbx
    r10 = t232;

    // 0x180fe7520: sub rdi, r9
    rdi = t233;

    // 0x180fe7523: sub rdi, r10
    rdi = t234;

    // 0x180fe7530: add r11, rdi
    r11 = t235;

    // 0x180fe753d: imul r10, r8
    r10 = t236;

    // 0x180fe7541: mov r8, r15
    r8 = v6454;

    // 0x180fe7544: imul r11, r15
    r11 = t237;

    // 0x180fe7556: add r15, r10
    r15 = t238;

    // 0x180fe7559: imul r15, rdx
    r15 = v6837;

    // 0x180fe755d: mov r13, rdx
    r13 = v6732;

    // 0x180fe7560: sub r10, r15
    r10 = t239;

    // 0x180fe756d: add rdx, r10
    rdx = t240;

    // 0x180fe7570: imul rdx, rbx
    rdx = t241;

    // 0x180fe757b: sub r10, rdx
    r10 = t242;

    // 0x180fe7588: add rdx, r10
    rdx = t243;

    // 0x180fe758b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4881;

    // 0x180fe758f: imul rdx, rsi
    rdx = v6894;

    // 0x180fe759a: sub r10, rdx
    r10 = t244;

    // 0x180fe75a7: add r11, r10
    r11 = t245;

    // 0x180fe75aa: imul r11, r8
    r11 = t246;

    // 0x180fe75b2: or r8, rsi
    r8 = t247;

    // 0x180fe75ca: mov rdi, r14
    rdi = v6672;

    // 0x180fe75cd: imul rsi, r14
    rsi = t248;

    // 0x180fe75d1: imul rdi, rdx
    rdi = t249;

    // 0x180fe75d5: add rsi, rcx
    rsi = t250;

    // 0x180fe75d8: add rdi, rcx
    rdi = t251;

    // 0x180fe75db: mov rdx, rdi
    rdx = v6992;

    // 0x180fe75de: mov r11, rbx
    r11 = v6769;

    // 0x180fe75e1: mov r14, rbx
    r14 = v6769;

    // 0x180fe75e4: or r11, r13
    r11 = t252;

    // 0x180fe75e7: mov rcx, rsi
    rcx = v6984;

    // 0x180fe75ea: imul rcx, r11
    rcx = t253;

    // 0x180fe75f8: mov r13, qword ptr [rbp - 0x128]
    r13 = v4799;

    // 0x180fe7606: add rdi, rdx
    rdi = t254;

    // 0x180fe7609: sub rdi, rcx
    rdi = t255;

    // 0x180fe7616: add rbx, rdi
    rbx = t256;

    // 0x180fe7619: imul rbx, r8
    rbx = t257;

    // 0x180fe761d: lea rdi, [rcx + rbx]
    rdi = t258;

    // 0x180fe7621: add rax, rdi
    rax = t259;

    // 0x180fe7624: sub rsi, rdi
    rsi = t260;

    // 0x180fe7639: add rdi, rdx
    rdi = v7000;

    // 0x180fe763c: sub rdi, rcx
    rdi = t261;

    // 0x180fe763f: sub rdi, rbx
    rdi = t262;

    // 0x180fe7647: add rax, rsi
    rax = v7070;

    // 0x180fe764a: sub rdi, rsi
    rdi = v7108;

    // 0x180fe7652: add rdi, rax
    rdi = v7120;

    // 0x180fe7655: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x180fe765d: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6006;

    // 0x180fe7661: or rdx, r14
    rdx = v7004;

    // 0x180fe7672: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5080;

    // 0x180fe7676: imul rsi, rcx
    rsi = t263;

    // 0x180fe767a: imul rdx, rcx
    rdx = t264;

    // 0x180fe767e: mov rcx, rdx
    rcx = v7180;

    // 0x180fe768b: imul rcx, rdi
    rcx = t265;

    // 0x180fe768f: add rcx, rsi
    rcx = t266;

    // 0x180fe7692: imul rdx, rax
    rdx = t267;

    // 0x180fe769a: mov rax, qword ptr [rbp - 0x58]
    rax = v4921;

    // 0x180fe769e: mov rdi, rax
    rdi = v7215;

    // 0x180fe76a1: or rdi, qword ptr [rbp - 0x60]
    rdi = t268;

    // 0x180fe76a5: mov r8, rdi
    r8 = v7219;

    // 0x180fe76a8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5106;

    // 0x180fe76e1: add r8, rsi
    r8 = v7253;

    // 0x180fe76f2: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2865;

    // 0x180fe7720: add rbx, r14
    rbx = v7298;

    // 0x180fe7723: mov r14, rbx
    r14 = v7311;

    // 0x180fe7745: add rbx, rdi
    rbx = v7349;

    // 0x180fe7748: mov r14, qword ptr [rbp - 0x40]
    r14 = v5067;

    // 0x180fe774c: add r9, r14
    r9 = t269;

    // 0x180fe774f: add r9, qword ptr [rbp - 0x38]
    r9 = t270;

    // 0x180fe7753: add r9, qword ptr [rbp - 8]
    r9 = t271;

    // 0x180fe7761: sub rsi, r9
    rsi = t272;

    // 0x180fe7764: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4894;

    // 0x180fe7770: add r9, rsi
    r9 = v7383;

    // 0x180fe777d: sub rsi, r9
    rsi = t273;

    // 0x180fe7780: mov r9, rsi
    r9 = v7428;

    // 0x180fe7783: sub r10, qword ptr [rbp - 0x30]
    r10 = t274;

    // 0x180fe7791: add rsi, r10
    rsi = t275;

    // 0x180fe779c: sub r10, rsi
    r10 = v7438;

    // 0x180fe77a9: add rsi, r10
    rsi = t276;

    // 0x180fe77ac: mov r10, qword ptr [rbp - 0x18]
    r10 = v4810;

    // 0x180fe77b4: or rax, r10
    rax = v7215;

    // 0x180fe77ed: or r10, rdx
    r10 = v7401;

    // 0x180fe77f0: mov rax, qword ptr [rbp - 0x50]
    rax = v5080;

    // 0x180fe77fe: imul rax, rdx
    rax = t277;

    // 0x180fe7802: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5929;

    // 0x180fe7809: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7200;

    // 0x180fe780d: add rdx, rsi
    rdx = t278;

    // 0x180fe7810: add rax, rsi
    rax = t279;

    // 0x180fe7813: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6952;

    // 0x180fe781a: imul rdx, rdi
    rdx = t280;

    // 0x180fe781e: add rcx, rdx
    rcx = t281;

    // 0x180fe7821: sub rax, rdx
    rax = t282;

    // 0x180fe7828: add rax, rcx
    rax = v7613;

    // 0x180fe782b: mov r13, qword ptr [rbp - 0x78]
    r13 = v2673;

    // 0x180fe783d: mov rsi, qword ptr [rbp - 0x130]
    rsi = v5093;

    // 0x180fe7844: imul rcx, rsi
    rcx = t283;

    // 0x180fe7848: mov rax, qword ptr [rbp - 0x88]
    rax = v3974;

    // 0x180fe784f: imul rax, rsi
    rax = v7656;

    // 0x180fe785d: imul rdx, rax
    rdx = t284;

    // 0x180fe7861: add rdx, rcx
    rdx = t285;

    // 0x180fe786e: imul rcx, rax
    rcx = t286;

    // 0x180fe7880: imul rax, rsi
    rax = t287;

    // 0x180fe7884: imul rsi, r9
    rsi = t288;

    // 0x180fe7892: mov r14, qword ptr [rbp - 0x128]
    r14 = v4799;

    // 0x180fe78a0: add r9, rsi
    r9 = t289;

    // 0x180fe78a3: add rax, rcx
    rax = t290;

    // 0x180fe78a6: add r9, rcx
    r9 = t291;

    // 0x180fe78a9: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4495;

    // 0x180fe78ad: imul rsi, rax
    rsi = t292;

    // 0x180fe78b1: sub r9, rsi
    r9 = t293;

    // 0x180fe78be: add rcx, r9
    rcx = t294;

    // 0x180fe78c1: add rdx, rsi
    rdx = t295;

    // 0x180fe78c4: sub rax, rsi
    rax = t296;

    // 0x180fe78c7: imul rcx, rdi
    rcx = t297;

    // 0x180fe78cb: add rdx, rcx
    rdx = t298;

    // 0x180fe78ce: sub rax, rcx
    rax = t299;

    // 0x180fe78d5: add rax, rdx
    rax = v7787;

    // 0x180fe78d8: mov r9, r13
    r9 = v7641;

    // 0x180fe78f4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7236;

    // 0x180fe78fb: add rcx, rax
    rcx = v7837;

    // 0x180fe78fe: add r8, rcx
    r8 = v7843;

    // 0x180fe7908: mov rax, qword ptr [rbp - 0xa8]
    rax = v6072;

    // 0x180fe7916: mov r13, qword ptr [rbp - 0x60]
    r13 = v3872;

    // 0x180fe791a: or r11, r13
    r11 = t300;

    // 0x180fe792b: mov r8, qword ptr [rbp - 0x138]
    r8 = v5119;

    // 0x180fe7932: imul rcx, r8
    rcx = t301;

    // 0x180fe7936: imul r11, r8
    r11 = t302;

    // 0x180fe7944: mov rsi, r11
    rsi = v7902;

    // 0x180fe7947: imul rsi, rdx
    rsi = t303;

    // 0x180fe794b: add rsi, rcx
    rsi = t304;

    // 0x180fe795b: imul r11, rax
    r11 = t305;

    // 0x180fe7967: imul rax, r8
    rax = t306;

    // 0x180fe796b: add rcx, rax
    rcx = t307;

    // 0x180fe7978: add rax, rcx
    rax = t308;

    // 0x180fe797b: add rax, r11
    rax = t309;

    // 0x180fe797e: imul rax, rdi
    rax = t310;

    // 0x180fe7982: mov rcx, r8
    rcx = v7896;

    // 0x180fe7985: imul rcx, rdx
    rcx = t311;

    // 0x180fe7989: add rcx, r11
    rcx = t312;

    // 0x180fe798c: add rsi, rax
    rsi = t313;

    // 0x180fe798f: sub rcx, rax
    rcx = t314;

    // 0x180fe7996: add rcx, rsi
    rcx = v7993;

    // 0x180fe79aa: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6235;

    // 0x180fe79b1: imul rax, rdx
    rax = t315;

    // 0x180fe79b5: add rax, qword ptr [rbp - 0xf8]
    rax = t316;

    // 0x180fe79c6: imul rcx, rdx
    rcx = t317;

    // 0x180fe79ca: add rcx, qword ptr [rbp - 0xe0]
    rcx = t318;

    // 0x180fe79d1: mov r8, qword ptr [rbp - 0x58]
    r8 = v7495;

    // 0x180fe79d5: imul rcx, r8
    rcx = t319;

    // 0x180fe79d9: add rcx, rax
    rcx = t320;

    // 0x180fe79e3: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4964;

    // 0x180fe79ea: mov rdx, qword ptr [rbp - 0x148]
    rdx = v5132;

    // 0x180fe79f5: mov rax, qword ptr [rbp - 0x140]
    rax = v4941;

    // 0x180fe79ff: add rdx, rcx
    rdx = v8091;

    // 0x180fe7a02: add rdx, qword ptr [rbp - 0x100]
    rdx = v5222;

    // 0x180fe7a17: mov rax, qword ptr [rbp - 0xc0]
    rax = v7328;

    // 0x180fe7a1e: add rax, qword ptr [rbp - 0xc8]
    rax = v7277;

    // 0x180fe7a25: add rbx, rax
    rbx = v8142;

    // 0x180fe7a2f: mov rax, qword ptr [rbp - 0x158]
    rax = v5027;

    // 0x180fe7a47: mov rsi, qword ptr [rbp - 0x150]
    rsi = v5145;

    // 0x180fe7a64: add rdx, rcx
    rdx = v8186;

    // 0x180fe7a83: add rsi, rcx
    rsi = v8210;

    // 0x180fe7a8a: add rsi, rdx
    rsi = v8200;

    // 0x180fe7a94: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5067;

    // 0x180fe7a98: add r12, rcx
    r12 = t321;

    // 0x180fe7a9b: add r12, qword ptr [rbp - 0xf0]
    r12 = t322;

    // 0x180fe7aa2: add r12, qword ptr [rbp - 0x38]
    r12 = t323;

    // 0x180fe7aa6: add r12, qword ptr [rbp - 8]
    r12 = t324;

    // 0x180fe7aaa: add r12, qword ptr [rbp - 0x10]
    r12 = v8277;

    // 0x180fe7ab8: add rax, r12
    rax = t325;

    // 0x180fe7abb: add rax, qword ptr [rbp - 0xa0]
    rax = v8295;

    // 0x180fe7ad6: add rax, qword ptr [rbp - 0xb0]
    rax = v8324;

    // 0x180fe7ae4: mov rax, qword ptr [rbp - 0x118]
    rax = v6482;

    // 0x180fe7af2: add r15, qword ptr [rbp - 0x108]
    r15 = t326;

    // 0x180fe7af9: add r15, qword ptr [rbp - 0xd8]
    r15 = t327;

    // 0x180fe7b00: add r15, qword ptr [rbp - 0xd0]
    r15 = t328;

    // 0x180fe7b07: add r15, qword ptr [rbp - 0x30]
    r15 = t329;

    // 0x180fe7b0b: add r15, qword ptr [rbp - 0x48]
    r15 = v8388;

    // 0x180fe7b0f: add r15, qword ptr [rbp - 0x120]
    r15 = v8396;

    // 0x180fe7b20: add rax, r15
    rax = t330;

    // 0x180fe7b23: add rax, qword ptr [rbp - 0x110]
    rax = t331;

    // 0x180fe7b2a: mov r12, r9
    r12 = v7815;

    // 0x180fe7b34: pop rbp
    rbp = v2057;

    // 0x1803cf5a7: mov rsp, r12
    rsp = v8430;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6638;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7140;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7633;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7807;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7851;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7870;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8013;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8068;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8150;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8169;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8232;

    // 0x1800efca0: sub rsp, 0x58
    rsp = 0x7fff001fef60;

    // 0x1800efca4: mov rdi, r9
    rdi = v8486;

    // 0x1800efca7: mov rbx, r8
    rbx = v8464;

    // 0x1800efcaf: mov r14, rcx
    r14 = v8472;

    // 0x1800efcbc: mov rdx, rcx
    rdx = v8472;

    // 0x1800efcbf: imul rdx, rax
    rdx = t332;

    // 0x1800efcc3: mov rbp, rdx
    rbp = v8661;

    // 0x1800efcc6: shr rbp, 0x20
    rbp = t333;

    // 0x1800efcca: mov rcx, rdx
    rcx = v8661;

    // 0x1800efccd: shr rcx, 0x3c
    rcx = t334;

    // 0x1800efcd1: shr rbp, cl
    rbp = t335;

    // 0x1800efcd4: xor rbp, rdx
    rbp = t336;

    // 0x1800efcd7: imul rbp, rax
    rbp = t337;

    // 0x1800efcdb: xor rbp, r14
    rbp = t338;

    // 0x1800efcde: mov r12, qword ptr [r9]
    r12 = 0x0;

    // 0x1800efce6: mov r13b, 1
    r13 = t339;

    // 0x1800efcf7: mov rax, qword ptr [rbx]
    rax = 0x0;

    // 0x1800efd04: imul r8, rbp
    r8 = t340;

    // 0x1800efd12: xor rdx, r8
    rdx = t341;

    // 0x1800efd15: mov r15, r12
    r15 = v8708;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8710;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8710;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8754;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8760;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8760;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8783;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8789;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8789;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8812;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8818;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8818;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8841;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8847;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8847;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8870;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8876;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8876;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8899;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8905;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8905;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8928;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8934;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8934;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8957;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8963;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8963;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8986;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8992;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8992;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9015;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9021;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9021;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9044;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9050;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9050;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9073;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9079;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9079;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9102;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9108;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9108;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9131;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9137;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9137;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9160;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9166;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9166;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9189;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9195;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9195;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9218;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9224;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9224;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9247;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9253;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9253;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9276;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9282;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9282;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9305;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9311;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9311;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9334;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9340;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9340;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9363;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9369;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9369;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9392;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9398;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9398;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9421;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9427;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9427;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9450;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9456;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9456;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9479;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9485;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9485;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9508;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9514;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9514;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9537;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9543;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9543;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9566;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9572;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9572;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9595;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9601;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9601;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9624;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9630;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9630;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9653;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9659;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9659;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9682;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9688;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9688;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9711;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9717;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9717;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9740;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9746;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9746;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9769;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9775;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9775;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9798;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9804;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9804;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9827;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9833;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9833;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9856;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9862;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9862;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9885;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9891;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9891;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9914;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9920;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9920;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9943;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9949;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9949;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9972;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9978;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9978;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10001;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10007;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10007;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10030;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10036;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10036;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10059;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10065;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10065;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10088;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10094;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10094;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10117;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10123;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10123;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10146;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10152;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10152;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10175;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10181;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10181;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10204;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10210;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10210;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10233;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10239;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10239;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10262;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10268;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10268;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10291;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10297;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10297;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10320;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10326;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10326;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10349;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10355;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10355;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10378;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10384;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10384;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10407;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10413;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10413;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10436;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10442;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10442;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10465;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10471;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10471;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10494;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10500;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10500;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10523;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10529;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10529;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10552;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10558;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10558;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10581;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10587;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10587;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10610;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10616;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10616;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10639;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10645;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10645;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10668;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10674;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10674;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10697;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10703;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10703;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10726;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10732;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10732;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10755;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10761;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10761;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10784;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10790;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10790;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10813;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10819;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10819;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10842;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10848;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10848;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10871;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10877;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10877;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10900;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10906;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10906;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10929;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10935;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10935;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10958;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10964;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10964;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10987;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10993;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10993;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11016;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11022;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11022;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11045;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11051;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11051;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11074;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11080;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11080;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11103;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11109;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11109;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11132;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11138;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11138;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11161;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11167;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11167;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11190;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11196;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11196;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11219;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11225;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11225;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11248;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11254;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11254;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11277;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11283;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11283;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11306;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11312;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11312;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11335;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11341;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11341;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11364;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11370;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11370;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11393;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11399;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11399;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11422;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11428;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11428;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11451;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11457;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11457;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11480;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11486;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11486;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11509;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11515;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11515;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11538;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11544;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11544;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11567;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11573;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11573;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11596;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11602;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11602;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11625;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11631;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11631;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11654;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11660;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11660;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11683;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11689;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11689;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11712;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11718;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11718;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11741;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11747;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11747;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11770;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11776;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11776;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11799;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11805;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11805;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11828;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11834;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11834;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11857;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11863;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11863;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11886;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11892;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11892;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11915;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11921;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11921;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11944;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11950;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11950;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11973;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11979;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11979;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12002;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12008;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12008;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12031;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12037;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12037;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12060;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12066;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12066;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12089;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12095;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12095;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12118;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12124;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12124;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12147;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12153;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12153;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12176;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12182;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12182;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12205;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12211;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12211;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12234;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12240;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12240;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12263;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12269;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12269;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12292;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12298;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12298;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12321;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12327;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12327;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12350;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12356;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12356;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12379;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12385;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12385;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12408;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12414;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12414;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12437;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12443;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12443;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12466;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12472;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12472;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12495;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12501;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12501;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12524;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12530;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12530;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12553;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12559;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12559;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12582;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12588;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12588;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12611;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12617;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12617;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12640;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12646;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12646;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12669;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12675;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12675;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12698;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12704;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12704;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12727;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12733;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12733;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12756;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12762;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12762;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12785;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12791;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12791;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12814;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12820;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12820;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12843;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12849;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12849;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12872;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12878;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12878;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12901;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12907;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12907;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12930;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12936;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12936;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12959;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12965;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12965;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12988;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12994;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12994;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13017;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13023;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13023;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13046;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13052;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13052;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13075;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13081;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13081;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13104;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13110;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13110;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13133;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13139;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13139;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13162;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13168;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13168;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13191;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13197;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13197;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13220;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13226;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13226;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13249;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13255;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13255;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13278;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13284;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13284;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13307;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13313;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13313;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13336;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13342;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13342;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13365;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13371;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13371;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13394;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13400;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13400;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13423;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13429;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13429;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13452;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13458;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13458;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13481;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13487;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13487;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13510;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13516;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13516;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13539;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13545;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13545;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13568;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13574;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13574;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13597;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13603;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13603;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13626;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13632;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13632;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13655;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13661;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13661;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13684;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13690;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13690;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13713;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13719;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13719;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13742;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13748;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13748;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13771;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13777;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13777;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13800;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13806;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13806;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13829;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13835;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13835;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13858;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13864;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13864;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13887;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13893;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13893;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13916;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13922;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13922;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13945;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13951;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13951;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13974;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13980;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13980;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14003;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14009;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14009;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14032;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14038;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14038;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14061;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14067;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14067;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14090;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14096;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14096;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14119;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14125;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14125;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14148;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14154;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14154;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14177;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14183;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14183;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14206;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14212;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14212;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14235;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14241;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14241;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14264;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14270;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14270;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14293;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14299;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14299;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14322;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14328;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14328;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14351;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14357;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14357;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14380;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14386;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14386;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14409;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14415;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14415;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14438;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14444;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14444;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14467;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14473;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14473;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14496;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14502;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14502;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14525;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14531;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14531;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14554;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14560;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14560;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14583;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14589;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14589;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14612;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14618;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14618;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14641;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14647;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14647;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14670;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14676;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14676;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14699;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14705;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14705;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14728;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14734;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14734;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14757;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14763;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14763;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14786;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14792;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14792;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14815;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14821;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14821;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14844;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14850;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14850;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14873;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14879;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14879;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14902;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14908;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14908;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14931;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14937;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14937;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14960;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14966;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14966;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14989;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14995;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14995;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15018;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15024;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15024;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15047;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15053;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15053;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15076;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15082;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15082;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15105;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15111;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15111;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15134;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15140;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15140;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15163;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15169;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15169;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15192;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15198;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15198;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15221;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15227;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15227;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15250;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15256;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15256;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15279;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15285;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15285;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15308;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15314;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15314;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15337;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15343;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15343;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15366;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15372;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15372;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15395;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15401;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15401;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15424;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15430;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15430;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15453;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15459;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15459;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15482;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15488;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15488;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15511;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15517;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15517;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15540;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15546;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15546;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15569;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15575;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15575;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15598;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15604;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15604;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15627;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15633;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15633;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15656;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15662;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15662;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15685;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15691;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15691;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15714;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15720;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15720;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15743;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15749;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15749;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15772;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15778;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15778;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15801;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15807;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15807;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15830;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15836;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15836;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15859;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15865;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15865;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15888;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15894;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15894;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15917;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15923;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15923;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15946;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15952;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15952;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15975;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15981;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15981;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16004;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16010;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16010;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16033;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16039;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16039;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16062;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16068;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16068;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16091;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16097;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16097;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16120;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16126;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16126;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16149;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16155;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16155;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16178;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16184;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16184;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16207;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16213;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16213;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16236;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16242;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16242;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16265;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16271;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16271;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16294;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16300;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16300;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16323;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16329;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16329;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16352;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16358;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16358;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16381;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16387;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16387;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16410;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16416;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16416;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16439;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16445;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16445;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16468;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16474;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16474;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16497;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16503;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16503;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16526;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16532;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16532;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16555;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16561;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16561;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16584;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16590;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16590;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16613;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16619;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16619;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16642;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16648;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16648;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16671;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16677;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16677;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16700;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16706;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16706;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16729;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16735;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16735;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16758;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16764;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16764;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16787;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16793;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16793;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16816;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16822;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16822;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16845;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16851;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16851;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16874;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16880;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16880;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16903;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16909;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16909;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16932;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16938;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16938;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16961;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16967;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16967;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16990;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16996;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16996;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17019;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17025;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v17025;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17048;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17054;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v17054;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17077;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17083;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v17083;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17106;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17112;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v17112;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17135;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17141;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v17141;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17164;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17170;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v17170;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17193;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17199;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v17199;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17222;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17228;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v17228;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17251;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17257;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v17257;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17280;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17286;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v17286;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17309;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17315;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v17315;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17338;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17344;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v17344;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17367;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17373;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v17373;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17396;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17402;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v17402;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17425;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17431;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v17431;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17454;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17460;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v17460;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17483;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17489;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v17489;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17512;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17518;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v17518;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17541;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17547;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v17547;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17570;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17576;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v17576;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17599;

    // 0x1800efd2c: setb r13b
    r13 = t342;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17605;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v17605;

    // 0x1800efd23: mov ecx, 0
    rcx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t343;
    *(uint8_t*)0x7fff001fee4e = t344;
    *(uint8_t*)0x7fff001fee4d = t345;
    *(uint8_t*)0x7fff001fee4c = t346;
    *(uint8_t*)0x7fff001fee4b = t347;
    *(uint8_t*)0x7fff001fee4a = t348;
    *(uint8_t*)0x7fff001fee49 = t349;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t350;
    *(uint8_t*)0x7fff001fee7e = t351;
    *(uint8_t*)0x7fff001fee7d = t352;
    *(uint8_t*)0x7fff001fee7c = t353;
    *(uint8_t*)0x7fff001fee7b = t354;
    *(uint8_t*)0x7fff001fee7a = t355;
    *(uint8_t*)0x7fff001fee79 = t356;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t357;
    *(uint8_t*)0x7fff001fee26 = t358;
    *(uint8_t*)0x7fff001fee25 = t359;
    *(uint8_t*)0x7fff001fee24 = t360;
    *(uint8_t*)0x7fff001fee23 = t361;
    *(uint8_t*)0x7fff001fee22 = t362;
    *(uint8_t*)0x7fff001fee21 = t363;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t364;
    *(uint8_t*)0x7fff001feebe = t365;
    *(uint8_t*)0x7fff001feebd = t366;
    *(uint8_t*)0x7fff001feebc = t367;
    *(uint8_t*)0x7fff001feebb = t368;
    *(uint8_t*)0x7fff001feeba = t369;
    *(uint8_t*)0x7fff001feeb9 = t370;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t371;
    *(uint8_t*)0x7fff001feec6 = t372;
    *(uint8_t*)0x7fff001feec5 = t373;
    *(uint8_t*)0x7fff001feec4 = t374;
    *(uint8_t*)0x7fff001feec3 = t375;
    *(uint8_t*)0x7fff001feec2 = t376;
    *(uint8_t*)0x7fff001feec1 = t377;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t378;
    *(uint8_t*)0x7fff001feee6 = t379;
    *(uint8_t*)0x7fff001feee5 = t380;
    *(uint8_t*)0x7fff001feee4 = t381;
    *(uint8_t*)0x7fff001feee3 = t382;
    *(uint8_t*)0x7fff001feee2 = t383;
    *(uint8_t*)0x7fff001feee1 = t384;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t385;
    *(uint8_t*)0x7fff001feefe = t386;
    *(uint8_t*)0x7fff001feefd = t387;
    *(uint8_t*)0x7fff001feefc = t388;
    *(uint8_t*)0x7fff001feefb = t389;
    *(uint8_t*)0x7fff001feefa = t390;
    *(uint8_t*)0x7fff001feef9 = t391;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t392;
    *(uint8_t*)0x7fff001fef0e = t393;
    *(uint8_t*)0x7fff001fef0d = t394;
    *(uint8_t*)0x7fff001fef0c = t395;
    *(uint8_t*)0x7fff001fef0b = t396;
    *(uint8_t*)0x7fff001fef0a = t397;
    *(uint8_t*)0x7fff001fef09 = t398;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t399;
    *(uint8_t*)0x7fff001fef36 = t400;
    *(uint8_t*)0x7fff001fef35 = t401;
    *(uint8_t*)0x7fff001fef34 = t402;
    *(uint8_t*)0x7fff001fef33 = t403;
    *(uint8_t*)0x7fff001fef32 = t404;
    *(uint8_t*)0x7fff001fef31 = t405;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t406;
    *(uint8_t*)0x7fff001fef66 = t407;
    *(uint8_t*)0x7fff001fef65 = t408;
    *(uint8_t*)0x7fff001fef64 = t409;
    *(uint8_t*)0x7fff001fef63 = t410;
    *(uint8_t*)0x7fff001fef62 = t411;
    *(uint8_t*)0x7fff001fef61 = t412;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t413;
    *(uint8_t*)0x7fff001fef7e = t414;
    *(uint8_t*)0x7fff001fef7d = t415;
    *(uint8_t*)0x7fff001fef7c = t416;
    *(uint8_t*)0x7fff001fef7b = t417;
    *(uint8_t*)0x7fff001fef7a = t418;
    *(uint8_t*)0x7fff001fef79 = t419;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t420;
    *(uint8_t*)0x7fff001fefbe = t421;
    *(uint8_t*)0x7fff001fefbd = t422;
    *(uint8_t*)0x7fff001fefbc = t423;
    *(uint8_t*)0x7fff001fefbb = t424;
    *(uint8_t*)0x7fff001fefba = t425;
    *(uint8_t*)0x7fff001fefb9 = t426;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e6555: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801f40c9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801f40da: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180fe67d6: push rbp
    *(uint8_t*)0x7fff001fee37 = t420;
    *(uint8_t*)0x7fff001fee36 = t421;
    *(uint8_t*)0x7fff001fee35 = t422;
    *(uint8_t*)0x7fff001fee34 = t423;
    *(uint8_t*)0x7fff001fee33 = t424;
    *(uint8_t*)0x7fff001fee32 = t425;
    *(uint8_t*)0x7fff001fee31 = t426;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180fe67e9: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xf0;
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x180fe680e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x511e14497910df3d;

    // 0x180fe6815: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2833;

    // 0x180fe6825: cmp r10, rax
    *(bytes<0>*)<sym> = 0x511e14497910df3e;

    // 0x180fe683e: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v2869;

    // 0x180fe6862: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v2920;

    // 0x180fe6875: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe2bbe093fd06f53a;

    // 0x180fe687b: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2956;

    // 0x180fe68f8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2aa8a190d1b5ef44;

    // 0x180fe6901: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x180fe690e: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2865;

    // 0x180fe6940: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v3103;

    // 0x180fe6956: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x4b4fdffc157573f5;

    // 0x180fe695f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3240;

    // 0x180fe69a8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x78cb42725d861293;

    // 0x180fe69b3: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x180fe69b8: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3349;

    // 0x180fe69c6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x148d803b657b0234;

    // 0x180fe69d2: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t427;
    *(uint8_t*)0x7fff001fed16 = t428;
    *(uint8_t*)0x7fff001fed15 = t429;
    *(uint8_t*)0x7fff001fed14 = t430;
    *(uint8_t*)0x7fff001fed13 = t431;
    *(uint8_t*)0x7fff001fed12 = t432;
    *(uint8_t*)0x7fff001fed11 = t433;
    *(uint64_t*)0x7fff001fed10 = v3381;

    // 0x180fe6a19: mov ecx, edx
    *(bytes<0>*)<sym> = t434;

    // 0x180fe6a48: mov ecx, edx
    *(bytes<0>*)<sym> = t435;

    // 0x180fe6a69: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3556;

    // 0x180fe6a7a: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t436;
    *(uint8_t*)0x7fff001fed8e = t437;
    *(uint8_t*)0x7fff001fed8d = t438;
    *(uint8_t*)0x7fff001fed8c = t439;
    *(uint8_t*)0x7fff001fed8b = t440;
    *(uint8_t*)0x7fff001fed8a = t441;
    *(uint8_t*)0x7fff001fed89 = t442;
    *(uint64_t*)0x7fff001fed88 = v3423;

    // 0x180fe6a9d: mov ecx, edx
    *(bytes<0>*)<sym> = t443;

    // 0x180fe6aa9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t444;
    *(uint8_t*)0x7fff001fed3e = t445;
    *(uint8_t*)0x7fff001fed3d = t446;
    *(uint8_t*)0x7fff001fed3c = t447;
    *(uint8_t*)0x7fff001fed3b = t448;
    *(uint8_t*)0x7fff001fed3a = t449;
    *(uint8_t*)0x7fff001fed39 = t450;
    *(uint64_t*)0x7fff001fed38 = v3499;

    // 0x180fe6ac5: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3674;

    // 0x180fe6af6: mov ecx, edx
    *(bytes<0>*)<sym> = t451;

    // 0x180fe6b13: cmp r14, rcx
    *(bytes<0>*)<sym> = t452;

    // 0x180fe6b19: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v3790;

    // 0x180fe6b5d: mov ecx, edx
    *(bytes<0>*)<sym> = t453;

    // 0x180fe6b62: and eax, r10d
    *(bytes<0>*)<sym> = t454;

    // 0x180fe6b65: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t455;
    *(uint8_t*)0x7fff001fedd6 = t456;
    *(uint8_t*)0x7fff001fedd5 = t457;
    *(uint8_t*)0x7fff001fedd4 = t458;
    *(uint8_t*)0x7fff001fedd3 = t459;
    *(uint8_t*)0x7fff001fedd2 = t460;
    *(uint8_t*)0x7fff001fedd1 = t461;
    *(uint64_t*)0x7fff001fedd0 = v3872;

    // 0x180fe6b94: mov ecx, edx
    *(bytes<0>*)<sym> = t462;

    // 0x180fe6ba9: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2910;

    // 0x180fe6bb0: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3974;

    // 0x180fe6bc4: cmp rsi, rcx
    *(bytes<0>*)<sym> = t463;

    // 0x180fe6bda: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t464;
    *(uint8_t*)0x7fff001fed56 = t465;
    *(uint8_t*)0x7fff001fed55 = t466;
    *(uint8_t*)0x7fff001fed54 = t467;
    *(uint8_t*)0x7fff001fed53 = t468;
    *(uint8_t*)0x7fff001fed52 = t469;
    *(uint8_t*)0x7fff001fed51 = t470;
    *(uint64_t*)0x7fff001fed50 = v3811;

    // 0x180fe6c02: mov ecx, edx
    *(bytes<0>*)<sym> = t471;

    // 0x180fe6c11: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t472;
    *(uint8_t*)0x7fff001fed5e = t473;
    *(uint8_t*)0x7fff001fed5d = t474;
    *(uint8_t*)0x7fff001fed5c = t475;
    *(uint8_t*)0x7fff001fed5b = t476;
    *(uint8_t*)0x7fff001fed5a = t477;
    *(uint8_t*)0x7fff001fed59 = t478;
    *(uint64_t*)0x7fff001fed58 = v3923;

    // 0x180fe6c25: cmp r14, rcx
    *(bytes<0>*)<sym> = t479;

    // 0x180fe6c4f: mov ecx, edx
    *(bytes<0>*)<sym> = t480;

    // 0x180fe6c5e: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x180fe6c62: mov r12d, ebx
    *(bytes<0>*)<sym> = t481;

    // 0x180fe6c7b: cmp r14, rcx
    *(bytes<0>*)<sym> = t482;

    // 0x180fe6cbb: mov ecx, edx
    *(bytes<0>*)<sym> = t483;

    // 0x180fe6ceb: mov ecx, eax
    *(bytes<0>*)<sym> = t484;

    // 0x180fe6d0d: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t485;
    *(uint8_t*)0x7fff001fed76 = t486;
    *(uint8_t*)0x7fff001fed75 = t487;
    *(uint8_t*)0x7fff001fed74 = t488;
    *(uint8_t*)0x7fff001fed73 = t489;
    *(uint8_t*)0x7fff001fed72 = t490;
    *(uint8_t*)0x7fff001fed71 = t491;
    *(uint64_t*)0x7fff001fed70 = v4237;

    // 0x180fe6d42: mov ecx, edx
    *(bytes<0>*)<sym> = t492;

    // 0x180fe6d51: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t493;
    *(uint8_t*)0x7fff001fed6e = t494;
    *(uint8_t*)0x7fff001fed6d = t495;
    *(uint8_t*)0x7fff001fed6c = t496;
    *(uint8_t*)0x7fff001fed6b = t497;
    *(uint8_t*)0x7fff001fed6a = t498;
    *(uint8_t*)0x7fff001fed69 = t499;
    *(uint64_t*)0x7fff001fed68 = v4377;

    // 0x180fe6d65: movzx ecx, r12b
    *(bytes<0>*)<sym> = t500;
    *(bytes<0>*)<sym> = t501;

    // 0x180fe6d69: and ecx, r15d
    *(bytes<0>*)<sym> = t502;

    // 0x180fe6d6c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t503;
    *(uint8_t*)0x7fff001fedb6 = t504;
    *(uint8_t*)0x7fff001fedb5 = t505;
    *(uint8_t*)0x7fff001fedb4 = t506;
    *(uint8_t*)0x7fff001fedb3 = t507;
    *(uint8_t*)0x7fff001fedb2 = t508;
    *(uint8_t*)0x7fff001fedb1 = t509;
    *(uint64_t*)0x7fff001fedb0 = v4495;

    // 0x180fe6da4: mov ecx, edx
    *(bytes<0>*)<sym> = t510;

    // 0x180fe6dc0: cmp r8, rax
    *(bytes<0>*)<sym> = t511;

    // 0x180fe6dcb: movzx eax, sil
    *(bytes<0>*)<sym> = t512;
    *(bytes<0>*)<sym> = t513;

    // 0x180fe6dcf: and ecx, eax
    *(bytes<0>*)<sym> = t514;

    // 0x180fe6e0c: movzx eax, r15b
    *(bytes<0>*)<sym> = t515;
    *(bytes<0>*)<sym> = t516;

    // 0x180fe6e10: and r13d, eax
    *(bytes<0>*)<sym> = t517;

    // 0x180fe6e27: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t518;
    *(uint8_t*)0x7fff001fed9e = t519;
    *(uint8_t*)0x7fff001fed9d = t520;
    *(uint8_t*)0x7fff001fed9c = t521;
    *(uint8_t*)0x7fff001fed9b = t522;
    *(uint8_t*)0x7fff001fed9a = t523;
    *(uint8_t*)0x7fff001fed99 = t524;
    *(uint64_t*)0x7fff001fed98 = v4629;

    // 0x180fe6e6d: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4810;

    // 0x180fe6e8b: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t525;
    *(uint8_t*)0x7fff001fed46 = t526;
    *(uint8_t*)0x7fff001fed45 = t527;
    *(uint8_t*)0x7fff001fed44 = t528;
    *(uint8_t*)0x7fff001fed43 = t529;
    *(uint8_t*)0x7fff001fed42 = t530;
    *(uint8_t*)0x7fff001fed41 = t531;
    *(uint64_t*)0x7fff001fed40 = v4842;

    // 0x180fe6e99: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t532;
    *(uint8_t*)0x7fff001feda6 = t533;
    *(uint8_t*)0x7fff001feda5 = t534;
    *(uint8_t*)0x7fff001feda4 = t535;
    *(uint8_t*)0x7fff001feda3 = t536;
    *(uint8_t*)0x7fff001feda2 = t537;
    *(uint8_t*)0x7fff001feda1 = t538;
    *(uint64_t*)0x7fff001feda0 = v4863;

    // 0x180fe6ea4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4881;

    // 0x180fe6eab: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4894;

    // 0x180fe6ebc: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t539;
    *(uint8_t*)0x7fff001fedde = t540;
    *(uint8_t*)0x7fff001feddd = t541;
    *(uint8_t*)0x7fff001feddc = t542;
    *(uint8_t*)0x7fff001feddb = t543;
    *(uint8_t*)0x7fff001fedda = t544;
    *(uint8_t*)0x7fff001fedd9 = t545;
    *(uint64_t*)0x7fff001fedd8 = v4921;

    // 0x180fe6ed0: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t546;
    *(uint8_t*)0x7fff001fecf6 = t547;
    *(uint8_t*)0x7fff001fecf5 = t548;
    *(uint8_t*)0x7fff001fecf4 = t549;
    *(uint8_t*)0x7fff001fecf3 = t550;
    *(uint8_t*)0x7fff001fecf2 = t551;
    *(uint8_t*)0x7fff001fecf1 = t552;
    *(uint64_t*)0x7fff001fecf0 = v4941;

    // 0x180fe6ee4: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t553;
    *(uint8_t*)0x7fff001fecd6 = t554;
    *(uint8_t*)0x7fff001fecd5 = t555;
    *(uint8_t*)0x7fff001fecd4 = t556;
    *(uint8_t*)0x7fff001fecd3 = t557;
    *(uint8_t*)0x7fff001fecd2 = t558;
    *(uint8_t*)0x7fff001fecd1 = t559;
    *(uint64_t*)0x7fff001fecd0 = v4964;

    // 0x180fe6f1a: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t560;
    *(uint8_t*)0x7fff001fecde = t561;
    *(uint8_t*)0x7fff001fecdd = t562;
    *(uint8_t*)0x7fff001fecdc = t563;
    *(uint8_t*)0x7fff001fecdb = t564;
    *(uint8_t*)0x7fff001fecda = t565;
    *(uint8_t*)0x7fff001fecd9 = t566;
    *(uint64_t*)0x7fff001fecd8 = v5027;

    // 0x180fe6f34: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t567;
    *(uint8_t*)0x7fff001fed2e = t568;
    *(uint8_t*)0x7fff001fed2d = t569;
    *(uint8_t*)0x7fff001fed2c = t570;
    *(uint8_t*)0x7fff001fed2b = t571;
    *(uint8_t*)0x7fff001fed2a = t572;
    *(uint8_t*)0x7fff001fed29 = t573;
    *(uint64_t*)0x7fff001fed28 = v5048;

    // 0x180fe6f3e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x99;
    *(uint8_t*)0x7fff001fedf6 = 0xe5;
    *(uint8_t*)0x7fff001fedf5 = 0x7c;
    *(uint8_t*)0x7fff001fedf4 = 0x27;
    *(uint8_t*)0x7fff001fedf3 = 0x7d;
    *(uint8_t*)0x7fff001fedf2 = 0xef;
    *(uint8_t*)0x7fff001fedf1 = 0xe0;
    *(uint64_t*)0x7fff001fedf0 = v5067;

    // 0x180fe6f46: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t574;
    *(uint8_t*)0x7fff001fede6 = t575;
    *(uint8_t*)0x7fff001fede5 = t576;
    *(uint8_t*)0x7fff001fede4 = t577;
    *(uint8_t*)0x7fff001fede3 = t578;
    *(uint8_t*)0x7fff001fede2 = t579;
    *(uint8_t*)0x7fff001fede1 = t580;
    *(uint64_t*)0x7fff001fede0 = v5080;

    // 0x180fe6f51: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t581;
    *(uint8_t*)0x7fff001fed06 = t582;
    *(uint8_t*)0x7fff001fed05 = t583;
    *(uint8_t*)0x7fff001fed04 = t584;
    *(uint8_t*)0x7fff001fed03 = t585;
    *(uint8_t*)0x7fff001fed02 = t586;
    *(uint8_t*)0x7fff001fed01 = t587;
    *(uint64_t*)0x7fff001fed00 = v5093;

    // 0x180fe6f5f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5106;

    // 0x180fe6f6a: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t588;
    *(uint8_t*)0x7fff001fecfe = t589;
    *(uint8_t*)0x7fff001fecfd = t590;
    *(uint8_t*)0x7fff001fecfc = t591;
    *(uint8_t*)0x7fff001fecfb = t592;
    *(uint8_t*)0x7fff001fecfa = t593;
    *(uint8_t*)0x7fff001fecf9 = t594;
    *(uint64_t*)0x7fff001fecf8 = v5119;

    // 0x180fe6f78: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5132;

    // 0x180fe6f86: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5145;

    // 0x180fe6fdb: mov qword ptr [rax + r9], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5209;

    // 0x180fe6fe3: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5222;

    // 0x180fe6ffc: cmp ecx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fe7015: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fe7051: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x75;
    *(uint8_t*)0x7fff001fed0e = 0x9e;
    *(uint8_t*)0x7fff001fed0d = 0x49;
    *(uint8_t*)0x7fff001fed0c = 0xbb;
    *(uint8_t*)0x7fff001fed0b = 0xc5;
    *(uint8_t*)0x7fff001fed0a = 0xea;
    *(uint8_t*)0x7fff001fed09 = 0xf6;
    *(uint64_t*)0x7fff001fed08 = v4799;

    // 0x180fe7093: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5461;

    // 0x180fe70c7: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v5450;

    // 0x180fe70e3: cmp r11w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fe70ee: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fe711b: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fe7124: test r12d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fe7135: cmp r10w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fe7142: test r15d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fe716d: mov dword ptr [r8 + rsi], ebx
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x180fe71a6: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x148d803b657b0233;

    // 0x180fe71de: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t595;
    *(uint8_t*)0x7fff001fed7e = t596;
    *(uint8_t*)0x7fff001fed7d = t597;
    *(uint8_t*)0x7fff001fed7c = t598;
    *(uint8_t*)0x7fff001fed7b = t599;
    *(uint8_t*)0x7fff001fed7a = t600;
    *(uint8_t*)0x7fff001fed79 = t601;
    *(uint64_t*)0x7fff001fed78 = v5929;

    // 0x180fe7213: mov ecx, edx
    *(bytes<0>*)<sym> = t602;

    // 0x180fe7226: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v6006;

    // 0x180fe7266: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t603;
    *(uint8_t*)0x7fff001fed8e = t604;
    *(uint8_t*)0x7fff001fed8d = t605;
    *(uint8_t*)0x7fff001fed8c = t606;
    *(uint8_t*)0x7fff001fed8b = t607;
    *(uint8_t*)0x7fff001fed8a = t608;
    *(uint8_t*)0x7fff001fed89 = t609;
    *(uint64_t*)0x7fff001fed88 = v6072;

    // 0x180fe7298: mov ecx, edx
    *(bytes<0>*)<sym> = t610;

    // 0x180fe72fa: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t611;
    *(uint8_t*)0x7fff001fed3e = t612;
    *(uint8_t*)0x7fff001fed3d = t613;
    *(uint8_t*)0x7fff001fed3c = t614;
    *(uint8_t*)0x7fff001fed3b = t615;
    *(uint8_t*)0x7fff001fed3a = t616;
    *(uint8_t*)0x7fff001fed39 = t617;
    *(uint64_t*)0x7fff001fed38 = v6218;

    // 0x180fe7308: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t618;
    *(uint8_t*)0x7fff001fed4e = t619;
    *(uint8_t*)0x7fff001fed4d = t620;
    *(uint8_t*)0x7fff001fed4c = t621;
    *(uint8_t*)0x7fff001fed4b = t622;
    *(uint8_t*)0x7fff001fed4a = t623;
    *(uint8_t*)0x7fff001fed49 = t624;
    *(uint64_t*)0x7fff001fed48 = v6235;

    // 0x180fe731d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t625;
    *(uint8_t*)0x7fff001fed56 = t626;
    *(uint8_t*)0x7fff001fed55 = t627;
    *(uint8_t*)0x7fff001fed54 = t628;
    *(uint8_t*)0x7fff001fed53 = t629;
    *(uint8_t*)0x7fff001fed52 = t630;
    *(uint8_t*)0x7fff001fed51 = t631;
    *(uint64_t*)0x7fff001fed50 = v6252;

    // 0x180fe7355: mov ecx, edx
    *(bytes<0>*)<sym> = t632;

    // 0x180fe73f8: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x53;
    *(uint8_t*)0x7fff001fed1e = 0xef;
    *(uint8_t*)0x7fff001fed1d = 0xd6;
    *(uint8_t*)0x7fff001fed1c = 0xcb;
    *(uint8_t*)0x7fff001fed1b = 0x5b;
    *(uint8_t*)0x7fff001fed1a = 0x5d;
    *(uint8_t*)0x7fff001fed19 = 0xf9;
    *(uint64_t*)0x7fff001fed18 = v6482;

    // 0x180fe7448: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t633;
    *(uint8_t*)0x7fff001fed26 = t634;
    *(uint8_t*)0x7fff001fed25 = t635;
    *(uint8_t*)0x7fff001fed24 = t636;
    *(uint8_t*)0x7fff001fed23 = t637;
    *(uint8_t*)0x7fff001fed22 = t638;
    *(uint8_t*)0x7fff001fed21 = t639;
    *(uint64_t*)0x7fff001fed20 = v6587;

    // 0x180fe7487: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = t640;
    *(uint8_t*)0x7fff001fee46 = t641;
    *(uint8_t*)0x7fff001fee45 = t642;
    *(uint8_t*)0x7fff001fee44 = t643;
    *(uint8_t*)0x7fff001fee43 = t644;
    *(uint8_t*)0x7fff001fee42 = t645;
    *(uint8_t*)0x7fff001fee41 = t646;
    *(uint64_t*)0x7fff001fee40 = v6595;

    // 0x180fe748a: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t647;
    *(uint8_t*)0x7fff001fee4e = t648;
    *(uint8_t*)0x7fff001fee4d = t649;
    *(uint8_t*)0x7fff001fee4c = t650;
    *(uint8_t*)0x7fff001fee4b = t651;
    *(uint8_t*)0x7fff001fee4a = t652;
    *(uint8_t*)0x7fff001fee49 = t653;
    *(uint64_t*)0x7fff001fee48 = v6638;

    // 0x180fe74f9: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t654;
    *(uint8_t*)0x7fff001fed46 = t655;
    *(uint8_t*)0x7fff001fed45 = t656;
    *(uint8_t*)0x7fff001fed44 = t657;
    *(uint8_t*)0x7fff001fed43 = t658;
    *(uint8_t*)0x7fff001fed42 = t659;
    *(uint8_t*)0x7fff001fed41 = t660;
    *(uint64_t*)0x7fff001fed40 = v6734;

    // 0x180fe751c: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t661;
    *(uint8_t*)0x7fff001fedfe = t662;
    *(uint8_t*)0x7fff001fedfd = t663;
    *(uint8_t*)0x7fff001fedfc = t664;
    *(uint8_t*)0x7fff001fedfb = t665;
    *(uint8_t*)0x7fff001fedfa = t666;
    *(uint8_t*)0x7fff001fedf9 = t667;
    *(uint64_t*)0x7fff001fedf8 = v6771;

    // 0x180fe7548: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t668;
    *(uint8_t*)0x7fff001fee2e = t669;
    *(uint8_t*)0x7fff001fee2d = t670;
    *(uint8_t*)0x7fff001fee2c = t671;
    *(uint8_t*)0x7fff001fee2b = t672;
    *(uint8_t*)0x7fff001fee2a = t673;
    *(uint8_t*)0x7fff001fee29 = t674;
    *(uint64_t*)0x7fff001fee28 = v6820;

    // 0x180fe7574: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t675;
    *(uint8_t*)0x7fff001fed5e = t676;
    *(uint8_t*)0x7fff001fed5d = t677;
    *(uint8_t*)0x7fff001fed5c = t678;
    *(uint8_t*)0x7fff001fed5b = t679;
    *(uint8_t*)0x7fff001fed5a = t680;
    *(uint8_t*)0x7fff001fed59 = t681;
    *(uint64_t*)0x7fff001fed58 = v6869;

    // 0x180fe7593: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t682;
    *(uint8_t*)0x7fff001fed66 = t683;
    *(uint8_t*)0x7fff001fed65 = t684;
    *(uint8_t*)0x7fff001fed64 = t685;
    *(uint8_t*)0x7fff001fed63 = t686;
    *(uint8_t*)0x7fff001fed62 = t687;
    *(uint8_t*)0x7fff001fed61 = t688;
    *(uint64_t*)0x7fff001fed60 = v6904;

    // 0x180fe75ae: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t689;
    *(uint8_t*)0x7fff001fee06 = t690;
    *(uint8_t*)0x7fff001fee05 = t691;
    *(uint8_t*)0x7fff001fee04 = t692;
    *(uint8_t*)0x7fff001fee03 = t693;
    *(uint8_t*)0x7fff001fee02 = t694;
    *(uint8_t*)0x7fff001fee01 = t695;
    *(uint64_t*)0x7fff001fee00 = v6937;

    // 0x180fe75b5: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t696;
    *(uint8_t*)0x7fff001feda6 = t697;
    *(uint8_t*)0x7fff001feda5 = t698;
    *(uint8_t*)0x7fff001feda4 = t699;
    *(uint8_t*)0x7fff001feda3 = t700;
    *(uint8_t*)0x7fff001feda2 = t701;
    *(uint8_t*)0x7fff001feda1 = t702;
    *(uint64_t*)0x7fff001feda0 = v6952;

    // 0x180fe7659: mov qword ptr [rax + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t703;
    *(uint8_t*)0x7fff001fee7e = t704;
    *(uint8_t*)0x7fff001fee7d = t705;
    *(uint8_t*)0x7fff001fee7c = t706;
    *(uint8_t*)0x7fff001fee7b = t707;
    *(uint8_t*)0x7fff001fee7a = t708;
    *(uint8_t*)0x7fff001fee79 = t709;
    *(uint64_t*)0x7fff001fee78 = v7140;

    // 0x180fe7696: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t710;
    *(uint8_t*)0x7fff001fedce = t711;
    *(uint8_t*)0x7fff001fedcd = t712;
    *(uint8_t*)0x7fff001fedcc = t713;
    *(uint8_t*)0x7fff001fedcb = t714;
    *(uint8_t*)0x7fff001fedca = t715;
    *(uint8_t*)0x7fff001fedc9 = t716;
    *(uint64_t*)0x7fff001fedc8 = v7200;

    // 0x180fe76be: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7236;

    // 0x180fe76fa: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7277;

    // 0x180fe772d: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7328;

    // 0x180fe776c: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7403;

    // 0x180fe7798: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7456;

    // 0x180fe77b7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t717;
    *(uint8_t*)0x7fff001fedde = t718;
    *(uint8_t*)0x7fff001feddd = t719;
    *(uint8_t*)0x7fff001feddc = t720;
    *(uint8_t*)0x7fff001feddb = t721;
    *(uint8_t*)0x7fff001fedda = t722;
    *(uint8_t*)0x7fff001fedd9 = t723;
    *(uint64_t*)0x7fff001fedd8 = v7495;

    // 0x180fe77c3: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7517;

    // 0x180fe77db: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7542;

    // 0x180fe77e6: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7557;

    // 0x180fe782f: mov qword ptr [r13 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t724;
    *(uint8_t*)0x7fff001feebe = t725;
    *(uint8_t*)0x7fff001feebd = t726;
    *(uint8_t*)0x7fff001feebc = t727;
    *(uint8_t*)0x7fff001feebb = t728;
    *(uint8_t*)0x7fff001feeba = t729;
    *(uint8_t*)0x7fff001feeb9 = t730;
    *(uint64_t*)0x7fff001feeb8 = v7633;

    // 0x180fe78db: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t731;
    *(uint8_t*)0x7fff001feec6 = t732;
    *(uint8_t*)0x7fff001feec5 = t733;
    *(uint8_t*)0x7fff001feec4 = t734;
    *(uint8_t*)0x7fff001feec3 = t735;
    *(uint8_t*)0x7fff001feec2 = t736;
    *(uint8_t*)0x7fff001feec1 = t737;
    *(uint64_t*)0x7fff001feec0 = v7807;

    // 0x180fe7901: mov qword ptr [r13 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7851;

    // 0x180fe790f: mov qword ptr [r13 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t738;
    *(uint8_t*)0x7fff001feefe = t739;
    *(uint8_t*)0x7fff001feefd = t740;
    *(uint8_t*)0x7fff001feefc = t741;
    *(uint8_t*)0x7fff001feefb = t742;
    *(uint8_t*)0x7fff001feefa = t743;
    *(uint8_t*)0x7fff001feef9 = t744;
    *(uint64_t*)0x7fff001feef8 = v7870;

    // 0x180fe7999: mov qword ptr [r9 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t745;
    *(uint8_t*)0x7fff001fef0e = t746;
    *(uint8_t*)0x7fff001fef0d = t747;
    *(uint8_t*)0x7fff001fef0c = t748;
    *(uint8_t*)0x7fff001fef0b = t749;
    *(uint8_t*)0x7fff001fef0a = t750;
    *(uint8_t*)0x7fff001fef09 = t751;
    *(uint64_t*)0x7fff001fef08 = v8013;

    // 0x180fe79dc: mov qword ptr [r9 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t752;
    *(uint8_t*)0x7fff001fef66 = t753;
    *(uint8_t*)0x7fff001fef65 = t754;
    *(uint8_t*)0x7fff001fef64 = t755;
    *(uint8_t*)0x7fff001fef63 = t756;
    *(uint8_t*)0x7fff001fef62 = t757;
    *(uint8_t*)0x7fff001fef61 = t758;
    *(uint64_t*)0x7fff001fef60 = v8068;

    // 0x180fe7a09: mov qword ptr [r9 + 0x130], rdx
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v8110;

    // 0x180fe7a10: mov qword ptr [r9 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8097;

    // 0x180fe7a28: mov qword ptr [r9 + 0x170], rbx
    *(uint64_t*)0x7fff001fefb0 = v8150;

    // 0x180fe7a36: mov qword ptr [r9 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t759;
    *(uint8_t*)0x7fff001fefbe = t760;
    *(uint8_t*)0x7fff001fefbd = t761;
    *(uint8_t*)0x7fff001fefbc = t762;
    *(uint8_t*)0x7fff001fefbb = t763;
    *(uint8_t*)0x7fff001fefba = t764;
    *(uint8_t*)0x7fff001fefb9 = t765;
    *(uint64_t*)0x7fff001fefb8 = v8169;

    // 0x180fe7a8d: mov qword ptr [r9 + 0x190], rsi
    *(uint64_t*)0x7fff001fefd0 = v8232;

    // 0x180fe7ac2: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t766;
    *(uint8_t*)0x7fff001fefde = t767;
    *(uint8_t*)0x7fff001fefdd = t768;
    *(uint8_t*)0x7fff001fefdc = t769;
    *(uint8_t*)0x7fff001fefdb = t770;
    *(uint8_t*)0x7fff001fefda = t771;
    *(uint8_t*)0x7fff001fefd9 = t772;
    *(uint64_t*)0x7fff001fefd8 = v8303;

    // 0x180fe7add: mov qword ptr [r9 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8332;

    // 0x180fe7aeb: mov qword ptr [r9 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8351;

    // 0x1803cf5aa: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xf5;
    *(uint64_t*)0x7fff001fee38 = 0x1803cf5af;

    // 0x1803cf5b7: call 0x1800efc94
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xf5;
    *(uint64_t*)0x7fff001feff8 = 0x1803cf5bc;

    // 0x1800efc94: push r15
    *(uint8_t*)0x7fff001feff7 = t773;
    *(uint8_t*)0x7fff001feff6 = t774;
    *(uint8_t*)0x7fff001feff5 = t775;
    *(uint8_t*)0x7fff001feff4 = t776;
    *(uint8_t*)0x7fff001feff3 = t777;
    *(uint8_t*)0x7fff001feff2 = t778;
    *(uint8_t*)0x7fff001feff1 = t779;
    *(uint64_t*)0x7fff001feff0 = v8480;

    // 0x1800efc96: push r14
    *(uint8_t*)0x7fff001fefef = t780;
    *(uint8_t*)0x7fff001fefee = t781;
    *(uint8_t*)0x7fff001fefed = t782;
    *(uint8_t*)0x7fff001fefec = t783;
    *(uint8_t*)0x7fff001fefeb = t784;
    *(uint8_t*)0x7fff001fefea = t785;
    *(uint8_t*)0x7fff001fefe9 = t786;
    *(uint64_t*)0x7fff001fefe8 = v8484;

    // 0x1800efc98: push r13
    *(uint8_t*)0x7fff001fefe7 = t787;
    *(uint8_t*)0x7fff001fefe6 = t788;
    *(uint8_t*)0x7fff001fefe5 = t789;
    *(uint8_t*)0x7fff001fefe4 = t790;
    *(uint8_t*)0x7fff001fefe3 = t791;
    *(uint8_t*)0x7fff001fefe2 = t792;
    *(uint8_t*)0x7fff001fefe1 = t793;
    *(uint64_t*)0x7fff001fefe0 = v8504;

    // 0x1800efc9a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8494;

    // 0x1800efc9c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t794;
    *(uint8_t*)0x7fff001fefd6 = t795;
    *(uint8_t*)0x7fff001fefd5 = t796;
    *(uint8_t*)0x7fff001fefd4 = t797;
    *(uint8_t*)0x7fff001fefd3 = t798;
    *(uint8_t*)0x7fff001fefd2 = t799;
    *(uint8_t*)0x7fff001fefd1 = t800;
    *(uint64_t*)0x7fff001fefd0 = v8500;

    // 0x1800efc9d: push rdi
    *(uint8_t*)0x7fff001fefcf = t801;
    *(uint8_t*)0x7fff001fefce = t802;
    *(uint8_t*)0x7fff001fefcd = t803;
    *(uint8_t*)0x7fff001fefcc = t804;
    *(uint8_t*)0x7fff001fefcb = t805;
    *(uint8_t*)0x7fff001fefca = t806;
    *(uint8_t*)0x7fff001fefc9 = t807;
    *(uint64_t*)0x7fff001fefc8 = v8458;

    // 0x1800efc9e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t808;
    *(uint8_t*)0x7fff001fefc6 = t809;
    *(uint8_t*)0x7fff001fefc5 = t810;
    *(uint8_t*)0x7fff001fefc4 = t811;
    *(uint8_t*)0x7fff001fefc3 = t812;
    *(uint8_t*)0x7fff001fefc2 = t813;
    *(uint8_t*)0x7fff001fefc1 = t814;
    *(uint64_t*)0x7fff001fefc0 = v8514;

    // 0x1800efc9f: push rbx
    *(uint8_t*)0x7fff001fefbf = t815;
    *(uint8_t*)0x7fff001fefbe = t816;
    *(uint8_t*)0x7fff001fefbd = t817;
    *(uint8_t*)0x7fff001fefbc = t818;
    *(uint8_t*)0x7fff001fefbb = t819;
    *(uint8_t*)0x7fff001fefba = t820;
    *(uint8_t*)0x7fff001fefb9 = t821;
    *(uint64_t*)0x7fff001fefb8 = v8492;

    // 0x1800efcaa: mov qword ptr [rsp + 0x50], rdx
    *(uint8_t*)0x7fff001fefb7 = t822;
    *(uint8_t*)0x7fff001fefb6 = t823;
    *(uint8_t*)0x7fff001fefb5 = t824;
    *(uint8_t*)0x7fff001fefb4 = t825;
    *(uint8_t*)0x7fff001fefb3 = t826;
    *(uint8_t*)0x7fff001fefb2 = t827;
    *(uint8_t*)0x7fff001fefb1 = t828;
    *(uint64_t*)0x7fff001fefb0 = v8474;

    // 0x1800efce9: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;
```
