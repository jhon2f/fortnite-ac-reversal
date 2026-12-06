# Devirtualized pseudocode — chain driver_140487c7b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140487c7b` |
| seed | `0x9baa2d31080e7054` |
| insns_emulated | `3603` |
| expected_insns | `901` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x65fceb6475a7760c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 895 |
| raw mem_writes | 6361 |
| stmts after lifting | 2134 |
| constant-only writes before fold | 1108 |
| constant-only writes after fold  | 1108 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 571 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0x65fceb6475a761b6
   rcx = 0x8899b9e9b139e0ec
   rdx = 0xe49bdc3cf9a7134c
   r12 = 0x1e83eceab1467706
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x65fceb6475a7760e
```

## CSE common sub-expressions

```
    t1 = (v3064 ^ v3062)
    t2 = (v3066 * v3062)
    t3 = (v3077 >> 0x3c)
    t4 = (v3086 >> 0x20)
    t5 = (v3088 >> (zext<64>(extract<7:0>(v3079)) & 0x3f))
    t6 = (v3095 ^ v3073)
    t7 = (v3110 * v3062)
    t8 = (v3123 ^ v3121)
    t9 = (v3125 * v3121)
   t10 = (v3136 >> 0x3c)
   t11 = (v3145 >> 0x20)
   t12 = (v3147 >> (zext<64>(extract<7:0>(v3138)) & 0x3f))
   t13 = (v3154 ^ v3132)
   t14 = (v3161 * v3121)
   t15 = (v3117 ^ v3168)
   t16 = (v3179 + v3172)
   t17 = (v3191 ^ v3189)
   t18 = (v3193 * v3189)
   t19 = (v3204 >> 0x3c)
   t20 = (v3213 >> 0x20)
   t21 = (v3215 >> (zext<64>(extract<7:0>(v3206)) & 0x3f))
   t22 = (v3222 ^ v3200)
   t23 = (v3229 * v3189)
   t24 = (v3236 ^ v3168)
   t25 = (v3249 ^ v3247)
   t26 = (v3251 * v3247)
   t27 = (v3262 >> 0x3c)
   t28 = (v3271 >> 0x20)
   t29 = (v3273 >> (zext<64>(extract<7:0>(v3264)) & 0x3f))
   t30 = (v3287 ^ v3240)
   t31 = (v3280 ^ v3258)
   t32 = (v3296 * v3247)
   t33 = (v3303 ^ v3168)
   t34 = (v3314 ^ v3307)
   t35 = (v3316 | v3289)
   t36 = concat(0x0, ((v3355 == 1) ? 0x1 : 0x0))
   t37 = (v3361 ^ v3359)
   t38 = (v3363 * v3359)
   t39 = (v3374 >> 0x3c)
   t40 = (v3383 >> 0x20)
   t41 = (v3385 >> (zext<64>(extract<7:0>(v3376)) & 0x3f))
   t42 = (v3392 ^ v3370)
   t43 = (v3399 * v3359)
   t44 = (v3406 ^ v3168)
   t45 = concat(0x0, ((v3425 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3431)
   t47 = (v3181 * v3439)
   t48 = (v3665 - v3639)
   t49 = (v3675 + v3639)
   t50 = (v3851 - v3858)
   t51 = (v3874 + v3866)
   t52 = (v3890 ^ v3888)
   t53 = (v3892 * v3888)
   t54 = (v3903 >> 0x3c)
   t55 = (v3912 >> 0x20)
   t56 = (v3914 >> (zext<64>(extract<7:0>(v3905)) & 0x3f))
   t57 = (v3921 ^ v3899)
   t58 = (v3949 * v3888)
   t59 = (v3962 ^ v3960)
   t60 = (v3964 * v3960)
   t61 = (v3975 >> 0x3c)
   t62 = (v3984 >> 0x20)
   t63 = (v3986 >> (zext<64>(extract<7:0>(v3977)) & 0x3f))
   t64 = (v3993 ^ v3971)
   t65 = (v4000 * v3960)
   t66 = (v4007 ^ v3956)
   t67 = (v4018 ^ v4011)
   t68 = (v4053 ^ v4040)
   t69 = (v4055 * v4040)
   t70 = (v4066 >> 0x3c)
   t71 = (v4075 >> 0x20)
   t72 = (v4077 >> (zext<64>(extract<7:0>(v4068)) & 0x3f))
   t73 = (v4084 ^ v4062)
   t74 = (v4091 * v4040)
   t75 = (v4098 ^ v3956)
   t76 = (v3043 ^ v4109)
   t77 = (v4111 * v4109)
   t78 = (v4122 >> 0x3c)
   t79 = (v4131 >> 0x20)
   t80 = (v4133 >> (zext<64>(extract<7:0>(v4124)) & 0x3f))
   t81 = (v4147 ^ v4102)
   t82 = (v4140 ^ v4118)
   t83 = (v4169 * v4109)
   t84 = (v4176 ^ v3956)
   t85 = (v4187 ^ v4180)
   t86 = (v4218 - v3936)
   t87 = (v4256 | v4027)
   t88 = (v4258 | v4196)
   t89 = concat(0x0, ((v4277 == 1) ? 0x1 : 0x0))
   t90 = (v4415 - v4324)
   t91 = (v5078 ^ v5074)
   t92 = (v5080 * v5074)
   t93 = (v5091 >> 0x3c)
   t94 = (v5100 >> 0x20)
   t95 = (v5102 >> (zext<64>(extract<7:0>(v5093)) & 0x3f))
   t96 = (v5109 ^ v5087)
   t97 = (v5116 * v5074)
   t98 = (v5123 ^ v3956)
   t99 = (v5127 - v5134)
  t100 = (v5136 - v5144)
  t101 = (v5154 + v5146)
  t102 = zext<?>(v5400)
  t103 = (v5156 * v5401)
  t104 = (v5144 + v5496)
  t105 = (v5511 + v5134)
  t106 = (v5542 ^ v5538)
  t107 = (v5544 * v5538)
  t108 = (v5555 >> 0x3c)
  t109 = (v5564 >> 0x20)
  t110 = (v5566 >> (zext<64>(extract<7:0>(v5557)) & 0x3f))
  t111 = (v5580 - v5513)
  t112 = (v5573 ^ v5551)
  t113 = (v5590 * v5538)
  t114 = (v5603 ^ v5601)
  t115 = (v5605 * v5601)
  t116 = (v5616 >> 0x3c)
  t117 = (v5625 >> 0x20)
  t118 = (v5627 >> (zext<64>(extract<7:0>(v5618)) & 0x3f))
  t119 = (v5634 ^ v5612)
  t120 = (v5641 * v5601)
  t121 = (v5648 ^ v5597)
  t122 = (v5661 ^ v5659)
  t123 = (v5663 * v5659)
  t124 = (v5674 >> 0x3c)
  t125 = (v5683 >> 0x20)
  t126 = (v5685 >> (zext<64>(extract<7:0>(v5676)) & 0x3f))
  t127 = (v5699 ^ v5652)
  t128 = (v5692 ^ v5670)
  t129 = (v5708 * v5659)
  t130 = (v5715 ^ v5597)
  t131 = (v5726 ^ v5719)
  t132 = (v5728 | v5701)
  t133 = (v5744 ^ v5742)
  t134 = (v5746 * v5742)
  t135 = (v5757 >> 0x3c)
  t136 = (v5766 >> 0x20)
  t137 = (v5768 >> (zext<64>(extract<7:0>(v5759)) & 0x3f))
  t138 = (v5775 ^ v5753)
  t139 = (v5782 * v5742)
  t140 = (v5789 ^ v5597)
  t141 = (v5800 ^ v5793)
  t142 = (v5802 | v5735)
  t143 = concat(0x0, ((v5889 == 1) ? 0x1 : 0x0))
  t144 = (v5076 ^ v5893)
  t145 = (v5895 * v5893)
  t146 = (v5906 >> 0x3c)
  t147 = (v5915 >> 0x20)
  t148 = (v5917 >> (zext<64>(extract<7:0>(v5908)) & 0x3f))
  t149 = (v5924 ^ v5902)
  t150 = (v5944 * v5893)
  t151 = (v5951 ^ v5597)
  t152 = (v5955 - v3928)
  t153 = (v5962 - v4241)
  t154 = (v5970 - v5496)
  t155 = (v5994 + v5986)
  t156 = (v4352 + v5513)
  t157 = (v6030 + v6022)
  t158 = (v6063 & v5540)
  t159 = (v6067 + v6067)
  t160 = (v6082 + v5540)
  t161 = (v6084 - v6074)
  t162 = (v6104 & v6102)
  t163 = (v6092 & v6102)
  t164 = (v6120 >> 0x27)
  t165 = (v5540 >> 0x26)
  t166 = zext<?>(v6136)
  t167 = zext<?>(v6152)
  t168 = (v6094 & v6102)
  t169 = zext<?>(v6176)
  t170 = zext<?>(v6185)
  t171 = (v6186 << 0x27)
  t172 = (v6194 | v6161)
  t173 = (v6208 - v6201)
  t174 = (v6218 * v3432)
  t175 = (v6201 + v6222)
  t176 = -(v6226)
  t177 = (v6222 + v6255)
  t178 = (v6220 - v6259)
  t179 = (v6275 & v6065)
  t180 = (v6277 + v6277)
  t181 = (v6065 + v6292)
  t182 = (v6294 - v6284)
  t183 = (v6312 | v6314)
  t184 = (v6296 & v6323)
  t185 = (v6332 >> 0x24)
  t186 = (v6065 >> 0x23)
  t187 = zext<?>(v6348)
  t188 = zext<?>(v6364)
  t189 = (v6298 & v6323)
  t190 = zext<?>(v6388)
  t191 = zext<?>(v6397)
  t192 = (v6398 << 0x24)
  t193 = (v6373 - v6226)
  t194 = (v6413 + v6406)
  t195 = (v6421 - v6255)
  t196 = (v6437 + v6226)
  t197 = (v6455 - v6437)
  t198 = (v6445 * v6316)
  t199 = (v6453 + v6465)
  t200 = (v6457 - v6465)
  t201 = (v6532 + v6540)
  t202 = (v6540 & 0xffffffffffffff00)
  t203 = (v6544 + v6532)
  t204 = (v6551 - v6561)
  t205 = (v6585 + v6593)
  t206 = (v6542 - v6561)
  t207 = concat(extract<63:8>(v6509), 0x80)
  t208 = (v6644 * v6316)
  t209 = (v6684 - v6660)
  t210 = (v6702 + v6692)
  t211 = (v6712 + v6700)
  t212 = (v6728 + v6720)
  t213 = (v6759 - v6752)
  t214 = (v6769 + v6761)
  t215 = (v6779 | v5401)
  t216 = (v6771 * v6793)
  t217 = (v6813 - v6800)
  t218 = (v6829 + v6821)
  t219 = (v6800 + v6752)
  t220 = (v6847 + v6839)
  t221 = (v6869 * v6793)
  t222 = (v6883 - v6877)
  t223 = (v6877 + v4671)
  t224 = (v6939 | v4149)
  t225 = concat(extract<63:8>(v6839), 0x0)
  t226 = (v6941 | v4020)
  t227 = concat(extract<63:8>(v6742), ((v6962 == 0) ? 0x1 : 0x0))
  t228 = concat(extract<63:8>(v6742), (((v6962 == 0) ? 0x1 : 0x0) & 0x80))
  t229 = zext<?>(v7031)
  t230 = (v7131 * v6316)
  t231 = (v7143 - v7139)
  t232 = (v7163 + v7139)
  t233 = (v7198 * v7200)
  t234 = (v7206 * v7200)
  t235 = (v7212 + v7208)
  t236 = (v7208 - v7222)
  t237 = (v7234 + v7226)
  t238 = (v7256 + v7248)
  t239 = (v7248 - v7266)
  t240 = (v7278 + v7270)
  t241 = (v7280 * v5401)
  t242 = (v7270 - v7288)
  t243 = (v7300 + v7292)
  t244 = (v7322 + v7314)
  t245 = (v7202 + v2792)
  t246 = (v7336 + v7222)
  t247 = (v7352 + v7266)
  t248 = (v7360 + v7288)
  t249 = (v7392 + v7384)
  t250 = (v7394 + v6044)
  t251 = zext<?>(v7608)
  t252 = zext<?>(v7611)
  t253 = (v7618 * v7616)
  t254 = (v7624 >> 0x20)
  t255 = (v7633 >> 0x3c)
  t256 = (v7626 >> (zext<64>(extract<7:0>(v7635)) & 0x3f))
  t257 = (v7642 ^ v7620)
  t258 = (v7651 * v7616)
  t259 = (v7658 ^ v7614)
  t260 = (v7669 * v7662)
  t261 = (v7675 ^ v7614)
  t262 = (v7677 ^ v7671)
  t263 = (v7691 * v7662)
  t264 = (v7697 ^ v7693)
  t265 = (v7649 * v7662)
  t266 = (v7710 - v7706)
  t267 = extract<63:56>(v2048)
  t268 = extract<55:48>(v2048)
  t269 = extract<47:40>(v2048)
  t270 = extract<39:32>(v2048)
  t271 = extract<31:24>(v2048)
  t272 = extract<23:16>(v2048)
  t273 = extract<15:8>(v2048)
  t274 = extract<63:56>(v2050)
  t275 = extract<55:48>(v2050)
  t276 = extract<47:40>(v2050)
  t277 = extract<39:32>(v2050)
  t278 = extract<31:24>(v2050)
  t279 = extract<23:16>(v2050)
  t280 = extract<15:8>(v2050)
  t281 = extract<63:56>(v2054)
  t282 = extract<55:48>(v2054)
  t283 = extract<47:40>(v2054)
  t284 = extract<39:32>(v2054)
  t285 = extract<31:24>(v2054)
  t286 = extract<23:16>(v2054)
  t287 = extract<15:8>(v2054)
  t288 = extract<63:56>(v2058)
  t289 = extract<55:48>(v2058)
  t290 = extract<47:40>(v2058)
  t291 = extract<39:32>(v2058)
  t292 = extract<31:24>(v2058)
  t293 = extract<23:16>(v2058)
  t294 = extract<15:8>(v2058)
  t295 = extract<63:56>(v2056)
  t296 = extract<55:48>(v2056)
  t297 = extract<47:40>(v2056)
  t298 = extract<39:32>(v2056)
  t299 = extract<31:24>(v2056)
  t300 = extract<23:16>(v2056)
  t301 = extract<15:8>(v2056)
  t302 = extract<63:56>(v2051)
  t303 = extract<55:48>(v2051)
  t304 = extract<47:40>(v2051)
  t305 = extract<39:32>(v2051)
  t306 = extract<31:24>(v2051)
  t307 = extract<23:16>(v2051)
  t308 = extract<15:8>(v2051)
  t309 = extract<63:56>(v2053)
  t310 = extract<55:48>(v2053)
  t311 = extract<47:40>(v2053)
  t312 = extract<39:32>(v2053)
  t313 = extract<31:24>(v2053)
  t314 = extract<23:16>(v2053)
  t315 = extract<15:8>(v2053)
  t316 = extract<63:56>(v2055)
  t317 = extract<55:48>(v2055)
  t318 = extract<47:40>(v2055)
  t319 = extract<39:32>(v2055)
  t320 = extract<31:24>(v2055)
  t321 = extract<23:16>(v2055)
  t322 = extract<15:8>(v2055)
  t323 = extract<63:56>(v2057)
  t324 = extract<55:48>(v2057)
  t325 = extract<47:40>(v2057)
  t326 = extract<39:32>(v2057)
  t327 = extract<31:24>(v2057)
  t328 = extract<23:16>(v2057)
  t329 = extract<15:8>(v2057)
  t330 = extract<63:56>(v2403)
  t331 = extract<55:48>(v2403)
  t332 = extract<47:40>(v2403)
  t333 = extract<39:32>(v2403)
  t334 = extract<31:24>(v2403)
  t335 = extract<23:16>(v2403)
  t336 = extract<15:8>(v2403)
  t337 = extract<63:56>(v2059)
  t338 = extract<55:48>(v2059)
  t339 = extract<47:40>(v2059)
  t340 = extract<39:32>(v2059)
  t341 = extract<31:24>(v2059)
  t342 = extract<23:16>(v2059)
  t343 = extract<15:8>(v2059)
  t344 = extract<63:56>(v2049)
  t345 = extract<55:48>(v2049)
  t346 = extract<47:40>(v2049)
  t347 = extract<39:32>(v2049)
  t348 = extract<31:24>(v2049)
  t349 = extract<23:16>(v2049)
  t350 = extract<15:8>(v2049)
  t351 = (v3410 - v3417)
  t352 = (extract<31:0>(v3429) & extract<31:0>(v3357))
  t353 = extract<63:56>(v3432)
  t354 = extract<55:48>(v3432)
  t355 = extract<47:40>(v3432)
  t356 = extract<39:32>(v3432)
  t357 = extract<31:24>(v3431)
  t358 = extract<23:16>(v3431)
  t359 = extract<15:8>(v3431)
  t360 = extract<63:56>(v3928)
  t361 = extract<55:48>(v3928)
  t362 = extract<47:40>(v3928)
  t363 = extract<39:32>(v3928)
  t364 = extract<31:24>(v3928)
  t365 = extract<23:16>(v3928)
  t366 = extract<15:8>(v3928)
  t367 = extract<63:56>(v4020)
  t368 = extract<55:48>(v4020)
  t369 = extract<47:40>(v4020)
  t370 = extract<39:32>(v4020)
  t371 = extract<31:24>(v4020)
  t372 = extract<23:16>(v4020)
  t373 = extract<15:8>(v4020)
  t374 = extract<63:56>(v3043)
  t375 = extract<55:48>(v3043)
  t376 = extract<47:40>(v3043)
  t377 = extract<39:32>(v3043)
  t378 = extract<31:24>(v3043)
  t379 = extract<23:16>(v3043)
  t380 = extract<15:8>(v3043)
  t381 = extract<63:56>(v4149)
  t382 = extract<55:48>(v4149)
  t383 = extract<47:40>(v4149)
  t384 = extract<39:32>(v4149)
  t385 = extract<31:24>(v4149)
  t386 = extract<23:16>(v4149)
  t387 = extract<15:8>(v4149)
  t388 = extract<63:56>(v4189)
  t389 = extract<55:48>(v4189)
  t390 = extract<47:40>(v4189)
  t391 = extract<39:32>(v4189)
  t392 = extract<31:24>(v4189)
  t393 = extract<23:16>(v4189)
  t394 = extract<15:8>(v4189)
  t395 = extract<63:56>(v4241)
  t396 = extract<55:48>(v4241)
  t397 = extract<47:40>(v4241)
  t398 = extract<39:32>(v4241)
  t399 = extract<31:24>(v4241)
  t400 = extract<23:16>(v4241)
  t401 = extract<15:8>(v4241)
  t402 = extract<63:56>(v4281)
  t403 = extract<55:48>(v4281)
  t404 = extract<47:40>(v4281)
  t405 = extract<39:32>(v4281)
  t406 = extract<31:24>(v4281)
  t407 = extract<23:16>(v4281)
  t408 = extract<15:8>(v4281)
  t409 = extract<63:56>(v4294)
  t410 = extract<55:48>(v4294)
  t411 = extract<47:40>(v4294)
  t412 = extract<39:32>(v4294)
  t413 = extract<31:24>(v4294)
  t414 = extract<23:16>(v4294)
  t415 = extract<15:8>(v4294)
  t416 = extract<63:56>(v4309)
  t417 = extract<55:48>(v4309)
  t418 = extract<47:40>(v4309)
  t419 = extract<39:32>(v4309)
  t420 = extract<31:24>(v4309)
  t421 = extract<23:16>(v4309)
  t422 = extract<15:8>(v4309)
  t423 = extract<63:56>(v4365)
  t424 = extract<55:48>(v4365)
  t425 = extract<47:40>(v4365)
  t426 = extract<39:32>(v4365)
  t427 = extract<31:24>(v4365)
  t428 = extract<23:16>(v4365)
  t429 = extract<15:8>(v4365)
  t430 = extract<63:56>(v4322)
  t431 = extract<55:48>(v4322)
  t432 = extract<47:40>(v4322)
  t433 = extract<39:32>(v4322)
  t434 = extract<31:24>(v4322)
  t435 = extract<23:16>(v4322)
  t436 = extract<15:8>(v4322)
  t437 = (extract<31:0>(v5396) & 0x1)
  t438 = extract<63:56>(v5401)
  t439 = extract<55:48>(v5401)
  t440 = extract<47:40>(v5401)
  t441 = extract<39:32>(v5401)
  t442 = extract<31:24>(v5400)
  t443 = extract<23:16>(v5400)
  t444 = extract<15:8>(v5400)
  t445 = extract<63:56>(v5496)
  t446 = extract<55:48>(v5496)
  t447 = extract<47:40>(v5496)
  t448 = extract<39:32>(v5496)
  t449 = extract<31:24>(v5496)
  t450 = extract<23:16>(v5496)
  t451 = extract<15:8>(v5496)
  t452 = extract<63:56>((v4352 + v5513))
  t453 = extract<55:48>((v4352 + v5513))
  t454 = extract<47:40>((v4352 + v5513))
  t455 = extract<39:32>((v4352 + v5513))
  t456 = extract<31:24>((v4352 + v5513))
  t457 = extract<23:16>((v4352 + v5513))
  t458 = extract<15:8>((v4352 + v5513))
  t459 = extract<63:56>((v4365 + v5811))
  t460 = extract<55:48>((v4365 + v5811))
  t461 = extract<47:40>((v4365 + v5811))
  t462 = extract<39:32>((v4365 + v5811))
  t463 = extract<31:24>((v4365 + v5811))
  t464 = extract<23:16>((v4365 + v5811))
  t465 = extract<15:8>((v4365 + v5811))
  t466 = (v4365 + v5811)
  t467 = extract<63:56>(v6044)
  t468 = extract<55:48>(v6044)
  t469 = extract<47:40>(v6044)
  t470 = extract<39:32>(v6044)
  t471 = extract<31:24>(v6044)
  t472 = extract<23:16>(v6044)
  t473 = extract<15:8>(v6044)
  t474 = (extract<31:0>(v6129) & 0x1653b73)
  t475 = (v6113 - v6106)
  t476 = (extract<31:0>(v6122) + zext<?>(v6146))
  t477 = (v6113 - v6161)
  t478 = (v6152 - (v6136 + zext<?>(v6170)))
  t479 = (v6176 + 0x1b29db9)
  t480 = extract<63:56>(v6236)
  t481 = extract<55:48>(v6236)
  t482 = extract<47:40>(v6236)
  t483 = extract<39:32>(v6236)
  t484 = extract<31:24>(v6236)
  t485 = extract<23:16>(v6236)
  t486 = extract<15:8>(v6236)
  t487 = (extract<31:0>(v6341) & 0x8e85493)
  t488 = (v6325 - v6292)
  t489 = (extract<31:0>(v6334) + zext<?>(v6358))
  t490 = (v6325 - v6373)
  t491 = (v6364 - (v6348 + zext<?>(v6382)))
  t492 = (v6388 + 0xc742a49)
  t493 = extract<63:56>(v6316)
  t494 = extract<55:48>(v6316)
  t495 = extract<47:40>(v6316)
  t496 = extract<39:32>(v6316)
  t497 = extract<31:24>(v6316)
  t498 = extract<23:16>(v6316)
  t499 = extract<15:8>(v6316)
  t500 = extract<63:56>(v6509)
  t501 = extract<55:48>(v6509)
  t502 = extract<47:40>(v6509)
  t503 = extract<39:32>(v6509)
  t504 = extract<31:24>(v6509)
  t505 = extract<23:16>(v6509)
  t506 = extract<15:8>(v6509)
  t507 = extract<63:56>(v6966)
  t508 = extract<55:48>(v6966)
  t509 = extract<47:40>(v6966)
  t510 = extract<39:32>(v6966)
  t511 = extract<31:24>(v6966)
  t512 = extract<23:16>(v6966)
  t513 = extract<15:8>(v6966)
  t514 = extract<63:56>(v6979)
  t515 = extract<55:48>(v6979)
  t516 = extract<47:40>(v6979)
  t517 = extract<39:32>(v6979)
  t518 = extract<31:24>(v6979)
  t519 = extract<23:16>(v6979)
  t520 = extract<15:8>(v6979)
  t521 = extract<63:56>(v6742)
  t522 = extract<55:48>(v6742)
  t523 = extract<47:40>(v6742)
  t524 = extract<39:32>(v6742)
  t525 = extract<31:24>(v6742)
  t526 = extract<23:16>(v6742)
  t527 = extract<15:8>(v6742)
  t528 = extract<63:56>(v6861)
  t529 = extract<55:48>(v6861)
  t530 = extract<47:40>(v6861)
  t531 = extract<39:32>(v6861)
  t532 = extract<31:24>(v6861)
  t533 = extract<23:16>(v6861)
  t534 = extract<15:8>(v6861)
  t535 = (((v6962 == 0) ? 0x1 : 0x0) & 0x80)
  t536 = zext<?>(v7030)
  t537 = extract<63:56>(v6905)
  t538 = extract<55:48>(v6905)
  t539 = extract<47:40>(v6905)
  t540 = extract<39:32>(v6905)
  t541 = extract<31:24>(v6905)
  t542 = extract<23:16>(v6905)
  t543 = extract<15:8>(v6905)
  t544 = extract<63:56>(v7179)
  t545 = extract<55:48>(v7179)
  t546 = extract<47:40>(v7179)
  t547 = extract<39:32>(v7179)
  t548 = extract<31:24>(v7179)
  t549 = extract<23:16>(v7179)
  t550 = extract<15:8>(v7179)
  t551 = extract<63:56>(v7474)
  t552 = extract<55:48>(v7474)
  t553 = extract<47:40>(v7474)
  t554 = extract<39:32>(v7474)
  t555 = extract<31:24>(v7474)
  t556 = extract<23:16>(v7474)
  t557 = extract<15:8>(v7474)
  t558 = extract<63:56>(v7450)
  t559 = extract<55:48>(v7450)
  t560 = extract<47:40>(v7450)
  t561 = extract<39:32>(v7450)
  t562 = extract<31:24>(v7450)
  t563 = extract<23:16>(v7450)
  t564 = extract<15:8>(v7450)
  t565 = extract<63:56>(v7458)
  t566 = extract<55:48>(v7458)
  t567 = extract<47:40>(v7458)
  t568 = extract<39:32>(v7458)
  t569 = extract<31:24>(v7458)
  t570 = extract<23:16>(v7458)
  t571 = extract<15:8>(v7458)
  t572 = extract<63:56>(v7490)
  t573 = extract<55:48>(v7490)
  t574 = extract<47:40>(v7490)
  t575 = extract<39:32>(v7490)
  t576 = extract<31:24>(v7490)
  t577 = extract<23:16>(v7490)
  t578 = extract<15:8>(v7490)
  t579 = extract<63:56>(v7480)
  t580 = extract<55:48>(v7480)
  t581 = extract<47:40>(v7480)
  t582 = extract<39:32>(v7480)
  t583 = extract<31:24>(v7480)
  t584 = extract<23:16>(v7480)
  t585 = extract<15:8>(v7480)
  t586 = extract<63:56>(v7488)
  t587 = extract<55:48>(v7488)
  t588 = extract<47:40>(v7488)
  t589 = extract<39:32>(v7488)
  t590 = extract<31:24>(v7488)
  t591 = extract<23:16>(v7488)
  t592 = extract<15:8>(v7488)
  t593 = extract<31:0>(v7494)
  t594 = extract<31:0>(v7444)
  t595 = extract<7:0>(v7712)
  t596 = (0x2 * extract<7:0>(v7712))
  t597 = (0x3 * extract<7:0>(v7712))
  t598 = (0x4 * extract<7:0>(v7712))
  t599 = (0x5 * extract<7:0>(v7712))
  t600 = (0x6 * extract<7:0>(v7712))
  t601 = (0x7 * extract<7:0>(v7712))
  t602 = (0x8 * extract<7:0>(v7712))
  t603 = (0x9 * extract<7:0>(v7712))
  t604 = (0xa * extract<7:0>(v7712))
  t605 = (0xb * extract<7:0>(v7712))
  t606 = (0xc * extract<7:0>(v7712))
  t607 = (0xd * extract<7:0>(v7712))
  t608 = (0xe * extract<7:0>(v7712))
  t609 = (0xf * extract<7:0>(v7712))
  t610 = (0x10 * extract<7:0>(v7712))
  t611 = (0x11 * extract<7:0>(v7712))
  t612 = (0x12 * extract<7:0>(v7712))
  t613 = (0x13 * extract<7:0>(v7712))
  t614 = (0x14 * extract<7:0>(v7712))
  t615 = (0x15 * extract<7:0>(v7712))
  t616 = (0x16 * extract<7:0>(v7712))
  t617 = (0x17 * extract<7:0>(v7712))
  t618 = (0x18 * extract<7:0>(v7712))
  t619 = (0x19 * extract<7:0>(v7712))
  t620 = (0x1a * extract<7:0>(v7712))
  t621 = (0x1b * extract<7:0>(v7712))
  t622 = (0x1c * extract<7:0>(v7712))
  t623 = (0x1d * extract<7:0>(v7712))
  t624 = (0x1e * extract<7:0>(v7712))
  t625 = (0x1f * extract<7:0>(v7712))
  t626 = (0x20 * extract<7:0>(v7712))
  t627 = (0x21 * extract<7:0>(v7712))
  t628 = (0x22 * extract<7:0>(v7712))
  t629 = (0x23 * extract<7:0>(v7712))
  t630 = (0x24 * extract<7:0>(v7712))
  t631 = (0x25 * extract<7:0>(v7712))
  t632 = (0x26 * extract<7:0>(v7712))
  t633 = (0x27 * extract<7:0>(v7712))
  t634 = (0x28 * extract<7:0>(v7712))
  t635 = (0x29 * extract<7:0>(v7712))
  t636 = (0x2a * extract<7:0>(v7712))
  t637 = (0x2b * extract<7:0>(v7712))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a8f4e2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425b2966: mov rbp, rsp
    rbp = v2770;

    // 0x1425b2970: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1425b2978: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1425b2980: mov r8, r12
    r8 = v2673;

    // 0x1425b29fb: mov rsi, rcx
    rsi = v2792;

    // 0x1425b2a12: imul rcx, rdx
    rcx = v2961;

    // 0x1425b2a50: mov r12, qword ptr [r12 + 0x88]
    r12 = v2058;

    // 0x1425b2a58: mov r15, r8
    r15 = v2796;

    // 0x1425b2a6d: mov r8, r12
    r8 = v3043;

    // 0x1425b2a70: xor r8, rdx
    r8 = t1;

    // 0x1425b2a73: imul r8, rdx
    r8 = t2;

    // 0x1425b2a77: mov rcx, r8
    rcx = v3073;

    // 0x1425b2a7a: shr rcx, 0x3c
    rcx = t3;

    // 0x1425b2a7e: mov rdi, r8
    rdi = v3073;

    // 0x1425b2a81: shr rdi, 0x20
    rdi = t4;

    // 0x1425b2a85: shr rdi, cl
    rdi = t5;

    // 0x1425b2a88: add r11, rax
    r11 = v3035;

    // 0x1425b2a8b: xor rdi, r8
    rdi = t6;

    // 0x1425b2a8e: imul rdi, rdx
    rdi = t7;

    // 0x1425b2a9c: mov r8, r12
    r8 = v3043;

    // 0x1425b2a9f: xor r8, rax
    r8 = t8;

    // 0x1425b2aa2: imul r8, rax
    r8 = t9;

    // 0x1425b2aa6: mov rcx, r8
    rcx = v3132;

    // 0x1425b2aa9: shr rcx, 0x3c
    rcx = t10;

    // 0x1425b2aad: mov rdx, r8
    rdx = v3132;

    // 0x1425b2ab0: shr rdx, 0x20
    rdx = t11;

    // 0x1425b2ab4: shr rdx, cl
    rdx = t12;

    // 0x1425b2ab7: xor rdx, r8
    rdx = t13;

    // 0x1425b2aba: imul rdx, rax
    rdx = t14;

    // 0x1425b2abe: xor rdi, rdx
    rdi = t15;

    // 0x1425b2acb: add rsi, rdi
    rsi = t16;

    // 0x1425b2ad8: mov r10, r12
    r10 = v3043;

    // 0x1425b2adb: xor r10, r8
    r10 = t17;

    // 0x1425b2ade: imul r10, r8
    r10 = t18;

    // 0x1425b2ae2: mov rcx, r10
    rcx = v3200;

    // 0x1425b2ae5: shr rcx, 0x3c
    rcx = t19;

    // 0x1425b2ae9: mov rdi, r10
    rdi = v3200;

    // 0x1425b2aec: shr rdi, 0x20
    rdi = t20;

    // 0x1425b2af0: shr rdi, cl
    rdi = t21;

    // 0x1425b2af3: xor rdi, r10
    rdi = t22;

    // 0x1425b2af6: imul rdi, r8
    rdi = t23;

    // 0x1425b2afa: xor rdi, rdx
    rdi = t24;

    // 0x1425b2b07: mov r10, r12
    r10 = v3043;

    // 0x1425b2b0a: xor r10, r8
    r10 = t25;

    // 0x1425b2b0d: imul r10, r8
    r10 = t26;

    // 0x1425b2b11: mov rcx, r10
    rcx = v3258;

    // 0x1425b2b14: shr rcx, 0x3c
    rcx = t27;

    // 0x1425b2b18: mov rbx, r10
    rbx = v3258;

    // 0x1425b2b1b: shr rbx, 0x20
    rbx = t28;

    // 0x1425b2b1f: shr rbx, cl
    rbx = t29;

    // 0x1425b2b2c: xor rcx, rdi
    rcx = t30;

    // 0x1425b2b2f: xor rbx, r10
    rbx = t31;

    // 0x1425b2b32: imul rbx, r8
    rbx = t32;

    // 0x1425b2b36: xor rbx, rdx
    rbx = t33;

    // 0x1425b2b43: xor r8, rbx
    r8 = t34;

    // 0x1425b2b59: or r8, rcx
    r8 = t35;

    // 0x1425b2b5c: sete dil
    rdi = t36;

    // 0x1425b2b6a: mov r10, r12
    r10 = v3043;

    // 0x1425b2b6d: xor r10, r8
    r10 = t37;

    // 0x1425b2b70: imul r10, r8
    r10 = t38;

    // 0x1425b2b74: mov rcx, r10
    rcx = v3370;

    // 0x1425b2b77: shr rcx, 0x3c
    rcx = t39;

    // 0x1425b2b7b: mov rbx, r10
    rbx = v3370;

    // 0x1425b2b7e: shr rbx, 0x20
    rbx = t40;

    // 0x1425b2b82: shr rbx, cl
    rbx = t41;

    // 0x1425b2b85: xor rbx, r10
    rbx = t42;

    // 0x1425b2b88: imul rbx, r8
    rbx = t43;

    // 0x1425b2b8c: xor rbx, rdx
    rbx = t44;

    // 0x1425b2ba1: sete cl
    rcx = t45;

    // 0x1425b2ba4: and ecx, edi
    rcx = t46;

    // 0x1425b2ba6: mov r9, rcx
    r9 = v3432;

    // 0x1425b2bb0: mov rax, qword ptr [r15 + 0xf0]
    rax = v2406;

    // 0x1425b2bc1: mov r8, rax
    r8 = v3452;

    // 0x1425b2bc4: xor r8, rdi
    r8 = v3454;

    // 0x1425b2bcb: mov rcx, r8
    rcx = v3465;

    // 0x1425b2bd2: mov rdx, r8
    rdx = v3465;

    // 0x1425b2be6: mov rbx, rax
    rbx = v3452;

    // 0x1425b2be9: xor rbx, r10
    rbx = v3494;

    // 0x1425b2bf0: mov rcx, rbx
    rcx = v3505;

    // 0x1425b2bf7: mov r15, rbx
    r15 = v3505;

    // 0x1425b2c29: mov r10, rax
    r10 = v3452;

    // 0x1425b2c2c: xor r10, rdi
    r10 = v3572;

    // 0x1425b2c33: mov rcx, r10
    rcx = v3583;

    // 0x1425b2c3a: mov rbx, r10
    rbx = v3583;

    // 0x1425b2c5b: imul rsi, r9
    rsi = t47;

    // 0x1425b2c62: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2868;

    // 0x1425b2c7a: sub rdi, rsi
    rdi = t48;

    // 0x1425b2c7d: imul rdi, r9
    rdi = v3667;

    // 0x1425b2c92: mov r10, rax
    r10 = v3452;

    // 0x1425b2c9c: xor r10, r8
    r10 = v3688;

    // 0x1425b2ca3: mov rcx, r10
    rcx = v3710;

    // 0x1425b2caa: mov r15, r10
    r15 = v3710;

    // 0x1425b2ce0: mov r9, r8
    r9 = v3782;

    // 0x1425b2cf1: xor rax, r8
    rax = v3802;

    // 0x1425b2cf8: mov rcx, rax
    rcx = v3811;

    // 0x1425b2cff: mov rbx, rax
    rbx = v3811;

    // 0x1425b2d13: add rdi, rsi
    rdi = t49;

    // 0x1425b2d16: sub rbx, rdi
    rbx = t50;

    // 0x1425b2d23: add rax, rbx
    rax = t51;

    // 0x1425b2d34: mov r8, r12
    r8 = v3043;

    // 0x1425b2d37: xor r8, rdx
    r8 = t52;

    // 0x1425b2d3a: imul r8, rdx
    r8 = t53;

    // 0x1425b2d3e: mov rcx, r8
    rcx = v3899;

    // 0x1425b2d41: shr rcx, 0x3c
    rcx = t54;

    // 0x1425b2d45: mov r9, r8
    r9 = v3899;

    // 0x1425b2d48: shr r9, 0x20
    r9 = t55;

    // 0x1425b2d4c: shr r9, cl
    r9 = t56;

    // 0x1425b2d4f: add rax, rdi
    rax = v3858;

    // 0x1425b2d52: mov rbx, rax
    rbx = v3928;

    // 0x1425b2d59: xor r9, r8
    r9 = t57;

    // 0x1425b2d5c: imul r9, rdx
    r9 = t58;

    // 0x1425b2d6a: mov rdi, r12
    rdi = v3043;

    // 0x1425b2d6d: xor rdi, rdx
    rdi = t59;

    // 0x1425b2d70: imul rdi, rdx
    rdi = t60;

    // 0x1425b2d74: mov rcx, rdi
    rcx = v3971;

    // 0x1425b2d77: shr rcx, 0x3c
    rcx = t61;

    // 0x1425b2d7b: mov r8, rdi
    r8 = v3971;

    // 0x1425b2d7e: shr r8, 0x20
    r8 = t62;

    // 0x1425b2d82: shr r8, cl
    r8 = t63;

    // 0x1425b2d85: xor r8, rdi
    r8 = t64;

    // 0x1425b2d88: imul r8, rdx
    r8 = t65;

    // 0x1425b2d8c: xor r8, r9
    r8 = t66;

    // 0x1425b2d99: xor rax, r8
    rax = t67;

    // 0x1425b2d9c: mov rsi, rax
    rsi = v4020;

    // 0x1425b2db7: mov r8, r12
    r8 = v3043;

    // 0x1425b2dba: xor r8, rdi
    r8 = t68;

    // 0x1425b2dbd: imul r8, rdi
    r8 = t69;

    // 0x1425b2dc1: mov rcx, r8
    rcx = v4062;

    // 0x1425b2dc4: shr rcx, 0x3c
    rcx = t70;

    // 0x1425b2dc8: mov rdx, r8
    rdx = v4062;

    // 0x1425b2dcb: shr rdx, 0x20
    rdx = t71;

    // 0x1425b2dcf: shr rdx, cl
    rdx = t72;

    // 0x1425b2dd2: xor rdx, r8
    rdx = t73;

    // 0x1425b2dd5: imul rdx, rdi
    rdx = t74;

    // 0x1425b2dd9: xor rdx, r9
    rdx = t75;

    // 0x1425b2de6: xor r12, rdi
    r12 = t76;

    // 0x1425b2de9: imul r12, rdi
    r12 = t77;

    // 0x1425b2ded: mov rcx, r12
    rcx = v4118;

    // 0x1425b2df0: shr rcx, 0x3c
    rcx = t78;

    // 0x1425b2df4: mov r10, r12
    r10 = v4118;

    // 0x1425b2df7: shr r10, 0x20
    r10 = t79;

    // 0x1425b2dfb: shr r10, cl
    r10 = t80;

    // 0x1425b2e08: xor rax, rdx
    rax = t81;

    // 0x1425b2e0b: mov rdx, rax
    rdx = v4149;

    // 0x1425b2e15: xor r10, r12
    r10 = t82;

    // 0x1425b2e18: imul r10, rdi
    r10 = t83;

    // 0x1425b2e1c: xor r10, r9
    r10 = t84;

    // 0x1425b2e29: xor rax, r10
    rax = t85;

    // 0x1425b2e2c: mov rdi, rax
    rdi = v4189;

    // 0x1425b2e46: sub r8, rbx
    r8 = t86;

    // 0x1425b2e50: imul r8, rax
    r8 = v4220;

    // 0x1425b2e58: mov rcx, rdx
    rcx = v4156;

    // 0x1425b2e5b: or rcx, rsi
    rcx = t87;

    // 0x1425b2e60: or rcx, rdi
    rcx = t88;

    // 0x1425b2e63: mov r12, qword ptr [rbp - 0x60]
    r12 = v2796;

    // 0x1425b2e67: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1425b2e73: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1425b2e7f: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1425b2e87: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1425b2e96: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x1425b2e9e: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x1425b2ec4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1425b2ecc: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1425b2eea: sete sil
    rsi = t89;

    // 0x1425b2f06: mov rdx, r12
    rdx = v4415;

    // 0x1425b2f0c: mov r8, rdx
    r8 = v4419;

    // 0x1425b2f1f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2904;

    // 0x1425b2f26: imul r15, rcx
    r15 = v4439;

    // 0x1425b2f54: add rsi, rax
    rsi = v4496;

    // 0x1425b2f72: mov rax, rdx
    rax = v4419;

    // 0x1425b2f85: imul rdi, rcx
    rdi = v4550;

    // 0x1425b2fb3: add rsi, r8
    rsi = v4605;

    // 0x1425b2fc3: mov r8, qword ptr [rbp - 0x48]
    r8 = v3325;

    // 0x1425b2ff3: add rdi, rax
    rdi = v4671;

    // 0x1425b3011: mov rax, rdx
    rax = v4419;

    // 0x1425b3024: imul r8, rcx
    r8 = v4732;

    // 0x1425b3052: add rsi, r15
    rsi = v4787;

    // 0x1425b3080: imul rax, rcx
    rax = v4839;

    // 0x1425b30ae: add rsi, rdi
    rsi = v4894;

    // 0x1425b30e2: sub r12, rbx
    r12 = t90;

    // 0x1425b3105: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2919;

    // 0x1425b311d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2792;

    // 0x1425b3124: add rcx, rdx
    rcx = v5037;

    // 0x1425b3140: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3043;

    // 0x1425b3147: mov rdx, r12
    rdx = v5076;

    // 0x1425b314a: xor rdx, rax
    rdx = t91;

    // 0x1425b314d: imul rdx, rax
    rdx = t92;

    // 0x1425b3151: mov rcx, rdx
    rcx = v5087;

    // 0x1425b3154: shr rcx, 0x3c
    rcx = t93;

    // 0x1425b3158: mov rsi, rdx
    rsi = v5087;

    // 0x1425b315b: shr rsi, 0x20
    rsi = t94;

    // 0x1425b315f: shr rsi, cl
    rsi = t95;

    // 0x1425b3162: xor rsi, rdx
    rsi = t96;

    // 0x1425b3165: imul rsi, rax
    rsi = t97;

    // 0x1425b3169: xor rsi, r9
    rsi = t98;

    // 0x1425b316c: mov r8, qword ptr [rbp - 0x58]
    r8 = v3928;

    // 0x1425b3170: sub rsi, r8
    rsi = t99;

    // 0x1425b3173: mov r11, qword ptr [rbp - 0x18]
    r11 = v4241;

    // 0x1425b3177: sub rsi, r11
    rsi = t100;

    // 0x1425b3184: add r9, rsi
    r9 = t101;

    // 0x1425b31b1: mov r15, qword ptr [rbp - 0x10]
    r15 = v2868;

    // 0x1425b31b5: imul rsi, r15
    rsi = v5192;

    // 0x1425b31d9: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2838;

    // 0x1425b31dd: imul rcx, rdi
    rcx = v5233;

    // 0x1425b3212: add rsi, rdx
    rsi = v5290;

    // 0x1425b323f: imul rax, r15
    rax = v5349;

    // 0x1425b3263: mov r10, qword ptr [rbp - 0x28]
    r10 = v4393;

    // 0x1425b3267: mov rcx, rdi
    rcx = v5241;

    // 0x1425b326a: and r10d, ecx
    r10 = t102;

    // 0x1425b3271: imul rdx, rdi
    rdx = v5388;

    // 0x1425b32ac: add rbx, rdi
    rbx = v5476;

    // 0x1425b32af: imul r9, r10
    r9 = t103;

    // 0x1425b32b7: lea rax, [r11 + r9]
    rax = t104;

    // 0x1425b32bb: add rax, r8
    rax = t105;

    // 0x1425b32cc: mov r9, r12
    r9 = v5076;

    // 0x1425b32cf: mov r15, r12
    r15 = v5076;

    // 0x1425b32d2: xor r15, r10
    r15 = t106;

    // 0x1425b32d5: imul r15, r10
    r15 = t107;

    // 0x1425b32d9: mov rcx, r15
    rcx = v5551;

    // 0x1425b32dc: shr rcx, 0x3c
    rcx = t108;

    // 0x1425b32e0: mov rdx, r15
    rdx = v5551;

    // 0x1425b32e3: shr rdx, 0x20
    rdx = t109;

    // 0x1425b32e7: shr rdx, cl
    rdx = t110;

    // 0x1425b32f4: sub rdi, rax
    rdi = t111;

    // 0x1425b32f7: xor rdx, r15
    rdx = t112;

    // 0x1425b32fa: imul rdx, r10
    rdx = t113;

    // 0x1425b3308: mov r15, r12
    r15 = v5076;

    // 0x1425b330b: xor r15, r10
    r15 = t114;

    // 0x1425b330e: imul r15, r10
    r15 = t115;

    // 0x1425b3312: mov rcx, r15
    rcx = v5612;

    // 0x1425b3315: shr rcx, 0x3c
    rcx = t116;

    // 0x1425b3319: mov rax, r15
    rax = v5612;

    // 0x1425b331c: shr rax, 0x20
    rax = t117;

    // 0x1425b3320: shr rax, cl
    rax = t118;

    // 0x1425b3323: xor rax, r15
    rax = t119;

    // 0x1425b3326: imul rax, r10
    rax = t120;

    // 0x1425b332a: xor rax, rdx
    rax = t121;

    // 0x1425b3337: mov r15, r12
    r15 = v5076;

    // 0x1425b333a: xor r15, r10
    r15 = t122;

    // 0x1425b333d: imul r15, r10
    r15 = t123;

    // 0x1425b3341: mov rcx, r15
    rcx = v5670;

    // 0x1425b3344: shr rcx, 0x3c
    rcx = t124;

    // 0x1425b3348: mov r13, r15
    r13 = v5670;

    // 0x1425b334b: shr r13, 0x20
    r13 = t125;

    // 0x1425b334f: shr r13, cl
    r13 = t126;

    // 0x1425b335c: xor rcx, rax
    rcx = t127;

    // 0x1425b335f: xor r13, r15
    r13 = t128;

    // 0x1425b3362: imul r13, r10
    r13 = t129;

    // 0x1425b3366: xor r13, rdx
    r13 = t130;

    // 0x1425b3373: xor rax, r13
    rax = t131;

    // 0x1425b3376: or rax, rcx
    rax = t132;

    // 0x1425b3383: mov r15, r12
    r15 = v5076;

    // 0x1425b3386: xor r15, r10
    r15 = t133;

    // 0x1425b3389: imul r15, r10
    r15 = t134;

    // 0x1425b338d: mov rcx, r15
    rcx = v5753;

    // 0x1425b3390: shr rcx, 0x3c
    rcx = t135;

    // 0x1425b3394: mov r13, r15
    r13 = v5753;

    // 0x1425b3397: shr r13, 0x20
    r13 = t136;

    // 0x1425b339b: shr r13, cl
    r13 = t137;

    // 0x1425b339e: xor r13, r15
    r13 = t138;

    // 0x1425b33a1: imul r13, r10
    r13 = t139;

    // 0x1425b33a5: xor r13, rdx
    r13 = t140;

    // 0x1425b33b2: xor rcx, r13
    rcx = t141;

    // 0x1425b33d2: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2990;

    // 0x1425b33ee: or rcx, rax
    rcx = t142;

    // 0x1425b33f1: sete r10b
    r10 = t143;

    // 0x1425b33ff: xor r12, rax
    r12 = t144;

    // 0x1425b3402: imul r12, rax
    r12 = t145;

    // 0x1425b3406: mov rcx, r12
    rcx = v5902;

    // 0x1425b3409: shr rcx, 0x3c
    rcx = t146;

    // 0x1425b340d: mov r11, r12
    r11 = v5902;

    // 0x1425b3410: shr r11, 0x20
    r11 = t147;

    // 0x1425b3414: shr r11, cl
    r11 = t148;

    // 0x1425b3425: xor r11, r12
    r11 = t149;

    // 0x1425b3428: imul r11, rax
    r11 = t150;

    // 0x1425b342c: xor r11, rdx
    r11 = t151;

    // 0x1425b342f: sub r11, qword ptr [rbp - 0x58]
    r11 = t152;

    // 0x1425b3433: sub r11, qword ptr [rbp - 0x18]
    r11 = t153;

    // 0x1425b3437: sub r11, qword ptr [rbp - 0x10]
    r11 = t154;

    // 0x1425b343b: sub r11, rdi
    r11 = v5978;

    // 0x1425b3448: add rax, r11
    rax = t155;

    // 0x1425b3452: add rdi, qword ptr [rbp - 0x38]
    rdi = t156;

    // 0x1425b3460: add rcx, rdi
    rcx = t157;

    // 0x1425b3467: add rcx, rax
    rcx = v6032;

    // 0x1425b3478: mov rcx, r9
    rcx = v5540;

    // 0x1425b347b: and rax, r9
    rax = t158;

    // 0x1425b347e: add rax, rax
    rax = t159;

    // 0x1425b348b: add rdx, r9
    rdx = t160;

    // 0x1425b348e: mov rsi, rdx
    rsi = v6084;

    // 0x1425b3491: sub rdx, rax
    rdx = t161;

    // 0x1425b349e: mov r8, r9
    r8 = v5540;

    // 0x1425b34a1: and r8, rdi
    r8 = t162;

    // 0x1425b34a4: and rsi, rdi
    rsi = t163;

    // 0x1425b34a7: mov rax, r9
    rax = v5540;

    // 0x1425b34aa: shr rax, 0x27
    rax = t164;

    // 0x1425b34ae: shr r9, 0x26
    r9 = t165;

    // 0x1425b34b2: and r9d, 0x1653b73
    r9 = t166;

    // 0x1425b34bc: adc eax, 0
    rax = t167;

    // 0x1425b34bf: and rdx, rdi
    rdx = t168;

    // 0x1425b34c5: sbb eax, r9d
    rax = t169;

    // 0x1425b34c8: add eax, 0x1b29db9
    rax = t170;

    // 0x1425b34cd: shl rax, 0x27
    rax = t171;

    // 0x1425b34d1: or rax, rdx
    rax = t172;

    // 0x1425b34d4: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4281;

    // 0x1425b34db: sub rdx, rax
    rdx = t173;

    // 0x1425b34de: mov rsi, rdx
    rsi = v6210;

    // 0x1425b34e1: mov r15, rdx
    r15 = v6210;

    // 0x1425b34e4: imul rsi, qword ptr [rbp - 0x88]
    rsi = t174;

    // 0x1425b34ec: add rax, rsi
    rax = t175;

    // 0x1425b34ef: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4380;

    // 0x1425b34f3: sub rdx, rax
    rdx = t176;

    // 0x1425b34fa: imul rdx, qword ptr [rbp - 0x90]
    rdx = v6236;

    // 0x1425b3502: add rsi, rdx
    rsi = t177;

    // 0x1425b3505: sub r15, rsi
    r15 = t178;

    // 0x1425b3512: and rdi, rcx
    rdi = t179;

    // 0x1425b3515: add rdi, rdi
    rdi = t180;

    // 0x1425b3522: lea rsi, [rcx + r9]
    rsi = t181;

    // 0x1425b3526: mov r11, rsi
    r11 = v6294;

    // 0x1425b3529: sub rsi, rdi
    rsi = t182;

    // 0x1425b352c: mov r10, qword ptr [rbp - 0x78]
    r10 = v3782;

    // 0x1425b3534: mov r8, qword ptr [rbp - 0x28]
    r8 = v5401;

    // 0x1425b3538: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4228;

    // 0x1425b353c: or r8, rbx
    r8 = t183;

    // 0x1425b3549: and r11, rdi
    r11 = t184;

    // 0x1425b354c: mov r12, rcx
    r12 = v6065;

    // 0x1425b354f: shr r12, 0x24
    r12 = t185;

    // 0x1425b3553: shr rcx, 0x23
    rcx = t186;

    // 0x1425b3557: and ecx, 0x8e85493
    rcx = t187;

    // 0x1425b3560: adc r12d, 0
    r12 = t188;

    // 0x1425b3564: and rsi, rdi
    rsi = t189;

    // 0x1425b356a: sbb r12d, ecx
    r12 = t190;

    // 0x1425b356d: add r12d, 0xc742a49
    r12 = t191;

    // 0x1425b3574: shl r12, 0x24
    r12 = t192;

    // 0x1425b3578: sub rsi, rax
    rsi = t193;

    // 0x1425b357b: add rsi, r12
    rsi = t194;

    // 0x1425b357e: sub rsi, rdx
    rsi = t195;

    // 0x1425b3581: add rdx, r15
    rdx = v6255;

    // 0x1425b3584: sub rsi, r15
    rsi = v6429;

    // 0x1425b3587: lea rdi, [rdx + rax]
    rdi = t196;

    // 0x1425b358b: mov rax, qword ptr [rbp - 0x30]
    rax = v6236;

    // 0x1425b358f: sub rax, rdx
    rax = t197;

    // 0x1425b3592: imul rsi, r8
    rsi = t198;

    // 0x1425b359a: add rdi, rsi
    rdi = t199;

    // 0x1425b359d: sub rax, rsi
    rax = t200;

    // 0x1425b35a0: mov r15, qword ptr [rbp - 0x18]
    r15 = v6004;

    // 0x1425b35a4: or r15, qword ptr [rbp - 0x20]
    r15 = v5860;

    // 0x1425b35ac: add rax, rdi
    rax = v6480;

    // 0x1425b35bd: mov r12, qword ptr [rbp - 0x50]
    r12 = v2792;

    // 0x1425b35c4: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4294;

    // 0x1425b35cb: lea rdi, [rdx + r9]
    rdi = t201;

    // 0x1425b35cf: and r9, 0xffffffffffffff00
    r9 = t202;

    // 0x1425b35d6: add r9, rdx
    r9 = t203;

    // 0x1425b35ef: sub r9, rsi
    r9 = t204;

    // 0x1425b35f5: add r9, rdx
    r9 = t205;

    // 0x1425b35f8: sub rdi, rsi
    rdi = t206;

    // 0x1425b35fe: mov al, byte ptr [rbp - 0x40]
    rax = t207;

    // 0x1425b3609: mov r11, rdx
    r11 = v6624;

    // 0x1425b360c: or r11, r10
    r11 = v6306;

    // 0x1425b3613: sub r9, rdi
    r9 = v6595;

    // 0x1425b3616: add rdi, rsi
    rdi = v6561;

    // 0x1425b3619: imul r9, r8
    r9 = t208;

    // 0x1425b3634: sub rsi, r9
    rsi = t209;

    // 0x1425b3637: mov r8, r9
    r8 = v6660;

    // 0x1425b3644: add r9, rsi
    r9 = t210;

    // 0x1425b364a: add rdi, r8
    rdi = t211;

    // 0x1425b3657: add rsi, rdi
    rsi = t212;

    // 0x1425b365e: add rsi, r9
    rsi = v6730;

    // 0x1425b366e: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4309;

    // 0x1425b3675: sub r8, rdi
    r8 = t213;

    // 0x1425b3682: add r9, r8
    r9 = t214;

    // 0x1425b3685: or rdx, rbx
    rdx = v6314;

    // 0x1425b3688: or rdx, qword ptr [rbp - 0x28]
    rdx = t215;

    // 0x1425b368c: or rdx, r10
    rdx = v6786;

    // 0x1425b368f: imul r9, rdx
    r9 = t216;

    // 0x1425b36a3: sub rbx, r9
    rbx = t217;

    // 0x1425b36b0: add r12, rbx
    r12 = t218;

    // 0x1425b36b3: add r9, rdi
    r9 = t219;

    // 0x1425b36c0: add rdi, r9
    rdi = t220;

    // 0x1425b36c7: add rdi, r12
    rdi = v6849;

    // 0x1425b36ca: add r13, qword ptr [rbp - 0x100]
    r13 = v5811;

    // 0x1425b36d1: imul r13, rdx
    r13 = t221;

    // 0x1425b36d5: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4646;

    // 0x1425b36dc: mov rdx, r14
    rdx = v6881;

    // 0x1425b36df: sub rdx, r13
    rdx = t222;

    // 0x1425b36e6: add r13, qword ptr [rbp - 0x70]
    r13 = t223;

    // 0x1425b36ea: add r13, rdx
    r13 = v6897;

    // 0x1425b36f7: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4339;

    // 0x1425b36fe: sub r10, rdx
    r10 = v6917;

    // 0x1425b3706: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4326;

    // 0x1425b370d: sbb r12, rbx
    r12 = v6929;

    // 0x1425b3710: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4189;

    // 0x1425b3717: or r8, qword ptr [rbp - 0xf0]
    r8 = t224;

    // 0x1425b371e: mov r9b, byte ptr [rbp - 1]
    r9 = t225;

    // 0x1425b3722: or al, r9b
    rax = t207;

    // 0x1425b3725: or r8, qword ptr [rbp - 0xf8]
    r8 = t226;

    // 0x1425b372c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2796;

    // 0x1425b3730: mov r8, qword ptr [rbp - 0x10]
    r8 = v6044;

    // 0x1425b3737: mov r8, qword ptr [rbp - 0x30]
    r8 = v6509;

    // 0x1425b374a: setne sil
    rsi = t227;

    // 0x1425b374e: or sil, r9b
    rsi = t227;

    // 0x1425b3751: and sil, al
    rsi = t228;

    // 0x1425b3754: movzx esi, sil
    rsi = t229;

    // 0x1425b3758: or rsi, r15
    rsi = v7032;

    // 0x1425b375b: mov rdi, r12
    rdi = v6931;

    // 0x1425b3766: add rsi, rdx
    rsi = v6915;

    // 0x1425b379b: sub rdx, r11
    rdx = v7113;

    // 0x1425b37ab: imul rsi, qword ptr [rbp - 0x38]
    rsi = t230;

    // 0x1425b37b0: sub r14, r11
    r14 = v6881;

    // 0x1425b37b3: sub r14, rsi
    r14 = t231;

    // 0x1425b37ba: add r11, qword ptr [rbp - 0x70]
    r11 = v4671;

    // 0x1425b37be: add r11, rsi
    r11 = t232;

    // 0x1425b37c1: add r11, r14
    r11 = v7171;

    // 0x1425b37d5: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3432;

    // 0x1425b37dc: imul rax, rdx
    rax = t233;

    // 0x1425b37ea: imul rsi, rdx
    rsi = t234;

    // 0x1425b37f8: add rdx, rsi
    rdx = t235;

    // 0x1425b37fb: imul rdx, qword ptr [rbp - 0x90]
    rdx = v7214;

    // 0x1425b3803: sub rsi, rdx
    rsi = t236;

    // 0x1425b3810: add rdi, rsi
    rdi = t237;

    // 0x1425b3818: sub rsi, rdi
    rsi = v7226;

    // 0x1425b3825: add r8, rsi
    r8 = t238;

    // 0x1425b3828: imul r8, qword ptr [rbp - 0x68]
    r8 = v7258;

    // 0x1425b382d: sub rsi, r8
    rsi = t239;

    // 0x1425b383a: add r9, rsi
    r9 = t240;

    // 0x1425b383d: imul r9, qword ptr [rbp - 0x28]
    r9 = t241;

    // 0x1425b3842: sub rsi, r9
    rsi = t242;

    // 0x1425b384f: add r10, rsi
    r10 = t243;

    // 0x1425b3857: sub rsi, r10
    rsi = v7292;

    // 0x1425b3864: add r11, rsi
    r11 = t244;

    // 0x1425b386c: add rax, qword ptr [rbp - 0x50]
    rax = t245;

    // 0x1425b3870: add rax, rdx
    rax = t246;

    // 0x1425b3873: add rax, rdi
    rax = v7344;

    // 0x1425b3876: add rax, r8
    rax = t247;

    // 0x1425b3879: add rax, r9
    rax = t248;

    // 0x1425b387c: add rax, r10
    rax = v7368;

    // 0x1425b387f: add rax, r11
    rax = v7376;

    // 0x1425b388c: add rdx, rax
    rdx = t249;

    // 0x1425b388f: add rdx, qword ptr [rbp - 0x10]
    rdx = t250;

    // 0x1425b3893: mov r12, rcx
    r12 = v6964;

    // 0x1425b389d: pop rbp
    rbp = v2057;

    // 0x1404678a0: mov rsp, r12
    rsp = v7410;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6979;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6742;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v6861;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6905;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v7179;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14023c55f: mov ebp, edx
    rbp = t251;

    // 0x14023c561: mov ebx, r8d
    rbx = t252;

    // 0x14023c564: mov rsi, rcx
    rsi = v7438;

    // 0x14023c571: mov rdx, rcx
    rdx = v7438;

    // 0x14023c574: imul rdx, rax
    rdx = t253;

    // 0x14023c578: mov r15, rdx
    r15 = v7620;

    // 0x14023c57b: shr r15, 0x20
    r15 = t254;

    // 0x14023c57f: mov rcx, rdx
    rcx = v7620;

    // 0x14023c582: shr rcx, 0x3c
    rcx = t255;

    // 0x14023c586: shr r15, cl
    r15 = t256;

    // 0x14023c593: xor r15, rdx
    r15 = t257;

    // 0x14023c596: imul r15, rax
    r15 = t258;

    // 0x14023c59a: xor r15, rsi
    r15 = t259;

    // 0x14023c5a7: imul rax, r15
    rax = t260;

    // 0x14023c5b5: xor r14, rsi
    r14 = t261;

    // 0x14023c5b8: xor r14, rax
    r14 = t262;

    // 0x14023c5c5: imul rax, r15
    rax = t263;

    // 0x14023c5d3: xor rdx, rax
    rdx = t264;

    // 0x14023c5d6: imul r12, r15
    r12 = t265;

    // 0x14023c5e1: sub rax, r12
    rax = t266;

    // 0x14023c5e4: mov rcx, r14
    rcx = v7684;

    // 0x14023c5e7: call rax
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t267;
    *(uint8_t*)0x7fff001fee4e = t268;
    *(uint8_t*)0x7fff001fee4d = t269;
    *(uint8_t*)0x7fff001fee4c = t270;
    *(uint8_t*)0x7fff001fee4b = t271;
    *(uint8_t*)0x7fff001fee4a = t272;
    *(uint8_t*)0x7fff001fee49 = t273;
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
    *(uint8_t*)0x7fff001fee77 = t274;
    *(uint8_t*)0x7fff001fee76 = t275;
    *(uint8_t*)0x7fff001fee75 = t276;
    *(uint8_t*)0x7fff001fee74 = t277;
    *(uint8_t*)0x7fff001fee73 = t278;
    *(uint8_t*)0x7fff001fee72 = t279;
    *(uint8_t*)0x7fff001fee71 = t280;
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
    *(uint8_t*)0x7fff001fee97 = t281;
    *(uint8_t*)0x7fff001fee96 = t282;
    *(uint8_t*)0x7fff001fee95 = t283;
    *(uint8_t*)0x7fff001fee94 = t284;
    *(uint8_t*)0x7fff001fee93 = t285;
    *(uint8_t*)0x7fff001fee92 = t286;
    *(uint8_t*)0x7fff001fee91 = t287;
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
    *(uint8_t*)0x7fff001feecf = t288;
    *(uint8_t*)0x7fff001feece = t289;
    *(uint8_t*)0x7fff001feecd = t290;
    *(uint8_t*)0x7fff001feecc = t291;
    *(uint8_t*)0x7fff001feecb = t292;
    *(uint8_t*)0x7fff001feeca = t293;
    *(uint8_t*)0x7fff001feec9 = t294;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t295;
    *(uint8_t*)0x7fff001fee26 = t296;
    *(uint8_t*)0x7fff001fee25 = t297;
    *(uint8_t*)0x7fff001fee24 = t298;
    *(uint8_t*)0x7fff001fee23 = t299;
    *(uint8_t*)0x7fff001fee22 = t300;
    *(uint8_t*)0x7fff001fee21 = t301;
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
    *(uint8_t*)0x7fff001fef2f = t302;
    *(uint8_t*)0x7fff001fef2e = t303;
    *(uint8_t*)0x7fff001fef2d = t304;
    *(uint8_t*)0x7fff001fef2c = t305;
    *(uint8_t*)0x7fff001fef2b = t306;
    *(uint8_t*)0x7fff001fef2a = t307;
    *(uint8_t*)0x7fff001fef29 = t308;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t309;
    *(uint8_t*)0x7fff001fef3e = t310;
    *(uint8_t*)0x7fff001fef3d = t311;
    *(uint8_t*)0x7fff001fef3c = t312;
    *(uint8_t*)0x7fff001fef3b = t313;
    *(uint8_t*)0x7fff001fef3a = t314;
    *(uint8_t*)0x7fff001fef39 = t315;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t316;
    *(uint8_t*)0x7fff001fef46 = t317;
    *(uint8_t*)0x7fff001fef45 = t318;
    *(uint8_t*)0x7fff001fef44 = t319;
    *(uint8_t*)0x7fff001fef43 = t320;
    *(uint8_t*)0x7fff001fef42 = t321;
    *(uint8_t*)0x7fff001fef41 = t322;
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
    *(uint8_t*)0x7fff001fef67 = t323;
    *(uint8_t*)0x7fff001fef66 = t324;
    *(uint8_t*)0x7fff001fef65 = t325;
    *(uint8_t*)0x7fff001fef64 = t326;
    *(uint8_t*)0x7fff001fef63 = t327;
    *(uint8_t*)0x7fff001fef62 = t328;
    *(uint8_t*)0x7fff001fef61 = t329;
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
    *(uint8_t*)0x7fff001fef97 = t330;
    *(uint8_t*)0x7fff001fef96 = t331;
    *(uint8_t*)0x7fff001fef95 = t332;
    *(uint8_t*)0x7fff001fef94 = t333;
    *(uint8_t*)0x7fff001fef93 = t334;
    *(uint8_t*)0x7fff001fef92 = t335;
    *(uint8_t*)0x7fff001fef91 = t336;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t337;
    *(uint8_t*)0x7fff001fef9e = t338;
    *(uint8_t*)0x7fff001fef9d = t339;
    *(uint8_t*)0x7fff001fef9c = t340;
    *(uint8_t*)0x7fff001fef9b = t341;
    *(uint8_t*)0x7fff001fef9a = t342;
    *(uint8_t*)0x7fff001fef99 = t343;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t344;
    *(uint8_t*)0x7fff001fefb6 = t345;
    *(uint8_t*)0x7fff001fefb5 = t346;
    *(uint8_t*)0x7fff001fefb4 = t347;
    *(uint8_t*)0x7fff001fefb3 = t348;
    *(uint8_t*)0x7fff001fefb2 = t349;
    *(uint8_t*)0x7fff001fefb1 = t350;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140487c92: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a8f4f3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a8f504: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425b2965: push rbp
    *(uint8_t*)0x7fff001fee37 = t323;
    *(uint8_t*)0x7fff001fee36 = t324;
    *(uint8_t*)0x7fff001fee35 = t325;
    *(uint8_t*)0x7fff001fee34 = t326;
    *(uint8_t*)0x7fff001fee33 = t327;
    *(uint8_t*)0x7fff001fee32 = t328;
    *(uint8_t*)0x7fff001fee31 = t329;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425b299a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2f458688beded37b;

    // 0x1425b299d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1425b29ad: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2f458688beded37c;

    // 0x1425b29b3: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2838;

    // 0x1425b29c3: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5ddc2ecdc77a7046;

    // 0x1425b29ca: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2868;

    // 0x1425b29d8: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5ddc2ecdc77a7045;

    // 0x1425b29de: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1425b29e6: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2904;

    // 0x1425b29f7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xfd;
    *(uint8_t*)0x7fff001fedf3 = 0xc0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xaf;
    *(uint64_t*)0x7fff001fedf0 = v2919;

    // 0x1425b29fe: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1425b2a23: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb7fb9b1e6d371534;

    // 0x1425b2a5b: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2796;

    // 0x1425b2b53: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x4a;
    *(uint8_t*)0x7fff001fedee = 0xf4;
    *(uint8_t*)0x7fff001feded = 0x5a;
    *(uint8_t*)0x7fff001fedec = 0x9e;
    *(uint8_t*)0x7fff001fedeb = 0x15;
    *(uint8_t*)0x7fff001fedea = 0x21;
    *(uint8_t*)0x7fff001fede9 = 0x68;
    *(uint64_t*)0x7fff001fede8 = v3325;

    // 0x1425b2b99: cmp rbx, rcx
    *(bytes<0>*)<sym> = t351;

    // 0x1425b2ba4: and ecx, edi
    *(bytes<0>*)<sym> = t352;

    // 0x1425b2ba9: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t353;
    *(uint8_t*)0x7fff001fedae = t354;
    *(uint8_t*)0x7fff001fedad = t355;
    *(uint8_t*)0x7fff001fedac = t356;
    *(uint8_t*)0x7fff001fedab = t357;
    *(uint8_t*)0x7fff001fedaa = t358;
    *(uint8_t*)0x7fff001feda9 = t359;
    *(uint64_t*)0x7fff001feda8 = v3432;

    // 0x1425b2c69: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3647;

    // 0x1425b2c95: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3452;

    // 0x1425b2ccd: cmp r15, r8
    *(bytes<0>*)<sym> = 0xf2edcf5236e0c4f3;

    // 0x1425b2ce3: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3782;

    // 0x1425b2d55: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t360;
    *(uint8_t*)0x7fff001fedde = t361;
    *(uint8_t*)0x7fff001feddd = t362;
    *(uint8_t*)0x7fff001feddc = t363;
    *(uint8_t*)0x7fff001feddb = t364;
    *(uint8_t*)0x7fff001fedda = t365;
    *(uint8_t*)0x7fff001fedd9 = t366;
    *(uint64_t*)0x7fff001fedd8 = v3928;

    // 0x1425b2d9f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t367;
    *(uint8_t*)0x7fff001fed3e = t368;
    *(uint8_t*)0x7fff001fed3d = t369;
    *(uint8_t*)0x7fff001fed3c = t370;
    *(uint8_t*)0x7fff001fed3b = t371;
    *(uint8_t*)0x7fff001fed3a = t372;
    *(uint8_t*)0x7fff001fed39 = t373;
    *(uint64_t*)0x7fff001fed38 = v4020;

    // 0x1425b2db0: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t374;
    *(uint8_t*)0x7fff001fed8e = t375;
    *(uint8_t*)0x7fff001fed8d = t376;
    *(uint8_t*)0x7fff001fed8c = t377;
    *(uint8_t*)0x7fff001fed8b = t378;
    *(uint8_t*)0x7fff001fed8a = t379;
    *(uint8_t*)0x7fff001fed89 = t380;
    *(uint64_t*)0x7fff001fed88 = v3043;

    // 0x1425b2e0e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t381;
    *(uint8_t*)0x7fff001fed46 = t382;
    *(uint8_t*)0x7fff001fed45 = t383;
    *(uint8_t*)0x7fff001fed44 = t384;
    *(uint8_t*)0x7fff001fed43 = t385;
    *(uint8_t*)0x7fff001fed42 = t386;
    *(uint8_t*)0x7fff001fed41 = t387;
    *(uint64_t*)0x7fff001fed40 = v4149;

    // 0x1425b2e2f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t388;
    *(uint8_t*)0x7fff001fed4e = t389;
    *(uint8_t*)0x7fff001fed4d = t390;
    *(uint8_t*)0x7fff001fed4c = t391;
    *(uint8_t*)0x7fff001fed4b = t392;
    *(uint8_t*)0x7fff001fed4a = t393;
    *(uint8_t*)0x7fff001fed49 = t394;
    *(uint64_t*)0x7fff001fed48 = v4189;

    // 0x1425b2e4c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4228;

    // 0x1425b2e54: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t395;
    *(uint8_t*)0x7fff001fee1e = t396;
    *(uint8_t*)0x7fff001fee1d = t397;
    *(uint8_t*)0x7fff001fee1c = t398;
    *(uint8_t*)0x7fff001fee1b = t399;
    *(uint8_t*)0x7fff001fee1a = t400;
    *(uint8_t*)0x7fff001fee19 = t401;
    *(uint64_t*)0x7fff001fee18 = v4241;

    // 0x1425b2e6c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t402;
    *(uint8_t*)0x7fff001fed7e = t403;
    *(uint8_t*)0x7fff001fed7d = t404;
    *(uint8_t*)0x7fff001fed7c = t405;
    *(uint8_t*)0x7fff001fed7b = t406;
    *(uint8_t*)0x7fff001fed7a = t407;
    *(uint8_t*)0x7fff001fed79 = t408;
    *(uint64_t*)0x7fff001fed78 = v4281;

    // 0x1425b2e78: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t409;
    *(uint8_t*)0x7fff001fed76 = t410;
    *(uint8_t*)0x7fff001fed75 = t411;
    *(uint8_t*)0x7fff001fed74 = t412;
    *(uint8_t*)0x7fff001fed73 = t413;
    *(uint8_t*)0x7fff001fed72 = t414;
    *(uint8_t*)0x7fff001fed71 = t415;
    *(uint64_t*)0x7fff001fed70 = v4294;

    // 0x1425b2e8f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t416;
    *(uint8_t*)0x7fff001fed66 = t417;
    *(uint8_t*)0x7fff001fed65 = t418;
    *(uint8_t*)0x7fff001fed64 = t419;
    *(uint8_t*)0x7fff001fed63 = t420;
    *(uint8_t*)0x7fff001fed62 = t421;
    *(uint8_t*)0x7fff001fed61 = t422;
    *(uint64_t*)0x7fff001fed60 = v4309;

    // 0x1425b2eae: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4326;

    // 0x1425b2ebd: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4339;

    // 0x1425b2ec8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4352;

    // 0x1425b2ed4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t423;
    *(uint8_t*)0x7fff001fedb6 = t424;
    *(uint8_t*)0x7fff001fedb5 = t425;
    *(uint8_t*)0x7fff001fedb4 = t426;
    *(uint8_t*)0x7fff001fedb3 = t427;
    *(uint8_t*)0x7fff001fedb2 = t428;
    *(uint8_t*)0x7fff001fedb1 = t429;
    *(uint64_t*)0x7fff001fedb0 = v4365;

    // 0x1425b2ee6: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4380;

    // 0x1425b2eee: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4393;

    // 0x1425b2f61: mov qword ptr [rax + rsi], rdi
    *(uint8_t*)0x7fff001fed27 = t430;
    *(uint8_t*)0x7fff001fed26 = t431;
    *(uint8_t*)0x7fff001fed25 = t432;
    *(uint8_t*)0x7fff001fed24 = t433;
    *(uint8_t*)0x7fff001fed23 = t434;
    *(uint8_t*)0x7fff001fed22 = t435;
    *(uint8_t*)0x7fff001fed21 = t436;
    *(uint64_t*)0x7fff001fed20 = v4322;

    // 0x1425b2fd7: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xf2;
    *(uint8_t*)0x7fff001fed6e = 0xa4;
    *(uint8_t*)0x7fff001fed6d = 0xea;
    *(uint8_t*)0x7fff001fed6c = 0xf7;
    *(uint8_t*)0x7fff001fed6b = 0x11;
    *(uint8_t*)0x7fff001fed6a = 0x7a;
    *(uint8_t*)0x7fff001fed69 = 0x51;
    *(uint64_t*)0x7fff001fed68 = v4646;

    // 0x1425b2fef: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xbf;
    *(uint8_t*)0x7fff001fedc6 = 0x13;
    *(uint8_t*)0x7fff001fedc5 = 0xf6;
    *(uint8_t*)0x7fff001fedc4 = 0x31;
    *(uint8_t*)0x7fff001fedc3 = 0xae;
    *(uint8_t*)0x7fff001fedc2 = 0xec;
    *(uint8_t*)0x7fff001fedc1 = 0x43;
    *(uint64_t*)0x7fff001fedc0 = v4671;

    // 0x1425b3000: mov qword ptr [rax + rsi], rdi
    *(uint64_t*)0x7fff001fed20 = v4690;

    // 0x1425b305f: mov qword ptr [rax + rsi], rdi
    *(uint8_t*)0x7fff001fed27 = 0xbf;
    *(uint8_t*)0x7fff001fed26 = 0x13;
    *(uint8_t*)0x7fff001fed25 = 0xf6;
    *(uint8_t*)0x7fff001fed24 = 0x31;
    *(uint64_t*)0x7fff001fed20 = v4690;

    // 0x1425b30df: mov dword ptr [rdx + rsi], eax
    *(uint8_t*)0x7fff001fed23 = 0x8f;
    *(uint8_t*)0x7fff001fed22 = 0xf;
    *(uint8_t*)0x7fff001fed21 = 0x64;
    *(uint32_t*)0x7fff001fed20 = 0x8f0f6456;

    // 0x1425b3131: movdqu xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x1403356d7 = 0x0;
    *(uint8_t*)0x1403356d6 = 0x0;
    *(uint8_t*)0x1403356d5 = 0x0;
    *(uint8_t*)0x1403356d4 = 0x0;
    *(uint8_t*)0x1403356d3 = 0x0;
    *(uint8_t*)0x1403356d2 = 0x0;
    *(uint8_t*)0x1403356d1 = 0x0;
    *(uint8_t*)0x1403356d0 = 0x0;
    *(uint8_t*)0x1403356cf = 0x0;
    *(uint8_t*)0x1403356ce = 0x0;
    *(uint8_t*)0x1403356cd = 0x0;
    *(uint8_t*)0x1403356cc = 0x0;
    *(uint8_t*)0x1403356cb = 0x0;
    *(uint8_t*)0x1403356ca = 0x0;
    *(uint8_t*)0x1403356c9 = 0x0;
    *(uint128_t*)0x1403356c8 = 0x0;

    // 0x1425b320b: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2990;

    // 0x1425b326a: and r10d, ecx
    *(bytes<0>*)<sym> = t437;

    // 0x1425b326d: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t438;
    *(uint8_t*)0x7fff001fee0e = t439;
    *(uint8_t*)0x7fff001fee0d = t440;
    *(uint8_t*)0x7fff001fee0c = t441;
    *(uint8_t*)0x7fff001fee0b = t442;
    *(uint8_t*)0x7fff001fee0a = t443;
    *(uint8_t*)0x7fff001fee09 = t444;
    *(uint64_t*)0x7fff001fee08 = v5401;

    // 0x1425b32b3: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t445;
    *(uint8_t*)0x7fff001fee26 = t446;
    *(uint8_t*)0x7fff001fee25 = t447;
    *(uint8_t*)0x7fff001fee24 = t448;
    *(uint8_t*)0x7fff001fee23 = t449;
    *(uint8_t*)0x7fff001fee22 = t450;
    *(uint8_t*)0x7fff001fee21 = t451;
    *(uint64_t*)0x7fff001fee20 = v5496;

    // 0x1425b32be: add qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t452;
    *(uint8_t*)0x7fff001fedfe = t453;
    *(uint8_t*)0x7fff001fedfd = t454;
    *(uint8_t*)0x7fff001fedfc = t455;
    *(uint8_t*)0x7fff001fedfb = t456;
    *(uint8_t*)0x7fff001fedfa = t457;
    *(uint8_t*)0x7fff001fedf9 = t458;
    *(uint64_t*)0x7fff001fedf8 = t156;

    // 0x1425b33c3: add qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t459;
    *(uint8_t*)0x7fff001fedb6 = t460;
    *(uint8_t*)0x7fff001fedb5 = t461;
    *(uint8_t*)0x7fff001fedb4 = t462;
    *(uint8_t*)0x7fff001fedb3 = t463;
    *(uint8_t*)0x7fff001fedb2 = t464;
    *(uint8_t*)0x7fff001fedb1 = t465;
    *(uint64_t*)0x7fff001fedb0 = t466;

    // 0x1425b33e3: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5860;

    // 0x1425b3421: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0xc5;
    *(uint64_t*)0x7fff001ff008 = v5488;

    // 0x1425b344e: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6004;

    // 0x1425b346a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t467;
    *(uint8_t*)0x7fff001fee26 = t468;
    *(uint8_t*)0x7fff001fee25 = t469;
    *(uint8_t*)0x7fff001fee24 = t470;
    *(uint8_t*)0x7fff001fee23 = t471;
    *(uint8_t*)0x7fff001fee22 = t472;
    *(uint8_t*)0x7fff001fee21 = t473;
    *(uint64_t*)0x7fff001fee20 = v6044;

    // 0x1425b34b2: and r9d, 0x1653b73
    *(bytes<0>*)<sym> = t474;

    // 0x1425b34b9: cmp rsi, r8
    *(bytes<0>*)<sym> = t475;

    // 0x1425b34bc: adc eax, 0
    *(bytes<0>*)<sym> = t476;

    // 0x1425b34c2: cmp rsi, rdx
    *(bytes<0>*)<sym> = t477;

    // 0x1425b34c5: sbb eax, r9d
    *(bytes<0>*)<sym> = t478;

    // 0x1425b34c8: add eax, 0x1b29db9
    *(bytes<0>*)<sym> = t479;

    // 0x1425b34f6: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t480;
    *(uint8_t*)0x7fff001fee06 = t481;
    *(uint8_t*)0x7fff001fee05 = t482;
    *(uint8_t*)0x7fff001fee04 = t483;
    *(uint8_t*)0x7fff001fee03 = t484;
    *(uint8_t*)0x7fff001fee02 = t485;
    *(uint8_t*)0x7fff001fee01 = t486;
    *(uint64_t*)0x7fff001fee00 = v6236;

    // 0x1425b3557: and ecx, 0x8e85493
    *(bytes<0>*)<sym> = t487;

    // 0x1425b355d: cmp r11, r9
    *(bytes<0>*)<sym> = t488;

    // 0x1425b3560: adc r12d, 0
    *(bytes<0>*)<sym> = t489;

    // 0x1425b3567: cmp r11, rsi
    *(bytes<0>*)<sym> = t490;

    // 0x1425b356a: sbb r12d, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x1425b356d: add r12d, 0xc742a49
    *(bytes<0>*)<sym> = t492;

    // 0x1425b3596: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t493;
    *(uint8_t*)0x7fff001fedfe = t494;
    *(uint8_t*)0x7fff001fedfd = t495;
    *(uint8_t*)0x7fff001fedfc = t496;
    *(uint8_t*)0x7fff001fedfb = t497;
    *(uint8_t*)0x7fff001fedfa = t498;
    *(uint8_t*)0x7fff001fedf9 = t499;
    *(uint64_t*)0x7fff001fedf8 = v6316;

    // 0x1425b35af: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t500;
    *(uint8_t*)0x7fff001fee06 = t501;
    *(uint8_t*)0x7fff001fee05 = t502;
    *(uint8_t*)0x7fff001fee04 = t503;
    *(uint8_t*)0x7fff001fee03 = t504;
    *(uint8_t*)0x7fff001fee02 = t505;
    *(uint8_t*)0x7fff001fee01 = t506;
    *(uint64_t*)0x7fff001fee00 = v6509;

    // 0x1425b362a: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0xa5;
    *(uint8_t*)0x7fff001fed9e = 0xa5;
    *(uint8_t*)0x7fff001fed9d = 0x68;
    *(uint8_t*)0x7fff001fed9c = 0x7d;
    *(uint8_t*)0x7fff001fed9b = 0xbf;
    *(uint8_t*)0x7fff001fed9a = 0x8f;
    *(uint8_t*)0x7fff001fed99 = 0xe1;
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x1425b3734: mov qword ptr [rcx], r8
    *(uint8_t*)0x7fff001fee47 = t507;
    *(uint8_t*)0x7fff001fee46 = t508;
    *(uint8_t*)0x7fff001fee45 = t509;
    *(uint8_t*)0x7fff001fee44 = t510;
    *(uint8_t*)0x7fff001fee43 = t511;
    *(uint8_t*)0x7fff001fee42 = t512;
    *(uint8_t*)0x7fff001fee41 = t513;
    *(uint64_t*)0x7fff001fee40 = v6966;

    // 0x1425b373b: mov qword ptr [rcx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t514;
    *(uint8_t*)0x7fff001fee4e = t515;
    *(uint8_t*)0x7fff001fee4d = t516;
    *(uint8_t*)0x7fff001fee4c = t517;
    *(uint8_t*)0x7fff001fee4b = t518;
    *(uint8_t*)0x7fff001fee4a = t519;
    *(uint8_t*)0x7fff001fee49 = t520;
    *(uint64_t*)0x7fff001fee48 = v6979;

    // 0x1425b373f: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t521;
    *(uint8_t*)0x7fff001fee76 = t522;
    *(uint8_t*)0x7fff001fee75 = t523;
    *(uint8_t*)0x7fff001fee74 = t524;
    *(uint8_t*)0x7fff001fee73 = t525;
    *(uint8_t*)0x7fff001fee72 = t526;
    *(uint8_t*)0x7fff001fee71 = t527;
    *(uint64_t*)0x7fff001fee70 = v6742;

    // 0x1425b3743: mov qword ptr [rcx + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t528;
    *(uint8_t*)0x7fff001fef2e = t529;
    *(uint8_t*)0x7fff001fef2d = t530;
    *(uint8_t*)0x7fff001fef2c = t531;
    *(uint8_t*)0x7fff001fef2b = t532;
    *(uint8_t*)0x7fff001fef2a = t533;
    *(uint8_t*)0x7fff001fef29 = t534;
    *(uint64_t*)0x7fff001fef28 = v6861;

    // 0x1425b3754: movzx esi, sil
    *(bytes<0>*)<sym> = t535;
    *(bytes<0>*)<sym> = t536;

    // 0x1425b376c: mov qword ptr [rcx + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t537;
    *(uint8_t*)0x7fff001fef36 = t538;
    *(uint8_t*)0x7fff001fef35 = t539;
    *(uint8_t*)0x7fff001fef34 = t540;
    *(uint8_t*)0x7fff001fef33 = t541;
    *(uint8_t*)0x7fff001fef32 = t542;
    *(uint8_t*)0x7fff001fef31 = t543;
    *(uint64_t*)0x7fff001fef30 = v6905;

    // 0x1425b3773: mov qword ptr [rcx + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7051;

    // 0x1425b377a: mov qword ptr [rcx + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7059;

    // 0x1425b37c4: mov qword ptr [rcx + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t544;
    *(uint8_t*)0x7fff001fefb6 = t545;
    *(uint8_t*)0x7fff001fefb5 = t546;
    *(uint8_t*)0x7fff001fefb4 = t547;
    *(uint8_t*)0x7fff001fefb3 = t548;
    *(uint8_t*)0x7fff001fefb2 = t549;
    *(uint8_t*)0x7fff001fefb1 = t550;
    *(uint64_t*)0x7fff001fefb0 = v7179;

    // 0x1404678a3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x78;
    *(uint64_t*)0x7fff001fee38 = 0x1404678a8;

    // 0x1404678b0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x78;
    *(uint64_t*)0x7fff001feff8 = 0x1404678b4;

    // 0x14023c551: push r15
    *(uint8_t*)0x7fff001feff7 = t551;
    *(uint8_t*)0x7fff001feff6 = t552;
    *(uint8_t*)0x7fff001feff5 = t553;
    *(uint8_t*)0x7fff001feff4 = t554;
    *(uint8_t*)0x7fff001feff3 = t555;
    *(uint8_t*)0x7fff001feff2 = t556;
    *(uint8_t*)0x7fff001feff1 = t557;
    *(uint64_t*)0x7fff001feff0 = v7474;

    // 0x14023c553: push r14
    *(uint8_t*)0x7fff001fefef = t558;
    *(uint8_t*)0x7fff001fefee = t559;
    *(uint8_t*)0x7fff001fefed = t560;
    *(uint8_t*)0x7fff001fefec = t561;
    *(uint8_t*)0x7fff001fefeb = t562;
    *(uint8_t*)0x7fff001fefea = t563;
    *(uint8_t*)0x7fff001fefe9 = t564;
    *(uint64_t*)0x7fff001fefe8 = v7450;

    // 0x14023c555: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7448;

    // 0x14023c557: push rsi
    *(uint8_t*)0x7fff001fefdf = t565;
    *(uint8_t*)0x7fff001fefde = t566;
    *(uint8_t*)0x7fff001fefdd = t567;
    *(uint8_t*)0x7fff001fefdc = t568;
    *(uint8_t*)0x7fff001fefdb = t569;
    *(uint8_t*)0x7fff001fefda = t570;
    *(uint8_t*)0x7fff001fefd9 = t571;
    *(uint64_t*)0x7fff001fefd8 = v7458;

    // 0x14023c558: push rdi
    *(uint8_t*)0x7fff001fefd7 = t572;
    *(uint8_t*)0x7fff001fefd6 = t573;
    *(uint8_t*)0x7fff001fefd5 = t574;
    *(uint8_t*)0x7fff001fefd4 = t575;
    *(uint8_t*)0x7fff001fefd3 = t576;
    *(uint8_t*)0x7fff001fefd2 = t577;
    *(uint8_t*)0x7fff001fefd1 = t578;
    *(uint64_t*)0x7fff001fefd0 = v7490;

    // 0x14023c559: push rbp
    *(uint8_t*)0x7fff001fefcf = t579;
    *(uint8_t*)0x7fff001fefce = t580;
    *(uint8_t*)0x7fff001fefcd = t581;
    *(uint8_t*)0x7fff001fefcc = t582;
    *(uint8_t*)0x7fff001fefcb = t583;
    *(uint8_t*)0x7fff001fefca = t584;
    *(uint8_t*)0x7fff001fefc9 = t585;
    *(uint64_t*)0x7fff001fefc8 = v7480;

    // 0x14023c55a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t586;
    *(uint8_t*)0x7fff001fefc6 = t587;
    *(uint8_t*)0x7fff001fefc5 = t588;
    *(uint8_t*)0x7fff001fefc4 = t589;
    *(uint8_t*)0x7fff001fefc3 = t590;
    *(uint8_t*)0x7fff001fefc2 = t591;
    *(uint8_t*)0x7fff001fefc1 = t592;
    *(uint64_t*)0x7fff001fefc0 = v7488;

    // 0x14023c55f: mov ebp, edx
    *(bytes<0>*)<sym> = t593;

    // 0x14023c561: mov ebx, r8d
    *(bytes<0>*)<sym> = t594;

    // 0x14023c5e7: call rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x23;
    *(uint8_t*)0x7fff001fef99 = 0xc5;
    *(uint64_t*)0x7fff001fef98 = 0x14023c5e9;

    // 0x65fceb6475a761b6: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t595;
    *(uint8_t*)0x65fceb6475a761b6 = t595;

    // 0x65fceb6475a761b8: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t596;
    *(uint8_t*)0x65fceb6475a761b6 = t596;

    // 0x65fceb6475a761ba: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t597;
    *(uint8_t*)0x65fceb6475a761b6 = t597;

    // 0x65fceb6475a761bc: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t598;
    *(uint8_t*)0x65fceb6475a761b6 = t598;

    // 0x65fceb6475a761be: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t599;
    *(uint8_t*)0x65fceb6475a761b6 = t599;

    // 0x65fceb6475a761c0: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t600;
    *(uint8_t*)0x65fceb6475a761b6 = t600;

    // 0x65fceb6475a761c2: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t601;
    *(uint8_t*)0x65fceb6475a761b6 = t601;

    // 0x65fceb6475a761c4: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t602;
    *(uint8_t*)0x65fceb6475a761b6 = t602;

    // 0x65fceb6475a761c6: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t603;
    *(uint8_t*)0x65fceb6475a761b6 = t603;

    // 0x65fceb6475a761c8: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t604;
    *(uint8_t*)0x65fceb6475a761b6 = t604;

    // 0x65fceb6475a761ca: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t605;
    *(uint8_t*)0x65fceb6475a761b6 = t605;

    // 0x65fceb6475a761cc: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t606;
    *(uint8_t*)0x65fceb6475a761b6 = t606;

    // 0x65fceb6475a761ce: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t607;
    *(uint8_t*)0x65fceb6475a761b6 = t607;

    // 0x65fceb6475a761d0: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t608;
    *(uint8_t*)0x65fceb6475a761b6 = t608;

    // 0x65fceb6475a761d2: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t609;
    *(uint8_t*)0x65fceb6475a761b6 = t609;

    // 0x65fceb6475a761d4: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t610;
    *(uint8_t*)0x65fceb6475a761b6 = t610;

    // 0x65fceb6475a761d6: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t611;
    *(uint8_t*)0x65fceb6475a761b6 = t611;

    // 0x65fceb6475a761d8: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t612;
    *(uint8_t*)0x65fceb6475a761b6 = t612;

    // 0x65fceb6475a761da: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t613;
    *(uint8_t*)0x65fceb6475a761b6 = t613;

    // 0x65fceb6475a761dc: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t614;
    *(uint8_t*)0x65fceb6475a761b6 = t614;

    // 0x65fceb6475a761de: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t615;
    *(uint8_t*)0x65fceb6475a761b6 = t615;

    // 0x65fceb6475a761e0: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t616;
    *(uint8_t*)0x65fceb6475a761b6 = t616;

    // 0x65fceb6475a761e2: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t617;
    *(uint8_t*)0x65fceb6475a761b6 = t617;

    // 0x65fceb6475a761e4: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t618;
    *(uint8_t*)0x65fceb6475a761b6 = t618;

    // 0x65fceb6475a761e6: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t619;
    *(uint8_t*)0x65fceb6475a761b6 = t619;

    // 0x65fceb6475a761e8: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t620;
    *(uint8_t*)0x65fceb6475a761b6 = t620;

    // 0x65fceb6475a761ea: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t621;
    *(uint8_t*)0x65fceb6475a761b6 = t621;

    // 0x65fceb6475a761ec: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t622;
    *(uint8_t*)0x65fceb6475a761b6 = t622;

    // 0x65fceb6475a761ee: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t623;
    *(uint8_t*)0x65fceb6475a761b6 = t623;

    // 0x65fceb6475a761f0: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t624;
    *(uint8_t*)0x65fceb6475a761b6 = t624;

    // 0x65fceb6475a761f2: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t625;
    *(uint8_t*)0x65fceb6475a761b6 = t625;

    // 0x65fceb6475a761f4: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t626;
    *(uint8_t*)0x65fceb6475a761b6 = t626;

    // 0x65fceb6475a761f6: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t627;
    *(uint8_t*)0x65fceb6475a761b6 = t627;

    // 0x65fceb6475a761f8: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t628;
    *(uint8_t*)0x65fceb6475a761b6 = t628;

    // 0x65fceb6475a761fa: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t629;
    *(uint8_t*)0x65fceb6475a761b6 = t629;

    // 0x65fceb6475a761fc: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t630;
    *(uint8_t*)0x65fceb6475a761b6 = t630;

    // 0x65fceb6475a761fe: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t631;
    *(uint8_t*)0x65fceb6475a761b6 = t631;

    // 0x65fceb6475a76200: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t632;
    *(uint8_t*)0x65fceb6475a761b6 = t632;

    // 0x65fceb6475a76202: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t633;
    *(uint8_t*)0x65fceb6475a761b6 = t633;

    // 0x65fceb6475a76204: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t634;
    *(uint8_t*)0x65fceb6475a761b6 = t634;

    // 0x65fceb6475a76206: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t635;
    *(uint8_t*)0x65fceb6475a761b6 = t635;

    // 0x65fceb6475a76208: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t636;
    *(uint8_t*)0x65fceb6475a761b6 = t636;

    // 0x65fceb6475a7620a: add byte ptr [rax], al
    *(uint8_t*)0x65fceb6475a761b6 = t637;
    *(uint8_t*)0x65fceb6475a761b6 = t637;
```
