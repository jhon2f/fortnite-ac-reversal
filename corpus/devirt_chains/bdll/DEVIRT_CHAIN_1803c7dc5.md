# Devirtualized pseudocode — chain bdll_1803c7dc5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c7dc5` |
| seed | `0x8f708092a70d300` |
| insns_emulated | `3721` |
| expected_insns | `989` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b29` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 996 |
| raw mem_writes | 6523 |
| stmts after lifting | 2405 |
| constant-only writes before fold | 1139 |
| constant-only writes after fold  | 1139 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 604 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x4
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b2b
```

## CSE common sub-expressions

```
    t1 = (v2837 + v2889)
    t2 = (v2959 - v2951)
    t3 = (v2969 + v2961)
    t4 = (v3006 ^ v3002)
    t5 = (v3008 * v3002)
    t6 = (v3019 >> 0x3c)
    t7 = (v3028 >> 0x20)
    t8 = (v3030 >> (zext<64>(extract<7:0>(v3021)) & 0x3f))
    t9 = (v3037 ^ v3015)
   t10 = (v3055 ^ v3053)
   t11 = (v3057 * v3053)
   t12 = (v3068 >> 0x3c)
   t13 = (v3077 >> 0x20)
   t14 = (v3079 >> (zext<64>(extract<7:0>(v3070)) & 0x3f))
   t15 = (v3051 * v3002)
   t16 = (v3086 ^ v3064)
   t17 = (v3097 * v3053)
   t18 = (v3104 ^ v3093)
   t19 = (v3143 ^ v3136)
   t20 = concat(0x0, ((v3157 == 0) ? 0x1 : 0x0))
   t21 = (v3185 ^ v3172)
   t22 = (v3187 * v3172)
   t23 = (v3198 >> 0x3c)
   t24 = (v3207 >> 0x20)
   t25 = (v3209 >> (zext<64>(extract<7:0>(v3200)) & 0x3f))
   t26 = (v3216 ^ v3194)
   t27 = (v3223 * v3172)
   t28 = (v3230 ^ v3093)
   t29 = (v3252 ^ v3245)
   t30 = concat(0x0, ((v3266 == 0) ? 0x1 : 0x0))
   t31 = (v3294 ^ v3292)
   t32 = (v3296 * v3292)
   t33 = (v3307 >> 0x3c)
   t34 = (v3316 >> 0x20)
   t35 = (v3318 >> (zext<64>(extract<7:0>(v3309)) & 0x3f))
   t36 = (v3325 ^ v3303)
   t37 = (v3332 * v3292)
   t38 = (v3339 ^ v3093)
   t39 = (v3350 ^ v3343)
   t40 = concat(0x0, ((v3364 == 0) ? 0x1 : 0x0))
   t41 = (v3412 * v3433)
   t42 = zext<?>(v3454)
   t43 = zext<?>(v3457)
   t44 = zext<?>(v3465)
   t45 = zext<?>(v3468)
   t46 = (v3476 >> 0x15)
   t47 = zext<?>(v3485)
   t48 = zext<?>(v3488)
   t49 = (v3496 >> 0x15)
   t50 = concat(0x0, (((~(v3514) & ~(v3518)) == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3522)
   t52 = zext<?>(v3531)
   t53 = (v3532 << 0x15)
   t54 = (v3469 | v3542)
   t55 = zext<?>(v3556)
   t56 = (v3564 >> 0x2a)
   t57 = zext<?>(v3573)
   t58 = zext<?>(v3576)
   t59 = (v3584 >> 0x2a)
   t60 = concat(0x0, (((~(v3602) & ~(v3606)) == 1) ? 0x1 : 0x0))
   t61 = concat(0x0, ((v3622 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v3626)
   t63 = zext<?>(v3629)
   t64 = zext<?>(v3637)
   t65 = zext<?>(v3645)
   t66 = (v3654 & v3549)
   t67 = zext<?>(v3663)
   t68 = zext<?>(v3672)
   t69 = (v3664 << 0x2a)
   t70 = (v3656 | v3680)
   t71 = (v3694 >> 0x3f)
   t72 = (v3446 >> 0x3f)
   t73 = zext<?>(v3710)
   t74 = concat(extract<63:8>(v3703), (((~(v3720) & ~(v3724)) == 1) ? 0x1 : 0x0))
   t75 = concat(0x0, (((v3622 == 1) ? 0x1 : 0x0) & (((~(v3514) & ~(v3518)) == 1) ? 0x1 : 0x0)))
   t76 = concat(0x0, ((((~(v3602) & ~(v3606)) == 1) ? 0x1 : 0x0) | (((v3622 == 1) ? 0x1 : 0x0) & (((~(v3514) & ~(v3518)) == 1) ? 0x1 : 0x0))))
   t77 = concat(0x0, ((v3747 == 1) ? 0x1 : 0x0))
   t78 = concat(0x0, (((v3747 == 1) ? 0x1 : 0x0) & ((((~(v3602) & ~(v3606)) == 1) ? 0x1 : 0x0) | (((v3622 == 1) ? 0x1 : 0x0) & (((~(v3514) & ~(v3518)) == 1) ? 0x1 : 0x0)))))
   t79 = concat(0x0, ((((v3747 == 1) ? 0x1 : 0x0) & ((((~(v3602) & ~(v3606)) == 1) ? 0x1 : 0x0) | (((v3622 == 1) ? 0x1 : 0x0) & (((~(v3514) & ~(v3518)) == 1) ? 0x1 : 0x0)))) | (((~(v3720) & ~(v3724)) == 1) ? 0x1 : 0x0)))
   t80 = concat(0x0, (((((v3747 == 1) ? 0x1 : 0x0) & ((((~(v3602) & ~(v3606)) == 1) ? 0x1 : 0x0) | (((v3622 == 1) ? 0x1 : 0x0) & (((~(v3514) & ~(v3518)) == 1) ? 0x1 : 0x0)))) | (((~(v3720) & ~(v3724)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3710)))
   t81 = zext<?>(v3773)
   t82 = (v3774 << 0x3f)
   t83 = ((extract<0:0>((v3783 >> 0x3f)) == 0) ? v3783 : (v3783 & (v3783 - 0x8000000000000000)))
   t84 = (v3786 | v3776)
   t85 = (v3797 ^ v3795)
   t86 = (v3801 * v3795)
   t87 = (v3812 >> 0x3c)
   t88 = (v3821 >> 0x20)
   t89 = (v3823 >> (zext<64>(extract<7:0>(v3814)) & 0x3f))
   t90 = (v3830 ^ v3808)
   t91 = (v3837 * v3795)
   t92 = (v3850 ^ v3848)
   t93 = (v3852 * v3848)
   t94 = (v3863 >> 0x3c)
   t95 = (v3872 >> 0x20)
   t96 = (v3874 >> (zext<64>(extract<7:0>(v3865)) & 0x3f))
   t97 = (v3881 ^ v3859)
   t98 = (v3888 * v3848)
   t99 = (v3844 ^ v3895)
  t100 = (v3906 ^ v3899)
  t101 = (v3917 ^ v3915)
  t102 = (v3932 * v3915)
  t103 = (v3943 >> 0x3c)
  t104 = (v3952 >> 0x20)
  t105 = (v3954 >> (zext<64>(extract<7:0>(v3945)) & 0x3f))
  t106 = (v3961 ^ v3939)
  t107 = (v3968 * v3915)
  t108 = (v3975 ^ v3895)
  t109 = (v3986 ^ v3979)
  t110 = (v3988 | v3908)
  t111 = concat(extract<63:8>(v3908), ((v4000 == 1) ? 0x1 : 0x0))
  t112 = (v4006 ^ v4004)
  t113 = (v4008 * v4004)
  t114 = (v4019 >> 0x3c)
  t115 = (v4028 >> 0x20)
  t116 = (v4030 >> (zext<64>(extract<7:0>(v4021)) & 0x3f))
  t117 = (v4037 ^ v4015)
  t118 = (v4044 * v4004)
  t119 = concat(extract<63:8>(v3908), 0x0)
  t120 = (v4051 ^ v3895)
  t121 = concat(0x0, ((v4086 == 1) ? 0x1 : 0x0))
  t122 = (v4094 ^ v4092)
  t123 = (v4096 * v4092)
  t124 = (v4107 >> 0x3c)
  t125 = (v4118 >> 0x20)
  t126 = (v4120 >> (zext<64>(extract<7:0>(v4109)) & 0x3f))
  t127 = (v4127 ^ v4103)
  t128 = (v4156 * v4092)
  t129 = (v4169 ^ v4167)
  t130 = (v4171 * v4167)
  t131 = (v4182 >> 0x3c)
  t132 = (v4191 >> 0x20)
  t133 = (v4193 >> (zext<64>(extract<7:0>(v4184)) & 0x3f))
  t134 = (v4200 ^ v4178)
  t135 = (v4207 * v4167)
  t136 = (v4214 ^ v4163)
  t137 = (v4225 ^ v4218)
  t138 = (v4236 ^ v4234)
  t139 = (v4249 * v4234)
  t140 = (v4260 >> 0x3c)
  t141 = (v4269 >> 0x20)
  t142 = (v4271 >> (zext<64>(extract<7:0>(v4262)) & 0x3f))
  t143 = (v4278 ^ v4256)
  t144 = (v4285 * v4234)
  t145 = (v4292 ^ v4163)
  t146 = (v3450 ^ v4303)
  t147 = (v4305 * v4303)
  t148 = (v4316 >> 0x3c)
  t149 = (v4325 >> 0x20)
  t150 = (v4327 >> (zext<64>(extract<7:0>(v4318)) & 0x3f))
  t151 = (v4341 ^ v4296)
  t152 = (v4343 | v4227)
  t153 = (v4334 ^ v4312)
  t154 = (v4357 * v4303)
  t155 = (v4364 ^ v4163)
  t156 = (v4375 ^ v4368)
  t157 = (v4377 | v4350)
  t158 = concat(0x0, ((v4396 == 1) ? 0x1 : 0x0))
  t159 = (v4420 | v3279)
  t160 = (v3170 | v4422)
  t161 = (v4492 * v4485)
  t162 = (v4498 + v4494)
  t163 = (v5579 | v3152)
  t164 = (v5581 | v3359)
  t165 = concat(0x0, ((v5638 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v5642)
  t167 = (v5652 ^ v5650)
  t168 = (v5654 * v5650)
  t169 = (v5665 >> 0x3c)
  t170 = (v5674 >> 0x20)
  t171 = (v5676 >> (zext<64>(extract<7:0>(v5667)) & 0x3f))
  t172 = (v5683 ^ v5661)
  t173 = (v5690 * v5650)
  t174 = (v5697 ^ v3093)
  t175 = (v5721 - v5622)
  t176 = (v5737 + v5729)
  t177 = (v5749 ^ v5747)
  t178 = (v5751 * v5747)
  t179 = (v5762 >> 0x3c)
  t180 = (v5771 >> 0x20)
  t181 = (v5773 >> (zext<64>(extract<7:0>(v5764)) & 0x3f))
  t182 = (v5780 ^ v5758)
  t183 = (v5787 * v5747)
  t184 = (v5794 ^ v3895)
  t185 = (v5739 * v5643)
  t186 = (v5822 + v5818)
  t187 = (v5832 - v5824)
  t188 = (v5805 - v5859)
  t189 = (v5877 ^ v5875)
  t190 = (v5879 * v5875)
  t191 = (v5890 >> 0x3c)
  t192 = (v5899 >> 0x20)
  t193 = (v5901 >> (zext<64>(extract<7:0>(v5892)) & 0x3f))
  t194 = (v5915 + v5867)
  t195 = (v5908 ^ v5886)
  t196 = (v5925 * v5875)
  t197 = (v5932 ^ v4163)
  t198 = (v5956 - v5622)
  t199 = (v5964 - v5818)
  t200 = (v6002 + v5994)
  t201 = (v5859 + v5245)
  t202 = (v6028 + v6020)
  t203 = (v5323 - v6063)
  t204 = (v6077 * v6063)
  t205 = (v6079 - v6073)
  t206 = (v6083 * v5643)
  t207 = (v6091 + v6073)
  t208 = (v6103 * v6063)
  t209 = (v6063 + v6095)
  t210 = (v6105 - v6095)
  t211 = -(v6095)
  t212 = (v6219 * v6221)
  t213 = (v6244 * v6229)
  t214 = (v6250 - v6246)
  t215 = (v6229 - v6246)
  t216 = (v6318 + v6325)
  t217 = (v6335 - v6327)
  t218 = (v6345 + v6337)
  t219 = (v6357 * v6347)
  t220 = (v6368 + v6327)
  t221 = (v6370 + v6364)
  t222 = (v6397 - v6395)
  t223 = (v6399 + v6388)
  t224 = (v6415 + v6407)
  t225 = (v6431 * v6395)
  t226 = (v6433 - v6427)
  t227 = (v6437 * v5643)
  t228 = (v6456 + v6427)
  t229 = (v6395 + v6460)
  t230 = -(v6460)
  t231 = (v6505 - v6507)
  t232 = (v6521 * v6507)
  t233 = (v6523 - v6517)
  t234 = (v6527 * v5643)
  t235 = (v6535 + v6517)
  t236 = (v6547 * v6507)
  t237 = (v6507 + v6539)
  t238 = (v6549 - v6539)
  t239 = -(v6539)
  t240 = (v6822 | v6829)
  t241 = (v6850 * v6831)
  t242 = (v6860 ^ v6856)
  t243 = (v6862 * v6856)
  t244 = (v6873 >> 0x3c)
  t245 = (v6882 >> 0x20)
  t246 = (v6884 >> (zext<64>(extract<7:0>(v6875)) & 0x3f))
  t247 = zext<?>(v6898)
  t248 = zext<?>(v6906)
  t249 = (v6858 ^ v6911)
  t250 = (v6913 * v6911)
  t251 = (v6924 >> 0x3c)
  t252 = (v6933 >> 0x20)
  t253 = (v6935 >> (zext<64>(extract<7:0>(v6926)) & 0x3f))
  t254 = zext<?>(v6949)
  t255 = zext<?>(v6957)
  t256 = zext<?>(v6962)
  t257 = concat(extract<63:8>(v6963), (extract<7:0>(v6962) ^ 0x37))
  t258 = concat(extract<63:8>(v6963), ((extract<7:0>(v6962) ^ 0x37) + 0x11))
  t259 = zext<?>(v6993)
  t260 = (v6840 - v6852)
  t261 = (v7011 * v6996)
  t262 = (v7013 + v7003)
  t263 = (v6996 + v7003)
  t264 = (v7033 + v6852)
  t265 = (v7120 + v2889)
  t266 = (v7122 + v7113)
  t267 = (v7142 - v7138)
  t268 = (v7144 * v6829)
  t269 = (v7152 + v7138)
  t270 = (v7166 - v7156)
  t271 = (v7176 + v7168)
  t272 = (v7198 - v7190)
  t273 = (v7220 - v7212)
  t274 = (v7230 + v7212)
  t275 = (v7329 * v6829)
  t276 = (v7337 + v7319)
  t277 = (v7349 - v7341)
  t278 = (v7371 - v7363)
  t279 = (v7381 + v7363)
  t280 = (v7416 - v7414)
  t281 = (v7426 - v7414)
  t282 = (v7448 * v6829)
  t283 = (v7436 + v7450)
  t284 = (v7462 + v7454)
  t285 = (v7464 + v5798)
  t286 = (v7492 + v7484)
  t287 = (v7502 * v6829)
  t288 = (v7516 + v7508)
  t289 = (v7549 + v7418)
  t290 = (v7551 * v6829)
  t291 = (v7563 - v7559)
  t292 = (v7573 + v7565)
  t293 = (v7446 + v7559)
  t294 = (v7591 + v7583)
  t295 = (v7640 * v6829)
  t296 = (v7630 - v7648)
  t297 = (v7660 + v7652)
  t298 = (v7682 + v7674)
  t299 = (v7704 + v7696)
  t300 = (v7734 + v7648)
  t301 = (v7766 + v6044)
  t302 = (v7782 + v7774)
  t303 = (v8010 * v8008)
  t304 = (v8016 >> 0x20)
  t305 = (v8025 >> 0x3c)
  t306 = (v8018 >> (zext<64>(extract<7:0>(v8027)) & 0x3f))
  t307 = (v8012 ^ v8034)
  t308 = (v8072 * v8008)
  t309 = (v8079 ^ v7846)
  t310 = (v8134 * v8083)
  t311 = (v8140 ^ v8136)
  t312 = zext<?>(v8162)
  t313 = (v8172 * v8083)
  t314 = (v8178 ^ v8174)
  t315 = (((~(v8227) & ~(v8231)) == 1) ? v8180 : v8223)
  t316 = (v8235 * v8083)
  t317 = (v8241 ^ v7846)
  t318 = (v8254 ^ v8237)
  t319 = (v8268 * v8083)
  t320 = (v8274 - v8270)
  t321 = extract<63:56>(v2059)
  t322 = extract<55:48>(v2059)
  t323 = extract<47:40>(v2059)
  t324 = extract<39:32>(v2059)
  t325 = extract<31:24>(v2059)
  t326 = extract<23:16>(v2059)
  t327 = extract<15:8>(v2059)
  t328 = extract<63:56>(v2050)
  t329 = extract<55:48>(v2050)
  t330 = extract<47:40>(v2050)
  t331 = extract<39:32>(v2050)
  t332 = extract<31:24>(v2050)
  t333 = extract<23:16>(v2050)
  t334 = extract<15:8>(v2050)
  t335 = extract<63:56>(v2056)
  t336 = extract<55:48>(v2056)
  t337 = extract<47:40>(v2056)
  t338 = extract<39:32>(v2056)
  t339 = extract<31:24>(v2056)
  t340 = extract<23:16>(v2056)
  t341 = extract<15:8>(v2056)
  t342 = extract<63:56>(v2048)
  t343 = extract<55:48>(v2048)
  t344 = extract<47:40>(v2048)
  t345 = extract<39:32>(v2048)
  t346 = extract<31:24>(v2048)
  t347 = extract<23:16>(v2048)
  t348 = extract<15:8>(v2048)
  t349 = extract<63:56>(v2049)
  t350 = extract<55:48>(v2049)
  t351 = extract<47:40>(v2049)
  t352 = extract<39:32>(v2049)
  t353 = extract<31:24>(v2049)
  t354 = extract<23:16>(v2049)
  t355 = extract<15:8>(v2049)
  t356 = extract<63:56>(v2055)
  t357 = extract<55:48>(v2055)
  t358 = extract<47:40>(v2055)
  t359 = extract<39:32>(v2055)
  t360 = extract<31:24>(v2055)
  t361 = extract<23:16>(v2055)
  t362 = extract<15:8>(v2055)
  t363 = extract<63:56>(v2054)
  t364 = extract<55:48>(v2054)
  t365 = extract<47:40>(v2054)
  t366 = extract<39:32>(v2054)
  t367 = extract<31:24>(v2054)
  t368 = extract<23:16>(v2054)
  t369 = extract<15:8>(v2054)
  t370 = extract<63:56>(v2051)
  t371 = extract<55:48>(v2051)
  t372 = extract<47:40>(v2051)
  t373 = extract<39:32>(v2051)
  t374 = extract<31:24>(v2051)
  t375 = extract<23:16>(v2051)
  t376 = extract<15:8>(v2051)
  t377 = extract<63:56>(v2247)
  t378 = extract<55:48>(v2247)
  t379 = extract<47:40>(v2247)
  t380 = extract<39:32>(v2247)
  t381 = extract<31:24>(v2247)
  t382 = extract<23:16>(v2247)
  t383 = extract<15:8>(v2247)
  t384 = extract<63:56>(v2058)
  t385 = extract<55:48>(v2058)
  t386 = extract<47:40>(v2058)
  t387 = extract<39:32>(v2058)
  t388 = extract<31:24>(v2058)
  t389 = extract<23:16>(v2058)
  t390 = extract<15:8>(v2058)
  t391 = extract<63:56>(v2053)
  t392 = extract<55:48>(v2053)
  t393 = extract<47:40>(v2053)
  t394 = extract<39:32>(v2053)
  t395 = extract<31:24>(v2053)
  t396 = extract<23:16>(v2053)
  t397 = extract<15:8>(v2053)
  t398 = extract<63:56>(v2057)
  t399 = extract<55:48>(v2057)
  t400 = extract<47:40>(v2057)
  t401 = extract<39:32>(v2057)
  t402 = extract<31:24>(v2057)
  t403 = extract<23:16>(v2057)
  t404 = extract<15:8>(v2057)
  t405 = extract<63:56>(v2889)
  t406 = extract<55:48>(v2889)
  t407 = extract<47:40>(v2889)
  t408 = extract<39:32>(v2889)
  t409 = extract<31:24>(v2889)
  t410 = extract<23:16>(v2889)
  t411 = extract<15:8>(v2889)
  t412 = extract<63:56>(v2983)
  t413 = extract<55:48>(v2983)
  t414 = extract<47:40>(v2983)
  t415 = extract<39:32>(v2983)
  t416 = extract<31:24>(v2983)
  t417 = extract<23:16>(v2983)
  t418 = extract<15:8>(v2983)
  t419 = extract<63:56>(v3152)
  t420 = extract<55:48>(v3152)
  t421 = extract<47:40>(v3152)
  t422 = extract<39:32>(v3152)
  t423 = extract<31:24>(v3152)
  t424 = extract<23:16>(v3152)
  t425 = extract<15:8>(v3152)
  t426 = extract<63:56>(v3004)
  t427 = extract<55:48>(v3004)
  t428 = extract<47:40>(v3004)
  t429 = extract<39:32>(v3004)
  t430 = extract<31:24>(v3004)
  t431 = extract<23:16>(v3004)
  t432 = extract<15:8>(v3004)
  t433 = extract<63:56>(v3093)
  t434 = extract<55:48>(v3093)
  t435 = extract<47:40>(v3093)
  t436 = extract<39:32>(v3093)
  t437 = extract<31:24>(v3093)
  t438 = extract<23:16>(v3093)
  t439 = extract<15:8>(v3093)
  t440 = extract<63:56>(v3261)
  t441 = extract<55:48>(v3261)
  t442 = extract<47:40>(v3261)
  t443 = extract<39:32>(v3261)
  t444 = extract<31:24>(v3261)
  t445 = extract<23:16>(v3261)
  t446 = extract<15:8>(v3261)
  t447 = extract<63:56>(v3359)
  t448 = extract<55:48>(v3359)
  t449 = extract<47:40>(v3359)
  t450 = extract<39:32>(v3359)
  t451 = extract<31:24>(v3359)
  t452 = extract<23:16>(v3359)
  t453 = extract<15:8>(v3359)
  t454 = extract<63:56>(v3433)
  t455 = extract<55:48>(v3433)
  t456 = extract<47:40>(v3433)
  t457 = extract<39:32>(v3433)
  t458 = extract<31:24>(v3433)
  t459 = extract<23:16>(v3433)
  t460 = extract<15:8>(v3433)
  t461 = extract<31:0>(v3450)
  t462 = (v3454 & 0x1fffff)
  t463 = extract<31:0>((v3446 + v3450))
  t464 = (v3465 & 0x1fffff)
  t465 = extract<31:0>(v3478)
  t466 = (v3485 & 0x1fffff)
  t467 = (v3457 - v3468)
  t468 = (extract<31:0>(v3498) + extract<31:0>(v3520))
  t469 = (extract<31:0>(v3478) + v3522)
  t470 = (v3531 & 0x1fffff)
  t471 = extract<31:0>(v3566)
  t472 = (v3573 & 0x1fffff)
  t473 = (v3488 - v3556)
  t474 = (v3522 & 0x1fffff)
  t475 = extract<31:0>(v3624)
  t476 = (v3626 & extract<31:0>(v3520))
  t477 = (v3629 | extract<31:0>(v3608))
  t478 = (v3637 + extract<31:0>(v3586))
  t479 = (extract<31:0>(v3566) + v3645)
  t480 = (0x1fffff & v3663)
  t481 = (extract<31:0>(v3696) ^ extract<31:0>(v3703))
  t482 = (v3576 - v3672)
  t483 = (v3645 & 0x1fffff)
  t484 = (((((v3747 == 1) ? 0x1 : 0x0) & ((((~(v3602) & ~(v3606)) == 1) ? 0x1 : 0x0) | (((v3622 == 1) ? 0x1 : 0x0) & (((~(v3514) & ~(v3518)) == 1) ? 0x1 : 0x0)))) | (((~(v3720) & ~(v3724)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3710))
  t485 = zext<?>(v3772)
  t486 = extract<63:56>(v3799)
  t487 = extract<55:48>(v3799)
  t488 = extract<47:40>(v3799)
  t489 = extract<39:32>(v3799)
  t490 = extract<31:24>(v3799)
  t491 = extract<23:16>(v3799)
  t492 = extract<15:8>(v3799)
  t493 = (v4064 - v4071)
  t494 = extract<63:56>(v3450)
  t495 = extract<55:48>(v3450)
  t496 = extract<47:40>(v3450)
  t497 = extract<39:32>(v3450)
  t498 = extract<31:24>(v3450)
  t499 = extract<23:16>(v3450)
  t500 = extract<15:8>(v3450)
  t501 = extract<63:56>(v5258)
  t502 = extract<55:48>(v5258)
  t503 = extract<47:40>(v5258)
  t504 = extract<39:32>(v5258)
  t505 = extract<31:24>(v5258)
  t506 = extract<23:16>(v5258)
  t507 = extract<15:8>(v5258)
  t508 = extract<63:56>(v5284)
  t509 = extract<55:48>(v5284)
  t510 = extract<47:40>(v5284)
  t511 = extract<39:32>(v5284)
  t512 = extract<31:24>(v5284)
  t513 = extract<23:16>(v5284)
  t514 = extract<15:8>(v5284)
  t515 = extract<63:56>(v5297)
  t516 = extract<55:48>(v5297)
  t517 = extract<47:40>(v5297)
  t518 = extract<39:32>(v5297)
  t519 = extract<31:24>(v5297)
  t520 = extract<23:16>(v5297)
  t521 = extract<15:8>(v5297)
  t522 = extract<63:56>(v5310)
  t523 = extract<55:48>(v5310)
  t524 = extract<47:40>(v5310)
  t525 = extract<39:32>(v5310)
  t526 = extract<31:24>(v5310)
  t527 = extract<23:16>(v5310)
  t528 = extract<15:8>(v5310)
  t529 = extract<63:56>(v5325)
  t530 = extract<55:48>(v5325)
  t531 = extract<47:40>(v5325)
  t532 = extract<39:32>(v5325)
  t533 = extract<31:24>(v5325)
  t534 = extract<23:16>(v5325)
  t535 = extract<15:8>(v5325)
  t536 = (extract<31:0>(v5640) & 0x1)
  t537 = extract<63:56>(v5701)
  t538 = extract<55:48>(v5701)
  t539 = extract<47:40>(v5701)
  t540 = extract<39:32>(v5701)
  t541 = extract<31:24>(v5701)
  t542 = extract<23:16>(v5701)
  t543 = extract<15:8>(v5701)
  t544 = extract<63:56>(v5798)
  t545 = extract<55:48>(v5798)
  t546 = extract<47:40>(v5798)
  t547 = extract<39:32>(v5798)
  t548 = extract<31:24>(v5798)
  t549 = extract<23:16>(v5798)
  t550 = extract<15:8>(v5798)
  t551 = extract<63:56>(v5936)
  t552 = extract<55:48>(v5936)
  t553 = extract<47:40>(v5936)
  t554 = extract<39:32>(v5936)
  t555 = extract<31:24>(v5936)
  t556 = extract<23:16>(v5936)
  t557 = extract<15:8>(v5936)
  t558 = extract<63:56>(v6044)
  t559 = extract<55:48>(v6044)
  t560 = extract<47:40>(v6044)
  t561 = extract<39:32>(v6044)
  t562 = extract<31:24>(v6044)
  t563 = extract<23:16>(v6044)
  t564 = extract<15:8>(v6044)
  t565 = extract<63:56>(v5643)
  t566 = extract<55:48>(v5643)
  t567 = extract<47:40>(v5643)
  t568 = extract<39:32>(v5643)
  t569 = extract<31:24>(v5642)
  t570 = extract<23:16>(v5642)
  t571 = extract<15:8>(v5642)
  t572 = extract<63:56>(v6667)
  t573 = extract<55:48>(v6667)
  t574 = extract<47:40>(v6667)
  t575 = extract<39:32>(v6667)
  t576 = extract<31:24>(v6667)
  t577 = extract<23:16>(v6667)
  t578 = extract<15:8>(v6667)
  t579 = extract<63:56>(v6189)
  t580 = extract<55:48>(v6189)
  t581 = extract<47:40>(v6189)
  t582 = extract<39:32>(v6189)
  t583 = extract<31:24>(v6189)
  t584 = extract<23:16>(v6189)
  t585 = extract<15:8>(v6189)
  t586 = extract<63:56>(v6308)
  t587 = extract<55:48>(v6308)
  t588 = extract<47:40>(v6308)
  t589 = extract<39:32>(v6308)
  t590 = extract<31:24>(v6308)
  t591 = extract<23:16>(v6308)
  t592 = extract<15:8>(v6308)
  t593 = extract<63:56>(v6378)
  t594 = extract<55:48>(v6378)
  t595 = extract<47:40>(v6378)
  t596 = extract<39:32>(v6378)
  t597 = extract<31:24>(v6378)
  t598 = extract<23:16>(v6378)
  t599 = extract<15:8>(v6378)
  t600 = extract<63:56>(v6497)
  t601 = extract<55:48>(v6497)
  t602 = extract<47:40>(v6497)
  t603 = extract<39:32>(v6497)
  t604 = extract<31:24>(v6497)
  t605 = extract<23:16>(v6497)
  t606 = extract<15:8>(v6497)
  t607 = extract<63:56>(v6631)
  t608 = extract<55:48>(v6631)
  t609 = extract<47:40>(v6631)
  t610 = extract<39:32>(v6631)
  t611 = extract<31:24>(v6631)
  t612 = extract<23:16>(v6631)
  t613 = extract<15:8>(v6631)
  t614 = (extract<31:0>(v6869) ^ extract<31:0>(v6891))
  t615 = (0xad93adbb * v6898)
  t616 = (extract<31:0>(v6920) ^ extract<31:0>(v6942))
  t617 = (0x6ed74a93 * v6949)
  t618 = (v6957 ^ v6906)
  t619 = ((extract<7:0>(v6962) ^ 0x37) + 0x11)
  t620 = zext<?>(v6992)
  t621 = extract<63:56>(v7077)
  t622 = extract<55:48>(v7077)
  t623 = extract<47:40>(v7077)
  t624 = extract<39:32>(v7077)
  t625 = extract<31:24>(v7077)
  t626 = extract<23:16>(v7077)
  t627 = extract<15:8>(v7077)
  t628 = extract<63:56>(v7244)
  t629 = extract<55:48>(v7244)
  t630 = extract<47:40>(v7244)
  t631 = extract<39:32>(v7244)
  t632 = extract<31:24>(v7244)
  t633 = extract<23:16>(v7244)
  t634 = extract<15:8>(v7244)
  t635 = extract<63:56>(v7395)
  t636 = extract<55:48>(v7395)
  t637 = extract<47:40>(v7395)
  t638 = extract<39:32>(v7395)
  t639 = extract<31:24>(v7395)
  t640 = extract<23:16>(v7395)
  t641 = extract<15:8>(v7395)
  t642 = extract<63:56>(v7530)
  t643 = extract<55:48>(v7530)
  t644 = extract<47:40>(v7530)
  t645 = extract<39:32>(v7530)
  t646 = extract<31:24>(v7530)
  t647 = extract<23:16>(v7530)
  t648 = extract<15:8>(v7530)
  t649 = extract<63:56>(v7605)
  t650 = extract<55:48>(v7605)
  t651 = extract<47:40>(v7605)
  t652 = extract<39:32>(v7605)
  t653 = extract<31:24>(v7605)
  t654 = extract<23:16>(v7605)
  t655 = extract<15:8>(v7605)
  t656 = extract<63:56>(v7840)
  t657 = extract<55:48>(v7840)
  t658 = extract<47:40>(v7840)
  t659 = extract<39:32>(v7840)
  t660 = extract<31:24>(v7840)
  t661 = extract<23:16>(v7840)
  t662 = extract<15:8>(v7840)
  t663 = extract<63:56>(v7844)
  t664 = extract<55:48>(v7844)
  t665 = extract<47:40>(v7844)
  t666 = extract<39:32>(v7844)
  t667 = extract<31:24>(v7844)
  t668 = extract<23:16>(v7844)
  t669 = extract<15:8>(v7844)
  t670 = extract<63:56>(v7864)
  t671 = extract<55:48>(v7864)
  t672 = extract<47:40>(v7864)
  t673 = extract<39:32>(v7864)
  t674 = extract<31:24>(v7864)
  t675 = extract<23:16>(v7864)
  t676 = extract<15:8>(v7864)
  t677 = extract<63:56>(v7860)
  t678 = extract<55:48>(v7860)
  t679 = extract<47:40>(v7860)
  t680 = extract<39:32>(v7860)
  t681 = extract<31:24>(v7860)
  t682 = extract<23:16>(v7860)
  t683 = extract<15:8>(v7860)
  t684 = extract<63:56>(v7818)
  t685 = extract<55:48>(v7818)
  t686 = extract<47:40>(v7818)
  t687 = extract<39:32>(v7818)
  t688 = extract<31:24>(v7818)
  t689 = extract<23:16>(v7818)
  t690 = extract<15:8>(v7818)
  t691 = extract<63:56>(v7874)
  t692 = extract<55:48>(v7874)
  t693 = extract<47:40>(v7874)
  t694 = extract<39:32>(v7874)
  t695 = extract<31:24>(v7874)
  t696 = extract<23:16>(v7874)
  t697 = extract<15:8>(v7874)
  t698 = extract<63:56>(v7852)
  t699 = extract<55:48>(v7852)
  t700 = extract<47:40>(v7852)
  t701 = extract<39:32>(v7852)
  t702 = extract<31:24>(v7852)
  t703 = extract<23:16>(v7852)
  t704 = extract<15:8>(v7852)
  t705 = extract<63:56>(v8000)
  t706 = extract<55:48>(v8000)
  t707 = extract<47:40>(v8000)
  t708 = extract<39:32>(v8000)
  t709 = extract<31:24>(v8000)
  t710 = extract<23:16>(v8000)
  t711 = extract<15:8>(v8000)
  t712 = extract<63:56>(v8002)
  t713 = extract<55:48>(v8002)
  t714 = extract<47:40>(v8002)
  t715 = extract<39:32>(v8002)
  t716 = extract<31:24>(v8002)
  t717 = extract<23:16>(v8002)
  t718 = extract<15:8>(v8002)
  t719 = extract<31:0>(v8142)
  t720 = -(v8189)
  t721 = extract<63:56>(v7846)
  t722 = extract<55:48>(v7846)
  t723 = extract<47:40>(v7846)
  t724 = extract<39:32>(v7846)
  t725 = extract<31:24>(v7846)
  t726 = extract<23:16>(v7846)
  t727 = extract<15:8>(v7846)
  t728 = extract<7:0>(v8270)
  t729 = (0x2 * extract<7:0>(v8270))
  t730 = (0x3 * extract<7:0>(v8270))
  t731 = (0x4 * extract<7:0>(v8270))
  t732 = (0x5 * extract<7:0>(v8270))
  t733 = (0x6 * extract<7:0>(v8270))
  t734 = (0x7 * extract<7:0>(v8270))
  t735 = (0x8 * extract<7:0>(v8270))
  t736 = (0x9 * extract<7:0>(v8270))
  t737 = (0xa * extract<7:0>(v8270))
  t738 = (0xb * extract<7:0>(v8270))
  t739 = (0xc * extract<7:0>(v8270))
  t740 = (0xd * extract<7:0>(v8270))
  t741 = (0xe * extract<7:0>(v8270))
  t742 = (0xf * extract<7:0>(v8270))
  t743 = (0x10 * extract<7:0>(v8270))
  t744 = (0x11 * extract<7:0>(v8270))
  t745 = (0x12 * extract<7:0>(v8270))
  t746 = (0x13 * extract<7:0>(v8270))
  t747 = (0x14 * extract<7:0>(v8270))
  t748 = (0x15 * extract<7:0>(v8270))
  t749 = (0x16 * extract<7:0>(v8270))
  t750 = (0x17 * extract<7:0>(v8270))
  t751 = (0x18 * extract<7:0>(v8270))
  t752 = (0x19 * extract<7:0>(v8270))
  t753 = (0x1a * extract<7:0>(v8270))
  t754 = (0x1b * extract<7:0>(v8270))
  t755 = (0x1c * extract<7:0>(v8270))
  t756 = (0x1d * extract<7:0>(v8270))
  t757 = (0x1e * extract<7:0>(v8270))
  t758 = (0x1f * extract<7:0>(v8270))
  t759 = (0x20 * extract<7:0>(v8270))
  t760 = (0x21 * extract<7:0>(v8270))
  t761 = (0x22 * extract<7:0>(v8270))
  t762 = (0x23 * extract<7:0>(v8270))
  t763 = (0x24 * extract<7:0>(v8270))
  t764 = (0x25 * extract<7:0>(v8270))
  t765 = (0x26 * extract<7:0>(v8270))
  t766 = (0x27 * extract<7:0>(v8270))
  t767 = (0x28 * extract<7:0>(v8270))
  t768 = (0x29 * extract<7:0>(v8270))
  t769 = (0x2a * extract<7:0>(v8270))
  t770 = (0x2b * extract<7:0>(v8270))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d9cb90: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18077397d: mov rbp, rsp
    rbp = v2809;

    // 0x180773987: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x18077398f: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v2770;

    // 0x1807739cc: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x1807739f0: mov rbx, rdx
    rbx = v2861;

    // 0x1807739fe: add rax, rdi
    rax = t1;

    // 0x180773a08: sub rcx, rax
    rcx = t2;

    // 0x180773a15: add rdx, rcx
    rdx = t3;

    // 0x180773a1c: add rdx, rax
    rdx = v2951;

    // 0x180773a2d: mov rdi, r8
    rdi = v2831;

    // 0x180773a30: mov rdx, r8
    rdx = v2831;

    // 0x180773a33: xor rdx, rax
    rdx = t4;

    // 0x180773a36: imul rdx, rax
    rdx = t5;

    // 0x180773a3a: mov rcx, rdx
    rcx = v3015;

    // 0x180773a3d: shr rcx, 0x3c
    rcx = t6;

    // 0x180773a41: mov rsi, rdx
    rsi = v3015;

    // 0x180773a44: shr rsi, 0x20
    rsi = t7;

    // 0x180773a48: shr rsi, cl
    rsi = t8;

    // 0x180773a4b: xor rsi, rdx
    rsi = t9;

    // 0x180773a4e: mov r10, rsi
    r10 = v3044;

    // 0x180773a5b: mov rsi, r8
    rsi = v2831;

    // 0x180773a5e: xor rsi, rdx
    rsi = t10;

    // 0x180773a61: imul rsi, rdx
    rsi = t11;

    // 0x180773a65: mov rcx, rsi
    rcx = v3064;

    // 0x180773a68: shr rcx, 0x3c
    rcx = t12;

    // 0x180773a6c: mov r8, rsi
    r8 = v3064;

    // 0x180773a6f: shr r8, 0x20
    r8 = t13;

    // 0x180773a73: shr r8, cl
    r8 = t14;

    // 0x180773a76: imul r10, rax
    r10 = t15;

    // 0x180773a7a: xor r8, rsi
    r8 = t16;

    // 0x180773a7d: imul r8, rdx
    r8 = t17;

    // 0x180773a9d: xor r8, r10
    r8 = t18;

    // 0x180773aad: xor rax, r8
    rax = t19;

    // 0x180773ab4: setne r11b
    r11 = t20;

    // 0x180773ac6: mov rdx, rdi
    rdx = v3004;

    // 0x180773ac9: xor rdx, rax
    rdx = t21;

    // 0x180773acc: imul rdx, rax
    rdx = t22;

    // 0x180773ad0: mov rcx, rdx
    rcx = v3194;

    // 0x180773ad3: shr rcx, 0x3c
    rcx = t23;

    // 0x180773ad7: mov rsi, rdx
    rsi = v3194;

    // 0x180773ada: shr rsi, 0x20
    rsi = t24;

    // 0x180773ade: shr rsi, cl
    rsi = t25;

    // 0x180773ae1: xor rsi, rdx
    rsi = t26;

    // 0x180773ae4: imul rsi, rax
    rsi = t27;

    // 0x180773aec: xor rsi, r10
    rsi = t28;

    // 0x180773afb: xor rax, rsi
    rax = t29;

    // 0x180773b02: setne cl
    rcx = t30;

    // 0x180773b13: mov rdx, rdi
    rdx = v3004;

    // 0x180773b16: xor rdx, rax
    rdx = t31;

    // 0x180773b19: imul rdx, rax
    rdx = t32;

    // 0x180773b1d: mov rcx, rdx
    rcx = v3303;

    // 0x180773b20: shr rcx, 0x3c
    rcx = t33;

    // 0x180773b24: mov rsi, rdx
    rsi = v3303;

    // 0x180773b27: shr rsi, 0x20
    rsi = t34;

    // 0x180773b2b: shr rsi, cl
    rsi = t35;

    // 0x180773b2e: xor rsi, rdx
    rsi = t36;

    // 0x180773b31: imul rsi, rax
    rsi = t37;

    // 0x180773b35: xor rsi, r10
    rsi = t38;

    // 0x180773b44: xor rax, rsi
    rax = t39;

    // 0x180773b4b: setne cl
    rcx = t40;

    // 0x180773b78: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180773b87: imul rdx, rax
    rdx = t41;

    // 0x180773b8b: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x180773b95: mov eax, r15d
    rax = t42;

    // 0x180773b98: and eax, ebx
    rax = t43;

    // 0x180773b9a: lea r9d, [rdx + r15]
    r9 = t44;

    // 0x180773b9e: and r9d, ebx
    r9 = t45;

    // 0x180773ba1: mov rsi, r15
    rsi = v3450;

    // 0x180773ba4: shr rsi, 0x15
    rsi = t46;

    // 0x180773ba8: mov r8d, esi
    r8 = t47;

    // 0x180773bab: and r8d, ebx
    r8 = t48;

    // 0x180773bae: mov r13, rdx
    r13 = v3446;

    // 0x180773bb1: shr r13, 0x15
    r13 = t49;

    // 0x180773bbb: seta r10b
    r10 = t50;

    // 0x180773bbf: add r13d, r10d
    r13 = t51;

    // 0x180773bc2: add esi, r13d
    rsi = t52;

    // 0x180773bc5: mov ecx, esi
    rcx = t52;

    // 0x180773bc7: shl rsi, 0x15
    rsi = t53;

    // 0x180773bcb: or r9, rsi
    r9 = t54;

    // 0x180773bce: and ecx, ebx
    rcx = t55;

    // 0x180773bd0: mov rax, r15
    rax = v3450;

    // 0x180773bd3: shr rax, 0x2a
    rax = t56;

    // 0x180773bd7: mov r14d, eax
    r14 = t57;

    // 0x180773bda: and r14d, ebx
    r14 = t58;

    // 0x180773bdd: mov rsi, rdx
    rsi = v3446;

    // 0x180773be0: shr rsi, 0x2a
    rsi = t59;

    // 0x180773be9: seta dil
    rdi = t60;

    // 0x180773bf6: sete cl
    rcx = t61;

    // 0x180773bf9: mov r13d, ecx
    r13 = t62;

    // 0x180773bfc: and r13d, r10d
    r13 = t63;

    // 0x180773bff: or r13d, edi
    r13 = t64;

    // 0x180773c02: add r13d, esi
    r13 = t65;

    // 0x180773c0f: and rsi, r9
    rsi = t66;

    // 0x180773c12: add eax, r13d
    rax = t67;

    // 0x180773c15: and ebx, eax
    rbx = t68;

    // 0x180773c17: shl rax, 0x2a
    rax = t69;

    // 0x180773c1b: or rsi, rax
    rsi = t70;

    // 0x180773c1e: mov rax, r15
    rax = v3450;

    // 0x180773c21: shr rax, 0x3f
    rax = t71;

    // 0x180773c25: shr rdx, 0x3f
    rdx = t72;

    // 0x180773c29: xor eax, edx
    rax = t73;

    // 0x180773c2e: seta dl
    rdx = t74;

    // 0x180773c31: and cl, r10b
    rcx = t75;

    // 0x180773c34: or dil, cl
    rdi = t76;

    // 0x180773c3e: sete cl
    rcx = t77;

    // 0x180773c41: and cl, dil
    rcx = t78;

    // 0x180773c44: or cl, dl
    rcx = t79;

    // 0x180773c46: xor cl, al
    rcx = t80;

    // 0x180773c48: movzx eax, cl
    rax = t81;

    // 0x180773c4b: shl rax, 0x3f
    rax = t82;

    // 0x180773c4f: mov rcx, rsi
    rcx = v3687;

    // 0x180773c52: btr rcx, 0x3f
    rcx = t83;

    // 0x180773c57: or rcx, rax
    rcx = t84;

    // 0x180773c64: mov rsi, rcx
    rsi = v3788;

    // 0x180773c67: mov rdi, rcx
    rdi = v3788;

    // 0x180773c6a: xor rsi, rdx
    rsi = t85;

    // 0x180773c6d: imul rsi, rdx
    rsi = t86;

    // 0x180773c71: mov rcx, rsi
    rcx = v3808;

    // 0x180773c74: shr rcx, 0x3c
    rcx = t87;

    // 0x180773c78: mov rax, rsi
    rax = v3808;

    // 0x180773c7b: shr rax, 0x20
    rax = t88;

    // 0x180773c7f: shr rax, cl
    rax = t89;

    // 0x180773c82: xor rax, rsi
    rax = t90;

    // 0x180773c85: imul rax, rdx
    rax = t91;

    // 0x180773c93: mov rsi, rdi
    rsi = v3799;

    // 0x180773c96: xor rsi, rdx
    rsi = t92;

    // 0x180773c99: imul rsi, rdx
    rsi = t93;

    // 0x180773c9d: mov rcx, rsi
    rcx = v3859;

    // 0x180773ca0: shr rcx, 0x3c
    rcx = t94;

    // 0x180773ca4: mov r14, rsi
    r14 = v3859;

    // 0x180773ca7: shr r14, 0x20
    r14 = t95;

    // 0x180773cab: shr r14, cl
    r14 = t96;

    // 0x180773cae: xor r14, rsi
    r14 = t97;

    // 0x180773cb1: imul r14, rdx
    r14 = t98;

    // 0x180773cb5: xor rax, r14
    rax = t99;

    // 0x180773cc2: xor rdx, rax
    rdx = t100;

    // 0x180773ccf: mov rsi, rdi
    rsi = v3799;

    // 0x180773cd2: mov r8, rdi
    r8 = v3799;

    // 0x180773cdc: xor rsi, rax
    rsi = t101;

    // 0x180773cdf: imul rsi, rax
    rsi = t102;

    // 0x180773ce3: mov rcx, rsi
    rcx = v3939;

    // 0x180773ce6: shr rcx, 0x3c
    rcx = t103;

    // 0x180773cea: mov rdi, rsi
    rdi = v3939;

    // 0x180773ced: shr rdi, 0x20
    rdi = t104;

    // 0x180773cf1: shr rdi, cl
    rdi = t105;

    // 0x180773cf4: xor rdi, rsi
    rdi = t106;

    // 0x180773cf7: imul rdi, rax
    rdi = t107;

    // 0x180773cfb: xor rdi, r14
    rdi = t108;

    // 0x180773d08: xor rax, rdi
    rax = t109;

    // 0x180773d0b: or rax, rdx
    rax = t110;

    // 0x180773d0e: sete dl
    rdx = t111;

    // 0x180773d1b: mov rsi, r8
    rsi = v3919;

    // 0x180773d1e: xor rsi, rax
    rsi = t112;

    // 0x180773d21: imul rsi, rax
    rsi = t113;

    // 0x180773d25: mov rcx, rsi
    rcx = v4015;

    // 0x180773d28: shr rcx, 0x3c
    rcx = t114;

    // 0x180773d2c: mov rdi, rsi
    rdi = v4015;

    // 0x180773d2f: shr rdi, 0x20
    rdi = t115;

    // 0x180773d33: shr rdi, cl
    rdi = t116;

    // 0x180773d36: xor rdi, rsi
    rdi = t117;

    // 0x180773d39: imul rdi, rax
    rdi = t118;

    // 0x180773d3d: mov r10, qword ptr [rbp - 0x40]
    r10 = v2861;

    // 0x180773d41: and dl, r10b
    rdx = t119;

    // 0x180773d44: xor rdi, r14
    rdi = t120;

    // 0x180773d56: sete cl
    rcx = t121;

    // 0x180773d59: mov rdi, rcx
    rdi = v4088;

    // 0x180773d66: mov rsi, r15
    rsi = v3450;

    // 0x180773d69: xor rsi, rax
    rsi = t122;

    // 0x180773d6c: imul rsi, rax
    rsi = t123;

    // 0x180773d70: mov rcx, rsi
    rcx = v4103;

    // 0x180773d73: shr rcx, 0x3c
    rcx = t124;

    // 0x180773d77: mov rbx, r12
    rbx = v2673;

    // 0x180773d7a: mov r12, rsi
    r12 = v4103;

    // 0x180773d7d: shr r12, 0x20
    r12 = t125;

    // 0x180773d81: shr r12, cl
    r12 = t126;

    // 0x180773d89: mov r9, rdi
    r9 = v4136;

    // 0x180773d93: xor r12, rsi
    r12 = t127;

    // 0x180773d96: imul r12, rax
    r12 = t128;

    // 0x180773da4: mov rdx, r15
    rdx = v3450;

    // 0x180773da7: xor rdx, rax
    rdx = t129;

    // 0x180773daa: imul rdx, rax
    rdx = t130;

    // 0x180773dae: mov rcx, rdx
    rcx = v4178;

    // 0x180773db1: shr rcx, 0x3c
    rcx = t131;

    // 0x180773db5: mov rsi, rdx
    rsi = v4178;

    // 0x180773db8: shr rsi, 0x20
    rsi = t132;

    // 0x180773dbc: shr rsi, cl
    rsi = t133;

    // 0x180773dbf: xor rsi, rdx
    rsi = t134;

    // 0x180773dc2: imul rsi, rax
    rsi = t135;

    // 0x180773dc6: xor rsi, r12
    rsi = t136;

    // 0x180773dd3: xor rdx, rsi
    rdx = t137;

    // 0x180773de0: mov rdi, r15
    rdi = v3450;

    // 0x180773de7: xor rdi, rsi
    rdi = t138;

    // 0x180773dea: imul rdi, rsi
    rdi = t139;

    // 0x180773dee: mov rcx, rdi
    rcx = v4256;

    // 0x180773df1: shr rcx, 0x3c
    rcx = t140;

    // 0x180773df5: mov rax, rdi
    rax = v4256;

    // 0x180773df8: shr rax, 0x20
    rax = t141;

    // 0x180773dfc: shr rax, cl
    rax = t142;

    // 0x180773dff: xor rax, rdi
    rax = t143;

    // 0x180773e02: imul rax, rsi
    rax = t144;

    // 0x180773e06: xor rax, r12
    rax = t145;

    // 0x180773e13: xor r15, rsi
    r15 = t146;

    // 0x180773e16: imul r15, rsi
    r15 = t147;

    // 0x180773e1a: mov rcx, r15
    rcx = v4312;

    // 0x180773e1d: shr rcx, 0x3c
    rcx = t148;

    // 0x180773e21: mov r8, r15
    r8 = v4312;

    // 0x180773e24: shr r8, 0x20
    r8 = t149;

    // 0x180773e28: shr r8, cl
    r8 = t150;

    // 0x180773e35: xor rcx, rax
    rcx = t151;

    // 0x180773e38: or rcx, rdx
    rcx = t152;

    // 0x180773e3b: xor r8, r15
    r8 = t153;

    // 0x180773e3e: imul r8, rsi
    r8 = t154;

    // 0x180773e42: xor r8, r12
    r8 = t155;

    // 0x180773e4f: xor rax, r8
    rax = t156;

    // 0x180773e54: or rax, rcx
    rax = t157;

    // 0x180773e57: sete dl
    rdx = t158;

    // 0x180773e5a: mov rax, r10
    rax = v4055;

    // 0x180773e63: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3377;

    // 0x180773e67: or rcx, qword ptr [rbp - 0x80]
    rcx = t159;

    // 0x180773e6b: or r11, rcx
    r11 = t160;

    // 0x180773e74: mov rcx, r9
    rcx = v4143;

    // 0x180773e77: or rcx, rax
    rcx = v4402;

    // 0x180773e88: or r11, rax
    r11 = v4429;

    // 0x180773e8b: or r11, rcx
    r11 = v4478;

    // 0x180773e98: imul rax, r11
    rax = t161;

    // 0x180773ea6: add rcx, rax
    rcx = t162;

    // 0x180773ea9: mov r15, rcx
    r15 = v4500;

    // 0x180773eb3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3117;

    // 0x180773ecf: add r9, rcx
    r9 = v4512;

    // 0x180773ee0: mov rdx, qword ptr [rbx + 0x1a8]
    rdx = v2755;

    // 0x180773ef1: mov r10, rdx
    r10 = v4553;

    // 0x180773efb: mov rcx, r10
    rcx = v4566;

    // 0x180773f02: mov rdi, r10
    rdi = v4566;

    // 0x180773f2a: mov r8, rdx
    r8 = v4553;

    // 0x180773f34: mov rcx, r8
    rcx = v4627;

    // 0x180773f3b: mov rax, r8
    rax = v4627;

    // 0x180773f52: mov r11, rdx
    r11 = v4553;

    // 0x180773f5c: mov rcx, r11
    rcx = v4674;

    // 0x180773f63: mov r8, r11
    r8 = v4674;

    // 0x180773f85: mov r10, rdx
    r10 = v4553;

    // 0x180773f8f: mov rcx, r10
    rcx = v4736;

    // 0x180773f96: mov r11, r10
    r11 = v4736;

    // 0x180773fc4: mov r10, rsi
    r10 = v4794;

    // 0x180773fc7: mov rsi, qword ptr [rbx + 0x1a0]
    rsi = v2742;

    // 0x180773fe7: mov rsi, qword ptr [rbx + 0x198]
    rsi = v2729;

    // 0x180774036: mov r11, rdx
    r11 = v4553;

    // 0x180774040: mov rcx, r11
    rcx = v4935;

    // 0x180774047: mov r15, r11
    r15 = v4935;

    // 0x18077407e: mov r11, rdx
    r11 = v4553;

    // 0x180774088: mov rcx, r11
    rcx = v5022;

    // 0x18077408f: mov rdi, r11
    rdi = v5022;

    // 0x180774096: shr rdi, cl
    rdi = v5037;

    // 0x1807740b4: mov r10, rdx
    r10 = v4553;

    // 0x1807740be: mov rcx, r10
    rcx = v5091;

    // 0x1807740c5: mov r11, r10
    r11 = v5091;

    // 0x1807740cc: shr r11, cl
    r11 = v5106;

    // 0x1807740f0: mov r10, rdx
    r10 = v4553;

    // 0x1807740fa: mov rcx, r10
    rcx = v5158;

    // 0x180774101: mov r15, r10
    r15 = v5158;

    // 0x18077412c: mov rax, rbx
    rax = v4116;

    // 0x180774136: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x18077413d: mov rcx, qword ptr [rbx + 0x38]
    rcx = v2050;

    // 0x180774148: mov rcx, qword ptr [rbx + 0x50]
    rcx = v2234;

    // 0x180774150: mov rcx, qword ptr [rbx + 0x78]
    rcx = v2048;

    // 0x18077415b: mov rcx, qword ptr [rbx + 0x80]
    rcx = v2049;

    // 0x180774169: mov rcx, qword ptr [rbx + 0xc8]
    rcx = v2051;

    // 0x180774177: mov rbx, qword ptr [rbx + 0xf0]
    rbx = v2247;

    // 0x18077417e: mov rcx, qword ptr [rax + 0x138]
    rcx = v2053;

    // 0x18077418c: mov rcx, qword ptr [rax + 0x170]
    rcx = v2411;

    // 0x1807741a4: mov rax, qword ptr [rbp - 0x20]
    rax = v2983;

    // 0x1807741c1: mov rax, rdx
    rax = v4553;

    // 0x1807741cb: mov rcx, rax
    rcx = v5381;

    // 0x1807741d2: mov r15, rax
    r15 = v5381;

    // 0x180774206: mov rdi, rcx
    rdi = v5458;

    // 0x18077421a: mov rcx, rdx
    rcx = v5471;

    // 0x180774221: mov r8, rdx
    r8 = v5471;

    // 0x180774243: mov rax, r8
    rax = v5529;

    // 0x180774246: sub rax, rsi
    rax = v5547;

    // 0x18077425a: add rdx, rsi
    rdx = v5214;

    // 0x18077425d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3261;

    // 0x180774261: or rsi, qword ptr [rbp - 0x10]
    rsi = t163;

    // 0x180774265: mov rax, qword ptr [rbp - 0x48]
    rax = v2833;

    // 0x18077427e: sub rdi, rdx
    rdi = v5612;

    // 0x180774281: imul rdi, rcx
    rdi = v5614;

    // 0x180774288: or rsi, qword ptr [rbp - 0x58]
    rsi = t164;

    // 0x18077428c: sete r13b
    r13 = t165;

    // 0x180774290: and r13d, eax
    r13 = t166;

    // 0x18077429d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3004;

    // 0x1807742a1: xor rsi, rax
    rsi = t167;

    // 0x1807742a4: imul rsi, rax
    rsi = t168;

    // 0x1807742a8: mov rcx, rsi
    rcx = v5661;

    // 0x1807742ab: shr rcx, 0x3c
    rcx = t169;

    // 0x1807742af: mov r8, rsi
    r8 = v5661;

    // 0x1807742b2: shr r8, 0x20
    r8 = t170;

    // 0x1807742b6: shr r8, cl
    r8 = t171;

    // 0x1807742b9: xor r8, rsi
    r8 = t172;

    // 0x1807742bc: imul r8, rax
    r8 = t173;

    // 0x1807742c0: xor r8, qword ptr [rbp - 0x68]
    r8 = t174;

    // 0x1807742c8: mov rax, r8
    rax = v5701;

    // 0x1807742cb: sub rax, rdx
    rax = v5719;

    // 0x1807742ce: sub rax, rdi
    rax = t175;

    // 0x1807742db: add rsi, rax
    rsi = t176;

    // 0x1807742e8: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3799;

    // 0x1807742ef: xor r9, rax
    r9 = t177;

    // 0x1807742f2: imul r9, rax
    r9 = t178;

    // 0x1807742f6: mov rcx, r9
    rcx = v5758;

    // 0x1807742f9: shr rcx, 0x3c
    rcx = t179;

    // 0x1807742fd: mov r8, r9
    r8 = v5758;

    // 0x180774300: shr r8, 0x20
    r8 = t180;

    // 0x180774304: shr r8, cl
    r8 = t181;

    // 0x180774307: xor r8, r9
    r8 = t182;

    // 0x18077430a: imul r8, rax
    r8 = t183;

    // 0x18077430e: xor r8, r14
    r8 = t184;

    // 0x180774311: mov r9, r8
    r9 = v5798;

    // 0x180774318: imul rsi, r13
    rsi = t185;

    // 0x18077431c: lea rax, [rdx + rdi]
    rax = v5622;

    // 0x180774320: add rax, rsi
    rax = t186;

    // 0x18077432d: sub r14, rax
    r14 = t187;

    // 0x18077433d: add rax, r14
    rax = v5824;

    // 0x180774340: sub r9, rax
    r9 = t188;

    // 0x18077434d: mov r10, qword ptr [rbp - 0x28]
    r10 = v3450;

    // 0x180774351: xor r10, r8
    r10 = t189;

    // 0x180774354: imul r10, r8
    r10 = t190;

    // 0x180774358: mov rcx, r10
    rcx = v5886;

    // 0x18077435b: shr rcx, 0x3c
    rcx = t191;

    // 0x18077435f: mov r15, r10
    r15 = v5886;

    // 0x180774362: shr r15, 0x20
    r15 = t192;

    // 0x180774366: shr r15, cl
    r15 = t193;

    // 0x180774373: add rcx, r9
    rcx = t194;

    // 0x180774376: xor r15, r10
    r15 = t195;

    // 0x180774379: imul r15, r8
    r15 = t196;

    // 0x18077437d: xor r15, r12
    r15 = t197;

    // 0x180774384: mov r8, r15
    r8 = v5936;

    // 0x180774387: sub r8, rdx
    r8 = v5954;

    // 0x18077438a: sub r8, rdi
    r8 = t198;

    // 0x18077438d: sub r8, rsi
    r8 = t199;

    // 0x180774390: sub r8, r14
    r8 = v5972;

    // 0x180774393: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4136;

    // 0x18077439e: sub r8, rcx
    r8 = v5980;

    // 0x1807743ab: add rdx, r8
    rdx = t200;

    // 0x1807743ae: add rax, qword ptr [rbp - 0x30]
    rax = t201;

    // 0x1807743b2: add rax, rcx
    rax = v6012;

    // 0x1807743bf: add rcx, rax
    rcx = t202;

    // 0x1807743c2: mov r12, qword ptr [rbp - 0x40]
    r12 = v4402;

    // 0x1807743ca: add rcx, rdx
    rcx = v6030;

    // 0x1807743d1: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5258;

    // 0x1807743d8: sub rbx, rdx
    rbx = t203;

    // 0x1807743db: imul rbx, qword ptr [rbp - 0x10]
    rbx = v6065;

    // 0x1807743ea: imul rcx, rdx
    rcx = t204;

    // 0x1807743ee: sub rcx, rbx
    rcx = t205;

    // 0x1807743f1: imul rcx, r13
    rcx = t206;

    // 0x1807743f5: add rcx, rbx
    rcx = t207;

    // 0x180774402: imul rax, rdx
    rax = t208;

    // 0x180774406: add rdx, rcx
    rdx = t209;

    // 0x180774409: sub rax, rcx
    rax = t210;

    // 0x18077440c: neg rcx
    rcx = t211;

    // 0x18077440f: mov rsi, rcx
    rsi = v6125;

    // 0x180774416: add rdx, rsi
    rdx = v6109;

    // 0x180774419: sub rax, rsi
    rax = v6117;

    // 0x18077441c: sub rcx, rsi
    rcx = v6125;

    // 0x18077441f: mov r8, r9
    r8 = v5988;

    // 0x180774426: add rdx, rax
    rdx = v6139;

    // 0x180774429: sub rcx, rax
    rcx = v6155;

    // 0x180774430: add rcx, rdx
    rcx = v6169;

    // 0x180774433: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2833;

    // 0x180774441: or rdx, qword ptr [rbp - 0xe8]
    rdx = v4465;

    // 0x180774452: mov r9, qword ptr [rbp - 0xc8]
    r9 = v5284;

    // 0x180774459: imul rax, r9
    rax = t212;

    // 0x18077445d: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5355;

    // 0x180774464: sub r9, rdi
    r9 = v6221;

    // 0x180774467: or rdx, r13
    rdx = v5643;

    // 0x18077446a: mov rsi, rdx
    rsi = v6237;

    // 0x18077446d: imul rsi, r9
    rsi = t213;

    // 0x180774471: sub rax, rdi
    rax = v6223;

    // 0x180774474: add rdi, rsi
    rdi = v6246;

    // 0x180774477: sub rax, rsi
    rax = t214;

    // 0x18077447a: sub r9, rsi
    r9 = t215;

    // 0x180774481: mov r15, r8
    r15 = v6163;

    // 0x180774484: add rdi, rax
    rdi = v6258;

    // 0x180774487: sub r9, rax
    r9 = v6274;

    // 0x18077448e: add r9, rdi
    r9 = v6288;

    // 0x18077449e: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5325;

    // 0x1807744a5: add rsi, r10
    rsi = t216;

    // 0x1807744a8: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5297;

    // 0x1807744af: sub r8, rsi
    r8 = t217;

    // 0x1807744bc: add rax, r8
    rax = t218;

    // 0x1807744bf: mov r14, qword ptr [rbp - 0x50]
    r14 = v4447;

    // 0x1807744c3: or rdx, r14
    rdx = v6237;

    // 0x1807744c6: imul rdx, rax
    rdx = t219;

    // 0x1807744d4: add rax, rsi
    rax = t220;

    // 0x1807744d7: add rax, rdx
    rax = t221;

    // 0x1807744e7: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3433;

    // 0x1807744ee: mov rsi, r10
    rsi = v6325;

    // 0x1807744f1: sub rsi, rdi
    rsi = t222;

    // 0x1807744f4: add rsi, rdx
    rsi = t223;

    // 0x180774501: add rdx, rsi
    rdx = t224;

    // 0x180774504: mov r8, qword ptr [rbp - 0x10]
    r8 = v5594;

    // 0x180774508: imul rdx, r8
    rdx = v6417;

    // 0x180774516: imul rsi, rdi
    rsi = t225;

    // 0x18077451a: sub rsi, rdx
    rsi = t226;

    // 0x180774521: imul rsi, r13
    rsi = t227;

    // 0x180774525: add rsi, rdx
    rsi = t228;

    // 0x180774528: add rdi, rsi
    rdi = t229;

    // 0x18077452b: neg rsi
    rsi = t230;

    // 0x18077452e: mov r11, qword ptr [rbp - 0x18]
    r11 = v5842;

    // 0x180774532: or r14, r11
    r14 = v6484;

    // 0x180774539: add r14, rdi
    r14 = v6468;

    // 0x18077453c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3450;

    // 0x180774540: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5310;

    // 0x180774547: sub rdx, rdi
    rdx = t231;

    // 0x18077454a: imul rdx, r8
    rdx = v6509;

    // 0x180774558: imul rsi, rdi
    rsi = t232;

    // 0x18077455c: sub rsi, rdx
    rsi = t233;

    // 0x18077455f: imul rsi, r13
    rsi = t234;

    // 0x180774563: add rsi, rdx
    rsi = t235;

    // 0x180774570: imul rdx, rdi
    rdx = t236;

    // 0x180774574: add rdi, rsi
    rdi = t237;

    // 0x180774577: sub rdx, rsi
    rdx = t238;

    // 0x18077457a: neg rsi
    rsi = t239;

    // 0x18077457d: mov r8, rsi
    r8 = v6569;

    // 0x180774584: add rdi, r8
    rdi = v6553;

    // 0x180774587: sub rdx, r8
    rdx = v6561;

    // 0x18077458a: sub rsi, r8
    rsi = v6569;

    // 0x180774591: add rdi, rdx
    rdi = v6583;

    // 0x180774594: sub rsi, rdx
    rsi = v6599;

    // 0x18077459b: add rsi, rdi
    rsi = v6611;

    // 0x1807745b4: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4991;

    // 0x1807745c2: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4116;

    // 0x1807745c9: mov rdx, qword ptr [rbp - 8]
    rdx = v6044;

    // 0x1807745f5: mov rax, qword ptr [rbp - 0x20]
    rax = v5500;

    // 0x1807745f9: or rcx, rax
    rcx = v6737;

    // 0x180774603: mov r9, qword ptr [rbp - 0x100]
    r9 = v4835;

    // 0x18077460a: imul r9, rcx
    r9 = v6759;

    // 0x180774618: mov rbx, qword ptr [rbp - 0x108]
    rbx = v5051;

    // 0x18077462d: add rcx, r14
    rcx = v6773;

    // 0x180774638: sub r14, rcx
    r14 = v6769;

    // 0x180774645: add r13, r14
    r13 = v6806;

    // 0x180774648: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5594;

    // 0x18077464c: imul r13, rcx
    r13 = v6808;

    // 0x180774650: or rcx, r11
    rcx = v6816;

    // 0x180774653: mov r15, qword ptr [rbp - 0x58]
    r15 = v5643;

    // 0x180774657: or rcx, r15
    rcx = t240;

    // 0x18077465a: mov rax, qword ptr [rbp - 0x78]
    rax = v4818;

    // 0x180774661: mov rdi, qword ptr [rbp - 0x110]
    rdi = v5338;

    // 0x180774668: lea rdx, [rax + rdi]
    rdx = v6840;

    // 0x18077466c: imul rdx, rcx
    rdx = t241;

    // 0x18077467a: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3799;

    // 0x180774681: mov r8, r12
    r8 = v6858;

    // 0x180774684: xor r8, rsi
    r8 = t242;

    // 0x180774687: imul r8, rsi
    r8 = t243;

    // 0x18077468b: mov rcx, r8
    rcx = v6869;

    // 0x18077468e: shr rcx, 0x3c
    rcx = t244;

    // 0x180774692: mov r10, r8
    r10 = v6869;

    // 0x180774695: shr r10, 0x20
    r10 = t245;

    // 0x180774699: shr r10, cl
    r10 = t246;

    // 0x18077469c: xor r8d, r10d
    r8 = t247;

    // 0x18077469f: imul esi, r8d
    rsi = t248;

    // 0x1807746ad: xor r12, r8
    r12 = t249;

    // 0x1807746b0: imul r12, r8
    r12 = t250;

    // 0x1807746b4: mov rcx, r12
    rcx = v6920;

    // 0x1807746b7: shr rcx, 0x3c
    rcx = t251;

    // 0x1807746bb: mov r10, r12
    r10 = v6920;

    // 0x1807746be: shr r10, 0x20
    r10 = t252;

    // 0x1807746c2: shr r10, cl
    r10 = t253;

    // 0x1807746c5: xor r12d, r10d
    r12 = t254;

    // 0x1807746c8: imul r8d, r12d
    r8 = t255;

    // 0x1807746cc: xor r8d, esi
    r8 = t256;

    // 0x1807746cf: xor r8b, 0x37
    r8 = t257;

    // 0x1807746d3: add r8b, 0x11
    r8 = t258;

    // 0x1807746de: movzx ecx, r8b
    rcx = t259;

    // 0x1807746e2: or rcx, rdi
    rcx = v6994;

    // 0x1807746e5: sub rax, rdx
    rax = t260;

    // 0x1807746f2: imul rsi, rcx
    rsi = t261;

    // 0x1807746f6: add rsi, rax
    rsi = t262;

    // 0x1807746f9: add rcx, rax
    rcx = t263;

    // 0x180774700: add r9, rdx
    r9 = t264;

    // 0x180774703: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4136;

    // 0x18077470e: sub rcx, rsi
    rcx = v7025;

    // 0x180774711: add r9, rsi
    r9 = v7041;

    // 0x180774714: mov r8, qword ptr [rbp - 0x40]
    r8 = v4402;

    // 0x18077471c: add r9, rcx
    r9 = v7063;

    // 0x18077471f: mov r12, qword ptr [rbp - 0x98]
    r12 = v4116;

    // 0x18077472e: mov rax, qword ptr [rbp - 0x80]
    rax = v4854;

    // 0x180774752: add rcx, qword ptr [rbp - 0x120]
    rcx = t265;

    // 0x180774759: add rcx, rax
    rcx = t266;

    // 0x18077475c: imul rcx, qword ptr [rbp - 0x90]
    rcx = v7130;

    // 0x18077476e: sub rax, rcx
    rax = t267;

    // 0x180774771: imul rax, r15
    rax = t268;

    // 0x180774775: add rax, rcx
    rax = t269;

    // 0x180774778: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5245;

    // 0x18077477c: mov rcx, rsi
    rcx = v7164;

    // 0x18077477f: sub rcx, rax
    rcx = t270;

    // 0x18077478c: add rdx, rcx
    rdx = t271;

    // 0x180774793: add rdx, rax
    rdx = v7156;

    // 0x1807747a0: sub rax, rdx
    rax = t272;

    // 0x1807747a7: add rax, rdx
    rax = v7190;

    // 0x1807747b4: sub rcx, rax
    rcx = t273;

    // 0x1807747c1: add rdx, rax
    rdx = t274;

    // 0x1807747c8: add rdx, rcx
    rdx = v7232;

    // 0x1807747d3: mov rax, qword ptr [rbp - 0x38]
    rax = v5271;

    // 0x1807747eb: mov r9, qword ptr [rbp - 0x118]
    r9 = v5529;

    // 0x1807747f2: sub r9, rcx
    r9 = v7287;

    // 0x180774807: add rcx, rax
    rcx = v7265;

    // 0x18077480a: add rcx, rdx
    rcx = v7311;

    // 0x18077481a: imul rax, r15
    rax = t275;

    // 0x18077481e: add rax, rcx
    rax = t276;

    // 0x18077482b: sub rcx, rax
    rcx = t277;

    // 0x180774832: add rcx, rax
    rcx = v7341;

    // 0x18077483f: sub rax, rcx
    rax = t278;

    // 0x18077484c: add rdx, rcx
    rdx = t279;

    // 0x180774853: add rdx, rax
    rdx = v7383;

    // 0x18077485e: mov rax, qword ptr [rbp - 0x88]
    rax = v4869;

    // 0x180774865: mov r9, qword ptr [rbp - 0x70]
    r9 = v5701;

    // 0x180774869: sub r9, rax
    r9 = t280;

    // 0x18077486c: mov r11, qword ptr [rbp - 0x60]
    r11 = v5936;

    // 0x180774870: sub r11, rax
    r11 = t281;

    // 0x180774873: mov rcx, rsi
    rcx = v7164;

    // 0x180774879: mov rsi, rax
    rsi = v7438;

    // 0x180774886: imul rax, r15
    rax = t282;

    // 0x18077488a: add rcx, rax
    rcx = t283;

    // 0x180774897: add rdx, rcx
    rdx = t284;

    // 0x18077489a: add rdx, qword ptr [rbp - 0x68]
    rdx = t285;

    // 0x1807748a2: sub rax, rdx
    rax = v7450;

    // 0x1807748af: add rcx, rax
    rcx = t286;

    // 0x1807748bc: imul rax, r15
    rax = t287;

    // 0x1807748c0: add rdx, rax
    rdx = v7504;

    // 0x1807748cd: add rax, rdx
    rax = t288;

    // 0x1807748d4: add rax, rcx
    rax = v7518;

    // 0x1807748e9: add rax, r9
    rax = t289;

    // 0x1807748ec: imul rax, r15
    rax = t290;

    // 0x1807748f0: mov r9, r11
    r9 = v7428;

    // 0x1807748f3: sub r9, rax
    r9 = t291;

    // 0x180774900: add rcx, r9
    rcx = t292;

    // 0x180774903: add rsi, rax
    rsi = t293;

    // 0x180774910: add rax, rsi
    rax = t294;

    // 0x180774917: add rax, rcx
    rax = v7593;

    // 0x180774940: imul rcx, r15
    rcx = t295;

    // 0x180774944: sub r14, rcx
    r14 = t296;

    // 0x180774951: add rdx, r14
    rdx = t297;

    // 0x180774959: sub r14, rdx
    r14 = v7652;

    // 0x180774966: add rsi, r14
    rsi = t298;

    // 0x18077496d: sub r14, rsi
    r14 = v7674;

    // 0x18077497a: add rdi, r14
    rdi = t299;

    // 0x180774981: add rax, qword ptr [rbp - 0x38]
    rax = v5271;

    // 0x180774985: add rax, qword ptr [rbp - 0x50]
    rax = v7718;

    // 0x18077498c: add rax, rcx
    rax = t300;

    // 0x18077498f: add rax, rdx
    rax = v7742;

    // 0x180774992: add rax, rsi
    rax = v7750;

    // 0x180774995: add rax, rdi
    rax = v7758;

    // 0x180774998: add rax, qword ptr [rbp - 8]
    rax = t301;

    // 0x1807749a6: add rcx, rax
    rcx = t302;

    // 0x1807749b0: pop rbp
    rbp = v2057;

    // 0x1803a523e: mov rsp, r12
    rsp = v7085;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6189;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6308;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6378;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6497;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6631;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v7077;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7098;

    // 0x180019c50: mov r15, r8
    r15 = v7824;

    // 0x180019c53: mov rbp, rdx
    rbp = v7834;

    // 0x180019c56: mov rsi, rcx
    rsi = v7832;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v4597;

    // 0x180019c6b: mov rdi, r9
    rdi = v7846;

    // 0x180019c6e: imul rdi, rdx
    rdi = t303;

    // 0x180019c72: mov r8, rdi
    r8 = v8012;

    // 0x180019c75: shr r8, 0x20
    r8 = t304;

    // 0x180019c79: mov rcx, rdi
    rcx = v8012;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t305;

    // 0x180019c80: shr r8, cl
    r8 = t306;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v8051;

    // 0x180019c97: sub rcx, r12
    rcx = v8053;

    // 0x180019ca3: xor rdi, r8
    rdi = t307;

    // 0x180019ca6: imul rdi, rdx
    rdi = t308;

    // 0x180019caa: xor rdi, r9
    rdi = t309;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v8049;

    // 0x180019cb8: sub rcx, r13
    rcx = v8103;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v8006;

    // 0x180019cc4: sub rax, r13
    rax = v8051;

    // 0x180019cd1: imul rcx, rdi
    rcx = t310;

    // 0x180019cdf: xor r15, rcx
    r15 = t311;

    // 0x180019ce7: mov rbp, rax
    rbp = v8126;

    // 0x180019cea: mov ecx, r15d
    rcx = t312;

    // 0x180019cfa: imul rcx, rdi
    rcx = t313;

    // 0x180019d08: xor rdx, rcx
    rdx = t314;

    // 0x180019d0b: mov rcx, rdx
    rcx = v8180;

    // 0x180019d0e: xor rcx, rbp
    rcx = v8187;

    // 0x180019d11: add rbp, rax
    rbp = v8126;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v8124;

    // 0x180019d23: cmova rbp, rdx
    rbp = t315;

    // 0x180019d31: imul rax, rdi
    rax = t316;

    // 0x180019d44: xor rcx, r9
    rcx = t317;

    // 0x180019d47: xor rcx, rax
    rcx = t318;

    // 0x180019d54: imul rax, rdi
    rax = t319;

    // 0x180019d5f: sub r8, rax
    r8 = t320;

    // 0x180019d62: mov rdx, rbp
    rdx = v8233;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t321;
    *(uint8_t*)0x7fff001fee4e = t322;
    *(uint8_t*)0x7fff001fee4d = t323;
    *(uint8_t*)0x7fff001fee4c = t324;
    *(uint8_t*)0x7fff001fee4b = t325;
    *(uint8_t*)0x7fff001fee4a = t326;
    *(uint8_t*)0x7fff001fee49 = t327;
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
    *(uint8_t*)0x7fff001fee7f = t328;
    *(uint8_t*)0x7fff001fee7e = t329;
    *(uint8_t*)0x7fff001fee7d = t330;
    *(uint8_t*)0x7fff001fee7c = t331;
    *(uint8_t*)0x7fff001fee7b = t332;
    *(uint8_t*)0x7fff001fee7a = t333;
    *(uint8_t*)0x7fff001fee79 = t334;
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
    *(uint8_t*)0x7fff001fee27 = t335;
    *(uint8_t*)0x7fff001fee26 = t336;
    *(uint8_t*)0x7fff001fee25 = t337;
    *(uint8_t*)0x7fff001fee24 = t338;
    *(uint8_t*)0x7fff001fee23 = t339;
    *(uint8_t*)0x7fff001fee22 = t340;
    *(uint8_t*)0x7fff001fee21 = t341;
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
    *(uint8_t*)0x7fff001feebf = t342;
    *(uint8_t*)0x7fff001feebe = t343;
    *(uint8_t*)0x7fff001feebd = t344;
    *(uint8_t*)0x7fff001feebc = t345;
    *(uint8_t*)0x7fff001feebb = t346;
    *(uint8_t*)0x7fff001feeba = t347;
    *(uint8_t*)0x7fff001feeb9 = t348;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t349;
    *(uint8_t*)0x7fff001feec6 = t350;
    *(uint8_t*)0x7fff001feec5 = t351;
    *(uint8_t*)0x7fff001feec4 = t352;
    *(uint8_t*)0x7fff001feec3 = t353;
    *(uint8_t*)0x7fff001feec2 = t354;
    *(uint8_t*)0x7fff001feec1 = t355;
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
    *(uint8_t*)0x7fff001feee7 = t356;
    *(uint8_t*)0x7fff001feee6 = t357;
    *(uint8_t*)0x7fff001feee5 = t358;
    *(uint8_t*)0x7fff001feee4 = t359;
    *(uint8_t*)0x7fff001feee3 = t360;
    *(uint8_t*)0x7fff001feee2 = t361;
    *(uint8_t*)0x7fff001feee1 = t362;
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
    *(uint8_t*)0x7fff001feeff = t363;
    *(uint8_t*)0x7fff001feefe = t364;
    *(uint8_t*)0x7fff001feefd = t365;
    *(uint8_t*)0x7fff001feefc = t366;
    *(uint8_t*)0x7fff001feefb = t367;
    *(uint8_t*)0x7fff001feefa = t368;
    *(uint8_t*)0x7fff001feef9 = t369;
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
    *(uint8_t*)0x7fff001fef0f = t370;
    *(uint8_t*)0x7fff001fef0e = t371;
    *(uint8_t*)0x7fff001fef0d = t372;
    *(uint8_t*)0x7fff001fef0c = t373;
    *(uint8_t*)0x7fff001fef0b = t374;
    *(uint8_t*)0x7fff001fef0a = t375;
    *(uint8_t*)0x7fff001fef09 = t376;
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
    *(uint8_t*)0x7fff001fef37 = t377;
    *(uint8_t*)0x7fff001fef36 = t378;
    *(uint8_t*)0x7fff001fef35 = t379;
    *(uint8_t*)0x7fff001fef34 = t380;
    *(uint8_t*)0x7fff001fef33 = t381;
    *(uint8_t*)0x7fff001fef32 = t382;
    *(uint8_t*)0x7fff001fef31 = t383;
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
    *(uint8_t*)0x7fff001fef67 = t384;
    *(uint8_t*)0x7fff001fef66 = t385;
    *(uint8_t*)0x7fff001fef65 = t386;
    *(uint8_t*)0x7fff001fef64 = t387;
    *(uint8_t*)0x7fff001fef63 = t388;
    *(uint8_t*)0x7fff001fef62 = t389;
    *(uint8_t*)0x7fff001fef61 = t390;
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
    *(uint8_t*)0x7fff001fef7f = t391;
    *(uint8_t*)0x7fff001fef7e = t392;
    *(uint8_t*)0x7fff001fef7d = t393;
    *(uint8_t*)0x7fff001fef7c = t394;
    *(uint8_t*)0x7fff001fef7b = t395;
    *(uint8_t*)0x7fff001fef7a = t396;
    *(uint8_t*)0x7fff001fef79 = t397;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t398;
    *(uint8_t*)0x7fff001fefbe = t399;
    *(uint8_t*)0x7fff001fefbd = t400;
    *(uint8_t*)0x7fff001fefbc = t401;
    *(uint8_t*)0x7fff001fefbb = t402;
    *(uint8_t*)0x7fff001fefba = t403;
    *(uint8_t*)0x7fff001fefb9 = t404;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c7ddc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d9cba1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d9cbaf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180d9cbc1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x180d9cbd3: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x180d9cbe8: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x18077397c: push rbp
    *(uint8_t*)0x7fff001fee37 = t398;
    *(uint8_t*)0x7fff001fee36 = t399;
    *(uint8_t*)0x7fff001fee35 = t400;
    *(uint8_t*)0x7fff001fee34 = t401;
    *(uint8_t*)0x7fff001fee33 = t402;
    *(uint8_t*)0x7fff001fee32 = t403;
    *(uint8_t*)0x7fff001fee31 = t404;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807739b0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfface4490a604b60;

    // 0x1807739c2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2b476d0459eaeb1e;

    // 0x1807739c9: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x1807739d4: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t405;
    *(uint8_t*)0x7fff001fed16 = t406;
    *(uint8_t*)0x7fff001fed15 = t407;
    *(uint8_t*)0x7fff001fed14 = t408;
    *(uint8_t*)0x7fff001fed13 = t409;
    *(uint8_t*)0x7fff001fed12 = t410;
    *(uint8_t*)0x7fff001fed11 = t411;
    *(uint64_t*)0x7fff001fed10 = v2889;

    // 0x1807739e5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2b476d0459eaeb1d;

    // 0x1807739f3: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2861;

    // 0x1807739fa: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2938;

    // 0x180773a1f: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t412;
    *(uint8_t*)0x7fff001fee16 = t413;
    *(uint8_t*)0x7fff001fee15 = t414;
    *(uint8_t*)0x7fff001fee14 = t415;
    *(uint8_t*)0x7fff001fee13 = t416;
    *(uint8_t*)0x7fff001fee12 = t417;
    *(uint8_t*)0x7fff001fee11 = t418;
    *(uint64_t*)0x7fff001fee10 = v2983;

    // 0x180773a96: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3117;

    // 0x180773ab0: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t419;
    *(uint8_t*)0x7fff001fee26 = t420;
    *(uint8_t*)0x7fff001fee25 = t421;
    *(uint8_t*)0x7fff001fee24 = t422;
    *(uint8_t*)0x7fff001fee23 = t423;
    *(uint8_t*)0x7fff001fee22 = t424;
    *(uint8_t*)0x7fff001fee21 = t425;
    *(uint64_t*)0x7fff001fee20 = v3152;

    // 0x180773ac2: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t426;
    *(uint8_t*)0x7fff001fedc6 = t427;
    *(uint8_t*)0x7fff001fedc5 = t428;
    *(uint8_t*)0x7fff001fedc4 = t429;
    *(uint8_t*)0x7fff001fedc3 = t430;
    *(uint8_t*)0x7fff001fedc2 = t431;
    *(uint8_t*)0x7fff001fedc1 = t432;
    *(uint64_t*)0x7fff001fedc0 = v3004;

    // 0x180773ae8: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t433;
    *(uint8_t*)0x7fff001fedce = t434;
    *(uint8_t*)0x7fff001fedcd = t435;
    *(uint8_t*)0x7fff001fedcc = t436;
    *(uint8_t*)0x7fff001fedcb = t437;
    *(uint8_t*)0x7fff001fedca = t438;
    *(uint8_t*)0x7fff001fedc9 = t439;
    *(uint64_t*)0x7fff001fedc8 = v3093;

    // 0x180773afe: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t440;
    *(uint8_t*)0x7fff001fedd6 = t441;
    *(uint8_t*)0x7fff001fedd5 = t442;
    *(uint8_t*)0x7fff001fedd4 = t443;
    *(uint8_t*)0x7fff001fedd3 = t444;
    *(uint8_t*)0x7fff001fedd2 = t445;
    *(uint8_t*)0x7fff001fedd1 = t446;
    *(uint64_t*)0x7fff001fedd0 = v3261;

    // 0x180773b05: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3279;

    // 0x180773b47: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t447;
    *(uint8_t*)0x7fff001fedde = t448;
    *(uint8_t*)0x7fff001feddd = t449;
    *(uint8_t*)0x7fff001feddc = t450;
    *(uint8_t*)0x7fff001feddb = t451;
    *(uint8_t*)0x7fff001fedda = t452;
    *(uint8_t*)0x7fff001fedd9 = t453;
    *(uint64_t*)0x7fff001fedd8 = v3359;

    // 0x180773b4e: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3377;

    // 0x180773b5c: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0xf6;
    *(uint8_t*)0x7fff001fedee = 0x86;
    *(uint8_t*)0x7fff001feded = 0xc1;
    *(uint8_t*)0x7fff001fedec = 0x72;
    *(uint8_t*)0x7fff001fedeb = 0xa1;
    *(uint8_t*)0x7fff001fedea = 0x8e;
    *(uint8_t*)0x7fff001fede9 = 0x9c;
    *(uint64_t*)0x7fff001fede8 = v2833;

    // 0x180773b80: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t454;
    *(uint8_t*)0x7fff001feda6 = t455;
    *(uint8_t*)0x7fff001feda5 = t456;
    *(uint8_t*)0x7fff001feda4 = t457;
    *(uint8_t*)0x7fff001feda3 = t458;
    *(uint8_t*)0x7fff001feda2 = t459;
    *(uint8_t*)0x7fff001feda1 = t460;
    *(uint64_t*)0x7fff001feda0 = v3433;

    // 0x180773b95: mov eax, r15d
    *(bytes<0>*)<sym> = t461;

    // 0x180773b98: and eax, ebx
    *(bytes<0>*)<sym> = t462;

    // 0x180773b9a: lea r9d, [rdx + r15]
    *(bytes<0>*)<sym> = t463;

    // 0x180773b9e: and r9d, ebx
    *(bytes<0>*)<sym> = t464;

    // 0x180773ba8: mov r8d, esi
    *(bytes<0>*)<sym> = t465;

    // 0x180773bab: and r8d, ebx
    *(bytes<0>*)<sym> = t466;

    // 0x180773bb8: cmp eax, r9d
    *(bytes<0>*)<sym> = t467;

    // 0x180773bbf: add r13d, r10d
    *(bytes<0>*)<sym> = t468;

    // 0x180773bc2: add esi, r13d
    *(bytes<0>*)<sym> = t469;

    // 0x180773bce: and ecx, ebx
    *(bytes<0>*)<sym> = t470;

    // 0x180773bd7: mov r14d, eax
    *(bytes<0>*)<sym> = t471;

    // 0x180773bda: and r14d, ebx
    *(bytes<0>*)<sym> = t472;

    // 0x180773be6: cmp r8d, ecx
    *(bytes<0>*)<sym> = t473;

    // 0x180773bef: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = t474;

    // 0x180773bf9: mov r13d, ecx
    *(bytes<0>*)<sym> = t475;

    // 0x180773bfc: and r13d, r10d
    *(bytes<0>*)<sym> = t476;

    // 0x180773bff: or r13d, edi
    *(bytes<0>*)<sym> = t477;

    // 0x180773c02: add r13d, esi
    *(bytes<0>*)<sym> = t478;

    // 0x180773c12: add eax, r13d
    *(bytes<0>*)<sym> = t479;

    // 0x180773c15: and ebx, eax
    *(bytes<0>*)<sym> = t480;

    // 0x180773c29: xor eax, edx
    *(bytes<0>*)<sym> = t481;

    // 0x180773c2b: cmp r14d, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x180773c37: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = t483;

    // 0x180773c48: movzx eax, cl
    *(bytes<0>*)<sym> = t484;
    *(bytes<0>*)<sym> = t485;

    // 0x180773cd5: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t486;
    *(uint8_t*)0x7fff001fed8e = t487;
    *(uint8_t*)0x7fff001fed8d = t488;
    *(uint8_t*)0x7fff001fed8c = t489;
    *(uint8_t*)0x7fff001fed8b = t490;
    *(uint8_t*)0x7fff001fed8a = t491;
    *(uint8_t*)0x7fff001fed89 = t492;
    *(uint64_t*)0x7fff001fed88 = v3799;

    // 0x180773d53: cmp rdi, rax
    *(bytes<0>*)<sym> = t493;

    // 0x180773d8c: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4136;

    // 0x180773de3: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t494;
    *(uint8_t*)0x7fff001fee0e = t495;
    *(uint8_t*)0x7fff001fee0d = t496;
    *(uint8_t*)0x7fff001fee0c = t497;
    *(uint8_t*)0x7fff001fee0b = t498;
    *(uint8_t*)0x7fff001fee0a = t499;
    *(uint8_t*)0x7fff001fee09 = t500;
    *(uint64_t*)0x7fff001fee08 = v3450;

    // 0x180773e5f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4402;

    // 0x180773e7a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4447;

    // 0x180773e81: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4465;

    // 0x180773fce: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x3c;
    *(uint8_t*)0x7fff001fed3e = 0xd6;
    *(uint8_t*)0x7fff001fed3d = 0xeb;
    *(uint8_t*)0x7fff001fed3c = 0x57;
    *(uint8_t*)0x7fff001fed3b = 0x85;
    *(uint8_t*)0x7fff001fed3a = 0x57;
    *(uint8_t*)0x7fff001fed39 = 0x23;
    *(uint64_t*)0x7fff001fed38 = v4803;

    // 0x180773fe3: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x36;
    *(uint8_t*)0x7fff001fedbe = 0xfd;
    *(uint8_t*)0x7fff001fedbd = 0x88;
    *(uint8_t*)0x7fff001fedbc = 0x98;
    *(uint8_t*)0x7fff001fedbb = 0xae;
    *(uint8_t*)0x7fff001fedba = 0xe8;
    *(uint8_t*)0x7fff001fedb9 = 0x25;
    *(uint64_t*)0x7fff001fedb8 = v4818;

    // 0x180773ff1: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x2a;
    *(uint8_t*)0x7fff001fed36 = 0x53;
    *(uint8_t*)0x7fff001fed35 = 0x64;
    *(uint8_t*)0x7fff001fed34 = 0x2a;
    *(uint8_t*)0x7fff001fed33 = 0x32;
    *(uint8_t*)0x7fff001fed32 = 0x12;
    *(uint8_t*)0x7fff001fed31 = 0x28;
    *(uint64_t*)0x7fff001fed30 = v4835;

    // 0x180774000: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4854;

    // 0x180774007: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x14;
    *(uint8_t*)0x7fff001fedae = 0x28;
    *(uint8_t*)0x7fff001fedad = 0x87;
    *(uint8_t*)0x7fff001fedac = 0x8a;
    *(uint8_t*)0x7fff001fedab = 0x4d;
    *(uint8_t*)0x7fff001fedaa = 0xbe;
    *(uint8_t*)0x7fff001feda9 = 0xd3;
    *(uint64_t*)0x7fff001feda8 = v4869;

    // 0x180774021: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x6d;
    *(uint8_t*)0x7fff001fed46 = 0xfe;
    *(uint8_t*)0x7fff001fed45 = 0xdf;
    *(uint8_t*)0x7fff001fed44 = 0x6c;
    *(uint8_t*)0x7fff001fed43 = 0x5e;
    *(uint8_t*)0x7fff001fed42 = 0x3f;
    *(uint8_t*)0x7fff001fed41 = 0xdd;
    *(uint64_t*)0x7fff001fed40 = v4904;

    // 0x18077406a: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xe0;
    *(uint8_t*)0x7fff001fed56 = 0x6a;
    *(uint8_t*)0x7fff001fed55 = 0x34;
    *(uint8_t*)0x7fff001fed54 = 0x1a;
    *(uint8_t*)0x7fff001fed53 = 0x62;
    *(uint8_t*)0x7fff001fed52 = 0x36;
    *(uint8_t*)0x7fff001fed51 = 0xf6;
    *(uint64_t*)0x7fff001fed50 = v4991;

    // 0x18077409c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5051;

    // 0x18077412f: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v4116;

    // 0x180774139: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xcd;
    *(uint8_t*)0x7fff001fee06 = 0xe8;
    *(uint8_t*)0x7fff001fee05 = 0xe7;
    *(uint8_t*)0x7fff001fee04 = 0x40;
    *(uint8_t*)0x7fff001fee03 = 0x54;
    *(uint8_t*)0x7fff001fee02 = 0x76;
    *(uint8_t*)0x7fff001fee01 = 0x29;
    *(uint64_t*)0x7fff001fee00 = v5245;

    // 0x180774141: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t501;
    *(uint8_t*)0x7fff001fed86 = t502;
    *(uint8_t*)0x7fff001fed85 = t503;
    *(uint8_t*)0x7fff001fed84 = t504;
    *(uint8_t*)0x7fff001fed83 = t505;
    *(uint8_t*)0x7fff001fed82 = t506;
    *(uint8_t*)0x7fff001fed81 = t507;
    *(uint64_t*)0x7fff001fed80 = v5258;

    // 0x18077414c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x7f;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xb6;
    *(uint64_t*)0x7fff001fedf8 = v5271;

    // 0x180774154: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t508;
    *(uint8_t*)0x7fff001fed6e = t509;
    *(uint8_t*)0x7fff001fed6d = t510;
    *(uint8_t*)0x7fff001fed6c = t511;
    *(uint8_t*)0x7fff001fed6b = t512;
    *(uint8_t*)0x7fff001fed6a = t513;
    *(uint8_t*)0x7fff001fed69 = t514;
    *(uint64_t*)0x7fff001fed68 = v5284;

    // 0x180774162: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t515;
    *(uint8_t*)0x7fff001fed66 = t516;
    *(uint8_t*)0x7fff001fed65 = t517;
    *(uint8_t*)0x7fff001fed64 = t518;
    *(uint8_t*)0x7fff001fed63 = t519;
    *(uint8_t*)0x7fff001fed62 = t520;
    *(uint8_t*)0x7fff001fed61 = t521;
    *(uint64_t*)0x7fff001fed60 = v5297;

    // 0x180774170: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t522;
    *(uint8_t*)0x7fff001fed5e = t523;
    *(uint8_t*)0x7fff001fed5d = t524;
    *(uint8_t*)0x7fff001fed5c = t525;
    *(uint8_t*)0x7fff001fed5b = t526;
    *(uint8_t*)0x7fff001fed5a = t527;
    *(uint8_t*)0x7fff001fed59 = t528;
    *(uint64_t*)0x7fff001fed58 = v5310;

    // 0x180774185: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t529;
    *(uint8_t*)0x7fff001fed7e = t530;
    *(uint8_t*)0x7fff001fed7d = t531;
    *(uint8_t*)0x7fff001fed7c = t532;
    *(uint8_t*)0x7fff001fed7b = t533;
    *(uint8_t*)0x7fff001fed7a = t534;
    *(uint8_t*)0x7fff001fed79 = t535;
    *(uint64_t*)0x7fff001fed78 = v5325;

    // 0x180774193: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5338;

    // 0x1807741ac: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5355;

    // 0x1807741e6: mov qword ptr [rcx + r9], r13
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4597;

    // 0x180774200: cmp r15, rax
    *(bytes<0>*)<sym> = 0x804d6f8f56137ac2;

    // 0x18077422e: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5500;

    // 0x18077423c: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x99;
    *(uint8_t*)0x7fff001fed1e = 0x35;
    *(uint8_t*)0x7fff001fed1d = 0x5c;
    *(uint8_t*)0x7fff001fed1c = 0x4;
    *(uint8_t*)0x7fff001fed1b = 0x47;
    *(uint8_t*)0x7fff001fed1a = 0xfe;
    *(uint8_t*)0x7fff001fed19 = 0x96;
    *(uint64_t*)0x7fff001fed18 = v5529;

    // 0x180774270: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5594;

    // 0x180774290: and r13d, eax
    *(bytes<0>*)<sym> = t536;

    // 0x1807742c4: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t537;
    *(uint8_t*)0x7fff001fedc6 = t538;
    *(uint8_t*)0x7fff001fedc5 = t539;
    *(uint8_t*)0x7fff001fedc4 = t540;
    *(uint8_t*)0x7fff001fedc3 = t541;
    *(uint8_t*)0x7fff001fedc2 = t542;
    *(uint8_t*)0x7fff001fedc1 = t543;
    *(uint64_t*)0x7fff001fedc0 = v5701;

    // 0x180774314: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t544;
    *(uint8_t*)0x7fff001fedce = t545;
    *(uint8_t*)0x7fff001fedcd = t546;
    *(uint8_t*)0x7fff001fedcc = t547;
    *(uint8_t*)0x7fff001fedcb = t548;
    *(uint8_t*)0x7fff001fedca = t549;
    *(uint8_t*)0x7fff001fedc9 = t550;
    *(uint64_t*)0x7fff001fedc8 = v5798;

    // 0x180774339: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5842;

    // 0x180774380: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t551;
    *(uint8_t*)0x7fff001fedd6 = t552;
    *(uint8_t*)0x7fff001fedd5 = t553;
    *(uint8_t*)0x7fff001fedd4 = t554;
    *(uint8_t*)0x7fff001fedd3 = t555;
    *(uint8_t*)0x7fff001fedd2 = t556;
    *(uint8_t*)0x7fff001fedd1 = t557;
    *(uint64_t*)0x7fff001fedd0 = v5936;

    // 0x1807743cd: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t558;
    *(uint8_t*)0x7fff001fee2e = t559;
    *(uint8_t*)0x7fff001fee2d = t560;
    *(uint8_t*)0x7fff001fee2c = t561;
    *(uint8_t*)0x7fff001fee2b = t562;
    *(uint8_t*)0x7fff001fee2a = t563;
    *(uint8_t*)0x7fff001fee29 = t564;
    *(uint64_t*)0x7fff001fee28 = v6044;

    // 0x18077451d: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t565;
    *(uint8_t*)0x7fff001fedde = t566;
    *(uint8_t*)0x7fff001feddd = t567;
    *(uint8_t*)0x7fff001feddc = t568;
    *(uint8_t*)0x7fff001feddb = t569;
    *(uint8_t*)0x7fff001fedda = t570;
    *(uint8_t*)0x7fff001fedd9 = t571;
    *(uint64_t*)0x7fff001fedd8 = v5643;

    // 0x1807745b0: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xc9;
    *(uint8_t*)0x7fff001fee0e = 0x2;
    *(uint8_t*)0x7fff001fee0d = 0x77;
    *(uint8_t*)0x7fff001fee0c = 0x67;
    *(uint8_t*)0x7fff001fee0b = 0x51;
    *(uint8_t*)0x7fff001fee0a = 0x17;
    *(uint8_t*)0x7fff001fee09 = 0xda;
    *(uint64_t*)0x7fff001fee08 = v6641;

    // 0x1807745cd: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = t572;
    *(uint8_t*)0x7fff001fee46 = t573;
    *(uint8_t*)0x7fff001fee45 = t574;
    *(uint8_t*)0x7fff001fee44 = t575;
    *(uint8_t*)0x7fff001fee43 = t576;
    *(uint8_t*)0x7fff001fee42 = t577;
    *(uint8_t*)0x7fff001fee41 = t578;
    *(uint64_t*)0x7fff001fee40 = v6667;

    // 0x1807745d0: mov qword ptr [rdi + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t579;
    *(uint8_t*)0x7fff001fee7e = t580;
    *(uint8_t*)0x7fff001fee7d = t581;
    *(uint8_t*)0x7fff001fee7c = t582;
    *(uint8_t*)0x7fff001fee7b = t583;
    *(uint8_t*)0x7fff001fee7a = t584;
    *(uint8_t*)0x7fff001fee79 = t585;
    *(uint64_t*)0x7fff001fee78 = v6189;

    // 0x1807745d4: mov qword ptr [rdi + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t586;
    *(uint8_t*)0x7fff001feebe = t587;
    *(uint8_t*)0x7fff001feebd = t588;
    *(uint8_t*)0x7fff001feebc = t589;
    *(uint8_t*)0x7fff001feebb = t590;
    *(uint8_t*)0x7fff001feeba = t591;
    *(uint8_t*)0x7fff001feeb9 = t592;
    *(uint64_t*)0x7fff001feeb8 = v6308;

    // 0x1807745d8: mov qword ptr [rdi + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t593;
    *(uint8_t*)0x7fff001feec6 = t594;
    *(uint8_t*)0x7fff001feec5 = t595;
    *(uint8_t*)0x7fff001feec4 = t596;
    *(uint8_t*)0x7fff001feec3 = t597;
    *(uint8_t*)0x7fff001feec2 = t598;
    *(uint8_t*)0x7fff001feec1 = t599;
    *(uint64_t*)0x7fff001feec0 = v6378;

    // 0x1807745df: mov qword ptr [rdi + 0xb8], r14
    *(uint8_t*)0x7fff001feeff = t600;
    *(uint8_t*)0x7fff001feefe = t601;
    *(uint8_t*)0x7fff001feefd = t602;
    *(uint8_t*)0x7fff001feefc = t603;
    *(uint8_t*)0x7fff001feefb = t604;
    *(uint8_t*)0x7fff001feefa = t605;
    *(uint8_t*)0x7fff001feef9 = t606;
    *(uint64_t*)0x7fff001feef8 = v6497;

    // 0x1807745e6: mov qword ptr [rdi + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t607;
    *(uint8_t*)0x7fff001fef0e = t608;
    *(uint8_t*)0x7fff001fef0d = t609;
    *(uint8_t*)0x7fff001fef0c = t610;
    *(uint8_t*)0x7fff001fef0b = t611;
    *(uint8_t*)0x7fff001fef0a = t612;
    *(uint8_t*)0x7fff001fef09 = t613;
    *(uint64_t*)0x7fff001fef08 = v6631;

    // 0x1807745fc: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6741;

    // 0x180774634: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6783;

    // 0x18077469c: xor r8d, r10d
    *(bytes<0>*)<sym> = t614;

    // 0x18077469f: imul esi, r8d
    *(bytes<0>*)<sym> = t615;

    // 0x1807746c5: xor r12d, r10d
    *(bytes<0>*)<sym> = t616;

    // 0x1807746c8: imul r8d, r12d
    *(bytes<0>*)<sym> = t617;

    // 0x1807746cc: xor r8d, esi
    *(bytes<0>*)<sym> = t618;

    // 0x1807746de: movzx ecx, r8b
    *(bytes<0>*)<sym> = t619;
    *(bytes<0>*)<sym> = t620;

    // 0x180774726: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t621;
    *(uint8_t*)0x7fff001fefb6 = t622;
    *(uint8_t*)0x7fff001fefb5 = t623;
    *(uint8_t*)0x7fff001fefb4 = t624;
    *(uint8_t*)0x7fff001fefb3 = t625;
    *(uint8_t*)0x7fff001fefb2 = t626;
    *(uint8_t*)0x7fff001fefb1 = t627;
    *(uint64_t*)0x7fff001fefb0 = v7077;

    // 0x180774732: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v7098;

    // 0x1807747cb: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t628;
    *(uint8_t*)0x7fff001fefde = t629;
    *(uint8_t*)0x7fff001fefdd = t630;
    *(uint8_t*)0x7fff001fefdc = t631;
    *(uint8_t*)0x7fff001fefdb = t632;
    *(uint8_t*)0x7fff001fefda = t633;
    *(uint8_t*)0x7fff001fefd9 = t634;
    *(uint64_t*)0x7fff001fefd8 = v7244;

    // 0x180774856: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t635;
    *(uint8_t*)0x7fff001fefe6 = t636;
    *(uint8_t*)0x7fff001fefe5 = t637;
    *(uint8_t*)0x7fff001fefe4 = t638;
    *(uint8_t*)0x7fff001fefe3 = t639;
    *(uint8_t*)0x7fff001fefe2 = t640;
    *(uint8_t*)0x7fff001fefe1 = t641;
    *(uint64_t*)0x7fff001fefe0 = v7395;

    // 0x1807748d7: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t642;
    *(uint8_t*)0x7fff001fefee = t643;
    *(uint8_t*)0x7fff001fefed = t644;
    *(uint8_t*)0x7fff001fefec = t645;
    *(uint8_t*)0x7fff001fefeb = t646;
    *(uint8_t*)0x7fff001fefea = t647;
    *(uint8_t*)0x7fff001fefe9 = t648;
    *(uint64_t*)0x7fff001fefe8 = v7530;

    // 0x18077491a: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t649;
    *(uint8_t*)0x7fff001feff6 = t650;
    *(uint8_t*)0x7fff001feff5 = t651;
    *(uint8_t*)0x7fff001feff4 = t652;
    *(uint8_t*)0x7fff001feff3 = t653;
    *(uint8_t*)0x7fff001feff2 = t654;
    *(uint8_t*)0x7fff001feff1 = t655;
    *(uint64_t*)0x7fff001feff0 = v7605;

    // 0x1803a5241: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x52;
    *(uint64_t*)0x7fff001fee38 = 0x1803a5246;

    // 0x1803a524e: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x52;
    *(uint64_t*)0x7fff001feff8 = 0x1803a5253;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t656;
    *(uint8_t*)0x7fff001feff6 = t657;
    *(uint8_t*)0x7fff001feff5 = t658;
    *(uint8_t*)0x7fff001feff4 = t659;
    *(uint8_t*)0x7fff001feff3 = t660;
    *(uint8_t*)0x7fff001feff2 = t661;
    *(uint8_t*)0x7fff001feff1 = t662;
    *(uint64_t*)0x7fff001feff0 = v7840;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t663;
    *(uint8_t*)0x7fff001fefee = t664;
    *(uint8_t*)0x7fff001fefed = t665;
    *(uint8_t*)0x7fff001fefec = t666;
    *(uint8_t*)0x7fff001fefeb = t667;
    *(uint8_t*)0x7fff001fefea = t668;
    *(uint8_t*)0x7fff001fefe9 = t669;
    *(uint64_t*)0x7fff001fefe8 = v7844;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t670;
    *(uint8_t*)0x7fff001fefe6 = t671;
    *(uint8_t*)0x7fff001fefe5 = t672;
    *(uint8_t*)0x7fff001fefe4 = t673;
    *(uint8_t*)0x7fff001fefe3 = t674;
    *(uint8_t*)0x7fff001fefe2 = t675;
    *(uint8_t*)0x7fff001fefe1 = t676;
    *(uint64_t*)0x7fff001fefe0 = v7864;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7854;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t677;
    *(uint8_t*)0x7fff001fefd6 = t678;
    *(uint8_t*)0x7fff001fefd5 = t679;
    *(uint8_t*)0x7fff001fefd4 = t680;
    *(uint8_t*)0x7fff001fefd3 = t681;
    *(uint8_t*)0x7fff001fefd2 = t682;
    *(uint8_t*)0x7fff001fefd1 = t683;
    *(uint64_t*)0x7fff001fefd0 = v7860;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t684;
    *(uint8_t*)0x7fff001fefce = t685;
    *(uint8_t*)0x7fff001fefcd = t686;
    *(uint8_t*)0x7fff001fefcc = t687;
    *(uint8_t*)0x7fff001fefcb = t688;
    *(uint8_t*)0x7fff001fefca = t689;
    *(uint8_t*)0x7fff001fefc9 = t690;
    *(uint64_t*)0x7fff001fefc8 = v7818;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t691;
    *(uint8_t*)0x7fff001fefc6 = t692;
    *(uint8_t*)0x7fff001fefc5 = t693;
    *(uint8_t*)0x7fff001fefc4 = t694;
    *(uint8_t*)0x7fff001fefc3 = t695;
    *(uint8_t*)0x7fff001fefc2 = t696;
    *(uint8_t*)0x7fff001fefc1 = t697;
    *(uint64_t*)0x7fff001fefc0 = v7874;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t698;
    *(uint8_t*)0x7fff001fefbe = t699;
    *(uint8_t*)0x7fff001fefbd = t700;
    *(uint8_t*)0x7fff001fefbc = t701;
    *(uint8_t*)0x7fff001fefbb = t702;
    *(uint8_t*)0x7fff001fefba = t703;
    *(uint8_t*)0x7fff001fefb9 = t704;
    *(uint64_t*)0x7fff001fefb8 = v7852;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v8006;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v8006;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t705;
    *(uint8_t*)0x7fff001fefb6 = t706;
    *(uint8_t*)0x7fff001fefb5 = t707;
    *(uint8_t*)0x7fff001fefb4 = t708;
    *(uint8_t*)0x7fff001fefb3 = t709;
    *(uint8_t*)0x7fff001fefb2 = t710;
    *(uint8_t*)0x7fff001fefb1 = t711;
    *(uint64_t*)0x7fff001fefb0 = v8000;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8105;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t712;
    *(uint8_t*)0x7fff001fef86 = t713;
    *(uint8_t*)0x7fff001fef85 = t714;
    *(uint8_t*)0x7fff001fef84 = t715;
    *(uint8_t*)0x7fff001fef83 = t716;
    *(uint8_t*)0x7fff001fef82 = t717;
    *(uint8_t*)0x7fff001fef81 = t718;
    *(uint64_t*)0x7fff001fef80 = v8002;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t719;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8124;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t720;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t721;
    *(uint8_t*)0x7fff001fefa6 = t722;
    *(uint8_t*)0x7fff001fefa5 = t723;
    *(uint8_t*)0x7fff001fefa4 = t724;
    *(uint8_t*)0x7fff001fefa3 = t725;
    *(uint8_t*)0x7fff001fefa2 = t726;
    *(uint8_t*)0x7fff001fefa1 = t727;
    *(uint64_t*)0x7fff001fefa0 = v7846;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;
```
