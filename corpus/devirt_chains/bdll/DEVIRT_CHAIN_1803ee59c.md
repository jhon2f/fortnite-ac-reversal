# Devirtualized pseudocode — chain bdll_1803ee59c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ee59c` |
| seed | `0xad17d75d8ad3378f` |
| insns_emulated | `3329` |
| expected_insns | `1047` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x415f93bcff9295eb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 991 |
| raw mem_writes | 5610 |
| stmts after lifting | 2245 |
| constant-only writes before fold | 972 |
| constant-only writes after fold  | 972 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 476 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.03 |

## Final register state (meta.final_regs)

```
   rax = 0x415f93bcff928493
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x415f93bcff9295ed
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2929)
    t2 = zext<?>(v2932)
    t3 = (v2940 >> 0x18)
    t4 = concat(0x0, (((~(v2989) & ~(v2993)) == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2997)
    t6 = zext<?>(v3006)
    t7 = (v3007 << 0x18)
    t8 = (v2933 | v3017)
    t9 = (v3031 >> 0x30)
   t10 = zext<?>(v3047)
   t11 = zext<?>(v3056)
   t12 = concat(0x0, (((~(v3073) & ~(v3077)) == 1) ? 0x1 : 0x0))
   t13 = concat(0x0, ((v3093 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v3097)
   t15 = zext<?>(v3105)
   t16 = zext<?>(v3113)
   t17 = (v3114 << 0x30)
   t18 = (v3131 & v3129)
   t19 = (v3133 | v3122)
   t20 = (v3149 ^ v3147)
   t21 = (v3153 * v3147)
   t22 = (v3164 >> 0x3c)
   t23 = (v3173 >> 0x20)
   t24 = (v3175 >> (zext<64>(extract<7:0>(v3166)) & 0x3f))
   t25 = (v3182 ^ v3160)
   t26 = (v3189 * v3147)
   t27 = (v3202 ^ v3200)
   t28 = (v3204 * v3200)
   t29 = (v3215 >> 0x3c)
   t30 = (v3224 >> 0x20)
   t31 = (v3226 >> (zext<64>(extract<7:0>(v3217)) & 0x3f))
   t32 = (v3244 ^ v3242)
   t33 = (v3246 * v3242)
   t34 = (v3257 >> 0x3c)
   t35 = (v3266 >> 0x20)
   t36 = (v3268 >> (zext<64>(extract<7:0>(v3259)) & 0x3f))
   t37 = (v3233 ^ v3211)
   t38 = (v3282 * v3200)
   t39 = (v3275 ^ v3253)
   t40 = (v3293 * v3242)
   t41 = (v3306 ^ v3304)
   t42 = (v3308 * v3304)
   t43 = (v3319 >> 0x3c)
   t44 = (v3328 >> 0x20)
   t45 = (v3330 >> (zext<64>(extract<7:0>(v3321)) & 0x3f))
   t46 = (v3337 ^ v3315)
   t47 = (v3344 * v3304)
   t48 = (v3351 ^ v3300)
   t49 = (v3364 ^ v3362)
   t50 = (v3366 * v3362)
   t51 = (v3377 >> 0x3c)
   t52 = (v3386 >> 0x20)
   t53 = (v3388 >> (zext<64>(extract<7:0>(v3379)) & 0x3f))
   t54 = (v3402 ^ v3355)
   t55 = (v3395 ^ v3373)
   t56 = (v3411 * v3362)
   t57 = (v3418 ^ v3300)
   t58 = (v3240 ^ v3429)
   t59 = (v3431 * v3429)
   t60 = (v3442 >> 0x3c)
   t61 = (v3451 >> 0x20)
   t62 = (v3453 >> (zext<64>(extract<7:0>(v3444)) & 0x3f))
   t63 = (v3467 ^ v3422)
   t64 = (v3469 | v3404)
   t65 = (v3460 ^ v3438)
   t66 = (v3483 * v3429)
   t67 = (v3490 ^ v3300)
   t68 = (v3501 ^ v3494)
   t69 = (v3196 ^ v3289)
   t70 = (v3528 + v3510)
   t71 = (v3503 | v3476)
   t72 = concat(extract<63:8>(v3404), ((v3543 == 0) ? 0x1 : 0x0))
   t73 = (v3549 ^ v3547)
   t74 = (v3551 * v3547)
   t75 = (v3562 >> 0x3c)
   t76 = (v3571 >> 0x20)
   t77 = (v3573 >> (zext<64>(extract<7:0>(v3564)) & 0x3f))
   t78 = (v3580 ^ v3558)
   t79 = (v3587 * v3547)
   t80 = (v3594 ^ v3289)
   t81 = (v3607 ^ v3605)
   t82 = (v3620 * v3605)
   t83 = (v3631 >> 0x3c)
   t84 = (v3640 >> 0x20)
   t85 = (v3642 >> (zext<64>(extract<7:0>(v3633)) & 0x3f))
   t86 = (v3656 ^ v3598)
   t87 = (v3649 ^ v3627)
   t88 = (v3665 * v3605)
   t89 = (v3672 ^ v3289)
   t90 = (v3683 ^ v3676)
   t91 = (v3685 | v3658)
   t92 = concat(extract<63:8>(v3692), ((v3697 == 1) ? 0x1 : 0x0))
   t93 = (v3703 ^ v3701)
   t94 = (v3705 * v3701)
   t95 = (v3716 >> 0x3c)
   t96 = (v3725 >> 0x20)
   t97 = (v3727 >> (zext<64>(extract<7:0>(v3718)) & 0x3f))
   t98 = (v3734 ^ v3712)
   t99 = (v3741 * v3701)
  t100 = (v3748 ^ v3289)
  t101 = concat(extract<63:8>(v3692), (((v3697 == 1) ? 0x1 : 0x0) & ((v3543 == 0) ? 0x1 : 0x0)))
  t102 = concat(0x0, ((v3774 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v3781)
  t104 = zext<?>(v3784)
  t105 = (v3530 * v3785)
  t106 = (v3846 ^ v3844)
  t107 = (v3850 * v3844)
  t108 = (v3861 >> 0x3c)
  t109 = (v3870 >> 0x20)
  t110 = (v3872 >> (zext<64>(extract<7:0>(v3863)) & 0x3f))
  t111 = (v3888 ^ v3886)
  t112 = (v3890 * v3886)
  t113 = (v3901 >> 0x3c)
  t114 = (v3910 >> 0x20)
  t115 = (v3912 >> (zext<64>(extract<7:0>(v3903)) & 0x3f))
  t116 = (v3879 ^ v3857)
  t117 = (v3926 * v3844)
  t118 = (v3919 ^ v3897)
  t119 = (v3937 * v3886)
  t120 = (v3933 ^ v3944)
  t121 = (v3955 ^ v3948)
  t122 = (v3979 ^ v3977)
  t123 = (v3981 * v3977)
  t124 = (v3992 >> 0x3c)
  t125 = (v4001 >> 0x20)
  t126 = (v4003 >> (zext<64>(extract<7:0>(v3994)) & 0x3f))
  t127 = (v4010 ^ v3988)
  t128 = (v4017 * v3977)
  t129 = (v4024 ^ v3944)
  t130 = (v4035 ^ v4028)
  t131 = (v4059 ^ v4057)
  t132 = (v4074 * v4057)
  t133 = (v4085 >> 0x3c)
  t134 = (v4094 >> 0x20)
  t135 = (v4096 >> (zext<64>(extract<7:0>(v4087)) & 0x3f))
  t136 = (v4103 ^ v4081)
  t137 = (v4110 * v4057)
  t138 = (v4117 ^ v3944)
  t139 = (v4128 ^ v4121)
  t140 = (v4168 - v3803)
  t141 = (v4182 | v3964)
  t142 = (v4184 | v4130)
  t143 = concat(0x0, ((v4196 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v4202)
  t145 = (v4225 ^ v4223)
  t146 = (v4227 * v4223)
  t147 = (v4238 >> 0x3c)
  t148 = (v4247 >> 0x20)
  t149 = (v4249 >> (zext<64>(extract<7:0>(v4240)) & 0x3f))
  t150 = (v4256 ^ v4234)
  t151 = (v4263 * v4223)
  t152 = (v4270 ^ v3944)
  t153 = (v4178 + v3803)
  t154 = (v4300 - v4292)
  t155 = (v4310 + v4302)
  t156 = (v4312 * v4210)
  t157 = (v4320 + v4292)
  t158 = (v4579 - v4356)
  t159 = (v4781 - v4356)
  t160 = (v4783 - v4589)
  t161 = (v4799 + v4791)
  t162 = (v5015 + v4356)
  t163 = (v5025 - v5017)
  t164 = (v5236 - v4356)
  t165 = (v5238 - v4589)
  t166 = (v5270 + v5262)
  t167 = (v5017 + v5282)
  t168 = (v5311 + v5303)
  t169 = zext<?>(v5372)
  t170 = (v5357 - v5448)
  t171 = (v5464 + v5456)
  t172 = (v5474 | v3957)
  t173 = (v5425 + v5496)
  t174 = (v5427 + v5496)
  t175 = (v5429 + v5496)
  t176 = (v5476 | v4037)
  t177 = concat(0x0, ((v5592 == 0) ? 0x1 : 0x0))
  t178 = concat(0x0, (((v5592 == 0) ? 0x1 : 0x0) & 0xda))
  t179 = zext<?>(v5621)
  t180 = (v5622 | v5565)
  t181 = (v5466 * v5633)
  t182 = (v5598 + v5651)
  t183 = (v5674 | v4150)
  t184 = (v5685 | v5676)
  t185 = (v5687 * v5515)
  t186 = (v5373 + v5496)
  t187 = (v5705 - v5694)
  t188 = (v5539 - v5694)
  t189 = (v5736 - v5721)
  t190 = (v5515 - v5694)
  t191 = (v5752 - v5721)
  t192 = (v5694 + v5770)
  t193 = (v5778 + v5721)
  t194 = (v5854 * v5523)
  t195 = (v5487 + v5858)
  t196 = (v5872 - v5862)
  t197 = (v5895 + v5874)
  t198 = (v5903 * v5676)
  t199 = (v5523 - v5858)
  t200 = (v5915 - v5911)
  t201 = (v5531 - v5911)
  t202 = (v5931 - v5858)
  t203 = (v5858 + v5786)
  t204 = (v5947 + v5911)
  t205 = (v5939 - v5965)
  t206 = (v5923 - v5965)
  t207 = (v5955 + v5965)
  t208 = (v6045 - v6038)
  t209 = (v6055 + v6047)
  t210 = (v6057 * v5633)
  t211 = (v6067 + v6075)
  t212 = (v6098 - v6100)
  t213 = (v6110 | v5676)
  t214 = (v6130 | v5856)
  t215 = (v6148 ^ v6144)
  t216 = (v6150 * v6144)
  t217 = (v6161 >> 0x3c)
  t218 = (v6170 >> 0x20)
  t219 = (v6172 >> (zext<64>(extract<7:0>(v6163)) & 0x3f))
  t220 = (v6137 * v6102)
  t221 = (v6186 + v6100)
  t222 = (v6179 ^ v6157)
  t223 = (v6209 * v6144)
  t224 = (v6222 ^ v6220)
  t225 = (v6224 * v6220)
  t226 = (v6235 >> 0x3c)
  t227 = (v6244 >> 0x20)
  t228 = (v6246 >> (zext<64>(extract<7:0>(v6237)) & 0x3f))
  t229 = (v6253 ^ v6231)
  t230 = (v6260 * v6220)
  t231 = (v6267 ^ v6216)
  t232 = (v6278 ^ v6271)
  t233 = (v6287 + v6280)
  t234 = zext<?>(v6297)
  t235 = zext<?>(v6302)
  t236 = zext<?>(v6310)
  t237 = zext<?>(v6313)
  t238 = (v6332 >> 0x18)
  t239 = zext<?>(v6341)
  t240 = zext<?>(v6344)
  t241 = concat(0x0, (((~(v6361) & ~(v6365)) == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v6369)
  t243 = zext<?>(v6378)
  t244 = zext<?>(v6387)
  t245 = (v6379 << 0x18)
  t246 = (v6314 | v6395)
  t247 = (v6289 >> 0x30)
  t248 = zext<?>(v6423)
  t249 = concat(0x0, (((~(v6441) & ~(v6445)) == 1) ? 0x1 : 0x0))
  t250 = concat(0x0, ((v6461 == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v6465)
  t252 = zext<?>(v6473)
  t253 = zext<?>(v6481)
  t254 = (v6402 & v6490)
  t255 = (v6482 << 0x30)
  t256 = (v6492 | v6499)
  t257 = (v6513 * v6506)
  t258 = (v6515 + v6570)
  t259 = (v6572 * v5856)
  t260 = (v6595 - v6580)
  t261 = (v6603 * v5676)
  t262 = (v6657 >> 0x1f)
  t263 = zext<?>(v6668)
  t264 = zext<?>(v6671)
  t265 = zext<?>(v6752)
  t266 = zext<?>(v6774)
  t267 = zext<?>(v6791)
  t268 = zext<?>(v6812)
  t269 = zext<?>(v6815)
  t270 = (v6792 * 0x68552011)
  t271 = (v6827 << 0x1f)
  t272 = (v6816 * 0x68552011)
  t273 = (v6829 + v6836)
  t274 = (v6816 * 0xe97c00c)
  t275 = (v6863 << 0x1f)
  t276 = (v6865 + v6851)
  t277 = (v6851 & v6880)
  t278 = (v6889 & v6880)
  t279 = zext<?>(v6898)
  t280 = zext<?>(v6901)
  t281 = zext<?>(v6909)
  t282 = zext<?>(v6912)
  t283 = zext<?>(v6920)
  t284 = zext<?>(v6929)
  t285 = zext<?>(v6932)
  t286 = zext<?>(v6940)
  t287 = zext<?>(v6949)
  t288 = zext<?>(v6952)
  t289 = zext<?>(v6961)
  t290 = (v6969 >> 0x1f)
  t291 = (v6872 >> 0x1e)
  t292 = zext<?>(v6996)
  t293 = concat(0x0, (((~(v7013) & ~(v7017)) == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v7029)
  t295 = zext<?>(v7032)
  t296 = zext<?>(v7043)
  t297 = zext<?>(v7052)
  t298 = (v7053 << 0x1f)
  t299 = (v6962 | v7063)
  t300 = zext<?>(v7077)
  t301 = zext<?>(v7085)
  t302 = zext<?>(v7095)
  t303 = zext<?>(v7103)
  t304 = (v6859 >> 0x1f)
  t305 = zext<?>(v7119)
  t306 = zext<?>(v7128)
  t307 = zext<?>(v7133)
  t308 = (v6823 >> 0x1f)
  t309 = zext<?>(v7149)
  t310 = concat(0x0, (((~(v7167) & ~(v7171)) == 1) ? 0x1 : 0x0))
  t311 = concat(0x0, (((~(v7184) & ~(v7188)) == 1) ? 0x1 : 0x0))
  t312 = (v7192 >> 0x3e)
  t313 = concat(0x0, extract<7:0>(v7194))
  t314 = zext<?>(v7252)
  t315 = zext<?>(v7255)
  t316 = zext<?>(v7260)
  t317 = zext<?>(v7269)
  t318 = zext<?>(v7278)
  t319 = zext<?>(v7287)
  t320 = concat(extract<63:8>(v7261), ((v7294 == 1) ? 0x1 : 0x0))
  t321 = concat(0x0, ((((~(v7013) & ~(v7017)) == 1) ? 0x1 : 0x0) & ((v7294 == 1) ? 0x1 : 0x0)))
  t322 = concat(extract<63:8>(v7261), (((~(v7307) & ~(v7311)) == 1) ? 0x1 : 0x0))
  t323 = concat(extract<63:8>(v7261), ((((~(v7307) & ~(v7311)) == 1) ? 0x1 : 0x0) | ((((~(v7013) & ~(v7017)) == 1) ? 0x1 : 0x0) & ((v7294 == 1) ? 0x1 : 0x0))))
  t324 = zext<?>(v7410)
  t325 = concat(extract<63:8>(v7411), ((extract<7:0>((v7279 + v7279)) + extract<7:0>(v7278)) + zext<?>(v7324)))
  t326 = (v7070 & v7421)
  t327 = concat(extract<63:8>(v7411), (((extract<7:0>((v7279 + v7279)) + extract<7:0>(v7278)) + zext<?>(v7324)) - ((((~(v7307) & ~(v7311)) == 1) ? 0x1 : 0x0) | ((((~(v7013) & ~(v7017)) == 1) ? 0x1 : 0x0) & ((v7294 == 1) ? 0x1 : 0x0)))))
  t328 = concat(extract<63:8>(v7411), ((((extract<7:0>((v7279 + v7279)) + extract<7:0>(v7278)) + zext<?>(v7324)) - ((((~(v7307) & ~(v7311)) == 1) ? 0x1 : 0x0) | ((((~(v7013) & ~(v7017)) == 1) ? 0x1 : 0x0) & ((v7294 == 1) ? 0x1 : 0x0)))) + 0x1))
  t329 = zext<?>(v7446)
  t330 = (v7447 << 0x3e)
  t331 = (v7423 + v7456)
  t332 = (v7458 + v7449)
  t333 = (v7466 - v6580)
  t334 = (v7474 - v6611)
  t335 = (v7538 + v3510)
  t336 = (v7546 * v7563)
  t337 = (v7569 - v7565)
  t338 = (v7585 + v7577)
  t339 = (v7587 * v7595)
  t340 = (v7515 - v7565)
  t341 = (v7609 + v7601)
  t342 = (v7611 - v7597)
  t343 = (v7627 + v7619)
  t344 = (v7601 + v5218)
  t345 = (v7637 - v7597)
  t346 = (v7667 + v7659)
  t347 = (v7677 * v7563)
  t348 = (v7683 + v7679)
  t349 = (v7685 * v7595)
  t350 = (v7679 - v7693)
  t351 = (v7705 + v7697)
  t352 = (v7697 - v7715)
  t353 = (v7727 + v7719)
  t354 = (v7749 + v7741)
  t355 = (v7773 + v7765)
  t356 = (v7802 - v7810)
  t357 = (v7812 - v7820)
  t358 = (v7822 - v7490)
  t359 = (v7842 + v5770)
  t360 = (v7844 + v7820)
  t361 = (v7852 + v7490)
  t362 = -(v7889)
  t363 = (v7893 * v5633)
  t364 = (v7901 + v7889)
  t365 = (v7565 + v7505)
  t366 = (v7924 + v7597)
  t367 = (v7948 + v7940)
  t368 = (v7987 + v4274)
  t369 = (v7995 * v4203)
  t370 = (v8033 + v8003)
  t371 = (v8060 * v3785)
  t372 = (v8062 + v8013)
  t373 = (v8066 + v7693)
  t374 = (v8074 + v7715)
  t375 = (v8114 + v8106)
  t376 = (v8116 + v5338)
  t377 = extract<63:56>(v2059)
  t378 = extract<55:48>(v2059)
  t379 = extract<47:40>(v2059)
  t380 = extract<39:32>(v2059)
  t381 = extract<31:24>(v2059)
  t382 = extract<23:16>(v2059)
  t383 = extract<15:8>(v2059)
  t384 = extract<63:56>(v2050)
  t385 = extract<55:48>(v2050)
  t386 = extract<47:40>(v2050)
  t387 = extract<39:32>(v2050)
  t388 = extract<31:24>(v2050)
  t389 = extract<23:16>(v2050)
  t390 = extract<15:8>(v2050)
  t391 = extract<63:56>(v2056)
  t392 = extract<55:48>(v2056)
  t393 = extract<47:40>(v2056)
  t394 = extract<39:32>(v2056)
  t395 = extract<31:24>(v2056)
  t396 = extract<23:16>(v2056)
  t397 = extract<15:8>(v2056)
  t398 = extract<63:56>(v2048)
  t399 = extract<55:48>(v2048)
  t400 = extract<47:40>(v2048)
  t401 = extract<39:32>(v2048)
  t402 = extract<31:24>(v2048)
  t403 = extract<23:16>(v2048)
  t404 = extract<15:8>(v2048)
  t405 = extract<63:56>(v2049)
  t406 = extract<55:48>(v2049)
  t407 = extract<47:40>(v2049)
  t408 = extract<39:32>(v2049)
  t409 = extract<31:24>(v2049)
  t410 = extract<23:16>(v2049)
  t411 = extract<15:8>(v2049)
  t412 = extract<63:56>(v2055)
  t413 = extract<55:48>(v2055)
  t414 = extract<47:40>(v2055)
  t415 = extract<39:32>(v2055)
  t416 = extract<31:24>(v2055)
  t417 = extract<23:16>(v2055)
  t418 = extract<15:8>(v2055)
  t419 = extract<63:56>(v2054)
  t420 = extract<55:48>(v2054)
  t421 = extract<47:40>(v2054)
  t422 = extract<39:32>(v2054)
  t423 = extract<31:24>(v2054)
  t424 = extract<23:16>(v2054)
  t425 = extract<15:8>(v2054)
  t426 = extract<63:56>(v2051)
  t427 = extract<55:48>(v2051)
  t428 = extract<47:40>(v2051)
  t429 = extract<39:32>(v2051)
  t430 = extract<31:24>(v2051)
  t431 = extract<23:16>(v2051)
  t432 = extract<15:8>(v2051)
  t433 = extract<63:56>(v2247)
  t434 = extract<55:48>(v2247)
  t435 = extract<47:40>(v2247)
  t436 = extract<39:32>(v2247)
  t437 = extract<31:24>(v2247)
  t438 = extract<23:16>(v2247)
  t439 = extract<15:8>(v2247)
  t440 = extract<63:56>(v2058)
  t441 = extract<55:48>(v2058)
  t442 = extract<47:40>(v2058)
  t443 = extract<39:32>(v2058)
  t444 = extract<31:24>(v2058)
  t445 = extract<23:16>(v2058)
  t446 = extract<15:8>(v2058)
  t447 = extract<63:56>(v2053)
  t448 = extract<55:48>(v2053)
  t449 = extract<47:40>(v2053)
  t450 = extract<39:32>(v2053)
  t451 = extract<31:24>(v2053)
  t452 = extract<23:16>(v2053)
  t453 = extract<15:8>(v2053)
  t454 = extract<63:56>(v2057)
  t455 = extract<55:48>(v2057)
  t456 = extract<47:40>(v2057)
  t457 = extract<39:32>(v2057)
  t458 = extract<31:24>(v2057)
  t459 = extract<23:16>(v2057)
  t460 = extract<15:8>(v2057)
  t461 = extract<31:0>((v2792 + v2914))
  t462 = (v2929 & 0xffffff)
  t463 = extract<63:56>(v2792)
  t464 = extract<55:48>(v2792)
  t465 = extract<47:40>(v2792)
  t466 = extract<39:32>(v2792)
  t467 = extract<31:24>(v2792)
  t468 = extract<23:16>(v2792)
  t469 = extract<15:8>(v2792)
  t470 = (0x5cf000 - v2932)
  t471 = (extract<31:0>(v2955) + extract<31:0>(v2995))
  t472 = (0x950c6271 + v2997)
  t473 = (0xeb95 + extract<31:0>(v3033))
  t474 = (v3006 & 0xffffff)
  t475 = (0xc6271 - v3056)
  t476 = (v2997 & 0xffffff)
  t477 = (extract<31:0>(v3095) & extract<31:0>(v2995))
  t478 = (v3097 | extract<31:0>(v3079))
  t479 = (v3105 + v3047)
  t480 = extract<63:56>(v3510)
  t481 = extract<55:48>(v3510)
  t482 = extract<47:40>(v3510)
  t483 = extract<39:32>(v3510)
  t484 = extract<31:24>(v3510)
  t485 = extract<23:16>(v3510)
  t486 = extract<15:8>(v3510)
  t487 = extract<63:56>(v3151)
  t488 = extract<55:48>(v3151)
  t489 = extract<47:40>(v3151)
  t490 = extract<39:32>(v3151)
  t491 = extract<31:24>(v3151)
  t492 = extract<23:16>(v3151)
  t493 = extract<15:8>(v3151)
  t494 = (v3752 - v3766)
  t495 = (((v3697 == 1) ? 0x1 : 0x0) & ((v3543 == 0) ? 0x1 : 0x0))
  t496 = zext<?>(v3780)
  t497 = (extract<31:0>(v3778) & v3781)
  t498 = extract<63:56>(v3785)
  t499 = extract<55:48>(v3785)
  t500 = extract<47:40>(v3785)
  t501 = extract<39:32>(v3785)
  t502 = extract<31:24>(v3784)
  t503 = extract<23:16>(v3784)
  t504 = extract<15:8>(v3784)
  t505 = extract<63:56>(v3957)
  t506 = extract<55:48>(v3957)
  t507 = extract<47:40>(v3957)
  t508 = extract<39:32>(v3957)
  t509 = extract<31:24>(v3957)
  t510 = extract<23:16>(v3957)
  t511 = extract<15:8>(v3957)
  t512 = extract<63:56>(v4037)
  t513 = extract<55:48>(v4037)
  t514 = extract<47:40>(v4037)
  t515 = extract<39:32>(v4037)
  t516 = extract<31:24>(v4037)
  t517 = extract<23:16>(v4037)
  t518 = extract<15:8>(v4037)
  t519 = extract<63:56>(v3848)
  t520 = extract<55:48>(v3848)
  t521 = extract<47:40>(v3848)
  t522 = extract<39:32>(v3848)
  t523 = extract<31:24>(v3848)
  t524 = extract<23:16>(v3848)
  t525 = extract<15:8>(v3848)
  t526 = extract<63:56>(v4130)
  t527 = extract<55:48>(v4130)
  t528 = extract<47:40>(v4130)
  t529 = extract<39:32>(v4130)
  t530 = extract<31:24>(v4130)
  t531 = extract<23:16>(v4130)
  t532 = extract<15:8>(v4130)
  t533 = (extract<31:0>(v4200) & 0x1)
  t534 = extract<63:56>(v4203)
  t535 = extract<55:48>(v4203)
  t536 = extract<47:40>(v4203)
  t537 = extract<39:32>(v4203)
  t538 = extract<31:24>(v4202)
  t539 = extract<23:16>(v4202)
  t540 = extract<15:8>(v4202)
  t541 = extract<63:56>(v4274)
  t542 = extract<55:48>(v4274)
  t543 = extract<47:40>(v4274)
  t544 = extract<39:32>(v4274)
  t545 = extract<31:24>(v4274)
  t546 = extract<23:16>(v4274)
  t547 = extract<15:8>(v4274)
  t548 = extract<63:56>(v5338)
  t549 = extract<55:48>(v5338)
  t550 = extract<47:40>(v5338)
  t551 = extract<39:32>(v5338)
  t552 = extract<31:24>(v5338)
  t553 = extract<23:16>(v5338)
  t554 = extract<15:8>(v5338)
  t555 = extract<31:0>(v2055)
  t556 = extract<63:56>(v5375)
  t557 = extract<55:48>(v5375)
  t558 = extract<47:40>(v5375)
  t559 = extract<39:32>(v5375)
  t560 = extract<31:24>(v5375)
  t561 = extract<23:16>(v5375)
  t562 = extract<15:8>(v5375)
  t563 = extract<63:56>(v5388)
  t564 = extract<55:48>(v5388)
  t565 = extract<47:40>(v5388)
  t566 = extract<39:32>(v5388)
  t567 = extract<31:24>(v5388)
  t568 = extract<23:16>(v5388)
  t569 = extract<15:8>(v5388)
  t570 = (((v5592 == 0) ? 0x1 : 0x0) & 0xda)
  t571 = zext<?>(v5620)
  t572 = extract<63:56>(v5633)
  t573 = extract<55:48>(v5633)
  t574 = extract<47:40>(v5633)
  t575 = extract<39:32>(v5633)
  t576 = extract<31:24>(v5633)
  t577 = extract<23:16>(v5633)
  t578 = extract<15:8>(v5633)
  t579 = extract<63:56>(v5655)
  t580 = extract<55:48>(v5655)
  t581 = extract<47:40>(v5655)
  t582 = extract<39:32>(v5655)
  t583 = extract<31:24>(v5655)
  t584 = extract<23:16>(v5655)
  t585 = extract<15:8>(v5655)
  t586 = extract<63:56>(v5835)
  t587 = extract<55:48>(v5835)
  t588 = extract<47:40>(v5835)
  t589 = extract<39:32>(v5835)
  t590 = extract<31:24>(v5835)
  t591 = extract<23:16>(v5835)
  t592 = extract<15:8>(v5835)
  t593 = extract<63:56>(v6017)
  t594 = extract<55:48>(v6017)
  t595 = extract<47:40>(v6017)
  t596 = extract<39:32>(v6017)
  t597 = extract<31:24>(v6017)
  t598 = extract<23:16>(v6017)
  t599 = extract<15:8>(v6017)
  t600 = extract<63:56>(v6079)
  t601 = extract<55:48>(v6079)
  t602 = extract<47:40>(v6079)
  t603 = extract<39:32>(v6079)
  t604 = extract<31:24>(v6079)
  t605 = extract<23:16>(v6079)
  t606 = extract<15:8>(v6079)
  t607 = extract<63:56>(v5676)
  t608 = extract<55:48>(v5676)
  t609 = extract<47:40>(v5676)
  t610 = extract<39:32>(v5676)
  t611 = extract<31:24>(v5676)
  t612 = extract<23:16>(v5676)
  t613 = extract<15:8>(v5676)
  t614 = extract<63:56>(v6190)
  t615 = extract<55:48>(v6190)
  t616 = extract<47:40>(v6190)
  t617 = extract<39:32>(v6190)
  t618 = extract<31:24>(v6190)
  t619 = extract<23:16>(v6190)
  t620 = extract<15:8>(v6190)
  t621 = extract<31:0>(v6289)
  t622 = (v6297 & 0xffffff)
  t623 = extract<31:0>((v6289 + v5870))
  t624 = (v6310 & 0xffffff)
  t625 = extract<31:0>(v6334)
  t626 = (v6341 & 0xffffff)
  t627 = (v6302 - v6313)
  t628 = (0x7fff00 + extract<31:0>(v6367))
  t629 = (extract<31:0>(v6334) + v6369)
  t630 = (0xffffff & v6378)
  t631 = extract<31:0>(v6416)
  t632 = (v6344 - v6387)
  t633 = (v6369 & 0xffffff)
  t634 = (extract<31:0>(v6463) & extract<31:0>(v6367))
  t635 = (v6465 | extract<31:0>(v6447))
  t636 = (v6473 + v6423)
  t637 = extract<63:56>(v6580)
  t638 = extract<55:48>(v6580)
  t639 = extract<47:40>(v6580)
  t640 = extract<39:32>(v6580)
  t641 = extract<31:24>(v6580)
  t642 = extract<23:16>(v6580)
  t643 = extract<15:8>(v6580)
  t644 = extract<63:56>(v6611)
  t645 = extract<55:48>(v6611)
  t646 = extract<47:40>(v6611)
  t647 = extract<39:32>(v6611)
  t648 = extract<31:24>(v6611)
  t649 = extract<23:16>(v6611)
  t650 = extract<15:8>(v6611)
  t651 = extract<31:0>(v6659)
  t652 = (v6668 & 0x7fffffff)
  t653 = extract<31:24>(v6671)
  t654 = extract<23:16>(v6671)
  t655 = extract<15:8>(v6671)
  t656 = (v6752 & 0x7fffffff)
  t657 = extract<31:24>(v6774)
  t658 = extract<23:16>(v6774)
  t659 = extract<15:8>(v6774)
  t660 = extract<63:56>(v6792)
  t661 = extract<55:48>(v6792)
  t662 = extract<47:40>(v6792)
  t663 = extract<39:32>(v6792)
  t664 = extract<31:24>(v6791)
  t665 = extract<23:16>(v6791)
  t666 = extract<15:8>(v6791)
  t667 = extract<31:0>(v6655)
  t668 = (v6812 & 0x7fffffff)
  t669 = extract<63:56>(v6836)
  t670 = extract<55:48>(v6836)
  t671 = extract<47:40>(v6836)
  t672 = extract<39:32>(v6836)
  t673 = extract<31:24>(v6836)
  t674 = extract<23:16>(v6836)
  t675 = extract<15:8>(v6836)
  t676 = extract<31:0>(v6872)
  t677 = (v6898 & 0x7fffffff)
  t678 = (v6909 & 0x3f928493)
  t679 = (v6912 + v6912)
  t680 = extract<31:0>((0x7f928493 + v6872))
  t681 = (v6929 & 0x7fffffff)
  t682 = -(v6920)
  t683 = extract<31:0>((v6872 + v6941))
  t684 = (v6949 + 0x7f928493)
  t685 = (v6952 & 0x7fffffff)
  t686 = extract<63:56>(v6971)
  t687 = extract<55:48>(v6971)
  t688 = extract<47:40>(v6971)
  t689 = extract<39:32>(v6971)
  t690 = extract<31:24>(v6971)
  t691 = extract<23:16>(v6971)
  t692 = extract<15:8>(v6971)
  t693 = (extract<31:0>(v6989) & 0x57e4ef3)
  t694 = (v6961 - v6932)
  t695 = (v6932 - v6901)
  t696 = extract<31:0>(v6971)
  t697 = ((v7029 + 0x2bf2779) + zext<?>(v7023))
  t698 = (v7032 - v6996)
  t699 = (v7043 - extract<31:0>(v7019))
  t700 = (v7052 & 0x7fffffff)
  t701 = (v7032 & 0x7fffffff)
  t702 = (v6815 << 0x1f)
  t703 = (v7095 - v6815)
  t704 = (extract<31:0>(v7112) + v7103)
  t705 = (v6752 * 0xe97c00c)
  t706 = (v7119 + v7128)
  t707 = (extract<31:0>(v7142) + v7133)
  t708 = (v6836 - v6882)
  t709 = (v6882 - v6891)
  t710 = extract<7:0>(v7194)
  t711 = zext<?>(v7251)
  t712 = (v7252 * 0x68552011)
  t713 = (v7255 + v7149)
  t714 = (extract<31:0>(v7173) + v7260)
  t715 = (extract<31:0>(v7190) + v7269)
  t716 = (v6996 + extract<31:0>(v7019))
  t717 = (v7077 - v7085)
  t718 = (v7085 - extract<31:0>(v6971))
  t719 = extract<63:56>(v7332)
  t720 = extract<55:48>(v7332)
  t721 = extract<47:40>(v7332)
  t722 = extract<39:32>(v7332)
  t723 = extract<31:24>(v7332)
  t724 = extract<23:16>(v7332)
  t725 = extract<15:8>(v7332)
  t726 = extract<63:56>(v7345)
  t727 = extract<55:48>(v7345)
  t728 = extract<47:40>(v7345)
  t729 = extract<39:32>(v7345)
  t730 = extract<31:24>(v7345)
  t731 = extract<23:16>(v7345)
  t732 = extract<15:8>(v7345)
  t733 = extract<63:56>(v7358)
  t734 = extract<55:48>(v7358)
  t735 = extract<47:40>(v7358)
  t736 = extract<39:32>(v7358)
  t737 = extract<31:24>(v7358)
  t738 = extract<23:16>(v7358)
  t739 = extract<15:8>(v7358)
  t740 = extract<63:56>(v7371)
  t741 = extract<55:48>(v7371)
  t742 = extract<47:40>(v7371)
  t743 = extract<39:32>(v7371)
  t744 = extract<31:24>(v7371)
  t745 = extract<23:16>(v7371)
  t746 = extract<15:8>(v7371)
  t747 = extract<63:56>(v7384)
  t748 = extract<55:48>(v7384)
  t749 = extract<47:40>(v7384)
  t750 = extract<39:32>(v7384)
  t751 = extract<31:24>(v7384)
  t752 = extract<23:16>(v7384)
  t753 = extract<15:8>(v7384)
  t754 = extract<63:56>(v7397)
  t755 = extract<55:48>(v7397)
  t756 = extract<47:40>(v7397)
  t757 = extract<39:32>(v7397)
  t758 = extract<31:24>(v7397)
  t759 = extract<23:16>(v7397)
  t760 = extract<15:8>(v7397)
  t761 = extract<31:0>((v7279 + v7279))
  t762 = ((((extract<7:0>((v7279 + v7279)) + extract<7:0>(v7278)) + zext<?>(v7324)) - ((((~(v7307) & ~(v7311)) == 1) ? 0x1 : 0x0) | ((((~(v7013) & ~(v7017)) == 1) ? 0x1 : 0x0) & ((v7294 == 1) ? 0x1 : 0x0)))) + 0x1)
  t763 = zext<?>(v7445)
  t764 = extract<63:56>(v7868)
  t765 = extract<55:48>(v7868)
  t766 = extract<47:40>(v7868)
  t767 = extract<39:32>(v7868)
  t768 = extract<31:24>(v7868)
  t769 = extract<23:16>(v7868)
  t770 = extract<15:8>(v7868)
  t771 = extract<63:56>(v7905)
  t772 = extract<55:48>(v7905)
  t773 = extract<47:40>(v7905)
  t774 = extract<39:32>(v7905)
  t775 = extract<31:24>(v7905)
  t776 = extract<23:16>(v7905)
  t777 = extract<15:8>(v7905)
  t778 = extract<63:56>(v7958)
  t779 = extract<55:48>(v7958)
  t780 = extract<47:40>(v7958)
  t781 = extract<39:32>(v7958)
  t782 = extract<31:24>(v7958)
  t783 = extract<23:16>(v7958)
  t784 = extract<15:8>(v7958)
  t785 = extract<63:56>(v8041)
  t786 = extract<55:48>(v8041)
  t787 = extract<47:40>(v8041)
  t788 = extract<39:32>(v8041)
  t789 = extract<31:24>(v8041)
  t790 = extract<23:16>(v8041)
  t791 = extract<15:8>(v8041)
  t792 = extract<7:0>(v8212)
  t793 = (0x2 * extract<7:0>(v8212))
  t794 = (0x3 * extract<7:0>(v8212))
  t795 = (0x4 * extract<7:0>(v8212))
  t796 = (0x5 * extract<7:0>(v8212))
  t797 = (0x6 * extract<7:0>(v8212))
  t798 = (0x7 * extract<7:0>(v8212))
  t799 = (0x8 * extract<7:0>(v8212))
  t800 = (0x9 * extract<7:0>(v8212))
  t801 = (0xa * extract<7:0>(v8212))
  t802 = (0xb * extract<7:0>(v8212))
  t803 = (0xc * extract<7:0>(v8212))
  t804 = (0xd * extract<7:0>(v8212))
  t805 = (0xe * extract<7:0>(v8212))
  t806 = (0xf * extract<7:0>(v8212))
  t807 = (0x10 * extract<7:0>(v8212))
  t808 = (0x11 * extract<7:0>(v8212))
  t809 = (0x12 * extract<7:0>(v8212))
  t810 = (0x13 * extract<7:0>(v8212))
  t811 = (0x14 * extract<7:0>(v8212))
  t812 = (0x15 * extract<7:0>(v8212))
  t813 = (0x16 * extract<7:0>(v8212))
  t814 = (0x17 * extract<7:0>(v8212))
  t815 = (0x18 * extract<7:0>(v8212))
  t816 = (0x19 * extract<7:0>(v8212))
  t817 = (0x1a * extract<7:0>(v8212))
  t818 = (0x1b * extract<7:0>(v8212))
  t819 = (0x1c * extract<7:0>(v8212))
  t820 = (0x1d * extract<7:0>(v8212))
  t821 = (0x1e * extract<7:0>(v8212))
  t822 = (0x1f * extract<7:0>(v8212))
  t823 = (0x20 * extract<7:0>(v8212))
  t824 = (0x21 * extract<7:0>(v8212))
  t825 = (0x22 * extract<7:0>(v8212))
  t826 = (0x23 * extract<7:0>(v8212))
  t827 = (0x24 * extract<7:0>(v8212))
  t828 = (0x25 * extract<7:0>(v8212))
  t829 = (0x26 * extract<7:0>(v8212))
  t830 = (0x27 * extract<7:0>(v8212))
  t831 = (0x28 * extract<7:0>(v8212))
  t832 = (0x29 * extract<7:0>(v8212))
  t833 = (0x2a * extract<7:0>(v8212))
  t834 = (0x2b * extract<7:0>(v8212))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18016d0ab: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e1db8e: mov rbp, rsp
    rbp = v2770;

    // 0x180e1db98: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180e1dba0: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180e1dba8: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180e1dbc2: mov r8, rcx
    r8 = v2815;

    // 0x180e1dbdd: mov rcx, rdx
    rcx = v2794;

    // 0x180e1dc26: lea r10d, [rsi + rax]
    r10 = t1;

    // 0x180e1dc2a: and r10d, edx
    r10 = t2;

    // 0x180e1dc2d: mov rcx, rsi
    rcx = v2792;

    // 0x180e1dc30: mov r9, rsi
    r9 = v2792;

    // 0x180e1dc37: shr rcx, 0x18
    rcx = t3;

    // 0x180e1dc3b: mov r8, rax
    r8 = v2914;

    // 0x180e1dc4c: seta sil
    rsi = t4;

    // 0x180e1dc50: add ecx, esi
    rcx = t5;

    // 0x180e1dc52: add r8d, ecx
    r8 = t6;

    // 0x180e1dc55: mov ebx, r8d
    rbx = t6;

    // 0x180e1dc58: shl r8, 0x18
    r8 = t7;

    // 0x180e1dc5c: or r10, r8
    r10 = t8;

    // 0x180e1dc5f: mov r8, r9
    r8 = v2942;

    // 0x180e1dc62: shr r8, 0x30
    r8 = t9;

    // 0x180e1dc6a: add eax, r8d
    rax = t10;

    // 0x180e1dc6d: and ebx, edx
    rbx = t11;

    // 0x180e1dc74: seta r8b
    r8 = t12;

    // 0x180e1dc80: sete dil
    rdi = t13;

    // 0x180e1dc84: and edi, esi
    rdi = t14;

    // 0x180e1dc86: or edi, r8d
    rdi = t15;

    // 0x180e1dc89: add edi, eax
    rdi = t16;

    // 0x180e1dc8b: shl rdi, 0x30
    rdi = t17;

    // 0x180e1dc99: mov rcx, r10
    rcx = v3024;

    // 0x180e1dc9c: and rcx, rax
    rcx = t18;

    // 0x180e1dc9f: or rcx, rdi
    rcx = t19;

    // 0x180e1dcac: mov rsi, rcx
    rsi = v3140;

    // 0x180e1dcaf: mov r15, rcx
    r15 = v3140;

    // 0x180e1dcb2: xor rsi, rax
    rsi = t20;

    // 0x180e1dcb5: imul rsi, rax
    rsi = t21;

    // 0x180e1dcb9: mov rcx, rsi
    rcx = v3160;

    // 0x180e1dcbc: shr rcx, 0x3c
    rcx = t22;

    // 0x180e1dcc0: mov rdx, rsi
    rdx = v3160;

    // 0x180e1dcc3: shr rdx, 0x20
    rdx = t23;

    // 0x180e1dcc7: shr rdx, cl
    rdx = t24;

    // 0x180e1dcca: xor rdx, rsi
    rdx = t25;

    // 0x180e1dccd: imul rdx, rax
    rdx = t26;

    // 0x180e1dcdb: mov r9, r15
    r9 = v3151;

    // 0x180e1dcde: xor r9, r8
    r9 = t27;

    // 0x180e1dce1: imul r9, r8
    r9 = t28;

    // 0x180e1dce5: mov rcx, r9
    rcx = v3211;

    // 0x180e1dce8: shr rcx, 0x3c
    rcx = t29;

    // 0x180e1dcec: mov rax, r9
    rax = v3211;

    // 0x180e1dcef: shr rax, 0x20
    rax = t30;

    // 0x180e1dcf3: shr rax, cl
    rax = t31;

    // 0x180e1dcf6: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x180e1dd08: mov r11, rsi
    r11 = v3240;

    // 0x180e1dd0b: xor r11, r10
    r11 = t32;

    // 0x180e1dd0e: imul r11, r10
    r11 = t33;

    // 0x180e1dd12: mov rcx, r11
    rcx = v3253;

    // 0x180e1dd15: shr rcx, 0x3c
    rcx = t34;

    // 0x180e1dd19: mov rdi, r11
    rdi = v3253;

    // 0x180e1dd1c: shr rdi, 0x20
    rdi = t35;

    // 0x180e1dd20: shr rdi, cl
    rdi = t36;

    // 0x180e1dd23: xor rax, r9
    rax = t37;

    // 0x180e1dd26: imul rax, r8
    rax = t38;

    // 0x180e1dd2a: xor rdi, r11
    rdi = t39;

    // 0x180e1dd2d: imul rdi, r10
    rdi = t40;

    // 0x180e1dd3b: mov r10, rsi
    r10 = v3240;

    // 0x180e1dd3e: xor r10, r8
    r10 = t41;

    // 0x180e1dd41: imul r10, r8
    r10 = t42;

    // 0x180e1dd45: mov rcx, r10
    rcx = v3315;

    // 0x180e1dd48: shr rcx, 0x3c
    rcx = t43;

    // 0x180e1dd4c: mov r9, r10
    r9 = v3315;

    // 0x180e1dd4f: shr r9, 0x20
    r9 = t44;

    // 0x180e1dd53: shr r9, cl
    r9 = t45;

    // 0x180e1dd56: xor r9, r10
    r9 = t46;

    // 0x180e1dd59: imul r9, r8
    r9 = t47;

    // 0x180e1dd5d: xor r9, rdi
    r9 = t48;

    // 0x180e1dd6a: mov r11, rsi
    r11 = v3240;

    // 0x180e1dd6d: xor r11, r10
    r11 = t49;

    // 0x180e1dd70: imul r11, r10
    r11 = t50;

    // 0x180e1dd74: mov rcx, r11
    rcx = v3373;

    // 0x180e1dd77: shr rcx, 0x3c
    rcx = t51;

    // 0x180e1dd7b: mov r8, r11
    r8 = v3373;

    // 0x180e1dd7e: shr r8, 0x20
    r8 = t52;

    // 0x180e1dd82: shr r8, cl
    r8 = t53;

    // 0x180e1dd8f: xor rbx, r9
    rbx = t54;

    // 0x180e1dd92: xor r8, r11
    r8 = t55;

    // 0x180e1dd95: imul r8, r10
    r8 = t56;

    // 0x180e1dd99: xor r8, rdi
    r8 = t57;

    // 0x180e1dda6: xor rsi, r9
    rsi = t58;

    // 0x180e1dda9: imul rsi, r9
    rsi = t59;

    // 0x180e1ddad: mov rcx, rsi
    rcx = v3438;

    // 0x180e1ddb0: shr rcx, 0x3c
    rcx = t60;

    // 0x180e1ddb4: mov r10, rsi
    r10 = v3438;

    // 0x180e1ddb7: shr r10, 0x20
    r10 = t61;

    // 0x180e1ddbb: shr r10, cl
    r10 = t62;

    // 0x180e1ddc8: xor rcx, r8
    rcx = t63;

    // 0x180e1ddcb: or rcx, rbx
    rcx = t64;

    // 0x180e1ddce: xor r10, rsi
    r10 = t65;

    // 0x180e1ddd1: imul r10, r9
    r10 = t66;

    // 0x180e1ddd5: xor r10, rdi
    r10 = t67;

    // 0x180e1dde2: xor rsi, r10
    rsi = t68;

    // 0x180e1dde5: xor rdx, rax
    rdx = t69;

    // 0x180e1ddf9: add r8, rdx
    r8 = t70;

    // 0x180e1ddfc: or rsi, rcx
    rsi = t71;

    // 0x180e1ddff: setne bl
    rbx = t72;

    // 0x180e1de0c: mov r9, r15
    r9 = v3151;

    // 0x180e1de0f: xor r9, rdi
    r9 = t73;

    // 0x180e1de12: imul r9, rdi
    r9 = t74;

    // 0x180e1de16: mov rcx, r9
    rcx = v3558;

    // 0x180e1de19: shr rcx, 0x3c
    rcx = t75;

    // 0x180e1de1d: mov rsi, r9
    rsi = v3558;

    // 0x180e1de20: shr rsi, 0x20
    rsi = t76;

    // 0x180e1de24: shr rsi, cl
    rsi = t77;

    // 0x180e1de27: xor rsi, r9
    rsi = t78;

    // 0x180e1de2a: imul rsi, rdi
    rsi = t79;

    // 0x180e1de2e: xor rsi, rax
    rsi = t80;

    // 0x180e1de3b: mov r9, r15
    r9 = v3151;

    // 0x180e1de42: xor r9, rdi
    r9 = t81;

    // 0x180e1de45: imul r9, rdi
    r9 = t82;

    // 0x180e1de49: mov rcx, r9
    rcx = v3627;

    // 0x180e1de4c: shr rcx, 0x3c
    rcx = t83;

    // 0x180e1de50: mov r10, r9
    r10 = v3627;

    // 0x180e1de53: shr r10, 0x20
    r10 = t84;

    // 0x180e1de57: shr r10, cl
    r10 = t85;

    // 0x180e1de64: xor rcx, rsi
    rcx = t86;

    // 0x180e1de67: xor r10, r9
    r10 = t87;

    // 0x180e1de6a: imul r10, rdi
    r10 = t88;

    // 0x180e1de6e: xor r10, rax
    r10 = t89;

    // 0x180e1de7b: xor rsi, r10
    rsi = t90;

    // 0x180e1de7e: or rsi, rcx
    rsi = t91;

    // 0x180e1de81: sete sil
    rsi = t92;

    // 0x180e1de8f: mov r9, r15
    r9 = v3151;

    // 0x180e1de92: xor r9, rdi
    r9 = t93;

    // 0x180e1de95: imul r9, rdi
    r9 = t94;

    // 0x180e1de99: mov rcx, r9
    rcx = v3712;

    // 0x180e1de9c: shr rcx, 0x3c
    rcx = t95;

    // 0x180e1dea0: mov r10, r9
    r10 = v3712;

    // 0x180e1dea3: shr r10, 0x20
    r10 = t96;

    // 0x180e1dea7: shr r10, cl
    r10 = t97;

    // 0x180e1deaa: xor r10, r9
    r10 = t98;

    // 0x180e1dead: imul r10, rdi
    r10 = t99;

    // 0x180e1deb1: xor r10, rax
    r10 = t100;

    // 0x180e1deb4: and sil, bl
    rsi = t101;

    // 0x180e1dec9: sete cl
    rcx = t102;

    // 0x180e1decc: movzx eax, sil
    rax = t103;

    // 0x180e1ded0: and ecx, eax
    rcx = t104;

    // 0x180e1ded6: imul r8, rcx
    r8 = t105;

    // 0x180e1defa: mov r15, r14
    r15 = v2796;

    // 0x180e1df00: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180e1df0f: mov r10, rcx
    r10 = v3842;

    // 0x180e1df12: mov rdx, rcx
    rdx = v3842;

    // 0x180e1df15: xor r10, r9
    r10 = t106;

    // 0x180e1df18: imul r10, r9
    r10 = t107;

    // 0x180e1df1c: mov rcx, r10
    rcx = v3857;

    // 0x180e1df1f: shr rcx, 0x3c
    rcx = t108;

    // 0x180e1df23: mov rdi, r10
    rdi = v3857;

    // 0x180e1df26: shr rdi, 0x20
    rdi = t109;

    // 0x180e1df2a: shr rdi, cl
    rdi = t110;

    // 0x180e1df37: mov rbx, rdx
    rbx = v3848;

    // 0x180e1df3a: xor rbx, r11
    rbx = t111;

    // 0x180e1df3d: imul rbx, r11
    rbx = t112;

    // 0x180e1df41: mov rcx, rbx
    rcx = v3897;

    // 0x180e1df44: shr rcx, 0x3c
    rcx = t113;

    // 0x180e1df48: mov rsi, rbx
    rsi = v3897;

    // 0x180e1df4b: shr rsi, 0x20
    rsi = t114;

    // 0x180e1df4f: shr rsi, cl
    rsi = t115;

    // 0x180e1df52: xor rdi, r10
    rdi = t116;

    // 0x180e1df55: imul rdi, r9
    rdi = t117;

    // 0x180e1df59: xor rsi, rbx
    rsi = t118;

    // 0x180e1df5c: imul rsi, r11
    rsi = t119;

    // 0x180e1df60: xor rdi, rsi
    rdi = t120;

    // 0x180e1df6d: xor rcx, rdi
    rcx = t121;

    // 0x180e1df70: mov r11, rcx
    r11 = v3957;

    // 0x180e1df81: mov r10, rdx
    r10 = v3848;

    // 0x180e1df84: xor r10, rdi
    r10 = t122;

    // 0x180e1df87: imul r10, rdi
    r10 = t123;

    // 0x180e1df8b: mov rcx, r10
    rcx = v3988;

    // 0x180e1df8e: shr rcx, 0x3c
    rcx = t124;

    // 0x180e1df92: mov rbx, r10
    rbx = v3988;

    // 0x180e1df95: shr rbx, 0x20
    rbx = t125;

    // 0x180e1df99: shr rbx, cl
    rbx = t126;

    // 0x180e1df9c: xor rbx, r10
    rbx = t127;

    // 0x180e1df9f: imul rbx, rdi
    rbx = t128;

    // 0x180e1dfa3: xor rbx, rsi
    rbx = t129;

    // 0x180e1dfb0: xor rcx, rbx
    rcx = t130;

    // 0x180e1dfb3: mov r14, rcx
    r14 = v4037;

    // 0x180e1dfc4: mov r10, rdx
    r10 = v3848;

    // 0x180e1dfc7: mov r9, rdx
    r9 = v3848;

    // 0x180e1dfd1: xor r10, rdi
    r10 = t131;

    // 0x180e1dfd4: imul r10, rdi
    r10 = t132;

    // 0x180e1dfd8: mov rcx, r10
    rcx = v4081;

    // 0x180e1dfdb: shr rcx, 0x3c
    rcx = t133;

    // 0x180e1dfdf: mov rbx, r10
    rbx = v4081;

    // 0x180e1dfe2: shr rbx, 0x20
    rbx = t134;

    // 0x180e1dfe6: shr rbx, cl
    rbx = t135;

    // 0x180e1dfe9: xor rbx, r10
    rbx = t136;

    // 0x180e1dfec: imul rbx, rdi
    rbx = t137;

    // 0x180e1dff0: xor rbx, rsi
    rbx = t138;

    // 0x180e1dffd: xor rdx, rbx
    rdx = t139;

    // 0x180e1e01a: sub r10, r8
    r10 = t140;

    // 0x180e1e01d: imul r10, rcx
    r10 = v4170;

    // 0x180e1e021: mov rcx, r14
    rcx = v4044;

    // 0x180e1e024: or rcx, r11
    rcx = t141;

    // 0x180e1e027: or rcx, rdx
    rcx = t142;

    // 0x180e1e02f: sete cl
    rcx = t143;

    // 0x180e1e032: and ecx, eax
    rcx = t144;

    // 0x180e1e034: mov rdx, rcx
    rdx = v4203;

    // 0x180e1e048: mov rbx, r9
    rbx = v4061;

    // 0x180e1e04b: xor rbx, rax
    rbx = t145;

    // 0x180e1e04e: imul rbx, rax
    rbx = t146;

    // 0x180e1e052: mov rcx, rbx
    rcx = v4234;

    // 0x180e1e055: shr rcx, 0x3c
    rcx = t147;

    // 0x180e1e059: mov rdi, rbx
    rdi = v4234;

    // 0x180e1e05c: shr rdi, 0x20
    rdi = t148;

    // 0x180e1e060: shr rdi, cl
    rdi = t149;

    // 0x180e1e063: xor rdi, rbx
    rdi = t150;

    // 0x180e1e066: imul rdi, rax
    rdi = t151;

    // 0x180e1e06a: xor rdi, rsi
    rdi = t152;

    // 0x180e1e074: add r10, r8
    r10 = t153;

    // 0x180e1e077: mov rax, rdi
    rax = v4274;

    // 0x180e1e07a: sub rax, r10
    rax = t154;

    // 0x180e1e087: add r14, rax
    r14 = t155;

    // 0x180e1e08a: imul r14, rdx
    r14 = t156;

    // 0x180e1e09a: mov rdi, r15
    rdi = v3838;

    // 0x180e1e0a7: add r14, r10
    r14 = t157;

    // 0x180e1e0aa: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180e1e0bc: mov r10, rcx
    r10 = v4364;

    // 0x180e1e0bf: mov rdx, rcx
    rdx = v4364;

    // 0x180e1e0c2: xor r10, rsi
    r10 = v4366;

    // 0x180e1e0c9: mov rcx, r10
    rcx = v4379;

    // 0x180e1e0d0: mov r8, r10
    r8 = v4379;

    // 0x180e1e0e4: mov r15, rdx
    r15 = v4370;

    // 0x180e1e0e7: mov r11, rdx
    r11 = v4370;

    // 0x180e1e0ea: xor r15, rbx
    r15 = v4408;

    // 0x180e1e0f1: mov rcx, r15
    rcx = v4421;

    // 0x180e1e0f8: mov r13, r12
    r13 = v2673;

    // 0x180e1e0fb: mov r12, r15
    r12 = v4421;

    // 0x180e1e12d: mov rbx, rdx
    rbx = v4370;

    // 0x180e1e130: xor rbx, rsi
    rbx = v4490;

    // 0x180e1e137: mov rcx, rbx
    rcx = v4501;

    // 0x180e1e13e: mov r15, rbx
    r15 = v4501;

    // 0x180e1e178: sub rdi, r14
    rdi = t158;

    // 0x180e1e17b: imul rdi, rdx
    rdi = v4581;

    // 0x180e1e196: mov r15, r11
    r15 = v4412;

    // 0x180e1e199: xor r15, r10
    r15 = v4602;

    // 0x180e1e1a0: mov rcx, r15
    rcx = v4624;

    // 0x180e1e1a7: mov r12, r15
    r12 = v4624;

    // 0x180e1e1e8: mov r10, r11
    r10 = v4412;

    // 0x180e1e1eb: xor r10, rax
    r10 = v4712;

    // 0x180e1e1f2: mov rcx, r10
    rcx = v4723;

    // 0x180e1e1f9: mov rdx, r10
    rdx = v4723;

    // 0x180e1e214: mov rcx, rdx
    rcx = v4763;

    // 0x180e1e217: sub rcx, r14
    rcx = t159;

    // 0x180e1e21a: sub rcx, rdi
    rcx = t160;

    // 0x180e1e227: add rsi, rcx
    rsi = t161;

    // 0x180e1e23b: mov rbx, rax
    rbx = v4809;

    // 0x180e1e23e: mov rdx, rax
    rdx = v4809;

    // 0x180e1e248: mov rcx, rbx
    rcx = v4824;

    // 0x180e1e24f: mov r10, rbx
    r10 = v4824;

    // 0x180e1e26a: mov rcx, rax
    rcx = v4862;

    // 0x180e1e271: mov r12, rax
    r12 = v4862;

    // 0x180e1e2a3: mov r11, rdx
    r11 = v4815;

    // 0x180e1e2a6: mov r8, rdx
    r8 = v4815;

    // 0x180e1e2b0: mov rcx, r8
    rcx = v4942;

    // 0x180e1e2b7: mov rbx, r8
    rbx = v4942;

    // 0x180e1e2dc: mov rdx, qword ptr [rbp - 8]
    rdx = v2815;

    // 0x180e1e2e2: mov r9, qword ptr [rbp - 0x28]
    r9 = v3838;

    // 0x180e1e2e9: lea r8, [rdi + rsi]
    r8 = v4589;

    // 0x180e1e2ed: add r8, r14
    r8 = t162;

    // 0x180e1e2fa: sub rbx, r8
    rbx = t163;

    // 0x180e1e31c: mov rax, r11
    rax = v4931;

    // 0x180e1e32a: mov rcx, rax
    rcx = v5090;

    // 0x180e1e331: mov r12, rax
    r12 = v5090;

    // 0x180e1e357: mov r12, rcx
    r12 = v5154;

    // 0x180e1e364: mov rdx, r11
    rdx = v4931;

    // 0x180e1e36e: mov rcx, rdx
    rcx = v5169;

    // 0x180e1e375: mov r11, rdx
    r11 = v5169;

    // 0x180e1e397: mov rax, r11
    rax = v5218;

    // 0x180e1e39a: sub rax, r14
    rax = t164;

    // 0x180e1e39d: sub rax, rdi
    rax = t165;

    // 0x180e1e3a0: sub rax, rsi
    rax = v5246;

    // 0x180e1e3a3: sub rax, rbx
    rax = v5254;

    // 0x180e1e3b0: add rcx, rax
    rcx = t166;

    // 0x180e1e3b3: mov rdx, r13
    rdx = v4434;

    // 0x180e1e3b6: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x180e1e3c1: add r8, rax
    r8 = t167;

    // 0x180e1e3c4: add r8, rbx
    r8 = v5295;

    // 0x180e1e3d1: add rax, r8
    rax = t168;

    // 0x180e1e3d8: mov r13, r12
    r13 = v5200;

    // 0x180e1e3e2: add rax, rcx
    rax = v5313;

    // 0x180e1e3ec: mov r8, qword ptr [rdx + 0x38]
    r8 = v2050;

    // 0x180e1e3f0: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2234;

    // 0x180e1e3fb: mov r14d, dword ptr [rdx + 0xa0]
    r14 = t169;

    // 0x180e1e402: mov rcx, qword ptr [rdx + 0xc8]
    rcx = v2051;

    // 0x180e1e40d: mov rcx, qword ptr [rdx + 0xf0]
    rcx = v2247;

    // 0x180e1e42d: mov rcx, qword ptr [rdx + 0x78]
    rcx = v2048;

    // 0x180e1e431: mov r11, qword ptr [rdx + 0x80]
    r11 = v2049;

    // 0x180e1e438: mov rdx, qword ptr [rdx + 0x120]
    rdx = v2058;

    // 0x180e1e446: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2880;

    // 0x180e1e458: mov rsi, r9
    rsi = v5006;

    // 0x180e1e462: sub r8, r15
    r8 = t170;

    // 0x180e1e46f: add r10, r8
    r10 = t171;

    // 0x180e1e472: mov rax, qword ptr [rbp - 0x40]
    rax = v4130;

    // 0x180e1e476: or rax, qword ptr [rbp - 0x48]
    rax = t172;

    // 0x180e1e49b: add rcx, rsi
    rcx = t173;

    // 0x180e1e49e: add r11, rsi
    r11 = t174;

    // 0x180e1e4a1: add rdx, rsi
    rdx = t175;

    // 0x180e1e4a4: add rbx, rsi
    rbx = v5496;

    // 0x180e1e4a7: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5035;

    // 0x180e1e4ab: mov r12, qword ptr [rbp - 0x98]
    r12 = v4566;

    // 0x180e1e4b2: or rsi, r12
    rsi = v5549;

    // 0x180e1e4b5: or rsi, r13
    rsi = v5551;

    // 0x180e1e4b8: mov r13, rsi
    r13 = v5558;

    // 0x180e1e4c6: or rax, qword ptr [rbp - 0x58]
    rax = t176;

    // 0x180e1e4ca: setne dil
    rdi = t177;

    // 0x180e1e4db: or dil, sil
    rdi = t177;

    // 0x180e1e4de: and dil, r9b
    rdi = t178;

    // 0x180e1e4e1: movzx edi, dil
    rdi = t179;

    // 0x180e1e4e5: or rdi, r13
    rdi = t180;

    // 0x180e1e4e8: mov r9, qword ptr [rbp - 0x68]
    r9 = v4694;

    // 0x180e1e4ec: or rdi, r9
    rdi = v5624;

    // 0x180e1e4f3: imul r10, rdi
    r10 = t181;

    // 0x180e1e4f7: add rax, r10
    rax = t182;

    // 0x180e1e4fe: mov r15, qword ptr [rbp - 0xc8]
    r15 = v4203;

    // 0x180e1e505: or r15, qword ptr [rbp - 0xd0]
    r15 = t183;

    // 0x180e1e50c: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3785;

    // 0x180e1e510: mov rax, rdi
    rax = v5683;

    // 0x180e1e513: or rax, r15
    rax = t184;

    // 0x180e1e516: imul rax, rcx
    rax = t185;

    // 0x180e1e51a: or r9, r12
    r9 = v5549;

    // 0x180e1e51d: add r14, qword ptr [rbp - 0x18]
    r14 = t186;

    // 0x180e1e521: sub r14, rax
    r14 = t187;

    // 0x180e1e524: imul r14, r9
    r14 = v5713;

    // 0x180e1e52f: sub rbx, rax
    rbx = t188;

    // 0x180e1e532: sub rbx, r14
    rbx = t189;

    // 0x180e1e535: sub rcx, rax
    rcx = t190;

    // 0x180e1e538: sub rcx, r14
    rcx = t191;

    // 0x180e1e548: add rax, rsi
    rax = t192;

    // 0x180e1e54b: mov r10, rsi
    r10 = v5770;

    // 0x180e1e552: add rax, r14
    rax = t193;

    // 0x180e1e555: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5035;

    // 0x180e1e55d: sub rcx, rbx
    rcx = v5760;

    // 0x180e1e560: add rax, rbx
    rax = v5799;

    // 0x180e1e563: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5200;

    // 0x180e1e56e: add rax, rcx
    rax = v5821;

    // 0x180e1e575: mov rcx, rdi
    rcx = v5683;

    // 0x180e1e578: mov r14, rdi
    r14 = v5683;

    // 0x180e1e57b: imul rcx, r11
    rcx = t194;

    // 0x180e1e57f: add r8, rcx
    r8 = t195;

    // 0x180e1e582: mov r13, qword ptr [rbp - 0x10]
    r13 = v2794;

    // 0x180e1e586: mov rdi, r13
    rdi = v5870;

    // 0x180e1e589: sub rdi, r8
    rdi = t196;

    // 0x180e1e596: mov r12, qword ptr [rbp - 0x28]
    r12 = v3838;

    // 0x180e1e5aa: add rax, rdi
    rax = t197;

    // 0x180e1e5ad: imul rax, r15
    rax = t198;

    // 0x180e1e5b1: sub r11, rcx
    r11 = t199;

    // 0x180e1e5b4: sub r11, rax
    r11 = t200;

    // 0x180e1e5b7: sub rdx, rax
    rdx = t201;

    // 0x180e1e5ba: sub rdx, rcx
    rdx = t202;

    // 0x180e1e5bd: add rcx, r10
    rcx = t203;

    // 0x180e1e5c0: add rcx, rax
    rcx = t204;

    // 0x180e1e5c3: mov rax, r11
    rax = v5923;

    // 0x180e1e5c6: imul rax, r9
    rax = v5963;

    // 0x180e1e5ca: sub rdx, rax
    rdx = t205;

    // 0x180e1e5cd: sub r11, rax
    r11 = t206;

    // 0x180e1e5d0: add rcx, rax
    rcx = t207;

    // 0x180e1e5d7: sub r11, rdx
    r11 = v5977;

    // 0x180e1e5da: add rcx, rdx
    rcx = v5985;

    // 0x180e1e5e1: add rcx, r11
    rcx = v6005;

    // 0x180e1e5f8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5375;

    // 0x180e1e5fc: sub rdx, rax
    rdx = t208;

    // 0x180e1e609: add rcx, rdx
    rcx = t209;

    // 0x180e1e619: imul rcx, qword ptr [rbp - 0x20]
    rcx = t210;

    // 0x180e1e61e: add rdx, rcx
    rdx = t211;

    // 0x180e1e625: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5388;

    // 0x180e1e62c: mov r8, qword ptr [rbp - 0x60]
    r8 = v2792;

    // 0x180e1e630: sub rdx, r8
    rdx = t212;

    // 0x180e1e633: mov r12, qword ptr [rbp - 8]
    r12 = v5558;

    // 0x180e1e637: or r12, r15
    r12 = t213;

    // 0x180e1e641: or r12, qword ptr [rbp - 0x68]
    r12 = v6112;

    // 0x180e1e645: or r12, r14
    r12 = t214;

    // 0x180e1e652: mov r9, qword ptr [rbp - 0x50]
    r9 = v3151;

    // 0x180e1e656: mov rdi, r9
    rdi = v6146;

    // 0x180e1e659: xor rdi, rsi
    rdi = t215;

    // 0x180e1e65c: imul rdi, rsi
    rdi = t216;

    // 0x180e1e660: mov rcx, rdi
    rcx = v6157;

    // 0x180e1e663: shr rcx, 0x3c
    rcx = t217;

    // 0x180e1e667: mov rax, rdi
    rax = v6157;

    // 0x180e1e66a: shr rax, 0x20
    rax = t218;

    // 0x180e1e66e: shr rax, cl
    rax = t219;

    // 0x180e1e671: imul r12, rdx
    r12 = t220;

    // 0x180e1e675: add r12, r8
    r12 = t221;

    // 0x180e1e67c: xor rax, rdi
    rax = t222;

    // 0x180e1e67f: imul rax, rsi
    rax = t223;

    // 0x180e1e68d: mov rdi, r9
    rdi = v6146;

    // 0x180e1e690: xor rdi, rdx
    rdi = t224;

    // 0x180e1e693: imul rdi, rdx
    rdi = t225;

    // 0x180e1e697: mov rcx, rdi
    rcx = v6231;

    // 0x180e1e69a: shr rcx, 0x3c
    rcx = t226;

    // 0x180e1e69e: mov rsi, rdi
    rsi = v6231;

    // 0x180e1e6a1: shr rsi, 0x20
    rsi = t227;

    // 0x180e1e6a5: shr rsi, cl
    rsi = t228;

    // 0x180e1e6a8: xor rsi, rdi
    rsi = t229;

    // 0x180e1e6ab: imul rsi, rdx
    rsi = t230;

    // 0x180e1e6af: xor rsi, rax
    rsi = t231;

    // 0x180e1e6bc: xor rax, rsi
    rax = t232;

    // 0x180e1e6c9: add rcx, rax
    rcx = t233;

    // 0x180e1e6cc: mov edi, ecx
    rdi = t234;

    // 0x180e1e6d4: and edi, r10d
    rdi = t235;

    // 0x180e1e6d7: lea eax, [rcx + r13]
    rax = t236;

    // 0x180e1e6db: and eax, r10d
    rax = t237;

    // 0x180e1e6de: mov rdx, r13
    rdx = v5870;

    // 0x180e1e6e1: mov r9, r13
    r9 = v5870;

    // 0x180e1e6e8: mov r8, rcx
    r8 = v6289;

    // 0x180e1e6eb: shr r8, 0x18
    r8 = t238;

    // 0x180e1e6ef: mov ebx, r8d
    rbx = t239;

    // 0x180e1e6f2: and ebx, r10d
    rbx = t240;

    // 0x180e1e6f9: seta sil
    rsi = t241;

    // 0x180e1e6fd: add edx, esi
    rdx = t242;

    // 0x180e1e6ff: add r8d, edx
    r8 = t243;

    // 0x180e1e702: and r10d, r8d
    r10 = t244;

    // 0x180e1e705: shl r8, 0x18
    r8 = t245;

    // 0x180e1e709: or rax, r8
    rax = t246;

    // 0x180e1e710: shr rcx, 0x30
    rcx = t247;

    // 0x180e1e714: add ecx, r9d
    rcx = t248;

    // 0x180e1e71c: seta dil
    rdi = t249;

    // 0x180e1e729: sete r8b
    r8 = t250;

    // 0x180e1e72d: and r8d, esi
    r8 = t251;

    // 0x180e1e730: or r8d, edi
    r8 = t252;

    // 0x180e1e733: add r8d, ecx
    r8 = t253;

    // 0x180e1e740: and rax, rcx
    rax = t254;

    // 0x180e1e743: shl r8, 0x30
    r8 = t255;

    // 0x180e1e747: or rax, r8
    rax = t256;

    // 0x180e1e754: imul rsi, rax
    rsi = t257;

    // 0x180e1e762: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3838;

    // 0x180e1e782: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4931;

    // 0x180e1e78c: mov rax, qword ptr [rbp - 0x18]
    rax = v5496;

    // 0x180e1e790: add rsi, rax
    rsi = t258;

    // 0x180e1e793: imul rsi, r14
    rsi = t259;

    // 0x180e1e79e: sub rdx, rsi
    rdx = t260;

    // 0x180e1e7a1: imul rdx, r15
    rdx = t261;

    // 0x180e1e7a9: mov r8, qword ptr [rbp - 0x90]
    r8 = v4412;

    // 0x180e1e7c7: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3848;

    // 0x180e1e7ce: mov rax, r9
    rax = v6655;

    // 0x180e1e7d1: shr rax, 0x1f
    rax = t262;

    // 0x180e1e7da: mov esi, eax
    rsi = t263;

    // 0x180e1e7dc: and esi, edi
    rsi = t264;

    // 0x180e1e7e5: mov rdi, r8
    rdi = v6626;

    // 0x180e1e804: lea ebx, [rax + rcx]
    rbx = t265;

    // 0x180e1e809: mov eax, ebx
    rax = t265;

    // 0x180e1e80b: sub ebx, ecx
    rbx = t265;

    // 0x180e1e812: and eax, ecx
    rax = t266;

    // 0x180e1e817: mov eax, ebx
    rax = t265;

    // 0x180e1e819: and eax, ecx
    rax = t267;

    // 0x180e1e828: mov r8d, r9d
    r8 = t268;

    // 0x180e1e82b: and r8d, 0x7fffffff
    r8 = t269;

    // 0x180e1e832: imul r9, rax, 0x68552011
    r9 = t270;

    // 0x180e1e839: mov r10, r9
    r10 = v6823;

    // 0x180e1e83c: shl r10, 0x1f
    r10 = t271;

    // 0x180e1e840: imul rax, r8, 0x68552011
    rax = t272;

    // 0x180e1e84e: add r10, rax
    r10 = t273;

    // 0x180e1e851: imul rcx, r8, 0xe97c00c
    rcx = t274;

    // 0x180e1e858: mov r14, rcx
    r14 = v6859;

    // 0x180e1e85b: shl r14, 0x1f
    r14 = t275;

    // 0x180e1e85f: add r14, r10
    r14 = t276;

    // 0x180e1e86c: and r10, rax
    r10 = t277;

    // 0x180e1e86f: mov r15, r14
    r15 = v6872;

    // 0x180e1e872: and r15, rax
    r15 = t278;

    // 0x180e1e875: mov esi, r14d
    rsi = t279;

    // 0x180e1e878: and esi, r11d
    rsi = t280;

    // 0x180e1e87b: mov edi, r14d
    rdi = t281;

    // 0x180e1e87e: and edi, 0x3f928493
    rdi = t282;

    // 0x180e1e884: add edi, edi
    rdi = t283;

    // 0x180e1e886: lea r12d, [r14 + 0x7f928493]
    r12 = t284;

    // 0x180e1e88d: and r12d, r11d
    r12 = t285;

    // 0x180e1e890: neg edi
    rdi = t286;

    // 0x180e1e892: lea r13d, [r14 + rdi]
    r13 = t287;

    // 0x180e1e896: add r13d, 0x7f928493
    r13 = t288;

    // 0x180e1e89d: and r13d, r11d
    r13 = t289;

    // 0x180e1e8a0: mov rax, r15
    rax = v6891;

    // 0x180e1e8a3: shr rax, 0x1f
    rax = t290;

    // 0x180e1e8ae: shr r14, 0x1e
    r14 = t291;

    // 0x180e1e8b2: and r14d, 0x57e4ef3
    r14 = t292;

    // 0x180e1e8be: seta dil
    rdi = t293;

    // 0x180e1e8c5: mov esi, eax
    rsi = t294;

    // 0x180e1e8c7: adc esi, 0x2bf2779
    rsi = t295;

    // 0x180e1e8cd: mov eax, esi
    rax = t295;

    // 0x180e1e8cf: sub eax, r14d
    rax = t296;

    // 0x180e1e8d2: sub eax, edi
    rax = t297;

    // 0x180e1e8d4: mov r12d, eax
    r12 = t297;

    // 0x180e1e8d7: shl rax, 0x1f
    rax = t298;

    // 0x180e1e8db: or r13, rax
    r13 = t299;

    // 0x180e1e8de: and r12d, r11d
    r12 = t300;

    // 0x180e1e8e1: and esi, r11d
    rsi = t301;

    // 0x180e1e8e4: mov eax, r8d
    rax = t269;

    // 0x180e1e8e7: shl eax, 0x1f
    rax = t302;

    // 0x180e1e8ea: sub eax, r8d
    rax = t303;

    // 0x180e1e8ed: shr rcx, 0x1f
    rcx = t304;

    // 0x180e1e8f1: add ecx, eax
    rcx = t305;

    // 0x180e1e8f3: imul eax, ebx, 0xe97c00c
    rax = t306;

    // 0x180e1e8f9: add ecx, eax
    rcx = t307;

    // 0x180e1e8fb: shr r9, 0x1f
    r9 = t308;

    // 0x180e1e8ff: add r9d, ecx
    r9 = t309;

    // 0x180e1e90b: seta bl
    rbx = t310;

    // 0x180e1e913: seta cl
    rcx = t311;

    // 0x180e1e916: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3848;

    // 0x180e1e91d: shr r8, 0x3e
    r8 = t312;

    // 0x180e1e929: mov r10d, dword ptr [rbp - 0x50]
    r10 = t266;

    // 0x180e1e931: adc dl, r8b
    rdx = t313;

    // 0x180e1e93b: sbb dl, al
    rdx = t313;

    // 0x180e1e93d: movzx eax, dl
    rax = t314;

    // 0x180e1e940: imul eax, eax, 0x68552011
    rax = t315;

    // 0x180e1e946: add eax, r9d
    rax = t316;

    // 0x180e1e949: add ebx, eax
    rbx = t317;

    // 0x180e1e94b: add ecx, ebx
    rcx = t318;

    // 0x180e1e94d: add r14d, edi
    r14 = t319;

    // 0x180e1e950: sete al
    rax = t320;

    // 0x180e1e953: and dil, al
    rdi = t321;

    // 0x180e1e959: seta al
    rax = t322;

    // 0x180e1e95c: or al, dil
    rax = t323;

    // 0x180e1e965: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5280;

    // 0x180e1e969: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5338;

    // 0x180e1e973: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5655;

    // 0x180e1e97b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5835;

    // 0x180e1e983: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6017;

    // 0x180e1e991: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6079;

    // 0x180e1e99c: mov rdx, qword ptr [rbp - 8]
    rdx = v6190;

    // 0x180e1e9a7: lea edx, [rcx + rcx]
    rdx = t324;

    // 0x180e1e9aa: adc dl, cl
    rdx = t325;

    // 0x180e1e9b6: and r13, rcx
    r13 = t326;

    // 0x180e1e9b9: sub dl, al
    rdx = t327;

    // 0x180e1e9bb: inc dl
    rdx = t328;

    // 0x180e1e9bd: movzx eax, dl
    rax = t329;

    // 0x180e1e9c0: shl rax, 0x3e
    rax = t330;

    // 0x180e1e9c4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5496;

    // 0x180e1e9c8: add r13, rdx
    r13 = t331;

    // 0x180e1e9cb: add r13, rax
    r13 = t332;

    // 0x180e1e9ce: sub r13, qword ptr [rbp - 0x10]
    r13 = t333;

    // 0x180e1e9d2: sub r13, qword ptr [rbp - 0x30]
    r13 = t334;

    // 0x180e1e9d6: imul r13, qword ptr [rbp - 0x100]
    r13 = v7482;

    // 0x180e1e9e8: mov rax, qword ptr [rbp - 0x28]
    rax = v3838;

    // 0x180e1e9f6: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5282;

    // 0x180e1ea00: mov r8, rcx
    r8 = v7505;

    // 0x180e1ea14: add rsi, qword ptr [rbp - 0x128]
    rsi = t335;

    // 0x180e1ea28: mov rax, qword ptr [rbp - 0x78]
    rax = v3785;

    // 0x180e1ea2c: imul rsi, rax
    rsi = t336;

    // 0x180e1ea33: sub rcx, rsi
    rcx = t337;

    // 0x180e1ea40: add r11, rcx
    r11 = t338;

    // 0x180e1ea43: mov r9, qword ptr [rbp - 0xf0]
    r9 = v5676;

    // 0x180e1ea4a: imul r11, r9
    r11 = t339;

    // 0x180e1ea4e: sub rdi, rsi
    rdi = t340;

    // 0x180e1ea51: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4763;

    // 0x180e1ea58: add rcx, rdi
    rcx = t341;

    // 0x180e1ea5b: sub rcx, r11
    rcx = t342;

    // 0x180e1ea68: add r12, rcx
    r12 = t343;

    // 0x180e1ea6b: add rdi, qword ptr [rbp - 0x108]
    rdi = t344;

    // 0x180e1ea72: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4694;

    // 0x180e1ea7a: sub rdi, r11
    rdi = t345;

    // 0x180e1ea7d: sub rdi, r12
    rdi = v7651;

    // 0x180e1ea8a: add r8, rdi
    r8 = t346;

    // 0x180e1ea97: imul r15, rax
    r15 = t347;

    // 0x180e1eaa5: add rdi, r15
    rdi = t348;

    // 0x180e1eaa8: imul rdi, r9
    rdi = t349;

    // 0x180e1eaac: sub r15, rdi
    r15 = t350;

    // 0x180e1eab9: add r9, r15
    r9 = t351;

    // 0x180e1eabc: imul r9, qword ptr [rbp - 0x98]
    r9 = v7707;

    // 0x180e1eac4: sub r15, r9
    r15 = t352;

    // 0x180e1ead1: add r10, r15
    r10 = t353;

    // 0x180e1ead8: sub r15, r10
    r15 = v7719;

    // 0x180e1eae5: add rbx, r15
    rbx = t354;

    // 0x180e1eae8: mov rax, qword ptr [rbp - 0x70]
    rax = v5035;

    // 0x180e1eaf0: sub r15, rbx
    r15 = v7741;

    // 0x180e1eafd: add r14, r15
    r14 = t355;

    // 0x180e1eb00: mov r15, qword ptr [rbp - 0x88]
    r15 = v5200;

    // 0x180e1eb0f: or r15, rax
    r15 = v7759;

    // 0x180e1eb12: mov rax, rdx
    rax = v7456;

    // 0x180e1eb15: add rax, qword ptr [rbp - 0x90]
    rax = v7800;

    // 0x180e1eb1c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6580;

    // 0x180e1eb20: sub rax, rcx
    rax = t356;

    // 0x180e1eb23: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6611;

    // 0x180e1eb27: sub rax, rdx
    rax = t357;

    // 0x180e1eb2a: sub rax, r13
    rax = t358;

    // 0x180e1eb31: mov r15, rcx
    r15 = v7810;

    // 0x180e1eb34: add r15, qword ptr [rbp - 0x58]
    r15 = t359;

    // 0x180e1eb38: add r15, rdx
    r15 = t360;

    // 0x180e1eb3b: add r15, r13
    r15 = t361;

    // 0x180e1eb3e: add r15, rax
    r15 = v7860;

    // 0x180e1eb41: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5280;

    // 0x180e1eb4c: mov rax, qword ptr [rbp - 0xa8]
    rax = v5388;

    // 0x180e1eb53: mov r15, qword ptr [rbp - 0x110]
    r15 = v5401;

    // 0x180e1eb5a: sub r15, rax
    r15 = t362;

    // 0x180e1eb5d: imul r15, qword ptr [rbp - 0x20]
    r15 = t363;

    // 0x180e1eb62: add r15, rax
    r15 = t364;

    // 0x180e1eb6c: add rsi, qword ptr [rbp - 8]
    rsi = t365;

    // 0x180e1eb70: add rsi, r11
    rsi = t366;

    // 0x180e1eb73: add rsi, r12
    rsi = v7932;

    // 0x180e1eb80: add rax, rsi
    rax = t367;

    // 0x180e1eb83: add rax, r8
    rax = v7950;

    // 0x180e1eb8d: mov r12, rcx
    r12 = v7876;

    // 0x180e1eb90: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4150;

    // 0x180e1ebab: add rcx, qword ptr [rbp - 0x120]
    rcx = t368;

    // 0x180e1ebb2: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t369;

    // 0x180e1ebc1: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5282;

    // 0x180e1ebc8: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5359;

    // 0x180e1ebe2: add rax, rcx
    rax = t370;

    // 0x180e1ebf7: imul rax, qword ptr [rbp - 0x78]
    rax = t371;

    // 0x180e1ebfc: add rax, rsi
    rax = t372;

    // 0x180e1ebff: add rax, rdi
    rax = t373;

    // 0x180e1ec02: add rax, r9
    rax = t374;

    // 0x180e1ec05: add rax, r10
    rax = v8082;

    // 0x180e1ec08: add rax, rbx
    rax = v8090;

    // 0x180e1ec0b: add rax, r14
    rax = v8098;

    // 0x180e1ec18: add rcx, rax
    rcx = t375;

    // 0x180e1ec1b: add rcx, qword ptr [rbp - 0xc0]
    rcx = t376;

    // 0x180e1ec29: pop rbp
    rbp = v2057;

    // 0x1804053a1: mov rsp, r12
    rsp = v7977;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7345;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7358;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7371;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7384;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7397;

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
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7868;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7905;

    // 0x1804053b1: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t377;
    *(uint8_t*)0x7fff001fee4e = t378;
    *(uint8_t*)0x7fff001fee4d = t379;
    *(uint8_t*)0x7fff001fee4c = t380;
    *(uint8_t*)0x7fff001fee4b = t381;
    *(uint8_t*)0x7fff001fee4a = t382;
    *(uint8_t*)0x7fff001fee49 = t383;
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
    *(uint8_t*)0x7fff001fee7f = t384;
    *(uint8_t*)0x7fff001fee7e = t385;
    *(uint8_t*)0x7fff001fee7d = t386;
    *(uint8_t*)0x7fff001fee7c = t387;
    *(uint8_t*)0x7fff001fee7b = t388;
    *(uint8_t*)0x7fff001fee7a = t389;
    *(uint8_t*)0x7fff001fee79 = t390;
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
    *(uint8_t*)0x7fff001fee27 = t391;
    *(uint8_t*)0x7fff001fee26 = t392;
    *(uint8_t*)0x7fff001fee25 = t393;
    *(uint8_t*)0x7fff001fee24 = t394;
    *(uint8_t*)0x7fff001fee23 = t395;
    *(uint8_t*)0x7fff001fee22 = t396;
    *(uint8_t*)0x7fff001fee21 = t397;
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
    *(uint8_t*)0x7fff001feebf = t398;
    *(uint8_t*)0x7fff001feebe = t399;
    *(uint8_t*)0x7fff001feebd = t400;
    *(uint8_t*)0x7fff001feebc = t401;
    *(uint8_t*)0x7fff001feebb = t402;
    *(uint8_t*)0x7fff001feeba = t403;
    *(uint8_t*)0x7fff001feeb9 = t404;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t405;
    *(uint8_t*)0x7fff001feec6 = t406;
    *(uint8_t*)0x7fff001feec5 = t407;
    *(uint8_t*)0x7fff001feec4 = t408;
    *(uint8_t*)0x7fff001feec3 = t409;
    *(uint8_t*)0x7fff001feec2 = t410;
    *(uint8_t*)0x7fff001feec1 = t411;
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
    *(uint8_t*)0x7fff001feee7 = t412;
    *(uint8_t*)0x7fff001feee6 = t413;
    *(uint8_t*)0x7fff001feee5 = t414;
    *(uint8_t*)0x7fff001feee4 = t415;
    *(uint8_t*)0x7fff001feee3 = t416;
    *(uint8_t*)0x7fff001feee2 = t417;
    *(uint8_t*)0x7fff001feee1 = t418;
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
    *(uint8_t*)0x7fff001feeff = t419;
    *(uint8_t*)0x7fff001feefe = t420;
    *(uint8_t*)0x7fff001feefd = t421;
    *(uint8_t*)0x7fff001feefc = t422;
    *(uint8_t*)0x7fff001feefb = t423;
    *(uint8_t*)0x7fff001feefa = t424;
    *(uint8_t*)0x7fff001feef9 = t425;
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
    *(uint8_t*)0x7fff001fef0f = t426;
    *(uint8_t*)0x7fff001fef0e = t427;
    *(uint8_t*)0x7fff001fef0d = t428;
    *(uint8_t*)0x7fff001fef0c = t429;
    *(uint8_t*)0x7fff001fef0b = t430;
    *(uint8_t*)0x7fff001fef0a = t431;
    *(uint8_t*)0x7fff001fef09 = t432;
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
    *(uint8_t*)0x7fff001fef37 = t433;
    *(uint8_t*)0x7fff001fef36 = t434;
    *(uint8_t*)0x7fff001fef35 = t435;
    *(uint8_t*)0x7fff001fef34 = t436;
    *(uint8_t*)0x7fff001fef33 = t437;
    *(uint8_t*)0x7fff001fef32 = t438;
    *(uint8_t*)0x7fff001fef31 = t439;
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
    *(uint8_t*)0x7fff001fef67 = t440;
    *(uint8_t*)0x7fff001fef66 = t441;
    *(uint8_t*)0x7fff001fef65 = t442;
    *(uint8_t*)0x7fff001fef64 = t443;
    *(uint8_t*)0x7fff001fef63 = t444;
    *(uint8_t*)0x7fff001fef62 = t445;
    *(uint8_t*)0x7fff001fef61 = t446;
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
    *(uint8_t*)0x7fff001fef7f = t447;
    *(uint8_t*)0x7fff001fef7e = t448;
    *(uint8_t*)0x7fff001fef7d = t449;
    *(uint8_t*)0x7fff001fef7c = t450;
    *(uint8_t*)0x7fff001fef7b = t451;
    *(uint8_t*)0x7fff001fef7a = t452;
    *(uint8_t*)0x7fff001fef79 = t453;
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
    *(uint8_t*)0x7fff001fefbf = t454;
    *(uint8_t*)0x7fff001fefbe = t455;
    *(uint8_t*)0x7fff001fefbd = t456;
    *(uint8_t*)0x7fff001fefbc = t457;
    *(uint8_t*)0x7fff001fefbb = t458;
    *(uint8_t*)0x7fff001fefba = t459;
    *(uint8_t*)0x7fff001fefb9 = t460;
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

    // 0x1803ee5b3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18016d0bc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18016d0cd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e1db8d: push rbp
    *(uint8_t*)0x7fff001fee37 = t454;
    *(uint8_t*)0x7fff001fee36 = t455;
    *(uint8_t*)0x7fff001fee35 = t456;
    *(uint8_t*)0x7fff001fee34 = t457;
    *(uint8_t*)0x7fff001fee33 = t458;
    *(uint8_t*)0x7fff001fee32 = t459;
    *(uint8_t*)0x7fff001fee31 = t460;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e1dbbc: cmp r14, rax
    *(bytes<0>*)<sym> = 0xebe3a3bca5283974;

    // 0x180e1dbc5: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2815;

    // 0x180e1dbe0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x180e1dbfb: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2880;

    // 0x180e1dc26: lea r10d, [rsi + rax]
    *(bytes<0>*)<sym> = t461;

    // 0x180e1dc2a: and r10d, edx
    *(bytes<0>*)<sym> = t462;

    // 0x180e1dc33: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t463;
    *(uint8_t*)0x7fff001fedd6 = t464;
    *(uint8_t*)0x7fff001fedd5 = t465;
    *(uint8_t*)0x7fff001fedd4 = t466;
    *(uint8_t*)0x7fff001fedd3 = t467;
    *(uint8_t*)0x7fff001fedd2 = t468;
    *(uint8_t*)0x7fff001fedd1 = t469;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x180e1dc49: cmp ebx, r10d
    *(bytes<0>*)<sym> = t470;

    // 0x180e1dc50: add ecx, esi
    *(bytes<0>*)<sym> = t471;

    // 0x180e1dc52: add r8d, ecx
    *(bytes<0>*)<sym> = t472;

    // 0x180e1dc6a: add eax, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x180e1dc6d: and ebx, edx
    *(bytes<0>*)<sym> = t474;

    // 0x180e1dc72: cmp edi, ebx
    *(bytes<0>*)<sym> = t475;

    // 0x180e1dc7a: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t476;

    // 0x180e1dc84: and edi, esi
    *(bytes<0>*)<sym> = t477;

    // 0x180e1dc86: or edi, r8d
    *(bytes<0>*)<sym> = t478;

    // 0x180e1dc89: add edi, eax
    *(bytes<0>*)<sym> = t479;

    // 0x180e1dde8: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t480;
    *(uint8_t*)0x7fff001fed0e = t481;
    *(uint8_t*)0x7fff001fed0d = t482;
    *(uint8_t*)0x7fff001fed0c = t483;
    *(uint8_t*)0x7fff001fed0b = t484;
    *(uint8_t*)0x7fff001fed0a = t485;
    *(uint8_t*)0x7fff001fed09 = t486;
    *(uint64_t*)0x7fff001fed08 = v3510;

    // 0x180e1de3e: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t487;
    *(uint8_t*)0x7fff001fede6 = t488;
    *(uint8_t*)0x7fff001fede5 = t489;
    *(uint8_t*)0x7fff001fede4 = t490;
    *(uint8_t*)0x7fff001fede3 = t491;
    *(uint8_t*)0x7fff001fede2 = t492;
    *(uint8_t*)0x7fff001fede1 = t493;
    *(uint64_t*)0x7fff001fede0 = v3151;

    // 0x180e1dec1: cmp r10, rax
    *(bytes<0>*)<sym> = t494;

    // 0x180e1decc: movzx eax, sil
    *(bytes<0>*)<sym> = t495;
    *(bytes<0>*)<sym> = t496;

    // 0x180e1ded0: and ecx, eax
    *(bytes<0>*)<sym> = t497;

    // 0x180e1ded2: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t498;
    *(uint8_t*)0x7fff001fedbe = t499;
    *(uint8_t*)0x7fff001fedbd = t500;
    *(uint8_t*)0x7fff001fedbc = t501;
    *(uint8_t*)0x7fff001fedbb = t502;
    *(uint8_t*)0x7fff001fedba = t503;
    *(uint8_t*)0x7fff001fedb9 = t504;
    *(uint64_t*)0x7fff001fedb8 = v3785;

    // 0x180e1dee4: cmp r14, rax
    *(bytes<0>*)<sym> = 0x726a9d8c2a89cba1;

    // 0x180e1def7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x726a9d8c2a89cba2;

    // 0x180e1df73: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t505;
    *(uint8_t*)0x7fff001fedee = t506;
    *(uint8_t*)0x7fff001feded = t507;
    *(uint8_t*)0x7fff001fedec = t508;
    *(uint8_t*)0x7fff001fedeb = t509;
    *(uint8_t*)0x7fff001fedea = t510;
    *(uint8_t*)0x7fff001fede9 = t511;
    *(uint64_t*)0x7fff001fede8 = v3957;

    // 0x180e1dfb6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t512;
    *(uint8_t*)0x7fff001fedde = t513;
    *(uint8_t*)0x7fff001feddd = t514;
    *(uint8_t*)0x7fff001feddc = t515;
    *(uint8_t*)0x7fff001feddb = t516;
    *(uint8_t*)0x7fff001fedda = t517;
    *(uint8_t*)0x7fff001fedd9 = t518;
    *(uint64_t*)0x7fff001fedd8 = v4037;

    // 0x180e1dfca: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t519;
    *(uint8_t*)0x7fff001fed96 = t520;
    *(uint8_t*)0x7fff001fed95 = t521;
    *(uint8_t*)0x7fff001fed94 = t522;
    *(uint8_t*)0x7fff001fed93 = t523;
    *(uint8_t*)0x7fff001fed92 = t524;
    *(uint8_t*)0x7fff001fed91 = t525;
    *(uint64_t*)0x7fff001fed90 = v3848;

    // 0x180e1e000: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t526;
    *(uint8_t*)0x7fff001fedf6 = t527;
    *(uint8_t*)0x7fff001fedf5 = t528;
    *(uint8_t*)0x7fff001fedf4 = t529;
    *(uint8_t*)0x7fff001fedf3 = t530;
    *(uint8_t*)0x7fff001fedf2 = t531;
    *(uint8_t*)0x7fff001fedf1 = t532;
    *(uint64_t*)0x7fff001fedf0 = v4130;

    // 0x180e1e009: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4150;

    // 0x180e1e032: and ecx, eax
    *(bytes<0>*)<sym> = t533;

    // 0x180e1e037: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t534;
    *(uint8_t*)0x7fff001fed6e = t535;
    *(uint8_t*)0x7fff001fed6d = t536;
    *(uint8_t*)0x7fff001fed6c = t537;
    *(uint8_t*)0x7fff001fed6b = t538;
    *(uint8_t*)0x7fff001fed6a = t539;
    *(uint8_t*)0x7fff001fed69 = t540;
    *(uint64_t*)0x7fff001fed68 = v4203;

    // 0x180e1e06d: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t541;
    *(uint8_t*)0x7fff001fed16 = t542;
    *(uint8_t*)0x7fff001fed15 = t543;
    *(uint8_t*)0x7fff001fed14 = t544;
    *(uint8_t*)0x7fff001fed13 = t545;
    *(uint8_t*)0x7fff001fed12 = t546;
    *(uint8_t*)0x7fff001fed11 = t547;
    *(uint64_t*)0x7fff001fed10 = v4274;

    // 0x180e1e09d: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0xe5;
    *(uint8_t*)0x7fff001fee0e = 0x32;
    *(uint8_t*)0x7fff001fee0d = 0xce;
    *(uint8_t*)0x7fff001fee0c = 0xa9;
    *(uint8_t*)0x7fff001fee0b = 0xf1;
    *(uint8_t*)0x7fff001fee0a = 0x7a;
    *(uint8_t*)0x7fff001fee09 = 0xe7;
    *(uint64_t*)0x7fff001fee08 = v3838;

    // 0x180e1e0a1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x60a0220af272c9a8;

    // 0x180e1e167: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4566;

    // 0x180e1e18f: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4412;

    // 0x180e1e1c7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x35db3f8923f66e14;

    // 0x180e1e1da: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4694;

    // 0x180e1e20d: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x78;
    *(uint8_t*)0x7fff001fed1e = 0x3b;
    *(uint8_t*)0x7fff001fed1d = 0x7b;
    *(uint8_t*)0x7fff001fed1c = 0xaa;
    *(uint8_t*)0x7fff001fed1b = 0x94;
    *(uint8_t*)0x7fff001fed1a = 0xb7;
    *(uint8_t*)0x7fff001fed19 = 0x91;
    *(uint64_t*)0x7fff001fed18 = v4763;

    // 0x180e1e300: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5035;

    // 0x180e1e31f: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4931;

    // 0x180e1e351: cmp r12, rax
    *(bytes<0>*)<sym> = 0x704d0ecd9318c662;

    // 0x180e1e390: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0xed;
    *(uint8_t*)0x7fff001fed2e = 0xd4;
    *(uint8_t*)0x7fff001fed2d = 0x8a;
    *(uint8_t*)0x7fff001fed2c = 0xbb;
    *(uint8_t*)0x7fff001fed2b = 0x10;
    *(uint8_t*)0x7fff001fed2a = 0x2c;
    *(uint8_t*)0x7fff001fed29 = 0x5b;
    *(uint64_t*)0x7fff001fed28 = v5218;

    // 0x180e1e3ba: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x59;
    *(uint8_t*)0x7fff001fed7e = 0x7c;
    *(uint8_t*)0x7fff001fed7d = 0xc0;
    *(uint8_t*)0x7fff001fed7c = 0x74;
    *(uint8_t*)0x7fff001fed7b = 0x65;
    *(uint8_t*)0x7fff001fed7a = 0x4e;
    *(uint8_t*)0x7fff001fed79 = 0x40;
    *(uint64_t*)0x7fff001fed78 = v5282;

    // 0x180e1e3db: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5200;

    // 0x180e1e3e5: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t548;
    *(uint8_t*)0x7fff001fed76 = t549;
    *(uint8_t*)0x7fff001fed75 = t550;
    *(uint8_t*)0x7fff001fed74 = t551;
    *(uint8_t*)0x7fff001fed73 = t552;
    *(uint8_t*)0x7fff001fed72 = t553;
    *(uint8_t*)0x7fff001fed71 = t554;
    *(uint64_t*)0x7fff001fed70 = v5338;

    // 0x180e1e3f4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x7f;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xb6;
    *(uint64_t*)0x7fff001fed80 = v5359;

    // 0x180e1e3fb: mov r14d, dword ptr [rdx + 0xa0]
    *(bytes<0>*)<sym> = t555;

    // 0x180e1e409: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t556;
    *(uint8_t*)0x7fff001fedfe = t557;
    *(uint8_t*)0x7fff001fedfd = t558;
    *(uint8_t*)0x7fff001fedfc = t559;
    *(uint8_t*)0x7fff001fedfb = t560;
    *(uint8_t*)0x7fff001fedfa = t561;
    *(uint8_t*)0x7fff001fedf9 = t562;
    *(uint64_t*)0x7fff001fedf8 = v5375;

    // 0x180e1e414: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t563;
    *(uint8_t*)0x7fff001fed8e = t564;
    *(uint8_t*)0x7fff001fed8d = t565;
    *(uint8_t*)0x7fff001fed8c = t566;
    *(uint8_t*)0x7fff001fed8b = t567;
    *(uint8_t*)0x7fff001fed8a = t568;
    *(uint8_t*)0x7fff001fed89 = t569;
    *(uint64_t*)0x7fff001fed88 = v5388;

    // 0x180e1e422: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5401;

    // 0x180e1e429: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v5280;

    // 0x180e1e497: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x82;
    *(uint8_t*)0x7fff001fee1e = 0x6f;
    *(uint8_t*)0x7fff001fee1d = 0x3c;
    *(uint8_t*)0x7fff001fee1c = 0xa8;
    *(uint8_t*)0x7fff001fee1b = 0x48;
    *(uint8_t*)0x7fff001fee1a = 0x91;
    *(uint8_t*)0x7fff001fee19 = 0x53;
    *(uint64_t*)0x7fff001fee18 = v5496;

    // 0x180e1e4bb: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v5558;

    // 0x180e1e4e1: movzx edi, dil
    *(bytes<0>*)<sym> = t570;
    *(bytes<0>*)<sym> = t571;

    // 0x180e1e4ef: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t572;
    *(uint8_t*)0x7fff001fee16 = t573;
    *(uint8_t*)0x7fff001fee15 = t574;
    *(uint8_t*)0x7fff001fee14 = t575;
    *(uint8_t*)0x7fff001fee13 = t576;
    *(uint8_t*)0x7fff001fee12 = t577;
    *(uint8_t*)0x7fff001fee11 = t578;
    *(uint64_t*)0x7fff001fee10 = v5633;

    // 0x180e1e4fa: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t579;
    *(uint8_t*)0x7fff001fedee = t580;
    *(uint8_t*)0x7fff001feded = t581;
    *(uint8_t*)0x7fff001fedec = t582;
    *(uint8_t*)0x7fff001fedeb = t583;
    *(uint8_t*)0x7fff001fedea = t584;
    *(uint8_t*)0x7fff001fede9 = t585;
    *(uint64_t*)0x7fff001fede8 = v5655;

    // 0x180e1e528: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5698;

    // 0x180e1e54e: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x7d;
    *(uint8_t*)0x7fff001fedde = 0x90;
    *(uint8_t*)0x7fff001feddd = 0xc3;
    *(uint8_t*)0x7fff001feddc = 0x57;
    *(uint8_t*)0x7fff001feddb = 0xb7;
    *(uint8_t*)0x7fff001fedda = 0x6e;
    *(uint8_t*)0x7fff001fedd9 = 0xac;
    *(uint64_t*)0x7fff001fedd8 = v5770;

    // 0x180e1e571: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t586;
    *(uint8_t*)0x7fff001fedf6 = t587;
    *(uint8_t*)0x7fff001fedf5 = t588;
    *(uint8_t*)0x7fff001fedf4 = t589;
    *(uint8_t*)0x7fff001fedf3 = t590;
    *(uint8_t*)0x7fff001fedf2 = t591;
    *(uint8_t*)0x7fff001fedf1 = t592;
    *(uint64_t*)0x7fff001fedf0 = v5835;

    // 0x180e1e5e4: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t593;
    *(uint8_t*)0x7fff001fed3e = t594;
    *(uint8_t*)0x7fff001fed3d = t595;
    *(uint8_t*)0x7fff001fed3c = t596;
    *(uint8_t*)0x7fff001fed3b = t597;
    *(uint8_t*)0x7fff001fed3a = t598;
    *(uint8_t*)0x7fff001fed39 = t599;
    *(uint64_t*)0x7fff001fed38 = v6017;

    // 0x180e1e621: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t600;
    *(uint8_t*)0x7fff001fedfe = t601;
    *(uint8_t*)0x7fff001fedfd = t602;
    *(uint8_t*)0x7fff001fedfc = t603;
    *(uint8_t*)0x7fff001fedfb = t604;
    *(uint8_t*)0x7fff001fedfa = t605;
    *(uint8_t*)0x7fff001fedf9 = t606;
    *(uint64_t*)0x7fff001fedf8 = v6079;

    // 0x180e1e63a: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t607;
    *(uint8_t*)0x7fff001fed46 = t608;
    *(uint8_t*)0x7fff001fed45 = t609;
    *(uint8_t*)0x7fff001fed44 = t610;
    *(uint8_t*)0x7fff001fed43 = t611;
    *(uint8_t*)0x7fff001fed42 = t612;
    *(uint8_t*)0x7fff001fed41 = t613;
    *(uint64_t*)0x7fff001fed40 = v5676;

    // 0x180e1e678: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = t614;
    *(uint8_t*)0x7fff001fee2e = t615;
    *(uint8_t*)0x7fff001fee2d = t616;
    *(uint8_t*)0x7fff001fee2c = t617;
    *(uint8_t*)0x7fff001fee2b = t618;
    *(uint8_t*)0x7fff001fee2a = t619;
    *(uint8_t*)0x7fff001fee29 = t620;
    *(uint64_t*)0x7fff001fee28 = v6190;

    // 0x180e1e6cc: mov edi, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x180e1e6d4: and edi, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x180e1e6d7: lea eax, [rcx + r13]
    *(bytes<0>*)<sym> = t623;

    // 0x180e1e6db: and eax, r10d
    *(bytes<0>*)<sym> = t624;

    // 0x180e1e6ef: mov ebx, r8d
    *(bytes<0>*)<sym> = t625;

    // 0x180e1e6f2: and ebx, r10d
    *(bytes<0>*)<sym> = t626;

    // 0x180e1e6f7: cmp edi, eax
    *(bytes<0>*)<sym> = t627;

    // 0x180e1e6fd: add edx, esi
    *(bytes<0>*)<sym> = t628;

    // 0x180e1e6ff: add r8d, edx
    *(bytes<0>*)<sym> = t629;

    // 0x180e1e702: and r10d, r8d
    *(bytes<0>*)<sym> = t630;

    // 0x180e1e714: add ecx, r9d
    *(bytes<0>*)<sym> = t631;

    // 0x180e1e719: cmp ebx, r10d
    *(bytes<0>*)<sym> = t632;

    // 0x180e1e723: test edx, 0xffffff
    *(bytes<0>*)<sym> = t633;

    // 0x180e1e72d: and r8d, esi
    *(bytes<0>*)<sym> = t634;

    // 0x180e1e730: or r8d, edi
    *(bytes<0>*)<sym> = t635;

    // 0x180e1e733: add r8d, ecx
    *(bytes<0>*)<sym> = t636;

    // 0x180e1e797: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t637;
    *(uint8_t*)0x7fff001fee26 = t638;
    *(uint8_t*)0x7fff001fee25 = t639;
    *(uint8_t*)0x7fff001fee24 = t640;
    *(uint8_t*)0x7fff001fee23 = t641;
    *(uint8_t*)0x7fff001fee22 = t642;
    *(uint8_t*)0x7fff001fee21 = t643;
    *(uint64_t*)0x7fff001fee20 = v6580;

    // 0x180e1e7a5: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t644;
    *(uint8_t*)0x7fff001fee06 = t645;
    *(uint8_t*)0x7fff001fee05 = t646;
    *(uint8_t*)0x7fff001fee04 = t647;
    *(uint8_t*)0x7fff001fee03 = t648;
    *(uint8_t*)0x7fff001fee02 = t649;
    *(uint8_t*)0x7fff001fee01 = t650;
    *(uint64_t*)0x7fff001fee00 = v6611;

    // 0x180e1e7da: mov esi, eax
    *(bytes<0>*)<sym> = t651;

    // 0x180e1e7dc: and esi, edi
    *(bytes<0>*)<sym> = t652;

    // 0x180e1e7de: mov dword ptr [rbp - 0x60], esi
    *(uint8_t*)0x7fff001fedd3 = t653;
    *(uint8_t*)0x7fff001fedd2 = t654;
    *(uint8_t*)0x7fff001fedd1 = t655;
    *(uint32_t*)0x7fff001fedd0 = v6671;

    // 0x180e1e7f4: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e1e804: lea ebx, [rax + rcx]
    *(bytes<0>*)<sym> = t651;

    // 0x180e1e812: and eax, ecx
    *(bytes<0>*)<sym> = t656;

    // 0x180e1e814: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = t657;
    *(uint8_t*)0x7fff001fede2 = t658;
    *(uint8_t*)0x7fff001fede1 = t659;
    *(uint32_t*)0x7fff001fede0 = v6774;

    // 0x180e1e819: and eax, ecx
    *(bytes<0>*)<sym> = t656;

    // 0x180e1e81b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t660;
    *(uint8_t*)0x7fff001fed4e = t661;
    *(uint8_t*)0x7fff001fed4d = t662;
    *(uint8_t*)0x7fff001fed4c = t663;
    *(uint8_t*)0x7fff001fed4b = t664;
    *(uint8_t*)0x7fff001fed4a = t665;
    *(uint8_t*)0x7fff001fed49 = t666;
    *(uint64_t*)0x7fff001fed48 = v6792;

    // 0x180e1e828: mov r8d, r9d
    *(bytes<0>*)<sym> = t667;

    // 0x180e1e82b: and r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t668;

    // 0x180e1e847: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t669;
    *(uint8_t*)0x7fff001fed5e = t670;
    *(uint8_t*)0x7fff001fed5d = t671;
    *(uint8_t*)0x7fff001fed5c = t672;
    *(uint8_t*)0x7fff001fed5b = t673;
    *(uint8_t*)0x7fff001fed5a = t674;
    *(uint8_t*)0x7fff001fed59 = t675;
    *(uint64_t*)0x7fff001fed58 = v6836;

    // 0x180e1e875: mov esi, r14d
    *(bytes<0>*)<sym> = t676;

    // 0x180e1e878: and esi, r11d
    *(bytes<0>*)<sym> = t677;

    // 0x180e1e87b: mov edi, r14d
    *(bytes<0>*)<sym> = t676;

    // 0x180e1e87e: and edi, 0x3f928493
    *(bytes<0>*)<sym> = t678;

    // 0x180e1e884: add edi, edi
    *(bytes<0>*)<sym> = t679;

    // 0x180e1e886: lea r12d, [r14 + 0x7f928493]
    *(bytes<0>*)<sym> = t680;

    // 0x180e1e88d: and r12d, r11d
    *(bytes<0>*)<sym> = t681;

    // 0x180e1e890: neg edi
    *(bytes<0>*)<sym> = t682;

    // 0x180e1e892: lea r13d, [r14 + rdi]
    *(bytes<0>*)<sym> = t683;

    // 0x180e1e896: add r13d, 0x7f928493
    *(bytes<0>*)<sym> = t684;

    // 0x180e1e89d: and r13d, r11d
    *(bytes<0>*)<sym> = t685;

    // 0x180e1e8a7: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t686;
    *(uint8_t*)0x7fff001fed56 = t687;
    *(uint8_t*)0x7fff001fed55 = t688;
    *(uint8_t*)0x7fff001fed54 = t689;
    *(uint8_t*)0x7fff001fed53 = t690;
    *(uint8_t*)0x7fff001fed52 = t691;
    *(uint8_t*)0x7fff001fed51 = t692;
    *(uint64_t*)0x7fff001fed50 = v6971;

    // 0x180e1e8b2: and r14d, 0x57e4ef3
    *(bytes<0>*)<sym> = t693;

    // 0x180e1e8bb: cmp r13d, r12d
    *(bytes<0>*)<sym> = t694;

    // 0x180e1e8c2: cmp r12d, esi
    *(bytes<0>*)<sym> = t695;

    // 0x180e1e8c5: mov esi, eax
    *(bytes<0>*)<sym> = t696;

    // 0x180e1e8c7: adc esi, 0x2bf2779
    *(bytes<0>*)<sym> = t697;

    // 0x180e1e8cf: sub eax, r14d
    *(bytes<0>*)<sym> = t698;

    // 0x180e1e8d2: sub eax, edi
    *(bytes<0>*)<sym> = t699;

    // 0x180e1e8de: and r12d, r11d
    *(bytes<0>*)<sym> = t700;

    // 0x180e1e8e1: and esi, r11d
    *(bytes<0>*)<sym> = t701;

    // 0x180e1e8e7: shl eax, 0x1f
    *(bytes<0>*)<sym> = t702;

    // 0x180e1e8ea: sub eax, r8d
    *(bytes<0>*)<sym> = t703;

    // 0x180e1e8f1: add ecx, eax
    *(bytes<0>*)<sym> = t704;

    // 0x180e1e8f3: imul eax, ebx, 0xe97c00c
    *(bytes<0>*)<sym> = t705;

    // 0x180e1e8f9: add ecx, eax
    *(bytes<0>*)<sym> = t706;

    // 0x180e1e8ff: add r9d, ecx
    *(bytes<0>*)<sym> = t707;

    // 0x180e1e904: cmp qword ptr [rbp - 0xd8], r10
    *(bytes<0>*)<sym> = t708;

    // 0x180e1e910: cmp r10, r15
    *(bytes<0>*)<sym> = t709;

    // 0x180e1e92d: cmp r10d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e1e934: cmp r10d, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e1e93d: movzx eax, dl
    *(bytes<0>*)<sym> = t710;
    *(bytes<0>*)<sym> = t711;

    // 0x180e1e940: imul eax, eax, 0x68552011
    *(bytes<0>*)<sym> = t712;

    // 0x180e1e946: add eax, r9d
    *(bytes<0>*)<sym> = t713;

    // 0x180e1e949: add ebx, eax
    *(bytes<0>*)<sym> = t714;

    // 0x180e1e94b: add ecx, ebx
    *(bytes<0>*)<sym> = t715;

    // 0x180e1e94d: add r14d, edi
    *(bytes<0>*)<sym> = t716;

    // 0x180e1e956: cmp r12d, esi
    *(bytes<0>*)<sym> = t717;

    // 0x180e1e95f: cmp esi, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t718;

    // 0x180e1e970: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001fee47 = t719;
    *(uint8_t*)0x7fff001fee46 = t720;
    *(uint8_t*)0x7fff001fee45 = t721;
    *(uint8_t*)0x7fff001fee44 = t722;
    *(uint8_t*)0x7fff001fee43 = t723;
    *(uint8_t*)0x7fff001fee42 = t724;
    *(uint8_t*)0x7fff001fee41 = t725;
    *(uint64_t*)0x7fff001fee40 = v7332;

    // 0x180e1e977: mov qword ptr [rsi + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t726;
    *(uint8_t*)0x7fff001fee7e = t727;
    *(uint8_t*)0x7fff001fee7d = t728;
    *(uint8_t*)0x7fff001fee7c = t729;
    *(uint8_t*)0x7fff001fee7b = t730;
    *(uint8_t*)0x7fff001fee7a = t731;
    *(uint8_t*)0x7fff001fee79 = t732;
    *(uint64_t*)0x7fff001fee78 = v7345;

    // 0x180e1e97f: mov qword ptr [rsi + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t733;
    *(uint8_t*)0x7fff001feebe = t734;
    *(uint8_t*)0x7fff001feebd = t735;
    *(uint8_t*)0x7fff001feebc = t736;
    *(uint8_t*)0x7fff001feebb = t737;
    *(uint8_t*)0x7fff001feeba = t738;
    *(uint8_t*)0x7fff001feeb9 = t739;
    *(uint64_t*)0x7fff001feeb8 = v7358;

    // 0x180e1e98a: mov qword ptr [rsi + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t740;
    *(uint8_t*)0x7fff001feec6 = t741;
    *(uint8_t*)0x7fff001feec5 = t742;
    *(uint8_t*)0x7fff001feec4 = t743;
    *(uint8_t*)0x7fff001feec3 = t744;
    *(uint8_t*)0x7fff001feec2 = t745;
    *(uint8_t*)0x7fff001feec1 = t746;
    *(uint64_t*)0x7fff001feec0 = v7371;

    // 0x180e1e995: mov qword ptr [rsi + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t747;
    *(uint8_t*)0x7fff001fef0e = t748;
    *(uint8_t*)0x7fff001fef0d = t749;
    *(uint8_t*)0x7fff001fef0c = t750;
    *(uint8_t*)0x7fff001fef0b = t751;
    *(uint8_t*)0x7fff001fef0a = t752;
    *(uint8_t*)0x7fff001fef09 = t753;
    *(uint64_t*)0x7fff001fef08 = v7384;

    // 0x180e1e9a0: mov qword ptr [rsi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t754;
    *(uint8_t*)0x7fff001fef36 = t755;
    *(uint8_t*)0x7fff001fef35 = t756;
    *(uint8_t*)0x7fff001fef34 = t757;
    *(uint8_t*)0x7fff001fef33 = t758;
    *(uint8_t*)0x7fff001fef32 = t759;
    *(uint8_t*)0x7fff001fef31 = t760;
    *(uint64_t*)0x7fff001fef30 = v7397;

    // 0x180e1e9a7: lea edx, [rcx + rcx]
    *(bytes<0>*)<sym> = t761;

    // 0x180e1e9bd: movzx eax, dl
    *(bytes<0>*)<sym> = t762;
    *(bytes<0>*)<sym> = t763;

    // 0x180e1ea03: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x61;
    *(uint8_t*)0x7fff001fee2e = 0x29;
    *(uint8_t*)0x7fff001fee2d = 0xca;
    *(uint8_t*)0x7fff001fee2c = 0x71;
    *(uint8_t*)0x7fff001fee2b = 0xae;
    *(uint8_t*)0x7fff001fee2a = 0x91;
    *(uint8_t*)0x7fff001fee29 = 0xdd;
    *(uint64_t*)0x7fff001fee28 = v7505;

    // 0x180e1eb45: mov qword ptr [rcx + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t764;
    *(uint8_t*)0x7fff001fefb6 = t765;
    *(uint8_t*)0x7fff001fefb5 = t766;
    *(uint8_t*)0x7fff001fefb4 = t767;
    *(uint8_t*)0x7fff001fefb3 = t768;
    *(uint8_t*)0x7fff001fefb2 = t769;
    *(uint8_t*)0x7fff001fefb1 = t770;
    *(uint64_t*)0x7fff001fefb0 = v7868;

    // 0x180e1eb65: mov qword ptr [rcx + 0x190], r15
    *(uint8_t*)0x7fff001fefd7 = t771;
    *(uint8_t*)0x7fff001fefd6 = t772;
    *(uint8_t*)0x7fff001fefd5 = t773;
    *(uint8_t*)0x7fff001fefd4 = t774;
    *(uint8_t*)0x7fff001fefd3 = t775;
    *(uint8_t*)0x7fff001fefd2 = t776;
    *(uint8_t*)0x7fff001fefd1 = t777;
    *(uint64_t*)0x7fff001fefd0 = v7905;

    // 0x180e1eb86: mov qword ptr [rcx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t778;
    *(uint8_t*)0x7fff001fefde = t779;
    *(uint8_t*)0x7fff001fefdd = t780;
    *(uint8_t*)0x7fff001fefdc = t781;
    *(uint8_t*)0x7fff001fefdb = t782;
    *(uint8_t*)0x7fff001fefda = t783;
    *(uint8_t*)0x7fff001fefd9 = t784;
    *(uint64_t*)0x7fff001fefd8 = v7958;

    // 0x180e1ebe5: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t785;
    *(uint8_t*)0x7fff001fefe6 = t786;
    *(uint8_t*)0x7fff001fefe5 = t787;
    *(uint8_t*)0x7fff001fefe4 = t788;
    *(uint8_t*)0x7fff001fefe3 = t789;
    *(uint8_t*)0x7fff001fefe2 = t790;
    *(uint8_t*)0x7fff001fefe1 = t791;
    *(uint64_t*)0x7fff001fefe0 = v8041;

    // 0x1804053a4: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x53;
    *(uint64_t*)0x7fff001fee38 = 0x1804053a9;

    // 0x1804053b1: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x53;
    *(uint64_t*)0x7fff001feff8 = 0x1804053b3;

    // 0x415f93bcff928493: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t792;
    *(uint8_t*)0x415f93bcff928493 = t792;

    // 0x415f93bcff928495: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t793;
    *(uint8_t*)0x415f93bcff928493 = t793;

    // 0x415f93bcff928497: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t794;
    *(uint8_t*)0x415f93bcff928493 = t794;

    // 0x415f93bcff928499: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t795;
    *(uint8_t*)0x415f93bcff928493 = t795;

    // 0x415f93bcff92849b: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t796;
    *(uint8_t*)0x415f93bcff928493 = t796;

    // 0x415f93bcff92849d: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t797;
    *(uint8_t*)0x415f93bcff928493 = t797;

    // 0x415f93bcff92849f: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t798;
    *(uint8_t*)0x415f93bcff928493 = t798;

    // 0x415f93bcff9284a1: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t799;
    *(uint8_t*)0x415f93bcff928493 = t799;

    // 0x415f93bcff9284a3: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t800;
    *(uint8_t*)0x415f93bcff928493 = t800;

    // 0x415f93bcff9284a5: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t801;
    *(uint8_t*)0x415f93bcff928493 = t801;

    // 0x415f93bcff9284a7: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t802;
    *(uint8_t*)0x415f93bcff928493 = t802;

    // 0x415f93bcff9284a9: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t803;
    *(uint8_t*)0x415f93bcff928493 = t803;

    // 0x415f93bcff9284ab: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t804;
    *(uint8_t*)0x415f93bcff928493 = t804;

    // 0x415f93bcff9284ad: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t805;
    *(uint8_t*)0x415f93bcff928493 = t805;

    // 0x415f93bcff9284af: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t806;
    *(uint8_t*)0x415f93bcff928493 = t806;

    // 0x415f93bcff9284b1: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t807;
    *(uint8_t*)0x415f93bcff928493 = t807;

    // 0x415f93bcff9284b3: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t808;
    *(uint8_t*)0x415f93bcff928493 = t808;

    // 0x415f93bcff9284b5: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t809;
    *(uint8_t*)0x415f93bcff928493 = t809;

    // 0x415f93bcff9284b7: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t810;
    *(uint8_t*)0x415f93bcff928493 = t810;

    // 0x415f93bcff9284b9: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t811;
    *(uint8_t*)0x415f93bcff928493 = t811;

    // 0x415f93bcff9284bb: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t812;
    *(uint8_t*)0x415f93bcff928493 = t812;

    // 0x415f93bcff9284bd: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t813;
    *(uint8_t*)0x415f93bcff928493 = t813;

    // 0x415f93bcff9284bf: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t814;
    *(uint8_t*)0x415f93bcff928493 = t814;

    // 0x415f93bcff9284c1: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t815;
    *(uint8_t*)0x415f93bcff928493 = t815;

    // 0x415f93bcff9284c3: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t816;
    *(uint8_t*)0x415f93bcff928493 = t816;

    // 0x415f93bcff9284c5: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t817;
    *(uint8_t*)0x415f93bcff928493 = t817;

    // 0x415f93bcff9284c7: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t818;
    *(uint8_t*)0x415f93bcff928493 = t818;

    // 0x415f93bcff9284c9: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t819;
    *(uint8_t*)0x415f93bcff928493 = t819;

    // 0x415f93bcff9284cb: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t820;
    *(uint8_t*)0x415f93bcff928493 = t820;

    // 0x415f93bcff9284cd: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t821;
    *(uint8_t*)0x415f93bcff928493 = t821;

    // 0x415f93bcff9284cf: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t822;
    *(uint8_t*)0x415f93bcff928493 = t822;

    // 0x415f93bcff9284d1: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t823;
    *(uint8_t*)0x415f93bcff928493 = t823;

    // 0x415f93bcff9284d3: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t824;
    *(uint8_t*)0x415f93bcff928493 = t824;

    // 0x415f93bcff9284d5: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t825;
    *(uint8_t*)0x415f93bcff928493 = t825;

    // 0x415f93bcff9284d7: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t826;
    *(uint8_t*)0x415f93bcff928493 = t826;

    // 0x415f93bcff9284d9: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t827;
    *(uint8_t*)0x415f93bcff928493 = t827;

    // 0x415f93bcff9284db: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t828;
    *(uint8_t*)0x415f93bcff928493 = t828;

    // 0x415f93bcff9284dd: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t829;
    *(uint8_t*)0x415f93bcff928493 = t829;

    // 0x415f93bcff9284df: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t830;
    *(uint8_t*)0x415f93bcff928493 = t830;

    // 0x415f93bcff9284e1: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t831;
    *(uint8_t*)0x415f93bcff928493 = t831;

    // 0x415f93bcff9284e3: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t832;
    *(uint8_t*)0x415f93bcff928493 = t832;

    // 0x415f93bcff9284e5: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t833;
    *(uint8_t*)0x415f93bcff928493 = t833;

    // 0x415f93bcff9284e7: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t834;
    *(uint8_t*)0x415f93bcff928493 = t834;
```
