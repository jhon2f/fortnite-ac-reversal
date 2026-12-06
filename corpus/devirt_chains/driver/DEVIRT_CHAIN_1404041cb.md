# Devirtualized pseudocode — chain driver_1404041cb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404041cb` |
| seed | `0x4ded6883b4655fa8` |
| insns_emulated | `4000` |
| expected_insns | `1434` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe19d4d24663fe07e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1335 |
| raw mem_writes | 6343 |
| stmts after lifting | 2750 |
| constant-only writes before fold | 1288 |
| constant-only writes after fold  | 1288 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 754 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.28 |

## Final register state (meta.final_regs)

```
   rax = 0xe19d4d24663fccee
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe19d4d24663fe080
```

## CSE common sub-expressions

```
    t1 = (v2822 & v2820)
    t2 = (0x1c + v2792)
    t3 = (v2831 & v2820)
    t4 = (v2840 >> 0x26)
    t5 = zext<?>(v2868)
    t6 = zext<?>(v2871)
    t7 = (v2872 << 0x26)
    t8 = (v2880 | v2833)
    t9 = (v2894 * v2818)
   t10 = (v2936 * v2818)
   t11 = (v2938 >> 0x3f)
   t12 = zext<?>(v2969)
   t13 = (v2977 >> 0x3f)
   t14 = concat(0x0, extract<7:0>(v2979))
   t15 = concat(0x0, (extract<7:0>(v2979) & extract<7:0>(v2953)))
   t16 = (v3004 ^ v3002)
   t17 = (v3006 * v3002)
   t18 = (v3017 >> 0x3c)
   t19 = (v3026 >> 0x20)
   t20 = (v3028 >> (zext<64>(extract<7:0>(v3019)) & 0x3f))
   t21 = concat(0x0, ((extract<7:0>(v2979) & extract<7:0>(v2953)) ^ extract<7:0>(v2979)))
   t22 = (v3035 ^ v3013)
   t23 = (v3049 * v3002)
   t24 = (v3062 ^ v3060)
   t25 = (v3064 * v3060)
   t26 = (v3075 >> 0x3c)
   t27 = (v3084 >> 0x20)
   t28 = (v3086 >> (zext<64>(extract<7:0>(v3077)) & 0x3f))
   t29 = (v3093 ^ v3071)
   t30 = (v3100 * v3060)
   t31 = (v3107 ^ v3056)
   t32 = (v3118 ^ v3111)
   t33 = (v3129 ^ v3127)
   t34 = (v3131 * v3127)
   t35 = (v3142 >> 0x3c)
   t36 = (v3151 >> 0x20)
   t37 = (v3153 >> (zext<64>(extract<7:0>(v3144)) & 0x3f))
   t38 = (v3160 ^ v3138)
   t39 = (v3167 * v3127)
   t40 = (v3174 ^ v3056)
   t41 = (v3185 ^ v3178)
   t42 = (v2917 ^ v3194)
   t43 = (v3196 * v3194)
   t44 = (v3207 >> 0x3c)
   t45 = (v3216 >> 0x20)
   t46 = (v3218 >> (zext<64>(extract<7:0>(v3209)) & 0x3f))
   t47 = (v3187 | v3120)
   t48 = (v3225 ^ v3203)
   t49 = (v3239 * v3194)
   t50 = (v3246 ^ v3056)
   t51 = (v3257 ^ v3250)
   t52 = (v3266 - v2887)
   t53 = (v3259 | v3232)
   t54 = concat(0x0, ~(((extract<7:0>(v2979) & extract<7:0>(v2953)) ^ extract<7:0>(v2979))))
   t55 = concat(extract<63:8>(v3278), ((v3283 == 0) ? 0x1 : 0x0))
   t56 = concat(extract<63:8>(v3278), (((v3283 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v2979) & extract<7:0>(v2953)) ^ extract<7:0>(v2979)))))
   t57 = concat(0x0, (((v3283 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v2979) & extract<7:0>(v2953)) ^ extract<7:0>(v2979)))))
   t58 = concat(0x0, ((((v3283 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v2979) & extract<7:0>(v2953)) ^ extract<7:0>(v2979)))) & extract<7:0>(v2953)))
   t59 = concat(0x0, (((((v3283 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v2979) & extract<7:0>(v2953)) ^ extract<7:0>(v2979)))) & extract<7:0>(v2953)) ^ (((v3283 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v2979) & extract<7:0>(v2953)) ^ extract<7:0>(v2979))))))
   t60 = zext<?>(v3320)
   t61 = (v3276 * v3321)
   t62 = (v3368 - v2887)
   t63 = (v3370 - v3334)
   t64 = (v3480 ^ v3478)
   t65 = (v3482 * v3478)
   t66 = (v3493 >> 0x3c)
   t67 = (v3502 >> 0x20)
   t68 = (v3504 >> (zext<64>(extract<7:0>(v3495)) & 0x3f))
   t69 = (v3520 ^ v3518)
   t70 = (v3522 * v3518)
   t71 = (v3533 >> 0x3c)
   t72 = (v3542 >> 0x20)
   t73 = (v3544 >> (zext<64>(extract<7:0>(v3535)) & 0x3f))
   t74 = (v3511 ^ v3489)
   t75 = (v3558 * v3478)
   t76 = (v3551 ^ v3529)
   t77 = (v3569 * v3518)
   t78 = (v3576 ^ v3565)
   t79 = (v3587 ^ v3580)
   t80 = (v3598 ^ v3596)
   t81 = (v3600 * v3596)
   t82 = (v3611 >> 0x3c)
   t83 = (v3620 >> 0x20)
   t84 = (v3622 >> (zext<64>(extract<7:0>(v3613)) & 0x3f))
   t85 = (v3629 ^ v3607)
   t86 = (v3636 * v3596)
   t87 = (v3643 ^ v3565)
   t88 = (v3665 ^ v3658)
   t89 = (v3667 | v3589)
   t90 = concat(0x0, ((v3703 == 1) ? 0x1 : 0x0))
   t91 = (v3709 ^ v3707)
   t92 = (v3711 * v3707)
   t93 = (v3722 >> 0x3c)
   t94 = (v3731 >> 0x20)
   t95 = (v3733 >> (zext<64>(extract<7:0>(v3724)) & 0x3f))
   t96 = (v3740 ^ v3718)
   t97 = (v3747 * v3707)
   t98 = concat(0x0, (((v3703 == 1) ? 0x1 : 0x0) & 0x1))
   t99 = (v3754 ^ v3565)
  t100 = concat(0x0, ((v3780 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v3787)
  t102 = zext<?>(v3790)
  t103 = (v3813 ^ v3811)
  t104 = (v3817 * v3811)
  t105 = (v3828 >> 0x3c)
  t106 = (v3837 >> 0x20)
  t107 = (v3839 >> (zext<64>(extract<7:0>(v3830)) & 0x3f))
  t108 = (v3855 ^ v3853)
  t109 = (v3857 * v3853)
  t110 = (v3868 >> 0x3c)
  t111 = (v3877 >> 0x20)
  t112 = (v3879 >> (zext<64>(extract<7:0>(v3870)) & 0x3f))
  t113 = (v3846 ^ v3824)
  t114 = (v3893 * v3811)
  t115 = (v3886 ^ v3864)
  t116 = (v3904 * v3853)
  t117 = (v3911 ^ v3900)
  t118 = (v3922 ^ v3915)
  t119 = (v3944 ^ v3931)
  t120 = (v3946 * v3931)
  t121 = (v3957 >> 0x3c)
  t122 = (v3966 >> 0x20)
  t123 = (v3968 >> (zext<64>(extract<7:0>(v3959)) & 0x3f))
  t124 = (v3975 ^ v3953)
  t125 = (v3982 * v3931)
  t126 = (v3989 ^ v3900)
  t127 = (v4011 ^ v3993)
  t128 = (v4022 ^ v4020)
  t129 = (v4024 * v4020)
  t130 = (v4035 >> 0x3c)
  t131 = (v4044 >> 0x20)
  t132 = (v4046 >> (zext<64>(extract<7:0>(v4037)) & 0x3f))
  t133 = (v4013 | v3924)
  t134 = (v4053 ^ v4031)
  t135 = (v4067 * v4020)
  t136 = (v4074 ^ v3900)
  t137 = (v4085 ^ v4078)
  t138 = (v4087 | v4060)
  t139 = concat(0x0, ((v4119 == 1) ? 0x1 : 0x0))
  t140 = (v4127 ^ v4123)
  t141 = (v4129 * v4123)
  t142 = (v4140 >> 0x3c)
  t143 = (v4149 >> 0x20)
  t144 = (v4151 >> (zext<64>(extract<7:0>(v4142)) & 0x3f))
  t145 = (v4158 ^ v4136)
  t146 = (v4174 ^ v4172)
  t147 = (v4176 * v4172)
  t148 = (v4187 >> 0x3c)
  t149 = (v4196 >> 0x20)
  t150 = (v4198 >> (zext<64>(extract<7:0>(v4189)) & 0x3f))
  t151 = (v4165 * v4123)
  t152 = (v4205 ^ v4183)
  t153 = (v4216 * v4172)
  t154 = (v4223 ^ v4212)
  t155 = (v4236 ^ v4234)
  t156 = (v4249 * v4234)
  t157 = (v4260 >> 0x3c)
  t158 = (v4269 >> 0x20)
  t159 = (v4271 >> (zext<64>(extract<7:0>(v4262)) & 0x3f))
  t160 = (v4285 ^ v4227)
  t161 = (v4278 ^ v4256)
  t162 = (v4294 * v4234)
  t163 = (v4301 ^ v4212)
  t164 = (v4323 ^ v4305)
  t165 = zext<?>(v4332)
  t166 = (v4325 | v4287)
  t167 = concat(extract<63:8>(v4362), ((v4367 == 1) ? 0x1 : 0x0))
  t168 = (v4373 ^ v4371)
  t169 = (v4375 * v4371)
  t170 = (v4386 >> 0x3c)
  t171 = (v4395 >> 0x20)
  t172 = (v4397 >> (zext<64>(extract<7:0>(v4388)) & 0x3f))
  t173 = (v4404 ^ v4382)
  t174 = (v4411 * v4371)
  t175 = concat(extract<63:8>(v4362), 0x0)
  t176 = (v4418 ^ v4212)
  t177 = (v4446 + v2887)
  t178 = concat(0x0, ((v4444 == 1) ? 0x1 : 0x0))
  t179 = (v4487 | v4333)
  t180 = (v4575 | v4489)
  t181 = (v4582 | v3321)
  t182 = (v4607 * v4589)
  t183 = (v4613 + v4609)
  t184 = (0x20 + v5136)
  t185 = (v5138 & v5140)
  t186 = zext<?>(v5159)
  t187 = (v5160 << 0x26)
  t188 = (v5179 | v5142)
  t189 = (v5193 - v5186)
  t190 = (v5195 * v5203)
  t191 = (v5209 - v5186)
  t192 = (v5205 + v5186)
  t193 = (v5211 - v5205)
  t194 = (v5650 * v5203)
  t195 = (v5665 - v5652)
  t196 = (v5681 + v5673)
  t197 = (v5705 - v5691)
  t198 = (v5713 - v5652)
  t199 = (v5729 + v5652)
  t200 = (v5737 + v5691)
  t201 = (v5745 + v5755)
  t202 = (v5797 * v5203)
  t203 = (v5780 + v5805)
  t204 = (v5811 - v5818)
  t205 = (v5828 + v5820)
  t206 = (v5844 - v5818)
  t207 = (v5851 - v5838)
  t208 = (v5867 + v5859)
  t209 = (v5879 - v5818)
  t210 = (v5886 - v5838)
  t211 = (v5898 - v5894)
  t212 = (v5914 + v5906)
  t213 = (v5924 + v5805)
  t214 = (v5932 + v5838)
  t215 = (v5940 + v5894)
  t216 = (v7164 & v7166)
  t217 = (v7175 + v7162)
  t218 = (v7177 & v7166)
  t219 = (v7192 >> 0x26)
  t220 = zext<?>(v7209)
  t221 = (v7210 << 0x26)
  t222 = (v7185 - v7225)
  t223 = (v7227 + v7218)
  t224 = (v7235 * v7243)
  t225 = (v7251 - v7245)
  t226 = concat(extract<63:8>(v7392), 0x1)
  t227 = concat(extract<63:8>(v7392), 0x0)
  t228 = (v7762 + v7245)
  t229 = (v7780 ^ v7776)
  t230 = (v7782 * v7776)
  t231 = (v7793 >> 0x3c)
  t232 = (v7802 >> 0x20)
  t233 = (v7804 >> (zext<64>(extract<7:0>(v7795)) & 0x3f))
  t234 = (v7811 ^ v7789)
  t235 = (v7827 ^ v7825)
  t236 = (v7829 * v7825)
  t237 = (v7840 >> 0x3c)
  t238 = (v7849 >> 0x20)
  t239 = (v7851 >> (zext<64>(extract<7:0>(v7842)) & 0x3f))
  t240 = (v7818 * v7776)
  t241 = (v7858 ^ v7836)
  t242 = (v7869 * v7825)
  t243 = (v7865 ^ v7876)
  t244 = (v7889 ^ v7887)
  t245 = (v7891 * v7887)
  t246 = (v7902 >> 0x3c)
  t247 = (v7911 >> 0x20)
  t248 = (v7913 >> (zext<64>(extract<7:0>(v7904)) & 0x3f))
  t249 = (v7927 + v7880)
  t250 = (v7920 ^ v7898)
  t251 = (v7937 * v7887)
  t252 = (v7944 ^ v7876)
  t253 = (v7955 ^ v7948)
  t254 = (v7966 ^ v7964)
  t255 = (v7968 * v7964)
  t256 = (v7979 >> 0x3c)
  t257 = (v7988 >> 0x20)
  t258 = (v7990 >> (zext<64>(extract<7:0>(v7981)) & 0x3f))
  t259 = (v7997 ^ v7975)
  t260 = (v8004 * v7964)
  t261 = (v8011 ^ v7876)
  t262 = (v8022 ^ v8015)
  t263 = (v8024 | v7957)
  t264 = concat(0x0, ((v8043 == 1) ? 0x1 : 0x0))
  t265 = (v8049 ^ v8047)
  t266 = (v8051 * v8047)
  t267 = (v8062 >> 0x3c)
  t268 = (v8071 >> 0x20)
  t269 = (v8073 >> (zext<64>(extract<7:0>(v8064)) & 0x3f))
  t270 = (v8080 ^ v8058)
  t271 = (v8087 * v8047)
  t272 = (v8094 ^ v7876)
  t273 = concat(0x0, ((v8113 == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v8119)
  t275 = (v7929 * v8120)
  t276 = (v8142 - v8138)
  t277 = (v8144 * v7243)
  t278 = (v8152 + v8138)
  t279 = (v8166 ^ v8164)
  t280 = (v8168 * v8164)
  t281 = (v8179 >> 0x3c)
  t282 = (v8188 >> 0x20)
  t283 = (v8190 >> (zext<64>(extract<7:0>(v8181)) & 0x3f))
  t284 = (v8197 ^ v8175)
  t285 = (v8204 * v8164)
  t286 = (v8211 ^ v3565)
  t287 = (v8222 * v4589)
  t288 = (v8228 + v8224)
  t289 = (v8238 - v8156)
  t290 = (v8252 + v8215)
  t291 = (v8215 - v8156)
  t292 = (v8273 - v8248)
  t293 = (v8230 * v8289)
  t294 = (v8289 ^ v8306)
  t295 = (v8308 * v8306)
  t296 = (v8319 >> 0x3c)
  t297 = (v8328 >> 0x20)
  t298 = (v8330 >> (zext<64>(extract<7:0>(v8321)) & 0x3f))
  t299 = (v8344 + v8281)
  t300 = (v8337 ^ v8315)
  t301 = (v8354 * v8306)
  t302 = (v8361 ^ v3900)
  t303 = (v8346 * v3791)
  t304 = (v8248 + v8372)
  t305 = (v8156 + v8376)
  t306 = (v8380 - v8378)
  t307 = (v8394 - v8156)
  t308 = (v8396 - v8248)
  t309 = (v8404 - v8372)
  t310 = (v8412 - v8390)
  t311 = (v8428 + v8420)
  t312 = (v8430 * v4333)
  t313 = (v8390 + v8438)
  t314 = (v8378 + v8442)
  t315 = (v7778 ^ v8452)
  t316 = (v8454 * v8452)
  t317 = (v8465 >> 0x3c)
  t318 = (v8474 >> 0x20)
  t319 = (v8476 >> (zext<64>(extract<7:0>(v8467)) & 0x3f))
  t320 = (v8490 - v8444)
  t321 = (v8483 ^ v8461)
  t322 = (v8500 * v8452)
  t323 = (v8507 ^ v4212)
  t324 = (v8511 - v8156)
  t325 = (v8518 - v8248)
  t326 = (v8526 - v8372)
  t327 = (v8534 - v8390)
  t328 = (v8542 - v8438)
  t329 = (v8570 + v8562)
  t330 = (v8156 + v4657)
  t331 = (v8580 + v8376)
  t332 = (v8588 + v8442)
  t333 = (v8604 + v8616)
  t334 = (v8645 | v8647)
  t335 = (v8649 | v4489)
  t336 = (v8686 - v8684)
  t337 = (v8676 + v8688)
  t338 = zext<?>(v8704)
  t339 = (v8707 - v8705)
  t340 = (v8663 | v7243)
  t341 = (v8755 * v8647)
  t342 = -(v8757)
  t343 = (v8751 + v8774)
  t344 = (v8782 * v8717)
  t345 = (v8696 * v8647)
  t346 = (v8794 + v8684)
  t347 = (v8817 - v8798)
  t348 = (v8838 + v8819)
  t349 = (v8840 * v8717)
  t350 = (v8865 * v8647)
  t351 = (v8873 + v8869)
  t352 = (v8875 + 0xfe89)
  t353 = (v8883 * v8717)
  t354 = (v8863 | v8867)
  t355 = (v8906 * v8709)
  t356 = (v8705 + v8913)
  t357 = (v8936 - v8917)
  t358 = (v8913 + v8948)
  t359 = (v8709 - v8952)
  t360 = -(v8989)
  t361 = (v8991 - v8790)
  t362 = (v9007 + v8790)
  t363 = (v8774 - v9011)
  t364 = (v9019 + v9029)
  t365 = (v9031 + v9019)
  t366 = (v9047 * v9045)
  t367 = (v8365 + v4711)
  t368 = (v9064 - v9049)
  t369 = (v9080 + v9072)
  t370 = -(v9011)
  t371 = (v9096 - v8989)
  t372 = (v9104 * v9045)
  t373 = (v9035 - v9112)
  t374 = (v9037 - v9112)
  t375 = (v9143 - v9128)
  t376 = (v9151 * v9159)
  t377 = (v9082 * v9159)
  t378 = (v8869 - v8891)
  t379 = (v9188 + v9180)
  t380 = (v9180 - v9198)
  t381 = (v9221 + v9213)
  t382 = (v9223 * v9116)
  t383 = (v9213 - v9231)
  t384 = (v9254 + v9246)
  t385 = (v9246 - v9264)
  t386 = (v9287 + v9279)
  t387 = (v9289 * v9159)
  t388 = (v9159 | v9126)
  t389 = (v9330 * v9116)
  t390 = (v9336 - v9338)
  t391 = (v9340 - v8948)
  t392 = (v9348 - v9332)
  t393 = (v9356 * v9312)
  t394 = (v9379 - v9338)
  t395 = (v9381 - v8948)
  t396 = (v9389 - v9332)
  t397 = (v9397 - v9364)
  t398 = (v9364 + v9332)
  t399 = (v8948 + v9338)
  t400 = (v9429 - v9413)
  t401 = (v9421 + v9413)
  t402 = (v9405 + v9447)
  t403 = (v9536 - v9538)
  t404 = (v9556 * v9540)
  t405 = (v9548 - v9558)
  t406 = (v9570 + v9562)
  t407 = (v9558 + v9538)
  t408 = (v9540 - v9558)
  t409 = (v9659 - v9652)
  t410 = (v9669 + v9661)
  t411 = (v9685 | v8120)
  t412 = (v9691 * v9671)
  t413 = (v9704 + v9698)
  t414 = (v9731 + v7098)
  t415 = (v9762 + v9011)
  t416 = (v9739 - v9760)
  t417 = (v9778 - v9760)
  t418 = (v9770 + v9112)
  t419 = (v9786 - v9112)
  t420 = (v9794 - v9112)
  t421 = (v9802 + v9826)
  t422 = (v9810 - v9826)
  t423 = (v9818 - v9826)
  t424 = (v9828 + v9161)
  t425 = (v9836 - v9161)
  t426 = (v9844 - v9161)
  t427 = (v9953 * v9955)
  t428 = (v9955 - v9961)
  t429 = (v9963 - v9971)
  t430 = (v9957 - v9961)
  t431 = (v9985 - v9971)
  t432 = (v9993 - v9981)
  t433 = (v10001 * v3791)
  t434 = (v9971 + v9981)
  t435 = (v10015 - v10013)
  t436 = (v10013 + v9961)
  t437 = (v9372 - v9961)
  t438 = (v10033 - v9971)
  t439 = (v10041 - v9981)
  t440 = (v10025 + v10009)
  t441 = (v10065 - v10009)
  t442 = (v10049 - v10009)
  t443 = (v10083 * v10067)
  t444 = (v10075 - v10085)
  t445 = (v10089 + v10097)
  t446 = (v10057 + v10085)
  t447 = (v10067 - v10085)
  t448 = (v10166 + v4657)
  t449 = (v10176 + v10168)
  t450 = (v10178 + v9165)
  t451 = (v10205 * v8120)
  t452 = (v9279 - v10211)
  t453 = (v10221 + v10213)
  t454 = (v10243 + v10235)
  t455 = (v10207 + v4711)
  t456 = (v10257 + v8891)
  t457 = (v10265 + v9198)
  t458 = (v10273 + v9231)
  t459 = (v10281 + v9264)
  t460 = (v10289 + v10211)
  t461 = (v10321 + v10313)
  t462 = (v10323 + v8626)
  t463 = extract<63:56>(v2048)
  t464 = extract<55:48>(v2048)
  t465 = extract<47:40>(v2048)
  t466 = extract<39:32>(v2048)
  t467 = extract<31:24>(v2048)
  t468 = extract<23:16>(v2048)
  t469 = extract<15:8>(v2048)
  t470 = extract<63:56>(v2050)
  t471 = extract<55:48>(v2050)
  t472 = extract<47:40>(v2050)
  t473 = extract<39:32>(v2050)
  t474 = extract<31:24>(v2050)
  t475 = extract<23:16>(v2050)
  t476 = extract<15:8>(v2050)
  t477 = extract<63:56>(v2054)
  t478 = extract<55:48>(v2054)
  t479 = extract<47:40>(v2054)
  t480 = extract<39:32>(v2054)
  t481 = extract<31:24>(v2054)
  t482 = extract<23:16>(v2054)
  t483 = extract<15:8>(v2054)
  t484 = extract<63:56>(v2058)
  t485 = extract<55:48>(v2058)
  t486 = extract<47:40>(v2058)
  t487 = extract<39:32>(v2058)
  t488 = extract<31:24>(v2058)
  t489 = extract<23:16>(v2058)
  t490 = extract<15:8>(v2058)
  t491 = extract<63:56>(v2056)
  t492 = extract<55:48>(v2056)
  t493 = extract<47:40>(v2056)
  t494 = extract<39:32>(v2056)
  t495 = extract<31:24>(v2056)
  t496 = extract<23:16>(v2056)
  t497 = extract<15:8>(v2056)
  t498 = extract<63:56>(v2051)
  t499 = extract<55:48>(v2051)
  t500 = extract<47:40>(v2051)
  t501 = extract<39:32>(v2051)
  t502 = extract<31:24>(v2051)
  t503 = extract<23:16>(v2051)
  t504 = extract<15:8>(v2051)
  t505 = extract<63:56>(v2053)
  t506 = extract<55:48>(v2053)
  t507 = extract<47:40>(v2053)
  t508 = extract<39:32>(v2053)
  t509 = extract<31:24>(v2053)
  t510 = extract<23:16>(v2053)
  t511 = extract<15:8>(v2053)
  t512 = extract<63:56>(v2055)
  t513 = extract<55:48>(v2055)
  t514 = extract<47:40>(v2055)
  t515 = extract<39:32>(v2055)
  t516 = extract<31:24>(v2055)
  t517 = extract<23:16>(v2055)
  t518 = extract<15:8>(v2055)
  t519 = extract<63:56>(v2057)
  t520 = extract<55:48>(v2057)
  t521 = extract<47:40>(v2057)
  t522 = extract<39:32>(v2057)
  t523 = extract<31:24>(v2057)
  t524 = extract<23:16>(v2057)
  t525 = extract<15:8>(v2057)
  t526 = extract<63:56>(v2403)
  t527 = extract<55:48>(v2403)
  t528 = extract<47:40>(v2403)
  t529 = extract<39:32>(v2403)
  t530 = extract<31:24>(v2403)
  t531 = extract<23:16>(v2403)
  t532 = extract<15:8>(v2403)
  t533 = extract<63:56>(v2059)
  t534 = extract<55:48>(v2059)
  t535 = extract<47:40>(v2059)
  t536 = extract<39:32>(v2059)
  t537 = extract<31:24>(v2059)
  t538 = extract<23:16>(v2059)
  t539 = extract<15:8>(v2059)
  t540 = extract<63:56>(v2049)
  t541 = extract<55:48>(v2049)
  t542 = extract<47:40>(v2049)
  t543 = extract<39:32>(v2049)
  t544 = extract<31:24>(v2049)
  t545 = extract<23:16>(v2049)
  t546 = extract<15:8>(v2049)
  t547 = extract<63:56>(v2792)
  t548 = extract<55:48>(v2792)
  t549 = extract<47:40>(v2792)
  t550 = extract<39:32>(v2792)
  t551 = extract<31:24>(v2792)
  t552 = extract<23:16>(v2792)
  t553 = extract<15:8>(v2792)
  t554 = extract<63:56>(v2842)
  t555 = extract<55:48>(v2842)
  t556 = extract<47:40>(v2842)
  t557 = extract<39:32>(v2842)
  t558 = extract<31:24>(v2842)
  t559 = extract<23:16>(v2842)
  t560 = extract<15:8>(v2842)
  t561 = (v2833 - v2824)
  t562 = extract<31:0>(v2842)
  t563 = (v2868 + zext<?>(v2862))
  t564 = extract<63:56>(v2818)
  t565 = extract<55:48>(v2818)
  t566 = extract<47:40>(v2818)
  t567 = extract<39:32>(v2818)
  t568 = extract<31:24>(v2818)
  t569 = extract<23:16>(v2818)
  t570 = extract<15:8>(v2818)
  t571 = extract<63:56>(v2938)
  t572 = extract<55:48>(v2938)
  t573 = extract<47:40>(v2938)
  t574 = extract<39:32>(v2938)
  t575 = extract<31:24>(v2938)
  t576 = extract<23:16>(v2938)
  t577 = extract<15:8>(v2938)
  t578 = extract<31:0>(v2953)
  t579 = (((((v3283 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v2979) & extract<7:0>(v2953)) ^ extract<7:0>(v2979)))) & extract<7:0>(v2953)) ^ (((v3283 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v2979) & extract<7:0>(v2953)) ^ extract<7:0>(v2979)))))
  t580 = zext<?>(v3319)
  t581 = extract<63:56>(v3321)
  t582 = extract<55:48>(v3321)
  t583 = extract<47:40>(v3321)
  t584 = extract<39:32>(v3321)
  t585 = extract<31:24>(v3320)
  t586 = extract<23:16>(v3320)
  t587 = extract<15:8>(v3320)
  t588 = extract<63:56>(v3334)
  t589 = extract<55:48>(v3334)
  t590 = extract<47:40>(v3334)
  t591 = extract<39:32>(v3334)
  t592 = extract<31:24>(v3334)
  t593 = extract<23:16>(v3334)
  t594 = extract<15:8>(v3334)
  t595 = extract<63:56>(v3386)
  t596 = extract<55:48>(v3386)
  t597 = extract<47:40>(v3386)
  t598 = extract<39:32>(v3386)
  t599 = extract<31:24>(v3386)
  t600 = extract<23:16>(v3386)
  t601 = extract<15:8>(v3386)
  t602 = extract<63:56>(v3565)
  t603 = extract<55:48>(v3565)
  t604 = extract<47:40>(v3565)
  t605 = extract<39:32>(v3565)
  t606 = extract<31:24>(v3565)
  t607 = extract<23:16>(v3565)
  t608 = extract<15:8>(v3565)
  t609 = (v3765 - v3772)
  t610 = (((v3703 == 1) ? 0x1 : 0x0) & 0x1)
  t611 = zext<?>(v3786)
  t612 = (extract<31:0>(v3784) & v3787)
  t613 = extract<63:56>(v3791)
  t614 = extract<55:48>(v3791)
  t615 = extract<47:40>(v3791)
  t616 = extract<39:32>(v3791)
  t617 = extract<31:24>(v3790)
  t618 = extract<23:16>(v3790)
  t619 = extract<15:8>(v3790)
  t620 = extract<63:56>(v3815)
  t621 = extract<55:48>(v3815)
  t622 = extract<47:40>(v3815)
  t623 = extract<39:32>(v3815)
  t624 = extract<31:24>(v3815)
  t625 = extract<23:16>(v3815)
  t626 = extract<15:8>(v3815)
  t627 = extract<63:56>(v3900)
  t628 = extract<55:48>(v3900)
  t629 = extract<47:40>(v3900)
  t630 = extract<39:32>(v3900)
  t631 = extract<31:24>(v3900)
  t632 = extract<23:16>(v3900)
  t633 = extract<15:8>(v3900)
  t634 = extract<63:56>(v3476)
  t635 = extract<55:48>(v3476)
  t636 = extract<47:40>(v3476)
  t637 = extract<39:32>(v3476)
  t638 = extract<31:24>(v3476)
  t639 = extract<23:16>(v3476)
  t640 = extract<15:8>(v3476)
  t641 = extract<63:56>(v4212)
  t642 = extract<55:48>(v4212)
  t643 = extract<47:40>(v4212)
  t644 = extract<39:32>(v4212)
  t645 = extract<31:24>(v4212)
  t646 = extract<23:16>(v4212)
  t647 = extract<15:8>(v4212)
  t648 = (extract<31:0>(v4121) & 0x1)
  t649 = extract<63:56>(v4333)
  t650 = extract<55:48>(v4333)
  t651 = extract<47:40>(v4333)
  t652 = extract<39:32>(v4333)
  t653 = extract<31:24>(v4332)
  t654 = extract<23:16>(v4332)
  t655 = extract<15:8>(v4332)
  t656 = (v4429 - v4436)
  t657 = extract<63:56>(v4448)
  t658 = extract<55:48>(v4448)
  t659 = extract<47:40>(v4448)
  t660 = extract<39:32>(v4448)
  t661 = extract<31:24>(v4448)
  t662 = extract<23:16>(v4448)
  t663 = extract<15:8>(v4448)
  t664 = extract<63:56>(v4489)
  t665 = extract<55:48>(v4489)
  t666 = extract<47:40>(v4489)
  t667 = extract<39:32>(v4489)
  t668 = extract<31:24>(v4489)
  t669 = extract<23:16>(v4489)
  t670 = extract<15:8>(v4489)
  t671 = extract<63:56>(v4589)
  t672 = extract<55:48>(v4589)
  t673 = extract<47:40>(v4589)
  t674 = extract<39:32>(v4589)
  t675 = extract<31:24>(v4589)
  t676 = extract<23:16>(v4589)
  t677 = extract<15:8>(v4589)
  t678 = extract<63:56>(v4670)
  t679 = extract<55:48>(v4670)
  t680 = extract<47:40>(v4670)
  t681 = extract<39:32>(v4670)
  t682 = extract<31:24>(v4670)
  t683 = extract<23:16>(v4670)
  t684 = extract<15:8>(v4670)
  t685 = extract<63:56>(v4683)
  t686 = extract<55:48>(v4683)
  t687 = extract<47:40>(v4683)
  t688 = extract<39:32>(v4683)
  t689 = extract<31:24>(v4683)
  t690 = extract<23:16>(v4683)
  t691 = extract<15:8>(v4683)
  t692 = extract<63:56>(v4724)
  t693 = extract<55:48>(v4724)
  t694 = extract<47:40>(v4724)
  t695 = extract<39:32>(v4724)
  t696 = extract<31:24>(v4724)
  t697 = extract<23:16>(v4724)
  t698 = extract<15:8>(v4724)
  t699 = extract<63:56>(v4737)
  t700 = extract<55:48>(v4737)
  t701 = extract<47:40>(v4737)
  t702 = extract<39:32>(v4737)
  t703 = extract<31:24>(v4737)
  t704 = extract<23:16>(v4737)
  t705 = extract<15:8>(v4737)
  t706 = (v5142 - 0x20)
  t707 = (extract<31:0>(v5157) + zext<?>(v5151))
  t708 = extract<63:56>(v5219)
  t709 = extract<55:48>(v5219)
  t710 = extract<47:40>(v5219)
  t711 = extract<39:32>(v5219)
  t712 = extract<31:24>(v5219)
  t713 = extract<23:16>(v5219)
  t714 = extract<15:8>(v5219)
  t715 = extract<63:56>(v5242)
  t716 = extract<55:48>(v5242)
  t717 = extract<47:40>(v5242)
  t718 = extract<39:32>(v5242)
  t719 = extract<31:24>(v5242)
  t720 = extract<23:16>(v5242)
  t721 = extract<15:8>(v5242)
  t722 = extract<63:56>(v5759)
  t723 = extract<55:48>(v5759)
  t724 = extract<47:40>(v5759)
  t725 = extract<39:32>(v5759)
  t726 = extract<31:24>(v5759)
  t727 = extract<23:16>(v5759)
  t728 = extract<15:8>(v5759)
  t729 = extract<63:56>(v5960)
  t730 = extract<55:48>(v5960)
  t731 = extract<47:40>(v5960)
  t732 = extract<39:32>(v5960)
  t733 = extract<31:24>(v5960)
  t734 = extract<23:16>(v5960)
  t735 = extract<15:8>(v5960)
  t736 = (v7185 - v7168)
  t737 = ((extract<31:0>(v7194) + extract<31:0>(v2842)) + zext<?>(v7203))
  t738 = (v8098 - v8105)
  t739 = (extract<31:0>(v8117) & extract<31:0>(v8045))
  t740 = extract<63:56>(v8120)
  t741 = extract<55:48>(v8120)
  t742 = extract<47:40>(v8120)
  t743 = extract<39:32>(v8120)
  t744 = extract<31:24>(v8119)
  t745 = extract<23:16>(v8119)
  t746 = extract<15:8>(v8119)
  t747 = extract<63:56>(v8254)
  t748 = extract<55:48>(v8254)
  t749 = extract<47:40>(v8254)
  t750 = extract<39:32>(v8254)
  t751 = extract<31:24>(v8254)
  t752 = extract<23:16>(v8254)
  t753 = extract<15:8>(v8254)
  t754 = extract<63:56>(v8291)
  t755 = extract<55:48>(v8291)
  t756 = extract<47:40>(v8291)
  t757 = extract<39:32>(v8291)
  t758 = extract<31:24>(v8291)
  t759 = extract<23:16>(v8291)
  t760 = extract<15:8>(v8291)
  t761 = extract<63:56>(v8626)
  t762 = extract<55:48>(v8626)
  t763 = extract<47:40>(v8626)
  t764 = extract<39:32>(v8626)
  t765 = extract<31:24>(v8626)
  t766 = extract<23:16>(v8626)
  t767 = extract<15:8>(v8626)
  t768 = extract<31:0>(v4683)
  t769 = extract<63:56>(v8719)
  t770 = extract<55:48>(v8719)
  t771 = extract<47:40>(v8719)
  t772 = extract<39:32>(v8719)
  t773 = extract<31:24>(v8719)
  t774 = extract<23:16>(v8719)
  t775 = extract<15:8>(v8719)
  t776 = extract<63:56>(v8757)
  t777 = extract<55:48>(v8757)
  t778 = extract<47:40>(v8757)
  t779 = extract<39:32>(v8757)
  t780 = extract<31:24>(v8757)
  t781 = extract<23:16>(v8757)
  t782 = extract<15:8>(v8757)
  t783 = extract<63:56>(v8798)
  t784 = extract<55:48>(v8798)
  t785 = extract<47:40>(v8798)
  t786 = extract<39:32>(v8798)
  t787 = extract<31:24>(v8798)
  t788 = extract<23:16>(v8798)
  t789 = extract<15:8>(v8798)
  t790 = extract<63:56>(v8819)
  t791 = extract<55:48>(v8819)
  t792 = extract<47:40>(v8819)
  t793 = extract<39:32>(v8819)
  t794 = extract<31:24>(v8819)
  t795 = extract<23:16>(v8819)
  t796 = extract<15:8>(v8819)
  t797 = extract<63:56>(v8848)
  t798 = extract<55:48>(v8848)
  t799 = extract<47:40>(v8848)
  t800 = extract<39:32>(v8848)
  t801 = extract<31:24>(v8848)
  t802 = extract<23:16>(v8848)
  t803 = extract<15:8>(v8848)
  t804 = extract<63:56>(v8891)
  t805 = extract<55:48>(v8891)
  t806 = extract<47:40>(v8891)
  t807 = extract<39:32>(v8891)
  t808 = extract<31:24>(v8891)
  t809 = extract<23:16>(v8891)
  t810 = extract<15:8>(v8891)
  t811 = extract<63:56>(v8917)
  t812 = extract<55:48>(v8917)
  t813 = extract<47:40>(v8917)
  t814 = extract<39:32>(v8917)
  t815 = extract<31:24>(v8917)
  t816 = extract<23:16>(v8917)
  t817 = extract<15:8>(v8917)
  t818 = extract<63:56>(v8960)
  t819 = extract<55:48>(v8960)
  t820 = extract<47:40>(v8960)
  t821 = extract<39:32>(v8960)
  t822 = extract<31:24>(v8960)
  t823 = extract<23:16>(v8960)
  t824 = extract<15:8>(v8960)
  t825 = extract<63:56>(v9049)
  t826 = extract<55:48>(v9049)
  t827 = extract<47:40>(v9049)
  t828 = extract<39:32>(v9049)
  t829 = extract<31:24>(v9049)
  t830 = extract<23:16>(v9049)
  t831 = extract<15:8>(v9049)
  t832 = extract<63:56>(v9128)
  t833 = extract<55:48>(v9128)
  t834 = extract<47:40>(v9128)
  t835 = extract<39:32>(v9128)
  t836 = extract<31:24>(v9128)
  t837 = extract<23:16>(v9128)
  t838 = extract<15:8>(v9128)
  t839 = extract<63:56>(v9165)
  t840 = extract<55:48>(v9165)
  t841 = extract<47:40>(v9165)
  t842 = extract<39:32>(v9165)
  t843 = extract<31:24>(v9165)
  t844 = extract<23:16>(v9165)
  t845 = extract<15:8>(v9165)
  t846 = extract<63:56>(v9198)
  t847 = extract<55:48>(v9198)
  t848 = extract<47:40>(v9198)
  t849 = extract<39:32>(v9198)
  t850 = extract<31:24>(v9198)
  t851 = extract<23:16>(v9198)
  t852 = extract<15:8>(v9198)
  t853 = extract<63:56>(v9231)
  t854 = extract<55:48>(v9231)
  t855 = extract<47:40>(v9231)
  t856 = extract<39:32>(v9231)
  t857 = extract<31:24>(v9231)
  t858 = extract<23:16>(v9231)
  t859 = extract<15:8>(v9231)
  t860 = extract<63:56>(v9264)
  t861 = extract<55:48>(v9264)
  t862 = extract<47:40>(v9264)
  t863 = extract<39:32>(v9264)
  t864 = extract<31:24>(v9264)
  t865 = extract<23:16>(v9264)
  t866 = extract<15:8>(v9264)
  t867 = extract<63:56>(v9297)
  t868 = extract<55:48>(v9297)
  t869 = extract<47:40>(v9297)
  t870 = extract<39:32>(v9297)
  t871 = extract<31:24>(v9297)
  t872 = extract<23:16>(v9297)
  t873 = extract<15:8>(v9297)
  t874 = extract<63:56>(v9312)
  t875 = extract<55:48>(v9312)
  t876 = extract<47:40>(v9312)
  t877 = extract<39:32>(v9312)
  t878 = extract<31:24>(v9312)
  t879 = extract<23:16>(v9312)
  t880 = extract<15:8>(v9312)
  t881 = extract<63:56>(v9495)
  t882 = extract<55:48>(v9495)
  t883 = extract<47:40>(v9495)
  t884 = extract<39:32>(v9495)
  t885 = extract<31:24>(v9495)
  t886 = extract<23:16>(v9495)
  t887 = extract<15:8>(v9495)
  t888 = extract<63:56>(v9485)
  t889 = extract<55:48>(v9485)
  t890 = extract<47:40>(v9485)
  t891 = extract<39:32>(v9485)
  t892 = extract<31:24>(v9485)
  t893 = extract<23:16>(v9485)
  t894 = extract<15:8>(v9485)
  t895 = extract<63:56>(v9616)
  t896 = extract<55:48>(v9616)
  t897 = extract<47:40>(v9616)
  t898 = extract<39:32>(v9616)
  t899 = extract<31:24>(v9616)
  t900 = extract<23:16>(v9616)
  t901 = extract<15:8>(v9616)
  t902 = extract<63:56>(v9637)
  t903 = extract<55:48>(v9637)
  t904 = extract<47:40>(v9637)
  t905 = extract<39:32>(v9637)
  t906 = extract<31:24>(v9637)
  t907 = extract<23:16>(v9637)
  t908 = extract<15:8>(v9637)
  t909 = extract<63:56>(v9712)
  t910 = extract<55:48>(v9712)
  t911 = extract<47:40>(v9712)
  t912 = extract<39:32>(v9712)
  t913 = extract<31:24>(v9712)
  t914 = extract<23:16>(v9712)
  t915 = extract<15:8>(v9712)
  t916 = extract<63:56>(v9902)
  t917 = extract<55:48>(v9902)
  t918 = extract<47:40>(v9902)
  t919 = extract<39:32>(v9902)
  t920 = extract<31:24>(v9902)
  t921 = extract<23:16>(v9902)
  t922 = extract<15:8>(v9902)
  t923 = extract<63:56>(v10147)
  t924 = extract<55:48>(v10147)
  t925 = extract<47:40>(v10147)
  t926 = extract<39:32>(v10147)
  t927 = extract<31:24>(v10147)
  t928 = extract<23:16>(v10147)
  t929 = extract<15:8>(v10147)
  t930 = extract<63:56>(v10186)
  t931 = extract<55:48>(v10186)
  t932 = extract<47:40>(v10186)
  t933 = extract<39:32>(v10186)
  t934 = extract<31:24>(v10186)
  t935 = extract<23:16>(v10186)
  t936 = extract<15:8>(v10186)
  t937 = extract<7:0>(v10399)
  t938 = (0x2 * extract<7:0>(v10399))
  t939 = (0x3 * extract<7:0>(v10399))
  t940 = (0x4 * extract<7:0>(v10399))
  t941 = (0x5 * extract<7:0>(v10399))
  t942 = (0x6 * extract<7:0>(v10399))
  t943 = (0x7 * extract<7:0>(v10399))
  t944 = (0x8 * extract<7:0>(v10399))
  t945 = (0x9 * extract<7:0>(v10399))
  t946 = (0xa * extract<7:0>(v10399))
  t947 = (0xb * extract<7:0>(v10399))
  t948 = (0xc * extract<7:0>(v10399))
  t949 = (0xd * extract<7:0>(v10399))
  t950 = (0xe * extract<7:0>(v10399))
  t951 = (0xf * extract<7:0>(v10399))
  t952 = (0x10 * extract<7:0>(v10399))
  t953 = (0x11 * extract<7:0>(v10399))
  t954 = (0x12 * extract<7:0>(v10399))
  t955 = (0x13 * extract<7:0>(v10399))
  t956 = (0x14 * extract<7:0>(v10399))
  t957 = (0x15 * extract<7:0>(v10399))
  t958 = (0x16 * extract<7:0>(v10399))
  t959 = (0x17 * extract<7:0>(v10399))
  t960 = (0x18 * extract<7:0>(v10399))
  t961 = (0x19 * extract<7:0>(v10399))
  t962 = (0x1a * extract<7:0>(v10399))
  t963 = (0x1b * extract<7:0>(v10399))
  t964 = (0x1c * extract<7:0>(v10399))
  t965 = (0x1d * extract<7:0>(v10399))
  t966 = (0x1e * extract<7:0>(v10399))
  t967 = (0x1f * extract<7:0>(v10399))
  t968 = (0x20 * extract<7:0>(v10399))
  t969 = (0x21 * extract<7:0>(v10399))
  t970 = (0x22 * extract<7:0>(v10399))
  t971 = (0x23 * extract<7:0>(v10399))
  t972 = (0x24 * extract<7:0>(v10399))
  t973 = (0x25 * extract<7:0>(v10399))
  t974 = (0x26 * extract<7:0>(v10399))
  t975 = (0x27 * extract<7:0>(v10399))
  t976 = (0x28 * extract<7:0>(v10399))
  t977 = (0x29 * extract<7:0>(v10399))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14132f90d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428b1c42: mov rbp, rsp
    rbp = v2770;

    // 0x1428b1c4c: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1428b1c67: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1428b1c79: mov rax, rdx
    rax = v2792;

    // 0x1428b1c7c: and rax, rsi
    rax = t1;

    // 0x1428b1c7f: lea rcx, [rdx + 0x1c]
    rcx = t2;

    // 0x1428b1c83: and rcx, rsi
    rcx = t3;

    // 0x1428b1c86: mov rsi, rdx
    rsi = v2792;

    // 0x1428b1c89: shr rsi, 0x26
    rsi = t4;

    // 0x1428b1c94: mov r15d, esi
    r15 = t5;

    // 0x1428b1c97: adc r15d, 0
    r15 = t6;

    // 0x1428b1c9b: shl r15, 0x26
    r15 = t7;

    // 0x1428b1c9f: or r15, rcx
    r15 = t8;

    // 0x1428b1cb3: imul rsi, r8
    rsi = t9;

    // 0x1428b1cc5: add rsi, rax
    rsi = v2907;

    // 0x1428b1cd9: imul rcx, r8
    rcx = t10;

    // 0x1428b1ce1: shr rcx, 0x3f
    rcx = t11;

    // 0x1428b1ceb: xor edi, ecx
    rdi = t12;

    // 0x1428b1ced: mov r9, rsi
    r9 = v2917;

    // 0x1428b1cf0: shr r9, 0x3f
    r9 = t13;

    // 0x1428b1cf6: xor bl, r9b
    rbx = t14;

    // 0x1428b1cf9: and bl, dil
    rbx = t15;

    // 0x1428b1d06: mov r11, rsi
    r11 = v2917;

    // 0x1428b1d09: xor r11, r10
    r11 = t16;

    // 0x1428b1d0c: imul r11, r10
    r11 = t17;

    // 0x1428b1d10: mov rcx, r11
    rcx = v3013;

    // 0x1428b1d13: shr rcx, 0x3c
    rcx = t18;

    // 0x1428b1d17: mov r8, r11
    r8 = v3013;

    // 0x1428b1d1a: shr r8, 0x20
    r8 = t19;

    // 0x1428b1d1e: shr r8, cl
    r8 = t20;

    // 0x1428b1d21: xor bl, r9b
    rbx = t21;

    // 0x1428b1d24: xor r8, r11
    r8 = t22;

    // 0x1428b1d27: imul r8, r10
    r8 = t23;

    // 0x1428b1d35: mov r10, rsi
    r10 = v2917;

    // 0x1428b1d38: xor r10, r9
    r10 = t24;

    // 0x1428b1d3b: imul r10, r9
    r10 = t25;

    // 0x1428b1d3f: mov rcx, r10
    rcx = v3071;

    // 0x1428b1d42: shr rcx, 0x3c
    rcx = t26;

    // 0x1428b1d46: mov r11, r10
    r11 = v3071;

    // 0x1428b1d49: shr r11, 0x20
    r11 = t27;

    // 0x1428b1d4d: shr r11, cl
    r11 = t28;

    // 0x1428b1d50: xor r11, r10
    r11 = t29;

    // 0x1428b1d53: imul r11, r9
    r11 = t30;

    // 0x1428b1d57: xor r11, r8
    r11 = t31;

    // 0x1428b1d64: xor r9, r11
    r9 = t32;

    // 0x1428b1d71: mov r11, rsi
    r11 = v2917;

    // 0x1428b1d74: xor r11, r10
    r11 = t33;

    // 0x1428b1d77: imul r11, r10
    r11 = t34;

    // 0x1428b1d7b: mov rcx, r11
    rcx = v3138;

    // 0x1428b1d7e: shr rcx, 0x3c
    rcx = t35;

    // 0x1428b1d82: mov r14, r11
    r14 = v3138;

    // 0x1428b1d85: shr r14, 0x20
    r14 = t36;

    // 0x1428b1d89: shr r14, cl
    r14 = t37;

    // 0x1428b1d8c: xor r14, r11
    r14 = t38;

    // 0x1428b1d8f: imul r14, r10
    r14 = t39;

    // 0x1428b1d93: xor r14, r8
    r14 = t40;

    // 0x1428b1da0: xor r10, r14
    r10 = t41;

    // 0x1428b1dad: xor rsi, r11
    rsi = t42;

    // 0x1428b1db0: imul rsi, r11
    rsi = t43;

    // 0x1428b1db4: mov rcx, rsi
    rcx = v3203;

    // 0x1428b1db7: shr rcx, 0x3c
    rcx = t44;

    // 0x1428b1dbb: mov r14, rsi
    r14 = v3203;

    // 0x1428b1dbe: shr r14, 0x20
    r14 = t45;

    // 0x1428b1dc2: shr r14, cl
    r14 = t46;

    // 0x1428b1dc5: or r10, r9
    r10 = t47;

    // 0x1428b1dc8: xor r14, rsi
    r14 = t48;

    // 0x1428b1dcb: imul r14, r11
    r14 = t49;

    // 0x1428b1dcf: xor r14, r8
    r14 = t50;

    // 0x1428b1ddc: xor rcx, r14
    rcx = t51;

    // 0x1428b1de3: sub rdx, r15
    rdx = t52;

    // 0x1428b1de6: mov rsi, rdx
    rsi = v3268;

    // 0x1428b1de9: or rcx, r10
    rcx = t53;

    // 0x1428b1dec: not bl
    rbx = t54;

    // 0x1428b1dee: setne cl
    rcx = t55;

    // 0x1428b1df1: and cl, bl
    rcx = t56;

    // 0x1428b1df3: xor al, cl
    rax = t57;

    // 0x1428b1df5: and al, dil
    rax = t58;

    // 0x1428b1df8: xor al, cl
    rax = t59;

    // 0x1428b1dfa: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1428b1e02: movzx eax, al
    rax = t60;

    // 0x1428b1e09: imul rsi, rax
    rsi = t61;

    // 0x1428b1e2a: sub rax, r15
    rax = t62;

    // 0x1428b1e2d: sub rax, rsi
    rax = t63;

    // 0x1428b1e30: imul rax, rcx
    rax = v3378;

    // 0x1428b1e38: mov rbx, rcx
    rbx = v3366;

    // 0x1428b1e60: mov rsi, rdx
    rsi = v3317;

    // 0x1428b1e6e: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1428b1e80: mov r8, rdx
    r8 = v3476;

    // 0x1428b1e83: xor r8, rdi
    r8 = t64;

    // 0x1428b1e86: imul r8, rdi
    r8 = t65;

    // 0x1428b1e8a: mov rcx, r8
    rcx = v3489;

    // 0x1428b1e8d: shr rcx, 0x3c
    rcx = t66;

    // 0x1428b1e91: mov rax, r8
    rax = v3489;

    // 0x1428b1e94: shr rax, 0x20
    rax = t67;

    // 0x1428b1e98: shr rax, cl
    rax = t68;

    // 0x1428b1ea5: mov r10, rdx
    r10 = v3476;

    // 0x1428b1ea8: xor r10, r9
    r10 = t69;

    // 0x1428b1eab: imul r10, r9
    r10 = t70;

    // 0x1428b1eaf: mov rcx, r10
    rcx = v3529;

    // 0x1428b1eb2: shr rcx, 0x3c
    rcx = t71;

    // 0x1428b1eb6: mov r11, r10
    r11 = v3529;

    // 0x1428b1eb9: shr r11, 0x20
    r11 = t72;

    // 0x1428b1ebd: shr r11, cl
    r11 = t73;

    // 0x1428b1ec0: xor rax, r8
    rax = t74;

    // 0x1428b1ec3: imul rax, rdi
    rax = t75;

    // 0x1428b1ec7: xor r11, r10
    r11 = t76;

    // 0x1428b1eca: imul r11, r9
    r11 = t77;

    // 0x1428b1ece: xor r11, rax
    r11 = t78;

    // 0x1428b1edb: xor r8, r11
    r8 = t79;

    // 0x1428b1ee8: mov r9, rdx
    r9 = v3476;

    // 0x1428b1eeb: xor r9, rdi
    r9 = t80;

    // 0x1428b1eee: imul r9, rdi
    r9 = t81;

    // 0x1428b1ef2: mov rcx, r9
    rcx = v3607;

    // 0x1428b1ef5: shr rcx, 0x3c
    rcx = t82;

    // 0x1428b1ef9: mov r10, r9
    r10 = v3607;

    // 0x1428b1efc: shr r10, 0x20
    r10 = t83;

    // 0x1428b1f00: shr r10, cl
    r10 = t84;

    // 0x1428b1f03: xor r10, r9
    r10 = t85;

    // 0x1428b1f06: imul r10, rdi
    r10 = t86;

    // 0x1428b1f11: xor r10, rax
    r10 = t87;

    // 0x1428b1f1e: xor rcx, r10
    rcx = t88;

    // 0x1428b1f21: mov rdi, rbx
    rdi = v3401;

    // 0x1428b1f2e: or rcx, r8
    rcx = t89;

    // 0x1428b1f31: sete bl
    rbx = t90;

    // 0x1428b1f3e: mov r9, rdx
    r9 = v3476;

    // 0x1428b1f41: xor r9, r8
    r9 = t91;

    // 0x1428b1f44: imul r9, r8
    r9 = t92;

    // 0x1428b1f48: mov rcx, r9
    rcx = v3718;

    // 0x1428b1f4b: shr rcx, 0x3c
    rcx = t93;

    // 0x1428b1f4f: mov r10, r9
    r10 = v3718;

    // 0x1428b1f52: shr r10, 0x20
    r10 = t94;

    // 0x1428b1f56: shr r10, cl
    r10 = t95;

    // 0x1428b1f59: xor r10, r9
    r10 = t96;

    // 0x1428b1f5c: imul r10, r8
    r10 = t97;

    // 0x1428b1f60: and bl, dil
    rbx = t98;

    // 0x1428b1f63: xor r10, rax
    r10 = t99;

    // 0x1428b1f78: sete al
    rax = t100;

    // 0x1428b1f7b: movzx ecx, bl
    rcx = t101;

    // 0x1428b1f7e: and eax, ecx
    rax = t102;

    // 0x1428b1f84: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1428b1f96: mov r9, rcx
    r9 = v3809;

    // 0x1428b1f99: mov r13, rcx
    r13 = v3809;

    // 0x1428b1f9c: xor r9, r8
    r9 = t103;

    // 0x1428b1f9f: imul r9, r8
    r9 = t104;

    // 0x1428b1fa3: mov rcx, r9
    rcx = v3824;

    // 0x1428b1fa6: shr rcx, 0x3c
    rcx = t105;

    // 0x1428b1faa: mov r14, r9
    r14 = v3824;

    // 0x1428b1fad: shr r14, 0x20
    r14 = t106;

    // 0x1428b1fb1: shr r14, cl
    r14 = t107;

    // 0x1428b1fbe: mov r11, r13
    r11 = v3815;

    // 0x1428b1fc1: xor r11, r10
    r11 = t108;

    // 0x1428b1fc4: imul r11, r10
    r11 = t109;

    // 0x1428b1fc8: mov rcx, r11
    rcx = v3864;

    // 0x1428b1fcb: shr rcx, 0x3c
    rcx = t110;

    // 0x1428b1fcf: mov rbx, r11
    rbx = v3864;

    // 0x1428b1fd2: shr rbx, 0x20
    rbx = t111;

    // 0x1428b1fd6: shr rbx, cl
    rbx = t112;

    // 0x1428b1fd9: xor r14, r9
    r14 = t113;

    // 0x1428b1fdc: imul r14, r8
    r14 = t114;

    // 0x1428b1fe0: xor rbx, r11
    rbx = t115;

    // 0x1428b1fe3: imul rbx, r10
    rbx = t116;

    // 0x1428b1fe7: xor rbx, r14
    rbx = t117;

    // 0x1428b1ff4: xor r8, rbx
    r8 = t118;

    // 0x1428b2008: mov r10, r13
    r10 = v3815;

    // 0x1428b200b: xor r10, r9
    r10 = t119;

    // 0x1428b200e: imul r10, r9
    r10 = t120;

    // 0x1428b2012: mov rcx, r10
    rcx = v3953;

    // 0x1428b2015: shr rcx, 0x3c
    rcx = t121;

    // 0x1428b2019: mov r11, r10
    r11 = v3953;

    // 0x1428b201c: shr r11, 0x20
    r11 = t122;

    // 0x1428b2020: shr r11, cl
    r11 = t123;

    // 0x1428b2023: xor r11, r10
    r11 = t124;

    // 0x1428b2026: imul r11, r9
    r11 = t125;

    // 0x1428b202a: xor r11, r14
    r11 = t126;

    // 0x1428b203e: xor r9, r11
    r9 = t127;

    // 0x1428b204b: mov r11, r13
    r11 = v3815;

    // 0x1428b204e: xor r11, r10
    r11 = t128;

    // 0x1428b2051: imul r11, r10
    r11 = t129;

    // 0x1428b2055: mov rcx, r11
    rcx = v4031;

    // 0x1428b2058: shr rcx, 0x3c
    rcx = t130;

    // 0x1428b205c: mov rbx, r11
    rbx = v4031;

    // 0x1428b205f: shr rbx, 0x20
    rbx = t131;

    // 0x1428b2063: shr rbx, cl
    rbx = t132;

    // 0x1428b2066: or r9, r8
    r9 = t133;

    // 0x1428b2069: xor rbx, r11
    rbx = t134;

    // 0x1428b206c: imul rbx, r10
    rbx = t135;

    // 0x1428b2070: xor rbx, r14
    rbx = t136;

    // 0x1428b207d: xor rcx, rbx
    rcx = t137;

    // 0x1428b2080: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3420;

    // 0x1428b2087: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3317;

    // 0x1428b2090: or rcx, r9
    rcx = t138;

    // 0x1428b2093: sete al
    rax = t139;

    // 0x1428b20a0: mov r14, rdx
    r14 = v3476;

    // 0x1428b20a3: mov r10, rdx
    r10 = v3476;

    // 0x1428b20a6: xor r10, r9
    r10 = t140;

    // 0x1428b20a9: imul r10, r9
    r10 = t141;

    // 0x1428b20ad: mov rcx, r10
    rcx = v4136;

    // 0x1428b20b0: shr rcx, 0x3c
    rcx = t142;

    // 0x1428b20b4: mov r13, r10
    r13 = v4136;

    // 0x1428b20b7: shr r13, 0x20
    r13 = t143;

    // 0x1428b20bb: shr r13, cl
    r13 = t144;

    // 0x1428b20be: xor r13, r10
    r13 = t145;

    // 0x1428b20cb: mov rbx, rdx
    rbx = v3476;

    // 0x1428b20ce: xor rbx, r11
    rbx = t146;

    // 0x1428b20d1: imul rbx, r11
    rbx = t147;

    // 0x1428b20d5: mov rcx, rbx
    rcx = v4183;

    // 0x1428b20d8: shr rcx, 0x3c
    rcx = t148;

    // 0x1428b20dc: mov r10, rbx
    r10 = v4183;

    // 0x1428b20df: shr r10, 0x20
    r10 = t149;

    // 0x1428b20e3: shr r10, cl
    r10 = t150;

    // 0x1428b20e6: imul r13, r9
    r13 = t151;

    // 0x1428b20ea: xor r10, rbx
    r10 = t152;

    // 0x1428b20ed: imul r10, r11
    r10 = t153;

    // 0x1428b20f1: xor r10, r13
    r10 = t154;

    // 0x1428b20fe: mov r11, rdx
    r11 = v3476;

    // 0x1428b2108: xor r11, r9
    r11 = t155;

    // 0x1428b210b: imul r11, r9
    r11 = t156;

    // 0x1428b210f: mov rcx, r11
    rcx = v4256;

    // 0x1428b2112: shr rcx, 0x3c
    rcx = t157;

    // 0x1428b2116: mov rbx, r11
    rbx = v4256;

    // 0x1428b2119: shr rbx, 0x20
    rbx = t158;

    // 0x1428b211d: shr rbx, cl
    rbx = t159;

    // 0x1428b212a: xor rcx, r10
    rcx = t160;

    // 0x1428b212d: xor rbx, r11
    rbx = t161;

    // 0x1428b2130: imul rbx, r9
    rbx = t162;

    // 0x1428b2134: xor rbx, r13
    rbx = t163;

    // 0x1428b2148: xor r9, rbx
    r9 = t164;

    // 0x1428b214b: and eax, esi
    rax = t165;

    // 0x1428b2151: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3463;

    // 0x1428b215a: or r9, rcx
    r9 = t166;

    // 0x1428b215d: sete r9b
    r9 = t167;

    // 0x1428b216b: mov r11, r14
    r11 = v4125;

    // 0x1428b216e: xor r11, r10
    r11 = t168;

    // 0x1428b2171: imul r11, r10
    r11 = t169;

    // 0x1428b2175: mov rcx, r11
    rcx = v4382;

    // 0x1428b2178: shr rcx, 0x3c
    rcx = t170;

    // 0x1428b217c: mov r14, r11
    r14 = v4382;

    // 0x1428b217f: shr r14, 0x20
    r14 = t171;

    // 0x1428b2183: shr r14, cl
    r14 = t172;

    // 0x1428b2186: xor r14, r11
    r14 = t173;

    // 0x1428b2189: imul r14, r10
    r14 = t174;

    // 0x1428b218d: and r9b, dl
    r9 = t175;

    // 0x1428b2190: xor r14, r13
    r14 = t176;

    // 0x1428b21a0: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3334;

    // 0x1428b21a4: lea rcx, [rcx + r15]
    rcx = t177;

    // 0x1428b21b1: sete sil
    rsi = t178;

    // 0x1428b21bb: mov r9, rsi
    r9 = v4467;

    // 0x1428b21c5: mov r15, qword ptr [rbp - 0x70]
    r15 = v3791;

    // 0x1428b21c9: or r15, rax
    r15 = t179;

    // 0x1428b21e9: mov rax, rdx
    rax = v4520;

    // 0x1428b21fd: mov rsi, rax
    rsi = v4535;

    // 0x1428b2200: or rsi, rdx
    rsi = v4566;

    // 0x1428b2203: or rsi, r9
    rsi = v4568;

    // 0x1428b2206: or rsi, r15
    rsi = t180;

    // 0x1428b2209: or rsi, qword ptr [rbp - 0x40]
    rsi = t181;

    // 0x1428b221e: imul rdx, rsi
    rdx = t182;

    // 0x1428b222c: add rsi, rdx
    rsi = t183;

    // 0x1428b223f: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1428b225c: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1428b2267: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1428b2273: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1428b2284: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1428b2293: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1428b229f: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1428b22ae: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1428b22bd: mov rax, qword ptr [rbp - 8]
    rax = v3386;

    // 0x1428b22c7: mov rcx, rsi
    rcx = v4653;

    // 0x1428b23a4: mov rax, qword ptr [rbp - 0x68]
    rax = v2792;

    // 0x1428b23a8: lea rdx, [rax + 0x20]
    rdx = t184;

    // 0x1428b23b6: and rdx, rax
    rdx = t185;

    // 0x1428b23bd: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2842;

    // 0x1428b23c1: adc esi, 0
    rsi = t186;

    // 0x1428b23c4: mov rax, qword ptr [rbp - 8]
    rax = v3386;

    // 0x1428b23c8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4448;

    // 0x1428b23cf: shl rsi, 0x26
    rsi = t187;

    // 0x1428b23d3: or rsi, rdx
    rsi = t188;

    // 0x1428b23da: sub rax, rsi
    rax = t189;

    // 0x1428b23dd: mov r12, qword ptr [rbp - 0x40]
    r12 = v3321;

    // 0x1428b23e1: imul rax, r12
    rax = t190;

    // 0x1428b23ec: sub rcx, rsi
    rcx = t191;

    // 0x1428b23ef: lea rdx, [rax + rsi]
    rdx = t192;

    // 0x1428b23f7: sub rcx, rax
    rcx = t193;

    // 0x1428b23fa: mov r13, qword ptr [rbp - 0x18]
    r13 = v3401;

    // 0x1428b23fe: imul rcx, r13
    rcx = v5232;

    // 0x1428b24dd: mov r14, qword ptr [rbp - 0x58]
    r14 = v3317;

    // 0x1428b24e8: mov r9, qword ptr [rbp - 0x100]
    r9 = v4698;

    // 0x1428b2503: imul rdx, r12
    rdx = t194;

    // 0x1428b2517: sub rsi, rdx
    rsi = t195;

    // 0x1428b2524: add rdi, rsi
    rdi = t196;

    // 0x1428b2527: imul rdi, r13
    rdi = v5683;

    // 0x1428b2538: sub rax, rdi
    rax = t197;

    // 0x1428b253b: sub rax, rdx
    rax = t198;

    // 0x1428b2541: add r15, rdx
    r15 = t199;

    // 0x1428b2544: add r15, rdi
    r15 = t200;

    // 0x1428b2547: mov r11, qword ptr [rbp - 0x20]
    r11 = v3420;

    // 0x1428b254b: imul rax, r11
    rax = v5721;

    // 0x1428b254f: add r15, rax
    r15 = t201;

    // 0x1428b2573: imul rax, r12
    rax = t202;

    // 0x1428b2584: lea rsi, [r15 + rax]
    rsi = t203;

    // 0x1428b2588: sub rdx, rsi
    rdx = t204;

    // 0x1428b2595: add rcx, rdx
    rcx = t205;

    // 0x1428b2598: imul rcx, r13
    rcx = v5830;

    // 0x1428b25a9: sub rdi, rsi
    rdi = t206;

    // 0x1428b25ac: sub rdi, rcx
    rdi = t207;

    // 0x1428b25b9: add rdx, rdi
    rdx = t208;

    // 0x1428b25c9: sub rdi, rsi
    rdi = t209;

    // 0x1428b25cc: imul rdx, r11
    rdx = v5869;

    // 0x1428b25d0: sub rdi, rcx
    rdi = t210;

    // 0x1428b25d3: sub rdi, rdx
    rdi = t211;

    // 0x1428b25e0: add rsi, rdi
    rsi = t212;

    // 0x1428b25e6: add r15, rax
    r15 = t213;

    // 0x1428b25e9: add r15, rcx
    r15 = t214;

    // 0x1428b25ec: add r15, rdx
    r15 = t215;

    // 0x1428b25f4: add r15, rsi
    r15 = v5948;

    // 0x1428b2628: imul rcx, r13
    rcx = v6007;

    // 0x1428b263c: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4638;

    // 0x1428b2643: mov rdx, r14
    rdx = v6048;

    // 0x1428b2649: mov rax, r14
    rax = v6048;

    // 0x1428b265a: mov rdi, rcx
    rdi = v6075;

    // 0x1428b2668: mov r8, rsi
    r8 = v6088;

    // 0x1428b2676: add r8, r13
    r8 = v6101;

    // 0x1428b2679: mov r9, r8
    r9 = v6105;

    // 0x1428b267c: add r8, rdi
    r8 = v6081;

    // 0x1428b26ca: mov r15, r14
    r15 = v6048;

    // 0x1428b26f1: mov rdx, rdi
    rdx = v6132;

    // 0x1428b2717: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5219;

    // 0x1428b271b: mov r8, qword ptr [rbp - 0x98]
    r8 = v5242;

    // 0x1428b27ad: mov r8, rcx
    r8 = v6618;

    // 0x1428b27c2: mov rsi, r14
    rsi = v6048;

    // 0x1428b27d3: mov rax, rsi
    rax = v6650;

    // 0x1428b27d9: mov rdi, rax
    rdi = v6661;

    // 0x1428b27e0: imul r15, qword ptr [rbp - 0x20]
    r15 = v6668;

    // 0x1428b2812: add rax, rdi
    rax = v6666;

    // 0x1428b2843: mov r9, rax
    r9 = v6727;

    // 0x1428b284a: mov rdi, rax
    rdi = v6727;

    // 0x1428b2895: mov r10, rax
    r10 = v6727;

    // 0x1428b291d: add rax, r11
    rax = v7146;

    // 0x1428b2920: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2938;

    // 0x1428b2924: mov rcx, rdi
    rcx = v7162;

    // 0x1428b2931: and rcx, rdx
    rcx = t216;

    // 0x1428b2934: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2792;

    // 0x1428b2938: add rsi, rdi
    rsi = t217;

    // 0x1428b293b: and rsi, rdx
    rsi = t218;

    // 0x1428b293e: mov rdx, rdi
    rdx = v7162;

    // 0x1428b2941: shr rdx, 0x26
    rdx = t219;

    // 0x1428b2948: adc edx, dword ptr [rbp - 0x38]
    rdx = t220;

    // 0x1428b294b: shl rdx, 0x26
    rdx = t221;

    // 0x1428b2953: sub rsi, rdi
    rsi = t222;

    // 0x1428b2956: add rsi, rdx
    rsi = t223;

    // 0x1428b2959: mov r13, qword ptr [rbp - 0x40]
    r13 = v3321;

    // 0x1428b295d: imul rsi, r13
    rsi = t224;

    // 0x1428b296b: sub r12, rsi
    r12 = t225;

    // 0x1428b296e: imul r12, qword ptr [rbp - 0x18]
    r12 = v7259;

    // 0x1428b2973: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4756;

    // 0x1428b299c: add rdi, rdx
    rdi = v7284;

    // 0x1428b299f: mov rcx, rdi
    rcx = v7301;

    // 0x1428b29e1: mov r11, qword ptr [rbp - 0x80]
    r11 = v5759;

    // 0x1428b2a2c: setne r11b
    r11 = t226;

    // 0x1428b2a78: sete r11b
    r11 = t227;

    // 0x1428b2a98: and r11b, bl
    r11 = t227;

    // 0x1428b2a9b: or r11b, r10b
    r11 = t227;

    // 0x1428b2aba: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5960;

    // 0x1428b2ac9: add rax, rsi
    rax = t228;

    // 0x1428b2ada: mov r12, qword ptr [rbp - 0x90]
    r12 = v3476;

    // 0x1428b2ae1: mov rax, r12
    rax = v7778;

    // 0x1428b2ae4: xor rax, rdx
    rax = t229;

    // 0x1428b2ae7: imul rax, rdx
    rax = t230;

    // 0x1428b2aeb: mov rcx, rax
    rcx = v7789;

    // 0x1428b2aee: shr rcx, 0x3c
    rcx = t231;

    // 0x1428b2af2: mov rsi, rax
    rsi = v7789;

    // 0x1428b2af5: shr rsi, 0x20
    rsi = t232;

    // 0x1428b2af9: shr rsi, cl
    rsi = t233;

    // 0x1428b2afc: xor rsi, rax
    rsi = t234;

    // 0x1428b2b09: mov r9, r12
    r9 = v7778;

    // 0x1428b2b0c: xor r9, rdi
    r9 = t235;

    // 0x1428b2b0f: imul r9, rdi
    r9 = t236;

    // 0x1428b2b13: mov rcx, r9
    rcx = v7836;

    // 0x1428b2b16: shr rcx, 0x3c
    rcx = t237;

    // 0x1428b2b1a: mov rax, r9
    rax = v7836;

    // 0x1428b2b1d: shr rax, 0x20
    rax = t238;

    // 0x1428b2b21: shr rax, cl
    rax = t239;

    // 0x1428b2b24: imul rsi, rdx
    rsi = t240;

    // 0x1428b2b28: xor rax, r9
    rax = t241;

    // 0x1428b2b2b: imul rax, rdi
    rax = t242;

    // 0x1428b2b2f: xor rsi, rax
    rsi = t243;

    // 0x1428b2b3c: mov r9, r12
    r9 = v7778;

    // 0x1428b2b3f: xor r9, rdi
    r9 = t244;

    // 0x1428b2b42: imul r9, rdi
    r9 = t245;

    // 0x1428b2b46: mov rcx, r9
    rcx = v7898;

    // 0x1428b2b49: shr rcx, 0x3c
    rcx = t246;

    // 0x1428b2b4d: mov r10, r9
    r10 = v7898;

    // 0x1428b2b50: shr r10, 0x20
    r10 = t247;

    // 0x1428b2b54: shr r10, cl
    r10 = t248;

    // 0x1428b2b61: add rdx, rsi
    rdx = t249;

    // 0x1428b2b64: xor r10, r9
    r10 = t250;

    // 0x1428b2b67: imul r10, rdi
    r10 = t251;

    // 0x1428b2b6b: xor r10, rax
    r10 = t252;

    // 0x1428b2b78: xor rdi, r10
    rdi = t253;

    // 0x1428b2b85: mov r9, r12
    r9 = v7778;

    // 0x1428b2b88: xor r9, rsi
    r9 = t254;

    // 0x1428b2b8b: imul r9, rsi
    r9 = t255;

    // 0x1428b2b8f: mov rcx, r9
    rcx = v7975;

    // 0x1428b2b92: shr rcx, 0x3c
    rcx = t256;

    // 0x1428b2b96: mov r10, r9
    r10 = v7975;

    // 0x1428b2b99: shr r10, 0x20
    r10 = t257;

    // 0x1428b2b9d: shr r10, cl
    r10 = t258;

    // 0x1428b2ba0: xor r10, r9
    r10 = t259;

    // 0x1428b2ba3: imul r10, rsi
    r10 = t260;

    // 0x1428b2ba7: xor r10, rax
    r10 = t261;

    // 0x1428b2bb4: xor rcx, r10
    rcx = t262;

    // 0x1428b2bb9: or rcx, rdi
    rcx = t263;

    // 0x1428b2bbc: sete sil
    rsi = t264;

    // 0x1428b2bca: mov r9, r12
    r9 = v7778;

    // 0x1428b2bcd: xor r9, rdi
    r9 = t265;

    // 0x1428b2bd0: imul r9, rdi
    r9 = t266;

    // 0x1428b2bd4: mov rcx, r9
    rcx = v8058;

    // 0x1428b2bd7: shr rcx, 0x3c
    rcx = t267;

    // 0x1428b2bdb: mov r10, r9
    r10 = v8058;

    // 0x1428b2bde: shr r10, 0x20
    r10 = t268;

    // 0x1428b2be2: shr r10, cl
    r10 = t269;

    // 0x1428b2be5: xor r10, r9
    r10 = t270;

    // 0x1428b2be8: imul r10, rdi
    r10 = t271;

    // 0x1428b2bec: xor r10, rax
    r10 = t272;

    // 0x1428b2c01: sete al
    rax = t273;

    // 0x1428b2c04: and eax, esi
    rax = t274;

    // 0x1428b2c0a: imul rdx, rax
    rdx = t275;

    // 0x1428b2c18: sub r8, rdx
    r8 = t276;

    // 0x1428b2c1b: imul r8, r13
    r8 = t277;

    // 0x1428b2c1f: add r8, rdx
    r8 = t278;

    // 0x1428b2c2c: mov rdx, r12
    rdx = v7778;

    // 0x1428b2c2f: xor rdx, rax
    rdx = t279;

    // 0x1428b2c32: imul rdx, rax
    rdx = t280;

    // 0x1428b2c36: mov rcx, rdx
    rcx = v8175;

    // 0x1428b2c39: shr rcx, 0x3c
    rcx = t281;

    // 0x1428b2c3d: mov r10, rdx
    r10 = v8175;

    // 0x1428b2c40: shr r10, 0x20
    r10 = t282;

    // 0x1428b2c44: shr r10, cl
    r10 = t283;

    // 0x1428b2c47: xor r10, rdx
    r10 = t284;

    // 0x1428b2c4a: imul r10, rax
    r10 = t285;

    // 0x1428b2c4e: xor r10, qword ptr [rbp - 0xa0]
    r10 = t286;

    // 0x1428b2c5f: imul rax, qword ptr [rbp - 0x128]
    rax = t287;

    // 0x1428b2c71: add rcx, rax
    rcx = t288;

    // 0x1428b2c7e: sub rsi, r8
    rsi = t289;

    // 0x1428b2c81: imul rsi, qword ptr [rbp - 0xe0]
    rsi = v8240;

    // 0x1428b2c93: add rax, r10
    rax = t290;

    // 0x1428b2c9a: sub r10, r8
    r10 = t291;

    // 0x1428b2c9d: sub r10, rsi
    r10 = t292;

    // 0x1428b2ca0: mov rax, qword ptr [rbp - 0xc0]
    rax = v3815;

    // 0x1428b2ca7: imul rcx, rax
    rcx = t293;

    // 0x1428b2cbc: xor rax, rdi
    rax = t294;

    // 0x1428b2cbf: imul rax, rdi
    rax = t295;

    // 0x1428b2cc3: mov rcx, rax
    rcx = v8315;

    // 0x1428b2cc6: shr rcx, 0x3c
    rcx = t296;

    // 0x1428b2cca: mov rbx, rax
    rbx = v8315;

    // 0x1428b2ccd: shr rbx, 0x20
    rbx = t297;

    // 0x1428b2cd1: shr rbx, cl
    rbx = t298;

    // 0x1428b2cde: add rdx, r10
    rdx = t299;

    // 0x1428b2ce1: xor rbx, rax
    rbx = t300;

    // 0x1428b2ce4: imul rbx, rdi
    rbx = t301;

    // 0x1428b2ce8: xor rbx, qword ptr [rbp - 0xb8]
    rbx = t302;

    // 0x1428b2cef: imul rdx, qword ptr [rbp - 0x70]
    rdx = t303;

    // 0x1428b2cf4: lea rax, [rsi + rdx]
    rax = t304;

    // 0x1428b2cf8: lea r9, [r8 + rax]
    r9 = t305;

    // 0x1428b2d06: sub rdi, r9
    rdi = t306;

    // 0x1428b2d09: imul rdi, qword ptr [rbp - 0x108]
    rdi = v8382;

    // 0x1428b2d11: mov rcx, rbx
    rcx = v8365;

    // 0x1428b2d14: sub rcx, r8
    rcx = t307;

    // 0x1428b2d17: sub rcx, rsi
    rcx = t308;

    // 0x1428b2d1a: sub rcx, rdx
    rcx = t309;

    // 0x1428b2d1d: sub rcx, rdi
    rcx = t310;

    // 0x1428b2d2a: add r10, rcx
    r10 = t311;

    // 0x1428b2d2d: imul r10, qword ptr [rbp - 0x60]
    r10 = t312;

    // 0x1428b2d32: lea r11, [rdi + r10]
    r11 = t313;

    // 0x1428b2d36: add r9, r11
    r9 = t314;

    // 0x1428b2d43: xor r12, r14
    r12 = t315;

    // 0x1428b2d46: imul r12, r14
    r12 = t316;

    // 0x1428b2d4a: mov rcx, r12
    rcx = v8461;

    // 0x1428b2d4d: shr rcx, 0x3c
    rcx = t317;

    // 0x1428b2d51: mov r15, r12
    r15 = v8461;

    // 0x1428b2d54: shr r15, 0x20
    r15 = t318;

    // 0x1428b2d58: shr r15, cl
    r15 = t319;

    // 0x1428b2d65: sub rcx, r9
    rcx = t320;

    // 0x1428b2d68: xor r15, r12
    r15 = t321;

    // 0x1428b2d6b: imul r15, r14
    r15 = t322;

    // 0x1428b2d6f: xor r15, qword ptr [rbp - 0xb0]
    r15 = t323;

    // 0x1428b2d76: sub r15, r8
    r15 = t324;

    // 0x1428b2d79: sub r15, rsi
    r15 = t325;

    // 0x1428b2d7c: sub r15, rdx
    r15 = t326;

    // 0x1428b2d7f: sub r15, rdi
    r15 = t327;

    // 0x1428b2d82: sub r15, r10
    r15 = t328;

    // 0x1428b2d8a: sub r15, rcx
    r15 = v8550;

    // 0x1428b2d97: add rdx, r15
    rdx = t329;

    // 0x1428b2d9a: add r8, qword ptr [rbp - 0x130]
    r8 = t330;

    // 0x1428b2da1: add r8, rax
    r8 = t331;

    // 0x1428b2da4: add r8, r11
    r8 = t332;

    // 0x1428b2da7: add r8, rcx
    r8 = v8596;

    // 0x1428b2dbc: add r8, rax
    r8 = t333;

    // 0x1428b2dbf: add r8, rdx
    r8 = v8618;

    // 0x1428b2dc6: mov rax, qword ptr [rbp - 0xd8]
    rax = v4535;

    // 0x1428b2dcd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8120;

    // 0x1428b2dd1: or rax, rcx
    rax = t334;

    // 0x1428b2dd4: or rax, qword ptr [rbp - 0xa8]
    rax = t335;

    // 0x1428b2ddb: mov rdx, rax
    rdx = v8656;

    // 0x1428b2df9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2792;

    // 0x1428b2dfd: mov rax, qword ptr [rbp - 0x30]
    rax = v2938;

    // 0x1428b2e01: sub rax, rsi
    rax = t336;

    // 0x1428b2e04: add r8, rax
    r8 = t337;

    // 0x1428b2e07: mov r9d, dword ptr [rbp - 0x118]
    r9 = t338;

    // 0x1428b2e0e: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4670;

    // 0x1428b2e15: sub r15, r9
    r15 = t339;

    // 0x1428b2e18: mov rdi, r13
    rdi = v7243;

    // 0x1428b2e1b: or rdx, r13
    rdx = t340;

    // 0x1428b2e2f: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4638;

    // 0x1428b2e36: mov r10, r12
    r10 = v8739;

    // 0x1428b2e47: mov rax, qword ptr [rbp - 0x18]
    rax = v7677;

    // 0x1428b2e4f: lea rdx, [rax + r10]
    rdx = v8749;

    // 0x1428b2e53: imul rdx, rcx
    rdx = t341;

    // 0x1428b2e5b: mov rax, r10
    rax = v8743;

    // 0x1428b2e5e: sub rax, rdx
    rax = t342;

    // 0x1428b2e61: add r11, rax
    r11 = t343;

    // 0x1428b2e64: imul r11, rdi
    r11 = t344;

    // 0x1428b2e68: imul r8, rcx
    r8 = t345;

    // 0x1428b2e6c: add r8, rsi
    r8 = t346;

    // 0x1428b2e76: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2818;

    // 0x1428b2e7d: sub rdx, r8
    rdx = t347;

    // 0x1428b2e91: add rsi, rdx
    rsi = t348;

    // 0x1428b2e94: imul rsi, rdi
    rsi = t349;

    // 0x1428b2e9f: mov r8, rdi
    r8 = v8717;

    // 0x1428b2eac: mov rdx, rcx
    rdx = v8647;

    // 0x1428b2eaf: imul r14, rcx
    r14 = t350;

    // 0x1428b2ebd: add rcx, r14
    rcx = t351;

    // 0x1428b2ec0: add rcx, 0xfe89
    rcx = t352;

    // 0x1428b2ec7: imul rcx, rdi
    rcx = t353;

    // 0x1428b2ecf: or r8, rdx
    r8 = t354;

    // 0x1428b2ed2: imul r8, r15
    r8 = t355;

    // 0x1428b2ed6: add r9, r8
    r9 = t356;

    // 0x1428b2edd: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7394;

    // 0x1428b2ee1: sub rdi, r9
    rdi = t357;

    // 0x1428b2ee4: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4507;

    // 0x1428b2eeb: imul rdi, rsi
    rdi = v8938;

    // 0x1428b2eef: add r8, rdi
    r8 = t358;

    // 0x1428b2ef2: sub r15, r8
    r15 = t359;

    // 0x1428b2ef5: mov r8, r15
    r8 = v8960;

    // 0x1428b2f09: mov rdx, r12
    rdx = v8739;

    // 0x1428b2f10: mov r12, qword ptr [rbp - 0x18]
    r12 = v8757;

    // 0x1428b2f14: sub r15, r12
    r15 = t360;

    // 0x1428b2f17: sub r15, r11
    r15 = t361;

    // 0x1428b2f1a: imul r15, rsi
    r15 = v8999;

    // 0x1428b2f1e: add r15, r11
    r15 = t362;

    // 0x1428b2f21: sub rax, r15
    rax = t363;

    // 0x1428b2f2e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6618;

    // 0x1428b2f36: lea r11, [rax + rcx]
    r11 = t364;

    // 0x1428b2f3a: add r9, rax
    r9 = t365;

    // 0x1428b2f3d: mov rax, qword ptr [rbp - 0x70]
    rax = v3791;

    // 0x1428b2f41: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8254;

    // 0x1428b2f45: imul rcx, rax
    rcx = t366;

    // 0x1428b2f4d: add rbx, qword ptr [rbp - 0x50]
    rbx = t367;

    // 0x1428b2f51: sub rbx, rcx
    rbx = t368;

    // 0x1428b2f5e: add rcx, rbx
    rcx = t369;

    // 0x1428b2f6f: sub rbx, r15
    rbx = t370;

    // 0x1428b2f72: sub rbx, r12
    rbx = t371;

    // 0x1428b2f75: imul rbx, rax
    rbx = t372;

    // 0x1428b2f79: mov rdx, rax
    rdx = v9045;

    // 0x1428b2f7c: sub r11, rbx
    r11 = t373;

    // 0x1428b2f7f: mov rax, qword ptr [rbp - 0x108]
    rax = v4520;

    // 0x1428b2f86: imul r11, rax
    r11 = v9118;

    // 0x1428b2f91: sub r9, rbx
    r9 = t374;

    // 0x1428b2f94: sub r9, r11
    r9 = t375;

    // 0x1428b2f97: mov r11, qword ptr [rbp - 0x60]
    r11 = v4333;

    // 0x1428b2f9b: imul r9, r11
    r9 = t376;

    // 0x1428b2f9f: imul rcx, r11
    rcx = t377;

    // 0x1428b2fa7: sub r14, qword ptr [rbp - 0x30]
    r14 = t378;

    // 0x1428b2fb5: add rcx, r14
    rcx = t379;

    // 0x1428b2fb8: imul rcx, rsi
    rcx = v9190;

    // 0x1428b2fc0: sub r14, rcx
    r14 = t380;

    // 0x1428b2fcd: add rcx, r14
    rcx = t381;

    // 0x1428b2fd0: imul rcx, rdx
    rcx = t382;

    // 0x1428b2fdb: sub r14, rcx
    r14 = t383;

    // 0x1428b2fe8: add rcx, r14
    rcx = t384;

    // 0x1428b2feb: imul rcx, rax
    rcx = v9256;

    // 0x1428b2ff6: sub r14, rcx
    r14 = t385;

    // 0x1428b3003: add rcx, r14
    rcx = t386;

    // 0x1428b3006: imul rcx, r11
    rcx = t387;

    // 0x1428b3011: or r11, rax
    r11 = t388;

    // 0x1428b3018: mov rcx, r8
    rcx = v8968;

    // 0x1428b301b: imul rcx, rdx
    rcx = t389;

    // 0x1428b301f: mov rax, qword ptr [rbp - 0x68]
    rax = v2792;

    // 0x1428b3023: mov r8, qword ptr [rbp - 0x80]
    r8 = v8917;

    // 0x1428b3027: sub rax, r8
    rax = t390;

    // 0x1428b302a: sub rax, rdi
    rax = t391;

    // 0x1428b302d: sub rax, rcx
    rax = t392;

    // 0x1428b3030: imul rax, r11
    rax = t393;

    // 0x1428b303e: mov r12, qword ptr [rbp - 0x58]
    r12 = v3317;

    // 0x1428b3045: mov rdx, rsi
    rdx = v9372;

    // 0x1428b3048: sub rdx, r8
    rdx = t394;

    // 0x1428b304b: sub rdx, rdi
    rdx = t395;

    // 0x1428b304e: sub rdx, rcx
    rdx = t396;

    // 0x1428b3051: sub rdx, rax
    rdx = t397;

    // 0x1428b3054: add rax, rcx
    rax = t398;

    // 0x1428b3057: add rdi, r8
    rdi = t399;

    // 0x1428b305a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8960;

    // 0x1428b3061: sub rcx, rax
    rcx = t400;

    // 0x1428b3064: add rdi, rax
    rdi = t401;

    // 0x1428b3071: add rdx, rax
    rdx = t402;

    // 0x1428b3074: mov r11, qword ptr [rbp - 0x48]
    r11 = v4553;

    // 0x1428b307c: sub rcx, rdx
    rcx = v9431;

    // 0x1428b307f: add rdi, rdx
    rdi = v9439;

    // 0x1428b3082: mov r8, qword ptr [rbp - 0x120]
    r8 = v4467;

    // 0x1428b308d: add rdi, rcx
    rdi = v9471;

    // 0x1428b3090: mov rax, qword ptr [rbp - 0x110]
    rax = v2673;

    // 0x1428b3097: mov rcx, qword ptr [rbp - 8]
    rcx = v8626;

    // 0x1428b30b6: mov rax, qword ptr [rbp - 0x118]
    rax = v4683;

    // 0x1428b30bd: mov r12, qword ptr [rbp - 0x38]
    r12 = v7394;

    // 0x1428b30c1: sub rax, r12
    rax = t403;

    // 0x1428b30c7: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8719;

    // 0x1428b30ce: imul rdi, rax
    rdi = t404;

    // 0x1428b30d2: sub rcx, rdi
    rcx = t405;

    // 0x1428b30df: add rdx, rcx
    rdx = t406;

    // 0x1428b30e2: lea rcx, [rdi + r12]
    rcx = t407;

    // 0x1428b30e6: sub rax, rdi
    rax = t408;

    // 0x1428b30ed: add rcx, rdx
    rcx = v9580;

    // 0x1428b30f0: sub rax, rdx
    rax = v9582;

    // 0x1428b30f7: mov r12, r8
    r12 = v9479;

    // 0x1428b30fa: add rax, rcx
    rax = v9594;

    // 0x1428b30fd: mov r8, qword ptr [rbp - 0x110]
    r8 = v2673;

    // 0x1428b3108: mov rax, qword ptr [rbp - 0xa0]
    rax = v8291;

    // 0x1428b3124: mov rax, qword ptr [rbp - 0x138]
    rax = v4724;

    // 0x1428b312b: sub rax, rdx
    rax = t409;

    // 0x1428b3138: add rdi, rax
    rdi = t410;

    // 0x1428b314d: mov rax, qword ptr [rbp - 0x128]
    rax = v4589;

    // 0x1428b3158: or rax, qword ptr [rbp - 0x28]
    rax = t411;

    // 0x1428b315c: imul rax, rdi
    rax = t412;

    // 0x1428b316d: add rdi, rax
    rdi = t413;

    // 0x1428b3177: sub r10, r15
    r10 = t370;

    // 0x1428b317a: add r10, qword ptr [rbp - 0x98]
    r10 = t414;

    // 0x1428b318c: mov rax, qword ptr [rbp - 0xf8]
    rax = v4756;

    // 0x1428b3193: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8757;

    // 0x1428b3197: add rax, rdx
    rax = v9760;

    // 0x1428b319a: add rax, r15
    rax = t415;

    // 0x1428b319d: sub r13, r15
    r13 = t370;

    // 0x1428b31a0: sub r10, rdx
    r10 = t416;

    // 0x1428b31a3: sub r13, rdx
    r13 = t417;

    // 0x1428b31a6: add rax, rbx
    rax = t418;

    // 0x1428b31a9: sub r10, rbx
    r10 = t419;

    // 0x1428b31ac: sub r13, rbx
    r13 = t420;

    // 0x1428b31af: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9128;

    // 0x1428b31b6: add rax, rdx
    rax = t421;

    // 0x1428b31b9: sub r10, rdx
    r10 = t422;

    // 0x1428b31bc: sub r13, rdx
    r13 = t423;

    // 0x1428b31bf: add rax, r9
    rax = t424;

    // 0x1428b31c2: sub r10, r9
    r10 = t425;

    // 0x1428b31c5: sub r13, r9
    r13 = t426;

    // 0x1428b31c8: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4553;

    // 0x1428b31d0: add rax, r10
    rax = v9852;

    // 0x1428b31d3: sub r13, r10
    r13 = v9868;

    // 0x1428b31da: add r13, rax
    r13 = v9882;

    // 0x1428b31e4: add rcx, qword ptr [rbp - 0x158]
    rcx = v2913;

    // 0x1428b31f2: mov rax, qword ptr [rbp - 0x148]
    rax = v4623;

    // 0x1428b320a: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4737;

    // 0x1428b3211: imul rax, rcx
    rax = t427;

    // 0x1428b3215: mov r11, qword ptr [rbp - 0xc0]
    r11 = v8798;

    // 0x1428b321c: sub rcx, r11
    rcx = t428;

    // 0x1428b321f: mov r10, qword ptr [rbp - 0xb8]
    r10 = v8848;

    // 0x1428b3226: sub rcx, r10
    rcx = t429;

    // 0x1428b3229: imul rcx, qword ptr [rbp - 0xe0]
    rcx = v9973;

    // 0x1428b3231: sub rax, r11
    rax = t430;

    // 0x1428b3234: sub rax, r10
    rax = t431;

    // 0x1428b3237: sub rax, rcx
    rax = t432;

    // 0x1428b323a: imul rax, qword ptr [rbp - 0x70]
    rax = t433;

    // 0x1428b323f: lea rdx, [r10 + rcx]
    rdx = t434;

    // 0x1428b3243: mov r9, qword ptr [rbp - 0xe8]
    r9 = v8819;

    // 0x1428b324a: sub r9, rdx
    r9 = t435;

    // 0x1428b324d: add rdx, r11
    rdx = t436;

    // 0x1428b3250: sub rsi, r11
    rsi = t437;

    // 0x1428b3253: sub rsi, r10
    rsi = t438;

    // 0x1428b3256: sub rsi, rcx
    rsi = t439;

    // 0x1428b3259: add rdx, rax
    rdx = t440;

    // 0x1428b325c: mov rcx, r9
    rcx = v10017;

    // 0x1428b325f: sub rcx, rax
    rcx = t441;

    // 0x1428b3262: sub rsi, rax
    rsi = t442;

    // 0x1428b3265: mov rax, qword ptr [rbp - 0x60]
    rax = v9312;

    // 0x1428b3269: imul rax, rcx
    rax = t443;

    // 0x1428b326d: sub rsi, rax
    rsi = t444;

    // 0x1428b327a: add rsi, r9
    rsi = t445;

    // 0x1428b327d: add rdx, rax
    rdx = t446;

    // 0x1428b3280: sub rcx, rax
    rcx = t447;

    // 0x1428b3287: add rdx, rsi
    rdx = v10107;

    // 0x1428b328a: sub rcx, rsi
    rcx = v10115;

    // 0x1428b3291: add rcx, rdx
    rcx = v10127;

    // 0x1428b329b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9049;

    // 0x1428b329f: add rcx, qword ptr [rbp - 0x130]
    rcx = t448;

    // 0x1428b32b0: add rax, rcx
    rax = t449;

    // 0x1428b32b3: add rax, qword ptr [rbp - 0x10]
    rax = t450;

    // 0x1428b32c8: imul rax, qword ptr [rbp - 0x28]
    rax = t451;

    // 0x1428b32cd: mov rsi, qword ptr [rbp - 0x90]
    rsi = v9297;

    // 0x1428b32d4: sub r14, rsi
    r14 = t452;

    // 0x1428b32e1: add rcx, r14
    rcx = t453;

    // 0x1428b32e8: sub r14, rcx
    r14 = v10213;

    // 0x1428b32f5: add rdx, r14
    rdx = t454;

    // 0x1428b32fc: add rax, qword ptr [rbp - 0x50]
    rax = t455;

    // 0x1428b3300: add rax, qword ptr [rbp - 0x30]
    rax = t456;

    // 0x1428b3304: add rax, qword ptr [rbp - 0x40]
    rax = t457;

    // 0x1428b3308: add rax, qword ptr [rbp - 0xb0]
    rax = t458;

    // 0x1428b330f: add rax, qword ptr [rbp - 0xa8]
    rax = t459;

    // 0x1428b3316: add rax, rsi
    rax = t460;

    // 0x1428b3319: add rax, rcx
    rax = v10297;

    // 0x1428b331c: add rax, rdx
    rax = v10305;

    // 0x1428b3329: add rcx, rax
    rcx = t461;

    // 0x1428b332c: add rcx, qword ptr [rbp - 8]
    rcx = t462;

    // 0x1428b3330: mov r12, r8
    r12 = v9624;

    // 0x1428b333a: pop rbp
    rbp = v2057;

    // 0x1403b6b52: mov rsp, r12
    rsp = v10339;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9485;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9616;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9637;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9712;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9902;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9921;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9940;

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
    rdx = v10147;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b6b62: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t463;
    *(uint8_t*)0x7fff001fee4e = t464;
    *(uint8_t*)0x7fff001fee4d = t465;
    *(uint8_t*)0x7fff001fee4c = t466;
    *(uint8_t*)0x7fff001fee4b = t467;
    *(uint8_t*)0x7fff001fee4a = t468;
    *(uint8_t*)0x7fff001fee49 = t469;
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
    *(uint8_t*)0x7fff001fee77 = t470;
    *(uint8_t*)0x7fff001fee76 = t471;
    *(uint8_t*)0x7fff001fee75 = t472;
    *(uint8_t*)0x7fff001fee74 = t473;
    *(uint8_t*)0x7fff001fee73 = t474;
    *(uint8_t*)0x7fff001fee72 = t475;
    *(uint8_t*)0x7fff001fee71 = t476;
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
    *(uint8_t*)0x7fff001fee97 = t477;
    *(uint8_t*)0x7fff001fee96 = t478;
    *(uint8_t*)0x7fff001fee95 = t479;
    *(uint8_t*)0x7fff001fee94 = t480;
    *(uint8_t*)0x7fff001fee93 = t481;
    *(uint8_t*)0x7fff001fee92 = t482;
    *(uint8_t*)0x7fff001fee91 = t483;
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
    *(uint8_t*)0x7fff001feecf = t484;
    *(uint8_t*)0x7fff001feece = t485;
    *(uint8_t*)0x7fff001feecd = t486;
    *(uint8_t*)0x7fff001feecc = t487;
    *(uint8_t*)0x7fff001feecb = t488;
    *(uint8_t*)0x7fff001feeca = t489;
    *(uint8_t*)0x7fff001feec9 = t490;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t491;
    *(uint8_t*)0x7fff001fee26 = t492;
    *(uint8_t*)0x7fff001fee25 = t493;
    *(uint8_t*)0x7fff001fee24 = t494;
    *(uint8_t*)0x7fff001fee23 = t495;
    *(uint8_t*)0x7fff001fee22 = t496;
    *(uint8_t*)0x7fff001fee21 = t497;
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
    *(uint8_t*)0x7fff001fef2f = t498;
    *(uint8_t*)0x7fff001fef2e = t499;
    *(uint8_t*)0x7fff001fef2d = t500;
    *(uint8_t*)0x7fff001fef2c = t501;
    *(uint8_t*)0x7fff001fef2b = t502;
    *(uint8_t*)0x7fff001fef2a = t503;
    *(uint8_t*)0x7fff001fef29 = t504;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t505;
    *(uint8_t*)0x7fff001fef3e = t506;
    *(uint8_t*)0x7fff001fef3d = t507;
    *(uint8_t*)0x7fff001fef3c = t508;
    *(uint8_t*)0x7fff001fef3b = t509;
    *(uint8_t*)0x7fff001fef3a = t510;
    *(uint8_t*)0x7fff001fef39 = t511;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t512;
    *(uint8_t*)0x7fff001fef46 = t513;
    *(uint8_t*)0x7fff001fef45 = t514;
    *(uint8_t*)0x7fff001fef44 = t515;
    *(uint8_t*)0x7fff001fef43 = t516;
    *(uint8_t*)0x7fff001fef42 = t517;
    *(uint8_t*)0x7fff001fef41 = t518;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t519;
    *(uint8_t*)0x7fff001fef66 = t520;
    *(uint8_t*)0x7fff001fef65 = t521;
    *(uint8_t*)0x7fff001fef64 = t522;
    *(uint8_t*)0x7fff001fef63 = t523;
    *(uint8_t*)0x7fff001fef62 = t524;
    *(uint8_t*)0x7fff001fef61 = t525;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t526;
    *(uint8_t*)0x7fff001fef96 = t527;
    *(uint8_t*)0x7fff001fef95 = t528;
    *(uint8_t*)0x7fff001fef94 = t529;
    *(uint8_t*)0x7fff001fef93 = t530;
    *(uint8_t*)0x7fff001fef92 = t531;
    *(uint8_t*)0x7fff001fef91 = t532;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t533;
    *(uint8_t*)0x7fff001fef9e = t534;
    *(uint8_t*)0x7fff001fef9d = t535;
    *(uint8_t*)0x7fff001fef9c = t536;
    *(uint8_t*)0x7fff001fef9b = t537;
    *(uint8_t*)0x7fff001fef9a = t538;
    *(uint8_t*)0x7fff001fef99 = t539;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t540;
    *(uint8_t*)0x7fff001fefb6 = t541;
    *(uint8_t*)0x7fff001fefb5 = t542;
    *(uint8_t*)0x7fff001fefb4 = t543;
    *(uint8_t*)0x7fff001fefb3 = t544;
    *(uint8_t*)0x7fff001fefb2 = t545;
    *(uint8_t*)0x7fff001fefb1 = t546;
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

    // 0x1404041e2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14132f91e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14132f92f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428b1c41: push rbp
    *(uint8_t*)0x7fff001fee37 = t519;
    *(uint8_t*)0x7fff001fee36 = t520;
    *(uint8_t*)0x7fff001fee35 = t521;
    *(uint8_t*)0x7fff001fee34 = t522;
    *(uint8_t*)0x7fff001fee33 = t523;
    *(uint8_t*)0x7fff001fee32 = t524;
    *(uint8_t*)0x7fff001fee31 = t525;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428b1c54: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t547;
    *(uint8_t*)0x7fff001fedce = t548;
    *(uint8_t*)0x7fff001fedcd = t549;
    *(uint8_t*)0x7fff001fedcc = t550;
    *(uint8_t*)0x7fff001fedcb = t551;
    *(uint8_t*)0x7fff001fedca = t552;
    *(uint8_t*)0x7fff001fedc9 = t553;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x1428b1c60: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2805;

    // 0x1428b1c8d: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t554;
    *(uint8_t*)0x7fff001fedfe = t555;
    *(uint8_t*)0x7fff001fedfd = t556;
    *(uint8_t*)0x7fff001fedfc = t557;
    *(uint8_t*)0x7fff001fedfb = t558;
    *(uint8_t*)0x7fff001fedfa = t559;
    *(uint8_t*)0x7fff001fedf9 = t560;
    *(uint64_t*)0x7fff001fedf8 = v2842;

    // 0x1428b1c91: cmp rcx, rax
    *(bytes<0>*)<sym> = t561;

    // 0x1428b1c94: mov r15d, esi
    *(bytes<0>*)<sym> = t562;

    // 0x1428b1c97: adc r15d, 0
    *(bytes<0>*)<sym> = t563;

    // 0x1428b1cac: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t564;
    *(uint8_t*)0x7fff001fed4e = t565;
    *(uint8_t*)0x7fff001fed4d = t566;
    *(uint8_t*)0x7fff001fed4c = t567;
    *(uint8_t*)0x7fff001fed4b = t568;
    *(uint8_t*)0x7fff001fed4a = t569;
    *(uint8_t*)0x7fff001fed49 = t570;
    *(uint64_t*)0x7fff001fed48 = v2818;

    // 0x1428b1cc8: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2913;

    // 0x1428b1cdd: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t571;
    *(uint8_t*)0x7fff001fee06 = t572;
    *(uint8_t*)0x7fff001fee05 = t573;
    *(uint8_t*)0x7fff001fee04 = t574;
    *(uint8_t*)0x7fff001fee03 = t575;
    *(uint8_t*)0x7fff001fee02 = t576;
    *(uint8_t*)0x7fff001fee01 = t577;
    *(uint64_t*)0x7fff001fee00 = v2938;

    // 0x1428b1ceb: xor edi, ecx
    *(bytes<0>*)<sym> = t578;

    // 0x1428b1e02: movzx eax, al
    *(bytes<0>*)<sym> = t579;
    *(bytes<0>*)<sym> = t580;

    // 0x1428b1e05: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t581;
    *(uint8_t*)0x7fff001fedf6 = t582;
    *(uint8_t*)0x7fff001fedf5 = t583;
    *(uint8_t*)0x7fff001fedf4 = t584;
    *(uint8_t*)0x7fff001fedf3 = t585;
    *(uint8_t*)0x7fff001fedf2 = t586;
    *(uint8_t*)0x7fff001fedf1 = t587;
    *(uint64_t*)0x7fff001fedf0 = v3321;

    // 0x1428b1e0d: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t588;
    *(uint8_t*)0x7fff001fede6 = t589;
    *(uint8_t*)0x7fff001fede5 = t590;
    *(uint8_t*)0x7fff001fede4 = t591;
    *(uint8_t*)0x7fff001fede3 = t592;
    *(uint8_t*)0x7fff001fede2 = t593;
    *(uint8_t*)0x7fff001fede1 = t594;
    *(uint64_t*)0x7fff001fede0 = v3334;

    // 0x1428b1e1d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1deba5b3ce1fb9cc;

    // 0x1428b1e34: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t595;
    *(uint8_t*)0x7fff001fee2e = t596;
    *(uint8_t*)0x7fff001fee2d = t597;
    *(uint8_t*)0x7fff001fee2c = t598;
    *(uint8_t*)0x7fff001fee2b = t599;
    *(uint8_t*)0x7fff001fee2a = t600;
    *(uint8_t*)0x7fff001fee29 = t601;
    *(uint64_t*)0x7fff001fee28 = v3386;

    // 0x1428b1e47: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9479e8683c0474e;

    // 0x1428b1e4d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3420;

    // 0x1428b1e5d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xafd417fbe49dff54;

    // 0x1428b1e63: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x75;
    *(uint8_t*)0x7fff001fedde = 0x26;
    *(uint8_t*)0x7fff001feddd = 0xb5;
    *(uint8_t*)0x7fff001feddc = 0x13;
    *(uint8_t*)0x7fff001feddb = 0x67;
    *(uint8_t*)0x7fff001fedda = 0xb8;
    *(uint8_t*)0x7fff001fedd9 = 0x5f;
    *(uint64_t*)0x7fff001fedd8 = v3317;

    // 0x1428b1e6a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3463;

    // 0x1428b1f0a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t602;
    *(uint8_t*)0x7fff001fed96 = t603;
    *(uint8_t*)0x7fff001fed95 = t604;
    *(uint8_t*)0x7fff001fed94 = t605;
    *(uint8_t*)0x7fff001fed93 = t606;
    *(uint8_t*)0x7fff001fed92 = t607;
    *(uint8_t*)0x7fff001fed91 = t608;
    *(uint64_t*)0x7fff001fed90 = v3565;

    // 0x1428b1f24: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3401;

    // 0x1428b1f70: cmp r10, rcx
    *(bytes<0>*)<sym> = t609;

    // 0x1428b1f7b: movzx ecx, bl
    *(bytes<0>*)<sym> = t610;
    *(bytes<0>*)<sym> = t611;

    // 0x1428b1f7e: and eax, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x1428b1f80: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t613;
    *(uint8_t*)0x7fff001fedc6 = t614;
    *(uint8_t*)0x7fff001fedc5 = t615;
    *(uint8_t*)0x7fff001fedc4 = t616;
    *(uint8_t*)0x7fff001fedc3 = t617;
    *(uint8_t*)0x7fff001fedc2 = t618;
    *(uint8_t*)0x7fff001fedc1 = t619;
    *(uint64_t*)0x7fff001fedc0 = v3791;

    // 0x1428b2001: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t620;
    *(uint8_t*)0x7fff001fed76 = t621;
    *(uint8_t*)0x7fff001fed75 = t622;
    *(uint8_t*)0x7fff001fed74 = t623;
    *(uint8_t*)0x7fff001fed73 = t624;
    *(uint8_t*)0x7fff001fed72 = t625;
    *(uint8_t*)0x7fff001fed71 = t626;
    *(uint64_t*)0x7fff001fed70 = v3815;

    // 0x1428b202d: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t627;
    *(uint8_t*)0x7fff001fed7e = t628;
    *(uint8_t*)0x7fff001fed7d = t629;
    *(uint8_t*)0x7fff001fed7c = t630;
    *(uint8_t*)0x7fff001fed7b = t631;
    *(uint8_t*)0x7fff001fed7a = t632;
    *(uint8_t*)0x7fff001fed79 = t633;
    *(uint64_t*)0x7fff001fed78 = v3900;

    // 0x1428b2101: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t634;
    *(uint8_t*)0x7fff001feda6 = t635;
    *(uint8_t*)0x7fff001feda5 = t636;
    *(uint8_t*)0x7fff001feda4 = t637;
    *(uint8_t*)0x7fff001feda3 = t638;
    *(uint8_t*)0x7fff001feda2 = t639;
    *(uint8_t*)0x7fff001feda1 = t640;
    *(uint64_t*)0x7fff001feda0 = v3476;

    // 0x1428b2137: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t641;
    *(uint8_t*)0x7fff001fed86 = t642;
    *(uint8_t*)0x7fff001fed85 = t643;
    *(uint8_t*)0x7fff001fed84 = t644;
    *(uint8_t*)0x7fff001fed83 = t645;
    *(uint8_t*)0x7fff001fed82 = t646;
    *(uint8_t*)0x7fff001fed81 = t647;
    *(uint64_t*)0x7fff001fed80 = v4212;

    // 0x1428b214b: and eax, esi
    *(bytes<0>*)<sym> = t648;

    // 0x1428b214d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t649;
    *(uint8_t*)0x7fff001fedd6 = t650;
    *(uint8_t*)0x7fff001fedd5 = t651;
    *(uint8_t*)0x7fff001fedd4 = t652;
    *(uint8_t*)0x7fff001fedd3 = t653;
    *(uint8_t*)0x7fff001fedd2 = t654;
    *(uint8_t*)0x7fff001fedd1 = t655;
    *(uint64_t*)0x7fff001fedd0 = v4333;

    // 0x1428b219d: cmp r14, rcx
    *(bytes<0>*)<sym> = t656;

    // 0x1428b21a8: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t657;
    *(uint8_t*)0x7fff001fee26 = t658;
    *(uint8_t*)0x7fff001fee25 = t659;
    *(uint8_t*)0x7fff001fee24 = t660;
    *(uint8_t*)0x7fff001fee23 = t661;
    *(uint8_t*)0x7fff001fee22 = t662;
    *(uint8_t*)0x7fff001fee21 = t663;
    *(uint64_t*)0x7fff001fee20 = v4448;

    // 0x1428b21be: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4467;

    // 0x1428b21cc: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t664;
    *(uint8_t*)0x7fff001fed8e = t665;
    *(uint8_t*)0x7fff001fed8d = t666;
    *(uint8_t*)0x7fff001fed8c = t667;
    *(uint8_t*)0x7fff001fed8b = t668;
    *(uint8_t*)0x7fff001fed8a = t669;
    *(uint8_t*)0x7fff001fed89 = t670;
    *(uint64_t*)0x7fff001fed88 = v4489;

    // 0x1428b21d7: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4507;

    // 0x1428b21e2: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4520;

    // 0x1428b21ef: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4535;

    // 0x1428b21f9: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4553;

    // 0x1428b220d: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t671;
    *(uint8_t*)0x7fff001fed0e = t672;
    *(uint8_t*)0x7fff001fed0d = t673;
    *(uint8_t*)0x7fff001fed0c = t674;
    *(uint8_t*)0x7fff001fed0b = t675;
    *(uint8_t*)0x7fff001fed0a = t676;
    *(uint8_t*)0x7fff001fed09 = t677;
    *(uint64_t*)0x7fff001fed08 = v4589;

    // 0x1428b2238: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4623;

    // 0x1428b2247: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4638;

    // 0x1428b2260: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x8a;
    *(uint8_t*)0x7fff001fed06 = 0xa2;
    *(uint8_t*)0x7fff001fed05 = 0xa1;
    *(uint8_t*)0x7fff001fed04 = 0xba;
    *(uint8_t*)0x7fff001fed03 = 0x25;
    *(uint8_t*)0x7fff001fed02 = 0x9c;
    *(uint8_t*)0x7fff001fed01 = 0x94;
    *(uint64_t*)0x7fff001fed00 = v4657;

    // 0x1428b226c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t678;
    *(uint8_t*)0x7fff001fed66 = t679;
    *(uint8_t*)0x7fff001fed65 = t680;
    *(uint8_t*)0x7fff001fed64 = t681;
    *(uint8_t*)0x7fff001fed63 = t682;
    *(uint8_t*)0x7fff001fed62 = t683;
    *(uint8_t*)0x7fff001fed61 = t684;
    *(uint64_t*)0x7fff001fed60 = v4670;

    // 0x1428b2278: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t685;
    *(uint8_t*)0x7fff001fed1e = t686;
    *(uint8_t*)0x7fff001fed1d = t687;
    *(uint8_t*)0x7fff001fed1c = t688;
    *(uint8_t*)0x7fff001fed1b = t689;
    *(uint8_t*)0x7fff001fed1a = t690;
    *(uint8_t*)0x7fff001fed19 = t691;
    *(uint64_t*)0x7fff001fed18 = v4683;

    // 0x1428b228c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v4698;

    // 0x1428b229b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v4711;

    // 0x1428b22a7: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t692;
    *(uint8_t*)0x7fff001fecfe = t693;
    *(uint8_t*)0x7fff001fecfd = t694;
    *(uint8_t*)0x7fff001fecfc = t695;
    *(uint8_t*)0x7fff001fecfb = t696;
    *(uint8_t*)0x7fff001fecfa = t697;
    *(uint8_t*)0x7fff001fecf9 = t698;
    *(uint64_t*)0x7fff001fecf8 = v4724;

    // 0x1428b22b6: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t699;
    *(uint8_t*)0x7fff001fecf6 = t700;
    *(uint8_t*)0x7fff001fecf5 = t701;
    *(uint8_t*)0x7fff001fecf4 = t702;
    *(uint8_t*)0x7fff001fecf3 = t703;
    *(uint8_t*)0x7fff001fecf2 = t704;
    *(uint8_t*)0x7fff001fecf1 = t705;
    *(uint64_t*)0x7fff001fecf0 = v4737;

    // 0x1428b22d1: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x1428b2300: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4756;

    // 0x1428b2316: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b2320: cmp r11w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b234f: cmp r15w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b235a: test r14d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b236b: cmp r13w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b2378: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b23b9: cmp rdx, 0x20
    *(bytes<0>*)<sym> = t706;

    // 0x1428b23c1: adc esi, 0
    *(bytes<0>*)<sym> = t707;

    // 0x1428b23f3: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t708;
    *(uint8_t*)0x7fff001fee26 = t709;
    *(uint8_t*)0x7fff001fee25 = t710;
    *(uint8_t*)0x7fff001fee24 = t711;
    *(uint8_t*)0x7fff001fee23 = t712;
    *(uint8_t*)0x7fff001fee22 = t713;
    *(uint8_t*)0x7fff001fee21 = t714;
    *(uint64_t*)0x7fff001fee20 = v5219;

    // 0x1428b2402: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t715;
    *(uint8_t*)0x7fff001fed9e = t716;
    *(uint8_t*)0x7fff001fed9d = t717;
    *(uint8_t*)0x7fff001fed9c = t718;
    *(uint8_t*)0x7fff001fed9b = t719;
    *(uint8_t*)0x7fff001fed9a = t720;
    *(uint8_t*)0x7fff001fed99 = t721;
    *(uint64_t*)0x7fff001fed98 = v5242;

    // 0x1428b244a: cmp cx, r14w
    *(bytes<0>*)<sym> = 0xfc00;

    // 0x1428b2453: cmp si, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b2481: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b248c: test r9d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b249d: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b24a9: test edx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b2552: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t722;
    *(uint8_t*)0x7fff001fedb6 = t723;
    *(uint8_t*)0x7fff001fedb5 = t724;
    *(uint8_t*)0x7fff001fedb4 = t725;
    *(uint8_t*)0x7fff001fedb3 = t726;
    *(uint8_t*)0x7fff001fedb2 = t727;
    *(uint8_t*)0x7fff001fedb1 = t728;
    *(uint64_t*)0x7fff001fedb0 = v5759;

    // 0x1428b25f7: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t729;
    *(uint8_t*)0x7fff001fedae = t730;
    *(uint8_t*)0x7fff001fedad = t731;
    *(uint8_t*)0x7fff001fedac = t732;
    *(uint8_t*)0x7fff001fedab = t733;
    *(uint8_t*)0x7fff001fedaa = t734;
    *(uint8_t*)0x7fff001feda9 = t735;
    *(uint64_t*)0x7fff001feda8 = v5960;

    // 0x1428b2633: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6027;

    // 0x1428b26bd: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b26fa: cmp r13, r9
    *(bytes<0>*)<sym> = v6101;

    // 0x1428b2700: cmp rdi, r9
    *(bytes<0>*)<sym> = v6132;

    // 0x1428b2711: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b2722: mov dword ptr [r8 + rsi], ebx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint32_t*)0x7fff001fed40 = 0x400;

    // 0x1428b275e: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b276a: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b2773: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b277d: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b27b0: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6618;

    // 0x1428b2859: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b2862: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b28ab: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b28bb: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b28c6: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b28fa: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x84;
    *(uint8_t*)0x7fff001fed9e = 0x3e;
    *(uint8_t*)0x7fff001fed9d = 0x5;
    *(uint8_t*)0x7fff001fed9c = 0x99;
    *(uint8_t*)0x7fff001fed9b = 0x25;
    *(uint8_t*)0x7fff001fed9a = 0xcd;
    *(uint8_t*)0x7fff001fed99 = 0x80;
    *(uint64_t*)0x7fff001fed98 = v7098;

    // 0x1428b2945: cmp rsi, rcx
    *(bytes<0>*)<sym> = t736;

    // 0x1428b2948: adc edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t737;

    // 0x1428b29bf: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b29d4: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b29e9: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v7394;

    // 0x1428b29f0: test r9d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b2a29: cmp cl, 7
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1428b2a30: cmp r10b, bl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1428b2a36: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1428b2a59: cmp r14b, 3
    *(bytes<0>*)<sym> = 0x2;

    // 0x1428b2a61: test r9b, r9b
    *(bytes<0>*)<sym> = 0x2;

    // 0x1428b2a6e: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x1428b2a75: cmp bl, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x1428b2a94: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v7677;

    // 0x1428b2ac1: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v7154;

    // 0x1428b2acc: mov byte ptr [r12 + rax], dl
    *(uint8_t*)0x7fff001fed40 = 0xb7;

    // 0x1428b2bf9: cmp r10, rax
    *(bytes<0>*)<sym> = t738;

    // 0x1428b2c04: and eax, esi
    *(bytes<0>*)<sym> = t739;

    // 0x1428b2c06: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t740;
    *(uint8_t*)0x7fff001fee0e = t741;
    *(uint8_t*)0x7fff001fee0d = t742;
    *(uint8_t*)0x7fff001fee0c = t743;
    *(uint8_t*)0x7fff001fee0b = t744;
    *(uint8_t*)0x7fff001fee0a = t745;
    *(uint8_t*)0x7fff001fee09 = t746;
    *(uint64_t*)0x7fff001fee08 = v8120;

    // 0x1428b2c96: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t747;
    *(uint8_t*)0x7fff001fee16 = t748;
    *(uint8_t*)0x7fff001fee15 = t749;
    *(uint8_t*)0x7fff001fee14 = t750;
    *(uint8_t*)0x7fff001fee13 = t751;
    *(uint8_t*)0x7fff001fee12 = t752;
    *(uint8_t*)0x7fff001fee11 = t753;
    *(uint64_t*)0x7fff001fee10 = v8254;

    // 0x1428b2cab: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t754;
    *(uint8_t*)0x7fff001fed96 = t755;
    *(uint8_t*)0x7fff001fed95 = t756;
    *(uint8_t*)0x7fff001fed94 = t757;
    *(uint8_t*)0x7fff001fed93 = t758;
    *(uint8_t*)0x7fff001fed92 = t759;
    *(uint8_t*)0x7fff001fed91 = t760;
    *(uint64_t*)0x7fff001fed90 = v8291;

    // 0x1428b2dc2: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t761;
    *(uint8_t*)0x7fff001fee2e = t762;
    *(uint8_t*)0x7fff001fee2d = t763;
    *(uint8_t*)0x7fff001fee2c = t764;
    *(uint8_t*)0x7fff001fee2b = t765;
    *(uint8_t*)0x7fff001fee2a = t766;
    *(uint8_t*)0x7fff001fee29 = t767;
    *(uint64_t*)0x7fff001fee28 = v8626;

    // 0x1428b2e07: mov r9d, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t768;

    // 0x1428b2e1e: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t769;
    *(uint8_t*)0x7fff001fed5e = t770;
    *(uint8_t*)0x7fff001fed5d = t771;
    *(uint8_t*)0x7fff001fed5c = t772;
    *(uint8_t*)0x7fff001fed5b = t773;
    *(uint8_t*)0x7fff001fed5a = t774;
    *(uint8_t*)0x7fff001fed59 = t775;
    *(uint64_t*)0x7fff001fed58 = v8719;

    // 0x1428b2e57: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t776;
    *(uint8_t*)0x7fff001fee1e = t777;
    *(uint8_t*)0x7fff001fee1d = t778;
    *(uint8_t*)0x7fff001fee1c = t779;
    *(uint8_t*)0x7fff001fee1b = t780;
    *(uint8_t*)0x7fff001fee1a = t781;
    *(uint8_t*)0x7fff001fee19 = t782;
    *(uint64_t*)0x7fff001fee18 = v8757;

    // 0x1428b2e6f: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t783;
    *(uint8_t*)0x7fff001fed76 = t784;
    *(uint8_t*)0x7fff001fed75 = t785;
    *(uint8_t*)0x7fff001fed74 = t786;
    *(uint8_t*)0x7fff001fed73 = t787;
    *(uint8_t*)0x7fff001fed72 = t788;
    *(uint8_t*)0x7fff001fed71 = t789;
    *(uint64_t*)0x7fff001fed70 = v8798;

    // 0x1428b2e80: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t790;
    *(uint8_t*)0x7fff001fed4e = t791;
    *(uint8_t*)0x7fff001fed4d = t792;
    *(uint8_t*)0x7fff001fed4c = t793;
    *(uint8_t*)0x7fff001fed4b = t794;
    *(uint8_t*)0x7fff001fed4a = t795;
    *(uint8_t*)0x7fff001fed49 = t796;
    *(uint64_t*)0x7fff001fed48 = v8819;

    // 0x1428b2e98: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t797;
    *(uint8_t*)0x7fff001fed7e = t798;
    *(uint8_t*)0x7fff001fed7d = t799;
    *(uint8_t*)0x7fff001fed7c = t800;
    *(uint8_t*)0x7fff001fed7b = t801;
    *(uint8_t*)0x7fff001fed7a = t802;
    *(uint8_t*)0x7fff001fed79 = t803;
    *(uint64_t*)0x7fff001fed78 = v8848;

    // 0x1428b2ecb: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t804;
    *(uint8_t*)0x7fff001fee06 = t805;
    *(uint8_t*)0x7fff001fee05 = t806;
    *(uint8_t*)0x7fff001fee04 = t807;
    *(uint8_t*)0x7fff001fee03 = t808;
    *(uint8_t*)0x7fff001fee02 = t809;
    *(uint8_t*)0x7fff001fee01 = t810;
    *(uint64_t*)0x7fff001fee00 = v8891;

    // 0x1428b2ed9: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t811;
    *(uint8_t*)0x7fff001fedb6 = t812;
    *(uint8_t*)0x7fff001fedb5 = t813;
    *(uint8_t*)0x7fff001fedb4 = t814;
    *(uint8_t*)0x7fff001fedb3 = t815;
    *(uint8_t*)0x7fff001fedb2 = t816;
    *(uint8_t*)0x7fff001fedb1 = t817;
    *(uint64_t*)0x7fff001fedb0 = v8917;

    // 0x1428b2ef8: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t818;
    *(uint8_t*)0x7fff001fed66 = t819;
    *(uint8_t*)0x7fff001fed65 = t820;
    *(uint8_t*)0x7fff001fed64 = t821;
    *(uint8_t*)0x7fff001fed63 = t822;
    *(uint8_t*)0x7fff001fed62 = t823;
    *(uint8_t*)0x7fff001fed61 = t824;
    *(uint64_t*)0x7fff001fed60 = v8960;

    // 0x1428b2f49: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t825;
    *(uint8_t*)0x7fff001fee16 = t826;
    *(uint8_t*)0x7fff001fee15 = t827;
    *(uint8_t*)0x7fff001fee14 = t828;
    *(uint8_t*)0x7fff001fee13 = t829;
    *(uint8_t*)0x7fff001fee12 = t830;
    *(uint8_t*)0x7fff001fee11 = t831;
    *(uint64_t*)0x7fff001fee10 = v9049;

    // 0x1428b2f8a: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t832;
    *(uint8_t*)0x7fff001fedae = t833;
    *(uint8_t*)0x7fff001fedad = t834;
    *(uint8_t*)0x7fff001fedac = t835;
    *(uint8_t*)0x7fff001fedab = t836;
    *(uint8_t*)0x7fff001fedaa = t837;
    *(uint8_t*)0x7fff001feda9 = t838;
    *(uint64_t*)0x7fff001feda8 = v9128;

    // 0x1428b2fa3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t839;
    *(uint8_t*)0x7fff001fee26 = t840;
    *(uint8_t*)0x7fff001fee25 = t841;
    *(uint8_t*)0x7fff001fee24 = t842;
    *(uint8_t*)0x7fff001fee23 = t843;
    *(uint8_t*)0x7fff001fee22 = t844;
    *(uint8_t*)0x7fff001fee21 = t845;
    *(uint64_t*)0x7fff001fee20 = v9165;

    // 0x1428b2fbc: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t846;
    *(uint8_t*)0x7fff001fedf6 = t847;
    *(uint8_t*)0x7fff001fedf5 = t848;
    *(uint8_t*)0x7fff001fedf4 = t849;
    *(uint8_t*)0x7fff001fedf3 = t850;
    *(uint8_t*)0x7fff001fedf2 = t851;
    *(uint8_t*)0x7fff001fedf1 = t852;
    *(uint64_t*)0x7fff001fedf0 = v9198;

    // 0x1428b2fd4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t853;
    *(uint8_t*)0x7fff001fed86 = t854;
    *(uint8_t*)0x7fff001fed85 = t855;
    *(uint8_t*)0x7fff001fed84 = t856;
    *(uint8_t*)0x7fff001fed83 = t857;
    *(uint8_t*)0x7fff001fed82 = t858;
    *(uint8_t*)0x7fff001fed81 = t859;
    *(uint64_t*)0x7fff001fed80 = v9231;

    // 0x1428b2fef: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t860;
    *(uint8_t*)0x7fff001fed8e = t861;
    *(uint8_t*)0x7fff001fed8d = t862;
    *(uint8_t*)0x7fff001fed8c = t863;
    *(uint8_t*)0x7fff001fed8b = t864;
    *(uint8_t*)0x7fff001fed8a = t865;
    *(uint8_t*)0x7fff001fed89 = t866;
    *(uint64_t*)0x7fff001fed88 = v9264;

    // 0x1428b300a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t867;
    *(uint8_t*)0x7fff001feda6 = t868;
    *(uint8_t*)0x7fff001feda5 = t869;
    *(uint8_t*)0x7fff001feda4 = t870;
    *(uint8_t*)0x7fff001feda3 = t871;
    *(uint8_t*)0x7fff001feda2 = t872;
    *(uint8_t*)0x7fff001feda1 = t873;
    *(uint64_t*)0x7fff001feda0 = v9297;

    // 0x1428b3014: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t874;
    *(uint8_t*)0x7fff001fedd6 = t875;
    *(uint8_t*)0x7fff001fedd5 = t876;
    *(uint8_t*)0x7fff001fedd4 = t877;
    *(uint8_t*)0x7fff001fedd3 = t878;
    *(uint8_t*)0x7fff001fedd2 = t879;
    *(uint8_t*)0x7fff001fedd1 = t880;
    *(uint64_t*)0x7fff001fedd0 = v9312;

    // 0x1428b309b: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t881;
    *(uint8_t*)0x7fff001fee46 = t882;
    *(uint8_t*)0x7fff001fee45 = t883;
    *(uint8_t*)0x7fff001fee44 = t884;
    *(uint8_t*)0x7fff001fee43 = t885;
    *(uint8_t*)0x7fff001fee42 = t886;
    *(uint8_t*)0x7fff001fee41 = t887;
    *(uint64_t*)0x7fff001fee40 = v9495;

    // 0x1428b309e: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t888;
    *(uint8_t*)0x7fff001fee4e = t889;
    *(uint8_t*)0x7fff001fee4d = t890;
    *(uint8_t*)0x7fff001fee4c = t891;
    *(uint8_t*)0x7fff001fee4b = t892;
    *(uint8_t*)0x7fff001fee4a = t893;
    *(uint8_t*)0x7fff001fee49 = t894;
    *(uint64_t*)0x7fff001fee48 = v9485;

    // 0x1428b3104: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t895;
    *(uint8_t*)0x7fff001fee76 = t896;
    *(uint8_t*)0x7fff001fee75 = t897;
    *(uint8_t*)0x7fff001fee74 = t898;
    *(uint8_t*)0x7fff001fee73 = t899;
    *(uint8_t*)0x7fff001fee72 = t900;
    *(uint8_t*)0x7fff001fee71 = t901;
    *(uint64_t*)0x7fff001fee70 = v9616;

    // 0x1428b310f: mov qword ptr [r8 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t902;
    *(uint8_t*)0x7fff001feece = t903;
    *(uint8_t*)0x7fff001feecd = t904;
    *(uint8_t*)0x7fff001feecc = t905;
    *(uint8_t*)0x7fff001feecb = t906;
    *(uint8_t*)0x7fff001feeca = t907;
    *(uint8_t*)0x7fff001feec9 = t908;
    *(uint64_t*)0x7fff001feec8 = v9637;

    // 0x1428b3170: mov qword ptr [r8 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t909;
    *(uint8_t*)0x7fff001fef2e = t910;
    *(uint8_t*)0x7fff001fef2d = t911;
    *(uint8_t*)0x7fff001fef2c = t912;
    *(uint8_t*)0x7fff001fef2b = t913;
    *(uint8_t*)0x7fff001fef2a = t914;
    *(uint8_t*)0x7fff001fef29 = t915;
    *(uint64_t*)0x7fff001fef28 = v9712;

    // 0x1428b31dd: mov qword ptr [r8 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t916;
    *(uint8_t*)0x7fff001fef36 = t917;
    *(uint8_t*)0x7fff001fef35 = t918;
    *(uint8_t*)0x7fff001fef34 = t919;
    *(uint8_t*)0x7fff001fef33 = t920;
    *(uint8_t*)0x7fff001fef32 = t921;
    *(uint8_t*)0x7fff001fef31 = t922;
    *(uint64_t*)0x7fff001fef30 = v9902;

    // 0x1428b31eb: mov qword ptr [r8 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9921;

    // 0x1428b31f9: mov qword ptr [r8 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9940;

    // 0x1428b3294: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t923;
    *(uint8_t*)0x7fff001fefb6 = t924;
    *(uint8_t*)0x7fff001fefb5 = t925;
    *(uint8_t*)0x7fff001fefb4 = t926;
    *(uint8_t*)0x7fff001fefb3 = t927;
    *(uint8_t*)0x7fff001fefb2 = t928;
    *(uint8_t*)0x7fff001fefb1 = t929;
    *(uint64_t*)0x7fff001fefb0 = v10147;

    // 0x1428b32b7: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t930;
    *(uint8_t*)0x7fff001fefde = t931;
    *(uint8_t*)0x7fff001fefdd = t932;
    *(uint8_t*)0x7fff001fefdc = t933;
    *(uint8_t*)0x7fff001fefdb = t934;
    *(uint8_t*)0x7fff001fefda = t935;
    *(uint8_t*)0x7fff001fefd9 = t936;
    *(uint64_t*)0x7fff001fefd8 = v10186;

    // 0x1403b6b55: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x6b;
    *(uint64_t*)0x7fff001fee38 = 0x1403b6b5a;

    // 0x1403b6b62: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x6b;
    *(uint64_t*)0x7fff001feff8 = 0x1403b6b66;

    // 0xe19d4d24663fccee: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t937;
    *(uint8_t*)0xe19d4d24663fccee = t937;

    // 0xe19d4d24663fccf0: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t938;
    *(uint8_t*)0xe19d4d24663fccee = t938;

    // 0xe19d4d24663fccf2: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t939;
    *(uint8_t*)0xe19d4d24663fccee = t939;

    // 0xe19d4d24663fccf4: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t940;
    *(uint8_t*)0xe19d4d24663fccee = t940;

    // 0xe19d4d24663fccf6: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t941;
    *(uint8_t*)0xe19d4d24663fccee = t941;

    // 0xe19d4d24663fccf8: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t942;
    *(uint8_t*)0xe19d4d24663fccee = t942;

    // 0xe19d4d24663fccfa: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t943;
    *(uint8_t*)0xe19d4d24663fccee = t943;

    // 0xe19d4d24663fccfc: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t944;
    *(uint8_t*)0xe19d4d24663fccee = t944;

    // 0xe19d4d24663fccfe: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t945;
    *(uint8_t*)0xe19d4d24663fccee = t945;

    // 0xe19d4d24663fcd00: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t946;
    *(uint8_t*)0xe19d4d24663fccee = t946;

    // 0xe19d4d24663fcd02: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t947;
    *(uint8_t*)0xe19d4d24663fccee = t947;

    // 0xe19d4d24663fcd04: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t948;
    *(uint8_t*)0xe19d4d24663fccee = t948;

    // 0xe19d4d24663fcd06: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t949;
    *(uint8_t*)0xe19d4d24663fccee = t949;

    // 0xe19d4d24663fcd08: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t950;
    *(uint8_t*)0xe19d4d24663fccee = t950;

    // 0xe19d4d24663fcd0a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t951;
    *(uint8_t*)0xe19d4d24663fccee = t951;

    // 0xe19d4d24663fcd0c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t952;
    *(uint8_t*)0xe19d4d24663fccee = t952;

    // 0xe19d4d24663fcd0e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t953;
    *(uint8_t*)0xe19d4d24663fccee = t953;

    // 0xe19d4d24663fcd10: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t954;
    *(uint8_t*)0xe19d4d24663fccee = t954;

    // 0xe19d4d24663fcd12: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t955;
    *(uint8_t*)0xe19d4d24663fccee = t955;

    // 0xe19d4d24663fcd14: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t956;
    *(uint8_t*)0xe19d4d24663fccee = t956;

    // 0xe19d4d24663fcd16: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t957;
    *(uint8_t*)0xe19d4d24663fccee = t957;

    // 0xe19d4d24663fcd18: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t958;
    *(uint8_t*)0xe19d4d24663fccee = t958;

    // 0xe19d4d24663fcd1a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t959;
    *(uint8_t*)0xe19d4d24663fccee = t959;

    // 0xe19d4d24663fcd1c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t960;
    *(uint8_t*)0xe19d4d24663fccee = t960;

    // 0xe19d4d24663fcd1e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t961;
    *(uint8_t*)0xe19d4d24663fccee = t961;

    // 0xe19d4d24663fcd20: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t962;
    *(uint8_t*)0xe19d4d24663fccee = t962;

    // 0xe19d4d24663fcd22: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t963;
    *(uint8_t*)0xe19d4d24663fccee = t963;

    // 0xe19d4d24663fcd24: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t964;
    *(uint8_t*)0xe19d4d24663fccee = t964;

    // 0xe19d4d24663fcd26: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t965;
    *(uint8_t*)0xe19d4d24663fccee = t965;

    // 0xe19d4d24663fcd28: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t966;
    *(uint8_t*)0xe19d4d24663fccee = t966;

    // 0xe19d4d24663fcd2a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t967;
    *(uint8_t*)0xe19d4d24663fccee = t967;

    // 0xe19d4d24663fcd2c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t968;
    *(uint8_t*)0xe19d4d24663fccee = t968;

    // 0xe19d4d24663fcd2e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t969;
    *(uint8_t*)0xe19d4d24663fccee = t969;

    // 0xe19d4d24663fcd30: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t970;
    *(uint8_t*)0xe19d4d24663fccee = t970;

    // 0xe19d4d24663fcd32: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t971;
    *(uint8_t*)0xe19d4d24663fccee = t971;

    // 0xe19d4d24663fcd34: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t972;
    *(uint8_t*)0xe19d4d24663fccee = t972;

    // 0xe19d4d24663fcd36: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t973;
    *(uint8_t*)0xe19d4d24663fccee = t973;

    // 0xe19d4d24663fcd38: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t974;
    *(uint8_t*)0xe19d4d24663fccee = t974;

    // 0xe19d4d24663fcd3a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t975;
    *(uint8_t*)0xe19d4d24663fccee = t975;

    // 0xe19d4d24663fcd3c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t976;
    *(uint8_t*)0xe19d4d24663fccee = t976;

    // 0xe19d4d24663fcd3e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t977;
    *(uint8_t*)0xe19d4d24663fccee = t977;
```
