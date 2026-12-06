# Devirtualized pseudocode — chain driver_14039d712

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039d712` |
| seed | `0x5adf162ff36a534d` |
| insns_emulated | `3546` |
| expected_insns | `1180` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x769a6f25bf696dec` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1142 |
| raw mem_writes | 5826 |
| stmts after lifting | 2504 |
| constant-only writes before fold | 1358 |
| constant-only writes after fold  | 1358 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 733 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x769a6f25bf695c28
   rcx = 0xb1e46719f847c0bb
   rdx = 0x995ec93be2f725e9
   r12 = 0x7fff001ff080
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x769a6f25bf696dee
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2941)
    t2 = zext<?>(v2944)
    t3 = zext<?>(v2952)
    t4 = zext<?>(v2955)
    t5 = (v2963 >> 0x17)
    t6 = zext<?>(v2972)
    t7 = zext<?>(v2975)
    t8 = zext<?>(v2991)
    t9 = zext<?>(v3002)
   t10 = (v2992 << 0x17)
   t11 = (v2956 | v3010)
   t12 = (v2794 >> 0x2e)
   t13 = zext<?>(v3039)
   t14 = (v3040 << 0x2e)
   t15 = (v3017 & v3055)
   t16 = (v3057 - v2901)
   t17 = (v3064 + v3048)
   t18 = zext<?>(v3136)
   t19 = (v3141 ^ v3139)
   t20 = (v3143 * v3139)
   t21 = (v3154 >> 0x3c)
   t22 = (v3163 >> 0x20)
   t23 = (v3165 >> (zext<64>(extract<7:0>(v3156)) & 0x3f))
   t24 = (v3172 ^ v3150)
   t25 = (v3189 * v3139)
   t26 = (v3202 ^ v3200)
   t27 = (v3204 * v3200)
   t28 = (v3215 >> 0x3c)
   t29 = (v3224 >> 0x20)
   t30 = (v3226 >> (zext<64>(extract<7:0>(v3217)) & 0x3f))
   t31 = (v3233 ^ v3211)
   t32 = (v3240 * v3200)
   t33 = (v3247 ^ v3196)
   t34 = (v3258 ^ v3251)
   t35 = (v3269 ^ v3267)
   t36 = (v3282 * v3267)
   t37 = (v3293 >> 0x3c)
   t38 = (v3304 >> 0x20)
   t39 = (v3306 >> (zext<64>(extract<7:0>(v3295)) & 0x3f))
   t40 = (v3313 ^ v3289)
   t41 = (v3320 * v3267)
   t42 = (v3327 ^ v3196)
   t43 = (v3338 ^ v3331)
   t44 = (v3340 | v3260)
   t45 = concat(0x0, ((v3391 == 1) ? 0x1 : 0x0))
   t46 = (v3137 ^ v3395)
   t47 = (v3397 * v3395)
   t48 = (v3408 >> 0x3c)
   t49 = (v3417 >> 0x20)
   t50 = (v3419 >> (zext<64>(extract<7:0>(v3410)) & 0x3f))
   t51 = (v3426 ^ v3404)
   t52 = (v3433 * v3395)
   t53 = (v3440 ^ v3196)
   t54 = concat(0x0, ((v3459 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v3608)
   t56 = (v3181 * v3616)
   t57 = (v3641 + v3649)
   t58 = (v4588 ^ v4586)
   t59 = (v4590 * v4586)
   t60 = (v4601 >> 0x3c)
   t61 = (v4610 >> 0x20)
   t62 = (v4612 >> (zext<64>(extract<7:0>(v4603)) & 0x3f))
   t63 = (v4619 ^ v4597)
   t64 = (v4626 * v4586)
   t65 = (v4633 ^ v3196)
   t66 = (v4698 + v4690)
   t67 = (v5803 & v5799)
   t68 = (v5805 + v5805)
   t69 = (v5799 + v5801)
   t70 = (v5820 - v5812)
   t71 = (v5840 & v5838)
   t72 = (v5828 & v5838)
   t73 = (v5830 & v5838)
   t74 = (v5873 + v5865)
   t75 = (v5913 >> 0x28)
   t76 = (v5922 >> 0x27)
   t77 = zext<?>(v5931)
   t78 = concat(0x0, (((~(v5948) & ~(v5952)) == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v5956)
   t80 = zext<?>(v5972)
   t81 = zext<?>(v5981)
   t82 = zext<?>(v5990)
   t83 = (v5991 << 0x28)
   t84 = (v5856 + v6008)
   t85 = (v6016 + v5999)
   t86 = zext<?>(v6056)
   t87 = zext<?>(v6061)
   t88 = zext<?>(v6076)
   t89 = zext<?>(v6079)
   t90 = zext<?>(v6087)
   t91 = zext<?>(v6098)
   t92 = zext<?>(v6101)
   t93 = zext<?>(v6109)
   t94 = zext<?>(v6118)
   t95 = zext<?>(v6121)
   t96 = zext<?>(v6132)
   t97 = (v6140 >> 0x17)
   t98 = zext<?>(v6149)
   t99 = zext<?>(v6152)
  t100 = (v6169 >> 0x16)
  t101 = zext<?>(v6189)
  t102 = zext<?>(v6192)
  t103 = concat(0x0, ((v6209 == 1) ? 0x1 : 0x0))
  t104 = concat(0x0, (((~(v6226) & ~(v6230)) == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v6234)
  t106 = zext<?>(v6239)
  t107 = zext<?>(v6244)
  t108 = zext<?>(v6253)
  t109 = (v6254 << 0x17)
  t110 = (v6133 | v6264)
  t111 = zext<?>(v6278)
  t112 = zext<?>(v6286)
  t113 = (v6294 >> 0x2e)
  t114 = (v6316 >> 0x2d)
  t115 = zext<?>(v6336)
  t116 = zext<?>(v6339)
  t117 = concat(0x0, ((v6359 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v6363)
  t119 = concat(0x0, ((v6382 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v6390)
  t121 = zext<?>(v6398)
  t122 = zext<?>(v6407)
  t123 = concat(0x0, ((v6428 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v6432)
  t125 = concat(0x0, (((~(v6449) & ~(v6453)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v6457)
  t127 = zext<?>(v6465)
  t128 = zext<?>(v6474)
  t129 = zext<?>(v6483)
  t130 = zext<?>(v6492)
  t131 = (v6493 << 0x2e)
  t132 = (v6271 & v6508)
  t133 = (v6510 | v6501)
  t134 = (v6524 * v6526)
  t135 = (v6532 * v6526)
  t136 = (v6528 + v6556)
  t137 = (v6534 + v6556)
  t138 = (v6548 + v6517)
  t139 = zext<?>(v6707)
  t140 = zext<?>(v6710)
  t141 = (v6711 + v6711)
  t142 = (v6726 + v5801)
  t143 = (v6728 - v6718)
  t144 = (v6748 & v6746)
  t145 = (v6736 & v6746)
  t146 = (v6764 >> 0x22)
  t147 = (v6773 >> 0x21)
  t148 = zext<?>(v6782)
  t149 = (v6738 & v6746)
  t150 = concat(0x0, (((~(v6806) & ~(v6810)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v6814)
  t152 = zext<?>(v6830)
  t153 = zext<?>(v6839)
  t154 = zext<?>(v6848)
  t155 = (v6849 << 0x22)
  t156 = (v6857 | v6790)
  t157 = (v6871 - v6864)
  t158 = (v6517 - v5801)
  t159 = zext<?>(v7160)
  t160 = zext<?>(v7168)
  t161 = zext<?>(v7171)
  t162 = zext<?>(v7182)
  t163 = zext<?>(v7200)
  t164 = zext<?>(v7210)
  t165 = zext<?>(v7218)
  t166 = zext<?>(v7250)
  t167 = concat(0x0, (((~(v7268) & ~(v7272)) == 1) ? 0x1 : 0x0))
  t168 = concat(0x0, (((~(v7285) & ~(v7289)) == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v7293)
  t170 = zext<?>(v7304)
  t171 = zext<?>(v7312)
  t172 = zext<?>(v7321)
  t173 = zext<?>(v7330)
  t174 = (v7322 << 0x17)
  t175 = (v7219 | v7338)
  t176 = zext<?>(v7361)
  t177 = concat(0x0, (((~(v7387) & ~(v7391)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v7412)
  t179 = concat(0x0, ((v7433 == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v7437)
  t181 = zext<?>(v7445)
  t182 = concat(0x0, (((~(v7462) & ~(v7466)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v7524)
  t184 = zext<?>(v7533)
  t185 = concat(0x0, ((v7554 == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v7558)
  t187 = zext<?>(v7566)
  t188 = zext<?>(v7574)
  t189 = zext<?>(v7583)
  t190 = zext<?>(v7592)
  t191 = zext<?>(v7601)
  t192 = (v7345 & v7610)
  t193 = (v7602 << 0x2e)
  t194 = (v7612 | v7619)
  t195 = (v7633 * v7626)
  t196 = (v7626 - v7639)
  t197 = (v7635 - v7639)
  t198 = (v7741 * v7721)
  t199 = (v7992 * v7994)
  t200 = -(v8016)
  t201 = (v8050 * v8016)
  t202 = (v8459 * v8461)
  t203 = (v8461 - v8452)
  t204 = (v8463 - v8481)
  t205 = (v9083 * v9081)
  t206 = (v9089 >> 0x20)
  t207 = (v9098 >> 0x3c)
  t208 = (v9091 >> (zext<64>(extract<7:0>(v9100)) & 0x3f))
  t209 = (v9107 ^ v9085)
  t210 = (v9114 * v9081)
  t211 = (v9121 ^ v8949)
  t212 = (v9145 * v9125)
  t213 = (v9151 ^ v8949)
  t214 = (v9153 ^ v9147)
  t215 = (v9125 * v9079)
  t216 = (v9171 - v9167)
  t217 = extract<63:56>(v2048)
  t218 = extract<55:48>(v2048)
  t219 = extract<47:40>(v2048)
  t220 = extract<39:32>(v2048)
  t221 = extract<31:24>(v2048)
  t222 = extract<23:16>(v2048)
  t223 = extract<15:8>(v2048)
  t224 = extract<63:56>(v2050)
  t225 = extract<55:48>(v2050)
  t226 = extract<47:40>(v2050)
  t227 = extract<39:32>(v2050)
  t228 = extract<31:24>(v2050)
  t229 = extract<23:16>(v2050)
  t230 = extract<15:8>(v2050)
  t231 = extract<63:56>(v2054)
  t232 = extract<55:48>(v2054)
  t233 = extract<47:40>(v2054)
  t234 = extract<39:32>(v2054)
  t235 = extract<31:24>(v2054)
  t236 = extract<23:16>(v2054)
  t237 = extract<15:8>(v2054)
  t238 = extract<63:56>(v2058)
  t239 = extract<55:48>(v2058)
  t240 = extract<47:40>(v2058)
  t241 = extract<39:32>(v2058)
  t242 = extract<31:24>(v2058)
  t243 = extract<23:16>(v2058)
  t244 = extract<15:8>(v2058)
  t245 = extract<63:56>(v2056)
  t246 = extract<55:48>(v2056)
  t247 = extract<47:40>(v2056)
  t248 = extract<39:32>(v2056)
  t249 = extract<31:24>(v2056)
  t250 = extract<23:16>(v2056)
  t251 = extract<15:8>(v2056)
  t252 = extract<63:56>(v2051)
  t253 = extract<55:48>(v2051)
  t254 = extract<47:40>(v2051)
  t255 = extract<39:32>(v2051)
  t256 = extract<31:24>(v2051)
  t257 = extract<23:16>(v2051)
  t258 = extract<15:8>(v2051)
  t259 = extract<63:56>(v2053)
  t260 = extract<55:48>(v2053)
  t261 = extract<47:40>(v2053)
  t262 = extract<39:32>(v2053)
  t263 = extract<31:24>(v2053)
  t264 = extract<23:16>(v2053)
  t265 = extract<15:8>(v2053)
  t266 = extract<63:56>(v2055)
  t267 = extract<55:48>(v2055)
  t268 = extract<47:40>(v2055)
  t269 = extract<39:32>(v2055)
  t270 = extract<31:24>(v2055)
  t271 = extract<23:16>(v2055)
  t272 = extract<15:8>(v2055)
  t273 = extract<63:56>(v2057)
  t274 = extract<55:48>(v2057)
  t275 = extract<47:40>(v2057)
  t276 = extract<39:32>(v2057)
  t277 = extract<31:24>(v2057)
  t278 = extract<23:16>(v2057)
  t279 = extract<15:8>(v2057)
  t280 = extract<63:56>(v2403)
  t281 = extract<55:48>(v2403)
  t282 = extract<47:40>(v2403)
  t283 = extract<39:32>(v2403)
  t284 = extract<31:24>(v2403)
  t285 = extract<23:16>(v2403)
  t286 = extract<15:8>(v2403)
  t287 = extract<63:56>(v2059)
  t288 = extract<55:48>(v2059)
  t289 = extract<47:40>(v2059)
  t290 = extract<39:32>(v2059)
  t291 = extract<31:24>(v2059)
  t292 = extract<23:16>(v2059)
  t293 = extract<15:8>(v2059)
  t294 = extract<63:56>(v2049)
  t295 = extract<55:48>(v2049)
  t296 = extract<47:40>(v2049)
  t297 = extract<39:32>(v2049)
  t298 = extract<31:24>(v2049)
  t299 = extract<23:16>(v2049)
  t300 = extract<15:8>(v2049)
  t301 = extract<31:0>(v2794)
  t302 = (v2941 & 0x7fffff)
  t303 = extract<31:0>((0x20 + v2794))
  t304 = (v2952 & 0x7fffff)
  t305 = extract<31:0>(v2965)
  t306 = (v2972 & 0x7fffff)
  t307 = (v2955 - v2944)
  t308 = (extract<31:0>(v2965) + zext<?>(v2985))
  t309 = (v2991 & 0x7fffff)
  t310 = (v3002 - v2975)
  t311 = (extract<31:0>(v3024) + zext<?>(v3033))
  t312 = extract<63:56>(v3122)
  t313 = extract<55:48>(v3122)
  t314 = extract<47:40>(v3122)
  t315 = extract<39:32>(v3122)
  t316 = extract<31:24>(v3122)
  t317 = extract<23:16>(v3122)
  t318 = extract<15:8>(v3122)
  t319 = extract<7:0>(v3122)
  t320 = zext<?>(v3135)
  t321 = extract<63:56>(v3137)
  t322 = extract<55:48>(v3137)
  t323 = extract<47:40>(v3137)
  t324 = extract<39:32>(v3137)
  t325 = extract<31:24>(v3136)
  t326 = extract<23:16>(v3136)
  t327 = extract<15:8>(v3136)
  t328 = (v3444 - v3451)
  t329 = extract<63:56>(v3485)
  t330 = extract<55:48>(v3485)
  t331 = extract<47:40>(v3485)
  t332 = extract<39:32>(v3485)
  t333 = extract<31:24>(v3485)
  t334 = extract<23:16>(v3485)
  t335 = extract<15:8>(v3485)
  t336 = extract<63:56>(v3498)
  t337 = extract<55:48>(v3498)
  t338 = extract<47:40>(v3498)
  t339 = extract<39:32>(v3498)
  t340 = extract<31:24>(v3498)
  t341 = extract<23:16>(v3498)
  t342 = extract<15:8>(v3498)
  t343 = extract<63:56>(v3524)
  t344 = extract<55:48>(v3524)
  t345 = extract<47:40>(v3524)
  t346 = extract<39:32>(v3524)
  t347 = extract<31:24>(v3524)
  t348 = extract<23:16>(v3524)
  t349 = extract<15:8>(v3524)
  t350 = extract<63:56>(v3550)
  t351 = extract<55:48>(v3550)
  t352 = extract<47:40>(v3550)
  t353 = extract<39:32>(v3550)
  t354 = extract<31:24>(v3550)
  t355 = extract<23:16>(v3550)
  t356 = extract<15:8>(v3550)
  t357 = extract<63:56>(v3576)
  t358 = extract<55:48>(v3576)
  t359 = extract<47:40>(v3576)
  t360 = extract<39:32>(v3576)
  t361 = extract<31:24>(v3576)
  t362 = extract<23:16>(v3576)
  t363 = extract<15:8>(v3576)
  t364 = extract<63:56>(v3589)
  t365 = extract<55:48>(v3589)
  t366 = extract<47:40>(v3589)
  t367 = extract<39:32>(v3589)
  t368 = extract<31:24>(v3589)
  t369 = extract<23:16>(v3589)
  t370 = extract<15:8>(v3589)
  t371 = (extract<31:0>(v3606) & extract<31:0>(v3393))
  t372 = extract<63:56>(v3609)
  t373 = extract<55:48>(v3609)
  t374 = extract<47:40>(v3609)
  t375 = extract<39:32>(v3609)
  t376 = extract<31:24>(v3608)
  t377 = extract<23:16>(v3608)
  t378 = extract<15:8>(v3608)
  t379 = (extract<31:0>(v5924) & 0xe90ed4)
  t380 = (v5856 - v5849)
  t381 = (extract<31:0>(v5954) | v5931)
  t382 = (v5849 - v5842)
  t383 = (extract<31:0>(v5915) + zext<?>(v5966))
  t384 = (v5972 - v5956)
  t385 = (v5981 + 0x74876a)
  t386 = extract<31:0>(v5801)
  t387 = (v6056 & 0x7fffff)
  t388 = extract<31:24>(v6061)
  t389 = extract<23:16>(v6061)
  t390 = extract<15:8>(v6061)
  t391 = extract<7:0>(v6061)
  t392 = (v6076 & 0x190afb)
  t393 = (v6079 + v6079)
  t394 = extract<31:0>((v5801 + v6096))
  t395 = (v6098 & 0x7fffff)
  t396 = -(v6087)
  t397 = extract<31:0>((v5801 + v6110))
  t398 = (v6118 + 0x590afb)
  t399 = (v6121 & 0x7fffff)
  t400 = extract<31:0>(v6142)
  t401 = (v6149 & 0x7fffff)
  t402 = extract<31:24>(v6152)
  t403 = extract<23:16>(v6152)
  t404 = extract<15:8>(v6152)
  t405 = extract<7:0>(v6152)
  t406 = extract<63:56>(v6171)
  t407 = extract<55:48>(v6171)
  t408 = extract<47:40>(v6171)
  t409 = extract<39:32>(v6171)
  t410 = extract<31:24>(v6171)
  t411 = extract<23:16>(v6171)
  t412 = extract<15:8>(v6171)
  t413 = extract<31:0>(v6171)
  t414 = (v6189 & 0x4782a3)
  t415 = (v6101 - 0x590afb)
  t416 = (v6132 - v6101)
  t417 = extract<31:0>((v6215 + v6142))
  t418 = extract<31:0>((v6235 + v6237))
  t419 = (v6239 - v6192)
  t420 = (v6244 - extract<31:0>(v6232))
  t421 = (v6239 & 0x7fffff)
  t422 = (v6253 & 0x7fffff)
  t423 = extract<63:56>(v6296)
  t424 = extract<55:48>(v6296)
  t425 = extract<47:40>(v6296)
  t426 = extract<39:32>(v6296)
  t427 = extract<31:24>(v6296)
  t428 = extract<23:16>(v6296)
  t429 = extract<15:8>(v6296)
  t430 = extract<63:56>(v6318)
  t431 = extract<55:48>(v6318)
  t432 = extract<47:40>(v6318)
  t433 = extract<39:32>(v6318)
  t434 = extract<31:24>(v6318)
  t435 = extract<23:16>(v6318)
  t436 = extract<15:8>(v6318)
  t437 = extract<31:0>(v6318)
  t438 = (v6336 & 0x5bfb)
  t439 = (v6234 & 0x7fffff)
  t440 = (extract<31:0>(v6361) & extract<31:0>(v6215))
  t441 = (v6278 - 0x63c151)
  t442 = (extract<31:0>(v6388) | v6363)
  t443 = (v6192 + extract<31:0>(v6232))
  t444 = -(v6398)
  t445 = (v6407 & 0x7fffff)
  t446 = (extract<31:0>(v6430) & extract<31:0>(v6232))
  t447 = (v6286 - v6278)
  t448 = (extract<31:0>(v6455) | v6432)
  t449 = (v6457 + v6339)
  t450 = (v6390 + extract<31:0>(v6303))
  t451 = (v6474 - v6465)
  t452 = (v6483 + 0x22dfd)
  t453 = (v6707 & 0xa04a008a)
  t454 = (extract<31:0>(v6775) & 0x2f8de360)
  t455 = (v6790 - v6757)
  t456 = (extract<31:0>(v6812) | v6782)
  t457 = (v6757 - v6750)
  t458 = (extract<31:0>(v6766) + zext<?>(v6824))
  t459 = (v6830 - v6814)
  t460 = (v6839 + 0x17c6f1b0)
  t461 = extract<63:56>(v7129)
  t462 = extract<55:48>(v7129)
  t463 = extract<47:40>(v7129)
  t464 = extract<39:32>(v7129)
  t465 = extract<31:24>(v7129)
  t466 = extract<23:16>(v7129)
  t467 = extract<15:8>(v7129)
  t468 = (0xa8d90afb & extract<31:0>(v5801))
  t469 = extract<31:0>((v7150 + v5801))
  t470 = (v7160 + v7160)
  t471 = (v7168 - v7171)
  t472 = (0xfdc782a3 & extract<31:0>(v6171))
  t473 = (v7168 & 0x7fffff)
  t474 = (v7182 & 0x7fffff)
  t475 = (extract<31:0>(v6142) + 0xfee3c151)
  t476 = (v6061 - v7210)
  t477 = (v7218 - v7210)
  t478 = (v7250 + extract<31:0>(v7274))
  t479 = (v7293 & 0x7fffff)
  t480 = (v7293 - v7200)
  t481 = (v7312 - extract<31:0>(v7291))
  t482 = (0x7fffff & v7321)
  t483 = (0x45bfb & extract<31:0>(v6318))
  t484 = (v6152 - v7304)
  t485 = (0xfee3c151 + extract<31:0>(v7274))
  t486 = (v7412 & 0x7fffff)
  t487 = (extract<31:0>(v7435) & extract<31:0>(v7274))
  t488 = (v7437 | extract<31:0>(v7393))
  t489 = (v7330 - v7304)
  t490 = extract<63:56>(v6927)
  t491 = extract<55:48>(v6927)
  t492 = extract<47:40>(v6927)
  t493 = extract<39:32>(v6927)
  t494 = extract<31:24>(v6927)
  t495 = extract<23:16>(v6927)
  t496 = extract<15:8>(v6927)
  t497 = (v7200 + extract<31:0>(v7291))
  t498 = -(v7524)
  t499 = (v7533 & 0x7fffff)
  t500 = (extract<31:0>(v7556) & extract<31:0>(v7291))
  t501 = (v7558 | extract<31:0>(v7522))
  t502 = (v7566 + v7361)
  t503 = (0x22dfd + extract<31:0>(v6296))
  t504 = (v7583 + v7445)
  t505 = (v7592 - v7574)
  t506 = extract<63:56>(v7685)
  t507 = extract<55:48>(v7685)
  t508 = extract<47:40>(v7685)
  t509 = extract<39:32>(v7685)
  t510 = extract<31:24>(v7685)
  t511 = extract<23:16>(v7685)
  t512 = extract<15:8>(v7685)
  t513 = extract<63:56>(v7765)
  t514 = extract<55:48>(v7765)
  t515 = extract<47:40>(v7765)
  t516 = extract<39:32>(v7765)
  t517 = extract<31:24>(v7765)
  t518 = extract<23:16>(v7765)
  t519 = extract<15:8>(v7765)
  t520 = extract<63:56>(v8004)
  t521 = extract<55:48>(v8004)
  t522 = extract<47:40>(v8004)
  t523 = extract<39:32>(v8004)
  t524 = extract<31:24>(v8004)
  t525 = extract<23:16>(v8004)
  t526 = extract<15:8>(v8004)
  t527 = extract<63:56>(v8076)
  t528 = extract<55:48>(v8076)
  t529 = extract<47:40>(v8076)
  t530 = extract<39:32>(v8076)
  t531 = extract<31:24>(v8076)
  t532 = extract<23:16>(v8076)
  t533 = extract<15:8>(v8076)
  t534 = extract<63:56>(v8955)
  t535 = extract<55:48>(v8955)
  t536 = extract<47:40>(v8955)
  t537 = extract<39:32>(v8955)
  t538 = extract<31:24>(v8955)
  t539 = extract<23:16>(v8955)
  t540 = extract<15:8>(v8955)
  t541 = extract<63:56>(v8963)
  t542 = extract<55:48>(v8963)
  t543 = extract<47:40>(v8963)
  t544 = extract<39:32>(v8963)
  t545 = extract<31:24>(v8963)
  t546 = extract<23:16>(v8963)
  t547 = extract<15:8>(v8963)
  t548 = extract<63:56>(v8995)
  t549 = extract<55:48>(v8995)
  t550 = extract<47:40>(v8995)
  t551 = extract<39:32>(v8995)
  t552 = extract<31:24>(v8995)
  t553 = extract<23:16>(v8995)
  t554 = extract<15:8>(v8995)
  t555 = extract<63:56>(v8993)
  t556 = extract<55:48>(v8993)
  t557 = extract<47:40>(v8993)
  t558 = extract<39:32>(v8993)
  t559 = extract<31:24>(v8993)
  t560 = extract<23:16>(v8993)
  t561 = extract<15:8>(v8993)
  t562 = extract<7:0>(v9173)
  t563 = (0x2 * extract<7:0>(v9173))
  t564 = (0x3 * extract<7:0>(v9173))
  t565 = (0x4 * extract<7:0>(v9173))
  t566 = (0x5 * extract<7:0>(v9173))
  t567 = (0x6 * extract<7:0>(v9173))
  t568 = (0x7 * extract<7:0>(v9173))
  t569 = (0x8 * extract<7:0>(v9173))
  t570 = (0x9 * extract<7:0>(v9173))
  t571 = (0xa * extract<7:0>(v9173))
  t572 = (0xb * extract<7:0>(v9173))
  t573 = (0xc * extract<7:0>(v9173))
  t574 = (0xd * extract<7:0>(v9173))
  t575 = (0xe * extract<7:0>(v9173))
  t576 = (0xf * extract<7:0>(v9173))
  t577 = (0x10 * extract<7:0>(v9173))
  t578 = (0x11 * extract<7:0>(v9173))
  t579 = (0x12 * extract<7:0>(v9173))
  t580 = (0x13 * extract<7:0>(v9173))
  t581 = (0x14 * extract<7:0>(v9173))
  t582 = (0x15 * extract<7:0>(v9173))
  t583 = (0x16 * extract<7:0>(v9173))
  t584 = (0x17 * extract<7:0>(v9173))
  t585 = (0x18 * extract<7:0>(v9173))
  t586 = (0x19 * extract<7:0>(v9173))
  t587 = (0x1a * extract<7:0>(v9173))
  t588 = (0x1b * extract<7:0>(v9173))
  t589 = (0x1c * extract<7:0>(v9173))
  t590 = (0x1d * extract<7:0>(v9173))
  t591 = (0x1e * extract<7:0>(v9173))
  t592 = (0x1f * extract<7:0>(v9173))
  t593 = (0x20 * extract<7:0>(v9173))
  t594 = (0x21 * extract<7:0>(v9173))
  t595 = (0x22 * extract<7:0>(v9173))
  t596 = (0x23 * extract<7:0>(v9173))
  t597 = (0x24 * extract<7:0>(v9173))
  t598 = (0x25 * extract<7:0>(v9173))
  t599 = (0x26 * extract<7:0>(v9173))
  t600 = (0x27 * extract<7:0>(v9173))
  t601 = (0x28 * extract<7:0>(v9173))
  t602 = (0x29 * extract<7:0>(v9173))
  t603 = (0x2a * extract<7:0>(v9173))
  t604 = (0x2b * extract<7:0>(v9173))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142574838: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14172e564: mov rbp, rsp
    rbp = v2770;

    // 0x14172e56e: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x14172e576: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14172e57e: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14172e5c9: mov rdi, r10
    rdi = v2792;

    // 0x14172e5e3: add rax, rsi
    rax = v2867;

    // 0x14172e601: mov edi, ecx
    rdi = t1;

    // 0x14172e603: and edi, edx
    rdi = t2;

    // 0x14172e605: lea esi, [rcx + 0x20]
    rsi = t3;

    // 0x14172e608: and esi, edx
    rsi = t4;

    // 0x14172e60a: mov r8, rcx
    r8 = v2794;

    // 0x14172e60d: shr r8, 0x17
    r8 = t5;

    // 0x14172e611: mov ebx, r8d
    rbx = t6;

    // 0x14172e614: and ebx, edx
    rbx = t7;

    // 0x14172e618: adc r8d, 0
    r8 = t8;

    // 0x14172e61c: mov edi, r8d
    rdi = t8;

    // 0x14172e61f: and edi, edx
    rdi = t9;

    // 0x14172e621: shl r8, 0x17
    r8 = t10;

    // 0x14172e625: or rsi, r8
    rsi = t11;

    // 0x14172e628: shr rcx, 0x2e
    rcx = t12;

    // 0x14172e62e: adc ecx, 0
    rcx = t13;

    // 0x14172e631: shl rcx, 0x2e
    rcx = t14;

    // 0x14172e63f: and rsi, rdi
    rsi = t15;

    // 0x14172e642: sub rsi, rax
    rsi = t16;

    // 0x14172e645: add rsi, rcx
    rsi = t17;

    // 0x14172e65c: mov r8, r11
    r8 = v2796;

    // 0x14172e663: mov r11, r10
    r11 = v2792;

    // 0x14172e66c: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x14172e67b: movzx edx, cl
    rdx = t18;

    // 0x14172e688: mov r15, rdx
    r15 = v3137;

    // 0x14172e68b: xor r15, r14
    r15 = t19;

    // 0x14172e68e: imul r15, r14
    r15 = t20;

    // 0x14172e692: mov rcx, r15
    rcx = v3150;

    // 0x14172e695: shr rcx, 0x3c
    rcx = t21;

    // 0x14172e699: mov rdi, r15
    rdi = v3150;

    // 0x14172e69c: shr rdi, 0x20
    rdi = t22;

    // 0x14172e6a0: shr rdi, cl
    rdi = t23;

    // 0x14172e6b0: xor rdi, r15
    rdi = t24;

    // 0x14172e6b3: imul rdi, r14
    rdi = t25;

    // 0x14172e6c1: mov r14, rdx
    r14 = v3137;

    // 0x14172e6c4: xor r14, r11
    r14 = t26;

    // 0x14172e6c7: imul r14, r11
    r14 = t27;

    // 0x14172e6cb: mov rcx, r14
    rcx = v3211;

    // 0x14172e6ce: shr rcx, 0x3c
    rcx = t28;

    // 0x14172e6d2: mov r15, r14
    r15 = v3211;

    // 0x14172e6d5: shr r15, 0x20
    r15 = t29;

    // 0x14172e6d9: shr r15, cl
    r15 = t30;

    // 0x14172e6dc: xor r15, r14
    r15 = t31;

    // 0x14172e6df: imul r15, r11
    r15 = t32;

    // 0x14172e6e3: xor r15, rdi
    r15 = t33;

    // 0x14172e6f0: xor r11, r15
    r11 = t34;

    // 0x14172e6fd: mov r15, rdx
    r15 = v3137;

    // 0x14172e704: xor r15, r14
    r15 = t35;

    // 0x14172e707: imul r15, r14
    r15 = t36;

    // 0x14172e70b: mov rcx, r15
    rcx = v3289;

    // 0x14172e70e: shr rcx, 0x3c
    rcx = t37;

    // 0x14172e712: mov r13, r12
    r13 = v2673;

    // 0x14172e715: mov r12, r15
    r12 = v3289;

    // 0x14172e718: shr r12, 0x20
    r12 = t38;

    // 0x14172e71c: shr r12, cl
    r12 = t39;

    // 0x14172e71f: xor r12, r15
    r12 = t40;

    // 0x14172e722: imul r12, r14
    r12 = t41;

    // 0x14172e726: xor r12, rdi
    r12 = t42;

    // 0x14172e733: xor rcx, r12
    rcx = t43;

    // 0x14172e752: or rcx, r11
    rcx = t44;

    // 0x14172e755: sete r14b
    r14 = t45;

    // 0x14172e763: xor rdx, r11
    rdx = t46;

    // 0x14172e766: imul rdx, r11
    rdx = t47;

    // 0x14172e76a: mov rcx, rdx
    rcx = v3404;

    // 0x14172e76d: shr rcx, 0x3c
    rcx = t48;

    // 0x14172e771: mov r12, rdx
    r12 = v3404;

    // 0x14172e774: shr r12, 0x20
    r12 = t49;

    // 0x14172e778: shr r12, cl
    r12 = t50;

    // 0x14172e77b: xor r12, rdx
    r12 = t51;

    // 0x14172e77e: imul r12, r11
    r12 = t52;

    // 0x14172e782: xor r12, rdi
    r12 = t53;

    // 0x14172e799: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x14172e7a4: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x14172e7ac: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x14172e7bc: mov rcx, qword ptr [r13 + 0x88]
    rcx = v2058;

    // 0x14172e7ca: mov rcx, qword ptr [r13 + 0xc0]
    rcx = v2390;

    // 0x14172e7d8: mov rcx, qword ptr [r13 + 0xe8]
    rcx = v2051;

    // 0x14172e7e6: mov rcx, qword ptr [r13 + 0xf0]
    rcx = v2406;

    // 0x14172e7f4: mov rcx, qword ptr [r13 + 0x158]
    rcx = v2059;

    // 0x14172e802: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2049;

    // 0x14172e819: sete al
    rax = t54;

    // 0x14172e81c: and eax, r14d
    rax = t55;

    // 0x14172e81f: mov rcx, rax
    rcx = v3609;

    // 0x14172e826: mov rax, r9
    rax = v3371;

    // 0x14172e83a: imul rbx, rcx
    rbx = t56;

    // 0x14172e83e: add rsi, rbx
    rsi = t57;

    // 0x14172e868: mov r11, r10
    r11 = v3602;

    // 0x14172e86b: xor r11, r9
    r11 = v3688;

    // 0x14172e872: mov rcx, r11
    rcx = v3699;

    // 0x14172e879: mov rax, r11
    rax = v3699;

    // 0x14172e88d: mov r12, r10
    r12 = v3602;

    // 0x14172e890: xor r12, r14
    r12 = v3728;

    // 0x14172e897: mov rcx, r12
    rcx = v3739;

    // 0x14172e89e: mov r13, r12
    r13 = v3739;

    // 0x14172e8d4: mov r14, r10
    r14 = v3602;

    // 0x14172e8d7: xor r14, r9
    r14 = v3806;

    // 0x14172e8de: mov rcx, r14
    rcx = v3828;

    // 0x14172e8e5: mov r12, r14
    r12 = v3828;

    // 0x14172e90a: mov r13, qword ptr [rbp - 0x28]
    r13 = v2845;

    // 0x14172e915: or rcx, r11
    rcx = v3799;

    // 0x14172e926: xor r10, r11
    r10 = v3917;

    // 0x14172e92d: mov rcx, r10
    rcx = v3926;

    // 0x14172e934: mov r12, r10
    r12 = v3926;

    // 0x14172e964: imul r15, rax
    r15 = v3680;

    // 0x14172e968: mov r10, qword ptr [rbp - 0x50]
    r10 = v3353;

    // 0x14172e972: sub rbx, rsi
    rbx = v4019;

    // 0x14172e986: add r10, rsi
    r10 = v4045;

    // 0x14172e989: mov rax, qword ptr [rbp - 8]
    rax = v2926;

    // 0x14172e991: add r10, rcx
    r10 = v4053;

    // 0x14172e9da: sub rsi, r9
    rsi = v4146;

    // 0x14172e9f1: add rcx, r9
    rcx = v4172;

    // 0x14172ea05: add rdx, r11
    rdx = v4190;

    // 0x14172ea19: mov r9, qword ptr [rbp - 0x88]
    r9 = v3563;

    // 0x14172ea20: mov rbx, r9
    rbx = v4223;

    // 0x14172ea23: xor rbx, rsi
    rbx = v4221;

    // 0x14172ea2a: mov rcx, rbx
    rcx = v4234;

    // 0x14172ea31: mov r11, rbx
    r11 = v4234;

    // 0x14172ea45: mov r15, r9
    r15 = v4223;

    // 0x14172ea48: mov rdx, r9
    rdx = v4223;

    // 0x14172ea4b: xor r15, r14
    r15 = v4263;

    // 0x14172ea52: mov rcx, r15
    rcx = v4276;

    // 0x14172ea59: mov r9, r15
    r9 = v4276;

    // 0x14172ea8b: mov rbx, rdx
    rbx = v4267;

    // 0x14172ea8e: xor rbx, r11
    rbx = v4344;

    // 0x14172ea95: mov rcx, rbx
    rcx = v4355;

    // 0x14172ea9c: mov r14, rbx
    r14 = v4355;

    // 0x14172eac7: mov r14, rdx
    r14 = v4267;

    // 0x14172eaca: xor r14, rbx
    r14 = v4411;

    // 0x14172ead1: mov rcx, r14
    rcx = v4422;

    // 0x14172ead8: mov r15, r14
    r15 = v4422;

    // 0x14172eb0b: mov r14, rdx
    r14 = v4267;

    // 0x14172eb0e: xor r14, r11
    r14 = v4494;

    // 0x14172eb15: mov rcx, r14
    rcx = v4505;

    // 0x14172eb1c: mov r15, r14
    r15 = v4505;

    // 0x14172eb47: mov r10, rcx
    r10 = v4566;

    // 0x14172eb5b: mov rax, qword ptr [rbp - 0x18]
    rax = v3137;

    // 0x14172eb5f: xor rax, r9
    rax = t58;

    // 0x14172eb62: imul rax, r9
    rax = t59;

    // 0x14172eb66: mov rcx, rax
    rcx = v4597;

    // 0x14172eb69: shr rcx, 0x3c
    rcx = t60;

    // 0x14172eb6d: mov r11, rax
    r11 = v4597;

    // 0x14172eb70: shr r11, 0x20
    r11 = t61;

    // 0x14172eb74: shr r11, cl
    r11 = t62;

    // 0x14172eb77: xor r11, rax
    r11 = t63;

    // 0x14172eb7a: imul r11, r9
    r11 = t64;

    // 0x14172eb7e: xor r11, rdi
    r11 = t65;

    // 0x14172eb99: sub rdi, rsi
    rdi = v4668;

    // 0x14172eba0: add rdi, rsi
    rdi = v4644;

    // 0x14172eba3: sub r11, rdi
    r11 = v4637;

    // 0x14172ebb0: add r12, r11
    r12 = t66;

    // 0x14172ebbd: mov rax, rdx
    rax = v4267;

    // 0x14172ebc0: mov rbx, rdx
    rbx = v4267;

    // 0x14172ebc3: xor rbx, r11
    rbx = v4708;

    // 0x14172ebca: mov rcx, rbx
    rcx = v4721;

    // 0x14172ebd1: mov r9, rbx
    r9 = v4721;

    // 0x14172ebe5: mov r15, rdx
    r15 = v4267;

    // 0x14172ebe8: xor r15, r14
    r15 = v4750;

    // 0x14172ebef: mov rcx, r15
    rcx = v4761;

    // 0x14172ebf6: mov r8, r15
    r8 = v4761;

    // 0x14172ec28: mov rbx, rdx
    rbx = v4267;

    // 0x14172ec2b: xor rbx, r9
    rbx = v4828;

    // 0x14172ec32: mov rcx, rbx
    rcx = v4839;

    // 0x14172ec39: mov r14, rbx
    r14 = v4839;

    // 0x14172ec5a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3609;

    // 0x14172ec79: mov r11, rax
    r11 = v4710;

    // 0x14172ec7c: xor r11, r9
    r11 = v4928;

    // 0x14172ec83: mov rcx, r11
    rcx = v4939;

    // 0x14172ec8a: mov r14, r11
    r14 = v4939;

    // 0x14172ecbf: mov r11, rax
    r11 = v4710;

    // 0x14172ecc2: xor r11, r9
    r11 = v5012;

    // 0x14172ecc9: mov rcx, r11
    rcx = v5023;

    // 0x14172ecd0: mov rbx, r11
    rbx = v5023;

    // 0x14172ecf2: add r12, rdi
    r12 = v4682;

    // 0x14172ecf5: mov r8, rbx
    r8 = v5072;

    // 0x14172ecf8: sub r8, r12
    r8 = v5098;

    // 0x14172ed05: mov r11, rax
    r11 = v4710;

    // 0x14172ed08: xor r11, r9
    r11 = v5108;

    // 0x14172ed0f: mov rcx, r11
    rcx = v5119;

    // 0x14172ed16: mov rdi, r11
    rdi = v5119;

    // 0x14172ed3e: mov r11, rax
    r11 = v4710;

    // 0x14172ed41: xor r11, r8
    r11 = v5169;

    // 0x14172ed48: mov rcx, r11
    rcx = v5180;

    // 0x14172ed4f: mov r9, r11
    r9 = v5180;

    // 0x14172ed6d: mov r11, rax
    r11 = v4710;

    // 0x14172ed70: mov r15, rax
    r15 = v4710;

    // 0x14172ed73: xor r11, r8
    r11 = v5227;

    // 0x14172ed7a: mov rcx, r11
    rcx = v5240;

    // 0x14172ed81: mov rbx, r11
    rbx = v5240;

    // 0x14172edba: mov r13, qword ptr [rbp - 0x80]
    r13 = v3091;

    // 0x14172edc1: mov rax, qword ptr [rbp - 8]
    rax = v2926;

    // 0x14172edd5: sub r8, rdi
    r8 = v5335;

    // 0x14172edf3: mov r14, r15
    r14 = v5231;

    // 0x14172edf6: mov rdx, r15
    rdx = v5231;

    // 0x14172edf9: xor r14, r11
    r14 = v5371;

    // 0x14172ee00: mov rcx, r14
    rcx = v5384;

    // 0x14172ee07: mov r15, r14
    r15 = v5384;

    // 0x14172ee0e: shr r15, cl
    r15 = v5399;

    // 0x14172ee1a: mov r14, rax
    r14 = v5324;

    // 0x14172ee3d: mov r15, r11
    r15 = v5456;

    // 0x14172ee4e: xor rdx, r11
    rdx = v5476;

    // 0x14172ee55: mov rcx, rdx
    rcx = v5485;

    // 0x14172ee5c: mov rax, rdx
    rax = v5485;

    // 0x14172ee77: mov r9, rax
    r9 = v5525;

    // 0x14172ee7a: sub r9, r12
    r9 = v5543;

    // 0x14172ee7d: sub r9, rsi
    r9 = v5545;

    // 0x14172ee80: sub r9, r8
    r9 = v5553;

    // 0x14172ee8d: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3602;

    // 0x14172ee91: xor rbx, r11
    rbx = v5569;

    // 0x14172ee98: mov rcx, rbx
    rcx = v5580;

    // 0x14172ee9f: mov rax, rbx
    rax = v5580;

    // 0x14172eea6: shr rax, cl
    rax = v5595;

    // 0x14172eeb6: mov r9, qword ptr [rbp - 0x20]
    r9 = v3987;

    // 0x14172eed3: sub rax, r12
    rax = v5650;

    // 0x14172eed6: sub rax, rsi
    rax = v5668;

    // 0x14172eedd: sub rax, r8
    rax = v5676;

    // 0x14172eee0: sub rax, rcx
    rax = v5688;

    // 0x14172eef0: add rdi, qword ptr [rbp - 0x98]
    rdi = v3472;

    // 0x14172eef7: add rdi, r8
    rdi = v5714;

    // 0x14172eefa: add rdi, rcx
    rdi = v5722;

    // 0x14172ef0e: add rax, rdx
    rax = v5740;

    // 0x14172ef37: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3524;

    // 0x14172ef3e: mov rdx, r12
    rdx = v5801;

    // 0x14172ef41: and rdx, r8
    rdx = t67;

    // 0x14172ef44: add rdx, rdx
    rdx = t68;

    // 0x14172ef47: add r8, r12
    r8 = t69;

    // 0x14172ef4a: mov rcx, r8
    rcx = v5820;

    // 0x14172ef4d: sub r8, rdx
    r8 = t70;

    // 0x14172ef5a: mov rdx, r12
    rdx = v5801;

    // 0x14172ef5d: and rdx, rsi
    rdx = t71;

    // 0x14172ef60: and rcx, rsi
    rcx = t72;

    // 0x14172ef63: and r8, rsi
    r8 = t73;

    // 0x14172ef73: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3485;

    // 0x14172ef77: add rsi, rdi
    rsi = t74;

    // 0x14172ef7a: mov r9, rdi
    r9 = v5865;

    // 0x14172ef86: mov r11, rsi
    r11 = v5896;

    // 0x14172ef8d: mov rsi, r12
    rsi = v5801;

    // 0x14172ef90: shr rsi, 0x28
    rsi = t75;

    // 0x14172ef94: mov rdi, r12
    rdi = v5801;

    // 0x14172ef97: shr rdi, 0x27
    rdi = t76;

    // 0x14172ef9b: and edi, 0xe90ed4
    rdi = t77;

    // 0x14172efa6: seta bl
    rbx = t78;

    // 0x14172efa9: or ebx, edi
    rbx = t79;

    // 0x14172efae: adc esi, 0
    rsi = t80;

    // 0x14172efb1: sub esi, ebx
    rsi = t81;

    // 0x14172efb3: add esi, 0x74876a
    rsi = t82;

    // 0x14172efb9: shl rsi, 0x28
    rsi = t83;

    // 0x14172efbd: mov rbx, r9
    rbx = v5883;

    // 0x14172efc0: sub rbx, r11
    rbx = v6006;

    // 0x14172efc3: add r8, rbx
    r8 = t84;

    // 0x14172efc6: add r8, rsi
    r8 = t85;

    // 0x14172efc9: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4897;

    // 0x14172efcd: or rcx, r10
    rcx = v5054;

    // 0x14172efd8: mov ecx, r12d
    rcx = t86;

    // 0x14172efe0: and ecx, edi
    rcx = t87;

    // 0x14172efe5: mov ecx, r12d
    rcx = t88;

    // 0x14172efe8: and ecx, 0x190afb
    rcx = t89;

    // 0x14172efee: add ecx, ecx
    rcx = t90;

    // 0x14172eff5: lea esi, [r12 + rdx]
    rsi = t91;

    // 0x14172eff9: and esi, edi
    rsi = t92;

    // 0x14172effb: neg ecx
    rcx = t93;

    // 0x14172effd: lea r11d, [r12 + rcx]
    r11 = t94;

    // 0x14172f001: add r11d, 0x590afb
    r11 = t95;

    // 0x14172f00d: and r11d, ecx
    r11 = t96;

    // 0x14172f010: mov r15, r12
    r15 = v5801;

    // 0x14172f013: shr r15, 0x17
    r15 = t97;

    // 0x14172f017: mov edi, r15d
    rdi = t98;

    // 0x14172f01a: and edi, ecx
    rdi = t99;

    // 0x14172f025: mov rcx, r12
    rcx = v5801;

    // 0x14172f028: shr rcx, 0x16
    rcx = t100;

    // 0x14172f033: mov r9d, ecx
    r9 = t101;

    // 0x14172f036: and r9d, 0x4782a3
    r9 = t102;

    // 0x14172f042: setb r10b
    r10 = t103;

    // 0x14172f04b: seta dil
    rdi = t104;

    // 0x14172f04f: lea esi, [r10 + r15]
    rsi = t105;

    // 0x14172f058: lea ecx, [rsi + rax]
    rcx = t106;

    // 0x14172f05b: mov edx, ecx
    rdx = t106;

    // 0x14172f05d: sub ecx, r9d
    rcx = t107;

    // 0x14172f060: sub ecx, edi
    rcx = t108;

    // 0x14172f062: mov r14d, ecx
    r14 = t108;

    // 0x14172f065: shl rcx, 0x17
    rcx = t109;

    // 0x14172f069: or r11, rcx
    r11 = t110;

    // 0x14172f06c: and edx, r13d
    rdx = t111;

    // 0x14172f06f: and r14d, r13d
    r14 = t112;

    // 0x14172f072: mov rax, r12
    rax = v5801;

    // 0x14172f075: shr rax, 0x2e
    rax = t113;

    // 0x14172f079: mov r13, rax
    r13 = v6296;

    // 0x14172f083: mov rax, r12
    rax = v5801;

    // 0x14172f086: shr rax, 0x2d
    rax = t114;

    // 0x14172f091: mov ecx, eax
    rcx = t115;

    // 0x14172f093: and ecx, 0x5bfb
    rcx = t116;

    // 0x14172f0a1: sete al
    rax = t117;

    // 0x14172f0a4: and eax, r10d
    rax = t118;

    // 0x14172f0b1: setb r10b
    r10 = t119;

    // 0x14172f0b5: or r10d, eax
    r10 = t120;

    // 0x14172f0b8: add r9d, edi
    r9 = t121;

    // 0x14172f0bb: neg r9d
    r9 = t122;

    // 0x14172f0c7: sete al
    rax = t123;

    // 0x14172f0ca: and eax, edi
    rax = t124;

    // 0x14172f0d1: seta sil
    rsi = t125;

    // 0x14172f0d5: or esi, eax
    rsi = t126;

    // 0x14172f0d7: add esi, ecx
    rsi = t127;

    // 0x14172f0d9: add r10d, r13d
    r10 = t128;

    // 0x14172f0dc: sub r10d, esi
    r10 = t129;

    // 0x14172f0df: add r10d, 0x22dfd
    r10 = t130;

    // 0x14172f0e6: shl r10, 0x2e
    r10 = t131;

    // 0x14172f0f4: and r11, rax
    r11 = t132;

    // 0x14172f0f7: or r11, r10
    r11 = t133;

    // 0x14172f104: mov rax, qword ptr [rbp - 0x38]
    rax = v3485;

    // 0x14172f108: imul r9, rax
    r9 = t134;

    // 0x14172f116: imul rdx, rax
    rdx = t135;

    // 0x14172f12b: sub rbx, r8
    rbx = v6008;

    // 0x14172f12e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5865;

    // 0x14172f132: add r9, rcx
    r9 = t136;

    // 0x14172f135: mov rax, qword ptr [rbp - 0x10]
    rax = v5896;

    // 0x14172f139: sub r9, rax
    r9 = v6558;

    // 0x14172f13c: sub r9, r8
    r9 = v6568;

    // 0x14172f13f: add rdx, rcx
    rdx = t137;

    // 0x14172f142: sub rdx, rax
    rdx = v6584;

    // 0x14172f145: sub rdx, r8
    rdx = v6592;

    // 0x14172f148: add rax, rdi
    rax = v6540;

    // 0x14172f14b: add rax, r8
    rax = v6608;

    // 0x14172f14e: add rbx, r11
    rbx = t138;

    // 0x14172f151: mov r10, qword ptr [rbp - 0x28]
    r10 = v5345;

    // 0x14172f159: sub r9, rbx
    r9 = v6576;

    // 0x14172f15c: sub rdx, rbx
    rdx = v6600;

    // 0x14172f15f: add rax, rbx
    rax = v6616;

    // 0x14172f162: mov r14, qword ptr [rbp - 0x68]
    r14 = v5456;

    // 0x14172f16a: sub rdx, r9
    rdx = v6646;

    // 0x14172f16d: add rax, r9
    rax = v6654;

    // 0x14172f175: add rax, rdx
    rax = v6676;

    // 0x14172f17c: mov eax, r12d
    rax = t139;

    // 0x14172f17f: and eax, 0xa04a008a
    rax = t140;

    // 0x14172f184: add rax, rax
    rax = t141;

    // 0x14172f18c: add rcx, r12
    rcx = t142;

    // 0x14172f18f: mov rdx, rcx
    rdx = v6728;

    // 0x14172f192: sub rcx, rax
    rcx = t143;

    // 0x14172f19f: mov rsi, r12
    rsi = v5801;

    // 0x14172f1a2: and rsi, r9
    rsi = t144;

    // 0x14172f1a5: and rdx, r9
    rdx = t145;

    // 0x14172f1a8: mov rax, r12
    rax = v5801;

    // 0x14172f1ab: shr rax, 0x22
    rax = t146;

    // 0x14172f1af: mov r8, r12
    r8 = v5801;

    // 0x14172f1b2: shr r8, 0x21
    r8 = t147;

    // 0x14172f1b6: and r8d, 0x2f8de360
    r8 = t148;

    // 0x14172f1bd: and rcx, r9
    rcx = t149;

    // 0x14172f1c5: seta bl
    rbx = t150;

    // 0x14172f1c8: or ebx, r8d
    rbx = t151;

    // 0x14172f1ce: adc eax, 0
    rax = t152;

    // 0x14172f1d1: sub eax, ebx
    rax = t153;

    // 0x14172f1d3: add eax, 0x17c6f1b0
    rax = t154;

    // 0x14172f1d8: shl rax, 0x22
    rax = t155;

    // 0x14172f1dc: or rax, rcx
    rax = t156;

    // 0x14172f1df: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3498;

    // 0x14172f1e3: sub rsi, rax
    rsi = t157;

    // 0x14172f1e6: mov r13, r10
    r13 = v6632;

    // 0x14172f1e9: or r13, qword ptr [rbp - 0x18]
    r13 = v4650;

    // 0x14172f1ed: or r13, r14
    r13 = v6662;

    // 0x14172f1f0: or r13, qword ptr [rbp - 8]
    r13 = v6034;

    // 0x14172f1f4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3511;

    // 0x14172f1f8: mov r9, qword ptr [rbp - 0x30]
    r9 = v5865;

    // 0x14172f204: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5621;

    // 0x14172f208: or r13, rcx
    r13 = v6914;

    // 0x14172f20f: add r13, rax
    r13 = v6864;

    // 0x14172f223: sub rax, r8
    rax = v6941;

    // 0x14172f226: add r8, rdi
    r8 = v6540;

    // 0x14172f22d: add r8, rax
    r8 = v6957;

    // 0x14172f23e: mov r8, qword ptr [rbp - 0x70]
    r8 = v3602;

    // 0x14172f242: mov rsi, r8
    rsi = v6990;

    // 0x14172f245: xor rsi, rax
    rsi = v6988;

    // 0x14172f24c: mov rcx, rsi
    rcx = v7001;

    // 0x14172f253: mov rdx, rsi
    rdx = v7001;

    // 0x14172f267: xor r8, rdi
    r8 = v7030;

    // 0x14172f26e: mov rcx, r8
    rcx = v7039;

    // 0x14172f275: mov r9, r8
    r9 = v7039;

    // 0x14172f2a1: sub r11, r12
    r11 = t158;

    // 0x14172f2a8: add r11, r12
    r11 = v5801;

    // 0x14172f2be: and eax, r12d
    rax = t159;

    // 0x14172f2c1: lea r11d, [rcx + r12]
    r11 = t160;

    // 0x14172f2c5: add eax, eax
    rax = t161;

    // 0x14172f2c7: mov esi, r11d
    rsi = t160;

    // 0x14172f2ca: sub r11d, eax
    r11 = t162;

    // 0x14172f2cd: mov rdi, rcx
    rdi = v7150;

    // 0x14172f2d4: and edi, dword ptr [rbp - 0xb8]
    rdi = t163;

    // 0x14172f2df: and esi, eax
    rsi = t164;

    // 0x14172f2e1: and r11d, eax
    r11 = t165;

    // 0x14172f2ea: mov rdx, rcx
    rdx = v7150;

    // 0x14172f2ed: mov rax, rcx
    rax = v7150;

    // 0x14172f2f8: add r15d, edx
    r15 = t166;

    // 0x14172f300: seta cl
    rcx = t167;

    // 0x14172f309: seta r9b
    r9 = t168;

    // 0x14172f30d: add r15d, ecx
    r15 = t169;

    // 0x14172f310: mov ebx, r15d
    rbx = t169;

    // 0x14172f313: and ebx, r10d
    rbx = t170;

    // 0x14172f316: sub r15d, edi
    r15 = t171;

    // 0x14172f319: sub r15d, r9d
    r15 = t172;

    // 0x14172f31c: and r10d, r15d
    r10 = t173;

    // 0x14172f31f: shl r15, 0x17
    r15 = t174;

    // 0x14172f323: or r11, r15
    r11 = t175;

    // 0x14172f326: mov r8, rax
    r8 = v7230;

    // 0x14172f32d: and r8d, dword ptr [rbp - 0xb0]
    r8 = t176;

    // 0x14172f334: mov rsi, rax
    rsi = v7230;

    // 0x14172f341: seta r15b
    r15 = t177;

    // 0x14172f34f: mov r12, qword ptr [rbp - 0x50]
    r12 = v4067;

    // 0x14172f353: mov r14, qword ptr [rbp - 0xe8]
    r14 = v4202;

    // 0x14172f35e: add edx, ecx
    rdx = t178;

    // 0x14172f368: sete al
    rax = t179;

    // 0x14172f36b: and eax, ecx
    rax = t180;

    // 0x14172f36d: or eax, r15d
    rax = t181;

    // 0x14172f375: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3302;

    // 0x14172f37c: mov r10, qword ptr [rbp - 0x40]
    r10 = v5752;

    // 0x14172f383: mov r10, qword ptr [rbp - 0x10]
    r10 = v6688;

    // 0x14172f38f: mov r10, qword ptr [rbp - 0x60]
    r10 = v6969;

    // 0x14172f397: mov r10, rdx
    r10 = v7468;

    // 0x14172f39a: seta cl
    rcx = t182;

    // 0x14172f39d: add edi, r9d
    rdi = t183;

    // 0x14172f3a0: neg edi
    rdi = t184;

    // 0x14172f3aa: sete dl
    rdx = t185;

    // 0x14172f3ad: and edx, r9d
    rdx = t186;

    // 0x14172f3b0: or edx, ecx
    rdx = t187;

    // 0x14172f3b2: add edx, r8d
    rdx = t188;

    // 0x14172f3b5: add esi, dword ptr [rbp - 0xc0]
    rsi = t189;

    // 0x14172f3bb: add esi, eax
    rsi = t190;

    // 0x14172f3bd: sub esi, edx
    rsi = t191;

    // 0x14172f3c9: and r11, rax
    r11 = t192;

    // 0x14172f3cc: shl rsi, 0x2e
    rsi = t193;

    // 0x14172f3d0: or r11, rsi
    r11 = t194;

    // 0x14172f3dd: imul rax, r11
    rax = t195;

    // 0x14172f3e1: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7129;

    // 0x14172f3e5: sub r11, rdx
    r11 = t196;

    // 0x14172f3e8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5456;

    // 0x14172f3f0: sub rax, rdx
    rax = t197;

    // 0x14172f3f3: add rdx, r11
    rdx = v7639;

    // 0x14172f3f6: sub rax, r11
    rax = v7655;

    // 0x14172f3f9: mov r12, qword ptr [rbp - 0x20]
    r12 = v5621;

    // 0x14172f401: add rax, rdx
    rax = v7663;

    // 0x14172f404: mov r8, r10
    r8 = v7520;

    // 0x14172f40e: mov rax, rcx
    rax = v7649;

    // 0x14172f411: mov rbx, rcx
    rbx = v7649;

    // 0x14172f414: mov r10, qword ptr [rbp - 0x28]
    r10 = v5345;

    // 0x14172f418: or rax, r10
    rax = v7710;

    // 0x14172f41b: mov rcx, rax
    rcx = v7712;

    // 0x14172f41e: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3550;

    // 0x14172f437: add rdx, rdi
    rdx = v7721;

    // 0x14172f444: imul rsi, rdi
    rsi = t198;

    // 0x14172f456: add rdi, rsi
    rdi = v7743;

    // 0x14172f45d: add rdi, rdx
    rdi = v7733;

    // 0x14172f467: mov r14, r8
    r14 = v7693;

    // 0x14172f474: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3091;

    // 0x14172f483: or rdx, qword ptr [rbp - 0x118]
    rdx = v2815;

    // 0x14172f498: mov r13, qword ptr [rbp - 0x88]
    r13 = v3563;

    // 0x14172f4a3: mov r11, qword ptr [rbp - 8]
    r11 = v6034;

    // 0x14172f4a7: or rdx, r11
    rdx = v7808;

    // 0x14172f4c0: add rcx, r8
    rcx = v7821;

    // 0x14172f4cb: add rdx, r9
    rdx = v7858;

    // 0x14172f4ea: add rsi, rdx
    rsi = v7872;

    // 0x14172f4f1: sub rdx, rsi
    rdx = v7862;

    // 0x14172f4f4: mov r8, qword ptr [rbp - 0x30]
    r8 = v7150;

    // 0x14172f4f8: add r8, rdx
    r8 = v7906;

    // 0x14172f4fb: add rdi, rdx
    rdi = v7882;

    // 0x14172f502: sub rdi, r8
    rdi = v7916;

    // 0x14172f512: add rsi, rcx
    rsi = v7846;

    // 0x14172f515: add rsi, r8
    rsi = v7924;

    // 0x14172f51c: add rsi, rdx
    rsi = v7962;

    // 0x14172f526: or rax, r12
    rax = v7679;

    // 0x14172f533: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3122;

    // 0x14172f53a: imul rcx, rdx
    rcx = t199;

    // 0x14172f542: add rcx, rdx
    rcx = v7994;

    // 0x14172f545: mov r12, qword ptr [rbp - 0x70]
    r12 = v3602;

    // 0x14172f549: mov rsi, r12
    rsi = v8012;

    // 0x14172f54c: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3576;

    // 0x14172f553: sub rsi, rdi
    rsi = t200;

    // 0x14172f556: mov rdx, r11
    rdx = v7825;

    // 0x14172f559: or rdx, qword ptr [rbp - 0x18]
    rdx = v4650;

    // 0x14172f56f: imul rdx, rdi
    rdx = t201;

    // 0x14172f573: add rdi, rsi
    rdi = v8016;

    // 0x14172f576: sub rdx, rsi
    rdx = v8052;

    // 0x14172f57d: add rdx, rdi
    rdx = v8056;

    // 0x14172f585: mov r14, r13
    r14 = v7819;

    // 0x14172f58b: mov rbx, r13
    rbx = v7819;

    // 0x14172f59c: mov rax, rdi
    rax = v8111;

    // 0x14172f5aa: mov rsi, r11
    rsi = v8124;

    // 0x14172f5b8: add rsi, r10
    rsi = v8137;

    // 0x14172f5bb: mov r9, rsi
    r9 = v8141;

    // 0x14172f5be: add rsi, rax
    rsi = v8117;

    // 0x14172f5ce: add r15, r15
    r15 = v8161;

    // 0x14172f5db: add rax, rsi
    rax = v8176;

    // 0x14172f5de: mov r8, rax
    r8 = v8178;

    // 0x14172f5e1: sub rax, r15
    rax = v8178;

    // 0x14172f620: mov rbx, rsi
    rbx = v8151;

    // 0x14172f633: mov rsi, r11
    rsi = v8270;

    // 0x14172f644: mov r13, qword ptr [rbp - 0x90]
    r13 = v3302;

    // 0x14172f69c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3589;

    // 0x14172f6a3: imul rax, rcx
    rax = t202;

    // 0x14172f6a7: sub rcx, rsi
    rcx = t203;

    // 0x14172f6aa: mov rdx, qword ptr [rbp - 8]
    rdx = v8028;

    // 0x14172f6b2: add rsi, rdx
    rsi = v8452;

    // 0x14172f6b8: mov r9, qword ptr [rbp - 0x28]
    r9 = v5345;

    // 0x14172f6c0: add rdx, r12
    rdx = v8499;

    // 0x14172f6c3: sub rcx, rdx
    rcx = v8467;

    // 0x14172f6c6: sub rax, rsi
    rax = t204;

    // 0x14172f6c9: lea rdx, [rsi + r12]
    rdx = v8481;

    // 0x14172f6cd: sub rax, r12
    rax = v8519;

    // 0x14172f6d0: mov r10, qword ptr [rbp - 0x68]
    r10 = v5456;

    // 0x14172f6d8: add rdx, rcx
    rdx = v8527;

    // 0x14172f6db: sub rax, rcx
    rax = v8529;

    // 0x14172f6de: mov r11, qword ptr [rbp - 0x20]
    r11 = v5621;

    // 0x14172f6e6: add rax, rdx
    rax = v8543;

    // 0x14172f701: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5054;

    // 0x14172f70c: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5525;

    // 0x14172f713: sub rdx, rax
    rdx = v8600;

    // 0x14172f727: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5650;

    // 0x14172f72e: sub rdx, rax
    rdx = v8624;

    // 0x14172f731: sub rdx, rcx
    rdx = v8626;

    // 0x14172f734: mov rsi, rdx
    rsi = v8634;

    // 0x14172f744: add rax, qword ptr [rbp - 0x98]
    rax = v3472;

    // 0x14172f74b: add rax, rcx
    rax = v8654;

    // 0x14172f75f: add rcx, rdx
    rcx = v8672;

    // 0x14172f773: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4566;

    // 0x14172f796: add rcx, rdx
    rcx = v8717;

    // 0x14172f79e: sub rdx, rcx
    rdx = v8713;

    // 0x14172f7ab: add rsi, rdx
    rsi = v8739;

    // 0x14172f7b3: sub rdx, rsi
    rdx = v8731;

    // 0x14172f7c0: add rdi, rdx
    rdi = v8761;

    // 0x14172f7c7: sub rdx, rdi
    rdx = v8753;

    // 0x14172f7d4: add r8, rdx
    r8 = v8783;

    // 0x14172f7db: sub rdx, r8
    rdx = v8775;

    // 0x14172f7e8: add r9, rdx
    r9 = v8805;

    // 0x14172f7ef: sub rdx, r9
    rdx = v8797;

    // 0x14172f7fc: add r10, rdx
    r10 = v8827;

    // 0x14172f803: add rax, qword ptr [rbp - 0xa0]
    rax = v3537;

    // 0x14172f80a: add rax, rcx
    rax = v8841;

    // 0x14172f80d: add rax, rsi
    rax = v8849;

    // 0x14172f810: add rax, rdi
    rax = v8857;

    // 0x14172f813: add rax, r8
    rax = v8865;

    // 0x14172f816: add rax, r9
    rax = v8873;

    // 0x14172f819: add rax, r10
    rax = v8881;

    // 0x14172f82d: mov r12, r13
    r12 = v8321;

    // 0x14172f837: pop rbp
    rbp = v2057;

    // 0x14043ab0b: mov rsp, r12
    rsp = v8915;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7483;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6927;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7507;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7685;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7765;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7966;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8004;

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
    rdi = v8076;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8565;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fb85: mov rsi, rcx
    rsi = v8943;

    // 0x14000fb92: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14000fb9c: mov r10, r8
    r10 = v8949;

    // 0x14000fb9f: imul r10, r9
    r10 = t205;

    // 0x14000fba3: mov rbx, r10
    rbx = v9085;

    // 0x14000fba6: shr rbx, 0x20
    rbx = t206;

    // 0x14000fbaa: mov rcx, r10
    rcx = v9085;

    // 0x14000fbad: shr rcx, 0x3c
    rcx = t207;

    // 0x14000fbb1: shr rbx, cl
    rbx = t208;

    // 0x14000fbb4: xor rbx, r10
    rbx = t209;

    // 0x14000fbb7: imul rbx, r9
    rbx = t210;

    // 0x14000fbbb: xor rbx, r8
    rbx = t211;

    // 0x14000fbc1: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000fbd4: imul rcx, rbx
    rcx = t212;

    // 0x14000fbe2: xor rdi, r8
    rdi = t213;

    // 0x14000fbe5: xor rdi, rcx
    rdi = t214;

    // 0x14000fbe8: imul rbx, rax
    rbx = t215;

    // 0x14000fbf3: sub rax, rbx
    rax = t216;

    // 0x14000fbf6: mov rcx, rdi
    rcx = v9160;

    // 0x14000fbf9: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t217;
    *(uint8_t*)0x7fff001fee4e = t218;
    *(uint8_t*)0x7fff001fee4d = t219;
    *(uint8_t*)0x7fff001fee4c = t220;
    *(uint8_t*)0x7fff001fee4b = t221;
    *(uint8_t*)0x7fff001fee4a = t222;
    *(uint8_t*)0x7fff001fee49 = t223;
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
    *(uint8_t*)0x7fff001fee77 = t224;
    *(uint8_t*)0x7fff001fee76 = t225;
    *(uint8_t*)0x7fff001fee75 = t226;
    *(uint8_t*)0x7fff001fee74 = t227;
    *(uint8_t*)0x7fff001fee73 = t228;
    *(uint8_t*)0x7fff001fee72 = t229;
    *(uint8_t*)0x7fff001fee71 = t230;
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
    *(uint8_t*)0x7fff001fee97 = t231;
    *(uint8_t*)0x7fff001fee96 = t232;
    *(uint8_t*)0x7fff001fee95 = t233;
    *(uint8_t*)0x7fff001fee94 = t234;
    *(uint8_t*)0x7fff001fee93 = t235;
    *(uint8_t*)0x7fff001fee92 = t236;
    *(uint8_t*)0x7fff001fee91 = t237;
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
    *(uint8_t*)0x7fff001feecf = t238;
    *(uint8_t*)0x7fff001feece = t239;
    *(uint8_t*)0x7fff001feecd = t240;
    *(uint8_t*)0x7fff001feecc = t241;
    *(uint8_t*)0x7fff001feecb = t242;
    *(uint8_t*)0x7fff001feeca = t243;
    *(uint8_t*)0x7fff001feec9 = t244;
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
    *(uint8_t*)0x7fff001fee27 = t245;
    *(uint8_t*)0x7fff001fee26 = t246;
    *(uint8_t*)0x7fff001fee25 = t247;
    *(uint8_t*)0x7fff001fee24 = t248;
    *(uint8_t*)0x7fff001fee23 = t249;
    *(uint8_t*)0x7fff001fee22 = t250;
    *(uint8_t*)0x7fff001fee21 = t251;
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
    *(uint8_t*)0x7fff001fef2f = t252;
    *(uint8_t*)0x7fff001fef2e = t253;
    *(uint8_t*)0x7fff001fef2d = t254;
    *(uint8_t*)0x7fff001fef2c = t255;
    *(uint8_t*)0x7fff001fef2b = t256;
    *(uint8_t*)0x7fff001fef2a = t257;
    *(uint8_t*)0x7fff001fef29 = t258;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t259;
    *(uint8_t*)0x7fff001fef3e = t260;
    *(uint8_t*)0x7fff001fef3d = t261;
    *(uint8_t*)0x7fff001fef3c = t262;
    *(uint8_t*)0x7fff001fef3b = t263;
    *(uint8_t*)0x7fff001fef3a = t264;
    *(uint8_t*)0x7fff001fef39 = t265;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t266;
    *(uint8_t*)0x7fff001fef46 = t267;
    *(uint8_t*)0x7fff001fef45 = t268;
    *(uint8_t*)0x7fff001fef44 = t269;
    *(uint8_t*)0x7fff001fef43 = t270;
    *(uint8_t*)0x7fff001fef42 = t271;
    *(uint8_t*)0x7fff001fef41 = t272;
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
    *(uint8_t*)0x7fff001fef67 = t273;
    *(uint8_t*)0x7fff001fef66 = t274;
    *(uint8_t*)0x7fff001fef65 = t275;
    *(uint8_t*)0x7fff001fef64 = t276;
    *(uint8_t*)0x7fff001fef63 = t277;
    *(uint8_t*)0x7fff001fef62 = t278;
    *(uint8_t*)0x7fff001fef61 = t279;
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
    *(uint8_t*)0x7fff001fef97 = t280;
    *(uint8_t*)0x7fff001fef96 = t281;
    *(uint8_t*)0x7fff001fef95 = t282;
    *(uint8_t*)0x7fff001fef94 = t283;
    *(uint8_t*)0x7fff001fef93 = t284;
    *(uint8_t*)0x7fff001fef92 = t285;
    *(uint8_t*)0x7fff001fef91 = t286;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t287;
    *(uint8_t*)0x7fff001fef9e = t288;
    *(uint8_t*)0x7fff001fef9d = t289;
    *(uint8_t*)0x7fff001fef9c = t290;
    *(uint8_t*)0x7fff001fef9b = t291;
    *(uint8_t*)0x7fff001fef9a = t292;
    *(uint8_t*)0x7fff001fef99 = t293;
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
    *(uint8_t*)0x7fff001fefb7 = t294;
    *(uint8_t*)0x7fff001fefb6 = t295;
    *(uint8_t*)0x7fff001fefb5 = t296;
    *(uint8_t*)0x7fff001fefb4 = t297;
    *(uint8_t*)0x7fff001fefb3 = t298;
    *(uint8_t*)0x7fff001fefb2 = t299;
    *(uint8_t*)0x7fff001fefb1 = t300;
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

    // 0x14039d729: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142574849: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14257485a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14172e563: push rbp
    *(uint8_t*)0x7fff001fee37 = t273;
    *(uint8_t*)0x7fff001fee36 = t274;
    *(uint8_t*)0x7fff001fee35 = t275;
    *(uint8_t*)0x7fff001fee34 = t276;
    *(uint8_t*)0x7fff001fee33 = t277;
    *(uint8_t*)0x7fff001fee32 = t278;
    *(uint8_t*)0x7fff001fee31 = t279;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14172e592: cmp r11, rax
    *(bytes<0>*)<sym> = 0xff7be3d57b6a31a7;

    // 0x14172e598: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2815;

    // 0x14172e5ab: cmp r11, rax
    *(bytes<0>*)<sym> = 0xff7be3d57b6a31a8;

    // 0x14172e5b1: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2845;

    // 0x14172e5f2: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xb801e2047ba10c54;

    // 0x14172e5f8: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2926;

    // 0x14172e601: mov edi, ecx
    *(bytes<0>*)<sym> = t301;

    // 0x14172e603: and edi, edx
    *(bytes<0>*)<sym> = t302;

    // 0x14172e605: lea esi, [rcx + 0x20]
    *(bytes<0>*)<sym> = t303;

    // 0x14172e608: and esi, edx
    *(bytes<0>*)<sym> = t304;

    // 0x14172e611: mov ebx, r8d
    *(bytes<0>*)<sym> = t305;

    // 0x14172e614: and ebx, edx
    *(bytes<0>*)<sym> = t306;

    // 0x14172e616: cmp esi, edi
    *(bytes<0>*)<sym> = t307;

    // 0x14172e618: adc r8d, 0
    *(bytes<0>*)<sym> = t308;

    // 0x14172e61f: and edi, edx
    *(bytes<0>*)<sym> = t309;

    // 0x14172e62c: cmp edi, ebx
    *(bytes<0>*)<sym> = t310;

    // 0x14172e62e: adc ecx, 0
    *(bytes<0>*)<sym> = t311;

    // 0x14172e65f: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x14172e674: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t312;
    *(uint8_t*)0x7fff001fed26 = t313;
    *(uint8_t*)0x7fff001fed25 = t314;
    *(uint8_t*)0x7fff001fed24 = t315;
    *(uint8_t*)0x7fff001fed23 = t316;
    *(uint8_t*)0x7fff001fed22 = t317;
    *(uint8_t*)0x7fff001fed21 = t318;
    *(uint64_t*)0x7fff001fed20 = v3122;

    // 0x14172e67b: movzx edx, cl
    *(bytes<0>*)<sym> = t319;
    *(bytes<0>*)<sym> = t320;

    // 0x14172e700: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t321;
    *(uint8_t*)0x7fff001fee1e = t322;
    *(uint8_t*)0x7fff001fee1d = t323;
    *(uint8_t*)0x7fff001fee1c = t324;
    *(uint8_t*)0x7fff001fee1b = t325;
    *(uint8_t*)0x7fff001fee1a = t326;
    *(uint8_t*)0x7fff001fee19 = t327;
    *(uint64_t*)0x7fff001fee18 = v3137;

    // 0x14172e748: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v3353;

    // 0x14172e78f: cmp r12, rcx
    *(bytes<0>*)<sym> = t328;

    // 0x14172e792: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v3302;

    // 0x14172e79d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x40;
    *(uint8_t*)0x7fff001fed9e = 0xf2;
    *(uint8_t*)0x7fff001fed9d = 0x8e;
    *(uint8_t*)0x7fff001fed9c = 0xdd;
    *(uint8_t*)0x7fff001fed9b = 0xcd;
    *(uint8_t*)0x7fff001fed9a = 0xaf;
    *(uint8_t*)0x7fff001fed99 = 0x8e;
    *(uint64_t*)0x7fff001fed98 = v3472;

    // 0x14172e7a8: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t329;
    *(uint8_t*)0x7fff001fedfe = t330;
    *(uint8_t*)0x7fff001fedfd = t331;
    *(uint8_t*)0x7fff001fedfc = t332;
    *(uint8_t*)0x7fff001fedfb = t333;
    *(uint8_t*)0x7fff001fedfa = t334;
    *(uint8_t*)0x7fff001fedf9 = t335;
    *(uint64_t*)0x7fff001fedf8 = v3485;

    // 0x14172e7b0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t336;
    *(uint8_t*)0x7fff001fedde = t337;
    *(uint8_t*)0x7fff001feddd = t338;
    *(uint8_t*)0x7fff001feddc = t339;
    *(uint8_t*)0x7fff001feddb = t340;
    *(uint8_t*)0x7fff001fedda = t341;
    *(uint8_t*)0x7fff001fedd9 = t342;
    *(uint64_t*)0x7fff001fedd8 = v3498;

    // 0x14172e7b8: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3511;

    // 0x14172e7c3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t343;
    *(uint8_t*)0x7fff001fed6e = t344;
    *(uint8_t*)0x7fff001fed6d = t345;
    *(uint8_t*)0x7fff001fed6c = t346;
    *(uint8_t*)0x7fff001fed6b = t347;
    *(uint8_t*)0x7fff001fed6a = t348;
    *(uint8_t*)0x7fff001fed69 = t349;
    *(uint64_t*)0x7fff001fed68 = v3524;

    // 0x14172e7d1: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3537;

    // 0x14172e7df: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t350;
    *(uint8_t*)0x7fff001fed36 = t351;
    *(uint8_t*)0x7fff001fed35 = t352;
    *(uint8_t*)0x7fff001fed34 = t353;
    *(uint8_t*)0x7fff001fed33 = t354;
    *(uint8_t*)0x7fff001fed32 = t355;
    *(uint8_t*)0x7fff001fed31 = t356;
    *(uint64_t*)0x7fff001fed30 = v3550;

    // 0x14172e7ed: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3563;

    // 0x14172e7fb: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t357;
    *(uint8_t*)0x7fff001fed2e = t358;
    *(uint8_t*)0x7fff001fed2d = t359;
    *(uint8_t*)0x7fff001fed2c = t360;
    *(uint8_t*)0x7fff001fed2b = t361;
    *(uint8_t*)0x7fff001fed2a = t362;
    *(uint8_t*)0x7fff001fed29 = t363;
    *(uint64_t*)0x7fff001fed28 = v3576;

    // 0x14172e809: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t364;
    *(uint8_t*)0x7fff001fed16 = t365;
    *(uint8_t*)0x7fff001fed15 = t366;
    *(uint8_t*)0x7fff001fed14 = t367;
    *(uint8_t*)0x7fff001fed13 = t368;
    *(uint8_t*)0x7fff001fed12 = t369;
    *(uint8_t*)0x7fff001fed11 = t370;
    *(uint64_t*)0x7fff001fed10 = v3589;

    // 0x14172e81c: and eax, r14d
    *(bytes<0>*)<sym> = t371;

    // 0x14172e822: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t372;
    *(uint8_t*)0x7fff001fedee = t373;
    *(uint8_t*)0x7fff001feded = t374;
    *(uint8_t*)0x7fff001fedec = t375;
    *(uint8_t*)0x7fff001fedeb = t376;
    *(uint8_t*)0x7fff001fedea = t377;
    *(uint8_t*)0x7fff001fede9 = t378;
    *(uint64_t*)0x7fff001fede8 = v3609;

    // 0x14172e8d0: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3602;

    // 0x14172e8f6: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3775;

    // 0x14172e952: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14172e960: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3987;

    // 0x14172e994: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x84;
    *(uint8_t*)0x7fff001fede6 = 0x1;
    *(uint8_t*)0x7fff001fede5 = 0xe4;
    *(uint8_t*)0x7fff001fede4 = 0xb9;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x9d;
    *(uint8_t*)0x7fff001fede1 = 0x96;
    *(uint64_t*)0x7fff001fede0 = v4067;

    // 0x14172e9d3: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x45;
    *(uint8_t*)0x7fff001fedb6 = 0x9c;
    *(uint8_t*)0x7fff001fedb5 = 0x79;
    *(uint8_t*)0x7fff001fedb4 = 0x2f;
    *(uint8_t*)0x7fff001fedb3 = 0x63;
    *(uint8_t*)0x7fff001fedb2 = 0x8a;
    *(uint8_t*)0x7fff001fedb1 = 0xd9;
    *(uint64_t*)0x7fff001fedb0 = v3091;

    // 0x14172ea08: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0xfb;
    *(uint64_t*)0x7fff001fed48 = v4202;

    // 0x14172eb3a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x715292d685f7a696;

    // 0x14172eb4a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4566;

    // 0x14172eb8b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4650;

    // 0x14172ec61: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4897;

    // 0x14172ecae: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3f7cfac96bc82c3e;

    // 0x14172eceb: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x8b;
    *(uint8_t*)0x7fff001fed46 = 0xd2;
    *(uint8_t*)0x7fff001fed45 = 0xa8;
    *(uint8_t*)0x7fff001fed44 = 0x2c;
    *(uint8_t*)0x7fff001fed43 = 0xb0;
    *(uint8_t*)0x7fff001fed42 = 0x9f;
    *(uint8_t*)0x7fff001fed41 = 0x58;
    *(uint64_t*)0x7fff001fed40 = v5072;

    // 0x14172edb3: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5054;

    // 0x14172eddb: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5345;

    // 0x14172ee2a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x62b7be39a85fcd00;

    // 0x14172ee40: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5456;

    // 0x14172ee70: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x83;
    *(uint8_t*)0x7fff001fed56 = 0x9e;
    *(uint8_t*)0x7fff001fed55 = 0x2c;
    *(uint8_t*)0x7fff001fed54 = 0x85;
    *(uint8_t*)0x7fff001fed53 = 0xf8;
    *(uint8_t*)0x7fff001fed52 = 0xc1;
    *(uint8_t*)0x7fff001fed51 = 0x62;
    *(uint64_t*)0x7fff001fed50 = v5525;

    // 0x14172eebd: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5621;

    // 0x14172eecc: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x9e;
    *(uint8_t*)0x7fff001fed5e = 0xed;
    *(uint8_t*)0x7fff001fed5d = 0xbe;
    *(uint8_t*)0x7fff001fed5c = 0xb9;
    *(uint8_t*)0x7fff001fed5b = 0x2d;
    *(uint8_t*)0x7fff001fed5a = 0x9a;
    *(uint8_t*)0x7fff001fed59 = 0x95;
    *(uint64_t*)0x7fff001fed58 = v5650;

    // 0x14172ef11: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xa4;
    *(uint8_t*)0x7fff001fedf6 = 0xd6;
    *(uint8_t*)0x7fff001fedf5 = 0x5d;
    *(uint8_t*)0x7fff001fedf4 = 0x5e;
    *(uint8_t*)0x7fff001fedf3 = 0xe4;
    *(uint8_t*)0x7fff001fedf2 = 0xc0;
    *(uint8_t*)0x7fff001fedf1 = 0xb;
    *(uint64_t*)0x7fff001fedf0 = v5752;

    // 0x14172ef26: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xa9;
    *(uint8_t*)0x7fff001fed8e = 0xbe;
    *(uint8_t*)0x7fff001fed8d = 0xac;
    *(uint8_t*)0x7fff001fed8c = 0x38;
    *(uint8_t*)0x7fff001fed8b = 0x2;
    *(uint8_t*)0x7fff001fed8a = 0x44;
    *(uint8_t*)0x7fff001fed89 = 0x2f;
    *(uint64_t*)0x7fff001fed88 = v5780;

    // 0x14172ef7d: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5865;

    // 0x14172ef89: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5896;

    // 0x14172ef9b: and edi, 0xe90ed4
    *(bytes<0>*)<sym> = t379;

    // 0x14172efa3: cmp r8, rcx
    *(bytes<0>*)<sym> = t380;

    // 0x14172efa9: or ebx, edi
    *(bytes<0>*)<sym> = t381;

    // 0x14172efab: cmp rcx, rdx
    *(bytes<0>*)<sym> = t382;

    // 0x14172efae: adc esi, 0
    *(bytes<0>*)<sym> = t383;

    // 0x14172efb1: sub esi, ebx
    *(bytes<0>*)<sym> = t384;

    // 0x14172efb3: add esi, 0x74876a
    *(bytes<0>*)<sym> = t385;

    // 0x14172efd0: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6034;

    // 0x14172efd8: mov ecx, r12d
    *(bytes<0>*)<sym> = t386;

    // 0x14172efe0: and ecx, edi
    *(bytes<0>*)<sym> = t387;

    // 0x14172efe2: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbf = t388;
    *(uint8_t*)0x7fff001fedbe = t389;
    *(uint8_t*)0x7fff001fedbd = t390;
    *(uint8_t*)0x7fff001fedbc = t391;
    *(uint32_t*)0x7fff001fedbc = v6061;

    // 0x14172efe5: mov ecx, r12d
    *(bytes<0>*)<sym> = t386;

    // 0x14172efe8: and ecx, 0x190afb
    *(bytes<0>*)<sym> = t392;

    // 0x14172efee: add ecx, ecx
    *(bytes<0>*)<sym> = t393;

    // 0x14172eff5: lea esi, [r12 + rdx]
    *(bytes<0>*)<sym> = t394;

    // 0x14172eff9: and esi, edi
    *(bytes<0>*)<sym> = t395;

    // 0x14172effb: neg ecx
    *(bytes<0>*)<sym> = t396;

    // 0x14172effd: lea r11d, [r12 + rcx]
    *(bytes<0>*)<sym> = t397;

    // 0x14172f001: add r11d, 0x590afb
    *(bytes<0>*)<sym> = t398;

    // 0x14172f00d: and r11d, ecx
    *(bytes<0>*)<sym> = t399;

    // 0x14172f017: mov edi, r15d
    *(bytes<0>*)<sym> = t400;

    // 0x14172f01a: and edi, ecx
    *(bytes<0>*)<sym> = t401;

    // 0x14172f01c: mov dword ptr [rbp - 0x78], edi
    *(uint8_t*)0x7fff001fedbb = t402;
    *(uint8_t*)0x7fff001fedba = t403;
    *(uint8_t*)0x7fff001fedb9 = t404;
    *(uint8_t*)0x7fff001fedb8 = t405;
    *(uint32_t*)0x7fff001fedb8 = v6152;

    // 0x14172f02c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t406;
    *(uint8_t*)0x7fff001fed7e = t407;
    *(uint8_t*)0x7fff001fed7d = t408;
    *(uint8_t*)0x7fff001fed7c = t409;
    *(uint8_t*)0x7fff001fed7b = t410;
    *(uint8_t*)0x7fff001fed7a = t411;
    *(uint8_t*)0x7fff001fed79 = t412;
    *(uint64_t*)0x7fff001fed78 = v6171;

    // 0x14172f033: mov r9d, ecx
    *(bytes<0>*)<sym> = t413;

    // 0x14172f036: and r9d, 0x4782a3
    *(bytes<0>*)<sym> = t414;

    // 0x14172f040: cmp esi, edx
    *(bytes<0>*)<sym> = t415;

    // 0x14172f048: cmp r11d, esi
    *(bytes<0>*)<sym> = t416;

    // 0x14172f04f: lea esi, [r10 + r15]
    *(bytes<0>*)<sym> = t417;

    // 0x14172f058: lea ecx, [rsi + rax]
    *(bytes<0>*)<sym> = t418;

    // 0x14172f05d: sub ecx, r9d
    *(bytes<0>*)<sym> = t419;

    // 0x14172f060: sub ecx, edi
    *(bytes<0>*)<sym> = t420;

    // 0x14172f06c: and edx, r13d
    *(bytes<0>*)<sym> = t421;

    // 0x14172f06f: and r14d, r13d
    *(bytes<0>*)<sym> = t422;

    // 0x14172f07c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t423;
    *(uint8_t*)0x7fff001fed76 = t424;
    *(uint8_t*)0x7fff001fed75 = t425;
    *(uint8_t*)0x7fff001fed74 = t426;
    *(uint8_t*)0x7fff001fed73 = t427;
    *(uint8_t*)0x7fff001fed72 = t428;
    *(uint8_t*)0x7fff001fed71 = t429;
    *(uint64_t*)0x7fff001fed70 = v6296;

    // 0x14172f08a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t430;
    *(uint8_t*)0x7fff001fed86 = t431;
    *(uint8_t*)0x7fff001fed85 = t432;
    *(uint8_t*)0x7fff001fed84 = t433;
    *(uint8_t*)0x7fff001fed83 = t434;
    *(uint8_t*)0x7fff001fed82 = t435;
    *(uint8_t*)0x7fff001fed81 = t436;
    *(uint64_t*)0x7fff001fed80 = v6318;

    // 0x14172f091: mov ecx, eax
    *(bytes<0>*)<sym> = t437;

    // 0x14172f093: and ecx, 0x5bfb
    *(bytes<0>*)<sym> = t438;

    // 0x14172f09b: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t439;

    // 0x14172f0a4: and eax, r10d
    *(bytes<0>*)<sym> = t440;

    // 0x14172f0af: cmp edx, esi
    *(bytes<0>*)<sym> = t441;

    // 0x14172f0b5: or r10d, eax
    *(bytes<0>*)<sym> = t442;

    // 0x14172f0b8: add r9d, edi
    *(bytes<0>*)<sym> = t443;

    // 0x14172f0bb: neg r9d
    *(bytes<0>*)<sym> = t444;

    // 0x14172f0c0: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t445;

    // 0x14172f0ca: and eax, edi
    *(bytes<0>*)<sym> = t446;

    // 0x14172f0ce: cmp r14d, edx
    *(bytes<0>*)<sym> = t447;

    // 0x14172f0d5: or esi, eax
    *(bytes<0>*)<sym> = t448;

    // 0x14172f0d7: add esi, ecx
    *(bytes<0>*)<sym> = t449;

    // 0x14172f0d9: add r10d, r13d
    *(bytes<0>*)<sym> = t450;

    // 0x14172f0dc: sub r10d, esi
    *(bytes<0>*)<sym> = t451;

    // 0x14172f0df: add r10d, 0x22dfd
    *(bytes<0>*)<sym> = t452;

    // 0x14172f178: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xf0;
    *(uint64_t*)0x7fff001fee20 = v6688;

    // 0x14172f17c: mov eax, r12d
    *(bytes<0>*)<sym> = t386;

    // 0x14172f17f: and eax, 0xa04a008a
    *(bytes<0>*)<sym> = t453;

    // 0x14172f1b6: and r8d, 0x2f8de360
    *(bytes<0>*)<sym> = t454;

    // 0x14172f1c2: cmp rcx, rdx
    *(bytes<0>*)<sym> = t455;

    // 0x14172f1c8: or ebx, r8d
    *(bytes<0>*)<sym> = t456;

    // 0x14172f1cb: cmp rdx, rsi
    *(bytes<0>*)<sym> = t457;

    // 0x14172f1ce: adc eax, 0
    *(bytes<0>*)<sym> = t458;

    // 0x14172f1d1: sub eax, ebx
    *(bytes<0>*)<sym> = t459;

    // 0x14172f1d3: add eax, 0x17c6f1b0
    *(bytes<0>*)<sym> = t460;

    // 0x14172f230: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v6969;

    // 0x14172f29d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xa6;
    *(uint8_t*)0x7fff001fedfe = 0x21;
    *(uint8_t*)0x7fff001fedfd = 0x5f;
    *(uint8_t*)0x7fff001fedfc = 0x75;
    *(uint8_t*)0x7fff001fedfb = 0x76;
    *(uint8_t*)0x7fff001fedfa = 0x61;
    *(uint8_t*)0x7fff001fedf9 = 0xa1;
    *(uint64_t*)0x7fff001fedf8 = v7099;

    // 0x14172f2ab: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t461;
    *(uint8_t*)0x7fff001fedde = t462;
    *(uint8_t*)0x7fff001feddd = t463;
    *(uint8_t*)0x7fff001feddc = t464;
    *(uint8_t*)0x7fff001feddb = t465;
    *(uint8_t*)0x7fff001fedda = t466;
    *(uint8_t*)0x7fff001fedd9 = t467;
    *(uint64_t*)0x7fff001fedd8 = v7129;

    // 0x14172f2be: and eax, r12d
    *(bytes<0>*)<sym> = t468;

    // 0x14172f2c1: lea r11d, [rcx + r12]
    *(bytes<0>*)<sym> = t469;

    // 0x14172f2c5: add eax, eax
    *(bytes<0>*)<sym> = t470;

    // 0x14172f2ca: sub r11d, eax
    *(bytes<0>*)<sym> = t471;

    // 0x14172f2d4: and edi, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t472;

    // 0x14172f2df: and esi, eax
    *(bytes<0>*)<sym> = t473;

    // 0x14172f2e1: and r11d, eax
    *(bytes<0>*)<sym> = t474;

    // 0x14172f2f0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x8b;
    *(uint8_t*)0x7fff001fee06 = 0x7f;
    *(uint8_t*)0x7fff001fee05 = 0x71;
    *(uint8_t*)0x7fff001fee04 = 0xe0;
    *(uint8_t*)0x7fff001fee03 = 0xa8;
    *(uint8_t*)0x7fff001fee02 = 0xd9;
    *(uint8_t*)0x7fff001fee01 = 0xa;
    *(uint64_t*)0x7fff001fee00 = v7150;

    // 0x14172f2f8: add r15d, edx
    *(bytes<0>*)<sym> = t475;

    // 0x14172f2fd: cmp dword ptr [rbp - 0x74], esi
    *(bytes<0>*)<sym> = t476;

    // 0x14172f306: cmp r11d, esi
    *(bytes<0>*)<sym> = t477;

    // 0x14172f30d: add r15d, ecx
    *(bytes<0>*)<sym> = t478;

    // 0x14172f313: and ebx, r10d
    *(bytes<0>*)<sym> = t479;

    // 0x14172f316: sub r15d, edi
    *(bytes<0>*)<sym> = t480;

    // 0x14172f319: sub r15d, r9d
    *(bytes<0>*)<sym> = t481;

    // 0x14172f31c: and r10d, r15d
    *(bytes<0>*)<sym> = t482;

    // 0x14172f32d: and r8d, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t483;

    // 0x14172f33e: cmp dword ptr [rbp - 0x78], ebx
    *(bytes<0>*)<sym> = t484;

    // 0x14172f35a: mov qword ptr [rax + r12], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v7399;

    // 0x14172f35e: add edx, ecx
    *(bytes<0>*)<sym> = t485;

    // 0x14172f362: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t486;

    // 0x14172f36b: and eax, ecx
    *(bytes<0>*)<sym> = t487;

    // 0x14172f36d: or eax, r15d
    *(bytes<0>*)<sym> = t488;

    // 0x14172f372: cmp r10d, ebx
    *(bytes<0>*)<sym> = t489;

    // 0x14172f380: mov qword ptr [rdx], r10
    *(uint8_t*)0x7fff001fee47 = 0xa4;
    *(uint8_t*)0x7fff001fee46 = 0xd6;
    *(uint8_t*)0x7fff001fee45 = 0x5d;
    *(uint8_t*)0x7fff001fee44 = 0x5e;
    *(uint8_t*)0x7fff001fee43 = 0xe4;
    *(uint8_t*)0x7fff001fee42 = 0xc0;
    *(uint8_t*)0x7fff001fee41 = 0xb;
    *(uint64_t*)0x7fff001fee40 = v7470;

    // 0x14172f387: mov qword ptr [rdx + 8], r10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v7483;

    // 0x14172f38b: mov qword ptr [rdx + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t490;
    *(uint8_t*)0x7fff001fee76 = t491;
    *(uint8_t*)0x7fff001fee75 = t492;
    *(uint8_t*)0x7fff001fee74 = t493;
    *(uint8_t*)0x7fff001fee73 = t494;
    *(uint8_t*)0x7fff001fee72 = t495;
    *(uint8_t*)0x7fff001fee71 = t496;
    *(uint64_t*)0x7fff001fee70 = v6927;

    // 0x14172f393: mov qword ptr [rdx + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xf0;
    *(uint64_t*)0x7fff001fee88 = v7507;

    // 0x14172f39d: add edi, r9d
    *(bytes<0>*)<sym> = t497;

    // 0x14172f3a0: neg edi
    *(bytes<0>*)<sym> = t498;

    // 0x14172f3a4: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t499;

    // 0x14172f3ad: and edx, r9d
    *(bytes<0>*)<sym> = t500;

    // 0x14172f3b0: or edx, ecx
    *(bytes<0>*)<sym> = t501;

    // 0x14172f3b2: add edx, r8d
    *(bytes<0>*)<sym> = t502;

    // 0x14172f3b5: add esi, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t503;

    // 0x14172f3bb: add esi, eax
    *(bytes<0>*)<sym> = t504;

    // 0x14172f3bd: sub esi, edx
    *(bytes<0>*)<sym> = t505;

    // 0x14172f407: mov qword ptr [r10 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t506;
    *(uint8_t*)0x7fff001feece = t507;
    *(uint8_t*)0x7fff001feecd = t508;
    *(uint8_t*)0x7fff001feecc = t509;
    *(uint8_t*)0x7fff001feecb = t510;
    *(uint8_t*)0x7fff001feeca = t511;
    *(uint8_t*)0x7fff001feec9 = t512;
    *(uint64_t*)0x7fff001feec8 = v7685;

    // 0x14172f460: mov qword ptr [r8 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t513;
    *(uint8_t*)0x7fff001fef2e = t514;
    *(uint8_t*)0x7fff001fef2d = t515;
    *(uint8_t*)0x7fff001fef2c = t516;
    *(uint8_t*)0x7fff001fef2b = t517;
    *(uint8_t*)0x7fff001fef2a = t518;
    *(uint8_t*)0x7fff001fef29 = t519;
    *(uint64_t*)0x7fff001fef28 = v7765;

    // 0x14172f51f: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7966;

    // 0x14172f55d: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8028;

    // 0x14172f63d: cmp r10, r9
    *(bytes<0>*)<sym> = v8137;

    // 0x14172f64b: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t520;
    *(uint8_t*)0x7fff001fef3e = t521;
    *(uint8_t*)0x7fff001fef3d = t522;
    *(uint8_t*)0x7fff001fef3c = t523;
    *(uint8_t*)0x7fff001fef3b = t524;
    *(uint8_t*)0x7fff001fef3a = t525;
    *(uint8_t*)0x7fff001fef39 = t526;
    *(uint64_t*)0x7fff001fef38 = v8004;

    // 0x14172f652: cmp r11, r9
    *(bytes<0>*)<sym> = v8270;

    // 0x14172f658: mov qword ptr [r13 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t527;
    *(uint8_t*)0x7fff001fef9e = t528;
    *(uint8_t*)0x7fff001fef9d = t529;
    *(uint8_t*)0x7fff001fef9c = t530;
    *(uint8_t*)0x7fff001fef9b = t531;
    *(uint8_t*)0x7fff001fef9a = t532;
    *(uint8_t*)0x7fff001fef99 = t533;
    *(uint64_t*)0x7fff001fef98 = v8076;

    // 0x14172f677: cmp r8, rbx
    *(bytes<0>*)<sym> = v8288;

    // 0x14172f67f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14172f6e9: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x99;
    *(uint8_t*)0x7fff001fefb6 = 0x5e;
    *(uint8_t*)0x7fff001fefb5 = 0xc9;
    *(uint8_t*)0x7fff001fefb4 = 0x3b;
    *(uint8_t*)0x7fff001fefb3 = 0xe2;
    *(uint8_t*)0x7fff001fefb2 = 0xf7;
    *(uint8_t*)0x7fff001fefb1 = 0x25;
    *(uint64_t*)0x7fff001fefb0 = v8565;

    // 0x14172f762: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8684;

    // 0x14043ab0e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xab;
    *(uint64_t*)0x7fff001fee38 = 0x14043ab13;

    // 0x14043ab1b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xab;
    *(uint64_t*)0x7fff001feff8 = 0x14043ab1f;

    // 0x14000fb7c: push r14
    *(uint8_t*)0x7fff001feff7 = t534;
    *(uint8_t*)0x7fff001feff6 = t535;
    *(uint8_t*)0x7fff001feff5 = t536;
    *(uint8_t*)0x7fff001feff4 = t537;
    *(uint8_t*)0x7fff001feff3 = t538;
    *(uint8_t*)0x7fff001feff2 = t539;
    *(uint8_t*)0x7fff001feff1 = t540;
    *(uint64_t*)0x7fff001feff0 = v8955;

    // 0x14000fb7e: push rsi
    *(uint8_t*)0x7fff001fefef = t541;
    *(uint8_t*)0x7fff001fefee = t542;
    *(uint8_t*)0x7fff001fefed = t543;
    *(uint8_t*)0x7fff001fefec = t544;
    *(uint8_t*)0x7fff001fefeb = t545;
    *(uint8_t*)0x7fff001fefea = t546;
    *(uint8_t*)0x7fff001fefe9 = t547;
    *(uint64_t*)0x7fff001fefe8 = v8963;

    // 0x14000fb7f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t548;
    *(uint8_t*)0x7fff001fefe6 = t549;
    *(uint8_t*)0x7fff001fefe5 = t550;
    *(uint8_t*)0x7fff001fefe4 = t551;
    *(uint8_t*)0x7fff001fefe3 = t552;
    *(uint8_t*)0x7fff001fefe2 = t553;
    *(uint8_t*)0x7fff001fefe1 = t554;
    *(uint64_t*)0x7fff001fefe0 = v8995;

    // 0x14000fb80: push rbx
    *(uint8_t*)0x7fff001fefdf = t555;
    *(uint8_t*)0x7fff001fefde = t556;
    *(uint8_t*)0x7fff001fefdd = t557;
    *(uint8_t*)0x7fff001fefdc = t558;
    *(uint8_t*)0x7fff001fefdb = t559;
    *(uint8_t*)0x7fff001fefda = t560;
    *(uint8_t*)0x7fff001fefd9 = t561;
    *(uint64_t*)0x7fff001fefd8 = v8993;

    // 0x14000fbbe: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff087 = 0x99;
    *(uint8_t*)0x7fff001ff086 = 0x5e;
    *(uint8_t*)0x7fff001ff085 = 0xc9;
    *(uint8_t*)0x7fff001ff084 = 0x3b;
    *(uint8_t*)0x7fff001ff083 = 0xe2;
    *(uint8_t*)0x7fff001ff082 = 0xf7;
    *(uint8_t*)0x7fff001ff081 = 0x25;
    *(uint64_t*)0x7fff001ff080 = v8999;

    // 0x14000fbf9: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14000fbfb;

    // 0x769a6f25bf695c28: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t562;
    *(uint8_t*)0x769a6f25bf695c28 = t562;

    // 0x769a6f25bf695c2a: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t563;
    *(uint8_t*)0x769a6f25bf695c28 = t563;

    // 0x769a6f25bf695c2c: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t564;
    *(uint8_t*)0x769a6f25bf695c28 = t564;

    // 0x769a6f25bf695c2e: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t565;
    *(uint8_t*)0x769a6f25bf695c28 = t565;

    // 0x769a6f25bf695c30: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t566;
    *(uint8_t*)0x769a6f25bf695c28 = t566;

    // 0x769a6f25bf695c32: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t567;
    *(uint8_t*)0x769a6f25bf695c28 = t567;

    // 0x769a6f25bf695c34: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t568;
    *(uint8_t*)0x769a6f25bf695c28 = t568;

    // 0x769a6f25bf695c36: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t569;
    *(uint8_t*)0x769a6f25bf695c28 = t569;

    // 0x769a6f25bf695c38: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t570;
    *(uint8_t*)0x769a6f25bf695c28 = t570;

    // 0x769a6f25bf695c3a: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t571;
    *(uint8_t*)0x769a6f25bf695c28 = t571;

    // 0x769a6f25bf695c3c: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t572;
    *(uint8_t*)0x769a6f25bf695c28 = t572;

    // 0x769a6f25bf695c3e: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t573;
    *(uint8_t*)0x769a6f25bf695c28 = t573;

    // 0x769a6f25bf695c40: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t574;
    *(uint8_t*)0x769a6f25bf695c28 = t574;

    // 0x769a6f25bf695c42: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t575;
    *(uint8_t*)0x769a6f25bf695c28 = t575;

    // 0x769a6f25bf695c44: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t576;
    *(uint8_t*)0x769a6f25bf695c28 = t576;

    // 0x769a6f25bf695c46: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t577;
    *(uint8_t*)0x769a6f25bf695c28 = t577;

    // 0x769a6f25bf695c48: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t578;
    *(uint8_t*)0x769a6f25bf695c28 = t578;

    // 0x769a6f25bf695c4a: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t579;
    *(uint8_t*)0x769a6f25bf695c28 = t579;

    // 0x769a6f25bf695c4c: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t580;
    *(uint8_t*)0x769a6f25bf695c28 = t580;

    // 0x769a6f25bf695c4e: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t581;
    *(uint8_t*)0x769a6f25bf695c28 = t581;

    // 0x769a6f25bf695c50: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t582;
    *(uint8_t*)0x769a6f25bf695c28 = t582;

    // 0x769a6f25bf695c52: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t583;
    *(uint8_t*)0x769a6f25bf695c28 = t583;

    // 0x769a6f25bf695c54: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t584;
    *(uint8_t*)0x769a6f25bf695c28 = t584;

    // 0x769a6f25bf695c56: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t585;
    *(uint8_t*)0x769a6f25bf695c28 = t585;

    // 0x769a6f25bf695c58: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t586;
    *(uint8_t*)0x769a6f25bf695c28 = t586;

    // 0x769a6f25bf695c5a: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t587;
    *(uint8_t*)0x769a6f25bf695c28 = t587;

    // 0x769a6f25bf695c5c: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t588;
    *(uint8_t*)0x769a6f25bf695c28 = t588;

    // 0x769a6f25bf695c5e: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t589;
    *(uint8_t*)0x769a6f25bf695c28 = t589;

    // 0x769a6f25bf695c60: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t590;
    *(uint8_t*)0x769a6f25bf695c28 = t590;

    // 0x769a6f25bf695c62: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t591;
    *(uint8_t*)0x769a6f25bf695c28 = t591;

    // 0x769a6f25bf695c64: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t592;
    *(uint8_t*)0x769a6f25bf695c28 = t592;

    // 0x769a6f25bf695c66: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t593;
    *(uint8_t*)0x769a6f25bf695c28 = t593;

    // 0x769a6f25bf695c68: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t594;
    *(uint8_t*)0x769a6f25bf695c28 = t594;

    // 0x769a6f25bf695c6a: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t595;
    *(uint8_t*)0x769a6f25bf695c28 = t595;

    // 0x769a6f25bf695c6c: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t596;
    *(uint8_t*)0x769a6f25bf695c28 = t596;

    // 0x769a6f25bf695c6e: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t597;
    *(uint8_t*)0x769a6f25bf695c28 = t597;

    // 0x769a6f25bf695c70: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t598;
    *(uint8_t*)0x769a6f25bf695c28 = t598;

    // 0x769a6f25bf695c72: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t599;
    *(uint8_t*)0x769a6f25bf695c28 = t599;

    // 0x769a6f25bf695c74: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t600;
    *(uint8_t*)0x769a6f25bf695c28 = t600;

    // 0x769a6f25bf695c76: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t601;
    *(uint8_t*)0x769a6f25bf695c28 = t601;

    // 0x769a6f25bf695c78: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t602;
    *(uint8_t*)0x769a6f25bf695c28 = t602;

    // 0x769a6f25bf695c7a: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t603;
    *(uint8_t*)0x769a6f25bf695c28 = t603;

    // 0x769a6f25bf695c7c: add byte ptr [rax], al
    *(uint8_t*)0x769a6f25bf695c28 = t604;
    *(uint8_t*)0x769a6f25bf695c28 = t604;
```
