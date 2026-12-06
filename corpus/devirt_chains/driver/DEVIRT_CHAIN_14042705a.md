# Devirtualized pseudocode — chain driver_14042705a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042705a` |
| seed | `0x99b80194bf2afc08` |
| insns_emulated | `4000` |
| expected_insns | `1434` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x843e059925cd93f4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1335 |
| raw mem_writes | 6346 |
| stmts after lifting | 2753 |
| constant-only writes before fold | 1266 |
| constant-only writes after fold  | 1266 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 740 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x843e059925cd8064
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x843e059925cd93f6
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
  t175 = concat(extract<63:8>(v4362), (((v4367 == 1) ? 0x1 : 0x0) & 0x1))
  t176 = (v4418 ^ v4212)
  t177 = (v4446 + v2887)
  t178 = concat(0x0, ((v4444 == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v4466)
  t180 = zext<?>(v4469)
  t181 = (v4490 | v4333)
  t182 = (v4571 | v4477)
  t183 = (v4578 | v4492)
  t184 = (v4585 | v3321)
  t185 = (v4610 * v4592)
  t186 = (v4616 + v4612)
  t187 = (0x20 + v5139)
  t188 = (v5141 & v5143)
  t189 = zext<?>(v5162)
  t190 = (v5163 << 0x26)
  t191 = (v5182 | v5145)
  t192 = (v5196 - v5189)
  t193 = (v5198 * v5206)
  t194 = (v5212 - v5189)
  t195 = (v5208 + v5189)
  t196 = (v5214 - v5208)
  t197 = (v5653 * v5206)
  t198 = (v5668 - v5655)
  t199 = (v5684 + v5676)
  t200 = (v5708 - v5694)
  t201 = (v5716 - v5655)
  t202 = (v5732 + v5655)
  t203 = (v5740 + v5694)
  t204 = (v5748 + v5758)
  t205 = (v5800 * v5206)
  t206 = (v5783 + v5808)
  t207 = (v5814 - v5821)
  t208 = (v5831 + v5823)
  t209 = (v5847 - v5821)
  t210 = (v5854 - v5841)
  t211 = (v5870 + v5862)
  t212 = (v5882 - v5821)
  t213 = (v5889 - v5841)
  t214 = (v5901 - v5897)
  t215 = (v5917 + v5909)
  t216 = (v5927 + v5808)
  t217 = (v5935 + v5841)
  t218 = (v5943 + v5897)
  t219 = (v5951 + v5959)
  t220 = (v7167 & v7169)
  t221 = (v7178 + v7165)
  t222 = (v7180 & v7169)
  t223 = (v7195 >> 0x26)
  t224 = zext<?>(v7212)
  t225 = (v7213 << 0x26)
  t226 = (v7188 - v7228)
  t227 = (v7230 + v7221)
  t228 = (v7238 * v7246)
  t229 = (v7254 - v7248)
  t230 = concat(extract<63:8>(v7395), 0x1)
  t231 = concat(extract<63:8>(v7395), 0x0)
  t232 = (v7765 + v7248)
  t233 = (v7783 ^ v7779)
  t234 = (v7785 * v7779)
  t235 = (v7796 >> 0x3c)
  t236 = (v7805 >> 0x20)
  t237 = (v7807 >> (zext<64>(extract<7:0>(v7798)) & 0x3f))
  t238 = (v7814 ^ v7792)
  t239 = (v7830 ^ v7828)
  t240 = (v7832 * v7828)
  t241 = (v7843 >> 0x3c)
  t242 = (v7852 >> 0x20)
  t243 = (v7854 >> (zext<64>(extract<7:0>(v7845)) & 0x3f))
  t244 = (v7821 * v7779)
  t245 = (v7861 ^ v7839)
  t246 = (v7872 * v7828)
  t247 = (v7868 ^ v7879)
  t248 = (v7892 ^ v7890)
  t249 = (v7894 * v7890)
  t250 = (v7905 >> 0x3c)
  t251 = (v7914 >> 0x20)
  t252 = (v7916 >> (zext<64>(extract<7:0>(v7907)) & 0x3f))
  t253 = (v7930 + v7883)
  t254 = (v7923 ^ v7901)
  t255 = (v7940 * v7890)
  t256 = (v7947 ^ v7879)
  t257 = (v7958 ^ v7951)
  t258 = (v7969 ^ v7967)
  t259 = (v7971 * v7967)
  t260 = (v7982 >> 0x3c)
  t261 = (v7991 >> 0x20)
  t262 = (v7993 >> (zext<64>(extract<7:0>(v7984)) & 0x3f))
  t263 = (v8000 ^ v7978)
  t264 = (v8007 * v7967)
  t265 = (v8014 ^ v7879)
  t266 = (v8025 ^ v8018)
  t267 = (v8027 | v7960)
  t268 = concat(0x0, ((v8046 == 1) ? 0x1 : 0x0))
  t269 = (v8052 ^ v8050)
  t270 = (v8054 * v8050)
  t271 = (v8065 >> 0x3c)
  t272 = (v8074 >> 0x20)
  t273 = (v8076 >> (zext<64>(extract<7:0>(v8067)) & 0x3f))
  t274 = (v8083 ^ v8061)
  t275 = (v8090 * v8050)
  t276 = (v8097 ^ v7879)
  t277 = concat(0x0, ((v8116 == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v8122)
  t279 = (v7932 * v8123)
  t280 = (v8145 - v8141)
  t281 = (v8147 * v7246)
  t282 = (v8155 + v8141)
  t283 = (v8169 ^ v8167)
  t284 = (v8171 * v8167)
  t285 = (v8182 >> 0x3c)
  t286 = (v8191 >> 0x20)
  t287 = (v8193 >> (zext<64>(extract<7:0>(v8184)) & 0x3f))
  t288 = (v8200 ^ v8178)
  t289 = (v8207 * v8167)
  t290 = (v8214 ^ v3565)
  t291 = (v8225 * v4592)
  t292 = (v8231 + v8227)
  t293 = (v8241 - v8159)
  t294 = (v8255 + v8218)
  t295 = (v8218 - v8159)
  t296 = (v8276 - v8251)
  t297 = (v8233 * v8292)
  t298 = (v8292 ^ v8309)
  t299 = (v8311 * v8309)
  t300 = (v8322 >> 0x3c)
  t301 = (v8331 >> 0x20)
  t302 = (v8333 >> (zext<64>(extract<7:0>(v8324)) & 0x3f))
  t303 = (v8347 + v8284)
  t304 = (v8340 ^ v8318)
  t305 = (v8357 * v8309)
  t306 = (v8364 ^ v3900)
  t307 = (v8349 * v3791)
  t308 = (v8251 + v8375)
  t309 = (v8159 + v8379)
  t310 = (v8383 - v8381)
  t311 = (v8397 - v8159)
  t312 = (v8399 - v8251)
  t313 = (v8407 - v8375)
  t314 = (v8415 - v8393)
  t315 = (v8431 + v8423)
  t316 = (v8433 * v4333)
  t317 = (v8393 + v8441)
  t318 = (v8381 + v8445)
  t319 = (v7781 ^ v8455)
  t320 = (v8457 * v8455)
  t321 = (v8468 >> 0x3c)
  t322 = (v8477 >> 0x20)
  t323 = (v8479 >> (zext<64>(extract<7:0>(v8470)) & 0x3f))
  t324 = (v8493 - v8447)
  t325 = (v8486 ^ v8464)
  t326 = (v8503 * v8455)
  t327 = (v8510 ^ v4212)
  t328 = (v8514 - v8159)
  t329 = (v8521 - v8251)
  t330 = (v8529 - v8375)
  t331 = (v8537 - v8393)
  t332 = (v8545 - v8441)
  t333 = (v8553 - v8561)
  t334 = (v8573 + v8565)
  t335 = (v8159 + v4660)
  t336 = (v8583 + v8379)
  t337 = (v8591 + v8445)
  t338 = (v8599 + v8561)
  t339 = (v8575 * v4470)
  t340 = (v8607 + v8619)
  t341 = (v8621 + v8615)
  t342 = (v8648 | v8650)
  t343 = (v8652 | v4492)
  t344 = (v8689 - v8687)
  t345 = (v8679 + v8691)
  t346 = zext<?>(v8707)
  t347 = (v8710 - v8708)
  t348 = (v8666 | v7246)
  t349 = (v8758 * v8650)
  t350 = -(v8760)
  t351 = (v8754 + v8777)
  t352 = (v8785 * v8720)
  t353 = (v8699 * v8650)
  t354 = (v8797 + v8687)
  t355 = (v8820 - v8801)
  t356 = (v8841 + v8822)
  t357 = (v8843 * v8720)
  t358 = (v8868 * v8650)
  t359 = (v8876 + v8872)
  t360 = (v8878 + 0xfe89)
  t361 = (v8886 * v8720)
  t362 = (v8866 | v8870)
  t363 = (v8909 * v8712)
  t364 = (v8708 + v8916)
  t365 = (v8939 - v8920)
  t366 = (v8916 + v8951)
  t367 = (v8712 - v8955)
  t368 = -(v8992)
  t369 = (v8994 - v8793)
  t370 = (v9010 + v8793)
  t371 = (v8777 - v9014)
  t372 = (v9022 + v9032)
  t373 = (v9034 + v9022)
  t374 = (v9050 * v9048)
  t375 = (v8368 + v4714)
  t376 = (v9067 - v9052)
  t377 = (v9083 + v9075)
  t378 = -(v9014)
  t379 = (v9099 - v8992)
  t380 = (v9107 * v9048)
  t381 = (v9038 - v9115)
  t382 = (v9040 - v9115)
  t383 = (v9146 - v9131)
  t384 = (v9154 * v9162)
  t385 = (v9085 * v9162)
  t386 = (v8872 - v8894)
  t387 = (v9191 + v9183)
  t388 = (v9183 - v9201)
  t389 = (v9224 + v9216)
  t390 = (v9226 * v9119)
  t391 = (v9216 - v9234)
  t392 = (v9257 + v9249)
  t393 = (v9249 - v9267)
  t394 = (v9290 + v9282)
  t395 = (v9292 * v9162)
  t396 = (v9162 | v9129)
  t397 = (v9333 * v9119)
  t398 = (v9339 - v9341)
  t399 = (v9343 - v8951)
  t400 = (v9351 - v9335)
  t401 = (v9359 * v9315)
  t402 = (v9382 - v9341)
  t403 = (v9384 - v8951)
  t404 = (v9392 - v9335)
  t405 = (v9400 - v9367)
  t406 = (v9367 + v9335)
  t407 = (v8951 + v9341)
  t408 = (v9432 - v9416)
  t409 = (v9424 + v9416)
  t410 = (v9408 + v9450)
  t411 = (v9434 - v9462)
  t412 = (v9442 + v9462)
  t413 = (v9466 * v9482)
  t414 = (v9474 + v9484)
  t415 = (v9539 - v9541)
  t416 = (v9559 * v9543)
  t417 = (v9551 - v9561)
  t418 = (v9573 + v9565)
  t419 = (v9561 + v9541)
  t420 = (v9543 - v9561)
  t421 = (v9583 + v9593)
  t422 = (v9585 - v9593)
  t423 = (v9605 * v9482)
  t424 = (v9613 + v9597)
  t425 = (v9662 - v9655)
  t426 = (v9672 + v9664)
  t427 = (v9688 | v8123)
  t428 = (v9694 * v9674)
  t429 = (v9707 + v9701)
  t430 = (v9734 + v7101)
  t431 = (v9765 + v9014)
  t432 = (v9742 - v9763)
  t433 = (v9781 - v9763)
  t434 = (v9773 + v9115)
  t435 = (v9789 - v9115)
  t436 = (v9797 - v9115)
  t437 = (v9805 + v9829)
  t438 = (v9813 - v9829)
  t439 = (v9821 - v9829)
  t440 = (v9831 + v9164)
  t441 = (v9839 - v9164)
  t442 = (v9847 - v9164)
  t443 = (v9855 + v9881)
  t444 = (v9871 - v9881)
  t445 = (v9893 * v9617)
  t446 = (v9901 + v9885)
  t447 = (v9956 * v9958)
  t448 = (v9958 - v9964)
  t449 = (v9966 - v9974)
  t450 = (v9960 - v9964)
  t451 = (v9988 - v9974)
  t452 = (v9996 - v9984)
  t453 = (v10004 * v3791)
  t454 = (v9974 + v9984)
  t455 = (v10018 - v10016)
  t456 = (v10016 + v9964)
  t457 = (v9375 - v9964)
  t458 = (v10036 - v9974)
  t459 = (v10044 - v9984)
  t460 = (v10028 + v10012)
  t461 = (v10068 - v10012)
  t462 = (v10052 - v10012)
  t463 = (v10086 * v10070)
  t464 = (v10078 - v10088)
  t465 = (v10092 + v10100)
  t466 = (v10060 + v10088)
  t467 = (v10070 - v10088)
  t468 = (v10110 + v10126)
  t469 = (v10118 - v10126)
  t470 = (v10138 * v9617)
  t471 = (v10146 + v10130)
  t472 = (v10169 + v4660)
  t473 = (v10179 + v10171)
  t474 = (v10181 + v9168)
  t475 = (v10208 * v8123)
  t476 = (v9282 - v10214)
  t477 = (v10224 + v10216)
  t478 = (v10216 - v10234)
  t479 = (v10246 + v10238)
  t480 = (v10248 * v9617)
  t481 = (v10210 + v4714)
  t482 = (v10260 + v8894)
  t483 = (v10268 + v9201)
  t484 = (v10276 + v9234)
  t485 = (v10284 + v9267)
  t486 = (v10292 + v10214)
  t487 = (v10300 + v10234)
  t488 = (v10308 + v10256)
  t489 = (v10324 + v10316)
  t490 = (v10326 + v8629)
  t491 = extract<63:56>(v2048)
  t492 = extract<55:48>(v2048)
  t493 = extract<47:40>(v2048)
  t494 = extract<39:32>(v2048)
  t495 = extract<31:24>(v2048)
  t496 = extract<23:16>(v2048)
  t497 = extract<15:8>(v2048)
  t498 = extract<63:56>(v2050)
  t499 = extract<55:48>(v2050)
  t500 = extract<47:40>(v2050)
  t501 = extract<39:32>(v2050)
  t502 = extract<31:24>(v2050)
  t503 = extract<23:16>(v2050)
  t504 = extract<15:8>(v2050)
  t505 = extract<63:56>(v2054)
  t506 = extract<55:48>(v2054)
  t507 = extract<47:40>(v2054)
  t508 = extract<39:32>(v2054)
  t509 = extract<31:24>(v2054)
  t510 = extract<23:16>(v2054)
  t511 = extract<15:8>(v2054)
  t512 = extract<63:56>(v2058)
  t513 = extract<55:48>(v2058)
  t514 = extract<47:40>(v2058)
  t515 = extract<39:32>(v2058)
  t516 = extract<31:24>(v2058)
  t517 = extract<23:16>(v2058)
  t518 = extract<15:8>(v2058)
  t519 = extract<63:56>(v2056)
  t520 = extract<55:48>(v2056)
  t521 = extract<47:40>(v2056)
  t522 = extract<39:32>(v2056)
  t523 = extract<31:24>(v2056)
  t524 = extract<23:16>(v2056)
  t525 = extract<15:8>(v2056)
  t526 = extract<63:56>(v2051)
  t527 = extract<55:48>(v2051)
  t528 = extract<47:40>(v2051)
  t529 = extract<39:32>(v2051)
  t530 = extract<31:24>(v2051)
  t531 = extract<23:16>(v2051)
  t532 = extract<15:8>(v2051)
  t533 = extract<63:56>(v2053)
  t534 = extract<55:48>(v2053)
  t535 = extract<47:40>(v2053)
  t536 = extract<39:32>(v2053)
  t537 = extract<31:24>(v2053)
  t538 = extract<23:16>(v2053)
  t539 = extract<15:8>(v2053)
  t540 = extract<63:56>(v2055)
  t541 = extract<55:48>(v2055)
  t542 = extract<47:40>(v2055)
  t543 = extract<39:32>(v2055)
  t544 = extract<31:24>(v2055)
  t545 = extract<23:16>(v2055)
  t546 = extract<15:8>(v2055)
  t547 = extract<63:56>(v2057)
  t548 = extract<55:48>(v2057)
  t549 = extract<47:40>(v2057)
  t550 = extract<39:32>(v2057)
  t551 = extract<31:24>(v2057)
  t552 = extract<23:16>(v2057)
  t553 = extract<15:8>(v2057)
  t554 = extract<63:56>(v2403)
  t555 = extract<55:48>(v2403)
  t556 = extract<47:40>(v2403)
  t557 = extract<39:32>(v2403)
  t558 = extract<31:24>(v2403)
  t559 = extract<23:16>(v2403)
  t560 = extract<15:8>(v2403)
  t561 = extract<63:56>(v2059)
  t562 = extract<55:48>(v2059)
  t563 = extract<47:40>(v2059)
  t564 = extract<39:32>(v2059)
  t565 = extract<31:24>(v2059)
  t566 = extract<23:16>(v2059)
  t567 = extract<15:8>(v2059)
  t568 = extract<63:56>(v2049)
  t569 = extract<55:48>(v2049)
  t570 = extract<47:40>(v2049)
  t571 = extract<39:32>(v2049)
  t572 = extract<31:24>(v2049)
  t573 = extract<23:16>(v2049)
  t574 = extract<15:8>(v2049)
  t575 = extract<63:56>(v2792)
  t576 = extract<55:48>(v2792)
  t577 = extract<47:40>(v2792)
  t578 = extract<39:32>(v2792)
  t579 = extract<31:24>(v2792)
  t580 = extract<23:16>(v2792)
  t581 = extract<15:8>(v2792)
  t582 = extract<63:56>(v2842)
  t583 = extract<55:48>(v2842)
  t584 = extract<47:40>(v2842)
  t585 = extract<39:32>(v2842)
  t586 = extract<31:24>(v2842)
  t587 = extract<23:16>(v2842)
  t588 = extract<15:8>(v2842)
  t589 = (v2833 - v2824)
  t590 = extract<31:0>(v2842)
  t591 = (v2868 + zext<?>(v2862))
  t592 = extract<63:56>(v2818)
  t593 = extract<55:48>(v2818)
  t594 = extract<47:40>(v2818)
  t595 = extract<39:32>(v2818)
  t596 = extract<31:24>(v2818)
  t597 = extract<23:16>(v2818)
  t598 = extract<15:8>(v2818)
  t599 = extract<63:56>(v2938)
  t600 = extract<55:48>(v2938)
  t601 = extract<47:40>(v2938)
  t602 = extract<39:32>(v2938)
  t603 = extract<31:24>(v2938)
  t604 = extract<23:16>(v2938)
  t605 = extract<15:8>(v2938)
  t606 = extract<31:0>(v2953)
  t607 = (((((v3283 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v2979) & extract<7:0>(v2953)) ^ extract<7:0>(v2979)))) & extract<7:0>(v2953)) ^ (((v3283 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v2979) & extract<7:0>(v2953)) ^ extract<7:0>(v2979)))))
  t608 = zext<?>(v3319)
  t609 = extract<63:56>(v3321)
  t610 = extract<55:48>(v3321)
  t611 = extract<47:40>(v3321)
  t612 = extract<39:32>(v3321)
  t613 = extract<31:24>(v3320)
  t614 = extract<23:16>(v3320)
  t615 = extract<15:8>(v3320)
  t616 = extract<63:56>(v3334)
  t617 = extract<55:48>(v3334)
  t618 = extract<47:40>(v3334)
  t619 = extract<39:32>(v3334)
  t620 = extract<31:24>(v3334)
  t621 = extract<23:16>(v3334)
  t622 = extract<15:8>(v3334)
  t623 = extract<63:56>(v3386)
  t624 = extract<55:48>(v3386)
  t625 = extract<47:40>(v3386)
  t626 = extract<39:32>(v3386)
  t627 = extract<31:24>(v3386)
  t628 = extract<23:16>(v3386)
  t629 = extract<15:8>(v3386)
  t630 = extract<63:56>(v3565)
  t631 = extract<55:48>(v3565)
  t632 = extract<47:40>(v3565)
  t633 = extract<39:32>(v3565)
  t634 = extract<31:24>(v3565)
  t635 = extract<23:16>(v3565)
  t636 = extract<15:8>(v3565)
  t637 = (v3765 - v3772)
  t638 = (((v3703 == 1) ? 0x1 : 0x0) & 0x1)
  t639 = zext<?>(v3786)
  t640 = (extract<31:0>(v3784) & v3787)
  t641 = extract<63:56>(v3791)
  t642 = extract<55:48>(v3791)
  t643 = extract<47:40>(v3791)
  t644 = extract<39:32>(v3791)
  t645 = extract<31:24>(v3790)
  t646 = extract<23:16>(v3790)
  t647 = extract<15:8>(v3790)
  t648 = extract<63:56>(v3815)
  t649 = extract<55:48>(v3815)
  t650 = extract<47:40>(v3815)
  t651 = extract<39:32>(v3815)
  t652 = extract<31:24>(v3815)
  t653 = extract<23:16>(v3815)
  t654 = extract<15:8>(v3815)
  t655 = extract<63:56>(v3900)
  t656 = extract<55:48>(v3900)
  t657 = extract<47:40>(v3900)
  t658 = extract<39:32>(v3900)
  t659 = extract<31:24>(v3900)
  t660 = extract<23:16>(v3900)
  t661 = extract<15:8>(v3900)
  t662 = extract<63:56>(v3476)
  t663 = extract<55:48>(v3476)
  t664 = extract<47:40>(v3476)
  t665 = extract<39:32>(v3476)
  t666 = extract<31:24>(v3476)
  t667 = extract<23:16>(v3476)
  t668 = extract<15:8>(v3476)
  t669 = extract<63:56>(v4212)
  t670 = extract<55:48>(v4212)
  t671 = extract<47:40>(v4212)
  t672 = extract<39:32>(v4212)
  t673 = extract<31:24>(v4212)
  t674 = extract<23:16>(v4212)
  t675 = extract<15:8>(v4212)
  t676 = (extract<31:0>(v4121) & 0x1)
  t677 = extract<63:56>(v4333)
  t678 = extract<55:48>(v4333)
  t679 = extract<47:40>(v4333)
  t680 = extract<39:32>(v4333)
  t681 = extract<31:24>(v4332)
  t682 = extract<23:16>(v4332)
  t683 = extract<15:8>(v4332)
  t684 = (v4429 - v4436)
  t685 = extract<63:56>(v4448)
  t686 = extract<55:48>(v4448)
  t687 = extract<47:40>(v4448)
  t688 = extract<39:32>(v4448)
  t689 = extract<31:24>(v4448)
  t690 = extract<23:16>(v4448)
  t691 = extract<15:8>(v4448)
  t692 = (((v4367 == 1) ? 0x1 : 0x0) & 0x1)
  t693 = zext<?>(v4465)
  t694 = (extract<31:0>(v4463) & v4466)
  t695 = extract<63:56>(v4470)
  t696 = extract<55:48>(v4470)
  t697 = extract<47:40>(v4470)
  t698 = extract<39:32>(v4470)
  t699 = extract<31:24>(v4469)
  t700 = extract<23:16>(v4469)
  t701 = extract<15:8>(v4469)
  t702 = extract<63:56>(v4492)
  t703 = extract<55:48>(v4492)
  t704 = extract<47:40>(v4492)
  t705 = extract<39:32>(v4492)
  t706 = extract<31:24>(v4492)
  t707 = extract<23:16>(v4492)
  t708 = extract<15:8>(v4492)
  t709 = extract<63:56>(v4592)
  t710 = extract<55:48>(v4592)
  t711 = extract<47:40>(v4592)
  t712 = extract<39:32>(v4592)
  t713 = extract<31:24>(v4592)
  t714 = extract<23:16>(v4592)
  t715 = extract<15:8>(v4592)
  t716 = extract<63:56>(v4673)
  t717 = extract<55:48>(v4673)
  t718 = extract<47:40>(v4673)
  t719 = extract<39:32>(v4673)
  t720 = extract<31:24>(v4673)
  t721 = extract<23:16>(v4673)
  t722 = extract<15:8>(v4673)
  t723 = extract<63:56>(v4686)
  t724 = extract<55:48>(v4686)
  t725 = extract<47:40>(v4686)
  t726 = extract<39:32>(v4686)
  t727 = extract<31:24>(v4686)
  t728 = extract<23:16>(v4686)
  t729 = extract<15:8>(v4686)
  t730 = extract<63:56>(v4727)
  t731 = extract<55:48>(v4727)
  t732 = extract<47:40>(v4727)
  t733 = extract<39:32>(v4727)
  t734 = extract<31:24>(v4727)
  t735 = extract<23:16>(v4727)
  t736 = extract<15:8>(v4727)
  t737 = extract<63:56>(v4740)
  t738 = extract<55:48>(v4740)
  t739 = extract<47:40>(v4740)
  t740 = extract<39:32>(v4740)
  t741 = extract<31:24>(v4740)
  t742 = extract<23:16>(v4740)
  t743 = extract<15:8>(v4740)
  t744 = (v5145 - 0x20)
  t745 = (extract<31:0>(v5160) + zext<?>(v5154))
  t746 = extract<63:56>(v5222)
  t747 = extract<55:48>(v5222)
  t748 = extract<47:40>(v5222)
  t749 = extract<39:32>(v5222)
  t750 = extract<31:24>(v5222)
  t751 = extract<23:16>(v5222)
  t752 = extract<15:8>(v5222)
  t753 = extract<63:56>(v5245)
  t754 = extract<55:48>(v5245)
  t755 = extract<47:40>(v5245)
  t756 = extract<39:32>(v5245)
  t757 = extract<31:24>(v5245)
  t758 = extract<23:16>(v5245)
  t759 = extract<15:8>(v5245)
  t760 = extract<63:56>(v5762)
  t761 = extract<55:48>(v5762)
  t762 = extract<47:40>(v5762)
  t763 = extract<39:32>(v5762)
  t764 = extract<31:24>(v5762)
  t765 = extract<23:16>(v5762)
  t766 = extract<15:8>(v5762)
  t767 = extract<63:56>(v5963)
  t768 = extract<55:48>(v5963)
  t769 = extract<47:40>(v5963)
  t770 = extract<39:32>(v5963)
  t771 = extract<31:24>(v5963)
  t772 = extract<23:16>(v5963)
  t773 = extract<15:8>(v5963)
  t774 = (v7188 - v7171)
  t775 = ((extract<31:0>(v7197) + extract<31:0>(v2842)) + zext<?>(v7206))
  t776 = (v8101 - v8108)
  t777 = (extract<31:0>(v8120) & extract<31:0>(v8048))
  t778 = extract<63:56>(v8123)
  t779 = extract<55:48>(v8123)
  t780 = extract<47:40>(v8123)
  t781 = extract<39:32>(v8123)
  t782 = extract<31:24>(v8122)
  t783 = extract<23:16>(v8122)
  t784 = extract<15:8>(v8122)
  t785 = extract<63:56>(v8257)
  t786 = extract<55:48>(v8257)
  t787 = extract<47:40>(v8257)
  t788 = extract<39:32>(v8257)
  t789 = extract<31:24>(v8257)
  t790 = extract<23:16>(v8257)
  t791 = extract<15:8>(v8257)
  t792 = extract<63:56>(v8294)
  t793 = extract<55:48>(v8294)
  t794 = extract<47:40>(v8294)
  t795 = extract<39:32>(v8294)
  t796 = extract<31:24>(v8294)
  t797 = extract<23:16>(v8294)
  t798 = extract<15:8>(v8294)
  t799 = extract<63:56>(v8629)
  t800 = extract<55:48>(v8629)
  t801 = extract<47:40>(v8629)
  t802 = extract<39:32>(v8629)
  t803 = extract<31:24>(v8629)
  t804 = extract<23:16>(v8629)
  t805 = extract<15:8>(v8629)
  t806 = extract<31:0>(v4686)
  t807 = extract<63:56>(v8722)
  t808 = extract<55:48>(v8722)
  t809 = extract<47:40>(v8722)
  t810 = extract<39:32>(v8722)
  t811 = extract<31:24>(v8722)
  t812 = extract<23:16>(v8722)
  t813 = extract<15:8>(v8722)
  t814 = extract<63:56>(v8760)
  t815 = extract<55:48>(v8760)
  t816 = extract<47:40>(v8760)
  t817 = extract<39:32>(v8760)
  t818 = extract<31:24>(v8760)
  t819 = extract<23:16>(v8760)
  t820 = extract<15:8>(v8760)
  t821 = extract<63:56>(v8801)
  t822 = extract<55:48>(v8801)
  t823 = extract<47:40>(v8801)
  t824 = extract<39:32>(v8801)
  t825 = extract<31:24>(v8801)
  t826 = extract<23:16>(v8801)
  t827 = extract<15:8>(v8801)
  t828 = extract<63:56>(v8822)
  t829 = extract<55:48>(v8822)
  t830 = extract<47:40>(v8822)
  t831 = extract<39:32>(v8822)
  t832 = extract<31:24>(v8822)
  t833 = extract<23:16>(v8822)
  t834 = extract<15:8>(v8822)
  t835 = extract<63:56>(v8851)
  t836 = extract<55:48>(v8851)
  t837 = extract<47:40>(v8851)
  t838 = extract<39:32>(v8851)
  t839 = extract<31:24>(v8851)
  t840 = extract<23:16>(v8851)
  t841 = extract<15:8>(v8851)
  t842 = extract<63:56>(v8894)
  t843 = extract<55:48>(v8894)
  t844 = extract<47:40>(v8894)
  t845 = extract<39:32>(v8894)
  t846 = extract<31:24>(v8894)
  t847 = extract<23:16>(v8894)
  t848 = extract<15:8>(v8894)
  t849 = extract<63:56>(v8920)
  t850 = extract<55:48>(v8920)
  t851 = extract<47:40>(v8920)
  t852 = extract<39:32>(v8920)
  t853 = extract<31:24>(v8920)
  t854 = extract<23:16>(v8920)
  t855 = extract<15:8>(v8920)
  t856 = extract<63:56>(v8963)
  t857 = extract<55:48>(v8963)
  t858 = extract<47:40>(v8963)
  t859 = extract<39:32>(v8963)
  t860 = extract<31:24>(v8963)
  t861 = extract<23:16>(v8963)
  t862 = extract<15:8>(v8963)
  t863 = extract<63:56>(v9052)
  t864 = extract<55:48>(v9052)
  t865 = extract<47:40>(v9052)
  t866 = extract<39:32>(v9052)
  t867 = extract<31:24>(v9052)
  t868 = extract<23:16>(v9052)
  t869 = extract<15:8>(v9052)
  t870 = extract<63:56>(v9131)
  t871 = extract<55:48>(v9131)
  t872 = extract<47:40>(v9131)
  t873 = extract<39:32>(v9131)
  t874 = extract<31:24>(v9131)
  t875 = extract<23:16>(v9131)
  t876 = extract<15:8>(v9131)
  t877 = extract<63:56>(v9168)
  t878 = extract<55:48>(v9168)
  t879 = extract<47:40>(v9168)
  t880 = extract<39:32>(v9168)
  t881 = extract<31:24>(v9168)
  t882 = extract<23:16>(v9168)
  t883 = extract<15:8>(v9168)
  t884 = extract<63:56>(v9201)
  t885 = extract<55:48>(v9201)
  t886 = extract<47:40>(v9201)
  t887 = extract<39:32>(v9201)
  t888 = extract<31:24>(v9201)
  t889 = extract<23:16>(v9201)
  t890 = extract<15:8>(v9201)
  t891 = extract<63:56>(v9234)
  t892 = extract<55:48>(v9234)
  t893 = extract<47:40>(v9234)
  t894 = extract<39:32>(v9234)
  t895 = extract<31:24>(v9234)
  t896 = extract<23:16>(v9234)
  t897 = extract<15:8>(v9234)
  t898 = extract<63:56>(v9267)
  t899 = extract<55:48>(v9267)
  t900 = extract<47:40>(v9267)
  t901 = extract<39:32>(v9267)
  t902 = extract<31:24>(v9267)
  t903 = extract<23:16>(v9267)
  t904 = extract<15:8>(v9267)
  t905 = extract<63:56>(v9300)
  t906 = extract<55:48>(v9300)
  t907 = extract<47:40>(v9300)
  t908 = extract<39:32>(v9300)
  t909 = extract<31:24>(v9300)
  t910 = extract<23:16>(v9300)
  t911 = extract<15:8>(v9300)
  t912 = extract<63:56>(v9315)
  t913 = extract<55:48>(v9315)
  t914 = extract<47:40>(v9315)
  t915 = extract<39:32>(v9315)
  t916 = extract<31:24>(v9315)
  t917 = extract<23:16>(v9315)
  t918 = extract<15:8>(v9315)
  t919 = extract<63:56>(v9498)
  t920 = extract<55:48>(v9498)
  t921 = extract<47:40>(v9498)
  t922 = extract<39:32>(v9498)
  t923 = extract<31:24>(v9498)
  t924 = extract<23:16>(v9498)
  t925 = extract<15:8>(v9498)
  t926 = extract<63:56>(v9488)
  t927 = extract<55:48>(v9488)
  t928 = extract<47:40>(v9488)
  t929 = extract<39:32>(v9488)
  t930 = extract<31:24>(v9488)
  t931 = extract<23:16>(v9488)
  t932 = extract<15:8>(v9488)
  t933 = extract<63:56>(v9619)
  t934 = extract<55:48>(v9619)
  t935 = extract<47:40>(v9619)
  t936 = extract<39:32>(v9619)
  t937 = extract<31:24>(v9619)
  t938 = extract<23:16>(v9619)
  t939 = extract<15:8>(v9619)
  t940 = extract<63:56>(v9640)
  t941 = extract<55:48>(v9640)
  t942 = extract<47:40>(v9640)
  t943 = extract<39:32>(v9640)
  t944 = extract<31:24>(v9640)
  t945 = extract<23:16>(v9640)
  t946 = extract<15:8>(v9640)
  t947 = extract<63:56>(v9715)
  t948 = extract<55:48>(v9715)
  t949 = extract<47:40>(v9715)
  t950 = extract<39:32>(v9715)
  t951 = extract<31:24>(v9715)
  t952 = extract<23:16>(v9715)
  t953 = extract<15:8>(v9715)
  t954 = extract<63:56>(v9905)
  t955 = extract<55:48>(v9905)
  t956 = extract<47:40>(v9905)
  t957 = extract<39:32>(v9905)
  t958 = extract<31:24>(v9905)
  t959 = extract<23:16>(v9905)
  t960 = extract<15:8>(v9905)
  t961 = extract<63:56>(v10150)
  t962 = extract<55:48>(v10150)
  t963 = extract<47:40>(v10150)
  t964 = extract<39:32>(v10150)
  t965 = extract<31:24>(v10150)
  t966 = extract<23:16>(v10150)
  t967 = extract<15:8>(v10150)
  t968 = extract<63:56>(v10189)
  t969 = extract<55:48>(v10189)
  t970 = extract<47:40>(v10189)
  t971 = extract<39:32>(v10189)
  t972 = extract<31:24>(v10189)
  t973 = extract<23:16>(v10189)
  t974 = extract<15:8>(v10189)
  t975 = extract<7:0>(v10402)
  t976 = (0x2 * extract<7:0>(v10402))
  t977 = (0x3 * extract<7:0>(v10402))
  t978 = (0x4 * extract<7:0>(v10402))
  t979 = (0x5 * extract<7:0>(v10402))
  t980 = (0x6 * extract<7:0>(v10402))
  t981 = (0x7 * extract<7:0>(v10402))
  t982 = (0x8 * extract<7:0>(v10402))
  t983 = (0x9 * extract<7:0>(v10402))
  t984 = (0xa * extract<7:0>(v10402))
  t985 = (0xb * extract<7:0>(v10402))
  t986 = (0xc * extract<7:0>(v10402))
  t987 = (0xd * extract<7:0>(v10402))
  t988 = (0xe * extract<7:0>(v10402))
  t989 = (0xf * extract<7:0>(v10402))
  t990 = (0x10 * extract<7:0>(v10402))
  t991 = (0x11 * extract<7:0>(v10402))
  t992 = (0x12 * extract<7:0>(v10402))
  t993 = (0x13 * extract<7:0>(v10402))
  t994 = (0x14 * extract<7:0>(v10402))
  t995 = (0x15 * extract<7:0>(v10402))
  t996 = (0x16 * extract<7:0>(v10402))
  t997 = (0x17 * extract<7:0>(v10402))
  t998 = (0x18 * extract<7:0>(v10402))
  t999 = (0x19 * extract<7:0>(v10402))
  t1000 = (0x1a * extract<7:0>(v10402))
  t1001 = (0x1b * extract<7:0>(v10402))
  t1002 = (0x1c * extract<7:0>(v10402))
  t1003 = (0x1d * extract<7:0>(v10402))
  t1004 = (0x1e * extract<7:0>(v10402))
  t1005 = (0x1f * extract<7:0>(v10402))
  t1006 = (0x20 * extract<7:0>(v10402))
  t1007 = (0x21 * extract<7:0>(v10402))
  t1008 = (0x22 * extract<7:0>(v10402))
  t1009 = (0x23 * extract<7:0>(v10402))
  t1010 = (0x24 * extract<7:0>(v10402))
  t1011 = (0x25 * extract<7:0>(v10402))
  t1012 = (0x26 * extract<7:0>(v10402))
  t1013 = (0x27 * extract<7:0>(v10402))
  t1014 = (0x28 * extract<7:0>(v10402))
  t1015 = (0x29 * extract<7:0>(v10402))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f54f6: mov rax, qword ptr [r12]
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

    // 0x1428b21b5: movzx edx, r9b
    rdx = t179;

    // 0x1428b21b9: and esi, edx
    rsi = t180;

    // 0x1428b21bb: mov r9, rsi
    r9 = v4470;

    // 0x1428b21c5: mov r15, qword ptr [rbp - 0x70]
    r15 = v3791;

    // 0x1428b21c9: or r15, rax
    r15 = t181;

    // 0x1428b21e9: mov rax, rdx
    rax = v4523;

    // 0x1428b21fd: mov rsi, rax
    rsi = v4538;

    // 0x1428b2203: or rsi, r9
    rsi = t182;

    // 0x1428b2206: or rsi, r15
    rsi = t183;

    // 0x1428b2209: or rsi, qword ptr [rbp - 0x40]
    rsi = t184;

    // 0x1428b221e: imul rdx, rsi
    rdx = t185;

    // 0x1428b222c: add rsi, rdx
    rsi = t186;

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
    rcx = v4656;

    // 0x1428b23a4: mov rax, qword ptr [rbp - 0x68]
    rax = v2792;

    // 0x1428b23a8: lea rdx, [rax + 0x20]
    rdx = t187;

    // 0x1428b23b6: and rdx, rax
    rdx = t188;

    // 0x1428b23bd: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2842;

    // 0x1428b23c1: adc esi, 0
    rsi = t189;

    // 0x1428b23c4: mov rax, qword ptr [rbp - 8]
    rax = v3386;

    // 0x1428b23c8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4448;

    // 0x1428b23cf: shl rsi, 0x26
    rsi = t190;

    // 0x1428b23d3: or rsi, rdx
    rsi = t191;

    // 0x1428b23da: sub rax, rsi
    rax = t192;

    // 0x1428b23dd: mov r12, qword ptr [rbp - 0x40]
    r12 = v3321;

    // 0x1428b23e1: imul rax, r12
    rax = t193;

    // 0x1428b23ec: sub rcx, rsi
    rcx = t194;

    // 0x1428b23ef: lea rdx, [rax + rsi]
    rdx = t195;

    // 0x1428b23f7: sub rcx, rax
    rcx = t196;

    // 0x1428b23fa: mov r13, qword ptr [rbp - 0x18]
    r13 = v3401;

    // 0x1428b23fe: imul rcx, r13
    rcx = v5235;

    // 0x1428b24dd: mov r14, qword ptr [rbp - 0x58]
    r14 = v3317;

    // 0x1428b24e8: mov r9, qword ptr [rbp - 0x100]
    r9 = v4701;

    // 0x1428b2503: imul rdx, r12
    rdx = t197;

    // 0x1428b2517: sub rsi, rdx
    rsi = t198;

    // 0x1428b2524: add rdi, rsi
    rdi = t199;

    // 0x1428b2527: imul rdi, r13
    rdi = v5686;

    // 0x1428b2538: sub rax, rdi
    rax = t200;

    // 0x1428b253b: sub rax, rdx
    rax = t201;

    // 0x1428b2541: add r15, rdx
    r15 = t202;

    // 0x1428b2544: add r15, rdi
    r15 = t203;

    // 0x1428b2547: mov r11, qword ptr [rbp - 0x20]
    r11 = v3420;

    // 0x1428b254b: imul rax, r11
    rax = v5724;

    // 0x1428b254f: add r15, rax
    r15 = t204;

    // 0x1428b2573: imul rax, r12
    rax = t205;

    // 0x1428b2584: lea rsi, [r15 + rax]
    rsi = t206;

    // 0x1428b2588: sub rdx, rsi
    rdx = t207;

    // 0x1428b2595: add rcx, rdx
    rcx = t208;

    // 0x1428b2598: imul rcx, r13
    rcx = v5833;

    // 0x1428b25a9: sub rdi, rsi
    rdi = t209;

    // 0x1428b25ac: sub rdi, rcx
    rdi = t210;

    // 0x1428b25b9: add rdx, rdi
    rdx = t211;

    // 0x1428b25c9: sub rdi, rsi
    rdi = t212;

    // 0x1428b25cc: imul rdx, r11
    rdx = v5872;

    // 0x1428b25d0: sub rdi, rcx
    rdi = t213;

    // 0x1428b25d3: sub rdi, rdx
    rdi = t214;

    // 0x1428b25e0: add rsi, rdi
    rsi = t215;

    // 0x1428b25e6: add r15, rax
    r15 = t216;

    // 0x1428b25e9: add r15, rcx
    r15 = t217;

    // 0x1428b25ec: add r15, rdx
    r15 = t218;

    // 0x1428b25ef: imul rsi, qword ptr [rbp - 0x28]
    rsi = v5919;

    // 0x1428b25f4: add r15, rsi
    r15 = t219;

    // 0x1428b2628: imul rcx, r13
    rcx = v6010;

    // 0x1428b263c: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4641;

    // 0x1428b2643: mov rdx, r14
    rdx = v6051;

    // 0x1428b2649: mov rax, r14
    rax = v6051;

    // 0x1428b265a: mov rdi, rcx
    rdi = v6078;

    // 0x1428b2668: mov r8, rsi
    r8 = v6091;

    // 0x1428b2676: add r8, r13
    r8 = v6104;

    // 0x1428b2679: mov r9, r8
    r9 = v6108;

    // 0x1428b267c: add r8, rdi
    r8 = v6084;

    // 0x1428b26ca: mov r15, r14
    r15 = v6051;

    // 0x1428b26f1: mov rdx, rdi
    rdx = v6135;

    // 0x1428b2717: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5222;

    // 0x1428b271b: mov r8, qword ptr [rbp - 0x98]
    r8 = v5245;

    // 0x1428b27ad: mov r8, rcx
    r8 = v6621;

    // 0x1428b27c2: mov rsi, r14
    rsi = v6051;

    // 0x1428b27d3: mov rax, rsi
    rax = v6653;

    // 0x1428b27d9: mov rdi, rax
    rdi = v6664;

    // 0x1428b27e0: imul r15, qword ptr [rbp - 0x20]
    r15 = v6671;

    // 0x1428b2812: add rax, rdi
    rax = v6669;

    // 0x1428b2843: mov r9, rax
    r9 = v6730;

    // 0x1428b284a: mov rdi, rax
    rdi = v6730;

    // 0x1428b2895: mov r10, rax
    r10 = v6730;

    // 0x1428b2907: imul r11, qword ptr [rbp - 0x28]
    r11 = v7127;

    // 0x1428b2920: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2938;

    // 0x1428b2924: mov rcx, rdi
    rcx = v7165;

    // 0x1428b2931: and rcx, rdx
    rcx = t220;

    // 0x1428b2934: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2792;

    // 0x1428b2938: add rsi, rdi
    rsi = t221;

    // 0x1428b293b: and rsi, rdx
    rsi = t222;

    // 0x1428b293e: mov rdx, rdi
    rdx = v7165;

    // 0x1428b2941: shr rdx, 0x26
    rdx = t223;

    // 0x1428b2948: adc edx, dword ptr [rbp - 0x38]
    rdx = t224;

    // 0x1428b294b: shl rdx, 0x26
    rdx = t225;

    // 0x1428b2953: sub rsi, rdi
    rsi = t226;

    // 0x1428b2956: add rsi, rdx
    rsi = t227;

    // 0x1428b2959: mov r13, qword ptr [rbp - 0x40]
    r13 = v3321;

    // 0x1428b295d: imul rsi, r13
    rsi = t228;

    // 0x1428b296b: sub r12, rsi
    r12 = t229;

    // 0x1428b296e: imul r12, qword ptr [rbp - 0x18]
    r12 = v7262;

    // 0x1428b2973: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4759;

    // 0x1428b299c: add rdi, rdx
    rdi = v7287;

    // 0x1428b299f: mov rcx, rdi
    rcx = v7304;

    // 0x1428b29e1: mov r11, qword ptr [rbp - 0x80]
    r11 = v5762;

    // 0x1428b2a2c: setne r11b
    r11 = t230;

    // 0x1428b2a78: sete r11b
    r11 = t231;

    // 0x1428b2a98: and r11b, bl
    r11 = t231;

    // 0x1428b2a9b: or r11b, r10b
    r11 = t231;

    // 0x1428b2aba: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5963;

    // 0x1428b2ac9: add rax, rsi
    rax = t232;

    // 0x1428b2ada: mov r12, qword ptr [rbp - 0x90]
    r12 = v3476;

    // 0x1428b2ae1: mov rax, r12
    rax = v7781;

    // 0x1428b2ae4: xor rax, rdx
    rax = t233;

    // 0x1428b2ae7: imul rax, rdx
    rax = t234;

    // 0x1428b2aeb: mov rcx, rax
    rcx = v7792;

    // 0x1428b2aee: shr rcx, 0x3c
    rcx = t235;

    // 0x1428b2af2: mov rsi, rax
    rsi = v7792;

    // 0x1428b2af5: shr rsi, 0x20
    rsi = t236;

    // 0x1428b2af9: shr rsi, cl
    rsi = t237;

    // 0x1428b2afc: xor rsi, rax
    rsi = t238;

    // 0x1428b2b09: mov r9, r12
    r9 = v7781;

    // 0x1428b2b0c: xor r9, rdi
    r9 = t239;

    // 0x1428b2b0f: imul r9, rdi
    r9 = t240;

    // 0x1428b2b13: mov rcx, r9
    rcx = v7839;

    // 0x1428b2b16: shr rcx, 0x3c
    rcx = t241;

    // 0x1428b2b1a: mov rax, r9
    rax = v7839;

    // 0x1428b2b1d: shr rax, 0x20
    rax = t242;

    // 0x1428b2b21: shr rax, cl
    rax = t243;

    // 0x1428b2b24: imul rsi, rdx
    rsi = t244;

    // 0x1428b2b28: xor rax, r9
    rax = t245;

    // 0x1428b2b2b: imul rax, rdi
    rax = t246;

    // 0x1428b2b2f: xor rsi, rax
    rsi = t247;

    // 0x1428b2b3c: mov r9, r12
    r9 = v7781;

    // 0x1428b2b3f: xor r9, rdi
    r9 = t248;

    // 0x1428b2b42: imul r9, rdi
    r9 = t249;

    // 0x1428b2b46: mov rcx, r9
    rcx = v7901;

    // 0x1428b2b49: shr rcx, 0x3c
    rcx = t250;

    // 0x1428b2b4d: mov r10, r9
    r10 = v7901;

    // 0x1428b2b50: shr r10, 0x20
    r10 = t251;

    // 0x1428b2b54: shr r10, cl
    r10 = t252;

    // 0x1428b2b61: add rdx, rsi
    rdx = t253;

    // 0x1428b2b64: xor r10, r9
    r10 = t254;

    // 0x1428b2b67: imul r10, rdi
    r10 = t255;

    // 0x1428b2b6b: xor r10, rax
    r10 = t256;

    // 0x1428b2b78: xor rdi, r10
    rdi = t257;

    // 0x1428b2b85: mov r9, r12
    r9 = v7781;

    // 0x1428b2b88: xor r9, rsi
    r9 = t258;

    // 0x1428b2b8b: imul r9, rsi
    r9 = t259;

    // 0x1428b2b8f: mov rcx, r9
    rcx = v7978;

    // 0x1428b2b92: shr rcx, 0x3c
    rcx = t260;

    // 0x1428b2b96: mov r10, r9
    r10 = v7978;

    // 0x1428b2b99: shr r10, 0x20
    r10 = t261;

    // 0x1428b2b9d: shr r10, cl
    r10 = t262;

    // 0x1428b2ba0: xor r10, r9
    r10 = t263;

    // 0x1428b2ba3: imul r10, rsi
    r10 = t264;

    // 0x1428b2ba7: xor r10, rax
    r10 = t265;

    // 0x1428b2bb4: xor rcx, r10
    rcx = t266;

    // 0x1428b2bb9: or rcx, rdi
    rcx = t267;

    // 0x1428b2bbc: sete sil
    rsi = t268;

    // 0x1428b2bca: mov r9, r12
    r9 = v7781;

    // 0x1428b2bcd: xor r9, rdi
    r9 = t269;

    // 0x1428b2bd0: imul r9, rdi
    r9 = t270;

    // 0x1428b2bd4: mov rcx, r9
    rcx = v8061;

    // 0x1428b2bd7: shr rcx, 0x3c
    rcx = t271;

    // 0x1428b2bdb: mov r10, r9
    r10 = v8061;

    // 0x1428b2bde: shr r10, 0x20
    r10 = t272;

    // 0x1428b2be2: shr r10, cl
    r10 = t273;

    // 0x1428b2be5: xor r10, r9
    r10 = t274;

    // 0x1428b2be8: imul r10, rdi
    r10 = t275;

    // 0x1428b2bec: xor r10, rax
    r10 = t276;

    // 0x1428b2c01: sete al
    rax = t277;

    // 0x1428b2c04: and eax, esi
    rax = t278;

    // 0x1428b2c0a: imul rdx, rax
    rdx = t279;

    // 0x1428b2c18: sub r8, rdx
    r8 = t280;

    // 0x1428b2c1b: imul r8, r13
    r8 = t281;

    // 0x1428b2c1f: add r8, rdx
    r8 = t282;

    // 0x1428b2c2c: mov rdx, r12
    rdx = v7781;

    // 0x1428b2c2f: xor rdx, rax
    rdx = t283;

    // 0x1428b2c32: imul rdx, rax
    rdx = t284;

    // 0x1428b2c36: mov rcx, rdx
    rcx = v8178;

    // 0x1428b2c39: shr rcx, 0x3c
    rcx = t285;

    // 0x1428b2c3d: mov r10, rdx
    r10 = v8178;

    // 0x1428b2c40: shr r10, 0x20
    r10 = t286;

    // 0x1428b2c44: shr r10, cl
    r10 = t287;

    // 0x1428b2c47: xor r10, rdx
    r10 = t288;

    // 0x1428b2c4a: imul r10, rax
    r10 = t289;

    // 0x1428b2c4e: xor r10, qword ptr [rbp - 0xa0]
    r10 = t290;

    // 0x1428b2c5f: imul rax, qword ptr [rbp - 0x128]
    rax = t291;

    // 0x1428b2c71: add rcx, rax
    rcx = t292;

    // 0x1428b2c7e: sub rsi, r8
    rsi = t293;

    // 0x1428b2c81: imul rsi, qword ptr [rbp - 0xe0]
    rsi = v8243;

    // 0x1428b2c93: add rax, r10
    rax = t294;

    // 0x1428b2c9a: sub r10, r8
    r10 = t295;

    // 0x1428b2c9d: sub r10, rsi
    r10 = t296;

    // 0x1428b2ca0: mov rax, qword ptr [rbp - 0xc0]
    rax = v3815;

    // 0x1428b2ca7: imul rcx, rax
    rcx = t297;

    // 0x1428b2cbc: xor rax, rdi
    rax = t298;

    // 0x1428b2cbf: imul rax, rdi
    rax = t299;

    // 0x1428b2cc3: mov rcx, rax
    rcx = v8318;

    // 0x1428b2cc6: shr rcx, 0x3c
    rcx = t300;

    // 0x1428b2cca: mov rbx, rax
    rbx = v8318;

    // 0x1428b2ccd: shr rbx, 0x20
    rbx = t301;

    // 0x1428b2cd1: shr rbx, cl
    rbx = t302;

    // 0x1428b2cde: add rdx, r10
    rdx = t303;

    // 0x1428b2ce1: xor rbx, rax
    rbx = t304;

    // 0x1428b2ce4: imul rbx, rdi
    rbx = t305;

    // 0x1428b2ce8: xor rbx, qword ptr [rbp - 0xb8]
    rbx = t306;

    // 0x1428b2cef: imul rdx, qword ptr [rbp - 0x70]
    rdx = t307;

    // 0x1428b2cf4: lea rax, [rsi + rdx]
    rax = t308;

    // 0x1428b2cf8: lea r9, [r8 + rax]
    r9 = t309;

    // 0x1428b2d06: sub rdi, r9
    rdi = t310;

    // 0x1428b2d09: imul rdi, qword ptr [rbp - 0x108]
    rdi = v8385;

    // 0x1428b2d11: mov rcx, rbx
    rcx = v8368;

    // 0x1428b2d14: sub rcx, r8
    rcx = t311;

    // 0x1428b2d17: sub rcx, rsi
    rcx = t312;

    // 0x1428b2d1a: sub rcx, rdx
    rcx = t313;

    // 0x1428b2d1d: sub rcx, rdi
    rcx = t314;

    // 0x1428b2d2a: add r10, rcx
    r10 = t315;

    // 0x1428b2d2d: imul r10, qword ptr [rbp - 0x60]
    r10 = t316;

    // 0x1428b2d32: lea r11, [rdi + r10]
    r11 = t317;

    // 0x1428b2d36: add r9, r11
    r9 = t318;

    // 0x1428b2d43: xor r12, r14
    r12 = t319;

    // 0x1428b2d46: imul r12, r14
    r12 = t320;

    // 0x1428b2d4a: mov rcx, r12
    rcx = v8464;

    // 0x1428b2d4d: shr rcx, 0x3c
    rcx = t321;

    // 0x1428b2d51: mov r15, r12
    r15 = v8464;

    // 0x1428b2d54: shr r15, 0x20
    r15 = t322;

    // 0x1428b2d58: shr r15, cl
    r15 = t323;

    // 0x1428b2d65: sub rcx, r9
    rcx = t324;

    // 0x1428b2d68: xor r15, r12
    r15 = t325;

    // 0x1428b2d6b: imul r15, r14
    r15 = t326;

    // 0x1428b2d6f: xor r15, qword ptr [rbp - 0xb0]
    r15 = t327;

    // 0x1428b2d76: sub r15, r8
    r15 = t328;

    // 0x1428b2d79: sub r15, rsi
    r15 = t329;

    // 0x1428b2d7c: sub r15, rdx
    r15 = t330;

    // 0x1428b2d7f: sub r15, rdi
    r15 = t331;

    // 0x1428b2d82: sub r15, r10
    r15 = t332;

    // 0x1428b2d85: imul rcx, qword ptr [rbp - 0x48]
    rcx = v8495;

    // 0x1428b2d8a: sub r15, rcx
    r15 = t333;

    // 0x1428b2d97: add rdx, r15
    rdx = t334;

    // 0x1428b2d9a: add r8, qword ptr [rbp - 0x130]
    r8 = t335;

    // 0x1428b2da1: add r8, rax
    r8 = t336;

    // 0x1428b2da4: add r8, r11
    r8 = t337;

    // 0x1428b2da7: add r8, rcx
    r8 = t338;

    // 0x1428b2daa: imul rdx, qword ptr [rbp - 0x120]
    rdx = t339;

    // 0x1428b2dbc: add r8, rax
    r8 = t340;

    // 0x1428b2dbf: add r8, rdx
    r8 = t341;

    // 0x1428b2dc6: mov rax, qword ptr [rbp - 0xd8]
    rax = v4538;

    // 0x1428b2dcd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8123;

    // 0x1428b2dd1: or rax, rcx
    rax = t342;

    // 0x1428b2dd4: or rax, qword ptr [rbp - 0xa8]
    rax = t343;

    // 0x1428b2ddb: mov rdx, rax
    rdx = v8659;

    // 0x1428b2df9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2792;

    // 0x1428b2dfd: mov rax, qword ptr [rbp - 0x30]
    rax = v2938;

    // 0x1428b2e01: sub rax, rsi
    rax = t344;

    // 0x1428b2e04: add r8, rax
    r8 = t345;

    // 0x1428b2e07: mov r9d, dword ptr [rbp - 0x118]
    r9 = t346;

    // 0x1428b2e0e: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4673;

    // 0x1428b2e15: sub r15, r9
    r15 = t347;

    // 0x1428b2e18: mov rdi, r13
    rdi = v7246;

    // 0x1428b2e1b: or rdx, r13
    rdx = t348;

    // 0x1428b2e2f: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4641;

    // 0x1428b2e36: mov r10, r12
    r10 = v8742;

    // 0x1428b2e47: mov rax, qword ptr [rbp - 0x18]
    rax = v7680;

    // 0x1428b2e4f: lea rdx, [rax + r10]
    rdx = v8752;

    // 0x1428b2e53: imul rdx, rcx
    rdx = t349;

    // 0x1428b2e5b: mov rax, r10
    rax = v8746;

    // 0x1428b2e5e: sub rax, rdx
    rax = t350;

    // 0x1428b2e61: add r11, rax
    r11 = t351;

    // 0x1428b2e64: imul r11, rdi
    r11 = t352;

    // 0x1428b2e68: imul r8, rcx
    r8 = t353;

    // 0x1428b2e6c: add r8, rsi
    r8 = t354;

    // 0x1428b2e76: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2818;

    // 0x1428b2e7d: sub rdx, r8
    rdx = t355;

    // 0x1428b2e91: add rsi, rdx
    rsi = t356;

    // 0x1428b2e94: imul rsi, rdi
    rsi = t357;

    // 0x1428b2e9f: mov r8, rdi
    r8 = v8720;

    // 0x1428b2eac: mov rdx, rcx
    rdx = v8650;

    // 0x1428b2eaf: imul r14, rcx
    r14 = t358;

    // 0x1428b2ebd: add rcx, r14
    rcx = t359;

    // 0x1428b2ec0: add rcx, 0xfe89
    rcx = t360;

    // 0x1428b2ec7: imul rcx, rdi
    rcx = t361;

    // 0x1428b2ecf: or r8, rdx
    r8 = t362;

    // 0x1428b2ed2: imul r8, r15
    r8 = t363;

    // 0x1428b2ed6: add r9, r8
    r9 = t364;

    // 0x1428b2edd: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7397;

    // 0x1428b2ee1: sub rdi, r9
    rdi = t365;

    // 0x1428b2ee4: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4510;

    // 0x1428b2eeb: imul rdi, rsi
    rdi = v8941;

    // 0x1428b2eef: add r8, rdi
    r8 = t366;

    // 0x1428b2ef2: sub r15, r8
    r15 = t367;

    // 0x1428b2ef5: mov r8, r15
    r8 = v8963;

    // 0x1428b2f09: mov rdx, r12
    rdx = v8742;

    // 0x1428b2f10: mov r12, qword ptr [rbp - 0x18]
    r12 = v8760;

    // 0x1428b2f14: sub r15, r12
    r15 = t368;

    // 0x1428b2f17: sub r15, r11
    r15 = t369;

    // 0x1428b2f1a: imul r15, rsi
    r15 = v9002;

    // 0x1428b2f1e: add r15, r11
    r15 = t370;

    // 0x1428b2f21: sub rax, r15
    rax = t371;

    // 0x1428b2f2e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6621;

    // 0x1428b2f36: lea r11, [rax + rcx]
    r11 = t372;

    // 0x1428b2f3a: add r9, rax
    r9 = t373;

    // 0x1428b2f3d: mov rax, qword ptr [rbp - 0x70]
    rax = v3791;

    // 0x1428b2f41: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8257;

    // 0x1428b2f45: imul rcx, rax
    rcx = t374;

    // 0x1428b2f4d: add rbx, qword ptr [rbp - 0x50]
    rbx = t375;

    // 0x1428b2f51: sub rbx, rcx
    rbx = t376;

    // 0x1428b2f5e: add rcx, rbx
    rcx = t377;

    // 0x1428b2f6f: sub rbx, r15
    rbx = t378;

    // 0x1428b2f72: sub rbx, r12
    rbx = t379;

    // 0x1428b2f75: imul rbx, rax
    rbx = t380;

    // 0x1428b2f79: mov rdx, rax
    rdx = v9048;

    // 0x1428b2f7c: sub r11, rbx
    r11 = t381;

    // 0x1428b2f7f: mov rax, qword ptr [rbp - 0x108]
    rax = v4523;

    // 0x1428b2f86: imul r11, rax
    r11 = v9121;

    // 0x1428b2f91: sub r9, rbx
    r9 = t382;

    // 0x1428b2f94: sub r9, r11
    r9 = t383;

    // 0x1428b2f97: mov r11, qword ptr [rbp - 0x60]
    r11 = v4333;

    // 0x1428b2f9b: imul r9, r11
    r9 = t384;

    // 0x1428b2f9f: imul rcx, r11
    rcx = t385;

    // 0x1428b2fa7: sub r14, qword ptr [rbp - 0x30]
    r14 = t386;

    // 0x1428b2fb5: add rcx, r14
    rcx = t387;

    // 0x1428b2fb8: imul rcx, rsi
    rcx = v9193;

    // 0x1428b2fc0: sub r14, rcx
    r14 = t388;

    // 0x1428b2fcd: add rcx, r14
    rcx = t389;

    // 0x1428b2fd0: imul rcx, rdx
    rcx = t390;

    // 0x1428b2fdb: sub r14, rcx
    r14 = t391;

    // 0x1428b2fe8: add rcx, r14
    rcx = t392;

    // 0x1428b2feb: imul rcx, rax
    rcx = v9259;

    // 0x1428b2ff6: sub r14, rcx
    r14 = t393;

    // 0x1428b3003: add rcx, r14
    rcx = t394;

    // 0x1428b3006: imul rcx, r11
    rcx = t395;

    // 0x1428b3011: or r11, rax
    r11 = t396;

    // 0x1428b3018: mov rcx, r8
    rcx = v8971;

    // 0x1428b301b: imul rcx, rdx
    rcx = t397;

    // 0x1428b301f: mov rax, qword ptr [rbp - 0x68]
    rax = v2792;

    // 0x1428b3023: mov r8, qword ptr [rbp - 0x80]
    r8 = v8920;

    // 0x1428b3027: sub rax, r8
    rax = t398;

    // 0x1428b302a: sub rax, rdi
    rax = t399;

    // 0x1428b302d: sub rax, rcx
    rax = t400;

    // 0x1428b3030: imul rax, r11
    rax = t401;

    // 0x1428b303e: mov r12, qword ptr [rbp - 0x58]
    r12 = v3317;

    // 0x1428b3045: mov rdx, rsi
    rdx = v9375;

    // 0x1428b3048: sub rdx, r8
    rdx = t402;

    // 0x1428b304b: sub rdx, rdi
    rdx = t403;

    // 0x1428b304e: sub rdx, rcx
    rdx = t404;

    // 0x1428b3051: sub rdx, rax
    rdx = t405;

    // 0x1428b3054: add rax, rcx
    rax = t406;

    // 0x1428b3057: add rdi, r8
    rdi = t407;

    // 0x1428b305a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8963;

    // 0x1428b3061: sub rcx, rax
    rcx = t408;

    // 0x1428b3064: add rdi, rax
    rdi = t409;

    // 0x1428b3071: add rdx, rax
    rdx = t410;

    // 0x1428b3074: mov r11, qword ptr [rbp - 0x48]
    r11 = v4556;

    // 0x1428b3078: imul rdx, r11
    rdx = v9452;

    // 0x1428b307c: sub rcx, rdx
    rcx = t411;

    // 0x1428b307f: add rdi, rdx
    rdi = t412;

    // 0x1428b3082: mov r8, qword ptr [rbp - 0x120]
    r8 = v4470;

    // 0x1428b3089: imul rcx, r8
    rcx = t413;

    // 0x1428b308d: add rdi, rcx
    rdi = t414;

    // 0x1428b3090: mov rax, qword ptr [rbp - 0x110]
    rax = v2673;

    // 0x1428b3097: mov rcx, qword ptr [rbp - 8]
    rcx = v8629;

    // 0x1428b30b6: mov rax, qword ptr [rbp - 0x118]
    rax = v4686;

    // 0x1428b30bd: mov r12, qword ptr [rbp - 0x38]
    r12 = v7397;

    // 0x1428b30c1: sub rax, r12
    rax = t415;

    // 0x1428b30c7: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8722;

    // 0x1428b30ce: imul rdi, rax
    rdi = t416;

    // 0x1428b30d2: sub rcx, rdi
    rcx = t417;

    // 0x1428b30df: add rdx, rcx
    rdx = t418;

    // 0x1428b30e2: lea rcx, [rdi + r12]
    rcx = t419;

    // 0x1428b30e6: sub rax, rdi
    rax = t420;

    // 0x1428b30e9: imul rdx, r11
    rdx = v9575;

    // 0x1428b30ed: add rcx, rdx
    rcx = t421;

    // 0x1428b30f0: sub rax, rdx
    rax = t422;

    // 0x1428b30f3: imul rax, r8
    rax = t423;

    // 0x1428b30f7: mov r12, r8
    r12 = v9482;

    // 0x1428b30fa: add rax, rcx
    rax = t424;

    // 0x1428b30fd: mov r8, qword ptr [rbp - 0x110]
    r8 = v2673;

    // 0x1428b3108: mov rax, qword ptr [rbp - 0xa0]
    rax = v8294;

    // 0x1428b3124: mov rax, qword ptr [rbp - 0x138]
    rax = v4727;

    // 0x1428b312b: sub rax, rdx
    rax = t425;

    // 0x1428b3138: add rdi, rax
    rdi = t426;

    // 0x1428b314d: mov rax, qword ptr [rbp - 0x128]
    rax = v4592;

    // 0x1428b3158: or rax, qword ptr [rbp - 0x28]
    rax = t427;

    // 0x1428b315c: imul rax, rdi
    rax = t428;

    // 0x1428b316d: add rdi, rax
    rdi = t429;

    // 0x1428b3177: sub r10, r15
    r10 = t378;

    // 0x1428b317a: add r10, qword ptr [rbp - 0x98]
    r10 = t430;

    // 0x1428b318c: mov rax, qword ptr [rbp - 0xf8]
    rax = v4759;

    // 0x1428b3193: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8760;

    // 0x1428b3197: add rax, rdx
    rax = v9763;

    // 0x1428b319a: add rax, r15
    rax = t431;

    // 0x1428b319d: sub r13, r15
    r13 = t378;

    // 0x1428b31a0: sub r10, rdx
    r10 = t432;

    // 0x1428b31a3: sub r13, rdx
    r13 = t433;

    // 0x1428b31a6: add rax, rbx
    rax = t434;

    // 0x1428b31a9: sub r10, rbx
    r10 = t435;

    // 0x1428b31ac: sub r13, rbx
    r13 = t436;

    // 0x1428b31af: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9131;

    // 0x1428b31b6: add rax, rdx
    rax = t437;

    // 0x1428b31b9: sub r10, rdx
    r10 = t438;

    // 0x1428b31bc: sub r13, rdx
    r13 = t439;

    // 0x1428b31bf: add rax, r9
    rax = t440;

    // 0x1428b31c2: sub r10, r9
    r10 = t441;

    // 0x1428b31c5: sub r13, r9
    r13 = t442;

    // 0x1428b31c8: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4556;

    // 0x1428b31cc: imul r10, rdi
    r10 = v9863;

    // 0x1428b31d0: add rax, r10
    rax = t443;

    // 0x1428b31d3: sub r13, r10
    r13 = t444;

    // 0x1428b31d6: imul r13, r12
    r13 = t445;

    // 0x1428b31da: add r13, rax
    r13 = t446;

    // 0x1428b31e4: add rcx, qword ptr [rbp - 0x158]
    rcx = v2913;

    // 0x1428b31f2: mov rax, qword ptr [rbp - 0x148]
    rax = v4626;

    // 0x1428b320a: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4740;

    // 0x1428b3211: imul rax, rcx
    rax = t447;

    // 0x1428b3215: mov r11, qword ptr [rbp - 0xc0]
    r11 = v8801;

    // 0x1428b321c: sub rcx, r11
    rcx = t448;

    // 0x1428b321f: mov r10, qword ptr [rbp - 0xb8]
    r10 = v8851;

    // 0x1428b3226: sub rcx, r10
    rcx = t449;

    // 0x1428b3229: imul rcx, qword ptr [rbp - 0xe0]
    rcx = v9976;

    // 0x1428b3231: sub rax, r11
    rax = t450;

    // 0x1428b3234: sub rax, r10
    rax = t451;

    // 0x1428b3237: sub rax, rcx
    rax = t452;

    // 0x1428b323a: imul rax, qword ptr [rbp - 0x70]
    rax = t453;

    // 0x1428b323f: lea rdx, [r10 + rcx]
    rdx = t454;

    // 0x1428b3243: mov r9, qword ptr [rbp - 0xe8]
    r9 = v8822;

    // 0x1428b324a: sub r9, rdx
    r9 = t455;

    // 0x1428b324d: add rdx, r11
    rdx = t456;

    // 0x1428b3250: sub rsi, r11
    rsi = t457;

    // 0x1428b3253: sub rsi, r10
    rsi = t458;

    // 0x1428b3256: sub rsi, rcx
    rsi = t459;

    // 0x1428b3259: add rdx, rax
    rdx = t460;

    // 0x1428b325c: mov rcx, r9
    rcx = v10020;

    // 0x1428b325f: sub rcx, rax
    rcx = t461;

    // 0x1428b3262: sub rsi, rax
    rsi = t462;

    // 0x1428b3265: mov rax, qword ptr [rbp - 0x60]
    rax = v9315;

    // 0x1428b3269: imul rax, rcx
    rax = t463;

    // 0x1428b326d: sub rsi, rax
    rsi = t464;

    // 0x1428b327a: add rsi, r9
    rsi = t465;

    // 0x1428b327d: add rdx, rax
    rdx = t466;

    // 0x1428b3280: sub rcx, rax
    rcx = t467;

    // 0x1428b3283: imul rsi, rdi
    rsi = v10102;

    // 0x1428b3287: add rdx, rsi
    rdx = t468;

    // 0x1428b328a: sub rcx, rsi
    rcx = t469;

    // 0x1428b328d: imul rcx, r12
    rcx = t470;

    // 0x1428b3291: add rcx, rdx
    rcx = t471;

    // 0x1428b329b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9052;

    // 0x1428b329f: add rcx, qword ptr [rbp - 0x130]
    rcx = t472;

    // 0x1428b32b0: add rax, rcx
    rax = t473;

    // 0x1428b32b3: add rax, qword ptr [rbp - 0x10]
    rax = t474;

    // 0x1428b32c8: imul rax, qword ptr [rbp - 0x28]
    rax = t475;

    // 0x1428b32cd: mov rsi, qword ptr [rbp - 0x90]
    rsi = v9300;

    // 0x1428b32d4: sub r14, rsi
    r14 = t476;

    // 0x1428b32e1: add rcx, r14
    rcx = t477;

    // 0x1428b32e4: imul rcx, rdi
    rcx = v10226;

    // 0x1428b32e8: sub r14, rcx
    r14 = t478;

    // 0x1428b32f5: add rdx, r14
    rdx = t479;

    // 0x1428b32f8: imul rdx, r12
    rdx = t480;

    // 0x1428b32fc: add rax, qword ptr [rbp - 0x50]
    rax = t481;

    // 0x1428b3300: add rax, qword ptr [rbp - 0x30]
    rax = t482;

    // 0x1428b3304: add rax, qword ptr [rbp - 0x40]
    rax = t483;

    // 0x1428b3308: add rax, qword ptr [rbp - 0xb0]
    rax = t484;

    // 0x1428b330f: add rax, qword ptr [rbp - 0xa8]
    rax = t485;

    // 0x1428b3316: add rax, rsi
    rax = t486;

    // 0x1428b3319: add rax, rcx
    rax = t487;

    // 0x1428b331c: add rax, rdx
    rax = t488;

    // 0x1428b3329: add rcx, rax
    rcx = t489;

    // 0x1428b332c: add rcx, qword ptr [rbp - 8]
    rcx = t490;

    // 0x1428b3330: mov r12, r8
    r12 = v9627;

    // 0x1428b333a: pop rbp
    rbp = v2057;

    // 0x1403c3c58: mov rsp, r12
    rsp = v10342;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9488;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9619;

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
    rsi = v9640;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9715;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9905;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9924;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9943;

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
    rdx = v10150;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c3c68: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t491;
    *(uint8_t*)0x7fff001fee4e = t492;
    *(uint8_t*)0x7fff001fee4d = t493;
    *(uint8_t*)0x7fff001fee4c = t494;
    *(uint8_t*)0x7fff001fee4b = t495;
    *(uint8_t*)0x7fff001fee4a = t496;
    *(uint8_t*)0x7fff001fee49 = t497;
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
    *(uint8_t*)0x7fff001fee77 = t498;
    *(uint8_t*)0x7fff001fee76 = t499;
    *(uint8_t*)0x7fff001fee75 = t500;
    *(uint8_t*)0x7fff001fee74 = t501;
    *(uint8_t*)0x7fff001fee73 = t502;
    *(uint8_t*)0x7fff001fee72 = t503;
    *(uint8_t*)0x7fff001fee71 = t504;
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
    *(uint8_t*)0x7fff001fee97 = t505;
    *(uint8_t*)0x7fff001fee96 = t506;
    *(uint8_t*)0x7fff001fee95 = t507;
    *(uint8_t*)0x7fff001fee94 = t508;
    *(uint8_t*)0x7fff001fee93 = t509;
    *(uint8_t*)0x7fff001fee92 = t510;
    *(uint8_t*)0x7fff001fee91 = t511;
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
    *(uint8_t*)0x7fff001feecf = t512;
    *(uint8_t*)0x7fff001feece = t513;
    *(uint8_t*)0x7fff001feecd = t514;
    *(uint8_t*)0x7fff001feecc = t515;
    *(uint8_t*)0x7fff001feecb = t516;
    *(uint8_t*)0x7fff001feeca = t517;
    *(uint8_t*)0x7fff001feec9 = t518;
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
    *(uint8_t*)0x7fff001fee27 = t519;
    *(uint8_t*)0x7fff001fee26 = t520;
    *(uint8_t*)0x7fff001fee25 = t521;
    *(uint8_t*)0x7fff001fee24 = t522;
    *(uint8_t*)0x7fff001fee23 = t523;
    *(uint8_t*)0x7fff001fee22 = t524;
    *(uint8_t*)0x7fff001fee21 = t525;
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
    *(uint8_t*)0x7fff001fef2f = t526;
    *(uint8_t*)0x7fff001fef2e = t527;
    *(uint8_t*)0x7fff001fef2d = t528;
    *(uint8_t*)0x7fff001fef2c = t529;
    *(uint8_t*)0x7fff001fef2b = t530;
    *(uint8_t*)0x7fff001fef2a = t531;
    *(uint8_t*)0x7fff001fef29 = t532;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t533;
    *(uint8_t*)0x7fff001fef3e = t534;
    *(uint8_t*)0x7fff001fef3d = t535;
    *(uint8_t*)0x7fff001fef3c = t536;
    *(uint8_t*)0x7fff001fef3b = t537;
    *(uint8_t*)0x7fff001fef3a = t538;
    *(uint8_t*)0x7fff001fef39 = t539;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t540;
    *(uint8_t*)0x7fff001fef46 = t541;
    *(uint8_t*)0x7fff001fef45 = t542;
    *(uint8_t*)0x7fff001fef44 = t543;
    *(uint8_t*)0x7fff001fef43 = t544;
    *(uint8_t*)0x7fff001fef42 = t545;
    *(uint8_t*)0x7fff001fef41 = t546;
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
    *(uint8_t*)0x7fff001fef67 = t547;
    *(uint8_t*)0x7fff001fef66 = t548;
    *(uint8_t*)0x7fff001fef65 = t549;
    *(uint8_t*)0x7fff001fef64 = t550;
    *(uint8_t*)0x7fff001fef63 = t551;
    *(uint8_t*)0x7fff001fef62 = t552;
    *(uint8_t*)0x7fff001fef61 = t553;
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
    *(uint8_t*)0x7fff001fef97 = t554;
    *(uint8_t*)0x7fff001fef96 = t555;
    *(uint8_t*)0x7fff001fef95 = t556;
    *(uint8_t*)0x7fff001fef94 = t557;
    *(uint8_t*)0x7fff001fef93 = t558;
    *(uint8_t*)0x7fff001fef92 = t559;
    *(uint8_t*)0x7fff001fef91 = t560;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t561;
    *(uint8_t*)0x7fff001fef9e = t562;
    *(uint8_t*)0x7fff001fef9d = t563;
    *(uint8_t*)0x7fff001fef9c = t564;
    *(uint8_t*)0x7fff001fef9b = t565;
    *(uint8_t*)0x7fff001fef9a = t566;
    *(uint8_t*)0x7fff001fef99 = t567;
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
    *(uint8_t*)0x7fff001fefb7 = t568;
    *(uint8_t*)0x7fff001fefb6 = t569;
    *(uint8_t*)0x7fff001fefb5 = t570;
    *(uint8_t*)0x7fff001fefb4 = t571;
    *(uint8_t*)0x7fff001fefb3 = t572;
    *(uint8_t*)0x7fff001fefb2 = t573;
    *(uint8_t*)0x7fff001fefb1 = t574;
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

    // 0x140427071: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f5507: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f5518: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428b1c41: push rbp
    *(uint8_t*)0x7fff001fee37 = t547;
    *(uint8_t*)0x7fff001fee36 = t548;
    *(uint8_t*)0x7fff001fee35 = t549;
    *(uint8_t*)0x7fff001fee34 = t550;
    *(uint8_t*)0x7fff001fee33 = t551;
    *(uint8_t*)0x7fff001fee32 = t552;
    *(uint8_t*)0x7fff001fee31 = t553;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428b1c54: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t575;
    *(uint8_t*)0x7fff001fedce = t576;
    *(uint8_t*)0x7fff001fedcd = t577;
    *(uint8_t*)0x7fff001fedcc = t578;
    *(uint8_t*)0x7fff001fedcb = t579;
    *(uint8_t*)0x7fff001fedca = t580;
    *(uint8_t*)0x7fff001fedc9 = t581;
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
    *(uint8_t*)0x7fff001fedff = t582;
    *(uint8_t*)0x7fff001fedfe = t583;
    *(uint8_t*)0x7fff001fedfd = t584;
    *(uint8_t*)0x7fff001fedfc = t585;
    *(uint8_t*)0x7fff001fedfb = t586;
    *(uint8_t*)0x7fff001fedfa = t587;
    *(uint8_t*)0x7fff001fedf9 = t588;
    *(uint64_t*)0x7fff001fedf8 = v2842;

    // 0x1428b1c91: cmp rcx, rax
    *(bytes<0>*)<sym> = t589;

    // 0x1428b1c94: mov r15d, esi
    *(bytes<0>*)<sym> = t590;

    // 0x1428b1c97: adc r15d, 0
    *(bytes<0>*)<sym> = t591;

    // 0x1428b1cac: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t592;
    *(uint8_t*)0x7fff001fed4e = t593;
    *(uint8_t*)0x7fff001fed4d = t594;
    *(uint8_t*)0x7fff001fed4c = t595;
    *(uint8_t*)0x7fff001fed4b = t596;
    *(uint8_t*)0x7fff001fed4a = t597;
    *(uint8_t*)0x7fff001fed49 = t598;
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
    *(uint8_t*)0x7fff001fee07 = t599;
    *(uint8_t*)0x7fff001fee06 = t600;
    *(uint8_t*)0x7fff001fee05 = t601;
    *(uint8_t*)0x7fff001fee04 = t602;
    *(uint8_t*)0x7fff001fee03 = t603;
    *(uint8_t*)0x7fff001fee02 = t604;
    *(uint8_t*)0x7fff001fee01 = t605;
    *(uint64_t*)0x7fff001fee00 = v2938;

    // 0x1428b1ceb: xor edi, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x1428b1e02: movzx eax, al
    *(bytes<0>*)<sym> = t607;
    *(bytes<0>*)<sym> = t608;

    // 0x1428b1e05: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t609;
    *(uint8_t*)0x7fff001fedf6 = t610;
    *(uint8_t*)0x7fff001fedf5 = t611;
    *(uint8_t*)0x7fff001fedf4 = t612;
    *(uint8_t*)0x7fff001fedf3 = t613;
    *(uint8_t*)0x7fff001fedf2 = t614;
    *(uint8_t*)0x7fff001fedf1 = t615;
    *(uint64_t*)0x7fff001fedf0 = v3321;

    // 0x1428b1e0d: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t616;
    *(uint8_t*)0x7fff001fede6 = t617;
    *(uint8_t*)0x7fff001fede5 = t618;
    *(uint8_t*)0x7fff001fede4 = t619;
    *(uint8_t*)0x7fff001fede3 = t620;
    *(uint8_t*)0x7fff001fede2 = t621;
    *(uint8_t*)0x7fff001fede1 = t622;
    *(uint64_t*)0x7fff001fede0 = v3334;

    // 0x1428b1e1d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x6f464d7881117810;

    // 0x1428b1e34: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t623;
    *(uint8_t*)0x7fff001fee2e = t624;
    *(uint8_t*)0x7fff001fee2d = t625;
    *(uint8_t*)0x7fff001fee2c = t626;
    *(uint8_t*)0x7fff001fee2b = t627;
    *(uint8_t*)0x7fff001fee2a = t628;
    *(uint8_t*)0x7fff001fee29 = t629;
    *(uint64_t*)0x7fff001fee28 = v3386;

    // 0x1428b1e47: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x5aa2464b36b20592;

    // 0x1428b1e4d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3420;

    // 0x1428b1e5d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x12ebfc0978fbd98;

    // 0x1428b1e63: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xc6;
    *(uint8_t*)0x7fff001fedde = 0x81;
    *(uint8_t*)0x7fff001feddd = 0x5c;
    *(uint8_t*)0x7fff001feddc = 0xd8;
    *(uint8_t*)0x7fff001feddb = 0x1a;
    *(uint8_t*)0x7fff001fedda = 0xaa;
    *(uint8_t*)0x7fff001fedd9 = 0x1d;
    *(uint64_t*)0x7fff001fedd8 = v3317;

    // 0x1428b1e6a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3463;

    // 0x1428b1f0a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t630;
    *(uint8_t*)0x7fff001fed96 = t631;
    *(uint8_t*)0x7fff001fed95 = t632;
    *(uint8_t*)0x7fff001fed94 = t633;
    *(uint8_t*)0x7fff001fed93 = t634;
    *(uint8_t*)0x7fff001fed92 = t635;
    *(uint8_t*)0x7fff001fed91 = t636;
    *(uint64_t*)0x7fff001fed90 = v3565;

    // 0x1428b1f24: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3401;

    // 0x1428b1f70: cmp r10, rcx
    *(bytes<0>*)<sym> = t637;

    // 0x1428b1f7b: movzx ecx, bl
    *(bytes<0>*)<sym> = t638;
    *(bytes<0>*)<sym> = t639;

    // 0x1428b1f7e: and eax, ecx
    *(bytes<0>*)<sym> = t640;

    // 0x1428b1f80: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t641;
    *(uint8_t*)0x7fff001fedc6 = t642;
    *(uint8_t*)0x7fff001fedc5 = t643;
    *(uint8_t*)0x7fff001fedc4 = t644;
    *(uint8_t*)0x7fff001fedc3 = t645;
    *(uint8_t*)0x7fff001fedc2 = t646;
    *(uint8_t*)0x7fff001fedc1 = t647;
    *(uint64_t*)0x7fff001fedc0 = v3791;

    // 0x1428b2001: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t648;
    *(uint8_t*)0x7fff001fed76 = t649;
    *(uint8_t*)0x7fff001fed75 = t650;
    *(uint8_t*)0x7fff001fed74 = t651;
    *(uint8_t*)0x7fff001fed73 = t652;
    *(uint8_t*)0x7fff001fed72 = t653;
    *(uint8_t*)0x7fff001fed71 = t654;
    *(uint64_t*)0x7fff001fed70 = v3815;

    // 0x1428b202d: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t655;
    *(uint8_t*)0x7fff001fed7e = t656;
    *(uint8_t*)0x7fff001fed7d = t657;
    *(uint8_t*)0x7fff001fed7c = t658;
    *(uint8_t*)0x7fff001fed7b = t659;
    *(uint8_t*)0x7fff001fed7a = t660;
    *(uint8_t*)0x7fff001fed79 = t661;
    *(uint64_t*)0x7fff001fed78 = v3900;

    // 0x1428b2101: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t662;
    *(uint8_t*)0x7fff001feda6 = t663;
    *(uint8_t*)0x7fff001feda5 = t664;
    *(uint8_t*)0x7fff001feda4 = t665;
    *(uint8_t*)0x7fff001feda3 = t666;
    *(uint8_t*)0x7fff001feda2 = t667;
    *(uint8_t*)0x7fff001feda1 = t668;
    *(uint64_t*)0x7fff001feda0 = v3476;

    // 0x1428b2137: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t669;
    *(uint8_t*)0x7fff001fed86 = t670;
    *(uint8_t*)0x7fff001fed85 = t671;
    *(uint8_t*)0x7fff001fed84 = t672;
    *(uint8_t*)0x7fff001fed83 = t673;
    *(uint8_t*)0x7fff001fed82 = t674;
    *(uint8_t*)0x7fff001fed81 = t675;
    *(uint64_t*)0x7fff001fed80 = v4212;

    // 0x1428b214b: and eax, esi
    *(bytes<0>*)<sym> = t676;

    // 0x1428b214d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t677;
    *(uint8_t*)0x7fff001fedd6 = t678;
    *(uint8_t*)0x7fff001fedd5 = t679;
    *(uint8_t*)0x7fff001fedd4 = t680;
    *(uint8_t*)0x7fff001fedd3 = t681;
    *(uint8_t*)0x7fff001fedd2 = t682;
    *(uint8_t*)0x7fff001fedd1 = t683;
    *(uint64_t*)0x7fff001fedd0 = v4333;

    // 0x1428b219d: cmp r14, rcx
    *(bytes<0>*)<sym> = t684;

    // 0x1428b21a8: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t685;
    *(uint8_t*)0x7fff001fee26 = t686;
    *(uint8_t*)0x7fff001fee25 = t687;
    *(uint8_t*)0x7fff001fee24 = t688;
    *(uint8_t*)0x7fff001fee23 = t689;
    *(uint8_t*)0x7fff001fee22 = t690;
    *(uint8_t*)0x7fff001fee21 = t691;
    *(uint64_t*)0x7fff001fee20 = v4448;

    // 0x1428b21b5: movzx edx, r9b
    *(bytes<0>*)<sym> = t692;
    *(bytes<0>*)<sym> = t693;

    // 0x1428b21b9: and esi, edx
    *(bytes<0>*)<sym> = t694;

    // 0x1428b21be: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t695;
    *(uint8_t*)0x7fff001fed16 = t696;
    *(uint8_t*)0x7fff001fed15 = t697;
    *(uint8_t*)0x7fff001fed14 = t698;
    *(uint8_t*)0x7fff001fed13 = t699;
    *(uint8_t*)0x7fff001fed12 = t700;
    *(uint8_t*)0x7fff001fed11 = t701;
    *(uint64_t*)0x7fff001fed10 = v4470;

    // 0x1428b21cc: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t702;
    *(uint8_t*)0x7fff001fed8e = t703;
    *(uint8_t*)0x7fff001fed8d = t704;
    *(uint8_t*)0x7fff001fed8c = t705;
    *(uint8_t*)0x7fff001fed8b = t706;
    *(uint8_t*)0x7fff001fed8a = t707;
    *(uint8_t*)0x7fff001fed89 = t708;
    *(uint64_t*)0x7fff001fed88 = v4492;

    // 0x1428b21d7: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4510;

    // 0x1428b21e2: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4523;

    // 0x1428b21ef: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4538;

    // 0x1428b21f9: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4556;

    // 0x1428b220d: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t709;
    *(uint8_t*)0x7fff001fed0e = t710;
    *(uint8_t*)0x7fff001fed0d = t711;
    *(uint8_t*)0x7fff001fed0c = t712;
    *(uint8_t*)0x7fff001fed0b = t713;
    *(uint8_t*)0x7fff001fed0a = t714;
    *(uint8_t*)0x7fff001fed09 = t715;
    *(uint64_t*)0x7fff001fed08 = v4592;

    // 0x1428b2238: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4626;

    // 0x1428b2247: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4641;

    // 0x1428b2260: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x8a;
    *(uint8_t*)0x7fff001fed06 = 0xa2;
    *(uint8_t*)0x7fff001fed05 = 0xa1;
    *(uint8_t*)0x7fff001fed04 = 0xba;
    *(uint8_t*)0x7fff001fed03 = 0x25;
    *(uint8_t*)0x7fff001fed02 = 0x9c;
    *(uint8_t*)0x7fff001fed01 = 0x94;
    *(uint64_t*)0x7fff001fed00 = v4660;

    // 0x1428b226c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t716;
    *(uint8_t*)0x7fff001fed66 = t717;
    *(uint8_t*)0x7fff001fed65 = t718;
    *(uint8_t*)0x7fff001fed64 = t719;
    *(uint8_t*)0x7fff001fed63 = t720;
    *(uint8_t*)0x7fff001fed62 = t721;
    *(uint8_t*)0x7fff001fed61 = t722;
    *(uint64_t*)0x7fff001fed60 = v4673;

    // 0x1428b2278: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t723;
    *(uint8_t*)0x7fff001fed1e = t724;
    *(uint8_t*)0x7fff001fed1d = t725;
    *(uint8_t*)0x7fff001fed1c = t726;
    *(uint8_t*)0x7fff001fed1b = t727;
    *(uint8_t*)0x7fff001fed1a = t728;
    *(uint8_t*)0x7fff001fed19 = t729;
    *(uint64_t*)0x7fff001fed18 = v4686;

    // 0x1428b228c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v4701;

    // 0x1428b229b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v4714;

    // 0x1428b22a7: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t730;
    *(uint8_t*)0x7fff001fecfe = t731;
    *(uint8_t*)0x7fff001fecfd = t732;
    *(uint8_t*)0x7fff001fecfc = t733;
    *(uint8_t*)0x7fff001fecfb = t734;
    *(uint8_t*)0x7fff001fecfa = t735;
    *(uint8_t*)0x7fff001fecf9 = t736;
    *(uint64_t*)0x7fff001fecf8 = v4727;

    // 0x1428b22b6: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t737;
    *(uint8_t*)0x7fff001fecf6 = t738;
    *(uint8_t*)0x7fff001fecf5 = t739;
    *(uint8_t*)0x7fff001fecf4 = t740;
    *(uint8_t*)0x7fff001fecf3 = t741;
    *(uint8_t*)0x7fff001fecf2 = t742;
    *(uint8_t*)0x7fff001fecf1 = t743;
    *(uint64_t*)0x7fff001fecf0 = v4740;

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
    *(uint64_t*)0x7fff001fed38 = v4759;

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
    *(bytes<0>*)<sym> = t744;

    // 0x1428b23c1: adc esi, 0
    *(bytes<0>*)<sym> = t745;

    // 0x1428b23f3: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t746;
    *(uint8_t*)0x7fff001fee26 = t747;
    *(uint8_t*)0x7fff001fee25 = t748;
    *(uint8_t*)0x7fff001fee24 = t749;
    *(uint8_t*)0x7fff001fee23 = t750;
    *(uint8_t*)0x7fff001fee22 = t751;
    *(uint8_t*)0x7fff001fee21 = t752;
    *(uint64_t*)0x7fff001fee20 = v5222;

    // 0x1428b2402: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t753;
    *(uint8_t*)0x7fff001fed9e = t754;
    *(uint8_t*)0x7fff001fed9d = t755;
    *(uint8_t*)0x7fff001fed9c = t756;
    *(uint8_t*)0x7fff001fed9b = t757;
    *(uint8_t*)0x7fff001fed9a = t758;
    *(uint8_t*)0x7fff001fed99 = t759;
    *(uint64_t*)0x7fff001fed98 = v5245;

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
    *(uint8_t*)0x7fff001fedb7 = t760;
    *(uint8_t*)0x7fff001fedb6 = t761;
    *(uint8_t*)0x7fff001fedb5 = t762;
    *(uint8_t*)0x7fff001fedb4 = t763;
    *(uint8_t*)0x7fff001fedb3 = t764;
    *(uint8_t*)0x7fff001fedb2 = t765;
    *(uint8_t*)0x7fff001fedb1 = t766;
    *(uint64_t*)0x7fff001fedb0 = v5762;

    // 0x1428b25f7: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t767;
    *(uint8_t*)0x7fff001fedae = t768;
    *(uint8_t*)0x7fff001fedad = t769;
    *(uint8_t*)0x7fff001fedac = t770;
    *(uint8_t*)0x7fff001fedab = t771;
    *(uint8_t*)0x7fff001fedaa = t772;
    *(uint8_t*)0x7fff001feda9 = t773;
    *(uint64_t*)0x7fff001feda8 = v5963;

    // 0x1428b2633: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6030;

    // 0x1428b26bd: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b26fa: cmp r13, r9
    *(bytes<0>*)<sym> = v6104;

    // 0x1428b2700: cmp rdi, r9
    *(bytes<0>*)<sym> = v6135;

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
    *(uint64_t*)0x7fff001fee20 = v6621;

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
    *(uint64_t*)0x7fff001fed98 = v7101;

    // 0x1428b2945: cmp rsi, rcx
    *(bytes<0>*)<sym> = t774;

    // 0x1428b2948: adc edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t775;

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
    *(uint64_t*)0x7fff001fedf8 = v7397;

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
    *(uint64_t*)0x7fff001fee18 = v7680;

    // 0x1428b2ac1: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001ff00f = 0x84;
    *(uint8_t*)0x7fff001ff00e = 0x3e;
    *(uint8_t*)0x7fff001ff00d = 0x5;
    *(uint8_t*)0x7fff001ff00c = 0x99;
    *(uint8_t*)0x7fff001ff00b = 0x25;
    *(uint8_t*)0x7fff001ff00a = 0xcd;
    *(uint8_t*)0x7fff001ff009 = 0x80;
    *(uint64_t*)0x7fff001ff008 = v7157;

    // 0x1428b2acc: mov byte ptr [r12 + rax], dl
    *(uint8_t*)0x7fff001fed40 = 0xb7;

    // 0x1428b2bf9: cmp r10, rax
    *(bytes<0>*)<sym> = t776;

    // 0x1428b2c04: and eax, esi
    *(bytes<0>*)<sym> = t777;

    // 0x1428b2c06: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t778;
    *(uint8_t*)0x7fff001fee0e = t779;
    *(uint8_t*)0x7fff001fee0d = t780;
    *(uint8_t*)0x7fff001fee0c = t781;
    *(uint8_t*)0x7fff001fee0b = t782;
    *(uint8_t*)0x7fff001fee0a = t783;
    *(uint8_t*)0x7fff001fee09 = t784;
    *(uint64_t*)0x7fff001fee08 = v8123;

    // 0x1428b2c96: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t785;
    *(uint8_t*)0x7fff001fee16 = t786;
    *(uint8_t*)0x7fff001fee15 = t787;
    *(uint8_t*)0x7fff001fee14 = t788;
    *(uint8_t*)0x7fff001fee13 = t789;
    *(uint8_t*)0x7fff001fee12 = t790;
    *(uint8_t*)0x7fff001fee11 = t791;
    *(uint64_t*)0x7fff001fee10 = v8257;

    // 0x1428b2cab: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t792;
    *(uint8_t*)0x7fff001fed96 = t793;
    *(uint8_t*)0x7fff001fed95 = t794;
    *(uint8_t*)0x7fff001fed94 = t795;
    *(uint8_t*)0x7fff001fed93 = t796;
    *(uint8_t*)0x7fff001fed92 = t797;
    *(uint8_t*)0x7fff001fed91 = t798;
    *(uint64_t*)0x7fff001fed90 = v8294;

    // 0x1428b2dc2: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t799;
    *(uint8_t*)0x7fff001fee2e = t800;
    *(uint8_t*)0x7fff001fee2d = t801;
    *(uint8_t*)0x7fff001fee2c = t802;
    *(uint8_t*)0x7fff001fee2b = t803;
    *(uint8_t*)0x7fff001fee2a = t804;
    *(uint8_t*)0x7fff001fee29 = t805;
    *(uint64_t*)0x7fff001fee28 = v8629;

    // 0x1428b2e07: mov r9d, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t806;

    // 0x1428b2e1e: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t807;
    *(uint8_t*)0x7fff001fed5e = t808;
    *(uint8_t*)0x7fff001fed5d = t809;
    *(uint8_t*)0x7fff001fed5c = t810;
    *(uint8_t*)0x7fff001fed5b = t811;
    *(uint8_t*)0x7fff001fed5a = t812;
    *(uint8_t*)0x7fff001fed59 = t813;
    *(uint64_t*)0x7fff001fed58 = v8722;

    // 0x1428b2e57: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t814;
    *(uint8_t*)0x7fff001fee1e = t815;
    *(uint8_t*)0x7fff001fee1d = t816;
    *(uint8_t*)0x7fff001fee1c = t817;
    *(uint8_t*)0x7fff001fee1b = t818;
    *(uint8_t*)0x7fff001fee1a = t819;
    *(uint8_t*)0x7fff001fee19 = t820;
    *(uint64_t*)0x7fff001fee18 = v8760;

    // 0x1428b2e6f: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t821;
    *(uint8_t*)0x7fff001fed76 = t822;
    *(uint8_t*)0x7fff001fed75 = t823;
    *(uint8_t*)0x7fff001fed74 = t824;
    *(uint8_t*)0x7fff001fed73 = t825;
    *(uint8_t*)0x7fff001fed72 = t826;
    *(uint8_t*)0x7fff001fed71 = t827;
    *(uint64_t*)0x7fff001fed70 = v8801;

    // 0x1428b2e80: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t828;
    *(uint8_t*)0x7fff001fed4e = t829;
    *(uint8_t*)0x7fff001fed4d = t830;
    *(uint8_t*)0x7fff001fed4c = t831;
    *(uint8_t*)0x7fff001fed4b = t832;
    *(uint8_t*)0x7fff001fed4a = t833;
    *(uint8_t*)0x7fff001fed49 = t834;
    *(uint64_t*)0x7fff001fed48 = v8822;

    // 0x1428b2e98: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t835;
    *(uint8_t*)0x7fff001fed7e = t836;
    *(uint8_t*)0x7fff001fed7d = t837;
    *(uint8_t*)0x7fff001fed7c = t838;
    *(uint8_t*)0x7fff001fed7b = t839;
    *(uint8_t*)0x7fff001fed7a = t840;
    *(uint8_t*)0x7fff001fed79 = t841;
    *(uint64_t*)0x7fff001fed78 = v8851;

    // 0x1428b2ecb: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t842;
    *(uint8_t*)0x7fff001fee06 = t843;
    *(uint8_t*)0x7fff001fee05 = t844;
    *(uint8_t*)0x7fff001fee04 = t845;
    *(uint8_t*)0x7fff001fee03 = t846;
    *(uint8_t*)0x7fff001fee02 = t847;
    *(uint8_t*)0x7fff001fee01 = t848;
    *(uint64_t*)0x7fff001fee00 = v8894;

    // 0x1428b2ed9: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t849;
    *(uint8_t*)0x7fff001fedb6 = t850;
    *(uint8_t*)0x7fff001fedb5 = t851;
    *(uint8_t*)0x7fff001fedb4 = t852;
    *(uint8_t*)0x7fff001fedb3 = t853;
    *(uint8_t*)0x7fff001fedb2 = t854;
    *(uint8_t*)0x7fff001fedb1 = t855;
    *(uint64_t*)0x7fff001fedb0 = v8920;

    // 0x1428b2ef8: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t856;
    *(uint8_t*)0x7fff001fed66 = t857;
    *(uint8_t*)0x7fff001fed65 = t858;
    *(uint8_t*)0x7fff001fed64 = t859;
    *(uint8_t*)0x7fff001fed63 = t860;
    *(uint8_t*)0x7fff001fed62 = t861;
    *(uint8_t*)0x7fff001fed61 = t862;
    *(uint64_t*)0x7fff001fed60 = v8963;

    // 0x1428b2f49: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t863;
    *(uint8_t*)0x7fff001fee16 = t864;
    *(uint8_t*)0x7fff001fee15 = t865;
    *(uint8_t*)0x7fff001fee14 = t866;
    *(uint8_t*)0x7fff001fee13 = t867;
    *(uint8_t*)0x7fff001fee12 = t868;
    *(uint8_t*)0x7fff001fee11 = t869;
    *(uint64_t*)0x7fff001fee10 = v9052;

    // 0x1428b2f8a: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t870;
    *(uint8_t*)0x7fff001fedae = t871;
    *(uint8_t*)0x7fff001fedad = t872;
    *(uint8_t*)0x7fff001fedac = t873;
    *(uint8_t*)0x7fff001fedab = t874;
    *(uint8_t*)0x7fff001fedaa = t875;
    *(uint8_t*)0x7fff001feda9 = t876;
    *(uint64_t*)0x7fff001feda8 = v9131;

    // 0x1428b2fa3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t877;
    *(uint8_t*)0x7fff001fee26 = t878;
    *(uint8_t*)0x7fff001fee25 = t879;
    *(uint8_t*)0x7fff001fee24 = t880;
    *(uint8_t*)0x7fff001fee23 = t881;
    *(uint8_t*)0x7fff001fee22 = t882;
    *(uint8_t*)0x7fff001fee21 = t883;
    *(uint64_t*)0x7fff001fee20 = v9168;

    // 0x1428b2fbc: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t884;
    *(uint8_t*)0x7fff001fedf6 = t885;
    *(uint8_t*)0x7fff001fedf5 = t886;
    *(uint8_t*)0x7fff001fedf4 = t887;
    *(uint8_t*)0x7fff001fedf3 = t888;
    *(uint8_t*)0x7fff001fedf2 = t889;
    *(uint8_t*)0x7fff001fedf1 = t890;
    *(uint64_t*)0x7fff001fedf0 = v9201;

    // 0x1428b2fd4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t891;
    *(uint8_t*)0x7fff001fed86 = t892;
    *(uint8_t*)0x7fff001fed85 = t893;
    *(uint8_t*)0x7fff001fed84 = t894;
    *(uint8_t*)0x7fff001fed83 = t895;
    *(uint8_t*)0x7fff001fed82 = t896;
    *(uint8_t*)0x7fff001fed81 = t897;
    *(uint64_t*)0x7fff001fed80 = v9234;

    // 0x1428b2fef: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t898;
    *(uint8_t*)0x7fff001fed8e = t899;
    *(uint8_t*)0x7fff001fed8d = t900;
    *(uint8_t*)0x7fff001fed8c = t901;
    *(uint8_t*)0x7fff001fed8b = t902;
    *(uint8_t*)0x7fff001fed8a = t903;
    *(uint8_t*)0x7fff001fed89 = t904;
    *(uint64_t*)0x7fff001fed88 = v9267;

    // 0x1428b300a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t905;
    *(uint8_t*)0x7fff001feda6 = t906;
    *(uint8_t*)0x7fff001feda5 = t907;
    *(uint8_t*)0x7fff001feda4 = t908;
    *(uint8_t*)0x7fff001feda3 = t909;
    *(uint8_t*)0x7fff001feda2 = t910;
    *(uint8_t*)0x7fff001feda1 = t911;
    *(uint64_t*)0x7fff001feda0 = v9300;

    // 0x1428b3014: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t912;
    *(uint8_t*)0x7fff001fedd6 = t913;
    *(uint8_t*)0x7fff001fedd5 = t914;
    *(uint8_t*)0x7fff001fedd4 = t915;
    *(uint8_t*)0x7fff001fedd3 = t916;
    *(uint8_t*)0x7fff001fedd2 = t917;
    *(uint8_t*)0x7fff001fedd1 = t918;
    *(uint64_t*)0x7fff001fedd0 = v9315;

    // 0x1428b309b: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t919;
    *(uint8_t*)0x7fff001fee46 = t920;
    *(uint8_t*)0x7fff001fee45 = t921;
    *(uint8_t*)0x7fff001fee44 = t922;
    *(uint8_t*)0x7fff001fee43 = t923;
    *(uint8_t*)0x7fff001fee42 = t924;
    *(uint8_t*)0x7fff001fee41 = t925;
    *(uint64_t*)0x7fff001fee40 = v9498;

    // 0x1428b309e: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t926;
    *(uint8_t*)0x7fff001fee4e = t927;
    *(uint8_t*)0x7fff001fee4d = t928;
    *(uint8_t*)0x7fff001fee4c = t929;
    *(uint8_t*)0x7fff001fee4b = t930;
    *(uint8_t*)0x7fff001fee4a = t931;
    *(uint8_t*)0x7fff001fee49 = t932;
    *(uint64_t*)0x7fff001fee48 = v9488;

    // 0x1428b3104: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t933;
    *(uint8_t*)0x7fff001fee76 = t934;
    *(uint8_t*)0x7fff001fee75 = t935;
    *(uint8_t*)0x7fff001fee74 = t936;
    *(uint8_t*)0x7fff001fee73 = t937;
    *(uint8_t*)0x7fff001fee72 = t938;
    *(uint8_t*)0x7fff001fee71 = t939;
    *(uint64_t*)0x7fff001fee70 = v9619;

    // 0x1428b310f: mov qword ptr [r8 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t940;
    *(uint8_t*)0x7fff001feece = t941;
    *(uint8_t*)0x7fff001feecd = t942;
    *(uint8_t*)0x7fff001feecc = t943;
    *(uint8_t*)0x7fff001feecb = t944;
    *(uint8_t*)0x7fff001feeca = t945;
    *(uint8_t*)0x7fff001feec9 = t946;
    *(uint64_t*)0x7fff001feec8 = v9640;

    // 0x1428b3170: mov qword ptr [r8 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t947;
    *(uint8_t*)0x7fff001fef2e = t948;
    *(uint8_t*)0x7fff001fef2d = t949;
    *(uint8_t*)0x7fff001fef2c = t950;
    *(uint8_t*)0x7fff001fef2b = t951;
    *(uint8_t*)0x7fff001fef2a = t952;
    *(uint8_t*)0x7fff001fef29 = t953;
    *(uint64_t*)0x7fff001fef28 = v9715;

    // 0x1428b31dd: mov qword ptr [r8 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t954;
    *(uint8_t*)0x7fff001fef36 = t955;
    *(uint8_t*)0x7fff001fef35 = t956;
    *(uint8_t*)0x7fff001fef34 = t957;
    *(uint8_t*)0x7fff001fef33 = t958;
    *(uint8_t*)0x7fff001fef32 = t959;
    *(uint8_t*)0x7fff001fef31 = t960;
    *(uint64_t*)0x7fff001fef30 = v9905;

    // 0x1428b31eb: mov qword ptr [r8 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9924;

    // 0x1428b31f9: mov qword ptr [r8 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9943;

    // 0x1428b3294: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t961;
    *(uint8_t*)0x7fff001fefb6 = t962;
    *(uint8_t*)0x7fff001fefb5 = t963;
    *(uint8_t*)0x7fff001fefb4 = t964;
    *(uint8_t*)0x7fff001fefb3 = t965;
    *(uint8_t*)0x7fff001fefb2 = t966;
    *(uint8_t*)0x7fff001fefb1 = t967;
    *(uint64_t*)0x7fff001fefb0 = v10150;

    // 0x1428b32b7: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t968;
    *(uint8_t*)0x7fff001fefde = t969;
    *(uint8_t*)0x7fff001fefdd = t970;
    *(uint8_t*)0x7fff001fefdc = t971;
    *(uint8_t*)0x7fff001fefdb = t972;
    *(uint8_t*)0x7fff001fefda = t973;
    *(uint8_t*)0x7fff001fefd9 = t974;
    *(uint64_t*)0x7fff001fefd8 = v10189;

    // 0x1403c3c5b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x3c;
    *(uint64_t*)0x7fff001fee38 = 0x1403c3c60;

    // 0x1403c3c68: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x3c;
    *(uint64_t*)0x7fff001feff8 = 0x1403c3c6c;

    // 0x843e059925cd8064: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t975;
    *(uint8_t*)0x843e059925cd8064 = t975;

    // 0x843e059925cd8066: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t976;
    *(uint8_t*)0x843e059925cd8064 = t976;

    // 0x843e059925cd8068: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t977;
    *(uint8_t*)0x843e059925cd8064 = t977;

    // 0x843e059925cd806a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t978;
    *(uint8_t*)0x843e059925cd8064 = t978;

    // 0x843e059925cd806c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t979;
    *(uint8_t*)0x843e059925cd8064 = t979;

    // 0x843e059925cd806e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t980;
    *(uint8_t*)0x843e059925cd8064 = t980;

    // 0x843e059925cd8070: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t981;
    *(uint8_t*)0x843e059925cd8064 = t981;

    // 0x843e059925cd8072: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t982;
    *(uint8_t*)0x843e059925cd8064 = t982;

    // 0x843e059925cd8074: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t983;
    *(uint8_t*)0x843e059925cd8064 = t983;

    // 0x843e059925cd8076: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t984;
    *(uint8_t*)0x843e059925cd8064 = t984;

    // 0x843e059925cd8078: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t985;
    *(uint8_t*)0x843e059925cd8064 = t985;

    // 0x843e059925cd807a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t986;
    *(uint8_t*)0x843e059925cd8064 = t986;

    // 0x843e059925cd807c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t987;
    *(uint8_t*)0x843e059925cd8064 = t987;

    // 0x843e059925cd807e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t988;
    *(uint8_t*)0x843e059925cd8064 = t988;

    // 0x843e059925cd8080: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t989;
    *(uint8_t*)0x843e059925cd8064 = t989;

    // 0x843e059925cd8082: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t990;
    *(uint8_t*)0x843e059925cd8064 = t990;

    // 0x843e059925cd8084: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t991;
    *(uint8_t*)0x843e059925cd8064 = t991;

    // 0x843e059925cd8086: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t992;
    *(uint8_t*)0x843e059925cd8064 = t992;

    // 0x843e059925cd8088: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t993;
    *(uint8_t*)0x843e059925cd8064 = t993;

    // 0x843e059925cd808a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t994;
    *(uint8_t*)0x843e059925cd8064 = t994;

    // 0x843e059925cd808c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t995;
    *(uint8_t*)0x843e059925cd8064 = t995;

    // 0x843e059925cd808e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t996;
    *(uint8_t*)0x843e059925cd8064 = t996;

    // 0x843e059925cd8090: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t997;
    *(uint8_t*)0x843e059925cd8064 = t997;

    // 0x843e059925cd8092: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t998;
    *(uint8_t*)0x843e059925cd8064 = t998;

    // 0x843e059925cd8094: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t999;
    *(uint8_t*)0x843e059925cd8064 = t999;

    // 0x843e059925cd8096: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t1000;
    *(uint8_t*)0x843e059925cd8064 = t1000;

    // 0x843e059925cd8098: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t1001;
    *(uint8_t*)0x843e059925cd8064 = t1001;

    // 0x843e059925cd809a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t1002;
    *(uint8_t*)0x843e059925cd8064 = t1002;

    // 0x843e059925cd809c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t1003;
    *(uint8_t*)0x843e059925cd8064 = t1003;

    // 0x843e059925cd809e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t1004;
    *(uint8_t*)0x843e059925cd8064 = t1004;

    // 0x843e059925cd80a0: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t1005;
    *(uint8_t*)0x843e059925cd8064 = t1005;

    // 0x843e059925cd80a2: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t1006;
    *(uint8_t*)0x843e059925cd8064 = t1006;

    // 0x843e059925cd80a4: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t1007;
    *(uint8_t*)0x843e059925cd8064 = t1007;

    // 0x843e059925cd80a6: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t1008;
    *(uint8_t*)0x843e059925cd8064 = t1008;

    // 0x843e059925cd80a8: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t1009;
    *(uint8_t*)0x843e059925cd8064 = t1009;

    // 0x843e059925cd80aa: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t1010;
    *(uint8_t*)0x843e059925cd8064 = t1010;

    // 0x843e059925cd80ac: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t1011;
    *(uint8_t*)0x843e059925cd8064 = t1011;

    // 0x843e059925cd80ae: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t1012;
    *(uint8_t*)0x843e059925cd8064 = t1012;

    // 0x843e059925cd80b0: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t1013;
    *(uint8_t*)0x843e059925cd8064 = t1013;

    // 0x843e059925cd80b2: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t1014;
    *(uint8_t*)0x843e059925cd8064 = t1014;

    // 0x843e059925cd80b4: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t1015;
    *(uint8_t*)0x843e059925cd8064 = t1015;
```
