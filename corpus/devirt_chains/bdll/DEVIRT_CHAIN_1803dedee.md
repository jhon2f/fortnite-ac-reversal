# Devirtualized pseudocode — chain bdll_1803dedee

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dedee` |
| seed | `0x140869e4d5e8b211` |
| insns_emulated | `3555` |
| expected_insns | `837` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b0d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 858 |
| raw mem_writes | 6362 |
| stmts after lifting | 2134 |
| constant-only writes before fold | 1048 |
| constant-only writes after fold  | 1048 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 552 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x2
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b0f
```

## CSE common sub-expressions

```
    t1 = (v2846 - v2831)
    t2 = (v2848 - v2837)
    t3 = (v2875 + v2867)
    t4 = concat(extract<63:8>(v2054), 0x0)
    t5 = (v2837 + v2831)
    t6 = (v3084 ^ v3082)
    t7 = (v3086 * v3082)
    t8 = (v3097 >> 0x3c)
    t9 = (v3106 >> 0x20)
   t10 = (v3108 >> (zext<64>(extract<7:0>(v3099)) & 0x3f))
   t11 = (v3124 ^ v3122)
   t12 = (v3128 * v3122)
   t13 = (v3139 >> 0x3c)
   t14 = (v3148 >> 0x20)
   t15 = (v3150 >> (zext<64>(extract<7:0>(v3141)) & 0x3f))
   t16 = (v3115 ^ v3093)
   t17 = (v3164 * v3082)
   t18 = (v3157 ^ v3135)
   t19 = (v3175 * v3122)
   t20 = (v3188 ^ v3186)
   t21 = (v3190 * v3186)
   t22 = (v3201 >> 0x3c)
   t23 = (v3210 >> 0x20)
   t24 = (v3212 >> (zext<64>(extract<7:0>(v3203)) & 0x3f))
   t25 = (v3219 ^ v3197)
   t26 = (v3226 * v3186)
   t27 = (v3233 ^ v3171)
   t28 = (v3246 ^ v3244)
   t29 = (v3259 * v3244)
   t30 = (v3270 >> 0x3c)
   t31 = (v3279 >> 0x20)
   t32 = (v3281 >> (zext<64>(extract<7:0>(v3272)) & 0x3f))
   t33 = (v3295 ^ v3237)
   t34 = (v3288 ^ v3266)
   t35 = (v3304 * v3244)
   t36 = (v3311 ^ v3171)
   t37 = (v3322 ^ v3315)
   t38 = (v3182 ^ v3171)
   t39 = (v3349 + v3331)
   t40 = (v3324 | v3297)
   t41 = concat(0x0, ((v3371 == 1) ? 0x1 : 0x0))
   t42 = (v3377 ^ v3375)
   t43 = (v3379 * v3375)
   t44 = (v3390 >> 0x3c)
   t45 = (v3399 >> 0x20)
   t46 = (v3401 >> (zext<64>(extract<7:0>(v3392)) & 0x3f))
   t47 = (v3408 ^ v3386)
   t48 = (v3415 * v3375)
   t49 = (v3422 ^ v3171)
   t50 = concat(0x0, ((v3441 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3447)
   t52 = (v3351 * v3455)
   t53 = (v3849 - v3668)
   t54 = (v3859 + v3851)
   t55 = (v3877 ^ v3875)
   t56 = (v3881 * v3875)
   t57 = (v3892 >> 0x3c)
   t58 = (v3901 >> 0x20)
   t59 = (v3903 >> (zext<64>(extract<7:0>(v3894)) & 0x3f))
   t60 = (v3910 ^ v3888)
   t61 = (v3925 * v3875)
   t62 = (v3938 ^ v3936)
   t63 = (v3942 * v3936)
   t64 = (v3953 >> 0x3c)
   t65 = (v3962 >> 0x20)
   t66 = (v3964 >> (zext<64>(extract<7:0>(v3955)) & 0x3f))
   t67 = (v3971 ^ v3949)
   t68 = (v3978 * v3936)
   t69 = (v4024 - v3917)
   t70 = (v3932 ^ v3985)
   t71 = (v4045 ^ v4038)
   t72 = concat(0x0, ((v4059 == 0) ? 0x1 : 0x0))
   t73 = (v4076 ^ v4074)
   t74 = (v4078 * v4074)
   t75 = (v4089 >> 0x3c)
   t76 = (v4098 >> 0x20)
   t77 = (v4100 >> (zext<64>(extract<7:0>(v4091)) & 0x3f))
   t78 = (v4107 ^ v4085)
   t79 = (v4114 * v4074)
   t80 = (v4121 ^ v3985)
   t81 = (v4132 ^ v4125)
   t82 = concat(0x0, ((v4146 == 0) ? 0x1 : 0x0))
   t83 = (v4163 ^ v4161)
   t84 = (v4178 * v4161)
   t85 = (v4189 >> 0x3c)
   t86 = (v4198 >> 0x20)
   t87 = (v4200 >> (zext<64>(extract<7:0>(v4191)) & 0x3f))
   t88 = (v4207 ^ v4185)
   t89 = (v4214 * v4161)
   t90 = (v4221 ^ v3985)
   t91 = (v4232 ^ v4225)
   t92 = concat(0x0, ((v4246 == 0) ? 0x1 : 0x0))
   t93 = (v4141 | v4054)
   t94 = (v4261 | v4241)
   t95 = concat(0x0, ((v4280 == 1) ? 0x1 : 0x0))
   t96 = (v4288 ^ v4286)
   t97 = (v4290 * v4286)
   t98 = (v4301 >> 0x3c)
   t99 = (v4310 >> 0x20)
  t100 = (v4312 >> (zext<64>(extract<7:0>(v4303)) & 0x3f))
  t101 = zext<?>(v4326)
  t102 = (v4319 ^ v4297)
  t103 = (v4345 * v4286)
  t104 = (v4352 ^ v3985)
  t105 = (v4374 - v3917)
  t106 = (v4376 - v4034)
  t107 = (v4432 + v4384)
  t108 = (v4434 * v4327)
  t109 = (v4034 + v4442)
  t110 = (v4446 + v3917)
  t111 = (v4495 - v4485)
  t112 = (v4881 - v3917)
  t113 = (v4883 - v4472)
  t114 = (v4891 - v4448)
  t115 = (v4957 + v4907)
  t116 = (v5402 - v3917)
  t117 = (v5404 - v4034)
  t118 = (v5412 - v4442)
  t119 = (v5446 + v5438)
  t120 = (v3917 + v5123)
  t121 = (v5456 + v4446)
  t122 = (v5488 + v5480)
  t123 = (v5536 - v5538)
  t124 = (v5540 * v5604)
  t125 = (v5611 + v5538)
  t126 = (v5638 * v5604)
  t127 = (v5671 - v5669)
  t128 = (v5673 * v5604)
  t129 = (v5681 + v5669)
  t130 = (v5706 - v5704)
  t131 = (v5708 * v5604)
  t132 = (v5716 + v5704)
  t133 = (v5747 * v3448)
  t134 = (v5759 - v5749)
  t135 = (v5739 - v5749)
  t136 = (v5749 + v5214)
  t137 = (v5561 | v4011)
  t138 = (v5823 * v5807)
  t139 = (v5799 + v5830)
  t140 = (v5815 - v5830)
  t141 = (v5807 - v5830)
  t142 = (v5527 + v2831)
  t143 = (v5900 - v5890)
  t144 = (v5916 - v5914)
  t145 = (v5918 * v5557)
  t146 = (v5214 - v5890)
  t147 = (v6142 + v6134)
  t148 = (v6134 - v5890)
  t149 = (v6158 + v6124)
  t150 = (v6166 - v5926)
  t151 = (v5914 + v5926)
  t152 = (v6150 - v5926)
  t153 = (v5898 - v6204)
  t154 = (v6250 + v6242)
  t155 = (v6287 + v3331)
  t156 = (v6289 * v3448)
  t157 = (v6305 + v6297)
  t158 = (v6323 - v6313)
  t159 = (v6339 - v6337)
  t160 = (v6341 * v6349)
  t161 = (v6355 + v6351)
  t162 = (v6371 - v6363)
  t163 = (v5216 - v6313)
  t164 = (v6337 + v6351)
  t165 = (v6389 - v6351)
  t166 = (v6321 - v6417)
  t167 = (v6453 + v6445)
  t168 = (v6471 + v6463)
  t169 = (v6506 | v4248)
  t170 = (v6513 | v4148)
  t171 = (v6534 * v6527)
  t172 = (v6542 * v6540)
  t173 = (v6550 + v6544)
  t174 = (v6566 + v6536)
  t175 = (v6601 - v6599)
  t176 = (v6611 + v6603)
  t177 = (v6613 * v6349)
  t178 = (v6621 + v6599)
  t179 = (v6633 - v6625)
  t180 = (v6643 + v6635)
  t181 = (v5395 - v6625)
  t182 = (v6673 + v6665)
  t183 = (v6625 + v5123)
  t184 = (v6703 + v6695)
  t185 = (v6732 * v6734)
  t186 = (v6740 * v6734)
  t187 = (v6742 + v6746)
  t188 = (v6762 + v6754)
  t189 = (v6754 - v6772)
  t190 = (v6784 + v6776)
  t191 = (v6786 * v6349)
  t192 = (v6776 - v6794)
  t193 = (v6806 + v6798)
  t194 = (v6746 + v6820)
  t195 = (v6848 + v6840)
  t196 = (v6736 + v5149)
  t197 = (v6870 + v6772)
  t198 = (v6878 + v6794)
  t199 = (v6918 + v6910)
  t200 = (v6920 + v5504)
  t201 = (v7156 * v7154)
  t202 = (v7162 >> 0x20)
  t203 = (v7171 >> 0x3c)
  t204 = (v7164 >> (zext<64>(extract<7:0>(v7173)) & 0x3f))
  t205 = (v7158 ^ v7180)
  t206 = (v7218 * v7154)
  t207 = (v7225 ^ v6992)
  t208 = (v7280 * v7229)
  t209 = (v7286 ^ v7282)
  t210 = zext<?>(v7308)
  t211 = (v7318 * v7229)
  t212 = (v7324 ^ v7320)
  t213 = (((~(v7373) & ~(v7377)) == 1) ? v7326 : v7369)
  t214 = (v7381 * v7229)
  t215 = (v7387 ^ v6992)
  t216 = (v7400 ^ v7383)
  t217 = (v7414 * v7229)
  t218 = (v7420 - v7416)
  t219 = extract<63:56>(v2059)
  t220 = extract<55:48>(v2059)
  t221 = extract<47:40>(v2059)
  t222 = extract<39:32>(v2059)
  t223 = extract<31:24>(v2059)
  t224 = extract<23:16>(v2059)
  t225 = extract<15:8>(v2059)
  t226 = extract<63:56>(v2050)
  t227 = extract<55:48>(v2050)
  t228 = extract<47:40>(v2050)
  t229 = extract<39:32>(v2050)
  t230 = extract<31:24>(v2050)
  t231 = extract<23:16>(v2050)
  t232 = extract<15:8>(v2050)
  t233 = extract<63:56>(v2056)
  t234 = extract<55:48>(v2056)
  t235 = extract<47:40>(v2056)
  t236 = extract<39:32>(v2056)
  t237 = extract<31:24>(v2056)
  t238 = extract<23:16>(v2056)
  t239 = extract<15:8>(v2056)
  t240 = extract<63:56>(v2048)
  t241 = extract<55:48>(v2048)
  t242 = extract<47:40>(v2048)
  t243 = extract<39:32>(v2048)
  t244 = extract<31:24>(v2048)
  t245 = extract<23:16>(v2048)
  t246 = extract<15:8>(v2048)
  t247 = extract<63:56>(v2049)
  t248 = extract<55:48>(v2049)
  t249 = extract<47:40>(v2049)
  t250 = extract<39:32>(v2049)
  t251 = extract<31:24>(v2049)
  t252 = extract<23:16>(v2049)
  t253 = extract<15:8>(v2049)
  t254 = extract<63:56>(v2055)
  t255 = extract<55:48>(v2055)
  t256 = extract<47:40>(v2055)
  t257 = extract<39:32>(v2055)
  t258 = extract<31:24>(v2055)
  t259 = extract<23:16>(v2055)
  t260 = extract<15:8>(v2055)
  t261 = extract<63:56>(v2054)
  t262 = extract<55:48>(v2054)
  t263 = extract<47:40>(v2054)
  t264 = extract<39:32>(v2054)
  t265 = extract<31:24>(v2054)
  t266 = extract<23:16>(v2054)
  t267 = extract<15:8>(v2054)
  t268 = extract<63:56>(v2051)
  t269 = extract<55:48>(v2051)
  t270 = extract<47:40>(v2051)
  t271 = extract<39:32>(v2051)
  t272 = extract<31:24>(v2051)
  t273 = extract<23:16>(v2051)
  t274 = extract<15:8>(v2051)
  t275 = extract<63:56>(v2247)
  t276 = extract<55:48>(v2247)
  t277 = extract<47:40>(v2247)
  t278 = extract<39:32>(v2247)
  t279 = extract<31:24>(v2247)
  t280 = extract<23:16>(v2247)
  t281 = extract<15:8>(v2247)
  t282 = extract<63:56>(v2058)
  t283 = extract<55:48>(v2058)
  t284 = extract<47:40>(v2058)
  t285 = extract<39:32>(v2058)
  t286 = extract<31:24>(v2058)
  t287 = extract<23:16>(v2058)
  t288 = extract<15:8>(v2058)
  t289 = extract<63:56>(v2053)
  t290 = extract<55:48>(v2053)
  t291 = extract<47:40>(v2053)
  t292 = extract<39:32>(v2053)
  t293 = extract<31:24>(v2053)
  t294 = extract<23:16>(v2053)
  t295 = extract<15:8>(v2053)
  t296 = extract<63:56>(v2057)
  t297 = extract<55:48>(v2057)
  t298 = extract<47:40>(v2057)
  t299 = extract<39:32>(v2057)
  t300 = extract<31:24>(v2057)
  t301 = extract<23:16>(v2057)
  t302 = extract<15:8>(v2057)
  t303 = extract<63:56>(v2831)
  t304 = extract<55:48>(v2831)
  t305 = extract<47:40>(v2831)
  t306 = extract<39:32>(v2831)
  t307 = extract<31:24>(v2831)
  t308 = extract<23:16>(v2831)
  t309 = extract<15:8>(v2831)
  t310 = extract<63:56>(v2975)
  t311 = extract<55:48>(v2975)
  t312 = extract<47:40>(v2975)
  t313 = extract<39:32>(v2975)
  t314 = extract<31:24>(v2975)
  t315 = extract<23:16>(v2975)
  t316 = extract<15:8>(v2975)
  t317 = extract<63:56>(v3126)
  t318 = extract<55:48>(v3126)
  t319 = extract<47:40>(v3126)
  t320 = extract<39:32>(v3126)
  t321 = extract<31:24>(v3126)
  t322 = extract<23:16>(v3126)
  t323 = extract<15:8>(v3126)
  t324 = extract<63:56>(v3331)
  t325 = extract<55:48>(v3331)
  t326 = extract<47:40>(v3331)
  t327 = extract<39:32>(v3331)
  t328 = extract<31:24>(v3331)
  t329 = extract<23:16>(v3331)
  t330 = extract<15:8>(v3331)
  t331 = (v3426 - v3433)
  t332 = (extract<31:0>(v3445) & extract<31:0>(v3373))
  t333 = extract<63:56>(v3448)
  t334 = extract<55:48>(v3448)
  t335 = extract<47:40>(v3448)
  t336 = extract<39:32>(v3448)
  t337 = extract<31:24>(v3447)
  t338 = extract<23:16>(v3447)
  t339 = extract<15:8>(v3447)
  t340 = extract<63:56>(v3940)
  t341 = extract<55:48>(v3940)
  t342 = extract<47:40>(v3940)
  t343 = extract<39:32>(v3940)
  t344 = extract<31:24>(v3940)
  t345 = extract<23:16>(v3940)
  t346 = extract<15:8>(v3940)
  t347 = (extract<31:0>(v4284) & 0x1)
  t348 = extract<63:56>(v4327)
  t349 = extract<55:48>(v4327)
  t350 = extract<47:40>(v4327)
  t351 = extract<39:32>(v4327)
  t352 = extract<31:24>(v4326)
  t353 = extract<23:16>(v4326)
  t354 = extract<15:8>(v4326)
  t355 = extract<63:56>(v4356)
  t356 = extract<55:48>(v4356)
  t357 = extract<47:40>(v4356)
  t358 = extract<39:32>(v4356)
  t359 = extract<31:24>(v4356)
  t360 = extract<23:16>(v4356)
  t361 = extract<15:8>(v4356)
  t362 = extract<63:56>(v4442)
  t363 = extract<55:48>(v4442)
  t364 = extract<47:40>(v4442)
  t365 = extract<39:32>(v4442)
  t366 = extract<31:24>(v4442)
  t367 = extract<23:16>(v4442)
  t368 = extract<15:8>(v4442)
  t369 = extract<63:56>(v4446)
  t370 = extract<55:48>(v4446)
  t371 = extract<47:40>(v4446)
  t372 = extract<39:32>(v4446)
  t373 = extract<31:24>(v4446)
  t374 = extract<23:16>(v4446)
  t375 = extract<15:8>(v4446)
  t376 = extract<63:56>(v4034)
  t377 = extract<55:48>(v4034)
  t378 = extract<47:40>(v4034)
  t379 = extract<39:32>(v4034)
  t380 = extract<31:24>(v4034)
  t381 = extract<23:16>(v4034)
  t382 = extract<15:8>(v4034)
  t383 = extract<63:56>(v5136)
  t384 = extract<55:48>(v5136)
  t385 = extract<47:40>(v5136)
  t386 = extract<39:32>(v5136)
  t387 = extract<31:24>(v5136)
  t388 = extract<23:16>(v5136)
  t389 = extract<15:8>(v5136)
  t390 = extract<63:56>(v5162)
  t391 = extract<55:48>(v5162)
  t392 = extract<47:40>(v5162)
  t393 = extract<39:32>(v5162)
  t394 = extract<31:24>(v5162)
  t395 = extract<23:16>(v5162)
  t396 = extract<15:8>(v5162)
  t397 = extract<63:56>(v5175)
  t398 = extract<55:48>(v5175)
  t399 = extract<47:40>(v5175)
  t400 = extract<39:32>(v5175)
  t401 = extract<31:24>(v5175)
  t402 = extract<23:16>(v5175)
  t403 = extract<15:8>(v5175)
  t404 = extract<63:56>(v5188)
  t405 = extract<55:48>(v5188)
  t406 = extract<47:40>(v5188)
  t407 = extract<39:32>(v5188)
  t408 = extract<31:24>(v5188)
  t409 = extract<23:16>(v5188)
  t410 = extract<15:8>(v5188)
  t411 = extract<63:56>(v5201)
  t412 = extract<55:48>(v5201)
  t413 = extract<47:40>(v5201)
  t414 = extract<39:32>(v5201)
  t415 = extract<31:24>(v5201)
  t416 = extract<23:16>(v5201)
  t417 = extract<15:8>(v5201)
  t418 = extract<63:56>(v5504)
  t419 = extract<55:48>(v5504)
  t420 = extract<47:40>(v5504)
  t421 = extract<39:32>(v5504)
  t422 = extract<31:24>(v5504)
  t423 = extract<23:16>(v5504)
  t424 = extract<15:8>(v5504)
  t425 = extract<63:56>(v5615)
  t426 = extract<55:48>(v5615)
  t427 = extract<47:40>(v5615)
  t428 = extract<39:32>(v5615)
  t429 = extract<31:24>(v5615)
  t430 = extract<23:16>(v5615)
  t431 = extract<15:8>(v5615)
  t432 = extract<63:56>(v5650)
  t433 = extract<55:48>(v5650)
  t434 = extract<47:40>(v5650)
  t435 = extract<39:32>(v5650)
  t436 = extract<31:24>(v5650)
  t437 = extract<23:16>(v5650)
  t438 = extract<15:8>(v5650)
  t439 = extract<63:56>(v5685)
  t440 = extract<55:48>(v5685)
  t441 = extract<47:40>(v5685)
  t442 = extract<39:32>(v5685)
  t443 = extract<31:24>(v5685)
  t444 = extract<23:16>(v5685)
  t445 = extract<15:8>(v5685)
  t446 = extract<63:56>(v5720)
  t447 = extract<55:48>(v5720)
  t448 = extract<47:40>(v5720)
  t449 = extract<39:32>(v5720)
  t450 = extract<31:24>(v5720)
  t451 = extract<23:16>(v5720)
  t452 = extract<15:8>(v5720)
  t453 = extract<63:56>(v6024)
  t454 = extract<55:48>(v6024)
  t455 = extract<47:40>(v6024)
  t456 = extract<39:32>(v6024)
  t457 = extract<31:24>(v6024)
  t458 = extract<23:16>(v6024)
  t459 = extract<15:8>(v6024)
  t460 = extract<63:56>(v6037)
  t461 = extract<55:48>(v6037)
  t462 = extract<47:40>(v6037)
  t463 = extract<39:32>(v6037)
  t464 = extract<31:24>(v6037)
  t465 = extract<23:16>(v6037)
  t466 = extract<15:8>(v6037)
  t467 = extract<63:56>(v6050)
  t468 = extract<55:48>(v6050)
  t469 = extract<47:40>(v6050)
  t470 = extract<39:32>(v6050)
  t471 = extract<31:24>(v6050)
  t472 = extract<23:16>(v6050)
  t473 = extract<15:8>(v6050)
  t474 = extract<63:56>(v6063)
  t475 = extract<55:48>(v6063)
  t476 = extract<47:40>(v6063)
  t477 = extract<39:32>(v6063)
  t478 = extract<31:24>(v6063)
  t479 = extract<23:16>(v6063)
  t480 = extract<15:8>(v6063)
  t481 = extract<63:56>(v6076)
  t482 = extract<55:48>(v6076)
  t483 = extract<47:40>(v6076)
  t484 = extract<39:32>(v6076)
  t485 = extract<31:24>(v6076)
  t486 = extract<23:16>(v6076)
  t487 = extract<15:8>(v6076)
  t488 = extract<63:56>(v5882)
  t489 = extract<55:48>(v5882)
  t490 = extract<47:40>(v5882)
  t491 = extract<39:32>(v5882)
  t492 = extract<31:24>(v5882)
  t493 = extract<23:16>(v5882)
  t494 = extract<15:8>(v5882)
  t495 = extract<63:56>(v6266)
  t496 = extract<55:48>(v6266)
  t497 = extract<47:40>(v6266)
  t498 = extract<39:32>(v6266)
  t499 = extract<31:24>(v6266)
  t500 = extract<23:16>(v6266)
  t501 = extract<15:8>(v6266)
  t502 = extract<63:56>(v6485)
  t503 = extract<55:48>(v6485)
  t504 = extract<47:40>(v6485)
  t505 = extract<39:32>(v6485)
  t506 = extract<31:24>(v6485)
  t507 = extract<23:16>(v6485)
  t508 = extract<15:8>(v6485)
  t509 = extract<63:56>(v6580)
  t510 = extract<55:48>(v6580)
  t511 = extract<47:40>(v6580)
  t512 = extract<39:32>(v6580)
  t513 = extract<31:24>(v6580)
  t514 = extract<23:16>(v6580)
  t515 = extract<15:8>(v6580)
  t516 = extract<63:56>(v6713)
  t517 = extract<55:48>(v6713)
  t518 = extract<47:40>(v6713)
  t519 = extract<39:32>(v6713)
  t520 = extract<31:24>(v6713)
  t521 = extract<23:16>(v6713)
  t522 = extract<15:8>(v6713)
  t523 = extract<63:56>(v6986)
  t524 = extract<55:48>(v6986)
  t525 = extract<47:40>(v6986)
  t526 = extract<39:32>(v6986)
  t527 = extract<31:24>(v6986)
  t528 = extract<23:16>(v6986)
  t529 = extract<15:8>(v6986)
  t530 = extract<63:56>(v6990)
  t531 = extract<55:48>(v6990)
  t532 = extract<47:40>(v6990)
  t533 = extract<39:32>(v6990)
  t534 = extract<31:24>(v6990)
  t535 = extract<23:16>(v6990)
  t536 = extract<15:8>(v6990)
  t537 = extract<63:56>(v7010)
  t538 = extract<55:48>(v7010)
  t539 = extract<47:40>(v7010)
  t540 = extract<39:32>(v7010)
  t541 = extract<31:24>(v7010)
  t542 = extract<23:16>(v7010)
  t543 = extract<15:8>(v7010)
  t544 = extract<63:56>(v7006)
  t545 = extract<55:48>(v7006)
  t546 = extract<47:40>(v7006)
  t547 = extract<39:32>(v7006)
  t548 = extract<31:24>(v7006)
  t549 = extract<23:16>(v7006)
  t550 = extract<15:8>(v7006)
  t551 = extract<63:56>(v6964)
  t552 = extract<55:48>(v6964)
  t553 = extract<47:40>(v6964)
  t554 = extract<39:32>(v6964)
  t555 = extract<31:24>(v6964)
  t556 = extract<23:16>(v6964)
  t557 = extract<15:8>(v6964)
  t558 = extract<63:56>(v7020)
  t559 = extract<55:48>(v7020)
  t560 = extract<47:40>(v7020)
  t561 = extract<39:32>(v7020)
  t562 = extract<31:24>(v7020)
  t563 = extract<23:16>(v7020)
  t564 = extract<15:8>(v7020)
  t565 = extract<63:56>(v6998)
  t566 = extract<55:48>(v6998)
  t567 = extract<47:40>(v6998)
  t568 = extract<39:32>(v6998)
  t569 = extract<31:24>(v6998)
  t570 = extract<23:16>(v6998)
  t571 = extract<15:8>(v6998)
  t572 = extract<63:56>(v7146)
  t573 = extract<55:48>(v7146)
  t574 = extract<47:40>(v7146)
  t575 = extract<39:32>(v7146)
  t576 = extract<31:24>(v7146)
  t577 = extract<23:16>(v7146)
  t578 = extract<15:8>(v7146)
  t579 = extract<63:56>(v7148)
  t580 = extract<55:48>(v7148)
  t581 = extract<47:40>(v7148)
  t582 = extract<39:32>(v7148)
  t583 = extract<31:24>(v7148)
  t584 = extract<23:16>(v7148)
  t585 = extract<15:8>(v7148)
  t586 = extract<31:0>(v7288)
  t587 = -(v7335)
  t588 = extract<63:56>(v6992)
  t589 = extract<55:48>(v6992)
  t590 = extract<47:40>(v6992)
  t591 = extract<39:32>(v6992)
  t592 = extract<31:24>(v6992)
  t593 = extract<23:16>(v6992)
  t594 = extract<15:8>(v6992)
  t595 = extract<7:0>(v7416)
  t596 = (0x2 * extract<7:0>(v7416))
  t597 = (0x3 * extract<7:0>(v7416))
  t598 = (0x4 * extract<7:0>(v7416))
  t599 = (0x5 * extract<7:0>(v7416))
  t600 = (0x6 * extract<7:0>(v7416))
  t601 = (0x7 * extract<7:0>(v7416))
  t602 = (0x8 * extract<7:0>(v7416))
  t603 = (0x9 * extract<7:0>(v7416))
  t604 = (0xa * extract<7:0>(v7416))
  t605 = (0xb * extract<7:0>(v7416))
  t606 = (0xc * extract<7:0>(v7416))
  t607 = (0xd * extract<7:0>(v7416))
  t608 = (0xe * extract<7:0>(v7416))
  t609 = (0xf * extract<7:0>(v7416))
  t610 = (0x10 * extract<7:0>(v7416))
  t611 = (0x11 * extract<7:0>(v7416))
  t612 = (0x12 * extract<7:0>(v7416))
  t613 = (0x13 * extract<7:0>(v7416))
  t614 = (0x14 * extract<7:0>(v7416))
  t615 = (0x15 * extract<7:0>(v7416))
  t616 = (0x16 * extract<7:0>(v7416))
  t617 = (0x17 * extract<7:0>(v7416))
  t618 = (0x18 * extract<7:0>(v7416))
  t619 = (0x19 * extract<7:0>(v7416))
  t620 = (0x1a * extract<7:0>(v7416))
  t621 = (0x1b * extract<7:0>(v7416))
  t622 = (0x1c * extract<7:0>(v7416))
  t623 = (0x1d * extract<7:0>(v7416))
  t624 = (0x1e * extract<7:0>(v7416))
  t625 = (0x1f * extract<7:0>(v7416))
  t626 = (0x20 * extract<7:0>(v7416))
  t627 = (0x21 * extract<7:0>(v7416))
  t628 = (0x22 * extract<7:0>(v7416))
  t629 = (0x23 * extract<7:0>(v7416))
  t630 = (0x24 * extract<7:0>(v7416))
  t631 = (0x25 * extract<7:0>(v7416))
  t632 = (0x26 * extract<7:0>(v7416))
  t633 = (0x27 * extract<7:0>(v7416))
  t634 = (0x28 * extract<7:0>(v7416))
  t635 = (0x29 * extract<7:0>(v7416))
  t636 = (0x2a * extract<7:0>(v7416))
  t637 = (0x2b * extract<7:0>(v7416))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180038793: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806ffe40: mov rbp, rsp
    rbp = v2809;

    // 0x1806ffe4a: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x1806ffe52: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v2770;

    // 0x1806ffe6e: mov rax, rcx
    rax = v2844;

    // 0x1806ffe71: sub rax, r8
    rax = t1;

    // 0x1806ffe7b: sub rax, r9
    rax = t2;

    // 0x1806ffe88: add rdx, rax
    rdx = t3;

    // 0x1806ffe98: seta r14b
    r14 = t4;

    // 0x1806ffeb2: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x1806ffedd: add r9, r8
    r9 = t5;

    // 0x1806ffee0: add r9, rdx
    r9 = v2967;

    // 0x1806fff10: add rdi, rdx
    rdi = v3003;

    // 0x1806fff42: mov rdi, r11
    rdi = v2920;

    // 0x1806fff45: xor rdi, rdx
    rdi = t6;

    // 0x1806fff48: imul rdi, rdx
    rdi = t7;

    // 0x1806fff4c: mov rcx, rdi
    rcx = v3093;

    // 0x1806fff4f: shr rcx, 0x3c
    rcx = t8;

    // 0x1806fff53: mov rsi, rdi
    rsi = v3093;

    // 0x1806fff56: shr rsi, 0x20
    rsi = t9;

    // 0x1806fff5a: shr rsi, cl
    rsi = t10;

    // 0x1806fff67: mov r10, r11
    r10 = v2920;

    // 0x1806fff6a: mov rbx, r11
    rbx = v2920;

    // 0x1806fff6d: xor r10, r8
    r10 = t11;

    // 0x1806fff70: imul r10, r8
    r10 = t12;

    // 0x1806fff74: mov rcx, r10
    rcx = v3135;

    // 0x1806fff77: shr rcx, 0x3c
    rcx = t13;

    // 0x1806fff7b: mov r11, r10
    r11 = v3135;

    // 0x1806fff7e: shr r11, 0x20
    r11 = t14;

    // 0x1806fff82: shr r11, cl
    r11 = t15;

    // 0x1806fff85: xor rsi, rdi
    rsi = t16;

    // 0x1806fff88: imul rsi, rdx
    rsi = t17;

    // 0x1806fff8c: xor r11, r10
    r11 = t18;

    // 0x1806fff8f: imul r11, r8
    r11 = t19;

    // 0x1806fff9d: mov r8, rbx
    r8 = v3126;

    // 0x1806fffa0: xor r8, rdi
    r8 = t20;

    // 0x1806fffa3: imul r8, rdi
    r8 = t21;

    // 0x1806fffa7: mov rcx, r8
    rcx = v3197;

    // 0x1806fffaa: shr rcx, 0x3c
    rcx = t22;

    // 0x1806fffae: mov rdx, r8
    rdx = v3197;

    // 0x1806fffb1: shr rdx, 0x20
    rdx = t23;

    // 0x1806fffb5: shr rdx, cl
    rdx = t24;

    // 0x1806fffb8: xor rdx, r8
    rdx = t25;

    // 0x1806fffbb: imul rdx, rdi
    rdx = t26;

    // 0x1806fffbf: xor rdx, rsi
    rdx = t27;

    // 0x1806fffcc: mov r8, rbx
    r8 = v3126;

    // 0x1806fffd6: xor r8, rdi
    r8 = t28;

    // 0x1806fffd9: imul r8, rdi
    r8 = t29;

    // 0x1806fffdd: mov rcx, r8
    rcx = v3266;

    // 0x1806fffe0: shr rcx, 0x3c
    rcx = t30;

    // 0x1806fffe4: mov r10, r8
    r10 = v3266;

    // 0x1806fffe7: shr r10, 0x20
    r10 = t31;

    // 0x1806fffeb: shr r10, cl
    r10 = t32;

    // 0x1806ffff8: xor rcx, rdx
    rcx = t33;

    // 0x1806ffffb: xor r10, r8
    r10 = t34;

    // 0x1806ffffe: imul r10, rdi
    r10 = t35;

    // 0x180700002: xor r10, rsi
    r10 = t36;

    // 0x18070000f: xor r8, r10
    r8 = t37;

    // 0x180700012: xor r11, rsi
    r11 = t38;

    // 0x180700026: add rdx, r11
    rdx = t39;

    // 0x18070002b: or r8, rcx
    r8 = t40;

    // 0x18070002e: sete dil
    rdi = t41;

    // 0x18070003c: mov r10, rbx
    r10 = v3126;

    // 0x18070003f: xor r10, r8
    r10 = t42;

    // 0x180700042: imul r10, r8
    r10 = t43;

    // 0x180700046: mov rcx, r10
    rcx = v3386;

    // 0x180700049: shr rcx, 0x3c
    rcx = t44;

    // 0x18070004d: mov r11, r10
    r11 = v3386;

    // 0x180700050: shr r11, 0x20
    r11 = t45;

    // 0x180700054: shr r11, cl
    r11 = t46;

    // 0x180700057: xor r11, r10
    r11 = t47;

    // 0x18070005a: imul r11, r8
    r11 = t48;

    // 0x18070005e: xor r11, rsi
    r11 = t49;

    // 0x180700073: sete cl
    rcx = t50;

    // 0x180700076: and ecx, edi
    rcx = t51;

    // 0x180700078: mov rbx, rcx
    rbx = v3448;

    // 0x18070007f: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v2755;

    // 0x180700095: mov r8, rcx
    r8 = v3468;

    // 0x180700098: mov r14, rcx
    r14 = v3468;

    // 0x1807000a2: mov rcx, r8
    rcx = v3494;

    // 0x1807000a9: mov rsi, r8
    rsi = v3494;

    // 0x1807000c0: mov r11, r14
    r11 = v3485;

    // 0x1807000ca: mov rcx, r11
    rcx = v3541;

    // 0x1807000d1: mov r8, r11
    r8 = v3541;

    // 0x1807000f3: mov r10, r14
    r10 = v3485;

    // 0x1807000fd: mov rcx, r10
    rcx = v3603;

    // 0x180700104: mov r11, r10
    r11 = v3603;

    // 0x180700132: imul rdx, rbx
    rdx = t52;

    // 0x180700149: mov r10, r14
    r10 = v3485;

    // 0x180700153: mov rcx, r10
    rcx = v3699;

    // 0x18070015a: mov r11, r10
    r11 = v3699;

    // 0x180700185: mov r9, rcx
    r9 = v3760;

    // 0x180700196: mov r8, r14
    r8 = v3485;

    // 0x1807001a0: mov rcx, r8
    rcx = v3791;

    // 0x1807001a7: mov r10, r8
    r10 = v3791;

    // 0x1807001c2: mov rcx, r10
    rcx = v3831;

    // 0x1807001c5: sub rcx, rdx
    rcx = t53;

    // 0x1807001d2: add r15, rcx
    r15 = t54;

    // 0x1807001d9: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1807001eb: mov r10, rcx
    r10 = v3873;

    // 0x1807001ee: mov rdi, rcx
    rdi = v3873;

    // 0x1807001f1: xor r10, rsi
    r10 = t55;

    // 0x1807001f4: imul r10, rsi
    r10 = t56;

    // 0x1807001f8: mov rcx, r10
    rcx = v3888;

    // 0x1807001fb: shr rcx, 0x3c
    rcx = t57;

    // 0x1807001ff: mov r8, r10
    r8 = v3888;

    // 0x180700202: shr r8, 0x20
    r8 = t58;

    // 0x180700206: shr r8, cl
    r8 = t59;

    // 0x180700209: add r15, rdx
    r15 = v3668;

    // 0x18070020c: xor r8, r10
    r8 = t60;

    // 0x18070020f: imul r8, rsi
    r8 = t61;

    // 0x18070021d: mov r10, rdi
    r10 = v3879;

    // 0x180700220: mov r9, rdi
    r9 = v3879;

    // 0x180700223: xor r10, rsi
    r10 = t62;

    // 0x180700226: imul r10, rsi
    r10 = t63;

    // 0x18070022a: mov rcx, r10
    rcx = v3949;

    // 0x18070022d: shr rcx, 0x3c
    rcx = t64;

    // 0x180700231: mov rdx, r10
    rdx = v3949;

    // 0x180700234: shr rdx, 0x20
    rdx = t65;

    // 0x180700238: shr rdx, cl
    rdx = t66;

    // 0x18070023b: xor rdx, r10
    rdx = t67;

    // 0x18070023e: imul rdx, rsi
    rdx = t68;

    // 0x180700242: mov rdi, r13
    rdi = v2833;

    // 0x180700261: sub r12, r15
    r12 = t69;

    // 0x180700264: imul r12, rcx
    r12 = v4026;

    // 0x180700268: xor r8, rdx
    r8 = t70;

    // 0x180700277: xor rsi, r8
    rsi = t71;

    // 0x18070027a: setne cl
    rcx = t72;

    // 0x18070028e: mov r10, r9
    r10 = v3940;

    // 0x180700291: xor r10, r8
    r10 = t73;

    // 0x180700294: imul r10, r8
    r10 = t74;

    // 0x180700298: mov rcx, r10
    rcx = v4085;

    // 0x18070029b: shr rcx, 0x3c
    rcx = t75;

    // 0x18070029f: mov r11, r10
    r11 = v4085;

    // 0x1807002a2: shr r11, 0x20
    r11 = t76;

    // 0x1807002a6: shr r11, cl
    r11 = t77;

    // 0x1807002a9: xor r11, r10
    r11 = t78;

    // 0x1807002ac: imul r11, r8
    r11 = t79;

    // 0x1807002b0: xor r11, rdx
    r11 = t80;

    // 0x1807002bf: xor r8, r11
    r8 = t81;

    // 0x1807002c2: setne cl
    rcx = t82;

    // 0x1807002d6: mov r11, r9
    r11 = v3940;

    // 0x1807002d9: mov r13, r9
    r13 = v3940;

    // 0x1807002e3: xor r11, r10
    r11 = t83;

    // 0x1807002e6: imul r11, r10
    r11 = t84;

    // 0x1807002ea: mov rcx, r11
    rcx = v4185;

    // 0x1807002ed: shr rcx, 0x3c
    rcx = t85;

    // 0x1807002f1: mov rbx, r11
    rbx = v4185;

    // 0x1807002f4: shr rbx, 0x20
    rbx = t86;

    // 0x1807002f8: shr rbx, cl
    rbx = t87;

    // 0x1807002fb: xor rbx, r11
    rbx = t88;

    // 0x1807002fe: imul rbx, r10
    rbx = t89;

    // 0x180700302: xor rbx, rdx
    rbx = t90;

    // 0x180700312: xor rcx, rbx
    rcx = t91;

    // 0x180700315: setne r9b
    r9 = t92;

    // 0x180700320: or r8, rsi
    r8 = t93;

    // 0x180700325: or r8, rcx
    r8 = t94;

    // 0x180700328: sete sil
    rsi = t95;

    // 0x18070032c: mov r10, rsi
    r10 = v4282;

    // 0x180700339: mov r8, r13
    r8 = v4165;

    // 0x18070033c: xor r8, rsi
    r8 = t96;

    // 0x18070033f: imul r8, rsi
    r8 = t97;

    // 0x180700343: mov rcx, r8
    rcx = v4297;

    // 0x180700346: shr rcx, 0x3c
    rcx = t98;

    // 0x18070034a: mov r9, r8
    r9 = v4297;

    // 0x18070034d: shr r9, 0x20
    r9 = t99;

    // 0x180700351: shr r9, cl
    r9 = t100;

    // 0x180700354: and r10d, eax
    r10 = t101;

    // 0x18070035b: xor r9, r8
    r9 = t102;

    // 0x18070035e: imul r9, rsi
    r9 = t103;

    // 0x180700362: xor r9, rdx
    r9 = t104;

    // 0x18070036c: mov rax, r9
    rax = v4356;

    // 0x18070036f: sub rax, r15
    rax = t105;

    // 0x180700372: sub rax, r12
    rax = t106;

    // 0x18070037f: mov r8, r14
    r8 = v3485;

    // 0x180700389: mov rcx, r8
    rcx = v4403;

    // 0x180700390: mov rdx, r8
    rdx = v4403;

    // 0x1807003a4: add rcx, rax
    rcx = t107;

    // 0x1807003a7: imul rcx, r10
    rcx = t108;

    // 0x1807003ab: lea rax, [r12 + rcx]
    rax = t109;

    // 0x1807003af: mov r11, rcx
    r11 = v4442;

    // 0x1807003c0: mov r13, r12
    r13 = v4034;

    // 0x1807003ca: add rax, r15
    rax = t110;

    // 0x1807003cd: mov r9, qword ptr [rbp - 0x60]
    r9 = v2673;

    // 0x1807003db: sub rcx, rax
    rcx = t111;

    // 0x1807003de: mov r12, rcx
    r12 = v4497;

    // 0x1807003f2: mov r8, r14
    r8 = v3485;

    // 0x1807003fc: mov rcx, r8
    rcx = v4529;

    // 0x180700403: mov rax, r8
    rax = v4529;

    // 0x180700421: mov r8, r14
    r8 = v3485;

    // 0x18070042b: mov rcx, r8
    rcx = v4587;

    // 0x180700432: mov r10, r8
    r10 = v4587;

    // 0x180700492: mov r8, r14
    r8 = v3485;

    // 0x18070049c: mov rcx, r8
    rcx = v4722;

    // 0x1807004a3: mov r10, r8
    r10 = v4722;

    // 0x1807004d5: mov r10, rsi
    r10 = v4792;

    // 0x1807004e6: mov rsi, r14
    rsi = v3485;

    // 0x1807004f0: mov rcx, rsi
    rcx = v4823;

    // 0x1807004f7: mov rdi, rsi
    rdi = v4823;

    // 0x180700512: mov rsi, rdi
    rsi = v4863;

    // 0x180700515: sub rsi, r15
    rsi = t112;

    // 0x180700518: sub rsi, r13
    rsi = t113;

    // 0x18070051b: sub rsi, r11
    rsi = t114;

    // 0x18070051e: sub rsi, r12
    rsi = v4899;

    // 0x180700521: mov r14, qword ptr [r9 + 0x170]
    r14 = v2411;

    // 0x180700532: mov r11, r14
    r11 = v4915;

    // 0x180700535: xor r11, rdx
    r11 = v4917;

    // 0x18070053c: mov rcx, r11
    rcx = v4928;

    // 0x180700543: mov rax, r11
    rax = v4928;

    // 0x180700557: add r8, rsi
    r8 = t115;

    // 0x18070056b: mov r11, r14
    r11 = v4915;

    // 0x18070056e: xor r11, rdx
    r11 = v4978;

    // 0x180700575: mov rcx, r11
    rcx = v4989;

    // 0x18070057c: mov rsi, r11
    rsi = v4989;

    // 0x18070059a: mov r11, r14
    r11 = v4915;

    // 0x18070059d: xor r11, rdx
    r11 = v5036;

    // 0x1807005a4: mov rcx, r11
    rcx = v5047;

    // 0x1807005ab: mov rbx, r11
    rbx = v5047;

    // 0x1807005e0: mov r13, qword ptr [r9]
    r13 = v2710;

    // 0x1807005e7: mov rcx, qword ptr [r9 + 0x38]
    rcx = v2050;

    // 0x1807005ef: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2234;

    // 0x1807005f7: mov rcx, qword ptr [r9 + 0x78]
    rcx = v2048;

    // 0x1807005ff: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x18070060a: mov rcx, qword ptr [r9 + 0xc8]
    rcx = v2051;

    // 0x180700615: mov rcx, qword ptr [r9 + 0xf0]
    rcx = v2247;

    // 0x180700623: mov rsi, qword ptr [r9 + 0x198]
    rsi = v2729;

    // 0x18070062a: mov rbx, qword ptr [r9 + 0x1a0]
    rbx = v2742;

    // 0x18070063b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2975;

    // 0x180700655: mov r10, r14
    r10 = v4915;

    // 0x180700658: xor r10, rdi
    r10 = v5237;

    // 0x18070065f: mov rcx, r10
    rcx = v5248;

    // 0x180700666: mov rdx, r10
    rdx = v5248;

    // 0x18070067a: mov r11, qword ptr [rbp - 0x18]
    r11 = v3033;

    // 0x18070067e: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3063;

    // 0x1807006b2: mov r9, rdx
    r9 = v5335;

    // 0x1807006bf: mov rdi, r14
    rdi = v4915;

    // 0x1807006c2: xor rdi, rdx
    rdi = v5344;

    // 0x1807006c9: mov rcx, rdi
    rcx = v5355;

    // 0x1807006d0: mov r11, rdi
    r11 = v5355;

    // 0x1807006e4: mov rax, r11
    rax = v5395;

    // 0x1807006e7: sub rax, r15
    rax = t116;

    // 0x1807006ea: sub rax, qword ptr [rbp - 0x98]
    rax = t117;

    // 0x1807006f1: sub rax, qword ptr [rbp - 0xa0]
    rax = t118;

    // 0x1807006f8: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4676;

    // 0x1807006ff: sub rax, rdx
    rax = v5420;

    // 0x180700702: sub rax, r8
    rax = v5430;

    // 0x18070070f: add rcx, rax
    rcx = t119;

    // 0x180700712: add r15, r13
    r15 = t120;

    // 0x180700715: add r15, qword ptr [rbp - 0xb0]
    r15 = t121;

    // 0x18070071c: add r15, rdx
    r15 = v5464;

    // 0x18070071f: add r15, r8
    r15 = v5472;

    // 0x18070072c: add rax, r15
    rax = t122;

    // 0x180700733: mov rdi, r9
    rdi = v5342;

    // 0x180700736: add rax, rcx
    rax = v5490;

    // 0x180700747: mov rax, qword ptr [rbp - 0xb8]
    rax = v2833;

    // 0x180700753: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5136;

    // 0x180700757: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5201;

    // 0x18070075e: sub rcx, r8
    rcx = t123;

    // 0x180700767: mov r10, qword ptr [rbp - 0x70]
    r10 = v4327;

    // 0x18070076b: mov rax, r10
    rax = v5557;

    // 0x18070076e: or rax, qword ptr [rbp - 0x78]
    rax = v5559;

    // 0x180700772: or rdx, qword ptr [rbp - 0x88]
    rdx = v2939;

    // 0x180700779: mov r12, rdi
    r12 = v5502;

    // 0x180700780: or rdx, rdi
    rdx = v5502;

    // 0x180700783: or rdx, rax
    rdx = v5561;

    // 0x180700786: mov r15, qword ptr [rbp - 0x50]
    r15 = v4792;

    // 0x18070078a: or rdx, r15
    rdx = v5595;

    // 0x18070078d: imul rcx, rdx
    rcx = t124;

    // 0x180700791: add rcx, r8
    rcx = t125;

    // 0x180700798: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5162;

    // 0x18070079c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5222;

    // 0x1807007a0: sub rcx, rdi
    rcx = v5634;

    // 0x1807007a3: imul rcx, rdx
    rcx = t126;

    // 0x1807007a7: add rcx, rdi
    rcx = v5646;

    // 0x1807007ae: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3940;

    // 0x1807007b5: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5175;

    // 0x1807007b9: sub rdi, rcx
    rdi = t127;

    // 0x1807007bc: imul rdi, rdx
    rdi = t128;

    // 0x1807007c0: add rdi, rcx
    rdi = t129;

    // 0x1807007c7: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3126;

    // 0x1807007ce: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5188;

    // 0x1807007d2: sub rdi, rcx
    rdi = t130;

    // 0x1807007d5: imul rdi, rdx
    rdi = t131;

    // 0x1807007d9: add rdi, rcx
    rdi = t132;

    // 0x1807007e3: mov rdx, r14
    rdx = v5739;

    // 0x1807007e6: imul rdx, qword ptr [rbp - 0x48]
    rdx = t133;

    // 0x1807007fc: sub rdi, rdx
    rdi = t134;

    // 0x1807007ff: sub r14, rdx
    r14 = t135;

    // 0x180700802: add rdx, rsi
    rdx = t136;

    // 0x180700805: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3760;

    // 0x180700809: mov r8, rcx
    r8 = v5791;

    // 0x180700810: add rdx, r8
    rdx = v5783;

    // 0x180700813: sub r14, r8
    r14 = v5775;

    // 0x180700816: sub rdi, r8
    rdi = v5767;

    // 0x180700819: or rax, qword ptr [rbp - 0x80]
    rax = t137;

    // 0x18070081d: imul rax, r14
    rax = t138;

    // 0x180700821: add rdx, rax
    rdx = t139;

    // 0x180700824: sub rdi, rax
    rdi = t140;

    // 0x180700827: sub r14, rax
    r14 = t141;

    // 0x18070082e: add rdx, rdi
    rdx = v5834;

    // 0x180700831: sub r14, rdi
    r14 = v5850;

    // 0x180700838: add r14, rdx
    r14 = v5862;

    // 0x18070083b: add r9, qword ptr [rbp - 0x118]
    r9 = t142;

    // 0x18070084c: mov r13, rdi
    r13 = v5898;

    // 0x18070084f: sub r13, r9
    r13 = t143;

    // 0x180700856: lea r8, [r9 + r13]
    r8 = v5890;

    // 0x180700864: sub r12, r8
    r12 = t144;

    // 0x180700867: imul r12, r10
    r12 = t145;

    // 0x18070087b: mov r15, rsi
    r15 = v5214;

    // 0x180700898: mov r10, rsi
    r10 = v5214;

    // 0x1807008a1: mov r15, qword ptr [rbp - 0x60]
    r15 = v2673;

    // 0x1807008a5: mov rcx, qword ptr [rbp - 8]
    rcx = v5504;

    // 0x1807008ac: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5615;

    // 0x1807008b4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5650;

    // 0x1807008bc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5685;

    // 0x1807008c7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5720;

    // 0x1807008fb: sub rax, r13
    rax = v6132;

    // 0x1807008fe: sub rsi, r9
    rsi = t146;

    // 0x180700901: add rsi, rax
    rsi = t147;

    // 0x180700904: sub rax, r9
    rax = t148;

    // 0x180700907: add rax, rdx
    rax = t149;

    // 0x18070090a: sub rax, r12
    rax = t150;

    // 0x18070090d: add r8, r12
    r8 = t151;

    // 0x180700910: sub rsi, r12
    rsi = t152;

    // 0x180700913: mov r14, qword ptr [rbp - 0x78]
    r14 = v4663;

    // 0x18070091b: add r8, rax
    r8 = v6182;

    // 0x18070091e: sub rsi, rax
    rsi = v6190;

    // 0x180700921: sub rdi, r8
    rdi = t153;

    // 0x180700924: mov r10, qword ptr [rbp - 0x50]
    r10 = v4792;

    // 0x18070092c: sub rsi, rdi
    rsi = v6212;

    // 0x18070092f: add rdi, r8
    rdi = v6204;

    // 0x18070093c: add rax, rdi
    rax = t154;

    // 0x18070093f: mov r12, qword ptr [rbp - 0x18]
    r12 = v5502;

    // 0x180700947: add rax, rsi
    rax = v6252;

    // 0x180700951: mov r13, r15
    r13 = v6022;

    // 0x18070095e: add rdi, qword ptr [rbp - 0x110]
    rdi = t155;

    // 0x180700965: imul rdi, qword ptr [rbp - 0x48]
    rdi = t156;

    // 0x18070096a: mov rax, qword ptr [rbp - 0x68]
    rax = v5149;

    // 0x18070096e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5123;

    // 0x180700975: add rcx, rdi
    rcx = t157;

    // 0x180700982: mov rsi, rax
    rsi = v6321;

    // 0x180700985: sub rsi, rcx
    rsi = t158;

    // 0x18070098d: lea rdx, [rcx + rsi]
    rdx = v6313;

    // 0x18070099b: sub r8, rdx
    r8 = t159;

    // 0x18070099e: mov r15, qword ptr [rbp - 0x70]
    r15 = v4327;

    // 0x1807009a2: imul r8, r15
    r8 = t160;

    // 0x1807009a6: add rdi, rsi
    rdi = v6297;

    // 0x1807009a9: add rdi, r8
    rdi = t161;

    // 0x1807009b3: sub r9, rdi
    r9 = t162;

    // 0x1807009b6: sub rbx, rcx
    rbx = t163;

    // 0x1807009b9: sub rbx, rsi
    rbx = v6381;

    // 0x1807009bc: add rdx, r8
    rdx = t164;

    // 0x1807009bf: sub rbx, r8
    rbx = t165;

    // 0x1807009c6: add rdx, r9
    rdx = v6397;

    // 0x1807009c9: sub rbx, r9
    rbx = v6405;

    // 0x1807009cc: sub rax, rdx
    rax = t166;

    // 0x1807009d3: sub rbx, rax
    rbx = v6425;

    // 0x1807009e0: add rcx, rbx
    rcx = t167;

    // 0x1807009e3: add rax, rdx
    rax = v6417;

    // 0x1807009f0: add rdx, rax
    rdx = t168;

    // 0x1807009f7: add rdx, rcx
    rdx = v6473;

    // 0x180700a01: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4061;

    // 0x180700a08: or rcx, qword ptr [rbp - 0x88]
    rcx = v6504;

    // 0x180700a0f: or rcx, qword ptr [rbp - 0xe8]
    rcx = t169;

    // 0x180700a16: or rcx, qword ptr [rbp - 0xf0]
    rcx = t170;

    // 0x180700a1d: or rcx, r10
    rcx = v6520;

    // 0x180700a2a: imul rax, rcx
    rax = t171;

    // 0x180700a2e: mov rdx, rcx
    rdx = v6527;

    // 0x180700a3b: imul rcx, rdx
    rcx = t172;

    // 0x180700a50: add rdx, rcx
    rdx = t173;

    // 0x180700a5d: add rcx, rax
    rcx = t174;

    // 0x180700a64: add rcx, rdx
    rcx = v6568;

    // 0x180700a6e: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3831;

    // 0x180700a75: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4356;

    // 0x180700a7c: sub rdx, rcx
    rdx = t175;

    // 0x180700a89: add rax, rdx
    rax = t176;

    // 0x180700a8c: imul rax, r15
    rax = t177;

    // 0x180700a90: add rax, rcx
    rax = t178;

    // 0x180700a93: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4863;

    // 0x180700a9a: sub rdx, rax
    rdx = t179;

    // 0x180700aa7: add rcx, rdx
    rcx = t180;

    // 0x180700aae: sub r11, rax
    r11 = t181;

    // 0x180700ab1: sub r11, rcx
    r11 = v6657;

    // 0x180700abe: add rdx, r11
    rdx = t182;

    // 0x180700ac1: add rax, qword ptr [rbp - 0x58]
    rax = t183;

    // 0x180700ac9: add rax, rcx
    rax = v6683;

    // 0x180700ad6: add rcx, rax
    rcx = t184;

    // 0x180700ad9: add rcx, rdx
    rcx = v6705;

    // 0x180700aed: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3448;

    // 0x180700af1: imul rax, rcx
    rax = t185;

    // 0x180700aff: imul rdi, rcx
    rdi = t186;

    // 0x180700b0d: lea rsi, [rdi + rdx]
    rsi = t187;

    // 0x180700b16: sub rdi, rsi
    rdi = v6742;

    // 0x180700b23: add r8, rdi
    r8 = t188;

    // 0x180700b26: imul r8, qword ptr [rbp - 0x80]
    r8 = v6764;

    // 0x180700b2b: sub rdi, r8
    rdi = t189;

    // 0x180700b38: add rcx, rdi
    rcx = t190;

    // 0x180700b3b: imul rcx, r15
    rcx = t191;

    // 0x180700b3f: sub rdi, rcx
    rdi = t192;

    // 0x180700b4c: add r9, rdi
    r9 = t193;

    // 0x180700b53: sub rdi, r9
    rdi = v6798;

    // 0x180700b56: add rdx, rdi
    rdx = t194;

    // 0x180700b5d: sub rdi, rdx
    rdi = v6820;

    // 0x180700b6a: add r10, rdi
    r10 = t195;

    // 0x180700b71: add rax, qword ptr [rbp - 0x68]
    rax = t196;

    // 0x180700b75: add rax, rsi
    rax = v6862;

    // 0x180700b78: add rax, r8
    rax = t197;

    // 0x180700b7b: add rax, rcx
    rax = t198;

    // 0x180700b7e: add rax, r9
    rax = v6886;

    // 0x180700b81: add rax, rdx
    rax = v6894;

    // 0x180700b84: add rax, r10
    rax = v6902;

    // 0x180700b91: add rcx, rax
    rcx = t199;

    // 0x180700b94: add rcx, qword ptr [rbp - 8]
    rcx = t200;

    // 0x180700b98: mov r12, r13
    r12 = v6285;

    // 0x180700ba2: pop rbp
    rbp = v2057;

    // 0x18040ac3f: mov rsp, r12
    rsp = v6936;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6037;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6050;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6063;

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
    r9 = v6076;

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
    rax = v5882;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v6970;

    // 0x180019c53: mov rbp, rdx
    rbp = v6980;

    // 0x180019c56: mov rsi, rcx
    rsi = v6978;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v5281;

    // 0x180019c6b: mov rdi, r9
    rdi = v6992;

    // 0x180019c6e: imul rdi, rdx
    rdi = t201;

    // 0x180019c72: mov r8, rdi
    r8 = v7158;

    // 0x180019c75: shr r8, 0x20
    r8 = t202;

    // 0x180019c79: mov rcx, rdi
    rcx = v7158;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t203;

    // 0x180019c80: shr r8, cl
    r8 = t204;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v7197;

    // 0x180019c97: sub rcx, r12
    rcx = v7199;

    // 0x180019ca3: xor rdi, r8
    rdi = t205;

    // 0x180019ca6: imul rdi, rdx
    rdi = t206;

    // 0x180019caa: xor rdi, r9
    rdi = t207;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v7195;

    // 0x180019cb8: sub rcx, r13
    rcx = v7249;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v7152;

    // 0x180019cc4: sub rax, r13
    rax = v7197;

    // 0x180019cd1: imul rcx, rdi
    rcx = t208;

    // 0x180019cdf: xor r15, rcx
    r15 = t209;

    // 0x180019ce7: mov rbp, rax
    rbp = v7272;

    // 0x180019cea: mov ecx, r15d
    rcx = t210;

    // 0x180019cfa: imul rcx, rdi
    rcx = t211;

    // 0x180019d08: xor rdx, rcx
    rdx = t212;

    // 0x180019d0b: mov rcx, rdx
    rcx = v7326;

    // 0x180019d0e: xor rcx, rbp
    rcx = v7333;

    // 0x180019d11: add rbp, rax
    rbp = v7272;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v7270;

    // 0x180019d23: cmova rbp, rdx
    rbp = t213;

    // 0x180019d31: imul rax, rdi
    rax = t214;

    // 0x180019d44: xor rcx, r9
    rcx = t215;

    // 0x180019d47: xor rcx, rax
    rcx = t216;

    // 0x180019d54: imul rax, rdi
    rax = t217;

    // 0x180019d5f: sub r8, rax
    r8 = t218;

    // 0x180019d62: mov rdx, rbp
    rdx = v7379;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t219;
    *(uint8_t*)0x7fff001fee4e = t220;
    *(uint8_t*)0x7fff001fee4d = t221;
    *(uint8_t*)0x7fff001fee4c = t222;
    *(uint8_t*)0x7fff001fee4b = t223;
    *(uint8_t*)0x7fff001fee4a = t224;
    *(uint8_t*)0x7fff001fee49 = t225;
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
    *(uint8_t*)0x7fff001fee7f = t226;
    *(uint8_t*)0x7fff001fee7e = t227;
    *(uint8_t*)0x7fff001fee7d = t228;
    *(uint8_t*)0x7fff001fee7c = t229;
    *(uint8_t*)0x7fff001fee7b = t230;
    *(uint8_t*)0x7fff001fee7a = t231;
    *(uint8_t*)0x7fff001fee79 = t232;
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
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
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
    *(uint8_t*)0x7fff001feebf = t240;
    *(uint8_t*)0x7fff001feebe = t241;
    *(uint8_t*)0x7fff001feebd = t242;
    *(uint8_t*)0x7fff001feebc = t243;
    *(uint8_t*)0x7fff001feebb = t244;
    *(uint8_t*)0x7fff001feeba = t245;
    *(uint8_t*)0x7fff001feeb9 = t246;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t247;
    *(uint8_t*)0x7fff001feec6 = t248;
    *(uint8_t*)0x7fff001feec5 = t249;
    *(uint8_t*)0x7fff001feec4 = t250;
    *(uint8_t*)0x7fff001feec3 = t251;
    *(uint8_t*)0x7fff001feec2 = t252;
    *(uint8_t*)0x7fff001feec1 = t253;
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
    *(uint8_t*)0x7fff001feee7 = t254;
    *(uint8_t*)0x7fff001feee6 = t255;
    *(uint8_t*)0x7fff001feee5 = t256;
    *(uint8_t*)0x7fff001feee4 = t257;
    *(uint8_t*)0x7fff001feee3 = t258;
    *(uint8_t*)0x7fff001feee2 = t259;
    *(uint8_t*)0x7fff001feee1 = t260;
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
    *(uint8_t*)0x7fff001feeff = t261;
    *(uint8_t*)0x7fff001feefe = t262;
    *(uint8_t*)0x7fff001feefd = t263;
    *(uint8_t*)0x7fff001feefc = t264;
    *(uint8_t*)0x7fff001feefb = t265;
    *(uint8_t*)0x7fff001feefa = t266;
    *(uint8_t*)0x7fff001feef9 = t267;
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
    *(uint8_t*)0x7fff001fef0f = t268;
    *(uint8_t*)0x7fff001fef0e = t269;
    *(uint8_t*)0x7fff001fef0d = t270;
    *(uint8_t*)0x7fff001fef0c = t271;
    *(uint8_t*)0x7fff001fef0b = t272;
    *(uint8_t*)0x7fff001fef0a = t273;
    *(uint8_t*)0x7fff001fef09 = t274;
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
    *(uint8_t*)0x7fff001fef37 = t275;
    *(uint8_t*)0x7fff001fef36 = t276;
    *(uint8_t*)0x7fff001fef35 = t277;
    *(uint8_t*)0x7fff001fef34 = t278;
    *(uint8_t*)0x7fff001fef33 = t279;
    *(uint8_t*)0x7fff001fef32 = t280;
    *(uint8_t*)0x7fff001fef31 = t281;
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
    *(uint8_t*)0x7fff001fef67 = t282;
    *(uint8_t*)0x7fff001fef66 = t283;
    *(uint8_t*)0x7fff001fef65 = t284;
    *(uint8_t*)0x7fff001fef64 = t285;
    *(uint8_t*)0x7fff001fef63 = t286;
    *(uint8_t*)0x7fff001fef62 = t287;
    *(uint8_t*)0x7fff001fef61 = t288;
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
    *(uint8_t*)0x7fff001fef7f = t289;
    *(uint8_t*)0x7fff001fef7e = t290;
    *(uint8_t*)0x7fff001fef7d = t291;
    *(uint8_t*)0x7fff001fef7c = t292;
    *(uint8_t*)0x7fff001fef7b = t293;
    *(uint8_t*)0x7fff001fef7a = t294;
    *(uint8_t*)0x7fff001fef79 = t295;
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
    *(uint8_t*)0x7fff001fefbf = t296;
    *(uint8_t*)0x7fff001fefbe = t297;
    *(uint8_t*)0x7fff001fefbd = t298;
    *(uint8_t*)0x7fff001fefbc = t299;
    *(uint8_t*)0x7fff001fefbb = t300;
    *(uint8_t*)0x7fff001fefba = t301;
    *(uint8_t*)0x7fff001fefb9 = t302;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803dee05: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800387a4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800387b2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1800387c4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1800387d6: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1800387eb: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1806ffe3f: push rbp
    *(uint8_t*)0x7fff001fee37 = t296;
    *(uint8_t*)0x7fff001fee36 = t297;
    *(uint8_t*)0x7fff001fee35 = t298;
    *(uint8_t*)0x7fff001fee34 = t299;
    *(uint8_t*)0x7fff001fee33 = t300;
    *(uint8_t*)0x7fff001fee32 = t301;
    *(uint8_t*)0x7fff001fee31 = t302;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806ffe74: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t303;
    *(uint8_t*)0x7fff001fed1e = t304;
    *(uint8_t*)0x7fff001fed1d = t305;
    *(uint8_t*)0x7fff001fed1c = t306;
    *(uint8_t*)0x7fff001fed1b = t307;
    *(uint8_t*)0x7fff001fed1a = t308;
    *(uint8_t*)0x7fff001fed19 = t309;
    *(uint64_t*)0x7fff001fed18 = v2831;

    // 0x1806ffe95: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd3f77c5ffe8192c8;

    // 0x1806ffeac: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x31bf931f5f3c7810;

    // 0x1806ffec3: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x31bf931f5f3c780f;

    // 0x1806ffeca: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2939;

    // 0x1806ffee3: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t310;
    *(uint8_t*)0x7fff001fee26 = t311;
    *(uint8_t*)0x7fff001fee25 = t312;
    *(uint8_t*)0x7fff001fee24 = t313;
    *(uint8_t*)0x7fff001fee23 = t314;
    *(uint8_t*)0x7fff001fee22 = t315;
    *(uint8_t*)0x7fff001fee21 = t316;
    *(uint64_t*)0x7fff001fee20 = v2975;

    // 0x1806fff13: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3033;

    // 0x1806fff31: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3063;

    // 0x1806fffcf: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t317;
    *(uint8_t*)0x7fff001fed36 = t318;
    *(uint8_t*)0x7fff001fed35 = t319;
    *(uint8_t*)0x7fff001fed34 = t320;
    *(uint8_t*)0x7fff001fed33 = t321;
    *(uint8_t*)0x7fff001fed32 = t322;
    *(uint8_t*)0x7fff001fed31 = t323;
    *(uint64_t*)0x7fff001fed30 = v3126;

    // 0x180700015: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t324;
    *(uint8_t*)0x7fff001fed26 = t325;
    *(uint8_t*)0x7fff001fed25 = t326;
    *(uint8_t*)0x7fff001fed24 = t327;
    *(uint8_t*)0x7fff001fed23 = t328;
    *(uint8_t*)0x7fff001fed22 = t329;
    *(uint8_t*)0x7fff001fed21 = t330;
    *(uint64_t*)0x7fff001fed20 = v3331;

    // 0x18070006b: cmp r11, rcx
    *(bytes<0>*)<sym> = t331;

    // 0x180700076: and ecx, edi
    *(bytes<0>*)<sym> = t332;

    // 0x18070007b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t333;
    *(uint8_t*)0x7fff001fedee = t334;
    *(uint8_t*)0x7fff001feded = t335;
    *(uint8_t*)0x7fff001fedec = t336;
    *(uint8_t*)0x7fff001fedeb = t337;
    *(uint8_t*)0x7fff001fedea = t338;
    *(uint8_t*)0x7fff001fede9 = t339;
    *(uint64_t*)0x7fff001fede8 = v3448;

    // 0x180700087: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x180700178: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x68cdb65a74d856eb;

    // 0x180700188: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3760;

    // 0x1807001bb: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x48;
    *(uint8_t*)0x7fff001fed2e = 0x21;
    *(uint8_t*)0x7fff001fed2d = 0x13;
    *(uint8_t*)0x7fff001fed2c = 0xf7;
    *(uint8_t*)0x7fff001fed2b = 0x73;
    *(uint8_t*)0x7fff001fed2a = 0x3d;
    *(uint8_t*)0x7fff001fed29 = 0xf9;
    *(uint64_t*)0x7fff001fed28 = v3831;

    // 0x180700245: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x8f;
    *(uint8_t*)0x7fff001fed7e = 0xab;
    *(uint8_t*)0x7fff001fed7d = 0x7e;
    *(uint8_t*)0x7fff001fed7c = 0x40;
    *(uint8_t*)0x7fff001fed7b = 0xe5;
    *(uint8_t*)0x7fff001fed7a = 0xe5;
    *(uint8_t*)0x7fff001fed79 = 0x5c;
    *(uint64_t*)0x7fff001fed78 = v2833;

    // 0x180700253: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4011;

    // 0x18070027d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4061;

    // 0x1807002c5: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4148;

    // 0x1807002dc: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t340;
    *(uint8_t*)0x7fff001fed76 = t341;
    *(uint8_t*)0x7fff001fed75 = t342;
    *(uint8_t*)0x7fff001fed74 = t343;
    *(uint8_t*)0x7fff001fed73 = t344;
    *(uint8_t*)0x7fff001fed72 = t345;
    *(uint8_t*)0x7fff001fed71 = t346;
    *(uint64_t*)0x7fff001fed70 = v3940;

    // 0x180700319: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4248;

    // 0x180700354: and r10d, eax
    *(bytes<0>*)<sym> = t347;

    // 0x180700357: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t348;
    *(uint8_t*)0x7fff001fedc6 = t349;
    *(uint8_t*)0x7fff001fedc5 = t350;
    *(uint8_t*)0x7fff001fedc4 = t351;
    *(uint8_t*)0x7fff001fedc3 = t352;
    *(uint8_t*)0x7fff001fedc2 = t353;
    *(uint8_t*)0x7fff001fedc1 = t354;
    *(uint64_t*)0x7fff001fedc0 = v4327;

    // 0x180700365: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t355;
    *(uint8_t*)0x7fff001fed56 = t356;
    *(uint8_t*)0x7fff001fed55 = t357;
    *(uint8_t*)0x7fff001fed54 = t358;
    *(uint8_t*)0x7fff001fed53 = t359;
    *(uint8_t*)0x7fff001fed52 = t360;
    *(uint8_t*)0x7fff001fed51 = t361;
    *(uint64_t*)0x7fff001fed50 = v4356;

    // 0x1807003b2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t362;
    *(uint8_t*)0x7fff001fed96 = t363;
    *(uint8_t*)0x7fff001fed95 = t364;
    *(uint8_t*)0x7fff001fed94 = t365;
    *(uint8_t*)0x7fff001fed93 = t366;
    *(uint8_t*)0x7fff001fed92 = t367;
    *(uint8_t*)0x7fff001fed91 = t368;
    *(uint64_t*)0x7fff001fed90 = v4442;

    // 0x1807003b9: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t369;
    *(uint8_t*)0x7fff001fed86 = t370;
    *(uint8_t*)0x7fff001fed85 = t371;
    *(uint8_t*)0x7fff001fed84 = t372;
    *(uint8_t*)0x7fff001fed83 = t373;
    *(uint8_t*)0x7fff001fed82 = t374;
    *(uint8_t*)0x7fff001fed81 = t375;
    *(uint64_t*)0x7fff001fed80 = v4446;

    // 0x1807003c3: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t376;
    *(uint8_t*)0x7fff001fed9e = t377;
    *(uint8_t*)0x7fff001fed9d = t378;
    *(uint8_t*)0x7fff001fed9c = t379;
    *(uint8_t*)0x7fff001fed9b = t380;
    *(uint8_t*)0x7fff001fed9a = t381;
    *(uint8_t*)0x7fff001fed99 = t382;
    *(uint64_t*)0x7fff001fed98 = v4034;

    // 0x18070046c: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4663;

    // 0x180700474: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4676;

    // 0x18070048b: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x8b;
    *(uint8_t*)0x7fff001fed6e = 0x34;
    *(uint8_t*)0x7fff001fed6d = 0x23;
    *(uint8_t*)0x7fff001fed6c = 0x26;
    *(uint8_t*)0x7fff001fed6b = 0x14;
    *(uint8_t*)0x7fff001fed6a = 0x2b;
    *(uint8_t*)0x7fff001fed69 = 0xd0;
    *(uint64_t*)0x7fff001fed68 = v3485;

    // 0x1807004c4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6fd1d799e44a728f;

    // 0x1807004d8: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4792;

    // 0x18070050b: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x91;
    *(uint8_t*)0x7fff001fed66 = 0x9b;
    *(uint8_t*)0x7fff001fed65 = 0xc7;
    *(uint8_t*)0x7fff001fed64 = 0x82;
    *(uint8_t*)0x7fff001fed63 = 0xdb;
    *(uint8_t*)0x7fff001fed62 = 0x11;
    *(uint8_t*)0x7fff001fed61 = 0xea;
    *(uint64_t*)0x7fff001fed60 = v4863;

    // 0x1807005e3: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x28;
    *(uint8_t*)0x7fff001fedde = 0x64;
    *(uint8_t*)0x7fff001feddd = 0x86;
    *(uint8_t*)0x7fff001feddc = 0xa4;
    *(uint8_t*)0x7fff001feddb = 0xe3;
    *(uint8_t*)0x7fff001fedda = 0x8b;
    *(uint8_t*)0x7fff001fedd9 = 0xd9;
    *(uint64_t*)0x7fff001fedd8 = v5123;

    // 0x1807005eb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t383;
    *(uint8_t*)0x7fff001fee16 = t384;
    *(uint8_t*)0x7fff001fee15 = t385;
    *(uint8_t*)0x7fff001fee14 = t386;
    *(uint8_t*)0x7fff001fee13 = t387;
    *(uint8_t*)0x7fff001fee12 = t388;
    *(uint8_t*)0x7fff001fee11 = t389;
    *(uint64_t*)0x7fff001fee10 = v5136;

    // 0x1807005f3: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x7f;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0xb6;
    *(uint64_t*)0x7fff001fedc8 = v5149;

    // 0x1807005fb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t390;
    *(uint8_t*)0x7fff001fee0e = t391;
    *(uint8_t*)0x7fff001fee0d = t392;
    *(uint8_t*)0x7fff001fee0c = t393;
    *(uint8_t*)0x7fff001fee0b = t394;
    *(uint8_t*)0x7fff001fee0a = t395;
    *(uint8_t*)0x7fff001fee09 = t396;
    *(uint64_t*)0x7fff001fee08 = v5162;

    // 0x180700606: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t397;
    *(uint8_t*)0x7fff001fee06 = t398;
    *(uint8_t*)0x7fff001fee05 = t399;
    *(uint8_t*)0x7fff001fee04 = t400;
    *(uint8_t*)0x7fff001fee03 = t401;
    *(uint8_t*)0x7fff001fee02 = t402;
    *(uint8_t*)0x7fff001fee01 = t403;
    *(uint64_t*)0x7fff001fee00 = v5175;

    // 0x180700611: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t404;
    *(uint8_t*)0x7fff001fedfe = t405;
    *(uint8_t*)0x7fff001fedfd = t406;
    *(uint8_t*)0x7fff001fedfc = t407;
    *(uint8_t*)0x7fff001fedfb = t408;
    *(uint8_t*)0x7fff001fedfa = t409;
    *(uint8_t*)0x7fff001fedf9 = t410;
    *(uint64_t*)0x7fff001fedf8 = v5188;

    // 0x18070061c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t411;
    *(uint8_t*)0x7fff001fed8e = t412;
    *(uint8_t*)0x7fff001fed8d = t413;
    *(uint8_t*)0x7fff001fed8c = t414;
    *(uint8_t*)0x7fff001fed8b = t415;
    *(uint8_t*)0x7fff001fed8a = t416;
    *(uint8_t*)0x7fff001fed89 = t417;
    *(uint64_t*)0x7fff001fed88 = v5201;

    // 0x180700643: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5222;

    // 0x180700685: mov qword ptr [rcx + r11], r12
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5281;

    // 0x1807006a1: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1926f58f273b1acb;

    // 0x180700739: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t418;
    *(uint8_t*)0x7fff001fee2e = t419;
    *(uint8_t*)0x7fff001fee2d = t420;
    *(uint8_t*)0x7fff001fee2c = t421;
    *(uint8_t*)0x7fff001fee2b = t422;
    *(uint8_t*)0x7fff001fee2a = t423;
    *(uint8_t*)0x7fff001fee29 = t424;
    *(uint64_t*)0x7fff001fee28 = v5504;

    // 0x18070077c: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5502;

    // 0x180700794: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t425;
    *(uint8_t*)0x7fff001fee16 = t426;
    *(uint8_t*)0x7fff001fee15 = t427;
    *(uint8_t*)0x7fff001fee14 = t428;
    *(uint8_t*)0x7fff001fee13 = t429;
    *(uint8_t*)0x7fff001fee12 = t430;
    *(uint8_t*)0x7fff001fee11 = t431;
    *(uint64_t*)0x7fff001fee10 = v5615;

    // 0x1807007aa: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t432;
    *(uint8_t*)0x7fff001fee0e = t433;
    *(uint8_t*)0x7fff001fee0d = t434;
    *(uint8_t*)0x7fff001fee0c = t435;
    *(uint8_t*)0x7fff001fee0b = t436;
    *(uint8_t*)0x7fff001fee0a = t437;
    *(uint8_t*)0x7fff001fee09 = t438;
    *(uint64_t*)0x7fff001fee08 = v5650;

    // 0x1807007c3: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t439;
    *(uint8_t*)0x7fff001fee06 = t440;
    *(uint8_t*)0x7fff001fee05 = t441;
    *(uint8_t*)0x7fff001fee04 = t442;
    *(uint8_t*)0x7fff001fee03 = t443;
    *(uint8_t*)0x7fff001fee02 = t444;
    *(uint8_t*)0x7fff001fee01 = t445;
    *(uint64_t*)0x7fff001fee00 = v5685;

    // 0x1807007dc: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t446;
    *(uint8_t*)0x7fff001fedfe = t447;
    *(uint8_t*)0x7fff001fedfd = t448;
    *(uint8_t*)0x7fff001fedfc = t449;
    *(uint8_t*)0x7fff001fedfb = t450;
    *(uint8_t*)0x7fff001fedfa = t451;
    *(uint8_t*)0x7fff001fedf9 = t452;
    *(uint64_t*)0x7fff001fedf8 = v5720;

    // 0x180700887: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x10;

    // 0x18070089f: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807008a9: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = t453;
    *(uint8_t*)0x7fff001fee46 = t454;
    *(uint8_t*)0x7fff001fee45 = t455;
    *(uint8_t*)0x7fff001fee44 = t456;
    *(uint8_t*)0x7fff001fee43 = t457;
    *(uint8_t*)0x7fff001fee42 = t458;
    *(uint8_t*)0x7fff001fee41 = t459;
    *(uint64_t*)0x7fff001fee40 = v6024;

    // 0x1807008b0: mov qword ptr [r15 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t460;
    *(uint8_t*)0x7fff001fee7e = t461;
    *(uint8_t*)0x7fff001fee7d = t462;
    *(uint8_t*)0x7fff001fee7c = t463;
    *(uint8_t*)0x7fff001fee7b = t464;
    *(uint8_t*)0x7fff001fee7a = t465;
    *(uint8_t*)0x7fff001fee79 = t466;
    *(uint64_t*)0x7fff001fee78 = v6037;

    // 0x1807008b8: mov qword ptr [r15 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t467;
    *(uint8_t*)0x7fff001feebe = t468;
    *(uint8_t*)0x7fff001feebd = t469;
    *(uint8_t*)0x7fff001feebc = t470;
    *(uint8_t*)0x7fff001feebb = t471;
    *(uint8_t*)0x7fff001feeba = t472;
    *(uint8_t*)0x7fff001feeb9 = t473;
    *(uint64_t*)0x7fff001feeb8 = v6050;

    // 0x1807008c0: mov qword ptr [r15 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t474;
    *(uint8_t*)0x7fff001feec6 = t475;
    *(uint8_t*)0x7fff001feec5 = t476;
    *(uint8_t*)0x7fff001feec4 = t477;
    *(uint8_t*)0x7fff001feec3 = t478;
    *(uint8_t*)0x7fff001feec2 = t479;
    *(uint8_t*)0x7fff001feec1 = t480;
    *(uint64_t*)0x7fff001feec0 = v6063;

    // 0x1807008cb: mov qword ptr [r15 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t481;
    *(uint8_t*)0x7fff001fef0e = t482;
    *(uint8_t*)0x7fff001fef0d = t483;
    *(uint8_t*)0x7fff001fef0c = t484;
    *(uint8_t*)0x7fff001fef0b = t485;
    *(uint8_t*)0x7fff001fef0a = t486;
    *(uint8_t*)0x7fff001fef09 = t487;
    *(uint64_t*)0x7fff001fef08 = v6076;

    // 0x1807008d2: mov qword ptr [r15 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t488;
    *(uint8_t*)0x7fff001fefb6 = t489;
    *(uint8_t*)0x7fff001fefb5 = t490;
    *(uint8_t*)0x7fff001fefb4 = t491;
    *(uint8_t*)0x7fff001fefb3 = t492;
    *(uint8_t*)0x7fff001fefb2 = t493;
    *(uint8_t*)0x7fff001fefb1 = t494;
    *(uint64_t*)0x7fff001fefb0 = v5882;

    // 0x18070094a: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t495;
    *(uint8_t*)0x7fff001fefde = t496;
    *(uint8_t*)0x7fff001fefdd = t497;
    *(uint8_t*)0x7fff001fefdc = t498;
    *(uint8_t*)0x7fff001fefdb = t499;
    *(uint8_t*)0x7fff001fefda = t500;
    *(uint8_t*)0x7fff001fefd9 = t501;
    *(uint64_t*)0x7fff001fefd8 = v6266;

    // 0x1807009fa: mov qword ptr [r13 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t502;
    *(uint8_t*)0x7fff001fefe6 = t503;
    *(uint8_t*)0x7fff001fefe5 = t504;
    *(uint8_t*)0x7fff001fefe4 = t505;
    *(uint8_t*)0x7fff001fefe3 = t506;
    *(uint8_t*)0x7fff001fefe2 = t507;
    *(uint8_t*)0x7fff001fefe1 = t508;
    *(uint64_t*)0x7fff001fefe0 = v6485;

    // 0x180700a67: mov qword ptr [r13 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t509;
    *(uint8_t*)0x7fff001fefee = t510;
    *(uint8_t*)0x7fff001fefed = t511;
    *(uint8_t*)0x7fff001fefec = t512;
    *(uint8_t*)0x7fff001fefeb = t513;
    *(uint8_t*)0x7fff001fefea = t514;
    *(uint8_t*)0x7fff001fefe9 = t515;
    *(uint64_t*)0x7fff001fefe8 = v6580;

    // 0x180700adc: mov qword ptr [r13 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t516;
    *(uint8_t*)0x7fff001feff6 = t517;
    *(uint8_t*)0x7fff001feff5 = t518;
    *(uint8_t*)0x7fff001feff4 = t519;
    *(uint8_t*)0x7fff001feff3 = t520;
    *(uint8_t*)0x7fff001feff2 = t521;
    *(uint8_t*)0x7fff001feff1 = t522;
    *(uint64_t*)0x7fff001feff0 = v6713;

    // 0x18040ac42: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xac;
    *(uint64_t*)0x7fff001fee38 = 0x18040ac47;

    // 0x18040ac4f: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xac;
    *(uint64_t*)0x7fff001feff8 = 0x18040ac54;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t523;
    *(uint8_t*)0x7fff001feff6 = t524;
    *(uint8_t*)0x7fff001feff5 = t525;
    *(uint8_t*)0x7fff001feff4 = t526;
    *(uint8_t*)0x7fff001feff3 = t527;
    *(uint8_t*)0x7fff001feff2 = t528;
    *(uint8_t*)0x7fff001feff1 = t529;
    *(uint64_t*)0x7fff001feff0 = v6986;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t530;
    *(uint8_t*)0x7fff001fefee = t531;
    *(uint8_t*)0x7fff001fefed = t532;
    *(uint8_t*)0x7fff001fefec = t533;
    *(uint8_t*)0x7fff001fefeb = t534;
    *(uint8_t*)0x7fff001fefea = t535;
    *(uint8_t*)0x7fff001fefe9 = t536;
    *(uint64_t*)0x7fff001fefe8 = v6990;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t537;
    *(uint8_t*)0x7fff001fefe6 = t538;
    *(uint8_t*)0x7fff001fefe5 = t539;
    *(uint8_t*)0x7fff001fefe4 = t540;
    *(uint8_t*)0x7fff001fefe3 = t541;
    *(uint8_t*)0x7fff001fefe2 = t542;
    *(uint8_t*)0x7fff001fefe1 = t543;
    *(uint64_t*)0x7fff001fefe0 = v7010;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7000;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t544;
    *(uint8_t*)0x7fff001fefd6 = t545;
    *(uint8_t*)0x7fff001fefd5 = t546;
    *(uint8_t*)0x7fff001fefd4 = t547;
    *(uint8_t*)0x7fff001fefd3 = t548;
    *(uint8_t*)0x7fff001fefd2 = t549;
    *(uint8_t*)0x7fff001fefd1 = t550;
    *(uint64_t*)0x7fff001fefd0 = v7006;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t551;
    *(uint8_t*)0x7fff001fefce = t552;
    *(uint8_t*)0x7fff001fefcd = t553;
    *(uint8_t*)0x7fff001fefcc = t554;
    *(uint8_t*)0x7fff001fefcb = t555;
    *(uint8_t*)0x7fff001fefca = t556;
    *(uint8_t*)0x7fff001fefc9 = t557;
    *(uint64_t*)0x7fff001fefc8 = v6964;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t558;
    *(uint8_t*)0x7fff001fefc6 = t559;
    *(uint8_t*)0x7fff001fefc5 = t560;
    *(uint8_t*)0x7fff001fefc4 = t561;
    *(uint8_t*)0x7fff001fefc3 = t562;
    *(uint8_t*)0x7fff001fefc2 = t563;
    *(uint8_t*)0x7fff001fefc1 = t564;
    *(uint64_t*)0x7fff001fefc0 = v7020;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t565;
    *(uint8_t*)0x7fff001fefbe = t566;
    *(uint8_t*)0x7fff001fefbd = t567;
    *(uint8_t*)0x7fff001fefbc = t568;
    *(uint8_t*)0x7fff001fefbb = t569;
    *(uint8_t*)0x7fff001fefba = t570;
    *(uint8_t*)0x7fff001fefb9 = t571;
    *(uint64_t*)0x7fff001fefb8 = v6998;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v7152;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v7152;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t572;
    *(uint8_t*)0x7fff001fefb6 = t573;
    *(uint8_t*)0x7fff001fefb5 = t574;
    *(uint8_t*)0x7fff001fefb4 = t575;
    *(uint8_t*)0x7fff001fefb3 = t576;
    *(uint8_t*)0x7fff001fefb2 = t577;
    *(uint8_t*)0x7fff001fefb1 = t578;
    *(uint64_t*)0x7fff001fefb0 = v7146;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7251;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t579;
    *(uint8_t*)0x7fff001fef86 = t580;
    *(uint8_t*)0x7fff001fef85 = t581;
    *(uint8_t*)0x7fff001fef84 = t582;
    *(uint8_t*)0x7fff001fef83 = t583;
    *(uint8_t*)0x7fff001fef82 = t584;
    *(uint8_t*)0x7fff001fef81 = t585;
    *(uint64_t*)0x7fff001fef80 = v7148;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t586;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7270;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t587;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t588;
    *(uint8_t*)0x7fff001fefa6 = t589;
    *(uint8_t*)0x7fff001fefa5 = t590;
    *(uint8_t*)0x7fff001fefa4 = t591;
    *(uint8_t*)0x7fff001fefa3 = t592;
    *(uint8_t*)0x7fff001fefa2 = t593;
    *(uint8_t*)0x7fff001fefa1 = t594;
    *(uint64_t*)0x7fff001fefa0 = v6992;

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
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;
```
