# Devirtualized pseudocode — chain bdll_1803ddbae

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ddbae` |
| seed | `0xeda33c0c1ada6e46` |
| insns_emulated | `3609` |
| expected_insns | `956` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x34f86c756b08cada` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 953 |
| raw mem_writes | 6385 |
| stmts after lifting | 2347 |
| constant-only writes before fold | 1107 |
| constant-only writes after fold  | 1107 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 524 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0x34f86c756b08b708
   rcx = 0x7db44e529d5670c2
   rdx = 0xd13f181f35f05c38
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x34f86c756b08cadc
```

## CSE common sub-expressions

```
    t1 = (v2855 - v2851)
    t2 = -(v3116)
    t3 = (v3118 & v3019)
    t4 = (v3017 - v2851)
    t5 = (v3114 >> 0x22)
    t6 = (v3133 & v3019)
    t7 = zext<?>(v3174)
    t8 = zext<?>(v3191)
    t9 = zext<?>(v3200)
   t10 = (v3201 << 0x22)
   t11 = (v3209 | v3159)
   t12 = (v3225 ^ v3223)
   t13 = (v3227 * v3223)
   t14 = (v3238 >> 0x3c)
   t15 = (v3247 >> 0x20)
   t16 = (v3249 >> (zext<64>(extract<7:0>(v3240)) & 0x3f))
   t17 = (v3256 ^ v3234)
   t18 = (v3263 * v3223)
   t19 = (v3276 ^ v3274)
   t20 = (v3280 * v3274)
   t21 = (v3291 >> 0x3c)
   t22 = (v3300 >> 0x20)
   t23 = (v3302 >> (zext<64>(extract<7:0>(v3293)) & 0x3f))
   t24 = (v3309 ^ v3287)
   t25 = (v3316 * v3274)
   t26 = (v3270 ^ v3323)
   t27 = concat(0x0, ((v3356 == 0) ? 0x1 : 0x0))
   t28 = concat(0x0, ((v3356 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v3373)
   t30 = (v3385 ^ v3383)
   t31 = (v3400 * v3383)
   t32 = (v3411 >> 0x3c)
   t33 = (v3420 >> 0x20)
   t34 = (v3422 >> (zext<64>(extract<7:0>(v3413)) & 0x3f))
   t35 = (v3429 ^ v3407)
   t36 = (v3436 * v3383)
   t37 = (v3443 ^ v3323)
   t38 = (v3467 ^ v3447)
   t39 = concat(0x0, ((v3481 == 1) ? 0x1 : 0x0))
   t40 = (v3498 ^ v3496)
   t41 = (v3500 * v3496)
   t42 = (v3511 >> 0x3c)
   t43 = (v3520 >> 0x20)
   t44 = (v3522 >> (zext<64>(extract<7:0>(v3513)) & 0x3f))
   t45 = (v3529 ^ v3507)
   t46 = (v3536 * v3496)
   t47 = (v3543 ^ v3454)
   t48 = (v3554 ^ v3547)
   t49 = concat(0x0, ((v3561 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v3578)
   t51 = zext<?>(v3595)
   t52 = (v3627 & v3019)
   t53 = (0x8 + v3625)
   t54 = (v3636 & v3019)
   t55 = (v3645 >> 0x22)
   t56 = zext<?>(v3673)
   t57 = zext<?>(v3676)
   t58 = (v3677 << 0x22)
   t59 = (v3685 | v3638)
   t60 = (v3699 - v3692)
   t61 = (v3692 - v3086)
   t62 = (v3730 & v3019)
   t63 = -(v3752)
   t64 = (v3754 & v3019)
   t65 = (v3625 - v3717)
   t66 = (v3777 >> 0x22)
   t67 = (v3769 & v3732)
   t68 = zext<?>(v3801)
   t69 = zext<?>(v3804)
   t70 = zext<?>(v3821)
   t71 = zext<?>(v3830)
   t72 = (v3831 << 0x22)
   t73 = (v3839 | v3786)
   t74 = (v3855 ^ v3853)
   t75 = (v3857 * v3853)
   t76 = (v3868 >> 0x3c)
   t77 = (v3877 >> 0x20)
   t78 = (v3879 >> (zext<64>(extract<7:0>(v3870)) & 0x3f))
   t79 = (v3886 ^ v3864)
   t80 = (v3902 ^ v3900)
   t81 = (v3904 * v3900)
   t82 = (v3915 >> 0x3c)
   t83 = (v3924 >> 0x20)
   t84 = (v3926 >> (zext<64>(extract<7:0>(v3917)) & 0x3f))
   t85 = (v3893 * v3853)
   t86 = (v3933 ^ v3911)
   t87 = (v3944 * v3900)
   t88 = (v3940 ^ v3951)
   t89 = (v3964 ^ v3955)
   t90 = concat(0x0, ((v3978 == 0) ? 0x1 : 0x0))
   t91 = (v3995 ^ v3993)
   t92 = (v3997 * v3993)
   t93 = (v4008 >> 0x3c)
   t94 = (v4017 >> 0x20)
   t95 = (v4019 >> (zext<64>(extract<7:0>(v4010)) & 0x3f))
   t96 = (v4026 ^ v4004)
   t97 = (v4033 * v3993)
   t98 = (v4040 ^ v3962)
   t99 = (v4062 ^ v4055)
  t100 = concat(0x0, ((v4076 == 0) ? 0x1 : 0x0))
  t101 = (v4071 | v3973)
  t102 = concat(0x0, ((v4103 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v4107)
  t104 = (v4119 ^ v4117)
  t105 = (v4121 * v4117)
  t106 = (v4132 >> 0x3c)
  t107 = (v4141 >> 0x20)
  t108 = (v4143 >> (zext<64>(extract<7:0>(v4134)) & 0x3f))
  t109 = (v4150 ^ v4128)
  t110 = (v4157 * v4117)
  t111 = (v4164 ^ v3962)
  t112 = concat(0x0, ((v4190 == 0) ? 0x1 : 0x0))
  t113 = concat(0x0, ((v4190 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v4370)
  t115 = (v3701 * v4371)
  t116 = (v4378 + v3709)
  t117 = (v4382 * v4402)
  t118 = (v4408 + v4404)
  t119 = (v4394 - v4404)
  t120 = (v4418 * v4371)
  t121 = (v4426 + v4410)
  t122 = (v4488 | v3476)
  t123 = concat(0x0, ((v4495 == 0) ? 0x1 : 0x0))
  t124 = (v4497 | v3358)
  t125 = (v4510 | v4430)
  t126 = (v4517 * v4462)
  t127 = (v4526 + v4452)
  t128 = (0x10 + v4553)
  t129 = (v4555 & v4557)
  t130 = zext<?>(v4574)
  t131 = (v4575 << 0x22)
  t132 = (v4583 | v4559)
  t133 = (v4597 + 0x8)
  t134 = (v4599 & v4557)
  t135 = zext<?>(v4622)
  t136 = (v4623 << 0x22)
  t137 = (v4631 | v4607)
  t138 = (v4647 - v4638)
  t139 = (v4638 - v4590)
  t140 = (v4649 * v4524)
  t141 = (v4667 + v4657)
  t142 = (v4671 * v4402)
  t143 = (v4685 - v4590)
  t144 = (v4687 - v4681)
  t145 = (v4590 - v4703)
  t146 = (v4705 - v4546)
  t147 = (v4713 + v4681)
  t148 = (v4729 + v4721)
  t149 = (v4695 * v4665)
  t150 = (v4731 + v4739)
  t151 = (v4546 + v4703)
  t152 = (v4879 | v4665)
  t153 = (v4871 * v4881)
  t154 = (v4888 + v4861)
  t155 = (v4645 - v4553)
  t156 = (v4904 * v4881)
  t157 = (v4922 ^ v4918)
  t158 = (v4924 * v4918)
  t159 = (v4935 >> 0x3c)
  t160 = (v4944 >> 0x20)
  t161 = (v4946 >> (zext<64>(extract<7:0>(v4937)) & 0x3f))
  t162 = (v4960 - v4859)
  t163 = (v4916 + v4962)
  t164 = (v4953 ^ v4931)
  t165 = (v4980 * v4918)
  t166 = (v4993 ^ v4991)
  t167 = (v4997 * v4991)
  t168 = (v5008 >> 0x3c)
  t169 = (v5017 >> 0x20)
  t170 = (v5019 >> (zext<64>(extract<7:0>(v5010)) & 0x3f))
  t171 = (v5026 ^ v5004)
  t172 = (v5033 * v4991)
  t173 = (v5040 ^ v4987)
  t174 = (v5053 ^ v5051)
  t175 = (v5055 * v5051)
  t176 = (v5066 >> 0x3c)
  t177 = (v5075 >> 0x20)
  t178 = (v5077 >> (zext<64>(extract<7:0>(v5068)) & 0x3f))
  t179 = (v5091 + v5044)
  t180 = (v5084 ^ v5062)
  t181 = (v5101 * v5051)
  t182 = (v5108 ^ v4987)
  t183 = (v5121 ^ v5119)
  t184 = (v5123 * v5119)
  t185 = (v5134 >> 0x3c)
  t186 = (v5143 >> 0x20)
  t187 = (v5145 >> (zext<64>(extract<7:0>(v5136)) & 0x3f))
  t188 = (v5159 ^ v5112)
  t189 = (v5152 ^ v5130)
  t190 = (v5168 * v5119)
  t191 = (v5175 ^ v4987)
  t192 = (v5186 ^ v5179)
  t193 = (v5188 | v5161)
  t194 = concat(0x0, ((v5237 == 1) ? 0x1 : 0x0))
  t195 = (v5243 ^ v5241)
  t196 = (v5245 * v5241)
  t197 = (v5256 >> 0x3c)
  t198 = (v5265 >> 0x20)
  t199 = (v5267 >> (zext<64>(extract<7:0>(v5258)) & 0x3f))
  t200 = (v5274 ^ v5252)
  t201 = (v5281 * v5241)
  t202 = (v5288 ^ v4987)
  t203 = concat(0x0, ((v5314 == 1) ? 0x1 : 0x0))
  t204 = (v5320 ^ v5318)
  t205 = (v5322 * v5318)
  t206 = (v5333 >> 0x3c)
  t207 = (v5342 >> 0x20)
  t208 = (v5344 >> (zext<64>(extract<7:0>(v5335)) & 0x3f))
  t209 = zext<?>(v5358)
  t210 = (v5359 * v5093)
  t211 = (v5370 - v5366)
  t212 = (v5372 + v5380)
  t213 = (v5351 ^ v5329)
  t214 = (v5390 * v5318)
  t215 = (v5397 ^ v3323)
  t216 = (v5420 - v5412)
  t217 = (v3846 ^ v5441)
  t218 = (v5443 * v5441)
  t219 = (v5454 >> 0x3c)
  t220 = (v5463 >> 0x20)
  t221 = (v5465 >> (zext<64>(extract<7:0>(v5456)) & 0x3f))
  t222 = (v5479 + v5433)
  t223 = (v5472 ^ v5450)
  t224 = (v5489 * v5441)
  t225 = (v5496 ^ v3962)
  t226 = zext<?>(v5518)
  t227 = concat(extract<63:8>(v5519), 0x0)
  t228 = (v5500 - v5412)
  t229 = (v5637 + v5606)
  t230 = (v5639 + v5629)
  t231 = (v5715 + v5659)
  t232 = (v6102 - v5412)
  t233 = (v6143 + v6135)
  t234 = (v5412 + v4200)
  t235 = (v6222 + v6230)
  t236 = (v6286 | v6279)
  t237 = (v6288 | v4078)
  t238 = (v6295 | v4340)
  t239 = (v6267 ^ v4265)
  t240 = (v6316 - v6309)
  t241 = (v6326 * v6318)
  t242 = (v6337 - v6339)
  t243 = (v6333 + v6309)
  t244 = (v6309 - v6339)
  t245 = (v6495 - v6493)
  t246 = (v6511 - v6493)
  t247 = (v6534 + v6526)
  t248 = (v6631 - v6633)
  t249 = (v6686 + v6633)
  t250 = (v6728 ^ v6720)
  t251 = (v6737 * v6730)
  t252 = (v6745 * v6743)
  t253 = (v6747 + v4252)
  t254 = (v6279 | v4497)
  t255 = (v6759 | v3358)
  t256 = (v6780 * v6751)
  t257 = (v6787 + v6739)
  t258 = (v6812 - v6818)
  t259 = (v6814 - v6818)
  t260 = (v6828 + v6818)
  t261 = (v6832 - v6828)
  t262 = (v6820 - v6828)
  t263 = (v6933 - v6940)
  t264 = (v6950 + v6942)
  t265 = (v6964 * v6940)
  t266 = (v7442 - v7440)
  t267 = (v7452 + v7444)
  t268 = (v7454 + v5606)
  t269 = (v7440 + v7348)
  t270 = (v7480 + v7478)
  t271 = (v7645 + v6246)
  t272 = (v7661 + v7653)
  t273 = (v7873 * v7871)
  t274 = (v7879 >> 0x20)
  t275 = (v7888 >> 0x3c)
  t276 = (v7881 >> (zext<64>(extract<7:0>(v7890)) & 0x3f))
  t277 = (v7897 ^ v7875)
  t278 = (v7904 * v7871)
  t279 = (v7911 ^ v7713)
  t280 = (v7939 * v7915)
  t281 = (v7945 ^ v7713)
  t282 = (v7947 ^ v7941)
  t283 = (v7961 * v7915)
  t284 = (v7967 ^ v7963)
  t285 = (v7915 * v7869)
  t286 = (v8006 - v8002)
  t287 = extract<63:56>(v2059)
  t288 = extract<55:48>(v2059)
  t289 = extract<47:40>(v2059)
  t290 = extract<39:32>(v2059)
  t291 = extract<31:24>(v2059)
  t292 = extract<23:16>(v2059)
  t293 = extract<15:8>(v2059)
  t294 = extract<63:56>(v2050)
  t295 = extract<55:48>(v2050)
  t296 = extract<47:40>(v2050)
  t297 = extract<39:32>(v2050)
  t298 = extract<31:24>(v2050)
  t299 = extract<23:16>(v2050)
  t300 = extract<15:8>(v2050)
  t301 = extract<63:56>(v2056)
  t302 = extract<55:48>(v2056)
  t303 = extract<47:40>(v2056)
  t304 = extract<39:32>(v2056)
  t305 = extract<31:24>(v2056)
  t306 = extract<23:16>(v2056)
  t307 = extract<15:8>(v2056)
  t308 = extract<63:56>(v2048)
  t309 = extract<55:48>(v2048)
  t310 = extract<47:40>(v2048)
  t311 = extract<39:32>(v2048)
  t312 = extract<31:24>(v2048)
  t313 = extract<23:16>(v2048)
  t314 = extract<15:8>(v2048)
  t315 = extract<63:56>(v2049)
  t316 = extract<55:48>(v2049)
  t317 = extract<47:40>(v2049)
  t318 = extract<39:32>(v2049)
  t319 = extract<31:24>(v2049)
  t320 = extract<23:16>(v2049)
  t321 = extract<15:8>(v2049)
  t322 = extract<63:56>(v2055)
  t323 = extract<55:48>(v2055)
  t324 = extract<47:40>(v2055)
  t325 = extract<39:32>(v2055)
  t326 = extract<31:24>(v2055)
  t327 = extract<23:16>(v2055)
  t328 = extract<15:8>(v2055)
  t329 = extract<63:56>(v2054)
  t330 = extract<55:48>(v2054)
  t331 = extract<47:40>(v2054)
  t332 = extract<39:32>(v2054)
  t333 = extract<31:24>(v2054)
  t334 = extract<23:16>(v2054)
  t335 = extract<15:8>(v2054)
  t336 = extract<63:56>(v2051)
  t337 = extract<55:48>(v2051)
  t338 = extract<47:40>(v2051)
  t339 = extract<39:32>(v2051)
  t340 = extract<31:24>(v2051)
  t341 = extract<23:16>(v2051)
  t342 = extract<15:8>(v2051)
  t343 = extract<63:56>(v2247)
  t344 = extract<55:48>(v2247)
  t345 = extract<47:40>(v2247)
  t346 = extract<39:32>(v2247)
  t347 = extract<31:24>(v2247)
  t348 = extract<23:16>(v2247)
  t349 = extract<15:8>(v2247)
  t350 = extract<63:56>(v2058)
  t351 = extract<55:48>(v2058)
  t352 = extract<47:40>(v2058)
  t353 = extract<39:32>(v2058)
  t354 = extract<31:24>(v2058)
  t355 = extract<23:16>(v2058)
  t356 = extract<15:8>(v2058)
  t357 = extract<63:56>(v2053)
  t358 = extract<55:48>(v2053)
  t359 = extract<47:40>(v2053)
  t360 = extract<39:32>(v2053)
  t361 = extract<31:24>(v2053)
  t362 = extract<23:16>(v2053)
  t363 = extract<15:8>(v2053)
  t364 = extract<63:56>(v2057)
  t365 = extract<55:48>(v2057)
  t366 = extract<47:40>(v2057)
  t367 = extract<39:32>(v2057)
  t368 = extract<31:24>(v2057)
  t369 = extract<23:16>(v2057)
  t370 = extract<15:8>(v2057)
  t371 = extract<63:56>(v2851)
  t372 = extract<55:48>(v2851)
  t373 = extract<47:40>(v2851)
  t374 = extract<39:32>(v2851)
  t375 = extract<31:24>(v2851)
  t376 = extract<23:16>(v2851)
  t377 = extract<15:8>(v2851)
  t378 = (v3159 - v3023)
  t379 = (0x1800 + zext<?>(v3168))
  t380 = (v3126 - 0x1)
  t381 = ((v3174 + 0xffffffff) + zext<?>(v3185))
  t382 = (v3191 - extract<31:0>(v3152))
  t383 = (v3327 - v3334)
  t384 = extract<31:0>(v3371)
  t385 = ((v3356 == 1) ? 0x1 : 0x0)
  t386 = extract<63:56>(v3278)
  t387 = extract<55:48>(v3278)
  t388 = extract<47:40>(v3278)
  t389 = extract<39:32>(v3278)
  t390 = extract<31:24>(v3278)
  t391 = extract<23:16>(v3278)
  t392 = extract<15:8>(v3278)
  t393 = extract<63:56>(v3323)
  t394 = extract<55:48>(v3323)
  t395 = extract<47:40>(v3323)
  t396 = extract<39:32>(v3323)
  t397 = extract<31:24>(v3323)
  t398 = extract<23:16>(v3323)
  t399 = extract<15:8>(v3323)
  t400 = extract<63:56>(v3476)
  t401 = extract<55:48>(v3476)
  t402 = extract<47:40>(v3476)
  t403 = extract<39:32>(v3476)
  t404 = extract<31:24>(v3476)
  t405 = extract<23:16>(v3476)
  t406 = extract<15:8>(v3476)
  t407 = extract<63:56>(v3556)
  t408 = extract<55:48>(v3556)
  t409 = extract<47:40>(v3556)
  t410 = extract<39:32>(v3556)
  t411 = extract<31:24>(v3556)
  t412 = extract<23:16>(v3556)
  t413 = extract<15:8>(v3556)
  t414 = (extract<31:0>(v3576) & extract<31:0>(v3494))
  t415 = extract<31:24>(v3578)
  t416 = extract<23:16>(v3578)
  t417 = extract<15:8>(v3578)
  t418 = extract<7:0>(v3578)
  t419 = (v3578 & v3373)
  t420 = extract<63:56>(v3596)
  t421 = extract<55:48>(v3596)
  t422 = extract<47:40>(v3596)
  t423 = extract<39:32>(v3596)
  t424 = extract<31:24>(v3595)
  t425 = extract<23:16>(v3595)
  t426 = extract<15:8>(v3595)
  t427 = extract<63:56>(v3625)
  t428 = extract<55:48>(v3625)
  t429 = extract<47:40>(v3625)
  t430 = extract<39:32>(v3625)
  t431 = extract<31:24>(v3625)
  t432 = extract<23:16>(v3625)
  t433 = extract<15:8>(v3625)
  t434 = (v3638 - v3629)
  t435 = extract<31:0>(v3658)
  t436 = (v3673 + zext<?>(v3667))
  t437 = extract<63:56>(v3717)
  t438 = extract<55:48>(v3717)
  t439 = extract<47:40>(v3717)
  t440 = extract<39:32>(v3717)
  t441 = extract<31:24>(v3717)
  t442 = extract<23:16>(v3717)
  t443 = extract<15:8>(v3717)
  t444 = extract<63:56>(v3734)
  t445 = extract<55:48>(v3734)
  t446 = extract<47:40>(v3734)
  t447 = extract<39:32>(v3734)
  t448 = extract<31:24>(v3734)
  t449 = extract<23:16>(v3734)
  t450 = extract<15:8>(v3734)
  t451 = (v3786 - v3629)
  t452 = (v3801 + zext<?>(v3795))
  t453 = (v3762 - 0x1)
  t454 = ((v3804 + 0xffffffff) + zext<?>(v3815))
  t455 = (v3821 - extract<31:0>(v3779))
  t456 = extract<63:56>(v3962)
  t457 = extract<55:48>(v3962)
  t458 = extract<47:40>(v3962)
  t459 = extract<39:32>(v3962)
  t460 = extract<31:24>(v3962)
  t461 = extract<23:16>(v3962)
  t462 = extract<15:8>(v3962)
  t463 = extract<31:0>(v4105)
  t464 = ((v4103 == 1) ? 0x1 : 0x0)
  t465 = (v4168 - v4175)
  t466 = extract<63:56>(v4213)
  t467 = extract<55:48>(v4213)
  t468 = extract<47:40>(v4213)
  t469 = extract<39:32>(v4213)
  t470 = extract<31:24>(v4213)
  t471 = extract<23:16>(v4213)
  t472 = extract<15:8>(v4213)
  t473 = extract<63:56>(v4226)
  t474 = extract<55:48>(v4226)
  t475 = extract<47:40>(v4226)
  t476 = extract<39:32>(v4226)
  t477 = extract<31:24>(v4226)
  t478 = extract<23:16>(v4226)
  t479 = extract<15:8>(v4226)
  t480 = extract<63:56>(v4239)
  t481 = extract<55:48>(v4239)
  t482 = extract<47:40>(v4239)
  t483 = extract<39:32>(v4239)
  t484 = extract<31:24>(v4239)
  t485 = extract<23:16>(v4239)
  t486 = extract<15:8>(v4239)
  t487 = extract<63:56>(v4252)
  t488 = extract<55:48>(v4252)
  t489 = extract<47:40>(v4252)
  t490 = extract<39:32>(v4252)
  t491 = extract<31:24>(v4252)
  t492 = extract<23:16>(v4252)
  t493 = extract<15:8>(v4252)
  t494 = extract<63:56>(v4265)
  t495 = extract<55:48>(v4265)
  t496 = extract<47:40>(v4265)
  t497 = extract<39:32>(v4265)
  t498 = extract<31:24>(v4265)
  t499 = extract<23:16>(v4265)
  t500 = extract<15:8>(v4265)
  t501 = (v4107 & extract<31:0>(v4355))
  t502 = (v4559 - v3629)
  t503 = (extract<31:0>(v3658) + zext<?>(v4568))
  t504 = (v4607 - v3734)
  t505 = (extract<31:0>(v3779) + zext<?>(v4616))
  t506 = extract<63:56>(v4665)
  t507 = extract<55:48>(v4665)
  t508 = extract<47:40>(v4665)
  t509 = extract<39:32>(v4665)
  t510 = extract<31:24>(v4370)
  t511 = extract<23:16>(v4370)
  t512 = extract<15:8>(v4370)
  t513 = extract<63:56>(v4776)
  t514 = extract<55:48>(v4776)
  t515 = extract<47:40>(v4776)
  t516 = extract<39:32>(v4776)
  t517 = extract<31:24>(v4776)
  t518 = extract<23:16>(v4776)
  t519 = extract<15:8>(v4776)
  t520 = (v5292 - v5299)
  t521 = (extract<31:0>(v5316) & extract<31:0>(v5239))
  t522 = extract<63:56>(v5401)
  t523 = extract<55:48>(v5401)
  t524 = extract<47:40>(v5401)
  t525 = extract<39:32>(v5401)
  t526 = extract<31:24>(v5401)
  t527 = extract<23:16>(v5401)
  t528 = extract<15:8>(v5401)
  t529 = extract<63:56>(v5500)
  t530 = extract<55:48>(v5500)
  t531 = extract<47:40>(v5500)
  t532 = extract<39:32>(v5500)
  t533 = extract<31:24>(v5500)
  t534 = extract<23:16>(v5500)
  t535 = extract<15:8>(v5500)
  t536 = extract<63:56>(v5606)
  t537 = extract<55:48>(v5606)
  t538 = extract<47:40>(v5606)
  t539 = extract<39:32>(v5606)
  t540 = extract<31:24>(v5606)
  t541 = extract<23:16>(v5606)
  t542 = extract<15:8>(v5606)
  t543 = extract<63:56>(v5903)
  t544 = extract<55:48>(v5903)
  t545 = extract<47:40>(v5903)
  t546 = extract<39:32>(v5903)
  t547 = extract<31:24>(v5903)
  t548 = extract<23:16>(v5903)
  t549 = extract<15:8>(v5903)
  t550 = extract<63:56>(v6063)
  t551 = extract<55:48>(v6063)
  t552 = extract<47:40>(v6063)
  t553 = extract<39:32>(v6063)
  t554 = extract<31:24>(v6063)
  t555 = extract<23:16>(v6063)
  t556 = extract<15:8>(v6063)
  t557 = extract<63:56>(v6078)
  t558 = extract<55:48>(v6078)
  t559 = extract<47:40>(v6078)
  t560 = extract<39:32>(v6078)
  t561 = extract<31:24>(v6078)
  t562 = extract<23:16>(v6078)
  t563 = extract<15:8>(v6078)
  t564 = extract<63:56>(v6246)
  t565 = extract<55:48>(v6246)
  t566 = extract<47:40>(v6246)
  t567 = extract<39:32>(v6246)
  t568 = extract<31:24>(v6246)
  t569 = extract<23:16>(v6246)
  t570 = extract<15:8>(v6246)
  t571 = extract<63:56>(v6461)
  t572 = extract<55:48>(v6461)
  t573 = extract<47:40>(v6461)
  t574 = extract<39:32>(v6461)
  t575 = extract<31:24>(v6461)
  t576 = extract<23:16>(v6461)
  t577 = extract<15:8>(v6461)
  t578 = extract<63:56>(v6586)
  t579 = extract<55:48>(v6586)
  t580 = extract<47:40>(v6586)
  t581 = extract<39:32>(v6586)
  t582 = extract<31:24>(v6586)
  t583 = extract<23:16>(v6586)
  t584 = extract<15:8>(v6586)
  t585 = extract<63:56>(v6373)
  t586 = extract<55:48>(v6373)
  t587 = extract<47:40>(v6373)
  t588 = extract<39:32>(v6373)
  t589 = extract<31:24>(v6373)
  t590 = extract<23:16>(v6373)
  t591 = extract<15:8>(v6373)
  t592 = extract<63:56>(v6690)
  t593 = extract<55:48>(v6690)
  t594 = extract<47:40>(v6690)
  t595 = extract<39:32>(v6690)
  t596 = extract<31:24>(v6690)
  t597 = extract<23:16>(v6690)
  t598 = extract<15:8>(v6690)
  t599 = extract<63:56>(v6791)
  t600 = extract<55:48>(v6791)
  t601 = extract<47:40>(v6791)
  t602 = extract<39:32>(v6791)
  t603 = extract<31:24>(v6791)
  t604 = extract<23:16>(v6791)
  t605 = extract<15:8>(v6791)
  t606 = extract<63:56>(v6912)
  t607 = extract<55:48>(v6912)
  t608 = extract<47:40>(v6912)
  t609 = extract<39:32>(v6912)
  t610 = extract<31:24>(v6912)
  t611 = extract<23:16>(v6912)
  t612 = extract<15:8>(v6912)
  t613 = extract<63:56>(v7042)
  t614 = extract<55:48>(v7042)
  t615 = extract<47:40>(v7042)
  t616 = extract<39:32>(v7042)
  t617 = extract<31:24>(v7042)
  t618 = extract<23:16>(v7042)
  t619 = extract<15:8>(v7042)
  t620 = extract<63:56>(v7494)
  t621 = extract<55:48>(v7494)
  t622 = extract<47:40>(v7494)
  t623 = extract<39:32>(v7494)
  t624 = extract<31:24>(v7494)
  t625 = extract<23:16>(v7494)
  t626 = extract<15:8>(v7494)
  t627 = extract<63:56>(v7719)
  t628 = extract<55:48>(v7719)
  t629 = extract<47:40>(v7719)
  t630 = extract<39:32>(v7719)
  t631 = extract<31:24>(v7719)
  t632 = extract<23:16>(v7719)
  t633 = extract<15:8>(v7719)
  t634 = extract<63:56>(v7723)
  t635 = extract<55:48>(v7723)
  t636 = extract<47:40>(v7723)
  t637 = extract<39:32>(v7723)
  t638 = extract<31:24>(v7723)
  t639 = extract<23:16>(v7723)
  t640 = extract<15:8>(v7723)
  t641 = extract<63:56>(v7743)
  t642 = extract<55:48>(v7743)
  t643 = extract<47:40>(v7743)
  t644 = extract<39:32>(v7743)
  t645 = extract<31:24>(v7743)
  t646 = extract<23:16>(v7743)
  t647 = extract<15:8>(v7743)
  t648 = extract<63:56>(v7733)
  t649 = extract<55:48>(v7733)
  t650 = extract<47:40>(v7733)
  t651 = extract<39:32>(v7733)
  t652 = extract<31:24>(v7733)
  t653 = extract<23:16>(v7733)
  t654 = extract<15:8>(v7733)
  t655 = extract<63:56>(v7739)
  t656 = extract<55:48>(v7739)
  t657 = extract<47:40>(v7739)
  t658 = extract<39:32>(v7739)
  t659 = extract<31:24>(v7739)
  t660 = extract<23:16>(v7739)
  t661 = extract<15:8>(v7739)
  t662 = extract<63:56>(v7697)
  t663 = extract<55:48>(v7697)
  t664 = extract<47:40>(v7697)
  t665 = extract<39:32>(v7697)
  t666 = extract<31:24>(v7697)
  t667 = extract<23:16>(v7697)
  t668 = extract<15:8>(v7697)
  t669 = extract<63:56>(v7731)
  t670 = extract<55:48>(v7731)
  t671 = extract<47:40>(v7731)
  t672 = extract<39:32>(v7731)
  t673 = extract<31:24>(v7731)
  t674 = extract<23:16>(v7731)
  t675 = extract<15:8>(v7731)
  t676 = extract<7:0>(v8008)
  t677 = (0x2 * extract<7:0>(v8008))
  t678 = (0x3 * extract<7:0>(v8008))
  t679 = (0x4 * extract<7:0>(v8008))
  t680 = (0x5 * extract<7:0>(v8008))
  t681 = (0x6 * extract<7:0>(v8008))
  t682 = (0x7 * extract<7:0>(v8008))
  t683 = (0x8 * extract<7:0>(v8008))
  t684 = (0x9 * extract<7:0>(v8008))
  t685 = (0xa * extract<7:0>(v8008))
  t686 = (0xb * extract<7:0>(v8008))
  t687 = (0xc * extract<7:0>(v8008))
  t688 = (0xd * extract<7:0>(v8008))
  t689 = (0xe * extract<7:0>(v8008))
  t690 = (0xf * extract<7:0>(v8008))
  t691 = (0x10 * extract<7:0>(v8008))
  t692 = (0x11 * extract<7:0>(v8008))
  t693 = (0x12 * extract<7:0>(v8008))
  t694 = (0x13 * extract<7:0>(v8008))
  t695 = (0x14 * extract<7:0>(v8008))
  t696 = (0x15 * extract<7:0>(v8008))
  t697 = (0x16 * extract<7:0>(v8008))
  t698 = (0x17 * extract<7:0>(v8008))
  t699 = (0x18 * extract<7:0>(v8008))
  t700 = (0x19 * extract<7:0>(v8008))
  t701 = (0x1a * extract<7:0>(v8008))
  t702 = (0x1b * extract<7:0>(v8008))
  t703 = (0x1c * extract<7:0>(v8008))
  t704 = (0x1d * extract<7:0>(v8008))
  t705 = (0x1e * extract<7:0>(v8008))
  t706 = (0x1f * extract<7:0>(v8008))
  t707 = (0x20 * extract<7:0>(v8008))
  t708 = (0x21 * extract<7:0>(v8008))
  t709 = (0x22 * extract<7:0>(v8008))
  t710 = (0x23 * extract<7:0>(v8008))
  t711 = (0x24 * extract<7:0>(v8008))
  t712 = (0x25 * extract<7:0>(v8008))
  t713 = (0x26 * extract<7:0>(v8008))
  t714 = (0x27 * extract<7:0>(v8008))
  t715 = (0x28 * extract<7:0>(v8008))
  t716 = (0x29 * extract<7:0>(v8008))
  t717 = (0x2a * extract<7:0>(v8008))
  t718 = (0x2b * extract<7:0>(v8008))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f00d42: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18163bbee: mov rbp, rsp
    rbp = v2770;

    // 0x18163bbf8: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x18163bc26: mov rdx, rcx
    rdx = v2792;

    // 0x18163bc35: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x18163bc44: mov rsi, rcx
    rsi = v2853;

    // 0x18163bc47: mov r9, rcx
    r9 = v2853;

    // 0x18163bc4a: sub rsi, rdi
    rsi = t1;

    // 0x18163bc55: mov r8, rax
    r8 = v2849;

    // 0x18163bcb0: add rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18163bcce: mov rax, rdx
    rax = v3017;

    // 0x18163bcdb: mov r8, rdx
    r8 = v3017;

    // 0x18163bcec: mov rbx, r12
    rbx = v2673;

    // 0x18163bcfd: mov rcx, r12
    rcx = v3086;

    // 0x18163bd07: mov rsi, rdi
    rsi = v2851;

    // 0x18163bd0a: mov rcx, rdi
    rcx = v2851;

    // 0x18163bd0d: neg rcx
    rcx = t2;

    // 0x18163bd10: and rcx, r11
    rcx = t3;

    // 0x18163bd13: sub rdx, rdi
    rdx = t4;

    // 0x18163bd1a: shr rsi, 0x22
    rsi = t5;

    // 0x18163bd1e: and rdx, r11
    rdx = t6;

    // 0x18163bd24: adc r8d, 0
    r8 = t7;

    // 0x18163bd2c: adc r8d, -1
    r8 = t8;

    // 0x18163bd30: sub r8d, esi
    r8 = t9;

    // 0x18163bd33: shl r8, 0x22
    r8 = t10;

    // 0x18163bd37: or r8, rdx
    r8 = t11;

    // 0x18163bd44: mov rsi, r8
    rsi = v3216;

    // 0x18163bd47: xor rsi, rdx
    rsi = t12;

    // 0x18163bd4a: imul rsi, rdx
    rsi = t13;

    // 0x18163bd4e: mov rcx, rsi
    rcx = v3234;

    // 0x18163bd51: shr rcx, 0x3c
    rcx = t14;

    // 0x18163bd55: mov rax, rsi
    rax = v3234;

    // 0x18163bd58: shr rax, 0x20
    rax = t15;

    // 0x18163bd5c: shr rax, cl
    rax = t16;

    // 0x18163bd5f: xor rax, rsi
    rax = t17;

    // 0x18163bd62: imul rax, rdx
    rax = t18;

    // 0x18163bd70: mov rsi, r8
    rsi = v3216;

    // 0x18163bd73: mov r9, r8
    r9 = v3216;

    // 0x18163bd76: xor rsi, rdx
    rsi = t19;

    // 0x18163bd79: imul rsi, rdx
    rsi = t20;

    // 0x18163bd7d: mov rcx, rsi
    rcx = v3287;

    // 0x18163bd80: shr rcx, 0x3c
    rcx = t21;

    // 0x18163bd84: mov rdi, rsi
    rdi = v3287;

    // 0x18163bd87: shr rdi, 0x20
    rdi = t22;

    // 0x18163bd8b: shr rdi, cl
    rdi = t23;

    // 0x18163bd8e: xor rdi, rsi
    rdi = t24;

    // 0x18163bd91: imul rdi, rdx
    rdi = t25;

    // 0x18163bd95: xor rax, rdi
    rax = t26;

    // 0x18163bda9: setne sil
    rsi = t27;

    // 0x18163bdb4: sete dl
    rdx = t28;

    // 0x18163bdb7: mov r8d, edx
    r8 = t29;

    // 0x18163bdc7: mov rdx, r9
    rdx = v3278;

    // 0x18163bdca: mov r10, r9
    r10 = v3278;

    // 0x18163bdd1: xor rdx, rax
    rdx = t30;

    // 0x18163bdd4: imul rdx, rax
    rdx = t31;

    // 0x18163bdd8: mov rcx, rdx
    rcx = v3407;

    // 0x18163bddb: shr rcx, 0x3c
    rcx = t32;

    // 0x18163bddf: mov rsi, rdx
    rsi = v3407;

    // 0x18163bde2: shr rsi, 0x20
    rsi = t33;

    // 0x18163bde6: shr rsi, cl
    rsi = t34;

    // 0x18163bde9: xor rsi, rdx
    rsi = t35;

    // 0x18163bdec: imul rsi, rax
    rsi = t36;

    // 0x18163bdf0: xor rsi, rdi
    rsi = t37;

    // 0x18163bdf3: mov r9, rdi
    r9 = v3323;

    // 0x18163be06: xor rcx, rsi
    rcx = t38;

    // 0x18163be0d: sete al
    rax = t39;

    // 0x18163be1a: mov rsi, r10
    rsi = v3387;

    // 0x18163be1d: xor rsi, rdx
    rsi = t40;

    // 0x18163be20: imul rsi, rdx
    rsi = t41;

    // 0x18163be24: mov rcx, rsi
    rcx = v3507;

    // 0x18163be27: shr rcx, 0x3c
    rcx = t42;

    // 0x18163be2b: mov rdi, rsi
    rdi = v3507;

    // 0x18163be2e: shr rdi, 0x20
    rdi = t43;

    // 0x18163be32: shr rdi, cl
    rdi = t44;

    // 0x18163be35: xor rdi, rsi
    rdi = t45;

    // 0x18163be38: imul rdi, rdx
    rdi = t46;

    // 0x18163be3c: xor rdi, r9
    rdi = t47;

    // 0x18163be49: xor rcx, rdi
    rcx = t48;

    // 0x18163be55: sete cl
    rcx = t49;

    // 0x18163be58: and ecx, eax
    rcx = t50;

    // 0x18163be5d: mov eax, ecx
    rax = t50;

    // 0x18163be5f: and eax, r8d
    rax = t51;

    // 0x18163be70: mov rcx, qword ptr [rbx + 0xc8]
    rcx = v2051;

    // 0x18163be77: mov r13, rcx
    r13 = v3625;

    // 0x18163be7a: and r13, r11
    r13 = t52;

    // 0x18163be7d: lea rax, [rcx + 8]
    rax = t53;

    // 0x18163be81: and rax, r11
    rax = t54;

    // 0x18163be84: mov r10, rcx
    r10 = v3625;

    // 0x18163be8e: shr r10, 0x22
    r10 = t55;

    // 0x18163be95: mov edx, r10d
    rdx = t56;

    // 0x18163be98: adc edx, 0
    rdx = t57;

    // 0x18163be9b: shl rdx, 0x22
    rdx = t58;

    // 0x18163be9f: or rdx, rax
    rdx = t59;

    // 0x18163bea9: sub r14, rdx
    r14 = t60;

    // 0x18163beac: sub rdx, r12
    rdx = t61;

    // 0x18163beaf: mov rsi, qword ptr [rbx + 0xa0]
    rsi = v2055;

    // 0x18163beba: mov rax, rsi
    rax = v3717;

    // 0x18163bebd: mov rdi, r11
    rdi = v3019;

    // 0x18163bec0: and rax, r11
    rax = t62;

    // 0x18163bec7: mov rax, rsi
    rax = v3717;

    // 0x18163beca: neg rax
    rax = t63;

    // 0x18163becd: and rax, r11
    rax = t64;

    // 0x18163bed0: sub rcx, rsi
    rcx = t65;

    // 0x18163bed3: mov r11, rsi
    r11 = v3717;

    // 0x18163bed6: shr r11, 0x22
    r11 = t66;

    // 0x18163beda: and rcx, rdi
    rcx = t67;

    // 0x18163bee0: mov ebx, r10d
    rbx = t68;

    // 0x18163bee3: adc ebx, 0
    rbx = t69;

    // 0x18163beea: adc ebx, -1
    rbx = t70;

    // 0x18163beed: sub ebx, r11d
    rbx = t71;

    // 0x18163bef0: shl rbx, 0x22
    rbx = t72;

    // 0x18163bef4: or rbx, rcx
    rbx = t73;

    // 0x18163bf01: mov r8, rbx
    r8 = v3846;

    // 0x18163bf04: xor r8, rdi
    r8 = t74;

    // 0x18163bf07: imul r8, rdi
    r8 = t75;

    // 0x18163bf0b: mov rcx, r8
    rcx = v3864;

    // 0x18163bf0e: shr rcx, 0x3c
    rcx = t76;

    // 0x18163bf12: mov r15, r8
    r15 = v3864;

    // 0x18163bf15: shr r15, 0x20
    r15 = t77;

    // 0x18163bf19: shr r15, cl
    r15 = t78;

    // 0x18163bf1c: xor r15, r8
    r15 = t79;

    // 0x18163bf29: mov r9, rbx
    r9 = v3846;

    // 0x18163bf2c: xor r9, rax
    r9 = t80;

    // 0x18163bf2f: imul r9, rax
    r9 = t81;

    // 0x18163bf33: mov rcx, r9
    rcx = v3911;

    // 0x18163bf36: shr rcx, 0x3c
    rcx = t82;

    // 0x18163bf3a: mov r8, r9
    r8 = v3911;

    // 0x18163bf3d: shr r8, 0x20
    r8 = t83;

    // 0x18163bf41: shr r8, cl
    r8 = t84;

    // 0x18163bf44: imul r15, rdi
    r15 = t85;

    // 0x18163bf48: xor r8, r9
    r8 = t86;

    // 0x18163bf4b: imul r8, rax
    r8 = t87;

    // 0x18163bf4f: xor r15, r8
    r15 = t88;

    // 0x18163bf52: mov rsi, r8
    rsi = v3951;

    // 0x18163bf61: xor rax, r15
    rax = t89;

    // 0x18163bf64: setne cl
    rcx = t90;

    // 0x18163bf78: mov r8, rbx
    r8 = v3846;

    // 0x18163bf7b: xor r8, rdi
    r8 = t91;

    // 0x18163bf7e: imul r8, rdi
    r8 = t92;

    // 0x18163bf82: mov rcx, r8
    rcx = v4004;

    // 0x18163bf85: shr rcx, 0x3c
    rcx = t93;

    // 0x18163bf89: mov r9, r8
    r9 = v4004;

    // 0x18163bf8c: shr r9, 0x20
    r9 = t94;

    // 0x18163bf90: shr r9, cl
    r9 = t95;

    // 0x18163bf93: xor r9, r8
    r9 = t96;

    // 0x18163bf96: imul r9, rdi
    r9 = t97;

    // 0x18163bf9e: xor r9, rsi
    r9 = t98;

    // 0x18163bfad: xor rcx, r9
    rcx = t99;

    // 0x18163bfb0: setne dil
    rdi = t100;

    // 0x18163bfbd: or rcx, rax
    rcx = t101;

    // 0x18163bfc0: sete dil
    rdi = t102;

    // 0x18163bfc4: mov r9d, edi
    r9 = t103;

    // 0x18163bfd7: mov rdi, rbx
    rdi = v3846;

    // 0x18163bfda: xor rdi, rax
    rdi = t104;

    // 0x18163bfdd: imul rdi, rax
    rdi = t105;

    // 0x18163bfe1: mov rcx, rdi
    rcx = v4128;

    // 0x18163bfe4: shr rcx, 0x3c
    rcx = t106;

    // 0x18163bfe8: mov r8, rdi
    r8 = v4128;

    // 0x18163bfeb: shr r8, 0x20
    r8 = t107;

    // 0x18163bfef: shr r8, cl
    r8 = t108;

    // 0x18163bff2: xor r8, rdi
    r8 = t109;

    // 0x18163bff5: imul r8, rax
    r8 = t110;

    // 0x18163bff9: xor r8, rsi
    r8 = t111;

    // 0x18163c01e: mov rax, qword ptr [rbp - 0xb0]
    rax = v3067;

    // 0x18163c025: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x18163c02f: mov rcx, qword ptr [rax + 8]
    rcx = v2059;

    // 0x18163c03a: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x18163c045: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x18163c053: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2247;

    // 0x18163c061: mov rcx, qword ptr [rax + 0x138]
    rcx = v2053;

    // 0x18163c06f: mov rcx, qword ptr [rax + 0x170]
    rcx = v2411;

    // 0x18163c099: mov rax, qword ptr [rbp - 0x10]
    rax = v2867;

    // 0x18163c09d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2851;

    // 0x18163c0a5: setne dil
    rdi = t112;

    // 0x18163c0b5: sete al
    rax = t113;

    // 0x18163c0bf: mov ecx, r9d
    rcx = t103;

    // 0x18163c0c2: and ecx, eax
    rcx = t114;

    // 0x18163c0c4: imul r14, rcx
    r14 = t115;

    // 0x18163c0c8: add r14, rdx
    r14 = t116;

    // 0x18163c0d2: mov rax, rsi
    rax = v4390;

    // 0x18163c0d8: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3596;

    // 0x18163c0df: imul r14, r9
    r14 = t117;

    // 0x18163c0e3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3095;

    // 0x18163c0e7: add rdx, r14
    rdx = t118;

    // 0x18163c0ea: sub rax, r14
    rax = t119;

    // 0x18163c0ed: imul rax, rcx
    rax = t120;

    // 0x18163c0f1: mov rdi, rcx
    rdi = v4371;

    // 0x18163c0f4: add rax, rdx
    rax = t121;

    // 0x18163c0f7: mov r8, qword ptr [rbp - 0x60]
    r8 = v2849;

    // 0x18163c10a: mov rax, r15
    rax = v4448;

    // 0x18163c110: mov rcx, rsi
    rcx = v4390;

    // 0x18163c113: sub rcx, r15
    rcx = v4460;

    // 0x18163c11d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3556;

    // 0x18163c121: or rdx, qword ptr [rbp - 0x50]
    rdx = t122;

    // 0x18163c125: setne r12b
    r12 = t123;

    // 0x18163c12d: or r12, qword ptr [rbp - 0xd8]
    r12 = t124;

    // 0x18163c134: or r12, rdi
    r12 = t125;

    // 0x18163c137: mov rdx, rdi
    rdx = v4430;

    // 0x18163c13a: imul r12, rcx
    r12 = t126;

    // 0x18163c13e: add r12, rax
    r12 = t127;

    // 0x18163c14f: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2792;

    // 0x18163c156: mov r14, qword ptr [rbp - 0x98]
    r14 = v3625;

    // 0x18163c15d: lea rax, [r14 + 0x10]
    rax = t128;

    // 0x18163c16b: and rax, rcx
    rax = t129;

    // 0x18163c171: adc r10d, 0
    r10 = t130;

    // 0x18163c175: shl r10, 0x22
    r10 = t131;

    // 0x18163c179: or r10, rax
    r10 = t132;

    // 0x18163c17c: mov rax, qword ptr [rbp - 0x78]
    rax = v3717;

    // 0x18163c180: add rax, 8
    rax = t133;

    // 0x18163c184: and rax, rcx
    rax = t134;

    // 0x18163c18b: adc r11d, 0
    r11 = t135;

    // 0x18163c18f: shl r11, 0x22
    r11 = t136;

    // 0x18163c193: or r11, rax
    r11 = t137;

    // 0x18163c19d: mov rax, r8
    rax = v4645;

    // 0x18163c1a0: sub rax, r11
    rax = t138;

    // 0x18163c1a3: sub r11, r10
    r11 = t139;

    // 0x18163c1a6: mov r13, rdx
    r13 = v4524;

    // 0x18163c1a9: imul rax, rdx
    rax = t140;

    // 0x18163c1ad: add rax, r11
    rax = t141;

    // 0x18163c1b0: mov r11, r9
    r11 = v4402;

    // 0x18163c1b3: imul rax, r9
    rax = t142;

    // 0x18163c1b7: mov rcx, r8
    rcx = v4645;

    // 0x18163c1ba: sub rcx, r10
    rcx = t143;

    // 0x18163c1bd: sub rcx, rax
    rcx = t144;

    // 0x18163c1c0: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2851;

    // 0x18163c1c4: sub r10, rdx
    r10 = t145;

    // 0x18163c1c7: sub r10, rsi
    r10 = t146;

    // 0x18163c1ca: add r10, rax
    r10 = t147;

    // 0x18163c1d7: add rax, r10
    rax = t148;

    // 0x18163c1da: imul rcx, r13
    rcx = t149;

    // 0x18163c1e2: add rax, rcx
    rax = t150;

    // 0x18163c1e5: mov r10, qword ptr [rbp - 0x60]
    r10 = v2849;

    // 0x18163c1ed: add rsi, rdx
    rsi = t151;

    // 0x18163c1f0: add rsi, rax
    rsi = v4768;

    // 0x18163c225: add rcx, rdx
    rcx = v4832;

    // 0x18163c22c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3017;

    // 0x18163c233: mov rax, rcx
    rax = v4855;

    // 0x18163c240: mov rdx, r8
    rdx = v4645;

    // 0x18163c246: mov rcx, r11
    rcx = v4679;

    // 0x18163c249: or rcx, r13
    rcx = t152;

    // 0x18163c24c: imul rdx, rcx
    rdx = t153;

    // 0x18163c250: add rdx, rax
    rdx = t154;

    // 0x18163c253: mov r11, rdx
    r11 = v4892;

    // 0x18163c256: mov rdi, r14
    rdi = v4553;

    // 0x18163c259: sub r8, r14
    r8 = t155;

    // 0x18163c25c: imul r8, rcx
    r8 = t156;

    // 0x18163c260: mov r14, r8
    r14 = v4912;

    // 0x18163c26d: mov r8, qword ptr [rbp - 0x90]
    r8 = v4213;

    // 0x18163c274: mov rsi, r8
    rsi = v4920;

    // 0x18163c277: xor rsi, rdx
    rsi = t157;

    // 0x18163c27a: imul rsi, rdx
    rsi = t158;

    // 0x18163c27e: mov rcx, rsi
    rcx = v4931;

    // 0x18163c281: shr rcx, 0x3c
    rcx = t159;

    // 0x18163c285: mov rax, rsi
    rax = v4931;

    // 0x18163c288: shr rax, 0x20
    rax = t160;

    // 0x18163c28c: shr rax, cl
    rax = t161;

    // 0x18163c28f: mov rcx, rdi
    rcx = v4902;

    // 0x18163c292: sub rcx, r9
    rcx = t162;

    // 0x18163c295: add r14, rcx
    r14 = t163;

    // 0x18163c298: mov r15, r14
    r15 = v4970;

    // 0x18163c29b: xor rax, rsi
    rax = t164;

    // 0x18163c29e: imul rax, rdx
    rax = t165;

    // 0x18163c2ac: mov rsi, r8
    rsi = v4920;

    // 0x18163c2af: mov r14, r8
    r14 = v4920;

    // 0x18163c2b2: xor rsi, rdx
    rsi = t166;

    // 0x18163c2b5: imul rsi, rdx
    rsi = t167;

    // 0x18163c2b9: mov rcx, rsi
    rcx = v5004;

    // 0x18163c2bc: shr rcx, 0x3c
    rcx = t168;

    // 0x18163c2c0: mov rdi, rsi
    rdi = v5004;

    // 0x18163c2c3: shr rdi, 0x20
    rdi = t169;

    // 0x18163c2c7: shr rdi, cl
    rdi = t170;

    // 0x18163c2ca: xor rdi, rsi
    rdi = t171;

    // 0x18163c2cd: imul rdi, rdx
    rdi = t172;

    // 0x18163c2d1: xor rdi, rax
    rdi = t173;

    // 0x18163c2de: mov r9, r14
    r9 = v4995;

    // 0x18163c2e1: xor r9, r8
    r9 = t174;

    // 0x18163c2e4: imul r9, r8
    r9 = t175;

    // 0x18163c2e8: mov rcx, r9
    rcx = v5062;

    // 0x18163c2eb: shr rcx, 0x3c
    rcx = t176;

    // 0x18163c2ef: mov rsi, r9
    rsi = v5062;

    // 0x18163c2f2: shr rsi, 0x20
    rsi = t177;

    // 0x18163c2f6: shr rsi, cl
    rsi = t178;

    // 0x18163c303: add rdx, rdi
    rdx = t179;

    // 0x18163c306: xor rsi, r9
    rsi = t180;

    // 0x18163c309: imul rsi, r8
    rsi = t181;

    // 0x18163c30d: xor rsi, rax
    rsi = t182;

    // 0x18163c31a: mov r8, r14
    r8 = v4995;

    // 0x18163c31d: xor r8, rdi
    r8 = t183;

    // 0x18163c320: imul r8, rdi
    r8 = t184;

    // 0x18163c324: mov rcx, r8
    rcx = v5130;

    // 0x18163c327: shr rcx, 0x3c
    rcx = t185;

    // 0x18163c32b: mov r9, r8
    r9 = v5130;

    // 0x18163c32e: shr r9, 0x20
    r9 = t186;

    // 0x18163c332: shr r9, cl
    r9 = t187;

    // 0x18163c33f: xor rcx, rsi
    rcx = t188;

    // 0x18163c342: xor r9, r8
    r9 = t189;

    // 0x18163c345: imul r9, rdi
    r9 = t190;

    // 0x18163c349: xor r9, rax
    r9 = t191;

    // 0x18163c356: xor rdi, r9
    rdi = t192;

    // 0x18163c36e: or rdi, rcx
    rdi = t193;

    // 0x18163c371: sete sil
    rsi = t194;

    // 0x18163c37f: mov r8, r14
    r8 = v4995;

    // 0x18163c382: xor r8, rdi
    r8 = t195;

    // 0x18163c385: imul r8, rdi
    r8 = t196;

    // 0x18163c389: mov rcx, r8
    rcx = v5252;

    // 0x18163c38c: shr rcx, 0x3c
    rcx = t197;

    // 0x18163c390: mov r9, r8
    r9 = v5252;

    // 0x18163c393: shr r9, 0x20
    r9 = t198;

    // 0x18163c397: shr r9, cl
    r9 = t199;

    // 0x18163c39a: xor r9, r8
    r9 = t200;

    // 0x18163c39d: imul r9, rdi
    r9 = t201;

    // 0x18163c3a1: xor r9, rax
    r9 = t202;

    // 0x18163c3b3: sete al
    rax = t203;

    // 0x18163c3c0: mov r9, qword ptr [rbp - 0x48]
    r9 = v3278;

    // 0x18163c3c4: xor r9, r8
    r9 = t204;

    // 0x18163c3c7: imul r9, r8
    r9 = t205;

    // 0x18163c3cb: mov rcx, r9
    rcx = v5329;

    // 0x18163c3ce: shr rcx, 0x3c
    rcx = t206;

    // 0x18163c3d2: mov rdi, r9
    rdi = v5329;

    // 0x18163c3d5: shr rdi, 0x20
    rdi = t207;

    // 0x18163c3d9: shr rdi, cl
    rdi = t208;

    // 0x18163c3dc: and eax, esi
    rax = t209;

    // 0x18163c3de: imul rax, rdx
    rax = t210;

    // 0x18163c3ec: sub r15, rax
    r15 = t211;

    // 0x18163c3f4: add r15, rcx
    r15 = t212;

    // 0x18163c3f7: xor rdi, r9
    rdi = t213;

    // 0x18163c3fa: imul rdi, r8
    rdi = t214;

    // 0x18163c3fe: xor rdi, qword ptr [rbp - 0x20]
    rdi = t215;

    // 0x18163c407: add r15, rax
    r15 = v5366;

    // 0x18163c40a: mov rax, rdi
    rax = v5401;

    // 0x18163c411: sub rax, r15
    rax = t216;

    // 0x18163c41e: xor rbx, rdx
    rbx = t217;

    // 0x18163c421: imul rbx, rdx
    rbx = t218;

    // 0x18163c425: mov rcx, rbx
    rcx = v5450;

    // 0x18163c428: shr rcx, 0x3c
    rcx = t219;

    // 0x18163c42c: mov r13, rbx
    r13 = v5450;

    // 0x18163c42f: shr r13, 0x20
    r13 = t220;

    // 0x18163c433: shr r13, cl
    r13 = t221;

    // 0x18163c440: add rcx, rax
    rcx = t222;

    // 0x18163c443: xor r13, rbx
    r13 = t223;

    // 0x18163c446: imul r13, rdx
    r13 = t224;

    // 0x18163c44a: xor r13, qword ptr [rbp - 0x40]
    r13 = t225;

    // 0x18163c452: mov eax, dword ptr [rbp - 0x14]
    rax = t226;

    // 0x18163c455: and al, r10b
    rax = t227;

    // 0x18163c465: mov rdx, rcx
    rdx = v5481;

    // 0x18163c476: mov r9, qword ptr [rbp - 0x10]
    r9 = v4665;

    // 0x18163c481: mov rax, qword ptr [rbp - 0x68]
    rax = v2792;

    // 0x18163c497: sub r13, r15
    r13 = t228;

    // 0x18163c49a: sub r13, rdx
    r13 = v5621;

    // 0x18163c4a7: add r8, rdi
    r8 = t229;

    // 0x18163c4aa: add r8, r13
    r8 = t230;

    // 0x18163c4b1: sub r13, r11
    r13 = v5629;

    // 0x18163c4d4: mov rdx, rsi
    rdx = v5671;

    // 0x18163c4d7: xor rdx, rbx
    rdx = v5675;

    // 0x18163c4de: mov rcx, rdx
    rcx = v5686;

    // 0x18163c4e5: mov rdi, rdx
    rdi = v5686;

    // 0x18163c4f9: add r14, r13
    r14 = t231;

    // 0x18163c50d: mov rbx, rsi
    rbx = v5671;

    // 0x18163c510: xor rbx, rdx
    rbx = v5736;

    // 0x18163c517: mov rcx, rbx
    rcx = v5747;

    // 0x18163c51e: mov r13, rbx
    r13 = v5747;

    // 0x18163c53c: mov rax, rsi
    rax = v5671;

    // 0x18163c53f: xor rax, rdx
    rax = v5794;

    // 0x18163c546: mov rcx, rax
    rcx = v5805;

    // 0x18163c54d: mov rbx, rax
    rbx = v5805;

    // 0x18163c57b: mov rdx, r9
    rdx = v5567;

    // 0x18163c57e: mov r9, r10
    r9 = v4762;

    // 0x18163c58f: mov rax, qword ptr [rbp - 0x78]
    rax = v3717;

    // 0x18163c5ab: mov rdx, rsi
    rdx = v5671;

    // 0x18163c5ae: xor rdx, rax
    rdx = v5920;

    // 0x18163c5b5: mov rcx, rdx
    rcx = v5931;

    // 0x18163c5bc: mov r12, rdx
    r12 = v5931;

    // 0x18163c5c3: shr r12, cl
    r12 = v5946;

    // 0x18163c5d0: mov r13, qword ptr [rbp - 8]
    r13 = v4776;

    // 0x18163c5d4: mov r10, qword ptr [rbp - 0x30]
    r10 = v4836;

    // 0x18163c607: xor rsi, rax
    rsi = v6021;

    // 0x18163c60e: mov rcx, rsi
    rcx = v6030;

    // 0x18163c615: mov rdx, rsi
    rdx = v6030;

    // 0x18163c626: mov r9, qword ptr [rbp - 0x120]
    r9 = v5195;

    // 0x18163c62d: mov r9, qword ptr [r9 + rcx]
    r9 = v5903;

    // 0x18163c635: mov r9, qword ptr [rbp - 0x28]
    r9 = v5210;

    // 0x18163c639: mov rcx, qword ptr [r9 + rcx]
    rcx = v5903;

    // 0x18163c64b: sub rdx, r15
    rdx = t232;

    // 0x18163c64e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5550;

    // 0x18163c655: sub rdx, rcx
    rdx = v6109;

    // 0x18163c658: sub rdx, r11
    rdx = v6119;

    // 0x18163c65b: sub rdx, r14
    rdx = v6127;

    // 0x18163c668: add rax, rdx
    rax = t233;

    // 0x18163c671: add r15, qword ptr [rbp - 0xd0]
    r15 = t234;

    // 0x18163c678: add r15, rcx
    r15 = v6162;

    // 0x18163c67b: sub r8, r11
    r8 = v5647;

    // 0x18163c67e: add r15, r11
    r15 = v6170;

    // 0x18163c681: sub r8, r14
    r8 = v6178;

    // 0x18163c684: add r15, r14
    r15 = v6186;

    // 0x18163c68b: sub r8, rax
    r8 = v6194;

    // 0x18163c68e: add r15, rax
    r15 = v6202;

    // 0x18163c69b: add r15, rax
    r15 = t235;

    // 0x18163c69e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5569;

    // 0x18163c6a6: add r15, r8
    r15 = v6232;

    // 0x18163c6b3: mov r9, qword ptr [rbp - 0x68]
    r9 = v2792;

    // 0x18163c6c7: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2811;

    // 0x18163c6ce: mov r14, r13
    r14 = v6155;

    // 0x18163c6d1: or rcx, r13
    rcx = v6275;

    // 0x18163c6d4: mov r10, qword ptr [rbp - 0x150]
    r10 = v3980;

    // 0x18163c6db: or r10, rcx
    r10 = t236;

    // 0x18163c6de: or r10, qword ptr [rbp - 0x148]
    r10 = t237;

    // 0x18163c6e5: or r10, qword ptr [rbp - 0x130]
    r10 = t238;

    // 0x18163c6ec: xor rdx, qword ptr [rbp - 0xa8]
    rdx = t239;

    // 0x18163c6f3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3717;

    // 0x18163c6f7: sub rsi, rdx
    rsi = t240;

    // 0x18163c6fa: or r10, rbx
    r10 = v6302;

    // 0x18163c6fd: imul r10, rsi
    r10 = t241;

    // 0x18163c701: mov rax, qword ptr [rbp - 0x138]
    rax = v4226;

    // 0x18163c708: mov r8, qword ptr [rbp - 0x90]
    r8 = v4213;

    // 0x18163c70f: sub rax, r8
    rax = t242;

    // 0x18163c712: mov r13, qword ptr [rbp - 0x128]
    r13 = v5530;

    // 0x18163c719: mov rsi, r13
    rsi = v6349;

    // 0x18163c71c: or rsi, qword ptr [rbp - 0x80]
    rsi = v2964;

    // 0x18163c720: or rsi, rbx
    rsi = v6240;

    // 0x18163c723: mov rdi, rsi
    rdi = v6360;

    // 0x18163c72a: add r10, rdx
    r10 = t243;

    // 0x18163c72d: sub rdx, r8
    rdx = t244;

    // 0x18163c730: add r8, rdi
    r8 = v6339;

    // 0x18163c733: sub rdx, rdi
    rdx = v6381;

    // 0x18163c736: sub rax, rdi
    rax = v6341;

    // 0x18163c739: mov r11, qword ptr [rbp - 0x10]
    r11 = v5874;

    // 0x18163c741: add r8, rdx
    r8 = v6389;

    // 0x18163c744: sub rax, rdx
    rax = v6405;

    // 0x18163c747: mov rdx, rbx
    rdx = v6240;

    // 0x18163c74a: or rdx, r14
    rdx = v6277;

    // 0x18163c74d: mov rbx, r14
    rbx = v6277;

    // 0x18163c758: add rax, r8
    rax = v6419;

    // 0x18163c75b: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3067;

    // 0x18163c76b: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4252;

    // 0x18163c772: mov rax, qword ptr [rbp - 0x140]
    rax = v4239;

    // 0x18163c779: sub rax, r14
    rax = t245;

    // 0x18163c78d: sub rdi, r14
    rdi = t246;

    // 0x18163c790: sub rdi, rsi
    rdi = v6518;

    // 0x18163c79d: add r8, rdi
    r8 = t247;

    // 0x18163c7a0: sub rax, rsi
    rax = v6497;

    // 0x18163c7a3: add rsi, r14
    rsi = v6493;

    // 0x18163c7a6: mov r14, r11
    r14 = v6413;

    // 0x18163c7ad: add rsi, r8
    rsi = v6552;

    // 0x18163c7b0: sub rax, r8
    rax = v6544;

    // 0x18163c7b7: add rax, rsi
    rax = v6566;

    // 0x18163c7ca: mov r10, r9
    r10 = v6256;

    // 0x18163c7d2: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2811;

    // 0x18163c7dc: mov rax, qword ptr [rbp - 0x98]
    rax = v3625;

    // 0x18163c7e3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6078;

    // 0x18163c7e7: sub rax, rdx
    rax = t248;

    // 0x18163c7f1: mov r9, r11
    r9 = v6413;

    // 0x18163c7f4: or r9, rbx
    r9 = v6444;

    // 0x18163c7f7: or rsi, r13
    rsi = v6645;

    // 0x18163c7fa: mov rdi, rsi
    rdi = v6661;

    // 0x18163c7fd: mov r11, qword ptr [rbp - 0x20]
    r11 = v5569;

    // 0x18163c801: or rdi, r11
    rdi = v6668;

    // 0x18163c804: or rdi, r9
    rdi = v6672;

    // 0x18163c807: imul rdi, rax
    rdi = v6635;

    // 0x18163c80b: add rdi, rdx
    rdi = t249;

    // 0x18163c830: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4265;

    // 0x18163c837: xor r8, rdx
    r8 = t250;

    // 0x18163c844: imul rdi, r8
    rdi = t251;

    // 0x18163c848: mov rbx, r8
    rbx = v6730;

    // 0x18163c855: imul r8, rbx
    r8 = t252;

    // 0x18163c859: add r8, qword ptr [rbp - 0xb8]
    r8 = t253;

    // 0x18163c860: or rcx, qword ptr [rbp - 0x50]
    rcx = t254;

    // 0x18163c864: or rcx, qword ptr [rbp - 0xd8]
    rcx = t255;

    // 0x18163c86b: or rcx, r14
    rcx = v6766;

    // 0x18163c86e: or rcx, r11
    rcx = v6773;

    // 0x18163c871: imul rcx, r8
    rcx = t256;

    // 0x18163c875: add rcx, rdi
    rcx = t257;

    // 0x18163c88a: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3017;

    // 0x18163c895: mov rcx, qword ptr [rbp - 8]
    rcx = v6063;

    // 0x18163c899: sub rdi, rcx
    rdi = t258;

    // 0x18163c89c: imul rsi, rdi
    rsi = v6820;

    // 0x18163c8a0: sub rax, rcx
    rax = t259;

    // 0x18163c8a3: lea r8, [rsi + rcx]
    r8 = t260;

    // 0x18163c8a7: sub rax, rsi
    rax = t261;

    // 0x18163c8aa: sub rdi, rsi
    rdi = t262;

    // 0x18163c8ad: mov rsi, rax
    rsi = v6842;

    // 0x18163c8b4: add r8, rsi
    r8 = v6840;

    // 0x18163c8b7: sub rdi, rsi
    rdi = v6850;

    // 0x18163c8ba: sub rax, rsi
    rax = v6842;

    // 0x18163c8c1: add r8, rdi
    r8 = v6864;

    // 0x18163c8c4: sub rax, rdi
    rax = v6880;

    // 0x18163c8cb: add rax, r8
    rax = v6892;

    // 0x18163c8e3: mov r8, qword ptr [rbp - 0x70]
    r8 = v2851;

    // 0x18163c8e7: sub rsi, r8
    rsi = t263;

    // 0x18163c8f4: add rax, rsi
    rax = t264;

    // 0x18163c905: imul rsi, r8
    rsi = t265;

    // 0x18163c909: sub rsi, rax
    rsi = v6966;

    // 0x18163c90c: mov rdi, r11
    rdi = v6670;

    // 0x18163c913: add rax, rdi
    rax = v6980;

    // 0x18163c916: sub rsi, rdi
    rsi = v6970;

    // 0x18163c919: mov rdi, r8
    rdi = v6940;

    // 0x18163c91c: add rdi, rax
    rdi = v7000;

    // 0x18163c926: add rdi, rax
    rdi = v7002;

    // 0x18163c929: sub rsi, rax
    rsi = v6992;

    // 0x18163c930: add rsi, rdi
    rsi = v7022;

    // 0x18163c94a: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4278;

    // 0x18163c951: sub rax, rdi
    rax = v7063;

    // 0x18163c954: mov r8, qword ptr [rbp - 0x80]
    r8 = v2964;

    // 0x18163c95c: sub rdx, rdi
    rdx = v6720;

    // 0x18163c971: sub rdx, rax
    rdx = v7083;

    // 0x18163c974: sub rdi, rax
    rdi = v7095;

    // 0x18163c97b: add rsi, rdx
    rsi = v7115;

    // 0x18163c97e: sub rdi, rdx
    rdi = v7107;

    // 0x18163c981: or r9, r11
    r9 = v6670;

    // 0x18163c988: add r9, rsi
    r9 = v7119;

    // 0x18163c98b: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4304;

    // 0x18163c9a3: mov rdi, qword ptr [rbp - 0x160]
    rdi = v4291;

    // 0x18163c9c5: mov r9, qword ptr [rbp - 0x60]
    r9 = v2849;

    // 0x18163c9cf: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4355;

    // 0x18163c9e2: mov r10, qword ptr [rbp - 0x28]
    r10 = v6277;

    // 0x18163c9e6: or rax, r10
    rax = v7234;

    // 0x18163c9e9: mov rdx, rsi
    rdx = v7225;

    // 0x18163c9ec: or rdx, rax
    rdx = v7236;

    // 0x18163c9ef: mov rax, r9
    rax = v7205;

    // 0x18163c9f8: or rax, rdx
    rax = v7245;

    // 0x18163ca01: or rsi, rax
    rsi = v7268;

    // 0x18163ca08: mov rax, rsi
    rax = v7282;

    // 0x18163ca0e: add rdx, rdi
    rdx = v7289;

    // 0x18163ca11: add rax, qword ptr [rbp - 0xf0]
    rax = v2924;

    // 0x18163ca39: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4200;

    // 0x18163ca47: add rax, rsi
    rax = v7348;

    // 0x18163ca68: add rdx, rcx
    rdx = v7382;

    // 0x18163ca8b: add rcx, rax
    rcx = v7419;

    // 0x18163ca96: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5401;

    // 0x18163ca9a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5500;

    // 0x18163ca9e: sub rdx, rcx
    rdx = t266;

    // 0x18163caab: add rax, rdx
    rax = t267;

    // 0x18163caae: add rax, qword ptr [rbp - 0x38]
    rax = t268;

    // 0x18163cab2: add rcx, rsi
    rcx = t269;

    // 0x18163cab5: mov rdx, rcx
    rdx = v7470;

    // 0x18163cac2: add rcx, rdx
    rcx = t270;

    // 0x18163cac9: add rcx, rax
    rcx = v7482;

    // 0x18163caec: add rax, r8
    rax = v7519;

    // 0x18163caf3: sub r8, rax
    r8 = v7515;

    // 0x18163cb00: lea rdx, [r8 + rcx]
    rdx = v7541;

    // 0x18163cb08: sub r8, rdx
    r8 = v7533;

    // 0x18163cb15: add rsi, r8
    rsi = v7557;

    // 0x18163cb1c: sub r8, rsi
    r8 = v7549;

    // 0x18163cb29: add rdi, r8
    rdi = v7579;

    // 0x18163cb30: sub r8, rdi
    r8 = v7571;

    // 0x18163cb33: add r8, rcx
    r8 = v7541;

    // 0x18163cb3a: add rax, qword ptr [rbp - 0x178]
    rax = v2998;

    // 0x18163cb41: add rax, rdx
    rax = v7613;

    // 0x18163cb44: add rax, rsi
    rax = v7621;

    // 0x18163cb47: add rax, rdi
    rax = v7629;

    // 0x18163cb4a: add rax, r8
    rax = v7637;

    // 0x18163cb4d: add rax, r15
    rax = t271;

    // 0x18163cb5a: add rcx, rax
    rcx = t272;

    // 0x18163cb64: pop rbp
    rbp = v2057;

    // 0x180401aab: mov rsp, r12
    rsp = v6469;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6461;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6586;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6373;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6690;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6791;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6912;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7042;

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
    rax = v7146;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d77f: mov rsi, rcx
    rsi = v7711;

    // 0x18006d796: mov r8, rdx
    r8 = v7713;

    // 0x18006d799: imul r8, rax
    r8 = t273;

    // 0x18006d79d: mov r15, r8
    r15 = v7875;

    // 0x18006d7a0: shr r15, 0x20
    r15 = t274;

    // 0x18006d7a4: mov rcx, r8
    rcx = v7875;

    // 0x18006d7a7: shr rcx, 0x3c
    rcx = t275;

    // 0x18006d7ab: shr r15, cl
    r15 = t276;

    // 0x18006d7ae: xor r15, r8
    r15 = t277;

    // 0x18006d7b1: imul r15, rax
    r15 = t278;

    // 0x18006d7b5: xor r15, rdx
    r15 = t279;

    // 0x18006d7d3: imul rax, r15
    rax = t280;

    // 0x18006d7e1: xor rdi, rdx
    rdi = t281;

    // 0x18006d7e4: xor rdi, rax
    rdi = t282;

    // 0x18006d7f1: imul rax, r15
    rax = t283;

    // 0x18006d7ff: xor rbx, rax
    rbx = t284;

    // 0x18006d83f: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18006d846: shr r9, 9
    r9 = 0x0;

    // 0x18006d84a: imul r15, r14
    r15 = t285;

    // 0x18006d855: sub rax, r15
    rax = t286;

    // 0x18006d858: mov rcx, rdi
    rcx = v7954;

    // 0x18006d85b: mov rdx, rbx
    rdx = v7969;

    // 0x18006d862: pop rbx
    rbx = v7731;

    // 0x18006d863: pop rdi
    rdi = v7697;

    // 0x18006d864: pop rsi
    rsi = v7739;

    // 0x18006d865: pop r12
    r12 = v7733;

    // 0x18006d867: pop r13
    r13 = v7743;

    // 0x18006d869: pop r14
    r14 = v7723;

    // 0x18006d86b: pop r15
    r15 = v7719;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t287;
    *(uint8_t*)0x7fff001fee4e = t288;
    *(uint8_t*)0x7fff001fee4d = t289;
    *(uint8_t*)0x7fff001fee4c = t290;
    *(uint8_t*)0x7fff001fee4b = t291;
    *(uint8_t*)0x7fff001fee4a = t292;
    *(uint8_t*)0x7fff001fee49 = t293;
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
    *(uint8_t*)0x7fff001fee7f = t294;
    *(uint8_t*)0x7fff001fee7e = t295;
    *(uint8_t*)0x7fff001fee7d = t296;
    *(uint8_t*)0x7fff001fee7c = t297;
    *(uint8_t*)0x7fff001fee7b = t298;
    *(uint8_t*)0x7fff001fee7a = t299;
    *(uint8_t*)0x7fff001fee79 = t300;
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
    *(uint8_t*)0x7fff001fee27 = t301;
    *(uint8_t*)0x7fff001fee26 = t302;
    *(uint8_t*)0x7fff001fee25 = t303;
    *(uint8_t*)0x7fff001fee24 = t304;
    *(uint8_t*)0x7fff001fee23 = t305;
    *(uint8_t*)0x7fff001fee22 = t306;
    *(uint8_t*)0x7fff001fee21 = t307;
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
    *(uint8_t*)0x7fff001feebf = t308;
    *(uint8_t*)0x7fff001feebe = t309;
    *(uint8_t*)0x7fff001feebd = t310;
    *(uint8_t*)0x7fff001feebc = t311;
    *(uint8_t*)0x7fff001feebb = t312;
    *(uint8_t*)0x7fff001feeba = t313;
    *(uint8_t*)0x7fff001feeb9 = t314;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t315;
    *(uint8_t*)0x7fff001feec6 = t316;
    *(uint8_t*)0x7fff001feec5 = t317;
    *(uint8_t*)0x7fff001feec4 = t318;
    *(uint8_t*)0x7fff001feec3 = t319;
    *(uint8_t*)0x7fff001feec2 = t320;
    *(uint8_t*)0x7fff001feec1 = t321;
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
    *(uint8_t*)0x7fff001feee7 = t322;
    *(uint8_t*)0x7fff001feee6 = t323;
    *(uint8_t*)0x7fff001feee5 = t324;
    *(uint8_t*)0x7fff001feee4 = t325;
    *(uint8_t*)0x7fff001feee3 = t326;
    *(uint8_t*)0x7fff001feee2 = t327;
    *(uint8_t*)0x7fff001feee1 = t328;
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
    *(uint8_t*)0x7fff001feeff = t329;
    *(uint8_t*)0x7fff001feefe = t330;
    *(uint8_t*)0x7fff001feefd = t331;
    *(uint8_t*)0x7fff001feefc = t332;
    *(uint8_t*)0x7fff001feefb = t333;
    *(uint8_t*)0x7fff001feefa = t334;
    *(uint8_t*)0x7fff001feef9 = t335;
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
    *(uint8_t*)0x7fff001fef0f = t336;
    *(uint8_t*)0x7fff001fef0e = t337;
    *(uint8_t*)0x7fff001fef0d = t338;
    *(uint8_t*)0x7fff001fef0c = t339;
    *(uint8_t*)0x7fff001fef0b = t340;
    *(uint8_t*)0x7fff001fef0a = t341;
    *(uint8_t*)0x7fff001fef09 = t342;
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
    *(uint8_t*)0x7fff001fef37 = t343;
    *(uint8_t*)0x7fff001fef36 = t344;
    *(uint8_t*)0x7fff001fef35 = t345;
    *(uint8_t*)0x7fff001fef34 = t346;
    *(uint8_t*)0x7fff001fef33 = t347;
    *(uint8_t*)0x7fff001fef32 = t348;
    *(uint8_t*)0x7fff001fef31 = t349;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t350;
    *(uint8_t*)0x7fff001fef66 = t351;
    *(uint8_t*)0x7fff001fef65 = t352;
    *(uint8_t*)0x7fff001fef64 = t353;
    *(uint8_t*)0x7fff001fef63 = t354;
    *(uint8_t*)0x7fff001fef62 = t355;
    *(uint8_t*)0x7fff001fef61 = t356;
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
    *(uint8_t*)0x7fff001fef7f = t357;
    *(uint8_t*)0x7fff001fef7e = t358;
    *(uint8_t*)0x7fff001fef7d = t359;
    *(uint8_t*)0x7fff001fef7c = t360;
    *(uint8_t*)0x7fff001fef7b = t361;
    *(uint8_t*)0x7fff001fef7a = t362;
    *(uint8_t*)0x7fff001fef79 = t363;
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
    *(uint8_t*)0x7fff001fefbf = t364;
    *(uint8_t*)0x7fff001fefbe = t365;
    *(uint8_t*)0x7fff001fefbd = t366;
    *(uint8_t*)0x7fff001fefbc = t367;
    *(uint8_t*)0x7fff001fefbb = t368;
    *(uint8_t*)0x7fff001fefba = t369;
    *(uint8_t*)0x7fff001fefb9 = t370;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ddbc5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f00d53: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f00d64: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18163bbed: push rbp
    *(uint8_t*)0x7fff001fee37 = t364;
    *(uint8_t*)0x7fff001fee36 = t365;
    *(uint8_t*)0x7fff001fee35 = t366;
    *(uint8_t*)0x7fff001fee34 = t367;
    *(uint8_t*)0x7fff001fee33 = t368;
    *(uint8_t*)0x7fff001fee32 = t369;
    *(uint8_t*)0x7fff001fee31 = t370;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18163bc0c: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd8fb9e5e74471813;

    // 0x18163bc12: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2811;

    // 0x18163bc23: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd8fb9e5e74471814;

    // 0x18163bc29: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x52;
    *(uint8_t*)0x7fff001fedce = 0x17;
    *(uint8_t*)0x7fff001fedcd = 0x54;
    *(uint8_t*)0x7fff001fedcc = 0xfc;
    *(uint8_t*)0x7fff001fedcb = 0x2c;
    *(uint8_t*)0x7fff001fedca = 0x3d;
    *(uint8_t*)0x7fff001fedc9 = 0xbc;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x18163bc51: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2867;

    // 0x18163bc58: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2849;

    // 0x18163bc69: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x69;
    *(uint8_t*)0x7fff001fecc6 = 0x81;
    *(uint8_t*)0x7fff001fecc5 = 0xf7;
    *(uint8_t*)0x7fff001fecc4 = 0x9e;
    *(uint8_t*)0x7fff001fecc3 = 0xa1;
    *(uint8_t*)0x7fff001fecc2 = 0xa3;
    *(uint8_t*)0x7fff001fecc1 = 0x9c;
    *(uint64_t*)0x7fff001fecc0 = v2897;

    // 0x18163bc7f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2924;

    // 0x18163bc8a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2943;

    // 0x18163bc96: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2964;

    // 0x18163bcb5: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x7f;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xb6;
    *(uint64_t*)0x7fff001fecb8 = v2998;

    // 0x18163bcde: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v3017;

    // 0x18163bce9: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x10;

    // 0x18163bd03: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3095;

    // 0x18163bd16: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t371;
    *(uint8_t*)0x7fff001fedc6 = t372;
    *(uint8_t*)0x7fff001fedc5 = t373;
    *(uint8_t*)0x7fff001fedc4 = t374;
    *(uint8_t*)0x7fff001fedc3 = t375;
    *(uint8_t*)0x7fff001fedc2 = t376;
    *(uint8_t*)0x7fff001fedc1 = t377;
    *(uint64_t*)0x7fff001fedc0 = v2851;

    // 0x18163bd21: cmp rdx, rax
    *(bytes<0>*)<sym> = t378;

    // 0x18163bd24: adc r8d, 0
    *(bytes<0>*)<sym> = t379;

    // 0x18163bd28: cmp rcx, 1
    *(bytes<0>*)<sym> = t380;

    // 0x18163bd2c: adc r8d, -1
    *(bytes<0>*)<sym> = t381;

    // 0x18163bd30: sub r8d, esi
    *(bytes<0>*)<sym> = t382;

    // 0x18163bda6: cmp rax, rcx
    *(bytes<0>*)<sym> = t383;

    // 0x18163bdad: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3358;

    // 0x18163bdb7: mov r8d, edx
    *(bytes<0>*)<sym> = t384;

    // 0x18163bdba: mov dword ptr [rbp - 0x14], edx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = t385;
    *(uint32_t*)0x7fff001fee1c = t384;

    // 0x18163bdcd: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t386;
    *(uint8_t*)0x7fff001fedee = t387;
    *(uint8_t*)0x7fff001feded = t388;
    *(uint8_t*)0x7fff001fedec = t389;
    *(uint8_t*)0x7fff001fedeb = t390;
    *(uint8_t*)0x7fff001fedea = t391;
    *(uint8_t*)0x7fff001fede9 = t392;
    *(uint64_t*)0x7fff001fede8 = v3278;

    // 0x18163bdf6: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t393;
    *(uint8_t*)0x7fff001fee16 = t394;
    *(uint8_t*)0x7fff001fee15 = t395;
    *(uint8_t*)0x7fff001fee14 = t396;
    *(uint8_t*)0x7fff001fee13 = t397;
    *(uint8_t*)0x7fff001fee12 = t398;
    *(uint8_t*)0x7fff001fee11 = t399;
    *(uint64_t*)0x7fff001fee10 = v3323;

    // 0x18163be09: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t400;
    *(uint8_t*)0x7fff001fede6 = t401;
    *(uint8_t*)0x7fff001fede5 = t402;
    *(uint8_t*)0x7fff001fede4 = t403;
    *(uint8_t*)0x7fff001fede3 = t404;
    *(uint8_t*)0x7fff001fede2 = t405;
    *(uint8_t*)0x7fff001fede1 = t406;
    *(uint64_t*)0x7fff001fede0 = v3476;

    // 0x18163be4c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t407;
    *(uint8_t*)0x7fff001fedfe = t408;
    *(uint8_t*)0x7fff001fedfd = t409;
    *(uint8_t*)0x7fff001fedfc = t410;
    *(uint8_t*)0x7fff001fedfb = t411;
    *(uint8_t*)0x7fff001fedfa = t412;
    *(uint8_t*)0x7fff001fedf9 = t413;
    *(uint64_t*)0x7fff001fedf8 = v3556;

    // 0x18163be58: and ecx, eax
    *(bytes<0>*)<sym> = t414;

    // 0x18163be5a: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = t415;
    *(uint8_t*)0x7fff001fee1a = t416;
    *(uint8_t*)0x7fff001fee19 = t417;
    *(uint8_t*)0x7fff001fee18 = t418;
    *(uint32_t*)0x7fff001fee18 = v3578;

    // 0x18163be5f: and eax, r8d
    *(bytes<0>*)<sym> = t419;

    // 0x18163be62: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t420;
    *(uint8_t*)0x7fff001fed76 = t421;
    *(uint8_t*)0x7fff001fed75 = t422;
    *(uint8_t*)0x7fff001fed74 = t423;
    *(uint8_t*)0x7fff001fed73 = t424;
    *(uint8_t*)0x7fff001fed72 = t425;
    *(uint8_t*)0x7fff001fed71 = t426;
    *(uint64_t*)0x7fff001fed70 = v3596;

    // 0x18163be69: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v3067;

    // 0x18163be87: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t427;
    *(uint8_t*)0x7fff001fed9e = t428;
    *(uint8_t*)0x7fff001fed9d = t429;
    *(uint8_t*)0x7fff001fed9c = t430;
    *(uint8_t*)0x7fff001fed9b = t431;
    *(uint8_t*)0x7fff001fed9a = t432;
    *(uint8_t*)0x7fff001fed99 = t433;
    *(uint64_t*)0x7fff001fed98 = v3625;

    // 0x18163be92: cmp rax, r13
    *(bytes<0>*)<sym> = t434;

    // 0x18163be95: mov edx, r10d
    *(bytes<0>*)<sym> = t435;

    // 0x18163be98: adc edx, 0
    *(bytes<0>*)<sym> = t436;

    // 0x18163beb6: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t437;
    *(uint8_t*)0x7fff001fedbe = t438;
    *(uint8_t*)0x7fff001fedbd = t439;
    *(uint8_t*)0x7fff001fedbc = t440;
    *(uint8_t*)0x7fff001fedbb = t441;
    *(uint8_t*)0x7fff001fedba = t442;
    *(uint8_t*)0x7fff001fedb9 = t443;
    *(uint64_t*)0x7fff001fedb8 = v3717;

    // 0x18163bec3: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t444;
    *(uint8_t*)0x7fff001fee2e = t445;
    *(uint8_t*)0x7fff001fee2d = t446;
    *(uint8_t*)0x7fff001fee2c = t447;
    *(uint8_t*)0x7fff001fee2b = t448;
    *(uint8_t*)0x7fff001fee2a = t449;
    *(uint8_t*)0x7fff001fee29 = t450;
    *(uint64_t*)0x7fff001fee28 = v3734;

    // 0x18163bedd: cmp rcx, r13
    *(bytes<0>*)<sym> = t451;

    // 0x18163bee0: mov ebx, r10d
    *(bytes<0>*)<sym> = t435;

    // 0x18163bee3: adc ebx, 0
    *(bytes<0>*)<sym> = t452;

    // 0x18163bee6: cmp rax, 1
    *(bytes<0>*)<sym> = t453;

    // 0x18163beea: adc ebx, -1
    *(bytes<0>*)<sym> = t454;

    // 0x18163beed: sub ebx, r11d
    *(bytes<0>*)<sym> = t455;

    // 0x18163bf67: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3980;

    // 0x18163bf9a: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t456;
    *(uint8_t*)0x7fff001fedf6 = t457;
    *(uint8_t*)0x7fff001fedf5 = t458;
    *(uint8_t*)0x7fff001fedf4 = t459;
    *(uint8_t*)0x7fff001fedf3 = t460;
    *(uint8_t*)0x7fff001fedf2 = t461;
    *(uint8_t*)0x7fff001fedf1 = t462;
    *(uint64_t*)0x7fff001fedf0 = v3962;

    // 0x18163bfb4: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4078;

    // 0x18163bfc4: mov r9d, edi
    *(bytes<0>*)<sym> = t463;

    // 0x18163bfc7: mov dword ptr [rbp - 0x84], edi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = t464;
    *(uint32_t*)0x7fff001fedac = t463;

    // 0x18163c008: cmp r8, rax
    *(bytes<0>*)<sym> = t465;

    // 0x18163c028: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xf0;
    *(uint8_t*)0x7fff001fed66 = 0xe4;
    *(uint8_t*)0x7fff001fed65 = 0x45;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x2d;
    *(uint8_t*)0x7fff001fed62 = 0x75;
    *(uint8_t*)0x7fff001fed61 = 0x88;
    *(uint64_t*)0x7fff001fed60 = v4200;

    // 0x18163c033: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t466;
    *(uint8_t*)0x7fff001feda6 = t467;
    *(uint8_t*)0x7fff001feda5 = t468;
    *(uint8_t*)0x7fff001feda4 = t469;
    *(uint8_t*)0x7fff001feda3 = t470;
    *(uint8_t*)0x7fff001feda2 = t471;
    *(uint8_t*)0x7fff001feda1 = t472;
    *(uint64_t*)0x7fff001feda0 = v4213;

    // 0x18163c03e: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t473;
    *(uint8_t*)0x7fff001fecfe = t474;
    *(uint8_t*)0x7fff001fecfd = t475;
    *(uint8_t*)0x7fff001fecfc = t476;
    *(uint8_t*)0x7fff001fecfb = t477;
    *(uint8_t*)0x7fff001fecfa = t478;
    *(uint8_t*)0x7fff001fecf9 = t479;
    *(uint64_t*)0x7fff001fecf8 = v4226;

    // 0x18163c04c: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t480;
    *(uint8_t*)0x7fff001fecf6 = t481;
    *(uint8_t*)0x7fff001fecf5 = t482;
    *(uint8_t*)0x7fff001fecf4 = t483;
    *(uint8_t*)0x7fff001fecf3 = t484;
    *(uint8_t*)0x7fff001fecf2 = t485;
    *(uint8_t*)0x7fff001fecf1 = t486;
    *(uint64_t*)0x7fff001fecf0 = v4239;

    // 0x18163c05a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t487;
    *(uint8_t*)0x7fff001fed7e = t488;
    *(uint8_t*)0x7fff001fed7d = t489;
    *(uint8_t*)0x7fff001fed7c = t490;
    *(uint8_t*)0x7fff001fed7b = t491;
    *(uint8_t*)0x7fff001fed7a = t492;
    *(uint8_t*)0x7fff001fed79 = t493;
    *(uint64_t*)0x7fff001fed78 = v4252;

    // 0x18163c068: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t494;
    *(uint8_t*)0x7fff001fed8e = t495;
    *(uint8_t*)0x7fff001fed8d = t496;
    *(uint8_t*)0x7fff001fed8c = t497;
    *(uint8_t*)0x7fff001fed8b = t498;
    *(uint8_t*)0x7fff001fed8a = t499;
    *(uint8_t*)0x7fff001fed89 = t500;
    *(uint64_t*)0x7fff001fed88 = v4265;

    // 0x18163c076: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4278;

    // 0x18163c084: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4291;

    // 0x18163c092: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4304;

    // 0x18163c0a1: movups xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x18163c0a9: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4340;

    // 0x18163c0b8: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4355;

    // 0x18163c0c2: and ecx, eax
    *(bytes<0>*)<sym> = t501;

    // 0x18163c116: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4448;

    // 0x18163c129: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4497;

    // 0x18163c16e: cmp rax, r13
    *(bytes<0>*)<sym> = t502;

    // 0x18163c171: adc r10d, 0
    *(bytes<0>*)<sym> = t503;

    // 0x18163c187: cmp rax, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t504;

    // 0x18163c18b: adc r11d, 0
    *(bytes<0>*)<sym> = t505;

    // 0x18163c1de: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t506;
    *(uint8_t*)0x7fff001fee26 = t507;
    *(uint8_t*)0x7fff001fee25 = t508;
    *(uint8_t*)0x7fff001fee24 = t509;
    *(uint8_t*)0x7fff001fee23 = t510;
    *(uint8_t*)0x7fff001fee22 = t511;
    *(uint8_t*)0x7fff001fee21 = t512;
    *(uint64_t*)0x7fff001fee20 = v4665;

    // 0x18163c1f3: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t513;
    *(uint8_t*)0x7fff001fee2e = t514;
    *(uint8_t*)0x7fff001fee2d = t515;
    *(uint8_t*)0x7fff001fee2c = t516;
    *(uint8_t*)0x7fff001fee2b = t517;
    *(uint8_t*)0x7fff001fee2a = t518;
    *(uint8_t*)0x7fff001fee29 = t519;
    *(uint64_t*)0x7fff001fee28 = v4776;

    // 0x18163c228: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4836;

    // 0x18163c35d: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5195;

    // 0x18163c368: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v5210;

    // 0x18163c3b0: cmp r9, rcx
    *(bytes<0>*)<sym> = t520;

    // 0x18163c3dc: and eax, esi
    *(bytes<0>*)<sym> = t521;

    // 0x18163c40d: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t522;
    *(uint8_t*)0x7fff001fedee = t523;
    *(uint8_t*)0x7fff001feded = t524;
    *(uint8_t*)0x7fff001fedec = t525;
    *(uint8_t*)0x7fff001fedeb = t526;
    *(uint8_t*)0x7fff001fedea = t527;
    *(uint8_t*)0x7fff001fede9 = t528;
    *(uint64_t*)0x7fff001fede8 = v5401;

    // 0x18163c44e: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t529;
    *(uint8_t*)0x7fff001fedf6 = t530;
    *(uint8_t*)0x7fff001fedf5 = t531;
    *(uint8_t*)0x7fff001fedf4 = t532;
    *(uint8_t*)0x7fff001fedf3 = t533;
    *(uint8_t*)0x7fff001fedf2 = t534;
    *(uint8_t*)0x7fff001fedf1 = t535;
    *(uint64_t*)0x7fff001fedf0 = v5500;

    // 0x18163c452: mov eax, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t384;

    // 0x18163c45e: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5530;

    // 0x18163c46c: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5550;

    // 0x18163c47d: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5569;

    // 0x18163c493: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t536;
    *(uint8_t*)0x7fff001fedfe = t537;
    *(uint8_t*)0x7fff001fedfd = t538;
    *(uint8_t*)0x7fff001fedfc = t539;
    *(uint8_t*)0x7fff001fedfb = t540;
    *(uint8_t*)0x7fff001fedfa = t541;
    *(uint8_t*)0x7fff001fedf9 = t542;
    *(uint64_t*)0x7fff001fedf8 = v5606;

    // 0x18163c584: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5874;

    // 0x18163c59a: mov qword ptr [r12 + rcx], rax
    *(uint8_t*)0x7fff001fed27 = t543;
    *(uint8_t*)0x7fff001fed26 = t544;
    *(uint8_t*)0x7fff001fed25 = t545;
    *(uint8_t*)0x7fff001fed24 = t546;
    *(uint8_t*)0x7fff001fed23 = t547;
    *(uint8_t*)0x7fff001fed22 = t548;
    *(uint8_t*)0x7fff001fed21 = t549;
    *(uint64_t*)0x7fff001fed20 = v5903;

    // 0x18163c5d8: mov qword ptr [rcx + r13], r10
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v5964;

    // 0x18163c5f6: cmp r12, rax
    *(bytes<0>*)<sym> = 0xb92cd078ccc5c880;

    // 0x18163c631: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t550;
    *(uint8_t*)0x7fff001fee2e = t551;
    *(uint8_t*)0x7fff001fee2d = t552;
    *(uint8_t*)0x7fff001fee2c = t553;
    *(uint8_t*)0x7fff001fee2b = t554;
    *(uint8_t*)0x7fff001fee2a = t555;
    *(uint8_t*)0x7fff001fee29 = t556;
    *(uint64_t*)0x7fff001fee28 = v6063;

    // 0x18163c63d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t557;
    *(uint8_t*)0x7fff001fee06 = t558;
    *(uint8_t*)0x7fff001fee05 = t559;
    *(uint8_t*)0x7fff001fee04 = t560;
    *(uint8_t*)0x7fff001fee03 = t561;
    *(uint8_t*)0x7fff001fee02 = t562;
    *(uint8_t*)0x7fff001fee01 = t563;
    *(uint64_t*)0x7fff001fee00 = v6078;

    // 0x18163c750: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6277;

    // 0x18163c762: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t564;
    *(uint8_t*)0x7fff001fee46 = t565;
    *(uint8_t*)0x7fff001fee45 = t566;
    *(uint8_t*)0x7fff001fee44 = t567;
    *(uint8_t*)0x7fff001fee43 = t568;
    *(uint8_t*)0x7fff001fee42 = t569;
    *(uint8_t*)0x7fff001fee41 = t570;
    *(uint64_t*)0x7fff001fee40 = v6246;

    // 0x18163c766: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t571;
    *(uint8_t*)0x7fff001feebe = t572;
    *(uint8_t*)0x7fff001feebd = t573;
    *(uint8_t*)0x7fff001feebc = t574;
    *(uint8_t*)0x7fff001feebb = t575;
    *(uint8_t*)0x7fff001feeba = t576;
    *(uint8_t*)0x7fff001feeb9 = t577;
    *(uint64_t*)0x7fff001feeb8 = v6461;

    // 0x18163c7ba: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t578;
    *(uint8_t*)0x7fff001feec6 = t579;
    *(uint8_t*)0x7fff001feec5 = t580;
    *(uint8_t*)0x7fff001feec4 = t581;
    *(uint8_t*)0x7fff001feec3 = t582;
    *(uint8_t*)0x7fff001feec2 = t583;
    *(uint8_t*)0x7fff001feec1 = t584;
    *(uint64_t*)0x7fff001feec0 = v6586;

    // 0x18163c7c2: mov qword ptr [r12 + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t585;
    *(uint8_t*)0x7fff001feee6 = t586;
    *(uint8_t*)0x7fff001feee5 = t587;
    *(uint8_t*)0x7fff001feee4 = t588;
    *(uint8_t*)0x7fff001feee3 = t589;
    *(uint8_t*)0x7fff001feee2 = t590;
    *(uint8_t*)0x7fff001feee1 = t591;
    *(uint64_t*)0x7fff001feee0 = v6373;

    // 0x18163c80e: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t592;
    *(uint8_t*)0x7fff001fef0e = t593;
    *(uint8_t*)0x7fff001fef0d = t594;
    *(uint8_t*)0x7fff001fef0c = t595;
    *(uint8_t*)0x7fff001fef0b = t596;
    *(uint8_t*)0x7fff001fef0a = t597;
    *(uint8_t*)0x7fff001fef09 = t598;
    *(uint64_t*)0x7fff001fef08 = v6690;

    // 0x18163c878: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t599;
    *(uint8_t*)0x7fff001fef36 = t600;
    *(uint8_t*)0x7fff001fef35 = t601;
    *(uint8_t*)0x7fff001fef34 = t602;
    *(uint8_t*)0x7fff001fef33 = t603;
    *(uint8_t*)0x7fff001fef32 = t604;
    *(uint8_t*)0x7fff001fef31 = t605;
    *(uint64_t*)0x7fff001fef30 = v6791;

    // 0x18163c8ce: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t606;
    *(uint8_t*)0x7fff001fef3e = t607;
    *(uint8_t*)0x7fff001fef3d = t608;
    *(uint8_t*)0x7fff001fef3c = t609;
    *(uint8_t*)0x7fff001fef3b = t610;
    *(uint8_t*)0x7fff001fef3a = t611;
    *(uint8_t*)0x7fff001fef39 = t612;
    *(uint64_t*)0x7fff001fef38 = v6912;

    // 0x18163c933: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t613;
    *(uint8_t*)0x7fff001fef66 = t614;
    *(uint8_t*)0x7fff001fef65 = t615;
    *(uint8_t*)0x7fff001fef64 = t616;
    *(uint8_t*)0x7fff001fef63 = t617;
    *(uint8_t*)0x7fff001fef62 = t618;
    *(uint8_t*)0x7fff001fef61 = t619;
    *(uint64_t*)0x7fff001fef60 = v7042;

    // 0x18163c9bd: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7146;

    // 0x18163ca1f: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v7316;

    // 0x18163ca27: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v7308;

    // 0x18163ca6b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7394;

    // 0x18163ca8e: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7421;

    // 0x18163cacc: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t620;
    *(uint8_t*)0x7fff001fefee = t621;
    *(uint8_t*)0x7fff001fefed = t622;
    *(uint8_t*)0x7fff001fefec = t623;
    *(uint8_t*)0x7fff001fefeb = t624;
    *(uint8_t*)0x7fff001fefea = t625;
    *(uint8_t*)0x7fff001fefe9 = t626;
    *(uint64_t*)0x7fff001fefe8 = v7494;

    // 0x180401aae: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x1a;
    *(uint64_t*)0x7fff001fee38 = 0x180401ab3;

    // 0x180401abb: call 0x18006d770
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x1a;
    *(uint64_t*)0x7fff001feff8 = 0x180401ac0;

    // 0x18006d770: push r15
    *(uint8_t*)0x7fff001feff7 = t627;
    *(uint8_t*)0x7fff001feff6 = t628;
    *(uint8_t*)0x7fff001feff5 = t629;
    *(uint8_t*)0x7fff001feff4 = t630;
    *(uint8_t*)0x7fff001feff3 = t631;
    *(uint8_t*)0x7fff001feff2 = t632;
    *(uint8_t*)0x7fff001feff1 = t633;
    *(uint64_t*)0x7fff001feff0 = v7719;

    // 0x18006d772: push r14
    *(uint8_t*)0x7fff001fefef = t634;
    *(uint8_t*)0x7fff001fefee = t635;
    *(uint8_t*)0x7fff001fefed = t636;
    *(uint8_t*)0x7fff001fefec = t637;
    *(uint8_t*)0x7fff001fefeb = t638;
    *(uint8_t*)0x7fff001fefea = t639;
    *(uint8_t*)0x7fff001fefe9 = t640;
    *(uint64_t*)0x7fff001fefe8 = v7723;

    // 0x18006d774: push r13
    *(uint8_t*)0x7fff001fefe7 = t641;
    *(uint8_t*)0x7fff001fefe6 = t642;
    *(uint8_t*)0x7fff001fefe5 = t643;
    *(uint8_t*)0x7fff001fefe4 = t644;
    *(uint8_t*)0x7fff001fefe3 = t645;
    *(uint8_t*)0x7fff001fefe2 = t646;
    *(uint8_t*)0x7fff001fefe1 = t647;
    *(uint64_t*)0x7fff001fefe0 = v7743;

    // 0x18006d776: push r12
    *(uint8_t*)0x7fff001fefdf = t648;
    *(uint8_t*)0x7fff001fefde = t649;
    *(uint8_t*)0x7fff001fefdd = t650;
    *(uint8_t*)0x7fff001fefdc = t651;
    *(uint8_t*)0x7fff001fefdb = t652;
    *(uint8_t*)0x7fff001fefda = t653;
    *(uint8_t*)0x7fff001fefd9 = t654;
    *(uint64_t*)0x7fff001fefd8 = v7733;

    // 0x18006d778: push rsi
    *(uint8_t*)0x7fff001fefd7 = t655;
    *(uint8_t*)0x7fff001fefd6 = t656;
    *(uint8_t*)0x7fff001fefd5 = t657;
    *(uint8_t*)0x7fff001fefd4 = t658;
    *(uint8_t*)0x7fff001fefd3 = t659;
    *(uint8_t*)0x7fff001fefd2 = t660;
    *(uint8_t*)0x7fff001fefd1 = t661;
    *(uint64_t*)0x7fff001fefd0 = v7739;

    // 0x18006d779: push rdi
    *(uint8_t*)0x7fff001fefcf = t662;
    *(uint8_t*)0x7fff001fefce = t663;
    *(uint8_t*)0x7fff001fefcd = t664;
    *(uint8_t*)0x7fff001fefcc = t665;
    *(uint8_t*)0x7fff001fefcb = t666;
    *(uint8_t*)0x7fff001fefca = t667;
    *(uint8_t*)0x7fff001fefc9 = t668;
    *(uint64_t*)0x7fff001fefc8 = v7697;

    // 0x18006d77a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t669;
    *(uint8_t*)0x7fff001fefc6 = t670;
    *(uint8_t*)0x7fff001fefc5 = t671;
    *(uint8_t*)0x7fff001fefc4 = t672;
    *(uint8_t*)0x7fff001fefc3 = t673;
    *(uint8_t*)0x7fff001fefc2 = t674;
    *(uint8_t*)0x7fff001fefc1 = t675;
    *(uint64_t*)0x7fff001fefc0 = v7731;

    // 0x18006d7bf: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18006d802: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x34f86c756b08b708: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t676;
    *(uint8_t*)0x34f86c756b08b708 = t676;

    // 0x34f86c756b08b70a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t677;
    *(uint8_t*)0x34f86c756b08b708 = t677;

    // 0x34f86c756b08b70c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t678;
    *(uint8_t*)0x34f86c756b08b708 = t678;

    // 0x34f86c756b08b70e: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t679;
    *(uint8_t*)0x34f86c756b08b708 = t679;

    // 0x34f86c756b08b710: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t680;
    *(uint8_t*)0x34f86c756b08b708 = t680;

    // 0x34f86c756b08b712: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t681;
    *(uint8_t*)0x34f86c756b08b708 = t681;

    // 0x34f86c756b08b714: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t682;
    *(uint8_t*)0x34f86c756b08b708 = t682;

    // 0x34f86c756b08b716: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t683;
    *(uint8_t*)0x34f86c756b08b708 = t683;

    // 0x34f86c756b08b718: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t684;
    *(uint8_t*)0x34f86c756b08b708 = t684;

    // 0x34f86c756b08b71a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t685;
    *(uint8_t*)0x34f86c756b08b708 = t685;

    // 0x34f86c756b08b71c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t686;
    *(uint8_t*)0x34f86c756b08b708 = t686;

    // 0x34f86c756b08b71e: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t687;
    *(uint8_t*)0x34f86c756b08b708 = t687;

    // 0x34f86c756b08b720: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t688;
    *(uint8_t*)0x34f86c756b08b708 = t688;

    // 0x34f86c756b08b722: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t689;
    *(uint8_t*)0x34f86c756b08b708 = t689;

    // 0x34f86c756b08b724: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t690;
    *(uint8_t*)0x34f86c756b08b708 = t690;

    // 0x34f86c756b08b726: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t691;
    *(uint8_t*)0x34f86c756b08b708 = t691;

    // 0x34f86c756b08b728: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t692;
    *(uint8_t*)0x34f86c756b08b708 = t692;

    // 0x34f86c756b08b72a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t693;
    *(uint8_t*)0x34f86c756b08b708 = t693;

    // 0x34f86c756b08b72c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t694;
    *(uint8_t*)0x34f86c756b08b708 = t694;

    // 0x34f86c756b08b72e: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t695;
    *(uint8_t*)0x34f86c756b08b708 = t695;

    // 0x34f86c756b08b730: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t696;
    *(uint8_t*)0x34f86c756b08b708 = t696;

    // 0x34f86c756b08b732: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t697;
    *(uint8_t*)0x34f86c756b08b708 = t697;

    // 0x34f86c756b08b734: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t698;
    *(uint8_t*)0x34f86c756b08b708 = t698;

    // 0x34f86c756b08b736: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t699;
    *(uint8_t*)0x34f86c756b08b708 = t699;

    // 0x34f86c756b08b738: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t700;
    *(uint8_t*)0x34f86c756b08b708 = t700;

    // 0x34f86c756b08b73a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t701;
    *(uint8_t*)0x34f86c756b08b708 = t701;

    // 0x34f86c756b08b73c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t702;
    *(uint8_t*)0x34f86c756b08b708 = t702;

    // 0x34f86c756b08b73e: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t703;
    *(uint8_t*)0x34f86c756b08b708 = t703;

    // 0x34f86c756b08b740: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t704;
    *(uint8_t*)0x34f86c756b08b708 = t704;

    // 0x34f86c756b08b742: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t705;
    *(uint8_t*)0x34f86c756b08b708 = t705;

    // 0x34f86c756b08b744: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t706;
    *(uint8_t*)0x34f86c756b08b708 = t706;

    // 0x34f86c756b08b746: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t707;
    *(uint8_t*)0x34f86c756b08b708 = t707;

    // 0x34f86c756b08b748: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t708;
    *(uint8_t*)0x34f86c756b08b708 = t708;

    // 0x34f86c756b08b74a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t709;
    *(uint8_t*)0x34f86c756b08b708 = t709;

    // 0x34f86c756b08b74c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t710;
    *(uint8_t*)0x34f86c756b08b708 = t710;

    // 0x34f86c756b08b74e: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t711;
    *(uint8_t*)0x34f86c756b08b708 = t711;

    // 0x34f86c756b08b750: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t712;
    *(uint8_t*)0x34f86c756b08b708 = t712;

    // 0x34f86c756b08b752: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t713;
    *(uint8_t*)0x34f86c756b08b708 = t713;

    // 0x34f86c756b08b754: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t714;
    *(uint8_t*)0x34f86c756b08b708 = t714;

    // 0x34f86c756b08b756: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t715;
    *(uint8_t*)0x34f86c756b08b708 = t715;

    // 0x34f86c756b08b758: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t716;
    *(uint8_t*)0x34f86c756b08b708 = t716;

    // 0x34f86c756b08b75a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t717;
    *(uint8_t*)0x34f86c756b08b708 = t717;

    // 0x34f86c756b08b75c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t718;
    *(uint8_t*)0x34f86c756b08b708 = t718;
```
