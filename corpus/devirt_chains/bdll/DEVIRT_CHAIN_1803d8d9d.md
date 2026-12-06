# Devirtualized pseudocode — chain bdll_1803d8d9d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d8d9d` |
| seed | `0x46834d47de416600` |
| insns_emulated | `3633` |
| expected_insns | `922` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x76b639e7981438ef` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 920 |
| raw mem_writes | 6418 |
| stmts after lifting | 2232 |
| constant-only writes before fold | 1098 |
| constant-only writes after fold  | 1098 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 508 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x76b639e7981424a9
   rcx = 0x198a88ac1c769bfa
   rdx = 0x90b777d6d97931a8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x76b639e7981438f1
```

## CSE common sub-expressions

```
    t1 = (v2800 - v2796)
    t2 = (v2990 ^ v2988)
    t3 = (v2992 * v2988)
    t4 = (v3003 >> 0x3c)
    t5 = (v3012 >> 0x20)
    t6 = (v3014 >> (zext<64>(extract<7:0>(v3005)) & 0x3f))
    t7 = (v3021 ^ v2999)
    t8 = (v3028 * v2988)
    t9 = (v3041 ^ v3039)
   t10 = (v3043 * v3039)
   t11 = (v3054 >> 0x3c)
   t12 = (v3063 >> 0x20)
   t13 = (v3065 >> (zext<64>(extract<7:0>(v3056)) & 0x3f))
   t14 = (v3072 ^ v3050)
   t15 = (v3079 * v3039)
   t16 = (v3086 ^ v3035)
   t17 = (v3097 ^ v3090)
   t18 = (v3108 ^ v3106)
   t19 = (v3110 * v3106)
   t20 = (v3121 >> 0x3c)
   t21 = (v3130 >> 0x20)
   t22 = (v3132 >> (zext<64>(extract<7:0>(v3123)) & 0x3f))
   t23 = (v3139 ^ v3117)
   t24 = (v3146 * v3106)
   t25 = (v3153 ^ v3035)
   t26 = (v3164 ^ v3157)
   t27 = (v3166 | v3099)
   t28 = concat(0x0, ((v3185 == 1) ? 0x1 : 0x0))
   t29 = (v3191 ^ v3189)
   t30 = (v3193 * v3189)
   t31 = (v3204 >> 0x3c)
   t32 = (v3213 >> 0x20)
   t33 = (v3215 >> (zext<64>(extract<7:0>(v3206)) & 0x3f))
   t34 = (v3222 ^ v3200)
   t35 = (v3229 * v3189)
   t36 = (v3236 ^ v3035)
   t37 = concat(0x0, ((v3255 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3261)
   t39 = (v3293 ^ v2055)
   t40 = (v3319 * v3269)
   t41 = (v3321 + v2234)
   t42 = (v3424 - v2798)
   t43 = (v3426 + v3436)
   t44 = (v3443 - v3451)
   t45 = (v3465 + v3455)
   t46 = (v3477 + v3451)
   t47 = (v3481 + v2786)
   t48 = (v3489 + 0xfffffffffffffe90)
   t49 = -(v3481)
   t50 = zext<?>(v3537)
   t51 = zext<?>(v3540)
   t52 = zext<?>(v3548)
   t53 = zext<?>(v3551)
   t54 = (v3559 >> 0x19)
   t55 = zext<?>(v3568)
   t56 = zext<?>(v3571)
   t57 = zext<?>(v3587)
   t58 = zext<?>(v3596)
   t59 = (v3588 << 0x19)
   t60 = (v3552 | v3604)
   t61 = (v3618 >> 0x32)
   t62 = concat(extract<63:16>(v3620), (extract<15:0>(v3620) + zext<?>(v3629)))
   t63 = (v3824 & v3611)
   t64 = zext<?>(v3834)
   t65 = (v3835 << 0x32)
   t66 = (v3826 | v3837)
   t67 = (v3853 - v3844)
   t68 = (v2796 ^ v3881)
   t69 = (v3883 * v3881)
   t70 = (v3894 >> 0x3c)
   t71 = (v3903 >> 0x20)
   t72 = (v3905 >> (zext<64>(extract<7:0>(v3896)) & 0x3f))
   t73 = (v3919 + v3860)
   t74 = (v3912 ^ v3890)
   t75 = (v3929 * v3881)
   t76 = (v3944 ^ v3940)
   t77 = (v3946 * v3940)
   t78 = (v3957 >> 0x3c)
   t79 = (v3966 >> 0x20)
   t80 = (v3968 >> (zext<64>(extract<7:0>(v3959)) & 0x3f))
   t81 = (v3936 ^ v3035)
   t82 = (v3975 ^ v3953)
   t83 = (v4002 * v3940)
   t84 = (v4015 ^ v4013)
   t85 = (v4017 * v4013)
   t86 = (v4028 >> 0x3c)
   t87 = (v4037 >> 0x20)
   t88 = (v4039 >> (zext<64>(extract<7:0>(v4030)) & 0x3f))
   t89 = (v4046 ^ v4024)
   t90 = (v4053 * v4013)
   t91 = (v4064 + v3868)
   t92 = (v4089 + v3989)
   t93 = (v4091 * v3262)
   t94 = (v4114 - v4099)
   t95 = (v4060 ^ v4009)
   t96 = concat(extract<63:8>(v4070), ((v4156 == 1) ? 0x1 : 0x0))
   t97 = (v4166 ^ v4164)
   t98 = (v4170 * v4164)
   t99 = (v4181 >> 0x3c)
  t100 = (v4190 >> 0x20)
  t101 = (v4192 >> (zext<64>(extract<7:0>(v4183)) & 0x3f))
  t102 = (v4199 ^ v4177)
  t103 = (v4206 * v4164)
  t104 = (v4213 ^ v4009)
  t105 = concat(extract<63:8>(v3868), ((v4232 == 1) ? 0x1 : 0x0))
  t106 = (v4242 ^ v4240)
  t107 = (v4255 * v4240)
  t108 = (v4266 >> 0x3c)
  t109 = (v4275 >> 0x20)
  t110 = (v4277 >> (zext<64>(extract<7:0>(v4268)) & 0x3f))
  t111 = (v4284 ^ v4262)
  t112 = (v4291 * v4240)
  t113 = (v4298 ^ v4009)
  t114 = concat(extract<63:8>(v4302), ((v4317 == 1) ? 0x1 : 0x0))
  t115 = (v4327 ^ v4325)
  t116 = (v4329 * v4325)
  t117 = (v4340 >> 0x3c)
  t118 = (v4349 >> 0x20)
  t119 = (v4351 >> (zext<64>(extract<7:0>(v4342)) & 0x3f))
  t120 = (v4358 ^ v4336)
  t121 = (v4365 * v4325)
  t122 = (v4372 ^ v4009)
  t123 = (v4137 + v4099)
  t124 = (v4402 - v4394)
  t125 = (v4412 + v4404)
  t126 = concat(extract<63:8>(v3868), (((v4232 == 1) ? 0x1 : 0x0) & ((v4156 == 1) ? 0x1 : 0x0)))
  t127 = concat(extract<63:8>(v3868), ((((v4232 == 1) ? 0x1 : 0x0) & ((v4156 == 1) ? 0x1 : 0x0)) & ((v4317 == 1) ? 0x1 : 0x0)))
  t128 = zext<?>(v4437)
  t129 = zext<?>(v4440)
  t130 = (v4414 * v4441)
  t131 = (v4463 + v4394)
  t132 = (v4699 - v4507)
  t133 = (v4899 - v4515)
  t134 = (v4901 - v4726)
  t135 = (v4943 + v4935)
  t136 = (v5099 + v4909)
  t137 = (v5109 - v5101)
  t138 = concat(extract<63:8>(v4922), 0x0)
  t139 = zext<?>(v5333)
  t140 = concat(extract<63:8>(v5334), 0x0)
  t141 = (v5445 - v4515)
  t142 = (v5447 - v4726)
  t143 = (v5479 + v5471)
  t144 = (v5101 + v3660)
  t145 = (v5497 + v5518)
  t146 = (v5568 - v5560)
  t147 = (v5578 + v5570)
  t148 = (v5684 * v5686)
  t149 = (v5745 * v5747)
  t150 = (v5747 - v5738)
  t151 = (v5753 + v5761)
  t152 = (v5773 * v5763)
  t153 = (v5728 ^ v5779)
  t154 = (v5738 + v5775)
  t155 = (v5761 - v5788)
  t156 = (v5781 + v5796)
  t157 = (v5775 + v5812)
  t158 = (v5763 - v5816)
  t159 = (v5558 - v5788)
  t160 = (v5841 + v5834)
  t161 = (v5857 * v4441)
  t162 = (v5849 - v5812)
  t163 = (v5863 - v5859)
  t164 = (v5879 + v5871)
  t165 = (v5749 + v5796)
  t166 = (v5889 - v5812)
  t167 = (v5812 + v5788)
  t168 = (v5824 - v5859)
  t169 = (v5897 - v5859)
  t170 = (v5905 + v5859)
  t171 = (v5913 - v5939)
  t172 = (v5921 - v5939)
  t173 = (v5929 + v5939)
  t174 = (v5987 + v5979)
  t175 = (v6033 ^ v5779)
  t176 = (v6048 * v6050)
  t177 = (v6050 - v6041)
  t178 = (v6064 * v6056)
  t179 = (v6066 + v6041)
  t180 = (v6072 - v6070)
  t181 = (v6066 + v6084)
  t182 = (v6056 - v6088)
  t183 = (v6104 * v6106)
  t184 = (v6112 - v6070)
  t185 = (v6114 - v6084)
  t186 = (v6122 - v6108)
  t187 = (v6070 + v6084)
  t188 = (v6108 + v6138)
  t189 = (v6142 + v6144)
  t190 = (v6096 - v6144)
  t191 = (v6052 - v6070)
  t192 = (v6162 - v6084)
  t193 = (v6170 - v6108)
  t194 = (v6178 - v6138)
  t195 = (v6245 | v6106)
  t196 = (v6272 | v6261)
  t197 = (v6288 - v6041)
  t198 = (v6290 * v6281)
  t199 = (v6298 + v6041)
  t200 = (v6323 * v6325)
  t201 = (v6378 - v6369)
  t202 = (v6388 | v6268)
  t203 = (v6390 | v6252)
  t204 = (v6380 + v6404)
  t205 = (v6397 * v6406)
  t206 = (v6404 - v6408)
  t207 = (v6412 + v6380)
  t208 = (v6376 & v6447)
  t209 = (v6456 | v6449)
  t210 = (v6465 * v6458)
  t211 = (v6420 - v6369)
  t212 = (v6479 + v6471)
  t213 = (v6467 + v6471)
  t214 = (v6408 + v6369)
  t215 = (v6422 - v6505)
  t216 = (v6489 - v6505)
  t217 = (v6497 + v6505)
  t218 = (v6553 + v6545)
  t219 = (v6604 * v6281)
  t220 = (v6612 + v6597)
  t221 = (v6804 + v4376)
  t222 = concat(0x0, ((v4232 == 1) ? 0x1 : 0x0))
  t223 = concat(0x0, (((v4232 == 1) ? 0x1 : 0x0) & v3373))
  t224 = concat(0x0, ((v4156 == 1) ? 0x1 : 0x0))
  t225 = concat(0x0, (((v4156 == 1) ? 0x1 : 0x0) & ((v4317 == 1) ? 0x1 : 0x0)))
  t226 = concat(0x0, ((((v4232 == 1) ? 0x1 : 0x0) & v3373) & (((v4156 == 1) ? 0x1 : 0x0) & ((v4317 == 1) ? 0x1 : 0x0))))
  t227 = zext<?>(v6845)
  t228 = zext<?>(v6848)
  t229 = concat(extract<63:8>(v6849), (extract<7:0>(v6812) - 0x76))
  t230 = concat(extract<63:16>(v6846), (zext<16>(((((v4232 == 1) ? 0x1 : 0x0) & v3373) & (((v4156 == 1) ? 0x1 : 0x0) & ((v4317 == 1) ? 0x1 : 0x0)))) * zext<16>((extract<7:0>(v6812) - 0x76))))
  t231 = zext<?>(v6865)
  t232 = concat(extract<63:8>(v6866), (extract<7:0>((zext<16>(((((v4232 == 1) ? 0x1 : 0x0) & v3373) & (((v4156 == 1) ? 0x1 : 0x0) & ((v4317 == 1) ? 0x1 : 0x0)))) * zext<16>((extract<7:0>(v6812) - 0x76)))) + 0x76))
  t233 = concat(extract<63:8>(v6861), 0x2e)
  t234 = concat(extract<63:8>(v6861), (0x2e - (extract<7:0>((zext<16>(((((v4232 == 1) ? 0x1 : 0x0) & v3373) & (((v4156 == 1) ? 0x1 : 0x0) & ((v4317 == 1) ? 0x1 : 0x0)))) * zext<16>((extract<7:0>(v6812) - 0x76)))) + 0x76)))
  t235 = concat(0x58aa02, (0xc5 - (extract<7:0>((zext<16>(((((v4232 == 1) ? 0x1 : 0x0) & v3373) & (((v4156 == 1) ? 0x1 : 0x0) & ((v4317 == 1) ? 0x1 : 0x0)))) * zext<16>((extract<7:0>(v6812) - 0x76)))) + 0x76)))
  t236 = concat(0x3c7f1e, (0xae - (extract<7:0>((zext<16>(((((v4232 == 1) ? 0x1 : 0x0) & v3373) & (((v4156 == 1) ? 0x1 : 0x0) & ((v4317 == 1) ? 0x1 : 0x0)))) * zext<16>((extract<7:0>(v6812) - 0x76)))) + 0x76)))
  t237 = concat(extract<63:16>(v6846), 0x0)
  t238 = zext<?>(v6954)
  t239 = zext<?>(v6979)
  t240 = concat(extract<63:16>(v6980), 0x0)
  t241 = concat(extract<63:8>(v6955), extract<7:0>(v6954))
  t242 = zext<?>(v7002)
  t243 = concat(extract<63:16>(v7003), 0x0)
  t244 = concat(extract<63:8>(v7005), extract<7:0>(v6954))
  t245 = (v7019 + v3982)
  t246 = (v6812 >> 0x8)
  t247 = (v7053 - v7027)
  t248 = (v7060 * v7068)
  t249 = (v7070 + v7027)
  t250 = (v7082 - v7074)
  t251 = (v7096 - v7074)
  t252 = (v7123 - v7074)
  t253 = (v7186 >> 0x30)
  t254 = (v7174 >> 0x20)
  t255 = (v7027 >> 0x38)
  t256 = concat(0x0, (0x4a - extract<7:0>(v7218)))
  t257 = concat(0x0, extract<7:0>(v7218))
  t258 = (v7254 * v3262)
  t259 = (v7260 + v7256)
  t260 = (v7256 - v7270)
  t261 = (v7282 + v7274)
  t262 = (v7284 * v7068)
  t263 = (v7274 - v7292)
  t264 = (v7304 + v7296)
  t265 = (v7296 - v7314)
  t266 = (v7318 + v7326)
  t267 = (v7328 + 0x29f41)
  t268 = (v7350 + v7342)
  t269 = (v7270 + v3325)
  t270 = (v7364 + v7292)
  t271 = (v7372 + v7314)
  t272 = (v7404 + v7396)
  t273 = (v7406 + v5528)
  t274 = (v7630 * v7628)
  t275 = (v7636 >> 0x20)
  t276 = (v7645 >> 0x3c)
  t277 = (v7638 >> (zext<64>(extract<7:0>(v7647)) & 0x3f))
  t278 = (v7654 ^ v7632)
  t279 = (v7661 * v7628)
  t280 = (v7668 ^ v7470)
  t281 = (v7696 * v7672)
  t282 = (v7702 ^ v7470)
  t283 = (v7704 ^ v7698)
  t284 = (v7718 * v7672)
  t285 = (v7724 ^ v7720)
  t286 = (v7672 * v7626)
  t287 = (v7763 - v7759)
  t288 = extract<63:56>(v2059)
  t289 = extract<55:48>(v2059)
  t290 = extract<47:40>(v2059)
  t291 = extract<39:32>(v2059)
  t292 = extract<31:24>(v2059)
  t293 = extract<23:16>(v2059)
  t294 = extract<15:8>(v2059)
  t295 = extract<63:56>(v2050)
  t296 = extract<55:48>(v2050)
  t297 = extract<47:40>(v2050)
  t298 = extract<39:32>(v2050)
  t299 = extract<31:24>(v2050)
  t300 = extract<23:16>(v2050)
  t301 = extract<15:8>(v2050)
  t302 = extract<63:56>(v2056)
  t303 = extract<55:48>(v2056)
  t304 = extract<47:40>(v2056)
  t305 = extract<39:32>(v2056)
  t306 = extract<31:24>(v2056)
  t307 = extract<23:16>(v2056)
  t308 = extract<15:8>(v2056)
  t309 = extract<63:56>(v2048)
  t310 = extract<55:48>(v2048)
  t311 = extract<47:40>(v2048)
  t312 = extract<39:32>(v2048)
  t313 = extract<31:24>(v2048)
  t314 = extract<23:16>(v2048)
  t315 = extract<15:8>(v2048)
  t316 = extract<63:56>(v2049)
  t317 = extract<55:48>(v2049)
  t318 = extract<47:40>(v2049)
  t319 = extract<39:32>(v2049)
  t320 = extract<31:24>(v2049)
  t321 = extract<23:16>(v2049)
  t322 = extract<15:8>(v2049)
  t323 = extract<63:56>(v2055)
  t324 = extract<55:48>(v2055)
  t325 = extract<47:40>(v2055)
  t326 = extract<39:32>(v2055)
  t327 = extract<31:24>(v2055)
  t328 = extract<23:16>(v2055)
  t329 = extract<15:8>(v2055)
  t330 = extract<63:56>(v2054)
  t331 = extract<55:48>(v2054)
  t332 = extract<47:40>(v2054)
  t333 = extract<39:32>(v2054)
  t334 = extract<31:24>(v2054)
  t335 = extract<23:16>(v2054)
  t336 = extract<15:8>(v2054)
  t337 = extract<63:56>(v2051)
  t338 = extract<55:48>(v2051)
  t339 = extract<47:40>(v2051)
  t340 = extract<39:32>(v2051)
  t341 = extract<31:24>(v2051)
  t342 = extract<23:16>(v2051)
  t343 = extract<15:8>(v2051)
  t344 = extract<63:56>(v2247)
  t345 = extract<55:48>(v2247)
  t346 = extract<47:40>(v2247)
  t347 = extract<39:32>(v2247)
  t348 = extract<31:24>(v2247)
  t349 = extract<23:16>(v2247)
  t350 = extract<15:8>(v2247)
  t351 = extract<63:56>(v2058)
  t352 = extract<55:48>(v2058)
  t353 = extract<47:40>(v2058)
  t354 = extract<39:32>(v2058)
  t355 = extract<31:24>(v2058)
  t356 = extract<23:16>(v2058)
  t357 = extract<15:8>(v2058)
  t358 = extract<63:56>(v2053)
  t359 = extract<55:48>(v2053)
  t360 = extract<47:40>(v2053)
  t361 = extract<39:32>(v2053)
  t362 = extract<31:24>(v2053)
  t363 = extract<23:16>(v2053)
  t364 = extract<15:8>(v2053)
  t365 = extract<63:56>(v2057)
  t366 = extract<55:48>(v2057)
  t367 = extract<47:40>(v2057)
  t368 = extract<39:32>(v2057)
  t369 = extract<31:24>(v2057)
  t370 = extract<23:16>(v2057)
  t371 = extract<15:8>(v2057)
  t372 = (v3240 - v3247)
  t373 = (extract<31:0>(v3259) & extract<31:0>(v3187))
  t374 = extract<63:56>(v3262)
  t375 = extract<55:48>(v3262)
  t376 = extract<47:40>(v3262)
  t377 = extract<39:32>(v3262)
  t378 = extract<31:24>(v3261)
  t379 = extract<23:16>(v3261)
  t380 = extract<15:8>(v3261)
  t381 = extract<63:56>(v3301)
  t382 = extract<55:48>(v3301)
  t383 = extract<47:40>(v3301)
  t384 = extract<39:32>(v3301)
  t385 = extract<31:24>(v3301)
  t386 = extract<23:16>(v3301)
  t387 = extract<15:8>(v3301)
  t388 = extract<63:56>(v3325)
  t389 = extract<55:48>(v3325)
  t390 = extract<47:40>(v3325)
  t391 = extract<39:32>(v3325)
  t392 = extract<31:24>(v3325)
  t393 = extract<23:16>(v3325)
  t394 = extract<15:8>(v3325)
  t395 = extract<63:56>(v3491)
  t396 = extract<55:48>(v3491)
  t397 = extract<47:40>(v3491)
  t398 = extract<39:32>(v3491)
  t399 = extract<31:24>(v3491)
  t400 = extract<23:16>(v3491)
  t401 = extract<15:8>(v3491)
  t402 = extract<31:0>(v3533)
  t403 = (v3537 & 0x1ffffff)
  t404 = extract<31:0>((0x80 + v3533))
  t405 = (v3548 & 0x1ffffff)
  t406 = extract<31:0>(v3561)
  t407 = (v3568 & 0x1ffffff)
  t408 = (v3551 - v3540)
  t409 = (extract<31:0>(v3561) + zext<?>(v3581))
  t410 = (0x1ffffff & v3587)
  t411 = (v3596 - v3571)
  t412 = extract<63:56>(v3673)
  t413 = extract<55:48>(v3673)
  t414 = extract<47:40>(v3673)
  t415 = extract<39:32>(v3673)
  t416 = extract<31:24>(v3673)
  t417 = extract<23:16>(v3673)
  t418 = extract<15:8>(v3673)
  t419 = extract<63:56>(v3686)
  t420 = extract<55:48>(v3686)
  t421 = extract<47:40>(v3686)
  t422 = extract<39:32>(v3686)
  t423 = extract<31:24>(v3686)
  t424 = extract<23:16>(v3686)
  t425 = extract<15:8>(v3686)
  t426 = extract<63:56>(v3699)
  t427 = extract<55:48>(v3699)
  t428 = extract<47:40>(v3699)
  t429 = extract<39:32>(v3699)
  t430 = extract<31:24>(v3699)
  t431 = extract<23:16>(v3699)
  t432 = extract<15:8>(v3699)
  t433 = extract<63:56>(v3712)
  t434 = extract<55:48>(v3712)
  t435 = extract<47:40>(v3712)
  t436 = extract<39:32>(v3712)
  t437 = extract<31:24>(v3712)
  t438 = extract<23:16>(v3712)
  t439 = extract<15:8>(v3712)
  t440 = extract<63:56>(v3725)
  t441 = extract<55:48>(v3725)
  t442 = extract<47:40>(v3725)
  t443 = extract<39:32>(v3725)
  t444 = extract<31:24>(v3725)
  t445 = extract<23:16>(v3725)
  t446 = extract<15:8>(v3725)
  t447 = extract<63:56>(v3738)
  t448 = extract<55:48>(v3738)
  t449 = extract<47:40>(v3738)
  t450 = extract<39:32>(v3738)
  t451 = extract<31:24>(v3738)
  t452 = extract<23:16>(v3738)
  t453 = extract<15:8>(v3738)
  t454 = extract<63:56>(v3751)
  t455 = extract<55:48>(v3751)
  t456 = extract<47:40>(v3751)
  t457 = extract<39:32>(v3751)
  t458 = extract<31:24>(v3751)
  t459 = extract<23:16>(v3751)
  t460 = extract<15:8>(v3751)
  t461 = (extract<15:0>(v3620) + zext<?>(v3629))
  t462 = zext<?>(v3833)
  t463 = extract<63:56>(v3844)
  t464 = extract<55:48>(v3844)
  t465 = extract<47:40>(v3844)
  t466 = extract<39:32>(v3844)
  t467 = extract<31:24>(v3844)
  t468 = extract<23:16>(v3844)
  t469 = extract<15:8>(v3844)
  t470 = extract<63:56>(v3982)
  t471 = extract<55:48>(v3982)
  t472 = extract<47:40>(v3982)
  t473 = extract<39:32>(v3982)
  t474 = extract<31:24>(v3982)
  t475 = extract<23:16>(v3982)
  t476 = extract<15:8>(v3982)
  t477 = extract<63:56>(v4070)
  t478 = extract<55:48>(v4070)
  t479 = extract<47:40>(v4070)
  t480 = extract<39:32>(v4070)
  t481 = extract<31:24>(v4070)
  t482 = extract<23:16>(v4070)
  t483 = extract<15:8>(v4070)
  t484 = (v4141 - v4148)
  t485 = ((v4156 == 1) ? 0x1 : 0x0)
  t486 = (v4217 - v4224)
  t487 = ((v4232 == 1) ? 0x1 : 0x0)
  t488 = extract<63:56>(v4168)
  t489 = extract<55:48>(v4168)
  t490 = extract<47:40>(v4168)
  t491 = extract<39:32>(v4168)
  t492 = extract<31:24>(v4168)
  t493 = extract<23:16>(v4168)
  t494 = extract<15:8>(v4168)
  t495 = (v4302 - v4309)
  t496 = ((v4317 == 1) ? 0x1 : 0x0)
  t497 = extract<63:56>(v4376)
  t498 = extract<55:48>(v4376)
  t499 = extract<47:40>(v4376)
  t500 = extract<39:32>(v4376)
  t501 = extract<31:24>(v4376)
  t502 = extract<23:16>(v4376)
  t503 = extract<15:8>(v4376)
  t504 = ((((v4232 == 1) ? 0x1 : 0x0) & ((v4156 == 1) ? 0x1 : 0x0)) & ((v4317 == 1) ? 0x1 : 0x0))
  t505 = zext<?>(v4436)
  t506 = (v4437 & 0x1)
  t507 = extract<63:56>(v4441)
  t508 = extract<55:48>(v4441)
  t509 = extract<47:40>(v4441)
  t510 = extract<39:32>(v4441)
  t511 = extract<31:24>(v4440)
  t512 = extract<23:16>(v4440)
  t513 = extract<15:8>(v4440)
  t514 = extract<63:56>(v4515)
  t515 = extract<55:48>(v4515)
  t516 = extract<47:40>(v4515)
  t517 = extract<39:32>(v4515)
  t518 = extract<31:24>(v4515)
  t519 = extract<23:16>(v4515)
  t520 = extract<15:8>(v4515)
  t521 = extract<63:56>(v4726)
  t522 = extract<55:48>(v4726)
  t523 = extract<47:40>(v4726)
  t524 = extract<39:32>(v4726)
  t525 = extract<31:24>(v4726)
  t526 = extract<23:16>(v4726)
  t527 = extract<15:8>(v4726)
  t528 = extract<63:56>(v5298)
  t529 = extract<55:48>(v5298)
  t530 = extract<47:40>(v5298)
  t531 = extract<39:32>(v5298)
  t532 = extract<31:24>(v5298)
  t533 = extract<23:16>(v5298)
  t534 = extract<15:8>(v5298)
  t535 = extract<31:0>(v5322)
  t536 = extract<63:56>(v5528)
  t537 = extract<55:48>(v5528)
  t538 = extract<47:40>(v5528)
  t539 = extract<39:32>(v5528)
  t540 = extract<31:24>(v5528)
  t541 = extract<23:16>(v5528)
  t542 = extract<15:8>(v5528)
  t543 = extract<63:56>(v5696)
  t544 = extract<55:48>(v5696)
  t545 = extract<47:40>(v5696)
  t546 = extract<39:32>(v5696)
  t547 = extract<31:24>(v5696)
  t548 = extract<23:16>(v5696)
  t549 = extract<15:8>(v5696)
  t550 = extract<63:56>(v6001)
  t551 = extract<55:48>(v6001)
  t552 = extract<47:40>(v6001)
  t553 = extract<39:32>(v6001)
  t554 = extract<31:24>(v6001)
  t555 = extract<23:16>(v6001)
  t556 = extract<15:8>(v6001)
  t557 = extract<63:56>(v6220)
  t558 = extract<55:48>(v6220)
  t559 = extract<47:40>(v6220)
  t560 = extract<39:32>(v6220)
  t561 = extract<31:24>(v6220)
  t562 = extract<23:16>(v6220)
  t563 = extract<15:8>(v6220)
  t564 = extract<63:56>(v6302)
  t565 = extract<55:48>(v6302)
  t566 = extract<47:40>(v6302)
  t567 = extract<39:32>(v6302)
  t568 = extract<31:24>(v6302)
  t569 = extract<23:16>(v6302)
  t570 = extract<15:8>(v6302)
  t571 = extract<63:56>(v6346)
  t572 = extract<55:48>(v6346)
  t573 = extract<47:40>(v6346)
  t574 = extract<39:32>(v6346)
  t575 = extract<31:24>(v6346)
  t576 = extract<23:16>(v6346)
  t577 = extract<15:8>(v6346)
  t578 = extract<63:56>(v6567)
  t579 = extract<55:48>(v6567)
  t580 = extract<47:40>(v6567)
  t581 = extract<39:32>(v6567)
  t582 = extract<31:24>(v6567)
  t583 = extract<23:16>(v6567)
  t584 = extract<15:8>(v6567)
  t585 = extract<63:56>(v6616)
  t586 = extract<55:48>(v6616)
  t587 = extract<47:40>(v6616)
  t588 = extract<39:32>(v6616)
  t589 = extract<31:24>(v6616)
  t590 = extract<23:16>(v6616)
  t591 = extract<15:8>(v6616)
  t592 = extract<31:0>(v6838)
  t593 = extract<31:0>(v6812)
  t594 = extract<31:0>(v6861)
  t595 = (extract<31:0>(v6868) + extract<31:0>(v6950))
  t596 = extract<31:0>(v6963)
  t597 = extract<31:0>(v6994)
  t598 = extract<7:0>(v7188)
  t599 = extract<31:24>(v7174)
  t600 = extract<23:16>(v7174)
  t601 = extract<15:8>(v7174)
  t602 = extract<31:0>(v7174)
  t603 = extract<15:8>(v7206)
  t604 = extract<7:0>(v7206)
  t605 = extract<15:0>(v7206)
  t606 = extract<63:56>(v7476)
  t607 = extract<55:48>(v7476)
  t608 = extract<47:40>(v7476)
  t609 = extract<39:32>(v7476)
  t610 = extract<31:24>(v7476)
  t611 = extract<23:16>(v7476)
  t612 = extract<15:8>(v7476)
  t613 = extract<63:56>(v7480)
  t614 = extract<55:48>(v7480)
  t615 = extract<47:40>(v7480)
  t616 = extract<39:32>(v7480)
  t617 = extract<31:24>(v7480)
  t618 = extract<23:16>(v7480)
  t619 = extract<15:8>(v7480)
  t620 = extract<63:56>(v7500)
  t621 = extract<55:48>(v7500)
  t622 = extract<47:40>(v7500)
  t623 = extract<39:32>(v7500)
  t624 = extract<31:24>(v7500)
  t625 = extract<23:16>(v7500)
  t626 = extract<15:8>(v7500)
  t627 = extract<63:56>(v7496)
  t628 = extract<55:48>(v7496)
  t629 = extract<47:40>(v7496)
  t630 = extract<39:32>(v7496)
  t631 = extract<31:24>(v7496)
  t632 = extract<23:16>(v7496)
  t633 = extract<15:8>(v7496)
  t634 = extract<63:56>(v7488)
  t635 = extract<55:48>(v7488)
  t636 = extract<47:40>(v7488)
  t637 = extract<39:32>(v7488)
  t638 = extract<31:24>(v7488)
  t639 = extract<23:16>(v7488)
  t640 = extract<15:8>(v7488)
  t641 = extract<7:0>(v7765)
  t642 = (0x2 * extract<7:0>(v7765))
  t643 = (0x3 * extract<7:0>(v7765))
  t644 = (0x4 * extract<7:0>(v7765))
  t645 = (0x5 * extract<7:0>(v7765))
  t646 = (0x6 * extract<7:0>(v7765))
  t647 = (0x7 * extract<7:0>(v7765))
  t648 = (0x8 * extract<7:0>(v7765))
  t649 = (0x9 * extract<7:0>(v7765))
  t650 = (0xa * extract<7:0>(v7765))
  t651 = (0xb * extract<7:0>(v7765))
  t652 = (0xc * extract<7:0>(v7765))
  t653 = (0xd * extract<7:0>(v7765))
  t654 = (0xe * extract<7:0>(v7765))
  t655 = (0xf * extract<7:0>(v7765))
  t656 = (0x10 * extract<7:0>(v7765))
  t657 = (0x11 * extract<7:0>(v7765))
  t658 = (0x12 * extract<7:0>(v7765))
  t659 = (0x13 * extract<7:0>(v7765))
  t660 = (0x14 * extract<7:0>(v7765))
  t661 = (0x15 * extract<7:0>(v7765))
  t662 = (0x16 * extract<7:0>(v7765))
  t663 = (0x17 * extract<7:0>(v7765))
  t664 = (0x18 * extract<7:0>(v7765))
  t665 = (0x19 * extract<7:0>(v7765))
  t666 = (0x1a * extract<7:0>(v7765))
  t667 = (0x1b * extract<7:0>(v7765))
  t668 = (0x1c * extract<7:0>(v7765))
  t669 = (0x1d * extract<7:0>(v7765))
  t670 = (0x1e * extract<7:0>(v7765))
  t671 = (0x1f * extract<7:0>(v7765))
  t672 = (0x20 * extract<7:0>(v7765))
  t673 = (0x21 * extract<7:0>(v7765))
  t674 = (0x22 * extract<7:0>(v7765))
  t675 = (0x23 * extract<7:0>(v7765))
  t676 = (0x24 * extract<7:0>(v7765))
  t677 = (0x25 * extract<7:0>(v7765))
  t678 = (0x26 * extract<7:0>(v7765))
  t679 = (0x27 * extract<7:0>(v7765))
  t680 = (0x28 * extract<7:0>(v7765))
  t681 = (0x29 * extract<7:0>(v7765))
  t682 = (0x2a * extract<7:0>(v7765))
  t683 = (0x2b * extract<7:0>(v7765))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b9b0d7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1814a86c6: mov rbp, rsp
    rbp = v2774;

    // 0x1814a86d0: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x1814a86df: mov rcx, rax
    rcx = v2798;

    // 0x1814a86e2: sub rcx, rdi
    rcx = t1;

    // 0x1814a86e5: mov r15, qword ptr [r12 + 0x199]
    r15 = v2735;

    // 0x1814a8701: mov r9, r8
    r9 = v2829;

    // 0x1814a8736: mov rdx, r8
    rdx = v2880;

    // 0x1814a8739: or rdx, r9
    rdx = v2831;

    // 0x1814a873c: mov r14, r9
    r14 = v2831;

    // 0x1814a876d: mov rsi, r8
    rsi = v2948;

    // 0x1814a878c: mov r9, rdi
    r9 = v2796;

    // 0x1814a878f: xor r9, r8
    r9 = t2;

    // 0x1814a8792: imul r9, r8
    r9 = t3;

    // 0x1814a8796: mov rcx, r9
    rcx = v2999;

    // 0x1814a8799: shr rcx, 0x3c
    rcx = t4;

    // 0x1814a879d: mov r11, r9
    r11 = v2999;

    // 0x1814a87a0: shr r11, 0x20
    r11 = t5;

    // 0x1814a87a4: shr r11, cl
    r11 = t6;

    // 0x1814a87a7: xor r11, r9
    r11 = t7;

    // 0x1814a87aa: imul r11, r8
    r11 = t8;

    // 0x1814a87b8: mov r9, rdi
    r9 = v2796;

    // 0x1814a87bb: xor r9, r8
    r9 = t9;

    // 0x1814a87be: imul r9, r8
    r9 = t10;

    // 0x1814a87c2: mov rcx, r9
    rcx = v3050;

    // 0x1814a87c5: shr rcx, 0x3c
    rcx = t11;

    // 0x1814a87c9: mov r10, r9
    r10 = v3050;

    // 0x1814a87cc: shr r10, 0x20
    r10 = t12;

    // 0x1814a87d0: shr r10, cl
    r10 = t13;

    // 0x1814a87d3: xor r10, r9
    r10 = t14;

    // 0x1814a87d6: imul r10, r8
    r10 = t15;

    // 0x1814a87da: xor r10, r11
    r10 = t16;

    // 0x1814a87e7: xor r8, r10
    r8 = t17;

    // 0x1814a87f4: mov r10, rdi
    r10 = v2796;

    // 0x1814a87f7: xor r10, r9
    r10 = t18;

    // 0x1814a87fa: imul r10, r9
    r10 = t19;

    // 0x1814a87fe: mov rcx, r10
    rcx = v3117;

    // 0x1814a8801: shr rcx, 0x3c
    rcx = t20;

    // 0x1814a8805: mov rbx, r10
    rbx = v3117;

    // 0x1814a8808: shr rbx, 0x20
    rbx = t21;

    // 0x1814a880c: shr rbx, cl
    rbx = t22;

    // 0x1814a880f: xor rbx, r10
    rbx = t23;

    // 0x1814a8812: imul rbx, r9
    rbx = t24;

    // 0x1814a8816: xor rbx, r11
    rbx = t25;

    // 0x1814a8823: xor rcx, rbx
    rcx = t26;

    // 0x1814a8828: or rcx, r8
    rcx = t27;

    // 0x1814a882b: sete bl
    rbx = t28;

    // 0x1814a8838: mov r9, rdi
    r9 = v2796;

    // 0x1814a883b: xor r9, r8
    r9 = t29;

    // 0x1814a883e: imul r9, r8
    r9 = t30;

    // 0x1814a8842: mov rcx, r9
    rcx = v3200;

    // 0x1814a8845: shr rcx, 0x3c
    rcx = t31;

    // 0x1814a8849: mov r10, r9
    r10 = v3200;

    // 0x1814a884c: shr r10, 0x20
    r10 = t32;

    // 0x1814a8850: shr r10, cl
    r10 = t33;

    // 0x1814a8853: xor r10, r9
    r10 = t34;

    // 0x1814a8856: imul r10, r8
    r10 = t35;

    // 0x1814a885a: xor r10, r11
    r10 = t36;

    // 0x1814a886f: sete cl
    rcx = t37;

    // 0x1814a8872: and ecx, ebx
    rcx = t38;

    // 0x1814a8874: mov r8, rcx
    r8 = v3262;

    // 0x1814a8895: xor r9, qword ptr [r12 + 0xa0]
    r9 = t39;

    // 0x1814a88ae: imul rcx, r8
    rcx = t40;

    // 0x1814a88b2: add rcx, qword ptr [r12 + 0x50]
    rcx = t41;

    // 0x1814a88d2: mov r9, r8
    r9 = v3361;

    // 0x1814a88e9: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1814a890b: mov r8, rdi
    r8 = v2796;

    // 0x1814a890e: sub r8, rax
    r8 = t42;

    // 0x1814a891e: add r8, rax
    r8 = t43;

    // 0x1814a8921: imul rcx, r9
    rcx = v3416;

    // 0x1814a8925: sub r8, rcx
    r8 = t44;

    // 0x1814a8928: mov r13, r12
    r13 = v2673;

    // 0x1814a8935: add r10, r8
    r10 = t45;

    // 0x1814a8938: mov r9, qword ptr [rbp - 0x10]
    r9 = v2850;

    // 0x1814a893c: imul r10, r9
    r10 = v3467;

    // 0x1814a8940: add r10, rcx
    r10 = t46;

    // 0x1814a8943: lea rax, [r10 + rbp]
    rax = t47;

    // 0x1814a8947: add rax, -0x170
    rax = t48;

    // 0x1814a8951: neg r10
    r10 = t49;

    // 0x1814a895c: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x1814a8966: mov ecx, r10d
    rcx = t50;

    // 0x1814a8969: and ecx, ebx
    rcx = t51;

    // 0x1814a896b: lea eax, [r10 + 0x80]
    rax = t52;

    // 0x1814a8972: and eax, ebx
    rax = t53;

    // 0x1814a8974: mov r8, r10
    r8 = v3533;

    // 0x1814a8977: shr r8, 0x19
    r8 = t54;

    // 0x1814a897b: mov r14d, r8d
    r14 = t55;

    // 0x1814a897e: and r14d, ebx
    r14 = t56;

    // 0x1814a8983: adc r8d, 0
    r8 = t57;

    // 0x1814a8987: and ebx, r8d
    rbx = t58;

    // 0x1814a898a: shl r8, 0x19
    r8 = t59;

    // 0x1814a898e: or rax, r8
    rax = t60;

    // 0x1814a8991: mov rcx, r10
    rcx = v3533;

    // 0x1814a8994: shr rcx, 0x32
    rcx = t61;

    // 0x1814a89ac: adc cx, 0
    rcx = t62;

    // 0x1814a89b4: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x1814a89bf: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x1814a89cb: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x1814a89d7: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x1814a89e6: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x1814a89f5: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x1814a8a04: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x1814a8a13: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x1814a8a22: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x1814a8a64: and rdx, rax
    rdx = t63;

    // 0x1814a8a67: movzx eax, cx
    rax = t64;

    // 0x1814a8a6a: shl rax, 0x32
    rax = t65;

    // 0x1814a8a6e: or rdx, rax
    rdx = t66;

    // 0x1814a8a7e: sub rax, rdx
    rax = t67;

    // 0x1814a8a81: mov rsi, rdx
    rsi = v3844;

    // 0x1814a8a95: xor rdi, rdx
    rdi = t68;

    // 0x1814a8a98: imul rdi, rdx
    rdi = t69;

    // 0x1814a8a9c: mov rcx, rdi
    rcx = v3890;

    // 0x1814a8a9f: shr rcx, 0x3c
    rcx = t70;

    // 0x1814a8aa3: mov r8, rdi
    r8 = v3890;

    // 0x1814a8aa6: shr r8, 0x20
    r8 = t71;

    // 0x1814a8aaa: shr r8, cl
    r8 = t72;

    // 0x1814a8ab7: add r14, rax
    r14 = t73;

    // 0x1814a8aba: xor r8, rdi
    r8 = t74;

    // 0x1814a8abd: imul r8, rdx
    r8 = t75;

    // 0x1814a8acb: mov rbx, r10
    rbx = v3533;

    // 0x1814a8ace: mov rdi, r10
    rdi = v3533;

    // 0x1814a8ad1: xor rdi, rax
    rdi = t76;

    // 0x1814a8ad4: imul rdi, rax
    rdi = t77;

    // 0x1814a8ad8: mov rcx, rdi
    rcx = v3953;

    // 0x1814a8adb: shr rcx, 0x3c
    rcx = t78;

    // 0x1814a8adf: mov rdx, rdi
    rdx = v3953;

    // 0x1814a8ae2: shr rdx, 0x20
    rdx = t79;

    // 0x1814a8ae6: shr rdx, cl
    rdx = t80;

    // 0x1814a8ae9: xor r8, r11
    r8 = t81;

    // 0x1814a8aec: mov r10, r8
    r10 = v3982;

    // 0x1814a8af6: xor rdx, rdi
    rdx = t82;

    // 0x1814a8af9: imul rdx, rax
    rdx = t83;

    // 0x1814a8b07: mov rdi, rbx
    rdi = v3942;

    // 0x1814a8b0a: xor rdi, rax
    rdi = t84;

    // 0x1814a8b0d: imul rdi, rax
    rdi = t85;

    // 0x1814a8b11: mov rcx, rdi
    rcx = v4024;

    // 0x1814a8b14: shr rcx, 0x3c
    rcx = t86;

    // 0x1814a8b18: mov r8, rdi
    r8 = v4024;

    // 0x1814a8b1b: shr r8, 0x20
    r8 = t87;

    // 0x1814a8b1f: shr r8, cl
    r8 = t88;

    // 0x1814a8b22: xor r8, rdi
    r8 = t89;

    // 0x1814a8b25: imul r8, rax
    r8 = t90;

    // 0x1814a8b29: imul r14, r9
    r14 = v3921;

    // 0x1814a8b2d: mov r13, r9
    r13 = v3475;

    // 0x1814a8b30: add r14, rsi
    r14 = t91;

    // 0x1814a8b41: add rdi, r10
    rdi = t92;

    // 0x1814a8b44: imul rdi, qword ptr [rbp - 0x48]
    rdi = t93;

    // 0x1814a8b49: mov r10, qword ptr [rbp - 0x90]
    r10 = v3361;

    // 0x1814a8b60: sub rax, rdi
    rax = t94;

    // 0x1814a8b6a: imul rax, rcx
    rax = v4116;

    // 0x1814a8b6e: xor r8, rdx
    r8 = t95;

    // 0x1814a8b7e: sete r14b
    r14 = t96;

    // 0x1814a8b90: mov r11, rbx
    r11 = v3942;

    // 0x1814a8b93: mov r9, rbx
    r9 = v3942;

    // 0x1814a8b96: xor r11, r8
    r11 = t97;

    // 0x1814a8b99: imul r11, r8
    r11 = t98;

    // 0x1814a8b9d: mov rcx, r11
    rcx = v4177;

    // 0x1814a8ba0: shr rcx, 0x3c
    rcx = t99;

    // 0x1814a8ba4: mov rbx, r11
    rbx = v4177;

    // 0x1814a8ba7: shr rbx, 0x20
    rbx = t100;

    // 0x1814a8bab: shr rbx, cl
    rbx = t101;

    // 0x1814a8bae: xor rbx, r11
    rbx = t102;

    // 0x1814a8bb1: imul rbx, r8
    rbx = t103;

    // 0x1814a8bb5: xor rbx, rdx
    rbx = t104;

    // 0x1814a8bc5: sete sil
    rsi = t105;

    // 0x1814a8bd7: mov r11, r9
    r11 = v4168;

    // 0x1814a8bde: xor r11, r8
    r11 = t106;

    // 0x1814a8be1: imul r11, r8
    r11 = t107;

    // 0x1814a8be5: mov rcx, r11
    rcx = v4262;

    // 0x1814a8be8: shr rcx, 0x3c
    rcx = t108;

    // 0x1814a8bec: mov rbx, r11
    rbx = v4262;

    // 0x1814a8bef: shr rbx, 0x20
    rbx = t109;

    // 0x1814a8bf3: shr rbx, cl
    rbx = t110;

    // 0x1814a8bf6: xor rbx, r11
    rbx = t111;

    // 0x1814a8bf9: imul rbx, r8
    rbx = t112;

    // 0x1814a8bfd: xor rbx, rdx
    rbx = t113;

    // 0x1814a8c0d: sete bl
    rbx = t114;

    // 0x1814a8c1d: mov r11, r9
    r11 = v4168;

    // 0x1814a8c20: xor r11, r8
    r11 = t115;

    // 0x1814a8c23: imul r11, r8
    r11 = t116;

    // 0x1814a8c27: mov rcx, r11
    rcx = v4336;

    // 0x1814a8c2a: shr rcx, 0x3c
    rcx = t117;

    // 0x1814a8c2e: mov r9, r11
    r9 = v4336;

    // 0x1814a8c31: shr r9, 0x20
    r9 = t118;

    // 0x1814a8c35: shr r9, cl
    r9 = t119;

    // 0x1814a8c38: xor r9, r11
    r9 = t120;

    // 0x1814a8c3b: imul r9, r8
    r9 = t121;

    // 0x1814a8c3f: xor r9, rdx
    r9 = t122;

    // 0x1814a8c49: add rax, rdi
    rax = t123;

    // 0x1814a8c4c: mov rcx, r9
    rcx = v4376;

    // 0x1814a8c4f: sub rcx, rax
    rcx = t124;

    // 0x1814a8c5c: add rdx, rcx
    rdx = t125;

    // 0x1814a8c5f: and sil, r14b
    rsi = t126;

    // 0x1814a8c62: and sil, bl
    rsi = t127;

    // 0x1814a8c65: movzx ecx, sil
    rcx = t128;

    // 0x1814a8c69: and ecx, r10d
    rcx = t129;

    // 0x1814a8c70: imul rdx, rcx
    rdx = t130;

    // 0x1814a8c74: mov rsi, rdx
    rsi = v4459;

    // 0x1814a8c81: mov r14, r12
    r14 = v3764;

    // 0x1814a8c84: mov r11, r12
    r11 = v3764;

    // 0x1814a8c87: xor r11, r8
    r11 = v4465;

    // 0x1814a8c8e: mov rcx, r11
    rcx = v4478;

    // 0x1814a8c95: mov rdx, r11
    rdx = v4478;

    // 0x1814a8c9f: add rsi, rax
    rsi = t131;

    // 0x1814a8ca2: mov r9, rsi
    r9 = v4507;

    // 0x1814a8cb6: mov r8, r12
    r8 = v3764;

    // 0x1814a8cb9: xor r8, rax
    r8 = v4528;

    // 0x1814a8cc0: mov rcx, r8
    rcx = v4539;

    // 0x1814a8cc7: mov r11, r8
    r11 = v4539;

    // 0x1814a8cf2: mov r11, r12
    r11 = v3764;

    // 0x1814a8cf5: xor r11, r8
    r11 = v4595;

    // 0x1814a8cfc: mov rcx, r11
    rcx = v4606;

    // 0x1814a8d03: mov rbx, r11
    rbx = v4606;

    // 0x1814a8d30: mov r11, r15
    r11 = v2810;

    // 0x1814a8d37: mov rdi, r13
    rdi = v4068;

    // 0x1814a8d47: sub r8, rsi
    r8 = t132;

    // 0x1814a8d51: imul r8, rsi
    r8 = v4701;

    // 0x1814a8d55: mov r15, r8
    r15 = v4722;

    // 0x1814a8d6c: mov rsi, r12
    rsi = v3764;

    // 0x1814a8d6f: xor rsi, rax
    rsi = v4744;

    // 0x1814a8d76: mov rcx, rsi
    rcx = v4755;

    // 0x1814a8d7d: mov rbx, rsi
    rbx = v4755;

    // 0x1814a8db3: mov rsi, r12
    rsi = v3764;

    // 0x1814a8db6: xor rsi, rax
    rsi = v4830;

    // 0x1814a8dbd: mov rcx, rsi
    rcx = v4841;

    // 0x1814a8dc4: mov rdi, rsi
    rdi = v4841;

    // 0x1814a8ddf: mov rax, rdi
    rax = v4881;

    // 0x1814a8de2: sub rax, r9
    rax = t133;

    // 0x1814a8de5: mov r12, r9
    r12 = v4515;

    // 0x1814a8def: mov r9, r15
    r9 = v4726;

    // 0x1814a8df9: sub rax, r15
    rax = t134;

    // 0x1814a8e06: add r15, rax
    r15 = t135;

    // 0x1814a8e13: mov r13, r14
    r13 = v4467;

    // 0x1814a8e16: mov rbx, r14
    rbx = v4467;

    // 0x1814a8e19: xor rbx, rdi
    rbx = v4953;

    // 0x1814a8e20: mov rcx, rbx
    rcx = v4966;

    // 0x1814a8e27: mov rdx, rbx
    rdx = v4966;

    // 0x1814a8e3e: mov rax, r14
    rax = v4467;

    // 0x1814a8e41: xor rax, rbx
    rax = v5002;

    // 0x1814a8e48: mov rcx, rax
    rcx = v5013;

    // 0x1814a8e4f: mov r14, rax
    r14 = v5013;

    // 0x1814a8e79: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2831;

    // 0x1814a8e83: lea r11, [r9 + r15]
    r11 = v4922;

    // 0x1814a8e87: add r11, r12
    r11 = t136;

    // 0x1814a8e94: sub rax, r11
    rax = t137;

    // 0x1814a8ec8: mov r8, r13
    r8 = v4955;

    // 0x1814a8ecb: mov rbx, r13
    rbx = v4955;

    // 0x1814a8ece: xor rbx, rdi
    rbx = v5171;

    // 0x1814a8ed5: mov rcx, rbx
    rcx = v5184;

    // 0x1814a8edc: mov r14, rbx
    r14 = v5184;

    // 0x1814a8efd: sete r9b
    r9 = t138;

    // 0x1814a8f0b: mov r14, r13
    r14 = v4955;

    // 0x1814a8f15: xor r14, rdi
    r14 = v5243;

    // 0x1814a8f1c: mov rcx, r14
    rcx = v5265;

    // 0x1814a8f23: mov rbx, r14
    rbx = v5265;

    // 0x1814a8f2d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3491;

    // 0x1814a8f31: mov r13, qword ptr [rbp - 0x30]
    r13 = v3518;

    // 0x1814a8f35: mov r12, qword ptr [rbp - 0x28]
    r12 = v4070;

    // 0x1814a8f45: and r9b, sil
    r9 = t138;

    // 0x1814a8f4c: mov edi, r9d
    rdi = t139;

    // 0x1814a8f4f: and dil, r10b
    rdi = t140;

    // 0x1814a8f78: xor r8, r10
    r8 = v5378;

    // 0x1814a8f7f: mov rcx, r8
    rcx = v5387;

    // 0x1814a8f86: mov rsi, r8
    rsi = v5387;

    // 0x1814a8f9e: mov rcx, rsi
    rcx = v5427;

    // 0x1814a8fa1: sub rcx, qword ptr [rbp - 0xb8]
    rcx = t141;

    // 0x1814a8fa8: sub rcx, qword ptr [rbp - 0xc0]
    rcx = t142;

    // 0x1814a8faf: sub rcx, r15
    rcx = v5455;

    // 0x1814a8fb2: sub rcx, rax
    rcx = v5463;

    // 0x1814a8fbf: add rdx, rcx
    rdx = t143;

    // 0x1814a8fc2: add r11, qword ptr [rbp - 0xa0]
    r11 = t144;

    // 0x1814a8fc9: add r11, rax
    r11 = v5489;

    // 0x1814a8fe1: add r11, rax
    r11 = t145;

    // 0x1814a8fe4: add r11, rdx
    r11 = v5520;

    // 0x1814a8ff5: mov r9, qword ptr [rbp - 0x70]
    r9 = v2810;

    // 0x1814a8ffc: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3385;

    // 0x1814a9006: mov rax, qword ptr [rbp - 0x20]
    rax = v4168;

    // 0x1814a900a: sub rax, rcx
    rax = t146;

    // 0x1814a9017: add rdx, rax
    rdx = t147;

    // 0x1814a9025: or r14, qword ptr [rbp - 0x10]
    r14 = v5119;

    // 0x1814a9029: or rsi, qword ptr [rbp - 0xa8]
    rsi = v2880;

    // 0x1814a9030: mov r12, qword ptr [rbp - 0x78]
    r12 = v5066;

    // 0x1814a9034: or rsi, r12
    rsi = v5622;

    // 0x1814a9037: or rsi, r14
    rsi = v5608;

    // 0x1814a904b: add rdx, rsi
    rdx = v5644;

    // 0x1814a904e: mov r13, qword ptr [rbp - 0x40]
    r13 = v2673;

    // 0x1814a9064: mov rax, qword ptr [rbp - 0xd0]
    rax = v3673;

    // 0x1814a906b: imul rcx, rax
    rcx = t148;

    // 0x1814a9073: add rcx, rax
    rcx = v5686;

    // 0x1814a9084: mov rax, r9
    rax = v5549;

    // 0x1814a90ae: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3686;

    // 0x1814a90b5: imul rsi, r8
    rsi = t149;

    // 0x1814a90b9: sub r8, rdx
    r8 = t150;

    // 0x1814a90c6: add r8, r9
    r8 = t151;

    // 0x1814a90c9: mov r13, qword ptr [rbp - 0x48]
    r13 = v3262;

    // 0x1814a90cd: mov r10, r13
    r10 = v5771;

    // 0x1814a90d0: imul r10, r8
    r10 = t152;

    // 0x1814a90d4: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3751;

    // 0x1814a90db: xor rcx, r11
    rcx = t153;

    // 0x1814a90de: add rdx, r10
    rdx = t154;

    // 0x1814a90e1: sub r9, rdx
    r9 = t155;

    // 0x1814a90e4: add rcx, r9
    rcx = t156;

    // 0x1814a90e7: imul rcx, qword ptr [rbp - 0x58]
    rcx = v5804;

    // 0x1814a90ec: add r10, rcx
    r10 = t157;

    // 0x1814a90ef: sub r8, r10
    r8 = t158;

    // 0x1814a90ff: sub rdi, rdx
    rdi = t159;

    // 0x1814a9102: add rdi, r10
    rdi = t160;

    // 0x1814a9105: mov r10, r8
    r10 = v5824;

    // 0x1814a9108: imul r10, qword ptr [rbp - 0x50]
    r10 = t161;

    // 0x1814a910d: sub rdi, rcx
    rdi = t162;

    // 0x1814a9110: sub rdi, r10
    rdi = t163;

    // 0x1814a911d: add rbx, rdi
    rbx = t164;

    // 0x1814a9120: add rsi, r9
    rsi = t165;

    // 0x1814a9123: sub rsi, rcx
    rsi = t166;

    // 0x1814a9126: add rcx, rdx
    rcx = t167;

    // 0x1814a9129: sub r8, r10
    r8 = t168;

    // 0x1814a912c: sub rsi, r10
    rsi = t169;

    // 0x1814a912f: add rcx, r10
    rcx = t170;

    // 0x1814a9132: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4709;

    // 0x1814a9136: imul rbx, rdi
    rbx = v5881;

    // 0x1814a913a: sub r8, rbx
    r8 = t171;

    // 0x1814a913d: sub rsi, rbx
    rsi = t172;

    // 0x1814a9140: add rcx, rbx
    rcx = t173;

    // 0x1814a9147: sub rsi, r8
    rsi = v5951;

    // 0x1814a914a: add rcx, r8
    rcx = v5959;

    // 0x1814a9157: add rdx, rcx
    rdx = t174;

    // 0x1814a915e: add rdx, rsi
    rdx = v5989;

    // 0x1814a9161: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2673;

    // 0x1814a9183: xor rdx, r11
    rdx = t175;

    // 0x1814a9190: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3699;

    // 0x1814a9197: imul rcx, rsi
    rcx = t176;

    // 0x1814a919b: sub rsi, rdx
    rsi = t177;

    // 0x1814a919e: mov r8, r13
    r8 = v5771;

    // 0x1814a91a1: imul r8, rsi
    r8 = t178;

    // 0x1814a91a5: lea r9, [r8 + rdx]
    r9 = t179;

    // 0x1814a91a9: mov rax, qword ptr [rbp - 0xe0]
    rax = v3844;

    // 0x1814a91b0: sub rax, r9
    rax = t180;

    // 0x1814a91b3: mov r12, qword ptr [rbp - 0x58]
    r12 = v4124;

    // 0x1814a91b7: imul rax, r12
    rax = v6074;

    // 0x1814a91bb: add r8, rax
    r8 = t181;

    // 0x1814a91be: sub rsi, r8
    rsi = t182;

    // 0x1814a91c1: mov r8, rsi
    r8 = v6096;

    // 0x1814a91c4: mov r11, qword ptr [rbp - 0x50]
    r11 = v4441;

    // 0x1814a91c8: imul r8, r11
    r8 = t183;

    // 0x1814a91cc: mov r10, qword ptr [rbp - 0x98]
    r10 = v3301;

    // 0x1814a91d3: sub r10, r9
    r10 = t184;

    // 0x1814a91d6: sub r10, rax
    r10 = t185;

    // 0x1814a91d9: sub r10, r8
    r10 = t186;

    // 0x1814a91dc: imul r10, rdi
    r10 = v6130;

    // 0x1814a91e0: lea rbx, [r9 + rax]
    rbx = t187;

    // 0x1814a91e4: lea r15, [r8 + r10]
    r15 = t188;

    // 0x1814a91e8: add rbx, r15
    rbx = t189;

    // 0x1814a91eb: sub rsi, r15
    rsi = t190;

    // 0x1814a91ee: sub rcx, r9
    rcx = t191;

    // 0x1814a91f1: sub rcx, rax
    rcx = t192;

    // 0x1814a91f4: sub rcx, r8
    rcx = t193;

    // 0x1814a91f7: sub rcx, r10
    rcx = t194;

    // 0x1814a91fa: mov rax, qword ptr [rbp - 0x78]
    rax = v5066;

    // 0x1814a9202: add rbx, rsi
    rbx = v6146;

    // 0x1814a9205: sub rcx, rsi
    rcx = v6186;

    // 0x1814a920c: add rcx, rbx
    rcx = v6200;

    // 0x1814a920f: mov r9, qword ptr [rbp - 0x40]
    r9 = v2673;

    // 0x1814a921a: mov r10, r12
    r10 = v6082;

    // 0x1814a921d: mov rsi, r12
    rsi = v6082;

    // 0x1814a9223: mov rbx, r11
    rbx = v6106;

    // 0x1814a9226: or rsi, r11
    rsi = t195;

    // 0x1814a9229: or rsi, r14
    rsi = v6254;

    // 0x1814a922c: mov r8, r13
    r8 = v5771;

    // 0x1814a922f: mov rcx, r13
    rcx = v5771;

    // 0x1814a9232: or rcx, rax
    rcx = v6270;

    // 0x1814a9235: mov r11, rax
    r11 = v6194;

    // 0x1814a9238: or rcx, rsi
    rcx = t196;

    // 0x1814a923b: mov rax, qword ptr [rbp - 0x110]
    rax = v3712;

    // 0x1814a9242: sub rax, rdx
    rax = t197;

    // 0x1814a9245: imul rax, rcx
    rax = t198;

    // 0x1814a9249: add rax, rdx
    rax = t199;

    // 0x1814a924c: mov r13, r9
    r13 = v6228;

    // 0x1814a9260: mov rax, qword ptr [rbp - 0x118]
    rax = v3725;

    // 0x1814a9267: imul rdx, rax
    rdx = t200;

    // 0x1814a9273: add rdx, rax
    rdx = v6325;

    // 0x1814a9287: mov r12, qword ptr [rbp - 0x70]
    r12 = v2810;

    // 0x1814a928e: mov rax, qword ptr [rbp - 0x120]
    rax = v3738;

    // 0x1814a9295: mov r9, rax
    r9 = v6376;

    // 0x1814a9298: sub r9, rsi
    r9 = t201;

    // 0x1814a929b: mov rdx, r10
    rdx = v6241;

    // 0x1814a929e: or rdx, r8
    rdx = t202;

    // 0x1814a92a1: or rdx, rbx
    rdx = t203;

    // 0x1814a92ae: lea r10, [r9 + r8]
    r10 = t204;

    // 0x1814a92b2: imul rdx, r10
    rdx = t205;

    // 0x1814a92b6: sub r8, rdx
    r8 = t206;

    // 0x1814a92b9: mov rbx, r8
    rbx = v6412;

    // 0x1814a92bc: add r8, r9
    r8 = t207;

    // 0x1814a92d1: and rax, r10
    rax = t208;

    // 0x1814a92d8: or r9, rax
    r9 = t209;

    // 0x1814a92e5: imul r15, r9
    r15 = t210;

    // 0x1814a92e9: sub rbx, rsi
    rbx = t211;

    // 0x1814a92ec: mov r9, qword ptr [rbp - 0x98]
    r9 = v3301;

    // 0x1814a92f3: add r9, rbx
    r9 = t212;

    // 0x1814a92f6: add r15, rbx
    r15 = t213;

    // 0x1814a92f9: add rdx, rsi
    rdx = t214;

    // 0x1814a92fc: imul r9, rdi
    r9 = v6481;

    // 0x1814a9300: sub r8, r9
    r8 = t215;

    // 0x1814a9303: sub r15, r9
    r15 = t216;

    // 0x1814a9306: add rdx, r9
    rdx = t217;

    // 0x1814a930d: sub r15, r8
    r15 = v6517;

    // 0x1814a9310: add rdx, r8
    rdx = v6525;

    // 0x1814a931d: add rsi, rdx
    rsi = t218;

    // 0x1814a9324: add rsi, r15
    rsi = v6555;

    // 0x1814a932e: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4955;

    // 0x1814a9338: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3792;

    // 0x1814a933f: or r10, rbx
    r10 = v6595;

    // 0x1814a9345: imul r9, rcx
    r9 = t219;

    // 0x1814a9349: add r9, r10
    r9 = t220;

    // 0x1814a934c: mov rax, qword ptr [rbp - 0x130]
    rax = v3779;

    // 0x1814a9364: mov r10, qword ptr [rbp - 0x138]
    r10 = v3766;

    // 0x1814a9385: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5588;

    // 0x1814a93a8: or rax, r12
    rax = v6664;

    // 0x1814a93ab: or rax, r8
    rax = v6695;

    // 0x1814a93ae: or rax, r11
    rax = v6279;

    // 0x1814a93b1: mov r14, r11
    r14 = v6279;

    // 0x1814a93bb: add rdx, r10
    rdx = v6734;

    // 0x1814a93be: add rax, qword ptr [rbp - 0x148]
    rax = v2948;

    // 0x1814a93eb: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3660;

    // 0x1814a93f5: add r9, qword ptr [rbp - 0x108]
    r9 = t221;

    // 0x1814a93fc: mov cl, byte ptr [rbp - 2]
    rcx = t222;

    // 0x1814a93ff: and cl, byte ptr [rbp - 0x90]
    rcx = t223;

    // 0x1814a9405: mov al, byte ptr [rbp - 3]
    rax = t224;

    // 0x1814a9408: and al, byte ptr [rbp - 1]
    rax = t225;

    // 0x1814a940b: and cl, al
    rcx = t226;

    // 0x1814a940d: mov eax, ecx
    rax = t227;

    // 0x1814a940f: mov ecx, r9d
    rcx = t228;

    // 0x1814a9412: mov rdx, rbx
    rdx = v6595;

    // 0x1814a9415: sub cl, dl
    rcx = t229;

    // 0x1814a9417: mul cl
    rax = t230;

    // 0x1814a9419: mov ecx, eax
    rcx = t231;

    // 0x1814a941b: add cl, dl
    rcx = t232;

    // 0x1814a9438: mov al, 0x2e
    rax = t233;

    // 0x1814a943a: sub al, cl
    rax = t234;

    // 0x1814a944c: sub dl, cl
    rdx = t235;

    // 0x1814a9450: sub bl, cl
    rbx = t236;

    // 0x1814a9452: mul dil
    rax = t237;

    // 0x1814a9455: add ecx, eax
    rcx = t238;

    // 0x1814a9457: sub dl, al
    rdx = t235;

    // 0x1814a9459: sub bl, al
    rbx = t236;

    // 0x1814a945b: mov eax, edx
    rax = t239;

    // 0x1814a945d: mul byte ptr [rbp - 0x10]
    rax = t240;

    // 0x1814a9460: add cl, al
    rcx = t241;

    // 0x1814a9462: sub bl, al
    rbx = t236;

    // 0x1814a9464: mov eax, ebx
    rax = t242;

    // 0x1814a9466: mul r15b
    rax = t243;

    // 0x1814a9469: add al, cl
    rax = t244;

    // 0x1814a9478: add rcx, qword ptr [rbp - 0x140]
    rcx = t245;

    // 0x1814a9493: shr r9, 8
    r9 = t246;

    // 0x1814a9497: sub r9, rcx
    r9 = t247;

    // 0x1814a949a: mov r11, qword ptr [rbp - 0x50]
    r11 = v4441;

    // 0x1814a949e: imul r9, r11
    r9 = t248;

    // 0x1814a94a2: add r9, rcx
    r9 = t249;

    // 0x1814a94a5: mov rbx, rdx
    rbx = v7045;

    // 0x1814a94a8: sub rbx, r9
    rbx = t250;

    // 0x1814a94b3: sub r10, r9
    r10 = t251;

    // 0x1814a94b6: sub r10, rbx
    r10 = v7103;

    // 0x1814a94c1: sub rsi, r9
    rsi = t252;

    // 0x1814a94c4: add r9, rbx
    r9 = v7074;

    // 0x1814a94c7: sub rsi, rbx
    rsi = v7130;

    // 0x1814a94ca: add r9, r10
    r9 = v7138;

    // 0x1814a94cd: sub rsi, r10
    rsi = v7146;

    // 0x1814a94d4: add rsi, r9
    rsi = v7154;

    // 0x1814a94de: mov rax, rsi
    rax = v7174;

    // 0x1814a94e1: shr rax, 0x30
    rax = t253;

    // 0x1814a94f3: shr rsi, 0x20
    rsi = t254;

    // 0x1814a94ff: shr rcx, 0x38
    rcx = t255;

    // 0x1814a9507: sub dl, cl
    rdx = t256;

    // 0x1814a950d: add al, cl
    rax = t257;

    // 0x1814a9519: imul rdx, qword ptr [rbp - 0x48]
    rdx = t258;

    // 0x1814a9528: add rcx, rdx
    rcx = t259;

    // 0x1814a952b: imul rcx, qword ptr [rbp - 0x58]
    rcx = v7262;

    // 0x1814a9530: sub rdx, rcx
    rdx = t260;

    // 0x1814a953d: add rsi, rdx
    rsi = t261;

    // 0x1814a9540: imul rsi, r11
    rsi = t262;

    // 0x1814a9544: sub rdx, rsi
    rdx = t263;

    // 0x1814a9551: add r8, rdx
    r8 = t264;

    // 0x1814a9554: imul r8, qword ptr [rbp - 0x80]
    r8 = v7306;

    // 0x1814a9559: sub rdx, r8
    rdx = t265;

    // 0x1814a9566: lea r9, [rdx + rdi]
    r9 = t266;

    // 0x1814a956a: add r9, 0x29f41
    r9 = t267;

    // 0x1814a9575: sub rdx, r9
    rdx = v7318;

    // 0x1814a9582: add r10, rdx
    r10 = t268;

    // 0x1814a958a: add rcx, qword ptr [rbp - 0x158]
    rcx = t269;

    // 0x1814a9591: add rcx, rsi
    rcx = t270;

    // 0x1814a9594: add rcx, r8
    rcx = t271;

    // 0x1814a9597: add rcx, r9
    rcx = v7380;

    // 0x1814a959a: add rcx, r10
    rcx = v7388;

    // 0x1814a95a7: add rdx, rcx
    rdx = t272;

    // 0x1814a95aa: add rdx, qword ptr [rbp - 0x38]
    rdx = t273;

    // 0x1814a95b5: mov r12, r13
    r12 = v6310;

    // 0x1814a95bf: pop rbp
    rbp = v2057;

    // 0x1803b31e0: mov rsp, r12
    rsp = v7426;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5652;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5696;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6001;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6220;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6302;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6346;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6567;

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
    rax = v6616;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18009c515: mov rsi, rcx
    rsi = v7468;

    // 0x18009c52c: mov r8, rdx
    r8 = v7470;

    // 0x18009c52f: imul r8, rax
    r8 = t274;

    // 0x18009c533: mov r15, r8
    r15 = v7632;

    // 0x18009c536: shr r15, 0x20
    r15 = t275;

    // 0x18009c53a: mov rcx, r8
    rcx = v7632;

    // 0x18009c53d: shr rcx, 0x3c
    rcx = t276;

    // 0x18009c541: shr r15, cl
    r15 = t277;

    // 0x18009c544: xor r15, r8
    r15 = t278;

    // 0x18009c547: imul r15, rax
    r15 = t279;

    // 0x18009c54b: xor r15, rdx
    r15 = t280;

    // 0x18009c569: imul rax, r15
    rax = t281;

    // 0x18009c577: xor rdi, rdx
    rdi = t282;

    // 0x18009c57a: xor rdi, rax
    rdi = t283;

    // 0x18009c587: imul rax, r15
    rax = t284;

    // 0x18009c595: xor rbx, rax
    rbx = t285;

    // 0x18009c5d5: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18009c5dc: shr r9, 9
    r9 = 0x0;

    // 0x18009c5e0: imul r15, r14
    r15 = t286;

    // 0x18009c5eb: sub rax, r15
    rax = t287;

    // 0x18009c5ee: mov rcx, rdi
    rcx = v7711;

    // 0x18009c5f1: mov rdx, rbx
    rdx = v7726;

    // 0x18009c5f8: pop rbx
    rbx = v7488;

    // 0x18009c5f9: pop rdi
    rdi = v7454;

    // 0x18009c5fa: pop rsi
    rsi = v7496;

    // 0x18009c5fb: pop r12
    r12 = v7490;

    // 0x18009c5fd: pop r13
    r13 = v7500;

    // 0x18009c5ff: pop r14
    r14 = v7480;

    // 0x18009c601: pop r15
    r15 = v7476;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t288;
    *(uint8_t*)0x7fff001fee4e = t289;
    *(uint8_t*)0x7fff001fee4d = t290;
    *(uint8_t*)0x7fff001fee4c = t291;
    *(uint8_t*)0x7fff001fee4b = t292;
    *(uint8_t*)0x7fff001fee4a = t293;
    *(uint8_t*)0x7fff001fee49 = t294;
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
    *(uint8_t*)0x7fff001fee7f = t295;
    *(uint8_t*)0x7fff001fee7e = t296;
    *(uint8_t*)0x7fff001fee7d = t297;
    *(uint8_t*)0x7fff001fee7c = t298;
    *(uint8_t*)0x7fff001fee7b = t299;
    *(uint8_t*)0x7fff001fee7a = t300;
    *(uint8_t*)0x7fff001fee79 = t301;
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
    *(uint8_t*)0x7fff001fee27 = t302;
    *(uint8_t*)0x7fff001fee26 = t303;
    *(uint8_t*)0x7fff001fee25 = t304;
    *(uint8_t*)0x7fff001fee24 = t305;
    *(uint8_t*)0x7fff001fee23 = t306;
    *(uint8_t*)0x7fff001fee22 = t307;
    *(uint8_t*)0x7fff001fee21 = t308;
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
    *(uint8_t*)0x7fff001feebf = t309;
    *(uint8_t*)0x7fff001feebe = t310;
    *(uint8_t*)0x7fff001feebd = t311;
    *(uint8_t*)0x7fff001feebc = t312;
    *(uint8_t*)0x7fff001feebb = t313;
    *(uint8_t*)0x7fff001feeba = t314;
    *(uint8_t*)0x7fff001feeb9 = t315;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t316;
    *(uint8_t*)0x7fff001feec6 = t317;
    *(uint8_t*)0x7fff001feec5 = t318;
    *(uint8_t*)0x7fff001feec4 = t319;
    *(uint8_t*)0x7fff001feec3 = t320;
    *(uint8_t*)0x7fff001feec2 = t321;
    *(uint8_t*)0x7fff001feec1 = t322;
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
    *(uint8_t*)0x7fff001feee7 = t323;
    *(uint8_t*)0x7fff001feee6 = t324;
    *(uint8_t*)0x7fff001feee5 = t325;
    *(uint8_t*)0x7fff001feee4 = t326;
    *(uint8_t*)0x7fff001feee3 = t327;
    *(uint8_t*)0x7fff001feee2 = t328;
    *(uint8_t*)0x7fff001feee1 = t329;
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
    *(uint8_t*)0x7fff001feeff = t330;
    *(uint8_t*)0x7fff001feefe = t331;
    *(uint8_t*)0x7fff001feefd = t332;
    *(uint8_t*)0x7fff001feefc = t333;
    *(uint8_t*)0x7fff001feefb = t334;
    *(uint8_t*)0x7fff001feefa = t335;
    *(uint8_t*)0x7fff001feef9 = t336;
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
    *(uint8_t*)0x7fff001fef0f = t337;
    *(uint8_t*)0x7fff001fef0e = t338;
    *(uint8_t*)0x7fff001fef0d = t339;
    *(uint8_t*)0x7fff001fef0c = t340;
    *(uint8_t*)0x7fff001fef0b = t341;
    *(uint8_t*)0x7fff001fef0a = t342;
    *(uint8_t*)0x7fff001fef09 = t343;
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
    *(uint8_t*)0x7fff001fef37 = t344;
    *(uint8_t*)0x7fff001fef36 = t345;
    *(uint8_t*)0x7fff001fef35 = t346;
    *(uint8_t*)0x7fff001fef34 = t347;
    *(uint8_t*)0x7fff001fef33 = t348;
    *(uint8_t*)0x7fff001fef32 = t349;
    *(uint8_t*)0x7fff001fef31 = t350;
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
    *(uint8_t*)0x7fff001fef67 = t351;
    *(uint8_t*)0x7fff001fef66 = t352;
    *(uint8_t*)0x7fff001fef65 = t353;
    *(uint8_t*)0x7fff001fef64 = t354;
    *(uint8_t*)0x7fff001fef63 = t355;
    *(uint8_t*)0x7fff001fef62 = t356;
    *(uint8_t*)0x7fff001fef61 = t357;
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
    *(uint8_t*)0x7fff001fef7f = t358;
    *(uint8_t*)0x7fff001fef7e = t359;
    *(uint8_t*)0x7fff001fef7d = t360;
    *(uint8_t*)0x7fff001fef7c = t361;
    *(uint8_t*)0x7fff001fef7b = t362;
    *(uint8_t*)0x7fff001fef7a = t363;
    *(uint8_t*)0x7fff001fef79 = t364;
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
    *(uint8_t*)0x7fff001fefbf = t365;
    *(uint8_t*)0x7fff001fefbe = t366;
    *(uint8_t*)0x7fff001fefbd = t367;
    *(uint8_t*)0x7fff001fefbc = t368;
    *(uint8_t*)0x7fff001fefbb = t369;
    *(uint8_t*)0x7fff001fefba = t370;
    *(uint8_t*)0x7fff001fefb9 = t371;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d8db4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b9b0e8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b9b102: mov qword ptr [r12 + 0x199], rdx
    *(uint64_t*)0x7fff001fefd9 = v2735;

    // 0x1814a86c5: push rbp
    *(uint8_t*)0x7fff001fee37 = t365;
    *(uint8_t*)0x7fff001fee36 = t366;
    *(uint8_t*)0x7fff001fee35 = t367;
    *(uint8_t*)0x7fff001fee34 = t368;
    *(uint8_t*)0x7fff001fee33 = t369;
    *(uint8_t*)0x7fff001fee32 = t370;
    *(uint8_t*)0x7fff001fee31 = t371;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1814a86fa: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xfa5b8a5cb6180772;

    // 0x1814a8710: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x831bbf2703a9a2c4;

    // 0x1814a8717: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2850;

    // 0x1814a8728: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x831bbf2703a9a2c3;

    // 0x1814a872f: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2880;

    // 0x1814a873f: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x1814a8757: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x77;
    *(uint8_t*)0x7fff001fece6 = 0xa8;
    *(uint8_t*)0x7fff001fece5 = 0x66;
    *(uint8_t*)0x7fff001fece4 = 0xca;
    *(uint8_t*)0x7fff001fece3 = 0xc;
    *(uint8_t*)0x7fff001fece2 = 0xc5;
    *(uint8_t*)0x7fff001fece1 = 0x47;
    *(uint64_t*)0x7fff001fece0 = v2921;

    // 0x1814a8770: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2948;

    // 0x1814a877b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2969;

    // 0x1814a8867: cmp r10, rcx
    *(bytes<0>*)<sym> = t372;

    // 0x1814a8872: and ecx, ebx
    *(bytes<0>*)<sym> = t373;

    // 0x1814a8877: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t374;
    *(uint8_t*)0x7fff001fedee = t375;
    *(uint8_t*)0x7fff001feded = t376;
    *(uint8_t*)0x7fff001fedec = t377;
    *(uint8_t*)0x7fff001fedeb = t378;
    *(uint8_t*)0x7fff001fedea = t379;
    *(uint8_t*)0x7fff001fede9 = t380;
    *(uint64_t*)0x7fff001fede8 = v3262;

    // 0x1814a889d: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t381;
    *(uint8_t*)0x7fff001fed9e = t382;
    *(uint8_t*)0x7fff001fed9d = t383;
    *(uint8_t*)0x7fff001fed9c = t384;
    *(uint8_t*)0x7fff001fed9b = t385;
    *(uint8_t*)0x7fff001fed9a = t386;
    *(uint8_t*)0x7fff001fed99 = t387;
    *(uint64_t*)0x7fff001fed98 = v3301;

    // 0x1814a88b7: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t388;
    *(uint8_t*)0x7fff001fecde = t389;
    *(uint8_t*)0x7fff001fecdd = t390;
    *(uint8_t*)0x7fff001fecdc = t391;
    *(uint8_t*)0x7fff001fecdb = t392;
    *(uint8_t*)0x7fff001fecda = t393;
    *(uint8_t*)0x7fff001fecd9 = t394;
    *(uint64_t*)0x7fff001fecd8 = v3325;

    // 0x1814a88cb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xab4ae056b7f84090;

    // 0x1814a88d5: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3361;

    // 0x1814a88f1: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v3385;

    // 0x1814a894d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t395;
    *(uint8_t*)0x7fff001fedfe = t396;
    *(uint8_t*)0x7fff001fedfd = t397;
    *(uint8_t*)0x7fff001fedfc = t398;
    *(uint8_t*)0x7fff001fedfb = t399;
    *(uint8_t*)0x7fff001fedfa = t400;
    *(uint8_t*)0x7fff001fedf9 = t401;
    *(uint64_t*)0x7fff001fedf8 = v3491;

    // 0x1814a8958: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3518;

    // 0x1814a8966: mov ecx, r10d
    *(bytes<0>*)<sym> = t402;

    // 0x1814a8969: and ecx, ebx
    *(bytes<0>*)<sym> = t403;

    // 0x1814a896b: lea eax, [r10 + 0x80]
    *(bytes<0>*)<sym> = t404;

    // 0x1814a8972: and eax, ebx
    *(bytes<0>*)<sym> = t405;

    // 0x1814a897b: mov r14d, r8d
    *(bytes<0>*)<sym> = t406;

    // 0x1814a897e: and r14d, ebx
    *(bytes<0>*)<sym> = t407;

    // 0x1814a8981: cmp eax, ecx
    *(bytes<0>*)<sym> = t408;

    // 0x1814a8983: adc r8d, 0
    *(bytes<0>*)<sym> = t409;

    // 0x1814a8987: and ebx, r8d
    *(bytes<0>*)<sym> = t410;

    // 0x1814a8998: cmp ebx, r14d
    *(bytes<0>*)<sym> = t411;

    // 0x1814a89b0: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x1814a89b8: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0xf2;
    *(uint8_t*)0x7fff001fed96 = 0x15;
    *(uint8_t*)0x7fff001fed95 = 0x85;
    *(uint8_t*)0x7fff001fed94 = 0xb5;
    *(uint8_t*)0x7fff001fed93 = 0x34;
    *(uint8_t*)0x7fff001fed92 = 0xe5;
    *(uint8_t*)0x7fff001fed91 = 0x44;
    *(uint64_t*)0x7fff001fed90 = v3660;

    // 0x1814a89c4: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t412;
    *(uint8_t*)0x7fff001fed66 = t413;
    *(uint8_t*)0x7fff001fed65 = t414;
    *(uint8_t*)0x7fff001fed64 = t415;
    *(uint8_t*)0x7fff001fed63 = t416;
    *(uint8_t*)0x7fff001fed62 = t417;
    *(uint8_t*)0x7fff001fed61 = t418;
    *(uint64_t*)0x7fff001fed60 = v3673;

    // 0x1814a89d0: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t419;
    *(uint8_t*)0x7fff001fed4e = t420;
    *(uint8_t*)0x7fff001fed4d = t421;
    *(uint8_t*)0x7fff001fed4c = t422;
    *(uint8_t*)0x7fff001fed4b = t423;
    *(uint8_t*)0x7fff001fed4a = t424;
    *(uint8_t*)0x7fff001fed49 = t425;
    *(uint64_t*)0x7fff001fed48 = v3686;

    // 0x1814a89df: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t426;
    *(uint8_t*)0x7fff001fed36 = t427;
    *(uint8_t*)0x7fff001fed35 = t428;
    *(uint8_t*)0x7fff001fed34 = t429;
    *(uint8_t*)0x7fff001fed33 = t430;
    *(uint8_t*)0x7fff001fed32 = t431;
    *(uint8_t*)0x7fff001fed31 = t432;
    *(uint64_t*)0x7fff001fed30 = v3699;

    // 0x1814a89ee: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t433;
    *(uint8_t*)0x7fff001fed26 = t434;
    *(uint8_t*)0x7fff001fed25 = t435;
    *(uint8_t*)0x7fff001fed24 = t436;
    *(uint8_t*)0x7fff001fed23 = t437;
    *(uint8_t*)0x7fff001fed22 = t438;
    *(uint8_t*)0x7fff001fed21 = t439;
    *(uint64_t*)0x7fff001fed20 = v3712;

    // 0x1814a89fd: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t440;
    *(uint8_t*)0x7fff001fed1e = t441;
    *(uint8_t*)0x7fff001fed1d = t442;
    *(uint8_t*)0x7fff001fed1c = t443;
    *(uint8_t*)0x7fff001fed1b = t444;
    *(uint8_t*)0x7fff001fed1a = t445;
    *(uint8_t*)0x7fff001fed19 = t446;
    *(uint64_t*)0x7fff001fed18 = v3725;

    // 0x1814a8a0c: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t447;
    *(uint8_t*)0x7fff001fed16 = t448;
    *(uint8_t*)0x7fff001fed15 = t449;
    *(uint8_t*)0x7fff001fed14 = t450;
    *(uint8_t*)0x7fff001fed13 = t451;
    *(uint8_t*)0x7fff001fed12 = t452;
    *(uint8_t*)0x7fff001fed11 = t453;
    *(uint64_t*)0x7fff001fed10 = v3738;

    // 0x1814a8a1b: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t454;
    *(uint8_t*)0x7fff001fed46 = t455;
    *(uint8_t*)0x7fff001fed45 = t456;
    *(uint8_t*)0x7fff001fed44 = t457;
    *(uint8_t*)0x7fff001fed43 = t458;
    *(uint8_t*)0x7fff001fed42 = t459;
    *(uint8_t*)0x7fff001fed41 = t460;
    *(uint64_t*)0x7fff001fed40 = v3751;

    // 0x1814a8a31: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3766;

    // 0x1814a8a3f: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3779;

    // 0x1814a8a4e: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3792;

    // 0x1814a8a55: movdqu xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x1814a8a67: movzx eax, cx
    *(bytes<0>*)<sym> = t461;
    *(bytes<0>*)<sym> = t462;

    // 0x1814a8a84: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t463;
    *(uint8_t*)0x7fff001fed56 = t464;
    *(uint8_t*)0x7fff001fed55 = t465;
    *(uint8_t*)0x7fff001fed54 = t466;
    *(uint8_t*)0x7fff001fed53 = t467;
    *(uint8_t*)0x7fff001fed52 = t468;
    *(uint8_t*)0x7fff001fed51 = t469;
    *(uint64_t*)0x7fff001fed50 = v3844;

    // 0x1814a8aef: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t470;
    *(uint8_t*)0x7fff001fecf6 = t471;
    *(uint8_t*)0x7fff001fecf5 = t472;
    *(uint8_t*)0x7fff001fecf4 = t473;
    *(uint8_t*)0x7fff001fecf3 = t474;
    *(uint8_t*)0x7fff001fecf2 = t475;
    *(uint8_t*)0x7fff001fecf1 = t476;
    *(uint64_t*)0x7fff001fecf0 = v3982;

    // 0x1814a8b33: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t477;
    *(uint8_t*)0x7fff001fee0e = t478;
    *(uint8_t*)0x7fff001fee0d = t479;
    *(uint8_t*)0x7fff001fee0c = t480;
    *(uint8_t*)0x7fff001fee0b = t481;
    *(uint8_t*)0x7fff001fee0a = t482;
    *(uint8_t*)0x7fff001fee09 = t483;
    *(uint64_t*)0x7fff001fee08 = v4070;

    // 0x1814a8b66: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4124;

    // 0x1814a8b7b: cmp r8, rcx
    *(bytes<0>*)<sym> = t484;

    // 0x1814a8b82: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = t485;
    *(uint8_t*)0x7fff001fee2d = t485;

    // 0x1814a8bc2: cmp rbx, rcx
    *(bytes<0>*)<sym> = t486;

    // 0x1814a8bc9: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = t487;
    *(uint8_t*)0x7fff001fee2e = t487;

    // 0x1814a8bda: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t488;
    *(uint8_t*)0x7fff001fee16 = t489;
    *(uint8_t*)0x7fff001fee15 = t490;
    *(uint8_t*)0x7fff001fee14 = t491;
    *(uint8_t*)0x7fff001fee13 = t492;
    *(uint8_t*)0x7fff001fee12 = t493;
    *(uint8_t*)0x7fff001fee11 = t494;
    *(uint64_t*)0x7fff001fee10 = v4168;

    // 0x1814a8c0a: cmp rbx, rcx
    *(bytes<0>*)<sym> = t495;

    // 0x1814a8c10: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t496;
    *(uint8_t*)0x7fff001fee2f = t496;

    // 0x1814a8c42: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t497;
    *(uint8_t*)0x7fff001fed2e = t498;
    *(uint8_t*)0x7fff001fed2d = t499;
    *(uint8_t*)0x7fff001fed2c = t500;
    *(uint8_t*)0x7fff001fed2b = t501;
    *(uint8_t*)0x7fff001fed2a = t502;
    *(uint8_t*)0x7fff001fed29 = t503;
    *(uint64_t*)0x7fff001fed28 = v4376;

    // 0x1814a8c65: movzx ecx, sil
    *(bytes<0>*)<sym> = t504;
    *(bytes<0>*)<sym> = t505;

    // 0x1814a8c69: and ecx, r10d
    *(bytes<0>*)<sym> = t506;

    // 0x1814a8c6c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t507;
    *(uint8_t*)0x7fff001fede6 = t508;
    *(uint8_t*)0x7fff001fede5 = t509;
    *(uint8_t*)0x7fff001fede4 = t510;
    *(uint8_t*)0x7fff001fede3 = t511;
    *(uint8_t*)0x7fff001fede2 = t512;
    *(uint8_t*)0x7fff001fede1 = t513;
    *(uint64_t*)0x7fff001fede0 = v4441;

    // 0x1814a8d33: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0xdd;
    *(uint8_t*)0x7fff001fedc6 = 0xe4;
    *(uint8_t*)0x7fff001fedc5 = 0xb8;
    *(uint8_t*)0x7fff001fedc4 = 0x9f;
    *(uint8_t*)0x7fff001fedc3 = 0xf4;
    *(uint8_t*)0x7fff001fedc2 = 0x19;
    *(uint8_t*)0x7fff001fedc1 = 0x27;
    *(uint64_t*)0x7fff001fedc0 = v2810;

    // 0x1814a8d4d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4709;

    // 0x1814a8d9d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe8898e40ab89245b;

    // 0x1814a8da6: mov dword ptr [rbp - 0x64], ecx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x1814a8dd8: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xa1;
    *(uint8_t*)0x7fff001fed3e = 0x61;
    *(uint8_t*)0x7fff001fed3d = 0xf6;
    *(uint8_t*)0x7fff001fed3c = 0x5c;
    *(uint8_t*)0x7fff001fed3b = 0xb;
    *(uint8_t*)0x7fff001fed3a = 0xd5;
    *(uint8_t*)0x7fff001fed39 = 0xe;
    *(uint64_t*)0x7fff001fed38 = v4881;

    // 0x1814a8de8: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t514;
    *(uint8_t*)0x7fff001fed7e = t515;
    *(uint8_t*)0x7fff001fed7d = t516;
    *(uint8_t*)0x7fff001fed7c = t517;
    *(uint8_t*)0x7fff001fed7b = t518;
    *(uint8_t*)0x7fff001fed7a = t519;
    *(uint8_t*)0x7fff001fed79 = t520;
    *(uint64_t*)0x7fff001fed78 = v4515;

    // 0x1814a8df2: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t521;
    *(uint8_t*)0x7fff001fed76 = t522;
    *(uint8_t*)0x7fff001fed75 = t523;
    *(uint8_t*)0x7fff001fed74 = t524;
    *(uint8_t*)0x7fff001fed73 = t525;
    *(uint8_t*)0x7fff001fed72 = t526;
    *(uint8_t*)0x7fff001fed71 = t527;
    *(uint64_t*)0x7fff001fed70 = v4726;

    // 0x1814a8e68: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1814a8e6e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5066;

    // 0x1814a8e9a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5119;

    // 0x1814a8eb1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7f3323b0d790c2d2;

    // 0x1814a8ebb: mov dword ptr [rbp - 0x60], edi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1814a8efa: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcb3f2686b46d567f;

    // 0x1814a8f0e: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4955;

    // 0x1814a8f39: mov qword ptr [r13 + rcx], r12
    *(uint8_t*)0x17 = t528;
    *(uint8_t*)0x16 = t529;
    *(uint8_t*)0x15 = t530;
    *(uint8_t*)0x14 = t531;
    *(uint8_t*)0x13 = t532;
    *(uint8_t*)0x12 = t533;
    *(uint8_t*)0x11 = t534;
    *(uint64_t*)0x10 = v5298;

    // 0x1814a8f4c: mov edi, r9d
    *(bytes<0>*)<sym> = t535;

    // 0x1814a8f61: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x470915844cadbc15;

    // 0x1814a8f6b: mov dword ptr [rbp - 0x5c], esi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x1814a8f9a: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x13;
    *(uint8_t*)0x7fff001fee06 = 0x6;
    *(uint8_t*)0x7fff001fee05 = 0x58;
    *(uint8_t*)0x7fff001fee04 = 0x9d;
    *(uint8_t*)0x7fff001fee03 = 0xb7;
    *(uint8_t*)0x7fff001fee02 = 0xc5;
    *(uint8_t*)0x7fff001fee01 = 0x95;
    *(uint64_t*)0x7fff001fee00 = v5427;

    // 0x1814a8fe7: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t536;
    *(uint8_t*)0x7fff001fedfe = t537;
    *(uint8_t*)0x7fff001fedfd = t538;
    *(uint8_t*)0x7fff001fedfc = t539;
    *(uint8_t*)0x7fff001fedfb = t540;
    *(uint8_t*)0x7fff001fedfa = t541;
    *(uint8_t*)0x7fff001fedf9 = t542;
    *(uint64_t*)0x7fff001fedf8 = v5528;

    // 0x1814a901e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5588;

    // 0x1814a9052: mov qword ptr [r13], r11
    *(uint8_t*)0x7fff001fee47 = t536;
    *(uint8_t*)0x7fff001fee46 = t537;
    *(uint8_t*)0x7fff001fee45 = t538;
    *(uint8_t*)0x7fff001fee44 = t539;
    *(uint8_t*)0x7fff001fee43 = t540;
    *(uint8_t*)0x7fff001fee42 = t541;
    *(uint8_t*)0x7fff001fee41 = t542;
    *(uint64_t*)0x7fff001fee40 = v5528;

    // 0x1814a9056: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v5652;

    // 0x1814a9076: mov qword ptr [r13 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t543;
    *(uint8_t*)0x7fff001fee7e = t544;
    *(uint8_t*)0x7fff001fee7d = t545;
    *(uint8_t*)0x7fff001fee7c = t546;
    *(uint8_t*)0x7fff001fee7b = t547;
    *(uint8_t*)0x7fff001fee7a = t548;
    *(uint8_t*)0x7fff001fee79 = t549;
    *(uint64_t*)0x7fff001fee78 = v5696;

    // 0x1814a9165: mov qword ptr [rcx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t550;
    *(uint8_t*)0x7fff001feebe = t551;
    *(uint8_t*)0x7fff001feebd = t552;
    *(uint8_t*)0x7fff001feebc = t553;
    *(uint8_t*)0x7fff001feebb = t554;
    *(uint8_t*)0x7fff001feeba = t555;
    *(uint8_t*)0x7fff001feeb9 = t556;
    *(uint64_t*)0x7fff001feeb8 = v6001;

    // 0x1814a9213: mov qword ptr [r9 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t557;
    *(uint8_t*)0x7fff001feec6 = t558;
    *(uint8_t*)0x7fff001feec5 = t559;
    *(uint8_t*)0x7fff001feec4 = t560;
    *(uint8_t*)0x7fff001feec3 = t561;
    *(uint8_t*)0x7fff001feec2 = t562;
    *(uint8_t*)0x7fff001feec1 = t563;
    *(uint64_t*)0x7fff001feec0 = v6220;

    // 0x1814a924f: mov qword ptr [r9 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t564;
    *(uint8_t*)0x7fff001feefe = t565;
    *(uint8_t*)0x7fff001feefd = t566;
    *(uint8_t*)0x7fff001feefc = t567;
    *(uint8_t*)0x7fff001feefb = t568;
    *(uint8_t*)0x7fff001feefa = t569;
    *(uint8_t*)0x7fff001feef9 = t570;
    *(uint64_t*)0x7fff001feef8 = v6302;

    // 0x1814a926f: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5608;

    // 0x1814a9276: mov qword ptr [r9 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t571;
    *(uint8_t*)0x7fff001fef0e = t572;
    *(uint8_t*)0x7fff001fef0d = t573;
    *(uint8_t*)0x7fff001fef0c = t574;
    *(uint8_t*)0x7fff001fef0b = t575;
    *(uint8_t*)0x7fff001fef0a = t576;
    *(uint8_t*)0x7fff001fef09 = t577;
    *(uint64_t*)0x7fff001fef08 = v6346;

    // 0x1814a9327: mov qword ptr [r13 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t578;
    *(uint8_t*)0x7fff001fef36 = t579;
    *(uint8_t*)0x7fff001fef35 = t580;
    *(uint8_t*)0x7fff001fef34 = t581;
    *(uint8_t*)0x7fff001fef33 = t582;
    *(uint8_t*)0x7fff001fef32 = t583;
    *(uint8_t*)0x7fff001fef31 = t584;
    *(uint64_t*)0x7fff001fef30 = v6567;

    // 0x1814a93cc: mov qword ptr [r13 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t585;
    *(uint8_t*)0x7fff001fefb6 = t586;
    *(uint8_t*)0x7fff001fefb5 = t587;
    *(uint8_t*)0x7fff001fefb4 = t588;
    *(uint8_t*)0x7fff001fefb3 = t589;
    *(uint8_t*)0x7fff001fefb2 = t590;
    *(uint8_t*)0x7fff001fefb1 = t591;
    *(uint64_t*)0x7fff001fefb0 = v6616;

    // 0x1814a93d3: mov qword ptr [r13 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v6751;

    // 0x1814a93da: mov qword ptr [r13 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v6759;

    // 0x1814a940d: mov eax, ecx
    *(bytes<0>*)<sym> = t592;

    // 0x1814a940f: mov ecx, r9d
    *(bytes<0>*)<sym> = t593;

    // 0x1814a9419: mov ecx, eax
    *(bytes<0>*)<sym> = t594;

    // 0x1814a9455: add ecx, eax
    *(bytes<0>*)<sym> = t595;

    // 0x1814a945b: mov eax, edx
    *(bytes<0>*)<sym> = t596;

    // 0x1814a9464: mov eax, ebx
    *(bytes<0>*)<sym> = t597;

    // 0x1814a94e5: mov byte ptr [r13 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t598;
    *(uint8_t*)0x7fff001fefdf = t598;

    // 0x1814a94ec: mov dword ptr [r13 + 0x199], esi
    *(uint8_t*)0x7fff001fefdc = t599;
    *(uint8_t*)0x7fff001fefdb = t600;
    *(uint8_t*)0x7fff001fefda = t601;
    *(uint32_t*)0x7fff001fefd9 = t602;

    // 0x1814a94f7: mov word ptr [r13 + 0x19d], si
    *(uint8_t*)0x7fff001fefde = t603;
    *(uint8_t*)0x7fff001fefdd = t604;
    *(uint16_t*)0x7fff001fefdd = t605;

    // 0x1803b31e3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x31;
    *(uint64_t*)0x7fff001fee38 = 0x1803b31e8;

    // 0x1803b31f0: call 0x18009c506
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x31;
    *(uint64_t*)0x7fff001feff8 = 0x1803b31f5;

    // 0x18009c506: push r15
    *(uint8_t*)0x7fff001feff7 = t606;
    *(uint8_t*)0x7fff001feff6 = t607;
    *(uint8_t*)0x7fff001feff5 = t608;
    *(uint8_t*)0x7fff001feff4 = t609;
    *(uint8_t*)0x7fff001feff3 = t610;
    *(uint8_t*)0x7fff001feff2 = t611;
    *(uint8_t*)0x7fff001feff1 = t612;
    *(uint64_t*)0x7fff001feff0 = v7476;

    // 0x18009c508: push r14
    *(uint8_t*)0x7fff001fefef = t613;
    *(uint8_t*)0x7fff001fefee = t614;
    *(uint8_t*)0x7fff001fefed = t615;
    *(uint8_t*)0x7fff001fefec = t616;
    *(uint8_t*)0x7fff001fefeb = t617;
    *(uint8_t*)0x7fff001fefea = t618;
    *(uint8_t*)0x7fff001fefe9 = t619;
    *(uint64_t*)0x7fff001fefe8 = v7480;

    // 0x18009c50a: push r13
    *(uint8_t*)0x7fff001fefe7 = t620;
    *(uint8_t*)0x7fff001fefe6 = t621;
    *(uint8_t*)0x7fff001fefe5 = t622;
    *(uint8_t*)0x7fff001fefe4 = t623;
    *(uint8_t*)0x7fff001fefe3 = t624;
    *(uint8_t*)0x7fff001fefe2 = t625;
    *(uint8_t*)0x7fff001fefe1 = t626;
    *(uint64_t*)0x7fff001fefe0 = v7500;

    // 0x18009c50c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v7490;

    // 0x18009c50e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t627;
    *(uint8_t*)0x7fff001fefd6 = t628;
    *(uint8_t*)0x7fff001fefd5 = t629;
    *(uint8_t*)0x7fff001fefd4 = t630;
    *(uint8_t*)0x7fff001fefd3 = t631;
    *(uint8_t*)0x7fff001fefd2 = t632;
    *(uint8_t*)0x7fff001fefd1 = t633;
    *(uint64_t*)0x7fff001fefd0 = v7496;

    // 0x18009c50f: push rdi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x7f;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x1f;
    *(uint8_t*)0x7fff001fefc9 = 0xf0;
    *(uint64_t*)0x7fff001fefc8 = v7454;

    // 0x18009c510: push rbx
    *(uint8_t*)0x7fff001fefc7 = t634;
    *(uint8_t*)0x7fff001fefc6 = t635;
    *(uint8_t*)0x7fff001fefc5 = t636;
    *(uint8_t*)0x7fff001fefc4 = t637;
    *(uint8_t*)0x7fff001fefc3 = t638;
    *(uint8_t*)0x7fff001fefc2 = t639;
    *(uint8_t*)0x7fff001fefc1 = t640;
    *(uint64_t*)0x7fff001fefc0 = v7488;

    // 0x18009c555: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18009c598: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x76b639e7981424a9: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t641;
    *(uint8_t*)0x76b639e7981424a9 = t641;

    // 0x76b639e7981424ab: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t642;
    *(uint8_t*)0x76b639e7981424a9 = t642;

    // 0x76b639e7981424ad: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t643;
    *(uint8_t*)0x76b639e7981424a9 = t643;

    // 0x76b639e7981424af: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t644;
    *(uint8_t*)0x76b639e7981424a9 = t644;

    // 0x76b639e7981424b1: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t645;
    *(uint8_t*)0x76b639e7981424a9 = t645;

    // 0x76b639e7981424b3: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t646;
    *(uint8_t*)0x76b639e7981424a9 = t646;

    // 0x76b639e7981424b5: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t647;
    *(uint8_t*)0x76b639e7981424a9 = t647;

    // 0x76b639e7981424b7: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t648;
    *(uint8_t*)0x76b639e7981424a9 = t648;

    // 0x76b639e7981424b9: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t649;
    *(uint8_t*)0x76b639e7981424a9 = t649;

    // 0x76b639e7981424bb: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t650;
    *(uint8_t*)0x76b639e7981424a9 = t650;

    // 0x76b639e7981424bd: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t651;
    *(uint8_t*)0x76b639e7981424a9 = t651;

    // 0x76b639e7981424bf: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t652;
    *(uint8_t*)0x76b639e7981424a9 = t652;

    // 0x76b639e7981424c1: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t653;
    *(uint8_t*)0x76b639e7981424a9 = t653;

    // 0x76b639e7981424c3: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t654;
    *(uint8_t*)0x76b639e7981424a9 = t654;

    // 0x76b639e7981424c5: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t655;
    *(uint8_t*)0x76b639e7981424a9 = t655;

    // 0x76b639e7981424c7: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t656;
    *(uint8_t*)0x76b639e7981424a9 = t656;

    // 0x76b639e7981424c9: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t657;
    *(uint8_t*)0x76b639e7981424a9 = t657;

    // 0x76b639e7981424cb: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t658;
    *(uint8_t*)0x76b639e7981424a9 = t658;

    // 0x76b639e7981424cd: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t659;
    *(uint8_t*)0x76b639e7981424a9 = t659;

    // 0x76b639e7981424cf: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t660;
    *(uint8_t*)0x76b639e7981424a9 = t660;

    // 0x76b639e7981424d1: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t661;
    *(uint8_t*)0x76b639e7981424a9 = t661;

    // 0x76b639e7981424d3: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t662;
    *(uint8_t*)0x76b639e7981424a9 = t662;

    // 0x76b639e7981424d5: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t663;
    *(uint8_t*)0x76b639e7981424a9 = t663;

    // 0x76b639e7981424d7: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t664;
    *(uint8_t*)0x76b639e7981424a9 = t664;

    // 0x76b639e7981424d9: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t665;
    *(uint8_t*)0x76b639e7981424a9 = t665;

    // 0x76b639e7981424db: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t666;
    *(uint8_t*)0x76b639e7981424a9 = t666;

    // 0x76b639e7981424dd: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t667;
    *(uint8_t*)0x76b639e7981424a9 = t667;

    // 0x76b639e7981424df: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t668;
    *(uint8_t*)0x76b639e7981424a9 = t668;

    // 0x76b639e7981424e1: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t669;
    *(uint8_t*)0x76b639e7981424a9 = t669;

    // 0x76b639e7981424e3: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t670;
    *(uint8_t*)0x76b639e7981424a9 = t670;

    // 0x76b639e7981424e5: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t671;
    *(uint8_t*)0x76b639e7981424a9 = t671;

    // 0x76b639e7981424e7: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t672;
    *(uint8_t*)0x76b639e7981424a9 = t672;

    // 0x76b639e7981424e9: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t673;
    *(uint8_t*)0x76b639e7981424a9 = t673;

    // 0x76b639e7981424eb: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t674;
    *(uint8_t*)0x76b639e7981424a9 = t674;

    // 0x76b639e7981424ed: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t675;
    *(uint8_t*)0x76b639e7981424a9 = t675;

    // 0x76b639e7981424ef: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t676;
    *(uint8_t*)0x76b639e7981424a9 = t676;

    // 0x76b639e7981424f1: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t677;
    *(uint8_t*)0x76b639e7981424a9 = t677;

    // 0x76b639e7981424f3: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t678;
    *(uint8_t*)0x76b639e7981424a9 = t678;

    // 0x76b639e7981424f5: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t679;
    *(uint8_t*)0x76b639e7981424a9 = t679;

    // 0x76b639e7981424f7: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t680;
    *(uint8_t*)0x76b639e7981424a9 = t680;

    // 0x76b639e7981424f9: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t681;
    *(uint8_t*)0x76b639e7981424a9 = t681;

    // 0x76b639e7981424fb: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t682;
    *(uint8_t*)0x76b639e7981424a9 = t682;

    // 0x76b639e7981424fd: add byte ptr [rax], al
    *(uint8_t*)0x76b639e7981424a9 = t683;
    *(uint8_t*)0x76b639e7981424a9 = t683;
```
