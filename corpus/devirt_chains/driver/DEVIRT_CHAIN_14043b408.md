# Devirtualized pseudocode — chain driver_14043b408

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043b408` |
| seed | `0x75d76e67f7872bab` |
| insns_emulated | `3916` |
| expected_insns | `1239` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a36` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1212 |
| raw mem_writes | 6443 |
| stmts after lifting | 2583 |
| constant-only writes before fold | 1379 |
| constant-only writes after fold  | 1379 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 727 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a38
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2980)
    t2 = (v2985 ^ v2983)
    t3 = (v2989 * v2983)
    t4 = (v3000 >> 0x3c)
    t5 = (v3009 >> 0x20)
    t6 = (v3011 >> (zext<64>(extract<7:0>(v3002)) & 0x3f))
    t7 = (v3018 ^ v2996)
    t8 = (v3036 ^ v3034)
    t9 = (v3038 * v3034)
   t10 = (v3049 >> 0x3c)
   t11 = (v3058 >> 0x20)
   t12 = (v3060 >> (zext<64>(extract<7:0>(v3051)) & 0x3f))
   t13 = (v3032 * v2983)
   t14 = (v3067 ^ v3045)
   t15 = (v3078 * v3034)
   t16 = (v3085 ^ v3074)
   t17 = (v3098 ^ v3096)
   t18 = (v3111 * v3096)
   t19 = (v3122 >> 0x3c)
   t20 = (v3131 >> 0x20)
   t21 = (v3133 >> (zext<64>(extract<7:0>(v3124)) & 0x3f))
   t22 = (v3147 ^ v3089)
   t23 = (v3140 ^ v3118)
   t24 = (v3156 * v3096)
   t25 = (v3163 ^ v3074)
   t26 = (v3185 ^ v3167)
   t27 = (v3187 | v3149)
   t28 = concat(0x0, ((v3226 == 1) ? 0x1 : 0x0))
   t29 = (v3243 ^ v3241)
   t30 = (v3245 * v3241)
   t31 = (v3256 >> 0x3c)
   t32 = (v3265 >> 0x20)
   t33 = (v3267 >> (zext<64>(extract<7:0>(v3258)) & 0x3f))
   t34 = (v3274 ^ v3252)
   t35 = (v3281 * v3241)
   t36 = (v3288 ^ v3074)
   t37 = (v3299 ^ v3292)
   t38 = concat(0x0, ((v3306 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3323)
   t40 = (0x3 + v3342)
   t41 = (v3344 >> 0x3f)
   t42 = (v3353 >> 0x3f)
   t43 = zext<?>(v3362)
   t44 = concat(extract<63:8>(v3363), (extract<7:0>(v3355) ^ 0x13))
   t45 = zext<?>(v3383)
   t46 = concat(extract<63:8>(v3384), (extract<7:0>(v3355) ^ extract<7:0>(v3346)))
   t47 = concat(extract<63:8>(v3384), ((extract<7:0>(v3355) ^ extract<7:0>(v3346)) & (extract<7:0>(v3355) ^ 0x13)))
   t48 = (v3402 ^ v3400)
   t49 = (v3404 * v3400)
   t50 = (v3415 >> 0x3c)
   t51 = (v3424 >> 0x20)
   t52 = (v3426 >> (zext<64>(extract<7:0>(v3417)) & 0x3f))
   t53 = concat(extract<63:8>(v3384), (((extract<7:0>(v3355) ^ extract<7:0>(v3346)) & (extract<7:0>(v3355) ^ 0x13)) ^ extract<7:0>(v3346)))
   t54 = (v3433 ^ v3411)
   t55 = (v3447 * v3400)
   t56 = (v3460 ^ v3458)
   t57 = (v3462 * v3458)
   t58 = (v3473 >> 0x3c)
   t59 = (v3482 >> 0x20)
   t60 = (v3484 >> (zext<64>(extract<7:0>(v3475)) & 0x3f))
   t61 = (v3491 ^ v3469)
   t62 = (v3498 * v3458)
   t63 = (v3505 ^ v3454)
   t64 = (v3516 ^ v3509)
   t65 = (v3527 ^ v3525)
   t66 = (v3540 * v3525)
   t67 = (v3551 >> 0x3c)
   t68 = (v3560 >> 0x20)
   t69 = (v3562 >> (zext<64>(extract<7:0>(v3553)) & 0x3f))
   t70 = (v3569 ^ v3547)
   t71 = (v3576 * v3525)
   t72 = (v3583 ^ v3454)
   t73 = (v3342 ^ v3594)
   t74 = (v3596 * v3594)
   t75 = (v3607 >> 0x3c)
   t76 = (v3616 >> 0x20)
   t77 = (v3618 >> (zext<64>(extract<7:0>(v3609)) & 0x3f))
   t78 = (v3632 ^ v3587)
   t79 = (v3634 | v3518)
   t80 = (v3625 ^ v3603)
   t81 = (v3648 * v3594)
   t82 = (v3655 ^ v3454)
   t83 = (v3666 ^ v3659)
   t84 = (v3668 | v3641)
   t85 = concat(extract<63:8>(v3675), ((v3680 == 0) ? 0x1 : 0x0))
   t86 = concat(extract<63:8>(v3384), ~((((extract<7:0>(v3355) ^ extract<7:0>(v3346)) & (extract<7:0>(v3355) ^ 0x13)) ^ extract<7:0>(v3346))))
   t87 = concat(extract<63:8>(v3675), (((v3680 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3355) ^ extract<7:0>(v3346)) & (extract<7:0>(v3355) ^ 0x13)) ^ extract<7:0>(v3346)))))
   t88 = concat(extract<63:8>(v3355), (extract<7:0>(v3355) ^ (((v3680 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3355) ^ extract<7:0>(v3346)) & (extract<7:0>(v3355) ^ 0x13)) ^ extract<7:0>(v3346))))))
   t89 = concat(extract<63:8>(v3355), ((extract<7:0>(v3355) ^ (((v3680 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3355) ^ extract<7:0>(v3346)) & (extract<7:0>(v3355) ^ 0x13)) ^ extract<7:0>(v3346))))) & (extract<7:0>(v3355) ^ 0x13)))
   t90 = concat(extract<63:8>(v3355), (((extract<7:0>(v3355) ^ (((v3680 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3355) ^ extract<7:0>(v3346)) & (extract<7:0>(v3355) ^ 0x13)) ^ extract<7:0>(v3346))))) & (extract<7:0>(v3355) ^ 0x13)) ^ (((v3680 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3355) ^ extract<7:0>(v3346)) & (extract<7:0>(v3355) ^ 0x13)) ^ extract<7:0>(v3346))))))
   t91 = zext<?>(v3733)
   t92 = (v3734 | v3324)
   t93 = (v3754 * v3747)
   t94 = (v3694 + v3756)
   t95 = (v4068 * v3925)
   t96 = (v4070 - v3953)
   t97 = (v4060 + v4085)
   t98 = (v4128 * v3747)
   t99 = (v4155 + v4163)
  t100 = (v4633 * v3747)
  t101 = (v4664 + v4641)
  t102 = (v5348 ^ v5344)
  t103 = (v5350 * v5344)
  t104 = (v5361 >> 0x3c)
  t105 = (v5370 >> 0x20)
  t106 = (v5372 >> (zext<64>(extract<7:0>(v5363)) & 0x3f))
  t107 = (v5388 ^ v5386)
  t108 = (v5390 * v5386)
  t109 = (v5401 >> 0x3c)
  t110 = (v5410 >> 0x20)
  t111 = (v5412 >> (zext<64>(extract<7:0>(v5403)) & 0x3f))
  t112 = (v5379 ^ v5357)
  t113 = (v5426 * v5344)
  t114 = (v5419 ^ v5397)
  t115 = (v5437 * v5386)
  t116 = (v5433 ^ v5444)
  t117 = (v5455 ^ v5448)
  t118 = (v5466 ^ v5464)
  t119 = (v5468 * v5464)
  t120 = (v5479 >> 0x3c)
  t121 = (v5488 >> 0x20)
  t122 = (v5490 >> (zext<64>(extract<7:0>(v5481)) & 0x3f))
  t123 = (v5497 ^ v5475)
  t124 = (v5504 * v5464)
  t125 = (v5511 ^ v5444)
  t126 = (v5522 ^ v5515)
  t127 = (v5524 | v5457)
  t128 = (v5540 ^ v5538)
  t129 = (v5542 * v5538)
  t130 = (v5553 >> 0x3c)
  t131 = (v5562 >> 0x20)
  t132 = (v5564 >> (zext<64>(extract<7:0>(v5555)) & 0x3f))
  t133 = (v5571 ^ v5549)
  t134 = (v5578 * v5538)
  t135 = (v5585 ^ v5444)
  t136 = (v5596 ^ v5589)
  t137 = concat(extract<63:8>(v5605), 0x0)
  t138 = (v5598 | v5531)
  t139 = concat(0x0, ((v5653 == 1) ? 0x1 : 0x0))
  t140 = concat(0x0, ((v5653 == 0) ? 0x1 : 0x0))
  t141 = zext<?>(v5668)
  t142 = (v5680 ^ v5678)
  t143 = (v5682 * v5678)
  t144 = (v5693 >> 0x3c)
  t145 = (v5702 >> 0x20)
  t146 = (v5704 >> (zext<64>(extract<7:0>(v5695)) & 0x3f))
  t147 = (v5711 ^ v5689)
  t148 = (v5736 * v5678)
  t149 = (v5743 ^ v3074)
  t150 = (v5823 + v5775)
  t151 = (v6799 - v6801)
  t152 = -(v6801)
  t153 = (v7023 ^ v7019)
  t154 = (v7025 * v7019)
  t155 = (v7036 >> 0x3c)
  t156 = (v7045 >> 0x20)
  t157 = (v7047 >> (zext<64>(extract<7:0>(v7038)) & 0x3f))
  t158 = (v7054 ^ v7032)
  t159 = (v7021 ^ v7068)
  t160 = (v7070 * v7068)
  t161 = (v7081 >> 0x3c)
  t162 = (v7090 >> 0x20)
  t163 = (v7092 >> (zext<64>(extract<7:0>(v7083)) & 0x3f))
  t164 = (v7061 * v7019)
  t165 = (v7099 ^ v7077)
  t166 = (v7110 * v7068)
  t167 = (v7117 ^ v7106)
  t168 = (v7128 ^ v7121)
  t169 = (v7130 + v6625)
  t170 = (v7145 * v7137)
  t171 = (v7171 + v7163)
  t172 = (v7291 - v7282)
  t173 = (v7312 & v7301)
  t174 = (v7332 >> 0x2a)
  t175 = zext<?>(v7343)
  t176 = zext<?>(v7359)
  t177 = (v7301 & v7293)
  t178 = zext<?>(v7383)
  t179 = (v7384 << 0x2a)
  t180 = (v7392 | v7368)
  t181 = (v7406 - v7399)
  t182 = (v7424 & v7422)
  t183 = (v7289 & v7422)
  t184 = (v7280 >> 0x26)
  t185 = zext<?>(v7456)
  t186 = zext<?>(v7472)
  t187 = (v7293 & v7422)
  t188 = zext<?>(v7496)
  t189 = (v7497 << 0x26)
  t190 = (v7481 - v7512)
  t191 = (v7514 + v7505)
  t192 = (v7581 - v7399)
  t193 = (v7724 | v3221)
  t194 = concat(0x0, ((v7731 == 0) ? 0x1 : 0x0))
  t195 = zext<?>(v7735)
  t196 = (v7736 | v7743)
  t197 = (v7927 * v7920)
  t198 = (v7933 + v7929)
  t199 = (v7935 * v3912)
  t200 = (v7999 + v7991)
  t201 = (v8082 + v4070)
  t202 = zext<?>(v8191)
  t203 = zext<?>(v8194)
  t204 = zext<?>(v8202)
  t205 = zext<?>(v8205)
  t206 = zext<?>(v8214)
  t207 = (v8222 >> 0x1e)
  t208 = concat(0x0, (((~(v8258) & ~(v8262)) == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v8266)
  t210 = zext<?>(v8285)
  t211 = concat(0x0, (((~(v8302) & ~(v8306)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v8327)
  t213 = zext<?>(v8336)
  t214 = zext<?>(v8345)
  t215 = (v8337 << 0x1e)
  t216 = (v8215 | v8353)
  t217 = (v8172 >> 0x3c)
  t218 = concat(0x2435964e72e0e1, (((~(v8383) & ~(v8387)) == 1) ? 0x1 : 0x0))
  t219 = concat(extract<63:8>(v8267), ((v8396 == 1) ? 0x1 : 0x0))
  t220 = concat(0x0, ((((~(v8258) & ~(v8262)) == 1) ? 0x1 : 0x0) & ((v8396 == 1) ? 0x1 : 0x0)))
  t221 = concat(0x0, (((((~(v8258) & ~(v8262)) == 1) ? 0x1 : 0x0) & ((v8396 == 1) ? 0x1 : 0x0)) | (((~(v8383) & ~(v8387)) == 1) ? 0x1 : 0x0)))
  t222 = concat(0x2435964e72e0e1, (((~(v8416) & ~(v8420)) == 1) ? 0x1 : 0x0))
  t223 = concat(0x0, extract<7:0>(v8367))
  t224 = concat(0x0, (extract<7:0>(v8367) + (((((~(v8258) & ~(v8262)) == 1) ? 0x1 : 0x0) & ((v8396 == 1) ? 0x1 : 0x0)) | (((~(v8383) & ~(v8387)) == 1) ? 0x1 : 0x0))))
  t225 = concat(0x0, ((((~(v8302) & ~(v8306)) == 1) ? 0x1 : 0x0) | (((~(v8416) & ~(v8420)) == 1) ? 0x1 : 0x0)))
  t226 = concat(0x0, ((extract<7:0>(v8367) + (((((~(v8258) & ~(v8262)) == 1) ? 0x1 : 0x0) & ((v8396 == 1) ? 0x1 : 0x0)) | (((~(v8383) & ~(v8387)) == 1) ? 0x1 : 0x0))) + ((((~(v8302) & ~(v8306)) == 1) ? 0x1 : 0x0) | (((~(v8416) & ~(v8420)) == 1) ? 0x1 : 0x0))))
  t227 = (v8576 & v8360)
  t228 = concat(0x0, (((extract<7:0>(v8367) + (((((~(v8258) & ~(v8262)) == 1) ? 0x1 : 0x0) & ((v8396 == 1) ? 0x1 : 0x0)) | (((~(v8383) & ~(v8387)) == 1) ? 0x1 : 0x0))) + ((((~(v8302) & ~(v8306)) == 1) ? 0x1 : 0x0) | (((~(v8416) & ~(v8420)) == 1) ? 0x1 : 0x0))) - 0x1))
  t229 = zext<?>(v8593)
  t230 = (v8594 << 0x3c)
  t231 = (v8603 + v8596)
  t232 = (v8706 - v8698)
  t233 = (v8716 + v8708)
  t234 = (v9244 * v9242)
  t235 = (v9250 >> 0x20)
  t236 = (v9259 >> 0x3c)
  t237 = (v9252 >> (zext<64>(extract<7:0>(v9261)) & 0x3f))
  t238 = (v9268 ^ v9246)
  t239 = (v9277 * v9242)
  t240 = (v9284 ^ v9238)
  t241 = (v9309 * v9288)
  t242 = -(v9311)
  t243 = (v9327 * v9288)
  t244 = (v9333 ^ v9238)
  t245 = (v9335 ^ v9329)
  t246 = (v9349 * v9288)
  t247 = (v9355 - v9351)
  t248 = extract<63:56>(v2048)
  t249 = extract<55:48>(v2048)
  t250 = extract<47:40>(v2048)
  t251 = extract<39:32>(v2048)
  t252 = extract<31:24>(v2048)
  t253 = extract<23:16>(v2048)
  t254 = extract<15:8>(v2048)
  t255 = extract<63:56>(v2050)
  t256 = extract<55:48>(v2050)
  t257 = extract<47:40>(v2050)
  t258 = extract<39:32>(v2050)
  t259 = extract<31:24>(v2050)
  t260 = extract<23:16>(v2050)
  t261 = extract<15:8>(v2050)
  t262 = extract<63:56>(v2054)
  t263 = extract<55:48>(v2054)
  t264 = extract<47:40>(v2054)
  t265 = extract<39:32>(v2054)
  t266 = extract<31:24>(v2054)
  t267 = extract<23:16>(v2054)
  t268 = extract<15:8>(v2054)
  t269 = extract<63:56>(v2058)
  t270 = extract<55:48>(v2058)
  t271 = extract<47:40>(v2058)
  t272 = extract<39:32>(v2058)
  t273 = extract<31:24>(v2058)
  t274 = extract<23:16>(v2058)
  t275 = extract<15:8>(v2058)
  t276 = extract<63:56>(v2056)
  t277 = extract<55:48>(v2056)
  t278 = extract<47:40>(v2056)
  t279 = extract<39:32>(v2056)
  t280 = extract<31:24>(v2056)
  t281 = extract<23:16>(v2056)
  t282 = extract<15:8>(v2056)
  t283 = extract<63:56>(v2051)
  t284 = extract<55:48>(v2051)
  t285 = extract<47:40>(v2051)
  t286 = extract<39:32>(v2051)
  t287 = extract<31:24>(v2051)
  t288 = extract<23:16>(v2051)
  t289 = extract<15:8>(v2051)
  t290 = extract<63:56>(v2053)
  t291 = extract<55:48>(v2053)
  t292 = extract<47:40>(v2053)
  t293 = extract<39:32>(v2053)
  t294 = extract<31:24>(v2053)
  t295 = extract<23:16>(v2053)
  t296 = extract<15:8>(v2053)
  t297 = extract<63:56>(v2055)
  t298 = extract<55:48>(v2055)
  t299 = extract<47:40>(v2055)
  t300 = extract<39:32>(v2055)
  t301 = extract<31:24>(v2055)
  t302 = extract<23:16>(v2055)
  t303 = extract<15:8>(v2055)
  t304 = extract<63:56>(v2057)
  t305 = extract<55:48>(v2057)
  t306 = extract<47:40>(v2057)
  t307 = extract<39:32>(v2057)
  t308 = extract<31:24>(v2057)
  t309 = extract<23:16>(v2057)
  t310 = extract<15:8>(v2057)
  t311 = extract<63:56>(v2403)
  t312 = extract<55:48>(v2403)
  t313 = extract<47:40>(v2403)
  t314 = extract<39:32>(v2403)
  t315 = extract<31:24>(v2403)
  t316 = extract<23:16>(v2403)
  t317 = extract<15:8>(v2403)
  t318 = extract<63:56>(v2059)
  t319 = extract<55:48>(v2059)
  t320 = extract<47:40>(v2059)
  t321 = extract<39:32>(v2059)
  t322 = extract<31:24>(v2059)
  t323 = extract<23:16>(v2059)
  t324 = extract<15:8>(v2059)
  t325 = extract<63:56>(v2049)
  t326 = extract<55:48>(v2049)
  t327 = extract<47:40>(v2049)
  t328 = extract<39:32>(v2049)
  t329 = extract<31:24>(v2049)
  t330 = extract<23:16>(v2049)
  t331 = extract<15:8>(v2049)
  t332 = zext<?>(v2531)
  t333 = extract<63:56>(v2987)
  t334 = extract<55:48>(v2987)
  t335 = extract<47:40>(v2987)
  t336 = extract<39:32>(v2987)
  t337 = extract<31:24>(v2980)
  t338 = extract<23:16>(v2980)
  t339 = extract<15:8>(v2980)
  t340 = extract<63:56>(v3074)
  t341 = extract<55:48>(v3074)
  t342 = extract<47:40>(v3074)
  t343 = extract<39:32>(v3074)
  t344 = extract<31:24>(v3074)
  t345 = extract<23:16>(v3074)
  t346 = extract<15:8>(v3074)
  t347 = extract<63:56>(v3221)
  t348 = extract<55:48>(v3221)
  t349 = extract<47:40>(v3221)
  t350 = extract<39:32>(v3221)
  t351 = extract<31:24>(v3221)
  t352 = extract<23:16>(v3221)
  t353 = extract<15:8>(v3221)
  t354 = extract<63:56>(v3301)
  t355 = extract<55:48>(v3301)
  t356 = extract<47:40>(v3301)
  t357 = extract<39:32>(v3301)
  t358 = extract<31:24>(v3301)
  t359 = extract<23:16>(v3301)
  t360 = extract<15:8>(v3301)
  t361 = (extract<31:0>(v3321) & extract<31:0>(v3239))
  t362 = extract<63:56>(v3324)
  t363 = extract<55:48>(v3324)
  t364 = extract<47:40>(v3324)
  t365 = extract<39:32>(v3324)
  t366 = extract<31:24>(v3323)
  t367 = extract<23:16>(v3323)
  t368 = extract<15:8>(v3323)
  t369 = extract<31:0>(v3355)
  t370 = extract<63:56>(v3342)
  t371 = extract<55:48>(v3342)
  t372 = extract<47:40>(v3342)
  t373 = extract<39:32>(v3342)
  t374 = extract<31:24>(v3342)
  t375 = extract<23:16>(v3342)
  t376 = extract<15:8>(v3342)
  t377 = (((extract<7:0>(v3355) ^ (((v3680 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3355) ^ extract<7:0>(v3346)) & (extract<7:0>(v3355) ^ 0x13)) ^ extract<7:0>(v3346))))) & (extract<7:0>(v3355) ^ 0x13)) ^ (((v3680 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3355) ^ extract<7:0>(v3346)) & (extract<7:0>(v3355) ^ 0x13)) ^ extract<7:0>(v3346)))))
  t378 = zext<?>(v3732)
  t379 = extract<63:56>(v3734)
  t380 = extract<55:48>(v3734)
  t381 = extract<47:40>(v3734)
  t382 = extract<39:32>(v3734)
  t383 = extract<31:24>(v3733)
  t384 = extract<23:16>(v3733)
  t385 = extract<15:8>(v3733)
  t386 = extract<63:56>(v3747)
  t387 = extract<55:48>(v3747)
  t388 = extract<47:40>(v3747)
  t389 = extract<39:32>(v3747)
  t390 = extract<31:24>(v3747)
  t391 = extract<23:16>(v3747)
  t392 = extract<15:8>(v3747)
  t393 = extract<63:56>(v3821)
  t394 = extract<55:48>(v3821)
  t395 = extract<47:40>(v3821)
  t396 = extract<39:32>(v3821)
  t397 = extract<31:24>(v3821)
  t398 = extract<23:16>(v3821)
  t399 = extract<15:8>(v3821)
  t400 = extract<63:56>(v3834)
  t401 = extract<55:48>(v3834)
  t402 = extract<47:40>(v3834)
  t403 = extract<39:32>(v3834)
  t404 = extract<31:24>(v3834)
  t405 = extract<23:16>(v3834)
  t406 = extract<15:8>(v3834)
  t407 = extract<63:56>(v3860)
  t408 = extract<55:48>(v3860)
  t409 = extract<47:40>(v3860)
  t410 = extract<39:32>(v3860)
  t411 = extract<31:24>(v3860)
  t412 = extract<23:16>(v3860)
  t413 = extract<15:8>(v3860)
  t414 = extract<63:56>(v3873)
  t415 = extract<55:48>(v3873)
  t416 = extract<47:40>(v3873)
  t417 = extract<39:32>(v3873)
  t418 = extract<31:24>(v3873)
  t419 = extract<23:16>(v3873)
  t420 = extract<15:8>(v3873)
  t421 = extract<63:56>(v3886)
  t422 = extract<55:48>(v3886)
  t423 = extract<47:40>(v3886)
  t424 = extract<39:32>(v3886)
  t425 = extract<31:24>(v3886)
  t426 = extract<23:16>(v3886)
  t427 = extract<15:8>(v3886)
  t428 = extract<63:56>(v3912)
  t429 = extract<55:48>(v3912)
  t430 = extract<47:40>(v3912)
  t431 = extract<39:32>(v3912)
  t432 = extract<31:24>(v3912)
  t433 = extract<23:16>(v3912)
  t434 = extract<15:8>(v3912)
  t435 = extract<63:56>(v3925)
  t436 = extract<55:48>(v3925)
  t437 = extract<47:40>(v3925)
  t438 = extract<39:32>(v3925)
  t439 = extract<31:24>(v3925)
  t440 = extract<23:16>(v3925)
  t441 = extract<15:8>(v3925)
  t442 = extract<63:56>(v4070)
  t443 = extract<55:48>(v4070)
  t444 = extract<47:40>(v4070)
  t445 = extract<39:32>(v4070)
  t446 = extract<31:24>(v4070)
  t447 = extract<23:16>(v4070)
  t448 = extract<15:8>(v4070)
  t449 = ((v5653 == 0) ? 0x1 : 0x0)
  t450 = extract<31:0>(v5659)
  t451 = (extract<31:0>(v5657) | v3323)
  t452 = extract<63:56>(v5747)
  t453 = extract<55:48>(v5747)
  t454 = extract<47:40>(v5747)
  t455 = extract<39:32>(v5747)
  t456 = extract<31:24>(v5747)
  t457 = extract<23:16>(v5747)
  t458 = extract<15:8>(v5747)
  t459 = extract<63:56>(v6901)
  t460 = extract<55:48>(v6901)
  t461 = extract<47:40>(v6901)
  t462 = extract<39:32>(v6901)
  t463 = extract<31:24>(v6901)
  t464 = extract<23:16>(v6901)
  t465 = extract<15:8>(v6901)
  t466 = extract<31:0>(v7334)
  t467 = (extract<31:0>(v7334) + zext<?>(v7353))
  t468 = (v7314 - v7368)
  t469 = (v7359 - (v7343 + zext<?>(v7377)))
  t470 = extract<31:0>(v7440)
  t471 = (v7433 - v7481)
  t472 = (v7472 - (v7456 + zext<?>(v7490)))
  t473 = extract<63:56>(v7677)
  t474 = extract<55:48>(v7677)
  t475 = extract<47:40>(v7677)
  t476 = extract<39:32>(v7677)
  t477 = extract<31:24>(v7677)
  t478 = extract<23:16>(v7677)
  t479 = extract<15:8>(v7677)
  t480 = (extract<31:0>(v7733) & extract<31:0>(v5659))
  t481 = extract<63:56>(v7943)
  t482 = extract<55:48>(v7943)
  t483 = extract<47:40>(v7943)
  t484 = extract<39:32>(v7943)
  t485 = extract<31:24>(v7943)
  t486 = extract<23:16>(v7943)
  t487 = extract<15:8>(v7943)
  t488 = extract<31:0>((v8172 + 0x1))
  t489 = (v8191 & 0x3fffffff)
  t490 = extract<31:0>((v8164 + v8172))
  t491 = (v8202 + 0x3fffff60)
  t492 = (v8205 & 0x3fffffff)
  t493 = (0x1 - v8194)
  t494 = (extract<31:0>(v8224) + extract<31:0>(v8264))
  t495 = (v8266 & 0x3fffffff)
  t496 = (v8194 - v8214)
  t497 = (v8266 + extract<31:0>(v8308))
  t498 = (v8327 + 0x3fffffff)
  t499 = (0x3fffffff & v8336)
  t500 = -(v8285)
  t501 = (v8285 - v8345)
  t502 = extract<63:56>(v8465)
  t503 = extract<55:48>(v8465)
  t504 = extract<47:40>(v8465)
  t505 = extract<39:32>(v8465)
  t506 = extract<31:24>(v8465)
  t507 = extract<23:16>(v8465)
  t508 = extract<15:8>(v8465)
  t509 = extract<63:56>(v8491)
  t510 = extract<55:48>(v8491)
  t511 = extract<47:40>(v8491)
  t512 = extract<39:32>(v8491)
  t513 = extract<31:24>(v8491)
  t514 = extract<23:16>(v8491)
  t515 = extract<15:8>(v8491)
  t516 = extract<63:56>(v8530)
  t517 = extract<55:48>(v8530)
  t518 = extract<47:40>(v8530)
  t519 = extract<39:32>(v8530)
  t520 = extract<31:24>(v8530)
  t521 = extract<23:16>(v8530)
  t522 = extract<15:8>(v8530)
  t523 = (((extract<7:0>(v8367) + (((((~(v8258) & ~(v8262)) == 1) ? 0x1 : 0x0) & ((v8396 == 1) ? 0x1 : 0x0)) | (((~(v8383) & ~(v8387)) == 1) ? 0x1 : 0x0))) + ((((~(v8302) & ~(v8306)) == 1) ? 0x1 : 0x0) | (((~(v8416) & ~(v8420)) == 1) ? 0x1 : 0x0))) - 0x1)
  t524 = zext<?>(v8592)
  t525 = extract<63:56>(v9116)
  t526 = extract<55:48>(v9116)
  t527 = extract<47:40>(v9116)
  t528 = extract<39:32>(v9116)
  t529 = extract<31:24>(v9116)
  t530 = extract<23:16>(v9116)
  t531 = extract<15:8>(v9116)
  t532 = extract<63:56>(v9124)
  t533 = extract<55:48>(v9124)
  t534 = extract<47:40>(v9124)
  t535 = extract<39:32>(v9124)
  t536 = extract<31:24>(v9124)
  t537 = extract<23:16>(v9124)
  t538 = extract<15:8>(v9124)
  t539 = extract<63:56>(v9156)
  t540 = extract<55:48>(v9156)
  t541 = extract<47:40>(v9156)
  t542 = extract<39:32>(v9156)
  t543 = extract<31:24>(v9156)
  t544 = extract<23:16>(v9156)
  t545 = extract<15:8>(v9156)
  t546 = extract<63:56>(v9154)
  t547 = extract<55:48>(v9154)
  t548 = extract<47:40>(v9154)
  t549 = extract<39:32>(v9154)
  t550 = extract<31:24>(v9154)
  t551 = extract<23:16>(v9154)
  t552 = extract<15:8>(v9154)
  t553 = extract<7:0>(v9302)
  t554 = (0x2 * extract<7:0>(v9302))
  t555 = (0x3 * extract<7:0>(v9302))
  t556 = (0x4 * extract<7:0>(v9302))
  t557 = (0x5 * extract<7:0>(v9302))
  t558 = (0x6 * extract<7:0>(v9302))
  t559 = (0x7 * extract<7:0>(v9302))
  t560 = (0x8 * extract<7:0>(v9302))
  t561 = (0x9 * extract<7:0>(v9302))
  t562 = (0xa * extract<7:0>(v9302))
  t563 = (0xb * extract<7:0>(v9302))
  t564 = (0xc * extract<7:0>(v9302))
  t565 = (0xd * extract<7:0>(v9302))
  t566 = (0xe * extract<7:0>(v9302))
  t567 = (0xf * extract<7:0>(v9302))
  t568 = (0x10 * extract<7:0>(v9302))
  t569 = (0x11 * extract<7:0>(v9302))
  t570 = (0x12 * extract<7:0>(v9302))
  t571 = (0x13 * extract<7:0>(v9302))
  t572 = (0x14 * extract<7:0>(v9302))
  t573 = (0x15 * extract<7:0>(v9302))
  t574 = (0x16 * extract<7:0>(v9302))
  t575 = (0x17 * extract<7:0>(v9302))
  t576 = (0x18 * extract<7:0>(v9302))
  t577 = (0x19 * extract<7:0>(v9302))
  t578 = (0x1a * extract<7:0>(v9302))
  t579 = (0x1b * extract<7:0>(v9302))
  t580 = (0x1c * extract<7:0>(v9302))
  t581 = (0x1d * extract<7:0>(v9302))
  t582 = (0x1e * extract<7:0>(v9302))
  t583 = (0x1f * extract<7:0>(v9302))
  t584 = (0x20 * extract<7:0>(v9302))
  t585 = (0x21 * extract<7:0>(v9302))
  t586 = (0x22 * extract<7:0>(v9302))
  t587 = (0x23 * extract<7:0>(v9302))
  t588 = (0x24 * extract<7:0>(v9302))
  t589 = (0x25 * extract<7:0>(v9302))
  t590 = (0x26 * extract<7:0>(v9302))
  t591 = (0x27 * extract<7:0>(v9302))
  t592 = (0x28 * extract<7:0>(v9302))
  t593 = (0x29 * extract<7:0>(v9302))
  t594 = (0x2a * extract<7:0>(v9302))
  t595 = (0x2b * extract<7:0>(v9302))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14014ed37: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1404baa8c: mov rbp, rsp
    rbp = v2770;

    // 0x1404baa96: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1404baaa2: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1404baab1: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1404bab0f: add r15, rcx
    r15 = v2905;

    // 0x1404bab41: movzx ecx, byte ptr [r12 + 0x120]
    rcx = t1;

    // 0x1404bab54: mov rdx, rcx
    rdx = v2981;

    // 0x1404bab57: mov rsi, rcx
    rsi = v2981;

    // 0x1404bab5a: xor rdx, rax
    rdx = t2;

    // 0x1404bab5d: imul rdx, rax
    rdx = t3;

    // 0x1404bab61: mov rcx, rdx
    rcx = v2996;

    // 0x1404bab64: shr rcx, 0x3c
    rcx = t4;

    // 0x1404bab68: mov rdi, rdx
    rdi = v2996;

    // 0x1404bab6b: shr rdi, 0x20
    rdi = t5;

    // 0x1404bab6f: shr rdi, cl
    rdi = t6;

    // 0x1404bab72: xor rdi, rdx
    rdi = t7;

    // 0x1404bab75: mov r9, rdi
    r9 = v3025;

    // 0x1404bab82: mov r8, rsi
    r8 = v2987;

    // 0x1404bab85: xor r8, rdi
    r8 = t8;

    // 0x1404bab88: imul r8, rdi
    r8 = t9;

    // 0x1404bab8c: mov rcx, r8
    rcx = v3045;

    // 0x1404bab8f: shr rcx, 0x3c
    rcx = t10;

    // 0x1404bab93: mov rdx, r8
    rdx = v3045;

    // 0x1404bab96: shr rdx, 0x20
    rdx = t11;

    // 0x1404bab9a: shr rdx, cl
    rdx = t12;

    // 0x1404bab9d: imul r9, rax
    r9 = t13;

    // 0x1404baba1: xor rdx, r8
    rdx = t14;

    // 0x1404baba4: imul rdx, rdi
    rdx = t15;

    // 0x1404baba8: xor rdx, r9
    rdx = t16;

    // 0x1404babb5: mov rdi, rsi
    rdi = v2987;

    // 0x1404babbc: xor rdi, rax
    rdi = t17;

    // 0x1404babbf: imul rdi, rax
    rdi = t18;

    // 0x1404babc3: mov rcx, rdi
    rcx = v3118;

    // 0x1404babc6: shr rcx, 0x3c
    rcx = t19;

    // 0x1404babca: mov r8, rdi
    r8 = v3118;

    // 0x1404babcd: shr r8, 0x20
    r8 = t20;

    // 0x1404babd1: shr r8, cl
    r8 = t21;

    // 0x1404babde: xor rcx, rdx
    rcx = t22;

    // 0x1404babe1: xor r8, rdi
    r8 = t23;

    // 0x1404babe4: imul r8, rax
    r8 = t24;

    // 0x1404babe8: xor r8, r9
    r8 = t25;

    // 0x1404babf9: xor rdx, r8
    rdx = t26;

    // 0x1404bac0f: or rdx, rcx
    rdx = t27;

    // 0x1404bac19: sete al
    rax = t28;

    // 0x1404bac26: mov rdi, rsi
    rdi = v2987;

    // 0x1404bac29: xor rdi, rdx
    rdi = t29;

    // 0x1404bac2c: imul rdi, rdx
    rdi = t30;

    // 0x1404bac30: mov rcx, rdi
    rcx = v3252;

    // 0x1404bac33: shr rcx, 0x3c
    rcx = t31;

    // 0x1404bac37: mov r8, rdi
    r8 = v3252;

    // 0x1404bac3a: shr r8, 0x20
    r8 = t32;

    // 0x1404bac3e: shr r8, cl
    r8 = t33;

    // 0x1404bac41: xor r8, rdi
    r8 = t34;

    // 0x1404bac44: imul r8, rdx
    r8 = t35;

    // 0x1404bac48: xor r8, r9
    r8 = t36;

    // 0x1404bac55: xor rcx, r8
    rcx = t37;

    // 0x1404bac64: sete cl
    rcx = t38;

    // 0x1404bac67: and ecx, eax
    rcx = t39;

    // 0x1404bac6d: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x1404bac75: lea rax, [r9 + 3]
    rax = t40;

    // 0x1404bac79: shr rax, 0x3f
    rax = t41;

    // 0x1404bac7d: mov r8, r9
    r8 = v3342;

    // 0x1404bac80: shr r8, 0x3f
    r8 = t42;

    // 0x1404bac84: mov ebx, r8d
    rbx = t43;

    // 0x1404bac87: xor bl, r10b
    rbx = t44;

    // 0x1404bac91: mov r12d, r8d
    r12 = t45;

    // 0x1404bac94: xor r12b, al
    r12 = t46;

    // 0x1404bac97: and r12b, bl
    r12 = t47;

    // 0x1404baca4: mov r11, r9
    r11 = v3342;

    // 0x1404baca7: xor r11, rsi
    r11 = t48;

    // 0x1404bacaa: imul r11, rsi
    r11 = t49;

    // 0x1404bacae: mov rcx, r11
    rcx = v3411;

    // 0x1404bacb1: shr rcx, 0x3c
    rcx = t50;

    // 0x1404bacb5: mov rdi, r11
    rdi = v3411;

    // 0x1404bacb8: shr rdi, 0x20
    rdi = t51;

    // 0x1404bacbc: shr rdi, cl
    rdi = t52;

    // 0x1404bacbf: xor r12b, al
    r12 = t53;

    // 0x1404bacc2: xor rdi, r11
    rdi = t54;

    // 0x1404bacc5: imul rdi, rsi
    rdi = t55;

    // 0x1404bacd3: mov r11, r9
    r11 = v3342;

    // 0x1404bacd6: xor r11, rax
    r11 = t56;

    // 0x1404bacd9: imul r11, rax
    r11 = t57;

    // 0x1404bacdd: mov rcx, r11
    rcx = v3469;

    // 0x1404bace0: shr rcx, 0x3c
    rcx = t58;

    // 0x1404bace4: mov rsi, r11
    rsi = v3469;

    // 0x1404bace7: shr rsi, 0x20
    rsi = t59;

    // 0x1404baceb: shr rsi, cl
    rsi = t60;

    // 0x1404bacee: xor rsi, r11
    rsi = t61;

    // 0x1404bacf1: imul rsi, rax
    rsi = t62;

    // 0x1404bacf5: xor rsi, rdi
    rsi = t63;

    // 0x1404bad02: xor r11, rsi
    r11 = t64;

    // 0x1404bad0f: mov rdx, r9
    rdx = v3342;

    // 0x1404bad19: xor rdx, rsi
    rdx = t65;

    // 0x1404bad1c: imul rdx, rsi
    rdx = t66;

    // 0x1404bad20: mov rcx, rdx
    rcx = v3547;

    // 0x1404bad23: shr rcx, 0x3c
    rcx = t67;

    // 0x1404bad27: mov rax, rdx
    rax = v3547;

    // 0x1404bad2a: shr rax, 0x20
    rax = t68;

    // 0x1404bad2e: shr rax, cl
    rax = t69;

    // 0x1404bad31: xor rax, rdx
    rax = t70;

    // 0x1404bad34: imul rax, rsi
    rax = t71;

    // 0x1404bad38: xor rax, rdi
    rax = t72;

    // 0x1404bad45: xor r9, r10
    r9 = t73;

    // 0x1404bad48: imul r9, r10
    r9 = t74;

    // 0x1404bad4c: mov rcx, r9
    rcx = v3603;

    // 0x1404bad4f: shr rcx, 0x3c
    rcx = t75;

    // 0x1404bad53: mov rsi, r9
    rsi = v3603;

    // 0x1404bad56: shr rsi, 0x20
    rsi = t76;

    // 0x1404bad5a: shr rsi, cl
    rsi = t77;

    // 0x1404bad67: xor rcx, rax
    rcx = t78;

    // 0x1404bad6a: or rcx, r11
    rcx = t79;

    // 0x1404bad6d: xor rsi, r9
    rsi = t80;

    // 0x1404bad70: imul rsi, r10
    rsi = t81;

    // 0x1404bad74: xor rsi, rdi
    rsi = t82;

    // 0x1404bad81: xor rax, rsi
    rax = t83;

    // 0x1404bad84: or rax, rcx
    rax = t84;

    // 0x1404bad87: setne al
    rax = t85;

    // 0x1404bad9a: not r12b
    r12 = t86;

    // 0x1404bad9d: and al, r12b
    rax = t87;

    // 0x1404bada0: xor r8b, al
    r8 = t88;

    // 0x1404bada3: and r8b, bl
    r8 = t89;

    // 0x1404bada6: xor r8b, al
    r8 = t90;

    // 0x1404bada9: movzx r12d, r8b
    r12 = t91;

    // 0x1404badb1: or r12, qword ptr [rbp - 0x10]
    r12 = t92;

    // 0x1404badb5: mov rax, qword ptr [rbp - 8]
    rax = v2961;

    // 0x1404badb9: imul rax, r12
    rax = t93;

    // 0x1404badc1: add rcx, rax
    rcx = t94;

    // 0x1404badd5: mov r11, qword ptr [rbp - 0x80]
    r11 = v2818;

    // 0x1404baddf: mov r9, rdx
    r9 = v3802;

    // 0x1404bade2: mov rax, qword ptr [rbp - 0xd0]
    rax = v2673;

    // 0x1404bade9: mov rdx, qword ptr [rax]
    rdx = v2710;

    // 0x1404badf3: mov rdx, qword ptr [rax + 8]
    rdx = v2048;

    // 0x1404badfe: mov rdx, qword ptr [rax + 0x30]
    rdx = v2050;

    // 0x1404bae14: mov rdx, qword ptr [rax + 0x50]
    rdx = v2054;

    // 0x1404bae1f: mov rdx, qword ptr [rax + 0x88]
    rdx = v2058;

    // 0x1404bae2a: mov rdx, qword ptr [rax + 0xe8]
    rdx = v2051;

    // 0x1404bae38: mov rdx, qword ptr [rax + 0xf0]
    rdx = v2406;

    // 0x1404bae43: mov rdx, qword ptr [rax + 0x100]
    rdx = v2055;

    // 0x1404bae51: mov r8, qword ptr [rax + 0x170]
    r8 = v2049;

    // 0x1404bae7b: mov rax, rsi
    rax = v3953;

    // 0x1404bae7e: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2805;

    // 0x1404bae8b: sub rax, rcx
    rax = v3967;

    // 0x1404bae9e: add r14, rcx
    r14 = v3993;

    // 0x1404baea9: add r14, rdx
    r14 = v4001;

    // 0x1404baece: mov r14, r11
    r14 = v3792;

    // 0x1404baee8: imul rax, r8
    rax = t95;

    // 0x1404baef3: sub rax, rsi
    rax = t96;

    // 0x1404baef6: add rcx, rax
    rcx = t97;

    // 0x1404baf0f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2932;

    // 0x1404baf40: imul rdx, r12
    rdx = t98;

    // 0x1404baf44: add r8, rdx
    r8 = t99;

    // 0x1404baf47: mov r11, qword ptr [rbp - 0x28]
    r11 = v2792;

    // 0x1404baf7c: mov rdx, r13
    rdx = v4105;

    // 0x1404baf7f: xor rdx, rax
    rdx = v4214;

    // 0x1404baf86: mov rcx, rdx
    rcx = v4225;

    // 0x1404baf8d: mov r12, rdx
    r12 = v4225;

    // 0x1404bafa1: mov rbx, r13
    rbx = v4105;

    // 0x1404bafa4: xor rbx, r10
    rbx = v4254;

    // 0x1404bafab: mov rcx, rbx
    rcx = v4265;

    // 0x1404bafb2: mov r15, rbx
    r15 = v4265;

    // 0x1404bafe4: mov r10, r13
    r10 = v4105;

    // 0x1404bafe7: xor r10, rax
    r10 = v4332;

    // 0x1404bafee: mov rcx, r10
    rcx = v4343;

    // 0x1404baff5: mov rbx, r10
    rbx = v4343;

    // 0x1404bb016: mov r15, qword ptr [rbp - 0x20]
    r15 = v2860;

    // 0x1404bb020: or rcx, rdx
    rcx = v4325;

    // 0x1404bb030: mov r10, r13
    r10 = v4105;

    // 0x1404bb033: xor r10, rdx
    r10 = v4421;

    // 0x1404bb03a: mov rcx, r10
    rcx = v4432;

    // 0x1404bb041: mov rbx, r10
    rbx = v4432;

    // 0x1404bb048: shr rbx, cl
    rbx = v4447;

    // 0x1404bb06c: imul r9, rcx
    r9 = v4206;

    // 0x1404bb070: mov rbx, rcx
    rbx = v4493;

    // 0x1404bb077: mov rax, qword ptr [rbp - 0x18]
    rax = v2932;

    // 0x1404bb081: sub rax, r8
    rax = v4527;

    // 0x1404bb084: mov rcx, rax
    rcx = v4535;

    // 0x1404bb094: mov r9, rdi
    r9 = v3957;

    // 0x1404bb09a: add rsi, r8
    rsi = v4557;

    // 0x1404bb09d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3804;

    // 0x1404bb0a5: add rsi, rax
    rsi = v4565;

    // 0x1404bb0b9: mov r8, qword ptr [rbp - 0x28]
    r8 = v2792;

    // 0x1404bb0c7: mov rax, rdx
    rax = v4611;

    // 0x1404bb0ca: mov r10, rdx
    r10 = v4611;

    // 0x1404bb0dd: imul rdx, qword ptr [rbp - 0x38]
    rdx = t100;

    // 0x1404bb0ff: add rax, rdx
    rax = t101;

    // 0x1404bb11f: imul rdx, rbx
    rdx = v4699;

    // 0x1404bb123: mov rcx, r10
    rcx = v4621;

    // 0x1404bb12c: mov rbx, r15
    rbx = v4399;

    // 0x1404bb133: sub rcx, rax
    rcx = v4721;

    // 0x1404bb136: mov rdx, rcx
    rdx = v4735;

    // 0x1404bb149: add rsi, rax
    rsi = v4755;

    // 0x1404bb150: add rsi, rcx
    rsi = v4763;

    // 0x1404bb195: mov r11, r14
    r11 = v4056;

    // 0x1404bb19b: sub rcx, rdx
    rcx = v4845;

    // 0x1404bb1ae: add rax, rdx
    rax = v4871;

    // 0x1404bb1c2: mov r14, rdi
    r14 = v4573;

    // 0x1404bb1c5: add rcx, rsi
    rcx = v4889;

    // 0x1404bb1d9: mov rax, qword ptr [rbp - 0x48]
    rax = v3899;

    // 0x1404bb1dd: mov rsi, rax
    rsi = v4924;

    // 0x1404bb1e0: xor rsi, rdx
    rsi = v4922;

    // 0x1404bb1e7: mov rcx, rsi
    rcx = v4935;

    // 0x1404bb1ee: mov r9, rsi
    r9 = v4935;

    // 0x1404bb202: mov r8, rax
    r8 = v4924;

    // 0x1404bb205: mov r10, rax
    r10 = v4924;

    // 0x1404bb208: xor r8, rdi
    r8 = v4964;

    // 0x1404bb20f: mov rcx, r8
    rcx = v4977;

    // 0x1404bb216: mov rax, r8
    rax = v4977;

    // 0x1404bb238: mov rdi, r10
    rdi = v4968;

    // 0x1404bb23b: xor rdi, rsi
    rdi = v5028;

    // 0x1404bb242: mov rcx, rdi
    rcx = v5039;

    // 0x1404bb249: mov rdx, rdi
    rdx = v5039;

    // 0x1404bb267: mov rdi, r10
    rdi = v4968;

    // 0x1404bb26a: xor rdi, rsi
    rdi = v5086;

    // 0x1404bb271: mov rcx, rdi
    rcx = v5097;

    // 0x1404bb278: mov r8, rdi
    r8 = v5097;

    // 0x1404bb2cf: mov r8, r10
    r8 = v4968;

    // 0x1404bb2d2: xor r8, rsi
    r8 = v5206;

    // 0x1404bb2d9: mov rcx, r8
    rcx = v5217;

    // 0x1404bb2e0: mov r9, r8
    r9 = v5217;

    // 0x1404bb326: sub rcx, rdi
    rcx = v5320;

    // 0x1404bb32d: add rcx, rdi
    rcx = v5296;

    // 0x1404bb330: mov r15, rcx
    r15 = v5334;

    // 0x1404bb33d: mov r10, qword ptr [rbp - 0x50]
    r10 = v3873;

    // 0x1404bb341: mov rdi, r10
    rdi = v5346;

    // 0x1404bb344: xor rdi, rsi
    rdi = t102;

    // 0x1404bb347: imul rdi, rsi
    rdi = t103;

    // 0x1404bb34b: mov rcx, rdi
    rcx = v5357;

    // 0x1404bb34e: shr rcx, 0x3c
    rcx = t104;

    // 0x1404bb352: mov rdx, rdi
    rdx = v5357;

    // 0x1404bb355: shr rdx, 0x20
    rdx = t105;

    // 0x1404bb359: shr rdx, cl
    rdx = t106;

    // 0x1404bb366: mov r9, r10
    r9 = v5346;

    // 0x1404bb369: xor r9, r8
    r9 = t107;

    // 0x1404bb36c: imul r9, r8
    r9 = t108;

    // 0x1404bb370: mov rcx, r9
    rcx = v5397;

    // 0x1404bb373: shr rcx, 0x3c
    rcx = t109;

    // 0x1404bb377: mov rax, r9
    rax = v5397;

    // 0x1404bb37a: shr rax, 0x20
    rax = t110;

    // 0x1404bb37e: shr rax, cl
    rax = t111;

    // 0x1404bb381: xor rdx, rdi
    rdx = t112;

    // 0x1404bb384: imul rdx, rsi
    rdx = t113;

    // 0x1404bb388: xor rax, r9
    rax = t114;

    // 0x1404bb38b: imul rax, r8
    rax = t115;

    // 0x1404bb38f: xor rdx, rax
    rdx = t116;

    // 0x1404bb39c: xor rsi, rdx
    rsi = t117;

    // 0x1404bb3a9: mov rdi, r10
    rdi = v5346;

    // 0x1404bb3ac: xor rdi, rdx
    rdi = t118;

    // 0x1404bb3af: imul rdi, rdx
    rdi = t119;

    // 0x1404bb3b3: mov rcx, rdi
    rcx = v5475;

    // 0x1404bb3b6: shr rcx, 0x3c
    rcx = t120;

    // 0x1404bb3ba: mov r8, rdi
    r8 = v5475;

    // 0x1404bb3bd: shr r8, 0x20
    r8 = t121;

    // 0x1404bb3c1: shr r8, cl
    r8 = t122;

    // 0x1404bb3c4: xor r8, rdi
    r8 = t123;

    // 0x1404bb3c7: imul r8, rdx
    r8 = t124;

    // 0x1404bb3cb: xor r8, rax
    r8 = t125;

    // 0x1404bb3d8: xor rdx, r8
    rdx = t126;

    // 0x1404bb3db: or rdx, rsi
    rdx = t127;

    // 0x1404bb3e8: mov r8, r10
    r8 = v5346;

    // 0x1404bb3eb: xor r8, rsi
    r8 = t128;

    // 0x1404bb3ee: imul r8, rsi
    r8 = t129;

    // 0x1404bb3f2: mov rcx, r8
    rcx = v5549;

    // 0x1404bb3f5: shr rcx, 0x3c
    rcx = t130;

    // 0x1404bb3f9: mov rdi, r8
    rdi = v5549;

    // 0x1404bb3fc: shr rdi, 0x20
    rdi = t131;

    // 0x1404bb400: shr rdi, cl
    rdi = t132;

    // 0x1404bb403: xor rdi, r8
    rdi = t133;

    // 0x1404bb406: imul rdi, rsi
    rdi = t134;

    // 0x1404bb40a: xor rdi, rax
    rdi = t135;

    // 0x1404bb417: xor rax, rdi
    rax = t136;

    // 0x1404bb41a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3734;

    // 0x1404bb41e: and cl, bl
    rcx = t137;

    // 0x1404bb431: sub r10, r15
    r10 = v5627;

    // 0x1404bb43a: or rax, rdx
    rax = t138;

    // 0x1404bb442: sete al
    rax = t139;

    // 0x1404bb445: setne cl
    rcx = t140;

    // 0x1404bb44e: or eax, dword ptr [rbp - 0x10]
    rax = t141;

    // 0x1404bb451: mov rsi, rax
    rsi = v5669;

    // 0x1404bb45e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2987;

    // 0x1404bb462: xor rdx, rax
    rdx = t142;

    // 0x1404bb465: imul rdx, rax
    rdx = t143;

    // 0x1404bb469: mov rcx, rdx
    rcx = v5689;

    // 0x1404bb46c: shr rcx, 0x3c
    rcx = t144;

    // 0x1404bb470: mov rdi, rdx
    rdi = v5689;

    // 0x1404bb473: shr rdi, 0x20
    rdi = t145;

    // 0x1404bb477: shr rdi, cl
    rdi = t146;

    // 0x1404bb480: xor rdi, rdx
    rdi = t147;

    // 0x1404bb483: imul rdi, rax
    rdi = t148;

    // 0x1404bb487: xor rdi, qword ptr [rbp - 0x30]
    rdi = t149;

    // 0x1404bb492: mov rax, rdi
    rax = v5747;

    // 0x1404bb495: sub rax, r15
    rax = v5765;

    // 0x1404bb498: sub rax, r10
    rax = v5767;

    // 0x1404bb4a5: mov r8, r13
    r8 = v4105;

    // 0x1404bb4a8: xor r8, rdi
    r8 = v5783;

    // 0x1404bb4af: mov rcx, r8
    rcx = v5794;

    // 0x1404bb4b6: mov rdx, r8
    rdx = v5794;

    // 0x1404bb4ca: add r9, rax
    r9 = t150;

    // 0x1404bb4de: mov rsi, r11
    rsi = v4843;

    // 0x1404bb4ec: add rcx, r15
    rcx = v5342;

    // 0x1404bb4fd: sub rdi, rcx
    rdi = v5898;

    // 0x1404bb50b: sub rdx, r15
    rdx = v5844;

    // 0x1404bb50e: sub rdx, r10
    rdx = v5925;

    // 0x1404bb511: sub rdx, r9
    rdx = v5933;

    // 0x1404bb514: sub rdx, rdi
    rdx = v5941;

    // 0x1404bb52e: mov r11, r13
    r11 = v4105;

    // 0x1404bb531: xor r11, rdx
    r11 = v5967;

    // 0x1404bb538: mov rcx, r11
    rcx = v5978;

    // 0x1404bb53f: mov rax, r11
    rax = v5978;

    // 0x1404bb556: mov rbx, r13
    rbx = v4105;

    // 0x1404bb559: xor rbx, r11
    rbx = v6014;

    // 0x1404bb560: mov rcx, rbx
    rcx = v6025;

    // 0x1404bb567: mov r15, rbx
    r15 = v6025;

    // 0x1404bb581: mov rcx, qword ptr [rbp - 8]
    rcx = v4493;

    // 0x1404bb5af: mov r15, r13
    r15 = v4105;

    // 0x1404bb5b2: xor r15, r11
    r15 = v6128;

    // 0x1404bb5b9: mov rcx, r15
    rcx = v6139;

    // 0x1404bb5c0: mov r12, r15
    r12 = v6139;

    // 0x1404bb5f5: mov r12, r13
    r12 = v4105;

    // 0x1404bb5f8: mov rsi, r13
    rsi = v4105;

    // 0x1404bb602: xor r12, r15
    r12 = v6212;

    // 0x1404bb609: mov rcx, r12
    rcx = v6236;

    // 0x1404bb610: mov r13, r12
    r13 = v6236;

    // 0x1404bb63b: mov r14, qword ptr [rbp - 0x58]
    r14 = v4579;

    // 0x1404bb652: mov r15, rcx
    r15 = v6314;

    // 0x1404bb65f: xor rsi, r11
    rsi = v6323;

    // 0x1404bb666: mov rcx, rsi
    rcx = v6332;

    // 0x1404bb66d: mov r12, rsi
    r12 = v6332;

    // 0x1404bb688: mov rax, r12
    rax = v6379;

    // 0x1404bb68b: sub rax, qword ptr [rbp - 0x70]
    rax = v6397;

    // 0x1404bb68f: sub rax, r10
    rax = v6399;

    // 0x1404bb692: sub rax, r9
    rax = v6407;

    // 0x1404bb695: sub rax, rdi
    rax = v6415;

    // 0x1404bb698: sub rax, r8
    rax = v6423;

    // 0x1404bb6a8: mov rax, qword ptr [rbp - 0x20]
    rax = v5879;

    // 0x1404bb6ac: add rax, qword ptr [rbp - 0xd8]
    rax = v3808;

    // 0x1404bb6b3: add rax, rdi
    rax = v6451;

    // 0x1404bb6b6: add rax, r8
    rax = v6459;

    // 0x1404bb6b9: mov rsi, rax
    rsi = v6467;

    // 0x1404bb6c0: mov r10, r15
    r10 = v6361;

    // 0x1404bb6c3: mov r15, qword ptr [rbp - 0x80]
    r15 = v2818;

    // 0x1404bb6d0: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4034;

    // 0x1404bb6d7: mov rax, rdi
    rax = v6502;

    // 0x1404bb6dd: add rsi, rdx
    rsi = v6475;

    // 0x1404bb6e4: mov r9, qword ptr [rbp - 0x88]
    r9 = v3821;

    // 0x1404bb6eb: sub r9, rax
    r9 = v6532;

    // 0x1404bb6ee: mov rsi, r9
    rsi = v6534;

    // 0x1404bb6f1: mov r11, qword ptr [rbp - 0x18]
    r11 = v5278;

    // 0x1404bb702: mov rdx, rdi
    rdx = v6502;

    // 0x1404bb708: add rax, rsi
    rax = v6546;

    // 0x1404bb70b: sub rdx, rax
    rdx = v6569;

    // 0x1404bb70e: mov r14, qword ptr [rbp - 0x38]
    r14 = v5302;

    // 0x1404bb716: add rsi, rdx
    rsi = v6594;

    // 0x1404bb719: sub r9, rsi
    r9 = v6534;

    // 0x1404bb729: mov r13, r15
    r13 = v6483;

    // 0x1404bb72c: mov r15, qword ptr [rbp - 0x28]
    r15 = v2792;

    // 0x1404bb730: mov rsi, r15
    rsi = v6625;

    // 0x1404bb733: sub rsi, rax
    rsi = v6627;

    // 0x1404bb739: add rax, rdx
    rax = v6594;

    // 0x1404bb73c: sub rsi, rdx
    rsi = v6637;

    // 0x1404bb73f: mov r8, qword ptr [rbp - 0x40]
    r8 = v5718;

    // 0x1404bb743: mov r12, qword ptr [rbp - 0x50]
    r12 = v5614;

    // 0x1404bb747: or r8, r12
    r8 = v6663;

    // 0x1404bb751: or r8, qword ptr [rbp - 0x10]
    r8 = v5908;

    // 0x1404bb755: mov rcx, r8
    rcx = v6683;

    // 0x1404bb763: sub rsi, rcx
    rsi = v6653;

    // 0x1404bb773: add rax, rcx
    rax = v6703;

    // 0x1404bb776: mov rdx, r9
    rdx = v6606;

    // 0x1404bb779: sub rdx, rcx
    rdx = v6733;

    // 0x1404bb77c: mov r9, qword ptr [rbp - 8]
    r9 = v6080;

    // 0x1404bb784: add rax, rdi
    rax = v6745;

    // 0x1404bb787: sub rdx, rdi
    rdx = v6735;

    // 0x1404bb792: add rdx, rax
    rdx = v6749;

    // 0x1404bb79c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3834;

    // 0x1404bb7a3: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3912;

    // 0x1404bb7aa: sub rsi, rdi
    rsi = t151;

    // 0x1404bb7ba: or r8, rcx
    r8 = v6820;

    // 0x1404bb7c1: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6297;

    // 0x1404bb7c5: sub rcx, rdi
    rcx = t152;

    // 0x1404bb7c8: sub rcx, r8
    rcx = v6851;

    // 0x1404bb7cb: sub rsi, r8
    rsi = v6803;

    // 0x1404bb7ce: lea rax, [r8 + rdi]
    rax = v6801;

    // 0x1404bb7d6: add rax, rcx
    rax = v6875;

    // 0x1404bb7d9: sub rsi, rcx
    rsi = v6867;

    // 0x1404bb7e0: add rsi, rax
    rsi = v6881;

    // 0x1404bb807: mov r9, qword ptr [rbp - 0x108]
    r9 = v3847;

    // 0x1404bb80e: sub r9, rdi
    r9 = v6941;

    // 0x1404bb811: mov rbx, r11
    rbx = v6544;

    // 0x1404bb818: add rdi, rbx
    rdi = v6953;

    // 0x1404bb81b: mov rax, r15
    rax = v6625;

    // 0x1404bb81e: sub rax, rdi
    rax = v6965;

    // 0x1404bb836: add rdi, r8
    rdi = v6983;

    // 0x1404bb839: sub rax, rdi
    rax = v6989;

    // 0x1404bb853: mov r14, qword ptr [rbp - 0x60]
    r14 = v2987;

    // 0x1404bb857: mov rsi, r14
    rsi = v7021;

    // 0x1404bb85a: xor rsi, rax
    rsi = t153;

    // 0x1404bb85d: imul rsi, rax
    rsi = t154;

    // 0x1404bb861: mov rcx, rsi
    rcx = v7032;

    // 0x1404bb864: shr rcx, 0x3c
    rcx = t155;

    // 0x1404bb868: mov r10, rsi
    r10 = v7032;

    // 0x1404bb86b: shr r10, 0x20
    r10 = t156;

    // 0x1404bb86f: shr r10, cl
    r10 = t157;

    // 0x1404bb872: xor r10, rsi
    r10 = t158;

    // 0x1404bb87f: xor r14, rsi
    r14 = t159;

    // 0x1404bb882: imul r14, rsi
    r14 = t160;

    // 0x1404bb886: mov rcx, r14
    rcx = v7077;

    // 0x1404bb889: shr rcx, 0x3c
    rcx = t161;

    // 0x1404bb88d: mov r11, r14
    r11 = v7077;

    // 0x1404bb890: shr r11, 0x20
    r11 = t162;

    // 0x1404bb894: shr r11, cl
    r11 = t163;

    // 0x1404bb897: imul r10, rax
    r10 = t164;

    // 0x1404bb89b: xor r11, r14
    r11 = t165;

    // 0x1404bb89e: imul r11, rsi
    r11 = t166;

    // 0x1404bb8a2: xor r11, r10
    r11 = t167;

    // 0x1404bb8af: xor rax, r11
    rax = t168;

    // 0x1404bb8b2: add rax, r15
    rax = t169;

    // 0x1404bb8bf: imul rcx, rax
    rcx = t170;

    // 0x1404bb8c7: sub rcx, rdi
    rcx = v7147;

    // 0x1404bb8ca: sub rcx, rdx
    rcx = v7155;

    // 0x1404bb8d7: add rax, rcx
    rax = t171;

    // 0x1404bb8da: add r8, rbx
    r8 = v6953;

    // 0x1404bb8dd: mov rcx, r9
    rcx = v6943;

    // 0x1404bb8e0: sub rcx, r8
    rcx = v7189;

    // 0x1404bb8e8: mov r13, qword ptr [rbp - 0x30]
    r13 = v6481;

    // 0x1404bb8ec: or r13, qword ptr [rbp - 8]
    r13 = v6080;

    // 0x1404bb8f0: mov rsi, r13
    rsi = v7205;

    // 0x1404bb8f3: or rsi, qword ptr [rbp - 0x10]
    rsi = v5908;

    // 0x1404bb8f7: sub rcx, rdx
    rcx = v7191;

    // 0x1404bb8fa: sub rcx, rax
    rcx = v7221;

    // 0x1404bb901: add rdx, rdi
    rdx = v6993;

    // 0x1404bb904: add rdx, rax
    rdx = v7199;

    // 0x1404bb907: add rdx, rcx
    rdx = v7237;

    // 0x1404bb90e: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4034;

    // 0x1404bb915: mov rax, rbx
    rax = v7276;

    // 0x1404bb918: mov r12, qword ptr [rbp - 0x110]
    r12 = v3860;

    // 0x1404bb91f: or rax, r12
    rax = v7280;

    // 0x1404bb922: lea rdi, [rbx + r12]
    rdi = v7280;

    // 0x1404bb926: mov r8, rdi
    r8 = v7289;

    // 0x1404bb929: sub r8, rax
    r8 = t172;

    // 0x1404bb936: mov rsi, rbx
    rsi = v7276;

    // 0x1404bb93c: mov r11, rdi
    r11 = v7289;

    // 0x1404bb93f: and r11, rcx
    r11 = t173;

    // 0x1404bb942: mov r10, rbx
    r10 = v7276;

    // 0x1404bb945: mov rax, rbx
    rax = v7276;

    // 0x1404bb94c: mov rbx, r12
    rbx = v7280;

    // 0x1404bb94f: shr rbx, 0x2a
    rbx = t174;

    // 0x1404bb956: or r14d, ebx
    r14 = t175;

    // 0x1404bb95c: adc r10d, ebx
    r10 = t176;

    // 0x1404bb95f: and rcx, r8
    rcx = t177;

    // 0x1404bb965: sbb r10d, r14d
    r10 = t178;

    // 0x1404bb968: shl r10, 0x2a
    r10 = t179;

    // 0x1404bb96c: or r10, rcx
    r10 = t180;

    // 0x1404bb96f: mov r14, qword ptr [rbp - 0x98]
    r14 = v3886;

    // 0x1404bb976: sub r14, r10
    r14 = t181;

    // 0x1404bb979: mov rbx, r14
    rbx = v7408;

    // 0x1404bb98b: mov rsi, r12
    rsi = v7280;

    // 0x1404bb98e: and rsi, rcx
    rsi = t182;

    // 0x1404bb991: and rdi, rcx
    rdi = t183;

    // 0x1404bb994: shr r12, 0x26
    r12 = t184;

    // 0x1404bb99f: or r11d, r12d
    r11 = t185;

    // 0x1404bb9a5: adc eax, r12d
    rax = t186;

    // 0x1404bb9a8: and r8, rcx
    r8 = t187;

    // 0x1404bb9ae: sbb eax, r11d
    rax = t188;

    // 0x1404bb9b1: shl rax, 0x26
    rax = t189;

    // 0x1404bb9b5: lea r11, [rbx + r10]
    r11 = v7399;

    // 0x1404bb9b9: sub r8, r11
    r8 = t190;

    // 0x1404bb9bc: add r8, rax
    r8 = t191;

    // 0x1404bb9bf: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5302;

    // 0x1404bb9c7: sub r14, rbx
    r14 = v7408;

    // 0x1404bb9ca: sub r14, r8
    r14 = v7536;

    // 0x1404bb9d7: mov r12, qword ptr [rbp - 0x80]
    r12 = v2818;

    // 0x1404bb9ee: mov rsi, rdi
    rsi = v7573;

    // 0x1404bb9f1: sub rsi, r10
    rsi = t192;

    // 0x1404bb9f4: sub rsi, rbx
    rsi = v7583;

    // 0x1404bb9f7: add r11, r8
    r11 = v7512;

    // 0x1404bb9fa: sub rsi, r8
    rsi = v7591;

    // 0x1404bb9fd: mov r8, r14
    r8 = v7544;

    // 0x1404bba00: mov r9, qword ptr [rbp - 0xe8]
    r9 = v6683;

    // 0x1404bba0b: add r11, r8
    r11 = v7599;

    // 0x1404bba0e: sub rsi, r8
    rsi = v7607;

    // 0x1404bba11: sub r14, r8
    r14 = v7544;

    // 0x1404bba14: mov r15, qword ptr [rbp - 8]
    r15 = v6080;

    // 0x1404bba1c: add r11, rsi
    r11 = v7623;

    // 0x1404bba1f: mov rax, r14
    rax = v7639;

    // 0x1404bba22: sub rax, rsi
    rax = v7661;

    // 0x1404bba25: mov r14, qword ptr [rbp - 0x30]
    r14 = v6481;

    // 0x1404bba2d: add rax, r11
    rax = v7653;

    // 0x1404bba37: mov r11, qword ptr [rbp - 0x10]
    r11 = v5908;

    // 0x1404bba4f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3899;

    // 0x1404bba5a: mov r10, qword ptr [rbp - 0x140]
    r10 = v3301;

    // 0x1404bba61: or r10, qword ptr [rbp - 0x148]
    r10 = t193;

    // 0x1404bba68: setne r8b
    r8 = t194;

    // 0x1404bba6c: and r8d, dword ptr [rbp - 0xa4]
    r8 = t195;

    // 0x1404bba77: or r8, r10
    r8 = t196;

    // 0x1404bba7a: mov rbx, r8
    rbx = v7745;

    // 0x1404bba8f: add r10, rsi
    r10 = v7713;

    // 0x1404bbaa4: add rbx, rsi
    rbx = v7774;

    // 0x1404bbaab: add rbx, r10
    rbx = v7764;

    // 0x1404bbab2: mov rax, rcx
    rax = v7530;

    // 0x1404bbab5: or rax, qword ptr [rbp - 0x18]
    rax = v5278;

    // 0x1404bbab9: or rax, r9
    rax = v7617;

    // 0x1404bbabc: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3342;

    // 0x1404bbac3: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3940;

    // 0x1404bbaca: sub rcx, rdx
    rcx = v7829;

    // 0x1404bbad1: sub rdi, rdx
    rdi = v7573;

    // 0x1404bbad4: add rdx, rax
    rdx = v7841;

    // 0x1404bbad7: sub rdi, rax
    rdi = v7845;

    // 0x1404bbada: sub rcx, rax
    rcx = v7833;

    // 0x1404bbae1: add rdx, rdi
    rdx = v7877;

    // 0x1404bbae4: sub rcx, rdi
    rcx = v7869;

    // 0x1404bbaeb: add rcx, rdx
    rcx = v7881;

    // 0x1404bbaf5: or r8, r13
    r8 = v7745;

    // 0x1404bbb02: imul rax, r8
    rax = t197;

    // 0x1404bbb10: add rcx, rax
    rcx = t198;

    // 0x1404bbb13: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t199;

    // 0x1404bbb1f: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6665;

    // 0x1404bbb26: or rdx, qword ptr [rbp - 0x70]
    rdx = v6820;

    // 0x1404bbb2a: mov rax, qword ptr [rbp - 0x138]
    rax = v3925;

    // 0x1404bbb31: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6297;

    // 0x1404bbb35: sub rax, rcx
    rax = v7967;

    // 0x1404bbb3c: add rcx, rdx
    rcx = v7979;

    // 0x1404bbb3f: sub rax, rdx
    rax = v7971;

    // 0x1404bbb4c: add r14, rax
    r14 = t200;

    // 0x1404bbb53: add r14, rcx
    r14 = v7983;

    // 0x1404bbb7a: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4105;

    // 0x1404bbb81: mov rsi, r10
    rsi = v8042;

    // 0x1404bbb84: xor rsi, rax
    rsi = v8040;

    // 0x1404bbb8b: mov rcx, rsi
    rcx = v8053;

    // 0x1404bbb92: mov rdx, rsi
    rdx = v8053;

    // 0x1404bbb99: shr rdx, cl
    rdx = v8068;

    // 0x1404bbbab: xor r10, rdi
    r10 = v8086;

    // 0x1404bbbb2: mov rcx, r10
    rcx = v8095;

    // 0x1404bbbb9: mov r9, r10
    r9 = v8095;

    // 0x1404bbbee: add r8, qword ptr [rbp - 0xc8]
    r8 = t201;

    // 0x1404bbbfe: lea esi, [r8 + rax]
    rsi = t202;

    // 0x1404bbc02: and esi, ecx
    rsi = t203;

    // 0x1404bbc04: lea ebx, [rax + r8]
    rbx = t204;

    // 0x1404bbc08: add ebx, 0x3fffff60
    rbx = t205;

    // 0x1404bbc0e: and ebx, ecx
    rbx = t206;

    // 0x1404bbc10: mov rdx, r8
    rdx = v8172;

    // 0x1404bbc13: shr rdx, 0x1e
    rdx = t207;

    // 0x1404bbc17: mov r9, rax
    r9 = v8164;

    // 0x1404bbc29: seta r10b
    r10 = t208;

    // 0x1404bbc2d: add edx, r10d
    rdx = t209;

    // 0x1404bbc30: add r9d, edx
    r9 = t209;

    // 0x1404bbc33: mov edi, r9d
    rdi = t209;

    // 0x1404bbc36: and edi, ecx
    rdi = t210;

    // 0x1404bbc3d: seta r13b
    r13 = t211;

    // 0x1404bbc4b: mov r12, qword ptr [rbp - 0x128]
    r12 = v4775;

    // 0x1404bbc52: mov r15, qword ptr [rbp - 0x120]
    r15 = v4903;

    // 0x1404bbc5d: add r9d, r13d
    r9 = t212;

    // 0x1404bbc60: add r9d, ecx
    r9 = t213;

    // 0x1404bbc63: and ecx, r9d
    rcx = t214;

    // 0x1404bbc66: shl r9, 0x1e
    r9 = t215;

    // 0x1404bbc6a: or rbx, r9
    rbx = t216;

    // 0x1404bbc6d: shr r8, 0x3c
    r8 = t217;

    // 0x1404bbc78: seta sil
    rsi = t218;

    // 0x1404bbc82: sete dl
    rdx = t219;

    // 0x1404bbc85: and r10b, dl
    r10 = t220;

    // 0x1404bbc88: or r10b, sil
    r10 = t221;

    // 0x1404bbc97: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6513;

    // 0x1404bbca7: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x1404bbcb2: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6780;

    // 0x1404bbcbe: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6901;

    // 0x1404bbcca: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7257;

    // 0x1404bbcd3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7677;

    // 0x1404bbce2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7794;

    // 0x1404bbcee: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7901;

    // 0x1404bbcfd: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7943;

    // 0x1404bbd09: seta sil
    rsi = t222;

    // 0x1404bbd0d: add al, r8b
    rax = t223;

    // 0x1404bbd10: add al, r10b
    rax = t224;

    // 0x1404bbd13: or r13b, sil
    r13 = t225;

    // 0x1404bbd16: add al, r13b
    rax = t226;

    // 0x1404bbd23: and rsi, rbx
    rsi = t227;

    // 0x1404bbd26: dec al
    rax = t228;

    // 0x1404bbd28: movzx eax, al
    rax = t229;

    // 0x1404bbd2b: shl rax, 0x3c
    rax = t230;

    // 0x1404bbd2f: sub rsi, r14
    rsi = v8578;

    // 0x1404bbd32: add rsi, rax
    rsi = t231;

    // 0x1404bbd35: mov rcx, qword ptr [rbp - 8]
    rcx = v6080;

    // 0x1404bbd3d: mov rax, qword ptr [rbp - 0xc8]
    rax = v4070;

    // 0x1404bbd44: sub rax, r14
    rax = v8625;

    // 0x1404bbd47: add r14, rsi
    r14 = v8621;

    // 0x1404bbd4a: sub rax, rsi
    rax = v8627;

    // 0x1404bbd4d: mov r13, qword ptr [rbp - 0x30]
    r13 = v6481;

    // 0x1404bbd55: add rax, r14
    rax = v8635;

    // 0x1404bbd60: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3808;

    // 0x1404bbd67: mov r9, qword ptr [rbp - 0x118]
    r9 = v5162;

    // 0x1404bbd7f: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5614;

    // 0x1404bbd87: add r9, rax
    r9 = v8678;

    // 0x1404bbd8a: mov r8, qword ptr [rbp - 0x100]
    r8 = v5747;

    // 0x1404bbd91: sub r8, r9
    r8 = t232;

    // 0x1404bbd9e: add rdi, r8
    rdi = t233;

    // 0x1404bbda1: mov r14, qword ptr [rbp - 0x40]
    r14 = v5718;

    // 0x1404bbda9: lea r8, [r9 + rdi]
    r8 = v8698;

    // 0x1404bbdad: mov r11, r9
    r11 = v8698;

    // 0x1404bbdbd: mov r8, qword ptr [rbp - 0x78]
    r8 = v6379;

    // 0x1404bbdc4: mov r11, qword ptr [rbp - 0x10]
    r11 = v5908;

    // 0x1404bbdcc: sub r8, rdi
    r8 = v8748;

    // 0x1404bbdcf: sub r8, r9
    r8 = v8762;

    // 0x1404bbdd2: mov r15, r8
    r15 = v8770;

    // 0x1404bbde2: add rax, rsi
    rax = v8680;

    // 0x1404bbde5: add rax, rdi
    rax = v8790;

    // 0x1404bbde8: add rax, r9
    rax = v8798;

    // 0x1404bbdfc: add rsi, r8
    rsi = v8816;

    // 0x1404bbe26: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5278;

    // 0x1404bbe46: add rsi, rdi
    rsi = v8882;

    // 0x1404bbe4e: sub rdi, rsi
    rdi = v8878;

    // 0x1404bbe5b: add r8, rdi
    r8 = v8904;

    // 0x1404bbe62: sub rdi, r8
    rdi = v8896;

    // 0x1404bbe6f: add r9, rdi
    r9 = v8926;

    // 0x1404bbe76: sub rdi, r9
    rdi = v8918;

    // 0x1404bbe79: add rdx, rdi
    rdx = v8422;

    // 0x1404bbe80: sub rdi, rdx
    rdi = v8940;

    // 0x1404bbe8d: add r10, rdi
    r10 = v8968;

    // 0x1404bbe94: sub rdi, r10
    rdi = v8960;

    // 0x1404bbea1: add r11, rdi
    r11 = v8990;

    // 0x1404bbea8: add rax, qword ptr [rbp - 0xc0]
    rax = v2805;

    // 0x1404bbeaf: add rax, rsi
    rax = v9004;

    // 0x1404bbeb2: add rax, r8
    rax = v9012;

    // 0x1404bbeb5: add rax, r9
    rax = v9020;

    // 0x1404bbeb8: add rax, rdx
    rax = v9028;

    // 0x1404bbebb: add rax, r10
    rax = v9036;

    // 0x1404bbebe: add rax, r11
    rax = v9044;

    // 0x1404bbed9: pop rbp
    rbp = v2057;

    // 0x1403bd036: mov rsp, r12
    rsp = v8439;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8452;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8465;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8478;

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
    r9 = v8491;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8504;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8517;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8530;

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
    rdx = v8657;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9110;

    // 0x14014ff7b: mov rax, rcx
    rax = v9104;

    // 0x14014ff88: mov r10, rsi
    r10 = v9238;

    // 0x14014ff8b: imul r10, r8
    r10 = t234;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9246;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t235;

    // 0x14014ff96: mov rcx, r10
    rcx = v9246;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t236;

    // 0x14014ff9d: shr rbx, cl
    rbx = t237;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9160;

    // 0x14014ffa3: xor rbx, r10
    rbx = t238;

    // 0x14014ffa6: imul rbx, r8
    rbx = t239;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t240;

    // 0x14014ffb1: or rax, r9
    rax = v9134;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t241;

    // 0x14014ffc9: neg rcx
    rcx = t242;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t243;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t244;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t245;

    // 0x14014fff8: imul rdx, rbx
    rdx = t246;

    // 0x140150003: sub r9, rdx
    r9 = t247;

    // 0x140150006: mov rdx, rax
    rdx = v9302;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t248;
    *(uint8_t*)0x7fff001fee4e = t249;
    *(uint8_t*)0x7fff001fee4d = t250;
    *(uint8_t*)0x7fff001fee4c = t251;
    *(uint8_t*)0x7fff001fee4b = t252;
    *(uint8_t*)0x7fff001fee4a = t253;
    *(uint8_t*)0x7fff001fee49 = t254;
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
    *(uint8_t*)0x7fff001fee77 = t255;
    *(uint8_t*)0x7fff001fee76 = t256;
    *(uint8_t*)0x7fff001fee75 = t257;
    *(uint8_t*)0x7fff001fee74 = t258;
    *(uint8_t*)0x7fff001fee73 = t259;
    *(uint8_t*)0x7fff001fee72 = t260;
    *(uint8_t*)0x7fff001fee71 = t261;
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
    *(uint8_t*)0x7fff001fee97 = t262;
    *(uint8_t*)0x7fff001fee96 = t263;
    *(uint8_t*)0x7fff001fee95 = t264;
    *(uint8_t*)0x7fff001fee94 = t265;
    *(uint8_t*)0x7fff001fee93 = t266;
    *(uint8_t*)0x7fff001fee92 = t267;
    *(uint8_t*)0x7fff001fee91 = t268;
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
    *(uint8_t*)0x7fff001feecf = t269;
    *(uint8_t*)0x7fff001feece = t270;
    *(uint8_t*)0x7fff001feecd = t271;
    *(uint8_t*)0x7fff001feecc = t272;
    *(uint8_t*)0x7fff001feecb = t273;
    *(uint8_t*)0x7fff001feeca = t274;
    *(uint8_t*)0x7fff001feec9 = t275;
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
    *(uint8_t*)0x7fff001fee27 = t276;
    *(uint8_t*)0x7fff001fee26 = t277;
    *(uint8_t*)0x7fff001fee25 = t278;
    *(uint8_t*)0x7fff001fee24 = t279;
    *(uint8_t*)0x7fff001fee23 = t280;
    *(uint8_t*)0x7fff001fee22 = t281;
    *(uint8_t*)0x7fff001fee21 = t282;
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
    *(uint8_t*)0x7fff001fef2f = t283;
    *(uint8_t*)0x7fff001fef2e = t284;
    *(uint8_t*)0x7fff001fef2d = t285;
    *(uint8_t*)0x7fff001fef2c = t286;
    *(uint8_t*)0x7fff001fef2b = t287;
    *(uint8_t*)0x7fff001fef2a = t288;
    *(uint8_t*)0x7fff001fef29 = t289;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t290;
    *(uint8_t*)0x7fff001fef3e = t291;
    *(uint8_t*)0x7fff001fef3d = t292;
    *(uint8_t*)0x7fff001fef3c = t293;
    *(uint8_t*)0x7fff001fef3b = t294;
    *(uint8_t*)0x7fff001fef3a = t295;
    *(uint8_t*)0x7fff001fef39 = t296;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t297;
    *(uint8_t*)0x7fff001fef46 = t298;
    *(uint8_t*)0x7fff001fef45 = t299;
    *(uint8_t*)0x7fff001fef44 = t300;
    *(uint8_t*)0x7fff001fef43 = t301;
    *(uint8_t*)0x7fff001fef42 = t302;
    *(uint8_t*)0x7fff001fef41 = t303;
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
    *(uint8_t*)0x7fff001fef67 = t304;
    *(uint8_t*)0x7fff001fef66 = t305;
    *(uint8_t*)0x7fff001fef65 = t306;
    *(uint8_t*)0x7fff001fef64 = t307;
    *(uint8_t*)0x7fff001fef63 = t308;
    *(uint8_t*)0x7fff001fef62 = t309;
    *(uint8_t*)0x7fff001fef61 = t310;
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
    *(uint8_t*)0x7fff001fef97 = t311;
    *(uint8_t*)0x7fff001fef96 = t312;
    *(uint8_t*)0x7fff001fef95 = t313;
    *(uint8_t*)0x7fff001fef94 = t314;
    *(uint8_t*)0x7fff001fef93 = t315;
    *(uint8_t*)0x7fff001fef92 = t316;
    *(uint8_t*)0x7fff001fef91 = t317;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t318;
    *(uint8_t*)0x7fff001fef9e = t319;
    *(uint8_t*)0x7fff001fef9d = t320;
    *(uint8_t*)0x7fff001fef9c = t321;
    *(uint8_t*)0x7fff001fef9b = t322;
    *(uint8_t*)0x7fff001fef9a = t323;
    *(uint8_t*)0x7fff001fef99 = t324;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t325;
    *(uint8_t*)0x7fff001fefb6 = t326;
    *(uint8_t*)0x7fff001fefb5 = t327;
    *(uint8_t*)0x7fff001fefb4 = t328;
    *(uint8_t*)0x7fff001fefb3 = t329;
    *(uint8_t*)0x7fff001fefb2 = t330;
    *(uint8_t*)0x7fff001fefb1 = t331;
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

    // 0x14043b41f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14014ed48: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14014ed59: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1404baa8b: push rbp
    *(uint8_t*)0x7fff001fee37 = t304;
    *(uint8_t*)0x7fff001fee36 = t305;
    *(uint8_t*)0x7fff001fee35 = t306;
    *(uint8_t*)0x7fff001fee34 = t307;
    *(uint8_t*)0x7fff001fee33 = t308;
    *(uint8_t*)0x7fff001fee32 = t309;
    *(uint8_t*)0x7fff001fee31 = t310;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404baa9e: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x1404baaaa: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x1404baad0: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfd5ac1df7ca49ca3;

    // 0x1404baae3: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfd5ac1df7ca49ca4;

    // 0x1404baaea: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2860;

    // 0x1404bab29: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2932;

    // 0x1404bab3d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2961;

    // 0x1404bab41: movzx ecx, byte ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t332;

    // 0x1404babb8: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t333;
    *(uint8_t*)0x7fff001fedd6 = t334;
    *(uint8_t*)0x7fff001fedd5 = t335;
    *(uint8_t*)0x7fff001fedd4 = t336;
    *(uint8_t*)0x7fff001fedd3 = t337;
    *(uint8_t*)0x7fff001fedd2 = t338;
    *(uint8_t*)0x7fff001fedd1 = t339;
    *(uint64_t*)0x7fff001fedd0 = v2987;

    // 0x1404babeb: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t340;
    *(uint8_t*)0x7fff001fee06 = t341;
    *(uint8_t*)0x7fff001fee05 = t342;
    *(uint8_t*)0x7fff001fee04 = t343;
    *(uint8_t*)0x7fff001fee03 = t344;
    *(uint8_t*)0x7fff001fee02 = t345;
    *(uint8_t*)0x7fff001fee01 = t346;
    *(uint64_t*)0x7fff001fee00 = v3074;

    // 0x1404bac09: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x17;
    *(uint8_t*)0x7fff001fedb6 = 0x75;
    *(uint8_t*)0x7fff001fedb5 = 0x29;
    *(uint8_t*)0x7fff001fedb4 = 0x7;
    *(uint8_t*)0x7fff001fedb3 = 0xed;
    *(uint8_t*)0x7fff001fedb2 = 0x49;
    *(uint8_t*)0x7fff001fedb1 = 0x9;
    *(uint64_t*)0x7fff001fedb0 = v2818;

    // 0x1404bac12: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t347;
    *(uint8_t*)0x7fff001fecee = t348;
    *(uint8_t*)0x7fff001feced = t349;
    *(uint8_t*)0x7fff001fecec = t350;
    *(uint8_t*)0x7fff001feceb = t351;
    *(uint8_t*)0x7fff001fecea = t352;
    *(uint8_t*)0x7fff001fece9 = t353;
    *(uint64_t*)0x7fff001fece8 = v3221;

    // 0x1404bac58: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t354;
    *(uint8_t*)0x7fff001fecf6 = t355;
    *(uint8_t*)0x7fff001fecf5 = t356;
    *(uint8_t*)0x7fff001fecf4 = t357;
    *(uint8_t*)0x7fff001fecf3 = t358;
    *(uint8_t*)0x7fff001fecf2 = t359;
    *(uint8_t*)0x7fff001fecf1 = t360;
    *(uint64_t*)0x7fff001fecf0 = v3301;

    // 0x1404bac67: and ecx, eax
    *(bytes<0>*)<sym> = t361;

    // 0x1404bac69: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t362;
    *(uint8_t*)0x7fff001fee26 = t363;
    *(uint8_t*)0x7fff001fee25 = t364;
    *(uint8_t*)0x7fff001fee24 = t365;
    *(uint8_t*)0x7fff001fee23 = t366;
    *(uint8_t*)0x7fff001fee22 = t367;
    *(uint8_t*)0x7fff001fee21 = t368;
    *(uint64_t*)0x7fff001fee20 = v3324;

    // 0x1404bac84: mov ebx, r8d
    *(bytes<0>*)<sym> = t369;

    // 0x1404bac8a: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x1404bac91: mov r12d, r8d
    *(bytes<0>*)<sym> = t369;

    // 0x1404bad12: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t370;
    *(uint8_t*)0x7fff001fed96 = t371;
    *(uint8_t*)0x7fff001fed95 = t372;
    *(uint8_t*)0x7fff001fed94 = t373;
    *(uint8_t*)0x7fff001fed93 = t374;
    *(uint8_t*)0x7fff001fed92 = t375;
    *(uint8_t*)0x7fff001fed91 = t376;
    *(uint64_t*)0x7fff001fed90 = v3342;

    // 0x1404bada9: movzx r12d, r8b
    *(bytes<0>*)<sym> = t377;
    *(bytes<0>*)<sym> = t378;

    // 0x1404badad: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t379;
    *(uint8_t*)0x7fff001fedf6 = t380;
    *(uint8_t*)0x7fff001fedf5 = t381;
    *(uint8_t*)0x7fff001fedf4 = t382;
    *(uint8_t*)0x7fff001fedf3 = t383;
    *(uint8_t*)0x7fff001fedf2 = t384;
    *(uint8_t*)0x7fff001fedf1 = t385;
    *(uint64_t*)0x7fff001fedf0 = v3734;

    // 0x1404badbd: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t386;
    *(uint8_t*)0x7fff001fedfe = t387;
    *(uint8_t*)0x7fff001fedfd = t388;
    *(uint8_t*)0x7fff001fedfc = t389;
    *(uint8_t*)0x7fff001fedfb = t390;
    *(uint8_t*)0x7fff001fedfa = t391;
    *(uint8_t*)0x7fff001fedf9 = t392;
    *(uint64_t*)0x7fff001fedf8 = v3747;

    // 0x1404badd9: cmp r11, rax
    *(bytes<0>*)<sym> = 0xcfdcb1272a76961c;

    // 0x1404badec: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0xdf;
    *(uint8_t*)0x7fff001fed5e = 0x2b;
    *(uint8_t*)0x7fff001fed5d = 0x80;
    *(uint8_t*)0x7fff001fed5c = 0x95;
    *(uint8_t*)0x7fff001fed5b = 0xe5;
    *(uint8_t*)0x7fff001fed5a = 0xbc;
    *(uint8_t*)0x7fff001fed59 = 0x5c;
    *(uint64_t*)0x7fff001fed58 = v3808;

    // 0x1404badf7: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t393;
    *(uint8_t*)0x7fff001fedae = t394;
    *(uint8_t*)0x7fff001fedad = t395;
    *(uint8_t*)0x7fff001fedac = t396;
    *(uint8_t*)0x7fff001fedab = t397;
    *(uint8_t*)0x7fff001fedaa = t398;
    *(uint8_t*)0x7fff001feda9 = t399;
    *(uint64_t*)0x7fff001feda8 = v3821;

    // 0x1404bae02: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t400;
    *(uint8_t*)0x7fff001feda6 = t401;
    *(uint8_t*)0x7fff001feda5 = t402;
    *(uint8_t*)0x7fff001feda4 = t403;
    *(uint8_t*)0x7fff001feda3 = t404;
    *(uint8_t*)0x7fff001feda2 = t405;
    *(uint8_t*)0x7fff001feda1 = t406;
    *(uint64_t*)0x7fff001feda0 = v3834;

    // 0x1404bae0d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v3847;

    // 0x1404bae18: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t407;
    *(uint8_t*)0x7fff001fed26 = t408;
    *(uint8_t*)0x7fff001fed25 = t409;
    *(uint8_t*)0x7fff001fed24 = t410;
    *(uint8_t*)0x7fff001fed23 = t411;
    *(uint8_t*)0x7fff001fed22 = t412;
    *(uint8_t*)0x7fff001fed21 = t413;
    *(uint64_t*)0x7fff001fed20 = v3860;

    // 0x1404bae26: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t414;
    *(uint8_t*)0x7fff001fede6 = t415;
    *(uint8_t*)0x7fff001fede5 = t416;
    *(uint8_t*)0x7fff001fede4 = t417;
    *(uint8_t*)0x7fff001fede3 = t418;
    *(uint8_t*)0x7fff001fede2 = t419;
    *(uint8_t*)0x7fff001fede1 = t420;
    *(uint64_t*)0x7fff001fede0 = v3873;

    // 0x1404bae31: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t421;
    *(uint8_t*)0x7fff001fed9e = t422;
    *(uint8_t*)0x7fff001fed9d = t423;
    *(uint8_t*)0x7fff001fed9c = t424;
    *(uint8_t*)0x7fff001fed9b = t425;
    *(uint8_t*)0x7fff001fed9a = t426;
    *(uint8_t*)0x7fff001fed99 = t427;
    *(uint64_t*)0x7fff001fed98 = v3886;

    // 0x1404bae3f: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3899;

    // 0x1404bae4a: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t428;
    *(uint8_t*)0x7fff001fed7e = t429;
    *(uint8_t*)0x7fff001fed7d = t430;
    *(uint8_t*)0x7fff001fed7c = t431;
    *(uint8_t*)0x7fff001fed7b = t432;
    *(uint8_t*)0x7fff001fed7a = t433;
    *(uint8_t*)0x7fff001fed79 = t434;
    *(uint64_t*)0x7fff001fed78 = v3912;

    // 0x1404bae58: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t435;
    *(uint8_t*)0x7fff001fecfe = t436;
    *(uint8_t*)0x7fff001fecfd = t437;
    *(uint8_t*)0x7fff001fecfc = t438;
    *(uint8_t*)0x7fff001fecfb = t439;
    *(uint8_t*)0x7fff001fecfa = t440;
    *(uint8_t*)0x7fff001fecf9 = t441;
    *(uint64_t*)0x7fff001fecf8 = v3925;

    // 0x1404bae6d: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3940;

    // 0x1404baea1: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3804;

    // 0x1404baeba: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4034;

    // 0x1404baeec: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t442;
    *(uint8_t*)0x7fff001fed6e = t443;
    *(uint8_t*)0x7fff001fed6d = t444;
    *(uint8_t*)0x7fff001fed6c = t445;
    *(uint8_t*)0x7fff001fed6b = t446;
    *(uint8_t*)0x7fff001fed6a = t447;
    *(uint8_t*)0x7fff001fed69 = t448;
    *(uint64_t*)0x7fff001fed68 = v4070;

    // 0x1404bb05f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404bb073: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4493;

    // 0x1404bb0a8: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4579;

    // 0x1404bb153: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0xdb;
    *(uint8_t*)0x7fff001fed0e = 0xca;
    *(uint8_t*)0x7fff001fed0d = 0xe9;
    *(uint8_t*)0x7fff001fed0c = 0xb0;
    *(uint8_t*)0x7fff001fed0b = 0x8d;
    *(uint8_t*)0x7fff001fed0a = 0x3f;
    *(uint8_t*)0x7fff001fed09 = 0xe;
    *(uint64_t*)0x7fff001fed08 = v4775;

    // 0x1404bb1c8: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v4903;

    // 0x1404bb2a9: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0x7a;
    *(uint8_t*)0x7fff001fed1d = 0xb9;
    *(uint8_t*)0x7fff001fed1c = 0x7e;
    *(uint8_t*)0x7fff001fed1b = 0x3a;
    *(uint8_t*)0x7fff001fed1a = 0xe0;
    *(uint8_t*)0x7fff001fed19 = 0xc3;
    *(uint64_t*)0x7fff001fed18 = v5162;

    // 0x1404bb2fe: cmp r9, rax
    *(bytes<0>*)<sym> = 0xabe88642209265cd;

    // 0x1404bb30b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5278;

    // 0x1404bb318: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5302;

    // 0x1404bb423: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5614;

    // 0x1404bb448: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = t449;
    *(uint32_t*)0x7fff001fed8c = t450;

    // 0x1404bb44e: or eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t451;

    // 0x1404bb47c: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5718;

    // 0x1404bb48b: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t452;
    *(uint8_t*)0x7fff001fed36 = t453;
    *(uint8_t*)0x7fff001fed35 = t454;
    *(uint8_t*)0x7fff001fed34 = t455;
    *(uint8_t*)0x7fff001fed33 = t456;
    *(uint8_t*)0x7fff001fed32 = t457;
    *(uint8_t*)0x7fff001fed31 = t458;
    *(uint64_t*)0x7fff001fed30 = v5747;

    // 0x1404bb4e8: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v5342;

    // 0x1404bb4ef: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5879;

    // 0x1404bb503: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5908;

    // 0x1404bb588: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6080;

    // 0x1404bb59f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x935d0fdcf00fb800;

    // 0x1404bb5e4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x11270c2eec829119;

    // 0x1404bb5fb: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4105;

    // 0x1404bb62e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa45345cd458e42a5;

    // 0x1404bb643: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6297;

    // 0x1404bb684: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0xf7;
    *(uint8_t*)0x7fff001fedbe = 0x7a;
    *(uint8_t*)0x7fff001fedbd = 0xb5;
    *(uint8_t*)0x7fff001fedbc = 0x7c;
    *(uint8_t*)0x7fff001fedbb = 0x11;
    *(uint8_t*)0x7fff001fedba = 0x7d;
    *(uint8_t*)0x7fff001fedb9 = 0xde;
    *(uint64_t*)0x7fff001fedb8 = v6379;

    // 0x1404bb6e0: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0xdf;
    *(uint8_t*)0x7fff001fee16 = 0x2b;
    *(uint8_t*)0x7fff001fee15 = 0x80;
    *(uint8_t*)0x7fff001fee14 = 0x95;
    *(uint8_t*)0x7fff001fee13 = 0xe5;
    *(uint8_t*)0x7fff001fee12 = 0xbc;
    *(uint8_t*)0x7fff001fee11 = 0x5c;
    *(uint64_t*)0x7fff001fee10 = v6513;

    // 0x1404bb74a: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6665;

    // 0x1404bb758: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6683;

    // 0x1404bb78a: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6481;

    // 0x1404bb795: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6780;

    // 0x1404bb7b6: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6820;

    // 0x1404bb7e3: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t459;
    *(uint8_t*)0x7fff001feda6 = t460;
    *(uint8_t*)0x7fff001feda5 = t461;
    *(uint8_t*)0x7fff001feda4 = t462;
    *(uint8_t*)0x7fff001feda3 = t463;
    *(uint8_t*)0x7fff001feda2 = t464;
    *(uint8_t*)0x7fff001feda1 = t465;
    *(uint64_t*)0x7fff001feda0 = v6901;

    // 0x1404bb90a: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7257;

    // 0x1404bb956: or r14d, ebx
    *(bytes<0>*)<sym> = t466;

    // 0x1404bb959: cmp r11, rsi
    *(bytes<0>*)<sym> = v7314;

    // 0x1404bb95c: adc r10d, ebx
    *(bytes<0>*)<sym> = t467;

    // 0x1404bb962: cmp r11, rcx
    *(bytes<0>*)<sym> = t468;

    // 0x1404bb965: sbb r10d, r14d
    *(bytes<0>*)<sym> = t469;

    // 0x1404bb99f: or r11d, r12d
    *(bytes<0>*)<sym> = t470;

    // 0x1404bb9a2: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404bb9a5: adc eax, r12d
    *(bytes<0>*)<sym> = t470;

    // 0x1404bb9ab: cmp rdi, r8
    *(bytes<0>*)<sym> = t471;

    // 0x1404bb9ae: sbb eax, r11d
    *(bytes<0>*)<sym> = t472;

    // 0x1404bba30: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t473;
    *(uint8_t*)0x7fff001fed9e = t474;
    *(uint8_t*)0x7fff001fed9d = t475;
    *(uint8_t*)0x7fff001fed9c = t476;
    *(uint8_t*)0x7fff001fed9b = t477;
    *(uint8_t*)0x7fff001fed9a = t478;
    *(uint8_t*)0x7fff001fed99 = t479;
    *(uint64_t*)0x7fff001fed98 = v7677;

    // 0x1404bba6c: and r8d, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t480;

    // 0x1404bbaae: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7794;

    // 0x1404bbaee: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7901;

    // 0x1404bbb1b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t481;
    *(uint8_t*)0x7fff001fedce = t482;
    *(uint8_t*)0x7fff001fedcd = t483;
    *(uint8_t*)0x7fff001fedcc = t484;
    *(uint8_t*)0x7fff001fedcb = t485;
    *(uint8_t*)0x7fff001fedca = t486;
    *(uint8_t*)0x7fff001fedc9 = t487;
    *(uint64_t*)0x7fff001fedc8 = v7943;

    // 0x1404bbbfe: lea esi, [r8 + rax]
    *(bytes<0>*)<sym> = t488;

    // 0x1404bbc02: and esi, ecx
    *(bytes<0>*)<sym> = t489;

    // 0x1404bbc04: lea ebx, [rax + r8]
    *(bytes<0>*)<sym> = t490;

    // 0x1404bbc08: add ebx, 0x3fffff60
    *(bytes<0>*)<sym> = t491;

    // 0x1404bbc0e: and ebx, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x1404bbc27: cmp edi, esi
    *(bytes<0>*)<sym> = t493;

    // 0x1404bbc2d: add edx, r10d
    *(bytes<0>*)<sym> = t494;

    // 0x1404bbc36: and edi, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x1404bbc3b: cmp esi, ebx
    *(bytes<0>*)<sym> = t496;

    // 0x1404bbc59: mov qword ptr [rsi + r12], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8314;

    // 0x1404bbc5d: add r9d, r13d
    *(bytes<0>*)<sym> = t497;

    // 0x1404bbc60: add r9d, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x1404bbc63: and ecx, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x1404bbc75: cmp r11d, edi
    *(bytes<0>*)<sym> = t500;

    // 0x1404bbc7c: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t495;

    // 0x1404bbc8b: cmp edi, ecx
    *(bytes<0>*)<sym> = t501;

    // 0x1404bbca3: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x3d;
    *(uint8_t*)0x7fff001fee0e = 0x21;
    *(uint8_t*)0x7fff001fee0d = 0xfc;
    *(uint8_t*)0x7fff001fee0c = 0xb6;
    *(uint8_t*)0x7fff001fee0b = 0xd4;
    *(uint8_t*)0x7fff001fee0a = 0x44;
    *(uint8_t*)0x7fff001fee09 = 0x35;
    *(uint64_t*)0x7fff001fee08 = v8426;

    // 0x1404bbcae: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x3d;
    *(uint8_t*)0x7fff001fee46 = 0x21;
    *(uint8_t*)0x7fff001fee45 = 0xfc;
    *(uint8_t*)0x7fff001fee44 = 0xb6;
    *(uint8_t*)0x7fff001fee43 = 0xd4;
    *(uint8_t*)0x7fff001fee42 = 0x44;
    *(uint8_t*)0x7fff001fee41 = 0x35;
    *(uint64_t*)0x7fff001fee40 = v8426;

    // 0x1404bbcb9: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8452;

    // 0x1404bbcc5: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t502;
    *(uint8_t*)0x7fff001fee76 = t503;
    *(uint8_t*)0x7fff001fee75 = t504;
    *(uint8_t*)0x7fff001fee74 = t505;
    *(uint8_t*)0x7fff001fee73 = t506;
    *(uint8_t*)0x7fff001fee72 = t507;
    *(uint8_t*)0x7fff001fee71 = t508;
    *(uint64_t*)0x7fff001fee70 = v8465;

    // 0x1404bbcce: mov qword ptr [r12 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v8478;

    // 0x1404bbcda: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t509;
    *(uint8_t*)0x7fff001fef2e = t510;
    *(uint8_t*)0x7fff001fef2d = t511;
    *(uint8_t*)0x7fff001fef2c = t512;
    *(uint8_t*)0x7fff001fef2b = t513;
    *(uint8_t*)0x7fff001fef2a = t514;
    *(uint8_t*)0x7fff001fef29 = t515;
    *(uint64_t*)0x7fff001fef28 = v8491;

    // 0x1404bbce6: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8504;

    // 0x1404bbcf5: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v8517;

    // 0x1404bbd01: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t516;
    *(uint8_t*)0x7fff001fef46 = t517;
    *(uint8_t*)0x7fff001fef45 = t518;
    *(uint8_t*)0x7fff001fef44 = t519;
    *(uint8_t*)0x7fff001fef43 = t520;
    *(uint8_t*)0x7fff001fef42 = t521;
    *(uint8_t*)0x7fff001fef41 = t522;
    *(uint64_t*)0x7fff001fef40 = v8530;

    // 0x1404bbd28: movzx eax, al
    *(bytes<0>*)<sym> = t523;
    *(bytes<0>*)<sym> = t524;

    // 0x1404bbd58: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8657;

    // 0x1404bbdff: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8828;

    // 0x1404bbe14: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8849;

    // 0x1403bd039: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xd0;
    *(uint64_t*)0x7fff001fee38 = 0x1403bd03e;

    // 0x1403bd046: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xd0;
    *(uint64_t*)0x7fff001feff8 = 0x1403bd04a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t525;
    *(uint8_t*)0x7fff001feff6 = t526;
    *(uint8_t*)0x7fff001feff5 = t527;
    *(uint8_t*)0x7fff001feff4 = t528;
    *(uint8_t*)0x7fff001feff3 = t529;
    *(uint8_t*)0x7fff001feff2 = t530;
    *(uint8_t*)0x7fff001feff1 = t531;
    *(uint64_t*)0x7fff001feff0 = v9116;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t532;
    *(uint8_t*)0x7fff001fefee = t533;
    *(uint8_t*)0x7fff001fefed = t534;
    *(uint8_t*)0x7fff001fefec = t535;
    *(uint8_t*)0x7fff001fefeb = t536;
    *(uint8_t*)0x7fff001fefea = t537;
    *(uint8_t*)0x7fff001fefe9 = t538;
    *(uint64_t*)0x7fff001fefe8 = v9124;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t539;
    *(uint8_t*)0x7fff001fefe6 = t540;
    *(uint8_t*)0x7fff001fefe5 = t541;
    *(uint8_t*)0x7fff001fefe4 = t542;
    *(uint8_t*)0x7fff001fefe3 = t543;
    *(uint8_t*)0x7fff001fefe2 = t544;
    *(uint8_t*)0x7fff001fefe1 = t545;
    *(uint64_t*)0x7fff001fefe0 = v9156;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t546;
    *(uint8_t*)0x7fff001fefde = t547;
    *(uint8_t*)0x7fff001fefdd = t548;
    *(uint8_t*)0x7fff001fefdc = t549;
    *(uint8_t*)0x7fff001fefdb = t550;
    *(uint8_t*)0x7fff001fefda = t551;
    *(uint8_t*)0x7fff001fefd9 = t552;
    *(uint64_t*)0x7fff001fefd8 = v9154;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;
```
