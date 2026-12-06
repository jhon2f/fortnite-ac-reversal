# Devirtualized pseudocode — chain driver_1404146e7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404146e7` |
| seed | `0xe3dd53f9ba696fe2` |
| insns_emulated | `3761` |
| expected_insns | `1098` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x36945e1732a97e3a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1049 |
| raw mem_writes | 6555 |
| stmts after lifting | 2560 |
| constant-only writes before fold | 1315 |
| constant-only writes after fold  | 1315 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 702 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x654ff8e1f8e34f7d
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x36945e1732a97e3c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3161)
    t2 = zext<?>(v3166)
    t3 = (v3174 >> 0x17)
    t4 = concat(0x0, ((v3192 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v3200)
    t6 = (v3209 << 0x17)
    t7 = (v3167 | v3211)
    t8 = (v3225 >> 0x2e)
    t9 = concat(0x0, ((v3246 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3250)
   t11 = zext<?>(v3258)
   t12 = (v3259 << 0x2e)
   t13 = (v3218 & v3274)
   t14 = (v3276 - v2826)
   t15 = (v3283 + v3267)
   t16 = (v3312 - v3299)
   t17 = (v3328 + v3320)
   t18 = (v3299 + v2826)
   t19 = zext<?>(v3678)
   t20 = zext<?>(v3681)
   t21 = zext<?>(v3691)
   t22 = zext<?>(v3694)
   t23 = zext<?>(v3702)
   t24 = zext<?>(v3705)
   t25 = zext<?>(v3714)
   t26 = (v3722 >> 0x18)
   t27 = zext<?>(v3742)
   t28 = zext<?>(v3745)
   t29 = (v3753 >> 0x18)
   t30 = concat(0x0, (((~(v3771) & ~(v3775)) == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v3779)
   t32 = zext<?>(v3788)
   t33 = zext<?>(v3791)
   t34 = zext<?>(v3807)
   t35 = zext<?>(v4000)
   t36 = (v3808 << 0x18)
   t37 = (v3715 | v4008)
   t38 = (v4022 >> 0x30)
   t39 = (v3676 >> 0x30)
   t40 = concat(extract<63:16>(v4031), ((extract<15:0>(v4031) + extract<15:0>(v4024)) + zext<?>(v4040)))
   t41 = concat(0x0, (((~(v4063) & ~(v4067)) == 1) ? 0x1 : 0x0))
   t42 = concat(0x0, ((v4083 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4087)
   t44 = zext<?>(v4095)
   t45 = zext<?>(v4103)
   t46 = (v4112 & v4015)
   t47 = (v4104 << 0x30)
   t48 = (v4114 + v4140)
   t49 = (v4150 + v4121)
   t50 = (v3621 + v4168)
   t51 = (v4176 - v4183)
   t52 = (v4199 + v4191)
   t53 = (v4217 - v4211)
   t54 = (v4225 - v4168)
   t55 = (v4168 + v4148)
   t56 = (v4241 + v4211)
   t57 = (v4278 - v4280)
   t58 = (v4282 - v4271)
   t59 = (v4298 + v4290)
   t60 = (v4321 - v4308)
   t61 = (v4337 + v4329)
   t62 = (v4347 + v4308)
   t63 = (v4363 + v4355)
   t64 = (v4365 + v4373)
   t65 = (v4387 ^ v4385)
   t66 = (v4389 * v4385)
   t67 = (v4400 >> 0x3c)
   t68 = (v4409 >> 0x20)
   t69 = (v4411 >> (zext<64>(extract<7:0>(v4402)) & 0x3f))
   t70 = (v4427 ^ v4425)
   t71 = (v4429 * v4425)
   t72 = (v4440 >> 0x3c)
   t73 = (v4449 >> 0x20)
   t74 = (v4451 >> (zext<64>(extract<7:0>(v4442)) & 0x3f))
   t75 = (v4418 ^ v4396)
   t76 = (v4465 * v4385)
   t77 = (v4458 ^ v4436)
   t78 = (v4476 * v4425)
   t79 = (v4472 ^ v4483)
   t80 = (v4494 + v4487)
   t81 = (v4506 ^ v4504)
   t82 = (v4508 * v4504)
   t83 = (v4519 >> 0x3c)
   t84 = (v4528 >> 0x20)
   t85 = (v4530 >> (zext<64>(extract<7:0>(v4521)) & 0x3f))
   t86 = (v4537 ^ v4515)
   t87 = (v4544 * v4504)
   t88 = (v4551 ^ v4483)
   t89 = (v4562 ^ v4555)
   t90 = (v4573 ^ v4571)
   t91 = (v4575 * v4571)
   t92 = (v4586 >> 0x3c)
   t93 = (v4595 >> 0x20)
   t94 = (v4597 >> (zext<64>(extract<7:0>(v4588)) & 0x3f))
   t95 = (v4604 ^ v4582)
   t96 = (v4611 * v4571)
   t97 = (v4618 ^ v4483)
   t98 = (v4629 ^ v4622)
   t99 = (v4631 | v4564)
  t100 = concat(0x0, ((v4650 == 1) ? 0x1 : 0x0))
  t101 = (v3689 ^ v4767)
  t102 = (v4769 * v4767)
  t103 = (v4780 >> 0x3c)
  t104 = (v4789 >> 0x20)
  t105 = (v4791 >> (zext<64>(extract<7:0>(v4782)) & 0x3f))
  t106 = (v4798 ^ v4776)
  t107 = (v4818 * v4767)
  t108 = (v4825 ^ v4483)
  t109 = concat(0x0, ((v4851 == 1) ? 0x1 : 0x0))
  t110 = (v4861 ^ v4857)
  t111 = (v4863 * v4857)
  t112 = (v4874 >> 0x3c)
  t113 = (v4883 >> 0x20)
  t114 = (v4885 >> (zext<64>(extract<7:0>(v4876)) & 0x3f))
  t115 = zext<?>(v4899)
  t116 = (v4892 ^ v4870)
  t117 = (v4920 * v4857)
  t118 = (v4933 ^ v4931)
  t119 = (v4935 * v4931)
  t120 = (v4946 >> 0x3c)
  t121 = (v4955 >> 0x20)
  t122 = (v4957 >> (zext<64>(extract<7:0>(v4948)) & 0x3f))
  t123 = (v4964 ^ v4942)
  t124 = (v4971 * v4931)
  t125 = (v4978 ^ v4927)
  t126 = (v4989 ^ v4982)
  t127 = (v5000 ^ v4998)
  t128 = (v5002 * v4998)
  t129 = (v5013 >> 0x3c)
  t130 = (v5022 >> 0x20)
  t131 = (v5024 >> (zext<64>(extract<7:0>(v5015)) & 0x3f))
  t132 = (v5031 ^ v5009)
  t133 = (v5038 * v4998)
  t134 = (v5045 ^ v4927)
  t135 = (v5058 ^ v5056)
  t136 = (v5060 * v5056)
  t137 = (v5071 >> 0x3c)
  t138 = (v5080 >> 0x20)
  t139 = (v5082 >> (zext<64>(extract<7:0>(v5073)) & 0x3f))
  t140 = (v5096 ^ v5049)
  t141 = (v5098 | v4991)
  t142 = (v5089 ^ v5067)
  t143 = (v5112 * v5056)
  t144 = (v5119 ^ v4927)
  t145 = (v5130 ^ v5123)
  t146 = (v4496 * v4907)
  t147 = (v5178 - v5139)
  t148 = (v5132 | v5105)
  t149 = concat(0x0, ((v5197 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v5203)
  t151 = (v4859 ^ v5224)
  t152 = (v5226 * v5224)
  t153 = (v5237 >> 0x3c)
  t154 = (v5246 >> 0x20)
  t155 = (v5248 >> (zext<64>(extract<7:0>(v5239)) & 0x3f))
  t156 = (v5255 ^ v5233)
  t157 = (v5262 * v5224)
  t158 = (v5269 ^ v4927)
  t159 = (v5188 + v5139)
  t160 = (v5299 - v5291)
  t161 = (v5309 + v5301)
  t162 = (v5311 * v5211)
  t163 = (v5359 + v5291)
  t164 = (v5551 - v5363)
  t165 = (v5752 - v5363)
  t166 = (v5759 - v5574)
  t167 = (v5775 + v5767)
  t168 = (v6002 + v5363)
  t169 = (v6012 - v6004)
  t170 = (v6201 - v5363)
  t171 = (v6203 - v5574)
  t172 = (v6235 + v6227)
  t173 = (v6004 + v3827)
  t174 = (v6253 + v6278)
  t175 = (v6331 ^ v6350)
  t176 = (v6359 - v6352)
  t177 = (v6384 | v5160)
  t178 = (v6386 | v4900)
  t179 = (v6450 * v6361)
  t180 = -(v6369)
  t181 = (v6456 - v6452)
  t182 = (v6361 - v6452)
  t183 = (v6452 + v6369)
  t184 = (v6480 + v6506)
  t185 = (v6472 - v6506)
  t186 = (v6571 * v6573)
  t187 = concat(extract<63:8>(v5363), 0x0)
  t188 = concat(extract<63:8>(v5363), 0x92)
  t189 = (v6597 * v6573)
  t190 = (v6610 * v6608)
  t191 = (v6612 + v6575)
  t192 = (v6604 * v6569)
  t193 = (v6628 * v6573)
  t194 = zext<?>(v6645)
  t195 = zext<?>(v6648)
  t196 = zext<?>(v6656)
  t197 = zext<?>(v6667)
  t198 = zext<?>(v6672)
  t199 = zext<?>(v6680)
  t200 = zext<?>(v6689)
  t201 = zext<?>(v6692)
  t202 = zext<?>(v6701)
  t203 = (v6709 >> 0x17)
  t204 = (v6718 >> 0x16)
  t205 = zext<?>(v6729)
  t206 = concat(0x0, ((v6746 == 1) ? 0x1 : 0x0))
  t207 = concat(0x0, (((~(v6763) & ~(v6767)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v6771)
  t209 = zext<?>(v6782)
  t210 = zext<?>(v6787)
  t211 = zext<?>(v6796)
  t212 = (v6797 << 0x17)
  t213 = (v6702 | v6807)
  t214 = zext<?>(v6823)
  t215 = zext<?>(v6831)
  t216 = (v6839 >> 0x2e)
  t217 = (v6720 >> 0x2d)
  t218 = zext<?>(v6855)
  t219 = concat(0x0, ((v6872 == 1) ? 0x1 : 0x0))
  t220 = concat(0x0, ((v6892 == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v6896)
  t222 = zext<?>(v6904)
  t223 = concat(0x0, (((~(v6921) & ~(v6925)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v6936)
  t225 = concat(0x0, ((v6943 == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v6947)
  t227 = zext<?>(v6955)
  t228 = zext<?>(v6963)
  t229 = zext<?>(v6972)
  t230 = zext<?>(v6981)
  t231 = (v6814 & v6990)
  t232 = (v6992 + v6630)
  t233 = zext<?>(v7007)
  t234 = (v7008 << 0x2e)
  t235 = (v6999 + v7016)
  t236 = (v7031 * v7033)
  t237 = (v7023 + v6624)
  t238 = (v7035 + v6624)
  t239 = (v6616 + v7055)
  t240 = (v7047 - v7055)
  t241 = -(v7139)
  t242 = (v7163 - v7161)
  t243 = (v7571 | v4900)
  t244 = (v7578 | v6386)
  t245 = (v7601 * v7561)
  t246 = (v7608 + v6331)
  t247 = -(v7624)
  t248 = (v7648 - v7646)
  t249 = (v7896 - v7910)
  t250 = (v7912 + v7903)
  t251 = (v7934 - v7910)
  t252 = (v7910 + v7930)
  t253 = (v7936 - v7930)
  t254 = (v7985 - v7983)
  t255 = (v7997 | v7569)
  t256 = (v8008 * v7987)
  t257 = (v8019 - v7983)
  t258 = (v7983 + v8015)
  t259 = (v8021 - v8015)
  t260 = (v8068 - v8070)
  t261 = (v7995 * v8072)
  t262 = -(v8070)
  t263 = (v8088 - v8080)
  t264 = (v8070 + v8080)
  t265 = (v8072 - v8080)
  t266 = (v8108 + v8104)
  t267 = (v8116 - v8104)
  t268 = (v8163 + v5273)
  t269 = (v8165 * v8173)
  t270 = (v8175 + v8179)
  t271 = -(v8181)
  t272 = (v8199 + v8191)
  t273 = (v8209 + v8181)
  t274 = (v8359 * v8173)
  t275 = (v8345 - v8367)
  t276 = (v8379 + v8371)
  t277 = (v8371 - v8389)
  t278 = (v8401 + v8393)
  t279 = (v8425 + v8423)
  t280 = (v8439 + v8367)
  t281 = (v8447 + v8389)
  t282 = (v8479 + v8471)
  t283 = (v8481 + v7764)
  t284 = (v8663 * v8661)
  t285 = (v8669 >> 0x20)
  t286 = (v8678 >> 0x3c)
  t287 = (v8671 >> (zext<64>(extract<7:0>(v8680)) & 0x3f))
  t288 = (v8687 ^ v8665)
  t289 = (v8696 * v8661)
  t290 = (v8703 ^ v8657)
  t291 = (v8659 << 0x30)
  t292 = (v8728 * v8707)
  t293 = -(v8730)
  t294 = (v8746 * v8707)
  t295 = (v8752 ^ v8657)
  t296 = (v8754 ^ v8748)
  t297 = (v8768 * v8707)
  t298 = (v8774 - v8770)
  t299 = extract<63:56>(v2048)
  t300 = extract<55:48>(v2048)
  t301 = extract<47:40>(v2048)
  t302 = extract<39:32>(v2048)
  t303 = extract<31:24>(v2048)
  t304 = extract<23:16>(v2048)
  t305 = extract<15:8>(v2048)
  t306 = extract<63:56>(v2050)
  t307 = extract<55:48>(v2050)
  t308 = extract<47:40>(v2050)
  t309 = extract<39:32>(v2050)
  t310 = extract<31:24>(v2050)
  t311 = extract<23:16>(v2050)
  t312 = extract<15:8>(v2050)
  t313 = extract<63:56>(v2054)
  t314 = extract<55:48>(v2054)
  t315 = extract<47:40>(v2054)
  t316 = extract<39:32>(v2054)
  t317 = extract<31:24>(v2054)
  t318 = extract<23:16>(v2054)
  t319 = extract<15:8>(v2054)
  t320 = extract<63:56>(v2058)
  t321 = extract<55:48>(v2058)
  t322 = extract<47:40>(v2058)
  t323 = extract<39:32>(v2058)
  t324 = extract<31:24>(v2058)
  t325 = extract<23:16>(v2058)
  t326 = extract<15:8>(v2058)
  t327 = extract<63:56>(v2056)
  t328 = extract<55:48>(v2056)
  t329 = extract<47:40>(v2056)
  t330 = extract<39:32>(v2056)
  t331 = extract<31:24>(v2056)
  t332 = extract<23:16>(v2056)
  t333 = extract<15:8>(v2056)
  t334 = extract<63:56>(v2051)
  t335 = extract<55:48>(v2051)
  t336 = extract<47:40>(v2051)
  t337 = extract<39:32>(v2051)
  t338 = extract<31:24>(v2051)
  t339 = extract<23:16>(v2051)
  t340 = extract<15:8>(v2051)
  t341 = extract<63:56>(v2053)
  t342 = extract<55:48>(v2053)
  t343 = extract<47:40>(v2053)
  t344 = extract<39:32>(v2053)
  t345 = extract<31:24>(v2053)
  t346 = extract<23:16>(v2053)
  t347 = extract<15:8>(v2053)
  t348 = extract<63:56>(v2055)
  t349 = extract<55:48>(v2055)
  t350 = extract<47:40>(v2055)
  t351 = extract<39:32>(v2055)
  t352 = extract<31:24>(v2055)
  t353 = extract<23:16>(v2055)
  t354 = extract<15:8>(v2055)
  t355 = extract<63:56>(v2057)
  t356 = extract<55:48>(v2057)
  t357 = extract<47:40>(v2057)
  t358 = extract<39:32>(v2057)
  t359 = extract<31:24>(v2057)
  t360 = extract<23:16>(v2057)
  t361 = extract<15:8>(v2057)
  t362 = extract<63:56>(v2403)
  t363 = extract<55:48>(v2403)
  t364 = extract<47:40>(v2403)
  t365 = extract<39:32>(v2403)
  t366 = extract<31:24>(v2403)
  t367 = extract<23:16>(v2403)
  t368 = extract<15:8>(v2403)
  t369 = extract<63:56>(v2059)
  t370 = extract<55:48>(v2059)
  t371 = extract<47:40>(v2059)
  t372 = extract<39:32>(v2059)
  t373 = extract<31:24>(v2059)
  t374 = extract<23:16>(v2059)
  t375 = extract<15:8>(v2059)
  t376 = extract<63:56>(v2049)
  t377 = extract<55:48>(v2049)
  t378 = extract<47:40>(v2049)
  t379 = extract<39:32>(v2049)
  t380 = extract<31:24>(v2049)
  t381 = extract<23:16>(v2049)
  t382 = extract<15:8>(v2049)
  t383 = extract<31:0>((v3157 + v3159))
  t384 = (v3161 & 0x7fffff)
  t385 = (v3166 - 0x540)
  t386 = (extract<31:0>(v3176) + extract<31:0>(v3198))
  t387 = (v3200 & 0x7fffff)
  t388 = (extract<31:0>(v3248) & extract<31:0>(v3198))
  t389 = (v3250 + extract<31:0>(v3227))
  t390 = extract<31:0>(v3676)
  t391 = (v3678 & 0xffffff)
  t392 = extract<31:0>((v3689 + v3676))
  t393 = (v3691 & 0xffffff)
  t394 = (v3702 + 0x1e8)
  t395 = (v3705 & 0xffffff)
  t396 = extract<63:56>(v3676)
  t397 = extract<55:48>(v3676)
  t398 = extract<47:40>(v3676)
  t399 = extract<39:32>(v3676)
  t400 = extract<31:24>(v3676)
  t401 = extract<23:16>(v3676)
  t402 = extract<15:8>(v3676)
  t403 = extract<31:0>(v3735)
  t404 = (v3742 & 0xffffff)
  t405 = (v3681 - v3694)
  t406 = (extract<31:0>(v3755) + extract<31:0>(v3777))
  t407 = extract<31:0>((v3780 + v3735))
  t408 = (v3788 & 0xffffff)
  t409 = (v3714 - v3694)
  t410 = ((extract<31:0>(v3735) + v3779) + zext<?>(v3801))
  t411 = extract<63:56>(v3840)
  t412 = extract<55:48>(v3840)
  t413 = extract<47:40>(v3840)
  t414 = extract<39:32>(v3840)
  t415 = extract<31:24>(v3840)
  t416 = extract<23:16>(v3840)
  t417 = extract<15:8>(v3840)
  t418 = extract<63:56>(v3853)
  t419 = extract<55:48>(v3853)
  t420 = extract<47:40>(v3853)
  t421 = extract<39:32>(v3853)
  t422 = extract<31:24>(v3853)
  t423 = extract<23:16>(v3853)
  t424 = extract<15:8>(v3853)
  t425 = extract<63:56>(v3879)
  t426 = extract<55:48>(v3879)
  t427 = extract<47:40>(v3879)
  t428 = extract<39:32>(v3879)
  t429 = extract<31:24>(v3879)
  t430 = extract<23:16>(v3879)
  t431 = extract<15:8>(v3879)
  t432 = extract<63:56>(v3892)
  t433 = extract<55:48>(v3892)
  t434 = extract<47:40>(v3892)
  t435 = extract<39:32>(v3892)
  t436 = extract<31:24>(v3892)
  t437 = extract<23:16>(v3892)
  t438 = extract<15:8>(v3892)
  t439 = extract<63:56>(v3918)
  t440 = extract<55:48>(v3918)
  t441 = extract<47:40>(v3918)
  t442 = extract<39:32>(v3918)
  t443 = extract<31:24>(v3918)
  t444 = extract<23:16>(v3918)
  t445 = extract<15:8>(v3918)
  t446 = extract<63:56>(v3931)
  t447 = extract<55:48>(v3931)
  t448 = extract<47:40>(v3931)
  t449 = extract<39:32>(v3931)
  t450 = extract<31:24>(v3931)
  t451 = extract<23:16>(v3931)
  t452 = extract<15:8>(v3931)
  t453 = extract<63:56>(v3944)
  t454 = extract<55:48>(v3944)
  t455 = extract<47:40>(v3944)
  t456 = extract<39:32>(v3944)
  t457 = extract<31:24>(v3944)
  t458 = extract<23:16>(v3944)
  t459 = extract<15:8>(v3944)
  t460 = extract<63:56>(v3957)
  t461 = extract<55:48>(v3957)
  t462 = extract<47:40>(v3957)
  t463 = extract<39:32>(v3957)
  t464 = extract<31:24>(v3957)
  t465 = extract<23:16>(v3957)
  t466 = extract<15:8>(v3957)
  t467 = extract<63:56>(v3970)
  t468 = extract<55:48>(v3970)
  t469 = extract<47:40>(v3970)
  t470 = extract<39:32>(v3970)
  t471 = extract<31:24>(v3970)
  t472 = extract<23:16>(v3970)
  t473 = extract<15:8>(v3970)
  t474 = (0xffffff & v3807)
  t475 = (v4000 - v3791)
  t476 = (v3745 - v3791)
  t477 = (v3779 & 0xffffff)
  t478 = (extract<31:0>(v4085) & extract<31:0>(v3777))
  t479 = (v4087 | extract<31:0>(v4069))
  t480 = (v4095 + extract<31:0>(v4046))
  t481 = extract<63:56>(v4377)
  t482 = extract<55:48>(v4377)
  t483 = extract<47:40>(v4377)
  t484 = extract<39:32>(v4377)
  t485 = extract<31:24>(v4377)
  t486 = extract<23:16>(v4377)
  t487 = extract<15:8>(v4377)
  t488 = (v4829 - v4836)
  t489 = (extract<31:0>(v4855) & extract<31:0>(v4765))
  t490 = extract<63:56>(v4900)
  t491 = extract<55:48>(v4900)
  t492 = extract<47:40>(v4900)
  t493 = extract<39:32>(v4900)
  t494 = extract<31:24>(v4899)
  t495 = extract<23:16>(v4899)
  t496 = extract<15:8>(v4899)
  t497 = (extract<31:0>(v5201) & 0x1)
  t498 = extract<63:56>(v5204)
  t499 = extract<55:48>(v5204)
  t500 = extract<47:40>(v5204)
  t501 = extract<39:32>(v5204)
  t502 = extract<31:24>(v5203)
  t503 = extract<23:16>(v5203)
  t504 = extract<15:8>(v5203)
  t505 = extract<63:56>(v5273)
  t506 = extract<55:48>(v5273)
  t507 = extract<47:40>(v5273)
  t508 = extract<39:32>(v5273)
  t509 = extract<31:24>(v5273)
  t510 = extract<23:16>(v5273)
  t511 = extract<15:8>(v5273)
  t512 = extract<63:56>(v6288)
  t513 = extract<55:48>(v6288)
  t514 = extract<47:40>(v6288)
  t515 = extract<39:32>(v6288)
  t516 = extract<31:24>(v6288)
  t517 = extract<23:16>(v6288)
  t518 = extract<15:8>(v6288)
  t519 = extract<63:56>(v6352)
  t520 = extract<55:48>(v6352)
  t521 = extract<47:40>(v6352)
  t522 = extract<39:32>(v6352)
  t523 = extract<31:24>(v6352)
  t524 = extract<23:16>(v6352)
  t525 = extract<15:8>(v6352)
  t526 = extract<63:56>(v6386)
  t527 = extract<55:48>(v6386)
  t528 = extract<47:40>(v6386)
  t529 = extract<39:32>(v6386)
  t530 = extract<31:24>(v6386)
  t531 = extract<23:16>(v6386)
  t532 = extract<15:8>(v6386)
  t533 = extract<63:56>(v6404)
  t534 = extract<55:48>(v6404)
  t535 = extract<47:40>(v6404)
  t536 = extract<39:32>(v6404)
  t537 = extract<31:24>(v6404)
  t538 = extract<23:16>(v6404)
  t539 = extract<15:8>(v6404)
  t540 = extract<63:56>(v6550)
  t541 = extract<55:48>(v6550)
  t542 = extract<47:40>(v6550)
  t543 = extract<39:32>(v6550)
  t544 = extract<31:24>(v6550)
  t545 = extract<23:16>(v6550)
  t546 = extract<15:8>(v6550)
  t547 = extract<63:56>(v6630)
  t548 = extract<55:48>(v6630)
  t549 = extract<47:40>(v6630)
  t550 = extract<39:32>(v6630)
  t551 = extract<31:24>(v6630)
  t552 = extract<23:16>(v6630)
  t553 = extract<15:8>(v6630)
  t554 = extract<31:0>(v6350)
  t555 = (v6645 & 0x3bd1d8)
  t556 = (v6648 + v6648)
  t557 = extract<31:0>((v6350 + v6665))
  t558 = (v6667 & 0x7fffff)
  t559 = -(v6656)
  t560 = extract<31:0>((v6350 + v6681))
  t561 = (v6689 + 0x7bd1d8)
  t562 = (v6692 & 0x7fffff)
  t563 = (extract<31:0>(v6722) & 0xb7901)
  t564 = (v6672 - 0x7bd1d8)
  t565 = (v6701 - v6672)
  t566 = (extract<31:0>(v6711) + extract<31:0>(v6752))
  t567 = extract<31:0>((v6772 + v6780))
  t568 = (v6782 - v6729)
  t569 = (v6787 - extract<31:0>(v6769))
  t570 = (v6782 & 0x7fffff)
  t571 = (v6796 & 0x7fffff)
  t572 = (extract<31:0>(v6848) & 0x9fcb)
  t573 = (v6823 - 0x45bc80)
  t574 = (v6771 & 0x7fffff)
  t575 = (extract<31:0>(v6894) & extract<31:0>(v6752))
  t576 = (v6896 | extract<31:0>(v6878))
  t577 = (v6831 - v6823)
  t578 = (v6729 + extract<31:0>(v6769))
  t579 = (extract<31:0>(v6945) & extract<31:0>(v6769))
  t580 = (v6947 | extract<31:0>(v6927))
  t581 = (v6955 + v6855)
  t582 = (v6904 + extract<31:0>(v6841))
  t583 = (v6972 - v6963)
  t584 = (v6981 + 0x4fe5)
  t585 = extract<63:56>(v7081)
  t586 = extract<55:48>(v7081)
  t587 = extract<47:40>(v7081)
  t588 = extract<39:32>(v7081)
  t589 = extract<31:24>(v7081)
  t590 = extract<23:16>(v7081)
  t591 = extract<15:8>(v7081)
  t592 = extract<63:56>(v7177)
  t593 = extract<55:48>(v7177)
  t594 = extract<47:40>(v7177)
  t595 = extract<39:32>(v7177)
  t596 = extract<31:24>(v7177)
  t597 = extract<23:16>(v7177)
  t598 = extract<15:8>(v7177)
  t599 = extract<63:56>(v7764)
  t600 = extract<55:48>(v7764)
  t601 = extract<47:40>(v7764)
  t602 = extract<39:32>(v7764)
  t603 = extract<31:24>(v7764)
  t604 = extract<23:16>(v7764)
  t605 = extract<15:8>(v7764)
  t606 = extract<63:56>(v7777)
  t607 = extract<55:48>(v7777)
  t608 = extract<47:40>(v7777)
  t609 = extract<39:32>(v7777)
  t610 = extract<31:24>(v7777)
  t611 = extract<23:16>(v7777)
  t612 = extract<15:8>(v7777)
  t613 = extract<63:56>(v7790)
  t614 = extract<55:48>(v7790)
  t615 = extract<47:40>(v7790)
  t616 = extract<39:32>(v7790)
  t617 = extract<31:24>(v7790)
  t618 = extract<23:16>(v7790)
  t619 = extract<15:8>(v7790)
  t620 = extract<63:56>(v7153)
  t621 = extract<55:48>(v7153)
  t622 = extract<47:40>(v7153)
  t623 = extract<39:32>(v7153)
  t624 = extract<31:24>(v7153)
  t625 = extract<23:16>(v7153)
  t626 = extract<15:8>(v7153)
  t627 = extract<63:56>(v7827)
  t628 = extract<55:48>(v7827)
  t629 = extract<47:40>(v7827)
  t630 = extract<39:32>(v7827)
  t631 = extract<31:24>(v7827)
  t632 = extract<23:16>(v7827)
  t633 = extract<15:8>(v7827)
  t634 = extract<63:56>(v7612)
  t635 = extract<55:48>(v7612)
  t636 = extract<47:40>(v7612)
  t637 = extract<39:32>(v7612)
  t638 = extract<31:24>(v7612)
  t639 = extract<23:16>(v7612)
  t640 = extract<15:8>(v7612)
  t641 = extract<63:56>(v7638)
  t642 = extract<55:48>(v7638)
  t643 = extract<47:40>(v7638)
  t644 = extract<39:32>(v7638)
  t645 = extract<31:24>(v7638)
  t646 = extract<23:16>(v7638)
  t647 = extract<15:8>(v7638)
  t648 = extract<63:56>(v7662)
  t649 = extract<55:48>(v7662)
  t650 = extract<47:40>(v7662)
  t651 = extract<39:32>(v7662)
  t652 = extract<31:24>(v7662)
  t653 = extract<23:16>(v7662)
  t654 = extract<15:8>(v7662)
  t655 = extract<63:56>(v7964)
  t656 = extract<55:48>(v7964)
  t657 = extract<47:40>(v7964)
  t658 = extract<39:32>(v7964)
  t659 = extract<31:24>(v7964)
  t660 = extract<23:16>(v7964)
  t661 = extract<15:8>(v7964)
  t662 = extract<63:56>(v8049)
  t663 = extract<55:48>(v8049)
  t664 = extract<47:40>(v8049)
  t665 = extract<39:32>(v8049)
  t666 = extract<31:24>(v8049)
  t667 = extract<23:16>(v8049)
  t668 = extract<15:8>(v8049)
  t669 = extract<63:56>(v8144)
  t670 = extract<55:48>(v8144)
  t671 = extract<47:40>(v8144)
  t672 = extract<39:32>(v8144)
  t673 = extract<31:24>(v8144)
  t674 = extract<23:16>(v8144)
  t675 = extract<15:8>(v8144)
  t676 = extract<63:56>(v8223)
  t677 = extract<55:48>(v8223)
  t678 = extract<47:40>(v8223)
  t679 = extract<39:32>(v8223)
  t680 = extract<31:24>(v8223)
  t681 = extract<23:16>(v8223)
  t682 = extract<15:8>(v8223)
  t683 = extract<63:56>(v8535)
  t684 = extract<55:48>(v8535)
  t685 = extract<47:40>(v8535)
  t686 = extract<39:32>(v8535)
  t687 = extract<31:24>(v8535)
  t688 = extract<23:16>(v8535)
  t689 = extract<15:8>(v8535)
  t690 = extract<63:56>(v8543)
  t691 = extract<55:48>(v8543)
  t692 = extract<47:40>(v8543)
  t693 = extract<39:32>(v8543)
  t694 = extract<31:24>(v8543)
  t695 = extract<23:16>(v8543)
  t696 = extract<15:8>(v8543)
  t697 = extract<63:56>(v8575)
  t698 = extract<55:48>(v8575)
  t699 = extract<47:40>(v8575)
  t700 = extract<39:32>(v8575)
  t701 = extract<31:24>(v8575)
  t702 = extract<23:16>(v8575)
  t703 = extract<15:8>(v8575)
  t704 = extract<63:56>(v8573)
  t705 = extract<55:48>(v8573)
  t706 = extract<47:40>(v8573)
  t707 = extract<39:32>(v8573)
  t708 = extract<31:24>(v8573)
  t709 = extract<23:16>(v8573)
  t710 = extract<15:8>(v8573)
  t711 = extract<7:0>(v8721)
  t712 = (0x2 * extract<7:0>(v8721))
  t713 = (0x3 * extract<7:0>(v8721))
  t714 = (0x4 * extract<7:0>(v8721))
  t715 = (0x5 * extract<7:0>(v8721))
  t716 = (0x6 * extract<7:0>(v8721))
  t717 = (0x7 * extract<7:0>(v8721))
  t718 = (0x8 * extract<7:0>(v8721))
  t719 = (0x9 * extract<7:0>(v8721))
  t720 = (0xa * extract<7:0>(v8721))
  t721 = (0xb * extract<7:0>(v8721))
  t722 = (0xc * extract<7:0>(v8721))
  t723 = (0xd * extract<7:0>(v8721))
  t724 = (0xe * extract<7:0>(v8721))
  t725 = (0xf * extract<7:0>(v8721))
  t726 = (0x10 * extract<7:0>(v8721))
  t727 = (0x11 * extract<7:0>(v8721))
  t728 = (0x12 * extract<7:0>(v8721))
  t729 = (0x13 * extract<7:0>(v8721))
  t730 = (0x14 * extract<7:0>(v8721))
  t731 = (0x15 * extract<7:0>(v8721))
  t732 = (0x16 * extract<7:0>(v8721))
  t733 = (0x17 * extract<7:0>(v8721))
  t734 = (0x18 * extract<7:0>(v8721))
  t735 = (0x19 * extract<7:0>(v8721))
  t736 = (0x1a * extract<7:0>(v8721))
  t737 = (0x1b * extract<7:0>(v8721))
  t738 = (0x1c * extract<7:0>(v8721))
  t739 = (0x1d * extract<7:0>(v8721))
  t740 = (0x1e * extract<7:0>(v8721))
  t741 = (0x1f * extract<7:0>(v8721))
  t742 = (0x20 * extract<7:0>(v8721))
  t743 = (0x21 * extract<7:0>(v8721))
  t744 = (0x22 * extract<7:0>(v8721))
  t745 = (0x23 * extract<7:0>(v8721))
  t746 = (0x24 * extract<7:0>(v8721))
  t747 = (0x25 * extract<7:0>(v8721))
  t748 = (0x26 * extract<7:0>(v8721))
  t749 = (0x27 * extract<7:0>(v8721))
  t750 = (0x28 * extract<7:0>(v8721))
  t751 = (0x29 * extract<7:0>(v8721))
  t752 = (0x2a * extract<7:0>(v8721))
  t753 = (0x2b * extract<7:0>(v8721))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417a43b5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142199c44: mov rbp, rsp
    rbp = v2770;

    // 0x142199c4e: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x142199c68: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142199c9b: mov r14, rsi
    r14 = v2855;

    // 0x142199d83: mov r10, rdx
    r10 = v2811;

    // 0x142199da9: mov r11, rdx
    r11 = v3153;

    // 0x142199dac: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x142199db9: lea r15d, [r9 + rcx]
    r15 = t1;

    // 0x142199dc2: and r15d, edx
    r15 = t2;

    // 0x142199dc5: mov rdx, r9
    rdx = v3157;

    // 0x142199dc8: shr rdx, 0x17
    rdx = t3;

    // 0x142199dd1: setb sil
    rsi = t4;

    // 0x142199dd5: add edx, esi
    rdx = t5;

    // 0x142199dd7: mov rcx, rdx
    rcx = v3201;

    // 0x142199dda: shl rcx, 0x17
    rcx = t6;

    // 0x142199dde: or r15, rcx
    r15 = t7;

    // 0x142199de1: mov rcx, r9
    rcx = v3157;

    // 0x142199de4: shr rcx, 0x2e
    rcx = t8;

    // 0x142199df0: sete dil
    rdi = t9;

    // 0x142199df4: and edi, esi
    rdi = t10;

    // 0x142199df6: add edi, ecx
    rdi = t11;

    // 0x142199df8: shl rdi, 0x2e
    rdi = t12;

    // 0x142199e06: and r15, rcx
    r15 = t13;

    // 0x142199e09: sub r15, rbx
    r15 = t14;

    // 0x142199e0c: add r15, rdi
    r15 = t15;

    // 0x142199e0f: imul r15, r11
    r15 = v3291;

    // 0x142199e23: sub rcx, r15
    rcx = t16;

    // 0x142199e30: add rdx, rcx
    rdx = t17;

    // 0x142199e33: mov rsi, rdx
    rsi = v3330;

    // 0x142199e36: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142199e65: imul rdi, r11
    rdi = v3380;

    // 0x142199e69: mov r14, r11
    r14 = v3155;

    // 0x142199ebd: imul r13, r14
    r13 = v3459;

    // 0x142199ed1: add r15, rbx
    r15 = t18;

    // 0x142199f41: mov r10, r12
    r10 = v2673;

    // 0x142199f44: mov r14, r9
    r14 = v3157;

    // 0x142199f47: mov r12d, r14d
    r12 = t19;

    // 0x142199f4a: and r12d, edx
    r12 = t20;

    // 0x142199f4d: mov r9, qword ptr [r10 + 0x100]
    r9 = v2055;

    // 0x142199f54: lea ecx, [r9 + r14]
    rcx = t21;

    // 0x142199f58: and ecx, edx
    rcx = t22;

    // 0x142199f5a: lea edi, [r9 + r14]
    rdi = t23;

    // 0x142199f5e: add edi, 0x1e8
    rdi = t24;

    // 0x142199f64: and edi, edx
    rdi = t25;

    // 0x142199f66: mov rax, r14
    rax = v3676;

    // 0x142199f70: shr rax, 0x18
    rax = t26;

    // 0x142199f74: mov r8d, eax
    r8 = t27;

    // 0x142199f77: and r8d, edx
    r8 = t28;

    // 0x142199f7a: mov rsi, r9
    rsi = v3689;

    // 0x142199f7d: shr rsi, 0x18
    rsi = t29;

    // 0x142199f86: seta bl
    rbx = t30;

    // 0x142199f89: add esi, ebx
    rsi = t31;

    // 0x142199f8b: lea r12d, [rsi + rax]
    r12 = t32;

    // 0x142199f8f: and r12d, edx
    r12 = t33;

    // 0x142199f94: adc eax, esi
    rax = t34;

    // 0x142199f9d: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x142199fa7: mov rcx, qword ptr [r10 + 8]
    rcx = v2048;

    // 0x142199fb2: mov rcx, qword ptr [r10 + 0x30]
    rcx = v2050;

    // 0x142199fc5: mov rcx, qword ptr [r10 + 0x50]
    rcx = v2054;

    // 0x142199fd0: mov rcx, qword ptr [r10 + 0xe8]
    rcx = v2051;

    // 0x142199fde: mov rcx, qword ptr [r10 + 0xf0]
    rcx = v2406;

    // 0x142199fec: mov rcx, qword ptr [r10 + 0xf8]
    rcx = v2053;

    // 0x142199ffa: mov rcx, qword ptr [r10 + 0x120]
    rcx = v2057;

    // 0x14219a008: mov rcx, qword ptr [r10 + 0x150]
    rcx = v2403;

    // 0x14219a016: mov rcx, qword ptr [r10 + 0x158]
    rcx = v2059;

    // 0x14219a024: mov rcx, qword ptr [r10 + 0x170]
    rcx = v2049;

    // 0x14219a032: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2876;

    // 0x14219a039: mov r10, qword ptr [rbp - 0x90]
    r10 = v3030;

    // 0x14219a04b: and edx, eax
    rdx = t35;

    // 0x14219a04d: shl rax, 0x18
    rax = t36;

    // 0x14219a051: or rdi, rax
    rdi = t37;

    // 0x14219a054: mov rax, r9
    rax = v3689;

    // 0x14219a057: shr rax, 0x30
    rax = t38;

    // 0x14219a05b: shr r14, 0x30
    r14 = t39;

    // 0x14219a062: adc r14w, ax
    r14 = t40;

    // 0x14219a06b: seta al
    rax = t41;

    // 0x14219a077: sete r8b
    r8 = t42;

    // 0x14219a07b: and r8d, ebx
    r8 = t43;

    // 0x14219a07e: or r8d, eax
    r8 = t44;

    // 0x14219a081: add r8d, r14d
    r8 = t45;

    // 0x14219a08e: and rdx, rdi
    rdx = t46;

    // 0x14219a091: shl r8, 0x30
    r8 = t47;

    // 0x14219a095: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2813;

    // 0x14219a0a9: mov rbx, rcx
    rbx = v4130;

    // 0x14219a0ac: add rdx, rax
    rdx = t48;

    // 0x14219a0af: add rdx, r8
    rdx = t49;

    // 0x14219a0b2: mov r14, qword ptr [rbp - 0x18]
    r14 = v3659;

    // 0x14219a0b6: imul rdx, r14
    rdx = v4158;

    // 0x14219a0c4: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2792;

    // 0x14219a0ce: add r11, rdx
    r11 = t50;

    // 0x14219a0d1: sub rcx, r11
    rcx = t51;

    // 0x14219a0de: add rsi, rcx
    rsi = t52;

    // 0x14219a0e1: mov r10, qword ptr [rbp - 0x10]
    r10 = v3155;

    // 0x14219a0e5: imul rsi, r10
    rsi = v4201;

    // 0x14219a0f3: sub rax, rsi
    rax = t53;

    // 0x14219a0f6: sub rax, rdx
    rax = t54;

    // 0x14219a0f9: add rdx, rbx
    rdx = t55;

    // 0x14219a0fc: add rdx, rsi
    rdx = t56;

    // 0x14219a104: add rdx, rax
    rdx = v4249;

    // 0x14219a114: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3931;

    // 0x14219a11b: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3340;

    // 0x14219a122: sub rcx, r8
    rcx = t57;

    // 0x14219a125: sub rcx, rax
    rcx = t58;

    // 0x14219a132: add rsi, rcx
    rsi = t59;

    // 0x14219a135: imul rsi, r14
    rsi = v4300;

    // 0x14219a149: sub rcx, rsi
    rcx = t60;

    // 0x14219a156: add rdi, rcx
    rdi = t61;

    // 0x14219a15c: add rax, rsi
    rax = t62;

    // 0x14219a169: add rsi, rax
    rsi = t63;

    // 0x14219a16c: imul rdi, r10
    rdi = v4339;

    // 0x14219a170: add rsi, rdi
    rsi = t64;

    // 0x14219a17d: mov rbx, r9
    rbx = v3689;

    // 0x14219a180: xor rbx, rdi
    rbx = t65;

    // 0x14219a183: imul rbx, rdi
    rbx = t66;

    // 0x14219a187: mov rcx, rbx
    rcx = v4396;

    // 0x14219a18a: shr rcx, 0x3c
    rcx = t67;

    // 0x14219a18e: mov r8, rbx
    r8 = v4396;

    // 0x14219a191: shr r8, 0x20
    r8 = t68;

    // 0x14219a195: shr r8, cl
    r8 = t69;

    // 0x14219a1a2: mov r14, r9
    r14 = v3689;

    // 0x14219a1a5: xor r14, r10
    r14 = t70;

    // 0x14219a1a8: imul r14, r10
    r14 = t71;

    // 0x14219a1ac: mov rcx, r14
    rcx = v4436;

    // 0x14219a1af: shr rcx, 0x3c
    rcx = t72;

    // 0x14219a1b3: mov rax, r14
    rax = v4436;

    // 0x14219a1b6: shr rax, 0x20
    rax = t73;

    // 0x14219a1ba: shr rax, cl
    rax = t74;

    // 0x14219a1bd: xor r8, rbx
    r8 = t75;

    // 0x14219a1c0: imul r8, rdi
    r8 = t76;

    // 0x14219a1c4: xor rax, r14
    rax = t77;

    // 0x14219a1c7: imul rax, r10
    rax = t78;

    // 0x14219a1cb: xor r8, rax
    r8 = t79;

    // 0x14219a1d8: add r14, r8
    r14 = t80;

    // 0x14219a1e5: mov r8, r9
    r8 = v3689;

    // 0x14219a1e8: xor r8, rdi
    r8 = t81;

    // 0x14219a1eb: imul r8, rdi
    r8 = t82;

    // 0x14219a1ef: mov rcx, r8
    rcx = v4515;

    // 0x14219a1f2: shr rcx, 0x3c
    rcx = t83;

    // 0x14219a1f6: mov r10, r8
    r10 = v4515;

    // 0x14219a1f9: shr r10, 0x20
    r10 = t84;

    // 0x14219a1fd: shr r10, cl
    r10 = t85;

    // 0x14219a200: xor r10, r8
    r10 = t86;

    // 0x14219a203: imul r10, rdi
    r10 = t87;

    // 0x14219a207: xor r10, rax
    r10 = t88;

    // 0x14219a214: xor rdi, r10
    rdi = t89;

    // 0x14219a221: mov r10, r9
    r10 = v3689;

    // 0x14219a224: xor r10, r8
    r10 = t90;

    // 0x14219a227: imul r10, r8
    r10 = t91;

    // 0x14219a22b: mov rcx, r10
    rcx = v4582;

    // 0x14219a22e: shr rcx, 0x3c
    rcx = t92;

    // 0x14219a232: mov rbx, r10
    rbx = v4582;

    // 0x14219a235: shr rbx, 0x20
    rbx = t93;

    // 0x14219a239: shr rbx, cl
    rbx = t94;

    // 0x14219a23c: xor rbx, r10
    rbx = t95;

    // 0x14219a23f: imul rbx, r8
    rbx = t96;

    // 0x14219a243: xor rbx, rax
    rbx = t97;

    // 0x14219a250: xor rcx, rbx
    rcx = t98;

    // 0x14219a255: or rcx, rdi
    rcx = t99;

    // 0x14219a258: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3045;

    // 0x14219a25c: mov rcx, qword ptr [rcx + r11]
    rcx = v3983;

    // 0x14219a267: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3060;

    // 0x14219a26b: mov rcx, qword ptr [rcx + r11]
    rcx = v3983;

    // 0x14219a276: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3075;

    // 0x14219a27a: mov rcx, qword ptr [rcx + r11]
    rcx = v3983;

    // 0x14219a285: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3090;

    // 0x14219a289: mov rcx, qword ptr [rcx + r11]
    rcx = v3983;

    // 0x14219a291: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3105;

    // 0x14219a295: mov rcx, qword ptr [rcx + r11]
    rcx = v3983;

    // 0x14219a29d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3525;

    // 0x14219a2a5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3540;

    // 0x14219a2a9: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3559;

    // 0x14219a2b5: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3593;

    // 0x14219a2b9: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3574;

    // 0x14219a2c5: sete bl
    rbx = t100;

    // 0x14219a2d2: xor r9, rdi
    r9 = t101;

    // 0x14219a2d5: imul r9, rdi
    r9 = t102;

    // 0x14219a2d9: mov rcx, r9
    rcx = v4776;

    // 0x14219a2dc: shr rcx, 0x3c
    rcx = t103;

    // 0x14219a2e0: mov r8, r9
    r8 = v4776;

    // 0x14219a2e3: shr r8, 0x20
    r8 = t104;

    // 0x14219a2e7: shr r8, cl
    r8 = t105;

    // 0x14219a2f8: xor r8, r9
    r8 = t106;

    // 0x14219a2fb: imul r8, rdi
    r8 = t107;

    // 0x14219a2ff: xor r8, rax
    r8 = t108;

    // 0x14219a311: sete cl
    rcx = t109;

    // 0x14219a314: mov r8, rcx
    r8 = v4853;

    // 0x14219a321: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3676;

    // 0x14219a328: mov rsi, r10
    rsi = v4859;

    // 0x14219a32b: xor rsi, rdx
    rsi = t110;

    // 0x14219a32e: imul rsi, rdx
    rsi = t111;

    // 0x14219a332: mov rcx, rsi
    rcx = v4870;

    // 0x14219a335: shr rcx, 0x3c
    rcx = t112;

    // 0x14219a339: mov rax, rsi
    rax = v4870;

    // 0x14219a33c: shr rax, 0x20
    rax = t113;

    // 0x14219a340: shr rax, cl
    rax = t114;

    // 0x14219a343: and r8d, ebx
    r8 = t115;

    // 0x14219a346: mov r11, r8
    r11 = v4900;

    // 0x14219a34d: xor rax, rsi
    rax = t116;

    // 0x14219a350: imul rax, rdx
    rax = t117;

    // 0x14219a35e: mov rsi, r10
    rsi = v4859;

    // 0x14219a361: xor rsi, rdx
    rsi = t118;

    // 0x14219a364: imul rsi, rdx
    rsi = t119;

    // 0x14219a368: mov rcx, rsi
    rcx = v4942;

    // 0x14219a36b: shr rcx, 0x3c
    rcx = t120;

    // 0x14219a36f: mov rdi, rsi
    rdi = v4942;

    // 0x14219a372: shr rdi, 0x20
    rdi = t121;

    // 0x14219a376: shr rdi, cl
    rdi = t122;

    // 0x14219a379: xor rdi, rsi
    rdi = t123;

    // 0x14219a37c: imul rdi, rdx
    rdi = t124;

    // 0x14219a380: xor rdi, rax
    rdi = t125;

    // 0x14219a38d: xor rdx, rdi
    rdx = t126;

    // 0x14219a39a: mov r8, r10
    r8 = v4859;

    // 0x14219a39d: xor r8, rdi
    r8 = t127;

    // 0x14219a3a0: imul r8, rdi
    r8 = t128;

    // 0x14219a3a4: mov rcx, r8
    rcx = v5009;

    // 0x14219a3a7: shr rcx, 0x3c
    rcx = t129;

    // 0x14219a3ab: mov rsi, r8
    rsi = v5009;

    // 0x14219a3ae: shr rsi, 0x20
    rsi = t130;

    // 0x14219a3b2: shr rsi, cl
    rsi = t131;

    // 0x14219a3b5: xor rsi, r8
    rsi = t132;

    // 0x14219a3b8: imul rsi, rdi
    rsi = t133;

    // 0x14219a3bc: xor rsi, rax
    rsi = t134;

    // 0x14219a3c9: mov r8, r10
    r8 = v4859;

    // 0x14219a3cc: xor r8, rdi
    r8 = t135;

    // 0x14219a3cf: imul r8, rdi
    r8 = t136;

    // 0x14219a3d3: mov rcx, r8
    rcx = v5067;

    // 0x14219a3d6: shr rcx, 0x3c
    rcx = t137;

    // 0x14219a3da: mov r9, r8
    r9 = v5067;

    // 0x14219a3dd: shr r9, 0x20
    r9 = t138;

    // 0x14219a3e1: shr r9, cl
    r9 = t139;

    // 0x14219a3ee: xor rcx, rsi
    rcx = t140;

    // 0x14219a3f1: or rcx, rdx
    rcx = t141;

    // 0x14219a3f4: xor r9, r8
    r9 = t142;

    // 0x14219a3f7: imul r9, rdi
    r9 = t143;

    // 0x14219a3fb: xor r9, rax
    r9 = t144;

    // 0x14219a408: xor rsi, r9
    rsi = t145;

    // 0x14219a40b: imul r14, r11
    r14 = t146;

    // 0x14219a41b: mov r8, qword ptr [rbp - 0x18]
    r8 = v3659;

    // 0x14219a430: sub rdx, r14
    rdx = t147;

    // 0x14219a433: imul rdx, rdi
    rdx = v5180;

    // 0x14219a437: or rsi, rcx
    rsi = t148;

    // 0x14219a43f: sete cl
    rcx = t149;

    // 0x14219a442: and ecx, r8d
    rcx = t150;

    // 0x14219a445: mov r9, rcx
    r9 = v5204;

    // 0x14219a456: xor r10, rsi
    r10 = t151;

    // 0x14219a459: imul r10, rsi
    r10 = t152;

    // 0x14219a45d: mov rcx, r10
    rcx = v5233;

    // 0x14219a460: shr rcx, 0x3c
    rcx = t153;

    // 0x14219a464: mov r8, r10
    r8 = v5233;

    // 0x14219a467: shr r8, 0x20
    r8 = t154;

    // 0x14219a46b: shr r8, cl
    r8 = t155;

    // 0x14219a46e: xor r8, r10
    r8 = t156;

    // 0x14219a471: imul r8, rsi
    r8 = t157;

    // 0x14219a475: xor r8, rax
    r8 = t158;

    // 0x14219a47c: add rdx, r14
    rdx = t159;

    // 0x14219a47f: mov rax, r8
    rax = v5273;

    // 0x14219a482: sub rax, rdx
    rax = t160;

    // 0x14219a48f: add rbx, rax
    rbx = t161;

    // 0x14219a49c: mov rdi, r15
    rdi = v4729;

    // 0x14219a49f: xor rdi, rsi
    rdi = v5319;

    // 0x14219a4a6: mov rcx, rdi
    rcx = v5330;

    // 0x14219a4ad: mov rax, rdi
    rax = v5330;

    // 0x14219a4b7: imul rbx, r9
    rbx = t162;

    // 0x14219a4bb: add rbx, rdx
    rbx = t163;

    // 0x14219a4cf: mov rdi, r15
    rdi = v4729;

    // 0x14219a4d2: xor rdi, rsi
    rdi = v5382;

    // 0x14219a4d9: mov rcx, rdi
    rcx = v5393;

    // 0x14219a4e0: mov rdx, rdi
    rdx = v5393;

    // 0x14219a4fe: mov rdi, r15
    rdi = v4729;

    // 0x14219a501: xor rdi, rsi
    rdi = v5440;

    // 0x14219a508: mov rcx, rdi
    rcx = v5451;

    // 0x14219a50f: mov r8, rdi
    r8 = v5451;

    // 0x14219a526: mov rdx, rcx
    rdx = v5482;

    // 0x14219a54b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3155;

    // 0x14219a55c: sub r11, rbx
    r11 = t164;

    // 0x14219a566: imul r11, rcx
    r11 = v5553;

    // 0x14219a56a: mov rcx, rdx
    rcx = v5489;

    // 0x14219a588: mov r8, r15
    r8 = v4729;

    // 0x14219a58b: xor r8, rdi
    r8 = v5596;

    // 0x14219a592: mov rcx, r8
    rcx = v5618;

    // 0x14219a599: mov r9, r8
    r9 = v5618;

    // 0x14219a5d2: xor r15, rdi
    r15 = v5694;

    // 0x14219a5d9: mov rcx, r15
    rcx = v5703;

    // 0x14219a5e0: mov r9, r15
    r9 = v5703;

    // 0x14219a5fb: sub r9, rbx
    r9 = t165;

    // 0x14219a5fe: sub r9, r11
    r9 = t166;

    // 0x14219a60b: add r14, r9
    r14 = t167;

    // 0x14219a618: mov rax, qword ptr [rbp - 0x40]
    rax = v4752;

    // 0x14219a61c: mov r8, rax
    r8 = v5787;

    // 0x14219a61f: xor r8, rsi
    r8 = v5785;

    // 0x14219a626: mov rcx, r8
    rcx = v5798;

    // 0x14219a62d: mov rdi, r8
    rdi = v5798;

    // 0x14219a641: mov r10, rax
    r10 = v5787;

    // 0x14219a644: mov rdx, rax
    rdx = v5787;

    // 0x14219a647: xor r10, r9
    r10 = v5827;

    // 0x14219a64e: mov rcx, r10
    rcx = v5840;

    // 0x14219a655: mov rax, r10
    rax = v5840;

    // 0x14219a687: mov r8, rdx
    r8 = v5831;

    // 0x14219a68a: mov r15, rdx
    r15 = v5831;

    // 0x14219a68d: xor r8, rdi
    r8 = v5907;

    // 0x14219a694: mov rcx, r8
    rcx = v5920;

    // 0x14219a69b: mov r9, r8
    r9 = v5920;

    // 0x14219a6c7: mov r8, qword ptr [rbp - 0x20]
    r8 = v3120;

    // 0x14219a6d1: lea rdx, [r11 + r14]
    rdx = v5574;

    // 0x14219a6d5: add rdx, rbx
    rdx = t168;

    // 0x14219a6e2: sub r10, rdx
    r10 = t169;

    // 0x14219a701: mov r8, r15
    r8 = v5911;

    // 0x14219a704: xor r8, rdi
    r8 = v6044;

    // 0x14219a70b: mov rcx, r8
    rcx = v6055;

    // 0x14219a712: mov r9, r8
    r9 = v6055;

    // 0x14219a739: mov r9, rdi
    r9 = v6119;

    // 0x14219a746: mov r8, r15
    r8 = v5911;

    // 0x14219a749: xor r8, rdi
    r8 = v6123;

    // 0x14219a750: mov rcx, r8
    rcx = v6134;

    // 0x14219a757: mov r15, r8
    r15 = v6134;

    // 0x14219a779: mov rax, r15
    rax = v6183;

    // 0x14219a77c: sub rax, rbx
    rax = t170;

    // 0x14219a77f: sub rax, r11
    rax = t171;

    // 0x14219a782: sub rax, r14
    rax = v6211;

    // 0x14219a785: sub rax, r10
    rax = v6219;

    // 0x14219a792: add rcx, rax
    rcx = t172;

    // 0x14219a795: add rdx, qword ptr [rbp - 0xd8]
    rdx = t173;

    // 0x14219a79c: add rdx, r10
    rdx = v6245;

    // 0x14219a7a3: mov rsi, r9
    rsi = v6165;

    // 0x14219a7b4: add rdx, rax
    rdx = t174;

    // 0x14219a7b7: add rdx, rcx
    rdx = v6280;

    // 0x14219a7cb: mov rax, qword ptr [rbp - 0xa0]
    rax = v2792;

    // 0x14219a7f0: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3957;

    // 0x14219a7f7: xor rcx, r9
    rcx = t175;

    // 0x14219a7fa: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3840;

    // 0x14219a801: sub rdx, rcx
    rdx = t176;

    // 0x14219a804: mov rdi, rcx
    rdi = v6352;

    // 0x14219a80e: mov r10, qword ptr [rbp - 0x38]
    r10 = v5204;

    // 0x14219a812: mov rcx, r10
    rcx = v6382;

    // 0x14219a815: or rcx, qword ptr [rbp - 0x48]
    rcx = t177;

    // 0x14219a820: or rcx, qword ptr [rbp - 0x58]
    rcx = t178;

    // 0x14219a824: mov r8, rcx
    r8 = v6404;

    // 0x14219a836: mov rax, qword ptr [rbp - 0x60]
    rax = v4735;

    // 0x14219a83d: mov rcx, r8
    rcx = v6411;

    // 0x14219a840: imul rcx, rdx
    rcx = t179;

    // 0x14219a844: sub rax, rdi
    rax = t180;

    // 0x14219a847: sub rax, rcx
    rax = t181;

    // 0x14219a84a: sub rdx, rcx
    rdx = t182;

    // 0x14219a84d: add rcx, rdi
    rcx = t183;

    // 0x14219a850: or r12, qword ptr [rbp - 0x18]
    r12 = v5561;

    // 0x14219a858: imul rax, r12
    rax = v6464;

    // 0x14219a85c: add rcx, rax
    rcx = t184;

    // 0x14219a85f: sub rdx, rax
    rdx = t185;

    // 0x14219a862: mov rax, rdx
    rax = v6518;

    // 0x14219a865: or rsi, r13
    rsi = v6022;

    // 0x14219a873: add rax, rcx
    rax = v6510;

    // 0x14219a88b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3853;

    // 0x14219a88f: imul rcx, rsi
    rcx = t186;

    // 0x14219a893: mov bl, byte ptr [rbp - 0x88]
    rbx = t187;

    // 0x14219a899: or bl, byte ptr [rbp - 0x50]
    rbx = t188;

    // 0x14219a8a4: or r14, r10
    r14 = v6382;

    // 0x14219a8a7: imul r14, rsi
    r14 = t189;

    // 0x14219a8b5: mov r12, r14
    r12 = v6604;

    // 0x14219a8b8: imul r12, rdx
    r12 = t190;

    // 0x14219a8bc: add r12, rcx
    r12 = t191;

    // 0x14219a8bf: imul r14, rax
    r14 = t192;

    // 0x14219a8c7: imul rax, rsi
    rax = t193;

    // 0x14219a8d2: mov eax, r9d
    rax = t194;

    // 0x14219a8d5: and eax, 0x3bd1d8
    rax = t195;

    // 0x14219a8da: add eax, eax
    rax = t196;

    // 0x14219a8e1: lea edi, [r9 + rdx]
    rdi = t197;

    // 0x14219a8ea: and edi, esi
    rdi = t198;

    // 0x14219a8ec: neg eax
    rax = t199;

    // 0x14219a8ee: lea ecx, [r9 + rax]
    rcx = t200;

    // 0x14219a8f2: add ecx, 0x7bd1d8
    rcx = t201;

    // 0x14219a8f8: and ecx, esi
    rcx = t202;

    // 0x14219a8fa: mov r8, r9
    r8 = v6350;

    // 0x14219a8fd: shr r8, 0x17
    r8 = t203;

    // 0x14219a901: mov rbx, r9
    rbx = v6350;

    // 0x14219a904: mov rsi, r9
    rsi = v6350;

    // 0x14219a907: shr rbx, 0x16
    rbx = t204;

    // 0x14219a90b: and ebx, 0xb7901
    rbx = t205;

    // 0x14219a916: setb r11b
    r11 = t206;

    // 0x14219a91f: seta r10b
    r10 = t207;

    // 0x14219a923: add r8d, r11d
    r8 = t208;

    // 0x14219a92b: lea edx, [r8 + rax]
    rdx = t209;

    // 0x14219a92f: mov edi, edx
    rdi = t209;

    // 0x14219a931: sub edx, ebx
    rdx = t210;

    // 0x14219a933: sub edx, r10d
    rdx = t211;

    // 0x14219a936: mov r9d, edx
    r9 = t211;

    // 0x14219a939: shl rdx, 0x17
    rdx = t212;

    // 0x14219a93d: or rcx, rdx
    rcx = t213;

    // 0x14219a945: and edi, edx
    rdi = t214;

    // 0x14219a947: and r9d, edx
    r9 = t215;

    // 0x14219a94a: mov r15, rsi
    r15 = v6720;

    // 0x14219a94d: shr r15, 0x2e
    r15 = t216;

    // 0x14219a951: shr rsi, 0x2d
    rsi = t217;

    // 0x14219a955: and esi, 0x9fcb
    rsi = t218;

    // 0x14219a95f: setb dl
    rdx = t219;

    // 0x14219a96b: sete al
    rax = t220;

    // 0x14219a96e: and eax, r11d
    rax = t221;

    // 0x14219a971: or eax, edx
    rax = t222;

    // 0x14219a978: seta dl
    rdx = t223;

    // 0x14219a97d: add ebx, r10d
    rbx = t224;

    // 0x14219a980: sete dil
    rdi = t225;

    // 0x14219a984: and edi, r10d
    rdi = t226;

    // 0x14219a987: or edi, edx
    rdi = t227;

    // 0x14219a989: add edi, esi
    rdi = t228;

    // 0x14219a98b: add eax, r15d
    rax = t229;

    // 0x14219a98e: sub eax, edi
    rax = t230;

    // 0x14219a99a: and rcx, r10
    rcx = t231;

    // 0x14219a99d: add rcx, qword ptr [rbp - 0x88]
    rcx = t232;

    // 0x14219a9a4: add eax, 0x4fe5
    rax = t233;

    // 0x14219a9a9: shl rax, 0x2e
    rax = t234;

    // 0x14219a9ad: add rcx, rax
    rcx = t235;

    // 0x14219a9b0: mov rax, qword ptr [rbp - 0x68]
    rax = v3853;

    // 0x14219a9be: imul rax, rdx
    rax = t236;

    // 0x14219a9c2: add rcx, r14
    rcx = t237;

    // 0x14219a9c5: add rax, r14
    rax = t238;

    // 0x14219a9c8: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7039;

    // 0x14219a9cd: add r12, rcx
    r12 = t239;

    // 0x14219a9d0: sub rax, rcx
    rax = t240;

    // 0x14219a9d3: mov r11, qword ptr [rbp - 0xe8]
    r11 = v6528;

    // 0x14219a9de: add rax, r12
    rax = v7059;

    // 0x14219a9e5: mov rax, qword ptr [rbp - 0x148]
    rax = v3866;

    // 0x14219a9ec: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4714;

    // 0x14219a9f7: add rcx, rax
    rcx = v7100;

    // 0x14219a9fe: mov r12, qword ptr [rbp - 0x60]
    r12 = v4735;

    // 0x14219aa02: mov r14, r12
    r14 = v7135;

    // 0x14219aa05: mov rax, qword ptr [rbp - 0x150]
    rax = v3879;

    // 0x14219aa0c: sub r14, rax
    r14 = t241;

    // 0x14219aa13: add r14, rax
    r14 = v7139;

    // 0x14219aa16: mov rax, qword ptr [rbp - 0xa8]
    rax = v3676;

    // 0x14219aa1d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4699;

    // 0x14219aa21: sub rcx, rax
    rcx = t242;

    // 0x14219aa28: add rcx, rax
    rcx = v7161;

    // 0x14219aa39: mov rdx, r12
    rdx = v7135;

    // 0x14219aa74: or rax, r8
    rax = v7275;

    // 0x14219aac4: or rax, rsi
    rax = v7441;

    // 0x14219aac7: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5674;

    // 0x14219aae8: mov r15, r11
    r15 = v7075;

    // 0x14219aaeb: or rcx, r11
    rcx = v7075;

    // 0x14219aaee: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3892;

    // 0x14219aaf5: sub rdx, rax
    rdx = v7516;

    // 0x14219aafc: add rdx, rax
    rdx = v7455;

    // 0x14219ab06: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3905;

    // 0x14219ab21: mov r11, qword ptr [rbp - 0x18]
    r11 = v5561;

    // 0x14219ab25: or r13, r11
    r13 = v7569;

    // 0x14219ab28: or r13, qword ptr [rbp - 0x58]
    r13 = t243;

    // 0x14219ab2c: or r13, qword ptr [rbp - 0x100]
    r13 = t244;

    // 0x14219ab33: or r13, qword ptr [rbp - 0x20]
    r13 = v7585;

    // 0x14219ab37: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5734;

    // 0x14219ab3e: or r13, r10
    r13 = v7592;

    // 0x14219ab41: imul r13, rax
    r13 = t245;

    // 0x14219ab45: add r13, qword ptr [rbp - 0x108]
    r13 = t246;

    // 0x14219ab4c: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4729;

    // 0x14219ab53: mov rcx, rdi
    rcx = v7620;

    // 0x14219ab56: mov rax, qword ptr [rbp - 0x160]
    rax = v3918;

    // 0x14219ab5d: sub rcx, rax
    rcx = t247;

    // 0x14219ab64: add rcx, rax
    rcx = v7624;

    // 0x14219ab67: mov rax, qword ptr [rbp - 0xc8]
    rax = v3931;

    // 0x14219ab6e: mov r8, qword ptr [rbp - 0x140]
    r8 = v4669;

    // 0x14219ab75: sub r8, rax
    r8 = t248;

    // 0x14219ab7c: add r8, rax
    r8 = v7646;

    // 0x14219ab90: mov rsi, rdi
    rsi = v7620;

    // 0x14219ab93: mov r9, rdi
    r9 = v7620;

    // 0x14219abb5: mov r12, qword ptr [rbp - 0x168]
    r12 = v3674;

    // 0x14219abbc: mov rbx, qword ptr [rbp - 0x118]
    rbx = v6288;

    // 0x14219abc7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6550;

    // 0x14219abd3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7081;

    // 0x14219abdc: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7116;

    // 0x14219abea: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7177;

    // 0x14219abf6: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7530;

    // 0x14219ac35: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3944;

    // 0x14219ac3c: sub rax, rcx
    rax = t249;

    // 0x14219ac3f: add rax, r9
    rax = t250;

    // 0x14219ac42: mov r8, qword ptr [rbp - 0x10]
    r8 = v6488;

    // 0x14219ac46: imul rax, r8
    rax = v7920;

    // 0x14219ac4a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4654;

    // 0x14219ac51: sub rdx, rcx
    rdx = t251;

    // 0x14219ac54: add rcx, rax
    rcx = t252;

    // 0x14219ac57: sub rdx, rax
    rdx = t253;

    // 0x14219ac5e: add rdx, rcx
    rdx = v7944;

    // 0x14219ac69: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6352;

    // 0x14219ac70: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3957;

    // 0x14219ac77: sub rdx, rcx
    rdx = t254;

    // 0x14219ac7a: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6404;

    // 0x14219ac81: mov rax, rsi
    rax = v7995;

    // 0x14219ac84: mov r9, r11
    r9 = v7569;

    // 0x14219ac87: or rax, r11
    rax = t255;

    // 0x14219ac8a: or rax, r10
    rax = v8001;

    // 0x14219ac8d: imul rax, rdx
    rax = t256;

    // 0x14219ac91: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4684;

    // 0x14219ac98: sub rdx, rcx
    rdx = t257;

    // 0x14219ac9b: add rcx, rax
    rcx = t258;

    // 0x14219ac9e: sub rdx, rax
    rdx = t259;

    // 0x14219aca5: add rdx, rcx
    rdx = v8029;

    // 0x14219acb0: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3970;

    // 0x14219acb7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3676;

    // 0x14219acbe: sub rdx, rcx
    rdx = t260;

    // 0x14219acc1: imul rsi, rdx
    rsi = t261;

    // 0x14219acc5: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4752;

    // 0x14219acc9: mov rax, rdi
    rax = v8084;

    // 0x14219accc: sub rax, rcx
    rax = t262;

    // 0x14219accf: sub rax, rsi
    rax = t263;

    // 0x14219acd2: imul rax, r8
    rax = v8096;

    // 0x14219acd6: add rcx, rsi
    rcx = t264;

    // 0x14219acd9: sub rdx, rsi
    rdx = t265;

    // 0x14219acdc: add rcx, rax
    rcx = t266;

    // 0x14219acdf: sub rdx, rax
    rdx = t267;

    // 0x14219ace6: add rdx, rcx
    rdx = v8124;

    // 0x14219acfb: add rax, qword ptr [rbp - 0x80]
    rax = t268;

    // 0x14219acff: mov r11, qword ptr [rbp - 0x38]
    r11 = v5204;

    // 0x14219ad03: imul rax, r11
    rax = t269;

    // 0x14219ad07: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3827;

    // 0x14219ad0e: add rax, rsi
    rax = t270;

    // 0x14219ad11: mov rdx, rdi
    rdx = v8084;

    // 0x14219ad14: sub rdx, rax
    rdx = t271;

    // 0x14219ad21: add rcx, rdx
    rcx = t272;

    // 0x14219ad2e: add rdx, rax
    rdx = t273;

    // 0x14219ad35: add rdx, rcx
    rdx = v8211;

    // 0x14219ad7c: mov rdx, rsi
    rdx = v8179;

    // 0x14219ad7f: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3340;

    // 0x14219ad96: add rcx, rax
    rcx = v8300;

    // 0x14219adab: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5160;

    // 0x14219adaf: imul rax, rcx
    rax = v8327;

    // 0x14219adc4: imul rdi, rcx
    rdi = v8337;

    // 0x14219addc: imul rcx, r11
    rcx = t274;

    // 0x14219ade0: sub rdi, rcx
    rdi = t275;

    // 0x14219aded: add rdx, rdi
    rdx = t276;

    // 0x14219adf0: imul rdx, r9
    rdx = v8381;

    // 0x14219adf4: sub rdi, rdx
    rdi = t277;

    // 0x14219ae01: add rsi, rdi
    rsi = t278;

    // 0x14219ae08: sub rdi, rsi
    rdi = v8393;

    // 0x14219ae0b: mov r9, rdi
    r9 = v8415;

    // 0x14219ae18: add rdi, r9
    rdi = t279;

    // 0x14219ae22: add rax, rcx
    rax = t280;

    // 0x14219ae25: add rax, rdx
    rax = t281;

    // 0x14219ae28: add rax, rsi
    rax = v8455;

    // 0x14219ae2b: add rax, rdi
    rax = v8463;

    // 0x14219ae38: add rcx, rax
    rcx = t282;

    // 0x14219ae3b: add rcx, rbx
    rcx = t283;

    // 0x14219ae45: pop rbp
    rbp = v2057;

    // 0x140434342: mov rsp, r12
    rsp = v7762;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7777;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7790;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7803;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7153;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7827;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7840;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7612;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7638;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7662;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7964;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8049;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8144;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8529;

    // 0x14014ff7b: mov rax, rcx
    rax = v8523;

    // 0x14014ff88: mov r10, rsi
    r10 = v8657;

    // 0x14014ff8b: imul r10, r8
    r10 = t284;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8665;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t285;

    // 0x14014ff96: mov rcx, r10
    rcx = v8665;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t286;

    // 0x14014ff9d: shr rbx, cl
    rbx = t287;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8579;

    // 0x14014ffa3: xor rbx, r10
    rbx = t288;

    // 0x14014ffa6: imul rbx, r8
    rbx = t289;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t290;

    // 0x14014ffad: shl rax, 0x30
    rax = t291;

    // 0x14014ffb1: or rax, r9
    rax = v8714;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t292;

    // 0x14014ffc9: neg rcx
    rcx = t293;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t294;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t295;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t296;

    // 0x14014fff8: imul rdx, rbx
    rdx = t297;

    // 0x140150003: sub r9, rdx
    r9 = t298;

    // 0x140150006: mov rdx, rax
    rdx = v8721;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t299;
    *(uint8_t*)0x7fff001fee4e = t300;
    *(uint8_t*)0x7fff001fee4d = t301;
    *(uint8_t*)0x7fff001fee4c = t302;
    *(uint8_t*)0x7fff001fee4b = t303;
    *(uint8_t*)0x7fff001fee4a = t304;
    *(uint8_t*)0x7fff001fee49 = t305;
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
    *(uint8_t*)0x7fff001fee77 = t306;
    *(uint8_t*)0x7fff001fee76 = t307;
    *(uint8_t*)0x7fff001fee75 = t308;
    *(uint8_t*)0x7fff001fee74 = t309;
    *(uint8_t*)0x7fff001fee73 = t310;
    *(uint8_t*)0x7fff001fee72 = t311;
    *(uint8_t*)0x7fff001fee71 = t312;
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
    *(uint8_t*)0x7fff001fee97 = t313;
    *(uint8_t*)0x7fff001fee96 = t314;
    *(uint8_t*)0x7fff001fee95 = t315;
    *(uint8_t*)0x7fff001fee94 = t316;
    *(uint8_t*)0x7fff001fee93 = t317;
    *(uint8_t*)0x7fff001fee92 = t318;
    *(uint8_t*)0x7fff001fee91 = t319;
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
    *(uint8_t*)0x7fff001feecf = t320;
    *(uint8_t*)0x7fff001feece = t321;
    *(uint8_t*)0x7fff001feecd = t322;
    *(uint8_t*)0x7fff001feecc = t323;
    *(uint8_t*)0x7fff001feecb = t324;
    *(uint8_t*)0x7fff001feeca = t325;
    *(uint8_t*)0x7fff001feec9 = t326;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t327;
    *(uint8_t*)0x7fff001fee26 = t328;
    *(uint8_t*)0x7fff001fee25 = t329;
    *(uint8_t*)0x7fff001fee24 = t330;
    *(uint8_t*)0x7fff001fee23 = t331;
    *(uint8_t*)0x7fff001fee22 = t332;
    *(uint8_t*)0x7fff001fee21 = t333;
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
    *(uint8_t*)0x7fff001fef2f = t334;
    *(uint8_t*)0x7fff001fef2e = t335;
    *(uint8_t*)0x7fff001fef2d = t336;
    *(uint8_t*)0x7fff001fef2c = t337;
    *(uint8_t*)0x7fff001fef2b = t338;
    *(uint8_t*)0x7fff001fef2a = t339;
    *(uint8_t*)0x7fff001fef29 = t340;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t341;
    *(uint8_t*)0x7fff001fef3e = t342;
    *(uint8_t*)0x7fff001fef3d = t343;
    *(uint8_t*)0x7fff001fef3c = t344;
    *(uint8_t*)0x7fff001fef3b = t345;
    *(uint8_t*)0x7fff001fef3a = t346;
    *(uint8_t*)0x7fff001fef39 = t347;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t348;
    *(uint8_t*)0x7fff001fef46 = t349;
    *(uint8_t*)0x7fff001fef45 = t350;
    *(uint8_t*)0x7fff001fef44 = t351;
    *(uint8_t*)0x7fff001fef43 = t352;
    *(uint8_t*)0x7fff001fef42 = t353;
    *(uint8_t*)0x7fff001fef41 = t354;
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
    *(uint8_t*)0x7fff001fef67 = t355;
    *(uint8_t*)0x7fff001fef66 = t356;
    *(uint8_t*)0x7fff001fef65 = t357;
    *(uint8_t*)0x7fff001fef64 = t358;
    *(uint8_t*)0x7fff001fef63 = t359;
    *(uint8_t*)0x7fff001fef62 = t360;
    *(uint8_t*)0x7fff001fef61 = t361;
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
    *(uint8_t*)0x7fff001fef97 = t362;
    *(uint8_t*)0x7fff001fef96 = t363;
    *(uint8_t*)0x7fff001fef95 = t364;
    *(uint8_t*)0x7fff001fef94 = t365;
    *(uint8_t*)0x7fff001fef93 = t366;
    *(uint8_t*)0x7fff001fef92 = t367;
    *(uint8_t*)0x7fff001fef91 = t368;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t369;
    *(uint8_t*)0x7fff001fef9e = t370;
    *(uint8_t*)0x7fff001fef9d = t371;
    *(uint8_t*)0x7fff001fef9c = t372;
    *(uint8_t*)0x7fff001fef9b = t373;
    *(uint8_t*)0x7fff001fef9a = t374;
    *(uint8_t*)0x7fff001fef99 = t375;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t376;
    *(uint8_t*)0x7fff001fefb6 = t377;
    *(uint8_t*)0x7fff001fefb5 = t378;
    *(uint8_t*)0x7fff001fefb4 = t379;
    *(uint8_t*)0x7fff001fefb3 = t380;
    *(uint8_t*)0x7fff001fefb2 = t381;
    *(uint8_t*)0x7fff001fefb1 = t382;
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

    // 0x1404146fe: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417a43c6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417a43d7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142199c43: push rbp
    *(uint8_t*)0x7fff001fee37 = t355;
    *(uint8_t*)0x7fff001fee36 = t356;
    *(uint8_t*)0x7fff001fee35 = t357;
    *(uint8_t*)0x7fff001fee34 = t358;
    *(uint8_t*)0x7fff001fee33 = t359;
    *(uint8_t*)0x7fff001fee32 = t360;
    *(uint8_t*)0x7fff001fee31 = t361;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142199c62: cmp r8, rax
    *(bytes<0>*)<sym> = 0xff5834606cc3d966;

    // 0x142199c70: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2813;

    // 0x142199cb8: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v2876;

    // 0x142199d54: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v3030;

    // 0x142199d5f: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3045;

    // 0x142199d67: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3060;

    // 0x142199d6f: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v3075;

    // 0x142199d77: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3090;

    // 0x142199d7f: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3105;

    // 0x142199d90: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc2d5383832ac93f;

    // 0x142199d93: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142199da3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc2d5383832ac940;

    // 0x142199db9: lea r15d, [r9 + rcx]
    *(bytes<0>*)<sym> = t383;

    // 0x142199dc2: and r15d, edx
    *(bytes<0>*)<sym> = t384;

    // 0x142199dce: cmp r15d, ecx
    *(bytes<0>*)<sym> = t385;

    // 0x142199dd5: add edx, esi
    *(bytes<0>*)<sym> = t386;

    // 0x142199dea: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t387;

    // 0x142199df4: and edi, esi
    *(bytes<0>*)<sym> = t388;

    // 0x142199df6: add edi, ecx
    *(bytes<0>*)<sym> = t389;

    // 0x142199e3e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3340;

    // 0x142199e6c: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3155;

    // 0x142199ed4: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3120;

    // 0x142199edc: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3525;

    // 0x142199ee3: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3540;

    // 0x142199eeb: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v3559;

    // 0x142199ef2: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v3574;

    // 0x142199efa: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3593;

    // 0x142199f08: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0xf3;
    *(uint8_t*)0x7fff001fed96 = 0x3;
    *(uint8_t*)0x7fff001fed95 = 0x45;
    *(uint8_t*)0x7fff001fed94 = 0x23;
    *(uint8_t*)0x7fff001fed93 = 0xc2;
    *(uint8_t*)0x7fff001fed92 = 0x38;
    *(uint8_t*)0x7fff001fed91 = 0xf;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x142199f1c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3f89c8fb6285ac85;

    // 0x142199f32: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3f89c8fb6285ac86;

    // 0x142199f38: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3659;

    // 0x142199f47: mov r12d, r14d
    *(bytes<0>*)<sym> = t390;

    // 0x142199f4a: and r12d, edx
    *(bytes<0>*)<sym> = t391;

    // 0x142199f54: lea ecx, [r9 + r14]
    *(bytes<0>*)<sym> = t392;

    // 0x142199f58: and ecx, edx
    *(bytes<0>*)<sym> = t393;

    // 0x142199f5a: lea edi, [r9 + r14]
    *(bytes<0>*)<sym> = t392;

    // 0x142199f5e: add edi, 0x1e8
    *(bytes<0>*)<sym> = t394;

    // 0x142199f64: and edi, edx
    *(bytes<0>*)<sym> = t395;

    // 0x142199f69: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t396;
    *(uint8_t*)0x7fff001fed8e = t397;
    *(uint8_t*)0x7fff001fed8d = t398;
    *(uint8_t*)0x7fff001fed8c = t399;
    *(uint8_t*)0x7fff001fed8b = t400;
    *(uint8_t*)0x7fff001fed8a = t401;
    *(uint8_t*)0x7fff001fed89 = t402;
    *(uint64_t*)0x7fff001fed88 = v3676;

    // 0x142199f74: mov r8d, eax
    *(bytes<0>*)<sym> = t403;

    // 0x142199f77: and r8d, edx
    *(bytes<0>*)<sym> = t404;

    // 0x142199f83: cmp r12d, ecx
    *(bytes<0>*)<sym> = t405;

    // 0x142199f89: add esi, ebx
    *(bytes<0>*)<sym> = t406;

    // 0x142199f8b: lea r12d, [rsi + rax]
    *(bytes<0>*)<sym> = t407;

    // 0x142199f8f: and r12d, edx
    *(bytes<0>*)<sym> = t408;

    // 0x142199f92: cmp edi, ecx
    *(bytes<0>*)<sym> = t409;

    // 0x142199f94: adc eax, esi
    *(bytes<0>*)<sym> = t410;

    // 0x142199f96: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v3674;

    // 0x142199fa0: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x92;
    *(uint8_t*)0x7fff001fed5e = 0xb;
    *(uint8_t*)0x7fff001fed5d = 0x5d;
    *(uint8_t*)0x7fff001fed5c = 0x3f;
    *(uint8_t*)0x7fff001fed5b = 0xf2;
    *(uint8_t*)0x7fff001fed5a = 0x5b;
    *(uint8_t*)0x7fff001fed59 = 0x8f;
    *(uint64_t*)0x7fff001fed58 = v3827;

    // 0x142199fab: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t411;
    *(uint8_t*)0x7fff001fed86 = t412;
    *(uint8_t*)0x7fff001fed85 = t413;
    *(uint8_t*)0x7fff001fed84 = t414;
    *(uint8_t*)0x7fff001fed83 = t415;
    *(uint8_t*)0x7fff001fed82 = t416;
    *(uint8_t*)0x7fff001fed81 = t417;
    *(uint64_t*)0x7fff001fed80 = v3840;

    // 0x142199fb6: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t418;
    *(uint8_t*)0x7fff001fedce = t419;
    *(uint8_t*)0x7fff001fedcd = t420;
    *(uint8_t*)0x7fff001fedcc = t421;
    *(uint8_t*)0x7fff001fedcb = t422;
    *(uint8_t*)0x7fff001fedca = t423;
    *(uint8_t*)0x7fff001fedc9 = t424;
    *(uint64_t*)0x7fff001fedc8 = v3853;

    // 0x142199fbe: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v3866;

    // 0x142199fc9: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t425;
    *(uint8_t*)0x7fff001fece6 = t426;
    *(uint8_t*)0x7fff001fece5 = t427;
    *(uint8_t*)0x7fff001fece4 = t428;
    *(uint8_t*)0x7fff001fece3 = t429;
    *(uint8_t*)0x7fff001fece2 = t430;
    *(uint8_t*)0x7fff001fece1 = t431;
    *(uint64_t*)0x7fff001fece0 = v3879;

    // 0x142199fd7: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t432;
    *(uint8_t*)0x7fff001fed7e = t433;
    *(uint8_t*)0x7fff001fed7d = t434;
    *(uint8_t*)0x7fff001fed7c = t435;
    *(uint8_t*)0x7fff001fed7b = t436;
    *(uint8_t*)0x7fff001fed7a = t437;
    *(uint8_t*)0x7fff001fed79 = t438;
    *(uint64_t*)0x7fff001fed78 = v3892;

    // 0x142199fe5: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3905;

    // 0x142199ff3: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t439;
    *(uint8_t*)0x7fff001fecd6 = t440;
    *(uint8_t*)0x7fff001fecd5 = t441;
    *(uint8_t*)0x7fff001fecd4 = t442;
    *(uint8_t*)0x7fff001fecd3 = t443;
    *(uint8_t*)0x7fff001fecd2 = t444;
    *(uint8_t*)0x7fff001fecd1 = t445;
    *(uint64_t*)0x7fff001fecd0 = v3918;

    // 0x14219a001: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t446;
    *(uint8_t*)0x7fff001fed6e = t447;
    *(uint8_t*)0x7fff001fed6d = t448;
    *(uint8_t*)0x7fff001fed6c = t449;
    *(uint8_t*)0x7fff001fed6b = t450;
    *(uint8_t*)0x7fff001fed6a = t451;
    *(uint8_t*)0x7fff001fed69 = t452;
    *(uint64_t*)0x7fff001fed68 = v3931;

    // 0x14219a00f: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t453;
    *(uint8_t*)0x7fff001fecc6 = t454;
    *(uint8_t*)0x7fff001fecc5 = t455;
    *(uint8_t*)0x7fff001fecc4 = t456;
    *(uint8_t*)0x7fff001fecc3 = t457;
    *(uint8_t*)0x7fff001fecc2 = t458;
    *(uint8_t*)0x7fff001fecc1 = t459;
    *(uint64_t*)0x7fff001fecc0 = v3944;

    // 0x14219a01d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t460;
    *(uint8_t*)0x7fff001fed76 = t461;
    *(uint8_t*)0x7fff001fed75 = t462;
    *(uint8_t*)0x7fff001fed74 = t463;
    *(uint8_t*)0x7fff001fed73 = t464;
    *(uint8_t*)0x7fff001fed72 = t465;
    *(uint8_t*)0x7fff001fed71 = t466;
    *(uint64_t*)0x7fff001fed70 = v3957;

    // 0x14219a02b: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t467;
    *(uint8_t*)0x7fff001fecbe = t468;
    *(uint8_t*)0x7fff001fecbd = t469;
    *(uint8_t*)0x7fff001fecbc = t470;
    *(uint8_t*)0x7fff001fecbb = t471;
    *(uint8_t*)0x7fff001fecba = t472;
    *(uint8_t*)0x7fff001fecb9 = t473;
    *(uint64_t*)0x7fff001fecb8 = v3970;

    // 0x14219a047: mov qword ptr [r10 + r13], rcx
    *(uint8_t*)0x7fff001fed57 = 0xa;
    *(uint8_t*)0x7fff001fed56 = 0x56;
    *(uint8_t*)0x7fff001fed55 = 0x25;
    *(uint8_t*)0x7fff001fed54 = 0xec;
    *(uint8_t*)0x7fff001fed53 = 0x2;
    *(uint8_t*)0x7fff001fed52 = 0xbc;
    *(uint8_t*)0x7fff001fed51 = 0x83;
    *(uint64_t*)0x7fff001fed50 = v3983;

    // 0x14219a04b: and edx, eax
    *(bytes<0>*)<sym> = t474;

    // 0x14219a05f: cmp edx, r12d
    *(bytes<0>*)<sym> = t475;

    // 0x14219a068: cmp r8d, r12d
    *(bytes<0>*)<sym> = t476;

    // 0x14219a071: test esi, 0xffffff
    *(bytes<0>*)<sym> = t477;

    // 0x14219a07b: and r8d, ebx
    *(bytes<0>*)<sym> = t478;

    // 0x14219a07e: or r8d, eax
    *(bytes<0>*)<sym> = t479;

    // 0x14219a081: add r8d, r14d
    *(bytes<0>*)<sym> = t480;

    // 0x14219a260: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xa;
    *(uint8_t*)0x7fff001feda6 = 0x56;
    *(uint8_t*)0x7fff001feda5 = 0x25;
    *(uint8_t*)0x7fff001feda4 = 0xec;
    *(uint8_t*)0x7fff001feda3 = 0x2;
    *(uint8_t*)0x7fff001feda2 = 0xbc;
    *(uint8_t*)0x7fff001feda1 = 0x83;
    *(uint64_t*)0x7fff001feda0 = v4654;

    // 0x14219a26f: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xa;
    *(uint8_t*)0x7fff001fecf6 = 0x56;
    *(uint8_t*)0x7fff001fecf5 = 0x25;
    *(uint8_t*)0x7fff001fecf4 = 0xec;
    *(uint8_t*)0x7fff001fecf3 = 0x2;
    *(uint8_t*)0x7fff001fecf2 = 0xbc;
    *(uint8_t*)0x7fff001fecf1 = 0x83;
    *(uint64_t*)0x7fff001fecf0 = v4669;

    // 0x14219a27e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xa;
    *(uint8_t*)0x7fff001fed9e = 0x56;
    *(uint8_t*)0x7fff001fed9d = 0x25;
    *(uint8_t*)0x7fff001fed9c = 0xec;
    *(uint8_t*)0x7fff001fed9b = 0x2;
    *(uint8_t*)0x7fff001fed9a = 0xbc;
    *(uint8_t*)0x7fff001fed99 = 0x83;
    *(uint64_t*)0x7fff001fed98 = v4684;

    // 0x14219a28d: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4699;

    // 0x14219a299: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4714;

    // 0x14219a2b1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4735;

    // 0x14219a2c1: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4752;

    // 0x14219a2f4: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = t481;
    *(uint8_t*)0x7fff001ff00e = t482;
    *(uint8_t*)0x7fff001ff00d = t483;
    *(uint8_t*)0x7fff001ff00c = t484;
    *(uint8_t*)0x7fff001ff00b = t485;
    *(uint8_t*)0x7fff001ff00a = t486;
    *(uint8_t*)0x7fff001ff009 = t487;
    *(uint64_t*)0x7fff001ff008 = v4377;

    // 0x14219a30e: cmp r8, rax
    *(bytes<0>*)<sym> = t488;

    // 0x14219a343: and r8d, ebx
    *(bytes<0>*)<sym> = t489;

    // 0x14219a349: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t490;
    *(uint8_t*)0x7fff001fedde = t491;
    *(uint8_t*)0x7fff001feddd = t492;
    *(uint8_t*)0x7fff001feddc = t493;
    *(uint8_t*)0x7fff001feddb = t494;
    *(uint8_t*)0x7fff001fedda = t495;
    *(uint8_t*)0x7fff001fedd9 = t496;
    *(uint64_t*)0x7fff001fedd8 = v4900;

    // 0x14219a422: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5160;

    // 0x14219a442: and ecx, r8d
    *(bytes<0>*)<sym> = t497;

    // 0x14219a448: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t498;
    *(uint8_t*)0x7fff001fedfe = t499;
    *(uint8_t*)0x7fff001fedfd = t500;
    *(uint8_t*)0x7fff001fedfc = t501;
    *(uint8_t*)0x7fff001fedfb = t502;
    *(uint8_t*)0x7fff001fedfa = t503;
    *(uint8_t*)0x7fff001fedf9 = t504;
    *(uint64_t*)0x7fff001fedf8 = v5204;

    // 0x14219a478: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t505;
    *(uint8_t*)0x7fff001fedb6 = t506;
    *(uint8_t*)0x7fff001fedb5 = t507;
    *(uint8_t*)0x7fff001fedb4 = t508;
    *(uint8_t*)0x7fff001fedb3 = t509;
    *(uint8_t*)0x7fff001fedb2 = t510;
    *(uint8_t*)0x7fff001fedb1 = t511;
    *(uint64_t*)0x7fff001fedb0 = v5273;

    // 0x14219a529: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x72;
    *(uint8_t*)0x7fff001fedbe = 0x54;
    *(uint8_t*)0x7fff001fedbd = 0x28;
    *(uint8_t*)0x7fff001fedbc = 0x2c;
    *(uint8_t*)0x7fff001fedbb = 0xc9;
    *(uint8_t*)0x7fff001fedba = 0x7a;
    *(uint8_t*)0x7fff001fedb9 = 0x6a;
    *(uint64_t*)0x7fff001fedb8 = v5482;

    // 0x14219a544: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x9c;
    *(uint8_t*)0x7fff001fedc6 = 0xd7;
    *(uint8_t*)0x7fff001fedc5 = 0xcc;
    *(uint8_t*)0x7fff001fedc4 = 0x9c;
    *(uint8_t*)0x7fff001fedc3 = 0x66;
    *(uint8_t*)0x7fff001fedc2 = 0xdf;
    *(uint8_t*)0x7fff001fedc1 = 0x46;
    *(uint64_t*)0x7fff001fedc0 = v5522;

    // 0x14219a562: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5561;

    // 0x14219a581: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4729;

    // 0x14219a5bd: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0xf4;
    *(uint8_t*)0x7fff001fed0e = 0x61;
    *(uint8_t*)0x7fff001fed0d = 0x4;
    *(uint8_t*)0x7fff001fed0c = 0x2d;
    *(uint8_t*)0x7fff001fed0b = 0x87;
    *(uint8_t*)0x7fff001fed0a = 0xcc;
    *(uint8_t*)0x7fff001fed09 = 0xed;
    *(uint64_t*)0x7fff001fed08 = v5674;

    // 0x14219a6c0: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5734;

    // 0x14219a732: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa74a8f2fa996c6cc;

    // 0x14219a772: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0x80;
    *(uint8_t*)0x7fff001fed06 = 0xe4;
    *(uint8_t*)0x7fff001fed05 = 0x9b;
    *(uint8_t*)0x7fff001fed04 = 0x64;
    *(uint8_t*)0x7fff001fed03 = 0x23;
    *(uint8_t*)0x7fff001fed02 = 0x3b;
    *(uint8_t*)0x7fff001fed01 = 0xd4;
    *(uint64_t*)0x7fff001fed00 = v6183;

    // 0x14219a7a6: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6165;

    // 0x14219a7ba: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t512;
    *(uint8_t*)0x7fff001fed1e = t513;
    *(uint8_t*)0x7fff001fed1d = t514;
    *(uint8_t*)0x7fff001fed1c = t515;
    *(uint8_t*)0x7fff001fed1b = t516;
    *(uint8_t*)0x7fff001fed1a = t517;
    *(uint8_t*)0x7fff001fed19 = t518;
    *(uint64_t*)0x7fff001fed18 = v6288;

    // 0x14219a7d5: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x63;
    *(uint8_t*)0x7fff001fed3e = 0x33;
    *(uint8_t*)0x7fff001fed3d = 0xff;
    *(uint8_t*)0x7fff001fed3c = 0x97;
    *(uint8_t*)0x7fff001fed3b = 0x35;
    *(uint8_t*)0x7fff001fed3a = 0x3e;
    *(uint8_t*)0x7fff001fed39 = 0xbd;
    *(uint64_t*)0x7fff001fed38 = v6311;

    // 0x14219a7e9: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x61;
    *(uint8_t*)0x7fff001fed2e = 0x51;
    *(uint8_t*)0x7fff001fed2d = 0xc8;
    *(uint8_t*)0x7fff001fed2c = 0x95;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xd5;
    *(uint8_t*)0x7fff001fed29 = 0x7f;
    *(uint64_t*)0x7fff001fed28 = v6331;

    // 0x14219a807: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t519;
    *(uint8_t*)0x7fff001fed26 = t520;
    *(uint8_t*)0x7fff001fed25 = t521;
    *(uint8_t*)0x7fff001fed24 = t522;
    *(uint8_t*)0x7fff001fed23 = t523;
    *(uint8_t*)0x7fff001fed22 = t524;
    *(uint8_t*)0x7fff001fed21 = t525;
    *(uint64_t*)0x7fff001fed20 = v6352;

    // 0x14219a819: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t526;
    *(uint8_t*)0x7fff001fed36 = t527;
    *(uint8_t*)0x7fff001fed35 = t528;
    *(uint8_t*)0x7fff001fed34 = t529;
    *(uint8_t*)0x7fff001fed33 = t530;
    *(uint8_t*)0x7fff001fed32 = t531;
    *(uint8_t*)0x7fff001fed31 = t532;
    *(uint64_t*)0x7fff001fed30 = v6386;

    // 0x14219a827: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t533;
    *(uint8_t*)0x7fff001fed16 = t534;
    *(uint8_t*)0x7fff001fed15 = t535;
    *(uint8_t*)0x7fff001fed14 = t536;
    *(uint8_t*)0x7fff001fed13 = t537;
    *(uint8_t*)0x7fff001fed12 = t538;
    *(uint8_t*)0x7fff001fed11 = t539;
    *(uint64_t*)0x7fff001fed10 = v6404;

    // 0x14219a854: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6488;

    // 0x14219a868: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6528;

    // 0x14219a876: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t540;
    *(uint8_t*)0x7fff001fed86 = t541;
    *(uint8_t*)0x7fff001fed85 = t542;
    *(uint8_t*)0x7fff001fed84 = t543;
    *(uint8_t*)0x7fff001fed83 = t544;
    *(uint8_t*)0x7fff001fed82 = t545;
    *(uint8_t*)0x7fff001fed81 = t546;
    *(uint64_t*)0x7fff001fed80 = v6550;

    // 0x14219a8cb: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t547;
    *(uint8_t*)0x7fff001fedae = t548;
    *(uint8_t*)0x7fff001fedad = t549;
    *(uint8_t*)0x7fff001fedac = t550;
    *(uint8_t*)0x7fff001fedab = t551;
    *(uint8_t*)0x7fff001fedaa = t552;
    *(uint8_t*)0x7fff001feda9 = t553;
    *(uint64_t*)0x7fff001feda8 = v6630;

    // 0x14219a8d2: mov eax, r9d
    *(bytes<0>*)<sym> = t554;

    // 0x14219a8d5: and eax, 0x3bd1d8
    *(bytes<0>*)<sym> = t555;

    // 0x14219a8da: add eax, eax
    *(bytes<0>*)<sym> = t556;

    // 0x14219a8e1: lea edi, [r9 + rdx]
    *(bytes<0>*)<sym> = t557;

    // 0x14219a8ea: and edi, esi
    *(bytes<0>*)<sym> = t558;

    // 0x14219a8ec: neg eax
    *(bytes<0>*)<sym> = t559;

    // 0x14219a8ee: lea ecx, [r9 + rax]
    *(bytes<0>*)<sym> = t560;

    // 0x14219a8f2: add ecx, 0x7bd1d8
    *(bytes<0>*)<sym> = t561;

    // 0x14219a8f8: and ecx, esi
    *(bytes<0>*)<sym> = t562;

    // 0x14219a90b: and ebx, 0xb7901
    *(bytes<0>*)<sym> = t563;

    // 0x14219a914: cmp edi, edx
    *(bytes<0>*)<sym> = t564;

    // 0x14219a91d: cmp ecx, edi
    *(bytes<0>*)<sym> = t565;

    // 0x14219a923: add r8d, r11d
    *(bytes<0>*)<sym> = t566;

    // 0x14219a92b: lea edx, [r8 + rax]
    *(bytes<0>*)<sym> = t567;

    // 0x14219a931: sub edx, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x14219a933: sub edx, r10d
    *(bytes<0>*)<sym> = t569;

    // 0x14219a945: and edi, edx
    *(bytes<0>*)<sym> = t570;

    // 0x14219a947: and r9d, edx
    *(bytes<0>*)<sym> = t571;

    // 0x14219a955: and esi, 0x9fcb
    *(bytes<0>*)<sym> = t572;

    // 0x14219a95d: cmp edi, eax
    *(bytes<0>*)<sym> = t573;

    // 0x14219a964: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t574;

    // 0x14219a96e: and eax, r11d
    *(bytes<0>*)<sym> = t575;

    // 0x14219a971: or eax, edx
    *(bytes<0>*)<sym> = t576;

    // 0x14219a975: cmp r9d, edi
    *(bytes<0>*)<sym> = t577;

    // 0x14219a97d: add ebx, r10d
    *(bytes<0>*)<sym> = t578;

    // 0x14219a984: and edi, r10d
    *(bytes<0>*)<sym> = t579;

    // 0x14219a987: or edi, edx
    *(bytes<0>*)<sym> = t580;

    // 0x14219a989: add edi, esi
    *(bytes<0>*)<sym> = t581;

    // 0x14219a98b: add eax, r15d
    *(bytes<0>*)<sym> = t582;

    // 0x14219a98e: sub eax, edi
    *(bytes<0>*)<sym> = t583;

    // 0x14219a9a4: add eax, 0x4fe5
    *(bytes<0>*)<sym> = t584;

    // 0x14219a9e1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t585;
    *(uint8_t*)0x7fff001fedce = t586;
    *(uint8_t*)0x7fff001fedcd = t587;
    *(uint8_t*)0x7fff001fedcc = t588;
    *(uint8_t*)0x7fff001fedcb = t589;
    *(uint8_t*)0x7fff001fedca = t590;
    *(uint8_t*)0x7fff001fedc9 = t591;
    *(uint64_t*)0x7fff001fedc8 = v7081;

    // 0x14219a9fa: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x60;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x4;
    *(uint64_t*)0x7fff001fee08 = v7116;

    // 0x14219aa2b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t592;
    *(uint8_t*)0x7fff001fee06 = t593;
    *(uint8_t*)0x7fff001fee05 = t594;
    *(uint8_t*)0x7fff001fee04 = t595;
    *(uint8_t*)0x7fff001fee03 = t596;
    *(uint8_t*)0x7fff001fee02 = t597;
    *(uint8_t*)0x7fff001fee01 = t598;
    *(uint64_t*)0x7fff001fee00 = v7177;

    // 0x14219aa49: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219aa57: cmp eax, edi
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x14219aa88: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219aa9e: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219aaa8: cmp edi, edx
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x14219aaff: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7530;

    // 0x14219ab9e: cmp eax, edx
    *(bytes<0>*)<sym> = 0x4bc334;

    // 0x14219abb3: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x208bf8;

    // 0x14219abc3: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t599;
    *(uint8_t*)0x7fff001fee46 = t600;
    *(uint8_t*)0x7fff001fee45 = t601;
    *(uint8_t*)0x7fff001fee44 = t602;
    *(uint8_t*)0x7fff001fee43 = t603;
    *(uint8_t*)0x7fff001fee42 = t604;
    *(uint8_t*)0x7fff001fee41 = t605;
    *(uint64_t*)0x7fff001fee40 = v7764;

    // 0x14219abce: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t606;
    *(uint8_t*)0x7fff001fee4e = t607;
    *(uint8_t*)0x7fff001fee4d = t608;
    *(uint8_t*)0x7fff001fee4c = t609;
    *(uint8_t*)0x7fff001fee4b = t610;
    *(uint8_t*)0x7fff001fee4a = t611;
    *(uint8_t*)0x7fff001fee49 = t612;
    *(uint64_t*)0x7fff001fee48 = v7777;

    // 0x14219abd7: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t613;
    *(uint8_t*)0x7fff001fee76 = t614;
    *(uint8_t*)0x7fff001fee75 = t615;
    *(uint8_t*)0x7fff001fee74 = t616;
    *(uint8_t*)0x7fff001fee73 = t617;
    *(uint8_t*)0x7fff001fee72 = t618;
    *(uint8_t*)0x7fff001fee71 = t619;
    *(uint64_t*)0x7fff001fee70 = v7790;

    // 0x14219abe0: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7803;

    // 0x14219abe5: mov qword ptr [r12 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t620;
    *(uint8_t*)0x7fff001fee96 = t621;
    *(uint8_t*)0x7fff001fee95 = t622;
    *(uint8_t*)0x7fff001fee94 = t623;
    *(uint8_t*)0x7fff001fee93 = t624;
    *(uint8_t*)0x7fff001fee92 = t625;
    *(uint8_t*)0x7fff001fee91 = t626;
    *(uint64_t*)0x7fff001fee90 = v7153;

    // 0x14219abee: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t627;
    *(uint8_t*)0x7fff001feece = t628;
    *(uint8_t*)0x7fff001feecd = t629;
    *(uint8_t*)0x7fff001feecc = t630;
    *(uint8_t*)0x7fff001feecb = t631;
    *(uint8_t*)0x7fff001feeca = t632;
    *(uint8_t*)0x7fff001feec9 = t633;
    *(uint64_t*)0x7fff001feec8 = v7827;

    // 0x14219abfd: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7840;

    // 0x14219ac05: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t634;
    *(uint8_t*)0x7fff001fef36 = t635;
    *(uint8_t*)0x7fff001fef35 = t636;
    *(uint8_t*)0x7fff001fef34 = t637;
    *(uint8_t*)0x7fff001fef33 = t638;
    *(uint8_t*)0x7fff001fef32 = t639;
    *(uint8_t*)0x7fff001fef31 = t640;
    *(uint64_t*)0x7fff001fef30 = v7612;

    // 0x14219ac0d: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t641;
    *(uint8_t*)0x7fff001fef3e = t642;
    *(uint8_t*)0x7fff001fef3d = t643;
    *(uint8_t*)0x7fff001fef3c = t644;
    *(uint8_t*)0x7fff001fef3b = t645;
    *(uint8_t*)0x7fff001fef3a = t646;
    *(uint8_t*)0x7fff001fef39 = t647;
    *(uint64_t*)0x7fff001fef38 = v7638;

    // 0x14219ac1c: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t648;
    *(uint8_t*)0x7fff001fef66 = t649;
    *(uint8_t*)0x7fff001fef65 = t650;
    *(uint8_t*)0x7fff001fef64 = t651;
    *(uint8_t*)0x7fff001fef63 = t652;
    *(uint8_t*)0x7fff001fef62 = t653;
    *(uint8_t*)0x7fff001fef61 = t654;
    *(uint64_t*)0x7fff001fef60 = v7662;

    // 0x14219ac61: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t655;
    *(uint8_t*)0x7fff001fef96 = t656;
    *(uint8_t*)0x7fff001fef95 = t657;
    *(uint8_t*)0x7fff001fef94 = t658;
    *(uint8_t*)0x7fff001fef93 = t659;
    *(uint8_t*)0x7fff001fef92 = t660;
    *(uint8_t*)0x7fff001fef91 = t661;
    *(uint64_t*)0x7fff001fef90 = v7964;

    // 0x14219aca8: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t662;
    *(uint8_t*)0x7fff001fef9e = t663;
    *(uint8_t*)0x7fff001fef9d = t664;
    *(uint8_t*)0x7fff001fef9c = t665;
    *(uint8_t*)0x7fff001fef9b = t666;
    *(uint8_t*)0x7fff001fef9a = t667;
    *(uint8_t*)0x7fff001fef99 = t668;
    *(uint64_t*)0x7fff001fef98 = v8049;

    // 0x14219ace9: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t669;
    *(uint8_t*)0x7fff001fefb6 = t670;
    *(uint8_t*)0x7fff001fefb5 = t671;
    *(uint8_t*)0x7fff001fefb4 = t672;
    *(uint8_t*)0x7fff001fefb3 = t673;
    *(uint8_t*)0x7fff001fefb2 = t674;
    *(uint8_t*)0x7fff001fefb1 = t675;
    *(uint64_t*)0x7fff001fefb0 = v8144;

    // 0x14219ad38: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t676;
    *(uint8_t*)0x7fff001fefde = t677;
    *(uint8_t*)0x7fff001fefdd = t678;
    *(uint8_t*)0x7fff001fefdc = t679;
    *(uint8_t*)0x7fff001fefdb = t680;
    *(uint8_t*)0x7fff001fefda = t681;
    *(uint8_t*)0x7fff001fefd9 = t682;
    *(uint64_t*)0x7fff001fefd8 = v8223;

    // 0x14219ad5e: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8253;

    // 0x14219ad99: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8308;

    // 0x140434345: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x43;
    *(uint64_t*)0x7fff001fee38 = 0x14043434a;

    // 0x140434352: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x43;
    *(uint64_t*)0x7fff001feff8 = 0x140434356;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t683;
    *(uint8_t*)0x7fff001feff6 = t684;
    *(uint8_t*)0x7fff001feff5 = t685;
    *(uint8_t*)0x7fff001feff4 = t686;
    *(uint8_t*)0x7fff001feff3 = t687;
    *(uint8_t*)0x7fff001feff2 = t688;
    *(uint8_t*)0x7fff001feff1 = t689;
    *(uint64_t*)0x7fff001feff0 = v8535;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t690;
    *(uint8_t*)0x7fff001fefee = t691;
    *(uint8_t*)0x7fff001fefed = t692;
    *(uint8_t*)0x7fff001fefec = t693;
    *(uint8_t*)0x7fff001fefeb = t694;
    *(uint8_t*)0x7fff001fefea = t695;
    *(uint8_t*)0x7fff001fefe9 = t696;
    *(uint64_t*)0x7fff001fefe8 = v8543;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t697;
    *(uint8_t*)0x7fff001fefe6 = t698;
    *(uint8_t*)0x7fff001fefe5 = t699;
    *(uint8_t*)0x7fff001fefe4 = t700;
    *(uint8_t*)0x7fff001fefe3 = t701;
    *(uint8_t*)0x7fff001fefe2 = t702;
    *(uint8_t*)0x7fff001fefe1 = t703;
    *(uint64_t*)0x7fff001fefe0 = v8575;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t704;
    *(uint8_t*)0x7fff001fefde = t705;
    *(uint8_t*)0x7fff001fefdd = t706;
    *(uint8_t*)0x7fff001fefdc = t707;
    *(uint8_t*)0x7fff001fefdb = t708;
    *(uint8_t*)0x7fff001fefda = t709;
    *(uint8_t*)0x7fff001fefd9 = t710;
    *(uint64_t*)0x7fff001fefd8 = v8573;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x36945e1732a96a32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x36945e1732a96a34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x36945e1732a96a36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x36945e1732a96a38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x36945e1732a96a3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x36945e1732a96a3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x36945e1732a96a3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x36945e1732a96a40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x36945e1732a96a42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x36945e1732a96a44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x36945e1732a96a46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x36945e1732a96a48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x36945e1732a96a4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x36945e1732a96a4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x36945e1732a96a4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x36945e1732a96a50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x36945e1732a96a52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x36945e1732a96a54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x36945e1732a96a56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x36945e1732a96a58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x36945e1732a96a5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x36945e1732a96a5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x36945e1732a96a5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x36945e1732a96a60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x36945e1732a96a62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x36945e1732a96a64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x36945e1732a96a66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x36945e1732a96a68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x36945e1732a96a6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x36945e1732a96a6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x36945e1732a96a6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x36945e1732a96a70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x36945e1732a96a72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x36945e1732a96a74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x36945e1732a96a76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x36945e1732a96a78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x36945e1732a96a7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x36945e1732a96a7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x36945e1732a96a7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x36945e1732a96a80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x36945e1732a96a82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x36945e1732a96a84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x36945e1732a96a86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;
```
