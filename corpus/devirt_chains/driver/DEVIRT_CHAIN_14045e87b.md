# Devirtualized pseudocode — chain driver_14045e87b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045e87b` |
| seed | `0x7d7adb1142551acc` |
| insns_emulated | `4000` |
| expected_insns | `1074` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x646302e3161e72a2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1024 |
| raw mem_writes | 6842 |
| stmts after lifting | 7866 |
| constant-only writes before fold | 6940 |
| constant-only writes after fold  | 6940 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 6352 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x646302e3161e5c42
   rcx = 0x0
   rdx = 0x7fff001ff060
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x646302e3161e72a4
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
  t156 = (v4312 * v4325)
  t157 = (v4327 + v2053)
  t158 = (v3229 | v3151)
  t159 = concat(extract<63:8>(v4331), ((v4364 == 1) ? 0x1 : 0x0))
  t160 = concat(extract<63:8>(v4331), (((v4364 == 1) ? 0x1 : 0x0) | 0x1))
  t161 = zext<?>(v4379)
  t162 = concat(extract<63:8>(v4380), ~(((extract<7:0>(v3628) & (((v3914 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620))))) ^ (((v3914 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620)))))))
  t163 = concat(extract<63:8>(v4380), (~(((extract<7:0>(v3628) & (((v3914 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620))))) ^ (((v3914 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620)))))) | (((v4364 == 1) ? 0x1 : 0x0) | 0x1)))
  t164 = concat(extract<63:8>(v4380), ((~(((extract<7:0>(v3628) & (((v3914 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620))))) ^ (((v3914 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620)))))) | (((v4364 == 1) ? 0x1 : 0x0) | 0x1)) & 0x25))
  t165 = zext<?>(v4399)
  t166 = zext<?>(v4402)
  t167 = (v4417 * v4410)
  t168 = (v4423 + v4419)
  t169 = (v4425 * v2059)
  t170 = concat(0xe9253228e58dca, ((v4364 == 0) ? 0x1 : 0x0))
  t171 = zext<?>(v6395)
  t172 = (v6461 ^ v6459)
  t173 = (v6463 * v6459)
  t174 = (v6474 >> 0x3c)
  t175 = (v6483 >> 0x20)
  t176 = (v6485 >> (zext<64>(extract<7:0>(v6476)) & 0x3f))
  t177 = (v6492 ^ v6470)
  t178 = (v6499 * v6459)
  t179 = (v6506 ^ v4016)
  t180 = (v6532 - v6354)
  t181 = (v6566 + v6558)
  t182 = (v6681 * v6683)
  t183 = (v6683 - v6673)
  t184 = (v6703 - v6673)
  t185 = (v6685 - v6673)
  t186 = (v6723 - v6673)
  t187 = (v6844 * v6846)
  t188 = (v6896 * v6890)
  t189 = (v6903 + v6848)
  t190 = (v6890 * v6842)
  t191 = (v6915 + v4331)
  t192 = (v7012 * v7014)
  t193 = (v7046 * v7044)
  t194 = (v7048 + v7016)
  t195 = (v7040 * v7010)
  t196 = (v7064 * v7014)
  t197 = (v7070 + v7066)
  t198 = (v7072 + v7060)
  t199 = (v7110 * v7014)
  t200 = (v7116 + v7112)
  t201 = (v7126 * v7044)
  t202 = (v7118 + v7102)
  t203 = (v7128 + v7102)
  t204 = (v7252 * v7254)
  t205 = (v7272 - v7268)
  t206 = (v7260 - v7268)
  t207 = (v7665 - v7667)
  t208 = (v7704 - v7702)
  t209 = (v7799 * v7801)
  t210 = (v7801 - v7791)
  t211 = (v7803 - v7821)
  t212 = (v8041 + v6510)
  t213 = (v8065 + v8057)
  t214 = extract<63:56>(v2048)
  t215 = extract<55:48>(v2048)
  t216 = extract<47:40>(v2048)
  t217 = extract<39:32>(v2048)
  t218 = extract<31:24>(v2048)
  t219 = extract<23:16>(v2048)
  t220 = extract<15:8>(v2048)
  t221 = extract<63:56>(v2050)
  t222 = extract<55:48>(v2050)
  t223 = extract<47:40>(v2050)
  t224 = extract<39:32>(v2050)
  t225 = extract<31:24>(v2050)
  t226 = extract<23:16>(v2050)
  t227 = extract<15:8>(v2050)
  t228 = extract<63:56>(v2054)
  t229 = extract<55:48>(v2054)
  t230 = extract<47:40>(v2054)
  t231 = extract<39:32>(v2054)
  t232 = extract<31:24>(v2054)
  t233 = extract<23:16>(v2054)
  t234 = extract<15:8>(v2054)
  t235 = extract<63:56>(v2058)
  t236 = extract<55:48>(v2058)
  t237 = extract<47:40>(v2058)
  t238 = extract<39:32>(v2058)
  t239 = extract<31:24>(v2058)
  t240 = extract<23:16>(v2058)
  t241 = extract<15:8>(v2058)
  t242 = extract<63:56>(v2056)
  t243 = extract<55:48>(v2056)
  t244 = extract<47:40>(v2056)
  t245 = extract<39:32>(v2056)
  t246 = extract<31:24>(v2056)
  t247 = extract<23:16>(v2056)
  t248 = extract<15:8>(v2056)
  t249 = extract<63:56>(v2051)
  t250 = extract<55:48>(v2051)
  t251 = extract<47:40>(v2051)
  t252 = extract<39:32>(v2051)
  t253 = extract<31:24>(v2051)
  t254 = extract<23:16>(v2051)
  t255 = extract<15:8>(v2051)
  t256 = extract<63:56>(v2053)
  t257 = extract<55:48>(v2053)
  t258 = extract<47:40>(v2053)
  t259 = extract<39:32>(v2053)
  t260 = extract<31:24>(v2053)
  t261 = extract<23:16>(v2053)
  t262 = extract<15:8>(v2053)
  t263 = extract<63:56>(v2055)
  t264 = extract<55:48>(v2055)
  t265 = extract<47:40>(v2055)
  t266 = extract<39:32>(v2055)
  t267 = extract<31:24>(v2055)
  t268 = extract<23:16>(v2055)
  t269 = extract<15:8>(v2055)
  t270 = extract<63:56>(v2057)
  t271 = extract<55:48>(v2057)
  t272 = extract<47:40>(v2057)
  t273 = extract<39:32>(v2057)
  t274 = extract<31:24>(v2057)
  t275 = extract<23:16>(v2057)
  t276 = extract<15:8>(v2057)
  t277 = extract<63:56>(v2403)
  t278 = extract<55:48>(v2403)
  t279 = extract<47:40>(v2403)
  t280 = extract<39:32>(v2403)
  t281 = extract<31:24>(v2403)
  t282 = extract<23:16>(v2403)
  t283 = extract<15:8>(v2403)
  t284 = extract<63:56>(v2059)
  t285 = extract<55:48>(v2059)
  t286 = extract<47:40>(v2059)
  t287 = extract<39:32>(v2059)
  t288 = extract<31:24>(v2059)
  t289 = extract<23:16>(v2059)
  t290 = extract<15:8>(v2059)
  t291 = extract<63:56>(v2049)
  t292 = extract<55:48>(v2049)
  t293 = extract<47:40>(v2049)
  t294 = extract<39:32>(v2049)
  t295 = extract<31:24>(v2049)
  t296 = extract<23:16>(v2049)
  t297 = extract<15:8>(v2049)
  t298 = extract<63:56>(v2957)
  t299 = extract<55:48>(v2957)
  t300 = extract<47:40>(v2957)
  t301 = extract<39:32>(v2957)
  t302 = extract<31:24>(v2957)
  t303 = extract<23:16>(v2957)
  t304 = extract<15:8>(v2957)
  t305 = extract<63:56>(v3151)
  t306 = extract<55:48>(v3151)
  t307 = extract<47:40>(v3151)
  t308 = extract<39:32>(v3151)
  t309 = extract<31:24>(v3151)
  t310 = extract<23:16>(v3151)
  t311 = extract<15:8>(v3151)
  t312 = extract<63:56>(v3270)
  t313 = extract<55:48>(v3270)
  t314 = extract<47:40>(v3270)
  t315 = extract<39:32>(v3270)
  t316 = extract<31:24>(v3270)
  t317 = extract<23:16>(v3270)
  t318 = extract<15:8>(v3270)
  t319 = extract<63:56>(v3285)
  t320 = extract<55:48>(v3285)
  t321 = extract<47:40>(v3285)
  t322 = extract<39:32>(v3285)
  t323 = extract<31:24>(v3285)
  t324 = extract<23:16>(v3285)
  t325 = extract<15:8>(v3285)
  t326 = extract<31:0>(v3302)
  t327 = (v3311 & 0x7ffffff)
  t328 = extract<31:0>(v3257)
  t329 = (v3322 & 0x7ffffff)
  t330 = (extract<31:0>(v3257) + extract<31:0>(v3285))
  t331 = extract<31:0>(v3285)
  t332 = (v3353 >> 0x1b)
  t333 = (v3333 & 0x7ffffff)
  t334 = (v3325 - v3364)
  t335 = (v3356 + extract<31:0>(v3389))
  t336 = (extract<31:0>(v3302) + v3391)
  t337 = (v3400 & 0x7ffffff)
  t338 = (v3314 - v3411)
  t339 = (extract<31:0>(v3450) & extract<31:0>(v3389))
  t340 = (v3452 | extract<31:0>(v3434))
  t341 = (v3460 + extract<31:0>(v3263))
  t342 = extract<31:0>((v3491 + v3401))
  t343 = (v3493 & 0x7ffffff)
  t344 = (extract<31:0>(v3519) & extract<31:0>(v3491))
  t345 = (v3521 | extract<31:0>(v3517))
  t346 = extract<31:0>((v3530 + v3469))
  t347 = (v3578 - 0x1)
  t348 = (v3581 >> 0x9)
  t349 = (v3612 & 0x1)
  t350 = extract<31:0>(v3628)
  t351 = extract<63:56>(v3255)
  t352 = extract<55:48>(v3255)
  t353 = extract<47:40>(v3255)
  t354 = extract<39:32>(v3255)
  t355 = extract<31:24>(v3255)
  t356 = extract<23:16>(v3255)
  t357 = extract<15:8>(v3255)
  t358 = extract<63:56>(v4016)
  t359 = extract<55:48>(v4016)
  t360 = extract<47:40>(v4016)
  t361 = extract<39:32>(v4016)
  t362 = extract<31:24>(v4016)
  t363 = extract<23:16>(v4016)
  t364 = extract<15:8>(v4016)
  t365 = extract<63:56>(v3628)
  t366 = extract<55:48>(v3628)
  t367 = extract<47:40>(v3628)
  t368 = extract<39:32>(v3628)
  t369 = extract<31:24>(v3628)
  t370 = extract<23:16>(v3628)
  t371 = extract<15:8>(v3628)
  t372 = extract<63:56>(v4312)
  t373 = extract<55:48>(v4312)
  t374 = extract<47:40>(v4312)
  t375 = extract<39:32>(v4312)
  t376 = extract<31:24>(v4312)
  t377 = extract<23:16>(v4312)
  t378 = extract<15:8>(v4312)
  t379 = extract<63:56>(v4331)
  t380 = extract<55:48>(v4331)
  t381 = extract<47:40>(v4331)
  t382 = extract<39:32>(v4331)
  t383 = extract<31:24>(v4331)
  t384 = extract<23:16>(v4331)
  t385 = extract<15:8>(v4331)
  t386 = extract<31:0>(v4220)
  t387 = ((~(((extract<7:0>(v3628) & (((v3914 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620))))) ^ (((v3914 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3628) & extract<7:0>(v3620)) ^ extract<7:0>(v3620)))))) | (((v4364 == 1) ? 0x1 : 0x0) | 0x1)) & 0x25)
  t388 = zext<?>(v4398)
  t389 = (v4399 & 0x1)
  t390 = extract<63:56>(v4433)
  t391 = extract<55:48>(v4433)
  t392 = extract<47:40>(v4433)
  t393 = extract<39:32>(v4433)
  t394 = extract<31:24>(v4433)
  t395 = extract<23:16>(v4433)
  t396 = extract<15:8>(v4433)
  t397 = extract<63:56>(v4474)
  t398 = extract<55:48>(v4474)
  t399 = extract<47:40>(v4474)
  t400 = extract<39:32>(v4474)
  t401 = extract<31:24>(v4474)
  t402 = extract<23:16>(v4474)
  t403 = extract<15:8>(v4474)
  t404 = extract<63:56>(v4489)
  t405 = extract<55:48>(v4489)
  t406 = extract<47:40>(v4489)
  t407 = extract<39:32>(v4489)
  t408 = extract<31:24>(v4489)
  t409 = extract<23:16>(v4489)
  t410 = extract<15:8>(v4489)
  t411 = extract<63:56>(v4504)
  t412 = extract<55:48>(v4504)
  t413 = extract<47:40>(v4504)
  t414 = extract<39:32>(v4504)
  t415 = extract<31:24>(v4504)
  t416 = extract<23:16>(v4504)
  t417 = extract<15:8>(v4504)
  t418 = extract<63:56>(v4517)
  t419 = extract<55:48>(v4517)
  t420 = extract<47:40>(v4517)
  t421 = extract<39:32>(v4517)
  t422 = extract<31:24>(v4517)
  t423 = extract<23:16>(v4517)
  t424 = extract<15:8>(v4517)
  t425 = zext<?>(v4230)
  t426 = extract<63:56>(v6510)
  t427 = extract<55:48>(v6510)
  t428 = extract<47:40>(v6510)
  t429 = extract<39:32>(v6510)
  t430 = extract<31:24>(v6510)
  t431 = extract<23:16>(v6510)
  t432 = extract<15:8>(v6510)
  t433 = extract<63:56>(v7174)
  t434 = extract<55:48>(v7174)
  t435 = extract<47:40>(v7174)
  t436 = extract<39:32>(v7174)
  t437 = extract<31:24>(v7174)
  t438 = extract<23:16>(v7174)
  t439 = extract<15:8>(v7174)
  t440 = extract<63:56>(v6834)
  t441 = extract<55:48>(v6834)
  t442 = extract<47:40>(v6834)
  t443 = extract<39:32>(v6834)
  t444 = extract<31:24>(v6834)
  t445 = extract<23:16>(v6834)
  t446 = extract<15:8>(v6834)
  t447 = extract<63:56>(v6931)
  t448 = extract<55:48>(v6931)
  t449 = extract<47:40>(v6931)
  t450 = extract<39:32>(v6931)
  t451 = extract<31:24>(v6931)
  t452 = extract<23:16>(v6931)
  t453 = extract<15:8>(v6931)
  t454 = extract<63:56>(v7006)
  t455 = extract<55:48>(v7006)
  t456 = extract<47:40>(v7006)
  t457 = extract<39:32>(v7006)
  t458 = extract<31:24>(v7006)
  t459 = extract<23:16>(v7006)
  t460 = extract<15:8>(v7006)
  t461 = extract<63:56>(v7592)
  t462 = extract<55:48>(v7592)
  t463 = extract<47:40>(v7592)
  t464 = extract<39:32>(v7592)
  t465 = extract<31:24>(v7592)
  t466 = extract<23:16>(v7592)
  t467 = extract<15:8>(v7592)
  t468 = extract<63:56>(v7322)
  t469 = extract<55:48>(v7322)
  t470 = extract<47:40>(v7322)
  t471 = extract<39:32>(v7322)
  t472 = extract<31:24>(v7322)
  t473 = extract<23:16>(v7322)
  t474 = extract<15:8>(v7322)
  t475 = extract<63:56>(v7683)
  t476 = extract<55:48>(v7683)
  t477 = extract<47:40>(v7683)
  t478 = extract<39:32>(v7683)
  t479 = extract<31:24>(v7683)
  t480 = extract<23:16>(v7683)
  t481 = extract<15:8>(v7683)
  t482 = extract<63:56>(v7718)
  t483 = extract<55:48>(v7718)
  t484 = extract<47:40>(v7718)
  t485 = extract<39:32>(v7718)
  t486 = extract<31:24>(v7718)
  t487 = extract<23:16>(v7718)
  t488 = extract<15:8>(v7718)
  t489 = extract<63:56>(v7737)
  t490 = extract<55:48>(v7737)
  t491 = extract<47:40>(v7737)
  t492 = extract<39:32>(v7737)
  t493 = extract<31:24>(v7737)
  t494 = extract<23:16>(v7737)
  t495 = extract<15:8>(v7737)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140066868: mov rax, qword ptr [r12]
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

    // 0x142594098: or rcx, rdx
    rcx = v4277;

    // 0x14259409b: mov rsi, rcx
    rsi = v4290;

    // 0x1425940a2: mov r8, qword ptr [rbp - 0x70]
    r8 = v2673;

    // 0x1425940a6: mov rcx, qword ptr [r8 + 0x30]
    rcx = v2050;

    // 0x1425940bb: imul rcx, rdx
    rcx = t156;

    // 0x1425940bf: add rcx, qword ptr [r8 + 0xf8]
    rcx = t157;

    // 0x1425940d2: or r14, qword ptr [rbp - 0x30]
    r14 = t158;

    // 0x1425940da: sete cl
    rcx = t159;

    // 0x1425940dd: or cl, dl
    rcx = t160;

    // 0x1425940df: mov edx, edi
    rdx = t161;

    // 0x1425940e1: not dl
    rdx = t162;

    // 0x1425940e3: or dl, cl
    rdx = t163;

    // 0x1425940e5: and dl, al
    rdx = t164;

    // 0x1425940e7: movzx eax, dl
    rax = t165;

    // 0x1425940ea: and eax, 1
    rax = t166;

    // 0x1425940ed: or rax, rsi
    rax = v4403;

    // 0x1425940fa: imul rcx, rax
    rcx = t167;

    // 0x142594108: add rax, rcx
    rax = t168;

    // 0x14259410b: imul rax, qword ptr [r8 + 0x158]
    rax = t169;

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
    rax = v4564;

    // 0x1425941c1: mov rcx, rdx
    rcx = v4487;

    // 0x1425941c4: mov rsi, rdx
    rsi = v4487;

    // 0x142594213: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2850;

    // 0x142594234: mov rdx, rsi
    rdx = v4621;

    // 0x142594237: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2835;

    // 0x142594241: mov r14, qword ptr [rbp - 8]
    r14 = v2820;

    // 0x142594245: imul rax, r14
    rax = v4723;

    // 0x142594266: add r15, rcx
    r15 = v4800;

    // 0x142594293: imul rdi, r14
    rdi = v4848;

    // 0x1425942e1: sub rcx, rax
    rcx = v4948;

    // 0x1425942f4: add rdi, rax
    rdi = v4974;

    // 0x1425942fb: add rdi, rdx
    rdi = v4982;

    // 0x142594325: mov rax, rbx
    rax = v4502;

    // 0x142594349: add rax, r8
    rax = v5076;

    // 0x14259434c: add rax, rsi
    rax = v5062;

    // 0x142594388: mov r8, rax
    r8 = v5099;

    // 0x142594399: mov r14, rax
    r14 = v5099;

    // 0x1425943d2: mov rsi, rax
    rsi = v5099;

    // 0x14259440a: mov rax, qword ptr [rax + r15]
    rax = v4668;

    // 0x142594436: mov rax, qword ptr [rbp - 0x50]
    rax = v2835;

    // 0x14259443d: mov rcx, r9
    rcx = v5437;

    // 0x142594460: mov r12, qword ptr [rbp - 8]
    r12 = v2820;

    // 0x142594464: imul rdx, r12
    rdx = v5466;

    // 0x14259448c: add rax, rsi
    rax = v5529;

    // 0x1425944a7: mov r8, qword ptr [rbp - 0x60]
    r8 = v4461;

    // 0x1425944ab: mov rdx, r8
    rdx = v5560;

    // 0x1425944b5: mov rcx, rdx
    rcx = v5571;

    // 0x1425944bc: mov rdi, rdx
    rdi = v5571;

    // 0x1425944d3: mov rsi, r8
    rsi = v5560;

    // 0x1425944d6: mov rbx, r8
    rbx = v5560;

    // 0x1425944e0: mov rcx, rsi
    rcx = v5620;

    // 0x1425944e7: mov r8, rsi
    r8 = v5620;

    // 0x1425944fc: mov r10, r8
    r10 = v5660;

    // 0x142594509: mov rdx, rbx
    rdx = v5611;

    // 0x142594513: mov rcx, rdx
    rcx = v5677;

    // 0x14259451a: mov rsi, rdx
    rsi = v5677;

    // 0x142594545: mov rsi, rbx
    rsi = v5611;

    // 0x14259454f: mov rcx, rsi
    rcx = v5744;

    // 0x142594556: mov r8, rsi
    r8 = v5744;

    // 0x1425945a0: mov r8, rbx
    r8 = v5611;

    // 0x1425945aa: mov rcx, r8
    rcx = v5855;

    // 0x1425945b1: mov r10, r8
    r10 = v5855;

    // 0x1425945dc: mov r14, rcx
    r14 = v5916;

    // 0x1425945ed: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4502;

    // 0x1425945f1: mov rdx, rbx
    rdx = v5938;

    // 0x1425945f4: xor rdx, rax
    rdx = v5936;

    // 0x1425945fb: mov rcx, rdx
    rcx = v5949;

    // 0x142594602: mov rdi, rdx
    rdi = v5949;

    // 0x142594619: mov r10, rbx
    r10 = v5938;

    // 0x14259461c: xor r10, r8
    r10 = v5985;

    // 0x142594623: mov rcx, r10
    rcx = v5996;

    // 0x14259462a: mov rdx, r10
    rdx = v5996;

    // 0x14259464c: mov r8, rbx
    r8 = v5938;

    // 0x14259464f: mov r15, rbx
    r15 = v5938;

    // 0x142594652: xor r8, rax
    r8 = v6047;

    // 0x142594659: mov rcx, r8
    rcx = v6060;

    // 0x142594660: mov r10, r8
    r10 = v6060;

    // 0x142594692: mov r13, r11
    r13 = v2792;

    // 0x142594698: mov r11, r12
    r11 = v5491;

    // 0x1425946a8: sub rbx, rsi
    rbx = v6142;

    // 0x1425946ab: imul rbx, rdx
    rbx = v6144;

    // 0x1425946af: mov r14, rdx
    r14 = v6135;

    // 0x1425946c2: mov r8, r15
    r8 = v6051;

    // 0x1425946c5: mov r12, r15
    r12 = v6051;

    // 0x1425946c8: xor r8, rdx
    r8 = v6167;

    // 0x1425946cf: mov rcx, r8
    rcx = v6180;

    // 0x1425946d6: mov r10, r8
    r10 = v6180;

    // 0x1425946e7: mov rcx, r11
    rcx = v6133;

    // 0x142594701: mov r15, rdx
    r15 = v6253;

    // 0x142594711: mov r8, r12
    r8 = v6171;

    // 0x142594714: xor r8, rdx
    r8 = v6259;

    // 0x14259471b: mov rcx, r8
    rcx = v6270;

    // 0x142594722: mov r10, r8
    r10 = v6270;

    // 0x142594739: add rbx, rsi
    rbx = v6152;

    // 0x142594750: add rsi, rbx
    rsi = v6324;

    // 0x142594753: mov r11, r13
    r11 = v6129;

    // 0x142594760: mov rax, qword ptr [rbp - 0xa0]
    rax = v4877;

    // 0x142594769: mov dl, byte ptr [rbp - 0x18]
    rdx = t170;

    // 0x14259476e: movzx eax, byte ptr [rbp - 0xa8]
    rax = t171;

    // 0x142594790: mov r13, rcx
    r13 = v6417;

    // 0x142594793: lea rcx, [rsi + rax]
    rcx = v6354;

    // 0x1425947a8: add rcx, rdi
    rcx = v6425;

    // 0x1425947c2: mov r10, qword ptr [rbp - 0x40]
    r10 = v3255;

    // 0x1425947c6: xor r10, r8
    r10 = t172;

    // 0x1425947c9: imul r10, r8
    r10 = t173;

    // 0x1425947cd: mov rcx, r10
    rcx = v6470;

    // 0x1425947d0: shr rcx, 0x3c
    rcx = t174;

    // 0x1425947d4: mov rbx, r10
    rbx = v6470;

    // 0x1425947d7: shr rbx, 0x20
    rbx = t175;

    // 0x1425947db: shr rbx, cl
    rbx = t176;

    // 0x1425947de: xor rbx, r10
    rbx = t177;

    // 0x1425947e1: imul rbx, r8
    rbx = t178;

    // 0x1425947e5: xor rbx, qword ptr [rbp - 0x48]
    rbx = t179;

    // 0x1425947f2: mov rcx, rbx
    rcx = v6510;

    // 0x1425947f5: sub rcx, rsi
    rcx = t180;

    // 0x1425947f8: sub rcx, rax
    rcx = v6534;

    // 0x1425947fb: sub rcx, rdi
    rcx = v6542;

    // 0x1425947fe: sub rcx, rdx
    rcx = v6550;

    // 0x14259480b: add r8, rcx
    r8 = t181;

    // 0x142594812: add rsi, rax
    rsi = v6576;

    // 0x142594815: add rsi, rdi
    rsi = v6584;

    // 0x142594818: add rsi, rdx
    rsi = v6592;

    // 0x142594833: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4532;

    // 0x14259483a: add rax, r8
    rax = v6610;

    // 0x142594841: mov rax, qword ptr [rbp - 0x88]
    rax = v2957;

    // 0x142594848: sub rax, rdx
    rax = v6659;

    // 0x14259484b: imul rax, r14
    rax = v6661;

    // 0x14259484f: add rax, rdx
    rax = v6669;

    // 0x14259485c: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3270;

    // 0x142594863: imul rcx, rdx
    rcx = t182;

    // 0x142594867: sub rdx, rax
    rdx = t183;

    // 0x14259486a: mov r10, r15
    r10 = v6299;

    // 0x142594871: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3285;

    // 0x142594878: sub rsi, rax
    rsi = t184;

    // 0x14259487b: sub rcx, rax
    rcx = t185;

    // 0x14259487e: mov r8, qword ptr [rbp - 0x10]
    r8 = v4564;

    // 0x142594882: mov rdi, r8
    rdi = v6721;

    // 0x142594885: sub rdi, rax
    rdi = t186;

    // 0x142594888: add rax, rdx
    rax = v6673;

    // 0x14259488b: sub rsi, rdx
    rsi = v6705;

    // 0x14259488e: sub rcx, rdx
    rcx = v6713;

    // 0x142594891: sub rdi, rdx
    rdi = v6725;

    // 0x142594894: mov rdx, rsi
    rdx = v6741;

    // 0x142594897: mov r15, r13
    r15 = v6423;

    // 0x1425948a2: add rax, rdx
    rax = v6733;

    // 0x1425948a5: sub rcx, rdx
    rcx = v6749;

    // 0x1425948a8: sub rdi, rdx
    rdi = v6757;

    // 0x1425948af: add rax, rcx
    rax = v6784;

    // 0x1425948b2: sub rdi, rcx
    rdi = v6800;

    // 0x1425948b5: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4290;

    // 0x1425948bd: add rdi, rax
    rdi = v6812;

    // 0x1425948ce: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4312;

    // 0x1425948d5: imul rcx, rdx
    rcx = t187;

    // 0x1425948d9: or r15, r14
    r15 = v6156;

    // 0x1425948dc: mov r13, r14
    r13 = v6156;

    // 0x1425948df: or r15, r10
    r15 = v6852;

    // 0x1425948e2: mov r11, r10
    r11 = v6697;

    // 0x1425948e9: mov rbx, r12
    rbx = v6400;

    // 0x1425948ec: or rbx, r15
    rbx = v6861;

    // 0x1425948ef: imul rbx, rdx
    rbx = v6846;

    // 0x142594900: imul rdx, rbx
    rdx = t188;

    // 0x142594904: add rdx, rcx
    rdx = t189;

    // 0x142594907: imul rbx, rax
    rbx = t190;

    // 0x14259490b: add rbx, qword ptr [rbp - 0xd0]
    rbx = t191;

    // 0x142594916: add rbx, rdx
    rbx = v6907;

    // 0x142594919: mov rax, r8
    rax = v6721;

    // 0x14259491c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4461;

    // 0x142594927: add rax, rdx
    rax = v6941;

    // 0x14259492e: mov rax, rsi
    rax = v6828;

    // 0x142594931: or rax, r15
    rax = v6861;

    // 0x142594934: or rax, r12
    rax = v6976;

    // 0x142594941: imul rcx, rax
    rcx = v6990;

    // 0x142594952: imul r14, qword ptr [rbp - 0xc0]
    r14 = v4474;

    // 0x142594968: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3255;

    // 0x14259496c: imul rdx, rsi
    rdx = t192;

    // 0x142594970: mov rcx, r11
    rcx = v6868;

    // 0x142594973: or rcx, r13
    rcx = v6859;

    // 0x14259497d: imul rcx, rsi
    rcx = v7014;

    // 0x14259498b: mov rax, rcx
    rax = v7040;

    // 0x14259498e: imul rax, r8
    rax = t193;

    // 0x142594992: add rax, rdx
    rax = t194;

    // 0x142594995: imul rcx, r10
    rcx = t195;

    // 0x1425949a3: imul rdx, rsi
    rdx = t196;

    // 0x1425949b1: add r10, rdx
    r10 = t197;

    // 0x1425949b4: add r10, rcx
    r10 = t198;

    // 0x1425949b7: mov r11, qword ptr [rbp - 0x18]
    r11 = v6423;

    // 0x1425949bf: add rax, r10
    rax = v7052;

    // 0x1425949c2: sub rcx, r10
    rcx = v7060;

    // 0x1425949cf: imul rdx, rsi
    rdx = t199;

    // 0x1425949dd: add r10, rdx
    r10 = t200;

    // 0x1425949e0: mov rdx, rsi
    rdx = v7014;

    // 0x1425949e3: imul rdx, r8
    rdx = t201;

    // 0x1425949e7: add r10, rcx
    r10 = t202;

    // 0x1425949ea: add rdx, rcx
    rdx = t203;

    // 0x1425949f1: add rax, r10
    rax = v7094;

    // 0x1425949f4: sub rdx, r10
    rdx = v7140;

    // 0x1425949f7: mov r10, qword ptr [rbp - 0x38]
    r10 = v4290;

    // 0x1425949ff: add rdx, rax
    rdx = v7152;

    // 0x142594a10: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4532;

    // 0x142594a2f: or rax, rcx
    rax = v7238;

    // 0x142594a3c: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4489;

    // 0x142594a43: imul rdx, rsi
    rdx = t204;

    // 0x142594a47: sub rsi, rax
    rsi = v7254;

    // 0x142594a4a: imul r15, rsi
    r15 = v7260;

    // 0x142594a4e: sub rdx, rax
    rdx = v7256;

    // 0x142594a51: sub rdx, r15
    rdx = t205;

    // 0x142594a54: sub rsi, r15
    rsi = t206;

    // 0x142594a57: lea r8, [r15 + rax]
    r8 = v7268;

    // 0x142594a5f: add r8, rdx
    r8 = v7296;

    // 0x142594a62: sub rsi, rdx
    rsi = v7288;

    // 0x142594a69: add rsi, r8
    rsi = v7302;

    // 0x142594a6c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4502;

    // 0x142594a70: sub rcx, rax
    rcx = v7330;

    // 0x142594a73: mov rdx, rcx
    rdx = v7332;

    // 0x142594a7b: add rax, rdx
    rax = v7342;

    // 0x142594a7e: sub rcx, rdx
    rcx = v7332;

    // 0x142594a81: sub r9, rax
    r9 = v5437;

    // 0x142594a84: imul r9, r13
    r9 = v7362;

    // 0x142594a88: add rax, r9
    rax = v7370;

    // 0x142594a8e: mov r8, r11
    r8 = v7088;

    // 0x142594a91: or r8, qword ptr [rbp - 0x20]
    r8 = v6697;

    // 0x142594a95: or r8, r10
    r8 = v7168;

    // 0x142594a98: or r8, r12
    r8 = v6400;

    // 0x142594a9f: add r8, rax
    r8 = v7374;

    // 0x142594aac: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5384;

    // 0x142594ab3: mov rax, r9
    rax = v7427;

    // 0x142594ac0: mov rdx, r15
    rdx = v7446;

    // 0x142594ad6: mov rcx, r9
    rcx = v7427;

    // 0x142594add: mov r10, r9
    r10 = v7427;

    // 0x142594af9: mov r13, qword ptr [rbp - 0x70]
    r13 = v2673;

    // 0x142594afd: mov r10, qword ptr [rbp - 8]
    r10 = v6640;

    // 0x142594b0d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6955;

    // 0x142594b19: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7174;

    // 0x142594b44: mov rax, rcx
    rax = v7658;

    // 0x142594b47: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4504;

    // 0x142594b4e: sub rax, rdx
    rax = t207;

    // 0x142594b51: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4290;

    // 0x142594b59: add rax, rdx
    rax = v7667;

    // 0x142594b63: mov rax, qword ptr [rbp - 0x88]
    rax = v2957;

    // 0x142594b6a: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4668;

    // 0x142594b71: sub rdx, rax
    rdx = t208;

    // 0x142594b78: add rdx, rax
    rdx = v7702;

    // 0x142594b82: mov rax, qword ptr [rbp - 0xf8]
    rax = v4433;

    // 0x142594bb8: mov r11, qword ptr [rbp - 0x90]
    r11 = v6859;

    // 0x142594bbf: imul rdi, r11
    rdi = v7777;

    // 0x142594bd0: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4517;

    // 0x142594bd7: imul rsi, rdx
    rsi = t209;

    // 0x142594bdb: sub rdx, rdi
    rdx = t210;

    // 0x142594bde: mov r8, qword ptr [rbp - 0x20]
    r8 = v6697;

    // 0x142594be6: add rdx, rdi
    rdx = v7791;

    // 0x142594bf3: mov rax, qword ptr [rbp - 0xb0]
    rax = v5800;

    // 0x142594bfd: mov r14, qword ptr [rbp - 0x18]
    r14 = v6423;

    // 0x142594c05: add r9, rax
    r9 = v7831;

    // 0x142594c12: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5916;

    // 0x142594c24: add rdi, r10
    rdi = v7863;

    // 0x142594c27: imul rdi, r11
    rdi = v7865;

    // 0x142594c50: sub r10, r11
    r10 = v7877;

    // 0x142594c60: mov rax, r14
    rax = v7841;

    // 0x142594c67: sub r10, r8
    r10 = v7913;

    // 0x142594c7b: or r12, rax
    r12 = v7931;

    // 0x142594c7e: sub rsi, rdx
    rsi = t211;

    // 0x142594c88: sub rcx, r12
    rcx = v7978;

    // 0x142594c90: add r12, rdx
    r12 = v7821;

    // 0x142594c93: add r12, rcx
    r12 = v7998;

    // 0x142594cab: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2835;

    // 0x142594caf: add rax, rcx
    rax = v8031;

    // 0x142594cb5: add rcx, qword ptr [rbp - 0x48]
    rcx = t212;

    // 0x142594cb9: sub rcx, r15
    rcx = v8049;

    // 0x142594cc6: add rdx, rcx
    rdx = t213;

    // 0x142594ccd: add r9, r15
    r9 = v8075;

    // 0x142594cdd: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4259;

    // 0x142594ce5: add rcx, rdx
    rcx = v8093;

    // 0x142594cef: sub r10, r14
    r10 = v7937;

    // 0x142594d04: sub r10, rcx
    r10 = v8126;

    // 0x142594d1b: add rax, r11
    rax = v8170;

    // 0x142594d1e: add rax, r8
    rax = v8178;

    // 0x142594d21: add rax, r14
    rax = v8186;

    // 0x142594d24: add rax, rcx
    rax = v8194;

    // 0x142594d27: add rax, rdx
    rax = v8202;

    // 0x142594d3b: mov r12, r13
    r12 = v7531;

    // 0x142594d45: pop rbp
    rbp = v2057;

    // 0x14039a8ca: mov rsp, r12
    rsp = v8236;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6834;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6931;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7568;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7006;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7592;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7322;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7417;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7683;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7718;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7737;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8006;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039a8da: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t214;
    *(uint8_t*)0x7fff001fee4e = t215;
    *(uint8_t*)0x7fff001fee4d = t216;
    *(uint8_t*)0x7fff001fee4c = t217;
    *(uint8_t*)0x7fff001fee4b = t218;
    *(uint8_t*)0x7fff001fee4a = t219;
    *(uint8_t*)0x7fff001fee49 = t220;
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
    *(uint8_t*)0x7fff001fee77 = t221;
    *(uint8_t*)0x7fff001fee76 = t222;
    *(uint8_t*)0x7fff001fee75 = t223;
    *(uint8_t*)0x7fff001fee74 = t224;
    *(uint8_t*)0x7fff001fee73 = t225;
    *(uint8_t*)0x7fff001fee72 = t226;
    *(uint8_t*)0x7fff001fee71 = t227;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t228;
    *(uint8_t*)0x7fff001fee96 = t229;
    *(uint8_t*)0x7fff001fee95 = t230;
    *(uint8_t*)0x7fff001fee94 = t231;
    *(uint8_t*)0x7fff001fee93 = t232;
    *(uint8_t*)0x7fff001fee92 = t233;
    *(uint8_t*)0x7fff001fee91 = t234;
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
    *(uint8_t*)0x7fff001feecf = t235;
    *(uint8_t*)0x7fff001feece = t236;
    *(uint8_t*)0x7fff001feecd = t237;
    *(uint8_t*)0x7fff001feecc = t238;
    *(uint8_t*)0x7fff001feecb = t239;
    *(uint8_t*)0x7fff001feeca = t240;
    *(uint8_t*)0x7fff001feec9 = t241;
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
    *(uint8_t*)0x7fff001fee27 = t242;
    *(uint8_t*)0x7fff001fee26 = t243;
    *(uint8_t*)0x7fff001fee25 = t244;
    *(uint8_t*)0x7fff001fee24 = t245;
    *(uint8_t*)0x7fff001fee23 = t246;
    *(uint8_t*)0x7fff001fee22 = t247;
    *(uint8_t*)0x7fff001fee21 = t248;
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
    *(uint8_t*)0x7fff001fef2f = t249;
    *(uint8_t*)0x7fff001fef2e = t250;
    *(uint8_t*)0x7fff001fef2d = t251;
    *(uint8_t*)0x7fff001fef2c = t252;
    *(uint8_t*)0x7fff001fef2b = t253;
    *(uint8_t*)0x7fff001fef2a = t254;
    *(uint8_t*)0x7fff001fef29 = t255;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t256;
    *(uint8_t*)0x7fff001fef3e = t257;
    *(uint8_t*)0x7fff001fef3d = t258;
    *(uint8_t*)0x7fff001fef3c = t259;
    *(uint8_t*)0x7fff001fef3b = t260;
    *(uint8_t*)0x7fff001fef3a = t261;
    *(uint8_t*)0x7fff001fef39 = t262;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t263;
    *(uint8_t*)0x7fff001fef46 = t264;
    *(uint8_t*)0x7fff001fef45 = t265;
    *(uint8_t*)0x7fff001fef44 = t266;
    *(uint8_t*)0x7fff001fef43 = t267;
    *(uint8_t*)0x7fff001fef42 = t268;
    *(uint8_t*)0x7fff001fef41 = t269;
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
    *(uint8_t*)0x7fff001fef67 = t270;
    *(uint8_t*)0x7fff001fef66 = t271;
    *(uint8_t*)0x7fff001fef65 = t272;
    *(uint8_t*)0x7fff001fef64 = t273;
    *(uint8_t*)0x7fff001fef63 = t274;
    *(uint8_t*)0x7fff001fef62 = t275;
    *(uint8_t*)0x7fff001fef61 = t276;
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
    *(uint8_t*)0x7fff001fef97 = t277;
    *(uint8_t*)0x7fff001fef96 = t278;
    *(uint8_t*)0x7fff001fef95 = t279;
    *(uint8_t*)0x7fff001fef94 = t280;
    *(uint8_t*)0x7fff001fef93 = t281;
    *(uint8_t*)0x7fff001fef92 = t282;
    *(uint8_t*)0x7fff001fef91 = t283;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t284;
    *(uint8_t*)0x7fff001fef9e = t285;
    *(uint8_t*)0x7fff001fef9d = t286;
    *(uint8_t*)0x7fff001fef9c = t287;
    *(uint8_t*)0x7fff001fef9b = t288;
    *(uint8_t*)0x7fff001fef9a = t289;
    *(uint8_t*)0x7fff001fef99 = t290;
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
    *(uint8_t*)0x7fff001fefb7 = t291;
    *(uint8_t*)0x7fff001fefb6 = t292;
    *(uint8_t*)0x7fff001fefb5 = t293;
    *(uint8_t*)0x7fff001fefb4 = t294;
    *(uint8_t*)0x7fff001fefb3 = t295;
    *(uint8_t*)0x7fff001fefb2 = t296;
    *(uint8_t*)0x7fff001fefb1 = t297;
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

    // 0x14045e892: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140066879: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14006688a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142593bec: push rbp
    *(uint8_t*)0x7fff001fee37 = t270;
    *(uint8_t*)0x7fff001fee36 = t271;
    *(uint8_t*)0x7fff001fee35 = t272;
    *(uint8_t*)0x7fff001fee34 = t273;
    *(uint8_t*)0x7fff001fee33 = t274;
    *(uint8_t*)0x7fff001fee32 = t275;
    *(uint8_t*)0x7fff001fee31 = t276;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142593c18: cmp r11, rax
    *(bytes<0>*)<sym> = 0x24b3d42285fbf9da;

    // 0x142593c21: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2820;

    // 0x142593c2d: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v2835;

    // 0x142593c3b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2850;

    // 0x142593c65: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc27a815b4d4df0d6;

    // 0x142593c6b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2924;

    // 0x142593c81: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc30964c48df5637f;

    // 0x142593cf3: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t298;
    *(uint8_t*)0x7fff001fedae = t299;
    *(uint8_t*)0x7fff001fedad = t300;
    *(uint8_t*)0x7fff001fedac = t301;
    *(uint8_t*)0x7fff001fedab = t302;
    *(uint8_t*)0x7fff001fedaa = t303;
    *(uint8_t*)0x7fff001feda9 = t304;
    *(uint64_t*)0x7fff001feda8 = v2957;

    // 0x142593d39: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t305;
    *(uint8_t*)0x7fff001fee06 = t306;
    *(uint8_t*)0x7fff001fee05 = t307;
    *(uint8_t*)0x7fff001fee04 = t308;
    *(uint8_t*)0x7fff001fee03 = t309;
    *(uint8_t*)0x7fff001fee02 = t310;
    *(uint8_t*)0x7fff001fee01 = t311;
    *(uint64_t*)0x7fff001fee00 = v3151;

    // 0x142593dab: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t312;
    *(uint8_t*)0x7fff001fed26 = t313;
    *(uint8_t*)0x7fff001fed25 = t314;
    *(uint8_t*)0x7fff001fed24 = t315;
    *(uint8_t*)0x7fff001fed23 = t316;
    *(uint8_t*)0x7fff001fed22 = t317;
    *(uint8_t*)0x7fff001fed21 = t318;
    *(uint64_t*)0x7fff001fed20 = v3270;

    // 0x142593dc0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t319;
    *(uint8_t*)0x7fff001fed2e = t320;
    *(uint8_t*)0x7fff001fed2d = t321;
    *(uint8_t*)0x7fff001fed2c = t322;
    *(uint8_t*)0x7fff001fed2b = t323;
    *(uint8_t*)0x7fff001fed2a = t324;
    *(uint8_t*)0x7fff001fed29 = t325;
    *(uint64_t*)0x7fff001fed28 = v3285;

    // 0x142593dd3: mov ecx, esi
    *(bytes<0>*)<sym> = t326;

    // 0x142593dd5: and ecx, edi
    *(bytes<0>*)<sym> = t327;

    // 0x142593dd7: mov ebx, edx
    *(bytes<0>*)<sym> = t328;

    // 0x142593dd9: and ebx, edi
    *(bytes<0>*)<sym> = t329;

    // 0x142593ddb: add edx, eax
    *(bytes<0>*)<sym> = t330;

    // 0x142593ddd: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x142593de1: mov r12d, eax
    *(bytes<0>*)<sym> = t331;

    // 0x142593de4: shr r12d, 0x1b
    *(bytes<0>*)<sym> = t332;

    // 0x142593de8: and edx, edi
    *(bytes<0>*)<sym> = t333;

    // 0x142593df2: cmp ebx, edx
    *(bytes<0>*)<sym> = t334;

    // 0x142593df8: add r12d, r13d
    *(bytes<0>*)<sym> = t335;

    // 0x142593dfb: add esi, r12d
    *(bytes<0>*)<sym> = t336;

    // 0x142593e00: and ebx, eax
    *(bytes<0>*)<sym> = t337;

    // 0x142593e04: cmp ecx, ebx
    *(bytes<0>*)<sym> = t338;

    // 0x142593e0b: test r12d, r12d
    *(bytes<0>*)<sym> = v3391;

    // 0x142593e11: and ecx, r13d
    *(bytes<0>*)<sym> = t339;

    // 0x142593e14: or ecx, eax
    *(bytes<0>*)<sym> = t340;

    // 0x142593e16: add ecx, r9d
    *(bytes<0>*)<sym> = t341;

    // 0x142593e1b: test edx, edx
    *(bytes<0>*)<sym> = v3364;

    // 0x142593e20: lea r9d, [rax + rsi]
    *(bytes<0>*)<sym> = t342;

    // 0x142593e29: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = t343;

    // 0x142593e37: and ebx, eax
    *(bytes<0>*)<sym> = t344;

    // 0x142593e39: or ebx, r12d
    *(bytes<0>*)<sym> = t345;

    // 0x142593e60: lea eax, [rbx + rcx]
    *(bytes<0>*)<sym> = t346;

    // 0x142593e63: dec eax
    *(bytes<0>*)<sym> = t347;

    // 0x142593e79: shr eax, 9
    *(bytes<0>*)<sym> = t348;

    // 0x142593e7c: and eax, 1
    *(bytes<0>*)<sym> = t349;

    // 0x142593e83: mov edi, r8d
    *(bytes<0>*)<sym> = t350;

    // 0x142593fe7: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t351;
    *(uint8_t*)0x7fff001fedf6 = t352;
    *(uint8_t*)0x7fff001fedf5 = t353;
    *(uint8_t*)0x7fff001fedf4 = t354;
    *(uint8_t*)0x7fff001fedf3 = t355;
    *(uint8_t*)0x7fff001fedf2 = t356;
    *(uint8_t*)0x7fff001fedf1 = t357;
    *(uint64_t*)0x7fff001fedf0 = v3255;

    // 0x14259400d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t358;
    *(uint8_t*)0x7fff001fedee = t359;
    *(uint8_t*)0x7fff001feded = t360;
    *(uint8_t*)0x7fff001fedec = t361;
    *(uint8_t*)0x7fff001fedeb = t362;
    *(uint8_t*)0x7fff001fedea = t363;
    *(uint8_t*)0x7fff001fede9 = t364;
    *(uint64_t*)0x7fff001fede8 = v4016;

    // 0x142594069: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t365;
    *(uint8_t*)0x7fff001fed8e = t366;
    *(uint8_t*)0x7fff001fed8d = t367;
    *(uint8_t*)0x7fff001fed8c = t368;
    *(uint8_t*)0x7fff001fed8b = t369;
    *(uint8_t*)0x7fff001fed8a = t370;
    *(uint8_t*)0x7fff001fed89 = t371;
    *(uint64_t*)0x7fff001fed88 = v4213;

    // 0x14259408d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4259;

    // 0x142594094: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4277;

    // 0x14259409e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4290;

    // 0x1425940aa: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t372;
    *(uint8_t*)0x7fff001fed6e = t373;
    *(uint8_t*)0x7fff001fed6d = t374;
    *(uint8_t*)0x7fff001fed6c = t375;
    *(uint8_t*)0x7fff001fed6b = t376;
    *(uint8_t*)0x7fff001fed6a = t377;
    *(uint8_t*)0x7fff001fed69 = t378;
    *(uint64_t*)0x7fff001fed68 = v4312;

    // 0x1425940c6: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t379;
    *(uint8_t*)0x7fff001fed66 = t380;
    *(uint8_t*)0x7fff001fed65 = t381;
    *(uint8_t*)0x7fff001fed64 = t382;
    *(uint8_t*)0x7fff001fed63 = t383;
    *(uint8_t*)0x7fff001fed62 = t384;
    *(uint8_t*)0x7fff001fed61 = t385;
    *(uint64_t*)0x7fff001fed60 = v4331;

    // 0x1425940df: mov edx, edi
    *(bytes<0>*)<sym> = t386;

    // 0x1425940e7: movzx eax, dl
    *(bytes<0>*)<sym> = t387;
    *(bytes<0>*)<sym> = t388;

    // 0x1425940ea: and eax, 1
    *(bytes<0>*)<sym> = t389;

    // 0x142594113: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t390;
    *(uint8_t*)0x7fff001fed3e = t391;
    *(uint8_t*)0x7fff001fed3d = t392;
    *(uint8_t*)0x7fff001fed3c = t393;
    *(uint8_t*)0x7fff001fed3b = t394;
    *(uint8_t*)0x7fff001fed3a = t395;
    *(uint8_t*)0x7fff001fed39 = t396;
    *(uint64_t*)0x7fff001fed38 = v4433;

    // 0x14259411d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x4a;
    *(uint8_t*)0x7fff001fee06 = 0x14;
    *(uint8_t*)0x7fff001fee05 = 0xf5;
    *(uint8_t*)0x7fff001fee04 = 0x3;
    *(uint8_t*)0x7fff001fee03 = 0xd1;
    *(uint8_t*)0x7fff001fee02 = 0x70;
    *(uint8_t*)0x7fff001fee01 = 0x83;
    *(uint64_t*)0x7fff001fee00 = v4448;

    // 0x142594125: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v4461;

    // 0x14259412d: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t397;
    *(uint8_t*)0x7fff001fed76 = t398;
    *(uint8_t*)0x7fff001fed75 = t399;
    *(uint8_t*)0x7fff001fed74 = t400;
    *(uint8_t*)0x7fff001fed73 = t401;
    *(uint8_t*)0x7fff001fed72 = t402;
    *(uint8_t*)0x7fff001fed71 = t403;
    *(uint64_t*)0x7fff001fed70 = v4474;

    // 0x142594142: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t404;
    *(uint8_t*)0x7fff001fed5e = t405;
    *(uint8_t*)0x7fff001fed5d = t406;
    *(uint8_t*)0x7fff001fed5c = t407;
    *(uint8_t*)0x7fff001fed5b = t408;
    *(uint8_t*)0x7fff001fed5a = t409;
    *(uint8_t*)0x7fff001fed59 = t410;
    *(uint64_t*)0x7fff001fed58 = v4489;

    // 0x142594157: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t411;
    *(uint8_t*)0x7fff001fed46 = t412;
    *(uint8_t*)0x7fff001fed45 = t413;
    *(uint8_t*)0x7fff001fed44 = t414;
    *(uint8_t*)0x7fff001fed43 = t415;
    *(uint8_t*)0x7fff001fed42 = t416;
    *(uint8_t*)0x7fff001fed41 = t417;
    *(uint64_t*)0x7fff001fed40 = v4504;

    // 0x142594165: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t418;
    *(uint8_t*)0x7fff001fed36 = t419;
    *(uint8_t*)0x7fff001fed35 = t420;
    *(uint8_t*)0x7fff001fed34 = t421;
    *(uint8_t*)0x7fff001fed33 = t422;
    *(uint8_t*)0x7fff001fed32 = t423;
    *(uint8_t*)0x7fff001fed31 = t424;
    *(uint64_t*)0x7fff001fed30 = v4517;

    // 0x14259417a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4532;

    // 0x14259419b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4564;

    // 0x1425941b0: mov qword ptr [rax + r8], rsi
    *(uint8_t*)0x7fff001fed1f = t397;
    *(uint8_t*)0x7fff001fed1e = t398;
    *(uint8_t*)0x7fff001fed1d = t399;
    *(uint8_t*)0x7fff001fed1c = t400;
    *(uint8_t*)0x7fff001fed1b = t401;
    *(uint8_t*)0x7fff001fed1a = t402;
    *(uint8_t*)0x7fff001fed19 = t403;
    *(uint64_t*)0x7fff001fed18 = v4474;

    // 0x1425941f7: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x2c;
    *(uint8_t*)0x7fff001fed4e = 0xf5;
    *(uint8_t*)0x7fff001fed4d = 0x7a;
    *(uint8_t*)0x7fff001fed4c = 0x64;
    *(uint8_t*)0x7fff001fed4b = 0xfb;
    *(uint8_t*)0x7fff001fed4a = 0x44;
    *(uint8_t*)0x7fff001fed49 = 0x7e;
    *(uint64_t*)0x7fff001fed48 = v4668;

    // 0x142594202: mov qword ptr [rax + r8], rdx
    *(uint8_t*)0x7fff001fed1f = 0x2c;
    *(uint8_t*)0x7fff001fed1e = 0xf5;
    *(uint8_t*)0x7fff001fed1d = 0x7a;
    *(uint8_t*)0x7fff001fed1c = 0x64;
    *(uint8_t*)0x7fff001fed1b = 0xfb;
    *(uint8_t*)0x7fff001fed1a = 0x44;
    *(uint8_t*)0x7fff001fed19 = 0x7e;
    *(uint64_t*)0x7fff001fed18 = v4668;

    // 0x1425942a3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc30964c48df56380;

    // 0x1425942a9: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4877;

    // 0x1425942b6: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v4621;

    // 0x142594321: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4502;

    // 0x1425943a9: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425943af: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x61e5c42;

    // 0x1425943e4: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425943fd: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x4605c62;

    // 0x14259440e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x2c;
    *(uint8_t*)0x7fff001fed7e = 0xf5;
    *(uint8_t*)0x7fff001fed7d = 0x7a;
    *(uint8_t*)0x7fff001fed7c = 0x64;
    *(uint8_t*)0x7fff001fed7b = 0xfb;
    *(uint8_t*)0x7fff001fed7a = 0x44;
    *(uint8_t*)0x7fff001fed79 = 0x7e;
    *(uint64_t*)0x7fff001fed78 = v5384;

    // 0x142594499: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001ff00f = 0x64;
    *(uint8_t*)0x7fff001ff00e = 0x63;
    *(uint8_t*)0x7fff001ff00d = 0x2;
    *(uint8_t*)0x7fff001ff00c = 0xe3;
    *(uint8_t*)0x7fff001ff00b = 0x16;
    *(uint8_t*)0x7fff001ff00a = 0x1e;
    *(uint8_t*)0x7fff001ff009 = 0x5c;
    *(uint64_t*)0x7fff001ff008 = v5537;

    // 0x14259457a: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x4e;
    *(uint8_t*)0x7fff001fed86 = 0x3b;
    *(uint8_t*)0x7fff001fed85 = 0x16;
    *(uint8_t*)0x7fff001fed84 = 0xca;
    *(uint8_t*)0x7fff001fed83 = 0x31;
    *(uint8_t*)0x7fff001fed82 = 0x6f;
    *(uint8_t*)0x7fff001fed81 = 0xb;
    *(uint64_t*)0x7fff001fed80 = v5800;

    // 0x1425945cf: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe2d72625609a38b0;

    // 0x1425945df: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5916;

    // 0x1425946fb: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9a960b07576bb126;

    // 0x142594756: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x9c;
    *(uint8_t*)0x7fff001fed9e = 0xa4;
    *(uint8_t*)0x7fff001fed9d = 0x99;
    *(uint8_t*)0x7fff001fed9c = 0x5f;
    *(uint8_t*)0x7fff001fed9b = 0xa9;
    *(uint8_t*)0x7fff001fed9a = 0x90;
    *(uint8_t*)0x7fff001fed99 = 0xce;
    *(uint64_t*)0x7fff001fed98 = v6129;

    // 0x14259476e: movzx eax, byte ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t425;

    // 0x1425947e9: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t426;
    *(uint8_t*)0x7fff001fedee = t427;
    *(uint8_t*)0x7fff001feded = t428;
    *(uint8_t*)0x7fff001fedec = t429;
    *(uint8_t*)0x7fff001fedeb = t430;
    *(uint8_t*)0x7fff001fedea = t431;
    *(uint8_t*)0x7fff001fede9 = t432;
    *(uint64_t*)0x7fff001fede8 = v6510;

    // 0x14259483d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x1;
    *(uint8_t*)0x7fff001fee2e = 0xe;
    *(uint8_t*)0x7fff001fee2d = 0xca;
    *(uint8_t*)0x7fff001fee2c = 0x93;
    *(uint8_t*)0x7fff001fee2b = 0x1c;
    *(uint8_t*)0x7fff001fee2a = 0xd1;
    *(uint8_t*)0x7fff001fee29 = 0xd2;
    *(uint64_t*)0x7fff001fee28 = v6640;

    // 0x14259489a: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6423;

    // 0x1425948e5: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6697;

    // 0x14259492a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x60;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x4;
    *(uint64_t*)0x7fff001fee20 = v6955;

    // 0x142594976: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6859;

    // 0x142594a02: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t433;
    *(uint8_t*)0x7fff001fedf6 = t434;
    *(uint8_t*)0x7fff001fedf5 = t435;
    *(uint8_t*)0x7fff001fedf4 = t436;
    *(uint8_t*)0x7fff001fedf3 = t437;
    *(uint8_t*)0x7fff001fedf2 = t438;
    *(uint8_t*)0x7fff001fedf1 = t439;
    *(uint64_t*)0x7fff001fedf0 = v7174;

    // 0x142594aed: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x76d97fd700;

    // 0x142594af6: cmp rdx, r11
    *(bytes<0>*)<sym> = 0xffffffe4fb447e94;

    // 0x142594b01: mov qword ptr [r13], r10
    *(uint8_t*)0x7fff001fee47 = 0x1;
    *(uint8_t*)0x7fff001fee46 = 0xe;
    *(uint8_t*)0x7fff001fee45 = 0xca;
    *(uint8_t*)0x7fff001fee44 = 0x93;
    *(uint8_t*)0x7fff001fee43 = 0x1c;
    *(uint8_t*)0x7fff001fee42 = 0xd1;
    *(uint8_t*)0x7fff001fee41 = 0xd2;
    *(uint64_t*)0x7fff001fee40 = v7533;

    // 0x142594b05: mov qword ptr [r13 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t440;
    *(uint8_t*)0x7fff001fee4e = t441;
    *(uint8_t*)0x7fff001fee4d = t442;
    *(uint8_t*)0x7fff001fee4c = t443;
    *(uint8_t*)0x7fff001fee4b = t444;
    *(uint8_t*)0x7fff001fee4a = t445;
    *(uint8_t*)0x7fff001fee49 = t446;
    *(uint64_t*)0x7fff001fee48 = v6834;

    // 0x142594b09: mov qword ptr [r13 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t447;
    *(uint8_t*)0x7fff001fee76 = t448;
    *(uint8_t*)0x7fff001fee75 = t449;
    *(uint8_t*)0x7fff001fee74 = t450;
    *(uint8_t*)0x7fff001fee73 = t451;
    *(uint8_t*)0x7fff001fee72 = t452;
    *(uint8_t*)0x7fff001fee71 = t453;
    *(uint64_t*)0x7fff001fee70 = v6931;

    // 0x142594b11: mov qword ptr [r13 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7568;

    // 0x142594b15: mov qword ptr [r13 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t454;
    *(uint8_t*)0x7fff001fee96 = t455;
    *(uint8_t*)0x7fff001fee95 = t456;
    *(uint8_t*)0x7fff001fee94 = t457;
    *(uint8_t*)0x7fff001fee93 = t458;
    *(uint8_t*)0x7fff001fee92 = t459;
    *(uint8_t*)0x7fff001fee91 = t460;
    *(uint64_t*)0x7fff001fee90 = v7006;

    // 0x142594b1d: mov qword ptr [r13 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t461;
    *(uint8_t*)0x7fff001feece = t462;
    *(uint8_t*)0x7fff001feecd = t463;
    *(uint8_t*)0x7fff001feecc = t464;
    *(uint8_t*)0x7fff001feecb = t465;
    *(uint8_t*)0x7fff001feeca = t466;
    *(uint8_t*)0x7fff001feec9 = t467;
    *(uint64_t*)0x7fff001feec8 = v7592;

    // 0x142594b24: mov qword ptr [r13 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t468;
    *(uint8_t*)0x7fff001fef2e = t469;
    *(uint8_t*)0x7fff001fef2d = t470;
    *(uint8_t*)0x7fff001fef2c = t471;
    *(uint8_t*)0x7fff001fef2b = t472;
    *(uint8_t*)0x7fff001fef2a = t473;
    *(uint8_t*)0x7fff001fef29 = t474;
    *(uint64_t*)0x7fff001fef28 = v7322;

    // 0x142594b2b: mov qword ptr [r13 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x64;
    *(uint8_t*)0x7fff001fef36 = 0x63;
    *(uint8_t*)0x7fff001fef35 = 0x2;
    *(uint8_t*)0x7fff001fef34 = 0xe3;
    *(uint8_t*)0x7fff001fef33 = 0x16;
    *(uint8_t*)0x7fff001fef32 = 0x1e;
    *(uint8_t*)0x7fff001fef31 = 0x5c;
    *(uint64_t*)0x7fff001fef30 = v7417;

    // 0x142594b5c: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t475;
    *(uint8_t*)0x7fff001fef46 = t476;
    *(uint8_t*)0x7fff001fef45 = t477;
    *(uint8_t*)0x7fff001fef44 = t478;
    *(uint8_t*)0x7fff001fef43 = t479;
    *(uint8_t*)0x7fff001fef42 = t480;
    *(uint8_t*)0x7fff001fef41 = t481;
    *(uint64_t*)0x7fff001fef40 = v7683;

    // 0x142594b7b: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t482;
    *(uint8_t*)0x7fff001fef66 = t483;
    *(uint8_t*)0x7fff001fef65 = t484;
    *(uint8_t*)0x7fff001fef64 = t485;
    *(uint8_t*)0x7fff001fef63 = t486;
    *(uint8_t*)0x7fff001fef62 = t487;
    *(uint8_t*)0x7fff001fef61 = t488;
    *(uint64_t*)0x7fff001fef60 = v7718;

    // 0x142594b89: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t489;
    *(uint8_t*)0x7fff001fef9e = t490;
    *(uint8_t*)0x7fff001fef9d = t491;
    *(uint8_t*)0x7fff001fef9c = t492;
    *(uint8_t*)0x7fff001fef9b = t493;
    *(uint8_t*)0x7fff001fef9a = t494;
    *(uint8_t*)0x7fff001fef99 = t495;
    *(uint64_t*)0x7fff001fef98 = v7737;

    // 0x142594c96: mov qword ptr [r13 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v8006;

    // 0x142594ce8: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xca;
    *(uint8_t*)0x7fff001fefde = 0x2a;
    *(uint8_t*)0x7fff001fefdd = 0x17;
    *(uint8_t*)0x7fff001fefdc = 0x10;
    *(uint8_t*)0x7fff001fefdb = 0x34;
    *(uint8_t*)0x7fff001fefda = 0xb0;
    *(uint8_t*)0x7fff001fefd9 = 0x1;
    *(uint64_t*)0x7fff001fefd8 = v8107;

    // 0x14039a8cd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xa8;
    *(uint64_t*)0x7fff001fee38 = 0x14039a8d2;

    // 0x14039a8da: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xa8;
    *(uint64_t*)0x7fff001feff8 = 0x14039a8de;

    // 0x646302e3161e72a2: add byte ptr [rax], al
    *(uint8_t*)0x646302e3161e5c42 = 0xa2;
```
