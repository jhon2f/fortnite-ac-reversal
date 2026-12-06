# Devirtualized pseudocode — chain driver_14040c25c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040c25c` |
| seed | `0xf141c884886286ea` |
| insns_emulated | `3625` |
| expected_insns | `958` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x86e38add927126c8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 930 |
| raw mem_writes | 6329 |
| stmts after lifting | 2187 |
| constant-only writes before fold | 1274 |
| constant-only writes after fold  | 1274 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 693 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x3b575480b706633c
   rcx = 0x524f55fa01db6ca
   rdx = 0x86e38add927112a4
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x86e38add927126ca
```

## CSE common sub-expressions

```
    t1 = (v2999 + v2884)
    t2 = (v3025 + v3006)
    t3 = (v2831 - v3089)
    t4 = concat(v3200, v3201, v3202, v3203, v3262, v3263, v3264, v3265)
    t5 = (v3482 - v3480)
    t6 = (v3492 + v3484)
    t7 = (v3952 ^ v3950)
    t8 = (v3954 * v3950)
    t9 = (v3965 >> 0x3c)
   t10 = (v3974 >> 0x20)
   t11 = (v3976 >> (zext<64>(extract<7:0>(v3967)) & 0x3f))
   t12 = (v3992 ^ v3990)
   t13 = (v3994 * v3990)
   t14 = (v4005 >> 0x3c)
   t15 = (v4014 >> 0x20)
   t16 = (v4016 >> (zext<64>(extract<7:0>(v4007)) & 0x3f))
   t17 = (v3983 ^ v3961)
   t18 = (v4030 * v3950)
   t19 = (v4023 ^ v4001)
   t20 = (v4041 * v3990)
   t21 = (v4037 ^ v4048)
   t22 = (v4059 ^ v4052)
   t23 = (v4070 ^ v4068)
   t24 = (v4072 * v4068)
   t25 = (v4083 >> 0x3c)
   t26 = (v4092 >> 0x20)
   t27 = (v4094 >> (zext<64>(extract<7:0>(v4085)) & 0x3f))
   t28 = (v4101 ^ v4079)
   t29 = (v4108 * v4068)
   t30 = (v4115 ^ v4048)
   t31 = (v4126 ^ v4119)
   t32 = (v4128 | v4061)
   t33 = concat(extract<63:8>(v4061), ((v4203 == 1) ? 0x1 : 0x0))
   t34 = (v4209 ^ v4207)
   t35 = (v4211 * v4207)
   t36 = (v4222 >> 0x3c)
   t37 = (v4231 >> 0x20)
   t38 = (v4233 >> (zext<64>(extract<7:0>(v4224)) & 0x3f))
   t39 = (v4240 ^ v4218)
   t40 = (v4247 * v4207)
   t41 = (v4254 ^ v4048)
   t42 = concat(0x0, ((v4280 == 1) ? 0x1 : 0x0))
   t43 = (v3467 ^ v4308)
   t44 = (v4310 * v4308)
   t45 = (v4321 >> 0x3c)
   t46 = (v4330 >> 0x20)
   t47 = (v4332 >> (zext<64>(extract<7:0>(v4323)) & 0x3f))
   t48 = (v4339 ^ v4317)
   t49 = (v4346 * v4308)
   t50 = (v4353 ^ v4048)
   t51 = (v4393 + v4385)
   t52 = (v5638 ^ v5646)
   t53 = (v5655 - v5648)
   t54 = (v5673 - v5682)
   t55 = (v5692 + v5684)
   t56 = (v5722 + v2884)
   t57 = (v5724 + v5734)
   t58 = (v5760 - v5648)
   t59 = (v5954 ^ v5646)
   t60 = zext<?>(v5980)
   t61 = (v5983 - v5981)
   t62 = (v5962 - v5981)
   t63 = (v5981 + v6004)
   t64 = (v6008 - v6004)
   t65 = (v6064 - v6062)
   t66 = (v6103 - v3006)
   t67 = (v5752 - v6175)
   t68 = (v6099 + v6062)
   t69 = (v6955 - v6957)
   t70 = (v6957 + v3027)
   t71 = (v6959 + v6948)
   t72 = (v7010 - v7008)
   t73 = (v7045 - v7052)
   t74 = (v7062 + v7054)
   t75 = (v7097 - v7095)
   t76 = (v7123 - v7113)
   t77 = (v6948 - v7167)
   t78 = (v7365 + v4357)
   t79 = (v7716 * v7714)
   t80 = (v7722 >> 0x20)
   t81 = (v7731 >> 0x3c)
   t82 = (v7724 >> (zext<64>(extract<7:0>(v7733)) & 0x3f))
   t83 = (v7740 ^ v7718)
   t84 = (v7747 * v7714)
   t85 = (v7754 ^ v7712)
   t86 = concat(extract<63:8>(v7652), 0x0)
   t87 = (v7769 * v7758)
   t88 = (v7775 ^ v7712)
   t89 = (v7777 ^ v7771)
   t90 = (v7791 * v7758)
   t91 = (v7797 - v7793)
   t92 = extract<63:56>(v2048)
   t93 = extract<55:48>(v2048)
   t94 = extract<47:40>(v2048)
   t95 = extract<39:32>(v2048)
   t96 = extract<31:24>(v2048)
   t97 = extract<23:16>(v2048)
   t98 = extract<15:8>(v2048)
   t99 = extract<63:56>(v2050)
  t100 = extract<55:48>(v2050)
  t101 = extract<47:40>(v2050)
  t102 = extract<39:32>(v2050)
  t103 = extract<31:24>(v2050)
  t104 = extract<23:16>(v2050)
  t105 = extract<15:8>(v2050)
  t106 = extract<63:56>(v2054)
  t107 = extract<55:48>(v2054)
  t108 = extract<47:40>(v2054)
  t109 = extract<39:32>(v2054)
  t110 = extract<31:24>(v2054)
  t111 = extract<23:16>(v2054)
  t112 = extract<15:8>(v2054)
  t113 = extract<63:56>(v2058)
  t114 = extract<55:48>(v2058)
  t115 = extract<47:40>(v2058)
  t116 = extract<39:32>(v2058)
  t117 = extract<31:24>(v2058)
  t118 = extract<23:16>(v2058)
  t119 = extract<15:8>(v2058)
  t120 = extract<63:56>(v2056)
  t121 = extract<55:48>(v2056)
  t122 = extract<47:40>(v2056)
  t123 = extract<39:32>(v2056)
  t124 = extract<31:24>(v2056)
  t125 = extract<23:16>(v2056)
  t126 = extract<15:8>(v2056)
  t127 = extract<63:56>(v2051)
  t128 = extract<55:48>(v2051)
  t129 = extract<47:40>(v2051)
  t130 = extract<39:32>(v2051)
  t131 = extract<31:24>(v2051)
  t132 = extract<23:16>(v2051)
  t133 = extract<15:8>(v2051)
  t134 = extract<63:56>(v2053)
  t135 = extract<55:48>(v2053)
  t136 = extract<47:40>(v2053)
  t137 = extract<39:32>(v2053)
  t138 = extract<31:24>(v2053)
  t139 = extract<23:16>(v2053)
  t140 = extract<15:8>(v2053)
  t141 = extract<63:56>(v2055)
  t142 = extract<55:48>(v2055)
  t143 = extract<47:40>(v2055)
  t144 = extract<39:32>(v2055)
  t145 = extract<31:24>(v2055)
  t146 = extract<23:16>(v2055)
  t147 = extract<15:8>(v2055)
  t148 = extract<63:56>(v2057)
  t149 = extract<55:48>(v2057)
  t150 = extract<47:40>(v2057)
  t151 = extract<39:32>(v2057)
  t152 = extract<31:24>(v2057)
  t153 = extract<23:16>(v2057)
  t154 = extract<15:8>(v2057)
  t155 = extract<63:56>(v2403)
  t156 = extract<55:48>(v2403)
  t157 = extract<47:40>(v2403)
  t158 = extract<39:32>(v2403)
  t159 = extract<31:24>(v2403)
  t160 = extract<23:16>(v2403)
  t161 = extract<15:8>(v2403)
  t162 = extract<63:56>(v2059)
  t163 = extract<55:48>(v2059)
  t164 = extract<47:40>(v2059)
  t165 = extract<39:32>(v2059)
  t166 = extract<31:24>(v2059)
  t167 = extract<23:16>(v2059)
  t168 = extract<15:8>(v2059)
  t169 = extract<63:56>(v2049)
  t170 = extract<55:48>(v2049)
  t171 = extract<47:40>(v2049)
  t172 = extract<39:32>(v2049)
  t173 = extract<31:24>(v2049)
  t174 = extract<23:16>(v2049)
  t175 = extract<15:8>(v2049)
  t176 = extract<63:56>(v2884)
  t177 = extract<55:48>(v2884)
  t178 = extract<47:40>(v2884)
  t179 = extract<39:32>(v2884)
  t180 = extract<31:24>(v2884)
  t181 = extract<23:16>(v2884)
  t182 = extract<15:8>(v2884)
  t183 = extract<63:56>(v3006)
  t184 = extract<55:48>(v3006)
  t185 = extract<47:40>(v3006)
  t186 = extract<39:32>(v3006)
  t187 = extract<31:24>(v3006)
  t188 = extract<23:16>(v3006)
  t189 = extract<15:8>(v3006)
  t190 = extract<63:56>(v3027)
  t191 = extract<55:48>(v3027)
  t192 = extract<47:40>(v3027)
  t193 = extract<39:32>(v3027)
  t194 = extract<31:24>(v3027)
  t195 = extract<23:16>(v3027)
  t196 = extract<15:8>(v3027)
  t197 = extract<63:56>(v3061)
  t198 = extract<55:48>(v3061)
  t199 = extract<47:40>(v3061)
  t200 = extract<39:32>(v3061)
  t201 = extract<31:24>(v3061)
  t202 = extract<23:16>(v3061)
  t203 = extract<15:8>(v3061)
  t204 = extract<63:56>(v3074)
  t205 = extract<55:48>(v3074)
  t206 = extract<47:40>(v3074)
  t207 = extract<39:32>(v3074)
  t208 = extract<31:24>(v3074)
  t209 = extract<23:16>(v3074)
  t210 = extract<15:8>(v3074)
  t211 = extract<63:56>(v3091)
  t212 = extract<55:48>(v3091)
  t213 = extract<47:40>(v3091)
  t214 = extract<39:32>(v3091)
  t215 = extract<31:24>(v3091)
  t216 = extract<23:16>(v3091)
  t217 = extract<15:8>(v3091)
  t218 = extract<63:56>(v3117)
  t219 = extract<55:48>(v3117)
  t220 = extract<47:40>(v3117)
  t221 = extract<39:32>(v3117)
  t222 = extract<31:24>(v3117)
  t223 = extract<23:16>(v3117)
  t224 = extract<15:8>(v3117)
  t225 = extract<63:56>(v3143)
  t226 = extract<55:48>(v3143)
  t227 = extract<47:40>(v3143)
  t228 = extract<39:32>(v3143)
  t229 = extract<31:24>(v3143)
  t230 = extract<23:16>(v3143)
  t231 = extract<15:8>(v3143)
  t232 = extract<63:56>(v3156)
  t233 = extract<55:48>(v3156)
  t234 = extract<47:40>(v3156)
  t235 = extract<39:32>(v3156)
  t236 = extract<31:24>(v3156)
  t237 = extract<23:16>(v3156)
  t238 = extract<15:8>(v3156)
  t239 = extract<63:56>(v3169)
  t240 = extract<55:48>(v3169)
  t241 = extract<47:40>(v3169)
  t242 = extract<39:32>(v3169)
  t243 = extract<31:24>(v3169)
  t244 = extract<23:16>(v3169)
  t245 = extract<15:8>(v3169)
  t246 = extract<63:56>(v3182)
  t247 = extract<55:48>(v3182)
  t248 = extract<47:40>(v3182)
  t249 = extract<39:32>(v3182)
  t250 = extract<31:24>(v3182)
  t251 = extract<23:16>(v3182)
  t252 = extract<15:8>(v3182)
  t253 = extract<63:56>(v3035)
  t254 = extract<55:48>(v3035)
  t255 = extract<47:40>(v3035)
  t256 = extract<39:32>(v3035)
  t257 = extract<31:24>(v3035)
  t258 = extract<23:16>(v3035)
  t259 = extract<15:8>(v3035)
  t260 = extract<31:0>(v3169)
  t261 = extract<63:56>(v3089)
  t262 = extract<55:48>(v3089)
  t263 = extract<47:40>(v3089)
  t264 = extract<39:32>(v3089)
  t265 = extract<31:24>(v3089)
  t266 = extract<23:16>(v3089)
  t267 = extract<15:8>(v3089)
  t268 = (v4265 - v4272)
  t269 = extract<63:56>(v4357)
  t270 = extract<55:48>(v4357)
  t271 = extract<47:40>(v4357)
  t272 = extract<39:32>(v4357)
  t273 = extract<31:24>(v4357)
  t274 = extract<23:16>(v4357)
  t275 = extract<15:8>(v4357)
  t276 = extract<63:56>(v5924)
  t277 = extract<55:48>(v5924)
  t278 = extract<47:40>(v5924)
  t279 = extract<39:32>(v5924)
  t280 = extract<31:24>(v5924)
  t281 = extract<23:16>(v5924)
  t282 = extract<15:8>(v5924)
  t283 = extract<63:56>(v5962)
  t284 = extract<55:48>(v5962)
  t285 = extract<47:40>(v5962)
  t286 = extract<39:32>(v5962)
  t287 = extract<31:24>(v5962)
  t288 = extract<23:16>(v5962)
  t289 = extract<15:8>(v5962)
  t290 = extract<63:56>(v6043)
  t291 = extract<55:48>(v6043)
  t292 = extract<47:40>(v6043)
  t293 = extract<39:32>(v6043)
  t294 = extract<31:24>(v6043)
  t295 = extract<23:16>(v6043)
  t296 = extract<15:8>(v6043)
  t297 = extract<63:56>(v6105)
  t298 = extract<55:48>(v6105)
  t299 = extract<47:40>(v6105)
  t300 = extract<39:32>(v6105)
  t301 = extract<31:24>(v6105)
  t302 = extract<23:16>(v6105)
  t303 = extract<15:8>(v6105)
  t304 = extract<63:56>(v6148)
  t305 = extract<55:48>(v6148)
  t306 = extract<47:40>(v6148)
  t307 = extract<39:32>(v6148)
  t308 = extract<31:24>(v6148)
  t309 = extract<23:16>(v6148)
  t310 = extract<15:8>(v6148)
  t311 = extract<63:56>(v6189)
  t312 = extract<55:48>(v6189)
  t313 = extract<47:40>(v6189)
  t314 = extract<39:32>(v6189)
  t315 = extract<31:24>(v6189)
  t316 = extract<23:16>(v6189)
  t317 = extract<15:8>(v6189)
  t318 = extract<63:56>(v6208)
  t319 = extract<55:48>(v6208)
  t320 = extract<47:40>(v6208)
  t321 = extract<39:32>(v6208)
  t322 = extract<31:24>(v6208)
  t323 = extract<23:16>(v6208)
  t324 = extract<15:8>(v6208)
  t325 = extract<63:56>(v6866)
  t326 = extract<55:48>(v6866)
  t327 = extract<47:40>(v6866)
  t328 = extract<39:32>(v6866)
  t329 = extract<31:24>(v6866)
  t330 = extract<23:16>(v6866)
  t331 = extract<15:8>(v6866)
  t332 = extract<63:56>(v6879)
  t333 = extract<55:48>(v6879)
  t334 = extract<47:40>(v6879)
  t335 = extract<39:32>(v6879)
  t336 = extract<31:24>(v6879)
  t337 = extract<23:16>(v6879)
  t338 = extract<15:8>(v6879)
  t339 = extract<63:56>(v6892)
  t340 = extract<55:48>(v6892)
  t341 = extract<47:40>(v6892)
  t342 = extract<39:32>(v6892)
  t343 = extract<31:24>(v6892)
  t344 = extract<23:16>(v6892)
  t345 = extract<15:8>(v6892)
  t346 = extract<63:56>(v6905)
  t347 = extract<55:48>(v6905)
  t348 = extract<47:40>(v6905)
  t349 = extract<39:32>(v6905)
  t350 = extract<31:24>(v6905)
  t351 = extract<23:16>(v6905)
  t352 = extract<15:8>(v6905)
  t353 = extract<63:56>(v6989)
  t354 = extract<55:48>(v6989)
  t355 = extract<47:40>(v6989)
  t356 = extract<39:32>(v6989)
  t357 = extract<31:24>(v6989)
  t358 = extract<23:16>(v6989)
  t359 = extract<15:8>(v6989)
  t360 = extract<63:56>(v7024)
  t361 = extract<55:48>(v7024)
  t362 = extract<47:40>(v7024)
  t363 = extract<39:32>(v7024)
  t364 = extract<31:24>(v7024)
  t365 = extract<23:16>(v7024)
  t366 = extract<15:8>(v7024)
  t367 = extract<63:56>(v7076)
  t368 = extract<55:48>(v7076)
  t369 = extract<47:40>(v7076)
  t370 = extract<39:32>(v7076)
  t371 = extract<31:24>(v7076)
  t372 = extract<23:16>(v7076)
  t373 = extract<15:8>(v7076)
  t374 = extract<63:56>(v7187)
  t375 = extract<55:48>(v7187)
  t376 = extract<47:40>(v7187)
  t377 = extract<39:32>(v7187)
  t378 = extract<31:24>(v7187)
  t379 = extract<23:16>(v7187)
  t380 = extract<15:8>(v7187)
  t381 = extract<63:56>(v7373)
  t382 = extract<55:48>(v7373)
  t383 = extract<47:40>(v7373)
  t384 = extract<39:32>(v7373)
  t385 = extract<31:24>(v7373)
  t386 = extract<23:16>(v7373)
  t387 = extract<15:8>(v7373)
  t388 = extract<63:56>(v7622)
  t389 = extract<55:48>(v7622)
  t390 = extract<47:40>(v7622)
  t391 = extract<39:32>(v7622)
  t392 = extract<31:24>(v7622)
  t393 = extract<23:16>(v7622)
  t394 = extract<15:8>(v7622)
  t395 = extract<63:56>(v7652)
  t396 = extract<55:48>(v7652)
  t397 = extract<47:40>(v7652)
  t398 = extract<39:32>(v7652)
  t399 = extract<31:24>(v7652)
  t400 = extract<23:16>(v7652)
  t401 = extract<15:8>(v7652)
  t402 = extract<7:0>(v7793)
  t403 = (0x2 * extract<7:0>(v7793))
  t404 = (0x3 * extract<7:0>(v7793))
  t405 = (0x4 * extract<7:0>(v7793))
  t406 = (0x5 * extract<7:0>(v7793))
  t407 = (0x6 * extract<7:0>(v7793))
  t408 = (0x7 * extract<7:0>(v7793))
  t409 = (0x8 * extract<7:0>(v7793))
  t410 = (0x9 * extract<7:0>(v7793))
  t411 = (0xa * extract<7:0>(v7793))
  t412 = (0xb * extract<7:0>(v7793))
  t413 = (0xc * extract<7:0>(v7793))
  t414 = (0xd * extract<7:0>(v7793))
  t415 = (0xe * extract<7:0>(v7793))
  t416 = (0xf * extract<7:0>(v7793))
  t417 = (0x10 * extract<7:0>(v7793))
  t418 = (0x11 * extract<7:0>(v7793))
  t419 = (0x12 * extract<7:0>(v7793))
  t420 = (0x13 * extract<7:0>(v7793))
  t421 = (0x14 * extract<7:0>(v7793))
  t422 = (0x15 * extract<7:0>(v7793))
  t423 = (0x16 * extract<7:0>(v7793))
  t424 = (0x17 * extract<7:0>(v7793))
  t425 = (0x18 * extract<7:0>(v7793))
  t426 = (0x19 * extract<7:0>(v7793))
  t427 = (0x1a * extract<7:0>(v7793))
  t428 = (0x1b * extract<7:0>(v7793))
  t429 = (0x1c * extract<7:0>(v7793))
  t430 = (0x1d * extract<7:0>(v7793))
  t431 = (0x1e * extract<7:0>(v7793))
  t432 = (0x1f * extract<7:0>(v7793))
  t433 = (0x20 * extract<7:0>(v7793))
  t434 = (0x21 * extract<7:0>(v7793))
  t435 = (0x22 * extract<7:0>(v7793))
  t436 = (0x23 * extract<7:0>(v7793))
  t437 = (0x24 * extract<7:0>(v7793))
  t438 = (0x25 * extract<7:0>(v7793))
  t439 = (0x26 * extract<7:0>(v7793))
  t440 = (0x27 * extract<7:0>(v7793))
  t441 = (0x28 * extract<7:0>(v7793))
  t442 = (0x29 * extract<7:0>(v7793))
  t443 = (0x2a * extract<7:0>(v7793))
  t444 = (0x2b * extract<7:0>(v7793))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a17175: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a85426: mov rbp, rsp
    rbp = v2796;

    // 0x140a85430: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x140a85438: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v2757;

    // 0x140a85454: mov r9, rdx
    r9 = v2831;

    // 0x140a8545a: mov rax, r9
    rax = v2835;

    // 0x140a8547f: mov rcx, rax
    rcx = v2880;

    // 0x140a85482: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140a854be: or r11, rcx
    r11 = v2944;

    // 0x140a854c1: mov r8, rcx
    r8 = v2882;

    // 0x140a854c8: imul rsi, r11
    rsi = v2855;

    // 0x140a854df: add rcx, rax
    rcx = t1;

    // 0x140a854f0: add rax, rcx
    rax = t2;

    // 0x140a854f3: mov r15, rax
    r15 = v3027;

    // 0x140a854fd: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x140a85508: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140a85511: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140a8551f: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140a85524: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140a85533: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140a85542: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140a8554e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140a8555a: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140a85566: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140a85575: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140a85584: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140a85593: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2742;

    // 0x140a855b6: mov rbx, r9
    rbx = v2835;

    // 0x140a855c9: imul r15, r11
    r15 = v3231;

    // 0x140a855e4: sub rdx, rcx
    rdx = t3;

    // 0x140a855e7: imul rdx, r11
    rdx = v3279;

    // 0x140a85615: mov r11, qword ptr [rbp - 8]
    r11 = v2914;

    // 0x140a8561d: add rax, rdi
    rax = v3293;

    // 0x140a85658: sub r9, rdi
    r9 = v3391;

    // 0x140a8566b: add rax, rdi
    rax = v3417;

    // 0x140a85676: add rax, rbx
    rax = v3425;

    // 0x140a85680: mov rdx, qword ptr [rdx + rcx]
    rdx = t4;

    // 0x140a85691: mov rax, qword ptr [rbp - 0xa8]
    rax = v3104;

    // 0x140a8569c: mov r9, rdx
    r9 = v3467;

    // 0x140a8569f: sub r9, rdi
    r9 = t5;

    // 0x140a856ac: add rbx, r9
    rbx = t6;

    // 0x140a856c3: sub r9, rbx
    r9 = v3511;

    // 0x140a856d3: add rbx, rdi
    rbx = v3480;

    // 0x140a856f1: mov r9, r10
    r9 = v3087;

    // 0x140a856fb: mov rcx, r9
    rcx = v3574;

    // 0x140a85702: mov rbx, r9
    rbx = v3574;

    // 0x140a8570c: add rax, r15
    rax = v3551;

    // 0x140a85727: mov r9, r10
    r9 = v3087;

    // 0x140a85731: mov rcx, r9
    rcx = v3644;

    // 0x140a85738: mov r15, r9
    r15 = v3644;

    // 0x140a8576a: mov r12, r10
    r12 = v3087;

    // 0x140a85774: mov rcx, r12
    rcx = v3723;

    // 0x140a8577b: mov rdi, r12
    rdi = v3723;

    // 0x140a85799: mov r12, r10
    r12 = v3087;

    // 0x140a857a3: mov rcx, r12
    rcx = v3781;

    // 0x140a857aa: mov r13, r12
    r13 = v3781;

    // 0x140a857f2: mov rcx, r10
    rcx = v3871;

    // 0x140a857f9: mov r12, r10
    r12 = v3871;

    // 0x140a85835: mov r15, rdx
    r15 = v3467;

    // 0x140a85838: xor r15, rdi
    r15 = t7;

    // 0x140a8583b: imul r15, rdi
    r15 = t8;

    // 0x140a8583f: mov rcx, r15
    rcx = v3961;

    // 0x140a85842: shr rcx, 0x3c
    rcx = t9;

    // 0x140a85846: mov rbx, r15
    rbx = v3961;

    // 0x140a85849: shr rbx, 0x20
    rbx = t10;

    // 0x140a8584d: shr rbx, cl
    rbx = t11;

    // 0x140a8585a: mov r13, rdx
    r13 = v3467;

    // 0x140a8585d: xor r13, r12
    r13 = t12;

    // 0x140a85860: imul r13, r12
    r13 = t13;

    // 0x140a85864: mov rcx, r13
    rcx = v4001;

    // 0x140a85867: shr rcx, 0x3c
    rcx = t14;

    // 0x140a8586b: mov r10, r13
    r10 = v4001;

    // 0x140a8586e: shr r10, 0x20
    r10 = t15;

    // 0x140a85872: shr r10, cl
    r10 = t16;

    // 0x140a85875: xor rbx, r15
    rbx = t17;

    // 0x140a85878: imul rbx, rdi
    rbx = t18;

    // 0x140a8587c: xor r10, r13
    r10 = t19;

    // 0x140a8587f: imul r10, r12
    r10 = t20;

    // 0x140a85883: xor rbx, r10
    rbx = t21;

    // 0x140a85890: xor rdi, rbx
    rdi = t22;

    // 0x140a8589d: mov r15, rdx
    r15 = v3467;

    // 0x140a858a0: xor r15, rbx
    r15 = t23;

    // 0x140a858a3: imul r15, rbx
    r15 = t24;

    // 0x140a858a7: mov rcx, r15
    rcx = v4079;

    // 0x140a858aa: shr rcx, 0x3c
    rcx = t25;

    // 0x140a858ae: mov r12, r15
    r12 = v4079;

    // 0x140a858b1: shr r12, 0x20
    r12 = t26;

    // 0x140a858b5: shr r12, cl
    r12 = t27;

    // 0x140a858b8: xor r12, r15
    r12 = t28;

    // 0x140a858bb: imul r12, rbx
    r12 = t29;

    // 0x140a858bf: xor r12, r10
    r12 = t30;

    // 0x140a858cc: xor rcx, r12
    rcx = t31;

    // 0x140a858d3: mov r11, r14
    r11 = v2820;

    // 0x140a858e1: mov r8, qword ptr [rbp - 8]
    r8 = v2914;

    // 0x140a858f9: sub rbx, r9
    rbx = v4176;

    // 0x140a85907: or rcx, rdi
    rcx = t32;

    // 0x140a8590a: sete dil
    rdi = t33;

    // 0x140a85918: mov r12, rdx
    r12 = v3467;

    // 0x140a8591b: xor r12, r15
    r12 = t34;

    // 0x140a8591e: imul r12, r15
    r12 = t35;

    // 0x140a85922: mov rcx, r12
    rcx = v4218;

    // 0x140a85925: shr rcx, 0x3c
    rcx = t36;

    // 0x140a85929: mov r13, r12
    r13 = v4218;

    // 0x140a8592c: shr r13, 0x20
    r13 = t37;

    // 0x140a85930: shr r13, cl
    r13 = t38;

    // 0x140a85933: xor r13, r12
    r13 = t39;

    // 0x140a85936: imul r13, r15
    r13 = t40;

    // 0x140a8593d: xor r13, r10
    r13 = t41;

    // 0x140a85952: sete al
    rax = t42;

    // 0x140a8595b: mov r8, rax
    r8 = v4288;

    // 0x140a8596c: xor rdx, rdi
    rdx = t43;

    // 0x140a8596f: imul rdx, rdi
    rdx = t44;

    // 0x140a85973: mov rcx, rdx
    rcx = v4317;

    // 0x140a85976: shr rcx, 0x3c
    rcx = t45;

    // 0x140a8597a: mov rax, rdx
    rax = v4317;

    // 0x140a8597d: shr rax, 0x20
    rax = t46;

    // 0x140a85981: shr rax, cl
    rax = t47;

    // 0x140a85984: xor rax, rdx
    rax = t48;

    // 0x140a85987: imul rax, rdi
    rax = t49;

    // 0x140a8598b: xor rax, r10
    rax = t50;

    // 0x140a85995: add rbx, r9
    rbx = v4135;

    // 0x140a85998: mov rcx, rax
    rcx = v4357;

    // 0x140a8599b: sub rcx, rbx
    rcx = v4383;

    // 0x140a859a8: add rdx, rcx
    rdx = t51;

    // 0x140a859b9: mov r9, rsi
    r9 = v3195;

    // 0x140a859c3: mov rcx, r9
    rcx = v4418;

    // 0x140a859ca: mov r8, r9
    r8 = v4418;

    // 0x140a859d1: shr r8, cl
    r8 = v4433;

    // 0x140a859d4: add rdx, rbx
    rdx = v4375;

    // 0x140a859e8: mov r10, rsi
    r10 = v3195;

    // 0x140a859f2: mov rcx, r10
    rcx = v4477;

    // 0x140a859f9: mov r9, r10
    r9 = v4477;

    // 0x140a85a24: mov rbx, rsi
    rbx = v3195;

    // 0x140a85a2e: mov rcx, rbx
    rcx = v4544;

    // 0x140a85a35: mov r8, rbx
    r8 = v4544;

    // 0x140a85a53: mov rbx, rsi
    rbx = v3195;

    // 0x140a85a5d: mov rcx, rbx
    rcx = v4602;

    // 0x140a85a64: mov r15, rbx
    r15 = v4602;

    // 0x140a85a95: mov r14, qword ptr [rbp - 0x10]
    r14 = v2882;

    // 0x140a85a9c: mov r8, r11
    r8 = v4139;

    // 0x140a85aac: sub r10, rdx
    r10 = v4687;

    // 0x140a85aba: mov r11, r10
    r11 = v4710;

    // 0x140a85acd: mov rdi, rsi
    rdi = v3195;

    // 0x140a85ad7: mov rcx, rdi
    rcx = v4736;

    // 0x140a85ade: mov r10, rdi
    r10 = v4736;

    // 0x140a85af5: mov r13, rsi
    r13 = v3195;

    // 0x140a85aff: mov rcx, r13
    rcx = v4783;

    // 0x140a85b06: mov rdi, r13
    rdi = v4783;

    // 0x140a85b28: mov r12, rsi
    r12 = v3195;

    // 0x140a85b32: mov rcx, r12
    rcx = v4845;

    // 0x140a85b39: mov r13, r12
    r13 = v4845;

    // 0x140a85b40: shr r13, cl
    r13 = v4860;

    // 0x140a85b74: mov r12, rsi
    r12 = v3195;

    // 0x140a85b7e: mov rcx, r12
    rcx = v4928;

    // 0x140a85b85: mov r13, r12
    r13 = v4928;

    // 0x140a85bc1: mov rcx, rsi
    rcx = v5009;

    // 0x140a85bc8: mov rax, rsi
    rax = v5009;

    // 0x140a85bd9: mov r15, rcx
    r15 = v5040;

    // 0x140a85bf1: mov rdi, rax
    rdi = v5071;

    // 0x140a85bf4: sub rdi, rdx
    rdi = v5089;

    // 0x140a85bf7: mov r12, r11
    r12 = v4714;

    // 0x140a85bfa: sub rdi, r11
    rdi = v5091;

    // 0x140a85c07: mov r14, qword ptr [rbp - 0x28]
    r14 = v3130;

    // 0x140a85c0b: mov r10, r14
    r10 = v5111;

    // 0x140a85c0e: xor r10, r9
    r10 = v5109;

    // 0x140a85c15: mov rcx, r10
    rcx = v5122;

    // 0x140a85c1c: mov rsi, r10
    rsi = v5122;

    // 0x140a85c44: mov r9, r14
    r9 = v5111;

    // 0x140a85c47: xor r9, rdi
    r9 = v5172;

    // 0x140a85c4e: mov rcx, r9
    rcx = v5183;

    // 0x140a85c55: mov rbx, r9
    rbx = v5183;

    // 0x140a85c80: mov r9, r14
    r9 = v5111;

    // 0x140a85c83: mov r13, r14
    r13 = v5111;

    // 0x140a85c86: xor r9, rdi
    r9 = v5239;

    // 0x140a85c8d: mov rcx, r9
    rcx = v5252;

    // 0x140a85c94: mov rbx, r9
    rbx = v5252;

    // 0x140a85cbc: mov r11, qword ptr [rbp - 0x18]
    r11 = v3380;

    // 0x140a85cc7: mov r14, r12
    r14 = v5099;

    // 0x140a85cca: add rdi, rdx
    rdi = v4447;

    // 0x140a85cd7: sub r9, rdi
    r9 = v5335;

    // 0x140a85cf5: mov r15, r13
    r15 = v5243;

    // 0x140a85cf8: xor r15, r10
    r15 = v5371;

    // 0x140a85cff: mov rcx, r15
    rcx = v5382;

    // 0x140a85d06: mov r12, r15
    r12 = v5382;

    // 0x140a85d3a: mov r15, r10
    r15 = v5452;

    // 0x140a85d47: mov r11, r13
    r11 = v5243;

    // 0x140a85d4a: mov r12, r13
    r12 = v5243;

    // 0x140a85d4d: xor r11, r10
    r11 = v5461;

    // 0x140a85d54: mov rcx, r11
    rcx = v5474;

    // 0x140a85d5b: mov rbx, r11
    rbx = v5474;

    // 0x140a85d73: mov rcx, rbx
    rcx = v5514;

    // 0x140a85d76: sub rcx, rdx
    rcx = v5532;

    // 0x140a85d79: sub rcx, r14
    rcx = v5534;

    // 0x140a85d7c: sub rcx, rax
    rcx = v5542;

    // 0x140a85d7f: sub rcx, r9
    rcx = v5550;

    // 0x140a85d8f: add rdi, qword ptr [rbp - 0xb0]
    rdi = v3048;

    // 0x140a85d96: add rdi, r9
    rdi = v5576;

    // 0x140a85daa: add rcx, rax
    rcx = v5594;

    // 0x140a85dbe: mov rdi, r8
    rdi = v4678;

    // 0x140a85dd1: mov r8, qword ptr [rbp - 0x30]
    r8 = v3143;

    // 0x140a85dd5: xor rdx, r8
    rdx = t52;

    // 0x140a85dd8: mov r9, qword ptr [rbp - 0x60]
    r9 = v3061;

    // 0x140a85ddc: sub r9, rdx
    r9 = t53;

    // 0x140a85ddf: mov rsi, r9
    rsi = v5657;

    // 0x140a85df7: mov r10, rdi
    r10 = v5627;

    // 0x140a85dfa: lea rax, [rsi + rdx]
    rax = v5648;

    // 0x140a85dfe: sub rcx, rax
    rcx = t54;

    // 0x140a85e0b: add rdi, rcx
    rdi = t55;

    // 0x140a85e16: sub r9, rsi
    r9 = v5657;

    // 0x140a85e19: sub r9, rdi
    r9 = v5706;

    // 0x140a85e26: add r11, qword ptr [rbp - 0x38]
    r11 = t56;

    // 0x140a85e3e: add r11, rcx
    r11 = t57;

    // 0x140a85e41: mov rcx, r11
    rcx = v5752;

    // 0x140a85e44: sub rcx, rdx
    rcx = t58;

    // 0x140a85e47: sub rcx, rsi
    rcx = v5762;

    // 0x140a85e4a: add rax, rdi
    rax = v5682;

    // 0x140a85e4d: sub rcx, rdi
    rcx = v5770;

    // 0x140a85e5d: or r13, qword ptr [rbp - 0x40]
    r13 = v2944;

    // 0x140a85e61: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5040;

    // 0x140a85e65: or rdx, qword ptr [rbp - 8]
    rdx = v4697;

    // 0x140a85e69: or r13, rdx
    r13 = v5814;

    // 0x140a85e6c: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4288;

    // 0x140a85e70: or rdx, rdi
    rdx = v5837;

    // 0x140a85e77: mov rsi, r9
    rsi = v5714;

    // 0x140a85e7e: add rax, rdx
    rax = v5778;

    // 0x140a85e81: sub rcx, rdx
    rcx = v5786;

    // 0x140a85e84: sub rsi, rdx
    rsi = v5857;

    // 0x140a85e87: mov r9, qword ptr [rbp - 0x10]
    r9 = v5345;

    // 0x140a85e8f: add rax, rcx
    rax = v5863;

    // 0x140a85e92: sub rsi, rcx
    rsi = v5879;

    // 0x140a85ea0: add rsi, rax
    rsi = v5893;

    // 0x140a85ec1: xor r10, r8
    r10 = t59;

    // 0x140a85ec8: mov eax, dword ptr [rbp - 0xa0]
    rax = t60;

    // 0x140a85ece: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3074;

    // 0x140a85ed2: sub rdx, rax
    rdx = t61;

    // 0x140a85ed5: mov rsi, r13
    rsi = v5830;

    // 0x140a85ed8: mov rcx, rdi
    rcx = v5837;

    // 0x140a85edb: or rsi, rdi
    rsi = v5993;

    // 0x140a85ede: imul rdx, rsi
    rdx = v5985;

    // 0x140a85ee2: sub r10, rax
    r10 = t62;

    // 0x140a85ee5: add rax, rdx
    rax = t63;

    // 0x140a85ee8: sub r10, rdx
    r10 = t64;

    // 0x140a85eeb: or r15, r9
    r15 = v5887;

    // 0x140a85ef2: add r10, rax
    r10 = v6016;

    // 0x140a85ef9: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3091;

    // 0x140a85f00: mov rax, qword ptr [rbp - 0x50]
    rax = v3117;

    // 0x140a85f04: sub rax, rdi
    rax = t65;

    // 0x140a85f07: or r13, r15
    r13 = v5830;

    // 0x140a85f0e: or r13, rcx
    r13 = v6074;

    // 0x140a85f11: imul r13, rax
    r13 = v6066;

    // 0x140a85f1f: sub rcx, qword ptr [rbp - 0x58]
    rcx = t66;

    // 0x140a85f27: mov rax, r12
    rax = v5465;

    // 0x140a85f2a: lea r9, [rcx + r12]
    r9 = v6105;

    // 0x140a85f2e: mov rcx, r12
    rcx = v5465;

    // 0x140a85f3f: mov r8, rax
    r8 = v6130;

    // 0x140a85f45: mov rbx, rax
    rbx = v6141;

    // 0x140a85f48: imul r9, rsi
    r9 = v6126;

    // 0x140a85f57: add rsi, rdx
    rsi = v6142;

    // 0x140a85f5a: mov rax, qword ptr [rbp - 0x80]
    rax = v3089;

    // 0x140a85f5e: sub r11, rax
    r11 = t67;

    // 0x140a85f65: add r11, rax
    r11 = v6175;

    // 0x140a85f6c: add r13, rdi
    r13 = t68;

    // 0x140a85f8d: mov rax, rcx
    rax = v6229;

    // 0x140a85f93: mov r9, rax
    r9 = v6240;

    // 0x140a85f96: add r9, rbx
    r9 = v6146;

    // 0x140a85f9c: mov rsi, rdx
    rsi = v6255;

    // 0x140a85fd0: mov rax, r9
    rax = v6247;

    // 0x140a85fd7: mov rdx, r9
    rdx = v6247;

    // 0x140a85fff: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3448;

    // 0x140a86006: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3603;

    // 0x140a86030: mov r8, r9
    r8 = v6247;

    // 0x140a8604a: mov r12, r9
    r12 = v6247;

    // 0x140a860ce: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6255;

    // 0x140a860d5: mov r15, rcx
    r15 = v6707;

    // 0x140a860dd: mov rax, qword ptr [rbp - 0x20]
    rax = v5794;

    // 0x140a86129: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x140a86130: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5606;

    // 0x140a8613b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5924;

    // 0x140a86144: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6043;

    // 0x140a8614d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6189;

    // 0x140a86156: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6208;

    // 0x140a86175: btr r10, 0x3f
    r10 = v6700;

    // 0x140a8617d: mov rax, qword ptr [rbp - 0x58]
    rax = v6105;

    // 0x140a86181: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6148;

    // 0x140a86185: sub rax, rcx
    rax = t69;

    // 0x140a86188: add rcx, qword ptr [rbp - 0x108]
    rcx = t70;

    // 0x140a8618f: add rax, r10
    rax = t71;

    // 0x140a86192: mov r9, qword ptr [rbp - 0x30]
    r9 = v6032;

    // 0x140a8619a: add rcx, rax
    rcx = v6967;

    // 0x140a861a5: mov rax, qword ptr [rbp - 0x110]
    rax = v3156;

    // 0x140a861ac: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5962;

    // 0x140a861b0: sub rcx, rax
    rcx = t72;

    // 0x140a861b7: add rcx, rax
    rcx = v7008;

    // 0x140a861d3: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3169;

    // 0x140a861da: sub rax, rdx
    rax = t73;

    // 0x140a861e7: add rcx, rax
    rcx = t74;

    // 0x140a861ee: add rcx, rdx
    rcx = v7052;

    // 0x140a861f9: mov rax, qword ptr [rbp - 0x80]
    rax = v3089;

    // 0x140a861fd: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3182;

    // 0x140a86204: sub rcx, rax
    rcx = t75;

    // 0x140a86207: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3932;

    // 0x140a86212: add rax, rdx
    rax = v7095;

    // 0x140a86215: mov rdi, rdx
    rdi = v7109;

    // 0x140a86218: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3091;

    // 0x140a8621f: sub rdx, rax
    rdx = t76;

    // 0x140a86222: mov r8, qword ptr [rbp - 0x88]
    r8 = v4158;

    // 0x140a8622d: add rax, rdx
    rax = v7113;

    // 0x140a86230: add rdx, rdi
    rdx = v7121;

    // 0x140a86233: sub rcx, rdx
    rcx = v7099;

    // 0x140a8623b: add rcx, rax
    rcx = v7139;

    // 0x140a8623e: sub r10, rcx
    r10 = t77;

    // 0x140a86245: add r10, rcx
    r10 = v7167;

    // 0x140a8625a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5040;

    // 0x140a8626c: add rcx, rax
    rcx = v7214;

    // 0x140a86287: add rdx, rax
    rdx = v7230;

    // 0x140a8628a: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5459;

    // 0x140a86295: add rdx, rcx
    rdx = v7232;

    // 0x140a862aa: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3048;

    // 0x140a862bf: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5514;

    // 0x140a862c6: sub rdx, rax
    rdx = v7291;

    // 0x140a862e0: add rdx, rax
    rdx = v7317;

    // 0x140a862e7: add rdx, rcx
    rdx = v7319;

    // 0x140a86311: add rax, qword ptr [rbp - 0xf0]
    rax = t78;

    // 0x140a8632a: mov rsi, r8
    rsi = v7133;

    // 0x140a86349: add rcx, rsi
    rcx = v7406;

    // 0x140a86351: sub rsi, rcx
    rsi = v7402;

    // 0x140a8635e: add rdx, rsi
    rdx = v7428;

    // 0x140a86366: sub rsi, rdx
    rsi = v7420;

    // 0x140a86369: mov r9, rsi
    r9 = v7442;

    // 0x140a86376: add rsi, r9
    rsi = v7452;

    // 0x140a8637d: sub r9, rsi
    r9 = v7450;

    // 0x140a8638a: add rdi, r9
    rdi = v7474;

    // 0x140a86392: sub r9, rdi
    r9 = v7466;

    // 0x140a8639f: add r8, r9
    r8 = v7496;

    // 0x140a863a6: add rax, qword ptr [rbp - 0xa8]
    rax = v3104;

    // 0x140a863ad: add rax, rcx
    rax = v7510;

    // 0x140a863b0: add rax, rdx
    rax = v7518;

    // 0x140a863b3: add rax, rsi
    rax = v7526;

    // 0x140a863b6: add rax, rdi
    rax = v7534;

    // 0x140a863b9: add rax, r8
    rax = v7542;

    // 0x140a863d3: pop rbp
    rbp = v2057;

    // 0x1403d9f75: mov rsp, r12
    rsp = v6851;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6866;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6879;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6892;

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
    r9 = v6905;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6989;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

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
    rbx = v7024;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7076;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7187;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v7602;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v7602;

    // 0x140016112: imul r9, r8
    r9 = t79;

    // 0x140016116: mov r10, r9
    r10 = v7718;

    // 0x140016119: shr r10, 0x20
    r10 = t80;

    // 0x14001611d: mov rcx, r9
    rcx = v7718;

    // 0x140016120: shr rcx, 0x3c
    rcx = t81;

    // 0x140016124: shr r10, cl
    r10 = t82;

    // 0x140016127: xor r10, r9
    r10 = t83;

    // 0x14001612a: imul r10, r8
    r10 = t84;

    // 0x14001612e: xor r10, rax
    r10 = t85;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t86;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t87;

    // 0x140016155: xor rcx, rax
    rcx = t88;

    // 0x140016158: xor rcx, rdx
    rcx = t89;

    // 0x140016165: imul rax, r10
    rax = t90;

    // 0x140016170: sub rdx, rax
    rdx = t91;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t92;
    *(uint8_t*)0x7fff001fee4e = t93;
    *(uint8_t*)0x7fff001fee4d = t94;
    *(uint8_t*)0x7fff001fee4c = t95;
    *(uint8_t*)0x7fff001fee4b = t96;
    *(uint8_t*)0x7fff001fee4a = t97;
    *(uint8_t*)0x7fff001fee49 = t98;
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
    *(uint8_t*)0x7fff001fee77 = t99;
    *(uint8_t*)0x7fff001fee76 = t100;
    *(uint8_t*)0x7fff001fee75 = t101;
    *(uint8_t*)0x7fff001fee74 = t102;
    *(uint8_t*)0x7fff001fee73 = t103;
    *(uint8_t*)0x7fff001fee72 = t104;
    *(uint8_t*)0x7fff001fee71 = t105;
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
    *(uint8_t*)0x7fff001fee97 = t106;
    *(uint8_t*)0x7fff001fee96 = t107;
    *(uint8_t*)0x7fff001fee95 = t108;
    *(uint8_t*)0x7fff001fee94 = t109;
    *(uint8_t*)0x7fff001fee93 = t110;
    *(uint8_t*)0x7fff001fee92 = t111;
    *(uint8_t*)0x7fff001fee91 = t112;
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
    *(uint8_t*)0x7fff001feecf = t113;
    *(uint8_t*)0x7fff001feece = t114;
    *(uint8_t*)0x7fff001feecd = t115;
    *(uint8_t*)0x7fff001feecc = t116;
    *(uint8_t*)0x7fff001feecb = t117;
    *(uint8_t*)0x7fff001feeca = t118;
    *(uint8_t*)0x7fff001feec9 = t119;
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
    *(uint8_t*)0x7fff001fee27 = t120;
    *(uint8_t*)0x7fff001fee26 = t121;
    *(uint8_t*)0x7fff001fee25 = t122;
    *(uint8_t*)0x7fff001fee24 = t123;
    *(uint8_t*)0x7fff001fee23 = t124;
    *(uint8_t*)0x7fff001fee22 = t125;
    *(uint8_t*)0x7fff001fee21 = t126;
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
    *(uint8_t*)0x7fff001fef2f = t127;
    *(uint8_t*)0x7fff001fef2e = t128;
    *(uint8_t*)0x7fff001fef2d = t129;
    *(uint8_t*)0x7fff001fef2c = t130;
    *(uint8_t*)0x7fff001fef2b = t131;
    *(uint8_t*)0x7fff001fef2a = t132;
    *(uint8_t*)0x7fff001fef29 = t133;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t134;
    *(uint8_t*)0x7fff001fef3e = t135;
    *(uint8_t*)0x7fff001fef3d = t136;
    *(uint8_t*)0x7fff001fef3c = t137;
    *(uint8_t*)0x7fff001fef3b = t138;
    *(uint8_t*)0x7fff001fef3a = t139;
    *(uint8_t*)0x7fff001fef39 = t140;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t141;
    *(uint8_t*)0x7fff001fef46 = t142;
    *(uint8_t*)0x7fff001fef45 = t143;
    *(uint8_t*)0x7fff001fef44 = t144;
    *(uint8_t*)0x7fff001fef43 = t145;
    *(uint8_t*)0x7fff001fef42 = t146;
    *(uint8_t*)0x7fff001fef41 = t147;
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
    *(uint8_t*)0x7fff001fef67 = t148;
    *(uint8_t*)0x7fff001fef66 = t149;
    *(uint8_t*)0x7fff001fef65 = t150;
    *(uint8_t*)0x7fff001fef64 = t151;
    *(uint8_t*)0x7fff001fef63 = t152;
    *(uint8_t*)0x7fff001fef62 = t153;
    *(uint8_t*)0x7fff001fef61 = t154;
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
    *(uint8_t*)0x7fff001fef97 = t155;
    *(uint8_t*)0x7fff001fef96 = t156;
    *(uint8_t*)0x7fff001fef95 = t157;
    *(uint8_t*)0x7fff001fef94 = t158;
    *(uint8_t*)0x7fff001fef93 = t159;
    *(uint8_t*)0x7fff001fef92 = t160;
    *(uint8_t*)0x7fff001fef91 = t161;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t162;
    *(uint8_t*)0x7fff001fef9e = t163;
    *(uint8_t*)0x7fff001fef9d = t164;
    *(uint8_t*)0x7fff001fef9c = t165;
    *(uint8_t*)0x7fff001fef9b = t166;
    *(uint8_t*)0x7fff001fef9a = t167;
    *(uint8_t*)0x7fff001fef99 = t168;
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
    *(uint8_t*)0x7fff001fefb7 = t169;
    *(uint8_t*)0x7fff001fefb6 = t170;
    *(uint8_t*)0x7fff001fefb5 = t171;
    *(uint8_t*)0x7fff001fefb4 = t172;
    *(uint8_t*)0x7fff001fefb3 = t173;
    *(uint8_t*)0x7fff001fefb2 = t174;
    *(uint8_t*)0x7fff001fefb1 = t175;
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

    // 0x14040c273: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a17186: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a17194: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141a171a6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141a171bb: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x140a85425: push rbp
    *(uint8_t*)0x7fff001fee37 = t148;
    *(uint8_t*)0x7fff001fee36 = t149;
    *(uint8_t*)0x7fff001fee35 = t150;
    *(uint8_t*)0x7fff001fee34 = t151;
    *(uint8_t*)0x7fff001fee33 = t152;
    *(uint8_t*)0x7fff001fee32 = t153;
    *(uint8_t*)0x7fff001fee31 = t154;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a85479: cmp r14, r8
    *(bytes<0>*)<sym> = 0xbb20cb32466cc6ee;

    // 0x140a8548a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t176;
    *(uint8_t*)0x7fff001fedfe = t177;
    *(uint8_t*)0x7fff001fedfd = t178;
    *(uint8_t*)0x7fff001fedfc = t179;
    *(uint8_t*)0x7fff001fedfb = t180;
    *(uint8_t*)0x7fff001fedfa = t181;
    *(uint8_t*)0x7fff001fedf9 = t182;
    *(uint64_t*)0x7fff001fedf8 = v2884;

    // 0x140a8549b: cmp r14, r10
    *(bytes<0>*)<sym> = 0xe30253e078e1756c;

    // 0x140a854a2: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2914;

    // 0x140a854b3: cmp r14, r10
    *(bytes<0>*)<sym> = 0xe30253e078e1756b;

    // 0x140a854ba: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2944;

    // 0x140a854c4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2882;

    // 0x140a854e2: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t183;
    *(uint8_t*)0x7fff001fedde = t184;
    *(uint8_t*)0x7fff001feddd = t185;
    *(uint8_t*)0x7fff001feddc = t186;
    *(uint8_t*)0x7fff001feddb = t187;
    *(uint8_t*)0x7fff001fedda = t188;
    *(uint8_t*)0x7fff001fedd9 = t189;
    *(uint64_t*)0x7fff001fedd8 = v3006;

    // 0x140a854f6: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t190;
    *(uint8_t*)0x7fff001fed2e = t191;
    *(uint8_t*)0x7fff001fed2d = t192;
    *(uint8_t*)0x7fff001fed2c = t193;
    *(uint8_t*)0x7fff001fed2b = t194;
    *(uint8_t*)0x7fff001fed2a = t195;
    *(uint8_t*)0x7fff001fed29 = t196;
    *(uint64_t*)0x7fff001fed28 = v3027;

    // 0x140a85501: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x33;
    *(uint8_t*)0x7fff001fed86 = 0xbd;
    *(uint8_t*)0x7fff001fed85 = 0x3a;
    *(uint8_t*)0x7fff001fed84 = 0xd5;
    *(uint8_t*)0x7fff001fed83 = 0xb7;
    *(uint8_t*)0x7fff001fed82 = 0x23;
    *(uint8_t*)0x7fff001fed81 = 0xeb;
    *(uint64_t*)0x7fff001fed80 = v3048;

    // 0x140a8550d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t197;
    *(uint8_t*)0x7fff001fedd6 = t198;
    *(uint8_t*)0x7fff001fedd5 = t199;
    *(uint8_t*)0x7fff001fedd4 = t200;
    *(uint8_t*)0x7fff001fedd3 = t201;
    *(uint8_t*)0x7fff001fedd2 = t202;
    *(uint8_t*)0x7fff001fedd1 = t203;
    *(uint64_t*)0x7fff001fedd0 = v3061;

    // 0x140a85516: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t204;
    *(uint8_t*)0x7fff001fedee = t205;
    *(uint8_t*)0x7fff001feded = t206;
    *(uint8_t*)0x7fff001fedec = t207;
    *(uint8_t*)0x7fff001fedeb = t208;
    *(uint8_t*)0x7fff001fedea = t209;
    *(uint8_t*)0x7fff001fede9 = t210;
    *(uint64_t*)0x7fff001fede8 = v3074;

    // 0x140a8552c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t211;
    *(uint8_t*)0x7fff001fed9e = t212;
    *(uint8_t*)0x7fff001fed9d = t213;
    *(uint8_t*)0x7fff001fed9c = t214;
    *(uint8_t*)0x7fff001fed9b = t215;
    *(uint8_t*)0x7fff001fed9a = t216;
    *(uint8_t*)0x7fff001fed99 = t217;
    *(uint64_t*)0x7fff001fed98 = v3091;

    // 0x140a8553b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3104;

    // 0x140a8554a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t218;
    *(uint8_t*)0x7fff001fede6 = t219;
    *(uint8_t*)0x7fff001fede5 = t220;
    *(uint8_t*)0x7fff001fede4 = t221;
    *(uint8_t*)0x7fff001fede3 = t222;
    *(uint8_t*)0x7fff001fede2 = t223;
    *(uint8_t*)0x7fff001fede1 = t224;
    *(uint64_t*)0x7fff001fede0 = v3117;

    // 0x140a85556: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3130;

    // 0x140a85562: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t225;
    *(uint8_t*)0x7fff001fee06 = t226;
    *(uint8_t*)0x7fff001fee05 = t227;
    *(uint8_t*)0x7fff001fee04 = t228;
    *(uint8_t*)0x7fff001fee03 = t229;
    *(uint8_t*)0x7fff001fee02 = t230;
    *(uint8_t*)0x7fff001fee01 = t231;
    *(uint64_t*)0x7fff001fee00 = v3143;

    // 0x140a8556e: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t232;
    *(uint8_t*)0x7fff001fed26 = t233;
    *(uint8_t*)0x7fff001fed25 = t234;
    *(uint8_t*)0x7fff001fed24 = t235;
    *(uint8_t*)0x7fff001fed23 = t236;
    *(uint8_t*)0x7fff001fed22 = t237;
    *(uint8_t*)0x7fff001fed21 = t238;
    *(uint64_t*)0x7fff001fed20 = v3156;

    // 0x140a8557d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t239;
    *(uint8_t*)0x7fff001fed96 = t240;
    *(uint8_t*)0x7fff001fed95 = t241;
    *(uint8_t*)0x7fff001fed94 = t242;
    *(uint8_t*)0x7fff001fed93 = t243;
    *(uint8_t*)0x7fff001fed92 = t244;
    *(uint8_t*)0x7fff001fed91 = t245;
    *(uint64_t*)0x7fff001fed90 = v3169;

    // 0x140a8558c: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t246;
    *(uint8_t*)0x7fff001fed1e = t247;
    *(uint8_t*)0x7fff001fed1d = t248;
    *(uint8_t*)0x7fff001fed1c = t249;
    *(uint8_t*)0x7fff001fed1b = t250;
    *(uint8_t*)0x7fff001fed1a = t251;
    *(uint8_t*)0x7fff001fed19 = t252;
    *(uint64_t*)0x7fff001fed18 = v3182;

    // 0x140a855a5: mov qword ptr [rbx + rdi], r15
    *(uint8_t*)0x7fff001fed17 = t253;
    *(uint8_t*)0x7fff001fed16 = t254;
    *(uint8_t*)0x7fff001fed15 = t255;
    *(uint8_t*)0x7fff001fed14 = t256;
    *(uint8_t*)0x7fff001fed13 = t257;
    *(uint8_t*)0x7fff001fed12 = t258;
    *(uint8_t*)0x7fff001fed11 = t259;
    *(uint64_t*)0x7fff001fed10 = v3035;

    // 0x140a855dd: mov dword ptr [rbx + rdi], eax
    *(uint8_t*)0x7fff001fed13 = t243;
    *(uint8_t*)0x7fff001fed12 = t244;
    *(uint8_t*)0x7fff001fed11 = t245;
    *(uint32_t*)0x7fff001fed10 = t260;

    // 0x140a855e0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t261;
    *(uint8_t*)0x7fff001fedb6 = t262;
    *(uint8_t*)0x7fff001fedb5 = t263;
    *(uint8_t*)0x7fff001fedb4 = t264;
    *(uint8_t*)0x7fff001fedb3 = t265;
    *(uint8_t*)0x7fff001fedb2 = t266;
    *(uint8_t*)0x7fff001fedb1 = t267;
    *(uint64_t*)0x7fff001fedb0 = v3089;

    // 0x140a85641: cmp r14, r9
    *(bytes<0>*)<sym> = 0x9f31530ab48d5ac2;

    // 0x140a85672: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3380;

    // 0x140a85679: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x86;
    *(uint8_t*)0x7fff001fed3e = 0x7;
    *(uint8_t*)0x7fff001fed3d = 0xec;
    *(uint8_t*)0x7fff001fed3c = 0xf6;
    *(uint8_t*)0x7fff001fed3b = 0xdd;
    *(uint8_t*)0x7fff001fed3a = 0xa9;
    *(uint8_t*)0x7fff001fed39 = 0x98;
    *(uint64_t*)0x7fff001fed38 = v3448;

    // 0x140a8570f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x1;
    *(uint8_t*)0x7fff001fed49 = 0x60;
    *(uint64_t*)0x7fff001fed48 = v3603;

    // 0x140a85763: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x140a85817: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x9b8571365fe9faf2;

    // 0x140a85824: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3932;

    // 0x140a858e8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4158;

    // 0x140a8594a: cmp r13, rcx
    *(bytes<0>*)<sym> = t268;

    // 0x140a8595e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4288;

    // 0x140a8598e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t269;
    *(uint8_t*)0x7fff001fed46 = t270;
    *(uint8_t*)0x7fff001fed45 = t271;
    *(uint8_t*)0x7fff001fed44 = t272;
    *(uint8_t*)0x7fff001fed43 = t273;
    *(uint8_t*)0x7fff001fed42 = t274;
    *(uint8_t*)0x7fff001fed41 = t275;
    *(uint64_t*)0x7fff001fed40 = v4357;

    // 0x140a85ab2: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4697;

    // 0x140a85bdc: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5040;

    // 0x140a85bea: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x77;
    *(uint8_t*)0x7fff001fed56 = 0x75;
    *(uint8_t*)0x7fff001fed55 = 0x2a;
    *(uint8_t*)0x7fff001fed54 = 0xae;
    *(uint8_t*)0x7fff001fed53 = 0x8f;
    *(uint8_t*)0x7fff001fed52 = 0xf8;
    *(uint8_t*)0x7fff001fed51 = 0x5b;
    *(uint64_t*)0x7fff001fed50 = v5071;

    // 0x140a85cdd: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5345;

    // 0x140a85d27: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3e0a08e235744348;

    // 0x140a85d6f: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x90;
    *(uint8_t*)0x7fff001fee1e = 0xad;
    *(uint8_t*)0x7fff001fee1d = 0x83;
    *(uint8_t*)0x7fff001fee1c = 0x15;
    *(uint8_t*)0x7fff001fee1b = 0xfc;
    *(uint8_t*)0x7fff001fee1a = 0xdb;
    *(uint8_t*)0x7fff001fee19 = 0xc6;
    *(uint64_t*)0x7fff001fee18 = v5514;

    // 0x140a85dad: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xc1;
    *(uint8_t*)0x7fff001fed5e = 0x4d;
    *(uint8_t*)0x7fff001fed5d = 0xe3;
    *(uint8_t*)0x7fff001fed5c = 0xed;
    *(uint8_t*)0x7fff001fed5b = 0x42;
    *(uint8_t*)0x7fff001fed5a = 0xa1;
    *(uint8_t*)0x7fff001fed59 = 0xe4;
    *(uint64_t*)0x7fff001fed58 = v5606;

    // 0x140a85e37: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x49;
    *(uint8_t*)0x7fff001fed6e = 0x6e;
    *(uint8_t*)0x7fff001fed6d = 0xd9;
    *(uint8_t*)0x7fff001fed6c = 0x30;
    *(uint8_t*)0x7fff001fed6b = 0x4;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xde;
    *(uint64_t*)0x7fff001fed68 = v5680;

    // 0x140a85e55: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5794;

    // 0x140a85e73: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5839;

    // 0x140a85e95: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5459;

    // 0x140a85ea3: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t276;
    *(uint8_t*)0x7fff001fedd6 = t277;
    *(uint8_t*)0x7fff001fedd5 = t278;
    *(uint8_t*)0x7fff001fedd4 = t279;
    *(uint8_t*)0x7fff001fedd3 = t280;
    *(uint8_t*)0x7fff001fedd2 = t281;
    *(uint8_t*)0x7fff001fedd1 = t282;
    *(uint64_t*)0x7fff001fedd0 = v5924;

    // 0x140a85ec4: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t283;
    *(uint8_t*)0x7fff001fedfe = t284;
    *(uint8_t*)0x7fff001fedfd = t285;
    *(uint8_t*)0x7fff001fedfc = t286;
    *(uint8_t*)0x7fff001fedfb = t287;
    *(uint8_t*)0x7fff001fedfa = t288;
    *(uint8_t*)0x7fff001fedf9 = t289;
    *(uint64_t*)0x7fff001fedf8 = v5962;

    // 0x140a85ec8: mov eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t260;

    // 0x140a85ef5: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t290;
    *(uint8_t*)0x7fff001fedee = t291;
    *(uint8_t*)0x7fff001feded = t292;
    *(uint8_t*)0x7fff001fedec = t293;
    *(uint8_t*)0x7fff001fedeb = t294;
    *(uint8_t*)0x7fff001fedea = t295;
    *(uint8_t*)0x7fff001fede9 = t296;
    *(uint64_t*)0x7fff001fede8 = v6043;

    // 0x140a85f0a: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6032;

    // 0x140a85f23: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t297;
    *(uint8_t*)0x7fff001fedde = t298;
    *(uint8_t*)0x7fff001feddd = t299;
    *(uint8_t*)0x7fff001feddc = t300;
    *(uint8_t*)0x7fff001feddb = t301;
    *(uint8_t*)0x7fff001fedda = t302;
    *(uint8_t*)0x7fff001fedd9 = t303;
    *(uint64_t*)0x7fff001fedd8 = v6105;

    // 0x140a85f4c: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t304;
    *(uint8_t*)0x7fff001fede6 = t305;
    *(uint8_t*)0x7fff001fede5 = t306;
    *(uint8_t*)0x7fff001fede4 = t307;
    *(uint8_t*)0x7fff001fede3 = t308;
    *(uint8_t*)0x7fff001fede2 = t309;
    *(uint8_t*)0x7fff001fede1 = t310;
    *(uint64_t*)0x7fff001fede0 = v6148;

    // 0x140a85f68: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t311;
    *(uint8_t*)0x7fff001fee0e = t312;
    *(uint8_t*)0x7fff001fee0d = t313;
    *(uint8_t*)0x7fff001fee0c = t314;
    *(uint8_t*)0x7fff001fee0b = t315;
    *(uint8_t*)0x7fff001fee0a = t316;
    *(uint8_t*)0x7fff001fee09 = t317;
    *(uint64_t*)0x7fff001fee08 = v6189;

    // 0x140a85f6f: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t318;
    *(uint8_t*)0x7fff001fed76 = t319;
    *(uint8_t*)0x7fff001fed75 = t320;
    *(uint8_t*)0x7fff001fed74 = t321;
    *(uint8_t*)0x7fff001fed73 = t322;
    *(uint8_t*)0x7fff001fed72 = t323;
    *(uint8_t*)0x7fff001fed71 = t324;
    *(uint64_t*)0x7fff001fed70 = v6208;

    // 0x140a85f9f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6255;

    // 0x140a85fe6: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a85fee: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a8600d: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6394;

    // 0x140a86013: mov dword ptr [rbp - 0x68], ebx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140a8605b: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a8606b: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a86073: mov dword ptr [rbp - 0x64], r15d
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x140a8607e: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a86090: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a860f0: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a860fe: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a8611a: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a86126: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a86137: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0xc1;
    *(uint8_t*)0x7fff001fee46 = 0x4d;
    *(uint8_t*)0x7fff001fee45 = 0xe3;
    *(uint8_t*)0x7fff001fee44 = 0xed;
    *(uint8_t*)0x7fff001fee43 = 0x42;
    *(uint8_t*)0x7fff001fee42 = 0xa1;
    *(uint8_t*)0x7fff001fee41 = 0xe4;
    *(uint64_t*)0x7fff001fee40 = v6853;

    // 0x140a8613f: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t325;
    *(uint8_t*)0x7fff001fee4e = t326;
    *(uint8_t*)0x7fff001fee4d = t327;
    *(uint8_t*)0x7fff001fee4c = t328;
    *(uint8_t*)0x7fff001fee4b = t329;
    *(uint8_t*)0x7fff001fee4a = t330;
    *(uint8_t*)0x7fff001fee49 = t331;
    *(uint64_t*)0x7fff001fee48 = v6866;

    // 0x140a86148: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t332;
    *(uint8_t*)0x7fff001fee76 = t333;
    *(uint8_t*)0x7fff001fee75 = t334;
    *(uint8_t*)0x7fff001fee74 = t335;
    *(uint8_t*)0x7fff001fee73 = t336;
    *(uint8_t*)0x7fff001fee72 = t337;
    *(uint8_t*)0x7fff001fee71 = t338;
    *(uint64_t*)0x7fff001fee70 = v6879;

    // 0x140a86151: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t339;
    *(uint8_t*)0x7fff001fee96 = t340;
    *(uint8_t*)0x7fff001fee95 = t341;
    *(uint8_t*)0x7fff001fee94 = t342;
    *(uint8_t*)0x7fff001fee93 = t343;
    *(uint8_t*)0x7fff001fee92 = t344;
    *(uint8_t*)0x7fff001fee91 = t345;
    *(uint64_t*)0x7fff001fee90 = v6892;

    // 0x140a8615d: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t346;
    *(uint8_t*)0x7fff001fef2e = t347;
    *(uint8_t*)0x7fff001fef2d = t348;
    *(uint8_t*)0x7fff001fef2c = t349;
    *(uint8_t*)0x7fff001fef2b = t350;
    *(uint8_t*)0x7fff001fef2a = t351;
    *(uint8_t*)0x7fff001fef29 = t352;
    *(uint64_t*)0x7fff001fef28 = v6905;

    // 0x140a8619d: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t353;
    *(uint8_t*)0x7fff001fef36 = t354;
    *(uint8_t*)0x7fff001fef35 = t355;
    *(uint8_t*)0x7fff001fef34 = t356;
    *(uint8_t*)0x7fff001fef33 = t357;
    *(uint8_t*)0x7fff001fef32 = t358;
    *(uint8_t*)0x7fff001fef31 = t359;
    *(uint64_t*)0x7fff001fef30 = v6989;

    // 0x140a861ba: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t360;
    *(uint8_t*)0x7fff001fef96 = t361;
    *(uint8_t*)0x7fff001fef95 = t362;
    *(uint8_t*)0x7fff001fef94 = t363;
    *(uint8_t*)0x7fff001fef93 = t364;
    *(uint8_t*)0x7fff001fef92 = t365;
    *(uint8_t*)0x7fff001fef91 = t366;
    *(uint64_t*)0x7fff001fef90 = v7024;

    // 0x140a861f1: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t367;
    *(uint8_t*)0x7fff001fef9e = t368;
    *(uint8_t*)0x7fff001fef9d = t369;
    *(uint8_t*)0x7fff001fef9c = t370;
    *(uint8_t*)0x7fff001fef9b = t371;
    *(uint8_t*)0x7fff001fef9a = t372;
    *(uint8_t*)0x7fff001fef99 = t373;
    *(uint64_t*)0x7fff001fef98 = v7076;

    // 0x140a86248: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t374;
    *(uint8_t*)0x7fff001fefb6 = t375;
    *(uint8_t*)0x7fff001fefb5 = t376;
    *(uint8_t*)0x7fff001fefb4 = t377;
    *(uint8_t*)0x7fff001fefb3 = t378;
    *(uint8_t*)0x7fff001fefb2 = t379;
    *(uint8_t*)0x7fff001fefb1 = t380;
    *(uint64_t*)0x7fff001fefb0 = v7187;

    // 0x140a86298: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xd9;
    *(uint8_t*)0x7fff001fefde = 0x13;
    *(uint8_t*)0x7fff001fefdd = 0x96;
    *(uint8_t*)0x7fff001fefdc = 0x3a;
    *(uint8_t*)0x7fff001fefdb = 0x1a;
    *(uint8_t*)0x7fff001fefda = 0x7f;
    *(uint8_t*)0x7fff001fefd9 = 0x54;
    *(uint64_t*)0x7fff001fefd8 = v7246;

    // 0x140a862ea: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xb9;
    *(uint8_t*)0x7fff001fefe6 = 0x52;
    *(uint8_t*)0x7fff001fefe5 = 0x56;
    *(uint8_t*)0x7fff001fefe4 = 0x41;
    *(uint8_t*)0x7fff001fefe3 = 0x8d;
    *(uint8_t*)0x7fff001fefe2 = 0xa0;
    *(uint8_t*)0x7fff001fefe1 = 0xbe;
    *(uint64_t*)0x7fff001fefe0 = v7331;

    // 0x140a862fc: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7350;

    // 0x140a86318: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t381;
    *(uint8_t*)0x7fff001feff6 = t382;
    *(uint8_t*)0x7fff001feff5 = t383;
    *(uint8_t*)0x7fff001feff4 = t384;
    *(uint8_t*)0x7fff001feff3 = t385;
    *(uint8_t*)0x7fff001feff2 = t386;
    *(uint8_t*)0x7fff001feff1 = t387;
    *(uint64_t*)0x7fff001feff0 = v7373;

    // 0x1403d9f78: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x9f;
    *(uint64_t*)0x7fff001fee38 = 0x1403d9f7d;

    // 0x1403d9f85: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x9f;
    *(uint64_t*)0x7fff001feff8 = 0x1403d9f89;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t388;
    *(uint8_t*)0x7fff001feff6 = t389;
    *(uint8_t*)0x7fff001feff5 = t390;
    *(uint8_t*)0x7fff001feff4 = t391;
    *(uint8_t*)0x7fff001feff3 = t392;
    *(uint8_t*)0x7fff001feff2 = t393;
    *(uint8_t*)0x7fff001feff1 = t394;
    *(uint64_t*)0x7fff001feff0 = v7622;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t395;
    *(uint8_t*)0x7fff001fefee = t396;
    *(uint8_t*)0x7fff001fefed = t397;
    *(uint8_t*)0x7fff001fefec = t398;
    *(uint8_t*)0x7fff001fefeb = t399;
    *(uint8_t*)0x7fff001fefea = t400;
    *(uint8_t*)0x7fff001fefe9 = t401;
    *(uint64_t*)0x7fff001fefe8 = v7652;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x86e38add927112a4: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t402;
    *(uint8_t*)0x3b575480b706633c = t402;

    // 0x86e38add927112a6: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t403;
    *(uint8_t*)0x3b575480b706633c = t403;

    // 0x86e38add927112a8: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t404;
    *(uint8_t*)0x3b575480b706633c = t404;

    // 0x86e38add927112aa: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t405;
    *(uint8_t*)0x3b575480b706633c = t405;

    // 0x86e38add927112ac: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t406;
    *(uint8_t*)0x3b575480b706633c = t406;

    // 0x86e38add927112ae: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t407;
    *(uint8_t*)0x3b575480b706633c = t407;

    // 0x86e38add927112b0: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t408;
    *(uint8_t*)0x3b575480b706633c = t408;

    // 0x86e38add927112b2: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t409;
    *(uint8_t*)0x3b575480b706633c = t409;

    // 0x86e38add927112b4: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t410;
    *(uint8_t*)0x3b575480b706633c = t410;

    // 0x86e38add927112b6: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t411;
    *(uint8_t*)0x3b575480b706633c = t411;

    // 0x86e38add927112b8: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t412;
    *(uint8_t*)0x3b575480b706633c = t412;

    // 0x86e38add927112ba: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t413;
    *(uint8_t*)0x3b575480b706633c = t413;

    // 0x86e38add927112bc: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t414;
    *(uint8_t*)0x3b575480b706633c = t414;

    // 0x86e38add927112be: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t415;
    *(uint8_t*)0x3b575480b706633c = t415;

    // 0x86e38add927112c0: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t416;
    *(uint8_t*)0x3b575480b706633c = t416;

    // 0x86e38add927112c2: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t417;
    *(uint8_t*)0x3b575480b706633c = t417;

    // 0x86e38add927112c4: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t418;
    *(uint8_t*)0x3b575480b706633c = t418;

    // 0x86e38add927112c6: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t419;
    *(uint8_t*)0x3b575480b706633c = t419;

    // 0x86e38add927112c8: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t420;
    *(uint8_t*)0x3b575480b706633c = t420;

    // 0x86e38add927112ca: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t421;
    *(uint8_t*)0x3b575480b706633c = t421;

    // 0x86e38add927112cc: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t422;
    *(uint8_t*)0x3b575480b706633c = t422;

    // 0x86e38add927112ce: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t423;
    *(uint8_t*)0x3b575480b706633c = t423;

    // 0x86e38add927112d0: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t424;
    *(uint8_t*)0x3b575480b706633c = t424;

    // 0x86e38add927112d2: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t425;
    *(uint8_t*)0x3b575480b706633c = t425;

    // 0x86e38add927112d4: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t426;
    *(uint8_t*)0x3b575480b706633c = t426;

    // 0x86e38add927112d6: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t427;
    *(uint8_t*)0x3b575480b706633c = t427;

    // 0x86e38add927112d8: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t428;
    *(uint8_t*)0x3b575480b706633c = t428;

    // 0x86e38add927112da: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t429;
    *(uint8_t*)0x3b575480b706633c = t429;

    // 0x86e38add927112dc: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t430;
    *(uint8_t*)0x3b575480b706633c = t430;

    // 0x86e38add927112de: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t431;
    *(uint8_t*)0x3b575480b706633c = t431;

    // 0x86e38add927112e0: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t432;
    *(uint8_t*)0x3b575480b706633c = t432;

    // 0x86e38add927112e2: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t433;
    *(uint8_t*)0x3b575480b706633c = t433;

    // 0x86e38add927112e4: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t434;
    *(uint8_t*)0x3b575480b706633c = t434;

    // 0x86e38add927112e6: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t435;
    *(uint8_t*)0x3b575480b706633c = t435;

    // 0x86e38add927112e8: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t436;
    *(uint8_t*)0x3b575480b706633c = t436;

    // 0x86e38add927112ea: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t437;
    *(uint8_t*)0x3b575480b706633c = t437;

    // 0x86e38add927112ec: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t438;
    *(uint8_t*)0x3b575480b706633c = t438;

    // 0x86e38add927112ee: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t439;
    *(uint8_t*)0x3b575480b706633c = t439;

    // 0x86e38add927112f0: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t440;
    *(uint8_t*)0x3b575480b706633c = t440;

    // 0x86e38add927112f2: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t441;
    *(uint8_t*)0x3b575480b706633c = t441;

    // 0x86e38add927112f4: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t442;
    *(uint8_t*)0x3b575480b706633c = t442;

    // 0x86e38add927112f6: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t443;
    *(uint8_t*)0x3b575480b706633c = t443;

    // 0x86e38add927112f8: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t444;
    *(uint8_t*)0x3b575480b706633c = t444;
```
