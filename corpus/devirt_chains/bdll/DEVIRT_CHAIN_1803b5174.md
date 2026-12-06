# Devirtualized pseudocode — chain bdll_1803b5174

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b5174` |
| seed | `0x84443a31e38054aa` |
| insns_emulated | `941` |
| expected_insns | `847` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 826 |
| raw mem_writes | 1204 |
| stmts after lifting | 2030 |
| constant-only writes before fold | 992 |
| constant-only writes after fold  | 992 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 474 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xae78141559f50bec
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2805 - v2839)
    t2 = (v2994 + v2987)
    t3 = (v3010 + v3002)
    t4 = (v3138 ^ v3136)
    t5 = (v3140 * v3136)
    t6 = (v3151 >> 0x3c)
    t7 = (v3160 >> 0x20)
    t8 = (v3162 >> (zext<64>(extract<7:0>(v3153)) & 0x3f))
    t9 = (v3169 ^ v3147)
   t10 = (v3186 * v3136)
   t11 = (v3199 ^ v3197)
   t12 = (v3201 * v3197)
   t13 = (v3212 >> 0x3c)
   t14 = (v3221 >> 0x20)
   t15 = (v3223 >> (zext<64>(extract<7:0>(v3214)) & 0x3f))
   t16 = (v3230 ^ v3208)
   t17 = (v3237 * v3197)
   t18 = (v3193 ^ v3244)
   t19 = (v3255 + v3248)
   t20 = (v3278 ^ v3276)
   t21 = (v3280 * v3276)
   t22 = (v3291 >> 0x3c)
   t23 = (v3300 >> 0x20)
   t24 = (v3302 >> (zext<64>(extract<7:0>(v3293)) & 0x3f))
   t25 = (v3309 ^ v3287)
   t26 = (v3316 * v3276)
   t27 = (v3323 ^ v3244)
   t28 = (v3336 ^ v3334)
   t29 = (v3338 * v3334)
   t30 = (v3349 >> 0x3c)
   t31 = (v3358 >> 0x20)
   t32 = (v3360 >> (zext<64>(extract<7:0>(v3351)) & 0x3f))
   t33 = (v3374 ^ v3327)
   t34 = (v3367 ^ v3345)
   t35 = (v3383 * v3334)
   t36 = (v3390 ^ v3244)
   t37 = (v3401 ^ v3394)
   t38 = (v3403 | v3376)
   t39 = concat(0x0, ((v3523 == 1) ? 0x1 : 0x0))
   t40 = (v3134 ^ v3527)
   t41 = (v3529 * v3527)
   t42 = (v3540 >> 0x3c)
   t43 = (v3549 >> 0x20)
   t44 = (v3551 >> (zext<64>(extract<7:0>(v3542)) & 0x3f))
   t45 = (v3558 ^ v3536)
   t46 = (v3565 * v3527)
   t47 = (v3572 ^ v3244)
   t48 = concat(0x0, ((v3611 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3773)
   t50 = (v3774 * v3257)
   t51 = (v3820 ^ v3818)
   t52 = (v3822 * v3818)
   t53 = (v3833 >> 0x3c)
   t54 = (v3842 >> 0x20)
   t55 = (v3844 >> (zext<64>(extract<7:0>(v3835)) & 0x3f))
   t56 = (v3851 ^ v3829)
   t57 = (v3871 * v3818)
   t58 = (v3884 ^ v3882)
   t59 = (v3886 * v3882)
   t60 = (v3897 >> 0x3c)
   t61 = (v3906 >> 0x20)
   t62 = (v3908 >> (zext<64>(extract<7:0>(v3899)) & 0x3f))
   t63 = (v3915 ^ v3893)
   t64 = (v3922 * v3882)
   t65 = (v3929 ^ v3878)
   t66 = (v3940 ^ v3933)
   t67 = (v3951 ^ v3949)
   t68 = (v3953 * v3949)
   t69 = (v3964 >> 0x3c)
   t70 = (v3973 >> 0x20)
   t71 = (v3975 >> (zext<64>(extract<7:0>(v3966)) & 0x3f))
   t72 = (v3982 ^ v3960)
   t73 = (v3989 * v3949)
   t74 = (v3996 ^ v3878)
   t75 = (v4007 ^ v4000)
   t76 = (v4056 - v3781)
   t77 = (v4058 + 0x56f38)
   t78 = (v4009 | v3942)
   t79 = concat(0x0, ((v4083 == 1) ? 0x1 : 0x0))
   t80 = (v4089 ^ v4087)
   t81 = (v4104 * v4087)
   t82 = (v4115 >> 0x3c)
   t83 = (v4124 >> 0x20)
   t84 = (v4126 >> (zext<64>(extract<7:0>(v4117)) & 0x3f))
   t85 = (v4133 ^ v4111)
   t86 = (v4140 * v4087)
   t87 = concat(0x0, (0x1 & ((v4083 == 1) ? 0x1 : 0x0)))
   t88 = (v4147 ^ v3878)
   t89 = concat(0x0, ((v4180 == 1) ? 0x1 : 0x0))
   t90 = (v4091 ^ v4186)
   t91 = (v4188 * v4186)
   t92 = (v4199 >> 0x3c)
   t93 = (v4208 >> 0x20)
   t94 = (v4210 >> (zext<64>(extract<7:0>(v4201)) & 0x3f))
   t95 = zext<?>(v4225)
   t96 = zext<?>(v4228)
   t97 = (v4217 ^ v4195)
   t98 = (v4247 * v4186)
   t99 = (v4254 ^ v3878)
  t100 = (v3781 + v3613)
  t101 = (v3781 + v4074)
  t102 = (v4297 - v4289)
  t103 = (v4307 + v4299)
  t104 = (v4309 * v4229)
  t105 = (v4289 + v4317)
  t106 = (v4619 - v4611)
  t107 = (v4823 - v4611)
  t108 = (v4830 - v4633)
  t109 = (v4859 + v4851)
  t110 = (v4886 - v4611)
  t111 = (v4888 - v4873)
  t112 = (v5336 - v4611)
  t113 = (v5338 - v4633)
  t114 = (v5354 - v5136)
  t115 = (v5370 + v5362)
  t116 = (v4074 + v4276)
  t117 = (v5380 + v4317)
  t118 = (v5388 + v4873)
  t119 = (v5396 + v5136)
  t120 = (v5412 + v5404)
  t121 = (v5456 ^ v3717)
  t122 = (v5471 - v5473)
  t123 = (v5507 + v5473)
  t124 = (v5464 - v5530)
  t125 = (v5540 + v5530)
  t126 = (v5554 - v5552)
  t127 = concat(extract<63:8>(v5530), 0x0)
  t128 = concat(extract<63:8>(v5530), 0x28)
  t129 = (v5556 * v5582)
  t130 = (v5589 + v5552)
  t131 = (v5610 - v5593)
  t132 = -(v5593)
  t133 = (v5593 + v5620)
  t134 = (v5626 - v5620)
  t135 = (v5650 + v5634)
  t136 = (v5675 - v5673)
  t137 = (v5685 * v5677)
  t138 = (v5673 + v5687)
  t139 = (v5699 - v5691)
  t140 = -(v5691)
  t141 = (v5691 + v5709)
  t142 = (v5713 - v5709)
  t143 = (v5709 + v5687)
  t144 = (v5745 - v5737)
  t145 = (v5721 + v5755)
  t146 = (v5747 - v5755)
  t147 = (v5603 | v5582)
  t148 = (v5798 * v5809)
  t149 = (v5831 - v5817)
  t150 = (v5855 + v5839)
  t151 = zext<?>(v5880)
  t152 = (v5900 & v5910)
  t153 = (v5930 & v5910)
  t154 = (v5939 & v5910)
  t155 = (v5902 + v5928)
  t156 = (v5948 & v5910)
  t157 = (v5878 >> 0x20)
  t158 = (v5974 >> 0x21)
  t159 = (v5956 >> 0x21)
  t160 = concat(0x0, (((~(v6020) & ~(v6024)) == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v6028)
  t162 = zext<?>(v6053)
  t163 = zext<?>(v6070)
  t164 = (v6071 << 0x21)
  t165 = (v5958 - v6086)
  t166 = (v6088 + v6079)
  t167 = (v6104 + v6086)
  t168 = (v6219 & v6217)
  t169 = (v6207 & v6217)
  t170 = (v6196 >> 0x29)
  t171 = zext<?>(v6266)
  t172 = (v6209 & v6217)
  t173 = (v6290 << 0x29)
  t174 = (v6298 | v6275)
  t175 = (v6312 & v6305)
  t176 = (v6305 >> 0x28)
  t177 = zext<?>(v6328)
  t178 = (v6321 * v6333)
  t179 = extract<127:64>((zext<?>(v6321) * 0x4bcdd70000000000))
  t180 = zext<?>(v6344)
  t181 = (v6355 * v6353)
  t182 = extract<127:64>((zext<?>(v6355) * 0x16ece65ab34bcdd7))
  t183 = (v6357 + v6340)
  t184 = zext<?>(v6370)
  t185 = (v6381 & v6379)
  t186 = (v6383 + v6383)
  t187 = (v6362 + v6379)
  t188 = (v6398 - v6390)
  t189 = zext<?>(v6410)
  t190 = (v6418 >> 0x29)
  t191 = zext<?>(v6427)
  t192 = (v6400 & v6217)
  t193 = (v6402 & v6217)
  t194 = (v6362 >> 0x28)
  t195 = zext<?>(v6456)
  t196 = concat(0x0, (((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v6481)
  t198 = zext<?>(v6497)
  t199 = zext<?>(v6506)
  t200 = zext<?>(v6515)
  t201 = (v6516 << 0x29)
  t202 = (v6524 | v6442)
  t203 = concat(extract<63:8>(v6482), 0x0)
  t204 = concat(extract<63:8>(v6442), 0x28)
  t205 = concat(extract<63:8>(v6630), 0x1)
  t206 = concat(extract<63:8>(v6630), 0x0)
  t207 = -(v6531)
  t208 = (v6689 + v6531)
  t209 = -(v6712)
  t210 = (v6724 + v6712)
  t211 = (v6768 + v4258)
  t212 = (v6776 * v6784)
  t213 = (v6758 - v6786)
  t214 = (v6800 + v6798)
  t215 = (v6802 + v5329)
  t216 = (v6786 + v6749)
  t217 = (v6826 + v6818)
  t218 = (v6865 + v4276)
  t219 = (v6908 * v6784)
  t220 = (v6902 - v6916)
  t221 = (v6928 + v6920)
  t222 = (v6920 - v6938)
  t223 = (v6950 + v6942)
  t224 = (v6972 + v6964)
  t225 = (v6964 - v6982)
  t226 = (v6996 + v6994)
  t227 = (v7010 + v6916)
  t228 = (v7018 + v6938)
  t229 = (v7034 + v6982)
  t230 = (v7058 + v7050)
  t231 = (v7060 + v6567)
  t232 = (v7224 * v7222)
  t233 = (v7230 >> 0x20)
  t234 = (v7239 >> 0x3c)
  t235 = (v7232 >> (zext<64>(extract<7:0>(v7241)) & 0x3f))
  t236 = (v7248 ^ v7226)
  t237 = (v7255 * v7222)
  t238 = (v7262 ^ v7110)
  t239 = (v7273 * v7266)
  t240 = (v7279 ^ v7275)
  t241 = (v7288 * v7266)
  t242 = (v7294 ^ v7290)
  t243 = (v7303 * v7266)
  t244 = (v7309 ^ v7305)
  t245 = (v7328 * v7220)
  t246 = extract<127:64>((zext<?>(v7328) * zext<?>(v7220)))
  t247 = extract<63:0>(bvudiv(concat(v7331, v7330), zext<?>(v7218)))
  t248 = extract<63:0>(bvurem(concat(v7331, v7330), zext<?>(v7218)))
  t249 = extract<63:56>(v2059)
  t250 = extract<55:48>(v2059)
  t251 = extract<47:40>(v2059)
  t252 = extract<39:32>(v2059)
  t253 = extract<31:24>(v2059)
  t254 = extract<23:16>(v2059)
  t255 = extract<15:8>(v2059)
  t256 = extract<63:56>(v2050)
  t257 = extract<55:48>(v2050)
  t258 = extract<47:40>(v2050)
  t259 = extract<39:32>(v2050)
  t260 = extract<31:24>(v2050)
  t261 = extract<23:16>(v2050)
  t262 = extract<15:8>(v2050)
  t263 = extract<63:56>(v2056)
  t264 = extract<55:48>(v2056)
  t265 = extract<47:40>(v2056)
  t266 = extract<39:32>(v2056)
  t267 = extract<31:24>(v2056)
  t268 = extract<23:16>(v2056)
  t269 = extract<15:8>(v2056)
  t270 = extract<63:56>(v2048)
  t271 = extract<55:48>(v2048)
  t272 = extract<47:40>(v2048)
  t273 = extract<39:32>(v2048)
  t274 = extract<31:24>(v2048)
  t275 = extract<23:16>(v2048)
  t276 = extract<15:8>(v2048)
  t277 = extract<63:56>(v2049)
  t278 = extract<55:48>(v2049)
  t279 = extract<47:40>(v2049)
  t280 = extract<39:32>(v2049)
  t281 = extract<31:24>(v2049)
  t282 = extract<23:16>(v2049)
  t283 = extract<15:8>(v2049)
  t284 = extract<63:56>(v2055)
  t285 = extract<55:48>(v2055)
  t286 = extract<47:40>(v2055)
  t287 = extract<39:32>(v2055)
  t288 = extract<31:24>(v2055)
  t289 = extract<23:16>(v2055)
  t290 = extract<15:8>(v2055)
  t291 = extract<63:56>(v2054)
  t292 = extract<55:48>(v2054)
  t293 = extract<47:40>(v2054)
  t294 = extract<39:32>(v2054)
  t295 = extract<31:24>(v2054)
  t296 = extract<23:16>(v2054)
  t297 = extract<15:8>(v2054)
  t298 = extract<63:56>(v2051)
  t299 = extract<55:48>(v2051)
  t300 = extract<47:40>(v2051)
  t301 = extract<39:32>(v2051)
  t302 = extract<31:24>(v2051)
  t303 = extract<23:16>(v2051)
  t304 = extract<15:8>(v2051)
  t305 = extract<63:56>(v2247)
  t306 = extract<55:48>(v2247)
  t307 = extract<47:40>(v2247)
  t308 = extract<39:32>(v2247)
  t309 = extract<31:24>(v2247)
  t310 = extract<23:16>(v2247)
  t311 = extract<15:8>(v2247)
  t312 = extract<63:56>(v2058)
  t313 = extract<55:48>(v2058)
  t314 = extract<47:40>(v2058)
  t315 = extract<39:32>(v2058)
  t316 = extract<31:24>(v2058)
  t317 = extract<23:16>(v2058)
  t318 = extract<15:8>(v2058)
  t319 = extract<63:56>(v2053)
  t320 = extract<55:48>(v2053)
  t321 = extract<47:40>(v2053)
  t322 = extract<39:32>(v2053)
  t323 = extract<31:24>(v2053)
  t324 = extract<23:16>(v2053)
  t325 = extract<15:8>(v2053)
  t326 = extract<63:56>(v2057)
  t327 = extract<55:48>(v2057)
  t328 = extract<47:40>(v2057)
  t329 = extract<39:32>(v2057)
  t330 = extract<31:24>(v2057)
  t331 = extract<23:16>(v2057)
  t332 = extract<15:8>(v2057)
  t333 = extract<63:56>(v2805)
  t334 = extract<55:48>(v2805)
  t335 = extract<47:40>(v2805)
  t336 = extract<39:32>(v2805)
  t337 = extract<31:24>(v2805)
  t338 = extract<23:16>(v2805)
  t339 = extract<15:8>(v2805)
  t340 = extract<63:56>(v3012)
  t341 = extract<55:48>(v3012)
  t342 = extract<47:40>(v3012)
  t343 = extract<39:32>(v3012)
  t344 = extract<31:24>(v3012)
  t345 = extract<23:16>(v3012)
  t346 = extract<15:8>(v3012)
  t347 = extract<63:56>(v3257)
  t348 = extract<55:48>(v3257)
  t349 = extract<47:40>(v3257)
  t350 = extract<39:32>(v3257)
  t351 = extract<31:24>(v3257)
  t352 = extract<23:16>(v3257)
  t353 = extract<15:8>(v3257)
  t354 = extract<63:56>(v3449)
  t355 = extract<55:48>(v3449)
  t356 = extract<47:40>(v3449)
  t357 = extract<39:32>(v3449)
  t358 = extract<31:24>(v3449)
  t359 = extract<23:16>(v3449)
  t360 = extract<15:8>(v3449)
  t361 = (v3576 - v3583)
  t362 = extract<63:56>(v3626)
  t363 = extract<55:48>(v3626)
  t364 = extract<47:40>(v3626)
  t365 = extract<39:32>(v3626)
  t366 = extract<31:24>(v3626)
  t367 = extract<23:16>(v3626)
  t368 = extract<15:8>(v3626)
  t369 = extract<63:56>(v3639)
  t370 = extract<55:48>(v3639)
  t371 = extract<47:40>(v3639)
  t372 = extract<39:32>(v3639)
  t373 = extract<31:24>(v3639)
  t374 = extract<23:16>(v3639)
  t375 = extract<15:8>(v3639)
  t376 = extract<63:56>(v3652)
  t377 = extract<55:48>(v3652)
  t378 = extract<47:40>(v3652)
  t379 = extract<39:32>(v3652)
  t380 = extract<31:24>(v3652)
  t381 = extract<23:16>(v3652)
  t382 = extract<15:8>(v3652)
  t383 = extract<63:56>(v3665)
  t384 = extract<55:48>(v3665)
  t385 = extract<47:40>(v3665)
  t386 = extract<39:32>(v3665)
  t387 = extract<31:24>(v3665)
  t388 = extract<23:16>(v3665)
  t389 = extract<15:8>(v3665)
  t390 = extract<63:56>(v3678)
  t391 = extract<55:48>(v3678)
  t392 = extract<47:40>(v3678)
  t393 = extract<39:32>(v3678)
  t394 = extract<31:24>(v3678)
  t395 = extract<23:16>(v3678)
  t396 = extract<15:8>(v3678)
  t397 = extract<63:56>(v3691)
  t398 = extract<55:48>(v3691)
  t399 = extract<47:40>(v3691)
  t400 = extract<39:32>(v3691)
  t401 = extract<31:24>(v3691)
  t402 = extract<23:16>(v3691)
  t403 = extract<15:8>(v3691)
  t404 = extract<63:56>(v3719)
  t405 = extract<55:48>(v3719)
  t406 = extract<47:40>(v3719)
  t407 = extract<39:32>(v3719)
  t408 = extract<31:24>(v3719)
  t409 = extract<23:16>(v3719)
  t410 = extract<15:8>(v3719)
  t411 = extract<63:56>(v3745)
  t412 = extract<55:48>(v3745)
  t413 = extract<47:40>(v3745)
  t414 = extract<39:32>(v3745)
  t415 = extract<31:24>(v3745)
  t416 = extract<23:16>(v3745)
  t417 = extract<15:8>(v3745)
  t418 = (extract<31:0>(v3771) & extract<31:0>(v3525))
  t419 = extract<63:56>(v3717)
  t420 = extract<55:48>(v3717)
  t421 = extract<47:40>(v3717)
  t422 = extract<39:32>(v3717)
  t423 = extract<31:24>(v3717)
  t424 = extract<23:16>(v3717)
  t425 = extract<15:8>(v3717)
  t426 = (v4158 - v4165)
  t427 = (0x1 & ((v4083 == 1) ? 0x1 : 0x0))
  t428 = zext<?>(v4224)
  t429 = (extract<31:0>(v4184) & v4225)
  t430 = extract<63:56>(v4229)
  t431 = extract<55:48>(v4229)
  t432 = extract<47:40>(v4229)
  t433 = extract<39:32>(v4229)
  t434 = extract<31:24>(v4228)
  t435 = extract<23:16>(v4228)
  t436 = extract<15:8>(v4228)
  t437 = extract<63:56>(v4258)
  t438 = extract<55:48>(v4258)
  t439 = extract<47:40>(v4258)
  t440 = extract<39:32>(v4258)
  t441 = extract<31:24>(v4258)
  t442 = extract<23:16>(v4258)
  t443 = extract<15:8>(v4258)
  t444 = extract<63:56>(v4276)
  t445 = extract<55:48>(v4276)
  t446 = extract<47:40>(v4276)
  t447 = extract<39:32>(v4276)
  t448 = extract<31:24>(v4276)
  t449 = extract<23:16>(v4276)
  t450 = extract<15:8>(v4276)
  t451 = extract<63:56>(v4317)
  t452 = extract<55:48>(v4317)
  t453 = extract<47:40>(v4317)
  t454 = extract<39:32>(v4317)
  t455 = extract<31:24>(v4317)
  t456 = extract<23:16>(v4317)
  t457 = extract<15:8>(v4317)
  t458 = extract<63:56>(v4686)
  t459 = extract<55:48>(v4686)
  t460 = extract<47:40>(v4686)
  t461 = extract<39:32>(v4686)
  t462 = extract<31:24>(v4686)
  t463 = extract<23:16>(v4686)
  t464 = extract<15:8>(v4686)
  t465 = extract<63:56>(v4633)
  t466 = extract<55:48>(v4633)
  t467 = extract<47:40>(v4633)
  t468 = extract<39:32>(v4633)
  t469 = extract<31:24>(v4633)
  t470 = extract<23:16>(v4633)
  t471 = extract<15:8>(v4633)
  t472 = extract<63:56>(v4873)
  t473 = extract<55:48>(v4873)
  t474 = extract<47:40>(v4873)
  t475 = extract<39:32>(v4873)
  t476 = extract<31:24>(v4873)
  t477 = extract<23:16>(v4873)
  t478 = extract<15:8>(v4873)
  t479 = extract<63:56>(v5426)
  t480 = extract<55:48>(v5426)
  t481 = extract<47:40>(v5426)
  t482 = extract<39:32>(v5426)
  t483 = extract<31:24>(v5426)
  t484 = extract<23:16>(v5426)
  t485 = extract<15:8>(v5426)
  t486 = extract<63:56>(v5511)
  t487 = extract<55:48>(v5511)
  t488 = extract<47:40>(v5511)
  t489 = extract<39:32>(v5511)
  t490 = extract<31:24>(v5511)
  t491 = extract<23:16>(v5511)
  t492 = extract<15:8>(v5511)
  t493 = extract<63:56>(v5654)
  t494 = extract<55:48>(v5654)
  t495 = extract<47:40>(v5654)
  t496 = extract<39:32>(v5654)
  t497 = extract<31:24>(v5654)
  t498 = extract<23:16>(v5654)
  t499 = extract<15:8>(v5654)
  t500 = extract<63:56>(v5779)
  t501 = extract<55:48>(v5779)
  t502 = extract<47:40>(v5779)
  t503 = extract<39:32>(v5779)
  t504 = extract<31:24>(v5779)
  t505 = extract<23:16>(v5779)
  t506 = extract<15:8>(v5779)
  t507 = extract<63:56>(v5859)
  t508 = extract<55:48>(v5859)
  t509 = extract<47:40>(v5859)
  t510 = extract<39:32>(v5859)
  t511 = extract<31:24>(v5859)
  t512 = extract<23:16>(v5859)
  t513 = extract<15:8>(v5859)
  t514 = extract<31:0>(v5878)
  t515 = -(v5921)
  t516 = (extract<31:0>(v5997) + extract<31:0>(v5990))
  t517 = (v5958 - v5932)
  t518 = ((v6028 + extract<31:0>(v6026)) + zext<?>(v6047))
  t519 = (v5921 - v5941)
  t520 = (v6053 - zext<?>(v6064))
  t521 = (v6228 - v6221)
  t522 = (extract<31:0>(v6235) + zext<?>(v6260))
  t523 = (extract<31:0>(v6321) * 0x5ab3)
  t524 = (extract<95:64>((zext<?>(v6321) * 0x4bcdd70000000000)) + v6328)
  t525 = ((extract<95:64>((zext<?>(v6355) * 0x16ece65ab34bcdd7)) + v6344) + zext<?>(v6364))
  t526 = (v6370 << 0x17)
  t527 = (extract<31:0>(v6420) | v6410)
  t528 = (extract<31:0>(v6449) & 0x8d09a)
  t529 = (v6442 - v6435)
  t530 = (extract<31:0>(v6479) | v6456)
  t531 = (v6435 - v6379)
  t532 = (v6427 + zext<?>(v6491))
  t533 = (v6497 - v6481)
  t534 = (v6506 + 0x44684d)
  t535 = extract<63:56>(v6567)
  t536 = extract<55:48>(v6567)
  t537 = extract<47:40>(v6567)
  t538 = extract<39:32>(v6567)
  t539 = extract<31:24>(v6567)
  t540 = extract<23:16>(v6567)
  t541 = extract<15:8>(v6567)
  t542 = extract<63:56>(v6580)
  t543 = extract<55:48>(v6580)
  t544 = extract<47:40>(v6580)
  t545 = extract<39:32>(v6580)
  t546 = extract<31:24>(v6580)
  t547 = extract<23:16>(v6580)
  t548 = extract<15:8>(v6580)
  t549 = extract<63:56>(v5544)
  t550 = extract<55:48>(v5544)
  t551 = extract<47:40>(v5544)
  t552 = extract<39:32>(v5544)
  t553 = extract<31:24>(v5544)
  t554 = extract<23:16>(v5544)
  t555 = extract<15:8>(v5544)
  t556 = extract<63:56>(v6604)
  t557 = extract<55:48>(v6604)
  t558 = extract<47:40>(v6604)
  t559 = extract<39:32>(v6604)
  t560 = extract<31:24>(v6604)
  t561 = extract<23:16>(v6604)
  t562 = extract<15:8>(v6604)
  t563 = extract<63:56>(v6617)
  t564 = extract<55:48>(v6617)
  t565 = extract<47:40>(v6617)
  t566 = extract<39:32>(v6617)
  t567 = extract<31:24>(v6617)
  t568 = extract<23:16>(v6617)
  t569 = extract<15:8>(v6617)
  t570 = extract<63:56>(v6630)
  t571 = extract<55:48>(v6630)
  t572 = extract<47:40>(v6630)
  t573 = extract<39:32>(v6630)
  t574 = extract<31:24>(v6630)
  t575 = extract<23:16>(v6630)
  t576 = extract<15:8>(v6630)
  t577 = extract<63:56>(v6108)
  t578 = extract<55:48>(v6108)
  t579 = extract<47:40>(v6108)
  t580 = extract<39:32>(v6108)
  t581 = extract<31:24>(v6108)
  t582 = extract<23:16>(v6108)
  t583 = extract<15:8>(v6108)
  t584 = extract<63:56>(v6693)
  t585 = extract<55:48>(v6693)
  t586 = extract<47:40>(v6693)
  t587 = extract<39:32>(v6693)
  t588 = extract<31:24>(v6693)
  t589 = extract<23:16>(v6693)
  t590 = extract<15:8>(v6693)
  t591 = extract<63:56>(v6728)
  t592 = extract<55:48>(v6728)
  t593 = extract<47:40>(v6728)
  t594 = extract<39:32>(v6728)
  t595 = extract<31:24>(v6728)
  t596 = extract<23:16>(v6728)
  t597 = extract<15:8>(v6728)
  t598 = extract<63:56>(v6842)
  t599 = extract<55:48>(v6842)
  t600 = extract<47:40>(v6842)
  t601 = extract<39:32>(v6842)
  t602 = extract<31:24>(v6842)
  t603 = extract<23:16>(v6842)
  t604 = extract<15:8>(v6842)
  t605 = extract<63:56>(v6873)
  t606 = extract<55:48>(v6873)
  t607 = extract<47:40>(v6873)
  t608 = extract<39:32>(v6873)
  t609 = extract<31:24>(v6873)
  t610 = extract<23:16>(v6873)
  t611 = extract<15:8>(v6873)
  t612 = extract<63:56>(v7146)
  t613 = extract<55:48>(v7146)
  t614 = extract<47:40>(v7146)
  t615 = extract<39:32>(v7146)
  t616 = extract<31:24>(v7146)
  t617 = extract<23:16>(v7146)
  t618 = extract<15:8>(v7146)
  t619 = extract<63:56>(v7104)
  t620 = extract<55:48>(v7104)
  t621 = extract<47:40>(v7104)
  t622 = extract<39:32>(v7104)
  t623 = extract<31:24>(v7104)
  t624 = extract<23:16>(v7104)
  t625 = extract<15:8>(v7104)
  t626 = extract<63:56>(v7138)
  t627 = extract<55:48>(v7138)
  t628 = extract<47:40>(v7138)
  t629 = extract<39:32>(v7138)
  t630 = extract<31:24>(v7138)
  t631 = extract<23:16>(v7138)
  t632 = extract<15:8>(v7138)
  t633 = (v7296 & v7281)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180baa48d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a5ca16: mov rbp, rsp
    rbp = v2770;

    // 0x180a5ca20: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180a5ca2f: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x180a5ca3e: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180a5caef: sub rdi, r8
    rdi = t1;

    // 0x180a5caf2: add rdi, rcx
    rdi = t2;

    // 0x180a5caff: add rax, rdi
    rax = t3;

    // 0x180a5cb06: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180a5cb63: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x180a5cb75: mov r14, rdi
    r14 = v3134;

    // 0x180a5cb78: xor r14, r10
    r14 = t4;

    // 0x180a5cb7b: imul r14, r10
    r14 = t5;

    // 0x180a5cb7f: mov rcx, r14
    rcx = v3147;

    // 0x180a5cb82: shr rcx, 0x3c
    rcx = t6;

    // 0x180a5cb86: mov rbx, r14
    rbx = v3147;

    // 0x180a5cb89: shr rbx, 0x20
    rbx = t7;

    // 0x180a5cb8d: shr rbx, cl
    rbx = t8;

    // 0x180a5cb9d: xor rbx, r14
    rbx = t9;

    // 0x180a5cba0: imul rbx, r10
    rbx = t10;

    // 0x180a5cbae: mov r14, rdi
    r14 = v3134;

    // 0x180a5cbb1: xor r14, r8
    r14 = t11;

    // 0x180a5cbb4: imul r14, r8
    r14 = t12;

    // 0x180a5cbb8: mov rcx, r14
    rcx = v3208;

    // 0x180a5cbbb: shr rcx, 0x3c
    rcx = t13;

    // 0x180a5cbbf: mov r10, r14
    r10 = v3208;

    // 0x180a5cbc2: shr r10, 0x20
    r10 = t14;

    // 0x180a5cbc6: shr r10, cl
    r10 = t15;

    // 0x180a5cbc9: xor r10, r14
    r10 = t16;

    // 0x180a5cbcc: imul r10, r8
    r10 = t17;

    // 0x180a5cbd0: xor rbx, r10
    rbx = t18;

    // 0x180a5cbdd: add rcx, rbx
    rcx = t19;

    // 0x180a5cbee: mov r15, rdi
    r15 = v3134;

    // 0x180a5cbf1: xor r15, r14
    r15 = t20;

    // 0x180a5cbf4: imul r15, r14
    r15 = t21;

    // 0x180a5cbf8: mov rcx, r15
    rcx = v3287;

    // 0x180a5cbfb: shr rcx, 0x3c
    rcx = t22;

    // 0x180a5cbff: mov rbx, r15
    rbx = v3287;

    // 0x180a5cc02: shr rbx, 0x20
    rbx = t23;

    // 0x180a5cc06: shr rbx, cl
    rbx = t24;

    // 0x180a5cc09: xor rbx, r15
    rbx = t25;

    // 0x180a5cc0c: imul rbx, r14
    rbx = t26;

    // 0x180a5cc10: xor rbx, r10
    rbx = t27;

    // 0x180a5cc1d: mov r15, rdi
    r15 = v3134;

    // 0x180a5cc20: xor r15, r14
    r15 = t28;

    // 0x180a5cc23: imul r15, r14
    r15 = t29;

    // 0x180a5cc27: mov rcx, r15
    rcx = v3345;

    // 0x180a5cc2a: shr rcx, 0x3c
    rcx = t30;

    // 0x180a5cc2e: mov r13, r15
    r13 = v3345;

    // 0x180a5cc31: shr r13, 0x20
    r13 = t31;

    // 0x180a5cc35: shr r13, cl
    r13 = t32;

    // 0x180a5cc42: xor rcx, rbx
    rcx = t33;

    // 0x180a5cc45: xor r13, r15
    r13 = t34;

    // 0x180a5cc48: imul r13, r14
    r13 = t35;

    // 0x180a5cc4c: xor r13, r10
    r13 = t36;

    // 0x180a5cc59: xor r14, r13
    r14 = t37;

    // 0x180a5cc63: mov r8, qword ptr [rbp - 0x28]
    r8 = v2868;

    // 0x180a5cc67: imul r8, r9
    r8 = v3421;

    // 0x180a5cc6b: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2898;

    // 0x180a5cc72: imul rbx, r9
    rbx = v3429;

    // 0x180a5cc76: mov r13, qword ptr [rbp - 0x20]
    r13 = v2966;

    // 0x180a5cc7a: imul r13, r9
    r13 = v3441;

    // 0x180a5cc7e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3012;

    // 0x180a5cc82: imul rsi, r9
    rsi = v3447;

    // 0x180a5cc8a: imul rax, r9
    rax = v3071;

    // 0x180a5cc92: mov rax, qword ptr [rbp - 0x30]
    rax = v3098;

    // 0x180a5cc96: imul rax, r9
    rax = v3479;

    // 0x180a5cc9e: imul rdx, r9
    rdx = v3178;

    // 0x180a5cca8: or r14, rcx
    r14 = t38;

    // 0x180a5ccab: sete sil
    rsi = t39;

    // 0x180a5ccb9: xor rdi, r14
    rdi = t40;

    // 0x180a5ccbc: imul rdi, r14
    rdi = t41;

    // 0x180a5ccc0: mov rcx, rdi
    rcx = v3536;

    // 0x180a5ccc3: shr rcx, 0x3c
    rcx = t42;

    // 0x180a5ccc7: mov r15, rdi
    r15 = v3536;

    // 0x180a5ccca: shr r15, 0x20
    r15 = t43;

    // 0x180a5ccce: shr r15, cl
    r15 = t44;

    // 0x180a5ccd1: xor r15, rdi
    r15 = t45;

    // 0x180a5ccd4: imul r15, r14
    r15 = t46;

    // 0x180a5ccd8: xor r15, r10
    r15 = t47;

    // 0x180a5cce5: mov rdi, r12
    rdi = v2673;

    // 0x180a5ccf5: mov r15, qword ptr [rdi]
    r15 = v2710;

    // 0x180a5ccff: mov rdx, qword ptr [rdi + 8]
    rdx = v2059;

    // 0x180a5cd07: mov rax, qword ptr [rdi + 0x38]
    rax = v2050;

    // 0x180a5cd12: mov rax, qword ptr [rdi + 0x78]
    rax = v2048;

    // 0x180a5cd1d: mov rax, qword ptr [rdi + 0x80]
    rax = v2049;

    // 0x180a5cd28: mov rcx, qword ptr [rdi + 0xa0]
    rcx = v2055;

    // 0x180a5cd36: mov rax, qword ptr [rdi + 0xb8]
    rax = v2054;

    // 0x180a5cd52: mov r9, qword ptr [rdi + 0x120]
    r9 = v2058;

    // 0x180a5cd59: mov rcx, qword ptr [rdi + 0x138]
    rcx = v2053;

    // 0x180a5cd67: mov rax, qword ptr [rdi + 0x170]
    rax = v2411;

    // 0x180a5cd72: mov rax, qword ptr [rdi + 0x178]
    rax = v2057;

    // 0x180a5cd88: sete r12b
    r12 = t48;

    // 0x180a5cd8c: and r12d, esi
    r12 = t49;

    // 0x180a5cd8f: imul r12, qword ptr [rbp - 0x38]
    r12 = t50;

    // 0x180a5cdc3: mov r8, r9
    r8 = v3717;

    // 0x180a5cdc6: xor r8, rdx
    r8 = t51;

    // 0x180a5cdc9: imul r8, rdx
    r8 = t52;

    // 0x180a5cdcd: mov rcx, r8
    rcx = v3829;

    // 0x180a5cdd0: shr rcx, 0x3c
    rcx = t53;

    // 0x180a5cdd4: mov rdi, r8
    rdi = v3829;

    // 0x180a5cdd7: shr rdi, 0x20
    rdi = t54;

    // 0x180a5cddb: shr rdi, cl
    rdi = t55;

    // 0x180a5cdde: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2928;

    // 0x180a5cde6: xor rdi, r8
    rdi = t56;

    // 0x180a5cde9: imul rdi, rdx
    rdi = t57;

    // 0x180a5cdf7: mov rdx, r9
    rdx = v3717;

    // 0x180a5cdfa: xor rdx, rax
    rdx = t58;

    // 0x180a5cdfd: imul rdx, rax
    rdx = t59;

    // 0x180a5ce01: mov rcx, rdx
    rcx = v3893;

    // 0x180a5ce04: shr rcx, 0x3c
    rcx = t60;

    // 0x180a5ce08: mov r8, rdx
    r8 = v3893;

    // 0x180a5ce0b: shr r8, 0x20
    r8 = t61;

    // 0x180a5ce0f: shr r8, cl
    r8 = t62;

    // 0x180a5ce12: xor r8, rdx
    r8 = t63;

    // 0x180a5ce15: imul r8, rax
    r8 = t64;

    // 0x180a5ce19: xor r8, rdi
    r8 = t65;

    // 0x180a5ce26: xor rax, r8
    rax = t66;

    // 0x180a5ce33: mov r8, r9
    r8 = v3717;

    // 0x180a5ce36: xor r8, rdx
    r8 = t67;

    // 0x180a5ce39: imul r8, rdx
    r8 = t68;

    // 0x180a5ce3d: mov rcx, r8
    rcx = v3960;

    // 0x180a5ce40: shr rcx, 0x3c
    rcx = t69;

    // 0x180a5ce44: mov rbx, r8
    rbx = v3960;

    // 0x180a5ce47: shr rbx, 0x20
    rbx = t70;

    // 0x180a5ce4b: shr rbx, cl
    rbx = t71;

    // 0x180a5ce4e: xor rbx, r8
    rbx = t72;

    // 0x180a5ce51: imul rbx, rdx
    rbx = t73;

    // 0x180a5ce55: xor rbx, rdi
    rbx = t74;

    // 0x180a5ce62: xor rcx, rbx
    rcx = t75;

    // 0x180a5ce88: sub r8, r12
    r8 = t76;

    // 0x180a5ce8b: add r8, 0x56f38
    r8 = t77;

    // 0x180a5ce92: imul r8, rbx
    r8 = v4066;

    // 0x180a5ce96: or rcx, rax
    rcx = t78;

    // 0x180a5ce99: sete sil
    rsi = t79;

    // 0x180a5cea7: mov rbx, r9
    rbx = v3717;

    // 0x180a5ceaa: mov rax, r9
    rax = v3717;

    // 0x180a5ceb4: xor rbx, rdx
    rbx = t80;

    // 0x180a5ceb7: imul rbx, rdx
    rbx = t81;

    // 0x180a5cebb: mov rcx, rbx
    rcx = v4111;

    // 0x180a5cebe: shr rcx, 0x3c
    rcx = t82;

    // 0x180a5cec2: mov r14, rbx
    r14 = v4111;

    // 0x180a5cec5: shr r14, 0x20
    r14 = t83;

    // 0x180a5cec9: shr r14, cl
    r14 = t84;

    // 0x180a5cecc: xor r14, rbx
    r14 = t85;

    // 0x180a5cecf: imul r14, rdx
    r14 = t86;

    // 0x180a5ced3: and r10b, sil
    r10 = t87;

    // 0x180a5ced6: xor r14, rdi
    r14 = t88;

    // 0x180a5cee8: sete cl
    rcx = t89;

    // 0x180a5ceeb: mov rbx, rcx
    rbx = v4182;

    // 0x180a5cef8: xor rax, rsi
    rax = t90;

    // 0x180a5cefb: imul rax, rsi
    rax = t91;

    // 0x180a5ceff: mov rcx, rax
    rcx = v4195;

    // 0x180a5cf02: shr rcx, 0x3c
    rcx = t92;

    // 0x180a5cf06: mov r14, rax
    r14 = v4195;

    // 0x180a5cf09: shr r14, 0x20
    r14 = t93;

    // 0x180a5cf0d: shr r14, cl
    r14 = t94;

    // 0x180a5cf10: movzx ecx, r10b
    rcx = t95;

    // 0x180a5cf14: and ebx, ecx
    rbx = t96;

    // 0x180a5cf1a: xor r14, rax
    r14 = t97;

    // 0x180a5cf1d: imul r14, rsi
    r14 = t98;

    // 0x180a5cf21: xor r14, rdi
    r14 = t99;

    // 0x180a5cf2b: lea rax, [r12 + r15]
    rax = t100;

    // 0x180a5cf33: add r12, r8
    r12 = t101;

    // 0x180a5cf36: mov rax, r14
    rax = v4258;

    // 0x180a5cf39: sub rax, r12
    rax = t102;

    // 0x180a5cf46: add r9, rax
    r9 = t103;

    // 0x180a5cf49: imul r9, rbx
    r9 = t104;

    // 0x180a5cf85: mov r10, qword ptr [rbp - 0x60]
    r10 = v3732;

    // 0x180a5cf89: mov rdi, r10
    rdi = v4378;

    // 0x180a5cf8c: xor rdi, rsi
    rdi = v4376;

    // 0x180a5cf93: mov rcx, rdi
    rcx = v4389;

    // 0x180a5cf9a: mov rax, rdi
    rax = v4389;

    // 0x180a5cfae: mov r14, r10
    r14 = v4378;

    // 0x180a5cfb1: mov r11, r10
    r11 = v4378;

    // 0x180a5cfb4: xor r14, rbx
    r14 = v4418;

    // 0x180a5cfbb: mov rcx, r14
    rcx = v4431;

    // 0x180a5cfc2: mov r15, r14
    r15 = v4431;

    // 0x180a5cfea: mov r10, rcx
    r10 = v4491;

    // 0x180a5cffe: mov r14, r11
    r14 = v4422;

    // 0x180a5d001: mov rdi, r11
    rdi = v4422;

    // 0x180a5d004: xor rdi, rsi
    rdi = v4511;

    // 0x180a5d00b: mov rcx, rdi
    rcx = v4524;

    // 0x180a5d012: mov rbx, rdi
    rbx = v4524;

    // 0x180a5d03a: mov r11, qword ptr [rbp - 0x18]
    r11 = v4018;

    // 0x180a5d045: add r12, r9
    r12 = t105;

    // 0x180a5d052: sub rcx, r12
    rcx = t106;

    // 0x180a5d055: imul rcx, r11
    rcx = v4621;

    // 0x180a5d059: mov r11, rcx
    r11 = v4629;

    // 0x180a5d05c: mov rcx, r10
    rcx = v4498;

    // 0x180a5d06f: mov rdi, r14
    rdi = v4513;

    // 0x180a5d072: xor rdi, rsi
    rdi = v4646;

    // 0x180a5d079: mov rcx, rdi
    rcx = v4657;

    // 0x180a5d080: mov r15, rdi
    r15 = v4657;

    // 0x180a5d08a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2805;

    // 0x180a5d0cb: mov r9, rsi
    r9 = v4752;

    // 0x180a5d0dc: mov rsi, r14
    rsi = v4513;

    // 0x180a5d0df: xor rsi, rdx
    rsi = v4772;

    // 0x180a5d0e6: mov rcx, rsi
    rcx = v4783;

    // 0x180a5d0ed: mov rdi, rsi
    rdi = v4783;

    // 0x180a5d101: sub rdi, r12
    rdi = t107;

    // 0x180a5d104: mov rax, r11
    rax = v4633;

    // 0x180a5d10e: sub rdi, r11
    rdi = t108;

    // 0x180a5d11b: add r11, rdi
    r11 = t109;

    // 0x180a5d122: lea rcx, [rax + r11]
    rcx = v4838;

    // 0x180a5d137: sub rdi, r12
    rdi = t110;

    // 0x180a5d13a: sub rdi, rcx
    rdi = t111;

    // 0x180a5d13d: mov rax, qword ptr [rbp - 0x10]
    rax = v3449;

    // 0x180a5d145: mov rsi, r10
    rsi = v4688;

    // 0x180a5d152: mov rbx, r14
    rbx = v4906;

    // 0x180a5d155: xor rbx, rdx
    rbx = v4910;

    // 0x180a5d15c: mov rcx, rbx
    rcx = v4921;

    // 0x180a5d163: mov rax, rbx
    rax = v4921;

    // 0x180a5d177: mov r10, r14
    r10 = v4906;

    // 0x180a5d17a: xor r10, r15
    r10 = v4950;

    // 0x180a5d181: mov rcx, r10
    rcx = v4961;

    // 0x180a5d188: mov r9, r10
    r9 = v4961;

    // 0x180a5d1ba: mov r10, r14
    r10 = v4906;

    // 0x180a5d1bd: xor r10, r9
    r10 = v5028;

    // 0x180a5d1c4: mov rcx, r10
    rcx = v5039;

    // 0x180a5d1cb: mov rbx, r10
    rbx = v5039;

    // 0x180a5d1ec: mov r9, qword ptr [rbp - 0x70]
    r9 = v2818;

    // 0x180a5d1fc: mov r15, r9
    r15 = v5095;

    // 0x180a5d1ff: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2837;

    // 0x180a5d211: imul rdi, r9
    rdi = v4896;

    // 0x180a5d225: mov r9, r14
    r9 = v4906;

    // 0x180a5d228: xor r9, rdx
    r9 = v5149;

    // 0x180a5d22f: mov rcx, r9
    rcx = v5160;

    // 0x180a5d236: mov r10, r9
    r10 = v5160;

    // 0x180a5d25d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3464;

    // 0x180a5d269: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3481;

    // 0x180a5d275: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3496;

    // 0x180a5d281: mov rsi, r9
    rsi = v5265;

    // 0x180a5d28e: mov r9, r14
    r9 = v4906;

    // 0x180a5d291: xor r9, r10
    r9 = v5269;

    // 0x180a5d298: mov rcx, r9
    rcx = v5280;

    // 0x180a5d29f: mov r13, r9
    r13 = v5280;

    // 0x180a5d2b8: mov rax, r13
    rax = v5329;

    // 0x180a5d2bb: sub rax, r12
    rax = t112;

    // 0x180a5d2be: sub rax, qword ptr [rbp - 0xa0]
    rax = t113;

    // 0x180a5d2c5: sub rax, r11
    rax = v5346;

    // 0x180a5d2c8: sub rax, rdi
    rax = t114;

    // 0x180a5d2d5: add rcx, rax
    rcx = t115;

    // 0x180a5d2d8: add r8, qword ptr [rbp - 0x38]
    r8 = t116;

    // 0x180a5d2dc: add r8, qword ptr [rbp - 0xb0]
    r8 = t117;

    // 0x180a5d2e3: add r8, qword ptr [rbp - 0xa8]
    r8 = t118;

    // 0x180a5d2ea: add r8, rdi
    r8 = t119;

    // 0x180a5d2f7: add rax, r8
    rax = t120;

    // 0x180a5d2fe: add rax, rcx
    rax = v5414;

    // 0x180a5d31f: xor r15, qword ptr [rbp - 0xb8]
    r15 = t121;

    // 0x180a5d326: mov rcx, r15
    rcx = v5464;

    // 0x180a5d329: mov rax, qword ptr [rbp - 0x58]
    rax = v3626;

    // 0x180a5d32d: sub rcx, rax
    rcx = t122;

    // 0x180a5d330: mov r12, rsi
    r12 = v5311;

    // 0x180a5d333: mov r11, rsi
    r11 = v5311;

    // 0x180a5d33a: mov r9, qword ptr [rbp - 0x68]
    r9 = v5123;

    // 0x180a5d33e: or r12, r9
    r12 = v5498;

    // 0x180a5d341: imul rcx, r12
    rcx = v5475;

    // 0x180a5d345: add rcx, rax
    rcx = t123;

    // 0x180a5d34c: mov rax, qword ptr [rbp - 0xd0]
    rax = v3639;

    // 0x180a5d353: sub r15, rax
    r15 = t124;

    // 0x180a5d356: imul r15, r12
    r15 = v5532;

    // 0x180a5d35a: add r15, rax
    r15 = t125;

    // 0x180a5d35d: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3691;

    // 0x180a5d364: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3652;

    // 0x180a5d36b: sub rdi, r8
    rdi = t126;

    // 0x180a5d36e: mov al, byte ptr [rbp - 2]
    rax = t127;

    // 0x180a5d371: or al, byte ptr [rbp - 1]
    rax = t128;

    // 0x180a5d37a: or rcx, qword ptr [rbp - 0x80]
    rcx = v4229;

    // 0x180a5d37e: imul rdi, rcx
    rdi = t129;

    // 0x180a5d382: add rdi, r8
    rdi = t130;

    // 0x180a5d385: mov rax, qword ptr [rbp - 0x78]
    rax = v4752;

    // 0x180a5d389: or rax, qword ptr [rbp - 0x18]
    rax = v4593;

    // 0x180a5d38d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3745;

    // 0x180a5d391: sub rsi, rdi
    rsi = t131;

    // 0x180a5d394: imul rsi, rax
    rsi = v5612;

    // 0x180a5d398: mov r10, qword ptr [rbp - 0x10]
    r10 = v5233;

    // 0x180a5d39c: sub r10, rdi
    r10 = t132;

    // 0x180a5d39f: add rdi, rsi
    rdi = t133;

    // 0x180a5d3a2: sub r10, rsi
    r10 = t134;

    // 0x180a5d3a5: imul r10, r12
    r10 = v5642;

    // 0x180a5d3a9: add r10, rdi
    r10 = t135;

    // 0x180a5d3b0: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2805;

    // 0x180a5d3b7: mov r10, qword ptr [rbp - 0x28]
    r10 = v3665;

    // 0x180a5d3bb: sub r10, rdi
    r10 = t136;

    // 0x180a5d3be: mov rsi, rcx
    rsi = v5582;

    // 0x180a5d3c1: imul rsi, r10
    rsi = t137;

    // 0x180a5d3c5: add rdi, rsi
    rdi = t138;

    // 0x180a5d3c8: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3704;

    // 0x180a5d3cf: sub rbx, rdi
    rbx = t139;

    // 0x180a5d3d2: imul rbx, rax
    rbx = v5701;

    // 0x180a5d3d6: sub rdx, rdi
    rdx = t140;

    // 0x180a5d3d9: add rdi, rbx
    rdi = t141;

    // 0x180a5d3dc: sub rdx, rbx
    rdx = t142;

    // 0x180a5d3df: add rbx, rsi
    rbx = t143;

    // 0x180a5d3e2: mov rsi, r10
    rsi = v5677;

    // 0x180a5d3e5: sub rsi, rbx
    rsi = t144;

    // 0x180a5d3e8: imul rdx, r9
    rdx = v5729;

    // 0x180a5d3ec: add rdi, rdx
    rdi = t145;

    // 0x180a5d3ef: sub rsi, rdx
    rsi = t146;

    // 0x180a5d3f6: add rsi, rdi
    rsi = v5759;

    // 0x180a5d3fd: or rax, rcx
    rax = t147;

    // 0x180a5d403: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3678;

    // 0x180a5d40a: sub rdx, rcx
    rdx = v5807;

    // 0x180a5d40d: imul rax, rdx
    rax = t148;

    // 0x180a5d411: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2898;

    // 0x180a5d41c: sub rdx, rcx
    rdx = v5823;

    // 0x180a5d41f: add rcx, rax
    rcx = v5817;

    // 0x180a5d422: sub rdx, rax
    rdx = t149;

    // 0x180a5d425: imul rdx, r12
    rdx = v5847;

    // 0x180a5d429: add rdx, rcx
    rdx = t150;

    // 0x180a5d430: mov rax, r8
    rax = v5552;

    // 0x180a5d433: mov ecx, eax
    rcx = t151;

    // 0x180a5d438: add rcx, rcx
    rcx = v5883;

    // 0x180a5d43b: lea rsi, [r14 + r8]
    rsi = v5552;

    // 0x180a5d43f: mov rdx, rsi
    rdx = v5898;

    // 0x180a5d442: sub rsi, rcx
    rsi = v5898;

    // 0x180a5d44f: mov rdi, r14
    rdi = v4906;

    // 0x180a5d455: and rdx, r8
    rdx = t152;

    // 0x180a5d458: mov r9, qword ptr [rbp - 0x20]
    r9 = v3745;

    // 0x180a5d45c: mov rcx, r9
    rcx = v5928;

    // 0x180a5d45f: and rcx, r8
    rcx = t153;

    // 0x180a5d462: mov rbx, rsi
    rbx = v5902;

    // 0x180a5d465: and rbx, r8
    rbx = t154;

    // 0x180a5d468: add rsi, r9
    rsi = t155;

    // 0x180a5d46b: mov r10, r9
    r10 = v5928;

    // 0x180a5d46e: and rsi, r8
    rsi = t156;

    // 0x180a5d471: mov r8, r14
    r8 = v4906;

    // 0x180a5d478: mov r9, rax
    r9 = v5878;

    // 0x180a5d47b: shr rax, 0x20
    rax = t157;

    // 0x180a5d482: shr r9, 0x21
    r9 = t158;

    // 0x180a5d486: shr r10, 0x21
    r10 = t159;

    // 0x180a5d494: seta r11b
    r11 = t160;

    // 0x180a5d498: add r10d, r9d
    r10 = t161;

    // 0x180a5d49b: add r10d, r8d
    r10 = t161;

    // 0x180a5d4a1: adc r10d, r11d
    r10 = t162;

    // 0x180a5d4a7: sbb r10d, eax
    r10 = t163;

    // 0x180a5d4aa: shl r10, 0x21
    r10 = t164;

    // 0x180a5d4ae: mov rax, qword ptr [rbp - 0x108]
    rax = v3719;

    // 0x180a5d4b5: sub rsi, rax
    rsi = t165;

    // 0x180a5d4b8: add rsi, r10
    rsi = t166;

    // 0x180a5d4bb: imul rsi, r12
    rsi = v6096;

    // 0x180a5d4bf: add rsi, rax
    rsi = t167;

    // 0x180a5d4c2: mov r11, qword ptr [rbp - 0x60]
    r11 = v3732;

    // 0x180a5d4c6: mov rcx, r11
    rcx = v6116;

    // 0x180a5d4ec: or rdx, rcx
    rdx = v6136;

    // 0x180a5d4ef: or rax, rdx
    rax = v6159;

    // 0x180a5d4fe: or rdi, rdx
    rdi = v6173;

    // 0x180a5d501: mov r9, qword ptr [rbp - 0x90]
    r9 = v3678;

    // 0x180a5d508: lea rcx, [rdi + r9]
    rcx = v6196;

    // 0x180a5d50f: mov rdx, rcx
    rdx = v6198;

    // 0x180a5d512: sub rcx, rdi
    rcx = v6198;

    // 0x180a5d51f: mov rdi, r9
    rdi = v6196;

    // 0x180a5d522: and rdi, r10
    rdi = t168;

    // 0x180a5d525: and rdx, r10
    rdx = t169;

    // 0x180a5d528: shr r9, 0x29
    r9 = t170;

    // 0x180a5d538: adc eax, r9d
    rax = t171;

    // 0x180a5d53b: and rcx, r10
    rcx = t172;

    // 0x180a5d541: sbb eax, r8d
    rax = t171;

    // 0x180a5d544: shl rax, 0x29
    rax = t173;

    // 0x180a5d548: or rax, rcx
    rax = t174;

    // 0x180a5d555: and rcx, rax
    rcx = t175;

    // 0x180a5d558: shr rax, 0x28
    rax = t176;

    // 0x180a5d55c: imul r9d, eax, 0x5ab3
    r9 = t177;

    // 0x180a5d56d: mul rdx
    rax = t178;
    rdx = t179;

    // 0x180a5d570: mov r8, rax
    r8 = v6335;

    // 0x180a5d573: mov rdi, rdx
    rdi = v6336;

    // 0x180a5d576: add edi, r9d
    rdi = t180;

    // 0x180a5d583: mov rax, rcx
    rax = v6314;

    // 0x180a5d586: mul rdx
    rax = t181;
    rdx = t182;

    // 0x180a5d589: add rax, r8
    rax = t183;

    // 0x180a5d58c: adc edx, edi
    rdx = t184;

    // 0x180a5d598: mov rcx, rax
    rcx = v6362;

    // 0x180a5d59b: and rcx, r8
    rcx = t185;

    // 0x180a5d59e: add rcx, rcx
    rcx = t186;

    // 0x180a5d5a1: lea rdi, [rax + r8]
    rdi = t187;

    // 0x180a5d5a5: mov r9, rdi
    r9 = v6398;

    // 0x180a5d5a8: sub rdi, rcx
    rdi = t188;

    // 0x180a5d5ab: shl edx, 0x17
    rdx = t189;

    // 0x180a5d5ae: mov rcx, rax
    rcx = v6362;

    // 0x180a5d5b1: shr rcx, 0x29
    rcx = t190;

    // 0x180a5d5b5: or ecx, edx
    rcx = t191;

    // 0x180a5d5b7: and r9, r10
    r9 = t192;

    // 0x180a5d5ba: and rdi, r10
    rdi = t193;

    // 0x180a5d5bd: shr rax, 0x28
    rax = t194;

    // 0x180a5d5c1: and eax, 0x8d09a
    rax = t195;

    // 0x180a5d5cb: seta dl
    rdx = t196;

    // 0x180a5d5ce: or edx, eax
    rdx = t197;

    // 0x180a5d5d3: adc ecx, 0
    rcx = t198;

    // 0x180a5d5d6: sub ecx, edx
    rcx = t199;

    // 0x180a5d5d8: add ecx, 0x44684d
    rcx = t200;

    // 0x180a5d5de: shl rcx, 0x29
    rcx = t201;

    // 0x180a5d5e2: or rcx, rdi
    rcx = t202;

    // 0x180a5d5e5: mov rax, qword ptr [rbp - 0xe8]
    rax = v4728;

    // 0x180a5d5f3: mov dl, byte ptr [rbp - 3]
    rdx = t203;

    // 0x180a5d5f6: mov dil, byte ptr [rbp - 1]
    rdi = t204;

    // 0x180a5d5fa: or dil, dl
    rdi = t204;

    // 0x180a5d604: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v2673;

    // 0x180a5d60b: mov r14, qword ptr [rbp - 0x50]
    r14 = v5426;

    // 0x180a5d612: mov rax, qword ptr [rbp - 0x58]
    rax = v5511;

    // 0x180a5d61e: mov rax, qword ptr [rbp - 0x10]
    rax = v5654;

    // 0x180a5d626: mov rax, qword ptr [rbp - 0x28]
    rax = v5779;

    // 0x180a5d631: mov rax, qword ptr [rbp - 0x40]
    rax = v5859;

    // 0x180a5d643: setne al
    rax = t205;

    // 0x180a5d646: or al, dl
    rax = t205;

    // 0x180a5d648: and al, dil
    rax = t206;

    // 0x180a5d64e: or rax, r12
    rax = v5500;

    // 0x180a5d651: mov rdx, r11
    rdx = v6116;

    // 0x180a5d654: sub rdx, rcx
    rdx = t207;

    // 0x180a5d657: imul rdx, rax
    rdx = v6681;

    // 0x180a5d65b: add rdx, rcx
    rdx = t208;

    // 0x180a5d665: mov rax, qword ptr [rbp - 0x20]
    rax = v3745;

    // 0x180a5d669: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5248;

    // 0x180a5d66d: sub rcx, rax
    rcx = t209;

    // 0x180a5d670: imul rcx, r12
    rcx = v6716;

    // 0x180a5d674: add rcx, rax
    rcx = t210;

    // 0x180a5d68c: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3613;

    // 0x180a5d6a3: add rcx, qword ptr [rbp - 0x118]
    rcx = t211;

    // 0x180a5d6aa: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4229;

    // 0x180a5d6ae: imul rcx, rdi
    rcx = t212;

    // 0x180a5d6b2: sub rdx, rcx
    rdx = t213;

    // 0x180a5d6b5: mov rsi, rdx
    rsi = v6790;

    // 0x180a5d6c2: add rdx, rsi
    rdx = t214;

    // 0x180a5d6c5: add rdx, r13
    rdx = t215;

    // 0x180a5d6c8: add rcx, rax
    rcx = t216;

    // 0x180a5d6d5: add rax, rcx
    rax = t217;

    // 0x180a5d6d8: mov r11, qword ptr [rbp - 0x48]
    r11 = v5311;

    // 0x180a5d6e0: add rax, rdx
    rax = v6828;

    // 0x180a5d6f4: mov r9, qword ptr [rbp - 0x130]
    r9 = v3031;

    // 0x180a5d6fe: add rax, qword ptr [rbp - 0x38]
    rax = t218;

    // 0x180a5d713: mov r8, qword ptr [rbp - 0x120]
    r8 = v4038;

    // 0x180a5d71a: imul rax, r8
    rax = v6892;

    // 0x180a5d728: imul r8, rcx
    r8 = v6900;

    // 0x180a5d739: imul rcx, rdi
    rcx = t219;

    // 0x180a5d73d: sub r8, rcx
    r8 = t220;

    // 0x180a5d74a: add rdx, r8
    rdx = t221;

    // 0x180a5d74d: imul rdx, qword ptr [rbp - 0x18]
    rdx = v6930;

    // 0x180a5d752: sub r8, rdx
    r8 = t222;

    // 0x180a5d75f: add rsi, r8
    rsi = t223;

    // 0x180a5d767: sub r8, rsi
    r8 = v6942;

    // 0x180a5d774: add rdi, r8
    rdi = t224;

    // 0x180a5d777: imul rdi, qword ptr [rbp - 0x68]
    rdi = v6974;

    // 0x180a5d77c: sub r8, rdi
    r8 = t225;

    // 0x180a5d77f: mov r10, r8
    r10 = v6986;

    // 0x180a5d78c: add r8, r10
    r8 = t226;

    // 0x180a5d796: add rax, rcx
    rax = t227;

    // 0x180a5d799: add rax, rdx
    rax = t228;

    // 0x180a5d79c: add rax, rsi
    rax = v7026;

    // 0x180a5d79f: add rax, rdi
    rax = t229;

    // 0x180a5d7a2: add rax, r8
    rax = v7042;

    // 0x180a5d7af: add rcx, rax
    rcx = t230;

    // 0x180a5d7b2: add rcx, r14
    rcx = t231;

    // 0x180a5d7b5: mov r12, rbx
    r12 = v6565;

    // 0x180a5d7bf: pop rbp
    rbp = v2057;

    // 0x1803c6d6b: mov rsp, r12
    rsp = v7076;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6580;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5544;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6604;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6617;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6630;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6108;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6693;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6728;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v7120;

    // 0x18000fb7c: mov r9, rcx
    r9 = v7118;

    // 0x18000fb89: mov rdx, r8
    rdx = v7110;

    // 0x18000fb8c: imul rdx, rax
    rdx = t232;

    // 0x18000fb90: mov r10, rdx
    r10 = v7226;

    // 0x18000fb93: shr r10, 0x20
    r10 = t233;

    // 0x18000fb97: mov rcx, rdx
    rcx = v7226;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t234;

    // 0x18000fb9e: shr r10, cl
    r10 = t235;

    // 0x18000fba1: xor r10, rdx
    r10 = t236;

    // 0x18000fba4: imul r10, rax
    r10 = t237;

    // 0x18000fba8: xor r10, r8
    r10 = t238;

    // 0x18000fbb5: imul rax, r10
    rax = t239;

    // 0x18000fbc3: xor rcx, rax
    rcx = t240;

    // 0x18000fbd0: imul rax, r10
    rax = t241;

    // 0x18000fbde: xor r8, rax
    r8 = t242;

    // 0x18000fbeb: imul rax, r10
    rax = t243;

    // 0x18000fbf9: xor rsi, rax
    rsi = t244;

    // 0x18000fbfc: mov r10, rcx
    r10 = v7281;

    // 0x18000fc04: mov rax, r10
    rax = v7318;

    // 0x18000fc07: mul r9
    rax = t245;
    rdx = t246;

    // 0x18000fc0a: div r11
    rax = t247;
    rdx = t248;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t249;
    *(uint8_t*)0x7fff001fee4e = t250;
    *(uint8_t*)0x7fff001fee4d = t251;
    *(uint8_t*)0x7fff001fee4c = t252;
    *(uint8_t*)0x7fff001fee4b = t253;
    *(uint8_t*)0x7fff001fee4a = t254;
    *(uint8_t*)0x7fff001fee49 = t255;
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
    *(uint8_t*)0x7fff001fee7f = t256;
    *(uint8_t*)0x7fff001fee7e = t257;
    *(uint8_t*)0x7fff001fee7d = t258;
    *(uint8_t*)0x7fff001fee7c = t259;
    *(uint8_t*)0x7fff001fee7b = t260;
    *(uint8_t*)0x7fff001fee7a = t261;
    *(uint8_t*)0x7fff001fee79 = t262;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t263;
    *(uint8_t*)0x7fff001fee26 = t264;
    *(uint8_t*)0x7fff001fee25 = t265;
    *(uint8_t*)0x7fff001fee24 = t266;
    *(uint8_t*)0x7fff001fee23 = t267;
    *(uint8_t*)0x7fff001fee22 = t268;
    *(uint8_t*)0x7fff001fee21 = t269;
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
    *(uint8_t*)0x7fff001feebf = t270;
    *(uint8_t*)0x7fff001feebe = t271;
    *(uint8_t*)0x7fff001feebd = t272;
    *(uint8_t*)0x7fff001feebc = t273;
    *(uint8_t*)0x7fff001feebb = t274;
    *(uint8_t*)0x7fff001feeba = t275;
    *(uint8_t*)0x7fff001feeb9 = t276;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t277;
    *(uint8_t*)0x7fff001feec6 = t278;
    *(uint8_t*)0x7fff001feec5 = t279;
    *(uint8_t*)0x7fff001feec4 = t280;
    *(uint8_t*)0x7fff001feec3 = t281;
    *(uint8_t*)0x7fff001feec2 = t282;
    *(uint8_t*)0x7fff001feec1 = t283;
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
    *(uint8_t*)0x7fff001feee7 = t284;
    *(uint8_t*)0x7fff001feee6 = t285;
    *(uint8_t*)0x7fff001feee5 = t286;
    *(uint8_t*)0x7fff001feee4 = t287;
    *(uint8_t*)0x7fff001feee3 = t288;
    *(uint8_t*)0x7fff001feee2 = t289;
    *(uint8_t*)0x7fff001feee1 = t290;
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
    *(uint8_t*)0x7fff001feeff = t291;
    *(uint8_t*)0x7fff001feefe = t292;
    *(uint8_t*)0x7fff001feefd = t293;
    *(uint8_t*)0x7fff001feefc = t294;
    *(uint8_t*)0x7fff001feefb = t295;
    *(uint8_t*)0x7fff001feefa = t296;
    *(uint8_t*)0x7fff001feef9 = t297;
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
    *(uint8_t*)0x7fff001fef0f = t298;
    *(uint8_t*)0x7fff001fef0e = t299;
    *(uint8_t*)0x7fff001fef0d = t300;
    *(uint8_t*)0x7fff001fef0c = t301;
    *(uint8_t*)0x7fff001fef0b = t302;
    *(uint8_t*)0x7fff001fef0a = t303;
    *(uint8_t*)0x7fff001fef09 = t304;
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
    *(uint8_t*)0x7fff001fef37 = t305;
    *(uint8_t*)0x7fff001fef36 = t306;
    *(uint8_t*)0x7fff001fef35 = t307;
    *(uint8_t*)0x7fff001fef34 = t308;
    *(uint8_t*)0x7fff001fef33 = t309;
    *(uint8_t*)0x7fff001fef32 = t310;
    *(uint8_t*)0x7fff001fef31 = t311;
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
    *(uint8_t*)0x7fff001fef67 = t312;
    *(uint8_t*)0x7fff001fef66 = t313;
    *(uint8_t*)0x7fff001fef65 = t314;
    *(uint8_t*)0x7fff001fef64 = t315;
    *(uint8_t*)0x7fff001fef63 = t316;
    *(uint8_t*)0x7fff001fef62 = t317;
    *(uint8_t*)0x7fff001fef61 = t318;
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
    *(uint8_t*)0x7fff001fef7f = t319;
    *(uint8_t*)0x7fff001fef7e = t320;
    *(uint8_t*)0x7fff001fef7d = t321;
    *(uint8_t*)0x7fff001fef7c = t322;
    *(uint8_t*)0x7fff001fef7b = t323;
    *(uint8_t*)0x7fff001fef7a = t324;
    *(uint8_t*)0x7fff001fef79 = t325;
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
    *(uint8_t*)0x7fff001fefbf = t326;
    *(uint8_t*)0x7fff001fefbe = t327;
    *(uint8_t*)0x7fff001fefbd = t328;
    *(uint8_t*)0x7fff001fefbc = t329;
    *(uint8_t*)0x7fff001fefbb = t330;
    *(uint8_t*)0x7fff001fefba = t331;
    *(uint8_t*)0x7fff001fefb9 = t332;
    *(uint64_t*)0x7fff001fefb8 = v2057;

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
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803b518b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180baa49e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180baa4af: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a5ca15: push rbp
    *(uint8_t*)0x7fff001fee37 = t326;
    *(uint8_t*)0x7fff001fee36 = t327;
    *(uint8_t*)0x7fff001fee35 = t328;
    *(uint8_t*)0x7fff001fee34 = t329;
    *(uint8_t*)0x7fff001fee33 = t330;
    *(uint8_t*)0x7fff001fee32 = t331;
    *(uint8_t*)0x7fff001fee31 = t332;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a5ca28: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x180a5ca37: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t333;
    *(uint8_t*)0x7fff001fedae = t334;
    *(uint8_t*)0x7fff001fedad = t335;
    *(uint8_t*)0x7fff001fedac = t336;
    *(uint8_t*)0x7fff001fedab = t337;
    *(uint8_t*)0x7fff001fedaa = t338;
    *(uint8_t*)0x7fff001feda9 = t339;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x180a5ca53: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1a9c7b9b9a5b2730;

    // 0x180a5ca81: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2868;

    // 0x180a5ca9f: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2898;

    // 0x180a5cabd: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2928;

    // 0x180a5cade: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2966;

    // 0x180a5cb02: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t340;
    *(uint8_t*)0x7fff001fee26 = t341;
    *(uint8_t*)0x7fff001fee25 = t342;
    *(uint8_t*)0x7fff001fee24 = t343;
    *(uint8_t*)0x7fff001fee23 = t344;
    *(uint8_t*)0x7fff001fee22 = t345;
    *(uint8_t*)0x7fff001fee21 = t346;
    *(uint64_t*)0x7fff001fee20 = v3012;

    // 0x180a5cb0b: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v3031;

    // 0x180a5cb4f: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3098;

    // 0x180a5cbe0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t347;
    *(uint8_t*)0x7fff001fedfe = t348;
    *(uint8_t*)0x7fff001fedfd = t349;
    *(uint8_t*)0x7fff001fedfc = t350;
    *(uint8_t*)0x7fff001fedfb = t351;
    *(uint8_t*)0x7fff001fedfa = t352;
    *(uint8_t*)0x7fff001fedf9 = t353;
    *(uint64_t*)0x7fff001fedf8 = v3257;

    // 0x180a5cc5c: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2837;

    // 0x180a5cc86: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t354;
    *(uint8_t*)0x7fff001fee26 = t355;
    *(uint8_t*)0x7fff001fee25 = t356;
    *(uint8_t*)0x7fff001fee24 = t357;
    *(uint8_t*)0x7fff001fee23 = t358;
    *(uint8_t*)0x7fff001fee22 = t359;
    *(uint8_t*)0x7fff001fee21 = t360;
    *(uint64_t*)0x7fff001fee20 = v3449;

    // 0x180a5cc8e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3464;

    // 0x180a5cc9a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3481;

    // 0x180a5cca2: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3496;

    // 0x180a5cce8: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x180a5ccf2: cmp r15, rcx
    *(bytes<0>*)<sym> = t361;

    // 0x180a5ccf8: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0xa5;
    *(uint8_t*)0x7fff001fed26 = 0x8a;
    *(uint8_t*)0x7fff001fed25 = 0x6c;
    *(uint8_t*)0x7fff001fed24 = 0x5a;
    *(uint8_t*)0x7fff001fed23 = 0xbc;
    *(uint8_t*)0x7fff001fed22 = 0x13;
    *(uint8_t*)0x7fff001fed21 = 0x2f;
    *(uint64_t*)0x7fff001fed20 = v3613;

    // 0x180a5cd03: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t362;
    *(uint8_t*)0x7fff001fedde = t363;
    *(uint8_t*)0x7fff001feddd = t364;
    *(uint8_t*)0x7fff001feddc = t365;
    *(uint8_t*)0x7fff001feddb = t366;
    *(uint8_t*)0x7fff001fedda = t367;
    *(uint8_t*)0x7fff001fedd9 = t368;
    *(uint64_t*)0x7fff001fedd8 = v3626;

    // 0x180a5cd0b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t369;
    *(uint8_t*)0x7fff001fed66 = t370;
    *(uint8_t*)0x7fff001fed65 = t371;
    *(uint8_t*)0x7fff001fed64 = t372;
    *(uint8_t*)0x7fff001fed63 = t373;
    *(uint8_t*)0x7fff001fed62 = t374;
    *(uint8_t*)0x7fff001fed61 = t375;
    *(uint64_t*)0x7fff001fed60 = v3639;

    // 0x180a5cd16: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t376;
    *(uint8_t*)0x7fff001fed56 = t377;
    *(uint8_t*)0x7fff001fed55 = t378;
    *(uint8_t*)0x7fff001fed54 = t379;
    *(uint8_t*)0x7fff001fed53 = t380;
    *(uint8_t*)0x7fff001fed52 = t381;
    *(uint8_t*)0x7fff001fed51 = t382;
    *(uint64_t*)0x7fff001fed50 = v3652;

    // 0x180a5cd24: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t383;
    *(uint8_t*)0x7fff001fee0e = t384;
    *(uint8_t*)0x7fff001fee0d = t385;
    *(uint8_t*)0x7fff001fee0c = t386;
    *(uint8_t*)0x7fff001fee0b = t387;
    *(uint8_t*)0x7fff001fee0a = t388;
    *(uint8_t*)0x7fff001fee09 = t389;
    *(uint64_t*)0x7fff001fee08 = v3665;

    // 0x180a5cd2f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t390;
    *(uint8_t*)0x7fff001feda6 = t391;
    *(uint8_t*)0x7fff001feda5 = t392;
    *(uint8_t*)0x7fff001feda4 = t393;
    *(uint8_t*)0x7fff001feda3 = t394;
    *(uint8_t*)0x7fff001feda2 = t395;
    *(uint8_t*)0x7fff001feda1 = t396;
    *(uint64_t*)0x7fff001feda0 = v3678;

    // 0x180a5cd3d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t397;
    *(uint8_t*)0x7fff001fed5e = t398;
    *(uint8_t*)0x7fff001fed5d = t399;
    *(uint8_t*)0x7fff001fed5c = t400;
    *(uint8_t*)0x7fff001fed5b = t401;
    *(uint8_t*)0x7fff001fed5a = t402;
    *(uint8_t*)0x7fff001fed59 = t403;
    *(uint64_t*)0x7fff001fed58 = v3691;

    // 0x180a5cd4b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v3704;

    // 0x180a5cd60: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t404;
    *(uint8_t*)0x7fff001fed2e = t405;
    *(uint8_t*)0x7fff001fed2d = t406;
    *(uint8_t*)0x7fff001fed2c = t407;
    *(uint8_t*)0x7fff001fed2b = t408;
    *(uint8_t*)0x7fff001fed2a = t409;
    *(uint8_t*)0x7fff001fed29 = t410;
    *(uint64_t*)0x7fff001fed28 = v3719;

    // 0x180a5cd6e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3732;

    // 0x180a5cd79: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t411;
    *(uint8_t*)0x7fff001fee16 = t412;
    *(uint8_t*)0x7fff001fee15 = t413;
    *(uint8_t*)0x7fff001fee14 = t414;
    *(uint8_t*)0x7fff001fee13 = t415;
    *(uint8_t*)0x7fff001fee12 = t416;
    *(uint8_t*)0x7fff001fee11 = t417;
    *(uint64_t*)0x7fff001fee10 = v3745;

    // 0x180a5cd84: mov qword ptr [r8 + rax], rdx
    *(uint8_t*)0x7fff001ff057 = t362;
    *(uint8_t*)0x7fff001ff056 = t363;
    *(uint8_t*)0x7fff001ff055 = t364;
    *(uint8_t*)0x7fff001ff054 = t365;
    *(uint8_t*)0x7fff001ff053 = t366;
    *(uint8_t*)0x7fff001ff052 = t367;
    *(uint8_t*)0x7fff001ff051 = t368;
    *(uint64_t*)0x7fff001ff050 = v3626;

    // 0x180a5cd8c: and r12d, esi
    *(bytes<0>*)<sym> = t418;

    // 0x180a5cd9e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x59089013a534c46b;

    // 0x180a5cda1: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180a5cdb2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x59089013a534c46c;

    // 0x180a5cde2: mov qword ptr [rbx + rax], rcx
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v3858;

    // 0x180a5ce6e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4018;

    // 0x180a5ce77: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4038;

    // 0x180a5cead: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t419;
    *(uint8_t*)0x7fff001fed7e = t420;
    *(uint8_t*)0x7fff001fed7d = t421;
    *(uint8_t*)0x7fff001fed7c = t422;
    *(uint8_t*)0x7fff001fed7b = t423;
    *(uint8_t*)0x7fff001fed7a = t424;
    *(uint8_t*)0x7fff001fed79 = t425;
    *(uint64_t*)0x7fff001fed78 = v3717;

    // 0x180a5cee5: cmp r14, rdx
    *(bytes<0>*)<sym> = t426;

    // 0x180a5cf10: movzx ecx, r10b
    *(bytes<0>*)<sym> = t427;
    *(bytes<0>*)<sym> = t428;

    // 0x180a5cf14: and ebx, ecx
    *(bytes<0>*)<sym> = t429;

    // 0x180a5cf16: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t430;
    *(uint8_t*)0x7fff001fedb6 = t431;
    *(uint8_t*)0x7fff001fedb5 = t432;
    *(uint8_t*)0x7fff001fedb4 = t433;
    *(uint8_t*)0x7fff001fedb3 = t434;
    *(uint8_t*)0x7fff001fedb2 = t435;
    *(uint8_t*)0x7fff001fedb1 = t436;
    *(uint64_t*)0x7fff001fedb0 = v4229;

    // 0x180a5cf24: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t437;
    *(uint8_t*)0x7fff001fed1e = t438;
    *(uint8_t*)0x7fff001fed1d = t439;
    *(uint8_t*)0x7fff001fed1c = t440;
    *(uint8_t*)0x7fff001fed1b = t441;
    *(uint8_t*)0x7fff001fed1a = t442;
    *(uint8_t*)0x7fff001fed19 = t443;
    *(uint64_t*)0x7fff001fed18 = v4258;

    // 0x180a5cf2f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t444;
    *(uint8_t*)0x7fff001fedfe = t445;
    *(uint8_t*)0x7fff001fedfd = t446;
    *(uint8_t*)0x7fff001fedfc = t447;
    *(uint8_t*)0x7fff001fedfb = t448;
    *(uint8_t*)0x7fff001fedfa = t449;
    *(uint8_t*)0x7fff001fedf9 = t450;
    *(uint64_t*)0x7fff001fedf8 = v4276;

    // 0x180a5cf4d: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t451;
    *(uint8_t*)0x7fff001fed86 = t452;
    *(uint8_t*)0x7fff001fed85 = t453;
    *(uint8_t*)0x7fff001fed84 = t454;
    *(uint8_t*)0x7fff001fed83 = t455;
    *(uint8_t*)0x7fff001fed82 = t456;
    *(uint8_t*)0x7fff001fed81 = t457;
    *(uint64_t*)0x7fff001fed80 = v4317;

    // 0x180a5cf5e: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0xf3;
    *(uint8_t*)0x7fff001fedc6 = 0x59;
    *(uint8_t*)0x7fff001fedc5 = 0xf4;
    *(uint8_t*)0x7fff001fedc4 = 0xbf;
    *(uint8_t*)0x7fff001fedc3 = 0xfd;
    *(uint8_t*)0x7fff001fedc2 = 0x81;
    *(uint8_t*)0x7fff001fedc1 = 0x27;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x180a5cf62: cmp r11, rax
    *(bytes<0>*)<sym> = 0x254109e1aede2b0b;

    // 0x180a5cf65: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180a5cf75: cmp r11, rax
    *(bytes<0>*)<sym> = 0x254109e1aede2b0c;

    // 0x180a5cfed: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xd1;
    *(uint8_t*)0x7fff001fed36 = 0xf0;
    *(uint8_t*)0x7fff001fed35 = 0x9a;
    *(uint8_t*)0x7fff001fed34 = 0x44;
    *(uint8_t*)0x7fff001fed33 = 0x6f;
    *(uint8_t*)0x7fff001fed32 = 0x22;
    *(uint8_t*)0x7fff001fed31 = 0x33;
    *(uint64_t*)0x7fff001fed30 = v4491;

    // 0x180a5d033: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xcc;
    *(uint8_t*)0x7fff001fed3e = 0x27;
    *(uint8_t*)0x7fff001fed3d = 0xde;
    *(uint8_t*)0x7fff001fed3c = 0xb9;
    *(uint8_t*)0x7fff001fed3b = 0x42;
    *(uint8_t*)0x7fff001fed3a = 0xbe;
    *(uint8_t*)0x7fff001fed39 = 0xe4;
    *(uint64_t*)0x7fff001fed38 = v4573;

    // 0x180a5d041: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4593;

    // 0x180a5d098: mov qword ptr [r13 + r10], rcx
    *(uint8_t*)0x7fff001ff037 = t458;
    *(uint8_t*)0x7fff001ff036 = t459;
    *(uint8_t*)0x7fff001ff035 = t460;
    *(uint8_t*)0x7fff001ff034 = t461;
    *(uint8_t*)0x7fff001ff033 = t462;
    *(uint8_t*)0x7fff001ff032 = t463;
    *(uint8_t*)0x7fff001ff031 = t464;
    *(uint64_t*)0x7fff001ff030 = v4686;

    // 0x180a5d0b6: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x29;
    *(uint8_t*)0x7fff001fed4e = 0x50;
    *(uint8_t*)0x7fff001fed4d = 0x3e;
    *(uint8_t*)0x7fff001fed4c = 0xac;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0xbc;
    *(uint8_t*)0x7fff001fed49 = 0x55;
    *(uint64_t*)0x7fff001fed48 = v4728;

    // 0x180a5d0ce: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4752;

    // 0x180a5d107: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t465;
    *(uint8_t*)0x7fff001fed96 = t466;
    *(uint8_t*)0x7fff001fed95 = t467;
    *(uint8_t*)0x7fff001fed94 = t468;
    *(uint8_t*)0x7fff001fed93 = t469;
    *(uint8_t*)0x7fff001fed92 = t470;
    *(uint8_t*)0x7fff001fed91 = t471;
    *(uint64_t*)0x7fff001fed90 = v4633;

    // 0x180a5d126: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t472;
    *(uint8_t*)0x7fff001fed8e = t473;
    *(uint8_t*)0x7fff001fed8d = t474;
    *(uint8_t*)0x7fff001fed8c = t475;
    *(uint8_t*)0x7fff001fed8b = t476;
    *(uint8_t*)0x7fff001fed8a = t477;
    *(uint8_t*)0x7fff001fed89 = t478;
    *(uint64_t*)0x7fff001fed88 = v4873;

    // 0x180a5d1f6: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x28;

    // 0x180a5d20d: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5123;

    // 0x180a5d25a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe12fd5b5a653508;

    // 0x180a5d265: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5233;

    // 0x180a5d271: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5248;

    // 0x180a5d301: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t479;
    *(uint8_t*)0x7fff001fede6 = t480;
    *(uint8_t*)0x7fff001fede5 = t481;
    *(uint8_t*)0x7fff001fede4 = t482;
    *(uint8_t*)0x7fff001fede3 = t483;
    *(uint8_t*)0x7fff001fede2 = t484;
    *(uint8_t*)0x7fff001fede1 = t485;
    *(uint64_t*)0x7fff001fede0 = v5426;

    // 0x180a5d336: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5311;

    // 0x180a5d348: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t486;
    *(uint8_t*)0x7fff001fedde = t487;
    *(uint8_t*)0x7fff001feddd = t488;
    *(uint8_t*)0x7fff001feddc = t489;
    *(uint8_t*)0x7fff001feddb = t490;
    *(uint8_t*)0x7fff001fedda = t491;
    *(uint8_t*)0x7fff001fedd9 = t492;
    *(uint64_t*)0x7fff001fedd8 = v5511;

    // 0x180a5d3ac: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t493;
    *(uint8_t*)0x7fff001fee26 = t494;
    *(uint8_t*)0x7fff001fee25 = t495;
    *(uint8_t*)0x7fff001fee24 = t496;
    *(uint8_t*)0x7fff001fee23 = t497;
    *(uint8_t*)0x7fff001fee22 = t498;
    *(uint8_t*)0x7fff001fee21 = t499;
    *(uint64_t*)0x7fff001fee20 = v5654;

    // 0x180a5d3f9: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t500;
    *(uint8_t*)0x7fff001fee0e = t501;
    *(uint8_t*)0x7fff001fee0d = t502;
    *(uint8_t*)0x7fff001fee0c = t503;
    *(uint8_t*)0x7fff001fee0b = t504;
    *(uint8_t*)0x7fff001fee0a = t505;
    *(uint8_t*)0x7fff001fee09 = t506;
    *(uint64_t*)0x7fff001fee08 = v5779;

    // 0x180a5d42c: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t507;
    *(uint8_t*)0x7fff001fedf6 = t508;
    *(uint8_t*)0x7fff001fedf5 = t509;
    *(uint8_t*)0x7fff001fedf4 = t510;
    *(uint8_t*)0x7fff001fedf3 = t511;
    *(uint8_t*)0x7fff001fedf2 = t512;
    *(uint8_t*)0x7fff001fedf1 = t513;
    *(uint64_t*)0x7fff001fedf0 = v5859;

    // 0x180a5d433: mov ecx, eax
    *(bytes<0>*)<sym> = t514;

    // 0x180a5d491: cmp rdi, rdx
    *(bytes<0>*)<sym> = t515;

    // 0x180a5d498: add r10d, r9d
    *(bytes<0>*)<sym> = t516;

    // 0x180a5d49e: cmp rsi, rcx
    *(bytes<0>*)<sym> = t517;

    // 0x180a5d4a1: adc r10d, r11d
    *(bytes<0>*)<sym> = t518;

    // 0x180a5d4a4: cmp rdx, rbx
    *(bytes<0>*)<sym> = t519;

    // 0x180a5d4a7: sbb r10d, eax
    *(bytes<0>*)<sym> = t520;

    // 0x180a5d535: cmp rdx, rdi
    *(bytes<0>*)<sym> = t521;

    // 0x180a5d538: adc eax, r9d
    *(bytes<0>*)<sym> = t522;

    // 0x180a5d53e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a5d55c: imul r9d, eax, 0x5ab3
    *(bytes<0>*)<sym> = t523;

    // 0x180a5d576: add edi, r9d
    *(bytes<0>*)<sym> = t524;

    // 0x180a5d58c: adc edx, edi
    *(bytes<0>*)<sym> = t525;

    // 0x180a5d5ab: shl edx, 0x17
    *(bytes<0>*)<sym> = t526;

    // 0x180a5d5b5: or ecx, edx
    *(bytes<0>*)<sym> = t527;

    // 0x180a5d5c1: and eax, 0x8d09a
    *(bytes<0>*)<sym> = t528;

    // 0x180a5d5c8: cmp rdi, r9
    *(bytes<0>*)<sym> = t529;

    // 0x180a5d5ce: or edx, eax
    *(bytes<0>*)<sym> = t530;

    // 0x180a5d5d0: cmp r9, r8
    *(bytes<0>*)<sym> = t531;

    // 0x180a5d5d3: adc ecx, 0
    *(bytes<0>*)<sym> = t532;

    // 0x180a5d5d6: sub ecx, edx
    *(bytes<0>*)<sym> = t533;

    // 0x180a5d5d8: add ecx, 0x44684d
    *(bytes<0>*)<sym> = t534;

    // 0x180a5d60f: mov qword ptr [rbx], r14
    *(uint8_t*)0x7fff001fee47 = t535;
    *(uint8_t*)0x7fff001fee46 = t536;
    *(uint8_t*)0x7fff001fee45 = t537;
    *(uint8_t*)0x7fff001fee44 = t538;
    *(uint8_t*)0x7fff001fee43 = t539;
    *(uint8_t*)0x7fff001fee42 = t540;
    *(uint8_t*)0x7fff001fee41 = t541;
    *(uint64_t*)0x7fff001fee40 = v6567;

    // 0x180a5d616: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t542;
    *(uint8_t*)0x7fff001fee4e = t543;
    *(uint8_t*)0x7fff001fee4d = t544;
    *(uint8_t*)0x7fff001fee4c = t545;
    *(uint8_t*)0x7fff001fee4b = t546;
    *(uint8_t*)0x7fff001fee4a = t547;
    *(uint8_t*)0x7fff001fee49 = t548;
    *(uint64_t*)0x7fff001fee48 = v6580;

    // 0x180a5d61a: mov qword ptr [rbx + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t549;
    *(uint8_t*)0x7fff001fee7e = t550;
    *(uint8_t*)0x7fff001fee7d = t551;
    *(uint8_t*)0x7fff001fee7c = t552;
    *(uint8_t*)0x7fff001fee7b = t553;
    *(uint8_t*)0x7fff001fee7a = t554;
    *(uint8_t*)0x7fff001fee79 = t555;
    *(uint64_t*)0x7fff001fee78 = v5544;

    // 0x180a5d622: mov qword ptr [rbx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t556;
    *(uint8_t*)0x7fff001feebe = t557;
    *(uint8_t*)0x7fff001feebd = t558;
    *(uint8_t*)0x7fff001feebc = t559;
    *(uint8_t*)0x7fff001feebb = t560;
    *(uint8_t*)0x7fff001feeba = t561;
    *(uint8_t*)0x7fff001feeb9 = t562;
    *(uint64_t*)0x7fff001feeb8 = v6604;

    // 0x180a5d62a: mov qword ptr [rbx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t563;
    *(uint8_t*)0x7fff001feec6 = t564;
    *(uint8_t*)0x7fff001feec5 = t565;
    *(uint8_t*)0x7fff001feec4 = t566;
    *(uint8_t*)0x7fff001feec3 = t567;
    *(uint8_t*)0x7fff001feec2 = t568;
    *(uint8_t*)0x7fff001feec1 = t569;
    *(uint64_t*)0x7fff001feec0 = v6617;

    // 0x180a5d635: mov qword ptr [rbx + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t570;
    *(uint8_t*)0x7fff001feee6 = t571;
    *(uint8_t*)0x7fff001feee5 = t572;
    *(uint8_t*)0x7fff001feee4 = t573;
    *(uint8_t*)0x7fff001feee3 = t574;
    *(uint8_t*)0x7fff001feee2 = t575;
    *(uint8_t*)0x7fff001feee1 = t576;
    *(uint64_t*)0x7fff001feee0 = v6630;

    // 0x180a5d63c: mov qword ptr [rbx + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t577;
    *(uint8_t*)0x7fff001fef7e = t578;
    *(uint8_t*)0x7fff001fef7d = t579;
    *(uint8_t*)0x7fff001fef7c = t580;
    *(uint8_t*)0x7fff001fef7b = t581;
    *(uint8_t*)0x7fff001fef7a = t582;
    *(uint8_t*)0x7fff001fef79 = t583;
    *(uint64_t*)0x7fff001fef78 = v6108;

    // 0x180a5d65e: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t584;
    *(uint8_t*)0x7fff001fefb6 = t585;
    *(uint8_t*)0x7fff001fefb5 = t586;
    *(uint8_t*)0x7fff001fefb4 = t587;
    *(uint8_t*)0x7fff001fefb3 = t588;
    *(uint8_t*)0x7fff001fefb2 = t589;
    *(uint8_t*)0x7fff001fefb1 = t590;
    *(uint64_t*)0x7fff001fefb0 = v6693;

    // 0x180a5d677: mov qword ptr [rbx + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t591;
    *(uint8_t*)0x7fff001fefbe = t592;
    *(uint8_t*)0x7fff001fefbd = t593;
    *(uint8_t*)0x7fff001fefbc = t594;
    *(uint8_t*)0x7fff001fefbb = t595;
    *(uint8_t*)0x7fff001fefba = t596;
    *(uint8_t*)0x7fff001fefb9 = t597;
    *(uint64_t*)0x7fff001fefb8 = v6728;

    // 0x180a5d6e3: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t598;
    *(uint8_t*)0x7fff001fefde = t599;
    *(uint8_t*)0x7fff001fefdd = t600;
    *(uint8_t*)0x7fff001fefdc = t601;
    *(uint8_t*)0x7fff001fefdb = t602;
    *(uint8_t*)0x7fff001fefda = t603;
    *(uint8_t*)0x7fff001fefd9 = t604;
    *(uint64_t*)0x7fff001fefd8 = v6842;

    // 0x180a5d702: mov qword ptr [rbx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t605;
    *(uint8_t*)0x7fff001fefe6 = t606;
    *(uint8_t*)0x7fff001fefe5 = t607;
    *(uint8_t*)0x7fff001fefe4 = t608;
    *(uint8_t*)0x7fff001fefe3 = t609;
    *(uint8_t*)0x7fff001fefe2 = t610;
    *(uint8_t*)0x7fff001fefe1 = t611;
    *(uint64_t*)0x7fff001fefe0 = v6873;

    // 0x1803c6d6e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x6d;
    *(uint64_t*)0x7fff001fee38 = 0x1803c6d73;

    // 0x1803c6d7b: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x6d;
    *(uint64_t*)0x7fff001feff8 = 0x1803c6d80;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t612;
    *(uint8_t*)0x7fff001feff6 = t613;
    *(uint8_t*)0x7fff001feff5 = t614;
    *(uint8_t*)0x7fff001feff4 = t615;
    *(uint8_t*)0x7fff001feff3 = t616;
    *(uint8_t*)0x7fff001feff2 = t617;
    *(uint8_t*)0x7fff001feff1 = t618;
    *(uint64_t*)0x7fff001feff0 = v7146;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t619;
    *(uint8_t*)0x7fff001fefee = t620;
    *(uint8_t*)0x7fff001fefed = t621;
    *(uint8_t*)0x7fff001fefec = t622;
    *(uint8_t*)0x7fff001fefeb = t623;
    *(uint8_t*)0x7fff001fefea = t624;
    *(uint8_t*)0x7fff001fefe9 = t625;
    *(uint64_t*)0x7fff001fefe8 = v7104;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t626;
    *(uint8_t*)0x7fff001fefe6 = t627;
    *(uint8_t*)0x7fff001fefe5 = t628;
    *(uint8_t*)0x7fff001fefe4 = t629;
    *(uint8_t*)0x7fff001fefe3 = t630;
    *(uint8_t*)0x7fff001fefe2 = t631;
    *(uint8_t*)0x7fff001fefe1 = t632;
    *(uint64_t*)0x7fff001fefe0 = v7138;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t633;
```
