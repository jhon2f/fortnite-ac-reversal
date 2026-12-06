# Devirtualized pseudocode — chain driver_1404267e1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404267e1` |
| seed | `0x9fab0c9820858098` |
| insns_emulated | `3593` |
| expected_insns | `901` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048c45` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 913 |
| raw mem_writes | 6318 |
| stmts after lifting | 2167 |
| constant-only writes before fold | 1199 |
| constant-only writes after fold  | 1199 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 615 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048c47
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
  t100 = (v5154 + v5146)
  t101 = (v5541 ^ v5537)
  t102 = (v5543 * v5537)
  t103 = (v5554 >> 0x3c)
  t104 = (v5563 >> 0x20)
  t105 = (v5565 >> (zext<64>(extract<7:0>(v5556)) & 0x3f))
  t106 = (v5579 - v5512)
  t107 = (v5572 ^ v5550)
  t108 = (v5589 * v5537)
  t109 = (v5602 ^ v5600)
  t110 = (v5604 * v5600)
  t111 = (v5615 >> 0x3c)
  t112 = (v5624 >> 0x20)
  t113 = (v5626 >> (zext<64>(extract<7:0>(v5617)) & 0x3f))
  t114 = (v5633 ^ v5611)
  t115 = (v5640 * v5600)
  t116 = (v5647 ^ v5596)
  t117 = (v5660 ^ v5658)
  t118 = (v5662 * v5658)
  t119 = (v5673 >> 0x3c)
  t120 = (v5682 >> 0x20)
  t121 = (v5684 >> (zext<64>(extract<7:0>(v5675)) & 0x3f))
  t122 = (v5698 ^ v5651)
  t123 = (v5691 ^ v5669)
  t124 = (v5707 * v5658)
  t125 = (v5714 ^ v5596)
  t126 = (v5725 ^ v5718)
  t127 = (v5727 | v5700)
  t128 = (v5743 ^ v5741)
  t129 = (v5745 * v5741)
  t130 = (v5756 >> 0x3c)
  t131 = (v5765 >> 0x20)
  t132 = (v5767 >> (zext<64>(extract<7:0>(v5758)) & 0x3f))
  t133 = (v5774 ^ v5752)
  t134 = (v5781 * v5741)
  t135 = (v5788 ^ v5596)
  t136 = (v5799 ^ v5792)
  t137 = (v5801 | v5734)
  t138 = concat(0x0, ((v5888 == 1) ? 0x1 : 0x0))
  t139 = (v5076 ^ v5892)
  t140 = (v5894 * v5892)
  t141 = (v5905 >> 0x3c)
  t142 = (v5914 >> 0x20)
  t143 = (v5916 >> (zext<64>(extract<7:0>(v5907)) & 0x3f))
  t144 = (v5923 ^ v5901)
  t145 = (v5943 * v5892)
  t146 = (v5950 ^ v5596)
  t147 = (v5954 - v3928)
  t148 = (v5993 + v5985)
  t149 = (v4352 + v5512)
  t150 = (v6029 + v6021)
  t151 = (v6062 & v5539)
  t152 = (v6066 + v6066)
  t153 = (v6081 + v5539)
  t154 = (v6083 - v6073)
  t155 = (v6103 & v6101)
  t156 = (v6091 & v6101)
  t157 = (v6119 >> 0x27)
  t158 = (v5539 >> 0x26)
  t159 = zext<?>(v6135)
  t160 = zext<?>(v6151)
  t161 = (v6093 & v6101)
  t162 = zext<?>(v6175)
  t163 = zext<?>(v6184)
  t164 = (v6185 << 0x27)
  t165 = (v6193 | v6160)
  t166 = (v6207 - v6200)
  t167 = (v6217 * v3432)
  t168 = (v6200 + v6221)
  t169 = -(v6225)
  t170 = (v6221 + v6254)
  t171 = (v6219 - v6258)
  t172 = (v6274 & v6064)
  t173 = (v6276 + v6276)
  t174 = (v6064 + v6291)
  t175 = (v6293 - v6283)
  t176 = (v6295 & v6322)
  t177 = (v6331 >> 0x24)
  t178 = (v6064 >> 0x23)
  t179 = zext<?>(v6347)
  t180 = zext<?>(v6363)
  t181 = (v6297 & v6322)
  t182 = zext<?>(v6387)
  t183 = zext<?>(v6396)
  t184 = (v6397 << 0x24)
  t185 = (v6372 - v6225)
  t186 = (v6412 + v6405)
  t187 = (v6420 - v6254)
  t188 = (v6436 + v6225)
  t189 = (v6454 - v6436)
  t190 = (v6531 + v6539)
  t191 = (v6539 & 0xffffffffffffff00)
  t192 = (v6543 + v6531)
  t193 = (v6550 - v6560)
  t194 = (v6584 + v6592)
  t195 = (v6541 - v6560)
  t196 = concat(extract<63:8>(v6508), 0xae)
  t197 = (v6758 - v6751)
  t198 = (v6768 + v6760)
  t199 = (v6938 | v4149)
  t200 = concat(extract<63:8>(v6508), 0xaf)
  t201 = (v6940 | v4020)
  t202 = concat(0x1401684, ((v6961 == 0) ? 0x1 : 0x0))
  t203 = concat(0x1401684, (((v6961 == 0) ? 0x1 : 0x0) | 0x1))
  t204 = concat(0x1401684, ((((v6961 == 0) ? 0x1 : 0x0) | 0x1) & 0xaf))
  t205 = zext<?>(v7030)
  t206 = (v7197 * v7199)
  t207 = (v7205 * v7199)
  t208 = (v7211 + v7207)
  t209 = (v7207 - v7221)
  t210 = (v7233 + v7225)
  t211 = (v7255 + v7247)
  t212 = (v7277 + v7269)
  t213 = (v7299 + v7291)
  t214 = (v7321 + v7313)
  t215 = (v7201 + v2792)
  t216 = (v7335 + v7221)
  t217 = (v7391 + v7383)
  t218 = (v7393 + v6043)
  t219 = (v7646 * v7644)
  t220 = (v7652 >> 0x20)
  t221 = (v7661 >> 0x3c)
  t222 = (v7654 >> (zext<64>(extract<7:0>(v7663)) & 0x3f))
  t223 = (v7670 ^ v7648)
  t224 = (v7677 * v7644)
  t225 = (v7684 ^ v7638)
  t226 = (v7695 * v7688)
  t227 = (v7701 ^ v7697)
  t228 = (v7703 * v7636)
  t229 = (v7714 * v7688)
  t230 = -(v7716)
  t231 = (v7732 * v7688)
  t232 = -(v7734)
  t233 = (v7750 * v7688)
  t234 = (v7756 ^ v7638)
  t235 = (v7758 ^ v7752)
  t236 = (v7640 * v7688)
  t237 = (v7792 - v7788)
  t238 = extract<63:56>(v2048)
  t239 = extract<55:48>(v2048)
  t240 = extract<47:40>(v2048)
  t241 = extract<39:32>(v2048)
  t242 = extract<31:24>(v2048)
  t243 = extract<23:16>(v2048)
  t244 = extract<15:8>(v2048)
  t245 = extract<63:56>(v2050)
  t246 = extract<55:48>(v2050)
  t247 = extract<47:40>(v2050)
  t248 = extract<39:32>(v2050)
  t249 = extract<31:24>(v2050)
  t250 = extract<23:16>(v2050)
  t251 = extract<15:8>(v2050)
  t252 = extract<63:56>(v2054)
  t253 = extract<55:48>(v2054)
  t254 = extract<47:40>(v2054)
  t255 = extract<39:32>(v2054)
  t256 = extract<31:24>(v2054)
  t257 = extract<23:16>(v2054)
  t258 = extract<15:8>(v2054)
  t259 = extract<63:56>(v2058)
  t260 = extract<55:48>(v2058)
  t261 = extract<47:40>(v2058)
  t262 = extract<39:32>(v2058)
  t263 = extract<31:24>(v2058)
  t264 = extract<23:16>(v2058)
  t265 = extract<15:8>(v2058)
  t266 = extract<63:56>(v2056)
  t267 = extract<55:48>(v2056)
  t268 = extract<47:40>(v2056)
  t269 = extract<39:32>(v2056)
  t270 = extract<31:24>(v2056)
  t271 = extract<23:16>(v2056)
  t272 = extract<15:8>(v2056)
  t273 = extract<63:56>(v2051)
  t274 = extract<55:48>(v2051)
  t275 = extract<47:40>(v2051)
  t276 = extract<39:32>(v2051)
  t277 = extract<31:24>(v2051)
  t278 = extract<23:16>(v2051)
  t279 = extract<15:8>(v2051)
  t280 = extract<63:56>(v2053)
  t281 = extract<55:48>(v2053)
  t282 = extract<47:40>(v2053)
  t283 = extract<39:32>(v2053)
  t284 = extract<31:24>(v2053)
  t285 = extract<23:16>(v2053)
  t286 = extract<15:8>(v2053)
  t287 = extract<63:56>(v2055)
  t288 = extract<55:48>(v2055)
  t289 = extract<47:40>(v2055)
  t290 = extract<39:32>(v2055)
  t291 = extract<31:24>(v2055)
  t292 = extract<23:16>(v2055)
  t293 = extract<15:8>(v2055)
  t294 = extract<63:56>(v2057)
  t295 = extract<55:48>(v2057)
  t296 = extract<47:40>(v2057)
  t297 = extract<39:32>(v2057)
  t298 = extract<31:24>(v2057)
  t299 = extract<23:16>(v2057)
  t300 = extract<15:8>(v2057)
  t301 = extract<63:56>(v2403)
  t302 = extract<55:48>(v2403)
  t303 = extract<47:40>(v2403)
  t304 = extract<39:32>(v2403)
  t305 = extract<31:24>(v2403)
  t306 = extract<23:16>(v2403)
  t307 = extract<15:8>(v2403)
  t308 = extract<63:56>(v2059)
  t309 = extract<55:48>(v2059)
  t310 = extract<47:40>(v2059)
  t311 = extract<39:32>(v2059)
  t312 = extract<31:24>(v2059)
  t313 = extract<23:16>(v2059)
  t314 = extract<15:8>(v2059)
  t315 = extract<63:56>(v2049)
  t316 = extract<55:48>(v2049)
  t317 = extract<47:40>(v2049)
  t318 = extract<39:32>(v2049)
  t319 = extract<31:24>(v2049)
  t320 = extract<23:16>(v2049)
  t321 = extract<15:8>(v2049)
  t322 = (v3410 - v3417)
  t323 = (extract<31:0>(v3429) & extract<31:0>(v3357))
  t324 = extract<63:56>(v3432)
  t325 = extract<55:48>(v3432)
  t326 = extract<47:40>(v3432)
  t327 = extract<39:32>(v3432)
  t328 = extract<31:24>(v3431)
  t329 = extract<23:16>(v3431)
  t330 = extract<15:8>(v3431)
  t331 = extract<63:56>(v3928)
  t332 = extract<55:48>(v3928)
  t333 = extract<47:40>(v3928)
  t334 = extract<39:32>(v3928)
  t335 = extract<31:24>(v3928)
  t336 = extract<23:16>(v3928)
  t337 = extract<15:8>(v3928)
  t338 = extract<63:56>(v4020)
  t339 = extract<55:48>(v4020)
  t340 = extract<47:40>(v4020)
  t341 = extract<39:32>(v4020)
  t342 = extract<31:24>(v4020)
  t343 = extract<23:16>(v4020)
  t344 = extract<15:8>(v4020)
  t345 = extract<63:56>(v3043)
  t346 = extract<55:48>(v3043)
  t347 = extract<47:40>(v3043)
  t348 = extract<39:32>(v3043)
  t349 = extract<31:24>(v3043)
  t350 = extract<23:16>(v3043)
  t351 = extract<15:8>(v3043)
  t352 = extract<63:56>(v4149)
  t353 = extract<55:48>(v4149)
  t354 = extract<47:40>(v4149)
  t355 = extract<39:32>(v4149)
  t356 = extract<31:24>(v4149)
  t357 = extract<23:16>(v4149)
  t358 = extract<15:8>(v4149)
  t359 = extract<63:56>(v4189)
  t360 = extract<55:48>(v4189)
  t361 = extract<47:40>(v4189)
  t362 = extract<39:32>(v4189)
  t363 = extract<31:24>(v4189)
  t364 = extract<23:16>(v4189)
  t365 = extract<15:8>(v4189)
  t366 = extract<63:56>(v4281)
  t367 = extract<55:48>(v4281)
  t368 = extract<47:40>(v4281)
  t369 = extract<39:32>(v4281)
  t370 = extract<31:24>(v4281)
  t371 = extract<23:16>(v4281)
  t372 = extract<15:8>(v4281)
  t373 = extract<63:56>(v4294)
  t374 = extract<55:48>(v4294)
  t375 = extract<47:40>(v4294)
  t376 = extract<39:32>(v4294)
  t377 = extract<31:24>(v4294)
  t378 = extract<23:16>(v4294)
  t379 = extract<15:8>(v4294)
  t380 = extract<63:56>(v4309)
  t381 = extract<55:48>(v4309)
  t382 = extract<47:40>(v4309)
  t383 = extract<39:32>(v4309)
  t384 = extract<31:24>(v4309)
  t385 = extract<23:16>(v4309)
  t386 = extract<15:8>(v4309)
  t387 = extract<63:56>(v4365)
  t388 = extract<55:48>(v4365)
  t389 = extract<47:40>(v4365)
  t390 = extract<39:32>(v4365)
  t391 = extract<31:24>(v4365)
  t392 = extract<23:16>(v4365)
  t393 = extract<15:8>(v4365)
  t394 = extract<63:56>(v4322)
  t395 = extract<55:48>(v4322)
  t396 = extract<47:40>(v4322)
  t397 = extract<39:32>(v4322)
  t398 = extract<31:24>(v4322)
  t399 = extract<23:16>(v4322)
  t400 = extract<15:8>(v4322)
  t401 = extract<63:56>((v4352 + v5512))
  t402 = extract<55:48>((v4352 + v5512))
  t403 = extract<47:40>((v4352 + v5512))
  t404 = extract<39:32>((v4352 + v5512))
  t405 = extract<31:24>((v4352 + v5512))
  t406 = extract<23:16>((v4352 + v5512))
  t407 = extract<15:8>((v4352 + v5512))
  t408 = extract<63:56>(v6043)
  t409 = extract<55:48>(v6043)
  t410 = extract<47:40>(v6043)
  t411 = extract<39:32>(v6043)
  t412 = extract<31:24>(v6043)
  t413 = extract<23:16>(v6043)
  t414 = extract<15:8>(v6043)
  t415 = (extract<31:0>(v6128) & 0x1653b73)
  t416 = (v6112 - v6105)
  t417 = (extract<31:0>(v6121) + zext<?>(v6145))
  t418 = (v6112 - v6160)
  t419 = (v6151 - (v6135 + zext<?>(v6169)))
  t420 = (v6175 + 0x1b29db9)
  t421 = extract<63:56>(v6235)
  t422 = extract<55:48>(v6235)
  t423 = extract<47:40>(v6235)
  t424 = extract<39:32>(v6235)
  t425 = extract<31:24>(v6235)
  t426 = extract<23:16>(v6235)
  t427 = extract<15:8>(v6235)
  t428 = (extract<31:0>(v6340) & 0x8e85493)
  t429 = (v6324 - v6291)
  t430 = (extract<31:0>(v6333) + zext<?>(v6357))
  t431 = (v6324 - v6372)
  t432 = (v6363 - (v6347 + zext<?>(v6381)))
  t433 = (v6387 + 0xc742a49)
  t434 = extract<63:56>(v6508)
  t435 = extract<55:48>(v6508)
  t436 = extract<47:40>(v6508)
  t437 = extract<39:32>(v6508)
  t438 = extract<31:24>(v6508)
  t439 = extract<23:16>(v6508)
  t440 = extract<15:8>(v6508)
  t441 = extract<63:56>(v6965)
  t442 = extract<55:48>(v6965)
  t443 = extract<47:40>(v6965)
  t444 = extract<39:32>(v6965)
  t445 = extract<31:24>(v6965)
  t446 = extract<23:16>(v6965)
  t447 = extract<15:8>(v6965)
  t448 = extract<63:56>(v6978)
  t449 = extract<55:48>(v6978)
  t450 = extract<47:40>(v6978)
  t451 = extract<39:32>(v6978)
  t452 = extract<31:24>(v6978)
  t453 = extract<23:16>(v6978)
  t454 = extract<15:8>(v6978)
  t455 = ((((v6961 == 0) ? 0x1 : 0x0) | 0x1) & 0xaf)
  t456 = zext<?>(v7029)
  t457 = extract<63:56>(v7473)
  t458 = extract<55:48>(v7473)
  t459 = extract<47:40>(v7473)
  t460 = extract<39:32>(v7473)
  t461 = extract<31:24>(v7473)
  t462 = extract<23:16>(v7473)
  t463 = extract<15:8>(v7473)
  t464 = extract<63:56>(v7449)
  t465 = extract<55:48>(v7449)
  t466 = extract<47:40>(v7449)
  t467 = extract<39:32>(v7449)
  t468 = extract<31:24>(v7449)
  t469 = extract<23:16>(v7449)
  t470 = extract<15:8>(v7449)
  t471 = extract<63:56>(v7471)
  t472 = extract<55:48>(v7471)
  t473 = extract<47:40>(v7471)
  t474 = extract<39:32>(v7471)
  t475 = extract<31:24>(v7471)
  t476 = extract<23:16>(v7471)
  t477 = extract<15:8>(v7471)
  t478 = extract<63:56>(v7457)
  t479 = extract<55:48>(v7457)
  t480 = extract<47:40>(v7457)
  t481 = extract<39:32>(v7457)
  t482 = extract<31:24>(v7457)
  t483 = extract<23:16>(v7457)
  t484 = extract<15:8>(v7457)
  t485 = extract<63:56>(v7489)
  t486 = extract<55:48>(v7489)
  t487 = extract<47:40>(v7489)
  t488 = extract<39:32>(v7489)
  t489 = extract<31:24>(v7489)
  t490 = extract<23:16>(v7489)
  t491 = extract<15:8>(v7489)
  t492 = extract<63:56>(v7479)
  t493 = extract<55:48>(v7479)
  t494 = extract<47:40>(v7479)
  t495 = extract<39:32>(v7479)
  t496 = extract<31:24>(v7479)
  t497 = extract<23:16>(v7479)
  t498 = extract<15:8>(v7479)
  t499 = extract<63:56>(v7487)
  t500 = extract<55:48>(v7487)
  t501 = extract<47:40>(v7487)
  t502 = extract<39:32>(v7487)
  t503 = extract<31:24>(v7487)
  t504 = extract<23:16>(v7487)
  t505 = extract<15:8>(v7487)
  t506 = extract<7:0>(v7794)
  t507 = (0x2 * extract<7:0>(v7794))
  t508 = (0x3 * extract<7:0>(v7794))
  t509 = (0x4 * extract<7:0>(v7794))
  t510 = (0x5 * extract<7:0>(v7794))
  t511 = (0x6 * extract<7:0>(v7794))
  t512 = (0x7 * extract<7:0>(v7794))
  t513 = (0x8 * extract<7:0>(v7794))
  t514 = (0x9 * extract<7:0>(v7794))
  t515 = (0xa * extract<7:0>(v7794))
  t516 = (0xb * extract<7:0>(v7794))
  t517 = (0xc * extract<7:0>(v7794))
  t518 = (0xd * extract<7:0>(v7794))
  t519 = (0xe * extract<7:0>(v7794))
  t520 = (0xf * extract<7:0>(v7794))
  t521 = (0x10 * extract<7:0>(v7794))
  t522 = (0x11 * extract<7:0>(v7794))
  t523 = (0x12 * extract<7:0>(v7794))
  t524 = (0x13 * extract<7:0>(v7794))
  t525 = (0x14 * extract<7:0>(v7794))
  t526 = (0x15 * extract<7:0>(v7794))
  t527 = (0x16 * extract<7:0>(v7794))
  t528 = (0x17 * extract<7:0>(v7794))
  t529 = (0x18 * extract<7:0>(v7794))
  t530 = (0x19 * extract<7:0>(v7794))
  t531 = (0x1a * extract<7:0>(v7794))
  t532 = (0x1b * extract<7:0>(v7794))
  t533 = (0x1c * extract<7:0>(v7794))
  t534 = (0x1d * extract<7:0>(v7794))
  t535 = (0x1e * extract<7:0>(v7794))
  t536 = (0x1f * extract<7:0>(v7794))
  t537 = (0x20 * extract<7:0>(v7794))
  t538 = (0x21 * extract<7:0>(v7794))
  t539 = (0x22 * extract<7:0>(v7794))
  t540 = (0x23 * extract<7:0>(v7794))
  t541 = (0x24 * extract<7:0>(v7794))
  t542 = (0x25 * extract<7:0>(v7794))
  t543 = (0x26 * extract<7:0>(v7794))
  t544 = (0x27 * extract<7:0>(v7794))
  t545 = (0x28 * extract<7:0>(v7794))
  t546 = (0x29 * extract<7:0>(v7794))
  t547 = (0x2a * extract<7:0>(v7794))
  t548 = (0x2b * extract<7:0>(v7794))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14168227e: mov rax, qword ptr [r12]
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

    // 0x1425b2a3a: sub rdx, rcx
    rdx = v3001;

    // 0x1425b2a4d: add r11, rcx
    r11 = v3027;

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

    // 0x1425b2f3a: sub r8, r15
    r8 = v4462;

    // 0x1425b2f4d: add rsi, r15
    rsi = v4488;

    // 0x1425b2f54: add rsi, rax
    rsi = v4496;

    // 0x1425b2f72: mov rax, rdx
    rax = v4419;

    // 0x1425b2f99: sub rax, rdi
    rax = v4571;

    // 0x1425b2fac: add rsi, rdi
    rsi = v4597;

    // 0x1425b2fb3: add rsi, r8
    rsi = v4605;

    // 0x1425b2fc3: mov r8, qword ptr [rbp - 0x48]
    r8 = v3325;

    // 0x1425b2ff3: add rdi, rax
    rdi = v4671;

    // 0x1425b3011: mov rax, rdx
    rax = v4419;

    // 0x1425b3038: sub rax, r8
    rax = v4753;

    // 0x1425b304b: add rsi, r8
    rsi = v4779;

    // 0x1425b3052: add rsi, r15
    rsi = v4787;

    // 0x1425b3094: sub rdx, rax
    rdx = v4860;

    // 0x1425b30a7: add rsi, rax
    rsi = v4886;

    // 0x1425b30ae: add rsi, rdi
    rsi = v4894;

    // 0x1425b30e2: sub r12, rbx
    r12 = t90;

    // 0x1425b30ee: imul r12, rax
    r12 = v4977;

    // 0x1425b3105: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2919;

    // 0x1425b3119: imul rdx, rax
    rdx = v5023;

    // 0x1425b311d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2792;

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
    rsi = v5136;

    // 0x1425b3184: add r9, rsi
    r9 = t100;

    // 0x1425b31b1: mov r15, qword ptr [rbp - 0x10]
    r15 = v2868;

    // 0x1425b31b5: imul rsi, r15
    rsi = v5192;

    // 0x1425b31d9: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2838;

    // 0x1425b31f1: sub rax, rcx
    rax = v5256;

    // 0x1425b3204: add rsi, rcx
    rsi = v5282;

    // 0x1425b3212: add rsi, rdx
    rsi = v5290;

    // 0x1425b323f: imul rax, r15
    rax = v5349;

    // 0x1425b3263: mov r10, qword ptr [rbp - 0x28]
    r10 = v4393;

    // 0x1425b3267: mov rcx, rdi
    rcx = v5241;

    // 0x1425b3285: sub rcx, rdx
    rcx = v5431;

    // 0x1425b3298: add rax, rdx
    rax = v5457;

    // 0x1425b32ac: add rbx, rdi
    rbx = v5475;

    // 0x1425b32bb: add rax, r8
    rax = v5134;

    // 0x1425b32cc: mov r9, r12
    r9 = v5076;

    // 0x1425b32cf: mov r15, r12
    r15 = v5076;

    // 0x1425b32d2: xor r15, r10
    r15 = t101;

    // 0x1425b32d5: imul r15, r10
    r15 = t102;

    // 0x1425b32d9: mov rcx, r15
    rcx = v5550;

    // 0x1425b32dc: shr rcx, 0x3c
    rcx = t103;

    // 0x1425b32e0: mov rdx, r15
    rdx = v5550;

    // 0x1425b32e3: shr rdx, 0x20
    rdx = t104;

    // 0x1425b32e7: shr rdx, cl
    rdx = t105;

    // 0x1425b32f4: sub rdi, rax
    rdi = t106;

    // 0x1425b32f7: xor rdx, r15
    rdx = t107;

    // 0x1425b32fa: imul rdx, r10
    rdx = t108;

    // 0x1425b3308: mov r15, r12
    r15 = v5076;

    // 0x1425b330b: xor r15, r10
    r15 = t109;

    // 0x1425b330e: imul r15, r10
    r15 = t110;

    // 0x1425b3312: mov rcx, r15
    rcx = v5611;

    // 0x1425b3315: shr rcx, 0x3c
    rcx = t111;

    // 0x1425b3319: mov rax, r15
    rax = v5611;

    // 0x1425b331c: shr rax, 0x20
    rax = t112;

    // 0x1425b3320: shr rax, cl
    rax = t113;

    // 0x1425b3323: xor rax, r15
    rax = t114;

    // 0x1425b3326: imul rax, r10
    rax = t115;

    // 0x1425b332a: xor rax, rdx
    rax = t116;

    // 0x1425b3337: mov r15, r12
    r15 = v5076;

    // 0x1425b333a: xor r15, r10
    r15 = t117;

    // 0x1425b333d: imul r15, r10
    r15 = t118;

    // 0x1425b3341: mov rcx, r15
    rcx = v5669;

    // 0x1425b3344: shr rcx, 0x3c
    rcx = t119;

    // 0x1425b3348: mov r13, r15
    r13 = v5669;

    // 0x1425b334b: shr r13, 0x20
    r13 = t120;

    // 0x1425b334f: shr r13, cl
    r13 = t121;

    // 0x1425b335c: xor rcx, rax
    rcx = t122;

    // 0x1425b335f: xor r13, r15
    r13 = t123;

    // 0x1425b3362: imul r13, r10
    r13 = t124;

    // 0x1425b3366: xor r13, rdx
    r13 = t125;

    // 0x1425b3373: xor rax, r13
    rax = t126;

    // 0x1425b3376: or rax, rcx
    rax = t127;

    // 0x1425b3383: mov r15, r12
    r15 = v5076;

    // 0x1425b3386: xor r15, r10
    r15 = t128;

    // 0x1425b3389: imul r15, r10
    r15 = t129;

    // 0x1425b338d: mov rcx, r15
    rcx = v5752;

    // 0x1425b3390: shr rcx, 0x3c
    rcx = t130;

    // 0x1425b3394: mov r13, r15
    r13 = v5752;

    // 0x1425b3397: shr r13, 0x20
    r13 = t131;

    // 0x1425b339b: shr r13, cl
    r13 = t132;

    // 0x1425b339e: xor r13, r15
    r13 = t133;

    // 0x1425b33a1: imul r13, r10
    r13 = t134;

    // 0x1425b33a5: xor r13, rdx
    r13 = t135;

    // 0x1425b33b2: xor rcx, r13
    rcx = t136;

    // 0x1425b33d2: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2990;

    // 0x1425b33ee: or rcx, rax
    rcx = t137;

    // 0x1425b33f1: sete r10b
    r10 = t138;

    // 0x1425b33ff: xor r12, rax
    r12 = t139;

    // 0x1425b3402: imul r12, rax
    r12 = t140;

    // 0x1425b3406: mov rcx, r12
    rcx = v5901;

    // 0x1425b3409: shr rcx, 0x3c
    rcx = t141;

    // 0x1425b340d: mov r11, r12
    r11 = v5901;

    // 0x1425b3410: shr r11, 0x20
    r11 = t142;

    // 0x1425b3414: shr r11, cl
    r11 = t143;

    // 0x1425b3425: xor r11, r12
    r11 = t144;

    // 0x1425b3428: imul r11, rax
    r11 = t145;

    // 0x1425b342c: xor r11, rdx
    r11 = t146;

    // 0x1425b342f: sub r11, qword ptr [rbp - 0x58]
    r11 = t147;

    // 0x1425b3433: sub r11, qword ptr [rbp - 0x18]
    r11 = v5961;

    // 0x1425b3437: sub r11, qword ptr [rbp - 0x10]
    r11 = v5969;

    // 0x1425b343b: sub r11, rdi
    r11 = v5977;

    // 0x1425b3448: add rax, r11
    rax = t148;

    // 0x1425b3452: add rdi, qword ptr [rbp - 0x38]
    rdi = t149;

    // 0x1425b3460: add rcx, rdi
    rcx = t150;

    // 0x1425b3467: add rcx, rax
    rcx = v6031;

    // 0x1425b3478: mov rcx, r9
    rcx = v5539;

    // 0x1425b347b: and rax, r9
    rax = t151;

    // 0x1425b347e: add rax, rax
    rax = t152;

    // 0x1425b348b: add rdx, r9
    rdx = t153;

    // 0x1425b348e: mov rsi, rdx
    rsi = v6083;

    // 0x1425b3491: sub rdx, rax
    rdx = t154;

    // 0x1425b349e: mov r8, r9
    r8 = v5539;

    // 0x1425b34a1: and r8, rdi
    r8 = t155;

    // 0x1425b34a4: and rsi, rdi
    rsi = t156;

    // 0x1425b34a7: mov rax, r9
    rax = v5539;

    // 0x1425b34aa: shr rax, 0x27
    rax = t157;

    // 0x1425b34ae: shr r9, 0x26
    r9 = t158;

    // 0x1425b34b2: and r9d, 0x1653b73
    r9 = t159;

    // 0x1425b34bc: adc eax, 0
    rax = t160;

    // 0x1425b34bf: and rdx, rdi
    rdx = t161;

    // 0x1425b34c5: sbb eax, r9d
    rax = t162;

    // 0x1425b34c8: add eax, 0x1b29db9
    rax = t163;

    // 0x1425b34cd: shl rax, 0x27
    rax = t164;

    // 0x1425b34d1: or rax, rdx
    rax = t165;

    // 0x1425b34d4: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4281;

    // 0x1425b34db: sub rdx, rax
    rdx = t166;

    // 0x1425b34de: mov rsi, rdx
    rsi = v6209;

    // 0x1425b34e1: mov r15, rdx
    r15 = v6209;

    // 0x1425b34e4: imul rsi, qword ptr [rbp - 0x88]
    rsi = t167;

    // 0x1425b34ec: add rax, rsi
    rax = t168;

    // 0x1425b34ef: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4380;

    // 0x1425b34f3: sub rdx, rax
    rdx = t169;

    // 0x1425b34fa: imul rdx, qword ptr [rbp - 0x90]
    rdx = v6235;

    // 0x1425b3502: add rsi, rdx
    rsi = t170;

    // 0x1425b3505: sub r15, rsi
    r15 = t171;

    // 0x1425b3512: and rdi, rcx
    rdi = t172;

    // 0x1425b3515: add rdi, rdi
    rdi = t173;

    // 0x1425b3522: lea rsi, [rcx + r9]
    rsi = t174;

    // 0x1425b3526: mov r11, rsi
    r11 = v6293;

    // 0x1425b3529: sub rsi, rdi
    rsi = t175;

    // 0x1425b352c: mov r10, qword ptr [rbp - 0x78]
    r10 = v3782;

    // 0x1425b3534: mov r8, qword ptr [rbp - 0x28]
    r8 = v5400;

    // 0x1425b3538: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4228;

    // 0x1425b353c: or r8, rbx
    r8 = v6313;

    // 0x1425b3549: and r11, rdi
    r11 = t176;

    // 0x1425b354c: mov r12, rcx
    r12 = v6064;

    // 0x1425b354f: shr r12, 0x24
    r12 = t177;

    // 0x1425b3553: shr rcx, 0x23
    rcx = t178;

    // 0x1425b3557: and ecx, 0x8e85493
    rcx = t179;

    // 0x1425b3560: adc r12d, 0
    r12 = t180;

    // 0x1425b3564: and rsi, rdi
    rsi = t181;

    // 0x1425b356a: sbb r12d, ecx
    r12 = t182;

    // 0x1425b356d: add r12d, 0xc742a49
    r12 = t183;

    // 0x1425b3574: shl r12, 0x24
    r12 = t184;

    // 0x1425b3578: sub rsi, rax
    rsi = t185;

    // 0x1425b357b: add rsi, r12
    rsi = t186;

    // 0x1425b357e: sub rsi, rdx
    rsi = t187;

    // 0x1425b3581: add rdx, r15
    rdx = v6254;

    // 0x1425b3584: sub rsi, r15
    rsi = v6428;

    // 0x1425b3587: lea rdi, [rdx + rax]
    rdi = t188;

    // 0x1425b358b: mov rax, qword ptr [rbp - 0x30]
    rax = v6235;

    // 0x1425b358f: sub rax, rdx
    rax = t189;

    // 0x1425b359a: add rdi, rsi
    rdi = v6452;

    // 0x1425b359d: sub rax, rsi
    rax = v6456;

    // 0x1425b35a0: mov r15, qword ptr [rbp - 0x18]
    r15 = v6003;

    // 0x1425b35a4: or r15, qword ptr [rbp - 0x20]
    r15 = v5859;

    // 0x1425b35ac: add rax, rdi
    rax = v6479;

    // 0x1425b35bd: mov r12, qword ptr [rbp - 0x50]
    r12 = v2792;

    // 0x1425b35c4: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4294;

    // 0x1425b35cb: lea rdi, [rdx + r9]
    rdi = t190;

    // 0x1425b35cf: and r9, 0xffffffffffffff00
    r9 = t191;

    // 0x1425b35d6: add r9, rdx
    r9 = t192;

    // 0x1425b35ef: sub r9, rsi
    r9 = t193;

    // 0x1425b35f5: add r9, rdx
    r9 = t194;

    // 0x1425b35f8: sub rdi, rsi
    rdi = t195;

    // 0x1425b35fe: mov al, byte ptr [rbp - 0x40]
    rax = t196;

    // 0x1425b3609: mov r11, rdx
    r11 = v6623;

    // 0x1425b360c: or r11, r10
    r11 = v6305;

    // 0x1425b3613: sub r9, rdi
    r9 = v6594;

    // 0x1425b3616: add rdi, rsi
    rdi = v6560;

    // 0x1425b3634: sub rsi, r9
    rsi = v6683;

    // 0x1425b3637: mov r8, r9
    r8 = v6659;

    // 0x1425b364a: add rdi, r8
    rdi = v6711;

    // 0x1425b365e: add rsi, r9
    rsi = v6729;

    // 0x1425b366e: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4309;

    // 0x1425b3675: sub r8, rdi
    r8 = t197;

    // 0x1425b3682: add r9, r8
    r9 = t198;

    // 0x1425b3685: or rdx, rbx
    rdx = v6313;

    // 0x1425b3688: or rdx, qword ptr [rbp - 0x28]
    rdx = v5400;

    // 0x1425b368c: or rdx, r10
    rdx = v6305;

    // 0x1425b36a3: sub rbx, r9
    rbx = v6812;

    // 0x1425b36b3: add r9, rdi
    r9 = v6751;

    // 0x1425b36c7: add rdi, r12
    rdi = v6848;

    // 0x1425b36ca: add r13, qword ptr [rbp - 0x100]
    r13 = v3452;

    // 0x1425b36d5: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4646;

    // 0x1425b36dc: mov rdx, r14
    rdx = v6880;

    // 0x1425b36df: sub rdx, r13
    rdx = v6882;

    // 0x1425b36e6: add r13, qword ptr [rbp - 0x70]
    r13 = v4671;

    // 0x1425b36ea: add r13, rdx
    r13 = v6892;

    // 0x1425b36f7: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4339;

    // 0x1425b36fe: sub r10, rdx
    r10 = v6916;

    // 0x1425b3706: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4326;

    // 0x1425b370d: sbb r12, rbx
    r12 = v6928;

    // 0x1425b3710: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4189;

    // 0x1425b3717: or r8, qword ptr [rbp - 0xf0]
    r8 = t199;

    // 0x1425b3722: or al, r9b
    rax = t200;

    // 0x1425b3725: or r8, qword ptr [rbp - 0xf8]
    r8 = t201;

    // 0x1425b372c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2796;

    // 0x1425b3730: mov r8, qword ptr [rbp - 0x10]
    r8 = v6043;

    // 0x1425b3737: mov r8, qword ptr [rbp - 0x30]
    r8 = v6508;

    // 0x1425b374a: setne sil
    rsi = t202;

    // 0x1425b374e: or sil, r9b
    rsi = t203;

    // 0x1425b3751: and sil, al
    rsi = t204;

    // 0x1425b3754: movzx esi, sil
    rsi = t205;

    // 0x1425b3758: or rsi, r15
    rsi = v7031;

    // 0x1425b375b: mov rdi, r12
    rdi = v6930;

    // 0x1425b3766: add rsi, rdx
    rsi = v6914;

    // 0x1425b379b: sub rdx, r11
    rdx = v7112;

    // 0x1425b37b0: sub r14, r11
    r14 = v6880;

    // 0x1425b37b3: sub r14, rsi
    r14 = v7142;

    // 0x1425b37ba: add r11, qword ptr [rbp - 0x70]
    r11 = v4671;

    // 0x1425b37be: add r11, rsi
    r11 = v7138;

    // 0x1425b37c1: add r11, r14
    r11 = v7158;

    // 0x1425b37d5: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3432;

    // 0x1425b37dc: imul rax, rdx
    rax = t206;

    // 0x1425b37ea: imul rsi, rdx
    rsi = t207;

    // 0x1425b37f8: add rdx, rsi
    rdx = t208;

    // 0x1425b37fb: imul rdx, qword ptr [rbp - 0x90]
    rdx = v7213;

    // 0x1425b3803: sub rsi, rdx
    rsi = t209;

    // 0x1425b3810: add rdi, rsi
    rdi = t210;

    // 0x1425b3818: sub rsi, rdi
    rsi = v7225;

    // 0x1425b3825: add r8, rsi
    r8 = t211;

    // 0x1425b382d: sub rsi, r8
    rsi = v7247;

    // 0x1425b383a: add r9, rsi
    r9 = t212;

    // 0x1425b3842: sub rsi, r9
    rsi = v7269;

    // 0x1425b384f: add r10, rsi
    r10 = t213;

    // 0x1425b3857: sub rsi, r10
    rsi = v7291;

    // 0x1425b3864: add r11, rsi
    r11 = t214;

    // 0x1425b386c: add rax, qword ptr [rbp - 0x50]
    rax = t215;

    // 0x1425b3870: add rax, rdx
    rax = t216;

    // 0x1425b3873: add rax, rdi
    rax = v7343;

    // 0x1425b3876: add rax, r8
    rax = v7351;

    // 0x1425b3879: add rax, r9
    rax = v7359;

    // 0x1425b387c: add rax, r10
    rax = v7367;

    // 0x1425b387f: add rax, r11
    rax = v7375;

    // 0x1425b388c: add rdx, rax
    rdx = t217;

    // 0x1425b388f: add rdx, qword ptr [rbp - 0x10]
    rdx = t218;

    // 0x1425b3893: mov r12, rcx
    r12 = v6963;

    // 0x1425b389d: pop rbp
    rbp = v2057;

    // 0x1403bd762: mov rsp, r12
    rsp = v7409;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6978;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6741;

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
    r9 = v6860;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6904;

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
    rdx = v7178;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v7467;

    // 0x1401c07ec: mov rsi, r8
    rsi = v7443;

    // 0x1401c07f4: mov r15, rcx
    r15 = v7437;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v4322;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v7638;

    // 0x1401c0827: imul r8, rdx
    r8 = t219;

    // 0x1401c082b: mov r13, r8
    r13 = v7648;

    // 0x1401c082e: shr r13, 0x20
    r13 = t220;

    // 0x1401c0832: mov rcx, r8
    rcx = v7648;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t221;

    // 0x1401c0839: shr r13, cl
    r13 = t222;

    // 0x1401c083c: xor r13, r8
    r13 = t223;

    // 0x1401c083f: imul r13, rdx
    r13 = t224;

    // 0x1401c0843: xor r13, rbx
    r13 = t225;

    // 0x1401c0850: imul rcx, r13
    rcx = t226;

    // 0x1401c085e: xor r14, rcx
    r14 = t227;

    // 0x1401c0861: imul r14, rax
    r14 = t228;

    // 0x1401c086f: imul rax, r13
    rax = t229;

    // 0x1401c087a: neg rax
    rax = t230;

    // 0x1401c088b: imul rax, r13
    rax = t231;

    // 0x1401c0896: neg rax
    rax = t232;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t233;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t234;

    // 0x1401c08b8: xor rbp, rax
    rbp = t235;

    // 0x1401c08bb: mov r9, rcx
    r9 = v7730;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t236;

    // 0x1401c08d0: sub rax, r12
    rax = t237;

    // 0x1401c08d3: mov r8, rbp
    r8 = v7765;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t238;
    *(uint8_t*)0x7fff001fee4e = t239;
    *(uint8_t*)0x7fff001fee4d = t240;
    *(uint8_t*)0x7fff001fee4c = t241;
    *(uint8_t*)0x7fff001fee4b = t242;
    *(uint8_t*)0x7fff001fee4a = t243;
    *(uint8_t*)0x7fff001fee49 = t244;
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
    *(uint8_t*)0x7fff001fee77 = t245;
    *(uint8_t*)0x7fff001fee76 = t246;
    *(uint8_t*)0x7fff001fee75 = t247;
    *(uint8_t*)0x7fff001fee74 = t248;
    *(uint8_t*)0x7fff001fee73 = t249;
    *(uint8_t*)0x7fff001fee72 = t250;
    *(uint8_t*)0x7fff001fee71 = t251;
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
    *(uint8_t*)0x7fff001fee97 = t252;
    *(uint8_t*)0x7fff001fee96 = t253;
    *(uint8_t*)0x7fff001fee95 = t254;
    *(uint8_t*)0x7fff001fee94 = t255;
    *(uint8_t*)0x7fff001fee93 = t256;
    *(uint8_t*)0x7fff001fee92 = t257;
    *(uint8_t*)0x7fff001fee91 = t258;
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
    *(uint8_t*)0x7fff001feecf = t259;
    *(uint8_t*)0x7fff001feece = t260;
    *(uint8_t*)0x7fff001feecd = t261;
    *(uint8_t*)0x7fff001feecc = t262;
    *(uint8_t*)0x7fff001feecb = t263;
    *(uint8_t*)0x7fff001feeca = t264;
    *(uint8_t*)0x7fff001feec9 = t265;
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
    *(uint8_t*)0x7fff001fee27 = t266;
    *(uint8_t*)0x7fff001fee26 = t267;
    *(uint8_t*)0x7fff001fee25 = t268;
    *(uint8_t*)0x7fff001fee24 = t269;
    *(uint8_t*)0x7fff001fee23 = t270;
    *(uint8_t*)0x7fff001fee22 = t271;
    *(uint8_t*)0x7fff001fee21 = t272;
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
    *(uint8_t*)0x7fff001fef2f = t273;
    *(uint8_t*)0x7fff001fef2e = t274;
    *(uint8_t*)0x7fff001fef2d = t275;
    *(uint8_t*)0x7fff001fef2c = t276;
    *(uint8_t*)0x7fff001fef2b = t277;
    *(uint8_t*)0x7fff001fef2a = t278;
    *(uint8_t*)0x7fff001fef29 = t279;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t280;
    *(uint8_t*)0x7fff001fef3e = t281;
    *(uint8_t*)0x7fff001fef3d = t282;
    *(uint8_t*)0x7fff001fef3c = t283;
    *(uint8_t*)0x7fff001fef3b = t284;
    *(uint8_t*)0x7fff001fef3a = t285;
    *(uint8_t*)0x7fff001fef39 = t286;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t287;
    *(uint8_t*)0x7fff001fef46 = t288;
    *(uint8_t*)0x7fff001fef45 = t289;
    *(uint8_t*)0x7fff001fef44 = t290;
    *(uint8_t*)0x7fff001fef43 = t291;
    *(uint8_t*)0x7fff001fef42 = t292;
    *(uint8_t*)0x7fff001fef41 = t293;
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
    *(uint8_t*)0x7fff001fef67 = t294;
    *(uint8_t*)0x7fff001fef66 = t295;
    *(uint8_t*)0x7fff001fef65 = t296;
    *(uint8_t*)0x7fff001fef64 = t297;
    *(uint8_t*)0x7fff001fef63 = t298;
    *(uint8_t*)0x7fff001fef62 = t299;
    *(uint8_t*)0x7fff001fef61 = t300;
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
    *(uint8_t*)0x7fff001fef97 = t301;
    *(uint8_t*)0x7fff001fef96 = t302;
    *(uint8_t*)0x7fff001fef95 = t303;
    *(uint8_t*)0x7fff001fef94 = t304;
    *(uint8_t*)0x7fff001fef93 = t305;
    *(uint8_t*)0x7fff001fef92 = t306;
    *(uint8_t*)0x7fff001fef91 = t307;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t308;
    *(uint8_t*)0x7fff001fef9e = t309;
    *(uint8_t*)0x7fff001fef9d = t310;
    *(uint8_t*)0x7fff001fef9c = t311;
    *(uint8_t*)0x7fff001fef9b = t312;
    *(uint8_t*)0x7fff001fef9a = t313;
    *(uint8_t*)0x7fff001fef99 = t314;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t315;
    *(uint8_t*)0x7fff001fefb6 = t316;
    *(uint8_t*)0x7fff001fefb5 = t317;
    *(uint8_t*)0x7fff001fefb4 = t318;
    *(uint8_t*)0x7fff001fefb3 = t319;
    *(uint8_t*)0x7fff001fefb2 = t320;
    *(uint8_t*)0x7fff001fefb1 = t321;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404267f8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14168228f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416822a0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425b2965: push rbp
    *(uint8_t*)0x7fff001fee37 = t294;
    *(uint8_t*)0x7fff001fee36 = t295;
    *(uint8_t*)0x7fff001fee35 = t296;
    *(uint8_t*)0x7fff001fee34 = t297;
    *(uint8_t*)0x7fff001fee33 = t298;
    *(uint8_t*)0x7fff001fee32 = t299;
    *(uint8_t*)0x7fff001fee31 = t300;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425b299a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xee51749acbea9ea9;

    // 0x1425b299d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1425b29ad: cmp r14, rax
    *(bytes<0>*)<sym> = 0xee51749acbea9eaa;

    // 0x1425b29b3: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2838;

    // 0x1425b29c3: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1ce81cdfd4863b74;

    // 0x1425b29ca: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2868;

    // 0x1425b29d8: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1ce81cdfd4863b73;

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
    *(bytes<0>*)<sym> = 0x770789307a42e062;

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
    *(uint8_t*)0x7fff001fedef = 0x8b;
    *(uint8_t*)0x7fff001fedee = 0xe0;
    *(uint8_t*)0x7fff001feded = 0x64;
    *(uint8_t*)0x7fff001fedec = 0x6c;
    *(uint8_t*)0x7fff001fedeb = 0x66;
    *(uint8_t*)0x7fff001fedea = 0x35;
    *(uint8_t*)0x7fff001fede9 = 0x25;
    *(uint64_t*)0x7fff001fede8 = v3325;

    // 0x1425b2b99: cmp rbx, rcx
    *(bytes<0>*)<sym> = t322;

    // 0x1425b2ba4: and ecx, edi
    *(bytes<0>*)<sym> = t323;

    // 0x1425b2ba9: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t324;
    *(uint8_t*)0x7fff001fedae = t325;
    *(uint8_t*)0x7fff001fedad = t326;
    *(uint8_t*)0x7fff001fedac = t327;
    *(uint8_t*)0x7fff001fedab = t328;
    *(uint8_t*)0x7fff001fedaa = t329;
    *(uint8_t*)0x7fff001feda9 = t330;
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
    *(uint8_t*)0x7fff001feddf = t331;
    *(uint8_t*)0x7fff001fedde = t332;
    *(uint8_t*)0x7fff001feddd = t333;
    *(uint8_t*)0x7fff001feddc = t334;
    *(uint8_t*)0x7fff001feddb = t335;
    *(uint8_t*)0x7fff001fedda = t336;
    *(uint8_t*)0x7fff001fedd9 = t337;
    *(uint64_t*)0x7fff001fedd8 = v3928;

    // 0x1425b2d9f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t338;
    *(uint8_t*)0x7fff001fed3e = t339;
    *(uint8_t*)0x7fff001fed3d = t340;
    *(uint8_t*)0x7fff001fed3c = t341;
    *(uint8_t*)0x7fff001fed3b = t342;
    *(uint8_t*)0x7fff001fed3a = t343;
    *(uint8_t*)0x7fff001fed39 = t344;
    *(uint64_t*)0x7fff001fed38 = v4020;

    // 0x1425b2db0: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t345;
    *(uint8_t*)0x7fff001fed8e = t346;
    *(uint8_t*)0x7fff001fed8d = t347;
    *(uint8_t*)0x7fff001fed8c = t348;
    *(uint8_t*)0x7fff001fed8b = t349;
    *(uint8_t*)0x7fff001fed8a = t350;
    *(uint8_t*)0x7fff001fed89 = t351;
    *(uint64_t*)0x7fff001fed88 = v3043;

    // 0x1425b2e0e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t352;
    *(uint8_t*)0x7fff001fed46 = t353;
    *(uint8_t*)0x7fff001fed45 = t354;
    *(uint8_t*)0x7fff001fed44 = t355;
    *(uint8_t*)0x7fff001fed43 = t356;
    *(uint8_t*)0x7fff001fed42 = t357;
    *(uint8_t*)0x7fff001fed41 = t358;
    *(uint64_t*)0x7fff001fed40 = v4149;

    // 0x1425b2e2f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t359;
    *(uint8_t*)0x7fff001fed4e = t360;
    *(uint8_t*)0x7fff001fed4d = t361;
    *(uint8_t*)0x7fff001fed4c = t362;
    *(uint8_t*)0x7fff001fed4b = t363;
    *(uint8_t*)0x7fff001fed4a = t364;
    *(uint8_t*)0x7fff001fed49 = t365;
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
    *(uint64_t*)0x7fff001fee18 = v4241;

    // 0x1425b2e6c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t366;
    *(uint8_t*)0x7fff001fed7e = t367;
    *(uint8_t*)0x7fff001fed7d = t368;
    *(uint8_t*)0x7fff001fed7c = t369;
    *(uint8_t*)0x7fff001fed7b = t370;
    *(uint8_t*)0x7fff001fed7a = t371;
    *(uint8_t*)0x7fff001fed79 = t372;
    *(uint64_t*)0x7fff001fed78 = v4281;

    // 0x1425b2e78: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t373;
    *(uint8_t*)0x7fff001fed76 = t374;
    *(uint8_t*)0x7fff001fed75 = t375;
    *(uint8_t*)0x7fff001fed74 = t376;
    *(uint8_t*)0x7fff001fed73 = t377;
    *(uint8_t*)0x7fff001fed72 = t378;
    *(uint8_t*)0x7fff001fed71 = t379;
    *(uint64_t*)0x7fff001fed70 = v4294;

    // 0x1425b2e8f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t380;
    *(uint8_t*)0x7fff001fed66 = t381;
    *(uint8_t*)0x7fff001fed65 = t382;
    *(uint8_t*)0x7fff001fed64 = t383;
    *(uint8_t*)0x7fff001fed63 = t384;
    *(uint8_t*)0x7fff001fed62 = t385;
    *(uint8_t*)0x7fff001fed61 = t386;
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
    *(uint8_t*)0x7fff001fedb7 = t387;
    *(uint8_t*)0x7fff001fedb6 = t388;
    *(uint8_t*)0x7fff001fedb5 = t389;
    *(uint8_t*)0x7fff001fedb4 = t390;
    *(uint8_t*)0x7fff001fedb3 = t391;
    *(uint8_t*)0x7fff001fedb2 = t392;
    *(uint8_t*)0x7fff001fedb1 = t393;
    *(uint64_t*)0x7fff001fedb0 = v4365;

    // 0x1425b2ee6: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4380;

    // 0x1425b2eee: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4393;

    // 0x1425b2f61: mov qword ptr [rax + rsi], rdi
    *(uint8_t*)0x7fff001ff03f = t394;
    *(uint8_t*)0x7fff001ff03e = t395;
    *(uint8_t*)0x7fff001ff03d = t396;
    *(uint8_t*)0x7fff001ff03c = t397;
    *(uint8_t*)0x7fff001ff03b = t398;
    *(uint8_t*)0x7fff001ff03a = t399;
    *(uint8_t*)0x7fff001ff039 = t400;
    *(uint64_t*)0x7fff001ff038 = v4322;

    // 0x1425b2fd7: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x70;
    *(uint8_t*)0x7fff001fed6e = 0xcc;
    *(uint8_t*)0x7fff001fed6d = 0xae;
    *(uint8_t*)0x7fff001fed6c = 0xfb;
    *(uint8_t*)0x7fff001fed6b = 0x2d;
    *(uint8_t*)0x7fff001fed6a = 0x5a;
    *(uint8_t*)0x7fff001fed69 = 0xd7;
    *(uint64_t*)0x7fff001fed68 = v4646;

    // 0x1425b2fef: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4671;

    // 0x1425b3000: mov qword ptr [rax + rsi], rdi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v4690;

    // 0x1425b305f: mov qword ptr [rax + rsi], rdi
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v4690;

    // 0x1425b30df: mov dword ptr [rdx + rsi], eax
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x3;
    *(uint8_t*)0x7fff001ff021 = 0xa9;
    *(uint8_t*)0x7fff001ff020 = 0x80;
    *(uint32_t*)0x7fff001ff020 = 0x3a980;

    // 0x1425b3131: movdqu xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x1425b320b: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2990;

    // 0x1425b326d: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5400;

    // 0x1425b32b3: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5495;

    // 0x1425b32be: add qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t401;
    *(uint8_t*)0x7fff001fedfe = t402;
    *(uint8_t*)0x7fff001fedfd = t403;
    *(uint8_t*)0x7fff001fedfc = t404;
    *(uint8_t*)0x7fff001fedfb = t405;
    *(uint8_t*)0x7fff001fedfa = t406;
    *(uint8_t*)0x7fff001fedf9 = t407;
    *(uint64_t*)0x7fff001fedf8 = t149;

    // 0x1425b33c3: add qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t387;
    *(uint8_t*)0x7fff001fedb6 = t388;
    *(uint8_t*)0x7fff001fedb5 = t389;
    *(uint8_t*)0x7fff001fedb4 = t390;
    *(uint8_t*)0x7fff001fedb3 = t391;
    *(uint8_t*)0x7fff001fedb2 = t392;
    *(uint8_t*)0x7fff001fedb1 = t393;
    *(uint64_t*)0x7fff001fedb0 = v4365;

    // 0x1425b33e3: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5859;

    // 0x1425b3421: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v5487;

    // 0x1425b344e: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6003;

    // 0x1425b346a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t408;
    *(uint8_t*)0x7fff001fee26 = t409;
    *(uint8_t*)0x7fff001fee25 = t410;
    *(uint8_t*)0x7fff001fee24 = t411;
    *(uint8_t*)0x7fff001fee23 = t412;
    *(uint8_t*)0x7fff001fee22 = t413;
    *(uint8_t*)0x7fff001fee21 = t414;
    *(uint64_t*)0x7fff001fee20 = v6043;

    // 0x1425b34b2: and r9d, 0x1653b73
    *(bytes<0>*)<sym> = t415;

    // 0x1425b34b9: cmp rsi, r8
    *(bytes<0>*)<sym> = t416;

    // 0x1425b34bc: adc eax, 0
    *(bytes<0>*)<sym> = t417;

    // 0x1425b34c2: cmp rsi, rdx
    *(bytes<0>*)<sym> = t418;

    // 0x1425b34c5: sbb eax, r9d
    *(bytes<0>*)<sym> = t419;

    // 0x1425b34c8: add eax, 0x1b29db9
    *(bytes<0>*)<sym> = t420;

    // 0x1425b34f6: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t421;
    *(uint8_t*)0x7fff001fee06 = t422;
    *(uint8_t*)0x7fff001fee05 = t423;
    *(uint8_t*)0x7fff001fee04 = t424;
    *(uint8_t*)0x7fff001fee03 = t425;
    *(uint8_t*)0x7fff001fee02 = t426;
    *(uint8_t*)0x7fff001fee01 = t427;
    *(uint64_t*)0x7fff001fee00 = v6235;

    // 0x1425b3557: and ecx, 0x8e85493
    *(bytes<0>*)<sym> = t428;

    // 0x1425b355d: cmp r11, r9
    *(bytes<0>*)<sym> = t429;

    // 0x1425b3560: adc r12d, 0
    *(bytes<0>*)<sym> = t430;

    // 0x1425b3567: cmp r11, rsi
    *(bytes<0>*)<sym> = t431;

    // 0x1425b356a: sbb r12d, ecx
    *(bytes<0>*)<sym> = t432;

    // 0x1425b356d: add r12d, 0xc742a49
    *(bytes<0>*)<sym> = t433;

    // 0x1425b3596: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6315;

    // 0x1425b35af: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t434;
    *(uint8_t*)0x7fff001fee06 = t435;
    *(uint8_t*)0x7fff001fee05 = t436;
    *(uint8_t*)0x7fff001fee04 = t437;
    *(uint8_t*)0x7fff001fee03 = t438;
    *(uint8_t*)0x7fff001fee02 = t439;
    *(uint8_t*)0x7fff001fee01 = t440;
    *(uint64_t*)0x7fff001fee00 = v6508;

    // 0x1425b362a: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x64;
    *(uint8_t*)0x7fff001fed9e = 0xb1;
    *(uint8_t*)0x7fff001fed9d = 0x56;
    *(uint8_t*)0x7fff001fed9c = 0x8f;
    *(uint8_t*)0x7fff001fed9b = 0xcc;
    *(uint8_t*)0x7fff001fed9a = 0x9b;
    *(uint8_t*)0x7fff001fed99 = 0xac;
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x1425b3734: mov qword ptr [rcx], r8
    *(uint8_t*)0x7fff001fee47 = t441;
    *(uint8_t*)0x7fff001fee46 = t442;
    *(uint8_t*)0x7fff001fee45 = t443;
    *(uint8_t*)0x7fff001fee44 = t444;
    *(uint8_t*)0x7fff001fee43 = t445;
    *(uint8_t*)0x7fff001fee42 = t446;
    *(uint8_t*)0x7fff001fee41 = t447;
    *(uint64_t*)0x7fff001fee40 = v6965;

    // 0x1425b373b: mov qword ptr [rcx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t448;
    *(uint8_t*)0x7fff001fee4e = t449;
    *(uint8_t*)0x7fff001fee4d = t450;
    *(uint8_t*)0x7fff001fee4c = t451;
    *(uint8_t*)0x7fff001fee4b = t452;
    *(uint8_t*)0x7fff001fee4a = t453;
    *(uint8_t*)0x7fff001fee49 = t454;
    *(uint64_t*)0x7fff001fee48 = v6978;

    // 0x1425b373f: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x16;
    *(uint8_t*)0x7fff001fee71 = 0x84;
    *(uint64_t*)0x7fff001fee70 = v6741;

    // 0x1425b3743: mov qword ptr [rcx + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = 0x7c;
    *(uint8_t*)0x7fff001fef2e = 0xb4;
    *(uint8_t*)0x7fff001fef2d = 0x50;
    *(uint8_t*)0x7fff001fef2c = 0x99;
    *(uint8_t*)0x7fff001fef2b = 0x30;
    *(uint8_t*)0x7fff001fef2a = 0xb9;
    *(uint8_t*)0x7fff001fef29 = 0x42;
    *(uint64_t*)0x7fff001fef28 = v6860;

    // 0x1425b3754: movzx esi, sil
    *(bytes<0>*)<sym> = t455;
    *(bytes<0>*)<sym> = t456;

    // 0x1425b376c: mov qword ptr [rcx + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6904;

    // 0x1425b3773: mov qword ptr [rcx + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7050;

    // 0x1425b377a: mov qword ptr [rcx + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7058;

    // 0x1425b37c4: mov qword ptr [rcx + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7178;

    // 0x1403bd765: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xd7;
    *(uint64_t*)0x7fff001fee38 = 0x1403bd76a;

    // 0x1403bd772: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xd7;
    *(uint64_t*)0x7fff001feff8 = 0x1403bd776;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t457;
    *(uint8_t*)0x7fff001feff6 = t458;
    *(uint8_t*)0x7fff001feff5 = t459;
    *(uint8_t*)0x7fff001feff4 = t460;
    *(uint8_t*)0x7fff001feff3 = t461;
    *(uint8_t*)0x7fff001feff2 = t462;
    *(uint8_t*)0x7fff001feff1 = t463;
    *(uint64_t*)0x7fff001feff0 = v7473;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t464;
    *(uint8_t*)0x7fff001fefee = t465;
    *(uint8_t*)0x7fff001fefed = t466;
    *(uint8_t*)0x7fff001fefec = t467;
    *(uint8_t*)0x7fff001fefeb = t468;
    *(uint8_t*)0x7fff001fefea = t469;
    *(uint8_t*)0x7fff001fefe9 = t470;
    *(uint64_t*)0x7fff001fefe8 = v7449;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t471;
    *(uint8_t*)0x7fff001fefe6 = t472;
    *(uint8_t*)0x7fff001fefe5 = t473;
    *(uint8_t*)0x7fff001fefe4 = t474;
    *(uint8_t*)0x7fff001fefe3 = t475;
    *(uint8_t*)0x7fff001fefe2 = t476;
    *(uint8_t*)0x7fff001fefe1 = t477;
    *(uint64_t*)0x7fff001fefe0 = v7471;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7447;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t478;
    *(uint8_t*)0x7fff001fefd6 = t479;
    *(uint8_t*)0x7fff001fefd5 = t480;
    *(uint8_t*)0x7fff001fefd4 = t481;
    *(uint8_t*)0x7fff001fefd3 = t482;
    *(uint8_t*)0x7fff001fefd2 = t483;
    *(uint8_t*)0x7fff001fefd1 = t484;
    *(uint64_t*)0x7fff001fefd0 = v7457;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t485;
    *(uint8_t*)0x7fff001fefce = t486;
    *(uint8_t*)0x7fff001fefcd = t487;
    *(uint8_t*)0x7fff001fefcc = t488;
    *(uint8_t*)0x7fff001fefcb = t489;
    *(uint8_t*)0x7fff001fefca = t490;
    *(uint8_t*)0x7fff001fefc9 = t491;
    *(uint64_t*)0x7fff001fefc8 = v7489;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t492;
    *(uint8_t*)0x7fff001fefc6 = t493;
    *(uint8_t*)0x7fff001fefc5 = t494;
    *(uint8_t*)0x7fff001fefc4 = t495;
    *(uint8_t*)0x7fff001fefc3 = t496;
    *(uint8_t*)0x7fff001fefc2 = t497;
    *(uint8_t*)0x7fff001fefc1 = t498;
    *(uint64_t*)0x7fff001fefc0 = v7479;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t499;
    *(uint8_t*)0x7fff001fefbe = t500;
    *(uint8_t*)0x7fff001fefbd = t501;
    *(uint8_t*)0x7fff001fefbc = t502;
    *(uint8_t*)0x7fff001fefbb = t503;
    *(uint8_t*)0x7fff001fefba = t504;
    *(uint8_t*)0x7fff001fefb9 = t505;
    *(uint64_t*)0x7fff001fefb8 = v7487;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v7493;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t506;
    *(uint8_t*)0xc7ac146427047829 = t506;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t507;
    *(uint8_t*)0xc7ac146427047829 = t507;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t508;
    *(uint8_t*)0xc7ac146427047829 = t508;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t509;
    *(uint8_t*)0xc7ac146427047829 = t509;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t510;
    *(uint8_t*)0xc7ac146427047829 = t510;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t511;
    *(uint8_t*)0xc7ac146427047829 = t511;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t512;
    *(uint8_t*)0xc7ac146427047829 = t512;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t513;
    *(uint8_t*)0xc7ac146427047829 = t513;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t514;
    *(uint8_t*)0xc7ac146427047829 = t514;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t515;
    *(uint8_t*)0xc7ac146427047829 = t515;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t516;
    *(uint8_t*)0xc7ac146427047829 = t516;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t517;
    *(uint8_t*)0xc7ac146427047829 = t517;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t518;
    *(uint8_t*)0xc7ac146427047829 = t518;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t519;
    *(uint8_t*)0xc7ac146427047829 = t519;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t520;
    *(uint8_t*)0xc7ac146427047829 = t520;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t521;
    *(uint8_t*)0xc7ac146427047829 = t521;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t522;
    *(uint8_t*)0xc7ac146427047829 = t522;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t523;
    *(uint8_t*)0xc7ac146427047829 = t523;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t524;
    *(uint8_t*)0xc7ac146427047829 = t524;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t525;
    *(uint8_t*)0xc7ac146427047829 = t525;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t526;
    *(uint8_t*)0xc7ac146427047829 = t526;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t527;
    *(uint8_t*)0xc7ac146427047829 = t527;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t528;
    *(uint8_t*)0xc7ac146427047829 = t528;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t529;
    *(uint8_t*)0xc7ac146427047829 = t529;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t530;
    *(uint8_t*)0xc7ac146427047829 = t530;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t531;
    *(uint8_t*)0xc7ac146427047829 = t531;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t532;
    *(uint8_t*)0xc7ac146427047829 = t532;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t533;
    *(uint8_t*)0xc7ac146427047829 = t533;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t534;
    *(uint8_t*)0xc7ac146427047829 = t534;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t535;
    *(uint8_t*)0xc7ac146427047829 = t535;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t536;
    *(uint8_t*)0xc7ac146427047829 = t536;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t537;
    *(uint8_t*)0xc7ac146427047829 = t537;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t538;
    *(uint8_t*)0xc7ac146427047829 = t538;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t539;
    *(uint8_t*)0xc7ac146427047829 = t539;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t540;
    *(uint8_t*)0xc7ac146427047829 = t540;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t541;
    *(uint8_t*)0xc7ac146427047829 = t541;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t542;
    *(uint8_t*)0xc7ac146427047829 = t542;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t543;
    *(uint8_t*)0xc7ac146427047829 = t543;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t544;
    *(uint8_t*)0xc7ac146427047829 = t544;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t545;
    *(uint8_t*)0xc7ac146427047829 = t545;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t546;
    *(uint8_t*)0xc7ac146427047829 = t546;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t547;
    *(uint8_t*)0xc7ac146427047829 = t547;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t548;
    *(uint8_t*)0xc7ac146427047829 = t548;
```
