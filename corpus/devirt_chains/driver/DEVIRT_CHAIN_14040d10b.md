# Devirtualized pseudocode — chain driver_14040d10b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040d10b` |
| seed | `0xedfc575fc133a8e4` |
| insns_emulated | `4000` |
| expected_insns | `2151` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd253be` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2026 |
| raw mem_writes | 5519 |
| stmts after lifting | 4125 |
| constant-only writes before fold | 2255 |
| constant-only writes after fold  | 2255 |
| byte-stores coalesced | 199 |
| stmts killed by DCE | 1520 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.48 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd253c0
```

## CSE common sub-expressions

```
    t1 = (v3019 ^ v3017)
    t2 = (v3021 * v3017)
    t3 = (v3032 >> 0x3c)
    t4 = (v3041 >> 0x20)
    t5 = (v3043 >> (zext<64>(extract<7:0>(v3034)) & 0x3f))
    t6 = (v3050 ^ v3028)
    t7 = (v3069 * v3017)
    t8 = (v3082 ^ v3080)
    t9 = (v3084 * v3080)
   t10 = (v3095 >> 0x3c)
   t11 = (v3104 >> 0x20)
   t12 = (v3106 >> (zext<64>(extract<7:0>(v3097)) & 0x3f))
   t13 = (v3113 ^ v3091)
   t14 = (v3120 * v3080)
   t15 = (v3127 ^ v3076)
   t16 = (v3140 ^ v3138)
   t17 = (v3142 * v3138)
   t18 = (v3153 >> 0x3c)
   t19 = (v3162 >> 0x20)
   t20 = (v3164 >> (zext<64>(extract<7:0>(v3155)) & 0x3f))
   t21 = (v3178 ^ v3131)
   t22 = (v3171 ^ v3149)
   t23 = (v3187 * v3138)
   t24 = (v3194 ^ v3076)
   t25 = (v3216 ^ v3198)
   t26 = (v3218 | v3180)
   t27 = concat(0x0, ((v3271 == 1) ? 0x1 : 0x0))
   t28 = (v3277 ^ v3275)
   t29 = (v3279 * v3275)
   t30 = (v3290 >> 0x3c)
   t31 = (v3299 >> 0x20)
   t32 = (v3301 >> (zext<64>(extract<7:0>(v3292)) & 0x3f))
   t33 = (v3308 ^ v3286)
   t34 = (v3315 * v3275)
   t35 = (v3322 ^ v3076)
   t36 = concat(0x0, ((v3341 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3347)
   t38 = (v3370 ^ v3368)
   t39 = (v3372 * v3368)
   t40 = (v3383 >> 0x3c)
   t41 = (v3392 >> 0x20)
   t42 = (v3394 >> (zext<64>(extract<7:0>(v3385)) & 0x3f))
   t43 = (v3410 ^ v3408)
   t44 = (v3412 * v3408)
   t45 = (v3423 >> 0x3c)
   t46 = (v3443 >> 0x20)
   t47 = (v3445 >> (zext<64>(extract<7:0>(v3425)) & 0x3f))
   t48 = (v3401 ^ v3379)
   t49 = (v3459 * v3368)
   t50 = (v3452 ^ v3419)
   t51 = (v3470 * v3408)
   t52 = (v3466 ^ v3477)
   t53 = (v3488 ^ v3481)
   t54 = (v3510 ^ v3497)
   t55 = (v3512 * v3497)
   t56 = (v3523 >> 0x3c)
   t57 = (v3532 >> 0x20)
   t58 = (v3534 >> (zext<64>(extract<7:0>(v3525)) & 0x3f))
   t59 = (v3541 ^ v3519)
   t60 = (v3548 * v3497)
   t61 = (v3555 ^ v3477)
   t62 = (v3566 ^ v3559)
   t63 = (v3577 ^ v3575)
   t64 = (v3579 * v3575)
   t65 = (v3590 >> 0x3c)
   t66 = (v3599 >> 0x20)
   t67 = (v3601 >> (zext<64>(extract<7:0>(v3592)) & 0x3f))
   t68 = (v3568 | v3490)
   t69 = (v3608 ^ v3586)
   t70 = (v3622 * v3575)
   t71 = (v3629 ^ v3477)
   t72 = (v3640 ^ v3633)
   t73 = (v3642 | v3615)
   t74 = concat(0x0, ((v3692 == 1) ? 0x1 : 0x0))
   t75 = (v3698 ^ v3696)
   t76 = (v3700 * v3696)
   t77 = (v3711 >> 0x3c)
   t78 = (v3720 >> 0x20)
   t79 = (v3722 >> (zext<64>(extract<7:0>(v3713)) & 0x3f))
   t80 = (v3729 ^ v3707)
   t81 = (v3745 ^ v3743)
   t82 = (v3747 * v3743)
   t83 = (v3758 >> 0x3c)
   t84 = (v3767 >> 0x20)
   t85 = (v3769 >> (zext<64>(extract<7:0>(v3760)) & 0x3f))
   t86 = (v3736 * v3696)
   t87 = (v3776 ^ v3754)
   t88 = (v3787 * v3743)
   t89 = (v3783 ^ v3794)
   t90 = (v3807 ^ v3805)
   t91 = (v3809 * v3805)
   t92 = (v3820 >> 0x3c)
   t93 = (v3829 >> 0x20)
   t94 = (v3831 >> (zext<64>(extract<7:0>(v3822)) & 0x3f))
   t95 = (v3845 ^ v3798)
   t96 = (v3838 ^ v3816)
   t97 = (v3854 * v3805)
   t98 = (v3861 ^ v3794)
   t99 = (v3872 ^ v3865)
  t100 = (v3874 | v3847)
  t101 = concat(extract<63:8>(v3912), ((v3917 == 1) ? 0x1 : 0x0))
  t102 = (v3923 ^ v3921)
  t103 = (v3925 * v3921)
  t104 = (v3936 >> 0x3c)
  t105 = (v3945 >> 0x20)
  t106 = (v3947 >> (zext<64>(extract<7:0>(v3938)) & 0x3f))
  t107 = (v3954 ^ v3932)
  t108 = (v3961 * v3921)
  t109 = concat(extract<63:8>(v3912), 0x0)
  t110 = (v3968 ^ v3794)
  t111 = concat(0x0, ((v3994 == 1) ? 0x1 : 0x0))
  t112 = (v4022 ^ v4020)
  t113 = (v4024 * v4020)
  t114 = (v4035 >> 0x3c)
  t115 = (v4044 >> 0x20)
  t116 = (v4046 >> (zext<64>(extract<7:0>(v4037)) & 0x3f))
  t117 = (v4062 ^ v4060)
  t118 = (v4064 * v4060)
  t119 = (v4075 >> 0x3c)
  t120 = (v4084 >> 0x20)
  t121 = (v4086 >> (zext<64>(extract<7:0>(v4077)) & 0x3f))
  t122 = (v4053 ^ v4031)
  t123 = (v4100 * v4020)
  t124 = (v4093 ^ v4071)
  t125 = (v4111 * v4060)
  t126 = (v4118 ^ v4107)
  t127 = (v4129 ^ v4122)
  t128 = (v4140 ^ v4138)
  t129 = (v4142 * v4138)
  t130 = (v4153 >> 0x3c)
  t131 = (v4162 >> 0x20)
  t132 = (v4164 >> (zext<64>(extract<7:0>(v4155)) & 0x3f))
  t133 = (v4171 ^ v4149)
  t134 = (v4178 * v4138)
  t135 = (v4185 ^ v4107)
  t136 = (v4196 ^ v4189)
  t137 = (v4198 | v4131)
  t138 = concat(extract<63:8>(v4131), ((v4221 == 1) ? 0x1 : 0x0))
  t139 = (v4227 ^ v4225)
  t140 = (v4229 * v4225)
  t141 = (v4240 >> 0x3c)
  t142 = (v4249 >> 0x20)
  t143 = (v4251 >> (zext<64>(extract<7:0>(v4242)) & 0x3f))
  t144 = (v4258 ^ v4236)
  t145 = (v4265 * v4225)
  t146 = concat(extract<63:8>(v4131), 0x0)
  t147 = (v4272 ^ v4107)
  t148 = concat(0x0, ((v4300 == 1) ? 0x1 : 0x0))
  t149 = (v4420 * v4402)
  t150 = (v4426 + v4422)
  t151 = (v4436 * v2057)
  t152 = (v5103 ^ v5101)
  t153 = (v5105 * v5101)
  t154 = (v5116 >> 0x3c)
  t155 = (v5125 >> 0x20)
  t156 = (v5127 >> (zext<64>(extract<7:0>(v5118)) & 0x3f))
  t157 = (v5134 ^ v5112)
  t158 = (v5141 * v5101)
  t159 = (v5148 ^ v3076)
  t160 = (v5159 + v5152)
  t161 = (v5171 ^ v5169)
  t162 = (v5173 * v5169)
  t163 = (v5184 >> 0x3c)
  t164 = (v5193 >> 0x20)
  t165 = (v5195 >> (zext<64>(extract<7:0>(v5186)) & 0x3f))
  t166 = (v5202 ^ v5180)
  t167 = (v5209 * v5169)
  t168 = (v5216 ^ v3477)
  t169 = (v5161 * v3348)
  t170 = (v5231 - v5227)
  t171 = (v5253 - v5245)
  t172 = (v5263 + v5255)
  t173 = (v5275 ^ v5273)
  t174 = (v5277 * v5273)
  t175 = (v5288 >> 0x3c)
  t176 = (v5297 >> 0x20)
  t177 = (v5299 >> (zext<64>(extract<7:0>(v5290)) & 0x3f))
  t178 = (v5306 ^ v5284)
  t179 = (v5325 * v5273)
  t180 = (v5332 ^ v3794)
  t181 = (v5343 - v5317)
  t182 = (v5357 - v5317)
  t183 = (v5375 + v5367)
  t184 = (v2872 ^ v5385)
  t185 = (v5387 * v5385)
  t186 = (v5398 >> 0x3c)
  t187 = (v5407 >> 0x20)
  t188 = (v5409 >> (zext<64>(extract<7:0>(v5400)) & 0x3f))
  t189 = (v5416 ^ v5394)
  t190 = (v5423 * v5385)
  t191 = (v5430 ^ v4107)
  t192 = (v5434 - v5317)
  t193 = (v5481 - v5449)
  t194 = (v5503 + v5495)
  t195 = (v5449 + v4683)
  t196 = (v5529 + v5521)
  t197 = (v5598 * v5600)
  t198 = (v5606 + v5602)
  t199 = (v4696 - v5616)
  t200 = (v5608 * v5643)
  t201 = (v5643 - v5616)
  t202 = (v5649 - v5639)
  t203 = (v5618 - v5639)
  t204 = (v5639 + v5616)
  t205 = (v5616 - v5777)
  t206 = (v5792 + v5784)
  t207 = (v5794 * v5600)
  t208 = (v6033 - v6025)
  t209 = (v6035 + v6043)
  t210 = (v6059 - v6053)
  t211 = (v6067 + v6043)
  t212 = (v6045 - v6053)
  t213 = (v6053 + v6025)
  t214 = (v6125 + v6117)
  t215 = (v6154 + v5220)
  t216 = (v6178 + v6170)
  t217 = (v6253 * v6255)
  t218 = (v6261 * v6255)
  t219 = (v6267 + v6263)
  t220 = (v6289 + v6281)
  t221 = (v6311 + v6303)
  t222 = (v6333 + v6325)
  t223 = (v6355 + v6347)
  t224 = (v6377 + v6369)
  t225 = (v6257 + v4711)
  t226 = (v6447 + v6439)
  t227 = (v6449 + v5543)
  t228 = (v7202 - v7193)
  t229 = (v7405 + v7386)
  t230 = (v8997 + v7724)
  t231 = (v9420 ^ v9416)
  t232 = (v9422 * v9416)
  t233 = (v9433 >> 0x3c)
  t234 = (v9442 >> 0x20)
  t235 = (v9444 >> (zext<64>(extract<7:0>(v9435)) & 0x3f))
  t236 = (v9451 ^ v9429)
  t237 = (v9478 * v9416)
  t238 = (v9491 ^ v9489)
  t239 = (v9493 * v9489)
  t240 = (v9504 >> 0x3c)
  t241 = (v9513 >> 0x20)
  t242 = (v9515 >> (zext<64>(extract<7:0>(v9506)) & 0x3f))
  t243 = (v9522 ^ v9500)
  t244 = (v9529 * v9489)
  t245 = (v9485 ^ v9536)
  t246 = (v9557 ^ v9550)
  t247 = concat(0x0, ((v9571 == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v9586)
  t249 = (v9598 ^ v9596)
  t250 = (v9600 * v9596)
  t251 = (v9611 >> 0x3c)
  t252 = (v9620 >> 0x20)
  t253 = (v9622 >> (zext<64>(extract<7:0>(v9613)) & 0x3f))
  t254 = (v9629 ^ v9607)
  t255 = (v9636 * v9596)
  t256 = (v9643 ^ v9536)
  t257 = (v9654 ^ v9647)
  t258 = concat(0x0, ((v9661 == 1) ? 0x1 : 0x0))
  t259 = (v9682 ^ v9680)
  t260 = (v9684 * v9680)
  t261 = (v9695 >> 0x3c)
  t262 = (v9704 >> 0x20)
  t263 = (v9706 >> (zext<64>(extract<7:0>(v9697)) & 0x3f))
  t264 = (v9713 ^ v9691)
  t265 = (v9720 * v9680)
  t266 = (v9727 ^ v9536)
  t267 = zext<?>(v9738)
  t268 = concat(extract<63:8>(v9739), (((v9661 == 1) ? 0x1 : 0x0) & ((v9571 == 1) ? 0x1 : 0x0)))
  t269 = (v9748 ^ v9731)
  t270 = concat(0x0, ((v9755 == 1) ? 0x1 : 0x0))
  t271 = zext<?>(v9780)
  t272 = zext<?>(v9783)
  t273 = zext<?>(v9835)
  t274 = (v9542 * v9843)
  t275 = (v9931 - v9918)
  t276 = concat(extract<63:8>(v9843), 0x0)
  t277 = (v9954 + v9918)
  t278 = (v10234 - v10226)
  t279 = (v10244 + v10236)
  t280 = zext<?>(v10254)
  t281 = concat(extract<63:8>(v10255), 0x0)
  t282 = (v10297 ^ v10293)
  t283 = (v10299 * v10293)
  t284 = (v10310 >> 0x3c)
  t285 = (v10319 >> 0x20)
  t286 = (v10321 >> (zext<64>(extract<7:0>(v10312)) & 0x3f))
  t287 = (v10328 ^ v10306)
  t288 = (v10347 * v10293)
  t289 = (v10360 ^ v10358)
  t290 = (v10364 * v10358)
  t291 = (v10375 >> 0x3c)
  t292 = (v10384 >> 0x20)
  t293 = (v10386 >> (zext<64>(extract<7:0>(v10377)) & 0x3f))
  t294 = (v10393 ^ v10371)
  t295 = (v10400 * v10358)
  t296 = (v10422 - v10339)
  t297 = (v10407 ^ v10354)
  t298 = (v10472 ^ v10470)
  t299 = (v10474 * v10470)
  t300 = (v10485 >> 0x3c)
  t301 = (v10494 >> 0x20)
  t302 = (v10496 >> (zext<64>(extract<7:0>(v10487)) & 0x3f))
  t303 = (v10503 ^ v10481)
  t304 = (v10510 * v10470)
  t305 = (v10517 ^ v10354)
  t306 = concat(0x140003d, ((v10536 == 1) ? 0x1 : 0x0))
  t307 = (v10546 ^ v10544)
  t308 = (v10548 * v10544)
  t309 = (v10559 >> 0x3c)
  t310 = (v10568 >> 0x20)
  t311 = (v10570 >> (zext<64>(extract<7:0>(v10561)) & 0x3f))
  t312 = (v10577 ^ v10555)
  t313 = (v10584 * v10544)
  t314 = (v10591 ^ v10354)
  t315 = concat(0x0, ((v10610 == 1) ? 0x1 : 0x0))
  t316 = (v10620 ^ v10618)
  t317 = (v10622 * v10618)
  t318 = (v10633 >> 0x3c)
  t319 = (v10642 >> 0x20)
  t320 = (v10644 >> (zext<64>(extract<7:0>(v10635)) & 0x3f))
  t321 = (v10651 ^ v10629)
  t322 = (v10658 * v10618)
  t323 = (v10665 ^ v10354)
  t324 = (v10687 - v10339)
  t325 = (v10747 + v10697)
  t326 = concat(0x140003d, (((v10536 == 1) ? 0x1 : 0x0) & ((v10464 == 1) ? 0x1 : 0x0)))
  t327 = concat(0x140003d, ((((v10536 == 1) ? 0x1 : 0x0) & ((v10464 == 1) ? 0x1 : 0x0)) & ((v10610 == 1) ? 0x1 : 0x0)))
  t328 = zext<?>(v10834)
  t329 = (v10880 - v10872)
  t330 = (v11169 - v10339)
  t331 = (v11208 + v11200)
  t332 = (v10872 + v7659)
  t333 = (v11234 + v11226)
  t334 = (v11709 * v11753)
  t335 = (v11745 - v11755)
  t336 = (v11780 - v11755)
  t337 = (v11782 - v11776)
  t338 = (v11790 + v11705)
  t339 = (v11815 - v11755)
  t340 = (v11840 - v11776)
  t341 = (v11864 + v11856)
  t342 = (v11755 + v8707)
  t343 = (v11874 + v11776)
  t344 = (v11950 + v11952)
  t345 = (v11966 + v7737)
  t346 = (v11954 + v11942)
  t347 = (v12009 * v11982)
  t348 = (v11974 - v12011)
  t349 = (v12001 - v12011)
  t350 = (v12011 + v12023)
  t351 = (v12027 - v12023)
  t352 = (v11982 - v12035)
  t353 = (v12086 + v12078)
  t354 = (v12096 + v12035)
  t355 = (v12189 - v12193)
  t356 = (v12203 + v12195)
  t357 = (v12205 * v11753)
  t358 = (v12217 * v12193)
  t359 = (v12219 - v12213)
  t360 = (v12242 + v12213)
  t361 = (v12246 + v12193)
  t362 = -(v12246)
  t363 = (v12326 | v9566)
  t364 = (v12328 | v9656)
  t365 = concat(0x0, ((v12347 == 0) ? 0x1 : 0x0))
  t366 = zext<?>(v12409)
  t367 = zext<?>(v12417)
  t368 = zext<?>(v12432)
  t369 = zext<?>(v12435)
  t370 = zext<?>(v12443)
  t371 = (v12467 >> 0x16)
  t372 = zext<?>(v12476)
  t373 = zext<?>(v12479)
  t374 = zext<?>(v12487)
  t375 = zext<?>(v12490)
  t376 = concat(0x0, (((~(v12524) & ~(v12528)) == 1) ? 0x1 : 0x0))
  t377 = zext<?>(v12542)
  t378 = zext<?>(v12558)
  t379 = zext<?>(v12567)
  t380 = (v12559 << 0x16)
  t381 = (v12596 >> 0x2c)
  t382 = zext<?>(v12607)
  t383 = concat(0x0, (((~(v12679) & ~(v12683)) == 1) ? 0x1 : 0x0))
  t384 = zext<?>(v12687)
  t385 = zext<?>(v12696)
  t386 = concat(0x0, ((v12717 == 1) ? 0x1 : 0x0))
  t387 = zext<?>(v12721)
  t388 = zext<?>(v12729)
  t389 = zext<?>(v12737)
  t390 = zext<?>(v12746)
  t391 = zext<?>(v12763)
  t392 = (v12772 & v12582)
  t393 = (v12764 << 0x2c)
  t394 = (v12774 | v12781)
  t395 = concat(extract<63:8>(v12738), 0x0)
  t396 = (v12923 - v12788)
  t397 = (v12939 - v12788)
  t398 = (v13024 * v7202)
  t399 = (v13055 * v7724)
  t400 = (v13080 - v12788)
  t401 = zext<?>(v13139)
  t402 = concat(extract<63:8>(v13140), (((v9755 == 1) ? 0x1 : 0x0) & ((v9661 == 1) ? 0x1 : 0x0)))
  t403 = zext<?>(v13150)
  t404 = zext<?>(v13153)
  t405 = zext<?>(v13156)
  t406 = concat(0x0, (((v10610 == 1) ? 0x1 : 0x0) & ((v10464 == 1) ? 0x1 : 0x0)))
  t407 = concat(0x0, ((((v10610 == 1) ? 0x1 : 0x0) & ((v10464 == 1) ? 0x1 : 0x0)) & ((v10536 == 1) ? 0x1 : 0x0)))
  t408 = zext<?>(v13296)
  t409 = zext<?>(v13320)
  t410 = (v13328 * v13119)
  t411 = extract<127:64>((zext<?>(v13328) * 0xffffffffb72b00a7))
  t412 = (v13131 * v13321)
  t413 = (v13339 + v13331)
  t414 = (v13330 + v13115)
  t415 = (v13341 + zext<?>(v13351))
  t416 = (v13582 - v13078)
  t417 = (v13586 * v13594)
  t418 = (v13596 + v13078)
  t419 = -(v13600)
  t420 = (v13622 - v13600)
  t421 = (v13624 - v13618)
  t422 = (v12937 - v13600)
  t423 = (v13640 - v13618)
  t424 = (v13618 + v13600)
  t425 = (v13790 - v13788)
  t426 = (v13806 + v13798)
  t427 = (v13816 + v13788)
  t428 = (v13834 + v13826)
  t429 = (v13867 + v10669)
  t430 = (v13788 + v13881)
  t431 = (v13891 + v13883)
  t432 = (v13920 * v13594)
  t433 = (v13926 * v13594)
  t434 = (v13932 + v13928)
  t435 = (v13928 - v13942)
  t436 = (v13954 + v13946)
  t437 = (v13976 + v13968)
  t438 = (v13998 + v13990)
  t439 = (v14020 + v14012)
  t440 = (v13922 + v13881)
  t441 = (v14034 + v13942)
  t442 = (v14082 + v14074)
  t443 = (v14084 + v11301)
  t444 = zext<?>(v14180)
  t445 = (v14267 * v14265)
  t446 = (v14273 >> 0x20)
  t447 = (v14282 >> 0x3c)
  t448 = (v14275 >> (zext<64>(extract<7:0>(v14284)) & 0x3f))
  t449 = (v14291 ^ v14269)
  t450 = (v14300 * v14265)
  t451 = (v14307 ^ v14261)
  t452 = (v14263 << 0x30)
  t453 = (v14318 | v14156)
  t454 = (v14332 * v14311)
  t455 = -(v14334)
  t456 = (v14350 * v14311)
  t457 = (v14356 ^ v14261)
  t458 = (v14358 ^ v14352)
  t459 = (v14372 * v14311)
  t460 = (v14378 - v14374)
  t461 = extract<63:56>(v2048)
  t462 = extract<55:48>(v2048)
  t463 = extract<47:40>(v2048)
  t464 = extract<39:32>(v2048)
  t465 = extract<31:24>(v2048)
  t466 = extract<23:16>(v2048)
  t467 = extract<15:8>(v2048)
  t468 = extract<63:56>(v2050)
  t469 = extract<55:48>(v2050)
  t470 = extract<47:40>(v2050)
  t471 = extract<39:32>(v2050)
  t472 = extract<31:24>(v2050)
  t473 = extract<23:16>(v2050)
  t474 = extract<15:8>(v2050)
  t475 = extract<63:56>(v2054)
  t476 = extract<55:48>(v2054)
  t477 = extract<47:40>(v2054)
  t478 = extract<39:32>(v2054)
  t479 = extract<31:24>(v2054)
  t480 = extract<23:16>(v2054)
  t481 = extract<15:8>(v2054)
  t482 = extract<63:56>(v2058)
  t483 = extract<55:48>(v2058)
  t484 = extract<47:40>(v2058)
  t485 = extract<39:32>(v2058)
  t486 = extract<31:24>(v2058)
  t487 = extract<23:16>(v2058)
  t488 = extract<15:8>(v2058)
  t489 = extract<63:56>(v2056)
  t490 = extract<55:48>(v2056)
  t491 = extract<47:40>(v2056)
  t492 = extract<39:32>(v2056)
  t493 = extract<31:24>(v2056)
  t494 = extract<23:16>(v2056)
  t495 = extract<15:8>(v2056)
  t496 = extract<63:56>(v2051)
  t497 = extract<55:48>(v2051)
  t498 = extract<47:40>(v2051)
  t499 = extract<39:32>(v2051)
  t500 = extract<31:24>(v2051)
  t501 = extract<23:16>(v2051)
  t502 = extract<15:8>(v2051)
  t503 = extract<63:56>(v2053)
  t504 = extract<55:48>(v2053)
  t505 = extract<47:40>(v2053)
  t506 = extract<39:32>(v2053)
  t507 = extract<31:24>(v2053)
  t508 = extract<23:16>(v2053)
  t509 = extract<15:8>(v2053)
  t510 = extract<63:56>(v2055)
  t511 = extract<55:48>(v2055)
  t512 = extract<47:40>(v2055)
  t513 = extract<39:32>(v2055)
  t514 = extract<31:24>(v2055)
  t515 = extract<23:16>(v2055)
  t516 = extract<15:8>(v2055)
  t517 = extract<63:56>(v2057)
  t518 = extract<55:48>(v2057)
  t519 = extract<47:40>(v2057)
  t520 = extract<39:32>(v2057)
  t521 = extract<31:24>(v2057)
  t522 = extract<23:16>(v2057)
  t523 = extract<15:8>(v2057)
  t524 = extract<63:56>(v2403)
  t525 = extract<55:48>(v2403)
  t526 = extract<47:40>(v2403)
  t527 = extract<39:32>(v2403)
  t528 = extract<31:24>(v2403)
  t529 = extract<23:16>(v2403)
  t530 = extract<15:8>(v2403)
  t531 = extract<63:56>(v2059)
  t532 = extract<55:48>(v2059)
  t533 = extract<47:40>(v2059)
  t534 = extract<39:32>(v2059)
  t535 = extract<31:24>(v2059)
  t536 = extract<23:16>(v2059)
  t537 = extract<15:8>(v2059)
  t538 = extract<63:56>(v2049)
  t539 = extract<55:48>(v2049)
  t540 = extract<47:40>(v2049)
  t541 = extract<39:32>(v2049)
  t542 = extract<31:24>(v2049)
  t543 = extract<23:16>(v2049)
  t544 = extract<15:8>(v2049)
  t545 = extract<63:56>(v3076)
  t546 = extract<55:48>(v3076)
  t547 = extract<47:40>(v3076)
  t548 = extract<39:32>(v3076)
  t549 = extract<31:24>(v3076)
  t550 = extract<23:16>(v3076)
  t551 = extract<15:8>(v3076)
  t552 = (v3326 - v3333)
  t553 = (extract<31:0>(v3345) & extract<31:0>(v3273))
  t554 = extract<63:56>(v3348)
  t555 = extract<55:48>(v3348)
  t556 = extract<47:40>(v3348)
  t557 = extract<39:32>(v3348)
  t558 = extract<31:24>(v3347)
  t559 = extract<23:16>(v3347)
  t560 = extract<15:8>(v3347)
  t561 = extract<63:56>(v3366)
  t562 = extract<55:48>(v3366)
  t563 = extract<47:40>(v3366)
  t564 = extract<39:32>(v3366)
  t565 = extract<31:24>(v3366)
  t566 = extract<23:16>(v3366)
  t567 = extract<15:8>(v3366)
  t568 = (v3979 - v3986)
  t569 = (v4285 - v4292)
  t570 = extract<63:56>(v4402)
  t571 = extract<55:48>(v4402)
  t572 = extract<47:40>(v4402)
  t573 = extract<39:32>(v4402)
  t574 = extract<63:56>(v4565)
  t575 = extract<55:48>(v4565)
  t576 = extract<47:40>(v4565)
  t577 = extract<39:32>(v4565)
  t578 = extract<31:24>(v4565)
  t579 = extract<23:16>(v4565)
  t580 = extract<15:8>(v4565)
  t581 = extract<63:56>(v4698)
  t582 = extract<55:48>(v4698)
  t583 = extract<47:40>(v4698)
  t584 = extract<39:32>(v4698)
  t585 = extract<31:24>(v4698)
  t586 = extract<23:16>(v4698)
  t587 = extract<15:8>(v4698)
  t588 = extract<63:56>(v4724)
  t589 = extract<55:48>(v4724)
  t590 = extract<47:40>(v4724)
  t591 = extract<39:32>(v4724)
  t592 = extract<31:24>(v4724)
  t593 = extract<23:16>(v4724)
  t594 = extract<15:8>(v4724)
  t595 = extract<63:56>(v4763)
  t596 = extract<55:48>(v4763)
  t597 = extract<47:40>(v4763)
  t598 = extract<39:32>(v4763)
  t599 = extract<31:24>(v4763)
  t600 = extract<23:16>(v4763)
  t601 = extract<15:8>(v4763)
  t602 = extract<63:56>(v5543)
  t603 = extract<55:48>(v5543)
  t604 = extract<47:40>(v5543)
  t605 = extract<39:32>(v5543)
  t606 = extract<31:24>(v5543)
  t607 = extract<23:16>(v5543)
  t608 = extract<15:8>(v5543)
  t609 = extract<63:56>(v5749)
  t610 = extract<55:48>(v5749)
  t611 = extract<47:40>(v5749)
  t612 = extract<39:32>(v5749)
  t613 = extract<31:24>(v5749)
  t614 = extract<23:16>(v5749)
  t615 = extract<15:8>(v5749)
  t616 = extract<63:56>(v5739)
  t617 = extract<55:48>(v5739)
  t618 = extract<47:40>(v5739)
  t619 = extract<39:32>(v5739)
  t620 = extract<31:24>(v5739)
  t621 = extract<23:16>(v5739)
  t622 = extract<15:8>(v5739)
  t623 = extract<63:56>(v5816)
  t624 = extract<55:48>(v5816)
  t625 = extract<47:40>(v5816)
  t626 = extract<39:32>(v5816)
  t627 = extract<31:24>(v5816)
  t628 = extract<23:16>(v5816)
  t629 = extract<15:8>(v5816)
  t630 = extract<63:56>(v5645)
  t631 = extract<55:48>(v5645)
  t632 = extract<47:40>(v5645)
  t633 = extract<39:32>(v5645)
  t634 = extract<31:24>(v5645)
  t635 = extract<23:16>(v5645)
  t636 = extract<15:8>(v5645)
  t637 = extract<63:56>(v5888)
  t638 = extract<55:48>(v5888)
  t639 = extract<47:40>(v5888)
  t640 = extract<39:32>(v5888)
  t641 = extract<31:24>(v5888)
  t642 = extract<23:16>(v5888)
  t643 = extract<15:8>(v5888)
  t644 = extract<63:56>(v6135)
  t645 = extract<55:48>(v6135)
  t646 = extract<47:40>(v6135)
  t647 = extract<39:32>(v6135)
  t648 = extract<31:24>(v6135)
  t649 = extract<23:16>(v6135)
  t650 = extract<15:8>(v6135)
  t651 = extract<63:56>(v6475)
  t652 = extract<55:48>(v6475)
  t653 = extract<47:40>(v6475)
  t654 = extract<39:32>(v6475)
  t655 = extract<31:24>(v6475)
  t656 = extract<23:16>(v6475)
  t657 = extract<15:8>(v6475)
  t658 = extract<63:56>(v7202)
  t659 = extract<55:48>(v7202)
  t660 = extract<47:40>(v7202)
  t661 = extract<39:32>(v7202)
  t662 = extract<31:24>(v7202)
  t663 = extract<23:16>(v7202)
  t664 = extract<15:8>(v7202)
  t665 = extract<63:56>(v7407)
  t666 = extract<55:48>(v7407)
  t667 = extract<47:40>(v7407)
  t668 = extract<39:32>(v7407)
  t669 = extract<31:24>(v7407)
  t670 = extract<23:16>(v7407)
  t671 = extract<15:8>(v7407)
  t672 = extract<63:56>(v7659)
  t673 = extract<55:48>(v7659)
  t674 = extract<47:40>(v7659)
  t675 = extract<39:32>(v7659)
  t676 = extract<31:24>(v7659)
  t677 = extract<23:16>(v7659)
  t678 = extract<15:8>(v7659)
  t679 = extract<63:56>(v7672)
  t680 = extract<55:48>(v7672)
  t681 = extract<47:40>(v7672)
  t682 = extract<39:32>(v7672)
  t683 = extract<31:24>(v7672)
  t684 = extract<23:16>(v7672)
  t685 = extract<15:8>(v7672)
  t686 = extract<63:56>(v7698)
  t687 = extract<55:48>(v7698)
  t688 = extract<47:40>(v7698)
  t689 = extract<39:32>(v7698)
  t690 = extract<31:24>(v7698)
  t691 = extract<23:16>(v7698)
  t692 = extract<15:8>(v7698)
  t693 = extract<63:56>(v7711)
  t694 = extract<55:48>(v7711)
  t695 = extract<47:40>(v7711)
  t696 = extract<39:32>(v7711)
  t697 = extract<31:24>(v7711)
  t698 = extract<23:16>(v7711)
  t699 = extract<15:8>(v7711)
  t700 = extract<63:56>(v7724)
  t701 = extract<55:48>(v7724)
  t702 = extract<47:40>(v7724)
  t703 = extract<39:32>(v7724)
  t704 = extract<31:24>(v7724)
  t705 = extract<23:16>(v7724)
  t706 = extract<15:8>(v7724)
  t707 = extract<63:56>(v7737)
  t708 = extract<55:48>(v7737)
  t709 = extract<47:40>(v7737)
  t710 = extract<39:32>(v7737)
  t711 = extract<31:24>(v7737)
  t712 = extract<23:16>(v7737)
  t713 = extract<15:8>(v7737)
  t714 = extract<63:56>(v7750)
  t715 = extract<55:48>(v7750)
  t716 = extract<47:40>(v7750)
  t717 = extract<39:32>(v7750)
  t718 = extract<31:24>(v7750)
  t719 = extract<23:16>(v7750)
  t720 = extract<15:8>(v7750)
  t721 = extract<63:56>(v7789)
  t722 = extract<55:48>(v7789)
  t723 = extract<47:40>(v7789)
  t724 = extract<39:32>(v7789)
  t725 = extract<31:24>(v7789)
  t726 = extract<23:16>(v7789)
  t727 = extract<15:8>(v7789)
  t728 = extract<63:56>(v8760)
  t729 = extract<55:48>(v8760)
  t730 = extract<47:40>(v8760)
  t731 = extract<39:32>(v8760)
  t732 = extract<31:24>(v8760)
  t733 = extract<23:16>(v8760)
  t734 = extract<15:8>(v8760)
  t735 = extract<63:56>(v8844)
  t736 = extract<55:48>(v8844)
  t737 = extract<47:40>(v8844)
  t738 = extract<39:32>(v8844)
  t739 = extract<31:24>(v8844)
  t740 = extract<23:16>(v8844)
  t741 = extract<15:8>(v8844)
  t742 = extract<63:56>(v9566)
  t743 = extract<55:48>(v9566)
  t744 = extract<47:40>(v9566)
  t745 = extract<39:32>(v9566)
  t746 = extract<31:24>(v9566)
  t747 = extract<23:16>(v9566)
  t748 = extract<15:8>(v9566)
  t749 = extract<31:0>(v9584)
  t750 = extract<63:56>(v9656)
  t751 = extract<55:48>(v9656)
  t752 = extract<47:40>(v9656)
  t753 = extract<39:32>(v9656)
  t754 = extract<31:24>(v9656)
  t755 = extract<23:16>(v9656)
  t756 = extract<15:8>(v9656)
  t757 = ((v9661 == 1) ? 0x1 : 0x0)
  t758 = extract<31:0>(v9674)
  t759 = extract<63:56>(v9750)
  t760 = extract<55:48>(v9750)
  t761 = extract<47:40>(v9750)
  t762 = extract<39:32>(v9750)
  t763 = extract<31:24>(v9750)
  t764 = extract<23:16>(v9750)
  t765 = extract<15:8>(v9750)
  t766 = ((v9755 == 1) ? 0x1 : 0x0)
  t767 = extract<31:0>(v9770)
  t768 = (((v9661 == 1) ? 0x1 : 0x0) & ((v9571 == 1) ? 0x1 : 0x0))
  t769 = zext<?>(v9779)
  t770 = (v9780 & extract<31:0>(v9770))
  t771 = (v9783 | 0x1)
  t772 = extract<63:56>(v9836)
  t773 = extract<55:48>(v9836)
  t774 = extract<47:40>(v9836)
  t775 = extract<39:32>(v9836)
  t776 = extract<31:24>(v9835)
  t777 = extract<23:16>(v9835)
  t778 = extract<15:8>(v9835)
  t779 = extract<31:0>(v10069)
  t780 = (v10449 - v10456)
  t781 = ((v10464 == 1) ? 0x1 : 0x0)
  t782 = (v10521 - v10528)
  t783 = ((v10536 == 1) ? 0x1 : 0x0)
  t784 = (v10595 - v10602)
  t785 = ((v10610 == 1) ? 0x1 : 0x0)
  t786 = extract<63:56>(v10669)
  t787 = extract<55:48>(v10669)
  t788 = extract<47:40>(v10669)
  t789 = extract<39:32>(v10669)
  t790 = extract<31:24>(v10669)
  t791 = extract<23:16>(v10669)
  t792 = extract<15:8>(v10669)
  t793 = ((((v10536 == 1) ? 0x1 : 0x0) & ((v10464 == 1) ? 0x1 : 0x0)) & ((v10610 == 1) ? 0x1 : 0x0))
  t794 = zext<?>(v10833)
  t795 = extract<63:56>(v11301)
  t796 = extract<55:48>(v11301)
  t797 = extract<47:40>(v11301)
  t798 = extract<39:32>(v11301)
  t799 = extract<31:24>(v11301)
  t800 = extract<23:16>(v11301)
  t801 = extract<15:8>(v11301)
  t802 = extract<63:56>(v12159)
  t803 = extract<55:48>(v12159)
  t804 = extract<47:40>(v12159)
  t805 = extract<39:32>(v12159)
  t806 = extract<31:24>(v12159)
  t807 = extract<23:16>(v12159)
  t808 = extract<15:8>(v12159)
  t809 = extract<31:0>(v12407)
  t810 = (v12432 & 0x3fffff)
  t811 = (v12417 & 0x3fffff)
  t812 = extract<31:0>(v12469)
  t813 = (v12476 & 0x3fffff)
  t814 = -(v12443)
  t815 = (v12487 & 0x3fffff)
  t816 = -(extract<31:0>(v12530))
  t817 = (0x3fffff & v12558)
  t818 = extract<31:0>(v12598)
  t819 = (v12567 - v12542)
  t820 = (v12490 + extract<31:0>(v12530))
  t821 = -(v12687)
  t822 = (v12696 & 0x3fffff)
  t823 = (extract<31:0>(v12719) & extract<31:0>(v12530))
  t824 = (v12721 | extract<31:0>(v12685))
  t825 = (v12729 + v12607)
  t826 = (v12746 - v12737)
  t827 = extract<63:56>(v12828)
  t828 = extract<55:48>(v12828)
  t829 = extract<47:40>(v12828)
  t830 = extract<39:32>(v12828)
  t831 = extract<31:24>(v12828)
  t832 = extract<23:16>(v12828)
  t833 = extract<15:8>(v12828)
  t834 = extract<63:56>(v11932)
  t835 = extract<55:48>(v11932)
  t836 = extract<47:40>(v11932)
  t837 = extract<39:32>(v11932)
  t838 = extract<31:24>(v11932)
  t839 = extract<23:16>(v11932)
  t840 = extract<15:8>(v11932)
  t841 = extract<63:56>(v12852)
  t842 = extract<55:48>(v12852)
  t843 = extract<47:40>(v12852)
  t844 = extract<39:32>(v12852)
  t845 = extract<31:24>(v12852)
  t846 = extract<23:16>(v12852)
  t847 = extract<15:8>(v12852)
  t848 = extract<63:56>(v12293)
  t849 = extract<55:48>(v12293)
  t850 = extract<47:40>(v12293)
  t851 = extract<39:32>(v12293)
  t852 = extract<31:24>(v12293)
  t853 = extract<23:16>(v12293)
  t854 = extract<15:8>(v12293)
  t855 = extract<63:56>(v12997)
  t856 = extract<55:48>(v12997)
  t857 = extract<47:40>(v12997)
  t858 = extract<39:32>(v12997)
  t859 = extract<31:24>(v12997)
  t860 = extract<23:16>(v12997)
  t861 = extract<15:8>(v12997)
  t862 = extract<63:56>(v13032)
  t863 = extract<55:48>(v13032)
  t864 = extract<47:40>(v13032)
  t865 = extract<39:32>(v13032)
  t866 = extract<31:24>(v13032)
  t867 = extract<23:16>(v13032)
  t868 = extract<15:8>(v13032)
  t869 = extract<63:56>(v13063)
  t870 = extract<55:48>(v13063)
  t871 = extract<47:40>(v13063)
  t872 = extract<39:32>(v13063)
  t873 = extract<31:24>(v13063)
  t874 = extract<23:16>(v13063)
  t875 = extract<15:8>(v13063)
  t876 = extract<63:56>(v13094)
  t877 = extract<55:48>(v13094)
  t878 = extract<47:40>(v13094)
  t879 = extract<39:32>(v13094)
  t880 = extract<31:24>(v13094)
  t881 = extract<23:16>(v13094)
  t882 = extract<15:8>(v13094)
  t883 = (((v9755 == 1) ? 0x1 : 0x0) & ((v9661 == 1) ? 0x1 : 0x0))
  t884 = zext<?>(v13149)
  t885 = (v13153 & v13150)
  t886 = ((((v10610 == 1) ? 0x1 : 0x0) & ((v10464 == 1) ? 0x1 : 0x0)) & ((v10536 == 1) ? 0x1 : 0x0))
  t887 = zext<?>(v13295)
  t888 = (0x1 | v13156)
  t889 = extract<63:56>(v13357)
  t890 = extract<55:48>(v13357)
  t891 = extract<47:40>(v13357)
  t892 = extract<39:32>(v13357)
  t893 = extract<31:24>(v13357)
  t894 = extract<23:16>(v13357)
  t895 = extract<15:8>(v13357)
  t896 = extract<63:56>(v13349)
  t897 = extract<55:48>(v13349)
  t898 = extract<47:40>(v13349)
  t899 = extract<39:32>(v13349)
  t900 = extract<31:24>(v13349)
  t901 = extract<23:16>(v13349)
  t902 = extract<15:8>(v13349)
  t903 = extract<63:56>(v13724)
  t904 = extract<55:48>(v13724)
  t905 = extract<47:40>(v13724)
  t906 = extract<39:32>(v13724)
  t907 = extract<31:24>(v13724)
  t908 = extract<23:16>(v13724)
  t909 = extract<15:8>(v13724)
  t910 = extract<63:56>(v13848)
  t911 = extract<55:48>(v13848)
  t912 = extract<47:40>(v13848)
  t913 = extract<39:32>(v13848)
  t914 = extract<31:24>(v13848)
  t915 = extract<23:16>(v13848)
  t916 = extract<15:8>(v13848)
  t917 = extract<63:56>(v13901)
  t918 = extract<55:48>(v13901)
  t919 = extract<47:40>(v13901)
  t920 = extract<39:32>(v13901)
  t921 = extract<31:24>(v13901)
  t922 = extract<23:16>(v13901)
  t923 = extract<15:8>(v13901)
  t924 = concat(v13366, v13367, v13368, v13369, v13370, v13371, v13372, v13373, v13377, v13378, v13379, v13380, v13381, v13382, v13383, v13384)
  t925 = extract<63:56>(v14138)
  t926 = extract<55:48>(v14138)
  t927 = extract<47:40>(v14138)
  t928 = extract<39:32>(v14138)
  t929 = extract<31:24>(v14138)
  t930 = extract<23:16>(v14138)
  t931 = extract<15:8>(v14138)
  t932 = extract<63:56>(v14146)
  t933 = extract<55:48>(v14146)
  t934 = extract<47:40>(v14146)
  t935 = extract<39:32>(v14146)
  t936 = extract<31:24>(v14146)
  t937 = extract<23:16>(v14146)
  t938 = extract<15:8>(v14146)
  t939 = extract<63:56>(v14178)
  t940 = extract<55:48>(v14178)
  t941 = extract<47:40>(v14178)
  t942 = extract<39:32>(v14178)
  t943 = extract<31:24>(v14178)
  t944 = extract<23:16>(v14178)
  t945 = extract<15:8>(v14178)
  t946 = extract<63:56>(v14176)
  t947 = extract<55:48>(v14176)
  t948 = extract<47:40>(v14176)
  t949 = extract<39:32>(v14176)
  t950 = extract<31:24>(v14176)
  t951 = extract<23:16>(v14176)
  t952 = extract<15:8>(v14176)
  t953 = extract<7:0>(v14325)
  t954 = (0x2 * extract<7:0>(v14325))
  t955 = (0x3 * extract<7:0>(v14325))
  t956 = (0x4 * extract<7:0>(v14325))
  t957 = (0x5 * extract<7:0>(v14325))
  t958 = (0x6 * extract<7:0>(v14325))
  t959 = (0x7 * extract<7:0>(v14325))
  t960 = (0x8 * extract<7:0>(v14325))
  t961 = (0x9 * extract<7:0>(v14325))
  t962 = (0xa * extract<7:0>(v14325))
  t963 = (0xb * extract<7:0>(v14325))
  t964 = (0xc * extract<7:0>(v14325))
  t965 = (0xd * extract<7:0>(v14325))
  t966 = (0xe * extract<7:0>(v14325))
  t967 = (0xf * extract<7:0>(v14325))
  t968 = (0x10 * extract<7:0>(v14325))
  t969 = (0x11 * extract<7:0>(v14325))
  t970 = (0x12 * extract<7:0>(v14325))
  t971 = (0x13 * extract<7:0>(v14325))
  t972 = (0x14 * extract<7:0>(v14325))
  t973 = (0x15 * extract<7:0>(v14325))
  t974 = (0x16 * extract<7:0>(v14325))
  t975 = (0x17 * extract<7:0>(v14325))
  t976 = (0x18 * extract<7:0>(v14325))
  t977 = (0x19 * extract<7:0>(v14325))
  t978 = (0x1a * extract<7:0>(v14325))
  t979 = (0x1b * extract<7:0>(v14325))
  t980 = (0x1c * extract<7:0>(v14325))
  t981 = (0x1d * extract<7:0>(v14325))
  t982 = (0x1e * extract<7:0>(v14325))
  t983 = (0x1f * extract<7:0>(v14325))
  t984 = (0x20 * extract<7:0>(v14325))
  t985 = (0x21 * extract<7:0>(v14325))
  t986 = (0x22 * extract<7:0>(v14325))
  t987 = (0x23 * extract<7:0>(v14325))
  t988 = (0x24 * extract<7:0>(v14325))
  t989 = (0x25 * extract<7:0>(v14325))
  t990 = (0x26 * extract<7:0>(v14325))
  t991 = (0x27 * extract<7:0>(v14325))
  t992 = (0x28 * extract<7:0>(v14325))
  t993 = (0x29 * extract<7:0>(v14325))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400db914: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406f1e87: mov rbp, rsp
    rbp = v2770;

    // 0x1406f1e91: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1406f1ea0: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1406f1ee4: mov r14, rax
    r14 = v2868;

    // 0x1406f1ee7: mov r15, qword ptr [r12 + 0x158]
    r15 = v2059;

    // 0x1406f1f19: mov r8, rax
    r8 = v2921;

    // 0x1406f1f3a: mov rdi, rsi
    rdi = v2947;

    // 0x1406f1f62: sub rsi, rax
    rsi = v2999;

    // 0x1406f1f65: mov rdx, rax
    rdx = v2986;

    // 0x1406f1f72: mov r8, r15
    r8 = v2872;

    // 0x1406f1f75: xor r8, rdi
    r8 = t1;

    // 0x1406f1f78: imul r8, rdi
    r8 = t2;

    // 0x1406f1f7c: mov rcx, r8
    rcx = v3028;

    // 0x1406f1f7f: shr rcx, 0x3c
    rcx = t3;

    // 0x1406f1f83: mov rax, r8
    rax = v3028;

    // 0x1406f1f86: shr rax, 0x20
    rax = t4;

    // 0x1406f1f8a: shr rax, cl
    rax = t5;

    // 0x1406f1f9a: mov r11, rcx
    r11 = v3059;

    // 0x1406f1f9d: xor rax, r8
    rax = t6;

    // 0x1406f1fa0: imul rax, rdi
    rax = t7;

    // 0x1406f1fae: mov r8, r15
    r8 = v2872;

    // 0x1406f1fb1: xor r8, rdi
    r8 = t8;

    // 0x1406f1fb4: imul r8, rdi
    r8 = t9;

    // 0x1406f1fb8: mov rcx, r8
    rcx = v3091;

    // 0x1406f1fbb: shr rcx, 0x3c
    rcx = t10;

    // 0x1406f1fbf: mov rsi, r8
    rsi = v3091;

    // 0x1406f1fc2: shr rsi, 0x20
    rsi = t11;

    // 0x1406f1fc6: shr rsi, cl
    rsi = t12;

    // 0x1406f1fc9: xor rsi, r8
    rsi = t13;

    // 0x1406f1fcc: imul rsi, rdi
    rsi = t14;

    // 0x1406f1fd0: xor rsi, rax
    rsi = t15;

    // 0x1406f1fdd: mov r8, r15
    r8 = v2872;

    // 0x1406f1fe0: xor r8, rdi
    r8 = t16;

    // 0x1406f1fe3: imul r8, rdi
    r8 = t17;

    // 0x1406f1fe7: mov rcx, r8
    rcx = v3149;

    // 0x1406f1fea: shr rcx, 0x3c
    rcx = t18;

    // 0x1406f1fee: mov r9, r8
    r9 = v3149;

    // 0x1406f1ff1: shr r9, 0x20
    r9 = t19;

    // 0x1406f1ff5: shr r9, cl
    r9 = t20;

    // 0x1406f2002: xor rcx, rsi
    rcx = t21;

    // 0x1406f2005: xor r9, r8
    r9 = t22;

    // 0x1406f2008: imul r9, rdi
    r9 = t23;

    // 0x1406f200c: xor r9, rax
    r9 = t24;

    // 0x1406f201d: xor rdi, r9
    rdi = t25;

    // 0x1406f2020: add rdx, rbx
    rdx = v2945;

    // 0x1406f2031: or rdi, rcx
    rdi = t26;

    // 0x1406f2034: sete sil
    rsi = t27;

    // 0x1406f2042: mov r8, r15
    r8 = v2872;

    // 0x1406f2045: xor r8, rdi
    r8 = t28;

    // 0x1406f2048: imul r8, rdi
    r8 = t29;

    // 0x1406f204c: mov rcx, r8
    rcx = v3286;

    // 0x1406f204f: shr rcx, 0x3c
    rcx = t30;

    // 0x1406f2053: mov r9, r8
    r9 = v3286;

    // 0x1406f2056: shr r9, 0x20
    r9 = t31;

    // 0x1406f205a: shr r9, cl
    r9 = t32;

    // 0x1406f205d: xor r9, r8
    r9 = t33;

    // 0x1406f2060: imul r9, rdi
    r9 = t34;

    // 0x1406f2064: xor r9, rax
    r9 = t35;

    // 0x1406f2079: sete al
    rax = t36;

    // 0x1406f207c: and eax, esi
    rax = t37;

    // 0x1406f2082: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1406f2094: mov r8, rax
    r8 = v3366;

    // 0x1406f2097: xor r8, rsi
    r8 = t38;

    // 0x1406f209a: imul r8, rsi
    r8 = t39;

    // 0x1406f209e: mov rcx, r8
    rcx = v3379;

    // 0x1406f20a1: shr rcx, 0x3c
    rcx = t40;

    // 0x1406f20a5: mov rdi, r8
    rdi = v3379;

    // 0x1406f20a8: shr rdi, 0x20
    rdi = t41;

    // 0x1406f20ac: shr rdi, cl
    rdi = t42;

    // 0x1406f20b9: mov r10, rax
    r10 = v3366;

    // 0x1406f20bc: xor r10, r9
    r10 = t43;

    // 0x1406f20bf: imul r10, r9
    r10 = t44;

    // 0x1406f20c3: mov rcx, r10
    rcx = v3419;

    // 0x1406f20c6: shr rcx, 0x3c
    rcx = t45;

    // 0x1406f20ce: mov r12, r10
    r12 = v3419;

    // 0x1406f20d1: shr r12, 0x20
    r12 = t46;

    // 0x1406f20d5: shr r12, cl
    r12 = t47;

    // 0x1406f20d8: xor rdi, r8
    rdi = t48;

    // 0x1406f20db: imul rdi, rsi
    rdi = t49;

    // 0x1406f20df: xor r12, r10
    r12 = t50;

    // 0x1406f20e2: imul r12, r9
    r12 = t51;

    // 0x1406f20e6: xor rdi, r12
    rdi = t52;

    // 0x1406f20f3: xor rsi, rdi
    rsi = t53;

    // 0x1406f2107: mov r8, rax
    r8 = v3366;

    // 0x1406f210a: xor r8, rdi
    r8 = t54;

    // 0x1406f210d: imul r8, rdi
    r8 = t55;

    // 0x1406f2111: mov rcx, r8
    rcx = v3519;

    // 0x1406f2114: shr rcx, 0x3c
    rcx = t56;

    // 0x1406f2118: mov r9, r8
    r9 = v3519;

    // 0x1406f211b: shr r9, 0x20
    r9 = t57;

    // 0x1406f211f: shr r9, cl
    r9 = t58;

    // 0x1406f2122: xor r9, r8
    r9 = t59;

    // 0x1406f2125: imul r9, rdi
    r9 = t60;

    // 0x1406f2129: xor r9, r12
    r9 = t61;

    // 0x1406f2136: xor rdi, r9
    rdi = t62;

    // 0x1406f2143: mov r9, rax
    r9 = v3366;

    // 0x1406f2146: xor r9, r8
    r9 = t63;

    // 0x1406f2149: imul r9, r8
    r9 = t64;

    // 0x1406f214d: mov rcx, r9
    rcx = v3586;

    // 0x1406f2150: shr rcx, 0x3c
    rcx = t65;

    // 0x1406f2154: mov r10, r9
    r10 = v3586;

    // 0x1406f2157: shr r10, 0x20
    r10 = t66;

    // 0x1406f215b: shr r10, cl
    r10 = t67;

    // 0x1406f215e: or rdi, rsi
    rdi = t68;

    // 0x1406f2161: xor r10, r9
    r10 = t69;

    // 0x1406f2164: imul r10, r8
    r10 = t70;

    // 0x1406f2168: xor r10, r12
    r10 = t71;

    // 0x1406f2175: xor rcx, r10
    rcx = t72;

    // 0x1406f2188: or rcx, rdi
    rcx = t73;

    // 0x1406f218b: sete al
    rax = t74;

    // 0x1406f2198: mov r8, r15
    r8 = v2872;

    // 0x1406f219b: xor r8, rdi
    r8 = t75;

    // 0x1406f219e: imul r8, rdi
    r8 = t76;

    // 0x1406f21a2: mov rcx, r8
    rcx = v3707;

    // 0x1406f21a5: shr rcx, 0x3c
    rcx = t77;

    // 0x1406f21a9: mov rsi, r8
    rsi = v3707;

    // 0x1406f21ac: shr rsi, 0x20
    rsi = t78;

    // 0x1406f21b0: shr rsi, cl
    rsi = t79;

    // 0x1406f21b3: xor rsi, r8
    rsi = t80;

    // 0x1406f21c0: mov r9, r15
    r9 = v2872;

    // 0x1406f21c3: xor r9, r8
    r9 = t81;

    // 0x1406f21c6: imul r9, r8
    r9 = t82;

    // 0x1406f21ca: mov rcx, r9
    rcx = v3754;

    // 0x1406f21cd: shr rcx, 0x3c
    rcx = t83;

    // 0x1406f21d1: mov r11, r9
    r11 = v3754;

    // 0x1406f21d4: shr r11, 0x20
    r11 = t84;

    // 0x1406f21d8: shr r11, cl
    r11 = t85;

    // 0x1406f21db: imul rsi, rdi
    rsi = t86;

    // 0x1406f21df: xor r11, r9
    r11 = t87;

    // 0x1406f21e2: imul r11, r8
    r11 = t88;

    // 0x1406f21e6: xor rsi, r11
    rsi = t89;

    // 0x1406f21f3: mov r8, r15
    r8 = v2872;

    // 0x1406f21f6: xor r8, rdi
    r8 = t90;

    // 0x1406f21f9: imul r8, rdi
    r8 = t91;

    // 0x1406f21fd: mov rcx, r8
    rcx = v3816;

    // 0x1406f2200: shr rcx, 0x3c
    rcx = t92;

    // 0x1406f2204: mov r9, r8
    r9 = v3816;

    // 0x1406f2207: shr r9, 0x20
    r9 = t93;

    // 0x1406f220b: shr r9, cl
    r9 = t94;

    // 0x1406f2218: xor rcx, rsi
    rcx = t95;

    // 0x1406f221b: xor r9, r8
    r9 = t96;

    // 0x1406f221e: imul r9, rdi
    r9 = t97;

    // 0x1406f2222: xor r9, r11
    r9 = t98;

    // 0x1406f222f: xor rsi, r9
    rsi = t99;

    // 0x1406f223c: mov r14, r13
    r14 = v2805;

    // 0x1406f223f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2921;

    // 0x1406f2245: or rsi, rcx
    rsi = t100;

    // 0x1406f2248: sete sil
    rsi = t101;

    // 0x1406f2256: mov r8, r15
    r8 = v2872;

    // 0x1406f2259: xor r8, rdi
    r8 = t102;

    // 0x1406f225c: imul r8, rdi
    r8 = t103;

    // 0x1406f2260: mov rcx, r8
    rcx = v3932;

    // 0x1406f2263: shr rcx, 0x3c
    rcx = t104;

    // 0x1406f2267: mov r9, r8
    r9 = v3932;

    // 0x1406f226a: shr r9, 0x20
    r9 = t105;

    // 0x1406f226e: shr r9, cl
    r9 = t106;

    // 0x1406f2271: xor r9, r8
    r9 = t107;

    // 0x1406f2274: imul r9, rdi
    r9 = t108;

    // 0x1406f2278: and sil, dl
    rsi = t109;

    // 0x1406f227b: xor r9, r11
    r9 = t110;

    // 0x1406f2290: sete dl
    rdx = t111;

    // 0x1406f22aa: mov rdi, r15
    rdi = v2872;

    // 0x1406f22ad: xor rdi, rsi
    rdi = t112;

    // 0x1406f22b0: imul rdi, rsi
    rdi = t113;

    // 0x1406f22b4: mov rcx, rdi
    rcx = v4031;

    // 0x1406f22b7: shr rcx, 0x3c
    rcx = t114;

    // 0x1406f22bb: mov rbx, rdi
    rbx = v4031;

    // 0x1406f22be: shr rbx, 0x20
    rbx = t115;

    // 0x1406f22c2: shr rbx, cl
    rbx = t116;

    // 0x1406f22cf: mov r10, r15
    r10 = v2872;

    // 0x1406f22d2: xor r10, r9
    r10 = t117;

    // 0x1406f22d5: imul r10, r9
    r10 = t118;

    // 0x1406f22d9: mov rcx, r10
    rcx = v4071;

    // 0x1406f22dc: shr rcx, 0x3c
    rcx = t119;

    // 0x1406f22e0: mov r13, r10
    r13 = v4071;

    // 0x1406f22e3: shr r13, 0x20
    r13 = t120;

    // 0x1406f22e7: shr r13, cl
    r13 = t121;

    // 0x1406f22ea: xor rbx, rdi
    rbx = t122;

    // 0x1406f22ed: imul rbx, rsi
    rbx = t123;

    // 0x1406f22f1: xor r13, r10
    r13 = t124;

    // 0x1406f22f4: imul r13, r9
    r13 = t125;

    // 0x1406f22f8: xor r13, rbx
    r13 = t126;

    // 0x1406f2305: xor rdi, r13
    rdi = t127;

    // 0x1406f2312: mov r9, r15
    r9 = v2872;

    // 0x1406f2315: xor r9, rsi
    r9 = t128;

    // 0x1406f2318: imul r9, rsi
    r9 = t129;

    // 0x1406f231c: mov rcx, r9
    rcx = v4149;

    // 0x1406f231f: shr rcx, 0x3c
    rcx = t130;

    // 0x1406f2323: mov r10, r9
    r10 = v4149;

    // 0x1406f2326: shr r10, 0x20
    r10 = t131;

    // 0x1406f232a: shr r10, cl
    r10 = t132;

    // 0x1406f232d: xor r10, r9
    r10 = t133;

    // 0x1406f2330: imul r10, rsi
    r10 = t134;

    // 0x1406f2334: xor r10, rbx
    r10 = t135;

    // 0x1406f2341: xor rcx, r10
    rcx = t136;

    // 0x1406f2344: mov r8, qword ptr [rbp - 0x18]
    r8 = v2891;

    // 0x1406f234e: or rcx, rdi
    rcx = t137;

    // 0x1406f2351: sete dil
    rdi = t138;

    // 0x1406f235f: mov r10, r15
    r10 = v2872;

    // 0x1406f2362: xor r10, r9
    r10 = t139;

    // 0x1406f2365: imul r10, r9
    r10 = t140;

    // 0x1406f2369: mov rcx, r10
    rcx = v4236;

    // 0x1406f236c: shr rcx, 0x3c
    rcx = t141;

    // 0x1406f2370: mov r13, r10
    r13 = v4236;

    // 0x1406f2373: shr r13, 0x20
    r13 = t142;

    // 0x1406f2377: shr r13, cl
    r13 = t143;

    // 0x1406f237a: xor r13, r10
    r13 = t144;

    // 0x1406f237d: imul r13, r9
    r13 = t145;

    // 0x1406f2381: and dil, r8b
    rdi = t146;

    // 0x1406f2384: mov r10, r8
    r10 = v4205;

    // 0x1406f2387: xor r13, rbx
    r13 = t147;

    // 0x1406f239d: sete r8b
    r8 = t148;

    // 0x1406f23b7: or r8, rcx
    r8 = v4326;

    // 0x1406f23c8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3662;

    // 0x1406f23cc: or rcx, rax
    rcx = v4357;

    // 0x1406f23cf: or rcx, qword ptr [rbp - 0x30]
    rcx = v3881;

    // 0x1406f23d3: or rcx, r8
    rcx = v4339;

    // 0x1406f23d6: mov rax, qword ptr [rbp - 0x70]
    rax = v3348;

    // 0x1406f23da: or rax, rdx
    rax = v4393;

    // 0x1406f23dd: or rax, rcx
    rax = v4395;

    // 0x1406f23f1: imul rcx, rax
    rcx = t149;

    // 0x1406f23ff: add rax, rcx
    rax = t150;

    // 0x1406f2402: mov rdi, rax
    rdi = v4428;

    // 0x1406f2416: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2947;

    // 0x1406f243f: sub rax, rsi
    rax = v4491;

    // 0x1406f2454: add r13, rsi
    r13 = v4478;

    // 0x1406f2457: mov r9, qword ptr [rbp - 0x78]
    r9 = v2673;

    // 0x1406f245b: mov r8, qword ptr [r9 + 0xf0]
    r8 = v2406;

    // 0x1406f2462: mov rsi, r8
    rsi = v4531;

    // 0x1406f2473: mov rax, rsi
    rax = v4535;

    // 0x1406f2479: mov rcx, rax
    rcx = v4546;

    // 0x1406f2484: imul rdi, qword ptr [r9 + 0x120]
    rdi = t151;

    // 0x1406f24a4: mov rax, r8
    rax = v4531;

    // 0x1406f24d8: add rax, rcx
    rax = v4551;

    // 0x1406f24dd: mov rsi, qword ptr [r9]
    rsi = v2710;

    // 0x1406f24e4: mov r14, qword ptr [r9 + 8]
    r14 = v2048;

    // 0x1406f24e8: mov rsi, qword ptr [r9 + 0x50]
    rsi = v2054;

    // 0x1406f24f3: mov r8, qword ptr [r9 + 0xc0]
    r8 = v2390;

    // 0x1406f24fe: mov rsi, qword ptr [r9 + 0x100]
    rsi = v2055;

    // 0x1406f2528: mov rsi, qword ptr [r9 + 0x170]
    rsi = v2049;

    // 0x1406f2536: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3225;

    // 0x1406f253a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3244;

    // 0x1406f2553: add rsi, rsi
    rsi = v4795;

    // 0x1406f2560: lea rcx, [rax + r9]
    rcx = v4810;

    // 0x1406f2564: mov rdi, rcx
    rdi = v4812;

    // 0x1406f2567: sub rcx, rsi
    rcx = v4812;

    // 0x1406f256d: mov rsi, rax
    rsi = v4667;

    // 0x1406f25b1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3901;

    // 0x1406f25d0: add rcx, rsi
    rcx = v4924;

    // 0x1406f25d3: mov rax, qword ptr [rbp - 0x38]
    rax = v4636;

    // 0x1406f25dc: mov rax, r10
    rax = v4780;

    // 0x1406f2637: mov rdx, r15
    rdx = v2872;

    // 0x1406f263a: xor rdx, rax
    rdx = t152;

    // 0x1406f263d: imul rdx, rax
    rdx = t153;

    // 0x1406f2641: mov rcx, rdx
    rcx = v5112;

    // 0x1406f2644: shr rcx, 0x3c
    rcx = t154;

    // 0x1406f2648: mov rdi, rdx
    rdi = v5112;

    // 0x1406f264b: shr rdi, 0x20
    rdi = t155;

    // 0x1406f264f: shr rdi, cl
    rdi = t156;

    // 0x1406f2652: xor rdi, rdx
    rdi = t157;

    // 0x1406f2655: imul rdi, rax
    rdi = t158;

    // 0x1406f2659: xor rdi, qword ptr [rbp - 0x58]
    rdi = t159;

    // 0x1406f2667: add r13, rdi
    r13 = t160;

    // 0x1406f2674: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3366;

    // 0x1406f267b: xor rdi, rax
    rdi = t161;

    // 0x1406f267e: imul rdi, rax
    rdi = t162;

    // 0x1406f2682: mov rcx, rdi
    rcx = v5180;

    // 0x1406f2685: shr rcx, 0x3c
    rcx = t163;

    // 0x1406f2689: mov r10, rdi
    r10 = v5180;

    // 0x1406f268c: shr r10, 0x20
    r10 = t164;

    // 0x1406f2690: shr r10, cl
    r10 = t165;

    // 0x1406f2693: xor r10, rdi
    r10 = t166;

    // 0x1406f2696: imul r10, rax
    r10 = t167;

    // 0x1406f269a: xor r10, r12
    r10 = t168;

    // 0x1406f269d: imul r13, qword ptr [rbp - 0x70]
    r13 = t169;

    // 0x1406f26ac: sub rax, r13
    rax = t170;

    // 0x1406f26b4: add rax, r13
    rax = v5227;

    // 0x1406f26b7: mov rcx, r10
    rcx = v5220;

    // 0x1406f26ba: sub rcx, rax
    rcx = t171;

    // 0x1406f26c7: add r13, rcx
    r13 = t172;

    // 0x1406f26d4: mov r9, r15
    r9 = v2872;

    // 0x1406f26d7: xor r9, rdi
    r9 = t173;

    // 0x1406f26da: imul r9, rdi
    r9 = t174;

    // 0x1406f26de: mov rcx, r9
    rcx = v5284;

    // 0x1406f26e1: shr rcx, 0x3c
    rcx = t175;

    // 0x1406f26e5: mov r12, r9
    r12 = v5284;

    // 0x1406f26e8: shr r12, 0x20
    r12 = t176;

    // 0x1406f26ec: shr r12, cl
    r12 = t177;

    // 0x1406f26f4: add r13, rax
    r13 = v5245;

    // 0x1406f26f7: xor r12, r9
    r12 = t178;

    // 0x1406f26fa: imul r12, rdi
    r12 = t179;

    // 0x1406f26fe: xor r12, r11
    r12 = t180;

    // 0x1406f270b: sub r11, r13
    r11 = t181;

    // 0x1406f2713: mov rcx, r12
    rcx = v5336;

    // 0x1406f2716: sub rcx, r13
    rcx = t182;

    // 0x1406f2719: sub rcx, r11
    rcx = v5359;

    // 0x1406f2726: add rax, rcx
    rax = t183;

    // 0x1406f2733: xor r15, rdi
    r15 = t184;

    // 0x1406f2736: imul r15, rdi
    r15 = t185;

    // 0x1406f273a: mov rcx, r15
    rcx = v5394;

    // 0x1406f273d: shr rcx, 0x3c
    rcx = t186;

    // 0x1406f2741: mov r9, r15
    r9 = v5394;

    // 0x1406f2744: shr r9, 0x20
    r9 = t187;

    // 0x1406f2748: shr r9, cl
    r9 = t188;

    // 0x1406f274b: xor r9, r15
    r9 = t189;

    // 0x1406f274e: imul r9, rdi
    r9 = t190;

    // 0x1406f2752: xor r9, rbx
    r9 = t191;

    // 0x1406f2755: mov r8, qword ptr [rbp - 0x90]
    r8 = v4002;

    // 0x1406f2764: add rdi, r13
    rdi = v5317;

    // 0x1406f2767: sub r9, r13
    r9 = t192;

    // 0x1406f276a: sub r9, r11
    r9 = v5457;

    // 0x1406f276d: sub r9, rax
    r9 = v5465;

    // 0x1406f277a: sub rax, rdi
    rax = t193;

    // 0x1406f2785: sub r9, rax
    r9 = v5473;

    // 0x1406f2792: add r11, r9
    r11 = t194;

    // 0x1406f2795: add rdi, qword ptr [rbp - 0x20]
    rdi = t195;

    // 0x1406f2799: add rdi, rax
    rdi = v5513;

    // 0x1406f27a6: add rax, rdi
    rax = t196;

    // 0x1406f27ae: add rax, r11
    rax = v5531;

    // 0x1406f27b5: mov rax, qword ptr [rbp - 0x28]
    rax = v3901;

    // 0x1406f27c7: or r15, qword ptr [rbp - 0xe8]
    r15 = v2838;

    // 0x1406f27d8: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4402;

    // 0x1406f27df: imul r9, rdi
    r9 = t197;

    // 0x1406f27ed: add rdx, r9
    rdx = t198;

    // 0x1406f27f0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4698;

    // 0x1406f27f7: sub r14, rcx
    r14 = t199;

    // 0x1406f27fa: mov r11, r15
    r11 = v5591;

    // 0x1406f27fd: mov r13, qword ptr [rbp - 0x30]
    r13 = v3881;

    // 0x1406f2801: or r11, r13
    r11 = v5626;

    // 0x1406f2804: mov r9, r11
    r9 = v5630;

    // 0x1406f2807: imul r9, r14
    r9 = v5618;

    // 0x1406f280b: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4724;

    // 0x1406f2812: imul rdx, rbx
    rdx = t200;

    // 0x1406f2816: sub rbx, rcx
    rbx = t201;

    // 0x1406f2819: sub rbx, r9
    rbx = t202;

    // 0x1406f281c: sub r14, r9
    r14 = t203;

    // 0x1406f281f: add r9, rcx
    r9 = t204;

    // 0x1406f2822: mov rax, qword ptr [rbp - 0x60]
    rax = v4357;

    // 0x1406f282a: add r9, rbx
    r9 = v5673;

    // 0x1406f282d: sub r14, rbx
    r14 = v5665;

    // 0x1406f2830: or r15, rax
    r15 = v5591;

    // 0x1406f2833: or r15, r13
    r15 = v5703;

    // 0x1406f2836: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4339;

    // 0x1406f283d: or r15, r13
    r15 = v5710;

    // 0x1406f2840: mov rax, r8
    rax = v5441;

    // 0x1406f2843: or r13, r8
    r13 = v5441;

    // 0x1406f284a: add r14, r9
    r14 = v5687;

    // 0x1406f284d: mov r8, qword ptr [rbp - 0x78]
    r8 = v2673;

    // 0x1406f2851: mov r9, qword ptr [rbp - 0x10]
    r9 = v5543;

    // 0x1406f285c: mov r14, r8
    r14 = v5747;

    // 0x1406f286d: sub rcx, r8
    rcx = t205;

    // 0x1406f287a: add r9, rcx
    r9 = t206;

    // 0x1406f287d: imul r9, rdi
    r9 = t207;

    // 0x1406f288e: add rbx, r9
    rbx = v5802;

    // 0x1406f2895: or r15, rax
    r15 = v5719;

    // 0x1406f2898: mov rbx, rax
    rbx = v5726;

    // 0x1406f289b: mov rax, qword ptr [rbp - 0xb8]
    rax = v4531;

    // 0x1406f28a5: imul rax, r15
    rax = v5846;

    // 0x1406f28ba: mov rax, qword ptr [rbp - 0xc0]
    rax = v4565;

    // 0x1406f28c8: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4750;

    // 0x1406f28dd: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4737;

    // 0x1406f28f7: mov rdx, rcx
    rdx = v5933;

    // 0x1406f28fa: mov rax, qword ptr [rbp - 0x58]
    rax = v5571;

    // 0x1406f2907: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4308;

    // 0x1406f290b: or rax, rcx
    rax = v5954;

    // 0x1406f2912: imul rax, rsi
    rax = v5925;

    // 0x1406f2941: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4763;

    // 0x1406f2948: sub rdx, rax
    rdx = t208;

    // 0x1406f2955: add rdx, rsi
    rdx = t209;

    // 0x1406f2958: imul r11, rdx
    r11 = v6045;

    // 0x1406f295c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4780;

    // 0x1406f2963: sub rdi, r11
    rdi = t210;

    // 0x1406f2966: add rdi, rsi
    rdi = t211;

    // 0x1406f2969: mov r9, qword ptr [rbp - 0x60]
    r9 = v4357;

    // 0x1406f2971: sub rdx, r11
    rdx = t212;

    // 0x1406f2974: sub rdx, rdi
    rdx = v6089;

    // 0x1406f297b: add r11, rax
    r11 = t213;

    // 0x1406f297e: add r11, rdi
    r11 = v6109;

    // 0x1406f298b: add rax, r11
    rax = t214;

    // 0x1406f298e: add rax, rdx
    rax = v6127;

    // 0x1406f29a2: add rax, r10
    rax = t215;

    // 0x1406f29a5: mov r8, qword ptr [rbp - 0x30]
    r8 = v3881;

    // 0x1406f29ad: sub r12, rax
    r12 = v5336;

    // 0x1406f29ba: add rdx, r12
    rdx = t216;

    // 0x1406f29c1: add rdx, rax
    rdx = v6166;

    // 0x1406f29ce: sub rax, rdx
    rax = v6200;

    // 0x1406f29d1: add rdx, qword ptr [rbp - 0x20]
    rdx = v4683;

    // 0x1406f29e2: mov r11, qword ptr [rbp - 0x88]
    r11 = v4326;

    // 0x1406f29ed: add rsi, rax
    rsi = v6220;

    // 0x1406f2a01: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3348;

    // 0x1406f2a05: imul rax, rdx
    rax = t217;

    // 0x1406f2a13: imul rsi, rdx
    rsi = t218;

    // 0x1406f2a21: add rdx, rsi
    rdx = t219;

    // 0x1406f2a29: sub rsi, rdx
    rsi = v6263;

    // 0x1406f2a36: add rdi, rsi
    rdi = t220;

    // 0x1406f2a3d: sub rsi, rdi
    rsi = v6281;

    // 0x1406f2a4a: add r8, rsi
    r8 = t221;

    // 0x1406f2a51: sub rsi, r8
    rsi = v6303;

    // 0x1406f2a5e: add r9, rsi
    r9 = t222;

    // 0x1406f2a65: sub rsi, r9
    rsi = v6325;

    // 0x1406f2a72: add r10, rsi
    r10 = t223;

    // 0x1406f2a79: sub rsi, r10
    rsi = v6347;

    // 0x1406f2a86: add r11, rsi
    r11 = t224;

    // 0x1406f2a8d: add rax, qword ptr [rbp - 0x40]
    rax = t225;

    // 0x1406f2a91: add rax, rdx
    rax = v6391;

    // 0x1406f2a94: add rax, rdi
    rax = v6399;

    // 0x1406f2a97: add rax, r8
    rax = v6407;

    // 0x1406f2a9a: add rax, r9
    rax = v6415;

    // 0x1406f2a9d: add rax, r10
    rax = v6423;

    // 0x1406f2aa0: add rax, r11
    rax = v6431;

    // 0x1406f2aad: add rdx, rax
    rdx = t226;

    // 0x1406f2ab0: add rdx, qword ptr [rbp - 0x10]
    rdx = t227;

    // 0x1406f2ab4: mov r12, r14
    r12 = v5773;

    // 0x1406f2abe: pop rbp
    rbp = v2057;

    // 0x142948204: mov rbp, rsp
    rbp = v6480;

    // 0x14294820e: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14294821a: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142948229: mov rsi, qword ptr [r12 + 0x198]
    rsi = v6234;

    // 0x14294828a: imul rax, rdx
    rax = v6625;

    // 0x1429482a0: mov r9, rdx
    r9 = v6654;

    // 0x1429482b0: mov rdx, r8
    rdx = v6502;

    // 0x1429482cc: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v5858;

    // 0x1429482d8: mov r8, r9
    r8 = v6656;

    // 0x1429482e5: add r10, rcx
    r10 = v6738;

    // 0x1429482f1: mov rcx, rbx
    rcx = v6711;

    // 0x1429482f7: mov rax, rbx
    rax = v6711;

    // 0x14294830f: mov r9, rax
    r9 = v6785;

    // 0x142948316: mov r15, r12
    r15 = v6803;

    // 0x142948324: add r15, rdi
    r15 = v6829;

    // 0x14294832e: mov r11, rcx
    r11 = v6769;

    // 0x142948335: mov rax, r10
    rax = v6841;

    // 0x14294833c: add rax, r15
    rax = v6833;

    // 0x142948349: mov r14, rax
    r14 = v6867;

    // 0x14294834f: mov rcx, rax
    rcx = v6867;

    // 0x142948352: mov rdx, rax
    rdx = v6867;

    // 0x142948355: add rax, rsi
    rax = v6875;

    // 0x142948358: add r14, r14
    r14 = v6879;

    // 0x14294835b: mov rsi, rax
    rsi = v6890;

    // 0x14294835e: sub rax, r14
    rax = v6890;

    // 0x142948380: mov r9, rbx
    r9 = v6711;

    // 0x14294839c: mov r14, r15
    r14 = v6833;

    // 0x1429483bf: mov r15, rcx
    r15 = v7021;

    // 0x142948414: mov r9, qword ptr [rbp - 0xf8]
    r9 = v6465;

    // 0x14294841b: mov r13, qword ptr [r9 + 0x100]
    r13 = v5645;

    // 0x142948429: sub r13, r15
    r13 = t228;

    // 0x142948430: add r13, r15
    r13 = v7193;

    // 0x14294843d: mov rsi, rbx
    rsi = v6711;

    // 0x142948440: xor rsi, rax
    rsi = v7235;

    // 0x142948447: mov rcx, rsi
    rcx = v7246;

    // 0x14294844e: mov rdx, rsi
    rdx = v7246;

    // 0x142948465: mov r10, rbx
    r10 = v6711;

    // 0x142948468: mov r11, rbx
    r11 = v6711;

    // 0x14294846b: xor r10, rdi
    r10 = v7282;

    // 0x142948472: mov rcx, r10
    rcx = v7295;

    // 0x142948479: mov rsi, r10
    rsi = v7295;

    // 0x14294848e: mov rdi, rsi
    rdi = v7335;

    // 0x142948491: mov r8, qword ptr [rbp - 0x40]
    r8 = v6502;

    // 0x142948495: mov rax, r8
    rax = v7341;

    // 0x1429484ac: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6528;

    // 0x1429484c1: mov rcx, qword ptr [r9 + 8]
    rcx = v5739;

    // 0x1429484c5: add rcx, rax
    rcx = t229;

    // 0x1429484ea: mov r10, r15
    r10 = v7446;

    // 0x142948500: mov rsi, rdi
    rsi = v7339;

    // 0x14294852c: mov rdi, r11
    rdi = v7286;

    // 0x142948533: xor rdi, rdx
    rdi = v7513;

    // 0x14294853a: mov rcx, rdi
    rcx = v7535;

    // 0x142948541: mov r14, rdi
    r14 = v7535;

    // 0x142948585: xor r11, r14
    r11 = v7621;

    // 0x14294858c: mov rcx, r11
    rcx = v7630;

    // 0x142948593: mov rdx, r11
    rdx = v7630;

    // 0x14294859d: mov rdi, qword ptr [r9]
    rdi = v5749;

    // 0x1429485a7: mov rdi, qword ptr [r9 + 0x30]
    rdi = v2050;

    // 0x1429485ba: mov r12, qword ptr [r9 + 0x50]
    r12 = v5816;

    // 0x1429485c2: mov r12, qword ptr [r9 + 0xe8]
    r12 = v2051;

    // 0x1429485d0: mov r12, qword ptr [r9 + 0x120]
    r12 = v5888;

    // 0x1429485de: mov rdi, qword ptr [r9 + 0x150]
    rdi = v2403;

    // 0x1429485e9: mov r12, qword ptr [r9 + 0x158]
    r12 = v2059;

    // 0x1429485f7: mov r12, qword ptr [r9 + 0x168]
    r12 = v5986;

    // 0x142948605: mov r12, qword ptr [r9 + 0x160]
    r12 = v5978;

    // 0x142948613: mov r12, qword ptr [r9 + 0x170]
    r12 = v6135;

    // 0x14294862b: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6746;

    // 0x142948673: imul rcx, rbx
    rcx = v7895;

    // 0x142948677: mov rax, qword ptr [rbp - 0x40]
    rax = v6502;

    // 0x14294868c: mov r8, qword ptr [rbp - 0xd0]
    r8 = v6581;

    // 0x142948693: imul rdx, r8
    rdx = v7915;

    // 0x1429486c0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6528;

    // 0x1429486d8: imul rcx, rbx
    rcx = v8006;

    // 0x1429486e5: imul rdx, r8
    rdx = v8020;

    // 0x14294870f: mov r13, qword ptr [rbp - 0x78]
    r13 = v6656;

    // 0x142948717: add rcx, r14
    rcx = v8083;

    // 0x14294871a: mov r14, rsi
    r14 = v7987;

    // 0x142948729: mov r12, rsi
    r12 = v7987;

    // 0x142948741: mov rsi, r13
    rsi = v8091;

    // 0x142948768: mov r13, qword ptr [rbp - 0xf0]
    r13 = v6515;

    // 0x142948783: imul r11, rbx
    r11 = v8203;

    // 0x142948787: mov r9, qword ptr [rbp - 0x58]
    r9 = v6596;

    // 0x142948797: mov r14, r8
    r14 = v7923;

    // 0x14294879a: imul rdx, r8
    rdx = v8219;

    // 0x1429487cd: imul r11, rbx
    r11 = v8280;

    // 0x1429487dd: imul rdx, r8
    rdx = v8294;

    // 0x142948810: imul r11, rbx
    r11 = v8370;

    // 0x142948820: imul rdx, r8
    rdx = v8384;

    // 0x142948853: imul r11, rbx
    r11 = v8443;

    // 0x142948863: imul rdx, r8
    rdx = v8457;

    // 0x142948895: imul r15, rbx
    r15 = v8533;

    // 0x1429488a5: imul rdx, r8
    rdx = v8553;

    // 0x1429488d9: imul r11, rbx
    r11 = v8612;

    // 0x1429488e9: imul rdx, r8
    rdx = v8626;

    // 0x142948909: mov r8, qword ptr [rbp - 0x50]
    r8 = v7368;

    // 0x14294891a: mov r15, rax
    r15 = v7901;

    // 0x14294892e: imul rax, rbx
    rax = v8726;

    // 0x142948938: imul rcx, r14
    rcx = v8740;

    // 0x14294893f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7737;

    // 0x142948965: imul rdx, rbx
    rdx = v8792;

    // 0x142948975: imul rcx, r14
    rcx = v8806;

    // 0x142948986: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7698;

    // 0x1429489ad: mov r11, rdx
    r11 = v8883;

    // 0x1429489b0: mov rcx, r9
    rcx = v8209;

    // 0x1429489c9: mov r8, r11
    r8 = v8885;

    // 0x1429489dd: add rax, rdx
    rax = v8935;

    // 0x142948a19: add rdx, qword ptr [rbp - 0x100]
    rdx = t230;

    // 0x142948a20: sub rdx, r9
    rdx = v9005;

    // 0x142948a26: add rax, r9
    rax = v9021;

    // 0x142948a2d: add rax, rdx
    rax = v9029;

    // 0x142948a62: imul r10, rbx
    r10 = v9083;

    // 0x142948a86: imul rax, r14
    rax = v9122;

    // 0x142948aaa: sub rcx, rdi
    rcx = v9179;

    // 0x142948ac0: add r10, rdi
    r10 = v9213;

    // 0x142948ac7: mov r9, rsi
    r9 = v8147;

    // 0x142948aca: add r10, rdx
    r10 = v9221;

    // 0x142948afe: imul rdx, r14
    rdx = v9282;

    // 0x142948b08: mov rcx, r11
    rcx = v9051;

    // 0x142948b28: mov rdi, rcx
    rdi = v9332;

    // 0x142948b35: mov r8, qword ptr [rbp - 0x28]
    r8 = v7286;

    // 0x142948b39: xor r8, rax
    r8 = v9342;

    // 0x142948b40: mov rcx, r8
    rcx = v9353;

    // 0x142948b47: mov rsi, r8
    rsi = v9353;

    // 0x142948b55: add rdi, rdx
    rdi = v9340;

    // 0x142948b70: mov r15, qword ptr [rbp - 0x38]
    r15 = v7737;

    // 0x142948b74: mov r8, r15
    r8 = v9418;

    // 0x142948b77: xor r8, rax
    r8 = t231;

    // 0x142948b7a: imul r8, rax
    r8 = t232;

    // 0x142948b7e: mov rcx, r8
    rcx = v9429;

    // 0x142948b81: shr rcx, 0x3c
    rcx = t233;

    // 0x142948b85: mov rdx, r8
    rdx = v9429;

    // 0x142948b88: shr rdx, 0x20
    rdx = t234;

    // 0x142948b8c: shr rdx, cl
    rdx = t235;

    // 0x142948b93: mov r9, rsi
    r9 = v9458;

    // 0x142948b9d: xor rdx, r8
    rdx = t236;

    // 0x142948ba0: imul rdx, rax
    rdx = t237;

    // 0x142948bae: mov r8, r15
    r8 = v9418;

    // 0x142948bb1: xor r8, rsi
    r8 = t238;

    // 0x142948bb4: imul r8, rsi
    r8 = t239;

    // 0x142948bb8: mov rcx, r8
    rcx = v9500;

    // 0x142948bbb: shr rcx, 0x3c
    rcx = t240;

    // 0x142948bbf: mov rax, r8
    rax = v9500;

    // 0x142948bc2: shr rax, 0x20
    rax = t241;

    // 0x142948bc6: shr rax, cl
    rax = t242;

    // 0x142948bc9: xor rax, r8
    rax = t243;

    // 0x142948bcc: imul rax, rsi
    rax = t244;

    // 0x142948bdd: xor rdx, rax
    rdx = t245;

    // 0x142948bec: xor r8, rdx
    r8 = t246;

    // 0x142948bf6: sete cl
    rcx = t247;

    // 0x142948bf9: mov r10d, ecx
    r10 = t248;

    // 0x142948c0c: mov r8, r15
    r8 = v9418;

    // 0x142948c0f: xor r8, rdx
    r8 = t249;

    // 0x142948c12: imul r8, rdx
    r8 = t250;

    // 0x142948c16: mov rcx, r8
    rcx = v9607;

    // 0x142948c19: shr rcx, 0x3c
    rcx = t251;

    // 0x142948c1d: mov r9, r8
    r9 = v9607;

    // 0x142948c20: shr r9, 0x20
    r9 = t252;

    // 0x142948c24: shr r9, cl
    r9 = t253;

    // 0x142948c27: xor r9, r8
    r9 = t254;

    // 0x142948c2a: imul r9, rdx
    r9 = t255;

    // 0x142948c2e: xor r9, rax
    r9 = t256;

    // 0x142948c3b: xor rcx, r9
    rcx = t257;

    // 0x142948c45: sete r11b
    r11 = t258;

    // 0x142948c57: mov r8, r15
    r8 = v9418;

    // 0x142948c5a: xor r8, rdx
    r8 = t259;

    // 0x142948c5d: imul r8, rdx
    r8 = t260;

    // 0x142948c61: mov rcx, r8
    rcx = v9691;

    // 0x142948c64: shr rcx, 0x3c
    rcx = t261;

    // 0x142948c68: mov r9, r8
    r9 = v9691;

    // 0x142948c6b: shr r9, 0x20
    r9 = t262;

    // 0x142948c6f: shr r9, cl
    r9 = t263;

    // 0x142948c72: xor r9, r8
    r9 = t264;

    // 0x142948c75: imul r9, rdx
    r9 = t265;

    // 0x142948c79: xor r9, rax
    r9 = t266;

    // 0x142948c7c: mov eax, r11d
    rax = t267;

    // 0x142948c7f: and al, r10b
    rax = t268;

    // 0x142948c8c: xor rcx, r9
    rcx = t269;

    // 0x142948c9b: sete cl
    rcx = t270;

    // 0x142948ca4: movzx eax, al
    rax = t271;

    // 0x142948ca7: and eax, ecx
    rax = t272;

    // 0x142948ca9: mov r9, rax
    r9 = v9784;

    // 0x142948cb6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7685;

    // 0x142948cba: mov r8, rdi
    r8 = v9795;

    // 0x142948cc4: mov rcx, r8
    rcx = v9806;

    // 0x142948ccb: mov rdx, r8
    rdx = v9806;

    // 0x142948cd2: shr rdx, cl
    rdx = v9821;

    // 0x142948cd5: or r9d, ebx
    r9 = t273;

    // 0x142948cd8: mov r10, r9
    r10 = v9836;

    // 0x142948cf3: mov r9, rdi
    r9 = v9795;

    // 0x142948cfd: mov rcx, r9
    rcx = v9878;

    // 0x142948d04: mov rax, r9
    rax = v9878;

    // 0x142948d15: imul rsi, r10
    rsi = t274;

    // 0x142948d29: sub r9, rsi
    r9 = t275;

    // 0x142948d33: imul r9, rcx
    r9 = v9933;

    // 0x142948d5e: mov r8, rdi
    r8 = v9795;

    // 0x142948d68: mov rcx, r8
    rcx = v10002;

    // 0x142948d6f: mov r11, r8
    r11 = v10002;

    // 0x142948d97: sete r10b
    r10 = t276;

    // 0x142948da9: mov r8, rdi
    r8 = v9795;

    // 0x142948db3: mov rcx, r8
    rcx = v10086;

    // 0x142948dba: mov r11, r8
    r11 = v10086;

    // 0x142948dfb: mov rcx, rdi
    rcx = v10168;

    // 0x142948e02: mov r8, rdi
    r8 = v10168;

    // 0x142948e1d: add r9, rsi
    r9 = t277;

    // 0x142948e20: mov rax, r8
    rax = v10208;

    // 0x142948e23: sub rax, r9
    rax = t278;

    // 0x142948e30: add rdi, rax
    rdi = t279;

    // 0x142948e33: mov eax, r10d
    rax = t280;

    // 0x142948e36: and al, bl
    rax = t281;

    // 0x142948e38: and al, r11b
    rax = t281;

    // 0x142948e41: mov rsi, rax
    rsi = v10273;

    // 0x142948e52: mov r15, qword ptr [rbp - 0xc0]
    r15 = v7672;

    // 0x142948e59: mov rdx, r15
    rdx = v10295;

    // 0x142948e5c: xor rdx, rax
    rdx = t282;

    // 0x142948e5f: imul rdx, rax
    rdx = t283;

    // 0x142948e63: mov rcx, rdx
    rcx = v10306;

    // 0x142948e66: shr rcx, 0x3c
    rcx = t284;

    // 0x142948e6a: mov rbx, rdx
    rbx = v10306;

    // 0x142948e6d: shr rbx, 0x20
    rbx = t285;

    // 0x142948e71: shr rbx, cl
    rbx = t286;

    // 0x142948e78: add rdi, r9
    rdi = v10226;

    // 0x142948e7b: xor rbx, rdx
    rbx = t287;

    // 0x142948e7e: imul rbx, rax
    rbx = t288;

    // 0x142948e8c: mov rdx, r15
    rdx = v10295;

    // 0x142948e8f: mov rsi, r15
    rsi = v10295;

    // 0x142948e92: xor rdx, rax
    rdx = t289;

    // 0x142948e95: imul rdx, rax
    rdx = t290;

    // 0x142948e99: mov rcx, rdx
    rcx = v10371;

    // 0x142948e9c: shr rcx, 0x3c
    rcx = t291;

    // 0x142948ea0: mov r8, rdx
    r8 = v10371;

    // 0x142948ea3: shr r8, 0x20
    r8 = t292;

    // 0x142948ea7: shr r8, cl
    r8 = t293;

    // 0x142948eaa: xor r8, rdx
    r8 = t294;

    // 0x142948ead: imul r8, rax
    r8 = t295;

    // 0x142948eb4: mov r12, qword ptr [rbp - 0xb8]
    r12 = v8885;

    // 0x142948ec8: sub r15, rdi
    r15 = t296;

    // 0x142948ed6: xor r8, rbx
    r8 = t297;

    // 0x142948ef4: mov rdx, rsi
    rdx = v10362;

    // 0x142948ef7: xor rdx, rax
    rdx = t298;

    // 0x142948efa: imul rdx, rax
    rdx = t299;

    // 0x142948efe: mov rcx, rdx
    rcx = v10481;

    // 0x142948f01: shr rcx, 0x3c
    rcx = t300;

    // 0x142948f05: mov r8, rdx
    r8 = v10481;

    // 0x142948f08: shr r8, 0x20
    r8 = t301;

    // 0x142948f0c: shr r8, cl
    r8 = t302;

    // 0x142948f0f: xor r8, rdx
    r8 = t303;

    // 0x142948f12: imul r8, rax
    r8 = t304;

    // 0x142948f16: xor r8, rbx
    r8 = t305;

    // 0x142948f26: sete r13b
    r13 = t306;

    // 0x142948f38: mov rdx, rsi
    rdx = v10362;

    // 0x142948f3b: xor rdx, rax
    rdx = t307;

    // 0x142948f3e: imul rdx, rax
    rdx = t308;

    // 0x142948f42: mov rcx, rdx
    rcx = v10555;

    // 0x142948f45: shr rcx, 0x3c
    rcx = t309;

    // 0x142948f49: mov r8, rdx
    r8 = v10555;

    // 0x142948f4c: shr r8, 0x20
    r8 = t310;

    // 0x142948f50: shr r8, cl
    r8 = t311;

    // 0x142948f53: xor r8, rdx
    r8 = t312;

    // 0x142948f56: imul r8, rax
    r8 = t313;

    // 0x142948f5a: xor r8, rbx
    r8 = t314;

    // 0x142948f6a: sete r14b
    r14 = t315;

    // 0x142948f7c: mov rdx, rsi
    rdx = v10362;

    // 0x142948f7f: xor rdx, rax
    rdx = t316;

    // 0x142948f82: imul rdx, rax
    rdx = t317;

    // 0x142948f86: mov rcx, rdx
    rcx = v10629;

    // 0x142948f89: shr rcx, 0x3c
    rcx = t318;

    // 0x142948f8d: mov rsi, rdx
    rsi = v10629;

    // 0x142948f90: shr rsi, 0x20
    rsi = t319;

    // 0x142948f94: shr rsi, cl
    rsi = t320;

    // 0x142948f97: xor rsi, rdx
    rsi = t321;

    // 0x142948f9a: imul rsi, rax
    rsi = t322;

    // 0x142948f9e: xor rsi, rbx
    rsi = t323;

    // 0x142948fa8: mov rax, rsi
    rax = v10669;

    // 0x142948fab: sub rax, rdi
    rax = t324;

    // 0x142948fae: sub rax, r15
    rax = v10689;

    // 0x142948fbb: mov r10, qword ptr [rbp - 0x28]
    r10 = v7286;

    // 0x142948fbf: mov r11, r10
    r11 = v10707;

    // 0x142948fc2: xor r11, rdx
    r11 = v10705;

    // 0x142948fc9: mov rcx, r11
    rcx = v10718;

    // 0x142948fd0: mov r8, r11
    r8 = v10718;

    // 0x142948fe4: add r9, rax
    r9 = t325;

    // 0x142948ff8: mov r11, r10
    r11 = v10707;

    // 0x142948ffb: xor r11, rdx
    r11 = v10768;

    // 0x142949002: mov rcx, r11
    rcx = v10779;

    // 0x142949009: mov rax, r11
    rax = v10779;

    // 0x14294901a: and r13b, byte ptr [rbp - 1]
    r13 = t326;

    // 0x14294901e: and r13b, r14b
    r13 = t327;

    // 0x142949021: movzx ecx, r13b
    rcx = t328;

    // 0x142949033: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6528;

    // 0x142949037: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6656;

    // 0x142949042: add r13, rdi
    r13 = v10339;

    // 0x14294904f: sub rdx, r13
    rdx = t329;

    // 0x142949085: mov r11, r10
    r11 = v10707;

    // 0x142949088: xor r11, r8
    r11 = v10942;

    // 0x14294908f: mov rcx, r11
    rcx = v10953;

    // 0x142949096: mov rbx, r11
    rbx = v10953;

    // 0x1429490c9: mov r11, r10
    r11 = v10707;

    // 0x1429490cc: xor r11, rbx
    r11 = v11016;

    // 0x1429490d3: mov rcx, r11
    rcx = v11027;

    // 0x1429490da: mov r14, r11
    r14 = v11027;

    // 0x14294911d: mov r11, r10
    r11 = v10707;

    // 0x142949120: xor r11, r8
    r11 = v11118;

    // 0x142949127: mov rcx, r11
    rcx = v11129;

    // 0x14294912e: mov r14, r11
    r14 = v11129;

    // 0x142949142: sub r14, rdi
    r14 = t330;

    // 0x142949145: sub r14, r15
    r14 = v11176;

    // 0x142949148: sub r14, r9
    r14 = v11184;

    // 0x14294914b: sub r14, rdx
    r14 = v11192;

    // 0x142949158: add rsi, r14
    rsi = t331;

    // 0x14294915b: add r13, qword ptr [rbp - 0x108]
    r13 = t332;

    // 0x142949162: add r13, rdx
    r13 = v11218;

    // 0x14294916f: add rax, r13
    rax = t333;

    // 0x142949172: mov r8, rax
    r8 = v11236;

    // 0x14294917f: mov r15, rax
    r15 = v11248;

    // 0x14294918c: mov rdi, r10
    rdi = v10707;

    // 0x14294918f: xor rdi, rax
    rdi = v11261;

    // 0x142949196: mov rcx, rdi
    rcx = v11272;

    // 0x14294919d: mov rdx, rdi
    rdx = v11272;

    // 0x1429491a7: add r8, rsi
    r8 = v11244;

    // 0x1429491bb: xor r10, rsi
    r10 = v11320;

    // 0x1429491c2: mov rcx, r10
    rcx = v11329;

    // 0x1429491c9: mov r9, r10
    r9 = v11329;

    // 0x14294920d: mov r9, rcx
    r9 = v11416;

    // 0x14294921f: mov rsi, r9
    rsi = v11443;

    // 0x142949222: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6769;

    // 0x14294922a: mov r8, rcx
    r8 = v11457;

    // 0x142949231: mov r11, r8
    r11 = v11474;

    // 0x142949238: mov rdx, r9
    rdx = v11443;

    // 0x14294923b: mov r14, qword ptr [rbp - 0x70]
    r14 = v6785;

    // 0x142949243: mov r10, rdx
    r10 = v11491;

    // 0x14294924a: add r10, rsi
    r10 = v11468;

    // 0x14294924d: mov rdi, r10
    rdi = v11504;

    // 0x142949250: add r10, r11
    r10 = v11480;

    // 0x142949267: add rcx, r9
    rcx = v11533;

    // 0x14294926e: add r8, rcx
    r8 = v11545;

    // 0x142949271: add r8, rax
    r8 = v11537;

    // 0x142949278: add rdx, r8
    rdx = v11568;

    // 0x14294928b: mov r9, rax
    r9 = v11600;

    // 0x1429492a2: mov rcx, qword ptr [rbp - 0x120]
    rcx = v9235;

    // 0x1429492a9: mov rsi, qword ptr [rbp - 0x118]
    rsi = v9386;

    // 0x1429492bb: mov rax, r8
    rax = v11624;

    // 0x1429492c9: or rax, r9
    rax = v11607;

    // 0x1429492da: mov rsi, qword ptr [rbp - 0x178]
    rsi = v7386;

    // 0x1429492ef: add r14, rdx
    r14 = v11707;

    // 0x1429492f2: mov r12, qword ptr [rbp - 0x20]
    r12 = v6528;

    // 0x1429492ff: mov rax, qword ptr [rbp - 0xc8]
    rax = v8953;

    // 0x142949309: add rax, rdx
    rax = v11707;

    // 0x14294930c: mov r11, qword ptr [rbp - 0xb0]
    r11 = v9836;

    // 0x142949313: imul r14, r11
    r14 = t334;

    // 0x142949317: mov r13, qword ptr [rbp - 0x50]
    r13 = v10273;

    // 0x14294931b: or r13, qword ptr [rbp - 0x58]
    r13 = v9941;

    // 0x14294931f: sub rax, r14
    rax = t335;

    // 0x142949322: imul rax, r13
    rax = v11768;

    // 0x142949326: mov rdi, qword ptr [rbp - 0x180]
    rdi = v7407;

    // 0x14294932d: sub rdi, r14
    rdi = t336;

    // 0x142949330: sub rdi, rax
    rdi = t337;

    // 0x142949333: add rdi, r8
    rdi = t338;

    // 0x142949346: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10432;

    // 0x14294934a: or rsi, qword ptr [rbp - 0xd8]
    rsi = v10837;

    // 0x142949351: mov rdx, rdi
    rdx = v11798;

    // 0x142949358: mov rbx, rsi
    rbx = v11825;

    // 0x14294935b: sub rcx, r14
    rcx = t339;

    // 0x14294935e: sub rcx, rax
    rcx = t340;

    // 0x142949361: sub rcx, rdx
    rcx = v11848;

    // 0x14294936e: add rsi, rcx
    rsi = t341;

    // 0x142949371: add r14, qword ptr [rbp - 0x158]
    r14 = t342;

    // 0x142949378: add r14, rax
    r14 = t343;

    // 0x14294937b: sub rdi, rdx
    rdi = v11798;

    // 0x14294937e: add r14, rdx
    r14 = v11882;

    // 0x142949381: mov r10, qword ptr [rbp - 0x30]
    r10 = v10890;

    // 0x142949389: sub rdi, rsi
    rdi = v11890;

    // 0x14294938c: add r14, rsi
    r14 = v11898;

    // 0x142949393: add r14, rdi
    r14 = v11920;

    // 0x142949396: mov rax, qword ptr [rbp - 0x190]
    rax = v7345;

    // 0x1429493a4: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v7672;

    // 0x1429493b5: add rsi, rcx
    rsi = t344;

    // 0x1429493b8: mov rdx, qword ptr [rbp - 0x170]
    rdx = v7460;

    // 0x1429493bf: mov r9, qword ptr [rbp - 0x40]
    r9 = v6502;

    // 0x1429493c6: add rdx, qword ptr [rbp - 0x38]
    rdx = t345;

    // 0x1429493ca: add rsi, rax
    rsi = t346;

    // 0x1429493cd: mov rcx, rax
    rcx = v11942;

    // 0x1429493e0: mov rcx, r11
    rcx = v11753;

    // 0x1429493e3: imul rcx, rsi
    rcx = t347;

    // 0x1429493e7: sub rdx, rcx
    rdx = t348;

    // 0x1429493ea: imul rdx, r13
    rdx = v12015;

    // 0x1429493ee: sub rax, rcx
    rax = t349;

    // 0x1429493f1: add rcx, rdx
    rcx = t350;

    // 0x1429493f4: sub rax, rdx
    rax = t351;

    // 0x1429493f7: sub rsi, rcx
    rsi = t352;

    // 0x1429493fa: mov rdx, rsi
    rdx = v12051;

    // 0x1429493fd: mov rdi, rsi
    rdi = v12051;

    // 0x142949408: sub rax, rdx
    rax = v12043;

    // 0x142949415: add rsi, rax
    rsi = t353;

    // 0x142949418: mov rax, qword ptr [rbp - 0x48]
    rax = v7939;

    // 0x14294941c: add rax, rcx
    rax = t354;

    // 0x14294941f: sub rdi, rdx
    rdi = v12061;

    // 0x142949422: add rax, rdx
    rax = v12098;

    // 0x142949429: mov rcx, rdi
    rcx = v12106;

    // 0x14294942c: sub rcx, rsi
    rcx = v12126;

    // 0x14294942f: add rax, rsi
    rax = v12114;

    // 0x14294943d: add rax, rcx
    rax = v12136;

    // 0x142949460: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7698;

    // 0x142949464: sub rcx, rdx
    rcx = t355;

    // 0x142949471: add rax, rcx
    rax = t356;

    // 0x142949474: imul rax, r11
    rax = t357;

    // 0x142949482: imul r11, rdx
    r11 = t358;

    // 0x142949486: sub r11, rax
    r11 = t359;

    // 0x14294948d: imul r11, r13
    r11 = v12223;

    // 0x142949491: add r11, rax
    r11 = t360;

    // 0x142949494: or r10, r15
    r10 = v11259;

    // 0x142949497: or r10, rbx
    r10 = v11838;

    // 0x14294949a: lea rax, [r11 + rdx]
    rax = t361;

    // 0x14294949e: neg r11
    r11 = t362;

    // 0x1429494a9: add r11, rax
    r11 = v12268;

    // 0x1429494ac: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v7846;

    // 0x1429494b3: or rcx, qword ptr [rbp - 0x1a8]
    rcx = v7595;

    // 0x1429494bc: or rcx, qword ptr [rbp - 0x1b0]
    rcx = v7486;

    // 0x1429494c6: mov rdx, qword ptr [rbp - 0x128]
    rdx = v9750;

    // 0x1429494cd: or rdx, qword ptr [rbp - 0x140]
    rdx = t363;

    // 0x1429494d6: or rdx, qword ptr [rbp - 0x130]
    rdx = t364;

    // 0x1429494dd: setne cl
    rcx = t365;

    // 0x1429494e2: or rcx, r13
    rcx = v11761;

    // 0x1429494e5: or rcx, r10
    rcx = v12358;

    // 0x1429494f2: imul rax, rcx
    rax = v12372;

    // 0x142949503: imul rcx, r9
    rcx = v11964;

    // 0x14294950b: mov r13, qword ptr [rbp - 0xc8]
    r13 = v8953;

    // 0x142949515: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7750;

    // 0x14294951c: or eax, ecx
    rax = t366;

    // 0x14294951e: lea r12d, [rcx + r13]
    r12 = t367;

    // 0x142949522: mov esi, r12d
    rsi = t367;

    // 0x14294952e: mov edi, ecx
    rdi = t368;

    // 0x142949530: and edi, r10d
    rdi = t369;

    // 0x142949533: and esi, r10d
    rsi = t370;

    // 0x142949539: mov r15, r13
    r15 = v12403;

    // 0x142949540: mov rax, rcx
    rax = v12407;

    // 0x142949543: shr rax, 0x16
    rax = t371;

    // 0x142949547: mov r9d, eax
    r9 = t372;

    // 0x14294954a: and r9d, r10d
    r9 = t373;

    // 0x14294954d: lea r8d, [r15 + rax]
    r8 = t374;

    // 0x142949551: or eax, r15d
    rax = t375;

    // 0x142949560: seta bl
    rbx = t376;

    // 0x142949563: add r8d, edx
    r8 = t374;

    // 0x142949566: mov esi, r8d
    rsi = t374;

    // 0x142949569: and esi, r10d
    rsi = t377;

    // 0x14294956f: sub r8d, ebx
    r8 = t378;

    // 0x142949572: and r10d, r8d
    r10 = t379;

    // 0x142949575: shl r8, 0x16
    r8 = t380;

    // 0x142949579: or r12, r8
    r12 = v12575;

    // 0x142949580: mov rdi, rcx
    rdi = v12407;

    // 0x142949583: shr rdi, 0x2c
    rdi = t381;

    // 0x14294958a: or r8d, edi
    r8 = t382;

    // 0x1429495b1: seta cl
    rcx = t383;

    // 0x1429495b4: add eax, ebx
    rax = t384;

    // 0x1429495b6: neg eax
    rax = t385;

    // 0x1429495bf: sete dl
    rdx = t386;

    // 0x1429495c2: and edx, ebx
    rdx = t387;

    // 0x1429495c4: or edx, ecx
    rdx = t388;

    // 0x1429495c6: add edx, r8d
    rdx = t389;

    // 0x1429495c9: add r13d, edi
    r13 = t390;

    // 0x1429495cc: add r13d, r9d
    r13 = t390;

    // 0x1429495cf: sub r13d, edx
    r13 = t391;

    // 0x1429495dc: and r10, r12
    r10 = t392;

    // 0x1429495df: shl r13, 0x2c
    r13 = t393;

    // 0x1429495e3: or r10, r13
    r10 = t394;

    // 0x1429495e6: mov rcx, qword ptr [rbp - 0x148]
    rcx = v10051;

    // 0x1429495f4: mov r13, qword ptr [rbp - 0x20]
    r13 = v6528;

    // 0x1429495fd: mov dl, byte ptr [rbp - 2]
    rdx = t395;

    // 0x142949609: mov r12, qword ptr [rbp - 0xf8]
    r12 = v6465;

    // 0x142949610: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v11301;

    // 0x142949620: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12159;

    // 0x14294962e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12388;

    // 0x142949644: mov rsi, qword ptr [rbp - 0x38]
    rsi = v12261;

    // 0x142949648: or rsi, rax
    rsi = v12905;

    // 0x14294964b: or rax, qword ptr [rbp - 0x18]
    rax = v11838;

    // 0x14294964f: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v7711;

    // 0x142949656: sub rdx, r10
    rdx = t396;

    // 0x14294965d: mov r15, qword ptr [rbp - 0x80]
    r15 = v7698;

    // 0x142949661: mov rcx, r15
    rcx = v12937;

    // 0x142949664: sub rcx, r10
    rcx = t397;

    // 0x142949667: sub rcx, rax
    rcx = v12941;

    // 0x14294966a: sub rdx, rax
    rdx = v12925;

    // 0x14294966d: add rax, r10
    rax = v12788;

    // 0x142949675: add rax, rcx
    rax = v12965;

    // 0x142949678: sub rdx, rcx
    rdx = v12957;

    // 0x142949683: add rdx, rax
    rdx = v12977;

    // 0x1429496a6: add rcx, rax
    rcx = v13022;

    // 0x1429496a9: imul rcx, qword ptr [rbp - 0x1d0]
    rcx = t398;

    // 0x1429496d1: add rcx, rax
    rcx = v13053;

    // 0x1429496d4: imul rcx, qword ptr [rbp - 0x100]
    rcx = t399;

    // 0x1429496e4: mov r14, qword ptr [rbp - 0xe8]
    r14 = v7750;

    // 0x1429496eb: mov rax, r14
    rax = v13078;

    // 0x1429496ee: sub rax, r10
    rax = t400;

    // 0x1429496f5: add rax, r10
    rax = v12788;

    // 0x14294970a: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v7776;

    // 0x142949719: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v7763;

    // 0x142949723: mov eax, dword ptr [rbp - 0x8c]
    rax = t401;

    // 0x142949729: and al, byte ptr [rbp - 9]
    rax = t402;

    // 0x14294972c: movzx eax, al
    rax = t403;

    // 0x14294972f: mov ebx, dword ptr [rbp - 0x90]
    rbx = t404;

    // 0x142949735: and ebx, eax
    rbx = t405;

    // 0x142949755: mov rax, qword ptr [rbp - 0x78]
    rax = v6656;

    // 0x14294975f: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v6581;

    // 0x142949768: mov r8, qword ptr [rbp - 0xb8]
    r8 = v8885;

    // 0x142949796: mov cl, byte ptr [rbp - 4]
    rcx = t315;

    // 0x142949799: and cl, byte ptr [rbp - 1]
    rcx = t406;

    // 0x14294979c: and cl, byte ptr [rbp - 5]
    rcx = t407;

    // 0x14294979f: movzx ecx, cl
    rcx = t408;

    // 0x1429497aa: or ecx, ebx
    rcx = t409;

    // 0x1429497ac: mov rax, rcx
    rax = v13321;

    // 0x1429497af: mul rdx
    rax = t410;
    rdx = t411;

    // 0x1429497b2: imul rsi, rcx
    rsi = t412;

    // 0x1429497b6: mov rcx, rsi
    rcx = v13335;

    // 0x1429497b9: add rcx, rdx
    rcx = t413;

    // 0x1429497bc: add rax, r10
    rax = t414;

    // 0x1429497bf: adc rcx, r11
    rcx = t415;

    // 0x1429497ed: mov rcx, qword ptr [rbp - 0x110]
    rcx = v11514;

    // 0x1429497f4: mov rdx, rcx
    rdx = v13406;

    // 0x1429497f7: lea rax, [rcx + rdi]
    rax = v13398;

    // 0x1429497fe: add rcx, rcx
    rcx = v13412;

    // 0x142949801: mov rsi, rax
    rsi = v13410;

    // 0x142949804: sub rax, rcx
    rax = v13410;

    // 0x142949807: mov r9, qword ptr [rbp - 0x68]
    r9 = v11607;

    // 0x14294980b: mov rcx, r9
    rcx = v13437;

    // 0x142949812: mov r8, qword ptr [rbp - 0x70]
    r8 = v11664;

    // 0x142949820: mov r8, rdi
    r8 = v13398;

    // 0x14294986b: sub rax, r14
    rax = t416;

    // 0x14294986e: mov r13, qword ptr [rbp - 0xb0]
    r13 = v9836;

    // 0x142949875: imul rax, r13
    rax = t417;

    // 0x142949879: add rax, r14
    rax = t418;

    // 0x14294987c: mov rsi, qword ptr [rbp - 0x198]
    rsi = v9051;

    // 0x142949883: sub rsi, rax
    rsi = t419;

    // 0x142949886: imul rsi, qword ptr [rbp - 0x60]
    rsi = v13610;

    // 0x14294988b: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v7789;

    // 0x142949892: sub rdx, rax
    rdx = t420;

    // 0x142949895: sub rdx, rsi
    rdx = t421;

    // 0x142949898: sub r15, rax
    r15 = t422;

    // 0x14294989b: sub r15, rsi
    r15 = t423;

    // 0x14294989e: add rsi, rax
    rsi = t424;

    // 0x1429498a1: mov rax, rdx
    rax = v13632;

    // 0x1429498a4: mov r9, qword ptr [rbp - 0x18]
    r9 = v11838;

    // 0x1429498ac: sub r15, rax
    r15 = v13648;

    // 0x1429498af: sub rdx, rax
    rdx = v13632;

    // 0x1429498b2: add rsi, rax
    rsi = v13656;

    // 0x1429498b5: mov rbx, qword ptr [rbp - 0x30]
    rbx = v10890;

    // 0x1429498bd: sub rdx, r15
    rdx = v13680;

    // 0x1429498c0: add rsi, r15
    rsi = v13688;

    // 0x1429498c3: mov r11, qword ptr [rbp - 0xa0]
    r11 = v11259;

    // 0x1429498ce: add rsi, rdx
    rsi = v13710;

    // 0x1429498d9: mov rdi, qword ptr [rbp - 0x188]
    rdi = v9458;

    // 0x1429498e0: mov rcx, qword ptr [rbp - 0x168]
    rcx = v10208;

    // 0x142949905: mov r8, qword ptr [rbp - 0x50]
    r8 = v10273;

    // 0x142949910: mov rsi, qword ptr [rbp - 0x108]
    rsi = v7659;

    // 0x142949917: sub rcx, rax
    rcx = v13780;

    // 0x14294991a: sub rcx, rsi
    rcx = t425;

    // 0x142949927: add rdx, rcx
    rdx = t426;

    // 0x14294992a: mov rcx, rdi
    rcx = v13743;

    // 0x14294992d: add rcx, rsi
    rcx = t427;

    // 0x142949930: add rcx, rax
    rcx = v13818;

    // 0x14294993d: add rax, rcx
    rax = t428;

    // 0x142949944: add rax, rdx
    rax = v13836;

    // 0x142949959: add rax, qword ptr [rbp - 0x160]
    rax = t429;

    // 0x142949968: mov r10, qword ptr [rbp - 0xf0]
    r10 = v6515;

    // 0x14294996f: add rsi, r10
    rsi = t430;

    // 0x14294997c: add rcx, rsi
    rcx = t431;

    // 0x14294997f: add rcx, rax
    rcx = v13893;

    // 0x142949994: imul rax, r13
    rax = t432;

    // 0x1429499a2: imul rdx, r13
    rdx = t433;

    // 0x1429499b0: add rcx, rdx
    rcx = t434;

    // 0x1429499b3: imul rcx, qword ptr [rbp - 0x58]
    rcx = v13934;

    // 0x1429499b8: sub rdx, rcx
    rdx = t435;

    // 0x1429499c5: add rsi, rdx
    rsi = t436;

    // 0x1429499cc: sub rdx, rsi
    rdx = v13946;

    // 0x1429499d9: add rdi, rdx
    rdi = t437;

    // 0x1429499e0: sub rdx, rdi
    rdx = v13968;

    // 0x1429499ed: add r8, rdx
    r8 = t438;

    // 0x1429499f4: sub rdx, r8
    rdx = v13990;

    // 0x142949a01: add r9, rdx
    r9 = t439;

    // 0x142949a08: add rax, r10
    rax = t440;

    // 0x142949a0b: add rax, rcx
    rax = t441;

    // 0x142949a0e: add rax, rsi
    rax = v14042;

    // 0x142949a11: add rax, rdi
    rax = v14050;

    // 0x142949a14: add rax, r8
    rax = v14058;

    // 0x142949a17: add rax, r9
    rax = v14066;

    // 0x142949a24: add rcx, rax
    rcx = t442;

    // 0x142949a27: add rcx, qword ptr [rbp - 0xa8]
    rcx = t443;

    // 0x142949a35: pop rbp
    rbp = v6475;

    // 0x14048b0f6: mov rsp, r12
    rsp = v12826;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11932;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12852;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12293;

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
    r9 = v12997;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5858;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13032;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13063;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13094;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t444;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13724;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v14132;

    // 0x14014ff7b: mov rax, rcx
    rax = v14126;

    // 0x14014ff88: mov r10, rsi
    r10 = v14261;

    // 0x14014ff8b: imul r10, r8
    r10 = t445;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14269;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t446;

    // 0x14014ff96: mov rcx, r10
    rcx = v14269;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t447;

    // 0x14014ff9d: shr rbx, cl
    rbx = t448;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v14183;

    // 0x14014ffa3: xor rbx, r10
    rbx = t449;

    // 0x14014ffa6: imul rbx, r8
    rbx = t450;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t451;

    // 0x14014ffad: shl rax, 0x30
    rax = t452;

    // 0x14014ffb1: or rax, r9
    rax = t453;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t454;

    // 0x14014ffc9: neg rcx
    rcx = t455;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t456;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t457;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t458;

    // 0x14014fff8: imul rdx, rbx
    rdx = t459;

    // 0x140150003: sub r9, rdx
    r9 = t460;

    // 0x140150006: mov rdx, rax
    rdx = v14325;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t461;
    *(uint8_t*)0x7fff001fee4e = t462;
    *(uint8_t*)0x7fff001fee4d = t463;
    *(uint8_t*)0x7fff001fee4c = t464;
    *(uint8_t*)0x7fff001fee4b = t465;
    *(uint8_t*)0x7fff001fee4a = t466;
    *(uint8_t*)0x7fff001fee49 = t467;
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
    *(uint8_t*)0x7fff001fee77 = t468;
    *(uint8_t*)0x7fff001fee76 = t469;
    *(uint8_t*)0x7fff001fee75 = t470;
    *(uint8_t*)0x7fff001fee74 = t471;
    *(uint8_t*)0x7fff001fee73 = t472;
    *(uint8_t*)0x7fff001fee72 = t473;
    *(uint8_t*)0x7fff001fee71 = t474;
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
    *(uint8_t*)0x7fff001fee97 = t475;
    *(uint8_t*)0x7fff001fee96 = t476;
    *(uint8_t*)0x7fff001fee95 = t477;
    *(uint8_t*)0x7fff001fee94 = t478;
    *(uint8_t*)0x7fff001fee93 = t479;
    *(uint8_t*)0x7fff001fee92 = t480;
    *(uint8_t*)0x7fff001fee91 = t481;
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
    *(uint8_t*)0x7fff001feecf = t482;
    *(uint8_t*)0x7fff001feece = t483;
    *(uint8_t*)0x7fff001feecd = t484;
    *(uint8_t*)0x7fff001feecc = t485;
    *(uint8_t*)0x7fff001feecb = t486;
    *(uint8_t*)0x7fff001feeca = t487;
    *(uint8_t*)0x7fff001feec9 = t488;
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
    *(uint8_t*)0x7fff001fee27 = t489;
    *(uint8_t*)0x7fff001fee26 = t490;
    *(uint8_t*)0x7fff001fee25 = t491;
    *(uint8_t*)0x7fff001fee24 = t492;
    *(uint8_t*)0x7fff001fee23 = t493;
    *(uint8_t*)0x7fff001fee22 = t494;
    *(uint8_t*)0x7fff001fee21 = t495;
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
    *(uint8_t*)0x7fff001fef2f = t496;
    *(uint8_t*)0x7fff001fef2e = t497;
    *(uint8_t*)0x7fff001fef2d = t498;
    *(uint8_t*)0x7fff001fef2c = t499;
    *(uint8_t*)0x7fff001fef2b = t500;
    *(uint8_t*)0x7fff001fef2a = t501;
    *(uint8_t*)0x7fff001fef29 = t502;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t503;
    *(uint8_t*)0x7fff001fef3e = t504;
    *(uint8_t*)0x7fff001fef3d = t505;
    *(uint8_t*)0x7fff001fef3c = t506;
    *(uint8_t*)0x7fff001fef3b = t507;
    *(uint8_t*)0x7fff001fef3a = t508;
    *(uint8_t*)0x7fff001fef39 = t509;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t510;
    *(uint8_t*)0x7fff001fef46 = t511;
    *(uint8_t*)0x7fff001fef45 = t512;
    *(uint8_t*)0x7fff001fef44 = t513;
    *(uint8_t*)0x7fff001fef43 = t514;
    *(uint8_t*)0x7fff001fef42 = t515;
    *(uint8_t*)0x7fff001fef41 = t516;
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
    *(uint8_t*)0x7fff001fef67 = t517;
    *(uint8_t*)0x7fff001fef66 = t518;
    *(uint8_t*)0x7fff001fef65 = t519;
    *(uint8_t*)0x7fff001fef64 = t520;
    *(uint8_t*)0x7fff001fef63 = t521;
    *(uint8_t*)0x7fff001fef62 = t522;
    *(uint8_t*)0x7fff001fef61 = t523;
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
    *(uint8_t*)0x7fff001fef97 = t524;
    *(uint8_t*)0x7fff001fef96 = t525;
    *(uint8_t*)0x7fff001fef95 = t526;
    *(uint8_t*)0x7fff001fef94 = t527;
    *(uint8_t*)0x7fff001fef93 = t528;
    *(uint8_t*)0x7fff001fef92 = t529;
    *(uint8_t*)0x7fff001fef91 = t530;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t531;
    *(uint8_t*)0x7fff001fef9e = t532;
    *(uint8_t*)0x7fff001fef9d = t533;
    *(uint8_t*)0x7fff001fef9c = t534;
    *(uint8_t*)0x7fff001fef9b = t535;
    *(uint8_t*)0x7fff001fef9a = t536;
    *(uint8_t*)0x7fff001fef99 = t537;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t538;
    *(uint8_t*)0x7fff001fefb6 = t539;
    *(uint8_t*)0x7fff001fefb5 = t540;
    *(uint8_t*)0x7fff001fefb4 = t541;
    *(uint8_t*)0x7fff001fefb3 = t542;
    *(uint8_t*)0x7fff001fefb2 = t543;
    *(uint8_t*)0x7fff001fefb1 = t544;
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

    // 0x14040d122: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400db925: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400db936: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1406f1e86: push rbp
    *(uint8_t*)0x7fff001fee37 = t517;
    *(uint8_t*)0x7fff001fee36 = t518;
    *(uint8_t*)0x7fff001fee35 = t519;
    *(uint8_t*)0x7fff001fee34 = t520;
    *(uint8_t*)0x7fff001fee33 = t521;
    *(uint8_t*)0x7fff001fee32 = t522;
    *(uint8_t*)0x7fff001fee31 = t523;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406f1e99: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1406f1eb2: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5e47b9feec311eb9;

    // 0x1406f1ec5: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd93f3d522e2c5d25;

    // 0x1406f1ecb: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v2838;

    // 0x1406f1ede: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd93f3d522e2c5d26;

    // 0x1406f1efc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5e47b9feec311eba;

    // 0x1406f1f03: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2891;

    // 0x1406f1f13: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xaf0a9491fa379be2;

    // 0x1406f1f1c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2921;

    // 0x1406f1f3d: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2947;

    // 0x1406f200f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t545;
    *(uint8_t*)0x7fff001fedde = t546;
    *(uint8_t*)0x7fff001feddd = t547;
    *(uint8_t*)0x7fff001feddc = t548;
    *(uint8_t*)0x7fff001feddb = t549;
    *(uint8_t*)0x7fff001fedda = t550;
    *(uint8_t*)0x7fff001fedd9 = t551;
    *(uint64_t*)0x7fff001fedd8 = v3076;

    // 0x1406f2023: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3225;

    // 0x1406f202b: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3244;

    // 0x1406f2071: cmp r9, rcx
    *(bytes<0>*)<sym> = t552;

    // 0x1406f207c: and eax, esi
    *(bytes<0>*)<sym> = t553;

    // 0x1406f207e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t554;
    *(uint8_t*)0x7fff001fedc6 = t555;
    *(uint8_t*)0x7fff001fedc5 = t556;
    *(uint8_t*)0x7fff001fedc4 = t557;
    *(uint8_t*)0x7fff001fedc3 = t558;
    *(uint8_t*)0x7fff001fedc2 = t559;
    *(uint8_t*)0x7fff001fedc1 = t560;
    *(uint64_t*)0x7fff001fedc0 = v3348;

    // 0x1406f20ca: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1406f2100: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t561;
    *(uint8_t*)0x7fff001fed56 = t562;
    *(uint8_t*)0x7fff001fed55 = t563;
    *(uint8_t*)0x7fff001fed54 = t564;
    *(uint8_t*)0x7fff001fed53 = t565;
    *(uint8_t*)0x7fff001fed52 = t566;
    *(uint8_t*)0x7fff001fed51 = t567;
    *(uint64_t*)0x7fff001fed50 = v3366;

    // 0x1406f217b: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v2870;

    // 0x1406f2182: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3662;

    // 0x1406f2235: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3881;

    // 0x1406f2288: cmp r9, rcx
    *(bytes<0>*)<sym> = t568;

    // 0x1406f2299: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4002;

    // 0x1406f2394: cmp r13, rcx
    *(bytes<0>*)<sym> = t569;

    // 0x1406f23a8: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v4308;

    // 0x1406f23b0: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4326;

    // 0x1406f23ba: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v4339;

    // 0x1406f23c4: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4357;

    // 0x1406f23e0: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t570;
    *(uint8_t*)0x7fff001fed66 = t571;
    *(uint8_t*)0x7fff001fed65 = t572;
    *(uint8_t*)0x7fff001fed64 = t573;
    *(uint8_t*)0x7fff001fed63 = t558;
    *(uint8_t*)0x7fff001fed62 = t559;
    *(uint8_t*)0x7fff001fed61 = t560;
    *(uint64_t*)0x7fff001fed60 = v4402;

    // 0x1406f240f: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3901;

    // 0x1406f248c: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t574;
    *(uint8_t*)0x7fff001fed76 = t575;
    *(uint8_t*)0x7fff001fed75 = t576;
    *(uint8_t*)0x7fff001fed74 = t577;
    *(uint8_t*)0x7fff001fed73 = t578;
    *(uint8_t*)0x7fff001fed72 = t579;
    *(uint8_t*)0x7fff001fed71 = t580;
    *(uint64_t*)0x7fff001fed70 = v4565;

    // 0x1406f249d: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v4531;

    // 0x1406f24cd: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4636;

    // 0x1406f24e0: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4683;

    // 0x1406f24ec: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t581;
    *(uint8_t*)0x7fff001fed9e = t582;
    *(uint8_t*)0x7fff001fed9d = t583;
    *(uint8_t*)0x7fff001fed9c = t584;
    *(uint8_t*)0x7fff001fed9b = t585;
    *(uint8_t*)0x7fff001fed9a = t586;
    *(uint8_t*)0x7fff001fed99 = t587;
    *(uint64_t*)0x7fff001fed98 = v4698;

    // 0x1406f24fa: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4711;

    // 0x1406f2505: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t588;
    *(uint8_t*)0x7fff001fed96 = t589;
    *(uint8_t*)0x7fff001fed95 = t590;
    *(uint8_t*)0x7fff001fed94 = t591;
    *(uint8_t*)0x7fff001fed93 = t592;
    *(uint8_t*)0x7fff001fed92 = t593;
    *(uint8_t*)0x7fff001fed91 = t594;
    *(uint64_t*)0x7fff001fed90 = v4724;

    // 0x1406f2513: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4737;

    // 0x1406f2521: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4750;

    // 0x1406f252f: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t595;
    *(uint8_t*)0x7fff001fed6e = t596;
    *(uint8_t*)0x7fff001fed6d = t597;
    *(uint8_t*)0x7fff001fed6c = t598;
    *(uint8_t*)0x7fff001fed6b = t599;
    *(uint8_t*)0x7fff001fed6a = t600;
    *(uint8_t*)0x7fff001fed69 = t601;
    *(uint64_t*)0x7fff001fed68 = v4763;

    // 0x1406f2542: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4780;

    // 0x1406f258c: cmp rdi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406f2595: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406f25d7: mov qword ptr [r13 + rax], rcx
    *(uint64_t*)0x7fff001fed30 = v4972;

    // 0x1406f25fb: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v5011;

    // 0x1406f260e: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v5038;

    // 0x1406f2616: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5057;

    // 0x1406f2628: movdqu xmmword ptr [rax + rcx], xmm0
    *(uint128_t*)0x7fff001fed30 = 0xffffffffffffffffbc4e5d3fd2381b00;

    // 0x1406f27b1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t602;
    *(uint8_t*)0x7fff001fee26 = t603;
    *(uint8_t*)0x7fff001fee25 = t604;
    *(uint8_t*)0x7fff001fee24 = t605;
    *(uint8_t*)0x7fff001fee23 = t606;
    *(uint8_t*)0x7fff001fee22 = t607;
    *(uint8_t*)0x7fff001fee21 = t608;
    *(uint64_t*)0x7fff001fee20 = v5543;

    // 0x1406f27bf: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v5571;

    // 0x1406f2855: mov qword ptr [r8], r9
    *(uint8_t*)0x7fff001fee47 = t609;
    *(uint8_t*)0x7fff001fee46 = t610;
    *(uint8_t*)0x7fff001fee45 = t611;
    *(uint8_t*)0x7fff001fee44 = t612;
    *(uint8_t*)0x7fff001fee43 = t613;
    *(uint8_t*)0x7fff001fee42 = t614;
    *(uint8_t*)0x7fff001fee41 = t615;
    *(uint64_t*)0x7fff001fee40 = v5749;

    // 0x1406f2858: mov qword ptr [r8 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t616;
    *(uint8_t*)0x7fff001fee4e = t617;
    *(uint8_t*)0x7fff001fee4d = t618;
    *(uint8_t*)0x7fff001fee4c = t619;
    *(uint8_t*)0x7fff001fee4b = t620;
    *(uint8_t*)0x7fff001fee4a = t621;
    *(uint8_t*)0x7fff001fee49 = t622;
    *(uint64_t*)0x7fff001fee48 = v5739;

    // 0x1406f2891: mov qword ptr [r14 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t623;
    *(uint8_t*)0x7fff001fee96 = t624;
    *(uint8_t*)0x7fff001fee95 = t625;
    *(uint8_t*)0x7fff001fee94 = t626;
    *(uint8_t*)0x7fff001fee93 = t627;
    *(uint8_t*)0x7fff001fee92 = t628;
    *(uint8_t*)0x7fff001fee91 = t629;
    *(uint64_t*)0x7fff001fee90 = v5816;

    // 0x1406f28ac: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5858;

    // 0x1406f28b3: mov qword ptr [r14 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t630;
    *(uint8_t*)0x7fff001fef46 = t631;
    *(uint8_t*)0x7fff001fef45 = t632;
    *(uint8_t*)0x7fff001fef44 = t633;
    *(uint8_t*)0x7fff001fef43 = t634;
    *(uint8_t*)0x7fff001fef42 = t635;
    *(uint8_t*)0x7fff001fef41 = t636;
    *(uint64_t*)0x7fff001fef40 = v5645;

    // 0x1406f28c1: mov qword ptr [r14 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t637;
    *(uint8_t*)0x7fff001fef66 = t638;
    *(uint8_t*)0x7fff001fef65 = t639;
    *(uint8_t*)0x7fff001fef64 = t640;
    *(uint8_t*)0x7fff001fef63 = t641;
    *(uint8_t*)0x7fff001fef62 = t642;
    *(uint8_t*)0x7fff001fef61 = t643;
    *(uint64_t*)0x7fff001fef60 = v5888;

    // 0x1406f291e: mov qword ptr [r14 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v5986;

    // 0x1406f2925: mov qword ptr [r14 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v5978;

    // 0x1406f2991: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t644;
    *(uint8_t*)0x7fff001fefb6 = t645;
    *(uint8_t*)0x7fff001fefb5 = t646;
    *(uint8_t*)0x7fff001fefb4 = t647;
    *(uint8_t*)0x7fff001fefb3 = t648;
    *(uint8_t*)0x7fff001fefb2 = t649;
    *(uint8_t*)0x7fff001fefb1 = t650;
    *(uint64_t*)0x7fff001fefb0 = v6135;

    // 0x1406f29f0: mov qword ptr [r14 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6234;

    // 0x142948203: push rbp
    *(uint8_t*)0x7fff001fee37 = t651;
    *(uint8_t*)0x7fff001fee36 = t652;
    *(uint8_t*)0x7fff001fee35 = t653;
    *(uint8_t*)0x7fff001fee34 = t654;
    *(uint8_t*)0x7fff001fee33 = t655;
    *(uint8_t*)0x7fff001fee32 = t656;
    *(uint8_t*)0x7fff001fee31 = t657;
    *(uint64_t*)0x7fff001fee30 = v6475;

    // 0x142948216: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v6502;

    // 0x142948222: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v6515;

    // 0x142948248: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x39178462a3c0b001;

    // 0x14294824b: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14294825b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x39178462a3c0b002;

    // 0x14294825e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x67;
    *(uint8_t*)0x7fff001fee16 = 0x6;
    *(uint8_t*)0x7fff001fee15 = 0x93;
    *(uint8_t*)0x7fff001fee14 = 0x24;
    *(uint8_t*)0x7fff001fee13 = 0xc7;
    *(uint8_t*)0x7fff001fee12 = 0x44;
    *(uint8_t*)0x7fff001fee11 = 0xb8;
    *(uint64_t*)0x7fff001fee10 = v6528;

    // 0x142948265: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6581;

    // 0x142948276: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6596;

    // 0x14294829a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb3e543200a423362;

    // 0x1429482db: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6656;

    // 0x1429482e8: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v6746;

    // 0x142948301: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v6465;

    // 0x142948312: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6785;

    // 0x142948331: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v6769;

    // 0x142948387: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v6965;

    // 0x1429483c9: cmp rdi, r14
    *(bytes<0>*)<sym> = v6829;

    // 0x1429483d0: cmp rcx, r14
    *(bytes<0>*)<sym> = v7021;

    // 0x1429483e2: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429483fd: cmp rsi, rdx
    *(bytes<0>*)<sym> = v7037;

    // 0x142948422: mov qword ptr [rbp - 0x1d0], r13
    *(uint8_t*)0x7fff001fec67 = t658;
    *(uint8_t*)0x7fff001fec66 = t659;
    *(uint8_t*)0x7fff001fec65 = t660;
    *(uint8_t*)0x7fff001fec64 = t661;
    *(uint8_t*)0x7fff001fec63 = t662;
    *(uint8_t*)0x7fff001fec62 = t663;
    *(uint8_t*)0x7fff001fec61 = t664;
    *(uint64_t*)0x7fff001fec60 = v7202;

    // 0x14294849b: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0xff;
    *(uint8_t*)0x7fff001feca6 = 0xff;
    *(uint8_t*)0x7fff001feca5 = 0x80;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0xff;
    *(uint8_t*)0x7fff001feca2 = 0xe0;
    *(uint8_t*)0x7fff001feca1 = 0x10;
    *(uint64_t*)0x7fff001feca0 = v7345;

    // 0x1429484b3: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7368;

    // 0x1429484ba: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0xc1;
    *(uint8_t*)0x7fff001fecbe = 0x98;
    *(uint8_t*)0x7fff001fecbd = 0xe4;
    *(uint8_t*)0x7fff001fecbc = 0x85;
    *(uint8_t*)0x7fff001fecbb = 0x76;
    *(uint8_t*)0x7fff001fecba = 0x30;
    *(uint8_t*)0x7fff001fecb9 = 0x5f;
    *(uint64_t*)0x7fff001fecb8 = v7386;

    // 0x1429484c8: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t665;
    *(uint8_t*)0x7fff001fecb6 = t666;
    *(uint8_t*)0x7fff001fecb5 = t667;
    *(uint8_t*)0x7fff001fecb4 = t668;
    *(uint8_t*)0x7fff001fecb3 = t669;
    *(uint8_t*)0x7fff001fecb2 = t670;
    *(uint8_t*)0x7fff001fecb1 = t671;
    *(uint64_t*)0x7fff001fecb0 = v7407;

    // 0x1429484dc: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x9;
    *(uint8_t*)0x7fff001fed56 = 0x83;
    *(uint8_t*)0x7fff001fed55 = 0x52;
    *(uint8_t*)0x7fff001fed54 = 0xfd;
    *(uint8_t*)0x7fff001fed53 = 0x1;
    *(uint8_t*)0x7fff001fed52 = 0xb8;
    *(uint8_t*)0x7fff001fed51 = 0x1b;
    *(uint64_t*)0x7fff001fed50 = v7428;

    // 0x142948512: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v7486;

    // 0x14294851c: mov dword ptr [rbp - 0x98], ebx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x14294852f: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v7286;

    // 0x142948555: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7475;

    // 0x142948566: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v7595;

    // 0x142948578: mov byte ptr [rbp - 0xa], al
    *(uint8_t*)0x7fff001fee26 = 0x1;

    // 0x1429485a0: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t672;
    *(uint8_t*)0x7fff001fed2e = t673;
    *(uint8_t*)0x7fff001fed2d = t674;
    *(uint8_t*)0x7fff001fed2c = t675;
    *(uint8_t*)0x7fff001fed2b = t676;
    *(uint8_t*)0x7fff001fed2a = t677;
    *(uint8_t*)0x7fff001fed29 = t678;
    *(uint64_t*)0x7fff001fed28 = v7659;

    // 0x1429485ab: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t679;
    *(uint8_t*)0x7fff001fed76 = t680;
    *(uint8_t*)0x7fff001fed75 = t681;
    *(uint8_t*)0x7fff001fed74 = t682;
    *(uint8_t*)0x7fff001fed73 = t683;
    *(uint8_t*)0x7fff001fed72 = t684;
    *(uint8_t*)0x7fff001fed71 = t685;
    *(uint64_t*)0x7fff001fed70 = v7672;

    // 0x1429485b6: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v7685;

    // 0x1429485be: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t686;
    *(uint8_t*)0x7fff001fedb6 = t687;
    *(uint8_t*)0x7fff001fedb5 = t688;
    *(uint8_t*)0x7fff001fedb4 = t689;
    *(uint8_t*)0x7fff001fedb3 = t690;
    *(uint8_t*)0x7fff001fedb2 = t691;
    *(uint8_t*)0x7fff001fedb1 = t692;
    *(uint64_t*)0x7fff001fedb0 = v7698;

    // 0x1429485c9: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = t693;
    *(uint8_t*)0x7fff001fec7e = t694;
    *(uint8_t*)0x7fff001fec7d = t695;
    *(uint8_t*)0x7fff001fec7c = t696;
    *(uint8_t*)0x7fff001fec7b = t697;
    *(uint8_t*)0x7fff001fec7a = t698;
    *(uint8_t*)0x7fff001fec79 = t699;
    *(uint64_t*)0x7fff001fec78 = v7711;

    // 0x1429485d7: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = t700;
    *(uint8_t*)0x7fff001fed36 = t701;
    *(uint8_t*)0x7fff001fed35 = t702;
    *(uint8_t*)0x7fff001fed34 = t703;
    *(uint8_t*)0x7fff001fed33 = t704;
    *(uint8_t*)0x7fff001fed32 = t705;
    *(uint8_t*)0x7fff001fed31 = t706;
    *(uint64_t*)0x7fff001fed30 = v7724;

    // 0x1429485e5: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t707;
    *(uint8_t*)0x7fff001fedfe = t708;
    *(uint8_t*)0x7fff001fedfd = t709;
    *(uint8_t*)0x7fff001fedfc = t710;
    *(uint8_t*)0x7fff001fedfb = t711;
    *(uint8_t*)0x7fff001fedfa = t712;
    *(uint8_t*)0x7fff001fedf9 = t713;
    *(uint64_t*)0x7fff001fedf8 = v7737;

    // 0x1429485f0: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t714;
    *(uint8_t*)0x7fff001fed4e = t715;
    *(uint8_t*)0x7fff001fed4d = t716;
    *(uint8_t*)0x7fff001fed4c = t717;
    *(uint8_t*)0x7fff001fed4b = t718;
    *(uint8_t*)0x7fff001fed4a = t719;
    *(uint8_t*)0x7fff001fed49 = t720;
    *(uint64_t*)0x7fff001fed48 = v7750;

    // 0x1429485fe: mov qword ptr [rbp - 0x1c8], r12
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v7763;

    // 0x14294860c: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v7776;

    // 0x14294861a: mov qword ptr [rbp - 0x1d8], r12
    *(uint8_t*)0x7fff001fec5f = t721;
    *(uint8_t*)0x7fff001fec5e = t722;
    *(uint8_t*)0x7fff001fec5d = t723;
    *(uint8_t*)0x7fff001fec5c = t724;
    *(uint8_t*)0x7fff001fec5b = t725;
    *(uint8_t*)0x7fff001fec5a = t726;
    *(uint8_t*)0x7fff001fec59 = t727;
    *(uint64_t*)0x7fff001fec58 = v7789;

    // 0x14294862f: mov qword ptr [rcx + rdi], r13
    *(uint64_t*)0x7fff001fec40 = v7227;

    // 0x14294864e: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v7846;

    // 0x14294865d: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint32_t*)0x7fff001fed9c = 0x1;

    // 0x142948668: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x74;
    *(uint8_t*)0x7fff001fecc6 = 0xc1;
    *(uint8_t*)0x7fff001fecc5 = 0x55;
    *(uint8_t*)0x7fff001fecc4 = 0xda;
    *(uint8_t*)0x7fff001fecc3 = 0x90;
    *(uint8_t*)0x7fff001fecc2 = 0x7e;
    *(uint8_t*)0x7fff001fecc1 = 0x3;
    *(uint64_t*)0x7fff001fecc0 = v7460;

    // 0x1429486ab: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v7939;

    // 0x142948757: mov dword ptr [r11 + rcx], edx
    *(uint32_t*)0x7fff001fec40 = 0x48d4ff59;

    // 0x1429488fa: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint128_t*)0x7fff001fec40 = 0x48d4ff59;

    // 0x142948923: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0xf4;
    *(uint8_t*)0x7fff001fecde = 0xc5;
    *(uint8_t*)0x7fff001fecdd = 0xba;
    *(uint8_t*)0x7fff001fecdc = 0x29;
    *(uint8_t*)0x7fff001fecdb = 0x6f;
    *(uint8_t*)0x7fff001fecda = 0xad;
    *(uint8_t*)0x7fff001fecd9 = 0xed;
    *(uint64_t*)0x7fff001fecd8 = v8707;

    // 0x142948943: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec47 = t728;
    *(uint8_t*)0x7fff001fec46 = t729;
    *(uint8_t*)0x7fff001fec45 = t730;
    *(uint8_t*)0x7fff001fec44 = t731;
    *(uint8_t*)0x7fff001fec43 = t732;
    *(uint8_t*)0x7fff001fec42 = t733;
    *(uint8_t*)0x7fff001fec41 = t734;
    *(uint64_t*)0x7fff001fec40 = v8760;

    // 0x14294898a: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec47 = t735;
    *(uint8_t*)0x7fff001fec46 = t736;
    *(uint8_t*)0x7fff001fec45 = t737;
    *(uint8_t*)0x7fff001fec44 = t738;
    *(uint8_t*)0x7fff001fec43 = t739;
    *(uint8_t*)0x7fff001fec42 = t740;
    *(uint8_t*)0x7fff001fec41 = t741;
    *(uint64_t*)0x7fff001fec40 = v8844;

    // 0x1429489a7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc9a6fd01b97b59e4;

    // 0x1429489cc: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8885;

    // 0x1429489ee: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8953;

    // 0x142948a3e: mov qword ptr [rbp - 0x198], r11
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v9051;

    // 0x142948acd: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xea;
    *(uint8_t*)0x7fff001fed16 = 0x74;
    *(uint8_t*)0x7fff001fed15 = 0x85;
    *(uint8_t*)0x7fff001fed14 = 0xb4;
    *(uint8_t*)0x7fff001fed13 = 0xaa;
    *(uint8_t*)0x7fff001fed12 = 0x65;
    *(uint8_t*)0x7fff001fed11 = 0x3a;
    *(uint64_t*)0x7fff001fed10 = v9235;

    // 0x142948b58: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x14;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v9386;

    // 0x142948b96: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0xe9;
    *(uint8_t*)0x7fff001fecae = 0x79;
    *(uint8_t*)0x7fff001fecad = 0x5b;
    *(uint8_t*)0x7fff001fecac = 0x4c;
    *(uint8_t*)0x7fff001fecab = 0x6b;
    *(uint8_t*)0x7fff001fecaa = 0xcf;
    *(uint8_t*)0x7fff001feca9 = 0xfc;
    *(uint64_t*)0x7fff001feca8 = v9458;

    // 0x142948bef: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t742;
    *(uint8_t*)0x7fff001fecf6 = t743;
    *(uint8_t*)0x7fff001fecf5 = t744;
    *(uint8_t*)0x7fff001fecf4 = t745;
    *(uint8_t*)0x7fff001fecf3 = t746;
    *(uint8_t*)0x7fff001fecf2 = t747;
    *(uint8_t*)0x7fff001fecf1 = t748;
    *(uint64_t*)0x7fff001fecf0 = v9566;

    // 0x142948bf9: mov r10d, ecx
    *(bytes<0>*)<sym> = t749;

    // 0x142948bfc: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = t749;

    // 0x142948c3e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t750;
    *(uint8_t*)0x7fff001fed06 = t751;
    *(uint8_t*)0x7fff001fed05 = t752;
    *(uint8_t*)0x7fff001fed04 = t753;
    *(uint8_t*)0x7fff001fed03 = t754;
    *(uint8_t*)0x7fff001fed02 = t755;
    *(uint8_t*)0x7fff001fed01 = t756;
    *(uint64_t*)0x7fff001fed00 = v9656;

    // 0x142948c49: mov byte ptr [rbp - 9], r11b
    *(uint8_t*)0x7fff001fee27 = t757;
    *(uint8_t*)0x7fff001fee27 = t757;

    // 0x142948c7c: mov eax, r11d
    *(bytes<0>*)<sym> = t758;

    // 0x142948c8f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t759;
    *(uint8_t*)0x7fff001fed0e = t760;
    *(uint8_t*)0x7fff001fed0d = t761;
    *(uint8_t*)0x7fff001fed0c = t762;
    *(uint8_t*)0x7fff001fed0b = t763;
    *(uint8_t*)0x7fff001fed0a = t764;
    *(uint8_t*)0x7fff001fed09 = t765;
    *(uint64_t*)0x7fff001fed08 = v9750;

    // 0x142948c9e: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = t766;
    *(uint32_t*)0x7fff001feda4 = t767;

    // 0x142948ca4: movzx eax, al
    *(bytes<0>*)<sym> = t768;
    *(bytes<0>*)<sym> = t769;

    // 0x142948ca7: and eax, ecx
    *(bytes<0>*)<sym> = t770;

    // 0x142948cd5: or r9d, ebx
    *(bytes<0>*)<sym> = t771;

    // 0x142948cdb: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t772;
    *(uint8_t*)0x7fff001fed86 = t773;
    *(uint8_t*)0x7fff001fed85 = t774;
    *(uint8_t*)0x7fff001fed84 = t775;
    *(uint8_t*)0x7fff001fed83 = t776;
    *(uint8_t*)0x7fff001fed82 = t777;
    *(uint8_t*)0x7fff001fed81 = t778;
    *(uint64_t*)0x7fff001fed80 = v9836;

    // 0x142948d2f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9941;

    // 0x142948d47: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x8e;
    *(uint8_t*)0x7fff001fece6 = 0x6b;
    *(uint8_t*)0x7fff001fece5 = 0xd7;
    *(uint8_t*)0x7fff001fece4 = 0xb0;
    *(uint8_t*)0x7fff001fece3 = 0xa8;
    *(uint8_t*)0x7fff001fece2 = 0xd2;
    *(uint8_t*)0x7fff001fece1 = 0xf7;
    *(uint64_t*)0x7fff001fece0 = v9967;

    // 0x142948d90: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x94;
    *(uint8_t*)0x7fff001fecee = 0x21;
    *(uint8_t*)0x7fff001feced = 0x48;
    *(uint8_t*)0x7fff001fecec = 0xc0;
    *(uint8_t*)0x7fff001feceb = 0x8a;
    *(uint8_t*)0x7fff001fecea = 0xf9;
    *(uint8_t*)0x7fff001fece9 = 0xfb;
    *(uint64_t*)0x7fff001fece8 = v10051;

    // 0x142948d9b: mov byte ptr [rbp - 7], r10b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x142948ddb: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xfe;
    *(uint8_t*)0x7fff001fecfe = 0x56;
    *(uint8_t*)0x7fff001fecfd = 0x9c;
    *(uint8_t*)0x7fff001fecfc = 0xe7;
    *(uint8_t*)0x7fff001fecfb = 0x1c;
    *(uint8_t*)0x7fff001fecfa = 0x10;
    *(uint8_t*)0x7fff001fecf9 = 0xc2;
    *(uint64_t*)0x7fff001fecf8 = v10135;

    // 0x142948de6: mov byte ptr [rbp - 6], r11b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x142948e16: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0xcb;
    *(uint8_t*)0x7fff001fecce = 0x46;
    *(uint8_t*)0x7fff001feccd = 0x87;
    *(uint8_t*)0x7fff001feccc = 0xbd;
    *(uint8_t*)0x7fff001feccb = 0x57;
    *(uint8_t*)0x7fff001fecca = 0xd1;
    *(uint8_t*)0x7fff001fecc9 = 0x8a;
    *(uint64_t*)0x7fff001fecc8 = v10208;

    // 0x142948e33: mov eax, r10d
    *(bytes<0>*)<sym> = t779;

    // 0x142948e44: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10273;

    // 0x142948ece: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10432;

    // 0x142948ee3: cmp r8, rax
    *(bytes<0>*)<sym> = t780;

    // 0x142948ee6: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t781;
    *(uint8_t*)0x7fff001fee2f = t781;

    // 0x142948f23: cmp r8, rax
    *(bytes<0>*)<sym> = t782;

    // 0x142948f2a: mov byte ptr [rbp - 5], r13b
    *(uint8_t*)0x7fff001fee2b = t783;
    *(uint8_t*)0x7fff001fee2b = t783;

    // 0x142948f67: cmp r8, rax
    *(bytes<0>*)<sym> = t784;

    // 0x142948f6e: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = t785;
    *(uint8_t*)0x7fff001fee2c = t785;

    // 0x142948fa1: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t786;
    *(uint8_t*)0x7fff001fecd6 = t787;
    *(uint8_t*)0x7fff001fecd5 = t788;
    *(uint8_t*)0x7fff001fecd4 = t789;
    *(uint8_t*)0x7fff001fecd3 = t790;
    *(uint8_t*)0x7fff001fecd2 = t791;
    *(uint8_t*)0x7fff001fecd1 = t792;
    *(uint64_t*)0x7fff001fecd0 = v10669;

    // 0x142949021: movzx ecx, r13b
    *(bytes<0>*)<sym> = t793;
    *(bytes<0>*)<sym> = t794;

    // 0x142949028: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10837;

    // 0x142949055: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10890;

    // 0x14294906c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xdc9c65fee7f2975;

    // 0x142949075: mov dword ptr [rbp - 0x88], ebx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1429490b4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1d4ada97e785289e;

    // 0x1429490bb: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142949103: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4ea909e81ae176e2;

    // 0x14294910d: mov dword ptr [rbp - 0x84], esi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1429491aa: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t795;
    *(uint8_t*)0x7fff001fed8e = t796;
    *(uint8_t*)0x7fff001fed8d = t797;
    *(uint8_t*)0x7fff001fed8c = t798;
    *(uint8_t*)0x7fff001fed8b = t799;
    *(uint8_t*)0x7fff001fed8a = t800;
    *(uint8_t*)0x7fff001fed89 = t801;
    *(uint64_t*)0x7fff001fed88 = v11301;

    // 0x1429491e4: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0xba;
    *(uint8_t*)0x7fff001fee0e = 0x15;
    *(uint8_t*)0x7fff001fee0d = 0x3;
    *(uint8_t*)0x7fff001fee0c = 0xac;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0xad;
    *(uint8_t*)0x7fff001fee09 = 0x77;
    *(uint64_t*)0x7fff001fee08 = v11380;

    // 0x142949253: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11514;

    // 0x142949291: cmp rsi, rdi
    *(bytes<0>*)<sym> = v11468;

    // 0x1429492b0: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11630;

    // 0x1429492b4: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11607;

    // 0x1429492b8: cmp r9, rdi
    *(bytes<0>*)<sym> = v11607;

    // 0x1429492c1: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11664;

    // 0x142949400: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11838;

    // 0x142949432: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11259;

    // 0x142949440: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t802;
    *(uint8_t*)0x7fff001fedee = t803;
    *(uint8_t*)0x7fff001feded = t804;
    *(uint8_t*)0x7fff001fedec = t805;
    *(uint8_t*)0x7fff001fedeb = t806;
    *(uint8_t*)0x7fff001fedea = t807;
    *(uint8_t*)0x7fff001fede9 = t808;
    *(uint64_t*)0x7fff001fede8 = v12159;

    // 0x142949489: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11761;

    // 0x1429494a5: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12261;

    // 0x142949507: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v12388;

    // 0x14294951c: or eax, ecx
    *(bytes<0>*)<sym> = t809;

    // 0x14294951e: lea r12d, [rcx + r13]
    *(bytes<0>*)<sym> = t809;

    // 0x14294952e: mov edi, ecx
    *(bytes<0>*)<sym> = t809;

    // 0x142949530: and edi, r10d
    *(bytes<0>*)<sym> = t810;

    // 0x142949533: and esi, r10d
    *(bytes<0>*)<sym> = t811;

    // 0x142949547: mov r9d, eax
    *(bytes<0>*)<sym> = t812;

    // 0x14294954a: and r9d, r10d
    *(bytes<0>*)<sym> = t813;

    // 0x14294954d: lea r8d, [r15 + rax]
    *(bytes<0>*)<sym> = t812;

    // 0x142949551: or eax, r15d
    *(bytes<0>*)<sym> = t812;

    // 0x142949556: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294955d: cmp r12d, esi
    *(bytes<0>*)<sym> = t814;

    // 0x142949569: and esi, r10d
    *(bytes<0>*)<sym> = t815;

    // 0x14294956f: sub r8d, ebx
    *(bytes<0>*)<sym> = t816;

    // 0x142949572: and r10d, r8d
    *(bytes<0>*)<sym> = t817;

    // 0x14294958a: or r8d, edi
    *(bytes<0>*)<sym> = t818;

    // 0x14294958f: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294959b: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429495ae: cmp r10d, esi
    *(bytes<0>*)<sym> = t819;

    // 0x1429495b4: add eax, ebx
    *(bytes<0>*)<sym> = t820;

    // 0x1429495b6: neg eax
    *(bytes<0>*)<sym> = t821;

    // 0x1429495ba: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t822;

    // 0x1429495c2: and edx, ebx
    *(bytes<0>*)<sym> = t823;

    // 0x1429495c4: or edx, ecx
    *(bytes<0>*)<sym> = t824;

    // 0x1429495c6: add edx, r8d
    *(bytes<0>*)<sym> = t825;

    // 0x1429495c9: add r13d, edi
    *(bytes<0>*)<sym> = t818;

    // 0x1429495cf: sub r13d, edx
    *(bytes<0>*)<sym> = t826;

    // 0x142949617: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t827;
    *(uint8_t*)0x7fff001fee46 = t828;
    *(uint8_t*)0x7fff001fee45 = t829;
    *(uint8_t*)0x7fff001fee44 = t830;
    *(uint8_t*)0x7fff001fee43 = t831;
    *(uint8_t*)0x7fff001fee42 = t832;
    *(uint8_t*)0x7fff001fee41 = t833;
    *(uint64_t*)0x7fff001fee40 = v12828;

    // 0x14294961b: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t834;
    *(uint8_t*)0x7fff001fee4e = t835;
    *(uint8_t*)0x7fff001fee4d = t836;
    *(uint8_t*)0x7fff001fee4c = t837;
    *(uint8_t*)0x7fff001fee4b = t838;
    *(uint8_t*)0x7fff001fee4a = t839;
    *(uint8_t*)0x7fff001fee49 = t840;
    *(uint64_t*)0x7fff001fee48 = v11932;

    // 0x142949624: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t841;
    *(uint8_t*)0x7fff001fee76 = t842;
    *(uint8_t*)0x7fff001fee75 = t843;
    *(uint8_t*)0x7fff001fee74 = t844;
    *(uint8_t*)0x7fff001fee73 = t845;
    *(uint8_t*)0x7fff001fee72 = t846;
    *(uint8_t*)0x7fff001fee71 = t847;
    *(uint64_t*)0x7fff001fee70 = v12852;

    // 0x142949629: mov qword ptr [r12 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t848;
    *(uint8_t*)0x7fff001fee96 = t849;
    *(uint8_t*)0x7fff001fee95 = t850;
    *(uint8_t*)0x7fff001fee94 = t851;
    *(uint8_t*)0x7fff001fee93 = t852;
    *(uint8_t*)0x7fff001fee92 = t853;
    *(uint8_t*)0x7fff001fee91 = t854;
    *(uint64_t*)0x7fff001fee90 = v12293;

    // 0x142949632: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v12876;

    // 0x142949686: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t855;
    *(uint8_t*)0x7fff001fef2e = t856;
    *(uint8_t*)0x7fff001fef2d = t857;
    *(uint8_t*)0x7fff001fef2c = t858;
    *(uint8_t*)0x7fff001fef2b = t859;
    *(uint8_t*)0x7fff001fef2a = t860;
    *(uint8_t*)0x7fff001fef29 = t861;
    *(uint64_t*)0x7fff001fef28 = v12997;

    // 0x1429496b1: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t862;
    *(uint8_t*)0x7fff001fef46 = t863;
    *(uint8_t*)0x7fff001fef45 = t864;
    *(uint8_t*)0x7fff001fef44 = t865;
    *(uint8_t*)0x7fff001fef43 = t866;
    *(uint8_t*)0x7fff001fef42 = t867;
    *(uint8_t*)0x7fff001fef41 = t868;
    *(uint64_t*)0x7fff001fef40 = v13032;

    // 0x1429496dc: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t869;
    *(uint8_t*)0x7fff001fef66 = t870;
    *(uint8_t*)0x7fff001fef65 = t871;
    *(uint8_t*)0x7fff001fef64 = t872;
    *(uint8_t*)0x7fff001fef63 = t873;
    *(uint8_t*)0x7fff001fef62 = t874;
    *(uint8_t*)0x7fff001fef61 = t875;
    *(uint64_t*)0x7fff001fef60 = v13063;

    // 0x1429496f8: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t876;
    *(uint8_t*)0x7fff001fef9e = t877;
    *(uint8_t*)0x7fff001fef9d = t878;
    *(uint8_t*)0x7fff001fef9c = t879;
    *(uint8_t*)0x7fff001fef9b = t880;
    *(uint8_t*)0x7fff001fef9a = t881;
    *(uint8_t*)0x7fff001fef99 = t882;
    *(uint64_t*)0x7fff001fef98 = v13094;

    // 0x142949723: mov eax, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t767;

    // 0x14294972c: movzx eax, al
    *(bytes<0>*)<sym> = t883;
    *(bytes<0>*)<sym> = t884;

    // 0x14294972f: mov ebx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t749;

    // 0x142949735: and ebx, eax
    *(bytes<0>*)<sym> = t885;

    // 0x14294979f: movzx ecx, cl
    *(bytes<0>*)<sym> = t886;
    *(bytes<0>*)<sym> = t887;

    // 0x1429497aa: or ecx, ebx
    *(bytes<0>*)<sym> = t888;

    // 0x1429497c2: mov qword ptr [r12 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = t889;
    *(uint8_t*)0x7fff001fefae = t890;
    *(uint8_t*)0x7fff001fefad = t891;
    *(uint8_t*)0x7fff001fefac = t892;
    *(uint8_t*)0x7fff001fefab = t893;
    *(uint8_t*)0x7fff001fefaa = t894;
    *(uint8_t*)0x7fff001fefa9 = t895;
    *(uint64_t*)0x7fff001fefa8 = v13357;

    // 0x1429497ca: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t896;
    *(uint8_t*)0x7fff001fefa6 = t897;
    *(uint8_t*)0x7fff001fefa5 = t898;
    *(uint8_t*)0x7fff001fefa4 = t899;
    *(uint8_t*)0x7fff001fefa3 = t900;
    *(uint8_t*)0x7fff001fefa2 = t901;
    *(uint8_t*)0x7fff001fefa1 = t902;
    *(uint64_t*)0x7fff001fefa0 = v13349;

    // 0x142949845: cmp rsi, rdx
    *(bytes<0>*)<sym> = v13491;

    // 0x142949850: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429498d1: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t903;
    *(uint8_t*)0x7fff001fefb6 = t904;
    *(uint8_t*)0x7fff001fefb5 = t905;
    *(uint8_t*)0x7fff001fefb4 = t906;
    *(uint8_t*)0x7fff001fefb3 = t907;
    *(uint8_t*)0x7fff001fefb2 = t908;
    *(uint8_t*)0x7fff001fefb1 = t909;
    *(uint64_t*)0x7fff001fefb0 = v13724;

    // 0x142949947: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t910;
    *(uint8_t*)0x7fff001fefde = t911;
    *(uint8_t*)0x7fff001fefdd = t912;
    *(uint8_t*)0x7fff001fefdc = t913;
    *(uint8_t*)0x7fff001fefdb = t914;
    *(uint8_t*)0x7fff001fefda = t915;
    *(uint8_t*)0x7fff001fefd9 = t916;
    *(uint64_t*)0x7fff001fefd8 = v13848;

    // 0x142949982: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t917;
    *(uint8_t*)0x7fff001fefe6 = t918;
    *(uint8_t*)0x7fff001fefe5 = t919;
    *(uint8_t*)0x7fff001fefe4 = t920;
    *(uint8_t*)0x7fff001fefe3 = t921;
    *(uint8_t*)0x7fff001fefe2 = t922;
    *(uint8_t*)0x7fff001fefe1 = t923;
    *(uint64_t*)0x7fff001fefe0 = v13901;

    // 0x14048b0f9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xb0;
    *(uint64_t*)0x7fff001fee38 = 0x14048b0fe;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t924;

    // 0x14048b106: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xb1;
    *(uint64_t*)0x7fff001feff8 = 0x14048b10a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t925;
    *(uint8_t*)0x7fff001feff6 = t926;
    *(uint8_t*)0x7fff001feff5 = t927;
    *(uint8_t*)0x7fff001feff4 = t928;
    *(uint8_t*)0x7fff001feff3 = t929;
    *(uint8_t*)0x7fff001feff2 = t930;
    *(uint8_t*)0x7fff001feff1 = t931;
    *(uint64_t*)0x7fff001feff0 = v14138;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t932;
    *(uint8_t*)0x7fff001fefee = t933;
    *(uint8_t*)0x7fff001fefed = t934;
    *(uint8_t*)0x7fff001fefec = t935;
    *(uint8_t*)0x7fff001fefeb = t936;
    *(uint8_t*)0x7fff001fefea = t937;
    *(uint8_t*)0x7fff001fefe9 = t938;
    *(uint64_t*)0x7fff001fefe8 = v14146;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t939;
    *(uint8_t*)0x7fff001fefe6 = t940;
    *(uint8_t*)0x7fff001fefe5 = t941;
    *(uint8_t*)0x7fff001fefe4 = t942;
    *(uint8_t*)0x7fff001fefe3 = t943;
    *(uint8_t*)0x7fff001fefe2 = t944;
    *(uint8_t*)0x7fff001fefe1 = t945;
    *(uint64_t*)0x7fff001fefe0 = v14178;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t946;
    *(uint8_t*)0x7fff001fefde = t947;
    *(uint8_t*)0x7fff001fefdd = t948;
    *(uint8_t*)0x7fff001fefdc = t949;
    *(uint8_t*)0x7fff001fefdb = t950;
    *(uint8_t*)0x7fff001fefda = t951;
    *(uint8_t*)0x7fff001fefd9 = t952;
    *(uint64_t*)0x7fff001fefd8 = v14176;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;
```
