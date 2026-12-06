# Devirtualized pseudocode — chain driver_1403b66a7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b66a7` |
| seed | `0xe235a5b8d9f4e54` |
| insns_emulated | `3405` |
| expected_insns | `876` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xad6a8b597b4a0c51` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 859 |
| raw mem_writes | 5987 |
| stmts after lifting | 2058 |
| constant-only writes before fold | 982 |
| constant-only writes after fold  | 982 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 449 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0xad6a8b597b49f949
   rcx = 0x39081251dd9dac5e
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xad6a8b597b4a0c53
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2824)
    t2 = zext<?>(v2827)
    t3 = zext<?>(v2835)
    t4 = zext<?>(v2838)
    t5 = (v2855 >> 0x16)
    t6 = zext<?>(v2877)
    t7 = zext<?>(v2880)
    t8 = concat(0x0, (((~(v2897) & ~(v2901)) == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v2907)
   t10 = zext<?>(v2916)
   t11 = zext<?>(v2927)
   t12 = (v2917 << 0x16)
   t13 = (v2839 | v2935)
   t14 = (v2857 >> 0x2c)
   t15 = zext<?>(v2965)
   t16 = concat(0x0, (((~(v2983) & ~(v2987)) == 1) ? 0x1 : 0x0))
   t17 = concat(0x0, ((v3003 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3007)
   t19 = zext<?>(v3015)
   t20 = zext<?>(v3023)
   t21 = (v3024 << 0x2c)
   t22 = (v2942 & v3039)
   t23 = (v3041 | v3032)
   t24 = zext<?>(v3160)
   t25 = (v3165 ^ v3163)
   t26 = (v3167 * v3163)
   t27 = (v3178 >> 0x3c)
   t28 = (v3187 >> 0x20)
   t29 = (v3189 >> (zext<64>(extract<7:0>(v3180)) & 0x3f))
   t30 = (v3196 ^ v3174)
   t31 = (v3213 * v3163)
   t32 = (v3226 ^ v3224)
   t33 = (v3228 * v3224)
   t34 = (v3239 >> 0x3c)
   t35 = (v3248 >> 0x20)
   t36 = (v3250 >> (zext<64>(extract<7:0>(v3241)) & 0x3f))
   t37 = (v3257 ^ v3235)
   t38 = (v3264 * v3224)
   t39 = (v3220 ^ v3271)
   t40 = (v3282 ^ v3275)
   t41 = (v3293 ^ v3291)
   t42 = (v3295 * v3291)
   t43 = (v3306 >> 0x3c)
   t44 = (v3315 >> 0x20)
   t45 = (v3317 >> (zext<64>(extract<7:0>(v3308)) & 0x3f))
   t46 = (v3324 ^ v3302)
   t47 = (v3331 * v3291)
   t48 = (v3338 ^ v3271)
   t49 = (v3349 ^ v3342)
   t50 = (v3358 - v3055)
   t51 = (v3351 | v3284)
   t52 = concat(0x0, ((v3416 == 1) ? 0x1 : 0x0))
   t53 = (v3422 ^ v3420)
   t54 = (v3424 * v3420)
   t55 = (v3435 >> 0x3c)
   t56 = (v3444 >> 0x20)
   t57 = (v3446 >> (zext<64>(extract<7:0>(v3437)) & 0x3f))
   t58 = (v3453 ^ v3431)
   t59 = (v3460 * v3420)
   t60 = (v3467 ^ v3271)
   t61 = concat(0x0, ((v3486 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v3492)
   t63 = (v3532 * v3500)
   t64 = (v3549 - v3557)
   t65 = (v3569 + v3561)
   t66 = (v3205 * v3500)
   t67 = (v3595 - v3579)
   t68 = (v3579 + v3583)
   t69 = (v3583 + v3557)
   t70 = (v3641 + v3649)
   t71 = (v3597 - v3557)
   t72 = (v3716 - v3649)
   t73 = (v3161 ^ v3824)
   t74 = (v3826 * v3824)
   t75 = (v3837 >> 0x3c)
   t76 = (v3846 >> 0x20)
   t77 = (v3848 >> (zext<64>(extract<7:0>(v3839)) & 0x3f))
   t78 = (v3855 ^ v3833)
   t79 = (v3862 * v3824)
   t80 = (v3869 ^ v3271)
   t81 = (v3884 ^ v3882)
   t82 = (v3886 * v3882)
   t83 = (v3897 >> 0x3c)
   t84 = (v3906 >> 0x20)
   t85 = (v3908 >> (zext<64>(extract<7:0>(v3899)) & 0x3f))
   t86 = (v3922 + v3873)
   t87 = (v3915 ^ v3893)
   t88 = (v3932 * v3882)
   t89 = (v3945 ^ v3943)
   t90 = (v3947 * v3943)
   t91 = (v3958 >> 0x3c)
   t92 = (v3967 >> 0x20)
   t93 = (v3969 >> (zext<64>(extract<7:0>(v3960)) & 0x3f))
   t94 = (v3976 ^ v3954)
   t95 = (v3983 * v3943)
   t96 = (v3990 ^ v3939)
   t97 = (v4001 ^ v3994)
   t98 = (v4012 ^ v4010)
   t99 = (v4014 * v4010)
  t100 = (v4025 >> 0x3c)
  t101 = (v4034 >> 0x20)
  t102 = (v4036 >> (zext<64>(extract<7:0>(v4027)) & 0x3f))
  t103 = (v4043 ^ v4021)
  t104 = (v4050 * v4010)
  t105 = (v4057 ^ v3939)
  t106 = (v4070 ^ v4068)
  t107 = (v4072 * v4068)
  t108 = (v4083 >> 0x3c)
  t109 = (v4105 >> 0x20)
  t110 = (v4107 >> (zext<64>(extract<7:0>(v4085)) & 0x3f))
  t111 = (v4121 ^ v4061)
  t112 = (v4123 | v4003)
  t113 = (v4114 ^ v4079)
  t114 = (v4137 * v4068)
  t115 = (v4144 ^ v3939)
  t116 = (v4155 ^ v4148)
  t117 = (v3924 * v3493)
  t118 = (v4218 - v4181)
  t119 = (v4157 | v4130)
  t120 = concat(0x0, ((v4237 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v4243)
  t122 = (v4266 ^ v4264)
  t123 = (v4268 * v4264)
  t124 = (v4279 >> 0x3c)
  t125 = (v4288 >> 0x20)
  t126 = (v4290 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
  t127 = (v4297 ^ v4275)
  t128 = (v4304 * v4264)
  t129 = (v4311 ^ v3939)
  t130 = (v4228 + v4181)
  t131 = (v4315 - v4322)
  t132 = (v4338 + v4330)
  t133 = (v4352 ^ v4350)
  t134 = (v4354 * v4350)
  t135 = (v4365 >> 0x3c)
  t136 = (v4374 >> 0x20)
  t137 = (v4376 >> (zext<64>(extract<7:0>(v4367)) & 0x3f))
  t138 = (v4340 * v4251)
  t139 = (v4390 + v4322)
  t140 = (v4383 ^ v4361)
  t141 = (v4402 * v4350)
  t142 = (v4415 ^ v4413)
  t143 = (v4417 * v4413)
  t144 = (v4428 >> 0x3c)
  t145 = (v4437 >> 0x20)
  t146 = (v4439 >> (zext<64>(extract<7:0>(v4430)) & 0x3f))
  t147 = (v4446 ^ v4424)
  t148 = (v4453 * v4413)
  t149 = (v4460 ^ v4409)
  t150 = (v4473 ^ v4471)
  t151 = (v4475 * v4471)
  t152 = (v4486 >> 0x3c)
  t153 = (v4495 >> 0x20)
  t154 = (v4497 >> (zext<64>(extract<7:0>(v4488)) & 0x3f))
  t155 = (v4511 ^ v4464)
  t156 = (v4504 ^ v4482)
  t157 = (v4533 * v4471)
  t158 = (v4540 ^ v4409)
  t159 = (v4553 ^ v4551)
  t160 = (v4555 * v4551)
  t161 = (v4566 >> 0x3c)
  t162 = (v4575 >> 0x20)
  t163 = (v4577 >> (zext<64>(extract<7:0>(v4568)) & 0x3f))
  t164 = (v4591 ^ v4544)
  t165 = (v4584 ^ v4562)
  t166 = (v4613 * v4551)
  t167 = (v4620 ^ v4409)
  t168 = (v4631 ^ v4624)
  t169 = (v4664 - v4394)
  t170 = (v4691 | v4520)
  t171 = (v4693 | v4640)
  t172 = concat(0x0, ((v4705 == 1) ? 0x1 : 0x0))
  t173 = (v4733 ^ v4731)
  t174 = (v4735 * v4731)
  t175 = (v4746 >> 0x3c)
  t176 = (v4755 >> 0x20)
  t177 = (v4757 >> (zext<64>(extract<7:0>(v4748)) & 0x3f))
  t178 = (v4764 ^ v4742)
  t179 = (v4771 * v4731)
  t180 = (v4778 ^ v4409)
  t181 = (v4782 - v4394)
  t182 = (v4805 + v4797)
  t183 = (v5172 - v5164)
  t184 = (v5300 - v4394)
  t185 = (v5334 + v5326)
  t186 = (v5164 + v5346)
  t187 = (v5375 + v5367)
  t188 = zext<?>(v5410)
  t189 = zext<?>(v5413)
  t190 = zext<?>(v5421)
  t191 = zext<?>(v5430)
  t192 = zext<?>(v5435)
  t193 = (v5444 >> 0x15)
  t194 = (v5453 >> 0x15)
  t195 = zext<?>(v5462)
  t196 = zext<?>(v5470)
  t197 = zext<?>(v5475)
  t198 = zext<?>(v5483)
  t199 = zext<?>(v5491)
  t200 = (v5499 >> 0x16)
  t201 = zext<?>(v5508)
  t202 = zext<?>(v5511)
  t203 = (v5521 >> 0x16)
  t204 = zext<?>(v5530)
  t205 = concat(0x0, (((~(v5548) & ~(v5552)) == 1) ? 0x1 : 0x0))
  t206 = concat(0x0, (((~(v5565) & ~(v5569)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v5573)
  t208 = zext<?>(v5584)
  t209 = zext<?>(v5592)
  t210 = zext<?>(v5601)
  t211 = zext<?>(v5610)
  t212 = (v5602 << 0x16)
  t213 = (v5492 | v5618)
  t214 = (v5408 >> 0x2b)
  t215 = (v5641 >> 0x2b)
  t216 = zext<?>(v5650)
  t217 = (v5658 >> 0x2c)
  t218 = (v5632 >> 0x2c)
  t219 = concat(0x0, (((~(v5683) & ~(v5687)) == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v5691)
  t221 = concat(0x0, ((v5712 == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v5716)
  t223 = zext<?>(v5724)
  t224 = concat(0x0, (((~(v5741) & ~(v5745)) == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v5749)
  t226 = zext<?>(v5758)
  t227 = concat(0x0, ((v5779 == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v5783)
  t229 = zext<?>(v5791)
  t230 = zext<?>(v5799)
  t231 = zext<?>(v5808)
  t232 = zext<?>(v5817)
  t233 = zext<?>(v5826)
  t234 = (v5625 & v5835)
  t235 = (v5827 << 0x2c)
  t236 = (v5837 - v4348)
  t237 = (v5851 + v5844)
  t238 = zext<?>(v5867)
  t239 = zext<?>(v5870)
  t240 = (v5871 + v5871)
  t241 = (v3880 + v5886)
  t242 = (v5888 - v5878)
  t243 = (v5859 * v3493)
  t244 = (v5890 & v5904)
  t245 = (v5913 >> 0x24)
  t246 = (v3880 >> 0x23)
  t247 = zext<?>(v5929)
  t248 = zext<?>(v5945)
  t249 = (v5892 & v5904)
  t250 = zext<?>(v5969)
  t251 = zext<?>(v5978)
  t252 = (v5979 << 0x24)
  t253 = (v5954 - v4348)
  t254 = (v5994 + v5987)
  t255 = (v6002 - v5900)
  t256 = (v6018 + v5900)
  t257 = (v4348 + v6022)
  t258 = -(v6022)
  t259 = (v6103 * v6085)
  t260 = (v6111 + v6050)
  t261 = (v6404 - v6552)
  t262 = (v6609 * v6602)
  t263 = (v6617 + v6552)
  t264 = (v6406 - v6640)
  t265 = (v6656 + v6648)
  t266 = (v6658 * v6621)
  t267 = (v6720 | v6722)
  t268 = (v6724 | v6085)
  t269 = (v6738 * v6731)
  t270 = (v6744 + v6740)
  t271 = (v6746 * v3146)
  t272 = (v6758 | v4513)
  t273 = (v6666 + v6672)
  t274 = (v6775 - v6421)
  t275 = concat(extract<63:8>(v6648), 0x1)
  t276 = (v6760 | v4593)
  t277 = concat(extract<63:8>(v6767), ((v6801 == 0) ? 0x1 : 0x0))
  t278 = concat(extract<63:8>(v6767), (((v6801 == 0) ? 0x1 : 0x0) | 0x1))
  t279 = concat(extract<63:8>(v6767), ((((v6801 == 0) ? 0x1 : 0x0) | 0x1) & 0x31))
  t280 = zext<?>(v6890)
  t281 = (v6893 * v6779)
  t282 = (v6900 + v6777)
  t283 = (v6925 - v6923)
  t284 = (v6927 * v6722)
  t285 = (v6672 - v6923)
  t286 = (v6939 - v6935)
  t287 = (v6957 + v6935)
  t288 = (v6923 + v6961)
  t289 = -(v6961)
  t290 = (v6977 * v6085)
  t291 = (v6985 + v6969)
  t292 = (v7083 * v6722)
  t293 = (v7089 * v6722)
  t294 = (v7095 + v7091)
  t295 = (v7091 - v7105)
  t296 = (v7117 + v7109)
  t297 = (v7119 * v4244)
  t298 = (v7109 - v7127)
  t299 = (v7139 + v7131)
  t300 = (v7161 + v7153)
  t301 = (v7183 + v7175)
  t302 = (v7085 + v3770)
  t303 = (v7197 + v7105)
  t304 = (v7205 + v7127)
  t305 = (v7245 + v7237)
  t306 = (v7247 + v5389)
  t307 = (v7431 * v7429)
  t308 = (v7437 >> 0x20)
  t309 = (v7446 >> 0x3c)
  t310 = (v7439 >> (zext<64>(extract<7:0>(v7448)) & 0x3f))
  t311 = (v7455 ^ v7433)
  t312 = (v7462 * v7429)
  t313 = (v7469 ^ v7425)
  t314 = (v7493 * v7473)
  t315 = (v7499 ^ v7425)
  t316 = (v7501 ^ v7495)
  t317 = (v7473 * v7427)
  t318 = (v7519 - v7515)
  t319 = extract<63:56>(v2048)
  t320 = extract<55:48>(v2048)
  t321 = extract<47:40>(v2048)
  t322 = extract<39:32>(v2048)
  t323 = extract<31:24>(v2048)
  t324 = extract<23:16>(v2048)
  t325 = extract<15:8>(v2048)
  t326 = extract<63:56>(v2050)
  t327 = extract<55:48>(v2050)
  t328 = extract<47:40>(v2050)
  t329 = extract<39:32>(v2050)
  t330 = extract<31:24>(v2050)
  t331 = extract<23:16>(v2050)
  t332 = extract<15:8>(v2050)
  t333 = extract<63:56>(v2054)
  t334 = extract<55:48>(v2054)
  t335 = extract<47:40>(v2054)
  t336 = extract<39:32>(v2054)
  t337 = extract<31:24>(v2054)
  t338 = extract<23:16>(v2054)
  t339 = extract<15:8>(v2054)
  t340 = extract<63:56>(v2058)
  t341 = extract<55:48>(v2058)
  t342 = extract<47:40>(v2058)
  t343 = extract<39:32>(v2058)
  t344 = extract<31:24>(v2058)
  t345 = extract<23:16>(v2058)
  t346 = extract<15:8>(v2058)
  t347 = extract<63:56>(v2056)
  t348 = extract<55:48>(v2056)
  t349 = extract<47:40>(v2056)
  t350 = extract<39:32>(v2056)
  t351 = extract<31:24>(v2056)
  t352 = extract<23:16>(v2056)
  t353 = extract<15:8>(v2056)
  t354 = extract<63:56>(v2051)
  t355 = extract<55:48>(v2051)
  t356 = extract<47:40>(v2051)
  t357 = extract<39:32>(v2051)
  t358 = extract<31:24>(v2051)
  t359 = extract<23:16>(v2051)
  t360 = extract<15:8>(v2051)
  t361 = extract<63:56>(v2053)
  t362 = extract<55:48>(v2053)
  t363 = extract<47:40>(v2053)
  t364 = extract<39:32>(v2053)
  t365 = extract<31:24>(v2053)
  t366 = extract<23:16>(v2053)
  t367 = extract<15:8>(v2053)
  t368 = extract<63:56>(v2055)
  t369 = extract<55:48>(v2055)
  t370 = extract<47:40>(v2055)
  t371 = extract<39:32>(v2055)
  t372 = extract<31:24>(v2055)
  t373 = extract<23:16>(v2055)
  t374 = extract<15:8>(v2055)
  t375 = extract<63:56>(v2057)
  t376 = extract<55:48>(v2057)
  t377 = extract<47:40>(v2057)
  t378 = extract<39:32>(v2057)
  t379 = extract<31:24>(v2057)
  t380 = extract<23:16>(v2057)
  t381 = extract<15:8>(v2057)
  t382 = extract<63:56>(v2403)
  t383 = extract<55:48>(v2403)
  t384 = extract<47:40>(v2403)
  t385 = extract<39:32>(v2403)
  t386 = extract<31:24>(v2403)
  t387 = extract<23:16>(v2403)
  t388 = extract<15:8>(v2403)
  t389 = extract<63:56>(v2059)
  t390 = extract<55:48>(v2059)
  t391 = extract<47:40>(v2059)
  t392 = extract<39:32>(v2059)
  t393 = extract<31:24>(v2059)
  t394 = extract<23:16>(v2059)
  t395 = extract<15:8>(v2059)
  t396 = extract<63:56>(v2049)
  t397 = extract<55:48>(v2049)
  t398 = extract<47:40>(v2049)
  t399 = extract<39:32>(v2049)
  t400 = extract<31:24>(v2049)
  t401 = extract<23:16>(v2049)
  t402 = extract<15:8>(v2049)
  t403 = extract<31:0>(v2820)
  t404 = (v2824 & 0x3fffff)
  t405 = extract<31:0>((v2805 + v2820))
  t406 = (v2835 & 0x3fffff)
  t407 = extract<63:56>(v2820)
  t408 = extract<55:48>(v2820)
  t409 = extract<47:40>(v2820)
  t410 = extract<39:32>(v2820)
  t411 = extract<31:24>(v2820)
  t412 = extract<23:16>(v2820)
  t413 = extract<15:8>(v2820)
  t414 = extract<31:0>(v2870)
  t415 = (v2877 & 0x3fffff)
  t416 = (v2827 - v2838)
  t417 = (0x1800000 + extract<31:0>(v2903))
  t418 = (extract<31:0>(v2870) + v2907)
  t419 = (v2916 & 0x3fffff)
  t420 = (extract<31:0>(v2958) + 0x6)
  t421 = (v2880 - v2927)
  t422 = (v2907 & 0x3fffff)
  t423 = (extract<31:0>(v3005) & extract<31:0>(v2903))
  t424 = (v3007 | extract<31:0>(v2989))
  t425 = (v3015 + v2965)
  t426 = extract<63:56>(v3048)
  t427 = extract<55:48>(v3048)
  t428 = extract<47:40>(v3048)
  t429 = extract<39:32>(v3048)
  t430 = extract<31:24>(v3048)
  t431 = extract<23:16>(v3048)
  t432 = extract<15:8>(v3048)
  t433 = extract<63:56>(v3146)
  t434 = extract<55:48>(v3146)
  t435 = extract<47:40>(v3146)
  t436 = extract<39:32>(v3146)
  t437 = extract<31:24>(v3146)
  t438 = extract<23:16>(v3146)
  t439 = extract<15:8>(v3146)
  t440 = extract<7:0>(v3146)
  t441 = zext<?>(v3159)
  t442 = extract<63:56>(v3368)
  t443 = extract<55:48>(v3368)
  t444 = extract<47:40>(v3368)
  t445 = extract<39:32>(v3368)
  t446 = extract<31:24>(v3368)
  t447 = extract<23:16>(v3368)
  t448 = extract<15:8>(v3368)
  t449 = (v3471 - v3478)
  t450 = (extract<31:0>(v3490) & extract<31:0>(v3418))
  t451 = extract<63:56>(v3493)
  t452 = extract<55:48>(v3493)
  t453 = extract<47:40>(v3493)
  t454 = extract<39:32>(v3493)
  t455 = extract<31:24>(v3492)
  t456 = extract<23:16>(v3492)
  t457 = extract<15:8>(v3492)
  t458 = extract<63:56>(v3607)
  t459 = extract<55:48>(v3607)
  t460 = extract<47:40>(v3607)
  t461 = extract<39:32>(v3607)
  t462 = extract<31:24>(v3607)
  t463 = extract<23:16>(v3607)
  t464 = extract<15:8>(v3607)
  t465 = extract<63:56>(v3626)
  t466 = extract<55:48>(v3626)
  t467 = extract<47:40>(v3626)
  t468 = extract<39:32>(v3626)
  t469 = extract<31:24>(v3626)
  t470 = extract<23:16>(v3626)
  t471 = extract<15:8>(v3626)
  t472 = extract<63:56>(v3653)
  t473 = extract<55:48>(v3653)
  t474 = extract<47:40>(v3653)
  t475 = extract<39:32>(v3653)
  t476 = extract<31:24>(v3653)
  t477 = extract<23:16>(v3653)
  t478 = extract<15:8>(v3653)
  t479 = (extract<31:0>(v4241) & 0x1)
  t480 = extract<63:56>(v4244)
  t481 = extract<55:48>(v4244)
  t482 = extract<47:40>(v4244)
  t483 = extract<39:32>(v4244)
  t484 = extract<31:24>(v4243)
  t485 = extract<23:16>(v4243)
  t486 = extract<15:8>(v4243)
  t487 = extract<63:56>(v4513)
  t488 = extract<55:48>(v4513)
  t489 = extract<47:40>(v4513)
  t490 = extract<39:32>(v4513)
  t491 = extract<31:24>(v4513)
  t492 = extract<23:16>(v4513)
  t493 = extract<15:8>(v4513)
  t494 = extract<63:56>(v4593)
  t495 = extract<55:48>(v4593)
  t496 = extract<47:40>(v4593)
  t497 = extract<39:32>(v4593)
  t498 = extract<31:24>(v4593)
  t499 = extract<23:16>(v4593)
  t500 = extract<15:8>(v4593)
  t501 = extract<63:56>(v4633)
  t502 = extract<55:48>(v4633)
  t503 = extract<47:40>(v4633)
  t504 = extract<39:32>(v4633)
  t505 = extract<31:24>(v4633)
  t506 = extract<23:16>(v4633)
  t507 = extract<15:8>(v4633)
  t508 = extract<63:56>(v5389)
  t509 = extract<55:48>(v5389)
  t510 = extract<47:40>(v5389)
  t511 = extract<39:32>(v5389)
  t512 = extract<31:24>(v5389)
  t513 = extract<23:16>(v5389)
  t514 = extract<15:8>(v5389)
  t515 = extract<31:0>(v5408)
  t516 = (v5410 & extract<31:0>(v3880))
  t517 = (v5413 + v5413)
  t518 = extract<31:0>((v5408 + v3880))
  t519 = (v5430 - v5421)
  t520 = (extract<31:0>(v5455) & extract<31:0>(v5446))
  t521 = (v5470 & 0x3fffff)
  t522 = (v5430 & 0x3fffff)
  t523 = (v5435 & 0x3fffff)
  t524 = extract<31:0>(v5501)
  t525 = (v5508 & 0x3fffff)
  t526 = (extract<31:0>(v5501) + extract<31:0>(v5523))
  t527 = (v5475 - v5483)
  t528 = (v5491 - v5483)
  t529 = (v5530 + extract<31:0>(v5554))
  t530 = (v5573 & 0x3fffff)
  t531 = (v5573 - v5462)
  t532 = (v5592 - extract<31:0>(v5571))
  t533 = (0x3fffff & v5601)
  t534 = (extract<31:0>(v5634) & extract<31:0>(v5643))
  t535 = (v5511 - v5584)
  t536 = (extract<31:0>(v5523) + extract<31:0>(v5554))
  t537 = (v5691 & 0x3fffff)
  t538 = (extract<31:0>(v5714) & extract<31:0>(v5554))
  t539 = (v5716 | extract<31:0>(v5689))
  t540 = (v5610 - v5584)
  t541 = (v5462 + extract<31:0>(v5571))
  t542 = -(v5749)
  t543 = (v5758 & 0x3fffff)
  t544 = (extract<31:0>(v5781) & extract<31:0>(v5571))
  t545 = (v5783 | extract<31:0>(v5747))
  t546 = (v5791 + v5650)
  t547 = (extract<31:0>(v5667) + extract<31:0>(v5660))
  t548 = (v5808 + v5724)
  t549 = (v5817 - v5799)
  t550 = extract<31:0>(v3880)
  t551 = (v5867 & 0xab729466)
  t552 = (extract<31:0>(v5922) & 0xc8bd229)
  t553 = (v5906 - v5886)
  t554 = (extract<31:0>(v5915) + zext<?>(v5939))
  t555 = (v5906 - v5954)
  t556 = (v5945 - (v5929 + zext<?>(v5963)))
  t557 = (v5969 + 0x645e914)
  t558 = extract<63:56>(v6085)
  t559 = extract<55:48>(v6085)
  t560 = extract<47:40>(v6085)
  t561 = extract<39:32>(v6085)
  t562 = extract<63:56>(v6408)
  t563 = extract<55:48>(v6408)
  t564 = extract<47:40>(v6408)
  t565 = extract<39:32>(v6408)
  t566 = extract<31:24>(v6408)
  t567 = extract<23:16>(v6408)
  t568 = extract<15:8>(v6408)
  t569 = extract<63:56>(v6805)
  t570 = extract<55:48>(v6805)
  t571 = extract<47:40>(v6805)
  t572 = extract<39:32>(v6805)
  t573 = extract<31:24>(v6805)
  t574 = extract<23:16>(v6805)
  t575 = extract<15:8>(v6805)
  t576 = extract<63:56>(v6115)
  t577 = extract<55:48>(v6115)
  t578 = extract<47:40>(v6115)
  t579 = extract<39:32>(v6115)
  t580 = extract<31:24>(v6115)
  t581 = extract<23:16>(v6115)
  t582 = extract<15:8>(v6115)
  t583 = extract<63:56>(v6623)
  t584 = extract<55:48>(v6623)
  t585 = extract<47:40>(v6623)
  t586 = extract<39:32>(v6623)
  t587 = extract<31:24>(v6623)
  t588 = extract<23:16>(v6623)
  t589 = extract<15:8>(v6623)
  t590 = extract<63:56>(v6767)
  t591 = extract<55:48>(v6767)
  t592 = extract<47:40>(v6767)
  t593 = extract<39:32>(v6767)
  t594 = extract<31:24>(v6767)
  t595 = extract<23:16>(v6767)
  t596 = extract<15:8>(v6767)
  t597 = extract<63:56>(v6754)
  t598 = extract<55:48>(v6754)
  t599 = extract<47:40>(v6754)
  t600 = extract<39:32>(v6754)
  t601 = extract<31:24>(v6754)
  t602 = extract<23:16>(v6754)
  t603 = extract<15:8>(v6754)
  t604 = ((((v6801 == 0) ? 0x1 : 0x0) | 0x1) & 0x31)
  t605 = zext<?>(v6889)
  t606 = extract<63:56>(v6904)
  t607 = extract<55:48>(v6904)
  t608 = extract<47:40>(v6904)
  t609 = extract<39:32>(v6904)
  t610 = extract<31:24>(v6904)
  t611 = extract<23:16>(v6904)
  t612 = extract<15:8>(v6904)
  t613 = extract<63:56>(v6989)
  t614 = extract<55:48>(v6989)
  t615 = extract<47:40>(v6989)
  t616 = extract<39:32>(v6989)
  t617 = extract<31:24>(v6989)
  t618 = extract<23:16>(v6989)
  t619 = extract<15:8>(v6989)
  t620 = extract<63:56>(v7301)
  t621 = extract<55:48>(v7301)
  t622 = extract<47:40>(v7301)
  t623 = extract<39:32>(v7301)
  t624 = extract<31:24>(v7301)
  t625 = extract<23:16>(v7301)
  t626 = extract<15:8>(v7301)
  t627 = extract<63:56>(v7309)
  t628 = extract<55:48>(v7309)
  t629 = extract<47:40>(v7309)
  t630 = extract<39:32>(v7309)
  t631 = extract<31:24>(v7309)
  t632 = extract<23:16>(v7309)
  t633 = extract<15:8>(v7309)
  t634 = extract<63:56>(v7341)
  t635 = extract<55:48>(v7341)
  t636 = extract<47:40>(v7341)
  t637 = extract<39:32>(v7341)
  t638 = extract<31:24>(v7341)
  t639 = extract<23:16>(v7341)
  t640 = extract<15:8>(v7341)
  t641 = extract<63:56>(v7339)
  t642 = extract<55:48>(v7339)
  t643 = extract<47:40>(v7339)
  t644 = extract<39:32>(v7339)
  t645 = extract<31:24>(v7339)
  t646 = extract<23:16>(v7339)
  t647 = extract<15:8>(v7339)
  t648 = extract<63:56>(v7295)
  t649 = extract<55:48>(v7295)
  t650 = extract<47:40>(v7295)
  t651 = extract<39:32>(v7295)
  t652 = extract<31:24>(v7295)
  t653 = extract<23:16>(v7295)
  t654 = extract<15:8>(v7295)
  t655 = extract<7:0>(v7521)
  t656 = (0x2 * extract<7:0>(v7521))
  t657 = (0x3 * extract<7:0>(v7521))
  t658 = (0x4 * extract<7:0>(v7521))
  t659 = (0x5 * extract<7:0>(v7521))
  t660 = (0x6 * extract<7:0>(v7521))
  t661 = (0x7 * extract<7:0>(v7521))
  t662 = (0x8 * extract<7:0>(v7521))
  t663 = (0x9 * extract<7:0>(v7521))
  t664 = (0xa * extract<7:0>(v7521))
  t665 = (0xb * extract<7:0>(v7521))
  t666 = (0xc * extract<7:0>(v7521))
  t667 = (0xd * extract<7:0>(v7521))
  t668 = (0xe * extract<7:0>(v7521))
  t669 = (0xf * extract<7:0>(v7521))
  t670 = (0x10 * extract<7:0>(v7521))
  t671 = (0x11 * extract<7:0>(v7521))
  t672 = (0x12 * extract<7:0>(v7521))
  t673 = (0x13 * extract<7:0>(v7521))
  t674 = (0x14 * extract<7:0>(v7521))
  t675 = (0x15 * extract<7:0>(v7521))
  t676 = (0x16 * extract<7:0>(v7521))
  t677 = (0x17 * extract<7:0>(v7521))
  t678 = (0x18 * extract<7:0>(v7521))
  t679 = (0x19 * extract<7:0>(v7521))
  t680 = (0x1a * extract<7:0>(v7521))
  t681 = (0x1b * extract<7:0>(v7521))
  t682 = (0x1c * extract<7:0>(v7521))
  t683 = (0x1d * extract<7:0>(v7521))
  t684 = (0x1e * extract<7:0>(v7521))
  t685 = (0x1f * extract<7:0>(v7521))
  t686 = (0x20 * extract<7:0>(v7521))
  t687 = (0x21 * extract<7:0>(v7521))
  t688 = (0x22 * extract<7:0>(v7521))
  t689 = (0x23 * extract<7:0>(v7521))
  t690 = (0x24 * extract<7:0>(v7521))
  t691 = (0x25 * extract<7:0>(v7521))
  t692 = (0x26 * extract<7:0>(v7521))
  t693 = (0x27 * extract<7:0>(v7521))
  t694 = (0x28 * extract<7:0>(v7521))
  t695 = (0x29 * extract<7:0>(v7521))
  t696 = (0x2a * extract<7:0>(v7521))
  t697 = (0x2b * extract<7:0>(v7521))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14015b02b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1429e621b: mov rbp, rsp
    rbp = v2783;

    // 0x1429e622a: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1429e6239: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1429e6246: mov esi, ecx
    rsi = t1;

    // 0x1429e6248: and esi, ebx
    rsi = t2;

    // 0x1429e624a: lea r11d, [r14 + rcx]
    r11 = t3;

    // 0x1429e624e: and r11d, ebx
    r11 = t4;

    // 0x1429e6251: mov rax, r14
    rax = v2805;

    // 0x1429e6258: mov rdi, rcx
    rdi = v2820;

    // 0x1429e625b: mov r9, rcx
    r9 = v2820;

    // 0x1429e6265: shr rdi, 0x16
    rdi = t5;

    // 0x1429e6269: mov edx, edi
    rdx = t6;

    // 0x1429e626b: and edx, ebx
    rdx = t7;

    // 0x1429e6272: seta cl
    rcx = t8;

    // 0x1429e6275: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x1429e627d: add eax, ecx
    rax = t9;

    // 0x1429e627f: add edi, eax
    rdi = t10;

    // 0x1429e6281: mov esi, edi
    rsi = t10;

    // 0x1429e6283: and esi, ebx
    rsi = t11;

    // 0x1429e6285: shl rdi, 0x16
    rdi = t12;

    // 0x1429e6289: or r11, rdi
    r11 = t13;

    // 0x1429e628c: mov rdi, r14
    rdi = v2805;

    // 0x1429e6293: shr r9, 0x2c
    r9 = t14;

    // 0x1429e6297: add r9d, edi
    r9 = t15;

    // 0x1429e629e: seta dil
    rdi = t16;

    // 0x1429e62a9: sete dl
    rdx = t17;

    // 0x1429e62ac: and edx, ecx
    rdx = t18;

    // 0x1429e62ae: or edx, edi
    rdx = t19;

    // 0x1429e62b0: add edx, r9d
    rdx = t20;

    // 0x1429e62b3: shl rdx, 0x2c
    rdx = t21;

    // 0x1429e62c1: and r11, rax
    r11 = t22;

    // 0x1429e62c4: or r11, rdx
    r11 = t23;

    // 0x1429e62c7: mov r15, r11
    r15 = v3048;

    // 0x1429e630f: mov rdi, r10
    rdi = v2807;

    // 0x1429e6318: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1429e6327: movzx edx, cl
    rdx = t24;

    // 0x1429e6334: mov r11, rdx
    r11 = v3161;

    // 0x1429e6337: xor r11, r9
    r11 = t25;

    // 0x1429e633a: imul r11, r9
    r11 = t26;

    // 0x1429e633e: mov rcx, r11
    rcx = v3174;

    // 0x1429e6341: shr rcx, 0x3c
    rcx = t27;

    // 0x1429e6345: mov r10, r11
    r10 = v3174;

    // 0x1429e6348: shr r10, 0x20
    r10 = t28;

    // 0x1429e634c: shr r10, cl
    r10 = t29;

    // 0x1429e635c: xor r10, r11
    r10 = t30;

    // 0x1429e635f: imul r10, r9
    r10 = t31;

    // 0x1429e636d: mov r11, rdx
    r11 = v3161;

    // 0x1429e6370: xor r11, r9
    r11 = t32;

    // 0x1429e6373: imul r11, r9
    r11 = t33;

    // 0x1429e6377: mov rcx, r11
    rcx = v3235;

    // 0x1429e637a: shr rcx, 0x3c
    rcx = t34;

    // 0x1429e637e: mov rsi, r11
    rsi = v3235;

    // 0x1429e6381: shr rsi, 0x20
    rsi = t35;

    // 0x1429e6385: shr rsi, cl
    rsi = t36;

    // 0x1429e6388: xor rsi, r11
    rsi = t37;

    // 0x1429e638b: imul rsi, r9
    rsi = t38;

    // 0x1429e638f: xor r10, rsi
    r10 = t39;

    // 0x1429e639c: xor r9, r10
    r9 = t40;

    // 0x1429e63a9: mov r11, rdx
    r11 = v3161;

    // 0x1429e63ac: xor r11, r10
    r11 = t41;

    // 0x1429e63af: imul r11, r10
    r11 = t42;

    // 0x1429e63b3: mov rcx, r11
    rcx = v3302;

    // 0x1429e63b6: shr rcx, 0x3c
    rcx = t43;

    // 0x1429e63ba: mov rbx, r11
    rbx = v3302;

    // 0x1429e63bd: shr rbx, 0x20
    rbx = t44;

    // 0x1429e63c1: shr rbx, cl
    rbx = t45;

    // 0x1429e63c4: xor rbx, r11
    rbx = t46;

    // 0x1429e63c7: imul rbx, r10
    rbx = t47;

    // 0x1429e63cb: xor rbx, rsi
    rbx = t48;

    // 0x1429e63d8: xor rcx, rbx
    rcx = t49;

    // 0x1429e63e2: sub r10, r15
    r10 = t50;

    // 0x1429e63e5: imul r10, r8
    r10 = v3360;

    // 0x1429e63fe: or rcx, r9
    rcx = t51;

    // 0x1429e6401: sete bl
    rbx = t52;

    // 0x1429e640e: mov r10, rdx
    r10 = v3161;

    // 0x1429e6411: xor r10, r9
    r10 = t53;

    // 0x1429e6414: imul r10, r9
    r10 = t54;

    // 0x1429e6418: mov rcx, r10
    rcx = v3431;

    // 0x1429e641b: shr rcx, 0x3c
    rcx = t55;

    // 0x1429e641f: mov r11, r10
    r11 = v3431;

    // 0x1429e6422: shr r11, 0x20
    r11 = t56;

    // 0x1429e6426: shr r11, cl
    r11 = t57;

    // 0x1429e6429: xor r11, r10
    r11 = t58;

    // 0x1429e642c: imul r11, r9
    r11 = t59;

    // 0x1429e6430: xor r11, rsi
    r11 = t60;

    // 0x1429e6445: sete cl
    rcx = t61;

    // 0x1429e6448: and ecx, ebx
    rcx = t62;

    // 0x1429e644a: mov r10, rcx
    r10 = v3493;

    // 0x1429e647e: imul rcx, r10
    rcx = t63;

    // 0x1429e6482: sub r9, rcx
    r9 = t64;

    // 0x1429e648f: add rdi, r9
    rdi = t65;

    // 0x1429e6492: imul rax, r10
    rax = t66;

    // 0x1429e64a7: mov rbx, r10
    rbx = v3587;

    // 0x1429e64aa: mov r11, r10
    r11 = v3587;

    // 0x1429e64ad: sub rbx, rax
    rbx = t67;

    // 0x1429e64b0: add rax, r9
    rax = t68;

    // 0x1429e64ba: imul rbx, r8
    rbx = v3599;

    // 0x1429e64c5: add r9, rcx
    r9 = t69;

    // 0x1429e64c8: imul rdi, r8
    rdi = v3571;

    // 0x1429e64cc: add r9, rdi
    r9 = t70;

    // 0x1429e64fd: sub r11, rcx
    r11 = t71;

    // 0x1429e6500: sub r11, rdi
    r11 = t72;

    // 0x1429e6503: mov rax, r11
    rax = v3724;

    // 0x1429e6530: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1429e654f: imul r9, r8
    r9 = v3762;

    // 0x1429e6567: xor rdx, r9
    rdx = t73;

    // 0x1429e656a: imul rdx, r9
    rdx = t74;

    // 0x1429e656e: mov rcx, rdx
    rcx = v3833;

    // 0x1429e6571: shr rcx, 0x3c
    rcx = t75;

    // 0x1429e6575: mov rdi, rdx
    rdi = v3833;

    // 0x1429e6578: shr rdi, 0x20
    rdi = t76;

    // 0x1429e657c: shr rdi, cl
    rdi = t77;

    // 0x1429e657f: xor rdi, rdx
    rdi = t78;

    // 0x1429e6582: imul rdi, r9
    rdi = t79;

    // 0x1429e6586: xor rdi, rsi
    rdi = t80;

    // 0x1429e6589: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x1429e659b: mov rbx, r9
    rbx = v3880;

    // 0x1429e659e: xor rbx, r11
    rbx = t81;

    // 0x1429e65a1: imul rbx, r11
    rbx = t82;

    // 0x1429e65a5: mov rcx, rbx
    rcx = v3893;

    // 0x1429e65a8: shr rcx, 0x3c
    rcx = t83;

    // 0x1429e65ac: mov rdx, rbx
    rdx = v3893;

    // 0x1429e65af: shr rdx, 0x20
    rdx = t84;

    // 0x1429e65b3: shr rdx, cl
    rdx = t85;

    // 0x1429e65c0: add rsi, rdi
    rsi = t86;

    // 0x1429e65c3: xor rdx, rbx
    rdx = t87;

    // 0x1429e65c6: imul rdx, r11
    rdx = t88;

    // 0x1429e65d4: mov r11, r9
    r11 = v3880;

    // 0x1429e65d7: xor r11, rdi
    r11 = t89;

    // 0x1429e65da: imul r11, rdi
    r11 = t90;

    // 0x1429e65de: mov rcx, r11
    rcx = v3954;

    // 0x1429e65e1: shr rcx, 0x3c
    rcx = t91;

    // 0x1429e65e5: mov rbx, r11
    rbx = v3954;

    // 0x1429e65e8: shr rbx, 0x20
    rbx = t92;

    // 0x1429e65ec: shr rbx, cl
    rbx = t93;

    // 0x1429e65ef: xor rbx, r11
    rbx = t94;

    // 0x1429e65f2: imul rbx, rdi
    rbx = t95;

    // 0x1429e65f6: xor rbx, rdx
    rbx = t96;

    // 0x1429e6603: xor rdi, rbx
    rdi = t97;

    // 0x1429e6610: mov r15, r9
    r15 = v3880;

    // 0x1429e6613: xor r15, rbx
    r15 = t98;

    // 0x1429e6616: imul r15, rbx
    r15 = t99;

    // 0x1429e661a: mov rcx, r15
    rcx = v4021;

    // 0x1429e661d: shr rcx, 0x3c
    rcx = t100;

    // 0x1429e6621: mov r11, r15
    r11 = v4021;

    // 0x1429e6624: shr r11, 0x20
    r11 = t101;

    // 0x1429e6628: shr r11, cl
    r11 = t102;

    // 0x1429e662b: xor r11, r15
    r11 = t103;

    // 0x1429e662e: imul r11, rbx
    r11 = t104;

    // 0x1429e6632: xor r11, rdx
    r11 = t105;

    // 0x1429e663f: mov r15, r9
    r15 = v3880;

    // 0x1429e6642: xor r15, rbx
    r15 = t106;

    // 0x1429e6645: imul r15, rbx
    r15 = t107;

    // 0x1429e6649: mov rcx, r15
    rcx = v4079;

    // 0x1429e664c: shr rcx, 0x3c
    rcx = t108;

    // 0x1429e6650: mov r10, r12
    r10 = v2673;

    // 0x1429e6657: mov r12, r15
    r12 = v4079;

    // 0x1429e665a: shr r12, 0x20
    r12 = t109;

    // 0x1429e665e: shr r12, cl
    r12 = t110;

    // 0x1429e666b: xor rcx, r11
    rcx = t111;

    // 0x1429e666e: or rcx, rdi
    rcx = t112;

    // 0x1429e6671: xor r12, r15
    r12 = t113;

    // 0x1429e6674: imul r12, rbx
    r12 = t114;

    // 0x1429e6678: xor r12, rdx
    r12 = t115;

    // 0x1429e6685: xor rdi, r12
    rdi = t116;

    // 0x1429e6688: mov r12, qword ptr [rbp - 0x10]
    r12 = v3703;

    // 0x1429e6697: imul rsi, qword ptr [rbp - 0x48]
    rsi = t117;

    // 0x1429e66b8: sub rbx, rsi
    rbx = t118;

    // 0x1429e66bb: imul rbx, rax
    rbx = v4220;

    // 0x1429e66bf: or rdi, rcx
    rdi = t119;

    // 0x1429e66c7: sete al
    rax = t120;

    // 0x1429e66ca: and eax, r8d
    rax = t121;

    // 0x1429e66cd: mov r8, rax
    r8 = v4244;

    // 0x1429e66de: mov rdi, r9
    rdi = v3880;

    // 0x1429e66e1: xor rdi, rax
    rdi = t122;

    // 0x1429e66e4: imul rdi, rax
    rdi = t123;

    // 0x1429e66e8: mov rcx, rdi
    rcx = v4275;

    // 0x1429e66eb: shr rcx, 0x3c
    rcx = t124;

    // 0x1429e66ef: mov r11, rdi
    r11 = v4275;

    // 0x1429e66f2: shr r11, 0x20
    r11 = t125;

    // 0x1429e66f6: shr r11, cl
    r11 = t126;

    // 0x1429e66f9: xor r11, rdi
    r11 = t127;

    // 0x1429e66fc: imul r11, rax
    r11 = t128;

    // 0x1429e6700: xor r11, rdx
    r11 = t129;

    // 0x1429e6703: add rbx, rsi
    rbx = t130;

    // 0x1429e6706: sub r11, rbx
    r11 = t131;

    // 0x1429e6713: add rdi, r11
    rdi = t132;

    // 0x1429e6716: mov r11, qword ptr [r10 + 8]
    r11 = v2048;

    // 0x1429e6724: mov rsi, r11
    rsi = v4348;

    // 0x1429e6727: xor rsi, rdx
    rsi = t133;

    // 0x1429e672a: imul rsi, rdx
    rsi = t134;

    // 0x1429e672e: mov rcx, rsi
    rcx = v4361;

    // 0x1429e6731: shr rcx, 0x3c
    rcx = t135;

    // 0x1429e6735: mov rax, rsi
    rax = v4361;

    // 0x1429e6738: shr rax, 0x20
    rax = t136;

    // 0x1429e673c: shr rax, cl
    rax = t137;

    // 0x1429e673f: imul rdi, r8
    rdi = t138;

    // 0x1429e6743: add rdi, rbx
    rdi = t139;

    // 0x1429e6746: xor rax, rsi
    rax = t140;

    // 0x1429e6749: imul rax, rdx
    rax = t141;

    // 0x1429e6757: mov rbx, r11
    rbx = v4348;

    // 0x1429e675a: xor rbx, rdx
    rbx = t142;

    // 0x1429e675d: imul rbx, rdx
    rbx = t143;

    // 0x1429e6761: mov rcx, rbx
    rcx = v4424;

    // 0x1429e6764: shr rcx, 0x3c
    rcx = t144;

    // 0x1429e6768: mov rsi, rbx
    rsi = v4424;

    // 0x1429e676b: shr rsi, 0x20
    rsi = t145;

    // 0x1429e676f: shr rsi, cl
    rsi = t146;

    // 0x1429e6772: xor rsi, rbx
    rsi = t147;

    // 0x1429e6775: imul rsi, rdx
    rsi = t148;

    // 0x1429e6779: xor rsi, rax
    rsi = t149;

    // 0x1429e6786: mov r15, r11
    r15 = v4348;

    // 0x1429e6789: xor r15, rbx
    r15 = t150;

    // 0x1429e678c: imul r15, rbx
    r15 = t151;

    // 0x1429e6790: mov rcx, r15
    rcx = v4482;

    // 0x1429e6793: shr rcx, 0x3c
    rcx = t152;

    // 0x1429e6797: mov rdx, r15
    rdx = v4482;

    // 0x1429e679a: shr rdx, 0x20
    rdx = t153;

    // 0x1429e679e: shr rdx, cl
    rdx = t154;

    // 0x1429e67ab: xor rcx, rsi
    rcx = t155;

    // 0x1429e67ae: mov r8, rcx
    r8 = v4513;

    // 0x1429e67b8: xor rdx, r15
    rdx = t156;

    // 0x1429e67bb: imul rdx, rbx
    rdx = t157;

    // 0x1429e67bf: xor rdx, rax
    rdx = t158;

    // 0x1429e67cc: mov rbx, r11
    rbx = v4348;

    // 0x1429e67cf: xor rbx, rsi
    rbx = t159;

    // 0x1429e67d2: imul rbx, rsi
    rbx = t160;

    // 0x1429e67d6: mov rcx, rbx
    rcx = v4562;

    // 0x1429e67d9: shr rcx, 0x3c
    rcx = t161;

    // 0x1429e67dd: mov r15, rbx
    r15 = v4562;

    // 0x1429e67e0: shr r15, 0x20
    r15 = t162;

    // 0x1429e67e4: shr r15, cl
    r15 = t163;

    // 0x1429e67f1: xor rcx, rdx
    rcx = t164;

    // 0x1429e67f4: mov rdx, rcx
    rdx = v4593;

    // 0x1429e67fe: xor r15, rbx
    r15 = t165;

    // 0x1429e6801: imul r15, rsi
    r15 = t166;

    // 0x1429e6805: xor r15, rax
    r15 = t167;

    // 0x1429e6812: xor rcx, r15
    rcx = t168;

    // 0x1429e6815: mov rbx, rcx
    rbx = v4633;

    // 0x1429e681f: mov r10, r12
    r10 = v4164;

    // 0x1429e6832: sub rsi, rdi
    rsi = t169;

    // 0x1429e6840: mov rcx, rdx
    rcx = v4600;

    // 0x1429e6843: or rcx, r8
    rcx = t170;

    // 0x1429e6846: or rcx, rbx
    rcx = t171;

    // 0x1429e684e: sete cl
    rcx = t172;

    // 0x1429e6854: mov r8, rcx
    r8 = v4711;

    // 0x1429e6865: mov r10, r11
    r10 = v4348;

    // 0x1429e6868: xor r10, rdx
    r10 = t173;

    // 0x1429e686b: imul r10, rdx
    r10 = t174;

    // 0x1429e686f: mov rcx, r10
    rcx = v4742;

    // 0x1429e6872: shr rcx, 0x3c
    rcx = t175;

    // 0x1429e6876: mov rbx, r10
    rbx = v4742;

    // 0x1429e6879: shr rbx, 0x20
    rbx = t176;

    // 0x1429e687d: shr rbx, cl
    rbx = t177;

    // 0x1429e6880: xor rbx, r10
    rbx = t178;

    // 0x1429e6883: imul rbx, rdx
    rbx = t179;

    // 0x1429e6887: xor rbx, rax
    rbx = t180;

    // 0x1429e688a: sub rbx, rdi
    rbx = t181;

    // 0x1429e688d: sub rbx, rsi
    rbx = v4789;

    // 0x1429e689a: add rdx, rbx
    rdx = t182;

    // 0x1429e68ad: mov r8, r13
    r8 = v2905;

    // 0x1429e68e1: mov r15, r14
    r15 = v2805;

    // 0x1429e68eb: mov rcx, r15
    rcx = v4903;

    // 0x1429e68f2: mov rbx, r15
    rbx = v4903;

    // 0x1429e6906: mov r13, r14
    r13 = v2805;

    // 0x1429e6910: mov rcx, r13
    rcx = v4943;

    // 0x1429e6917: mov rax, r13
    rax = v4943;

    // 0x1429e6949: mov r15, r14
    r15 = v2805;

    // 0x1429e6953: mov rcx, r15
    rcx = v5021;

    // 0x1429e695a: mov r12, r15
    r12 = v5021;

    // 0x1429e6985: mov r12, r14
    r12 = v2805;

    // 0x1429e698f: mov rcx, r12
    rcx = v5088;

    // 0x1429e6996: mov r13, r12
    r13 = v5088;

    // 0x1429e69bd: mov r8, qword ptr [rbp - 0x10]
    r8 = v4879;

    // 0x1429e69c8: add r10, rdi
    r10 = v4394;

    // 0x1429e69d5: sub rbx, r10
    rbx = t183;

    // 0x1429e69ff: mov rcx, r14
    rcx = v5224;

    // 0x1429e6a06: mov r13, r14
    r13 = v5224;

    // 0x1429e6a28: mov rax, r13
    rax = v5282;

    // 0x1429e6a2b: sub rax, rdi
    rax = t184;

    // 0x1429e6a2e: sub rax, rsi
    rax = v5302;

    // 0x1429e6a31: sub rax, rdx
    rax = v5310;

    // 0x1429e6a34: sub rax, rbx
    rax = v5318;

    // 0x1429e6a41: add rcx, rax
    rcx = t185;

    // 0x1429e6a44: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2673;

    // 0x1429e6a48: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x1429e6a4f: add r10, rax
    r10 = t186;

    // 0x1429e6a52: add r10, rbx
    r10 = v5359;

    // 0x1429e6a5f: add rax, r10
    rax = t187;

    // 0x1429e6a66: add rax, rcx
    rax = v5377;

    // 0x1429e6a6d: mov rax, qword ptr [rdx + 0x158]
    rax = v2059;

    // 0x1429e6a74: mov ecx, eax
    rcx = t188;

    // 0x1429e6a76: and ecx, r9d
    rcx = t189;

    // 0x1429e6a79: add ecx, ecx
    rcx = t190;

    // 0x1429e6a7b: lea edx, [rax + r9]
    rdx = t191;

    // 0x1429e6a7f: mov edi, edx
    rdi = t191;

    // 0x1429e6a81: sub edx, ecx
    rdx = t192;

    // 0x1429e6a83: mov rsi, r9
    rsi = v3880;

    // 0x1429e6a86: shr rsi, 0x15
    rsi = t193;

    // 0x1429e6a8a: mov rcx, rax
    rcx = v5408;

    // 0x1429e6a8d: shr rcx, 0x15
    rcx = t194;

    // 0x1429e6a91: and ecx, esi
    rcx = t195;

    // 0x1429e6a93: mov esi, eax
    rsi = t196;

    // 0x1429e6a9a: and esi, ebx
    rsi = t197;

    // 0x1429e6a9c: and edi, ebx
    rdi = t198;

    // 0x1429e6a9e: and edx, ebx
    rdx = t199;

    // 0x1429e6aa0: mov r12, rax
    r12 = v5408;

    // 0x1429e6aa3: shr r12, 0x16
    r12 = t200;

    // 0x1429e6aa7: mov r10d, r12d
    r10 = t201;

    // 0x1429e6aaa: and r10d, ebx
    r10 = t202;

    // 0x1429e6ab3: mov r8, r9
    r8 = v3880;

    // 0x1429e6ab6: shr r8, 0x16
    r8 = t203;

    // 0x1429e6aba: add r12d, r8d
    r12 = t204;

    // 0x1429e6ac1: seta bl
    rbx = t205;

    // 0x1429e6ac8: seta sil
    rsi = t206;

    // 0x1429e6acc: add r12d, ebx
    r12 = t207;

    // 0x1429e6acf: mov r15d, r12d
    r15 = t207;

    // 0x1429e6ad2: and r15d, r14d
    r15 = t208;

    // 0x1429e6ad5: sub r12d, ecx
    r12 = t209;

    // 0x1429e6ad8: sub r12d, esi
    r12 = t210;

    // 0x1429e6adb: and r14d, r12d
    r14 = t211;

    // 0x1429e6ade: shl r12, 0x16
    r12 = t212;

    // 0x1429e6ae2: or rdx, r12
    rdx = t213;

    // 0x1429e6ae5: mov rdi, rax
    rdi = v5408;

    // 0x1429e6ae8: shr rax, 0x2b
    rax = t214;

    // 0x1429e6aec: mov r12, r9
    r12 = v3880;

    // 0x1429e6aef: shr r12, 0x2b
    r12 = t215;

    // 0x1429e6af3: and eax, r12d
    rax = t216;

    // 0x1429e6af6: mov r12, r9
    r12 = v3880;

    // 0x1429e6af9: shr r12, 0x2c
    r12 = t217;

    // 0x1429e6afd: shr rdi, 0x2c
    rdi = t218;

    // 0x1429e6b07: seta r13b
    r13 = t219;

    // 0x1429e6b0b: add r8d, ebx
    r8 = t220;

    // 0x1429e6b18: sete r10b
    r10 = t221;

    // 0x1429e6b1c: and r10d, ebx
    r10 = t222;

    // 0x1429e6b1f: or r10d, r13d
    r10 = t223;

    // 0x1429e6b27: seta bl
    rbx = t224;

    // 0x1429e6b2a: add ecx, esi
    rcx = t225;

    // 0x1429e6b2c: neg ecx
    rcx = t226;

    // 0x1429e6b37: sete r8b
    r8 = t227;

    // 0x1429e6b3b: and r8d, esi
    r8 = t228;

    // 0x1429e6b3e: or r8d, ebx
    r8 = t229;

    // 0x1429e6b41: add r8d, eax
    r8 = t230;

    // 0x1429e6b44: add edi, r12d
    rdi = t231;

    // 0x1429e6b47: add edi, r10d
    rdi = t232;

    // 0x1429e6b4a: sub edi, r8d
    rdi = t233;

    // 0x1429e6b57: and rdx, rax
    rdx = t234;

    // 0x1429e6b5a: shl rdi, 0x2c
    rdi = t235;

    // 0x1429e6b5e: sub rdx, r11
    rdx = t236;

    // 0x1429e6b61: add rdx, rdi
    rdx = t237;

    // 0x1429e6b64: mov eax, r9d
    rax = t238;

    // 0x1429e6b67: and eax, 0xab729466
    rax = t239;

    // 0x1429e6b6c: add rax, rax
    rax = t240;

    // 0x1429e6b79: lea r8, [r9 + rcx]
    r8 = t241;

    // 0x1429e6b7d: mov rsi, r8
    rsi = v5888;

    // 0x1429e6b80: sub r8, rax
    r8 = t242;

    // 0x1429e6b83: imul rdx, qword ptr [rbp - 0x48]
    rdx = t243;

    // 0x1429e6b92: and rsi, rbx
    rsi = t244;

    // 0x1429e6b95: mov rax, r9
    rax = v3880;

    // 0x1429e6b98: shr rax, 0x24
    rax = t245;

    // 0x1429e6b9c: shr r9, 0x23
    r9 = t246;

    // 0x1429e6ba0: and r9d, 0xc8bd229
    r9 = t247;

    // 0x1429e6baa: adc eax, 0
    rax = t248;

    // 0x1429e6bad: and r8, rbx
    r8 = t249;

    // 0x1429e6bb3: sbb eax, r9d
    rax = t250;

    // 0x1429e6bb6: add eax, 0x645e914
    rax = t251;

    // 0x1429e6bbb: shl rax, 0x24
    rax = t252;

    // 0x1429e6bbf: sub r8, r11
    r8 = t253;

    // 0x1429e6bc2: add r8, rax
    r8 = t254;

    // 0x1429e6bc5: sub r8, rdx
    r8 = t255;

    // 0x1429e6bc8: imul r8, qword ptr [rbp - 0x58]
    r8 = v6010;

    // 0x1429e6bcd: add r8, rdx
    r8 = t256;

    // 0x1429e6bd0: mov rax, qword ptr [rbp - 0x20]
    rax = v4711;

    // 0x1429e6bd4: or rax, qword ptr [rbp - 0x18]
    rax = v4674;

    // 0x1429e6bdc: add r11, r8
    r11 = t257;

    // 0x1429e6bdf: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5182;

    // 0x1429e6be3: or rcx, qword ptr [rbp - 0x10]
    rcx = v5253;

    // 0x1429e6beb: or rax, rcx
    rax = v6060;

    // 0x1429e6bee: or rax, qword ptr [rbp - 0x40]
    rax = v4244;

    // 0x1429e6bf6: neg r8
    r8 = t258;

    // 0x1429e6bf9: imul r8, rax
    r8 = t259;

    // 0x1429e6bfd: add r8, r11
    r8 = t260;

    // 0x1429e6c00: mov r13, qword ptr [rbp - 0x38]
    r13 = v2673;

    // 0x1429e6c04: mov r15, qword ptr [r13 + 0xf0]
    r15 = v2406;

    // 0x1429e6c10: mov r10, r15
    r10 = v6125;

    // 0x1429e6c16: mov r14, r15
    r14 = v6125;

    // 0x1429e6c2b: mov rcx, r9
    rcx = v6165;

    // 0x1429e6c39: mov rdi, rax
    rdi = v6178;

    // 0x1429e6c47: add rdi, r12
    rdi = v6191;

    // 0x1429e6c4a: mov rdx, rdi
    rdx = v6195;

    // 0x1429e6c4d: add rdi, rcx
    rdi = v6171;

    // 0x1429e6c6a: mov r11, rdi
    r11 = v6205;

    // 0x1429e6c70: add r11, r11
    r11 = v6233;

    // 0x1429e6c73: add rdi, rsi
    rdi = v6229;

    // 0x1429e6c76: mov rsi, rdi
    rsi = v6248;

    // 0x1429e6c79: sub rdi, r11
    rdi = v6248;

    // 0x1429e6cb7: mov rax, rcx
    rax = v6222;

    // 0x1429e6cce: mov r10, qword ptr [r13 + 0x30]
    r10 = v2050;

    // 0x1429e6cd2: mov r14, qword ptr [r13 + 0x50]
    r14 = v2054;

    // 0x1429e6cd6: mov r9, qword ptr [r13 + 0x170]
    r9 = v2049;

    // 0x1429e6ce1: mov r13, qword ptr [r13 + 0x198]
    r13 = v2729;

    // 0x1429e6ce8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3048;

    // 0x1429e6cec: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3368;

    // 0x1429e6d22: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3607;

    // 0x1429e6d29: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3626;

    // 0x1429e6d3b: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3653;

    // 0x1429e6d42: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3805;

    // 0x1429e6d49: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4166;

    // 0x1429e6d6d: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3085;

    // 0x1429e6d74: or rsi, rcx
    rsi = v6563;

    // 0x1429e6d77: or rsi, qword ptr [rbp - 0x30]
    rsi = v5182;

    // 0x1429e6d7b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5253;

    // 0x1429e6d7f: or rsi, rdx
    rsi = v6586;

    // 0x1429e6d82: or rsi, qword ptr [rbp - 0x20]
    rsi = v6032;

    // 0x1429e6d86: or rsi, qword ptr [rbp - 0x40]
    rsi = v4244;

    // 0x1429e6d8a: sub r10, rax
    r10 = t261;

    // 0x1429e6d8d: imul r10, rsi
    r10 = t262;

    // 0x1429e6d91: mov rdi, rsi
    rdi = v6602;

    // 0x1429e6d94: add r10, rax
    r10 = t263;

    // 0x1429e6dac: sub r14, rsi
    r14 = t264;

    // 0x1429e6db9: add rax, r14
    rax = t265;

    // 0x1429e6dbc: imul rax, rdi
    rax = t266;

    // 0x1429e6dcd: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4838;

    // 0x1429e6dd4: or rsi, rcx
    rsi = v6680;

    // 0x1429e6dd7: or rsi, rdx
    rsi = v6682;

    // 0x1429e6dda: mov rcx, rsi
    rcx = v6689;

    // 0x1429e6de7: imul rsi, rcx
    rsi = v6698;

    // 0x1429e6dfd: mov r9, qword ptr [rbp - 0x58]
    r9 = v4200;

    // 0x1429e6e01: mov rsi, r9
    rsi = v6718;

    // 0x1429e6e04: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3493;

    // 0x1429e6e08: or rsi, rbx
    rsi = t267;

    // 0x1429e6e0b: or rsi, qword ptr [rbp - 0x18]
    rsi = t268;

    // 0x1429e6e19: imul rdi, rsi
    rdi = t269;

    // 0x1429e6e27: add rsi, rdi
    rsi = t270;

    // 0x1429e6e2a: imul rsi, qword ptr [rbp - 0xf8]
    rsi = t271;

    // 0x1429e6e32: mov r12, qword ptr [rbp - 0x98]
    r12 = v4633;

    // 0x1429e6e39: or r12, qword ptr [rbp - 0xa0]
    r12 = t272;

    // 0x1429e6e40: add rax, r15
    rax = t273;

    // 0x1429e6e43: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2820;

    // 0x1429e6e4a: mov rdx, r13
    rdx = v6421;

    // 0x1429e6e4d: sub rdi, r13
    rdi = t274;

    // 0x1429e6e50: mov r14b, byte ptr [rbp - 3]
    r14 = t275;

    // 0x1429e6e57: or r12, qword ptr [rbp - 0xa8]
    r12 = t276;

    // 0x1429e6e5e: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x1429e6e62: mov r13, qword ptr [rbp - 0x50]
    r13 = v5389;

    // 0x1429e6e89: setne al
    rax = t277;

    // 0x1429e6e8c: or al, r14b
    rax = t278;

    // 0x1429e6e8f: and al, r11b
    rax = t279;

    // 0x1429e6e92: movzx eax, al
    rax = t280;

    // 0x1429e6e95: or rax, qword ptr [rbp - 0x70]
    rax = v6891;

    // 0x1429e6e99: imul rax, rdi
    rax = t281;

    // 0x1429e6e9d: add rax, rdx
    rax = t282;

    // 0x1429e6ea8: mov rax, qword ptr [rbp - 0x68]
    rax = v6408;

    // 0x1429e6eac: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6491;

    // 0x1429e6eb0: sub rcx, rax
    rcx = t283;

    // 0x1429e6eb3: imul rcx, rbx
    rcx = t284;

    // 0x1429e6eb7: sub r15, rax
    r15 = t285;

    // 0x1429e6eba: sub r15, rcx
    r15 = t286;

    // 0x1429e6ebd: mov rdi, r9
    rdi = v6718;

    // 0x1429e6ec0: imul r15, r9
    r15 = v6947;

    // 0x1429e6ec4: add r15, rcx
    r15 = t287;

    // 0x1429e6ec7: add rax, r15
    rax = t288;

    // 0x1429e6eca: neg r15
    r15 = t289;

    // 0x1429e6ecd: imul r15, qword ptr [rbp - 0x18]
    r15 = t290;

    // 0x1429e6ed2: add r15, rax
    r15 = t291;

    // 0x1429e6ee7: mov r9, qword ptr [rbp - 0x30]
    r9 = v5182;

    // 0x1429e6ef9: add rcx, rax
    rcx = v7016;

    // 0x1429e6f11: add rax, qword ptr [rbp - 0x80]
    rax = v5346;

    // 0x1429e6f22: mov r10, qword ptr [rbp - 0x10]
    r10 = v5253;

    // 0x1429e6f2a: add rdx, rcx
    rdx = v7050;

    // 0x1429e6f3f: imul rax, rbx
    rax = t292;

    // 0x1429e6f4d: imul rdx, rbx
    rdx = t293;

    // 0x1429e6f5b: add rcx, rdx
    rcx = t294;

    // 0x1429e6f5e: imul rcx, rdi
    rcx = v7097;

    // 0x1429e6f62: sub rdx, rcx
    rdx = t295;

    // 0x1429e6f6f: add rsi, rdx
    rsi = t296;

    // 0x1429e6f72: imul rsi, qword ptr [rbp - 0x40]
    rsi = t297;

    // 0x1429e6f77: sub rdx, rsi
    rdx = t298;

    // 0x1429e6f84: add rdi, rdx
    rdi = t299;

    // 0x1429e6f8c: sub rdx, rdi
    rdx = v7131;

    // 0x1429e6f99: add r8, rdx
    r8 = t300;

    // 0x1429e6fa0: sub rdx, r8
    rdx = v7153;

    // 0x1429e6fad: add r9, rdx
    r9 = t301;

    // 0x1429e6fb4: add rax, qword ptr [rbp - 0xe0]
    rax = t302;

    // 0x1429e6fbb: add rax, rcx
    rax = t303;

    // 0x1429e6fbe: add rax, rsi
    rax = t304;

    // 0x1429e6fc1: add rax, rdi
    rax = v7213;

    // 0x1429e6fc4: add rax, r8
    rax = v7221;

    // 0x1429e6fc7: add rax, r9
    rax = v7229;

    // 0x1429e6fd4: add rcx, rax
    rcx = t305;

    // 0x1429e6fd7: add rcx, qword ptr [rbp - 0x50]
    rcx = t306;

    // 0x1429e6fe2: pop rbp
    rbp = v2057;

    // 0x1403a061d: mov rsp, r12
    rsp = v6803;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6115;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6623;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6767;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6714;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6754;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6904;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6989;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v7345;

    // 0x14001603c: mov rax, rcx
    rax = v7289;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v7289;

    // 0x140016056: imul r10, r9
    r10 = t307;

    // 0x14001605a: mov rbx, r10
    rbx = v7433;

    // 0x14001605d: shr rbx, 0x20
    rbx = t308;

    // 0x140016061: mov rcx, r10
    rcx = v7433;

    // 0x140016064: shr rcx, 0x3c
    rcx = t309;

    // 0x140016068: shr rbx, cl
    rbx = t310;

    // 0x14001606b: xor rbx, r10
    rbx = t311;

    // 0x14001606e: imul rbx, r9
    rbx = t312;

    // 0x140016072: xor rbx, rax
    rbx = t313;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t314;

    // 0x140016099: xor rdi, rax
    rdi = t315;

    // 0x14001609c: xor rdi, rcx
    rdi = t316;

    // 0x14001609f: imul rbx, rdx
    rbx = t317;

    // 0x1400160aa: sub rax, rbx
    rax = t318;

    // 0x1400160ad: mov rcx, rdi
    rcx = v7508;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t319;
    *(uint8_t*)0x7fff001fee4e = t320;
    *(uint8_t*)0x7fff001fee4d = t321;
    *(uint8_t*)0x7fff001fee4c = t322;
    *(uint8_t*)0x7fff001fee4b = t323;
    *(uint8_t*)0x7fff001fee4a = t324;
    *(uint8_t*)0x7fff001fee49 = t325;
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
    *(uint8_t*)0x7fff001fee77 = t326;
    *(uint8_t*)0x7fff001fee76 = t327;
    *(uint8_t*)0x7fff001fee75 = t328;
    *(uint8_t*)0x7fff001fee74 = t329;
    *(uint8_t*)0x7fff001fee73 = t330;
    *(uint8_t*)0x7fff001fee72 = t331;
    *(uint8_t*)0x7fff001fee71 = t332;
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
    *(uint8_t*)0x7fff001fee97 = t333;
    *(uint8_t*)0x7fff001fee96 = t334;
    *(uint8_t*)0x7fff001fee95 = t335;
    *(uint8_t*)0x7fff001fee94 = t336;
    *(uint8_t*)0x7fff001fee93 = t337;
    *(uint8_t*)0x7fff001fee92 = t338;
    *(uint8_t*)0x7fff001fee91 = t339;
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
    *(uint8_t*)0x7fff001feecf = t340;
    *(uint8_t*)0x7fff001feece = t341;
    *(uint8_t*)0x7fff001feecd = t342;
    *(uint8_t*)0x7fff001feecc = t343;
    *(uint8_t*)0x7fff001feecb = t344;
    *(uint8_t*)0x7fff001feeca = t345;
    *(uint8_t*)0x7fff001feec9 = t346;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t347;
    *(uint8_t*)0x7fff001fee26 = t348;
    *(uint8_t*)0x7fff001fee25 = t349;
    *(uint8_t*)0x7fff001fee24 = t350;
    *(uint8_t*)0x7fff001fee23 = t351;
    *(uint8_t*)0x7fff001fee22 = t352;
    *(uint8_t*)0x7fff001fee21 = t353;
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
    *(uint8_t*)0x7fff001fef2f = t354;
    *(uint8_t*)0x7fff001fef2e = t355;
    *(uint8_t*)0x7fff001fef2d = t356;
    *(uint8_t*)0x7fff001fef2c = t357;
    *(uint8_t*)0x7fff001fef2b = t358;
    *(uint8_t*)0x7fff001fef2a = t359;
    *(uint8_t*)0x7fff001fef29 = t360;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t361;
    *(uint8_t*)0x7fff001fef3e = t362;
    *(uint8_t*)0x7fff001fef3d = t363;
    *(uint8_t*)0x7fff001fef3c = t364;
    *(uint8_t*)0x7fff001fef3b = t365;
    *(uint8_t*)0x7fff001fef3a = t366;
    *(uint8_t*)0x7fff001fef39 = t367;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t368;
    *(uint8_t*)0x7fff001fef46 = t369;
    *(uint8_t*)0x7fff001fef45 = t370;
    *(uint8_t*)0x7fff001fef44 = t371;
    *(uint8_t*)0x7fff001fef43 = t372;
    *(uint8_t*)0x7fff001fef42 = t373;
    *(uint8_t*)0x7fff001fef41 = t374;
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
    *(uint8_t*)0x7fff001fef67 = t375;
    *(uint8_t*)0x7fff001fef66 = t376;
    *(uint8_t*)0x7fff001fef65 = t377;
    *(uint8_t*)0x7fff001fef64 = t378;
    *(uint8_t*)0x7fff001fef63 = t379;
    *(uint8_t*)0x7fff001fef62 = t380;
    *(uint8_t*)0x7fff001fef61 = t381;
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
    *(uint8_t*)0x7fff001fef97 = t382;
    *(uint8_t*)0x7fff001fef96 = t383;
    *(uint8_t*)0x7fff001fef95 = t384;
    *(uint8_t*)0x7fff001fef94 = t385;
    *(uint8_t*)0x7fff001fef93 = t386;
    *(uint8_t*)0x7fff001fef92 = t387;
    *(uint8_t*)0x7fff001fef91 = t388;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t389;
    *(uint8_t*)0x7fff001fef9e = t390;
    *(uint8_t*)0x7fff001fef9d = t391;
    *(uint8_t*)0x7fff001fef9c = t392;
    *(uint8_t*)0x7fff001fef9b = t393;
    *(uint8_t*)0x7fff001fef9a = t394;
    *(uint8_t*)0x7fff001fef99 = t395;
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
    *(uint8_t*)0x7fff001fefb7 = t396;
    *(uint8_t*)0x7fff001fefb6 = t397;
    *(uint8_t*)0x7fff001fefb5 = t398;
    *(uint8_t*)0x7fff001fefb4 = t399;
    *(uint8_t*)0x7fff001fefb3 = t400;
    *(uint8_t*)0x7fff001fefb2 = t401;
    *(uint8_t*)0x7fff001fefb1 = t402;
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

    // 0x1403b66be: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14015b03c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14015b04a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14015b05f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1429e621a: push rbp
    *(uint8_t*)0x7fff001fee37 = t375;
    *(uint8_t*)0x7fff001fee36 = t376;
    *(uint8_t*)0x7fff001fee35 = t377;
    *(uint8_t*)0x7fff001fee34 = t378;
    *(uint8_t*)0x7fff001fee33 = t379;
    *(uint8_t*)0x7fff001fee32 = t380;
    *(uint8_t*)0x7fff001fee31 = t381;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1429e6232: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v2807;

    // 0x1429e6246: mov esi, ecx
    *(bytes<0>*)<sym> = t403;

    // 0x1429e6248: and esi, ebx
    *(bytes<0>*)<sym> = t404;

    // 0x1429e624a: lea r11d, [r14 + rcx]
    *(bytes<0>*)<sym> = t405;

    // 0x1429e624e: and r11d, ebx
    *(bytes<0>*)<sym> = t406;

    // 0x1429e625e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t407;
    *(uint8_t*)0x7fff001fed36 = t408;
    *(uint8_t*)0x7fff001fed35 = t409;
    *(uint8_t*)0x7fff001fed34 = t410;
    *(uint8_t*)0x7fff001fed33 = t411;
    *(uint8_t*)0x7fff001fed32 = t412;
    *(uint8_t*)0x7fff001fed31 = t413;
    *(uint64_t*)0x7fff001fed30 = v2820;

    // 0x1429e6269: mov edx, edi
    *(bytes<0>*)<sym> = t414;

    // 0x1429e626b: and edx, ebx
    *(bytes<0>*)<sym> = t415;

    // 0x1429e626f: cmp esi, r11d
    *(bytes<0>*)<sym> = t416;

    // 0x1429e627d: add eax, ecx
    *(bytes<0>*)<sym> = t417;

    // 0x1429e627f: add edi, eax
    *(bytes<0>*)<sym> = t418;

    // 0x1429e6283: and esi, ebx
    *(bytes<0>*)<sym> = t419;

    // 0x1429e6297: add r9d, edi
    *(bytes<0>*)<sym> = t420;

    // 0x1429e629c: cmp edx, esi
    *(bytes<0>*)<sym> = t421;

    // 0x1429e62a4: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t422;

    // 0x1429e62ac: and edx, ecx
    *(bytes<0>*)<sym> = t423;

    // 0x1429e62ae: or edx, edi
    *(bytes<0>*)<sym> = t424;

    // 0x1429e62b0: add edx, r9d
    *(bytes<0>*)<sym> = t425;

    // 0x1429e62ca: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t426;
    *(uint8_t*)0x7fff001fee0e = t427;
    *(uint8_t*)0x7fff001fee0d = t428;
    *(uint8_t*)0x7fff001fee0c = t429;
    *(uint8_t*)0x7fff001fee0b = t430;
    *(uint8_t*)0x7fff001fee0a = t431;
    *(uint8_t*)0x7fff001fee09 = t432;
    *(uint64_t*)0x7fff001fee08 = v3048;

    // 0x1429e62da: cmp r13, rax
    *(bytes<0>*)<sym> = 0x30f88c9d50b44a7d;

    // 0x1429e62e0: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3085;

    // 0x1429e62f4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x30f88c9d50b44a7e;

    // 0x1429e6320: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t433;
    *(uint8_t*)0x7fff001fed3e = t434;
    *(uint8_t*)0x7fff001fed3d = t435;
    *(uint8_t*)0x7fff001fed3c = t436;
    *(uint8_t*)0x7fff001fed3b = t437;
    *(uint8_t*)0x7fff001fed3a = t438;
    *(uint8_t*)0x7fff001fed39 = t439;
    *(uint64_t*)0x7fff001fed38 = v3146;

    // 0x1429e6327: movzx edx, cl
    *(bytes<0>*)<sym> = t440;
    *(bytes<0>*)<sym> = t441;

    // 0x1429e63e9: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t442;
    *(uint8_t*)0x7fff001fed5e = t443;
    *(uint8_t*)0x7fff001fed5d = t444;
    *(uint8_t*)0x7fff001fed5c = t445;
    *(uint8_t*)0x7fff001fed5b = t446;
    *(uint8_t*)0x7fff001fed5a = t447;
    *(uint8_t*)0x7fff001fed59 = t448;
    *(uint64_t*)0x7fff001fed58 = v3368;

    // 0x1429e63f9: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x2a;

    // 0x1429e643d: cmp r11, rcx
    *(bytes<0>*)<sym> = t449;

    // 0x1429e6448: and ecx, ebx
    *(bytes<0>*)<sym> = t450;

    // 0x1429e644d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t451;
    *(uint8_t*)0x7fff001fedee = t452;
    *(uint8_t*)0x7fff001feded = t453;
    *(uint8_t*)0x7fff001fedec = t454;
    *(uint8_t*)0x7fff001fedeb = t455;
    *(uint8_t*)0x7fff001fedea = t456;
    *(uint8_t*)0x7fff001fede9 = t457;
    *(uint64_t*)0x7fff001fede8 = v3493;

    // 0x1429e64b3: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t458;
    *(uint8_t*)0x7fff001fed66 = t459;
    *(uint8_t*)0x7fff001fed65 = t460;
    *(uint8_t*)0x7fff001fed64 = t461;
    *(uint8_t*)0x7fff001fed63 = t462;
    *(uint8_t*)0x7fff001fed62 = t463;
    *(uint8_t*)0x7fff001fed61 = t464;
    *(uint64_t*)0x7fff001fed60 = v3607;

    // 0x1429e64be: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t465;
    *(uint8_t*)0x7fff001fed6e = t466;
    *(uint8_t*)0x7fff001fed6d = t467;
    *(uint8_t*)0x7fff001fed6c = t468;
    *(uint8_t*)0x7fff001fed6b = t469;
    *(uint8_t*)0x7fff001fed6a = t470;
    *(uint8_t*)0x7fff001fed69 = t471;
    *(uint64_t*)0x7fff001fed68 = v3626;

    // 0x1429e64cf: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t472;
    *(uint8_t*)0x7fff001fed76 = t473;
    *(uint8_t*)0x7fff001fed75 = t474;
    *(uint8_t*)0x7fff001fed74 = t475;
    *(uint8_t*)0x7fff001fed73 = t476;
    *(uint8_t*)0x7fff001fed72 = t477;
    *(uint8_t*)0x7fff001fed71 = t478;
    *(uint64_t*)0x7fff001fed70 = v3653;

    // 0x1429e64e0: cmp r13, r9
    *(bytes<0>*)<sym> = 0xbfe38676b9684eab;

    // 0x1429e64e3: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1429e64f3: cmp r13, r9
    *(bytes<0>*)<sym> = 0xbfe38676b9684eac;

    // 0x1429e64f9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3703;

    // 0x1429e6538: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3770;

    // 0x1429e6556: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x1;
    *(uint8_t*)0x7fff001fed79 = 0x60;
    *(uint64_t*)0x7fff001fed78 = v3805;

    // 0x1429e6653: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x1429e6690: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4166;

    // 0x1429e66a1: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x30;

    // 0x1429e66aa: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4200;

    // 0x1429e66ca: and eax, r8d
    *(bytes<0>*)<sym> = t479;

    // 0x1429e66d0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t480;
    *(uint8_t*)0x7fff001fedf6 = t481;
    *(uint8_t*)0x7fff001fedf5 = t482;
    *(uint8_t*)0x7fff001fedf4 = t483;
    *(uint8_t*)0x7fff001fedf3 = t484;
    *(uint8_t*)0x7fff001fedf2 = t485;
    *(uint8_t*)0x7fff001fedf1 = t486;
    *(uint64_t*)0x7fff001fedf0 = v4244;

    // 0x1429e67b1: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t487;
    *(uint8_t*)0x7fff001fed96 = t488;
    *(uint8_t*)0x7fff001fed95 = t489;
    *(uint8_t*)0x7fff001fed94 = t490;
    *(uint8_t*)0x7fff001fed93 = t491;
    *(uint8_t*)0x7fff001fed92 = t492;
    *(uint8_t*)0x7fff001fed91 = t493;
    *(uint64_t*)0x7fff001fed90 = v4513;

    // 0x1429e67f7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t494;
    *(uint8_t*)0x7fff001fed8e = t495;
    *(uint8_t*)0x7fff001fed8d = t496;
    *(uint8_t*)0x7fff001fed8c = t497;
    *(uint8_t*)0x7fff001fed8b = t498;
    *(uint8_t*)0x7fff001fed8a = t499;
    *(uint8_t*)0x7fff001fed89 = t500;
    *(uint64_t*)0x7fff001fed88 = v4593;

    // 0x1429e6818: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t501;
    *(uint8_t*)0x7fff001fed9e = t502;
    *(uint8_t*)0x7fff001fed9d = t503;
    *(uint8_t*)0x7fff001fed9c = t504;
    *(uint8_t*)0x7fff001fed9b = t505;
    *(uint8_t*)0x7fff001fed9a = t506;
    *(uint8_t*)0x7fff001fed99 = t507;
    *(uint64_t*)0x7fff001fed98 = v4633;

    // 0x1429e6838: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4674;

    // 0x1429e6857: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4711;

    // 0x1429e68b0: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8c09bf4edb6d20b3;

    // 0x1429e68b6: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4838;

    // 0x1429e68c9: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8c09bf4edb6d20b4;

    // 0x1429e68cc: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x81;
    *(uint8_t*)0x7fff001fedbe = 0x38;
    *(uint8_t*)0x7fff001fedbd = 0x8b;
    *(uint8_t*)0x7fff001fedbc = 0xc1;
    *(uint8_t*)0x7fff001fedbb = 0xb9;
    *(uint8_t*)0x7fff001fedba = 0xfc;
    *(uint8_t*)0x7fff001fedb9 = 0x99;
    *(uint64_t*)0x7fff001fedb8 = v2905;

    // 0x1429e68d3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4879;

    // 0x1429e69dc: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5182;

    // 0x1429e6a13: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5253;

    // 0x1429e6a21: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x6;
    *(uint8_t*)0x7fff001fedae = 0x97;
    *(uint8_t*)0x7fff001fedad = 0x99;
    *(uint8_t*)0x7fff001fedac = 0x9d;
    *(uint8_t*)0x7fff001fedab = 0xc3;
    *(uint8_t*)0x7fff001fedaa = 0x77;
    *(uint8_t*)0x7fff001feda9 = 0x79;
    *(uint64_t*)0x7fff001feda8 = v5282;

    // 0x1429e6a4b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x92;
    *(uint8_t*)0x7fff001fedb6 = 0x95;
    *(uint8_t*)0x7fff001fedb5 = 0x5e;
    *(uint8_t*)0x7fff001fedb4 = 0xd9;
    *(uint8_t*)0x7fff001fedb3 = 0xdb;
    *(uint8_t*)0x7fff001fedb2 = 0x2b;
    *(uint8_t*)0x7fff001fedb1 = 0x3b;
    *(uint64_t*)0x7fff001fedb0 = v5346;

    // 0x1429e6a69: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t508;
    *(uint8_t*)0x7fff001fede6 = t509;
    *(uint8_t*)0x7fff001fede5 = t510;
    *(uint8_t*)0x7fff001fede4 = t511;
    *(uint8_t*)0x7fff001fede3 = t512;
    *(uint8_t*)0x7fff001fede2 = t513;
    *(uint8_t*)0x7fff001fede1 = t514;
    *(uint64_t*)0x7fff001fede0 = v5389;

    // 0x1429e6a74: mov ecx, eax
    *(bytes<0>*)<sym> = t515;

    // 0x1429e6a76: and ecx, r9d
    *(bytes<0>*)<sym> = t516;

    // 0x1429e6a79: add ecx, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x1429e6a7b: lea edx, [rax + r9]
    *(bytes<0>*)<sym> = t518;

    // 0x1429e6a81: sub edx, ecx
    *(bytes<0>*)<sym> = t519;

    // 0x1429e6a91: and ecx, esi
    *(bytes<0>*)<sym> = t520;

    // 0x1429e6a93: mov esi, eax
    *(bytes<0>*)<sym> = t515;

    // 0x1429e6a9a: and esi, ebx
    *(bytes<0>*)<sym> = t521;

    // 0x1429e6a9c: and edi, ebx
    *(bytes<0>*)<sym> = t522;

    // 0x1429e6a9e: and edx, ebx
    *(bytes<0>*)<sym> = t523;

    // 0x1429e6aa7: mov r10d, r12d
    *(bytes<0>*)<sym> = t524;

    // 0x1429e6aaa: and r10d, ebx
    *(bytes<0>*)<sym> = t525;

    // 0x1429e6aba: add r12d, r8d
    *(bytes<0>*)<sym> = t526;

    // 0x1429e6abf: cmp esi, edi
    *(bytes<0>*)<sym> = t527;

    // 0x1429e6ac6: cmp edx, edi
    *(bytes<0>*)<sym> = t528;

    // 0x1429e6acc: add r12d, ebx
    *(bytes<0>*)<sym> = t529;

    // 0x1429e6ad2: and r15d, r14d
    *(bytes<0>*)<sym> = t530;

    // 0x1429e6ad5: sub r12d, ecx
    *(bytes<0>*)<sym> = t531;

    // 0x1429e6ad8: sub r12d, esi
    *(bytes<0>*)<sym> = t532;

    // 0x1429e6adb: and r14d, r12d
    *(bytes<0>*)<sym> = t533;

    // 0x1429e6af3: and eax, r12d
    *(bytes<0>*)<sym> = t534;

    // 0x1429e6b04: cmp r10d, r15d
    *(bytes<0>*)<sym> = t535;

    // 0x1429e6b0b: add r8d, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x1429e6b11: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = t537;

    // 0x1429e6b1c: and r10d, ebx
    *(bytes<0>*)<sym> = t538;

    // 0x1429e6b1f: or r10d, r13d
    *(bytes<0>*)<sym> = t539;

    // 0x1429e6b24: cmp r14d, r15d
    *(bytes<0>*)<sym> = t540;

    // 0x1429e6b2a: add ecx, esi
    *(bytes<0>*)<sym> = t541;

    // 0x1429e6b2c: neg ecx
    *(bytes<0>*)<sym> = t542;

    // 0x1429e6b31: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = t543;

    // 0x1429e6b3b: and r8d, esi
    *(bytes<0>*)<sym> = t544;

    // 0x1429e6b3e: or r8d, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x1429e6b41: add r8d, eax
    *(bytes<0>*)<sym> = t546;

    // 0x1429e6b44: add edi, r12d
    *(bytes<0>*)<sym> = t547;

    // 0x1429e6b47: add edi, r10d
    *(bytes<0>*)<sym> = t548;

    // 0x1429e6b4a: sub edi, r8d
    *(bytes<0>*)<sym> = t549;

    // 0x1429e6b64: mov eax, r9d
    *(bytes<0>*)<sym> = t550;

    // 0x1429e6b67: and eax, 0xab729466
    *(bytes<0>*)<sym> = t551;

    // 0x1429e6ba0: and r9d, 0xc8bd229
    *(bytes<0>*)<sym> = t552;

    // 0x1429e6ba7: cmp rsi, rcx
    *(bytes<0>*)<sym> = t553;

    // 0x1429e6baa: adc eax, 0
    *(bytes<0>*)<sym> = t554;

    // 0x1429e6bb0: cmp rsi, r8
    *(bytes<0>*)<sym> = t555;

    // 0x1429e6bb3: sbb eax, r9d
    *(bytes<0>*)<sym> = t556;

    // 0x1429e6bb6: add eax, 0x645e914
    *(bytes<0>*)<sym> = t557;

    // 0x1429e6bd8: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6032;

    // 0x1429e6be7: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6060;

    // 0x1429e6bf2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t558;
    *(uint8_t*)0x7fff001fee1e = t559;
    *(uint8_t*)0x7fff001fee1d = t560;
    *(uint8_t*)0x7fff001fee1c = t561;
    *(uint8_t*)0x7fff001fee1b = t484;
    *(uint8_t*)0x7fff001fee1a = t485;
    *(uint8_t*)0x7fff001fee19 = t486;
    *(uint64_t*)0x7fff001fee18 = v6085;

    // 0x1429e6c19: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6125;

    // 0x1429e6c84: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e6cc1: cmp r12, rdx
    *(bytes<0>*)<sym> = v6191;

    // 0x1429e6cc8: cmp rcx, rdx
    *(bytes<0>*)<sym> = v6222;

    // 0x1429e6cdd: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t562;
    *(uint8_t*)0x7fff001fedce = t563;
    *(uint8_t*)0x7fff001fedcd = t564;
    *(uint8_t*)0x7fff001fedcc = t565;
    *(uint8_t*)0x7fff001fedcb = t566;
    *(uint8_t*)0x7fff001fedca = t567;
    *(uint8_t*)0x7fff001fedc9 = t568;
    *(uint64_t*)0x7fff001fedc8 = v6408;

    // 0x1429e6cf7: mov byte ptr [r15 + rdx], r12b
    *(uint8_t*)0x7fff001fed20 = 0x2a;

    // 0x1429e6d1f: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e6d34: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6491;

    // 0x1429e6d50: mov qword ptr [r9 + rsi], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6514;

    // 0x1429e6e66: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t569;
    *(uint8_t*)0x7fff001fee46 = t570;
    *(uint8_t*)0x7fff001fee45 = t571;
    *(uint8_t*)0x7fff001fee44 = t572;
    *(uint8_t*)0x7fff001fee43 = t573;
    *(uint8_t*)0x7fff001fee42 = t574;
    *(uint8_t*)0x7fff001fee41 = t575;
    *(uint64_t*)0x7fff001fee40 = v6805;

    // 0x1429e6e6a: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t576;
    *(uint8_t*)0x7fff001fee4e = t577;
    *(uint8_t*)0x7fff001fee4d = t578;
    *(uint8_t*)0x7fff001fee4c = t579;
    *(uint8_t*)0x7fff001fee4b = t580;
    *(uint8_t*)0x7fff001fee4a = t581;
    *(uint8_t*)0x7fff001fee49 = t582;
    *(uint64_t*)0x7fff001fee48 = v6115;

    // 0x1429e6e6f: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t583;
    *(uint8_t*)0x7fff001fee76 = t584;
    *(uint8_t*)0x7fff001fee75 = t585;
    *(uint8_t*)0x7fff001fee74 = t586;
    *(uint8_t*)0x7fff001fee73 = t587;
    *(uint8_t*)0x7fff001fee72 = t588;
    *(uint8_t*)0x7fff001fee71 = t589;
    *(uint64_t*)0x7fff001fee70 = v6623;

    // 0x1429e6e74: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t590;
    *(uint8_t*)0x7fff001fee96 = t591;
    *(uint8_t*)0x7fff001fee95 = t592;
    *(uint8_t*)0x7fff001fee94 = t593;
    *(uint8_t*)0x7fff001fee93 = t594;
    *(uint8_t*)0x7fff001fee92 = t595;
    *(uint8_t*)0x7fff001fee91 = t596;
    *(uint64_t*)0x7fff001fee90 = v6767;

    // 0x1429e6e79: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6714;

    // 0x1429e6e81: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t597;
    *(uint8_t*)0x7fff001fef3e = t598;
    *(uint8_t*)0x7fff001fef3d = t599;
    *(uint8_t*)0x7fff001fef3c = t600;
    *(uint8_t*)0x7fff001fef3b = t601;
    *(uint8_t*)0x7fff001fef3a = t602;
    *(uint8_t*)0x7fff001fef39 = t603;
    *(uint64_t*)0x7fff001fef38 = v6754;

    // 0x1429e6e92: movzx eax, al
    *(bytes<0>*)<sym> = t604;
    *(bytes<0>*)<sym> = t605;

    // 0x1429e6ea0: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t606;
    *(uint8_t*)0x7fff001fef46 = t607;
    *(uint8_t*)0x7fff001fef45 = t608;
    *(uint8_t*)0x7fff001fef44 = t609;
    *(uint8_t*)0x7fff001fef43 = t610;
    *(uint8_t*)0x7fff001fef42 = t611;
    *(uint8_t*)0x7fff001fef41 = t612;
    *(uint64_t*)0x7fff001fef40 = v6904;

    // 0x1429e6ed5: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t613;
    *(uint8_t*)0x7fff001fefb6 = t614;
    *(uint8_t*)0x7fff001fefb5 = t615;
    *(uint8_t*)0x7fff001fefb4 = t616;
    *(uint8_t*)0x7fff001fefb3 = t617;
    *(uint8_t*)0x7fff001fefb2 = t618;
    *(uint8_t*)0x7fff001fefb1 = t619;
    *(uint64_t*)0x7fff001fefb0 = v6989;

    // 0x1429e6f2d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7064;

    // 0x1403a0620: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1403a0625;

    // 0x1403a062d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403a0631;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t620;
    *(uint8_t*)0x7fff001feff6 = t621;
    *(uint8_t*)0x7fff001feff5 = t622;
    *(uint8_t*)0x7fff001feff4 = t623;
    *(uint8_t*)0x7fff001feff3 = t624;
    *(uint8_t*)0x7fff001feff2 = t625;
    *(uint8_t*)0x7fff001feff1 = t626;
    *(uint64_t*)0x7fff001feff0 = v7301;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t627;
    *(uint8_t*)0x7fff001fefee = t628;
    *(uint8_t*)0x7fff001fefed = t629;
    *(uint8_t*)0x7fff001fefec = t630;
    *(uint8_t*)0x7fff001fefeb = t631;
    *(uint8_t*)0x7fff001fefea = t632;
    *(uint8_t*)0x7fff001fefe9 = t633;
    *(uint64_t*)0x7fff001fefe8 = v7309;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t634;
    *(uint8_t*)0x7fff001fefe6 = t635;
    *(uint8_t*)0x7fff001fefe5 = t636;
    *(uint8_t*)0x7fff001fefe4 = t637;
    *(uint8_t*)0x7fff001fefe3 = t638;
    *(uint8_t*)0x7fff001fefe2 = t639;
    *(uint8_t*)0x7fff001fefe1 = t640;
    *(uint64_t*)0x7fff001fefe0 = v7341;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t641;
    *(uint8_t*)0x7fff001fefde = t642;
    *(uint8_t*)0x7fff001fefdd = t643;
    *(uint8_t*)0x7fff001fefdc = t644;
    *(uint8_t*)0x7fff001fefdb = t645;
    *(uint8_t*)0x7fff001fefda = t646;
    *(uint8_t*)0x7fff001fefd9 = t647;
    *(uint64_t*)0x7fff001fefd8 = v7339;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff077 = t648;
    *(uint8_t*)0x7fff001ff076 = t649;
    *(uint8_t*)0x7fff001ff075 = t650;
    *(uint8_t*)0x7fff001ff074 = t651;
    *(uint8_t*)0x7fff001ff073 = t652;
    *(uint8_t*)0x7fff001ff072 = t653;
    *(uint8_t*)0x7fff001ff071 = t654;
    *(uint64_t*)0x7fff001ff070 = v7295;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0xad6a8b597b49f949: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t655;
    *(uint8_t*)0xad6a8b597b49f949 = t655;

    // 0xad6a8b597b49f94b: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t656;
    *(uint8_t*)0xad6a8b597b49f949 = t656;

    // 0xad6a8b597b49f94d: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t657;
    *(uint8_t*)0xad6a8b597b49f949 = t657;

    // 0xad6a8b597b49f94f: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t658;
    *(uint8_t*)0xad6a8b597b49f949 = t658;

    // 0xad6a8b597b49f951: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t659;
    *(uint8_t*)0xad6a8b597b49f949 = t659;

    // 0xad6a8b597b49f953: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t660;
    *(uint8_t*)0xad6a8b597b49f949 = t660;

    // 0xad6a8b597b49f955: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t661;
    *(uint8_t*)0xad6a8b597b49f949 = t661;

    // 0xad6a8b597b49f957: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t662;
    *(uint8_t*)0xad6a8b597b49f949 = t662;

    // 0xad6a8b597b49f959: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t663;
    *(uint8_t*)0xad6a8b597b49f949 = t663;

    // 0xad6a8b597b49f95b: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t664;
    *(uint8_t*)0xad6a8b597b49f949 = t664;

    // 0xad6a8b597b49f95d: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t665;
    *(uint8_t*)0xad6a8b597b49f949 = t665;

    // 0xad6a8b597b49f95f: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t666;
    *(uint8_t*)0xad6a8b597b49f949 = t666;

    // 0xad6a8b597b49f961: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t667;
    *(uint8_t*)0xad6a8b597b49f949 = t667;

    // 0xad6a8b597b49f963: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t668;
    *(uint8_t*)0xad6a8b597b49f949 = t668;

    // 0xad6a8b597b49f965: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t669;
    *(uint8_t*)0xad6a8b597b49f949 = t669;

    // 0xad6a8b597b49f967: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t670;
    *(uint8_t*)0xad6a8b597b49f949 = t670;

    // 0xad6a8b597b49f969: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t671;
    *(uint8_t*)0xad6a8b597b49f949 = t671;

    // 0xad6a8b597b49f96b: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t672;
    *(uint8_t*)0xad6a8b597b49f949 = t672;

    // 0xad6a8b597b49f96d: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t673;
    *(uint8_t*)0xad6a8b597b49f949 = t673;

    // 0xad6a8b597b49f96f: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t674;
    *(uint8_t*)0xad6a8b597b49f949 = t674;

    // 0xad6a8b597b49f971: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t675;
    *(uint8_t*)0xad6a8b597b49f949 = t675;

    // 0xad6a8b597b49f973: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t676;
    *(uint8_t*)0xad6a8b597b49f949 = t676;

    // 0xad6a8b597b49f975: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t677;
    *(uint8_t*)0xad6a8b597b49f949 = t677;

    // 0xad6a8b597b49f977: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t678;
    *(uint8_t*)0xad6a8b597b49f949 = t678;

    // 0xad6a8b597b49f979: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t679;
    *(uint8_t*)0xad6a8b597b49f949 = t679;

    // 0xad6a8b597b49f97b: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t680;
    *(uint8_t*)0xad6a8b597b49f949 = t680;

    // 0xad6a8b597b49f97d: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t681;
    *(uint8_t*)0xad6a8b597b49f949 = t681;

    // 0xad6a8b597b49f97f: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t682;
    *(uint8_t*)0xad6a8b597b49f949 = t682;

    // 0xad6a8b597b49f981: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t683;
    *(uint8_t*)0xad6a8b597b49f949 = t683;

    // 0xad6a8b597b49f983: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t684;
    *(uint8_t*)0xad6a8b597b49f949 = t684;

    // 0xad6a8b597b49f985: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t685;
    *(uint8_t*)0xad6a8b597b49f949 = t685;

    // 0xad6a8b597b49f987: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t686;
    *(uint8_t*)0xad6a8b597b49f949 = t686;

    // 0xad6a8b597b49f989: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t687;
    *(uint8_t*)0xad6a8b597b49f949 = t687;

    // 0xad6a8b597b49f98b: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t688;
    *(uint8_t*)0xad6a8b597b49f949 = t688;

    // 0xad6a8b597b49f98d: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t689;
    *(uint8_t*)0xad6a8b597b49f949 = t689;

    // 0xad6a8b597b49f98f: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t690;
    *(uint8_t*)0xad6a8b597b49f949 = t690;

    // 0xad6a8b597b49f991: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t691;
    *(uint8_t*)0xad6a8b597b49f949 = t691;

    // 0xad6a8b597b49f993: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t692;
    *(uint8_t*)0xad6a8b597b49f949 = t692;

    // 0xad6a8b597b49f995: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t693;
    *(uint8_t*)0xad6a8b597b49f949 = t693;

    // 0xad6a8b597b49f997: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t694;
    *(uint8_t*)0xad6a8b597b49f949 = t694;

    // 0xad6a8b597b49f999: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t695;
    *(uint8_t*)0xad6a8b597b49f949 = t695;

    // 0xad6a8b597b49f99b: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t696;
    *(uint8_t*)0xad6a8b597b49f949 = t696;

    // 0xad6a8b597b49f99d: add byte ptr [rax], al
    *(uint8_t*)0xad6a8b597b49f949 = t697;
    *(uint8_t*)0xad6a8b597b49f949 = t697;
```
