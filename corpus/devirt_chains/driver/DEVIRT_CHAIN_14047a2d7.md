# Devirtualized pseudocode — chain driver_14047a2d7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047a2d7` |
| seed | `0x5ef2e6e0b3ded7a7` |
| insns_emulated | `3996` |
| expected_insns | `1318` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x600000001870` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1204 |
| raw mem_writes | 6849 |
| stmts after lifting | 2903 |
| constant-only writes before fold | 1573 |
| constant-only writes after fold  | 1573 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 826 |
| CSE duplicate RHS avoided | 78 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x600000000400
   rcx = 0x0
   rdx = 0x43495041
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x600000001872
```

## CSE common sub-expressions

```
    t1 = (v2971 ^ v2969)
    t2 = (v2973 * v2969)
    t3 = (v2984 >> 0x3c)
    t4 = (v2993 >> 0x20)
    t5 = (v2995 >> (zext<64>(extract<7:0>(v2986)) & 0x3f))
    t6 = (v3002 ^ v2980)
    t7 = (v3020 ^ v3018)
    t8 = (v3024 * v3018)
    t9 = (v3035 >> 0x3c)
   t10 = (v3044 >> 0x20)
   t11 = (v3046 >> (zext<64>(extract<7:0>(v3037)) & 0x3f))
   t12 = (v3016 * v2969)
   t13 = (v3053 ^ v3031)
   t14 = (v3064 * v3018)
   t15 = (v3071 ^ v3060)
   t16 = (v3084 ^ v3075)
   t17 = concat(0x0, ((v3098 == 0) ? 0x1 : 0x0))
   t18 = (v3126 ^ v3113)
   t19 = (v3128 * v3113)
   t20 = (v3139 >> 0x3c)
   t21 = (v3148 >> 0x20)
   t22 = (v3150 >> (zext<64>(extract<7:0>(v3141)) & 0x3f))
   t23 = (v3157 ^ v3135)
   t24 = (v3164 * v3113)
   t25 = (v3171 ^ v3082)
   t26 = (v3193 ^ v3175)
   t27 = concat(0x0, ((v3207 == 0) ? 0x1 : 0x0))
   t28 = (v3235 ^ v3233)
   t29 = (v3237 * v3233)
   t30 = (v3248 >> 0x3c)
   t31 = (v3257 >> 0x20)
   t32 = (v3259 >> (zext<64>(extract<7:0>(v3250)) & 0x3f))
   t33 = (v3266 ^ v3244)
   t34 = (v3273 * v3233)
   t35 = (v3280 ^ v3082)
   t36 = concat(0x0, ((v3313 == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, ((v3313 == 0) ? 0x1 : 0x0))
   t38 = (v3336 ^ v3334)
   t39 = (v3340 * v3334)
   t40 = (v3351 >> 0x3c)
   t41 = (v3360 >> 0x20)
   t42 = (v3362 >> (zext<64>(extract<7:0>(v3353)) & 0x3f))
   t43 = (v3369 ^ v3347)
   t44 = (v3385 ^ v3383)
   t45 = (v3387 * v3383)
   t46 = (v3398 >> 0x3c)
   t47 = (v3407 >> 0x20)
   t48 = (v3409 >> (zext<64>(extract<7:0>(v3400)) & 0x3f))
   t49 = (v3376 * v3334)
   t50 = (v3416 ^ v3394)
   t51 = (v3427 * v3383)
   t52 = (v3423 ^ v3434)
   t53 = (v3447 ^ v3445)
   t54 = (v3460 * v3445)
   t55 = (v3471 >> 0x3c)
   t56 = (v3480 >> 0x20)
   t57 = (v3482 >> (zext<64>(extract<7:0>(v3473)) & 0x3f))
   t58 = (v3496 ^ v3438)
   t59 = (v3489 ^ v3467)
   t60 = (v3516 * v3445)
   t61 = (v3523 ^ v3434)
   t62 = (v3545 ^ v3527)
   t63 = (v3498 | v3547)
   t64 = concat(extract<63:8>(v3527), ((v3601 == 1) ? 0x1 : 0x0))
   t65 = (v3607 ^ v3605)
   t66 = (v3609 * v3605)
   t67 = (v3620 >> 0x3c)
   t68 = (v3629 >> 0x20)
   t69 = (v3631 >> (zext<64>(extract<7:0>(v3622)) & 0x3f))
   t70 = (v3638 ^ v3616)
   t71 = (v3645 * v3605)
   t72 = (v3652 ^ v3434)
   t73 = (v3672 ^ v3665)
   t74 = concat(0x0, ((v3679 == 1) ? 0x1 : 0x0))
   t75 = (v3731 ^ v3729)
   t76 = (v3735 * v3729)
   t77 = (v3746 >> 0x3c)
   t78 = (v3755 >> 0x20)
   t79 = (v3757 >> (zext<64>(extract<7:0>(v3748)) & 0x3f))
   t80 = (v3773 ^ v3771)
   t81 = (v3775 * v3771)
   t82 = (v3786 >> 0x3c)
   t83 = (v3795 >> 0x20)
   t84 = (v3797 >> (zext<64>(extract<7:0>(v3788)) & 0x3f))
   t85 = (v3764 ^ v3742)
   t86 = (v3811 * v3729)
   t87 = (v3804 ^ v3782)
   t88 = (v3822 * v3771)
   t89 = (v3829 ^ v3818)
   t90 = (v3840 ^ v3833)
   t91 = (v3862 ^ v3849)
   t92 = (v3864 * v3849)
   t93 = (v3875 >> 0x3c)
   t94 = (v3884 >> 0x20)
   t95 = (v3886 >> (zext<64>(extract<7:0>(v3877)) & 0x3f))
   t96 = (v3893 ^ v3871)
   t97 = (v3900 * v3849)
   t98 = (v3907 ^ v3818)
   t99 = (v3929 ^ v3911)
  t100 = (v3940 ^ v3938)
  t101 = (v3942 * v3938)
  t102 = (v3953 >> 0x3c)
  t103 = (v3962 >> 0x20)
  t104 = (v3964 >> (zext<64>(extract<7:0>(v3955)) & 0x3f))
  t105 = (v3931 | v3842)
  t106 = (v3971 ^ v3949)
  t107 = (v3985 * v3938)
  t108 = (v3992 ^ v3818)
  t109 = (v4003 ^ v3996)
  t110 = (v4005 | v3978)
  t111 = concat(0x0, ((v4035 == 1) ? 0x1 : 0x0))
  t112 = (v4043 ^ v4041)
  t113 = (v4045 * v4041)
  t114 = (v4056 >> 0x3c)
  t115 = (v4065 >> 0x20)
  t116 = (v4067 >> (zext<64>(extract<7:0>(v4058)) & 0x3f))
  t117 = (v4083 ^ v4081)
  t118 = (v4085 * v4081)
  t119 = (v4096 >> 0x3c)
  t120 = (v4105 >> 0x20)
  t121 = (v4107 >> (zext<64>(extract<7:0>(v4098)) & 0x3f))
  t122 = (v4074 ^ v4052)
  t123 = (v4121 * v4041)
  t124 = (v4114 ^ v4092)
  t125 = (v4132 * v4081)
  t126 = (v4128 ^ v4139)
  t127 = (v4152 ^ v4143)
  t128 = (v4176 ^ v4161)
  t129 = (v4178 * v4161)
  t130 = (v4189 >> 0x3c)
  t131 = (v4198 >> 0x20)
  t132 = (v4200 >> (zext<64>(extract<7:0>(v4191)) & 0x3f))
  t133 = (v4207 ^ v4185)
  t134 = (v4214 * v4161)
  t135 = (v4221 ^ v4150)
  t136 = (v4245 ^ v4225)
  t137 = (v4256 ^ v4254)
  t138 = (v4258 * v4254)
  t139 = (v4269 >> 0x3c)
  t140 = (v4278 >> 0x20)
  t141 = (v4280 >> (zext<64>(extract<7:0>(v4271)) & 0x3f))
  t142 = (v4247 | v4154)
  t143 = (v4287 ^ v4265)
  t144 = (v4301 * v4254)
  t145 = (v4308 ^ v4232)
  t146 = (v4319 ^ v4312)
  t147 = (v4321 | v4294)
  t148 = concat(0x0, ((v4371 == 1) ? 0x1 : 0x0))
  t149 = (v3328 | v3220)
  t150 = (v3111 | v4375)
  t151 = (v4512 * v4505)
  t152 = (v4518 + v4514)
  t153 = (v5634 & v5621)
  t154 = (v5665 >> 0x1e)
  t155 = (v5667 & v5621)
  t156 = (v6126 >> 0x3c)
  t157 = (v7089 ^ v7087)
  t158 = (v7091 * v7087)
  t159 = (v7102 >> 0x3c)
  t160 = (v7111 >> 0x20)
  t161 = (v7113 >> (zext<64>(extract<7:0>(v7104)) & 0x3f))
  t162 = (v7120 ^ v7098)
  t163 = (v7127 * v7087)
  t164 = (v7134 ^ v3082)
  t165 = (v7156 + v7138)
  t166 = (v7173 | v3093)
  t167 = concat(0x0, ((v7180 == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v7186)
  t169 = (v7207 ^ v7205)
  t170 = (v7209 * v7205)
  t171 = (v7220 >> 0x3c)
  t172 = (v7229 >> 0x20)
  t173 = (v7231 >> (zext<64>(extract<7:0>(v7222)) & 0x3f))
  t174 = (v7238 ^ v7216)
  t175 = (v7245 * v7205)
  t176 = (v7252 ^ v3434)
  t177 = (v7158 * v7187)
  t178 = (v7280 - v7276)
  t179 = (v7263 - v7296)
  t180 = (v7312 + v7304)
  t181 = (v7324 ^ v7322)
  t182 = (v7326 * v7322)
  t183 = (v7337 >> 0x3c)
  t184 = (v7346 >> 0x20)
  t185 = (v7348 >> (zext<64>(extract<7:0>(v7339)) & 0x3f))
  t186 = (v7355 ^ v7333)
  t187 = (v7376 * v7322)
  t188 = (v7383 ^ v3818)
  t189 = (v7394 - v7368)
  t190 = (v7387 - v7368)
  t191 = (v7426 + v7418)
  t192 = (v7440 ^ v7436)
  t193 = (v7442 * v7436)
  t194 = (v7453 >> 0x3c)
  t195 = (v7462 >> 0x20)
  t196 = (v7464 >> (zext<64>(extract<7:0>(v7455)) & 0x3f))
  t197 = (v7471 ^ v7449)
  t198 = (v7478 * v7436)
  t199 = (v7485 ^ v4150)
  t200 = (v7489 - v7368)
  t201 = (v7536 - v7504)
  t202 = (v7558 + v7550)
  t203 = (v7504 + v4545)
  t204 = (v7584 + v7576)
  t205 = zext<?>(v7700)
  t206 = zext<?>(v7703)
  t207 = zext<?>(v7711)
  t208 = zext<?>(v7722)
  t209 = zext<?>(v7727)
  t210 = zext<?>(v7735)
  t211 = zext<?>(v7744)
  t212 = zext<?>(v7753)
  t213 = zext<?>(v7762)
  t214 = (v7770 >> 0x1e)
  t215 = (v7779 >> 0x1d)
  t216 = zext<?>(v7788)
  t217 = concat(0x0, ((v7805 == 1) ? 0x1 : 0x0))
  t218 = concat(0x0, (((~(v7822) & ~(v7826)) == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v7830)
  t220 = zext<?>(v7841)
  t221 = zext<?>(v7846)
  t222 = zext<?>(v7854)
  t223 = zext<?>(v7863)
  t224 = zext<?>(v7872)
  t225 = (v7864 << 0x1e)
  t226 = (v7763 | v7880)
  t227 = (v7896 >> 0x3c)
  t228 = (v7894 >> 0x3b)
  t229 = concat(extract<63:8>(v7905), (extract<7:0>(v7905) & 0xb))
  t230 = concat(0x386fd1, ((v7921 == 1) ? 0x1 : 0x0))
  t231 = concat(extract<63:8>(v7831), ((v7934 == 1) ? 0x1 : 0x0))
  t232 = concat(0x0, (((v7805 == 1) ? 0x1 : 0x0) & ((v7934 == 1) ? 0x1 : 0x0)))
  t233 = concat(0x0, ((((v7805 == 1) ? 0x1 : 0x0) & ((v7934 == 1) ? 0x1 : 0x0)) | ((v7921 == 1) ? 0x1 : 0x0)))
  t234 = concat(0xbb523c3ee24280, (((~(v7954) & ~(v7958)) == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v8034)
  t236 = zext<?>(v8043)
  t237 = concat(extract<63:8>(v8044), ((v8057 == 1) ? 0x1 : 0x0))
  t238 = concat(0x0, ((((~(v7822) & ~(v7826)) == 1) ? 0x1 : 0x0) & ((v8057 == 1) ? 0x1 : 0x0)))
  t239 = concat(0x0, (((((~(v7822) & ~(v7826)) == 1) ? 0x1 : 0x0) & ((v8057 == 1) ? 0x1 : 0x0)) | (((~(v7954) & ~(v7958)) == 1) ? 0x1 : 0x0)))
  t240 = concat(0x0, ((((((~(v7822) & ~(v7826)) == 1) ? 0x1 : 0x0) & ((v8057 == 1) ? 0x1 : 0x0)) | (((~(v7954) & ~(v7958)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7905) & 0xb)))
  t241 = concat(0x0, (((((v7805 == 1) ? 0x1 : 0x0) & ((v7934 == 1) ? 0x1 : 0x0)) | ((v7921 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7898)))
  t242 = concat(0x0, ((((((v7805 == 1) ? 0x1 : 0x0) & ((v7934 == 1) ? 0x1 : 0x0)) | ((v7921 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7898)) - ((((((~(v7822) & ~(v7826)) == 1) ? 0x1 : 0x0) & ((v8057 == 1) ? 0x1 : 0x0)) | (((~(v7954) & ~(v7958)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7905) & 0xb))))
  t243 = (v7887 & v8099)
  t244 = concat(0x0, (((((((v7805 == 1) ? 0x1 : 0x0) & ((v7934 == 1) ? 0x1 : 0x0)) | ((v7921 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7898)) - ((((((~(v7822) & ~(v7826)) == 1) ? 0x1 : 0x0) & ((v8057 == 1) ? 0x1 : 0x0)) | (((~(v7954) & ~(v7958)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7905) & 0xb))) + 0xd))
  t245 = zext<?>(v8117)
  t246 = (v8118 << 0x3c)
  t247 = (v8101 | v8120)
  t248 = (v8134 * v8127)
  t249 = (v8253 | v3547)
  t250 = concat(extract<63:8>(v7690), 0x1)
  t251 = (v8255 | v3498)
  t252 = concat(0x0, ((v8300 == 0) ? 0x1 : 0x0))
  t253 = concat(0x0, (((v8300 == 0) ? 0x1 : 0x0) | 0x1))
  t254 = concat(0x0, ((((v8300 == 0) ? 0x1 : 0x0) | 0x1) & 0x4d))
  t255 = zext<?>(v8396)
  t256 = (v8274 * v8401)
  t257 = (v8408 + v8272)
  t258 = (v8431 - v8323)
  t259 = (v8433 * v8401)
  t260 = (v8441 + v8323)
  t261 = (v8464 - v8466)
  t262 = (v8483 * v8476)
  t263 = (v8491 - v8466)
  t264 = (v8487 + v8466)
  t265 = (v8493 - v8487)
  t266 = (v8485 - v8487)
  t267 = (v8751 * v8753)
  t268 = (v8759 * v8755)
  t269 = (v8765 * v8755)
  t270 = (v8761 + v8749)
  t271 = (v8767 - v8749)
  t272 = (v8799 + v8779)
  t273 = (v8827 + v8819)
  t274 = (v8898 - v8900)
  t275 = (v8902 * v8401)
  t276 = (v8910 + v8900)
  t277 = (v8946 - v8948)
  t278 = (v8950 * v8401)
  t279 = (v8958 + v8948)
  t280 = (v8981 * v8753)
  t281 = (v8989 * v8753)
  t282 = (v9080 - v9082)
  t283 = (v9084 * v8401)
  t284 = (v9092 + v9082)
  t285 = (v9115 - v9117)
  t286 = (v8476 * v9119)
  t287 = (v9137 - v9127)
  t288 = (v9153 + v9145)
  t289 = (v9127 + v9117)
  t290 = (v9119 - v9127)
  t291 = (v9227 - v9220)
  t292 = (v9237 + v9229)
  t293 = (v9352 + v9354)
  t294 = (v9358 - v9356)
  t295 = (v9368 + v9360)
  t296 = (v9392 - v9390)
  t297 = (v9410 + v9402)
  t298 = (v9473 + v7256)
  t299 = (v9528 + v8991)
  t300 = (v9550 + v9542)
  t301 = (v9572 + v9564)
  t302 = (v9594 + v9586)
  t303 = (v8985 + v9487)
  t304 = (v9648 + v9640)
  t305 = (v9650 + v7598)
  t306 = extract<63:56>(v2048)
  t307 = extract<55:48>(v2048)
  t308 = extract<47:40>(v2048)
  t309 = extract<39:32>(v2048)
  t310 = extract<31:24>(v2048)
  t311 = extract<23:16>(v2048)
  t312 = extract<15:8>(v2048)
  t313 = extract<63:56>(v2050)
  t314 = extract<55:48>(v2050)
  t315 = extract<47:40>(v2050)
  t316 = extract<39:32>(v2050)
  t317 = extract<31:24>(v2050)
  t318 = extract<23:16>(v2050)
  t319 = extract<15:8>(v2050)
  t320 = extract<63:56>(v2054)
  t321 = extract<55:48>(v2054)
  t322 = extract<47:40>(v2054)
  t323 = extract<39:32>(v2054)
  t324 = extract<31:24>(v2054)
  t325 = extract<23:16>(v2054)
  t326 = extract<15:8>(v2054)
  t327 = extract<63:56>(v2058)
  t328 = extract<55:48>(v2058)
  t329 = extract<47:40>(v2058)
  t330 = extract<39:32>(v2058)
  t331 = extract<31:24>(v2058)
  t332 = extract<23:16>(v2058)
  t333 = extract<15:8>(v2058)
  t334 = extract<63:56>(v2056)
  t335 = extract<55:48>(v2056)
  t336 = extract<47:40>(v2056)
  t337 = extract<39:32>(v2056)
  t338 = extract<31:24>(v2056)
  t339 = extract<23:16>(v2056)
  t340 = extract<15:8>(v2056)
  t341 = extract<63:56>(v2051)
  t342 = extract<55:48>(v2051)
  t343 = extract<47:40>(v2051)
  t344 = extract<39:32>(v2051)
  t345 = extract<31:24>(v2051)
  t346 = extract<23:16>(v2051)
  t347 = extract<15:8>(v2051)
  t348 = extract<63:56>(v2053)
  t349 = extract<55:48>(v2053)
  t350 = extract<47:40>(v2053)
  t351 = extract<39:32>(v2053)
  t352 = extract<31:24>(v2053)
  t353 = extract<23:16>(v2053)
  t354 = extract<15:8>(v2053)
  t355 = extract<63:56>(v2055)
  t356 = extract<55:48>(v2055)
  t357 = extract<47:40>(v2055)
  t358 = extract<39:32>(v2055)
  t359 = extract<31:24>(v2055)
  t360 = extract<23:16>(v2055)
  t361 = extract<15:8>(v2055)
  t362 = extract<63:56>(v2057)
  t363 = extract<55:48>(v2057)
  t364 = extract<47:40>(v2057)
  t365 = extract<39:32>(v2057)
  t366 = extract<31:24>(v2057)
  t367 = extract<23:16>(v2057)
  t368 = extract<15:8>(v2057)
  t369 = extract<63:56>(v2403)
  t370 = extract<55:48>(v2403)
  t371 = extract<47:40>(v2403)
  t372 = extract<39:32>(v2403)
  t373 = extract<31:24>(v2403)
  t374 = extract<23:16>(v2403)
  t375 = extract<15:8>(v2403)
  t376 = extract<63:56>(v2059)
  t377 = extract<55:48>(v2059)
  t378 = extract<47:40>(v2059)
  t379 = extract<39:32>(v2059)
  t380 = extract<31:24>(v2059)
  t381 = extract<23:16>(v2059)
  t382 = extract<15:8>(v2059)
  t383 = extract<63:56>(v2049)
  t384 = extract<55:48>(v2049)
  t385 = extract<47:40>(v2049)
  t386 = extract<39:32>(v2049)
  t387 = extract<31:24>(v2049)
  t388 = extract<23:16>(v2049)
  t389 = extract<15:8>(v2049)
  t390 = extract<63:56>(v3093)
  t391 = extract<55:48>(v3093)
  t392 = extract<47:40>(v3093)
  t393 = extract<39:32>(v3093)
  t394 = extract<31:24>(v3093)
  t395 = extract<23:16>(v3093)
  t396 = extract<15:8>(v3093)
  t397 = extract<63:56>(v3022)
  t398 = extract<55:48>(v3022)
  t399 = extract<47:40>(v3022)
  t400 = extract<39:32>(v3022)
  t401 = extract<31:24>(v3022)
  t402 = extract<23:16>(v3022)
  t403 = extract<15:8>(v3022)
  t404 = extract<63:56>(v3082)
  t405 = extract<55:48>(v3082)
  t406 = extract<47:40>(v3082)
  t407 = extract<39:32>(v3082)
  t408 = extract<31:24>(v3082)
  t409 = extract<23:16>(v3082)
  t410 = extract<15:8>(v3082)
  t411 = extract<63:56>(v3202)
  t412 = extract<55:48>(v3202)
  t413 = extract<47:40>(v3202)
  t414 = extract<39:32>(v3202)
  t415 = extract<31:24>(v3202)
  t416 = extract<23:16>(v3202)
  t417 = extract<15:8>(v3202)
  t418 = (v3284 - v3291)
  t419 = extract<63:56>(v3338)
  t420 = extract<55:48>(v3338)
  t421 = extract<47:40>(v3338)
  t422 = extract<39:32>(v3338)
  t423 = extract<31:24>(v3338)
  t424 = extract<23:16>(v3338)
  t425 = extract<15:8>(v3338)
  t426 = extract<63:56>(v3498)
  t427 = extract<55:48>(v3498)
  t428 = extract<47:40>(v3498)
  t429 = extract<39:32>(v3498)
  t430 = extract<31:24>(v3498)
  t431 = extract<23:16>(v3498)
  t432 = extract<15:8>(v3498)
  t433 = extract<63:56>(v3434)
  t434 = extract<55:48>(v3434)
  t435 = extract<47:40>(v3434)
  t436 = extract<39:32>(v3434)
  t437 = extract<31:24>(v3434)
  t438 = extract<23:16>(v3434)
  t439 = extract<15:8>(v3434)
  t440 = extract<63:56>(v3547)
  t441 = extract<55:48>(v3547)
  t442 = extract<47:40>(v3547)
  t443 = extract<39:32>(v3547)
  t444 = extract<31:24>(v3547)
  t445 = extract<23:16>(v3547)
  t446 = extract<15:8>(v3547)
  t447 = extract<63:56>(v3674)
  t448 = extract<55:48>(v3674)
  t449 = extract<47:40>(v3674)
  t450 = extract<39:32>(v3674)
  t451 = extract<31:24>(v3674)
  t452 = extract<23:16>(v3674)
  t453 = extract<15:8>(v3674)
  t454 = extract<63:56>(v3733)
  t455 = extract<55:48>(v3733)
  t456 = extract<47:40>(v3733)
  t457 = extract<39:32>(v3733)
  t458 = extract<31:24>(v3733)
  t459 = extract<23:16>(v3733)
  t460 = extract<15:8>(v3733)
  t461 = extract<63:56>(v3818)
  t462 = extract<55:48>(v3818)
  t463 = extract<47:40>(v3818)
  t464 = extract<39:32>(v3818)
  t465 = extract<31:24>(v3818)
  t466 = extract<23:16>(v3818)
  t467 = extract<15:8>(v3818)
  t468 = extract<63:56>(v4039)
  t469 = extract<55:48>(v4039)
  t470 = extract<47:40>(v4039)
  t471 = extract<39:32>(v4039)
  t472 = extract<31:24>(v4039)
  t473 = extract<23:16>(v4039)
  t474 = extract<15:8>(v4039)
  t475 = extract<63:56>(v4150)
  t476 = extract<55:48>(v4150)
  t477 = extract<47:40>(v4150)
  t478 = extract<39:32>(v4150)
  t479 = extract<31:24>(v4150)
  t480 = extract<23:16>(v4150)
  t481 = extract<15:8>(v4150)
  t482 = extract<63:56>(v4560)
  t483 = extract<55:48>(v4560)
  t484 = extract<47:40>(v4560)
  t485 = extract<39:32>(v4560)
  t486 = extract<31:24>(v4560)
  t487 = extract<23:16>(v4560)
  t488 = extract<15:8>(v4560)
  t489 = extract<63:56>(v4603)
  t490 = extract<55:48>(v4603)
  t491 = extract<47:40>(v4603)
  t492 = extract<39:32>(v4603)
  t493 = extract<31:24>(v4603)
  t494 = extract<23:16>(v4603)
  t495 = extract<15:8>(v4603)
  t496 = extract<63:56>(v4629)
  t497 = extract<55:48>(v4629)
  t498 = extract<47:40>(v4629)
  t499 = extract<39:32>(v4629)
  t500 = extract<31:24>(v4629)
  t501 = extract<23:16>(v4629)
  t502 = extract<15:8>(v4629)
  t503 = extract<63:56>(v4601)
  t504 = extract<55:48>(v4601)
  t505 = extract<47:40>(v4601)
  t506 = extract<39:32>(v4601)
  t507 = extract<31:24>(v4601)
  t508 = extract<23:16>(v4601)
  t509 = extract<15:8>(v4601)
  t510 = extract<63:56>(v4599)
  t511 = extract<55:48>(v4599)
  t512 = extract<47:40>(v4599)
  t513 = extract<39:32>(v4599)
  t514 = extract<31:24>(v4599)
  t515 = extract<23:16>(v4599)
  t516 = extract<15:8>(v4599)
  t517 = extract<63:56>(v4820)
  t518 = extract<55:48>(v4820)
  t519 = extract<47:40>(v4820)
  t520 = extract<39:32>(v4820)
  t521 = extract<31:24>(v4820)
  t522 = extract<23:16>(v4820)
  t523 = extract<15:8>(v4820)
  t524 = extract<63:56>(v4864)
  t525 = extract<55:48>(v4864)
  t526 = extract<47:40>(v4864)
  t527 = extract<39:32>(v4864)
  t528 = extract<31:24>(v4864)
  t529 = extract<23:16>(v4864)
  t530 = extract<15:8>(v4864)
  t531 = extract<63:56>(v5321)
  t532 = extract<55:48>(v5321)
  t533 = extract<47:40>(v5321)
  t534 = extract<39:32>(v5321)
  t535 = extract<31:24>(v5321)
  t536 = extract<23:16>(v5321)
  t537 = extract<15:8>(v5321)
  t538 = extract<63:56>(v5340)
  t539 = extract<55:48>(v5340)
  t540 = extract<47:40>(v5340)
  t541 = extract<39:32>(v5340)
  t542 = extract<31:24>(v5340)
  t543 = extract<23:16>(v5340)
  t544 = extract<15:8>(v5340)
  t545 = extract<63:56>(v5636)
  t546 = extract<55:48>(v5636)
  t547 = extract<47:40>(v5636)
  t548 = extract<39:32>(v5636)
  t549 = extract<31:24>(v5636)
  t550 = extract<23:16>(v5636)
  t551 = extract<15:8>(v5636)
  t552 = extract<63:56>(v7138)
  t553 = extract<55:48>(v7138)
  t554 = extract<47:40>(v7138)
  t555 = extract<39:32>(v7138)
  t556 = extract<31:24>(v7138)
  t557 = extract<23:16>(v7138)
  t558 = extract<15:8>(v7138)
  t559 = (extract<31:0>(v7184) & extract<31:0>(v7182))
  t560 = extract<63:56>(v7187)
  t561 = extract<55:48>(v7187)
  t562 = extract<47:40>(v7187)
  t563 = extract<39:32>(v7187)
  t564 = extract<31:24>(v7186)
  t565 = extract<23:16>(v7186)
  t566 = extract<15:8>(v7186)
  t567 = extract<63:56>(v7256)
  t568 = extract<55:48>(v7256)
  t569 = extract<47:40>(v7256)
  t570 = extract<39:32>(v7256)
  t571 = extract<31:24>(v7256)
  t572 = extract<23:16>(v7256)
  t573 = extract<15:8>(v7256)
  t574 = extract<63:56>(v7598)
  t575 = extract<55:48>(v7598)
  t576 = extract<47:40>(v7598)
  t577 = extract<39:32>(v7598)
  t578 = extract<31:24>(v7598)
  t579 = extract<23:16>(v7598)
  t580 = extract<15:8>(v7598)
  t581 = extract<31:0>(v7690)
  t582 = (v7700 & 0x17faf60d)
  t583 = (v7703 + v7703)
  t584 = extract<31:0>((v7438 + v7720))
  t585 = (v7722 & 0x3fffffff)
  t586 = -(v7711)
  t587 = (extract<31:0>(v7438) + v7735)
  t588 = (v7744 + 0x37faf60d)
  t589 = (v7753 & 0x3fffffff)
  t590 = (extract<31:0>(v7781) & 0x30dfa383)
  t591 = (v7727 - 0x37faf60d)
  t592 = (v7762 - v7727)
  t593 = (extract<31:0>(v7772) + extract<31:0>(v7811))
  t594 = extract<31:0>((v7831 + v7839))
  t595 = (v7841 & 0x3fffffff)
  t596 = (v7841 - v7788)
  t597 = (v7854 - extract<31:0>(v7828))
  t598 = (0x3fffffff & v7863)
  t599 = (v7846 - 0x386fd1c1)
  t600 = (v7830 & 0x3fffffff)
  t601 = (v7872 - v7846)
  t602 = (v7788 + extract<31:0>(v7828))
  t603 = -(v8034)
  t604 = (v8043 & 0x3fffffff)
  t605 = (((((((v7805 == 1) ? 0x1 : 0x0) & ((v7934 == 1) ? 0x1 : 0x0)) | ((v7921 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7898)) - ((((((~(v7822) & ~(v7826)) == 1) ? 0x1 : 0x0) & ((v8057 == 1) ? 0x1 : 0x0)) | (((~(v7954) & ~(v7958)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7905) & 0xb))) + 0xd)
  t606 = zext<?>(v8116)
  t607 = extract<63:56>(v8344)
  t608 = extract<55:48>(v8344)
  t609 = extract<47:40>(v8344)
  t610 = extract<39:32>(v8344)
  t611 = extract<31:24>(v8344)
  t612 = extract<23:16>(v8344)
  t613 = extract<15:8>(v8344)
  t614 = ((((v8300 == 0) ? 0x1 : 0x0) | 0x1) & 0x4d)
  t615 = zext<?>(v8395)
  t616 = extract<63:56>(v8412)
  t617 = extract<55:48>(v8412)
  t618 = extract<47:40>(v8412)
  t619 = extract<39:32>(v8412)
  t620 = extract<31:24>(v8412)
  t621 = extract<23:16>(v8412)
  t622 = extract<15:8>(v8412)
  t623 = extract<63:56>(v8445)
  t624 = extract<55:48>(v8445)
  t625 = extract<47:40>(v8445)
  t626 = extract<39:32>(v8445)
  t627 = extract<31:24>(v8445)
  t628 = extract<23:16>(v8445)
  t629 = extract<15:8>(v8445)
  t630 = extract<63:56>(v8545)
  t631 = extract<55:48>(v8545)
  t632 = extract<47:40>(v8545)
  t633 = extract<39:32>(v8545)
  t634 = extract<31:24>(v8545)
  t635 = extract<23:16>(v8545)
  t636 = extract<15:8>(v8545)
  t637 = extract<63:56>(v8879)
  t638 = extract<55:48>(v8879)
  t639 = extract<47:40>(v8879)
  t640 = extract<39:32>(v8879)
  t641 = extract<31:24>(v8879)
  t642 = extract<23:16>(v8879)
  t643 = extract<15:8>(v8879)
  t644 = extract<63:56>(v8914)
  t645 = extract<55:48>(v8914)
  t646 = extract<47:40>(v8914)
  t647 = extract<39:32>(v8914)
  t648 = extract<31:24>(v8914)
  t649 = extract<23:16>(v8914)
  t650 = extract<15:8>(v8914)
  t651 = extract<63:56>(v8962)
  t652 = extract<55:48>(v8962)
  t653 = extract<47:40>(v8962)
  t654 = extract<39:32>(v8962)
  t655 = extract<31:24>(v8962)
  t656 = extract<23:16>(v8962)
  t657 = extract<15:8>(v8962)
  t658 = extract<63:56>(v9096)
  t659 = extract<55:48>(v9096)
  t660 = extract<47:40>(v9096)
  t661 = extract<39:32>(v9096)
  t662 = extract<31:24>(v9096)
  t663 = extract<23:16>(v9096)
  t664 = extract<15:8>(v9096)
  t665 = extract<63:56>(v9197)
  t666 = extract<55:48>(v9197)
  t667 = extract<47:40>(v9197)
  t668 = extract<39:32>(v9197)
  t669 = extract<31:24>(v9197)
  t670 = extract<23:16>(v9197)
  t671 = extract<15:8>(v9197)
  t672 = extract<63:56>(v9424)
  t673 = extract<55:48>(v9424)
  t674 = extract<47:40>(v9424)
  t675 = extract<39:32>(v9424)
  t676 = extract<31:24>(v9424)
  t677 = extract<23:16>(v9424)
  t678 = extract<15:8>(v9424)
  t679 = (vip_ctx_200 + extract<7:0>(v9724))
  t680 = ((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t681 = (((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t682 = ((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t683 = (((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t684 = ((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t685 = (((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t686 = ((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t687 = (((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t688 = ((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t689 = (((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t690 = ((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t691 = (((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t692 = ((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t693 = (((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t694 = ((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t695 = (((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t696 = ((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t697 = (((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t698 = ((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t699 = (((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t700 = ((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t701 = (((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t702 = ((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t703 = (((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t704 = ((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t705 = (((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t706 = ((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t707 = (((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t708 = ((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t709 = (((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t710 = ((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t711 = (((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t712 = ((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t713 = (((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t714 = ((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t715 = (((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t716 = ((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t717 = (((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t718 = ((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t719 = (((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
  t720 = ((((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724)) + extract<7:0>(v9724))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14173a76a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142348150: mov rbp, rsp
    rbp = v2770;

    // 0x14234815a: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x142348169: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x142348171: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x142348179: mov r14, r12
    r14 = v2673;

    // 0x1423481e8: mov r12, rax
    r12 = v2935;

    // 0x14234820b: mov rdi, r9
    rdi = v2805;

    // 0x14234820e: xor rdi, rsi
    rdi = t1;

    // 0x142348211: imul rdi, rsi
    rdi = t2;

    // 0x142348215: mov rcx, rdi
    rcx = v2980;

    // 0x142348218: shr rcx, 0x3c
    rcx = t3;

    // 0x14234821c: mov r8, rdi
    r8 = v2980;

    // 0x14234821f: shr r8, 0x20
    r8 = t4;

    // 0x142348223: shr r8, cl
    r8 = t5;

    // 0x142348226: xor r8, rdi
    r8 = t6;

    // 0x142348229: mov r10, r8
    r10 = v3009;

    // 0x142348236: mov r8, r9
    r8 = v2805;

    // 0x142348239: mov r11, r9
    r11 = v2805;

    // 0x14234823c: xor r8, rdi
    r8 = t7;

    // 0x14234823f: imul r8, rdi
    r8 = t8;

    // 0x142348243: mov rcx, r8
    rcx = v3031;

    // 0x142348246: shr rcx, 0x3c
    rcx = t9;

    // 0x14234824a: mov r9, r8
    r9 = v3031;

    // 0x14234824d: shr r9, 0x20
    r9 = t10;

    // 0x142348251: shr r9, cl
    r9 = t11;

    // 0x142348254: imul r10, rsi
    r10 = t12;

    // 0x142348258: xor r9, r8
    r9 = t13;

    // 0x14234825b: imul r9, rdi
    r9 = t14;

    // 0x14234825f: xor r9, r10
    r9 = t15;

    // 0x142348262: mov rbx, r10
    rbx = v3060;

    // 0x142348272: xor rcx, r9
    rcx = t16;

    // 0x14234827c: setne r10b
    r10 = t17;

    // 0x142348291: mov rdi, r11
    rdi = v3022;

    // 0x142348294: xor rdi, rsi
    rdi = t18;

    // 0x142348297: imul rdi, rsi
    rdi = t19;

    // 0x14234829b: mov rcx, rdi
    rcx = v3135;

    // 0x14234829e: shr rcx, 0x3c
    rcx = t20;

    // 0x1423482a2: mov r8, rdi
    r8 = v3135;

    // 0x1423482a5: shr r8, 0x20
    r8 = t21;

    // 0x1423482a9: shr r8, cl
    r8 = t22;

    // 0x1423482ac: xor r8, rdi
    r8 = t23;

    // 0x1423482af: imul r8, rsi
    r8 = t24;

    // 0x1423482b3: xor r8, rbx
    r8 = t25;

    // 0x1423482c9: xor rcx, r8
    rcx = t26;

    // 0x1423482d3: setne al
    rax = t27;

    // 0x1423482e4: mov r8, r11
    r8 = v3022;

    // 0x1423482e7: xor r8, rdi
    r8 = t28;

    // 0x1423482ea: imul r8, rdi
    r8 = t29;

    // 0x1423482ee: mov rcx, r8
    rcx = v3244;

    // 0x1423482f1: shr rcx, 0x3c
    rcx = t30;

    // 0x1423482f5: mov r9, r8
    r9 = v3244;

    // 0x1423482f8: shr r9, 0x20
    r9 = t31;

    // 0x1423482fc: shr r9, cl
    r9 = t32;

    // 0x1423482ff: xor r9, r8
    r9 = t33;

    // 0x142348302: imul r9, rdi
    r9 = t34;

    // 0x142348306: xor r9, rbx
    r9 = t35;

    // 0x14234831b: sete dil
    rdi = t36;

    // 0x142348326: setne r11b
    r11 = t37;

    // 0x14234832a: mov rdx, r14
    rdx = v2809;

    // 0x14234832d: mov rcx, qword ptr [r14 + 0x170]
    rcx = v2049;

    // 0x14234833e: mov r9, rcx
    r9 = v3332;

    // 0x142348341: mov r14, rcx
    r14 = v3332;

    // 0x142348344: xor r9, r8
    r9 = t38;

    // 0x142348347: imul r9, r8
    r9 = t39;

    // 0x14234834b: mov rcx, r9
    rcx = v3347;

    // 0x14234834e: shr rcx, 0x3c
    rcx = t40;

    // 0x142348352: mov rdi, r9
    rdi = v3347;

    // 0x142348355: shr rdi, 0x20
    rdi = t41;

    // 0x142348359: shr rdi, cl
    rdi = t42;

    // 0x14234835c: xor rdi, r9
    rdi = t43;

    // 0x142348369: mov rbx, r14
    rbx = v3338;

    // 0x14234836c: xor rbx, r9
    rbx = t44;

    // 0x14234836f: imul rbx, r9
    rbx = t45;

    // 0x142348373: mov rcx, rbx
    rcx = v3394;

    // 0x142348376: shr rcx, 0x3c
    rcx = t46;

    // 0x14234837a: mov r15, rbx
    r15 = v3394;

    // 0x14234837d: shr r15, 0x20
    r15 = t47;

    // 0x142348381: shr r15, cl
    r15 = t48;

    // 0x142348384: imul rdi, r8
    rdi = t49;

    // 0x142348388: xor r15, rbx
    r15 = t50;

    // 0x14234838b: imul r15, r9
    r15 = t51;

    // 0x14234838f: xor rdi, r15
    rdi = t52;

    // 0x14234839c: mov r9, r14
    r9 = v3338;

    // 0x1423483a6: xor r9, r8
    r9 = t53;

    // 0x1423483a9: imul r9, r8
    r9 = t54;

    // 0x1423483ad: mov rcx, r9
    rcx = v3467;

    // 0x1423483b0: shr rcx, 0x3c
    rcx = t55;

    // 0x1423483b4: mov rbx, r9
    rbx = v3467;

    // 0x1423483b7: shr rbx, 0x20
    rbx = t56;

    // 0x1423483bb: shr rbx, cl
    rbx = t57;

    // 0x1423483c8: xor rcx, rdi
    rcx = t58;

    // 0x1423483d2: xor rbx, r9
    rbx = t59;

    // 0x1423483d5: imul rbx, r8
    rbx = t60;

    // 0x1423483d9: xor rbx, r15
    rbx = t61;

    // 0x1423483ed: xor rdi, rbx
    rdi = t62;

    // 0x142348405: or rcx, rdi
    rcx = t63;

    // 0x142348408: sete bl
    rbx = t64;

    // 0x142348415: mov r8, r14
    r8 = v3338;

    // 0x142348418: xor r8, rdi
    r8 = t65;

    // 0x14234841b: imul r8, rdi
    r8 = t66;

    // 0x14234841f: mov rcx, r8
    rcx = v3616;

    // 0x142348422: shr rcx, 0x3c
    rcx = t67;

    // 0x142348426: mov r9, r8
    r9 = v3616;

    // 0x142348429: shr r9, 0x20
    r9 = t68;

    // 0x14234842d: shr r9, cl
    r9 = t69;

    // 0x142348430: xor r9, r8
    r9 = t70;

    // 0x142348433: imul r9, rdi
    r9 = t71;

    // 0x14234843c: xor r9, r15
    r9 = t72;

    // 0x142348449: xor rdi, r9
    rdi = t73;

    // 0x142348458: sete dil
    rdi = t74;

    // 0x142348465: mov rcx, qword ptr [rdx + 0x88]
    rcx = v2058;

    // 0x14234847d: mov r8, rcx
    r8 = v3716;

    // 0x142348480: mov r15, rcx
    r15 = v3716;

    // 0x142348483: xor r8, rdi
    r8 = t75;

    // 0x142348486: imul r8, rdi
    r8 = t76;

    // 0x14234848a: mov rcx, r8
    rcx = v3742;

    // 0x14234848d: shr rcx, 0x3c
    rcx = t77;

    // 0x142348491: mov rax, r8
    rax = v3742;

    // 0x142348494: shr rax, 0x20
    rax = t78;

    // 0x142348498: shr rax, cl
    rax = t79;

    // 0x1423484a5: mov rbx, r15
    rbx = v3733;

    // 0x1423484a8: xor rbx, r9
    rbx = t80;

    // 0x1423484ab: imul rbx, r9
    rbx = t81;

    // 0x1423484af: mov rcx, rbx
    rcx = v3782;

    // 0x1423484b2: shr rcx, 0x3c
    rcx = t82;

    // 0x1423484b6: mov r14, rbx
    r14 = v3782;

    // 0x1423484b9: shr r14, 0x20
    r14 = t83;

    // 0x1423484bd: shr r14, cl
    r14 = t84;

    // 0x1423484c0: xor rax, r8
    rax = t85;

    // 0x1423484c3: imul rax, rdi
    rax = t86;

    // 0x1423484c7: xor r14, rbx
    r14 = t87;

    // 0x1423484ca: imul r14, r9
    r14 = t88;

    // 0x1423484ce: xor r14, rax
    r14 = t89;

    // 0x1423484db: xor rdi, r14
    rdi = t90;

    // 0x1423484ef: mov r9, r15
    r9 = v3733;

    // 0x1423484f2: xor r9, r8
    r9 = t91;

    // 0x1423484f5: imul r9, r8
    r9 = t92;

    // 0x1423484f9: mov rcx, r9
    rcx = v3871;

    // 0x1423484fc: shr rcx, 0x3c
    rcx = t93;

    // 0x142348500: mov rbx, r9
    rbx = v3871;

    // 0x142348503: shr rbx, 0x20
    rbx = t94;

    // 0x142348507: shr rbx, cl
    rbx = t95;

    // 0x14234850a: xor rbx, r9
    rbx = t96;

    // 0x14234850d: imul rbx, r8
    rbx = t97;

    // 0x142348511: xor rbx, rax
    rbx = t98;

    // 0x142348525: xor r8, rbx
    r8 = t99;

    // 0x142348532: mov rbx, r15
    rbx = v3733;

    // 0x142348535: xor rbx, r9
    rbx = t100;

    // 0x142348538: imul rbx, r9
    rbx = t101;

    // 0x14234853c: mov rcx, rbx
    rcx = v3949;

    // 0x14234853f: shr rcx, 0x3c
    rcx = t102;

    // 0x142348543: mov r14, rbx
    r14 = v3949;

    // 0x142348546: shr r14, 0x20
    r14 = t103;

    // 0x14234854a: shr r14, cl
    r14 = t104;

    // 0x14234854d: or r8, rdi
    r8 = t105;

    // 0x142348550: xor r14, rbx
    r14 = t106;

    // 0x142348553: imul r14, r9
    r14 = t107;

    // 0x142348557: xor r14, rax
    r14 = t108;

    // 0x142348564: xor rcx, r14
    rcx = t109;

    // 0x14234856a: mov r12, qword ptr [rbp - 0x10]
    r12 = v2956;

    // 0x142348573: or rcx, r8
    rcx = t110;

    // 0x142348576: sete sil
    rsi = t111;

    // 0x14234857a: mov rdx, qword ptr [rdx + 8]
    rdx = v2048;

    // 0x142348588: mov rbx, rdx
    rbx = v4039;

    // 0x14234858b: xor rbx, r8
    rbx = t112;

    // 0x14234858e: imul rbx, r8
    rbx = t113;

    // 0x142348592: mov rcx, rbx
    rcx = v4052;

    // 0x142348595: shr rcx, 0x3c
    rcx = t114;

    // 0x142348599: mov r9, rbx
    r9 = v4052;

    // 0x14234859c: shr r9, 0x20
    r9 = t115;

    // 0x1423485a0: shr r9, cl
    r9 = t116;

    // 0x1423485ad: mov r15, rdx
    r15 = v4039;

    // 0x1423485b0: xor r15, r14
    r15 = t117;

    // 0x1423485b3: imul r15, r14
    r15 = t118;

    // 0x1423485b7: mov rcx, r15
    rcx = v4092;

    // 0x1423485ba: shr rcx, 0x3c
    rcx = t119;

    // 0x1423485be: mov rax, r15
    rax = v4092;

    // 0x1423485c1: shr rax, 0x20
    rax = t120;

    // 0x1423485c5: shr rax, cl
    rax = t121;

    // 0x1423485c8: xor r9, rbx
    r9 = t122;

    // 0x1423485cb: imul r9, r8
    r9 = t123;

    // 0x1423485cf: xor rax, r15
    rax = t124;

    // 0x1423485d2: imul rax, r14
    rax = t125;

    // 0x1423485d6: xor r9, rax
    r9 = t126;

    // 0x1423485d9: mov r15, rax
    r15 = v4139;

    // 0x1423485e6: xor r8, r9
    r8 = t127;

    // 0x1423485f3: mov rax, rdx
    rax = v4039;

    // 0x1423485fd: mov rbx, rdx
    rbx = v4039;

    // 0x142348600: xor rbx, r9
    rbx = t128;

    // 0x142348603: imul rbx, r9
    rbx = t129;

    // 0x142348607: mov rcx, rbx
    rcx = v4185;

    // 0x14234860a: shr rcx, 0x3c
    rcx = t130;

    // 0x14234860e: mov r14, rbx
    r14 = v4185;

    // 0x142348611: shr r14, 0x20
    r14 = t131;

    // 0x142348615: shr r14, cl
    r14 = t132;

    // 0x142348618: xor r14, rbx
    r14 = t133;

    // 0x14234861b: imul r14, r9
    r14 = t134;

    // 0x14234861f: xor r14, r15
    r14 = t135;

    // 0x142348622: mov rdx, r15
    rdx = v4150;

    // 0x142348636: xor r9, r14
    r9 = t136;

    // 0x142348643: mov r14, rax
    r14 = v4163;

    // 0x142348646: xor r14, rbx
    r14 = t137;

    // 0x142348649: imul r14, rbx
    r14 = t138;

    // 0x14234864d: mov rcx, r14
    rcx = v4265;

    // 0x142348650: shr rcx, 0x3c
    rcx = t139;

    // 0x142348654: mov r15, r14
    r15 = v4265;

    // 0x142348657: shr r15, 0x20
    r15 = t140;

    // 0x14234865b: shr r15, cl
    r15 = t141;

    // 0x14234865e: or r9, r8
    r9 = t142;

    // 0x142348661: xor r15, r14
    r15 = t143;

    // 0x142348664: imul r15, rbx
    r15 = t144;

    // 0x142348668: xor r15, rdx
    r15 = t145;

    // 0x142348675: xor r8, r15
    r8 = t146;

    // 0x142348678: mov r14, rsi
    r14 = v4037;

    // 0x142348682: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2842;

    // 0x14234868d: or r8, r9
    r8 = t147;

    // 0x142348690: sete bl
    rbx = t148;

    // 0x142348693: or r11, qword ptr [rbp - 0x18]
    r11 = t149;

    // 0x142348697: or r10, r11
    r10 = t150;

    // 0x1423486b8: or rsi, rax
    rsi = v4420;

    // 0x1423486c2: mov rcx, rsi
    rcx = v4433;

    // 0x1423486c5: or rcx, qword ptr [rbp - 0x58]
    rcx = v3578;

    // 0x1423486c9: mov rax, r14
    rax = v4330;

    // 0x1423486cc: or rax, rbx
    rax = v4389;

    // 0x1423486d3: or rcx, rax
    rcx = v4462;

    // 0x1423486dd: or r10, qword ptr [rbp - 0x50]
    r10 = v4382;

    // 0x1423486e1: or r10, rcx
    r10 = v4498;

    // 0x1423486ee: imul rcx, r10
    rcx = t151;

    // 0x1423486fc: add rsi, rcx
    rsi = t152;

    // 0x1423486ff: mov rax, qword ptr [rbp - 0x110]
    rax = v3330;

    // 0x142348715: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x142348723: mov rbx, qword ptr [rax + 0x50]
    rbx = v2054;

    // 0x14234872e: mov rdi, qword ptr [rax + 0xc0]
    rdi = v2390;

    // 0x14234873c: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2406;

    // 0x14234874a: mov r10, qword ptr [rax + 0xf8]
    r10 = v2053;

    // 0x142348751: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x142348758: mov r8, qword ptr [rax + 0x120]
    r8 = v2057;

    // 0x142348774: mov rsi, qword ptr [rax + 0x150]
    rsi = v2403;

    // 0x142348782: mov r11, qword ptr [rax + 0x30]
    r11 = v2050;

    // 0x142348786: mov r9, qword ptr [rax + 0xe8]
    r9 = v2051;

    // 0x142348794: mov rax, qword ptr [rbp - 0x38]
    rax = v2903;

    // 0x1423487a9: mov r15, qword ptr [rbp - 0x40]
    r15 = v2857;

    // 0x142348830: mov rax, qword ptr [rbp - 0xf0]
    rax = v3733;

    // 0x14234885c: mov rax, qword ptr [rbp - 0xf8]
    rax = v3022;

    // 0x1423488fe: mov rsi, rdi
    rsi = v4573;

    // 0x142348918: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2792;

    // 0x1423489d0: mov rsi, rcx
    rsi = v5241;

    // 0x1423489f0: mov rbx, rcx
    rbx = v5270;

    // 0x142348a15: add r11, rcx
    r11 = v4642;

    // 0x142348a1f: add r9, rcx
    r9 = v4644;

    // 0x142348a49: mov r8, rdx
    r8 = v4348;

    // 0x142348a63: mov rsi, rdi
    rsi = v5057;

    // 0x142348ab7: add rdi, rcx
    rdi = v5454;

    // 0x142348adf: sub rax, rdx
    rax = v5556;

    // 0x142348af2: add rdi, rdx
    rdi = v5582;

    // 0x142348af9: add rdi, rcx
    rdi = v5590;

    // 0x142348b0f: mov rcx, r10
    rcx = v4599;

    // 0x142348b12: and rcx, rax
    rcx = t153;

    // 0x142348b1c: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4586;

    // 0x142348b23: mov rdx, r12
    rdx = v5654;

    // 0x142348b29: mov r15, r10
    r15 = v4599;

    // 0x142348b2c: shr r15, 0x1e
    r15 = t154;

    // 0x142348b30: and r15, rax
    r15 = t155;

    // 0x142348b3a: mov rsi, rcx
    rsi = v5636;

    // 0x142348b4c: mov r8, r15
    r8 = v5674;

    // 0x142348b5b: add r8, rsi
    r8 = v5708;

    // 0x142348b5e: mov r10, rcx
    r10 = v5636;

    // 0x142348b6d: add r10, r8
    r10 = v5747;

    // 0x142348b73: mov r13, r14
    r13 = v4558;

    // 0x142348b84: mov rax, r14
    rax = v4558;

    // 0x142348b8b: mov r11, r10
    r11 = v5779;

    // 0x142348b91: mov r14, r10
    r14 = v5779;

    // 0x142348bbe: mov rax, r13
    rax = v5789;

    // 0x142348c08: mov rbx, r13
    rbx = v5789;

    // 0x142348c12: mov rdx, r13
    rdx = v5789;

    // 0x142348c40: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4599;

    // 0x142348c47: shr rcx, 0x3c
    rcx = t156;

    // 0x142348c52: mov rax, qword ptr [rbp - 0xe0]
    rax = v4586;

    // 0x142348c64: mov rdx, r11
    rdx = v5867;

    // 0x142348c6b: mov r12, qword ptr [rbp - 0x60]
    r12 = v5757;

    // 0x142348c73: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5725;

    // 0x142348c7e: mov rsi, qword ptr [rbp - 0x158]
    rsi = v5849;

    // 0x142348cab: mov rcx, rbx
    rcx = v6034;

    // 0x142348cc8: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5359;

    // 0x142348cd9: mov r11, qword ptr [rbp - 0x78]
    r11 = v5433;

    // 0x142348cdd: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5395;

    // 0x142348d33: mov r14, qword ptr [rbp - 0x108]
    r14 = v2807;

    // 0x142348d40: mov rdi, rcx
    rdi = v6438;

    // 0x142348d76: lea rax, [rcx + rdi]
    rax = v6464;

    // 0x142348d7a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4573;

    // 0x142348d87: mov rsi, r11
    rsi = v6319;

    // 0x142348d8d: sub rsi, rcx
    rsi = v6532;

    // 0x142348d90: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2956;

    // 0x142348d98: add rax, rdx
    rax = v6510;

    // 0x142348d9b: sub rsi, rdx
    rsi = v6540;

    // 0x142348da3: add rsi, rax
    rsi = v6554;

    // 0x142348db0: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5602;

    // 0x142348dcd: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2792;

    // 0x142348dd4: mov rdi, r9
    rdi = v6307;

    // 0x142348dda: mov rcx, rdi
    rcx = v6619;

    // 0x142348df0: imul rdx, rax
    rdx = v6639;

    // 0x142348e0e: mov rcx, rdi
    rcx = v6619;

    // 0x142348e21: imul rdx, rax
    rdx = v6701;

    // 0x142348e3c: mov rcx, rdi
    rcx = v6619;

    // 0x142348e4f: imul rdx, rax
    rdx = v6761;

    // 0x142348e6a: mov rcx, rdi
    rcx = v6619;

    // 0x142348e7d: imul rdx, rax
    rdx = v6821;

    // 0x142348e94: mov rcx, rdi
    rcx = v6619;

    // 0x142348ea7: imul rdx, rax
    rdx = v6870;

    // 0x142348ec2: mov rcx, rdi
    rcx = v6619;

    // 0x142348ed5: imul rdx, rax
    rdx = v6930;

    // 0x142348ef3: mov rcx, rdi
    rcx = v6619;

    // 0x142348f06: imul rdx, rax
    rdx = v6990;

    // 0x142348f31: imul rcx, rax
    rcx = v7048;

    // 0x142348f49: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3022;

    // 0x142348f50: xor rdx, rax
    rdx = t157;

    // 0x142348f53: imul rdx, rax
    rdx = t158;

    // 0x142348f57: mov rcx, rdx
    rcx = v7098;

    // 0x142348f5a: shr rcx, 0x3c
    rcx = t159;

    // 0x142348f5e: mov rsi, rdx
    rsi = v7098;

    // 0x142348f61: shr rsi, 0x20
    rsi = t160;

    // 0x142348f65: shr rsi, cl
    rsi = t161;

    // 0x142348f68: xor rsi, rdx
    rsi = t162;

    // 0x142348f6b: imul rsi, rax
    rsi = t163;

    // 0x142348f6f: xor rsi, qword ptr [rbp - 0xb8]
    rsi = t164;

    // 0x142348f84: add rax, rsi
    rax = t165;

    // 0x142348f89: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3202;

    // 0x142348f90: or rdx, qword ptr [rbp - 0xc8]
    rdx = t166;

    // 0x142348f97: sete cl
    rcx = t167;

    // 0x142348f9a: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3315;

    // 0x142348fa1: and edi, ecx
    rdi = t168;

    // 0x142348fb4: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3338;

    // 0x142348fbb: xor rsi, rdx
    rsi = t169;

    // 0x142348fbe: imul rsi, rdx
    rsi = t170;

    // 0x142348fc2: mov rcx, rsi
    rcx = v7216;

    // 0x142348fc5: shr rcx, 0x3c
    rcx = t171;

    // 0x142348fc9: mov r8, rsi
    r8 = v7216;

    // 0x142348fcc: shr r8, 0x20
    r8 = t172;

    // 0x142348fd0: shr r8, cl
    r8 = t173;

    // 0x142348fd3: xor r8, rsi
    r8 = t174;

    // 0x142348fd6: imul r8, rdx
    r8 = t175;

    // 0x142348fda: xor r8, qword ptr [rbp - 0xb0]
    r8 = t176;

    // 0x142348fe1: mov rcx, r8
    rcx = v7256;

    // 0x142348fe8: imul rax, rdi
    rax = t177;

    // 0x142348ff6: sub rdx, rax
    rdx = t178;

    // 0x142348ff9: mov r11, qword ptr [rbp - 0x58]
    r11 = v3578;

    // 0x142349001: add rdx, rax
    rdx = v7276;

    // 0x142349004: sub rcx, rdx
    rcx = t179;

    // 0x142349011: add rax, rcx
    rax = t180;

    // 0x14234901e: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3733;

    // 0x142349025: xor rdi, rsi
    rdi = t181;

    // 0x142349028: imul rdi, rsi
    rdi = t182;

    // 0x14234902c: mov rcx, rdi
    rcx = v7333;

    // 0x14234902f: shr rcx, 0x3c
    rcx = t183;

    // 0x142349033: mov r8, rdi
    r8 = v7333;

    // 0x142349036: shr r8, 0x20
    r8 = t184;

    // 0x14234903a: shr r8, cl
    r8 = t185;

    // 0x14234903d: mov r10, qword ptr [rbp - 0x50]
    r10 = v3698;

    // 0x142349045: add rax, rdx
    rax = v7296;

    // 0x142349048: xor r8, rdi
    r8 = t186;

    // 0x14234904b: imul r8, rsi
    r8 = t187;

    // 0x14234904f: xor r8, qword ptr [rbp - 0xa8]
    r8 = t188;

    // 0x142349060: sub rdx, rax
    rdx = t189;

    // 0x142349063: mov r15, qword ptr [rbp - 0x180]
    r15 = v4407;

    // 0x14234906e: sub r8, rax
    r8 = t190;

    // 0x142349071: sub r8, rdx
    r8 = v7410;

    // 0x14234907e: add rsi, r8
    rsi = t191;

    // 0x14234908b: mov rbx, qword ptr [rbp - 0x120]
    rbx = v4039;

    // 0x142349092: mov r8, rbx
    r8 = v7438;

    // 0x142349095: xor r8, rdi
    r8 = t192;

    // 0x142349098: imul r8, rdi
    r8 = t193;

    // 0x14234909c: mov rcx, r8
    rcx = v7449;

    // 0x14234909f: shr rcx, 0x3c
    rcx = t194;

    // 0x1423490a3: mov r9, r8
    r9 = v7449;

    // 0x1423490a6: shr r9, 0x20
    r9 = t195;

    // 0x1423490aa: shr r9, cl
    r9 = t196;

    // 0x1423490ad: xor r9, r8
    r9 = t197;

    // 0x1423490b0: imul r9, rdi
    r9 = t198;

    // 0x1423490b4: xor r9, qword ptr [rbp - 0xa0]
    r9 = t199;

    // 0x1423490bb: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4330;

    // 0x1423490c7: add rcx, rax
    rcx = v7368;

    // 0x1423490ca: sub r9, rax
    r9 = t200;

    // 0x1423490cd: sub r9, rdx
    r9 = v7512;

    // 0x1423490d0: sub r9, rsi
    r9 = v7520;

    // 0x1423490dd: sub rax, rcx
    rax = t201;

    // 0x1423490e8: sub r9, rax
    r9 = v7528;

    // 0x1423490f5: add rdx, r9
    rdx = t202;

    // 0x1423490f8: add rcx, qword ptr [rbp - 0x140]
    rcx = t203;

    // 0x1423490ff: add rcx, rax
    rcx = v7568;

    // 0x14234910c: add rax, rcx
    rax = t204;

    // 0x142349117: add rax, rdx
    rax = v7586;

    // 0x14234911e: mov rcx, rdi
    rcx = v7496;

    // 0x142349121: or rcx, r15
    rcx = v7404;

    // 0x142349133: mov rax, r11
    rax = v7290;

    // 0x142349136: or rax, r10
    rax = v7362;

    // 0x14234913d: mov r10, rax
    r10 = v7652;

    // 0x142349140: or r10, rcx
    r10 = v7619;

    // 0x14234914a: mov r9, rbx
    r9 = v7438;

    // 0x14234914d: mov rax, qword ptr [rbp - 0x28]
    rax = v5302;

    // 0x142349151: lea r13, [rax + rbx]
    r13 = v7438;

    // 0x142349159: mov eax, r9d
    rax = t205;

    // 0x14234915c: and eax, 0x17faf60d
    rax = t206;

    // 0x142349161: add eax, eax
    rax = t207;

    // 0x142349168: lea edi, [rbx + rsi]
    rdi = t208;

    // 0x142349171: and edi, r8d
    rdi = t209;

    // 0x142349174: neg eax
    rax = t210;

    // 0x142349176: add ebx, eax
    rbx = t211;

    // 0x142349178: add ebx, 0x37faf60d
    rbx = t212;

    // 0x14234917e: and ebx, r8d
    rbx = t213;

    // 0x142349181: mov rdx, r9
    rdx = v7690;

    // 0x142349184: shr rdx, 0x1e
    rdx = t214;

    // 0x142349188: mov rcx, r9
    rcx = v7690;

    // 0x14234918b: shr rcx, 0x1d
    rcx = t215;

    // 0x14234918f: and ecx, 0x30dfa383
    rcx = t216;

    // 0x14234919a: setb r15b
    r15 = t217;

    // 0x1423491a2: seta al
    rax = t218;

    // 0x1423491a5: add edx, r15d
    rdx = t219;

    // 0x1423491ae: lea esi, [rdx + r11]
    rsi = t220;

    // 0x1423491b2: mov edi, esi
    rdi = t220;

    // 0x1423491b4: and edi, r8d
    rdi = t221;

    // 0x1423491b7: sub esi, ecx
    rsi = t222;

    // 0x1423491b9: sub esi, eax
    rsi = t223;

    // 0x1423491bb: and r8d, esi
    r8 = t224;

    // 0x1423491be: shl rsi, 0x1e
    rsi = t225;

    // 0x1423491c2: or rbx, rsi
    rbx = t226;

    // 0x1423491c5: mov rsi, r9
    rsi = v7690;

    // 0x1423491c8: mov r14, r9
    r14 = v7690;

    // 0x1423491cb: shr r14, 0x3c
    r14 = t227;

    // 0x1423491cf: shr rsi, 0x3b
    rsi = t228;

    // 0x1423491d3: and sil, 0xb
    rsi = t229;

    // 0x1423491da: setb r11b
    r11 = t230;

    // 0x1423491e4: sete dl
    rdx = t231;

    // 0x1423491e7: and r15b, dl
    r15 = t232;

    // 0x1423491ea: or r15b, r11b
    r15 = t233;

    // 0x1423491fa: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6661;

    // 0x142349201: mov rdx, qword ptr [rdx + rdi]
    rdx = v6319;

    // 0x142349216: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6721;

    // 0x14234921a: mov rdx, qword ptr [rdx + rdi]
    rdx = v6319;

    // 0x14234922f: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6781;

    // 0x142349233: mov rdx, qword ptr [rdx + rdi]
    rdx = v6319;

    // 0x142349248: mov rdx, qword ptr [rdx + r12]
    rdx = v6319;

    // 0x14234925d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6890;

    // 0x142349261: mov rdi, qword ptr [rdx + rdi]
    rdi = v6319;

    // 0x142349265: seta dl
    rdx = t234;

    // 0x142349268: add ecx, eax
    rcx = t235;

    // 0x14234926a: neg ecx
    rcx = t236;

    // 0x142349272: sete cl
    rcx = t237;

    // 0x142349275: and al, cl
    rax = t238;

    // 0x142349277: or al, dl
    rax = t239;

    // 0x142349279: add al, sil
    rax = t240;

    // 0x14234927c: add r15b, r14b
    r15 = t241;

    // 0x14234927f: sub r15b, al
    r15 = t242;

    // 0x14234928c: and rbx, rax
    rbx = t243;

    // 0x14234928f: add r15b, 0xd
    r15 = t244;

    // 0x142349293: movzx eax, r15b
    rax = t245;

    // 0x142349297: shl rax, 0x3c
    rax = t246;

    // 0x14234929b: or rbx, rax
    rbx = t247;

    // 0x1423492a8: imul rax, rbx
    rax = t248;

    // 0x1423492ac: add rax, qword ptr [rbp - 0x28]
    rax = v8136;

    // 0x1423492b0: sub rax, r10
    rax = v8140;

    // 0x1423492b3: mov r15, qword ptr [rbp - 0x130]
    r15 = v4420;

    // 0x1423492be: sub r13, r10
    r13 = v7694;

    // 0x1423492c1: sub r13, rax
    r13 = v8162;

    // 0x1423492d2: add r10, r8
    r10 = v8180;

    // 0x1423492d5: add r10, rax
    r10 = v8158;

    // 0x1423492d8: mov rbx, qword ptr [rbp - 0x118]
    rbx = v4389;

    // 0x1423492e3: add r10, r13
    r10 = v8206;

    // 0x1423492e6: mov rax, qword ptr [rbp - 0x198]
    rax = v4480;

    // 0x1423492ed: or rax, qword ptr [rbp - 0x50]
    rax = v3698;

    // 0x1423492f9: mov rdx, rax
    rdx = v8227;

    // 0x1423492fc: mov r13, qword ptr [rbp - 0x18]
    r13 = v4462;

    // 0x142349300: or r13, qword ptr [rbp - 0x1a8]
    r13 = v4433;

    // 0x14234930b: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v3674;

    // 0x142349312: or rcx, qword ptr [rbp - 0x1d0]
    rcx = t249;

    // 0x142349319: add rdx, r8
    rdx = v8180;

    // 0x14234931c: mov rsi, qword ptr [rbp - 0x178]
    rsi = v5789;

    // 0x142349323: mov r14, rdi
    r14 = v8030;

    // 0x142349333: mov r9b, byte ptr [rbp - 0x40]
    r9 = t250;

    // 0x14234933a: or rcx, qword ptr [rbp - 0xd0]
    rcx = t251;

    // 0x14234934b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6950;

    // 0x142349352: mov rcx, qword ptr [rcx + rdi]
    rcx = v6319;

    // 0x142349367: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7010;

    // 0x14234936b: mov rdi, qword ptr [rcx + rdi]
    rdi = v6319;

    // 0x142349379: mov r12, qword ptr [rbp - 0x70]
    r12 = v7068;

    // 0x14234937d: mov rcx, qword ptr [rcx + r12]
    rcx = v6319;

    // 0x142349385: mov r12, qword ptr [rbp - 0x110]
    r12 = v3330;

    // 0x14234938c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7598;

    // 0x14234939e: setne dl
    rdx = t252;

    // 0x1423493a1: or dl, r9b
    rdx = t253;

    // 0x1423493a4: and dl, al
    rdx = t254;

    // 0x1423493a6: movzx edx, dl
    rdx = t255;

    // 0x1423493a9: mov r9, rdx
    r9 = v8397;

    // 0x1423493ac: or r9, r13
    r9 = v8399;

    // 0x1423493af: imul rsi, r9
    rsi = t256;

    // 0x1423493b3: add rsi, r14
    rsi = t257;

    // 0x1423493bb: mov rax, qword ptr [rbp - 0x1a0]
    rax = v4560;

    // 0x1423493c2: sub rax, rdi
    rax = t258;

    // 0x1423493c5: imul rax, r9
    rax = t259;

    // 0x1423493c9: add rax, rdi
    rax = t260;

    // 0x1423493d1: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3733;

    // 0x1423493d8: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8013;

    // 0x1423493df: sub rsi, rcx
    rsi = t261;

    // 0x1423493e2: or rdx, qword ptr [rbp - 0x48]
    rdx = v8397;

    // 0x1423493e6: mov rax, rsi
    rax = v8468;

    // 0x1423493e9: mov rdi, rsi
    rdi = v8468;

    // 0x1423493ec: imul rax, rdx
    rax = t262;

    // 0x1423493f0: mov r10, qword ptr [rbp - 0x120]
    r10 = v4039;

    // 0x1423493f7: sub r10, rcx
    r10 = t263;

    // 0x1423493fa: lea rsi, [rax + rcx]
    rsi = t264;

    // 0x1423493fe: sub r10, rax
    r10 = t265;

    // 0x142349401: sub rdi, rax
    rdi = t266;

    // 0x142349408: add rsi, r10
    rsi = v8501;

    // 0x14234940b: mov rax, rdi
    rax = v8511;

    // 0x14234940e: sub rax, r10
    rax = v8531;

    // 0x142349415: add rax, rsi
    rax = v8523;

    // 0x14234942a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2792;

    // 0x14234944d: or rax, rbx
    rax = v8591;

    // 0x142349450: imul rax, rsi
    rax = v8574;

    // 0x14234948c: mov r13, qword ptr [rbp - 0xb0]
    r13 = v7672;

    // 0x142349493: mov rsi, r13
    rsi = v8658;

    // 0x142349496: mov r10, qword ptr [rbp - 0x190]
    r10 = v5340;

    // 0x1423494a1: sub rax, rsi
    rax = v8650;

    // 0x1423494b1: mov rax, r10
    rax = v8662;

    // 0x1423494b4: sub rax, rsi
    rax = v8686;

    // 0x1423494b7: add rsi, r8
    rsi = v8180;

    // 0x1423494be: mov r14, r15
    r14 = v8156;

    // 0x1423494c1: sub rax, rdi
    rax = v8688;

    // 0x1423494c4: add rsi, rdi
    rsi = v8704;

    // 0x1423494cb: add rsi, rax
    rsi = v8726;

    // 0x1423494d6: mov r8, qword ptr [rbp - 0x98]
    r8 = v6438;

    // 0x1423494dd: mov rsi, r8
    rsi = v8749;

    // 0x1423494e0: mov r11, qword ptr [rbp - 0xe8]
    r11 = v7187;

    // 0x1423494e7: imul rsi, r11
    rsi = t267;

    // 0x1423494f5: imul rax, rsi
    rax = t268;

    // 0x142349503: imul rdi, rsi
    rdi = t269;

    // 0x142349507: add rax, r8
    rax = t270;

    // 0x14234950a: sub rdi, r8
    rdi = t271;

    // 0x14234950d: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4586;

    // 0x142349514: add r8, rdi
    r8 = v8779;

    // 0x142349525: add rsi, rdi
    rsi = t272;

    // 0x142349528: mov rdi, r8
    rdi = v8789;

    // 0x14234952b: mov r10, r8
    r10 = v8789;

    // 0x142349532: sub rsi, rdi
    rsi = v8803;

    // 0x14234953f: add r8, rsi
    r8 = t273;

    // 0x142349542: add rax, rdi
    rax = v8771;

    // 0x142349545: mov rsi, r10
    rsi = v8813;

    // 0x142349548: sub rsi, rdi
    rsi = v8845;

    // 0x14234954f: add rax, r8
    rax = v8837;

    // 0x142349552: sub rsi, r8
    rsi = v8847;

    // 0x142349559: add rsi, rax
    rsi = v8859;

    // 0x142349564: mov rax, qword ptr [rbp - 0x128]
    rax = v4599;

    // 0x14234956b: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v8306;

    // 0x142349572: sub rax, rsi
    rax = t274;

    // 0x142349575: imul rax, r9
    rax = t275;

    // 0x142349579: add rax, rsi
    rax = t276;

    // 0x142349584: mov rax, qword ptr [rbp - 0x1b8]
    rax = v4530;

    // 0x142349593: mov rax, qword ptr [rbp - 0x1b0]
    rax = v4603;

    // 0x14234959a: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7981;

    // 0x1423495a1: sub rax, rsi
    rax = t277;

    // 0x1423495a4: imul rax, r9
    rax = t278;

    // 0x1423495a8: add rax, rsi
    rax = t279;

    // 0x1423495bd: mov rdi, r11
    rdi = v8753;

    // 0x1423495c0: imul rax, r11
    rax = t280;

    // 0x1423495ce: imul rsi, r11
    rsi = t281;

    // 0x1423495d2: mov r11, qword ptr [rbp - 0x1d8]
    r11 = v4616;

    // 0x1423495eb: add r8, r11
    r8 = v8995;

    // 0x14234960a: add r10, r11
    r10 = v9023;

    // 0x14234960d: mov r15, qword ptr [rbp - 0x58]
    r15 = v7652;

    // 0x142349615: add r8, r10
    r8 = v9037;

    // 0x142349618: sub r11, r10
    r11 = v9023;

    // 0x142349620: add r11, r8
    r11 = v9041;

    // 0x14234962b: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v4629;

    // 0x142349632: mov r8, qword ptr [rbp - 0xc0]
    r8 = v7964;

    // 0x142349639: sub rdi, r8
    rdi = t282;

    // 0x14234963c: imul rdi, r9
    rdi = t283;

    // 0x142349640: add rdi, r8
    rdi = t284;

    // 0x14234964b: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3022;

    // 0x142349652: mov r10, qword ptr [rbp - 0xc8]
    r10 = v7998;

    // 0x142349659: sub r9, r10
    r9 = t285;

    // 0x14234965c: imul rdx, r9
    rdx = t286;

    // 0x142349671: sub rdi, rdx
    rdi = t287;

    // 0x14234967e: add r8, rdi
    r8 = t288;

    // 0x142349681: lea rdi, [rdx + r10]
    rdi = t289;

    // 0x142349685: sub r9, rdx
    r9 = t290;

    // 0x14234968c: add rdi, r8
    rdi = v9163;

    // 0x14234968f: sub r9, r8
    r9 = v9165;

    // 0x142349696: add r9, rdi
    r9 = v9177;

    // 0x1423496ab: mov r11, qword ptr [rbp - 0x108]
    r11 = v2807;

    // 0x1423496b5: mov r8, qword ptr [rbp - 0x148]
    r8 = v3338;

    // 0x1423496bc: sub r8, rdx
    r8 = t291;

    // 0x1423496c9: add rdi, r8
    rdi = t292;

    // 0x1423496e1: sub r8, r13
    r8 = v9257;

    // 0x1423496f1: sub rdi, r13
    rdi = v9239;

    // 0x1423496f4: add r13, rdx
    r13 = v9220;

    // 0x1423496fb: sub rdi, r9
    rdi = v9283;

    // 0x1423496fe: add r13, r9
    r13 = v9291;

    // 0x142349712: add rdx, rdi
    rdx = v9321;

    // 0x14234971d: mov r10, qword ptr [rbp - 0x140]
    r10 = v4545;

    // 0x142349724: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7138;

    // 0x142349728: lea rdx, [r10 + rcx]
    rdx = t293;

    // 0x14234972c: mov r9, qword ptr [rbp - 0x28]
    r9 = v8329;

    // 0x142349730: sub r9, rdx
    r9 = t294;

    // 0x14234973d: add rdi, r9
    rdi = t295;

    // 0x142349744: add rcx, rdi
    rcx = v9354;

    // 0x142349747: mov r9, rcx
    r9 = v9382;

    // 0x142349754: sub rcx, r9
    rcx = t296;

    // 0x142349757: add rdi, rdx
    rdi = v9356;

    // 0x142349764: add rdx, rdi
    rdx = t297;

    // 0x14234976b: add rdx, rcx
    rdx = v9412;

    // 0x1423497a2: add rcx, qword ptr [rbp - 0x20]
    rcx = t298;

    // 0x1423497ab: mov r9, qword ptr [rbp - 0x138]
    r9 = v4573;

    // 0x1423497b2: mov rdi, r10
    rdi = v9352;

    // 0x1423497c5: add rdx, rcx
    rdx = v9501;

    // 0x1423497da: add rcx, rsi
    rcx = t299;

    // 0x1423497e1: sub rsi, rcx
    rsi = v8991;

    // 0x1423497ee: add rdx, rsi
    rdx = t300;

    // 0x1423497f6: sub rsi, rdx
    rsi = v9542;

    // 0x142349803: add rdi, rsi
    rdi = t301;

    // 0x14234980a: sub rsi, rdi
    rsi = v9564;

    // 0x142349817: add r8, rsi
    r8 = t302;

    // 0x14234981e: add rax, r9
    rax = t303;

    // 0x142349821: add rax, rcx
    rax = v9608;

    // 0x142349824: add rax, rdx
    rax = v9616;

    // 0x142349827: add rax, rdi
    rax = v9624;

    // 0x14234982a: add rax, r8
    rax = v9632;

    // 0x142349837: add rcx, rax
    rcx = t304;

    // 0x14234983a: add rcx, qword ptr [rbp - 0x10]
    rcx = t305;

    // 0x142349845: pop rbp
    rbp = v2057;

    // 0x14042c38e: mov rsp, r12
    rsp = v8342;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8210;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8262;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8412;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8445;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8545;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8730;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8879;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8914;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8933;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8962;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9061;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9096;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9197;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9333;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042c39e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t306;
    *(uint8_t*)0x7fff001fee4e = t307;
    *(uint8_t*)0x7fff001fee4d = t308;
    *(uint8_t*)0x7fff001fee4c = t309;
    *(uint8_t*)0x7fff001fee4b = t310;
    *(uint8_t*)0x7fff001fee4a = t311;
    *(uint8_t*)0x7fff001fee49 = t312;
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
    *(uint8_t*)0x7fff001fee77 = t313;
    *(uint8_t*)0x7fff001fee76 = t314;
    *(uint8_t*)0x7fff001fee75 = t315;
    *(uint8_t*)0x7fff001fee74 = t316;
    *(uint8_t*)0x7fff001fee73 = t317;
    *(uint8_t*)0x7fff001fee72 = t318;
    *(uint8_t*)0x7fff001fee71 = t319;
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
    *(uint8_t*)0x7fff001fee97 = t320;
    *(uint8_t*)0x7fff001fee96 = t321;
    *(uint8_t*)0x7fff001fee95 = t322;
    *(uint8_t*)0x7fff001fee94 = t323;
    *(uint8_t*)0x7fff001fee93 = t324;
    *(uint8_t*)0x7fff001fee92 = t325;
    *(uint8_t*)0x7fff001fee91 = t326;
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
    *(uint8_t*)0x7fff001feecf = t327;
    *(uint8_t*)0x7fff001feece = t328;
    *(uint8_t*)0x7fff001feecd = t329;
    *(uint8_t*)0x7fff001feecc = t330;
    *(uint8_t*)0x7fff001feecb = t331;
    *(uint8_t*)0x7fff001feeca = t332;
    *(uint8_t*)0x7fff001feec9 = t333;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t334;
    *(uint8_t*)0x7fff001fee26 = t335;
    *(uint8_t*)0x7fff001fee25 = t336;
    *(uint8_t*)0x7fff001fee24 = t337;
    *(uint8_t*)0x7fff001fee23 = t338;
    *(uint8_t*)0x7fff001fee22 = t339;
    *(uint8_t*)0x7fff001fee21 = t340;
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
    *(uint8_t*)0x7fff001fef2f = t341;
    *(uint8_t*)0x7fff001fef2e = t342;
    *(uint8_t*)0x7fff001fef2d = t343;
    *(uint8_t*)0x7fff001fef2c = t344;
    *(uint8_t*)0x7fff001fef2b = t345;
    *(uint8_t*)0x7fff001fef2a = t346;
    *(uint8_t*)0x7fff001fef29 = t347;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t348;
    *(uint8_t*)0x7fff001fef3e = t349;
    *(uint8_t*)0x7fff001fef3d = t350;
    *(uint8_t*)0x7fff001fef3c = t351;
    *(uint8_t*)0x7fff001fef3b = t352;
    *(uint8_t*)0x7fff001fef3a = t353;
    *(uint8_t*)0x7fff001fef39 = t354;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t355;
    *(uint8_t*)0x7fff001fef46 = t356;
    *(uint8_t*)0x7fff001fef45 = t357;
    *(uint8_t*)0x7fff001fef44 = t358;
    *(uint8_t*)0x7fff001fef43 = t359;
    *(uint8_t*)0x7fff001fef42 = t360;
    *(uint8_t*)0x7fff001fef41 = t361;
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
    *(uint8_t*)0x7fff001fef67 = t362;
    *(uint8_t*)0x7fff001fef66 = t363;
    *(uint8_t*)0x7fff001fef65 = t364;
    *(uint8_t*)0x7fff001fef64 = t365;
    *(uint8_t*)0x7fff001fef63 = t366;
    *(uint8_t*)0x7fff001fef62 = t367;
    *(uint8_t*)0x7fff001fef61 = t368;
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
    *(uint8_t*)0x7fff001fef97 = t369;
    *(uint8_t*)0x7fff001fef96 = t370;
    *(uint8_t*)0x7fff001fef95 = t371;
    *(uint8_t*)0x7fff001fef94 = t372;
    *(uint8_t*)0x7fff001fef93 = t373;
    *(uint8_t*)0x7fff001fef92 = t374;
    *(uint8_t*)0x7fff001fef91 = t375;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t376;
    *(uint8_t*)0x7fff001fef9e = t377;
    *(uint8_t*)0x7fff001fef9d = t378;
    *(uint8_t*)0x7fff001fef9c = t379;
    *(uint8_t*)0x7fff001fef9b = t380;
    *(uint8_t*)0x7fff001fef9a = t381;
    *(uint8_t*)0x7fff001fef99 = t382;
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
    *(uint8_t*)0x7fff001fefb7 = t383;
    *(uint8_t*)0x7fff001fefb6 = t384;
    *(uint8_t*)0x7fff001fefb5 = t385;
    *(uint8_t*)0x7fff001fefb4 = t386;
    *(uint8_t*)0x7fff001fefb3 = t387;
    *(uint8_t*)0x7fff001fefb2 = t388;
    *(uint8_t*)0x7fff001fefb1 = t389;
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

    // 0x14047a2ee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14173a77b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14173a78c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14234814f: push rbp
    *(uint8_t*)0x7fff001fee37 = t362;
    *(uint8_t*)0x7fff001fee36 = t363;
    *(uint8_t*)0x7fff001fee35 = t364;
    *(uint8_t*)0x7fff001fee34 = t365;
    *(uint8_t*)0x7fff001fee33 = t366;
    *(uint8_t*)0x7fff001fee32 = t367;
    *(uint8_t*)0x7fff001fee31 = t368;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142348162: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x142348186: cmp r13, rax
    *(bytes<0>*)<sym> = 0x20a5e6052fe7239d;

    // 0x142348189: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142348199: cmp r13, rax
    *(bytes<0>*)<sym> = 0x20a5e6052fe7239e;

    // 0x14234819f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2842;

    // 0x1423481ad: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3;
    *(uint64_t*)0x7fff001fedf0 = v2857;

    // 0x1423481d2: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2903;

    // 0x1423481e2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x658adba993886bd0;

    // 0x1423481f7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3f562a13c07f6502;

    // 0x1423481fd: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2956;

    // 0x142348275: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t390;
    *(uint8_t*)0x7fff001fed6e = t391;
    *(uint8_t*)0x7fff001fed6d = t392;
    *(uint8_t*)0x7fff001fed6c = t393;
    *(uint8_t*)0x7fff001fed6b = t394;
    *(uint8_t*)0x7fff001fed6a = t395;
    *(uint8_t*)0x7fff001fed69 = t396;
    *(uint64_t*)0x7fff001fed68 = v3093;

    // 0x14234828a: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t397;
    *(uint8_t*)0x7fff001fed3e = t398;
    *(uint8_t*)0x7fff001fed3d = t399;
    *(uint8_t*)0x7fff001fed3c = t400;
    *(uint8_t*)0x7fff001fed3b = t401;
    *(uint8_t*)0x7fff001fed3a = t402;
    *(uint8_t*)0x7fff001fed39 = t403;
    *(uint64_t*)0x7fff001fed38 = v3022;

    // 0x1423482b6: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t404;
    *(uint8_t*)0x7fff001fed7e = t405;
    *(uint8_t*)0x7fff001fed7d = t406;
    *(uint8_t*)0x7fff001fed7c = t407;
    *(uint8_t*)0x7fff001fed7b = t408;
    *(uint8_t*)0x7fff001fed7a = t409;
    *(uint8_t*)0x7fff001fed79 = t410;
    *(uint64_t*)0x7fff001fed78 = v3082;

    // 0x1423482cc: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t411;
    *(uint8_t*)0x7fff001fed76 = t412;
    *(uint8_t*)0x7fff001fed75 = t413;
    *(uint8_t*)0x7fff001fed74 = t414;
    *(uint8_t*)0x7fff001fed73 = t415;
    *(uint8_t*)0x7fff001fed72 = t416;
    *(uint8_t*)0x7fff001fed71 = t417;
    *(uint64_t*)0x7fff001fed70 = v3202;

    // 0x1423482d6: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3220;

    // 0x142348318: cmp r9, rcx
    *(bytes<0>*)<sym> = t418;

    // 0x14234831f: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v3315;

    // 0x14234839f: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t419;
    *(uint8_t*)0x7fff001fecee = t420;
    *(uint8_t*)0x7fff001feced = t421;
    *(uint8_t*)0x7fff001fecec = t422;
    *(uint8_t*)0x7fff001feceb = t423;
    *(uint8_t*)0x7fff001fecea = t424;
    *(uint8_t*)0x7fff001fece9 = t425;
    *(uint64_t*)0x7fff001fece8 = v3338;

    // 0x1423483cb: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t426;
    *(uint8_t*)0x7fff001fed66 = t427;
    *(uint8_t*)0x7fff001fed65 = t428;
    *(uint8_t*)0x7fff001fed64 = t429;
    *(uint8_t*)0x7fff001fed63 = t430;
    *(uint8_t*)0x7fff001fed62 = t431;
    *(uint8_t*)0x7fff001fed61 = t432;
    *(uint64_t*)0x7fff001fed60 = v3498;

    // 0x1423483dc: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t433;
    *(uint8_t*)0x7fff001fed86 = t434;
    *(uint8_t*)0x7fff001fed85 = t435;
    *(uint8_t*)0x7fff001fed84 = t436;
    *(uint8_t*)0x7fff001fed83 = t437;
    *(uint8_t*)0x7fff001fed82 = t438;
    *(uint8_t*)0x7fff001fed81 = t439;
    *(uint64_t*)0x7fff001fed80 = v3434;

    // 0x1423483f0: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = t440;
    *(uint8_t*)0x7fff001fec66 = t441;
    *(uint8_t*)0x7fff001fec65 = t442;
    *(uint8_t*)0x7fff001fec64 = t443;
    *(uint8_t*)0x7fff001fec63 = t444;
    *(uint8_t*)0x7fff001fec62 = t445;
    *(uint8_t*)0x7fff001fec61 = t446;
    *(uint64_t*)0x7fff001fec60 = v3547;

    // 0x1423483fa: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v2937;

    // 0x142348401: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3578;

    // 0x14234844c: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = t447;
    *(uint8_t*)0x7fff001fec6e = t448;
    *(uint8_t*)0x7fff001fec6d = t449;
    *(uint8_t*)0x7fff001fec6c = t450;
    *(uint8_t*)0x7fff001fec6b = t451;
    *(uint8_t*)0x7fff001fec6a = t452;
    *(uint8_t*)0x7fff001fec69 = t453;
    *(uint64_t*)0x7fff001fec68 = v3674;

    // 0x142348461: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3698;

    // 0x14234846c: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v3330;

    // 0x1423484e8: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t454;
    *(uint8_t*)0x7fff001fed46 = t455;
    *(uint8_t*)0x7fff001fed45 = t456;
    *(uint8_t*)0x7fff001fed44 = t457;
    *(uint8_t*)0x7fff001fed43 = t458;
    *(uint8_t*)0x7fff001fed42 = t459;
    *(uint8_t*)0x7fff001fed41 = t460;
    *(uint64_t*)0x7fff001fed40 = v3733;

    // 0x142348514: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t461;
    *(uint8_t*)0x7fff001fed8e = t462;
    *(uint8_t*)0x7fff001fed8d = t463;
    *(uint8_t*)0x7fff001fed8c = t464;
    *(uint8_t*)0x7fff001fed8b = t465;
    *(uint8_t*)0x7fff001fed8a = t466;
    *(uint8_t*)0x7fff001fed89 = t467;
    *(uint64_t*)0x7fff001fed88 = v3818;

    // 0x1423485f6: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t468;
    *(uint8_t*)0x7fff001fed16 = t469;
    *(uint8_t*)0x7fff001fed15 = t470;
    *(uint8_t*)0x7fff001fed14 = t471;
    *(uint8_t*)0x7fff001fed13 = t472;
    *(uint8_t*)0x7fff001fed12 = t473;
    *(uint8_t*)0x7fff001fed11 = t474;
    *(uint64_t*)0x7fff001fed10 = v4039;

    // 0x142348625: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t475;
    *(uint8_t*)0x7fff001fed96 = t476;
    *(uint8_t*)0x7fff001fed95 = t477;
    *(uint8_t*)0x7fff001fed94 = t478;
    *(uint8_t*)0x7fff001fed93 = t479;
    *(uint8_t*)0x7fff001fed92 = t480;
    *(uint8_t*)0x7fff001fed91 = t481;
    *(uint64_t*)0x7fff001fed90 = v4150;

    // 0x14234867e: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v4330;

    // 0x14234869c: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4389;

    // 0x1423486a7: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4407;

    // 0x1423486b1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4420;

    // 0x1423486bb: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4433;

    // 0x1423486cf: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4462;

    // 0x1423486d6: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4480;

    // 0x14234870e: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4530;

    // 0x142348718: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x76;
    *(uint8_t*)0x7fff001fecf6 = 0x86;
    *(uint8_t*)0x7fff001fecf5 = 0xdd;
    *(uint8_t*)0x7fff001fecf4 = 0x78;
    *(uint8_t*)0x7fff001fecf3 = 0xd9;
    *(uint8_t*)0x7fff001fecf2 = 0xf3;
    *(uint8_t*)0x7fff001fecf1 = 0x7;
    *(uint64_t*)0x7fff001fecf0 = v4545;

    // 0x142348727: mov qword ptr [rbp - 0x1a0], rbx
    *(uint8_t*)0x7fff001fec97 = t482;
    *(uint8_t*)0x7fff001fec96 = t483;
    *(uint8_t*)0x7fff001fec95 = t484;
    *(uint8_t*)0x7fff001fec94 = t485;
    *(uint8_t*)0x7fff001fec93 = t486;
    *(uint8_t*)0x7fff001fec92 = t487;
    *(uint8_t*)0x7fff001fec91 = t488;
    *(uint64_t*)0x7fff001fec90 = v4560;

    // 0x142348735: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v4573;

    // 0x142348743: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4586;

    // 0x14234875f: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = t489;
    *(uint8_t*)0x7fff001fec86 = t490;
    *(uint8_t*)0x7fff001fec85 = t491;
    *(uint8_t*)0x7fff001fec84 = t492;
    *(uint8_t*)0x7fff001fec83 = t493;
    *(uint8_t*)0x7fff001fec82 = t494;
    *(uint8_t*)0x7fff001fec81 = t495;
    *(uint64_t*)0x7fff001fec80 = v4603;

    // 0x14234876d: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v4616;

    // 0x14234877b: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = t496;
    *(uint8_t*)0x7fff001fec76 = t497;
    *(uint8_t*)0x7fff001fec75 = t498;
    *(uint8_t*)0x7fff001fec74 = t499;
    *(uint8_t*)0x7fff001fec73 = t500;
    *(uint8_t*)0x7fff001fec72 = t501;
    *(uint8_t*)0x7fff001fec71 = t502;
    *(uint64_t*)0x7fff001fec70 = v4629;

    // 0x142348798: mov qword ptr [rax + r12], rcx
    *(uint8_t*)0x7fff001fece7 = t503;
    *(uint8_t*)0x7fff001fece6 = t504;
    *(uint8_t*)0x7fff001fece5 = t505;
    *(uint8_t*)0x7fff001fece4 = t506;
    *(uint8_t*)0x7fff001fece3 = t507;
    *(uint8_t*)0x7fff001fece2 = t508;
    *(uint8_t*)0x7fff001fece1 = t509;
    *(uint64_t*)0x7fff001fece0 = v4601;

    // 0x1423487c1: mov qword ptr [rcx + r12], rbx
    *(uint8_t*)0x7fff001fece7 = t482;
    *(uint8_t*)0x7fff001fece6 = t483;
    *(uint8_t*)0x7fff001fece5 = t484;
    *(uint8_t*)0x7fff001fece4 = t485;
    *(uint8_t*)0x7fff001fece3 = t486;
    *(uint8_t*)0x7fff001fece2 = t487;
    *(uint8_t*)0x7fff001fece1 = t488;
    *(uint64_t*)0x7fff001fece0 = v4560;

    // 0x1423487e6: mov qword ptr [rcx + r12], r10
    *(uint8_t*)0x7fff001fece7 = t510;
    *(uint8_t*)0x7fff001fece6 = t511;
    *(uint8_t*)0x7fff001fece5 = t512;
    *(uint8_t*)0x7fff001fece4 = t513;
    *(uint8_t*)0x7fff001fece3 = t514;
    *(uint8_t*)0x7fff001fece2 = t515;
    *(uint8_t*)0x7fff001fece1 = t516;
    *(uint64_t*)0x7fff001fece0 = v4599;

    // 0x14234880b: mov qword ptr [rcx + r12], r14
    *(uint64_t*)0x7fff001fece0 = v4558;

    // 0x142348837: mov qword ptr [rcx + r12], rax
    *(uint8_t*)0x7fff001fece7 = t517;
    *(uint8_t*)0x7fff001fece6 = t518;
    *(uint8_t*)0x7fff001fece5 = t519;
    *(uint8_t*)0x7fff001fece4 = t520;
    *(uint8_t*)0x7fff001fece3 = t521;
    *(uint8_t*)0x7fff001fece2 = t522;
    *(uint8_t*)0x7fff001fece1 = t523;
    *(uint64_t*)0x7fff001fece0 = v4820;

    // 0x142348863: mov qword ptr [rcx + r12], rax
    *(uint8_t*)0x7fff001fece7 = t524;
    *(uint8_t*)0x7fff001fece6 = t525;
    *(uint8_t*)0x7fff001fece5 = t526;
    *(uint8_t*)0x7fff001fece4 = t527;
    *(uint8_t*)0x7fff001fece3 = t528;
    *(uint8_t*)0x7fff001fece2 = t529;
    *(uint8_t*)0x7fff001fece1 = t530;
    *(uint64_t*)0x7fff001fece0 = v4864;

    // 0x142348888: mov qword ptr [rcx + r12], r8
    *(uint8_t*)0x7fff001fece7 = t489;
    *(uint8_t*)0x7fff001fece6 = t490;
    *(uint8_t*)0x7fff001fece5 = t491;
    *(uint8_t*)0x7fff001fece4 = t492;
    *(uint8_t*)0x7fff001fece3 = t493;
    *(uint8_t*)0x7fff001fece2 = t494;
    *(uint8_t*)0x7fff001fece1 = t495;
    *(uint64_t*)0x7fff001fece0 = v4603;

    // 0x1423488ad: mov qword ptr [rcx + r12], rsi
    *(uint8_t*)0x7fff001fece7 = t496;
    *(uint8_t*)0x7fff001fece6 = t497;
    *(uint8_t*)0x7fff001fece5 = t498;
    *(uint8_t*)0x7fff001fece4 = t499;
    *(uint8_t*)0x7fff001fece3 = t500;
    *(uint8_t*)0x7fff001fece2 = t501;
    *(uint8_t*)0x7fff001fece1 = t502;
    *(uint64_t*)0x7fff001fece0 = v4629;

    // 0x1423488ed: mov qword ptr [rcx + r12], rsi
    *(uint64_t*)0x7fff001fece0 = v4991;

    // 0x142348922: mov qword ptr [rcx + r12], rax
    *(uint64_t*)0x7fff001fece0 = v5059;

    // 0x142348989: mov dword ptr [rsi + r12], ecx
    *(uint32_t*)0x7fff001fece0 = 0x352261b6;

    // 0x1423489ae: mov word ptr [rsi + r12], ax
    *(uint16_t*)0x7fff001fece0 = 0x99da;

    // 0x142348a00: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x64;
    *(uint8_t*)0x7fff001fedfe = 0xf1;
    *(uint8_t*)0x7fff001fedfd = 0xfd;
    *(uint8_t*)0x7fff001fedfc = 0x71;
    *(uint8_t*)0x7fff001fedfb = 0xff;
    *(uint8_t*)0x7fff001fedfa = 0x18;
    *(uint8_t*)0x7fff001fedf9 = 0x3c;
    *(uint64_t*)0x7fff001fedf8 = v5282;

    // 0x142348a11: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5302;

    // 0x142348a18: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = t531;
    *(uint8_t*)0x7fff001fecae = t532;
    *(uint8_t*)0x7fff001fecad = t533;
    *(uint8_t*)0x7fff001fecac = t534;
    *(uint8_t*)0x7fff001fecab = t535;
    *(uint8_t*)0x7fff001fecaa = t536;
    *(uint8_t*)0x7fff001feca9 = t537;
    *(uint64_t*)0x7fff001feca8 = v5321;

    // 0x142348a22: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = t538;
    *(uint8_t*)0x7fff001feca6 = t539;
    *(uint8_t*)0x7fff001feca5 = t540;
    *(uint8_t*)0x7fff001feca4 = t541;
    *(uint8_t*)0x7fff001feca3 = t542;
    *(uint8_t*)0x7fff001feca2 = t543;
    *(uint8_t*)0x7fff001feca1 = t544;
    *(uint64_t*)0x7fff001feca0 = v5340;

    // 0x142348a2d: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v5359;

    // 0x142348a42: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v5395;

    // 0x142348a6c: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5433;

    // 0x142348a87: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x658adba993886bcf;

    // 0x142348a9b: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0xe;
    *(uint8_t*)0x7fff001fed2e = 0x82;
    *(uint8_t*)0x7fff001fed2d = 0x6d;
    *(uint8_t*)0x7fff001fed2c = 0xc7;
    *(uint8_t*)0x7fff001fed2b = 0x43;
    *(uint8_t*)0x7fff001fed2a = 0xdd;
    *(uint8_t*)0x7fff001fed29 = 0xdd;
    *(uint64_t*)0x7fff001fed28 = v2807;

    // 0x142348afc: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v5602;

    // 0x142348b08: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t510;
    *(uint8_t*)0x7fff001fed0e = t511;
    *(uint8_t*)0x7fff001fed0d = t512;
    *(uint8_t*)0x7fff001fed0c = t513;
    *(uint8_t*)0x7fff001fed0b = t514;
    *(uint8_t*)0x7fff001fed0a = t515;
    *(uint8_t*)0x7fff001fed09 = t516;
    *(uint64_t*)0x7fff001fed08 = v4599;

    // 0x142348b15: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t545;
    *(uint8_t*)0x7fff001fecc6 = t546;
    *(uint8_t*)0x7fff001fecc5 = t547;
    *(uint8_t*)0x7fff001fecc4 = t548;
    *(uint8_t*)0x7fff001fecc3 = t549;
    *(uint8_t*)0x7fff001fecc2 = t550;
    *(uint8_t*)0x7fff001fecc1 = t551;
    *(uint64_t*)0x7fff001fecc0 = v5636;

    // 0x142348b3d: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5658;

    // 0x142348b48: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v5708;

    // 0x142348b53: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v5725;

    // 0x142348b65: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v5757;

    // 0x142348ba8: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5849;

    // 0x142348bd3: cmp edx, r9d
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x142348bdb: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142348be1: mov dword ptr [rbp - 0x100], edx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x142348bfb: mov dword ptr [rbp - 0xfc], edx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x142348c0b: mov qword ptr [rbp - 0x178], r13
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x60;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x4;
    *(uint64_t*)0x7fff001fecb8 = v5789;

    // 0x142348c19: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6049;

    // 0x142348c22: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142348c2d: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142348c85: cmp qword ptr [rbp - 0x70], rsi
    *(bytes<0>*)<sym> = v5708;

    // 0x142348c97: cmp r11, rsi
    *(bytes<0>*)<sym> = v5867;

    // 0x142348cba: cmp dword ptr [rbp - 0xfc], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142348ce4: mov qword ptr [rdi + r9], r11
    *(uint8_t*)0x7fff001fece7 = 0x20;
    *(uint8_t*)0x7fff001fece6 = 0x82;
    *(uint8_t*)0x7fff001fece5 = 0x77;
    *(uint8_t*)0x7fff001fece4 = 0x6f;
    *(uint8_t*)0x7fff001fece3 = 0xdd;
    *(uint8_t*)0x7fff001fece2 = 0x32;
    *(uint8_t*)0x7fff001fece1 = 0x49;
    *(uint64_t*)0x7fff001fece0 = v6319;

    // 0x142348cf6: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142348d43: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v6438;

    // 0x142348db7: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x60;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x4;
    *(uint64_t*)0x7fff001ff008 = v6574;

    // 0x142348dfa: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xd5;
    *(uint8_t*)0x7fff001fedae = 0x4f;
    *(uint8_t*)0x7fff001fedad = 0xd8;
    *(uint8_t*)0x7fff001fedac = 0xa8;
    *(uint8_t*)0x7fff001fedab = 0xc5;
    *(uint8_t*)0x7fff001fedaa = 0xb0;
    *(uint8_t*)0x7fff001feda9 = 0xd4;
    *(uint64_t*)0x7fff001feda8 = v6661;

    // 0x142348e2b: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0xec;
    *(uint8_t*)0x7fff001fedbe = 0xc4;
    *(uint8_t*)0x7fff001fedbd = 0x32;
    *(uint8_t*)0x7fff001fedbc = 0xa2;
    *(uint8_t*)0x7fff001fedbb = 0x2c;
    *(uint8_t*)0x7fff001fedba = 0xe8;
    *(uint8_t*)0x7fff001fedb9 = 0x2;
    *(uint64_t*)0x7fff001fedb8 = v6721;

    // 0x142348e59: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x3a;
    *(uint8_t*)0x7fff001fedce = 0x5f;
    *(uint8_t*)0x7fff001fedcd = 0x7c;
    *(uint8_t*)0x7fff001fedcc = 0xaa;
    *(uint8_t*)0x7fff001fedcb = 0xc8;
    *(uint8_t*)0x7fff001fedca = 0x6e;
    *(uint8_t*)0x7fff001fedc9 = 0xd9;
    *(uint64_t*)0x7fff001fedc8 = v6781;

    // 0x142348eb1: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x44;
    *(uint8_t*)0x7fff001fedd6 = 0xae;
    *(uint8_t*)0x7fff001fedd5 = 0x43;
    *(uint8_t*)0x7fff001fedd4 = 0xc0;
    *(uint8_t*)0x7fff001fedd3 = 0x1d;
    *(uint8_t*)0x7fff001fedd2 = 0xdd;
    *(uint8_t*)0x7fff001fedd1 = 0x6c;
    *(uint64_t*)0x7fff001fedd0 = v6890;

    // 0x142348edf: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x4b;
    *(uint8_t*)0x7fff001feda6 = 0xef;
    *(uint8_t*)0x7fff001feda5 = 0xb4;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0xef;
    *(uint8_t*)0x7fff001feda2 = 0xe0;
    *(uint8_t*)0x7fff001feda1 = 0xa8;
    *(uint64_t*)0x7fff001feda0 = v6950;

    // 0x142348f10: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x14;
    *(uint8_t*)0x7fff001fedb6 = 0xe2;
    *(uint8_t*)0x7fff001fedb5 = 0x9;
    *(uint8_t*)0x7fff001fedb4 = 0xc3;
    *(uint8_t*)0x7fff001fedb3 = 0xeb;
    *(uint8_t*)0x7fff001fedb2 = 0x29;
    *(uint8_t*)0x7fff001fedb1 = 0xca;
    *(uint64_t*)0x7fff001fedb0 = v7010;

    // 0x142348f3b: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x13;
    *(uint8_t*)0x7fff001fedc6 = 0x86;
    *(uint8_t*)0x7fff001fedc5 = 0x39;
    *(uint8_t*)0x7fff001fedc4 = 0x99;
    *(uint8_t*)0x7fff001fedc3 = 0xa8;
    *(uint8_t*)0x7fff001fedc2 = 0x65;
    *(uint8_t*)0x7fff001fedc1 = 0x34;
    *(uint64_t*)0x7fff001fedc0 = v7068;

    // 0x142348f76: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t552;
    *(uint8_t*)0x7fff001fee06 = t553;
    *(uint8_t*)0x7fff001fee05 = t554;
    *(uint8_t*)0x7fff001fee04 = t555;
    *(uint8_t*)0x7fff001fee03 = t556;
    *(uint8_t*)0x7fff001fee02 = t557;
    *(uint8_t*)0x7fff001fee01 = t558;
    *(uint64_t*)0x7fff001fee00 = v7138;

    // 0x142348fa1: and edi, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x142348fa3: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t560;
    *(uint8_t*)0x7fff001fed4e = t561;
    *(uint8_t*)0x7fff001fed4d = t562;
    *(uint8_t*)0x7fff001fed4c = t563;
    *(uint8_t*)0x7fff001fed4b = t564;
    *(uint8_t*)0x7fff001fed4a = t565;
    *(uint8_t*)0x7fff001fed49 = t566;
    *(uint64_t*)0x7fff001fed48 = v7187;

    // 0x142348fe4: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t567;
    *(uint8_t*)0x7fff001fee16 = t568;
    *(uint8_t*)0x7fff001fee15 = t569;
    *(uint8_t*)0x7fff001fee14 = t570;
    *(uint8_t*)0x7fff001fee13 = t571;
    *(uint8_t*)0x7fff001fee12 = t572;
    *(uint8_t*)0x7fff001fee11 = t573;
    *(uint64_t*)0x7fff001fee10 = v7256;

    // 0x14234911a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t574;
    *(uint8_t*)0x7fff001fee26 = t575;
    *(uint8_t*)0x7fff001fee25 = t576;
    *(uint8_t*)0x7fff001fee24 = t577;
    *(uint8_t*)0x7fff001fee23 = t578;
    *(uint8_t*)0x7fff001fee22 = t579;
    *(uint8_t*)0x7fff001fee21 = t580;
    *(uint64_t*)0x7fff001fee20 = v7598;

    // 0x142349124: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7619;

    // 0x142349139: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7652;

    // 0x142349143: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7672;

    // 0x142349159: mov eax, r9d
    *(bytes<0>*)<sym> = t581;

    // 0x14234915c: and eax, 0x17faf60d
    *(bytes<0>*)<sym> = t582;

    // 0x142349161: add eax, eax
    *(bytes<0>*)<sym> = t583;

    // 0x142349168: lea edi, [rbx + rsi]
    *(bytes<0>*)<sym> = t584;

    // 0x142349171: and edi, r8d
    *(bytes<0>*)<sym> = t585;

    // 0x142349174: neg eax
    *(bytes<0>*)<sym> = t586;

    // 0x142349176: add ebx, eax
    *(bytes<0>*)<sym> = t587;

    // 0x142349178: add ebx, 0x37faf60d
    *(bytes<0>*)<sym> = t588;

    // 0x14234917e: and ebx, r8d
    *(bytes<0>*)<sym> = t589;

    // 0x14234918f: and ecx, 0x30dfa383
    *(bytes<0>*)<sym> = t590;

    // 0x142349198: cmp edi, esi
    *(bytes<0>*)<sym> = t591;

    // 0x1423491a0: cmp ebx, edi
    *(bytes<0>*)<sym> = t592;

    // 0x1423491a5: add edx, r15d
    *(bytes<0>*)<sym> = t593;

    // 0x1423491ae: lea esi, [rdx + r11]
    *(bytes<0>*)<sym> = t594;

    // 0x1423491b4: and edi, r8d
    *(bytes<0>*)<sym> = t595;

    // 0x1423491b7: sub esi, ecx
    *(bytes<0>*)<sym> = t596;

    // 0x1423491b9: sub esi, eax
    *(bytes<0>*)<sym> = t597;

    // 0x1423491bb: and r8d, esi
    *(bytes<0>*)<sym> = t598;

    // 0x1423491d7: cmp edi, r11d
    *(bytes<0>*)<sym> = t599;

    // 0x1423491de: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t600;

    // 0x1423491ed: cmp r8d, edi
    *(bytes<0>*)<sym> = t601;

    // 0x142349205: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x20;
    *(uint8_t*)0x7fff001fed76 = 0x82;
    *(uint8_t*)0x7fff001fed75 = 0x77;
    *(uint8_t*)0x7fff001fed74 = 0x6f;
    *(uint8_t*)0x7fff001fed73 = 0xdd;
    *(uint8_t*)0x7fff001fed72 = 0x32;
    *(uint8_t*)0x7fff001fed71 = 0x49;
    *(uint64_t*)0x7fff001fed70 = v7964;

    // 0x14234921e: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x20;
    *(uint8_t*)0x7fff001fed7e = 0x82;
    *(uint8_t*)0x7fff001fed7d = 0x77;
    *(uint8_t*)0x7fff001fed7c = 0x6f;
    *(uint8_t*)0x7fff001fed7b = 0xdd;
    *(uint8_t*)0x7fff001fed7a = 0x32;
    *(uint8_t*)0x7fff001fed79 = 0x49;
    *(uint64_t*)0x7fff001fed78 = v7981;

    // 0x142349237: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x20;
    *(uint8_t*)0x7fff001fed6e = 0x82;
    *(uint8_t*)0x7fff001fed6d = 0x77;
    *(uint8_t*)0x7fff001fed6c = 0x6f;
    *(uint8_t*)0x7fff001fed6b = 0xdd;
    *(uint8_t*)0x7fff001fed6a = 0x32;
    *(uint8_t*)0x7fff001fed69 = 0x49;
    *(uint64_t*)0x7fff001fed68 = v7998;

    // 0x14234924c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x20;
    *(uint8_t*)0x7fff001fed96 = 0x82;
    *(uint8_t*)0x7fff001fed95 = 0x77;
    *(uint8_t*)0x7fff001fed94 = 0x6f;
    *(uint8_t*)0x7fff001fed93 = 0xdd;
    *(uint8_t*)0x7fff001fed92 = 0x32;
    *(uint8_t*)0x7fff001fed91 = 0x49;
    *(uint64_t*)0x7fff001fed90 = v8013;

    // 0x142349268: add ecx, eax
    *(bytes<0>*)<sym> = t602;

    // 0x14234926a: neg ecx
    *(bytes<0>*)<sym> = t603;

    // 0x14234926c: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t604;

    // 0x142349293: movzx eax, r15b
    *(bytes<0>*)<sym> = t605;
    *(bytes<0>*)<sym> = t606;

    // 0x142349307: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8235;

    // 0x142349356: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x20;
    *(uint8_t*)0x7fff001fed66 = 0x82;
    *(uint8_t*)0x7fff001fed65 = 0x77;
    *(uint8_t*)0x7fff001fed64 = 0x6f;
    *(uint8_t*)0x7fff001fed63 = 0xdd;
    *(uint8_t*)0x7fff001fed62 = 0x32;
    *(uint8_t*)0x7fff001fed61 = 0x49;
    *(uint64_t*)0x7fff001fed60 = v8306;

    // 0x142349381: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x20;
    *(uint8_t*)0x7fff001fee0e = 0x82;
    *(uint8_t*)0x7fff001fee0d = 0x77;
    *(uint8_t*)0x7fff001fee0c = 0x6f;
    *(uint8_t*)0x7fff001fee0b = 0xdd;
    *(uint8_t*)0x7fff001fee0a = 0x32;
    *(uint8_t*)0x7fff001fee09 = 0x49;
    *(uint64_t*)0x7fff001fee08 = v8329;

    // 0x142349390: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t607;
    *(uint8_t*)0x7fff001fee46 = t608;
    *(uint8_t*)0x7fff001fee45 = t609;
    *(uint8_t*)0x7fff001fee44 = t610;
    *(uint8_t*)0x7fff001fee43 = t611;
    *(uint8_t*)0x7fff001fee42 = t612;
    *(uint8_t*)0x7fff001fee41 = t613;
    *(uint64_t*)0x7fff001fee40 = v8344;

    // 0x142349394: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8210;

    // 0x142349399: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8262;

    // 0x1423493a6: movzx edx, dl
    *(bytes<0>*)<sym> = t614;
    *(bytes<0>*)<sym> = t615;

    // 0x1423493b6: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t616;
    *(uint8_t*)0x7fff001fee8e = t617;
    *(uint8_t*)0x7fff001fee8d = t618;
    *(uint8_t*)0x7fff001fee8c = t619;
    *(uint8_t*)0x7fff001fee8b = t620;
    *(uint8_t*)0x7fff001fee8a = t621;
    *(uint8_t*)0x7fff001fee89 = t622;
    *(uint64_t*)0x7fff001fee88 = v8412;

    // 0x1423493cc: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t623;
    *(uint8_t*)0x7fff001fee96 = t624;
    *(uint8_t*)0x7fff001fee95 = t625;
    *(uint8_t*)0x7fff001fee94 = t626;
    *(uint8_t*)0x7fff001fee93 = t627;
    *(uint8_t*)0x7fff001fee92 = t628;
    *(uint8_t*)0x7fff001fee91 = t629;
    *(uint64_t*)0x7fff001fee90 = v8445;

    // 0x142349418: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t630;
    *(uint8_t*)0x7fff001feece = t631;
    *(uint8_t*)0x7fff001feecd = t632;
    *(uint8_t*)0x7fff001feecc = t633;
    *(uint8_t*)0x7fff001feecb = t634;
    *(uint8_t*)0x7fff001feeca = t635;
    *(uint8_t*)0x7fff001feec9 = t636;
    *(uint64_t*)0x7fff001feec8 = v8545;

    // 0x142349472: mov qword ptr [r12 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8625;

    // 0x1423494ce: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8730;

    // 0x14234955c: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t637;
    *(uint8_t*)0x7fff001fef36 = t638;
    *(uint8_t*)0x7fff001fef35 = t639;
    *(uint8_t*)0x7fff001fef34 = t640;
    *(uint8_t*)0x7fff001fef33 = t641;
    *(uint8_t*)0x7fff001fef32 = t642;
    *(uint8_t*)0x7fff001fef31 = t643;
    *(uint64_t*)0x7fff001fef30 = v8879;

    // 0x14234957c: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t644;
    *(uint8_t*)0x7fff001fef3e = t645;
    *(uint8_t*)0x7fff001fef3d = t646;
    *(uint8_t*)0x7fff001fef3c = t647;
    *(uint8_t*)0x7fff001fef3b = t648;
    *(uint8_t*)0x7fff001fef3a = t649;
    *(uint8_t*)0x7fff001fef39 = t650;
    *(uint64_t*)0x7fff001fef38 = v8914;

    // 0x14234958b: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8933;

    // 0x1423495ab: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t651;
    *(uint8_t*)0x7fff001fef66 = t652;
    *(uint8_t*)0x7fff001fef65 = t653;
    *(uint8_t*)0x7fff001fef64 = t654;
    *(uint8_t*)0x7fff001fef63 = t655;
    *(uint8_t*)0x7fff001fef62 = t656;
    *(uint8_t*)0x7fff001fef61 = t657;
    *(uint64_t*)0x7fff001fef60 = v8962;

    // 0x142349623: mov qword ptr [r12 + 0x128], r11
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9061;

    // 0x142349643: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t658;
    *(uint8_t*)0x7fff001fef96 = t659;
    *(uint8_t*)0x7fff001fef95 = t660;
    *(uint8_t*)0x7fff001fef94 = t661;
    *(uint8_t*)0x7fff001fef93 = t662;
    *(uint8_t*)0x7fff001fef92 = t663;
    *(uint8_t*)0x7fff001fef91 = t664;
    *(uint64_t*)0x7fff001fef90 = v9096;

    // 0x142349699: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t665;
    *(uint8_t*)0x7fff001fef9e = t666;
    *(uint8_t*)0x7fff001fef9d = t667;
    *(uint8_t*)0x7fff001fef9c = t668;
    *(uint8_t*)0x7fff001fef9b = t669;
    *(uint8_t*)0x7fff001fef9a = t670;
    *(uint8_t*)0x7fff001fef99 = t671;
    *(uint64_t*)0x7fff001fef98 = v9197;

    // 0x142349715: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x43;
    *(uint8_t*)0x7fff001fefb2 = 0x49;
    *(uint8_t*)0x7fff001fefb1 = 0x50;
    *(uint64_t*)0x7fff001fefb0 = v9333;

    // 0x14234976e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t672;
    *(uint8_t*)0x7fff001fefde = t673;
    *(uint8_t*)0x7fff001fefdd = t674;
    *(uint8_t*)0x7fff001fefdc = t675;
    *(uint8_t*)0x7fff001fefdb = t676;
    *(uint8_t*)0x7fff001fefda = t677;
    *(uint8_t*)0x7fff001fefd9 = t678;
    *(uint64_t*)0x7fff001fefd8 = v9424;

    // 0x142349790: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x9f;
    *(uint8_t*)0x7fff001fefe6 = 0xf0;
    *(uint8_t*)0x7fff001fefe5 = 0xf9;
    *(uint8_t*)0x7fff001fefe4 = 0x8;
    *(uint8_t*)0x7fff001fefe3 = 0x4e;
    *(uint8_t*)0x7fff001fefe2 = 0x13;
    *(uint8_t*)0x7fff001fefe1 = 0xa7;
    *(uint64_t*)0x7fff001fefe0 = v9454;

    // 0x1423497c8: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3b;
    *(uint8_t*)0x7fff001fefe9 = 0xa2;
    *(uint64_t*)0x7fff001fefe8 = v9509;

    // 0x14042c391: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xc3;
    *(uint64_t*)0x7fff001fee38 = 0x14042c396;

    // 0x14042c39e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xc3;
    *(uint64_t*)0x7fff001feff8 = 0x14042c3a2;

    // 0x600000000400: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t679;
    *(uint8_t*)0x600000000400 = t679;

    // 0x600000000402: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t680;
    *(uint8_t*)0x600000000400 = t680;

    // 0x600000000404: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t681;
    *(uint8_t*)0x600000000400 = t681;

    // 0x600000000406: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t682;
    *(uint8_t*)0x600000000400 = t682;

    // 0x600000000408: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t683;
    *(uint8_t*)0x600000000400 = t683;

    // 0x60000000040a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t684;
    *(uint8_t*)0x600000000400 = t684;

    // 0x60000000040c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t685;
    *(uint8_t*)0x600000000400 = t685;

    // 0x60000000040e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t686;
    *(uint8_t*)0x600000000400 = t686;

    // 0x600000000410: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t687;
    *(uint8_t*)0x600000000400 = t687;

    // 0x600000000412: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t688;
    *(uint8_t*)0x600000000400 = t688;

    // 0x600000000414: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t689;
    *(uint8_t*)0x600000000400 = t689;

    // 0x600000000416: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t690;
    *(uint8_t*)0x600000000400 = t690;

    // 0x600000000418: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t691;
    *(uint8_t*)0x600000000400 = t691;

    // 0x60000000041a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t692;
    *(uint8_t*)0x600000000400 = t692;

    // 0x60000000041c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t693;
    *(uint8_t*)0x600000000400 = t693;

    // 0x60000000041e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t694;
    *(uint8_t*)0x600000000400 = t694;

    // 0x600000000420: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t695;
    *(uint8_t*)0x600000000400 = t695;

    // 0x600000000422: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t696;
    *(uint8_t*)0x600000000400 = t696;

    // 0x600000000424: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t697;
    *(uint8_t*)0x600000000400 = t697;

    // 0x600000000426: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t698;
    *(uint8_t*)0x600000000400 = t698;

    // 0x600000000428: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t699;
    *(uint8_t*)0x600000000400 = t699;

    // 0x60000000042a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t700;
    *(uint8_t*)0x600000000400 = t700;

    // 0x60000000042c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t701;
    *(uint8_t*)0x600000000400 = t701;

    // 0x60000000042e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t702;
    *(uint8_t*)0x600000000400 = t702;

    // 0x600000000430: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t703;
    *(uint8_t*)0x600000000400 = t703;

    // 0x600000000432: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t704;
    *(uint8_t*)0x600000000400 = t704;

    // 0x600000000434: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t705;
    *(uint8_t*)0x600000000400 = t705;

    // 0x600000000436: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t706;
    *(uint8_t*)0x600000000400 = t706;

    // 0x600000000438: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t707;
    *(uint8_t*)0x600000000400 = t707;

    // 0x60000000043a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t708;
    *(uint8_t*)0x600000000400 = t708;

    // 0x60000000043c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t709;
    *(uint8_t*)0x600000000400 = t709;

    // 0x60000000043e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t710;
    *(uint8_t*)0x600000000400 = t710;

    // 0x600000000440: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t711;
    *(uint8_t*)0x600000000400 = t711;

    // 0x600000000442: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t712;
    *(uint8_t*)0x600000000400 = t712;

    // 0x600000000444: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t713;
    *(uint8_t*)0x600000000400 = t713;

    // 0x600000000446: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t714;
    *(uint8_t*)0x600000000400 = t714;

    // 0x600000000448: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t715;
    *(uint8_t*)0x600000000400 = t715;

    // 0x60000000044a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t716;
    *(uint8_t*)0x600000000400 = t716;

    // 0x60000000044c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t717;
    *(uint8_t*)0x600000000400 = t717;

    // 0x60000000044e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t718;
    *(uint8_t*)0x600000000400 = t718;

    // 0x600000000450: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t719;
    *(uint8_t*)0x600000000400 = t719;

    // 0x600000000452: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t720;
    *(uint8_t*)0x600000000400 = t720;
```
