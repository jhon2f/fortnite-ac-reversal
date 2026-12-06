# Devirtualized pseudocode — chain driver_1403ff346

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ff346` |
| seed | `0x590c5ba2e4e87eed` |
| insns_emulated | `3948` |
| expected_insns | `1373` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x77da1aade4b0e334` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1293 |
| raw mem_writes | 6560 |
| stmts after lifting | 2961 |
| constant-only writes before fold | 1764 |
| constant-only writes after fold  | 1764 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 1011 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.71 |

## Final register state (meta.final_regs)

```
   rax = 0x4a60c4b064c6a618
   rcx = 0x2e19bcbe5fefbffe
   rdx = 0x77da1aade4b0cfc8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x77da1aade4b0e336
```

## CSE common sub-expressions

```
    t1 = (v3051 ^ v3049)
    t2 = (v3055 * v3049)
    t3 = (v3066 >> 0x3c)
    t4 = (v3075 >> 0x20)
    t5 = (v3077 >> (zext<64>(extract<7:0>(v3068)) & 0x3f))
    t6 = (v3084 ^ v3062)
    t7 = (v3091 * v3049)
    t8 = (v3104 ^ v3102)
    t9 = (v3106 * v3102)
   t10 = (v3117 >> 0x3c)
   t11 = (v3126 >> 0x20)
   t12 = (v3128 >> (zext<64>(extract<7:0>(v3119)) & 0x3f))
   t13 = (v3144 ^ v3142)
   t14 = (v3157 * v3142)
   t15 = (v3168 >> 0x3c)
   t16 = (v3177 >> 0x20)
   t17 = (v3179 >> (zext<64>(extract<7:0>(v3170)) & 0x3f))
   t18 = (v3135 ^ v3113)
   t19 = (v3193 * v3102)
   t20 = (v3186 ^ v3164)
   t21 = (v3204 * v3142)
   t22 = (v3217 ^ v3215)
   t23 = (v3219 * v3215)
   t24 = (v3230 >> 0x3c)
   t25 = (v3239 >> 0x20)
   t26 = (v3241 >> (zext<64>(extract<7:0>(v3232)) & 0x3f))
   t27 = (v3248 ^ v3226)
   t28 = (v3255 * v3215)
   t29 = (v3098 ^ v3200)
   t30 = (v3211 ^ v3200)
   t31 = (v3262 ^ v3200)
   t32 = concat(0x0, ((v3313 == 1) ? 0x1 : 0x0))
   t33 = (v3323 ^ v3284)
   t34 = (v3336 ^ v3277)
   t35 = (v3338 | v3325)
   t36 = concat(extract<63:8>(v3277), ((v3354 == 1) ? 0x1 : 0x0))
   t37 = concat(extract<63:8>(v3277), 0x0)
   t38 = concat(extract<63:8>(v3200), 0x0)
   t39 = concat(extract<63:8>(v3164), 0x0)
   t40 = concat(extract<63:8>(v2054), 0x0)
   t41 = (v3712 ^ v3710)
   t42 = (v3714 * v3710)
   t43 = (v3725 >> 0x3c)
   t44 = (v3734 >> 0x20)
   t45 = (v3736 >> (zext<64>(extract<7:0>(v3727)) & 0x3f))
   t46 = (v3743 ^ v3721)
   t47 = (v3759 ^ v3757)
   t48 = (v3761 * v3757)
   t49 = (v3772 >> 0x3c)
   t50 = (v3781 >> 0x20)
   t51 = (v3783 >> (zext<64>(extract<7:0>(v3774)) & 0x3f))
   t52 = (v3750 * v3710)
   t53 = (v3790 ^ v3768)
   t54 = (v3801 * v3757)
   t55 = zext<?>(v3812)
   t56 = concat(extract<63:8>(v3813), 0x0)
   t57 = (v3797 ^ v3808)
   t58 = concat(0x19c45b6491a269, ((v3888 == 1) ? 0x1 : 0x0))
   t59 = (v3898 ^ v3896)
   t60 = (v3913 * v3896)
   t61 = (v3924 >> 0x3c)
   t62 = (v3933 >> 0x20)
   t63 = (v3935 >> (zext<64>(extract<7:0>(v3926)) & 0x3f))
   t64 = (v3942 ^ v3920)
   t65 = (v3949 * v3896)
   t66 = (v3956 ^ v3871)
   t67 = concat(extract<63:8>(v3871), ((v3988 == 1) ? 0x1 : 0x0))
   t68 = (v3998 ^ v3996)
   t69 = (v4000 * v3996)
   t70 = (v4011 >> 0x3c)
   t71 = (v4020 >> 0x20)
   t72 = (v4022 >> (zext<64>(extract<7:0>(v4013)) & 0x3f))
   t73 = (v4029 ^ v4007)
   t74 = (v4036 * v3996)
   t75 = (v4043 ^ v3967)
   t76 = concat(0x6a594b89db68c7, ((v4062 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v4070)
   t78 = concat(extract<63:8>(v4071), (((v3988 == 1) ? 0x1 : 0x0) & ((v3888 == 1) ? 0x1 : 0x0)))
   t79 = concat(extract<63:8>(v4071), ((((v3988 == 1) ? 0x1 : 0x0) & ((v3888 == 1) ? 0x1 : 0x0)) & ((v4062 == 1) ? 0x1 : 0x0)))
   t80 = zext<?>(v4088)
   t81 = zext<?>(v6559)
   t82 = zext<?>(v6564)
   t83 = zext<?>(v6572)
   t84 = zext<?>(v6575)
   t85 = (v6583 >> 0x19)
   t86 = zext<?>(v6592)
   t87 = zext<?>(v6595)
   t88 = concat(0x0, (((~(v6612) & ~(v6616)) == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v6620)
   t90 = zext<?>(v6629)
   t91 = zext<?>(v6640)
   t92 = (v6630 << 0x19)
   t93 = (v6648 | v6576)
   t94 = (v6662 >> 0x32)
   t95 = concat(extract<63:8>(v6641), (((~(v6673) & ~(v6677)) == 1) ? 0x1 : 0x0))
   t96 = concat(0x0, ((((~(v6612) & ~(v6616)) == 1) ? 0x1 : 0x0) | (((~(v6673) & ~(v6677)) == 1) ? 0x1 : 0x0)))
   t97 = zext<?>(v6702)
   t98 = zext<?>(v6705)
   t99 = zext<?>(v6714)
  t100 = (v6655 & v5663)
  t101 = (v6715 << 0x32)
  t102 = (v6722 | v6729)
  t103 = (v6774 - v6736)
  t104 = (v7395 ^ v7393)
  t105 = (v7397 * v7393)
  t106 = (v7408 >> 0x3c)
  t107 = (v7417 >> 0x20)
  t108 = (v7419 >> (zext<64>(extract<7:0>(v7410)) & 0x3f))
  t109 = (v7426 ^ v7404)
  t110 = (v7433 * v7393)
  t111 = (v7440 ^ v3200)
  t112 = (v7520 + v7512)
  t113 = (v7636 ^ v7634)
  t114 = (v7638 * v7634)
  t115 = (v7649 >> 0x3c)
  t116 = (v7658 >> 0x20)
  t117 = (v7660 >> (zext<64>(extract<7:0>(v7651)) & 0x3f))
  t118 = (v7667 ^ v7645)
  t119 = (v7684 * v7634)
  t120 = (v7691 ^ v3871)
  t121 = (v7777 + v7769)
  t122 = (v7851 ^ v4403)
  t123 = (v7868 - v7859)
  t124 = (v7906 - v7898)
  t125 = (v7936 * v7866)
  t126 = (v7938 - v7898)
  t127 = (v8033 - v8026)
  t128 = (v8043 + v8035)
  t129 = (v8084 + v8078)
  t130 = (v7866 - v8111)
  t131 = (v8155 * v6736)
  t132 = (v8161 * v6736)
  t133 = (v8157 - v8167)
  t134 = (v8163 - v8192)
  t135 = -(v8167)
  t136 = (v8235 + v8253)
  t137 = (v8291 * v8167)
  t138 = (v8643 * v8645)
  t139 = (v8674 * v8676)
  t140 = (v8720 - v8722)
  t141 = (v8736 * v8718)
  t142 = (v8738 - v8722)
  t143 = concat(0x7fff001fee, ((v3330 == 0) ? 0x1 : 0x0))
  t144 = zext<?>(v8807)
  t145 = concat(0x0, ((v3313 == 0) ? 0x1 : 0x0))
  t146 = concat(extract<63:8>(v8808), (((v3330 == 0) ? 0x1 : 0x0) | ((v3313 == 0) ? 0x1 : 0x0)))
  t147 = concat(0x0, ((v3343 == 0) ? 0x1 : 0x0))
  t148 = concat(0x0, (0x1 | ((v3343 == 0) ? 0x1 : 0x0)))
  t149 = concat(0x0, ((0x1 | ((v3343 == 0) ? 0x1 : 0x0)) | (((v3330 == 0) ? 0x1 : 0x0) | ((v3313 == 0) ? 0x1 : 0x0))))
  t150 = concat(0x0, (((0x1 | ((v3343 == 0) ? 0x1 : 0x0)) | (((v3330 == 0) ? 0x1 : 0x0) | ((v3313 == 0) ? 0x1 : 0x0))) & 0x3))
  t151 = zext<?>(v8856)
  t152 = (v8866 - v8868)
  t153 = (v8859 * v8870)
  t154 = (v8878 + v8868)
  t155 = concat(extract<63:8>(v8870), ((v4062 == 1) ? 0x1 : 0x0))
  t156 = concat(extract<63:8>(v8870), (((v4062 == 1) ? 0x1 : 0x0) & ((v3888 == 1) ? 0x1 : 0x0)))
  t157 = concat(extract<63:8>(v8870), ((((v4062 == 1) ? 0x1 : 0x0) & ((v3888 == 1) ? 0x1 : 0x0)) & ((v3988 == 1) ? 0x1 : 0x0)))
  t158 = zext<?>(v8931)
  t159 = concat(extract<63:8>(v8718), 0x0)
  t160 = concat(0x0, (((v3343 == 0) ? 0x1 : 0x0) | ((v3313 == 0) ? 0x1 : 0x0)))
  t161 = concat(0x0, (0x1 | ((v3330 == 0) ? 0x1 : 0x0)))
  t162 = concat(0x0, ((0x1 | ((v3330 == 0) ? 0x1 : 0x0)) | (((v3343 == 0) ? 0x1 : 0x0) | ((v3313 == 0) ? 0x1 : 0x0))))
  t163 = concat(0x0, (((0x1 | ((v3330 == 0) ? 0x1 : 0x0)) | (((v3343 == 0) ? 0x1 : 0x0) | ((v3313 == 0) ? 0x1 : 0x0))) & 0x3))
  t164 = zext<?>(v9031)
  t165 = (v9136 - v9134)
  t166 = (v9115 - v9156)
  t167 = (v9121 - v9156)
  t168 = (v9127 - v9156)
  t169 = (v9224 + v9216)
  t170 = (v9280 - v9156)
  t171 = (v9324 + v9316)
  t172 = (v9336 - v9156)
  t173 = (v9434 + v9426)
  t174 = (v9495 - v9487)
  t175 = (v9505 + v9497)
  t176 = (v9674 + v7695)
  t177 = (v10067 * v10065)
  t178 = (v10073 >> 0x20)
  t179 = (v10082 >> 0x3c)
  t180 = (v10075 >> (zext<64>(extract<7:0>(v10084)) & 0x3f))
  t181 = (v10091 ^ v10069)
  t182 = (v10098 * v10065)
  t183 = (v10105 ^ v10063)
  t184 = concat(extract<63:8>(v10003), 0x0)
  t185 = (v10120 * v10109)
  t186 = (v10126 ^ v10063)
  t187 = (v10128 ^ v10122)
  t188 = (v10142 * v10109)
  t189 = (v10148 - v10144)
  t190 = extract<63:56>(v2048)
  t191 = extract<55:48>(v2048)
  t192 = extract<47:40>(v2048)
  t193 = extract<39:32>(v2048)
  t194 = extract<31:24>(v2048)
  t195 = extract<23:16>(v2048)
  t196 = extract<15:8>(v2048)
  t197 = extract<63:56>(v2050)
  t198 = extract<55:48>(v2050)
  t199 = extract<47:40>(v2050)
  t200 = extract<39:32>(v2050)
  t201 = extract<31:24>(v2050)
  t202 = extract<23:16>(v2050)
  t203 = extract<15:8>(v2050)
  t204 = extract<63:56>(v2054)
  t205 = extract<55:48>(v2054)
  t206 = extract<47:40>(v2054)
  t207 = extract<39:32>(v2054)
  t208 = extract<31:24>(v2054)
  t209 = extract<23:16>(v2054)
  t210 = extract<15:8>(v2054)
  t211 = extract<63:56>(v2058)
  t212 = extract<55:48>(v2058)
  t213 = extract<47:40>(v2058)
  t214 = extract<39:32>(v2058)
  t215 = extract<31:24>(v2058)
  t216 = extract<23:16>(v2058)
  t217 = extract<15:8>(v2058)
  t218 = extract<63:56>(v2056)
  t219 = extract<55:48>(v2056)
  t220 = extract<47:40>(v2056)
  t221 = extract<39:32>(v2056)
  t222 = extract<31:24>(v2056)
  t223 = extract<23:16>(v2056)
  t224 = extract<15:8>(v2056)
  t225 = extract<63:56>(v2051)
  t226 = extract<55:48>(v2051)
  t227 = extract<47:40>(v2051)
  t228 = extract<39:32>(v2051)
  t229 = extract<31:24>(v2051)
  t230 = extract<23:16>(v2051)
  t231 = extract<15:8>(v2051)
  t232 = extract<63:56>(v2053)
  t233 = extract<55:48>(v2053)
  t234 = extract<47:40>(v2053)
  t235 = extract<39:32>(v2053)
  t236 = extract<31:24>(v2053)
  t237 = extract<23:16>(v2053)
  t238 = extract<15:8>(v2053)
  t239 = extract<63:56>(v2055)
  t240 = extract<55:48>(v2055)
  t241 = extract<47:40>(v2055)
  t242 = extract<39:32>(v2055)
  t243 = extract<31:24>(v2055)
  t244 = extract<23:16>(v2055)
  t245 = extract<15:8>(v2055)
  t246 = extract<63:56>(v2057)
  t247 = extract<55:48>(v2057)
  t248 = extract<47:40>(v2057)
  t249 = extract<39:32>(v2057)
  t250 = extract<31:24>(v2057)
  t251 = extract<23:16>(v2057)
  t252 = extract<15:8>(v2057)
  t253 = extract<63:56>(v2403)
  t254 = extract<55:48>(v2403)
  t255 = extract<47:40>(v2403)
  t256 = extract<39:32>(v2403)
  t257 = extract<31:24>(v2403)
  t258 = extract<23:16>(v2403)
  t259 = extract<15:8>(v2403)
  t260 = extract<63:56>(v2059)
  t261 = extract<55:48>(v2059)
  t262 = extract<47:40>(v2059)
  t263 = extract<39:32>(v2059)
  t264 = extract<31:24>(v2059)
  t265 = extract<23:16>(v2059)
  t266 = extract<15:8>(v2059)
  t267 = extract<63:56>(v2049)
  t268 = extract<55:48>(v2049)
  t269 = extract<47:40>(v2049)
  t270 = extract<39:32>(v2049)
  t271 = extract<31:24>(v2049)
  t272 = extract<23:16>(v2049)
  t273 = extract<15:8>(v2049)
  t274 = extract<63:56>(v3053)
  t275 = extract<55:48>(v3053)
  t276 = extract<47:40>(v3053)
  t277 = extract<39:32>(v3053)
  t278 = extract<31:24>(v3053)
  t279 = extract<23:16>(v3053)
  t280 = extract<15:8>(v3053)
  t281 = extract<63:56>(v3200)
  t282 = extract<55:48>(v3200)
  t283 = extract<47:40>(v3200)
  t284 = extract<39:32>(v3200)
  t285 = extract<31:24>(v3200)
  t286 = extract<23:16>(v3200)
  t287 = extract<15:8>(v3200)
  t288 = (v3291 - v3298)
  t289 = ((v3313 == 0) ? 0x1 : 0x0)
  t290 = ((v3343 == 0) ? 0x1 : 0x0)
  t291 = extract<31:0>(v3628)
  t292 = (v3873 - v3880)
  t293 = ((v3888 == 1) ? 0x1 : 0x0)
  t294 = extract<63:56>(v3708)
  t295 = extract<55:48>(v3708)
  t296 = extract<47:40>(v3708)
  t297 = extract<39:32>(v3708)
  t298 = extract<31:24>(v3708)
  t299 = extract<23:16>(v3708)
  t300 = extract<15:8>(v3708)
  t301 = extract<63:56>(v3871)
  t302 = extract<55:48>(v3871)
  t303 = extract<47:40>(v3871)
  t304 = extract<39:32>(v3871)
  t305 = extract<31:24>(v3871)
  t306 = extract<23:16>(v3871)
  t307 = extract<15:8>(v3871)
  t308 = (v3960 - v3980)
  t309 = ((v3988 == 1) ? 0x1 : 0x0)
  t310 = (v4047 - v4054)
  t311 = ((v4062 == 1) ? 0x1 : 0x0)
  t312 = extract<31:0>(v3990)
  t313 = ((((v3988 == 1) ? 0x1 : 0x0) & ((v3888 == 1) ? 0x1 : 0x0)) & ((v4062 == 1) ? 0x1 : 0x0))
  t314 = zext<?>(v4087)
  t315 = extract<63:56>(v4273)
  t316 = extract<55:48>(v4273)
  t317 = extract<47:40>(v4273)
  t318 = extract<39:32>(v4273)
  t319 = extract<31:24>(v4273)
  t320 = extract<23:16>(v4273)
  t321 = extract<15:8>(v4273)
  t322 = extract<63:56>(v4286)
  t323 = extract<55:48>(v4286)
  t324 = extract<47:40>(v4286)
  t325 = extract<39:32>(v4286)
  t326 = extract<31:24>(v4286)
  t327 = extract<23:16>(v4286)
  t328 = extract<15:8>(v4286)
  t329 = extract<63:56>(v4299)
  t330 = extract<55:48>(v4299)
  t331 = extract<47:40>(v4299)
  t332 = extract<39:32>(v4299)
  t333 = extract<31:24>(v4299)
  t334 = extract<23:16>(v4299)
  t335 = extract<15:8>(v4299)
  t336 = extract<63:56>(v4364)
  t337 = extract<55:48>(v4364)
  t338 = extract<47:40>(v4364)
  t339 = extract<39:32>(v4364)
  t340 = extract<31:24>(v4364)
  t341 = extract<23:16>(v4364)
  t342 = extract<15:8>(v4364)
  t343 = extract<63:56>(v4377)
  t344 = extract<55:48>(v4377)
  t345 = extract<47:40>(v4377)
  t346 = extract<39:32>(v4377)
  t347 = extract<31:24>(v4377)
  t348 = extract<23:16>(v4377)
  t349 = extract<15:8>(v4377)
  t350 = extract<63:56>(v4390)
  t351 = extract<55:48>(v4390)
  t352 = extract<47:40>(v4390)
  t353 = extract<39:32>(v4390)
  t354 = extract<31:24>(v4390)
  t355 = extract<23:16>(v4390)
  t356 = extract<15:8>(v4390)
  t357 = extract<63:56>(v4403)
  t358 = extract<55:48>(v4403)
  t359 = extract<47:40>(v4403)
  t360 = extract<39:32>(v4403)
  t361 = extract<31:24>(v4403)
  t362 = extract<23:16>(v4403)
  t363 = extract<15:8>(v4403)
  t364 = extract<63:56>(v4442)
  t365 = extract<55:48>(v4442)
  t366 = extract<47:40>(v4442)
  t367 = extract<39:32>(v4442)
  t368 = extract<31:24>(v4442)
  t369 = extract<23:16>(v4442)
  t370 = extract<15:8>(v4442)
  t371 = extract<63:56>(v5371)
  t372 = extract<55:48>(v5371)
  t373 = extract<47:40>(v5371)
  t374 = extract<39:32>(v5371)
  t375 = extract<31:24>(v5371)
  t376 = extract<23:16>(v5371)
  t377 = extract<15:8>(v5371)
  t378 = extract<63:56>(v5496)
  t379 = extract<55:48>(v5496)
  t380 = extract<47:40>(v5496)
  t381 = extract<39:32>(v5496)
  t382 = extract<31:24>(v5496)
  t383 = extract<23:16>(v5496)
  t384 = extract<15:8>(v5496)
  t385 = extract<63:56>(v5511)
  t386 = extract<55:48>(v5511)
  t387 = extract<47:40>(v5511)
  t388 = extract<39:32>(v5511)
  t389 = extract<31:24>(v5511)
  t390 = extract<23:16>(v5511)
  t391 = extract<15:8>(v5511)
  t392 = extract<63:56>(v5541)
  t393 = extract<55:48>(v5541)
  t394 = extract<47:40>(v5541)
  t395 = extract<39:32>(v5541)
  t396 = extract<31:24>(v5541)
  t397 = extract<23:16>(v5541)
  t398 = extract<15:8>(v5541)
  t399 = extract<63:56>(v5556)
  t400 = extract<55:48>(v5556)
  t401 = extract<47:40>(v5556)
  t402 = extract<39:32>(v5556)
  t403 = extract<31:24>(v5556)
  t404 = extract<23:16>(v5556)
  t405 = extract<15:8>(v5556)
  t406 = extract<63:56>(v5571)
  t407 = extract<55:48>(v5571)
  t408 = extract<47:40>(v5571)
  t409 = extract<39:32>(v5571)
  t410 = extract<31:24>(v5571)
  t411 = extract<23:16>(v5571)
  t412 = extract<15:8>(v5571)
  t413 = extract<63:56>(v5586)
  t414 = extract<55:48>(v5586)
  t415 = extract<47:40>(v5586)
  t416 = extract<39:32>(v5586)
  t417 = extract<31:24>(v5586)
  t418 = extract<23:16>(v5586)
  t419 = extract<15:8>(v5586)
  t420 = extract<31:0>(v6557)
  t421 = (v6559 & 0x1ffffff)
  t422 = extract<31:0>((0xffffffffffffffff + v6557))
  t423 = (v6572 & 0x1ffffff)
  t424 = extract<31:0>(v6585)
  t425 = (v6592 & 0x1ffffff)
  t426 = (v6564 - v6575)
  t427 = (extract<31:0>(v6585) + 0x1ffffff)
  t428 = (v6620 + extract<31:0>(v6618))
  t429 = (v6629 & 0x1ffffff)
  t430 = (v6595 - v6640)
  t431 = ((((~(v6612) & ~(v6616)) == 1) ? 0x1 : 0x0) | (((~(v6673) & ~(v6677)) == 1) ? 0x1 : 0x0))
  t432 = zext<?>(v6701)
  t433 = (v6702 + extract<31:0>(v6664))
  t434 = (v6705 - 0x1)
  t435 = extract<63:56>(v7444)
  t436 = extract<55:48>(v7444)
  t437 = extract<47:40>(v7444)
  t438 = extract<39:32>(v7444)
  t439 = extract<31:24>(v7444)
  t440 = extract<23:16>(v7444)
  t441 = extract<15:8>(v7444)
  t442 = extract<63:56>(v7695)
  t443 = extract<55:48>(v7695)
  t444 = extract<47:40>(v7695)
  t445 = extract<39:32>(v7695)
  t446 = extract<31:24>(v7695)
  t447 = extract<23:16>(v7695)
  t448 = extract<15:8>(v7695)
  t449 = extract<63:56>(v7992)
  t450 = extract<55:48>(v7992)
  t451 = extract<47:40>(v7992)
  t452 = extract<39:32>(v7992)
  t453 = extract<31:24>(v7992)
  t454 = extract<23:16>(v7992)
  t455 = extract<15:8>(v7992)
  t456 = extract<63:56>(v8092)
  t457 = extract<55:48>(v8092)
  t458 = extract<47:40>(v8092)
  t459 = extract<39:32>(v8092)
  t460 = extract<31:24>(v8092)
  t461 = extract<23:16>(v8092)
  t462 = extract<15:8>(v8092)
  t463 = extract<63:56>(v8136)
  t464 = extract<55:48>(v8136)
  t465 = extract<47:40>(v8136)
  t466 = extract<39:32>(v8136)
  t467 = extract<31:24>(v8136)
  t468 = extract<23:16>(v8136)
  t469 = extract<15:8>(v8136)
  t470 = extract<63:56>(v8329)
  t471 = extract<55:48>(v8329)
  t472 = extract<47:40>(v8329)
  t473 = extract<39:32>(v8329)
  t474 = extract<31:24>(v8329)
  t475 = extract<23:16>(v8329)
  t476 = extract<15:8>(v8329)
  t477 = extract<63:56>(v8655)
  t478 = extract<55:48>(v8655)
  t479 = extract<47:40>(v8655)
  t480 = extract<39:32>(v8655)
  t481 = extract<31:24>(v8655)
  t482 = extract<23:16>(v8655)
  t483 = extract<15:8>(v8655)
  t484 = extract<63:56>(v8686)
  t485 = extract<55:48>(v8686)
  t486 = extract<47:40>(v8686)
  t487 = extract<39:32>(v8686)
  t488 = extract<31:24>(v8686)
  t489 = extract<23:16>(v8686)
  t490 = extract<15:8>(v8686)
  t491 = extract<63:56>(v8770)
  t492 = extract<55:48>(v8770)
  t493 = extract<47:40>(v8770)
  t494 = extract<39:32>(v8770)
  t495 = extract<31:24>(v8770)
  t496 = extract<23:16>(v8770)
  t497 = extract<15:8>(v8770)
  t498 = extract<31:0>(v8805)
  t499 = (((0x1 | ((v3343 == 0) ? 0x1 : 0x0)) | (((v3330 == 0) ? 0x1 : 0x0) | ((v3313 == 0) ? 0x1 : 0x0))) & 0x3)
  t500 = zext<?>(v8855)
  t501 = ((((v4062 == 1) ? 0x1 : 0x0) & ((v3888 == 1) ? 0x1 : 0x0)) & ((v3988 == 1) ? 0x1 : 0x0))
  t502 = zext<?>(v8930)
  t503 = (((0x1 | ((v3330 == 0) ? 0x1 : 0x0)) | (((v3343 == 0) ? 0x1 : 0x0) | ((v3313 == 0) ? 0x1 : 0x0))) & 0x3)
  t504 = zext<?>(v9030)
  t505 = extract<63:56>(v8882)
  t506 = extract<55:48>(v8882)
  t507 = extract<47:40>(v8882)
  t508 = extract<39:32>(v8882)
  t509 = extract<31:24>(v8882)
  t510 = extract<23:16>(v8882)
  t511 = extract<15:8>(v8882)
  t512 = extract<63:56>(v9450)
  t513 = extract<55:48>(v9450)
  t514 = extract<47:40>(v9450)
  t515 = extract<39:32>(v9450)
  t516 = extract<31:24>(v9450)
  t517 = extract<23:16>(v9450)
  t518 = extract<15:8>(v9450)
  t519 = extract<63:56>(v9973)
  t520 = extract<55:48>(v9973)
  t521 = extract<47:40>(v9973)
  t522 = extract<39:32>(v9973)
  t523 = extract<31:24>(v9973)
  t524 = extract<23:16>(v9973)
  t525 = extract<15:8>(v9973)
  t526 = extract<63:56>(v10003)
  t527 = extract<55:48>(v10003)
  t528 = extract<47:40>(v10003)
  t529 = extract<39:32>(v10003)
  t530 = extract<31:24>(v10003)
  t531 = extract<23:16>(v10003)
  t532 = extract<15:8>(v10003)
  t533 = extract<7:0>(v10144)
  t534 = (0x2 * extract<7:0>(v10144))
  t535 = (0x3 * extract<7:0>(v10144))
  t536 = (0x4 * extract<7:0>(v10144))
  t537 = (0x5 * extract<7:0>(v10144))
  t538 = (0x6 * extract<7:0>(v10144))
  t539 = (0x7 * extract<7:0>(v10144))
  t540 = (0x8 * extract<7:0>(v10144))
  t541 = (0x9 * extract<7:0>(v10144))
  t542 = (0xa * extract<7:0>(v10144))
  t543 = (0xb * extract<7:0>(v10144))
  t544 = (0xc * extract<7:0>(v10144))
  t545 = (0xd * extract<7:0>(v10144))
  t546 = (0xe * extract<7:0>(v10144))
  t547 = (0xf * extract<7:0>(v10144))
  t548 = (0x10 * extract<7:0>(v10144))
  t549 = (0x11 * extract<7:0>(v10144))
  t550 = (0x12 * extract<7:0>(v10144))
  t551 = (0x13 * extract<7:0>(v10144))
  t552 = (0x14 * extract<7:0>(v10144))
  t553 = (0x15 * extract<7:0>(v10144))
  t554 = (0x16 * extract<7:0>(v10144))
  t555 = (0x17 * extract<7:0>(v10144))
  t556 = (0x18 * extract<7:0>(v10144))
  t557 = (0x19 * extract<7:0>(v10144))
  t558 = (0x1a * extract<7:0>(v10144))
  t559 = (0x1b * extract<7:0>(v10144))
  t560 = (0x1c * extract<7:0>(v10144))
  t561 = (0x1d * extract<7:0>(v10144))
  t562 = (0x1e * extract<7:0>(v10144))
  t563 = (0x1f * extract<7:0>(v10144))
  t564 = (0x20 * extract<7:0>(v10144))
  t565 = (0x21 * extract<7:0>(v10144))
  t566 = (0x22 * extract<7:0>(v10144))
  t567 = (0x23 * extract<7:0>(v10144))
  t568 = (0x24 * extract<7:0>(v10144))
  t569 = (0x25 * extract<7:0>(v10144))
  t570 = (0x26 * extract<7:0>(v10144))
  t571 = (0x27 * extract<7:0>(v10144))
  t572 = (0x28 * extract<7:0>(v10144))
  t573 = (0x29 * extract<7:0>(v10144))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b24527: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140aab971: mov rbp, rsp
    rbp = v2770;

    // 0x140aab97b: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140aab983: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140aab9aa: mov rcx, rax
    rcx = v2807;

    // 0x140aab9fd: mov r13, rdi
    r13 = v2923;

    // 0x140aaba1e: or rdi, r15
    rdi = v2955;

    // 0x140aaba25: imul rax, rdi
    rax = v2849;

    // 0x140aaba42: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140aaba5e: mov rdi, rax
    rdi = v3034;

    // 0x140aaba61: mov rsi, rax
    rsi = v3034;

    // 0x140aaba64: xor rdi, rdx
    rdi = t1;

    // 0x140aaba67: imul rdi, rdx
    rdi = t2;

    // 0x140aaba6b: mov rcx, rdi
    rcx = v3062;

    // 0x140aaba6e: shr rcx, 0x3c
    rcx = t3;

    // 0x140aaba72: mov rax, rdi
    rax = v3062;

    // 0x140aaba75: shr rax, 0x20
    rax = t4;

    // 0x140aaba79: shr rax, cl
    rax = t5;

    // 0x140aaba7c: xor rax, rdi
    rax = t6;

    // 0x140aaba7f: imul rax, rdx
    rax = t7;

    // 0x140aaba8d: mov r8, rsi
    r8 = v3053;

    // 0x140aaba90: xor r8, rdi
    r8 = t8;

    // 0x140aaba93: imul r8, rdi
    r8 = t9;

    // 0x140aaba97: mov rcx, r8
    rcx = v3113;

    // 0x140aaba9a: shr rcx, 0x3c
    rcx = t10;

    // 0x140aaba9e: mov rbx, r8
    rbx = v3113;

    // 0x140aabaa1: shr rbx, 0x20
    rbx = t11;

    // 0x140aabaa5: shr rbx, cl
    rbx = t12;

    // 0x140aabab2: mov r10, rsi
    r10 = v3053;

    // 0x140aabab9: xor r10, r9
    r10 = t13;

    // 0x140aababc: imul r10, r9
    r10 = t14;

    // 0x140aabac0: mov rcx, r10
    rcx = v3164;

    // 0x140aabac3: shr rcx, 0x3c
    rcx = t15;

    // 0x140aabac7: mov rdx, r10
    rdx = v3164;

    // 0x140aabaca: shr rdx, 0x20
    rdx = t16;

    // 0x140aabace: shr rdx, cl
    rdx = t17;

    // 0x140aabad1: xor rbx, r8
    rbx = t18;

    // 0x140aabad4: imul rbx, rdi
    rbx = t19;

    // 0x140aabad8: xor rdx, r10
    rdx = t20;

    // 0x140aabadb: imul rdx, r9
    rdx = t21;

    // 0x140aabae9: mov r8, rsi
    r8 = v3053;

    // 0x140aabaec: xor r8, rdi
    r8 = t22;

    // 0x140aabaef: imul r8, rdi
    r8 = t23;

    // 0x140aabaf3: mov rcx, r8
    rcx = v3226;

    // 0x140aabaf6: shr rcx, 0x3c
    rcx = t24;

    // 0x140aabafa: mov r9, r8
    r9 = v3226;

    // 0x140aabafd: shr r9, 0x20
    r9 = t25;

    // 0x140aabb01: shr r9, cl
    r9 = t26;

    // 0x140aabb04: xor r9, r8
    r9 = t27;

    // 0x140aabb07: imul r9, rdi
    r9 = t28;

    // 0x140aabb12: xor rax, rbx
    rax = t29;

    // 0x140aabb15: xor rdx, rbx
    rdx = t30;

    // 0x140aabb18: xor r9, rbx
    r9 = t31;

    // 0x140aabb2a: sete dil
    rdi = t32;

    // 0x140aabb2e: mov rsi, rdi
    rsi = v3315;

    // 0x140aabb3f: xor rcx, rdx
    rcx = t33;

    // 0x140aabb50: xor rdx, rax
    rdx = t34;

    // 0x140aabb57: or rdx, rcx
    rdx = t35;

    // 0x140aabb5a: sete al
    rax = t36;

    // 0x140aabb5d: and al, r13b
    rax = t37;

    // 0x140aabb6f: mov r8, rcx
    r8 = v3365;

    // 0x140aabb72: mov r9, rcx
    r9 = v3365;

    // 0x140aabb7c: mov rcx, r8
    rcx = v3380;

    // 0x140aabb83: mov rdx, r8
    rdx = v3380;

    // 0x140aabba7: mov rdi, r9
    rdi = v3371;

    // 0x140aabbb1: mov rcx, rdi
    rcx = v3451;

    // 0x140aabbb8: mov rsi, rdi
    rsi = v3451;

    // 0x140aabbe9: sete bl
    rbx = t38;

    // 0x140aabbf9: mov rdi, r9
    rdi = v3371;

    // 0x140aabc0a: mov rcx, rdi
    rcx = v3560;

    // 0x140aabc11: mov r8, rdi
    r8 = v3560;

    // 0x140aabc39: sete r10b
    r10 = t39;

    // 0x140aabc4b: mov rdi, r9
    rdi = v3371;

    // 0x140aabc55: mov rcx, rdi
    rcx = v3645;

    // 0x140aabc5c: mov r8, rdi
    r8 = v3645;

    // 0x140aabc7d: sete r14b
    r14 = t40;

    // 0x140aabc85: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140aabc94: mov r8, rdx
    r8 = v3708;

    // 0x140aabc97: xor r8, rsi
    r8 = t41;

    // 0x140aabc9a: imul r8, rsi
    r8 = t42;

    // 0x140aabc9e: mov rcx, r8
    rcx = v3721;

    // 0x140aabca1: shr rcx, 0x3c
    rcx = t43;

    // 0x140aabca5: mov rdi, r8
    rdi = v3721;

    // 0x140aabca8: shr rdi, 0x20
    rdi = t44;

    // 0x140aabcac: shr rdi, cl
    rdi = t45;

    // 0x140aabcaf: xor rdi, r8
    rdi = t46;

    // 0x140aabcbc: mov rax, rdx
    rax = v3708;

    // 0x140aabcbf: xor rax, r8
    rax = t47;

    // 0x140aabcc2: imul rax, r8
    rax = t48;

    // 0x140aabcc6: mov rcx, rax
    rcx = v3768;

    // 0x140aabcc9: shr rcx, 0x3c
    rcx = t49;

    // 0x140aabccd: mov r9, rax
    r9 = v3768;

    // 0x140aabcd0: shr r9, 0x20
    r9 = t50;

    // 0x140aabcd4: shr r9, cl
    r9 = t51;

    // 0x140aabcd7: imul rdi, rsi
    rdi = t52;

    // 0x140aabcdb: xor r9, rax
    r9 = t53;

    // 0x140aabcde: imul r9, r8
    r9 = t54;

    // 0x140aabce2: mov ecx, r10d
    rcx = t55;

    // 0x140aabce5: and cl, bl
    rcx = t56;

    // 0x140aabce7: and cl, r14b
    rcx = t56;

    // 0x140aabcf8: mov r13, r11
    r13 = v2794;

    // 0x140aabd05: mov r15, qword ptr [rbp - 0x90]
    r15 = v3036;

    // 0x140aabd0f: mov r11, r9
    r11 = v3808;

    // 0x140aabd12: xor rdi, r9
    rdi = t57;

    // 0x140aabd22: sete sil
    rsi = t58;

    // 0x140aabd34: mov r8, rdx
    r8 = v3708;

    // 0x140aabd37: mov rax, rdx
    rax = v3708;

    // 0x140aabd41: xor r8, rdi
    r8 = t59;

    // 0x140aabd44: imul r8, rdi
    r8 = t60;

    // 0x140aabd48: mov rcx, r8
    rcx = v3920;

    // 0x140aabd4b: shr rcx, 0x3c
    rcx = t61;

    // 0x140aabd4f: mov r9, r8
    r9 = v3920;

    // 0x140aabd52: shr r9, 0x20
    r9 = t62;

    // 0x140aabd56: shr r9, cl
    r9 = t63;

    // 0x140aabd59: xor r9, r8
    r9 = t64;

    // 0x140aabd5c: imul r9, rdi
    r9 = t65;

    // 0x140aabd60: xor r9, r11
    r9 = t66;

    // 0x140aabd63: mov rdx, r11
    rdx = v3871;

    // 0x140aabd7a: sete r11b
    r11 = t67;

    // 0x140aabd8c: mov r8, rax
    r8 = v3900;

    // 0x140aabd8f: xor r8, rdi
    r8 = t68;

    // 0x140aabd92: imul r8, rdi
    r8 = t69;

    // 0x140aabd96: mov rcx, r8
    rcx = v4007;

    // 0x140aabd99: shr rcx, 0x3c
    rcx = t70;

    // 0x140aabd9d: mov r9, r8
    r9 = v4007;

    // 0x140aabda0: shr r9, 0x20
    r9 = t71;

    // 0x140aabda4: shr r9, cl
    r9 = t72;

    // 0x140aabda7: xor r9, r8
    r9 = t73;

    // 0x140aabdaa: imul r9, rdi
    r9 = t74;

    // 0x140aabdae: xor r9, rdx
    r9 = t75;

    // 0x140aabdbe: sete dil
    rdi = t76;

    // 0x140aabdc6: mov ecx, r11d
    rcx = t77;

    // 0x140aabdc9: and cl, sil
    rcx = t78;

    // 0x140aabdcc: and cl, dil
    rcx = t79;

    // 0x140aabdcf: movzx eax, cl
    rax = t80;

    // 0x140aabdd5: mov r8, r15
    r8 = v3862;

    // 0x140aabdd8: mov rsi, rax
    rsi = v4091;

    // 0x140aabdec: or r14, rcx
    r14 = v4113;

    // 0x140aabe0b: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2955;

    // 0x140aabe12: or rcx, rax
    rcx = v4175;

    // 0x140aabe1d: or rcx, rax
    rcx = v4177;

    // 0x140aabe20: or rcx, rsi
    rcx = v4197;

    // 0x140aabe23: or rcx, r14
    rcx = v4204;

    // 0x140aabe26: or rcx, qword ptr [rbp - 0x58]
    rcx = v4211;

    // 0x140aabe34: imul rax, rcx
    rax = v4225;

    // 0x140aabe64: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140aabe6f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140aabe7b: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140aabe87: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140aabe96: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140aabebd: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140aabecc: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140aabedb: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140aabee7: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140aabef6: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140aabf23: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140aabf3c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2998;

    // 0x140aabf51: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2807;

    // 0x140aabf55: mov rcx, rsi
    rcx = v4470;

    // 0x140aabf68: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2968;

    // 0x140aabf6c: imul rdx, rdi
    rdx = v4484;

    // 0x140aabf70: mov r10, qword ptr [rbp - 0x38]
    r10 = v2792;

    // 0x140aabf96: mov rcx, rsi
    rcx = v4470;

    // 0x140aabfa9: imul rdx, rdi
    rdx = v4541;

    // 0x140aabfd2: mov rdx, r10
    rdx = v4498;

    // 0x140aabff3: mov r10, rcx
    r10 = v4626;

    // 0x140aac166: mov r15, rdx
    r15 = v5025;

    // 0x140aac16e: mov r11, r9
    r11 = v4459;

    // 0x140aac187: mov rcx, r9
    rcx = v4459;

    // 0x140aac1e0: mov r14, qword ptr [rbp - 0x18]
    r14 = v4571;

    // 0x140aac1ef: mov rdx, r14
    rdx = v5211;

    // 0x140aac23c: mov rax, qword ptr [rbp - 0x80]
    rax = v4377;

    // 0x140aac240: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4901;

    // 0x140aac25b: or rax, r13
    rax = v5223;

    // 0x140aac283: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4286;

    // 0x140aac28a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4916;

    // 0x140aac292: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4364;

    // 0x140aac299: mov rdi, qword ptr [rbp - 0x168]
    rdi = v4931;

    // 0x140aac2a4: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3371;

    // 0x140aac2ab: mov rdi, qword ptr [rbp - 0x160]
    rdi = v4946;

    // 0x140aac2b6: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4299;

    // 0x140aac2bd: mov rdi, qword ptr [rbp - 0x158]
    rdi = v4961;

    // 0x140aac2c8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3053;

    // 0x140aac2cc: mov rdi, qword ptr [rbp - 0x150]
    rdi = v4976;

    // 0x140aac2d7: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4390;

    // 0x140aac2de: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4991;

    // 0x140aac2e9: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4403;

    // 0x140aac2f0: mov rdi, qword ptr [rbp - 0x140]
    rdi = v5006;

    // 0x140aac31d: or rax, rdx
    rax = v5656;

    // 0x140aac320: mov rcx, r8
    rcx = v5369;

    // 0x140aac323: mov rbx, r8
    rbx = v5369;

    // 0x140aac326: sub rcx, rax
    rcx = v5679;

    // 0x140aac329: mov r9, qword ptr [rbp - 0x28]
    r9 = v2968;

    // 0x140aac32d: imul rcx, r9
    rcx = v5683;

    // 0x140aac33b: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3849;

    // 0x140aac345: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2792;

    // 0x140aac34c: sub rdx, rax
    rdx = v5710;

    // 0x140aac34f: add rax, rcx
    rax = v5693;

    // 0x140aac367: mov r12, qword ptr [rbp - 0x90]
    r12 = v3036;

    // 0x140aac37b: mov r11, qword ptr [rbp - 0x78]
    r11 = v4338;

    // 0x140aac37f: sub r11, rdi
    r11 = v5773;

    // 0x140aac38b: mov r10, qword ptr [rbp - 0x70]
    r10 = v4325;

    // 0x140aac38f: sbb r10, r8
    r10 = v5796;

    // 0x140aac39a: add r11, rdi
    r11 = v5760;

    // 0x140aac3c0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2807;

    // 0x140aac3d4: imul rdx, r9
    rdx = v5876;

    // 0x140aac3db: mov r9, rsi
    r9 = v5708;

    // 0x140aac3fc: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4597;

    // 0x140aac452: mov rdi, r8
    rdi = v5908;

    // 0x140aac46d: or rdi, rsi
    rdi = v5995;

    // 0x140aac49d: add rcx, rdi
    rcx = v6112;

    // 0x140aac4a0: mov r11, qword ptr [rbp - 0x48]
    r11 = v2923;

    // 0x140aac4b5: add rdx, rcx
    rdx = v5975;

    // 0x140aac4d5: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4312;

    // 0x140aac4dc: mov r8, r9
    r8 = v6187;

    // 0x140aac4e5: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2904;

    // 0x140aac4f0: sub r8, rdx
    r8 = v6199;

    // 0x140aac4f3: sub r8, rcx
    r8 = v6213;

    // 0x140aac503: add rcx, rsi
    rcx = v6100;

    // 0x140aac506: add rcx, rdx
    rcx = v6239;

    // 0x140aac50d: add rcx, rdi
    rcx = v6247;

    // 0x140aac51d: mov r8, qword ptr [rbp - 0x68]
    r8 = v5033;

    // 0x140aac528: mov rdi, r8
    rdi = v6276;

    // 0x140aac52b: mov r10, r8
    r10 = v6276;

    // 0x140aac53b: mov r8, rdi
    r8 = v6314;

    // 0x140aac542: or r8, rsi
    r8 = v6280;

    // 0x140aac561: or r8, rsi
    r8 = v6383;

    // 0x140aac58d: add rdx, rsi
    rdx = v6269;

    // 0x140aac5a0: mov r10, qword ptr [rbp - 0x38]
    r10 = v2792;

    // 0x140aac5a4: mov r8, r10
    r8 = v6467;

    // 0x140aac5b1: sub r8, rdx
    r8 = v6479;

    // 0x140aac5b4: sub r8, rsi
    r8 = v6491;

    // 0x140aac5c4: add rsi, rdi
    rsi = v6408;

    // 0x140aac5c7: add rsi, rdx
    rsi = v6517;

    // 0x140aac5d7: mov r11, r12
    r11 = v5754;

    // 0x140aac5de: add rax, r9
    rax = v6535;

    // 0x140aac5e1: mov r12, qword ptr [rbp - 0x50]
    r12 = v3053;

    // 0x140aac5e5: mov edx, r12d
    rdx = t81;

    // 0x140aac5ee: and edx, r8d
    rdx = t82;

    // 0x140aac5f1: lea esi, [r12 - 1]
    rsi = t83;

    // 0x140aac5f6: and esi, r8d
    rsi = t84;

    // 0x140aac5f9: mov r15, r12
    r15 = v6557;

    // 0x140aac5fc: shr r15, 0x19
    r15 = t85;

    // 0x140aac600: mov edi, r15d
    rdi = t86;

    // 0x140aac603: and edi, r8d
    rdi = t87;

    // 0x140aac60a: seta bl
    rbx = t88;

    // 0x140aac60d: add r15d, r8d
    r15 = t89;

    // 0x140aac610: add r15d, ebx
    r15 = t90;

    // 0x140aac613: mov edx, r15d
    rdx = t90;

    // 0x140aac616: and edx, r8d
    rdx = t91;

    // 0x140aac619: shl r15, 0x19
    r15 = t92;

    // 0x140aac61d: or r15, rsi
    r15 = t93;

    // 0x140aac620: mov rsi, r12
    rsi = v6557;

    // 0x140aac623: shr rsi, 0x32
    rsi = t94;

    // 0x140aac629: seta dl
    rdx = t95;

    // 0x140aac63a: or bl, dl
    rbx = t96;

    // 0x140aac63c: movzx eax, bl
    rax = t97;

    // 0x140aac63f: add eax, esi
    rax = t98;

    // 0x140aac641: dec eax
    rax = t99;

    // 0x140aac643: and r15, r14
    r15 = t100;

    // 0x140aac646: shl rax, 0x32
    rax = t101;

    // 0x140aac64a: or r15, rax
    r15 = t102;

    // 0x140aac65a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2807;

    // 0x140aac675: mov rdx, r9
    rdx = v6772;

    // 0x140aac678: sub rdx, r15
    rdx = t103;

    // 0x140aac67b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2968;

    // 0x140aac67f: imul rdx, rsi
    rdx = v6776;

    // 0x140aac683: imul rcx, rsi
    rcx = v6764;

    // 0x140aac68d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5908;

    // 0x140aac6a3: mov rax, qword ptr [rcx + rax]
    rax = v5950;

    // 0x140aac6b8: mov r8, qword ptr [rbp - 0x40]
    r8 = v4597;

    // 0x140aac75c: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3371;

    // 0x140aac763: mov rsi, r10
    rsi = v7034;

    // 0x140aac76d: mov rcx, rsi
    rcx = v7045;

    // 0x140aac774: mov r9, rsi
    r9 = v7045;

    // 0x140aac788: mov r8, r10
    r8 = v7034;

    // 0x140aac792: mov rcx, r8
    rcx = v7085;

    // 0x140aac799: mov rax, r8
    rax = v7085;

    // 0x140aac7bb: mov rsi, r10
    rsi = v7034;

    // 0x140aac7c5: mov rcx, rsi
    rcx = v7147;

    // 0x140aac7cc: mov rdi, rsi
    rdi = v7147;

    // 0x140aac7ea: mov rsi, r10
    rsi = v7034;

    // 0x140aac7f4: mov rcx, rsi
    rcx = v7205;

    // 0x140aac7fb: mov r8, rsi
    r8 = v7205;

    // 0x140aac850: mov r8, r10
    r8 = v7034;

    // 0x140aac85a: mov rcx, r8
    rcx = v7325;

    // 0x140aac861: mov rbx, r8
    rbx = v7325;

    // 0x140aac899: mov rdi, r12
    rdi = v6557;

    // 0x140aac89c: xor rdi, rax
    rdi = t104;

    // 0x140aac89f: imul rdi, rax
    rdi = t105;

    // 0x140aac8a3: mov rcx, rdi
    rcx = v7404;

    // 0x140aac8a6: shr rcx, 0x3c
    rcx = t106;

    // 0x140aac8aa: mov r8, rdi
    r8 = v7404;

    // 0x140aac8ad: shr r8, 0x20
    r8 = t107;

    // 0x140aac8b1: shr r8, cl
    r8 = t108;

    // 0x140aac8b4: xor r8, rdi
    r8 = t109;

    // 0x140aac8b7: imul r8, rax
    r8 = t110;

    // 0x140aac8bb: xor r8, qword ptr [rbp - 0x88]
    r8 = t111;

    // 0x140aac8ce: mov rax, qword ptr [rbp - 0x48]
    rax = v2923;

    // 0x140aac8e3: sub rcx, rdx
    rcx = v7488;

    // 0x140aac8ea: add rcx, rdx
    rcx = v7462;

    // 0x140aac8ed: mov rdx, r8
    rdx = v7444;

    // 0x140aac8f0: sub rdx, rcx
    rdx = v7510;

    // 0x140aac8fd: add rax, rdx
    rax = t112;

    // 0x140aac900: mov r9, qword ptr [rbp - 0x58]
    r9 = v3411;

    // 0x140aac908: add rax, rcx
    rax = v7502;

    // 0x140aac915: mov rdi, r10
    rdi = v7034;

    // 0x140aac91f: mov rcx, rdi
    rcx = v7555;

    // 0x140aac926: mov r8, rdi
    r8 = v7555;

    // 0x140aac948: sub rdx, rax
    rdx = v7602;

    // 0x140aac94b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4184;

    // 0x140aac953: sub r8, rax
    r8 = v7595;

    // 0x140aac956: sub r8, rdx
    r8 = v7618;

    // 0x140aac963: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3708;

    // 0x140aac96a: xor r14, rbx
    r14 = t113;

    // 0x140aac96d: imul r14, rbx
    r14 = t114;

    // 0x140aac971: mov rcx, r14
    rcx = v7645;

    // 0x140aac974: shr rcx, 0x3c
    rcx = t115;

    // 0x140aac978: mov rdi, r14
    rdi = v7645;

    // 0x140aac97b: shr rdi, 0x20
    rdi = t116;

    // 0x140aac97f: shr rdi, cl
    rdi = t117;

    // 0x140aac98f: xor rdi, r14
    rdi = t118;

    // 0x140aac992: imul rdi, rbx
    rdi = t119;

    // 0x140aac996: xor rdi, qword ptr [rbp - 0x178]
    rdi = t120;

    // 0x140aac9ad: add r8, rax
    r8 = v7536;

    // 0x140aac9b0: mov rbx, rdi
    rbx = v7695;

    // 0x140aac9b3: sub rbx, rax
    rbx = v7727;

    // 0x140aac9b6: sub rbx, rdx
    rbx = v7729;

    // 0x140aac9b9: sub rbx, rcx
    rbx = v7737;

    // 0x140aac9c6: sub rax, r8
    rax = v7753;

    // 0x140aac9c9: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4113;

    // 0x140aac9d4: sub rbx, rax
    rbx = v7745;

    // 0x140aac9e1: add rcx, rbx
    rcx = t121;

    // 0x140aac9e4: add r8, qword ptr [rbp - 0x118]
    r8 = v4260;

    // 0x140aac9eb: add r8, rax
    r8 = v7787;

    // 0x140aac9fb: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4091;

    // 0x140aaca06: add rax, rcx
    rax = v7805;

    // 0x140aaca09: mov r8, rax
    r8 = v7819;

    // 0x140aaca2d: xor rax, qword ptr [rbp - 0x98]
    rax = t122;

    // 0x140aaca34: mov rdi, qword ptr [rbp - 0x170]
    rdi = v4273;

    // 0x140aaca3b: mov rcx, rdi
    rcx = v7866;

    // 0x140aaca3e: sub rcx, rax
    rcx = t123;

    // 0x140aaca41: mov rdx, r12
    rdx = v7486;

    // 0x140aaca44: or rdx, r11
    rdx = v7386;

    // 0x140aaca47: or rdx, r9
    rdx = v7530;

    // 0x140aaca4e: add rax, rdx
    rax = v7859;

    // 0x140aaca51: mov r9, r10
    r9 = v7034;

    // 0x140aaca54: sub r9, rax
    r9 = t124;

    // 0x140aaca5b: add rdx, r9
    rdx = v7916;

    // 0x140aaca5e: sub rcx, rdx
    rcx = v7870;

    // 0x140aaca6b: imul rdx, rdi
    rdx = t125;

    // 0x140aaca6f: sub rdx, rax
    rdx = t126;

    // 0x140aaca72: sub rdx, r9
    rdx = v7942;

    // 0x140aaca75: add r9, rax
    r9 = v7898;

    // 0x140aaca78: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4126;

    // 0x140aaca83: sub rdx, rcx
    rdx = v7950;

    // 0x140aaca86: add r9, rcx
    r9 = v7958;

    // 0x140aaca8d: add r9, rdx
    r9 = v7980;

    // 0x140aaca90: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2673;

    // 0x140aacaab: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3708;

    // 0x140aacab2: sub rdx, rax
    rdx = t127;

    // 0x140aacabf: add rcx, rdx
    rcx = t128;

    // 0x140aacac2: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v2874;

    // 0x140aacac9: or rdx, qword ptr [rbp - 0x190]
    rdx = v8053;

    // 0x140aacad0: mov r9, rbx
    r9 = v7813;

    // 0x140aacad3: or rdx, rbx
    rdx = v8055;

    // 0x140aacad6: or rdx, rsi
    rdx = v8064;

    // 0x140aacad9: imul rdx, rcx
    rdx = v8045;

    // 0x140aacaea: add rcx, rdx
    rcx = t129;

    // 0x140aacaf1: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4286;

    // 0x140aacaf8: sub rdi, rcx
    rdi = t130;

    // 0x140aacafb: mov rax, rbx
    rax = v7813;

    // 0x140aacafe: mov r10, r14
    r10 = v7763;

    // 0x140aacb01: or rax, r14
    rax = v7763;

    // 0x140aacb08: add rax, rcx
    rax = v8111;

    // 0x140aacb19: imul rdx, r15
    rdx = t131;

    // 0x140aacb27: imul rcx, r15
    rcx = t132;

    // 0x140aacb2b: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v4299;

    // 0x140aacb32: sub rdx, rbx
    rdx = t133;

    // 0x140aacb3d: lea rax, [rdx + rbx]
    rax = v8167;

    // 0x140aacb41: sub rcx, rax
    rcx = t134;

    // 0x140aacb44: mov r15, qword ptr [rbp - 0x58]
    r15 = v3411;

    // 0x140aacb4c: add rax, rcx
    rax = v8192;

    // 0x140aacb4f: add rcx, rdx
    rcx = v8188;

    // 0x140aacb6f: mov rdx, rcx
    rdx = v8243;

    // 0x140aacb72: sub rdx, rbx
    rdx = t135;

    // 0x140aacb75: add r8, rdx
    r8 = t136;

    // 0x140aacb78: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4184;

    // 0x140aacb80: add rax, r8
    rax = v8208;

    // 0x140aacb83: sub rcx, r8
    rcx = v8243;

    // 0x140aacb90: imul rdx, rbx
    rdx = t137;

    // 0x140aacb94: add rdx, rcx
    rdx = v8293;

    // 0x140aacb9b: add rax, rcx
    rax = v8275;

    // 0x140aacb9e: sub rdx, rcx
    rdx = v8297;

    // 0x140aacba5: add rdx, rax
    rdx = v8309;

    // 0x140aacbb9: mov r13, qword ptr [rbp - 0x38]
    r13 = v2792;

    // 0x140aacbe0: sub rax, rcx
    rax = v8372;

    // 0x140aacbf0: add rcx, r13
    rcx = v8350;

    // 0x140aacbf7: add rdx, rcx
    rdx = v8394;

    // 0x140aacc0b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6812;

    // 0x140aacc21: mov rbx, qword ptr [rbp - 0x198]
    rbx = v4351;

    // 0x140aacc28: sub rax, rbx
    rax = v8429;

    // 0x140aacc2f: add rbx, rax
    rbx = v8449;

    // 0x140aacc32: sub rcx, rbx
    rcx = v8435;

    // 0x140aacc39: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3831;

    // 0x140aacc40: or rdx, rdi
    rdx = v8269;

    // 0x140aacc43: mov r14, rdi
    r14 = v8269;

    // 0x140aacc46: add rax, rcx
    rax = v8469;

    // 0x140aacc5e: sub rdx, rbx
    rdx = v8506;

    // 0x140aacc61: sub rdx, rcx
    rdx = v8510;

    // 0x140aacc64: sub rdx, rax
    rdx = v8518;

    // 0x140aacc82: sub rdx, rbx
    rdx = v8546;

    // 0x140aacc85: add rbx, rcx
    rbx = v8469;

    // 0x140aacc88: sub rdx, rcx
    rdx = v8550;

    // 0x140aacc8b: add rbx, rax
    rbx = v8500;

    // 0x140aacc8e: sub rdx, rax
    rdx = v8566;

    // 0x140aacc95: add rbx, r8
    rbx = v8590;

    // 0x140aacc98: sub rdx, r8
    rdx = v8582;

    // 0x140aaccac: add rax, rbx
    rax = v8594;

    // 0x140aaccc0: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4364;

    // 0x140aaccc7: imul rax, rdx
    rax = t138;

    // 0x140aacccf: add rax, rdx
    rax = v8645;

    // 0x140aacce3: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4390;

    // 0x140aaccea: imul rax, rdx
    rax = t139;

    // 0x140aaccf2: add rax, rdx
    rax = v8676;

    // 0x140aaccfc: mov rax, qword ptr [rbp - 0x1a0]
    rax = v4243;

    // 0x140aacd0a: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4442;

    // 0x140aacd11: mov rax, rdx
    rax = v8718;

    // 0x140aacd14: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4403;

    // 0x140aacd1b: sub rax, rdi
    rax = t140;

    // 0x140aacd2c: imul rcx, rdx
    rcx = t141;

    // 0x140aacd30: sub rcx, rdi
    rcx = t142;

    // 0x140aacd33: sub rcx, rax
    rcx = v8742;

    // 0x140aacd3a: add rcx, rax
    rcx = v8732;

    // 0x140aacd3d: add rcx, rdi
    rcx = v8722;

    // 0x140aacd47: mov r8, r14
    r8 = v8482;

    // 0x140aacd4a: or r8, r9
    r8 = v8062;

    // 0x140aacd4d: or r8, rsi
    r8 = v7966;

    // 0x140aacd50: mov r11b, byte ptr [rbp - 8]
    r11 = t143;

    // 0x140aacd54: mov eax, r11d
    rax = t144;

    // 0x140aacd57: mov r10b, byte ptr [rbp - 9]
    r10 = t145;

    // 0x140aacd5b: or al, r10b
    rax = t146;

    // 0x140aacd5e: mov r15, qword ptr [rbp - 0x110]
    r15 = v2955;

    // 0x140aacd68: mov r9b, byte ptr [rbp - 7]
    r9 = t147;

    // 0x140aacd6c: or cl, r9b
    rcx = t148;

    // 0x140aacd6f: or cl, al
    rcx = t149;

    // 0x140aacd71: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v4144;

    // 0x140aacd7b: and cl, r12b
    rcx = t150;

    // 0x140aacd7e: movzx eax, cl
    rax = t151;

    // 0x140aacd81: or r8, rax
    r8 = v8857;

    // 0x140aacd84: mov rax, qword ptr [rbp - 0x50]
    rax = v3053;

    // 0x140aacd88: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6827;

    // 0x140aacd8c: sub rax, rcx
    rax = t152;

    // 0x140aacd8f: imul r8, rax
    r8 = t153;

    // 0x140aacd93: add r8, rcx
    r8 = t154;

    // 0x140aacd96: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v4429;

    // 0x140aacd9d: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5760;

    // 0x140aacda1: sub rdi, rbx
    rdi = v8890;

    // 0x140aacda4: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v4416;

    // 0x140aacdab: mov r14, qword ptr [rbp - 0x78]
    r14 = v5783;

    // 0x140aacdaf: sbb rsi, r14
    rsi = v8902;

    // 0x140aacdb2: mov al, byte ptr [rbp - 1]
    rax = t155;

    // 0x140aacdb5: and al, byte ptr [rbp - 2]
    rax = t156;

    // 0x140aacdb8: and al, byte ptr [rbp - 3]
    rax = t157;

    // 0x140aacdbb: movzx eax, al
    rax = t158;

    // 0x140aacdbe: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3036;

    // 0x140aacdc7: mov dl, byte ptr [rbp - 4]
    rdx = t159;

    // 0x140aacdca: and dl, byte ptr [rbp - 5]
    rdx = t159;

    // 0x140aacdcd: and dl, byte ptr [rbp - 6]
    rdx = t159;

    // 0x140aacdd0: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2904;

    // 0x140aacde3: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3849;

    // 0x140aacdf1: or r9b, r10b
    r9 = t160;

    // 0x140aacdf4: or r15b, r11b
    r15 = t161;

    // 0x140aacdf7: or r15b, r9b
    r15 = t162;

    // 0x140aacdfa: and r15b, r12b
    r15 = t163;

    // 0x140aacdfd: movzx ecx, r15b
    rcx = t164;

    // 0x140aace01: or rcx, rax
    rcx = v9032;

    // 0x140aace04: mov rax, rcx
    rax = v9034;

    // 0x140aace0e: add rcx, rdx
    rcx = v9048;

    // 0x140aace11: add rax, rbx
    rax = v8892;

    // 0x140aace17: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x140aace40: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6390;

    // 0x140aace44: imul rax, rdx
    rax = v9111;

    // 0x140aace52: imul rcx, rdx
    rcx = v9119;

    // 0x140aace63: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3053;

    // 0x140aace67: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4442;

    // 0x140aace6e: sub rdx, rbx
    rdx = t165;

    // 0x140aace71: mov r11, rdx
    r11 = v9138;

    // 0x140aace74: mov rsi, rdx
    rsi = v9138;

    // 0x140aace77: mov r10, qword ptr [rbp - 0x68]
    r10 = v7386;

    // 0x140aace7f: add rbx, r11
    rbx = v9134;

    // 0x140aace82: sub rax, rbx
    rax = t166;

    // 0x140aace85: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7486;

    // 0x140aace8d: sub rcx, rbx
    rcx = t167;

    // 0x140aace90: sub rcx, rax
    rcx = v9178;

    // 0x140aace93: mov r15, qword ptr [rbp - 0x58]
    r15 = v3411;

    // 0x140aace9b: sub r8, rbx
    r8 = t168;

    // 0x140aace9e: sub r8, rax
    r8 = v9200;

    // 0x140aacea1: sub r8, rcx
    r8 = v9208;

    // 0x140aaceae: add rdx, r8
    rdx = t169;

    // 0x140aaceb1: add r11, rax
    r11 = v9174;

    // 0x140aaceb4: sub rsi, r11
    rsi = v9148;

    // 0x140aacebc: sub rsi, rcx
    rsi = v9242;

    // 0x140aacebf: sub rsi, rdx
    rsi = v9254;

    // 0x140aacec2: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3831;

    // 0x140aaced7: mov r9, qword ptr [rbp - 0x38]
    r9 = v2792;

    // 0x140aacedf: sub r8, rbx
    r8 = t170;

    // 0x140aacee2: sub r8, rax
    r8 = v9284;

    // 0x140aacee5: sub r8, rcx
    r8 = v9292;

    // 0x140aacee8: sub r8, rdx
    r8 = v9300;

    // 0x140aaceeb: sub r8, rsi
    r8 = v9308;

    // 0x140aacef8: add r11, r8
    r11 = t171;

    // 0x140aacf09: sub r8, rbx
    r8 = t172;

    // 0x140aacf0c: add rbx, rax
    rbx = v9156;

    // 0x140aacf0f: sub r8, rax
    r8 = v9340;

    // 0x140aacf12: add rbx, rcx
    rbx = v9348;

    // 0x140aacf15: sub r8, rcx
    r8 = v9356;

    // 0x140aacf18: add rbx, rdx
    rbx = v9364;

    // 0x140aacf1b: sub r8, rdx
    r8 = v9372;

    // 0x140aacf1e: add rbx, rsi
    rbx = v9380;

    // 0x140aacf21: sub r8, rsi
    r8 = v9388;

    // 0x140aacf24: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4113;

    // 0x140aacf2f: add rbx, r11
    rbx = v9396;

    // 0x140aacf32: sub r8, r11
    r8 = v9404;

    // 0x140aacf3f: add rax, r8
    rax = t173;

    // 0x140aacf42: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4091;

    // 0x140aacf4d: add rax, rbx
    rax = v9418;

    // 0x140aacf62: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7270;

    // 0x140aacf6d: mov r9, rdi
    r9 = v9172;

    // 0x140aacf70: add rax, rcx
    rax = v9471;

    // 0x140aacf73: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7444;

    // 0x140aacf77: sub rdx, rax
    rdx = t174;

    // 0x140aacf84: add rcx, rdx
    rcx = t175;

    // 0x140aacf8b: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4260;

    // 0x140aacf92: lea rdx, [rcx + rdi]
    rdx = v9519;

    // 0x140aacfaa: add rdx, rsi
    rdx = v9523;

    // 0x140aacfbd: add rax, rcx
    rax = v9563;

    // 0x140aacfc0: add rax, rsi
    rax = v9571;

    // 0x140aacfd4: add rcx, r8
    rcx = v9589;

    // 0x140aacff7: add rcx, rax
    rcx = v9626;

    // 0x140aad01a: add rcx, rax
    rcx = v9653;

    // 0x140aad02f: add rax, qword ptr [rbp - 0x48]
    rax = t176;

    // 0x140aad044: add rcx, rax
    rcx = v9686;

    // 0x140aad075: add rcx, rdx
    rcx = v9729;

    // 0x140aad07c: sub rdx, rcx
    rdx = v9725;

    // 0x140aad089: add rsi, rdx
    rsi = v9751;

    // 0x140aad090: sub rdx, rsi
    rdx = v9743;

    // 0x140aad09d: add rdi, rdx
    rdi = v9773;

    // 0x140aad0a5: sub rdx, rdi
    rdx = v9765;

    // 0x140aad0b2: add r8, rdx
    r8 = v9795;

    // 0x140aad0b9: sub rdx, r8
    rdx = v9787;

    // 0x140aad0c6: add r9, rdx
    r9 = v9817;

    // 0x140aad0cd: sub rdx, r9
    rdx = v9809;

    // 0x140aad0da: add r10, rdx
    r10 = v9839;

    // 0x140aad0e1: add rax, qword ptr [rbp - 0xe8]
    rax = v4312;

    // 0x140aad0e8: add rax, rcx
    rax = v9853;

    // 0x140aad0eb: add rax, rsi
    rax = v9861;

    // 0x140aad0ee: add rax, rdi
    rax = v9869;

    // 0x140aad0f1: add rax, r8
    rax = v9877;

    // 0x140aad0f4: add rax, r9
    rax = v9885;

    // 0x140aad0f7: add rax, r10
    rax = v9893;

    // 0x140aad115: pop rbp
    rbp = v2057;

    // 0x1403db35e: mov rsp, r12
    rsp = v9076;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7992;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8092;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8136;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8329;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8624;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8655;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8686;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8705;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8770;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8882;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9450;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v9953;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v9953;

    // 0x140016112: imul r9, r8
    r9 = t177;

    // 0x140016116: mov r10, r9
    r10 = v10069;

    // 0x140016119: shr r10, 0x20
    r10 = t178;

    // 0x14001611d: mov rcx, r9
    rcx = v10069;

    // 0x140016120: shr rcx, 0x3c
    rcx = t179;

    // 0x140016124: shr r10, cl
    r10 = t180;

    // 0x140016127: xor r10, r9
    r10 = t181;

    // 0x14001612a: imul r10, r8
    r10 = t182;

    // 0x14001612e: xor r10, rax
    r10 = t183;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t184;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t185;

    // 0x140016155: xor rcx, rax
    rcx = t186;

    // 0x140016158: xor rcx, rdx
    rcx = t187;

    // 0x140016165: imul rax, r10
    rax = t188;

    // 0x140016170: sub rdx, rax
    rdx = t189;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t190;
    *(uint8_t*)0x7fff001fee4e = t191;
    *(uint8_t*)0x7fff001fee4d = t192;
    *(uint8_t*)0x7fff001fee4c = t193;
    *(uint8_t*)0x7fff001fee4b = t194;
    *(uint8_t*)0x7fff001fee4a = t195;
    *(uint8_t*)0x7fff001fee49 = t196;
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
    *(uint8_t*)0x7fff001fee77 = t197;
    *(uint8_t*)0x7fff001fee76 = t198;
    *(uint8_t*)0x7fff001fee75 = t199;
    *(uint8_t*)0x7fff001fee74 = t200;
    *(uint8_t*)0x7fff001fee73 = t201;
    *(uint8_t*)0x7fff001fee72 = t202;
    *(uint8_t*)0x7fff001fee71 = t203;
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
    *(uint8_t*)0x7fff001fee97 = t204;
    *(uint8_t*)0x7fff001fee96 = t205;
    *(uint8_t*)0x7fff001fee95 = t206;
    *(uint8_t*)0x7fff001fee94 = t207;
    *(uint8_t*)0x7fff001fee93 = t208;
    *(uint8_t*)0x7fff001fee92 = t209;
    *(uint8_t*)0x7fff001fee91 = t210;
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
    *(uint8_t*)0x7fff001feecf = t211;
    *(uint8_t*)0x7fff001feece = t212;
    *(uint8_t*)0x7fff001feecd = t213;
    *(uint8_t*)0x7fff001feecc = t214;
    *(uint8_t*)0x7fff001feecb = t215;
    *(uint8_t*)0x7fff001feeca = t216;
    *(uint8_t*)0x7fff001feec9 = t217;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t218;
    *(uint8_t*)0x7fff001fee26 = t219;
    *(uint8_t*)0x7fff001fee25 = t220;
    *(uint8_t*)0x7fff001fee24 = t221;
    *(uint8_t*)0x7fff001fee23 = t222;
    *(uint8_t*)0x7fff001fee22 = t223;
    *(uint8_t*)0x7fff001fee21 = t224;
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
    *(uint8_t*)0x7fff001fef2f = t225;
    *(uint8_t*)0x7fff001fef2e = t226;
    *(uint8_t*)0x7fff001fef2d = t227;
    *(uint8_t*)0x7fff001fef2c = t228;
    *(uint8_t*)0x7fff001fef2b = t229;
    *(uint8_t*)0x7fff001fef2a = t230;
    *(uint8_t*)0x7fff001fef29 = t231;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t232;
    *(uint8_t*)0x7fff001fef3e = t233;
    *(uint8_t*)0x7fff001fef3d = t234;
    *(uint8_t*)0x7fff001fef3c = t235;
    *(uint8_t*)0x7fff001fef3b = t236;
    *(uint8_t*)0x7fff001fef3a = t237;
    *(uint8_t*)0x7fff001fef39 = t238;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t239;
    *(uint8_t*)0x7fff001fef46 = t240;
    *(uint8_t*)0x7fff001fef45 = t241;
    *(uint8_t*)0x7fff001fef44 = t242;
    *(uint8_t*)0x7fff001fef43 = t243;
    *(uint8_t*)0x7fff001fef42 = t244;
    *(uint8_t*)0x7fff001fef41 = t245;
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
    *(uint8_t*)0x7fff001fef67 = t246;
    *(uint8_t*)0x7fff001fef66 = t247;
    *(uint8_t*)0x7fff001fef65 = t248;
    *(uint8_t*)0x7fff001fef64 = t249;
    *(uint8_t*)0x7fff001fef63 = t250;
    *(uint8_t*)0x7fff001fef62 = t251;
    *(uint8_t*)0x7fff001fef61 = t252;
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
    *(uint8_t*)0x7fff001fef97 = t253;
    *(uint8_t*)0x7fff001fef96 = t254;
    *(uint8_t*)0x7fff001fef95 = t255;
    *(uint8_t*)0x7fff001fef94 = t256;
    *(uint8_t*)0x7fff001fef93 = t257;
    *(uint8_t*)0x7fff001fef92 = t258;
    *(uint8_t*)0x7fff001fef91 = t259;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t260;
    *(uint8_t*)0x7fff001fef9e = t261;
    *(uint8_t*)0x7fff001fef9d = t262;
    *(uint8_t*)0x7fff001fef9c = t263;
    *(uint8_t*)0x7fff001fef9b = t264;
    *(uint8_t*)0x7fff001fef9a = t265;
    *(uint8_t*)0x7fff001fef99 = t266;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t267;
    *(uint8_t*)0x7fff001fefb6 = t268;
    *(uint8_t*)0x7fff001fefb5 = t269;
    *(uint8_t*)0x7fff001fefb4 = t270;
    *(uint8_t*)0x7fff001fefb3 = t271;
    *(uint8_t*)0x7fff001fefb2 = t272;
    *(uint8_t*)0x7fff001fefb1 = t273;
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

    // 0x1403ff35d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b24538: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b24549: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140aab970: push rbp
    *(uint8_t*)0x7fff001fee37 = t246;
    *(uint8_t*)0x7fff001fee36 = t247;
    *(uint8_t*)0x7fff001fee35 = t248;
    *(uint8_t*)0x7fff001fee34 = t249;
    *(uint8_t*)0x7fff001fee33 = t250;
    *(uint8_t*)0x7fff001fee32 = t251;
    *(uint8_t*)0x7fff001fee31 = t252;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140aab9a2: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x140aab9a6: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x140aab9c9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x84c33565a891366b;

    // 0x140aab9cf: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v2874;

    // 0x140aab9e3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x84c33565a891366c;

    // 0x140aab9f6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf2f5c8fd3f504646;

    // 0x140aaba00: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2923;

    // 0x140aaba10: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf2f5c8fd3f504645;

    // 0x140aaba17: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2955;

    // 0x140aaba21: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2968;

    // 0x140aaba2f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2998;

    // 0x140aaba3f: cmp r11, rax
    *(bytes<0>*)<sym> = 0x728a2ca39bca88fe;

    // 0x140aaba4d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3036;

    // 0x140aabab5: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t274;
    *(uint8_t*)0x7fff001fede6 = t275;
    *(uint8_t*)0x7fff001fede5 = t276;
    *(uint8_t*)0x7fff001fede4 = t277;
    *(uint8_t*)0x7fff001fede3 = t278;
    *(uint8_t*)0x7fff001fede2 = t279;
    *(uint8_t*)0x7fff001fede1 = t280;
    *(uint64_t*)0x7fff001fede0 = v3053;

    // 0x140aabb0b: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t281;
    *(uint8_t*)0x7fff001fedae = t282;
    *(uint8_t*)0x7fff001fedad = t283;
    *(uint8_t*)0x7fff001fedac = t284;
    *(uint8_t*)0x7fff001fedab = t285;
    *(uint8_t*)0x7fff001fedaa = t286;
    *(uint8_t*)0x7fff001feda9 = t287;
    *(uint64_t*)0x7fff001feda8 = v3200;

    // 0x140aabb27: cmp r9, rcx
    *(bytes<0>*)<sym> = t288;

    // 0x140aabb31: setne byte ptr [rbp - 9]
    *(uint8_t*)0x7fff001fee27 = t289;
    *(uint8_t*)0x7fff001fee27 = t289;

    // 0x140aabb53: setne byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = t290;
    *(uint8_t*)0x7fff001fee29 = t290;

    // 0x140aabb92: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3411;

    // 0x140aabbcc: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2904;

    // 0x140aabbe6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xcab4991a60cc7e0f;

    // 0x140aabbec: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x140aabbfc: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v3371;

    // 0x140aabc25: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x73;
    *(uint8_t*)0x7fff001fecae = 0x18;
    *(uint8_t*)0x7fff001fecad = 0x27;
    *(uint8_t*)0x7fff001fecac = 0x26;
    *(uint8_t*)0x7fff001fecab = 0x51;
    *(uint8_t*)0x7fff001fecaa = 0x7c;
    *(uint8_t*)0x7fff001feca9 = 0x94;
    *(uint64_t*)0x7fff001feca8 = v3487;

    // 0x140aabc36: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x119d00598a7e2cda;

    // 0x140aabc3d: mov byte ptr [rbp - 5], r10b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140aabc7a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1ff9684d19f3c40e;

    // 0x140aabc81: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140aabce2: mov ecx, r10d
    *(bytes<0>*)<sym> = t291;

    // 0x140aabcf1: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3831;

    // 0x140aabd1f: cmp rdi, rcx
    *(bytes<0>*)<sym> = t292;

    // 0x140aabd26: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = t293;
    *(uint8_t*)0x7fff001fee2e = t293;

    // 0x140aabd3a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t294;
    *(uint8_t*)0x7fff001fed66 = t295;
    *(uint8_t*)0x7fff001fed65 = t296;
    *(uint8_t*)0x7fff001fed64 = t297;
    *(uint8_t*)0x7fff001fed63 = t298;
    *(uint8_t*)0x7fff001fed62 = t299;
    *(uint8_t*)0x7fff001fed61 = t300;
    *(uint64_t*)0x7fff001fed60 = v3708;

    // 0x140aabd66: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = t301;
    *(uint8_t*)0x7fff001fecbe = t302;
    *(uint8_t*)0x7fff001fecbd = t303;
    *(uint8_t*)0x7fff001fecbc = t304;
    *(uint8_t*)0x7fff001fecbb = t305;
    *(uint8_t*)0x7fff001fecba = t306;
    *(uint8_t*)0x7fff001fecb9 = t307;
    *(uint64_t*)0x7fff001fecb8 = v3871;

    // 0x140aabd77: cmp r9, rcx
    *(bytes<0>*)<sym> = t308;

    // 0x140aabd7e: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = t309;
    *(uint8_t*)0x7fff001fee2d = t309;

    // 0x140aabdbb: cmp r9, rcx
    *(bytes<0>*)<sym> = t310;

    // 0x140aabdc2: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = t311;
    *(uint8_t*)0x7fff001fee2f = t311;

    // 0x140aabdc6: mov ecx, r11d
    *(bytes<0>*)<sym> = t312;

    // 0x140aabdcf: movzx eax, cl
    *(bytes<0>*)<sym> = t313;
    *(bytes<0>*)<sym> = t314;

    // 0x140aabddb: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4091;

    // 0x140aabde5: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4113;

    // 0x140aabdef: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4126;

    // 0x140aabdfa: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4144;

    // 0x140aabe04: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4157;

    // 0x140aabe19: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4184;

    // 0x140aabe54: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4243;

    // 0x140aabe68: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x51;
    *(uint8_t*)0x7fff001fed1e = 0xaa;
    *(uint8_t*)0x7fff001fed1d = 0x5b;
    *(uint8_t*)0x7fff001fed1c = 0xf6;
    *(uint8_t*)0x7fff001fed1b = 0x9b;
    *(uint8_t*)0x7fff001fed1a = 0x25;
    *(uint8_t*)0x7fff001fed19 = 0x98;
    *(uint64_t*)0x7fff001fed18 = v4260;

    // 0x140aabe74: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t315;
    *(uint8_t*)0x7fff001fecc6 = t316;
    *(uint8_t*)0x7fff001fecc5 = t317;
    *(uint8_t*)0x7fff001fecc4 = t318;
    *(uint8_t*)0x7fff001fecc3 = t319;
    *(uint8_t*)0x7fff001fecc2 = t320;
    *(uint8_t*)0x7fff001fecc1 = t321;
    *(uint64_t*)0x7fff001fecc0 = v4273;

    // 0x140aabe80: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t322;
    *(uint8_t*)0x7fff001fed56 = t323;
    *(uint8_t*)0x7fff001fed55 = t324;
    *(uint8_t*)0x7fff001fed54 = t325;
    *(uint8_t*)0x7fff001fed53 = t326;
    *(uint8_t*)0x7fff001fed52 = t327;
    *(uint8_t*)0x7fff001fed51 = t328;
    *(uint64_t*)0x7fff001fed50 = v4286;

    // 0x140aabe8f: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t329;
    *(uint8_t*)0x7fff001fed46 = t330;
    *(uint8_t*)0x7fff001fed45 = t331;
    *(uint8_t*)0x7fff001fed44 = t332;
    *(uint8_t*)0x7fff001fed43 = t333;
    *(uint8_t*)0x7fff001fed42 = t334;
    *(uint8_t*)0x7fff001fed41 = t335;
    *(uint64_t*)0x7fff001fed40 = v4299;

    // 0x140aabe9e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v4312;

    // 0x140aabead: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4325;

    // 0x140aabeb9: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4338;

    // 0x140aabec5: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4351;

    // 0x140aabed4: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t336;
    *(uint8_t*)0x7fff001fed3e = t337;
    *(uint8_t*)0x7fff001fed3d = t338;
    *(uint8_t*)0x7fff001fed3c = t339;
    *(uint8_t*)0x7fff001fed3b = t340;
    *(uint8_t*)0x7fff001fed3a = t341;
    *(uint8_t*)0x7fff001fed39 = t342;
    *(uint64_t*)0x7fff001fed38 = v4364;

    // 0x140aabee3: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t343;
    *(uint8_t*)0x7fff001fedb6 = t344;
    *(uint8_t*)0x7fff001fedb5 = t345;
    *(uint8_t*)0x7fff001fedb4 = t346;
    *(uint8_t*)0x7fff001fedb3 = t347;
    *(uint8_t*)0x7fff001fedb2 = t348;
    *(uint8_t*)0x7fff001fedb1 = t349;
    *(uint64_t*)0x7fff001fedb0 = v4377;

    // 0x140aabeef: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t350;
    *(uint8_t*)0x7fff001fed36 = t351;
    *(uint8_t*)0x7fff001fed35 = t352;
    *(uint8_t*)0x7fff001fed34 = t353;
    *(uint8_t*)0x7fff001fed33 = t354;
    *(uint8_t*)0x7fff001fed32 = t355;
    *(uint8_t*)0x7fff001fed31 = t356;
    *(uint64_t*)0x7fff001fed30 = v4390;

    // 0x140aabefe: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t357;
    *(uint8_t*)0x7fff001fed9e = t358;
    *(uint8_t*)0x7fff001fed9d = t359;
    *(uint8_t*)0x7fff001fed9c = t360;
    *(uint8_t*)0x7fff001fed9b = t361;
    *(uint8_t*)0x7fff001fed9a = t362;
    *(uint8_t*)0x7fff001fed99 = t363;
    *(uint64_t*)0x7fff001fed98 = v4403;

    // 0x140aabf0d: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4416;

    // 0x140aabf1c: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4429;

    // 0x140aabf2b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t364;
    *(uint8_t*)0x7fff001fed2e = t365;
    *(uint8_t*)0x7fff001fed2d = t366;
    *(uint8_t*)0x7fff001fed2c = t367;
    *(uint8_t*)0x7fff001fed2b = t368;
    *(uint8_t*)0x7fff001fed2a = t369;
    *(uint8_t*)0x7fff001fed29 = t370;
    *(uint64_t*)0x7fff001fed28 = v4442;

    // 0x140aabfc1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4571;

    // 0x140aabfe2: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4597;

    // 0x140aac020: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x13;
    *(uint8_t*)0x7fff001fed8e = 0xeb;
    *(uint8_t*)0x7fff001fed8d = 0x15;
    *(uint8_t*)0x7fff001fed8c = 0xc;
    *(uint8_t*)0x7fff001fed8b = 0x6f;
    *(uint8_t*)0x7fff001fed8a = 0xe2;
    *(uint8_t*)0x7fff001fed89 = 0x77;
    *(uint64_t*)0x7fff001fed88 = v3849;

    // 0x140aac09e: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x140aac10d: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4901;

    // 0x140aac118: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4916;

    // 0x140aac120: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4931;

    // 0x140aac12b: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4946;

    // 0x140aac136: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4961;

    // 0x140aac141: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4976;

    // 0x140aac14c: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4991;

    // 0x140aac157: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5006;

    // 0x140aac1ac: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v5033;

    // 0x140aac1c2: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aac1f9: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aac229: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aac22f: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aac247: mov qword ptr [rsi + r8], rax
    *(uint8_t*)0x7fff001fed07 = t371;
    *(uint8_t*)0x7fff001fed06 = t372;
    *(uint8_t*)0x7fff001fed05 = t373;
    *(uint8_t*)0x7fff001fed04 = t374;
    *(uint8_t*)0x7fff001fed03 = t375;
    *(uint8_t*)0x7fff001fed02 = t376;
    *(uint8_t*)0x7fff001fed01 = t377;
    *(uint64_t*)0x7fff001fed00 = v5371;

    // 0x140aac273: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aac281: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aac28e: mov qword ptr [rdi + r8], rsi
    *(uint8_t*)0x7fff001fed07 = t378;
    *(uint8_t*)0x7fff001fed06 = t379;
    *(uint8_t*)0x7fff001fed05 = t380;
    *(uint8_t*)0x7fff001fed04 = t381;
    *(uint8_t*)0x7fff001fed03 = t382;
    *(uint8_t*)0x7fff001fed02 = t383;
    *(uint8_t*)0x7fff001fed01 = t384;
    *(uint64_t*)0x7fff001fed00 = v5496;

    // 0x140aac2a0: mov qword ptr [rdi + r8], rsi
    *(uint8_t*)0x7fff001fed07 = t385;
    *(uint8_t*)0x7fff001fed06 = t386;
    *(uint8_t*)0x7fff001fed05 = t387;
    *(uint8_t*)0x7fff001fed04 = t388;
    *(uint8_t*)0x7fff001fed03 = t389;
    *(uint8_t*)0x7fff001fed02 = t390;
    *(uint8_t*)0x7fff001fed01 = t391;
    *(uint64_t*)0x7fff001fed00 = v5511;

    // 0x140aac2b2: mov qword ptr [rdi + r8], rsi
    *(uint64_t*)0x7fff001fed00 = v5526;

    // 0x140aac2c4: mov qword ptr [rdi + r8], rsi
    *(uint8_t*)0x7fff001fed07 = t392;
    *(uint8_t*)0x7fff001fed06 = t393;
    *(uint8_t*)0x7fff001fed05 = t394;
    *(uint8_t*)0x7fff001fed04 = t395;
    *(uint8_t*)0x7fff001fed03 = t396;
    *(uint8_t*)0x7fff001fed02 = t397;
    *(uint8_t*)0x7fff001fed01 = t398;
    *(uint64_t*)0x7fff001fed00 = v5541;

    // 0x140aac2d3: mov qword ptr [rdi + r8], rsi
    *(uint8_t*)0x7fff001fed07 = t399;
    *(uint8_t*)0x7fff001fed06 = t400;
    *(uint8_t*)0x7fff001fed05 = t401;
    *(uint8_t*)0x7fff001fed04 = t402;
    *(uint8_t*)0x7fff001fed03 = t403;
    *(uint8_t*)0x7fff001fed02 = t404;
    *(uint8_t*)0x7fff001fed01 = t405;
    *(uint64_t*)0x7fff001fed00 = v5556;

    // 0x140aac2e5: mov qword ptr [rdi + r8], rsi
    *(uint8_t*)0x7fff001fed07 = t406;
    *(uint8_t*)0x7fff001fed06 = t407;
    *(uint8_t*)0x7fff001fed05 = t408;
    *(uint8_t*)0x7fff001fed04 = t409;
    *(uint8_t*)0x7fff001fed03 = t410;
    *(uint8_t*)0x7fff001fed02 = t411;
    *(uint8_t*)0x7fff001fed01 = t412;
    *(uint64_t*)0x7fff001fed00 = v5571;

    // 0x140aac2f7: mov qword ptr [rdi + r8], rsi
    *(uint8_t*)0x7fff001fed07 = t413;
    *(uint8_t*)0x7fff001fed06 = t414;
    *(uint8_t*)0x7fff001fed05 = t415;
    *(uint8_t*)0x7fff001fed04 = t416;
    *(uint8_t*)0x7fff001fed03 = t417;
    *(uint8_t*)0x7fff001fed02 = t418;
    *(uint8_t*)0x7fff001fed01 = t419;
    *(uint64_t*)0x7fff001fed00 = v5586;

    // 0x140aac377: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5760;

    // 0x140aac387: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5783;

    // 0x140aac42e: mov qword ptr [rdx + rbx], rsi
    *(uint64_t*)0x7fff001fed00 = v5950;

    // 0x140aac455: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5908;

    // 0x140aac462: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x8;

    // 0x140aac477: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aac534: test esi, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x140aac54b: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aac564: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6390;

    // 0x140aac5e5: mov edx, r12d
    *(bytes<0>*)<sym> = t420;

    // 0x140aac5ee: and edx, r8d
    *(bytes<0>*)<sym> = t421;

    // 0x140aac5f1: lea esi, [r12 - 1]
    *(bytes<0>*)<sym> = t422;

    // 0x140aac5f6: and esi, r8d
    *(bytes<0>*)<sym> = t423;

    // 0x140aac600: mov edi, r15d
    *(bytes<0>*)<sym> = t424;

    // 0x140aac603: and edi, r8d
    *(bytes<0>*)<sym> = t425;

    // 0x140aac608: cmp edx, esi
    *(bytes<0>*)<sym> = t426;

    // 0x140aac60d: add r15d, r8d
    *(bytes<0>*)<sym> = t427;

    // 0x140aac610: add r15d, ebx
    *(bytes<0>*)<sym> = t428;

    // 0x140aac616: and edx, r8d
    *(bytes<0>*)<sym> = t429;

    // 0x140aac627: cmp edi, edx
    *(bytes<0>*)<sym> = t430;

    // 0x140aac636: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6549;

    // 0x140aac63c: movzx eax, bl
    *(bytes<0>*)<sym> = t431;
    *(bytes<0>*)<sym> = t432;

    // 0x140aac63f: add eax, esi
    *(bytes<0>*)<sym> = t433;

    // 0x140aac641: dec eax
    *(bytes<0>*)<sym> = t434;

    // 0x140aac695: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6812;

    // 0x140aac6a7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x52;
    *(uint8_t*)0x7fff001fee0e = 0xdd;
    *(uint8_t*)0x7fff001fee0d = 0x4a;
    *(uint8_t*)0x7fff001fee0c = 0x27;
    *(uint8_t*)0x7fff001fee0b = 0x5;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0x9b;
    *(uint64_t*)0x7fff001fee08 = v6827;

    // 0x140aac74c: movdqu xmmword ptr [rcx + r9], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x79;
    *(uint8_t*)0x7fff001fed06 = 0x23;
    *(uint8_t*)0x7fff001fed05 = 0xb5;
    *(uint8_t*)0x7fff001fed04 = 0x21;
    *(uint8_t*)0x7fff001fed03 = 0xa;
    *(uint8_t*)0x7fff001fed02 = 0x72;
    *(uint8_t*)0x7fff001fed01 = 0xc4;
    *(uint128_t*)0x7fff001fed00 = 0x7923b5210a72c4d8;

    // 0x140aac82c: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0xfb;
    *(uint8_t*)0x7fff001fee06 = 0x3d;
    *(uint8_t*)0x7fff001fee05 = 0x77;
    *(uint8_t*)0x7fff001fee04 = 0x11;
    *(uint8_t*)0x7fff001fee03 = 0x27;
    *(uint8_t*)0x7fff001fee02 = 0x99;
    *(uint8_t*)0x7fff001fee01 = 0x49;
    *(uint64_t*)0x7fff001fee00 = v7270;

    // 0x140aac87f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x49400de546aca404;

    // 0x140aac8c2: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t435;
    *(uint8_t*)0x7fff001fedf6 = t436;
    *(uint8_t*)0x7fff001fedf5 = t437;
    *(uint8_t*)0x7fff001fedf4 = t438;
    *(uint8_t*)0x7fff001fedf3 = t439;
    *(uint8_t*)0x7fff001fedf2 = t440;
    *(uint8_t*)0x7fff001fedf1 = t441;
    *(uint64_t*)0x7fff001fedf0 = v7444;

    // 0x140aac8ca: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7386;

    // 0x140aac99d: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t442;
    *(uint8_t*)0x7fff001fedee = t443;
    *(uint8_t*)0x7fff001feded = t444;
    *(uint8_t*)0x7fff001fedec = t445;
    *(uint8_t*)0x7fff001fedeb = t446;
    *(uint8_t*)0x7fff001fedea = t447;
    *(uint8_t*)0x7fff001fede9 = t448;
    *(uint64_t*)0x7fff001fede8 = v7695;

    // 0x140aaca0c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x10;
    *(uint8_t*)0x7fff001fedae = 0xde;
    *(uint8_t*)0x7fff001fedad = 0xcf;
    *(uint8_t*)0x7fff001fedac = 0xfd;
    *(uint8_t*)0x7fff001fedab = 0xb3;
    *(uint8_t*)0x7fff001fedaa = 0x9e;
    *(uint8_t*)0x7fff001feda9 = 0x1a;
    *(uint64_t*)0x7fff001feda8 = v7819;

    // 0x140aaca97: mov qword ptr [r11], r8
    *(uint8_t*)0x7fff001fee47 = 0x10;
    *(uint8_t*)0x7fff001fee46 = 0xde;
    *(uint8_t*)0x7fff001fee45 = 0xcf;
    *(uint8_t*)0x7fff001fee44 = 0xfd;
    *(uint8_t*)0x7fff001fee43 = 0xb3;
    *(uint8_t*)0x7fff001fee42 = 0x9e;
    *(uint8_t*)0x7fff001fee41 = 0x1a;
    *(uint64_t*)0x7fff001fee40 = v7827;

    // 0x140aaca9a: mov qword ptr [r11 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t449;
    *(uint8_t*)0x7fff001fee4e = t450;
    *(uint8_t*)0x7fff001fee4d = t451;
    *(uint8_t*)0x7fff001fee4c = t452;
    *(uint8_t*)0x7fff001fee4b = t453;
    *(uint8_t*)0x7fff001fee4a = t454;
    *(uint8_t*)0x7fff001fee49 = t455;
    *(uint64_t*)0x7fff001fee48 = v7992;

    // 0x140aacaed: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t456;
    *(uint8_t*)0x7fff001fee76 = t457;
    *(uint8_t*)0x7fff001fee75 = t458;
    *(uint8_t*)0x7fff001fee74 = t459;
    *(uint8_t*)0x7fff001fee73 = t460;
    *(uint8_t*)0x7fff001fee72 = t461;
    *(uint8_t*)0x7fff001fee71 = t462;
    *(uint64_t*)0x7fff001fee70 = v8092;

    // 0x140aacb0b: mov qword ptr [r11 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t463;
    *(uint8_t*)0x7fff001fee96 = t464;
    *(uint8_t*)0x7fff001fee95 = t465;
    *(uint8_t*)0x7fff001fee94 = t466;
    *(uint8_t*)0x7fff001fee93 = t467;
    *(uint8_t*)0x7fff001fee92 = t468;
    *(uint8_t*)0x7fff001fee91 = t469;
    *(uint64_t*)0x7fff001fee90 = v8136;

    // 0x140aacb35: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7486;

    // 0x140aacba8: mov qword ptr [r11 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t470;
    *(uint8_t*)0x7fff001feece = t471;
    *(uint8_t*)0x7fff001feecd = t472;
    *(uint8_t*)0x7fff001feecc = t473;
    *(uint8_t*)0x7fff001feecb = t474;
    *(uint8_t*)0x7fff001feeca = t475;
    *(uint8_t*)0x7fff001feec9 = t476;
    *(uint64_t*)0x7fff001feec8 = v8329;

    // 0x140aacbfa: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8406;

    // 0x140aaccaf: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8624;

    // 0x140aaccd2: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t477;
    *(uint8_t*)0x7fff001fef3e = t478;
    *(uint8_t*)0x7fff001fef3d = t479;
    *(uint8_t*)0x7fff001fef3c = t480;
    *(uint8_t*)0x7fff001fef3b = t481;
    *(uint8_t*)0x7fff001fef3a = t482;
    *(uint8_t*)0x7fff001fef39 = t483;
    *(uint64_t*)0x7fff001fef38 = v8655;

    // 0x140aaccf5: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t484;
    *(uint8_t*)0x7fff001fef66 = t485;
    *(uint8_t*)0x7fff001fef65 = t486;
    *(uint8_t*)0x7fff001fef64 = t487;
    *(uint8_t*)0x7fff001fef63 = t488;
    *(uint8_t*)0x7fff001fef62 = t489;
    *(uint8_t*)0x7fff001fef61 = t490;
    *(uint64_t*)0x7fff001fef60 = v8686;

    // 0x140aacd03: mov qword ptr [r11 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8705;

    // 0x140aacd40: mov qword ptr [r11 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t491;
    *(uint8_t*)0x7fff001fef96 = t492;
    *(uint8_t*)0x7fff001fef95 = t493;
    *(uint8_t*)0x7fff001fef94 = t494;
    *(uint8_t*)0x7fff001fef93 = t495;
    *(uint8_t*)0x7fff001fef92 = t496;
    *(uint8_t*)0x7fff001fef91 = t497;
    *(uint64_t*)0x7fff001fef90 = v8770;

    // 0x140aacd54: mov eax, r11d
    *(bytes<0>*)<sym> = t498;

    // 0x140aacd7e: movzx eax, cl
    *(bytes<0>*)<sym> = t499;
    *(bytes<0>*)<sym> = t500;

    // 0x140aacdbb: movzx eax, al
    *(bytes<0>*)<sym> = t501;
    *(bytes<0>*)<sym> = t502;

    // 0x140aacdfd: movzx ecx, r15b
    *(bytes<0>*)<sym> = t503;
    *(bytes<0>*)<sym> = t504;

    // 0x140aace1e: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t505;
    *(uint8_t*)0x7fff001fef9e = t506;
    *(uint8_t*)0x7fff001fef9d = t507;
    *(uint8_t*)0x7fff001fef9c = t508;
    *(uint8_t*)0x7fff001fef9b = t509;
    *(uint8_t*)0x7fff001fef9a = t510;
    *(uint8_t*)0x7fff001fef99 = t511;
    *(uint64_t*)0x7fff001fef98 = v8882;

    // 0x140aace26: mov qword ptr [r12 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9068;

    // 0x140aace2e: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9060;

    // 0x140aacf50: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t512;
    *(uint8_t*)0x7fff001fefb6 = t513;
    *(uint8_t*)0x7fff001fefb5 = t514;
    *(uint8_t*)0x7fff001fefb4 = t515;
    *(uint8_t*)0x7fff001fefb3 = t516;
    *(uint8_t*)0x7fff001fefb2 = t517;
    *(uint8_t*)0x7fff001fefb1 = t518;
    *(uint64_t*)0x7fff001fefb0 = v9450;

    // 0x140aacfd7: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x50;
    *(uint8_t*)0x7fff001fefde = 0x31;
    *(uint8_t*)0x7fff001fefdd = 0xbb;
    *(uint8_t*)0x7fff001fefdc = 0x5b;
    *(uint8_t*)0x7fff001fefdb = 0xdc;
    *(uint8_t*)0x7fff001fefda = 0xf6;
    *(uint8_t*)0x7fff001fefd9 = 0x19;
    *(uint64_t*)0x7fff001fefd8 = v9601;

    // 0x140aacffa: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x54;
    *(uint8_t*)0x7fff001fefe6 = 0xdb;
    *(uint8_t*)0x7fff001fefe5 = 0x3;
    *(uint8_t*)0x7fff001fefe4 = 0x32;
    *(uint8_t*)0x7fff001fefe3 = 0x25;
    *(uint8_t*)0x7fff001fefe2 = 0xc9;
    *(uint8_t*)0x7fff001fefe1 = 0x96;
    *(uint64_t*)0x7fff001fefe0 = v9628;

    // 0x140aad01d: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v9655;

    // 0x140aad047: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v9698;

    // 0x1403db361: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xb3;
    *(uint64_t*)0x7fff001fee38 = 0x1403db366;

    // 0x1403db36e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xb3;
    *(uint64_t*)0x7fff001feff8 = 0x1403db372;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t519;
    *(uint8_t*)0x7fff001feff6 = t520;
    *(uint8_t*)0x7fff001feff5 = t521;
    *(uint8_t*)0x7fff001feff4 = t522;
    *(uint8_t*)0x7fff001feff3 = t523;
    *(uint8_t*)0x7fff001feff2 = t524;
    *(uint8_t*)0x7fff001feff1 = t525;
    *(uint64_t*)0x7fff001feff0 = v9973;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t526;
    *(uint8_t*)0x7fff001fefee = t527;
    *(uint8_t*)0x7fff001fefed = t528;
    *(uint8_t*)0x7fff001fefec = t529;
    *(uint8_t*)0x7fff001fefeb = t530;
    *(uint8_t*)0x7fff001fefea = t531;
    *(uint8_t*)0x7fff001fefe9 = t532;
    *(uint64_t*)0x7fff001fefe8 = v10003;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x77da1aade4b0cfc8: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t533;
    *(uint8_t*)0x4a60c4b064c6a618 = t533;

    // 0x77da1aade4b0cfca: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t534;
    *(uint8_t*)0x4a60c4b064c6a618 = t534;

    // 0x77da1aade4b0cfcc: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t535;
    *(uint8_t*)0x4a60c4b064c6a618 = t535;

    // 0x77da1aade4b0cfce: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t536;
    *(uint8_t*)0x4a60c4b064c6a618 = t536;

    // 0x77da1aade4b0cfd0: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t537;
    *(uint8_t*)0x4a60c4b064c6a618 = t537;

    // 0x77da1aade4b0cfd2: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t538;
    *(uint8_t*)0x4a60c4b064c6a618 = t538;

    // 0x77da1aade4b0cfd4: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t539;
    *(uint8_t*)0x4a60c4b064c6a618 = t539;

    // 0x77da1aade4b0cfd6: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t540;
    *(uint8_t*)0x4a60c4b064c6a618 = t540;

    // 0x77da1aade4b0cfd8: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t541;
    *(uint8_t*)0x4a60c4b064c6a618 = t541;

    // 0x77da1aade4b0cfda: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t542;
    *(uint8_t*)0x4a60c4b064c6a618 = t542;

    // 0x77da1aade4b0cfdc: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t543;
    *(uint8_t*)0x4a60c4b064c6a618 = t543;

    // 0x77da1aade4b0cfde: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t544;
    *(uint8_t*)0x4a60c4b064c6a618 = t544;

    // 0x77da1aade4b0cfe0: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t545;
    *(uint8_t*)0x4a60c4b064c6a618 = t545;

    // 0x77da1aade4b0cfe2: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t546;
    *(uint8_t*)0x4a60c4b064c6a618 = t546;

    // 0x77da1aade4b0cfe4: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t547;
    *(uint8_t*)0x4a60c4b064c6a618 = t547;

    // 0x77da1aade4b0cfe6: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t548;
    *(uint8_t*)0x4a60c4b064c6a618 = t548;

    // 0x77da1aade4b0cfe8: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t549;
    *(uint8_t*)0x4a60c4b064c6a618 = t549;

    // 0x77da1aade4b0cfea: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t550;
    *(uint8_t*)0x4a60c4b064c6a618 = t550;

    // 0x77da1aade4b0cfec: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t551;
    *(uint8_t*)0x4a60c4b064c6a618 = t551;

    // 0x77da1aade4b0cfee: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t552;
    *(uint8_t*)0x4a60c4b064c6a618 = t552;

    // 0x77da1aade4b0cff0: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t553;
    *(uint8_t*)0x4a60c4b064c6a618 = t553;

    // 0x77da1aade4b0cff2: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t554;
    *(uint8_t*)0x4a60c4b064c6a618 = t554;

    // 0x77da1aade4b0cff4: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t555;
    *(uint8_t*)0x4a60c4b064c6a618 = t555;

    // 0x77da1aade4b0cff6: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t556;
    *(uint8_t*)0x4a60c4b064c6a618 = t556;

    // 0x77da1aade4b0cff8: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t557;
    *(uint8_t*)0x4a60c4b064c6a618 = t557;

    // 0x77da1aade4b0cffa: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t558;
    *(uint8_t*)0x4a60c4b064c6a618 = t558;

    // 0x77da1aade4b0cffc: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t559;
    *(uint8_t*)0x4a60c4b064c6a618 = t559;

    // 0x77da1aade4b0cffe: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t560;
    *(uint8_t*)0x4a60c4b064c6a618 = t560;

    // 0x77da1aade4b0d000: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t561;
    *(uint8_t*)0x4a60c4b064c6a618 = t561;

    // 0x77da1aade4b0d002: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t562;
    *(uint8_t*)0x4a60c4b064c6a618 = t562;

    // 0x77da1aade4b0d004: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t563;
    *(uint8_t*)0x4a60c4b064c6a618 = t563;

    // 0x77da1aade4b0d006: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t564;
    *(uint8_t*)0x4a60c4b064c6a618 = t564;

    // 0x77da1aade4b0d008: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t565;
    *(uint8_t*)0x4a60c4b064c6a618 = t565;

    // 0x77da1aade4b0d00a: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t566;
    *(uint8_t*)0x4a60c4b064c6a618 = t566;

    // 0x77da1aade4b0d00c: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t567;
    *(uint8_t*)0x4a60c4b064c6a618 = t567;

    // 0x77da1aade4b0d00e: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t568;
    *(uint8_t*)0x4a60c4b064c6a618 = t568;

    // 0x77da1aade4b0d010: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t569;
    *(uint8_t*)0x4a60c4b064c6a618 = t569;

    // 0x77da1aade4b0d012: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t570;
    *(uint8_t*)0x4a60c4b064c6a618 = t570;

    // 0x77da1aade4b0d014: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t571;
    *(uint8_t*)0x4a60c4b064c6a618 = t571;

    // 0x77da1aade4b0d016: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t572;
    *(uint8_t*)0x4a60c4b064c6a618 = t572;

    // 0x77da1aade4b0d018: add byte ptr [rax], al
    *(uint8_t*)0x4a60c4b064c6a618 = t573;
    *(uint8_t*)0x4a60c4b064c6a618 = t573;
```
