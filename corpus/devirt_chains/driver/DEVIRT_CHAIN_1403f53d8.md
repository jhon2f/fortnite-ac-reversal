# Devirtualized pseudocode — chain driver_1403f53d8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f53d8` |
| seed | `0xd211cdeb48b6969a` |
| insns_emulated | `4000` |
| expected_insns | `1895` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd255be` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1791 |
| raw mem_writes | 5845 |
| stmts after lifting | 7636 |
| constant-only writes before fold | 6116 |
| constant-only writes after fold  | 6116 |
| byte-stores coalesced | 188 |
| stmts killed by DCE | 5456 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd255c0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3198)
    t2 = zext<?>(v3222)
    t3 = zext<?>(v3225)
    t4 = zext<?>(v3240)
    t5 = zext<?>(v3248)
    t6 = (v3274 >> 0x1a)
    t7 = zext<?>(v3283)
    t8 = zext<?>(v3286)
    t9 = zext<?>(v3301)
   t10 = (v3310 >> 0x19)
   t11 = concat(0x0, (((~(v3355) & ~(v3359)) == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3380)
   t13 = (v3399 << 0x1a)
   t14 = (v3249 | v3409)
   t15 = zext<?>(v3423)
   t16 = zext<?>(v3431)
   t17 = (v3450 >> 0x34)
   t18 = (v3136 >> 0x33)
   t19 = concat(0x0, (((~(v3520) & ~(v3524)) == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3528)
   t21 = concat(0x0, ((v3543 == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v3547)
   t23 = zext<?>(v3555)
   t24 = zext<?>(v3634)
   t25 = zext<?>(v3643)
   t26 = (v3652 << 0x34)
   t27 = (v3416 & v3667)
   t28 = (v3669 | v3660)
   t29 = zext<?>(v4007)
   t30 = zext<?>(v4012)
   t31 = zext<?>(v4020)
   t32 = zext<?>(v4029)
   t33 = zext<?>(v4034)
   t34 = (v4043 >> 0x19)
   t35 = zext<?>(v4052)
   t36 = zext<?>(v4060)
   t37 = zext<?>(v4068)
   t38 = (v4076 >> 0x1a)
   t39 = zext<?>(v4087)
   t40 = concat(0x0, (((~(v4105) & ~(v4109)) == 1) ? 0x1 : 0x0))
   t41 = concat(0x0, (((~(v4122) & ~(v4126)) == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4130)
   t43 = zext<?>(v4141)
   t44 = zext<?>(v4149)
   t45 = zext<?>(v4158)
   t46 = zext<?>(v4167)
   t47 = (v4159 << 0x1a)
   t48 = (v4069 | v4175)
   t49 = (v4078 >> 0x33)
   t50 = zext<?>(v4198)
   t51 = (v4206 >> 0x34)
   t52 = concat(0x0, (((~(v4226) & ~(v4230)) == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4234)
   t54 = concat(0x0, ((v4255 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4259)
   t56 = zext<?>(v4267)
   t57 = concat(0x0, (((~(v4284) & ~(v4288)) == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4292)
   t59 = zext<?>(v4301)
   t60 = concat(0x0, ((v4322 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v4326)
   t62 = zext<?>(v4334)
   t63 = zext<?>(v4342)
   t64 = zext<?>(v4351)
   t65 = zext<?>(v4360)
   t66 = zext<?>(v4369)
   t67 = (v4182 & v4378)
   t68 = (v4370 << 0x34)
   t69 = (v4380 - v4208)
   t70 = (v4394 + v4387)
   t71 = (v4425 - v4208)
   t72 = (v4444 - v4410)
   t73 = (v4460 + v4452)
   t74 = (v4410 + v4208)
   t75 = (v5877 ^ v5873)
   t76 = (v5879 * v5873)
   t77 = (v5890 >> 0x3c)
   t78 = (v5899 >> 0x20)
   t79 = (v5901 >> (zext<64>(extract<7:0>(v5892)) & 0x3f))
   t80 = (v5908 ^ v5886)
   t81 = (v5925 * v5873)
   t82 = (v5938 ^ v5936)
   t83 = (v5942 * v5936)
   t84 = (v5953 >> 0x3c)
   t85 = (v5962 >> 0x20)
   t86 = (v5964 >> (zext<64>(extract<7:0>(v5955)) & 0x3f))
   t87 = (v5971 ^ v5949)
   t88 = (v5978 * v5936)
   t89 = (v5932 ^ v5985)
   t90 = concat(0x0, ((v6063 == 1) ? 0x1 : 0x0))
   t91 = (v6080 ^ v6078)
   t92 = (v6082 * v6078)
   t93 = (v6093 >> 0x3c)
   t94 = (v6102 >> 0x20)
   t95 = (v6104 >> (zext<64>(extract<7:0>(v6095)) & 0x3f))
   t96 = (v6111 ^ v6089)
   t97 = (v6118 * v6078)
   t98 = (v6125 ^ v5985)
   t99 = concat(0xeb4b68a5b8a334, ((v6144 == 1) ? 0x1 : 0x0))
  t100 = (v6154 ^ v6152)
  t101 = (v6156 * v6152)
  t102 = (v6167 >> 0x3c)
  t103 = (v6176 >> 0x20)
  t104 = (v6178 >> (zext<64>(extract<7:0>(v6169)) & 0x3f))
  t105 = (v6185 ^ v6163)
  t106 = (v6207 * v6152)
  t107 = zext<?>(v6218)
  t108 = concat(extract<63:8>(v6219), (((v6063 == 1) ? 0x1 : 0x0) & ((v6144 == 1) ? 0x1 : 0x0)))
  t109 = concat(extract<63:8>(v6219), 0x0)
  t110 = (v6214 ^ v5985)
  t111 = concat(0x0, ((v6257 == 1) ? 0x1 : 0x0))
  t112 = (v6263 ^ v6261)
  t113 = (v6265 * v6261)
  t114 = (v6276 >> 0x3c)
  t115 = (v6285 >> 0x20)
  t116 = (v6287 >> (zext<64>(extract<7:0>(v6278)) & 0x3f))
  t117 = (v6294 ^ v6272)
  t118 = (v6301 * v6261)
  t119 = (v6308 ^ v5985)
  t120 = (v6330 - v5403)
  t121 = (v6364 + v6356)
  t122 = (v6445 - v6438)
  t123 = (v6447 + v6455)
  t124 = (v6538 - v6534)
  t125 = (v6540 - v6438)
  t126 = (v6548 + v6455)
  t127 = (v6534 + v6438)
  t128 = (v6602 + v6594)
  t129 = (v6810 - v6814)
  t130 = (v6824 + v6816)
  t131 = (v6808 - v6814)
  t132 = (v6845 + v6838)
  t133 = (v6853 - v6861)
  t134 = (v6873 + v6865)
  t135 = (v6814 + v6889)
  t136 = -(v6889)
  t137 = (v6913 + v6897)
  t138 = concat(0x0, (((v6257 == 1) ? 0x1 : 0x0) & ((v6144 == 1) ? 0x1 : 0x0)))
  t139 = (v7287 - v7291)
  t140 = (v7301 + v7293)
  t141 = (v7320 - v7291)
  t142 = (v7322 + v7313)
  t143 = (v7330 - v7340)
  t144 = (v7352 + v7344)
  t145 = (v7291 + v7366)
  t146 = -(v7366)
  t147 = (v7390 + v7374)
  t148 = (v7468 - v7472)
  t149 = (v7482 + v7474)
  t150 = (v7466 - v7472)
  t151 = (v7501 + v7494)
  t152 = (v7509 - v7519)
  t153 = (v7531 + v7523)
  t154 = -(v7427)
  t155 = (v7456 + v7597)
  t156 = (v7627 + v7613)
  t157 = -(v7613)
  t158 = (v7619 - v7613)
  t159 = (v7635 + v7661)
  t160 = (v7651 - v7661)
  t161 = (v7643 - v7661)
  t162 = (v7472 + v7769)
  t163 = -(v7769)
  t164 = (v7793 + v7777)
  t165 = (v7818 - v7427)
  t166 = (v7834 - v7427)
  t167 = (v7830 + v7427)
  t168 = (v7836 - v7830)
  t169 = (v7820 - v7830)
  t170 = (v8070 + v6312)
  t171 = (v11123 ^ v8501)
  t172 = (v11260 - v11262)
  t173 = (v11264 + v11253)
  t174 = (v11280 - v11262)
  t175 = (v11327 + v11319)
  t176 = (v11360 * v11362)
  t177 = (v11853 * v11855)
  t178 = (v11904 * v11886)
  t179 = concat(extract<63:8>(v11886), 0x1)
  t180 = (v12138 * v12140)
  t181 = (v12182 ^ v8501)
  t182 = (v12840 * v12838)
  t183 = (v12846 >> 0x20)
  t184 = (v12855 >> 0x3c)
  t185 = (v12848 >> (zext<64>(extract<7:0>(v12857)) & 0x3f))
  t186 = (v12864 ^ v12842)
  t187 = (v12873 * v12838)
  t188 = (v12880 ^ v12834)
  t189 = (v12905 * v12884)
  t190 = -(v12907)
  t191 = (v12923 * v12884)
  t192 = (v12929 ^ v12834)
  t193 = (v12931 ^ v12925)
  t194 = (v12945 * v12884)
  t195 = (v12951 - v12947)
  t196 = extract<63:56>(v2048)
  t197 = extract<55:48>(v2048)
  t198 = extract<47:40>(v2048)
  t199 = extract<39:32>(v2048)
  t200 = extract<31:24>(v2048)
  t201 = extract<23:16>(v2048)
  t202 = extract<15:8>(v2048)
  t203 = extract<63:56>(v2050)
  t204 = extract<55:48>(v2050)
  t205 = extract<47:40>(v2050)
  t206 = extract<39:32>(v2050)
  t207 = extract<31:24>(v2050)
  t208 = extract<23:16>(v2050)
  t209 = extract<15:8>(v2050)
  t210 = extract<63:56>(v2054)
  t211 = extract<55:48>(v2054)
  t212 = extract<47:40>(v2054)
  t213 = extract<39:32>(v2054)
  t214 = extract<31:24>(v2054)
  t215 = extract<23:16>(v2054)
  t216 = extract<15:8>(v2054)
  t217 = extract<63:56>(v2058)
  t218 = extract<55:48>(v2058)
  t219 = extract<47:40>(v2058)
  t220 = extract<39:32>(v2058)
  t221 = extract<31:24>(v2058)
  t222 = extract<23:16>(v2058)
  t223 = extract<15:8>(v2058)
  t224 = extract<63:56>(v2056)
  t225 = extract<55:48>(v2056)
  t226 = extract<47:40>(v2056)
  t227 = extract<39:32>(v2056)
  t228 = extract<31:24>(v2056)
  t229 = extract<23:16>(v2056)
  t230 = extract<15:8>(v2056)
  t231 = extract<63:56>(v2051)
  t232 = extract<55:48>(v2051)
  t233 = extract<47:40>(v2051)
  t234 = extract<39:32>(v2051)
  t235 = extract<31:24>(v2051)
  t236 = extract<23:16>(v2051)
  t237 = extract<15:8>(v2051)
  t238 = extract<63:56>(v2053)
  t239 = extract<55:48>(v2053)
  t240 = extract<47:40>(v2053)
  t241 = extract<39:32>(v2053)
  t242 = extract<31:24>(v2053)
  t243 = extract<23:16>(v2053)
  t244 = extract<15:8>(v2053)
  t245 = extract<63:56>(v2055)
  t246 = extract<55:48>(v2055)
  t247 = extract<47:40>(v2055)
  t248 = extract<39:32>(v2055)
  t249 = extract<31:24>(v2055)
  t250 = extract<23:16>(v2055)
  t251 = extract<15:8>(v2055)
  t252 = extract<63:56>(v2057)
  t253 = extract<55:48>(v2057)
  t254 = extract<47:40>(v2057)
  t255 = extract<39:32>(v2057)
  t256 = extract<31:24>(v2057)
  t257 = extract<23:16>(v2057)
  t258 = extract<15:8>(v2057)
  t259 = extract<63:56>(v2403)
  t260 = extract<55:48>(v2403)
  t261 = extract<47:40>(v2403)
  t262 = extract<39:32>(v2403)
  t263 = extract<31:24>(v2403)
  t264 = extract<23:16>(v2403)
  t265 = extract<15:8>(v2403)
  t266 = extract<63:56>(v2059)
  t267 = extract<55:48>(v2059)
  t268 = extract<47:40>(v2059)
  t269 = extract<39:32>(v2059)
  t270 = extract<31:24>(v2059)
  t271 = extract<23:16>(v2059)
  t272 = extract<15:8>(v2059)
  t273 = extract<63:56>(v2049)
  t274 = extract<55:48>(v2049)
  t275 = extract<47:40>(v2049)
  t276 = extract<39:32>(v2049)
  t277 = extract<31:24>(v2049)
  t278 = extract<23:16>(v2049)
  t279 = extract<15:8>(v2049)
  t280 = extract<63:56>(v2805)
  t281 = extract<55:48>(v2805)
  t282 = extract<47:40>(v2805)
  t283 = extract<39:32>(v2805)
  t284 = extract<31:24>(v2805)
  t285 = extract<23:16>(v2805)
  t286 = extract<15:8>(v2805)
  t287 = extract<63:56>(v2994)
  t288 = extract<55:48>(v2994)
  t289 = extract<47:40>(v2994)
  t290 = extract<39:32>(v2994)
  t291 = extract<31:24>(v2994)
  t292 = extract<23:16>(v2994)
  t293 = extract<15:8>(v2994)
  t294 = extract<63:56>(v3045)
  t295 = extract<55:48>(v3045)
  t296 = extract<47:40>(v3045)
  t297 = extract<39:32>(v3045)
  t298 = extract<31:24>(v3045)
  t299 = extract<23:16>(v3045)
  t300 = extract<15:8>(v3045)
  t301 = extract<63:56>(v3097)
  t302 = extract<55:48>(v3097)
  t303 = extract<47:40>(v3097)
  t304 = extract<39:32>(v3097)
  t305 = extract<31:24>(v3097)
  t306 = extract<23:16>(v3097)
  t307 = extract<15:8>(v3097)
  t308 = extract<63:56>(v3123)
  t309 = extract<55:48>(v3123)
  t310 = extract<47:40>(v3123)
  t311 = extract<39:32>(v3123)
  t312 = extract<31:24>(v3123)
  t313 = extract<23:16>(v3123)
  t314 = extract<15:8>(v3123)
  t315 = extract<63:56>(v3138)
  t316 = extract<55:48>(v3138)
  t317 = extract<47:40>(v3138)
  t318 = extract<39:32>(v3138)
  t319 = extract<31:24>(v3138)
  t320 = extract<23:16>(v3138)
  t321 = extract<15:8>(v3138)
  t322 = extract<63:56>(v3151)
  t323 = extract<55:48>(v3151)
  t324 = extract<47:40>(v3151)
  t325 = extract<39:32>(v3151)
  t326 = extract<31:24>(v3151)
  t327 = extract<23:16>(v3151)
  t328 = extract<15:8>(v3151)
  t329 = extract<63:56>(v3164)
  t330 = extract<55:48>(v3164)
  t331 = extract<47:40>(v3164)
  t332 = extract<39:32>(v3164)
  t333 = extract<31:24>(v3164)
  t334 = extract<23:16>(v3164)
  t335 = extract<15:8>(v3164)
  t336 = extract<31:0>(v3136)
  t337 = (v3222 & 0x3ffffff)
  t338 = extract<31:24>(v3225)
  t339 = extract<23:16>(v3225)
  t340 = extract<15:8>(v3225)
  t341 = (v3198 & 0x3ffffff)
  t342 = extract<31:0>(v3276)
  t343 = (v3283 & 0x3ffffff)
  t344 = extract<31:24>(v3286)
  t345 = extract<23:16>(v3286)
  t346 = extract<15:8>(v3286)
  t347 = extract<63:56>(v3312)
  t348 = extract<55:48>(v3312)
  t349 = extract<47:40>(v3312)
  t350 = extract<39:32>(v3312)
  t351 = extract<31:24>(v3312)
  t352 = extract<23:16>(v3312)
  t353 = extract<15:8>(v3312)
  t354 = -(v3240)
  t355 = (v3301 + extract<31:0>(v3361))
  t356 = (v3380 & 0x3ffffff)
  t357 = extract<63:56>(v3136)
  t358 = extract<55:48>(v3136)
  t359 = extract<47:40>(v3136)
  t360 = extract<39:32>(v3136)
  t361 = extract<31:24>(v3136)
  t362 = extract<23:16>(v3136)
  t363 = extract<15:8>(v3136)
  t364 = extract<63:56>(v3452)
  t365 = extract<55:48>(v3452)
  t366 = extract<47:40>(v3452)
  t367 = extract<39:32>(v3452)
  t368 = extract<31:24>(v3452)
  t369 = extract<23:16>(v3452)
  t370 = extract<15:8>(v3452)
  t371 = extract<63:56>(v3479)
  t372 = extract<55:48>(v3479)
  t373 = extract<47:40>(v3479)
  t374 = extract<39:32>(v3479)
  t375 = extract<31:24>(v3479)
  t376 = extract<23:16>(v3479)
  t377 = extract<15:8>(v3479)
  t378 = -(v3423)
  t379 = extract<31:0>((v3361 + v3276))
  t380 = (v3528 & 0x3ffffff)
  t381 = (extract<31:0>(v3545) & extract<31:0>(v3361))
  t382 = (v3547 | extract<31:0>(v3526))
  t383 = extract<31:0>(v3452)
  t384 = (v3634 + v3555)
  t385 = extract<63:56>(v3676)
  t386 = extract<55:48>(v3676)
  t387 = extract<47:40>(v3676)
  t388 = extract<39:32>(v3676)
  t389 = extract<31:24>(v3676)
  t390 = extract<23:16>(v3676)
  t391 = extract<15:8>(v3676)
  t392 = extract<31:0>(v3866)
  t393 = (v4007 & extract<31:0>(v4010))
  t394 = (v4012 + v4012)
  t395 = extract<31:0>((v3866 + v4010))
  t396 = (v4029 - v4020)
  t397 = (extract<31:0>(v4045) & extract<31:0>(v3312))
  t398 = (v4029 & 0x3ffffff)
  t399 = (v4034 & 0x3ffffff)
  t400 = (extract<31:0>(v3276) + extract<31:0>(v4080))
  t401 = (v3225 - v4060)
  t402 = (v4068 - v4060)
  t403 = (v4087 + extract<31:0>(v4111))
  t404 = (v4130 & 0x3ffffff)
  t405 = (v4130 - v4052)
  t406 = (v4149 - extract<31:0>(v4128))
  t407 = (0x3ffffff & v4158)
  t408 = (extract<31:0>(v4191) & extract<31:0>(v3479))
  t409 = (v3286 - v4141)
  t410 = (extract<31:0>(v4080) + extract<31:0>(v4111))
  t411 = (v4234 & 0x3ffffff)
  t412 = (extract<31:0>(v4257) & extract<31:0>(v4111))
  t413 = (v4259 | extract<31:0>(v4232))
  t414 = (v4167 - v4141)
  t415 = (v4052 + extract<31:0>(v4128))
  t416 = -(v4292)
  t417 = (v4301 & 0x3ffffff)
  t418 = (extract<31:0>(v4324) & extract<31:0>(v4128))
  t419 = (v4326 | extract<31:0>(v4290))
  t420 = (v4334 + v4198)
  t421 = (extract<31:0>(v4210) + extract<31:0>(v3452))
  t422 = (v4351 + v4267)
  t423 = (v4360 - v4342)
  t424 = extract<63:56>(v4208)
  t425 = extract<55:48>(v4208)
  t426 = extract<47:40>(v4208)
  t427 = extract<39:32>(v4208)
  t428 = extract<31:24>(v4208)
  t429 = extract<23:16>(v4208)
  t430 = extract<15:8>(v4208)
  t431 = extract<63:56>(v4524)
  t432 = extract<55:48>(v4524)
  t433 = extract<47:40>(v4524)
  t434 = extract<39:32>(v4524)
  t435 = extract<31:24>(v4524)
  t436 = extract<23:16>(v4524)
  t437 = extract<15:8>(v4524)
  t438 = (v6041 - v6048)
  t439 = (v6129 - v6136)
  t440 = ((v6144 == 1) ? 0x1 : 0x0)
  t441 = extract<63:56>(v6194)
  t442 = extract<55:48>(v6194)
  t443 = extract<47:40>(v6194)
  t444 = extract<39:32>(v6194)
  t445 = extract<31:24>(v6194)
  t446 = extract<23:16>(v6194)
  t447 = extract<15:8>(v6194)
  t448 = extract<31:0>(v6065)
  t449 = (v6235 - v6242)
  t450 = extract<63:56>(v6312)
  t451 = extract<55:48>(v6312)
  t452 = extract<47:40>(v6312)
  t453 = extract<39:32>(v6312)
  t454 = extract<31:24>(v6312)
  t455 = extract<23:16>(v6312)
  t456 = extract<15:8>(v6312)
  t457 = extract<63:56>(v6629)
  t458 = extract<55:48>(v6629)
  t459 = extract<47:40>(v6629)
  t460 = extract<39:32>(v6629)
  t461 = extract<31:24>(v6629)
  t462 = extract<23:16>(v6629)
  t463 = extract<15:8>(v6629)
  t464 = extract<63:56>(v6791)
  t465 = extract<55:48>(v6791)
  t466 = extract<47:40>(v6791)
  t467 = extract<39:32>(v6791)
  t468 = extract<31:24>(v6791)
  t469 = extract<23:16>(v6791)
  t470 = extract<15:8>(v6791)
  t471 = extract<63:56>(v6930)
  t472 = extract<55:48>(v6930)
  t473 = extract<47:40>(v6930)
  t474 = extract<39:32>(v6930)
  t475 = extract<31:24>(v6930)
  t476 = extract<23:16>(v6930)
  t477 = extract<15:8>(v6930)
  t478 = extract<63:56>(v7237)
  t479 = extract<55:48>(v7237)
  t480 = extract<47:40>(v7237)
  t481 = extract<39:32>(v7237)
  t482 = extract<31:24>(v7237)
  t483 = extract<23:16>(v7237)
  t484 = extract<15:8>(v7237)
  t485 = extract<63:56>(v7394)
  t486 = extract<55:48>(v7394)
  t487 = extract<47:40>(v7394)
  t488 = extract<39:32>(v7394)
  t489 = extract<31:24>(v7394)
  t490 = extract<23:16>(v7394)
  t491 = extract<15:8>(v7394)
  t492 = extract<63:56>(v7717)
  t493 = extract<55:48>(v7717)
  t494 = extract<47:40>(v7717)
  t495 = extract<39:32>(v7717)
  t496 = extract<31:24>(v7717)
  t497 = extract<23:16>(v7717)
  t498 = extract<15:8>(v7717)
  t499 = extract<63:56>(v7754)
  t500 = extract<55:48>(v7754)
  t501 = extract<47:40>(v7754)
  t502 = extract<39:32>(v7754)
  t503 = extract<31:24>(v7754)
  t504 = extract<23:16>(v7754)
  t505 = extract<15:8>(v7754)
  t506 = extract<63:56>(v7797)
  t507 = extract<55:48>(v7797)
  t508 = extract<47:40>(v7797)
  t509 = extract<39:32>(v7797)
  t510 = extract<31:24>(v7797)
  t511 = extract<23:16>(v7797)
  t512 = extract<15:8>(v7797)
  t513 = extract<63:56>(v7886)
  t514 = extract<55:48>(v7886)
  t515 = extract<47:40>(v7886)
  t516 = extract<39:32>(v7886)
  t517 = extract<31:24>(v7886)
  t518 = extract<23:16>(v7886)
  t519 = extract<15:8>(v7886)
  t520 = extract<63:56>(v8078)
  t521 = extract<55:48>(v8078)
  t522 = extract<47:40>(v8078)
  t523 = extract<39:32>(v8078)
  t524 = extract<31:24>(v8078)
  t525 = extract<23:16>(v8078)
  t526 = extract<15:8>(v8078)
  t527 = extract<63:56>(v8267)
  t528 = extract<55:48>(v8267)
  t529 = extract<47:40>(v8267)
  t530 = extract<39:32>(v8267)
  t531 = extract<31:24>(v8267)
  t532 = extract<23:16>(v8267)
  t533 = extract<15:8>(v8267)
  t534 = extract<63:56>(v8307)
  t535 = extract<55:48>(v8307)
  t536 = extract<47:40>(v8307)
  t537 = extract<39:32>(v8307)
  t538 = extract<31:24>(v8307)
  t539 = extract<23:16>(v8307)
  t540 = extract<15:8>(v8307)
  t541 = extract<63:56>(v8320)
  t542 = extract<55:48>(v8320)
  t543 = extract<47:40>(v8320)
  t544 = extract<39:32>(v8320)
  t545 = extract<31:24>(v8320)
  t546 = extract<23:16>(v8320)
  t547 = extract<15:8>(v8320)
  t548 = extract<63:56>(v8411)
  t549 = extract<55:48>(v8411)
  t550 = extract<47:40>(v8411)
  t551 = extract<39:32>(v8411)
  t552 = extract<31:24>(v8411)
  t553 = extract<23:16>(v8411)
  t554 = extract<15:8>(v8411)
  t555 = extract<63:56>(v8447)
  t556 = extract<55:48>(v8447)
  t557 = extract<47:40>(v8447)
  t558 = extract<39:32>(v8447)
  t559 = extract<31:24>(v8447)
  t560 = extract<23:16>(v8447)
  t561 = extract<15:8>(v8447)
  t562 = extract<63:56>(v8462)
  t563 = extract<55:48>(v8462)
  t564 = extract<47:40>(v8462)
  t565 = extract<39:32>(v8462)
  t566 = extract<31:24>(v8462)
  t567 = extract<23:16>(v8462)
  t568 = extract<15:8>(v8462)
  t569 = extract<63:56>(v8488)
  t570 = extract<55:48>(v8488)
  t571 = extract<47:40>(v8488)
  t572 = extract<39:32>(v8488)
  t573 = extract<31:24>(v8488)
  t574 = extract<23:16>(v8488)
  t575 = extract<15:8>(v8488)
  t576 = extract<63:56>(v8501)
  t577 = extract<55:48>(v8501)
  t578 = extract<47:40>(v8501)
  t579 = extract<39:32>(v8501)
  t580 = extract<31:24>(v8501)
  t581 = extract<23:16>(v8501)
  t582 = extract<15:8>(v8501)
  t583 = extract<63:56>(v8514)
  t584 = extract<55:48>(v8514)
  t585 = extract<47:40>(v8514)
  t586 = extract<39:32>(v8514)
  t587 = extract<31:24>(v8514)
  t588 = extract<23:16>(v8514)
  t589 = extract<15:8>(v8514)
  t590 = extract<63:56>(v8527)
  t591 = extract<55:48>(v8527)
  t592 = extract<47:40>(v8527)
  t593 = extract<39:32>(v8527)
  t594 = extract<31:24>(v8527)
  t595 = extract<23:16>(v8527)
  t596 = extract<15:8>(v8527)
  t597 = extract<63:56>(v8540)
  t598 = extract<55:48>(v8540)
  t599 = extract<47:40>(v8540)
  t600 = extract<39:32>(v8540)
  t601 = extract<31:24>(v8540)
  t602 = extract<23:16>(v8540)
  t603 = extract<15:8>(v8540)
  t604 = extract<63:56>(v8553)
  t605 = extract<55:48>(v8553)
  t606 = extract<47:40>(v8553)
  t607 = extract<39:32>(v8553)
  t608 = extract<31:24>(v8553)
  t609 = extract<23:16>(v8553)
  t610 = extract<15:8>(v8553)
  t611 = extract<63:56>(v9941)
  t612 = extract<55:48>(v9941)
  t613 = extract<47:40>(v9941)
  t614 = extract<39:32>(v9941)
  t615 = extract<31:24>(v9941)
  t616 = extract<23:16>(v9941)
  t617 = extract<15:8>(v9941)
  t618 = extract<63:56>(v11341)
  t619 = extract<55:48>(v11341)
  t620 = extract<47:40>(v11341)
  t621 = extract<39:32>(v11341)
  t622 = extract<31:24>(v11341)
  t623 = extract<23:16>(v11341)
  t624 = extract<15:8>(v11341)
  t625 = extract<63:56>(v11374)
  t626 = extract<55:48>(v11374)
  t627 = extract<47:40>(v11374)
  t628 = extract<39:32>(v11374)
  t629 = extract<31:24>(v11374)
  t630 = extract<23:16>(v11374)
  t631 = extract<15:8>(v11374)
  t632 = extract<63:56>(v12013)
  t633 = extract<55:48>(v12013)
  t634 = extract<47:40>(v12013)
  t635 = extract<39:32>(v12013)
  t636 = extract<31:24>(v12013)
  t637 = extract<23:16>(v12013)
  t638 = extract<15:8>(v12013)
  t639 = extract<63:56>(v12026)
  t640 = extract<55:48>(v12026)
  t641 = extract<47:40>(v12026)
  t642 = extract<39:32>(v12026)
  t643 = extract<31:24>(v12026)
  t644 = extract<23:16>(v12026)
  t645 = extract<15:8>(v12026)
  t646 = extract<63:56>(v11878)
  t647 = extract<55:48>(v11878)
  t648 = extract<47:40>(v11878)
  t649 = extract<39:32>(v11878)
  t650 = extract<31:24>(v11878)
  t651 = extract<23:16>(v11878)
  t652 = extract<15:8>(v11878)
  t653 = extract<63:56>(v12119)
  t654 = extract<55:48>(v12119)
  t655 = extract<47:40>(v12119)
  t656 = extract<39:32>(v12119)
  t657 = extract<31:24>(v12119)
  t658 = extract<23:16>(v12119)
  t659 = extract<15:8>(v12119)
  t660 = extract<63:56>(v12152)
  t661 = extract<55:48>(v12152)
  t662 = extract<47:40>(v12152)
  t663 = extract<39:32>(v12152)
  t664 = extract<31:24>(v12152)
  t665 = extract<23:16>(v12152)
  t666 = extract<15:8>(v12152)
  t667 = extract<63:56>(v12712)
  t668 = extract<55:48>(v12712)
  t669 = extract<47:40>(v12712)
  t670 = extract<39:32>(v12712)
  t671 = extract<31:24>(v12712)
  t672 = extract<23:16>(v12712)
  t673 = extract<15:8>(v12712)
  t674 = extract<63:56>(v12720)
  t675 = extract<55:48>(v12720)
  t676 = extract<47:40>(v12720)
  t677 = extract<39:32>(v12720)
  t678 = extract<31:24>(v12720)
  t679 = extract<23:16>(v12720)
  t680 = extract<15:8>(v12720)
  t681 = extract<63:56>(v12752)
  t682 = extract<55:48>(v12752)
  t683 = extract<47:40>(v12752)
  t684 = extract<39:32>(v12752)
  t685 = extract<31:24>(v12752)
  t686 = extract<23:16>(v12752)
  t687 = extract<15:8>(v12752)
  t688 = extract<63:56>(v12750)
  t689 = extract<55:48>(v12750)
  t690 = extract<47:40>(v12750)
  t691 = extract<39:32>(v12750)
  t692 = extract<31:24>(v12750)
  t693 = extract<23:16>(v12750)
  t694 = extract<15:8>(v12750)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400a76ba: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140662386: mov rbp, rsp
    rbp = v2770;

    // 0x140662390: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14066239b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1406623ad: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1406623b5: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x140662439: imul rdx, rax
    rdx = v2980;

    // 0x14066243d: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14066245a: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140662469: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140662496: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1406624a5: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1406624b4: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1406624c3: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x1406624cb: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1406624da: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1406624e9: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14066250d: lea r13d, [rdx + r10]
    r13 = t1;

    // 0x140662511: mov esi, r13d
    rsi = t1;

    // 0x140662514: sub r13d, eax
    r13 = t1;

    // 0x140662522: mov eax, r10d
    rax = t2;

    // 0x140662525: and eax, r12d
    rax = t3;

    // 0x14066252b: and esi, r12d
    rsi = t4;

    // 0x14066252e: and r13d, r12d
    r13 = t5;

    // 0x140662531: mov rax, rdx
    rax = v3179;

    // 0x14066253e: mov r14, r10
    r14 = v3136;

    // 0x140662541: shr r14, 0x1a
    r14 = t6;

    // 0x140662545: mov ecx, r14d
    rcx = t7;

    // 0x140662548: and ecx, r12d
    rcx = t8;

    // 0x14066254e: add eax, r14d
    rax = t9;

    // 0x140662551: mov rcx, r10
    rcx = v3136;

    // 0x140662554: shr rcx, 0x19
    rcx = t10;

    // 0x14066255c: mov r8, rdx
    r8 = v3179;

    // 0x14066256a: seta dil
    rdi = t11;

    // 0x140662578: add eax, edi
    rax = t12;

    // 0x14066257a: mov ebx, eax
    rbx = t12;

    // 0x14066257c: sub eax, r8d
    rax = t12;

    // 0x14066257f: sub eax, r9d
    rax = t12;

    // 0x140662582: mov r11d, eax
    r11 = t12;

    // 0x140662585: shl rax, 0x1a
    rax = t13;

    // 0x140662589: or r13, rax
    r13 = t14;

    // 0x14066258c: and ebx, r12d
    rbx = t15;

    // 0x14066258f: and r11d, r12d
    r11 = t16;

    // 0x140662599: mov rax, r10
    rax = v3136;

    // 0x14066259c: shr rax, 0x34
    rax = t17;

    // 0x1406625a4: mov rax, rdx
    rax = v3179;

    // 0x1406625ab: shr r10, 0x33
    r10 = t18;

    // 0x1406625bf: seta cl
    rcx = t19;

    // 0x1406625c2: lea esi, [rdi + r14]
    rsi = t20;

    // 0x1406625cf: sete r10b
    r10 = t21;

    // 0x1406625d3: and r10d, edi
    r10 = t22;

    // 0x1406625d6: or r10d, ecx
    r10 = t23;

    // 0x1406625fb: add eax, dword ptr [rbp - 0x20]
    rax = t24;

    // 0x1406625fe: add eax, r10d
    rax = t25;

    // 0x140662601: sub eax, esi
    rax = t25;

    // 0x140662603: shl rax, 0x34
    rax = t26;

    // 0x140662611: and r13, rcx
    r13 = t27;

    // 0x140662614: or r13, rax
    r13 = t28;

    // 0x140662621: mov r8, qword ptr [rbp - 0x28]
    r8 = v2833;

    // 0x140662635: mov rsi, rax
    rsi = v3696;

    // 0x140662648: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2902;

    // 0x14066264c: imul rcx, rbx
    rcx = v3715;

    // 0x140662653: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2951;

    // 0x140662667: mov r11, qword ptr [rbp - 0x80]
    r11 = v2872;

    // 0x14066266b: imul rsi, r11
    rsi = v3749;

    // 0x140662682: mov r10, rdi
    r10 = v3780;

    // 0x14066268f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3015;

    // 0x1406626b7: mov r9, qword ptr [rbp - 0x90]
    r9 = v2831;

    // 0x1406626c8: add rcx, rdi
    rcx = v3844;

    // 0x1406626d5: mov rsi, qword ptr [rdx + rcx]
    rsi = v3676;

    // 0x1406626f6: imul r13, rbx
    r13 = v3887;

    // 0x1406626fd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2951;

    // 0x140662711: imul rax, r11
    rax = v3919;

    // 0x14066273f: mov r8, r10
    r8 = v3782;

    // 0x140662749: add r13, rdx
    r13 = v3974;

    // 0x14066274c: mov eax, esi
    rax = t29;

    // 0x14066274e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3136;

    // 0x140662755: and eax, ecx
    rax = t30;

    // 0x140662757: add eax, eax
    rax = t31;

    // 0x140662759: lea r9d, [rsi + rcx]
    r9 = t32;

    // 0x14066275d: mov edx, r9d
    rdx = t32;

    // 0x140662760: sub r9d, eax
    r9 = t33;

    // 0x140662763: mov rax, rsi
    rax = v3866;

    // 0x140662766: shr rax, 0x19
    rax = t34;

    // 0x14066276a: and eax, dword ptr [rbp - 0x58]
    rax = t35;

    // 0x14066276d: and edx, r12d
    rdx = t36;

    // 0x140662770: and r9d, r12d
    r9 = t37;

    // 0x140662773: mov r11, rsi
    r11 = v3866;

    // 0x140662776: mov rdi, rsi
    rdi = v3866;

    // 0x140662779: shr r11, 0x1a
    r11 = t38;

    // 0x14066277d: add r14d, r11d
    r14 = t39;

    // 0x140662785: seta sil
    rsi = t40;

    // 0x14066278e: seta cl
    rcx = t41;

    // 0x140662791: add r14d, esi
    r14 = t42;

    // 0x140662794: mov ebx, r14d
    rbx = t42;

    // 0x140662797: and ebx, r12d
    rbx = t43;

    // 0x14066279a: sub r14d, eax
    r14 = t44;

    // 0x14066279d: sub r14d, ecx
    r14 = t45;

    // 0x1406627a0: and r12d, r14d
    r12 = t46;

    // 0x1406627a3: shl r14, 0x1a
    r14 = t47;

    // 0x1406627a7: or r9, r14
    r9 = t48;

    // 0x1406627aa: mov r10, rdi
    r10 = v4078;

    // 0x1406627ad: shr rdi, 0x33
    rdi = t49;

    // 0x1406627b1: and edi, dword ptr [rbp - 0x48]
    rdi = t50;

    // 0x1406627b4: mov rdx, r10
    rdx = v4189;

    // 0x1406627b7: mov r15, r10
    r15 = v4189;

    // 0x1406627ba: shr rdx, 0x34
    rdx = t51;

    // 0x1406627c4: seta r14b
    r14 = t52;

    // 0x1406627c8: add r11d, esi
    r11 = t53;

    // 0x1406627d5: sete r10b
    r10 = t54;

    // 0x1406627d9: and r10d, esi
    r10 = t55;

    // 0x1406627dc: or r10d, r14d
    r10 = t56;

    // 0x1406627e4: seta sil
    rsi = t57;

    // 0x1406627e8: add eax, ecx
    rax = t58;

    // 0x1406627ea: neg eax
    rax = t59;

    // 0x1406627f3: sete bl
    rbx = t60;

    // 0x1406627f6: and ebx, ecx
    rbx = t61;

    // 0x1406627f8: or ebx, esi
    rbx = t62;

    // 0x1406627fa: add ebx, edi
    rbx = t63;

    // 0x1406627fc: add edx, dword ptr [rbp - 0x20]
    rdx = t64;

    // 0x1406627ff: add edx, r10d
    rdx = t65;

    // 0x140662802: sub edx, ebx
    rdx = t66;

    // 0x14066280e: and r9, rax
    r9 = t67;

    // 0x140662811: shl rdx, 0x34
    rdx = t68;

    // 0x140662815: sub r9, r15
    r9 = t69;

    // 0x140662818: add r9, rdx
    r9 = t70;

    // 0x14066281b: imul r9, qword ptr [rbp - 0x10]
    r9 = v4402;

    // 0x14066282a: mov r14, qword ptr [rbp - 0x28]
    r14 = v2833;

    // 0x14066283c: sub rax, r15
    rax = t71;

    // 0x14066283f: sub rax, r9
    rax = t72;

    // 0x14066284c: add rsi, rax
    rsi = t73;

    // 0x14066284f: add r9, r15
    r9 = t74;

    // 0x14066285c: mov r15, qword ptr [rbp - 0x88]
    r15 = v3110;

    // 0x140662863: mov rdx, r15
    rdx = v4480;

    // 0x140662866: xor rdx, rax
    rdx = v4478;

    // 0x14066286d: mov rcx, rdx
    rcx = v4491;

    // 0x140662874: mov rdi, rdx
    rdi = v4491;

    // 0x14066287b: shr rdi, cl
    rdi = v4506;

    // 0x140662882: add rsi, r9
    rsi = v4470;

    // 0x14066289a: mov rdx, r15
    rdx = v4480;

    // 0x14066289d: xor rdx, rax
    rdx = v4554;

    // 0x1406628a4: mov rcx, rdx
    rcx = v4565;

    // 0x1406628ab: mov r10, rdx
    r10 = v4565;

    // 0x1406628bf: mov r8, r15
    r8 = v4480;

    // 0x1406628c2: xor r8, rsi
    r8 = v4594;

    // 0x1406628c9: mov rcx, r8
    rcx = v4605;

    // 0x1406628d0: mov r9, r8
    r9 = v4605;

    // 0x140662925: mov r8, r15
    r8 = v4480;

    // 0x140662928: xor r8, rax
    r8 = v4720;

    // 0x14066292f: mov rcx, r8
    rcx = v4731;

    // 0x140662936: mov r9, r8
    r9 = v4731;

    // 0x140662975: mov r8, r15
    r8 = v4480;

    // 0x140662978: xor r8, rsi
    r8 = v4823;

    // 0x14066297f: mov rcx, r8
    rcx = v4834;

    // 0x140662986: mov r9, r8
    r9 = v4834;

    // 0x1406629be: mov r11, rcx
    r11 = v4915;

    // 0x1406629de: mov rsi, rcx
    rsi = v4937;

    // 0x1406629e1: mov rbx, rcx
    rbx = v4937;

    // 0x1406629eb: mov rcx, rsi
    rcx = v4954;

    // 0x1406629f2: mov rdi, rsi
    rdi = v4954;

    // 0x140662a06: mov r9, rbx
    r9 = v4945;

    // 0x140662a10: mov rcx, r9
    rcx = v4994;

    // 0x140662a17: mov r10, r9
    r10 = v4994;

    // 0x140662a33: mov r9, qword ptr [rbp - 0x10]
    r9 = v2902;

    // 0x140662a3d: mov r12, r14
    r12 = v4416;

    // 0x140662a4a: sub rax, rdx
    rax = v5062;

    // 0x140662a54: imul rax, rcx
    rax = v5064;

    // 0x140662a76: mov r10, rbx
    r10 = v4945;

    // 0x140662a80: mov rcx, r10
    rcx = v5120;

    // 0x140662a87: mov r11, r10
    r11 = v5120;

    // 0x140662ab6: mov r11, rbx
    r11 = v4945;

    // 0x140662ac7: mov rcx, r11
    rcx = v5202;

    // 0x140662ace: mov r14, r11
    r14 = v5202;

    // 0x140662aff: mov r10, rsi
    r10 = v5283;

    // 0x140662b0c: mov r8, rbx
    r8 = v4945;

    // 0x140662b16: mov rcx, r8
    rcx = v5298;

    // 0x140662b1d: mov r11, r8
    r11 = v5298;

    // 0x140662b27: mov rcx, r10
    rcx = v5285;

    // 0x140662b3e: add rax, rdx
    rax = v5085;

    // 0x140662b55: add rdx, rax
    rdx = v5365;

    // 0x140662b58: mov r10, rdx
    r10 = v5395;

    // 0x140662b65: mov rsi, r15
    rsi = v4480;

    // 0x140662b68: xor rsi, rax
    rsi = v5405;

    // 0x140662b6f: mov rcx, rsi
    rcx = v5416;

    // 0x140662b76: mov rdx, rsi
    rdx = v5416;

    // 0x140662b8d: mov r8, r15
    r8 = v4480;

    // 0x140662b90: xor r8, rdi
    r8 = v5452;

    // 0x140662b97: mov rcx, r8
    rcx = v5463;

    // 0x140662b9e: mov rsi, r8
    rsi = v5463;

    // 0x140662bc0: mov rdi, r15
    rdi = v4480;

    // 0x140662bc3: mov r14, r15
    r14 = v4480;

    // 0x140662bc6: xor rdi, rax
    rdi = v5514;

    // 0x140662bcd: mov rcx, rdi
    rcx = v5527;

    // 0x140662bd4: mov r8, rdi
    r8 = v5527;

    // 0x140662c0e: mov r15, r12
    r15 = v5060;

    // 0x140662c11: mov r11, qword ptr [rbp - 0x80]
    r11 = v2872;

    // 0x140662c41: mov rdi, r14
    rdi = v5518;

    // 0x140662c44: xor rdi, rsi
    rdi = v5654;

    // 0x140662c4b: mov rcx, rdi
    rcx = v5665;

    // 0x140662c52: mov r8, rdi
    r8 = v5665;

    // 0x140662c7c: mov r8, rsi
    r8 = v5736;

    // 0x140662c89: mov rdi, r14
    rdi = v5518;

    // 0x140662c8c: xor rdi, rsi
    rdi = v5740;

    // 0x140662c93: mov rcx, rdi
    rcx = v5751;

    // 0x140662c9a: mov r11, rdi
    r11 = v5751;

    // 0x140662caa: mov r14, r8
    r14 = v5782;

    // 0x140662cc2: mov rax, r11
    rax = v5813;

    // 0x140662ccc: mov rdi, r9
    rdi = v5641;

    // 0x140662cd3: sub rax, r9
    rax = v5833;

    // 0x140662ce0: mov r12, qword ptr [rbp - 0x50]
    r12 = v4208;

    // 0x140662ce4: mov r8, r12
    r8 = v5875;

    // 0x140662ce7: xor r8, rdx
    r8 = t75;

    // 0x140662cea: imul r8, rdx
    r8 = t76;

    // 0x140662cee: mov rcx, r8
    rcx = v5886;

    // 0x140662cf1: shr rcx, 0x3c
    rcx = t77;

    // 0x140662cf5: mov rsi, r8
    rsi = v5886;

    // 0x140662cf8: shr rsi, 0x20
    rsi = t78;

    // 0x140662cfc: shr rsi, cl
    rsi = t79;

    // 0x140662d0c: xor rsi, r8
    rsi = t80;

    // 0x140662d0f: imul rsi, rdx
    rsi = t81;

    // 0x140662d1d: mov r8, r12
    r8 = v5875;

    // 0x140662d20: mov rbx, r12
    rbx = v5875;

    // 0x140662d23: xor r8, rdx
    r8 = t82;

    // 0x140662d26: imul r8, rdx
    r8 = t83;

    // 0x140662d2a: mov rcx, r8
    rcx = v5949;

    // 0x140662d2d: shr rcx, 0x3c
    rcx = t84;

    // 0x140662d31: mov rax, r8
    rax = v5949;

    // 0x140662d34: shr rax, 0x20
    rax = t85;

    // 0x140662d38: shr rax, cl
    rax = t86;

    // 0x140662d3b: xor rax, r8
    rax = t87;

    // 0x140662d3e: imul rax, rdx
    rax = t88;

    // 0x140662d49: mov r12, qword ptr [rbp - 0x98]
    r12 = v3782;

    // 0x140662d57: add r14, r10
    r14 = v5403;

    // 0x140662d72: xor rsi, rax
    rsi = t89;

    // 0x140662d85: sete r10b
    r10 = t90;

    // 0x140662d9a: mov r11, rbx
    r11 = v5940;

    // 0x140662d9d: xor r11, rsi
    r11 = t91;

    // 0x140662da0: imul r11, rsi
    r11 = t92;

    // 0x140662da4: mov rcx, r11
    rcx = v6089;

    // 0x140662da7: shr rcx, 0x3c
    rcx = t93;

    // 0x140662dab: mov r15, r11
    r15 = v6089;

    // 0x140662dae: shr r15, 0x20
    r15 = t94;

    // 0x140662db2: shr r15, cl
    r15 = t95;

    // 0x140662db5: xor r15, r11
    r15 = t96;

    // 0x140662db8: imul r15, rsi
    r15 = t97;

    // 0x140662dbc: xor r15, rax
    r15 = t98;

    // 0x140662dcc: sete dl
    rdx = t99;

    // 0x140662ddc: mov r11, rbx
    r11 = v5940;

    // 0x140662ddf: xor r11, rsi
    r11 = t100;

    // 0x140662de2: imul r11, rsi
    r11 = t101;

    // 0x140662de6: mov rcx, r11
    rcx = v6163;

    // 0x140662de9: shr rcx, 0x3c
    rcx = t102;

    // 0x140662ded: mov r15, r11
    r15 = v6163;

    // 0x140662df0: shr r15, 0x20
    r15 = t103;

    // 0x140662df4: shr r15, cl
    r15 = t104;

    // 0x140662e01: mov r8, qword ptr [rbp - 0x40]
    r8 = v4524;

    // 0x140662e09: xor r15, r11
    r15 = t105;

    // 0x140662e0c: imul r15, rsi
    r15 = t106;

    // 0x140662e10: mov r13d, r10d
    r13 = t107;

    // 0x140662e13: and r13b, dl
    r13 = t108;

    // 0x140662e16: and r13b, r12b
    r13 = t109;

    // 0x140662e19: xor r15, rax
    r15 = t110;

    // 0x140662e2b: sete sil
    rsi = t111;

    // 0x140662e39: mov r12, rbx
    r12 = v5940;

    // 0x140662e3c: xor r12, r11
    r12 = t112;

    // 0x140662e3f: imul r12, r11
    r12 = t113;

    // 0x140662e43: mov rcx, r12
    rcx = v6272;

    // 0x140662e46: shr rcx, 0x3c
    rcx = t114;

    // 0x140662e4a: mov rbx, r12
    rbx = v6272;

    // 0x140662e4d: shr rbx, 0x20
    rbx = t115;

    // 0x140662e51: shr rbx, cl
    rbx = t116;

    // 0x140662e54: xor rbx, r12
    rbx = t117;

    // 0x140662e57: imul rbx, r11
    rbx = t118;

    // 0x140662e5b: xor rbx, rax
    rbx = t119;

    // 0x140662e65: mov rax, rbx
    rax = v6312;

    // 0x140662e68: sub rax, qword ptr [rbp - 0x68]
    rax = t120;

    // 0x140662e6c: sub rax, qword ptr [rbp - 0x70]
    rax = v6332;

    // 0x140662e70: sub rax, r9
    rax = v6340;

    // 0x140662e73: sub rax, rdi
    rax = v6348;

    // 0x140662e80: add rcx, rax
    rcx = t121;

    // 0x140662e8a: add r14, rdi
    r14 = v6374;

    // 0x140662ea4: mov rbx, rdx
    rbx = v6402;

    // 0x140662ea7: add rax, rcx
    rax = v6392;

    // 0x140662eaa: mov r8, rax
    r8 = v6415;

    // 0x140662ebf: mov r10, qword ptr [rbp - 0x78]
    r10 = v2805;

    // 0x140662ec3: sub r10, rax
    r10 = t122;

    // 0x140662ed0: add r10, rcx
    r10 = t123;

    // 0x140662ed3: mov r9, qword ptr [rbp - 0x10]
    r9 = v5782;

    // 0x140662ed7: or r9, qword ptr [rbp - 0x58]
    r9 = v5628;

    // 0x140662edb: mov rdx, r9
    rdx = v6467;

    // 0x140662ee2: mov r13, qword ptr [rbp - 0x20]
    r13 = v5072;

    // 0x140662ef0: or rdx, qword ptr [rbp - 0x60]
    rdx = v6489;

    // 0x140662ef4: mov r12, qword ptr [rbp - 0xe0]
    r12 = v5329;

    // 0x140662efb: or rdx, r12
    rdx = v6507;

    // 0x140662f02: imul rdx, r10
    rdx = v6457;

    // 0x140662f06: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3151;

    // 0x140662f0d: sub rdi, rdx
    rdi = t124;

    // 0x140662f10: sub rdi, rax
    rdi = t125;

    // 0x140662f13: add rdi, rcx
    rdi = t126;

    // 0x140662f16: mov r11, qword ptr [rbp - 0x38]
    r11 = v6024;

    // 0x140662f1e: sub r10, rdi
    r10 = v6457;

    // 0x140662f24: add rdx, rax
    rdx = t127;

    // 0x140662f27: add rdx, rdi
    rdx = v6586;

    // 0x140662f34: add rax, rdx
    rax = t128;

    // 0x140662f37: mov rdi, rbx
    rdi = v6413;

    // 0x140662f42: add rax, r10
    rax = v6604;

    // 0x140662f45: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2673;

    // 0x140662f53: mov r8, r15
    r8 = v6637;

    // 0x140662f79: or r9, r11
    r9 = v6467;

    // 0x140662f7c: or r9, rdi
    r9 = v6698;

    // 0x140662f90: or rdx, r9
    rdx = v6705;

    // 0x140662f97: imul rax, rdx
    rax = v6665;

    // 0x140662fb0: imul rax, rdx
    rax = v6775;

    // 0x140662fc1: imul rcx, qword ptr [rbp - 0x120]
    rcx = v2994;

    // 0x140662fd7: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2831;

    // 0x140662fe2: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3045;

    // 0x140662fe9: sub rax, rdi
    rax = t129;

    // 0x140662ff6: add rcx, rax
    rcx = t130;

    // 0x140663003: mov r14, qword ptr [rbp - 0x28]
    r14 = v2833;

    // 0x14066300a: sub rdx, rdi
    rdx = t131;

    // 0x14066300d: add rdx, rax
    rdx = t132;

    // 0x140663010: imul rcx, r13
    rcx = v6826;

    // 0x140663014: sub rdx, rcx
    rdx = t133;

    // 0x140663021: add rax, rdx
    rax = t134;

    // 0x140663028: mov r10, r12
    r10 = v6514;

    // 0x14066302b: add rax, rcx
    rax = v6861;

    // 0x14066302e: add rdi, rax
    rdi = t135;

    // 0x140663031: neg rax
    rax = t136;

    // 0x140663034: imul rax, r9
    rax = v6905;

    // 0x140663038: mov r13, r9
    r13 = v6705;

    // 0x140663042: add rax, rdi
    rax = t137;

    // 0x140663052: mov r12, qword ptr [rbp - 0x130]
    r12 = v3084;

    // 0x140663066: mov r15, qword ptr [rbp - 0x138]
    r15 = v3071;

    // 0x140663087: and sil, byte ptr [rbp - 3]
    rsi = t138;

    // 0x14066308b: mov rax, qword ptr [rbp - 0x98]
    rax = v3782;

    // 0x140663092: mov r12, qword ptr [rbp - 0x80]
    r12 = v2872;

    // 0x1406630a0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6065;

    // 0x1406630c9: or rax, rsi
    rax = v7075;

    // 0x1406630cc: or rax, rcx
    rax = v7084;

    // 0x1406630d3: mul rdx
    rax = v6971;

    // 0x1406630d6: add rdx, r15
    rdx = v7098;

    // 0x1406630dc: adc rdx, r9
    rdx = v6957;

    // 0x140663107: mov rax, qword ptr [rbp - 0xf8]
    rax = v4707;

    // 0x14066310e: or rax, r11
    rax = v7173;

    // 0x140663118: or rax, qword ptr [rbp - 0x100]
    rax = v7182;

    // 0x140663126: mov r12, r10
    r12 = v6887;

    // 0x140663129: or rax, r10
    rax = v7196;

    // 0x14066312c: or rax, qword ptr [rbp - 0x40]
    rax = v7205;

    // 0x140663130: mov rcx, rax
    rcx = v7212;

    // 0x14066313d: imul rax, rcx
    rax = v7221;

    // 0x14066314e: imul rcx, qword ptr [rbp - 0x140]
    rcx = v3097;

    // 0x140663167: imul rax, qword ptr [rbp - 0x30]
    rax = v7252;

    // 0x140663192: mov r10, qword ptr [rbp - 0x90]
    r10 = v2831;

    // 0x14066319d: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3123;

    // 0x1406631a4: sub rax, rsi
    rax = t139;

    // 0x1406631b1: add rcx, rax
    rcx = t140;

    // 0x1406631c1: mov rdx, r10
    rdx = v7285;

    // 0x1406631c4: sub rdx, rsi
    rdx = t141;

    // 0x1406631c7: add rdx, rax
    rdx = t142;

    // 0x1406631ca: mov r11, qword ptr [rbp - 0x20]
    r11 = v5072;

    // 0x1406631ce: imul rcx, r11
    rcx = v7303;

    // 0x1406631d2: sub rdx, rcx
    rdx = t143;

    // 0x1406631df: add rax, rdx
    rax = t144;

    // 0x1406631e6: add rax, rcx
    rax = v7340;

    // 0x1406631e9: add rsi, rax
    rsi = t145;

    // 0x1406631ec: neg rax
    rax = t146;

    // 0x1406631ef: imul rax, r13
    rax = v7382;

    // 0x1406631f3: add rax, rsi
    rax = t147;

    // 0x140663207: mov rax, qword ptr [rbp - 0x60]
    rax = v4915;

    // 0x14066321d: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3136;

    // 0x140663268: mov rcx, r10
    rcx = v7285;

    // 0x14066326f: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3151;

    // 0x140663276: sub rax, rbx
    rax = t148;

    // 0x140663283: add r10, rax
    r10 = t149;

    // 0x140663293: sub rcx, rbx
    rcx = t150;

    // 0x140663296: add rcx, rax
    rcx = t151;

    // 0x140663299: mov r14, r11
    r14 = v7338;

    // 0x14066329c: imul r10, r11
    r10 = v7484;

    // 0x1406632a0: sub rcx, r10
    rcx = t152;

    // 0x1406632ad: add rax, rcx
    rax = t153;

    // 0x1406632be: lea r11, [r8 + r13]
    r11 = v7545;

    // 0x1406632c2: mov rcx, r14
    rcx = v7517;

    // 0x1406632c5: imul r11, r14
    r11 = v7547;

    // 0x1406632e1: or r12, rcx
    r12 = v7549;

    // 0x1406632e4: mov rcx, rdi
    rcx = v7441;

    // 0x1406632e7: sub rcx, r15
    rcx = t154;

    // 0x1406632ea: add rdx, rcx
    rdx = t155;

    // 0x1406632ed: imul rdx, r12
    rdx = v7605;

    // 0x1406632f8: add r12, rcx
    r12 = v7597;

    // 0x1406632fb: add rsi, r15
    rsi = v7427;

    // 0x1406632fe: add rsi, rdx
    rsi = t156;

    // 0x140663301: sub rdi, rdx
    rdi = t157;

    // 0x140663304: sub r12, rdx
    r12 = t158;

    // 0x140663307: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6467;

    // 0x14066330b: imul rcx, rdi
    rcx = v7643;

    // 0x14066330f: add rsi, rcx
    rsi = t159;

    // 0x140663312: sub r12, rcx
    r12 = t160;

    // 0x140663315: sub rdi, rcx
    rdi = t161;

    // 0x140663318: mov r11, qword ptr [rbp - 0x38]
    r11 = v6024;

    // 0x140663320: add rsi, r12
    rsi = v7665;

    // 0x140663323: sub rdi, r12
    rdi = v7681;

    // 0x140663326: mov r12, qword ptr [rbp - 0x40]
    r12 = v6413;

    // 0x14066332e: add rdi, rsi
    rdi = v7695;

    // 0x140663331: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2673;

    // 0x140663349: imul rcx, qword ptr [rbp - 0x30]
    rcx = v7738;

    // 0x14066335b: imul rdx, qword ptr [rbp - 0x150]
    rdx = v3138;

    // 0x14066336a: add rax, r10
    rax = v7519;

    // 0x14066336d: add rbx, rax
    rbx = t162;

    // 0x140663370: neg rax
    rax = t163;

    // 0x140663373: imul rax, qword ptr [rbp - 0xd8]
    rax = v7785;

    // 0x14066337b: add rax, rbx
    rax = t164;

    // 0x140663385: mov rdi, rsi
    rdi = v7725;

    // 0x140663388: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3164;

    // 0x14066338f: sub rcx, r15
    rcx = t165;

    // 0x140663392: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6516;

    // 0x140663396: imul rsi, rcx
    rsi = v7820;

    // 0x14066339a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4208;

    // 0x14066339e: sub rdx, r15
    rdx = t166;

    // 0x1406633a1: lea rax, [rsi + r15]
    rax = t167;

    // 0x1406633a5: sub rdx, rsi
    rdx = t168;

    // 0x1406633a8: sub rcx, rsi
    rcx = t169;

    // 0x1406633af: add rax, rdx
    rax = v7844;

    // 0x1406633b2: sub rcx, rdx
    rcx = v7854;

    // 0x1406633b9: add rcx, rax
    rcx = v7866;

    // 0x1406633c3: mov r11, rdi
    r11 = v7816;

    // 0x1406633d0: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4656;

    // 0x1406633da: imul rax, qword ptr [rbp - 0x20]
    rax = v7911;

    // 0x1406633ef: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5628;

    // 0x1406633f3: imul rcx, rbx
    rcx = v7933;

    // 0x1406633fb: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5813;

    // 0x140663412: mov r15, qword ptr [rbp - 0x10]
    r15 = v5782;

    // 0x14066341d: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2792;

    // 0x140663424: sub rdx, rsi
    rdx = v7975;

    // 0x14066343d: add rax, rsi
    rax = v8019;

    // 0x140663451: add rcx, rdi
    rcx = v8037;

    // 0x140663468: add rax, qword ptr [rbp - 0xf0]
    rax = t170;

    // 0x140663476: sub r8, r14
    r8 = v7566;

    // 0x140663480: sub r8, r13
    r8 = v8097;

    // 0x140663494: sub r8, rax
    r8 = v8117;

    // 0x1406634a9: sub r8, rcx
    r8 = v8139;

    // 0x1406634bd: add r9, qword ptr [rbp - 0xb8]
    r9 = v3058;

    // 0x1406634c8: add r9, r14
    r9 = v8191;

    // 0x1406634cb: add r9, r13
    r9 = v8199;

    // 0x1406634ce: add r9, rax
    r9 = v8207;

    // 0x1406634d1: add r9, rcx
    r9 = v8215;

    // 0x1406634d4: add r9, rdx
    r9 = v8223;

    // 0x1406634e8: mov r12, r11
    r12 = v7905;

    // 0x1406634f2: pop rbp
    rbp = v2057;

    // 0x140a3598a: mov rbp, rsp
    rbp = v8272;

    // 0x140a35994: mov rax, qword ptr [r12]
    rax = v6423;

    // 0x140a3599f: mov rax, qword ptr [r12 + 8]
    rax = v6629;

    // 0x140a359a8: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140a359b1: mov r10, qword ptr [r12 + 0x48]
    r10 = v6756;

    // 0x140a359b6: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140a359be: mov r13, qword ptr [r12 + 0x198]
    r13 = v8049;

    // 0x140a35a00: mov rcx, r11
    rcx = v8389;

    // 0x140a35a13: mov rcx, qword ptr [r12 + 0x50]
    rcx = v6791;

    // 0x140a35a23: add rsi, rax
    rsi = v8381;

    // 0x140a35a2d: mov rax, qword ptr [r12 + 0x88]
    rax = v6930;

    // 0x140a35a39: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x140a35a41: mov rax, qword ptr [r12 + 0xe8]
    rax = v7237;

    // 0x140a35a50: mov rax, qword ptr [r12 + 0xf0]
    rax = v7268;

    // 0x140a35a5c: mov rax, qword ptr [r12 + 0xf8]
    rax = v7394;

    // 0x140a35a6b: mov rax, qword ptr [r12 + 0x100]
    rax = v7717;

    // 0x140a35a77: mov rax, qword ptr [r12 + 0x120]
    rax = v7754;

    // 0x140a35a86: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140a35a95: mov rax, qword ptr [r12 + 0x158]
    rax = v7797;

    // 0x140a35aa4: mov rax, qword ptr [r12 + 0x170]
    rax = v7886;

    // 0x140a35ad2: mov rcx, r11
    rcx = v8389;

    // 0x140a35ad8: mov rax, rcx
    rax = v8592;

    // 0x140a35af2: add r9, rsi
    r9 = v8624;

    // 0x140a35b20: add rdi, rsi
    rdi = v8671;

    // 0x140a35b35: mov r14, rax
    r14 = v8715;

    // 0x140a35b45: mov rsi, r8
    rsi = v8335;

    // 0x140a35b48: mov r12, r8
    r12 = v8335;

    // 0x140a35b8c: mov rsi, r14
    rsi = v8717;

    // 0x140a35ba9: add rax, rcx
    rax = v8771;

    // 0x140a35be1: sub rcx, r8
    rcx = v8893;

    // 0x140a35bf4: add rax, r8
    rax = v8919;

    // 0x140a35bff: add rax, r14
    rax = v8927;

    // 0x140a35c13: mov r12, r13
    r12 = v8337;

    // 0x140a35c3a: add rcx, r8
    rcx = v8973;

    // 0x140a35c6e: sub r8, r14
    r8 = v9059;

    // 0x140a35c81: add rcx, r14
    rcx = v9085;

    // 0x140a35c95: add rax, r13
    rax = v9103;

    // 0x140a35ca9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8568;

    // 0x140a35cad: mov r14, rsi
    r14 = v9136;

    // 0x140a35cb0: xor r14, r8
    r14 = v9134;

    // 0x140a35cb7: mov rcx, r14
    rcx = v9147;

    // 0x140a35cbe: mov rax, r14
    rax = v9147;

    // 0x140a35cd2: mov r13, rsi
    r13 = v9136;

    // 0x140a35cd5: mov r15, rsi
    r15 = v9136;

    // 0x140a35cd8: xor r13, rdx
    r13 = v9176;

    // 0x140a35cdf: mov rcx, r13
    rcx = v9189;

    // 0x140a35ce6: mov rsi, r13
    rsi = v9189;

    // 0x140a35d08: mov r14, r15
    r14 = v9180;

    // 0x140a35d0b: xor r14, rdx
    r14 = v9240;

    // 0x140a35d12: mov rcx, r14
    rcx = v9251;

    // 0x140a35d19: mov r8, r14
    r8 = v9251;

    // 0x140a35d20: shr r8, cl
    r8 = v9266;

    // 0x140a35d37: mov r14, r15
    r14 = v9180;

    // 0x140a35d3a: xor r14, rdx
    r14 = v9298;

    // 0x140a35d41: mov rcx, r14
    rcx = v9309;

    // 0x140a35d48: mov r13, r14
    r13 = v9309;

    // 0x140a35da1: mov rax, r15
    rax = v9180;

    // 0x140a35da4: xor rax, rdx
    rax = v9418;

    // 0x140a35dab: mov rcx, rax
    rcx = v9429;

    // 0x140a35db2: mov r13, rax
    r13 = v9429;

    // 0x140a35dff: mov rdi, rcx
    rdi = v9523;

    // 0x140a35e0c: mov rsi, r10
    rsi = v8333;

    // 0x140a35e16: mov rcx, rsi
    rcx = v9538;

    // 0x140a35e1d: mov rax, rsi
    rax = v9538;

    // 0x140a35e2a: mov r13, rdi
    r13 = v9567;

    // 0x140a35e42: mov rsi, r10
    rsi = v8333;

    // 0x140a35e4c: mov rcx, rsi
    rcx = v9609;

    // 0x140a35e53: mov rdi, rsi
    rdi = v9609;

    // 0x140a35e74: mov r9, rcx
    r9 = v9658;

    // 0x140a35e88: mov rsi, r10
    rsi = v8333;

    // 0x140a35e92: mov rcx, rsi
    rcx = v9689;

    // 0x140a35e99: mov r8, rsi
    r8 = v9689;

    // 0x140a35eb7: mov rsi, r10
    rsi = v8333;

    // 0x140a35ec1: mov rcx, rsi
    rcx = v9747;

    // 0x140a35ec8: mov rdi, rsi
    rdi = v9747;

    // 0x140a35edf: mov r15, rcx
    r15 = v9778;

    // 0x140a35f00: mov rsi, rcx
    rsi = v9818;

    // 0x140a35f21: sub r8, r14
    r8 = v9862;

    // 0x140a35f28: mov rcx, r15
    rcx = v9785;

    // 0x140a35f36: mov rdi, rdx
    rdi = v9899;

    // 0x140a35f4a: mov rcx, r10
    rcx = v9912;

    // 0x140a35f51: mov rsi, r10
    rsi = v9912;

    // 0x140a35f5b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8411;

    // 0x140a35f7d: add r8, r14
    r8 = v9838;

    // 0x140a35f80: sub rsi, r8
    rsi = v9985;

    // 0x140a35f94: add r15, r8
    r15 = v9992;

    // 0x140a35fa1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8475;

    // 0x140a35fa5: mov rsi, rdi
    rsi = v10032;

    // 0x140a35fa8: xor rsi, rax
    rsi = v10030;

    // 0x140a35faf: mov rcx, rsi
    rcx = v10043;

    // 0x140a35fb6: mov rdx, rsi
    rdx = v10043;

    // 0x140a35fc3: mov rsi, rdi
    rsi = v10032;

    // 0x140a35fc6: mov r14, rdi
    r14 = v10032;

    // 0x140a35fd3: xor rsi, r8
    rsi = v10083;

    // 0x140a35fda: mov rcx, rsi
    rcx = v10092;

    // 0x140a35fe1: mov rdi, rsi
    rdi = v10092;

    // 0x140a35ff9: mov rax, r14
    rax = v10081;

    // 0x140a36006: xor rax, rsi
    rax = v10145;

    // 0x140a3600d: mov rcx, rax
    rcx = v10154;

    // 0x140a36014: mov r8, rax
    r8 = v10154;

    // 0x140a36042: mov r13, r12
    r13 = v8971;

    // 0x140a36048: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8832;

    // 0x140a36059: sub r12, r15
    r12 = v10232;

    // 0x140a36070: mov rsi, r14
    rsi = v10081;

    // 0x140a3607d: xor rsi, rdi
    rsi = v10277;

    // 0x140a36084: mov rcx, rsi
    rcx = v10286;

    // 0x140a3608b: mov r8, rsi
    r8 = v10286;

    // 0x140a360b2: mov r10, rsi
    r10 = v10350;

    // 0x140a360b5: mov rsi, r14
    rsi = v10081;

    // 0x140a360c2: xor rsi, rdi
    rsi = v10356;

    // 0x140a360c9: mov rcx, rsi
    rcx = v10365;

    // 0x140a360d0: mov r8, rsi
    r8 = v10365;

    // 0x140a360e0: mov rbx, r10
    rbx = v10396;

    // 0x140a360f8: mov rax, r8
    rax = v10427;

    // 0x140a360fb: sub rax, r15
    rax = v10445;

    // 0x140a360fe: sub rax, r12
    rax = v10447;

    // 0x140a36101: mov rdx, r14
    rdx = v10081;

    // 0x140a3610e: xor rdx, rsi
    rdx = v10465;

    // 0x140a36115: mov rcx, rdx
    rcx = v10474;

    // 0x140a3611c: mov rdi, rdx
    rdi = v10474;

    // 0x140a3613a: mov rax, r14
    rax = v10081;

    // 0x140a36147: xor rax, rdx
    rax = v10526;

    // 0x140a3614e: mov rcx, rax
    rcx = v10535;

    // 0x140a36155: mov rsi, rax
    rsi = v10535;

    // 0x140a3615c: shr rsi, cl
    rsi = v10550;

    // 0x140a36176: mov rax, r14
    rax = v10081;

    // 0x140a36183: xor rax, rdi
    rax = v10593;

    // 0x140a3618a: mov rcx, rax
    rcx = v10602;

    // 0x140a36191: mov r10, rax
    r10 = v10602;

    // 0x140a361b6: mov r8, qword ptr [rbp - 0x20]
    r8 = v8805;

    // 0x140a361c4: add rdi, r15
    rdi = v10022;

    // 0x140a361d1: sub rax, rdi
    rax = v10683;

    // 0x140a361e6: mov r10, r14
    r10 = v10081;

    // 0x140a361e9: mov r9, r14
    r9 = v10081;

    // 0x140a361f6: xor r10, rbx
    r10 = v10723;

    // 0x140a361fd: mov rcx, r10
    rcx = v10732;

    // 0x140a36204: mov r14, r10
    r14 = v10732;

    // 0x140a36239: xor r9, rbx
    r9 = v10805;

    // 0x140a36240: mov rcx, r9
    rcx = v10814;

    // 0x140a36247: mov r14, r9
    r14 = v10814;

    // 0x140a36261: sub r14, r15
    r14 = v10863;

    // 0x140a36264: sub r14, r12
    r14 = v10870;

    // 0x140a36267: sub r14, r11
    r14 = v10878;

    // 0x140a3626a: sub r14, rax
    r14 = v10886;

    // 0x140a3627a: add rdi, qword ptr [rbp - 0x98]
    rdi = v8294;

    // 0x140a36281: add rdi, rax
    rdi = v10912;

    // 0x140a36295: mov rbx, r8
    rbx = v10845;

    // 0x140a3629c: add rax, rcx
    rax = v10930;

    // 0x140a362a6: mov r8, r13
    r8 = v10219;

    // 0x140a362af: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9495;

    // 0x140a362b6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8307;

    // 0x140a362ba: sub rdi, rsi
    rdi = v10994;

    // 0x140a362bd: mov r13, qword ptr [rbp - 0x38]
    r13 = v9567;

    // 0x140a362c1: mov rax, r13
    rax = v11004;

    // 0x140a362c8: mov r10, qword ptr [rbp - 0x60]
    r10 = v9956;

    // 0x140a362cc: or r10, qword ptr [rbp - 0x80]
    r10 = v9844;

    // 0x140a362d0: add rsi, rax
    rsi = v11008;

    // 0x140a362d3: mov r11, qword ptr [rbp - 0x90]
    r11 = v8540;

    // 0x140a362da: sub r11, rsi
    r11 = v11029;

    // 0x140a362e5: add rax, r11
    rax = v11039;

    // 0x140a362e8: sub rdi, rax
    rdi = v10996;

    // 0x140a362f8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8335;

    // 0x140a362fc: mov rcx, rdx
    rcx = v11079;

    // 0x140a362ff: sub rcx, rsi
    rcx = v11081;

    // 0x140a36312: mov r14, r8
    r14 = v10974;

    // 0x140a36329: xor rax, qword ptr [rbp - 0x40]
    rax = t171;

    // 0x140a3632d: sub rax, rsi
    rax = v11131;

    // 0x140a36330: sub rax, r11
    rax = v11138;

    // 0x140a36333: mov r12, qword ptr [rbp - 0x48]
    r12 = v10242;

    // 0x140a3633b: sub rdi, rax
    rdi = v11062;

    // 0x140a3633e: mov r9, qword ptr [rbp - 0x10]
    r9 = v10396;

    // 0x140a36346: sub rcx, r11
    rcx = v11091;

    // 0x140a36349: sub rcx, rax
    rcx = v11174;

    // 0x140a3634c: sub rcx, rdi
    rcx = v11182;

    // 0x140a3635c: add r11, rsi
    r11 = v11021;

    // 0x140a3635f: add r11, rax
    r11 = v11156;

    // 0x140a36362: add r11, rdi
    r11 = v11170;

    // 0x140a36365: or rbx, qword ptr [rbp - 0x68]
    rbx = v10693;

    // 0x140a3636d: add r11, r8
    r11 = v11239;

    // 0x140a3637d: mov rcx, rdx
    rcx = v11079;

    // 0x140a36380: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8527;

    // 0x140a36387: sub rcx, rsi
    rcx = t172;

    // 0x140a3638a: add rcx, rax
    rcx = t173;

    // 0x140a3638d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8320;

    // 0x140a36391: sub rdx, rsi
    rdx = t174;

    // 0x140a36394: mov r14, r12
    r14 = v11154;

    // 0x140a36397: or r14, r9
    r14 = v11168;

    // 0x140a3639a: or r14, r10
    r14 = v11014;

    // 0x140a3639d: or r14, r13
    r14 = v11004;

    // 0x140a363a4: lea rax, [rdx + rsi]
    rax = v11262;

    // 0x140a363a8: sub rcx, rdx
    rcx = v11272;

    // 0x140a363b5: add rdx, rcx
    rdx = t175;

    // 0x140a363bc: add rdx, rax
    rdx = v11317;

    // 0x140a363cd: mov rax, qword ptr [rbp - 0x28]
    rax = v8447;

    // 0x140a363d1: imul rcx, rax
    rcx = t176;

    // 0x140a363d9: mov r12, rbx
    r12 = v11232;

    // 0x140a363dc: add rcx, rax
    rcx = v11362;

    // 0x140a363e3: mov rax, qword ptr [rbp - 0x58]
    rax = v9495;

    // 0x140a363e7: mov r9, rax
    r9 = v11393;

    // 0x140a36411: or r8, r10
    r8 = v11433;

    // 0x140a3643d: mov r10, qword ptr [rbp - 0xe8]
    r10 = v8950;

    // 0x140a36444: mov r13, qword ptr [rbp - 0xe0]
    r13 = v9115;

    // 0x140a3648a: or rax, rcx
    rax = v11619;

    // 0x140a36497: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v10974;

    // 0x140a364a5: mov rsi, qword ptr [rbp - 0x100]
    rsi = v8462;

    // 0x140a364ac: sub rsi, rax
    rsi = v11652;

    // 0x140a364b3: sub rcx, rax
    rcx = v11644;

    // 0x140a364b6: add rax, rsi
    rax = v11662;

    // 0x140a364b9: sub rcx, rsi
    rcx = v11666;

    // 0x140a364c9: mov rsi, r12
    rsi = v11372;

    // 0x140a364d0: add r10, rax
    r10 = v11674;

    // 0x140a364e0: mov r13, qword ptr [rbp - 0x50]
    r13 = v8475;

    // 0x140a364e4: mov rdx, r13
    rdx = v11723;

    // 0x140a364f7: mov r9, qword ptr [rbp - 0x18]
    r9 = v11014;

    // 0x140a364fb: or r9, qword ptr [rbp - 0x38]
    r9 = v9567;

    // 0x140a36506: sub r15, r9
    r15 = v11758;

    // 0x140a36516: sub rax, r9
    rax = v11737;

    // 0x140a36519: add r9, rcx
    r9 = v11716;

    // 0x140a3651c: mov r12, qword ptr [rbp - 0x48]
    r12 = v10242;

    // 0x140a36524: sub rax, rdx
    rax = v11784;

    // 0x140a36527: add r9, rdx
    r9 = v11792;

    // 0x140a36537: mov rdx, rsi
    rdx = v11700;

    // 0x140a3653a: or rdx, qword ptr [rbp - 0x10]
    rdx = v10396;

    // 0x140a36542: add r8, rax
    r8 = v11824;

    // 0x140a3654f: mov rax, qword ptr [rbp - 0x110]
    rax = v8488;

    // 0x140a36556: imul r9, rax
    r9 = t177;

    // 0x140a3655e: mov r15, rsi
    r15 = v11700;

    // 0x140a36568: add r9, rax
    r9 = v11855;

    // 0x140a3656b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8501;

    // 0x140a3656f: mov rcx, rsi
    rcx = v11886;

    // 0x140a36572: mov rbx, qword ptr [rbp - 0x78]
    rbx = v8568;

    // 0x140a36576: sub rcx, rbx
    rcx = v11888;

    // 0x140a36587: imul rax, rsi
    rax = t178;

    // 0x140a3658b: sub rax, rbx
    rax = v11906;

    // 0x140a3658e: sub rax, rcx
    rax = v11910;

    // 0x140a36595: add rax, rcx
    rax = v11900;

    // 0x140a36598: add rax, rbx
    rax = v11890;

    // 0x140a3659b: mov r15, qword ptr [rbp - 0xb8]
    r15 = v9818;

    // 0x140a365b0: mov r14, qword ptr [rbp - 0x118]
    r14 = v8514;

    // 0x140a365b7: sub r14, rcx
    r14 = v11961;

    // 0x140a365ba: mov sil, byte ptr [rbp - 1]
    rsi = t179;

    // 0x140a365c8: mov r15, qword ptr [rbp - 0xb0]
    r15 = v10955;

    // 0x140a365cf: mov r13, qword ptr [rbp - 0xd8]
    r13 = v8257;

    // 0x140a365de: mov r11, qword ptr [rbp - 0x30]
    r11 = v11341;

    // 0x140a365e6: mov r11, qword ptr [rbp - 0x28]
    r11 = v11374;

    // 0x140a36618: or rax, r12
    rax = v12099;

    // 0x140a3661b: or rax, rdx
    rax = v12101;

    // 0x140a3661e: imul rax, r14
    rax = v11963;

    // 0x140a36622: add rax, rcx
    rax = v12115;

    // 0x140a36636: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8540;

    // 0x140a3663d: imul rax, rcx
    rax = t180;

    // 0x140a36641: mov r14, qword ptr [rbp - 0xa0]
    r14 = v11700;

    // 0x140a3664c: add rax, rcx
    rax = v12140;

    // 0x140a36670: xor rax, qword ptr [rbp - 0x40]
    rax = t181;

    // 0x140a36674: mov r9, qword ptr [rbp - 0x128]
    r9 = v8553;

    // 0x140a3667b: mov r10, qword ptr [rbp - 0xf0]
    r10 = v9510;

    // 0x140a36682: sub r9, r10
    r9 = v12197;

    // 0x140a3668f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v9567;

    // 0x140a366a9: add r10, rsi
    r10 = v12223;

    // 0x140a366ac: sub rax, r10
    rax = v12190;

    // 0x140a366b4: add rsi, rax
    rsi = v12243;

    // 0x140a366b7: sub r9, rsi
    r9 = v12201;

    // 0x140a366c7: mov rdi, qword ptr [rbp - 0x120]
    rdi = v8460;

    // 0x140a366ce: add rcx, rdi
    rcx = v12272;

    // 0x140a366d1: sub rdi, r10
    rdi = v12272;

    // 0x140a366d7: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8411;

    // 0x140a366de: sub rsi, r10
    rsi = v12298;

    // 0x140a366e1: sub rsi, rax
    rsi = v12300;

    // 0x140a366e8: sub r9, rsi
    r9 = v12255;

    // 0x140a366eb: mov r11, qword ptr [rbp - 0x10]
    r11 = v10396;

    // 0x140a366f3: sub rdi, rax
    rdi = v12290;

    // 0x140a366f6: sub rdi, rsi
    rdi = v12334;

    // 0x140a366f9: mov r8, rsi
    r8 = v12316;

    // 0x140a366fc: sub rdi, r9
    rdi = v12342;

    // 0x140a36710: add rax, r10
    rax = v12227;

    // 0x140a36713: add rax, r8
    rax = v12350;

    // 0x140a36716: add rax, r9
    rax = v12330;

    // 0x140a36719: add rax, rsi
    rax = v12370;

    // 0x140a36723: mov rsi, qword ptr [rbp - 0x108]
    rsi = v9374;

    // 0x140a3672a: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v10427;

    // 0x140a36748: mov rdi, rsi
    rdi = v12439;

    // 0x140a3675c: add rsi, rax
    rsi = v12451;

    // 0x140a36770: add rax, rdx
    rax = v12482;

    // 0x140a36778: sub rdx, rax
    rdx = v12219;

    // 0x140a36785: add rsi, rdx
    rsi = v12504;

    // 0x140a3678d: sub rdx, rsi
    rdx = v12496;

    // 0x140a3679a: add rdi, rdx
    rdi = v12526;

    // 0x140a367a1: sub rdx, rdi
    rdx = v12518;

    // 0x140a367ae: add r8, rdx
    r8 = v12548;

    // 0x140a367b5: sub rdx, r8
    rdx = v12540;

    // 0x140a367c2: add r9, rdx
    r9 = v12570;

    // 0x140a367ca: sub rdx, r9
    rdx = v12562;

    // 0x140a367d7: add r10, rdx
    r10 = v12592;

    // 0x140a367df: add rcx, rax
    rcx = v12274;

    // 0x140a367e2: add rcx, rsi
    rcx = v12606;

    // 0x140a367e5: add rcx, rdi
    rcx = v12614;

    // 0x140a367e8: add rcx, r8
    rcx = v12622;

    // 0x140a367eb: add rcx, r9
    rcx = v12630;

    // 0x140a367ee: add rcx, r10
    rcx = v12638;

    // 0x140a36801: mov r12, r13
    r12 = v11989;

    // 0x140a3680b: pop rbp
    rbp = v8267;

    // 0x140453e88: mov rsp, r12
    rsp = v12672;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11243;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12013;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6756;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6791;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12026;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11706;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11845;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11878;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11938;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12119;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12152;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12398;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12706;

    // 0x14014ff7b: mov rax, rcx
    rax = v12700;

    // 0x14014ff88: mov r10, rsi
    r10 = v12834;

    // 0x14014ff8b: imul r10, r8
    r10 = t182;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12842;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t183;

    // 0x14014ff96: mov rcx, r10
    rcx = v12842;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t184;

    // 0x14014ff9d: shr rbx, cl
    rbx = t185;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12756;

    // 0x14014ffa3: xor rbx, r10
    rbx = t186;

    // 0x14014ffa6: imul rbx, r8
    rbx = t187;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t188;

    // 0x14014ffb1: or rax, r9
    rax = v12730;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t189;

    // 0x14014ffc9: neg rcx
    rcx = t190;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t191;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t192;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t193;

    // 0x14014fff8: imul rdx, rbx
    rdx = t194;

    // 0x140150003: sub r9, rdx
    r9 = t195;

    // 0x140150006: mov rdx, rax
    rdx = v12898;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t196;
    *(uint8_t*)0x7fff001fee4e = t197;
    *(uint8_t*)0x7fff001fee4d = t198;
    *(uint8_t*)0x7fff001fee4c = t199;
    *(uint8_t*)0x7fff001fee4b = t200;
    *(uint8_t*)0x7fff001fee4a = t201;
    *(uint8_t*)0x7fff001fee49 = t202;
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
    *(uint8_t*)0x7fff001fee77 = t203;
    *(uint8_t*)0x7fff001fee76 = t204;
    *(uint8_t*)0x7fff001fee75 = t205;
    *(uint8_t*)0x7fff001fee74 = t206;
    *(uint8_t*)0x7fff001fee73 = t207;
    *(uint8_t*)0x7fff001fee72 = t208;
    *(uint8_t*)0x7fff001fee71 = t209;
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
    *(uint8_t*)0x7fff001fee97 = t210;
    *(uint8_t*)0x7fff001fee96 = t211;
    *(uint8_t*)0x7fff001fee95 = t212;
    *(uint8_t*)0x7fff001fee94 = t213;
    *(uint8_t*)0x7fff001fee93 = t214;
    *(uint8_t*)0x7fff001fee92 = t215;
    *(uint8_t*)0x7fff001fee91 = t216;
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
    *(uint8_t*)0x7fff001feecf = t217;
    *(uint8_t*)0x7fff001feece = t218;
    *(uint8_t*)0x7fff001feecd = t219;
    *(uint8_t*)0x7fff001feecc = t220;
    *(uint8_t*)0x7fff001feecb = t221;
    *(uint8_t*)0x7fff001feeca = t222;
    *(uint8_t*)0x7fff001feec9 = t223;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t231;
    *(uint8_t*)0x7fff001fef2e = t232;
    *(uint8_t*)0x7fff001fef2d = t233;
    *(uint8_t*)0x7fff001fef2c = t234;
    *(uint8_t*)0x7fff001fef2b = t235;
    *(uint8_t*)0x7fff001fef2a = t236;
    *(uint8_t*)0x7fff001fef29 = t237;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t238;
    *(uint8_t*)0x7fff001fef3e = t239;
    *(uint8_t*)0x7fff001fef3d = t240;
    *(uint8_t*)0x7fff001fef3c = t241;
    *(uint8_t*)0x7fff001fef3b = t242;
    *(uint8_t*)0x7fff001fef3a = t243;
    *(uint8_t*)0x7fff001fef39 = t244;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t245;
    *(uint8_t*)0x7fff001fef46 = t246;
    *(uint8_t*)0x7fff001fef45 = t247;
    *(uint8_t*)0x7fff001fef44 = t248;
    *(uint8_t*)0x7fff001fef43 = t249;
    *(uint8_t*)0x7fff001fef42 = t250;
    *(uint8_t*)0x7fff001fef41 = t251;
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
    *(uint8_t*)0x7fff001fef67 = t252;
    *(uint8_t*)0x7fff001fef66 = t253;
    *(uint8_t*)0x7fff001fef65 = t254;
    *(uint8_t*)0x7fff001fef64 = t255;
    *(uint8_t*)0x7fff001fef63 = t256;
    *(uint8_t*)0x7fff001fef62 = t257;
    *(uint8_t*)0x7fff001fef61 = t258;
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
    *(uint8_t*)0x7fff001fef97 = t259;
    *(uint8_t*)0x7fff001fef96 = t260;
    *(uint8_t*)0x7fff001fef95 = t261;
    *(uint8_t*)0x7fff001fef94 = t262;
    *(uint8_t*)0x7fff001fef93 = t263;
    *(uint8_t*)0x7fff001fef92 = t264;
    *(uint8_t*)0x7fff001fef91 = t265;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t266;
    *(uint8_t*)0x7fff001fef9e = t267;
    *(uint8_t*)0x7fff001fef9d = t268;
    *(uint8_t*)0x7fff001fef9c = t269;
    *(uint8_t*)0x7fff001fef9b = t270;
    *(uint8_t*)0x7fff001fef9a = t271;
    *(uint8_t*)0x7fff001fef99 = t272;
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
    *(uint8_t*)0x7fff001fefb7 = t273;
    *(uint8_t*)0x7fff001fefb6 = t274;
    *(uint8_t*)0x7fff001fefb5 = t275;
    *(uint8_t*)0x7fff001fefb4 = t276;
    *(uint8_t*)0x7fff001fefb3 = t277;
    *(uint8_t*)0x7fff001fefb2 = t278;
    *(uint8_t*)0x7fff001fefb1 = t279;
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

    // 0x1403f53ef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400a76cb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400a76dc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140662385: push rbp
    *(uint8_t*)0x7fff001fee37 = t252;
    *(uint8_t*)0x7fff001fee36 = t253;
    *(uint8_t*)0x7fff001fee35 = t254;
    *(uint8_t*)0x7fff001fee34 = t255;
    *(uint8_t*)0x7fff001fee33 = t256;
    *(uint8_t*)0x7fff001fee32 = t257;
    *(uint8_t*)0x7fff001fee31 = t258;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140662394: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x1406623a0: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t280;
    *(uint8_t*)0x7fff001fedbe = t281;
    *(uint8_t*)0x7fff001fedbd = t282;
    *(uint8_t*)0x7fff001fedbc = t283;
    *(uint8_t*)0x7fff001fedbb = t284;
    *(uint8_t*)0x7fff001fedba = t285;
    *(uint8_t*)0x7fff001fedb9 = t286;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x1406623a9: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x1406623bd: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2833;

    // 0x1406623da: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x1c613c961443366a;

    // 0x1406623e0: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v2872;

    // 0x1406623f1: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x5a8a727d4c034566;

    // 0x1406623f8: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2902;

    // 0x140662406: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x5a8a727d4c034565;

    // 0x14066240c: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140662418: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v2831;

    // 0x140662422: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2951;

    // 0x140662442: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t287;
    *(uint8_t*)0x7fff001fed16 = t288;
    *(uint8_t*)0x7fff001fed15 = t289;
    *(uint8_t*)0x7fff001fed14 = t290;
    *(uint8_t*)0x7fff001fed13 = t291;
    *(uint8_t*)0x7fff001fed12 = t292;
    *(uint8_t*)0x7fff001fed11 = t293;
    *(uint64_t*)0x7fff001fed10 = v2994;

    // 0x14066244f: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3015;

    // 0x140662453: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x140662462: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t294;
    *(uint8_t*)0x7fff001fed0e = t295;
    *(uint8_t*)0x7fff001fed0d = t296;
    *(uint8_t*)0x7fff001fed0c = t297;
    *(uint8_t*)0x7fff001fed0b = t298;
    *(uint8_t*)0x7fff001fed0a = t299;
    *(uint8_t*)0x7fff001fed09 = t300;
    *(uint64_t*)0x7fff001fed08 = v3045;

    // 0x140662471: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3058;

    // 0x140662480: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3071;

    // 0x14066248f: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v3084;

    // 0x14066249e: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t301;
    *(uint8_t*)0x7fff001fecf6 = t302;
    *(uint8_t*)0x7fff001fecf5 = t303;
    *(uint8_t*)0x7fff001fecf4 = t304;
    *(uint8_t*)0x7fff001fecf3 = t305;
    *(uint8_t*)0x7fff001fecf2 = t306;
    *(uint8_t*)0x7fff001fecf1 = t307;
    *(uint64_t*)0x7fff001fecf0 = v3097;

    // 0x1406624ad: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3110;

    // 0x1406624bc: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t308;
    *(uint8_t*)0x7fff001fecee = t309;
    *(uint8_t*)0x7fff001feced = t310;
    *(uint8_t*)0x7fff001fecec = t311;
    *(uint8_t*)0x7fff001feceb = t312;
    *(uint8_t*)0x7fff001fecea = t313;
    *(uint8_t*)0x7fff001fece9 = t314;
    *(uint64_t*)0x7fff001fece8 = v3123;

    // 0x1406624d3: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t315;
    *(uint8_t*)0x7fff001fece6 = t316;
    *(uint8_t*)0x7fff001fece5 = t317;
    *(uint8_t*)0x7fff001fece4 = t318;
    *(uint8_t*)0x7fff001fece3 = t319;
    *(uint8_t*)0x7fff001fece2 = t320;
    *(uint8_t*)0x7fff001fece1 = t321;
    *(uint64_t*)0x7fff001fece0 = v3138;

    // 0x1406624e2: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t322;
    *(uint8_t*)0x7fff001fed96 = t323;
    *(uint8_t*)0x7fff001fed95 = t324;
    *(uint8_t*)0x7fff001fed94 = t325;
    *(uint8_t*)0x7fff001fed93 = t326;
    *(uint8_t*)0x7fff001fed92 = t327;
    *(uint8_t*)0x7fff001fed91 = t328;
    *(uint64_t*)0x7fff001fed90 = v3151;

    // 0x1406624f1: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t329;
    *(uint8_t*)0x7fff001fecde = t330;
    *(uint8_t*)0x7fff001fecdd = t331;
    *(uint8_t*)0x7fff001fecdc = t332;
    *(uint8_t*)0x7fff001fecdb = t333;
    *(uint8_t*)0x7fff001fecda = t334;
    *(uint8_t*)0x7fff001fecd9 = t335;
    *(uint64_t*)0x7fff001fecd8 = v3164;

    // 0x14066250d: lea r13d, [rdx + r10]
    *(bytes<0>*)<sym> = t336;

    // 0x140662522: mov eax, r10d
    *(bytes<0>*)<sym> = t336;

    // 0x140662525: and eax, r12d
    *(bytes<0>*)<sym> = t337;

    // 0x140662528: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = t338;
    *(uint8_t*)0x7fff001fedd2 = t339;
    *(uint8_t*)0x7fff001fedd1 = t340;
    *(uint32_t*)0x7fff001fedd0 = v3225;

    // 0x14066252b: and esi, r12d
    *(bytes<0>*)<sym> = t341;

    // 0x14066252e: and r13d, r12d
    *(bytes<0>*)<sym> = t341;

    // 0x140662545: mov ecx, r14d
    *(bytes<0>*)<sym> = t342;

    // 0x140662548: and ecx, r12d
    *(bytes<0>*)<sym> = t343;

    // 0x14066254b: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = t344;
    *(uint8_t*)0x7fff001fedfa = t345;
    *(uint8_t*)0x7fff001fedf9 = t346;
    *(uint32_t*)0x7fff001fedf8 = v3286;

    // 0x14066254e: add eax, r14d
    *(bytes<0>*)<sym> = t342;

    // 0x140662558: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t347;
    *(uint8_t*)0x7fff001fedde = t348;
    *(uint8_t*)0x7fff001feddd = t349;
    *(uint8_t*)0x7fff001feddc = t350;
    *(uint8_t*)0x7fff001feddb = t351;
    *(uint8_t*)0x7fff001fedda = t352;
    *(uint8_t*)0x7fff001fedd9 = t353;
    *(uint64_t*)0x7fff001fedd8 = v3312;

    // 0x140662568: cmp ebx, esi
    *(bytes<0>*)<sym> = t354;

    // 0x140662571: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140662578: add eax, edi
    *(bytes<0>*)<sym> = t355;

    // 0x14066258c: and ebx, r12d
    *(bytes<0>*)<sym> = t356;

    // 0x14066258f: and r11d, r12d
    *(bytes<0>*)<sym> = t356;

    // 0x140662592: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t357;
    *(uint8_t*)0x7fff001fed86 = t358;
    *(uint8_t*)0x7fff001fed85 = t359;
    *(uint8_t*)0x7fff001fed84 = t360;
    *(uint8_t*)0x7fff001fed83 = t361;
    *(uint8_t*)0x7fff001fed82 = t362;
    *(uint8_t*)0x7fff001fed81 = t363;
    *(uint64_t*)0x7fff001fed80 = v3136;

    // 0x1406625a0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t364;
    *(uint8_t*)0x7fff001fee16 = t365;
    *(uint8_t*)0x7fff001fee15 = t366;
    *(uint8_t*)0x7fff001fee14 = t367;
    *(uint8_t*)0x7fff001fee13 = t368;
    *(uint8_t*)0x7fff001fee12 = t369;
    *(uint8_t*)0x7fff001fee11 = t370;
    *(uint64_t*)0x7fff001fee10 = v3452;

    // 0x1406625af: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t371;
    *(uint8_t*)0x7fff001fedee = t372;
    *(uint8_t*)0x7fff001feded = t373;
    *(uint8_t*)0x7fff001fedec = t374;
    *(uint8_t*)0x7fff001fedeb = t375;
    *(uint8_t*)0x7fff001fedea = t376;
    *(uint8_t*)0x7fff001fede9 = t377;
    *(uint64_t*)0x7fff001fede8 = v3479;

    // 0x1406625bc: cmp r15d, ebx
    *(bytes<0>*)<sym> = t378;

    // 0x1406625c2: lea esi, [rdi + r14]
    *(bytes<0>*)<sym> = t379;

    // 0x1406625c9: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t380;

    // 0x1406625d3: and r10d, edi
    *(bytes<0>*)<sym> = t381;

    // 0x1406625d6: or r10d, ecx
    *(bytes<0>*)<sym> = t382;

    // 0x1406625db: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406625e9: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406625fb: add eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t383;

    // 0x1406625fe: add eax, r10d
    *(bytes<0>*)<sym> = t384;

    // 0x14066267b: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xbcc288ad50066c76;

    // 0x140662693: mov qword ptr [rdx + rdi], r13
    *(uint8_t*)0x7fff001fecd7 = t385;
    *(uint8_t*)0x7fff001fecd6 = t386;
    *(uint8_t*)0x7fff001fecd5 = t387;
    *(uint8_t*)0x7fff001fecd4 = t388;
    *(uint8_t*)0x7fff001fecd3 = t389;
    *(uint8_t*)0x7fff001fecd2 = t390;
    *(uint8_t*)0x7fff001fecd1 = t391;
    *(uint64_t*)0x7fff001fecd0 = v3676;

    // 0x140662742: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v3782;

    // 0x14066274c: mov eax, esi
    *(bytes<0>*)<sym> = t392;

    // 0x140662755: and eax, ecx
    *(bytes<0>*)<sym> = t393;

    // 0x140662757: add eax, eax
    *(bytes<0>*)<sym> = t394;

    // 0x140662759: lea r9d, [rsi + rcx]
    *(bytes<0>*)<sym> = t395;

    // 0x140662760: sub r9d, eax
    *(bytes<0>*)<sym> = t396;

    // 0x14066276a: and eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t397;

    // 0x14066276d: and edx, r12d
    *(bytes<0>*)<sym> = t398;

    // 0x140662770: and r9d, r12d
    *(bytes<0>*)<sym> = t399;

    // 0x14066277d: add r14d, r11d
    *(bytes<0>*)<sym> = t400;

    // 0x140662782: cmp dword ptr [rbp - 0x60], edx
    *(bytes<0>*)<sym> = t401;

    // 0x14066278b: cmp r9d, edx
    *(bytes<0>*)<sym> = t402;

    // 0x140662791: add r14d, esi
    *(bytes<0>*)<sym> = t403;

    // 0x140662797: and ebx, r12d
    *(bytes<0>*)<sym> = t404;

    // 0x14066279a: sub r14d, eax
    *(bytes<0>*)<sym> = t405;

    // 0x14066279d: sub r14d, ecx
    *(bytes<0>*)<sym> = t406;

    // 0x1406627a0: and r12d, r14d
    *(bytes<0>*)<sym> = t407;

    // 0x1406627b1: and edi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t408;

    // 0x1406627c1: cmp dword ptr [rbp - 0x38], ebx
    *(bytes<0>*)<sym> = t409;

    // 0x1406627c8: add r11d, esi
    *(bytes<0>*)<sym> = t410;

    // 0x1406627ce: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t411;

    // 0x1406627d9: and r10d, esi
    *(bytes<0>*)<sym> = t412;

    // 0x1406627dc: or r10d, r14d
    *(bytes<0>*)<sym> = t413;

    // 0x1406627e1: cmp r12d, ebx
    *(bytes<0>*)<sym> = t414;

    // 0x1406627e8: add eax, ecx
    *(bytes<0>*)<sym> = t415;

    // 0x1406627ea: neg eax
    *(bytes<0>*)<sym> = t416;

    // 0x1406627ee: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t417;

    // 0x1406627f6: and ebx, ecx
    *(bytes<0>*)<sym> = t418;

    // 0x1406627f8: or ebx, esi
    *(bytes<0>*)<sym> = t419;

    // 0x1406627fa: add ebx, edi
    *(bytes<0>*)<sym> = t420;

    // 0x1406627fc: add edx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t421;

    // 0x1406627ff: add edx, r10d
    *(bytes<0>*)<sym> = t422;

    // 0x140662802: sub edx, ebx
    *(bytes<0>*)<sym> = t423;

    // 0x140662838: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t424;
    *(uint8_t*)0x7fff001fede6 = t425;
    *(uint8_t*)0x7fff001fede5 = t426;
    *(uint8_t*)0x7fff001fede4 = t427;
    *(uint8_t*)0x7fff001fede3 = t428;
    *(uint8_t*)0x7fff001fede2 = t429;
    *(uint8_t*)0x7fff001fede1 = t430;
    *(uint64_t*)0x7fff001fede0 = v4208;

    // 0x140662885: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t431;
    *(uint8_t*)0x7fff001fedf6 = t432;
    *(uint8_t*)0x7fff001fedf5 = t433;
    *(uint8_t*)0x7fff001fedf4 = t434;
    *(uint8_t*)0x7fff001fedf3 = t435;
    *(uint8_t*)0x7fff001fedf2 = t436;
    *(uint8_t*)0x7fff001fedf1 = t437;
    *(uint64_t*)0x7fff001fedf0 = v4524;

    // 0x1406628eb: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v4656;

    // 0x140662914: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4707;

    // 0x14066295c: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v4794;

    // 0x1406629a6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcb10726e78ac95e9;

    // 0x1406629ad: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v4898;

    // 0x1406629c1: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4915;

    // 0x140662a50: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5072;

    // 0x140662a68: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140662ab9: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v4945;

    // 0x140662b2d: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v5329;

    // 0x140662c29: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5628;

    // 0x140662c75: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf65be263f5ae76fc;

    // 0x140662cad: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5782;

    // 0x140662cbb: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v5813;

    // 0x140662cc8: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v5403;

    // 0x140662ccf: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v5641;

    // 0x140662d6a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6024;

    // 0x140662d82: cmp rsi, rcx
    *(bytes<0>*)<sym> = t438;

    // 0x140662d89: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v6065;

    // 0x140662dc9: cmp r15, rcx
    *(bytes<0>*)<sym> = t439;

    // 0x140662dcf: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = t440;
    *(uint8_t*)0x7fff001fee2d = t440;

    // 0x140662e05: mov qword ptr [rcx + r13], r8
    *(uint8_t*)0x7fff001fecd7 = t441;
    *(uint8_t*)0x7fff001fecd6 = t442;
    *(uint8_t*)0x7fff001fecd5 = t443;
    *(uint8_t*)0x7fff001fecd4 = t444;
    *(uint8_t*)0x7fff001fecd3 = t445;
    *(uint8_t*)0x7fff001fecd2 = t446;
    *(uint8_t*)0x7fff001fecd1 = t447;
    *(uint64_t*)0x7fff001fecd0 = v6194;

    // 0x140662e10: mov r13d, r10d
    *(bytes<0>*)<sym> = t448;

    // 0x140662e28: cmp r15, rcx
    *(bytes<0>*)<sym> = t449;

    // 0x140662e5e: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t450;
    *(uint8_t*)0x7fff001fed46 = t451;
    *(uint8_t*)0x7fff001fed45 = t452;
    *(uint8_t*)0x7fff001fed44 = t453;
    *(uint8_t*)0x7fff001fed43 = t454;
    *(uint8_t*)0x7fff001fed42 = t455;
    *(uint8_t*)0x7fff001fed41 = t456;
    *(uint64_t*)0x7fff001fed40 = v6312;

    // 0x140662ead: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6415;

    // 0x140662ede: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v6467;

    // 0x140662ee9: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v6489;

    // 0x140662efe: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v6516;

    // 0x140662f3a: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v6413;

    // 0x140662f4c: mov qword ptr [r15], r8
    *(uint64_t*)0x7fff001fee40 = v6423;

    // 0x140662f4f: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t457;
    *(uint8_t*)0x7fff001fee4e = t458;
    *(uint8_t*)0x7fff001fee4d = t459;
    *(uint8_t*)0x7fff001fee4c = t460;
    *(uint8_t*)0x7fff001fee4b = t461;
    *(uint8_t*)0x7fff001fee4a = t462;
    *(uint8_t*)0x7fff001fee49 = t463;
    *(uint64_t*)0x7fff001fee48 = v6629;

    // 0x140662f93: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6734;

    // 0x140662fa2: mov qword ptr [r15 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6756;

    // 0x140662fc9: mov qword ptr [r15 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t464;
    *(uint8_t*)0x7fff001fee96 = t465;
    *(uint8_t*)0x7fff001fee95 = t466;
    *(uint8_t*)0x7fff001fee94 = t467;
    *(uint8_t*)0x7fff001fee93 = t468;
    *(uint8_t*)0x7fff001fee92 = t469;
    *(uint8_t*)0x7fff001fee91 = t470;
    *(uint64_t*)0x7fff001fee90 = v6791;

    // 0x14066303b: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v6705;

    // 0x140663080: mov qword ptr [r8 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t471;
    *(uint8_t*)0x7fff001feece = t472;
    *(uint8_t*)0x7fff001feecd = t473;
    *(uint8_t*)0x7fff001feecc = t474;
    *(uint8_t*)0x7fff001feecb = t475;
    *(uint8_t*)0x7fff001feeca = t476;
    *(uint8_t*)0x7fff001feec9 = t477;
    *(uint64_t*)0x7fff001feec8 = v6930;

    // 0x1406630f9: mov qword ptr [r8 + 0xe0], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7143;

    // 0x140663100: mov qword ptr [r8 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7133;

    // 0x140663156: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t478;
    *(uint8_t*)0x7fff001fef2e = t479;
    *(uint8_t*)0x7fff001fef2d = t480;
    *(uint8_t*)0x7fff001fef2c = t481;
    *(uint8_t*)0x7fff001fef2b = t482;
    *(uint8_t*)0x7fff001fef2a = t483;
    *(uint8_t*)0x7fff001fef29 = t484;
    *(uint64_t*)0x7fff001fef28 = v7237;

    // 0x140663181: mov qword ptr [r8 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v7268;

    // 0x1406631f6: mov qword ptr [r8 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t485;
    *(uint8_t*)0x7fff001fef3e = t486;
    *(uint8_t*)0x7fff001fef3d = t487;
    *(uint8_t*)0x7fff001fef3c = t488;
    *(uint8_t*)0x7fff001fef3b = t489;
    *(uint8_t*)0x7fff001fef3a = t490;
    *(uint8_t*)0x7fff001fef39 = t491;
    *(uint64_t*)0x7fff001fef38 = v7394;

    // 0x1406632c9: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v7551;

    // 0x140663338: mov qword ptr [rsi + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t492;
    *(uint8_t*)0x7fff001fef46 = t493;
    *(uint8_t*)0x7fff001fef45 = t494;
    *(uint8_t*)0x7fff001fef44 = t495;
    *(uint8_t*)0x7fff001fef43 = t496;
    *(uint8_t*)0x7fff001fef42 = t497;
    *(uint8_t*)0x7fff001fef41 = t498;
    *(uint64_t*)0x7fff001fef40 = v7717;

    // 0x140663363: mov qword ptr [rsi + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t499;
    *(uint8_t*)0x7fff001fef66 = t500;
    *(uint8_t*)0x7fff001fef65 = t501;
    *(uint8_t*)0x7fff001fef64 = t502;
    *(uint8_t*)0x7fff001fef63 = t503;
    *(uint8_t*)0x7fff001fef62 = t504;
    *(uint8_t*)0x7fff001fef61 = t505;
    *(uint64_t*)0x7fff001fef60 = v7754;

    // 0x14066337e: mov qword ptr [rsi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t506;
    *(uint8_t*)0x7fff001fef9e = t507;
    *(uint8_t*)0x7fff001fef9d = t508;
    *(uint8_t*)0x7fff001fef9c = t509;
    *(uint8_t*)0x7fff001fef9b = t510;
    *(uint8_t*)0x7fff001fef9a = t511;
    *(uint8_t*)0x7fff001fef99 = t512;
    *(uint64_t*)0x7fff001fef98 = v7797;

    // 0x1406633bc: mov qword ptr [rdi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t513;
    *(uint8_t*)0x7fff001fefb6 = t514;
    *(uint8_t*)0x7fff001fefb5 = t515;
    *(uint8_t*)0x7fff001fefb4 = t516;
    *(uint8_t*)0x7fff001fefb3 = t517;
    *(uint8_t*)0x7fff001fefb2 = t518;
    *(uint8_t*)0x7fff001fefb1 = t519;
    *(uint64_t*)0x7fff001fefb0 = v7886;

    // 0x140663454: mov qword ptr [r11 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8049;

    // 0x14066346f: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t520;
    *(uint8_t*)0x7fff001fefe6 = t521;
    *(uint8_t*)0x7fff001fefe5 = t522;
    *(uint8_t*)0x7fff001fefe4 = t523;
    *(uint8_t*)0x7fff001fefe3 = t524;
    *(uint8_t*)0x7fff001fefe2 = t525;
    *(uint8_t*)0x7fff001fefe1 = t526;
    *(uint64_t*)0x7fff001fefe0 = v8078;

    // 0x140a35989: push rbp
    *(uint8_t*)0x7fff001fee37 = t527;
    *(uint8_t*)0x7fff001fee36 = t528;
    *(uint8_t*)0x7fff001fee35 = t529;
    *(uint8_t*)0x7fff001fee34 = t530;
    *(uint8_t*)0x7fff001fee33 = t531;
    *(uint8_t*)0x7fff001fee32 = t532;
    *(uint8_t*)0x7fff001fee31 = t533;
    *(uint64_t*)0x7fff001fee30 = v8267;

    // 0x140a35998: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x27;
    *(uint8_t*)0x7fff001fed9e = 0xe6;
    *(uint8_t*)0x7fff001fed9d = 0xf5;
    *(uint8_t*)0x7fff001fed9c = 0x46;
    *(uint8_t*)0x7fff001fed9b = 0x65;
    *(uint8_t*)0x7fff001fed9a = 0xd6;
    *(uint8_t*)0x7fff001fed99 = 0xcc;
    *(uint64_t*)0x7fff001fed98 = v8294;

    // 0x140a359a4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t534;
    *(uint8_t*)0x7fff001fee1e = t535;
    *(uint8_t*)0x7fff001fee1d = t536;
    *(uint8_t*)0x7fff001fee1c = t537;
    *(uint8_t*)0x7fff001fee1b = t538;
    *(uint8_t*)0x7fff001fee1a = t539;
    *(uint8_t*)0x7fff001fee19 = t540;
    *(uint64_t*)0x7fff001fee18 = v8307;

    // 0x140a359ad: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t541;
    *(uint8_t*)0x7fff001fee06 = t542;
    *(uint8_t*)0x7fff001fee05 = t543;
    *(uint8_t*)0x7fff001fee04 = t544;
    *(uint8_t*)0x7fff001fee03 = t545;
    *(uint8_t*)0x7fff001fee02 = t546;
    *(uint8_t*)0x7fff001fee01 = t547;
    *(uint64_t*)0x7fff001fee00 = v8320;

    // 0x140a359dd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfdd3da118a60499d;

    // 0x140a359e0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140a359f0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfdd3da118a60499e;

    // 0x140a35a18: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t548;
    *(uint8_t*)0x7fff001fedae = t549;
    *(uint8_t*)0x7fff001fedad = t550;
    *(uint8_t*)0x7fff001fedac = t551;
    *(uint8_t*)0x7fff001fedab = t552;
    *(uint8_t*)0x7fff001fedaa = t553;
    *(uint8_t*)0x7fff001feda9 = t554;
    *(uint64_t*)0x7fff001feda8 = v8411;

    // 0x140a35a26: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v8257;

    // 0x140a35a35: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t555;
    *(uint8_t*)0x7fff001fee0e = t556;
    *(uint8_t*)0x7fff001fee0d = t557;
    *(uint8_t*)0x7fff001fee0c = t558;
    *(uint8_t*)0x7fff001fee0b = t559;
    *(uint8_t*)0x7fff001fee0a = t560;
    *(uint8_t*)0x7fff001fee09 = t561;
    *(uint64_t*)0x7fff001fee08 = v8447;

    // 0x140a35a49: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t562;
    *(uint8_t*)0x7fff001fed36 = t563;
    *(uint8_t*)0x7fff001fed35 = t564;
    *(uint8_t*)0x7fff001fed34 = t565;
    *(uint8_t*)0x7fff001fed33 = t566;
    *(uint8_t*)0x7fff001fed32 = t567;
    *(uint8_t*)0x7fff001fed31 = t568;
    *(uint64_t*)0x7fff001fed30 = v8462;

    // 0x140a35a58: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8475;

    // 0x140a35a64: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t569;
    *(uint8_t*)0x7fff001fed26 = t570;
    *(uint8_t*)0x7fff001fed25 = t571;
    *(uint8_t*)0x7fff001fed24 = t572;
    *(uint8_t*)0x7fff001fed23 = t573;
    *(uint8_t*)0x7fff001fed22 = t574;
    *(uint8_t*)0x7fff001fed21 = t575;
    *(uint64_t*)0x7fff001fed20 = v8488;

    // 0x140a35a73: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t576;
    *(uint8_t*)0x7fff001fedf6 = t577;
    *(uint8_t*)0x7fff001fedf5 = t578;
    *(uint8_t*)0x7fff001fedf4 = t579;
    *(uint8_t*)0x7fff001fedf3 = t580;
    *(uint8_t*)0x7fff001fedf2 = t581;
    *(uint8_t*)0x7fff001fedf1 = t582;
    *(uint64_t*)0x7fff001fedf0 = v8501;

    // 0x140a35a7f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t583;
    *(uint8_t*)0x7fff001fed1e = t584;
    *(uint8_t*)0x7fff001fed1d = t585;
    *(uint8_t*)0x7fff001fed1c = t586;
    *(uint8_t*)0x7fff001fed1b = t587;
    *(uint8_t*)0x7fff001fed1a = t588;
    *(uint8_t*)0x7fff001fed19 = t589;
    *(uint64_t*)0x7fff001fed18 = v8514;

    // 0x140a35a8e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t590;
    *(uint8_t*)0x7fff001fed3e = t591;
    *(uint8_t*)0x7fff001fed3d = t592;
    *(uint8_t*)0x7fff001fed3c = t593;
    *(uint8_t*)0x7fff001fed3b = t594;
    *(uint8_t*)0x7fff001fed3a = t595;
    *(uint8_t*)0x7fff001fed39 = t596;
    *(uint64_t*)0x7fff001fed38 = v8527;

    // 0x140a35a9d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t597;
    *(uint8_t*)0x7fff001feda6 = t598;
    *(uint8_t*)0x7fff001feda5 = t599;
    *(uint8_t*)0x7fff001feda4 = t600;
    *(uint8_t*)0x7fff001feda3 = t601;
    *(uint8_t*)0x7fff001feda2 = t602;
    *(uint8_t*)0x7fff001feda1 = t603;
    *(uint64_t*)0x7fff001feda0 = v8540;

    // 0x140a35aac: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t604;
    *(uint8_t*)0x7fff001fed0e = t605;
    *(uint8_t*)0x7fff001fed0d = t606;
    *(uint8_t*)0x7fff001fed0c = t607;
    *(uint8_t*)0x7fff001fed0b = t608;
    *(uint8_t*)0x7fff001fed0a = t609;
    *(uint8_t*)0x7fff001fed09 = t610;
    *(uint64_t*)0x7fff001fed08 = v8553;

    // 0x140a35ac1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8568;

    // 0x140a35b19: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v8460;

    // 0x140a35b2f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x73e6205f67550758;

    // 0x140a35b4b: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v8335;

    // 0x140a35ba3: cmp r13, r8
    *(bytes<0>*)<sym> = 0xa9f755c019924a80;

    // 0x140a35bcd: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8832;

    // 0x140a35bfb: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8805;

    // 0x140a35c02: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x1f;
    *(uint8_t*)0x7fff001fed4e = 0x2d;
    *(uint8_t*)0x7fff001fed4d = 0x2;
    *(uint8_t*)0x7fff001fed4c = 0x8e;
    *(uint8_t*)0x7fff001fed4b = 0x8;
    *(uint8_t*)0x7fff001fed4a = 0x14;
    *(uint8_t*)0x7fff001fed49 = 0x3;
    *(uint64_t*)0x7fff001fed48 = v8950;

    // 0x140a35c98: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x14;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v9115;

    // 0x140a35d79: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x35;
    *(uint8_t*)0x7fff001fed2e = 0x7f;
    *(uint8_t*)0x7fff001fed2d = 0x63;
    *(uint8_t*)0x7fff001fed2c = 0x7f;
    *(uint8_t*)0x7fff001fed2b = 0x28;
    *(uint8_t*)0x7fff001fed2a = 0x13;
    *(uint8_t*)0x7fff001fed29 = 0xc7;
    *(uint64_t*)0x7fff001fed28 = v9374;

    // 0x140a35dd2: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe4de30b78fc6053;

    // 0x140a35de3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9495;

    // 0x140a35df5: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9510;

    // 0x140a35e2d: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9567;

    // 0x140a35e77: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x86;
    *(uint8_t*)0x7fff001fed76 = 0x41;
    *(uint8_t*)0x7fff001fed75 = 0x2f;
    *(uint8_t*)0x7fff001fed74 = 0x29;
    *(uint8_t*)0x7fff001fed73 = 0xd;
    *(uint8_t*)0x7fff001fed72 = 0xe4;
    *(uint8_t*)0x7fff001fed71 = 0x6c;
    *(uint64_t*)0x7fff001fed70 = v9658;

    // 0x140a35ee2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x43;
    *(uint8_t*)0x7fff001fed6e = 0xe9;
    *(uint8_t*)0x7fff001fed6d = 0x8c;
    *(uint8_t*)0x7fff001fed6c = 0x2a;
    *(uint8_t*)0x7fff001fed6b = 0xfb;
    *(uint8_t*)0x7fff001fed6a = 0x11;
    *(uint8_t*)0x7fff001fed69 = 0x45;
    *(uint64_t*)0x7fff001fed68 = v9778;

    // 0x140a35f03: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xaf;
    *(uint8_t*)0x7fff001fed7e = 0xf2;
    *(uint8_t*)0x7fff001fed7d = 0x59;
    *(uint8_t*)0x7fff001fed7c = 0x5;
    *(uint8_t*)0x7fff001fed7b = 0x30;
    *(uint8_t*)0x7fff001fed7a = 0x5c;
    *(uint8_t*)0x7fff001fed79 = 0x92;
    *(uint64_t*)0x7fff001fed78 = v9818;

    // 0x140a35f13: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9844;

    // 0x140a35f69: mov qword ptr [r11 + r9], rcx
    *(uint8_t*)0x7fff001fed07 = t611;
    *(uint8_t*)0x7fff001fed06 = t612;
    *(uint8_t*)0x7fff001fed05 = t613;
    *(uint8_t*)0x7fff001fed04 = t614;
    *(uint8_t*)0x7fff001fed03 = t615;
    *(uint8_t*)0x7fff001fed02 = t616;
    *(uint8_t*)0x7fff001fed01 = t617;
    *(uint64_t*)0x7fff001fed00 = v9941;

    // 0x140a35f6f: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9956;

    // 0x140a3605f: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10242;

    // 0x140a360ab: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd725de1544518790;

    // 0x140a360e3: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10396;

    // 0x140a360f1: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x4f;
    *(uint8_t*)0x7fff001fed66 = 0x6a;
    *(uint8_t*)0x7fff001fed65 = 0xf4;
    *(uint8_t*)0x7fff001fed64 = 0x8f;
    *(uint8_t*)0x7fff001fed63 = 0x71;
    *(uint8_t*)0x7fff001fed62 = 0xf0;
    *(uint8_t*)0x7fff001fed61 = 0xf9;
    *(uint64_t*)0x7fff001fed60 = v10427;

    // 0x140a361d8: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10693;

    // 0x140a36228: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x925731944af45b45;

    // 0x140a36298: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10845;

    // 0x140a3629f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xcc;
    *(uint8_t*)0x7fff001fed86 = 0x1e;
    *(uint8_t*)0x7fff001fed85 = 0xf1;
    *(uint8_t*)0x7fff001fed84 = 0xc0;
    *(uint8_t*)0x7fff001fed83 = 0xca;
    *(uint8_t*)0x7fff001fed82 = 0x9b;
    *(uint8_t*)0x7fff001fed81 = 0x1f;
    *(uint64_t*)0x7fff001fed80 = v10955;

    // 0x140a362e1: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11014;

    // 0x140a36315: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x2e;
    *(uint8_t*)0x7fff001fed8e = 0x4;
    *(uint8_t*)0x7fff001fed8d = 0x46;
    *(uint8_t*)0x7fff001fed8c = 0x4d;
    *(uint8_t*)0x7fff001fed8b = 0x3;
    *(uint8_t*)0x7fff001fed8a = 0x10;
    *(uint8_t*)0x7fff001fed89 = 0x81;
    *(uint64_t*)0x7fff001fed88 = v10974;

    // 0x140a363bf: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t618;
    *(uint8_t*)0x7fff001fee06 = t619;
    *(uint8_t*)0x7fff001fee05 = t620;
    *(uint8_t*)0x7fff001fee04 = t621;
    *(uint8_t*)0x7fff001fee03 = t622;
    *(uint8_t*)0x7fff001fee02 = t623;
    *(uint8_t*)0x7fff001fee01 = t624;
    *(uint64_t*)0x7fff001fee00 = v11341;

    // 0x140a363df: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t625;
    *(uint8_t*)0x7fff001fee0e = t626;
    *(uint8_t*)0x7fff001fee0d = t627;
    *(uint8_t*)0x7fff001fee0c = t628;
    *(uint8_t*)0x7fff001fee0b = t629;
    *(uint8_t*)0x7fff001fee0a = t630;
    *(uint8_t*)0x7fff001fee09 = t631;
    *(uint64_t*)0x7fff001fee08 = v11374;

    // 0x140a3642d: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x140a3644b: mov qword ptr [rcx + r10], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11513;

    // 0x140a3645d: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x140a36468: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xfffe0001;

    // 0x140a3646f: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x140a36561: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11700;

    // 0x140a365d6: mov qword ptr [r13], r15
    *(uint8_t*)0x7fff001fee47 = 0xcc;
    *(uint8_t*)0x7fff001fee46 = 0x1e;
    *(uint8_t*)0x7fff001fee45 = 0xf1;
    *(uint8_t*)0x7fff001fee44 = 0xc0;
    *(uint8_t*)0x7fff001fee43 = 0xca;
    *(uint8_t*)0x7fff001fee42 = 0x9b;
    *(uint8_t*)0x7fff001fee41 = 0x1f;
    *(uint64_t*)0x7fff001fee40 = v11987;

    // 0x140a365da: mov qword ptr [r13 + 8], r11
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11243;

    // 0x140a365e2: mov qword ptr [r13 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t632;
    *(uint8_t*)0x7fff001fee76 = t633;
    *(uint8_t*)0x7fff001fee75 = t634;
    *(uint8_t*)0x7fff001fee74 = t635;
    *(uint8_t*)0x7fff001fee73 = t636;
    *(uint8_t*)0x7fff001fee72 = t637;
    *(uint8_t*)0x7fff001fee71 = t638;
    *(uint64_t*)0x7fff001fee70 = v12013;

    // 0x140a365ea: mov qword ptr [r13 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t639;
    *(uint8_t*)0x7fff001feece = t640;
    *(uint8_t*)0x7fff001feecd = t641;
    *(uint8_t*)0x7fff001feecc = t642;
    *(uint8_t*)0x7fff001feecb = t643;
    *(uint8_t*)0x7fff001feeca = t644;
    *(uint8_t*)0x7fff001feec9 = t645;
    *(uint64_t*)0x7fff001feec8 = v12026;

    // 0x140a365f1: mov qword ptr [r13 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v11706;

    // 0x140a365f8: mov qword ptr [r13 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v11845;

    // 0x140a365ff: mov qword ptr [r13 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t646;
    *(uint8_t*)0x7fff001fef3e = t647;
    *(uint8_t*)0x7fff001fef3d = t648;
    *(uint8_t*)0x7fff001fef3c = t649;
    *(uint8_t*)0x7fff001fef3b = t650;
    *(uint8_t*)0x7fff001fef3a = t651;
    *(uint8_t*)0x7fff001fef39 = t652;
    *(uint64_t*)0x7fff001fef38 = v11878;

    // 0x140a36606: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v11938;

    // 0x140a36625: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t653;
    *(uint8_t*)0x7fff001fef66 = t654;
    *(uint8_t*)0x7fff001fef65 = t655;
    *(uint8_t*)0x7fff001fef64 = t656;
    *(uint8_t*)0x7fff001fef63 = t657;
    *(uint8_t*)0x7fff001fef62 = t658;
    *(uint8_t*)0x7fff001fef61 = t659;
    *(uint64_t*)0x7fff001fef60 = v12119;

    // 0x140a3664f: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t660;
    *(uint8_t*)0x7fff001fef9e = t661;
    *(uint8_t*)0x7fff001fef9d = t662;
    *(uint8_t*)0x7fff001fef9c = t663;
    *(uint8_t*)0x7fff001fef9b = t664;
    *(uint8_t*)0x7fff001fef9a = t665;
    *(uint8_t*)0x7fff001fef99 = t666;
    *(uint64_t*)0x7fff001fef98 = v12152;

    // 0x140a3671c: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12398;

    // 0x140a3675f: mov qword ptr [r13 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v12463;

    // 0x140453e8b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x3e;
    *(uint64_t*)0x7fff001fee38 = 0x140453e90;

    // 0x140453e98: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x3e;
    *(uint64_t*)0x7fff001feff8 = 0x140453e9c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t667;
    *(uint8_t*)0x7fff001feff6 = t668;
    *(uint8_t*)0x7fff001feff5 = t669;
    *(uint8_t*)0x7fff001feff4 = t670;
    *(uint8_t*)0x7fff001feff3 = t671;
    *(uint8_t*)0x7fff001feff2 = t672;
    *(uint8_t*)0x7fff001feff1 = t673;
    *(uint64_t*)0x7fff001feff0 = v12712;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t674;
    *(uint8_t*)0x7fff001fefee = t675;
    *(uint8_t*)0x7fff001fefed = t676;
    *(uint8_t*)0x7fff001fefec = t677;
    *(uint8_t*)0x7fff001fefeb = t678;
    *(uint8_t*)0x7fff001fefea = t679;
    *(uint8_t*)0x7fff001fefe9 = t680;
    *(uint64_t*)0x7fff001fefe8 = v12720;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t681;
    *(uint8_t*)0x7fff001fefe6 = t682;
    *(uint8_t*)0x7fff001fefe5 = t683;
    *(uint8_t*)0x7fff001fefe4 = t684;
    *(uint8_t*)0x7fff001fefe3 = t685;
    *(uint8_t*)0x7fff001fefe2 = t686;
    *(uint8_t*)0x7fff001fefe1 = t687;
    *(uint64_t*)0x7fff001fefe0 = v12752;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t688;
    *(uint8_t*)0x7fff001fefde = t689;
    *(uint8_t*)0x7fff001fefdd = t690;
    *(uint8_t*)0x7fff001fefdc = t691;
    *(uint8_t*)0x7fff001fefdb = t692;
    *(uint8_t*)0x7fff001fefda = t693;
    *(uint8_t*)0x7fff001fefd9 = t694;
    *(uint64_t*)0x7fff001fefd8 = v12750;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd255be: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
