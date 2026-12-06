# Devirtualized pseudocode — chain bdll_1803bea1c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bea1c` |
| seed | `0x8520d7df076c9ac0` |
| insns_emulated | `3603` |
| expected_insns | `928` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf9774a7fb0a94e56` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 911 |
| raw mem_writes | 6496 |
| stmts after lifting | 2373 |
| constant-only writes before fold | 1133 |
| constant-only writes after fold  | 1133 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 529 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.93 |

## Final register state (meta.final_regs)

```
   rax = 0xf9774a7fb0a93a58
   rcx = 0x46068cf5f2a95a11
   rdx = 0xc84e6aa0a5253598
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xf9774a7fb0a94e58
```

## CSE common sub-expressions

```
    t1 = (v2798 - v2796)
    t2 = (v2964 - v2845)
    t3 = (v2984 + v2782)
    t4 = (v3022 + 0xffffffffffffff20)
    t5 = -(v2984)
    t6 = (v3238 * v2053)
    t7 = (v3252 & v3250)
    t8 = (v3274 & v3250)
    t9 = (v3246 >> 0x22)
   t10 = zext<?>(v3307)
   t11 = (v3308 << 0x22)
   t12 = (v3316 | v3276)
   t13 = (v3349 ^ v3347)
   t14 = (v3353 * v3347)
   t15 = (v3364 >> 0x3c)
   t16 = (v3373 >> 0x2e)
   t17 = zext<?>(v3384)
   t18 = (v3377 >> (zext<64>(extract<7:0>(v3366)) & 0x3f))
   t19 = (v3387 ^ v3360)
   t20 = (v3405 ^ v3403)
   t21 = (v3407 * v3403)
   t22 = (v3418 >> 0x3c)
   t23 = (v3427 >> 0x2e)
   t24 = zext<?>(v3438)
   t25 = (v3431 >> (zext<64>(extract<7:0>(v3420)) & 0x3f))
   t26 = (v3401 * v3347)
   t27 = (v3441 ^ v3414)
   t28 = (v3452 * v3403)
   t29 = (v3459 ^ v3448)
   t30 = (v3472 ^ v3470)
   t31 = (v3485 * v3470)
   t32 = (v3496 >> 0x3c)
   t33 = (v3505 >> 0x2e)
   t34 = zext<?>(v3520)
   t35 = (v3513 >> (zext<64>(extract<7:0>(v3498)) & 0x3f))
   t36 = (v3530 ^ v3463)
   t37 = (v3523 ^ v3492)
   t38 = (v3539 * v3470)
   t39 = (v3546 ^ v3448)
   t40 = (v3568 ^ v3550)
   t41 = (v3570 | v3532)
   t42 = concat(0x0, ((v3589 == 1) ? 0x1 : 0x0))
   t43 = (v3595 ^ v3593)
   t44 = (v3597 * v3593)
   t45 = (v3608 >> 0x3c)
   t46 = (v3617 >> 0x2e)
   t47 = zext<?>(v3628)
   t48 = (v3621 >> (zext<64>(extract<7:0>(v3610)) & 0x3f))
   t49 = (v3631 ^ v3604)
   t50 = (v3638 * v3593)
   t51 = (v3645 ^ v3448)
   t52 = concat(0x0, ((v3664 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v3670)
   t54 = (v3691 ^ v3689)
   t55 = (v3693 * v3689)
   t56 = (v3704 >> 0x3c)
   t57 = (v3730 >> 0x20)
   t58 = zext<?>(v3741)
   t59 = (v3734 >> (zext<64>(extract<7:0>(v3706)) & 0x3f))
   t60 = (v3744 ^ v3700)
   t61 = (v3751 * v3689)
   t62 = (v3766 ^ v3764)
   t63 = (v3768 * v3764)
   t64 = (v3779 >> 0x3c)
   t65 = (v3788 >> 0x20)
   t66 = zext<?>(v3801)
   t67 = (v3794 >> (zext<64>(extract<7:0>(v3781)) & 0x3f))
   t68 = (v3804 ^ v3775)
   t69 = (v3811 * v3764)
   t70 = (v3818 ^ v3762)
   t71 = (v3829 ^ v3822)
   t72 = (v3840 ^ v3838)
   t73 = (v3853 * v3838)
   t74 = (v3864 >> 0x3c)
   t75 = (v3873 >> 0x20)
   t76 = zext<?>(v3888)
   t77 = (v3881 >> (zext<64>(extract<7:0>(v3866)) & 0x3f))
   t78 = (v3891 ^ v3860)
   t79 = (v3898 * v3838)
   t80 = (v3905 ^ v3762)
   t81 = (v3927 ^ v3920)
   t82 = (v3929 | v3831)
   t83 = concat(extract<63:8>(v3831), ((v3972 == 1) ? 0x1 : 0x0))
   t84 = (v3978 ^ v3976)
   t85 = (v3980 * v3976)
   t86 = (v3991 >> 0x3c)
   t87 = (v4000 >> 0x20)
   t88 = zext<?>(v4011)
   t89 = (v4004 >> (zext<64>(extract<7:0>(v3993)) & 0x3f))
   t90 = (v4014 ^ v3987)
   t91 = (v4021 * v3976)
   t92 = concat(0x0, (0x1 & ((v3972 == 1) ? 0x1 : 0x0)))
   t93 = (v4028 ^ v3762)
   t94 = concat(0x0, ((v4056 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v4063)
   t96 = zext<?>(v4066)
   t97 = (v4089 ^ v4087)
   t98 = (v4093 * v4087)
   t99 = (v4104 >> 0x3c)
  t100 = (v4130 >> 0x3a)
  t101 = zext<?>(v4141)
  t102 = (v4134 >> (zext<64>(extract<7:0>(v4106)) & 0x3f))
  t103 = (v4144 ^ v4100)
  t104 = (v4151 * v4087)
  t105 = (v4164 ^ v4162)
  t106 = (v4168 * v4162)
  t107 = (v4179 >> 0x3c)
  t108 = (v4188 >> 0x3a)
  t109 = zext<?>(v4199)
  t110 = (v4192 >> (zext<64>(extract<7:0>(v4181)) & 0x3f))
  t111 = (v4202 ^ v4175)
  t112 = (v4209 * v4162)
  t113 = (v4216 ^ v4158)
  t114 = concat(0x0, ((v4268 == 1) ? 0x1 : 0x0))
  t115 = (v4287 ^ v4285)
  t116 = (v4302 * v4285)
  t117 = (v4313 >> 0x3c)
  t118 = (v4322 >> 0x3a)
  t119 = zext<?>(v4337)
  t120 = (v4330 >> (zext<64>(extract<7:0>(v4315)) & 0x3f))
  t121 = (v4340 ^ v4309)
  t122 = (v4347 * v4285)
  t123 = (v4354 ^ v4158)
  t124 = concat(0x0, ((v4384 == 1) ? 0x1 : 0x0))
  t125 = (v4394 ^ v4392)
  t126 = (v4396 * v4392)
  t127 = (v4407 >> 0x3c)
  t128 = (v4416 >> 0x3a)
  t129 = zext<?>(v4427)
  t130 = (v4420 >> (zext<64>(extract<7:0>(v4409)) & 0x3f))
  t131 = (v4430 ^ v4403)
  t132 = (v4437 * v4392)
  t133 = zext<?>(v4448)
  t134 = concat(extract<63:8>(v4449), (((v4268 == 1) ? 0x1 : 0x0) & ((v4384 == 1) ? 0x1 : 0x0)))
  t135 = concat(extract<63:8>(v4449), 0x0)
  t136 = (v4444 ^ v4158)
  t137 = concat(0x0, ((v4487 == 1) ? 0x1 : 0x0))
  t138 = (v4502 ^ v4500)
  t139 = (v4504 * v4500)
  t140 = (v4515 >> 0x3c)
  t141 = (v4554 >> 0x2)
  t142 = zext<?>(v4565)
  t143 = (v4558 >> (zext<64>(extract<7:0>(v4517)) & 0x3f))
  t144 = (v4568 ^ v4511)
  t145 = (v4584 ^ v4582)
  t146 = (v4586 * v4582)
  t147 = (v4597 >> 0x3c)
  t148 = (v4606 >> 0x2)
  t149 = zext<?>(v4617)
  t150 = (v4610 >> (zext<64>(extract<7:0>(v4599)) & 0x3f))
  t151 = (v4575 * v4500)
  t152 = (v4620 ^ v4593)
  t153 = (v4631 * v4582)
  t154 = (v4627 ^ v4638)
  t155 = concat(0x0, ((v4695 == 1) ? 0x1 : 0x0))
  t156 = (v4723 ^ v4710)
  t157 = (v4725 * v4710)
  t158 = (v4736 >> 0x3c)
  t159 = (v4745 >> 0x2)
  t160 = zext<?>(v4760)
  t161 = (v4753 >> (zext<64>(extract<7:0>(v4738)) & 0x3f))
  t162 = (v4763 ^ v4732)
  t163 = (v4770 * v4710)
  t164 = (v4777 ^ v4638)
  t165 = concat(0x18e51bb5ca564d, ((v4796 == 1) ? 0x1 : 0x0))
  t166 = (v4498 ^ v4804)
  t167 = (v4806 * v4804)
  t168 = (v4817 >> 0x3c)
  t169 = (v4826 >> 0x2)
  t170 = zext<?>(v4837)
  t171 = (v4830 >> (zext<64>(extract<7:0>(v4819)) & 0x3f))
  t172 = (v4840 ^ v4813)
  t173 = (v4847 * v4804)
  t174 = zext<?>(v4858)
  t175 = concat(extract<63:8>(v4859), (((v4695 == 1) ? 0x1 : 0x0) & ((v4796 == 1) ? 0x1 : 0x0)))
  t176 = concat(extract<63:8>(v4859), 0x0)
  t177 = (v4854 ^ v4638)
  t178 = concat(0x0, ((v4890 == 1) ? 0x1 : 0x0))
  t179 = (v4976 | v4067)
  t180 = (v5001 | v4983)
  t181 = (v5021 * v5003)
  t182 = (v5027 + v5023)
  t183 = (v5037 * v5003)
  t184 = (v5043 + v5039)
  t185 = (v5029 * v2059)
  t186 = (v5045 * v2055)
  t187 = (v5243 >> 0x2a)
  t188 = (0x10 + v5241)
  t189 = (v5252 & v5254)
  t190 = zext<?>(v5271)
  t191 = (v5272 << 0x2a)
  t192 = (v5256 - v5287)
  t193 = (v5289 + v5280)
  t194 = (v5332 - v5305)
  t195 = (v5359 + v5340)
  t196 = (v5582 ^ v5580)
  t197 = (v5584 * v5580)
  t198 = (v5595 >> 0x3c)
  t199 = (v5604 >> 0x2e)
  t200 = zext<?>(v5615)
  t201 = (v5608 >> (zext<64>(extract<7:0>(v5597)) & 0x3f))
  t202 = (v5618 ^ v5591)
  t203 = (v5625 * v5580)
  t204 = (v5638 ^ v5636)
  t205 = (v5640 * v5636)
  t206 = (v5651 >> 0x3c)
  t207 = concat(extract<63:8>(v5616), 0x20)
  t208 = (v5660 >> 0x20)
  t209 = zext<?>(v5671)
  t210 = (v5664 >> (zext<64>(extract<7:0>(v5653)) & 0x3f))
  t211 = (v5632 ^ v3448)
  t212 = (v5674 ^ v5647)
  t213 = (v5699 * v5636)
  t214 = (v5706 ^ v3762)
  t215 = (v5717 + v5681)
  t216 = (v5719 * v3671)
  t217 = (v5731 - v5727)
  t218 = (v5741 + v5727)
  t219 = (v5710 - v5745)
  t220 = (v5761 + v5753)
  t221 = (v5763 * v5771)
  t222 = (v5773 + v5745)
  t223 = (v5787 ^ v5785)
  t224 = (v5789 * v5785)
  t225 = (v5800 >> 0x3c)
  t226 = concat(extract<63:8>(v5727), 0xfa)
  t227 = (v5809 >> 0x3a)
  t228 = zext<?>(v5820)
  t229 = (v5813 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
  t230 = (v5823 ^ v5796)
  t231 = (v5830 * v5785)
  t232 = (v5837 ^ v4158)
  t233 = (v5848 - v5777)
  t234 = (v5841 - v5777)
  t235 = (v5878 + v5870)
  t236 = (v5890 ^ v5888)
  t237 = (v5892 * v5888)
  t238 = (v5903 >> 0x3c)
  t239 = concat(extract<63:8>(v5821), 0x2)
  t240 = (v5912 >> 0x2)
  t241 = zext<?>(v5923)
  t242 = (v5916 >> (zext<64>(extract<7:0>(v5905)) & 0x3f))
  t243 = (v5926 ^ v5899)
  t244 = (v5933 * v5888)
  t245 = (v5940 ^ v4638)
  t246 = (v5951 - v5777)
  t247 = (v6004 - v5972)
  t248 = (v6026 + v6018)
  t249 = (v5972 + v5127)
  t250 = (v6052 + v6044)
  t251 = (v6085 - v5559)
  t252 = (v6087 - v2917)
  t253 = (v6103 + v6095)
  t254 = (v6129 + v2945)
  t255 = (v6158 - v6150)
  t256 = (v6168 + v6160)
  t257 = (v6212 * v6170)
  t258 = (v6220 - v6214)
  t259 = (v6238 + v6236)
  t260 = (v6170 - v6214)
  t261 = (v6214 + v6150)
  t262 = (v6295 + v6287)
  t263 = (v6330 & v6326)
  t264 = (v6332 + v6332)
  t265 = (v6326 + v6328)
  t266 = (v6347 - v6339)
  t267 = (v6365 & v6367)
  t268 = (v6355 & v6367)
  t269 = (v6357 & v6367)
  t270 = (v6390 + v2782)
  t271 = (v6392 + 0xffffffffffffff20)
  t272 = -(v6390)
  t273 = (v6414 >> 0x2a)
  t274 = (v6328 >> 0x29)
  t275 = zext<?>(v6430)
  t276 = concat(0x0, (((~(v6449) & ~(v6453)) == 1) ? 0x1 : 0x0))
  t277 = zext<?>(v6470)
  t278 = zext<?>(v6542)
  t279 = zext<?>(v6551)
  t280 = zext<?>(v6560)
  t281 = (v6561 << 0x2a)
  t282 = (v6569 | v6383)
  t283 = (v6602 - v6576)
  t284 = (v6205 * v6604)
  t285 = (v6594 - v6576)
  t286 = (v6616 - v6612)
  t287 = (v6632 + v6624)
  t288 = (v6576 + v6612)
  t289 = (v6650 - v6612)
  t290 = (v6751 * v6753)
  t291 = (v6759 + v6755)
  t292 = (v6761 * v4166)
  t293 = (v6784 * v6753)
  t294 = (v6790 + v6786)
  t295 = (v6819 * v4983)
  t296 = zext<?>(v6850)
  t297 = concat(extract<63:8>(v6851), (((v4890 == 1) ? 0x1 : 0x0) & ((v4796 == 1) ? 0x1 : 0x0)))
  t298 = concat(extract<63:8>(v6851), 0x0)
  t299 = zext<?>(v6880)
  t300 = concat(extract<63:8>(v6881), (((v4487 == 1) ? 0x1 : 0x0) & ((v4384 == 1) ? 0x1 : 0x0)))
  t301 = concat(extract<63:8>(v6881), 0x0)
  t302 = (v7035 * v7043)
  t303 = (v7049 - v7045)
  t304 = (v7065 + v7057)
  t305 = (v7045 + v7033)
  t306 = (v7083 + v7075)
  t307 = (v7146 + v5944)
  t308 = (v7210 + v5681)
  t309 = (v7237 * v7043)
  t310 = (v7245 * v7239)
  t311 = (v7251 + v7247)
  t312 = (v7247 - v7261)
  t313 = (v7265 + v7273)
  t314 = (v7275 * v6949)
  t315 = (v7265 - v7277)
  t316 = (v7289 + v7281)
  t317 = (v7273 + v7303)
  t318 = (v7331 + v7323)
  t319 = (v7241 + v7118)
  t320 = (v7345 + v7261)
  t321 = (v7353 + v7277)
  t322 = (v7393 + v7385)
  t323 = (v7395 + v6494)
  t324 = (v7613 * v7611)
  t325 = (v7619 >> 0x20)
  t326 = (v7628 >> 0x3c)
  t327 = (v7621 >> (zext<64>(extract<7:0>(v7630)) & 0x3f))
  t328 = (v7637 ^ v7615)
  t329 = (v7644 * v7611)
  t330 = (v7651 ^ v7453)
  t331 = (v7679 * v7655)
  t332 = (v7685 ^ v7453)
  t333 = (v7687 ^ v7681)
  t334 = (v7701 * v7655)
  t335 = (v7707 ^ v7703)
  t336 = (v7655 * v7609)
  t337 = (v7746 - v7742)
  t338 = extract<63:56>(v2059)
  t339 = extract<55:48>(v2059)
  t340 = extract<47:40>(v2059)
  t341 = extract<39:32>(v2059)
  t342 = extract<31:24>(v2059)
  t343 = extract<23:16>(v2059)
  t344 = extract<15:8>(v2059)
  t345 = extract<63:56>(v2050)
  t346 = extract<55:48>(v2050)
  t347 = extract<47:40>(v2050)
  t348 = extract<39:32>(v2050)
  t349 = extract<31:24>(v2050)
  t350 = extract<23:16>(v2050)
  t351 = extract<15:8>(v2050)
  t352 = extract<63:56>(v2056)
  t353 = extract<55:48>(v2056)
  t354 = extract<47:40>(v2056)
  t355 = extract<39:32>(v2056)
  t356 = extract<31:24>(v2056)
  t357 = extract<23:16>(v2056)
  t358 = extract<15:8>(v2056)
  t359 = extract<63:56>(v2048)
  t360 = extract<55:48>(v2048)
  t361 = extract<47:40>(v2048)
  t362 = extract<39:32>(v2048)
  t363 = extract<31:24>(v2048)
  t364 = extract<23:16>(v2048)
  t365 = extract<15:8>(v2048)
  t366 = extract<63:56>(v2049)
  t367 = extract<55:48>(v2049)
  t368 = extract<47:40>(v2049)
  t369 = extract<39:32>(v2049)
  t370 = extract<31:24>(v2049)
  t371 = extract<23:16>(v2049)
  t372 = extract<15:8>(v2049)
  t373 = extract<63:56>(v2055)
  t374 = extract<55:48>(v2055)
  t375 = extract<47:40>(v2055)
  t376 = extract<39:32>(v2055)
  t377 = extract<31:24>(v2055)
  t378 = extract<23:16>(v2055)
  t379 = extract<15:8>(v2055)
  t380 = extract<63:56>(v2054)
  t381 = extract<55:48>(v2054)
  t382 = extract<47:40>(v2054)
  t383 = extract<39:32>(v2054)
  t384 = extract<31:24>(v2054)
  t385 = extract<23:16>(v2054)
  t386 = extract<15:8>(v2054)
  t387 = extract<63:56>(v2051)
  t388 = extract<55:48>(v2051)
  t389 = extract<47:40>(v2051)
  t390 = extract<39:32>(v2051)
  t391 = extract<31:24>(v2051)
  t392 = extract<23:16>(v2051)
  t393 = extract<15:8>(v2051)
  t394 = extract<63:56>(v2247)
  t395 = extract<55:48>(v2247)
  t396 = extract<47:40>(v2247)
  t397 = extract<39:32>(v2247)
  t398 = extract<31:24>(v2247)
  t399 = extract<23:16>(v2247)
  t400 = extract<15:8>(v2247)
  t401 = extract<63:56>(v2058)
  t402 = extract<55:48>(v2058)
  t403 = extract<47:40>(v2058)
  t404 = extract<39:32>(v2058)
  t405 = extract<31:24>(v2058)
  t406 = extract<23:16>(v2058)
  t407 = extract<15:8>(v2058)
  t408 = extract<63:56>(v2053)
  t409 = extract<55:48>(v2053)
  t410 = extract<47:40>(v2053)
  t411 = extract<39:32>(v2053)
  t412 = extract<31:24>(v2053)
  t413 = extract<23:16>(v2053)
  t414 = extract<15:8>(v2053)
  t415 = extract<63:56>(v2057)
  t416 = extract<55:48>(v2057)
  t417 = extract<47:40>(v2057)
  t418 = extract<39:32>(v2057)
  t419 = extract<31:24>(v2057)
  t420 = extract<23:16>(v2057)
  t421 = extract<15:8>(v2057)
  t422 = extract<63:56>(v3024)
  t423 = extract<55:48>(v3024)
  t424 = extract<47:40>(v3024)
  t425 = extract<39:32>(v3024)
  t426 = extract<31:24>(v3024)
  t427 = extract<23:16>(v3024)
  t428 = extract<15:8>(v3024)
  t429 = extract<31:0>(v3292)
  t430 = extract<31:0>(v3366)
  t431 = extract<31:0>(v3420)
  t432 = extract<63:56>(v3351)
  t433 = extract<55:48>(v3351)
  t434 = extract<47:40>(v3351)
  t435 = extract<39:32>(v3351)
  t436 = extract<31:24>(v3351)
  t437 = extract<23:16>(v3351)
  t438 = extract<15:8>(v3351)
  t439 = extract<31:0>(v3498)
  t440 = extract<63:56>(v3448)
  t441 = extract<55:48>(v3448)
  t442 = extract<47:40>(v3448)
  t443 = extract<39:32>(v3448)
  t444 = extract<31:24>(v3448)
  t445 = extract<23:16>(v3448)
  t446 = extract<15:8>(v3448)
  t447 = extract<31:0>(v3610)
  t448 = (v3649 - v3656)
  t449 = (extract<31:0>(v3668) & extract<31:0>(v3591))
  t450 = extract<63:56>(v3671)
  t451 = extract<55:48>(v3671)
  t452 = extract<47:40>(v3671)
  t453 = extract<39:32>(v3671)
  t454 = extract<31:24>(v3670)
  t455 = extract<23:16>(v3670)
  t456 = extract<15:8>(v3670)
  t457 = extract<31:0>(v3706)
  t458 = extract<31:0>(v3781)
  t459 = extract<63:56>(v2800)
  t460 = extract<55:48>(v2800)
  t461 = extract<47:40>(v2800)
  t462 = extract<39:32>(v2800)
  t463 = extract<31:24>(v2800)
  t464 = extract<23:16>(v2800)
  t465 = extract<15:8>(v2800)
  t466 = extract<31:0>(v3866)
  t467 = extract<63:56>(v3762)
  t468 = extract<55:48>(v3762)
  t469 = extract<47:40>(v3762)
  t470 = extract<39:32>(v3762)
  t471 = extract<31:24>(v3762)
  t472 = extract<23:16>(v3762)
  t473 = extract<15:8>(v3762)
  t474 = extract<31:0>(v3993)
  t475 = (v4041 - v4048)
  t476 = (0x1 & ((v3972 == 1) ? 0x1 : 0x0))
  t477 = zext<?>(v4062)
  t478 = (extract<31:0>(v4060) & v4063)
  t479 = extract<63:56>(v4067)
  t480 = extract<55:48>(v4067)
  t481 = extract<47:40>(v4067)
  t482 = extract<39:32>(v4067)
  t483 = extract<31:24>(v4066)
  t484 = extract<23:16>(v4066)
  t485 = extract<15:8>(v4066)
  t486 = extract<31:0>(v4106)
  t487 = extract<31:0>(v4181)
  t488 = (v4246 - v4253)
  t489 = extract<63:56>(v4166)
  t490 = extract<55:48>(v4166)
  t491 = extract<47:40>(v4166)
  t492 = extract<39:32>(v4166)
  t493 = extract<31:24>(v4166)
  t494 = extract<23:16>(v4166)
  t495 = extract<15:8>(v4166)
  t496 = extract<31:0>(v4315)
  t497 = extract<63:56>(v4158)
  t498 = extract<55:48>(v4158)
  t499 = extract<47:40>(v4158)
  t500 = extract<39:32>(v4158)
  t501 = extract<31:24>(v4158)
  t502 = extract<23:16>(v4158)
  t503 = extract<15:8>(v4158)
  t504 = (v4358 - v4376)
  t505 = ((v4384 == 1) ? 0x1 : 0x0)
  t506 = extract<31:0>(v4409)
  t507 = extract<31:0>(v4272)
  t508 = (v4465 - v4472)
  t509 = ((v4487 == 1) ? 0x1 : 0x0)
  t510 = extract<31:0>(v4489)
  t511 = extract<31:0>(v4517)
  t512 = extract<31:0>(v4599)
  t513 = (v4673 - v4680)
  t514 = extract<63:56>(v4498)
  t515 = extract<55:48>(v4498)
  t516 = extract<47:40>(v4498)
  t517 = extract<39:32>(v4498)
  t518 = extract<31:24>(v4498)
  t519 = extract<23:16>(v4498)
  t520 = extract<15:8>(v4498)
  t521 = extract<31:0>(v4738)
  t522 = (v4781 - v4788)
  t523 = ((v4796 == 1) ? 0x1 : 0x0)
  t524 = extract<31:0>(v4819)
  t525 = extract<31:0>(v4697)
  t526 = (v4875 - v4882)
  t527 = ((v4890 == 1) ? 0x1 : 0x0)
  t528 = extract<31:0>(v4898)
  t529 = extract<63:56>(v4983)
  t530 = extract<55:48>(v4983)
  t531 = extract<47:40>(v4983)
  t532 = extract<39:32>(v4983)
  t533 = extract<31:24>(v4983)
  t534 = extract<23:16>(v4983)
  t535 = extract<15:8>(v4983)
  t536 = extract<63:56>(v5003)
  t537 = extract<55:48>(v5003)
  t538 = extract<47:40>(v5003)
  t539 = extract<39:32>(v5003)
  t540 = extract<31:24>(v5003)
  t541 = extract<23:16>(v5003)
  t542 = extract<15:8>(v5003)
  t543 = extract<63:56>(v5055)
  t544 = extract<55:48>(v5055)
  t545 = extract<47:40>(v5055)
  t546 = extract<39:32>(v5055)
  t547 = extract<31:24>(v5055)
  t548 = extract<23:16>(v5055)
  t549 = extract<15:8>(v5055)
  t550 = extract<63:56>(v5070)
  t551 = extract<55:48>(v5070)
  t552 = extract<47:40>(v5070)
  t553 = extract<39:32>(v5070)
  t554 = extract<31:24>(v5070)
  t555 = extract<23:16>(v5070)
  t556 = extract<15:8>(v5070)
  t557 = extract<63:56>(v5140)
  t558 = extract<55:48>(v5140)
  t559 = extract<47:40>(v5140)
  t560 = extract<39:32>(v5140)
  t561 = extract<31:24>(v5140)
  t562 = extract<23:16>(v5140)
  t563 = extract<15:8>(v5140)
  t564 = extract<63:56>(v5166)
  t565 = extract<55:48>(v5166)
  t566 = extract<47:40>(v5166)
  t567 = extract<39:32>(v5166)
  t568 = extract<31:24>(v5166)
  t569 = extract<23:16>(v5166)
  t570 = extract<15:8>(v5166)
  t571 = extract<63:56>(v5179)
  t572 = extract<55:48>(v5179)
  t573 = extract<47:40>(v5179)
  t574 = extract<39:32>(v5179)
  t575 = extract<31:24>(v5179)
  t576 = extract<23:16>(v5179)
  t577 = extract<15:8>(v5179)
  t578 = extract<63:56>(v5192)
  t579 = extract<55:48>(v5192)
  t580 = extract<47:40>(v5192)
  t581 = extract<39:32>(v5192)
  t582 = extract<31:24>(v5192)
  t583 = extract<23:16>(v5192)
  t584 = extract<15:8>(v5192)
  t585 = extract<63:56>(v5205)
  t586 = extract<55:48>(v5205)
  t587 = extract<47:40>(v5205)
  t588 = extract<39:32>(v5205)
  t589 = extract<31:24>(v5205)
  t590 = extract<23:16>(v5205)
  t591 = extract<15:8>(v5205)
  t592 = (v5256 - 0x10)
  t593 = (extract<31:0>(v5245) + zext<?>(v5265))
  t594 = extract<63:56>(v5375)
  t595 = extract<55:48>(v5375)
  t596 = extract<47:40>(v5375)
  t597 = extract<39:32>(v5375)
  t598 = extract<31:24>(v5375)
  t599 = extract<23:16>(v5375)
  t600 = extract<15:8>(v5375)
  t601 = extract<31:0>(v5597)
  t602 = extract<31:0>(v5653)
  t603 = extract<63:56>(v5681)
  t604 = extract<55:48>(v5681)
  t605 = extract<47:40>(v5681)
  t606 = extract<39:32>(v5681)
  t607 = extract<31:24>(v5681)
  t608 = extract<23:16>(v5681)
  t609 = extract<15:8>(v5681)
  t610 = extract<31:0>(v5802)
  t611 = extract<31:0>(v5905)
  t612 = extract<63:56>(v5944)
  t613 = extract<55:48>(v5944)
  t614 = extract<47:40>(v5944)
  t615 = extract<39:32>(v5944)
  t616 = extract<31:24>(v5944)
  t617 = extract<23:16>(v5944)
  t618 = extract<15:8>(v5944)
  t619 = extract<63:56>(v6066)
  t620 = extract<55:48>(v6066)
  t621 = extract<47:40>(v6066)
  t622 = extract<39:32>(v6066)
  t623 = extract<31:24>(v6066)
  t624 = extract<23:16>(v6066)
  t625 = extract<15:8>(v6066)
  t626 = (extract<31:0>(v6423) & 0x345592)
  t627 = (v6383 - v6376)
  t628 = (extract<31:0>(v6455) | v6430)
  t629 = (v6376 - v6369)
  t630 = extract<63:56>(v6494)
  t631 = extract<55:48>(v6494)
  t632 = extract<47:40>(v6494)
  t633 = extract<39:32>(v6494)
  t634 = extract<31:24>(v6494)
  t635 = extract<23:16>(v6494)
  t636 = extract<15:8>(v6494)
  t637 = extract<63:56>(v6507)
  t638 = extract<55:48>(v6507)
  t639 = extract<47:40>(v6507)
  t640 = extract<39:32>(v6507)
  t641 = extract<31:24>(v6507)
  t642 = extract<23:16>(v6507)
  t643 = extract<15:8>(v6507)
  t644 = extract<63:56>(v6133)
  t645 = extract<55:48>(v6133)
  t646 = extract<47:40>(v6133)
  t647 = extract<39:32>(v6133)
  t648 = extract<31:24>(v6133)
  t649 = extract<23:16>(v6133)
  t650 = extract<15:8>(v6133)
  t651 = extract<63:56>(v6318)
  t652 = extract<55:48>(v6318)
  t653 = extract<47:40>(v6318)
  t654 = extract<39:32>(v6318)
  t655 = extract<31:24>(v6318)
  t656 = extract<23:16>(v6318)
  t657 = extract<15:8>(v6318)
  t658 = (extract<31:0>(v6416) + zext<?>(v6480))
  t659 = (v6542 - v6470)
  t660 = (v6551 + 0x1a2ac9)
  t661 = extract<63:56>(v6686)
  t662 = extract<55:48>(v6686)
  t663 = extract<47:40>(v6686)
  t664 = extract<39:32>(v6686)
  t665 = extract<31:24>(v6686)
  t666 = extract<23:16>(v6686)
  t667 = extract<15:8>(v6686)
  t668 = extract<63:56>(v6705)
  t669 = extract<55:48>(v6705)
  t670 = extract<47:40>(v6705)
  t671 = extract<39:32>(v6705)
  t672 = extract<31:24>(v6705)
  t673 = extract<23:16>(v6705)
  t674 = extract<15:8>(v6705)
  t675 = extract<63:56>(v6732)
  t676 = extract<55:48>(v6732)
  t677 = extract<47:40>(v6732)
  t678 = extract<39:32>(v6732)
  t679 = extract<31:24>(v6732)
  t680 = extract<23:16>(v6732)
  t681 = extract<15:8>(v6732)
  t682 = extract<63:56>(v6769)
  t683 = extract<55:48>(v6769)
  t684 = extract<47:40>(v6769)
  t685 = extract<39:32>(v6769)
  t686 = extract<31:24>(v6769)
  t687 = extract<23:16>(v6769)
  t688 = extract<15:8>(v6769)
  t689 = extract<63:56>(v6831)
  t690 = extract<55:48>(v6831)
  t691 = extract<47:40>(v6831)
  t692 = extract<39:32>(v6831)
  t693 = extract<31:24>(v6831)
  t694 = extract<23:16>(v6831)
  t695 = extract<15:8>(v6831)
  t696 = extract<63:56>(v7099)
  t697 = extract<55:48>(v7099)
  t698 = extract<47:40>(v7099)
  t699 = extract<39:32>(v7099)
  t700 = extract<31:24>(v7099)
  t701 = extract<23:16>(v7099)
  t702 = extract<15:8>(v7099)
  t703 = extract<63:56>(v7218)
  t704 = extract<55:48>(v7218)
  t705 = extract<47:40>(v7218)
  t706 = extract<39:32>(v7218)
  t707 = extract<31:24>(v7218)
  t708 = extract<23:16>(v7218)
  t709 = extract<15:8>(v7218)
  t710 = extract<63:56>(v7459)
  t711 = extract<55:48>(v7459)
  t712 = extract<47:40>(v7459)
  t713 = extract<39:32>(v7459)
  t714 = extract<31:24>(v7459)
  t715 = extract<23:16>(v7459)
  t716 = extract<15:8>(v7459)
  t717 = extract<63:56>(v7463)
  t718 = extract<55:48>(v7463)
  t719 = extract<47:40>(v7463)
  t720 = extract<39:32>(v7463)
  t721 = extract<31:24>(v7463)
  t722 = extract<23:16>(v7463)
  t723 = extract<15:8>(v7463)
  t724 = extract<63:56>(v7483)
  t725 = extract<55:48>(v7483)
  t726 = extract<47:40>(v7483)
  t727 = extract<39:32>(v7483)
  t728 = extract<31:24>(v7483)
  t729 = extract<23:16>(v7483)
  t730 = extract<15:8>(v7483)
  t731 = extract<63:56>(v7479)
  t732 = extract<55:48>(v7479)
  t733 = extract<47:40>(v7479)
  t734 = extract<39:32>(v7479)
  t735 = extract<31:24>(v7479)
  t736 = extract<23:16>(v7479)
  t737 = extract<15:8>(v7479)
  t738 = extract<63:56>(v7437)
  t739 = extract<55:48>(v7437)
  t740 = extract<47:40>(v7437)
  t741 = extract<39:32>(v7437)
  t742 = extract<31:24>(v7437)
  t743 = extract<23:16>(v7437)
  t744 = extract<15:8>(v7437)
  t745 = extract<63:56>(v7471)
  t746 = extract<55:48>(v7471)
  t747 = extract<47:40>(v7471)
  t748 = extract<39:32>(v7471)
  t749 = extract<31:24>(v7471)
  t750 = extract<23:16>(v7471)
  t751 = extract<15:8>(v7471)
  t752 = extract<7:0>(v7748)
  t753 = (0x2 * extract<7:0>(v7748))
  t754 = (0x3 * extract<7:0>(v7748))
  t755 = (0x4 * extract<7:0>(v7748))
  t756 = (0x5 * extract<7:0>(v7748))
  t757 = (0x6 * extract<7:0>(v7748))
  t758 = (0x7 * extract<7:0>(v7748))
  t759 = (0x8 * extract<7:0>(v7748))
  t760 = (0x9 * extract<7:0>(v7748))
  t761 = (0xa * extract<7:0>(v7748))
  t762 = (0xb * extract<7:0>(v7748))
  t763 = (0xc * extract<7:0>(v7748))
  t764 = (0xd * extract<7:0>(v7748))
  t765 = (0xe * extract<7:0>(v7748))
  t766 = (0xf * extract<7:0>(v7748))
  t767 = (0x10 * extract<7:0>(v7748))
  t768 = (0x11 * extract<7:0>(v7748))
  t769 = (0x12 * extract<7:0>(v7748))
  t770 = (0x13 * extract<7:0>(v7748))
  t771 = (0x14 * extract<7:0>(v7748))
  t772 = (0x15 * extract<7:0>(v7748))
  t773 = (0x16 * extract<7:0>(v7748))
  t774 = (0x17 * extract<7:0>(v7748))
  t775 = (0x18 * extract<7:0>(v7748))
  t776 = (0x19 * extract<7:0>(v7748))
  t777 = (0x1a * extract<7:0>(v7748))
  t778 = (0x1b * extract<7:0>(v7748))
  t779 = (0x1c * extract<7:0>(v7748))
  t780 = (0x1d * extract<7:0>(v7748))
  t781 = (0x1e * extract<7:0>(v7748))
  t782 = (0x1f * extract<7:0>(v7748))
  t783 = (0x20 * extract<7:0>(v7748))
  t784 = (0x21 * extract<7:0>(v7748))
  t785 = (0x22 * extract<7:0>(v7748))
  t786 = (0x23 * extract<7:0>(v7748))
  t787 = (0x24 * extract<7:0>(v7748))
  t788 = (0x25 * extract<7:0>(v7748))
  t789 = (0x26 * extract<7:0>(v7748))
  t790 = (0x27 * extract<7:0>(v7748))
  t791 = (0x28 * extract<7:0>(v7748))
  t792 = (0x29 * extract<7:0>(v7748))
  t793 = (0x2a * extract<7:0>(v7748))
  t794 = (0x2b * extract<7:0>(v7748))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816a905f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181041d96: mov rbp, rsp
    rbp = v2770;

    // 0x181041da0: mov r15, r12
    r15 = v2673;

    // 0x181041da3: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x181041db2: mov rax, rdx
    rax = v2794;

    // 0x181041db5: mov r12, rdx
    r12 = v2794;

    // 0x181041db8: sub rax, r8
    rax = t1;

    // 0x181041dbb: mov r13, qword ptr [r15 + 0x198]
    r13 = v2731;

    // 0x181041de6: imul rax, rsi
    rax = v2802;

    // 0x181041dea: mov r14, rsi
    r14 = v2843;

    // 0x181041e17: mov r9, rsi
    r9 = v2898;

    // 0x181041e1a: mov rsi, qword ptr [r15 + 0xc0]
    rsi = v2398;

    // 0x181041e56: sub rdx, rax
    rdx = t2;

    // 0x181041e5d: add rdx, rax
    rdx = v2845;

    // 0x181041e76: lea rax, [rdx + rbp]
    rax = t3;

    // 0x181041e7a: add rax, -0xe0
    rax = t4;

    // 0x181041e84: neg rdx
    rdx = t5;

    // 0x181041ecb: add rdx, rsi
    rdx = v3077;

    // 0x181041ee0: mov rbx, r9
    rbx = v2900;

    // 0x181041f07: add rdx, rcx
    rdx = v3149;

    // 0x181041f2f: imul r8, qword ptr [r15 + 0x138]
    r8 = t6;

    // 0x181041f41: mov rcx, r8
    rcx = v3246;

    // 0x181041f44: and rcx, rax
    rcx = t7;

    // 0x181041f47: mov rdi, qword ptr [r15 + 0x170]
    rdi = v2411;

    // 0x181041f55: lea rsi, [r8 + rdi]
    rsi = v3246;

    // 0x181041f59: and rsi, rax
    rsi = t8;

    // 0x181041f5c: mov rax, rdi
    rax = v3261;

    // 0x181041f63: shr r8, 0x22
    r8 = t9;

    // 0x181041f6a: adc r8d, eax
    r8 = t10;

    // 0x181041f6d: shl r8, 0x22
    r8 = t11;

    // 0x181041f71: or r8, rsi
    r8 = t12;

    // 0x181041f89: mov rdi, r8
    rdi = v3323;

    // 0x181041f8c: mov rdx, r8
    rdx = v3323;

    // 0x181041f8f: xor rdi, rsi
    rdi = t13;

    // 0x181041f92: imul rdi, rsi
    rdi = t14;

    // 0x181041f96: mov rax, rdi
    rax = v3360;

    // 0x181041f99: shr rax, 0x3c
    rax = t15;

    // 0x181041f9d: mov r8, rdi
    r8 = v3360;

    // 0x181041fa3: shr r8, cl
    r8 = t16;

    // 0x181041fa6: mov ecx, eax
    rcx = t17;

    // 0x181041fa8: shr r8, cl
    r8 = t18;

    // 0x181041fab: xor r8, rdi
    r8 = t19;

    // 0x181041fae: mov r10, r8
    r10 = v3394;

    // 0x181041fbb: mov r9, rdx
    r9 = v3351;

    // 0x181041fbe: xor r9, r8
    r9 = t20;

    // 0x181041fc1: imul r9, r8
    r9 = t21;

    // 0x181041fc5: mov rax, r9
    rax = v3414;

    // 0x181041fc8: shr rax, 0x3c
    rax = t22;

    // 0x181041fcc: mov rdi, r9
    rdi = v3414;

    // 0x181041fd2: shr rdi, cl
    rdi = t23;

    // 0x181041fd5: mov ecx, eax
    rcx = t24;

    // 0x181041fd7: shr rdi, cl
    rdi = t25;

    // 0x181041fda: imul r10, rsi
    r10 = t26;

    // 0x181041fde: xor rdi, r9
    rdi = t27;

    // 0x181041fe1: imul rdi, r8
    rdi = t28;

    // 0x181041fe5: xor rdi, r10
    rdi = t29;

    // 0x181041ff2: mov r8, rdx
    r8 = v3351;

    // 0x181041ffc: xor r8, rsi
    r8 = t30;

    // 0x181041fff: imul r8, rsi
    r8 = t31;

    // 0x181042003: mov rax, r8
    rax = v3492;

    // 0x181042006: shr rax, 0x3c
    rax = t32;

    // 0x18104200a: mov r9, r8
    r9 = v3492;

    // 0x181042014: shr r9, cl
    r9 = t33;

    // 0x181042017: mov ecx, eax
    rcx = t34;

    // 0x181042019: shr r9, cl
    r9 = t35;

    // 0x181042026: xor rax, rdi
    rax = t36;

    // 0x181042029: xor r9, r8
    r9 = t37;

    // 0x18104202c: imul r9, rsi
    r9 = t38;

    // 0x181042030: xor r9, r10
    r9 = t39;

    // 0x181042041: xor rcx, r9
    rcx = t40;

    // 0x181042046: or rcx, rax
    rcx = t41;

    // 0x181042049: sete sil
    rsi = t42;

    // 0x181042057: mov r8, rdx
    r8 = v3351;

    // 0x18104205a: xor r8, rdi
    r8 = t43;

    // 0x18104205d: imul r8, rdi
    r8 = t44;

    // 0x181042061: mov rax, r8
    rax = v3604;

    // 0x181042064: shr rax, 0x3c
    rax = t45;

    // 0x181042068: mov r9, r8
    r9 = v3604;

    // 0x18104206e: shr r9, cl
    r9 = t46;

    // 0x181042071: mov ecx, eax
    rcx = t47;

    // 0x181042073: shr r9, cl
    r9 = t48;

    // 0x181042076: xor r9, r8
    r9 = t49;

    // 0x181042079: imul r9, rdi
    r9 = t50;

    // 0x18104207d: xor r9, r10
    r9 = t51;

    // 0x181042092: sete al
    rax = t52;

    // 0x181042095: and eax, esi
    rax = t53;

    // 0x1810420a5: mov rdi, r12
    rdi = v2800;

    // 0x1810420a8: xor rdi, rsi
    rdi = t54;

    // 0x1810420ab: imul rdi, rsi
    rdi = t55;

    // 0x1810420af: mov rax, rdi
    rax = v3700;

    // 0x1810420b2: shr rax, 0x3c
    rax = t56;

    // 0x1810420bf: mov rdx, rdi
    rdx = v3700;

    // 0x1810420c5: shr rdx, cl
    rdx = t57;

    // 0x1810420c8: mov ecx, eax
    rcx = t58;

    // 0x1810420ca: shr rdx, cl
    rdx = t59;

    // 0x1810420cd: xor rdx, rdi
    rdx = t60;

    // 0x1810420d0: imul rdx, rsi
    rdx = t61;

    // 0x1810420d4: mov r10, rdx
    r10 = v3758;

    // 0x1810420e1: mov rdi, r12
    rdi = v2800;

    // 0x1810420e4: xor rdi, rsi
    rdi = t62;

    // 0x1810420e7: imul rdi, rsi
    rdi = t63;

    // 0x1810420eb: mov rax, rdi
    rax = v3775;

    // 0x1810420ee: shr rax, 0x3c
    rax = t64;

    // 0x1810420f2: mov r8, rdi
    r8 = v3775;

    // 0x1810420fb: shr r8, cl
    r8 = t65;

    // 0x1810420fe: mov ecx, eax
    rcx = t66;

    // 0x181042100: shr r8, cl
    r8 = t67;

    // 0x181042103: xor r8, rdi
    r8 = t68;

    // 0x181042106: imul r8, rsi
    r8 = t69;

    // 0x18104210a: xor r8, r10
    r8 = t70;

    // 0x181042117: xor rsi, r8
    rsi = t71;

    // 0x181042124: mov r8, r12
    r8 = v2800;

    // 0x18104212e: xor r8, rdi
    r8 = t72;

    // 0x181042131: imul r8, rdi
    r8 = t73;

    // 0x181042135: mov rax, r8
    rax = v3860;

    // 0x181042138: shr rax, 0x3c
    rax = t74;

    // 0x18104213c: mov r9, r8
    r9 = v3860;

    // 0x181042144: shr r9, cl
    r9 = t75;

    // 0x181042147: mov ecx, eax
    rcx = t76;

    // 0x181042149: shr r9, cl
    r9 = t77;

    // 0x18104214c: xor r9, r8
    r9 = t78;

    // 0x18104214f: imul r9, rdi
    r9 = t79;

    // 0x18104215a: xor r9, r10
    r9 = t80;

    // 0x181042167: xor rax, r9
    rax = t81;

    // 0x181042178: or rax, rsi
    rax = t82;

    // 0x18104217b: sete sil
    rsi = t83;

    // 0x181042189: mov r8, r12
    r8 = v2800;

    // 0x18104218c: xor r8, rdi
    r8 = t84;

    // 0x18104218f: imul r8, rdi
    r8 = t85;

    // 0x181042193: mov rax, r8
    rax = v3987;

    // 0x181042196: shr rax, 0x3c
    rax = t86;

    // 0x18104219a: mov r9, r8
    r9 = v3987;

    // 0x18104219f: shr r9, cl
    r9 = t87;

    // 0x1810421a2: mov ecx, eax
    rcx = t88;

    // 0x1810421a4: shr r9, cl
    r9 = t89;

    // 0x1810421a7: xor r9, r8
    r9 = t90;

    // 0x1810421aa: imul r9, rdi
    r9 = t91;

    // 0x1810421b1: and al, sil
    rax = t92;

    // 0x1810421b4: xor r9, r10
    r9 = t93;

    // 0x1810421c9: sete cl
    rcx = t94;

    // 0x1810421cc: movzx eax, al
    rax = t95;

    // 0x1810421cf: and ecx, eax
    rcx = t96;

    // 0x1810421d5: mov rax, qword ptr [r15 + 0xf0]
    rax = v2247;

    // 0x1810421e6: mov rdi, rax
    rdi = v4085;

    // 0x1810421e9: mov r8, rax
    r8 = v4085;

    // 0x1810421ec: xor rdi, rsi
    rdi = t97;

    // 0x1810421ef: imul rdi, rsi
    rdi = t98;

    // 0x1810421f3: mov rax, rdi
    rax = v4100;

    // 0x1810421f6: shr rax, 0x3c
    rax = t99;

    // 0x181042203: mov r9, rdi
    r9 = v4100;

    // 0x181042208: shr r9, cl
    r9 = t100;

    // 0x18104220b: mov ecx, eax
    rcx = t101;

    // 0x18104220d: shr r9, cl
    r9 = t102;

    // 0x181042210: xor r9, rdi
    r9 = t103;

    // 0x181042213: imul r9, rsi
    r9 = t104;

    // 0x181042221: mov rdi, r8
    rdi = v4091;

    // 0x181042224: mov r10, r8
    r10 = v4091;

    // 0x181042227: xor rdi, rsi
    rdi = t105;

    // 0x18104222a: imul rdi, rsi
    rdi = t106;

    // 0x18104222e: mov rax, rdi
    rax = v4175;

    // 0x181042231: shr rax, 0x3c
    rax = t107;

    // 0x181042235: mov r8, rdi
    r8 = v4175;

    // 0x18104223a: shr r8, cl
    r8 = t108;

    // 0x18104223d: mov ecx, eax
    rcx = t109;

    // 0x18104223f: shr r8, cl
    r8 = t110;

    // 0x181042242: xor r8, rdi
    r8 = t111;

    // 0x181042245: imul r8, rsi
    r8 = t112;

    // 0x181042249: mov r12, rbx
    r12 = v3145;

    // 0x18104225c: xor r8, r9
    r8 = t113;

    // 0x18104226e: sete sil
    rsi = t114;

    // 0x181042272: mov r11, rsi
    r11 = v4270;

    // 0x181042286: mov r8, r10
    r8 = v4166;

    // 0x181042289: mov rax, r10
    rax = v4166;

    // 0x181042293: xor r8, rsi
    r8 = t115;

    // 0x181042296: imul r8, rsi
    r8 = t116;

    // 0x18104229a: mov rdi, r8
    rdi = v4309;

    // 0x18104229d: shr rdi, 0x3c
    rdi = t117;

    // 0x1810422a1: mov r10, r8
    r10 = v4309;

    // 0x1810422a9: shr r10, cl
    r10 = t118;

    // 0x1810422ac: mov ecx, edi
    rcx = t119;

    // 0x1810422ae: shr r10, cl
    r10 = t120;

    // 0x1810422b1: xor r10, r8
    r10 = t121;

    // 0x1810422b4: imul r10, rsi
    r10 = t122;

    // 0x1810422b8: xor r10, r9
    r10 = t123;

    // 0x1810422cf: sete r14b
    r14 = t124;

    // 0x1810422e1: mov r8, rax
    r8 = v4289;

    // 0x1810422e4: xor r8, rsi
    r8 = t125;

    // 0x1810422e7: imul r8, rsi
    r8 = t126;

    // 0x1810422eb: mov rdi, r8
    rdi = v4403;

    // 0x1810422ee: shr rdi, 0x3c
    rdi = t127;

    // 0x1810422f2: mov r10, r8
    r10 = v4403;

    // 0x1810422f7: shr r10, cl
    r10 = t128;

    // 0x1810422fa: mov ecx, edi
    rcx = t129;

    // 0x1810422fc: shr r10, cl
    r10 = t130;

    // 0x1810422ff: xor r10, r8
    r10 = t131;

    // 0x181042302: imul r10, rsi
    r10 = t132;

    // 0x181042306: mov esi, r11d
    rsi = t133;

    // 0x181042309: and sil, r14b
    rsi = t134;

    // 0x18104230c: and sil, r12b
    rsi = t135;

    // 0x18104230f: xor r10, r9
    r10 = t136;

    // 0x181042321: sete al
    rax = t137;

    // 0x18104232a: mov rdx, qword ptr [r15 + 0xc8]
    rdx = v2051;

    // 0x18104233b: mov r10, rdx
    r10 = v4498;

    // 0x18104233e: xor r10, r11
    r10 = t138;

    // 0x181042341: imul r10, r11
    r10 = t139;

    // 0x181042345: mov r8, r10
    r8 = v4511;

    // 0x181042348: shr r8, 0x3c
    r8 = t140;

    // 0x18104234c: mov rbx, r13
    rbx = v2810;

    // 0x18104235e: mov rdi, r10
    rdi = v4511;

    // 0x181042364: shr rdi, cl
    rdi = t141;

    // 0x181042367: mov ecx, r8d
    rcx = t142;

    // 0x18104236a: shr rdi, cl
    rdi = t143;

    // 0x18104236d: xor rdi, r10
    rdi = t144;

    // 0x18104237a: mov r13, rdx
    r13 = v4498;

    // 0x18104237d: xor r13, r14
    r13 = t145;

    // 0x181042380: imul r13, r14
    r13 = t146;

    // 0x181042384: mov r8, r13
    r8 = v4593;

    // 0x181042387: shr r8, 0x3c
    r8 = t147;

    // 0x18104238b: mov r10, r13
    r10 = v4593;

    // 0x181042391: shr r10, cl
    r10 = t148;

    // 0x181042394: mov ecx, r8d
    rcx = t149;

    // 0x181042397: shr r10, cl
    r10 = t150;

    // 0x18104239a: imul rdi, r11
    rdi = t151;

    // 0x18104239e: xor r10, r13
    r10 = t152;

    // 0x1810423a1: imul r10, r14
    r10 = t153;

    // 0x1810423b5: mov r13, qword ptr [rbp - 0x28]
    r13 = v3009;

    // 0x1810423bc: xor rdi, r10
    rdi = t154;

    // 0x1810423ce: sete al
    rax = t155;

    // 0x1810423e9: mov r11, rdx
    r11 = v4498;

    // 0x1810423ec: xor r11, rdi
    r11 = t156;

    // 0x1810423ef: imul r11, rdi
    r11 = t157;

    // 0x1810423f3: mov r8, r11
    r8 = v4732;

    // 0x1810423f6: shr r8, 0x3c
    r8 = t158;

    // 0x1810423fa: mov r14, r11
    r14 = v4732;

    // 0x181042404: shr r14, cl
    r14 = t159;

    // 0x181042407: mov ecx, r8d
    rcx = t160;

    // 0x18104240a: shr r14, cl
    r14 = t161;

    // 0x18104240d: xor r14, r11
    r14 = t162;

    // 0x181042410: imul r14, rdi
    r14 = t163;

    // 0x181042414: xor r14, r10
    r14 = t164;

    // 0x181042424: sete dil
    rdi = t165;

    // 0x181042436: xor rdx, rbx
    rdx = t166;

    // 0x181042439: imul rdx, rbx
    rdx = t167;

    // 0x18104243d: mov r8, rdx
    r8 = v4813;

    // 0x181042440: shr r8, 0x3c
    r8 = t168;

    // 0x181042444: mov r14, rdx
    r14 = v4813;

    // 0x18104244a: shr r14, cl
    r14 = t169;

    // 0x18104244d: mov ecx, r8d
    rcx = t170;

    // 0x181042450: shr r14, cl
    r14 = t171;

    // 0x181042453: xor r14, rdx
    r14 = t172;

    // 0x181042456: imul r14, rbx
    r14 = t173;

    // 0x18104245a: mov ecx, eax
    rcx = t174;

    // 0x18104245c: and cl, dil
    rcx = t175;

    // 0x18104245f: and cl, r13b
    rcx = t176;

    // 0x181042462: xor r14, r10
    r14 = t177;

    // 0x181042481: sete al
    rax = t178;

    // 0x18104249b: or rcx, rax
    rcx = v4927;

    // 0x1810424aa: mov rdx, r12
    rdx = v4958;

    // 0x1810424ad: or rdx, qword ptr [rbp - 0x78]
    rdx = v3949;

    // 0x1810424b1: or rdx, r9
    rdx = v4962;

    // 0x1810424b4: or rdx, rcx
    rdx = v4969;

    // 0x1810424b7: or rdx, qword ptr [rbp - 0x70]
    rdx = t179;

    // 0x1810424c2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3671;

    // 0x1810424c6: or rcx, rdx
    rcx = t180;

    // 0x1810424da: imul rax, rcx
    rax = t181;

    // 0x1810424e8: add rdx, rax
    rdx = t182;

    // 0x1810424f5: imul rax, rcx
    rax = t183;

    // 0x181042503: add rcx, rax
    rcx = t184;

    // 0x181042509: imul rdx, qword ptr [r15 + 8]
    rdx = t185;

    // 0x181042515: imul rcx, qword ptr [r15 + 0xa0]
    rcx = t186;

    // 0x181042524: mov rax, qword ptr [rbp - 0x90]
    rax = v3077;

    // 0x181042539: mov rax, qword ptr [rbp - 0x88]
    rax = v3098;

    // 0x18104254e: mov rax, qword ptr [r15]
    rax = v2710;

    // 0x181042555: mov rax, qword ptr [r15 + 0x38]
    rax = v2050;

    // 0x181042560: mov rax, qword ptr [r15 + 0x50]
    rax = v2234;

    // 0x18104256b: mov rax, qword ptr [r15 + 0x78]
    rax = v2048;

    // 0x181042576: mov rax, qword ptr [r15 + 0x80]
    rax = v2049;

    // 0x181042584: mov rax, qword ptr [r15 + 0xb8]
    rax = v2054;

    // 0x181042592: mov rax, qword ptr [r15 + 0x178]
    rax = v2057;

    // 0x1810425a0: mov rax, qword ptr [rbp - 0x40]
    rax = v3024;

    // 0x1810425a4: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3051;

    // 0x1810425ac: mov r13, qword ptr [rbp - 0xf8]
    r13 = v2800;

    // 0x1810425b3: mov rcx, r13
    rcx = v5241;

    // 0x1810425b6: shr rcx, 0x2a
    rcx = t187;

    // 0x1810425ba: lea rax, [r13 + 0x10]
    rax = t188;

    // 0x1810425c8: and rax, rdx
    rax = t189;

    // 0x1810425cf: adc ecx, 0
    rcx = t190;

    // 0x1810425d2: shl rcx, 0x2a
    rcx = t191;

    // 0x1810425dd: sub rax, r8
    rax = t192;

    // 0x1810425e0: add rax, rcx
    rax = t193;

    // 0x1810425e3: imul rax, qword ptr [rbp - 0x30]
    rax = v5297;

    // 0x1810425f2: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2810;

    // 0x1810425f9: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2902;

    // 0x181042600: mov rdx, rdi
    rdx = v5320;

    // 0x181042609: sub rdx, rax
    rdx = t194;

    // 0x18104261a: add rcx, rdx
    rcx = t195;

    // 0x18104261d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3145;

    // 0x181042628: add rcx, rax
    rcx = v5305;

    // 0x181042671: add rcx, rdx
    rcx = v5451;

    // 0x181042685: mov rax, r8
    rax = v5287;

    // 0x1810426ab: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2868;

    // 0x1810426af: or r14, rdx
    r14 = v5531;

    // 0x1810426b2: or rdx, qword ptr [rbp - 0x28]
    rdx = v5531;

    // 0x1810426b6: imul rdx, rcx
    rdx = v5503;

    // 0x1810426bd: mov rbx, rdi
    rbx = v5320;

    // 0x1810426d4: mov rax, qword ptr [rbp - 0x118]
    rax = v3351;

    // 0x1810426db: xor rax, rdx
    rax = t196;

    // 0x1810426de: imul rax, rdx
    rax = t197;

    // 0x1810426e2: mov r8, rax
    r8 = v5591;

    // 0x1810426e5: shr r8, 0x3c
    r8 = t198;

    // 0x1810426e9: mov rsi, rax
    rsi = v5591;

    // 0x1810426ef: shr rsi, cl
    rsi = t199;

    // 0x1810426f2: mov ecx, r8d
    rcx = t200;

    // 0x1810426f5: shr rsi, cl
    rsi = t201;

    // 0x1810426f8: xor rsi, rax
    rsi = t202;

    // 0x1810426fb: imul rsi, rdx
    rsi = t203;

    // 0x181042709: mov rax, r13
    rax = v5241;

    // 0x18104270c: xor rax, r8
    rax = t204;

    // 0x18104270f: imul rax, r8
    rax = t205;

    // 0x181042713: mov rdx, rax
    rdx = v5647;

    // 0x181042716: shr rdx, 0x3c
    rdx = t206;

    // 0x18104271a: mov r13, rax
    r13 = v5647;

    // 0x18104271d: mov cl, byte ptr [rbp - 3]
    rcx = t207;

    // 0x181042720: shr r13, cl
    r13 = t208;

    // 0x181042723: mov ecx, edx
    rcx = t209;

    // 0x181042725: shr r13, cl
    r13 = t210;

    // 0x181042728: xor rsi, qword ptr [rbp - 0x50]
    rsi = t211;

    // 0x181042730: xor r13, rax
    r13 = t212;

    // 0x181042733: imul r13, r8
    r13 = t213;

    // 0x181042737: xor r13, qword ptr [rbp - 0x160]
    r13 = t214;

    // 0x181042748: add rcx, rsi
    rcx = t215;

    // 0x18104274b: imul rcx, qword ptr [rbp - 0x80]
    rcx = t216;

    // 0x18104275a: sub rdx, rcx
    rdx = t217;

    // 0x18104275d: imul rdx, qword ptr [rbp - 0x78]
    rdx = v5733;

    // 0x181042762: add rdx, rcx
    rdx = t218;

    // 0x181042765: sub r13, rdx
    r13 = t219;

    // 0x181042772: add r15, r13
    r15 = t220;

    // 0x181042775: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4067;

    // 0x181042779: imul r15, rdi
    r15 = t221;

    // 0x18104277d: add r15, rdx
    r15 = t222;

    // 0x18104278a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4166;

    // 0x181042791: xor rdx, r8
    rdx = t223;

    // 0x181042794: imul rdx, r8
    rdx = t224;

    // 0x181042798: mov rax, rdx
    rax = v5796;

    // 0x18104279b: shr rax, 0x3c
    rax = t225;

    // 0x18104279f: mov r13, rdx
    r13 = v5796;

    // 0x1810427a2: mov cl, byte ptr [rbp - 2]
    rcx = t226;

    // 0x1810427a5: shr r13, cl
    r13 = t227;

    // 0x1810427a8: mov ecx, eax
    rcx = t228;

    // 0x1810427aa: shr r13, cl
    r13 = t229;

    // 0x1810427ad: xor r13, rdx
    r13 = t230;

    // 0x1810427b0: imul r13, r8
    r13 = t231;

    // 0x1810427b4: xor r13, qword ptr [rbp - 0x128]
    r13 = t232;

    // 0x1810427c5: sub rax, r15
    rax = t233;

    // 0x1810427cc: sub r13, r15
    r13 = t234;

    // 0x1810427cf: sub r13, rax
    r13 = v5862;

    // 0x1810427dc: add r9, r13
    r9 = t235;

    // 0x1810427e9: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4498;

    // 0x1810427f0: xor rdx, r13
    rdx = t236;

    // 0x1810427f3: imul rdx, r13
    rdx = t237;

    // 0x1810427f7: mov rsi, rdx
    rsi = v5899;

    // 0x1810427fa: shr rsi, 0x3c
    rsi = t238;

    // 0x1810427fe: mov r8, rdx
    r8 = v5899;

    // 0x181042801: mov cl, byte ptr [rbp - 1]
    rcx = t239;

    // 0x181042804: shr r8, cl
    r8 = t240;

    // 0x181042807: mov ecx, esi
    rcx = t241;

    // 0x181042809: shr r8, cl
    r8 = t242;

    // 0x18104280c: xor r8, rdx
    r8 = t243;

    // 0x18104280f: imul r8, r13
    r8 = t244;

    // 0x181042813: xor r8, r10
    r8 = t245;

    // 0x181042816: mov rdx, r8
    rdx = v5944;

    // 0x18104281d: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4644;

    // 0x18104282c: add rcx, r15
    rcx = v5777;

    // 0x18104282f: sub rdx, r15
    rdx = t246;

    // 0x181042832: sub rdx, rax
    rdx = v5980;

    // 0x181042835: sub rdx, r9
    rdx = v5988;

    // 0x181042842: sub rax, rcx
    rax = t247;

    // 0x18104284a: sub rdx, rax
    rdx = v5996;

    // 0x181042857: add rsi, rdx
    rsi = t248;

    // 0x18104285a: add rcx, qword ptr [rbp - 0x10]
    rcx = t249;

    // 0x18104285e: add rcx, rax
    rcx = v6036;

    // 0x18104286b: add rax, rcx
    rax = t250;

    // 0x181042873: add rax, rsi
    rax = v6054;

    // 0x18104287a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5140;

    // 0x181042881: sub rcx, rbx
    rcx = t251;

    // 0x181042884: sub rcx, qword ptr [rbp - 0x180]
    rcx = t252;

    // 0x181042895: add r9, rcx
    r9 = t253;

    // 0x181042898: or r14, r8
    r14 = v5533;

    // 0x18104289b: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4940;

    // 0x1810428a2: or r14, rdx
    r14 = v6113;

    // 0x1810428a5: imul r9, r14
    r9 = v6105;

    // 0x1810428a9: add r9, qword ptr [rbp - 0x188]
    r9 = t254;

    // 0x1810428c1: mov rax, qword ptr [rbp - 0x110]
    rax = v5166;

    // 0x1810428c8: sub rax, r10
    rax = t255;

    // 0x1810428d5: add r15, rax
    r15 = t256;

    // 0x1810428e8: or r13, rdi
    r13 = v5771;

    // 0x1810428eb: mov rax, r13
    rax = v6205;

    // 0x1810428ee: imul rax, r15
    rax = t257;

    // 0x1810428f2: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5405;

    // 0x1810428fc: sub rcx, rax
    rcx = t258;

    // 0x1810428ff: mov rsi, rcx
    rsi = v6228;

    // 0x18104290c: add rcx, rsi
    rcx = t259;

    // 0x18104290f: sub r15, rax
    r15 = t260;

    // 0x181042912: add rax, r10
    rax = t261;

    // 0x181042920: sub r15, rcx
    r15 = v6248;

    // 0x181042923: add rax, rcx
    rax = v6256;

    // 0x181042930: add r10, rax
    r10 = t262;

    // 0x181042933: mov r11, rdx
    r11 = v6120;

    // 0x181042936: or r11, r8
    r11 = v5964;

    // 0x18104293d: add r10, r15
    r10 = v6297;

    // 0x18104294a: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5192;

    // 0x181042951: mov rax, rcx
    rax = v6328;

    // 0x181042954: and rax, r15
    rax = t263;

    // 0x181042957: add rax, rax
    rax = t264;

    // 0x18104295a: add r15, rcx
    r15 = t265;

    // 0x18104295d: mov rdx, r15
    rdx = v6347;

    // 0x181042960: sub r15, rax
    r15 = t266;

    // 0x181042963: mov rsi, rcx
    rsi = v6328;

    // 0x181042970: and rsi, rax
    rsi = t267;

    // 0x181042973: and rdx, rax
    rdx = t268;

    // 0x181042976: and r15, rax
    r15 = t269;

    // 0x181042979: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5375;

    // 0x18104297d: lea r8, [rdi + rbp]
    r8 = t270;

    // 0x181042981: add r8, -0xe0
    r8 = t271;

    // 0x181042988: neg rdi
    rdi = t272;

    // 0x181042990: mov rax, rcx
    rax = v6328;

    // 0x181042993: shr rax, 0x2a
    rax = t273;

    // 0x181042997: shr rcx, 0x29
    rcx = t274;

    // 0x18104299b: and ecx, 0x345592
    rcx = t275;

    // 0x1810429a1: mov r12, rcx
    r12 = v6431;

    // 0x1810429a9: seta cl
    rcx = t276;

    // 0x1810429ac: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5455;

    // 0x1810429b4: or ecx, r12d
    rcx = t277;

    // 0x1810429c4: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5561;

    // 0x1810429cf: mov r12, qword ptr [rbp - 0x40]
    r12 = v2792;

    // 0x1810429d3: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6066;

    // 0x1810429db: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5055;

    // 0x1810429f1: adc eax, 0
    rax = t278;

    // 0x1810429f4: sub eax, ecx
    rax = t279;

    // 0x1810429f6: add eax, 0x1a2ac9
    rax = t280;

    // 0x1810429fb: shl rax, 0x2a
    rax = t281;

    // 0x1810429ff: or rax, r15
    rax = t282;

    // 0x181042a0c: mov r10, qword ptr [rbp - 0x68]
    r10 = v2810;

    // 0x181042a1a: mov rdi, qword ptr [rbp - 0x138]
    rdi = v5179;

    // 0x181042a21: sub rdi, rax
    rdi = t283;

    // 0x181042a24: imul r13, rdi
    r13 = t284;

    // 0x181042a28: sub rcx, rax
    rcx = t285;

    // 0x181042a2b: sub rcx, r13
    rcx = t286;

    // 0x181042a38: add rdx, rcx
    rdx = t287;

    // 0x181042a3b: add rax, r13
    rax = t288;

    // 0x181042a3e: mov rcx, rdi
    rcx = v6604;

    // 0x181042a41: sub rcx, r13
    rcx = t289;

    // 0x181042a44: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4958;

    // 0x181042a4f: add rax, rdx
    rax = v6642;

    // 0x181042a52: sub rcx, rdx
    rcx = v6652;

    // 0x181042a59: add rcx, rax
    rcx = v6666;

    // 0x181042a64: mov rax, qword ptr [rbp - 0x140]
    rax = v5070;

    // 0x181042a73: mov rax, qword ptr [rbp - 0xb8]
    rax = v4498;

    // 0x181042a7a: sub rax, rsi
    rax = v6718;

    // 0x181042a7d: imul rax, r14
    rax = v6720;

    // 0x181042a81: add rax, rsi
    rax = v6728;

    // 0x181042a96: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5003;

    // 0x181042a9d: imul rax, rdx
    rax = t290;

    // 0x181042aab: add rcx, rax
    rcx = t291;

    // 0x181042aae: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t292;

    // 0x181042ac8: imul rax, rdx
    rax = t293;

    // 0x181042ad6: add rcx, rax
    rcx = t294;

    // 0x181042ad9: mov rax, qword ptr [rbp - 0x190]
    rax = v3261;

    // 0x181042aec: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5205;

    // 0x181042af3: sub rcx, rax
    rcx = v6817;

    // 0x181042af6: imul rcx, qword ptr [rbp - 0x158]
    rcx = t295;

    // 0x181042afe: add rcx, rax
    rcx = v6827;

    // 0x181042b09: mov eax, dword ptr [rbp - 0x94]
    rax = t296;

    // 0x181042b0f: and al, byte ptr [rbp - 4]
    rax = t297;

    // 0x181042b12: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3009;

    // 0x181042b16: and al, dl
    rax = t298;

    // 0x181042b1b: mov rdi, qword ptr [rbp - 0x168]
    rdi = v4697;

    // 0x181042b24: mov eax, dword ptr [rbp - 0x98]
    rax = t299;

    // 0x181042b2a: and al, byte ptr [rbp - 5]
    rax = t300;

    // 0x181042b2d: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3145;

    // 0x181042b34: and al, cl
    rax = t301;

    // 0x181042b39: mov rax, qword ptr [rbp - 0x178]
    rax = v4270;

    // 0x181042b47: or rsi, qword ptr [rbp - 0x60]
    rsi = v6187;

    // 0x181042b50: or rsi, rcx
    rsi = v6928;

    // 0x181042b53: or rsi, rdi
    rsi = v6873;

    // 0x181042b56: mov r8, qword ptr [rbp - 0x70]
    r8 = v4067;

    // 0x181042b5a: or rax, r8
    rax = v6949;

    // 0x181042b5d: or rax, rsi
    rax = v6951;

    // 0x181042b60: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5108;

    // 0x181042b72: add rdx, rcx
    rdx = v6967;

    // 0x181042b75: add rax, qword ptr [rbp - 0x198]
    rax = v3149;

    // 0x181042baa: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5127;

    // 0x181042bb1: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3671;

    // 0x181042bb5: imul rcx, rsi
    rcx = t302;

    // 0x181042bbc: sub rax, rcx
    rax = t303;

    // 0x181042bc9: add rdx, rax
    rdx = t304;

    // 0x181042bcc: add rcx, rdi
    rcx = t305;

    // 0x181042bd9: add rax, rcx
    rax = t306;

    // 0x181042bdc: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4940;

    // 0x181042be7: add rax, rdx
    rax = v7085;

    // 0x181042bf2: mov r10, qword ptr [rbp - 0x170]
    r10 = v5153;

    // 0x181042c0f: sub rax, rcx
    rax = v7120;

    // 0x181042c1f: add rdx, qword ptr [rbp - 0x50]
    rdx = t307;

    // 0x181042c32: add rax, rcx
    rax = v7166;

    // 0x181042c35: add rax, rdx
    rax = v7168;

    // 0x181042c5f: add rax, qword ptr [rbp - 0x58]
    rax = t308;

    // 0x181042c75: mov rcx, rsi
    rcx = v7043;

    // 0x181042c78: imul rax, rsi
    rax = t309;

    // 0x181042c86: imul rsi, rcx
    rsi = t310;

    // 0x181042c94: add rcx, rsi
    rcx = t311;

    // 0x181042c97: imul rcx, qword ptr [rbp - 0x78]
    rcx = v7253;

    // 0x181042c9c: sub rsi, rcx
    rsi = t312;

    // 0x181042ca9: lea rdi, [rsi + rdx]
    rdi = t313;

    // 0x181042cad: imul rdi, r8
    rdi = t314;

    // 0x181042cb1: sub rsi, rdi
    rsi = t315;

    // 0x181042cbe: add r8, rsi
    r8 = t316;

    // 0x181042cc5: sub rsi, r8
    rsi = v7281;

    // 0x181042cc8: add rdx, rsi
    rdx = t317;

    // 0x181042cd3: sub rsi, rdx
    rsi = v7303;

    // 0x181042ce0: add r9, rsi
    r9 = t318;

    // 0x181042ce7: add rax, r10
    rax = t319;

    // 0x181042cea: add rax, rcx
    rax = t320;

    // 0x181042ced: add rax, rdi
    rax = t321;

    // 0x181042cf0: add rax, r8
    rax = v7361;

    // 0x181042cf3: add rax, rdx
    rax = v7369;

    // 0x181042cf6: add rax, r9
    rax = v7377;

    // 0x181042d03: add rcx, rax
    rcx = t322;

    // 0x181042d06: add rcx, rbx
    rcx = t323;

    // 0x181042d10: pop rbp
    rbp = v2057;

    // 0x1803bda17: mov rsp, r12
    rsp = v6492;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6507;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6133;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6318;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6686;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6705;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6732;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6769;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v6802;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6831;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18005a7fb: mov rsi, rcx
    rsi = v7451;

    // 0x18005a812: mov r8, rdx
    r8 = v7453;

    // 0x18005a815: imul r8, rax
    r8 = t324;

    // 0x18005a819: mov r15, r8
    r15 = v7615;

    // 0x18005a81c: shr r15, 0x20
    r15 = t325;

    // 0x18005a820: mov rcx, r8
    rcx = v7615;

    // 0x18005a823: shr rcx, 0x3c
    rcx = t326;

    // 0x18005a827: shr r15, cl
    r15 = t327;

    // 0x18005a82a: xor r15, r8
    r15 = t328;

    // 0x18005a82d: imul r15, rax
    r15 = t329;

    // 0x18005a831: xor r15, rdx
    r15 = t330;

    // 0x18005a84f: imul rax, r15
    rax = t331;

    // 0x18005a85d: xor rdi, rdx
    rdi = t332;

    // 0x18005a860: xor rdi, rax
    rdi = t333;

    // 0x18005a86d: imul rax, r15
    rax = t334;

    // 0x18005a87b: xor rbx, rax
    rbx = t335;

    // 0x18005a8bb: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18005a8c2: shr r9, 9
    r9 = 0x0;

    // 0x18005a8c6: imul r15, r14
    r15 = t336;

    // 0x18005a8d1: sub rax, r15
    rax = t337;

    // 0x18005a8d4: mov rcx, rdi
    rcx = v7694;

    // 0x18005a8d7: mov rdx, rbx
    rdx = v7709;

    // 0x18005a8de: pop rbx
    rbx = v7471;

    // 0x18005a8df: pop rdi
    rdi = v7437;

    // 0x18005a8e0: pop rsi
    rsi = v7479;

    // 0x18005a8e1: pop r12
    r12 = v7473;

    // 0x18005a8e3: pop r13
    r13 = v7483;

    // 0x18005a8e5: pop r14
    r14 = v7463;

    // 0x18005a8e7: pop r15
    r15 = v7459;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t338;
    *(uint8_t*)0x7fff001fee4e = t339;
    *(uint8_t*)0x7fff001fee4d = t340;
    *(uint8_t*)0x7fff001fee4c = t341;
    *(uint8_t*)0x7fff001fee4b = t342;
    *(uint8_t*)0x7fff001fee4a = t343;
    *(uint8_t*)0x7fff001fee49 = t344;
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
    *(uint8_t*)0x7fff001fee7f = t345;
    *(uint8_t*)0x7fff001fee7e = t346;
    *(uint8_t*)0x7fff001fee7d = t347;
    *(uint8_t*)0x7fff001fee7c = t348;
    *(uint8_t*)0x7fff001fee7b = t349;
    *(uint8_t*)0x7fff001fee7a = t350;
    *(uint8_t*)0x7fff001fee79 = t351;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t352;
    *(uint8_t*)0x7fff001fee26 = t353;
    *(uint8_t*)0x7fff001fee25 = t354;
    *(uint8_t*)0x7fff001fee24 = t355;
    *(uint8_t*)0x7fff001fee23 = t356;
    *(uint8_t*)0x7fff001fee22 = t357;
    *(uint8_t*)0x7fff001fee21 = t358;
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
    *(uint8_t*)0x7fff001feebf = t359;
    *(uint8_t*)0x7fff001feebe = t360;
    *(uint8_t*)0x7fff001feebd = t361;
    *(uint8_t*)0x7fff001feebc = t362;
    *(uint8_t*)0x7fff001feebb = t363;
    *(uint8_t*)0x7fff001feeba = t364;
    *(uint8_t*)0x7fff001feeb9 = t365;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t366;
    *(uint8_t*)0x7fff001feec6 = t367;
    *(uint8_t*)0x7fff001feec5 = t368;
    *(uint8_t*)0x7fff001feec4 = t369;
    *(uint8_t*)0x7fff001feec3 = t370;
    *(uint8_t*)0x7fff001feec2 = t371;
    *(uint8_t*)0x7fff001feec1 = t372;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t373;
    *(uint8_t*)0x7fff001feee6 = t374;
    *(uint8_t*)0x7fff001feee5 = t375;
    *(uint8_t*)0x7fff001feee4 = t376;
    *(uint8_t*)0x7fff001feee3 = t377;
    *(uint8_t*)0x7fff001feee2 = t378;
    *(uint8_t*)0x7fff001feee1 = t379;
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
    *(uint8_t*)0x7fff001feeff = t380;
    *(uint8_t*)0x7fff001feefe = t381;
    *(uint8_t*)0x7fff001feefd = t382;
    *(uint8_t*)0x7fff001feefc = t383;
    *(uint8_t*)0x7fff001feefb = t384;
    *(uint8_t*)0x7fff001feefa = t385;
    *(uint8_t*)0x7fff001feef9 = t386;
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
    *(uint8_t*)0x7fff001fef0f = t387;
    *(uint8_t*)0x7fff001fef0e = t388;
    *(uint8_t*)0x7fff001fef0d = t389;
    *(uint8_t*)0x7fff001fef0c = t390;
    *(uint8_t*)0x7fff001fef0b = t391;
    *(uint8_t*)0x7fff001fef0a = t392;
    *(uint8_t*)0x7fff001fef09 = t393;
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
    *(uint8_t*)0x7fff001fef37 = t394;
    *(uint8_t*)0x7fff001fef36 = t395;
    *(uint8_t*)0x7fff001fef35 = t396;
    *(uint8_t*)0x7fff001fef34 = t397;
    *(uint8_t*)0x7fff001fef33 = t398;
    *(uint8_t*)0x7fff001fef32 = t399;
    *(uint8_t*)0x7fff001fef31 = t400;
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
    *(uint8_t*)0x7fff001fef67 = t401;
    *(uint8_t*)0x7fff001fef66 = t402;
    *(uint8_t*)0x7fff001fef65 = t403;
    *(uint8_t*)0x7fff001fef64 = t404;
    *(uint8_t*)0x7fff001fef63 = t405;
    *(uint8_t*)0x7fff001fef62 = t406;
    *(uint8_t*)0x7fff001fef61 = t407;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t408;
    *(uint8_t*)0x7fff001fef7e = t409;
    *(uint8_t*)0x7fff001fef7d = t410;
    *(uint8_t*)0x7fff001fef7c = t411;
    *(uint8_t*)0x7fff001fef7b = t412;
    *(uint8_t*)0x7fff001fef7a = t413;
    *(uint8_t*)0x7fff001fef79 = t414;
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
    *(uint8_t*)0x7fff001fefbf = t415;
    *(uint8_t*)0x7fff001fefbe = t416;
    *(uint8_t*)0x7fff001fefbd = t417;
    *(uint8_t*)0x7fff001fefbc = t418;
    *(uint8_t*)0x7fff001fefbb = t419;
    *(uint8_t*)0x7fff001fefba = t420;
    *(uint8_t*)0x7fff001fefb9 = t421;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803bea33: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816a9070: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816a9081: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181041d95: push rbp
    *(uint8_t*)0x7fff001fee37 = t415;
    *(uint8_t*)0x7fff001fee36 = t416;
    *(uint8_t*)0x7fff001fee35 = t417;
    *(uint8_t*)0x7fff001fee34 = t418;
    *(uint8_t*)0x7fff001fee33 = t419;
    *(uint8_t*)0x7fff001fee32 = t420;
    *(uint8_t*)0x7fff001fee31 = t421;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181041dcc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1487dc758e85dcff;

    // 0x181041ddf: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1487dc758e85dd00;

    // 0x181041df9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf6bb04c83a0c61e9;

    // 0x181041e00: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v2868;

    // 0x181041e10: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf6bb04c83a0c61ea;

    // 0x181041e21: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2902;

    // 0x181041e35: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x8b;
    *(uint8_t*)0x7fff001fecb6 = 0x92;
    *(uint8_t*)0x7fff001fecb5 = 0x57;
    *(uint8_t*)0x7fff001fecb4 = 0x88;
    *(uint8_t*)0x7fff001fecb3 = 0xd5;
    *(uint8_t*)0x7fff001fecb2 = 0x72;
    *(uint8_t*)0x7fff001fecb1 = 0x39;
    *(uint64_t*)0x7fff001fecb0 = v2917;

    // 0x181041e4c: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0xc4;
    *(uint8_t*)0x7fff001fecae = 0x88;
    *(uint8_t*)0x7fff001fecad = 0xd6;
    *(uint8_t*)0x7fff001fecac = 0xa1;
    *(uint8_t*)0x7fff001fecab = 0xf3;
    *(uint8_t*)0x7fff001fecaa = 0xc;
    *(uint8_t*)0x7fff001feca9 = 0xf4;
    *(uint64_t*)0x7fff001feca8 = v2945;

    // 0x181041e6c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x737043b1c91e30fc;

    // 0x181041e72: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3009;

    // 0x181041e80: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t422;
    *(uint8_t*)0x7fff001fedf6 = t423;
    *(uint8_t*)0x7fff001fedf5 = t424;
    *(uint8_t*)0x7fff001fedf4 = t425;
    *(uint8_t*)0x7fff001fedf3 = t426;
    *(uint8_t*)0x7fff001fedf2 = t427;
    *(uint8_t*)0x7fff001fedf1 = t428;
    *(uint64_t*)0x7fff001fedf0 = v3024;

    // 0x181041e8b: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3051;

    // 0x181041ea9: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3077;

    // 0x181041ebd: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3098;

    // 0x181041ef0: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3149;

    // 0x181041f00: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3170;

    // 0x181041f0a: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3189;

    // 0x181041f11: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3208;

    // 0x181041f4e: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3261;

    // 0x181041f67: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181041f6a: adc r8d, eax
    *(bytes<0>*)<sym> = t429;

    // 0x181041fa6: mov ecx, eax
    *(bytes<0>*)<sym> = t430;

    // 0x181041fd5: mov ecx, eax
    *(bytes<0>*)<sym> = t431;

    // 0x181041ff5: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t432;
    *(uint8_t*)0x7fff001fed1e = t433;
    *(uint8_t*)0x7fff001fed1d = t434;
    *(uint8_t*)0x7fff001fed1c = t435;
    *(uint8_t*)0x7fff001fed1b = t436;
    *(uint8_t*)0x7fff001fed1a = t437;
    *(uint8_t*)0x7fff001fed19 = t438;
    *(uint64_t*)0x7fff001fed18 = v3351;

    // 0x181042017: mov ecx, eax
    *(bytes<0>*)<sym> = t439;

    // 0x181042033: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t440;
    *(uint8_t*)0x7fff001fede6 = t441;
    *(uint8_t*)0x7fff001fede5 = t442;
    *(uint8_t*)0x7fff001fede4 = t443;
    *(uint8_t*)0x7fff001fede3 = t444;
    *(uint8_t*)0x7fff001fede2 = t445;
    *(uint8_t*)0x7fff001fede1 = t446;
    *(uint64_t*)0x7fff001fede0 = v3448;

    // 0x181042071: mov ecx, eax
    *(bytes<0>*)<sym> = t447;

    // 0x18104208a: cmp r9, rax
    *(bytes<0>*)<sym> = t448;

    // 0x181042095: and eax, esi
    *(bytes<0>*)<sym> = t449;

    // 0x181042097: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t450;
    *(uint8_t*)0x7fff001fedb6 = t451;
    *(uint8_t*)0x7fff001fedb5 = t452;
    *(uint8_t*)0x7fff001fedb4 = t453;
    *(uint8_t*)0x7fff001fedb3 = t454;
    *(uint8_t*)0x7fff001fedb2 = t455;
    *(uint8_t*)0x7fff001fedb1 = t456;
    *(uint64_t*)0x7fff001fedb0 = v3671;

    // 0x1810420c8: mov ecx, eax
    *(bytes<0>*)<sym> = t457;

    // 0x1810420fe: mov ecx, eax
    *(bytes<0>*)<sym> = t458;

    // 0x181042127: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = t459;
    *(uint8_t*)0x7fff001fed3e = t460;
    *(uint8_t*)0x7fff001fed3d = t461;
    *(uint8_t*)0x7fff001fed3c = t462;
    *(uint8_t*)0x7fff001fed3b = t463;
    *(uint8_t*)0x7fff001fed3a = t464;
    *(uint8_t*)0x7fff001fed39 = t465;
    *(uint64_t*)0x7fff001fed38 = v2800;

    // 0x181042141: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x20;

    // 0x181042147: mov ecx, eax
    *(bytes<0>*)<sym> = t466;

    // 0x181042153: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t467;
    *(uint8_t*)0x7fff001fecd6 = t468;
    *(uint8_t*)0x7fff001fecd5 = t469;
    *(uint8_t*)0x7fff001fecd4 = t470;
    *(uint8_t*)0x7fff001fecd3 = t471;
    *(uint8_t*)0x7fff001fecd2 = t472;
    *(uint8_t*)0x7fff001fecd1 = t473;
    *(uint64_t*)0x7fff001fecd0 = v3762;

    // 0x18104216d: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v2849;

    // 0x181042174: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3949;

    // 0x1810421a2: mov ecx, eax
    *(bytes<0>*)<sym> = t474;

    // 0x1810421c1: cmp r9, rcx
    *(bytes<0>*)<sym> = t475;

    // 0x1810421cc: movzx eax, al
    *(bytes<0>*)<sym> = t476;
    *(bytes<0>*)<sym> = t477;

    // 0x1810421cf: and ecx, eax
    *(bytes<0>*)<sym> = t478;

    // 0x1810421d1: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t479;
    *(uint8_t*)0x7fff001fedc6 = t480;
    *(uint8_t*)0x7fff001fedc5 = t481;
    *(uint8_t*)0x7fff001fedc4 = t482;
    *(uint8_t*)0x7fff001fedc3 = t483;
    *(uint8_t*)0x7fff001fedc2 = t484;
    *(uint8_t*)0x7fff001fedc1 = t485;
    *(uint64_t*)0x7fff001fedc0 = v4067;

    // 0x18104220b: mov ecx, eax
    *(bytes<0>*)<sym> = t486;

    // 0x18104223d: mov ecx, eax
    *(bytes<0>*)<sym> = t487;

    // 0x18104224c: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3145;

    // 0x18104226b: cmp r8, rcx
    *(bytes<0>*)<sym> = t488;

    // 0x181042275: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4270;

    // 0x18104228c: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t489;
    *(uint8_t*)0x7fff001fed6e = t490;
    *(uint8_t*)0x7fff001fed6d = t491;
    *(uint8_t*)0x7fff001fed6c = t492;
    *(uint8_t*)0x7fff001fed6b = t493;
    *(uint8_t*)0x7fff001fed6a = t494;
    *(uint8_t*)0x7fff001fed69 = t495;
    *(uint64_t*)0x7fff001fed68 = v4166;

    // 0x1810422a6: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0xfa;

    // 0x1810422ac: mov ecx, edi
    *(bytes<0>*)<sym> = t496;

    // 0x1810422bb: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t497;
    *(uint8_t*)0x7fff001fed0e = t498;
    *(uint8_t*)0x7fff001fed0d = t499;
    *(uint8_t*)0x7fff001fed0c = t500;
    *(uint8_t*)0x7fff001fed0b = t501;
    *(uint8_t*)0x7fff001fed0a = t502;
    *(uint8_t*)0x7fff001fed09 = t503;
    *(uint64_t*)0x7fff001fed08 = v4158;

    // 0x1810422cc: cmp r10, rcx
    *(bytes<0>*)<sym> = t504;

    // 0x1810422d3: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = t505;
    *(uint8_t*)0x7fff001fee2b = t505;

    // 0x1810422fa: mov ecx, edi
    *(bytes<0>*)<sym> = t506;

    // 0x181042306: mov esi, r11d
    *(bytes<0>*)<sym> = t507;

    // 0x18104231e: cmp r10, rcx
    *(bytes<0>*)<sym> = t508;

    // 0x181042324: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = t509;
    *(uint32_t*)0x7fff001fed98 = t510;

    // 0x18104234f: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x3a;
    *(uint8_t*)0x7fff001fedce = 0x5a;
    *(uint8_t*)0x7fff001fedcd = 0x2c;
    *(uint8_t*)0x7fff001fedcc = 0x8b;
    *(uint8_t*)0x7fff001fedcb = 0x6;
    *(uint8_t*)0x7fff001fedca = 0x33;
    *(uint8_t*)0x7fff001fedc9 = 0x28;
    *(uint64_t*)0x7fff001fedc8 = v2810;

    // 0x181042367: mov ecx, r8d
    *(bytes<0>*)<sym> = t511;

    // 0x181042394: mov ecx, r8d
    *(bytes<0>*)<sym> = t512;

    // 0x1810423ac: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4644;

    // 0x1810423cb: cmp rdi, rcx
    *(bytes<0>*)<sym> = t513;

    // 0x1810423d1: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4697;

    // 0x1810423e2: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t514;
    *(uint8_t*)0x7fff001fed7e = t515;
    *(uint8_t*)0x7fff001fed7d = t516;
    *(uint8_t*)0x7fff001fed7c = t517;
    *(uint8_t*)0x7fff001fed7b = t518;
    *(uint8_t*)0x7fff001fed7a = t519;
    *(uint8_t*)0x7fff001fed79 = t520;
    *(uint64_t*)0x7fff001fed78 = v4498;

    // 0x181042400: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x2;

    // 0x181042407: mov ecx, r8d
    *(bytes<0>*)<sym> = t521;

    // 0x181042421: cmp r14, rcx
    *(bytes<0>*)<sym> = t522;

    // 0x181042428: mov byte ptr [rbp - 4], dil
    *(uint8_t*)0x7fff001fee2c = t523;
    *(uint8_t*)0x7fff001fee2c = t523;

    // 0x18104244d: mov ecx, r8d
    *(bytes<0>*)<sym> = t524;

    // 0x18104245a: mov ecx, eax
    *(bytes<0>*)<sym> = t525;

    // 0x18104246f: cmp r14, rdi
    *(bytes<0>*)<sym> = t526;

    // 0x181042484: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t527;
    *(uint32_t*)0x7fff001fed9c = t528;

    // 0x18104248f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4909;

    // 0x181042497: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4927;

    // 0x18104249e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4940;

    // 0x1810424bb: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t529;
    *(uint8_t*)0x7fff001fecde = t530;
    *(uint8_t*)0x7fff001fecdd = t531;
    *(uint8_t*)0x7fff001fecdc = t532;
    *(uint8_t*)0x7fff001fecdb = t533;
    *(uint8_t*)0x7fff001fecda = t534;
    *(uint8_t*)0x7fff001fecd9 = t535;
    *(uint64_t*)0x7fff001fecd8 = v4983;

    // 0x1810424c9: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t536;
    *(uint8_t*)0x7fff001fece6 = t537;
    *(uint8_t*)0x7fff001fece5 = t538;
    *(uint8_t*)0x7fff001fece4 = t539;
    *(uint8_t*)0x7fff001fece3 = t540;
    *(uint8_t*)0x7fff001fece2 = t541;
    *(uint8_t*)0x7fff001fece1 = t542;
    *(uint64_t*)0x7fff001fece0 = v5003;

    // 0x18104250e: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t543;
    *(uint8_t*)0x7fff001fed06 = t544;
    *(uint8_t*)0x7fff001fed05 = t545;
    *(uint8_t*)0x7fff001fed04 = t546;
    *(uint8_t*)0x7fff001fed03 = t547;
    *(uint8_t*)0x7fff001fed02 = t548;
    *(uint8_t*)0x7fff001fed01 = t549;
    *(uint64_t*)0x7fff001fed00 = v5055;

    // 0x18104251d: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t550;
    *(uint8_t*)0x7fff001fecf6 = t551;
    *(uint8_t*)0x7fff001fecf5 = t552;
    *(uint8_t*)0x7fff001fecf4 = t553;
    *(uint8_t*)0x7fff001fecf3 = t554;
    *(uint8_t*)0x7fff001fecf2 = t555;
    *(uint8_t*)0x7fff001fecf1 = t556;
    *(uint64_t*)0x7fff001fecf0 = v5070;

    // 0x181042532: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5087;

    // 0x181042547: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5108;

    // 0x181042551: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x77;
    *(uint8_t*)0x7fff001fee26 = 0x92;
    *(uint8_t*)0x7fff001fee25 = 0x61;
    *(uint8_t*)0x7fff001fee24 = 0xf8;
    *(uint8_t*)0x7fff001fee23 = 0xf;
    *(uint8_t*)0x7fff001fee22 = 0x54;
    *(uint8_t*)0x7fff001fee21 = 0xc2;
    *(uint64_t*)0x7fff001fee20 = v5127;

    // 0x181042559: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t557;
    *(uint8_t*)0x7fff001fed2e = t558;
    *(uint8_t*)0x7fff001fed2d = t559;
    *(uint8_t*)0x7fff001fed2c = t560;
    *(uint8_t*)0x7fff001fed2b = t561;
    *(uint8_t*)0x7fff001fed2a = t562;
    *(uint8_t*)0x7fff001fed29 = t563;
    *(uint64_t*)0x7fff001fed28 = v5140;

    // 0x181042564: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x7f;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xb6;
    *(uint64_t*)0x7fff001fecc0 = v5153;

    // 0x18104256f: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t564;
    *(uint8_t*)0x7fff001fed26 = t565;
    *(uint8_t*)0x7fff001fed25 = t566;
    *(uint8_t*)0x7fff001fed24 = t567;
    *(uint8_t*)0x7fff001fed23 = t568;
    *(uint8_t*)0x7fff001fed22 = t569;
    *(uint8_t*)0x7fff001fed21 = t570;
    *(uint64_t*)0x7fff001fed20 = v5166;

    // 0x18104257d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t571;
    *(uint8_t*)0x7fff001fecfe = t572;
    *(uint8_t*)0x7fff001fecfd = t573;
    *(uint8_t*)0x7fff001fecfc = t574;
    *(uint8_t*)0x7fff001fecfb = t575;
    *(uint8_t*)0x7fff001fecfa = t576;
    *(uint8_t*)0x7fff001fecf9 = t577;
    *(uint64_t*)0x7fff001fecf8 = v5179;

    // 0x18104258b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t578;
    *(uint8_t*)0x7fff001fed16 = t579;
    *(uint8_t*)0x7fff001fed15 = t580;
    *(uint8_t*)0x7fff001fed14 = t581;
    *(uint8_t*)0x7fff001fed13 = t582;
    *(uint8_t*)0x7fff001fed12 = t583;
    *(uint8_t*)0x7fff001fed11 = t584;
    *(uint64_t*)0x7fff001fed10 = v5192;

    // 0x181042599: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t585;
    *(uint8_t*)0x7fff001fecee = t586;
    *(uint8_t*)0x7fff001feced = t587;
    *(uint8_t*)0x7fff001fecec = t588;
    *(uint8_t*)0x7fff001feceb = t589;
    *(uint8_t*)0x7fff001fecea = t590;
    *(uint8_t*)0x7fff001fece9 = t591;
    *(uint64_t*)0x7fff001fece8 = v5205;

    // 0x1810425a8: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x1810425cb: cmp rax, 0x10
    *(bytes<0>*)<sym> = t592;

    // 0x1810425cf: adc ecx, 0
    *(bytes<0>*)<sym> = t593;

    // 0x18104260c: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x18104262b: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t594;
    *(uint8_t*)0x7fff001fedfe = t595;
    *(uint8_t*)0x7fff001fedfd = t596;
    *(uint8_t*)0x7fff001fedfc = t597;
    *(uint8_t*)0x7fff001fedfb = t598;
    *(uint8_t*)0x7fff001fedfa = t599;
    *(uint8_t*)0x7fff001fedf9 = t600;
    *(uint64_t*)0x7fff001fedf8 = v5375;

    // 0x181042649: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x81;
    *(uint8_t*)0x7fff001fed36 = 0x40;
    *(uint8_t*)0x7fff001fed35 = 0x4c;
    *(uint8_t*)0x7fff001fed34 = 0x3;
    *(uint8_t*)0x7fff001fed33 = 0x39;
    *(uint8_t*)0x7fff001fed32 = 0x2e;
    *(uint8_t*)0x7fff001fed31 = 0x68;
    *(uint64_t*)0x7fff001fed30 = v5405;

    // 0x181042674: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5455;

    // 0x1810426c3: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x71;
    *(uint8_t*)0x7fff001fed46 = 0x93;
    *(uint8_t*)0x7fff001fed45 = 0xbd;
    *(uint8_t*)0x7fff001fed44 = 0xd3;
    *(uint8_t*)0x7fff001fed43 = 0x14;
    *(uint8_t*)0x7fff001fed42 = 0x55;
    *(uint8_t*)0x7fff001fed41 = 0x30;
    *(uint64_t*)0x7fff001fed40 = v5561;

    // 0x1810426f2: mov ecx, r8d
    *(bytes<0>*)<sym> = t601;

    // 0x181042723: mov ecx, edx
    *(bytes<0>*)<sym> = t602;

    // 0x18104272c: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t603;
    *(uint8_t*)0x7fff001fedde = t604;
    *(uint8_t*)0x7fff001feddd = t605;
    *(uint8_t*)0x7fff001feddc = t606;
    *(uint8_t*)0x7fff001feddb = t607;
    *(uint8_t*)0x7fff001fedda = t608;
    *(uint8_t*)0x7fff001fedd9 = t609;
    *(uint64_t*)0x7fff001fedd8 = v5681;

    // 0x1810427a8: mov ecx, eax
    *(bytes<0>*)<sym> = t610;

    // 0x181042807: mov ecx, esi
    *(bytes<0>*)<sym> = t611;

    // 0x181042819: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t612;
    *(uint8_t*)0x7fff001fede6 = t613;
    *(uint8_t*)0x7fff001fede5 = t614;
    *(uint8_t*)0x7fff001fede4 = t615;
    *(uint8_t*)0x7fff001fede3 = t616;
    *(uint8_t*)0x7fff001fede2 = t617;
    *(uint8_t*)0x7fff001fede1 = t618;
    *(uint64_t*)0x7fff001fede0 = v5944;

    // 0x181042876: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t619;
    *(uint8_t*)0x7fff001fedee = t620;
    *(uint8_t*)0x7fff001feded = t621;
    *(uint8_t*)0x7fff001fedec = t622;
    *(uint8_t*)0x7fff001fedeb = t623;
    *(uint8_t*)0x7fff001fedea = t624;
    *(uint8_t*)0x7fff001fede9 = t625;
    *(uint64_t*)0x7fff001fede8 = v6066;

    // 0x1810428e4: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6187;

    // 0x181042915: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4958;

    // 0x18104299b: and ecx, 0x345592
    *(bytes<0>*)<sym> = t626;

    // 0x1810429a6: cmp r15, rdx
    *(bytes<0>*)<sym> = t627;

    // 0x1810429b0: mov qword ptr [rdi + r8], rbx
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v6457;

    // 0x1810429b4: or ecx, r12d
    *(bytes<0>*)<sym> = t628;

    // 0x1810429b7: cmp rdx, rsi
    *(bytes<0>*)<sym> = t629;

    // 0x1810429d7: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t630;
    *(uint8_t*)0x7fff001fee46 = t631;
    *(uint8_t*)0x7fff001fee45 = t632;
    *(uint8_t*)0x7fff001fee44 = t633;
    *(uint8_t*)0x7fff001fee43 = t634;
    *(uint8_t*)0x7fff001fee42 = t635;
    *(uint8_t*)0x7fff001fee41 = t636;
    *(uint64_t*)0x7fff001fee40 = v6494;

    // 0x1810429e2: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t637;
    *(uint8_t*)0x7fff001fee4e = t638;
    *(uint8_t*)0x7fff001fee4d = t639;
    *(uint8_t*)0x7fff001fee4c = t640;
    *(uint8_t*)0x7fff001fee4b = t641;
    *(uint8_t*)0x7fff001fee4a = t642;
    *(uint8_t*)0x7fff001fee49 = t643;
    *(uint64_t*)0x7fff001fee48 = v6507;

    // 0x1810429e7: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t644;
    *(uint8_t*)0x7fff001fee7e = t645;
    *(uint8_t*)0x7fff001fee7d = t646;
    *(uint8_t*)0x7fff001fee7c = t647;
    *(uint8_t*)0x7fff001fee7b = t648;
    *(uint8_t*)0x7fff001fee7a = t649;
    *(uint8_t*)0x7fff001fee79 = t650;
    *(uint64_t*)0x7fff001fee78 = v6133;

    // 0x1810429ec: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t651;
    *(uint8_t*)0x7fff001feebe = t652;
    *(uint8_t*)0x7fff001feebd = t653;
    *(uint8_t*)0x7fff001feebc = t654;
    *(uint8_t*)0x7fff001feebb = t655;
    *(uint8_t*)0x7fff001feeba = t656;
    *(uint8_t*)0x7fff001feeb9 = t657;
    *(uint64_t*)0x7fff001feeb8 = v6318;

    // 0x1810429f1: adc eax, 0
    *(bytes<0>*)<sym> = t658;

    // 0x1810429f4: sub eax, ecx
    *(bytes<0>*)<sym> = t659;

    // 0x1810429f6: add eax, 0x1a2ac9
    *(bytes<0>*)<sym> = t660;

    // 0x181042a5c: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t661;
    *(uint8_t*)0x7fff001feec6 = t662;
    *(uint8_t*)0x7fff001feec5 = t663;
    *(uint8_t*)0x7fff001feec4 = t664;
    *(uint8_t*)0x7fff001feec3 = t665;
    *(uint8_t*)0x7fff001feec2 = t666;
    *(uint8_t*)0x7fff001feec1 = t667;
    *(uint64_t*)0x7fff001feec0 = v6686;

    // 0x181042a6b: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t668;
    *(uint8_t*)0x7fff001feee6 = t669;
    *(uint8_t*)0x7fff001feee5 = t670;
    *(uint8_t*)0x7fff001feee4 = t671;
    *(uint8_t*)0x7fff001feee3 = t672;
    *(uint8_t*)0x7fff001feee2 = t673;
    *(uint8_t*)0x7fff001feee1 = t674;
    *(uint64_t*)0x7fff001feee0 = v6705;

    // 0x181042a84: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t675;
    *(uint8_t*)0x7fff001fef0e = t676;
    *(uint8_t*)0x7fff001fef0d = t677;
    *(uint8_t*)0x7fff001fef0c = t678;
    *(uint8_t*)0x7fff001fef0b = t679;
    *(uint8_t*)0x7fff001fef0a = t680;
    *(uint8_t*)0x7fff001fef09 = t681;
    *(uint64_t*)0x7fff001fef08 = v6732;

    // 0x181042ab6: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t682;
    *(uint8_t*)0x7fff001fef36 = t683;
    *(uint8_t*)0x7fff001fef35 = t684;
    *(uint8_t*)0x7fff001fef34 = t685;
    *(uint8_t*)0x7fff001fef33 = t686;
    *(uint8_t*)0x7fff001fef32 = t687;
    *(uint8_t*)0x7fff001fef31 = t688;
    *(uint64_t*)0x7fff001fef30 = v6769;

    // 0x181042ae4: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6802;

    // 0x181042b01: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t689;
    *(uint8_t*)0x7fff001fefbe = t690;
    *(uint8_t*)0x7fff001fefbd = t691;
    *(uint8_t*)0x7fff001fefbc = t692;
    *(uint8_t*)0x7fff001fefbb = t693;
    *(uint8_t*)0x7fff001fefba = t694;
    *(uint8_t*)0x7fff001fefb9 = t695;
    *(uint64_t*)0x7fff001fefb8 = v6831;

    // 0x181042b09: mov eax, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t528;

    // 0x181042b24: mov eax, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t510;

    // 0x181042b83: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v6992;

    // 0x181042b8b: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v6984;

    // 0x181042bea: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t696;
    *(uint8_t*)0x7fff001fefde = t697;
    *(uint8_t*)0x7fff001fefdd = t698;
    *(uint8_t*)0x7fff001fefdc = t699;
    *(uint8_t*)0x7fff001fefdb = t700;
    *(uint8_t*)0x7fff001fefda = t701;
    *(uint8_t*)0x7fff001fefd9 = t702;
    *(uint64_t*)0x7fff001fefd8 = v7099;

    // 0x181042c38: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7176;

    // 0x181042c4a: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7195;

    // 0x181042c63: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t703;
    *(uint8_t*)0x7fff001feff6 = t704;
    *(uint8_t*)0x7fff001feff5 = t705;
    *(uint8_t*)0x7fff001feff4 = t706;
    *(uint8_t*)0x7fff001feff3 = t707;
    *(uint8_t*)0x7fff001feff2 = t708;
    *(uint8_t*)0x7fff001feff1 = t709;
    *(uint64_t*)0x7fff001feff0 = v7218;

    // 0x1803bda1a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xda;
    *(uint64_t*)0x7fff001fee38 = 0x1803bda1f;

    // 0x1803bda27: call 0x18005a7ec
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xda;
    *(uint64_t*)0x7fff001feff8 = 0x1803bda2c;

    // 0x18005a7ec: push r15
    *(uint8_t*)0x7fff001feff7 = t710;
    *(uint8_t*)0x7fff001feff6 = t711;
    *(uint8_t*)0x7fff001feff5 = t712;
    *(uint8_t*)0x7fff001feff4 = t713;
    *(uint8_t*)0x7fff001feff3 = t714;
    *(uint8_t*)0x7fff001feff2 = t715;
    *(uint8_t*)0x7fff001feff1 = t716;
    *(uint64_t*)0x7fff001feff0 = v7459;

    // 0x18005a7ee: push r14
    *(uint8_t*)0x7fff001fefef = t717;
    *(uint8_t*)0x7fff001fefee = t718;
    *(uint8_t*)0x7fff001fefed = t719;
    *(uint8_t*)0x7fff001fefec = t720;
    *(uint8_t*)0x7fff001fefeb = t721;
    *(uint8_t*)0x7fff001fefea = t722;
    *(uint8_t*)0x7fff001fefe9 = t723;
    *(uint64_t*)0x7fff001fefe8 = v7463;

    // 0x18005a7f0: push r13
    *(uint8_t*)0x7fff001fefe7 = t724;
    *(uint8_t*)0x7fff001fefe6 = t725;
    *(uint8_t*)0x7fff001fefe5 = t726;
    *(uint8_t*)0x7fff001fefe4 = t727;
    *(uint8_t*)0x7fff001fefe3 = t728;
    *(uint8_t*)0x7fff001fefe2 = t729;
    *(uint8_t*)0x7fff001fefe1 = t730;
    *(uint64_t*)0x7fff001fefe0 = v7483;

    // 0x18005a7f2: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7473;

    // 0x18005a7f4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t731;
    *(uint8_t*)0x7fff001fefd6 = t732;
    *(uint8_t*)0x7fff001fefd5 = t733;
    *(uint8_t*)0x7fff001fefd4 = t734;
    *(uint8_t*)0x7fff001fefd3 = t735;
    *(uint8_t*)0x7fff001fefd2 = t736;
    *(uint8_t*)0x7fff001fefd1 = t737;
    *(uint64_t*)0x7fff001fefd0 = v7479;

    // 0x18005a7f5: push rdi
    *(uint8_t*)0x7fff001fefcf = t738;
    *(uint8_t*)0x7fff001fefce = t739;
    *(uint8_t*)0x7fff001fefcd = t740;
    *(uint8_t*)0x7fff001fefcc = t741;
    *(uint8_t*)0x7fff001fefcb = t742;
    *(uint8_t*)0x7fff001fefca = t743;
    *(uint8_t*)0x7fff001fefc9 = t744;
    *(uint64_t*)0x7fff001fefc8 = v7437;

    // 0x18005a7f6: push rbx
    *(uint8_t*)0x7fff001fefc7 = t745;
    *(uint8_t*)0x7fff001fefc6 = t746;
    *(uint8_t*)0x7fff001fefc5 = t747;
    *(uint8_t*)0x7fff001fefc4 = t748;
    *(uint8_t*)0x7fff001fefc3 = t749;
    *(uint8_t*)0x7fff001fefc2 = t750;
    *(uint8_t*)0x7fff001fefc1 = t751;
    *(uint64_t*)0x7fff001fefc0 = v7471;

    // 0x18005a83b: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18005a87e: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0xf9774a7fb0a93a58: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t752;
    *(uint8_t*)0xf9774a7fb0a93a58 = t752;

    // 0xf9774a7fb0a93a5a: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t753;
    *(uint8_t*)0xf9774a7fb0a93a58 = t753;

    // 0xf9774a7fb0a93a5c: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t754;
    *(uint8_t*)0xf9774a7fb0a93a58 = t754;

    // 0xf9774a7fb0a93a5e: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t755;
    *(uint8_t*)0xf9774a7fb0a93a58 = t755;

    // 0xf9774a7fb0a93a60: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t756;
    *(uint8_t*)0xf9774a7fb0a93a58 = t756;

    // 0xf9774a7fb0a93a62: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t757;
    *(uint8_t*)0xf9774a7fb0a93a58 = t757;

    // 0xf9774a7fb0a93a64: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t758;
    *(uint8_t*)0xf9774a7fb0a93a58 = t758;

    // 0xf9774a7fb0a93a66: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t759;
    *(uint8_t*)0xf9774a7fb0a93a58 = t759;

    // 0xf9774a7fb0a93a68: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t760;
    *(uint8_t*)0xf9774a7fb0a93a58 = t760;

    // 0xf9774a7fb0a93a6a: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t761;
    *(uint8_t*)0xf9774a7fb0a93a58 = t761;

    // 0xf9774a7fb0a93a6c: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t762;
    *(uint8_t*)0xf9774a7fb0a93a58 = t762;

    // 0xf9774a7fb0a93a6e: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t763;
    *(uint8_t*)0xf9774a7fb0a93a58 = t763;

    // 0xf9774a7fb0a93a70: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t764;
    *(uint8_t*)0xf9774a7fb0a93a58 = t764;

    // 0xf9774a7fb0a93a72: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t765;
    *(uint8_t*)0xf9774a7fb0a93a58 = t765;

    // 0xf9774a7fb0a93a74: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t766;
    *(uint8_t*)0xf9774a7fb0a93a58 = t766;

    // 0xf9774a7fb0a93a76: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t767;
    *(uint8_t*)0xf9774a7fb0a93a58 = t767;

    // 0xf9774a7fb0a93a78: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t768;
    *(uint8_t*)0xf9774a7fb0a93a58 = t768;

    // 0xf9774a7fb0a93a7a: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t769;
    *(uint8_t*)0xf9774a7fb0a93a58 = t769;

    // 0xf9774a7fb0a93a7c: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t770;
    *(uint8_t*)0xf9774a7fb0a93a58 = t770;

    // 0xf9774a7fb0a93a7e: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t771;
    *(uint8_t*)0xf9774a7fb0a93a58 = t771;

    // 0xf9774a7fb0a93a80: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t772;
    *(uint8_t*)0xf9774a7fb0a93a58 = t772;

    // 0xf9774a7fb0a93a82: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t773;
    *(uint8_t*)0xf9774a7fb0a93a58 = t773;

    // 0xf9774a7fb0a93a84: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t774;
    *(uint8_t*)0xf9774a7fb0a93a58 = t774;

    // 0xf9774a7fb0a93a86: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t775;
    *(uint8_t*)0xf9774a7fb0a93a58 = t775;

    // 0xf9774a7fb0a93a88: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t776;
    *(uint8_t*)0xf9774a7fb0a93a58 = t776;

    // 0xf9774a7fb0a93a8a: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t777;
    *(uint8_t*)0xf9774a7fb0a93a58 = t777;

    // 0xf9774a7fb0a93a8c: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t778;
    *(uint8_t*)0xf9774a7fb0a93a58 = t778;

    // 0xf9774a7fb0a93a8e: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t779;
    *(uint8_t*)0xf9774a7fb0a93a58 = t779;

    // 0xf9774a7fb0a93a90: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t780;
    *(uint8_t*)0xf9774a7fb0a93a58 = t780;

    // 0xf9774a7fb0a93a92: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t781;
    *(uint8_t*)0xf9774a7fb0a93a58 = t781;

    // 0xf9774a7fb0a93a94: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t782;
    *(uint8_t*)0xf9774a7fb0a93a58 = t782;

    // 0xf9774a7fb0a93a96: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t783;
    *(uint8_t*)0xf9774a7fb0a93a58 = t783;

    // 0xf9774a7fb0a93a98: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t784;
    *(uint8_t*)0xf9774a7fb0a93a58 = t784;

    // 0xf9774a7fb0a93a9a: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t785;
    *(uint8_t*)0xf9774a7fb0a93a58 = t785;

    // 0xf9774a7fb0a93a9c: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t786;
    *(uint8_t*)0xf9774a7fb0a93a58 = t786;

    // 0xf9774a7fb0a93a9e: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t787;
    *(uint8_t*)0xf9774a7fb0a93a58 = t787;

    // 0xf9774a7fb0a93aa0: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t788;
    *(uint8_t*)0xf9774a7fb0a93a58 = t788;

    // 0xf9774a7fb0a93aa2: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t789;
    *(uint8_t*)0xf9774a7fb0a93a58 = t789;

    // 0xf9774a7fb0a93aa4: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t790;
    *(uint8_t*)0xf9774a7fb0a93a58 = t790;

    // 0xf9774a7fb0a93aa6: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t791;
    *(uint8_t*)0xf9774a7fb0a93a58 = t791;

    // 0xf9774a7fb0a93aa8: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t792;
    *(uint8_t*)0xf9774a7fb0a93a58 = t792;

    // 0xf9774a7fb0a93aaa: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t793;
    *(uint8_t*)0xf9774a7fb0a93a58 = t793;

    // 0xf9774a7fb0a93aac: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t794;
    *(uint8_t*)0xf9774a7fb0a93a58 = t794;
```
