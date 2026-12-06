# Devirtualized pseudocode — chain bdll_1803e74d5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e74d5` |
| seed | `0x3cc88ca084c46803` |
| insns_emulated | `3514` |
| expected_insns | `847` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x88d09aa8cda735df` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 792 |
| raw mem_writes | 6391 |
| stmts after lifting | 2057 |
| constant-only writes before fold | 942 |
| constant-only writes after fold  | 942 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 439 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x88d09aa8cda72185
   rcx = 0x0
   rdx = 0x600000000400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x88d09aa8cda735e1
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
  t112 = (v4912 ^ v4910)
  t113 = (v4914 * v4910)
  t114 = (v4925 >> 0x3c)
  t115 = (v4934 >> 0x20)
  t116 = (v4936 >> (zext<64>(extract<7:0>(v4927)) & 0x3f))
  t117 = (v4952 ^ v4950)
  t118 = (v4954 * v4950)
  t119 = (v4965 >> 0x3c)
  t120 = (v4974 >> 0x20)
  t121 = (v4976 >> (zext<64>(extract<7:0>(v4967)) & 0x3f))
  t122 = (v4943 ^ v4921)
  t123 = (v4990 * v4910)
  t124 = (v4983 ^ v4961)
  t125 = (v5001 * v4950)
  t126 = (v5008 ^ v4997)
  t127 = (v5019 ^ v5012)
  t128 = (v5030 ^ v5028)
  t129 = (v5032 * v5028)
  t130 = (v5043 >> 0x3c)
  t131 = (v5052 >> 0x20)
  t132 = (v5054 >> (zext<64>(extract<7:0>(v5045)) & 0x3f))
  t133 = (v5061 ^ v5039)
  t134 = (v5068 * v5028)
  t135 = (v5075 ^ v4997)
  t136 = (v5086 ^ v5079)
  t137 = (v5088 | v5021)
  t138 = concat(0x78ba7c, ((v5145 == 1) ? 0x1 : 0x0))
  t139 = (v5151 ^ v5149)
  t140 = (v5153 * v5149)
  t141 = (v5164 >> 0x3c)
  t142 = (v5173 >> 0x20)
  t143 = (v5175 >> (zext<64>(extract<7:0>(v5166)) & 0x3f))
  t144 = (v5182 ^ v5160)
  t145 = (v5196 * v5149)
  t146 = (v5203 ^ v4997)
  t147 = concat(0x0, ((v5229 == 1) ? 0x1 : 0x0))
  t148 = (v5271 ^ v5269)
  t149 = (v5273 * v5269)
  t150 = (v5284 >> 0x3c)
  t151 = (v5293 >> 0x20)
  t152 = (v5295 >> (zext<64>(extract<7:0>(v5286)) & 0x3f))
  t153 = (v5302 ^ v5280)
  t154 = (v5318 * v5269)
  t155 = (v5325 ^ v4997)
  t156 = (v5336 - v4611)
  t157 = (v5338 - v4633)
  t158 = (v5370 + v5362)
  t159 = (v4074 + v4276)
  t160 = (v5380 + v4317)
  t161 = (v5388 + v4873)
  t162 = (v5412 + v5404)
  t163 = (v5456 ^ v3717)
  t164 = (v5471 - v5473)
  t165 = (v5464 - v5530)
  t166 = (v5554 - v5552)
  t167 = concat(extract<63:8>(v5530), 0x0)
  t168 = concat(extract<63:8>(v5530), 0x3e)
  t169 = (v5556 * v5582)
  t170 = (v5589 + v5552)
  t171 = (v5610 - v5593)
  t172 = (v5624 - v5593)
  t173 = (v5593 + v5620)
  t174 = (v5626 - v5620)
  t175 = (v5675 - v5673)
  t176 = (v5685 * v5677)
  t177 = (v5673 + v5687)
  t178 = (v5699 - v5691)
  t179 = (v5263 - v5691)
  t180 = (v5691 + v5709)
  t181 = (v5713 - v5709)
  t182 = (v5709 + v5687)
  t183 = (v5745 - v5737)
  t184 = (v5603 | v5582)
  t185 = (v5798 * v5809)
  t186 = (v5831 - v5817)
  t187 = zext<?>(v5880)
  t188 = zext<?>(v5883)
  t189 = (v5884 + v5884)
  t190 = (v4906 + v5552)
  t191 = (v5899 - v5891)
  t192 = (v5913 & v5911)
  t193 = (v5901 & v5911)
  t194 = (v5931 & v5911)
  t195 = (v5940 & v5911)
  t196 = (v5903 + v5929)
  t197 = (v5949 & v5911)
  t198 = (v4906 >> 0x20)
  t199 = (v5878 >> 0x20)
  t200 = zext<?>(v5984)
  t201 = (v5975 >> 0x21)
  t202 = (v5957 >> 0x21)
  t203 = (v5966 >> 0x21)
  t204 = concat(0x0, (((~(v6022) & ~(v6026)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v6030)
  t206 = zext<?>(v6039)
  t207 = zext<?>(v6056)
  t208 = zext<?>(v6073)
  t209 = (v6074 << 0x21)
  t210 = (v5959 - v6089)
  t211 = (v6091 + v6082)
  t212 = (v6222 & v6220)
  t213 = (v6210 & v6220)
  t214 = (v6199 >> 0x29)
  t215 = zext<?>(v6269)
  t216 = (v6212 & v6220)
  t217 = (v6293 << 0x29)
  t218 = (v6301 | v6278)
  t219 = (v6315 & v6308)
  t220 = (v6308 >> 0x28)
  t221 = zext<?>(v6331)
  t222 = (v6324 * v6336)
  t223 = extract<127:64>((zext<?>(v6324) * 0x4bcdd70000000000))
  t224 = zext<?>(v6347)
  t225 = (v6358 * v6356)
  t226 = extract<127:64>((zext<?>(v6358) * 0x16ece65ab34bcdd7))
  t227 = (v6360 + v6343)
  t228 = zext<?>(v6373)
  t229 = (v6384 & v6382)
  t230 = (v6386 + v6386)
  t231 = (v6365 + v6382)
  t232 = (v6401 - v6393)
  t233 = zext<?>(v6413)
  t234 = (v6421 >> 0x29)
  t235 = zext<?>(v6430)
  t236 = (v6403 & v6220)
  t237 = (v6405 & v6220)
  t238 = (v6365 >> 0x28)
  t239 = zext<?>(v6459)
  t240 = concat(0x0, (((~(v6476) & ~(v6480)) == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v6484)
  t242 = zext<?>(v6500)
  t243 = zext<?>(v6509)
  t244 = zext<?>(v6518)
  t245 = (v6519 << 0x29)
  t246 = (v6527 | v6445)
  t247 = concat(extract<63:8>(v6485), 0x0)
  t248 = concat(extract<63:8>(v6445), 0x3e)
  t249 = concat(extract<63:8>(v6633), 0x1)
  t250 = concat(extract<63:8>(v6633), 0x0)
  t251 = -(v6534)
  t252 = (v6717 - v6715)
  t253 = (v6771 + v4258)
  t254 = (v6779 * v6787)
  t255 = (v6761 - v6789)
  t256 = (v6803 + v6801)
  t257 = (v6805 + v5329)
  t258 = (v6789 + v6752)
  t259 = (v6829 + v6821)
  t260 = (v6868 + v4276)
  t261 = (v6911 * v6787)
  t262 = (v6905 - v6919)
  t263 = (v6931 + v6923)
  t264 = (v6923 - v6941)
  t265 = (v6953 + v6945)
  t266 = (v6975 + v6967)
  t267 = (v6999 + v6997)
  t268 = (v7013 + v6919)
  t269 = (v7021 + v6941)
  t270 = (v7061 + v7053)
  t271 = (v7063 + v6570)
  t272 = extract<63:56>(v2059)
  t273 = extract<55:48>(v2059)
  t274 = extract<47:40>(v2059)
  t275 = extract<39:32>(v2059)
  t276 = extract<31:24>(v2059)
  t277 = extract<23:16>(v2059)
  t278 = extract<15:8>(v2059)
  t279 = extract<63:56>(v2050)
  t280 = extract<55:48>(v2050)
  t281 = extract<47:40>(v2050)
  t282 = extract<39:32>(v2050)
  t283 = extract<31:24>(v2050)
  t284 = extract<23:16>(v2050)
  t285 = extract<15:8>(v2050)
  t286 = extract<63:56>(v2056)
  t287 = extract<55:48>(v2056)
  t288 = extract<47:40>(v2056)
  t289 = extract<39:32>(v2056)
  t290 = extract<31:24>(v2056)
  t291 = extract<23:16>(v2056)
  t292 = extract<15:8>(v2056)
  t293 = extract<63:56>(v2048)
  t294 = extract<55:48>(v2048)
  t295 = extract<47:40>(v2048)
  t296 = extract<39:32>(v2048)
  t297 = extract<31:24>(v2048)
  t298 = extract<23:16>(v2048)
  t299 = extract<15:8>(v2048)
  t300 = extract<63:56>(v2049)
  t301 = extract<55:48>(v2049)
  t302 = extract<47:40>(v2049)
  t303 = extract<39:32>(v2049)
  t304 = extract<31:24>(v2049)
  t305 = extract<23:16>(v2049)
  t306 = extract<15:8>(v2049)
  t307 = extract<63:56>(v2055)
  t308 = extract<55:48>(v2055)
  t309 = extract<47:40>(v2055)
  t310 = extract<39:32>(v2055)
  t311 = extract<31:24>(v2055)
  t312 = extract<23:16>(v2055)
  t313 = extract<15:8>(v2055)
  t314 = extract<63:56>(v2054)
  t315 = extract<55:48>(v2054)
  t316 = extract<47:40>(v2054)
  t317 = extract<39:32>(v2054)
  t318 = extract<31:24>(v2054)
  t319 = extract<23:16>(v2054)
  t320 = extract<15:8>(v2054)
  t321 = extract<63:56>(v2051)
  t322 = extract<55:48>(v2051)
  t323 = extract<47:40>(v2051)
  t324 = extract<39:32>(v2051)
  t325 = extract<31:24>(v2051)
  t326 = extract<23:16>(v2051)
  t327 = extract<15:8>(v2051)
  t328 = extract<63:56>(v2247)
  t329 = extract<55:48>(v2247)
  t330 = extract<47:40>(v2247)
  t331 = extract<39:32>(v2247)
  t332 = extract<31:24>(v2247)
  t333 = extract<23:16>(v2247)
  t334 = extract<15:8>(v2247)
  t335 = extract<63:56>(v2058)
  t336 = extract<55:48>(v2058)
  t337 = extract<47:40>(v2058)
  t338 = extract<39:32>(v2058)
  t339 = extract<31:24>(v2058)
  t340 = extract<23:16>(v2058)
  t341 = extract<15:8>(v2058)
  t342 = extract<63:56>(v2053)
  t343 = extract<55:48>(v2053)
  t344 = extract<47:40>(v2053)
  t345 = extract<39:32>(v2053)
  t346 = extract<31:24>(v2053)
  t347 = extract<23:16>(v2053)
  t348 = extract<15:8>(v2053)
  t349 = extract<63:56>(v2057)
  t350 = extract<55:48>(v2057)
  t351 = extract<47:40>(v2057)
  t352 = extract<39:32>(v2057)
  t353 = extract<31:24>(v2057)
  t354 = extract<23:16>(v2057)
  t355 = extract<15:8>(v2057)
  t356 = extract<63:56>(v2805)
  t357 = extract<55:48>(v2805)
  t358 = extract<47:40>(v2805)
  t359 = extract<39:32>(v2805)
  t360 = extract<31:24>(v2805)
  t361 = extract<23:16>(v2805)
  t362 = extract<15:8>(v2805)
  t363 = extract<63:56>(v3012)
  t364 = extract<55:48>(v3012)
  t365 = extract<47:40>(v3012)
  t366 = extract<39:32>(v3012)
  t367 = extract<31:24>(v3012)
  t368 = extract<23:16>(v3012)
  t369 = extract<15:8>(v3012)
  t370 = extract<63:56>(v3257)
  t371 = extract<55:48>(v3257)
  t372 = extract<47:40>(v3257)
  t373 = extract<39:32>(v3257)
  t374 = extract<31:24>(v3257)
  t375 = extract<23:16>(v3257)
  t376 = extract<15:8>(v3257)
  t377 = (v3576 - v3583)
  t378 = extract<63:56>(v3626)
  t379 = extract<55:48>(v3626)
  t380 = extract<47:40>(v3626)
  t381 = extract<39:32>(v3626)
  t382 = extract<31:24>(v3626)
  t383 = extract<23:16>(v3626)
  t384 = extract<15:8>(v3626)
  t385 = extract<63:56>(v3639)
  t386 = extract<55:48>(v3639)
  t387 = extract<47:40>(v3639)
  t388 = extract<39:32>(v3639)
  t389 = extract<31:24>(v3639)
  t390 = extract<23:16>(v3639)
  t391 = extract<15:8>(v3639)
  t392 = extract<63:56>(v3652)
  t393 = extract<55:48>(v3652)
  t394 = extract<47:40>(v3652)
  t395 = extract<39:32>(v3652)
  t396 = extract<31:24>(v3652)
  t397 = extract<23:16>(v3652)
  t398 = extract<15:8>(v3652)
  t399 = extract<63:56>(v3665)
  t400 = extract<55:48>(v3665)
  t401 = extract<47:40>(v3665)
  t402 = extract<39:32>(v3665)
  t403 = extract<31:24>(v3665)
  t404 = extract<23:16>(v3665)
  t405 = extract<15:8>(v3665)
  t406 = extract<63:56>(v3678)
  t407 = extract<55:48>(v3678)
  t408 = extract<47:40>(v3678)
  t409 = extract<39:32>(v3678)
  t410 = extract<31:24>(v3678)
  t411 = extract<23:16>(v3678)
  t412 = extract<15:8>(v3678)
  t413 = extract<63:56>(v3691)
  t414 = extract<55:48>(v3691)
  t415 = extract<47:40>(v3691)
  t416 = extract<39:32>(v3691)
  t417 = extract<31:24>(v3691)
  t418 = extract<23:16>(v3691)
  t419 = extract<15:8>(v3691)
  t420 = extract<63:56>(v3719)
  t421 = extract<55:48>(v3719)
  t422 = extract<47:40>(v3719)
  t423 = extract<39:32>(v3719)
  t424 = extract<31:24>(v3719)
  t425 = extract<23:16>(v3719)
  t426 = extract<15:8>(v3719)
  t427 = extract<63:56>(v3745)
  t428 = extract<55:48>(v3745)
  t429 = extract<47:40>(v3745)
  t430 = extract<39:32>(v3745)
  t431 = extract<31:24>(v3745)
  t432 = extract<23:16>(v3745)
  t433 = extract<15:8>(v3745)
  t434 = (extract<31:0>(v3771) & extract<31:0>(v3525))
  t435 = extract<63:56>(v3717)
  t436 = extract<55:48>(v3717)
  t437 = extract<47:40>(v3717)
  t438 = extract<39:32>(v3717)
  t439 = extract<31:24>(v3717)
  t440 = extract<23:16>(v3717)
  t441 = extract<15:8>(v3717)
  t442 = (v4158 - v4165)
  t443 = (0x1 & ((v4083 == 1) ? 0x1 : 0x0))
  t444 = zext<?>(v4224)
  t445 = (extract<31:0>(v4184) & v4225)
  t446 = extract<63:56>(v4229)
  t447 = extract<55:48>(v4229)
  t448 = extract<47:40>(v4229)
  t449 = extract<39:32>(v4229)
  t450 = extract<31:24>(v4228)
  t451 = extract<23:16>(v4228)
  t452 = extract<15:8>(v4228)
  t453 = extract<63:56>(v4258)
  t454 = extract<55:48>(v4258)
  t455 = extract<47:40>(v4258)
  t456 = extract<39:32>(v4258)
  t457 = extract<31:24>(v4258)
  t458 = extract<23:16>(v4258)
  t459 = extract<15:8>(v4258)
  t460 = extract<63:56>(v4276)
  t461 = extract<55:48>(v4276)
  t462 = extract<47:40>(v4276)
  t463 = extract<39:32>(v4276)
  t464 = extract<31:24>(v4276)
  t465 = extract<23:16>(v4276)
  t466 = extract<15:8>(v4276)
  t467 = extract<63:56>(v4317)
  t468 = extract<55:48>(v4317)
  t469 = extract<47:40>(v4317)
  t470 = extract<39:32>(v4317)
  t471 = extract<31:24>(v4317)
  t472 = extract<23:16>(v4317)
  t473 = extract<15:8>(v4317)
  t474 = extract<63:56>(v4686)
  t475 = extract<55:48>(v4686)
  t476 = extract<47:40>(v4686)
  t477 = extract<39:32>(v4686)
  t478 = extract<31:24>(v4686)
  t479 = extract<23:16>(v4686)
  t480 = extract<15:8>(v4686)
  t481 = extract<63:56>(v4633)
  t482 = extract<55:48>(v4633)
  t483 = extract<47:40>(v4633)
  t484 = extract<39:32>(v4633)
  t485 = extract<31:24>(v4633)
  t486 = extract<23:16>(v4633)
  t487 = extract<15:8>(v4633)
  t488 = extract<63:56>(v4873)
  t489 = extract<55:48>(v4873)
  t490 = extract<47:40>(v4873)
  t491 = extract<39:32>(v4873)
  t492 = extract<31:24>(v4873)
  t493 = extract<23:16>(v4873)
  t494 = extract<15:8>(v4873)
  t495 = (v5207 - v5214)
  t496 = extract<63:56>(v5233)
  t497 = extract<55:48>(v5233)
  t498 = extract<47:40>(v5233)
  t499 = extract<39:32>(v5233)
  t500 = extract<31:24>(v5233)
  t501 = extract<23:16>(v5233)
  t502 = extract<15:8>(v5233)
  t503 = extract<63:56>(v5248)
  t504 = extract<55:48>(v5248)
  t505 = extract<47:40>(v5248)
  t506 = extract<39:32>(v5248)
  t507 = extract<31:24>(v5248)
  t508 = extract<23:16>(v5248)
  t509 = extract<15:8>(v5248)
  t510 = extract<63:56>(v5426)
  t511 = extract<55:48>(v5426)
  t512 = extract<47:40>(v5426)
  t513 = extract<39:32>(v5426)
  t514 = extract<31:24>(v5426)
  t515 = extract<23:16>(v5426)
  t516 = extract<15:8>(v5426)
  t517 = extract<63:56>(v5511)
  t518 = extract<55:48>(v5511)
  t519 = extract<47:40>(v5511)
  t520 = extract<39:32>(v5511)
  t521 = extract<31:24>(v5511)
  t522 = extract<23:16>(v5511)
  t523 = extract<15:8>(v5511)
  t524 = extract<63:56>(v5654)
  t525 = extract<55:48>(v5654)
  t526 = extract<47:40>(v5654)
  t527 = extract<39:32>(v5654)
  t528 = extract<31:24>(v5654)
  t529 = extract<23:16>(v5654)
  t530 = extract<15:8>(v5654)
  t531 = extract<63:56>(v5779)
  t532 = extract<55:48>(v5779)
  t533 = extract<47:40>(v5779)
  t534 = extract<39:32>(v5779)
  t535 = extract<31:24>(v5779)
  t536 = extract<23:16>(v5779)
  t537 = extract<15:8>(v5779)
  t538 = extract<63:56>(v5859)
  t539 = extract<55:48>(v5859)
  t540 = extract<47:40>(v5859)
  t541 = extract<39:32>(v5859)
  t542 = extract<31:24>(v5859)
  t543 = extract<23:16>(v5859)
  t544 = extract<15:8>(v5859)
  t545 = extract<31:0>(v5878)
  t546 = (v5880 & extract<31:0>(v4906))
  t547 = (extract<31:0>(v5977) & extract<31:0>(v5968))
  t548 = (v5915 - v5922)
  t549 = (extract<31:0>(v5999) + extract<31:0>(v5992))
  t550 = (v6030 + extract<31:0>(v6006))
  t551 = (v5959 - v5933)
  t552 = ((v6039 + extract<31:0>(v6028)) + zext<?>(v6050))
  t553 = (v5922 - v5942)
  t554 = (v6056 - (v5984 + zext<?>(v6067)))
  t555 = (v6231 - v6224)
  t556 = (extract<31:0>(v6238) + zext<?>(v6263))
  t557 = (extract<31:0>(v6324) * 0x5ab3)
  t558 = (extract<95:64>((zext<?>(v6324) * 0x4bcdd70000000000)) + v6331)
  t559 = ((extract<95:64>((zext<?>(v6358) * 0x16ece65ab34bcdd7)) + v6347) + zext<?>(v6367))
  t560 = (v6373 << 0x17)
  t561 = (extract<31:0>(v6423) | v6413)
  t562 = (extract<31:0>(v6452) & 0x8d09a)
  t563 = (v6445 - v6438)
  t564 = (extract<31:0>(v6482) | v6459)
  t565 = (v6438 - v6382)
  t566 = (v6430 + zext<?>(v6494))
  t567 = (v6500 - v6484)
  t568 = (v6509 + 0x44684d)
  t569 = extract<63:56>(v6570)
  t570 = extract<55:48>(v6570)
  t571 = extract<47:40>(v6570)
  t572 = extract<39:32>(v6570)
  t573 = extract<31:24>(v6570)
  t574 = extract<23:16>(v6570)
  t575 = extract<15:8>(v6570)
  t576 = extract<63:56>(v6583)
  t577 = extract<55:48>(v6583)
  t578 = extract<47:40>(v6583)
  t579 = extract<39:32>(v6583)
  t580 = extract<31:24>(v6583)
  t581 = extract<23:16>(v6583)
  t582 = extract<15:8>(v6583)
  t583 = extract<63:56>(v5544)
  t584 = extract<55:48>(v5544)
  t585 = extract<47:40>(v5544)
  t586 = extract<39:32>(v5544)
  t587 = extract<31:24>(v5544)
  t588 = extract<23:16>(v5544)
  t589 = extract<15:8>(v5544)
  t590 = extract<63:56>(v6607)
  t591 = extract<55:48>(v6607)
  t592 = extract<47:40>(v6607)
  t593 = extract<39:32>(v6607)
  t594 = extract<31:24>(v6607)
  t595 = extract<23:16>(v6607)
  t596 = extract<15:8>(v6607)
  t597 = extract<63:56>(v6620)
  t598 = extract<55:48>(v6620)
  t599 = extract<47:40>(v6620)
  t600 = extract<39:32>(v6620)
  t601 = extract<31:24>(v6620)
  t602 = extract<23:16>(v6620)
  t603 = extract<15:8>(v6620)
  t604 = extract<63:56>(v6633)
  t605 = extract<55:48>(v6633)
  t606 = extract<47:40>(v6633)
  t607 = extract<39:32>(v6633)
  t608 = extract<31:24>(v6633)
  t609 = extract<23:16>(v6633)
  t610 = extract<15:8>(v6633)
  t611 = extract<63:56>(v6111)
  t612 = extract<55:48>(v6111)
  t613 = extract<47:40>(v6111)
  t614 = extract<39:32>(v6111)
  t615 = extract<31:24>(v6111)
  t616 = extract<23:16>(v6111)
  t617 = extract<15:8>(v6111)
  t618 = extract<63:56>(v6696)
  t619 = extract<55:48>(v6696)
  t620 = extract<47:40>(v6696)
  t621 = extract<39:32>(v6696)
  t622 = extract<31:24>(v6696)
  t623 = extract<23:16>(v6696)
  t624 = extract<15:8>(v6696)
  t625 = extract<63:56>(v6731)
  t626 = extract<55:48>(v6731)
  t627 = extract<47:40>(v6731)
  t628 = extract<39:32>(v6731)
  t629 = extract<31:24>(v6731)
  t630 = extract<23:16>(v6731)
  t631 = extract<15:8>(v6731)
  t632 = extract<63:56>(v6845)
  t633 = extract<55:48>(v6845)
  t634 = extract<47:40>(v6845)
  t635 = extract<39:32>(v6845)
  t636 = extract<31:24>(v6845)
  t637 = extract<23:16>(v6845)
  t638 = extract<15:8>(v6845)
  t639 = extract<63:56>(v6876)
  t640 = extract<55:48>(v6876)
  t641 = extract<47:40>(v6876)
  t642 = extract<39:32>(v6876)
  t643 = extract<31:24>(v6876)
  t644 = extract<23:16>(v6876)
  t645 = extract<15:8>(v6876)
  t646 = extract<7:0>(v7161)
  t647 = (0x2 * extract<7:0>(v7161))
  t648 = (0x3 * extract<7:0>(v7161))
  t649 = (0x4 * extract<7:0>(v7161))
  t650 = (0x5 * extract<7:0>(v7161))
  t651 = (0x6 * extract<7:0>(v7161))
  t652 = (0x7 * extract<7:0>(v7161))
  t653 = (0x8 * extract<7:0>(v7161))
  t654 = (0x9 * extract<7:0>(v7161))
  t655 = (0xa * extract<7:0>(v7161))
  t656 = (0xb * extract<7:0>(v7161))
  t657 = (0xc * extract<7:0>(v7161))
  t658 = (0xd * extract<7:0>(v7161))
  t659 = (0xe * extract<7:0>(v7161))
  t660 = (0xf * extract<7:0>(v7161))
  t661 = (0x10 * extract<7:0>(v7161))
  t662 = (0x11 * extract<7:0>(v7161))
  t663 = (0x12 * extract<7:0>(v7161))
  t664 = (0x13 * extract<7:0>(v7161))
  t665 = (0x14 * extract<7:0>(v7161))
  t666 = (0x15 * extract<7:0>(v7161))
  t667 = (0x16 * extract<7:0>(v7161))
  t668 = (0x17 * extract<7:0>(v7161))
  t669 = (0x18 * extract<7:0>(v7161))
  t670 = (0x19 * extract<7:0>(v7161))
  t671 = (0x1a * extract<7:0>(v7161))
  t672 = (0x1b * extract<7:0>(v7161))
  t673 = (0x1c * extract<7:0>(v7161))
  t674 = (0x1d * extract<7:0>(v7161))
  t675 = (0x1e * extract<7:0>(v7161))
  t676 = (0x1f * extract<7:0>(v7161))
  t677 = (0x20 * extract<7:0>(v7161))
  t678 = (0x21 * extract<7:0>(v7161))
  t679 = (0x22 * extract<7:0>(v7161))
  t680 = (0x23 * extract<7:0>(v7161))
  t681 = (0x24 * extract<7:0>(v7161))
  t682 = (0x25 * extract<7:0>(v7161))
  t683 = (0x26 * extract<7:0>(v7161))
  t684 = (0x27 * extract<7:0>(v7161))
  t685 = (0x28 * extract<7:0>(v7161))
  t686 = (0x29 * extract<7:0>(v7161))
  t687 = (0x2a * extract<7:0>(v7161))
  t688 = (0x2b * extract<7:0>(v7161))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814a84b9: mov rax, qword ptr [r12]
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

    // 0x180a5cc6b: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2898;

    // 0x180a5cc76: mov r13, qword ptr [rbp - 0x20]
    r13 = v2966;

    // 0x180a5cc7e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3012;

    // 0x180a5cc92: mov rax, qword ptr [rbp - 0x30]
    rax = v3098;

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

    // 0x180a5d141: mov r14, qword ptr [rax + r10]
    r14 = v4686;

    // 0x180a5d145: mov rsi, r10
    rsi = v4688;

    // 0x180a5d152: mov rbx, r14
    rbx = v4906;

    // 0x180a5d155: xor rbx, rdx
    rbx = t112;

    // 0x180a5d158: imul rbx, rdx
    rbx = t113;

    // 0x180a5d15c: mov rcx, rbx
    rcx = v4921;

    // 0x180a5d15f: shr rcx, 0x3c
    rcx = t114;

    // 0x180a5d163: mov rax, rbx
    rax = v4921;

    // 0x180a5d166: shr rax, 0x20
    rax = t115;

    // 0x180a5d16a: shr rax, cl
    rax = t116;

    // 0x180a5d177: mov r10, r14
    r10 = v4906;

    // 0x180a5d17a: xor r10, r15
    r10 = t117;

    // 0x180a5d17d: imul r10, r15
    r10 = t118;

    // 0x180a5d181: mov rcx, r10
    rcx = v4961;

    // 0x180a5d184: shr rcx, 0x3c
    rcx = t119;

    // 0x180a5d188: mov r9, r10
    r9 = v4961;

    // 0x180a5d18b: shr r9, 0x20
    r9 = t120;

    // 0x180a5d18f: shr r9, cl
    r9 = t121;

    // 0x180a5d192: xor rax, rbx
    rax = t122;

    // 0x180a5d195: imul rax, rdx
    rax = t123;

    // 0x180a5d199: xor r9, r10
    r9 = t124;

    // 0x180a5d19c: imul r9, r15
    r9 = t125;

    // 0x180a5d1a0: xor r9, rax
    r9 = t126;

    // 0x180a5d1ad: xor rdx, r9
    rdx = t127;

    // 0x180a5d1ba: mov r10, r14
    r10 = v4906;

    // 0x180a5d1bd: xor r10, r9
    r10 = t128;

    // 0x180a5d1c0: imul r10, r9
    r10 = t129;

    // 0x180a5d1c4: mov rcx, r10
    rcx = v5039;

    // 0x180a5d1c7: shr rcx, 0x3c
    rcx = t130;

    // 0x180a5d1cb: mov rbx, r10
    rbx = v5039;

    // 0x180a5d1ce: shr rbx, 0x20
    rbx = t131;

    // 0x180a5d1d2: shr rbx, cl
    rbx = t132;

    // 0x180a5d1d5: xor rbx, r10
    rbx = t133;

    // 0x180a5d1d8: imul rbx, r9
    rbx = t134;

    // 0x180a5d1dc: xor rbx, rax
    rbx = t135;

    // 0x180a5d1e9: xor rcx, rbx
    rcx = t136;

    // 0x180a5d1ec: mov r9, qword ptr [rbp - 0x70]
    r9 = v2818;

    // 0x180a5d1fc: mov r15, r9
    r15 = v5095;

    // 0x180a5d1ff: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2837;

    // 0x180a5d215: or rcx, rdx
    rcx = t137;

    // 0x180a5d218: sete bl
    rbx = t138;

    // 0x180a5d225: mov r9, r14
    r9 = v4906;

    // 0x180a5d228: xor r9, rdx
    r9 = t139;

    // 0x180a5d22b: imul r9, rdx
    r9 = t140;

    // 0x180a5d22f: mov rcx, r9
    rcx = v5160;

    // 0x180a5d232: shr rcx, 0x3c
    rcx = t141;

    // 0x180a5d236: mov r10, r9
    r10 = v5160;

    // 0x180a5d239: shr r10, 0x20
    r10 = t142;

    // 0x180a5d23d: shr r10, cl
    r10 = t143;

    // 0x180a5d243: xor r10, r9
    r10 = t144;

    // 0x180a5d246: imul r10, rdx
    r10 = t145;

    // 0x180a5d24a: xor r10, rax
    r10 = t146;

    // 0x180a5d25d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3464;

    // 0x180a5d261: mov rdx, qword ptr [rdx + rsi]
    rdx = v4686;

    // 0x180a5d269: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3481;

    // 0x180a5d26d: mov rdx, qword ptr [rdx + rsi]
    rdx = v4686;

    // 0x180a5d275: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3496;

    // 0x180a5d279: mov rdx, qword ptr [rdx + rsi]
    rdx = v4686;

    // 0x180a5d27d: sete r9b
    r9 = t147;

    // 0x180a5d281: mov rsi, r9
    rsi = v5265;

    // 0x180a5d28e: mov r9, r14
    r9 = v4906;

    // 0x180a5d291: xor r9, r10
    r9 = t148;

    // 0x180a5d294: imul r9, r10
    r9 = t149;

    // 0x180a5d298: mov rcx, r9
    rcx = v5280;

    // 0x180a5d29b: shr rcx, 0x3c
    rcx = t150;

    // 0x180a5d29f: mov r13, r9
    r13 = v5280;

    // 0x180a5d2a2: shr r13, 0x20
    r13 = t151;

    // 0x180a5d2a6: shr r13, cl
    r13 = t152;

    // 0x180a5d2ae: xor r13, r9
    r13 = t153;

    // 0x180a5d2b1: imul r13, r10
    r13 = t154;

    // 0x180a5d2b5: xor r13, rax
    r13 = t155;

    // 0x180a5d2b8: mov rax, r13
    rax = v5329;

    // 0x180a5d2bb: sub rax, r12
    rax = t156;

    // 0x180a5d2be: sub rax, qword ptr [rbp - 0xa0]
    rax = t157;

    // 0x180a5d2c5: sub rax, r11
    rax = v5346;

    // 0x180a5d2c8: sub rax, rdi
    rax = v5354;

    // 0x180a5d2d5: add rcx, rax
    rcx = t158;

    // 0x180a5d2d8: add r8, qword ptr [rbp - 0x38]
    r8 = t159;

    // 0x180a5d2dc: add r8, qword ptr [rbp - 0xb0]
    r8 = t160;

    // 0x180a5d2e3: add r8, qword ptr [rbp - 0xa8]
    r8 = t161;

    // 0x180a5d2ea: add r8, rdi
    r8 = v5396;

    // 0x180a5d2f7: add rax, r8
    rax = t162;

    // 0x180a5d2fe: add rax, rcx
    rax = v5414;

    // 0x180a5d31f: xor r15, qword ptr [rbp - 0xb8]
    r15 = t163;

    // 0x180a5d326: mov rcx, r15
    rcx = v5464;

    // 0x180a5d329: mov rax, qword ptr [rbp - 0x58]
    rax = v3626;

    // 0x180a5d32d: sub rcx, rax
    rcx = t164;

    // 0x180a5d330: mov r12, rsi
    r12 = v5311;

    // 0x180a5d333: mov r11, rsi
    r11 = v5311;

    // 0x180a5d33a: mov r9, qword ptr [rbp - 0x68]
    r9 = v5123;

    // 0x180a5d33e: or r12, r9
    r12 = v5498;

    // 0x180a5d345: add rcx, rax
    rcx = v5473;

    // 0x180a5d34c: mov rax, qword ptr [rbp - 0xd0]
    rax = v3639;

    // 0x180a5d353: sub r15, rax
    r15 = t165;

    // 0x180a5d35a: add r15, rax
    r15 = v5530;

    // 0x180a5d35d: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3691;

    // 0x180a5d364: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3652;

    // 0x180a5d36b: sub rdi, r8
    rdi = t166;

    // 0x180a5d36e: mov al, byte ptr [rbp - 2]
    rax = t167;

    // 0x180a5d371: or al, byte ptr [rbp - 1]
    rax = t168;

    // 0x180a5d37a: or rcx, qword ptr [rbp - 0x80]
    rcx = v4229;

    // 0x180a5d37e: imul rdi, rcx
    rdi = t169;

    // 0x180a5d382: add rdi, r8
    rdi = t170;

    // 0x180a5d385: mov rax, qword ptr [rbp - 0x78]
    rax = v4752;

    // 0x180a5d389: or rax, qword ptr [rbp - 0x18]
    rax = v4593;

    // 0x180a5d38d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3745;

    // 0x180a5d391: sub rsi, rdi
    rsi = t171;

    // 0x180a5d394: imul rsi, rax
    rsi = v5612;

    // 0x180a5d398: mov r10, qword ptr [rbp - 0x10]
    r10 = v5233;

    // 0x180a5d39c: sub r10, rdi
    r10 = t172;

    // 0x180a5d39f: add rdi, rsi
    rdi = t173;

    // 0x180a5d3a2: sub r10, rsi
    r10 = t174;

    // 0x180a5d3a9: add r10, rdi
    r10 = v5634;

    // 0x180a5d3b0: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2805;

    // 0x180a5d3b7: mov r10, qword ptr [rbp - 0x28]
    r10 = v3665;

    // 0x180a5d3bb: sub r10, rdi
    r10 = t175;

    // 0x180a5d3be: mov rsi, rcx
    rsi = v5582;

    // 0x180a5d3c1: imul rsi, r10
    rsi = t176;

    // 0x180a5d3c5: add rdi, rsi
    rdi = t177;

    // 0x180a5d3c8: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3704;

    // 0x180a5d3cf: sub rbx, rdi
    rbx = t178;

    // 0x180a5d3d2: imul rbx, rax
    rbx = v5701;

    // 0x180a5d3d6: sub rdx, rdi
    rdx = t179;

    // 0x180a5d3d9: add rdi, rbx
    rdi = t180;

    // 0x180a5d3dc: sub rdx, rbx
    rdx = t181;

    // 0x180a5d3df: add rbx, rsi
    rbx = t182;

    // 0x180a5d3e2: mov rsi, r10
    rsi = v5677;

    // 0x180a5d3e5: sub rsi, rbx
    rsi = t183;

    // 0x180a5d3ec: add rdi, rdx
    rdi = v5721;

    // 0x180a5d3ef: sub rsi, rdx
    rsi = v5747;

    // 0x180a5d3f6: add rsi, rdi
    rsi = v5759;

    // 0x180a5d3fd: or rax, rcx
    rax = t184;

    // 0x180a5d403: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3678;

    // 0x180a5d40a: sub rdx, rcx
    rdx = v5807;

    // 0x180a5d40d: imul rax, rdx
    rax = t185;

    // 0x180a5d411: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2898;

    // 0x180a5d41c: sub rdx, rcx
    rdx = v5823;

    // 0x180a5d41f: add rcx, rax
    rcx = v5817;

    // 0x180a5d422: sub rdx, rax
    rdx = t186;

    // 0x180a5d429: add rdx, rcx
    rdx = v5839;

    // 0x180a5d430: mov rax, r8
    rax = v5552;

    // 0x180a5d433: mov ecx, eax
    rcx = t187;

    // 0x180a5d435: and ecx, r14d
    rcx = t188;

    // 0x180a5d438: add rcx, rcx
    rcx = t189;

    // 0x180a5d43b: lea rsi, [r14 + r8]
    rsi = t190;

    // 0x180a5d43f: mov rdx, rsi
    rdx = v5899;

    // 0x180a5d442: sub rsi, rcx
    rsi = t191;

    // 0x180a5d44f: mov rdi, r14
    rdi = v4906;

    // 0x180a5d452: and rdi, r8
    rdi = t192;

    // 0x180a5d455: and rdx, r8
    rdx = t193;

    // 0x180a5d458: mov r9, qword ptr [rbp - 0x20]
    r9 = v3745;

    // 0x180a5d45c: mov rcx, r9
    rcx = v5929;

    // 0x180a5d45f: and rcx, r8
    rcx = t194;

    // 0x180a5d462: mov rbx, rsi
    rbx = v5903;

    // 0x180a5d465: and rbx, r8
    rbx = t195;

    // 0x180a5d468: add rsi, r9
    rsi = t196;

    // 0x180a5d46b: mov r10, r9
    r10 = v5929;

    // 0x180a5d46e: and rsi, r8
    rsi = t197;

    // 0x180a5d471: mov r8, r14
    r8 = v4906;

    // 0x180a5d474: shr r14, 0x20
    r14 = t198;

    // 0x180a5d478: mov r9, rax
    r9 = v5878;

    // 0x180a5d47b: shr rax, 0x20
    rax = t199;

    // 0x180a5d47f: and eax, r14d
    rax = t200;

    // 0x180a5d482: shr r9, 0x21
    r9 = t201;

    // 0x180a5d486: shr r10, 0x21
    r10 = t202;

    // 0x180a5d48a: shr r8, 0x21
    r8 = t203;

    // 0x180a5d494: seta r11b
    r11 = t204;

    // 0x180a5d498: add r10d, r9d
    r10 = t205;

    // 0x180a5d49b: add r10d, r8d
    r10 = t206;

    // 0x180a5d4a1: adc r10d, r11d
    r10 = t207;

    // 0x180a5d4a7: sbb r10d, eax
    r10 = t208;

    // 0x180a5d4aa: shl r10, 0x21
    r10 = t209;

    // 0x180a5d4ae: mov rax, qword ptr [rbp - 0x108]
    rax = v3719;

    // 0x180a5d4b5: sub rsi, rax
    rsi = t210;

    // 0x180a5d4b8: add rsi, r10
    rsi = t211;

    // 0x180a5d4bf: add rsi, rax
    rsi = v6089;

    // 0x180a5d4c2: mov r11, qword ptr [rbp - 0x60]
    r11 = v3732;

    // 0x180a5d4c6: mov rcx, r11
    rcx = v6119;

    // 0x180a5d4ec: or rdx, rcx
    rdx = v6139;

    // 0x180a5d4ef: or rax, rdx
    rax = v6162;

    // 0x180a5d4fe: or rdi, rdx
    rdi = v6176;

    // 0x180a5d501: mov r9, qword ptr [rbp - 0x90]
    r9 = v3678;

    // 0x180a5d508: lea rcx, [rdi + r9]
    rcx = v6199;

    // 0x180a5d50f: mov rdx, rcx
    rdx = v6201;

    // 0x180a5d512: sub rcx, rdi
    rcx = v6201;

    // 0x180a5d51f: mov rdi, r9
    rdi = v6199;

    // 0x180a5d522: and rdi, r10
    rdi = t212;

    // 0x180a5d525: and rdx, r10
    rdx = t213;

    // 0x180a5d528: shr r9, 0x29
    r9 = t214;

    // 0x180a5d538: adc eax, r9d
    rax = t215;

    // 0x180a5d53b: and rcx, r10
    rcx = t216;

    // 0x180a5d541: sbb eax, r8d
    rax = t215;

    // 0x180a5d544: shl rax, 0x29
    rax = t217;

    // 0x180a5d548: or rax, rcx
    rax = t218;

    // 0x180a5d555: and rcx, rax
    rcx = t219;

    // 0x180a5d558: shr rax, 0x28
    rax = t220;

    // 0x180a5d55c: imul r9d, eax, 0x5ab3
    r9 = t221;

    // 0x180a5d56d: mul rdx
    rax = t222;
    rdx = t223;

    // 0x180a5d570: mov r8, rax
    r8 = v6338;

    // 0x180a5d573: mov rdi, rdx
    rdi = v6339;

    // 0x180a5d576: add edi, r9d
    rdi = t224;

    // 0x180a5d583: mov rax, rcx
    rax = v6317;

    // 0x180a5d586: mul rdx
    rax = t225;
    rdx = t226;

    // 0x180a5d589: add rax, r8
    rax = t227;

    // 0x180a5d58c: adc edx, edi
    rdx = t228;

    // 0x180a5d598: mov rcx, rax
    rcx = v6365;

    // 0x180a5d59b: and rcx, r8
    rcx = t229;

    // 0x180a5d59e: add rcx, rcx
    rcx = t230;

    // 0x180a5d5a1: lea rdi, [rax + r8]
    rdi = t231;

    // 0x180a5d5a5: mov r9, rdi
    r9 = v6401;

    // 0x180a5d5a8: sub rdi, rcx
    rdi = t232;

    // 0x180a5d5ab: shl edx, 0x17
    rdx = t233;

    // 0x180a5d5ae: mov rcx, rax
    rcx = v6365;

    // 0x180a5d5b1: shr rcx, 0x29
    rcx = t234;

    // 0x180a5d5b5: or ecx, edx
    rcx = t235;

    // 0x180a5d5b7: and r9, r10
    r9 = t236;

    // 0x180a5d5ba: and rdi, r10
    rdi = t237;

    // 0x180a5d5bd: shr rax, 0x28
    rax = t238;

    // 0x180a5d5c1: and eax, 0x8d09a
    rax = t239;

    // 0x180a5d5cb: seta dl
    rdx = t240;

    // 0x180a5d5ce: or edx, eax
    rdx = t241;

    // 0x180a5d5d3: adc ecx, 0
    rcx = t242;

    // 0x180a5d5d6: sub ecx, edx
    rcx = t243;

    // 0x180a5d5d8: add ecx, 0x44684d
    rcx = t244;

    // 0x180a5d5de: shl rcx, 0x29
    rcx = t245;

    // 0x180a5d5e2: or rcx, rdi
    rcx = t246;

    // 0x180a5d5e5: mov rax, qword ptr [rbp - 0xe8]
    rax = v4728;

    // 0x180a5d5f3: mov dl, byte ptr [rbp - 3]
    rdx = t247;

    // 0x180a5d5f6: mov dil, byte ptr [rbp - 1]
    rdi = t248;

    // 0x180a5d5fa: or dil, dl
    rdi = t248;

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
    rax = t249;

    // 0x180a5d646: or al, dl
    rax = t249;

    // 0x180a5d648: and al, dil
    rax = t250;

    // 0x180a5d64e: or rax, r12
    rax = v5500;

    // 0x180a5d651: mov rdx, r11
    rdx = v6119;

    // 0x180a5d654: sub rdx, rcx
    rdx = t251;

    // 0x180a5d65b: add rdx, rcx
    rdx = v6534;

    // 0x180a5d665: mov rax, qword ptr [rbp - 0x20]
    rax = v3745;

    // 0x180a5d669: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5248;

    // 0x180a5d66d: sub rcx, rax
    rcx = t252;

    // 0x180a5d674: add rcx, rax
    rcx = v6715;

    // 0x180a5d68c: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3613;

    // 0x180a5d6a3: add rcx, qword ptr [rbp - 0x118]
    rcx = t253;

    // 0x180a5d6aa: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4229;

    // 0x180a5d6ae: imul rcx, rdi
    rcx = t254;

    // 0x180a5d6b2: sub rdx, rcx
    rdx = t255;

    // 0x180a5d6b5: mov rsi, rdx
    rsi = v6793;

    // 0x180a5d6c2: add rdx, rsi
    rdx = t256;

    // 0x180a5d6c5: add rdx, r13
    rdx = t257;

    // 0x180a5d6c8: add rcx, rax
    rcx = t258;

    // 0x180a5d6d5: add rax, rcx
    rax = t259;

    // 0x180a5d6d8: mov r11, qword ptr [rbp - 0x48]
    r11 = v5311;

    // 0x180a5d6e0: add rax, rdx
    rax = v6831;

    // 0x180a5d6f4: mov r9, qword ptr [rbp - 0x130]
    r9 = v3031;

    // 0x180a5d6fe: add rax, qword ptr [rbp - 0x38]
    rax = t260;

    // 0x180a5d713: mov r8, qword ptr [rbp - 0x120]
    r8 = v4038;

    // 0x180a5d71a: imul rax, r8
    rax = v6895;

    // 0x180a5d728: imul r8, rcx
    r8 = v6903;

    // 0x180a5d739: imul rcx, rdi
    rcx = t261;

    // 0x180a5d73d: sub r8, rcx
    r8 = t262;

    // 0x180a5d74a: add rdx, r8
    rdx = t263;

    // 0x180a5d74d: imul rdx, qword ptr [rbp - 0x18]
    rdx = v6933;

    // 0x180a5d752: sub r8, rdx
    r8 = t264;

    // 0x180a5d75f: add rsi, r8
    rsi = t265;

    // 0x180a5d767: sub r8, rsi
    r8 = v6945;

    // 0x180a5d774: add rdi, r8
    rdi = t266;

    // 0x180a5d77c: sub r8, rdi
    r8 = v6967;

    // 0x180a5d77f: mov r10, r8
    r10 = v6989;

    // 0x180a5d78c: add r8, r10
    r8 = t267;

    // 0x180a5d796: add rax, rcx
    rax = t268;

    // 0x180a5d799: add rax, rdx
    rax = t269;

    // 0x180a5d79c: add rax, rsi
    rax = v7029;

    // 0x180a5d79f: add rax, rdi
    rax = v7037;

    // 0x180a5d7a2: add rax, r8
    rax = v7045;

    // 0x180a5d7af: add rcx, rax
    rcx = t270;

    // 0x180a5d7b2: add rcx, r14
    rcx = t271;

    // 0x180a5d7b5: mov r12, rbx
    r12 = v6568;

    // 0x180a5d7bf: pop rbp
    rbp = v2057;

    // 0x1803b0de9: mov rsp, r12
    rsp = v7079;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6583;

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
    rcx = v6607;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6620;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6633;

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
    r13 = v6111;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6696;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6731;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803b0df9: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t272;
    *(uint8_t*)0x7fff001fee4e = t273;
    *(uint8_t*)0x7fff001fee4d = t274;
    *(uint8_t*)0x7fff001fee4c = t275;
    *(uint8_t*)0x7fff001fee4b = t276;
    *(uint8_t*)0x7fff001fee4a = t277;
    *(uint8_t*)0x7fff001fee49 = t278;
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
    *(uint8_t*)0x7fff001fee7f = t279;
    *(uint8_t*)0x7fff001fee7e = t280;
    *(uint8_t*)0x7fff001fee7d = t281;
    *(uint8_t*)0x7fff001fee7c = t282;
    *(uint8_t*)0x7fff001fee7b = t283;
    *(uint8_t*)0x7fff001fee7a = t284;
    *(uint8_t*)0x7fff001fee79 = t285;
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
    *(uint8_t*)0x7fff001fee27 = t286;
    *(uint8_t*)0x7fff001fee26 = t287;
    *(uint8_t*)0x7fff001fee25 = t288;
    *(uint8_t*)0x7fff001fee24 = t289;
    *(uint8_t*)0x7fff001fee23 = t290;
    *(uint8_t*)0x7fff001fee22 = t291;
    *(uint8_t*)0x7fff001fee21 = t292;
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
    *(uint8_t*)0x7fff001feebf = t293;
    *(uint8_t*)0x7fff001feebe = t294;
    *(uint8_t*)0x7fff001feebd = t295;
    *(uint8_t*)0x7fff001feebc = t296;
    *(uint8_t*)0x7fff001feebb = t297;
    *(uint8_t*)0x7fff001feeba = t298;
    *(uint8_t*)0x7fff001feeb9 = t299;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t300;
    *(uint8_t*)0x7fff001feec6 = t301;
    *(uint8_t*)0x7fff001feec5 = t302;
    *(uint8_t*)0x7fff001feec4 = t303;
    *(uint8_t*)0x7fff001feec3 = t304;
    *(uint8_t*)0x7fff001feec2 = t305;
    *(uint8_t*)0x7fff001feec1 = t306;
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
    *(uint8_t*)0x7fff001feee7 = t307;
    *(uint8_t*)0x7fff001feee6 = t308;
    *(uint8_t*)0x7fff001feee5 = t309;
    *(uint8_t*)0x7fff001feee4 = t310;
    *(uint8_t*)0x7fff001feee3 = t311;
    *(uint8_t*)0x7fff001feee2 = t312;
    *(uint8_t*)0x7fff001feee1 = t313;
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
    *(uint8_t*)0x7fff001feeff = t314;
    *(uint8_t*)0x7fff001feefe = t315;
    *(uint8_t*)0x7fff001feefd = t316;
    *(uint8_t*)0x7fff001feefc = t317;
    *(uint8_t*)0x7fff001feefb = t318;
    *(uint8_t*)0x7fff001feefa = t319;
    *(uint8_t*)0x7fff001feef9 = t320;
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
    *(uint8_t*)0x7fff001fef0f = t321;
    *(uint8_t*)0x7fff001fef0e = t322;
    *(uint8_t*)0x7fff001fef0d = t323;
    *(uint8_t*)0x7fff001fef0c = t324;
    *(uint8_t*)0x7fff001fef0b = t325;
    *(uint8_t*)0x7fff001fef0a = t326;
    *(uint8_t*)0x7fff001fef09 = t327;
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
    *(uint8_t*)0x7fff001fef37 = t328;
    *(uint8_t*)0x7fff001fef36 = t329;
    *(uint8_t*)0x7fff001fef35 = t330;
    *(uint8_t*)0x7fff001fef34 = t331;
    *(uint8_t*)0x7fff001fef33 = t332;
    *(uint8_t*)0x7fff001fef32 = t333;
    *(uint8_t*)0x7fff001fef31 = t334;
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
    *(uint8_t*)0x7fff001fef67 = t335;
    *(uint8_t*)0x7fff001fef66 = t336;
    *(uint8_t*)0x7fff001fef65 = t337;
    *(uint8_t*)0x7fff001fef64 = t338;
    *(uint8_t*)0x7fff001fef63 = t339;
    *(uint8_t*)0x7fff001fef62 = t340;
    *(uint8_t*)0x7fff001fef61 = t341;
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
    *(uint8_t*)0x7fff001fef7f = t342;
    *(uint8_t*)0x7fff001fef7e = t343;
    *(uint8_t*)0x7fff001fef7d = t344;
    *(uint8_t*)0x7fff001fef7c = t345;
    *(uint8_t*)0x7fff001fef7b = t346;
    *(uint8_t*)0x7fff001fef7a = t347;
    *(uint8_t*)0x7fff001fef79 = t348;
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
    *(uint8_t*)0x7fff001fefbf = t349;
    *(uint8_t*)0x7fff001fefbe = t350;
    *(uint8_t*)0x7fff001fefbd = t351;
    *(uint8_t*)0x7fff001fefbc = t352;
    *(uint8_t*)0x7fff001fefbb = t353;
    *(uint8_t*)0x7fff001fefba = t354;
    *(uint8_t*)0x7fff001fefb9 = t355;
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

    // 0x1803e74ec: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814a84ca: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814a84db: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a5ca15: push rbp
    *(uint8_t*)0x7fff001fee37 = t349;
    *(uint8_t*)0x7fff001fee36 = t350;
    *(uint8_t*)0x7fff001fee35 = t351;
    *(uint8_t*)0x7fff001fee34 = t352;
    *(uint8_t*)0x7fff001fee33 = t353;
    *(uint8_t*)0x7fff001fee32 = t354;
    *(uint8_t*)0x7fff001fee31 = t355;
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
    *(uint8_t*)0x7fff001fedaf = t356;
    *(uint8_t*)0x7fff001fedae = t357;
    *(uint8_t*)0x7fff001fedad = t358;
    *(uint8_t*)0x7fff001fedac = t359;
    *(uint8_t*)0x7fff001fedab = t360;
    *(uint8_t*)0x7fff001fedaa = t361;
    *(uint8_t*)0x7fff001feda9 = t362;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x180a5ca53: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf8be446d15947c46;

    // 0x180a5ca81: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2868;

    // 0x180a5ca9f: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2898;

    // 0x180a5cabd: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2928;

    // 0x180a5cade: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2966;

    // 0x180a5cb02: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t363;
    *(uint8_t*)0x7fff001fee26 = t364;
    *(uint8_t*)0x7fff001fee25 = t365;
    *(uint8_t*)0x7fff001fee24 = t366;
    *(uint8_t*)0x7fff001fee23 = t367;
    *(uint8_t*)0x7fff001fee22 = t368;
    *(uint8_t*)0x7fff001fee21 = t369;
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
    *(uint8_t*)0x7fff001fedff = t370;
    *(uint8_t*)0x7fff001fedfe = t371;
    *(uint8_t*)0x7fff001fedfd = t372;
    *(uint8_t*)0x7fff001fedfc = t373;
    *(uint8_t*)0x7fff001fedfb = t374;
    *(uint8_t*)0x7fff001fedfa = t375;
    *(uint8_t*)0x7fff001fedf9 = t376;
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
    *(bytes<0>*)<sym> = t377;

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
    *(uint8_t*)0x7fff001feddf = t378;
    *(uint8_t*)0x7fff001fedde = t379;
    *(uint8_t*)0x7fff001feddd = t380;
    *(uint8_t*)0x7fff001feddc = t381;
    *(uint8_t*)0x7fff001feddb = t382;
    *(uint8_t*)0x7fff001fedda = t383;
    *(uint8_t*)0x7fff001fedd9 = t384;
    *(uint64_t*)0x7fff001fedd8 = v3626;

    // 0x180a5cd0b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t385;
    *(uint8_t*)0x7fff001fed66 = t386;
    *(uint8_t*)0x7fff001fed65 = t387;
    *(uint8_t*)0x7fff001fed64 = t388;
    *(uint8_t*)0x7fff001fed63 = t389;
    *(uint8_t*)0x7fff001fed62 = t390;
    *(uint8_t*)0x7fff001fed61 = t391;
    *(uint64_t*)0x7fff001fed60 = v3639;

    // 0x180a5cd16: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t392;
    *(uint8_t*)0x7fff001fed56 = t393;
    *(uint8_t*)0x7fff001fed55 = t394;
    *(uint8_t*)0x7fff001fed54 = t395;
    *(uint8_t*)0x7fff001fed53 = t396;
    *(uint8_t*)0x7fff001fed52 = t397;
    *(uint8_t*)0x7fff001fed51 = t398;
    *(uint64_t*)0x7fff001fed50 = v3652;

    // 0x180a5cd24: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t399;
    *(uint8_t*)0x7fff001fee0e = t400;
    *(uint8_t*)0x7fff001fee0d = t401;
    *(uint8_t*)0x7fff001fee0c = t402;
    *(uint8_t*)0x7fff001fee0b = t403;
    *(uint8_t*)0x7fff001fee0a = t404;
    *(uint8_t*)0x7fff001fee09 = t405;
    *(uint64_t*)0x7fff001fee08 = v3665;

    // 0x180a5cd2f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t406;
    *(uint8_t*)0x7fff001feda6 = t407;
    *(uint8_t*)0x7fff001feda5 = t408;
    *(uint8_t*)0x7fff001feda4 = t409;
    *(uint8_t*)0x7fff001feda3 = t410;
    *(uint8_t*)0x7fff001feda2 = t411;
    *(uint8_t*)0x7fff001feda1 = t412;
    *(uint64_t*)0x7fff001feda0 = v3678;

    // 0x180a5cd3d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t413;
    *(uint8_t*)0x7fff001fed5e = t414;
    *(uint8_t*)0x7fff001fed5d = t415;
    *(uint8_t*)0x7fff001fed5c = t416;
    *(uint8_t*)0x7fff001fed5b = t417;
    *(uint8_t*)0x7fff001fed5a = t418;
    *(uint8_t*)0x7fff001fed59 = t419;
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
    *(uint8_t*)0x7fff001fed2f = t420;
    *(uint8_t*)0x7fff001fed2e = t421;
    *(uint8_t*)0x7fff001fed2d = t422;
    *(uint8_t*)0x7fff001fed2c = t423;
    *(uint8_t*)0x7fff001fed2b = t424;
    *(uint8_t*)0x7fff001fed2a = t425;
    *(uint8_t*)0x7fff001fed29 = t426;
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
    *(uint8_t*)0x7fff001fee17 = t427;
    *(uint8_t*)0x7fff001fee16 = t428;
    *(uint8_t*)0x7fff001fee15 = t429;
    *(uint8_t*)0x7fff001fee14 = t430;
    *(uint8_t*)0x7fff001fee13 = t431;
    *(uint8_t*)0x7fff001fee12 = t432;
    *(uint8_t*)0x7fff001fee11 = t433;
    *(uint64_t*)0x7fff001fee10 = v3745;

    // 0x180a5cd84: mov qword ptr [r8 + rax], rdx
    *(uint8_t*)0x7fff001fed9f = t378;
    *(uint8_t*)0x7fff001fed9e = t379;
    *(uint8_t*)0x7fff001fed9d = t380;
    *(uint8_t*)0x7fff001fed9c = t381;
    *(uint8_t*)0x7fff001fed9b = t382;
    *(uint8_t*)0x7fff001fed9a = t383;
    *(uint8_t*)0x7fff001fed99 = t384;
    *(uint64_t*)0x7fff001fed98 = v3626;

    // 0x180a5cd8c: and r12d, esi
    *(bytes<0>*)<sym> = t434;

    // 0x180a5cd9e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x372a58e5206e1981;

    // 0x180a5cda1: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180a5cdb2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x372a58e5206e1982;

    // 0x180a5cde2: mov qword ptr [rbx + rax], rcx
    *(uint64_t*)0x7fff001fed98 = v3858;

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
    *(uint8_t*)0x7fff001fed7f = t435;
    *(uint8_t*)0x7fff001fed7e = t436;
    *(uint8_t*)0x7fff001fed7d = t437;
    *(uint8_t*)0x7fff001fed7c = t438;
    *(uint8_t*)0x7fff001fed7b = t439;
    *(uint8_t*)0x7fff001fed7a = t440;
    *(uint8_t*)0x7fff001fed79 = t441;
    *(uint64_t*)0x7fff001fed78 = v3717;

    // 0x180a5cee5: cmp r14, rdx
    *(bytes<0>*)<sym> = t442;

    // 0x180a5cf10: movzx ecx, r10b
    *(bytes<0>*)<sym> = t443;
    *(bytes<0>*)<sym> = t444;

    // 0x180a5cf14: and ebx, ecx
    *(bytes<0>*)<sym> = t445;

    // 0x180a5cf16: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t446;
    *(uint8_t*)0x7fff001fedb6 = t447;
    *(uint8_t*)0x7fff001fedb5 = t448;
    *(uint8_t*)0x7fff001fedb4 = t449;
    *(uint8_t*)0x7fff001fedb3 = t450;
    *(uint8_t*)0x7fff001fedb2 = t451;
    *(uint8_t*)0x7fff001fedb1 = t452;
    *(uint64_t*)0x7fff001fedb0 = v4229;

    // 0x180a5cf24: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t453;
    *(uint8_t*)0x7fff001fed1e = t454;
    *(uint8_t*)0x7fff001fed1d = t455;
    *(uint8_t*)0x7fff001fed1c = t456;
    *(uint8_t*)0x7fff001fed1b = t457;
    *(uint8_t*)0x7fff001fed1a = t458;
    *(uint8_t*)0x7fff001fed19 = t459;
    *(uint64_t*)0x7fff001fed18 = v4258;

    // 0x180a5cf2f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t460;
    *(uint8_t*)0x7fff001fedfe = t461;
    *(uint8_t*)0x7fff001fedfd = t462;
    *(uint8_t*)0x7fff001fedfc = t463;
    *(uint8_t*)0x7fff001fedfb = t464;
    *(uint8_t*)0x7fff001fedfa = t465;
    *(uint8_t*)0x7fff001fedf9 = t466;
    *(uint64_t*)0x7fff001fedf8 = v4276;

    // 0x180a5cf4d: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t467;
    *(uint8_t*)0x7fff001fed86 = t468;
    *(uint8_t*)0x7fff001fed85 = t469;
    *(uint8_t*)0x7fff001fed84 = t470;
    *(uint8_t*)0x7fff001fed83 = t471;
    *(uint8_t*)0x7fff001fed82 = t472;
    *(uint8_t*)0x7fff001fed81 = t473;
    *(uint64_t*)0x7fff001fed80 = v4317;

    // 0x180a5cf5e: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0xd1;
    *(uint8_t*)0x7fff001fedc6 = 0x7b;
    *(uint8_t*)0x7fff001fedc5 = 0xbd;
    *(uint8_t*)0x7fff001fedc4 = 0x91;
    *(uint8_t*)0x7fff001fedc3 = 0x78;
    *(uint8_t*)0x7fff001fedc2 = 0xba;
    *(uint8_t*)0x7fff001fedc1 = 0x7c;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x180a5cf62: cmp r11, rax
    *(bytes<0>*)<sym> = 0x362d2b32a178021;

    // 0x180a5cf65: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180a5cf75: cmp r11, rax
    *(bytes<0>*)<sym> = 0x362d2b32a178022;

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
    *(uint8_t*)0x7fff001fed9f = t474;
    *(uint8_t*)0x7fff001fed9e = t475;
    *(uint8_t*)0x7fff001fed9d = t476;
    *(uint8_t*)0x7fff001fed9c = t477;
    *(uint8_t*)0x7fff001fed9b = t478;
    *(uint8_t*)0x7fff001fed9a = t479;
    *(uint8_t*)0x7fff001fed99 = t480;
    *(uint64_t*)0x7fff001fed98 = v4686;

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
    *(uint8_t*)0x7fff001fed97 = t481;
    *(uint8_t*)0x7fff001fed96 = t482;
    *(uint8_t*)0x7fff001fed95 = t483;
    *(uint8_t*)0x7fff001fed94 = t484;
    *(uint8_t*)0x7fff001fed93 = t485;
    *(uint8_t*)0x7fff001fed92 = t486;
    *(uint8_t*)0x7fff001fed91 = t487;
    *(uint64_t*)0x7fff001fed90 = v4633;

    // 0x180a5d126: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t488;
    *(uint8_t*)0x7fff001fed8e = t489;
    *(uint8_t*)0x7fff001fed8d = t490;
    *(uint8_t*)0x7fff001fed8c = t491;
    *(uint8_t*)0x7fff001fed8b = t492;
    *(uint8_t*)0x7fff001fed8a = t493;
    *(uint8_t*)0x7fff001fed89 = t494;
    *(uint64_t*)0x7fff001fed88 = v4873;

    // 0x180a5d1f6: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x3e;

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
    *(bytes<0>*)<sym> = t495;

    // 0x180a5d265: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t496;
    *(uint8_t*)0x7fff001fee26 = t497;
    *(uint8_t*)0x7fff001fee25 = t498;
    *(uint8_t*)0x7fff001fee24 = t499;
    *(uint8_t*)0x7fff001fee23 = t500;
    *(uint8_t*)0x7fff001fee22 = t501;
    *(uint8_t*)0x7fff001fee21 = t502;
    *(uint64_t*)0x7fff001fee20 = v5233;

    // 0x180a5d271: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t503;
    *(uint8_t*)0x7fff001fee06 = t504;
    *(uint8_t*)0x7fff001fee05 = t505;
    *(uint8_t*)0x7fff001fee04 = t506;
    *(uint8_t*)0x7fff001fee03 = t507;
    *(uint8_t*)0x7fff001fee02 = t508;
    *(uint8_t*)0x7fff001fee01 = t509;
    *(uint64_t*)0x7fff001fee00 = v5248;

    // 0x180a5d301: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t510;
    *(uint8_t*)0x7fff001fede6 = t511;
    *(uint8_t*)0x7fff001fede5 = t512;
    *(uint8_t*)0x7fff001fede4 = t513;
    *(uint8_t*)0x7fff001fede3 = t514;
    *(uint8_t*)0x7fff001fede2 = t515;
    *(uint8_t*)0x7fff001fede1 = t516;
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
    *(uint8_t*)0x7fff001feddf = t517;
    *(uint8_t*)0x7fff001fedde = t518;
    *(uint8_t*)0x7fff001feddd = t519;
    *(uint8_t*)0x7fff001feddc = t520;
    *(uint8_t*)0x7fff001feddb = t521;
    *(uint8_t*)0x7fff001fedda = t522;
    *(uint8_t*)0x7fff001fedd9 = t523;
    *(uint64_t*)0x7fff001fedd8 = v5511;

    // 0x180a5d3ac: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t524;
    *(uint8_t*)0x7fff001fee26 = t525;
    *(uint8_t*)0x7fff001fee25 = t526;
    *(uint8_t*)0x7fff001fee24 = t527;
    *(uint8_t*)0x7fff001fee23 = t528;
    *(uint8_t*)0x7fff001fee22 = t529;
    *(uint8_t*)0x7fff001fee21 = t530;
    *(uint64_t*)0x7fff001fee20 = v5654;

    // 0x180a5d3f9: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t531;
    *(uint8_t*)0x7fff001fee0e = t532;
    *(uint8_t*)0x7fff001fee0d = t533;
    *(uint8_t*)0x7fff001fee0c = t534;
    *(uint8_t*)0x7fff001fee0b = t535;
    *(uint8_t*)0x7fff001fee0a = t536;
    *(uint8_t*)0x7fff001fee09 = t537;
    *(uint64_t*)0x7fff001fee08 = v5779;

    // 0x180a5d42c: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t538;
    *(uint8_t*)0x7fff001fedf6 = t539;
    *(uint8_t*)0x7fff001fedf5 = t540;
    *(uint8_t*)0x7fff001fedf4 = t541;
    *(uint8_t*)0x7fff001fedf3 = t542;
    *(uint8_t*)0x7fff001fedf2 = t543;
    *(uint8_t*)0x7fff001fedf1 = t544;
    *(uint64_t*)0x7fff001fedf0 = v5859;

    // 0x180a5d433: mov ecx, eax
    *(bytes<0>*)<sym> = t545;

    // 0x180a5d435: and ecx, r14d
    *(bytes<0>*)<sym> = t546;

    // 0x180a5d47f: and eax, r14d
    *(bytes<0>*)<sym> = t547;

    // 0x180a5d491: cmp rdi, rdx
    *(bytes<0>*)<sym> = t548;

    // 0x180a5d498: add r10d, r9d
    *(bytes<0>*)<sym> = t549;

    // 0x180a5d49b: add r10d, r8d
    *(bytes<0>*)<sym> = t550;

    // 0x180a5d49e: cmp rsi, rcx
    *(bytes<0>*)<sym> = t551;

    // 0x180a5d4a1: adc r10d, r11d
    *(bytes<0>*)<sym> = t552;

    // 0x180a5d4a4: cmp rdx, rbx
    *(bytes<0>*)<sym> = t553;

    // 0x180a5d4a7: sbb r10d, eax
    *(bytes<0>*)<sym> = t554;

    // 0x180a5d535: cmp rdx, rdi
    *(bytes<0>*)<sym> = t555;

    // 0x180a5d538: adc eax, r9d
    *(bytes<0>*)<sym> = t556;

    // 0x180a5d53e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a5d55c: imul r9d, eax, 0x5ab3
    *(bytes<0>*)<sym> = t557;

    // 0x180a5d576: add edi, r9d
    *(bytes<0>*)<sym> = t558;

    // 0x180a5d58c: adc edx, edi
    *(bytes<0>*)<sym> = t559;

    // 0x180a5d5ab: shl edx, 0x17
    *(bytes<0>*)<sym> = t560;

    // 0x180a5d5b5: or ecx, edx
    *(bytes<0>*)<sym> = t561;

    // 0x180a5d5c1: and eax, 0x8d09a
    *(bytes<0>*)<sym> = t562;

    // 0x180a5d5c8: cmp rdi, r9
    *(bytes<0>*)<sym> = t563;

    // 0x180a5d5ce: or edx, eax
    *(bytes<0>*)<sym> = t564;

    // 0x180a5d5d0: cmp r9, r8
    *(bytes<0>*)<sym> = t565;

    // 0x180a5d5d3: adc ecx, 0
    *(bytes<0>*)<sym> = t566;

    // 0x180a5d5d6: sub ecx, edx
    *(bytes<0>*)<sym> = t567;

    // 0x180a5d5d8: add ecx, 0x44684d
    *(bytes<0>*)<sym> = t568;

    // 0x180a5d60f: mov qword ptr [rbx], r14
    *(uint8_t*)0x7fff001fee47 = t569;
    *(uint8_t*)0x7fff001fee46 = t570;
    *(uint8_t*)0x7fff001fee45 = t571;
    *(uint8_t*)0x7fff001fee44 = t572;
    *(uint8_t*)0x7fff001fee43 = t573;
    *(uint8_t*)0x7fff001fee42 = t574;
    *(uint8_t*)0x7fff001fee41 = t575;
    *(uint64_t*)0x7fff001fee40 = v6570;

    // 0x180a5d616: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t576;
    *(uint8_t*)0x7fff001fee4e = t577;
    *(uint8_t*)0x7fff001fee4d = t578;
    *(uint8_t*)0x7fff001fee4c = t579;
    *(uint8_t*)0x7fff001fee4b = t580;
    *(uint8_t*)0x7fff001fee4a = t581;
    *(uint8_t*)0x7fff001fee49 = t582;
    *(uint64_t*)0x7fff001fee48 = v6583;

    // 0x180a5d61a: mov qword ptr [rbx + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t583;
    *(uint8_t*)0x7fff001fee7e = t584;
    *(uint8_t*)0x7fff001fee7d = t585;
    *(uint8_t*)0x7fff001fee7c = t586;
    *(uint8_t*)0x7fff001fee7b = t587;
    *(uint8_t*)0x7fff001fee7a = t588;
    *(uint8_t*)0x7fff001fee79 = t589;
    *(uint64_t*)0x7fff001fee78 = v5544;

    // 0x180a5d622: mov qword ptr [rbx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t590;
    *(uint8_t*)0x7fff001feebe = t591;
    *(uint8_t*)0x7fff001feebd = t592;
    *(uint8_t*)0x7fff001feebc = t593;
    *(uint8_t*)0x7fff001feebb = t594;
    *(uint8_t*)0x7fff001feeba = t595;
    *(uint8_t*)0x7fff001feeb9 = t596;
    *(uint64_t*)0x7fff001feeb8 = v6607;

    // 0x180a5d62a: mov qword ptr [rbx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t597;
    *(uint8_t*)0x7fff001feec6 = t598;
    *(uint8_t*)0x7fff001feec5 = t599;
    *(uint8_t*)0x7fff001feec4 = t600;
    *(uint8_t*)0x7fff001feec3 = t601;
    *(uint8_t*)0x7fff001feec2 = t602;
    *(uint8_t*)0x7fff001feec1 = t603;
    *(uint64_t*)0x7fff001feec0 = v6620;

    // 0x180a5d635: mov qword ptr [rbx + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t604;
    *(uint8_t*)0x7fff001feee6 = t605;
    *(uint8_t*)0x7fff001feee5 = t606;
    *(uint8_t*)0x7fff001feee4 = t607;
    *(uint8_t*)0x7fff001feee3 = t608;
    *(uint8_t*)0x7fff001feee2 = t609;
    *(uint8_t*)0x7fff001feee1 = t610;
    *(uint64_t*)0x7fff001feee0 = v6633;

    // 0x180a5d63c: mov qword ptr [rbx + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t611;
    *(uint8_t*)0x7fff001fef7e = t612;
    *(uint8_t*)0x7fff001fef7d = t613;
    *(uint8_t*)0x7fff001fef7c = t614;
    *(uint8_t*)0x7fff001fef7b = t615;
    *(uint8_t*)0x7fff001fef7a = t616;
    *(uint8_t*)0x7fff001fef79 = t617;
    *(uint64_t*)0x7fff001fef78 = v6111;

    // 0x180a5d65e: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t618;
    *(uint8_t*)0x7fff001fefb6 = t619;
    *(uint8_t*)0x7fff001fefb5 = t620;
    *(uint8_t*)0x7fff001fefb4 = t621;
    *(uint8_t*)0x7fff001fefb3 = t622;
    *(uint8_t*)0x7fff001fefb2 = t623;
    *(uint8_t*)0x7fff001fefb1 = t624;
    *(uint64_t*)0x7fff001fefb0 = v6696;

    // 0x180a5d677: mov qword ptr [rbx + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t625;
    *(uint8_t*)0x7fff001fefbe = t626;
    *(uint8_t*)0x7fff001fefbd = t627;
    *(uint8_t*)0x7fff001fefbc = t628;
    *(uint8_t*)0x7fff001fefbb = t629;
    *(uint8_t*)0x7fff001fefba = t630;
    *(uint8_t*)0x7fff001fefb9 = t631;
    *(uint64_t*)0x7fff001fefb8 = v6731;

    // 0x180a5d6e3: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t632;
    *(uint8_t*)0x7fff001fefde = t633;
    *(uint8_t*)0x7fff001fefdd = t634;
    *(uint8_t*)0x7fff001fefdc = t635;
    *(uint8_t*)0x7fff001fefdb = t636;
    *(uint8_t*)0x7fff001fefda = t637;
    *(uint8_t*)0x7fff001fefd9 = t638;
    *(uint64_t*)0x7fff001fefd8 = v6845;

    // 0x180a5d702: mov qword ptr [rbx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t639;
    *(uint8_t*)0x7fff001fefe6 = t640;
    *(uint8_t*)0x7fff001fefe5 = t641;
    *(uint8_t*)0x7fff001fefe4 = t642;
    *(uint8_t*)0x7fff001fefe3 = t643;
    *(uint8_t*)0x7fff001fefe2 = t644;
    *(uint8_t*)0x7fff001fefe1 = t645;
    *(uint64_t*)0x7fff001fefe0 = v6876;

    // 0x1803b0dec: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xd;
    *(uint64_t*)0x7fff001fee38 = 0x1803b0df1;

    // 0x1803b0df9: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xd;
    *(uint64_t*)0x7fff001feff8 = 0x1803b0dfb;

    // 0x88d09aa8cda72185: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t646;
    *(uint8_t*)0x88d09aa8cda72185 = t646;

    // 0x88d09aa8cda72187: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t647;
    *(uint8_t*)0x88d09aa8cda72185 = t647;

    // 0x88d09aa8cda72189: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t648;
    *(uint8_t*)0x88d09aa8cda72185 = t648;

    // 0x88d09aa8cda7218b: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t649;
    *(uint8_t*)0x88d09aa8cda72185 = t649;

    // 0x88d09aa8cda7218d: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t650;
    *(uint8_t*)0x88d09aa8cda72185 = t650;

    // 0x88d09aa8cda7218f: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t651;
    *(uint8_t*)0x88d09aa8cda72185 = t651;

    // 0x88d09aa8cda72191: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t652;
    *(uint8_t*)0x88d09aa8cda72185 = t652;

    // 0x88d09aa8cda72193: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t653;
    *(uint8_t*)0x88d09aa8cda72185 = t653;

    // 0x88d09aa8cda72195: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t654;
    *(uint8_t*)0x88d09aa8cda72185 = t654;

    // 0x88d09aa8cda72197: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t655;
    *(uint8_t*)0x88d09aa8cda72185 = t655;

    // 0x88d09aa8cda72199: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t656;
    *(uint8_t*)0x88d09aa8cda72185 = t656;

    // 0x88d09aa8cda7219b: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t657;
    *(uint8_t*)0x88d09aa8cda72185 = t657;

    // 0x88d09aa8cda7219d: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t658;
    *(uint8_t*)0x88d09aa8cda72185 = t658;

    // 0x88d09aa8cda7219f: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t659;
    *(uint8_t*)0x88d09aa8cda72185 = t659;

    // 0x88d09aa8cda721a1: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t660;
    *(uint8_t*)0x88d09aa8cda72185 = t660;

    // 0x88d09aa8cda721a3: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t661;
    *(uint8_t*)0x88d09aa8cda72185 = t661;

    // 0x88d09aa8cda721a5: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t662;
    *(uint8_t*)0x88d09aa8cda72185 = t662;

    // 0x88d09aa8cda721a7: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t663;
    *(uint8_t*)0x88d09aa8cda72185 = t663;

    // 0x88d09aa8cda721a9: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t664;
    *(uint8_t*)0x88d09aa8cda72185 = t664;

    // 0x88d09aa8cda721ab: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t665;
    *(uint8_t*)0x88d09aa8cda72185 = t665;

    // 0x88d09aa8cda721ad: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t666;
    *(uint8_t*)0x88d09aa8cda72185 = t666;

    // 0x88d09aa8cda721af: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t667;
    *(uint8_t*)0x88d09aa8cda72185 = t667;

    // 0x88d09aa8cda721b1: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t668;
    *(uint8_t*)0x88d09aa8cda72185 = t668;

    // 0x88d09aa8cda721b3: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t669;
    *(uint8_t*)0x88d09aa8cda72185 = t669;

    // 0x88d09aa8cda721b5: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t670;
    *(uint8_t*)0x88d09aa8cda72185 = t670;

    // 0x88d09aa8cda721b7: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t671;
    *(uint8_t*)0x88d09aa8cda72185 = t671;

    // 0x88d09aa8cda721b9: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t672;
    *(uint8_t*)0x88d09aa8cda72185 = t672;

    // 0x88d09aa8cda721bb: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t673;
    *(uint8_t*)0x88d09aa8cda72185 = t673;

    // 0x88d09aa8cda721bd: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t674;
    *(uint8_t*)0x88d09aa8cda72185 = t674;

    // 0x88d09aa8cda721bf: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t675;
    *(uint8_t*)0x88d09aa8cda72185 = t675;

    // 0x88d09aa8cda721c1: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t676;
    *(uint8_t*)0x88d09aa8cda72185 = t676;

    // 0x88d09aa8cda721c3: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t677;
    *(uint8_t*)0x88d09aa8cda72185 = t677;

    // 0x88d09aa8cda721c5: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t678;
    *(uint8_t*)0x88d09aa8cda72185 = t678;

    // 0x88d09aa8cda721c7: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t679;
    *(uint8_t*)0x88d09aa8cda72185 = t679;

    // 0x88d09aa8cda721c9: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t680;
    *(uint8_t*)0x88d09aa8cda72185 = t680;

    // 0x88d09aa8cda721cb: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t681;
    *(uint8_t*)0x88d09aa8cda72185 = t681;

    // 0x88d09aa8cda721cd: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t682;
    *(uint8_t*)0x88d09aa8cda72185 = t682;

    // 0x88d09aa8cda721cf: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t683;
    *(uint8_t*)0x88d09aa8cda72185 = t683;

    // 0x88d09aa8cda721d1: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t684;
    *(uint8_t*)0x88d09aa8cda72185 = t684;

    // 0x88d09aa8cda721d3: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t685;
    *(uint8_t*)0x88d09aa8cda72185 = t685;

    // 0x88d09aa8cda721d5: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t686;
    *(uint8_t*)0x88d09aa8cda72185 = t686;

    // 0x88d09aa8cda721d7: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t687;
    *(uint8_t*)0x88d09aa8cda72185 = t687;

    // 0x88d09aa8cda721d9: add byte ptr [rax], al
    *(uint8_t*)0x88d09aa8cda72185 = t688;
    *(uint8_t*)0x88d09aa8cda72185 = t688;
```
