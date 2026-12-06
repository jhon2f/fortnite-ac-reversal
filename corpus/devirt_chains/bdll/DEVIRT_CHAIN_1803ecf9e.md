# Devirtualized pseudocode — chain bdll_1803ecf9e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ecf9e` |
| seed | `0x5c5d6e27772b1eda` |
| insns_emulated | `4000` |
| expected_insns | `885` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd795f54806dc5114` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2065 |
| raw mem_writes | 5820 |
| stmts after lifting | 7885 |
| constant-only writes before fold | 6123 |
| constant-only writes after fold  | 6123 |
| byte-stores coalesced | 236 |
| stmts killed by DCE | 5373 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0xd795f54806dc4408
   rcx = 0xe8
   rdx = 0x88
   r12 = 0x88
   r13 = 0x23847e0d32a8f994
   rsp = 0x7fff001feff8
   rip = 0xd795f54806dc5116
```

## CSE common sub-expressions

```
    t1 = (v2813 + v2807)
    t2 = (v2874 - v2864)
    t3 = (v2886 + v2878)
    t4 = (v2928 - v2864)
    t5 = (v2943 + v2921)
    t6 = (v2967 + v2959)
    t7 = zext<?>(v3479)
    t8 = zext<?>(v3484)
    t9 = (v3492 >> 0x17)
   t10 = concat(0x0, ((v3532 == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3540)
   t12 = (v3549 << 0x17)
   t13 = (v3485 | v3551)
   t14 = (v3565 >> 0x2e)
   t15 = concat(0x0, ((v3586 == 1) ? 0x1 : 0x0))
   t16 = zext<?>(v3590)
   t17 = zext<?>(v3598)
   t18 = (v3599 << 0x2e)
   t19 = (v3558 & v3614)
   t20 = (v3616 | v3607)
   t21 = concat(extract<63:8>(v3541), 0x0)
   t22 = (v3642 - v3630)
   t23 = (v3791 - v3630)
   t24 = (v3799 - v3767)
   t25 = (v3815 + v3807)
   t26 = (v3831 ^ v3827)
   t27 = (v3833 * v3827)
   t28 = (v3844 >> 0x3c)
   t29 = (v3853 >> 0x20)
   t30 = (v3855 >> (zext<64>(extract<7:0>(v3846)) & 0x3f))
   t31 = (v3862 ^ v3840)
   t32 = (v3878 ^ v3876)
   t33 = (v3880 * v3876)
   t34 = (v3891 >> 0x3c)
   t35 = (v3900 >> 0x20)
   t36 = (v3902 >> (zext<64>(extract<7:0>(v3893)) & 0x3f))
   t37 = (v3869 * v3827)
   t38 = (v3909 ^ v3887)
   t39 = (v3920 * v3876)
   t40 = (v3935 ^ v3933)
   t41 = (v3937 * v3933)
   t42 = (v3948 >> 0x3c)
   t43 = (v3957 >> 0x20)
   t44 = (v3959 >> (zext<64>(extract<7:0>(v3950)) & 0x3f))
   t45 = (v3966 ^ v3944)
   t46 = (v3973 * v3933)
   t47 = (v3980 ^ v3916)
   t48 = (v3991 ^ v3984)
   t49 = (v4002 ^ v4000)
   t50 = (v4004 * v4000)
   t51 = (v4015 >> 0x3c)
   t52 = (v4024 >> 0x20)
   t53 = (v4026 >> (zext<64>(extract<7:0>(v4017)) & 0x3f))
   t54 = (v4033 ^ v4011)
   t55 = (v4040 * v4000)
   t56 = (v4047 ^ v3916)
   t57 = (v4058 ^ v4051)
   t58 = (v3931 ^ v3916)
   t59 = (v4100 + v4082)
   t60 = (v4060 | v3993)
   t61 = concat(0x0, ((v4122 == 1) ? 0x1 : 0x0))
   t62 = (v4128 ^ v4126)
   t63 = (v4130 * v4126)
   t64 = (v4141 >> 0x3c)
   t65 = (v4150 >> 0x20)
   t66 = (v4152 >> (zext<64>(extract<7:0>(v4143)) & 0x3f))
   t67 = (v4159 ^ v4137)
   t68 = (v4166 * v4126)
   t69 = (v4173 ^ v3916)
   t70 = concat(0x0, ((v4199 == 1) ? 0x1 : 0x0))
   t71 = (v4207 ^ v4203)
   t72 = (v4209 * v4203)
   t73 = (v4220 >> 0x3c)
   t74 = (v4229 >> 0x20)
   t75 = (v4231 >> (zext<64>(extract<7:0>(v4222)) & 0x3f))
   t76 = zext<?>(v4245)
   t77 = (v4238 ^ v4216)
   t78 = (v4264 * v4203)
   t79 = (v4277 ^ v4275)
   t80 = (v4279 * v4275)
   t81 = (v4290 >> 0x3c)
   t82 = (v4299 >> 0x20)
   t83 = (v4301 >> (zext<64>(extract<7:0>(v4292)) & 0x3f))
   t84 = (v4308 ^ v4286)
   t85 = (v4315 * v4275)
   t86 = (v4322 ^ v4271)
   t87 = (v4205 ^ v4333)
   t88 = (v4337 * v4333)
   t89 = (v4348 >> 0x3c)
   t90 = (v4357 >> 0x20)
   t91 = (v4359 >> (zext<64>(extract<7:0>(v4350)) & 0x3f))
   t92 = (v4373 ^ v4326)
   t93 = (v4366 ^ v4344)
   t94 = (v4395 * v4333)
   t95 = (v4402 ^ v4271)
   t96 = (v4415 ^ v4413)
   t97 = (v4417 * v4413)
   t98 = (v4428 >> 0x3c)
   t99 = (v4437 >> 0x20)
  t100 = (v4439 >> (zext<64>(extract<7:0>(v4430)) & 0x3f))
  t101 = (v4453 ^ v4406)
  t102 = (v4446 ^ v4424)
  t103 = (v4475 * v4413)
  t104 = (v4482 ^ v4271)
  t105 = (v4493 ^ v4486)
  t106 = (v4102 * v4246)
  t107 = (v4554 - v4515)
  t108 = (v4568 | v4382)
  t109 = (v4570 | v4502)
  t110 = concat(0x0, ((v4589 == 1) ? 0x1 : 0x0))
  t111 = (v4595 ^ v4593)
  t112 = (v4597 * v4593)
  t113 = (v4608 >> 0x3c)
  t114 = (v4617 >> 0x20)
  t115 = (v4619 >> (zext<64>(extract<7:0>(v4610)) & 0x3f))
  t116 = (v4626 ^ v4604)
  t117 = (v4653 * v4593)
  t118 = (v4660 ^ v4271)
  t119 = (v4690 - v4682)
  t120 = (v4700 + v4692)
  t121 = (v4933 - v4714)
  t122 = (v5144 - v4714)
  t123 = (v5204 + v5154)
  t124 = (v5386 - v5378)
  t125 = (v5594 - v4714)
  t126 = (v5628 + v5620)
  t127 = (v5378 + v2792)
  t128 = zext<?>(v5679)
  t129 = zext<?>(v5684)
  t130 = zext<?>(v5692)
  t131 = zext<?>(v5701)
  t132 = zext<?>(v5706)
  t133 = (v5715 >> 0x16)
  t134 = (v5724 >> 0x16)
  t135 = zext<?>(v5733)
  t136 = zext<?>(v5741)
  t137 = zext<?>(v5746)
  t138 = zext<?>(v5754)
  t139 = zext<?>(v5762)
  t140 = (v5770 >> 0x17)
  t141 = (v5779 >> 0x17)
  t142 = zext<?>(v5788)
  t143 = zext<?>(v5791)
  t144 = zext<?>(v5801)
  t145 = concat(0x0, (((~(v5819) & ~(v5823)) == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, (((~(v5836) & ~(v5840)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v5844)
  t148 = zext<?>(v5855)
  t149 = zext<?>(v5863)
  t150 = zext<?>(v5872)
  t151 = zext<?>(v5881)
  t152 = (v5873 << 0x17)
  t153 = (v5763 | v5889)
  t154 = (v5903 >> 0x2d)
  t155 = (v5912 >> 0x2d)
  t156 = zext<?>(v5921)
  t157 = (v5929 >> 0x2e)
  t158 = (v5938 >> 0x2e)
  t159 = concat(0x0, (((~(v5956) & ~(v5960)) == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v5964)
  t161 = concat(0x0, ((v5985 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v5989)
  t163 = zext<?>(v5997)
  t164 = (v6022 + v6020)
  t165 = concat(0x0, (((~(v6014) & ~(v6018)) == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v6032)
  t167 = zext<?>(v6041)
  t168 = concat(0x0, ((v6062 == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v6066)
  t170 = zext<?>(v6074)
  t171 = zext<?>(v6082)
  t172 = zext<?>(v6091)
  t173 = zext<?>(v6100)
  t174 = zext<?>(v6109)
  t175 = (v5896 & v6118)
  t176 = (v6110 << 0x2e)
  t177 = (v6120 | v6127)
  t178 = (v5682 - v6134)
  t179 = -(v6134)
  t180 = (v6235 - v6216)
  t181 = (v6216 + v6134)
  t182 = (v6284 - v6282)
  t183 = -(v6282)
  t184 = -(v6581)
  t185 = -(v6607)
  t186 = (v6631 | v4455)
  t187 = (v6633 | v4375)
  t188 = (0x18d5a + (v6647 + v6649))
  t189 = concat(0x7fff001fee, ((v6645 == 0) ? 0x1 : 0x0))
  t190 = concat(0x7fff001fee, (((v6645 == 0) ? 0x1 : 0x0) | 0x1))
  t191 = concat(0x0, (0x35 & (((v6645 == 0) ? 0x1 : 0x0) | 0x1)))
  t192 = zext<?>(v6801)
  t193 = (v6829 * v6822)
  t194 = (v6835 + v6831)
  t195 = -(v6860)
  t196 = (v6897 - v6895)
  t197 = (v6907 + v6899)
  t198 = (v6929 - v6921)
  t199 = (v6943 - v6921)
  t200 = (v6961 + v6953)
  t201 = -(v6921)
  t202 = (v6993 - v6991)
  t203 = (v7009 + v7001)
  t204 = (v6921 + v6991)
  t205 = (v7043 + v7035)
  t206 = (v7159 * v7161)
  t207 = (v7167 * v7161)
  t208 = (v7173 + v7169)
  t209 = (v6647 + v7187)
  t210 = (v7215 + v7207)
  t211 = (v7163 + v7120)
  t212 = (v7261 + v7253)
  t213 = (v7263 + v6651)
  t214 = (v8469 + v8479)
  t215 = (v8497 - v8460)
  t216 = (v8524 + v8516)
  t217 = (v8575 - v8309)
  t218 = (v8350 + v8577)
  t219 = (v8692 - v8690)
  t220 = (v8694 + v8683)
  t221 = (v8710 + v8702)
  t222 = (v9081 - v9083)
  t223 = (v9219 + v9225)
  t224 = (v9233 + v9085)
  t225 = (v9255 - v9083)
  t226 = (v9225 + v9257)
  t227 = (v9074 + v9083)
  t228 = (v9715 + v9723)
  t229 = (v9715 + v9257)
  t230 = (v9731 - v9727)
  t231 = (v9706 + v9300)
  t232 = (v9747 + v9727)
  t233 = (v10021 - v8479)
  t234 = (v10087 + v10023)
  t235 = (v10408 - v10161)
  t236 = (v10418 + v10410)
  t237 = (v10572 - v10563)
  t238 = (v10582 + v10574)
  t239 = (v10563 + v10596)
  t240 = (v10638 - v10631)
  t241 = (v10650 + v10642)
  t242 = (v10631 + v10596)
  t243 = (v10945 + v10943)
  t244 = (v10640 + v10943)
  t245 = (v11271 + v11273)
  t246 = (v11275 + v8536)
  t247 = (v11273 + v11304)
  t248 = (v11308 & v11306)
  t249 = (v11263 - v11358)
  t250 = (v11358 + v11291)
  t251 = (v11406 >> 0x28)
  t252 = zext<?>(v11423)
  t253 = (v11424 << 0x28)
  t254 = (v11310 - v11439)
  t255 = (v11441 + v11432)
  t256 = (v11865 ^ v11861)
  t257 = (v11867 * v11861)
  t258 = (v11878 >> 0x3c)
  t259 = (v11887 >> 0x20)
  t260 = (v11889 >> (zext<64>(extract<7:0>(v11880)) & 0x3f))
  t261 = (v11896 ^ v11874)
  t262 = (v11921 * v11861)
  t263 = (v11934 ^ v11932)
  t264 = (v11936 * v11932)
  t265 = (v11947 >> 0x3c)
  t266 = (v11956 >> 0x20)
  t267 = (v11958 >> (zext<64>(extract<7:0>(v11949)) & 0x3f))
  t268 = (v11965 ^ v11943)
  t269 = (v11972 * v11932)
  t270 = (v11928 ^ v11979)
  t271 = (v11990 ^ v11983)
  t272 = (v12001 ^ v11999)
  t273 = (v12003 * v11999)
  t274 = (v12014 >> 0x3c)
  t275 = (v12023 >> 0x20)
  t276 = (v12025 >> (zext<64>(extract<7:0>(v12016)) & 0x3f))
  t277 = (v12032 ^ v12010)
  t278 = (v12039 * v11999)
  t279 = (v12046 ^ v11979)
  t280 = (v12057 ^ v12050)
  t281 = (v12068 ^ v12066)
  t282 = (v12070 * v12066)
  t283 = (v12081 >> 0x3c)
  t284 = (v12077 >> 0x20)
  t285 = (v12092 >> (zext<64>(extract<7:0>(v12085)) & 0x3f))
  t286 = (v12059 | v11992)
  t287 = (v12099 ^ v12083)
  t288 = (v12113 * v12066)
  t289 = (v12120 ^ v11979)
  t290 = (v12131 ^ v12124)
  t291 = (v12133 | v12106)
  t292 = concat(extract<63:8>(v11992), ((v12149 == 0) ? 0x1 : 0x0))
  t293 = concat(extract<63:8>(v11992), 0x0)
  t294 = (v13011 - v12762)
  t295 = (v13038 - v13032)
  t296 = (v13058 + v12762)
  t297 = (v13096 - v13089)
  t298 = (v13106 + v13098)
  t299 = (v13135 - v13128)
  t300 = (v13181 + v8296)
  t301 = (v13191 + v13193)
  t302 = (v13195 + v13128)
  t303 = (v13183 - v13128)
  t304 = (v13261 - v13193)
  t305 = (v13314 - v13307)
  t306 = (v13324 + v13316)
  t307 = (v14511 - v14504)
  t308 = (v14521 + v14513)
  t309 = extract<63:56>(v2059)
  t310 = extract<55:48>(v2059)
  t311 = extract<47:40>(v2059)
  t312 = extract<39:32>(v2059)
  t313 = extract<31:24>(v2059)
  t314 = extract<23:16>(v2059)
  t315 = extract<15:8>(v2059)
  t316 = extract<63:56>(v2050)
  t317 = extract<55:48>(v2050)
  t318 = extract<47:40>(v2050)
  t319 = extract<39:32>(v2050)
  t320 = extract<31:24>(v2050)
  t321 = extract<23:16>(v2050)
  t322 = extract<15:8>(v2050)
  t323 = extract<63:56>(v2056)
  t324 = extract<55:48>(v2056)
  t325 = extract<47:40>(v2056)
  t326 = extract<39:32>(v2056)
  t327 = extract<31:24>(v2056)
  t328 = extract<23:16>(v2056)
  t329 = extract<15:8>(v2056)
  t330 = extract<63:56>(v2048)
  t331 = extract<55:48>(v2048)
  t332 = extract<47:40>(v2048)
  t333 = extract<39:32>(v2048)
  t334 = extract<31:24>(v2048)
  t335 = extract<23:16>(v2048)
  t336 = extract<15:8>(v2048)
  t337 = extract<63:56>(v2049)
  t338 = extract<55:48>(v2049)
  t339 = extract<47:40>(v2049)
  t340 = extract<39:32>(v2049)
  t341 = extract<31:24>(v2049)
  t342 = extract<23:16>(v2049)
  t343 = extract<15:8>(v2049)
  t344 = extract<63:56>(v2055)
  t345 = extract<55:48>(v2055)
  t346 = extract<47:40>(v2055)
  t347 = extract<39:32>(v2055)
  t348 = extract<31:24>(v2055)
  t349 = extract<23:16>(v2055)
  t350 = extract<15:8>(v2055)
  t351 = extract<63:56>(v2054)
  t352 = extract<55:48>(v2054)
  t353 = extract<47:40>(v2054)
  t354 = extract<39:32>(v2054)
  t355 = extract<31:24>(v2054)
  t356 = extract<23:16>(v2054)
  t357 = extract<15:8>(v2054)
  t358 = extract<63:56>(v2051)
  t359 = extract<55:48>(v2051)
  t360 = extract<47:40>(v2051)
  t361 = extract<39:32>(v2051)
  t362 = extract<31:24>(v2051)
  t363 = extract<23:16>(v2051)
  t364 = extract<15:8>(v2051)
  t365 = extract<63:56>(v2247)
  t366 = extract<55:48>(v2247)
  t367 = extract<47:40>(v2247)
  t368 = extract<39:32>(v2247)
  t369 = extract<31:24>(v2247)
  t370 = extract<23:16>(v2247)
  t371 = extract<15:8>(v2247)
  t372 = extract<63:56>(v2058)
  t373 = extract<55:48>(v2058)
  t374 = extract<47:40>(v2058)
  t375 = extract<39:32>(v2058)
  t376 = extract<31:24>(v2058)
  t377 = extract<23:16>(v2058)
  t378 = extract<15:8>(v2058)
  t379 = extract<63:56>(v2053)
  t380 = extract<55:48>(v2053)
  t381 = extract<47:40>(v2053)
  t382 = extract<39:32>(v2053)
  t383 = extract<31:24>(v2053)
  t384 = extract<23:16>(v2053)
  t385 = extract<15:8>(v2053)
  t386 = extract<63:56>(v2057)
  t387 = extract<55:48>(v2057)
  t388 = extract<47:40>(v2057)
  t389 = extract<39:32>(v2057)
  t390 = extract<31:24>(v2057)
  t391 = extract<23:16>(v2057)
  t392 = extract<15:8>(v2057)
  t393 = extract<63:56>(v3037)
  t394 = extract<55:48>(v3037)
  t395 = extract<47:40>(v3037)
  t396 = extract<39:32>(v3037)
  t397 = extract<31:24>(v3037)
  t398 = extract<23:16>(v3037)
  t399 = extract<15:8>(v3037)
  t400 = extract<63:56>(v3062)
  t401 = extract<55:48>(v3062)
  t402 = extract<47:40>(v3062)
  t403 = extract<39:32>(v3062)
  t404 = extract<31:24>(v3062)
  t405 = extract<23:16>(v3062)
  t406 = extract<15:8>(v3062)
  t407 = extract<63:56>(v3088)
  t408 = extract<55:48>(v3088)
  t409 = extract<47:40>(v3088)
  t410 = extract<39:32>(v3088)
  t411 = extract<31:24>(v3088)
  t412 = extract<23:16>(v3088)
  t413 = extract<15:8>(v3088)
  t414 = extract<63:56>(v3101)
  t415 = extract<55:48>(v3101)
  t416 = extract<47:40>(v3101)
  t417 = extract<39:32>(v3101)
  t418 = extract<31:24>(v3101)
  t419 = extract<23:16>(v3101)
  t420 = extract<15:8>(v3101)
  t421 = extract<63:56>(v3114)
  t422 = extract<55:48>(v3114)
  t423 = extract<47:40>(v3114)
  t424 = extract<39:32>(v3114)
  t425 = extract<31:24>(v3114)
  t426 = extract<23:16>(v3114)
  t427 = extract<15:8>(v3114)
  t428 = extract<63:56>(v3140)
  t429 = extract<55:48>(v3140)
  t430 = extract<47:40>(v3140)
  t431 = extract<39:32>(v3140)
  t432 = extract<31:24>(v3140)
  t433 = extract<23:16>(v3140)
  t434 = extract<15:8>(v3140)
  t435 = extract<63:56>(v3153)
  t436 = extract<55:48>(v3153)
  t437 = extract<47:40>(v3153)
  t438 = extract<39:32>(v3153)
  t439 = extract<31:24>(v3153)
  t440 = extract<23:16>(v3153)
  t441 = extract<15:8>(v3153)
  t442 = extract<63:56>(v3419)
  t443 = extract<55:48>(v3419)
  t444 = extract<47:40>(v3419)
  t445 = extract<39:32>(v3419)
  t446 = extract<31:24>(v3419)
  t447 = extract<23:16>(v3419)
  t448 = extract<15:8>(v3419)
  t449 = extract<31:0>((v3477 + v2807))
  t450 = (v3479 & 0x7fffff)
  t451 = extract<63:56>(v2807)
  t452 = extract<55:48>(v2807)
  t453 = extract<47:40>(v2807)
  t454 = extract<39:32>(v2807)
  t455 = extract<31:24>(v2807)
  t456 = extract<23:16>(v2807)
  t457 = extract<15:8>(v2807)
  t458 = (v3484 - 0xd8)
  t459 = (extract<31:0>(v3505) + extract<31:0>(v3538))
  t460 = (v3540 & 0x7fffff)
  t461 = (extract<31:0>(v3588) & extract<31:0>(v3538))
  t462 = (v3590 + extract<31:0>(v3567))
  t463 = extract<63:56>(v3630)
  t464 = extract<55:48>(v3630)
  t465 = extract<47:40>(v3630)
  t466 = extract<39:32>(v3630)
  t467 = extract<31:24>(v3630)
  t468 = extract<23:16>(v3630)
  t469 = extract<15:8>(v3630)
  t470 = extract<63:56>(v3767)
  t471 = extract<55:48>(v3767)
  t472 = extract<47:40>(v3767)
  t473 = extract<39:32>(v3767)
  t474 = extract<31:24>(v3767)
  t475 = extract<23:16>(v3767)
  t476 = extract<15:8>(v3767)
  t477 = extract<63:56>(v4082)
  t478 = extract<55:48>(v4082)
  t479 = extract<47:40>(v4082)
  t480 = extract<39:32>(v4082)
  t481 = extract<31:24>(v4082)
  t482 = extract<23:16>(v4082)
  t483 = extract<15:8>(v4082)
  t484 = (v4177 - v4184)
  t485 = (extract<31:0>(v4201) & extract<31:0>(v4124))
  t486 = extract<63:56>(v4246)
  t487 = extract<55:48>(v4246)
  t488 = extract<47:40>(v4246)
  t489 = extract<39:32>(v4246)
  t490 = extract<31:24>(v4245)
  t491 = extract<23:16>(v4245)
  t492 = extract<15:8>(v4245)
  t493 = extract<63:56>(v4375)
  t494 = extract<55:48>(v4375)
  t495 = extract<47:40>(v4375)
  t496 = extract<39:32>(v4375)
  t497 = extract<31:24>(v4375)
  t498 = extract<23:16>(v4375)
  t499 = extract<15:8>(v4375)
  t500 = extract<63:56>(v4455)
  t501 = extract<55:48>(v4455)
  t502 = extract<47:40>(v4455)
  t503 = extract<39:32>(v4455)
  t504 = extract<31:24>(v4455)
  t505 = extract<23:16>(v4455)
  t506 = extract<15:8>(v4455)
  t507 = extract<63:56>(v4495)
  t508 = extract<55:48>(v4495)
  t509 = extract<47:40>(v4495)
  t510 = extract<39:32>(v4495)
  t511 = extract<31:24>(v4495)
  t512 = extract<23:16>(v4495)
  t513 = extract<15:8>(v4495)
  t514 = extract<63:56>(v4664)
  t515 = extract<55:48>(v4664)
  t516 = extract<47:40>(v4664)
  t517 = extract<39:32>(v4664)
  t518 = extract<31:24>(v4664)
  t519 = extract<23:16>(v4664)
  t520 = extract<15:8>(v4664)
  t521 = extract<63:56>(v5658)
  t522 = extract<55:48>(v5658)
  t523 = extract<47:40>(v5658)
  t524 = extract<39:32>(v5658)
  t525 = extract<31:24>(v5658)
  t526 = extract<23:16>(v5658)
  t527 = extract<15:8>(v5658)
  t528 = extract<31:0>(v5677)
  t529 = (v5679 & extract<31:0>(v5682))
  t530 = (v5684 + v5684)
  t531 = extract<31:0>((v5677 + v5682))
  t532 = (v5701 - v5692)
  t533 = (extract<31:0>(v5726) & extract<31:0>(v5717))
  t534 = (v5741 & 0x7fffff)
  t535 = (v5701 & 0x7fffff)
  t536 = (v5706 & 0x7fffff)
  t537 = extract<31:0>(v5781)
  t538 = (v5788 & 0x7fffff)
  t539 = (extract<31:0>(v5781) + extract<31:0>(v5772))
  t540 = (v5746 - v5754)
  t541 = (v5762 - v5754)
  t542 = (v5801 + extract<31:0>(v5825))
  t543 = (v5844 & 0x7fffff)
  t544 = (v5844 - v5733)
  t545 = (v5863 - extract<31:0>(v5842))
  t546 = (0x7fffff & v5872)
  t547 = (extract<31:0>(v5905) & extract<31:0>(v5914))
  t548 = (v5791 - v5855)
  t549 = (extract<31:0>(v5772) + extract<31:0>(v5825))
  t550 = (v5964 & 0x7fffff)
  t551 = (extract<31:0>(v5987) & extract<31:0>(v5825))
  t552 = (v5989 | extract<31:0>(v5962))
  t553 = (v5881 - v5855)
  t554 = (v5733 + extract<31:0>(v5842))
  t555 = -(v6032)
  t556 = (v6041 & 0x7fffff)
  t557 = (extract<31:0>(v6064) & extract<31:0>(v5842))
  t558 = (v6066 | extract<31:0>(v6030))
  t559 = (v6074 + v5921)
  t560 = (extract<31:0>(v5940) + extract<31:0>(v5931))
  t561 = (v6091 + v5997)
  t562 = (v6100 - v6082)
  t563 = extract<63:56>(v6263)
  t564 = extract<55:48>(v6263)
  t565 = extract<47:40>(v6263)
  t566 = extract<39:32>(v6263)
  t567 = extract<31:24>(v6263)
  t568 = extract<23:16>(v6263)
  t569 = extract<15:8>(v6263)
  t570 = extract<63:56>(v6651)
  t571 = extract<55:48>(v6651)
  t572 = extract<47:40>(v6651)
  t573 = extract<39:32>(v6651)
  t574 = extract<31:24>(v6651)
  t575 = extract<23:16>(v6651)
  t576 = extract<15:8>(v6651)
  t577 = extract<63:56>(v6677)
  t578 = extract<55:48>(v6677)
  t579 = extract<47:40>(v6677)
  t580 = extract<39:32>(v6677)
  t581 = extract<31:24>(v6677)
  t582 = extract<23:16>(v6677)
  t583 = extract<15:8>(v6677)
  t584 = extract<63:56>(v6527)
  t585 = extract<55:48>(v6527)
  t586 = extract<47:40>(v6527)
  t587 = extract<39:32>(v6527)
  t588 = extract<31:24>(v6527)
  t589 = extract<23:16>(v6527)
  t590 = extract<15:8>(v6527)
  t591 = extract<63:56>(v6549)
  t592 = extract<55:48>(v6549)
  t593 = extract<47:40>(v6549)
  t594 = extract<39:32>(v6549)
  t595 = extract<31:24>(v6549)
  t596 = extract<23:16>(v6549)
  t597 = extract<15:8>(v6549)
  t598 = extract<63:56>(v6605)
  t599 = extract<55:48>(v6605)
  t600 = extract<47:40>(v6605)
  t601 = extract<39:32>(v6605)
  t602 = extract<31:24>(v6605)
  t603 = extract<23:16>(v6605)
  t604 = extract<15:8>(v6605)
  t605 = extract<63:56>(v6623)
  t606 = extract<55:48>(v6623)
  t607 = extract<47:40>(v6623)
  t608 = extract<39:32>(v6623)
  t609 = extract<31:24>(v6623)
  t610 = extract<23:16>(v6623)
  t611 = extract<15:8>(v6623)
  t612 = (0x35 & (((v6645 == 0) ? 0x1 : 0x0) | 0x1))
  t613 = zext<?>(v6800)
  t614 = extract<63:56>(v6876)
  t615 = extract<55:48>(v6876)
  t616 = extract<47:40>(v6876)
  t617 = extract<39:32>(v6876)
  t618 = extract<31:24>(v6876)
  t619 = extract<23:16>(v6876)
  t620 = extract<15:8>(v6876)
  t621 = extract<63:56>(v7057)
  t622 = extract<55:48>(v7057)
  t623 = extract<47:40>(v7057)
  t624 = extract<39:32>(v7057)
  t625 = extract<31:24>(v7057)
  t626 = extract<23:16>(v7057)
  t627 = extract<15:8>(v7057)
  t628 = (v7313 - 0xf)
  t629 = extract<63:56>(v7307)
  t630 = extract<55:48>(v7307)
  t631 = extract<47:40>(v7307)
  t632 = extract<39:32>(v7307)
  t633 = extract<31:24>(v7307)
  t634 = extract<23:16>(v7307)
  t635 = extract<15:8>(v7307)
  t636 = extract<63:56>(v7313)
  t637 = extract<55:48>(v7313)
  t638 = extract<47:40>(v7313)
  t639 = extract<39:32>(v7313)
  t640 = extract<31:24>(v7313)
  t641 = extract<23:16>(v7313)
  t642 = extract<15:8>(v7313)
  t643 = extract<63:56>(v7341)
  t644 = extract<55:48>(v7341)
  t645 = extract<47:40>(v7341)
  t646 = extract<39:32>(v7341)
  t647 = extract<31:24>(v7341)
  t648 = extract<23:16>(v7341)
  t649 = extract<15:8>(v7341)
  t650 = extract<63:56>(v7411)
  t651 = extract<55:48>(v7411)
  t652 = extract<47:40>(v7411)
  t653 = extract<39:32>(v7411)
  t654 = extract<31:24>(v7411)
  t655 = extract<23:16>(v7411)
  t656 = extract<15:8>(v7411)
  t657 = extract<63:56>(v7329)
  t658 = extract<55:48>(v7329)
  t659 = extract<47:40>(v7329)
  t660 = extract<39:32>(v7329)
  t661 = extract<31:24>(v7329)
  t662 = extract<23:16>(v7329)
  t663 = extract<15:8>(v7329)
  t664 = extract<63:56>(v7619)
  t665 = extract<55:48>(v7619)
  t666 = extract<47:40>(v7619)
  t667 = extract<39:32>(v7619)
  t668 = extract<31:24>(v7619)
  t669 = extract<23:16>(v7619)
  t670 = extract<15:8>(v7619)
  t671 = extract<63:56>(v7349)
  t672 = extract<55:48>(v7349)
  t673 = extract<47:40>(v7349)
  t674 = extract<39:32>(v7349)
  t675 = extract<31:24>(v7349)
  t676 = extract<23:16>(v7349)
  t677 = extract<15:8>(v7349)
  t678 = extract<63:56>(v7353)
  t679 = extract<55:48>(v7353)
  t680 = extract<47:40>(v7353)
  t681 = extract<39:32>(v7353)
  t682 = extract<31:24>(v7353)
  t683 = extract<23:16>(v7353)
  t684 = extract<15:8>(v7353)
  t685 = extract<63:56>(v7363)
  t686 = extract<55:48>(v7363)
  t687 = extract<47:40>(v7363)
  t688 = extract<39:32>(v7363)
  t689 = extract<31:24>(v7363)
  t690 = extract<23:16>(v7363)
  t691 = extract<15:8>(v7363)
  t692 = extract<63:56>(v8177)
  t693 = extract<55:48>(v8177)
  t694 = extract<47:40>(v8177)
  t695 = extract<39:32>(v8177)
  t696 = extract<31:24>(v8177)
  t697 = extract<23:16>(v8177)
  t698 = extract<15:8>(v8177)
  t699 = extract<63:56>(v8190)
  t700 = extract<55:48>(v8190)
  t701 = extract<47:40>(v8190)
  t702 = extract<39:32>(v8190)
  t703 = extract<31:24>(v8190)
  t704 = extract<23:16>(v8190)
  t705 = extract<15:8>(v8190)
  t706 = extract<63:56>(v8229)
  t707 = extract<55:48>(v8229)
  t708 = extract<47:40>(v8229)
  t709 = extract<39:32>(v8229)
  t710 = extract<31:24>(v8229)
  t711 = extract<23:16>(v8229)
  t712 = extract<15:8>(v8229)
  t713 = extract<63:56>(v8296)
  t714 = extract<55:48>(v8296)
  t715 = extract<47:40>(v8296)
  t716 = extract<39:32>(v8296)
  t717 = extract<31:24>(v8296)
  t718 = extract<23:16>(v8296)
  t719 = extract<15:8>(v8296)
  t720 = extract<63:56>(v8311)
  t721 = extract<55:48>(v8311)
  t722 = extract<47:40>(v8311)
  t723 = extract<39:32>(v8311)
  t724 = extract<31:24>(v8311)
  t725 = extract<23:16>(v8311)
  t726 = extract<15:8>(v8311)
  t727 = extract<63:56>(v8326)
  t728 = extract<55:48>(v8326)
  t729 = extract<47:40>(v8326)
  t730 = extract<39:32>(v8326)
  t731 = extract<31:24>(v8326)
  t732 = extract<23:16>(v8326)
  t733 = extract<15:8>(v8326)
  t734 = extract<7:0>(v8296)
  t735 = extract<31:0>(v8296)
  t736 = extract<63:56>(v8497)
  t737 = extract<55:48>(v8497)
  t738 = extract<47:40>(v8497)
  t739 = extract<39:32>(v8497)
  t740 = extract<31:24>(v8497)
  t741 = extract<23:16>(v8497)
  t742 = extract<15:8>(v8497)
  t743 = extract<63:56>(v8309)
  t744 = extract<55:48>(v8309)
  t745 = extract<47:40>(v8309)
  t746 = extract<39:32>(v8309)
  t747 = extract<31:24>(v8309)
  t748 = extract<23:16>(v8309)
  t749 = extract<15:8>(v8309)
  t750 = extract<63:56>(v8577)
  t751 = extract<55:48>(v8577)
  t752 = extract<47:40>(v8577)
  t753 = extract<39:32>(v8577)
  t754 = extract<31:24>(v8577)
  t755 = extract<23:16>(v8577)
  t756 = extract<15:8>(v8577)
  t757 = extract<63:56>(v8607)
  t758 = extract<55:48>(v8607)
  t759 = extract<47:40>(v8607)
  t760 = extract<39:32>(v8607)
  t761 = extract<31:24>(v8607)
  t762 = extract<23:16>(v8607)
  t763 = extract<15:8>(v8607)
  t764 = extract<63:56>(v9085)
  t765 = extract<55:48>(v9085)
  t766 = extract<47:40>(v9085)
  t767 = extract<39:32>(v9085)
  t768 = extract<31:24>(v9085)
  t769 = extract<23:16>(v9085)
  t770 = extract<15:8>(v9085)
  t771 = extract<63:56>(v9257)
  t772 = extract<55:48>(v9257)
  t773 = extract<47:40>(v9257)
  t774 = extract<39:32>(v9257)
  t775 = extract<31:24>(v9257)
  t776 = extract<23:16>(v9257)
  t777 = extract<15:8>(v9257)
  t778 = extract<63:56>(v11283)
  t779 = extract<55:48>(v11283)
  t780 = extract<47:40>(v11283)
  t781 = extract<39:32>(v11283)
  t782 = extract<31:24>(v11283)
  t783 = extract<23:16>(v11283)
  t784 = extract<15:8>(v11283)
  t785 = extract<63:56>(v11387)
  t786 = extract<55:48>(v11387)
  t787 = extract<47:40>(v11387)
  t788 = extract<39:32>(v11387)
  t789 = extract<31:24>(v11387)
  t790 = extract<23:16>(v11387)
  t791 = extract<15:8>(v11387)
  t792 = (v11310 - v11304)
  t793 = (extract<31:0>(v11408) + zext<?>(v11417))
  t794 = extract<63:56>(v13066)
  t795 = extract<55:48>(v13066)
  t796 = extract<47:40>(v13066)
  t797 = extract<39:32>(v13066)
  t798 = extract<31:24>(v13066)
  t799 = extract<23:16>(v13066)
  t800 = extract<15:8>(v13066)
  t801 = extract<63:56>(v13219)
  t802 = extract<55:48>(v13219)
  t803 = extract<47:40>(v13219)
  t804 = extract<39:32>(v13219)
  t805 = extract<31:24>(v13219)
  t806 = extract<23:16>(v13219)
  t807 = extract<15:8>(v13219)
  t808 = extract<63:56>(v13242)
  t809 = extract<55:48>(v13242)
  t810 = extract<47:40>(v13242)
  t811 = extract<39:32>(v13242)
  t812 = extract<31:24>(v13242)
  t813 = extract<23:16>(v13242)
  t814 = extract<15:8>(v13242)
  t815 = extract<63:56>(v13286)
  t816 = extract<55:48>(v13286)
  t817 = extract<47:40>(v13286)
  t818 = extract<39:32>(v13286)
  t819 = extract<31:24>(v13286)
  t820 = extract<23:16>(v13286)
  t821 = extract<15:8>(v13286)
  t822 = extract<63:56>(v14133)
  t823 = extract<55:48>(v14133)
  t824 = extract<47:40>(v14133)
  t825 = extract<39:32>(v14133)
  t826 = extract<31:24>(v14133)
  t827 = extract<23:16>(v14133)
  t828 = extract<15:8>(v14133)
  t829 = extract<63:56>(v14146)
  t830 = extract<55:48>(v14146)
  t831 = extract<47:40>(v14146)
  t832 = extract<39:32>(v14146)
  t833 = extract<31:24>(v14146)
  t834 = extract<23:16>(v14146)
  t835 = extract<15:8>(v14146)
  t836 = extract<63:56>(v14172)
  t837 = extract<55:48>(v14172)
  t838 = extract<47:40>(v14172)
  t839 = extract<39:32>(v14172)
  t840 = extract<31:24>(v14172)
  t841 = extract<23:16>(v14172)
  t842 = extract<15:8>(v14172)
  t843 = extract<63:56>(v14185)
  t844 = extract<55:48>(v14185)
  t845 = extract<47:40>(v14185)
  t846 = extract<39:32>(v14185)
  t847 = extract<31:24>(v14185)
  t848 = extract<23:16>(v14185)
  t849 = extract<15:8>(v14185)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181636ef8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181105daf: mov rbp, rsp
    rbp = v2770;

    // 0x181105db9: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181105dc1: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x181105dc9: mov r13, qword ptr [r12 + 0x120]
    r13 = v2058;

    // 0x181105dd1: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x181105e0d: add rsi, r13
    rsi = t1;

    // 0x181105e17: mov rdi, rcx
    rdi = v2872;

    // 0x181105e1a: mov r10, rcx
    r10 = v2872;

    // 0x181105e1d: sub rdi, rsi
    rdi = t2;

    // 0x181105e2a: add rdx, rdi
    rdx = t3;

    // 0x181105e50: mov r8, r9
    r8 = v2805;

    // 0x181105e53: mov r14, r9
    r14 = v2805;

    // 0x181105e5a: sub r8, rsi
    r8 = t4;

    // 0x181105e5d: add r8, rdi
    r8 = t5;

    // 0x181105e60: sub r8, rdx
    r8 = v2951;

    // 0x181105e6d: add rdi, r8
    rdi = t6;

    // 0x181105e70: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x181105e80: add rdx, rsi
    rdx = v2864;

    // 0x181105e83: add rdx, rdi
    rdx = v2994;

    // 0x181105e93: sub rsi, r8
    rsi = v3012;

    // 0x181105ea3: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181105eb3: add rdi, r8
    rdi = v2977;

    // 0x181105eb6: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x181105ec2: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x181105ece: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x181105ed7: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x181105ee3: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x181105f01: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x181105f10: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x181105f1f: mov r15, qword ptr [r12 + 0x80]
    r15 = v2049;

    // 0x18110602b: add r15, rax
    r15 = v3166;

    // 0x18110605a: lea eax, [rbx + r13]
    rax = t7;

    // 0x181106064: and eax, r15d
    rax = t8;

    // 0x181106067: mov r15, r13
    r15 = v2807;

    // 0x181106071: shr r15, 0x17
    r15 = t9;

    // 0x181106081: setb r12b
    r12 = t10;

    // 0x181106085: add r15d, r12d
    r15 = t11;

    // 0x181106088: mov rbx, r15
    rbx = v3541;

    // 0x18110608b: shl rbx, 0x17
    rbx = t12;

    // 0x18110608f: or rax, rbx
    rax = t13;

    // 0x181106092: mov rbx, r13
    rbx = v2807;

    // 0x181106095: shr rbx, 0x2e
    rbx = t14;

    // 0x1811060a3: sete r13b
    r13 = t15;

    // 0x1811060a7: and r13d, r12d
    r13 = t16;

    // 0x1811060aa: add r13d, ebx
    r13 = t17;

    // 0x1811060ad: shl r13, 0x2e
    r13 = t18;

    // 0x1811060bb: and rax, rbx
    rax = t19;

    // 0x1811060be: or rax, r13
    rax = t20;

    // 0x1811060c1: mov rcx, rax
    rcx = v3623;

    // 0x18110611f: seta r15b
    r15 = t21;

    // 0x18110612d: sub rbx, rcx
    rbx = t22;

    // 0x181106133: imul rbx, rdx
    rbx = v3757;

    // 0x18110614c: sub rdx, rcx
    rdx = t23;

    // 0x18110614f: sub rdx, rbx
    rdx = t24;

    // 0x18110615c: add rax, rdx
    rax = t25;

    // 0x18110615f: mov rbx, rax
    rbx = v3817;

    // 0x18110616c: mov r13, qword ptr [rbp - 0x70]
    r13 = v3101;

    // 0x181106170: mov r8, r13
    r8 = v3829;

    // 0x181106173: xor r8, rdx
    r8 = t26;

    // 0x181106176: imul r8, rdx
    r8 = t27;

    // 0x18110617a: mov rcx, r8
    rcx = v3840;

    // 0x18110617d: shr rcx, 0x3c
    rcx = t28;

    // 0x181106181: mov rsi, r8
    rsi = v3840;

    // 0x181106184: shr rsi, 0x20
    rsi = t29;

    // 0x181106188: shr rsi, cl
    rsi = t30;

    // 0x18110618b: xor rsi, r8
    rsi = t31;

    // 0x181106198: mov r9, r13
    r9 = v3829;

    // 0x18110619b: xor r9, r8
    r9 = t32;

    // 0x18110619e: imul r9, r8
    r9 = t33;

    // 0x1811061a2: mov rcx, r9
    rcx = v3887;

    // 0x1811061a5: shr rcx, 0x3c
    rcx = t34;

    // 0x1811061a9: mov r10, r9
    r10 = v3887;

    // 0x1811061ac: shr r10, 0x20
    r10 = t35;

    // 0x1811061b0: shr r10, cl
    r10 = t36;

    // 0x1811061b3: imul rsi, rdx
    rsi = t37;

    // 0x1811061b7: xor r10, r9
    r10 = t38;

    // 0x1811061ba: imul r10, r8
    r10 = t39;

    // 0x1811061be: mov rax, r10
    rax = v3927;

    // 0x1811061cb: mov r8, r13
    r8 = v3829;

    // 0x1811061ce: xor r8, rdx
    r8 = t40;

    // 0x1811061d1: imul r8, rdx
    r8 = t41;

    // 0x1811061d5: mov rcx, r8
    rcx = v3944;

    // 0x1811061d8: shr rcx, 0x3c
    rcx = t42;

    // 0x1811061dc: mov r10, r8
    r10 = v3944;

    // 0x1811061df: shr r10, 0x20
    r10 = t43;

    // 0x1811061e3: shr r10, cl
    r10 = t44;

    // 0x1811061e6: xor r10, r8
    r10 = t45;

    // 0x1811061e9: imul r10, rdx
    r10 = t46;

    // 0x1811061ed: xor r10, rsi
    r10 = t47;

    // 0x1811061fa: xor r9, r10
    r9 = t48;

    // 0x181106207: mov r8, r13
    r8 = v3829;

    // 0x18110620a: xor r8, rdx
    r8 = t49;

    // 0x18110620d: imul r8, rdx
    r8 = t50;

    // 0x181106211: mov rcx, r8
    rcx = v4011;

    // 0x181106214: shr rcx, 0x3c
    rcx = t51;

    // 0x181106218: mov r10, r8
    r10 = v4011;

    // 0x18110621b: shr r10, 0x20
    r10 = t52;

    // 0x18110621f: shr r10, cl
    r10 = t53;

    // 0x181106222: xor r10, r8
    r10 = t54;

    // 0x181106225: imul r10, rdx
    r10 = t55;

    // 0x181106229: xor r10, rsi
    r10 = t56;

    // 0x181106236: xor rcx, r10
    rcx = t57;

    // 0x181106245: xor rax, rsi
    rax = t58;

    // 0x181106259: add rdi, rax
    rdi = t59;

    // 0x18110625f: or rcx, r9
    rcx = t60;

    // 0x181106262: sete r8b
    r8 = t61;

    // 0x181106270: mov r10, r13
    r10 = v3829;

    // 0x181106273: xor r10, r9
    r10 = t62;

    // 0x181106276: imul r10, r9
    r10 = t63;

    // 0x18110627a: mov rcx, r10
    rcx = v4137;

    // 0x18110627d: shr rcx, 0x3c
    rcx = t64;

    // 0x181106281: mov rbx, r10
    rbx = v4137;

    // 0x181106284: shr rbx, 0x20
    rbx = t65;

    // 0x181106288: shr rbx, cl
    rbx = t66;

    // 0x18110628b: xor rbx, r10
    rbx = t67;

    // 0x18110628e: imul rbx, r9
    rbx = t68;

    // 0x181106292: xor rbx, rsi
    rbx = t69;

    // 0x1811062a4: sete al
    rax = t70;

    // 0x1811062b1: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3088;

    // 0x1811062b5: mov r10, rbx
    r10 = v4205;

    // 0x1811062b8: xor r10, r9
    r10 = t71;

    // 0x1811062bb: imul r10, r9
    r10 = t72;

    // 0x1811062bf: mov rcx, r10
    rcx = v4216;

    // 0x1811062c2: shr rcx, 0x3c
    rcx = t73;

    // 0x1811062c6: mov rsi, r10
    rsi = v4216;

    // 0x1811062c9: shr rsi, 0x20
    rsi = t74;

    // 0x1811062cd: shr rsi, cl
    rsi = t75;

    // 0x1811062d0: and eax, r8d
    rax = t76;

    // 0x1811062da: xor rsi, r10
    rsi = t77;

    // 0x1811062dd: imul rsi, r9
    rsi = t78;

    // 0x1811062eb: mov r10, rbx
    r10 = v4205;

    // 0x1811062ee: xor r10, r8
    r10 = t79;

    // 0x1811062f1: imul r10, r8
    r10 = t80;

    // 0x1811062f5: mov rcx, r10
    rcx = v4286;

    // 0x1811062f8: shr rcx, 0x3c
    rcx = t81;

    // 0x1811062fc: mov r9, r10
    r9 = v4286;

    // 0x1811062ff: shr r9, 0x20
    r9 = t82;

    // 0x181106303: shr r9, cl
    r9 = t83;

    // 0x181106306: xor r9, r10
    r9 = t84;

    // 0x181106309: imul r9, r8
    r9 = t85;

    // 0x18110630d: xor r9, rsi
    r9 = t86;

    // 0x18110631a: mov r12, rbx
    r12 = v4205;

    // 0x18110631d: xor rbx, r10
    rbx = t87;

    // 0x181106320: imul rbx, r10
    rbx = t88;

    // 0x181106324: mov rcx, rbx
    rcx = v4344;

    // 0x181106327: shr rcx, 0x3c
    rcx = t89;

    // 0x18110632b: mov r8, rbx
    r8 = v4344;

    // 0x18110632e: shr r8, 0x20
    r8 = t90;

    // 0x181106332: shr r8, cl
    r8 = t91;

    // 0x18110633f: xor rcx, r9
    rcx = t92;

    // 0x181106342: mov r14, rcx
    r14 = v4375;

    // 0x18110634c: xor r8, rbx
    r8 = t93;

    // 0x18110634f: imul r8, r10
    r8 = t94;

    // 0x181106353: xor r8, rsi
    r8 = t95;

    // 0x181106360: mov r10, r12
    r10 = v4335;

    // 0x181106363: xor r10, r9
    r10 = t96;

    // 0x181106366: imul r10, r9
    r10 = t97;

    // 0x18110636a: mov rcx, r10
    rcx = v4424;

    // 0x18110636d: shr rcx, 0x3c
    rcx = t98;

    // 0x181106371: mov rbx, r10
    rbx = v4424;

    // 0x181106374: shr rbx, 0x20
    rbx = t99;

    // 0x181106378: shr rbx, cl
    rbx = t100;

    // 0x181106385: xor rcx, r8
    rcx = t101;

    // 0x181106388: mov r8, rcx
    r8 = v4455;

    // 0x181106392: xor rbx, r10
    rbx = t102;

    // 0x181106395: imul rbx, r9
    rbx = t103;

    // 0x181106399: xor rbx, rsi
    rbx = t104;

    // 0x1811063a6: xor rcx, rbx
    rcx = t105;

    // 0x1811063a9: mov r10, rcx
    r10 = v4495;

    // 0x1811063b3: imul rdi, rax
    rdi = t106;

    // 0x1811063c3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2851;

    // 0x1811063d7: sub r9, rdi
    r9 = t107;

    // 0x1811063de: mov rcx, r8
    rcx = v4462;

    // 0x1811063e1: or rcx, r14
    rcx = t108;

    // 0x1811063e6: or rcx, r10
    rcx = t109;

    // 0x1811063e9: sete al
    rax = t110;

    // 0x1811063f6: mov r10, r12
    r10 = v4335;

    // 0x1811063f9: xor r10, r8
    r10 = t111;

    // 0x1811063fc: imul r10, r8
    r10 = t112;

    // 0x181106400: mov rcx, r10
    rcx = v4604;

    // 0x181106403: shr rcx, 0x3c
    rcx = t113;

    // 0x181106407: mov rbx, r10
    rbx = v4604;

    // 0x18110640a: shr rbx, 0x20
    rbx = t114;

    // 0x18110640e: shr rbx, cl
    rbx = t115;

    // 0x181106411: mov rcx, rax
    rcx = v4591;

    // 0x18110641a: xor rbx, r10
    rbx = t116;

    // 0x18110641d: imul rbx, r8
    rbx = t117;

    // 0x181106421: xor rbx, rsi
    rbx = t118;

    // 0x18110642b: add r9, rdi
    r9 = v4515;

    // 0x18110642e: mov rax, rbx
    rax = v4664;

    // 0x181106431: sub rax, r9
    rax = t119;

    // 0x18110643e: add r8, rax
    r8 = t120;

    // 0x181106445: add r8, r9
    r8 = v4682;

    // 0x181106452: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2977;

    // 0x181106456: mov rsi, rbx
    rsi = v4724;

    // 0x181106459: xor rsi, rdx
    rsi = v4722;

    // 0x181106460: mov rcx, rsi
    rcx = v4735;

    // 0x181106467: mov rax, rsi
    rax = v4735;

    // 0x18110647e: mov r10, rbx
    r10 = v4724;

    // 0x181106481: xor r10, r9
    r10 = v4771;

    // 0x181106488: mov rcx, r10
    rcx = v4782;

    // 0x18110648f: mov rsi, r10
    rsi = v4782;

    // 0x1811064b1: mov r9, rbx
    r9 = v4724;

    // 0x1811064b4: mov rdi, rbx
    rdi = v4724;

    // 0x1811064b7: xor r9, rdx
    r9 = v4833;

    // 0x1811064be: mov rcx, r9
    rcx = v4846;

    // 0x1811064c5: mov r10, r9
    r10 = v4846;

    // 0x1811064f6: mov r14, r11
    r14 = v2809;

    // 0x18110650d: sub r9, r8
    r9 = t121;

    // 0x18110652b: mov r10, rdi
    r10 = v4837;

    // 0x18110652e: xor r10, rsi
    r10 = v4969;

    // 0x181106535: mov rcx, r10
    rcx = v4980;

    // 0x18110653c: mov rbx, r10
    rbx = v4980;

    // 0x181106566: mov r10, rsi
    r10 = v5051;

    // 0x181106573: xor rdi, rsi
    rdi = v5055;

    // 0x18110657a: mov rcx, rdi
    rcx = v5064;

    // 0x181106581: mov r11, rdi
    r11 = v5064;

    // 0x181106591: mov r15, r10
    r15 = v5095;

    // 0x1811065a9: mov rdx, r11
    rdx = v5126;

    // 0x1811065ac: sub rdx, r8
    rdx = t122;

    // 0x1811065af: sub rdx, r9
    rdx = v5146;

    // 0x1811065bc: mov r11, qword ptr [rbp - 0x18]
    r11 = v3683;

    // 0x1811065c0: mov r10, r11
    r10 = v5164;

    // 0x1811065c3: xor r10, rdi
    r10 = v5162;

    // 0x1811065ca: mov rcx, r10
    rcx = v5175;

    // 0x1811065d1: mov rax, r10
    rax = v5175;

    // 0x1811065e5: add rsi, rdx
    rsi = t123;

    // 0x1811065f9: mov rdi, r11
    rdi = v5164;

    // 0x1811065fc: xor rdi, rdx
    rdi = v5225;

    // 0x181106603: mov rcx, rdi
    rcx = v5236;

    // 0x18110660a: mov r10, rdi
    r10 = v5236;

    // 0x181106635: mov r10, r11
    r10 = v5164;

    // 0x181106638: mov r12, r11
    r12 = v5164;

    // 0x18110663b: xor r10, rdx
    r10 = v5292;

    // 0x181106642: mov rcx, r10
    rcx = v5305;

    // 0x181106649: mov rbx, r10
    rbx = v5305;

    // 0x18110666e: mov r11, qword ptr [rbp - 0x10]
    r11 = v2917;

    // 0x18110667c: add r14, r8
    r14 = v4714;

    // 0x181106689: sub rdx, r14
    rdx = t124;

    // 0x1811066a8: mov r10, r12
    r10 = v5296;

    // 0x1811066ab: mov r15, r12
    r15 = v5296;

    // 0x1811066ae: xor r10, rdi
    r10 = v5422;

    // 0x1811066b5: mov rcx, r10
    rcx = v5435;

    // 0x1811066bc: mov r12, r10
    r12 = v5435;

    // 0x1811066ee: mov rbx, rdi
    rbx = v5505;

    // 0x1811066ff: mov r10, r15
    r10 = v5426;

    // 0x181106702: xor r10, rdi
    r10 = v5525;

    // 0x181106709: mov rcx, r10
    rcx = v5536;

    // 0x181106710: mov r11, r10
    r11 = v5536;

    // 0x18110672b: mov rax, r11
    rax = v5576;

    // 0x18110672e: sub rax, r8
    rax = t125;

    // 0x181106731: sub rax, r9
    rax = v5596;

    // 0x181106734: sub rax, rsi
    rax = v5604;

    // 0x181106737: sub rax, rdx
    rax = v5612;

    // 0x181106744: add rcx, rax
    rcx = t126;

    // 0x181106747: add r14, qword ptr [rbp - 0x68]
    r14 = t127;

    // 0x18110674b: add r14, rdx
    r14 = v5638;

    // 0x181106752: add r14, rcx
    r14 = v5646;

    // 0x181106759: mov r12, r13
    r12 = v3829;

    // 0x18110675c: mov eax, r12d
    rax = t128;

    // 0x18110675f: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3037;

    // 0x181106766: and eax, r13d
    rax = t129;

    // 0x181106769: add eax, eax
    rax = t130;

    // 0x18110676b: lea esi, [r12 + r13]
    rsi = t131;

    // 0x18110676f: mov r10d, esi
    r10 = t131;

    // 0x181106772: sub esi, eax
    rsi = t132;

    // 0x181106774: mov rdx, r13
    rdx = v5682;

    // 0x181106777: shr rdx, 0x16
    rdx = t133;

    // 0x18110677b: mov rcx, r12
    rcx = v5677;

    // 0x18110677e: shr rcx, 0x16
    rcx = t134;

    // 0x181106782: and ecx, edx
    rcx = t135;

    // 0x181106784: mov edi, r12d
    rdi = t136;

    // 0x18110678c: and edi, eax
    rdi = t137;

    // 0x18110678e: and r10d, eax
    r10 = t138;

    // 0x181106791: and esi, eax
    rsi = t139;

    // 0x181106793: mov rdx, r13
    rdx = v5682;

    // 0x181106796: shr rdx, 0x17
    rdx = t140;

    // 0x18110679a: mov r9, r12
    r9 = v5677;

    // 0x18110679d: shr r9, 0x17
    r9 = t141;

    // 0x1811067a1: mov r11d, r9d
    r11 = t142;

    // 0x1811067a4: and r11d, eax
    r11 = t143;

    // 0x1811067ad: add r9d, edx
    r9 = t144;

    // 0x1811067b6: seta r8b
    r8 = t145;

    // 0x1811067bf: seta bl
    rbx = t146;

    // 0x1811067c2: add r9d, r8d
    r9 = t147;

    // 0x1811067c5: mov r15d, r9d
    r15 = t147;

    // 0x1811067c8: and r15d, r14d
    r15 = t148;

    // 0x1811067cb: sub r9d, ecx
    r9 = t149;

    // 0x1811067ce: sub r9d, ebx
    r9 = t150;

    // 0x1811067d1: and r14d, r9d
    r14 = t151;

    // 0x1811067d4: shl r9, 0x17
    r9 = t152;

    // 0x1811067d8: or rsi, r9
    rsi = t153;

    // 0x1811067db: mov rdi, r12
    rdi = v5677;

    // 0x1811067de: shr rdi, 0x2d
    rdi = t154;

    // 0x1811067e2: mov r9, r13
    r9 = v5682;

    // 0x1811067e5: shr r9, 0x2d
    r9 = t155;

    // 0x1811067e9: and edi, r9d
    rdi = t156;

    // 0x1811067ec: mov r10, r12
    r10 = v5677;

    // 0x1811067ef: shr r10, 0x2e
    r10 = t157;

    // 0x1811067f3: mov r9, r13
    r9 = v5682;

    // 0x1811067f6: shr r9, 0x2e
    r9 = t158;

    // 0x1811067ff: seta al
    rax = t159;

    // 0x181106802: add edx, r8d
    rdx = t160;

    // 0x18110680e: sete r11b
    r11 = t161;

    // 0x181106812: and r11d, r8d
    r11 = t162;

    // 0x181106815: or r11d, eax
    r11 = t163;

    // 0x18110681d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3630;

    // 0x181106821: mov r8, qword ptr [rbp - 0x38]
    r8 = v3767;

    // 0x181106825: lea rdx, [r8 + rdx]
    rdx = t164;

    // 0x181106829: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4067;

    // 0x181106834: seta al
    rax = t165;

    // 0x181106837: add ecx, ebx
    rcx = t166;

    // 0x181106839: neg ecx
    rcx = t167;

    // 0x181106843: sete dl
    rdx = t168;

    // 0x181106846: and edx, ebx
    rdx = t169;

    // 0x181106848: or edx, eax
    rdx = t170;

    // 0x18110684a: add edx, edi
    rdx = t171;

    // 0x18110684c: add r9d, r10d
    r9 = t172;

    // 0x18110684f: add r9d, r11d
    r9 = t173;

    // 0x181106852: sub r9d, edx
    r9 = t174;

    // 0x18110685f: and rsi, rax
    rsi = t175;

    // 0x181106862: shl r9, 0x2e
    r9 = t176;

    // 0x181106866: or rsi, r9
    rsi = t177;

    // 0x181106879: mov r8, qword ptr [rbp - 0x58]
    r8 = v5095;

    // 0x18110687d: or r8, qword ptr [rbp - 0x28]
    r8 = v4635;

    // 0x181106881: mov r10, r8
    r10 = v6172;

    // 0x181106884: mov r9, qword ptr [rbp - 0x50]
    r9 = v4943;

    // 0x181106888: or r10, r9
    r10 = v6181;

    // 0x18110688b: or rax, r10
    rax = v6163;

    // 0x181106892: sub r13, rsi
    r13 = t178;

    // 0x181106895: imul r13, rax
    r13 = v6208;

    // 0x181106899: mov r11, qword ptr [rbp - 0x10]
    r11 = v5505;

    // 0x18110689d: mov rdx, r11
    rdx = v6220;

    // 0x1811068a0: mov r14, qword ptr [rbp - 0x78]
    r14 = v5396;

    // 0x1811068a4: or rdx, r14
    rdx = v6224;

    // 0x1811068a7: mov rax, qword ptr [rbp - 0x48]
    rax = v3670;

    // 0x1811068ab: sub rax, rsi
    rax = t179;

    // 0x1811068ae: sub rax, r13
    rax = t180;

    // 0x1811068b1: add r13, rsi
    r13 = t181;

    // 0x1811068b8: add rax, r13
    rax = v6251;

    // 0x1811068bf: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3114;

    // 0x1811068c6: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3062;

    // 0x1811068cd: sub rdi, rbx
    rdi = t182;

    // 0x1811068d0: mov rax, r9
    rax = v6181;

    // 0x1811068d3: or rax, r14
    rax = v6224;

    // 0x1811068d6: mov r13, qword ptr [rbp - 0x20]
    r13 = v4536;

    // 0x1811068da: or r14, r13
    r14 = v6303;

    // 0x1811068dd: or r14, r9
    r14 = v6181;

    // 0x1811068e0: or r14, r8
    r14 = v6172;

    // 0x1811068e3: mov r9, r11
    r9 = v6220;

    // 0x1811068e6: or r14, r11
    r14 = v6220;

    // 0x1811068ed: mov r11, qword ptr [rbp - 0x60]
    r11 = v2977;

    // 0x1811068f1: sub rsi, r11
    rsi = v6134;

    // 0x1811068f8: or r8, rax
    r8 = v6296;

    // 0x1811068fb: or r8, r9
    r8 = v6326;

    // 0x1811068fe: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3088;

    // 0x181106902: sub rcx, r11
    rcx = v6367;

    // 0x181106905: sub rcx, rsi
    rcx = v6369;

    // 0x181106908: add rsi, r11
    rsi = v6339;

    // 0x18110690f: add rcx, rsi
    rcx = v6385;

    // 0x181106916: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3400;

    // 0x18110691d: add rcx, r15
    rcx = v6028;

    // 0x181106924: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3419;

    // 0x18110692b: sub rsi, rcx
    rsi = v6430;

    // 0x181106932: add rcx, qword ptr [rbp - 0x110]
    rcx = v3380;

    // 0x181106946: add r9, rsi
    r9 = v6440;

    // 0x181106949: sub r12, r11
    r12 = v5677;

    // 0x18110694c: or r10, r13
    r10 = v6303;

    // 0x181106953: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3722;

    // 0x18110695a: sub rdi, r11
    rdi = v6489;

    // 0x18110695d: sub rdi, r10
    rdi = v6491;

    // 0x181106960: add r10, r11
    r10 = v6339;

    // 0x181106967: add rdi, r10
    rdi = v6507;

    // 0x18110696a: add r14, rbx
    r14 = v6282;

    // 0x18110696d: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3644;

    // 0x181106974: sub r12, rbx
    r12 = t183;

    // 0x18110697b: add r12, rbx
    r12 = v6282;

    // 0x18110697e: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3127;

    // 0x181106985: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3696;

    // 0x181106993: add rcx, rsi
    rcx = v6557;

    // 0x181106996: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2807;

    // 0x18110699d: mov r8, qword ptr [rbp - 0x18]
    r8 = v3683;

    // 0x1811069a1: sub r8, rsi
    r8 = t184;

    // 0x1811069a8: add r8, rsi
    r8 = v6581;

    // 0x1811069ab: mov r13, r8
    r13 = v6597;

    // 0x1811069ae: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3140;

    // 0x1811069b5: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3709;

    // 0x1811069bc: sub r8, rsi
    r8 = t185;

    // 0x1811069c3: add r8, rsi
    r8 = v6607;

    // 0x1811069c6: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4495;

    // 0x1811069cd: or rsi, qword ptr [rbp - 0xb0]
    rsi = t186;

    // 0x1811069d4: or rsi, qword ptr [rbp - 0xb8]
    rsi = t187;

    // 0x1811069e5: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5658;

    // 0x1811069e9: lea r10, [rsi + rbx + 0x18d5a]
    r10 = t188;

    // 0x1811069f5: mov rbx, qword ptr [rbp - 0x128]
    rbx = v2673;

    // 0x1811069ff: mov r10, qword ptr [rbp - 0x48]
    r10 = v6263;

    // 0x181106a0b: mov r10, qword ptr [rbp - 0x30]
    r10 = v6397;

    // 0x181106a3d: mov r14, rbx
    r14 = v6664;

    // 0x181106a40: setne bl
    rbx = t189;

    // 0x181106a43: or bl, byte ptr [rbp - 1]
    rbx = t190;

    // 0x181106a46: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6150;

    // 0x181106a4a: and cl, bl
    rcx = t191;

    // 0x181106a4c: movzx edi, cl
    rdi = t192;

    // 0x181106a4f: mov r8, qword ptr [rbp - 0x58]
    r8 = v5095;

    // 0x181106a53: or rax, r8
    rax = v6804;

    // 0x181106a56: or rax, rdi
    rax = v6802;

    // 0x181106a59: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5505;

    // 0x181106a5d: or rax, rbx
    rax = v6813;

    // 0x181106a6a: imul rdi, rax
    rdi = t193;

    // 0x181106a78: add rax, rdi
    rax = t194;

    // 0x181106a86: mov rax, qword ptr [rbp - 0x150]
    rax = v3153;

    // 0x181106a8d: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3657;

    // 0x181106a94: sub rdi, rax
    rdi = t195;

    // 0x181106a9b: add rdi, rax
    rdi = v6860;

    // 0x181106aa5: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4082;

    // 0x181106aac: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4664;

    // 0x181106ab3: sub rdi, rcx
    rdi = t196;

    // 0x181106ac0: add rax, rdi
    rax = t197;

    // 0x181106ac8: add rax, rcx
    rax = v6895;

    // 0x181106ad5: sub r9, rax
    r9 = t198;

    // 0x181106add: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5126;

    // 0x181106ae4: sub rcx, rax
    rcx = t199;

    // 0x181106ae7: sub rcx, r9
    rcx = v6945;

    // 0x181106af4: add rdi, rcx
    rdi = t200;

    // 0x181106afb: sub r15, rax
    r15 = t201;

    // 0x181106afe: sub r15, r9
    r15 = v6975;

    // 0x181106b01: mov r11, qword ptr [rbp - 0x68]
    r11 = v2792;

    // 0x181106b05: sub r15, rdi
    r15 = v6983;

    // 0x181106b08: sub r15, r11
    r15 = t202;

    // 0x181106b15: add r10, r15
    r10 = t203;

    // 0x181106b18: add rax, r11
    rax = t204;

    // 0x181106b1b: add rax, r9
    rax = v7019;

    // 0x181106b1e: add rax, rdi
    rax = v7027;

    // 0x181106b2b: add rdi, rax
    rdi = t205;

    // 0x181106b32: add rdi, r10
    rdi = v7045;

    // 0x181106b76: mov r10, qword ptr [rbp - 0x158]
    r10 = v3075;

    // 0x181106b8d: add rdi, rax
    rdi = v7132;

    // 0x181106ba1: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4246;

    // 0x181106ba8: imul rax, rcx
    rax = t206;

    // 0x181106bb6: imul rdi, rcx
    rdi = t207;

    // 0x181106bc4: add r9, rdi
    r9 = t208;

    // 0x181106bcc: sub rdi, r9
    rdi = v7169;

    // 0x181106bcf: add rsi, rdi
    rsi = t209;

    // 0x181106bd7: sub rdi, rsi
    rdi = v7187;

    // 0x181106be4: add rcx, rdi
    rcx = t210;

    // 0x181106beb: add rax, r10
    rax = t211;

    // 0x181106bee: add rax, r9
    rax = v7229;

    // 0x181106bf1: add rax, rsi
    rax = v7237;

    // 0x181106bf4: add rax, rcx
    rax = v7245;

    // 0x181106c01: add rcx, rax
    rcx = t212;

    // 0x181106c04: add rcx, qword ptr [rbp - 0x18]
    rcx = t213;

    // 0x181106c08: mov r12, r14
    r12 = v6780;

    // 0x181106c12: pop rbp
    rbp = v2057;

    // 0x1803fc984: mov rsp, r12
    rsp = v7279;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6677;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6527;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6701;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6462;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6519;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6549;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6573;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6605;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6623;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6845;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6876;

    // 0x1802925d0: mov rax, rcx
    rax = v7321;

    // 0x1802925d3: mov r9, rcx
    r9 = v7321;

    // 0x180292600: add rcx, r8
    rcx = v7313;

    // 0x180390143: pop rax
    rax = v7385;

    // 0x18039025e: pop rbx
    rbx = v7341;

    // 0x18039025f: pop rax
    rax = v7495;

    // 0x1803901b4: pop rax
    rax = v7622;

    // 0x181591fc4: mov rax, qword ptr [r12]
    rax = v8049;

    // 0x1805aff31: mov rbp, rsp
    rbp = v8142;

    // 0x1805aff3b: mov rax, qword ptr [r12]
    rax = v8082;

    // 0x1805aff46: mov rax, qword ptr [r12 + 8]
    rax = v7307;

    // 0x1805aff52: mov rax, qword ptr [r12 + 0x38]
    rax = v7313;

    // 0x1805aff5e: mov rax, qword ptr [r12 + 0x50]
    rax = v7606;

    // 0x1805aff6a: mov rax, qword ptr [r12 + 0x80]
    rax = v7391;

    // 0x1805aff79: mov rax, qword ptr [r12 + 0xa0]
    rax = v7329;

    // 0x1805aff88: mov r9, qword ptr [r12 + 0xb8]
    r9 = v7333;

    // 0x1805aff90: mov r10, qword ptr [r12 + 0x198]
    r10 = v8103;

    // 0x1805affb1: sub rdx, r9
    rdx = v8265;

    // 0x1805affb4: mov rax, rcx
    rax = v8263;

    // 0x1805affb7: mov rbx, rcx
    rbx = v8263;

    // 0x1805affbe: mov r11, rdx
    r11 = v8267;

    // 0x1805affc5: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v7619;

    // 0x1805affd4: mov r14, qword ptr [r12 + 0x120]
    r14 = v7349;

    // 0x1805affdc: mov rcx, qword ptr [r12 + 0x138]
    rcx = v7353;

    // 0x1805affeb: mov rsi, qword ptr [r12 + 0x170]
    rsi = v7783;

    // 0x1805afff3: mov rcx, qword ptr [r12 + 0x178]
    rcx = v7363;

    // 0x1805b0009: mov r8, qword ptr [r12 + 0x78]
    r8 = v7411;

    // 0x1805b000e: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v7343;

    // 0x1805b0027: mov rcx, r11
    rcx = v8283;

    // 0x1805b0042: add rax, r9
    rax = v8363;

    // 0x1805b0049: add rax, rdx
    rax = v8405;

    // 0x1805b0075: mov rax, r14
    rax = v8309;

    // 0x1805b0078: sub rax, r9
    rax = v8467;

    // 0x1805b008c: add rax, rcx
    rax = t214;

    // 0x1805b0096: sub rax, r15
    rax = t215;

    // 0x1805b00a3: add r11, rax
    r11 = t216;

    // 0x1805b00d2: sub rax, r14
    rax = t217;

    // 0x1805b00e0: add r8, rax
    r8 = t218;

    // 0x1805b0107: mov r12, r10
    r12 = v8244;

    // 0x1805b0125: mov rcx, r14
    rcx = v8309;

    // 0x1805b0128: sub rcx, rdi
    rcx = t219;

    // 0x1805b012b: add rcx, rax
    rcx = t220;

    // 0x1805b0138: add r9, rcx
    r9 = t221;

    // 0x1805b013d: mov rbx, rsi
    rbx = v8324;

    // 0x1805b0151: mov rdx, rcx
    rdx = v8720;

    // 0x1805b0154: mov r8, rcx
    r8 = v8720;

    // 0x1805b0157: xor rdx, rax
    rdx = v8735;

    // 0x1805b015e: mov rcx, rdx
    rcx = v8748;

    // 0x1805b0165: mov r13, rdx
    r13 = v8748;

    // 0x1805b017c: mov r10, r8
    r10 = v8739;

    // 0x1805b0183: xor r10, rdi
    r10 = v8784;

    // 0x1805b018a: mov rcx, r10
    rcx = v8806;

    // 0x1805b0191: mov rdx, r10
    rdx = v8806;

    // 0x1805b01b3: mov rdi, r8
    rdi = v8739;

    // 0x1805b01b6: xor rdi, rax
    rdi = v8857;

    // 0x1805b01bd: mov rcx, rdi
    rcx = v8868;

    // 0x1805b01c4: mov r10, rdi
    r10 = v8868;

    // 0x1805b01f9: mov r14, qword ptr [rbp - 0x28]
    r14 = v8267;

    // 0x1805b01fd: mov rax, r15
    rax = v8460;

    // 0x1805b0214: mov r15, r14
    r15 = v8969;

    // 0x1805b0217: sub r15, r11
    r15 = v8977;

    // 0x1805b0229: add rcx, qword ptr [rbp - 0x40]
    rcx = v8991;

    // 0x1805b0234: add r11, rcx
    r11 = v9001;

    // 0x1805b0237: mov rdi, r12
    rdi = v8666;

    // 0x1805b0267: mov r12, qword ptr [rbp - 0x20]
    r12 = v8309;

    // 0x1805b026b: sub r10, r12
    r10 = t222;

    // 0x1805b0274: or rsi, r8
    rsi = v8899;

    // 0x1805b028c: mov rax, qword ptr [rbp - 0x10]
    rax = v8739;

    // 0x1805b0290: xor rax, rsi
    rax = v9122;

    // 0x1805b0297: mov rcx, rax
    rcx = v9133;

    // 0x1805b029e: mov r8, rax
    r8 = v9133;

    // 0x1805b02d1: imul r9, rax
    r9 = v8712;

    // 0x1805b02e2: add r9, rax
    r9 = t223;

    // 0x1805b02e5: add r9, r10
    r9 = t224;

    // 0x1805b02e8: mov r13, qword ptr [rbp - 0x30]
    r13 = v8277;

    // 0x1805b02f7: sub rbx, r12
    rbx = t225;

    // 0x1805b02fa: add rax, rbx
    rax = t226;

    // 0x1805b0301: sub rax, r9
    rax = v9265;

    // 0x1805b0304: add rdx, r12
    rdx = t227;

    // 0x1805b0307: mov r15, r12
    r15 = v9083;

    // 0x1805b030a: add rdx, r9
    rdx = v9292;

    // 0x1805b0312: add rdx, rax
    rdx = v9302;

    // 0x1805b0324: mov r10, qword ptr [rbp - 0x40]
    r10 = v8242;

    // 0x1805b032f: sub r9, r10
    r9 = v9328;

    // 0x1805b0344: mov rdi, r12
    rdi = v9324;

    // 0x1805b0347: xor rdi, rdx
    rdi = v9357;

    // 0x1805b034e: mov rcx, rdi
    rcx = v9368;

    // 0x1805b0355: mov rsi, rdi
    rsi = v9368;

    // 0x1805b037d: mov r8, r12
    r8 = v9324;

    // 0x1805b0380: xor r8, rdi
    r8 = v9418;

    // 0x1805b0387: mov rcx, r8
    rcx = v9429;

    // 0x1805b038e: mov rdx, r8
    rdx = v9429;

    // 0x1805b03b9: mov r8, r12
    r8 = v9324;

    // 0x1805b03bc: xor r8, rsi
    r8 = v9485;

    // 0x1805b03c3: mov rcx, r8
    rcx = v9496;

    // 0x1805b03ca: mov r11, r8
    r11 = v9496;

    // 0x1805b03ed: or rcx, rdi
    rcx = v9478;

    // 0x1805b03fe: mov r8, r12
    r8 = v9324;

    // 0x1805b0401: xor r8, rdi
    r8 = v9568;

    // 0x1805b0408: mov rcx, r8
    rcx = v9579;

    // 0x1805b040f: mov r11, r8
    r11 = v9579;

    // 0x1805b0437: imul r9, rcx
    r9 = v9399;

    // 0x1805b0442: mov rax, r13
    rax = v9249;

    // 0x1805b0449: mov r13, qword ptr [rbp - 0x50]
    r13 = v8666;

    // 0x1805b047a: mov r9, qword ptr [rbp - 0x18]
    r9 = v9085;

    // 0x1805b047e: lea rdi, [rsi + r9]
    rdi = t228;

    // 0x1805b0482: imul rdi, rcx
    rdi = v9725;

    // 0x1805b0486: add rsi, rbx
    rsi = t229;

    // 0x1805b0489: sub rsi, rdi
    rsi = t230;

    // 0x1805b048c: add rdx, r15
    rdx = t231;

    // 0x1805b048f: add rdx, rdi
    rdx = t232;

    // 0x1805b0496: mov r14, rax
    r14 = v9672;

    // 0x1805b0499: add rdx, rsi
    rdx = v9755;

    // 0x1805b04c3: mov rax, qword ptr [rbp - 0x68]
    rax = v9330;

    // 0x1805b04ca: imul rax, rcx
    rax = v9802;

    // 0x1805b04ce: mov r15, qword ptr [rbp - 0x28]
    r15 = v8267;

    // 0x1805b04d8: add rsi, r10
    rsi = v9783;

    // 0x1805b04e2: add rsi, rdi
    rsi = v9840;

    // 0x1805b04ff: mov rdx, r15
    rdx = v9814;

    // 0x1805b0516: add rcx, r10
    rcx = v9871;

    // 0x1805b0519: add rcx, rsi
    rcx = v9902;

    // 0x1805b0545: mov rdx, r15
    rdx = v9814;

    // 0x1805b055c: add rcx, r10
    rcx = v9946;

    // 0x1805b055f: mov rax, r10
    rax = v9326;

    // 0x1805b0562: add rcx, rsi
    rcx = v9977;

    // 0x1805b0581: mov rdx, r9
    rdx = v9723;

    // 0x1805b0584: sub rdx, qword ptr [rbp - 0x48]
    rdx = t233;

    // 0x1805b0588: mov r9, qword ptr [rbp - 0x10]
    r9 = v8739;

    // 0x1805b0590: or r9, r12
    r9 = v9324;

    // 0x1805b059d: mov rdi, r9
    rdi = v10040;

    // 0x1805b05a0: xor rdi, rsi
    rdi = v10047;

    // 0x1805b05a7: mov rcx, rdi
    rcx = v10058;

    // 0x1805b05ae: mov r8, rdi
    r8 = v10058;

    // 0x1805b05c2: add r10, rdx
    r10 = t234;

    // 0x1805b05d6: mov rsi, r9
    rsi = v10040;

    // 0x1805b05d9: xor rsi, rdx
    rsi = v10108;

    // 0x1805b05e0: mov rcx, rsi
    rcx = v10119;

    // 0x1805b05e7: mov r11, rsi
    r11 = v10119;

    // 0x1805b0628: mov r11, r9
    r11 = v10040;

    // 0x1805b062b: xor r11, rsi
    r11 = v10204;

    // 0x1805b0632: mov rcx, r11
    rcx = v10215;

    // 0x1805b0639: mov rbx, r11
    rbx = v10215;

    // 0x1805b0669: or rsi, rdi
    rsi = v10184;

    // 0x1805b0676: mov r11, r9
    r11 = v10040;

    // 0x1805b0679: xor r11, rdi
    r11 = v10305;

    // 0x1805b0680: mov rcx, r11
    rcx = v10316;

    // 0x1805b0687: mov rbx, r11
    rbx = v10316;

    // 0x1805b06b3: or rcx, rsi
    rcx = v10298;

    // 0x1805b06be: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8497;

    // 0x1805b06c5: sub rsi, rdx
    rsi = t235;

    // 0x1805b06d2: add rcx, rsi
    rcx = t236;

    // 0x1805b06d5: add rcx, rdi
    rcx = v10420;

    // 0x1805b06df: sub r15, rcx
    r15 = v10440;

    // 0x1805b06ef: add rdx, rax
    rdx = v10161;

    // 0x1805b06f2: add rdx, rcx
    rdx = v10466;

    // 0x1805b06fa: add rdx, rsi
    rdx = v10474;

    // 0x1805b0709: mov rdi, r13
    rdi = v9678;

    // 0x1805b071a: mov r13, r14
    r13 = v9767;

    // 0x1805b0743: mov rax, qword ptr [rbp - 0x38]
    rax = v9257;

    // 0x1805b0747: mov rdx, rax
    rdx = v10570;

    // 0x1805b074a: sub rdx, rcx
    rdx = t237;

    // 0x1805b0757: add rsi, rdx
    rsi = t238;

    // 0x1805b075e: mov r10, qword ptr [rbp - 0x20]
    r10 = v8309;

    // 0x1805b0762: add rcx, r10
    rcx = t239;

    // 0x1805b0765: add rcx, rsi
    rcx = v10598;

    // 0x1805b078a: mov rdx, rax
    rdx = v10570;

    // 0x1805b078d: mov r13, rax
    r13 = v10570;

    // 0x1805b0790: sub rdx, rcx
    rdx = t240;

    // 0x1805b079d: add rsi, rdx
    rsi = t241;

    // 0x1805b07a4: add rcx, r10
    rcx = t242;

    // 0x1805b07a7: add rcx, rsi
    rcx = v10664;

    // 0x1805b07c2: mov r10, rdx
    r10 = v10682;

    // 0x1805b07c5: xor r10, rsi
    r10 = v10684;

    // 0x1805b07cc: mov rcx, r10
    rcx = v10695;

    // 0x1805b07d3: mov rdi, r10
    rdi = v10695;

    // 0x1805b07ee: mov r11, rdx
    r11 = v10682;

    // 0x1805b07f1: xor r11, r10
    r11 = v10735;

    // 0x1805b07f8: mov rcx, r11
    rcx = v10746;

    // 0x1805b07ff: mov rsi, r11
    rsi = v10746;

    // 0x1805b0806: shr rsi, cl
    rsi = v10761;

    // 0x1805b081d: mov r11, rdx
    r11 = v10682;

    // 0x1805b0820: xor r11, r10
    r11 = v10793;

    // 0x1805b0827: mov rcx, r11
    rcx = v10804;

    // 0x1805b082e: mov rbx, r11
    rbx = v10804;

    // 0x1805b0869: mov r11, rdx
    r11 = v10682;

    // 0x1805b086c: xor r11, r10
    r11 = v10876;

    // 0x1805b0873: mov rcx, r11
    rcx = v10887;

    // 0x1805b087a: mov rbx, r11
    rbx = v10887;

    // 0x1805b089b: mov rax, qword ptr [rbp - 0x78]
    rax = v8556;

    // 0x1805b089f: mov r8, qword ptr [rbp - 0x18]
    r8 = v9085;

    // 0x1805b08a3: add r8, rax
    r8 = t243;

    // 0x1805b08ad: mov rcx, rdx
    rcx = v10682;

    // 0x1805b08b4: mov r10, rdx
    r10 = v10682;

    // 0x1805b08bb: mov rsi, rdx
    rsi = v10682;

    // 0x1805b0969: add r13, rax
    r13 = t244;

    // 0x1805b0976: mov r11, qword ptr [rbp - 0x20]
    r11 = v8309;

    // 0x1805b097a: add rax, r11
    rax = t245;

    // 0x1805b097d: add rax, qword ptr [rbp - 0x80]
    rax = t246;

    // 0x1805b0981: mov rbx, rax
    rbx = v11283;

    // 0x1805b0990: lea r10, [r11 + rsi]
    r10 = t247;

    // 0x1805b099e: and rax, r10
    rax = t248;

    // 0x1805b09b5: imul r8, rdx
    r8 = v10947;

    // 0x1805b09b9: sub r13, r8
    r13 = t249;

    // 0x1805b09bc: mov r15, qword ptr [rbp - 0x30]
    r15 = v8277;

    // 0x1805b09c8: add r8, rbx
    r8 = t250;

    // 0x1805b09cf: mov rcx, r11
    rcx = v11273;

    // 0x1805b09d2: shr rcx, 0x28
    rcx = t251;

    // 0x1805b09d9: adc ecx, 0
    rcx = t252;

    // 0x1805b09dc: shl rcx, 0x28
    rcx = t253;

    // 0x1805b09e7: sub rax, rdx
    rax = t254;

    // 0x1805b09ea: add rax, rcx
    rax = t255;

    // 0x1805b09f7: mov rbx, qword ptr [rbp - 0x50]
    rbx = v8666;

    // 0x1805b0a19: mov rdi, r12
    rdi = v9324;

    // 0x1805b0a1c: xor rdi, rsi
    rdi = v11489;

    // 0x1805b0a23: mov rcx, rdi
    rcx = v11500;

    // 0x1805b0a2a: mov rdx, rdi
    rdx = v11500;

    // 0x1805b0a3e: mov r11, r12
    r11 = v9324;

    // 0x1805b0a41: xor r11, r10
    r11 = v11529;

    // 0x1805b0a48: mov rcx, r11
    rcx = v11540;

    // 0x1805b0a4f: mov r14, r11
    r14 = v11540;

    // 0x1805b0a71: mov r10, r12
    r10 = v9324;

    // 0x1805b0a74: xor r10, rdi
    r10 = v11591;

    // 0x1805b0a7b: mov rcx, r10
    rcx = v11602;

    // 0x1805b0a82: mov rsi, r10
    rsi = v11602;

    // 0x1805b0aa0: mov r10, r12
    r10 = v9324;

    // 0x1805b0aa3: xor r10, rdi
    r10 = v11649;

    // 0x1805b0aaa: mov rcx, r10
    rcx = v11660;

    // 0x1805b0ab1: mov r11, r10
    r11 = v11660;

    // 0x1805b0b0f: xor r12, r10
    r12 = v11784;

    // 0x1805b0b16: mov rcx, r12
    rcx = v11793;

    // 0x1805b0b1d: mov r11, r12
    r11 = v11793;

    // 0x1805b0b43: mov r8, rcx
    r8 = v11857;

    // 0x1805b0b50: mov r14, qword ptr [rbp - 0x98]
    r14 = v8177;

    // 0x1805b0b57: mov rdx, r14
    rdx = v11863;

    // 0x1805b0b5a: xor rdx, rax
    rdx = t256;

    // 0x1805b0b5d: imul rdx, rax
    rdx = t257;

    // 0x1805b0b61: mov rcx, rdx
    rcx = v11874;

    // 0x1805b0b64: shr rcx, 0x3c
    rcx = t258;

    // 0x1805b0b68: mov r10, rdx
    r10 = v11874;

    // 0x1805b0b6b: shr r10, 0x20
    r10 = t259;

    // 0x1805b0b6f: shr r10, cl
    r10 = t260;

    // 0x1805b0b79: xor r10, rdx
    r10 = t261;

    // 0x1805b0b7c: imul r10, rax
    r10 = t262;

    // 0x1805b0b8a: mov rsi, r14
    rsi = v11863;

    // 0x1805b0b8d: xor rsi, rdx
    rsi = t263;

    // 0x1805b0b90: imul rsi, rdx
    rsi = t264;

    // 0x1805b0b94: mov rcx, rsi
    rcx = v11943;

    // 0x1805b0b97: shr rcx, 0x3c
    rcx = t265;

    // 0x1805b0b9b: mov rax, rsi
    rax = v11943;

    // 0x1805b0b9e: shr rax, 0x20
    rax = t266;

    // 0x1805b0ba2: shr rax, cl
    rax = t267;

    // 0x1805b0ba5: xor rax, rsi
    rax = t268;

    // 0x1805b0ba8: imul rax, rdx
    rax = t269;

    // 0x1805b0bac: xor r10, rax
    r10 = t270;

    // 0x1805b0bb9: xor rdx, r10
    rdx = t271;

    // 0x1805b0bc6: mov r10, r14
    r10 = v11863;

    // 0x1805b0bc9: xor r10, rsi
    r10 = t272;

    // 0x1805b0bcc: imul r10, rsi
    r10 = t273;

    // 0x1805b0bd0: mov rcx, r10
    rcx = v12010;

    // 0x1805b0bd3: shr rcx, 0x3c
    rcx = t274;

    // 0x1805b0bd7: mov r11, r10
    r11 = v12010;

    // 0x1805b0bda: shr r11, 0x20
    r11 = t275;

    // 0x1805b0bde: shr r11, cl
    r11 = t276;

    // 0x1805b0be1: xor r11, r10
    r11 = t277;

    // 0x1805b0be4: imul r11, rsi
    r11 = t278;

    // 0x1805b0be8: xor r11, rax
    r11 = t279;

    // 0x1805b0bf5: xor rsi, r11
    rsi = t280;

    // 0x1805b0c02: mov r11, r14
    r11 = v11863;

    // 0x1805b0c05: xor r11, r10
    r11 = t281;

    // 0x1805b0c08: imul r11, r10
    r11 = t282;

    // 0x1805b0c0c: mov rcx, r11
    rcx = v12077;

    // 0x1805b0c0f: mov r14, r11
    r14 = v12077;

    // 0x1805b0c12: shr rcx, 0x3c
    rcx = t283;

    // 0x1805b0c16: shr r11, 0x20
    r11 = t284;

    // 0x1805b0c1a: shr r11, cl
    r11 = t285;

    // 0x1805b0c1d: or rsi, rdx
    rsi = t286;

    // 0x1805b0c20: xor r11, r14
    r11 = t287;

    // 0x1805b0c23: imul r11, r10
    r11 = t288;

    // 0x1805b0c27: xor r11, rax
    r11 = t289;

    // 0x1805b0c34: xor rax, r11
    rax = t290;

    // 0x1805b0c3b: or rax, rsi
    rax = t291;

    // 0x1805b0c3e: setne dl
    rdx = t292;

    // 0x1805b0c4b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8739;

    // 0x1805b0c4f: xor rsi, rax
    rsi = v12153;

    // 0x1805b0c56: mov rcx, rsi
    rcx = v12164;

    // 0x1805b0c5d: mov r10, rsi
    r10 = v12164;

    // 0x1805b0c75: mov rsi, r10
    rsi = v12204;

    // 0x1805b0c7f: mov r10, r15
    r10 = v11370;

    // 0x1805b0c82: and dl, r10b
    rdx = t293;

    // 0x1805b0c8f: mov rax, rcx
    rax = v12233;

    // 0x1805b0c92: mov r14, rcx
    r14 = v12233;

    // 0x1805b0c95: sub rax, rdi
    rax = v12235;

    // 0x1805b0ca3: add rax, rdi
    rax = v12140;

    // 0x1805b0ca6: mov rcx, rsi
    rcx = v12211;

    // 0x1805b0ca9: sub rcx, rax
    rcx = v12272;

    // 0x1805b0cb9: mov rdi, qword ptr [rbp - 0x58]
    rdi = v9201;

    // 0x1805b0cd5: xor r9, rdx
    r9 = v12321;

    // 0x1805b0cdc: mov rcx, r9
    rcx = v12330;

    // 0x1805b0ce3: mov r10, r9
    r10 = v12330;

    // 0x1805b0ced: mov r13, qword ptr [rbp - 0x48]
    r13 = v10191;

    // 0x1805b0d0e: add rsi, rax
    rsi = v12264;

    // 0x1805b0d11: mov rax, r10
    rax = v12386;

    // 0x1805b0d14: sub rax, rsi
    rax = v12416;

    // 0x1805b0d2e: mov r15, qword ptr [rbp - 0x40]
    r15 = v8242;

    // 0x1805b0d32: mov rdi, r15
    rdi = v12438;

    // 0x1805b0d35: xor rdi, rdx
    rdi = v12436;

    // 0x1805b0d3c: mov rcx, rdi
    rcx = v12449;

    // 0x1805b0d43: mov rax, rdi
    rax = v12449;

    // 0x1805b0d5a: mov r10, r15
    r10 = v12438;

    // 0x1805b0d5d: xor r10, r8
    r10 = v12485;

    // 0x1805b0d64: mov rcx, r10
    rcx = v12496;

    // 0x1805b0d6b: mov rdi, r10
    rdi = v12496;

    // 0x1805b0d8d: mov r8, r15
    r8 = v12438;

    // 0x1805b0d90: xor r8, rdx
    r8 = v12547;

    // 0x1805b0d97: mov rcx, r8
    rcx = v12558;

    // 0x1805b0d9e: mov r10, r8
    r10 = v12558;

    // 0x1805b0dd4: mov r12, qword ptr [rbp - 8]
    r12 = v8668;

    // 0x1805b0ddf: mov r11, r14
    r11 = v12237;

    // 0x1805b0de2: sub r11, rdx
    r11 = v12649;

    // 0x1805b0e01: mov r10, r15
    r10 = v12438;

    // 0x1805b0e04: xor r10, r8
    r10 = v12683;

    // 0x1805b0e0b: mov rcx, r10
    rcx = v12694;

    // 0x1805b0e12: mov r14, r10
    r14 = v12694;

    // 0x1805b0e36: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11372;

    // 0x1805b0e3a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v11387;

    // 0x1805b0e51: mov r8, rdi
    r8 = v12770;

    // 0x1805b0e54: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8190;

    // 0x1805b0e5b: mov rdi, r15
    rdi = v12438;

    // 0x1805b0e5e: sub rcx, r15
    rcx = v12779;

    // 0x1805b0e61: mov r14, r8
    r14 = v12777;

    // 0x1805b0e64: mov r15, r8
    r15 = v12777;

    // 0x1805b0e6b: or r14, rbx
    r14 = v12640;

    // 0x1805b0e6e: or r14, qword ptr [rbp - 0x10]
    r14 = v12247;

    // 0x1805b0e72: or r14, qword ptr [rbp - 0x58]
    r14 = v12294;

    // 0x1805b0e76: or r14, r13
    r14 = v12368;

    // 0x1805b0e7d: add rcx, rdi
    rcx = v12781;

    // 0x1805b0e91: xor rdi, r8
    rdi = v12857;

    // 0x1805b0e98: mov rcx, rdi
    rcx = v12866;

    // 0x1805b0e9f: mov rbx, rdi
    rbx = v12866;

    // 0x1805b0eb7: mov rax, rbx
    rax = v12906;

    // 0x1805b0eba: sub rax, rsi
    rax = v12924;

    // 0x1805b0ebd: sub rax, r9
    rax = v12926;

    // 0x1805b0ec0: sub rax, r11
    rax = v12934;

    // 0x1805b0ed0: add rdx, qword ptr [rbp - 0xd8]
    rdx = v8164;

    // 0x1805b0ed7: add rdx, r11
    rdx = v12960;

    // 0x1805b0eeb: add rax, rcx
    rax = v12978;

    // 0x1805b0ef2: mov r8, qword ptr [rbp - 0xf0]
    r8 = v11283;

    // 0x1805b0ef9: mov rax, r8
    rax = v13009;

    // 0x1805b0efc: sub rax, r10
    rax = t294;

    // 0x1805b0eff: mov rdi, qword ptr [rbp - 0x28]
    rdi = v11903;

    // 0x1805b0f03: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v11345;

    // 0x1805b0f0a: or rdx, rdi
    rdx = v13023;

    // 0x1805b0f0d: imul rdx, rax
    rdx = v13013;

    // 0x1805b0f11: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8216;

    // 0x1805b0f1b: sub rcx, rdx
    rcx = t295;

    // 0x1805b0f22: add rcx, rdx
    rcx = v13032;

    // 0x1805b0f25: add rcx, r10
    rcx = t296;

    // 0x1805b0f39: mov r9, qword ptr [rbp - 0x50]
    r9 = v8666;

    // 0x1805b0f40: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8229;

    // 0x1805b0f47: sub rdx, rax
    rdx = t297;

    // 0x1805b0f54: add rcx, rdx
    rcx = t298;

    // 0x1805b0f71: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8607;

    // 0x1805b0f78: sub rdx, rax
    rdx = t299;

    // 0x1805b0f7f: mov r11, rdx
    r11 = v13145;

    // 0x1805b0f82: or r14, rdi
    r14 = v13021;

    // 0x1805b0f89: add r10, rcx
    r10 = v13118;

    // 0x1805b0f93: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8577;

    // 0x1805b0f9a: add rdx, qword ptr [rbp - 0x100]
    rdx = t300;

    // 0x1805b0fab: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8309;

    // 0x1805b0faf: add rcx, rsi
    rcx = t301;

    // 0x1805b0fb2: add rcx, rax
    rcx = t302;

    // 0x1805b0fb5: sub rdx, rax
    rdx = t303;

    // 0x1805b0fb8: add r11, rcx
    r11 = v13203;

    // 0x1805b0fc6: add rdx, rcx
    rdx = v13203;

    // 0x1805b0fd0: mov rax, qword ptr [rbp - 0xc0]
    rax = v8626;

    // 0x1805b0fd7: sub rax, rsi
    rax = t304;

    // 0x1805b0fe2: add rax, r8
    rax = v13009;

    // 0x1805b0ff9: mov rdx, qword ptr [rbp - 0x108]
    rdx = v8311;

    // 0x1805b1000: sub rdx, rax
    rdx = t305;

    // 0x1805b100d: add rcx, rdx
    rcx = t306;

    // 0x1805b1021: add rdx, rcx
    rdx = v13336;

    // 0x1805b1028: mov r15, qword ptr [rbp - 0x88]
    r15 = v10616;

    // 0x1805b105d: mov rdx, r15
    rdx = v13367;

    // 0x1805b106a: mov rax, r15
    rax = v13367;

    // 0x1805b109e: mov r9, r15
    r9 = v13367;

    // 0x1805b10aa: mov r10, r15
    r10 = v13367;

    // 0x1805b111a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v11470;

    // 0x1805b111e: mov r13, qword ptr [rbp - 0x68]
    r13 = v11725;

    // 0x1805b1151: btr rsi, 0x3f
    rsi = v13695;

    // 0x1805b1156: or rsi, rax
    rsi = v13837;

    // 0x1805b1159: mov r13, qword ptr [rbp - 0x50]
    r13 = v8666;

    // 0x1805b1197: mov rdi, rsi
    rdi = v13910;

    // 0x1805b11c0: mov r14, rsi
    r14 = v13910;

    // 0x1805b120f: mov rbx, qword ptr [rbp - 0x118]
    rbx = v8045;

    // 0x1805b1216: mov r12, qword ptr [rbp - 0x38]
    r12 = v12990;

    // 0x1805b121d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v12838;

    // 0x1805b1228: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v13219;

    // 0x1805b1233: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v13066;

    // 0x1805b1241: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v13162;

    // 0x1805b124f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v13242;

    // 0x1805b125d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v13286;

    // 0x1805b126b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v13348;

    // 0x1805b12aa: mov r9, qword ptr [rbp - 0x110]
    r9 = v8324;

    // 0x1805b12b8: mov rdx, rax
    rdx = v14284;

    // 0x1805b12bb: mov r10, qword ptr [rbp - 0x10]
    r10 = v12247;

    // 0x1805b12c6: add rcx, rdx
    rcx = v14269;

    // 0x1805b12c9: sub r9, rdx
    r9 = v14300;

    // 0x1805b12cc: sub rax, rdx
    rax = v14284;

    // 0x1805b12cf: mov rdx, r9
    rdx = v14316;

    // 0x1805b12d2: mov r11, qword ptr [rbp - 0x58]
    r11 = v12294;

    // 0x1805b12da: add rcx, rdx
    rcx = v14308;

    // 0x1805b12dd: sub rax, rdx
    rax = v14324;

    // 0x1805b12e0: sub r9, rdx
    r9 = v14316;

    // 0x1805b12ed: mov rdx, rsi
    rdx = v14364;

    // 0x1805b12f0: mov rdi, qword ptr [rbp - 0x80]
    rdi = v11740;

    // 0x1805b12fb: add rdx, rdi
    rdx = v14368;

    // 0x1805b12fe: mov r8, qword ptr [rbp - 0x98]
    r8 = v12204;

    // 0x1805b1319: add rdi, rdx
    rdi = v14382;

    // 0x1805b131c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v12386;

    // 0x1805b1330: mov rdx, qword ptr [rbp - 0x48]
    rdx = v12368;

    // 0x1805b1338: mov r15, qword ptr [rbp - 0x90]
    r15 = v12640;

    // 0x1805b133f: or rdx, r15
    rdx = v14448;

    // 0x1805b1346: add rcx, rax
    rcx = v14340;

    // 0x1805b1349: sub r9, rax
    r9 = v14356;

    // 0x1805b134c: mov r14, qword ptr [rbp - 0x18]
    r14 = v12777;

    // 0x1805b1354: add r9, rcx
    r9 = v14461;

    // 0x1805b136b: mov r9, qword ptr [rbp - 0x120]
    r9 = v8326;

    // 0x1805b1372: sub r9, rax
    r9 = t307;

    // 0x1805b137f: add rcx, r9
    rcx = t308;

    // 0x1805b1394: add r9, rcx
    r9 = v14537;

    // 0x1805b139e: lea rax, [rdi + r8]
    rax = v14414;

    // 0x1805b13a9: mov rcx, qword ptr [rbp - 8]
    rcx = v12906;

    // 0x1805b13b0: sub rcx, r8
    rcx = v14580;

    // 0x1805b13b3: sub rcx, rsi
    rcx = v14588;

    // 0x1805b13b6: mov rdi, rcx
    rdi = v14596;

    // 0x1805b13cd: add rax, rsi
    rax = v14616;

    // 0x1805b13e1: add rsi, rcx
    rsi = v14634;

    // 0x1805b13eb: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11903;

    // 0x1805b13ef: or rcx, r10
    rcx = v14294;

    // 0x1805b1415: add rcx, qword ptr [rbp - 0x128]
    rcx = v8203;

    // 0x1805b1426: add rsi, rdi
    rsi = v14702;

    // 0x1805b142d: sub rdi, rsi
    rdi = v14686;

    // 0x1805b1430: add rax, rdi
    rax = v14674;

    // 0x1805b1437: sub rdi, rax
    rdi = v14716;

    // 0x1805b1444: add rdx, rdi
    rdx = v14744;

    // 0x1805b144b: add rsi, rcx
    rsi = v14694;

    // 0x1805b144e: add rsi, rax
    rsi = v14758;

    // 0x1805b1451: add rsi, rdx
    rsi = v14766;

    // 0x1805b1464: mov r12, rbx
    r12 = v14105;

    // 0x1805b146e: pop rbp
    rbp = v7363;

    // 0x1803aafe3: mov rsp, r12
    rsp = v14800;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7307;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14120;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14133;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14146;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7395;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v14159;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7333;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7421;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14172;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v14185;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7349;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v14198;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14483;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v14545;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7389;

    // 0x1803aaff3: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t309;
    *(uint8_t*)0x7fff001fee4e = t310;
    *(uint8_t*)0x7fff001fee4d = t311;
    *(uint8_t*)0x7fff001fee4c = t312;
    *(uint8_t*)0x7fff001fee4b = t313;
    *(uint8_t*)0x7fff001fee4a = t314;
    *(uint8_t*)0x7fff001fee49 = t315;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t316;
    *(uint8_t*)0x7fff001fee7e = t317;
    *(uint8_t*)0x7fff001fee7d = t318;
    *(uint8_t*)0x7fff001fee7c = t319;
    *(uint8_t*)0x7fff001fee7b = t320;
    *(uint8_t*)0x7fff001fee7a = t321;
    *(uint8_t*)0x7fff001fee79 = t322;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t323;
    *(uint8_t*)0x7fff001fee26 = t324;
    *(uint8_t*)0x7fff001fee25 = t325;
    *(uint8_t*)0x7fff001fee24 = t326;
    *(uint8_t*)0x7fff001fee23 = t327;
    *(uint8_t*)0x7fff001fee22 = t328;
    *(uint8_t*)0x7fff001fee21 = t329;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t330;
    *(uint8_t*)0x7fff001feebe = t331;
    *(uint8_t*)0x7fff001feebd = t332;
    *(uint8_t*)0x7fff001feebc = t333;
    *(uint8_t*)0x7fff001feebb = t334;
    *(uint8_t*)0x7fff001feeba = t335;
    *(uint8_t*)0x7fff001feeb9 = t336;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t337;
    *(uint8_t*)0x7fff001feec6 = t338;
    *(uint8_t*)0x7fff001feec5 = t339;
    *(uint8_t*)0x7fff001feec4 = t340;
    *(uint8_t*)0x7fff001feec3 = t341;
    *(uint8_t*)0x7fff001feec2 = t342;
    *(uint8_t*)0x7fff001feec1 = t343;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t344;
    *(uint8_t*)0x7fff001feee6 = t345;
    *(uint8_t*)0x7fff001feee5 = t346;
    *(uint8_t*)0x7fff001feee4 = t347;
    *(uint8_t*)0x7fff001feee3 = t348;
    *(uint8_t*)0x7fff001feee2 = t349;
    *(uint8_t*)0x7fff001feee1 = t350;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t351;
    *(uint8_t*)0x7fff001feefe = t352;
    *(uint8_t*)0x7fff001feefd = t353;
    *(uint8_t*)0x7fff001feefc = t354;
    *(uint8_t*)0x7fff001feefb = t355;
    *(uint8_t*)0x7fff001feefa = t356;
    *(uint8_t*)0x7fff001feef9 = t357;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t358;
    *(uint8_t*)0x7fff001fef0e = t359;
    *(uint8_t*)0x7fff001fef0d = t360;
    *(uint8_t*)0x7fff001fef0c = t361;
    *(uint8_t*)0x7fff001fef0b = t362;
    *(uint8_t*)0x7fff001fef0a = t363;
    *(uint8_t*)0x7fff001fef09 = t364;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t365;
    *(uint8_t*)0x7fff001fef36 = t366;
    *(uint8_t*)0x7fff001fef35 = t367;
    *(uint8_t*)0x7fff001fef34 = t368;
    *(uint8_t*)0x7fff001fef33 = t369;
    *(uint8_t*)0x7fff001fef32 = t370;
    *(uint8_t*)0x7fff001fef31 = t371;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t372;
    *(uint8_t*)0x7fff001fef66 = t373;
    *(uint8_t*)0x7fff001fef65 = t374;
    *(uint8_t*)0x7fff001fef64 = t375;
    *(uint8_t*)0x7fff001fef63 = t376;
    *(uint8_t*)0x7fff001fef62 = t377;
    *(uint8_t*)0x7fff001fef61 = t378;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t379;
    *(uint8_t*)0x7fff001fef7e = t380;
    *(uint8_t*)0x7fff001fef7d = t381;
    *(uint8_t*)0x7fff001fef7c = t382;
    *(uint8_t*)0x7fff001fef7b = t383;
    *(uint8_t*)0x7fff001fef7a = t384;
    *(uint8_t*)0x7fff001fef79 = t385;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t386;
    *(uint8_t*)0x7fff001fefbe = t387;
    *(uint8_t*)0x7fff001fefbd = t388;
    *(uint8_t*)0x7fff001fefbc = t389;
    *(uint8_t*)0x7fff001fefbb = t390;
    *(uint8_t*)0x7fff001fefba = t391;
    *(uint8_t*)0x7fff001fefb9 = t392;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803ecfb5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181636f09: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181636f1a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181105dae: push rbp
    *(uint8_t*)0x7fff001fee37 = t386;
    *(uint8_t*)0x7fff001fee36 = t387;
    *(uint8_t*)0x7fff001fee35 = t388;
    *(uint8_t*)0x7fff001fee34 = t389;
    *(uint8_t*)0x7fff001fee33 = t390;
    *(uint8_t*)0x7fff001fee32 = t391;
    *(uint8_t*)0x7fff001fee31 = t392;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181105dbd: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x181105df0: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfe32b129d8230e99;

    // 0x181105e03: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xfe32b129d8230e9a;

    // 0x181105e09: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2851;

    // 0x181105e3d: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xa5d98bc015822222;

    // 0x181105e56: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x181105e78: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v2977;

    // 0x181105ea8: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t393;
    *(uint8_t*)0x7fff001fed66 = t394;
    *(uint8_t*)0x7fff001fed65 = t395;
    *(uint8_t*)0x7fff001fed64 = t396;
    *(uint8_t*)0x7fff001fed63 = t397;
    *(uint8_t*)0x7fff001fed62 = t398;
    *(uint8_t*)0x7fff001fed61 = t399;
    *(uint64_t*)0x7fff001fed60 = v3037;

    // 0x181105ebb: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t400;
    *(uint8_t*)0x7fff001fecfe = t401;
    *(uint8_t*)0x7fff001fecfd = t402;
    *(uint8_t*)0x7fff001fecfc = t403;
    *(uint8_t*)0x7fff001fecfb = t404;
    *(uint8_t*)0x7fff001fecfa = t405;
    *(uint8_t*)0x7fff001fecf9 = t406;
    *(uint64_t*)0x7fff001fecf8 = v3062;

    // 0x181105ec7: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v3075;

    // 0x181105ed3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t407;
    *(uint8_t*)0x7fff001fee06 = t408;
    *(uint8_t*)0x7fff001fee05 = t409;
    *(uint8_t*)0x7fff001fee04 = t410;
    *(uint8_t*)0x7fff001fee03 = t411;
    *(uint8_t*)0x7fff001fee02 = t412;
    *(uint8_t*)0x7fff001fee01 = t413;
    *(uint64_t*)0x7fff001fee00 = v3088;

    // 0x181105edf: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t414;
    *(uint8_t*)0x7fff001fedc6 = t415;
    *(uint8_t*)0x7fff001fedc5 = t416;
    *(uint8_t*)0x7fff001fedc4 = t417;
    *(uint8_t*)0x7fff001fedc3 = t418;
    *(uint8_t*)0x7fff001fedc2 = t419;
    *(uint8_t*)0x7fff001fedc1 = t420;
    *(uint64_t*)0x7fff001fedc0 = v3101;

    // 0x181105eeb: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t421;
    *(uint8_t*)0x7fff001fed06 = t422;
    *(uint8_t*)0x7fff001fed05 = t423;
    *(uint8_t*)0x7fff001fed04 = t424;
    *(uint8_t*)0x7fff001fed03 = t425;
    *(uint8_t*)0x7fff001fed02 = t426;
    *(uint8_t*)0x7fff001fed01 = t427;
    *(uint64_t*)0x7fff001fed00 = v3114;

    // 0x181105efa: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v3127;

    // 0x181105f09: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t428;
    *(uint8_t*)0x7fff001fecee = t429;
    *(uint8_t*)0x7fff001feced = t430;
    *(uint8_t*)0x7fff001fecec = t431;
    *(uint8_t*)0x7fff001feceb = t432;
    *(uint8_t*)0x7fff001fecea = t433;
    *(uint8_t*)0x7fff001fece9 = t434;
    *(uint64_t*)0x7fff001fece8 = v3140;

    // 0x181105f18: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t435;
    *(uint8_t*)0x7fff001fece6 = t436;
    *(uint8_t*)0x7fff001fece5 = t437;
    *(uint8_t*)0x7fff001fece4 = t438;
    *(uint8_t*)0x7fff001fece3 = t439;
    *(uint8_t*)0x7fff001fece2 = t440;
    *(uint8_t*)0x7fff001fece1 = t441;
    *(uint64_t*)0x7fff001fece0 = v3153;

    // 0x181105f31: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x2bf = 0x0;
    *(uint8_t*)0x2be = 0x0;
    *(uint8_t*)0x2bd = 0x0;
    *(uint8_t*)0x2bc = 0x0;
    *(uint8_t*)0x2bb = 0x0;
    *(uint8_t*)0x2ba = 0x0;
    *(uint8_t*)0x2b9 = 0x0;
    *(uint64_t*)0x2b8 = v3054;

    // 0x181106010: mov qword ptr [rbp - 0x110], rbx
    *(uint64_t*)0x7fff001fed20 = v3380;

    // 0x181106024: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v3400;

    // 0x18110602e: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t442;
    *(uint8_t*)0x7fff001fed2e = t443;
    *(uint8_t*)0x7fff001fed2d = t444;
    *(uint8_t*)0x7fff001fed2c = t445;
    *(uint8_t*)0x7fff001fed2b = t446;
    *(uint8_t*)0x7fff001fed2a = t447;
    *(uint8_t*)0x7fff001fed29 = t448;
    *(uint64_t*)0x7fff001fed28 = v3419;

    // 0x181106035: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2917;

    // 0x18110605a: lea eax, [rbx + r13]
    *(bytes<0>*)<sym> = t449;

    // 0x181106064: and eax, r15d
    *(bytes<0>*)<sym> = t450;

    // 0x18110606a: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t451;
    *(uint8_t*)0x7fff001fed1e = t452;
    *(uint8_t*)0x7fff001fed1d = t453;
    *(uint8_t*)0x7fff001fed1c = t454;
    *(uint8_t*)0x7fff001fed1b = t455;
    *(uint8_t*)0x7fff001fed1a = t456;
    *(uint8_t*)0x7fff001fed19 = t457;
    *(uint64_t*)0x7fff001fed18 = v2807;

    // 0x181106075: mov qword ptr [rbp - 0x128], r12
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x18110607f: cmp eax, ebx
    *(bytes<0>*)<sym> = t458;

    // 0x181106085: add r15d, r12d
    *(bytes<0>*)<sym> = t459;

    // 0x18110609c: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = t460;

    // 0x1811060a7: and r13d, r12d
    *(bytes<0>*)<sym> = t461;

    // 0x1811060aa: add r13d, ebx
    *(bytes<0>*)<sym> = t462;

    // 0x1811060ce: cmp r11, rbx
    *(bytes<0>*)<sym> = 0xcec4ece3fab7c7fc;

    // 0x1811060dc: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3644;

    // 0x1811060e7: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v3657;

    // 0x1811060f2: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3670;

    // 0x1811060fa: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3683;

    // 0x181106102: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v3696;

    // 0x18110610d: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v3709;

    // 0x181106118: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3722;

    // 0x181106129: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t463;
    *(uint8_t*)0x7fff001fedf6 = t464;
    *(uint8_t*)0x7fff001fedf5 = t465;
    *(uint8_t*)0x7fff001fedf4 = t466;
    *(uint8_t*)0x7fff001fedf3 = t467;
    *(uint8_t*)0x7fff001fedf2 = t468;
    *(uint8_t*)0x7fff001fedf1 = t469;
    *(uint64_t*)0x7fff001fedf0 = v3630;

    // 0x181106137: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t470;
    *(uint8_t*)0x7fff001fedfe = t471;
    *(uint8_t*)0x7fff001fedfd = t472;
    *(uint8_t*)0x7fff001fedfc = t473;
    *(uint8_t*)0x7fff001fedfb = t474;
    *(uint8_t*)0x7fff001fedfa = t475;
    *(uint8_t*)0x7fff001fedf9 = t476;
    *(uint64_t*)0x7fff001fedf8 = v3767;

    // 0x18110623e: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v4067;

    // 0x181106248: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t477;
    *(uint8_t*)0x7fff001fed5e = t478;
    *(uint8_t*)0x7fff001fed5d = t479;
    *(uint8_t*)0x7fff001fed5c = t480;
    *(uint8_t*)0x7fff001fed5b = t481;
    *(uint8_t*)0x7fff001fed5a = t482;
    *(uint8_t*)0x7fff001fed59 = t483;
    *(uint64_t*)0x7fff001fed58 = v4082;

    // 0x1811062a1: cmp rbx, rcx
    *(bytes<0>*)<sym> = t484;

    // 0x1811062d0: and eax, r8d
    *(bytes<0>*)<sym> = t485;

    // 0x1811062d3: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t486;
    *(uint8_t*)0x7fff001fed6e = t487;
    *(uint8_t*)0x7fff001fed6d = t488;
    *(uint8_t*)0x7fff001fed6c = t489;
    *(uint8_t*)0x7fff001fed6b = t490;
    *(uint8_t*)0x7fff001fed6a = t491;
    *(uint8_t*)0x7fff001fed69 = t492;
    *(uint64_t*)0x7fff001fed68 = v4246;

    // 0x181106345: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t493;
    *(uint8_t*)0x7fff001fed7e = t494;
    *(uint8_t*)0x7fff001fed7d = t495;
    *(uint8_t*)0x7fff001fed7c = t496;
    *(uint8_t*)0x7fff001fed7b = t497;
    *(uint8_t*)0x7fff001fed7a = t498;
    *(uint8_t*)0x7fff001fed79 = t499;
    *(uint64_t*)0x7fff001fed78 = v4375;

    // 0x18110638b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t500;
    *(uint8_t*)0x7fff001fed86 = t501;
    *(uint8_t*)0x7fff001fed85 = t502;
    *(uint8_t*)0x7fff001fed84 = t503;
    *(uint8_t*)0x7fff001fed83 = t504;
    *(uint8_t*)0x7fff001fed82 = t505;
    *(uint8_t*)0x7fff001fed81 = t506;
    *(uint64_t*)0x7fff001fed80 = v4455;

    // 0x1811063ac: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t507;
    *(uint8_t*)0x7fff001fed8e = t508;
    *(uint8_t*)0x7fff001fed8d = t509;
    *(uint8_t*)0x7fff001fed8c = t510;
    *(uint8_t*)0x7fff001fed8b = t511;
    *(uint8_t*)0x7fff001fed8a = t512;
    *(uint8_t*)0x7fff001fed89 = t513;
    *(uint64_t*)0x7fff001fed88 = v4495;

    // 0x1811063c9: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4536;

    // 0x181106416: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4635;

    // 0x181106424: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t514;
    *(uint8_t*)0x7fff001fed76 = t515;
    *(uint8_t*)0x7fff001fed75 = t516;
    *(uint8_t*)0x7fff001fed74 = t517;
    *(uint8_t*)0x7fff001fed73 = t518;
    *(uint8_t*)0x7fff001fed72 = t519;
    *(uint8_t*)0x7fff001fed71 = t520;
    *(uint64_t*)0x7fff001fed70 = v4664;

    // 0x1811064f9: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v2809;

    // 0x181106513: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4943;

    // 0x18110655f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4eb33cf037bce767;

    // 0x181106594: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v5095;

    // 0x1811065a2: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v5126;

    // 0x181106690: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v5396;

    // 0x1811066dd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x9372ff6e2fcc869e;

    // 0x1811066f1: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5505;

    // 0x181106724: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v5576;

    // 0x181106755: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t521;
    *(uint8_t*)0x7fff001fedb6 = t522;
    *(uint8_t*)0x7fff001fedb5 = t523;
    *(uint8_t*)0x7fff001fedb4 = t524;
    *(uint8_t*)0x7fff001fedb3 = t525;
    *(uint8_t*)0x7fff001fedb2 = t526;
    *(uint8_t*)0x7fff001fedb1 = t527;
    *(uint64_t*)0x7fff001fedb0 = v5658;

    // 0x18110675c: mov eax, r12d
    *(bytes<0>*)<sym> = t528;

    // 0x181106766: and eax, r13d
    *(bytes<0>*)<sym> = t529;

    // 0x181106769: add eax, eax
    *(bytes<0>*)<sym> = t530;

    // 0x18110676b: lea esi, [r12 + r13]
    *(bytes<0>*)<sym> = t531;

    // 0x181106772: sub esi, eax
    *(bytes<0>*)<sym> = t532;

    // 0x181106782: and ecx, edx
    *(bytes<0>*)<sym> = t533;

    // 0x181106784: mov edi, r12d
    *(bytes<0>*)<sym> = t528;

    // 0x18110678c: and edi, eax
    *(bytes<0>*)<sym> = t534;

    // 0x18110678e: and r10d, eax
    *(bytes<0>*)<sym> = t535;

    // 0x181106791: and esi, eax
    *(bytes<0>*)<sym> = t536;

    // 0x1811067a1: mov r11d, r9d
    *(bytes<0>*)<sym> = t537;

    // 0x1811067a4: and r11d, eax
    *(bytes<0>*)<sym> = t538;

    // 0x1811067ad: add r9d, edx
    *(bytes<0>*)<sym> = t539;

    // 0x1811067b3: cmp edi, r10d
    *(bytes<0>*)<sym> = t540;

    // 0x1811067bc: cmp esi, r10d
    *(bytes<0>*)<sym> = t541;

    // 0x1811067c2: add r9d, r8d
    *(bytes<0>*)<sym> = t542;

    // 0x1811067c8: and r15d, r14d
    *(bytes<0>*)<sym> = t543;

    // 0x1811067cb: sub r9d, ecx
    *(bytes<0>*)<sym> = t544;

    // 0x1811067ce: sub r9d, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x1811067d1: and r14d, r9d
    *(bytes<0>*)<sym> = t546;

    // 0x1811067e9: and edi, r9d
    *(bytes<0>*)<sym> = t547;

    // 0x1811067fc: cmp r11d, r15d
    *(bytes<0>*)<sym> = t548;

    // 0x181106802: add edx, r8d
    *(bytes<0>*)<sym> = t549;

    // 0x181106808: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t550;

    // 0x181106812: and r11d, r8d
    *(bytes<0>*)<sym> = t551;

    // 0x181106815: or r11d, eax
    *(bytes<0>*)<sym> = t552;

    // 0x18110681a: cmp r14d, r15d
    *(bytes<0>*)<sym> = t553;

    // 0x181106837: add ecx, ebx
    *(bytes<0>*)<sym> = t554;

    // 0x181106839: neg ecx
    *(bytes<0>*)<sym> = t555;

    // 0x18110683d: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t556;

    // 0x181106846: and edx, ebx
    *(bytes<0>*)<sym> = t557;

    // 0x181106848: or edx, eax
    *(bytes<0>*)<sym> = t558;

    // 0x18110684a: add edx, edi
    *(bytes<0>*)<sym> = t559;

    // 0x18110684c: add r9d, r10d
    *(bytes<0>*)<sym> = t560;

    // 0x18110684f: add r9d, r11d
    *(bytes<0>*)<sym> = t561;

    // 0x181106852: sub r9d, edx
    *(bytes<0>*)<sym> = t562;

    // 0x181106872: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6150;

    // 0x18110688e: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v6183;

    // 0x1811068bb: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t563;
    *(uint8_t*)0x7fff001fedee = t564;
    *(uint8_t*)0x7fff001feded = t565;
    *(uint8_t*)0x7fff001fedec = t566;
    *(uint8_t*)0x7fff001fedeb = t567;
    *(uint8_t*)0x7fff001fedea = t568;
    *(uint8_t*)0x7fff001fede9 = t569;
    *(uint64_t*)0x7fff001fede8 = v6263;

    // 0x181106912: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6397;

    // 0x1811069f1: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t570;
    *(uint8_t*)0x7fff001fee1e = t571;
    *(uint8_t*)0x7fff001fee1d = t572;
    *(uint8_t*)0x7fff001fee1c = t573;
    *(uint8_t*)0x7fff001fee1b = t574;
    *(uint8_t*)0x7fff001fee1a = t575;
    *(uint8_t*)0x7fff001fee19 = t576;
    *(uint64_t*)0x7fff001fee18 = v6651;

    // 0x1811069fc: mov qword ptr [rbx], r10
    *(uint8_t*)0x7fff001fee47 = t570;
    *(uint8_t*)0x7fff001fee46 = t571;
    *(uint8_t*)0x7fff001fee45 = t572;
    *(uint8_t*)0x7fff001fee44 = t573;
    *(uint8_t*)0x7fff001fee43 = t574;
    *(uint8_t*)0x7fff001fee42 = t575;
    *(uint8_t*)0x7fff001fee41 = t576;
    *(uint64_t*)0x7fff001fee40 = v6651;

    // 0x181106a03: mov qword ptr [rbx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t577;
    *(uint8_t*)0x7fff001fee4e = t578;
    *(uint8_t*)0x7fff001fee4d = t579;
    *(uint8_t*)0x7fff001fee4c = t580;
    *(uint8_t*)0x7fff001fee4b = t581;
    *(uint8_t*)0x7fff001fee4a = t582;
    *(uint8_t*)0x7fff001fee49 = t583;
    *(uint64_t*)0x7fff001fee48 = v6677;

    // 0x181106a07: mov qword ptr [rbx + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t584;
    *(uint8_t*)0x7fff001fee7e = t585;
    *(uint8_t*)0x7fff001fee7d = t586;
    *(uint8_t*)0x7fff001fee7c = t587;
    *(uint8_t*)0x7fff001fee7b = t588;
    *(uint8_t*)0x7fff001fee7a = t589;
    *(uint8_t*)0x7fff001fee79 = t590;
    *(uint64_t*)0x7fff001fee78 = v6527;

    // 0x181106a0f: mov qword ptr [rbx + 0x78], r10
    *(uint64_t*)0x7fff001feeb8 = v6701;

    // 0x181106a13: mov qword ptr [rbx + 0x80], r9
    *(uint64_t*)0x7fff001feec0 = v6462;

    // 0x181106a1a: mov qword ptr [rbx + 0xb8], rdi
    *(uint64_t*)0x7fff001feef8 = v6519;

    // 0x181106a21: mov qword ptr [rbx + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t591;
    *(uint8_t*)0x7fff001fef36 = t592;
    *(uint8_t*)0x7fff001fef35 = t593;
    *(uint8_t*)0x7fff001fef34 = t594;
    *(uint8_t*)0x7fff001fef33 = t595;
    *(uint8_t*)0x7fff001fef32 = t596;
    *(uint8_t*)0x7fff001fef31 = t597;
    *(uint64_t*)0x7fff001fef30 = v6549;

    // 0x181106a28: mov qword ptr [rbx + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v6573;

    // 0x181106a2f: mov qword ptr [rbx + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t598;
    *(uint8_t*)0x7fff001fef66 = t599;
    *(uint8_t*)0x7fff001fef65 = t600;
    *(uint8_t*)0x7fff001fef64 = t601;
    *(uint8_t*)0x7fff001fef63 = t602;
    *(uint8_t*)0x7fff001fef62 = t603;
    *(uint8_t*)0x7fff001fef61 = t604;
    *(uint64_t*)0x7fff001fef60 = v6605;

    // 0x181106a36: mov qword ptr [rbx + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t605;
    *(uint8_t*)0x7fff001fef7e = t606;
    *(uint8_t*)0x7fff001fef7d = t607;
    *(uint8_t*)0x7fff001fef7c = t608;
    *(uint8_t*)0x7fff001fef7b = t609;
    *(uint8_t*)0x7fff001fef7a = t610;
    *(uint8_t*)0x7fff001fef79 = t611;
    *(uint64_t*)0x7fff001fef78 = v6623;

    // 0x181106a4c: movzx edi, cl
    *(bytes<0>*)<sym> = t612;
    *(bytes<0>*)<sym> = t613;

    // 0x181106a7f: mov qword ptr [r14 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v6845;

    // 0x181106a9e: mov qword ptr [r14 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t614;
    *(uint8_t*)0x7fff001fefbe = t615;
    *(uint8_t*)0x7fff001fefbd = t616;
    *(uint8_t*)0x7fff001fefbc = t617;
    *(uint8_t*)0x7fff001fefbb = t618;
    *(uint8_t*)0x7fff001fefba = t619;
    *(uint8_t*)0x7fff001fefb9 = t620;
    *(uint64_t*)0x7fff001fefb8 = v6876;

    // 0x181106b35: mov qword ptr [r14 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t621;
    *(uint8_t*)0x7fff001fefde = t622;
    *(uint8_t*)0x7fff001fefdd = t623;
    *(uint8_t*)0x7fff001fefdc = t624;
    *(uint8_t*)0x7fff001fefdb = t625;
    *(uint8_t*)0x7fff001fefda = t626;
    *(uint8_t*)0x7fff001fefd9 = t627;
    *(uint64_t*)0x7fff001fefd8 = v7057;

    // 0x181106b5a: mov qword ptr [r14 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = 0x73;
    *(uint8_t*)0x7fff001fefe6 = 0x39;
    *(uint8_t*)0x7fff001fefe5 = 0xf2;
    *(uint8_t*)0x7fff001fefe4 = 0xee;
    *(uint8_t*)0x7fff001fefe3 = 0xda;
    *(uint8_t*)0x7fff001fefe2 = 0xa;
    *(uint8_t*)0x7fff001fefe1 = 0x3b;
    *(uint64_t*)0x7fff001fefe0 = v7087;

    // 0x181106b90: mov qword ptr [r14 + 0x1a8], rdi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3b;
    *(uint8_t*)0x7fff001fefe9 = 0xe4;
    *(uint64_t*)0x7fff001fefe8 = v7140;

    // 0x1802925f3: cmp r8, 0xf
    *(bytes<0>*)<sym> = t628;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t629;
    *(uint8_t*)0x7fff001fee4e = t630;
    *(uint8_t*)0x7fff001fee4d = t631;
    *(uint8_t*)0x7fff001fee4c = t632;
    *(uint8_t*)0x7fff001fee4b = t633;
    *(uint8_t*)0x7fff001fee4a = t634;
    *(uint8_t*)0x7fff001fee49 = t635;
    *(uint64_t*)0x7fff001fee48 = v7307;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v7385;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7481;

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
    *(uint8_t*)0x7fff001fee7f = t636;
    *(uint8_t*)0x7fff001fee7e = t637;
    *(uint8_t*)0x7fff001fee7d = t638;
    *(uint8_t*)0x7fff001fee7c = t639;
    *(uint8_t*)0x7fff001fee7b = t640;
    *(uint8_t*)0x7fff001fee7a = t641;
    *(uint8_t*)0x7fff001fee79 = t642;
    *(uint64_t*)0x7fff001fee78 = v7313;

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
    *(uint64_t*)0x7fff001fee28 = v7495;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t643;
    *(uint8_t*)0x7fff001fee26 = t644;
    *(uint8_t*)0x7fff001fee25 = t645;
    *(uint8_t*)0x7fff001fee24 = t646;
    *(uint8_t*)0x7fff001fee23 = t647;
    *(uint8_t*)0x7fff001fee22 = t648;
    *(uint8_t*)0x7fff001fee21 = t649;
    *(uint64_t*)0x7fff001fee20 = v7341;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v7606;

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
    *(uint8_t*)0x7fff001feebf = t650;
    *(uint8_t*)0x7fff001feebe = t651;
    *(uint8_t*)0x7fff001feebd = t652;
    *(uint8_t*)0x7fff001feebc = t653;
    *(uint8_t*)0x7fff001feebb = t654;
    *(uint8_t*)0x7fff001feeba = t655;
    *(uint8_t*)0x7fff001feeb9 = t656;
    *(uint64_t*)0x7fff001feeb8 = v7411;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v7391;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7395;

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
    *(uint8_t*)0x7fff001feee7 = t657;
    *(uint8_t*)0x7fff001feee6 = t658;
    *(uint8_t*)0x7fff001feee5 = t659;
    *(uint8_t*)0x7fff001feee4 = t660;
    *(uint8_t*)0x7fff001feee3 = t661;
    *(uint8_t*)0x7fff001feee2 = t662;
    *(uint8_t*)0x7fff001feee1 = t663;
    *(uint64_t*)0x7fff001feee0 = v7329;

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
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v7333;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v7622;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7770;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x29;
    *(uint8_t*)0x7fff001fef09 = 0x26;
    *(uint64_t*)0x7fff001fef08 = v7421;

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
    *(uint8_t*)0x7fff001fef37 = t664;
    *(uint8_t*)0x7fff001fef36 = t665;
    *(uint8_t*)0x7fff001fef35 = t666;
    *(uint8_t*)0x7fff001fef34 = t667;
    *(uint8_t*)0x7fff001fef33 = t668;
    *(uint8_t*)0x7fff001fef32 = t669;
    *(uint8_t*)0x7fff001fef31 = t670;
    *(uint64_t*)0x7fff001fef30 = v7619;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v7343;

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
    *(uint8_t*)0x7fff001fef67 = t671;
    *(uint8_t*)0x7fff001fef66 = t672;
    *(uint8_t*)0x7fff001fef65 = t673;
    *(uint8_t*)0x7fff001fef64 = t674;
    *(uint8_t*)0x7fff001fef63 = t675;
    *(uint8_t*)0x7fff001fef62 = t676;
    *(uint8_t*)0x7fff001fef61 = t677;
    *(uint64_t*)0x7fff001fef60 = v7349;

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
    *(uint8_t*)0x7fff001fef7f = t678;
    *(uint8_t*)0x7fff001fef7e = t679;
    *(uint8_t*)0x7fff001fef7d = t680;
    *(uint8_t*)0x7fff001fef7c = t681;
    *(uint8_t*)0x7fff001fef7b = t682;
    *(uint8_t*)0x7fff001fef7a = t683;
    *(uint8_t*)0x7fff001fef79 = t684;
    *(uint64_t*)0x7fff001fef78 = v7353;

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
    *(uint64_t*)0x7fff001fefb0 = v7783;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t685;
    *(uint8_t*)0x7fff001fefbe = t686;
    *(uint8_t*)0x7fff001fefbd = t687;
    *(uint8_t*)0x7fff001fefbc = t688;
    *(uint8_t*)0x7fff001fefbb = t689;
    *(uint8_t*)0x7fff001fefba = t690;
    *(uint8_t*)0x7fff001fefb9 = t691;
    *(uint64_t*)0x7fff001fefb8 = v7363;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x80;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v7389;

    // 0x1803fc9b0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8049;

    // 0x181591fd5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8082;

    // 0x181591fe6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8103;

    // 0x1805aff30: push rbp
    *(uint8_t*)0x7fff001fee37 = t685;
    *(uint8_t*)0x7fff001fee36 = t686;
    *(uint8_t*)0x7fff001fee35 = t687;
    *(uint8_t*)0x7fff001fee34 = t688;
    *(uint8_t*)0x7fff001fee33 = t689;
    *(uint8_t*)0x7fff001fee32 = t690;
    *(uint8_t*)0x7fff001fee31 = t691;
    *(uint64_t*)0x7fff001fee30 = v7363;

    // 0x1805aff3f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x94;
    *(uint8_t*)0x7fff001fed5e = 0x6e;
    *(uint8_t*)0x7fff001fed5d = 0x44;
    *(uint8_t*)0x7fff001fed5c = 0x4c;
    *(uint8_t*)0x7fff001fed5b = 0xaf;
    *(uint8_t*)0x7fff001fed5a = 0x60;
    *(uint8_t*)0x7fff001fed59 = 0xef;
    *(uint64_t*)0x7fff001fed58 = v8164;

    // 0x1805aff4b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t692;
    *(uint8_t*)0x7fff001fed9e = t693;
    *(uint8_t*)0x7fff001fed9d = t694;
    *(uint8_t*)0x7fff001fed9c = t695;
    *(uint8_t*)0x7fff001fed9b = t696;
    *(uint8_t*)0x7fff001fed9a = t697;
    *(uint8_t*)0x7fff001fed99 = t698;
    *(uint64_t*)0x7fff001fed98 = v8177;

    // 0x1805aff57: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t699;
    *(uint8_t*)0x7fff001fed8e = t700;
    *(uint8_t*)0x7fff001fed8d = t701;
    *(uint8_t*)0x7fff001fed8c = t702;
    *(uint8_t*)0x7fff001fed8b = t703;
    *(uint8_t*)0x7fff001fed8a = t704;
    *(uint8_t*)0x7fff001fed89 = t705;
    *(uint64_t*)0x7fff001fed88 = v8190;

    // 0x1805aff63: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v8203;

    // 0x1805aff72: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v8216;

    // 0x1805aff81: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t706;
    *(uint8_t*)0x7fff001fed96 = t707;
    *(uint8_t*)0x7fff001fed95 = t708;
    *(uint8_t*)0x7fff001fed94 = t709;
    *(uint8_t*)0x7fff001fed93 = t710;
    *(uint8_t*)0x7fff001fed92 = t711;
    *(uint8_t*)0x7fff001fed91 = t712;
    *(uint64_t*)0x7fff001fed90 = v8229;

    // 0x1805affa4: cmp r10, rax
    *(bytes<0>*)<sym> = 0x73955977d3890afa;

    // 0x1805affc1: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v8267;

    // 0x1805affcd: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t713;
    *(uint8_t*)0x7fff001fed36 = t714;
    *(uint8_t*)0x7fff001fed35 = t715;
    *(uint8_t*)0x7fff001fed34 = t716;
    *(uint8_t*)0x7fff001fed33 = t717;
    *(uint8_t*)0x7fff001fed32 = t718;
    *(uint8_t*)0x7fff001fed31 = t719;
    *(uint64_t*)0x7fff001fed30 = v8296;

    // 0x1805affe4: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t720;
    *(uint8_t*)0x7fff001fed2e = t721;
    *(uint8_t*)0x7fff001fed2d = t722;
    *(uint8_t*)0x7fff001fed2c = t723;
    *(uint8_t*)0x7fff001fed2b = t724;
    *(uint8_t*)0x7fff001fed2a = t725;
    *(uint8_t*)0x7fff001fed29 = t726;
    *(uint64_t*)0x7fff001fed28 = v8311;

    // 0x1805afffb: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t727;
    *(uint8_t*)0x7fff001fed16 = t728;
    *(uint8_t*)0x7fff001fed15 = t729;
    *(uint8_t*)0x7fff001fed14 = t730;
    *(uint8_t*)0x7fff001fed13 = t731;
    *(uint8_t*)0x7fff001fed12 = t732;
    *(uint8_t*)0x7fff001fed11 = t733;
    *(uint64_t*)0x7fff001fed10 = v8326;

    // 0x1805b0002: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v8045;

    // 0x1805b0016: mov dword ptr [rax + r9], edx
    *(uint8_t*)0x3 = t717;
    *(uint8_t*)0x2 = t718;
    *(uint8_t*)0x1 = t719;
    *(uint8_t*)0x0 = t734;
    *(uint32_t*)0x0 = t735;

    // 0x1805b003a: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v8277;

    // 0x1805b0045: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v8242;

    // 0x1805b0065: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint8_t*)0x28 = 0x1;
    *(uint32_t*)0x28 = 0x1;

    // 0x1805b0088: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8479;

    // 0x1805b008f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t736;
    *(uint8_t*)0x7fff001fedae = t737;
    *(uint8_t*)0x7fff001fedad = t738;
    *(uint8_t*)0x7fff001fedac = t739;
    *(uint8_t*)0x7fff001fedab = t740;
    *(uint8_t*)0x7fff001fedaa = t741;
    *(uint8_t*)0x7fff001feda9 = t742;
    *(uint64_t*)0x7fff001feda8 = v8497;

    // 0x1805b00b3: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v8536;

    // 0x1805b00c4: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v8556;

    // 0x1805b00d5: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t743;
    *(uint8_t*)0x7fff001fee16 = t744;
    *(uint8_t*)0x7fff001fee15 = t745;
    *(uint8_t*)0x7fff001fee14 = t746;
    *(uint8_t*)0x7fff001fee13 = t747;
    *(uint8_t*)0x7fff001fee12 = t748;
    *(uint8_t*)0x7fff001fee11 = t749;
    *(uint64_t*)0x7fff001fee10 = v8309;

    // 0x1805b00d9: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t750;
    *(uint8_t*)0x7fff001fed7e = t751;
    *(uint8_t*)0x7fff001fed7d = t752;
    *(uint8_t*)0x7fff001fed7c = t753;
    *(uint8_t*)0x7fff001fed7b = t754;
    *(uint8_t*)0x7fff001fed7a = t755;
    *(uint8_t*)0x7fff001fed79 = t756;
    *(uint64_t*)0x7fff001fed78 = v8577;

    // 0x1805b00e3: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t757;
    *(uint8_t*)0x7fff001fed86 = t758;
    *(uint8_t*)0x7fff001fed85 = t759;
    *(uint8_t*)0x7fff001fed84 = t760;
    *(uint8_t*)0x7fff001fed83 = t761;
    *(uint8_t*)0x7fff001fed82 = t762;
    *(uint8_t*)0x7fff001fed81 = t763;
    *(uint64_t*)0x7fff001fed80 = v8607;

    // 0x1805b00ed: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v8626;

    // 0x1805b0104: cmp r10, rax
    *(bytes<0>*)<sym> = 0x478e80639d16d702;

    // 0x1805b010d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v8668;

    // 0x1805b0140: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8324;

    // 0x1805b017f: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8739;

    // 0x1805b01e5: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v8835;

    // 0x1805b0200: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x3b;
    *(uint8_t*)0x7fff001fedd6 = 0x62;
    *(uint8_t*)0x7fff001fedd5 = 0xc2;
    *(uint8_t*)0x7fff001fedd4 = 0x48;
    *(uint64_t*)0x7fff001fedd0 = v8460;

    // 0x1805b0230: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9001;

    // 0x1805b023a: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x28;
    *(uint8_t*)0x7fff001fede6 = 0x95;
    *(uint8_t*)0x7fff001fede5 = 0x7e;
    *(uint8_t*)0x7fff001fede4 = 0xf3;
    *(uint8_t*)0x7fff001fede3 = 0xd;
    *(uint8_t*)0x7fff001fede2 = 0x2c;
    *(uint8_t*)0x7fff001fede1 = 0x80;
    *(uint64_t*)0x7fff001fede0 = v8666;

    // 0x1805b026e: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t764;
    *(uint8_t*)0x7fff001fee1e = t765;
    *(uint8_t*)0x7fff001fee1d = t766;
    *(uint8_t*)0x7fff001fee1c = t767;
    *(uint8_t*)0x7fff001fee1b = t768;
    *(uint8_t*)0x7fff001fee1a = t769;
    *(uint8_t*)0x7fff001fee19 = t770;
    *(uint64_t*)0x7fff001fee18 = v9085;

    // 0x1805b02a8: mov dword ptr [r15 + r11], ebx
    *(uint8_t*)0x43 = 0x0;
    *(uint8_t*)0x42 = 0x0;
    *(uint8_t*)0x41 = 0x1;
    *(uint8_t*)0x40 = 0x0;
    *(uint32_t*)0x40 = 0x100;

    // 0x1805b02c0: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b02cd: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9201;

    // 0x1805b02fd: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t771;
    *(uint8_t*)0x7fff001fedfe = t772;
    *(uint8_t*)0x7fff001fedfd = t773;
    *(uint8_t*)0x7fff001fedfc = t774;
    *(uint8_t*)0x7fff001fedfb = t775;
    *(uint8_t*)0x7fff001fedfa = t776;
    *(uint8_t*)0x7fff001fedf9 = t777;
    *(uint64_t*)0x7fff001fedf8 = v9257;

    // 0x1805b0332: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v9330;

    // 0x1805b042f: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b04ef: mov dword ptr [rcx + rsi], edx
    *(uint8_t*)0x7fff001fed53 = 0x2;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x1;
    *(uint32_t*)0x7fff001fed50 = 0x2000100;

    // 0x1805b0535: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x77 = 0x0;
    *(uint8_t*)0x76 = 0x0;
    *(uint8_t*)0x75 = 0x0;
    *(uint8_t*)0x74 = 0x78;
    *(uint32_t*)0x74 = 0x78;

    // 0x1805b057e: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint32_t*)0x30 = 0x0;

    // 0x1805b061a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v10191;

    // 0x1805b064d: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x30;
    *(uint8_t*)0x7fff001fed4e = 0xbe;
    *(uint8_t*)0x7fff001fed4d = 0x37;
    *(uint8_t*)0x7fff001fed4c = 0xc4;
    *(uint8_t*)0x7fff001fed4b = 0xf;
    *(uint8_t*)0x7fff001fed4a = 0x84;
    *(uint8_t*)0x7fff001fed49 = 0x58;
    *(uint64_t*)0x7fff001fed48 = v10104;

    // 0x1805b0666: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1805b06ae: mov dword ptr [rbp - 0x60], edi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x1805b0733: mov dword ptr [rsi + rdx], ecx
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint8_t*)0x38 = 0xc8;
    *(uint32_t*)0x38 = 0xc8;

    // 0x1805b0776: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10616;

    // 0x1805b08c9: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b08e0: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b0906: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b0932: cmp r11d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b0941: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b0952: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b0984: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t778;
    *(uint8_t*)0x7fff001fed46 = t779;
    *(uint8_t*)0x7fff001fed45 = t780;
    *(uint8_t*)0x7fff001fed44 = t781;
    *(uint8_t*)0x7fff001fed43 = t782;
    *(uint8_t*)0x7fff001fed42 = t783;
    *(uint8_t*)0x7fff001fed41 = t784;
    *(uint64_t*)0x7fff001fed40 = v11283;

    // 0x1805b09ae: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11345;

    // 0x1805b09c4: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v11372;

    // 0x1805b09cb: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t785;
    *(uint8_t*)0x7fff001fee1e = t786;
    *(uint8_t*)0x7fff001fee1d = t787;
    *(uint8_t*)0x7fff001fee1c = t788;
    *(uint8_t*)0x7fff001fee1b = t789;
    *(uint8_t*)0x7fff001fee1a = t790;
    *(uint8_t*)0x7fff001fee19 = t791;
    *(uint64_t*)0x7fff001fee18 = v11387;

    // 0x1805b09d6: cmp rax, rsi
    *(bytes<0>*)<sym> = t792;

    // 0x1805b09d9: adc ecx, 0
    *(bytes<0>*)<sym> = t793;

    // 0x1805b0a0b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xd1;
    *(uint8_t*)0x7fff001fedbe = 0xcc;
    *(uint8_t*)0x7fff001fedbd = 0x8a;
    *(uint8_t*)0x7fff001fedbc = 0xeb;
    *(uint8_t*)0x7fff001fedbb = 0xf4;
    *(uint8_t*)0x7fff001fedba = 0x73;
    *(uint8_t*)0x7fff001fedb9 = 0xcb;
    *(uint64_t*)0x7fff001fedb8 = v11470;

    // 0x1805b0ae4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11725;

    // 0x1805b0aeb: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x35;
    *(uint8_t*)0x7fff001fedb6 = 0xb3;
    *(uint8_t*)0x7fff001fedb5 = 0x25;
    *(uint8_t*)0x7fff001fedb4 = 0x57;
    *(uint8_t*)0x7fff001fedb3 = 0x1;
    *(uint8_t*)0x7fff001fedb2 = 0xdb;
    *(uint8_t*)0x7fff001fedb1 = 0x80;
    *(uint64_t*)0x7fff001fedb0 = v11740;

    // 0x1805b0b3d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6dfe57564129934d;

    // 0x1805b0b75: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11903;

    // 0x1805b0c78: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x2;
    *(uint8_t*)0x7fff001fed9e = 0xc;
    *(uint8_t*)0x7fff001fed9d = 0x51;
    *(uint8_t*)0x7fff001fed9c = 0xdf;
    *(uint8_t*)0x7fff001fed9b = 0x4e;
    *(uint8_t*)0x7fff001fed9a = 0x15;
    *(uint8_t*)0x7fff001fed99 = 0xaf;
    *(uint64_t*)0x7fff001fed98 = v12204;

    // 0x1805b0c9b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12247;

    // 0x1805b0cc0: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12294;

    // 0x1805b0d06: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x20;
    *(uint8_t*)0x7fff001fee06 = 0x43;
    *(uint8_t*)0x7fff001fee05 = 0xe0;
    *(uint8_t*)0x7fff001fee04 = 0xcb;
    *(uint8_t*)0x7fff001fee03 = 0x7a;
    *(uint8_t*)0x7fff001fee02 = 0x41;
    *(uint8_t*)0x7fff001fee01 = 0x88;
    *(uint64_t*)0x7fff001fee00 = v12386;

    // 0x1805b0dd0: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12368;

    // 0x1805b0de9: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12640;

    // 0x1805b0e33: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7bc5b2a157a76f1a;

    // 0x1805b0e67: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12777;

    // 0x1805b0e80: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v12838;

    // 0x1805b0eb3: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x51;
    *(uint8_t*)0x7fff001fee2e = 0x1f;
    *(uint8_t*)0x7fff001fee2d = 0xc9;
    *(uint8_t*)0x7fff001fee2c = 0xb9;
    *(uint8_t*)0x7fff001fee2b = 0x72;
    *(uint8_t*)0x7fff001fee2a = 0xf3;
    *(uint8_t*)0x7fff001fee29 = 0xde;
    *(uint64_t*)0x7fff001fee28 = v12906;

    // 0x1805b0eee: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x87;
    *(uint8_t*)0x7fff001fedfe = 0x9d;
    *(uint8_t*)0x7fff001fedfd = 0xc3;
    *(uint8_t*)0x7fff001fedfc = 0x2d;
    *(uint8_t*)0x7fff001fedfb = 0xfb;
    *(uint8_t*)0x7fff001fedfa = 0x72;
    *(uint8_t*)0x7fff001fedf9 = 0x43;
    *(uint64_t*)0x7fff001fedf8 = v12990;

    // 0x1805b0f28: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t794;
    *(uint8_t*)0x7fff001fed6e = t795;
    *(uint8_t*)0x7fff001fed6d = t796;
    *(uint8_t*)0x7fff001fed6c = t797;
    *(uint8_t*)0x7fff001fed6b = t798;
    *(uint8_t*)0x7fff001fed6a = t799;
    *(uint8_t*)0x7fff001fed69 = t800;
    *(uint64_t*)0x7fff001fed68 = v13066;

    // 0x1805b0f8c: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x47;
    *(uint8_t*)0x7fff001fed96 = 0x51;
    *(uint8_t*)0x7fff001fed95 = 0x56;
    *(uint8_t*)0x7fff001fed94 = 0x45;
    *(uint8_t*)0x7fff001fed93 = 0xae;
    *(uint8_t*)0x7fff001fed92 = 0x8e;
    *(uint8_t*)0x7fff001fed91 = 0x82;
    *(uint64_t*)0x7fff001fed90 = v13162;

    // 0x1805b0fbb: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t801;
    *(uint8_t*)0x7fff001fed86 = t802;
    *(uint8_t*)0x7fff001fed85 = t803;
    *(uint8_t*)0x7fff001fed84 = t804;
    *(uint8_t*)0x7fff001fed83 = t805;
    *(uint8_t*)0x7fff001fed82 = t806;
    *(uint8_t*)0x7fff001fed81 = t807;
    *(uint64_t*)0x7fff001fed80 = v13219;

    // 0x1805b0fc9: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t808;
    *(uint8_t*)0x7fff001fed7e = t809;
    *(uint8_t*)0x7fff001fed7d = t810;
    *(uint8_t*)0x7fff001fed7c = t811;
    *(uint8_t*)0x7fff001fed7b = t812;
    *(uint8_t*)0x7fff001fed7a = t813;
    *(uint8_t*)0x7fff001fed79 = t814;
    *(uint64_t*)0x7fff001fed78 = v13242;

    // 0x1805b0fde: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13151;

    // 0x1805b0fe5: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t815;
    *(uint8_t*)0x7fff001fed76 = t816;
    *(uint8_t*)0x7fff001fed75 = t817;
    *(uint8_t*)0x7fff001fed74 = t818;
    *(uint8_t*)0x7fff001fed73 = t819;
    *(uint8_t*)0x7fff001fed72 = t820;
    *(uint8_t*)0x7fff001fed71 = t821;
    *(uint64_t*)0x7fff001fed70 = v13286;

    // 0x1805b1024: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x23;
    *(uint8_t*)0x7fff001fee16 = 0x84;
    *(uint8_t*)0x7fff001fee15 = 0x7e;
    *(uint8_t*)0x7fff001fee14 = 0xd;
    *(uint8_t*)0x7fff001fee13 = 0x32;
    *(uint8_t*)0x7fff001fee12 = 0xa8;
    *(uint8_t*)0x7fff001fee11 = 0xf9;
    *(uint64_t*)0x7fff001fee10 = v13348;

    // 0x1805b1079: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b107f: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x8f994;

    // 0x1805b10c3: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b10d9: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x106995;

    // 0x1805b110d: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xfff71ee1;

    // 0x1805b1122: mov qword ptr [r13 + r14], rdx
    *(uint8_t*)0x7fff001fed67 = 0xd1;
    *(uint8_t*)0x7fff001fed66 = 0xcc;
    *(uint8_t*)0x7fff001fed65 = 0x8a;
    *(uint8_t*)0x7fff001fed64 = 0xeb;
    *(uint8_t*)0x7fff001fed63 = 0xf4;
    *(uint8_t*)0x7fff001fed62 = 0x73;
    *(uint8_t*)0x7fff001fed61 = 0xcb;
    *(uint64_t*)0x7fff001fed60 = v13735;

    // 0x1805b1135: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b1140: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b11a1: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xfffe0464;

    // 0x1805b11c9: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x13e3ee;

    // 0x1805b11db: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xfff3e3ee;

    // 0x1805b120c: cmp r12d, edx
    *(bytes<0>*)<sym> = 0xffffd7f9;

    // 0x1805b121a: mov qword ptr [rbx], r12
    *(uint8_t*)0x7fff001fee47 = 0x87;
    *(uint8_t*)0x7fff001fee46 = 0x9d;
    *(uint8_t*)0x7fff001fee45 = 0xc3;
    *(uint8_t*)0x7fff001fee44 = 0x2d;
    *(uint8_t*)0x7fff001fee43 = 0xfb;
    *(uint8_t*)0x7fff001fee42 = 0x72;
    *(uint8_t*)0x7fff001fee41 = 0x43;
    *(uint64_t*)0x7fff001fee40 = v14107;

    // 0x1805b1224: mov qword ptr [rbx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v14120;

    // 0x1805b122f: mov qword ptr [rbx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t822;
    *(uint8_t*)0x7fff001feebe = t823;
    *(uint8_t*)0x7fff001feebd = t824;
    *(uint8_t*)0x7fff001feebc = t825;
    *(uint8_t*)0x7fff001feebb = t826;
    *(uint8_t*)0x7fff001feeba = t827;
    *(uint8_t*)0x7fff001feeb9 = t828;
    *(uint64_t*)0x7fff001feeb8 = v14133;

    // 0x1805b123a: mov qword ptr [rbx + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t829;
    *(uint8_t*)0x7fff001feec6 = t830;
    *(uint8_t*)0x7fff001feec5 = t831;
    *(uint8_t*)0x7fff001feec4 = t832;
    *(uint8_t*)0x7fff001feec3 = t833;
    *(uint8_t*)0x7fff001feec2 = t834;
    *(uint8_t*)0x7fff001feec1 = t835;
    *(uint64_t*)0x7fff001feec0 = v14146;

    // 0x1805b1248: mov qword ptr [rbx + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = 0x47;
    *(uint8_t*)0x7fff001feee6 = 0x51;
    *(uint8_t*)0x7fff001feee5 = 0x56;
    *(uint8_t*)0x7fff001feee4 = 0x45;
    *(uint8_t*)0x7fff001feee3 = 0xae;
    *(uint8_t*)0x7fff001feee2 = 0x8e;
    *(uint8_t*)0x7fff001feee1 = 0x82;
    *(uint64_t*)0x7fff001feee0 = v14159;

    // 0x1805b1256: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t836;
    *(uint8_t*)0x7fff001fef36 = t837;
    *(uint8_t*)0x7fff001fef35 = t838;
    *(uint8_t*)0x7fff001fef34 = t839;
    *(uint8_t*)0x7fff001fef33 = t840;
    *(uint8_t*)0x7fff001fef32 = t841;
    *(uint8_t*)0x7fff001fef31 = t842;
    *(uint64_t*)0x7fff001fef30 = v14172;

    // 0x1805b1264: mov qword ptr [rbx + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t843;
    *(uint8_t*)0x7fff001fef3e = t844;
    *(uint8_t*)0x7fff001fef3d = t845;
    *(uint8_t*)0x7fff001fef3c = t846;
    *(uint8_t*)0x7fff001fef3b = t847;
    *(uint8_t*)0x7fff001fef3a = t848;
    *(uint8_t*)0x7fff001fef39 = t849;
    *(uint64_t*)0x7fff001fef38 = v14185;

    // 0x1805b126f: mov qword ptr [rbx + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = 0x23;
    *(uint8_t*)0x7fff001fef7e = 0x84;
    *(uint8_t*)0x7fff001fef7d = 0x7e;
    *(uint8_t*)0x7fff001fef7c = 0xd;
    *(uint8_t*)0x7fff001fef7b = 0x32;
    *(uint8_t*)0x7fff001fef7a = 0xa8;
    *(uint8_t*)0x7fff001fef79 = 0xf9;
    *(uint64_t*)0x7fff001fef78 = v14198;

    // 0x1805b127f: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1fd7f9;

    // 0x1805b1357: mov qword ptr [rbx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0xd7;
    *(uint8_t*)0x7fff001fefb6 = 0x95;
    *(uint8_t*)0x7fff001fefb5 = 0xf5;
    *(uint8_t*)0x7fff001fefb4 = 0x48;
    *(uint8_t*)0x7fff001fefb3 = 0x6;
    *(uint8_t*)0x7fff001fefb2 = 0xdc;
    *(uint8_t*)0x7fff001fefb1 = 0x44;
    *(uint64_t*)0x7fff001fefb0 = v14483;

    // 0x1805b1397: mov qword ptr [rbx + 0x178], r9
    *(uint8_t*)0x7fff001fefbf = 0x58;
    *(uint8_t*)0x7fff001fefbe = 0x36;
    *(uint8_t*)0x7fff001fefbd = 0x12;
    *(uint8_t*)0x7fff001fefbc = 0xcb;
    *(uint8_t*)0x7fff001fefbb = 0x89;
    *(uint8_t*)0x7fff001fefba = 0x1e;
    *(uint8_t*)0x7fff001fefb9 = 0x3f;
    *(uint64_t*)0x7fff001fefb8 = v14545;

    // 0x1805b13e4: mov qword ptr [rbx + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x4b;
    *(uint8_t*)0x7fff001fefde = 0xcb;
    *(uint8_t*)0x7fff001fefdd = 0x41;
    *(uint8_t*)0x7fff001fefdc = 0xc7;
    *(uint8_t*)0x7fff001fefdb = 0x5;
    *(uint8_t*)0x7fff001fefda = 0x4e;
    *(uint8_t*)0x7fff001fefd9 = 0x31;
    *(uint64_t*)0x7fff001fefd8 = v14646;

    // 0x1803aafe6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xaf;
    *(uint64_t*)0x7fff001fee38 = 0x1803aafeb;

    // 0x1803aaff3: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xaf;
    *(uint64_t*)0x7fff001feff8 = 0x1803aaff5;

    // 0xd795f54806dc5114: add byte ptr [rax], al
    *(uint8_t*)0xd795f54806dc4408 = 0x38;
```
