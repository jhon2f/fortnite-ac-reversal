# Devirtualized pseudocode — chain driver_14042fecf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042fecf` |
| seed | `0x19de447f6aa9d63` |
| insns_emulated | `4000` |
| expected_insns | `1074` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5671172bea5827da` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1383 |
| raw mem_writes | 8008 |
| stmts after lifting | 5017 |
| constant-only writes before fold | 3041 |
| constant-only writes after fold  | 3041 |
| byte-stores coalesced | 377 |
| stmts killed by DCE | 2195 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.31 |

## Final register state (meta.final_regs)

```
   rax = 0x38ff2d2cbbb4c4be
   rcx = 0xc7496f1790f360d7
   rdx = 0x0
   r12 = 0x7fff001feec4
   r13 = 0x2000000
   rsp = 0x7fff001fedf8
   rip = 0x5671172bea5827dc
```

## CSE common sub-expressions

```
    t1 = (v2955 ^ v2953)
    t2 = (v2959 * v2953)
    t3 = (v2970 >> 0x3c)
    t4 = (v2979 >> 0x20)
    t5 = (v2981 >> (zext<64>(extract<7:0>(v2972)) & 0x3f))
    t6 = (v2988 ^ v2966)
    t7 = (v2995 * v2953)
    t8 = (v3008 ^ v3006)
    t9 = (v3010 * v3006)
   t10 = (v3021 >> 0x3c)
   t11 = (v3030 >> 0x20)
   t12 = (v3032 >> (zext<64>(extract<7:0>(v3023)) & 0x3f))
   t13 = (v3039 ^ v3017)
   t14 = (v3046 * v3006)
   t15 = (v3053 ^ v3002)
   t16 = (v3066 ^ v3064)
   t17 = (v3079 * v3064)
   t18 = (v3090 >> 0x3c)
   t19 = (v3099 >> 0x20)
   t20 = (v3101 >> (zext<64>(extract<7:0>(v3092)) & 0x3f))
   t21 = (v3115 ^ v3057)
   t22 = (v3108 ^ v3086)
   t23 = (v3124 * v3064)
   t24 = (v3131 ^ v3002)
   t25 = (v3142 ^ v3135)
   t26 = (v3144 | v3117)
   t27 = (v3171 ^ v3169)
   t28 = (v3173 * v3169)
   t29 = (v3184 >> 0x3c)
   t30 = (v3193 >> 0x20)
   t31 = (v3195 >> (zext<64>(extract<7:0>(v3186)) & 0x3f))
   t32 = (v3202 ^ v3180)
   t33 = (v3209 * v3169)
   t34 = (v3216 ^ v3002)
   t35 = (v3227 ^ v3220)
   t36 = (v3247 * v3255)
   t37 = (v3261 >> 0x36)
   t38 = (v3283 * v3270)
   t39 = (v3300 >> 0x1b)
   t40 = zext<?>(v3311)
   t41 = zext<?>(v3314)
   t42 = zext<?>(v3322)
   t43 = zext<?>(v3325)
   t44 = zext<?>(v3333)
   t45 = zext<?>(v3353)
   t46 = zext<?>(v3356)
   t47 = zext<?>(v3364)
   t48 = concat(0x0, (((~(v3383) & ~(v3387)) == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3391)
   t50 = zext<?>(v3400)
   t51 = zext<?>(v3411)
   t52 = concat(0x0, (((~(v3428) & ~(v3432)) == 1) ? 0x1 : 0x0))
   t53 = concat(0x0, ((v3448 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v3452)
   t55 = zext<?>(v3460)
   t56 = zext<?>(v3468)
   t57 = concat(0x0, ((v3489 == 0) ? 0x1 : 0x0))
   t58 = zext<?>(v3493)
   t59 = concat(0x0, ((v3515 == 0) ? 0x1 : 0x0))
   t60 = concat(0x0, ((v3515 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v3521)
   t62 = zext<?>(v3529)
   t63 = (v3546 + v3255)
   t64 = (v3548 + v3539)
   t65 = (v3401 << 0x1b)
   t66 = (v3365 | v3564)
   t67 = zext<?>(v3578)
   t68 = zext<?>(v3581)
   t69 = (v3469 << 0x36)
   t70 = (v3571 & v3596)
   t71 = (v3598 | v3589)
   t72 = zext<?>(v3612)
   t73 = zext<?>(v3620)
   t74 = (v3556 >> 0x3f)
   t75 = zext<?>(v3635)
   t76 = concat(extract<63:8>(v3636), (extract<7:0>(v3628) & extract<7:0>(v3620)))
   t77 = (v3647 ^ v3645)
   t78 = (v3649 * v3645)
   t79 = (v3660 >> 0x3c)
   t80 = (v3669 >> 0x20)
   t81 = (v3671 >> (zext<64>(extract<7:0>(v3662)) & 0x3f))
   t82 = concat(extract<63:8>(v3636), ((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620)))
   t83 = (v3678 ^ v3656)
   t84 = (v3692 * v3645)
   t85 = (v3705 ^ v3703)
   t86 = (v3707 * v3703)
   t87 = (v3718 >> 0x3c)
   t88 = (v3727 >> 0x20)
   t89 = (v3729 >> (zext<64>(extract<7:0>(v3720)) & 0x3f))
   t90 = (v3736 ^ v3714)
   t91 = (v3743 * v3703)
   t92 = (v3699 ^ v3750)
   t93 = (v3761 ^ v3754)
   t94 = (v3772 ^ v3770)
   t95 = (v3774 * v3770)
   t96 = (v3785 >> 0x3c)
   t97 = (v3794 >> 0x20)
   t98 = (v3796 >> (zext<64>(extract<7:0>(v3787)) & 0x3f))
   t99 = (v3803 ^ v3781)
  t100 = (v3810 * v3770)
  t101 = (v3817 ^ v3750)
  t102 = (v3828 ^ v3821)
  t103 = (v3605 ^ v3837)
  t104 = (v3839 * v3837)
  t105 = (v3850 >> 0x3c)
  t106 = (v3859 >> 0x20)
  t107 = (v3861 >> (zext<64>(extract<7:0>(v3852)) & 0x3f))
  t108 = (v3830 | v3763)
  t109 = (v3868 ^ v3846)
  t110 = (v3882 * v3837)
  t111 = (v3889 ^ v3750)
  t112 = (v3900 ^ v3893)
  t113 = (v3902 | v3875)
  t114 = concat(extract<63:8>(v3530), ((v3914 == 0) ? 0x1 : 0x0))
  t115 = (v3920 ^ v3918)
  t116 = (v3922 * v3918)
  t117 = (v3933 >> 0x3c)
  t118 = (v3942 >> 0x20)
  t119 = (v3944 >> (zext<64>(extract<7:0>(v3935)) & 0x3f))
  t120 = (v3951 ^ v3929)
  t121 = (v3958 * v3918)
  t122 = (v3971 ^ v3969)
  t123 = (v3973 * v3969)
  t124 = (v3984 >> 0x3c)
  t125 = (v3993 >> 0x20)
  t126 = (v3995 >> (zext<64>(extract<7:0>(v3986)) & 0x3f))
  t127 = (v4002 ^ v3980)
  t128 = (v4009 * v3969)
  t129 = (v3965 ^ v4016)
  t130 = (v4027 ^ v4020)
  t131 = (v4038 ^ v4036)
  t132 = (v4051 * v4036)
  t133 = (v4062 >> 0x3c)
  t134 = (v4071 >> 0x20)
  t135 = (v4073 >> (zext<64>(extract<7:0>(v4064)) & 0x3f))
  t136 = (v4080 ^ v4058)
  t137 = (v4087 * v4036)
  t138 = (v4094 ^ v4016)
  t139 = (v3255 ^ v4116)
  t140 = (v4118 * v4116)
  t141 = (v4129 >> 0x3c)
  t142 = (v4138 >> 0x20)
  t143 = (v4140 >> (zext<64>(extract<7:0>(v4131)) & 0x3f))
  t144 = (v4154 ^ v4098)
  t145 = (v4156 | v4029)
  t146 = (v4147 ^ v4125)
  t147 = (v4170 * v4116)
  t148 = (v4177 ^ v4016)
  t149 = (v4188 ^ v4181)
  t150 = concat(extract<63:8>(v3636), ~(((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620))))
  t151 = concat(extract<63:8>(v3530), (((v3914 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620)))))
  t152 = concat(extract<63:8>(v3628), (extract<7:0>(v3628) & (((v3914 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620))))))
  t153 = concat(extract<63:8>(v3628), ((extract<7:0>(v3628) & (((v3914 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620))))) ^ (((v3914 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620))))))
  t154 = (v4190 | v4163)
  t155 = concat(0x0, ((v4249 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v4259)
  t157 = (v4260 | v4278)
  t158 = (v4313 * v4326)
  t159 = (v4328 + v2053)
  t160 = (v3229 | v3151)
  t161 = concat(extract<63:8>(v4332), ((v4365 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v4380)
  t163 = concat(extract<63:8>(v4381), ~(((extract<7:0>(v3628) & (((v3914 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620))))) ^ (((v3914 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620)))))))
  t164 = concat(extract<63:8>(v4381), (~(((extract<7:0>(v3628) & (((v3914 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620))))) ^ (((v3914 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620)))))) | ((v4365 == 1) ? 0x1 : 0x0)))
  t165 = concat(extract<63:8>(v4381), ((~(((extract<7:0>(v3628) & (((v3914 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620))))) ^ (((v3914 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620)))))) | ((v4365 == 1) ? 0x1 : 0x0)) & 0xa0))
  t166 = zext<?>(v4400)
  t167 = zext<?>(v4403)
  t168 = (v4404 | v4298)
  t169 = (v4418 * v4411)
  t170 = (v4424 + v4420)
  t171 = (v4426 * v2059)
  t172 = concat(0xe9253228e58dca, ((v4365 == 0) ? 0x1 : 0x0))
  t173 = concat(0xe9253228e58dca, (((v4365 == 0) ? 0x1 : 0x0) & 0x1))
  t174 = zext<?>(v6396)
  t175 = zext<?>(v6400)
  t176 = zext<?>(v6403)
  t177 = (v6433 * v6404)
  t178 = (v6429 + v6441)
  t179 = (v6453 - v6445)
  t180 = (v6465 ^ v6463)
  t181 = (v6467 * v6463)
  t182 = (v6478 >> 0x3c)
  t183 = (v6487 >> 0x20)
  t184 = (v6489 >> (zext<64>(extract<7:0>(v6480)) & 0x3f))
  t185 = (v6496 ^ v6474)
  t186 = (v6503 * v6463)
  t187 = (v6510 ^ v4016)
  t188 = (v6536 - v6355)
  t189 = (v6538 - v6423)
  t190 = (v6546 - v6441)
  t191 = (v6554 - v6532)
  t192 = (v6570 + v6562)
  t193 = (v6588 + v6441)
  t194 = (v6596 + v6532)
  t195 = (v6612 + v6604)
  t196 = (v6572 * v4260)
  t197 = (v6614 + v6622)
  t198 = (v6685 * v6687)
  t199 = (v6687 - v6677)
  t200 = (v6707 - v6677)
  t201 = (v6689 - v6677)
  t202 = (v6727 - v6677)
  t203 = (v6737 + v6784)
  t204 = (v6753 - v6784)
  t205 = (v6761 - v6784)
  t206 = (v6796 * v6404)
  t207 = (v6788 + v6812)
  t208 = (v6804 - v6812)
  t209 = (v6824 * v6832)
  t210 = (v6834 + v6816)
  t211 = (v6848 * v6850)
  t212 = (v6885 | v6865)
  t213 = (v6887 * v6850)
  t214 = (v6900 * v6894)
  t215 = (v6907 + v6852)
  t216 = (v6894 * v6846)
  t217 = (v6919 + v4332)
  t218 = (v6923 * v6832)
  t219 = (v6931 + v6911)
  t220 = (v6947 * v6832)
  t221 = (v6955 + v6945)
  t222 = (v6978 | v6865)
  t223 = (v6980 | v6404)
  t224 = (v6994 * v6987)
  t225 = (v7000 + v6996)
  t226 = (v7002 * v4475)
  t227 = (v7016 * v7018)
  t228 = (v7050 * v7048)
  t229 = (v7052 + v7020)
  t230 = (v7044 * v7014)
  t231 = (v7068 * v7018)
  t232 = (v7074 + v7070)
  t233 = (v7076 + v7064)
  t234 = (v7056 + v7094)
  t235 = (v7064 - v7094)
  t236 = (v7114 * v7018)
  t237 = (v7120 + v7116)
  t238 = (v7130 * v7048)
  t239 = (v7122 + v7106)
  t240 = (v7132 + v7106)
  t241 = (v7136 * v6404)
  t242 = (v7098 + v7152)
  t243 = (v7144 - v7152)
  t244 = (v7164 * v7172)
  t245 = (v7174 + v7156)
  t246 = (v7256 * v7258)
  t247 = (v7276 - v7272)
  t248 = (v7264 - v7272)
  t249 = (v7284 * v6404)
  t250 = (v7300 + v7302)
  t251 = (v7292 - v7302)
  t252 = (v7314 * v7172)
  t253 = (v7322 + v7306)
  t254 = (v7396 | v7172)
  t255 = (v7403 | v6404)
  t256 = (v7410 * v7386)
  t257 = (v7417 + v7378)
  t258 = (v7669 - v7671)
  t259 = (v7673 * v7681)
  t260 = (v7683 + v7671)
  t261 = (v7708 - v7706)
  t262 = (v7710 * v7681)
  t263 = (v7718 + v7706)
  t264 = (v7803 * v7805)
  t265 = (v7805 - v7795)
  t266 = (v7905 * v6404)
  t267 = (v7951 * v6404)
  t268 = (v6404 | v7935)
  t269 = (v7807 - v7825)
  t270 = (v7963 * v7970)
  t271 = (v7982 - v7978)
  t272 = (v7990 * v4291)
  t273 = (v7978 + v7825)
  t274 = (v8002 + v7998)
  t275 = (v8045 + v6514)
  t276 = (v8053 - v7913)
  t277 = (v8069 + v8061)
  t278 = (v8079 + v7913)
  t279 = (v8095 + v8087)
  t280 = (v8071 * v8105)
  t281 = (v8097 + v8107)
  t282 = (v7941 - v7959)
  t283 = (v8138 + v8130)
  t284 = (v8130 - v8148)
  t285 = (v8160 + v8152)
  t286 = (v8162 * v8105)
  t287 = (v8190 + v7959)
  t288 = (v8198 + v8148)
  t289 = (v8206 + v8170)
  t290 = (v8214 + v6644)
  t291 = (v8230 + v8222)
  t292 = zext<?>(v9048)
  t293 = zext<?>(v9125)
  t294 = zext<?>(v9202)
  t295 = zext<?>(v9355)
  t296 = zext<?>(v9584)
  t297 = zext<?>(v9623)
  t298 = zext<?>(v9700)
  t299 = zext<?>(v9815)
  t300 = zext<?>(v9854)
  t301 = zext<?>(v9893)
  t302 = (v10248 ^ v10234)
  t303 = zext<?>(v11353)
  t304 = zext<?>(v11506)
  t305 = zext<?>(v11735)
  t306 = zext<?>(v11774)
  t307 = zext<?>(v11965)
  t308 = zext<?>(v12042)
  t309 = (v12352 ^ v12200)
  t310 = (v12418 ^ v12200)
  t311 = (v12457 ^ v12200)
  t312 = (v12681 * v12679)
  t313 = (v12687 >> 0x20)
  t314 = (v12696 >> 0x3c)
  t315 = (v12689 >> (zext<64>(extract<7:0>(v12698)) & 0x3f))
  t316 = (v12705 ^ v12683)
  t317 = (v12712 * v12679)
  t318 = (v12719 ^ v12677)
  t319 = (v12730 * v12723)
  t320 = (v12736 ^ v12677)
  t321 = (v12738 ^ v12732)
  t322 = (v12752 * v12723)
  t323 = (v12758 ^ v12754)
  t324 = (v12767 * v12723)
  t325 = (v12773 - v12769)
  t326 = extract<63:56>(v2048)
  t327 = extract<55:48>(v2048)
  t328 = extract<47:40>(v2048)
  t329 = extract<39:32>(v2048)
  t330 = extract<31:24>(v2048)
  t331 = extract<23:16>(v2048)
  t332 = extract<15:8>(v2048)
  t333 = extract<63:56>(v2050)
  t334 = extract<55:48>(v2050)
  t335 = extract<47:40>(v2050)
  t336 = extract<39:32>(v2050)
  t337 = extract<31:24>(v2050)
  t338 = extract<23:16>(v2050)
  t339 = extract<15:8>(v2050)
  t340 = extract<63:56>(v2054)
  t341 = extract<55:48>(v2054)
  t342 = extract<47:40>(v2054)
  t343 = extract<39:32>(v2054)
  t344 = extract<31:24>(v2054)
  t345 = extract<23:16>(v2054)
  t346 = extract<15:8>(v2054)
  t347 = extract<63:56>(v2058)
  t348 = extract<55:48>(v2058)
  t349 = extract<47:40>(v2058)
  t350 = extract<39:32>(v2058)
  t351 = extract<31:24>(v2058)
  t352 = extract<23:16>(v2058)
  t353 = extract<15:8>(v2058)
  t354 = extract<63:56>(v2056)
  t355 = extract<55:48>(v2056)
  t356 = extract<47:40>(v2056)
  t357 = extract<39:32>(v2056)
  t358 = extract<31:24>(v2056)
  t359 = extract<23:16>(v2056)
  t360 = extract<15:8>(v2056)
  t361 = extract<63:56>(v2051)
  t362 = extract<55:48>(v2051)
  t363 = extract<47:40>(v2051)
  t364 = extract<39:32>(v2051)
  t365 = extract<31:24>(v2051)
  t366 = extract<23:16>(v2051)
  t367 = extract<15:8>(v2051)
  t368 = extract<63:56>(v2053)
  t369 = extract<55:48>(v2053)
  t370 = extract<47:40>(v2053)
  t371 = extract<39:32>(v2053)
  t372 = extract<31:24>(v2053)
  t373 = extract<23:16>(v2053)
  t374 = extract<15:8>(v2053)
  t375 = extract<63:56>(v2055)
  t376 = extract<55:48>(v2055)
  t377 = extract<47:40>(v2055)
  t378 = extract<39:32>(v2055)
  t379 = extract<31:24>(v2055)
  t380 = extract<23:16>(v2055)
  t381 = extract<15:8>(v2055)
  t382 = extract<63:56>(v2057)
  t383 = extract<55:48>(v2057)
  t384 = extract<47:40>(v2057)
  t385 = extract<39:32>(v2057)
  t386 = extract<31:24>(v2057)
  t387 = extract<23:16>(v2057)
  t388 = extract<15:8>(v2057)
  t389 = extract<63:56>(v2403)
  t390 = extract<55:48>(v2403)
  t391 = extract<47:40>(v2403)
  t392 = extract<39:32>(v2403)
  t393 = extract<31:24>(v2403)
  t394 = extract<23:16>(v2403)
  t395 = extract<15:8>(v2403)
  t396 = extract<63:56>(v2059)
  t397 = extract<55:48>(v2059)
  t398 = extract<47:40>(v2059)
  t399 = extract<39:32>(v2059)
  t400 = extract<31:24>(v2059)
  t401 = extract<23:16>(v2059)
  t402 = extract<15:8>(v2059)
  t403 = extract<63:56>(v2049)
  t404 = extract<55:48>(v2049)
  t405 = extract<47:40>(v2049)
  t406 = extract<39:32>(v2049)
  t407 = extract<31:24>(v2049)
  t408 = extract<23:16>(v2049)
  t409 = extract<15:8>(v2049)
  t410 = extract<63:56>(v2957)
  t411 = extract<55:48>(v2957)
  t412 = extract<47:40>(v2957)
  t413 = extract<39:32>(v2957)
  t414 = extract<31:24>(v2957)
  t415 = extract<23:16>(v2957)
  t416 = extract<15:8>(v2957)
  t417 = extract<63:56>(v3151)
  t418 = extract<55:48>(v3151)
  t419 = extract<47:40>(v3151)
  t420 = extract<39:32>(v3151)
  t421 = extract<31:24>(v3151)
  t422 = extract<23:16>(v3151)
  t423 = extract<15:8>(v3151)
  t424 = extract<63:56>(v3270)
  t425 = extract<55:48>(v3270)
  t426 = extract<47:40>(v3270)
  t427 = extract<39:32>(v3270)
  t428 = extract<31:24>(v3270)
  t429 = extract<23:16>(v3270)
  t430 = extract<15:8>(v3270)
  t431 = extract<63:56>(v3285)
  t432 = extract<55:48>(v3285)
  t433 = extract<47:40>(v3285)
  t434 = extract<39:32>(v3285)
  t435 = extract<31:24>(v3285)
  t436 = extract<23:16>(v3285)
  t437 = extract<15:8>(v3285)
  t438 = extract<31:0>(v3302)
  t439 = (v3311 & 0x7ffffff)
  t440 = extract<31:0>(v3257)
  t441 = (v3322 & 0x7ffffff)
  t442 = (extract<31:0>(v3257) + extract<31:0>(v3285))
  t443 = extract<31:0>(v3285)
  t444 = (v3353 >> 0x1b)
  t445 = (v3333 & 0x7ffffff)
  t446 = (v3325 - v3364)
  t447 = (v3356 + extract<31:0>(v3389))
  t448 = (extract<31:0>(v3302) + v3391)
  t449 = (v3400 & 0x7ffffff)
  t450 = (v3314 - v3411)
  t451 = (extract<31:0>(v3450) & extract<31:0>(v3389))
  t452 = (v3452 | extract<31:0>(v3434))
  t453 = (v3460 + extract<31:0>(v3263))
  t454 = extract<31:0>((v3491 + v3401))
  t455 = (v3493 & 0x7ffffff)
  t456 = (extract<31:0>(v3519) & extract<31:0>(v3491))
  t457 = (v3521 | extract<31:0>(v3517))
  t458 = extract<31:0>((v3530 + v3469))
  t459 = (v3578 - 0x1)
  t460 = (v3581 >> 0x9)
  t461 = (v3612 & 0x1)
  t462 = extract<31:0>(v3628)
  t463 = extract<63:56>(v3255)
  t464 = extract<55:48>(v3255)
  t465 = extract<47:40>(v3255)
  t466 = extract<39:32>(v3255)
  t467 = extract<31:24>(v3255)
  t468 = extract<23:16>(v3255)
  t469 = extract<15:8>(v3255)
  t470 = extract<63:56>(v4016)
  t471 = extract<55:48>(v4016)
  t472 = extract<47:40>(v4016)
  t473 = extract<39:32>(v4016)
  t474 = extract<31:24>(v4016)
  t475 = extract<23:16>(v4016)
  t476 = extract<15:8>(v4016)
  t477 = extract<63:56>(v3628)
  t478 = extract<55:48>(v3628)
  t479 = extract<47:40>(v3628)
  t480 = extract<39:32>(v3628)
  t481 = extract<31:24>(v3628)
  t482 = extract<23:16>(v3628)
  t483 = extract<15:8>(v3628)
  t484 = (extract<31:0>(v4257) & 0x1)
  t485 = extract<63:56>(v4260)
  t486 = extract<55:48>(v4260)
  t487 = extract<47:40>(v4260)
  t488 = extract<39:32>(v4260)
  t489 = extract<31:24>(v4259)
  t490 = extract<23:16>(v4259)
  t491 = extract<15:8>(v4259)
  t492 = extract<63:56>(v4291)
  t493 = extract<55:48>(v4291)
  t494 = extract<47:40>(v4291)
  t495 = extract<39:32>(v4291)
  t496 = extract<31:24>(v4291)
  t497 = extract<23:16>(v4291)
  t498 = extract<15:8>(v4291)
  t499 = extract<63:56>(v4313)
  t500 = extract<55:48>(v4313)
  t501 = extract<47:40>(v4313)
  t502 = extract<39:32>(v4313)
  t503 = extract<31:24>(v4313)
  t504 = extract<23:16>(v4313)
  t505 = extract<15:8>(v4313)
  t506 = extract<63:56>(v4332)
  t507 = extract<55:48>(v4332)
  t508 = extract<47:40>(v4332)
  t509 = extract<39:32>(v4332)
  t510 = extract<31:24>(v4332)
  t511 = extract<23:16>(v4332)
  t512 = extract<15:8>(v4332)
  t513 = extract<31:0>(v4220)
  t514 = ((~(((extract<7:0>(v3628) & (((v3914 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620))))) ^ (((v3914 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620)))))) | ((v4365 == 1) ? 0x1 : 0x0)) & 0xa0)
  t515 = zext<?>(v4399)
  t516 = (v4400 & 0x1)
  t517 = extract<63:56>(v4434)
  t518 = extract<55:48>(v4434)
  t519 = extract<47:40>(v4434)
  t520 = extract<39:32>(v4434)
  t521 = extract<31:24>(v4434)
  t522 = extract<23:16>(v4434)
  t523 = extract<15:8>(v4434)
  t524 = extract<63:56>(v4475)
  t525 = extract<55:48>(v4475)
  t526 = extract<47:40>(v4475)
  t527 = extract<39:32>(v4475)
  t528 = extract<31:24>(v4475)
  t529 = extract<23:16>(v4475)
  t530 = extract<15:8>(v4475)
  t531 = extract<63:56>(v4490)
  t532 = extract<55:48>(v4490)
  t533 = extract<47:40>(v4490)
  t534 = extract<39:32>(v4490)
  t535 = extract<31:24>(v4490)
  t536 = extract<23:16>(v4490)
  t537 = extract<15:8>(v4490)
  t538 = extract<63:56>(v4505)
  t539 = extract<55:48>(v4505)
  t540 = extract<47:40>(v4505)
  t541 = extract<39:32>(v4505)
  t542 = extract<31:24>(v4505)
  t543 = extract<23:16>(v4505)
  t544 = extract<15:8>(v4505)
  t545 = extract<63:56>(v4518)
  t546 = extract<55:48>(v4518)
  t547 = extract<47:40>(v4518)
  t548 = extract<39:32>(v4518)
  t549 = extract<31:24>(v4518)
  t550 = extract<23:16>(v4518)
  t551 = extract<15:8>(v4518)
  t552 = zext<?>(v4230)
  t553 = (((v4365 == 0) ? 0x1 : 0x0) & 0x1)
  t554 = zext<?>(v6399)
  t555 = (v6400 & v6396)
  t556 = extract<63:56>(v6514)
  t557 = extract<55:48>(v6514)
  t558 = extract<47:40>(v6514)
  t559 = extract<39:32>(v6514)
  t560 = extract<31:24>(v6514)
  t561 = extract<23:16>(v6514)
  t562 = extract<15:8>(v6514)
  t563 = extract<63:56>(v6644)
  t564 = extract<55:48>(v6644)
  t565 = extract<47:40>(v6644)
  t566 = extract<39:32>(v6644)
  t567 = extract<31:24>(v6644)
  t568 = extract<23:16>(v6644)
  t569 = extract<15:8>(v6644)
  t570 = extract<63:56>(v6959)
  t571 = extract<55:48>(v6959)
  t572 = extract<47:40>(v6959)
  t573 = extract<39:32>(v6959)
  t574 = extract<31:24>(v6959)
  t575 = extract<23:16>(v6959)
  t576 = extract<15:8>(v6959)
  t577 = extract<63:56>(v7178)
  t578 = extract<55:48>(v7178)
  t579 = extract<47:40>(v7178)
  t580 = extract<39:32>(v7178)
  t581 = extract<31:24>(v7178)
  t582 = extract<23:16>(v7178)
  t583 = extract<15:8>(v7178)
  t584 = extract<63:56>(v7537)
  t585 = extract<55:48>(v7537)
  t586 = extract<47:40>(v7537)
  t587 = extract<39:32>(v7537)
  t588 = extract<31:24>(v7537)
  t589 = extract<23:16>(v7537)
  t590 = extract<15:8>(v7537)
  t591 = extract<63:56>(v6838)
  t592 = extract<55:48>(v6838)
  t593 = extract<47:40>(v6838)
  t594 = extract<39:32>(v6838)
  t595 = extract<31:24>(v6838)
  t596 = extract<23:16>(v6838)
  t597 = extract<15:8>(v6838)
  t598 = extract<63:56>(v6935)
  t599 = extract<55:48>(v6935)
  t600 = extract<47:40>(v6935)
  t601 = extract<39:32>(v6935)
  t602 = extract<31:24>(v6935)
  t603 = extract<23:16>(v6935)
  t604 = extract<15:8>(v6935)
  t605 = extract<63:56>(v7572)
  t606 = extract<55:48>(v7572)
  t607 = extract<47:40>(v7572)
  t608 = extract<39:32>(v7572)
  t609 = extract<31:24>(v7572)
  t610 = extract<23:16>(v7572)
  t611 = extract<15:8>(v7572)
  t612 = extract<63:56>(v7010)
  t613 = extract<55:48>(v7010)
  t614 = extract<47:40>(v7010)
  t615 = extract<39:32>(v7010)
  t616 = extract<31:24>(v7010)
  t617 = extract<23:16>(v7010)
  t618 = extract<15:8>(v7010)
  t619 = extract<63:56>(v7596)
  t620 = extract<55:48>(v7596)
  t621 = extract<47:40>(v7596)
  t622 = extract<39:32>(v7596)
  t623 = extract<31:24>(v7596)
  t624 = extract<23:16>(v7596)
  t625 = extract<15:8>(v7596)
  t626 = extract<63:56>(v7326)
  t627 = extract<55:48>(v7326)
  t628 = extract<47:40>(v7326)
  t629 = extract<39:32>(v7326)
  t630 = extract<31:24>(v7326)
  t631 = extract<23:16>(v7326)
  t632 = extract<15:8>(v7326)
  t633 = extract<63:56>(v7421)
  t634 = extract<55:48>(v7421)
  t635 = extract<47:40>(v7421)
  t636 = extract<39:32>(v7421)
  t637 = extract<31:24>(v7421)
  t638 = extract<23:16>(v7421)
  t639 = extract<15:8>(v7421)
  t640 = extract<63:56>(v7687)
  t641 = extract<55:48>(v7687)
  t642 = extract<47:40>(v7687)
  t643 = extract<39:32>(v7687)
  t644 = extract<31:24>(v7687)
  t645 = extract<23:16>(v7687)
  t646 = extract<15:8>(v7687)
  t647 = extract<63:56>(v7722)
  t648 = extract<55:48>(v7722)
  t649 = extract<47:40>(v7722)
  t650 = extract<39:32>(v7722)
  t651 = extract<31:24>(v7722)
  t652 = extract<23:16>(v7722)
  t653 = extract<15:8>(v7722)
  t654 = extract<63:56>(v7741)
  t655 = extract<55:48>(v7741)
  t656 = extract<47:40>(v7741)
  t657 = extract<39:32>(v7741)
  t658 = extract<31:24>(v7741)
  t659 = extract<23:16>(v7741)
  t660 = extract<15:8>(v7741)
  t661 = extract<63:56>(v8010)
  t662 = extract<55:48>(v8010)
  t663 = extract<47:40>(v8010)
  t664 = extract<39:32>(v8010)
  t665 = extract<31:24>(v8010)
  t666 = extract<23:16>(v8010)
  t667 = extract<15:8>(v8010)
  t668 = extract<63:56>(v8111)
  t669 = extract<55:48>(v8111)
  t670 = extract<47:40>(v8111)
  t671 = extract<39:32>(v8111)
  t672 = extract<31:24>(v8111)
  t673 = extract<23:16>(v8111)
  t674 = extract<15:8>(v8111)
  t675 = extract<63:56>(v8268)
  t676 = extract<55:48>(v8268)
  t677 = extract<47:40>(v8268)
  t678 = extract<39:32>(v8268)
  t679 = extract<31:24>(v8268)
  t680 = extract<23:16>(v8268)
  t681 = extract<15:8>(v8268)
  t682 = extract<63:56>(v8274)
  t683 = extract<55:48>(v8274)
  t684 = extract<47:40>(v8274)
  t685 = extract<39:32>(v8274)
  t686 = extract<31:24>(v8274)
  t687 = extract<23:16>(v8274)
  t688 = extract<15:8>(v8274)
  t689 = extract<63:56>(v8278)
  t690 = extract<55:48>(v8278)
  t691 = extract<47:40>(v8278)
  t692 = extract<39:32>(v8278)
  t693 = extract<31:24>(v8278)
  t694 = extract<23:16>(v8278)
  t695 = extract<15:8>(v8278)
  t696 = extract<63:56>(v8280)
  t697 = extract<55:48>(v8280)
  t698 = extract<47:40>(v8280)
  t699 = extract<39:32>(v8280)
  t700 = extract<31:24>(v8280)
  t701 = extract<23:16>(v8280)
  t702 = extract<15:8>(v8280)
  t703 = extract<63:56>(v8288)
  t704 = extract<55:48>(v8288)
  t705 = extract<47:40>(v8288)
  t706 = extract<39:32>(v8288)
  t707 = extract<31:24>(v8288)
  t708 = extract<23:16>(v8288)
  t709 = extract<15:8>(v8288)
  t710 = extract<63:56>(v8300)
  t711 = extract<55:48>(v8300)
  t712 = extract<47:40>(v8300)
  t713 = extract<39:32>(v8300)
  t714 = extract<31:24>(v8300)
  t715 = extract<23:16>(v8300)
  t716 = extract<15:8>(v8300)
  t717 = extract<63:56>(v8568)
  t718 = extract<55:48>(v8568)
  t719 = extract<47:40>(v8568)
  t720 = extract<39:32>(v8568)
  t721 = extract<31:24>(v8568)
  t722 = extract<23:16>(v8568)
  t723 = extract<15:8>(v8568)
  t724 = extract<63:56>(v8615)
  t725 = extract<55:48>(v8615)
  t726 = extract<47:40>(v8615)
  t727 = extract<39:32>(v8615)
  t728 = extract<31:24>(v8615)
  t729 = extract<23:16>(v8615)
  t730 = extract<15:8>(v8615)
  t731 = extract<63:56>(v8318)
  t732 = extract<55:48>(v8318)
  t733 = extract<47:40>(v8318)
  t734 = extract<39:32>(v8318)
  t735 = extract<31:24>(v8318)
  t736 = extract<23:16>(v8318)
  t737 = extract<15:8>(v8318)
  t738 = extract<63:56>(v8298)
  t739 = extract<55:48>(v8298)
  t740 = extract<47:40>(v8298)
  t741 = extract<39:32>(v8298)
  t742 = extract<31:24>(v8298)
  t743 = extract<23:16>(v8298)
  t744 = extract<15:8>(v8298)
  t745 = extract<63:56>(v8693)
  t746 = extract<55:48>(v8693)
  t747 = extract<47:40>(v8693)
  t748 = extract<39:32>(v8693)
  t749 = extract<31:24>(v8693)
  t750 = extract<23:16>(v8693)
  t751 = extract<15:8>(v8693)
  t752 = extract<63:56>(v8302)
  t753 = extract<55:48>(v8302)
  t754 = extract<47:40>(v8302)
  t755 = extract<39:32>(v8302)
  t756 = extract<31:24>(v8302)
  t757 = extract<23:16>(v8302)
  t758 = extract<15:8>(v8302)
  t759 = extract<63:56>(v8304)
  t760 = extract<55:48>(v8304)
  t761 = extract<47:40>(v8304)
  t762 = extract<39:32>(v8304)
  t763 = extract<31:24>(v8304)
  t764 = extract<23:16>(v8304)
  t765 = extract<15:8>(v8304)
  t766 = extract<63:56>(v8310)
  t767 = extract<55:48>(v8310)
  t768 = extract<47:40>(v8310)
  t769 = extract<39:32>(v8310)
  t770 = extract<31:24>(v8310)
  t771 = extract<23:16>(v8310)
  t772 = extract<15:8>(v8310)
  t773 = extract<63:56>(v8690)
  t774 = extract<55:48>(v8690)
  t775 = extract<47:40>(v8690)
  t776 = extract<39:32>(v8690)
  t777 = extract<31:24>(v8690)
  t778 = extract<23:16>(v8690)
  t779 = extract<15:8>(v8690)
  t780 = extract<63:56>(v8320)
  t781 = extract<55:48>(v8320)
  t782 = extract<47:40>(v8320)
  t783 = extract<39:32>(v8320)
  t784 = extract<31:24>(v8320)
  t785 = extract<23:16>(v8320)
  t786 = extract<15:8>(v8320)
  t787 = extract<63:56>(v8324)
  t788 = extract<55:48>(v8324)
  t789 = extract<47:40>(v8324)
  t790 = extract<39:32>(v8324)
  t791 = extract<31:24>(v8324)
  t792 = extract<23:16>(v8324)
  t793 = extract<15:8>(v8324)
  t794 = concat(v8381, v8382, v8383, v8384, v8385, v8386, v8387, v8388, v8362, v8363, v8364, v8365, v8366, v8367, v8368, v8369)
  t795 = concat(v8411, v8412, v8413, v8414, v8415, v8416, v8417, v8418, v8392, v8393, v8394, v8395, v8396, v8397, v8398, v8399)
  t796 = concat(v8452, v8453, v8454, v8455, v8456, v8457, v8458, v8459, v8441, v8442, v8443, v8444, v8445, v8446, v8447, v8448)
  t797 = concat(v8558, v8559, v8560, v8561, v8562, v8563, v8564, v8565, v8520, v8521, v8522, v8523, v8524, v8525, v8526, v8527)
  t798 = concat(v8748, v8749, v8750, v8751, v8752, v8753, v8754, v8755, v8737, v8738, v8739, v8740, v8741, v8742, v8743, v8744)
  t799 = concat(v8770, v8771, v8772, v8773, v8774, v8775, v8776, v8777, v8759, v8760, v8761, v8762, v8763, v8764, v8765, v8766)
  t800 = concat(v8811, v8812, v8813, v8814, v8815, v8816, v8817, v8818, v8792, v8793, v8794, v8795, v8796, v8797, v8798, v8799)
  t801 = concat(v8871, v8872, v8873, v8874, v8875, v8876, v8877, v8878, v8852, v8853, v8854, v8855, v8856, v8857, v8858, v8859)
  t802 = concat(v8901, v8902, v8903, v8904, v8905, v8906, v8907, v8908, v8882, v8883, v8884, v8885, v8886, v8887, v8888, v8889)
  t803 = concat(v8912, v8913, v8914, v8915, v8916, v8917, v8918, v8919, v8893, v8894, v8895, v8896, v8897, v8898, v8899, v8900)
  t804 = extract<63:56>(v10037)
  t805 = extract<55:48>(v10037)
  t806 = extract<47:40>(v10037)
  t807 = extract<39:32>(v10037)
  t808 = extract<31:24>(v10037)
  t809 = extract<23:16>(v10037)
  t810 = extract<15:8>(v10037)
  t811 = extract<63:56>(v10029)
  t812 = extract<55:48>(v10029)
  t813 = extract<47:40>(v10029)
  t814 = extract<39:32>(v10029)
  t815 = extract<31:24>(v10029)
  t816 = extract<23:16>(v10029)
  t817 = extract<15:8>(v10029)
  t818 = extract<63:56>(v10031)
  t819 = extract<55:48>(v10031)
  t820 = extract<47:40>(v10031)
  t821 = extract<39:32>(v10031)
  t822 = extract<31:24>(v10031)
  t823 = extract<23:16>(v10031)
  t824 = extract<15:8>(v10031)
  t825 = extract<63:56>(v10041)
  t826 = extract<55:48>(v10041)
  t827 = extract<47:40>(v10041)
  t828 = extract<39:32>(v10041)
  t829 = extract<31:24>(v10041)
  t830 = extract<23:16>(v10041)
  t831 = extract<15:8>(v10041)
  t832 = extract<63:56>(v10039)
  t833 = extract<55:48>(v10039)
  t834 = extract<47:40>(v10039)
  t835 = extract<39:32>(v10039)
  t836 = extract<31:24>(v10039)
  t837 = extract<23:16>(v10039)
  t838 = extract<15:8>(v10039)
  t839 = extract<63:56>(v10027)
  t840 = extract<55:48>(v10027)
  t841 = extract<47:40>(v10027)
  t842 = extract<39:32>(v10027)
  t843 = extract<31:24>(v10027)
  t844 = extract<23:16>(v10027)
  t845 = extract<15:8>(v10027)
  t846 = extract<63:56>(v10291)
  t847 = extract<55:48>(v10291)
  t848 = extract<47:40>(v10291)
  t849 = extract<39:32>(v10291)
  t850 = extract<31:24>(v10291)
  t851 = extract<23:16>(v10291)
  t852 = extract<15:8>(v10291)
  t853 = extract<63:56>(v10297)
  t854 = extract<55:48>(v10297)
  t855 = extract<47:40>(v10297)
  t856 = extract<39:32>(v10297)
  t857 = extract<31:24>(v10297)
  t858 = extract<23:16>(v10297)
  t859 = extract<15:8>(v10297)
  t860 = extract<63:56>(v10380)
  t861 = extract<55:48>(v10380)
  t862 = extract<47:40>(v10380)
  t863 = extract<39:32>(v10380)
  t864 = extract<31:24>(v10380)
  t865 = extract<23:16>(v10380)
  t866 = extract<15:8>(v10380)
  t867 = extract<63:56>(v10431)
  t868 = extract<55:48>(v10431)
  t869 = extract<47:40>(v10431)
  t870 = extract<39:32>(v10431)
  t871 = extract<31:24>(v10431)
  t872 = extract<23:16>(v10431)
  t873 = extract<15:8>(v10431)
  t874 = extract<63:56>(v10433)
  t875 = extract<55:48>(v10433)
  t876 = extract<47:40>(v10433)
  t877 = extract<39:32>(v10433)
  t878 = extract<31:24>(v10433)
  t879 = extract<23:16>(v10433)
  t880 = extract<15:8>(v10433)
  t881 = extract<63:56>(v10441)
  t882 = extract<55:48>(v10441)
  t883 = extract<47:40>(v10441)
  t884 = extract<39:32>(v10441)
  t885 = extract<31:24>(v10441)
  t886 = extract<23:16>(v10441)
  t887 = extract<15:8>(v10441)
  t888 = extract<63:56>(v10471)
  t889 = extract<55:48>(v10471)
  t890 = extract<47:40>(v10471)
  t891 = extract<39:32>(v10471)
  t892 = extract<31:24>(v10471)
  t893 = extract<23:16>(v10471)
  t894 = extract<15:8>(v10471)
  t895 = extract<63:56>(v10451)
  t896 = extract<55:48>(v10451)
  t897 = extract<47:40>(v10451)
  t898 = extract<39:32>(v10451)
  t899 = extract<31:24>(v10451)
  t900 = extract<23:16>(v10451)
  t901 = extract<15:8>(v10451)
  t902 = extract<63:56>(v10455)
  t903 = extract<55:48>(v10455)
  t904 = extract<47:40>(v10455)
  t905 = extract<39:32>(v10455)
  t906 = extract<31:24>(v10455)
  t907 = extract<23:16>(v10455)
  t908 = extract<15:8>(v10455)
  t909 = extract<63:56>(v10457)
  t910 = extract<55:48>(v10457)
  t911 = extract<47:40>(v10457)
  t912 = extract<39:32>(v10457)
  t913 = extract<31:24>(v10457)
  t914 = extract<23:16>(v10457)
  t915 = extract<15:8>(v10457)
  t916 = extract<63:56>(v10843)
  t917 = extract<55:48>(v10843)
  t918 = extract<47:40>(v10843)
  t919 = extract<39:32>(v10843)
  t920 = extract<31:24>(v10843)
  t921 = extract<23:16>(v10843)
  t922 = extract<15:8>(v10843)
  t923 = extract<63:56>(v10477)
  t924 = extract<55:48>(v10477)
  t925 = extract<47:40>(v10477)
  t926 = extract<39:32>(v10477)
  t927 = extract<31:24>(v10477)
  t928 = extract<23:16>(v10477)
  t929 = extract<15:8>(v10477)
  t930 = concat(v10605, v10606, v10607, v10608, v10609, v10610, v10611, v10612, v10594, v10595, v10596, v10597, v10598, v10599, v10600, v10601)
  t931 = concat(v10711, v10712, v10713, v10714, v10715, v10716, v10717, v10718, v10673, v10674, v10675, v10676, v10677, v10678, v10679, v10680)
  t932 = concat(v10901, v10902, v10903, v10904, v10905, v10906, v10907, v10908, v10890, v10891, v10892, v10893, v10894, v10895, v10896, v10897)
  t933 = concat(v10923, v10924, v10925, v10926, v10927, v10928, v10929, v10930, v10912, v10913, v10914, v10915, v10916, v10917, v10918, v10919)
  t934 = concat(v11024, v11025, v11026, v11027, v11028, v11029, v11030, v11031, v11005, v11006, v11007, v11008, v11009, v11010, v11011, v11012)
  t935 = concat(v11065, v11066, v11067, v11068, v11069, v11070, v11071, v11072, v11046, v11047, v11048, v11049, v11050, v11051, v11052, v11053)
  t936 = extract<63:56>(v12192)
  t937 = extract<55:48>(v12192)
  t938 = extract<47:40>(v12192)
  t939 = extract<39:32>(v12192)
  t940 = extract<31:24>(v12192)
  t941 = extract<23:16>(v12192)
  t942 = extract<15:8>(v12192)
  t943 = extract<63:56>(v12182)
  t944 = extract<55:48>(v12182)
  t945 = extract<47:40>(v12182)
  t946 = extract<39:32>(v12182)
  t947 = extract<31:24>(v12182)
  t948 = extract<23:16>(v12182)
  t949 = extract<15:8>(v12182)
  t950 = extract<63:56>(v12190)
  t951 = extract<55:48>(v12190)
  t952 = extract<47:40>(v12190)
  t953 = extract<39:32>(v12190)
  t954 = extract<31:24>(v12190)
  t955 = extract<23:16>(v12190)
  t956 = extract<15:8>(v12190)
  t957 = extract<63:56>(v12180)
  t958 = extract<55:48>(v12180)
  t959 = extract<47:40>(v12180)
  t960 = extract<39:32>(v12180)
  t961 = extract<31:24>(v12180)
  t962 = extract<23:16>(v12180)
  t963 = extract<15:8>(v12180)
  t964 = extract<63:56>(v12184)
  t965 = extract<55:48>(v12184)
  t966 = extract<47:40>(v12184)
  t967 = extract<39:32>(v12184)
  t968 = extract<31:24>(v12184)
  t969 = extract<23:16>(v12184)
  t970 = extract<15:8>(v12184)
  t971 = extract<63:56>(v12196)
  t972 = extract<55:48>(v12196)
  t973 = extract<47:40>(v12196)
  t974 = extract<39:32>(v12196)
  t975 = extract<31:24>(v12196)
  t976 = extract<23:16>(v12196)
  t977 = extract<15:8>(v12196)
  t978 = extract<63:56>(v12354)
  t979 = extract<55:48>(v12354)
  t980 = extract<47:40>(v12354)
  t981 = extract<39:32>(v12354)
  t982 = extract<31:24>(v12354)
  t983 = extract<23:16>(v12354)
  t984 = extract<15:8>(v12354)
  t985 = extract<63:56>(v12420)
  t986 = extract<55:48>(v12420)
  t987 = extract<47:40>(v12420)
  t988 = extract<39:32>(v12420)
  t989 = extract<31:24>(v12420)
  t990 = extract<23:16>(v12420)
  t991 = extract<15:8>(v12420)
  t992 = extract<63:56>(v12459)
  t993 = extract<55:48>(v12459)
  t994 = extract<47:40>(v12459)
  t995 = extract<39:32>(v12459)
  t996 = extract<31:24>(v12459)
  t997 = extract<23:16>(v12459)
  t998 = extract<15:8>(v12459)
  t999 = extract<63:56>(v12493)
  t1000 = extract<55:48>(v12493)
  t1001 = extract<47:40>(v12493)
  t1002 = extract<39:32>(v12493)
  t1003 = extract<31:24>(v12493)
  t1004 = extract<23:16>(v12493)
  t1005 = extract<15:8>(v12493)
  t1006 = extract<63:56>(v12603)
  t1007 = extract<55:48>(v12603)
  t1008 = extract<47:40>(v12603)
  t1009 = extract<39:32>(v12603)
  t1010 = extract<31:24>(v12603)
  t1011 = extract<23:16>(v12603)
  t1012 = extract<15:8>(v12603)
  t1013 = extract<7:0>(v12769)
  t1014 = (0x2 * extract<7:0>(v12769))
  t1015 = (0x3 * extract<7:0>(v12769))
  t1016 = (0x4 * extract<7:0>(v12769))
  t1017 = (0x5 * extract<7:0>(v12769))
  t1018 = (0x6 * extract<7:0>(v12769))
  t1019 = (0x7 * extract<7:0>(v12769))
  t1020 = (0x8 * extract<7:0>(v12769))
  t1021 = (0x9 * extract<7:0>(v12769))
  t1022 = (0xa * extract<7:0>(v12769))
  t1023 = (0xb * extract<7:0>(v12769))
  t1024 = (0xc * extract<7:0>(v12769))
  t1025 = (0xd * extract<7:0>(v12769))
  t1026 = (0xe * extract<7:0>(v12769))
  t1027 = (0xf * extract<7:0>(v12769))
  t1028 = (0x10 * extract<7:0>(v12769))
  t1029 = (0x11 * extract<7:0>(v12769))
  t1030 = (0x12 * extract<7:0>(v12769))
  t1031 = (0x13 * extract<7:0>(v12769))
  t1032 = (0x14 * extract<7:0>(v12769))
  t1033 = (0x15 * extract<7:0>(v12769))
  t1034 = (0x16 * extract<7:0>(v12769))
  t1035 = (0x17 * extract<7:0>(v12769))
  t1036 = (0x18 * extract<7:0>(v12769))
  t1037 = (0x19 * extract<7:0>(v12769))
  t1038 = (0x1a * extract<7:0>(v12769))
  t1039 = (0x1b * extract<7:0>(v12769))
  t1040 = (0x1c * extract<7:0>(v12769))
  t1041 = (0x1d * extract<7:0>(v12769))
  t1042 = (0x1e * extract<7:0>(v12769))
  t1043 = (0x1f * extract<7:0>(v12769))
  t1044 = (0x20 * extract<7:0>(v12769))
  t1045 = (0x21 * extract<7:0>(v12769))
  t1046 = (0x22 * extract<7:0>(v12769))
  t1047 = (0x23 * extract<7:0>(v12769))
  t1048 = (0x24 * extract<7:0>(v12769))
  t1049 = (0x25 * extract<7:0>(v12769))
  t1050 = (0x26 * extract<7:0>(v12769))
  t1051 = (0x27 * extract<7:0>(v12769))
  t1052 = (0x28 * extract<7:0>(v12769))
  t1053 = (0x29 * extract<7:0>(v12769))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141766d11: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142593bed: mov rbp, rsp
    rbp = v2770;

    // 0x142593bf7: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x142593c1e: mov rdx, rcx
    rdx = v2820;

    // 0x142593c25: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142593c4f: imul rcx, rdx
    rcx = v2879;

    // 0x142593c6f: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142593c92: mov r9, rcx
    r9 = v2937;

    // 0x142593c95: mov rsi, rcx
    rsi = v2937;

    // 0x142593c98: xor r9, rdx
    r9 = t1;

    // 0x142593c9b: imul r9, rdx
    r9 = t2;

    // 0x142593c9f: mov rcx, r9
    rcx = v2966;

    // 0x142593ca2: shr rcx, 0x3c
    rcx = t3;

    // 0x142593ca6: mov rax, r9
    rax = v2966;

    // 0x142593ca9: shr rax, 0x20
    rax = t4;

    // 0x142593cad: shr rax, cl
    rax = t5;

    // 0x142593cb0: xor rax, r9
    rax = t6;

    // 0x142593cb3: imul rax, rdx
    rax = t7;

    // 0x142593cc1: mov rbx, rsi
    rbx = v2957;

    // 0x142593cc4: xor rbx, r9
    rbx = t8;

    // 0x142593cc7: imul rbx, r9
    rbx = t9;

    // 0x142593ccb: mov rcx, rbx
    rcx = v3017;

    // 0x142593cce: shr rcx, 0x3c
    rcx = t10;

    // 0x142593cd2: mov rdx, rbx
    rdx = v3017;

    // 0x142593cd5: shr rdx, 0x20
    rdx = t11;

    // 0x142593cd9: shr rdx, cl
    rdx = t12;

    // 0x142593cdc: xor rdx, rbx
    rdx = t13;

    // 0x142593cdf: imul rdx, r9
    rdx = t14;

    // 0x142593ce3: xor rdx, rax
    rdx = t15;

    // 0x142593cf0: mov rbx, rsi
    rbx = v2957;

    // 0x142593cfa: xor rbx, r9
    rbx = t16;

    // 0x142593cfd: imul rbx, r9
    rbx = t17;

    // 0x142593d01: mov rcx, rbx
    rcx = v3086;

    // 0x142593d04: shr rcx, 0x3c
    rcx = t18;

    // 0x142593d08: mov r14, rbx
    r14 = v3086;

    // 0x142593d0b: shr r14, 0x20
    r14 = t19;

    // 0x142593d0f: shr r14, cl
    r14 = t20;

    // 0x142593d1c: xor rcx, rdx
    rcx = t21;

    // 0x142593d1f: xor r14, rbx
    r14 = t22;

    // 0x142593d22: imul r14, r9
    r14 = t23;

    // 0x142593d26: xor r14, rax
    r14 = t24;

    // 0x142593d33: xor rdx, r14
    rdx = t25;

    // 0x142593d36: or rdx, rcx
    rdx = t26;

    // 0x142593d47: mov r9, rsi
    r9 = v2957;

    // 0x142593d4a: xor r9, rdx
    r9 = t27;

    // 0x142593d4d: imul r9, rdx
    r9 = t28;

    // 0x142593d51: mov rcx, r9
    rcx = v3180;

    // 0x142593d54: shr rcx, 0x3c
    rcx = t29;

    // 0x142593d58: mov rbx, r9
    rbx = v3180;

    // 0x142593d5b: shr rbx, 0x20
    rbx = t30;

    // 0x142593d5f: shr rbx, cl
    rbx = t31;

    // 0x142593d62: xor rbx, r9
    rbx = t32;

    // 0x142593d65: imul rbx, rdx
    rbx = t33;

    // 0x142593d69: xor rbx, rax
    rbx = t34;

    // 0x142593d76: xor r14, rbx
    r14 = t35;

    // 0x142593d93: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x142593d9b: imul rdx, r10
    rdx = t36;

    // 0x142593d9f: mov r9, rdx
    r9 = v3257;

    // 0x142593da2: shr r9, 0x36
    r9 = t37;

    // 0x142593da6: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142593dbc: imul rax, rcx
    rax = t38;

    // 0x142593dc7: mov rsi, rdx
    rsi = v3257;

    // 0x142593dca: shr rsi, 0x1b
    rsi = t39;

    // 0x142593dd3: mov ecx, esi
    rcx = t40;

    // 0x142593dd5: and ecx, edi
    rcx = t41;

    // 0x142593dd7: mov ebx, edx
    rbx = t42;

    // 0x142593dd9: and ebx, edi
    rbx = t43;

    // 0x142593ddb: add edx, eax
    rdx = t44;

    // 0x142593de1: mov r12d, eax
    r12 = t45;

    // 0x142593de4: shr r12d, 0x1b
    r12 = t46;

    // 0x142593de8: and edx, edi
    rdx = t47;

    // 0x142593df4: seta r13b
    r13 = t48;

    // 0x142593df8: add r12d, r13d
    r12 = t49;

    // 0x142593dfb: add esi, r12d
    rsi = t50;

    // 0x142593dfe: mov ebx, esi
    rbx = t50;

    // 0x142593e00: and ebx, eax
    rbx = t51;

    // 0x142593e06: seta al
    rax = t52;

    // 0x142593e0e: sete cl
    rcx = t53;

    // 0x142593e11: and ecx, r13d
    rcx = t54;

    // 0x142593e14: or ecx, eax
    rcx = t55;

    // 0x142593e16: add ecx, r9d
    rcx = t56;

    // 0x142593e1d: setne al
    rax = t57;

    // 0x142593e20: lea r9d, [rax + rsi]
    r9 = t58;

    // 0x142593e30: setne r12b
    r12 = t59;

    // 0x142593e34: sete bl
    rbx = t60;

    // 0x142593e37: and ebx, eax
    rbx = t61;

    // 0x142593e39: or ebx, r12d
    rbx = t62;

    // 0x142593e53: add r8, r10
    r8 = t63;

    // 0x142593e56: add r8, rax
    r8 = t64;

    // 0x142593e59: shl rsi, 0x1b
    rsi = t65;

    // 0x142593e5d: or rdx, rsi
    rdx = t66;

    // 0x142593e60: lea eax, [rbx + rcx]
    rax = t67;

    // 0x142593e63: dec eax
    rax = t68;

    // 0x142593e65: shl rcx, 0x36
    rcx = t69;

    // 0x142593e73: and rdx, rsi
    rdx = t70;

    // 0x142593e76: or rdx, rcx
    rdx = t71;

    // 0x142593e79: shr eax, 9
    rax = t72;

    // 0x142593e7c: and eax, 1
    rax = t73;

    // 0x142593e7f: shr r8, 0x3f
    r8 = t74;

    // 0x142593e83: mov edi, r8d
    rdi = t75;

    // 0x142593e86: and dil, al
    rdi = t76;

    // 0x142593e93: mov r12, rdx
    r12 = v3605;

    // 0x142593e96: xor r12, rsi
    r12 = t77;

    // 0x142593e99: imul r12, rsi
    r12 = t78;

    // 0x142593e9d: mov rcx, r12
    rcx = v3656;

    // 0x142593ea0: shr rcx, 0x3c
    rcx = t79;

    // 0x142593ea4: mov r9, r12
    r9 = v3656;

    // 0x142593ea7: shr r9, 0x20
    r9 = t80;

    // 0x142593eab: shr r9, cl
    r9 = t81;

    // 0x142593eae: xor dil, al
    rdi = t82;

    // 0x142593eb1: xor r9, r12
    r9 = t83;

    // 0x142593eb4: imul r9, rsi
    r9 = t84;

    // 0x142593ec2: mov r12, rdx
    r12 = v3605;

    // 0x142593ec5: xor r12, rsi
    r12 = t85;

    // 0x142593ec8: imul r12, rsi
    r12 = t86;

    // 0x142593ecc: mov rcx, r12
    rcx = v3714;

    // 0x142593ecf: shr rcx, 0x3c
    rcx = t87;

    // 0x142593ed3: mov rax, r12
    rax = v3714;

    // 0x142593ed6: shr rax, 0x20
    rax = t88;

    // 0x142593eda: shr rax, cl
    rax = t89;

    // 0x142593edd: xor rax, r12
    rax = t90;

    // 0x142593ee0: imul rax, rsi
    rax = t91;

    // 0x142593ee4: xor r9, rax
    r9 = t92;

    // 0x142593ef1: xor r13, r9
    r13 = t93;

    // 0x142593efe: mov r9, rdx
    r9 = v3605;

    // 0x142593f01: xor r9, rsi
    r9 = t94;

    // 0x142593f04: imul r9, rsi
    r9 = t95;

    // 0x142593f08: mov rcx, r9
    rcx = v3781;

    // 0x142593f0b: shr rcx, 0x3c
    rcx = t96;

    // 0x142593f0f: mov r12, r9
    r12 = v3781;

    // 0x142593f12: shr r12, 0x20
    r12 = t97;

    // 0x142593f16: shr r12, cl
    r12 = t98;

    // 0x142593f19: xor r12, r9
    r12 = t99;

    // 0x142593f1c: imul r12, rsi
    r12 = t100;

    // 0x142593f20: xor r12, rax
    r12 = t101;

    // 0x142593f2d: xor r9, r12
    r9 = t102;

    // 0x142593f3a: xor rdx, rsi
    rdx = t103;

    // 0x142593f3d: imul rdx, rsi
    rdx = t104;

    // 0x142593f41: mov rcx, rdx
    rcx = v3846;

    // 0x142593f44: shr rcx, 0x3c
    rcx = t105;

    // 0x142593f48: mov r12, rdx
    r12 = v3846;

    // 0x142593f4b: shr r12, 0x20
    r12 = t106;

    // 0x142593f4f: shr r12, cl
    r12 = t107;

    // 0x142593f52: or r9, r13
    r9 = t108;

    // 0x142593f55: xor r12, rdx
    r12 = t109;

    // 0x142593f58: imul r12, rsi
    r12 = t110;

    // 0x142593f5c: xor r12, rax
    r12 = t111;

    // 0x142593f69: xor rax, r12
    rax = t112;

    // 0x142593f6c: or rax, r9
    rax = t113;

    // 0x142593f6f: setne bl
    rbx = t114;

    // 0x142593f7c: mov rsi, r10
    rsi = v3255;

    // 0x142593f7f: xor rsi, rdx
    rsi = t115;

    // 0x142593f82: imul rsi, rdx
    rsi = t116;

    // 0x142593f86: mov rcx, rsi
    rcx = v3929;

    // 0x142593f89: shr rcx, 0x3c
    rcx = t117;

    // 0x142593f8d: mov r9, rsi
    r9 = v3929;

    // 0x142593f90: shr r9, 0x20
    r9 = t118;

    // 0x142593f94: shr r9, cl
    r9 = t119;

    // 0x142593f97: xor r9, rsi
    r9 = t120;

    // 0x142593f9a: imul r9, rdx
    r9 = t121;

    // 0x142593fa8: mov rsi, r10
    rsi = v3255;

    // 0x142593fab: xor rsi, rdx
    rsi = t122;

    // 0x142593fae: imul rsi, rdx
    rsi = t123;

    // 0x142593fb2: mov rcx, rsi
    rcx = v3980;

    // 0x142593fb5: shr rcx, 0x3c
    rcx = t124;

    // 0x142593fb9: mov rax, rsi
    rax = v3980;

    // 0x142593fbc: shr rax, 0x20
    rax = t125;

    // 0x142593fc0: shr rax, cl
    rax = t126;

    // 0x142593fc3: xor rax, rsi
    rax = t127;

    // 0x142593fc6: imul rax, rdx
    rax = t128;

    // 0x142593fca: xor r9, rax
    r9 = t129;

    // 0x142593fd7: xor rdx, r9
    rdx = t130;

    // 0x142593fe4: mov r12, r10
    r12 = v3255;

    // 0x142593feb: xor r12, rsi
    r12 = t131;

    // 0x142593fee: imul r12, rsi
    r12 = t132;

    // 0x142593ff2: mov rcx, r12
    rcx = v4058;

    // 0x142593ff5: shr rcx, 0x3c
    rcx = t133;

    // 0x142593ff9: mov r9, r12
    r9 = v4058;

    // 0x142593ffc: shr r9, 0x20
    r9 = t134;

    // 0x142594000: shr r9, cl
    r9 = t135;

    // 0x142594003: xor r9, r12
    r9 = t136;

    // 0x142594006: imul r9, rsi
    r9 = t137;

    // 0x14259400a: xor r9, rax
    r9 = t138;

    // 0x14259401b: xor r10, rsi
    r10 = t139;

    // 0x14259401e: imul r10, rsi
    r10 = t140;

    // 0x142594022: mov rcx, r10
    rcx = v4125;

    // 0x142594025: shr rcx, 0x3c
    rcx = t141;

    // 0x142594029: mov r13, r10
    r13 = v4125;

    // 0x14259402c: shr r13, 0x20
    r13 = t142;

    // 0x142594030: shr r13, cl
    r13 = t143;

    // 0x14259403d: xor rcx, r9
    rcx = t144;

    // 0x142594040: or rcx, rdx
    rcx = t145;

    // 0x142594043: xor r13, r10
    r13 = t146;

    // 0x142594046: imul r13, rsi
    r13 = t147;

    // 0x14259404a: xor r13, rax
    r13 = t148;

    // 0x142594057: xor rdx, r13
    rdx = t149;

    // 0x14259405a: not dil
    rdi = t150;

    // 0x14259405d: and bl, dil
    rbx = t151;

    // 0x142594060: and r8b, bl
    r8 = t152;

    // 0x142594063: xor r8b, bl
    r8 = t153;

    // 0x142594066: mov rdi, r8
    rdi = v4213;

    // 0x142594070: mov r13, qword ptr [rbp - 0x20]
    r13 = v2924;

    // 0x14259407a: or rdx, rcx
    rdx = t154;

    // 0x142594087: sete cl
    rcx = t155;

    // 0x14259408a: and ecx, r13d
    rcx = t156;

    // 0x142594098: or rcx, rdx
    rcx = t157;

    // 0x14259409b: mov rsi, rcx
    rsi = v4291;

    // 0x1425940a2: mov r8, qword ptr [rbp - 0x70]
    r8 = v2673;

    // 0x1425940a6: mov rcx, qword ptr [r8 + 0x30]
    rcx = v2050;

    // 0x1425940bb: imul rcx, rdx
    rcx = t158;

    // 0x1425940bf: add rcx, qword ptr [r8 + 0xf8]
    rcx = t159;

    // 0x1425940d2: or r14, qword ptr [rbp - 0x30]
    r14 = t160;

    // 0x1425940da: sete cl
    rcx = t161;

    // 0x1425940dd: or cl, dl
    rcx = t161;

    // 0x1425940df: mov edx, edi
    rdx = t162;

    // 0x1425940e1: not dl
    rdx = t163;

    // 0x1425940e3: or dl, cl
    rdx = t164;

    // 0x1425940e5: and dl, al
    rdx = t165;

    // 0x1425940e7: movzx eax, dl
    rax = t166;

    // 0x1425940ea: and eax, 1
    rax = t167;

    // 0x1425940ed: or rax, rsi
    rax = t168;

    // 0x1425940fa: imul rcx, rax
    rcx = t169;

    // 0x142594108: add rax, rcx
    rax = t170;

    // 0x14259410b: imul rax, qword ptr [r8 + 0x158]
    rax = t171;

    // 0x14259411a: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x142594129: mov rsi, qword ptr [r8 + 0x50]
    rsi = v2054;

    // 0x142594134: mov rdx, qword ptr [r8 + 0xa8]
    rdx = v2315;

    // 0x14259413b: mov rax, qword ptr [r8 + 0xe8]
    rax = v2051;

    // 0x142594149: mov rbx, qword ptr [r8 + 0xf0]
    rbx = v2406;

    // 0x142594150: mov rax, qword ptr [r8 + 0x100]
    rax = v2055;

    // 0x14259415e: mov rax, qword ptr [r8 + 0x170]
    rax = v2049;

    // 0x14259419f: mov rax, rcx
    rax = v4565;

    // 0x1425941ac: imul rax, r13
    rax = v4588;

    // 0x1425941c1: mov rcx, rdx
    rcx = v4488;

    // 0x1425941c4: mov rsi, rdx
    rsi = v4488;

    // 0x1425941fe: imul rax, r13
    rax = v4642;

    // 0x142594213: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2850;

    // 0x142594234: mov rdx, rsi
    rdx = v4622;

    // 0x142594237: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2835;

    // 0x142594241: mov r14, qword ptr [rbp - 8]
    r14 = v2820;

    // 0x142594245: imul rax, r14
    rax = v4724;

    // 0x142594262: imul rcx, r13
    rcx = v4785;

    // 0x142594293: imul rdi, r14
    rdi = v4849;

    // 0x1425942cd: imul rax, rdx
    rax = v4928;

    // 0x1425942f7: imul rdx, r13
    rdx = v4967;

    // 0x142594325: mov rax, rbx
    rax = v4503;

    // 0x142594349: add rax, r8
    rax = v5077;

    // 0x14259434c: add rax, rsi
    rax = v5063;

    // 0x142594388: mov r8, rax
    r8 = v5100;

    // 0x142594399: mov r14, rax
    r14 = v5100;

    // 0x1425943d2: mov rsi, rax
    rsi = v5100;

    // 0x142594436: mov rax, qword ptr [rbp - 0x50]
    rax = v2835;

    // 0x14259443d: mov rcx, r9
    rcx = v5438;

    // 0x142594460: mov r12, qword ptr [rbp - 8]
    r12 = v2820;

    // 0x142594464: imul rdx, r12
    rdx = v5467;

    // 0x142594478: imul rsi, r13
    rsi = v5508;

    // 0x1425944a7: mov r8, qword ptr [rbp - 0x60]
    r8 = v4462;

    // 0x1425944ab: mov rdx, r8
    rdx = v5561;

    // 0x1425944b5: mov rcx, rdx
    rcx = v5572;

    // 0x1425944bc: mov rdi, rdx
    rdi = v5572;

    // 0x1425944d3: mov rsi, r8
    rsi = v5561;

    // 0x1425944d6: mov rbx, r8
    rbx = v5561;

    // 0x1425944e0: mov rcx, rsi
    rcx = v5621;

    // 0x1425944e7: mov r8, rsi
    r8 = v5621;

    // 0x1425944fc: mov r10, r8
    r10 = v5661;

    // 0x142594509: mov rdx, rbx
    rdx = v5612;

    // 0x142594513: mov rcx, rdx
    rcx = v5678;

    // 0x14259451a: mov rsi, rdx
    rsi = v5678;

    // 0x142594545: mov rsi, rbx
    rsi = v5612;

    // 0x14259454f: mov rcx, rsi
    rcx = v5745;

    // 0x142594556: mov r8, rsi
    r8 = v5745;

    // 0x1425945a0: mov r8, rbx
    r8 = v5612;

    // 0x1425945aa: mov rcx, r8
    rcx = v5856;

    // 0x1425945b1: mov r10, r8
    r10 = v5856;

    // 0x1425945dc: mov r14, rcx
    r14 = v5917;

    // 0x1425945ed: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4503;

    // 0x1425945f1: mov rdx, rbx
    rdx = v5939;

    // 0x1425945f4: xor rdx, rax
    rdx = v5937;

    // 0x1425945fb: mov rcx, rdx
    rcx = v5950;

    // 0x142594602: mov rdi, rdx
    rdi = v5950;

    // 0x142594619: mov r10, rbx
    r10 = v5939;

    // 0x14259461c: xor r10, r8
    r10 = v5986;

    // 0x142594623: mov rcx, r10
    rcx = v5997;

    // 0x14259462a: mov rdx, r10
    rdx = v5997;

    // 0x14259464c: mov r8, rbx
    r8 = v5939;

    // 0x14259464f: mov r15, rbx
    r15 = v5939;

    // 0x142594652: xor r8, rax
    r8 = v6048;

    // 0x142594659: mov rcx, r8
    rcx = v6061;

    // 0x142594660: mov r10, r8
    r10 = v6061;

    // 0x142594692: mov r13, r11
    r13 = v2792;

    // 0x142594698: mov r11, r12
    r11 = v5492;

    // 0x1425946a8: sub rbx, rsi
    rbx = v6143;

    // 0x1425946ab: imul rbx, rdx
    rbx = v6145;

    // 0x1425946af: mov r14, rdx
    r14 = v6136;

    // 0x1425946c2: mov r8, r15
    r8 = v6052;

    // 0x1425946c5: mov r12, r15
    r12 = v6052;

    // 0x1425946c8: xor r8, rdx
    r8 = v6168;

    // 0x1425946cf: mov rcx, r8
    rcx = v6181;

    // 0x1425946d6: mov r10, r8
    r10 = v6181;

    // 0x1425946e7: mov rcx, r11
    rcx = v6134;

    // 0x142594701: mov r15, rdx
    r15 = v6254;

    // 0x142594711: mov r8, r12
    r8 = v6172;

    // 0x142594714: xor r8, rdx
    r8 = v6260;

    // 0x14259471b: mov rcx, r8
    rcx = v6271;

    // 0x142594722: mov r10, r8
    r10 = v6271;

    // 0x142594739: add rbx, rsi
    rbx = v6153;

    // 0x142594750: add rsi, rbx
    rsi = v6325;

    // 0x142594753: mov r11, r13
    r11 = v6130;

    // 0x142594760: mov rax, qword ptr [rbp - 0xa0]
    rax = v4878;

    // 0x142594769: mov dl, byte ptr [rbp - 0x18]
    rdx = t172;

    // 0x14259476c: and dl, al
    rdx = t173;

    // 0x14259476e: movzx eax, byte ptr [rbp - 0xa8]
    rax = t174;

    // 0x142594775: movzx r12d, dl
    r12 = t175;

    // 0x142594779: and r12d, eax
    r12 = t176;

    // 0x14259478c: imul rax, rcx
    rax = v6413;

    // 0x142594790: mov r13, rcx
    r13 = v6421;

    // 0x1425947a4: imul rdi, r12
    rdi = t177;

    // 0x1425947a8: add rcx, rdi
    rcx = t178;

    // 0x1425947b5: sub rdx, rcx
    rdx = t179;

    // 0x1425947c2: mov r10, qword ptr [rbp - 0x40]
    r10 = v3255;

    // 0x1425947c6: xor r10, r8
    r10 = t180;

    // 0x1425947c9: imul r10, r8
    r10 = t181;

    // 0x1425947cd: mov rcx, r10
    rcx = v6474;

    // 0x1425947d0: shr rcx, 0x3c
    rcx = t182;

    // 0x1425947d4: mov rbx, r10
    rbx = v6474;

    // 0x1425947d7: shr rbx, 0x20
    rbx = t183;

    // 0x1425947db: shr rbx, cl
    rbx = t184;

    // 0x1425947de: xor rbx, r10
    rbx = t185;

    // 0x1425947e1: imul rbx, r8
    rbx = t186;

    // 0x1425947e5: xor rbx, qword ptr [rbp - 0x48]
    rbx = t187;

    // 0x1425947ed: imul rdx, qword ptr [rbp - 0x80]
    rdx = v6455;

    // 0x1425947f2: mov rcx, rbx
    rcx = v6514;

    // 0x1425947f5: sub rcx, rsi
    rcx = t188;

    // 0x1425947f8: sub rcx, rax
    rcx = t189;

    // 0x1425947fb: sub rcx, rdi
    rcx = t190;

    // 0x1425947fe: sub rcx, rdx
    rcx = t191;

    // 0x14259480b: add r8, rcx
    r8 = t192;

    // 0x142594815: add rsi, rdi
    rsi = t193;

    // 0x142594818: add rsi, rdx
    rsi = t194;

    // 0x142594825: add rax, rsi
    rax = t195;

    // 0x142594828: imul r8, qword ptr [rbp - 0x78]
    r8 = t196;

    // 0x142594833: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4533;

    // 0x14259483a: add rax, r8
    rax = t197;

    // 0x142594841: mov rax, qword ptr [rbp - 0x88]
    rax = v2957;

    // 0x142594848: sub rax, rdx
    rax = v6663;

    // 0x14259484b: imul rax, r14
    rax = v6665;

    // 0x14259484f: add rax, rdx
    rax = v6673;

    // 0x14259485c: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3270;

    // 0x142594863: imul rcx, rdx
    rcx = t198;

    // 0x142594867: sub rdx, rax
    rdx = t199;

    // 0x14259486a: mov r10, r15
    r10 = v6300;

    // 0x142594871: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3285;

    // 0x142594878: sub rsi, rax
    rsi = t200;

    // 0x14259487b: sub rcx, rax
    rcx = t201;

    // 0x14259487e: mov r8, qword ptr [rbp - 0x10]
    r8 = v4565;

    // 0x142594882: mov rdi, r8
    rdi = v6725;

    // 0x142594885: sub rdi, rax
    rdi = t202;

    // 0x142594888: add rax, rdx
    rax = v6677;

    // 0x14259488b: sub rsi, rdx
    rsi = v6709;

    // 0x14259488e: sub rcx, rdx
    rcx = v6717;

    // 0x142594891: sub rdi, rdx
    rdi = v6729;

    // 0x142594894: mov rdx, rsi
    rdx = v6745;

    // 0x142594897: mov r15, r13
    r15 = v6427;

    // 0x14259489e: imul rdx, r13
    rdx = v6769;

    // 0x1425948a2: add rax, rdx
    rax = t203;

    // 0x1425948a5: sub rcx, rdx
    rcx = t204;

    // 0x1425948a8: sub rdi, rdx
    rdi = t205;

    // 0x1425948ab: imul rcx, r12
    rcx = t206;

    // 0x1425948af: add rax, rcx
    rax = t207;

    // 0x1425948b2: sub rdi, rcx
    rdi = t208;

    // 0x1425948b5: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4291;

    // 0x1425948b9: imul rdi, rsi
    rdi = t209;

    // 0x1425948bd: add rdi, rax
    rdi = t210;

    // 0x1425948ce: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4313;

    // 0x1425948d5: imul rcx, rdx
    rcx = t211;

    // 0x1425948dc: mov r13, r14
    r13 = v6157;

    // 0x1425948df: or r15, r10
    r15 = v6856;

    // 0x1425948e2: mov r11, r10
    r11 = v6701;

    // 0x1425948e9: mov rbx, r12
    rbx = v6404;

    // 0x1425948ec: or rbx, r15
    rbx = t212;

    // 0x1425948ef: imul rbx, rdx
    rbx = t213;

    // 0x142594900: imul rdx, rbx
    rdx = t214;

    // 0x142594904: add rdx, rcx
    rdx = t215;

    // 0x142594907: imul rbx, rax
    rbx = t216;

    // 0x14259490b: add rbx, qword ptr [rbp - 0xd0]
    rbx = t217;

    // 0x142594912: imul rbx, rsi
    rbx = t218;

    // 0x142594916: add rbx, rdx
    rbx = t219;

    // 0x142594919: mov rax, r8
    rax = v6725;

    // 0x14259491c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4462;

    // 0x142594923: imul rax, rsi
    rax = t220;

    // 0x142594927: add rax, rdx
    rax = t221;

    // 0x14259492e: mov rax, rsi
    rax = v6832;

    // 0x142594931: or rax, r15
    rax = t222;

    // 0x142594934: or rax, r12
    rax = t223;

    // 0x142594941: imul rcx, rax
    rcx = t224;

    // 0x14259494f: add r14, rcx
    r14 = t225;

    // 0x142594952: imul r14, qword ptr [rbp - 0xc0]
    r14 = t226;

    // 0x142594968: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3255;

    // 0x14259496c: imul rdx, rsi
    rdx = t227;

    // 0x142594970: mov rcx, r11
    rcx = v6872;

    // 0x142594973: or rcx, r13
    rcx = v6863;

    // 0x14259497d: imul rcx, rsi
    rcx = v7018;

    // 0x14259498b: mov rax, rcx
    rax = v7044;

    // 0x14259498e: imul rax, r8
    rax = t228;

    // 0x142594992: add rax, rdx
    rax = t229;

    // 0x142594995: imul rcx, r10
    rcx = t230;

    // 0x1425949a3: imul rdx, rsi
    rdx = t231;

    // 0x1425949b1: add r10, rdx
    r10 = t232;

    // 0x1425949b4: add r10, rcx
    r10 = t233;

    // 0x1425949b7: mov r11, qword ptr [rbp - 0x18]
    r11 = v6427;

    // 0x1425949bb: imul r10, r11
    r10 = v7084;

    // 0x1425949bf: add rax, r10
    rax = t234;

    // 0x1425949c2: sub rcx, r10
    rcx = t235;

    // 0x1425949cf: imul rdx, rsi
    rdx = t236;

    // 0x1425949dd: add r10, rdx
    r10 = t237;

    // 0x1425949e0: mov rdx, rsi
    rdx = v7018;

    // 0x1425949e3: imul rdx, r8
    rdx = t238;

    // 0x1425949e7: add r10, rcx
    r10 = t239;

    // 0x1425949ea: add rdx, rcx
    rdx = t240;

    // 0x1425949ed: imul r10, r12
    r10 = t241;

    // 0x1425949f1: add rax, r10
    rax = t242;

    // 0x1425949f4: sub rdx, r10
    rdx = t243;

    // 0x1425949f7: mov r10, qword ptr [rbp - 0x38]
    r10 = v4291;

    // 0x1425949fb: imul rdx, r10
    rdx = t244;

    // 0x1425949ff: add rdx, rax
    rdx = t245;

    // 0x142594a10: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4533;

    // 0x142594a2f: or rax, rcx
    rax = v7242;

    // 0x142594a3c: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4490;

    // 0x142594a43: imul rdx, rsi
    rdx = t246;

    // 0x142594a47: sub rsi, rax
    rsi = v7258;

    // 0x142594a4a: imul r15, rsi
    r15 = v7264;

    // 0x142594a4e: sub rdx, rax
    rdx = v7260;

    // 0x142594a51: sub rdx, r15
    rdx = t247;

    // 0x142594a54: sub rsi, r15
    rsi = t248;

    // 0x142594a57: lea r8, [r15 + rax]
    r8 = v7272;

    // 0x142594a5b: imul rdx, r12
    rdx = t249;

    // 0x142594a5f: add r8, rdx
    r8 = t250;

    // 0x142594a62: sub rsi, rdx
    rsi = t251;

    // 0x142594a65: imul rsi, r10
    rsi = t252;

    // 0x142594a69: add rsi, r8
    rsi = t253;

    // 0x142594a6c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4503;

    // 0x142594a70: sub rcx, rax
    rcx = v7334;

    // 0x142594a73: mov rdx, rcx
    rdx = v7336;

    // 0x142594a7b: add rax, rdx
    rax = v7346;

    // 0x142594a7e: sub rcx, rdx
    rcx = v7336;

    // 0x142594a81: sub r9, rax
    r9 = v5438;

    // 0x142594a84: imul r9, r13
    r9 = v7366;

    // 0x142594a88: add rax, r9
    rax = v7374;

    // 0x142594a8e: mov r8, r11
    r8 = v7092;

    // 0x142594a91: or r8, qword ptr [rbp - 0x20]
    r8 = v7394;

    // 0x142594a95: or r8, r10
    r8 = t254;

    // 0x142594a98: or r8, r12
    r8 = t255;

    // 0x142594a9b: imul r8, rcx
    r8 = t256;

    // 0x142594a9f: add r8, rax
    r8 = t257;

    // 0x142594aac: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5385;

    // 0x142594ab3: mov rax, r9
    rax = v7431;

    // 0x142594ab9: add rax, rax
    rax = v7435;

    // 0x142594abc: lea r15, [r9 + r11]
    r15 = v7429;

    // 0x142594ac0: mov rdx, r15
    rdx = v7450;

    // 0x142594ac3: sub r15, rax
    r15 = v7450;

    // 0x142594ad6: mov rcx, r9
    rcx = v7431;

    // 0x142594add: mov r10, r9
    r10 = v7431;

    // 0x142594af9: mov r13, qword ptr [rbp - 0x70]
    r13 = v2673;

    // 0x142594afd: mov r10, qword ptr [rbp - 8]
    r10 = v6644;

    // 0x142594b0d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6959;

    // 0x142594b19: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7178;

    // 0x142594b44: mov rax, rcx
    rax = v7662;

    // 0x142594b47: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4505;

    // 0x142594b4e: sub rax, rdx
    rax = t258;

    // 0x142594b51: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4291;

    // 0x142594b55: imul rax, rsi
    rax = t259;

    // 0x142594b59: add rax, rdx
    rax = t260;

    // 0x142594b63: mov rax, qword ptr [rbp - 0x88]
    rax = v2957;

    // 0x142594b6a: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4669;

    // 0x142594b71: sub rdx, rax
    rdx = t261;

    // 0x142594b74: imul rdx, rsi
    rdx = t262;

    // 0x142594b78: add rdx, rax
    rdx = t263;

    // 0x142594b82: mov rax, qword ptr [rbp - 0xf8]
    rax = v4434;

    // 0x142594ba8: sub rax, r9
    rax = v7763;

    // 0x142594bb8: mov r11, qword ptr [rbp - 0x90]
    r11 = v6863;

    // 0x142594bbf: imul rdi, r11
    rdi = v7781;

    // 0x142594bc3: add rdi, r9
    rdi = v7791;

    // 0x142594bd0: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4518;

    // 0x142594bd7: imul rsi, rdx
    rsi = t264;

    // 0x142594bdb: sub rdx, rdi
    rdx = t265;

    // 0x142594bde: mov r8, qword ptr [rbp - 0x20]
    r8 = v6701;

    // 0x142594be6: add rdx, rdi
    rdx = v7795;

    // 0x142594bf3: mov rax, qword ptr [rbp - 0xb0]
    rax = v5801;

    // 0x142594bfd: mov r14, qword ptr [rbp - 0x18]
    r14 = v6427;

    // 0x142594c01: imul r9, r14
    r9 = v7837;

    // 0x142594c12: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5917;

    // 0x142594c24: add rdi, r10
    rdi = v7867;

    // 0x142594c27: imul rdi, r11
    rdi = v7869;

    // 0x142594c4c: imul r15, r12
    r15 = t266;

    // 0x142594c50: sub r10, r11
    r10 = v7881;

    // 0x142594c60: mov rax, r14
    rax = v7845;

    // 0x142594c63: imul r8, r14
    r8 = v7927;

    // 0x142594c77: imul r14, r12
    r14 = t267;

    // 0x142594c7b: or r12, rax
    r12 = t268;

    // 0x142594c7e: sub rsi, rdx
    rsi = t269;

    // 0x142594c81: imul r12, rsi
    r12 = t270;

    // 0x142594c88: sub rcx, r12
    rcx = t271;

    // 0x142594c8b: imul rcx, qword ptr [rbp - 0x38]
    rcx = t272;

    // 0x142594c90: add r12, rdx
    r12 = t273;

    // 0x142594c93: add r12, rcx
    r12 = t274;

    // 0x142594cab: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2835;

    // 0x142594caf: add rax, rcx
    rax = v8035;

    // 0x142594cb5: add rcx, qword ptr [rbp - 0x48]
    rcx = t275;

    // 0x142594cb9: sub rcx, r15
    rcx = t276;

    // 0x142594cc6: add rdx, rcx
    rdx = t277;

    // 0x142594ccd: add r9, r15
    r9 = t278;

    // 0x142594cda: add rcx, r9
    rcx = t279;

    // 0x142594cdd: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4260;

    // 0x142594ce1: imul rdx, rsi
    rdx = t280;

    // 0x142594ce5: add rcx, rdx
    rcx = t281;

    // 0x142594cef: sub r10, r14
    r10 = t282;

    // 0x142594cfc: add rcx, r10
    rcx = t283;

    // 0x142594cff: imul rcx, qword ptr [rbp - 0x80]
    rcx = v8140;

    // 0x142594d04: sub r10, rcx
    r10 = t284;

    // 0x142594d11: add rdx, r10
    rdx = t285;

    // 0x142594d14: imul rdx, rsi
    rdx = t286;

    // 0x142594d1b: add rax, r11
    rax = v8174;

    // 0x142594d21: add rax, r14
    rax = t287;

    // 0x142594d24: add rax, rcx
    rax = t288;

    // 0x142594d27: add rax, rdx
    rax = t289;

    // 0x142594d2a: add rax, qword ptr [rbp - 8]
    rax = t290;

    // 0x142594d38: add rcx, rax
    rcx = t291;

    // 0x142594d3b: mov r12, r13
    r12 = v7535;

    // 0x142594d45: pop rbp
    rbp = v2057;

    // 0x1403a1be2: mov rsp, r12
    rsp = v8240;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6838;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6935;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7572;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7010;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7596;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7326;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7421;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7687;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7722;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7741;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8010;

    // 0x14038d2f8: pop rax
    rax = v8300;

    // 0x14038d313: pop rax
    rax = v8568;

    // 0x14038d3d5: pop rbx
    rbx = v8318;

    // 0x14038d3d6: pop rax
    rax = v8615;

    // 0x14021fee5: mov rax, qword ptr [r12 + 0xb8]
    rax = v8677;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v8993;

    // 0x14038efcd: mov rsp, r12
    rsp = v8960;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t292;
    zmm0 = t293;
    zmm0 = t294;
    zmm0 = t295;
    zmm0 = t296;
    zmm0 = t297;
    zmm0 = t298;
    zmm0 = t299;
    zmm0 = t300;
    zmm0 = t301;

    // 0x14038f004: mov r12, rsp
    r12 = v9033;

    // 0x140ed4edd: mov rcx, qword ptr [r12]
    rcx = v8268;

    // 0x140ed4ee1: mov rdx, qword ptr [r12 + 0x48]
    rdx = v8280;

    // 0x140ed4ee6: mov rsi, qword ptr [r12 + 0x80]
    rsi = v8288;

    // 0x140ed4efe: mov r8, qword ptr [r12 + 0x118]
    r8 = v8310;

    // 0x140ed4f06: mov r9, qword ptr [r12 + 0x148]
    r9 = v8690;

    // 0x140ed4f0e: mov r10, qword ptr [r12 + 0x150]
    r10 = v8320;

    // 0x14042d442: mov rbp, qword ptr [r12 + 0x190]
    rbp = v10165;

    // 0x140080a06: mov rbp, rsp
    rbp = v10204;

    // 0x140080a0a: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10135;

    // 0x140080a1a: mov rcx, qword ptr [r12 + 0x168]
    rcx = v8324;

    // 0x140080a22: mov rdx, qword ptr [r12 + 0x190]
    rdx = v10189;

    // 0x140080a3f: xor rsi, rcx
    rsi = t302;

    // 0x140080a59: cmove r11, r8
    r11 = v10238;

    // 0x140080a5d: cmovne r10, qword ptr [r12]
    r10 = v10267;

    // 0x140080a62: mov r8, qword ptr [r12 + 0x28]
    r8 = v8274;

    // 0x140080a67: mov rbx, qword ptr [r12 + 0x80]
    rbx = v8288;

    // 0x140080a6f: cmove rbx, r8
    rbx = v10287;

    // 0x140080a73: cmovne rdx, qword ptr [r12 + 0xe8]
    rdx = v10236;

    // 0x140080a7c: mov r14, qword ptr [r12 + 0x148]
    r14 = v8690;

    // 0x140080a84: cmove r14, rcx
    r14 = v10234;

    // 0x140080a91: cmovne r9, r8
    r9 = v10310;

    // 0x140080ac2: cmovne rsi, rcx
    rsi = v10250;

    // 0x140080ace: cmovne rax, rdi
    rax = v10259;

    // 0x140080ad6: pop rbp
    rbp = v10187;

    // 0x1403fe230: mov rsp, r12
    rsp = v10008;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v10285;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v10312;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v8278;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v8280;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v10291;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v8298;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v10293;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v8302;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v8304;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v10098;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v10297;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10380;

    // 0x14038d2f8: pop rax
    rax = v10453;

    // 0x14038d313: pop rax
    rax = v10721;

    // 0x14038d3d5: pop rbx
    rbx = v10471;

    // 0x14038d3d6: pop rax
    rax = v10768;

    // 0x14189ddb2: mov rax, qword ptr [r12 + 0xb8]
    rax = v10830;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v11146;

    // 0x14038efcd: mov rsp, r12
    rsp = v11113;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t303;
    zmm0 = t304;
    zmm0 = t305;
    zmm0 = t306;
    zmm0 = t307;
    zmm0 = t308;

    // 0x14038f004: mov r12, rsp
    r12 = v11186;

    // 0x141d0f858: mov r8, qword ptr [r12 + 0x40]
    r8 = v10431;

    // 0x141d0f85d: mov r9, qword ptr [r12 + 0x48]
    r9 = v10433;

    // 0x141d0f862: mov r10, qword ptr [r12 + 0x80]
    r10 = v10441;

    // 0x141d0f87a: mov r11, qword ptr [r12 + 0xf0]
    r11 = v10455;

    // 0x141d0f882: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v10457;

    // 0x141d0f892: mov r15, qword ptr [r12 + 0x148]
    r15 = v10843;

    // 0x141d0f8a2: mov rdx, qword ptr [r12 + 0x168]
    rdx = v10477;

    // 0x141d0f8fe: xor rsi, rdx
    rsi = t309;

    // 0x141d0f943: xor rsi, rdx
    rsi = t310;

    // 0x141d0f964: xor rcx, rdx
    rcx = t311;

    // 0x14130e962: mov rax, qword ptr [r12 + 0xa0]
    rax = v12383;

    // 0x14130e97a: mov rsi, qword ptr [r12 + 0x148]
    rsi = v12459;

    // 0x14045d391: mov rsp, r12
    rsp = v12157;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v12493;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v12339;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v12354;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v10451;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = 0x2000000;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v12420;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v12438;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v12459;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v12491;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v12609;

    // 0x1401b0888: mov rdi, rcx
    rdi = v12553;

    // 0x1401b0895: mov rdx, rcx
    rdx = v12553;

    // 0x1401b0898: imul rdx, rax
    rdx = t312;

    // 0x1401b089c: mov rbx, rdx
    rbx = v12683;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t313;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v12683;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t314;

    // 0x1401b08aa: shr rbx, cl
    rbx = t315;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t316;

    // 0x1401b08b0: imul rbx, rax
    rbx = t317;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t318;

    // 0x1401b08c1: imul rax, rbx
    rax = t319;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t320;

    // 0x1401b08d2: xor rcx, rax
    rcx = t321;

    // 0x1401b08df: imul rax, rbx
    rax = t322;

    // 0x1401b08ed: xor r8, rax
    r8 = t323;

    // 0x1401b08fa: imul rax, rbx
    rax = t324;

    // 0x1401b0905: sub r9, rax
    r9 = t325;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fedf8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t326;
    *(uint8_t*)0x7fff001fee4e = t327;
    *(uint8_t*)0x7fff001fee4d = t328;
    *(uint8_t*)0x7fff001fee4c = t329;
    *(uint8_t*)0x7fff001fee4b = t330;
    *(uint8_t*)0x7fff001fee4a = t331;
    *(uint8_t*)0x7fff001fee49 = t332;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t333;
    *(uint8_t*)0x7fff001fee76 = t334;
    *(uint8_t*)0x7fff001fee75 = t335;
    *(uint8_t*)0x7fff001fee74 = t336;
    *(uint8_t*)0x7fff001fee73 = t337;
    *(uint8_t*)0x7fff001fee72 = t338;
    *(uint8_t*)0x7fff001fee71 = t339;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t340;
    *(uint8_t*)0x7fff001fee96 = t341;
    *(uint8_t*)0x7fff001fee95 = t342;
    *(uint8_t*)0x7fff001fee94 = t343;
    *(uint8_t*)0x7fff001fee93 = t344;
    *(uint8_t*)0x7fff001fee92 = t345;
    *(uint8_t*)0x7fff001fee91 = t346;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t347;
    *(uint8_t*)0x7fff001feece = t348;
    *(uint8_t*)0x7fff001feecd = t349;
    *(uint8_t*)0x7fff001feecc = t350;
    *(uint8_t*)0x7fff001feecb = t351;
    *(uint8_t*)0x7fff001feeca = t352;
    *(uint8_t*)0x7fff001feec9 = t353;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t354;
    *(uint8_t*)0x7fff001fee26 = t355;
    *(uint8_t*)0x7fff001fee25 = t356;
    *(uint8_t*)0x7fff001fee24 = t357;
    *(uint8_t*)0x7fff001fee23 = t358;
    *(uint8_t*)0x7fff001fee22 = t359;
    *(uint8_t*)0x7fff001fee21 = t360;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t361;
    *(uint8_t*)0x7fff001fef2e = t362;
    *(uint8_t*)0x7fff001fef2d = t363;
    *(uint8_t*)0x7fff001fef2c = t364;
    *(uint8_t*)0x7fff001fef2b = t365;
    *(uint8_t*)0x7fff001fef2a = t366;
    *(uint8_t*)0x7fff001fef29 = t367;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t368;
    *(uint8_t*)0x7fff001fef3e = t369;
    *(uint8_t*)0x7fff001fef3d = t370;
    *(uint8_t*)0x7fff001fef3c = t371;
    *(uint8_t*)0x7fff001fef3b = t372;
    *(uint8_t*)0x7fff001fef3a = t373;
    *(uint8_t*)0x7fff001fef39 = t374;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t375;
    *(uint8_t*)0x7fff001fef46 = t376;
    *(uint8_t*)0x7fff001fef45 = t377;
    *(uint8_t*)0x7fff001fef44 = t378;
    *(uint8_t*)0x7fff001fef43 = t379;
    *(uint8_t*)0x7fff001fef42 = t380;
    *(uint8_t*)0x7fff001fef41 = t381;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t382;
    *(uint8_t*)0x7fff001fef66 = t383;
    *(uint8_t*)0x7fff001fef65 = t384;
    *(uint8_t*)0x7fff001fef64 = t385;
    *(uint8_t*)0x7fff001fef63 = t386;
    *(uint8_t*)0x7fff001fef62 = t387;
    *(uint8_t*)0x7fff001fef61 = t388;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t389;
    *(uint8_t*)0x7fff001fef96 = t390;
    *(uint8_t*)0x7fff001fef95 = t391;
    *(uint8_t*)0x7fff001fef94 = t392;
    *(uint8_t*)0x7fff001fef93 = t393;
    *(uint8_t*)0x7fff001fef92 = t394;
    *(uint8_t*)0x7fff001fef91 = t395;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t396;
    *(uint8_t*)0x7fff001fef9e = t397;
    *(uint8_t*)0x7fff001fef9d = t398;
    *(uint8_t*)0x7fff001fef9c = t399;
    *(uint8_t*)0x7fff001fef9b = t400;
    *(uint8_t*)0x7fff001fef9a = t401;
    *(uint8_t*)0x7fff001fef99 = t402;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t403;
    *(uint8_t*)0x7fff001fefb6 = t404;
    *(uint8_t*)0x7fff001fefb5 = t405;
    *(uint8_t*)0x7fff001fefb4 = t406;
    *(uint8_t*)0x7fff001fefb3 = t407;
    *(uint8_t*)0x7fff001fefb2 = t408;
    *(uint8_t*)0x7fff001fefb1 = t409;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14042fee6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141766d22: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141766d33: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142593bec: push rbp
    *(uint8_t*)0x7fff001fee37 = t382;
    *(uint8_t*)0x7fff001fee36 = t383;
    *(uint8_t*)0x7fff001fee35 = t384;
    *(uint8_t*)0x7fff001fee34 = t385;
    *(uint8_t*)0x7fff001fee33 = t386;
    *(uint8_t*)0x7fff001fee32 = t387;
    *(uint8_t*)0x7fff001fee31 = t388;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142593c18: cmp r11, rax
    *(bytes<0>*)<sym> = 0x79c0da787ee7845e;

    // 0x142593c21: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2820;

    // 0x142593c2d: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2835;

    // 0x142593c3b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2850;

    // 0x142593c65: cmp r11, rax
    *(bytes<0>*)<sym> = 0x178787b146397b5a;

    // 0x142593c6b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2924;

    // 0x142593c81: cmp r11, rax
    *(bytes<0>*)<sym> = 0x18166b1a86e0ee03;

    // 0x142593cf3: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t410;
    *(uint8_t*)0x7fff001fedae = t411;
    *(uint8_t*)0x7fff001fedad = t412;
    *(uint8_t*)0x7fff001fedac = t413;
    *(uint8_t*)0x7fff001fedab = t414;
    *(uint8_t*)0x7fff001fedaa = t415;
    *(uint8_t*)0x7fff001feda9 = t416;
    *(uint64_t*)0x7fff001feda8 = v2957;

    // 0x142593d39: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t417;
    *(uint8_t*)0x7fff001fee06 = t418;
    *(uint8_t*)0x7fff001fee05 = t419;
    *(uint8_t*)0x7fff001fee04 = t420;
    *(uint8_t*)0x7fff001fee03 = t421;
    *(uint8_t*)0x7fff001fee02 = t422;
    *(uint8_t*)0x7fff001fee01 = t423;
    *(uint64_t*)0x7fff001fee00 = v3151;

    // 0x142593dab: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t424;
    *(uint8_t*)0x7fff001fed26 = t425;
    *(uint8_t*)0x7fff001fed25 = t426;
    *(uint8_t*)0x7fff001fed24 = t427;
    *(uint8_t*)0x7fff001fed23 = t428;
    *(uint8_t*)0x7fff001fed22 = t429;
    *(uint8_t*)0x7fff001fed21 = t430;
    *(uint64_t*)0x7fff001fed20 = v3270;

    // 0x142593dc0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t431;
    *(uint8_t*)0x7fff001fed2e = t432;
    *(uint8_t*)0x7fff001fed2d = t433;
    *(uint8_t*)0x7fff001fed2c = t434;
    *(uint8_t*)0x7fff001fed2b = t435;
    *(uint8_t*)0x7fff001fed2a = t436;
    *(uint8_t*)0x7fff001fed29 = t437;
    *(uint64_t*)0x7fff001fed28 = v3285;

    // 0x142593dd3: mov ecx, esi
    *(bytes<0>*)<sym> = t438;

    // 0x142593dd5: and ecx, edi
    *(bytes<0>*)<sym> = t439;

    // 0x142593dd7: mov ebx, edx
    *(bytes<0>*)<sym> = t440;

    // 0x142593dd9: and ebx, edi
    *(bytes<0>*)<sym> = t441;

    // 0x142593ddb: add edx, eax
    *(bytes<0>*)<sym> = t442;

    // 0x142593ddd: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x142593de1: mov r12d, eax
    *(bytes<0>*)<sym> = t443;

    // 0x142593de4: shr r12d, 0x1b
    *(bytes<0>*)<sym> = t444;

    // 0x142593de8: and edx, edi
    *(bytes<0>*)<sym> = t445;

    // 0x142593df2: cmp ebx, edx
    *(bytes<0>*)<sym> = t446;

    // 0x142593df8: add r12d, r13d
    *(bytes<0>*)<sym> = t447;

    // 0x142593dfb: add esi, r12d
    *(bytes<0>*)<sym> = t448;

    // 0x142593e00: and ebx, eax
    *(bytes<0>*)<sym> = t449;

    // 0x142593e04: cmp ecx, ebx
    *(bytes<0>*)<sym> = t450;

    // 0x142593e0b: test r12d, r12d
    *(bytes<0>*)<sym> = v3391;

    // 0x142593e11: and ecx, r13d
    *(bytes<0>*)<sym> = t451;

    // 0x142593e14: or ecx, eax
    *(bytes<0>*)<sym> = t452;

    // 0x142593e16: add ecx, r9d
    *(bytes<0>*)<sym> = t453;

    // 0x142593e1b: test edx, edx
    *(bytes<0>*)<sym> = v3364;

    // 0x142593e20: lea r9d, [rax + rsi]
    *(bytes<0>*)<sym> = t454;

    // 0x142593e29: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = t455;

    // 0x142593e37: and ebx, eax
    *(bytes<0>*)<sym> = t456;

    // 0x142593e39: or ebx, r12d
    *(bytes<0>*)<sym> = t457;

    // 0x142593e60: lea eax, [rbx + rcx]
    *(bytes<0>*)<sym> = t458;

    // 0x142593e63: dec eax
    *(bytes<0>*)<sym> = t459;

    // 0x142593e79: shr eax, 9
    *(bytes<0>*)<sym> = t460;

    // 0x142593e7c: and eax, 1
    *(bytes<0>*)<sym> = t461;

    // 0x142593e83: mov edi, r8d
    *(bytes<0>*)<sym> = t462;

    // 0x142593fe7: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t463;
    *(uint8_t*)0x7fff001fedf6 = t464;
    *(uint8_t*)0x7fff001fedf5 = t465;
    *(uint8_t*)0x7fff001fedf4 = t466;
    *(uint8_t*)0x7fff001fedf3 = t467;
    *(uint8_t*)0x7fff001fedf2 = t468;
    *(uint8_t*)0x7fff001fedf1 = t469;
    *(uint64_t*)0x7fff001fedf0 = v3255;

    // 0x14259400d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t470;
    *(uint8_t*)0x7fff001fedee = t471;
    *(uint8_t*)0x7fff001feded = t472;
    *(uint8_t*)0x7fff001fedec = t473;
    *(uint8_t*)0x7fff001fedeb = t474;
    *(uint8_t*)0x7fff001fedea = t475;
    *(uint8_t*)0x7fff001fede9 = t476;
    *(uint64_t*)0x7fff001fede8 = v4016;

    // 0x142594069: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t477;
    *(uint8_t*)0x7fff001fed8e = t478;
    *(uint8_t*)0x7fff001fed8d = t479;
    *(uint8_t*)0x7fff001fed8c = t480;
    *(uint8_t*)0x7fff001fed8b = t481;
    *(uint8_t*)0x7fff001fed8a = t482;
    *(uint8_t*)0x7fff001fed89 = t483;
    *(uint64_t*)0x7fff001fed88 = v4213;

    // 0x14259408a: and ecx, r13d
    *(bytes<0>*)<sym> = t484;

    // 0x14259408d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t485;
    *(uint8_t*)0x7fff001fedbe = t486;
    *(uint8_t*)0x7fff001fedbd = t487;
    *(uint8_t*)0x7fff001fedbc = t488;
    *(uint8_t*)0x7fff001fedbb = t489;
    *(uint8_t*)0x7fff001fedba = t490;
    *(uint8_t*)0x7fff001fedb9 = t491;
    *(uint64_t*)0x7fff001fedb8 = v4260;

    // 0x142594094: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4278;

    // 0x14259409e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t492;
    *(uint8_t*)0x7fff001fedfe = t493;
    *(uint8_t*)0x7fff001fedfd = t494;
    *(uint8_t*)0x7fff001fedfc = t495;
    *(uint8_t*)0x7fff001fedfb = t496;
    *(uint8_t*)0x7fff001fedfa = t497;
    *(uint8_t*)0x7fff001fedf9 = t498;
    *(uint64_t*)0x7fff001fedf8 = v4291;

    // 0x1425940aa: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t499;
    *(uint8_t*)0x7fff001fed6e = t500;
    *(uint8_t*)0x7fff001fed6d = t501;
    *(uint8_t*)0x7fff001fed6c = t502;
    *(uint8_t*)0x7fff001fed6b = t503;
    *(uint8_t*)0x7fff001fed6a = t504;
    *(uint8_t*)0x7fff001fed69 = t505;
    *(uint64_t*)0x7fff001fed68 = v4313;

    // 0x1425940c6: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t506;
    *(uint8_t*)0x7fff001fed66 = t507;
    *(uint8_t*)0x7fff001fed65 = t508;
    *(uint8_t*)0x7fff001fed64 = t509;
    *(uint8_t*)0x7fff001fed63 = t510;
    *(uint8_t*)0x7fff001fed62 = t511;
    *(uint8_t*)0x7fff001fed61 = t512;
    *(uint64_t*)0x7fff001fed60 = v4332;

    // 0x1425940df: mov edx, edi
    *(bytes<0>*)<sym> = t513;

    // 0x1425940e7: movzx eax, dl
    *(bytes<0>*)<sym> = t514;
    *(bytes<0>*)<sym> = t515;

    // 0x1425940ea: and eax, 1
    *(bytes<0>*)<sym> = t516;

    // 0x142594113: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t517;
    *(uint8_t*)0x7fff001fed3e = t518;
    *(uint8_t*)0x7fff001fed3d = t519;
    *(uint8_t*)0x7fff001fed3c = t520;
    *(uint8_t*)0x7fff001fed3b = t521;
    *(uint8_t*)0x7fff001fed3a = t522;
    *(uint8_t*)0x7fff001fed39 = t523;
    *(uint64_t*)0x7fff001fed38 = v4434;

    // 0x14259411d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4449;

    // 0x142594125: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4462;

    // 0x14259412d: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t524;
    *(uint8_t*)0x7fff001fed76 = t525;
    *(uint8_t*)0x7fff001fed75 = t526;
    *(uint8_t*)0x7fff001fed74 = t527;
    *(uint8_t*)0x7fff001fed73 = t528;
    *(uint8_t*)0x7fff001fed72 = t529;
    *(uint8_t*)0x7fff001fed71 = t530;
    *(uint64_t*)0x7fff001fed70 = v4475;

    // 0x142594142: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t531;
    *(uint8_t*)0x7fff001fed5e = t532;
    *(uint8_t*)0x7fff001fed5d = t533;
    *(uint8_t*)0x7fff001fed5c = t534;
    *(uint8_t*)0x7fff001fed5b = t535;
    *(uint8_t*)0x7fff001fed5a = t536;
    *(uint8_t*)0x7fff001fed59 = t537;
    *(uint64_t*)0x7fff001fed58 = v4490;

    // 0x142594157: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t538;
    *(uint8_t*)0x7fff001fed46 = t539;
    *(uint8_t*)0x7fff001fed45 = t540;
    *(uint8_t*)0x7fff001fed44 = t541;
    *(uint8_t*)0x7fff001fed43 = t542;
    *(uint8_t*)0x7fff001fed42 = t543;
    *(uint8_t*)0x7fff001fed41 = t544;
    *(uint64_t*)0x7fff001fed40 = v4505;

    // 0x142594165: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t545;
    *(uint8_t*)0x7fff001fed36 = t546;
    *(uint8_t*)0x7fff001fed35 = t547;
    *(uint8_t*)0x7fff001fed34 = t548;
    *(uint8_t*)0x7fff001fed33 = t549;
    *(uint8_t*)0x7fff001fed32 = t550;
    *(uint8_t*)0x7fff001fed31 = t551;
    *(uint64_t*)0x7fff001fed30 = v4518;

    // 0x14259417a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4533;

    // 0x14259419b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4565;

    // 0x1425941b0: mov qword ptr [rax + r8], rsi
    *(uint8_t*)0x7fff001ff087 = t524;
    *(uint8_t*)0x7fff001ff086 = t525;
    *(uint8_t*)0x7fff001ff085 = t526;
    *(uint8_t*)0x7fff001ff084 = t527;
    *(uint8_t*)0x7fff001ff083 = t528;
    *(uint8_t*)0x7fff001ff082 = t529;
    *(uint8_t*)0x7fff001ff081 = t530;
    *(uint64_t*)0x7fff001ff080 = v4475;

    // 0x1425941f7: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v4669;

    // 0x142594202: mov qword ptr [rax + r8], rdx
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x7f;
    *(uint8_t*)0x7fff001ff08c = 0xff;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x1f;
    *(uint8_t*)0x7fff001ff089 = 0xf1;
    *(uint64_t*)0x7fff001ff088 = v4669;

    // 0x1425942a3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x18166b1a86e0ee04;

    // 0x1425942a9: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4878;

    // 0x1425942b6: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v4622;

    // 0x142594321: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v4503;

    // 0x1425943a9: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425943af: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x61e5c42;

    // 0x1425943e4: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425943fd: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x4605c62;

    // 0x14259440e: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v5385;

    // 0x142594499: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x22;
    *(uint8_t*)0x7fff001ff009 = 0x94;
    *(uint64_t*)0x7fff001ff008 = v5538;

    // 0x14259457a: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v5801;

    // 0x1425945cf: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe2d72625609a38b0;

    // 0x1425945df: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5917;

    // 0x1425946fb: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9a960b07576bb126;

    // 0x142594756: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v6130;

    // 0x14259476e: movzx eax, byte ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t552;

    // 0x142594775: movzx r12d, dl
    *(bytes<0>*)<sym> = t553;
    *(bytes<0>*)<sym> = t554;

    // 0x142594779: and r12d, eax
    *(bytes<0>*)<sym> = t555;

    // 0x1425947e9: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t556;
    *(uint8_t*)0x7fff001fedee = t557;
    *(uint8_t*)0x7fff001feded = t558;
    *(uint8_t*)0x7fff001fedec = t559;
    *(uint8_t*)0x7fff001fedeb = t560;
    *(uint8_t*)0x7fff001fedea = t561;
    *(uint8_t*)0x7fff001fede9 = t562;
    *(uint64_t*)0x7fff001fede8 = v6514;

    // 0x14259483d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t563;
    *(uint8_t*)0x7fff001fee2e = t564;
    *(uint8_t*)0x7fff001fee2d = t565;
    *(uint8_t*)0x7fff001fee2c = t566;
    *(uint8_t*)0x7fff001fee2b = t567;
    *(uint8_t*)0x7fff001fee2a = t568;
    *(uint8_t*)0x7fff001fee29 = t569;
    *(uint64_t*)0x7fff001fee28 = v6644;

    // 0x14259489a: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v6427;

    // 0x1425948e5: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v6701;

    // 0x14259492a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t570;
    *(uint8_t*)0x7fff001fee26 = t571;
    *(uint8_t*)0x7fff001fee25 = t572;
    *(uint8_t*)0x7fff001fee24 = t573;
    *(uint8_t*)0x7fff001fee23 = t574;
    *(uint8_t*)0x7fff001fee22 = t575;
    *(uint8_t*)0x7fff001fee21 = t576;
    *(uint64_t*)0x7fff001fee20 = v6959;

    // 0x142594976: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v6863;

    // 0x142594a02: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t577;
    *(uint8_t*)0x7fff001fedf6 = t578;
    *(uint8_t*)0x7fff001fedf5 = t579;
    *(uint8_t*)0x7fff001fedf4 = t580;
    *(uint8_t*)0x7fff001fedf3 = t581;
    *(uint8_t*)0x7fff001fedf2 = t582;
    *(uint8_t*)0x7fff001fedf1 = t583;
    *(uint64_t*)0x7fff001fedf0 = v7178;

    // 0x142594aed: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142594af6: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x142594b01: mov qword ptr [r13], r10
    *(uint8_t*)0x7fff001fee47 = t584;
    *(uint8_t*)0x7fff001fee46 = t585;
    *(uint8_t*)0x7fff001fee45 = t586;
    *(uint8_t*)0x7fff001fee44 = t587;
    *(uint8_t*)0x7fff001fee43 = t588;
    *(uint8_t*)0x7fff001fee42 = t589;
    *(uint8_t*)0x7fff001fee41 = t590;
    *(uint64_t*)0x7fff001fee40 = v7537;

    // 0x142594b05: mov qword ptr [r13 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t591;
    *(uint8_t*)0x7fff001fee4e = t592;
    *(uint8_t*)0x7fff001fee4d = t593;
    *(uint8_t*)0x7fff001fee4c = t594;
    *(uint8_t*)0x7fff001fee4b = t595;
    *(uint8_t*)0x7fff001fee4a = t596;
    *(uint8_t*)0x7fff001fee49 = t597;
    *(uint64_t*)0x7fff001fee48 = v6838;

    // 0x142594b09: mov qword ptr [r13 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t598;
    *(uint8_t*)0x7fff001fee76 = t599;
    *(uint8_t*)0x7fff001fee75 = t600;
    *(uint8_t*)0x7fff001fee74 = t601;
    *(uint8_t*)0x7fff001fee73 = t602;
    *(uint8_t*)0x7fff001fee72 = t603;
    *(uint8_t*)0x7fff001fee71 = t604;
    *(uint64_t*)0x7fff001fee70 = v6935;

    // 0x142594b11: mov qword ptr [r13 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t605;
    *(uint8_t*)0x7fff001fee8e = t606;
    *(uint8_t*)0x7fff001fee8d = t607;
    *(uint8_t*)0x7fff001fee8c = t608;
    *(uint8_t*)0x7fff001fee8b = t609;
    *(uint8_t*)0x7fff001fee8a = t610;
    *(uint8_t*)0x7fff001fee89 = t611;
    *(uint64_t*)0x7fff001fee88 = v7572;

    // 0x142594b15: mov qword ptr [r13 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t612;
    *(uint8_t*)0x7fff001fee96 = t613;
    *(uint8_t*)0x7fff001fee95 = t614;
    *(uint8_t*)0x7fff001fee94 = t615;
    *(uint8_t*)0x7fff001fee93 = t616;
    *(uint8_t*)0x7fff001fee92 = t617;
    *(uint8_t*)0x7fff001fee91 = t618;
    *(uint64_t*)0x7fff001fee90 = v7010;

    // 0x142594b1d: mov qword ptr [r13 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t619;
    *(uint8_t*)0x7fff001feece = t620;
    *(uint8_t*)0x7fff001feecd = t621;
    *(uint8_t*)0x7fff001feecc = t622;
    *(uint8_t*)0x7fff001feecb = t623;
    *(uint8_t*)0x7fff001feeca = t624;
    *(uint8_t*)0x7fff001feec9 = t625;
    *(uint64_t*)0x7fff001feec8 = v7596;

    // 0x142594b24: mov qword ptr [r13 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t626;
    *(uint8_t*)0x7fff001fef2e = t627;
    *(uint8_t*)0x7fff001fef2d = t628;
    *(uint8_t*)0x7fff001fef2c = t629;
    *(uint8_t*)0x7fff001fef2b = t630;
    *(uint8_t*)0x7fff001fef2a = t631;
    *(uint8_t*)0x7fff001fef29 = t632;
    *(uint64_t*)0x7fff001fef28 = v7326;

    // 0x142594b2b: mov qword ptr [r13 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t633;
    *(uint8_t*)0x7fff001fef36 = t634;
    *(uint8_t*)0x7fff001fef35 = t635;
    *(uint8_t*)0x7fff001fef34 = t636;
    *(uint8_t*)0x7fff001fef33 = t637;
    *(uint8_t*)0x7fff001fef32 = t638;
    *(uint8_t*)0x7fff001fef31 = t639;
    *(uint64_t*)0x7fff001fef30 = v7421;

    // 0x142594b5c: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t640;
    *(uint8_t*)0x7fff001fef46 = t641;
    *(uint8_t*)0x7fff001fef45 = t642;
    *(uint8_t*)0x7fff001fef44 = t643;
    *(uint8_t*)0x7fff001fef43 = t644;
    *(uint8_t*)0x7fff001fef42 = t645;
    *(uint8_t*)0x7fff001fef41 = t646;
    *(uint64_t*)0x7fff001fef40 = v7687;

    // 0x142594b7b: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t647;
    *(uint8_t*)0x7fff001fef66 = t648;
    *(uint8_t*)0x7fff001fef65 = t649;
    *(uint8_t*)0x7fff001fef64 = t650;
    *(uint8_t*)0x7fff001fef63 = t651;
    *(uint8_t*)0x7fff001fef62 = t652;
    *(uint8_t*)0x7fff001fef61 = t653;
    *(uint64_t*)0x7fff001fef60 = v7722;

    // 0x142594b89: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t654;
    *(uint8_t*)0x7fff001fef9e = t655;
    *(uint8_t*)0x7fff001fef9d = t656;
    *(uint8_t*)0x7fff001fef9c = t657;
    *(uint8_t*)0x7fff001fef9b = t658;
    *(uint8_t*)0x7fff001fef9a = t659;
    *(uint8_t*)0x7fff001fef99 = t660;
    *(uint64_t*)0x7fff001fef98 = v7741;

    // 0x142594c96: mov qword ptr [r13 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t661;
    *(uint8_t*)0x7fff001fefb6 = t662;
    *(uint8_t*)0x7fff001fefb5 = t663;
    *(uint8_t*)0x7fff001fefb4 = t664;
    *(uint8_t*)0x7fff001fefb3 = t665;
    *(uint8_t*)0x7fff001fefb2 = t666;
    *(uint8_t*)0x7fff001fefb1 = t667;
    *(uint64_t*)0x7fff001fefb0 = v8010;

    // 0x142594ce8: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t668;
    *(uint8_t*)0x7fff001fefde = t669;
    *(uint8_t*)0x7fff001fefdd = t670;
    *(uint8_t*)0x7fff001fefdc = t671;
    *(uint8_t*)0x7fff001fefdb = t672;
    *(uint8_t*)0x7fff001fefda = t673;
    *(uint8_t*)0x7fff001fefd9 = t674;
    *(uint64_t*)0x7fff001fefd8 = v8111;

    // 0x1403a1bf2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x1b;
    *(uint64_t*)0x7fff001feff8 = 0x1403a1bf6;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t675;
    *(uint8_t*)0x7fff001fee3e = t676;
    *(uint8_t*)0x7fff001fee3d = t677;
    *(uint8_t*)0x7fff001fee3c = t678;
    *(uint8_t*)0x7fff001fee3b = t679;
    *(uint8_t*)0x7fff001fee3a = t680;
    *(uint8_t*)0x7fff001fee39 = t681;
    *(uint64_t*)0x7fff001fee38 = v8268;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t682;
    *(uint8_t*)0x7fff001fee66 = t683;
    *(uint8_t*)0x7fff001fee65 = t684;
    *(uint8_t*)0x7fff001fee64 = t685;
    *(uint8_t*)0x7fff001fee63 = t686;
    *(uint8_t*)0x7fff001fee62 = t687;
    *(uint8_t*)0x7fff001fee61 = t688;
    *(uint64_t*)0x7fff001fee60 = v8274;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fee7f = t689;
    *(uint8_t*)0x7fff001fee7e = t690;
    *(uint8_t*)0x7fff001fee7d = t691;
    *(uint8_t*)0x7fff001fee7c = t692;
    *(uint8_t*)0x7fff001fee7b = t693;
    *(uint8_t*)0x7fff001fee7a = t694;
    *(uint8_t*)0x7fff001fee79 = t695;
    *(uint64_t*)0x7fff001fee78 = v8278;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t696;
    *(uint8_t*)0x7fff001fee86 = t697;
    *(uint8_t*)0x7fff001fee85 = t698;
    *(uint8_t*)0x7fff001fee84 = t699;
    *(uint8_t*)0x7fff001fee83 = t700;
    *(uint8_t*)0x7fff001fee82 = t701;
    *(uint8_t*)0x7fff001fee81 = t702;
    *(uint64_t*)0x7fff001fee80 = v8280;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t703;
    *(uint8_t*)0x7fff001feebe = t704;
    *(uint8_t*)0x7fff001feebd = t705;
    *(uint8_t*)0x7fff001feebc = t706;
    *(uint8_t*)0x7fff001feebb = t707;
    *(uint8_t*)0x7fff001feeba = t708;
    *(uint8_t*)0x7fff001feeb9 = t709;
    *(uint64_t*)0x7fff001feeb8 = v8288;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t710;
    *(uint8_t*)0x7fff001fee2e = t711;
    *(uint8_t*)0x7fff001fee2d = t712;
    *(uint8_t*)0x7fff001fee2c = t713;
    *(uint8_t*)0x7fff001fee2b = t714;
    *(uint8_t*)0x7fff001fee2a = t715;
    *(uint8_t*)0x7fff001fee29 = t716;
    *(uint64_t*)0x7fff001fee28 = v8300;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v8554;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t717;
    *(uint8_t*)0x7fff001fee2e = t718;
    *(uint8_t*)0x7fff001fee2d = t719;
    *(uint8_t*)0x7fff001fee2c = t720;
    *(uint8_t*)0x7fff001fee2b = t721;
    *(uint8_t*)0x7fff001fee2a = t722;
    *(uint8_t*)0x7fff001fee29 = t723;
    *(uint64_t*)0x7fff001fee28 = v8568;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v8602;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t724;
    *(uint8_t*)0x7fff001fee26 = t725;
    *(uint8_t*)0x7fff001fee25 = t726;
    *(uint8_t*)0x7fff001fee24 = t727;
    *(uint8_t*)0x7fff001fee23 = t728;
    *(uint8_t*)0x7fff001fee22 = t729;
    *(uint8_t*)0x7fff001fee21 = t730;
    *(uint64_t*)0x7fff001fee20 = v8615;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t731;
    *(uint8_t*)0x7fff001fee1e = t732;
    *(uint8_t*)0x7fff001fee1d = t733;
    *(uint8_t*)0x7fff001fee1c = t734;
    *(uint8_t*)0x7fff001fee1b = t735;
    *(uint8_t*)0x7fff001fee1a = t736;
    *(uint8_t*)0x7fff001fee19 = t737;
    *(uint64_t*)0x7fff001fee18 = v8318;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v8677;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t738;
    *(uint8_t*)0x7fff001fef1e = t739;
    *(uint8_t*)0x7fff001fef1d = t740;
    *(uint8_t*)0x7fff001fef1c = t741;
    *(uint8_t*)0x7fff001fef1b = t742;
    *(uint8_t*)0x7fff001fef1a = t743;
    *(uint8_t*)0x7fff001fef19 = t744;
    *(uint64_t*)0x7fff001fef18 = v8298;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t745;
    *(uint8_t*)0x7fff001fef26 = t746;
    *(uint8_t*)0x7fff001fef25 = t747;
    *(uint8_t*)0x7fff001fef24 = t748;
    *(uint8_t*)0x7fff001fef23 = t749;
    *(uint8_t*)0x7fff001fef22 = t750;
    *(uint8_t*)0x7fff001fef21 = t751;
    *(uint64_t*)0x7fff001fef20 = v8693;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t752;
    *(uint8_t*)0x7fff001fef2e = t753;
    *(uint8_t*)0x7fff001fef2d = t754;
    *(uint8_t*)0x7fff001fef2c = t755;
    *(uint8_t*)0x7fff001fef2b = t756;
    *(uint8_t*)0x7fff001fef2a = t757;
    *(uint8_t*)0x7fff001fef29 = t758;
    *(uint64_t*)0x7fff001fef28 = v8302;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t759;
    *(uint8_t*)0x7fff001fef36 = t760;
    *(uint8_t*)0x7fff001fef35 = t761;
    *(uint8_t*)0x7fff001fef34 = t762;
    *(uint8_t*)0x7fff001fef33 = t763;
    *(uint8_t*)0x7fff001fef32 = t764;
    *(uint8_t*)0x7fff001fef31 = t765;
    *(uint64_t*)0x7fff001fef30 = v8304;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v8306;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t766;
    *(uint8_t*)0x7fff001fef56 = t767;
    *(uint8_t*)0x7fff001fef55 = t768;
    *(uint8_t*)0x7fff001fef54 = t769;
    *(uint8_t*)0x7fff001fef53 = t770;
    *(uint8_t*)0x7fff001fef52 = t771;
    *(uint8_t*)0x7fff001fef51 = t772;
    *(uint64_t*)0x7fff001fef50 = v8310;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v8312;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t773;
    *(uint8_t*)0x7fff001fef86 = t774;
    *(uint8_t*)0x7fff001fef85 = t775;
    *(uint8_t*)0x7fff001fef84 = t776;
    *(uint8_t*)0x7fff001fef83 = t777;
    *(uint8_t*)0x7fff001fef82 = t778;
    *(uint8_t*)0x7fff001fef81 = t779;
    *(uint64_t*)0x7fff001fef80 = v8690;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t780;
    *(uint8_t*)0x7fff001fef8e = t781;
    *(uint8_t*)0x7fff001fef8d = t782;
    *(uint8_t*)0x7fff001fef8c = t783;
    *(uint8_t*)0x7fff001fef8b = t784;
    *(uint8_t*)0x7fff001fef8a = t785;
    *(uint8_t*)0x7fff001fef89 = t786;
    *(uint64_t*)0x7fff001fef88 = v8320;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t787;
    *(uint8_t*)0x7fff001fefa6 = t788;
    *(uint8_t*)0x7fff001fefa5 = t789;
    *(uint8_t*)0x7fff001fefa4 = t790;
    *(uint8_t*)0x7fff001fefa3 = t791;
    *(uint8_t*)0x7fff001fefa2 = t792;
    *(uint8_t*)0x7fff001fefa1 = t793;
    *(uint64_t*)0x7fff001fefa0 = v8324;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x14021feed: mov qword ptr [r12 + 0x190], 0xffffffffffffff18
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff18;

    // 0x14021ff00: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v8993;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9015;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t794;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v8381;
    *(uint8_t*)0x7fff001fed5e = v8382;
    *(uint8_t*)0x7fff001fed5d = v8383;
    *(uint8_t*)0x7fff001fed5c = v8384;
    *(uint8_t*)0x7fff001fed5b = v8385;
    *(uint8_t*)0x7fff001fed5a = v8386;
    *(uint8_t*)0x7fff001fed59 = v8387;
    *(uint8_t*)0x7fff001fed57 = v8362;
    *(uint8_t*)0x7fff001fed56 = v8363;
    *(uint8_t*)0x7fff001fed55 = v8364;
    *(uint8_t*)0x7fff001fed54 = v8365;
    *(uint8_t*)0x7fff001fed53 = v8366;
    *(uint8_t*)0x7fff001fed52 = v8367;
    *(uint8_t*)0x7fff001fed51 = v8368;
    *(uint128_t*)0x7fff001fed50 = v9048;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t795;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v8411;
    *(uint8_t*)0x7fff001fed7e = v8412;
    *(uint8_t*)0x7fff001fed7d = v8413;
    *(uint8_t*)0x7fff001fed7c = v8414;
    *(uint8_t*)0x7fff001fed7b = v8415;
    *(uint8_t*)0x7fff001fed7a = v8416;
    *(uint8_t*)0x7fff001fed79 = v8417;
    *(uint8_t*)0x7fff001fed77 = v8392;
    *(uint8_t*)0x7fff001fed76 = v8393;
    *(uint8_t*)0x7fff001fed75 = v8394;
    *(uint8_t*)0x7fff001fed74 = v8395;
    *(uint8_t*)0x7fff001fed73 = v8396;
    *(uint8_t*)0x7fff001fed72 = v8397;
    *(uint8_t*)0x7fff001fed71 = v8398;
    *(uint128_t*)0x7fff001fed70 = v9125;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t796;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v8452;
    *(uint8_t*)0x7fff001fed9e = v8453;
    *(uint8_t*)0x7fff001fed9d = v8454;
    *(uint8_t*)0x7fff001fed9c = v8455;
    *(uint8_t*)0x7fff001fed9b = v8456;
    *(uint8_t*)0x7fff001fed9a = v8457;
    *(uint8_t*)0x7fff001fed99 = v8458;
    *(uint8_t*)0x7fff001fed97 = v8441;
    *(uint8_t*)0x7fff001fed96 = v8442;
    *(uint8_t*)0x7fff001fed95 = v8443;
    *(uint8_t*)0x7fff001fed94 = v8444;
    *(uint8_t*)0x7fff001fed93 = v8445;
    *(uint8_t*)0x7fff001fed92 = v8446;
    *(uint8_t*)0x7fff001fed91 = v8447;
    *(uint128_t*)0x7fff001fed90 = v9202;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t797;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v8558;
    *(uint8_t*)0x7fff001fedde = v8559;
    *(uint8_t*)0x7fff001feddd = v8560;
    *(uint8_t*)0x7fff001feddc = v8561;
    *(uint8_t*)0x7fff001feddb = v8562;
    *(uint8_t*)0x7fff001fedda = v8563;
    *(uint8_t*)0x7fff001fedd9 = v8564;
    *(uint8_t*)0x7fff001fedd7 = v8520;
    *(uint8_t*)0x7fff001fedd6 = v8521;
    *(uint8_t*)0x7fff001fedd5 = v8522;
    *(uint8_t*)0x7fff001fedd4 = v8523;
    *(uint8_t*)0x7fff001fedd3 = v8524;
    *(uint8_t*)0x7fff001fedd2 = v8525;
    *(uint8_t*)0x7fff001fedd1 = v8526;
    *(uint128_t*)0x7fff001fedd0 = v9355;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t798;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v8748;
    *(uint8_t*)0x7fff001fee3e = v8749;
    *(uint8_t*)0x7fff001fee3d = v8750;
    *(uint8_t*)0x7fff001fee3c = v8751;
    *(uint8_t*)0x7fff001fee3b = v8752;
    *(uint8_t*)0x7fff001fee3a = v8753;
    *(uint8_t*)0x7fff001fee39 = v8754;
    *(uint8_t*)0x7fff001fee37 = v8737;
    *(uint8_t*)0x7fff001fee36 = v8738;
    *(uint8_t*)0x7fff001fee35 = v8739;
    *(uint8_t*)0x7fff001fee34 = v8740;
    *(uint8_t*)0x7fff001fee33 = v8741;
    *(uint8_t*)0x7fff001fee32 = v8742;
    *(uint8_t*)0x7fff001fee31 = v8743;
    *(uint128_t*)0x7fff001fee30 = v9584;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t799;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v8770;
    *(uint8_t*)0x7fff001fee4e = v8771;
    *(uint8_t*)0x7fff001fee4d = v8772;
    *(uint8_t*)0x7fff001fee4c = v8773;
    *(uint8_t*)0x7fff001fee4b = v8774;
    *(uint8_t*)0x7fff001fee4a = v8775;
    *(uint8_t*)0x7fff001fee49 = v8776;
    *(uint8_t*)0x7fff001fee47 = v8759;
    *(uint8_t*)0x7fff001fee46 = v8760;
    *(uint8_t*)0x7fff001fee45 = v8761;
    *(uint8_t*)0x7fff001fee44 = v8762;
    *(uint8_t*)0x7fff001fee43 = v8763;
    *(uint8_t*)0x7fff001fee42 = v8764;
    *(uint8_t*)0x7fff001fee41 = v8765;
    *(uint128_t*)0x7fff001fee40 = v9623;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t800;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v8811;
    *(uint8_t*)0x7fff001fee6e = v8812;
    *(uint8_t*)0x7fff001fee6d = v8813;
    *(uint8_t*)0x7fff001fee6c = v8814;
    *(uint8_t*)0x7fff001fee6b = v8815;
    *(uint8_t*)0x7fff001fee6a = v8816;
    *(uint8_t*)0x7fff001fee69 = v8817;
    *(uint8_t*)0x7fff001fee67 = v8792;
    *(uint8_t*)0x7fff001fee66 = v8793;
    *(uint8_t*)0x7fff001fee65 = v8794;
    *(uint8_t*)0x7fff001fee64 = v8795;
    *(uint8_t*)0x7fff001fee63 = v8796;
    *(uint8_t*)0x7fff001fee62 = v8797;
    *(uint8_t*)0x7fff001fee61 = v8798;
    *(uint128_t*)0x7fff001fee60 = v9700;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t801;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v8871;
    *(uint8_t*)0x7fff001fee9e = v8872;
    *(uint8_t*)0x7fff001fee9d = v8873;
    *(uint8_t*)0x7fff001fee9c = v8874;
    *(uint8_t*)0x7fff001fee9b = v8875;
    *(uint8_t*)0x7fff001fee9a = v8876;
    *(uint8_t*)0x7fff001fee99 = v8877;
    *(uint8_t*)0x7fff001fee97 = v8852;
    *(uint8_t*)0x7fff001fee96 = v8853;
    *(uint8_t*)0x7fff001fee95 = v8854;
    *(uint8_t*)0x7fff001fee94 = v8855;
    *(uint8_t*)0x7fff001fee93 = v8856;
    *(uint8_t*)0x7fff001fee92 = v8857;
    *(uint8_t*)0x7fff001fee91 = v8858;
    *(uint128_t*)0x7fff001fee90 = v9815;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t802;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v8901;
    *(uint8_t*)0x7fff001feeae = v8902;
    *(uint8_t*)0x7fff001feead = v8903;
    *(uint8_t*)0x7fff001feeac = v8904;
    *(uint8_t*)0x7fff001feeab = v8905;
    *(uint8_t*)0x7fff001feeaa = v8906;
    *(uint8_t*)0x7fff001feea9 = v8907;
    *(uint8_t*)0x7fff001feea7 = v8882;
    *(uint8_t*)0x7fff001feea6 = v8883;
    *(uint8_t*)0x7fff001feea5 = v8884;
    *(uint8_t*)0x7fff001feea4 = v8885;
    *(uint8_t*)0x7fff001feea3 = v8886;
    *(uint8_t*)0x7fff001feea2 = v8887;
    *(uint8_t*)0x7fff001feea1 = v8888;
    *(uint128_t*)0x7fff001feea0 = v9854;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t803;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v8912;
    *(uint8_t*)0x7fff001feebe = v8913;
    *(uint8_t*)0x7fff001feebd = v8914;
    *(uint8_t*)0x7fff001feebc = v8915;
    *(uint8_t*)0x7fff001feebb = v8916;
    *(uint8_t*)0x7fff001feeba = v8917;
    *(uint8_t*)0x7fff001feeb9 = v8918;
    *(uint8_t*)0x7fff001feeb7 = v8893;
    *(uint8_t*)0x7fff001feeb6 = v8894;
    *(uint8_t*)0x7fff001feeb5 = v8895;
    *(uint8_t*)0x7fff001feeb4 = v8896;
    *(uint8_t*)0x7fff001feeb3 = v8897;
    *(uint8_t*)0x7fff001feeb2 = v8898;
    *(uint8_t*)0x7fff001feeb1 = v8899;
    *(uint128_t*)0x7fff001feeb0 = v9893;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed4f16: mov qword ptr [rdi - 8], r8
    *(uint8_t*)0x7fff001feff7 = t804;
    *(uint8_t*)0x7fff001feff6 = t805;
    *(uint8_t*)0x7fff001feff5 = t806;
    *(uint8_t*)0x7fff001feff4 = t807;
    *(uint8_t*)0x7fff001feff3 = t808;
    *(uint8_t*)0x7fff001feff2 = t809;
    *(uint8_t*)0x7fff001feff1 = t810;
    *(uint64_t*)0x7fff001feff0 = v10037;

    // 0x140ed4f1a: mov qword ptr [rdi - 0x10], rdx
    *(uint8_t*)0x7fff001fefef = t811;
    *(uint8_t*)0x7fff001fefee = t812;
    *(uint8_t*)0x7fff001fefed = t813;
    *(uint8_t*)0x7fff001fefec = t814;
    *(uint8_t*)0x7fff001fefeb = t815;
    *(uint8_t*)0x7fff001fefea = t816;
    *(uint8_t*)0x7fff001fefe9 = t817;
    *(uint64_t*)0x7fff001fefe8 = v10029;

    // 0x140ed4f1e: mov qword ptr [rdi - 0x18], rsi
    *(uint8_t*)0x7fff001fefe7 = t818;
    *(uint8_t*)0x7fff001fefe6 = t819;
    *(uint8_t*)0x7fff001fefe5 = t820;
    *(uint8_t*)0x7fff001fefe4 = t821;
    *(uint8_t*)0x7fff001fefe3 = t822;
    *(uint8_t*)0x7fff001fefe2 = t823;
    *(uint8_t*)0x7fff001fefe1 = t824;
    *(uint64_t*)0x7fff001fefe0 = v10031;

    // 0x140ed4f22: mov qword ptr [rdi - 0x20], r10
    *(uint8_t*)0x7fff001fefdf = t825;
    *(uint8_t*)0x7fff001fefde = t826;
    *(uint8_t*)0x7fff001fefdd = t827;
    *(uint8_t*)0x7fff001fefdc = t828;
    *(uint8_t*)0x7fff001fefdb = t829;
    *(uint8_t*)0x7fff001fefda = t830;
    *(uint8_t*)0x7fff001fefd9 = t831;
    *(uint64_t*)0x7fff001fefd8 = v10041;

    // 0x140ed4f26: mov qword ptr [rdi - 0x28], r9
    *(uint8_t*)0x7fff001fefd7 = t832;
    *(uint8_t*)0x7fff001fefd6 = t833;
    *(uint8_t*)0x7fff001fefd5 = t834;
    *(uint8_t*)0x7fff001fefd4 = t835;
    *(uint8_t*)0x7fff001fefd3 = t836;
    *(uint8_t*)0x7fff001fefd2 = t837;
    *(uint8_t*)0x7fff001fefd1 = t838;
    *(uint64_t*)0x7fff001fefd0 = v10039;

    // 0x140ed4f2e: mov qword ptr [rdi - 0x68], rcx
    *(uint8_t*)0x7fff001fef97 = t839;
    *(uint8_t*)0x7fff001fef96 = t840;
    *(uint8_t*)0x7fff001fef95 = t841;
    *(uint8_t*)0x7fff001fef94 = t842;
    *(uint8_t*)0x7fff001fef93 = t843;
    *(uint8_t*)0x7fff001fef92 = t844;
    *(uint8_t*)0x7fff001fef91 = t845;
    *(uint64_t*)0x7fff001fef90 = v10027;

    // 0x140ed4f36: mov qword ptr [rdi - 0x70], 0xeacc227
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0xe;
    *(uint8_t*)0x7fff001fef8a = 0xac;
    *(uint8_t*)0x7fff001fef89 = 0xc2;
    *(uint64_t*)0x7fff001fef88 = 0xeacc227;

    // 0x140ed4f3e: mov qword ptr [rax + 0x373f55], rcx
    *(uint64_t*)0x140377d18 = v10111;

    // 0x140ed4f4c: mov qword ptr [r12 + 0xa0], rdi
    *(uint64_t*)0x7fff001fedf0 = v10135;

    // 0x140ed4f54: mov qword ptr [r12 + 0x118], rdx
    *(uint64_t*)0x7fff001fee68 = v10098;

    // 0x140ed4f63: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001feee0 = v10165;

    // 0x14042d44e: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001feee0 = v10189;

    // 0x140080a05: push rbp
    *(uint64_t*)0x7fff001fed40 = v10187;

    // 0x140080a09: push rax
    *(uint64_t*)0x7fff001fed38 = v10189;

    // 0x140080a52: test dl, 0xfe
    *(bytes<0>*)<sym> = 0x0;

    // 0x140080a88: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0xf7;
    *(uint64_t*)0x7fff001fef18 = v10246;

    // 0x140080a95: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fed50 = v10285;

    // 0x140080a99: mov qword ptr [r12 + 0x28], r9
    *(uint64_t*)0x7fff001fed78 = v10312;

    // 0x140080a9e: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001fedd7 = t846;
    *(uint8_t*)0x7fff001fedd6 = t847;
    *(uint8_t*)0x7fff001fedd5 = t848;
    *(uint8_t*)0x7fff001fedd4 = t849;
    *(uint8_t*)0x7fff001fedd3 = t850;
    *(uint8_t*)0x7fff001fedd2 = t851;
    *(uint8_t*)0x7fff001fedd1 = t852;
    *(uint64_t*)0x7fff001fedd0 = v10291;

    // 0x140080aa6: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee38 = v10293;

    // 0x140080aae: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fee9f = t853;
    *(uint8_t*)0x7fff001fee9e = t854;
    *(uint8_t*)0x7fff001fee9d = t855;
    *(uint8_t*)0x7fff001fee9c = t856;
    *(uint8_t*)0x7fff001fee9b = t857;
    *(uint8_t*)0x7fff001fee9a = t858;
    *(uint8_t*)0x7fff001fee99 = t859;
    *(uint64_t*)0x7fff001fee98 = v10297;

    // 0x140080ac6: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001feebf = t860;
    *(uint8_t*)0x7fff001feebe = t861;
    *(uint8_t*)0x7fff001feebd = t862;
    *(uint8_t*)0x7fff001feebc = t863;
    *(uint8_t*)0x7fff001feebb = t864;
    *(uint8_t*)0x7fff001feeba = t865;
    *(uint8_t*)0x7fff001feeb9 = t866;
    *(uint64_t*)0x7fff001feeb8 = v10380;

    // 0x1403fe240: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x3f;
    *(uint8_t*)0x7fff001fef09 = 0xe2;
    *(uint64_t*)0x7fff001fef08 = 0x1403fe244;

    // 0x14042044d: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed40 = 0x140420452;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed48 = v10421;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fed70 = v10427;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fed8f = t867;
    *(uint8_t*)0x7fff001fed8e = t868;
    *(uint8_t*)0x7fff001fed8d = t869;
    *(uint8_t*)0x7fff001fed8c = t870;
    *(uint8_t*)0x7fff001fed8b = t871;
    *(uint8_t*)0x7fff001fed8a = t872;
    *(uint8_t*)0x7fff001fed89 = t873;
    *(uint64_t*)0x7fff001fed88 = v10431;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fed97 = t874;
    *(uint8_t*)0x7fff001fed96 = t875;
    *(uint8_t*)0x7fff001fed95 = t876;
    *(uint8_t*)0x7fff001fed94 = t877;
    *(uint8_t*)0x7fff001fed93 = t878;
    *(uint8_t*)0x7fff001fed92 = t879;
    *(uint8_t*)0x7fff001fed91 = t880;
    *(uint64_t*)0x7fff001fed90 = v10433;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fed98 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fedb8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fedcf = t881;
    *(uint8_t*)0x7fff001fedce = t882;
    *(uint8_t*)0x7fff001fedcd = t883;
    *(uint8_t*)0x7fff001fedcc = t884;
    *(uint8_t*)0x7fff001fedcb = t885;
    *(uint8_t*)0x7fff001fedca = t886;
    *(uint8_t*)0x7fff001fedc9 = t887;
    *(uint64_t*)0x7fff001fedc8 = v10441;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed38 = v10453;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fedd0 = v10707;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed38 = v10721;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fede8 = v10755;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fed38 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed30 = v10768;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed2f = t888;
    *(uint8_t*)0x7fff001fed2e = t889;
    *(uint8_t*)0x7fff001fed2d = t890;
    *(uint8_t*)0x7fff001fed2c = t891;
    *(uint8_t*)0x7fff001fed2b = t892;
    *(uint8_t*)0x7fff001fed2a = t893;
    *(uint8_t*)0x7fff001fed29 = t894;
    *(uint64_t*)0x7fff001fed28 = v10471;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee00 = v10830;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee08 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fee2f = t895;
    *(uint8_t*)0x7fff001fee2e = t896;
    *(uint8_t*)0x7fff001fee2d = t897;
    *(uint8_t*)0x7fff001fee2c = t898;
    *(uint8_t*)0x7fff001fee2b = t899;
    *(uint8_t*)0x7fff001fee2a = t900;
    *(uint8_t*)0x7fff001fee29 = t901;
    *(uint64_t*)0x7fff001fee28 = v10451;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee30 = v10846;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee3f = t902;
    *(uint8_t*)0x7fff001fee3e = t903;
    *(uint8_t*)0x7fff001fee3d = t904;
    *(uint8_t*)0x7fff001fee3c = t905;
    *(uint8_t*)0x7fff001fee3b = t906;
    *(uint8_t*)0x7fff001fee3a = t907;
    *(uint8_t*)0x7fff001fee39 = t908;
    *(uint64_t*)0x7fff001fee38 = v10455;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee47 = t909;
    *(uint8_t*)0x7fff001fee46 = t910;
    *(uint8_t*)0x7fff001fee45 = t911;
    *(uint8_t*)0x7fff001fee44 = t912;
    *(uint8_t*)0x7fff001fee43 = t913;
    *(uint8_t*)0x7fff001fee42 = t914;
    *(uint8_t*)0x7fff001fee41 = t915;
    *(uint64_t*)0x7fff001fee40 = v10457;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee48 = v10459;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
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

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xef;
    *(uint64_t*)0x7fff001fee60 = v10463;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v10465;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fee97 = t916;
    *(uint8_t*)0x7fff001fee96 = t917;
    *(uint8_t*)0x7fff001fee95 = t918;
    *(uint8_t*)0x7fff001fee94 = t919;
    *(uint8_t*)0x7fff001fee93 = t920;
    *(uint8_t*)0x7fff001fee92 = t921;
    *(uint8_t*)0x7fff001fee91 = t922;
    *(uint64_t*)0x7fff001fee90 = v10843;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001fee98 = v10473;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001feeb7 = t923;
    *(uint8_t*)0x7fff001feeb6 = t924;
    *(uint8_t*)0x7fff001feeb5 = t925;
    *(uint8_t*)0x7fff001feeb4 = t926;
    *(uint8_t*)0x7fff001feeb3 = t927;
    *(uint8_t*)0x7fff001feeb2 = t928;
    *(uint8_t*)0x7fff001feeb1 = t929;
    *(uint64_t*)0x7fff001feeb0 = v10477;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14189ddcd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001feee0 = v11146;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v11168;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0xb;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0xb0000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t930;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = v10605;
    *(uint8_t*)0x7fff001fecce = v10606;
    *(uint8_t*)0x7fff001feccd = v10607;
    *(uint8_t*)0x7fff001feccc = v10608;
    *(uint8_t*)0x7fff001feccb = v10609;
    *(uint8_t*)0x7fff001fecca = v10610;
    *(uint8_t*)0x7fff001fecc9 = v10611;
    *(uint8_t*)0x7fff001fecc7 = v10594;
    *(uint8_t*)0x7fff001fecc6 = v10595;
    *(uint8_t*)0x7fff001fecc5 = v10596;
    *(uint8_t*)0x7fff001fecc4 = v10597;
    *(uint8_t*)0x7fff001fecc3 = v10598;
    *(uint8_t*)0x7fff001fecc2 = v10599;
    *(uint8_t*)0x7fff001fecc1 = v10600;
    *(uint128_t*)0x7fff001fecc0 = v11353;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t931;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = v10711;
    *(uint8_t*)0x7fff001fed0e = v10712;
    *(uint8_t*)0x7fff001fed0d = v10713;
    *(uint8_t*)0x7fff001fed0c = v10714;
    *(uint8_t*)0x7fff001fed0b = v10715;
    *(uint8_t*)0x7fff001fed0a = v10716;
    *(uint8_t*)0x7fff001fed09 = v10717;
    *(uint8_t*)0x7fff001fed08 = v10718;
    *(uint8_t*)0x7fff001fed07 = v10673;
    *(uint8_t*)0x7fff001fed06 = v10674;
    *(uint8_t*)0x7fff001fed05 = v10675;
    *(uint8_t*)0x7fff001fed04 = v10676;
    *(uint8_t*)0x7fff001fed03 = v10677;
    *(uint8_t*)0x7fff001fed02 = v10678;
    *(uint8_t*)0x7fff001fed01 = v10679;
    *(uint128_t*)0x7fff001fed00 = v11506;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x7fff001fef08;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t932;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = v10901;
    *(uint8_t*)0x7fff001fed6e = v10902;
    *(uint8_t*)0x7fff001fed6d = v10903;
    *(uint8_t*)0x7fff001fed6c = v10904;
    *(uint8_t*)0x7fff001fed6b = v10905;
    *(uint8_t*)0x7fff001fed6a = v10906;
    *(uint8_t*)0x7fff001fed69 = v10907;
    *(uint8_t*)0x7fff001fed67 = v10890;
    *(uint8_t*)0x7fff001fed66 = v10891;
    *(uint8_t*)0x7fff001fed65 = v10892;
    *(uint8_t*)0x7fff001fed64 = v10893;
    *(uint8_t*)0x7fff001fed63 = v10894;
    *(uint8_t*)0x7fff001fed62 = v10895;
    *(uint8_t*)0x7fff001fed61 = v10896;
    *(uint128_t*)0x7fff001fed60 = v11735;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t933;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v10923;
    *(uint8_t*)0x7fff001fed7e = v10924;
    *(uint8_t*)0x7fff001fed7d = v10925;
    *(uint8_t*)0x7fff001fed7c = v10926;
    *(uint8_t*)0x7fff001fed7b = v10927;
    *(uint8_t*)0x7fff001fed7a = v10928;
    *(uint8_t*)0x7fff001fed79 = v10929;
    *(uint8_t*)0x7fff001fed77 = v10912;
    *(uint8_t*)0x7fff001fed76 = v10913;
    *(uint8_t*)0x7fff001fed75 = v10914;
    *(uint8_t*)0x7fff001fed74 = v10915;
    *(uint8_t*)0x7fff001fed73 = v10916;
    *(uint8_t*)0x7fff001fed72 = v10917;
    *(uint8_t*)0x7fff001fed71 = v10918;
    *(uint128_t*)0x7fff001fed70 = v11774;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x7fff001fef900000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t934;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v11024;
    *(uint8_t*)0x7fff001fedce = v11025;
    *(uint8_t*)0x7fff001fedcd = v11026;
    *(uint8_t*)0x7fff001fedcc = v11027;
    *(uint8_t*)0x7fff001fedcb = v11028;
    *(uint8_t*)0x7fff001fedca = v11029;
    *(uint8_t*)0x7fff001fedc9 = v11030;
    *(uint8_t*)0x7fff001fedc7 = v11005;
    *(uint8_t*)0x7fff001fedc6 = v11006;
    *(uint8_t*)0x7fff001fedc5 = v11007;
    *(uint8_t*)0x7fff001fedc4 = v11008;
    *(uint8_t*)0x7fff001fedc3 = v11009;
    *(uint8_t*)0x7fff001fedc2 = v11010;
    *(uint8_t*)0x7fff001fedc1 = v11011;
    *(uint128_t*)0x7fff001fedc0 = v11965;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t935;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v11065;
    *(uint8_t*)0x7fff001fedee = v11066;
    *(uint8_t*)0x7fff001feded = v11067;
    *(uint8_t*)0x7fff001fedec = v11068;
    *(uint8_t*)0x7fff001fedeb = v11069;
    *(uint8_t*)0x7fff001fedea = v11070;
    *(uint8_t*)0x7fff001fede9 = v11071;
    *(uint8_t*)0x7fff001fede7 = v11046;
    *(uint8_t*)0x7fff001fede6 = v11047;
    *(uint8_t*)0x7fff001fede5 = v11048;
    *(uint8_t*)0x7fff001fede4 = v11049;
    *(uint8_t*)0x7fff001fede3 = v11050;
    *(uint8_t*)0x7fff001fede2 = v11051;
    *(uint8_t*)0x7fff001fede1 = v11052;
    *(uint128_t*)0x7fff001fede0 = v12042;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d0f8aa: mov qword ptr [rcx - 8], r14
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xef;
    *(uint64_t*)0x7fff001fef00 = v12194;

    // 0x141d0f8ae: mov qword ptr [rcx - 0x10], rbx
    *(uint8_t*)0x7fff001feeff = t936;
    *(uint8_t*)0x7fff001feefe = t937;
    *(uint8_t*)0x7fff001feefd = t938;
    *(uint8_t*)0x7fff001feefc = t939;
    *(uint8_t*)0x7fff001feefb = t940;
    *(uint8_t*)0x7fff001feefa = t941;
    *(uint8_t*)0x7fff001feef9 = t942;
    *(uint64_t*)0x7fff001feef8 = v12192;

    // 0x141d0f8b2: mov qword ptr [rcx - 0x18], r9
    *(uint8_t*)0x7fff001feef7 = t943;
    *(uint8_t*)0x7fff001feef6 = t944;
    *(uint8_t*)0x7fff001feef5 = t945;
    *(uint8_t*)0x7fff001feef4 = t946;
    *(uint8_t*)0x7fff001feef3 = t947;
    *(uint8_t*)0x7fff001feef2 = t948;
    *(uint8_t*)0x7fff001feef1 = t949;
    *(uint64_t*)0x7fff001feef0 = v12182;

    // 0x141d0f8b6: mov qword ptr [rcx - 0x20], r11
    *(uint8_t*)0x7fff001feeef = t950;
    *(uint8_t*)0x7fff001feeee = t951;
    *(uint8_t*)0x7fff001feeed = t952;
    *(uint8_t*)0x7fff001feeec = t953;
    *(uint8_t*)0x7fff001feeeb = t954;
    *(uint8_t*)0x7fff001feeea = t955;
    *(uint8_t*)0x7fff001feee9 = t956;
    *(uint64_t*)0x7fff001feee8 = v12190;

    // 0x141d0f8ba: mov qword ptr [rcx - 0x28], r8
    *(uint8_t*)0x7fff001feee7 = t957;
    *(uint8_t*)0x7fff001feee6 = t958;
    *(uint8_t*)0x7fff001feee5 = t959;
    *(uint8_t*)0x7fff001feee4 = t960;
    *(uint8_t*)0x7fff001feee3 = t961;
    *(uint8_t*)0x7fff001feee2 = t962;
    *(uint8_t*)0x7fff001feee1 = t963;
    *(uint64_t*)0x7fff001feee0 = v12180;

    // 0x141d0f8be: mov qword ptr [rcx - 0x30], r10
    *(uint8_t*)0x7fff001feedf = t964;
    *(uint8_t*)0x7fff001feede = t965;
    *(uint8_t*)0x7fff001feedd = t966;
    *(uint8_t*)0x7fff001feedc = t967;
    *(uint8_t*)0x7fff001feedb = t968;
    *(uint8_t*)0x7fff001feeda = t969;
    *(uint8_t*)0x7fff001feed9 = t970;
    *(uint64_t*)0x7fff001feed8 = v12184;

    // 0x141d0f8c2: mov qword ptr [rcx - 0x38], r13
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v12198;

    // 0x141d0f8c6: mov qword ptr [rcx - 0x40], r15
    *(uint8_t*)0x7fff001feecf = t971;
    *(uint8_t*)0x7fff001feece = t972;
    *(uint8_t*)0x7fff001feecd = t973;
    *(uint8_t*)0x7fff001feecc = t974;
    *(uint8_t*)0x7fff001feecb = t975;
    *(uint8_t*)0x7fff001feeca = t976;
    *(uint8_t*)0x7fff001feec9 = t977;
    *(uint64_t*)0x7fff001feec8 = v12196;

    // 0x141d0f8ca: mov qword ptr [rcx - 0x68], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v12176;

    // 0x141d0f8ce: mov dword ptr [rcx - 0x60], edi
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint32_t*)0x7fff001feea8 = 0xb;

    // 0x141d0f8d5: mov qword ptr [rcx - 0x70], 0xeacde35
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0xe;
    *(uint8_t*)0x7fff001fee9a = 0xac;
    *(uint8_t*)0x7fff001fee99 = 0xde;
    *(uint64_t*)0x7fff001fee98 = 0xeacde35;

    // 0x141d0f8dd: mov qword ptr [rax + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v12308;

    // 0x141d0f8e4: mov dword ptr [rcx - 0x4c], 0x1000
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x10;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint32_t*)0x7fff001feebc = 0x1000;

    // 0x141d0f8ef: mov qword ptr [r12 + 0x40], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v12339;

    // 0x141d0f901: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001feccf = t978;
    *(uint8_t*)0x7fff001fecce = t979;
    *(uint8_t*)0x7fff001feccd = t980;
    *(uint8_t*)0x7fff001feccc = t981;
    *(uint8_t*)0x7fff001feccb = t982;
    *(uint8_t*)0x7fff001fecca = t983;
    *(uint8_t*)0x7fff001fecc9 = t984;
    *(uint64_t*)0x7fff001fecc8 = v12354;

    // 0x141d0f906: mov qword ptr [r12 + 0x80], 0
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = 0x0;

    // 0x141d0f919: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v12383;

    // 0x141d0f921: mov qword ptr [r12 + 0xe8], 0x1000
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x10;
    *(uint64_t*)0x7fff001fed68 = 0x1000;

    // 0x141d0f92d: mov qword ptr [r12 + 0xf0], 0x2000000
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x2;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = 0x2000000;

    // 0x141d0f946: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fed7f = t985;
    *(uint8_t*)0x7fff001fed7e = t986;
    *(uint8_t*)0x7fff001fed7d = t987;
    *(uint8_t*)0x7fff001fed7c = t988;
    *(uint8_t*)0x7fff001fed7b = t989;
    *(uint8_t*)0x7fff001fed7a = t990;
    *(uint8_t*)0x7fff001fed79 = t991;
    *(uint64_t*)0x7fff001fed78 = v12420;

    // 0x141d0f952: mov qword ptr [r12 + 0x118], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v12438;

    // 0x141d0f967: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001fedcf = t992;
    *(uint8_t*)0x7fff001fedce = t993;
    *(uint8_t*)0x7fff001fedcd = t994;
    *(uint8_t*)0x7fff001fedcc = t995;
    *(uint8_t*)0x7fff001fedcb = t996;
    *(uint8_t*)0x7fff001fedca = t997;
    *(uint8_t*)0x7fff001fedc9 = t998;
    *(uint64_t*)0x7fff001fedc8 = v12459;

    // 0x14130e989: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x1b;
    *(uint8_t*)0x7fff001fee49 = 0x8;
    *(uint64_t*)0x7fff001fee48 = v12495;

    // 0x14130e98d: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fec87 = t999;
    *(uint8_t*)0x7fff001fec86 = t1000;
    *(uint8_t*)0x7fff001fec85 = t1001;
    *(uint8_t*)0x7fff001fec84 = t1002;
    *(uint8_t*)0x7fff001fec83 = t1003;
    *(uint8_t*)0x7fff001fec82 = t1004;
    *(uint8_t*)0x7fff001fec81 = t1005;
    *(uint64_t*)0x7fff001fec80 = v12493;

    // 0x14130e991: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x10;
    *(uint64_t*)0x7fff001fede8 = v12491;

    // 0x14045d394: call 0x14038d3d8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x45;
    *(uint8_t*)0x7fff001fec79 = 0xd3;
    *(uint64_t*)0x7fff001fec78 = 0x14045d399;

    // 0x14045d3a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xd3;
    *(uint64_t*)0x7fff001fee38 = 0x14045d3a5;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v12573;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12605;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fee27 = t1006;
    *(uint8_t*)0x7fff001fee26 = t1007;
    *(uint8_t*)0x7fff001fee25 = t1008;
    *(uint8_t*)0x7fff001fee24 = t1009;
    *(uint8_t*)0x7fff001fee23 = t1010;
    *(uint8_t*)0x7fff001fee22 = t1011;
    *(uint8_t*)0x7fff001fee21 = t1012;
    *(uint64_t*)0x7fff001fee20 = v12603;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x1b;
    *(uint8_t*)0x7fff001fedf9 = 0x9;
    *(uint64_t*)0x7fff001fedf8 = 0x1401b090d;

    // 0x5671172bea581674: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1013;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1013;

    // 0x5671172bea581676: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1014;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1014;

    // 0x5671172bea581678: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1015;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1015;

    // 0x5671172bea58167a: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1016;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1016;

    // 0x5671172bea58167c: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1017;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1017;

    // 0x5671172bea58167e: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1018;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1018;

    // 0x5671172bea581680: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1019;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1019;

    // 0x5671172bea581682: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1020;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1020;

    // 0x5671172bea581684: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1021;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1021;

    // 0x5671172bea581686: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1022;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1022;

    // 0x5671172bea581688: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1023;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1023;

    // 0x5671172bea58168a: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1024;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1024;

    // 0x5671172bea58168c: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1025;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1025;

    // 0x5671172bea58168e: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1026;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1026;

    // 0x5671172bea581690: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1027;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1027;

    // 0x5671172bea581692: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1028;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1028;

    // 0x5671172bea581694: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1029;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1029;

    // 0x5671172bea581696: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1030;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1030;

    // 0x5671172bea581698: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1031;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1031;

    // 0x5671172bea58169a: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1032;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1032;

    // 0x5671172bea58169c: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1033;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1033;

    // 0x5671172bea58169e: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1034;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1034;

    // 0x5671172bea5816a0: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1035;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1035;

    // 0x5671172bea5816a2: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1036;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1036;

    // 0x5671172bea5816a4: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1037;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1037;

    // 0x5671172bea5816a6: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1038;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1038;

    // 0x5671172bea5816a8: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1039;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1039;

    // 0x5671172bea5816aa: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1040;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1040;

    // 0x5671172bea5816ac: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1041;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1041;

    // 0x5671172bea5816ae: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1042;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1042;

    // 0x5671172bea5816b0: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1043;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1043;

    // 0x5671172bea5816b2: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1044;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1044;

    // 0x5671172bea5816b4: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1045;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1045;

    // 0x5671172bea5816b6: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1046;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1046;

    // 0x5671172bea5816b8: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1047;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1047;

    // 0x5671172bea5816ba: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1048;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1048;

    // 0x5671172bea5816bc: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1049;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1049;

    // 0x5671172bea5816be: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1050;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1050;

    // 0x5671172bea5816c0: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1051;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1051;

    // 0x5671172bea5816c2: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1052;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1052;

    // 0x5671172bea5816c4: add byte ptr [rax], al
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1053;
    *(uint8_t*)0x38ff2d2cbbb4c4be = t1053;
```
